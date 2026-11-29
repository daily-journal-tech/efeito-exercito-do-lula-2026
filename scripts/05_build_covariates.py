"""Merge all covariate sources into data/covariates_municipio.csv (one row per municipality, keyed by IBGE 7 digits).
Never imputes: absent values stay blank. SIDRA '-' (absolute zero) is read as 0 for age groups only."""
import json, csv, re, sys, unicodedata
import pandas as pd
from pathlib import Path
D = Path(sys.argv[1])
OUT = Path(sys.argv[2])

def norm(s):
    s = unicodedata.normalize("NFD", s.upper()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^A-Z0-9]", "", s)

# --- DTB (IBGE localidades API) ---
rows = []
for m in json.load(open(D / "ibge_dtb/localidades_municipios.json")):
    mi = m["microrregiao"]; ri = m["regiao-imediata"]
    uf = (mi["mesorregiao"]["UF"] if mi else ri["regiao-intermediaria"]["UF"])
    rows.append(dict(cd_ibge=str(m["id"]), municipio=m["nome"], uf=uf["sigla"], regiao=uf["regiao"]["sigla"],
                     cd_microrregiao=mi["id"] if mi else None, cd_mesorregiao=mi["mesorregiao"]["id"] if mi else None,
                     cd_regiao_imediata=ri["id"] if ri else None, cd_regiao_intermediaria=ri["regiao-intermediaria"]["id"] if ri else None))
dtb = pd.DataFrame(rows)
dtb.to_csv(D / "ibge_dtb/dtb_municipios.csv", index=False)

# --- TSE crosswalk: betafcc file, verified against TSE's own 2026 municipality names (detalhe_votacao_munzona_2026) ---
import zipfile, io
cw = pd.read_csv(D / "tse_ibge_crosswalk/municipios_brasileiros_tse.csv", dtype=str)
cw = cw.rename(columns={"codigo_ibge": "cd_ibge", "codigo_tse": "cd_tse"})[["cd_ibge", "cd_tse", "uf", "nome_municipio"]]
cw["source"] = "betafcc"
tse_names = {}
with zipfile.ZipFile(D / "detalhe_votacao_munzona_2026/detalhe_votacao_munzona_2026.zip") as z:
    for i in z.infolist():
        if i.filename.endswith(".csv") and "BRASIL" not in i.filename:
            for x in csv.DictReader(io.TextIOWrapper(z.open(i.filename), encoding="latin-1"), delimiter=";"):
                if x["SG_UF"] != "ZZ": tse_names[x["CD_MUNICIPIO"].lstrip("0")] = (x["SG_UF"], x["NM_MUNICIPIO"])
key_dtb = {(u, norm(n)): c for c, u, n in zip(dtb.cd_ibge, dtb.uf, dtb.municipio)}
by_tse = {k: key_dtb.get((u, norm(n))) for k, (u, n) in tse_names.items()}
fixed = []
for i, r in cw.iterrows():
    nm = by_tse.get(r.cd_tse)
    if nm and nm != r.cd_ibge:
        fixed.append((r.cd_tse, tse_names[r.cd_tse], r.cd_ibge, nm)); cw.loc[i, ["cd_ibge", "source"]] = [nm, "corrected by TSE-2026 name match (betafcc had " + r.cd_ibge + ")"]
print("crosswalk pairs corrected by name evidence:", len(fixed)); [print("  ", f) for f in fixed]
add = [(k, v) for k, v in by_tse.items() if k not in set(cw.cd_tse) and v]
for k, ib in add:
    cw.loc[len(cw)] = [ib, k, tse_names[k][0], tse_names[k][1], "TSE-2026 name match (absent from betafcc)"]
print("added from TSE name match:", add)
no_name = [k for k in cw.cd_tse if by_tse.get(k) is None]
print("crosswalk codes with no TSE-2026 name match to DTB (kept betafcc pair):", len(no_name))
assert cw.cd_ibge.is_unique and cw.cd_tse.is_unique
cw.to_csv(D / "tse_ibge_crosswalk/crosswalk_verified.csv", index=False)
m = dtb.merge(cw[["cd_ibge", "cd_tse"]], on="cd_ibge", how="left")
print("DTB municipalities without TSE code:", int(m.cd_tse.isna().sum()))

