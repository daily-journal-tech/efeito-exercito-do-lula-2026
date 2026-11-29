# Estudos publicados sobre André Janones e o canal "Exército do Lula" (2022 e 2026)

Data da pesquisa: 28/11/2026. Itens marcados "(aberto)" foram abertos nesta sessão (texto integral ou página do registro). Tudo sobre 2026 vem de páginas abertas hoje, nenhum dado vem de memória.

## Protocolo de busca

Serviço, data (28/11/2026), consulta, resultado. "Relevantes" = tratam de Janones, do canal ou do segundo turno de 2026.

| Serviço | Consulta | Resultado |
|---|---|---|
| OpenAlex (desde 2022-01-01) | `Janones` | 372 hits; ~8 relevantes (ver seção 2) |
| OpenAlex (desde 2022-01-01) | `janonismo` | 19 hits; 5 relevantes |
| OpenAlex (desde 2022-01-01) | `Exército do Lula` | 5.174 hits (ruído); 3 relevantes: Conversation (Péricles Andrade), dataset LABHDUFBA, "Lula venceu e Flávio fugiu" (sem DOI, não aberto) |
| OpenAlex | `guerrilha digital Lula` | 454; 1 relevante (Almeida et al.) |
| OpenAlex | `canal WhatsApp eleições 2026` | 334; 1 relevante (LABHDUFBA) |
| OpenAlex | `WhatsApp Channels political` | 29.317; 3 relevantes (WhaTools, López-Carrión, Tirado/Alonso-Muñoz) |
| OpenAlex | `WhatsApp channels election Brazil` | 2.056; 0 sobre canais (só grupos/desinformação 2018–2022) |
| OpenAlex (desde 2026-10-01) | `Janones` / `Exército do Lula` / `janonismo` / `canal WhatsApp Lula segundo turno 2026` | 10 / 78 / 0 / 5 hits; relevantes: Fox (Zenodo), Pessini Sobreira (Zenodo), Mocquet (OpenEdition), Andrade (Conversation), LABHDUFBA, Mia (Survival, só tangencial) |
| Crossref (desde 2022) | `Janones`, `janonismo`, `Exército do Lula`, `WhatsApp channels political` | 69 / 1 / 844.508 / 271.628 hits; nada além do que o OpenAlex já trouxe |
| arXiv | `Janones`, `janonismo`, `Exército do Lula`, `WhatsApp channels political` | 0 resultados nas quatro |
| OSF Preprints (título) | mesmas quatro | 0 resultados nas quatro |
| Semantic Scholar | mesmas quatro | sem resposta utilizável (limite de taxa/erro); não conta como busca vazia |
| SciELO Search (HTML) | quatro consultas | extração falhou (sem resultados parseáveis); não conta como busca vazia. SciELO Preprints indexado via OpenAlex: nada sobre o tema |
| SSRN / ResearchGate | só via OpenAlex/WebSearch | nada específico encontrado; não consultei os sites diretamente |
| WebSearch (várias) | "Exército do Lula ... pesquisa estudo universidade", "Janones WhatsApp channel ... Economist OR BBC OR Reuters", "The Economist Lula Janones WhatsApp", NetLab/FGV/Quaest/AtlasIntel, "quem segue canal ... perfil seguidores", "BBC News Brasil Janones ... especialistas", "Janones 2022 guerrilha digital ..." | achados nas seções abaixo |
| Daily Journal MCP `search_news` | "Exército do Lula Janones estudo", "Janones canal WhatsApp virada segundo turno" | inútil: devolveu só as 8 notícias mais recentes, sem relação (a busca não filtrou). Não conta como cobertura |

Limitações do protocolo: os sites NetLab, FGV ECMI, Monitor do Debate (USP), InternetLab, Aláfia, DFRLab, ITS Rio, IESP-UERJ, CESOP, Cebrap, AtlasIntel, Palver não foram abertos diretamente, só aparecem via WebSearch. "Nada encontrado" para eles significa "não apareceu nas buscas", não "não existe".

---

## 1. O que foi publicado sobre o canal "Exército do Lula" e a virada (Out–Nov 2026)

### Takeaway
Há cinco materiais de pesquisa sobre 2026, todos descritivos. Nenhum estima efeito causal do canal sobre votos. Três deles dão números sobre o canal (LABHDUFBA, TSE, Marioto) e um dá números eleitorais agregados (Pessini Sobreira). Os dois que medem algo sobre voto (Pessini; Quaest) falam de comparecimento, não de persuasão.

### Itens (todos abertos)

