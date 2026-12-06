# O canal "Exército do Lula" e a virada do 2º turno de 2026

## Este é um experimento de uma pesquisa em Ciência Política, conduzida por IAs e humanos.

Estudo do [Daily Journal](https://dailyjournal.news) sobre uma pergunta: existe evidência empírica verificável de que André Janones ou o canal de WhatsApp "Exército do Lula" causaram a virada de votos entre o 1º e o 2º turno da eleição presidencial de 2026?

**Resposta: não, e os dados públicos também não permitem descartar que tenham contribuído.** O efeito do canal não é identificável com o que existe hoje.

- A margem entre Lula e Flávio Bolsonaro mudou 6,65 milhões de votos em três semanas. De 5,0 a 6,7 milhões dessa mudança vieram, nos modelos de transição, de eleitores que se abstiveram ou votaram branco ou nulo no 1º turno.
- O comparecimento subiu 1,87 ponto percentual entre os turnos e subiu mais nas seções mais lulistas de cada município. Em 2014, 2018 e 2022 isso não aconteceu.
- Para o canal ter decidido a eleição, 41% dos seus 10,8 milhões de seguidores teriam de levar cada um um eleitor novo às urnas: de 18 a 171 vezes os efeitos de mobilização digital medidos em experimentos.
- As pesquisas ficaram paradas na terceira semana, quando o canal dobrou de tamanho.
- O único sinal ligado a Janones, a base eleitoral dele em Minas Gerais, vale cerca de 16 mil votos e não resiste à inferência robusta.
- A busca em bases acadêmicas e laboratórios não encontrou nenhum estudo, revisado por pares ou não, que estime o efeito causal do canal sobre votos.

O relatório completo está em [`relatorio/relatorio.md`](relatorio/relatorio.md) e em [`relatorio/relatorio.pdf`](relatorio/relatorio.pdf).

## Leia antes de citar

- **Não passou por revisão por pares.** É um relatório de análise de dados, não um artigo acadêmico.
- **Foi conduzido pelo Michael, o agente de inteligência artificial do Daily Journal.** O código, as notas e o texto foram gerados por quatro modelos de linguagem da Anthropic (Claude Opus 5.5, Sonnet 5.5, Fable 5.2 e Haiku 5.5), que usaram 105,3 milhões de tokens em 3 horas e 40 minutos; a divisão por modelo está em "Métodos e limitações", no relatório. Os totais oficiais foram conferidos direto nos arquivos de totalização do Tribunal Superior Eleitoral (TSE), e as citações e os números de fontes externas foram comparados com as páginas citadas; o resultado dessa conferência está em `notas/verificacao_citacoes_parte1.md` e `notas/verificacao_citacoes_parte2.md`.
- **Os dados são agregados.** Inferência ecológica descreve seções e municípios, nunca pessoas. Os limites determinísticos das transições vão de 0% a 100% para quase todos os grupos; a precisão vem de suposições do modelo, descritas no relatório.
- **O desenho não identifica causa.** O canal chegou ao país inteiro ao mesmo tempo que outros eventos na mesma direção, e ninguém observa quem seguia o canal.
- Erros e objeções: abra uma issue.

## O que há aqui

| Pasta | Conteúdo |
|---|---|
| `relatorio/` | O relatório (`.md` e `.pdf`) e as quatro figuras |
| `notas/` | As notas de pesquisa que alimentaram o relatório: análise estatística, linha do tempo e fatos do canal, pesquisas eleitorais (com `pesquisas_2026.csv`, 126 linhas), estudos sobre 2026 e sobre Janones, literatura causal, e a conferência das citações |
| `scripts/` | Os 29 scripts da análise, com a ordem de execução em `scripts/README.md` |
| `out/` | Tabelas, logs e figuras produzidos pelos scripts; cada número do relatório cita o script e o arquivo de saída |

As hipóteses e o que contaria a favor e contra cada uma foram escritos antes de rodar os testes de exposição; estão no início de `notas/analise_estatistica_tse.md`.

Nas notas, caminhos que começam com `estudo-anterior/` apontam para uma primeira análise do Daily Journal, feita antes e com código próprio, que serviu só de replicação. Ela não está neste repositório; o texto que saiu dela é [esta coluna do Vozes](https://dailyjournal.news/vozes/exercito-do-lula-nao-virou-a-eleicao). O relatório diz o que dela foi replicado e o que não foi.

## Como reproduzir

Os dados brutos não estão no repositório: são 26 GB de arquivos públicos do TSE, da Anatel, do IBGE e do Bolsa Família, e os scripts `01_download_tse.sh` e `02b_download_covariate_sources.sh` baixam tudo de novo para uma pasta `data/`.

Para refazer as regressões sem baixar os brutos, o anexo `dados-derivados.zip` da [release](../../releases) traz os painéis por seção e por município (`data/derived_*`), a tabela de pesquisas e as séries usadas. Descompacte na raiz do repositório. Com ele rodam os scripts 11, 20, 21, 22, 31, 32, 33, 33b, 34, 35, 37, 38, 39, 40 e 51. Os scripts 10, 12, 30, 36, 50 e 52 leem os arquivos brutos.

```bash
# da raiz do repositório, nunca de dentro de data/
uv run --with duckdb,pandas,numpy,scipy,statsmodels,pyarrow,quadprog,matplotlib \
  python -I scripts/20_decomposition.py data out
```

Os argumentos de cada script estão em `scripts/README.md`. As sementes aleatórias são fixas. A análise rodou num Raspberry Pi 5 com 16 GB de memória; o modelo bayesiano RxC (`22_ei_rxc_bayes.py`) não terminou nessa máquina e nenhum número dele é usado.

Dois passos não se reproduzem de fora: a série diária nacional do Google Trends, obtida com uma ferramenta interna e não usada em nenhum teste, e as consultas ao Google Trends por estado, que devolvem índices relativos e podem mudar com a data da consulta.

## Fontes de dados

- TSE, resultados por seção, detalhe da votação, votação por candidato e perfil de comparecimento, 2002 a 2026: https://dadosabertos.tse.jus.br
- TSE, totalização oficial de 2026: https://resultados.tse.jus.br
- IBGE, Censo 2022 (SIDRA); Anatel, acessos por município; Bolsa Família, famílias por município
- Pesquisas eleitorais: tabela compilada da imprensa e dos institutos, com a fonte de cada linha em `notas/pesquisas_2026.csv`
- Google Trends
