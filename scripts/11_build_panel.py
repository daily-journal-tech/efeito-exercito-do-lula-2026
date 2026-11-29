"""Builds the two-round section panel for one election year and its municipality aggregate.

Usage: python -I 11_build_panel.py <data_dir> <year>
Input : <data_dir>/derived_tse/{votos,detalhe}_secao_<Y>.parquet (from 10_section_parquet.py)
        <data_dir>/derived_covariates/covariates_municipio.csv (cd_tse -> cd_ibge, microrregiao, regiao)
Output: <data_dir>/derived_tse/panel_secao_<Y>.parquet  one row per section (uf, mun, zona, secao)
        <data_dir>/derived_tse/panel_mun_<Y>.parquet    one row per TSE municipality (exterior cities included, uf = ZZ)
        prints consistency checks.

Columns (counts): aptos (registered voters, round 1), aptos2, and for round 1
  r1_pt, r1_opp, r1_t1, r1_t2, r1_t3, r1_oth, r1_bn (blank + null + annulled), r1_abst
and for round 2: r2_pt, r2_opp, r2_bn, r2_abst.
"pt" = the PT candidate, "opp" = the runner-up's opponent who reached the runoff, t1..t3 = the three largest
eliminated candidates of that year (named in ELIM below), oth = every other eliminated candidate.
"""
import sys
from pathlib import Path
import duckdb

data, year = Path(sys.argv[1]), int(sys.argv[2])
d = data / "derived_tse"
# Ballot numbers, read from the TSE files themselves (see out/10_section_parquet.log).
CAND = {
    2026: dict(pt=13, opp=22, elim=[70, 14, 55]),  # Lula; Flávio Bolsonaro; Cury, Renan Santos, Caiado
    2022: dict(pt=13, opp=22, elim=[15, 12, 30]),  # Lula; Jair Bolsonaro; Tebet, Ciro, D'Avila
    2018: dict(pt=13, opp=17, elim=[12, 45, 30]),  # Haddad; Jair Bolsonaro; Ciro, Alckmin, Amoêdo
    2014: dict(pt=13, opp=45, elim=[40, 50, 20]),  # Dilma; Aécio; Marina, Luciana Genro, Pastor Everaldo
}[year]
pt, opp, (e1, e2, e3) = CAND["pt"], CAND["opp"], CAND["elim"]
con = duckdb.connect()
con.execute("SET threads TO 4; SET memory_limit = '6GB'")
K = "uf, mun, zona, secao"
con.execute(f"""
CREATE TABLE v AS
SELECT {K},
  SUM(CASE WHEN turno=1 AND nr={pt} THEN votos ELSE 0 END) r1_pt,
  SUM(CASE WHEN turno=1 AND nr={opp} THEN votos ELSE 0 END) r1_opp,
  SUM(CASE WHEN turno=1 AND nr={e1} THEN votos ELSE 0 END) r1_t1,
  SUM(CASE WHEN turno=1 AND nr={e2} THEN votos ELSE 0 END) r1_t2,
  SUM(CASE WHEN turno=1 AND nr={e3} THEN votos ELSE 0 END) r1_t3,
  SUM(CASE WHEN turno=1 AND nr NOT IN ({pt},{opp},{e1},{e2},{e3},95,96,97) THEN votos ELSE 0 END) r1_oth,
  SUM(CASE WHEN turno=1 AND nr IN (95,96,97) THEN votos ELSE 0 END) r1_bn,
  SUM(CASE WHEN turno=2 AND nr={pt} THEN votos ELSE 0 END) r2_pt,
  SUM(CASE WHEN turno=2 AND nr={opp} THEN votos ELSE 0 END) r2_opp,
  SUM(CASE WHEN turno=2 AND nr NOT IN ({pt},{opp}) THEN votos ELSE 0 END) r2_bn,
  SUM(CASE WHEN turno=1 THEN votos ELSE 0 END) r1_votos,
  SUM(CASE WHEN turno=2 THEN votos ELSE 0 END) r2_votos
FROM '{d}/votos_secao_{year}.parquet' GROUP BY {K}
""")
con.execute(f"""
CREATE TABLE det AS
SELECT a.uf, a.mun, a.zona, a.secao, a.nm_mun, a.aptos, a.comp comp1, b.aptos aptos2, b.comp comp2
FROM (SELECT * FROM '{d}/detalhe_secao_{year}.parquet' WHERE turno=1) a
FULL JOIN (SELECT * FROM '{d}/detalhe_secao_{year}.parquet' WHERE turno=2) b USING ({K})
""")
print("sections in detalhe, both rounds:", con.execute("SELECT COUNT(*), COUNT(aptos), COUNT(aptos2) FROM det").fetchall())
print("sections with aptos differing between rounds:",
      con.execute("SELECT COUNT(*), SUM(ABS(aptos-aptos2)) FROM det WHERE aptos<>aptos2").fetchall())