**1.1 LABHDUFBA — relatório técnico-científico (relatório de laboratório, dataset + 4 PDFs; sem revisão por pares)**
- Referência: NASCIMENTO, Leonardo; BRASIL, Eric; SODRÉ ANDRADE, Ricardo; CESARINO, Letícia; KALIL, Isabela; BARRETO, Tarssio; BELAS, Lídia. *Ativismo digital, coordenação de engajamento e imaginários algorítmicos no canal de WhatsApp EXÉRCITO DO LULA (5–25 de outubro de 2026): dados e relatórios*. LABHDUFBA/UFBA, v1.1, 02/11/2026. DOI 10.5281/zenodo.23883858 (conceito), versão 10.5281/zenodo.23890548. [Zenodo](https://zenodo.org/records/23883858); [GitHub](https://github.com/LABHDUFBA/exercito-do-lula) (dados CC BY 4.0, JSONL com 1.382 registros, CSV de codificação, 232 mídias); PDF pt-BR lido em [raw GitHub](https://raw.githubusercontent.com/LABHDUFBA/exercito-do-lula/main/relatorios/exercito_lula_relatorio_ptbr.pdf).
- Dados e método: snapshot de 29/10/2026 de backup local do canal público; 1.278 posts na janela 5–25/10; 1.018 unidades codificadas (856 texto, 138 áudio, 24 vídeo; 16–25/10) por tipologia de funções de coordenação. Codificação inicial por GPT-5.6 Sol sob protocolo fechado; validação humana por dupla codificação cega de 105 unidades: concordância 64,1% e kappa de Cohen 0,577 na função principal; marcadores binários: militarização κ=0,783, urgência κ=0,826, prova social κ=0,526, imaginário algorítmico κ=0,679. Divergências não adjudicadas.
- Achados quantitativos: 17 e 18/10 concentram 743 posts (58,1%); 206 unidades (20,2%) são instruções de coordenação, 170 (16,7%) mobilizações; urgência em 247 (24,3%), militarização em 211 (20,7%), prova social em 157 (15,4%), imaginário algorítmico em 44 (4,3%); 91 de 115 URLs (79,1%) levam ao Instagram; ações pedidas: compartilhar 84, hashtag 70, assistir 60, seguir/entrar 43, curtir 27, encaminhar 22, comentar 18, evento de rua 12, votar 5. Soma de `forwards_count` na janela: 16.870.308, tratada como "indicador descritivo de circulação atribuída, não medida de ritmo diário, audiência ou alcance". Inscritos citados da imprensa (CartaCapital, BNews, BBC Brasil): ~3,5 mi (11/10), 5 mi (17/10), 6 mi (20/10), 7 mi (21/10), 10 mi (23/10), ~10,8 mi no fim.
- O que NÃO estabelece (dito pelos próprios autores): "O corpus comprova a coordenação explícita de engajamento por participantes humanos, mas não permite inferir alcance efetivo, conversão eleitoral, automatização ou identidades dos participantes." Não mede audiência nem recepção (canal só registra posts do emissor). A fonte é o canal público; a codificação foi assistida por LLM.
- Tipo: relatório de laboratório universitário, sem peer review.

**1.2 Pessini Sobreira — "O susto que mobilizou" (análise de dados independente; sem peer review)**
- Referência: SOBREIRA, Daniel Pessini. *O susto que mobilizou*. Blog "Margem — Análises políticas com dados", 27/10/2026; cópia PDF em Zenodo DOI 10.5281/zenodo.23840019 (registro 23840018), CC BY 4.0. [PDF aberto](https://zenodo.org/records/23840018); versão online de referência (https://agregador-pesquisas-eleitorais.vercel.app/mobilizacao) devolveu HTTP 402 e não foi aberta. A afiliação acadêmica do autor não consta nas páginas abertas: tratar como analista independente.
- Dados e método: votação por seção do TSE 2022 e 2026 (442.458 seções de 5.547 municípios com mesmo código e local), diferença em diferenças 2026 × 2022; inclinação dentro do município com efeito fixo de município e erro-padrão agrupado; 4.421 eventos pró-Lula do Bora Lula (5–24/10, 979 municípios) com pareamento (5 municípios sem eventos mais parecidos por município com evento, bootstrap de 2.000) e regressão com efeito fixo de estado; linha do tempo do canal a partir da Informação Técnica 001/2026 do TSE. Hipóteses e previsões declaradas como escritas antes dos testes.
- Achados: comparecimento subiu +1,92 p.p. entre os turnos de 2026 contra +0,35 p.p. em 2022, +1,57 p.p. acima do padrão, "algo como 2,5 milhões de eleitores a mais". Aumento entre 1,2 e 2,1 p.p. do décimo mais favorável a Flávio ao mais favorável a Lula (em 2022 a inclinação era oposta); coeficiente +0,22 p.p. por desvio-padrão (EP 0,01) com controles. Dentro do município, seções onde o comparecimento mais subiu deram 53 votos (±1,3, IC 95%) a Lula e 35 (±2,1) a Flávio por 100 eleitores a mais (2022: 52 e 38). Canal: ~55 mil seguidores na manhã de 5/10, 0,5 mi às 7h19 de 6/10, 1 mi às 15h55, 1,5 mi à meia-noite de 7/10, 3,3 mi em 11/10, ou seja, antes do vídeo de Lula pedindo adesão (7/10), segundo o TSE e a imprensa. Convite do canal reencaminhado 344 mil vezes. Eventos de rua: cidades com eventos tiveram +0,33 p.p. de comparecimento (IC 95% +0,07 a +0,71) e +0,27 p.p. acima de 2022 (+0,09 a +0,49) contra comparáveis; "virada" −0,07 p.p. (−0,39 a +0,25), ou seja, indistinguível de zero; a regressão dá +0,72 virada, mas não resiste ao pareamento. Pesquisas: média de Lula nos válidos entre 47,5% e 48% até 12/10, ~49% entre 13 e 17/10, ou seja, depois do salto do canal.
- Conclusão do autor: o efeito no resultado "passou mais pelo comparecimento, que rendeu algo da ordem de 2 a 2,5 milhões de votos líquidos a Lula, do que pela conversão de eleitores de Flávio, que os dados de rua não mostram". Referências a "análise da vitória" (ausentes de 3,0 mi para Lula e 0,6 mi para Flávio) e "análise sobre o que as pesquisas e os mercados não viram" (outras peças do mesmo autor, não abertas).
- Limites que o autor reconhece: estimativa ecológica (King 1997), descreve seções, não pessoas; eventos não aleatórios, pareamento só controla observáveis; teste da chuva "pendente"; transporte gratuito e clima não medidos; poucas ondas de pesquisa. O canal em si não entra como tratamento: não há variável que meça exposição ao canal por seção. Portanto o estudo estima mobilização geral e rua, não o efeito do canal. A associação temporal (canal antes das pesquisas) não é identificação causal.
- Tipo: análise de dados independente, não revisada por pares, mas com pré-registro informal das previsões e dados/código declarados no texto (`hipotese1_analise.py`).

**1.3 Marioto (CEVIPOF/Sciences Po e INCT ReDem) — análise de 6.017 posts oficiais**
- Referência: MARIOTO, Djiovanni Jonas França. *An army on WhatsApp: Janonismo and Lula's runoff comeback*. CEVIPOF/Sciences Po, 06/11/2026 ([abertos](https://www.sciencespo.fr/cevipof/en/news/an-army-on-whats-app-janonismo-and-lula-s-runoff-comeback/); resumo em [ReDem, 02/11/2026](https://redem.tec.br/an-army-on-whatsapp-janonismo-and-lulas-runoff-comeback/)). Versão em português: Marioto, "A revolução da linguagem no segundo turno das eleições de 2026", [The Conversation Brasil, 09/11/2026](https://theconversation.com/a-revolucao-da-linguagem-no-segundo-turno-das-eleicoes-de-2026-295835). Autor: doutor em Ciência Política (UFPR), pós-doutorando visitante no CEVIPOF com bolsa CNPq, coordena o LaRED/INCT ReDem. Publicado primeiro em "Conference" (Sciences Po). Não localizei a página-fonte do ReDem com o "texto completo" além do resumo.
- Dados e método: texto e engajamento de 6.017 posts das contas oficiais de Lula e de Flávio em X, Instagram, Facebook, YouTube e TikTok, 16/08 a 24 ou 25/10/2026 (o Conversation diz 24/10, o CEVIPOF 25/10); análise descritiva de ritmo, conteúdo e linguagem.
- Achados: canal 3,3 mi (12/10) para 10 mi (23/10); "Exército do Lula" aparece nas contas de Lula só em 16/10 e atinge o pico em 22/10 (live Lula-Janones), em menos de 2% das publicações dos nove dias finais; Lula de ~28 para ~80 posts/dia nos nove dias finais; retuítes de ~1 em 10 para quase metade; menções à obra do governo de 11,5% para 3,1%; menções a Flávio de 4,7% para 20,6%; chamados para atos e porta a porta de 6% para 11%; expressões sobre "virar voto" em 24 de 717 posts; "famílias brasileiras" de 3% para 0,3%. Instagram "não mostra efeito do exército"; no YouTube, o canal de Lula ganhou ~580 mil inscritos em 22/10 e 660 mil em 23/10, contra ~7,6 mil/dia antes (o resumo do ReDem; no texto do CEVIPOF não conferi esse trecho).
- O que NÃO estabelece: os próprios textos dizem que os dados "não medem voto nem alcançam o canal de WhatsApp, fechado à observação pública" e que as mudanças são "sinais de um novo modelo de campanha, e não prova de influência". Sem comparação contrafactual.
- Tipo: análise acadêmica curta (artigo de divulgação/working analysis), sem peer review.

**1.4 TSE — Informação Técnica n. 001/2026 – AEED/TSE (documento oficial, não acadêmico)**
- Referência: TRIBUNAL SUPERIOR ELEITORAL, Assessoria Especial de Enfrentamento à Desinformação. Informação Técnica n. 001/2026, Petição Cível 0602791-73.2026.6.00.0000, assinada por Frederico Franco Alvim, out/2026 (consulta em fontes abertas em 11/10/2026). [PDF no Poder360](https://static.poder360.com.br/uploads/2026/10/area-tecnica-relatorio-janones-exercito-lula.pdf), 21 páginas (aberto).
- Método: leitura qualitativa de mensagens públicas de 2 a 11/10/2026 do canal no WhatsApp e do canal "Tropa do Lula" no Telegram, sem acesso privilegiado a dados da plataforma.
- Achados: não localizou, nesse período, as afirmações apontadas como falsas nos autos; registra "estrutura de orientações centralizadas e sincronizadas", "linguagem polarizadora" e "elevada audiência potencial, volumes expressivos de encaminhamento em publicações isoladas". Nada sobre efeito eleitoral. A [Lupa](https://www.agencialupa.org/jornalismo/2026/10/12/canal-exercito-do-lula-tem-desinformacao-lupa-analisou-mais-de-700-mensagens-enviadas-por-janones/) (aberta) leu 721 mensagens de 5 a 12/10 e também não achou desinformação do tipo contestado (checagem jornalística, 12/10/2026).

**1.5 Quaest / Felipe Nunes (pesquisa de opinião; artigo no site da Quaest relatado pela imprensa)**
- Fonte lida: [Transmissão Política, 30/10/2026](https://transmissaopolitica.com.br/politica-nacional/2026/10/30/quaest-arrancada-lula-segundo-turno/) (relato de segunda mão; não abri o artigo original da Quaest). Nunes disse que a mobilização "surpreendeu os modelos de pesquisa"; abstenção de 21,08% para 19,22% (menor desde 2006, segundo ele); modelo de eleitores prováveis não antecipou; "medo" do retorno dos Bolsonaro 45% contra 42% de medo da continuidade de Lula (antes do 1º turno: 43% vs 40%, invertido). A Quaest "iniciou um estudo pós-eleitoral". Não cita o canal. Não encontrei o estudo pós-eleitoral publicado.

**1.6 Outros materiais encontrados (abertos), de valor baixo para inferência causal**
- Fox, Clemente. *JANONES EL NUEVO TROTSKY DIGITAL*. Revista Diálogos de Filosofía Estromática, 27/10/2026, Zenodo DOI 10.5281/zenodo.23684667 ([aberto](https://zenodo.org/records/23684666)). Ensaio sem dados; o resumo afirma que a vitória "se inscribe en la guerra híbrida entre Estados Unidos y China". Não usar como evidência.
- Andrade, Péricles (UFS). *Política na era digital: Exército do Lula e Tropa do Flávio*. The Conversation Brasil, 25/10/2026, DOI 10.64628/ade.uxu3yc7qy ([aberto](https://theconversation.com/politica-na-era-digital-exercito-do-lula-e-tropa-do-flavio-295120)). Ensaio de opinião acadêmica, sem dados; descreve o canal do PL ("Tropa do Flávio"), atribuído a Gustavo Gayer com participação de Nikolas Ferreira.
- Toret, Javier; Guerrero, Rocío. *El Ejército de Lula. Tecnopolítica a la altura de los tiempos*. El Salto, 27/10/2026 (atualizado 30/10) ([aberto, só a abertura](https://www.elsaltodiario.com/atenea_cyborg/ejercito-lula-tecnopolitica)). Ensaio de análise política, não revisado por pares; apresenta o canal como causa da "remontada" ("no se entiende sin..."), sem teste empírico nos trechos que li.
- Mocquet, Bertrand. *Janonisme : agir sur les algorithmes qui orientent notre attention*. OpenEdition, 08/11/2026, DOI 10.58079/172yg — **não aberto** (parede Anubis), só metadados do OpenAlex.
- Mia, Irene. *Lula's Crucial Victory*. Survival (IISS), 02/11/2026, DOI 10.1080/00396338.2026.2757980: só o resumo via OpenAlex (aberto); diz que a virada mostrou "new tools and strategies for effective digital and grassroots engagement, some borrowed from the far-right populist toolbox". Análise de política externa, sem dados sobre o canal.
- Juns, Gabi. *Folks, urgent: why Lula's 10-million-strong WhatsApp army can't be copied*. Substack, 29/10/2026 ([aberto](https://gabijuns.substack.com/p/folks-urgent-why-lulas-10-million)). Relato em primeira pessoa de integrante do canal, sem dados. Cita que NetLab/UFRJ e outros apontaram sinais de tratamento desigual da Meta (ver seção 5), mas não deu link.

### Inferências
- O que existe mede, no máximo: (a) o que o canal publicou e como cresceu (1.1, 1.4); (b) como o comparecimento mudou por seção (1.2); (c) como as contas oficiais mudaram (1.3). Nenhum liga exposição ao canal a voto individual ou agregado.
- O candidato mais útil para um estudo posterior é o painel de seções de 1.2: dá o contrafactual de 2022 e as inclinações, mas não tem variável de exposição ao canal.
- Cronologia: o canal passou de ~55 mil para 1 milhão em 33 horas (5–6/10) antes de a média de pesquisas mexer (Pessini, a partir de dados do TSE e da imprensa). A sequência é compatível com várias explicações (susto do 1º turno, debates, medidas de governo), e nenhum dos textos separa isso.

### Gaps
- Nenhum preprint em SciELO Preprints, SSRN, OSF ou arXiv sobre o canal foi encontrado (SSRN e ResearchGate não foram consultados diretamente).
- Estudo pós-eleitoral da Quaest, relatórios NetLab/FGV ECMI/Monitor do Debate/InternetLab/Aláfia/DFRLab/AtlasIntel/Palver sobre o canal: não apareceram nas buscas; os sites não foram abertos.
- "Lula venceu e Flávio fugiu" (Valerio Aracry, 06/11/2026, OpenAlex "other", sem DOI): não aberto.
- Pessini: as peças "análise da vitória" e "o que as pesquisas e os mercados não viram" não foram abertas.

---

## 2. Literatura pré-2026 sobre Janones (2022, "janonismo cultural")

### Takeaway
A literatura são trabalhos qualitativos ou de análise de conteúdo/texto (um TCC de graduação, um artigo de periódico e ensaios), sem nenhuma estimativa de efeito eleitoral. Os autores que tocam na pergunta dizem expressamente que não dá para afirmar efeito.

### Itens abertos
**2.1 Almeida, Ferreira, Dias, Brito Filho — "Copiando o inimigo" (peer-reviewed, Conexão Política/UFPI)**
- Referência: ALMEIDA, Helga de; FERREIRA, Maria Alice Silveira; DIAS, Mário Sérgio Araújo; BRITO FILHO, Raimundo Cardoso de. *Copiando o inimigo: como o janonismo cultural replicou as estratégias da extrema-direita para fazer a campanha de Lula*. Conexão Política, v. 13, n. 2, p. 288–317. DOI 10.26694/2317-3254.rcp.v13i2.6787. [OJS](https://periodicos.ufpi.br/index.php/conexaopolitica/article/view/6787) (resumo aberto; página de artigo, PDF integral não lido). Atenção a metadados conflitantes: o OpenAlex lista "Helga do Nascimento de Almeida, Raimundo Cardoso de Brito Filho" e data 2025-09-01; o OJS lista quatro autores, "issued 2024-07-28", modificado em 2026-06-15. Usar a página do OJS.
- Método (do resumo): análise de sentimentos e modelagem de tópicos sobre o ecossistema de Janones em 2022, centrado no Telegram, mais análise qualitativa com as cinco funções do populismo digital de Cesarino (2020). Não consegui ver tamanho do corpus.
- Achado: Janones como "vanguarda digital", Telegram como "centro de comando"; combinação de apelos afetivos, linguagem memética e astroturfing. A página não traz estimativa de efeito sobre votos; é descrição de estratégia. Crítica metodológica de ética: o resumo usa "astroturfing" de forma descritiva; não há avaliação de dano.

**2.2 Irala — TCC USP (2024)**
- Referência: IRALA, Bruna Henriques; orientador Rodrigo Pelegrini Ratier. *"Janonismo cultural" na eleição de 2022: a atuação de André Janones a partir dos mecanismos do populismo digital*. TCC em Jornalismo, ECA-USP, 2024. DOI 10.11606/003231503; [PDF aberto](https://bdta.abcd.usp.br/directbitstream/d9710c9e-db91-4628-a7ca-8b5779e2dbc8/tc5299-Bruna-Irala-Janonismo.pdf). Trabalho de graduação, não revisado por pares.
- Dados: 481 tweets de Janones, de 04/08 a 31/10/2022 (ExportData.io), análise de conteúdo (Bardin) e as cinco funções de Cesarino. 220 tweets no 1º turno (57 dias, ~4/dia) e 262 no 2º (28 dias, ~9/dia); engajamento (retuítes, curtidas, citações, respostas) maior no 2º turno; 4 tweets do 1º turno com engajamento acima de 60.000 (soma das métricas).
- Efeito: o resumo diz "Longe de determinar se a atuação do deputado surtiu efeito no resultado do pleito" e conclui que Janones "conseguiu desestabilizar as estruturas da máquina bolsonarista"; no corpo, "não é possível afirmar se Janones teve algum efeito nos votos que Lula recebeu". A conclusão sobre "desestabilizar" não vem de teste.

### Itens só vistos em metadados (OpenAlex) — não abertos
- CORRÊA, Elizabeth Saad. *Populismo digital e "Janonismo Cultural": um olhar exploratório*. 2023 (sem DOI).
- MELO, Gabriela Pereira; POZOBON, Rejane de Oliveira. *O discurso digital dos políticos-influenciadores André Janones e Nikolas Ferreira na plataforma X sobre o atentado a Donald Trump*. Rev. Z Mais, v.13 n.2, 2024, DOI 10.17058/rzm.v13i2.19720; e *Polarização afetiva e ciberviolência no discurso digital de políticos-influenciadores brasileiros*, 2025, DOI 10.24137/raeic.12.23.8.
- CASTRO, Vanessa Marques. *Espetacularização da política: estratégias de posicionamento digital de Janones e Nikolas*. Resumo de congresso, 2025, DOI 10.5281/zenodo.17905580.
- Matos, Nicole Silva (UFS), trabalho sobre o estilo combativo de Janones no X no 2º turno de 2022 (apareceu na WebSearch; PDF em ri.ufs.br/bitstream/riufs/22915/2/Nicole_Silva_Matos.pdf; não aberto). Citado como existente, sem números.
- Livro de Janones, *Janonismo cultural: o uso das redes sociais e a batalha pela democracia no Brasil* (2023), e resenha em *Rasiliana* por Mário Jorge de Paiva: só vistos na WebSearch, não abertos.
- BARBABELA, Eduardo; FERES JÚNIOR, João; MACHADO, Marcela. *Elections Without Boundaries: The Use of Facebook in the 2022 Brazilian Presidential Elections*. Springer, 2024, DOI 10.1007/978-3-031-66978-1_4 (contexto geral de campanha digital 2022, não abri; não sei se trata de Janones).
- Imprensa 2022 sobre o "exército" de ~110 mil no Telegram (Metrópoles, Istoé Dinheiro, Gazeta do Povo): vistos só nos títulos da WebSearch. O número 110 mil aparece também em Marioto (aberto): "Em 2022, ... montava um 'exército' de cerca de 110 mil pessoas no Telegram".

### Inferências
- Para 2022 não há estudo de rede/engajamento com medida de efeito eleitoral. O mais próximo de dados numéricos é Irala (contagem de tweets e engajamento de um corpus de 481). Nenhum faz análise de rede.
- Crítica ética e metodológica explícita: apenas indireta (Almeida et al. usam "astroturfing"; Viktor Chagas, citado na Al Jazeera aberta, fala em "content of questionable origin" e "negative campaigning"). Não encontrei texto acadêmico dedicado a criticar a ética do janonismo.

### Gaps
- Textos integrais de Corrêa, Melo & Pozobon, Castro, Matos, e o livro de Janones não foram abertos. Não verifiquei o tamanho do corpus de Almeida et al.

---

## 3. Composição da audiência: quem segue o canal?

### Takeaway
Não encontrei nenhuma medição da composição da audiência do canal (decididos vs indecisos), nem pesquisa de opinião que pergunte quem seguia. Só há evidência indireta sobre o desenho do canal e sobre quem se mobilizou.

### Cited Findings
- O corpus LABHDUFBA não permite reconstituir quem recebe: "o corpus registra exclusivamente os posts emitidos pelo canal... não permitem reconstituir a recepção" — [Zenodo/relatório](https://zenodo.org/records/23883858)
- Janones pediu aos seguidores que procurassem indecisos e abstencionistas; os convites diziam para enviar "pra quem você conhece e que sabe que vota nele" (isto é, recrutava-se entre quem já vota em Lula) — [Marioto/ReDem](https://redem.tec.br/an-army-on-whatsapp-janonismo-and-lulas-runoff-comeback/); [LABHDUFBA, seção Recrutamento](https://github.com/LABHDUFBA/exercito-do-lula)
- Instrução dos convites do canal (22–23/10): "mobilizando todo mundo que vota nele em um canal no WhatsApp" — mesma fonte LABHDUFBA. Isto sugere desenho de mobilização de base, não de persuasão de opositores.
- Seções onde o comparecimento mais subiu deram 53 votos a Lula e 35 a Flávio por 100 eleitores a mais, proporção igual à de 2022 — [Pessini Sobreira](https://zenodo.org/records/23840018). Mostra que o eleitor a mais não foi atípico, não mede a audiência do canal.
- Quaest (21/10): entre quem declarou não ter votado no 1º turno ou ter votado em branco/nulo, 40% Lula e 36% Flávio — relatado em resultado de busca (WebSearch, Terra e Jornal Razão; não abri) — referência a conferir.
- Pesquisa Quaest de 30/10 relata que as pesquisas já mostravam maior disposição entre jovens, baixa renda e favoráveis a Lula — [Transmissão Política](https://transmissaopolitica.com.br/politica-nacional/2026/10/30/quaest-arrancada-lula-segundo-turno/)
- Observações de integrantes e analistas, sem dados: Maruci (CEBRAP) diz que a mobilização foi "of approximately 10 million people", muitos jovens; Terra relata fala de Adriane Buarque de Holanda (ESPM) sobre jovens mobilizando familiares mais velhos — [Open Magazine](https://openthemagazine.com/world/andr%C3%A9-janones-online-campaign-strategy-that-helped-lula-win-can-be-replicated-elsewhere-says-analyst), [Terra](https://www.terra.com.br/noticias/eleicoes/heroi-do-pt-e-fez-a-diferenca-o-que-especialistas-dizem-sobre-atuacao-de-janones-na-vitoria-de-lula,4ba869417d9181c921e37def59ac06dcwv1ffh71.html). Opinião de especialistas, sem medição.

### Inferências
- Um canal em que o seguidor precisa entrar voluntariamente e que recruta "quem vota nele" tende a ter audiência já favorável a Lula. A leitura mais segura é "mobiliza", não "persuade". Isso é inferência minha, não resultado publicado.

### Gaps
- Nenhuma pesquisa de survey sobre seguidores do canal; nenhum dado de perfil dos inscritos (o WhatsApp não os expõe). Pesquisas Datafolha/AtlasIntel/Genial sobre o canal: a busca não achou.

---

## 4. WhatsApp Channels como ferramenta política (mundo)

### Takeaway
Existe literatura recente e escassa, toda descritiva e sobre comunicação institucional, não sobre efeito eleitoral. Nada mede persuasão eleitoral por canais.

### Cited Findings
- López-Carrión, Alberto E. (Salamanca). *WhatsApp as a government communication tool: the case of the Spanish Government's new official channel*. Observatorio (OBS*), 2026, DOI 10.15847/OBS20262874: análise de conteúdo de 281 posts em cinco meses (a partir de março de 2025), ~2 posts/dia — [aberto](https://doi.org/10.15847/obs20262874)
- WhaTools (procom-dev). *Political party WhatsApp channels: an open dataset of parties' WhatsApp presence across Europe*. Zenodo, v0.1.1, 31/08/2026, DOI 10.5281/zenodo.22206853: contagens públicas de seguidores de canais de partidos europeus — [aberto](https://zenodo.org/records/22206853). Dataset, não estudo.
- Tirado García, Alejandra; Alonso-Muñoz, Laura. *Dissemination strategy of Spanish fact-checking agencies on their 'WhatsApp' channels*. 2024, DOI 10.62008/ixc/14/02estrat — só metadados (OpenAlex), não aberto.
- Marioto relata que, "within days", grupos de esquerda na França, Espanha e Argentina lançaram canais inspirados no de Lula — [ReDem](https://redem.tec.br/an-army-on-whatsapp-janonismo-and-lulas-runoff-comeback/); não é estudo de efeito.
- Livro *WhatsApp in the World: Disinformation, Encryption, and Extreme Speech* (Udupa, Wasserman et al., NYU Press, 2025, DOI 10.18574/nyu/9781479833306.001.0001): visto só nos metadados; trata de WhatsApp em geral, não de Canais.

### Gaps
- Nenhum estudo que estime efeito eleitoral de WhatsApp Channels foi encontrado. A literatura de WhatsApp Brasil 2018–2022 (grupos e desinformação) existe, mas não é sobre Canais e não foi revisada aqui.

---

## 5. Imprensa internacional que atribui a virada a Janones: de onde vêm as afirmações

### Takeaway
As peças que consegui abrir (AFP/France24, Al Jazeera) atribuem o crédito a Janones com base em duas coisas: o discurso de Lula chamando-o de "general" e opiniões de especialistas sem medição. As próprias peças dizem que o efeito não é demonstrado. Não encontrei The Economist nem BBC (inglês) em nenhuma busca.

### Cited Findings
- AFP/France 24, 26/10/2026: "the brains behind the online campaign that ensured his stunning comeback"; canal de 60.000 para quase 11 milhões entre 4 e 25/10; Lula: "He played an exponential role in this campaign in lifting the morale of our troops". Base da atribuição: fala de Lula, números de inscritos e depoimentos de eleitores. Sem dados de voto — [France 24](https://www.france24.com/en/live-news/20261026-brazilian-lawmaker-andre-janones-lula-s-social-media-general)
- Al Jazeera (Tamara Khandaker), 27/10/2026: Janones "widely credited" mas "It is difficult to establish whether Janones's digital army actually delivered votes"; Pagliarini (LSU): "I am not sure there is a way to empirically connect the group to the outcome"; Chagas (UFF): "difficult to imagine the outcome we achieved without Lula's Army" (opinião). Fonte do crédito: Lula e especialistas — [Al Jazeera](https://www.aljazeera.com/news/2026/10/27/the-whatsapp-general-behind-lulas-election-comeback-in-brazil)
- Terra (26/10/2026): João Ricardo Matta (FGV, doutor em marketing): "Essa eleição, para mim, foi vencida pelo Janones"; Adriane Buarque de Holanda (ESPM): "fez a diferença". Opiniões sem dados — [Terra](https://www.terra.com.br/noticias/eleicoes/heroi-do-pt-e-fez-a-diferenca-o-que-especialistas-dizem-sobre-atuacao-de-janones-na-vitoria-de-lula,4ba869417d9181c921e37def59ac06dcwv1ffh71.html)
- Open Magazine (Índia), 05/11/2026: entrevista com Hannah Maruci (CEBRAP): "Janones did not win the elections on his own"; mobilização "was not exclusively digital" — [Open](https://openthemagazine.com/world/andr%C3%A9-janones-online-campaign-strategy-that-helped-lula-win-can-be-replicated-elsewhere-says-analyst)
- Ranking dos Políticos (organização de monitoramento), 26/10/2026: abstenção de 21,08% para 19,22% e comparecimento de 78,92% para 80,78%; Flávio +3,7 mi entre turnos; resultado Lula 64.256.232 (51,79%) vs Flávio 59.826.041 (48,21%); afirma que os "10,4 milhões de votos a mais do petista não se explicam sem esse eleitor" (o abstêmio). Não atribui diretamente ao canal — [Ranking](https://ranking.org.br/en/articles/resultado-segundo-turno-2026-lula-reeleito)
- Contradição: Al Jazeera diz canal com "about 60,000 followers" após o 1º turno (AFP idem); a Pessini/TSE diz ~55 mil na manhã de 5/10 e o relatório LABHDUFBA diz que o canal foi criado em 14/04/2026 (AFP: abril; Folha/Tvsim via busca: 15/04). Pequenas discrepâncias de data e contagem entre fontes.

### Não verificado (listar, não afirmar)
- **The Economist:** nenhuma peça encontrada em duas buscas. Não afirmar que existe.
- **BBC News Brasil (26/10/2026)** é citada pelo LABHDUFBA (10,8 mi de inscritos, mensagem "última missão") e **BBC News Mundo** pelo site janonismo.com (Mayra Goulart, UFRJ: redes + trabalho de campo reduziram abstenção e convenceram indecisos): não abri nenhuma das duas. janonismo.com e Perfil/Nuso/Archynewsy também não foram abertos; janonismo.com parece site de divulgação sobre o fenômeno, com alegação não verificada de ligação com o PSOE, segundo a própria busca.
- NetLab/UFRJ sobre Meta no 1º turno ("Meta cobrou até 43% mais de Lula que de Flávio", SBT News; Agência Pública sobre 1.069 anúncios em dólar): vistos só em resultados de busca, não abertos; o NetLab disse que ainda não havia conclusão para o 2º turno. Relevância: se a Meta tratou campanhas de forma desigual, canais fechados (WhatsApp) seriam canal alternativo; isso é hipótese, não achado.
- Citados na LABHDUFBA, não abertos: parecer técnico de InternetLab, Aláfia Lab, Artigo 19 e Conectas (2026) sobre canais de WhatsApp e comportamento inautêntico coordenado (afirma que mensagens padronizadas e hashtags compartilhadas "não demonstram, isoladamente, inautenticidade"), e Mobile Time/Opinion Box 2026 (WhatsApp em ~98% dos smartphones).

### Inferências
- Quase tudo que "credita" Janones na imprensa vem de uma de três fontes: o discurso de Lula, a contagem de inscritos e a opinião de especialistas. Nenhuma peça aberta apresenta estimativa de efeito sobre voto.

### Gaps
- Economist, BBC (inglês) e outros veículos internacionais do período 25/10–28/11 não encontrados; a busca em WebSearch é US-only e extensa não garante cobertura.

---

## Resumo para o estudo estatístico posterior

Não publicado (nas buscas feitas): nenhuma estimativa causal do efeito do canal ou de Janones sobre voto, nem em 2022 nem em 2026; nenhuma medição da audiência do canal; nenhum estudo sobre persuasão por WhatsApp Channels.

Disponível para construir sobre:
1. Dados abertos do canal (1.382 registros, JSONL/CSV, CC BY 4.0): https://github.com/LABHDUFBA/exercito-do-lula. `forwards_count` e `view_count` são contadores de snapshot, não alcance.
2. Painel de seções TSE 2022 × 2026 e o desenho de diferença em diferenças de Pessini (código `hipotese1_analise.py` citado no texto; não confirmei que está publicado). Estima +1,57 p.p. de comparecimento acima de 2022.
3. Série de crescimento do canal (55 mil em 5/10 → 10,9 mi), a partir do TSE e da imprensa, com ressalvas de fonte.
4. Posts oficiais de Lula e Flávio (6.017) usados por Marioto; não localizei a base pública.

Principais riscos de identificação para o estudo: o canal e outros choques coincidem no tempo (susto do 1º turno, debates de 18/10, medidas como o fim da escala 6×1 noticiado por Ranking, atos de rua); exposição ao canal não é observável por seção; o comparecimento maior aparece também sem o canal na análise 2022 vs 2026; a Quaest registrou inversão do medo (de 43/40 para 42/45), uma explicação concorrente.

---

# Segunda rodada de busca (28/11/2026)

Mesmas regras: só cito o que abri; o resto vai em "não verificado". "(aberto)" = abri a página ou o PDF nesta rodada. Esta seção corrige e acrescenta à primeira; onde houver conflito, vale esta.

## Protocolo atualizado (serviços repetidos ou que antes falharam)

| Serviço | Consulta | Resultado | Leitura |
|---|---|---|---|
| Zenodo API, frase entre aspas, mais recente primeiro | `"Janones"` | 3 hits: Pessini Sobreira (23840019), Fox (23684667), Castro (17905581) | vazio confiável além desses 3 |
| Zenodo API | `"Exército do Lula"` e `"Exercito do Lula"` | 1 hit cada: LABHDUFBA (23890548) | idem |
| Zenodo API | `janonismo` | 0 | idem |
| Zenodo API | `"segundo turno" 2026 Lula WhatsApp` | 262.398 (ruído); achei 5 relatórios da série Pessini Sobreira (23839784, 23839880, 23839958, 23840080, 23840117) e um sobre política externa | a série só aparece com busca ampla; a busca por "Janones" acha só 1 dos 6 |
| Zenodo API | `"WhatsApp Channels" election`, `Lula's Army WhatsApp` | ruído; nenhum item relevante | vazio |
| SciELO Search (search.scielo.org, via `hf`) | `Janones` | 1 hit, sobre agronomia (autora com sobrenome Janones, 2017) | vazio para política |
| SciELO Preprints (preprints.scielo.org, via `hf`) | `Janones`; `Exército do Lula`; `WhatsApp`; `Lula segundo turno`; `canais WhatsApp`; `mobilização digital 2026`; `eleições 2026` | `Janones`: 1 hit irrelevante (Barroso, geometria do discurso). Relevantes por outras consultas: Jabbar (18739) e Rennó e Marques (18150). Nenhum sobre o canal | vazio para o canal; 2 itens vizinhos |
| HAL (API api.archives-ouvertes.fr) | `Janones`; `"Lula" WhatsApp 2026` | 0 e 0. O site hal.science está atrás de Anubis (bloqueado) | o texto do CEVIPOF não está no HAL pelo índice da API |
| Semantic Scholar | 5 consultas com pausa de 6 s; depois 2 com pausas de 20 e 30 s | HTTP 429 em todas | **não consultável sem chave. Não conta como vazio** |
| Google Scholar via `hf` | uma consulta | página "Verifying your request", sem resultados | bloqueado |
| SSRN (WebSearch restrito a ssrn.com) | `Exército do Lula Janones WhatsApp channel Brazil 2026 runoff` | 0 resultados | vazio, mas a busca é fraca (sem filtro de data); o preprint de Carvalho Filho existe no SSRN (confirmado por Crossref, ver seção 4), então o índice do WebSearch não cobre bem o SSRN |
| ResearchGate (WebSearch restrito a researchgate.net) | mesma consulta | só 2022/2025: página de Almeida et al. e literatura de WhatsApp e desinformação; nada de 2026 | vazio para 2026 |
| OpenAlex (já feito na 1ª rodada) | — | repetido só para Redutto/Pílulas de Quant: 0 | vazio |

## 1. Itens novos encontrados na rodada

### 1.1 Série Pessini Sobreira no Zenodo: cinco relatórios que a 1ª rodada não tinha (abertos)

Autor: Daniel Pessini Sobreira. Tipo de todos: análise de dados independente, sem revisão por pares, cópia em PDF de páginas do site "Dá pra Virar" (https://dapravirar.org; agregador em https://agregador-pesquisas-eleitorais.vercel.app, HTTP 402 para mim; o texto de dapravirar.org só abri via cache do Exa). Licença CC BY 4.0. Cada um declara que "a versão online é a de referência".

| Registro | Data | O que abri | Dados e método | Achado quantitativo | O que não estabelece |
|---|---|---|---|---|---|
| "A virada que as pesquisas não viram", DOI 10.5281/zenodo.23839784 | 25/10/2026 | página do registro (descrição); PDF não lido | resultado por município | Lula sai de 2 pontos atrás e vence por 3,6; o voto mudou em 97% dos municípios, mais no Sudeste e onde Flávio era mais forte | não trata do canal pelo resumo |
| "O que deu a vitória a Lula", DOI 10.5281/zenodo.23839880 | 26/10/2026 | registro e PDF | inferência ecológica por seção (497.897 seções), regressões, I de Moran/LISA/Getis-Ord | margem de Lula −2,22 mi no 1º turno para +4,43 mi; brancos e nulos do 1º turno +3,83 mi (3,65 a 3,93 conforme a estimativa); quem não votou no 1º turno +2,43 mi; eleitores de Cury +0,84, Renan +0,05, Caiado −0,49, Zema e outros −0,14; trocas diretas Lula–Flávio +0,09 mi; "6,0 a 6,5 mi" vindo de brancos, nulos e ausentes | estimativa ecológica (grupos de seções, não pessoas); não inclui variável do canal |
| "O que as pesquisas e os mercados não viram", DOI 10.5281/zenodo.23839958 | 27/10/2026 | registro e PDF (grep do trecho do canal) | pesquisas, Polymarket, linha do tempo datada | as 18 últimas pesquisas do 2º turno subestimaram Lula em 5,3 pontos de margem em média (maior erro desde 2006); Polymarket pagava 20% por Lula; no PDF: "Não há medida do tamanho das redes espontâneas nem estudo causal do efeito no voto; o aumento do comparecimento foi pequeno (1,9 ponto) e explica menos da virada que os brancos e nulos" | diz expressamente que não há estudo causal |
| "O susto que mobilizou", DOI 10.5281/zenodo.23840019 | 27/10/2026 | já na 1ª rodada (seção 1.2) | | | |
| "A virada digital", DOI 10.5281/zenodo.23840080 | 27/10/2026 | registro e PDF | 700 reels do Instagram, votação por 442 mil seções, conectividade por município (Anatel), séries de monitoramento | alcance por reel de Lula 3,8 vezes o de Flávio **no dia seguinte ao 1º turno**, antes da mudança de estratégia de 7/10, que "não acrescentou nada a esse salto"; +0,28 ponto de virada por desvio-padrão de eleitores de 16 a 24 anos na seção, dentro do município (+0,20 nas cidades menos conectadas, +0,33 nas mais); nos dias das falhas admitidas pela Meta, \|z\| ≤ 1,3 (sem queda anormal no alcance de Lula); nas pesquisas, os jovens se moveram 4,0 pontos a menos que os de 60+ (EP 3,6) | "Alcance não é voto"; seções jovens podem ser também de periferia; não testa o canal de WhatsApp |
| "O país das bolhas", DOI 10.5281/zenodo.23840117 | 29/10/2026 | só o registro | 92 mil locais de votação, 2018/2022/2026 | "a virada de 2026 atravessou as bolhas"; separação política é sobretudo regional | não trata do canal |

Sobre o canal, o PDF "pesquisas e mercados" repete a cronologia: ~55 mil seguidores na manhã de 5/10 (50 mil no resumo), 0,5 mi às 7h19 e 1 mi às 15h55 de 6/10 (pelo relatório do TSE), 1,5 mi à 0h32 de 7/10, 4,2 a 4,3 mi em 13/10, 5 mi em 17/10, 7 mi em 21/10, 10 mi em 23/10, 10,9 mi no fim. Diz que a PoderData foi de Flávio +5 em 7/10 para +2 em 12/10, "antes de o canal passar de 4 milhões". Isso mostra que parte da mudança nas pesquisas precedeu o grosso do crescimento do canal, mas o canal já tinha 1,5 milhão em 7/10, então a ordem não separa as causas.

### 1.2 SciELO Preprints: dois itens vizinhos (abertos só os resumos)

- **Jabbar, Nader Abdel** (pesquisador independente). *Mobilização entre turnos e composição do Congresso: um contrafactual com dados do TSE para 2026*. SciELO Preprints, DOI 10.1590/SciELOPreprints.18739, postado 06/11/2026, v2 em 09/11/2026; dados no Zenodo 10.5281/zenodo.23936419. Preprint com contrafactual **pré-registrado**, inferência ecológica por município e zona, regra oficial de cadeiras; separa comparecimento de persuasão. Achado (resumo): no efeito conjunto, o comparecimento move cadeiras "dentro do ruído da regra eleitoral"; o arrasto total sobre quem mudou de candidato deixa o efeito abaixo de 10 cadeiras no caso-base; isolado, só o braço de Lula chega a esse limiar. O que não é: não estima efeito do canal nem do voto presidencial; trata do que a mobilização entre turnos faria no Legislativo. Só o resumo (PDF não aberto).
- **Rennó, Lucio; Marques, Larissa Martins**. *Bolsonarismo para além de Bolsonaro: as eleições presidenciais de 2026 e o alinhamento ideológico no Brasil*. SciELO Preprints, postado 21/10/2026 (preprint 18150). Só título e palavras-chave abertos (listagem de busca); não li o resumo nem sei se trata do canal. Tratar como não lido.

## 2. Laboratórios e institutos: páginas abertas (28/11/2026)

Método: `hf --probe` e `hf --text`, leitura da página inicial e, quando havia, da lista de publicações. "Nada de 2026 sobre o canal" quer dizer que o que a página mostrava não continha o tema; não varri arquivos antigos nem sites internos.

| Lab | Página aberta | O que havia de out–nov 2026 | Relevante para o canal ou a virada? |
|---|---|---|---|
| NetLab UFRJ | netlab.eco.ufrj.br e /publicacoes (abertas) | "Observatório das Big Techs: boletins do 2º turno" (24/10, atualizado 27/10; dois PDFs de 24 e 25/10, não abertos): monitoramento de anúncios e recomendação algorítmica nas 48 h antes e 24 h depois do 2º turno; "O preço dos anúncios eleitorais na Meta nas eleições de 2026" (Meta com quase R$ 300 mi em 2026, segundo o TSE, citada na página); "Meta lucra com anúncios irregulares promovidos por redes coordenadas"; "Google veicula anúncios políticos irregulares ... até no dia da eleição"; "Nota técnica: YouTube recomenda vídeos de candidatos"; "Precisamos falar sobre a Meta" (Santini, Salles, Mattos, The Conversation, 12/11/2026) | Não sobre o canal. Os boletins e o texto sobre a Meta tratam de plataformas e anúncios. O texto de 12/11 diz que se multiplicaram "acusações de que as Big Techs, sobretudo a Meta, estariam interferindo" contra a reeleição de Lula e não menciona Janones nas linhas que abri (li só um trecho de 2,5 mil caracteres) |
| FGV Comunicação Rio / ECMI | comunicacao.fgv.br (ecmi.fgv.br redireciona para lá; aberta) | Página inicial com eventos de 2026 (agosto a novembro); nenhum item de out–nov sobre eleição ou canal visível no texto | Não achei. Não abri a seção de publicações |
| InternetLab | internetlab.org.br/pt (aberta) | "98% dos ataques contra candidatas no X seguem no ar após o primeiro turno", "Candidatas são alvo por serem mulheres...", "Papo de IA: como os chatbots interagem sobre eleições" (27/11/2026, data da página) | Não sobre o canal. O parecer sobre canais de WhatsApp citado pela LABHDUFBA (InternetLab, Aláfia, Artigo 19, Conectas) **não** apareceu na página inicial |
| Aláfia Lab | alafialab.org (aberta; aliafialab.com.br e alafia.lab não resolvem) | Notícias: 8/10 "Pesquisa identifica apelo emocional em 65% dos conteúdos que circulam em grupos políticos no WhatsApp"; 16/10 "Organizações analisam planos de conformidade das plataformas para as Eleições 2026"; 24/9 e 18/9 outros | O item de 8/10 é sobre **grupos** políticos de WhatsApp, não o canal, e saiu três dias depois do início do crescimento. Não abri a notícia. Não achei o parecer sobre canais |
| DFRLab | dfrlab.org (aberta; busca interna por `Brazil WhatsApp` abriu só a lista de temas) | Nov/2026 sobre eleições na Armênia | Nada sobre o Brasil 2026 na página |
| INCT em Democracia Digital (inctdd.org) | aberta | Notícias de 10/11 (IX Congresso) e 17/11 (palestra sobre desinformação e big techs) | Nada sobre o canal |
| INCT ReDem | redem.tec.br (aberta na 1ª rodada) | texto de Marioto, 02/11 | Já na 1ª rodada |
| Palver | www.palver.com.br (aberta) | só páginas institucionais de produto | Nada de out–nov sobre o tema na página |
| ITS Rio | itsrio.org/pt/home (aberta) | página inicial; sem item de 2026 sobre canal no que li | Não achei |
| AtlasIntel | www.atlasintel.org (aberta) | página institucional em inglês, sem publicações | Não achei; as pesquisas de 2026 não estão nesta página |
| Quaest | quaest.com.br e artigo de Felipe Nunes (abertos) | "Dois turnos, dois plebiscitos" (30/10/2026) e série "O Brasil depois das urnas" (18/11, via WebSearch) | Ver seção 5 |
| Monitor do Debate Político no Meio Digital (USP) | monitordodebate.com.br não resolveu; não tentei outro endereço | — | **Não consegui abrir** |
| Democracia em Xeque | democraciaemxeque.com.br não resolveu; não tentei outro endereço | — | **Não consegui abrir** |
| IESP-UERJ, CESOP-Unicamp, Cebrap, Instituto Vero, FGV ECMI (seção interna) | não abri | — | Não verificado |

Conclusão desta seção: nenhum dos laboratórios abertos mostrava, na página, um relatório sobre o canal ou sobre WhatsApp Channels no período. O mais próximo é o NetLab, sobre plataformas e anúncios.

## 3. Imprensa estrangeira: o que cada peça cita como evidência de efeito eleitoral

Regra do exercício: abri os originais; onde só consegui ler parte, digo.

| Peça | Aberta? | Fonte do crédito a Janones | Evidência citada de efeito eleitoral |
|---|---|---|---|
| **The Economist**, "André 'Mad Dog' Janones is a hero of the Brazilian left", The Americas, Rio de Janeiro, 5/11/2026, 3 min (https://www.economist.com/the-americas/2026/11/05/andre-mad-dog-janones-is-a-hero-of-the-brazilian-left) | **Só título, subtítulo ("Can politicians elsewhere in the world replicate his online campaigns?"), linha de data e o primeiro parágrafo** (Lula: "our general, who played a pivotal role in this campaign"). O resto está atrás do muro de assinatura. | Fala de Lula na noite da vitória | Não consigo dizer o que o corpo cita. Pelo relato do InfoMoney (09/11/2026, https://www.infomoney.com.br/politica/the-economist-chama-janones-de-heroi-e-aponta-que-tatica-digital-pode-ser-exportada/, aberto): a revista diz que "há quem veja" em Janones "o arquiteto da virada"; **"não atribui o resultado só ao canal"**, citando a mudança na comunicação do próprio Lula e as medidas do fim da escala 6x1 e do perdão de dívidas de MEIs; a fonte do mecanismo é o próprio Janones, que descreve a tática dos 4 milhões de pessoas postando a mesma foto no mesmo horário ("o algoritmo interpretou como se fosse um acidente de avião ou um ataque terrorista como o 11 de Setembro e bloqueou o alcance de quaisquer outras publicações"). Esta é uma afirmação de Janones sobre algoritmo, **sem verificação** na peça segundo o InfoMoney. Nenhum número de voto citado no relato. O resumo do Daily Journal (9/11) diz "manipular algoritmos"; é paráfrase mais forte que o InfoMoney |
| **BBC News Brasil**, "Como 'método Janones' está inspirando a esquerda fora do Brasil", 31/10/2026 (https://www.bbc.com/portuguese/articles/cm62yj7vzv48o) | sim, até a seção do Newsom | cientistas políticos Leandro Consentino (Insper) e Tathiana Chicarino (FESPSP); post de Antoine Léaument (França Insubmissa) | **Nenhuma evidência de efeito eleitoral.** A peça trata de exportação do método (França, Argentina, Colômbia, Espanha). Chicarino: a ação "precisa estar ligada à mobilização presencial" e a manutenção do ritmo tem "pouca possibilidade". Consentino alerta para o risco de personalismo. O canal tinha "cerca de 10,8 milhões" |
| **g1**, "Canais estrangeiros inspirados no 'Exército do Lula' ... dobram de tamanho em dois dias", 30/10/2026 | sim | contagens de integrantes dos canais; cientista político Giuliano Salvarani | A peça afirma que a virada "passou pela forte mobilização digital" de Janones (sem citar estudo). Números: Ejército del Peronismo 41 mil para 60 mil (+46,34%), L'équipe de Mélenchon officielle 57 mil para 147 mil (+157,89%), La fuerza de la gente 25 mil para 42 mil (+68%); total 123 mil para 249 mil. Salvarani diz que a estratégia "pode ser aproveitada, mas não necessariamente replicada" e que polarização e tamanho do eleitorado "explicam o sucesso local". Sem medida de voto |
| **Fantástico/g1**, "Antes de ser deputado, Janones foi cobrador de ônibus...", 03/11/2026 | sim | perfil e entrevista | Nenhuma. Perfil biográfico |
| **Folha, coluna Painel/Três Poderes**, 17/10/2026 | só o título e o subtítulo (paywall) | a coluna elege Janones "vencedor da semana" porque o canal passou de 5 milhões; subtítulo: "Big tech foi denunciada após evidências de que favoreceu candidatura de Flávio Bolsonaro" | Nenhuma evidência de efeito; é coluna de bastidores, publicada 8 dias antes do 2º turno (portanto não pode atribuir o resultado) |

Observação: os resumos do Daily Journal usam "fundamental" e "manipular algoritmos". O texto do InfoMoney não usa "manipular"; o Economist original não pôde ser lido. Isso é para o texto final tomar cuidado ao citar o resumo em vez do original.

## 4. Cruzamento com a revisão de outra sessão

Arquivos lidos: `estudo-anterior/literature.md` (e as notas de coleta a, b, c, só por busca de URLs). A seção 2 do outro arquivo lista os itens abaixo. Para cada um, "aberto" = abri o documento ou página nesta rodada; "metadados" = só Crossref/registro.

### 4.1 Estudos e relatórios de 2026 que faltavam nas minhas notas

| Item | Aberto? | Tipo | Dados e método | Achados e números (copiados do documento) | Estabelece efeito causal? |
|---|---|---|---|---|---|
| **DSC LAB (Tiago Falqueiro)**, relatório de 123 páginas, divulgado em O Globo, coluna Lauro Jardim, 06/11/2026, "Exército do Lula recebeu 25 vezes mais reações que a Tropa do Flávio" (https://oglobo.globo.com/blogs/lauro-jardim/post/2026/11/exercito-do-lula-recebeu-25-vezes-mais-reacoes-que-a-tropa-do-flavio.ghtml) | **Só a coluna** (aberta; relatório completo não localizado) | relatório de agência de comunicação, via jornalismo | mensagens dos dois canais de 7 a 25/10 | Exército: 5 vezes mais mensagens, 86,7 mi de reações contra 3,4 mi (25 vezes); por inscrito, 6 vezes mais reações por dia; "a circulação, contudo, foi igual": 0,32 contra 0,35 encaminhamentos por inscrito por dia; mensagem mais encaminhada: Flávio 842 mil, Lula 676 mil; 8 mensagens de Flávio acima de 100 mil encaminhamentos contra 65 de Lula; 41% das mensagens do Exército eram instrução ou reforço de ordem e 15% traziam link ou arquivo; 119 pedidos de hashtag (97 hashtags) contra 27 (7); Tropa: 68% das mensagens em vídeo, imagem ou link, 43% tendo o adversário como alvo; depois do 2º turno o volume diário caiu a um quarto (27/10 a 4/11: 255 mensagens, 20,6 mi de reações) e os encaminhamentos por mensagem caíram 55% | Não. Descritivo de volume. **Divergência:** o outro arquivo cita "encaminhamentos estimados de 34 milhões contra 8,2 milhões"; essa frase **não está** na coluna que abri (que tem ordem de grandeza de reações, não esse número). Pode vir de outra matéria ou do relatório; não verifiquei |
| **Valentini, Rômulo Soares** (Centro DTIBR), "Mobilização humana, bots e disputa de poder nas redes à luz dos resultados obtidos pelo canal de WhatsApp 'Exército do Lula'", artigo técnico, out/2026 (https://www.dtibr.com/publicacoes/2026-valentini-mobilizacao-humana-bots-e-disputa-de-poder.pdf) | aberto, PDF de ~1.500 linhas; li índice, introdução, 2.4 e notas | artigo técnico, sem revisão por pares aparente; autor com doutorado em Direito (UFMG) | estudo de caso documental e bibliográfico, qualitativo, "com uso descritivo de dados quantitativos secundários", até 22/10/2026 | Cita inscritos: ~50 mil antes do 1º turno (Janones à Folha, 7/10), 6.184.786 (Poder360, 20/10, 21h49), ~8,3 mi (UOL, 22/10). Descreve panelaço de 16/10, foto verde e amarela às 9h de 17/10. O problema central é verificar se o trabalho coletivo é alternativa à amplificação paga, "sem pressupor sua superioridade econômica ou persuasiva" | Não. A frase do outro arquivo ("os dados não comprovam a conversão do engajamento em votos") **não achei com essas palavras** nas partes que li; a introdução diz que não pressupõe superioridade persuasiva. O PDF é longo e não li o fim |
| **IPSE Global (Leonardo Magalhães Firmino)**, "Manual da Mobilização Digital: método Janones", nov/2026 (https://ipse.global/pdf/ipse-manual-mobilizacao-digital-metodo-janones-2026-pt.pdf) | aberto, 60 páginas; li resumo de uma página e trechos | relatório de consultoria que vende o método (conflito de interesse) | 5.128 publicações de 9 canais de WhatsApp das duas campanhas (3.744 do Exército, 02 a 31/10/2026), 15,2 h de áudio e vídeo transcritas, "eco de 154 missões" em base própria (IPSE Orikom) | "O canal fez a virada sozinho? **Não.** Lula saiu do 1º turno 1,9 ponto atrás e as pesquisas nunca o puseram na frente. A virada veio de quem estava fora da disputa: 3,8 milhões que não tinham votado e 3,1 milhões de brancos e nulos. O canal pôs essa gente em movimento; o contexto deu o motivo."; 121 missões do campo de Lula somaram 48,6 mi de interações; primeiro post saía em mediana 1,4 min depois da ordem (Flávio: 2,3 h); ataque em 1,7% das mensagens do Exército contra 17,4% da Tropa; "o tamanho veio depois e foi produzido pelo próprio método" | **Não**: a frase "o canal pôs essa gente em movimento" é afirmação sem desenho que a sustente (sem grupo de comparação nem exposição individual). Concordo com o outro arquivo |
| **Dados Inteligência Estratégica**, "A virada de Lula no 2º turno de 2026", out/2026 (https://dadosinteligencia.com.br/analise-2-turno/Dados-analise-2-turno-2026.pdf) | aberto, ~1.340 linhas; li síntese, índice, tabela, trechos | relatório de consultoria, dados públicos | boletins de urna por seção, 2018 e 2022 nos mesmos municípios, pesquisas, literatura, imprensa de 4 a 26/10; transferências por inferência ecológica | Margem −2,22 mi para +4,43 mi; Lula +10.376.694 votos entre turnos; matriz de transferências: eleitor de Flávio no 1º turno votou em Flávio em 97,8% (0,4% em Lula; 1,4% outro); a fatia de Lula nos válidos subiu em 97% dos municípios com desvio de 1,25 ponto e correlação de 0,989 com o mapa de 2022; cita Sabrina Freire (Poder360): "a virada eleitoral não pode ser atribuída exclusivamente ao Exército do Lula", por não haver como medir quantos votos o canal conquistou | Não. Estimativa de transferência, não de efeito do canal. A cifra "0,23 milhão" de troca direta que o outro arquivo cita: não a achei com essas palavras; li a matriz parcial (0,4% x 55,5 mi ≈ 0,22 mi, o que bate em ordem de grandeza, é cálculo meu e não verifiquei a tabela inteira) |
| **Henrichs Consultoria (Pedro Paulo Henrichs Neto)**, "Raio-X das eleições 2026: o 2º turno, como Lula virou", 26/10/2026 (https://henrichsconsultoria.com.br/documentos/raio-x-2-turno-2026.pdf) | aberto, ~1.100 linhas; li abertura, síntese e trechos | relatório de consultoria; autor com graduação em Gestão Pública e mestrando em Ciência Política | totalização do TSE por município e boletim, pesquisas, imprensa | Lula virou 6,66 mi de votos em três semanas; no trecho sobre redes: "atenção e engajamento, não voto" (a frase completa está na linha 732 do texto extraído; não li a página inteira); canal de 3,7 mi para >10 mi | Não |
| **InternetLab, UFBA e UFSC**, 3º relatório sobre o Telegram nas eleições de 2022, seção 5.2.4 "O 'Efeito Janones'" (https://internetlab.org.br/wp-content/uploads/2023/02/telegram-03-relatorio-02.pdf) | aberto; li a seção 5.2.4 | relatório de pesquisa | mensagens em grupos e canais bolsonaristas do Telegram em 2022 (o total de 5,4 milhões em 741 grupos vem do outro arquivo; **não verifiquei** esse número) | Após o 1º turno houve "bombas semióticas" (maçonaria, canibalismo, zoofilia, pedofilia); "nenhum desses conteúdos [...] repercutiu na totalidade do ecossistema bolsonarista e nem por um tempo prolongado", mas "chegaram a desorganizar sua dinâmica padrão durante curtos períodos"; pico de >2 mil mensagens em 4/10 sobre o vídeo do templo maçom; as demais ficaram "na casa das algumas centenas"; os autores dizem que "não temos meios de aferir a factualidade" da presença de infiltrados | Não: efeito de curto prazo no **campo adversário**, não em votos. Concordo com o outro arquivo |
| **Carvalho Filho, Evangelista de**, "Where Lula's Runoff Gains Came From: Estimating Vote Transfers and Turnout Changes in Brazil's 2026 Presidential Election", SSRN, 2026, DOI 10.2139/ssrn.7688798 | **só o resumo, via Crossref** | preprint | modelo de transição com restrição, dentro de cada zona, 499.205 seções | a maior parte da mudança vem de abstencionistas e de brancos e nulos do 1º turno, "em partes aproximadamente iguais"; eleitores de candidatos menores se dividem quase igualmente; eleitores dos finalistas somam líquido de 1,07 mi; as conclusões valem "em direção, não em tamanho exato"; os intervalos bootstrap não têm a cobertura nominal; simulações calibradas reduzem a contribuição combinada de abstencionistas e brancos/nulos em cerca de 0,5 mi: "cerca de três quartos" em vez de 83%; **declara que o autor usou Claude (Opus 5.5) para escrever e testar o código, redigir e editar o texto, e buscar literatura** | Não. Concordo com o outro arquivo, inclusive no uso de IA |
| **Redutto; Atlas Eleitoral; Pílulas de Quant; brazilelections.com; Alves et al., RECIMA21 7(11), 2026** | **não abri** | | | | **Não verificados.** Motivo: nenhum dos URLs foi fornecido no `literature.md`; busquei por Crossref e OpenAlex e não achei os registros. Ver "não verificados" |
| **Pessini Sobreira (Zenodo, vários)** | aberto | | | ver seção 1.1 | |

### 4.2 Literatura prévia que faltava: causal e sobre WhatsApp (abri o que consegui; o resto é não verificado)

| Item | Aberto? | O que vi | Estabelece efeito causal sobre canal? |
|---|---|---|---|
| **Kalla e Broockman**, "The Minimal Persuasive Effects of Campaign Contact in General Elections: Evidence from 49 Field Experiments", *APSR* 112(1), 2018, DOI 10.1017/S0003055417000363 | resumo (Crossref) | "a melhor estimativa dos efeitos de contato e anúncios de campanha sobre a escolha de candidatos em eleições gerais é zero"; meta-análise de 40 experimentos mais 9 originais, média também zero; efeitos aparecem em duas circunstâncias raras (candidatos com posições impopulares; campanhas que investem muito em identificar persuadíveis). O trecho "1 em 800 / 1 em 175" que o outro arquivo cita **não está no resumo que abri** | Não é sobre canal; delimita persuasão |
| **Dale e Strauss**, "Don't Forget to Vote: Text Message Reminders as a Mobilization Tool", *AJPS* 53(4), 2009, DOI 10.1111/j.1540-5907.2009.00401.x | resumo | experimento de campo nacional, n = 8.053, eleição de 2006; lembretes por SMS produzem "um aumento estatisticamente significativo de **3,0 pontos percentuais**" na probabilidade de voto | Não é sobre canal; é o teto alto de mensagens de lembrete. O outro arquivo diz que a amostra eram jovens que pediram a mensagem; **não verifiquei** essa parte |
| **Pereira, Vieira, Bizzarro, Barbosa, Dahis, Ferreira**, "Free public transit and voter turnout", *Electoral Studies* 86, 2023, DOI 10.1016/j.electstud.2023.102690 | resumo da versão OSF (10.31219/osf.io/fzwgq; a página do editor não abriu) | event study, política de tarifa zero adotada entre o 1º e o 2º turno de 2022; "nenhum efeito sobre comparecimento ou resultado", **mobilidade +7,2% a 17,5%** no dia da eleição | O outro arquivo cita "−0,03 ponto, EP 0,22" e "297 municípios": **não conferi esses números**. Tema: um confundidor de comparecimento, não o canal. Observação: a versão que abri é preprint (não revisada por pares); o artigo do periódico tem o mesmo título |
| **Ventura, Majumdar, Nagler, Tucker**, "Misinformation Beyond Traditional Feeds: Evidence from a WhatsApp Deactivation Experiment in Brazil", *Journal of Politics*, DOI 10.1086/737172 | resumo (página do editor) | experimento de desativação de mídia no WhatsApp nas semanas antes da eleição de 2022; reduziu "significativamente" a lembrança de rumores falsos, mas "não levou a mudanças significativas" em precisão de crenças, polarização e bem-estar | Não testa voto. **Conflito de datas:** a Crossref dá 2025-06-12 e a página do editor mostra "Published online: 26 October 2026" e "Ahead of Print • 1 January 2027"; o outro arquivo diz "2025". Os números "−0,38 DP" e "700 a 800 participantes" **não conferi** |
| **Aggarwal et al.**, *Nature Human Behaviour* 7(3), 2023, DOI 10.1038/s41562-022-01487-4 | resumo (página do editor) | experimento de US$ 8,9 mi, 2 milhões de eleitores moderados e de baixa informação, 2020; "nenhuma evidência" de efeito médio sobre comparecimento; entre inclinados a Biden +0,4 ponto (EP 0,2), entre inclinados a Trump −0,3 (EP 0,3); diferença 0,7 ponto, P = 0,036; "efeitos diferenciais de mobilização mesmo de grandes campanhas digitais são provavelmente modestos" | confere com o outro arquivo |
| **Allcott, Gentzkow, Mason, Wilkins et al.**, *PNAS* 121(21), 2024, DOI 10.1073/pnas.2321584121 | resumo (Crossref) | 19.857 usuários de Facebook e 15.585 de Instagram, desativação por 6 semanas; reduziu o índice de participação política (sobretudo online); sem efeito significativo no conhecimento; "pode ter reduzido" os votos líquidos em Trump, abaixo do limiar pré-registrado. **O outro arquivo diz "comparecimento próximo de zero; intervalo exclui efeitos maiores que cerca de 1,6 pontos": não encontrei isso no resumo.** | Não é sobre canal |
| **Enríquez, Larreguy, Marshall, Simpser**, *JEEA* 22(4), 2024, DOI 10.1093/jeea/jvae011 | resumo (Crossref) | anúncios não partidários de Facebook sobre irregularidades de gastos municipais, México 2018; partidos no governo sem irregularidades +6 a +7 pontos nas seções-alvo; efeitos direto e indireto maiores onde a saturação foi maior | Não é sobre canal; efeito grande com informação factual nova |
| **Bond et al.**, "A 61-million-person experiment in social influence and political mobilization", *Nature* 489, 2012, DOI 10.1038/nature11421 | só metadados (Crossref); a página do PMC que tentei era outro artigo | — | O número "+0,39 ponto; 340 mil votos" **não conferi** (não abri o texto) |
| **Bowles, Larreguy, Liu** (*PLOS ONE* 2020, 10.1371/journal.pone.0240005); **Guess et al.** (*Science* 2023); **Nyhan et al.** (*Nature* 2023); **Allcott et al.** (*AER* 2020); **Marx, Pons, Suri** (*EJ* 2021); **Malhotra et al.** (*APR* 2011); **Badrinathan** (*APSR* 2021); **Garbiras-Díaz e Montenegro** (*AER* 2022); **Fujiwara, Müller, Schwarz** (*JEEA* 2024); **Green, McGrath, Aronow** (*JEPOP* 2013); **Coppock, Hill, Vavreck** (*Sci Adv* 2020); **Batista Pereira et al.** (*JOP* 2022; *JEPS* 2024); **Resende et al.** (WWW 2019, WebSci 2019); **Machado et al.**; **Evangelista e Bruno**; **Ozawa et al.**; **Kalogeropoulos e Rossini**; **Rennó e Hoepers** (*Novos Estudos* 2010); **Zucco** (*AJPS* 2013); **Hunter e Power** (2007); **King** (1997); **Rosen et al.** (2001); **Zhuravskaya et al.** (2020) | **não abri** | — | **Não verificados** nesta rodada (limite de tempo). Os números atribuídos a eles em `literature.md` (por exemplo +0,26 DP em Bowles, −30 pontos em risco) não foram conferidos por mim |

### 4.3 Onde a revisão da outra sessão e as minhas notas descrevem o mesmo estudo de modo diferente

1. **Almeida et al., "Copiando o inimigo".** Outra sessão: autores "Almeida, H. N.; Brito Filho, R. C.", 2025, corpus de "2.655 posts no Telegram, 2.764 no X etc." Minhas notas: a página do periódico (OJS, aberta) lista **quatro** autores (Almeida, Ferreira, Dias, Brito Filho), "issued 2024-07-28", v. 13 n. 2, p. 288-317; o resumo fala em análise de sentimentos e modelagem de tópicos, sem dar tamanho do corpus. Os números do corpus **não consegui verificar**; use a página do OJS para autoria e data.
2. **Marioto no The Conversation.** O texto em português (aberto hoje) diz que o canal foi "de 3,3 milhões de seguidores em 12 de outubro **para 10 milhões no dia seguinte**". O resumo do ReDem e o CEVIPOF dizem 10 milhões em **23 de outubro**. A outra revisão já apontou este erro de data; confirmo que ele está no texto do Conversation.
3. **Marioto — data final dos dados.** O CEVIPOF diz que os posts vão até 25/10; o Conversation diz 16/08 a 24/10. Pequena diferença entre as duas versões.
4. **Pessini Sobreira.** A outra sessão cita "+3,83 mi de brancos e nulos e +2,43 mi de ausentes"; **confere** com o relatório que abri. A outra sessão classifica o autor como "h-index 2"; ver seção 5.
5. **Crossref x editor em Ventura et al.** (data), item 4.2.
6. **Allcott et al., PNAS** e **Kalla e Broockman**: números do outro arquivo que não aparecem nos resumos que abri (4.2).
7. **DSC LAB:** o número "34 milhões x 8,2 milhões de encaminhamentos" do outro arquivo não está na coluna do O Globo (4.1).
8. **Carvalho Filho:** o outro arquivo diz que o preprint declara ajuda de IA; confirmei no resumo (Crossref) e a declaração menciona Claude (Opus 5.5) e o programa Refine. Não é divergência, é confirmação.
9. **Quaest pós-eleição.** O outro arquivo cita levantamento de 30/10 a 02/11 com n = 2.004 e subidas por segmento (36% para 56% entre "liberais sociais"); isso aparece em resultados de busca que li (WebSearch) mas **não abri o relatório**. Ver seção 5.

## 5. Pontas soltas

### 5.1 Estudo pós-eleitoral da Quaest anunciado por Felipe Nunes

- **O anúncio:** artigo de Felipe Nunes, "Dois turnos, dois plebiscitos", Quaest, 30/10/2026 (https://quaest.com.br/dois-turnos-dois-plebiscitos-artigo-felipe-nunes/, aberto): "Já estamos em campo com um estudo pós-eleitoral para compreender quando e onde aconteceram as novidades e as surpresas deste ano. Em breve, publicaremos o estudo completo." No mesmo texto: a mobilização "foi impulsionada especialmente pelo engajamento digital da campanha contra Bolsonaro"; "Ainda não sabemos quem exatamente puxou a queda da abstenção"; na pesquisa da véspera, quem havia faltado no 1º turno era "mais jovem, mais pobre e mais favorável a Lula" e a parcela que dizia que iria votar "subiu 12 pontos em uma semana"; o movimento de aprovação e medo "aconteceu apenas entre os independentes, não nos polos"; Salvador: abstenção de 20,1% para 15,7%, Rio de Janeiro cidade de 26,1% para 23,0%, São Paulo cidade de 23,4% para 20,4%; brancos e nulos de 4,77% para 3,24%; IPD da Quaest (popularidade digital): Flávio 78,0 e Lula 72,2 em 3/10, Lula 82,7 e Flávio 76,2 em 24/10. **O texto não menciona o canal "Exército do Lula" nem cita estudo.**
- **O estudo em si:** **não encontrei publicado.** Os resultados de busca mostram uma série "O Brasil depois das urnas" no blog da Quaest (um post de 18/11/2026 sobre ideologia e valores; pesquisa de 30/10 a 02/11, n = 2.004, segundo o resumo da busca). **Não abri esse post nem verifiquei se tem pergunta sobre WhatsApp ou canais**; o outro arquivo diz que não tem. Também não achei, na página inicial da Quaest, relatório pós-eleitoral completo.

### 5.2 Afiliação institucional de Daniel Pessini Sobreira

- Nas páginas que abri (Zenodo: registros 23839784, 23839880, 23839958, 23840019, 23840080, 23840117; PDF; rodapé "Margem — Análises políticas com dados, por Daniel Pessini Sobreira") **não consta afiliação**: a ficha do Zenodo lista só o nome.
- Uma busca por "Daniel Pessini Sobreira" devolveu um demógrafo com perfil no Google Scholar (a página abriu em dinamarquês e não mostrou o texto; o resumo da busca diz "consultor na Diagonal", 45 citações), dissertação de mestrado em 2007 na Unicamp sobre deslocamento pendular na Região Metropolitana de Campinas, orientada por José Marcos Pinto da Cunha (registro da biblioteca da Unicamp, via resultado de busca, não aberto), e registros no Zenodo de um "Atlas da migração interna no Brasil" (23074215, 01/10/2026, aberto: autor "Pessini Sobreira, Daniel", sem afiliação). Um dos registros, segundo o resumo da busca, o descreve como "Pesquisador independente".
- **O que posso afirmar:** o nome coincide e o perfil técnico (demografia, dados do TSE, simulação) é compatível com a análise, mas **nenhuma página que abri liga a pessoa do Google Scholar/Unicamp aos relatórios sobre 2026**. A outra sessão escreve "h-index 2", dado que também não verifiquei. Tratar como "analista independente; afiliação institucional não confirmada".

## O que não foi encontrado (lista final)

Não verificado ou não encontrado, com o motivo:
- **Semantic Scholar:** HTTP 429 em todas as chamadas, mesmo com pausas de até 30 s. Sem chave.
- **Google Scholar:** parede de verificação.
- **HAL (site):** Anubis; a API devolveu 0 para os termos. **SSRN:** a busca restrita devolveu 0, mas ela é fraca.
- **Monitor do Debate Político (USP) e Democracia em Xeque:** os domínios que tentei não resolveram; não testei outros endereços.
- **IESP-UERJ, CESOP, Cebrap, Instituto Vero:** não abertos.
- **Parecer InternetLab/Aláfia/Artigo 19/Conectas sobre canais de WhatsApp (2026):** não apareceu nas páginas de InternetLab e Aláfia.
- **Relatório completo da DSC LAB (123 páginas):** não localizado.
- **Redutto, Atlas Eleitoral, Pílulas de Quant, brazilelections.com, Alves et al. (RECIMA21):** não encontrados (Crossref e OpenAlex sem registro; sem URL no outro arquivo).
- **The Economist (5/11/2026):** só título, subtítulo e primeiro parágrafo; resto atrás do muro de assinatura.
- **Folha, Três Poderes (17/10):** só título e subtítulo.
- **Estudo pós-eleitoral da Quaest:** anunciado em 30/10, não publicado nas páginas que abri.
- **NetLab boletins do 2º turno (dois PDFs):** não abertos.
- **Bond et al., e a maioria da literatura causal e de WhatsApp de `literature.md` (lista em 4.2):** não abertos.
- **Mocquet (OpenEdition), Rennó e Marques (resumo), "Lula venceu e Flávio fugiu" (Aracry):** não lidos.
