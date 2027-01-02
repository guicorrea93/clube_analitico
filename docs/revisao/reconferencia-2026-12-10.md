# Reconferência da revisão de 03/12 (5ª rodada, 10/12/2026)

Cinco coletas disseram ter terminado o plano de 03/12: Brasil, América do Sul, Europa, Oceania e Ásia. Os ids abertos
delas foram conferidos de novo, por 9 revisores (grupos BR1 a BR3, SA1, SA2, EU1, EU2, OC e AS). Duas competições novas
foram revisadas pela primeira vez: a 2ª divisão paraguaia (`par-2`) e o Campeonato Húngaro (`hun-1`).

**Onde se conferiu:** no PACOTE (`data/coleta/<slug>/pacote/`) e no código. O banco está incompleto (o agente 1 só
reconstrói quando todas as coletas terminarem) e o site ainda mostra os dados antigos. Por isso "corrigido" quer dizer
"certo no pacote"; a nota diz "banco/site: falta recarga". A conferência do banco e do site fica para depois da recarga.

**Regressão:** cada revisor comparou o pacote de 03/12 (commit `fd10782e`) com o atual, edição por edição (campeão, vice,
3º, jogos, gols, datas, clubes). Mudança sem explicação virou achado novo (RC5-001 a RC5-054).

CONCACAF e África terminaram mais tarde no mesmo dia e foram reconferidas na etapa 2 (seção 8). O agente 1 terminou em
11/12; a reconferência dele e a conferência do banco e do site estão na seção 9.

## 1. Resultado

| Grupo | Agente | Ids | Corrigido | Aberto | Não é erro | Novos |
|---|---|---|---|---|---|---|
| BR1 (RJ, RS, PR, MG, SC, GO) | coleta Brasil | 69 | 50 | 19 | 0 | 11 |
| BR2 (BA, CE, AL, AM, PE, MT, PA) | coleta Brasil | 54 | 37 | 14 | 3 | 8 |
| BR3 (SP, A2, Série C, Copa, clubes) | coleta Brasil | 35 | 24 | 11 | 0 | 3 |
| SA1 (1ªs divisões) | coleta América do Sul | 64 | 43 | 21 | 0 | 6 |
| SA2 (Bolívia, Venezuela, 2ªs, copas) | coleta América do Sul | 73 | 50 | 20 | 3 | 7 |
| EU1 (TUR, GRE, CYP, POL, SUI, NOR, DEN, BEL) | coleta Europa | 54 | 48 | 5 | 1 | 5 |
| EU2 (SCO, NED, GDR, CZE, TCH, AUT, antigas) | coleta Europa | 57 | 46 | 8 | 3 | 6 |
| OC (9 ligas) | coleta Oceania | 14 | 13 | 1 | 0 | 4 |
| AS (5 ligas) | coleta Ásia | 25 | 22 | 3 | 0 | 4 |
| **Total** | | **445** | **333** | **102** | **10** | **54** |

Revisões novas: `par-2` 22 achados (5 altos; relatório `par-2.md`) e `hun-1` 24 achados (4 altos; relatório `hun-1.md`).

`achados.csv` depois da etapa 1: 1.396 achados, 523 abertos (79 altos), 749 corrigidos, 124 `nao-e-erro`. Abertos por
agente: banco e painel 140 (não reconferido), CONCACAF 117 e África 67 (não reconferidos), América do Sul 75, Brasil 66,
Europa 46, Ásia 7, Oceania 5. A nota de cada id está no fim de `o_que_a_fonte_diz` ("RECONF 10/12: ...").

## 2. Regressões (o que as correções pioraram)

Conferidas uma a uma no pacote pelo revisor principal (amostras abaixo):

| Id | Onde | O que piorou |
|---|---|---|
| RC5-002 a 004 | Carioca 2000, Gaúcho 1978/1980/1995, Mineiro 1973/1982 | `sem_repetidos` (coleta/comum/rsssf.py) apaga o jogo de volta quando ida e volta têm placar espelhado e a mesma data. Gre-Nal 1980: 4 jogos em 03/12, 3 hoje |
| RC5-012 | Baiano 1916 | vice virou Internacional de Cricket (8 pts); o Fluminense (11 pts) caiu para 4º |
| RC5-013 | Cearense 1946 | vice trocou de Ferroviário para Ceará |
| RC5-014 | 13 estaduais | eliminados do mata-mata ordenados pelos pontos da semifinal (contra a D-02); 3º mudou em ~70 edições (CE 2004: Limoeiro, 27 pts, de 3º para 6º) |
| RC5-005, 006 | Carioca 1907, Mineiro 1956 | título dividido com "vice" para o 3º (contra a D-07) |
| RC5-007, 008 | Catarinense 1964/1966, Paranaense 1964 | vices trocados sem fonte (Metropol; Cambará) |
| RC5-001, 020 | Carioca 1999 | o Cabofriense de 1999 passou para o cadastro do clube licenciado em 1993 |
| RC5-023 | Equatoriano 1972 | o campeão Emelec caiu para 3º na tabela (desempate do 2º lugar lido como fase) |
| RC5-029 | Venezuelano 1969 | vice mudou de Valencia para Deportivo Italia |
| RC5-024, 030, 031, 035 | Chile 2020, Venezuela 2020, Copa Venezuela, Uruguai 2ª 1953 | rebaixados perdidos, fases fundidas, datas fora do ano, vice sem nota |
| RC5-041 | Tcheco | 20 datas impossíveis ("2000-01-82"): o leitor lê "[Janda 82]" como data |
| RC5-047 | Taiti 2003/04 | Vénus x Pirae ganhou a data 26/10/2003 (o certo é 15 ou 16/11) |
| RC5-051 a 053 | Arábia, Emirados, Irã | `ano_na_temporada()` empurra ~350 jogos para o ano seguinte (Irã 1998/99: 103/137 em 03/12, 8/232 hoje) |

## 3. Altos que continuam abertos (das coletas reconferidas)

- Brasil (8): BRARJ1-002 (Carioca 1921-1923, Série B acima da A), BRASC1-004 (W.O. de 1976 voltou a 1-1), BRAL1-003
  (Alagoano 2008, jogos anulados do Penedense voltaram pelo ogol), BRPA1-002 e 003 (Paraense 2003-2007, ano errado e jogos
  em dobro na preliminar), RC5-008, RC5-012, RC5-013.
- América do Sul (18): UY-006, CO-004, EC-004, PE-003, CH-007, BOL1-001, BOL1-002, VEN1-001, ARG2-001, ECU2-003 (estes
  quatro: faltam as notas das decisões D-54, D-26 e D-29 f), RC5-023, RC5-025 (Paraguaio 1998-2007 sem a tabela da
  temporada), RC5-029, PAR2-001 a 005.
- Europa (4): HUN1-001 a 004 (Húngaro, ainda fora do banco).
- Ásia (3): RC5-051 a 053.
- Oceania: nenhum.

## 4. Código comum: o que está feito e o que falta

| Coleta | Bloco "Antes da próxima coleta" de 03/12 | O que falta (novo) |
|---|---|---|
| Brasil | feito, menos o item 6 (nomes: CL4-012, CL4-022) | `sem_repetidos`; ordem dos eliminados; vice com co-campeões; ogol trazendo jogos cancelados |
| América do Sul | parcial | D-02 (`ordem_final.py`) no par-1, per-1, arg-1 e uru-1; leitor de datas com intervalo ("[May 27-30]") e com texto sem vírgula; rebaixados ("Relegation Playoff"), `acerta_grupos()` e desempates somados (par-2) |
| Europa | parcial | punição só da RSSSF no gre-1, tur-1, bel-1; trava de datas no `testar_carga.py` da Europa; leitor do cze-1; rebaixado por ausência, mando ogol x matriz e punição sem 3ª fonte (hun-1) |
| Oceania | feito | leitor de datas com texto no colchete (`rsssf_oce.py`) |
| Ásia | parcial | `ano_na_temporada()` (datas_rsssf.py); `ler_jsl.py` do Japão fora da função comum |

## 5. O que deu certo

- Os graves antigos mais pesados estão corrigidos no pacote: col-1 recuperou os 118 jogos (RC4-002), os vices do
  Italiano antigo (RC4-004) e o mando da volta (RC4-005: de 2.401 pares para 12), Nova Caledônia 1998, as tabelas dos
  Emirados, a Grécia pela D-32 b, a Holanda pela D-40.
- D-60: os jogos completados pelo Futebol Nacional em PE, BA, CE, SC e GO batem com a fonte em placar e data, sem jogo em
  dobro (ficaram incompletos BA 1954 e 1996, PE 1984 e 1987).
- As datas novas da Nova Zelândia (937) batem com o soccerassociation.com; os 4 placares trocados fecham as tabelas.

## 6. Decisões novas

D-67 a D-74 em `decisoes-guilherme.md`: estender a D-60 a RJ, RS, PR e MG; 2ª paraguaia (campeões antigos, vices
antigos); Húngaro (vaga vendida em 1999/00, Zugló, fase nacional amadora, Siófok 2003/04, tabela em temporada com fases).

## 7. Parecer por coleta

O recado de cada uma está em `recado-rc5-2026-12-10.md`. Em resumo: todas podem voltar a coletar depois de consertar as
regressões e o código comum da tabela 4. Oceania é a mais rápida (uma data e o leitor); Brasil, América do Sul e Ásia
têm regressões altas.

Arquivos: `revisao/rodada5/` (entregas dos revisores), `revisao/RC5/<grupo>/` (scripts e saídas), `revisao/RC5/mapa_ids.csv`
(id provisório de cada achado novo), `revisao/RC5/consolidar.py`.

## 8. Etapa 2: CONCACAF e África (10/12/2026)

As duas coletas terminaram o plano de 03/12 (CONCACAF no `de1f098e`, África no `2be0daa3`). Cinco revisores (CC1 a CC3,
AF1 e AF2) seguiram o mesmo método da etapa 1: pacote e código, regressão contra o `fd10782e`, varreduras.

| Grupo | Ligas | Ids | Corrigido | Aberto | Não é erro | Novos |
|---|---|---|---|---|---|---|
| CC1 | mex-1, usa-1, can-1, cuw-1 | 37 | 32 | 4 | 1 | 5 |
| CC2 | crc-1, hon-1, gua-1, slv-1 | 39 | 32 | 7 | 0 | 3 |
| CC3 | pan-1, jam-1, tri-1, sur-1, hai-1 | 41 | 35 | 5 | 1 | 9 |
| AF1 | ang-1, cod-1, sdn-1, egy-1, tun-1, alg-1 | 36 | 27 | 5 | 4 | 9 |
| AF2 | mar-1, rsa-1, nga-1, tan-1, mli-1, cmr-1, gha-1 | 31 | 25 | 5 | 1 | 7 |
| **Total** | | **184** | **151** | **26** | **7** | **33** |

Achados novos: RC5-055 a RC5-071 (CONCACAF) e RC5-072 a RC5-087 (África); mapa em `revisao/RC5/mapa_ids.csv`.

**Regressões conferidas pelo revisor principal no pacote:**

| Id | Onde | O que piorou |
|---|---|---|
| RC5-063 | Jamaica 2000/01 a 2012/13 | `classificacao_comum.d02()` soma os jogos dos desempates de fim de turno: 2012/13 tinha 33 jogos por clube em 03/12, hoje 38 a 40; o 3º virou Boys' Town (a página dá Portmore) |
| RC5-055, 056, 060 a 062 | Curaçao, México, Costa Rica, Guatemala, El Salvador | a regra "perdedor da repescagem não é rebaixado" tirou também quem a página diz que caiu (Curaçao: 44 marcas em 03/12, 24 hoje; Costa Rica 2021 Clausura: Limón FC perdeu a marca); `rebaixados_do_ano()` só lê "Relegated: A, B" |
| RC5-072, 073 | Egito 2019/20, Tunísia 2010/11 e 2019/20 | `acerta_anos()` põe no ano de início jogos da retomada (Egito 2019/20: 193 jogos em 2019; o certo é ~90) |
| RC5-079, 080 | Egito, RD Congo, Argélia, Angola, Tunísia | `_limpa_jogador()`: 45 apelidos sem a aspa final, ~40 autores válidos perdidos, lixo novo como jogador |
| RC5-081, 087 | África do Sul 1993, Tanzânia 2002 | rebaixado perdido; placar dado perdido |

Erros antigos que a regressão mostrou: México 1959/60 a 1965/66 com todos os jogos no ano de fim (RC5-057; 1962/63: 182 de
182 em 1963), pódios do Suriname 1969 e 1973/74 (RC5-066, 067), cabeçalho sem data que herda a data de cima em 7 ligas
africanas (RC5-083), "drw" fora do pacote (RC5-084).

**Altos abertos:** CONCACAF 10 (CRC1-012, GUA1-001, GUA1-007, SLV1-006, PAN1-005, JAM1-002, SUR1-002, RC5-063, RC5-066,
RC5-067); África nenhum.

