# Revisão: Campeonato Guianense (`guy-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo GUY1. Achados com prefixo `GUY1`: 21 no total, sendo 0 altos, 7 médios, 8 baixos abertos
e 6 `nao-e-erro`. Pacote do commit e3514d61 (16/12, "grupo falso 'Final Table'"; o anterior é o 055f5f73). O banco local é igual ao
pacote: 22 edições, 1.036 jogos, 163 linhas de classificação e 469 gols com autor. **A guy-1 já está no site** desde 16/12 (da747571),
antes da revisão, e o site ainda mostra o grupo falso.

**Resumo.** Os títulos estão certos: os 22 campeões e os 15 vices batem com a Wikipédia en, e a final de 2009 bate com o Stabroek
News. Os placares também: 364 de 366 iguais ao ogol, que a coleta baixou e não usou. As 7 tabelas que a Wikipédia en publica são
iguais ao pacote. Os problemas estão em quatro pontos:
- identidade de clubes: o Seawall United é o antigo Pouderoyen, e "YSM Beacons" é o nome antigo do clube de Georgetown, não do de Bartica;
- jogos decididos fora de campo: a decisão está na 2ª linha da nota da RSSSF, e o leitor comum não lê essa linha;
- tipo de fase: o "Finale" de 2015/16 virou mata-mata;
- artilheiros: 2 temporadas têm duas fontes e o pacote não tem nenhuma.

## Pacote (números da ficha)
- 22 edições, 1.036 jogos (1.014 com placar), 3.548 gols, 469 com autor, 45 clubes, 15 rebaixados, 0 artilheiros: os números
  conferem com os CSVs. Em nenhum jogo os autores somam mais que o placar (`revisao/GUY1/clubes_e_gols.py`).
- Pacote x banco x site (`revisao/GUY1/pacote_banco_site.py`, saída `.txt`): o banco é igual ao pacote, contando grupo, fase,
  placar e classificação. O painel/dados/guy-1.js local foi regerado e não tem commit. O site ainda é o de da747571: tem 390 jogos
  com o grupo "Final Table" (2012/13, 2016/17, 2017/18, 2024 e 2025) e mostra "GRUPO FINAL TABLE" na aba Jogos (**GUY1-014**).
- Efeito do e3514d61 (**GUY1-016**, `nao-e-erro`): o commit mudou só a coluna `grupo` de 390 jogos e de 140 linhas de
  tabelas_publicadas. Não perdeu nenhum grupo de verdade.
- Varredura de tela adaptada ao pacote (`revisao/GUY1/varredura_pacote.py`, cópia da do DOM1; saída `revisao/GUY1/varredura.txt`).
  Não achou clube contra ele mesmo, jogo repetido na mesma data, clube com 2 jogos no dia, campeão fora do 1º lugar nem posição
  repetida. Os avisos que deu:
  - 4 edições só com o campeão, esperado;
  - clubes com jogos fora da tabela em 1991/92, 1994/95 e 1995/96: são tabelas parciais (D-37), mas o recado da coleta diz "0 fora"
    (**GUY1-010**);
  - "mesmo mando duas vezes" em 2000/01, 2012/13, 2016/17 e 2015/16: em 2000/01, 2012/13 e 2016/17 é a ordem da própria página,
    sem 2ª fonte para resolver. Em 2016/17 o ogol concorda com a RSSSF. Em 2015/16 o aviso aparece porque o Finale foi lido como
    mata-mata de ida e volta (**GUY1-005**);
  - 1998 com "pontos fora de ordem": é a fase alcançada (D-02), está certo.
- A ficha diz "menos jogos que o esperado" em 2012/13 e 2013/14, mas são jogos a mais. É o mesmo defeito do DOM1-015 (**GUY1-013**).

## A. Edições e títulos
- As 22 edições são os 22 títulos da lista da RSSSF (`guyanachamp.html`), escopo A aprovado em 16/12. A 2ª fonte é a Wikipédia en
  (GFF National Super League e GFF Elite League): 21 de 21 campeões e 15 de 15 vices iguais. 1977/78 (Pele FC) só a RSSSF tem. A
  Wikipédia copia a lista da RSSSF até 2014. Por isso conferi a final de 2009/10 no Stabroek News (01/12/2009): Alpha United 2-1 GDF
  em 29/11/2009, gol de Dwight Peters aos 91 minutos, igual ao pacote. O 36-0 do GDF sobre o Mainstay em 22/09/2025 também bate com
  a Wikipédia.
- Pontos que a coleta pediu para olhar (**GUY1-021**, `nao-e-erro`):
  - 1996 e 1997 só com o campeão está certo: as páginas guyana97 e guyana98 são da Carib Brewery League "contested by the regional
    associations";
  - 1998 = NBIC 1998/99 está certo: final Conquerors 0-0 Santos (2-4 nos pênaltis) em 24/01/1999, igual à lista e à Wikipédia.
  - Nota: a RSSSF tem também um "National Club Knock-out Tournament 1996/97 (aka Champions of Champions)", vencido pelo Milerock.
    A lista não o conta (escopo aprovado; não reabro).
