# Fontes avaliadas na 1ª revisão da dom-1 (16/12/2026)

### transfermarkt (gesamtspielplan)
- endereço: https://www.transfermarkt.com/liga-dominicana-de-futbol/gesamtspielplan/wettbewerb/DOM1/saison_id/<ano-1> ; liguilla: .../liga-dominicana-de-futbol-liguilla/gesamtspielplan/wettbewerb/DO1P/saison_id/<ano-1> ; playoff: .../wettbewerb/DOMP/saison_id/<ano-1>
- cobre: LDF 2015 a 2025/26 (saison_id = ano anterior; 2025 = 2025/26), fase regular e liguilla completas; playoff só 2 jogos por página; a 2019 (Apertura D1AP / Clausura D1CL) redireciona para a temporada atual. Nada antes de 2015.
- como baixar: em lote (uma página por temporada e fase); HTML; leitor revisao/DOM1/tm.py (copiado do HUN1).
- amostra: 1.014 jogos casados com o pacote, 0 placares diferentes, 12 mandos trocados (DOM1-008); datas iguais em 770 e +1 dia em 229 (fuso europeu).
- serve a: coleta-concacaf; buscar: mando dos jogos da LDF, datas onde a RSSSF tem erro de digitação.

### Wikipédia em espanhol (temporadas da LDF)
- endereço: https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol_<ano> (2025-26 com hífen); campeões: https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol
- cobre: tabelas da fase regular, da liguilla e acumulada de 2015 a 2025/26; jogos com data e estádio em 2015-2017 e 2023-2025/26; campeão, vice, placar das finais e artilheiro de todas.
- como baixar: em lote (HTML; a API dá 429); leitor revisao/DOM1/tabelas_wiki.py e comparar_eswiki.py.
- amostra: 686 jogos casados, 668 iguais (as diferenças são da Wikipédia: o transfermarkt fica com o pacote); 26 tabelas, 17 iguais (8 com erro da Wikipédia, 1 real: Moca 2019 -1).
- serve a: coleta-concacaf; buscar: artilheiros (DOM1-011), estádio para decidir mando.

### Wikipédia em espanhol (Primera División / Liga Mayor e clubes)
- endereço: https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Rep%C3%BAblica_Dominicana ; clubes: Moca_FC, Jarabacoa_FC, CBA_Santo_Domingo_F%C3%BAtbol_Club, Delfines_del_Este_FC, Club_Atl%C3%A9tico_Pantoja, Atl%C3%A9tico_Vega_Real, Club_Atl%C3%A9tico_San_Crist%C3%B3bal_(Rep%C3%BAblica_Dominicana)
- cobre: campeão e vice da Liga Mayor 2001/02-2014; títulos por clube desde 1970; fundação e história dos clubes.
- como baixar: página a página (HTML).
- amostra: 9 de 9 campeões da Liga Mayor; vices de 2007-2011/12 iguais; dá vices que a RSSSF não tem (2001/02 e 2004/05: Moca FC).
- serve a: coleta-concacaf; buscar: identidades (Jarabacoa, Bancredicard/CBA, Delfines), vices que faltam.

### Wikipédia em inglês (Liga Dominicana de Fútbol, Primera División, Don Bosco Jarabacoa FC)
- endereço: https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Republica_Dominicana ; https://en.wikipedia.org/wiki/Don_Bosco_Jarabacoa_FC ; https://en.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol
- cobre: lista de campeões desde 1970 (fraca: 1975, 1984 "Unknown", tabela de 2012/13 com nomes trocados), artilheiros de 7 temporadas da Liga Mayor, rebaixamento do Atlético San Cristóbal em 2025/26; páginas de temporada não existem (404).
- como baixar: página a página.
- amostra: lista de campeões com 4 divergências da RSSSF (1975, 1984, 1988-1990 contados como 2, 2006 Domingo Savio).
- serve a: coleta-concacaf; buscar: só como 3ª opinião (Don Bosco Jarabacoa x Jarabacoa FC; 2025/26).

### soccerway
- endereço: https://int.soccerway.com/national/dominican-republic/liga-mayor/
- cobre: nada utilizável: a página virou o app Soccerstand (JavaScript); descartada.
- serve a: —
