# Decisões para o Guilherme: Campeonato Vicentino (`vin-1`), 1ª revisão (16/12/2026)

Pacote do commit b4f244c8 (coleta CONCACAF). A vin-1 está no banco local (igual ao pacote) e não está no site.

### VIN1-D1 Os campeonatos de 2003/04, 2004/05 e 2005/06
- **Hoje:** três edições, pela lista de campeões da RSSSF:
  - 2003/04: campeão Hope International. Tem 16 jogos do System 3 da "System 3 National League", com datas de nov/2003 a fev/2004 e o System 3 sempre em casa;
  - 2004/05: campeão Samba, com 1 jogo (Samba 1-0 Buccament, 06/11/2004);
  - 2005/06: campeão Hope. Tem os 36 jogos da grade do 1º turno e a tabela final (Hope 40, System 3 32).
- **O que a prova mostra:** as três edições são um campeonato só, a 1ª National League (de nov/2004 a 2005), ganha pelo Hope. O título de 2004 é de outro torneio, a "Guinness National Club Championship" (de fev. a abr. de 2004), ganha pelo Samba.
  - O jogo da "2004/05" é a abertura da National League.
  - Os 9 clubes da grade da "2005/06" são os 9 que o Searchlight anuncia para essa liga.
  - O Hope tinha 34 pontos em 14 jogos (31-7) em 25/02/2005. A tabela da stvin06 dá 40 pontos em 16 jogos (36-7).
  - A linha do System 3 na stvin03 (16 10 2 4 27-17 32) é igual à da stvin06, e 7 dos 8 primeiros jogos dele estão também na grade.
  - Hoje há 8 jogos repetidos entre as edições, e as datas da stvin03 estão um ano antes.
- **Opções:**
  - A) Seguir a imprensa:
    - 2003/04 = a 2004 Guinness National Club Championship: campeão Samba, vice Hope International, com a final de 30/04/2004 (Samba 1-0 Hope, Victoria Park);
    - 2004/05 = a 1ª National League: campeão Hope, vice System 3, com a tabela final da stvin06, a grade do 1º turno e os 8 jogos do 2º turno do System 3, com o ano de 2005 e sem mando;
    - 2005/06 sai. A nota de cada edição explica a diferença com a lista da RSSSF.
    - Os títulos ficam assim: Hope 3 (2004/05, 2014/15 e 2019/20; hoje são 4), Samba 1 (2003/04, que hoje é 2004/05). São 16 títulos, como a contagem de 3 do Hope na Wikipédia en.
  - B) Manter a lista da RSSSF (Hope em 2003/04, Samba em 2004/05, Hope em 2005/06), tirando só os jogos repetidos e as datas erradas, com a divergência na observação.
- **Prova:**
  - https://www.searchlight.vc/sports/2004/04/30/football-finals-tonight
  - https://www.searchlight.vc/sports/2004/05/07/samba-snuffs-out-nemwil-hope/ ("Universal Mufflers Frenches/Samba FC is the 2004 Guinness National Football Club champions")
  - https://www.searchlight.vc/sports/2004/10/08/national-football-league-reopens
  - https://searchlight.vc/searchlight/sports/2004/11/05/national-league-swings-into-action
  - https://www.searchlight.vc/sports/2005/02/25/nemwil-hope-back ("won the Premiership of the inaugural National Football League"; "2004 National Club champions, Universal Mufflers Samba")
  - https://www.rsssf.org/tabless/stvin03.html, stvin04.html e stvin06.html
  - https://en.wikipedia.org/wiki/SVGFF_Premier_Division (dá Samba em 2003-04)
- **Recomendação:** A. Cinco matérias do Searchlight da época e a Wikipédia en concordam. A própria RSSSF diz que a liga do System 3 "is apparently not clearly related" ao campeonato de 2004, e chama o campeonato de 2004/05 de "reported as 'first ever'".
  - Fica uma dúvida em 2005/06: nenhuma fonte prova outro campeonato nacional nessa temporada. A lista da RSSSF e a Wikipédia (que copia a RSSSF) dão o Hope, mas a única tabela é a de 2004/05.
  - Se o Guilherme preferir não apagar a edição, uma alternativa é deixar 2005/06 só com o campeão Hope e um aviso.
- **Ids:** VIN1-001.

### VIN1-D2 Importar a 2014/15 do ogol?
- **Hoje:** a 2014/15 tem só o campeão, Hope International (lista da RSSSF, que não tem página da temporada).
- **O ogol:** o cache da coleta (data/cache/ogol-vin-1/78880.json) tem 77 jogos de 13/09 a 05/12/2014:
  - as zonas: 49 de 56 jogos. Faltam os 7 do K&R Strikers, que o Searchlight põe no grupo A;
  - o Super 8 completo, com 28 jogos. A soma dá Hope 21 pontos (campeão, como a lista), Camdonia Chelsea 18 e System 3 15.
  - Os 270 placares que o ogol tem de 2017, 2019/20 e 2022/23 batem com a RSSSF. As datas do ogol são as da rodada, e não as do jogo.
- **Opções:**
  - A) Importar os 77 jogos, como na D-139 (atg-1 2011/12):
    - fases Primeira fase (Grupos A e B) e Fase final (Super 8);
    - classificação pela D-02, com vice Camdonia Chelsea;
    - placar e rodada do ogol, e a data só com aviso (ou sem data);
    - nota: faltam os jogos do K&R Strikers.
  - B) Manter só o campeão.
- **Prova:**
  - https://www.ogol.com.br/jogo/2014-09-13-prospect-united-fc-richmond-hill-fc/4322183 (e os outros jogos do 78880.json)
  - https://www.searchlight.vc/sports/2014/09/12/national-football-club-championships-kick-off-this-weekend/ (16 clubes, 2 grupos de 8, Super 8, 4 rebaixados)
  - https://www.searchlight.vc/sports/2014/09/23/besco-pastures-redeemed-in-national-football-competition (Camdonia 5-0 Pastures e Prospect 1-0 Pastures, como no ogol)
- **Recomendação:** A. O campeão do ogol é o da lista, os placares do ogol batem nas outras edições, e é a mesma regra da D-139.
- **Ids:** VIN1-005.
