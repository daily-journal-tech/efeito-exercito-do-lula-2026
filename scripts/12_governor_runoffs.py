"""States with a concurrent governor runoff in each presidential runoff (a confounder for between-round turnout).
Usage: python -I 12_governor_runoffs.py <data_dir> <out_dir>
Reads detalhe_votacao_secao_<Y>_BRASIL.csv (CD_CARGO = 3, NR_TURNO = 2). Output: <out_dir>/12_governador_2turno.csv
"""
import sys
from pathlib import Path
import duckdb
import pandas as pd
data, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = []
for y in (2014, 2018, 2022, 2026):
    f = data / f"detalhe_votacao_secao_{y}/extracted/detalhe_votacao_secao_{y}_BRASIL.csv"
    ufs = [r[0] for r in duckdb.sql(f"""SELECT DISTINCT SG_UF FROM read_csv('{f}', delim=';', header=true, all_varchar=true,
          encoding='latin-1') WHERE CAST(NR_TURNO AS INT)=2 AND CAST(CD_CARGO AS INT)=3 ORDER BY 1""").fetchall()]
    rows.append(dict(ano=y, n_ufs=len(ufs), ufs=" ".join(ufs)))
    print(y, len(ufs), ufs)
pd.DataFrame(rows).to_csv(out / "12_governador_2turno.csv", index=False)
