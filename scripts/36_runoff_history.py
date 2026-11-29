"""First-round leader vs runoff winner in every presidential runoff with TSE open data (2002-2026), from the national
candidate totals. 1989 is not on the TSE open-data CDN (HTTP 404 for votacao_candidato_munzona_1989.zip); 1994 and
1998 had no runoff.

Usage: python -I 36_runoff_history.py <data_dir> <out_dir>
Input : <data_dir>/votacao_candidato_munzona_<Y>/votacao_candidato_munzona_<Y>.zip, member *_BR.csv (president), Y in
        2002 2006 2010; 2014-2026 from <data_dir>/derived_tse/votos_secao_<Y>.parquet (summed sections)
Output: <out_dir>/36_historico_segundo_turno.csv
"""
import io, sys, zipfile
from pathlib import Path
import duckdb
import pandas as pd

data, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = []
for y in (2002, 2006, 2010):
    z = zipfile.ZipFile(data / f"votacao_candidato_munzona_{y}/votacao_candidato_munzona_{y}.zip")
    name = [n for n in z.namelist() if n.endswith(f"_{y}_BR.csv")][0]
    d = pd.read_csv(io.TextIOWrapper(z.open(name), encoding="latin-1"), sep=";", dtype=str)
    d = d[d.CD_CARGO.astype(int) == 1]
    d["v"] = d.QT_VOTOS_NOMINAIS.astype(int)
    g = d.groupby(["NR_TURNO", "NM_URNA_CANDIDATO", "SG_PARTIDO"]).v.sum().reset_index()
    for t in (1, 2):
        gt = g[g.NR_TURNO.astype(int) == t].sort_values("v", ascending=False)
        tot = gt.v.sum()
        for _, r in gt.head(2).iterrows():
            rows.append(dict(ano=y, turno=t, candidato=r.NM_URNA_CANDIDATO, partido=r.SG_PARTIDO, votos=r.v, pct_validos=100 * r.v / tot))
for y in (2014, 2018, 2022, 2026):
    g = duckdb.connect().execute(f"""SELECT turno, nr, any_value(nome) nome, SUM(votos) v FROM
        '{data}/derived_tse/votos_secao_{y}.parquet' WHERE nr NOT IN (95, 96, 97) GROUP BY turno, nr""").df()
    for t in (1, 2):
        gt = g[g.turno == t].sort_values("v", ascending=False)
        tot = gt.v.sum()
        for _, r in gt.head(2).iterrows():
            rows.append(dict(ano=y, turno=t, candidato=r.nome, partido=str(r.nr), votos=int(r.v), pct_validos=100 * r.v / tot))
R = pd.DataFrame(rows)
summ = []
for y, g in R.groupby("ano"):
    r1 = g[g.turno == 1].sort_values("votos", ascending=False); r2 = g[g.turno == 2].sort_values("votos", ascending=False)
    lead1 = r1.iloc[0]; win = r2.iloc[0]
    summ.append(dict(ano=y, lider_1t=lead1.candidato, pct_lider_1t=lead1.pct_validos, vantagem_1t_pp=r1.iloc[0].pct_validos - r1.iloc[1].pct_validos,
                     vencedor_2t=win.candidato, pct_vencedor_2t=win.pct_validos, margem_2t_pp=r2.iloc[0].pct_validos - r2.iloc[1].pct_validos,
                     lider_venceu=lead1.candidato.split()[0] == win.candidato.split()[0]))
S = pd.DataFrame(summ)
S.to_csv(out / "36_historico_segundo_turno.csv", index=False)
pd.set_option("display.width", 220)
print(R.round(2).to_string(index=False)); print(S.round(2).to_string(index=False))
