"""Ecological inference of the voter transition matrix (round-1 option -> round-2 option, abstention included).

Usage: python -I 21_ei.py <data_dir> <out_dir> [n_boot] [years, comma-separated; output files get a _<years> suffix]
Input : <data_dir>/derived_tse/panel_secao_<Y>.parquet for Y in 2014 2018 2022 2026
Output: <out_dir>/21_ei_matrizes.csv   every estimated cell: year, method, level, row, col, beta, flow (votes), ci
        <out_dir>/21_ei_resumo.csv     headline quantities with 95% cluster-bootstrap intervals
        <out_dir>/21_ei_bounds.csv     deterministic (Duncan-Davis) bounds per cell, summed over sections
        <out_dir>/21_ei.log            printed tables

Model (Goodman 1953): for unit i, y_ic = sum_r x_ir * beta_rc + e_ic, where x = round-1 shares of the registered
electorate (8 options incl. abstention) and y = round-2 shares (PT, opponent, blank/null, abstention).
Assumption: beta constant across units within the estimation stratum (no contextual effect). Variants:
  ols      unconstrained least squares per column
  cls      constrained least squares: beta_rc >= 0 and sum_c beta_rc = 1 (bounded Goodman)
  weights  aptos-weighted (default) or unweighted
  strata   national pool, separate fit per state (UF; exterior as one stratum), or per IBGE região intermediária
  units    sections or municipalities
95% intervals: cluster bootstrap resampling municipalities (within stratum for stratified fits), n_boot replicates,
seed 20261025 + year. Section-level OLS standard errors are not reported: they ignore spatial correlation and are far too small.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb
from scipy.optimize import minimize

data, out = Path(sys.argv[1]), Path(sys.argv[2])
NB = int(sys.argv[3]) if len(sys.argv) > 3 else 300
YEARS = [int(y) for y in sys.argv[4].split(",")] if len(sys.argv) > 4 else [2026, 2022, 2018, 2014]
TAG = "_" + "_".join(map(str, YEARS)) if len(sys.argv) > 4 else ""
RNG = None  # seeded per year below
ROWS = ["pt", "opp", "t1", "t2", "t3", "oth", "bn", "abst"]
COLS = ["pt", "opp", "bn", "abst"]
R, C = len(ROWS), len(COLS)
LABEL = {
    2026: dict(pt="Lula", opp="Flávio", t1="Cury", t2="Renan", t3="Caiado"),
    2022: dict(pt="Lula", opp="Bolsonaro", t1="Tebet", t2="Ciro", t3="D'Avila"),
    2018: dict(pt="Haddad", opp="Bolsonaro", t1="Ciro", t2="Alckmin", t3="Amoêdo"),
    2014: dict(pt="Dilma", opp="Aécio", t1="Marina", t2="Genro", t3="Everaldo"),
}
log = open(out / f"21_ei{TAG}.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()

def load(year):
    con = duckdb.connect()
    df = con.execute(f"""SELECT uf, mun, cd_regiao_intermediaria, aptos,
        r1_pt, r1_opp, r1_t1, r1_t2, r1_t3, r1_oth, r1_bn, r1_abst, r2_pt, r2_opp, r2_bn, r2_abst
        FROM '{data}/derived_tse/panel_secao_{year}.parquet' WHERE aptos > 0""").df()
    df["r1_abst"] = df.r1_abst.clip(lower=0); df["r2_abst"] = df.r2_abst.clip(lower=0)
    df["cd_regiao_intermediaria"] = df.cd_regiao_intermediaria.fillna("ZZ")
    return df

def crossprods(df, weighted, group):
    """Per-cluster X'WX (8x8) and X'WY (8x4), with X, Y as shares of each unit's electorate."""
    Xc = df[[f"r1_{r}" for r in ROWS]].to_numpy(float)
    Yc = df[[f"r2_{c}" for c in COLS]].to_numpy(float)
    n1 = Xc.sum(1, keepdims=True); n2 = Yc.sum(1, keepdims=True)
    X = Xc / n1; Y = Yc / n2
    w = n1[:, 0] if weighted else np.ones(len(df))
    g = pd.factorize(df[group])[0]
    order = np.argsort(g, kind="stable"); g = g[order]; X = X[order]; Y = Y[order]; w = w[order]
    starts = np.r_[0, np.flatnonzero(np.diff(g)) + 1]
    XX = np.add.reduceat(np.einsum("ni,nj,n->nij", X, X, w), starts)
    XY = np.add.reduceat(np.einsum("ni,nj,n->nij", X, Y, w), starts)
    tot = np.add.reduceat(Xc[order], starts)  # round-1 counts per cluster (for flows)
    return XX, XY, tot

