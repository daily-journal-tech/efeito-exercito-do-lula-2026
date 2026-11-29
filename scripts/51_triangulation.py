"""Addendum 8.2: ecological transition rates next to the poll crosstabs of runoff vote by first-round vote.

Usage: python -I 51_triangulation.py <out_dir>
Input : <out_dir>/39_ei_resumo_tabela.csv (ecological), poll crosstabs transcribed below from
        pesquisas_eleitorais_entre_turnos.md, "Key question 5" (each with its source there)
Output: <out_dir>/51_triangulacao.csv, <out_dir>/51_triangulacao.log
Comparisons on two scales: (1) the full distribution as published (Lula / Flávio / neither), and (2) Lula's share of
the two-candidate vote within the group, which removes differences in how each source treats undecided, blank and
abstention. Then an accounting check: the margin contribution of the eliminated candidates' voters (Cury, Renan,
Caiado) if their rates were the poll rates instead of the ecological ones (round-1 votes from the TSE).
"""
import sys
from pathlib import Path
import pandas as pd

out = Path(sys.argv[1])
log = open(out / "51_triangulacao.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()
# (source, field dates, group, Lula, Flávio, neither) — % of the group, as published
POLLS = [
    ("Quaest", "10-13/10", "Cury", 34, 30, 36), ("Quaest", "10-13/10", "Renan", 14, 40, 46), ("Quaest", "10-13/10", "Caiado", 23, 42, 35),
    ("Quaest", "10-13/10", "Abstenção ou branco/nulo no 1º turno", 43, 38, 19),
    ("Quaest", "17-20/10", "Cury", 48, 33, 19), ("Quaest", "17-20/10", "Renan", 25, 51, 24),
    ("Quaest", "17-20/10", "Caiado (O Globo)", 21, 57, 22), ("Quaest", "17-20/10", "Abstenção ou branco/nulo no 1º turno", 40, 36, 24),
    ("AtlasIntel", "13-18/10", "Cury", 52.1, 42.4, 5.5), ("AtlasIntel", "13-18/10", "Renan", 31.9, 33.5, 34.6),
    ("AtlasIntel", "13-18/10", "Caiado", 24.5, 69.8, 5.7), ("AtlasIntel", "13-18/10", "Abstenção no 1º turno", 55.7, 40.2, 4.1),
    ("AtlasIntel", "13-18/10", "Branco/nulo no 1º turno", 21.1, 38.7, 40.2),
]
P = pd.DataFrame(POLLS, columns=["fonte", "campo", "grupo", "lula", "flavio", "nenhum"])
P["lula_2cand"] = 100 * P.lula / (P.lula + P.flavio)
T = pd.read_csv(out / "39_ei_resumo_tabela.csv")
MAIN = {"cls|secao|aptos|uf": "Goodman restrito, seções, por UF (principal)", "cls|secao|aptos|nacional": "Goodman restrito, seções, nacional",
        "cls|municipio|aptos|uf": "Goodman restrito, municípios, por UF", "ols|secao|aptos|nacional": "Goodman OLS, seções, nacional"}
eco = []
for m, lab in MAIN.items():
    t = T[(T.ano == 2026) & (T.metodo == m)].set_index("celula").pct
    for g, row in (("Cury", "Cury"), ("Renan", "Renan"), ("Caiado", "Caiado"), ("Branco/nulo no 1º turno", "bn"), ("Abstenção no 1º turno", "abst")):
        lula, fl = t[f"{row}->pt"], t[f"{row}->opp"]
        eco.append(dict(fonte=lab, campo="resultado", grupo=g, lula=lula, flavio=fl, nenhum=100 - lula - fl, lula_2cand=100 * lula / (lula + fl)))
E = pd.DataFrame(eco)
ALL = pd.concat([P, E], ignore_index=True)
ALL.to_csv(out / "51_triangulacao.csv", index=False)
pd.set_option("display.width", 200)
p(ALL.round(1).to_string(index=False))
# accounting: margin contribution of Cury + Renan + Caiado voters under each source (round-1 votes, TSE)
V = {"Cury": 3448569, "Renan": 2675887, "Caiado": 2605148}
rows = []
def contrib(src, rates):
    tot = sum(V[k] * (rates[k][0] - rates[k][1]) / 100 for k in V)
    two = sum(V[k] * rates[k][0] for k in V) / sum(V[k] * (rates[k][0] + rates[k][1]) for k in V) * 100
    rows.append(dict(fonte=src, margem_cury_renan_caiado_votos=tot, lula_2cand_ponderado=two)); p(f"{src}: margin {tot:,.0f}; Lula two-candidate share {two:.1f}%")
q2 = P[(P.fonte == "Quaest") & (P.campo == "17-20/10")].set_index("grupo")
contrib("Quaest 17-20/10", {"Cury": q2.loc["Cury", ["lula", "flavio"]].tolist(), "Renan": q2.loc["Renan", ["lula", "flavio"]].tolist(),
                            "Caiado": q2.loc["Caiado (O Globo)", ["lula", "flavio"]].tolist()})
q1 = P[(P.fonte == "Quaest") & (P.campo == "10-13/10")].set_index("grupo")
contrib("Quaest 10-13/10", {k: q1.loc[k, ["lula", "flavio"]].tolist() for k in V})
a = P[P.fonte == "AtlasIntel"].set_index("grupo")
contrib("AtlasIntel 13-18/10", {k: a.loc[k, ["lula", "flavio"]].tolist() for k in V})
for m, lab in MAIN.items():
    e = E[E.fonte == lab].set_index("grupo")
    contrib(lab, {k: e.loc[k, ["lula", "flavio"]].tolist() for k in V})
pd.DataFrame(rows).to_csv(out / "51_triangulacao_margem.csv", index=False)
