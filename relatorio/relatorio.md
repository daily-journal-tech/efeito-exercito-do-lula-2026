# Nenhum dado isola o efeito do canal

Não existe evidência empírica verificável de que André Janones ou o canal de WhatsApp "Exército do Lula" tenham causado um efeito essencial para a vitória de Lula no segundo turno de 2026. Também não existe evidência de que não tenham contribuído: com os dados públicos, o efeito do canal não é identificável, e essa é a conclusão demonstrada. O que os dados oficiais demonstram é outra coisa. A margem entre Lula e Flávio Bolsonaro mudou 6,65 milhões de votos em três semanas, e de 5,0 a 6,7 milhões dessa mudança vieram, nos modelos de transição, de eleitores que se abstiveram ou votaram branco ou nulo no 1º turno. O comparecimento subiu 1,87 ponto percentual entre os turnos e subiu mais nas seções mais lulistas de cada município, o contrário do que aconteceu em 2014, 2018 e 2022. A busca não encontrou nenhum estudo, acadêmico ou não, que estime o efeito causal do canal sobre votos; os cinco materiais de pesquisa sobre 2026 são descritivos e dizem isso. Três resultados pesam contra a tese de que o canal sozinho decidiu: para isso, 41% dos seus 10,8 milhões de seguidores teriam de levar cada um um eleitor novo às urnas, de 18 a 171 vezes os efeitos de mensagens, anúncios, redes sociais e mala direta já medidos com desenho causal; as pesquisas ficaram paradas na terceira semana, quando o canal dobrou de tamanho; e nenhuma medida de exposição ao canal ou a Janones prevê o ganho de Lula de modo que resista à inferência robusta e à correção por múltiplos testes. Uma contribuição de algumas centenas de milhares de votos, ou um efeito de amplificação sobre o resto da campanha, continua possível. Só os dados da Meta sobre quem seguia o canal, de onde e desde quando, ou uma pesquisa em painel com voto nos dois turnos, resolveriam a questão.

