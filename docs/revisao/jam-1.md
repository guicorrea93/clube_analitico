# Revisão — Campeonato Jamaicano (`jam-1`)

Revisão da 4ª rodada (grupo CCC), 03/12/2026. Ids `JAM1-001` a `JAM1-011` (achados no `achados_CCC.csv` do scratchpad,
para o agente principal juntar). Nada foi corrigido.

**Resumo.** Campeões e vices das 52 edições batem com a Wikipédia en (52/52). Os erros estão na classificação (Olympic
Gardens sumido em 1998/99; 3º e 4º lugar errados em 6 edições; 1997/98 calculada com resultados parciais), em jogos de
outra competição (copa Jackie Bell em 2000/01) e nas datas (ano trocado em 624 jogos, 223 deles em 2027; mata-mata com a
data do último jogo da liga). Placares: 269 de 274 iguais na amostra independente.

## A. Edições e títulos
- **Conferido:** campeão e vice das 52 edições contra a Wikipédia en "Jamaica Premier League" (tabela "Finalists by
  Season"): 52/52 iguais (Hazard United 2001/02-2002/03 = Portmore United e Seba = Montego Bay United, como a coleta
  decidiu). 1978/79 e 2019/20 sem campeão, 1981/82 e 2020/21 sem edição: confere.
- **3º e 4º** (a Wikipédia dá de 2005/06 a 2012/13 e de 2018/19 a 2025/26, 15 edições): 9 certos, 6 errados
  (**JAM1-002**, alta, no ar no Pódio): a disputa do 3º lugar não decide o 3º e semifinalistas ficam em 5º e 6º.
- Nomes da época (National League, National Premier League, Jamaica Premier League): certos.
- 1978/79 some do painel (51 edições em vez de 52): **JAM1-010** (banco-painel, vale para cuw/tri/sur).

## B. Classificação
- **JAM1-001** (alta): 1998/99 sem o Olympic Gardens (7º); a linha "(Kingston?)" cai no leitor.
- **JAM1-003** (alta): 1997/98 calculada com os resultados conhecidos; a página tem a tabela de 14 (só pontos) e a ordem
  sai outra (Harbour View 9º em vez de 6º); "Waterside de Kingston" (1 jogo, "Moved Matches") entra como 15º clube.
- Avisos do painel: **1983/84** (Harbour View) e **1996/97** (Constant Spring, Tivoli): só as semifinais/final da página,
  LIMITE DA FONTE (o painel deve tratar: PN4-018). **1998/99** (Olympic Gardens): ERRO DO PACOTE (JAM1-001).
  **2000/01** (Bull Bay, Cooreville Gardens, Real Mona, Shortwood United, Whitfield Town): ERRO DO PACOTE, são jogos
  da copa Jackie Bell (**JAM1-005**).
- Pontos por vitória 2 até 1994/95 e 3 depois: certo.

## C. Jogos
- **Varredura** (revisao/CCC/varredura.py e datas_repetidas.py): "Final" com 148 jogos em 1997/98 (**JAM1-004**: liga
  inteira na fase "Final", playoff repetido, jogo do meio da temporada que "not league match"); "Final" com 5 jogos em
  2000/01 (JAM1-005); fases fora de ordem em 2000/01 e 2004/05 (**JAM1-011**); 133 "clube com 2 jogos no mesmo dia",
  quase todos efeito das datas herdadas (JAM1-007) e do ano trocado (JAM1-006); jogos "repetidos" = jogo abandonado +
  replay (certo) ou liga x mata-mata com a mesma data (JAM1-007).
- **Datas:** **JAM1-006** — o leitor comum troca o ano quando um adiado de janeiro aparece no meio de dezembro: 2007/08
  (150 jogos), 2018/19 (100), 2023/24 (143), 2025/26 (231; 223 com data em 2027). Lista com a data proposta:
  `revisao/CCC/datas_ano_errado.csv`. **JAM1-007** — mata-mata com a data e a rodada do último jogo da liga (o "First
  Legs [May 15]" não é lido): `revisao/CCC/datas_mata_mata_herdadas.csv`.
- **Amostra de placares** (fontes que a coleta não usou):
  - 2000s: ogol, National Premier League 2008/09 (página do calendário): 41 jogos achados, 41 placares iguais, 37 datas
    iguais (4 diferem);
  - 2010s: Wikipédia en "2015–16 National Premier League" (5 jogos do mata-mata): 5/5 placares; a final com a data
    herdada;
  - 2020s: matriz de resultados da Wikipédia "2025–26 Jamaica Premier League": 209 jogos, 206 iguais (3 divergências
    RSSSF x Wikipédia, sem 3ª fonte); caixas de jogo 2023/24 e 2025/26 (19 jogos do mata-mata): placares iguais (2 com o
    mando trocado na Wikipédia), datas 0/19 certas.
  - Antes de 2000 não há fonte independente com jogos (só a RSSSF; Gleaner/Observer seriam o caminho).
- **Cobertura:** 2011/12 só com a tabela; o ogol tem o calendário (**JAM1-009**).
- Jogos "bt/lt/[away win]" de 1998/99 a 2002/03 ficam fora (sem placar): decisão da coleta, ok; o painel não mostra jogo
  sem placar (PN4-014, já registrado).

## D. Gols e artilheiros
- Não conferido (sem fonte independente de artilheiros; 2.457 de 12.941 gols com autor, só em 2003/04-2010/11).

## E. Clubes
- 60 clubes, todos JAM; nenhum nome colide com clube de outro país (Santos de Kingston, Benfica de Lime Hall, Waterside de
  Kingston já com a cidade). "Harbour View", "Portmore United", "Racing United", "Cavalier" são únicos no banco.
- Hazard United (May Pen) x Portmore United: decisão do Guilherme de 02/12, não reaberta.
- "Humble Lion" é a grafia da RSSSF (o clube é Humble Lions FC): sem achado.
- Escudos: 0 de 56 (já no CL4-035).

## F. Painel (site, Chrome sem janela)
- Telas olhadas: Jogos 2025/26 (ordem puxada pelas datas erradas: os adiados de jan/2026, gravados em 2025, abrem a
  lista), Resumo 2000/01. Edição 1978/79 ausente (JAM1-010).
- Prints: SCRATCH/CCC/jam_2025_26_jogos.png, jam_2000_01_jogos.png.

## Não deu para conferir
Fase de liga até 1996/97 (não há fonte com os jogos), artilheiros, autores de gol, os anos 1998/99-2002/03 jogo a jogo.

## Perguntas ao Guilherme
Nenhuma nova nesta competição.
