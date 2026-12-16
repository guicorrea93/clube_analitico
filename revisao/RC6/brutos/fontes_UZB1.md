# Fontes avaliadas: Campeonato Uzbeque (uzb-1), 1ª revisão, 16/12/2026

### Wikipédia ru (artigos de temporada)
- endereço: https://ru.wikipedia.org/wiki/Чемпионат_Узбекистана_по_футболу_2001 (API: action=parse&prop=wikitext)
- cobre: 1992 a 2026 (2026 só até a 11ª rodada): tabela final (wikitable, {{ФТ-команда}} ou Module:Sports table), matriz de
  resultados (1992-2017, 2020-2025; a de 2019 e a linha do OKMK de 2025 não se leem), lista de jogos com data e hora local
  (2010, 2012-2016, 2018-2026), artilheiros e a caixa (campeão, 3º, rebaixados); lista de campeões, vices e 3ºs
  (https://ru.wikipedia.org/wiki/Чемпионат_Узбекистана_по_футболу); artigos dos clubes com os nomes de cada época.
- como baixar: em lote (35 páginas); wikitext (leitor em revisao/UZB1/ru.py).
- amostra: campeão, vice e 3º 34/34; tabelas 490 de 522 linhas iguais (as outras: ordem entre empatados, 1997 V+E+D,
  1994 e 2002 um jogo, erros da ru); matriz 6.826 de 7.045 placares iguais; tem os 89 jogos que faltam no pacote e fecha
  com a RSSSF; datas 2.463 de 2.601 iguais (a de 2025 é ruim).
- serve a: coleta-asia; buscar: os jogos que faltam (1996, 1997, 1999, 2000, 2001), a identidade dos clubes, a hora
  local, os artilheiros (D-75 com a RSSSF).

### transfermarkt
- endereço: https://www.transfermarkt.com/super-league/gesamtspielplan/wettbewerb/UZ1/saison_id/2019 (saison_id N =
  temporada N+1: 2006 = 2007 ... 2025 = 2026; 2003 a 2005 vazias); artilheiros em
  .../torschuetzenliste/wettbewerb/UZ1/saison_id/2025
- cobre: 2007 a 2026 (em 2018 só a primeira fase), placar, data e rodada; artilheiros.
- como baixar: em lote (uma página por temporada); HTML (revisao/UZB1/tm.py).
- amostra: 4.053 jogos casados, 3.919 iguais em placar e data; 26 placares diferentes (14 são o 0:0 provisório de 2016 e
  7 o 3-0 do Obod em 2017); classificação refeita 264 de 294 linhas iguais; artilheiros de 2022, 2025 e 2026 na mesma
  ordem da RSSSF.
- serve a: coleta-asia; buscar: as datas que o ogol erra (2020 inteiro), a 3ª opinião nos placares de 2011 e 2012.

### Testadas e sem uso
- klisf.info: fecha a conexão. pfl.uz: 404 na raiz. soccerway: devolve a página inicial (site novo, em JavaScript).
  footballdatabase.eu: 403 (1 página). worldfootball, fbref e afins: não tentados (bloqueiam).
