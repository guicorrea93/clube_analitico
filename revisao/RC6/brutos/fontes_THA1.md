# Fontes avaliadas na revisão da tha-1 (THA1, 16/12/2026)

### transfermarkt, calendário completo (gesamtspielplan) da Thai League 1
- endereço: https://www.transfermarkt.com/thai-league/gesamtspielplan/wettbewerb/THA1/saison_id/2023
- cobre: 2013 a 2025/26 (saison_id 2012 = 2013 ... 2018 = 2019; 2020 = 2020/21 ... 2025 = 2025/26; 2019/20 não existe; antes
  de 2013 a página cai na temporada atual); data, hora (Europa Central), rodada, mandante, placar
- como baixar: em lote, 1 página por temporada (13 páginas); HTML (`revisao/THA1/baixar_tm.py`, `tm.py`)
- amostra: 3.527 jogos casados, 3.510 iguais em tudo, 0 placares diferentes, 7 mandos e 6 datas (todos erro do pacote, menos 1)
- serve a: coleta-asia; buscar: mando, data e rodada dos jogos do ogol; artilheiros (página torschuetzenliste) para a D-75

### Soccerway, resultados (feed Flashscore embutido)
- endereço: https://int.soccerway.com/thailand/thai-league-1-2011/results/
- cobre: 2000 a 2025/26 (rótulos 2000, 2001-2002 ... 2004-2005, 2006 ... 2020, 2021-2022 ... 2025-2026); ~105 jogos por
  temporada (2º turno), 2002/03 e 2003/04 inteiras; inclui repescagens (2010)
- como baixar: em lote, 1 página por temporada (25); `revisao/THA1/baixar_sw.py`, `sw_ler.py` (fuso UTC+7)
- amostra: 2.625 casados, 2.580 iguais; chama o Sinthana de "BBCU" e o Rattana Bundit de "RBAC FC"; data 31/12 = data
  desconhecida (2000) e o 1º turno às vezes com a data do returno: não serve sozinho para data
- serve a: coleta-asia; buscar: mando e placar de 2000 a 2012 (a única 2ª fonte desses anos)

### Wikipédia em tailandês (temporadas e clubes)
- endereço: https://th.wikipedia.org/w/api.php?action=parse&page=ไทยลีก_ฤดูกาล_2559&prop=wikitext&format=json
- cobre: lista de campeões e vices (artigo ไทยลีก); tabela final de 1996/97 a 2023/24 (módulo, wikitable ou predefinição
  "แม่แบบ:ตารางคะแนน..."), rebaixados, repescagens, artilheiros, fase final de 1996/97 com autores; artigos dos clubes
  com a história (vendas de vaga, fusões)
- como baixar: API, 1 pedido por página (deu muito 429 em 16/12: ~1 página por minuto); `revisao/THA1/baixar_thwiki.py`,
  `temporadas_th.py`, `th_tabelas.py`
- amostra: campeões 29/29, vices 29/29; tabelas 381 linhas casadas; a de 2020/21 está parada no meio; muitas tabelas
  copiam a en (não conta como 3ª fonte quando a en é a outra)
- serve a: coleta-asia; buscar: identidade dos clubes, rebaixados, artilheiros

### Testadas sem uso
- thaileague.co.th: não testada a fundo (calendário montado no navegador); footballdatabase.eu: não usada (limite).
