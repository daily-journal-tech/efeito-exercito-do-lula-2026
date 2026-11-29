"""Count Bolsa Familia families (distinct NIS FAVORECIDO, the family's responsible person) and total paid value per
municipality (SIAFI code) for competencia 2026-09, streaming the Portal da Transparencia zip. Writes
data/mds_bolsa_familia/bolsa_familia_siafi_202609.csv. SIAFI->IBGE is done in build_covariates.py."""
import sys, zipfile, pandas as pd
from pathlib import Path
D = Path(sys.argv[1]) / "mds_bolsa_familia"
Z = D / "202609_NovoBolsaFamilia.zip"
nis = {}; val = {}; names = {}; rows = 0; miss = 0
with zipfile.ZipFile(Z) as z, z.open("202609_NovoBolsaFamilia.csv") as f:
    for c in pd.read_csv(f, sep=";", encoding="latin-1", dtype=str, chunksize=1_000_000,
                         usecols=["MÊS COMPETÊNCIA", "UF", "CÓDIGO MUNICÍPIO SIAFI", "NOME MUNICÍPIO", "NIS FAVORECIDO", "VALOR PARCELA"]):
        rows += len(c)
        assert (c["MÊS COMPETÊNCIA"] == "202609").all()
        c["v"] = c["VALOR PARCELA"].str.replace(".", "", regex=False).str.replace(",", ".", regex=False).astype(float)
        for (uf, cod, nm), g in c.groupby(["UF", "CÓDIGO MUNICÍPIO SIAFI", "NOME MUNICÍPIO"]):
            k = (uf, cod); names[k] = nm
            s = nis.setdefault(k, set()); n = pd.to_numeric(g["NIS FAVORECIDO"], errors="coerce"); miss += int(n.isna().sum()); s.update(n.dropna().astype("int64").tolist())
            val[k] = val.get(k, 0.0) + g["v"].sum()
out = pd.DataFrame([{"uf": k[0], "cd_siafi": k[1], "nome": names[k], "families": len(nis[k]), "value_brl": round(val[k], 2)} for k in nis])
out.to_csv(D / "bolsa_familia_siafi_202609.csv", index=False)
print('rows with missing/invalid NIS:', miss); print(rows, len(out), out["families"].sum(), out["value_brl"].sum())