def ols(A, B):
    return np.linalg.lstsq(A, B, rcond=None)[0]

def cls(A, B, x0=None):
    """min sum_c (b_c' A b_c - 2 B_c' b_c) s.t. b >= 0, rows of beta sum to 1. Exact dense QP (Goldfarb-Idnani,
    quadprog); replaced scipy SLSQP, which was ~1000x slower and stopped marginally short of the optimum (checked:
    the quadprog objective is never above SLSQP's, max |beta| difference 1e-4 on the 2026 national fit)."""
    import quadprog
    s = np.abs(A).max(); A_ = A / s; B_ = B / s
    G = 2 * np.kron(A_, np.eye(C)); G += np.eye(R * C) * 1e-12 * np.trace(G)
    E = np.kron(np.eye(R), np.ones((1, C)))
    Cm = np.vstack([E, np.eye(R * C)]).T
    bv = np.r_[np.ones(R), np.zeros(R * C)]
    return np.clip(quadprog.solve_qp(G, 2 * B_.ravel(), Cm, bv, meq=R)[0].reshape(R, C), 0, 1)

def fit(XX, XY, tot, idx, method, x0=None):
    A = XX[idx].sum(0); B = XY[idx].sum(0)
    b = ols(A, B) if method == "ols" else cls(A, B, x0)
    return b, tot[idx].sum(0)

def headline(flows, rowtot):
    """flows: R x C vote counts. Returns the summary quantities used in the notes."""
    i = {r: k for k, r in enumerate(ROWS)}; j = {c: k for k, c in enumerate(COLS)}
    el = [i["t1"], i["t2"], i["t3"], i["oth"]]
    elim_tot = rowtot[el].sum()
    h = {}
    for c in COLS:
        h[f"elim_to_{c}_pct"] = 100 * flows[el, j[c]].sum() / elim_tot
    for r in ("t1", "t2", "t3", "bn", "abst", "pt", "opp"):
        for c in COLS:
            h[f"{r}_to_{c}_pct"] = 100 * flows[i[r], j[c]] / rowtot[i[r]]
    # sources of the PT candidate's round-2 vote that were not PT in round 1, in votes
    for r in ROWS:
        h[f"pt2_from_{r}_votes"] = flows[i[r], j["pt"]]
        h[f"opp2_from_{r}_votes"] = flows[i[r], j["opp"]]
    h["pt_net_gain_votes"] = flows[:, j["pt"]].sum() - rowtot[i["pt"]]
    return h