con.execute(f"""
CREATE TABLE p AS
SELECT det.*, COALESCE(r1_pt,0) r1_pt, COALESCE(r1_opp,0) r1_opp, COALESCE(r1_t1,0) r1_t1, COALESCE(r1_t2,0) r1_t2,
  COALESCE(r1_t3,0) r1_t3, COALESCE(r1_oth,0) r1_oth, COALESCE(r1_bn,0) r1_bn,
  COALESCE(r2_pt,0) r2_pt, COALESCE(r2_opp,0) r2_opp, COALESCE(r2_bn,0) r2_bn,
  COALESCE(r1_votos,0) r1_votos, COALESCE(r2_votos,0) r2_votos
FROM det LEFT JOIN v USING ({K})
""")
print("votes-file sections absent from detalhe:", con.execute(f"SELECT COUNT(*) FROM v ANTI JOIN det USING ({K})").fetchall())
print("sections where votes != comparecimento (r1, r2):",
      con.execute("SELECT SUM(CASE WHEN r1_votos<>comp1 THEN 1 ELSE 0 END), SUM(CASE WHEN r2_votos<>comp2 THEN 1 ELSE 0 END) FROM p").fetchall())
# Abstention is computed from the votes file so that every row of the panel sums exactly to aptos.
con.execute("ALTER TABLE p ADD COLUMN r1_abst BIGINT; ALTER TABLE p ADD COLUMN r2_abst BIGINT")
con.execute("UPDATE p SET r1_abst = aptos - r1_votos, r2_abst = aptos - r2_votos")
print("negative abstention rows:", con.execute("SELECT COUNT(*) FROM p WHERE r1_abst<0 OR r2_abst<0").fetchall())
cov = data / "derived_covariates/covariates_municipio.csv"
con.execute(f"""CREATE TABLE cw AS SELECT CAST(cd_tse AS INT) mun, cd_ibge, cd_microrregiao, cd_regiao_intermediaria, regiao
               FROM read_csv('{cov}', all_varchar=true) WHERE cd_tse IS NOT NULL""")
con.execute("CREATE TABLE pp AS SELECT p.*, cw.cd_ibge, cw.cd_microrregiao, cw.cd_regiao_intermediaria, cw.regiao FROM p LEFT JOIN cw ON p.mun = cw.mun AND p.uf <> 'ZZ'")
print("domestic sections without IBGE code:", con.execute("SELECT COUNT(*) FROM pp WHERE uf<>'ZZ' AND cd_ibge IS NULL").fetchall())
con.execute(f"COPY pp TO '{d}/panel_secao_{year}.parquet' (FORMAT parquet)")
cols = "aptos, aptos2, comp1, comp2, r1_pt, r1_opp, r1_t1, r1_t2, r1_t3, r1_oth, r1_bn, r1_abst, r2_pt, r2_opp, r2_bn, r2_abst"
agg = ", ".join(f"SUM({c}) {c}" for c in cols.split(", "))
con.execute(f"""COPY (SELECT uf, mun, any_value(nm_mun) nm_mun, any_value(cd_ibge) cd_ibge, any_value(cd_microrregiao) cd_microrregiao,
  any_value(cd_regiao_intermediaria) cd_regiao_intermediaria, any_value(regiao) regiao, COUNT(*) n_secoes, {agg}
  FROM pp GROUP BY uf, mun) TO '{d}/panel_mun_{year}.parquet' (FORMAT parquet)""")
print("national totals:", dict(zip(cols.split(", ") + ["n_secoes"],
      con.execute(f"SELECT {agg}, COUNT(*) FROM pp").fetchone())))