**O que deu certo:** Trinidad e Haiti sem nada alto; os 7 altos de México, EUA, Canadá e Curaçao corrigidos; Clôture 2025/26
do Haiti confirmado pelo HaitiLibre (D-30); varreduras das ligas da CONCACAF de 03/12 para hoje: pan 150→3, jam 761→27,
tri 304→31, sur 655→37, hai 179→9. Na África, os altos todos no pacote, COD1-007 com 3ª fonte (Wikipédia fr 1971), nenhum
campeão ou vice trocado sem prova.

**TUN1-002:** a coleta disse que a "leitura estrita da D-61" foi combinada com o Guilherme; ele confirmou em 10/12 e o id
fechou como `nao-e-erro` (pedido: procurar as páginas da RSSSF no archive.org).

**Parecer:**
- CONCACAF: pode voltar a coletar (nca-1, que espera o Guilherme) depois de consertar `rebaixados_do_ano()`, `d02()`
  (desempates), os pódios do Suriname, os dois vices da Guatemala e o ano do México 1959/60 a 1965/66.
- África: pode voltar a coletar (civ-1, depois do ok do escopo) depois de consertar `acerta_anos()`, `_limpa_jogador()` e
  as duas regressões pequenas (RC5-081, RC5-087).

Recados: seções "Agente CONCACAF" e "Agente África" de `recado-rc5-2026-12-10.md`. Brutos: `revisao/rodada5/`
(`*_CC1` a `*_AF2`); scripts: `revisao/RC5/CC1` a `AF2`, `revisao/RC5/consolidar2.py`.

## 9. Agente 1 e conferência do banco e do site (11/12/2026)

O agente 1 terminou o plano de 03/12, refez o banco em 10/12 com todos os pacotes até `907e6cd4` e publicou o site
(`bc6a1b39` e `c208f36f`). Nenhuma coleta mudou pacote desde a reconferência de 10/12. Quatro revisores: P1 e P2 (os 140 ids
do agente 1), T1 (pacote x banco x painel, para os 484 "falta recarga") e T3 (varreduras e telas).

**Site = GitHub:** os 100 `dados/<slug>.js` e o `index.html` publicados são iguais aos do commit `c208f36f` (só o fim de
linha difere). **Banco = pacote:** em todas as tabelas, linha a linha, nas 100 competições (amostra do revisor principal:
col-1 23.536 jogos e jam-1 5.672 nos dois, edição por edição). **Painel = banco**, fora as transformações de propósito
(D-02, D-10, D-31, D-38, D-53, nome de exibição, nota sem fonte).

| Grupo | O quê | Ids | Corrigido | Aberto | Novos |
|---|---|---|---|---|---|
| P1 | agente 1: Brasil e temas comuns | 73 | 55 | 18 | 5 |
| P2 | agente 1: demais países (muitos escudos) | 67 | 26 | 41 | 5 |
| T1 | "corrigido no pacote, falta recarga" (7 coletas) | 484 | 483 | 1 (RSA1-006, tela) | 2 |
| T3 | varreduras (143 + 197 linhas) e 916 telas | — | — | — | 7 |
| **Total** | | **624** | **564** | **60** | **19** |

Achados novos: RC5-088 a RC5-106 (mapa em `revisao/RC5/mapa_ids.csv`). Os 112 altos corrigidos nas coletas estão certos no
banco; na tela, 110 ok e 2 com a parte de tela aberta (BRARS1-012 -> RC5-103; SDN1-003 -> RC5-104). Os 3 altos do agente 1
(PN4-001, PN4-002, BRMT1-004) estão corrigidos.

**No ar, do painel:** RC5-106 "GRUPO GRUPO A" em 438 edições (o `` da regex virou o caractere 0x08 no `index.html`;
conferido pelo revisor principal), RC5-089 Brasília em dois cadastros (regressão do CL-025; conferido no banco: clubes 43 e
1217), RC5-094 notas cortadas com ids internos (regressão), RC5-096 "Vantagem do campeão" sem campeão, RC5-092 "Melhor
ataque 0 gols", RC5-088 jogo a mais na Série B 1981. Restos de ids dados como feitos: SCO1-006, ARGCOPA-002, EN-009, IT-011,
AR-041. Não tocados: RC-003, A2-029, RC-005.

**No ar, das coletas:** a recarga levou ao site as regressões achadas em 10/12 (ex.: RC5-063 Jamaica 2012/13 com 38 a 40
jogos por clube), já nos recados. Novos, já no pacote: RC5-101 (Gaúcho 1979, 14 de Julho duas vezes), RC5-102 (Paranaense
1961-1964, dois Guarani num cadastro), RC5-100 (114 casos de clube com 2 jogos no dia, só no banco), RC5-091, RC5-095.

`achados.csv` depois desta etapa: 1448 achados, 336 abertos (43 altos, 146 médios, 147 baixos), 980 corrigidos,
132 `nao-e-erro`. Abertos por dono: América do Sul 75, banco e painel 73, Brasil 70, Europa 47,
CONCACAF 33, África 26, Ásia 7, Oceania 5.

**Parecer:** a carga é fiel e o site mostra o que os pacotes dizem. O agente 1 pode seguir com as recargas por pacote
quando as coletas consertarem, mas antes deve consertar o que está no ar do painel: RC5-106, RC5-089, RC5-094, RC5-096,
RC5-103 e RC5-104. Recado: seção "Agente 1 (banco e painel, 11/12)" de `recado-rc5-2026-12-10.md`; adendo para Brasil e
Europa logo abaixo dela. Brutos: `revisao/rodada5/` (`*_P1`, `*_P2`, `*_T1`, `novos_T3`); scripts: `revisao/RC5/P1`, `P2`,
`T1`, `T3`, `revisao/RC5/consolidar3.py`; telas dos altos: `revisao/RC5/T3/tela_T3.md`.

## 10. Reconferência dos consertos: CONCACAF e Ásia (15/12/2026)

As duas coletas mandaram os consertos do recado de 10/12 (CONCACAF `296d91d0` e `48550716`; Ásia `55f87865` e `e0afcd3a`).
Três revisores (CC4, CC5, AS2) conferiram no pacote, com regressão contra o pacote de `773deb0b` (o que está no banco e no
site; para as datas da Ásia, também contra o de 03/12).

| Coleta | Ids | Corrigido | Aberto | Novos |
|---|---|---|---|---|
| CONCACAF | 33 | 31 | 2 (RC5-055 Hubentut 2001/02; SUR1-003) | 13 (RC5-107 a 119) |
| Ásia | 7 | 6 | 1 (IRN1-007) | 1 (RC5-120) |

- **CONCACAF:** os 10 altos corrigidos. A Jamaica 2012/13 com 38 jogos está certa (conferido pelo revisor principal na jam2013:
  tabela final do Championship Playoff, Portmore 3º com 38 jogos e 58 pontos); o RC5-063 de 10/12 fecha. Nenhum rebaixado
  certo sumiu; entraram ~130, e a leitura nova errou em 6 (RC5-107: El Salvador 1989/90 marcou 3 clubes que jogam 1990/91,
  conferido no pacote; RC5-108 a 110 e 114: frases negadas). Regressões na Guatemala 1998/99 (RC5-111) e no Suriname
  (RC5-115, 116).
- **Ásia:** os 3 altos de datas voltaram aos números de 03/12 (Irã 1998/99: 103 jogos em 1998 e 137 em 1999), sem data fora
  da janela nem clube com 2 jogos no dia nas 5 ligas. A junção do Pas Hamedan dos anos 1970 com o de 2007 não tinha prova; o
  Guilherme decidiu em 15/12 separar (RC5-120).
- **Parecer:** as duas podem voltar a coletar depois dos consertos da seção de cada uma em `recado-rc6-2026-12-15.md`; a
  CONCACAF antes da próxima recarga do agente 1.

`achados.csv` em 15/12: 1462 achados, 313 abertos (30 altos, 141 médios, 142 baixos), 1017 corrigidos,
132 `nao-e-erro`. Abertos por dono: América do Sul 75, banco e painel 73, Brasil 70, Europa 47,
África 26, CONCACAF 15, Oceania 5, Ásia 2. Scripts: `revisao/RC6/<grupo>/`, `revisao/RC6/consolidar.py`;
brutos: `revisao/RC6/brutos/`.

## 11. Reconferência dos consertos: África, Europa e América do Sul, e três primeiras revisões (16/12/2026)

Seis revisores (AF3, AF4, EU3, EU4, SA3, SA4) conferiram no pacote, com regressão contra `773deb0b`; três fizeram a 1ª
revisão de competições novas (CIV1, CRO1, DOM1).

| Coleta | Ids | Corrigido | Aberto | Novos |
|---|---|---|---|---|
| África | 26 | 20 | 6 | 5 (RC5-121 a 125) |
| Europa | 47 | 34 | 13 | 7 (RC5-126 a 132) |
| América do Sul | 75 | 54 | 21 | 5 (RC5-133 a 137) |

| 1ª revisão | Commit | Achados | Altos | Relatório |
|---|---|---|---|---|
| Costa do Marfim (`civ-1`) | b92c5b59 | 24 | 2 | `civ-1.md` |
| Croácia (`cro-1`) | 7d7f3b5f | 18 | 2 | `cro-1.md` |
| República Dominicana (`dom-1`) | da9789de | 24 | 3 | `dom-1.md` |

Conferidos pelo revisor principal no pacote: gha-1 2004/05 com os 117 jogos em 2005 (90 estavam em 2004 em 10/12; RC5-121),
o Vigor 0-1 Ancona em dobro na Itália 1921/22 (RC5-130), os nomes trocados no clubes.csv do hun-1 (RC5-128), o Equatoriano
1972 e o Venezuelano 1969 de volta ao certo, o vice de 2000 da civ-1 (o Africa Sports ganhou o desempate; CIV1-001), o ajuste
de -42 da Croácia 1995/96 (CRO1-001) e o cadastro único do Jarabacoa de 2005 a 2025 (DOM1-001).

Mais tarde no mesmo dia: 1ª revisão da Líbia (`lby-1`, cc1fde25): 22 achados, 4 altos (relatório `lby-1.md`).
O agente 1 publicou às 10h (087f7812) 9 ligas novas sem a 1ª revisão (asa-1, civ-1, cro-1, dom-1, hun-1, lby-1, nca-1,
qat-1, tga-1) e recarregou as outras: os altos da civ-1, cro-1, dom-1 e lby-1, o RC5-128 do hun-1 e as regressões de hoje
(ex.: RC5-121, RC5-130) estão no ar. O Guilherme decidiu em 16/12: liga nova só vai ao site depois da 1ª revisão.
Ainda em 16/12: 1ªs revisões da Tailândia (`tha-1`, 68fa7a24: 22 achados, 1 alto, o Uthai Thani com os títulos do Air
Force) e da Suécia (`swe-1`, 78b3208c: 19 achados, 1 alto, semifinais da copa de 1919 como quartas). Nenhuma das duas no
site. Depois: Malásia (`mas-1`, f3bef587: 27 achados, 2 altos), Guiana (`guy-1`, e3514d61: 21, nenhum alto; já no site
desde da747571, fica pela D-101), Congo (`cgo-1`, d85d18d2: 29, 4 altos) e Zâmbia (`zam-1`, 882db7c4: 30, 5 altos), as três
fora do site. O agente 1 publicou também a swe-1 (da747571), com o alto SWE1-001. Decisões D-75 a D-108 respondidas em 16/12
(recomendação em todas).
À tarde, mais dez 1ªs revisões, nenhuma no site: Cuba (`cub-1`, 25 achados, 5 altos), Guiné (`gui-1`, 22, 2), Porto Rico
(`pur-1`, 25, 0), Austrália (`aus-1`, 32, 2), 2ª venezuelana (`ven-2`, 28, 5), 2ª boliviana (`bol-2`, 25, 1), Santa Lúcia
(`lca-1`, 20, 1), Uzbequistão (`uzb-1`, 30, 1), Antígua (`atg-1`, 25, 1) e Botsuana (`bot-1`, 20, 4). Os altos são quase
todos de rebaixados que faltam e de classificação pela D-02, defeitos de código comum que cada coleta repete liga após liga.
Decisões D-109 a D-142 respondidas em 16/12 (recomendação; D-125 B).
À noite, mais seis, nenhuma no site: São Vicente (`vin-1`, 19 achados, 2 altos), 3º uruguaio (`uru-3`, 24, 5), Mauritânia
(`mtn-1`, 25, 3), Senegal (`sen-1`, 27, 2), 3º argentino (`arg-3`, 29, 4) e China parte 1 (`chn-1`, 22, 1). Decisões D-143
a D-157 respondidas em 16/12 (recomendação; D-150 C, D-153 B). A CONCACAF ainda não fez os consertos de 15/12 e
coletou a nca-1, a dom-1 e a guy-1 com o código antigo; a lby-1 (África, cc1fde25) está em 1ª revisão.

`achados.csv` em 16/12: 2113 achados, 763 abertos (74 altos, 332 médios, 357 baixos), 1125 corrigidos,
225 `nao-e-erro`. Abertos por dono: banco e painel 93, Brasil 70, CONCACAF 133, África 186,
Europa 48, América do Sul 119, Oceania 5, Ásia 109. Recados: seções de 16/12 de `recado-rc6-2026-12-15.md`.
Scripts: `revisao/RC6/<grupo>/`, `revisao/CIV1`, `revisao/CRO1`, `revisao/DOM1`; brutos: `revisao/RC6/brutos/`.

