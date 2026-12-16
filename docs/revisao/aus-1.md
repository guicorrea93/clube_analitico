# Revisão: Campeonato Australiano (`aus-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo AUS1. Achados com prefixo `AUS1` (32: 2 altos, 11 médios, 16 baixos,
3 `nao-e-erro`). Coleta Ásia, commit 480d940d (16/12). O pacote revisado é o desse commit, sem mudança depois.

**Resumo.**
- **Títulos e jogos:** os 49 campeões e os 49 vices batem com a Wikipédia alemã (47) e a italiana (2024/25 e 2025/26), e
  os 28 campeões da NSL com o ozfootball. Os placares batem com duas fontes novas: o transfermarkt (A-League, 2.742 jogos,
  nenhum placar diferente de verdade) e o ozfootball (NSL, 2.227 jogos de 1977 a 1983 e de 1996/97 a 2000/01).
- **Erros sérios:** a classificação não segue a D-02 (campeão e vice em cima e o resto pela fase regular; 62 posições em 26
  temporadas, AUS1-001) e 1994/95 tem os jogos e os pontos errados nos 13 clubes (a tabela da Wikipédia foi lida sem as
  vitórias e derrotas nos pênaltis, AUS1-002). Depois vêm a fase final que falta em 1997/98, 1998/99 e 2000/01 (AUS1-003),
  436 jogos sem data (AUS1-004), os artilheiros que são só da fase final (AUS1-005), 12 rebaixados sem marca (AUS1-007) e
  os defeitos herdados da tha-1 e da mas-1 (mando e datas da RSSSF, datas trocadas, hora de Brasília).
- **No ar:** nada. A `aus-1` não está no banco local nem em `painel/dados/`, e não está no site
  (`https://clubeanalitico.pages.dev/dados/aus-1.js` devolve a página inicial).

## Pacote (números da ficha)
- **Números:** 49 edições, 6.121 jogos, 17.644 gols (280 com autor), 55 clubes, 642 linhas de classificação e de tabelas
  publicadas, 6 linhas de artilheiros. Conferem com os CSVs.
- **Varredura de tela** adaptada ao pacote (`revisao/AUS1/varredura_pacote.py`, cópia da THA1; saída `varredura.txt`). Nenhum
  clube contra ele mesmo, jogo repetido ou posição repetida. Avisos:
  - "mesmo mando repetido": esperado na A-League (3 turnos até 2008/09; 27 rodadas depois) e em 1999/00 (34 rodadas); em
    1998/99 (3 pares), 2000/01 (7) e 2001/02 (1) são mandos invertidos da RSSSF (AUS1-031);
  - "pontos fora de ordem": o campeão e o vice puxados para cima (AUS1-001);
  - "pontos ≠ conta" em 1979: o bônus por vitória de 4 gols (AUS1-014);
  - "data fora dos anos": 1983 com "0000-00-00" (AUS1-004);
  - "jogou e não está na classificação": o Carlton de 2000/01 (AUS1-009);
  - "na classificação sem jogar": as 12 edições sem a fase regular (esperado).
- **Nomes:** nenhum dos 55 colide com o banco nem com outro pacote (o Wellington Phoenix e o Auckland FC da nzl-1 são os
  "Reserves"; Western United e Central Coast levam a cidade por causa das Ilhas Salomão). País novo AUS; falta a bandeira
  (AUS1-030).
- A ficha (gerada) chama de "menos jogos que o esperado" as edições que têm a fase final a mais (1996/97, 191 de 182 etc.):
  é o texto do `documentar.py` comum.

## A. Edições e títulos
- **Campeões e vices, 49/49:** Wikipédia de ("Liste der Meister der National Soccer League", 1977 a 2003/04; "A-League Men",
  Titelträger, 2005/06 a 2023/24) e it ("A-League Men", Albo d'oro, 2024/25 Melbourne City / Victory e 2025/26 Auckland FC 1-0
  Sydney FC); ozfootball (NSLchamps) 28/28 (AUS1-027, `revisao/AUS1/campeoes.txt`).
