# Revisão: Campeonato Georgiano (`geo-1`)

Data: 25/12/2026 (primeira revisão). Revisor: grupo GEO1. Achados com prefixo `GEO1` (11: 0 altos, 5 médios, 2 baixos, 4
`nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"); a geo-1 não está no banco local nem no
site (https://clubeanalitico.pages.dev/dados/geo-1.js devolve a página inicial). Teste de carga numa cópia do banco: "38 edições, 7835
jogos, 55 clubes novos -> OK" (banco de teste apagado).

**Resumo.** Os 38 campeões, vices e 3º batem com a Wikipédia ru, e as classificações e os rebaixados de 1990 a 2019 também (31
edições, inclusive as fases com a metade dos pontos). Os 1.710 jogos de 2017 a 2026 batem com o transfermarkt. Sobram datas do ogol em
jogos fora do fim de semana, a ordem do 7º para baixo em 2016 (D-02), o mando de 1990 a 1993/94 (a matriz ru dá uma 3ª opinião),
nomes de época que o código descarta e duas perguntas de identidade (TSU/Shevardeni e Merani/FC Tbilisi).

## Pacote (números da ficha)
- 38 edições, 7.835 jogos (5.410 com data, 5.920 com rodada), 21.836 gols (4.590 com autor), 55 clubes, 0 artilheiros: conferem com os
  CSVs do pacote.
- Varredura de tela adaptada ao pacote (`revisao/GEO1/varredura_pacote.py`, saída `revisao/GEO1/varredura.txt`): sem clube contra ele
  mesmo, jogo repetido, 2 jogos no mesmo dia, data fora da temporada, campeão fora do 1º, posição repetida ou pontos que não fecham.
  Avisos: "mesmo mando repetido" nas temporadas de 3 e 4 turnos (normal), "pontos fora de ordem" entre grupos finais (normal) e em 2016
  (a ordem pelos play-offs), e a "fase fora de ordem" de 2000/01 que o recado já explica.
- Autores: 1 nome com lixo (**GEO1-005**); nenhum jogo com mais autores que gols. W.O.: 62 `awd` com 3-0 e 7 derrotas para os dois sem
  gols (o recado avisa o agente 1; o site não mostra jogo sem placar, PN4-014).
- Clubes contra o banco e os outros pacotes (`revisao/GEO1/identidade.txt`): nenhuma colisão de nome; Dinamo Tbilisi, Torpedo Kutaisi,
  Guria Lanchkhuti, Locomotive Tbilisi e Spartaki Tbilisi com as mesmas chaves da urs-1 (**GEO1-011**, `nao-e-erro`).

## A. Edições e títulos
- 38 edições = os 38 títulos "as independent championship" da RSSSF, com as temporadas de transição: 1990 (ano civil), 1991 (primavera,
  turno único de 20, 190 jogos), 1991/92 a 2015/16, 2016 (outono: grupos Red e White, final, play-off de 3º e barragens) e 2017 a 2026
  (ano civil). Campeão, vice e 3º iguais aos da Wikipédia ru, 38 de 38 (**GEO1-008**, `nao-e-erro`). As chaves "1991"/"1991/92" e
  "2015/16"/"2016" não são únicas pelo ano: o recado já avisa o agente 1.

## B. Classificação e rebaixados
- Amostra: as tabelas de 1990 a 2019 contra as páginas de temporada da Wikipédia ru (`revisao/GEO1/ruwiki_tabelas.py`, saída
  `ruwiki_tabelas.txt`, e os grupos finais lado a lado); 2017 a 2026 contra o transfermarkt (`comparar_tm_tabelas.txt`); a ordem contra
  a tabela da RSSSF do pacote (`ordem_fontes.py`: nenhuma diferença). Posições e pontos iguais em 31 edições, inclusive 1993/94 (grupos
  finais, D-74), 1999/00 a 2003/04 (a metade dos pontos) e 2011/12 a 2013/14 (**GEO1-009**, `nao-e-erro`).
- Rebaixados de cada temporada contra as seções "Изменения" / "покинули" da ru: todos batem, com as desistências da guerra (1990,
  1991/92, 1992/93, 1993/94) e as outras saídas do NAO_REBAIXADOS (2005/06, 2006/07, 2008/09, 2014/15); a ru confirma que o Iveria
  caiu em 1991 no jogo com o Mretebi e que o FC Tbilisi e o Tskhinvali ficaram em 2005/06 pelas barragens.
- **GEO1-002** (media) 2016: do 7º para baixo a ordem segue "posição no grupo" e não a D-02 (Dila 17 pts em 9º, abaixo do Locomotive
  15); e os números só contam a fase de grupos. Nenhuma fonte publica essa ordem.
- Onde a coleta pediu para olhar: o Kakheti 1-2 Sioni de 2005/06 (a tabela ru fecha com ele) e o grupo do título de 2011/12 (ru: Kolkheti
  32 pts) estão certos; as matrizes de 1990 e 1992/93: a ru fecha com os jogos no Iveria (1990) e no Guria e Iveria (1992/93), e com as
  tabelas en/RSSSF nos outros (empate de 2 contra 2: fica como está).

## C. Jogos e datas
- Transfermarkt (fonte nova; só tem a liga desde 2017): 1.710 de 1.710 jogos casados, 0 placar e 0 mando diferentes (**GEO1-010**,
  `nao-e-erro`). **GEO1-001** (media): 10 datas do ogol (2018, 2019, 2025) que a RSSSF e o TM dão diferentes, quase todas de jogos de
  sexta-feira com a data do domingo da rodada.
- **GEO1-003** (media) mando de 1990 a 1993/94: a matriz da Wikipédia ru (linha = mandante, convenção que bate 100% em 1994/95 e
  1995/96) põe no campo do outro clube 70 jogos em 1990, 85 em 1991, 180 em 1991/92, 76 em 1992/93 e 46 em 1993/94, muitas vezes o
  mesmo número da RSSSF (`ruwiki_matriz.txt`): é a 3ª fonte que a ficha diz não existir.
- Sem fonte nova para as datas de 1990 a 1994/95 (o TM não tem a Umaglesi Liga; a ru não tem datas nas matrizes).

## D. Artilheiros
- O pacote não tem artilheiros (a RSSSF não tem a lista). A Wikipédia ru tem a página "Лучшие бомбардиры чемпионата Грузии по футболу"
  e o artilheiro em cada página de temporada (ex. 1992/93: Merab Megreladze, 41): fonte possível, com a en, para a D-75 (não conferida
  a fundo).

## E. Clubes
- Linhagens conferidas pelos nomes de cada fonte e pelos links da ru: Dinamo Tbilisi (Iberia 1990-1991), Metalurgi Rustavi (Gorda,
  Olimpi; o FC Rustavi de 2018 à parte, que a ru também separa: "Рустави (футбольный клуб, 2015)"), Dinamo Zugdidi (Odishi, Mglebi,
  Baia), Samtredia (Sanavardo, Lokomotivi, Iberia), Iberia 1999 (Saburtalo), Zestaponi (clube novo de 2004, como diz a ru), Spartaki
  Tbilisi com o Spartaki-Lazika de 2003/04 (a ru liga os dois ao mesmo artigo): certos.
- **GEO1-004** (baixa) nomes de época perdidos (Batumi/FC Batumi 1990-1992/93, FC Kutaisi, Iberia-Dinamo, Sanavardo, Lokomotivi e Iberia
  Samtredia, Liakhvi e Spartaki Tskhinvali, Magharoeli Chiatura, Mtskheta-Urioni): o mesmo defeito do KAZ1-019 (epocas()).
- **GEO1-006** (media) / GEO1-D1: Shevardeni-1906 e TSU Tbilisi (renomeação para a RSSSF, fusão para a en). **GEO1-007** (media) /
  GEO1-D2: o Merani-Olimpi virou o FC Tbilisi (RSSSF e ru), e o Merani de 2006/07 é outro.
- Escudos: não conferidos (o pacote não tem; virão do ogol, desde 2005/06).

## F. Painel
- Não se aplica (a geo-1 não está no banco nem no site).

## Perguntas ao Guilherme
1. **GEO1-D1** TSU Tbilisi e Shevardeni-1906 Tbilisi: separados, como hoje (rec.), ou um clube só (troca de nome)?
2. **GEO1-D2** Merani-91/Merani-Olimpi (1996/97-2002/03) junto com o FC Tbilisi (2003/04-2005/06) e o Merani de 2006/07-2007/08 à parte
   (rec.), ou como está?

Detalhes, opções e provas: `decisoes_GEO1.md` e `achados_GEO1.csv` da rodada (scratchpad RC6), scripts em `revisao/GEO1/`.

## Fontes
- Wikipédia ru: https://ru.wikipedia.org/wiki/Чемпионат_Грузии_по_футболу ("Все призёры") e
  https://ru.wikipedia.org/wiki/Чемпионат_Грузии_по_футболу_<temporada> (tabela, matriz, "Изменения")
- transfermarkt: https://www.transfermarkt.com/erovnuli-liga/gesamtspielplan/wettbewerb/GE1N/saison_id/<ano-1> (2017-2026)
- RSSSF (páginas da coleta, baixadas): https://www.rsssf.org/tablesg/geor90.html a geor2026.html
- Cache: `data/cache/revisao/GEO1/`
