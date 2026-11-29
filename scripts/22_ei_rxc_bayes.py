"""Bayesian RxC ecological inference (Rosen, Jiang, King & Tanner 2001 multinomial-Dirichlet, PyEI
'multinomial-dirichlet-modified') on a simple random sample of sections, as a bounded, unit-heterogeneous
counterpart to the Goodman fits in 21_ei.py.

Usage: python -I 22_ei_rxc_bayes.py <data_dir> <out_dir> <year> <n_sections> <draws> <tune> [chains]
Output: <out_dir>/22_rxc_<year>.csv: posterior mean and 95% credible interval of the aggregate transition share
        (round-1 row r -> round-2 column c) over the sampled sections, plus Goodman constrained least squares on
        the same sample for comparison; <out_dir>/22_rxc_<year>.log (sampler diagnostics: r_hat, ESS, divergences).

Unlike Goodman, each section has its own transition matrix drawn from a common Dirichlet; the multinomial
likelihood respects the deterministic bounds of every section. Sample: seed 20261025. The model is still an
assumption (exchangeable sections, Dirichlet heterogeneity); its intervals are model-based, not design-based.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import duckdb

data, out, year = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3])
n, draws, tune = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
chains = int(sys.argv[7]) if len(sys.argv) > 7 else 2
ROWS = ["pt", "opp", "t1", "t2", "t3", "oth", "bn", "abst"]
COLS = ["pt", "opp", "bn", "abst"]
df = duckdb.connect().execute(f"""SELECT * FROM '{data}/derived_tse/panel_secao_{year}.parquet'
    WHERE aptos >= 50 AND aptos = aptos2 AND uf <> 'ZZ'""").df()
df = df.sample(n=n, random_state=20261025).reset_index(drop=True)
Xc = df[[f"r1_{r}" for r in ROWS]].to_numpy(float); Yc = df[[f"r2_{c}" for c in COLS]].to_numpy(float)
N = Xc.sum(1).astype(int)
X = Xc / N[:, None]; Y = Yc / N[:, None]
import pymc as pm
from pyei.r_by_c import RowByColumnEI
ei = RowByColumnEI(model_name="multinomial-dirichlet-modified", pareto_scale=8, pareto_shape=2)
ei.fit(X.T, Y.T, N, demographic_group_names=ROWS, candidate_names=COLS, draws=draws, tune=tune,
       chains=chains, cores=chains, random_seed=20261025, target_accept=0.95, progressbar=False)
tr = ei.sim_trace
b = tr.posterior["b"].stack(s=("chain", "draw")).transpose("s", ...).values  # S x n x r x c
w = Xc[None, :, :, None]  # counts of each round-1 row in each section
agg = (b * w).sum(1) / Xc.sum(0)[None, :, None]  # S x r x c
import arviz as az
summ = az.summary(tr, var_names=["phi", "kappa"])
div = int(tr.sample_stats["diverging"].sum())
with open(out / f"22_rxc_{year}.log", "w") as f:
    f.write(f"year {year}, sections {n}, draws {draws}, tune {tune}, chains {chains}, divergences {div}\n")
    f.write(f"max r_hat (phi, kappa) {summ['r_hat'].max():.3f}, min ess_bulk {summ['ess_bulk'].min():.0f}\n")
    f.write(summ.to_string())
# Goodman constrained LS on the same sample, for comparison
sys.path.insert(0, str(Path(__file__).parent))
from scipy.optimize import minimize
A = (X * N[:, None]).T @ X; B = (X * N[:, None]).T @ Y
R, C = len(ROWS), len(COLS)
cons = [{"type": "eq", "fun": (lambda v, r=r: v.reshape(R, C)[r].sum() - 1)} for r in range(R)]
res = minimize(lambda v: np.sum(v.reshape(R, C) * (A @ v.reshape(R, C))) - 2 * np.sum(B * v.reshape(R, C)),
               np.full(R * C, 0.25), method="SLSQP", bounds=[(0, 1)] * (R * C), constraints=cons,
               options={"maxiter": 1000, "ftol": 1e-14})
g = res.x.reshape(R, C)
rows = []
for i, r in enumerate(ROWS):
    for j, c in enumerate(COLS):
        rows.append(dict(ano=year, linha=r, coluna=c, media=agg[:, i, j].mean(), lo95=np.percentile(agg[:, i, j], 2.5),
                         hi95=np.percentile(agg[:, i, j], 97.5), goodman_cls_mesma_amostra=g[i, j], n_secoes=n,
                         divergencias=div, rhat_max=float(summ["r_hat"].max())))
res = pd.DataFrame(rows)
res.to_csv(out / f"22_rxc_{year}.csv", index=False)
pd.set_option("display.width", 200)
print(open(out / f"22_rxc_{year}.log").read().splitlines()[:2])
print(res.assign(**{k: (100 * res[k]).round(1) for k in ["media", "lo95", "hi95", "goodman_cls_mesma_amostra"]})
      .drop(columns=["ano", "n_secoes", "divergencias", "rhat_max"]).to_string(index=False))