## 12. Oceania completa (23/12/2026)

A coleta Oceania mandou o recado de coleta completa (31 competições). Oito revisores: sete fizeram a 1ª revisão das 22
competições que nunca tinham sido revisadas e um reconferiu as 9 antigas (OC2) contra o pacote de 10/12 (`773deb0b`).

- **Reconferência (OC2):** RC5-047 a RC5-050 corrigidos; NZL1-004 aberto (datas do mata-mata de 1994, sem fonte); nenhuma
  regressão nas 9 ligas; a nzl-1 2026 está certa (Grand Final de 13/12, Wellington Olympic campeão nos pênaltis). Novos:
  RC5-138 a RC5-141.
- **1ªs revisões:** nzl-2 (15 achados, 0 altos), nzl-copa (21, 3), asa-1 (12, 1, NO AR: anos das edições 1997, 2000 e 2005),
  tga-1 (8, 0), tuv-1 (8, 0), kir-1 (14, 1), sol-copa (2), fij-copa (4), ncl-copa (8), tah-copa (10), cok-copa (11),
  sam-copa (4), asa-copa (3), tga-copa (6), tuv-copa (5), fij-2 (11), ncl-2 (8), tah-2 (5, 1), van-2 (9), sam-2 (6),
  asa-2 (5), tga-2 (7). Prefixos e relatórios em `docs/revisao/<slug>.md`.
- **O defeito que mais se repete:** "bt"/"lt" (vitória sem placar conhecido) gravado como W.O., em quase todas as copas e
  2ªs divisões, inclusive finais; depois W.O. sem vencedor, datas de cabeçalho não lidas e a identidade de clubes entre
  as competições do mesmo país.
- Decisões D-158 a D-175 respondidas em 23/12 (recomendação; títulos divididos com co-campeões pela D-07 em quatro
  competições). Recado: seção "Agente Oceania (23/12)" de `recado-rc6-2026-12-15.md`.

`achados.csv` em 23/12: 2299 achados, 878 abertos (80 altos, 372 médios, 426 baixos), 1129 corrigidos,
292 `nao-e-erro`. Abertos por dono: África 186, CONCACAF 133, América do Sul 119, Ásia 109,
Oceania 116, banco e painel 97, Brasil 70, Europa 48.

## 13. Brasil: 13 estaduais novos e reconferência (23/12/2026)

A coleta Brasil mandou o recado de 23/12 (os 27 estaduais prontos). Sete revisores: cinco fizeram a 1ª revisão dos 13
estaduais que nunca tinham sido revisados e dois (BR4, BR5) reconferiram os já tratados contra o pacote de 10/12 (`773deb0b`).

- **Reconferência (BR4, BR5):** 70 ids, 51 corrigidos, 18 abertos (a maioria espera 2ª fonte ou jornal, D-13), 1
  `nao-e-erro`. Novos: RC5-142 a RC5-148; o RC5-145 é alto e está NO AR (Cearense: duas edições "1990" no seletor e no
  Pódio, do agente 1).
- **1ªs revisões:** bra-rn-1 (14 achados, 3 altos), bra-pb-1 (12, 2), bra-ma-1 (17, 1), bra-se-1 (18, 0), bra-df-1 (16, 2),
  bra-ms-1 (8, 0), bra-rr-1 (9, 0), bra-ro-1 (11, 1), bra-pi-1 (19, 2), bra-ac-1 (14, 2), bra-es-1 (13, 2), bra-to-1 (9, 1),
  bra-ap-1 (11, 1): 171 achados, 17 altos. Nenhum está no site; o RN e o PB estão no banco local, iguais ao pacote.
  Relatórios em `docs/revisao/<slug>.md`.
- **O que se repete (código comum dos estaduais):** linhas com placar não lidas que somem sem aviso ("W0-0", "WO x 0",
  "[X won]") e W.O. "1-WO" com o vencedor trocado; rebaixados só pela marca "Relegated"; punições nunca em
  `ajuste_pontos` (27 pacotes); pênaltis entre parênteses; datas na linha do título; junção com o ogol sem 3ª fonte;
  fase a mais fundida com a anterior; RC5-014 e RC5-005/006 de volta no código copiado.
- Decisões D-176 a D-194 respondidas em 23/12 (recomendação; D-178 B: Acre 1919-1946 não oficiais). Recados: seções
  "Agente 2, coleta Brasil (23/12)" e "Agente 1 (banco e painel), sobre a revisão do Brasil de 23/12" de
  `recado-rc6-2026-12-15.md`. Roteiro: `revisao/RC6/brutos/brief-bra-23-12.md`.

`achados.csv` em 23/12 (noite): 2477 achados, 982 abertos (90 altos, 409 médios, 483 baixos), 1180 corrigidos,
315 `nao-e-erro`. Abertos por dono: África 186, Brasil 172, CONCACAF 133, América do Sul 119, Oceania 116, Ásia 109,
banco e painel 99, Europa 48.

## 14. América do Sul: 27 competições novas e reconferência das pendências (23/12/2026)

A coleta América do Sul mandou o recado de 23/12 (27 competições novas e as pendências de b3df63f7, 2c8553c8 e 3a80a2e9).
Nove revisores: sete fizeram a 1ª revisão e dois (SA5, SA6) reconferiram contra o pacote de 16/12 (`8c2778dd`; a arg-3
contra `5a2fdd07`).

- **Reconferência (SA5, SA6):** 41 ids, 32 corrigidos (os 25 da arg-3 inclusive), 7 abertos, 2 `nao-e-erro`, nenhuma
  regressão. Novos: RC5-149 a RC5-152; o RC5-150 é médio e está NO AR (arg-1: 148 jogos de 1928 e 1930 no ano seguinte).
- **1ªs revisões:** chi-2 (30 achados, 9 altos), per-2 (26, 7; no banco na versão anterior), per-3 (12, 1), chi-3 (21, 5),
  bol-3 (10, 0), ecu-3 (26, 3), col-3 (13, 2), par-3 (13, 0), ven-3 (20, 3), arg-copa-liga (8, 0), as 4 supercopas
  argentinas (12, 0) e as 13 copas da liga e supercopas dos outros países (34, 0): 225 achados, 30 altos. Nenhuma no site.
  Relatórios em `docs/revisao/<slug>.md`.
- **O que se repete (código comum da coleta):** REBAIXADOS vazio copiado de liga para liga; punições nunca em
  `ajuste_pontos`; leitor de tabela que para na primeira linha estranha; fases que se fundem e tabela somada aos jogos;
  "Fase final" fora da D-02 (67 edições do banco com a mesma cara); leitor da Wikipédia (placar no link, {{Enlace roto}},
  identidade pelo nome curto); ano das datas nas copas de dois anos; prorrogação e W.O. não lidos.
- Decisões D-195 a D-209 respondidas em 23/12 (recomendação; D-195 B separa a Copa de la Superliga e muda o escopo de
  23/12). Recados: seções "Agente 4, coleta América do Sul (23/12)" e "Agente 1 (banco e painel), sobre a revisão da
  América do Sul de 23/12" de `recado-rc6-2026-12-15.md`. Roteiro: `revisao/RC6/brutos/brief-sul-23-12.md`.

`achados.csv` em 23/12 (noite): 2706 achados, 1136 abertos (114 altos, 470 médios, 552 baixos), 1212 corrigidos,
358 `nao-e-erro`. Abertos por dono: América do Sul 270, África 186, Brasil 172, CONCACAF 133, Oceania 116, Ásia 109,
banco e painel 102, Europa 48.

## 15. CONCACAF: 21 ligas novas e reconferência de 56be6d25 (24/12/2026)

A coleta CONCACAF mandou o recado de 24/12 (1ª divisão completa: 41 ligas). Onze revisores (um grupo foi relançado e correu
em dobro; as partes foram juntadas): cinco grupos fizeram a 1ª revisão das 21 ligas novas e quatro (CC6 a CC9) reconferiram
os 133 ids de 56be6d25 contra o pacote da 1ª revisão e contra `56be6d25^`.

- **Reconferência (CC6 a CC9):** 124 corrigidos, 7 abertos (5 dependem do agente 1), 2 `nao-e-erro`, nenhuma regressão de
  dado. O intervalo de datas (decisão de 23/12) está certo: 2.228 jogos sem data nas 41 ligas, todos com intervalo na
  página. Novos: RC5-153 a RC5-161 (RC5-157 médio e NO AR: 3º lugar do Suriname de 1971).
- **1ªs revisões:** mtq-1 (14 achados, 3 altos), glp-1 (11, 1), cay-1 (14, 3), guf-1 (10, 1), nca-1 (15, 2; NO AR desde
  16/12), blz-1 (15, 1), skn-1 (21, 3), ber-1 (31, 3), brb-1 (28, 6), grn-1 (26, 3), dma-1 (18, 1), aru-1 (6, 1),
  smn-1 (5, 1), e sem alto bon-1, sxm-1, tca-1, vir-1, bah-1, vgb-1, aia-1, msr-1: 243 achados, 29 altos.
- **O que se repete (código comum da coleta):** rebaixados não lidos em frase, em linha à parte, na linha de corte ou na
  repescagem, e marcados a mais por outra divisão da mesma página; D-02 sem a tabela da fase final; tabelas de formato raro
  não lidas; "drw" fora; artilheiro pela contagem; nome único (D-35) não conferido contra o banco; "bt/lt" que apaga a
  nota do intervalo.
- Decisões D-210 a D-226 respondidas em 24/12 (recomendação). Recados: seções "Agente CONCACAF (24/12)" e "Agente 1 (banco
  e painel), sobre a revisão da CONCACAF de 24/12" de `recado-rc6-2026-12-15.md`. Roteiro: `revisao/RC6/brutos/brief-cc-24-12.md`.

`achados.csv` em 24/12: 2958 achados, 1190 abertos (132 altos, 471 médios, 587 baixos), 1336 corrigidos, 432 `nao-e-erro`.
Abertos por dono: América do Sul 270, África 186, CONCACAF 182, Brasil 172, Oceania 116, Ásia 109, banco e painel 107,
Europa 48.

## 16. Oceania: reconferência das 6 partes do parecer de 23/12 (24/12/2026)

A coleta Oceania mandou os consertos do parecer de 23/12 em 6 commits (66d93b53, 3f0958ef, 00955628, 4fb09f4e, f6744817,
c930d3c1). Quatro revisores (OC3 a OC6) reconferiram os 116 ids abertos contra o pacote da 1ª revisão (`80eeaa61`).

- **Resultado:** 97 corrigidos, 18 abertos, 1 `nao-e-erro`. Só um alto aberto: KIR1-001 (o 3º lugar de 2017), fora do site.
  O "vit_m"/"vit_v" (vitória sem placar) está certo em todas as copas e ligas. Nenhuma 1ª divisão mudou de jogo, campeão
  ou pódio sem explicação.
- **Novos:** RC5-162 a RC5-169; o RC5-166 é regressão (o grupo de ~690 jogos regionais da nzl-copa de 1965-1981 apagado).
- **Motivos da coleta que não conferem:** TGAC-002 (o Wayback tem a página da federação), FIJ2-011 (a Wikipédia de 2026 é a
  2ª fonte), VAN2-004 (o 0-1 do ogol é o jogo da rodada 14), NZLC-006 (os "prováveis").
- **Do agente 1:** recarga da asa-1 (ASA1-001 no ar) e da tga-1; o rótulo "vit_m"/"vit_v"; tem_acesso por edição.
- Recados: seções "Agente Oceania (24/12)" e "Agente 1 (banco e painel), sobre a reconferência da Oceania de 24/12" de
  `recado-rc6-2026-12-15.md`.

`achados.csv` em 24/12 (noite): 2966 achados, 1100 abertos (127 altos, 436 médios, 537 baixos), 1433 corrigidos,
433 `nao-e-erro`. Abertos por dono: América do Sul 270, África 186, CONCACAF 182, Brasil 172, Ásia 109,
banco e painel 107, Europa 48, Oceania 26.

## 17. Site depois da carga da Oceania (24/12/2026)

O agente 1 publicou a Oceania (eec35fa2, e733b0dc: 19 novas, recarga das 11, vit_m/vit_v no painel, "quem subiu" por
edição). Dois revisores conferiram site = banco = pacote nas 131 competições (T4: as 31 da Oceania; T5: as outras).

- **Site = GitHub:** as 131 e o index.html iguais ao HEAD (só CRLF/LF).
- **Oceania:** banco = pacote nas 30 do site, 0 diferenças; 108 de 110 ids confirmados no ar; ASA1-001 resolvido; ncl-2 fora
  do seletor (D-227: espera o painel aceitar competição só com jogos).
- **As outras 99:** 34 iguais, 64 com falta de recarga (versão mais antiga do pacote, 0 erro), 1 com erro do gerador (cro-1).
- **Novos (banco-painel, quase todos):** RC5-170 a RC5-179; altos e NO AR: RC5-176 (bra-serie-c 1988, 1990 e 1992 com
  "subiram" que não houve: a regra nova desfez o SC-006) e RC5-178 (cro-1: os jogos de 1992 caem na 1992/93).
