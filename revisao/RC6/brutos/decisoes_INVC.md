# Revisão do inventário, CONCACAF (INVC), 30/12/2026: perguntas ao Guilherme

### INVC-D1 Copa da camada 3 quando a única copa ativa não é a principal

**Hoje:** a camada 3 pega a copa com o slug `<pais>-copa` ou, sem ela, "a mais antiga ativa". Em cinco países isso deu errado:
- México: a Copa Conecta, só do 3º e do 4º nível, fica à frente da 2ª divisão;
- Ilhas Virgens Britânicas: o "Clash of the Big 4", torneio pós-temporada dos 4 primeiros, fica na camada 3, e a FA Cup, com todos os clubes, na camada 6;
- Bonaire: a Kopa FFB fica na camada 3, mas em 2024 foi a consolação dos 7º ao 11º;
- Dominica: o DFA Champions Cup, de edição única (2026), fica na camada 3;
- Trinidad e Tobago: a FA Trophy, a copa da TTFA, tem fim "?" e caiu na camada 8, e o país fica sem copa na camada 3.

**Opção A:** manter a regra mecânica.
**Opção B:** a camada 3 só leva a copa aberta da federação, a principal do país. Copa de divisão de baixo, de pós-temporada, de consolação ou de edição única vai para a camada 6. Uma copa principal com fim "?" e sinal de que continua (TRI) vai para a camada 3. O país sem copa principal ativa fica sem camada 3.

**Prova:**
- https://es.wikipedia.org/wiki/Copa_Conecta (12 clubes da Liga Premier e 20 da Liga TDP);
- https://www.rsssf.org/tablesb/brmaagd2026.html ("Presidents Cup 2026 (first)", com todos os clubes, "probably to be seen as successor to the FA Cup");
- https://www.rsssf.org/tablesb/bonaire2023.html (o 7º ao 11º da fase regular vão à "Kopa FFB");
- https://www.rsssf.org/tablesd/domi2026.html;
- https://en.wikipedia.org/wiki/Trinidad_and_Tobago_FA_Trophy ("currently contested each December through March").

**Recomendação:** B. A regra vale para todas as confederações, então o INVR deve ver os outros países.

**Ids:** mex-nac-copa-conecta, vgb-nac-bvifa-supercup, vgb-nac-bvifa-fa-cup, bon-nac-kopa-ffb, dma-nac-dfa-champions-cup, tri-nac-fa-trophy (achados INVC-006 a INVC-010).

### INVC-D2 A liga conjunta das Antilhas de 1996/97 está em dois pacotes

**Hoje:** o inventário diz que a liga conjunta de 1996/97 "é parte das ligas GLP e MTQ". Por isso, os 83 jogos dela estão no glp-1 e no mtq-1, com o mesmo fonte_id (rsssf:martinguad97:*). O mesmo jogo aparece duas vezes no banco. É o único caso de jogo repetido entre os 41 pacotes da CONCACAF.

**Opção A:** manter como está (contagem dupla nas estatísticas de clube e de confronto).
**Opção B:** os jogos ficam num pacote só, o mtq-1 (6 clubes da Martinica e 6 de Guadalupe, sob a liga da Martinica pela RSSSF). No glp-1, a edição de 1996/97 fica só com o campeão da ilha (o Etoile, o clube de Guadalupe mais bem colocado), sem jogos.
**Opção C:** uma linha própria na CONCACAF (internacional) para a liga de 1996/97, com os jogos num pacote à parte. Os dois pacotes guardam só o campeão da ilha.

**Prova:** https://www.rsssf.org/tablesm/martinguad97.html; data/coleta/glp-1/pacote/partidas.csv e data/coleta/mtq-1/pacote/partidas.csv (temporada 1996/97).

**Recomendação:** B. Mexe só num pacote e mantém o título de cada ilha. A correção é da coleta da CONCACAF. O inventário só acerta a observação.

**Ids:** glp-nac-regional-1, mtq-nac-regional-1, concacaf-int-ligue-des-antilles (achado INVC-003).

### INVC-D3 Ligas de ilha que foram o topo antes do título nacional e hoje são só "parte"

**Hoje:** nas Bahamas, a New Providence Football League (1954-2008) é parte da BFA Senior League. Nas Ilhas Virgens Americanas, as ligas de St. Croix (1968-) e de St. Thomas e St. John (1971-) são partes da Premier League. Por serem partes, não estão no ordem-de-importancia.csv. Mas o pacote só conta as fases nacionais: 1990/91 em diante nas Bahamas e 1997/98 em diante nas USVI. Com isso, os anos em que essas ligas foram o topo (1954-1990 nas Bahamas, "o topo do país até 1990") somem da coleta. Nas Ilhas Virgens Britânicas, o mesmo caso (a Tortola League, topo até 2005) é linha própria, na camada 9.

**Opção A:** manter como partes. Esses anos ficam fora da coleta.
**Opção B:** dividir as linhas. O período em que foi o topo (BAH 1954-1990; VIR até 1996/97) vira uma linha própria (camada 9, como a Tortola League). A parte fica só com os anos de fase classificatória.

**Prova:** https://www.rsssf.org/tablesb/bahamachamp.html; https://www.rsssf.org/tablesu/usamaagdchamp.html ("until 2017, separate championships for Saint Croix and Saint Thomas/Saint John ... The 1997/98 championship was presumably the first time an overall title was played for").

**Recomendação:** B, pela mesma regra da VGB.

**Ids:** bah-np-new-providence-football-league, vir-stx-st-croix-soccer-league, vir-stt-st-thomas-and-st-john-soccer-league (achados INVC-004 e INVC-005).
