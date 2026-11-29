#!/usr/bin/env bash
# Usage: 02b_download_covariate_sources.sh <data_dir>
# Downloads raw covariate inputs, each into a new empty subfolder. The ibge_censo_* tables are fetched by 02_gather_ibge_censo.py.
set -euo pipefail
D="$1"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
get() { # url dir file
  mkdir "$D/$2"
  curl -fL --retry 5 --retry-delay 10 --retry-all-errors --connect-timeout 30 \
    -H "User-Agent: $UA" \
    -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,application/json,*/*;q=0.8' \
    -H 'Accept-Language: pt-BR,pt;q=0.9,en;q=0.8' \
    -o "$D/$2/$3" "$1"
}
get 'https://servicodados.ibge.gov.br/api/v1/localidades/municipios' ibge_dtb localidades_municipios.json
get 'https://raw.githubusercontent.com/betafcc/Municipios-Brasileiros-TSE/master/municipios_brasileiros_tse.csv' tse_ibge_crosswalk municipios_brasileiros_tse.csv
mkdir "$D/anatel"
for z in acessos_banda_larga_fixa acessos_telefonia_movel; do
  curl -fL --retry 5 --retry-delay 10 --retry-all-errors --connect-timeout 30 -H "User-Agent: $UA" -H 'Accept: */*' -H 'Accept-Language: pt-BR,pt;q=0.9' \
    -o "$D/anatel/$z.zip" "https://www.anatel.gov.br/dadosabertos/paineis_de_dados/acessos/$z.zip"
done
get 'https://dadosabertos-download.cgu.gov.br/PortalDaTransparencia/saida/novo-bolsa-familia/202609_NovoBolsaFamilia.zip' mds_bolsa_familia 202609_NovoBolsaFamilia.zip
ls -l "$D"/ibge_dtb "$D"/tse_ibge_crosswalk "$D"/anatel "$D"/mds_bolsa_familia
