"""Addendum 8.4 (replication of the earlier study's age result): turnout by age band and round, 2022 and 2026, from the
TSE perfil_comparecimento_abstencao files (per-UF members; BRASIL and ZZ skipped; DF dropped in both years because the
2022 archive has no DF member).

Usage: python -I 52_turnout_age.py <data_dir> <out_dir>
Before running: unzip -o -q data/perfil_comparecimento_abstencao_<Y>/perfil_comparecimento_abstencao_<Y>.zip
                "perfil_comparecimento_abstencao_<Y>_??.csv" -d data/perfil_comparecimento_abstencao_<Y>/extracted
Output: <out_dir>/52_comparecimento_idade.csv, <out_dir>/52_turnout_age.log
Age band = CD_FAIXA_ETARIA // 100 (lower bound in years; 1600 = 16, 7074 = 70-74), grouped as 16-17, 18-24, 25-34, ...,
60-69, 70+.
"""
import sys
from pathlib import Path
import duckdb
import pandas as pd

data, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = []
for y in (2022, 2026):
    g = str(data / f"perfil_comparecimento_abstencao_{y}/extracted/perfil_comparecimento_abstencao_{y}_*.csv")
    d = duckdb.sql(f"""SELECT CAST(NR_TURNO AS INT) turno, CAST(CD_FAIXA_ETARIA AS INT) // 100 idade,
        SUM(CAST(QT_APTOS AS BIGINT)) aptos, SUM(CAST(QT_COMPARECIMENTO AS BIGINT)) comp
        FROM read_csv('{g}', delim=';', header=true, all_varchar=true, encoding='latin-1')
        WHERE SG_UF NOT IN ('DF', 'ZZ', 'BR') GROUP BY 1, 2""").df()
    bins = [15, 17, 24, 34, 44, 59, 69, 200]
    labels = ["16-17", "18-24", "25-34", "35-44", "45-59", "60-69", "70+"]
    d["faixa"] = pd.cut(d.idade, bins=bins, labels=labels)
    a = d.dropna(subset=["faixa"]).groupby(["turno", "faixa"], observed=True)[["aptos", "comp"]].sum().reset_index()
    a["ano"] = y
    rows.append(a)
    print(y, "unparsed age codes:", sorted(d[d.faixa.isna()].idade.unique().tolist()))
A = pd.concat(rows)
A["comparecimento_pct"] = 100 * A.comp / A.aptos
W = A.pivot_table(index=["ano", "faixa"], columns="turno", values=["comparecimento_pct", "aptos"], observed=True)
W.columns = [f"{a}_{b}" for a, b in W.columns]
W["variacao_pp"] = W["comparecimento_pct_2"] - W["comparecimento_pct_1"]
W = W.reset_index()
D = W.pivot(index="faixa", columns="ano", values="variacao_pp")
D["dif_2026_2022"] = D[2026] - D[2022]
W.to_csv(out / "52_comparecimento_idade.csv", index=False)
with open(out / "52_turnout_age.log", "w") as f:
    for t in (W.round(2).to_string(index=False), D.round(2).to_string()):
        print(t); print(t, file=f)
