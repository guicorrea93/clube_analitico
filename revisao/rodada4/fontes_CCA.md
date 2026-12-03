# Fontes avaliadas — grupo CCA (usa-1, mex-1, can-1), 03/12/2026

### transfermarkt.us — calendário completo da temporada (gesamtspielplan)
- endereço: https://www.transfermarkt.us/major-league-soccer/gesamtspielplan/wettbewerb/MLS1/saison_id/2014 (MLS); https://www.transfermarkt.us/liga-mx/gesamtspielplan/wettbewerb/MEXA/saison_id/2024 (Liga MX Apertura); https://www.transfermarkt.us/canadian-premier-league/gesamtspielplan/wettbewerb/CDN1/saison_id/2023 (CPL)
- cobre: fase regular inteira (data, hora, mandante, visitante, placar); MLS desde 1996 (saison_id = ano - 1; 1996-1998 sem hora; 1996 e 1997/1998 também, o que preenche os anos sem jogos do pacote); Liga MX só Apertura/Invierno (1997 em diante; MEXA); o Clausura não respondeu por esse código; CPL desde 2020 (saison_id = ano - 1; 2019 não encontrado). Não traz playoffs.
- como baixar: em lote (uma página por temporada); HTML; data no link "datum/AAAA-MM-DD" (o .us dá a data dos EUA; o .com dá o fuso europeu e erra um dia nos jogos da noite)
- amostra: MLS 1996-2023, 12 temporadas, ~2.300 jogos: placares iguais (exceto 1996, mando invertido no banco); Liga MX 1997, 2004, 2014, 2024: 611/611 placares; CPL 2020, 2021, 2024, 2026: 364/364. Erros do transfermarkt: MLS 2005 com todas as datas um dia antes; 1999 soma o shootout ao placar; jogo suspenso fica na data original.
- serve a: coleta-concacaf; buscar: jogos da MLS 1997 e 1998 (pacote sem jogos), o NY x DC de 2004, datas de jogos remarcados, conferência de placares da Liga MX e da CPL.

### Wikipédia es — temporadas do Campeonato Mexicano
- endereço: https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_M%C3%A9xico (Historial de temporadas); https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_M%C3%A9xico_1956-57 ; https://es.wikipedia.org/wiki/Liga_Mexicana_de_Football_Amateur_Association_1909-10
- cobre: campeão e subcampeão de todas as temporadas (1902-2026); tabelas finais; matriz de resultados (sem data) em muitas temporadas profissionais; jogos com data nas temporadas amadoras com página (com The Mexican Herald da Hemeroteca da UNAM).
- como baixar: em lote pela API (action=parse&prop=wikitext); wikitexto
- amostra: campeões e vices 154/154; matrizes 1946/47-1988/89: 2.000+ placares, ~99% iguais (as diferenças são erro de cópia da Wikipédia: ela copia a RSSSF — mesma linhagem); 1902/03 e 1909/10: 18 de 20 placares e 19 de 21 datas iguais.
- serve a: coleta-concacaf; buscar: 2ª opinião de campeão/vice; jogos com data da era amadora (jornais citados).

### Wikipédia en — ASL, NASL, CSL e CPL por temporada
- endereço: https://en.wikipedia.org/wiki/1926%E2%80%9327_American_Soccer_League ; https://en.wikipedia.org/wiki/1968_North_American_Soccer_League_season ; https://en.wikipedia.org/wiki/1988_Canadian_Soccer_League_season ; https://en.wikipedia.org/wiki/2019_Canadian_Premier_League_season
- cobre: tabelas finais com V-E-D, gols e pontos (ASL 1921-33, NASL 1968-84, CSL 1987-92, CPL), playoffs com data e estádio, artilharia; lista de campeões da ASL com vice; MLS Golden Boot (https://en.wikipedia.org/wiki/MLS_Golden_Boot).
- como baixar: em lote pela API; wikitexto (as tabelas novas usam o módulo "sports table": win_X, draw_X...)
- amostra: ASL 1921/22, 1923/24, 1926/27, 1928/29, 1932/33: corrigem os erros de soma da RSSSF; CSL 1987, 1988, 1990, 1992: idem; NASL 1968: 16/17 iguais; CPL 2019: tabela geral com o York9.
- serve a: coleta-concacaf; buscar: linhas que a RSSSF tem com erro de soma, vice da ASL, datas dos playoffs da MLS, artilheiros da MLS e da CPL.

### ESPN (placar diário, guardado pela coleta)
- endereço: data/coleta/usa-1/espn/usa1_AAAA.json, data/coleta/mex-1/espn/mex1_AAAA.json (site.api.espn.com, ligas usa.1 e mex.1)
- cobre: 2002 em diante, inclusive playoffs e liguilla, com data e hora UTC.
- como baixar: em lote (já baixado pela coleta)
- amostra: usada só para medir as datas das fases finais (mesmo mando e placar): 115/369 (usa-1) e 96/465 (mex-1) diferentes no banco.
- serve a: coleta-concacaf; buscar: data dos jogos de playoffs/liguilla depois de corrigir o leitor.

### canpl.ca
- endereço: https://canpl.ca/standings/2019/fall/
- cobre: tabelas, jogos e artilharia da CPL (2019 em diante).
- como baixar: não testado a fundo (a Wikipédia cita como fonte das tabelas).
- amostra: não testada.
- serve a: coleta-concacaf; buscar: artilheiros da CPL e as 4 datas de 2026 em dúvida.
