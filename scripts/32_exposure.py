"""H2 (affinity with Janones, Minas Gerais) and H3 (connectivity, Brazil): does an exposure proxy predict the PT
candidate's round-2 vote beyond what round-1 composition predicts, and is the 2026 coefficient different from the
same coefficient in 2022 and 2018 (placebo cycles)?

Usage: python -I 32_exposure.py <data_dir> <out_dir>
Input : <data_dir>/derived_tse/panel_mun_<Y>.parquet, <data_dir>/derived_covariates/covariates_municipio.csv,
        <data_dir>/derived_analysis/deputados_mg.parquet
Output: <out_dir>/32_exposicao.csv          every coefficient (year, proxy, outcome, spec), per 1 SD of the proxy, pp
        <out_dir>/32_exposicao_dif.csv      2026 minus 2022 and 2026 minus 2018, with 95% CI and p
        <out_dir>/32_placebo_deputados.csv  same difference for every MG federal-deputy candidate with >= 20,000
                                            votes in 2022, to place Janones in the distribution of arbitrary proxies
        <out_dir>/32_residuos_mg.csv        municipality residuals for the figure
        <out_dir>/32_exposure.log

Specification (shown before results; fixed before running):
  y_m = 100 * PT round-2 votes / registered voters (municipality m)
  y_m = sum_r a_r * x_rm + b * z_m + c'W_m + FE + e_m
  x_rm = 100 * round-1 votes of option r / registered voters, r in {PT, opponent, t1, t2, t3, other, blank/null}
         (round-1 abstention is the omitted category; the seven shares plus abstention sum to 100)
  z_m  = exposure proxy, standardised to mean 0, SD 1 over the estimation sample (same scaling in every year)
  W_m  = log population 2022, log mean household income per capita 2022, literacy 15+, share aged 60+,
         Bolsa Família families per resident (09/2026)
  FE   = microrregião (MG, H2) or state (Brazil, H3), interacted with year
  weights = registered voters; SE clustered by microrregião (CR1), pooled across years so that the
  difference b_2026 - b_y has the right covariance.
Secondary outcomes: opponent's round-2 share (same regressors) and turnout change (pp).
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb
import statsmodels.api as sm
from scipy.stats import norm

data, out = Path(sys.argv[1]), Path(sys.argv[2])
YEARS = (2018, 2022, 2026)
log = open(out / "32_exposure.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()

cov = pd.read_csv(data / "derived_covariates/covariates_municipio.csv", dtype={"cd_ibge": str, "cd_tse": str})
cov = cov.dropna(subset=["cd_tse"]).assign(mun=lambda d: d.cd_tse.astype(int))
cov["log_pop"] = np.log(cov.pop_2022)
cov["log_income"] = np.log(cov.income_pc_mean_2022)
q1, q99 = cov.mobile_4g5g_per_capita.quantile([0.01, 0.99])
cov["mobile_4g5g_w"] = cov.mobile_4g5g_per_capita.clip(q1, q99)
q1, q99 = cov.fixed_bb_per_household.quantile([0.01, 0.99])
cov["fixed_bb_w"] = cov.fixed_bb_per_household.clip(q1, q99)
CTRL = ["log_pop", "log_income", "literacy_15plus", "share60", "bolsa_familia_per_capita"]
dep = pd.read_parquet(data / "derived_analysis/deputados_mg.parquet")
J = dep[dep.nm_candidato == "ANDRE LUIS GASPAR JANONES"].pivot(index="mun", columns="ano", values="share") * 100
J.columns = [f"janones_{c}" for c in J.columns]

frames = []
for y in YEARS:
    m = duckdb.connect().execute(f"SELECT * FROM '{data}/derived_tse/panel_mun_{y}.parquet' WHERE uf <> 'ZZ'").df()
    for r in ("pt", "opp", "t1", "t2", "t3", "oth", "bn"):
        m[f"x_{r}"] = 100 * m[f"r1_{r}"] / m.aptos
    m["y_pt"] = 100 * m.r2_pt / m.aptos
    m["y_opp"] = 100 * m.r2_opp / m.aptos
    m["y_dT"] = 100 * (m.r1_abst - m.r2_abst) / m.aptos
    m["ano"] = y
    frames.append(m)
M = pd.concat(frames, ignore_index=True).merge(cov, on="mun", how="left", suffixes=("", "_cov"))
M = M.merge(J, left_on="mun", right_index=True, how="left")
X1 = [f"x_{r}" for r in ("pt", "opp", "t1", "t2", "t3", "oth", "bn")]

def demean(df, cols, w, g):
    W = df[w].to_numpy(float); codes = pd.factorize(df[g])[0]; sw = np.bincount(codes, W)
    return pd.DataFrame({c: df[c].to_numpy(float) - (np.bincount(codes, W * df[c].to_numpy(float)) / sw)[codes]
                         for c in cols}, index=df.index)

def stacked(df, proxy, outcome, fe, years, ctrl=CTRL, cluster="cd_microrregiao"):
    """Returns {year: (b, se)} for the proxy and the covariance needed for differences."""
    d = df[df.ano.isin(years)].dropna(subset=[proxy, outcome, fe, cluster] + X1 + ctrl).copy()
    # standardise the proxy once, on the municipalities present in every year of the comparison
    base = d.drop_duplicates("mun")
    d["z"] = (d[proxy] - base[proxy].mean()) / base[proxy].std()
    d["g"] = d.ano.astype(str) + "_" + d[fe].astype(str)
    cols = [outcome, "z"] + X1 + ctrl
    Z = demean(d, cols, "aptos", "g")
    X = pd.DataFrame(index=d.index)
    for y in years:
        iy = (d.ano == y).astype(float)
        for c in ["z"] + X1 + ctrl:
            X[f"{c}_{y}"] = Z[c] * iy
    m = sm.WLS(Z[outcome], X, weights=d.aptos).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d[cluster])[0]})
    return m, d

rows, difs = [], []
SPECS = [
    # (hypothesis, proxy, fixed effect, sample filter, label)
    ("H2", "janones_2022", "cd_microrregiao", "MG", "Voto em Janones 2022 (% válidos dep. fed.)"),
    ("H2", "janones_2018", "cd_microrregiao", "MG", "Voto em Janones 2018 (% válidos dep. fed.)"),
    ("H2s", "janones_2026", "cd_microrregiao", "MG", "Voto em Janones 2026 (secundário)"),
    ("H3", "share_hh_internet", "uf", "BR", "Domicílios com internet (Censo 2022)"),
    ("H3", "mobile_4g5g_w", "uf", "BR", "Acessos móveis 4G/5G por habitante (Anatel 09/2026)"),
    ("H3s", "fixed_bb_w", "uf", "BR", "Banda larga fixa por domicílio (secundário)"),
]
for hyp, proxy, fe, samp, label in SPECS:
    df = M[M.uf == "MG"] if samp == "MG" else M
    for outcome in ("y_pt", "y_opp", "y_dT"):
        for ctrl_name, ctrl in (("com_controles", CTRL), ("sem_controles", [])):
            if ctrl_name == "sem_controles" and outcome != "y_pt":
                continue
            m, d = stacked(df, proxy, outcome, fe, YEARS, ctrl)
            b, V = m.params, m.cov_params()
            for y in YEARS:
                k = f"z_{y}"
                rows.append(dict(hip=hyp, proxy=proxy, rotulo=label, desfecho=outcome, controles=ctrl_name, ano=y,
                                 n=int((d.ano == y).sum()), est=b[k], se=np.sqrt(V.loc[k, k])))
            for y in (2022, 2018):
                k, k2 = f"z_{y}", "z_2026"
                se = np.sqrt(V.loc[k2, k2] + V.loc[k, k] - 2 * V.loc[k2, k])
                difs.append(dict(hip=hyp, proxy=proxy, rotulo=label, desfecho=outcome, controles=ctrl_name,
                                 comparacao=f"2026-{y}", est=b[k2] - b[k], se=se,
                                 n_clusters=d.cd_microrregiao.nunique()))
R = pd.DataFrame(rows); D = pd.DataFrame(difs)
for t in (R, D):
    t["lo95"] = t.est - 1.96 * t.se; t["hi95"] = t.est + 1.96 * t.se; t["p"] = 2 * norm.sf(np.abs(t.est / t.se))
R.to_csv(out / "32_exposicao.csv", index=False); D.to_csv(out / "32_exposicao_dif.csv", index=False)
pd.set_option("display.width", 250)
p("Coefficient of the proxy (pp of the electorate per 1 SD), by year")
p(R.drop(columns=["rotulo"]).round(4).to_string(index=False))
p("\n2026 minus placebo cycle")
p(D.drop(columns=["rotulo"]).round(4).to_string(index=False))

# Placebo distribution: every MG federal-deputy candidate with >= 20,000 votes in 2022, proxy = own 2022 share
tot22 = dep[dep.ano == 2022].groupby(["sq_candidato", "nm_urna", "partido"]).votos.sum().reset_index()
cands = tot22[tot22.votos >= 20000]
pl = []
for _, c in cands.iterrows():
    s = dep[(dep.ano == 2022) & (dep.sq_candidato == c.sq_candidato)].set_index("mun").share * 100
    df = M[M.uf == "MG"].copy(); df["proxy"] = df.mun.map(s).fillna(0)
    m, d = stacked(df, "proxy", "y_pt", "cd_microrregiao", (2022, 2026))
    b, V = m.params, m.cov_params()
    se = np.sqrt(V.loc["z_2026", "z_2026"] + V.loc["z_2022", "z_2022"] - 2 * V.loc["z_2026", "z_2022"])
    pl.append(dict(nm_urna=c.nm_urna, partido=c.partido, votos_2022=c.votos, dif_2026_2022=b["z_2026"] - b["z_2022"], se=se))
PL = pd.DataFrame(pl).sort_values("dif_2026_2022")
PL.to_csv(out / "32_placebo_deputados.csv", index=False)
jrow = PL[PL.nm_urna.str.contains("JANONES")].iloc[0]
rank = (PL.dif_2026_2022 >= jrow.dif_2026_2022).mean()
absrank = (PL.dif_2026_2022.abs() >= abs(jrow.dif_2026_2022)).mean()
p(f"\nPlacebo deputies: {len(PL)} candidates with >= 20,000 votes in 2022. Janones diff {jrow.dif_2026_2022:.4f} "
  f"(se {jrow.se:.4f}); share of candidates with diff >= Janones: {rank:.3f}; with |diff| >= |Janones|: {absrank:.3f}")
p("Distribution of the 2026-2022 difference across candidates (pp per SD):")
p(PL.dif_2026_2022.describe().round(4).to_string())
p("Five largest and five smallest:"); p(pd.concat([PL.head(5), PL.tail(5)]).round(4).to_string(index=False))

# residuals for the figure: 2026 and 2022, MG, outcome y_pt on round-1 composition + controls + microregion FE
res = []
for y in (2022, 2026):
    d = M[(M.uf == "MG") & (M.ano == y)].dropna(subset=X1 + CTRL + ["cd_microrregiao", "janones_2022"]).copy()
    Z = demean(d, ["y_pt"] + X1 + CTRL, "aptos", "cd_microrregiao")
    mm = sm.WLS(Z.y_pt, Z[X1 + CTRL], weights=d.aptos).fit()
    d["resid"] = mm.resid
    res.append(d[["mun", "nm_mun", "ano", "aptos", "janones_2022", "janones_2018", "resid"]])
pd.concat(res).to_csv(out / "32_residuos_mg.csv", index=False)
p("done")
