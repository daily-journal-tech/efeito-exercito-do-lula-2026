"""Federal-deputy vote shares by municipality in Minas Gerais, 2018, 2022, 2026, for every candidate.

Usage: python -I 30_deputy_shares_mg.py <data_dir>
Input : <data_dir>/votacao_candidato_munzona_<Y>/votacao_candidato_munzona_<Y>.zip (member *_MG.csv)
        <data_dir>/detalhe_votacao_munzona_<Y>/detalhe_votacao_munzona_<Y>.zip (member *_MG.csv), Y in 2018 2022 2026
Output: <data_dir>/derived_analysis/deputados_mg.parquet
        columns: ano, mun (TSE code), sq_candidato, nm_urna, partido, votos, validos_dep (valid federal-deputy votes
        in the municipality, nominal + party), share (= votos / validos_dep)
André Janones is sq 130000614004 (2018), 130001611716 (2022), 130002550XXX (2026): matched by NM_CANDIDATO below.
"""
import io, sys, zipfile
from pathlib import Path
import duckdb
import pandas as pd

data = Path(sys.argv[1])
outdir = data / "derived_analysis"; outdir.mkdir(exist_ok=True)
frames = []
for y in (2018, 2022, 2026):
    def member(zpath, suffix):
        z = zipfile.ZipFile(zpath)
        name = [n for n in z.namelist() if n.endswith(suffix)][0]
        return pd.read_csv(io.TextIOWrapper(z.open(name), encoding="latin-1"), sep=";", dtype=str)
    c = member(data / f"votacao_candidato_munzona_{y}/votacao_candidato_munzona_{y}.zip", f"_{y}_MG.csv")
    c = c[c.CD_CARGO.astype(int) == 6]
    c["votos"] = c.QT_VOTOS_NOMINAIS.astype(int)
    c = c.groupby(["CD_MUNICIPIO", "SQ_CANDIDATO", "NM_CANDIDATO", "NM_URNA_CANDIDATO", "SG_PARTIDO"], as_index=False).votos.sum()
    d = member(data / f"detalhe_votacao_munzona_{y}/detalhe_votacao_munzona_{y}.zip", f"_{y}_MG.csv")
    d = d[d.CD_CARGO.astype(int) == 6]
    d["validos_dep"] = d.QT_TOTAL_VOTOS_VALIDOS.astype(int)
    d = d.groupby("CD_MUNICIPIO", as_index=False).validos_dep.sum()
    m = c.merge(d, on="CD_MUNICIPIO", how="left")
    m["share"] = m.votos / m.validos_dep
    m.insert(0, "ano", y)
    frames.append(m.rename(columns={"CD_MUNICIPIO": "mun", "SQ_CANDIDATO": "sq_candidato", "NM_CANDIDATO": "nm_candidato",
                                    "NM_URNA_CANDIDATO": "nm_urna", "SG_PARTIDO": "partido"}))
    j = m[m.NM_CANDIDATO == "ANDRE LUIS GASPAR JANONES"]
    print(y, "MG municipalities", m.CD_MUNICIPIO.nunique(), "| Janones votes", j.votos.sum(), "of", d.validos_dep.sum(),
          f"({100*j.votos.sum()/d.validos_dep.sum():.2f}% of valid federal-deputy votes in MG); party", j.SG_PARTIDO.iloc[0],
          "| municipalities with Janones > 0:", int((j.votos > 0).sum()))
out = pd.concat(frames, ignore_index=True)
out["mun"] = out.mun.astype(int)
out.to_parquet(outdir / "deputados_mg.parquet", index=False)
jj = out[out.nm_candidato == "ANDRE LUIS GASPAR JANONES"].pivot(index="mun", columns="ano", values="share")
print("Janones municipal share, summary (%):"); print((100 * jj).describe().round(2))
print("correlation of municipal shares across years:"); print(jj.corr().round(3))