- **Campeão = vencedor da Grand Final desde 1984; até 1983 o 1º da tabela:** certo. De 1978 a 1982 houve uma "Top 4 Finals
  Series" que não valia título, e em 1987 uma fase pós-temporada (St George 4-0 APIA na final) que também não valia; o pacote
  não tem esses jogos (certo), mas não diz nada, e o formato de 1987 fala em "fase final (Grand Final)" (AUS1-016).
- **Premier (nota):** os 21 da A-League batem com a de e a it. Na NSL a nota só sai quando o pacote tem a "Final": faltam
  1986, 1989/90 (Marconi), 1990/91 (Melbourne Knights), 1998/99 (Sydney United) e 2000/01 (South Melbourne); em 1984 e 1985
  só cita o Premier do norte (AUS1-015).
- **Pontos por vitória:** 2 de 1977 a 1982 e de 1984 a 1991/92, 3 em 1983 e de 1992/93 em diante: certo, menos 1979 (vazio,
  com o bônus sem explicação, AUS1-014) e 1994/95 (4-2-1-0, AUS1-002).

## B. Classificação
- **Amostra:** as tabelas do ozfootball (fonte nova) de 1977 a 1993/94, 287 linhas (`revisao/AUS1/oz_tabelas.py`, saída
  `oz_tabelas.txt`): 279 iguais à tabela do pacote. Das 8 diferentes, 5 são erros do ozfootball (1983 Brisbane Lions, 1985
  St George, 1986 South Melbourne, 1993/94 Breakers e Heidelberg, que a RSSSF e a Wikipédia en confirmam) e 3 do pacote:
  1990/91 Wollongong United (AUS1-006) e 1983 APIA e West Adelaide (AUS1-017). A A-League foi conferida pelos jogos (C).
- **AUS1-001 (alta) D-02 não aplicada:** a classificação é o campeão e o vice em cima e o resto pela fase regular, com os
  números só da fase regular. Pela D-02 A, depois do vice vêm os eliminados por fase alcançada (cada grupo pelos pontos da
  campanha toda) e os números somam a fase final, como a usa-1 (MLS) já faz. São 62 posições em 26 temporadas
  (`revisao/AUS1/d02.txt`), por exemplo:
  - 2009/10: Wellington, que chegou à Preliminar, em 4º, e Gold Coast, eliminado antes, em 3º;
  - 2019/20 e 2020/21: os perdedores das semifinais em 5º e 6º;
  - 1994/95 e 1995/96: South Melbourne e Adelaide City em 6º e 5º, e são os 3º.
  - Em 2002/03 o "Grupo do título" (6 clubes) foi jogado e está nos jogos, mas a tabela publicada dele (Adelaide City 3º,
    Parramatta 4º, Northern Spirit 5º, Newcastle 6º, com o bônus) não foi usada (D-74).
- **AUS1-002 (alta) 1994/95:** a tabela veio da Wikipédia sem as colunas de vitória e derrota nos pênaltis: Melbourne Knights
  com 20 jogos, 16-0-4 e 48 pontos, em vez de 24 jogos e 70 pontos (vitória 4, vitória nos pênaltis 2, derrota nos pênaltis
  1). A RSSSF (aushist) tem a tabela inteira com a regra. A ordem está certa; os números dos 13 clubes, não.
- **AUS1-006 (média) 1990/91:** o Wollongong United com 3 jogos e 9 pontos (é 26 jogos, 3-9-14, 23-53, 15 pontos; a RSSSF
  escreve "Wollongong Makedonia26").
- **AUS1-007 (média, herdado de THA1-015 / MAS1-003): 12 rebaixados sem marca:**
  - 1979 Sydney Olympic; 1981 Blacktown City; 1984 Parramatta FC; 1985 Penrith City;
  - 1989/90 West Adelaide e Blacktown City;
  - 1990/91 Sunshine George Cross, Wollongong United e St George;
  - 1991/92 APIA Leichhardt; 1992/93 Preston Lions; 1993/94 Newcastle Breakers.
  - A prova está nas linhas "Relegated:" da aushist e nas notas das tabelas do ozfootball. Em 1988 a aushist também põe o
    Footscray, que jogou a 1989: o pacote está certo em não marcar.
