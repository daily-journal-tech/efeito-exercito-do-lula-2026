# Causal literature on digital mobilisation, vote and turnout effects, and first-to-second-round dynamics in Brazil (benchmarks for the "Exército do Lula" study)

Scope: benchmark literature only. Target to judge: a net shift of about 1.8 points of valid votes (margin 3.58 points, Lula 51.79% vs Flávio Bolsonaro 48.21%). Units: percentage points (pp) of vote share or turnout unless stated; "SD" is a standard deviation of the survey index. Verification tags: [abstract] = I read the abstract or paper text via the cited page; [secondary] = number comes from a press or summary page, not the paper; [unverified] = not opened.

## 1. Persuasion benchmarks: campaign contact and advertising in general elections

### Takeaway
The best-identified US studies put the average persuasion effect of campaign contact and advertising in a general election at roughly zero to 0.7 pp of vote choice per treated person, with confidence intervals that exclude large effects. Turnout effects of digital messaging are typically 0.2 to 0.4 pp per treated person, and attenuate 33% to 62% in high-salience elections.

### Cited Findings

| Study | Country / election | Design | Treatment (dose) | Outcome | Estimate (95% CI unless noted) | N | Main caveat for Brazil 2026 |
|---|---|---|---|---|---|---|---|
| Kalla & Broockman 2018, APSR, doi:10.1017/S0003055417000363 [abstract+text] | US general elections | Meta-analysis of 40 field experiments plus 9 original RCTs | Door-to-door, phone, mail, TV, online ads within 60 days of election | Vote choice | Personal contact within 2 months of a general election: 0.58 pp (CI -0.50 to 1.66). Precinct-randomised experiments not relying on surveys: -0.02 pp. "Most optimistic" reading: persuades 1 in 175 voters; best guess 1 in 800 | Pooled | US two-party, strong partisan cues; effects appear only far from election day (then decay) or with unusually unpopular candidate positions |
| Coppock, Hill & Vavreck 2020, Science Advances, doi:10.1126/sciadv.abc4046 [abstract+text] | US 2016 primaries and general | 59 weekly survey RCTs | One video ad (49 ads) vs placebo ad | Vote intention; favourability | Vote choice 0.7 pp (SE 0.7, not significant); SD across experiments about 2 pp. Favourability 0.049 points on a 5-point scale (significant) | 34,000 | One-shot exposure, survey outcome, US; excludes large persuasive effects but dose is one ad |
| Aggarwal et al. 2023, Nature Human Behaviour, doi:10.1038/s41562-022-01487-4 [abstract] | US 2020, five battleground states | Campaign-wide field RCT, social-media ads, 8 months, US$8.9 million | Persuasion ads (vote against Trump / for Biden) | Validated turnout | No average turnout effect. Biden leaners +0.4 pp (SE 0.2); Trump leaners -0.3 pp (SE 0.3); difference 0.7 pp, p=0.036 | about 2 million (1,999,282 per the authors' figure caption) | Ads were not a WhatsApp broadcast; vote-choice result is not in the abstract (a press summary says about 0.4% more Biden votes [secondary, not verified]) |
| Bond et al. 2012, Nature, doi:10.1038/nature11421 [abstract page empty; numbers secondary] | US 2010 midterm | Facebook RCT, 61 million users | "I Voted" banner with friend photos vs none | Validated turnout | +0.39 pp direct; about 60,000 direct plus about 280,000 indirect votes (via close friends) per the 2017 replication paper's text | 61 million (6 million matched) | Low-salience election; Jones et al. summarise the indirect effect, I did not read Bond itself |
| Jones et al. 2017, PLOS ONE, doi:10.1371/journal.pone.0173851 [abstract+text] | US 2012 presidential | Replication RCT | Banner + feed message | Validated turnout | ITT +0.24 pp (CI +0.03 to +0.44); Wald estimate for those who logged in 0.35 pp; about 90,000 direct plus 180,000 friend votes | 14.46 million treated vs 150,139 control | Estimates expected smaller in high-salience elections; the authors say so |
| Green & Gerber handbook overview (2016) [text] | US, many | Reviews of 100s of GOTV RCTs | Canvassing, mail, calls | Turnout | Canvassing 7.1 pp (SE 2.2, six sites); mail about 0.75 pp per piece pooled; social-pressure mail 2.3 pp pooled (one arm 8.1 pp); typical non-partisan mailer under 0.5 pp | Pooled | Low-salience elections; contact rates matter |
| Mann & Haenschen 2024, Electoral Studies, doi:10.1016/j.electstud.2023.102729 [abstract] | US | Meta-analysis by salience | Canvass, phone, mail, SMS | Turnout | Effects attenuate 33% to 62% from low- to high-salience elections | Pooled | Sizes by tactic are in the paper, not in the abstract I read |
| Enikolopov, Petrova & Zhuravskaya 2011, AER, doi:10.1257/aer.101.7.3253 [abstract] | Russia 1999 parliamentary | Natural experiment (TV signal availability, conditional on observables) | Independent national TV channel, reached three-quarters of the population | Vote, turnout | Government party vote -8.9 pp; opposition +6.3 pp; turnout -3.8 pp | Aggregate | Upper bound for a mass medium over a long period with a captured information environment; not a one-sided broadcast to co-partisans |

- Kalla & Broockman's two exceptions to null effects (unusually unpopular positions with heavy targeting; early contact with immediate measurement, which decays) — [Kalla & Broockman text](https://escholarship.org/content/qt103775sx/qt103775sx.pdf)
- A 2016 working-paper summary of Green and Gerber on mail: "pooling all mail studies shows about 3/4 of a pp" — [Gerber & Green Handbook chapter](https://www.povertyactionlab.org/sites/default/files/research-paper/Gerber%20Green%20Handbook.pdf)
- Brazil-specific causal evidence on information exposure: Araújo & Gatto (2021, BJPS) use biometric ID glitches in 2018: voting machines still open when results were announced gave the frontrunner +5.69 pp in round 1 and +11.76 pp in round 2 (1,024 treated machines of 454,490, 0.24%); also a bandwagon (conversion) effect, not strategic voting — [BJPS](https://www.cambridge.org/core/journals/british-journal-of-political-science/article/casting-ballots-when-knowing-results/2EAC5C8375FE34BA6E92B5FF4D896B25). Relevance: late-voting information about who is ahead can move votes, which is a competing explanation for any round-to-round swing.

### Inferences
- A single ad or contact moves vote choice by under about 1 pp and often by 0. A 1.8 pp national net shift is 2.5 times the Coppock et al. point estimate and 3 times Kalla & Broockman's pooled contact estimate, per treated person, so it would require near-universal exposure to a treatment as strong as the best US estimates.
- The doses differ: a WhatsApp channel delivers repeated messages for weeks; Coppock's is one ad. Repeated exposure is the main reason the US estimates may understate it, but Aggarwal (8 months, millions of impressions) still found no average turnout effect.

### Gaps
- Aggarwal's vote-choice estimate and CI were not in the abstract; I did not open the full paper.
- Bond 2012 itself was not read; numbers are from the 2017 replication paper and Smithsonian/Time summaries.

## 2. Platform effects on votes (deactivation, rollout and instrument designs)

### Takeaway
Experiments that remove a platform for weeks find precisely estimated near-zero effects on turnout and polarisation and, at most, a vote-choice effect of about 1 pp in a self-selected sample. Quasi-experimental county or region rollouts find larger effects (about 0.2 pp of vote share per 10% more Twitter users; trust in government falling with 3G), but these are long-run exposure effects on a whole information environment.

### Cited Findings

| Study | Country / election | Design | Treatment | Outcome | Estimate | N | Main caveat for Brazil 2026 |
|---|---|---|---|---|---|---|---|
| Allcott, Gentzkow, Mason, Wilkins, Barberá 2024, PNAS, doi:10.1073/pnas.2321584121 [full text via PMC] | US 2020 | RCT: 6-week deactivation | Facebook (19,857 users) and Instagram (15,585 users) access removed | Turnout; vote; participation | Turnout: CI rules out effects above about 1.6 pp either way. Facebook deactivation on "Trump vote" (net votes variable): -0.026 units (95% CI -0.046 to -0.005; p=0.015, q=0.076, above the preregistered threshold). SI two-party vote share equivalent within sample: 1.16 pp. Participation index -0.167 SD (Facebook), -0.090 SD (Instagram) | 19,857 + 15,585 | Self-selected volunteers (paid to deactivate); authors say it cannot be extrapolated; self-reported vote |
| Allcott et al. 2020, AER, doi:10.1257/aer.20190658 [abstract] | US 2018 midterm | RCT, 4-week Facebook deactivation | Facebook | News knowledge, polarisation, well-being | Reduced knowledge and polarisation; vote not the focus | — | Shows platforms change information and attitudes more than votes |
| Guess et al. 2023, Science (algorithmic feeds), doi:10.1126/science.abp9364 [abstract] | US 2020 | RCT, 3-month chronological vs algorithmic feed | Feed ranking | Polarisation, knowledge, attitudes | Large on-platform changes, no significant change in polarisation, knowledge or key attitudes | not in abstract | No turnout or vote outcome in abstract |
| "Reshares" paper, Science 2023, doi:10.1126/science.add8424 [abstract; I did not confirm the author list] | US 2020 | RCT, 3-month removal of reshares | Reshares | Beliefs, polarisation | Removes political news exposure and news knowledge; no significant effect on polarisation or attitudes | not in abstract | Same |
| Fujiwara, Müller & Schwarz 2024, JEEA 22(3):1495-1539 [NBER WP 28849 text; DOI not checked] | US 2016 and 2020 | IV: 2007 SXSW early Twitter adopters | 10% more Twitter users in a county | Republican presidential vote share | -0.21 pp for a 10% increase (2016; 2020 nearly identical); implied persuasion rates 8.6% (2016) and 9.4% (2020); limited effects on Congress | county level | Correlation with ideology of Twitter content, long exposure; ecological; authors note Trump-backlash reading |
| Guriev, Melnikov & Zhuravskaya 2021, QJE 136(4):2533-2613, doi:10.1093/qje/qjaa040 [search-snippet only, [secondary]] | 120 countries, 2008-17 | Staggered 3G rollout (lightning-strike instrument for coverage) | 3G coverage | Confidence in government, vote | One working-paper draft: confidence in national government -2.5 pp from mean 51%; VoxEU column describes about -6% relative for zero-to-full coverage; populist opposition vote up; effect absent where internet is censored | — | Versions disagree on magnitudes; I could not read the QJE text. Treat as direction only |
| Enikolopov, Makarin & Petrova 2020, Econometrica 88(4):1479-1514, doi:10.3982/ecta14281 [abstract via SSRN] | Russia 2011 | IV: city of origin of VK founder's classmates | 10% higher VK penetration | Protests | +4.6% probability of a protest, +19% number of protesters; increased pro-government support; works via lower coordination costs | city level | Protest, not vote |
| Bessone, Campante, Ferraz & Souza (NBER WP 30306, 2022) [abstract+text] | Brazil, 2011-14 legislature | Event study / DiD on staggered 3G rollout, Callaway-Sant'Anna check | 3G in a municipality | Politicians' behaviour | Facebook mentions +15.7%; likes/shares/comments +26.3/25.5/21.0%; speech mentions -4%; politicians post more in places with large prior vote share | municipalities, 2011-14 | Outcome is politician behaviour, not votes; shows digital channels are used to consolidate core supporters |
| Enikolopov, Petrova & Zhuravskaya (2011) | see section 1 | | | | | | |

- Zhuravskaya, Petrova & Enikolopov (2020, Annual Review of Economics): the review you named. I did not open it. [unverified]

### Inferences
- The only experiment on the platform effect during an election that reports a vote estimate (Allcott 2024) finds a point estimate near 1 pp in the sample and a null by the preregistered standard. Even if one took the point estimate at face value, it describes removing a whole platform used for hours daily, not one channel.
- Quasi-experimental estimates per exposure unit (0.2 pp per 10% more users) mean that roughly doubling a network's reach changes vote share by about 1 to 2 pp, but only where the network content leans one way and over years.

### Gaps
- Guriev et al. final published numbers; Fujiwara et al. DOI and standard errors; Annual Review chapter.

## 3. WhatsApp specifically

### Takeaway
The few causal WhatsApp designs find real but modest effects on knowledge or preferences and null effects on belief accuracy and polarisation in short windows. The only randomised study of party WhatsApp groups (Carney, India) finds a preference shift of about 0.2 SD, concentrated in moderates. I found no causal estimate of a WhatsApp effect on vote shares in Brazil 2018 or 2022.

### Cited Findings

| Study | Country / election | Design | Treatment | Outcome | Estimate | N | Main caveat |
|---|---|---|---|---|---|---|---|
| Carney, "The Effect of Social Media on Voters: Experimental Evidence from an Indian Election" (job-market paper, Jan 2022; publication status unknown) [text]: https://scholar.harvard.edu/files/carney/files/carney_jmp.pdf | India, Tamil Nadu 2021 state election | RCT: random invitation to party WhatsApp groups (full group vs party-content-only vs control) | Join a party's constituency group (groups about 94 members) for about four weeks | Index of party and leader ratings; news knowledge | Preference: relative rating of assigned party +0.20 SD (SE 0.08) among baseline moderates; knowledge +0.17 SD (SE 0.07); party-only arm effects smaller than full group | 3,056 recruited via Facebook ads; 49% of those reaching the link clicked; 83% endline | Effects on ratings not on vote; self-selected volunteers; peer interaction drove effects, which a one-to-many broadcast lacks |
| Ventura, Majumdar, Nagler & Tucker 2025, Journal of Politics, doi:10.1086/737172 [abstract; numbers [secondary]] | Brazil 2022 | RCT, 3-week WhatsApp multimedia deactivation | No auto-download, no media | Recall of false rumours; belief accuracy; polarisation; well-being | Rumour recall -0.38 SD [secondary]; no significant change in belief accuracy, polarisation or well-being | more than 700 [secondary] | Short window; no vote outcome; users self-selected |
| Bowles, Larreguy & Liu (APSR 2025, "Sustaining Exposure to Fact-Checks") [secondary: J-PAL summary] | South Africa | 6-month WhatsApp fact-check RCT | 3 fact-checks twice weekly | Misinformation discernment | +0.12 SD (text), +0.14 SD (empathetic podcast) | rolling sample | No vote outcome |
| Badrinathan 2021, APSR, doi:10.1017/S0003055421000459 [secondary: search summary] | India, Bihar 2019 | Field experiment | One-hour in-person media literacy training | Identification of misinformation | Average effect not distinguishable from zero; BJP supporters less likely to flag pro-attitudinal stories as false | 1,224 | Corrections, not persuasion |
| Chauchard & Garimella 2022, JQD:DM, doi:10.51685/jqd.2022.006 [abstract] | India, Uttar Pradesh | Descriptive | 533 party-worker threads, about 36,000-40,000 images coded | Content type | Few hateful or misinformed posts; most content not classifiable as partisan; largest share phatic or entertainment | 533 threads | Descriptive; authors "remain entirely agnostic" on effects |
| Mont'Alverne et al. 2025, International Journal of Press/Politics, doi:10.1177/19401612241292700 [text excerpt] | Brazil 2022 | Panel: web tracking of 2,200 users plus 4 survey waves, within-person models | Partisan news brands | Vote choice, social polarisation | No significant within-person effects on vote for Lula (beta 0.01, p=.55) or Bolsonaro (beta -0.03, p=.25) | 2,200 | Observational; covers web news, not WhatsApp content |
| HKS Misinformation Review 2023, Brazil 2022 survey (authors not confirmed) [text excerpt] | Brazil 2022 | Two-wave survey, N=1,600 then 1,328 | Joining political WhatsApp groups before election | Belief in electoral misinformation | Strongest predictor of misinformed beliefs; authors refuse causal claims | 1,328 | Correlational |

- A 2025 panel study of Brazil 2022 (three waves, W1=1,600) finds political talk in messaging groups is associated with trust in election results with small coefficients (beta about 0.045, -0.043; Bolsonaro voters differ), correlational — [Rossini, Mont'Alverne & Kalogeropoulos, Journal of Elections, Public Opinion and Parties](https://www.tandfonline.com/doi/full/10.1080/17457289.2026.2701896)
- A Brazilian pre-registered experiment in Nov/Dec 2024 (N=601) found subscribing to Globo WhatsApp channels did not change belief in misinformation or trust, but reduced news fatigue — [Mont'Alverne, Rossini & Kalogeropoulos, New Media & Society 2026](https://doi.org/10.1177/14614448261467150). Relevant because it is a WhatsApp channel (one-to-many) treatment.

### Inferences
- Carney is the closest design to a partisan WhatsApp mobilisation and finds a moderate-sized effect on preferences (0.2 SD, in moderates only), not on votes. The broadcast-only arm had smaller effects than the group with peer discussion, so a one-to-many channel is the weaker version.
- Brazil 2018/2022 evidence on a WhatsApp vote effect is correlational. I found no causal estimate. A claim that WhatsApp "decided" a Brazilian election has no experimental or quasi-experimental support in what I found.

### Gaps
- Not opened: Garimella & Eckles, Resende et al. (2019), Machado et al. (2019), Evangelista & Bruno (2019), Rossini et al. 2021, Soares et al. 2021. Listed by name from the brief or the HKS text, [unverified]. Evangelista & Bruno and Machado et al. are descriptive/network studies of 2018 as far as I recall; I did not verify.
- No study found linking 3G/4G/broadband rollout to Bolsonaro's 2018 vote; a search returned only descriptive pieces. No causal design found for influencers or digital "armies" in Brazil.

## 4. Mobilisation vs persuasion: selective exposure and relational organising

### Takeaway
One-to-many partisan channels are expected to reach mostly co-partisans, so their effect is more plausibly mobilisation and reinforcement than conversion. Peer-to-peer ("relational") contact shows the largest per-contact effects, but only in small samples with wide intervals.

### Cited Findings
- Schein et al. 2021 (WWW), Outvote friend-to-friend texting, 2018 US midterms: complier average causal effect 8.3 (95% CI 1.2 to 15.3), units presumed pp, restricted to subjects with reliably measured turnout — [paper](https://www.cs.columbia.edu/~blei/papers/ScheinVafaSridharVeitchQuinnMoffetBleiGreen2021.pdf) [abstract only via search summary; unit and exact estimate should be checked before citing]. The authors call it a single study; the summary compares it with under 1 pp for mass texting.
- Green & McClellan, "Turnout Nation" (relational organising): I found no verified result; [unverified].
- Bessone et al. (section 2): politicians use social media to shore up places where they already have a large vote share — [NBER](https://www.nber.org/papers/w30306). This is evidence that digital channels target the base, not a measure of who receives them.
- Aggarwal et al. found turnout effects of opposite sign for Biden leaners (+0.4 pp) and Trump leaners (-0.3 pp): a persuasion-intended campaign had differential mobilisation effects — [abstract](https://doi.org/10.1038/s41562-022-01487-4).
- Mont'Alverne et al.: partisan-brand use correlates with social polarisation between people but not within a person over the campaign — [IJPP](https://journals.sagepub.com/doi/10.1177/19401612241292700).
- Carney: horizontal interaction among members is key; the party-messages-only arm had smaller effects — [JMP](https://scholar.harvard.edu/files/carney/files/carney_jmp.pdf).

### Inferences
- A channel with 10.9 million followers that are overwhelmingly supporters should act through (a) turnout of low-propensity co-partisans (0.2 to 0.4 pp per reached person in the US digital estimates), and (b) forwarding to non-followers. Only (b) is persuasion, and no verified study quantifies the forwarding multiplier for a broadcast channel. Bond/Jones indirect effects (about 0.5 to 1 indirect voter per direct voter) are the nearest benchmark.

### Gaps
- I found no verified direct measurement of the partisan composition of a Brazilian WhatsApp broadcast audience. No verified result for Turnout Nation.

## 5. Round-to-round dynamics in Brazil and comparative runoffs

### Takeaway
Before 2026 the first-round leader won every Brazilian presidential runoff, but runoffs usually narrow the leader's margin, and in Latin America the first-round runner-up wins about one runoff in three, rising to more than half when the first-round lead is under about 6 to 7 pp. A 5 to 6 pp first-round deficit being overturned is therefore within the observed range. (The first-round 2026 figures below are from press, other researcher's scope.)

### Cited Findings
- Brazil 1989 to 2022 (secondary, DW): the first-round leader never lost a presidential runoff in the six runoffs from 1989 to 2018; Lula trailed Collor by 13.3 pp in round 1 in 1989, gained 29.8 pp between rounds and lost by 6; Haddad trailed Bolsonaro by 16.75 and finished just over 10 behind; Dilma led Aécio by 8 in 2014 and won by 3.2; Alckmin in 2006 was the only candidate to lose votes between rounds — [DW, 24/10/2022](https://www.dw.com/pt-br/elei%C3%A7%C3%A3o-presidencial-nunca-teve-virada-no-segundo-turno/a-63524154)
- Margin movements (secondary, Substack): 2014 Dilma's first-round lead 8.04 narrowed to 3.3; 2022 Lula's 5.2 narrowed to 1.8; in 2006 Lula's lead widened from 7 to 22 — [Uncia Capital](https://unciacapital.substack.com/p/brazil-sunday-sunday-sunday)
- 2026 (secondary, consultancy): Flávio led the first round with 47.03% and lost; Lula's margin 3.58 pp — [Henrichs Consultoria](https://henrichsconsultoria.com.br/analises/raio-x-2-turno-2026/en/). First reversal in Brazilian presidential history if correct. Consistent with the 51.79/48.21 you gave.
- Latin America since 1978, 60 runoffs: first-round result reversed in 20 (33.3%); average first-to-second gap 9.7 pp; among 21 runoffs with gap under 6.7 pp, reversal in 12 (57.1%); over 6.7 pp, 8 of 39 (20.5%); turnout fell from 70.3% in round 1 to 68.6% in round 2 on average, but rose in most reversals — [International IDEA, Zovatto & Liendo, 2023](https://www.idea.int/news/argentina-camino-al-balotaje-tendencias-y-paralelismos-en-america-latina) [think-tank source]
- CELAG, last decade, 24 Latin American runoffs: leader won 13 (54.2%); with a lead under 5 pp the leader won 2 of 6 — [CELAG](https://www.celag.org/quien-gana-en-segunda-vuelta-en-latinoamerica/) [think-tank source; counts differ from IDEA's]
- Uruguay's Chasquetti, 75 runoffs in 13 countries 1965-2024: leader won again in 49 (65%), reversal in 26 (35%) — [la diaria](https://ladiaria.com.uy/elecciones/articulo/2024/11/segunda-vuelta-presidencial-y-reversion-del-resultado/)
- Substack compilation of 61 two-round elections (47 Latin America, 14 Europe): 22 comebacks (36%); average deficit overturned about 6 pp; largest 18.81 (Peru 2016) — [Uribe Henao](https://sergiouribehenao.substack.com/p/comeback-elections-in-two-round-presidential) [not peer reviewed]
- Passarelli & Bergman 2023 (Politics, SAGE): dataset of 423 elections in 73 countries with comebacks; I read only the abstract and did not extract frequencies — [abstract](https://journals.sagepub.com/doi/10.1177/14789299221132441)
- Vote-transfer estimation in Brazil: Fleischer's 1989 municipal aggregate regression (N=4,575) found Brizola-to-Lula transfers near total (62% in one reading) and Maluf-to-Collor about 22%; transfers not "total" — [Fleischer, Revista de Ciências Humanas UFSC](https://periodicos.ufsc.br/index.php/revistacfh/article/download/23526/21184). Kamakura (Revista de Administração Contemporânea) estimates Markov transition matrices from 2002-2014 results, e.g. 2014: Marina voters to 44% Dilma / 54% Aécio — [SciELO abstract](https://www.scielo.br/j/rac/a/T3Zc4d9bqTD79VghLBCVgZb/abstract/?lang=pt)
- A 2026 pre-runoff forecast using ecological inference on section-level 2014, 2018, 2022 data: backtest mean absolute error 1.11 pp nationally; median 47.9% Lula / 52.1% Flávio, 95% interval 44.6 to 51.3 for Lula, Lula winning in 12.1% of 20,000 simulations; abstract says "sem identificar transferências individuais nem efeitos causais" — [RECIMA21, doi:10.47820/recima21.v7i11.9424](https://doi.org/10.47820/recima21.v7i11.9424) [abstract only]. The actual outcome (Lula 51.79%) is outside its 95% interval's upper bound of 51.3, so the transfer-matrix approach under-predicted the swing by about 0.5 pp beyond the interval and about 3.9 pp from its median; useful as a measure of how much round-to-round movement the historical matrices did not anticipate.
- Methods and biases: Goodman regression gives unbiased estimates only when there is no aggregation bias (parameters uncorrelated with the regressor); King's EI and R×C models are also not immune; bounds do not guarantee closeness to the truth; district estimates can mislead when used as outcomes — [Cho & Gaines-type critique, "The Limits of Ecological Inference" (author attribution inferred from host, not confirmed)](https://tam.cas.vanderbilt.edu/papers/bkajps.pdf); [Greiner & Quinn, JRSS A, doi:10.1111/j.1467-985x.2008.00551.x](https://doi.org/10.1111/j.1467-985x.2008.00551.x); [King, A Solution to the Ecological Inference Problem](https://gking.harvard.edu/files/ei-book.pdf)
- Abstention and an empirical check: Audemard (2024) uses observed non-voter shares in both rounds to test and constrain ecological-inference transfers in a two-round municipal election — [Bulletin de Méthodologie Sociologique, doi:10.1177/07591063241236062](https://doi.org/10.1177/07591063241236062)

### Inferences
- The size of the 2026 swing (leader Flávio +5 to 6 pp in round 1 to Lula +3.58 in round 2, if the first-round figures hold) is about 9 pp of margin movement, within what Brazil did in 2014 (4.7 pp of narrowing) plus the larger Latin American comebacks (average 6 pp deficit overturned). A swing of this size is not rare in the region, and requires no special causal channel.
- Because vote shares among valid votes in the runoff include the allocation of ~first-round third-place voters and abstainers, the 1.8 pp "net shift" has to be compared with the transfer variance, not with zero. The RECIMA21 miss (3.9 pp from median) shows historical matrices have errors of that order.
- Do not use Goodman or plain EI as a causal test of the channel: aggregation bias correlated with where the channel's followers live (urban, Northeast, young) would produce the same pattern as a causal effect.

### Gaps
- No peer-reviewed Brazilian study of runoff reversals or abstention change between rounds found beyond Fleischer 1989 and Kamakura; frequencies above rely on think-tank and newsletter counts that disagree (IDEA 33%, Chasquetti 35%, Uribe Henao 36%, CELAG 46%).
- Nicolau and other Brazilian electoral-behaviour work (e.g., Opinião Pública 2014 on the 2010 first round) found by search, not read for round-to-round transfers.

## 6. Polling-movement benchmarks

### Takeaway
Poll errors, not poll movements, are what the literature quantifies: the mean absolute error of the poll average is about 2 pp on the eve of an election and about 3 pp 50 days out, which bounds how reliably any final-weeks movement can be distinguished from poll error.

### Cited Findings
- Jennings & Wlezien 2018, Nature Human Behaviour, doi:10.1038/s41562-018-0315-6: 30,916 polls, 351 elections, 45 countries, 1942-2017. Mean absolute error about 4 pp at 150-200 days, about 3 pp at 50 days, under 2 pp on election eve; final-week mean absolute error 2.1% (2.0% since 2000); presidential elections 5.9 pp at 200 days vs 3.3 for legislative — [Southampton eprint of the paper](https://eprints.soton.ac.uk/421260/1/JenningsWlezien_PollingErrors.pdf)
- Brazil 2022 (secondary): polls had shown Lula up to ten points ahead before round 1; Bolsonaro finished 5.23 pp behind (6 million votes) — [DW](https://www.dw.com/pt-br/elei%C3%A7%C3%A3o-presidencial-nunca-teve-virada-no-segundo-turno/a-63524154)

### Inferences
- Between first and second round, observed margin movement in Brazilian presidential runoffs ranged from 4.7 pp of narrowing (2014: 8.04 to 3.3) to 3.4 pp (2022: 5.2 to 1.8) to a 15 pp widening (2006), per the secondary sources above. A 1.8 pp net shift is smaller than the typical absolute margin change between rounds and smaller than the poll error at 50 days.

### Gaps
- I did not find a source for the average movement of a two-candidate national margin in the last three weeks (Jennings & Wlezien report error, not movement). No Brazilian poll-movement study found.

## Synthesis: what range of effect is plausible

(i) Vote choice. Per treated person, the best US estimates are 0 to 0.7 pp (Kalla & Broockman 0.58, CI -0.50 to 1.66; Coppock et al. 0.7, SE 0.7). Platform-level quasi-experiments give 0.2 pp per 10% more Twitter users (Fujiwara et al.) and about 1 pp in a self-selected deactivation sample (Allcott 2024, not significant at the preregistered threshold). The WhatsApp group experiment (Carney) found about 0.2 SD in preference ratings among moderates. Large effects (8.9 pp in Russia 1999) come from a whole national TV channel's presence in an environment without competing sources.

Back-of-the-envelope (my arithmetic, assumptions marked): if the channel's 10.9 million followers are about 7% of an electorate of about 155 million (the electorate size is my assumption, not checked), a net 1.8 pp shift of valid votes would need an average conversion of about 26 pp among everyone reached, even if all were non-supporters. Persuasion rates in the best-identified field work are 0.1 to 0.7 pp (contact) and about 9% in Fujiwara et al.'s long-run Twitter effect. Followers who are already co-partisans cannot be converted, so the required effect among genuinely persuadable followers is higher still. Effects through forwarding to non-followers would need a multiplier that no verified study measures.

(ii) Turnout. Digital mobilisation effects per reached person are 0.2 to 0.4 pp (Bond 0.39, Jones 0.24 ITT / 0.35 Wald, Aggarwal +0.4 among supporters), falling by a third to about two-thirds in high-salience elections; precisely estimated nulls for platform removal (CI within about 1.6 pp). Peer-to-peer texting is the one design with a large point estimate (8.3 pp, CI 1.2 to 15.3), from a single app. For a 7% reach and 0.4 pp turnout lift among co-partisans only, the net contribution would be about 0.03 pp of the electorate; even at 8 pp it would be about 0.6 pp, and that needs the whole reached audience to be new voters for Lula.

Conclusion for the study: on the verified literature, an effect big enough to decide a 3.58 pp margin by itself is at the extreme upper tail of what mass digital campaigns have been shown to do, and the observed first-to-second-round swing is within the normal range for Latin American runoffs. The literature cannot rule out a smaller contribution (a few tenths of a pp) combined with other factors. All estimates above come from different countries, doses and outcomes; none is a Brazilian estimate of a WhatsApp broadcast channel's effect on votes.

## Unverified or not opened
- Zhuravskaya, Petrova & Enikolopov (2020, Annual Review of Economics) — not opened.
- Garimella & Eckles; Resende et al. 2019; Machado et al. 2019; Evangelista & Bruno 2019; Rossini et al. 2021; Soares et al. 2021 — named, not opened.
- Green & McClellan, Turnout Nation — no verified result.
- Bond et al. 2012 full text; Guriev et al. final numbers; Fujiwara et al. standard errors and DOI; Aggarwal vote-choice estimate.
- Schein et al. unit of the 8.3 estimate (taken as pp from a search summary).
- All 2026 first-round figures (Flávio 47.03%; margin 3.58) are from a consultancy page, outside this brief's scope.
- The Brazilian runoff reversal counts come from think-tank and newsletter sources that disagree with each other.
