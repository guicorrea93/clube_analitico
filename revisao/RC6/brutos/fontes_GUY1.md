# Fontes avaliadas: guy-1 (1ª revisão, 16/12/2026)

### ogol (cache que a coleta já baixou)
- endereço: https://www.ogol.com.br/jogo/<data>-<mandante>-<visitante>/<id> (cache em data/cache/ogol-guy-1/*.json)
- cobre: placar e data da Elite League 2016/17 a 2026/27 (2016/17 só parte; 2017/18 a 2025 inteiros); 1 jogo de 2009/10
- como baixar: em lote (a coleta já baixou); JSON
- amostra: 366 jogos casados, 364 placares iguais; o mando da 2ª volta de 2025 está invertido no ogol (28 pares repetidos); datas: 2017/18 iguais, 2023-2025 um dia depois, 2019 a data da rodada
- serve a: coleta-concacaf; buscar: 2ª fonte de placar da Elite League (não de mando nem de data)

### Wikipédia en (GFF Elite League, GFF National Super League e páginas das temporadas)
- endereço: https://en.wikipedia.org/wiki/GFF_Elite_League ; https://en.wikipedia.org/wiki/GFF_National_Super_League ; https://en.wikipedia.org/wiki/2010_GFF_National_Super_League (2012–13, 2013–14, 2015–16, 2016–17, 2017–18, 2019)
- cobre: campeão e vice de 1990 a 2025 (copia a lista da RSSSF até 2014); tabelas de 2010, 2012/13, 2015/16, 2016/17, 2017/18 e 2019; artilheiros 2000/01 e 2016/17 a 2025; rebaixados
- como baixar: em lote (API parse, wikitext)
- amostra: 21 de 21 campeões e 15 de 15 vices iguais (sem 1977/78); as 7 tabelas iguais ao pacote; os rebaixados divergem em 2010, 2016/17 e 2019 (GUY1-008, GUY1-020)
- serve a: coleta-concacaf; buscar: artilheiros (D-75), rebaixados

### Stabroek News / Kaieteur News / Guyana Chronicle (jornais da Guiana)
- endereço: https://stabroeknews.com/2009/12/01/sports/alpha-united-hammer-gdf-to-take-super-league-title ; https://guyanachronicle.com/?p=202438
- cobre: finais, campeões, história dos clubes (2009 em diante); artilheiros do fim de temporada
- como baixar: jogo a jogo, pela busca; o Guyana Chronicle não abre por script (307), o Stabroek e o Kaieteur abrem pela busca
- amostra: a final de 2009 (Alpha United 2-1 GDF, 29/11/2009, gols de Jacobs e Peters 90+1) bateu com o pacote; o Chronicle resolve o "YSM Beacon" (Georgetown)
- serve a: coleta-concacaf; buscar: 2ª fonte dos artilheiros de 2016/17, 2017/18, 2023, 2024 e 2025, e dos rebaixados de 2010 e 2016/17

### transfermarkt / footystats / soccerway
- endereço: https://www.transfermarkt.com/... (a liga não aparece); https://footystats.org/guyana/gff-elite-league ; int.soccerway.com/national/guyana/gff-super-league/...
- cobre: transfermarkt não tem a liga (o código GUY1 cai na página de competições); footystats responde 403; o soccerway só pelo web.archive (2013/14, 2016/17)
- como baixar: não deu
- amostra: nenhuma
- serve a: ninguém por enquanto
