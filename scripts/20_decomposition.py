"""Accounting decomposition of the between-round change, national, by region and by state, for each year.

Usage: python -I 20_decomposition.py <data_dir> <out_dir>
Input : <data_dir>/derived_tse/panel_secao_<Y>.parquet, Y in 2014 2018 2022 2026
Output: <out_dir>/20_decomposicao_nacional.csv, <out_dir>/20_decomposicao_uf.csv, printed summary.

Identity (exact, same registered electorate in both rounds):
  dPT + dOPP = ELIM + (BN1 - BN2) + (ABST1 - ABST2)
where ELIM = round-1 votes of every eliminated candidate. This says how many ballots were "freed" and from which
pool; it does NOT say who moved where (that is the transition matrix in 21_ei.py).
"""
import sys
from pathlib import Path
import duckdb
import pandas as pd

data, out = Path(sys.argv[1]), Path(sys.argv[2])
con = duckdb.connect()
rows, ufrows = [], []
for y in (2014, 2018, 2022, 2026):
    f = data / f"derived_tse/panel_secao_{y}.parquet"
    q = """SUM(aptos) aptos, SUM(r1_pt) pt1, SUM(r1_opp) opp1, SUM(r1_t1+r1_t2+r1_t3+r1_oth) elim, SUM(r1_bn) bn1,
           SUM(r1_abst) abst1, SUM(r2_pt) pt2, SUM(r2_opp) opp2, SUM(r2_bn) bn2, SUM(r2_abst) abst2"""
    for level, grp in (("BR", "'BR'"), ("regiao", "COALESCE(regiao, 'Exterior')"), ("uf", "uf")):
        df = con.execute(f"SELECT {grp} unidade, {q} FROM '{f}' GROUP BY 1 ORDER BY 1").df()
        df.insert(0, "nivel", level); df.insert(0, "ano", y)
        (rows if level != "uf" else ufrows).append(df)
nat = pd.concat(rows, ignore_index=True)
uf = pd.concat(ufrows, ignore_index=True)
for df in (nat, uf):
    df["d_pt"] = df.pt2 - df.pt1
    df["d_opp"] = df.opp2 - df.opp1
    df["freed_bn"] = df.bn1 - df.bn2
    df["freed_abst"] = df.abst1 - df.abst2
    df["check"] = df.d_pt + df.d_opp - (df.elim + df.freed_bn + df.freed_abst)
    v1 = df.pt1 + df.opp1 + df.elim
    v2 = df.pt2 + df.opp2
    df["pt_valid1"] = 100 * df.pt1 / v1
    df["pt_valid2"] = 100 * df.pt2 / v2
    df["opp_valid1"] = 100 * df.opp1 / v1
    df["turnout1"] = 100 * (1 - df.abst1 / df.aptos)
    df["turnout2"] = 100 * (1 - df.abst2 / df.aptos)
    df["d_turnout_pp"] = df.turnout2 - df.turnout1
    df["margin2_votes"] = df.pt2 - df.opp2
    df["pt_share_of_gains"] = 100 * df.d_pt / (df.d_pt + df.d_opp)
    df["pt_gain_over_pool"] = 100 * df.d_pt / (df.elim + df.freed_bn + df.freed_abst)
assert (nat.check == 0).all() and (uf.check == 0).all()
nat.to_csv(out / "20_decomposicao_nacional.csv", index=False)
uf.to_csv(out / "20_decomposicao_uf.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
b = nat[nat.nivel == "BR"].set_index("ano")
print(b[["aptos", "pt1", "opp1", "elim", "bn1", "abst1", "pt2", "opp2", "bn2", "abst2"]].astype(int).T)
print(b[["d_pt", "d_opp", "elim", "freed_bn", "freed_abst", "margin2_votes"]].astype(int).T)
print(b[["pt_valid1", "opp_valid1", "pt_valid2", "turnout1", "turnout2", "d_turnout_pp", "pt_share_of_gains", "pt_gain_over_pool"]].round(3).T)
r = nat[nat.nivel == "regiao"]
print(r[["ano", "unidade", "d_pt", "d_opp", "elim", "freed_bn", "freed_abst", "d_turnout_pp", "pt_share_of_gains"]].round(2).to_string(index=False))