- Recado: seção "Agente 1 (banco e painel), conferência do site de 24/12" de `recado-rc6-2026-12-15.md`. D-227 registrada.

`achados.csv` em 24/12 (fim): 2976 achados, 1109 abertos (128 altos, 438 médios, 543 baixos), 1434 corrigidos,
433 `nao-e-erro`. Abertos por dono: América do Sul 270, África 186, CONCACAF 182, Brasil 173,
banco e painel 116, Ásia 109, Europa 48, Oceania 25.

## 18. Conferência de 4f43dbc1 do agente 1 (24/12/2026)

Um revisor (T6) conferiu o commit 4f43dbc1 (resposta ao recado da seção 17). Site = GitHub (130 competições); nca-1 fora do
site; as 31 recargas da CONCACAF e da América do Sul iguais ao pacote. Corrigidos: RC5-170 a 175, 177 e 178. Aberto:
RC5-176 (alto, no ar: bra-serie-c 1988, 1990 e 1992 ainda com o campeão em "Subiram"). A mudança do "de onde veio / para
onde foi" está certa em 30 das 43 competições do site que mudaram; novos RC5-180 a RC5-183 (bra-serie-c com "ficou" falso
em 81 linhas; jogos "n/p" contados como participação em 9 competições; ano vizinho de outra divisão antes da própria;
"Caíram da Série B" misturado). Recado: seção "Agente 1 (banco e painel), conferência de 4f43dbc1 (24/12)".

`achados.csv`: 2980 achados, 1105 abertos (127 altos, 438 médios, 540 baixos), 1442 corrigidos, 433 `nao-e-erro`;
banco e painel 112 abertos.

## 19. CONCACAF, Oceania e agente 1: reconferências de 25/12/2026

- **CONCACAF (cfdf9236, 8f156ec4):** seis revisores (CC10 a CC15) reconferiram os 182 ids contra 78959d9d: 173 corrigidos,
  7 abertos, 2 `nao-e-erro`, nenhuma regressão de dado (nas 20 ligas antigas nenhum campeão ou vice mudou; os 34 rebaixados
  novos estão na página). Novos: RC5-184 a RC5-197 e RC5-201 a RC5-208; alto: RC5-184 (aru-1 2005/06). O rebaixado "sem
  posição" sai numerado (RC5-193, 41 linhas em 11 ligas): coleta e agente 1. A nca-1 pode voltar ao site depois da recarga e
  do RC5-193.
- **Oceania (fe0dc4e0, fa25fa5c, 54b4adaf, ea6b1c5a):** OC7 reconferiu os 25 ids contra c8258267a: 18 corrigidos, 6 abertos,
  1 `nao-e-erro` (NZLC-016 pela D-229). Novos: RC5-209 a RC5-212 (RC5-209: 71 jogos da nzl-copa com a data da rodada
  anterior). A Oceania pôs o 1º dia nos intervalos, contra a D-228.
- **Decisões:** D-228 (25/12, regra comum: intervalo de datas = sem data + "data entre ..." em todas as coletas) e D-229
  (NZLC-016 "wo", dada pelo Guilherme à coleta Oceania em 25/12, numerada aqui).
- **Agente 1 (933b90a6):** T7: RC5-176, 180, 181, 182 e 183 corrigidos e no ar; novos RC5-198 a RC5-200 (RC5-199: "↑ subiu"
  para quem só tinha jogos n/p na própria 1ª divisão).
- Recados: seções "Agente CONCACAF (25/12)", "Agente Oceania (25/12)" e "Agente 1 (banco e painel), conferência de 933b90a6
  (25/12)" de `recado-rc6-2026-12-15.md`.

`achados.csv` em 25/12: 3009 achados, 935 abertos (97 altos, 372 médios, 466 baixos), 1638 corrigidos, 436 `nao-e-erro`.
Abertos por dono: América do Sul 270, África 186, Brasil 173, banco e painel 110, Ásia 109,
Europa 48, CONCACAF 29, Oceania 10.

## 20. Reconferências de 25/12 e Europa lote 1 (25 e 26/12/2026)

- **Agente 1:** a52259da conferido (T8): os 5 ids corrigidos e as 17 recargas da CONCACAF iguais ao pacote; novos RC5-214 a
  RC5-217 (RC5-215: "nullº" nas linhas sem posição).
- **Ásia (AS3 a AS5):** 109 ids contra 16/12: 93 corrigidos, nenhum alto aberto; novos RC5-213, 218, 219, 222, 223. Depois
  disso a coleta mandou os ajustes de fonte de 25/12 (partes 1 e 2), ainda não revisados: as 5 ligas esperam.
- **Oceania (OC8):** fcad2ea4 contra a66277554: 4 de 10 corrigidos; D-228 aplicada (1.088 jogos); novos RC5-224 a 226;
  liberada a recarga das 12 do site.
- **África (AF5 a AF8):** 186 ids contra 16/12: 176 corrigidos, nenhum alto aberto, nenhuma regressão nas 15 do site; novos
  RC5-220, 221, 229, 230, 232 a 240.
- **CONCACAF (CC16, CC17):** e0e2d069 contra a66277554: 25 corrigidos, 3 abertos sem fonte; nenhuma regressão nas 41; novos
  RC5-227, 228, 231. A CONCACAF fica com 6 abertos e nenhum alto.
- **Europa, lote 1 (1ª revisão das 9 da antiga URSS):** urs-1 (15 achados, 1 alto), rus-1 (11, 2), ukr-1 (14, 1), blr-1
  (8, 0), kaz-1 (24, 6), geo-1 (11, 0), arm-1 (15, 1), aze-1 (14, 3), mda-1 (6, 1): 118 achados, 15 altos. Defeitos comuns:
  rebaixado por ausência, ordem da Wikipédia en, ULTIMA_FASE vazio, W.O. da matriz sem "awd", datas do ogol, nomes de época.
- **Decisões:** D-230 a D-247 (26/12, recomendação): a D-230 é a regra de identidade da Europa (refundação = outro clube);
  D-245 a D-247 são regras comuns (dia de fonte independente dentro do intervalo; dia com "?"; D-02 por pontos por jogo).
- Recados: seis seções de 26/12 em `recado-rc6-2026-12-15.md`. Roteiros: `revisao/RC6/brutos/`.

`achados.csv` em 26/12: 3155 achados, 745 abertos (77 altos, 296 médios, 372 baixos), 1939 corrigidos, 471 `nao-e-erro`.
Abertos por dono: América do Sul 270, Brasil 173, Europa 140, banco e painel 112, África 19,
Ásia 16, Oceania 9, CONCACAF 6.

## 21. Brasil e Oceania: reconferências de 26/12/2026

- **Brasil (BR6 a BR10):** os 173 abertos contra o pacote de dfd9b513, com regressão contra cbd8bd23: 49 corrigidos,
  121 abertos, 3 `nao-e-erro`. Os 17 altos estão corrigidos; os 7 vices mudados pela coleta estão certos (D-248). Alto
  novo: RC5-269 (bra-sc-1 1931, vice Atlético no lugar do Caxias-SC). Decisões não aplicadas: D-177, D-183 a D-187,
  D-190, D-192, D-194 (D-179, D-188 e D-189 em parte). Regressões de datas, jogos sumidos (PA 2012, PE 2000), punições
  (a nota "punição de pontos (Wikipédia)" em todos) e artilheiros do DF 1971-75: RC5-241 a 244 e RC5-254 a 297.
  Liberados: recarga de RJ, MG, RS, PR, BA, PE, CE, GO, AL, MT, AM, Série D, Copa, A2 e subida de PI, AC e TO (pelo
  dfd9b513). Esperam: SP, PA, SC, Série C, ES, AP, DF, MS, RR, RO, RN, PB, MA e SE. O af0111b3c (26/12) chegou depois.
- **Oceania (OC9):** ajustes de fonte de 6f89ec13 (autores da FTF no Taiti, artilheiros da nzl-1): nenhum campeão, vice
  ou jogo mudado; novos RC5-245 a 253 (3 médios); recarga de tah-1, tah-2, tah-copa e nzl-1 liberada.
- **Decisão:** D-248 (26/12, confirmada pelo Guilherme).
- Recados: três seções de 26/12 (2) em `recado-rc6-2026-12-15.md`. Roteiro: `revisao/RC6/brutos/brief-br-reconf-26-12.md`.

`achados.csv` em 26/12 (2): 3212 achados, 750 abertos (61 altos, 299 médios, 390 baixos), 1988 corrigidos, 474
`nao-e-erro`. Abertos por dono: América do Sul 270, Brasil 169, Europa 140, banco e painel 112, África 19, Oceania 18,
Ásia 16, CONCACAF 6.

## 22. Conferência de 82cbcee8 do agente 1 (26/12/2026)

- **T9:** 30 ids: 26 corrigidos (RC5-214 a 217, BOT1-013, GUI1-018 e mais 20), 4 abertos (escudos de skn, grn, ber, tga).
  Site = GitHub nas 161; as 41 recargas e as 30 subidas iguais ao pacote do commit indicado; nada fora da LIBERADAS no ar.
  Novos: RC5-298 (médio, gui-1 2008/09, coleta África: jogos incompletos sem marca), RC5-299 e RC5-300 (baixos, painel).
- Recados: 26/12 (3) ao agente 1 e 26/12 (2) à África. Scripts e provas: `revisao/RC6/T9/`.

`achados.csv` em 26/12 (3): 3215 achados, 728 abertos (61 altos, 295 médios, 372 baixos), 2013 corrigidos, 474
`nao-e-erro`. Abertos por dono: América do Sul 270, Brasil 169, Europa 140, banco e painel 89, África 20, Oceania 18,
Ásia 16, CONCACAF 6.

## 23. Ásia: ajustes de fonte de 25-26/12 e 1ª revisão da qat-1 e da chn-1 de 1951 a 1993 (26/12/2026)

- **AS6 (chn-1):** +1.148 jogos de 1951 a 1988 (35 dos 51 grupos fecham direto com a RSSSF; os outros com motivo), +11.007
  autores; nenhum campeão mudado. 1ª revisão de 1951-1993: altos RC5-301 (nenhum rebaixado marcado) e RC5-305 (vice de
  1953, D-249); médios RC5-302 a 304, 306. Não sobe.
- **AS7 (aus-1, uzb-1):** aus-1 1984 com os 336 jogos que fecham a RSSSF nos 24 clubes; uzb-1 só autores e 10 datas. 6 de
  10 ids corrigidos; novos RC5-312 a 319 (3 médios). Sobem.
- **AS8 (tha-1, mas-1, irn-1):** 5 corrigidos e 1 `nao-e-erro` dos 6; novos RC5-320 a 326 (2 médios). tha e mas sobem; irn
  recarrega.
- **AS9 (jpn-1, kor-1, ksa-1, uae-1):** nenhum jogo nem campeão mudou; novos RC5-327 a 334 (3 médios). Recarregam.
- **QAT1 (1ª revisão):** 16 achados (1 alto: QAT1-001 rebaixado de 2023/24 que falta; 7 médios; 6 baixos; 2 `nao-e-erro`);
  campeões 62/62 e vices 36/36. Relatório `docs/revisao/qat-1.md`. Recarrega.
- **Decisões:** D-249 a D-253 (26/12, todas pela recomendação).
- Recados: 26/12 (2) à Ásia e 26/12 (4) ao agente 1. Roteiro: `revisao/RC6/brutos/brief-as-26-12.md`.

`achados.csv` em 26/12 (4): 3265 achados, 764 abertos (64 altos, 308 médios, 392 baixos), 2024 corrigidos, 477
`nao-e-erro`. Abertos por dono: América do Sul 270, Brasil 169, Europa 140, banco e painel 89, Ásia 52, África 20,
Oceania 18, CONCACAF 6.

## 24. Conferência de 5a862453 do agente 1 e Brasil fora da liberação (26/12/2026)

- **T10:** site = GitHub nas 178; as 53 recargas e subidas iguais ao pacote do commit (Ásia 10, Oceania 12, Brasil 31 pelo
  dfd9b513); nada fora da LIBERADAS; nenhuma regressão desde 82cbcee8. 18 ids: 8 corrigidos, 10 abertos; novos RC5-335
  (baixo, escudos da Ásia nova) e RC5-336 (médio, 3º com título dividido entre 3 ou mais).
- **Fora da liberação:** o 5a862453 subiu ES, AP, DF, MS, RR, RO, RN, PB, MA e SE e recarregou SP, PA, SC e Série C, que
  esperavam; no ar: RC5-269 (alto, SC 1931 vice), RC5-270, RC5-273, RC5-241, D-183, D-184, D-186 não aplicadas. D-254: fica
  no ar e a coleta Brasil conserta primeiro. D-255: a nota "data entre" na aba Jogos (etapa própria).
- Recados: 26/12 (5) e (6) ao agente 1, 26/12 (2) à coleta Brasil. Scripts: `revisao/RC6/T10/`.

