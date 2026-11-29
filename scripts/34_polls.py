"""H5, timing: house-effect-adjusted average of runoff polls (Lula vs Flávio), 05/10 to 24/10/2026, and whether its
movements line up with the channel's follower growth or with other dated events.

Usage: python -I 34_polls.py <polls_csv> <out_dir>
Input : pesquisas_2026.csv from the polls researcher (round_asked == 2 rows)
Output: <out_dir>/34_media_pesquisas.csv  daily posterior mean and 95% interval of the Lula two-candidate share
        <out_dir>/34_casas.csv            house effects (pp)
        <out_dir>/34_contrastes.csv       changes of the average between dated windows, with 95% intervals
        <out_dir>/34_polls.log

Model (linear Gaussian, solved in closed form):
  y_i = 100 * Lula / (Lula + Flávio) in poll i (total-vote columns; the two-candidate share needs no assumption about
        how each house treats undecided and blank votes)
  y_i = mu[t_i] + h[house_i] + e_i,  t_i = midpoint of fieldwork (day)
  mu[t] - mu[t-1] ~ N(0, s_w^2)   daily random walk
  h ~ N(0, s_h^2), with the constraint that the house effects average to zero over polls (the average is anchored
        to the mean pollster, NOT to the true result: a common bias of all houses is not identified)
  e_i ~ N(0, deff * p(1-p)/n_i + tau^2), deff = 1.5, n_i = sample * (Lula + Flávio)/100
  s_w, s_h, tau chosen by maximising the marginal likelihood on a grid.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from itertools import product

src, out = Path(sys.argv[1]), Path(sys.argv[2])
log = open(out / "34_polls.log", "w")
def p(*a):
    print(*a); print(*a, file=log); log.flush()

d = pd.read_csv(src)
d = d[(d.round_asked == 2)].copy()
d["fs"] = pd.to_datetime(d.field_start); d["fe"] = pd.to_datetime(d.field_end)
d["mid"] = d.fs + (d.fe - d.fs) / 2
d = d[d.fs >= "2026-10-05"]  # fieldwork entirely after the first round
# the second Nexus row of 23-24/10 has an unstated scenario (polls notes); drop it
d = d[~((d.institute == "Nexus") & (d.lula_total < 40))]
d["house"] = d.institute.str.replace(r"\s*\(.*\)", "", regex=True).str.strip()
d["y"] = 100 * d.lula_total / (d.lula_total + d.flavio_total)
d["n_eff"] = d.n * (d.lula_total + d.flavio_total) / 100
d["s2"] = 1.5 * d.y * (100 - d.y) / d.n_eff
p(f"{len(d)} post-first-round runoff polls from {d.house.nunique()} houses, fieldwork {d.fs.min().date()} to {d.fe.max().date()}")
days = pd.date_range("2026-10-05", "2026-10-25", freq="D")
T = len(days); houses = sorted(d.house.unique()); H = len(houses)
ti = ((d.mid.dt.normalize() - days[0]).dt.days).clip(0, T - 1).to_numpy()
hi = d.house.map({h: k for k, h in enumerate(houses)}).to_numpy()
y = d.y.to_numpy(); s2 = d.s2.to_numpy()
n = len(y)
A = np.zeros((n, T + H)); A[np.arange(n), ti] = 1; A[np.arange(n), T + hi] = 1
# sum-to-zero over polls of house effects, imposed as a heavily weighted pseudo-observation
cnt = np.bincount(hi, minlength=H)
c = np.zeros(T + H); c[T:] = cnt / cnt.sum()
Dw = np.zeros((T - 1, T + H))
for t in range(T - 1):
    Dw[t, t], Dw[t, t + 1] = -1, 1

def posterior(sw, sh, tau):
    R = 1 / (s2 + tau ** 2)
    P = A.T @ (A * R[:, None])
    P += Dw.T @ Dw / sw ** 2
    P[T:, T:] += np.eye(H) / sh ** 2
    P += np.outer(c, c) * 1e8
    P[:T, :T] += np.eye(T) * 1e-6  # vague prior on the level
    b = A.T @ (R * y) + np.zeros(T + H)
    b[:T] += 1e-6 * 50
    V = np.linalg.inv(P); m = V @ b
    return m, V

def marglik(sw, sh, tau):
    # marginal likelihood of y under the Gaussian prior (level vague): computed via the prior covariance of A theta
    # prior on mu: random walk from a vague start; approximate the start with variance 25 around 50
    Kmu = np.add.outer(np.arange(T), np.zeros(T)); Kmu = np.minimum(Kmu, Kmu.T) * sw ** 2 + 25.0
    Kh = np.eye(H) * sh ** 2
    S = Kmu[np.ix_(ti, ti)] + Kh[np.ix_(hi, hi)] + np.diag(s2 + tau ** 2)
    r = y - 50.0
    sign, ld = np.linalg.slogdet(S)
    return -0.5 * (ld + r @ np.linalg.solve(S, r))

grid = list(product([0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.8], [0.25, 0.5, 1.0, 1.5, 2.0, 3.0], [0.0, 0.5, 1.0, 1.5]))
ll = [(marglik(*g), g) for g in grid]
best = max(ll)[1]
prof = pd.DataFrame([dict(sw=g[0], sh=g[1], tau=g[2], loglik=l) for l, g in ll]).groupby("sw").loglik.max()
p("profile log-likelihood over the daily random-walk SD s_w:"); p((prof - prof.max()).round(2).to_string())
p("hyperparameters (s_w per day, s_h, tau), by marginal likelihood:", best)
m, V = posterior(*best)
mu, se = m[:T], np.sqrt(np.diag(V)[:T])
avg = pd.DataFrame({"dia": days.date, "media": mu, "lo95": mu - 1.96 * se, "hi95": mu + 1.96 * se})
avg.to_csv(out / "34_media_pesquisas.csv", index=False)
hh = pd.DataFrame({"instituto": houses, "efeito_casa_pp": m[T:], "se": np.sqrt(np.diag(V)[T:]), "n_pesquisas": cnt})
hh.sort_values("efeito_casa_pp").to_csv(out / "34_casas.csv", index=False)
p(avg.round(2).to_string(index=False))
p(hh.sort_values("efeito_casa_pp").round(2).to_string(index=False))

def contrast(a, b, label):
    ia, ib = (pd.Timestamp(a) - days[0]).days, (pd.Timestamp(b) - days[0]).days
    v = np.zeros(T + H); v[ib] = 1; v[ia] = -1
    e = v @ m; s = np.sqrt(v @ V @ v)
    return dict(contraste=label, de=a, ate=b, mudanca_pp=e, lo95=e - 1.96 * s, hi95=e + 1.96 * s, se=s)
C = pd.DataFrame([
    contrast("2026-10-06", "2026-10-11", "semana 1: canal de ~55 mil (05/10) a 3,3 milhões (11/10)"),
    contrast("2026-10-11", "2026-10-17", "semana 2: 3,3 a ~5 milhões; 6x1 aprovada (14/10) e promulgada (16/10); PF sobre Flávio (14 e 17/10)"),
    contrast("2026-10-17", "2026-10-23", "semana 3: ~5 a ~10 milhões; debate Band (18/10), live Lula-Janones (22/10), debate Globo (23/10)"),
    contrast("2026-10-06", "2026-10-23", "janela inteira"),
    contrast("2026-10-20", "2026-10-23", "20 a 23/10: canal de ~5,5 a ~10 milhões"),
])
C.to_csv(out / "34_contrastes.csv", index=False)
p(C.round(2).to_string(index=False))
final = 100 * 64256232 / (64256232 + 59826041)
v = np.zeros(T + H); v[T - 2] = 1  # 24/10
p(f"average on 24/10: {v @ m:.2f} (95% {v @ m - 1.96*np.sqrt(v@V@v):.2f} to {v @ m + 1.96*np.sqrt(v@V@v):.2f}); "
  f"official result {final:.2f}; difference {final - v @ m:.2f} pp")
# power: SE of a one-week change, and minimum detectable effect at 80% power, 5% two-sided
p(f"SE of a 6-day change in the average: {C.se.iloc[:3].mean():.2f} pp -> MDE (80% power) {2.8*C.se.iloc[:3].mean():.2f} pp")
# sensitivity: every grid point within 2 log-lik units of the best
alts = [g for l, g in ll if l > max(ll)[0] - 2]
rows = []
for g in alts:
    mm, VV = posterior(*g)
    for a, b in (("2026-10-06", "2026-10-11"), ("2026-10-11", "2026-10-17"), ("2026-10-17", "2026-10-23")):
        ia, ib = (pd.Timestamp(a) - days[0]).days, (pd.Timestamp(b) - days[0]).days
        vv = np.zeros(T + H); vv[ib] = 1; vv[ia] = -1
        rows.append(dict(sw=g[0], sh=g[1], tau=g[2], de=a, ate=b, mudanca=vv @ mm, se=np.sqrt(vv @ VV @ vv)))
p("sensitivity to hyperparameters within 2 log-likelihood units:")
p(pd.DataFrame(rows).round(2).to_string(index=False))
d[["institute", "house", "fs", "fe", "mid", "n", "lula_total", "flavio_total", "y"]].to_csv(out / "34_pesquisas_usadas.csv", index=False)

# Transparent alternative: house fixed effects + one mean per week (05-11, 12-18, 19-24 Oct by fieldwork midpoint),
# WLS with weights 1/s2, HC1 SE; within-house identification of the weekly changes.
import statsmodels.formula.api as smf
d["semana"] = pd.cut(d.mid, pd.to_datetime(["2026-10-04 00:00", "2026-10-11 23:59", "2026-10-18 23:59", "2026-10-25 00:00"]),
                     labels=["s1", "s2", "s3"])
fe = smf.wls("y ~ semana + house", data=d, weights=1 / d.s2).fit(cov_type="HC1")
k2, k3 = "semana[T.s2]", "semana[T.s3]"
V = fe.cov_params()
rows = [dict(contraste="semana 2 - semana 1 (efeitos fixos de instituto)", mudanca_pp=fe.params[k2], se=np.sqrt(V.loc[k2, k2])),
        dict(contraste="semana 3 - semana 2 (efeitos fixos de instituto)", mudanca_pp=fe.params[k3] - fe.params[k2],
             se=np.sqrt(V.loc[k3, k3] + V.loc[k2, k2] - 2 * V.loc[k2, k3])),
        dict(contraste="semana 3 - semana 1 (efeitos fixos de instituto)", mudanca_pp=fe.params[k3], se=np.sqrt(V.loc[k3, k3]))]
W = pd.DataFrame(rows); W["lo95"] = W.mudanca_pp - 1.96 * W.se; W["hi95"] = W.mudanca_pp + 1.96 * W.se
W.to_csv(out / "34_contrastes_fe.csv", index=False)
p("\npolls per week:", d.semana.value_counts().sort_index().to_dict(), "| houses with polls in 2+ weeks:",
  int((d.groupby("house").semana.nunique() > 1).sum()))
p(W.round(2).to_string(index=False))

# weekly levels of the fixed-effects model, at the poll-weighted average house (for the figure), and house-adjusted polls
lev = []
for wk in ("s1", "s2", "s3"):
    dd = d.copy(); dd["semana"] = pd.Categorical([wk] * len(dd), categories=["s1", "s2", "s3"])
    import patsy
    Xd = patsy.build_design_matrices([patsy.dmatrices("y ~ semana + house", d, return_type="dataframe")[1].design_info], dd)[0]
    Xd = np.asarray(Xd); xbar = Xd.mean(0)
    est = xbar @ fe.params.to_numpy(); se = np.sqrt(xbar @ fe.cov_params().to_numpy() @ xbar)
    lev.append(dict(semana=wk, nivel=est, lo95=est - 1.96 * se, hi95=est + 1.96 * se))
LV = pd.DataFrame(lev); LV.to_csv(out / "34_niveis_semanais_fe.csv", index=False)
p("\nweekly levels (FE model, poll-weighted average house):"); p(LV.round(2).to_string(index=False))
house_fe = {h: fe.params.get(f"house[T.{h}]", 0.0) for h in d.house.unique()}
mean_h = np.mean([house_fe[h] for h in d.house])
d["y_ajustado_fe"] = d.y - d.house.map(house_fe) + mean_h
d[["house", "mid", "y", "y_ajustado_fe", "semana"]].to_csv(out / "34_pesquisas_ajustadas_fe.csv", index=False)
