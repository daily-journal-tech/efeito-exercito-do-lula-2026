# Análise estatística dos resultados do TSE: há assinatura empírica do canal "Exército do Lula" na virada de 2026?

> **Resposta curta.** Os dados oficiais mostram uma mobilização pró-Lula entre os turnos sem precedente nos ciclos de 2014 a 2022, mas não identificam o canal como causa. A virada veio sobretudo de quem não votou em candidato no 1º turno: eleitores que se abstiveram ou votaram branco/nulo respondem, nos modelos ecológicos, por algo entre 5,0 e 6,7 milhões dos 6,5 a 6,7 milhões de votos de mudança na margem. Erro de digitação na urna longa do 1º turno explica pouco disso: a taxa de nulos para presidente foi a mesma de 2022, e mesmo na leitura mais generosa (toda a queda de 1,82 milhão de brancos/nulos sendo correção de erro a favor de Lula) a parte dos não votantes ficaria em 3,2 a 4,9 milhões (adendo 8). Nos modelos ecológicos, os votos de Cury, Renan Santos e Caiado se dividiram quase ao meio; nas pesquisas, pendem para Flávio (40% a 44% para Lula entre os que escolheram), o que tornaria a parte dos não votantes ainda maior (adendo 9). Um estudo anterior, feito com código próprio, chega à mesma decomposição (adendo 11). O comparecimento subiu 1,87 ponto e subiu mais nas seções mais lulistas de cada município, o contrário do padrão de 2014, 2018 e 2022. Nenhuma medida de exposição ao canal ou a Janones prevê o ganho de Lula de modo que sobreviva à inferência robusta e à correção por múltiplos testes; o sinal mais forte, a base eleitoral de Janones em Minas, vale cerca de 16 mil votos e tem p entre 0,03 e 0,16 no bootstrap selvagem. Para o canal ter decidido a eleição, 41% dos seus 10,8 milhões de seguidores teriam de levar cada um um eleitor a mais às urnas, ou 20,5% converter um eleitor de Flávio: de 18 a 171 vezes os efeitos de mobilização ou persuasão digital medidos com desenho causal, e quase 6 vezes o de uma visita porta a porta. O desenho não separa o canal da campanha de Lula, dos debates, do fim da escala 6x1 nem do "susto" do 1º turno, porque todos atingiram o país inteiro ao mesmo tempo.
>
> **Como ler.** Toda estatística abaixo sai de um script em `scripts/` (ordem de execução em `scripts/README.md`) e de um arquivo em `out/`, citado junto do número. Intervalos são de 95%. "pp" é ponto percentual. Nada aqui descreve comportamento individual: inferência ecológica descreve seções e municípios. A seção "Plano pré-registrado" foi gravada às 20:51 (BRT) de 28/11/2026, antes de qualquer regressão de exposição de 2026 e antes de estimar a inclinação do comparecimento; até então só existiam os totais nacionais e a decomposição contábil (`scripts/20_decomposition.py`).
>
> **Dados.** Resultados por seção do TSE de 2014, 2018, 2022 e 2026 ([votacao_secao_2026_BR.zip](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip), [detalhe_votacao_secao_2026.zip](https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip) e os equivalentes de cada ano), votação de deputado federal por município ([votacao_candidato_munzona_2026.zip](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2026.zip)), Censo 2022 (SIDRA), Anatel (acessos de 09/2026), Bolsa Família (09/2026), Google Trends, e as notas dos outros quatro pesquisadores desta pasta (`fatos_linha_do_tempo_canal.md`, `pesquisas_eleitorais_entre_turnos.md` com `pesquisas_2026.csv`, `estudos_janones_2026.md`, `literatura_causal_efeitos_digitais.md`), lidas antes de desenhar os testes de exposição e de timing.

## Plano pré-registrado (hipóteses e o que conta a favor e contra)

Nenhum teste abaixo identifica efeito causal do canal: o tratamento é nacional, simultâneo a toda a campanha de 2º turno, e a exposição individual não é observada. Os testes procuram assinaturas que um efeito do canal deixaria nos dados agregados e que outras causas deixariam com menos probabilidade. "A favor" quer dizer "compatível com", não "prova".

- **H1, mobilização.** Se o canal levou eleitores de Lula às urnas, o comparecimento sobe mais entre turnos onde Lula foi forte no 1º turno. Estimando: inclinação de Δcomparecimento (pp do eleitorado) sobre a fatia de Lula no 1º turno, dentro do município (efeito fixo de município, seções como unidade), em 2026 menos a mesma inclinação em 2022, 2018 e 2014. A favor: diferença 2026−2022 positiva, com IC 95% acima de zero, que sobrevive ao controle da composição do 1º turno. Contra: diferença nula ou negativa, ou positiva só porque 2026 teve mais votos de eliminados em redutos de um lado. Uma diferença positiva também é prevista por qualquer mobilização pró-Lula (campanha de rua, transporte, máquina partidária), então não distingue o canal de outras causas.
- **H2, afinidade com Janones (MG).** Municípios mineiros com mais voto em André Janones para deputado federal (2022; 2026 se candidato; 2018) dão a Lula, no 2º turno de 2026, mais votos do que a composição do 1º turno prevê, e mais do que a mesma variável previa em 2022 e 2018. Estimando: coeficiente da fatia de Janones (por 1 desvio-padrão) na regressão da fatia de Lula no 2º turno (sobre o eleitorado) contra as fatias do 1º turno, efeito fixo de microrregião e controles demográficos, 2026 menos 2022 e 2026 menos 2018. A favor: diferença positiva com IC 95% acima de zero após correção de Holm. Contra: diferença compatível com zero com IC estreito. Contaminação conhecida: Janones fez campanha para Lula em 2022, então 2022 não é placebo puro; 2018 é o placebo mais limpo.
- **H3, conectividade.** Se o canal (WhatsApp) agiu, municípios com mais internet no domicílio (Censo 2022) ou mais acessos móveis 4G/5G por habitante (Anatel, 09/2026) dão a Lula ganho residual maior em 2026 do que em 2022 e 2018. Teste bilateral: conectividade também mede urbanização e renda. A favor: diferença 2026−2022 positiva e significativa após Holm. Contra: nula ou negativa.
- **H4, interesse de busca (Google Trends, UF).** Estados com mais buscas por "Exército do Lula" e "Janones" entre 04 e 25/10/2026 dão a Lula ganho residual maior. São 27 unidades: o poder é baixo, e o resultado só conta se o efeito mínimo detectável for informativo. Placebo: buscas por "Janones" no 2º turno de 2022 contra o ganho residual de 2022.
- **H5, timing.** Se o canal causou a virada, a média de pesquisas de 2º turno, corrigida por efeito de instituto, muda de nível depois dos saltos de seguidores do canal, e não antes. Contra: o movimento antecede o crescimento do canal, coincide com outro evento datado, ou não existe.
- **H6, limiar.** Calcular quantos votos líquidos decidiriam a eleição e quanto, por seguidor, o canal precisaria ter produzido; comparar com os efeitos medidos na literatura. Não é teste: é limite de plausibilidade.

Família de testes primários para correção múltipla (Holm, e Benjamini-Hochberg como referência): H1 (2026−2022, 2026−2018), H2 (Janones 2022 e Janones 2018 como proxies, cada um 2026−2022 e 2026−2018), H3 (internet no domicílio e 4G/5G por habitante, cada um 2026−2022 e 2026−2018), H4 (dois termos, 2026 contra 2022). Tudo o mais é secundário ou de robustez e é relatado como tal, inclusive o que não mostrar nada.

## 1. Decomposição: de onde veio o ganho de Lula entre os turnos

### Takeaway
Lula ganhou 10,38 milhões de votos entre os turnos e Flávio 3,72 milhões; Lula ficou com 73,6% do ganho somado dos dois, a maior fatia de um candidato do PT desde 2014. A mudança de 6,6 milhões na margem (de −2,22 milhões para +4,43 milhões) vem, nos modelos de transição, quase toda de quem não votou em candidato no 1º turno: brancos/nulos (+3,4 a +5,0 milhões líquidos para Lula) e abstencionistas (+1,2 a +2,8 milhões). Os eleitores de Cury, Renan Santos, Caiado e outros se dividiram quase ao meio (42% Lula, 38% Flávio) e somam entre −0,1 e +1,2 milhão na margem.