summ, cells = [], []
for year in YEARS:
    RNG = np.random.default_rng(20261025 + year)
    df = load(year)
    lab = {**{r: r for r in ROWS}, **LABEL[year]}
    p(f"\n===== {year}: {len(df)} sections, {df.mun.nunique()} municipalities")
    for units in ("secao", "municipio"):
        d = df if units == "secao" else df.groupby(["uf", "mun", "cd_regiao_intermediaria"], as_index=False).sum(numeric_only=True)
        for weighted in (True, False):
            if units == "municipio" and not weighted:
                continue
            dd = d if weighted else d[d.aptos >= 50]
            XX, XY, tot = crossprods(dd, weighted, "mun")
            ncl = XX.shape[0]
            keys = pd.factorize(dd["mun"])[1]  # cluster k of crossprods() is keys[k]
            ufs = dd.groupby("mun")["uf"].first().loc[keys].to_numpy()
            ris = dd.groupby("mun")["cd_regiao_intermediaria"].first().loc[keys].to_numpy()
            strat_opts = [("nacional", np.zeros(ncl, int))]
            if weighted:
                strat_opts += [("uf", pd.factorize(ufs)[0]), ("regiao_intermediaria", pd.factorize(ris)[0])]
            for strat, s_of in strat_opts:
                for method in ("ols", "cls"):
                    if strat != "nacional" and method == "ols":
                        continue
                    if units == "municipio" and strat == "regiao_intermediaria":
                        continue
                    full_b = {}
                    def estimate(sel, warm=False):
                        # warm=True starts the optimiser at the full-sample solution of the same stratum: same
                        # convex problem, same optimum, ~50x faster for the bootstrap replicates
                        flows = np.zeros((R, C)); rowtot = np.zeros(R)
                        for s in np.unique(s_of[sel]):
                            idx = sel[s_of[sel] == s]
                            b, t = fit(XX, XY, tot, idx, method, full_b.get(s) if warm else None)
                            if not warm:
                                full_b[s] = b
                            flows += b * t[:, None]; rowtot += t
                        return flows, rowtot
                    allidx = np.arange(ncl)
                    flows, rowtot = estimate(allidx)
                    beta = flows / rowtot[:, None]
                    h = headline(flows, rowtot)
                    boots = []
                    nb = NB if (strat == "nacional" or units == "secao") else 0
                    if strat == "regiao_intermediaria":
                        nb = min(NB, 100)
                    for _ in range(nb):
                        sel = np.concatenate([RNG.choice(np.flatnonzero(s_of == s), size=(s_of == s).sum(), replace=True)
                                              for s in np.unique(s_of)])
                        fb, tb = estimate(sel, warm=True)
                        # rescale bootstrap flows to the observed row totals so that intervals are on beta
                        boots.append((fb / tb[:, None], headline(fb / tb[:, None] * rowtot[:, None], rowtot)))
                    tag = dict(ano=year, metodo=method, unidade=units, peso="aptos" if weighted else "nao_ponderado", estrato=strat)
                    bb = np.array([b[0] for b in boots]) if boots else None
                    for r in range(R):
                        for c in range(C):
                            cells.append({**tag, "linha": ROWS[r], "linha_nome": lab[ROWS[r]], "coluna": COLS[c],
                                          "beta": beta[r, c], "fluxo_votos": flows[r, c],
                                          "lo95": np.percentile(bb[:, r, c], 2.5) if bb is not None else np.nan,
                                          "hi95": np.percentile(bb[:, r, c], 97.5) if bb is not None else np.nan})
                    for k, v in h.items():
                        vals = np.array([b[1][k] for b in boots]) if boots else np.array([np.nan])
                        summ.append({**tag, "quantidade": k, "estimativa": v,
                                     "lo95": np.nanpercentile(vals, 2.5) if boots else np.nan,
                                     "hi95": np.nanpercentile(vals, 97.5) if boots else np.nan, "n_boot": len(boots)})
                    p(f"\n-- {year} {method} {units} {tag['peso']} {strat} (clusters={ncl}, boot={len(boots)})")
                    tab = pd.DataFrame(100 * beta, index=[lab[r] for r in ROWS], columns=COLS).round(1)
                    if bb is not None:
                        lo = pd.DataFrame(100 * np.percentile(bb, 2.5, 0), index=tab.index, columns=COLS).round(1)
                        hi = pd.DataFrame(100 * np.percentile(bb, 97.5, 0), index=tab.index, columns=COLS).round(1)
                        tab = tab.astype(str) + " [" + lo.astype(str) + ", " + hi.astype(str) + "]"
                    p(tab.to_string())
    # deterministic bounds at section level, per cell
    X = df[[f"r1_{r}" for r in ROWS]].to_numpy(float); Y = df[[f"r2_{c}" for c in COLS]].to_numpy(float)
    N = X.sum(1)
    Y = Y * (N / np.maximum(Y.sum(1), 1))[:, None]  # sections whose two-round electorates differ: rescale round 2
    rowsum = X.sum(0)
    for r in range(R):
        for c in range(C):
            lo = np.maximum(0, X[:, r] - (N - Y[:, c])).sum(); hi = np.minimum(X[:, r], Y[:, c]).sum()
            cells.append(dict(ano=year, metodo="bounds", unidade="secao", peso="contagem", estrato="secao",
                              linha=ROWS[r], linha_nome=lab[ROWS[r]], coluna=COLS[c], beta=np.nan, fluxo_votos=np.nan,
                              lo95=lo / rowsum[r], hi95=hi / rowsum[r]))
    bt = pd.DataFrame([[f"{100*x['lo95']:.1f}-{100*x['hi95']:.1f}" for x in cells[-R*C:][r*C:(r+1)*C]] for r in range(R)],
                      index=[lab[r] for r in ROWS], columns=COLS)
    p(f"\n-- {year} deterministic bounds (Duncan-Davis, per cell, summed over sections), % of row")
    p(bt.to_string())

cells = pd.DataFrame(cells); summ = pd.DataFrame(summ)
cells[cells.metodo != "bounds"].to_csv(out / f"21_ei_matrizes{TAG}.csv", index=False)
cells[cells.metodo == "bounds"].to_csv(out / f"21_ei_bounds{TAG}.csv", index=False)
summ.to_csv(out / f"21_ei_resumo{TAG}.csv", index=False)
p("done")
