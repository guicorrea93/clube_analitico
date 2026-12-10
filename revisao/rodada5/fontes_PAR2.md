# Fontes avaliadas — PAR2 (par-2, 10/12/2026)

### Soccerway (página de resultados da temporada, feed embutido)
- endereço: https://int.soccerway.com/paraguay/division-intermedia-2015/results/ (troque o ano)
- cobre: Intermedia 2010-2024 (2008 e 2009: 404); a página traz ~120-136 jogos por ano (o 2º turno, rodadas ~14/18-30), com placar, data/hora (unix) e rodada; 2017 tem 136 jogos (o pacote só tem as rodadas 1-9)
- como baixar: em lote, 1 página por ano; o HTML traz o feed no formato Flashscore (~AA÷id ¬AD÷hora ¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG/¬AH÷gols); leitor em revisao/PAR2/sw_ler.py, comparação em revisao/PAR2/sw_x_pacote.py
- amostra: 1.164 jogos de 2010-2019 (sem 2017) e 480 de 2021-2024 casados com o pacote; placar igual em 1.134 e 479; as diferenças que a tabela publicada decide deram razão ao Soccerway em 6 jogos (PAR2-008 a 010); datas iguais em ~95% (o resto ±1 dia ou erro do pacote, PAR2-011)
- serve a: coleta-sulamerica; buscar: placares em dúvida de 2011-2025, datas que faltam (2012 rodada 28), 2º turno de 2017; o 1º turno exigiria a página "arquivo" paginada (não testada)

### Transfermarkt (PAR2)
- endereço: https://www.transfermarkt.com/division-intermedia/gesamtspielplan/wettbewerb/PAR2/saison_id/2024 (saison_id = ano - 1)
- cobre: só 2025 e 2026 (as opções da página); 240 jogos por ano, data e hora (hora europeia: jogo da noite cai no dia seguinte)
- como baixar: em lote, 1 página por ano; HTML
- amostra: 2025: 240 de 240 placares iguais; datas iguais ou +1 dia (fuso) em 239; 1 diferente (Independiente CG x Capiatá, 23/06 x 25/06)
- serve a: coleta-sulamerica; buscar: a edição 2026 (faltando, PAR2-012) e a conferência de 2025

### RSSSF — página histórica (parahist)
- endereço: https://www.rsssf.org/tablesp/parahist.html
- cobre: 1906-1964, com blocos da Segunda División / Intermedia (campeão, às vezes vice, finais, participantes, promovidos) e da Federación Paraguaya de Deportes (rival, 1936-1950)
- como baixar: em lote, 1 página
- amostra: vices de 1915 (10 de Agosto) e 1918 (Vencedor) batem com o pacote; diverge nos campeões de 1929-1932 e 1937 (PAR2-001) e dá o finalista de 1917 (PAR2-016)
- serve a: coleta-sulamerica; buscar: notas das edições antigas (a coleta já tinha a página, mas não registrou 1937)

### RSSSF — páginas anuais 2012-2014, 2017 (tabela da Intermedia)
- endereço: https://www.rsssf.org/tablesp/para2013.html
- cobre: tabela final da Intermedia (sem jogos) em 2011-2014, 2016-2019; "Relegated", "Promoted"
- como baixar: já estão em data/coleta/par-1/rsssf/ (a coleta leu só algumas)
- amostra: 2013 = tabela da Wikipédia (16 de 16 linhas); 2017 = Wikipédia salvo o Ovetense (PAR2-013)
- serve a: coleta-sulamerica; buscar: classificação de 2013 (PAR2-004) e conferência

### Wikipédia em inglês (APF División Intermedia)
- endereço: https://en.wikipedia.org/wiki/APF_Divisi%C3%B3n_Intermedia
- cobre: campeões 1910-2026, vices 1997-2026
- como baixar: 1 página (action=raw)
- amostra: 107 de 107 campeões e 28 de 28 vices (1997-2025) iguais ao pacote; dá o campeão de 2026 (Deportivo Santaní, vice General Caballero JLM)
- serve a: coleta-sulamerica; buscar: 2026; é cópia da lista da RSSSF (mesma linhagem), não conta como 3ª opinião em 1910-1996

### Wikipédia es — fichas das temporadas (campo "descendidos")
- endereço: https://es.wikipedia.org/wiki/Divisi%C3%B3n_Intermedia_2015
- cobre: rebaixados de 1998 a 2026 (campo da ficha), ascendidos
- como baixar: já estão em data/coleta/par-2/wikipedia/es_<ano>.txt
- amostra: os rebaixados da ficha somem da par-2 e da par-1 no ano seguinte em 2000-2024 (revisao/PAR2/quedas.py); a RSSSF 2008 confirma o caso do Fernando de la Mora (rebaixamento anulado)
- serve a: coleta-sulamerica; buscar: REBAIXADOS (PAR2-002)

### Wikipédia es — páginas dos clubes
- endereço: https://es.wikipedia.org/wiki/General_Caballero_Sport_Club ; https://es.wikipedia.org/wiki/Club_12_de_Octubre_de_Santo_Domingo ; https://es.wikipedia.org/wiki/Club_Sportivo_San_Lorenzo ; https://es.wikipedia.org/wiki/Club_Fernando_de_la_Mora
- cobre: fundação, nomes antigos, bairro/cidade
- como baixar: 1 página por clube (action=raw)
- amostra: Deportivo Meilicke = General Caballero (PAR2-015); 12 de Octubre de Santo Domingo em Asunción (PAR2-017); Sportivo San Lorenzo fundado em 1930 como Tacuary Sport (o 10 de Agosto de 1914 à parte está certo); Fernando de la Mora fundado em 1925 (o título de 1930 é possível)
- serve a: coleta-sulamerica; buscar: identidade dos campeões antigos

### national-football-teams.com
- endereço: https://www.national-football-teams.com/club/9431/2015_2/Fernando_De_La_Mora_Asuncion.html
- cobre: posição final do clube por temporada (Intermedia "2. League")
- como baixar: jogo a jogo não; 1 página por clube e ano
- amostra: Fernando de la Mora 2015 = 4º (como a Wikipédia; o pacote dá 7º)
- serve a: coleta-sulamerica; buscar: 3ª opinião de posição final em ano de dúvida

### Testadas e descartadas
- transfermarkt antes de 2025: a competição PAR2 só tem 2025 e 2026.
- Soccerway 2005-2009: 404.
- Busca na web por jornais (ABC Color, Última Hora) para o River x 12 de Octubre de 2013: sem resultado direto; as próprias páginas da Wikipédia citam ABC Color por rodada (caminho para a 3ª fonte, jogo a jogo).