- **AUS1-008 (baixa, herdado de THA1-016 / MAS1-013): saídas sem nota:**
  - 1978 Western Suburbs (fusão com o APIA) e 1986 os 11 clubes cortados;
  - 1998/99 West Adelaide (desistiu) e 1999/00 Newcastle Breakers (licença cassada);
  - 2000/01 Canberra Cosmos e Eastern Pride; 2002/03 Adelaide City;
  - na A-League: New Zealand Knights, North Queensland Fury, Gold Coast United e o Western United, que não jogou a 2025/26.
- **AUS1-009 (baixa) 2000/01 Carlton:** está fora da classificação; pela regra comum do RSA1-006 entra no fim, com a
  observação.
- **AUS1-010 (baixa) punições sem motivo:** Preston -4 (1992/93, torcida), Eastern Pride -20 (2000/01, "stripped of all their
  points") e Sydney FC -3 (2006/07, teto salarial). O texto de 2000/01 diz que o Eastern Pride "também saiu no meio da
  temporada", mas ele jogou as 30 rodadas.
- **Temporadas com fases (D-02, D-74):** todas as de 1984 em diante (fase final) e 2002/03 (grupo do título): AUS1-001.
  1984-1986 com as duas conferências: as tabelas das conferências estão certas (iguais ao ozfootball); a ordem entre elas
  entra na D-02.

## C. Jogos
- **transfermarkt** (fonte nova, fase regular da A-League; `revisao/AUS1/comparar_tm.txt`):
  - 2.742 jogos casados, 2.718 iguais em placar, mando e data (2007/08: o transfermarkt só tem 12 jogos);
  - placar diferente só em 3: os 2 W.O. de 2021/22 que só a RSSSF tem (AUS1-029) e 2008/09 Central Coast 3-0 Adelaide (o
    transfermarkt dá 2-0; ogol e RSSSF 3-0);
  - 1 mando (2011/12 Gold Coast 1-2 Adelaide: a Wikipédia en e o ogol dão o do pacote) e 20 datas.
- **Fase final da A-League** (RSSSF) x ogol: 122 de 125 iguais (`finais_ogol.txt`). O 1-1 de 2006/07 e o Wellington em casa
  em 2009/10 estão certos (Wikipédia en). A data de 2018/19 está no AUS1-011.
- **ozfootball** (fonte nova, NSL; `comparar_oz.txt` e `comparar_oz_rodadas.txt`):
  - 1977 a 1983: 1.446 jogos casados com os do ogol. Há 5 placares diferentes, mas nesses as tabelas da RSSSF e do próprio
    ozfootball fecham com o ogol: não mudar.
  - 1996/97 a 2000/01: 781 jogos casados, nenhum placar diferente da RSSSF.
  - 1984 a 1993/94: as fases finais do pacote batem; ele tem os 2.259 jogos da fase regular que faltam (AUS1-018).
- **Amostra por década** (jogos do pacote conferidos com fonte que a coleta não usou):
  - 1970s: 545 de 546;
  - 1980s: cerca de 960 de 972;
  - 1990s: cerca de 590 de 904 (1999/00 não conferida);
  - 2000s: cerca de 640 de 1.262 (2001/02 a 2003/04 não conferidas);
  - 2010s: cerca de 1.440 de 1.442;
  - 2020s: cerca de 990 de 995.
  - Ao todo, cerca de 5.170 dos 6.121 jogos.
- **AUS1-003 (média) fase final que falta:** 1997/98 e 1998/99 inteiras (9 jogos cada) e 5 dos 9 de 2000/01, entre eles as
  Grand Finals. A RSSSF tem; o leitor põe tudo o que vem depois de "Topscorers Regular Season" como "fora da liga".
- **AUS1-004 (média) datas:** 436 jogos sem data:
  - 1996/97 e 1997/98 inteiras: a RSSSF escreve "[11 Oct 96]";
  - 1987; as fases finais de 1984, 1985 e 1992/93; 9 de 1999/00;
  - 1983 St George x APIA com "0000-00-00" (é 30/09/1983, ozfootball);
  - e 78 jogos com a data do grupo seguinte gravada em `gols_texto`.
- **AUS1-032 (média, herdado de RC5-129) cabeçalho de vários dias:** em 2000/01 as 31 rodadas da RSSSF vêm como
  "[Oct 14,15]" e todos os jogos ficam no 1º dia (133 de 214 datas diferem do ozfootball). 1998/99 tem a rodada 12 inteira
  em 25/12/1998.
- **AUS1-011 (média, herdado de THA1-009 / MAS1-007): 9 datas erradas:**
  - 7 em que a coleta trocou a data do ogol pela da RSSSF, mas o ogol e o transfermarkt concordam (2010/11, 2013/14,
    2021/22 2, 2023/24 3). A regra do "dia seguinte" foi aplicada também quando a RSSSF é que está um dia depois.
  - 1 do ogol contra a RSSSF e o transfermarkt: 2021/22 Melbourne City 3-3 Western Sydney.
  - 1 da RSSSF na fase final: 2018/19 Adelaide 1-0 Melbourne City.
- **AUS1-031 (média, herdado de THA1-006) mando da RSSSF:** 10 jogos com o mando invertido (3 de 1998/99 e 7 de 2000/01).
  O par fica com o mesmo mandante nos dois turnos, e o ozfootball dá o outro mando com o mesmo placar. Há mais 1 de 2001/02,
  sem segunda fonte.
- **AUS1-012 (média) jogos dados:**
  - 1987 Heidelberg x Footscray está com o placar de campo 3-0; foi dado 0-3 (ozfootball e Wikipédia);
  - os 3 jogos dados contra o South Melbourne em 1979 estão sem "awd" e sem o placar de campo.
  - O W.O. de 2002/03 (Parramatta 3-0 Perth) e os 30 do Carlton em 2000/01 estão certos.
- **AUS1-013 (baixa, herdado de THA1-012 / MAS1-016):** a hora do ogol está no horário de Brasília (2.795 jogos).
- **Sem 3ª fonte (baixa):**
  - AUS1-019: datas de 1977 e 1979 um dia depois das do ozfootball (o infobox da Wikipédia fica 2 a 2);
  - AUS1-020: mando de 5 jogos de mata-mata, RSSSF x ozfootball;
  - AUS1-029: os 2 W.O. de 2021/22, que só a RSSSF tem (o ozfootball e o transfermarkt dão o placar de campo, sem nota).
- **Os pontos que a coleta pediu:**
  - a ordem das fases da fase final: certa pela data; o problema é a classificação (AUS1-001);
  - as conferências de 1984 a 1986: certas;
  - o Carlton de 2000/01: os jogos certos, a classificação não (AUS1-009);
  - os nomes trocados do ogol (Brisbane Roar na NSL, North Queensland Thunder, Sydney FC em 1983): certos, mas ver AUS1-021.

## D. Gols e artilheiros
- **AUS1-005 (média):** as 6 linhas de artilheiros são a soma dos gols com autor só da fase final (ex.: 1988 "Nastevski 3"; o
  artilheiro foi Frank Farina, 17). Pela D-75 dá para pôr o artilheiro em 20 temporadas da NSL, onde o ozfootball e a
  Wikipédia en (e a RSSSF em 1997/98 e 1998/99) conferem (`revisao/AUS1/artilheiros.txt`). 1985, 1986, 1987, 1989, 1993/94
  e 2000/01 divergem. Na A-League, o transfermarkt tem a lista de cada temporada (não conferida aqui).
- **Gols com autor nunca acima do placar:** a varredura não acusou nada.

## E. Clubes
- **Conferidos:** os 55 cadastros, pelos `nomes_fonte`, pelos artigos que a coleta baixou e pelo ozfootball.
- **Certos (AUS1-026, `nao-e-erro`):**
  - Hakoah = Sydney City; Melbourne City = Melbourne Heart (comprado e renomeado, D-29 a 3);
  - Brisbane Strikers = Brisbane United; Sydney United = Sydney Croatia; Melbourne Knights = Melbourne Croatia;
  - separados: Collingwood Warriors do Heidelberg (joint-venture desfeita em 1997), Newcastle KB do Rosebud, Parramatta FC
    do Parramatta Power, Canberra City do Canberra Cosmos.
- **AUS1-021 (média, decisão AUS1-D2) Brisbane Lions x Brisbane Roar:** o Lions FC de 1957 entrou na A-League como
  Queensland Roar, largou a franquia depois de três anos e remontou o seu time. A coleta marcou o caso "a confirmar".
- **AUS1-022 e AUS1-023 (baixa, decisão AUS1-D3 a e b):** Breakers x Newcastle United (a RSSSF diz "renamed"; a Wikipédia
  diz licença cassada e clube novo) e Kingz x New Zealand Knights. A recomendação é deixar como está.
- **AUS1-024 (baixa, decisão AUS1-D3 c):** o clube de Morwell da NSL aparece como "Falcons 2000", nome do clube refundado em
  2001. Pela regra da própria coleta, o nome seria "Eastern Pride".
- **AUS1-025 (baixa):** 1984: o Newcastle KB United jogou as 7 primeiras rodadas, e o Rosebud assumiu depois; falta a nota.
- **Escudos:** o pacote não tem (agente 1, na carga). Bandeira: AUS1-030.

## F. Painel
- Não há telas: a `aus-1` não está no site nem em `painel/dados/`. Quando entrar, conferir:
  - a classificação depois do AUS1-001 e do AUS1-002;
  - o Pódio por clube depois das decisões AUS1-D2 e D3.

## Perguntas ao Guilherme
1. **AUS1-D1** Aceitar o ozfootball.net para os 2.259 jogos de 1984 a 1993/94, as fases finais de 1986, 1989/90 e 1990/91,
   as datas que faltam e os artilheiros (D-75)? Recomendação: A, só onde fecha com a tabela da RSSSF, com a fonte e um
   aviso (como a D-98).
2. **AUS1-D2** O Brisbane Lions da NSL é o Brisbane Roar? Recomendação: B, separados (o Lions FC segue existindo com a
   história da NSL; o Roar foi uma franquia nova, D-29 a 2).
3. **AUS1-D3** a) Breakers x Newcastle Jets: separados (A, como está); b) Football Kingz x New Zealand Knights: separados (A,
   como está); c) o clube de Morwell da NSL com o nome "Eastern Pride" em vez de "Falcons 2000" (A).

