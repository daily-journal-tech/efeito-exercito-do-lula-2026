"""Addendum 8: does ballot error on the long first-round ballot explain the blank/null -> PT flow?

Usage: python -I 50_ballot_error.py <data_dir> <out_dir>
Input : <data_dir>/detalhe_votacao_secao_<Y>/extracted/detalhe_votacao_secao_<Y>_BRASIL.csv (per office, per section),
        <data_dir>/derived_tse/panel_secao_<Y>.parquet, <data_dir>/derived_covariates/covariates_municipio.csv
Output: <out_dir>/50_taxas_por_cargo.csv      (a) national blank and null rates by office, round and year
        <out_dir>/50_queda_bn_secao.csv        (b) section/municipality regressions of the between-round fall in
                                                 presidential blank+null, per year, coefficients per SD
        <out_dir>/50_limite_mecanico.csv       (c) upper bounds on the mechanical part of the fall
        <out_dir>/50_ballot_error.log
Ballot length: round-1 presidential vote is the last of six (2018, 2026: two Senate seats) or five (2014, 2022: one
seat) on the electronic ballot; DF voters have district deputy instead of state deputy.
(b) Specifications (stated before running):
  outcome  d_bn = 100 * (presidential blank+null round 1 - round 2) / registered voters (section)
  err      = mean null rate (% of the office's votes) over the other round-1 offices (federal deputy, state/district
             deputy, senator(s), governor) in the same section: the section's general error-proneness
  pt1      = PT round-1 share of valid presidential votes
  M: section level, municipality FE, d_bn ~ err + pt1 + round-1 turnout; SE clustered by municipality
  S: municipality level, state FE, d_bn ~ err + pt1 + literacy + share 60+ + log income; SE clustered by microregion
  every regressor standardised within year (coefficient = pp of the electorate per SD); weights = registered voters.
  Also pt1 alone, to see how much of its coefficient err absorbs.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb
import statsmodels.api as sm

data, out = Path(sys.argv[1]), Path(sys.argv[2])
log = open(out / "50_ballot_error.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()
cov = pd.read_csv(data / "derived_covariates/covariates_municipio.csv", dtype={"cd_tse": str})
cov = cov.dropna(subset=["cd_tse"]).assign(mun=lambda d: d.cd_tse.astype(int), log_income=lambda d: np.log(d.income_pc_mean_2022))

def demean(df, cols, w, g):
    W = df[w].to_numpy(float); codes = pd.factorize(df[g])[0]; sw = np.bincount(codes, W)
    return pd.DataFrame({c: df[c].to_numpy(float) - (np.bincount(codes, W * df[c].to_numpy(float)) / sw)[codes] for c in cols}, index=df.index)

rates, regs, mech = [], [], []
for y in (2014, 2018, 2022, 2026):
    f = data / f"detalhe_votacao_secao_{y}/extracted/detalhe_votacao_secao_{y}_BRASIL.csv"
    d = duckdb.sql(f"""SELECT SG_UF uf, CAST(CD_MUNICIPIO AS INT) mun, CAST(NR_ZONA AS INT) zona, CAST(NR_SECAO AS INT) secao,
        CAST(NR_TURNO AS INT) turno, CAST(CD_CARGO AS INT) cargo,
        SUM(CAST(QT_COMPARECIMENTO AS BIGINT)) comp, SUM(CAST(QT_VOTOS_BRANCOS AS BIGINT)) br, SUM(CAST(QT_VOTOS_NULOS AS BIGINT)) nu,
        SUM(CAST(QT_VOTOS_NOMINAIS AS BIGINT) + CAST(QT_VOTOS_LEGENDA AS BIGINT) + CAST(QT_VOTOS_BRANCOS AS BIGINT)
            + CAST(QT_VOTOS_NULOS AS BIGINT) + CAST(QT_VOTOS_ANULADOS_APU_SEP AS BIGINT)) votos
        FROM read_csv('{f}', delim=';', header=true, all_varchar=true, encoding='latin-1')
        WHERE CAST(CD_CARGO AS INT) IN (1, 3, 5, 6, 7, 8) GROUP BY ALL""").df()
    nat = d.groupby(["turno", "cargo"])[["comp", "br", "nu", "votos"]].sum().reset_index()
    names = {1: "Presidente", 3: "Governador", 5: "Senador", 6: "Dep. federal", 7: "Dep. estadual", 8: "Dep. distrital"}
    for _, r in nat.iterrows():
        rates.append(dict(ano=y, turno=r.turno, cargo=names[r.cargo], nulos_pct=100 * r.nu / r.votos, brancos_pct=100 * r.br / r.votos,
                          votos_por_eleitor=r.votos / r.comp, n_cargos_votos_1t=6 if y in (2018, 2026) else 5))
    # section-level error-proneness: mean null rate over other round-1 offices (7 and 8 are alternatives; 5 per vote)
    o = d[(d.turno == 1) & (d.cargo != 1)].copy()
    o["nr"] = o.nu / o.votos
    err = o.groupby(["uf", "mun", "zona", "secao"]).nr.mean().rename("err") * 100
    pr = d[d.cargo == 1].pivot_table(index=["uf", "mun", "zona", "secao"], columns="turno", values=["br", "nu"], aggfunc="sum")
    pr.columns = [f"{a}{b}" for a, b in pr.columns]
    P = duckdb.sql(f"""SELECT uf, mun, zona, secao, aptos, aptos2, r1_pt, r1_opp, r1_t1, r1_t2, r1_t3, r1_oth, r1_bn, r1_abst, cd_microrregiao
                       FROM '{data}/derived_tse/panel_secao_{y}.parquet' WHERE uf <> 'ZZ'""").df()
    P = P.set_index(["uf", "mun", "zona", "secao"]).join(pr).join(err).reset_index()
    P = P[(P.aptos >= 50) & (P.aptos == P.aptos2)].dropna(subset=["err", "br1", "br2"])
    v1 = P[["r1_pt", "r1_opp", "r1_t1", "r1_t2", "r1_t3", "r1_oth"]].sum(axis=1)
    P = P[v1 > 0].copy(); v1 = v1[P.index]
    P["d_bn"] = 100 * ((P.br1 + P.nu1) - (P.br2 + P.nu2)) / P.aptos
    P["pt1"] = 100 * P.r1_pt / v1
    P["T1"] = 100 * (P.aptos - P.r1_abst) / P.aptos
    p(f"{y}: {len(P)} sections; corr(err, pt1) unweighted = {np.corrcoef(P.err, P.pt1)[0,1]:.3f}")
    # M: section, municipality FE
    for cols, tag in ((["pt1"], "M_so_pt1"), (["err"], "M_so_err"), (["err", "pt1", "T1"], "M_completo")):
        Z = demean(P, ["d_bn"] + cols, "aptos", "mun")
        Zs = Z[cols] / Z[cols].std()
        m = sm.WLS(Z.d_bn, Zs, weights=P.aptos).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(P.mun)[0]})
        for c in cols:
            regs.append(dict(ano=y, spec=tag, termo=c, coef_por_dp=m.params[c], lo95=m.conf_int().loc[c, 0], hi95=m.conf_int().loc[c, 1], r2_within=m.rsquared, n=len(P)))
    # S: municipality, state FE, with municipal covariates
    Mu = P.groupby(["uf", "mun"]).apply(lambda x: pd.Series({"aptos": x.aptos.sum(), "d_bn": np.average(x.d_bn, weights=x.aptos),
                                                            "err": np.average(x.err, weights=x.aptos), "pt1": np.average(x.pt1, weights=x.aptos),
                                                            "cd_microrregiao": x.cd_microrregiao.iloc[0]})).reset_index()
    Mu = Mu.merge(cov[["mun", "literacy_15plus", "share60", "log_income"]], on="mun").dropna()
    for cols, tag in ((["pt1"], "S_so_pt1"), (["err", "literacy_15plus", "share60", "log_income"], "S_erro_demografia"),
                      (["err", "pt1", "literacy_15plus", "share60", "log_income"], "S_completo")):
        Z = demean(Mu, ["d_bn"] + cols, "aptos", "uf")
        Zs = Z[cols] / Z[cols].std()
        m = sm.WLS(Z.d_bn, Zs, weights=Mu.aptos).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(Mu.cd_microrregiao)[0]})
        for c in cols:
            regs.append(dict(ano=y, spec=tag, termo=c, coef_por_dp=m.params[c], lo95=m.conf_int().loc[c, 0], hi95=m.conf_int().loc[c, 1], r2_within=m.rsquared, n=len(Mu)))
    pres1 = nat[(nat.turno == 1) & (nat.cargo == 1)].iloc[0]; pres2 = nat[(nat.turno == 2) & (nat.cargo == 1)].iloc[0]
    mech.append(dict(ano=y, bn_pres_1t=pres1.br + pres1.nu, bn_pres_2t=pres2.br + pres2.nu, queda_bn=(pres1.br + pres1.nu) - (pres2.br + pres2.nu),
                     nulos_pres_1t=pres1.nu, nulos_pres_2t=pres2.nu, comp_1t=pres1.comp, taxa_nulo_pres_1t=100 * pres1.nu / pres1.votos))
R = pd.DataFrame(rates); G = pd.DataFrame(regs); K = pd.DataFrame(mech)
R.to_csv(out / "50_taxas_por_cargo.csv", index=False); G.to_csv(out / "50_queda_bn_secao.csv", index=False)
# (c) mechanical bounds for 2026
k26 = K.set_index("ano").loc[2026]; k22 = K.set_index("ano").loc[2022]
rate22 = k22.nulos_pres_1t / k22.comp_1t
K["excesso_nulo_vs_2022_votos"] = K.nulos_pres_1t - rate22 * K.comp_1t
K.to_csv(out / "50_limite_mecanico.csv", index=False)
pd.set_option("display.width", 220)
p("\n(a) rates by office (% of the office's votes)")
p(R.pivot_table(index=["ano", "turno"], columns="cargo", values="nulos_pct").round(2).to_string())
p(R.pivot_table(index=["ano", "turno"], columns="cargo", values="brancos_pct").round(2).to_string())
p("\n(b) fall in presidential blank+null (pp of electorate) per SD of each regressor")
p(G.round(4).to_string(index=False))
p("\n(c) mechanical bounds"); p(K.round(1).to_string(index=False))