- **GUY1-011** (baixa): o torneio da edição 2009/10 é a "GFF Super League 2009", jogada de agosto a novembro de 2009. O rótulo
  2009/10 da lista pode ficar.

## B. Classificação
- Tabelas da Wikipédia en contra o pacote: 2010, 2012/13, Genesis e Finale de 2015/16, 2016/17, 2017/18 e 2019. São 7 tabelas e 62
  linhas, todas iguais (no Finale a Wikipédia dá 42 gols ao Slingerz e a RSSSF 43). As outras 6 edições com tabela só têm a da
  RSSSF, que a coleta já conferiu.
- D-02 conferida em 1992, 1998, 2009/10 e 2015/16. A ordem de 2015/16 é a da tabela acumulada da RSSSF.
- Ajustes de pontos:
  - 2013/14, pênaltis (**GUY1-018**, `nao-e-erro`): o ajuste é o número de empates ganhos nos pênaltis. Conferi o Rosignol (+4) e o
    Santos (+3);
  - as punições de 2015/16, 2019 e 2023 batem com a página;
  - **GUY1-009** (baixa): o -1 do Paradise em 2000/01 é o "22 (?)" da RSSSF. A página põe dúvida no número, não fala de punição.
- **GUY1-005** (media): o "Finale" de 2015/16, uma fase de liga de 56 jogos, está como mata_mata/ida_volta, porque `eh_mata()` trata
  "Finale" como "Final".
- **GUY1-006** (media): em 1992 e 1998 o "Round 1" era mata-mata e está como liga de pontos corridos. Em 1994/95 e 1995/96 faltam os
  grupos A e B.
- Rebaixados: os 15 têm "Relegated" na tabela da página. Nenhum deles joga a edição seguinte, e "both remain at former level" (2024,
  2025) não marcou ninguém.
  - **Código comum (GUY1-017, `nao-e-erro`):** os defeitos abertos de `rebaixados_do_ano()` (RC5-107 a 110, 114) e de `d02()`
    (RC5-111, 113) não aparecem na guy-1, e não há fase "Desempate". As fases do Genesis e do Finale não estão no `NIVEL_FASE`
    (como no DOM1-002), mas a ordem final não muda.
  - **GUY1-008** (baixa): a Wikipédia en dá como rebaixados Topp XX e Liquid Gold em 2010 e Topp XX em 2016/17. A RSSSF não marca, e
    em 2016/17 diz "replaced". A recomendação é deixar sem marca, com uma nota.
  - **GUY1-020** (`nao-e-erro`): em 2019 a Wikipédia dá Victoria Kings e Ann's Grove como rebaixados, mas os dois jogam a edição de
    2023.

## C. Jogos
- Fonte nova: o ogol, que a coleta baixou em `data/cache/ogol-guy-1/` só para os escudos. Comparação em
  `revisao/GUY1/comparar_ogol.py`, saídas `comparar_ogol.txt` e `comparar_ogol_6dias.txt`:
  - 366 jogos casados de 2016/17 a 2025, com 364 placares iguais;
  - o único placar diferente (2024-05-30, Buxton 1-2 Monedderlust; o ogol dá 0-0) fecha com a tabela;
  - os 23 mandos diferentes de 2025 são erro do ogol, que repete o mando em 28 pares;
  - datas: 2017/18 iguais em 90 de 90; de 2023 a 2025 o ogol grava o dia seguinte; em 2019 ele usa a data da rodada (**GUY1-019**,
    `nao-e-erro`).
- Por década:
  - anos 1990 (63 jogos) e 2000 (153 jogos): sem 2ª fonte. Só a RSSSF tem os jogos; o soccerway só aparece pelo web.archive e o
    transfermarkt não tem a liga;
  - anos 2010: 149 jogos conferidos no ogol, mais a final de 2009 no Stabroek;
  - anos 2020: 216 jogos conferidos no ogol.