Detalhes, opções e provas estão nas entregas do grupo AUS1 no scratchpad da sessão (`RC6/achados_AUS1.csv`,
`RC6/decisoes_AUS1.md`, `RC6/fontes_AUS1.md`, `RC6/plano_AUS1.md`) e em `revisao/AUS1/`.

## Fontes
- **ozfootball.net:** https://www.ozfootball.net/ark/NSL/NSL.shtml (índice); por temporada
  https://www.ozfootball.net/ark/NSL/1984/1984NSLResults.html , .../1984NSLTable.html , .../1984NSLGoalscorers.html ; de
  1994/95 a 2003/04 por rodada (https://www.ozfootball.net/ark/NSL/20002001/Round14.html , .../Playoff.html ,
  .../TopScore.html); https://www.ozfootball.net/ark/NSL/NSLchamps.shtml .
- **transfermarkt:** https://www.transfermarkt.com/a-league-men/gesamtspielplan/wettbewerb/AUS1/saison_id/2023 (saison_id N =
  N/N+1).
- **Wikipédia de / it:** https://de.wikipedia.org/wiki/Liste_der_Meister_der_National_Soccer_League ,
  https://de.wikipedia.org/wiki/A-League_Men , https://it.wikipedia.org/wiki/A-League_Men .
- **RSSSF** (páginas da coleta, para ler as notas): https://www.rsssf.org/tablesa/aushist.html , https://www.rsssf.org/tablesa/aus98.html ,
  https://www.rsssf.org/tablesa/aus99.html , https://www.rsssf.org/tablesa/aus01.html , https://www.rsssf.org/tablesa/aus03.html .
- **Wikipédia en** (artigos que a coleta baixou, lidos para o que ela não usou: regras, punições, artilheiros, clubes):
  https://en.wikipedia.org/wiki/National_Soccer_League_(Australia) , https://en.wikipedia.org/wiki/Brisbane_Roar_FC ,
  https://en.wikipedia.org/wiki/Falcons_2000_SC , https://en.wikipedia.org/wiki/Newcastle_Jets_FC .
