"""Converts the TSE section-level CSVs (president only, CD_CARGO = 1) to Parquet.

Usage: python -I 10_section_parquet.py <data_dir> <year>
Reads  <data_dir>/votacao_secao_<Y>_BR/extracted/votacao_secao_<Y>_BR.csv
       <data_dir>/detalhe_votacao_secao_<Y>/extracted/detalhe_votacao_secao_<Y>_BRASIL.csv
Writes <data_dir>/derived_tse/votos_secao_<Y>.parquet    (uf, mun, zona, secao, turno, nr, nome, votos)
       <data_dir>/derived_tse/detalhe_secao_<Y>.parquet  (uf, mun, zona, secao, turno, aptos, comp, abst, brancos, nulos, ...)
Both CSVs are Latin-1, semicolon-separated, quoted.
"""
import sys
from pathlib import Path
import duckdb

data, year = Path(sys.argv[1]), int(sys.argv[2])
out = data / "derived_tse"
out.mkdir(exist_ok=True)
con = duckdb.connect()
con.execute("SET threads TO 4; SET memory_limit = '6GB'")
vot = data / f"votacao_secao_{year}_BR/extracted/votacao_secao_{year}_BR.csv"
det = data / f"detalhe_votacao_secao_{year}/extracted/detalhe_votacao_secao_{year}_BRASIL.csv"
opts = "delim=';', quote='\"', header=true, all_varchar=true, encoding='latin-1'"

con.execute(f"""
COPY (
  SELECT SG_UF AS uf, CAST(CD_MUNICIPIO AS INT) AS mun, CAST(NR_ZONA AS INT) AS zona,
         CAST(NR_SECAO AS INT) AS secao, CAST(NR_TURNO AS INT) AS turno,
         CAST(NR_VOTAVEL AS INT) AS nr, any_value(NM_VOTAVEL) AS nome,
         SUM(CAST(QT_VOTOS AS BIGINT)) AS votos
  FROM read_csv('{vot}', {opts})
  WHERE CAST(CD_CARGO AS INT) = 1
  GROUP BY ALL
) TO '{out}/votos_secao_{year}.parquet' (FORMAT parquet)
""")

cols = [c[0] for c in con.execute(f"DESCRIBE SELECT * FROM read_csv('{det}', {opts})").fetchall()]
extra = []
for c, alias in [("ST_SECAO_ANULADA", "anulada"), ("ST_SECAO_INSTALADA", "instalada"), ("DS_ORIGEM_VOTO", "origem")]:
    if c in cols:
        extra.append(f"any_value({c}) AS {alias}")
extra_sql = (", " + ", ".join(extra)) if extra else ""
con.execute(f"""
COPY (
  SELECT SG_UF AS uf, CAST(CD_MUNICIPIO AS INT) AS mun, CAST(NR_ZONA AS INT) AS zona,
         CAST(NR_SECAO AS INT) AS secao, CAST(NR_TURNO AS INT) AS turno,
         any_value(NM_MUNICIPIO) AS nm_mun,
         SUM(CAST(QT_APTOS AS BIGINT)) AS aptos, SUM(CAST(QT_COMPARECIMENTO AS BIGINT)) AS comp,
         SUM(CAST(QT_ABSTENCOES AS BIGINT)) AS abst, SUM(CAST(QT_VOTOS_NOMINAIS AS BIGINT)) AS nominais,
         SUM(CAST(QT_VOTOS_BRANCOS AS BIGINT)) AS brancos, SUM(CAST(QT_VOTOS_NULOS AS BIGINT)) AS nulos,
         SUM(CAST(QT_VOTOS_ANULADOS_APU_SEP AS BIGINT)) AS anulados_sep,
         COUNT(*) AS n_rows {extra_sql}
  FROM read_csv('{det}', {opts})
  WHERE CAST(CD_CARGO AS INT) = 1
  GROUP BY uf, mun, zona, secao, turno
) TO '{out}/detalhe_secao_{year}.parquet' (FORMAT parquet)
""")
for t in ("votos", "detalhe"):
    print(t, con.execute(f"SELECT turno, COUNT(*), {'SUM(votos)' if t=='votos' else 'SUM(aptos), SUM(comp), SUM(brancos), SUM(nulos), MAX(n_rows)'} FROM '{out}/{t}_secao_{year}.parquet' GROUP BY turno ORDER BY turno").fetchall())
print(con.execute(f"SELECT turno, nr, any_value(nome), SUM(votos) v FROM '{out}/votos_secao_{year}.parquet' GROUP BY turno, nr ORDER BY turno, v DESC").fetchall())