# --- Censo 2022 age ---
a = pd.read_csv(D / "ibge_censo_idade/ibge_censo_idade.csv", dtype=str)
a["v"] = pd.to_numeric(a["V"].replace("-", "0"), errors="coerce")
a = a.pivot(index="D1C", columns="D5C", values="v")
G60 = ["93095", "93096", "93097", "93098", "49108", "49109", "60040", "60041", "6653"]
pop = pd.DataFrame({"cd_ibge": a.index, "pop_2022": a["100362"].values,
                    "pop60_2022": a[G60].sum(axis=1, min_count=len(G60)).values,
                    "pop65_2022": a[G60[1:]].sum(axis=1, min_count=len(G60) - 1).values})
m = m.merge(pop, on="cd_ibge", how="left")
m["share60"] = m.pop60_2022 / m.pop_2022; m["share65"] = m.pop65_2022 / m.pop_2022

# --- literacy ---
l = pd.read_csv(D / "ibge_censo_alfabetizacao/ibge_censo_alfabetizacao.csv", dtype=str)
l = pd.DataFrame({"cd_ibge": l.D1C, "literacy_15plus": pd.to_numeric(l.V, errors="coerce")})
m = m.merge(l, on="cd_ibge", how="left")

# --- household internet ---
h = pd.read_csv(D / "ibge_censo_internet_domicilio/ibge_censo_internet_domicilio.csv", dtype=str)
h["v"] = pd.to_numeric(h.V, errors="coerce"); h = h.pivot(index="D1C", columns="D4C", values="v")
hh = pd.DataFrame({"cd_ibge": h.index, "households_2022": h["77584"].values, "households_internet_2022": h["77585"].values})
m = m.merge(hh, on="cd_ibge", how="left"); m["share_hh_internet"] = m.households_internet_2022 / m.households_2022

# --- income ---
r = pd.read_csv(D / "ibge_censo_renda/ibge_censo_renda.csv", dtype=str)
r["v"] = pd.to_numeric(r.V, errors="coerce"); r = r.pivot(index="D1C", columns="D2C", values="v")
inc = pd.DataFrame({"cd_ibge": r.index, "income_pc_mean_2022": r["13431"].values, "income_pc_median_2022": r["13534"].values})
m = m.merge(inc, on="cd_ibge", how="left")

# --- Anatel ---
an = pd.read_csv(D / "anatel/anatel_municipio_latest.csv", dtype={"cd_ibge": str})
m = m.merge(an.drop(columns=["fixed_month", "mobile_month", "mobile_all_accesses"]), on="cd_ibge", how="left")
m["fixed_bb_per_capita"] = m.fixed_bb_accesses / m.pop_2022
m["fixed_bb_per_household"] = m.fixed_bb_accesses / m.households_2022
m["mobile_per_capita"] = m.mobile_personal_accesses / m.pop_2022
m["mobile_4g5g_per_capita"] = m.mobile_personal_4g5g_accesses / m.pop_2022
m["broadband_or_mobile_per_capita"] = m.mobile_4g5g_per_capita
m["broadband_or_mobile_which"] = "mobile 4G/5G personal accesses (ex M2M, ex service points), Anatel 2026-09, per Censo 2022 resident"

