"""Holm and Benjamini-Hochberg correction over the pre-registered family of primary tests (notes, "Plano
pré-registrado"): H1 (2), H2 (4), H3 (4), H4 (2) = 12 tests.

Usage: python -I 38_multiple_testing.py <out_dir>
Input : 31_inclinacao_comparecimento.csv, 32_exposicao_dif.csv, 33b_janones_wild.csv, 35_trends.csv
Output: <out_dir>/38_familia_primaria.csv
p-values: analytic cluster-robust (CR1) for every test; for the tests where a wild cluster bootstrap was run, the
bootstrap p is reported alongside and a second Holm column uses it (the conservative reading).
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

out = Path(sys.argv[1])
S = pd.read_csv(out / "31_inclinacao_comparecimento.csv")
D = pd.read_csv(out / "32_exposicao_dif.csv")
T = pd.read_csv(out / "35_trends.csv")
rows = []
for y in (2022, 2018):
    r = S[(S.spec == "B") & (S.cluster == "municipio") & (S.termo == "diferenca_2026_menos_ano") & (S.ano == y)].iloc[0]
    rows.append(dict(hip="H1", teste=f"inclinação comparecimento x PT 1º turno, 2026-{y} (pp por 10 pp)", est=r.est,
                     lo95=r.lo95, hi95=r.hi95, p_cr1=r.p, p_wild=np.nan))
WB = pd.read_csv(out / "33b_janones_wild.csv").set_index(["proxy", "comparacao"]).p_wild_webb_micro
for proxy in ("janones_2022", "janones_2018", "share_hh_internet", "mobile_4g5g_w"):
    for comp in ("2026-2022", "2026-2018"):
        r = D[(D.proxy == proxy) & (D.desfecho == "y_pt") & (D.controles == "com_controles") & (D.comparacao == comp)].iloc[0]
        rows.append(dict(hip="H2" if "janones" in proxy else "H3", teste=f"{proxy}, {comp} (pp do eleitorado por DP)",
                         est=r.est, lo95=r.lo95, hi95=r.hi95, p_cr1=r.p,
                         p_wild=WB.get((proxy, comp), np.nan)))
for code in ("T1", "T2"):
    r = T[(T.teste == code) & (T.transformacao == "raw")].iloc[0]
    rows.append(dict(hip="H4", teste=f"{code}: {r.descricao} (pp por DP entre UFs)", est=r.dif, lo95=r.dif_lo95,
                     hi95=r.dif_hi95, p_cr1=r.p_cr1, p_wild=r.p_wild_webb))
F = pd.DataFrame(rows)

def holm(p):
    p = np.asarray(p); o = np.argsort(p); m = len(p); adj = np.empty(m)
    run = 0
    for k, i in enumerate(o):
        run = max(run, (m - k) * p[i]); adj[i] = min(1, run)
    return adj
def bh(p):
    p = np.asarray(p); o = np.argsort(p)[::-1]; m = len(p); adj = np.empty(m); run = 1
    for k, i in enumerate(o):
        run = min(run, p[i] * m / (m - k)); adj[i] = run
    return adj
F["p_holm_cr1"] = holm(F.p_cr1)
F["p_bh_cr1"] = bh(F.p_cr1)
F["p_conservador"] = F.p_wild.fillna(F.p_cr1)
F["p_holm_conservador"] = holm(F.p_conservador)
F.to_csv(out / "38_familia_primaria.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 80)
print(F.round(4).to_string(index=False))
