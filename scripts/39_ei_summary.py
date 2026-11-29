"""Headline table of the transition estimates across years and methods, and the decomposition of the change in the
runoff margin (PT minus opponent) by round-1 option.

Usage: python -I 39_ei_summary.py <out_dir>
Input : <out_dir>/21_ei_matrizes_2026_2022.csv, 21_ei_matrizes_2018_2014.csv, 21_ei_bounds_*.csv, 22_rxc_<Y>.csv
Output: <out_dir>/39_ei_resumo_tabela.csv  key cells (% of the round-1 row) per year x method, with 95% bootstrap CI
        <out_dir>/39_margem_por_origem.csv change in the PT-minus-opponent margin contributed by each round-1 option (votes)
Margin identity: (PT2 - OPP2) - (PT1 - OPP1) = sum_r (F[r,pt] - F[r,opp]) - (N_pt - N_opp), split by row r:
  row pt contributes F[pt,pt] - F[pt,opp] - N_pt (losses of PT round-1 voters), row opp F[opp,pt] - F[opp,opp] + N_opp,
  any other row F[r,pt] - F[r,opp].
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

out = Path(sys.argv[1])
M = pd.concat([pd.read_csv(out / f) for f in ("21_ei_matrizes_2026_2022.csv", "21_ei_matrizes_2018_2014.csv")])
Bd = pd.concat([pd.read_csv(out / f) for f in ("21_ei_bounds_2026_2022.csv", "21_ei_bounds_2018_2014.csv")])
M["metodo_id"] = M.metodo + "|" + M.unidade + "|" + M.peso + "|" + M.estrato
KEY = [("t1", "pt"), ("t1", "opp"), ("t2", "pt"), ("t2", "opp"), ("t3", "pt"), ("t3", "opp"), ("bn", "pt"), ("bn", "opp"),
       ("abst", "pt"), ("abst", "opp"), ("pt", "abst"), ("opp", "abst"), ("pt", "opp"), ("opp", "pt")]
rows = []
for (y, mid), g in M.groupby(["ano", "metodo_id"]):
    g = g.set_index(["linha", "coluna"])
    for r, c in KEY:
        x = g.loc[(r, c)]
        rows.append(dict(ano=y, metodo=mid, celula=f"{x.linha_nome}->{c}", pct=100 * x.beta, lo95=100 * x.lo95, hi95=100 * x.hi95))
    # eliminated candidates pooled
    el = g.loc[[("t1", "pt"), ("t2", "pt"), ("t3", "pt"), ("oth", "pt")]]
    elo = g.loc[[("t1", "opp"), ("t2", "opp"), ("t3", "opp"), ("oth", "opp")]]
    tot = sum(g.loc[(r, c)].fluxo_votos for r in ("t1", "t2", "t3", "oth") for c in ("pt", "opp", "bn", "abst"))
    rows.append(dict(ano=y, metodo=mid, celula="eliminados->pt", pct=100 * el.fluxo_votos.sum() / tot, lo95=np.nan, hi95=np.nan))
    rows.append(dict(ano=y, metodo=mid, celula="eliminados->opp", pct=100 * elo.fluxo_votos.sum() / tot, lo95=np.nan, hi95=np.nan))
for _, x in Bd.iterrows():
    if (x.linha, x.coluna) in KEY:
        rows.append(dict(ano=x.ano, metodo="limites deterministicos (Duncan-Davis)", celula=f"{x.linha_nome}->{x.coluna}",
                         pct=np.nan, lo95=100 * x.lo95, hi95=100 * x.hi95))
for y in (2026, 2022):
    f = out / f"22_rxc_{y}.csv"
    if f.exists():
        r = pd.read_csv(f)
        names = M[M.ano == y].drop_duplicates("linha").set_index("linha").linha_nome
        for _, x in r.iterrows():
            if (x.linha, x.coluna) in KEY:
                rows.append(dict(ano=y, metodo=f"rxc_bayes (500 secoes; Goodman na mesma amostra {100*x.goodman_cls_mesma_amostra:.1f})",
                                 celula=f"{names[x.linha]}->{x.coluna}", pct=100 * x.media, lo95=100 * x.lo95, hi95=100 * x.hi95))
T = pd.DataFrame(rows)
T.to_csv(out / "39_ei_resumo_tabela.csv", index=False)

mg = []
for (y, mid), g in M.groupby(["ano", "metodo_id"]):
    g = g.set_index(["linha", "coluna"]).fluxo_votos
    N = {r: sum(g.loc[(r, c)] for c in ("pt", "opp", "bn", "abst")) for r in ("pt", "opp", "t1", "t2", "t3", "oth", "bn", "abst")}
    contrib = {}
    for r in N:
        v = g.loc[(r, "pt")] - g.loc[(r, "opp")]
        if r == "pt": v -= N["pt"]
        if r == "opp": v += N["opp"]
        contrib[r] = v
    contrib["total"] = sum(contrib.values())
    mg.append(dict(ano=y, metodo=mid, **contrib))
MG = pd.DataFrame(mg)
MG.to_csv(out / "39_margem_por_origem.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
main = ["cls|secao|aptos|nacional", "cls|secao|aptos|uf", "cls|secao|aptos|regiao_intermediaria", "cls|municipio|aptos|nacional",
        "cls|municipio|aptos|uf", "ols|secao|aptos|nacional", "cls|secao|nao_ponderado|nacional"]
print((MG[MG.metodo.isin(main)].set_index(["ano", "metodo"]) / 1e6).round(2).to_string())
piv = T[T.metodo.isin(main + ["limites deterministicos (Duncan-Davis)"]) | T.metodo.str.startswith("rxc")]
for y in (2026, 2022, 2018, 2014):
    print(f"\n== {y}")
    t = piv[piv.ano == y].copy()
    t["v"] = t.apply(lambda x: (f"{x.pct:.1f}" if pd.notna(x.pct) else "") + (f" [{x.lo95:.1f}, {x.hi95:.1f}]" if pd.notna(x.lo95) else ""), axis=1)
    t["cel"] = t.celula.str.replace(r"^.*->", "", regex=True)
    t["lin"] = t.celula.str.replace(r"->.*$", "", regex=True)
    print(t.pivot_table(index=["lin", "cel"], columns="metodo", values="v", aggfunc="first").to_string())
