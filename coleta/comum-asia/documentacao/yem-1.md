# Campeonato Iemenita (`yem-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/yem-1/pacote/`, do código `coleta/yem-1/` e do relatório `docs/coleta/yem-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 26, de 1990/91 a 2023/24; 1 sem jogos.
- **Jogos:** 2526 (2524 com placar); **gols:** 6068; **gols com autor:** 862 (14%); **cartões:** 0.
- **Clubes:** 51; **artilheiros:** 13 edições com artilheiro (13 linhas, com empates).
- **Classificação final:** 26 edições; **tabelas publicadas guardadas para conferência:** 398 linhas.
- **No banco:** sim; **último commit do pacote:** 9dfe64c8.
- **Observação da competição:** liga do Iêmen unificado desde 1990/91 (Yemeni League; Excellent League; Yemen League Division One); sem liga em 1992/93, 1995/96, de 2015 a 2019 (guerra civil), em 2020/21, 2022/23 e 2024/25; 2014/15 abandonada (sem campeão); 2019/20 é o YFA Tournament; 2025/26 suspensa desde 04/10/2026 (fora). Antes da unificação (fora do pacote), pela lista da RSSSF: Iêmen do Norte (1978/79 a 1989/90) — Al-Wahda de Sanaa 1978/79, Al-Zohra 1979/80, Al-Ahli de Sanaa 1980/81, 1982/83, 1983/84 e 1987/88, Al-Sha'ab de Sanaa 1981/82, Al-Ahli de Taiz 1985/86 (a Wikipédia dá o Al-Shorta de Sanaa), Al-Yarmuk Al-Rawda (Al-Yarmouk) 1988/89 e 1989/90; Iêmen do Sul (1970/71 a 1989/90) — Al-Tilal 1970/71, 1976/77, 1979/80, 1981/82, 1982/83 e 1986/87, Shabab Al-Jeel 1974/75, Al-Wahda de Áden 1975/76, 1987/88 e 1988/89, Shabab Al-Jeel e Al-Ahli de Hodeida divididos em 1978/79, Al-Shorta de Áden 1983/84, Al-Shula 1989/90 (a RSSSF põe os clubes de Hodeida, do Norte, na coluna do Sul em 1974/75 e 1978/79; a Wikipédia deixa em branco)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 26. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga do Iêmen unificado, de 1990/91 a 2023/24, as 26 edições da lista de campeões da RSSSF, `yemenchamp.html`, "Number of Wins (25; since 1990)": os 25 campeões e **2014/15 sem campeão**, abandonada pela guerra civil, com a tabela do abandono). Não houve liga em 1992/93, 1995/96, de 2015 a 2019, em 2020/21, 2022/23 e 2024/25. Campeão: a lista da RSSSF (a Wikipédia bate nos 25). Vice e 3º: a tabela final ou o mata-mata, conferidos com a lista de campeões da Wikipédia. Títulos: Al-Ahli de Sanaa 7, Al-Wahda de Sanaa 4, Al-Sha'ab de Ibb 3, Al-Saqr 3, Al-Tilal 2, Al-Hilal de Hodeida 2, Al-Urooba de Zabid 1, Al-Yarmuk Al-Rawda 1, Al-Sha'ab Hadramaut 1, Fahman 1.

**Fontes:** RSSSF (`data/coleta/yem-1/rsssf/`, pasta `tablesy/`: a lista de campeões e as 26 páginas de temporada, de `yemen91.html` a `yemen2024.html`; a `yemen2022.html` é a liga de 2021); ogol (competição "campeonato-do-iemen", id 3339: jogos só na final de 1999/2000, na final de 2019/20, em 2021, rótulo "2020/21", e em 2023/24; as outras edições vêm vazias; em `data/coleta/yem-1/ogol/` e `data/cache/ogol-yem-1/`); Wikipédia em inglês (o artigo da liga, com os campeões, vices, 3º e artilheiros; os artigos das temporadas, com a tabela, parcial em 1998-99, 2000-01 e 2002; os artigos dos clubes, em `data/coleta/yem-1/wikipedia/clubes/`).

