"""The four figures of the notes (PNG, labels in Brazilian Portuguese). Palette: reference categorical slots of the
dataviz skill (blue #257de0, orange #f47230, aqua #00b894, yellow #f2a600), sequential blue for the heatmap.

Usage: python -I 40_figures.py <data_dir> <out_dir>
Output: <out_dir>/fig1_pesquisas_canal.png, fig2_transicao_2026_2022.png, fig3_comparecimento_por_ciclo.png,
        fig4_janones_residuo.png
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

data, out = Path(sys.argv[1]), Path(sys.argv[2])
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": TXT2, "axes.labelcolor": TXT, "xtick.color": TXT2,
                     "ytick.color": TXT2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "lines.linewidth": 2})

# ---------- Figure 1: polls and follower growth (two panels, shared x; no dual axis) ----------
pol = pd.read_csv(out / "34_pesquisas_ajustadas_fe.csv", parse_dates=["mid"])
lev = pd.read_csv(out / "34_niveis_semanais_fe.csv")
fol = pd.read_csv(data / "canal_seguidores/seguidores.csv", parse_dates=["data"])
fig, (a1, a2) = plt.subplots(2, 1, figsize=(9, 7.2), sharex=True, gridspec_kw={"height_ratios": [3, 1.6]})
a1.scatter(pol.mid, pol.y_ajustado_fe, s=26, color=BLUE, alpha=0.45, edgecolor="white", linewidth=0.8, zorder=3,
           label="Pesquisa, corrigida pelo efeito de instituto")
weeks = [("2026-10-05", "2026-10-11"), ("2026-10-12", "2026-10-18"), ("2026-10-19", "2026-10-24")]
for (a, b), (_, r) in zip(weeks, lev.iterrows()):
    a_, b_ = pd.Timestamp(a), pd.Timestamp(b) + pd.Timedelta(hours=23)
    a1.fill_between([a_, b_], r.lo95, r.hi95, color=BLUE, alpha=0.15, linewidth=0)
    a1.plot([a_, b_], [r.nivel, r.nivel], color=BLUE, linewidth=2.5, zorder=4)
    a1.text(b_, r.nivel + 0.15, f"{r.nivel:.1f}".replace(".", ","), color=TXT, fontsize=9, ha="right", va="bottom")
a1.axhline(51.785, color=TXT2, linestyle="--", linewidth=1.2)
a1.text(pd.Timestamp("2026-10-05"), 51.9, "Resultado oficial: 51,8%", color=TXT2, fontsize=9, va="bottom")
a1.axhline(50, color=GRID, linewidth=1)
a1.set_ylabel("Lula, % dos votos de Lula + Flávio")
a1.set_ylim(45.5, 53)
a1.set_title("Pesquisas de 2º turno subiram para Lula na 2ª semana; na 3ª, com o canal dobrando, ficaram paradas",
             loc="left", fontsize=11, color=TXT)
a1.legend(loc="upper right", frameon=False, fontsize=9, bbox_to_anchor=(1, 0.93))
events = [("2026-10-11", "suspensão do canal"), ("2026-10-14", "6x1 aprovada"), ("2026-10-18", "debate Band"),
          ("2026-10-22", "live Lula-Janones"), ("2026-10-23", "debate Globo")]
for dt, lab in events:
    for ax in (a1, a2):
        ax.axvline(pd.Timestamp(dt), color=TXT2, linewidth=0.8, linestyle=":", zorder=1)
    a1.text(pd.Timestamp(dt) + pd.Timedelta(hours=(10 if dt == "2026-10-23" else -2)), 45.7, lab, rotation=90, fontsize=8,
            color=TXT2, ha=("left" if dt == "2026-10-23" else "right"), va="bottom")
a2.plot(fol.data, fol.seguidores_mi, color=ORANGE, marker="o", markersize=5, markeredgecolor="white")
a2.set_ylabel("Seguidores do canal\n(milhões)")
a2.set_ylim(0, 12)
a2.text(fol.data.iloc[-1], fol.seguidores_mi.iloc[-1] + 0.6, "10,8 mi", ha="right", fontsize=9, color=TXT)
a2.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
a2.set_xlim(pd.Timestamp("2026-10-04"), pd.Timestamp("2026-10-26"))
fig.text(0.01, 0.005, "Fontes: pesquisas_2026.csv (57 pesquisas, 21 institutos); seguidores de fontes diversas (TSE, imprensa), sem método comum.\n"
         "Faixa: IC 95% da média semanal (efeitos fixos de instituto).", fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.035, 1, 1))
fig.savefig(out / "fig1_pesquisas_canal.png", dpi=160); plt.close(fig)

# ---------- Figure 2: transition matrices 2026 vs 2022 (UF-stratified constrained Goodman) ----------
mf = [f for f in (out / "21_ei_matrizes_2026_2022.csv",) if f.exists()]
if mf:
    M = pd.read_csv(mf[0])
    sel = M[(M.metodo == "cls") & (M.unidade == "secao") & (M.peso == "aptos") & (M.estrato == "uf")]
    cols = ["pt", "opp", "bn", "abst"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.8))
    for ax, y in zip(axes, (2026, 2022)):
        s = sel[sel.ano == y]
        rows = ["pt", "opp", "t1", "t2", "t3", "oth", "bn", "abst"]
        names = s.drop_duplicates("linha").set_index("linha").linha_nome
        lab = {"oth": "Outros", "bn": "Branco/nulo", "abst": "Abstenção"}
        mat = np.array([[100 * s[(s.linha == r) & (s.coluna == c)].beta.iloc[0] for c in cols] for r in rows])
        lo = np.array([[100 * s[(s.linha == r) & (s.coluna == c)].lo95.iloc[0] for c in cols] for r in rows])
        hi = np.array([[100 * s[(s.linha == r) & (s.coluna == c)].hi95.iloc[0] for c in cols] for r in rows])
        ax.imshow(mat, cmap=matplotlib.colors.LinearSegmentedColormap.from_list("b", ["#ffffff", "#cce3fd", "#519ced", "#1757ac"]),
                  vmin=0, vmax=100, aspect="auto")
        for i in range(len(rows)):
            for j in range(4):
                v = mat[i, j]
                ax.text(j, i, f"{v:.0f}\n[{lo[i,j]:.0f}–{hi[i,j]:.0f}]", ha="center", va="center", fontsize=7.5,
                        color="white" if v > 60 else TXT)
        n2 = {2026: ("Lula", "Flávio"), 2022: ("Lula", "Bolsonaro")}[y]
        ax.set_xticks(range(4), [n2[0], n2[1], "Branco/nulo", "Abstenção"])
        ax.set_yticks(range(len(rows)), [lab.get(r, names.get(r, r)) for r in rows])
        ax.set_title(f"{y}: do 1º turno (linhas) ao 2º (colunas), %", loc="left", fontsize=10, color=TXT)
        ax.grid(False); ax.tick_params(length=0)
        for sp in ax.spines.values(): sp.set_visible(False)
    fig.text(0.01, 0.01, "Goodman com restrições (0 a 1, linhas somam 100%), ajustado por UF e agregado; seções, ponderado por eleitorado.\n"
             "Entre colchetes: IC 95% por bootstrap de municípios. Inferência ecológica: descreve seções, não pessoas.",
             fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(out / "fig2_transicao_2026_2022.png", dpi=160); plt.close(fig)

# ---------- Figure 3: turnout change vs PT round-1 share, within municipality, by cycle ----------
B = pd.read_csv(out / "31_bins_comparecimento.csv")
fig, ax = plt.subplots(figsize=(8.5, 5))
colors = {2026: BLUE, 2022: ORANGE, 2018: AQUA, 2014: YELLOW}
names = {2026: "2026 (Lula)", 2022: "2022 (Lula)", 2018: "2018 (Haddad)", 2014: "2014 (Dilma)"}
for y in (2026, 2022, 2018, 2014):
    b = B[B.ano == y]
    ax.plot(b.pt1, b.dT, color=colors[y], marker="o", markersize=4, markeredgecolor="white", label=names[y])
    ax.text(b.pt1.iloc[-1] + 0.8, b.dT.iloc[-1], names[y], color=TXT, fontsize=9, va="center")
ax.axhline(0, color=TXT2, linewidth=1)
ax.set_xlabel("Votos do candidato do PT no 1º turno, % dos válidos da seção (média do município somada)")
ax.set_ylabel("Variação do comparecimento entre turnos (p.p. do eleitorado)")
ax.set_title("Só em 2026 o comparecimento subiu mais nas seções mais petistas do mesmo município", loc="left", fontsize=11, color=TXT)
ax.legend(frameon=False, fontsize=9, loc="upper left")
ax.set_xlim(right=B.pt1.max() + 12)
fig.text(0.01, 0.01, "20 grupos de seções por ciclo, dentro do município (efeito fixo), ponderado por eleitorado. Seções do Brasil com 50+ eleitores.",
         fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(out / "fig3_comparecimento_por_ciclo.png", dpi=160); plt.close(fig)

# ---------- Figure 4: Janones 2022 share vs residual PT round-2 share, MG, 2022 and 2026 ----------
Rz = pd.read_csv(out / "32_residuos_mg.csv")
fig, ax = plt.subplots(figsize=(8.5, 5))
for y, col in ((2026, BLUE), (2022, ORANGE)):
    d = Rz[Rz.ano == y].copy()
    d["bin"] = pd.qcut(d.janones_2022, 15, labels=False)
    g = d.groupby("bin").apply(lambda x: pd.Series({"x": np.average(x.janones_2022, weights=x.aptos),
                                                    "r": np.average(x.resid, weights=x.aptos)}))
    ax.plot(g.x, g.r, color=col, marker="o", markersize=5, markeredgecolor="white", label=f"Lula no 2º turno de {y}")
    ax.text(g.x.iloc[-1] * 1.05, g.r.iloc[-1], str(y), color=TXT, fontsize=9, va="center")
ax.set_xscale("log")
ax.set_xticks([1, 2, 3, 5, 10], ["1%", "2%", "3%", "5%", "10%"])
ax.axhline(0, color=TXT2, linewidth=1)
ax.set_xlabel("Voto em André Janones para deputado federal em 2022 (% dos válidos do município, escala log)")
ax.set_ylabel("Resíduo da fatia de Lula no 2º turno\n(p.p. do eleitorado)")
ax.set_title("Em Minas, a base de Janones pesou um pouco mais para Lula em 2026, com muito ruído", loc="left", fontsize=11, color=TXT)
ax.legend(frameon=False, fontsize=9, loc="upper left")
fig.text(0.01, 0.01, "853 municípios em 15 grupos. Resíduo após composição do 1º turno, controles e efeito fixo de microrregião.\n"
         "Diferença 2026−2022: +0,11 p.p. por desvio-padrão; p = 0,15 no bootstrap selvagem (66 microrregiões).", fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.savefig(out / "fig4_janones_residuo.png", dpi=160); plt.close(fig)
print("figures written")
