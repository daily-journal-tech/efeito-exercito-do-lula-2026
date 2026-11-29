"""Download Censo 2022 municipality tables from SIDRA (one UF per request) into data/ibge_censo_*/.
Output: one long CSV per table (raw SIDRA fields: code, name, variable, classification codes, value)."""
import csv, sys, time, requests
from pathlib import Path

DATA = Path(sys.argv[1])
UFS = [11,12,13,14,15,16,17,21,22,23,24,25,26,27,28,29,31,32,33,35,41,42,43,50,51,52,53]

JOBS = {
    # table 9514: pop by age (5-year groups 60+ plus total), sex Total, form of age declaration Total
    "ibge_censo_idade": "t/9514/n6/in n3 {uf}/v/93/p/2022/c2/6794/c287/100362,93095,93096,93097,93098,49108,49109,60040,60041,6653/c286/113635",
    # table 9543: literacy rate 15+, total sex/color/age
    "ibge_censo_alfabetizacao": "t/9543/n6/in n3 {uf}/v/2513/p/2022/c2/6794/c86/95251/c287/100362",
    # table 9936: occupied permanent private households by internet connection (total/yes/no), total occupancy, total type
    "ibge_censo_internet_domicilio": "t/9936/n6/in n3 {uf}/v/381/p/2022/c2072/77584,77585,77586/c63/95826/c125/2932",
    # table 10295: per-capita household income, mean (13431) and median (13534), all sexes/colors/ages
    "ibge_censo_renda": "t/10295/n6/in n3 {uf}/v/13431,13534/p/2022/c2/6794/c86/95251/c58/95253",
}
S = requests.Session()
for name, tpl in JOBS.items():
    rows = []
    for uf in UFS:
        url = "https://apisidra.ibge.gov.br/values/" + tpl.format(uf=uf)
        for attempt in range(5):
            r = S.get(url, timeout=120)
            if r.status_code == 200: break
            time.sleep(3 * (attempt + 1))
        r.raise_for_status()
        data = r.json()
        rows += data[1:]
    keys = list(rows[0].keys())
    (DATA / name).mkdir(exist_ok=False); out = DATA / name / f"{name}.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    print(name, len(rows), out)
