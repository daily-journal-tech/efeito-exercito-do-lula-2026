"""Restricted wild cluster bootstrap (Webb six-point weights, microrregião clusters, 999 draws, seed 20261025) for the
four primary H2 tests: proxy in {Janones 2022 share, Janones 2018 share} x comparison in {2026-2022, 2026-2018}.
Same specification as 32_exposure.py (two-year stack). The analytic CR1 p-values of 32_exposure.py are anti-conservative
here: the proxy is concentrated in a few municipalities (Ituiutaba and its neighbours), which gives a few clusters high
leverage.

Usage: python -I 33b_janones_wild.py <data_dir> <out_dir>
Output: <out_dir>/33b_janones_wild.csv
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

data, out = Path(sys.argv[1]), Path(sys.argv[2])
src = (Path(__file__).parent / "32_exposure.py").read_text().split("rows, difs = [], []")[0]
ns = {"__name__": "x"}; tmp = out / "tmp_33b"; tmp.mkdir(exist_ok=True)
sys.argv = [sys.argv[0], str(data), str(tmp)]
exec(compile(src, "32_exposure_head", "exec"), ns)
M, X1, CTRL, demean = ns["M"], ns["X1"], ns["CTRL"], ns["demean"]
MG = M[M.uf == "MG"]
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(0.5), np.sqrt(0.5), 1, np.sqrt(1.5)])
rows = []
for proxy in ("janones_2022", "janones_2018"):
    for base in (2022, 2018):
        rng = np.random.default_rng(20261025)
        years = (base, 2026)
        d = MG[MG.ano.isin(years)].dropna(subset=[proxy, "y_pt", "cd_microrregiao"] + X1 + CTRL).copy()
        st = d.drop_duplicates("mun"); d["z"] = (d[proxy] - st[proxy].mean()) / st[proxy].std()
        d["g"] = d.ano.astype(str) + "_" + d.cd_microrregiao.astype(str)
        Z = demean(d, ["y_pt", "z"] + X1 + CTRL, "aptos", "g")
        X = pd.DataFrame(index=d.index)
        for y in years:
            iy = (d.ano == y).astype(float)
            for c in ["z"] + X1 + CTRL:
                X[f"{c}_{y}"] = Z[c] * iy
        w = d.aptos.to_numpy(float); yv = Z.y_pt.to_numpy(float)
        cl = pd.factorize(d.cd_microrregiao)[0]; G = cl.max() + 1
        a, b = "z_2026", f"z_{base}"
        def tstat(yy):
            m = sm.WLS(yy, X, weights=w).fit(cov_type="cluster", cov_kwds={"groups": cl})
            V = m.cov_params()
            return (m.params[a] - m.params[b]) / np.sqrt(V.loc[a, a] + V.loc[b, b] - 2 * V.loc[a, b]), m.params[a] - m.params[b]
        t0, dif = tstat(yv)
        fr = sm.WLS(yv, X.drop(columns=[a, b]).assign(zc=X[a] + X[b]), weights=w).fit()
        yh, u = fr.fittedvalues.to_numpy(), fr.resid.to_numpy()
        tb = np.array([tstat(yh + u * rng.choice(WEBB, size=G)[cl])[0] for _ in range(999)])
        pw = (np.sum(np.abs(tb) >= abs(t0)) + 1) / 1000
        rows.append(dict(proxy=proxy, comparacao=f"2026-{base}", dif=dif, t_cr1=t0, p_wild_webb_micro=pw, G=G))
        print(rows[-1])
pd.DataFrame(rows).to_csv(out / "33b_janones_wild.csv", index=False)
import shutil; shutil.rmtree(tmp, ignore_errors=True)
