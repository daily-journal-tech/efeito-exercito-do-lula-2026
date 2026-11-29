"""H1, mobilisation signature: does turnout rise more between rounds where the PT candidate was strong in round 1,
and is the 2026 slope different from 2022, 2018 and 2014?

Usage: python -I 31_turnout_slope.py <data_dir> <out_dir>
Input : <data_dir>/derived_tse/panel_secao_<Y>.parquet
Output: <out_dir>/31_inclinacao_comparecimento.csv  slope per year and spec, differences vs 2026, 95% CI
        <out_dir>/31_bins_comparecimento.csv         binned means for the figure (within-municipality)
        <out_dir>/31_marginal_composition.csv       extra PT / opponent votes per 100 extra voters (within municipality)
        <out_dir>/31_turnout_slope.log

Unit: section (domestic, aptos >= 50, same electorate in both rounds). Outcome: dT = (round-2 votes - round-1 votes)
/ aptos, in pp. Regressor: PT round-1 share of valid votes, in pp (coefficient reported per 10 pp).
Specs, all with municipality fixed effects (within-municipality comparison), weights = aptos:
  A  dT ~ pt1
  B  dT ~ pt1 + shares of each eliminated candidate group (t1,t2,t3,oth, % of valid) + blank/null % of turnout
       + round-1 turnout (pp), so that the slope is not mean reversion of low round-1 turnout
SE clustered by municipality (primary) and by state (robustness; 27-28 clusters). Years are stacked with
municipality x year fixed effects and year-specific slopes, so differences across years carry the covariance
induced by clustering on the same municipalities.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb
import statsmodels.api as sm

data, out = Path(sys.argv[1]), Path(sys.argv[2])
YEARS = (2014, 2018, 2022, 2026)
log = open(out / "31_turnout_slope.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()

frames = []
for y in YEARS:
    d = duckdb.connect().execute(f"""SELECT uf, mun, aptos, r1_pt, r1_opp, r1_t1, r1_t2, r1_t3, r1_oth, r1_bn, r1_abst,
        r2_pt, r2_opp, r2_bn, r2_abst FROM '{data}/derived_tse/panel_secao_{y}.parquet'
        WHERE uf <> 'ZZ' AND aptos >= 50 AND aptos = aptos2""").df()
    v1 = d[["r1_pt", "r1_opp", "r1_t1", "r1_t2", "r1_t3", "r1_oth"]].sum(1)
    c1 = v1 + d.r1_bn; c2 = d[["r2_pt", "r2_opp", "r2_bn"]].sum(1)
    d = d[(v1 > 0) & (c2 > 0)].copy(); v1 = v1[d.index]; c1 = c1[d.index]; c2 = c2[d.index]
    d["dT"] = 100 * (c2 - c1) / d.aptos
    d["pt1"] = 100 * d.r1_pt / v1
    for k in ("t1", "t2", "t3", "oth"):
        d[f"s_{k}"] = 100 * d[f"r1_{k}"] / v1
    d["s_bn"] = 100 * d.r1_bn / c1
    d["T1"] = 100 * c1 / d.aptos
    d["d_pt"] = d.r2_pt - d.r1_pt; d["d_opp"] = d.r2_opp - d.r1_opp; d["d_comp"] = c2 - c1
    d["ano"] = y
    frames.append(d)
    p(y, "sections", len(d), "weighted mean dT", round(np.average(d.dT, weights=d.aptos), 3))
D = pd.concat(frames, ignore_index=True)
D["g"] = D.ano.astype(str) + "_" + D.mun.astype(str)

def demean(df, cols, w, g):
    """Weighted within-group demeaning (exact for one set of fixed effects)."""
    out = {}
    W = df[w].to_numpy(float)
    codes = pd.factorize(df[g])[0]
    sw = np.bincount(codes, W)
    for c in cols:
        x = df[c].to_numpy(float)
        m = np.bincount(codes, W * x) / sw
        out[c] = x - m[codes]
    return pd.DataFrame(out, index=df.index)

res = []
for spec, ctrl in (("A", []), ("B", ["s_t1", "s_t2", "s_t3", "s_oth", "s_bn", "T1"])):
    cols = ["dT", "pt1"] + ctrl
    Z = demean(D, cols, "aptos", "g")
    X = pd.DataFrame(index=D.index)
    for y in YEARS:
        iy = (D.ano == y).astype(float)
        X[f"pt1_{y}"] = Z.pt1 * iy
        for c in ctrl:
            X[f"{c}_{y}"] = Z[c] * iy
    for clu_name, clu in (("municipio", D.mun.astype(str)), ("uf", D.uf)):
        m = sm.WLS(Z.dT, X, weights=D.aptos).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(clu)[0]})
        b, V = m.params, m.cov_params()
        for y in YEARS:
            k = f"pt1_{y}"
            res.append(dict(spec=spec, cluster=clu_name, ano=y, termo="inclinacao_por_10pp", est=10 * b[k],
                            se=10 * np.sqrt(V.loc[k, k])))
            if y != 2026:
                k2 = "pt1_2026"
                se = 10 * np.sqrt(V.loc[k2, k2] + V.loc[k, k] - 2 * V.loc[k2, k])
                res.append(dict(spec=spec, cluster=clu_name, ano=y, termo="diferenca_2026_menos_ano", est=10 * (b[k2] - b[k]), se=se))
R = pd.DataFrame(res)
R["lo95"] = R.est - 1.96 * R.se; R["hi95"] = R.est + 1.96 * R.se
from scipy.stats import norm
R["p"] = 2 * norm.sf(np.abs(R.est / R.se))
R.to_csv(out / "31_inclinacao_comparecimento.csv", index=False)
p("\nSlope of between-round turnout change (pp) per 10 pp of PT round-1 valid share, within municipality, weights aptos")
p(R.round(4).to_string(index=False))

# implied national contribution: how much of the national turnout change is "explained" by the slope
for y in YEARS:
    d = D[D.ano == y]
    p(y, "SD of pt1 within municipality (weighted, pp):",
      round(np.sqrt(np.average(demean(d, ["pt1"], "aptos", "g").pt1 ** 2, weights=d.aptos)), 2))

# binned means, within municipality (residualised on municipality FE, mean added back)
bins = []
for y in YEARS:
    d = D[D.ano == y].copy()
    Z = demean(d, ["dT", "pt1"], "aptos", "g")
    d["dT_w"] = Z.dT + np.average(d.dT, weights=d.aptos)
    d["pt1_w"] = Z.pt1 + np.average(d.pt1, weights=d.aptos)
    d["bin"] = pd.qcut(d.pt1_w, 20, labels=False, duplicates="drop")
    gb = d.groupby("bin").apply(lambda x: pd.Series({"pt1": np.average(x.pt1_w, weights=x.aptos),
                                                     "dT": np.average(x.dT_w, weights=x.aptos), "n": len(x)}))
    gb["ano"] = y
    # raw (between + within) bins too
    d["bin_raw"] = pd.qcut(d.pt1, 20, labels=False, duplicates="drop")
    gr = d.groupby("bin_raw").apply(lambda x: pd.Series({"pt1_raw": np.average(x.pt1, weights=x.aptos),
                                                         "dT_raw": np.average(x.dT, weights=x.aptos)}))
    bins.append(pd.concat([gb.reset_index(drop=True), gr.reset_index(drop=True)], axis=1))
pd.concat(bins).to_csv(out / "31_bins_comparecimento.csv", index=False)

# marginal composition of the extra voters: within municipality, d_pt and d_opp on d_comp (per 100 extra voters)
mc = []
for y in YEARS:
    d = D[D.ano == y]
    Z = demean(d, ["d_pt", "d_opp", "d_comp"], "aptos", "g")
    for out_var in ("d_pt", "d_opp"):
        m = sm.OLS(Z[out_var], Z[["d_comp"]]).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d.mun)[0]})
        mc.append(dict(ano=y, desfecho=out_var, por_100_eleitores_a_mais=100 * m.params.d_comp,
                       lo95=100 * m.conf_int().loc["d_comp", 0], hi95=100 * m.conf_int().loc["d_comp", 1]))
mc = pd.DataFrame(mc)
mc.to_csv(out / "31_marginal_composition.csv", index=False)
p("\nWithin-municipality change in PT / opponent votes per 100 extra voters in a section (unweighted OLS, cluster municipality)")
p(mc.round(2).to_string(index=False))
