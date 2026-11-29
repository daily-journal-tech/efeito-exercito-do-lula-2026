#!/usr/bin/env bash
# Downloads the TSE open-data archives used in this study. Each archive goes into
# its own new, empty folder under data/ and is treated as untrusted data.
# Usage: bash scripts/01_download_tse.sh <data_dir>
set -euo pipefail
DATA="${1:?data dir}"
UA='Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
H=(-H "User-Agent: $UA" -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
   -H 'Accept-Language: pt-BR,pt;q=0.9,en;q=0.8' -H 'Connection: keep-alive'
   -H 'Sec-Fetch-Dest: document' -H 'Sec-Fetch-Mode: navigate' -H 'Sec-Fetch-Site: none' -H 'Upgrade-Insecure-Requests: 1')
BASE=https://cdn.tse.jus.br/estatistica/sead/odsele
fetch() { # $1 = relative path on the CDN, $2 = folder name
  local dir="$DATA/$2"
  if [ -f "$dir/.done" ]; then echo "skip $2"; return; fi
  mkdir -p "$dir"
  curl -sS --fail --retry 5 --retry-delay 20 -C - "${H[@]}" -o "$dir/$(basename "$1")" "$BASE/$1"
  ls -l "$dir/$(basename "$1")" > "$dir/.done"
  echo "ok $2"
}
for y in 2026 2022 2018 2014; do
  fetch "votacao_secao/votacao_secao_${y}_BR.zip" "votacao_secao_${y}_BR"
  fetch "detalhe_votacao_secao/detalhe_votacao_secao_${y}.zip" "detalhe_votacao_secao_${y}"
  fetch "detalhe_votacao_munzona/detalhe_votacao_munzona_${y}.zip" "detalhe_votacao_munzona_${y}"
done
for y in 2026 2022 2018; do
  fetch "votacao_candidato_munzona/votacao_candidato_munzona_${y}.zip" "votacao_candidato_munzona_${y}"
done
# historical presidential runoffs (first-round leader vs runoff winner), 2002-2010
for y in 2002 2006 2010; do
  fetch "votacao_candidato_munzona/votacao_candidato_munzona_${y}.zip" "votacao_candidato_munzona_${y}"
done
# turnout by age band (addendum 8.4)
for y in 2026 2022; do
  fetch "perfil_comparecimento_abstencao/perfil_comparecimento_abstencao_${y}.zip" "perfil_comparecimento_abstencao_${y}"
done
echo ALLDONE > "$DATA/.download_done"
