# Fontes avaliadas: Campeonato Zambiano (zam-1), 16/12/2026

### Soccerway (int.soccerway.com)
- endereço: https://int.soccerway.com/zambia/super-league-2017/results/ (e 2006 a 2019, 2019-2020 a 2025-2026; 1999 a 2005 dão 404)
- cobre: ~105 a 135 jogos por temporada (o fim de cada uma), placar, data, rodada, mando; 2006 a 2025/26
- como baixar: em lote (1 página por temporada, feed embutido no formato Flashscore); revisao/ZAM1/baixar_sw.py e sw_ler.py
- amostra: 2.254 jogos casados, 2.250 placares iguais (os 4 diferentes: 2 W.O. e a final de 2019 com pênaltis, não são erro), 2.213 datas iguais
- serve a: coleta-africa; buscar: datas da rodada 38 de 2017 (ZAM1-021); 3ª fonte de data/mando; o nome "Prison Leopards" em 2025/26

### Wikipédia en, artigos de temporada
- endereço: https://en.wikipedia.org/wiki/2014_Zambia_Super_League (existem só 2014 a 2025-26; 1962 a 2013 são links vermelhos)
- cobre: tabela final (sports table), campeão, rebaixados e artilheiro da infobox
- como baixar: em lote (API action=parse, wikitexto); revisao/ZAM1/baixar_enwiki.py
- amostra: 236 linhas de tabela, 210 iguais ao pacote (as 25 diferentes: 2019 por série, 2016 e 2017 um gol, 2023/24 5º e 6º trocados, 2025/26 erro de digitação); campeões 12/12; rebaixados 7/7 edições com infobox
- serve a: coleta-africa; buscar: artilheiro (D-75) de 2014 a 2024/25

### Wikipédia en, artigo da liga (guardado pela coleta)
- endereço: https://en.wikipedia.org/wiki/Zambia_Super_League (seções History e Top goalscorers)
- cobre: campeões por clube (usados pela coleta), artilheiros de 2002 a 2008 e 2013 a 2024/25 (a coleta não usou), história (1962 vice, 2019)
- como baixar: em lote (já em data/coleta/zam-1/wikipedia/en_liga.txt)
- amostra: artilheiros 16 temporadas, iguais às listas da RSSSF (fora 2019/20 e 2020/21: clube diferente)
- serve a: coleta-africa; buscar: 2ª fonte dos artilheiros (D-75)

### zedsoccer.com
- endereço: https://zedsoccer.com/mtn-super-league-winners-complete-list-from-1962-to-2026/
- cobre: campeões de 1962 a 2025/26
- como baixar: em lote (1 página HTML)
- amostra: 65 de 65 campeões iguais
- serve a: coleta-africa; buscar: 2ª fonte de campeão

### zambianfootball.co.zm ("60 years of the Zambian football league")
- endereço: https://zambianfootball.co.zm/60-years-of-the-zambian-football-league-1962-2022/
- cobre: campeões de 1962 a 2021/22, os 13 clubes de 1962, vice de 1962, artilheiros de 1962, 1972 e 1995, nomes antigos (Bancroft North End = Konkola Blades, Nkana Red Devils = Rhokana United), 3 pontos desde 1988
- como baixar: em lote (1 página HTML); é uma das fontes que a própria RSSSF cita (zamb73)
- amostra: 61 de 61 campeões iguais
- serve a: coleta-africa; buscar: vice de 1962, identidades, artilheiros antigos

### Wikipédia en, artigos de clubes
- endereço: https://en.wikipedia.org/wiki/Kabwe_Warriors_F.C. (e NAPSA_Stars_F.C., Prison_Leopards_F.C., Green_Eagles_F.C., Nkana_F.C., Green_Buffaloes_F.C., Red_Arrows_F.C., Kafue_Celtic_F.C.)
- cobre: nomes antigos e fundação
- como baixar: jogo a jogo (1 página por clube, API extracts); revisao/ZAM1/baixar_clubes_en.py
- amostra: confirma 4 trocas de nome que a RSSSF também dá
- serve a: coleta-africa; buscar: identidade (ZAM1-D1)

### Testadas sem uso
- Soccerway, página de classificação (/standings/): montada no navegador, sem a tabela no HTML.
- transfermarkt, faz.co.zm, footballdatabase.eu: não tentadas (tempo); worldfootball e afins bloqueiam (não tentadas).
