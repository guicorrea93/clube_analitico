# Fontes avaliadas: Campeonato Australiano (aus-1), 16/12/2026

### ozfootball.net (NSL e A-League)
- endereço: https://www.ozfootball.net/ark/NSL/NSL.shtml ; temporada: https://www.ozfootball.net/ark/NSL/1984/1984NSLResults.html ,
  .../1984NSLTable.html , .../1984NSLGoalscorers.html ; 1994/95 a 2003/04 por rodada: https://www.ozfootball.net/ark/NSL/9899/Round12.html ,
  .../Playoff.html , .../TopScore.html ; campeões: https://www.ozfootball.net/ark/NSL/NSLchamps.shtml ; A-League:
  https://www.ozfootball.net/ark/NSL2/20212022/AL.html
- cobre: TODOS os jogos da NSL de 1977 a 1993/94 numa página por temporada (data, estádio, árbitro, público, escalações,
  substituições, cartões e autores), fase final e fases pós-temporada (1978-1982, 1987); de 1994/95 a 2003/04 uma página por
  rodada; tabelas com as regras e as notas de campeão, Premier, rebaixados e saídas; artilheiros; A-League por temporada.
- como baixar: em lote (1 página por temporada até 1993/94; ~30 páginas por temporada depois); HTML simples (leitor de
  exemplo em revisao/AUS1/oz.py: jogos(), tabela(), rodadas()).
- amostra: tabelas 279 de 287 linhas iguais à RSSSF (5 erros do próprio ozfootball); 1.446 jogos de 1977-1983 casados com o
  ogol (5 placares diferentes, em que as tabelas fecham com o ogol); 781 jogos de 1996/97 a 2000/01 sem nenhum placar
  diferente da RSSSF, e 10 mandos que corrigem a RSSSF; campeões 28/28; artilheiros conferem com a Wikipédia en em 20 temporadas.
  Erros vistos: alguns nomes com erro de digitação ("Brusnwick"), 2 datas com o mês errado (1983-07-08, 1999-03-22), a final
  de 1984 com o placar 3-0 (a nota diz 4-2 no agregado).
- serve a: coleta-asia; buscar: os 2.259 jogos de 1984 a 1993/94 (AUS1-018, decisão AUS1-D1), as fases finais de 1986, 1989/90
  e 1990/91, as datas que faltam (AUS1-004, AUS1-032), os jogos dados (AUS1-012), os rebaixados (AUS1-007), os artilheiros
  (AUS1-005).

### transfermarkt (A-League Men, AUS1)
- endereço: https://www.transfermarkt.com/a-league-men/gesamtspielplan/wettbewerb/AUS1/saison_id/2023 (saison_id N = N/N+1;
  2005 = 2005/06 ... 2025 = 2025/26)
- cobre: fase regular da A-League de 2005/06 a 2025/26 (2007/08 só 12 jogos); não tem a NSL nem a fase final.
- como baixar: em lote, uma página por temporada (leitor: revisao/AUS1/tm.py, cópia da THA1).
- amostra: 2.742 jogos casados com o pacote, 2.718 iguais em placar, mando e data; placar diferente só nos 2 W.O. de 2021/22
  (a RSSSF) e em 2008/09 Central Coast x Adelaide (o transfermarkt erra); 1 mando (o transfermarkt erra: 2011/12).
- serve a: coleta-asia; buscar: datas (AUS1-011), artilheiros da A-League (página de artilheiros por temporada, D-75).

### Wikipédia de / it (listas de campeões)
- endereço: https://de.wikipedia.org/wiki/Liste_der_Meister_der_National_Soccer_League ; https://de.wikipedia.org/wiki/A-League_Men
  (Titelträger) ; https://it.wikipedia.org/wiki/A-League_Men (Albo d'oro)
- cobre: campeão, vice e placar da Grand Final da NSL (1977-2003/04) e da A-League (de até 2023/24, it até 2025/26), com o
  Premier.
- como baixar: em lote (API de parse, wikitext).
- amostra: 49/49 campeões, 49/49 vices, 21/21 Premiers da A-League.
- serve a: coleta-asia; buscar: só conferência.