**Clubes:** 51, todos do Iêmen. Nome da RSSSF, com hífen no "Al-"; com a cidade em português quando o nome se repete no país ou já existe em outro país (Al-Ahli de Sanaa, de Taiz, de Hodeida e de Ghayl Ba Wazir; Al-Wahda de Sanaa e de Áden; Al-Sha'ab de Ibb e de Sanaa; Al-Hilal de Hodeida; Al-Ittihad de Ibb; Al-Taliya de Taiz e de Lahij; Al-Shorta, Al-Minaa de Áden...); os clubes da fase regional de 2019/20 com a cidade que o YemSport (a fonte da RSSSF) põe no nome (Al-Ain de Abyan, Al-Intilaq de Lahij, Al-Fath de Dhamar, Al-Tadamun de Al-Qaida; decisão do Guilherme de 24/12/2026). Identidade pela regra D-29 a (motivos no `coleta/yem-1/clubes_yem.py`): Al-Yarmuk Al-Rawda = Al-Yarmouk (Sanaa); Al-Shula = Al-Shoala = Shula; 22 May = May 22; Al-Tadamun Hadramaut = Al-Tadamon (Mukalla); Al-Samoon = Al-Samoun (Shihr) (a confirmar); Al-Salam de Al-Garfa = o Al-Salam do grupo de Mukalla de 2019/20 (confirmado pelo YemSport); Al-Nasir de Al-Dhale = o "Al-Nasr (Aden)" da RSSSF no grupo Aden 2 de 2019/20 (o YemSport: "Nasr Al-Dhale"; decisão do Guilherme de 24/12/2026); separados: Al-Ahli de Hodeida ≠ Al-Hilal de Hodeida (a Wikipédia liga o primeiro ao artigo do segundo em quatro temporadas, um erro: os dois estão na tabela de 2000/01), Al-Mukalla ≠ Al-Sha'ab Hadramaut.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados e de clubes excluídos ficam de fora, e o excluído fica no fim da classificação, sem posição e sem números, como rebaixado quando a vaga dele foi para a 2ª divisão (2010/11 e 2023/24; código comum (e), 02/01/2027; os de Áden de 2021, que saíram para a liga de Áden, não). Jogos: a RSSSF; o ogol só confere. O mando é o da lista da RSSSF; quando ela põe o mesmo clube em casa nos dois jogos do par, fica a lista, com a nota (não há matriz de resultados). Correções com prova em `coleta/yem-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a final, o 3º lugar, os semifinalistas e depois cada fase (os números somam as tabelas das fases de grupos). Pontos por vitória tirados da tabela (2 até 1993/94, 3 depois). Rebaixado: o marcado na tabela, os que perderam a repescagem (1999/2000, 2005, 2007 e 2021) e, em 1990/91, os 4 últimos de cada grupo, que jogaram a 2ª divisão de 1991/92 ("bottom-4 of each group played 2nd level 1991/92", como a D-113). Artilheiro (D-75, duas fontes que se conferem): o da lista de campeões da Wikipédia conferido com a lista de artilheiros da RSSSF (yementops, 1991/92 a 2002/03), com a página da temporada (2003/04) ou com o national-football-teams.com (2005 e 2006; D-324); 1990/91 e 2007 a 2011/12 sem artilheiro (só a Wikipédia, ou as fontes não se conferem).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 13.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2002/03.
- **Edições sem tabela para conferir** (12): 1990/91, 1991/92, 1993/94, 1994/95, 1996/97, 1997/98, 1998/99, 2000/01, 2002, 2010/11, 2011/12, 2019/20.
- **Edições com menos jogos que o esperado:** 1991/92 (1 de 240), 1993/94 (1 de 182), 1994/95 (2 de 132), 1996/97 (2 de 132), 1997/98 (9 de 132), 1998/99 (139 de 182), 2000/01 (119 de 240), 2002 (167 de 182), 2007/08 (183 de 182).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 8 | 282 | 11% | 0% | 92% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1643 | 85% | 0% | 100% | 0% | 0% | 0% | 22% | 0.0 |
| 2010s | 6 | 481 | 99% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 2 | 120 | 100% | 0% | 92% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1990/91: 32 clubes
- 1991/92: 16 clubes
- 1993/94: 14 clubes
- 1994/95 a 1997/98: 12 clubes
- 1998/99: 14 clubes
- 1999/00 a 2000/01: 16 clubes
- 2002: 14 clubes
- 2002/03 a 2003/04: 12 clubes
- 2005 a 2009/10: 14 clubes
- 2010/11: 11 clubes
- 2011/12 a 2014/15: 14 clubes
- 2019/20: 34 clubes
- 2021: 11 clubes
- 2023/24: 12 clubes

**Pontos por vitória:**

- 1990/91 a 1993/94: 2
- 1994/95 a 2023/24: 3

**Nome oficial:**

- 1990/91 a 2014/15: Yemeni League <ano>
- 2019/20: YFA Tournament <ano>
- 2021 a 2023/24: Yemeni League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1990/91: 4 grupos de 8 em turno e returno (só as tabelas), as semifinais, a disputa do 3º lugar e a final dos campeões dos grupos, em ida e volta
- 1991/92: pontos corridos, 16 clubes (1 dos 240 jogos)
- 1993/94: pontos corridos, 14 clubes (1 dos 182 jogos)
- 1994/95 a 1996/97: pontos corridos, 12 clubes (2 dos 132 jogos)
- 1997/98: pontos corridos, 12 clubes (7 dos 132 jogos)
- 1998/99: pontos corridos, 14 clubes (139 dos 182 jogos)
- 1999/00: dois grupos de 8 em turno e returno e o playoff do título dos 2 primeiros de cada grupo (semifinais, disputa do 3º lugar e final, em ida e volta)
- 2000/01: pontos corridos, 16 clubes (119 dos 240 jogos)
- 2002: pontos corridos, 14 clubes (167 dos 182 jogos)
- 2002/03 a 2003/04: pontos corridos, 12 clubes
- 2005 a 2007: pontos corridos, 14 clubes
- 2007/08: pontos corridos, 14 clubes, com desempate do 2º lugar
- 2008/09 a 2009/10: pontos corridos, 14 clubes
- 2010/11: pontos corridos, 11 clubes (sem jogos: só a tabela final)
- 2011/12: pontos corridos, 14 clubes (sem jogos: só a tabela final), com desempate do título
- 2013 a 2013/14: pontos corridos, 14 clubes
- 2014/15: pontos corridos, 14 clubes (abandonada: a tabela do abandono)
- 2019/20: fase classificatória regional em 8 grupos por cidade (só as tabelas; desempates do 1º lugar em três grupos) e a fase final em Seiyun: dois grupos de 4 (só as tabelas), as semifinais e a final
- 2021: dois grupos (7 clubes em Seiyun, 7 em Ataq; os três de Áden excluídos) em turno e returno, as semifinais, a disputa do 3º lugar e a final, em Seiyun
- 2023/24: dois grupos de 7 (um excluído em cada) em turno e returno e o "Golden Square" dos 2 primeiros de cada grupo: as semifinais em ida e volta, a disputa do 3º lugar e a final

**Fases e grupos de cada edição com mais de uma fase:**

- 1990/91: Primeira fase (grupos, 4 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1999/00: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007/08: Liga (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 2011/12: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 2019/20: Fase classificatória (grupos, 8 grupos); Desempate do 1º lugar do grupo (mata_mata, jogo_unico); Fase final (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023/24: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 26 edições

**Observações das edições:**

- 1990/91: primeira liga do Iêmen unificado: 16 clubes do Norte e 16 do Sul em 4 grupos de 8 (4 de cada lado em cada grupo; jogados de 01/11/1990 a 15/03/1991; a RSSSF só tem as tabelas), os campeões dos grupos nas semifinais, a disputa do 3º lugar e a final em ida e volta; os 4 primeiros de cada grupo formaram a 1ª divisão de 1991/92; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; a yementops começa em 1991/92)
- 1991/92: a RSSSF só tem a tabela final e um resultado solto ("Tilal Aden 9-1 Samoun", a maior goleada); temporada de 14/11/1991 a 25/09/1992; 2 pontos por vitória
- 1993/94: a RSSSF só tem a tabela final e um resultado solto ("Shamsan Aden 7-0 Al-Shaab Sanaa", a maior goleada); temporada de 26/08/1993 a 12/11/1994; 2 pontos por vitória; não houve liga em 1992/93
- 1994/95: a RSSSF só tem a tabela final e dois resultados soltos; primeira temporada com 3 pontos por vitória ("introduction of 3 points/win"); de 13/04/1995 a 30/09/1995
- 1996/97: a RSSSF só tem a tabela final e dois jogos da última rodada ("Final Round"); de 05/09/1996 a 14/03/1997; não houve liga em 1995/96 (só a copa)
- 1997/98: a RSSSF só tem a tabela final e 9 jogos (a abertura, um jogo de fevereiro, os 5 da 18ª rodada e 2 da 19ª); os da 19ª vêm só com o resultado ("bt", "drw"), sem o placar: entram como vitória ou empate sem placar (código comum (a), 02/01/2027); a tabela da Wikipédia difere em 10 das 12 linhas (outra versão da tabela final, que põe o Al-Shula em 3º, como a lista de campeões dela; a RSSSF põe o Al-Sha'ab de Ibb): fica a da RSSSF, a fonte das tabelas de todas as temporadas; a RSSSF não tem os jogos para decidir; a lista de campeões da Wikipédia põe o Al-Shula como 3º; a tabela da RSSSF dá o Al-Sha'ab de Ibb (3º); correção na página da RSSSF: 1ª rodada, Al-Ahli de Sanaa 1-1 Al-Sha'ab de Ibb: a nota da disputa de pênaltis (sem valor na tabela) vem na linha de baixo, entre colchetes, no lugar dos autores; passa para a observação do jogo
- 1998/99: a RSSSF tem todas as rodadas, mas 31 jogos vêm sem o resultado ("-" e "ppd", da 14ª rodada em diante); a maior parte das rodadas só com o intervalo dos dias ("[Dec 4,5]"), sem a data de cada jogo; 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); a tabela da Wikipédia é parcial (138 jogos; a da RSSSF tem 182): não confere
- 1999/00: os 2 últimos de cada grupo jogaram a repescagem ("Relegation Playoffs", 23/04/2000: Hassan Abyan 2-1 Shamsan e Al-Sharara 0-3 Al-Sha'ab de Sanaa), que fica de fora; o Al-Sharara e o Shamsan caíram; a maior parte das rodadas só com o intervalo dos dias, sem a data de cada jogo; 4 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); a Wikipédia chama a temporada de 1999–2000; correção na página da RSSSF: 4ª rodada, grupo 1: "Sha'ab  S" com dois espaços (o Al-Sha'ab de Sanaa, o único Sha'ab do grupo 1)
- 2000/01: a RSSSF tem as rodadas 1 a 15 (com jogos adiados, "ppd") e jogos soltos das rodadas 16 a 18 e 24: 119 dos 240 jogos; o Al-Wahda de Sanaa perdeu 4 pontos ("[-4]" na tabela); a tabela da Wikipédia é parcial (107 jogos; a da RSSSF tem 240): não confere; Al-Wahda de Sanaa: -4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2002: a RSSSF tem todas as rodadas, mas 15 jogos vêm sem o resultado ("-"); 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); a tabela da Wikipédia é parcial (167 jogos; a da RSSSF tem 182): não confere; a Wikipédia chama a temporada de 2001–02; a lista de campeões da Wikipédia põe o Al-Hilal de Hodeida como 3º; a tabela da RSSSF dá o Al-Sha'ab de Ibb (3º)
- 2002/03: a tabela da RSSSF do Al-Ahli de Sanaa (7-8-7, 22-20) e do Al-Ahli de Hodeida (5-9-8, 22-29) fecha com os jogos se o Al-Ahli de Hodeida x Al-Ahli de Sanaa da 15ª rodada for 1-0; a lista da rodada dá 0-1 (o placar invertido) e não há outra fonte com o jogo: fica o placar da lista; 28 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); correção na página da RSSSF: o nome do autor com "_" no lugar do hífen (erro de digitação); 4 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Ahmed al-Zary -> Ahmad al-Zary; Ashraf Muhsim -> Ashraf Muhsin; Khalid bin Braik -> Khalid Bin Brik; Muhsin Abdul Raqeeb -> Muhsim Abdul Raqeeb)
- 2003/04: 3 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); 10 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Ahmad S. Amwas -> Ahmad Amwas; Fikri al-Habish -> Fikri al-Habishi; Ihad al-Nazili -> Ihab al-Nazili; Jamal al-Aulaki -> Jamal al-Awlaki; Jamal al-Ulaki -> Jamal al-Awlaki; Mahda al-Taweel -> Mahdi al-Taweel; Saeed A. al-Hamikani -> Saeed al-Hamikani; Salih bin Rabiya -> Salih Bin Rabia)
- 2005: o 10º e o 11º (Al-Wahda de Sanaa e Al-Yarmuk Al-Rawda) jogaram a repescagem ("Relegation Playoff", 19/08/2005: Al-Yarmuk Al-Rawda 3-1 Al-Wahda de Sanaa), que fica de fora; o Al-Wahda de Sanaa caiu; 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); a Wikipédia chama a temporada de 2004–05; correção na página da RSSSF: 17ª rodada: "Shabab H" é o Al-Sha'ab Hadramaut ("Sha'ab H" nas outras rodadas); com o "Shabab", o Shabab Al-Jeel ficaria com 27 jogos e o Al-Sha'ab Hadramaut com 25, e com o Al-Sha'ab Hadramaut as duas linhas da tabela da RSSSF fecham (26 jogos cada); 18 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Abdul al-Idrisi -> Abdu al-Idrisi; Aziz al-Zuraki -> Aziz al-Zuraiki; Fuwad Ankad -> Fuad Ankad; Haitham al-Asbah -> Haitham al-Asbahi; Himiar al-Masri -> Hamiar al-Masri; Ihad al-Nazili -> Ihab al-Nazili; Jamil al-Surahi -> Jamil al-Suraihi; Mazin Abul Raqib -> Mazin Abdul Raqib; Muhammad Ramada -> Muhammad Ramadan; Nuhanad Rajih -> Muhanad Rajih; Sami Jaim -> Sami Juaim; Talal Muhmmad -> Talal Muhammad; Tarik Fauz -> Tarik Fawz; Walid Sawaid -> Walid Swaid)
- 2006: os 4 jogos da 1ª rodada em que um dos clubes não compareceu ("dns") foram dados (3-0 ou 0-3); o Al-Taawun x Shabab Al-Jeel tinha sido dado como 1-3 ("earlier reported 1-3"); 4 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); a Wikipédia chama a temporada de 2005–06
- 2007: o 10º e o 11º (Al-Tilal e Al-Wahda de Sanaa) jogaram a repescagem ("Relegation Playoff", 04/08/2007: 1-1 e 1-3 nos pênaltis para o Al-Wahda de Sanaa), que fica de fora; o Al-Tilal caiu ("NB: Al-Tilal relegated"); a tabela da Wikipédia difere em 1 gol em 4 linhas: fica a da RSSSF, que fecha com os jogos; a Wikipédia chama a temporada de 2006–07; artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; procurado em 30/12/2026 no national-football-teams.com, que não dá gols ao Al-Hilal de Hodeida de 2007)
- 2007/08: artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com dá 15 gols ao Ali Al-Nono em 2007/08, e não 11: as fontes não se conferem)
- 2008/09: artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com do Al-Ahli de Sanaa de 2008/09 não tem o Lomi Antita)
- 2009/10: 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com do Al-Saqr de 2009/10 não tem gols)
- 2010/11: o Al-Rasheed de Taiz, o Al-Saqr e o Hassan Abyan foram excluídos ("excluded"): ficam no fim da classificação, sem posição e sem números, como rebaixados (não jogaram a 1ª divisão de 2011/12: o Al-Saqr e o Al-Rasheed de Taiz voltaram a subir da 2ª divisão no fim dela, "Promoted" na RSSSF yemen2012); a RSSSF só tem a tabela final, sem os jogos; a tabela da Wikipédia difere em 1 gol em 2 linhas (o Al-Ahli de Sanaa e o Al-Sha'ab de Ibb): fica a da RSSSF (sem jogos para decidir); fora da tabela: Al-Rasheed de Taiz (RSSSF: "excluded"; os jogos dele foram anulados); fora da tabela: Al-Saqr (RSSSF: "excluded"; os jogos dele foram anulados); fora da tabela: Hassan Abyan (RSSSF: "excluded"; os jogos dele foram anulados); artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada, com 14 gols ao Tesfaye Tafese; a tabela "Top scorers by season" do mesmo artigo e o national-football-teams.com dão 15: as fontes não se conferem)
- 2011/12: a RSSSF só tem a tabela final e o desempate do título entre o Al-Sha'ab de Ibb e o Al-Ittihad de Ibb (48 pontos), em 25/07/2012: 3-2 para o Al-Sha'ab; não houve liga em 2012 (a seguinte é a de 2013); artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com do Al-Urooba de 2011/12 não tem gols)
- 2013: primeira temporada de ano civil depois da 2011/12
- 2013/14: a tabela da Wikipédia difere em 7 linhas (de 1 a 2 resultados): fica a da RSSSF, que fecha com os jogos; correção na página da RSSSF: "[Mar301]" é a data 30 de março (erro de digitação): sem a troca, ela virava os autores do jogo de cima e o Al-Ahli de Sanaa 2-1 Al-Yarmuk Al-Rawda ficava com a data de 29 de março
- 2014/15: a liga parou em janeiro de 2015 pela guerra civil ("league interrupted in Jan 2015 due to civil unrest and subsequently abandoned"); a tabela é a do abandono (de 14 a 17 jogos por clube); de 2015 a 2019 não houve liga; 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista); sem campeão: a liga parou em janeiro de 2015 pela guerra civil e foi abandonada (RSSSF: "abandoned due to civil war"; a Wikipédia: "Cancelled"); a classificação é a tabela no momento do abandono
- 2019/20: YFA Tournament, o primeiro torneio nacional desde o começo da guerra civil (decisão do Guilherme de 23/12/2026: oficial, em duas fases); a fase classificatória regional (de 11/07 a 01/10/2019) só com as tabelas (com menos jogos que o turno completo em alguns grupos) e os 3 desempates do 1º lugar, sem a data; a fase final no Estádio Olímpico de Seiyun (12 a 26/01/2020): os grupos só com as tabelas, as semifinais e a final (0-0 na prorrogação, 3-2 nos pênaltis; público de 40.000); o ogol só tem a final; classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); a Wikipédia chama a temporada de 2020
- 2021: a liga voltou com os 14 clubes de 2014/15, em dois grupos (em Seiyun e em Ataq), de 15/09 a 17/11/2021; os três clubes de Áden (Al-Tilal, Al-Shula e Al-Wahda de Áden) faltaram aos dois primeiros jogos, foram excluídos e formaram uma liga local: os jogos deles ("n/p", anulados) ficam de fora (decisão do Guilherme); a repescagem Shabab Al-Jeel 2-2 Al-Sha'ab de Ibb (3-4 nos pênaltis, 11/11) fica de fora; o Fahman foi campeão nos pênaltis (0-0, 4-2) sobre o Al-Wahda de Sanaa; a página da RSSSF se chama 2021/22 e o ogol, 2020/21; Primeira fase: Al-Tilal fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados); Primeira fase: Al-Shula fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados); Primeira fase: Al-Wahda de Áden fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); a Wikipédia chama a temporada de 2021–22
- 2023/24: dois grupos (jogos em Sanaa e em Seiyun) de outubro de 2023 a janeiro de 2024; o Al-Saqr (grupo 1) e o Al-Taliya de Taiz (grupo 2) foram excluídos depois de faltar a dois jogos ("excluded after two no-shows"): os jogos deles ("n/p", anulados) ficam de fora (decisão do Guilherme), e eles ficam no fim da classificação, sem posição e sem números, como rebaixados; o "Golden Square" (Al-Murabae al-Dhahabi) dos 2 primeiros de cada grupo, em Mukalla e Sanaa, de 27/01 a 11/02/2024; o ogol dá 0-0 em quatro jogos que a RSSSF tem com outro placar (três da 12ª rodada, em 01/01/2024, e a volta da semifinal Al-Wahda de Sanaa x Al-Tadamun Hadramaut, 1-1 e pênaltis): fica a RSSSF, cujos placares fecham as tabelas dos dois grupos (o 0-0 do ogol parece o registro sem placar do jogo); Primeira fase: Al-Saqr fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados); Primeira fase: Al-Taliya de Taiz fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Ahli de Sanaa: 7
- Al-Wahda de Sanaa: 4
- Al-Sha'ab de Ibb: 3
- Al-Saqr: 3
- Al-Tilal: 2
- Al-Hilal de Hodeida: 2
- Al-Urooba de Zabid: 1
- Al-Yarmuk Al-Rawda: 1
- Al-Sha'ab Hadramaut: 1
- Fahman: 1
- Sem campeão: 2014/15

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1990/91 | Al-Tilal | Al-Minaa de Áden |
| 1991/92 | Al-Ahli de Sanaa | Al-Tilal |
| 1993/94 | Al-Ahli de Sanaa | Hassan Abyan |
| 1994/95 | Al-Wahda de Sanaa | Al-Ahli de Sanaa |
| 1996/97 | Al-Wahda de Sanaa | Al-Tilal |
| 1997/98 | Al-Wahda de Sanaa | Al-Ahli de Sanaa |
| 1998/99 | Al-Ahli de Sanaa | Al-Wahda de Sanaa |
| 1999/00 | Al-Ahli de Sanaa | Al-Taliya de Taiz |
| 2000/01 | Al-Ahli de Sanaa | Al-Sha'ab de Ibb |
| 2002 | Al-Wahda de Sanaa | Al-Ahli de Sanaa |
| 2002/03 | Al-Sha'ab de Ibb | Al-Tilal |
| 2003/04 | Al-Sha'ab de Ibb | Al-Ahli de Sanaa |
| 2005 | Al-Tilal | Al-Saqr |
| 2006 | Al-Saqr | Al-Sha'ab de Ibb |
| 2007 | Al-Ahli de Sanaa | Hassan Abyan |
| 2007/08 | Al-Hilal de Hodeida | Al-Ahli de Sanaa |
| 2008/09 | Al-Hilal de Hodeida | Al-Ahli de Sanaa |
| 2009/10 | Al-Saqr | Al-Tilal |
| 2010/11 | Al-Urooba de Zabid | Al-Tilal |
| 2011/12 | Al-Sha'ab de Ibb | Al-Ittihad de Ibb |
| 2013 | Al-Yarmuk Al-Rawda | Al-Sha'ab Hadramaut |
| 2013/14 | Al-Saqr | Al-Ahli de Sanaa |
| 2014/15 | — | — |
| 2019/20 | Al-Sha'ab Hadramaut | Al-Wahda de Áden |
| 2021 | Fahman | Al-Wahda de Sanaa |
| 2023/24 | Al-Ahli de Sanaa | Al-Tadamun Hadramaut |

**Rebaixados marcados na classificação:** 91 em 24 edições (só onde a tabela publicada marca a queda); quem mais caiu: Al-Sha'ab de Sanaa (7), Al-Taliya de Taiz (5), Al-Ahli de Taiz (5), Shabab Al-Jeel (5), Al-Ahli de Hodeida (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: Al-Wahda de Sanaa -4

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/yem-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **1997/98 · 1:** «[5-4 pen]
  [NB: referee ordered penalty shoot-out 'in order to avoid trouble between fans' (?!)]» → «[5-4 pen; NB: referee ordered penalty shoot-out 'in order to avoid trouble between fans']»: 1ª rodada, Al-Ahli de Sanaa 1-1 Al-Sha'ab de Ibb: a nota da disputa de pênaltis (sem valor na tabela) vem na linha de baixo, entre colchetes, no lugar dos autores; passa para a observação do jogo
- **2005 · 1:** «Sha'ab I  2-1 Shabab H» → «Sha'ab I  2-1 Sha'ab H»: 17ª rodada: "Shabab H" é o Al-Sha'ab Hadramaut ("Sha'ab H" nas outras rodadas); com o "Shabab", o Shabab Al-Jeel ficaria com 27 jogos e o Al-Sha'ab Hadramaut com 25, e com o Al-Sha'ab Hadramaut as duas linhas da tabela da RSSSF fecham (26 jogos cada)
- **2013/14 · 1:** «[Mar301]» → «[Mar 30]»: "[Mar301]" é a data 30 de março (erro de digitação): sem a troca, ela virava os autores do jogo de cima e o Al-Ahli de Sanaa 2-1 Al-Yarmuk Al-Rawda ficava com a data de 29 de março
- **2002/03 · 1:** «Anis al_Yafai» → «Anis al-Yafai»: o nome do autor com "_" no lugar do hífen (erro de digitação)
- **1999/00 · 1:** «Ittihad I  1-0 Sha'ab  S» → «Ittihad I  1-0 Sha'ab S»: 4ª rodada, grupo 1: "Sha'ab  S" com dois espaços (o Al-Sha'ab de Sanaa, o único Sha'ab do grupo 1)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 6)

- **2002/03:** a tabela da RSSSF do Al-Ahli de Sanaa (7-8-7, 22-20) e do Al-Ahli de Hodeida (5-9-8, 22-29) fecha com os jogos se o Al-Ahli de Hodeida x Al-Ahli de Sanaa da 15ª rodada for 1-0; a lista da rodada dá 0-1 (o placar invertido) e não há outra fonte com o jogo: fica o placar da lista
- **1997/98#wiki:** a tabela da Wikipédia difere em 10 das 12 linhas (outra versão da tabela final, que põe o Al-Shula em 3º, como a lista de campeões dela; a RSSSF põe o Al-Sha'ab de Ibb): fica a da RSSSF, a fonte das tabelas de todas as temporadas; a RSSSF não tem os jogos para decidir
- **2007#wiki:** a tabela da Wikipédia difere em 1 gol em 4 linhas: fica a da RSSSF, que fecha com os jogos
- **2010/11#wiki:** a tabela da Wikipédia difere em 1 gol em 2 linhas (o Al-Ahli de Sanaa e o Al-Sha'ab de Ibb): fica a da RSSSF (sem jogos para decidir)
- **2013/14#wiki:** a tabela da Wikipédia difere em 7 linhas (de 1 a 2 resultados): fica a da RSSSF, que fecha com os jogos
- **2023/24#ogol:** o ogol dá 0-0 em quatro jogos que a RSSSF tem com outro placar (três da 12ª rodada, em 01/01/2024, e a volta da semifinal Al-Wahda de Sanaa x Al-Tadamun Hadramaut, 1-1 e pênaltis): fica a RSSSF, cujos placares fecham as tabelas dos dois grupos (o 0-0 do ogol parece o registro sem placar do jogo)

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 1)

- **2021 · Al Ahli Hudayda:** [clube = Al-Hilal de Hodeida] o ogol chama o Al-Hilal de Hodeida de "Al Ahli Hudayda": o Al-Ahli de Hodeida não jogou a liga de 2021 (a tabela da RSSSF do grupo 2 tem o Al-Hilal), e os jogos do "Al Ahli Hudayda" no ogol são os do Al-Hilal na RSSSF (mesmos dias e adversários)

### Identidade dos clubes

Regras em `coleta/yem-1/clubes_yem.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Iêmen: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da RSSSF, sem "SC"/"Club", com hífen no "Al-". Muitos nomes se repetem
dentro do país (Al-Ahli, Al-Wahda, Al-Sha'ab, Al-Taliya, Al-Tadamun) e com outros países (Al-Ahli, Al-Wahda, Al-Hilal,
Al-Ittihad, Al-Shabab, Al-Shorta, Al-Minaa, Al-Majd, Al-Najma, Al-Nasr, Al-Salam, Al-Rasheed, Al-Taawun, Al-Urooba,
Al-Ain, Al-Intilaq, Al-Fath já estão no banco ou nos pacotes): esses levam a cidade em português, "Al-Ahli de Sanaa",
"Al-Wahda de Áden", "Al-Sha'ab de Ibb", "Al-Hilal de Hodeida". Os nomes que já dizem a região ficam como são
("Al-Sha'ab Hadramaut", "Al-Tadamun Hadramaut", "Hassan Abyan"). Os clubes que só aparecem na fase regional de
2019/20 levam a cidade que o YemSport (a fonte da RSSSF) põe no nome: "Al-Ain de Abyan", "Al-Intilaq de Lahij", "Al-Fath
de Dhamar", "Al-Tadamun de Al-Qaida" (antes "(Iêmen)", sem a cidade; decisão do Guilherme de 24/12/2026).

As páginas abreviam muito, com a cidade numa letra: "Wahda S" (Sanaa) e "Wahda A" (Áden), "Sha'ab I" (Ibb), "Sha'ab M"
ou "Sha'ab H" (Hadramaut, de Mukalla), "Sha'ab S" (Sanaa), "Ahli H" (Hodeida), "Ahli T" (Taiz), "Shabab B" (Al-Bayda),
"Shabab J" (Shabab Al-Jeel), "Nasir D" (Al-Dhale), "Tadamun S" (Shabwa). A chave tira o "Al-", os apóstrofos e o
"SC"/"Club", e a cidade (entre parênteses, colada ou numa letra) fica à parte. Os nomes sem a cidade dependem da
temporada (`_sem_cidade`): "Ahli" é o de Sanaa (o único Al-Ahli na liga de 1997/98, 1998/99, 2002, 2005 a 2007);
"Wahda" é o de Sanaa (1997/98, 2002) ou o de Áden (2008/09); o "H" do "Sha'ab H" é Hadramaut (o do "Ahli H" e do
"Hilal H" é Hodeida); o "S" do "Tadamun S" (2006) é Shabwa. O "Shabab H" de 2005 é um erro de digitação do "Sha'ab H"
(explicacoes.CONSERTA_TEXTO).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pela
lista de campeões e pelas páginas da RSSSF, pelo artigo da liga e pelos artigos dos clubes na Wikipédia em inglês
(data/coleta/yem-1/wikipedia/clubes/), conferido casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia
pelos números:
- troca de nome ou grafia, o mesmo clube:
  - Al-Yarmuk Al-Rawda = Al-Yarmouk (Sanaa) (1990/91 a 1993/94 e 2019/20): a nota do artigo da liga ("Al Yarmuk Al
    Rawda won championships in 1989 and 1990 as Al Yarmouk Sanaa") e o artigo do clube (títulos do Norte de 1989 e
    1990); a Wikipédia de 1993-94 liga o "Al-Yarmuk Sana'a" ao artigo do Yarmuk Al-Rawda;
  - Al-Tilal = Al-Ittihad Al-Mohammadi (Áden, 1905; a lista de campeões da RSSSF: "Al-Ittihad Al-Mohammadi (nowadays
    called Al-Tilal)");
  - Al-Shula = Al-Shoala = Al-Sho'ola = Shula (Áden; o artigo "Al-Shula", fundado em 1968, distinto do Al-Shouleh da
    Síria); Al-Zohra = Al-Zuhra (Sanaa); 22 May = May 22 (Sanaa); Najm Saba = Najim Sabaa (Dhamar);
  - Al-Zohra (Sanaa, 1990/91 a 2000/01) e 22 May (Sanaa, de 2002/03 em diante) ficam dois clubes, por falta de prova
    (D-266, YEM1-001, 02/01/2027). Os indícios de que são o mesmo: a Wikipédia ar (lista de campeões do Norte, 1979/80)
    liga o "الزهراء اليمني" ao artigo "نادي 22 مايو"; o 22 May é "fundado em 2001" (artigos ar e en), o ano depois da
    última temporada do Al-Zohra; o Muhammad al-Azazy, artilheiro de 1993/94 pelo Al-Zohra, marca pelo 22 May de
    2002/03 em diante. Nenhuma fonte diz troca de nome ou refundação: o artigo ar do 22 May (consulta de 02/01/2027) não
    dá nome anterior nem história; a página do kooora (team=1761) não abre (404); a busca na imprensa iemenita (althawra-
    news.net) só acha o "22 مايو" entre os clubes de 2014. Reabre com fonte nova;
  - Al-Tadamun Hadramaut = Al-Tadamon (Mukalla) (1990/91, 1991/92) = Tadamun Mukalla (2023/24): a mesma cidade; a
    Wikipédia de 2023-24 liga ao artigo "Al-Tadamun Hadramaut" (fundado em 1959, em Mukalla);
  - Al-Samoon = Al-Samoun (Shihr) (1990/91, 1991/92) = Samoon (2023/24): o mesmo nome, de Hadramaut (a confirmar: a
    Wikipédia liga a um artigo de desambiguação, "Samaon");
  - Al-Salam de Al-Garfa = Salam (al-Garfa) (2009/10, 2023/24) = Al-Salam do grupo de Mukalla da fase regional de
    2019/20 (o grupo de Hadramaut, com o Al-Shibam). Confirmado em 24/12/2026 pelo YemSport, a fonte da RSSSF
    (yemsport.com/t.asp?id=212, cópias do Archive de 2021): o "تجمع المكلا" tem o "سلام الغرفة" (Salam Al-Garfa) e
    os jogos dele (2-1 no Al-Jazaa em 20/09/2019, 0-3 com o Sha'ab Hadramaut);
  - Al-Ahli de Hodeida = Al-Ahly (Hudayda) (2019/20);
  - Al-Nasir de Al-Dhale = Al-Nasir (al-Dalaa) (2007) = "Al-Nasr (Aden)" do grupo Aden 2 da fase regional de 2019/20:
    o YemSport (t.asp?id=212, cópias do Archive de 2021) dá "نصر الضالع" (Nasr Al-Dhale) na lista e nos jogos do grupo
    (Wahda Aden 4-1 Nasr Al-Dhale, 05/08/2019) e nenhum Nasr de Áden; a lista de fundação da RSSSF tem "1945 Al-Nassr
    SC (Ad-Dali)". Decisão do Guilherme de 24/12/2026 (antes, um "Al-Nasr de Áden" à parte);
- as cidades da fase regional de 2019/20, pelo YemSport (t.asp?id=212&S=0 e &S=-2, em data/cache/ident-yem-1/): "العين
  أبين" (Al-Ain de Abyan, grupo Aden 2), "الإنطلاق لحج" (Al-Intilaq de Lahij, grupo Aden 1), "فتح ذمار" (Al-Fath de
  Dhamar, grupo Sanaa 2; a RSSSF yemenfound tem "1970 Fath (Dhamar)"), "تضامن القاعدة" (Al-Tadamun de Al-Qaida, de
  Al-Qa'idah, grupo de Ibb) e "الجزع المهرة" (o Al-Jazaa, de Al-Mahra, no grupo de Mukalla); os jogos batem com a RSSSF
  (Shamsan 4-0 Intilaq, 22 May 7-1 Fath, Ittihad Ibb 3-1 Tadamun). Decisão do Guilherme de 24/12/2026;
- separados (os dois na mesma tabela): Al-Ahli de Hodeida ≠ Al-Hilal de Hodeida (os dois em 2000/01 e no grupo de
  Hudaydah de 2019/20; a Wikipédia de 1983-84, 1994-95, 1997-98 e 1999-2000 liga o "Al-Ahli Hudayda" ao artigo do
  Al-Hilal Al-Sahili, um erro, e o ogol de 2021 chama o Al-Hilal de "Al Ahli Hudayda"); Al-Mukalla ≠ Al-Sha'ab
  Hadramaut (1990/91); Al-Wahda de Sanaa ≠ Al-Wahda de Áden; Al-Sha'ab de Ibb ≠ Al-Sha'ab de Sanaa ≠ Al-Sha'ab
  Hadramaut; Al-Ahli de Sanaa ≠ de Taiz ≠ de Hodeida ≠ de Ghayl Ba Wazir; Al-Taliya de Taiz ≠ Al-Taliya de Lahij;
  Al-Tadamun Hadramaut ≠ Al-Tadamun de Shabwa ≠ Al-Tadamun de Al-Qaida (o do grupo de Ibb de 2019/20); Shabab Al-Jeel
  (Hodeida) ≠ Al-Jeel Al-Saeid (Abyan) ≠ Al-Shabab de Hodeida (1990/91) ≠ Al-Shabab de Al-Bayda;
- nenhuma compra de vaga ou refundação conhecida entre os clubes do pacote.
```

## 8. O que não deu para coletar

- **Fora do pacote:** as copas (President Cup, Unity Cup, September 26 Cup, Super Cup, Naseem, Tourism, Ali Mohsen Al-Muraisi Cup...), a 2ª divisão, a repescagem ("Relegation Playoff" de 1999/2000, 2005, 2007 e 2021), as ligas regionais (Aden Premier League, Sanaa League, Queen Belquis League, os torneios de 2020) e as ligas do Norte, do Sul e de Áden colonial; os jogos sem resultado ("-", "ppd", "n/p" anulado, "bye"). Os dois resultados sem placar da liga (1997/98, 19ª rodada: "bt" e "drw") entram com `vit_m` e `emp`, os gols vazios (código comum (a), 02/01/2027).
- **Edições sem jogos:** 1 (2010/11).
- **Edições sem jogos** (1): 2010/11.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- A 2025/26, suspensa desde 04/10/2026 pela volta da guerra, ficou fora (decisão do Guilherme): entra quando acabar ou for encerrada. O ogol já tem 83 jogos com placar (edição 218934) e a RSSSF tem 76 até a 11ª rodada (yemen2026.html), as duas já baixadas.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/yem-1.md`):