### Cited Findings
**Conferência com o total oficial.** Os totais por seção batem voto a voto com o arquivo oficial de totalização do TSE nos dois turnos: 1º turno Flávio 56.104.503 (47,03% dos válidos), Lula 53.879.538 (45,16%), Cury 3.448.569, Renan Santos 2.675.887, Caiado 2.605.148, comparecimento 125.275.835; 2º turno Lula 64.256.232 (51,79%), Flávio 59.826.041 (48,21%), comparecimento 128.236.074 — [TSE, br-c0001-e006257-u.json](https://resultados.tse.jus.br/oficial/ele2026/6257/dados/br/br-c0001-e006257-u.json), [TSE, br-c0001-e006258-u.json](https://resultados.tse.jus.br/oficial/ele2026/6258/dados/br/br-c0001-e006258-u.json); `scripts/10_section_parquet.py`, `out/10_section_parquet.log`. A abstenção por seção soma 33.469.667 no 1º turno contra 33.469.244 oficiais: a diferença de 423 são os eleitores das 41 seções não instaladas, que conto como abstenção — `out/11_build_panel.log`. (O dossiê factual registra uma divergência de 2.921 votos de Lula no 1º turno entre fontes de imprensa; o número acima é o do TSE.)

**Painel de seções.** 499.248 seções em 2026, todas presentes nos dois turnos; o eleitorado nacional é idêntico nos dois turnos (158.745.502), mas 55.722 seções têm eleitorado diferente entre turnos, somando 74.692 eleitores remanejados (voto em trânsito e ajustes), 0,05% do total — `scripts/11_build_panel.py`, `out/11_build_panel.log`. Mesma construção para 2022 (472.075 seções), 2018 (454.490) e 2014 (428.894).

**Identidade contábil (exata).** Ganho de Lula + ganho do adversário = votos dos eliminados + queda de branco/nulo + queda da abstenção — `scripts/20_decomposition.py`, `out/20_decomposicao_nacional.csv`:

| | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|
| Ganho do PT (votos) | 11.233.450 | 15.698.855 | 3.086.495 | 10.376.694 |
| Ganho do adversário | 16.143.944 | 8.520.837 | 7.134.009 | 3.721.538 |
| Votos dos eliminados no 1º turno | 25.858.923 | 26.431.688 | 9.897.870 | 9.321.993 |
| Queda de branco/nulo | 3.957.475 | −780.793 | −247.790 | 1.816.000 |
| Queda da abstenção | −2.439.004 | −1.431.203 | 570.424 | 2.960.239 |
| Variação do comparecimento (pp) | −1,71 | −0,97 | +0,37 | +1,87 |
| Fatia do PT no ganho dos dois finalistas | 41,0% | 64,8% | 30,2% | 73,6% |

Por região em 2026, a fatia de Lula no ganho dos finalistas foi 97,1% no Norte, 88,1% no Nordeste, 71,2% no Sudeste, 62,1% no Centro-Oeste e 60,6% no Sul; o comparecimento caiu 1,82 pp no Norte e subiu entre 1,66 e 2,43 pp nas demais — `out/20_decomposition.log`. Por UF, o comparecimento caiu entre 5,7 e 8,1 pp no Amapá, Roraima e Acre e subiu 3,26 pp na Bahia e 2,98 pp em Pernambuco — `out/20_decomposicao_uf.csv`.

**Matriz de transição.** Modelo de Goodman: a fatia do eleitorado da seção em cada opção do 2º turno (Lula, Flávio, branco/nulo, abstenção) é combinação linear das fatias do 1º turno (Lula, Flávio, Cury, Renan, Caiado, outros, branco/nulo, abstenção), com coeficientes constantes dentro do estrato. Estimadores: mínimos quadrados sem restrição (OLS); mínimos quadrados com coeficientes entre 0 e 1 e linhas somando 100% (Goodman restrito, resolvido como programa quadrático exato); por estrato nacional, por UF (27 + exterior) ou por região geográfica intermediária do IBGE (134), agregando os fluxos; seções ou municípios; ponderado pelo eleitorado ou não. Intervalos: bootstrap de 300 reamostragens de municípios (100 no estrato por região intermediária), semente fixa — `scripts/21_ei.py`, `out/21_ei_matrizes_2026_2022.csv`, `out/21_ei_resumo_2026_2022.csv`, `out/21_ei_2026_2022.log`. Especificação principal: Goodman restrito, seções, ponderado, por UF.

| 2026, % da linha (IC 95%) | → Lula | → Flávio | → branco/nulo | → abstenção |
|---|---|---|---|---|
| Lula 1º turno | 98,9 | 0,0 | 0,2 | 1,0 |
| Flávio 1º turno | 0,2 | 98,8 | 0,3 | 0,7 |
| Cury | 53,2 [51,7; 54,8] | 28,0 [26,0; 29,7] | 15 | 4 |
| Renan Santos | 40,1 | 34,5 | 16,5 | 8,9 |
| Caiado | 32,6 [26,8; 37,2] | 52,1 [49,5; 54,7] | 11 | 4 |
| Branco/nulo | 62,4 [59,5; 63,7] | 1,2 [1,1; 2,7] | 36 | 0 |
| Abstenção | 9,6 [9,3; 10,2] | 2,4 [2,0; 2,6] | 1 | 87 |
| Todos os eliminados juntos | 42,2 [40,3; 43,6] | 38,1 [37,2; 38,7] | 14,3 | 5,4 |

Em votos brutos, o modelo principal atribui a Lula 3,23 milhões [3,10; 3,41] de eleitores que tinham se abstido no 1º turno, contra 0,79 milhão [0,67; 0,85] a Flávio, e 3,72 milhões [3,55; 3,80] de eleitores que tinham votado branco ou nulo — `out/21_ei_resumo_2026_2022.csv`. A figura 2 (`out/fig2_transicao_2026_2022.png`) mostra as matrizes de 2026 e 2022 lado a lado.

**Mudança na margem por origem (milhões de votos, Lula menos Flávio)** — `scripts/39_ei_summary.py`, `out/39_margem_por_origem.csv`:

| Especificação | Eleitores de Lula | de Flávio | Cury | Renan | Caiado | Outros | Branco/nulo | Abstenção | Total |
|---|---|---|---|---|---|---|---|---|---|
| Restrito, seções, nacional | 0,00 | +0,35 | +1,09 | −0,25 | −0,57 | −0,38 | +4,15 | +2,13 | +6,53 |
| Restrito, seções, por UF (principal) | −0,61 | +0,75 | +0,87 | +0,15 | −0,51 | −0,13 | +3,65 | +2,44 | +6,61 |
| Restrito, seções, por região intermediária | −0,71 | +1,06 | +0,80 | −0,04 | −0,54 | −0,17 | +3,39 | +2,82 | +6,60 |
| Restrito, municípios, nacional | 0,00 | 0,00 | +1,80 | −0,90 | −0,45 | −0,59 | +5,03 | +1,67 | +6,55 |
| Restrito, municípios, por UF | −1,43 | +1,67 | +0,76 | +1,15 | −0,73 | +0,05 | +3,61 | +1,54 | +6,63 |
| OLS, seções, nacional | +2,80 | −1,77 | +1,00 | +0,07 | −0,29 | −0,20 | +3,79 | +1,24 | +6,66 |
| Restrito, seções, não ponderado | −0,07 | +0,39 | +1,00 | −0,22 | −0,59 | −0,35 | +4,11 | +2,22 | +6,49 |

O total difere de 6,65 milhões (mudança observada) só por arredondamento e pelas seções com eleitorado diferente entre turnos.

**Limites determinísticos (método dos limites de Duncan e Davis, célula a célula, somados nas seções).** Para Cury, Renan, Caiado, outros e branco/nulo, todas as células ficam entre 0% e 100% (ou quase): os dados sozinhos não dizem nada sobre para onde foram esses eleitores. Para abstencionistas → Lula, 0% a 97,1%. Só as linhas dos finalistas têm limites informativos (Lula → Lula ao menos 9,8%) — `out/21_ei_bounds_2026_2022.csv`, `out/21_ei_2026_2022.log`.

**Modelo bayesiano RxC (Rosen, Jiang, King e Tanner 2001, multinomial-Dirichlet, via PyEI).** Ajustado em 500 seções sorteadas (semente fixa), cada seção com sua própria matriz, respeitando os limites de cada seção — `scripts/22_ei_rxc_bayes.py`, `out/22_rxc_2026.csv`, `out/22_rxc_2022.csv`. Não concluído: as duas execuções foram paradas depois de cerca de 2 horas sem terminar (ver adendo 10). Nenhum número deste modelo é usado nestas notas.

### Inferences
- A virada é, aritmeticamente, uma virada de não votantes: abstencionistas e brancos/nulos do 1º turno respondem por 5,0 a 6,7 milhões dos ~6,6 milhões de mudança na margem em todas as especificações, e os eliminados por −0,1 a +1,2 milhão. Esse resultado é estável entre estimadores, níveis de agregação e pesos.
- A divisão entre "abstenção" e "branco/nulo" não é estável: a soma das duas é robusta, a partilha entre elas não (branco/nulo +3,4 a +5,0; abstenção +1,2 a +2,8). As duas fatias do 1º turno são altas nos mesmos lugares, e o modelo de Goodman tem dificuldade de separar linhas correlacionadas. A leitura segura é "eleitores que não escolheram candidato no 1º turno".
- A taxa de 62% de brancos/nulos do 1º turno indo para Lula é muito maior que em 2022 (16%), 2018 (28%) e 2014 (44%). Uma explicação possível, não testada aqui, é erro de digitação na urna longa do 1º turno (seis cargos) concentrado no eleitorado de menor escolaridade, que tende a votar no PT; outra é o viés de agregação de Goodman (onde há mais brancos/nulos também houve mais mobilização). Os limites determinísticos (0% a 100%) não permitem decidir.
- Os eleitores de Cury foram mais para Lula (cerca de 53% contra 28%); os de Caiado mais para Flávio (cerca de 52% contra 33%); os de Renan Santos se dividiram. Isso descreve seções, não pessoas.

### Gaps
- Nenhuma especificação ecológica identifica trocas cruzadas entre os finalistas (eleitor de Flávio no 1º turno que votou Lula no 2º e vice-versa): o modelo restrito tende a zerá-las por construção, e os limites determinísticos vão de 0% a 77,8%. Uma conversão de 1% dos eleitores de Flávio compensada por 1% dos de Lula no sentido contrário é invisível nestes dados.
- Os intervalos de bootstrap medem só a variação amostral entre municípios; a incerteza de modelo (a suposição de taxas constantes) é maior e está representada pela dispersão entre as linhas da tabela, não pelos colchetes.

## 2. 2026 foi incomum frente a 2014, 2018 e 2022?

### Takeaway
Sim, em dois pontos: o comparecimento subiu 1,87 pp entre os turnos (nos três ciclos anteriores variou entre −1,71 e +0,37 pp), e a taxa líquida de abstencionistas do 1º turno indo para o PT (9,6% para Lula contra 2,4% para Flávio) não tem paralelo (2022: 2,3% contra 4,1%; 2018: 1,3% contra 1,2%; 2014: 0,3% contra 3,7%). A divisão dos votos dos eliminados (42% PT, 38% adversário) fica dentro da faixa histórica (de 32% em 2014 a 53% em 2018). Foi também a primeira vez, desde 1989, que o líder do 1º turno perdeu o 2º, numa disputa em que a vantagem inicial era a menor da série (1,86 pp).

### Cited Findings
- Comparecimento entre turnos: 2014 −1,71 pp, 2018 −0,97, 2022 +0,37, 2026 +1,87 — `scripts/20_decomposition.py`, `out/20_decomposicao_nacional.csv`.
- Eliminados → PT / → adversário (Goodman restrito, seções, por UF): 2014 32,4% [30,3; 34,2] / 54,3% [52,3; 56,4]; 2018 53,0% [52,0; 53,7] / 27,3% [26,6; 27,9]; 2022 36,4% [34,1; 37,4] / 43,3% [41,4; 46,0]; 2026 42,2% [40,3; 43,6] / 38,1% [37,2; 38,7] — `out/21_ei_resumo_2026_2022.csv`, `out/21_ei_resumo_2018_2014.csv`.
- Abstencionistas do 1º turno → PT / → adversário (mesma especificação): 2014 0,3% / 3,7%; 2018 1,3% / 1,2%; 2022 2,3% [2,0; 2,8] / 4,1% [3,6; 4,5]; 2026 9,6% [9,3; 10,2] / 2,4% [2,0; 2,6] — mesmos arquivos. Em 2022, a abstenção do 1º turno rendeu 0,76 milhão de votos a Lula e 1,33 milhão a Bolsonaro; em 2026, 3,23 milhões a Lula e 0,79 milhão a Flávio.
- Branco/nulo do 1º turno → PT: 2014 43,5%, 2018 28,3%, 2022 16,2%, 2026 62,4% — mesmos arquivos.
- Mudança na margem do PT entre turnos (Goodman restrito, por UF): 2014 −4,77 milhões, 2018 +7,19, 2022 −3,97, 2026 +6,61 — `out/39_margem_por_origem.csv`. Em 2018 o ganho de Haddad veio dos eleitores de Ciro (+9,5 milhões); em 2026 veio de branco/nulo e abstenção.
- Líder do 1º turno e vencedor do 2º, dados do TSE: 2002 Lula (46,44%, vantagem 23,25 pp) venceu; 2006 Lula (48,61%, 6,97 pp) venceu; 2010 Dilma (46,91%, 14,29 pp) venceu; 2014 Dilma (41,59%, 8,05 pp) venceu; 2018 Bolsonaro (46,03%, 16,75 pp) venceu; 2022 Lula (48,43%, 5,23 pp) venceu; 2026 Flávio (47,03%, 1,86 pp) perdeu por 3,57 pp — `scripts/36_runoff_history.py`, `out/36_historico_segundo_turno.csv`, a partir de [votacao_candidato_munzona_2002.zip](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2002.zip) e equivalentes de 2006 e 2010. Em 1989 (arquivo do TSE indisponível no CDN, HTTP 404) Collor liderou o 1º turno e venceu o 2º por 53,03% a 46,97% — [Congresso em Foco](https://www.congressoemfoco.com.br/noticia/123470/eleicoes-presidenciais-veja-as-disputas-mais-apertadas-desde-1989); [DW, citada em literatura_causal_efeitos_digitais.md](https://www.dw.com/pt-br/elei%C3%A7%C3%A3o-presidencial-nunca-teve-virada-no-segundo-turno/a-63524154). Em 1994 e 1998 não houve 2º turno.
- Governador em 2º turno ao mesmo tempo que presidente, fator que costuma segurar o comparecimento: 14 UFs em 2014, 14 em 2018, 12 em 2022 e só 6 em 2026 (AC, AM, DF, ES, RN, TO) — `scripts/12_governor_runoffs.py`, `out/12_governador_2turno.csv`.

### Inferences
- A alta do comparecimento de 2026 aconteceu com menos disputas estaduais simultâneas do que em qualquer ciclo anterior da série; disputas de governador não explicam a alta. São Paulo, Bahia, Pernambuco e Rio Grande do Sul, sem 2º turno de governador em 2026 e com ele em 2022, tiveram altas de 2,2 a 3,3 pp.
- O que distingue 2026 não é a divisão dos eleitores de terceiros, mas a mobilização líquida de quem não tinha votado em candidato. Isso é compatível com um efeito do canal e com qualquer outra mobilização pró-Lula.
- A virada é inédita no Brasil, mas pequena em tamanho: a vantagem de Flávio no 1º turno (1,86 pp) foi a menor de todas as disputas com 2º turno desde 2002. A literatura comparada (notas de literatura, seção 5) diz que, na América Latina, o segundo colocado vence mais da metade das disputas quando a vantagem inicial é menor que 6 a 7 pp.

### Gaps
- 1989 vem de fontes secundárias, não do TSE. Não estendi a matriz de transição a 2002–2010 (só totais nacionais).

## 3. Assinatura de mobilização (H1)

### Takeaway
A hipótese H1 passa no teste pré-registrado: em 2026, dentro do mesmo município, o comparecimento subiu mais nas seções onde Lula foi mais forte no 1º turno (+0,16 pp por 10 pp de fatia de Lula, com controles), enquanto em 2014, 2018 e 2022 a inclinação era negativa ou nula. A diferença 2026 − 2022 é +0,34 pp por 10 pp [0,30; 0,37], muito acima do ruído. Em votos, porém, essa diferença dentro dos municípios vale pouco (cerca de 48 mil votos líquidos); o grosso da mobilização pró-Lula aparece no nível, não na inclinação. E a assinatura é a de qualquer mobilização pró-Lula, não especificamente a do canal.

### Cited Findings
Especificação (fixada antes de rodar): unidade = seção do Brasil com 50 ou mais eleitores e mesmo eleitorado nos dois turnos; desfecho = (votos do 2º turno − votos do 1º turno) / eleitorado, em pp; regressor = fatia do candidato do PT nos válidos do 1º turno, em pp (coeficiente por 10 pp); efeito fixo de município; peso = eleitorado; anos empilhados com efeito fixo município × ano; erro-padrão agrupado por município (5.700 grupos) e, como robustez, por UF. Especificação B acrescenta as fatias de cada eliminado, a fatia de branco/nulo e o comparecimento do 1º turno (para não confundir com regressão à média) — `scripts/31_turnout_slope.py`, `out/31_inclinacao_comparecimento.csv`, `out/31_turnout_slope.log`.

| Inclinação (pp por 10 pp de PT no 1º turno) | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|
| A, sem controles | −0,14 [−0,24; −0,05] | +0,13 [0,10; 0,17] | −0,09 [−0,12; −0,06] | +0,34 [0,29; 0,40] |
| B, com controles (principal) | −0,23 [−0,28; −0,19] | −0,03 [−0,07; 0,01] | −0,18 [−0,21; −0,14] | +0,16 [0,10; 0,22] |

Diferenças, especificação B: 2026 − 2022 = +0,34 [0,30; 0,37]; 2026 − 2018 = +0,19 [0,15; 0,23]; 2026 − 2014 = +0,39 [0,31; 0,48]; com erro agrupado por UF (28 grupos), 2026 − 2022 = +0,34 [0,27; 0,40]. Desvio-padrão da fatia de Lula dentro do município em 2026: 7,3 pp — `out/31_turnout_slope.log`. A figura 3 (`out/fig3_comparecimento_por_ciclo.png`) mostra as quatro curvas.

Composição dos eleitores a mais: dentro do município, para cada 100 eleitores a mais numa seção entre os turnos, Lula ganhou 64,5 [62,4; 66,5] votos e Flávio 37,3 [35,3; 39,3] em 2026; em 2022, Lula 54,8 e Bolsonaro 43,3; em 2018, Haddad 36,6 e Bolsonaro 36,5 — `out/31_marginal_composition.csv`. (A soma passa de 100 porque a seção que mobiliza mais também redistribui eliminados e brancos.)

Tradução em votos: se a inclinação de 2026 fosse igual à de 2022, e supondo que os eleitores marginais votam como a sua seção, a margem de Lula seria menor em 47,6 mil votos [42,6; 52,6 mil]; a diferença de inclinação realoca cerca de 127 mil eleitores entre seções do mesmo município — `scripts/37_thresholds.py`, `out/37_limiares.csv`.

Estudo independente com desenho parecido: Pessini Sobreira (27/10/2026, sem revisão por pares) encontrou alta de 1,92 pp contra 0,35 pp em 2022 e 53 votos de Lula e 35 de Flávio por 100 eleitores a mais dentro do município — [Zenodo](https://zenodo.org/records/23840018), resumido em `estudos_janones_2026.md`. Meus números concordam em sinal e ordem de grandeza (1,87 e 0,37 pp no comparecimento; 64,5 e 37,3 por 100), com especificação diferente.

### Inferences
- H1 a favor, nos termos pré-registrados: diferença positiva, IC acima de zero, robusta à composição do 1º turno e ao agrupamento por UF, e única nos quatro ciclos. Holm sobre os 12 testes primários: p ajustado < 0,0001 (`out/38_familia_primaria.csv`).
- O que a inclinação dentro do município mede é pequeno em votos (≈48 mil). A mobilização pró-Lula que decidiu a eleição aparece no nível (o comparecimento subiu em quase todo o país) e entre municípios e estados (Nordeste e Sudeste mais que Norte), e isso o efeito fixo de município absorve. Este teste confirma o tipo de mobilização, não o seu tamanho.
- O teste não distingue canais de mobilização. A campanha de Lula anunciou em 05 e 06/10 foco nos 30 milhões de abstencionistas, houve atos de rua, apelo ao voto de idosos e o medo do retorno dos Bolsonaro (Quaest: 45% contra 42%), segundo `fatos_linha_do_tempo_canal.md` e `estudos_janones_2026.md`. Todos preveem a mesma inclinação.

### Gaps
- Não há variável de exposição ao canal por seção. A inclinação mostra quem foi mobilizado (seções lulistas), não por quem.
- Não testei clima, transporte ou a prorrogação da votação até 19h em 25/10 (33,8 mil votos depois das 17h, segundo o dossiê factual), nem a idade do eleitorado por seção.

## 4. Proxies de exposição e dose-resposta (H2, H3, H4)

### Takeaway
Nenhuma medida de exposição passa ao mesmo tempo na inferência robusta e na correção de Holm. A base de Janones em Minas prevê um ganho de Lula em 2026 maior do que em 2022 e 2018 (+0,10 a +0,13 pp do eleitorado por desvio-padrão, o maior entre 101 deputados mineiros usados como placebo), mas o bootstrap selvagem dá p entre 0,03 e 0,16 e Holm conservador entre 0,25 e 0,79; o efeito, se real, vale da ordem de 16 mil votos. Internet no domicílio prevê ganho maior que em 2022 mas igual ao de 2018: o ano anômalo é 2022, não 2026. Acessos móveis 4G/5G e banda larga fixa não mostram nada. Buscas no Google por "Exército do Lula" por UF têm coeficiente positivo em 2026, mas a diferença contra o placebo de 2022 não é significativa e o mesmo índice também "prevê" o resultado de 2022.

### Cited Findings
**Especificação comum (fixada antes de rodar).** Unidade = município. Desfecho principal = votos de Lula no 2º turno / eleitorado (pp). Regressores = sete fatias do 1º turno sobre o eleitorado (Lula, adversário, três eliminados principais, outros, branco/nulo; abstenção omitida), proxy padronizada (média 0, desvio-padrão 1, mesma escala em todos os anos), controles (log da população, log da renda domiciliar per capita, alfabetização 15+, fatia de 60+ do Censo 2022, famílias no Bolsa Família por habitante em 09/2026), efeito fixo de microrregião (MG) ou UF (Brasil) interagido com ano, peso = eleitorado, anos empilhados, erro agrupado por microrregião. Estimando = coeficiente de 2026 menos o de 2022 e menos o de 2018 — `scripts/32_exposure.py`, `out/32_exposicao.csv`, `out/32_exposicao_dif.csv`, `out/32_exposure.log`. Covariáveis: `scripts/05_build_covariates.py`, `data/derived_covariates/covariates_municipio.csv` (5.571 municípios; fontes no README da pasta).

**H2, afinidade com Janones (853 municípios de MG, 66 microrregiões).** Janones teve 178.660 votos para deputado federal em 2018 (1,77% dos válidos de MG, Avante), 238.967 em 2022 (2,14%, Avante) e 78.780 em 2026 (0,69%, Rede), queda de 67% contra 2022 — `scripts/30_deputy_shares_mg.py`, `out/30_deputy_shares_mg.log`, a partir de [votacao_candidato_munzona_2026.zip](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2026.zip). A queda de 67% confere com a Folha citada no dossiê factual.

| Proxy (pp do eleitorado por DP) | Coef. 2018 | Coef. 2022 | Coef. 2026 | 2026 − 2022 | 2026 − 2018 |
|---|---|---|---|---|---|
| Voto em Janones 2022 | 0,02 | 0,01 | 0,12 | +0,115 [0,037; 0,192]; p CR1 0,004; p selvagem 0,158 | +0,098 [0,053; 0,143]; p CR1 < 0,001; p selvagem 0,042 |
| Voto em Janones 2018 | | | | +0,127 [0,058; 0,196]; p selvagem 0,101 | +0,130 [0,080; 0,180]; p selvagem 0,028 |

p selvagem = bootstrap selvagem restrito por microrregião, pesos de Webb, 999 sorteios — `scripts/33b_janones_wild.py`, `out/33b_janones_wild.csv`. Agrupando por mesorregião (12 grupos), o p selvagem de 2026 − 2022 sobe para 0,30 a 0,36 — `scripts/33_janones_robustez.py`, `out/33_janones_robustez.csv`. O desfecho Flávio não muda (2026 − 2022: −0,015 [−0,068; 0,038]); o comparecimento sim (+0,099 [0,064; 0,133]) — `out/32_exposicao_dif.csv`.

Robustez da diferença 2026 − 2022 para Janones 2022 (pp por DP): sem os 1% mais expostos +0,170 [0,097; 0,243]; sem a microrregião de Ituiutaba (cidade natal) +0,145 [0,026; 0,265]; log da fatia +0,204 [0,120; 0,288]; posto percentil +0,174 [0,097; 0,251]; efeito fixo de mesorregião +0,120; sem peso +0,132 [0,030; 0,234] — `out/33_janones_robustez.csv`.

Placebo com 101 deputados federais mineiros que tiveram 20 mil votos ou mais em 2022 (a fatia de cada um como proxy, mesma especificação): Janones tem a maior diferença 2026 − 2022 das 101 (+0,115); só 1% dos candidatos têm diferença igual ou maior e 5% têm diferença absoluta igual ou maior. A distribuição tem média −0,008 e desvio-padrão 0,049; no extremo oposto está Nikolas Ferreira (PL, −0,152), associado à "Tropa do Flávio" segundo o dossiê factual; Leonardo Monteiro (PT) tem +0,079 — `out/32_placebo_deputados.csv`, `out/32_exposure.log`. A figura 4 (`out/fig4_janones_residuo.png`) mostra o resíduo por faixa de voto em Janones.

Tamanho: com o coeficiente estimado, os municípios mineiros deram a Lula, em 2026, 15,7 mil votos [5,1; 26,2 mil] a mais do que dariam se todos tivessem a exposição do município menos janonista; é um limite superior do efeito local — `out/37_limiares.csv`.

**H3, conectividade (5.570 municípios, 558 microrregiões, efeito fixo de UF).**

| Proxy (pp do eleitorado por DP) | 2018 | 2022 | 2026 | 2026 − 2022 | 2026 − 2018 |
|---|---|---|---|---|---|
| Domicílios com internet (Censo 2022) | 0,60 [0,42; 0,77] | 0,19 [0,07; 0,31] | 0,59 [0,44; 0,74] | +0,40 [0,30; 0,51] | −0,01 [−0,17; 0,16] |
| Acessos móveis 4G/5G por habitante (Anatel 09/2026, winsorizado 1%-99%) | 0,07 | 0,09 | 0,11 | +0,02 [−0,04; 0,08] | +0,05 [−0,04; 0,13] |
| Banda larga fixa por domicílio (secundário) | 0,11 | 0,06 | 0,05 | −0,00 [−0,08; 0,07] | −0,06 [−0,15; 0,04] |

Fonte: `out/32_exposicao.csv`, `out/32_exposicao_dif.csv`.

**H4, Google Trends por UF (27 unidades).** Índices de 0 a 100 relativos à UF de maior fatia de buscas, de 04 a 25/10/2026 ("Exército do Lula": Roraima 100, Rio Grande do Norte 40, Piauí 38; abaixo do limiar no Amapá, Rondônia e Acre) e de 02 a 30/10/2022 ("Janones": Minas 100, DF 89) — `scripts/07_trends_geo.py`, `data/google_trends/geo_REGION_*.json`, consultados em 28/11/2026 no [Google Trends](https://trends.google.com/trends/explore?geo=BR). Mesma especificação municipal, com efeito fixo de macrorregião (o índice só varia por UF), erro agrupado por UF e bootstrap selvagem de Webb — `scripts/35_trends.py`, `out/35_trends.csv`:
- "Exército do Lula" 2026 no desfecho de 2026: +0,32 pp por DP [0,04; 0,61]; "Janones" 2022 no desfecho de 2022: +0,07 [−0,01; 0,16]; diferença +0,25 [−0,06; 0,56], p 0,115 (selvagem 0,106). Com posto em vez do índice bruto: +0,19 [−0,05; 0,44].
- "Janones" 2026 contra "Janones" 2022: +0,21 [−0,08; 0,50], p 0,148 (selvagem 0,252); com posto +0,41 [0,01; 0,80], p 0,044 (selvagem 0,082).
- Falsificação: o índice "Exército do Lula" de 2026 aplicado ao desfecho de 2022 dá +0,11 [−0,20; 0,42]; e o índice de buscas por "Lula" (atenção genérica) dá +0,08 em 2026 e +0,47 em 2022.
- Efeito mínimo detectável (80% de poder, 5%) da diferença: cerca de 0,44 pp por DP.

**Correção para múltiplos testes (12 testes primários pré-registrados)** — `scripts/38_multiple_testing.py`, `out/38_familia_primaria.csv`: com p analíticos (CR1), Holm mantém H1 (os dois), H2 (os quatro, p ajustado de <0,001 a 0,022) e internet × 2022 de H3. Usando o p do bootstrap selvagem onde ele existe (H2 e H4), Holm mantém só H1 (os dois) e internet × 2022; os quatro testes de H2 ficam com p ajustado entre 0,25 e 0,79, e os de H4 entre 0,71 e 1.

### Inferences
- H2: o sinal tem a direção prevista, é o maior entre 101 placebos e sobrevive a todas as variações de especificação, mas não à inferência que leva em conta poucos grupos com alta alavancagem (a fatia de Janones concentra-se no Triângulo Mineiro). O erro-padrão analítico subestima a incerteza: a dispersão entre os 101 placebos (0,049) é maior que o erro-padrão de Janones (0,039). Leitura honesta: indício fraco, compatível com um efeito local de afinidade, e pequeno (≈16 mil votos, 0,36% da margem). Mesmo se real, não separa o canal da presença de Janones na própria campanha de 2026 (ele também estava na urna no 1º turno) nem de qualquer outra coisa que aconteceu no Triângulo.
- H3: contra. A diferença positiva contra 2022 some contra 2018. O coeficiente da internet no domicílio muda de ciclo para ciclo por razões que nada têm a ver com o canal (2022 foi o ano em que a internet quase não previu o ganho do PT). A mesma variável não pode ser placebo de um ano e tratamento de outro sem um modelo do que mudou.
- H4: inconclusivo por falta de poder. Com 27 unidades, só um efeito maior que 0,44 pp por DP seria detectável; a estimativa fica abaixo disso e o mesmo índice prevê, em parte, o resultado de 2022, sinal de que mede uma característica estável dos estados.

### Gaps
- Não existe dado geográfico dos seguidores do canal (o dossiê factual e as notas de estudos procuraram e não acharam). Todas as proxies medem afinidade ou conectividade, não exposição.
- O índice "Exército do Lula" de 2026 não tem equivalente em 2022 (o canal não existia); a comparação usa "Janones" 2022, que mede outra coisa.
- Medição: Trends é relativo e ruidoso em UFs pequenas (Roraima = 100); Anatel atribui linhas ao município de cadastro (há municípios com 4,9 linhas por habitante); o Censo é de 2022.

## 5. Timing: média de pesquisas, crescimento do canal e eventos (H5)

### Takeaway
A média das pesquisas de 2º turno, corrigida pelo efeito de cada instituto, subiu cerca de 1 ponto para Lula entre a primeira semana (05 a 11/10) e a segunda (12 a 18/10) e ficou parada na terceira (19 a 24/10), justamente quando o canal dobrou de ~5 para ~10 milhões de seguidores e houve a live de Lula com Janones (22/10). A alta da segunda semana coincide com o crescimento inicial do canal, com a aprovação e promulgação do fim da escala 6x1 (14 e 16/10) e com as notícias da PF sobre Flávio (14 e 17/10). Com 57 pesquisas, não há como separar essas causas. O resultado final ficou 2,8 pontos acima da média da véspera, erro que as pesquisas não conseguem atribuir a nada.

### Cited Findings
- Dados: 57 pesquisas de 2º turno com campo inteiramente depois de 04/10, de 21 institutos (a segunda linha da Nexus de 23 a 24/10, de cenário não informado, foi excluída como recomendam as notas de pesquisas). Medida: Lula / (Lula + Flávio) nos votos totais — `pesquisas_2026.csv` (cópia em `data/pesquisas_2026/`), `scripts/34_polls.py`, `out/34_pesquisas_usadas.csv`.
- Modelo transparente: mínimos quadrados ponderados com efeito fixo de instituto e uma média por semana (data do meio do campo), erro robusto HC1; 11, 22 e 24 pesquisas por semana, 17 institutos com pesquisa em duas semanas ou mais. Níveis (instituto médio): semana 1 48,10% [47,53; 48,68]; semana 2 49,14% [48,89; 49,39]; semana 3 48,99% [48,80; 49,19]. Mudanças: semana 2 − semana 1 = +1,04 pp [0,36; 1,72]; semana 3 − semana 2 = −0,15 pp [−0,47; 0,17] — `out/34_contrastes_fe.csv`, `out/34_niveis_semanais_fe.csv`.
- Modelo de passeio aleatório diário com efeitos de instituto (hiperparâmetros por máxima verossimilhança marginal): a verossimilhança quase não distingue desvios diários entre 0,02 e 0,2 pp e escolhe uma média muito suave, que sobe só 0,30 pp [−0,35; 0,95] entre 06 e 23/10 e chega a 48,97% [48,50; 49,44] em 24/10, contra 51,79% no resultado (erro de 2,81 pp). Com desvio diário de 0,3 (0,7 unidade de log-verossimilhança abaixo), as mudanças semanais são +0,41, +0,42 e +0,07 pp — `out/34_media_pesquisas.csv`, `out/34_contrastes.csv`, `out/34_polls.log`.
- Seguidores do canal (série de fontes diversas, sem método comum): ~55 mil em 05/10, 1 milhão em 06/10, 1,5 milhão em 07/10, 3,3 milhões em 11/10, 4,3 milhões em 15/10, 5 milhões em 17/10, 5,5 milhões em 20/10, 7 milhões em 21/10, ~10 milhões em 23/10 e 10,8 milhões em 25/10 — `fatos_linha_do_tempo_canal.md` (tabela "Seguidores ao longo do tempo") e `estudos_janones_2026.md` (TSE via Pessini Sobreira; LABHDUFBA), transcritos em `scripts/08_follower_series.py`, `data/canal_seguidores/seguidores.csv`. Figura 1: `out/fig1_pesquisas_canal.png`.
- Eventos datados no mesmo período, do dossiê factual: suspensão e restabelecimento do canal (11 e 13/10), aprovação do fim da 6x1 no Senado (14/10) e promulgação (16/10), relatório da PF sobre Flávio como "usuário master" de offshore (14 e 15/10), PF sobre Willer Tomaz (17/10), PEC da tarifa zero (15 e 16/10), debate da Band (18/10), Janones na UTI e canal parado por 12 horas (19/10), live Lula-Janones (22/10), debate da Globo (23/10), bloqueio de R$ 6 bilhões de Willer Tomaz (23/10), apoios partidários a Flávio (05 a 13/10) e gasto de Flávio em anúncios na Meta 6,2 vezes o de Lula (15 a 21/10) — `fatos_linha_do_tempo_canal.md`.
- Interesse nacional de busca (Google Trends) por "Exército do Lula" e "Janones", diário, de 20/09 a 05/11/2026: `data/google_trends/interest_BR_*.json` (`bun run trends interest`), não usado em teste.

### Inferences
- H5, contra a versão forte da hipótese: se o canal tivesse produzido a virada de forma visível nas pesquisas, a terceira semana, com o canal dobrando e a live com Lula, deveria mostrar movimento; mostra −0,15 pp [−0,47; 0,17]. Essa semana tem poder para detectar uma mudança de cerca de 0,45 pp (2,8 × erro-padrão de 0,16).
- A alta da segunda semana é compatível com o canal (de 1,5 para 5 milhões de seguidores) e com pelo menos quatro outros eventos. Com 3 semanas e uma série de seguidores que só cresce, qualquer variável crescente "explica" a alta.
- A diferença de 2,8 pontos entre a média das pesquisas e o resultado é a assinatura de uma mobilização que as pesquisas não viram (os modelos de eleitor provável não previram o comparecimento, segundo AtlasIntel e Quaest no dossiê). Se o canal agiu sobre o comparecimento no fim da campanha, as pesquisas não podem medi-lo; a evidência a favor ou contra teria de vir de outro lugar.

### Gaps
- Não há série diária oficial de seguidores, nem de visualizações e encaminhamentos por dia.
- As pesquisas de 2026 não perguntaram se o entrevistado seguia o canal (notas de pesquisas e dossiê factual).

## 6. Limiares: quanto o canal precisaria ter feito para decidir a eleição (H6)

### Takeaway
A margem oficial foi 4.430.191 votos. Para virar o resultado, o canal teria de ter convertido, em termos líquidos, 2.215.096 eleitores de Flávio, ou levado às urnas 4.430.192 eleitores de Lula que não iriam votar: 20,5% ou 41,0% dos 10,8 milhões de seguidores, cada um responsável por um voto a mais, supondo que todos fossem eleitores e que nenhum já fosse votar em Lula de qualquer forma. Aplicados aos 10,8 milhões de seguidores, os maiores efeitos digitais medidos com desenho causal produzem de 26 mil a 251 mil votos de margem, entre 0,6% e 5,7% do necessário. Para o canal sozinho ter decidido a eleição, seu efeito por seguidor teria de ser de 18 a 171 vezes esses efeitos.

### Cited Findings
- Margem e limiares: `scripts/37_thresholds.py`, `out/37_limiares.csv`, com os totais oficiais do TSE ([br-c0001-e006258-u.json](https://resultados.tse.jus.br/oficial/ele2026/6258/dados/br/br-c0001-e006258-u.json)). Fração dos seguidores: conversão 20,51% (10,8 milhões, 25/10) ou 20,32% (10,9 milhões, pico); mobilização 41,02% ou 40,64%.
- Efeito necessário por seguidor, todos tratados: 41,0 pp de comparecimento ou 20,5 pp de mudança de voto.
- Efeitos da literatura, transcritos de `literatura_causal_efeitos_digitais.md` e aplicados a 10,8 milhões de pessoas tratadas (efeito na margem; quantas vezes teria de ser maior para virar): mensagem de comparecimento no Facebook, Bond et al. 2012, +0,39 pp → 42 mil votos (105 vezes); Jones et al. 2017, +0,24 pp → 26 mil (171 vezes); anúncios em rede social, Aggarwal et al. 2023, +0,4 pp entre simpatizantes → 43 mil (103 vezes); persuasão por um anúncio, Coppock, Hill e Vavreck 2020, 0,7 pp → 151 mil de margem (29 vezes); contato de campanha, Kalla e Broockman 2018, 0,58 pp → 125 mil (35 vezes); desativação do Facebook, Allcott et al. 2024, equivalente a 1,16 pp → 251 mil (18 vezes); mala direta de pressão social, Gerber e Green, 2,3 pp → 248 mil (18 vezes); visita porta a porta, Gerber e Green, 7,1 pp → 767 mil (5,8 vezes) — `out/37_limiares.csv`. As fontes primárias estão nas notas de literatura (ex.: [Kalla e Broockman 2018](https://escholarship.org/content/qt103775sx/qt103775sx.pdf), [Allcott et al. 2024, doi:10.1073/pnas.2321584121](https://doi.org/10.1073/pnas.2321584121)).
- O que as assinaturas medidas valem em votos: inclinação extra de comparecimento dentro dos municípios, cerca de 48 mil; afinidade local com Janones em MG, cerca de 16 mil (limite superior) — `out/37_limiares.csv`.
- O que o modelo de transição atribui a toda a mobilização de abstencionistas, de qualquer origem: +1,2 a +2,8 milhões líquidos na margem, e +5,0 a +6,7 milhões somando os brancos/nulos do 1º turno — `out/39_margem_por_origem.csv`.

### Inferences
- Para o canal ter sido decisivo, três coisas teriam de valer juntas: (a) que boa parte dos 10,8 milhões de seguidores fossem eleitores que não votariam (o recrutamento pedia "quem vota nele", segundo `estudos_janones_2026.md`, e o canal recrutava apoiadores); (b) um efeito por pessoa dezenas de vezes maior que o de qualquer intervenção digital medida; ou (c) um multiplicador por encaminhamento (o LABHDUFBA soma 16,9 milhões de encaminhamentos de posts, contador que não mede alcance) para o qual não há estimativa publicada. Nenhuma das três é observável nestes dados.
- A conta inversa limita o canal por cima: a mobilização líquida total atribuível a abstencionistas e brancos/nulos (5 a 6,7 milhões de margem) é o teto de tudo que mobilizou, canal incluído. Dividir esse teto entre canal, campanha de rua, máquina partidária, medo do retorno dos Bolsonaro e erro de urna no 1º turno exige dados que não existem.
- A dose e o meio diferem da literatura (semanas de mensagens diárias, não um anúncio), o que pode tornar os efeitos de referência pequenos demais; isso é uma razão para incerteza, não evidência de efeito grande.

### Gaps
- Não se sabe quantos seguidores eram eleitores únicos no Brasil, quantos já eram eleitores certos de Lula, nem quantos leram as mensagens.

## 7. O que este desenho identifica e o que não identifica

### Takeaway
O desenho identifica fatos agregados: quanto o comparecimento subiu, onde, e com que composição ecológica; que 2026 foi diferente de 2014, 2018 e 2022; e que nenhuma proxy de exposição se destaca de forma robusta. Ele não identifica o efeito do canal, porque o "tratamento" chegou ao país inteiro ao mesmo tempo que outros choques com a mesma direção, a exposição individual não é observada, e as proxies medem afinidade e conectividade, não exposição. "Os dados não identificam o efeito do canal" é a conclusão demonstrada; a mobilização pró-Lula é o fato demonstrado.

### Cited Findings
- Confusores datados (fontes em `fatos_linha_do_tempo_canal.md`): campanha de Lula focada em abstencionistas desde 05 e 06/10; o "susto" do 1º turno (Flávio liderando, "fim da era do PT"); fim da escala 6x1 aprovado em 14/10 e promulgado em 16/10; PEC da tarifa zero; reajuste de 15,04% do Bolsa Família anunciado em 17/09; investigações da PF sobre Flávio e Willer Tomaz (14 a 23/10); dois debates (18 e 23/10); apoios partidários a Flávio; restrições da Meta a perfis de Lula e gasto de Flávio em anúncios 6,2 vezes maior; mais de 600 grupos de fãs ("Fandoms pelo Brasil"); atos de rua (4.421 eventos "Bora Lula" em 979 municípios segundo Pessini Sobreira, em `estudos_janones_2026.md`); inversão do medo na Quaest (45% contra 42%); prorrogação da votação até 19h em 25/10.
- Falácia ecológica: os limites determinísticos para eliminados e branco/nulo vão de 0% a 100% (`out/21_ei_bounds_2026_2022.csv`); toda a precisão das matrizes vem da suposição de taxas de transição constantes dentro do estrato, e os estimadores discordam na partilha entre abstenção e branco/nulo (seção 1).
- Erro de medida das proxies: fatia de Janones é afinidade com uma pessoa e mudou de partido entre 2022 e 2026; internet e 4G/5G são características estruturais (Censo 2022, Anatel no município de cadastro), não acesso ao canal; Trends é relativo, ruidoso e com UFs abaixo do limiar; a série de seguidores mistura fontes sem método comum e tem um salto de 4,5 milhões em três dias que o dossiê factual pede para conferir.
- Poder: H4 tem 27 unidades (efeito mínimo detectável ~0,44 pp por DP); H2 tem 66 microrregiões com a exposição concentrada em poucas, o que leva o p selvagem de 0,004 (analítico) a 0,16; H5 tem 3 semanas.

### Inferences
- O que identificaria o efeito: (1) painel individual com perguntas sobre seguir o canal e votar nos dois turnos, idealmente com comparecimento validado no cadastro do TSE; (2) os dados do próprio canal ou da Meta (quem segue, de onde, quando entrou, o que leu), cruzados com comparecimento agregado por seção; (3) um desenho de encorajamento aleatório (convidar para o canal uma amostra sorteada de eleitores e medir comparecimento validado), como em Carney (Índia) nas notas de literatura; (4) variação exógena de exposição, por exemplo as 12 horas de canal parado em 19/10 ou as suspensões de 11 e 13/10, se houvesse resultado medido por dia, o que não existe para uma eleição de um dia só.
- Nenhuma afirmação de que o canal "decidiu" a eleição tem apoio nestes dados; nenhuma afirmação de que "não teve efeito" também. O que os dados permitem dizer é que, se o canal teve efeito, ele agiu por comparecimento e não por conversão de eleitores de Flávio (cujas trocas são inobserváveis aqui, mas cujos totais mudaram pouco: Flávio ganhou 3,7 milhões), e que, para ter sido decisivo sozinho, precisaria de um efeito sem precedente na literatura.

### Gaps
- Modelo bayesiano RxC: não concluído (adendo 10).
- Não testei a hipótese de erro de digitação no 1º turno (nulos por cargo e por escolaridade da seção), que reduziria a parte "mobilizável" da virada; é o próximo teste barato com os dados já baixados (`detalhe_votacao_secao` tem nulos por cargo).

## 8. Adendo: erro de urna como explicação do fluxo branco/nulo → Lula

> Critério gravado às 22:40 (BRT) de 28/11/2026, antes de rodar `scripts/50_ballot_error.py`.
>
> **A favor de erro de urna.** (a) A taxa de nulos para presidente no 1º turno de 2026 é alta frente aos outros cargos da mesma urna e frente aos ciclos anteriores, sobretudo os de urna com cinco cargos (2014, 2022), e se parece com a de 2018 (urna de seis cargos, duas vagas de Senado). (b) Na seção, a queda de branco/nulo para presidente entre os turnos acompanha a propensão geral a erro (nulos nos outros cargos do 1º turno, baixa alfabetização, eleitorado mais velho) com força parecida em 2018 e 2026, e a fatia de Lula no 1º turno perde poder explicativo quando essa propensão entra. **Contra.** A taxa presidencial de 2026 é normal para o tamanho da urna; a queda de branco/nulo acompanha a fatia de Lula mesmo controlando a propensão a erro, e essa relação é mais forte em 2026 do que em 2018 e 2022. **Inconclusivo.** Propensão a erro e voto em Lula andam juntas nas mesmas seções a ponto de os coeficientes não se separarem; nesse caso, digo que os dados não distinguem erro de urna de viés de agregação.

### Takeaway
Erro de urna explica pouco do fluxo branco/nulo → Lula. A taxa de nulos para presidente no 1º turno de 2026 (2,93%) foi praticamente a de 2022 (2,82%, urna de cinco votos) e menos da metade da de 2018 (6,14%, urna de seis votos como a de 2026): não houve excesso de erro no 1º turno. Dentro das seções, a queda de branco/nulo entre os turnos acompanha mais a propensão geral a anular (nulos nos outros cargos) do que a fatia de Lula, como em 2014, 2018 e 2022; a fatia de Lula mantém um efeito próprio pequeno e positivo em 2026 (maior que em 2022, menor que em 2018). Na leitura mais generosa possível, em que toda a queda de 1,82 milhão de brancos/nulos fosse correção de erro e fosse para Lula, a parte "não votante mobilizado" da virada cairia de 5,0–6,7 para 3,2–4,9 milhões; contra a base de 2022, o excesso de nulos no 1º turno é só 0,14 milhão. Pelo critério gravado acima, o resultado fica entre "contra" e "inconclusivo": o nível do 1º turno é normal (contra), e a relação da queda com a propensão a erro é forte mas também existia nos outros anos e se mistura com o voto em Lula (correlação 0,25 entre as duas na seção em 2026, a maior dos quatro ciclos), o que impede separar erro de urna de viés de agregação no fluxo seção a seção.

### Cited Findings
- (a) Taxas nacionais do 1º turno, % dos votos de cada cargo (nulos / brancos): presidente 2014 5,80 / 3,84; 2018 6,14 / 2,65; 2022 2,82 / 1,59; 2026 2,93 / 1,84. Senador 12,18, 17,43, 9,49, 9,31 de nulos; governador 8,49, 12,40, 6,85, 6,01; deputado federal 5,98, 8,76, 4,36, 3,38. No 2º turno de 2026, presidente 2,12 / 1,12 (2022: 3,16 / 1,42). Urna de seis votos para presidente por último (duas vagas de Senado) em 2018 e 2026, cinco em 2014 e 2022: o arquivo mostra 1,985 voto de senador por eleitor em 2018 e 2,0 em 2026, 1,0 nos outros — `scripts/50_ballot_error.py`, `out/50_taxas_por_cargo.csv`, `out/50_ballot_error.log`, a partir de [detalhe_votacao_secao_2026.zip](https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip) e equivalentes.
- (b) Queda de branco/nulo para presidente entre os turnos (pp do eleitorado), por desvio-padrão de cada regressor, seção com efeito fixo de município, modelo com propensão a erro (nulos médios nos outros cargos), fatia de Lula no 1º turno e comparecimento do 1º turno — `out/50_queda_bn_secao.csv`:

| | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|
| Propensão a erro | 0,56 [0,53; 0,59] | 0,63 [0,59; 0,68] | 0,30 [0,26; 0,34] | 0,46 [0,44; 0,48] |
| Fatia do PT no 1º turno | 0,47 [0,41; 0,53] | 0,33 [0,27; 0,39] | 0,09 [0,06; 0,13] | 0,13 [0,11; 0,16] |
| Fatia do PT, sozinha | 0,48 | 0,48 | 0,17 | 0,23 |
| Correlação propensão × fatia do PT (não ponderada) | −0,23 | −0,02 | 0,12 | 0,25 |

  Entre municípios (efeito fixo de UF, com alfabetização, fatia de 60+ e renda): propensão a erro 0,26 [0,23; 0,29] em 2026 (2018: 0,32; 2022: 0,10); fatia do PT 0,04 [0,02; 0,07] em 2026 (2018: −0,02; 2022: −0,10); alfabetização e 60+ com coeficientes pequenos (60+: 0,03 em 2026, 0,10 em 2018) — mesmo arquivo.
- (c) Queda de branco/nulo para presidente entre turnos: 2014 3,96 milhões; 2018 −0,78; 2022 −0,25; 2026 +1,82. Nulos do 1º turno de 2026 acima da taxa de 2022 aplicada ao comparecimento de 2026: 0,14 milhão — `out/50_limite_mecanico.csv`. Na especificação principal, branco/nulo + abstenção somam +6,09 milhões na margem (seção 1); tirando o máximo mecânico (1,82 milhão, todo para Lula), sobram 4,27 milhões; na faixa de especificações, de 5,0–6,7 para 3,2–4,9 milhões.

### Inferences
- Em 2026 o voto em Lula e a propensão a anular ficaram mais correlacionados nas seções do que nos ciclos anteriores. Isso basta para gerar, por viés de agregação, parte do coeficiente branco/nulo → Lula de 62% do modelo de Goodman, sem que nenhum eleitor tenha feito esse caminho. Os dados de seção não distinguem as duas leituras.
- O que os dados mostram sem modelo é que a queda líquida de brancos e nulos (1,82 milhão) tem o mesmo tamanho que a de 2014 (3,96 milhões, outra eleição apertada) e não houve excesso de nulos no 1º turno de 2026. A queda parece mais um retorno de eleitores ao voto válido num 2º turno disputado do que correção de erro de digitação.

### Gaps
- Não há dado de escolaridade ou idade por seção; usei alfabetização e idade do município, que o efeito fixo de município absorve na especificação de seção.
- Não separei nulos de digitação (número inexistente) de nulos de protesto: o TSE não publica essa distinção.

## 9. Adendo: taxas ecológicas e pesquisas com voto do 1º turno

### Takeaway
As pesquisas e o modelo ecológico concordam na ordem (eleitores de Cury mais para Lula, de Caiado mais para Flávio, abstencionistas mais para Lula) e discordam no nível: entre os eleitores de Cury, Renan e Caiado que escolheram um candidato, as pesquisas dão 40% a 44% para Lula, o modelo 52% a 58%. Com as taxas das pesquisas, esse grupo tira de 0,9 a 1,1 milhão da margem de Lula em vez de somar 0,3 a 1,2 milhão; como o total é fixo pela apuração, a parte dos não votantes teria de ser ainda maior (cerca de 7,4 a 7,6 milhões na especificação principal). A maior discordância é nos brancos/nulos do 1º turno: a AtlasIntel os mostra pendendo para Flávio (38,7% contra 21,1%), o modelo para Lula (62% contra 1%). As pesquisas não resolvem os limites de 0% a 100%: são subamostras de 100 a 400 entrevistados, com margem de 17 a 24 pontos, de quem respondeu e disse que ia votar.

### Cited Findings
Fatia de Lula entre os que escolheram Lula ou Flávio, por grupo do 1º turno — pesquisas transcritas de `pesquisas_eleitorais_entre_turnos.md` (Key question 5, com fontes: [g1, Quaest 14/10](https://g1.globo.com/politica/eleicoes/2026/pesquisa-eleitoral/noticia/2026/10/14/quaest-43percent-dos-eleitores-que-se-abstiveram-no-primeiro-turno-declaram-voto-em-lula-no-segundo.ghtml), [O Globo, Quaest 21/10](https://oglobo.globo.com/blogs/pulso/post/2026/10/quaest-lula-avanca-entre-eleitores-de-cury-no-segundo-turno-enquanto-flavio-cresce-entre-apoiadores-de-renan-e-caiado.ghtml), [InfoMoney, AtlasIntel](https://www.infomoney.com.br/politica/atlasintel-para-onde-foram-os-votos-de-caiado-renan-zema-e-cury-no-2o-turno/)); modelo de `out/39_ei_resumo_tabela.csv` — `scripts/51_triangulation.py`, `out/51_triangulacao.csv`, `out/51_triangulacao_margem.csv`:

| Grupo do 1º turno | Quaest 10–13/10 | Quaest 17–20/10 | AtlasIntel 13–18/10 | Goodman principal (por UF) | Faixa de 4 especificações ecológicas |
|---|---|---|---|---|---|
| Cury | 53% (34 / 30 / 36 nenhum) | 59% (48 / 33 / 19) | 55% (52,1 / 42,4) | 66% (53,2 / 28,0) | 64% a 71% |
| Renan Santos | 26% (14 / 40 / 46) | 33% (25 / 51 / 24) | 49% (31,9 / 33,5 / 34,6) | 54% (40,1 / 34,5) | 44% a 73% |
| Caiado | 35% (23 / 42 / 35) | 27% (21 / 57 / 22) | 26% (24,5 / 69,8) | 38% (32,6 / 52,1) | 33% a 44% |
| Abstenção no 1º turno | 53% (junto com branco/nulo) | 53% (idem) | 58% (55,7 / 40,2) | 80% (9,6 / 2,4; 88% continuam fora) | 67% a 90% |
| Branco/nulo no 1º turno | | | 35% (21,1 / 38,7 / 40,2) | 98% (62,4 / 1,2) | 86% a 100% |

Margem de Lula vinda dos eleitores de Cury, Renan e Caiado (votos do 1º turno do TSE × taxas): Quaest 17–20/10 −1,12 milhão; Quaest 10–13/10 −1,05 milhão; AtlasIntel −0,89 milhão; Goodman principal +0,51 milhão; outras especificações ecológicas +0,27 a +1,19 milhão. Fatia de Lula entre os que escolheram, ponderada pelos votos dos três: pesquisas 40,2% a 44,0%; ecológico 51,9% a 58,0%.

### Inferences
- Para a divisão 42%/38% dos eliminados (seção 1): as pesquisas sugerem que o modelo ecológico superestima a fatia de Lula entre os eliminados em uns 10 pontos. Isso não diminui a virada dos não votantes; aumenta. A conclusão "a virada foi de quem não escolheu candidato no 1º turno" fica mais forte, e a de que os eliminados "se dividiram quase ao meio" fica incerta: pode ter sido algo como 41–44% Lula entre os que escolheram.
- Para os brancos/nulos, pesquisas e modelo não podem estar ambos certos: com as taxas da AtlasIntel para brancos/nulos e eliminados, a abstenção do 1º turno teria de render perto de 8,4 milhões de margem, 2,8 vezes o aumento líquido do comparecimento. A subamostra da AtlasIntel é pequena e os entrevistados que dizem ter votado nulo não são os nulos da urna (muitos nulos de urna são erro e não se lembram ou não declaram). O modelo ecológico, por sua vez, tem viés de agregação nessa linha (seção 8). Os limites determinísticos de 0% a 100% continuam valendo.
- Pesquisas com respondentes que se abstiveram no 1º turno medem quem atende o telefone e diz que vai votar: 22% deles consideravam votar segundo a Real Time Big Data (06–07/10), enquanto o modelo diz que 13% votaram. As duas fontes medem populações diferentes.

### Gaps
- Nenhuma pesquisa de painel (mesmos entrevistados nos dois turnos) foi encontrada; as tabelas cruzadas são as que a imprensa publicou. A linha de Caiado da Quaest 17–20/10 tem duas versões na imprensa (O Globo 21/57, InfoMoney 25/51); usei a de O Globo.

## 10. Adendo: modelo bayesiano RxC

Os dois ajustes (`janones-rxc2-2026` e `janones-rxc2-2022`, 500 seções, 2 cadeias de 1.000 iterações de aquecimento e 1.000 amostras) rodavam havia cerca de 2 horas sem terminar quando os adendos 8, 9 e 11 foram concluídos. Parei as duas unidades (`systemctl --user stop`). O modelo não foi concluído e nenhum número dele é usado nestas notas. O script fica em `scripts/22_ei_rxc_bayes.py` para quem quiser rodá-lo numa máquina maior; no Raspberry Pi 5 o tempo é de várias horas por ano com estas configurações.

## 11. Adendo: replicação do estudo anterior (`estudo-anterior/`)

### Takeaway
Os resultados centrais do estudo anterior se replicam com código e downloads independentes: a contribuição dos não votantes na especificação por estado (3,65 + 2,43 milhões lá; 3,65 + 2,44 aqui), o ponto estimado de Janones em Minas (+0,118 pp por desvio-padrão em 2026 e ~0 em 2022, cerca de 19 mil votos; aqui +0,122 e +0,008, cerca de 16 mil) e o comparecimento dos eleitores de 70 anos ou mais (+7,54 contra +4,12 pp, igual até a segunda casa). Diferem a inferência sobre Janones (t = 6,2 analítico lá; p de 0,03 a 0,16 no bootstrap selvagem aqui, porque o erro analítico ignora a concentração do voto de Janones em poucas microrregiões) e a faixa de especificações dos não votantes (6,1–6,3 lá, só modelos restritos; 5,0–6,7 aqui, incluindo OLS e municípios). Não tentei o horário da queda do canal nem a heterogeneidade do efeito sobre idosos.

### Cited Findings

| Resultado | Estudo anterior (`quant.md`, `sintese.md`) | Esta análise | Situação | Por quê |
|---|---|---|---|---|
| Não votantes na margem | 6,1 a 6,3 milhões em três versões; principal: branco/nulo +3,65 [3,35; 3,70], abstenção +2,43 [2,32; 2,59] | Principal (restrito, seções, por UF): branco/nulo +3,65, abstenção +2,44; faixa de 7 especificações 5,0 a 6,7 (`out/39_margem_por_origem.csv`) | Replicado | Mesma especificação dá o mesmo número; a faixa mais larga aqui vem de incluir OLS, municípios e o estrato nacional. Com o máximo mecânico do adendo 8, 3,2 a 4,9 |
| Eleitores de Lula perdidos e de Flávio | −0,61 e +0,54 (mais ~0,2 de troca direta) | −0,61 e +0,75 (linha de Flávio inteira) | Replicado | Mesmo total, partição diferente |
| Eliminados | +0,39 milhão; 42% Lula, 38% Flávio | +0,38 (principal); 42,2% e 38,1% | Replicado | As pesquisas (adendo 9) apontam para menos Lula |
| Janones em MG, ponto | +0,055 pp por ponto de voto de Janones (≈ +0,118 por DP) em 2026, +0,001 em 2022; efeito fixo de mesorregião | +0,122 por DP em 2026, +0,008 em 2022; diferença +0,115; efeito fixo de microrregião (`out/32_exposicao.csv`) | Replicado | |
| Janones em MG, inferência | t = 6,2; maior de 39 candidatos com mais de 80 mil votos | CR1 por microrregião p = 0,004; bootstrap selvagem p = 0,158 (micro, 66 grupos), 0,30 a 0,36 (meso, 12); maior de 101 candidatos com 20 mil votos ou mais (`out/33b_janones_wild.csv`, `out/33_janones_robustez.csv`, `out/32_placebo_deputados.csv`) | Não replicado (a significância) | Erro analítico com poucos grupos e alta alavancagem; o ranking entre placebos se replica |
| Janones em MG, votos | ~19 mil [13; 25 mil] contra voto zero em Janones | 15,7 mil [5,1; 26,2 mil] contra o município menos exposto (`out/37_limiares.csv`) | Replicado (ordem de grandeza) | Contrafactual e erro diferentes |
| Pesquisas | +1,4 pp até 11–14/10, depois estável; 59 pesquisas, 22 institutos; projeção 49,4% em 25/10 | Semana 2 − semana 1 +1,04 [0,36; 1,72]; semana 3 − semana 2 −0,15 [−0,47; 0,17]; 57 pesquisas, 21 institutos; 48,97% em 24/10 (`out/34_contrastes_fe.csv`, `out/34_polls.log`) | Replicado (padrão) | Janelas diferentes (minha semana 1 inclui 10–11/10, que já subiram) e modelos diferentes |
| Queda do canal | ~22,5 horas, de 13/10 23h26 a 14/10 ~22h; degrau −0,33 [−1,44; 0,78] | — | Não tentado | Não sai de dado do TSE; o dossiê factual diz que as fontes são inconsistentes e a duração não está estabelecida |
| Série de seguidores | ~55 mil (05/10), 4,3 mi (14/10), 6,18 mi (20/10), ~10,9 mi (26/10) | ~55 mil, 4,3 mi (15/10), 5,5 mi (20/10), 10,8 mi (25/10) (`data/canal_seguidores/seguidores.csv`) | Não replicado de forma independente | As duas séries transcrevem contagens de imprensa; diferem em 20/10 (6,18 mi às 21h49 lá; "mais de 5,5 mi" na petição aqui) |
| Comparecimento 70+ | +7,5 pp em 2026, +4,1 em 2022; ~0,58 milhão a mais | +7,54 (50,74% → 58,28%) contra +4,12 (40,98% → 45,10%); diferença +3,42 sobre 17,0 milhões de aptos; DF excluído nos dois anos (`scripts/52_turnout_age.py`, `out/52_comparecimento_idade.csv`, a partir de [perfil_comparecimento_abstencao_2026.zip](https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_comparecimento_abstencao/perfil_comparecimento_abstencao_2026.zip)) | Replicado | Mesmos arquivos, contagem independente |
| 70+ menor em municípios conectados e na base de Janones | −0,057 por DP [−0,106; −0,008] | — | Não tentado | Exige o painel município × faixa etária; passou do prazo de dez minutos |
| Google Trends | "Exército do Lula" não prevê (permutação p = 0,20); "Janones" prevê melhor 2022 | Diferença contra 2022 p = 0,115 (selvagem 0,106); o índice de 2026 também "prevê" 2022 (+0,11) (`out/35_trends.csv`) | Replicado (conclusão) | |

As outras faixas etárias também subiram mais em 2026 que em 2022, entre 0,6 e 1,7 pp a mais (18–24 anos: +0,68 contra −1,06), de modo que a alta dos idosos é a maior, mas não a única — `out/52_comparecimento_idade.csv`.

### Inferences
- Duas análises independentes chegam à mesma decomposição e ao mesmo ponto estimado para Janones; o que muda é quanto confiar na significância desse ponto. A versão conservadora (bootstrap selvagem) é a que estas notas usam.
- O comparecimento de 70 anos ou mais em 2026 partiu de uma base muito mais alta no 1º turno (50,7% contra 41,0% em 2022) e ainda assim subiu mais. É compatível com o apelo ao voto dos idosos (canal, live de 22/10, Lula em BH, aviso de prova de vida do INSS), sem distinguir entre eles.

### Gaps
- Não refiz a heterogeneidade por conectividade e base de Janones do efeito sobre idosos, nem o piso de 383 mil eleitores de Flávio que não votaram nele no 2º turno.
