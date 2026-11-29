# Scripts: efeito Janones no 2º turno de 2026

Run from `the repository root`, never from inside `data/`. Python always as
`uv run --with <pkgs> python -I scripts/<file> <args>`. Seeds are fixed in each script (20261025, or 20261025 + year).
Outputs go to `out/`; derived data to `data/derived_*`.

| Order | Script | Args | What it does | Main outputs |
|---|---|---|---|---|
| 1 | `01_download_tse.sh` | `data` | TSE CDN archives, each into its own folder (sections 2014-2026, munzona, candidates 2002-2026) | `data/<archive>/` |
| 1b | unzip | | `unzip <zip> "*.csv" -d data/<archive>/extracted` for `votacao_secao_<Y>_BR` and `detalhe_votacao_secao_<Y>` (member `_BRASIL.csv`) | `data/*/extracted/` |
| 2 | `02b_download_covariate_sources.sh` | `data` | IBGE localidades, TSE-IBGE crosswalk, Anatel, Bolsa Família | `data/ibge_dtb`, `anatel`, ... |
| 3 | `02_gather_ibge_censo.py` | `data` | Censo 2022 tables from SIDRA | `data/ibge_censo_*` |
| 4 | `03_gather_anatel.py`, `04_gather_bolsa_familia.py` | `data` | Municipality aggregates | `data/anatel/anatel_municipio_latest.csv`, ... |
| 5 | `05_build_covariates.py` | `data data/derived_covariates/covariates_municipio.csv` | One row per municipality | `data/derived_covariates/` |
| 6 | `07_trends_geo.py` | `"<term>" "<from to>" REGION <out.json>` | Google Trends by state (terms and windows in the notes) | `data/google_trends/geo_REGION_*.json` |
| 6b | `bun run trends interest "<term>" --timeframe "2026-09-20 2026-11-05" --json` | | National daily interest (from the daily-journal-platform repo) | `data/google_trends/interest_BR_*.json` |
| 7 | `08_follower_series.py` | `data/canal_seguidores/seguidores.csv` | Channel follower counts transcribed from the facts notes | same |
| 8 | `10_section_parquet.py` | `data <year>` (2026 2022 2018 2014) | President-only section tables | `data/derived_tse/{votos,detalhe}_secao_<Y>.parquet`, `out/10_section_parquet.log` |
| 9b | `12_governor_runoffs.py` | `data out` | States with a governor runoff in each cycle | `out/12_governador_2turno.csv` |
| 9 | `11_build_panel.py` | `data <year>` | Two-round section panel and municipality aggregate | `data/derived_tse/panel_{secao,mun}_<Y>.parquet`, `out/11_build_panel.log` |
| 10 | `20_decomposition.py` | `data out` | Accounting decomposition | `out/20_decomposicao_*.csv`, `out/20_decomposition.log` |
| 11 | `21_ei.py` | `data out 300 2026,2022` and `data out 300 2018,2014` | Goodman OLS, constrained Goodman (quadprog), strata, bootstrap, deterministic bounds | `out/21_ei_{matrizes,resumo,bounds}_<years>.csv`, `out/21_ei_<years>.log` |
| 12 | `22_ei_rxc_bayes.py` | `data out <year> 500 1000 1000 2` | Bayesian RxC (PyEI) on 500 sampled sections | `out/22_rxc_<Y>.{csv,log}` |
| 13 | `30_deputy_shares_mg.py` | `data` | Federal-deputy shares in MG, 2018-2026 | `data/derived_analysis/deputados_mg.parquet`, `out/30_deputy_shares_mg.log` |
| 14 | `31_turnout_slope.py` | `data out` | H1 | `out/31_*.csv`, `out/31_turnout_slope.log` |
| 15 | `32_exposure.py` | `data out` | H2, H3, placebo deputies | `out/32_*.csv`, `out/32_exposure.log` |
| 16 | `33_janones_robustez.py`, `33b_janones_wild.py` | `data out` | H2 robustness, wild cluster bootstrap | `out/33_*.csv`, `out/33b_janones_wild.csv` |
| 17 | `34_polls.py` | `data/pesquisas_2026/pesquisas_2026.csv out` | H5 (copy of the polls researcher's CSV) | `out/34_*.csv`, `out/34_polls.log` |
| 18 | `35_trends.py` | `data out` | H4 | `out/35_trends.{csv,log}` |
| 19 | `36_runoff_history.py` | `data out` | First-round leader vs runoff winner, 2002-2026 | `out/36_historico_segundo_turno.csv` |
| 20 | `37_thresholds.py` | `data out` | H6 | `out/37_limiares.csv`, `out/37_thresholds.log` |
| 21 | `38_multiple_testing.py` | `out` | Holm / BH over the 12 primary tests | `out/38_familia_primaria.csv` |
| 22 | `39_ei_summary.py` | `out` | Headline EI table across years and methods | `out/39_ei_resumo_tabela.csv` |
| 24 | `50_ballot_error.py` | `data out` | Addendum 8: null rates by office, fall in blank/null vs error-proneness and Lula share, mechanical bound | `out/50_*.csv`, `out/50_ballot_error.log` |
| 25 | `51_triangulation.py` | `out` | Addendum 9: ecological rates vs poll crosstabs | `out/51_triangulacao*.csv`, `out/51_triangulacao.log` |
| 26 | unzip + `52_turnout_age.py` | `data out` | Addendum 11: turnout by age band 2022/2026 (unzip command in the script header) | `out/52_comparecimento_idade.csv`, `out/52_turnout_age.log` |
| 23 | `40_figures.py` | `data out` | Four figures | `out/fig*.png` |

Packages: `duckdb pandas numpy scipy statsmodels pyarrow quadprog matplotlib pyei curl_cffi requests`.
Runtime on the Pi 5: steps 8-9 a few minutes per year; step 11 about 10 minutes per pair of years; step 12 did not finish in ~2 h per year and was stopped (no output used).