- **GUY1-003** (media): em 1995/96, Uitvlugt x Pele (21/01/1996) e Cougars x Uitvlugt (19/02/1996) foram dados a um lado ("awarded
  to Pele", "awarded to Uitvlugt"), mas viraram "abandonado, sem valer". A decisão está na 2ª linha da nota, e o leitor comum só
  junta linhas que começam por "[". Além disso, o Uitvlugt 1-3 Pele de 11/02 ganhou a nota "jogo repetido", que a página não diz.
- **GUY1-004** (baixa): notas cortadas pelo mesmo defeito em 2000/01 (Topp XX x Beacon: "on appeal awarded loss to both teams") e em
  2019 (GDF x Victoria Kings). Em 2000/01, o "Milerock n/p Santos [Santos dns]" deveria ser W.O.
- Datas "[Oct ?]" e "[Nov ?]" sem data: certo. Pênaltis de 1998 e 2015/16: iguais à página.

## D. Artilheiros
- **GUY1-007** (media): o pacote não tem artilheiros. Duas temporadas têm duas fontes que se conferem (D-75):
  - 2000/01: Matthew Pollard (Netrockers), 16 gols, na RSSSF e na Wikipédia en;
  - 2019: Delon Lanferman (Den Amstel), 9 gols, nas mesmas duas.
  2016/17, 2017/18, 2023, 2024 e 2025 só têm a Wikipédia en; falta uma 2ª fonte nos jornais. Autores de gols: só onde a RSSSF dá
  (469, nenhum em 2024 e 2025: limite da fonte).

## E. Clubes
- Os 45 nomes só colidem com eles mesmos no banco (a carga é da guy-1). Os homônimos levam o país e estão certos: Arsenal (eng-1),
  Botafogo e Santos (Brasil e outros), Western Tigers (rsa-1). O país novo, GUY (CONCACAF), está no banco.
- Identidades da opção A, julgadas pela D-29 a (**GUY1-021**): Conquerors = Fruta Conquerors, GDF, Police = Guyana Police Force,
  Topp XX = Bakewell Topp XX e Victoria Kings = Real Victoria Kings estão certos. A RSSSF dá o nome completo nas tabelas, e a
  Wikipédia en liga os mesmos artigos.
- **GUY1-001** (media): o Seawall United é o antigo Pouderoyen ("Seawall FC were formerly called Pouderoyen FC", guyana2010) e hoje
  são dois cadastros. Decisão GUY1-D1, recomendação: juntar.
- **GUY1-002** (media): os dois Beacons existem (guyana97 e guyana01 têm os dois no mesmo torneio), mas o nome "YSM Beacons" é do
  clube de Georgetown. O Guyana Chronicle conta que "YSM" saiu do nome em 1992, e a RSSSF tem o "YSM Beacons" na liga de Georgetown
  em 1991 e 1992. O pacote dá esse nome ao clube de Bartica. Decisão GUY1-D2: o nome do clube de Bartica e quem jogou o NBIC de 1998.
- **GUY1-012** (baixa): a cidade do Den Amstel está como "Pouderoyen".
- Escudos: 0 de 45 no banco; **GUY1-015** (baixa, banco-painel), junto com a bandeira.

## F. Painel (site)
- Telas no site, Chrome sem janela, perfil próprio: História; Classificação de 2013/14 (os pontos dos pênaltis aparecem como "(+n)");
  Jogos de 2012/13 ("GRUPO FINAL TABLE", **GUY1-014**); Jogos de 2015/16; Pódio e Resumo de 2025; Classificação de 1994/95. Não vi
  erro de tela.
- **GUY1-014** (media, banco-painel): a guy-1 entrou no site antes da 1ª revisão (regra de 16/12) e com o pacote antigo. Decisão
  GUY1-D3.
- **GUY1-015** (baixa): sem bandeira no seletor e sem escudos.

## Perguntas ao Guilherme
1. **GUY1-D1** Juntar Pouderoyen (1992-1998) e Seawall United (2009-2012) num clube só? (rec.: juntar; GUY1-001)
2. **GUY1-D2** O clube de Bartica passa a se chamar "Beacons (Bartica)" (o "YSM" fica com o Beacon FC de Georgetown), e o
   "YSM Beacons" do NBIC de 1998 fica com o de Bartica, com a dúvida na observação? (rec.: sim; GUY1-002)
3. **GUY1-D3** A guy-1 fica no site? Ela não tem alto; o painel regerado já tira o grupo falso. (rec.: fica, e publicar o arquivo
   regerado; GUY1-014)

Detalhes, opções e provas: entregas do grupo GUY1 (achados, fontes, decisões e plano) e `revisao/GUY1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesg/guyanachamp.html e guyana<ano>.html (páginas da coleta em `data/coleta/guy-1/rsssf/`).
- Wikipédia en: https://en.wikipedia.org/wiki/GFF_Elite_League ; https://en.wikipedia.org/wiki/GFF_National_Super_League ;
  https://en.wikipedia.org/wiki/2010_GFF_National_Super_League ; 2012–13 e 2013–14 GFF National Super League ; 2015–16, 2016–17,
  2017–18 e 2019 GFF Elite League (cache em `data/cache/revisao/GUY1/`).
- ogol (cache da coleta): https://www.ogol.com.br/jogo/<data>-<clubes>/<id>.
- Stabroek News: https://stabroeknews.com/2009/12/01/sports/alpha-united-hammer-gdf-to-take-super-league-title ;
  Guyana Chronicle (Beacon FC): https://guyanachronicle.com/?p=202438 ; Stabroek 2023 (Beacons de Bartica):
  https://stabroeknews.com/2024/01/03/sports/beacons-clinch-the-bartica-yearend-knockout-football-championship
- Sem uso: transfermarkt (não tem a liga), footystats (403), soccerway (só pelo web.archive).
