# Fontes avaliadas — grupo EUA (ned-1, sco-1, bel-1), 03/12/2026

### fitbastats.com (tabelas da liga escocesa)
- endereço: https://www.fitbastats.com/celtic/comphist_tables.php?opposition=0&from=<id>&to=<id>&competition=1&venue=0 (o id da temporada sai do menu "from" da página; 1920/21 = 85, 1997/98 = 15)
- cobre: tabela final da liga escocesa (todas as divisões da temporada) de 1890/91 a 2025/26, com J, V, E, D, gols, pontos e marcas de acesso/rebaixamento
- como baixar: em lote (uma página por temporada); HTML
- amostra: 129 de 129 temporadas comparadas; 119 idênticas ao banco; erros próprios em 2017/18, 1970/71 (ordena pelo saldo) e 2019/20 (ordena pelos pontos); em 1901/02 e 1903/04 a tabela não bate com os resultados do próprio site
- serve a: coleta-europa; buscar: terceira opinião nas tabelas do sco-1 e das futuras 2ª/3ª divisões escocesas (sco-2...)

### fitbastats.com (resultados por clube e temporada)
- endereço: https://www.fitbastats.com/<clube>/team_results_season.php?opposition=0&from=<id>&to=<id>&competition=1&venue=0 (clubes: celtic, rangers, hearts, hibs, aberdeen, clyde, stmirren, qofs, kilmarnock, dundee, thirdlanark e ~60 outros)
- cobre: data completa, mando, adversário e placar de cada jogo da liga desde 1890/91 (e copas); a ficha do jogo (game.php) traz mais
- como baixar: em lote por clube e temporada (uma página dá ~18-44 jogos); HTML
- amostra: 31 temporadas-clube (~1.000 jogos): placar igual em todos menos 3 dúvidas; datas completas onde o banco tem o ano "0000"; St Mirren 1924/25 tem datas duplicadas no próprio site
- serve a: coleta-europa; buscar: datas dos 674 jogos "0000" e das ~20 datas erradas (SCO1-001, SCO1-002); jogos de desempate e play-offs

### transfermarkt (gesamtspielplan, todas as rodadas da temporada)
- endereço: https://www.transfermarkt.com/eredivisie/gesamtspielplan/wettbewerb/NL1/saison_id/<ano> (BE1: jupiler-pro-league; SC1: scottish-premiership)
- cobre: NL1 completo desde 1956/57; BE1 completo desde ~1970 (1960/61 e 1966/67 parciais, nada antes de 1960); SC1 completo desde 1994/95 (1985/86 parcial); data, hora, rodada e placar; não traz os play-offs belgas nem a fase depois da divisão escocesa na página principal
- como baixar: em lote (uma página por temporada); HTML
- amostra: NL1 15 temporadas, 4.152 jogos, placar igual em 4.151 (o diferente é erro do TM); BE1 11 temporadas, 2.771 jogos, todos iguais; SC1 8 temporadas, 1.459 jogos, todos iguais; datas: 1 dia diferente em algumas temporadas (sábado x domingo)
- serve a: coleta-europa; buscar: terceira opinião de data (com o football-data) e placar

### Wikipédia en — List of Dutch football champions
- endereço: https://en.wikipedia.org/wiki/List_of_Dutch_football_champions
- cobre: campeão de 1888/89 a 2025/26 (com os não oficiais antigos) e artilheiro e gols da Eredivisie desde 1956/57
- como baixar: em lote (uma página); wikitexto pela API
- amostra: 138 campeões (134 iguais; 4 em decisão) e 69 artilheiros (gols iguais; nomes completos)
- serve a: coleta-europa; buscar: nomes completos dos artilheiros (NED1-005)

### voetbalarchieven.nl
- endereço: https://www.voetbalarchieven.nl/overzichten/overzicht-kampioenen/
- cobre: campeões nacionais e regionais de 1888/89 a 2025/26 (e campeões das 2ªs divisões desde 1957)
- como baixar: em lote (uma página); HTML. As páginas de temporada (/seizoen/1922-1923/) carregam os jogos por JavaScript: não servem por curl
- amostra: 138 campeões, iguais à Wikipédia en
- serve a: coleta-europa; buscar: NED-A (títulos antigos) e campeões do futuro ned-2

### Wikipédia en — List of Belgian football champions
- endereço: https://en.wikipedia.org/wiki/List_of_Belgian_football_champions
- cobre: campeão, vice e 3º de 1895/96 a 2025/26, com o nome de época
- como baixar: em lote (uma página); wikitexto pela API
- amostra: 123 de 123 iguais (diferem só nomes de época)
- serve a: coleta-europa; buscar: terceira opinião do pódio

### Wikipédia en — Belgian Pro League top scorers
- endereço: https://en.wikipedia.org/wiki/Belgian_Pro_League_top_scorers
- cobre: artilheiro (nome completo, clube, gols) de 1900/01 a 2025/26, inclusive antes de 1945/46
- como baixar: em lote (uma página); wikitexto pela API
- amostra: 79 temporadas comparadas, 61 iguais; 2 faltam no banco, 6 números e 4 grafias diferentes
- serve a: coleta-europa; buscar: artilheiros de antes de 1945/46, 1976/77 e 2014/15 (BEL1-005)

### Wikipédia en — List of Scottish football champions
- endereço: https://en.wikipedia.org/wiki/List_of_Scottish_football_champions
- cobre: campeão, vice e 3º de 1890/91 a 2025/26
- como baixar: em lote (uma página); wikitexto pela API
- amostra: 129 de 129 iguais
- serve a: coleta-europa; buscar: terceira opinião do pódio

### Wikipédia nl — páginas de temporada da Eredivisie
- endereço: https://nl.wikipedia.org/wiki/Eredivisie_1991/92
- cobre: infobox com campeão, artilheiro (com gols) e rebaixados ("Gedegradeerd") de cada temporada
- como baixar: em lote (uma página por temporada); wikitexto pela API
- amostra: 1 temporada (1991/92): artilheiro e rebaixados iguais ao banco
- serve a: coleta-europa; buscar: rebaixados e artilheiros, terceira opinião

### Wikipédia fr — páginas de temporada belgas
- endereço: https://fr.wikipedia.org/wiki/Championnat_de_Belgique_de_football_1935-1936
- cobre: matriz de resultados e classificação das temporadas antigas, citando o Belgian Soccer DataBase
- como baixar: em lote (uma página por temporada); wikitexto pela API
- amostra: 1 página vista (1935/36), não comparada jogo a jogo
- serve a: coleta-europa; buscar: segunda matriz para as 36 temporadas belgas de antes de 1960/61 em que a soma dos jogos não fecha com a RSSSF (pode ter a mesma linhagem da en)

### Belgian Soccer DataBase (bsdb.be)
- endereço: https://www.bsdb.be/kalenders
- cobre: calendários, resultados, artilheiros, público e árbitros da liga belga (segundo as citações da Wikipédia fr)
- como baixar: não testado; o site novo pede cadastro (login) e o endereço antigo (uitslagen_tabel.asp) dá 404
- amostra: nenhuma
- serve a: coleta-europa; buscar: datas e jogos belgas de antes de 1960/61, se o Guilherme quiser criar conta

### KNVB (historie da Eredivisie)
- endereço: https://www.knvb.nl/competities/eredivisie/historie
- cobre: campeões da Eredivisie de 1957 a 2025, "geen kampioen" em 2020; texto com Ajax 36
- como baixar: uma página; HTML
- amostra: lista inteira igual ao banco
- serve a: coleta-europa; buscar: confirmação oficial de campeão
