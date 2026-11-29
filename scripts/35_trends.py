"""H4: Google Trends interest by state (UF) for "Exército do Lula" and "Janones" between the rounds of 2026, against the
PT candidate's round-2 share beyond round-1 composition; placebo: "Janones" interest in the 2022 runoff window
against the 2022 outcome.

Usage: python -I 35_trends.py <data_dir> <out_dir>
Input : <data_dir>/google_trends/geo_REGION_*.json (07_trends_geo.py), and everything 32_exposure.py reads
Output: <out_dir>/35_trends.csv, <out_dir>/35_trends.log

Same municipality-level specification as 32_exposure.py, except: the proxy varies only by state, so the fixed effects
are the five macro-regions (interacted with year) and SE are clustered by state (27 clusters); p-values also from a
restricted wild cluster bootstrap with Webb weights (499 draws, primary tests only, seed 20261025). Trends values are 0-100 relative to the
state with the highest search share; 0 means below Google's volume threshold and is treated as missing. The index is
used raw and as a within-year percentile rank (robust to the Roraima = 100 outlier, a small-volume state).
Comparisons (pre-registered family H4):
  T1  Exército do Lula 2026 on 2026  minus  Janones 2022 on 2022
  T2  Janones 2026 on 2026           minus  Janones 2022 on 2022
Secondary: the 2026 indices on the 2022 outcome (does a 2026 index "predict" 2022? if yes it measures a stable trait),
and "Lula" 2026 interest as a generic-attention index.
"""
import sys, json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import norm

data, out = Path(sys.argv[1]), Path(sys.argv[2])
src = (Path(__file__).parent / "32_exposure.py").read_text().split("rows, difs = [], []")[0]
ns = {"__name__": "x"}
tmp = out / "tmp_35"; tmp.mkdir(exist_ok=True)
sys.argv = [sys.argv[0], str(data), str(tmp)]
exec(compile(src, "32_exposure_head", "exec"), ns)
M, X1, CTRL, demean = ns["M"], ns["X1"], ns["CTRL"], ns["demean"]
log = open(out / "35_trends.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()

def load(name):
    d = json.load(open(data / f"google_trends/geo_REGION_{name}.json"))
    s = pd.Series({r["geoCode"][-2:]: r["value"] for r in d["rows"]}, dtype=float)
    return s.where(s > 0)
idx = {k: load(k) for k in ("exercito_2026", "janones_2026", "janones_2022", "lula_2026")}
for k, s in idx.items():
    p(k, "states with data:", int(s.notna().sum()), "| missing:", list(s[s.isna()].index))

def run(pairs, transform, cluster="uf", boot=True):
    """pairs: list of (year, index name). Proxy standardised within year. Returns the 2 year coefficients and diff."""
    frames = []
    for y, k in pairs:
        s = idx[k]
        if transform == "rank":
            s = s.rank(pct=True)
        d = M[M.ano == y].copy()
        d["proxy"] = d.uf.map(s)
        d = d.dropna(subset=["proxy", "y_pt", "regiao"] + X1 + CTRL)
        st = d.drop_duplicates("uf")
        d["z"] = (d.proxy - st.proxy.mean()) / st.proxy.std()
        d["slot"] = f"{y}_{k}"
        frames.append(d)
    d = pd.concat(frames, ignore_index=True)
    d["g"] = d.slot + "_" + d.regiao.astype(str)
    Z = demean(d, ["y_pt", "z"] + X1 + CTRL, "aptos", "g")
    X = pd.DataFrame(index=d.index)
    slots = [f"{y}_{k}" for y, k in pairs]
    for sl in slots:
        i = (d.slot == sl).astype(float)
        for c in ["z"] + X1 + CTRL:
            X[f"{c}_{sl}"] = Z[c] * i
    w = d.aptos.to_numpy(float); yv = Z.y_pt.to_numpy(float)
    cl = pd.factorize(d[cluster])[0]
    def fitt(yy):
        m = sm.WLS(yy, X, weights=w).fit(cov_type="cluster", cov_kwds={"groups": cl})
        b, V = m.params, m.cov_params()
        a, c = f"z_{slots[0]}", f"z_{slots[1]}"
        dif = b[a] - b[c]; se = np.sqrt(V.loc[a, a] + V.loc[c, c] - 2 * V.loc[a, c])
        return b[a], np.sqrt(V.loc[a, a]), b[c], np.sqrt(V.loc[c, c]), dif, se
    r = fitt(yv)
    pw = np.nan
    if boot:
        Xr = X.drop(columns=[f"z_{slots[0]}", f"z_{slots[1]}"]).assign(zc=X[f"z_{slots[0]}"] + X[f"z_{slots[1]}"])
        fr = sm.WLS(yv, Xr, weights=w).fit()
        yh, u = fr.fittedvalues.to_numpy(), fr.resid.to_numpy()
        rng = np.random.default_rng(20261025)
        WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
        G = cl.max() + 1
        t0 = r[4] / r[5]
        tb = []
        for _ in range(499):
            rr = fitt(yh + u * rng.choice(WEBB, size=G)[cl]); tb.append(rr[4] / rr[5])
        pw = (np.sum(np.abs(tb) >= abs(t0)) + 1) / 500
    return dict(b_a=r[0], se_a=r[1], b_b=r[2], se_b=r[3], dif=r[4], se=r[5], p_cr1=2 * norm.sf(abs(r[4] / r[5])),
                p_wild_webb=pw, n_states=d.uf.nunique())

rows = []
TESTS = [
    ("T1", "Exército 2026 (2026) - Janones 2022 (2022)", [(2026, "exercito_2026"), (2022, "janones_2022")], True),
    ("T2", "Janones 2026 (2026) - Janones 2022 (2022)", [(2026, "janones_2026"), (2022, "janones_2022")], True),
    ("S1", "Exército 2026 (2026) - Exército 2026 (2022): índice de 2026 no desfecho de 2022", [(2026, "exercito_2026"), (2022, "exercito_2026")], False),
    ("S2", "Lula 2026 (2026) - Lula 2026 (2022): atenção genérica", [(2026, "lula_2026"), (2022, "lula_2026")], False),
]
for code, label, pairs, primary in TESTS:
    for tr in ("raw", "rank"):
        r = run(pairs, tr, boot=primary)
        rows.append(dict(teste=code, descricao=label, primario=primary, transformacao=tr, **r))
R = pd.DataFrame(rows)
for a, b in (("b_a", "se_a"), ("b_b", "se_b"), ("dif", "se")):
    R[f"{a}_lo95"] = R[a] - 1.96 * R[b]; R[f"{a}_hi95"] = R[a] + 1.96 * R[b]
R["mde80_dif"] = 2.8 * R.se
R.to_csv(out / "35_trends.csv", index=False)
pd.set_option("display.width", 250)
p("Coefficient of a 1-SD (between states) Trends index on the PT round-2 share of the electorate, pp; b_a = first slot, b_b = second")
p(R.drop(columns=["descricao"]).round(4).to_string(index=False))
import shutil; shutil.rmtree(tmp, ignore_errors=True)