- RC5-675 (baixa) B rebaixados fora da tabela (posição inventada) — 2010/11; 2023/24: a RSSSF lista os excluídos com "-." (sem posição): yemen2011 " -.Al-Rasheed (Taizz) excluded", yemen2024 " -.Al-Saqr (Taizz) excluded after two no-shows"; nas outras ligas do bloco (sri-1 1997 e 2001/02, lao-1, mac-1, af

## 10. Arquivos e comandos

Código em `coleta/yem-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Liga do Iêmen no ogol ("campeonato-do-iemen", id 3339): guarda a página da competição (data/coleta/yem-1/ogol/ |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Iêmen para data/coleta/yem-1/rsssf/: a lista de campeões (yemenchamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/yem-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga do Iêmen pela lista da RSSSF (data/coleta/yem-1/rsssf/yemenchamp.html: "1990/91 |
| `clubes_yem.py` | Identidade dos clubes da liga do Iêmen: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga do Iêmen, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Iêmen, já com o nome de exibição dos clubes (clubes_yem.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Iemenita (yem-1) em data/coleta/yem-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Iêmen (data/coleta/yem-1/rsssf/, pasta tablesy/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga do Iêmen em fases, pela página da RSSSF. Cópia do coleta/syr-1/parte2.py (o mesmo mecanismo, que |
| `relatorio.py` | Escreve o relatório da coleta da liga do Iêmen (docs/coleta/yem-1.md) a partir do pacote e de |
| `wiki.py` | Tabela final dos artigos de temporada da Wikipédia em inglês (data/coleta/yem-1/wikipedia/temporadas/<artigo>.txt: |

- Fontes baixadas: `data/coleta/yem-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-yem-1/`.
- Pacote: `data/coleta/yem-1/pacote/`; relatório: `docs/coleta/yem-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/yem-1/baixar_ogol.py
python coleta/yem-1/baixar_rsssf.py
python coleta/yem-1/baixar_wikipedia.py
python coleta/yem-1/importar.py
python coleta/yem-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py yem-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

