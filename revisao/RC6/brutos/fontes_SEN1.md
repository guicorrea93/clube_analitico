# Fontes avaliadas na 1ª revisão da `sen-1` (16/12/2026)

### Soccerway (Flashscore)
- endereço: https://www.soccerway.com/senegal/ligue-1-2013-2014/results/ (arquivo: https://www.soccerway.com/senegal/ligue-1/archive/)
- cobre: o fim de cada temporada (~105 jogos) de 2010-2011 a 2025-2026 (rótulos de duas metades: "2012-2013" = 2013, "2020-2021" = 2021); data e placar; "winners" no arquivo
- como baixar: em lote, uma página por temporada (feed embutido ~AA÷); revisao/SEN1/baixar_sw.py e sw_ler.py
- amostra: 1.677 jogos casados, 1.669 placares e 1.654 datas iguais (revisao/SEN1/sw_x_pacote.txt); confirma os jogos do ogol de 2010/11 e 2011/12 (106 e 108 de 108)
- serve a: coleta-africa; buscar: 3ª opinião de placar e mando de 2010/11 em diante (o "winner" de 2014/15 ignora o confronto direto)

### Wikipédia fr (artigo da liga e artigos de temporada)
- endereço: https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football ; ...football_1996 etc.
- cobre: palmarès 1960-2026; "Meilleurs buteurs" 2008-09 a 2025-26; tabelas de 38 temporadas; "Tableau d'honneur" com campeão, promovidos e rebaixados
- como baixar: em lote (API de wikitexto); a coleta já guarda as temporadas em data/coleta/sen-1/wikipedia/
- amostra: campeões 62 de 62; rebaixados iguais em 29 temporadas, mais 4 "aucun" que conferem; diferem 1996 e 1988/89 (achados); 1981, 2016/17 e 2017/18 sem dado na fr; tabelas 335 de 600 linhas iguais (as outras são tabelas de grupo contra a final combinada, ou erros da própria fr)
- serve a: coleta-africa; buscar: rebaixados ("relégué"), artilheiros, histórico dos clubes (fusões e trocas de nome)

### Wikipédia fr (artigos de clubes)
- endereço: https://fr.wikipedia.org/wiki/Association_sportive_de_Pikine (e Sonacos, Jaraaf, US Ouakam, La Linguère, Thiès FC, Mbour Petite-Côte FC, Niayes FC, CSS)
- cobre: fundação, fusões e trocas de nome
- como baixar: um artigo por clube (API); revisao/SEN1/baixar_wiki.py e wiki_ler.py
- amostra: 23 artigos; deram as provas das SEN1-D2 a D4 e da SEN1-026
- serve a: coleta-africa; buscar: identidade de clubes

### transfermarkt (lista de campeões)
- endereço: https://www.transfermarkt.com/senegal-premier-league/erfolge/wettbewerb/SEN1 (liga: /ligue-1/startseite/wettbewerb/SEN1)
- cobre: campeões 1960 e 1968-2026 (sem 1964, 1966, 1967; com 1962 US Rail); os jogos (gesamtspielplan) só da temporada atual
- como baixar: uma página
- amostra: 59 de 62 campeões iguais (os outros 3 ele não tem)
- serve a: coleta-africa; buscar: 3ª fonte de campeões; separa SEIB e Sonacos

### Testadas sem uso
- ogol: é fonte da coleta (não serve de independente); confirma o mando de 2013 (SEN1-009).
- footballdatabase.eu: não testada (limite de páginas).