`achados.csv` em 26/12 (5): 3267 achados, 758 abertos (64 altos, 306 médios, 388 baixos), 2032 corrigidos, 477
`nao-e-erro`. Abertos por dono: América do Sul 270, Brasil 169, Europa 140, banco e painel 83, Ásia 52, África 20,
Oceania 18, CONCACAF 6.

## 25. Ásia (2º parecer de 26/12) e Brasil (6121ddd97 e lotes 1 a 4): reconferências de 29/12/2026

- **Ásia (AS10 a AS12):** 52 ids: 48 corrigidos, 4 abertos baixos; nenhuma regressão; D-249 a D-253 aplicadas. qat, ksa,
  uae, aus, uzb, tha, irn, mas e kor recarregam. chn-1 espera: altos novos RC5-337 a 339 (rebaixados de 1977, 1984 e 1963).
  Novos RC5-337 a 354 (3 altos, 2 médios).
- **Brasil (BR11 a BR15):** 169 ids contra dfd9b513: 83 corrigidos, 83 abertos, 3 `nao-e-erro`. RC5-269, 270, 273 e 241
  (D-254) certos; decisões D-177 a D-194 aplicadas, menos D-187 e D-192 (lote 5). Regressões: RC5-360 (RN 1950, um ajuste
  verdadeiro tirado pelo RC5-270) e RC5-367 (RO 2003, -3 do CFA sem texto). Novos RC5-355 a 371 (5 médios). Recarregam
  25 estaduais, A2 e Série C pelo 6121ddd97; RN e RO esperam.
- **Decisão:** D-256 (PI 2016: 3-1 de campo com a nota e o -3 do Altos).
- Recados: 29/12 à Ásia, ao Brasil e ao agente 1. Roteiros: `revisao/RC6/brutos/brief-as-29-12.md` e `brief-br-29-12.md`.

`achados.csv` em 29/12: 3302 achados, 659 abertos (63 altos, 248 médios, 348 baixos), 2163 corrigidos, 480 `nao-e-erro`.
Abertos por dono: América do Sul 270, Europa 140, Brasil 100, banco e painel 83, Ásia 22, África 20, Oceania 18,
CONCACAF 6.

## 26. Conferência de 6691e064 e e01a5777 do agente 1 (29/12/2026)

- **T11:** site = GitHub nos dois; nenhum dado de jogo mudou. 12 ids: 7 corrigidos (RC5-336, 094, 299, 300, 335, CHN1-018,
  A2-029), 5 abertos (BRAMG1-009 e BRC-001 passam à coleta Brasil). 502 escudos novos vistos um por um: 3 errados (RC5-372,
  373). D-255 certa (7.145 dicas = banco). Novos RC5-372 a 382 (5 médios: escudos errados, NaN em 37 edições, erro de
  JavaScript na bon-1 1977, Primorac Stobreč na cro-1).
- Recado: 29/12 (2) ao agente 1. Scripts: `revisao/RC6/T11/`.

`achados.csv` em 29/12 (2): 3313 achados, 663 abertos (63 altos, 251 médios, 349 baixos), 2170 corrigidos, 480
`nao-e-erro`. Abertos por dono: América do Sul 270, Europa 141, Brasil 103, banco e painel 83, Ásia 22, África 20,
Oceania 18, CONCACAF 6.

## 27. Oceania: parecer de 26/12 (22231585, 16520fc9), reconferência de 29/12/2026

- **OC10 (parte 1, tah-1, tah-2, tah-copa, nzl-1) e OC11 (parte 2, datas nas 15 ligas):** 18 ids: 13 corrigidos, 5 abertos
  (RC5-252: a Wikipédia de 1996/97 existe e dá Tim Stevens 14; e 4 sem fonte). Nenhuma regressão; 75 partida_id renumerados
  na nzl-copa. Novos RC5-383 a 387 (todos baixos). As 15 que mudaram recarregam pelo 16520fc98.
- Recados: 29/12 à Oceania e 29/12 (3) ao agente 1. Roteiro: `revisao/RC6/brutos/brief-oc-29-12.md`.

`achados.csv` em 29/12 (3): 3318 achados, 655 abertos (63 altos, 247 médios, 345 baixos), 2183 corrigidos, 480
`nao-e-erro`. Abertos por dono: América do Sul 270, Europa 141, Brasil 103, banco e painel 83, Ásia 22, África 20,
Oceania 10, CONCACAF 6.

## 28. América do Sul: parecer de 23/12 (partes 1 a 4), reconferência de 29/12/2026

- **SA7 a SA12 (Chile; Peru; Venezuela; Bolívia e Paraguai; Equador e Colômbia; Uruguai e Argentina):** 270 ids contra
  06582ab0: 239 corrigidos, 24 abertos, 7 `nao-e-erro`; 39 dos 42 altos corrigidos (abertos VEN2-002, VEN2-004, URU3-005).
  Campeões e vices mudados todos com id, decisão ou ok do Guilherme. Novos RC5-388 a 421 (1 alto: RC5-417, arg-2 1994/95,
  regressão do rebaixado; 16 médios). 30 sobem e 15 recarregam pelo c91955e2; esperam per-1, col-2, chi-copa, ven-copa,
  ven-2, ven-3, arg-2, uru-3.
- **Decisões:** D-257 (ven-copa, intervalo no título da fase), D-258 (coluna "Día"), D-259 (jogo suspenso: data do início,
  regra comum), D-260 (uru-3 2026 vice Bella Italia).
- Recados: 29/12 à América do Sul e 29/12 (4) ao agente 1. Roteiro: `revisao/RC6/brutos/brief-sa-29-12.md`.

`achados.csv` em 29/12 (4): 3352 achados, 443 abertos (25 altos, 153 médios, 265 baixos), 2422 corrigidos, 487
`nao-e-erro`. Abertos por dono: Europa 141, Brasil 103, banco e painel 83, América do Sul 58, Ásia 22, África 20,
Oceania 10, CONCACAF 6.

## 29. Conferência de a46affd3 do agente 1 (29/12/2026)

- **T12:** site = GitHub; as 36 recargas (Ásia 9, Brasil 27 pelo 6121ddd97) iguais ao pacote; nada fora da lista mudou.
  Os 9 ids (RC5-372 a 382, menos 375 e 380, que são das coletas) corrigidos. Novo RC5-422 (médio: coluna Pts com "null" nas
  edições sem pontuação). Recado: 29/12 (5) ao agente 1. Scripts: `revisao/RC6/T12/`.

`achados.csv` em 29/12 (5): 3353 achados, 435 abertos (25 altos, 150 médios, 260 baixos), 2431 corrigidos, 487
`nao-e-erro`. Abertos por dono: Europa 141, Brasil 103, banco e painel 75, América do Sul 58, Ásia 22, África 20,
Oceania 10, CONCACAF 6.

## 30. Oceania: parecer de 29/12 (7d95b2cf), reconferência de 29/12/2026

- **OC12:** 10 ids: 6 corrigidos, 4 abertos sem fonte; nenhuma regressão; as 11 que mudaram recarregam pelo 7d95b2cfd.
  Novos RC5-423 a 425 (baixos: 527 jogos da nzl-2 sem data mas datados na página; D-245 na nzl-1; "?" sem "data incerta").
- **Decisão:** D-261 (os 6 jogos suspensos e completados viram um jogo só, data do início).
- Recados: 29/12 (2) à Oceania e 29/12 (6) ao agente 1.

`achados.csv` em 29/12 (6): 3356 achados, 432 abertos (25 altos, 150 médios, 257 baixos), 2437 corrigidos, 487
`nao-e-erro`. Abertos por dono: Europa 141, Brasil 103, banco e painel 75, América do Sul 58, Ásia 22, África 20,
Oceania 7, CONCACAF 6.

## 31. Conferência de f38e8ff4, 18a5b1ea e 5dc177ad do agente 1 (29/12/2026)

- **T13:** site = GitHub (208); as 70 recargas e subidas (Oceania 16520fc98 e 7d95b2cfd, América do Sul c91955e2) iguais ao
  pacote; nada fora da lista mudou. RC5-422 corrigido (834 edições sem pontuação abertas uma a uma); PER2-024, ARGTC-002 e
  ARGCL-007 corrigidos no ar. Novo RC5-426 (médio: o Duelo conta pontos nas edições sem pontuação).
- **Decisão:** D-262 (29/12, respondida à coleta Brasil: a D-247 não vale para o vice).
- Recado: 29/12 (7) ao agente 1. Scripts: `revisao/RC6/T13/`.

`achados.csv` em 29/12 (7): 3357 achados, 429 abertos (25 altos, 149 médios, 255 baixos), 2441 corrigidos, 487
`nao-e-erro`. Abertos por dono: Europa 141, Brasil 103, banco e painel 72, América do Sul 58, Ásia 22, África 20,
Oceania 7, CONCACAF 6.

## 32. Brasil: partes A, B e C (a8310fbb2, cc0068f54, fa589a5a9) e MT 1942 (bcd2cd73c), reconferência de 29/12/2026

- **BR16 a BR20:** 103 ids contra 6121ddd97 (RN e RO contra dfd9b513): 50 corrigidos, 53 abertos; 24 novos (RC5-427 a 450;
  5 altos). Certos: RN 1950, RO 2003, SP +454 gols, Real Brasília (D-187), Intercap (D-192), as 311 notas com parêntese, MT 1942.
- **A ordem nova da parte C** (RC5-014/260, D-247 aplicada a todos os eliminados) mudou 131 terceiros contra as páginas, trocou
  rebaixados (BA 2022, AM 2019) e pôs no pódio clubes com 1 jogo. D-263: a D-247 só no caso dela (fase alcançada, pontos por
  jogo só na mesma fase com grupos desiguais, desempate oficial, a tabela da página quando houver).
- **Vices:** D-262 (29/12, à coleta: a D-247 não vale para o vice); com prova nova, D-264 (PR 1926 Athletico-PR) e D-265 (SE 1999
  Lagartense).
- Recarga: só bra-sp-1 e bra-to-1 pelo fa589a5a9; o resto espera a D-263. Recados: 29/12 (2) ao Brasil e 29/12 (8) ao agente 1.
  Roteiro: `revisao/RC6/brutos/brief-br-29-12-b.md`.

`achados.csv` em 29/12 (8): 3381 achados, 403 abertos (30 altos, 143 médios, 230 baixos), 2491 corrigidos, 487
`nao-e-erro`. Abertos por dono: Europa 141, Brasil 77, banco e painel 72, América do Sul 58, Ásia 22, África 20,
Oceania 7, CONCACAF 6.

## 33. Oceania: 2º parecer de 29/12 (7eba611b), reconferência de 30/12/2026

- **OC13:** 7 ids: 3 corrigidos (RC5-423: 810 jogos da nzl-2 conferidos linha a linha; RC5-424; RC5-425), 4 abertos sem fonte;
  D-261 certa nos 6 casos; nenhuma regressão (só a sam-1 2017, 57 -> 55 jogos, pela D-261). Novos RC5-451 e 452 (baixos). As 10
  recarregam pelo 7eba611be. A troca "data aproximada" -> texto da D-246 é só aplicação (135 de 136; a nzl-1 1996-97-0092 fica fora).
- Recados: 30/12 à Oceania e ao agente 1. (O 7eba611be subiu ao GitHub junto com o push do fd9f1c794 da revisão, por erro do
  comando de push; o commit é todo da coleta Oceania e estava completo.)

`achados.csv` em 30/12: 3383 achados, 402 abertos (30 altos, 143 médios, 229 baixos), 2494 corrigidos, 487 `nao-e-erro`.
Abertos por dono: Europa 141, Brasil 77, banco e painel 72, América do Sul 58, Ásia 22, África 20, Oceania 6, CONCACAF 6.

## 34. Conferência de 43d7be47 e 5044675b do agente 1 (30/12/2026)

- **T14:** site = GitHub (208); SP e TO pelo fa589a5a9 e as 10 da Oceania pelo 7eba611be iguais ao pacote; nada fora da lista
  mudou. RC5-426 corrigido (339 de 339 Duelos). Novo RC5-453 (baixo: Duelo sem adversário comum). Recado: 30/12 (2) ao
  agente 1. Scripts: `revisao/RC6/T14/`.

`achados.csv` em 30/12 (2): 3384 achados, 402 abertos (30 altos, 142 médios, 230 baixos), 2495 corrigidos, 487 `nao-e-erro`.

## 35. América do Sul: reconferência de 95cd0159 (30/12/2026)

- **SA13 a SA15:** 58 ids contra c91955e24: 36 corrigidos, 22 abertos; os 4 altos corrigidos (RC5-417, VEN2-002, VEN2-004,
  URU3-005); D-257 a D-260 aplicadas. Novos RC5-454 a 470 (5 altos): o ordem_final.chave() aplica pontos por jogo a todo clube
  que passou da 1ª fase, mais largo que a D-263 (ven-1 2020, col-2 2009/2017, ven-3 2011/12, bol-2 2024, per-3 2026).
- Sobem ven-2 e uru-3; recarregam 22 pelo 95cd0159e; esperam ven-1, ven-3, col-2, bol-2, per-3, chi-2.
- Recados: 30/12 à América do Sul e 30/12 (3) ao agente 1. Roteiro: `revisao/RC6/brutos/brief-sa-30-12.md`.

