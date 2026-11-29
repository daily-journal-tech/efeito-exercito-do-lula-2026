"""Robustness of the H2 result (Janones's 2022 vote share in MG municipalities and the PT round-2 share, 2026 vs 2022).

Usage: python -I 33_janones_robustez.py <data_dir> <out_dir>
Re-uses the specification of 32_exposure.py (imported as a module from the scripts folder) and varies one thing at a time:
  base        as in 32_exposure.py
  sem_top1    drop municipalities above the 99th percentile of Janones 2022 share
  sem_ituiutaba_micro  drop the whole microrregião of Ituiutaba (his home town)
  log         proxy = log(share)
  rank        proxy = percentile rank of share
  cluster_meso  SE clustered by mesorregião (12 clusters in MG) and wild cluster bootstrap (Rademacher, 999 draws,
              seed 20261025) of the 2026-2022 difference, null imposed
  fe_meso     mesorregião fixed effects instead of microrregião
  unweighted  no weights
Output: <out_dir>/33_janones_robustez.csv, <out_dir>/33_janones_robustez.log
"""
import sys, importlib.util
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import norm

data, out = Path(sys.argv[1]), Path(sys.argv[2])
# load 32_exposure.py helpers without running its main body: exec only the definitions we need
src = (Path(__file__).parent / "32_exposure.py").read_text()
head = src.split("rows, difs = [], []")[0]
ns = {"__name__": "x"}
sys.argv = [sys.argv[0], str(data), str(out / "tmp_ignore")]
(out / "tmp_ignore").mkdir(exist_ok=True)
exec(compile(head, "32_exposure_head", "exec"), ns)
M, X1, CTRL, demean, stacked = ns["M"], ns["X1"], ns["CTRL"], ns["demean"], ns["stacked"]
log = open(out / "33_janones_robustez.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()

MG = M[M.uf == "MG"].copy()
itu = MG.loc[MG.nm_mun == "ITUIUTABA", "cd_microrregiao"].iloc[0]
q99 = MG.drop_duplicates("mun").janones_2022.quantile(0.99)
MG["log_j"] = np.log(MG.janones_2022)
MG["rank_j"] = MG.janones_2022.rank(pct=True)
MG["w1"] = 1.0
rows = []
def diff(m):
    b, V = m.params, m.cov_params()
    return b["z_2026"] - b["z_2022"], np.sqrt(V.loc["z_2026", "z_2026"] + V.loc["z_2022", "z_2022"] - 2 * V.loc["z_2026", "z_2022"])
variants = {
    "base": (MG, "janones_2022", "cd_microrregiao", "cd_microrregiao"),
    "sem_top1": (MG[MG.janones_2022 <= q99], "janones_2022", "cd_microrregiao", "cd_microrregiao"),
    "sem_ituiutaba_micro": (MG[MG.cd_microrregiao != itu], "janones_2022", "cd_microrregiao", "cd_microrregiao"),
    "log": (MG, "log_j", "cd_microrregiao", "cd_microrregiao"),
    "rank": (MG, "rank_j", "cd_microrregiao", "cd_microrregiao"),
    "cluster_meso": (MG, "janones_2022", "cd_microrregiao", "cd_mesorregiao"),
    "fe_meso": (MG, "janones_2022", "cd_mesorregiao", "cd_mesorregiao"),
}
for name, (df, proxy, fe, clu) in variants.items():
    for outcome in ("y_pt", "y_dT", "y_opp"):
        m, d = stacked(df, proxy, outcome, fe, (2022, 2026), CTRL, cluster=clu)
        e, s = diff(m)
        rows.append(dict(variante=name, desfecho=outcome, n_mun=d.mun.nunique(), n_clusters=d[clu].nunique(),
                         b2022=m.params["z_2022"], b2026=m.params["z_2026"], dif=e, se=s, lo95=e - 1.96 * s, hi95=e + 1.96 * s,
                         p=2 * norm.sf(abs(e / s))))
# unweighted
df = MG.copy(); df["aptos_orig"] = df.aptos; df["aptos"] = 1.0
m, d = stacked(df, "janones_2022", "y_pt", "cd_microrregiao", (2022, 2026), CTRL)
e, s = diff(m)
rows.append(dict(variante="unweighted", desfecho="y_pt", n_mun=d.mun.nunique(), n_clusters=d.cd_microrregiao.nunique(),
                 b2022=m.params["z_2022"], b2026=m.params["z_2026"], dif=e, se=s, lo95=e - 1.96 * s, hi95=e + 1.96 * s,
                 p=2 * norm.sf(abs(e / s))))

# wild cluster bootstrap, restricted (null: b2026 = b2022). Rademacher and Webb six-point weights; clusters =
# mesorregião (12) and microrregião (66). With 12 clusters and the proxy concentrated in one of them (Triângulo),
# the wild bootstrap is the conservative reference (MacKinnon & Webb 2017).
rng = np.random.default_rng(20261025)
m, d = stacked(MG, "janones_2022", "y_pt", "cd_microrregiao", (2022, 2026), CTRL)
d = d.copy(); d["g"] = d.ano.astype(str) + "_" + d.cd_microrregiao.astype(str)
Z = demean(d, ["y_pt", "z"] + X1 + CTRL, "aptos", "g")
X = pd.DataFrame(index=d.index)
for y in (2022, 2026):
    iy = (d.ano == y).astype(float)
    for c in ["z"] + X1 + CTRL:
        X[f"{c}_{y}"] = Z[c] * iy
Xr = X.drop(columns=["z_2022", "z_2026"]).assign(z_common=X.z_2022 + X.z_2026)
w = d.aptos.to_numpy(float); yv = Z.y_pt.to_numpy(float)
fit_r = sm.WLS(yv, Xr, weights=w).fit()
yhat_r, u_r = fit_r.fittedvalues.to_numpy(), fit_r.resid.to_numpy()
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
for clu_name in ("cd_mesorregiao", "cd_microrregiao"):
    cl = pd.factorize(d[clu_name])[0]; G = cl.max() + 1
    def tstat(yy):
        mm = sm.WLS(yy, X, weights=w).fit(cov_type="cluster", cov_kwds={"groups": cl})
        b, V = mm.params, mm.cov_params()
        return (b["z_2026"] - b["z_2022"]) / np.sqrt(V.loc["z_2026", "z_2026"] + V.loc["z_2022", "z_2022"] - 2 * V.loc["z_2026", "z_2022"])
    t_obs = tstat(yv)
    for wname, draw in (("rademacher", lambda: rng.choice([-1, 1], size=G)), ("webb", lambda: rng.choice(WEBB, size=G))):
        tb = np.array([tstat(yhat_r + u_r * draw()[cl]) for _ in range(999)])
        p_wild = (np.sum(np.abs(tb) >= abs(t_obs)) + 1) / (len(tb) + 1)
        rows.append(dict(variante=f"wild_{wname}_{clu_name}", desfecho="y_pt", n_mun=d.mun.nunique(), n_clusters=G,
                         b2022=np.nan, b2026=np.nan, dif=np.nan, se=np.nan, lo95=np.nan, hi95=np.nan, p=p_wild))
        p(f"wild cluster bootstrap {wname}, clusters {clu_name} (G={G}): t_obs {t_obs:.3f}, p {p_wild:.4f}")
R = pd.DataFrame(rows)
R.to_csv(out / "33_janones_robustez.csv", index=False)
pd.set_option("display.width", 220)
p(f"Ituiutaba microrregião code {itu}; 99th percentile of Janones 2022 share {q99:.2f}%")
p(R.round(4).to_string(index=False))
