# Fontes avaliadas — grupo CCC (jam-1, cuw-1, hai-1, tri-1, sur-1), 03/12/2026

### Wikipédia en — listas de campeões das ligas
- endereço: https://en.wikipedia.org/wiki/Jamaica_Premier_League (tabela "Finalists by Season"); https://en.wikipedia.org/wiki/List_of_Trinidad_and_Tobago_football_champions ; https://en.wikipedia.org/wiki/SVB_Eerste_Divisie ; https://en.wikipedia.org/wiki/Ligue_Haïtienne ; https://en.wikipedia.org/wiki/Curaçao_Promé_Divishon
- cobre: campeão e vice de todos os anos (Jamaica, T&T, Suriname até 1975/76); 3º e 4º na Jamaica (2005/06-2012/13 e 2018/19-2025/26) e 3º em T&T; artilheiro em T&T; Haiti e Curaçao só o campeão
- como baixar: em lote (API action=parse, wikitext); uma página por liga
- amostra: Jamaica 52/52 campeões e vices iguais ao banco; T&T 110/112 campeões, vices 25/31; Suriname 82/83 campeões (o erro é da Wikipédia: 2007/08); Haiti 49/51; Curaçao: cópia da RSSSF de 2011, diverge da RSSSF atual de 1946 a 1980
- serve a: coleta-concacaf; buscar: vices de T&T de 1908 a 1998 (81 edições sem vice), 3º/4º da Jamaica (pódio), o Clôture 2025/26 do Haiti, vice de 1966 do Suriname

### Wikipédia en — páginas de temporada (matriz "sports results" e "Football box")
- endereço: https://en.wikipedia.org/wiki/2010–11_TT_Pro_League (e 2008_TT_Pro_League, 2012–13_TT_Pro_League, 2016–17_TT_Pro_League, 2025–26_Jamaica_Premier_League, 2023–24_Jamaica_Premier_League, 2015–16_National_Premier_League)
- cobre: placar de todos os confrontos da fase de liga (matriz) e data, estádio, árbitro e autores dos jogos de mata-mata (caixas); datas de início e fim da temporada no texto
- como baixar: em lote (uma página por temporada); scripts revisao/CCC/matriz_wiki.py e fbox_wiki.py
- amostra: tri 2008 126/135, tri 2010/11 88/90, tri 2012/13 78/84, jam 2025/26 206/209 placares iguais; caixas jam 2015/16, 2023/24, 2025/26: 22/24 placares (2 com o mando trocado), datas mostram o defeito do banco
- serve a: coleta-concacaf; buscar: datas do mata-mata e início/fim da temporada (para corrigir os anos); 3ª opinião nos placares divergentes. Não há páginas com resultados para Haiti (2013, 2017, 2025-26), Curaçao (2015, 2018-19: sem matriz) nem Suriname (2018-19: sem resultados)

### Wikipédia fr — Championnat d'Haïti de football
- endereço: https://fr.wikipedia.org/wiki/Championnat_d'Haïti_de_football
- cobre: lista de campeões (palmarès) desde 1937 (mistura o Championnat de Port-au-Prince)
- como baixar: em lote (API)
- amostra: 1996 Racing Gonaïves (como a en; a RSSSF diz Aigle Noir); 1988-89 e 1990 FICA (bate com o banco)
- serve a: coleta-concacaf; buscar: 2ª opinião dos campeões do Championnat National

### Wikipédia nl — Sekshon Pagá; SVB-Hoofdklasse
- endereço: https://nl.wikipedia.org/wiki/Sekshon_Pagá ; https://nl.wikipedia.org/wiki/SVB-Hoofdklasse
- cobre: campeões por ano e títulos por clube (Curaçao até 2019)
- como baixar: em lote (API)
- amostra: Curaçao 1975-2019 igual ao banco; 1921-1973 outra contagem (SUBT 19, Jong Holland 13; RSSSF: 18 e 17)
- serve a: coleta-concacaf; buscar: só 3ª opinião (a RSSSF atual é mais trabalhada)

### ogol — calendários (Jamaica)
- endereço: https://www.ogol.com.br/edicao/-/<id>/calendario?page=N (ids pela busca https://www.ogol.com.br/pesquisa?search_txt=jamaica+premier+league : 2008/09 4399, 2009/10 10060, 2010/11 16279, 2011/12 52890, 2012/13 52886, 2013/14 63744 ... 2025/26 206444; 1984/85 150541)
- cobre: Jamaica de 2008/09 a 2025/26 (data, placar, rodada); escudos (CL4-035)
- como baixar: em lote por página do calendário; o ogol às vezes devolve a página de outra edição (Bahrein, Suécia) ou "Competições": conferir o título e tentar de novo mais tarde
- amostra: jam 2008/09, 41 jogos: 41 placares e 37 datas iguais ao banco; 2011/12 (sem jogos no banco) tem os jogos no ogol
- serve a: coleta-concacaf; buscar: os jogos de 2011/12; datas para corrigir o ano; escudos. Haiti, Curaçao, T&T e Suriname não testados (CL4-035 já pede os calendários)

### RSSSF (páginas da própria coleta, lidas de novo)
- endereço: https://www.rsssf.org/tablesj/jamAA.html, tablesc/curacaoAAAA.html, tablesn/nedantAA.html, tablesh/haitiAA.html, tablest/trinAA.html, tabless/suriAA.html
- cobre: tudo o que está no banco
- como baixar: já está em data/coleta/<slug>/rsssf/
- amostra: as linhas perdidas (SUBT, W Connection, Olympic Gardens, 1976 FC Phoenix, SV Moengotapoe, De Rest, Transvaal) e as tabelas maiores que a classificação estão nas próprias páginas
- serve a: coleta-concacaf; buscar: a tabela agregada de T&T (2004-2009), a Final Table de T&T 1998 e 1999, a tabela de Curaçao 1980, as tabelas completas do Suriname 1963/64, 1973/74, 1975/76

### transfermarkt
- endereço: https://www.transfermarkt.com/wettbewerbe/nordamerika
- cobre: não testado
- como baixar: a página de lista respondeu 403/404 ao meu pedido
- amostra: nenhuma
- serve a: —; buscar: —