# --- Bolsa Familia (SIAFI -> IBGE by UF + normalised name, plus audited overrides for spelling/renamed cases) ---
OVR = {("BA","MUQUEM DE SAO FRANCISCO"):"Muquém do São Francisco",("CE","ITAPAGE"):"Itapajé",("MA","GOVERNADOR EDISON LOBAO"):"Ribeirãozinho do Maranhão",
 ("MG","BRASOPOLIS"):"Brazópolis",("MT","POXOREO"):"Poxoréu",("MT","SANTO ANTONIO DO LEVERGER"):"Santo Antônio de Leverger",
 ("PA","ELDORADO DOS CARAJAS"):"Eldorado do Carajás",("PA","SANTA ISABEL DO PARA"):"Santa Izabel do Pará",("PB","SAO DOMINGOS DE POMBAL"):"São Domingos",
 ("PB","SERIDO"):"São Vicente do Seridó",("PE","BELEM DE SAO FRANCISCO"):"Belém do São Francisco",("PE","IGUARACI"):"Iguaracy",
 ("PE","LAGOA DO ITAENGA"):"Lagoa de Itaenga",("RN","ACU"):"Assú",("RN","ARES"):"Arez",("RN","CAMPO GRANDE (EX-AUGUSTO SEVERO)"):"Campo Grande",
 ("SE","AMPARO DE SAO FRANCISCO"):"Amparo do São Francisco",("SP","SAO LUIS DO PARAITINGA"):"São Luiz do Paraitinga",("BA","SANTA TERESINHA"):"Santa Terezinha",
 ("MG","BARAO DE MONTE ALTO"):"Barão do Monte Alto",("MG","DONA EUSEBIA"):"Dona Euzébia",("MG","SAO THOME DAS LETRAS"):"São Tomé das Letras",
 ("PE","DISTRITO ESTADUAL DE FERNANDO DE NORONHA"):"Fernando de Noronha",("RJ","PARATI"):"Paraty",("RJ","TRAJANO DE MORAIS"):"Trajano de Moraes",
 ("RN","SERRA CAIADA (EX-PRESIDENTE JUSCELINO)"):"Serra Caiada",("RR","SAO LUIZ"):"São Luiz do Anauá",("SE","GRACHO CARDOSO"):"Graccho Cardoso",
 ("SP","FLORINIA"):"Florínea",("TO","FORTALEZA DO TABOCAO"):"Tabocão",("TO","COUTO DE MAGALHAES"):"Couto Magalhães",("TO","SAO VALERIO DA NATIVIDADE"):"São Valério"}
key = {(u, norm(n)): c for c, u, n in zip(dtb.cd_ibge, dtb.uf, dtb.municipio)}
bf = pd.read_csv(D / "mds_bolsa_familia/bolsa_familia_siafi_202609.csv", dtype={"cd_siafi": str})
def to_ibge(row):
    k = (row.uf, norm(row.nome))
    if k in key: return key[k]
    return key[(row.uf, norm(OVR[(row.uf, row.nome)]))]
bf["cd_ibge"] = bf.apply(to_ibge, axis=1)
assert bf.cd_ibge.is_unique and len(bf) == 5571
m = m.merge(bf[["cd_ibge", "families", "value_brl"]].rename(columns={"families": "bolsa_familia_families_2026_09", "value_brl": "bolsa_familia_value_brl_2026_09"}), on="cd_ibge", how="left")
m["bolsa_familia_per_capita"] = m.bolsa_familia_families_2026_09 / m.pop_2022
m["bolsa_familia_per_capita_month"] = "2026-09 (families per resident, Censo 2022 pop)"
m["bolsa_familia_value_per_capita_brl"] = m.bolsa_familia_value_brl_2026_09 / m.pop_2022

cols = ["cd_ibge", "cd_tse", "municipio", "uf", "regiao", "cd_microrregiao", "cd_mesorregiao", "cd_regiao_imediata", "cd_regiao_intermediaria",
        "pop_2022", "pop60_2022", "share60", "pop65_2022", "share65", "literacy_15plus", "households_2022", "households_internet_2022", "share_hh_internet",
        "income_pc_mean_2022", "income_pc_median_2022", "fixed_bb_accesses", "fixed_bb_per_capita", "fixed_bb_per_household",
        "mobile_personal_accesses", "mobile_personal_4g5g_accesses", "mobile_per_capita", "mobile_4g5g_per_capita",
        "broadband_or_mobile_per_capita", "broadband_or_mobile_which",
        "bolsa_familia_families_2026_09", "bolsa_familia_value_brl_2026_09", "bolsa_familia_per_capita", "bolsa_familia_per_capita_month", "bolsa_familia_value_per_capita_brl"]
m = m[cols].sort_values("cd_ibge")
for c in ["cd_microrregiao", "cd_mesorregiao", "cd_regiao_imediata", "cd_regiao_intermediaria"]: m[c] = m[c].astype("Int64")
m.to_csv(OUT, index=False, float_format="%.6g")
print(len(m)); print(m.drop(columns=["broadband_or_mobile_which", "bolsa_familia_per_capita_month"]).describe().T[["count", "min", "50%", "max"]].to_string())
print(m[m.cd_ibge.isin(["3550308", "3304557", "3106200", "3170206", "3134202", "5101837"])].T.to_string())