`achados.csv` em 30/12 (3): 3401 achados, 383 abertos (31 altos, 130 médios, 222 baixos), 2531 corrigidos, 487 `nao-e-erro`.
Abertos por dono: Europa 141, Brasil 77, banco e painel 72, América do Sul 39, Ásia 22, África 20, Oceania 6, CONCACAF 6.

## 36. Oceania: parecer de 30/12 e fontes dos 4 abertos (e3b124fb), reconferência de 30/12/2026

- **OC14:** 6 ids: 3 corrigidos (RC5-451, RC5-452, NZL2-009), FIJC-002 `nao-e-erro` (prova nova), 2 abertos (NZLC-005 em parte,
  NZL1-004); D-246 certa nas 135 notas; nenhuma regressão. Os dois "para decidir" a regra decide (fica a base com a divergência;
  D-245 na semifinal de 2001). Novos RC5-471 a 473 (baixos). As 19 recarregam pelo e3b124fb2.
- Recados: 30/12 (2) à Oceania e 30/12 (4) ao agente 1.

`achados.csv` em 30/12 (4): 3404 achados, 382 abertos (31 altos, 129 médios, 222 baixos), 2534 corrigidos, 488 `nao-e-erro`.
Abertos por dono: Europa 141, Brasil 77, banco e painel 72, América do Sul 39, Ásia 22, África 20, CONCACAF 6, Oceania 5.

## 37. Oceania: 2º parecer de 30/12 (a60abe8e), reconferência de 30/12/2026

- **OC15:** os 3 ids (RC5-471 a 473) corrigidos; NZL1-004 e NZLC-005 abertos sem fonte; nenhuma regressão; nzl-copa e fij-copa
  recarregam pelo a60abe8e7. Sem achados novos. Recados: 30/12 (3) à Oceania e 30/12 (5) ao agente 1.
- **eb678bc0 (Oceania, 30/12):** só as 3 notas da fij-copa 2004 com a URL do Internet Archive (conferido pelo diff do pacote);
  a fij-copa recarrega pelo eb678bc0b.
- **D-266 (30/12, regra comum):** pendência sem como ser analisada, depois de procurar fontes novas, fecha "por falta de prova"
  (situação nova "sem-prova" no achados.csv; o pacote fica, o motivo e as fontes tentadas ficam escritos, reabre com fonte
  nova). Aplicada na Oceania (8e68b1db, sem mudança de dados): NZL1-004 e NZLC-005. **A Oceania fica sem abertos.**

## 38. Conferência de abd276ea e 9f10f112 do agente 1 (30/12/2026)

- **T15:** site = GitHub (210); as 42 recargas e subidas (Oceania e3b124fb2 e a60abe8e7, América do Sul 95cd0159e) iguais ao
  pacote; os 3º que mudaram no ar certos pela página (arg-2 1931 e 1971 também). Achou 3 pódios errados que já estavam no ar
  (coleta América do Sul): RC5-474 (alto, arg-2 1932, jogo anulado contado), RC5-475 (alto, arg-1 1919 e arg-2 1959, desempate
  da página), RC5-476 (médio, per-1 1931 e 1933, D-267: somar o bônus da liga de reservas), RC5-477 (baixo).
- **Decisões:** D-266 (fechado por falta de prova, "sem-prova"; Oceania sem abertos) e D-267.
- Recados: 30/12 (7) ao agente 1 e 30/12 (2) à América do Sul.

## 39. Brasil: 2º parecer de 29/12 (d372daa31, 5d8e9cac6, f0a64d701), reconferência de 30/12/2026

- **BR21 a BR25:** 77 ids contra o site: 24 corrigidos, 53 abertos; os 5 altos corrigidos (BA 2022, AM 2019, pódio, PR 1926,
  SE 1999). **O Brasil fica sem nenhum alto** (68 abertos). A ordem da D-263 devolveu 91 dos 131 terceiros estragados pela parte C;
  dos 72 que mudam contra o site, 66 estão certos. Novos RC5-478 a 492 (médios: isento da 1ª fase, punição fora da chave, SC 2022,
  MA 1974, a tabela final da página que o pacote não usa em 14 terceiros, SE 1953/1954/1989, MS 2003, PB 1996).
- **Decisões:** D-268 (o isento: a última fase de liga comum), D-269 (SC 2015 Guarani de Palhoça rebaixado, com nota), D-270
  (TO 2003 pela tabela da página).
- Recarregam pelo f0a64d701: 18 estaduais, a A2, as Séries C e D e a Copa; esperam am, ba, ma, mg, pa, rn, rs, sc, se.
  Recados: 30/12 ao Brasil e 30/12 (8) ao agente 1. Roteiro: `revisao/RC6/brutos/brief-br-30-12.md`.

`achados.csv` em 30/12 (7): 3423 achados, 372 abertos (28 altos, 129 médios, 215 baixos), 2561 corrigidos, 488 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: europa 141, banco-painel 72, brasil 68, sulamerica 43, asia 22, africa 20, concacaf 6.

## 40. Inventário de competições (revisão a fundo) e 1ª revisão da Ásia, lote 1 (30/12/2026)

- **Inventário (INVU1, INVU2, INVS, INVF, INVA, INVC, INVO, INVR):** 211 achados, 193 abertos (68 altos), quem_corrige
  "inventario". O que mais pesa: ~60 linhas "falta" com anos que já estão num pacote (duplicaria jogos), 13 pacotes sem slug na
  linha, a ordem (continentais extintas na camada 8, MUNDO, ~490 estaduais e locais com divisao 1, a copa da camada 3). Parecer:
  como lista serve; como base e ordem da coleta, ainda não. Roteiro: `revisao/RC6/brutos/brief-inv-30-12.md`.
- **Ásia, 1ª revisão do lote 1 (posições 12 a 21):** irq, jor, vie, sgp, idn, cam, oma, kuw, bhr, tkm: 92 abertos (21 altos,
  quase todos de rebaixamento: a repescagem e as notas "NB: relegated"/"no relegation" não são lidas no importar.py comum).
  Relatórios `docs/revisao/<slug>.md`. Roteiro: `revisao/RC6/brutos/brief-as-1a-30-12.md`.
- **Agente 1 (T16):** ca38f178 certo no ar; novo RC5-493 (baixo).
- **Decisões:** D-271 a D-284 (inventário), D-285 a D-290 (Ásia), todas pela recomendação.
- Recados: 30/12 ao inventário, à Ásia (2º), ao agente 1 (9º) e à CONCACAF (D-280).

`achados.csv` em 30/12 (8): 3745 achados, 658 abertos (117 altos, 233 médios, 308 baixos), 2561 corrigidos, 524 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: inventario 193, coleta-europa 141, coleta-asia 114, banco-painel 73, coleta-brasil 68, coleta-sulamerica 43, coleta-africa 20, coleta-concacaf 6.

## 41. América do Sul: reconferência do d7c68337 (parecer de 30/12), 30/12/2026

- **SA16 (Venezuela, Colômbia, Equador, Bolívia) e SA17 (Peru, Chile, Argentina, Uruguai, Paraguai):** nenhuma regressão; nenhum
  campeão, vice ou rebaixado mudou sem id; os terceiros novos batem com a página (ven-1 2020 Deportivo Lara; col-2 2009 Águilas
  Doradas, 2017 Cúcuta; ven-3 2011/12 Policía de Lara; bol-2 2024 Universitario de Sucre; per-3 2026 Sporting Cristal B). Os 3
  jogos gravados duas vezes na arg-1 (1968 e 1976) eram mesmo duplicados.
- O recado de 30/12 (2º) não tinha chegado à coleta: RC5-474 a 477 seguem abertos (2 altos, já no ar antes).
- Achados novos: RC5-494 a 503 (1 médio: RC5-497, per-3 2025 e 2026 contra a Tabla Acumulada) e RC5-504 (D-292, per-3 2015 a 2018).
- **Decisões:** D-291 (ven-3 2011/12: os clubes da Segunda A não são isentos), D-292 (a D-268 também nas fases em comum só de
  mata-mata), D-293 (arg-1 e arg-2 sobem com RC5-474 e 475 abertos).
- **Liberado pelo d7c683376:** recarregam 27 (arg-1 a 3, bol-1 e 2, chi-1 a 3, chi-copa, col-1 e 2, ecu-1 a 3, par-1 a 3, per-1 a 3,
  uru-1 a 3, uru-copa, ven-1, ven-2, ven-copa); sobe a ven-3. Roteiro: `revisao/RC6/brutos/brief-sa-30-12-b.md`.
- Recados: 30/12 à América do Sul (3º, com o recado 2º junto) e ao agente 1 (10º; o Brasil não recarrega até a reconferência do
  8e11eb4a8).

`achados.csv` em 30/12 (9): 3756 achados, 649 abertos (112 altos, 228 médios, 309 baixos), 2581 corrigidos, 524 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: inventario 193, coleta-europa 141, coleta-asia 114, banco-painel 73, coleta-brasil 68, coleta-sulamerica 34, coleta-africa 20, coleta-concacaf 6.

## 42. Agente 1 158884ad e Brasil: parecer de 30/12 (627db01fc, 17483fc10, 8e11eb4a8), 30/12/2026

- **Agente 1 (T17), 158884ad:** RC5-493 corrigido (clube_nome com o pacote na chave; o Paraíso tem de novo os 2 nomes; 0 linha
  repetida com o mesmo pacote; índices de volta); fij-copa no banco = eb678bc0b (518 jogos, 35 edições); site = GitHub (VERSAO
  cdbad99664). Observação: o digital() lê o clube_nome por rowid (a tabela refeita só faz regerar).
- **Brasil (BR26 jogos, BR27 ordem, BR28 tabela da página):** dos 22 ids, 17 corrigidos e 5 abertos (RC5-429: o Futebol Nacional
  tem os autores, o "sem-prova" não vale; RC5-491 pela D-294; RC5-482 SE 1954; RC5-483; RC5-490 nas 6 de tabela partida).
  Nenhum jogo entrou, saiu ou mudou de placar; nenhum campeão nem vice mudou. Mas a generalização do RC5-490 estragou o 3º em 29
  edições certas no site (RC5-517 a 519, altos) e a D-268 aplicada sem isento mudou 11 terceiros (RC5-514). Achados novos:
  RC5-505 a 521 (5 altos, 9 médios, 3 baixos). AL 1996 não-é-erro (D-74).
- **Decisões:** D-294 (ES 1977: grupo dos perdedores um nível abaixo), D-295 (a D-268 só quando há isento; a disputa do 3º decide
  antes), D-296 (a "Final Standings" de soma de pontos da RSSSF não é classificação final).
- **Nenhuma liga do Brasil é recarregada pelo 8e11eb4a8** (o próximo conserto muda a ordem de novo). Lista de partida_id contra o
  site de hoje: revisao/RC6/BR26/ids_lista.csv. Roteiro: `revisao/RC6/brutos/brief-br-30-12-b.md`.
- Recados: 30/12 à coleta Brasil (2º); ao agente 1, o 10º já diz que o Brasil não recarrega.

`achados.csv` em 30/12 (11): 3773 achados, 648 abertos (117 altos, 226 médios, 305 baixos), 2599 corrigidos, 524 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: inventario 193, coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 68, coleta-sulamerica 34, coleta-africa 20, coleta-concacaf 6.

## 43. Inventário de competições: reconferência do e7eb66540 (30/12/2026)

- **IR1 (UEFA), IR2 (CONMEBOL), IR3 (CAF e AFC), IR4 (CONCACAF, OFC e MUNDO), IR5 (a ordem e o guia):** dos 193 ids, 183
  corrigidos, 2 `nao-e-erro` (INVF-007, INVR-019), 8 abertos; nenhuma regressão contra fc675a484. Achados novos: RC5-522 a 553
  (3 altos: RC5-526 La Paz 1950-53 no bol-1, RC5-534 linha partida com a parte no meio, RC5-546 a camada 5 com 2ªs de ilha e
  estaduais antes das 1ªs). O IR5-N08 (camada 7 com 545 linhas) não virou achado: D-299 manteve. O RC5-545 (nzl-1 2021) é da coleta
  Oceania.
- Conferido à mão: a Liga Alef e as ligas de ilha da ncl-2 não sobrepõem a parte (o IR3 tinha listado); Capital Premier, Central
  Federation, Copa Perú e Primera C sobrepõem (juntados no RC5-534).
- **Decisões:** D-297 (MUNDO em 4 passos), D-298 (2ªs extintas e copa de outra época logo depois da camada 7), D-299 (camada 7
  como está), D-300 (copas sub-regionais da CONCACAF continentais), D-301 (linha com buraco: duas linhas), D-302 (Nepal própria,
  camada 9), D-303 (Liga Mayor de Lima ajuste do per-2), D-304 (nzl-1 2021 sem campeão), D-305 (Championnat des Îles fora).
- **Parecer:** a Oceania pode começar o 1º lote (se o Guilherme liberar); as outras confederações esperam os 6 altos do inventário
  e a D-279 no plano (INVR-012, do Guilherme). Roteiro: `revisao/RC6/brutos/brief-inv-reconf-30-12.md`.
