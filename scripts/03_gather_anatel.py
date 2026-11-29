"""Aggregate Anatel accesses per municipality (IBGE 7-digit) for the latest month <= 2026-09 from the zips in data/anatel/.
Streams the CSVs inside the zips in chunks; nothing is extracted to disk. Zips are downloaded separately (see README)."""
import zipfile, pandas as pd, sys
from pathlib import Path
D = Path(sys.argv[1]) / "anatel"
LIMIT = (2026, 9)
CH = 1_000_000

def stream(zipname, member, usecols):
    with zipfile.ZipFile(D / zipname) as z, z.open(member) as f:
        yield from pd.read_csv(f, sep=";", encoding="utf-8-sig", usecols=usecols, dtype=str, chunksize=CH)

def fixed():
    parts = []
    for c in stream("acessos_banda_larga_fixa.zip", "Acessos_Banda_Larga_Fixa_2026.csv",
                    ["Ano", "Mês", "Código IBGE Município", "Acessos"]):
        c["Acessos"] = pd.to_numeric(c["Acessos"]); c["Mês"] = c["Mês"].astype(int)
        parts.append(c.groupby(["Mês", "Código IBGE Município"])["Acessos"].sum().reset_index())
    g = pd.concat(parts).groupby(["Mês", "Código IBGE Município"])["Acessos"].sum().reset_index()
    return g

def mobile():
    parts = []; prod = {}
    for c in stream("acessos_telefonia_movel.zip", "Acessos_Telefonia_Movel_2026_2S.csv",
                    ["Ano", "Mês", "Código IBGE Município", "Tecnologia Geração", "Tipo de Produto", "Acessos"]):
        c["Acessos"] = pd.to_numeric(c["Acessos"]); c["Mês"] = c["Mês"].astype(int)
        for k, v in c.groupby("Tipo de Produto")["Acessos"].sum().items(): prod[k] = prod.get(k, 0) + v
        parts.append(c.groupby(["Mês", "Código IBGE Município", "Tecnologia Geração", "Tipo de Produto"])["Acessos"].sum().reset_index())
    print("mobile by Tipo de Produto (2S 2026, all months):", prod)
    return pd.concat(parts).groupby(["Mês", "Código IBGE Município", "Tecnologia Geração", "Tipo de Produto"])["Acessos"].sum().reset_index()

f = fixed()
print("fixed months in 2026 file:", f.groupby("Mês")["Acessos"].sum().to_dict())
m = mobile()
print("mobile months:", m.groupby("Mês")["Acessos"].sum().to_dict())
fm = max(x for x in f["Mês"].unique() if x <= LIMIT[1]); mm = max(x for x in m["Mês"].unique() if x <= LIMIT[1])
print("using fixed month", fm, "mobile month", mm)
ff = f[f["Mês"] == fm].rename(columns={"Código IBGE Município": "cd_ibge", "Acessos": "fixed_bb_accesses"})[["cd_ibge", "fixed_bb_accesses"]]
mx = m[m["Mês"] == mm].copy()
mx["cd_ibge"] = mx["Código IBGE Município"]
tot = mx.groupby("cd_ibge")["Acessos"].sum().rename("mobile_all_accesses")
PERS = ~mx["Tipo de Produto"].str.upper().isin(["M2M", "PONTO_DE_SERVICO"])  # exclude machine lines and service points
nom2m = mx[PERS].groupby("cd_ibge")["Acessos"].sum().rename("mobile_personal_accesses")
g45 = mx[PERS & mx["Tecnologia Geração"].isin(["4G", "5G"])].groupby("cd_ibge")["Acessos"].sum().rename("mobile_personal_4g5g_accesses")
out = ff.set_index("cd_ibge").join([tot, nom2m, g45], how="outer").reset_index()
out["fixed_month"] = f"2026-{fm:02d}"; out["mobile_month"] = f"2026-{mm:02d}"
out.to_csv(D / "anatel_municipio_latest.csv", index=False)
print(len(out)); print(out.head())
