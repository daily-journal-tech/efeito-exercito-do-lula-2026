"""H6, thresholds and bounds: how many net votes decide the 2026 runoff, what the channel would have had to achieve per
follower, how that compares with effect sizes in the literature, and how many votes the measured signatures (H1, H2)
are worth.

Usage: python -I 37_thresholds.py <data_dir> <out_dir>
Input : <data_dir>/derived_tse/panel_secao_2026.parquet, <out_dir>/31_inclinacao_comparecimento.csv,
        <out_dir>/32_exposicao_dif.csv, plus 32_exposure.py's municipality table (re-built here)
Output: <out_dir>/37_limiares.csv, <out_dir>/37_thresholds.log
Literature effect sizes are typed in below from literatura_causal_efeitos_digitais.md (sources there); they are
inputs, not estimates of this study.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb

data, out = Path(sys.argv[1]), Path(sys.argv[2])
log = open(out / "37_thresholds.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()
rows = []
def add(k, v, note=""):
    rows.append(dict(quantidade=k, valor=v, nota=note)); p(f"{k}: {v:,.4f}" if isinstance(v, float) else f"{k}: {v:,}", note)

LULA, FLAVIO = 64256232, 59826041  # official TSE totals, round 2 (checked against br-c0001-e006258-u.json)
margin = LULA - FLAVIO
add("margem_2t_votos", margin)
add("conversoes_para_empatar", margin / 2, "cada eleitor de Lula que votasse em Flávio tira 2 da margem")
add("conversoes_para_virar", int(np.floor(margin / 2)) + 1)
add("mobilizados_para_virar", margin + 1, "cada eleitor de Lula a menos (abstenção) tira 1 da margem")
for followers, label in ((10.8e6, "25/10"), (10.9e6, "pico")):
    add(f"fracao_seguidores_convertendo_1_{label}", (np.floor(margin / 2) + 1) / followers)
    add(f"fracao_seguidores_mobilizando_1_{label}", (margin + 1) / followers)

# literature benchmarks (pp per treated person) -> votes if every one of 10.8 million followers were treated
LIT = [
    ("Bond et al. 2012 / Jones et al. 2017, comparecimento por mensagem no Facebook (direto)", 0.39, "turnout"),
    ("Jones et al. 2017, ITT 2012 presidencial", 0.24, "turnout"),
    ("Aggarwal et al. 2023, anúncios, eleitores que pendiam a Biden", 0.4, "turnout"),
    ("Green & Gerber, mala direta de pressão social (média)", 2.3, "turnout"),
    ("Green & Gerber, porta a porta (seis cidades)", 7.1, "turnout"),
    ("Kalla & Broockman 2018, persuasão por contato, eleição geral", 0.58, "persuasion"),
    ("Coppock, Hill & Vavreck 2020, um anúncio", 0.7, "persuasion"),
    ("Allcott et al. 2024, desativação do Facebook (equivalente em voto, amostra)", 1.16, "persuasion"),
]
F = 10.8e6
for name, pp, kind in LIT:
    v = F * pp / 100
    margin_effect = v if kind == "turnout" else 2 * v
    rows.append(dict(quantidade=f"literatura: {name}", valor=margin_effect,
                     nota=f"{pp} pp por pessoa tratada x 10,8 mi = {v:,.0f} {'votos a mais' if kind=='turnout' else 'conversões'}; "
                          f"efeito na margem {margin_effect:,.0f} = {100*margin_effect/margin:.1f}% da margem; "
                          f"multiplicador necessário para virar: {margin/margin_effect:.1f}x"))
    p(rows[-1]["quantidade"], "|", rows[-1]["nota"])
# required per-follower effect (pp) to account for the whole margin, all followers treated
add("efeito_necessario_pp_por_seguidor_mobilizacao", 100 * margin / F, "todos os 10,8 mi tratados, todos eleitores, nenhum já certo de votar")
add("efeito_necessario_pp_por_seguidor_conversao", 100 * margin / 2 / F)

# H1 in votes: within-municipality differential mobilisation, 2026 slope vs the 2022 slope.
S = pd.read_csv(out / "31_inclinacao_comparecimento.csv")
dB = S[(S.spec == "B") & (S.cluster == "municipio") & (S.termo == "diferenca_2026_menos_ano") & (S.ano == 2022)].iloc[0]
d = duckdb.connect().execute(f"""SELECT mun, aptos, r1_pt, r1_opp, r1_t1, r1_t2, r1_t3, r1_oth, r2_pt, r2_opp
    FROM '{data}/derived_tse/panel_secao_2026.parquet' WHERE uf <> 'ZZ' AND aptos >= 50 AND aptos = aptos2""").df()
v1 = d[["r1_pt", "r1_opp", "r1_t1", "r1_t2", "r1_t3", "r1_oth"]].sum(1)
d = d[(v1 > 0) & (d.r2_pt + d.r2_opp > 0)].copy(); v1 = v1[d.index]
d["pt1"] = 100 * d.r1_pt / v1
w = d.aptos.to_numpy(float); codes = pd.factorize(d.mun)[0]
mbar = np.bincount(codes, w * d.pt1) / np.bincount(codes, w)
dev = d.pt1.to_numpy() - mbar[codes]
s2 = (d.r2_pt / (d.r2_pt + d.r2_opp)).to_numpy()
for lab, slope in (("estimativa", dB.est), ("lo95", dB.lo95), ("hi95", dB.hi95)):
    extra_voters = w * (slope / 10) / 100 * dev  # extra voters in each section from the steeper 2026 slope (sums to ~0 within municipality)
    # marginal voters split like the section's own round-2 vote (an assumption; the ecological data cannot say)
    net = np.sum(extra_voters * (2 * s2 - 1))
    add(f"H1_margem_da_inclinacao_extra_2026_vs_2022_{lab}", net,
        "votos líquidos para Lula da diferença de inclinação dentro do município (eleitores marginais votam como a seção)")
add("H1_eleitores_realocados_dentro_municipio", float(np.sum(np.abs(w * (dB.est / 10) / 100 * dev)) / 2))

# H2 in votes: MG, Janones 2022 share, 2026-2022 difference in the PT round-2 share per SD
D = pd.read_csv(out / "32_exposicao_dif.csv")
r = D[(D.proxy == "janones_2022") & (D.desfecho == "y_pt") & (D.controles == "com_controles") & (D.comparacao == "2026-2022")].iloc[0]
m = duckdb.connect().execute(f"SELECT mun, aptos FROM '{data}/derived_tse/panel_mun_2026.parquet' WHERE uf = 'MG'").df()
dep = pd.read_parquet(data / "derived_analysis/deputados_mg.parquet")
j = dep[(dep.nm_candidato == "ANDRE LUIS GASPAR JANONES") & (dep.ano == 2022)].set_index("mun").share * 100
m["j"] = m.mun.map(j)
z = (m.j - m.j.mean()) / m.j.std()
for lab, b in (("estimativa", r.est), ("lo95", r.lo95), ("hi95", r.hi95)):
    add(f"H2_votos_Lula_acima_do_municipio_menos_exposto_{lab}", float(np.sum(m.aptos * b / 100 * (z - z.min()))),
        "votos de Lula em 2026 atribuíveis à afinidade local, relativos ao município mineiro com menor voto em Janones (limite superior)")
pd.DataFrame(rows).to_csv(out / "37_limiares.csv", index=False)