- Recados: 30/12 ao inventário (2º) e à coleta Oceania (D-304). `revisao/RC6/consolidar.py` aceita o dono "inventario".

`achados.csv` em 30/12 (12): 3805 achados, 495 abertos (55 altos, 166 médios, 274 baixos), 2782 corrigidos, 526 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 68, inventario 39, coleta-sulamerica 34, coleta-africa 20, coleta-concacaf 6, coleta-oceania 1.

## 44. Oceania: nzl-1 2021 (11475f125, RC5-545), 30/12/2026

- RC5-545 corrigido (D-304): a edição 2021 da nzl-1 só com a fase regional (Northern 112, Central 90, Southern 28 jogos), sem
  campeão, com a nota; as 30 linhas das tabelas fecham com os jogos; os 4 clubes novos com o nome da nzl-2 e da nzl-copa; nenhum
  jogo em dois pacotes; só entraram linhas. **Oceania sem abertos de novo.** Recarga da nzl-1 liberada (recado ao agente 1, 12º).

`achados.csv` em 30/12 (13): 3805 achados, 494 abertos (55 altos, 166 médios, 273 baixos), 2783 corrigidos, 526 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 68, inventario 39, coleta-sulamerica 34, coleta-africa 20, coleta-concacaf 6.

## 45. Inventário: 2ª reconferência, cdedbc9c2 (30/12/2026)

- **IT1 (as linhas) e IT2 (a ordem, o código e o guia):** dos 39 ids, 37 corrigidos (os 6 altos); abertos INVU1-014 e INVR-012
  (do Guilherme: a D-279 no plano). Nenhuma regressão de linha; a ordem refeita com o código do commit sai igual à publicada.
  Achados novos RC5-554 a 563 (1 alto: La Paz 1954-1957 já no bol-1 como Torneo Integrado; 2 médios: a Série B caiu de camada,
  a COPA_EPOCA incompleta).
- **Parecer:** UEFA, CAF, AFC, CONCACAF, OFC e MUNDO prontos para ser a base da coleta; a CONMEBOL depois do RC5-554. Roteiro:
  `revisao/RC6/brutos/brief-inv-reconf2-30-12.md`. Recado: 30/12 ao inventário (3º).

`achados.csv` em 30/12 (14): 3815 achados: 467 abertos (50 altos, 159 médios, 258 baixos), 2820 corrigidos, 526 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 68, coleta-sulamerica 34, coleta-africa 20, inventario 12, coleta-concacaf 6.

## 46. Agente 1 970b66785 e 8605fe60c (T19) e inventário 75a286c18 (IU1), 30/12/2026

- **T19:** América do Sul pelo d7c683376 (27 recargas e a ven-3 nova) e nzl-1 pelo 11475f125: site = GitHub (211; VERSAO
  835ad97e82); banco = pacote e painel = banco nas 29; nenhum campeão nem vice mudou; os 4 terceiros certos; nenhum jogo certo
  sumiu; Brasil, chn-1, ncl-2 e Europa nova intactos; 114 telas, 0 erro. Novo: RC5-564 (ven-3 x ven-copa: 4 clubes com dois
  cadastros; coleta América do Sul). Roteiro: `revisao/RC6/brutos/brief-t19-30-12.md`; notas por id em revisao/RC6/T19/reconf_T19_notas.csv.
- **IU1 (3ª reconferência do inventário):** os 10 ids corrigidos (RC5-554 a 563), nenhuma regressão; novos RC5-565 (médio: mais
  copas de outra época para a camada 8) e RC5-566 a 569 (baixos). **Parecer: o inventário está pronto para ser a base da coleta
  nas 6 confederações e no MUNDO** (7 abertos, nenhum alto; falta o Guilherme pôr a D-279 no plano, INVR-012). Roteiro:
  `revisao/RC6/brutos/brief-inv-reconf3-30-12.md`.
- Recados: 30/12 ao inventário (4º), ao agente 1 (13º) e à América do Sul (4º, RC5-564).

`achados.csv` em 30/12 (16): 3821 achados: 463 abertos (49 altos, 158 médios, 256 baixos), 2830 corrigidos, 526 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 68, coleta-sulamerica 35, coleta-africa 20, inventario 7, coleta-concacaf 6.

## 47. Inventário: 4ª reconferência, 2cb4e9845 (30/12/2026)

- Conferido pela revisão (sem revisor à parte): RC5-565 a 569 corrigidos (21 copas para a camada 8, as soviéticas, iugoslavas e a
  President's Cup coreana na 13; La Paz; Central e Southern League "(desde 2021)" sem id antigo citado; a tabela de 11 camadas no
  guia; a Copa República de volta à 13). Regressão contra 75a286c18: nenhuma (5.206 linhas, 420 partes; 15 e 19 colunas em todas).
- **Inventário com 2 abertos** (INVU1-014, motivo aceito; INVR-012, do Guilherme: a D-279 no plano). Pronto para ser a base da
  coleta nas 6 confederações e no MUNDO. Recado: 30/12 ao inventário (5º).

`achados.csv` em 30/12 (17): 3821 achados: 458 abertos (49 altos, 157 médios, 252 baixos), 2835 corrigidos, 526 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 68, coleta-sulamerica 35, coleta-africa 20, coleta-concacaf 6, inventario 2.

## 48. Retomada (02/01/2027): inventário 664c4ccd9 e recados de retomada

- INVR-012 corrigido (664c4ccd9: a D-279 na seção 1.4 do plano de coleta; recados por agente em docs/inventario/, com os números
  que batem com o ordem). Nenhum dado do inventário mudou. **O inventário fica com 1 aberto (INVU1-014).** A África pergunta ao
  Guilherme se a Ligi Kuu ya Zanzibar entra no 1º lote ou no fim da fase 1.
- O limite de uso parou o trabalho em 30/12: a reconferência do Brasil 596e7d9d7 (BR29 a BR31) foi retomada em 02/01. Recados
  de retomada aos agentes 1, inventário, Brasil, América do Sul (pede o recado de volta do 76d1f5d49 e do 29166d9b6), Oceania e
  Ásia (pede o recado de volta do 20a34d25a).

`achados.csv` em 02/01: 3821 achados: 457 abertos (49 altos, 156 médios, 252 baixos), 2836 corrigidos, 526 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 68, coleta-sulamerica 35, coleta-africa 20, coleta-concacaf 6, inventario 1.

## 49. Brasil: reconferência do 2º parecer de 30/12 (b77996571, 26f48fa12, 596e7d9d7), 02/01/2027

- **BR29 (jogos), BR30 (ordem), BR31 (tabela da página)** (interrompidos pelo limite de uso em 30/12 e retomados em 02/01): dos
  22 ids, 17 corrigidos, 5 abertos (RC5-509, 517, 482, 483, 490). Nenhum campeão nem vice mudou; nenhum jogo certo sumiu. Mas os
  códigos novos estragaram outras edições: RC5-570 a 588 (5 altos: 79 gols sumidos pelo leitor de autores, RC5-570; SC 1995 com
  rebaixado em 3º, RC5-580; tabela de fase aceita como classificação, RC5-585; BA 2006 soma de pontos, RC5-587; e o 517).
- **Decisões:** D-306 (ES 1977: a campanha dentro de cada bloco) e D-307 (os 12 "cancelled"/"annulled" caso a caso).
- **Nenhuma liga do Brasil é recarregada pelo 596e7d9d7** (o próximo conserto mexe de novo no código comum). Lista de partida_id
  contra o site de hoje: revisao/RC6/BR29/ids_lista.csv. Roteiro: `revisao/RC6/brutos/brief-br-30-12-c.md`. Recado: 02/01 à
  coleta Brasil.

`achados.csv` em 02/01 (2): 3840 achados: 459 abertos (49 altos, 157 médios, 253 baixos), 2853 corrigidos, 526 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 114, banco-painel 72, coleta-brasil 70, coleta-sulamerica 35, coleta-africa 20, coleta-concacaf 6, inventario 1.

## 50. América do Sul 29166d9b6 (SA18, SA19) e Ásia lote 1, parte 2 (AS21), 02/01/2027

- **América do Sul:** 76d1f5d49 e 29166d9b6 reconferidos contra o d7c683376: nenhuma regressão; os 2 altos (RC5-474, 475)
  corrigidos; 14 corrigidos, RC5-503 não-é-erro; novos RC5-589 a 592 (baixos). **A coleta fica com 24 abertos e nenhum alto.**
  D-308 (o bônus fracionário da D-267 na observação). Recarregam pelo 29166d9b6: arg-1, arg-2, arg-3, bol-2, chi-1, chi-2, chi-3,
  chi-copa, per-1, per-3, uru-3, ven-2, ven-3, ven-copa. Roteiro: `revisao/RC6/brutos/brief-sa-02-01.md`.
- **Ásia, AS21 (sgp-1, oma-1, jor-1, bhr-1, tkm-1):** 33 de 34 corrigidos (todos os altos), sem regressão; novos RC5-593 a 595
  (grafias). As 5 sobem pelo commit de cada pacote. Perguntas da Ásia ao Guilherme esperam o AS20 e o AS22. Roteiro:
  `revisao/RC6/brutos/brief-as-02-01.md`.
- Recados: 02/01 à América do Sul e ao agente 1 (14º).

`achados.csv` em 02/01 (3): 3847 achados: 418 abertos (39 altos, 144 médios, 235 baixos), 2900 corrigidos, 527 `nao-e-erro`, 2 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 84, banco-painel 72, coleta-brasil 70, coleta-sulamerica 24, coleta-africa 20, coleta-concacaf 6, inventario 1.

## 51. Ásia: reconferência do lote 1 (AS20) e das ligas do site e do bloco (AS22), 02/01/2027

- **AS20 (idn, kuw, irq, vie, cam):** 48 corrigidos (todos os altos), 4 `sem-prova`, 1 `nao-e-erro`, 5 abertos; sobem irq-1,
  vie-1, kuw-1 e cam-1; a idn-1 espera o RC5-596 (dois 3º sem base). Novo RC5-597: o bloco usa a D-268 sem isento (contra a D-295).
- **AS22 (as 11 do site e a chn-1):** 18 corrigidos (os altos da chn-1), 4 abertos baixos; a chn-1 sobe pelo 41d747dda; recarregam
  qat, ksa, uae, irn, tha, mas, uzb, kor (aus-1 pelo 2e90693bb: o 1e0f2837c tem a regressão RC5-604). Novos RC5-600 a 603 (altos de
  rebaixamento, já no ar iguais) e RC5-604 a 615.
- **Decisões:** D-309 (uae-1 2003/04 vice Shabab Al-Ahli), D-310 (chn-1 1961 os 19 pela D-263), D-311 (vie-1 1987 Wikipédia),
  D-312 (duas Wikipédias como duas fontes), D-313 (grafias entre temporadas), D-314 (recarga com os altos já no ar).
- **A coleta Ásia fica com 33 abertos, 4 altos.** 1ª revisão das 26 dos lotes 4 a 7 começou (AS23 a AS27; roteiro
  `revisao/RC6/brutos/brief-as-1b-02-01.md`). Recados: 02/01 à Ásia e ao agente 1 (15º).

`achados.csv` em 02/01 (4): 3867 achados: 367 abertos (27 altos, 125 médios, 215 baixos), 2966 corrigidos, 528 `nao-e-erro`, 6 `sem-prova`.
Abertos por dono: coleta-europa 141, banco-painel 72, coleta-brasil 70, coleta-asia 33, coleta-sulamerica 24, coleta-africa 20, coleta-concacaf 6, inventario 1.

## 52. Agente 1: 04a6f8bf9 e 6164b6fbf (T20), 02/01/2027

- América do Sul pelo 29166d9b6 (14 recargas, RC5-564), 10 ligas novas da Ásia (sgp, oma, jor, bhr, tkm, irq, vie, kuw, cam, chn-1)
  e 9 recargas da Ásia (aus-1 pelo 2e90693bb): site = GitHub (221), banco = pacote, painel = banco; nenhum campeão, vice ou
  rebaixado mudou; 12 terceiros certos; 525 cadastros novos sem duplicado; 274 telas, 0 erro. Novos RC5-616 e 617 (baixos).
  Roteiro: `revisao/RC6/brutos/brief-t20-02-01.md`. Recado: agente 1 (16º).
- Em curso: América do Sul bcba5894 (SA20; `brief-sa-02-01-b.md`); 1ª revisão das 26 da Ásia (AS23 a AS27).

`achados.csv` em 02/01 (5): 3869 achados: 369 abertos (27 altos, 125 médios, 217 baixos), 2966 corrigidos, 528 `nao-e-erro`, 6 `sem-prova`.
Abertos por dono: coleta-europa 141, banco-painel 74, coleta-brasil 70, coleta-asia 33, coleta-sulamerica 24, coleta-africa 20, coleta-concacaf 6, inventario 1.

## 53. América do Sul: reconferência do bcba5894 (SA20), 02/01/2027