**Como ler.** Os números da análise estatística saem de scripts guardados em `scripts/` e de arquivos de saída em `out/`; no texto, cito os dois pelo caminho relativo, como `scripts/37_thresholds.py` e `out/37_limiares.csv`. Tudo o mais traz o link da fonte. "pp" quer dizer ponto percentual. "IC 95%" é o intervalo de confiança de 95%, a faixa de valores compatíveis com os dados sob o modelo usado; aparece entre colchetes, como [0,30; 0,37]. Os totais oficiais foram conferidos direto nos arquivos de totalização do TSE em 28/11/2026. As citações e os números de fontes externas foram comparados com as páginas citadas em 28 e 29/11/2026, e o texto foi corrigido onde a fonte dizia outra coisa; a tabela dessa conferência está nos arquivos `verificacao_citacoes_parte1.md` e `verificacao_citacoes_parte2.md`. Um estudo independente sobre a mesma pergunta, feito antes pelo Daily Journal com código próprio e publicado no Vozes em 28/11/2026 ([coluna](https://dailyjournal.news/vozes/exercito-do-lula-nao-virou-a-eleicao)), não está neste repositório; uso-o só como replicação e sempre o identifico como "o estudo anterior".

Uma correção de premissa. O intervalo entre os turnos foi de três semanas, de 04/10 a 25/10/2026, e não de duas. E um esclarecimento de cronologia: a saída de Flávio Bolsonaro para a Argentina aconteceu em 27/10, dois dias depois do 2º turno, então não entra entre as explicações possíveis da virada ([Daily Journal, citado daqui em diante como DJ, 28/10](https://dailyjournal.news/news/2026-10-28/flavio-bolsonaro-entra-na-argentina-e-segue-em-voo-privado-ao-equador)).

## Nível 1. A virada veio de 5 a 6,7 milhões de eleitores que não tinham escolhido candidato

### O resultado oficial e a conta que fecha

No 1º turno, em 04/10/2026, Flávio Bolsonaro, do Partido Liberal (PL), teve 56.104.503 votos, 47,03% dos válidos, e Lula, do Partido dos Trabalhadores (PT), 53.879.538, 45,16%. Compareceram 125.275.835 eleitores, 78,92% do eleitorado; houve 2.300.798 votos brancos e 3.674.249 nulos ([TSE, totalização do 1º turno](https://resultados.tse.jus.br/oficial/ele2026/6257/dados/br/br-c0001-e006257-u.json)).

No 2º turno, em 25/10, Lula teve 64.256.232 votos, 51,79% dos válidos, e Flávio 59.826.041, 48,21%. O comparecimento subiu para 128.236.074, 80,78%, com 1.430.496 brancos e 2.723.305 nulos. A **margem foi de 4.430.191 votos** ([TSE, totalização do 2º turno](https://resultados.tse.jus.br/oficial/ele2026/6258/dados/br/br-c0001-e006258-u.json)). A margem passou de 2,22 milhões a favor de Flávio para 4,43 milhões a favor de Lula, uma mudança de 6,65 milhões.

Os totais por seção eleitoral, somados pelo analista, batem voto a voto com a totalização do Tribunal Superior Eleitoral (TSE) nos dois turnos (`scripts/10_section_parquet.py`, `out/10_section_parquet.log`). As 499.248 seções de 2026 aparecem nos dois turnos; 41 não foram instaladas, e seus 423 eleitores entram como abstenção (`scripts/11_build_panel.py`, `out/11_build_panel.log`).

Entre os turnos vale uma identidade contábil exata. O ganho somado dos dois finalistas é igual aos votos dos candidatos eliminados, mais a queda de brancos e nulos, mais a queda da abstenção. Ela mede quanto havia em jogo; a direção dos fluxos exige um modelo, descrito a seguir.

| Painel de seções | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|
| Ganho do PT (votos) | 11.233.450 | 15.698.855 | 3.086.495 | 10.376.694 |
| Ganho do adversário | 16.143.944 | 8.520.837 | 7.134.009 | 3.721.538 |
| Votos dos eliminados no 1º turno | 25.858.923 | 26.431.688 | 9.897.870 | 9.321.993 |
| Queda de branco e nulo | 3.957.475 | −780.793 | −247.790 | 1.816.000 |
| Queda da abstenção | −2.439.004 | −1.431.203 | 570.424 | 2.960.239 |
| Variação do comparecimento (pp) | −1,71 | −0,97 | +0,37 | +1,87 |
| Fatia do PT no ganho dos finalistas | 41,0% | 64,8% | 30,2% | 73,6% |

Fonte: `scripts/20_decomposition.py`, `out/20_decomposicao_nacional.csv`.

Na totalização oficial de 2026, os eliminados somam 9.316.747 votos e a queda de brancos e nulos é 1.821.246; no painel, 9.321.993 e 1.816.000, porque os 5.246 votos dados ao número 28 (Leonardo Alves de Araújo) aparecem como nominais no arquivo de seções e como nulos na totalização. A soma dos três termos é a mesma nos dois casos.

Lula ficou com 73,6% do ganho dos dois finalistas, a maior fatia de um candidato do PT desde 2014. Por região, essa fatia foi de 97,1% no Norte, 88,1% no Nordeste, 71,2% no Sudeste, 62,1% no Centro-Oeste e 60,6% no Sul. O comparecimento caiu 1,82 pp no Norte e subiu entre 1,66 e 2,43 pp nas outras regiões; caiu de 5,7 a 8,1 pp no Amapá, em Roraima e no Acre, e subiu 3,26 pp na Bahia e 2,98 pp em Pernambuco (`out/20_decomposition.log`, `out/20_decomposicao_uf.csv`).

### Quem passou para quem, segundo a inferência ecológica

A inferência ecológica estima como grupos de eleitores se moveram a partir dos totais de cada seção, sem ver nenhum voto individual. O modelo usado é a regressão de Goodman: a fatia do eleitorado da seção em cada opção do 2º turno é escrita como combinação das fatias do 1º turno, com taxas de transição iguais para todas as seções de um mesmo estrato. A especificação principal restringe as taxas a ficar entre 0% e 100%, com cada linha somando 100%, usa seções como unidade, pondera pelo eleitorado e estima uma matriz por unidade da federação (UF). Os intervalos vêm de 300 reamostragens de municípios, um bootstrap, que mede só a variação amostral (`scripts/21_ei.py`, `out/21_ei_resumo_2026_2022.csv`).

![Matrizes de transição do 1º para o 2º turno, 2026 e 2022](figuras/fig2_transicao_2026_2022.png)

*Figura 2. Em 2026, a linha "Branco/nulo" manda 62% para Lula e a linha "Abstenção" manda 10% para Lula e 2% para Flávio; em 2022 as mesmas linhas pendiam para Bolsonaro. Fonte: `scripts/40_figures.py`, `out/fig2_transicao_2026_2022.png`.*

Em votos, o modelo principal atribui a Lula 3,23 milhões [3,10; 3,41] de eleitores que se abstiveram no 1º turno, contra 0,79 milhão [0,67; 0,85] a Flávio, e 3,72 milhões [3,55; 3,80] de eleitores que votaram branco ou nulo (`out/21_ei_resumo_2026_2022.csv`). Os eleitores dos eliminados se dividiram em 42,2% [40,3; 43,6] para Lula e 38,1% [37,2; 38,7] para Flávio; os de Augusto Cury pesaram para Lula (53% contra 28%), os de Ronaldo Caiado para Flávio (52% contra 33%), os de Renan Santos se dividiram.

A contribuição de cada grupo para a mudança da margem, em milhões de votos, varia pouco no total e muito na partilha. A tabela mostra a especificação principal e a faixa entre sete especificações: com e sem restrição, seções ou municípios, estrato nacional, por UF ou por região intermediária do Instituto Brasileiro de Geografia e Estatística (IBGE), com e sem peso.

| Origem no 1º turno | Principal | Faixa em 7 especificações |
|---|---|---|
| Brancos e nulos | +3,65 | +3,39 a +5,03 |
| Abstenção | +2,44 | +1,24 a +2,82 |
| Brancos, nulos e abstenção somados | +6,09 | +5,03 a +6,70 |
| Cury, Renan, Caiado e outros | +0,38 | −0,1 a +1,2 |
| Eleitores de Lula | −0,61 | −1,43 a +2,80 |
| Eleitores de Flávio | +0,75 | −1,77 a +1,67 |
| Total | +6,61 | +6,49 a +6,66 |

Fonte: `scripts/39_ei_summary.py`, `out/39_margem_por_origem.csv`.

A soma de brancos, nulos e abstenção é estável em todas as especificações. A partilha entre esses dois grupos não é: as duas fatias são altas nos mesmos lugares, e o modelo tem dificuldade de separar linhas correlacionadas. A leitura segura é "eleitores que não escolheram candidato no 1º turno".

Outras análises chegam ao mesmo desenho. Daniel Pessini Sobreira, analista independente cuja afiliação não foi confirmada, estima +3,83 milhões vindos de brancos e nulos e +2,43 milhões de ausentes, e "entre 6,0 mi e 6,5 mi, conforme o método" vindos desses grupos, em relatório sem revisão por pares ([Pessini Sobreira, "O que deu a vitória a Lula", Zenodo](https://doi.org/10.5281/zenodo.23839880)). Um preprint de Evangelista de Carvalho Filho, lido só no resumo, atribui a maior parte da mudança a abstencionistas e a brancos e nulos em partes aproximadamente iguais ("in roughly equal parts"), diz que as conclusões valem em direção, não em tamanho exato ("in direction, not in exact size"), e declara ter usado Claude para escrever código e texto ([SSRN, doi 10.2139/ssrn.7688798](https://doi.org/10.2139/ssrn.7688798)). O estudo anterior obteve +3,65 e +2,43 milhões na mesma especificação por estado.

### Os limites do que a inferência ecológica diz

Os limites determinísticos de Duncan e Davis, que usam só a aritmética de cada seção, vão de 0% a 100% para as linhas de Cury, Renan, Caiado, outros e branco ou nulo. Para a abstenção do 1º turno indo a Lula, de 0% a 97,1% (`out/21_ei_bounds_2026_2022.csv`). Os dados sozinhos, portanto, não dizem para onde foram esses eleitores; toda a precisão das matrizes vem da suposição de taxas constantes dentro de cada estrato.

Duas checagens independentes mexem no tamanho, sem mudar a direção. A primeira é o erro de digitação na urna. Em 2026 o eleitor votou em seis cargos no 1º turno, com o de presidente por último, e eleitores menos escolarizados, que tendem a votar no PT, poderiam ter anulado sem querer e corrigido no 2º turno. O teste, com critério gravado antes de rodar, mostra que a taxa de nulos para presidente no 1º turno de 2026 foi de 2,93%, praticamente a de 2022 (2,82%, urna de cinco votos) e menos da metade da de 2018 (6,14%, urna de seis votos como a de 2026). O excesso de nulos sobre a taxa de 2022 é de só 0,14 milhão (`scripts/50_ballot_error.py`, `out/50_taxas_por_cargo.csv`, `out/50_limite_mecanico.csv`). Na leitura mais generosa possível, em que toda a queda de 1,82 milhão de brancos e nulos fosse correção de erro em favor de Lula, a parte dos não votantes cairia de 5,0 a 6,7 para 3,2 a 4,9 milhões.

A segunda checagem são as pesquisas que perguntaram o voto do 1º turno. Elas concordam com o modelo na ordem e discordam no nível. Entre os eleitores de Cury, Renan e Caiado que escolheram um finalista, Quaest e AtlasIntel dão de 40,2% a 44,0% para Lula; o modelo ecológico, de 51,9% a 58,0% (`scripts/51_triangulation.py`, `out/51_triangulacao.csv`, a partir de [g1, Quaest 14/10](https://g1.globo.com/politica/eleicoes/2026/pesquisa-eleitoral/noticia/2026/10/14/quaest-43percent-dos-eleitores-que-se-abstiveram-no-primeiro-turno-declaram-voto-em-lula-no-segundo.ghtml), [O Globo, Quaest 21/10](https://oglobo.globo.com/blogs/pulso/post/2026/10/quaest-lula-avanca-entre-eleitores-de-cury-no-segundo-turno-enquanto-flavio-cresce-entre-apoiadores-de-renan-e-caiado.ghtml) e [InfoMoney, AtlasIntel](https://www.infomoney.com.br/politica/atlasintel-para-onde-foram-os-votos-de-caiado-renan-zema-e-cury-no-2o-turno/)). Com as taxas das pesquisas, esses eleitores tiram de 0,89 a 1,12 milhão da margem de Lula em vez de somar; como o total é fixo pela apuração, a parte dos não votantes teria de subir para algo como 7,4 a 7,6 milhões (`out/51_triangulacao_margem.csv`).

A discordância maior está nos brancos e nulos. A AtlasIntel os mostra pendendo para Flávio, 38,7% contra 21,1% para Lula; o modelo, 62% contra 1%. As duas fontes não podem estar certas ao mesmo tempo. As subamostras das pesquisas têm de 100 a 400 entrevistados, com margem de 17 a 24 pontos, e quem diz ter anulado não é necessariamente quem anulou na urna; o modelo, por sua vez, tem viés de agregação justamente nessa linha, porque em 2026 a propensão a anular e o voto em Lula ficaram mais correlacionados nas seções (0,25, a maior dos quatro ciclos; `out/50_queda_bn_secao.csv`). O que sobrevive às duas checagens é a conclusão central: a virada passou por quem não tinha escolhido candidato no 1º turno.

Nenhuma especificação identifica trocas diretas entre os finalistas. Um eleitor de Flávio no 1º turno que votou em Lula no 2º, compensado por um eleitor de Lula que fez o caminho inverso, é invisível nesses dados; os limites dessa célula vão de 0% a 77,8% (`out/21_ei_2026_2022.log`). Por isso, "a conversão foi pequena" é afirmação sobre totais líquidos.

## Nível 1, continuação. Nenhum ciclo desde 2014 teve esse padrão de comparecimento

O comparecimento subiu 1,87 pp entre os turnos de 2026. Nos três ciclos anteriores, a variação ficou entre −1,71 e +0,37 pp. A abstenção caiu de 21,08% para 19,22% pela totalização do TSE, a menor num 2º turno desde 2006 segundo o [G1](https://g1.globo.com/politica/eleicoes/2026/noticia/2026/10/25/abstencao-2-turno-2026-menor-eleicao-presidencial-desde-2006.ghtml), que registra 19,21%. O que distingue 2026 é a mobilização líquida de quem não tinha votado em candidato; a divisão dos eleitores dos eliminados fica dentro da faixa histórica.

| Goodman restrito, por UF | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|
| Abstenção do 1º turno → PT (%) | 0,3 | 1,3 | 2,3 | 9,6 |
| Abstenção do 1º turno → adversário (%) | 3,7 | 1,2 | 4,1 | 2,4 |
| Branco e nulo do 1º turno → PT (%) | 43,5 | 28,3 | 16,2 | 62,4 |
| Eliminados → PT (%) | 32,4 | 53,0 | 36,4 | 42,2 |
| Eliminados → adversário (%) | 54,3 | 27,3 | 43,3 | 38,1 |
| Mudança da margem do PT (milhões) | −4,77 | +7,19 | −3,97 | +6,61 |

Fontes: `out/21_ei_resumo_2026_2022.csv`, `out/21_ei_resumo_2018_2014.csv`, `out/39_margem_por_origem.csv`.

Em 2018 o ganho de Fernando Haddad veio dos eleitores de Ciro Gomes. Em 2026 veio de brancos, nulos e abstenção.

### A assinatura de mobilização dentro dos municípios

A hipótese H1, registrada antes de rodar os testes, previa que, se houve mobilização pró-Lula, o comparecimento subiria mais nas seções onde Lula foi forte no 1º turno. O teste compara seções do mesmo município, com efeito fixo de município, e controla a composição do 1º turno e o comparecimento inicial, para não confundir com regressão à média (`scripts/31_turnout_slope.py`, `out/31_inclinacao_comparecimento.csv`).

| Variação do comparecimento, pp por 10 pp de PT no 1º turno | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|
| Sem controles | −0,14 | +0,13 | −0,09 | +0,34 |
| Com controles (principal) | −0,23 | −0,03 | −0,18 | +0,16 |

A diferença 2026 menos 2022, com controles, é +0,34 pp por 10 pp [0,30; 0,37]; contra 2018, +0,19 [0,15; 0,23]; contra 2014, +0,39 [0,31; 0,48]. Com erro agrupado por UF, 2026 menos 2022 fica em +0,34 [0,27; 0,40] (`out/31_turnout_slope.log`). Para cada 100 eleitores a mais numa seção, Lula ganhou 64,5 votos e Flávio 37,3 em 2026; em 2022, 54,8 e 43,3 (`out/31_marginal_composition.csv`).

![Variação do comparecimento entre turnos por fatia do PT na seção, 2014 a 2026](figuras/fig3_comparecimento_por_ciclo.png)

*Figura 3. Só a curva de 2026 sobe da esquerda para a direita: o comparecimento cresceu mais nas seções mais petistas de cada município. Fonte: `out/fig3_comparecimento_por_ciclo.png`.*

Pessini Sobreira encontrou o mesmo padrão com outra especificação: comparecimento +1,92 pp contra +0,35 em 2022, e 53 votos de Lula e 35 de Flávio por 100 eleitores a mais ([Zenodo, "O susto que mobilizou"](https://zenodo.org/records/23840018)).

O tamanho em votos dessa inclinação é pequeno. Se a inclinação de 2026 fosse igual à de 2022, a margem de Lula seria menor em 47,6 mil votos [42,6; 52,6 mil] (`scripts/37_thresholds.py`, `out/37_limiares.csv`). A mobilização que pesou aparece no nível, porque o comparecimento subiu em quase todo o país, e entre municípios e estados, o que o efeito fixo de município absorve. O teste confirma o tipo de mobilização. Ele não diz quem a causou, porque qualquer mobilização pró-Lula deixaria a mesma marca.

### Idosos, governadores e o tamanho da virada

O comparecimento dos eleitores com 70 anos ou mais, para quem o voto é facultativo, subiu 7,54 pp entre os turnos de 2026 (de 50,74% para 58,28%), contra 4,12 pp em 2022 (`scripts/52_turnout_age.py`, `out/52_comparecimento_idade.csv`). As outras faixas também subiram mais que em 2022, de 0,6 a 1,7 pp a mais, então a alta dos idosos é a maior e não a única. Ela é compatível com o apelo aos eleitores com mais de 70 anos na live de Lula no canal, em 22/10, em que a atriz Marieta Severo lembrou que votar serve como prova de vida para o Instituto Nacional do Seguro Social (INSS) ([Agência Brasil](https://agenciabrasil.ebc.com.br/politica/noticia/2026-10/lula-participa-de-live-do-exercito-e-estimula-ida-de-idosos-urnas)), e com qualquer outra mobilização desse grupo. Os dados não distinguem entre elas.

A alta do comparecimento aconteceu com menos disputas estaduais simultâneas do que em qualquer ciclo da série: 6 UFs com 2º turno de governador em 2026, contra 14 em 2014, 14 em 2018 e 12 em 2022 (`scripts/12_governor_runoffs.py`, `out/12_governador_2turno.csv`). São Paulo, Bahia, Pernambuco e Rio Grande do Sul, sem 2º turno estadual em 2026 e com ele em 2022, tiveram altas de 2,2 a 3,3 pp.

Foi a primeira vez desde 1989 que o líder do 1º turno perdeu o 2º, numa disputa em que a vantagem inicial, 1,87 pp, foi a menor de todas as eleições com 2º turno desde 2002 (`scripts/36_runoff_history.py`, `out/36_historico_segundo_turno.csv`). Na América Latina desde 1978, segundo levantamento do instituto International IDEA, o resultado do 1º turno se inverteu em 12 de 21 segundos turnos com diferença inicial abaixo de 6,7 pp ([International IDEA](https://www.idea.int/news/argentina-camino-al-balotaje-tendencias-y-paralelismos-en-america-latina)); é fonte de centro de estudos, e outras contagens divergem. Uma virada desse tamanho, portanto, não exige uma causa excepcional.

## Nível 2. Nada nos dados nem na literatura identifica o canal ou Janones como causa

### Por que o desenho não consegue identificar o efeito

Identificar um efeito causal exige comparar quem recebeu o tratamento com quem não recebeu, ou o mesmo lugar antes e depois, com o resto igual. O canal falhou nas três condições. Ele chegou ao país inteiro ao mesmo tempo que outros choques na mesma direção. A exposição individual não é observada: o WhatsApp não expõe quem segue um canal, e, nas reportagens e tabelas consultadas sobre as pesquisas nacionais de 15/09 a 24/10 (126 linhas de mais de 20 institutos em `pesquisas_2026.csv`, a partir da tabela-índice da [BBC News Brasil/PollingData](https://www.bbc.com/portuguese/articles/cwp848ezj61po)), não apareceu pergunta sobre seguir o canal ou conhecer Janones; os questionários completos registrados no TSE não foram lidos. E não existe dado geográfico dos seguidores, de modo que todas as medidas de exposição testadas medem afinidade ou conectividade.

O próprio "tratamento" só é conhecido por contagens de seguidores publicadas pela imprensa, sem método comum. O canal tinha cerca de 55 mil seguidores na manhã de 05/10, 1 milhão às 15h55 de 06/10, 1,5 milhão à 0h32 de 07/10, cerca de 3,3 milhões em 11/10, 4,3 milhões em 14/10, 5 milhões em 17/10, 6,18 milhões às 21h49 de 20/10, cerca de 10 milhões em 23/10 e 10,8 milhões na noite de 24/10 ([Pessini Sobreira, Zenodo](https://zenodo.org/records/23840018); [WhaTools](https://wha.tools/pt/blog/exercito-do-lula-whatsapp-channel); [DTIBR](https://www.dtibr.com/publicacoes/2026-valentini-mobilizacao-humana-bots-e-disputa-de-poder.pdf); [Época Negócios](https://epocanegocios.globo.com/tecnologia/noticia/2026/10/sob-a-missao-dos-generais-como-canais-do-whatsapp-mobilizaram-os-eleitores-de-flavio-e-lula-no-segundo-turno.ghtml)). Parte do crescimento coincide com a disputa judicial que suspendeu o canal em 11/10 e de novo em 13/10 e virou notícia nacional. A WhaTools registra cerca de 1 milhão de seguidores ganhos entre a primeira suspensão e a volta ao ar, e Janones disse que a ação de Flávio ajudou o canal a chegar a 4,3 milhões. Que parte do crescimento seja resposta à própria cobertura é inferência deste relatório ([DJ, 11/10](https://dailyjournal.news/news/2026-10-11/kassio-nunes-marques-ordena-suspensao-de-canal-de-janones-no-whatsapp); [DJ, 14/10](https://dailyjournal.news/news/2026-10-14/tse-suspende-canal-exercito-do-lula-por-48-horas)).

### O que os estudos sobre 2026 medem

Há cinco materiais de pesquisa sobre o canal e a virada, todos descritivos, mais relatórios de consultorias. Nenhum estima o efeito causal do canal sobre votos.

O laboratório LABHDUFBA, da Universidade Federal da Bahia, publicou dados abertos e relatórios sobre 1.278 posts do canal entre 5 e 25/10, com codificação assistida por modelo de linguagem e validada por dupla codificação humana de 105 unidades, com kappa de Cohen, uma medida de concordância entre codificadores que desconta o acaso, de 0,577 na função principal. Instruções de coordenação foram 20,2% das unidades; entre as ações pedidas, "compartilhar" aparece 84 vezes e "votar" 5. Os autores escrevem que o corpus "não permite inferir alcance efetivo, conversão eleitoral, automatização ou identidades dos participantes" ([Zenodo](https://zenodo.org/records/23883858); [GitHub](https://github.com/LABHDUFBA/exercito-do-lula)).

Pessini Sobreira mediu o comparecimento por seção e o efeito de 4.421 atos de rua pró-Lula em 979 municípios. As cidades com atos tiveram +0,27 pp de comparecimento acima de 2022 [0,09; 0,49] contra cidades parecidas, e nenhum efeito detectável na virada (−0,07 pp [−0,39; +0,25]). O canal não entra como tratamento. Em outro relatório da série, o autor escreve: "Não há medida do tamanho das redes espontâneas nem estudo causal do efeito no voto" ([Zenodo, "O susto que mobilizou"](https://zenodo.org/records/23840018); [Zenodo, "O que as pesquisas e os mercados não viram"](https://doi.org/10.5281/zenodo.23839958)). Num terceiro, sobre redes, o alcance por reel de Lula no Instagram já era 3,8 vezes o de Flávio no dia seguinte ao 1º turno, antes da mudança de estratégia de 07/10, e ele anota que "alcance não é voto" ([Zenodo, "A virada digital"](https://doi.org/10.5281/zenodo.23840080)).

Djiovanni Marioto, do CEVIPOF, centro de pesquisa política da Sciences Po, analisou 6.017 posts das contas oficiais dos dois candidatos. "Exército do Lula" aparece nas contas de Lula pela primeira vez em 16/10, em cerca de 2% das publicações dos nove dias finais. O texto diz que os dados "não medem voto nem alcançam o canal de WhatsApp" e que as mudanças são "sinais de um novo modelo de campanha, e não como prova de influência" ([CEVIPOF](https://www.sciencespo.fr/cevipof/en/news/an-army-on-whats-app-janonismo-and-lula-s-runoff-comeback/); [The Conversation](https://theconversation.com/a-revolucao-da-linguagem-no-segundo-turno-das-eleicoes-de-2026-295835)).

A Informação Técnica 001/2026 da assessoria de desinformação do TSE leu as mensagens públicas de 2 a 11/10 e não achou as afirmações apontadas como falsas no processo; registra "estrutura de orientações centralizadas e sincronizadas" e nada diz sobre efeito eleitoral ([PDF no Poder360](https://static.poder360.com.br/uploads/2026/10/area-tecnica-relatorio-janones-exercito-lula.pdf)).

Felipe Nunes, da Quaest, escreveu em 30/10 que a mobilização "foi impulsionada especialmente pelo engajamento digital da campanha contra Bolsonaro" e, no mesmo texto, que "ainda não sabemos quem exatamente puxou a queda da abstenção". Anunciou um estudo pós-eleitoral que não estava publicado em 28/11 ([Quaest](https://quaest.com.br/dois-turnos-dois-plebiscitos-artigo-felipe-nunes/)).

Os relatórios de consultoria vão na mesma linha. A Dados Inteligência Estratégica estima que 97,8% dos eleitores de Flávio no 1º turno votaram nele de novo e cita Sabrina Freire, do Poder360: "a virada eleitoral não pode ser atribuída exclusivamente ao Exército do Lula" ([PDF](https://dadosinteligencia.com.br/analise-2-turno/Dados-analise-2-turno-2026.pdf)). A Henrichs Consultoria resume o papel das redes como "atenção e engajamento, não voto" ([PDF](https://henrichsconsultoria.com.br/documentos/raio-x-2-turno-2026.pdf)). A DSC LAB, citada por O Globo, contou 86,7 milhões de reações no Exército contra 3,4 milhões na "Tropa do Flávio", com encaminhamentos por inscrito iguais nos dois canais, 0,32 contra 0,35 por dia ([O Globo, Lauro Jardim](https://oglobo.globo.com/blogs/lauro-jardim/post/2026/11/exercito-do-lula-recebeu-25-vezes-mais-reacoes-que-a-tropa-do-flavio.ghtml)); o relatório de 123 páginas não foi localizado.

A IPSE Global, consultoria que publicou um manual de mobilização digital baseado no "método Janones", responde à pergunta assim: "O canal fez a virada sozinho? Não." Em seguida afirma que "o canal pôs essa gente em movimento", sem grupo de comparação nem medida de exposição que sustente a frase ([IPSE, Manual da Mobilização Digital](https://ipse.global/pdf/ipse-manual-mobilizacao-digital-metodo-janones-2026-pt.pdf)).

Um preprint de Nader Abdel Jabbar, com contrafactual pré-registrado, trata do efeito da mobilização entre turnos sobre a composição do Congresso; não estima efeito do canal ([SciELO Preprints, doi 10.1590/SciELOPreprints.18739](https://doi.org/10.1590/SciELOPreprints.18739)).

### O que a literatura sobre Janones em 2022 mede

A literatura sobre o "janonismo cultural" de 2022 é qualitativa ou de análise de conteúdo. O artigo revisado por pares de Almeida, Ferreira, Dias e Brito Filho descreve o Telegram como "centro de comando" da estratégia e não estima efeito sobre votos ([Conexão Política, OJS](https://periodicos.ufpi.br/index.php/conexaopolitica/article/view/6787)). O trabalho de conclusão de curso de Bruna Irala, na USP, analisou 481 tweets e diz que "ainda não é possível afirmar se Janones teve algum efeito nos votos que Lula recebeu" ([PDF, USP](https://bdta.abcd.usp.br/directbitstream/d9710c9e-db91-4628-a7ca-8b5779e2dbc8/tc5299-Bruna-Irala-Janonismo.pdf)). O relatório do InternetLab, UFBA e UFSC sobre o Telegram em 2022 encontrou que as ações de Janones "chegaram a desorganizar" o ecossistema bolsonarista "durante curtos períodos", um efeito sobre o campo adversário, sem medida alguma sobre eleitores ([InternetLab](https://internetlab.org.br/wp-content/uploads/2023/02/telegram-03-relatorio-02.pdf)).

**A resposta direta à pergunta sobre a literatura: a busca não encontrou nenhum estudo, revisado por pares ou não, que estime o efeito causal do canal "Exército do Lula" ou de André Janones sobre votos, nem em 2022 nem em 2026.** Também não encontrou estudo de efeito eleitoral de canais de WhatsApp em outro país; o que apareceu sobre canais é descritivo, como a análise do canal do governo espanhol ([López-Carrión, OBS*](https://doi.org/10.15847/obs20262874)).

## Nível 3. Três resultados pesam contra a tese de que o canal sozinho decidiu

### O tamanho exigido está muito acima do que a literatura já mediu

Para o canal ter sido essencial no sentido contrafactual, isto é, para Lula perder sem ele, o efeito líquido do canal sobre a margem teria de passar de 4.430.191 votos. Isso equivale a levar às urnas 4.430.192 eleitores de Lula que não iriam votar, ou a converter 2.215.096 eleitores de Flávio. Com 10,8 milhões de seguidores em 25/10, são 41,0% ou 20,5% dos seguidores, cada um responsável por um voto a mais, supondo que todos fossem eleitores e que nenhum já fosse votar em Lula de qualquer jeito (`scripts/37_thresholds.py`, `out/37_limiares.csv`).

A tabela aplica aos 10,8 milhões de seguidores os maiores efeitos de mobilização e persuasão medidos com desenho causal, a maioria em experimentos de campo nos Estados Unidos. Os números da literatura vêm de `literatura_causal_efeitos_digitais.md`, com a marca de verificação de cada um.

| Estudo e intervenção | Efeito por pessoa tratada (pp) | Votos na margem | Vezes maior para decidir |
|---|---|---|---|
| Jones et al. 2017, mensagem no Facebook, presidencial de 2012 | 0,24 | 26 mil | 171 |
| Bond et al. 2012, mensagem no Facebook, legislativa de 2010 (a conta usa 0,39; o texto de Jones et al. cita 0,40) | 0,39 | 42 mil | 105 |
| Aggarwal et al. 2023, anúncios digitais, eleitores inclinados a Biden | 0,4 | 43 mil | 103 |
| Kalla e Broockman 2018, contato de campanha, persuasão | 0,58 | 125 mil | 35 |
| Coppock, Hill e Vavreck 2020, um anúncio, persuasão | 0,7 | 151 mil | 29 |
| Allcott et al. 2024, desativação do Facebook, equivalente em voto (número não conferido) | 1,16 | 251 mil | 18 |
| Gerber e Green, mala direta de pressão social | 2,3 | 248 mil | 18 |
| Gerber e Green, visita porta a porta | 7,1 | 767 mil | 5,8 |

Fontes: `out/37_limiares.csv`; [Jones et al. 2017](https://doi.org/10.1371/journal.pone.0173851); [Aggarwal et al. 2023](https://doi.org/10.1038/s41562-022-01487-4); [Kalla e Broockman 2018](https://escholarship.org/content/qt103775sx/qt103775sx.pdf); [Coppock, Hill e Vavreck 2020](https://doi.org/10.1126/sciadv.abc4046); [Allcott et al. 2024](https://doi.org/10.1073/pnas.2321584121); [Gerber e Green](https://www.povertyactionlab.org/sites/default/files/research-paper/Gerber%20Green%20Handbook.pdf).

O efeito de 1,16 pp de Allcott et al. vem do material suplementar, numa amostra de voluntários pagos, e não é significativo pelo critério que os próprios autores registraram antes; é um teto generoso. Na conferência das citações, o material suplementar não abriu e o 1,16 não está no texto principal; o limite inferior de 18 vezes não depende dele, porque a mala direta de pressão social dá o mesmo número. Kalla e Broockman descrevem o próprio resultado como ausência de efeito substantivo; o 0,58 pp é a estimativa pontual. O teto alto da literatura de lembretes, os SMS de Dale e Strauss, deu +3,0 pp de comparecimento numa amostra de 8.053 pessoas ([AJPS](https://doi.org/10.1111/j.1540-5907.2009.00401.x)), ainda muito abaixo dos 41 pp exigidos. E os efeitos de mobilização caem de 33% a 62% quando se passa de eleições pouco disputadas para muito disputadas ([Mann e Haenschen 2024](https://doi.org/10.1016/j.electstud.2023.102729)). O único experimento aleatorizado com grupos partidários de WhatsApp, na Índia, mediu +0,20 desvio-padrão nas avaliações do partido entre eleitores moderados, sem medir voto, e o braço só com mensagens do partido, o formato mais parecido com um canal, teve efeitos menores ([Carney, Harvard](https://scholar.harvard.edu/files/carney/files/carney_jmp.pdf)).

Para fechar a conta, o canal precisaria de um efeito por seguidor de 18 a 171 vezes os efeitos de mensagens, anúncios, redes sociais e mala direta da tabela, e quase 6 vezes o de uma visita porta a porta. As alternativas são uma audiência formada sobretudo por eleitores que não votariam, ou um multiplicador por encaminhamento sem estimativa publicada. Convites individuais que circularam em 22 e 23/10, registrados pelo LABHDUFBA, pediam: "E se puder envia pra quem você conhece e que sabe que vota nele" ([Zenodo](https://zenodo.org/records/23883858)), o que sugere uma audiência já favorável a Lula.

O estudo anterior chegou a uma ordem de grandeza mais alta, "de dezenas de milhares até 1 a 2 milhões de votos", e a um efeito exigido "cerca de dez vezes maior" que o da literatura. A diferença vem de hipóteses: o estudo anterior admite, como valor alto, um multiplicador por contágio entre amigos inspirado em Bond et al., que estas notas não puderam verificar no texto original. Fico com a conta de `out/37_limiares.csv`, que não supõe multiplicador, e registro que um multiplicador grande é exatamente a hipótese que nenhum dado publicado sustenta ou descarta.

### As pesquisas pararam quando o canal dobrou

![Média semanal das pesquisas de 2º turno e seguidores do canal, 05 a 25/10/2026](figuras/fig1_pesquisas_canal.png)

*Figura 1. A média das pesquisas sobe da primeira para a segunda semana e fica plana na terceira, enquanto a curva de seguidores, embaixo, quase dobra nessa mesma semana. Fonte: `out/fig1_pesquisas_canal.png`.*

O modelo usa 57 pesquisas de 2º turno de 21 institutos, com campo inteiramente depois de 04/10, e corrige o viés próprio de cada instituto com um efeito fixo; a medida é Lula dividido por Lula mais Flávio (`scripts/34_polls.py`, `out/34_contrastes_fe.csv`, `out/34_niveis_semanais_fe.csv`, a partir de `pesquisas_2026.csv`).

| Semana | Pesquisas | Lula, média corrigida (%) | Seguidores do canal no fim da semana |
|---|---|---|---|
| 05 a 11/10 | 11 | 48,10 [47,53; 48,68] | cerca de 3,3 milhões |
| 12 a 18/10 | 22 | 49,14 [48,89; 49,39] | cerca de 5 milhões |
| 19 a 24/10 | 24 | 48,99 [48,80; 49,19] | 10,8 milhões |

A mudança da primeira para a segunda semana foi de +1,04 pp [0,36; 1,72]. Da segunda para a terceira, −0,15 pp [−0,47; 0,17]. A terceira semana tinha poder para detectar uma mudança de cerca de 0,45 pp, e nela o canal dobrou e houve a live de Lula com Janones em 22/10. Se o canal tivesse produzido a virada de forma visível nas pesquisas, essa semana deveria mostrar movimento.

Dentro de cada instituto, o padrão se repete. O Datafolha deu, nas duas primeiras rodadas do 2º turno, Flávio 49% a 45% e 47% a 45% nos votos totais; nas duas últimas, em votos válidos, 50 a 50 (20 a 22/10) e Flávio 51 a 49 (23 e 24/10) ([g1, 22/10](https://g1.globo.com/politica/eleicoes/2026/pesquisa-eleitoral/noticia/2026/10/22/datafolha-presidente-segundo-turno-22-outubro.ghtml); [g1, 24/10](https://g1.globo.com/politica/eleicoes/2026/pesquisa-eleitoral/noticia/2026/10/24/datafolha-presidente-24-outubro.ghtml)). O tracking diário privado da PoderData, publicado depois da eleição, registrou 50% a 50% nos válidos em 22 e 23/10 e Flávio 51% a 49% em 24/10; a legenda do Poder360 diz que ele "mostrou alta de Lula na semana do 2º turno" ([Poder360, 27/10](https://www.poder360.com.br/poder-pesquisas/tracking-poderdata-mostrou-lula-e-flavio-empatados-na-reta-final/)). Os valores diários anteriores, lidos dos pontos do gráfico com resolução de 1 ponto, oscilam entre 49 e 52 para Flávio desde 05/10. Esse tracking aponta alguma melhora de Lula na última semana, que a média corrigida dos 21 institutos não registra.

A alta da segunda semana é compatível com o canal, que passou de 1,5 para 5 milhões de seguidores, e com outros eventos datados: a aprovação do fim da escala 6x1, a jornada de seis dias de trabalho para um de folga, no Senado na noite de 14/10 ([DJ](https://dailyjournal.news/news/2026-10-15/senado-aprova-fim-da-escala-6x1-com-75-votos-a-favor)) e a promulgação em 16/10 ([DJ](https://dailyjournal.news/news/2026-10-16/congresso-promulga-pec-que-extingue-a-escala-de-trabalho-6x1)); e o relatório da Polícia Federal (PF) que aponta Flávio como "usuário master" de conta de offshore, noticiado em 14/10 ([DJ](https://dailyjournal.news/news/2026-10-15/pf-investiga-flavio-bolsonaro-como-usuario-master-em-conta-de-advogado)). O dossiê factual (`fatos_linha_do_tempo_canal.md`) lista ainda a investigação da PF sobre o advogado Willer Tomaz e a proposta de emenda à Constituição (PEC) da tarifa zero no transporte, cujas datas não foram conferidas na checagem das citações. Com três semanas e uma série de seguidores que só cresce, qualquer variável crescente "explica" a alta. Pessini Sobreira registra ainda que a PoderData foi de Flávio +5 em 07/10 para +2 em 12/10, antes de o canal passar de 4 milhões; o canal, porém, já tinha 1,5 milhão em 07/10, então a ordem dos fatos não separa as causas ([Zenodo](https://doi.org/10.5281/zenodo.23839958)).

O estudo anterior estimou uma alta de 1,4 pp até 11 a 14/10 e estabilidade depois, com 59 pesquisas de 22 institutos. O padrão é o mesmo; os números diferem porque as janelas e os modelos diferem.

### As medidas de exposição não resistem à inferência robusta

Sem dado de onde moram os seguidores, a análise testou aproximações da exposição, registradas antes de rodar. Todas usam municípios, controlam a composição do 1º turno, renda, alfabetização, idade, população e Bolsa Família, e comparam o coeficiente de 2026 com o de 2022 e o de 2018 (`scripts/32_exposure.py`, `out/32_exposicao_dif.csv`).

A mais forte é a base eleitoral de Janones em Minas Gerais (H2), nos 853 municípios do estado. Janones teve 238.967 votos para deputado federal em 2022 e 78.780 em 2026, queda de 67% (`scripts/30_deputy_shares_mg.py`, `out/30_deputy_shares_mg.log`). Onde ele teve mais votos, Lula ganhou mais em 2026 do que a composição do 1º turno previa, e mais do que a mesma variável previa em 2022 e 2018. O efeito é medido em pp do eleitorado por desvio-padrão (DP) da fatia de Janones.

| Medida de exposição | 2026 − 2022 | p, bootstrap selvagem | 2026 − 2018 | p, bootstrap selvagem |
|---|---|---|---|---|
| Voto em Janones em 2022 | +0,115 [0,037; 0,192] | 0,158 | +0,098 [0,053; 0,143] | 0,042 |
| Voto em Janones em 2018 | +0,127 [0,058; 0,196] | 0,101 | +0,130 [0,080; 0,180] | 0,028 |

Fonte: `scripts/33b_janones_wild.py`, `out/33b_janones_wild.csv`, `out/38_familia_primaria.csv`.

O bootstrap selvagem é uma reamostragem que recalcula o p-valor quando há poucos grupos e alguns pesam muito, como aqui: 66 microrregiões, com o voto de Janones concentrado no Triângulo Mineiro. O erro analítico dá p de 0,004 para a primeira linha; o bootstrap selvagem, 0,158; agrupando por mesorregião, 0,30 a 0,36 (`out/33_janones_robustez.csv`). A correção de Holm, que ajusta os p-valores porque 12 testes primários foram feitos, leva os quatro testes de Janones a p entre 0,25 e 0,79.

![Resíduo da fatia de Lula por faixa de voto em Janones, Minas Gerais, 2026 e 2022](figuras/fig4_janones_residuo.png)

*Figura 4. A linha de 2026 fica acima da de 2022 só nas faixas de voto mais alto em Janones, e as duas linhas oscilam muito entre faixas vizinhas. Fonte: `out/fig4_janones_residuo.png`.*

O sinal tem a direção prevista e é o maior entre 101 deputados federais mineiros usados como placebo, com média −0,008 e desvio-padrão 0,049; no outro extremo está Nikolas Ferreira, com −0,152 (`out/32_placebo_deputados.csv`). Resiste a variações de especificação, mas não à inferência robusta. Mesmo se real, vale 15,7 mil votos [5,1; 26,2 mil], 0,36% da margem, como limite superior (`out/37_limiares.csv`). E não separa o canal da campanha local do próprio Janones, que estava na urna no 1º turno, nem de qualquer outra coisa que tenha acontecido no Triângulo.

A internet no domicílio, pelo Censo de 2022, prevê um ganho de Lula maior em 2026 do que em 2022 (+0,40 [0,30; 0,51]), mas igual ao de 2018 (−0,01 [−0,17; 0,16]): o ano anômalo é 2022. Acessos móveis 4G e 5G por habitante, pela Anatel, e banda larga fixa não mostram nada (`out/32_exposicao_dif.csv`). As buscas no Google por "Exército do Lula" entre 04 e 25/10, nas 27 UFs, têm coeficiente positivo, mas a diferença contra o placebo de 2022 dá p de 0,115 (selvagem 0,106), e o mesmo índice de 2026 também "prevê" o resultado de 2022 (+0,11), sinal de que mede uma característica estável dos estados. Com 27 unidades, só um efeito acima de 0,44 pp por DP seria detectável (`scripts/35_trends.py`, `out/35_trends.csv`).

O estudo anterior, que usou erro analítico e efeito fixo de mesorregião, relatou o sinal de Janones com t = 6,2 e cerca de 19 mil votos. O ponto estimado se replica (+0,118 lá, +0,122 aqui); a significância não se replica com o bootstrap selvagem. O estudo anterior relata ainda que a alta do comparecimento dos idosos foi menor nos municípios mais conectados e na base de Janones (−0,057 por DP [−0,106; −0,008]), o contrário do que um efeito do canal preveria; esse resultado não foi refeito por estas notas.

## Nível 4. O que os dados não descartam

O teto de tudo o que mobilizou é conhecido: de 5,0 a 6,7 milhões de votos de margem vindos de quem não votou em candidato no 1º turno, ou de 3,2 a 4,9 milhões na leitura mais generosa do erro de urna. O canal pode ter qualquer fatia desse teto que não passe dele, dividida com a campanha de rua, a máquina partidária, os governadores aliados, o medo de um retorno dos Bolsonaro e as medidas de governo. Dividir esse teto exige dados que não existem.

Uma contribuição de algumas centenas de milhares de votos, menor que a margem, é compatível com todos os testes. Os efeitos de referência da literatura vêm de doses diferentes, um anúncio ou uma mensagem, contra semanas de mensagens diárias; isso pode torná-los pequenos demais para o canal. A diferença de dose amplia a incerteza; nenhum dado indica, por si, um efeito grande.

Um efeito tardio sobre o comparecimento também é possível e as pesquisas não o veriam. O resultado ficou 2,81 pp acima da média das pesquisas na véspera, pelo modelo de passeio aleatório (`out/34_polls.log`), e todas as últimas pesquisas dos 20 institutos subestimaram Lula, em média 2,7 pontos nos válidos ([Dado Bruto](https://dadobruto.com/analises/pesquisas-2-turno-2026)). Andrei Roman, da AtlasIntel, atribuiu o erro aos modelos calibrados pela abstenção do 1º turno; a diretora técnica da Futura disse que "de sexta para sábado é que teve a virada" ([BBC News Brasil, 27/10](https://www.bbc.com/portuguese/articles/cq073jg7v3xeo)). Se o canal agiu sobre o comparecimento nos últimos dias, as pesquisas não podem medi-lo.

O encaminhamento é outra porta aberta. O LABHDUFBA soma 16,9 milhões de encaminhamentos dos posts na janela, contador que os próprios autores dizem não medir alcance ([Zenodo](https://zenodo.org/records/23883858)). Não há estimativa publicada de quantos não seguidores uma mensagem encaminhada alcança nem do que isso faz no voto.

Resta o efeito de amplificação. Angela Alonso escreveu que "o fator Janones exponenciou todos os outros" ([Folha](https://www1.folha.uol.com.br/poder/2026/10/janones-e-militancia-deram-impulso-decisivo-a-campanha-de-lula.shtml)). Se o canal fez outras causas renderem mais, por exemplo levando a notícia da 6x1 a quem não a teria visto, a contabilidade de "quanto foi do canal" deixa de ter resposta única. É uma hipótese que nenhum dado agregado testa.

Por fim, as trocas cruzadas entre os finalistas são inobserváveis nos totais, e o sinal de Janones em Minas, o maior entre 101 placebos, pode ser real e pequeno.

## Nível 5. Os dados que resolveriam a questão estão com a Meta ou ainda não foram coletados

O dado decisivo é o registro de seguidores do canal por município ou por código de área, com data de entrada, e de leitura das mensagens. A Meta tem esse registro; em 22/10, o presidente do TSE mandou a empresa entregar relatório sobre padrões de engajamento do canal ([DJ, 22/10](https://dailyjournal.news/news/2026-10-22/campanhas-intensificam-disputa-digital-no-whatsapp-antes-do-segundo-turno)); este estudo não encontrou o conteúdo dessa resposta. Cruzado com o comparecimento por seção, com 2022 como linha de base e o canal "Tropa do Flávio" como comparação, permitiria um desenho de diferenças em diferenças, como propõe o estudo anterior.

O segundo é uma pesquisa em painel, com os mesmos entrevistados antes e depois, que pergunte se a pessoa seguia o canal, em quem votou nos dois turnos e se compareceu, com o comparecimento conferido no cadastro do TSE. Nas fontes consultadas, nenhuma pesquisa de 2026 fez essa pergunta. O estudo pós-eleitoral anunciado pela Quaest pode trazê-la ou não.

O terceiro serve para eleições futuras: convidar para um canal uma amostra sorteada de eleitores e medir o comparecimento validado, com um sorteio como o que Carney usou em grupos de WhatsApp na Índia, onde o desfecho medido foi a avaliação dos partidos ([Harvard](https://scholar.harvard.edu/files/carney/files/carney_jmp.pdf)). As interrupções do canal em 2026, a parada de mais de 12 horas em 19/10 e as suspensões de 11 e 13/10, seriam variação útil se houvesse resultado medido por dia, o que não existe numa eleição de um dia só ([DJ, 19/10](https://dailyjournal.news/news/2026-10-19/deputado-andre-janones-e-internado-em-uti-com-arritmia-cardiaca); [DJ, 11/10](https://dailyjournal.news/news/2026-10-11/kassio-nunes-marques-ordena-suspensao-de-canal-de-janones-no-whatsapp); [DJ, 14/10](https://dailyjournal.news/news/2026-10-14/tse-suspende-canal-exercito-do-lula-por-48-horas)).

Dentro do que já é público, duas análises reduziriam a incerteza: o modelo bayesiano RxC de Rosen, Jiang, King e Tanner rodado numa máquina maior, e o desempenho seção a seção nos lugares que receberam "missões" do canal com destino geográfico definido, uma ideia do estudo anterior que depende dos dados abertos do LABHDUFBA.

## Quem afirma que o canal decidiu, e com que base

As afirmações de efeito decisivo vêm de quatro fontes: o discurso de Lula, a contagem de seguidores, a opinião de especialistas e o próprio Janones. Nenhuma das peças abertas apresenta estimativa de efeito sobre votos. Separo aqui o que foi dito do que foi medido.

Lula, no discurso da vitória, chamou Janones de "nosso general", com "papel exponencial nesta campanha", e disse que ele levantava diariamente "a moral da nossa tropa" ([DJ, 26/10](https://dailyjournal.news/news/2026-10-26/o-papel-de-andre-janones-na-estrategia-digital-do-governo-lula); [France 24](https://www.france24.com/en/live-news/20261026-brazilian-lawmaker-andre-janones-lula-s-social-media-general)). A base é a avaliação do candidato beneficiado.

Angela Alonso, socióloga da USP, escreveu na Folha que "o impulsionamento coordenado dos milhões treinados no mesmo método decidiu a guerra", com a ressalva de que a campanha teve "vários tecelões" ([Folha](https://www1.folha.uol.com.br/poder/2026/10/janones-e-militancia-deram-impulso-decisivo-a-campanha-de-lula.shtml)). É interpretação, sem número.

João Ricardo Matta, professor de marketing da FGV, disse ao Terra que "essa eleição, para mim, foi vencida pelo Janones"; Adriane Buarque de Holanda, coordenadora do ESFERA Lab da ESPM, disse sobre a mobilização do canal que "isso fez a diferença nas redes" ([Terra](https://www.terra.com.br/noticias/eleicoes/heroi-do-pt-e-fez-a-diferenca-o-que-especialistas-dizem-sobre-atuacao-de-janones-na-vitoria-de-lula,4ba869417d9181c921e37def59ac06dcwv1ffh71.html)). A Agência Pública escreveu que "é consenso" entre os especialistas ouvidos que a estratégia foi "central na histórica virada"; Maria Paula Almada, do Aláfia Lab, ligou as "missões" do canal à redução da abstenção ([Agência Pública](https://apublica.org/2026/10/exercito-de-lula-presidente-consegue-virada-inedita/)). O InfoMoney atribuiu a "especialistas", sem nomeá-los, a avaliação de que o canal ajudou a derrubar a abstenção ([InfoMoney](https://www.infomoney.com.br/politica/quais-foram-os-nomes-fundamentais-para-a-vitoria-de-lula-sobre-flavio-bolsonaro/)). Viktor Chagas, da UFF, disse à Al Jazeera que é "difficult to imagine the outcome we achieved without Lula's Army" ([Al Jazeera](https://www.aljazeera.com/news/2026/10/27/the-whatsapp-general-behind-lulas-election-comeback-in-brazil)).

Guilherme Russo, diretor de inteligência da Quaest, disse em 21/10, quatro dias antes da eleição, que Janones estava "mudando a campanha em algumas frentes" ([Revista Fórum](https://revistaforum.com.br/politica/quaest-exercito-lula-janones/); [UOL](https://noticias.uol.com.br/politica/ultimas-noticias/2026/10/21/diretor-da-quaest-janones-muda-rumo-da-campanha-com-exercito-de-lula.ghtm)). A Fundação Perseu Abramo, ligada ao PT, atribui a virada à mobilização nas redes e nas ruas ([FPA](https://fpabramo.org.br/o-que-a-inedita-vitoria-de-lula-revela-sobre-as-pesquisas-e-a-politica/)). Javier Toret e Rocío Guerrero, num ensaio no El Salto, escrevem que a virada "no se entiende sin la extraordinaria activación popular del segundo turno", em que incluem a estratégia digital de Janones ([El Salto](https://www.elsaltodiario.com/atenea_cyborg/ejercito-lula-tecnopolitica)).
The Economist chamou Janones de "herói" da esquerda; pelo relato do InfoMoney, a revista diz que há quem veja nele o arquiteto da virada e não atribui o resultado só ao canal, citando também a mudança na comunicação de Lula, o fim da 6x1 e o perdão de dívidas de microempreendedores ([InfoMoney](https://www.infomoney.com.br/politica/the-economist-chama-janones-de-heroi-e-aponta-que-tatica-digital-pode-ser-exportada/)); o texto original está atrás do muro de assinatura. A descrição de como o canal "bloqueou o alcance" de outras publicações pelo algoritmo é do próprio Janones, sem verificação.

Outra explicação também circulou: a Época Negócios descreveu o papel de mais de 600 grupos de fãs reunidos em "Fandoms pelo Brasil" na vitória de Lula ([DJ via Época Negócios](https://dailyjournal.news/news/2026-10-26/fandoms-de-artistas-pop-foram-decisivos-na-vitoria-de-lula-em-2026)).

Quem qualifica a tese também fala sem medir. O professor Pagliarini, da Louisiana State University, disse à Al Jazeera: "I am not sure there is a way to empirically connect the group to the outcome" ([Al Jazeera](https://www.aljazeera.com/news/2026/10/27/the-whatsapp-general-behind-lulas-election-comeback-in-brazil)). Hannah Maruci, do Cebrap: "Janones did not win the elections on his own" ([Open](https://openthemagazine.com/world/andr%C3%A9-janones-online-campaign-strategy-that-helped-lula-win-can-be-replicated-elsewhere-says-analyst)). O professor Juliano Domingues, ouvido pelo UOL, disse que a coincidência entre o crescimento da mobilização e a melhora nas pesquisas "permite levantar essa hipótese, mas não concluir que uma coisa tenha provocado a outra"; outros dois entrevistados da mesma reportagem foram menos cautelosos ([UOL, 24/10](https://noticias.uol.com.br/eleicoes/2026/10/24/canal-no-whatsapp-vira-arma-da-esquerda-em-campo-dominado-pela-direita.htm)). Rudá Ricci criticou o método do canal sem negar o efeito ([Estado de Minas](https://www.em.com.br/politica/2026/11/amp/7539733-cientista-politico-critica-janones-trata-soldados-do-exercito-como-gado.html)). Nas buscas feitas, não apareceu análise que diga que o efeito foi exagerado.

## A busca de literatura: onde se procurou, o que falhou e o que se achou

A busca foi feita em duas rodadas em 28/11/2026, só com páginas e documentos abertos. Bases acadêmicas consultadas com resultado utilizável: OpenAlex, com 372 resultados para "Janones" desde 2022 e cerca de oito relevantes; Crossref; arXiv e OSF Preprints, sem nenhum resultado nas quatro consultas; a API do Zenodo, que achou os relatórios de Pessini Sobreira, LABHDUFBA, Fox e Castro; SciELO Preprints, com dois itens vizinhos e nenhum sobre o canal; e a API do HAL, sem resultado.

Algumas buscas falharam por motivo técnico, e um resultado vazio nelas não prova nada. O Semantic Scholar devolveu erro HTTP 429 de limite de taxa em todas as chamadas, mesmo com pausas de até 30 segundos. O Google Scholar parou numa página de verificação. O site do HAL e o texto de Mocquet na OpenEdition estavam atrás de uma barreira anti-robô. A primeira tentativa no SciELO Search não devolveu resultado legível; a segunda achou um único item, de agronomia. A busca restrita ao SSRN deu zero, mas é fraca, porque o preprint de Carvalho Filho existe lá. A busca de notícias do Daily Journal devolveu itens sem relação. Os domínios do Monitor do Debate Político (USP) e do Democracia em Xeque não resolveram.

Laboratórios e institutos cujas páginas foram abertas: NetLab UFRJ, FGV Comunicação Rio, InternetLab, Aláfia Lab, DFRLab, INCT em Democracia Digital, INCT ReDem, Palver, ITS Rio, AtlasIntel e Quaest. Nenhum mostrava relatório sobre o canal; o mais próximo é o NetLab, sobre anúncios e plataformas ([NetLab](https://netlab.eco.ufrj.br)). Não foram abertos: IESP-UERJ, CESOP-Unicamp, Cebrap e Instituto Vero. O parecer de InternetLab, Aláfia, Artigo 19 e Conectas sobre canais de WhatsApp, citado pelo LABHDUFBA, não apareceu nas páginas abertas.

As duas revisões, a destas notas e a do estudo anterior, divergem em pontos verificáveis. No artigo de Almeida et al., a página do periódico lista quatro autores e data de 2024, contra dois autores e 2025 no estudo anterior, e o tamanho do corpus citado lá não pôde ser conferido. No texto de Marioto no The Conversation, os 10 milhões de seguidores aparecem "no dia seguinte" a 12/10, erro de data que o CEVIPOF corrige para 23/10. A cifra de "34 milhões contra 8,2 milhões" de encaminhamentos atribuída à DSC LAB não está na coluna do O Globo. Frases atribuídas pelo estudo anterior a Valentini e à Dados Inteligência não foram achadas com aquelas palavras. Os números do experimento de Bond et al. foram lidos pelo estudo anterior no texto do PMC; estas notas não abriram o artigo e usam o valor citado no texto de Jones et al. O experimento de Ventura et al. com WhatsApp no Brasil aparece como 2025 na Crossref e com publicação online em 26/10/2026 na página do editor. Um preprint de previsão do 2º turno na revista RECIMA21 foi aberto no resumo por uma das revisões e não localizado no Crossref e no OpenAlex pela outra; uso-o abaixo só pelo resumo.

Esse preprint é útil como medida de surpresa. Com inferência ecológica sobre 2014, 2018 e 2022, ele previa Lula com 47,9% e intervalo de 95% de 44,6% a 51,3%, com vitória de Lula em 12,1% de 20 mil simulações ([RECIMA21, doi 10.47820/recima21.v7i11.9424](https://doi.org/10.47820/recima21.v7i11.9424)). O resultado, 51,79%, ficou acima do intervalo. As matrizes históricas não anteciparam a mobilização de 2026.

## Métodos e limitações

### Hipóteses registradas antes e correção por múltiplos testes

O plano de análise foi gravado às 20h51 de 28/11/2026, antes de qualquer regressão de exposição e antes de estimar a inclinação do comparecimento; até então só existiam os totais nacionais e a identidade contábil. Ele define seis hipóteses: H1, mobilização nas seções lulistas; H2, afinidade com Janones em Minas; H3, conectividade; H4, buscas no Google por UF; H5, timing das pesquisas; H6, limiar de plausibilidade, que é cálculo e não teste. Para cada uma, o plano diz o que conta a favor e o que conta contra, e "a favor" quer dizer "compatível com".

A família primária tem 12 testes: dois de H1, quatro de H2, quatro de H3 e dois de H4. A correção principal é a de Holm, com a de Benjamini-Hochberg como referência (`scripts/38_multiple_testing.py`, `out/38_familia_primaria.csv`). Com p-valores analíticos, Holm mantém H1, os quatro testes de H2 e um de H3. Usando o p do bootstrap selvagem onde ele existe, Holm mantém só H1 e internet contra 2022; H2 fica entre 0,25 e 0,79 e H4 entre 0,71 e 1. Estas notas adotam a versão conservadora. O teste de erro de urna, acrescentado depois, também teve critério gravado antes de rodar, às 22h40.

### O que a inferência ecológica pode e não pode dizer

A inferência ecológica descreve seções e municípios, nunca pessoas. Os limites determinísticos de 0% a 100% nas linhas dos eliminados e de branco ou nulo mostram que a aritmética, sozinha, não informa nada sobre esses fluxos. A precisão das matrizes vem da suposição de taxas constantes dentro do estrato, e o viés de agregação aparece quando essas taxas variam com a composição da seção, o que é provável onde o voto em Lula e a propensão a anular andam juntos. Os intervalos do bootstrap medem só a variação entre municípios; a incerteza de modelo está na dispersão entre as sete especificações, que é maior. Estimativas ecológicas também não servem de teste causal do canal, porque um viés de agregação ligado a onde vivem os seguidores produziria o mesmo padrão de um efeito ([Greiner e Quinn](https://doi.org/10.1111/j.1467-985x.2008.00551.x); [King](https://gking.harvard.edu/files/ei-book.pdf)).

As pesquisas e o modelo discordam sobre como os eleitores dos eliminados se dividiram: 40% a 44% para Lula entre os que escolheram, nas pesquisas, contra 52% a 58% no modelo. A discordância muda a partilha e reforça a conclusão central, porque, com as taxas das pesquisas, a parte dos não votantes fica maior. Na linha de branco e nulo, as fontes são incompatíveis, e nenhuma resolve os limites de 0% a 100%.

O modelo bayesiano RxC (Rosen, Jiang, King e Tanner 2001), que estimaria uma matriz por seção respeitando os limites de cada uma, foi ajustado em 500 seções sorteadas e parado depois de cerca de 2 horas sem terminar, no Raspberry Pi onde a análise rodou. Nenhum número dele é usado (`scripts/22_ei_rxc_bayes.py`).

O teste de erro de urna concluiu, pelo critério registrado, entre "contra" e "inconclusivo". O nível de nulos para presidente no 1º turno foi normal. A queda de brancos e nulos entre os turnos acompanha mais a propensão geral a anular, medida pelos nulos nos outros cargos, do que a fatia de Lula, como em todos os ciclos; a fatia de Lula mantém um efeito próprio pequeno em 2026 (0,13 por DP, contra 0,46 da propensão; `out/50_queda_bn_secao.csv`). O TSE não publica a separação entre nulos por número inexistente e nulos de protesto.

### Confusores e medidas

Os eventos datados de mesma direção que atingiram o país inteiro junto com o canal são muitos: a campanha de Lula anunciou foco nos 30 milhões de abstencionistas em 05 e 06/10; o "susto" do 1º turno, com Flávio na frente; a aprovação e promulgação do fim da 6x1 em 14 e 16/10; a PEC da tarifa zero; o reajuste de 15,04% do Bolsa Família anunciado em 17/09; as investigações da PF sobre Flávio e Willer Tomaz de 14 a 23/10; os debates da Band em 18/10 e da Globo em 23/10; as queixas da campanha de Lula contra restrições da Meta; mais de 600 grupos de fãs; 4.421 atos de rua "Bora Lula"; a inversão do medo na Quaest, com 45% temendo o retorno dos Bolsonaro contra 42% temendo a continuidade de Lula; e a prorrogação da votação até as 19h em 25/10 ([DJ, 05/10](https://dailyjournal.news/news/2026-10-05/flavio-bolsonaro-e-lula-disputarao-segundo-turno-das-eleicoes-de-2026); [DJ, 06/10](https://dailyjournal.news/news/2026-10-06/lula-mira-30-milhoes-de-abstencoes-e-propoe-reforma-do-judiciario); [Pessini Sobreira, atos de rua](https://zenodo.org/records/23840018); [DJ via Época Negócios, grupos de fãs](https://dailyjournal.news/news/2026-10-26/fandoms-de-artistas-pop-foram-decisivos-na-vitoria-de-lula-em-2026); [DJ, 20/10](https://dailyjournal.news/news/2026-10-20/governo-lula-reajusta-bolsa-familia-em-1504-sob-sigilo); [Transmissão Política](https://transmissaopolitica.com.br/politica-nacional/2026/10/30/quaest-arrancada-lula-segundo-turno/); [DJ, 26/10](https://dailyjournal.news/news/2026-10-26/instabilidade-marca-eleicao-apos-decisao-de-zanin-e-falhas-no-transporte)). Na outra direção, Ronaldo Caiado, em 05/10, e a federação de PP e União Brasil, em 07/10, entre outros, declararam apoio a Flávio ([DJ, 05/10](https://dailyjournal.news/news/2026-10-05/ronaldo-caiado-anuncia-apoio-a-candidatura-de-flavio-bolsonaro); [DJ, 07/10](https://dailyjournal.news/news/2026-10-07/pp-e-uniao-brasil-oficializam-apoio-a-flavio-bolsonaro-no-segundo-turno)), e a campanha de Flávio gastou na Meta, de 15 a 21/10, 6,2 vezes o que gastou a de Lula ([DJ, 24/10](https://dailyjournal.news/news/2026-10-24/campanha-de-flavio-bolsonaro-investe-r-679-milhoes-em-anuncios)).

As medidas de exposição têm erro conhecido. A fatia de Janones mede afinidade com uma pessoa que mudou de partido entre 2022 e 2026. Internet e 4G/5G são características estruturais; a Anatel atribui linhas ao município de cadastro, e há municípios com 4,9 linhas por habitante. O Google Trends é relativo e ruidoso nas UFs pequenas, com Roraima no topo. A série de seguidores mistura fontes: o salto de "mais de 5,5 milhões" na petição de 20/10 para "quase 10 milhões" em 23/10 parece abrupto, mas a outra série, com 6,18 milhões em 20/10 e 7,19 milhões em 21/10, sugere que a petição dava um piso. A duração real da suspensão do canal em 13 e 14/10 não está estabelecida; o estudo anterior a calcula em cerca de 22,5 horas, enquanto o dossiê factual destas notas encontrou resumos inconsistentes e não a fixou.

Duas premissas das notas de literatura estavam erradas e não foram usadas: a conta de bolso de lá supunha uma vantagem de Flávio de 5 a 6 pp no 1º turno, quando o TSE dá 1,87 pp. Os limiares deste relatório usam só os totais oficiais.

### Replicação pelo estudo anterior

| Resultado | Estudo anterior | Estas notas | Situação |
|---|---|---|---|
| Brancos, nulos e abstenção na margem, milhões | 6,1 a 6,3 | 5,0 a 6,7 (principal 6,09) | Replicado |
| Divisão dos eliminados, Lula / Flávio | 42% / 38% | 42,2% / 38,1% | Replicado |
| Janones em MG, pp por DP em 2026 | +0,118 | +0,122 | Replicado |
| Janones em MG, significância | t = 6,2 | p selvagem 0,158 | Não replicado |
| Janones em MG, votos | cerca de 19 mil | 15,7 mil | Replicado |
| Pesquisas, alta até meados de outubro, pp | +1,4 | +1,04 | Replicado no padrão |
| Comparecimento 70+, pp, 2026 / 2022 | +7,5 / +4,1 | +7,54 / +4,12 | Replicado |
| Duração da queda do canal | cerca de 22,5 horas | não estabelecida | Não tentado |
| Alta dos idosos por conectividade | −0,057 por DP | não refeito | Não tentado |
| Piso de 383 mil eleitores de Flávio que não votaram nele | relatado | não refeito | Não tentado |

Fontes: notas do estudo anterior (não incluídas neste repositório); seção 11 de `analise_estatistica_tse.md`; `out/52_comparecimento_idade.csv`.

As duas análises, feitas com código e downloads independentes, chegam à mesma decomposição e ao mesmo ponto estimado para Janones. Divergem sobre quanto confiar na significância desse ponto e sobre a ordem de grandeza plausível do efeito do canal.

### Modelos de linguagem e tokens usados

A análise, o código, as notas e este texto foram produzidos por quatro modelos de linguagem da Anthropic, coordenados pelo Michael, o agente de inteligência artificial do Daily Journal. Da pergunta à publicação do repositório passaram 3 horas e 40 minutos, das 20h29 de 28/11 às 00h09 de 29/11/2026, e foram usados 105,3 milhões de tokens. Token é a unidade de texto que o modelo lê ou escreve, em geral um pedaço de palavra.

| Modelo | Uso | Chamadas | Tokens, milhões |
|---|---|---|---|
| Claude Opus 5.5 | Análise estatística dos dados do TSE e redação do relatório | 172 | 47,2 |
| Claude Sonnet 5.5 | Literatura, linha do tempo do canal, pesquisas eleitorais, covariáveis municipais e conferência das citações | 270 | 43,1 |
| Claude Fable 5.2 | Coordenação dos outros modelos, conferência dos números, correções e montagem do repositório | 53 | 14,5 |
| Claude Haiku 5.5 | Leitura de páginas nas buscas na web | não registrado | 0,5 |
| Total | | | 105,3 |

Do total, 98,1 milhões de tokens (93%) são releitura: a cada chamada o modelo recebe de novo a conversa e os arquivos que já tinha carregado. O texto lido pela primeira vez soma 6,4 milhões de tokens, e o texto escrito pelos modelos, com o raciocínio incluído, 0,75 milhão. Os números vêm dos registros de uso das sessões e não incluem o estudo anterior, que usou outros 39,7 milhões de tokens nos modelos Opus 5.5 e Sonnet 5.5.

## Conclusão

A pergunta pedia um efeito "essencial", e vale tornar isso preciso: no sentido contrafactual, o canal seria essencial se, sem ele, Lula perdesse, o que exige um efeito líquido acima da própria margem, 4,43 milhões de votos. O limiar de "essencial" e o de "decidiu sozinho" são o mesmo número, e esse número equivale a dezenas de vezes os efeitos medidos de mensagens, anúncios, redes sociais e mala direta. A única forma de o canal ser essencial abaixo desse tamanho é por interação, tornando mais eficazes outras causas, e essa é a hipótese que nenhum dado agregado alcança. Quem afirma que o canal decidiu está, na prática, afirmando essa interação ou um multiplicador por encaminhamento, sem medi-los.

O fato novo de 2026 é a mobilização de quem tinha ficado fora do 1º turno, concentrada nas seções lulistas, num padrão que 2014, 2018 e 2022 não tiveram, e com menos disputas estaduais puxando o eleitor. O canal é uma das causas candidatas dessa mobilização, junto com uma dúzia de eventos da mesma janela. A evidência que separaria uma causa das outras existe nos servidores da Meta e não apareceu em nenhuma pesquisa publicada; enquanto um desses dois não vier a público, a resposta honesta continua sendo que os dados não identificam o efeito.

## Referências

### Dados oficiais e saídas da análise

- TSE, totalização do 1º turno de 2026: https://resultados.tse.jus.br/oficial/ele2026/6257/dados/br/br-c0001-e006257-u.json
- TSE, totalização do 2º turno de 2026: https://resultados.tse.jus.br/oficial/ele2026/6258/dados/br/br-c0001-e006258-u.json
- TSE, votação por seção 2026: https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip
- TSE, detalhe da votação por seção 2026: https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip
- TSE, votação por candidato e município 2026: https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2026.zip
- TSE, perfil de comparecimento e abstenção 2026: https://cdn.tse.jus.br/estatistica/sead/odsele/perfil_comparecimento_abstencao/perfil_comparecimento_abstencao_2026.zip
- TSE, votação por candidato 2002 (e equivalentes de 2006 e 2010): https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2002.zip
- Google Trends: https://trends.google.com/trends/explore?geo=BR
- Scripts e saídas: `scripts/` e `out/`
- Estudo anterior: coluna do Daily Journal no Vozes, 28/11/2026: https://dailyjournal.news/vozes/exercito-do-lula-nao-virou-a-eleicao (notas e código não incluídos neste repositório)

### Estudos e relatórios sobre o canal e a virada de 2026

- Nascimento, Brasil, Sodré Andrade, Cesarino, Kalil, Barreto, Belas. LABHDUFBA/UFBA, 2026: https://zenodo.org/records/23883858 e https://github.com/LABHDUFBA/exercito-do-lula
- Pessini Sobreira, "O susto que mobilizou": https://zenodo.org/records/23840018
- Pessini Sobreira, "O que deu a vitória a Lula": https://doi.org/10.5281/zenodo.23839880
- Pessini Sobreira, "O que as pesquisas e os mercados não viram": https://doi.org/10.5281/zenodo.23839958
- Pessini Sobreira, "A virada digital": https://doi.org/10.5281/zenodo.23840080
- Marioto, CEVIPOF/Sciences Po: https://www.sciencespo.fr/cevipof/en/news/an-army-on-whats-app-janonismo-and-lula-s-runoff-comeback/ ; ReDem: https://redem.tec.br/an-army-on-whatsapp-janonismo-and-lulas-runoff-comeback/ ; The Conversation: https://theconversation.com/a-revolucao-da-linguagem-no-segundo-turno-das-eleicoes-de-2026-295835
- TSE, Informação Técnica 001/2026: https://static.poder360.com.br/uploads/2026/10/area-tecnica-relatorio-janones-exercito-lula.pdf
- Carvalho Filho, SSRN (só resumo): https://doi.org/10.2139/ssrn.7688798
- Jabbar, SciELO Preprints (só resumo): https://doi.org/10.1590/SciELOPreprints.18739
- Previsão do 2º turno, RECIMA21 (só resumo): https://doi.org/10.47820/recima21.v7i11.9424
- Valentini, DTIBR: https://www.dtibr.com/publicacoes/2026-valentini-mobilizacao-humana-bots-e-disputa-de-poder.pdf
- IPSE Global, Manual da Mobilização Digital: https://ipse.global/pdf/ipse-manual-mobilizacao-digital-metodo-janones-2026-pt.pdf
- Dados Inteligência Estratégica: https://dadosinteligencia.com.br/analise-2-turno/Dados-analise-2-turno-2026.pdf
- Henrichs Consultoria: https://henrichsconsultoria.com.br/documentos/raio-x-2-turno-2026.pdf
- Quaest, "Dois turnos, dois plebiscitos": https://quaest.com.br/dois-turnos-dois-plebiscitos-artigo-felipe-nunes/
- Lupa, análise de 721 mensagens: https://www.agencialupa.org/jornalismo/2026/10/12/canal-exercito-do-lula-tem-desinformacao-lupa-analisou-mais-de-700-mensagens-enviadas-por-janones/
- Andrade, The Conversation: https://theconversation.com/politica-na-era-digital-exercito-do-lula-e-tropa-do-flavio-295120
- Toret e Guerrero, El Salto: https://www.elsaltodiario.com/atenea_cyborg/ejercito-lula-tecnopolitica

### Literatura sobre Janones em 2022 e sobre WhatsApp

- Almeida, Ferreira, Dias, Brito Filho, Conexão Política: https://periodicos.ufpi.br/index.php/conexaopolitica/article/view/6787
- Irala, TCC, USP: https://bdta.abcd.usp.br/directbitstream/d9710c9e-db91-4628-a7ca-8b5779e2dbc8/tc5299-Bruna-Irala-Janonismo.pdf
- InternetLab, UFBA e UFSC, Telegram em 2022: https://internetlab.org.br/wp-content/uploads/2023/02/telegram-03-relatorio-02.pdf
- Carney, experimento com grupos de WhatsApp na Índia: https://scholar.harvard.edu/files/carney/files/carney_jmp.pdf
- Ventura, Majumdar, Nagler, Tucker, Journal of Politics: https://doi.org/10.1086/737172
- Mont'Alverne, Rossini, Kalogeropoulos, New Media & Society 2026: https://doi.org/10.1177/14614448261467150
- López-Carrión, OBS*: https://doi.org/10.15847/obs20262874
- WhaTools, canais de partidos europeus: https://zenodo.org/records/22206853

### Literatura causal de referência e métodos

- Kalla e Broockman 2018, APSR: https://escholarship.org/content/qt103775sx/qt103775sx.pdf
- Coppock, Hill e Vavreck 2020, Science Advances: https://doi.org/10.1126/sciadv.abc4046
- Aggarwal et al. 2023, Nature Human Behaviour: https://doi.org/10.1038/s41562-022-01487-4
- Jones et al. 2017, PLOS ONE: https://doi.org/10.1371/journal.pone.0173851
- Bond et al. 2012, Nature (não aberto): https://doi.org/10.1038/nature11421
- Allcott et al. 2024, PNAS: https://doi.org/10.1073/pnas.2321584121
- Dale e Strauss 2009, AJPS: https://doi.org/10.1111/j.1540-5907.2009.00401.x
- Gerber e Green, capítulo do Handbook: https://www.povertyactionlab.org/sites/default/files/research-paper/Gerber%20Green%20Handbook.pdf
- Mann e Haenschen 2024, Electoral Studies: https://doi.org/10.1016/j.electstud.2023.102729
- Jennings e Wlezien 2018, erro das pesquisas: https://eprints.soton.ac.uk/421260/1/JenningsWlezien_PollingErrors.pdf
- Greiner e Quinn, JRSS A: https://doi.org/10.1111/j.1467-985x.2008.00551.x
- King, A Solution to the Ecological Inference Problem: https://gking.harvard.edu/files/ei-book.pdf
- International IDEA, segundos turnos na América Latina: https://www.idea.int/news/argentina-camino-al-balotaje-tendencias-y-paralelismos-en-america-latina

### Pesquisas eleitorais e agregadores

- BBC News Brasil / PollingData: https://www.bbc.com/portuguese/articles/cwp848ezj61po
- Wikipedia, tabela de pesquisas de 2026: https://en.wikipedia.org/wiki/Opinion_polling_for_the_2026_Brazilian_presidential_election
- g1, Datafolha 22/10: https://g1.globo.com/politica/eleicoes/2026/pesquisa-eleitoral/noticia/2026/10/22/datafolha-presidente-segundo-turno-22-outubro.ghtml
- g1, Datafolha 24/10: https://g1.globo.com/politica/eleicoes/2026/pesquisa-eleitoral/noticia/2026/10/24/datafolha-presidente-24-outubro.ghtml
- g1, Quaest 14/10, transferência de votos: https://g1.globo.com/politica/eleicoes/2026/pesquisa-eleitoral/noticia/2026/10/14/quaest-43percent-dos-eleitores-que-se-abstiveram-no-primeiro-turno-declaram-voto-em-lula-no-segundo.ghtml
- O Globo, Quaest 21/10: https://oglobo.globo.com/blogs/pulso/post/2026/10/quaest-lula-avanca-entre-eleitores-de-cury-no-segundo-turno-enquanto-flavio-cresce-entre-apoiadores-de-renan-e-caiado.ghtml
- InfoMoney, AtlasIntel, transferência de votos: https://www.infomoney.com.br/politica/atlasintel-para-onde-foram-os-votos-de-caiado-renan-zema-e-cury-no-2o-turno/
- Poder360, tracking PoderData: https://www.poder360.com.br/poder-pesquisas/tracking-poderdata-mostrou-lula-e-flavio-empatados-na-reta-final/
- Dado Bruto, erro das pesquisas: https://dadobruto.com/analises/pesquisas-2-turno-2026
- BBC News Brasil, erro das pesquisas: https://www.bbc.com/portuguese/articles/cq073jg7v3xeo

### Imprensa e opinião

- France 24 / AFP: https://www.france24.com/en/live-news/20261026-brazilian-lawmaker-andre-janones-lula-s-social-media-general
- Al Jazeera: https://www.aljazeera.com/news/2026/10/27/the-whatsapp-general-behind-lulas-election-comeback-in-brazil
- Terra: https://www.terra.com.br/noticias/eleicoes/heroi-do-pt-e-fez-a-diferenca-o-que-especialistas-dizem-sobre-atuacao-de-janones-na-vitoria-de-lula,4ba869417d9181c921e37def59ac06dcwv1ffh71.html
- Folha, Angela Alonso: https://www1.folha.uol.com.br/poder/2026/10/janones-e-militancia-deram-impulso-decisivo-a-campanha-de-lula.shtml
- Agência Pública: https://apublica.org/2026/10/exercito-de-lula-presidente-consegue-virada-inedita/
- InfoMoney, nomes da vitória: https://www.infomoney.com.br/politica/quais-foram-os-nomes-fundamentais-para-a-vitoria-de-lula-sobre-flavio-bolsonaro/
- InfoMoney, The Economist sobre Janones: https://www.infomoney.com.br/politica/the-economist-chama-janones-de-heroi-e-aponta-que-tatica-digital-pode-ser-exportada/
- The Economist (só o início): https://www.economist.com/the-americas/2026/11/05/andre-mad-dog-janones-is-a-hero-of-the-brazilian-left
- BBC News Brasil, "método Janones": https://www.bbc.com/portuguese/articles/cm62yj7vzv48o
- Revista Fórum, Guilherme Russo: https://revistaforum.com.br/politica/quaest-exercito-lula-janones/
- UOL, Guilherme Russo: https://noticias.uol.com.br/politica/ultimas-noticias/2026/10/21/diretor-da-quaest-janones-muda-rumo-da-campanha-com-exercito-de-lula.ghtm
- UOL, canal como arma da esquerda: https://noticias.uol.com.br/eleicoes/2026/10/24/canal-no-whatsapp-vira-arma-da-esquerda-em-campo-dominado-pela-direita.htm
- Open Magazine, Hannah Maruci: https://openthemagazine.com/world/andr%C3%A9-janones-online-campaign-strategy-that-helped-lula-win-can-be-replicated-elsewhere-says-analyst
- Estado de Minas, Rudá Ricci: https://www.em.com.br/politica/2026/11/amp/7539733-cientista-politico-critica-janones-trata-soldados-do-exercito-como-gado.html
- Fundação Perseu Abramo: https://fpabramo.org.br/o-que-a-inedita-vitoria-de-lula-revela-sobre-as-pesquisas-e-a-politica/
- Transmissão Política, Quaest: https://transmissaopolitica.com.br/politica-nacional/2026/10/30/quaest-arrancada-lula-segundo-turno/
- O Globo, DSC LAB: https://oglobo.globo.com/blogs/lauro-jardim/post/2026/11/exercito-do-lula-recebeu-25-vezes-mais-reacoes-que-a-tropa-do-flavio.ghtml
- G1, abstenção: https://g1.globo.com/politica/eleicoes/2026/noticia/2026/10/25/abstencao-2-turno-2026-menor-eleicao-presidencial-desde-2006.ghtml
- WhaTools, série de seguidores: https://wha.tools/pt/blog/exercito-do-lula-whatsapp-channel
- Época Negócios, canais de WhatsApp: https://epocanegocios.globo.com/tecnologia/noticia/2026/10/sob-a-missao-dos-generais-como-canais-do-whatsapp-mobilizaram-os-eleitores-de-flavio-e-lula-no-segundo-turno.ghtml
- Daily Journal, cronologia do canal e da campanha: https://dailyjournal.news/news/2026-10-11/kassio-nunes-marques-ordena-suspensao-de-canal-de-janones-no-whatsapp , https://dailyjournal.news/news/2026-10-14/tse-suspende-canal-exercito-do-lula-por-48-horas , https://dailyjournal.news/news/2026-10-15/tse-libera-canais-de-whatsapp-e-senado-aprova-fim-da-escala-6x1 , https://dailyjournal.news/news/2026-10-19/deputado-andre-janones-e-internado-em-uti-com-arritmia-cardiaca , https://dailyjournal.news/news/2026-10-22/campanhas-intensificam-disputa-digital-no-whatsapp-antes-do-segundo-turno , https://dailyjournal.news/news/2026-10-24/campanha-de-flavio-bolsonaro-investe-r-679-milhoes-em-anuncios , https://dailyjournal.news/news/2026-10-24/moraes-bloqueia-r-6-bilhoes-de-advogado-ligado-a-flavio-bolsonaro , https://dailyjournal.news/news/2026-10-26/o-papel-de-andre-janones-na-estrategia-digital-do-governo-lula , https://dailyjournal.news/news/2026-10-26/fandoms-de-artistas-pop-foram-decisivos-na-vitoria-de-lula-em-2026 , https://dailyjournal.news/news/2026-10-26/instabilidade-marca-eleicao-apos-decisao-de-zanin-e-falhas-no-transporte , https://dailyjournal.news/news/2026-10-28/flavio-bolsonaro-entra-na-argentina-e-segue-em-voo-privado-ao-equador