- Base 29166d9b6: nenhuma regressão; RC5-589 a 592 corrigidos; CH-028 `sem-prova` (D-266 aceita; 791 datas do solofutbol pelo
  Wayback, todas conferidas); arg-1 1959 não-é-erro. Novos RC5-618 a 622 (3 médios: a final do chi-1 1970 que falta; 243 mandos
  invertidos na chi-1 1967-1970; o jogo com o clube errado na chi-2 1967). As 7 recarregam pelo bcba5894. Roteiro:
  `revisao/RC6/brutos/brief-sa-02-01-b.md`. Recados: 02/01 à América do Sul (2º) e ao agente 1 (17º).

`achados.csv` em 02/01 (6): 3874 achados: 369 abertos (27 altos, 128 médios, 214 baixos), 2970 corrigidos, 528 `nao-e-erro`, 7 `sem-prova`.
Abertos por dono: coleta-europa 141, banco-painel 74, coleta-brasil 70, coleta-asia 33, coleta-sulamerica 24, coleta-africa 20, coleta-concacaf 6, inventario 1.

## 54. Ásia: 1ª revisão das 26 dos lotes 4 a 7 (AS23 a AS27), 02/01/2027

- hkg, lib, ind, kgz, tjk (AS23); ban, phi, tpe, syr, mya (AS24); mng, bhu, prk, mdv, ple (AS25); bru, lao, mac, afg, nep (AS26);
  tls, sri, yem, pak, gum, nmi (AS27). Relatórios em `docs/revisao/<slug>.md`. 154 achados (91 abertos: 6 altos, 29 médios, 56
  baixos; 63 `nao-e-erro`). O rebaixamento, foco da revisão, bate quase todo edição a edição.
- **Altos:** KGZ1-001, BAN1-001, MNG1-001, BHU1-001, MDV1-001 (D-315), SRI1-001 (D-319). As outras 20 sobem pelo commit dado.
- **Decisões:** D-315 (mdv-1 2018 4-4, vice Maziya), D-316 (sri-1 1997 vice Renown), D-317 (pak-1 Karachi um clube), D-318 (lib-1
  Olympic Beirut = Tripoli SC), D-319 (readmitido: a D-269 como regra única, com a marca e a nota), D-320 (yem-1 2025/26 fora).
- Defeitos comuns: resultado sem placar como "awd"; readmitidos; D-75 desigual; grafias; rebaixados fora da tabela; RC5-597.
  Roteiro: `revisao/RC6/brutos/brief-as-1b-02-01.md`. Recados: 02/01 à Ásia (2º) e ao agente 1 (18º).

`achados.csv` em 02/01 (7): 4023 achados: 458 abertos (33 altos, 153 médios, 272 baixos), 2970 corrigidos, 588 `nao-e-erro`, 7 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 122, banco-painel 74, coleta-brasil 70, coleta-sulamerica 24, coleta-africa 20, coleta-concacaf 6, inventario 1.

## 55. América do Sul: reconferência do ec0e20ca (SA21), 02/01/2027

- Os 6 ids corrigidos (RC5-498, 618 a 622); nenhuma regressão; os 2 rebaixados novos da arg-1 1930 confirmados (página e Wikipédia es).
  Novo RC5-623 (baixo). arg-1, arg-2, chi-1, chi-2 recarregam pelo ec0e20ca. A coleta fica com 19 abertos, nenhum alto. Roteiro:
  `revisao/RC6/brutos/brief-sa-02-01-c.md`. Recados: 02/01 à América do Sul (3º) e ao agente 1 (19º).
- Em curso: T21 (agente 1 5e06f2ecc e 2b63eff0c).

`achados.csv` em 02/01 (8): 4024 achados: 453 abertos (33 altos, 150 médios, 270 baixos), 2976 corrigidos, 588 `nao-e-erro`, 7 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 122, banco-painel 74, coleta-brasil 70, coleta-africa 20, coleta-sulamerica 19, coleta-concacaf 6, inventario 1.

## 56. América do Sul: conferência do 5916145f (RC5-623), 02/01/2027

- RC5-623 corrigido (2 linhas da chi-1 1970 pelo mando da RSSSF); a chi-1 recarrega pelo 5916145f (vai com o próximo recado ao
  agente 1). Novo RC5-624 (baixo, chi-1 1967-0162, apontado pela coleta). Em curso: T21 (agente 1: 5e06f2ecc, 2b63eff0c, d312a28a)
  e Brasil 518a58421 (BR32 a BR34).

`achados.csv` em 02/01 (9): 4025 achados: 453 abertos (33 altos, 150 médios, 270 baixos), 2977 corrigidos, 588 `nao-e-erro`, 7 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 122, banco-painel 74, coleta-brasil 70, coleta-africa 20, coleta-sulamerica 19, coleta-concacaf 6, inventario 1.

## 57. Agente 1: 5e06f2ec, 2b63eff0 e d312a28a (T21), 02/01/2027

- Os três conferidos: site = GitHub (241), banco = pacote, painel = banco; nenhum clube de verdade perdeu escudo com a regra nova
  do ESC/COR; RC5-617 fechado; RC5-616 aberto (chn-1 1966 e 1976 perderam a citação da RSSSF). Novos RC5-625 a 629 (baixos).
  Recado ao agente 1 (20º), com a chi-1 pelo 5916145f. Roteiro: `revisao/RC6/brutos/brief-t21-02-01.md`.
- Em curso: Brasil 518a58421 (BR32 a BR34) e Ásia, as 47 (AS28 a AS32, `brief-as-02-01-b.md`).

`achados.csv` em 02/01 (10): 4030 achados: 457 abertos (33 altos, 150 médios, 274 baixos), 2978 corrigidos, 588 `nao-e-erro`, 7 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 123, banco-painel 77, coleta-brasil 70, coleta-africa 20, coleta-sulamerica 19, coleta-concacaf 6, inventario 1.

## 58. América do Sul: conferência do 2564bd5c (RC5-624), 02/01/2027

- RC5-624 corrigido (chi-1 1967-0162 pelo estádio, com a revista Estadio como 3ª fonte). A América do Sul fica com 18 abertos, nenhum
  alto, todos com motivo aceito. O recado 20º ao agente 1 passa a recarregar a chi-1 pelo 2564bd5c (as 3 linhas).

`achados.csv` em 02/01 (11): 4030 achados: 456 abertos (33 altos, 150 médios, 273 baixos), 2979 corrigidos, 588 `nao-e-erro`, 7 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 123, banco-painel 77, coleta-brasil 70, coleta-africa 20, coleta-sulamerica 18, coleta-concacaf 6, inventario 1.

## 59. Brasil: reconferência do 518a58421 (BR32 a BR34), 02/01/2027

- Dos 24 ids, 18 corrigidos (os altos RC5-580, 585, 587, 517 e as tabelas); nenhum campeão nem vice mudou; nenhuma tabela certa caiu.
  Abertos: RC5-570 (alto: os pacotes de bra-serie-c e bra-pi-1 ficaram fora do commit), 509, 583, 482, 483, 490. Novos RC5-630 a 642
  (1 regressão: RC5-638, SE 2006 sem a classificação por rodada). **O Brasil fica com 65 abertos, 1 alto.**
- **Decisões:** D-321 (desempate com isento pelas fases em comum), D-322 (a bra-se-1 espera).
- **Recarregam pelo 518a58421 28 ligas** (todas menos bra-serie-c, bra-pi-1 e bra-se-1). Lista de partida_id contra o site:
  revisao/RC6/BR32/ids_lista.csv. Roteiro: `revisao/RC6/brutos/brief-br-02-01.md`. Recados: Brasil (2º) e agente 1 (21º).
- Em curso: Ásia, as 47 (AS28 a AS32) e CONCACAF (CC20, CC21; `brief-cc-02-01.md`).

`achados.csv` em 02/01 (12): 4043 achados: 451 abertos (29 altos, 145 médios, 277 baixos), 2997 corrigidos, 588 `nao-e-erro`, 7 `sem-prova`.
Abertos por dono: coleta-europa 141, coleta-asia 123, banco-painel 77, coleta-brasil 65, coleta-africa 20, coleta-sulamerica 18, coleta-concacaf 6, inventario 1.

## 60. Ásia: reconferência das 47 (AS28 a AS32), 02/01/2027

- Todos os altos corrigidos (os de rebaixamento do site, o lote 1 e os 6 dos lotes 4 a 7); 116 corrigidos, 5 `sem-prova`, 1
  `nao-e-erro`; nenhuma regressão, menos a vie-1 1986 (RC5-643, a vie-1 espera). Novos RC5-643 a 678 (nenhum alto). **A Ásia fica com
  37 abertos e nenhum alto.**
- **Decisões:** D-323 (kuw-1 2020/21 sem a marca), D-324 (a D-253 para todas, artilheiro), D-325 (a D-312 só para artilheiro).
- **Sobem 7 e recarregam 38** (a kuw-1 pelo 44aae9308). Roteiro: `revisao/RC6/brutos/brief-as-02-01-b.md`. Recados: Ásia (3º) e
  agente 1 (22º).
- Em curso: CONCACAF (CC21; o CC20 voltou com 6 altos de ordem e a D-280).

`achados.csv` em 02/01 (13): 4079 achados: 365 abertos (19 altos, 123 médios, 223 baixos), 3113 corrigidos, 589 `nao-e-erro`, 12 `sem-prova`.
Abertos por dono: coleta-europa 141, banco-painel 77, coleta-brasil 65, coleta-asia 37, coleta-africa 20, coleta-sulamerica 18, coleta-concacaf 6, inventario 1.

## 61. CONCACAF: reconferência do 430c1fe4 (CC20) e varredura das 41 (CC21), 02/01/2027

- CC20: RC5-227, 228, 231 corrigidos; D-245 e D-246 aplicadas; a D-247 (de 26/12) usa pontos por jogo para todo eliminado e mudou o 3º
  em 27 edições (6 erradas: RC5-680 a 684, regressões); D-280 não feita (RC5-679). CC21: 37 achados (6 altos: mex-1 rebaixados e 3º,
  gua-1, pan-1 rebaixados e 3º, pur-1). **A CONCACAF fica com 48 abertos, 12 altos.**
- **Decisões:** D-326 (mex, usa, hon recarregam), D-327 (glp-1 recarrega com a D-280 aberta), D-328 (a D-259 aos ~75 jogos já
  coletados), D-329 (rebaixado que fica por multa, compra ou torneio de acesso: com a marca e a nota).
- **Recarregam 33**; esperam crc, hai, nca, pan, tca. Roteiro: `revisao/RC6/brutos/brief-cc-02-01.md`. Recados: CONCACAF e agente 1 (23º).
- Em curso: T22 (agente 1, 19c20a34).

`achados.csv` em 02/01 (14): 4124 achados: 407 abertos (31 altos, 149 médios, 227 baixos), 3116 corrigidos, 589 `nao-e-erro`, 12 `sem-prova`.
Abertos por dono: coleta-europa 141, banco-painel 77, coleta-brasil 65, coleta-concacaf 48, coleta-asia 37, coleta-africa 20, coleta-sulamerica 18, inventario 1.

## 62. Agente 1: 19c20a34 (T22), 02/01/2027

- chi-1 pelo 2564bd5c e as 28 do Brasil pelo 518a58421 conferidas (46 terceiros, exatamente a lista); RC5-616, 625, 626, 627, 629
  fechados. D-330 (escudo de clube antigo de fusão: sem escudo). Novos RC5-724 a 728 (baixos). Roteiro:
  `revisao/RC6/brutos/brief-t22-02-01.md`. Recado: agente 1 (24º). Em curso: Brasil dfaa0825b (BR35, BR36).

`achados.csv` em 02/01 (15): 4129 achados: 407 abertos (31 altos, 149 médios, 227 baixos), 3121 corrigidos, 589 `nao-e-erro`, 12 `sem-prova`.
Abertos por dono: coleta-europa 141, banco-painel 76, coleta-brasil 66, coleta-concacaf 48, coleta-asia 37, coleta-africa 20, coleta-sulamerica 18, inventario 1.

## 63. Brasil: reconferência do dfaa0825b (BR35, BR36), 02/01/2027

- Dos 15 ids, 11 corrigidos (o alto RC5-570: a Série C e o PI com os gols; os anulados; SE 2006 por rodada; D-321). Novos RC5-729 a
  739 (4 altos: SE 1997, RR 1983, RS 1939/RO 1984 e RS 1935; 1 regressão média no PR 2024). **O Brasil fica com 66 abertos, 4 altos.**
- **Decisões:** D-331 (os pontos da última fase só desempatam quando ela é fase de verdade), D-332 (W.O. atrás da derrota em campo).
- **Recarregam 28 pelo dfaa0825b** (com a bra-serie-c, a bra-pi-1 e a bra-se-1); esperam bra-pr-1, bra-rr-1, bra-rs-1. Roteiro:
  `revisao/RC6/brutos/brief-br-02-01-b.md`. Recados: Brasil (3º) e agente 1 (25º).

`achados.csv` em 02/01 (16): 4140 achados: 407 abertos (34 altos, 148 médios, 225 baixos), 3132 corrigidos, 589 `nao-e-erro`, 12 `sem-prova`.
Abertos por dono: coleta-europa 141, banco-painel 76, coleta-brasil 66, coleta-concacaf 48, coleta-asia 37, coleta-africa 20, coleta-sulamerica 18, inventario 1.
