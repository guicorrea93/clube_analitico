# Fontes avaliadas — HUN1 (hun-1, Campeonato Húngaro), 10/12/2026

### magyarfutball.hu (tabelas finais)
- endereço: https://www.magyarfutball.hu/hu/tabellak/szezon/1936-1937 (lista da temporada; a 1ª divisão é o 1º link) e https://www.magyarfutball.hu/hu/bajnoki-vegeredmeny/85 (tabela final)
- cobre: tabela final da 1ª divisão de 1901 a 2025/26 (J, V, E, D, gols, pontos), linha vermelha = "caiu ou não jogou a divisão seguinte por outro motivo (exclusão, fusão, extinção)", notas por temporada (punições, fusões, vagas vendidas, desistências) com a fonte (Nemzeti Sport, Népsport, Futballévkönyv, adatbank.mlsz.hu). Em temporadas com fases (1945/46, 1970, 2000/01) o 1º link é só um grupo: os outros grupos têm ids próprios (1945/46: 339, 340, 341, 342; 1970: 591, 593). Não tem jogos das temporadas antigas.
- como baixar: em lote (1 página por temporada + 1 de lista); HTML; ~250 páginas
- amostra: 124 temporadas; 85 iguais ao pacote em posição, números e marca de queda; nas 39 diferentes, as notas explicaram quase tudo (ver relatório). Campeão e vice iguais nas 124.
- cuidados: a marca vermelha falha em anos de guerra e de transição (1902, 1917/18, 1938/39 Phöbus sem marca e ausente na seguinte); depois de ~250 páginas o servidor passou a recusar a conexão (10/12, WinError 10061): espaçar mais (5 s) e parar se recusar.
- serve a: coleta-europa; buscar: motivo de quem sai da 1ª divisão (NAO_REBAIXADOS), punições que a Wikipédia não tem, ordem oficial em casos especiais (1925/26 VAC).

### transfermarkt (calendário da NB I, UNG1)
- endereço: https://www.transfermarkt.com/nemzeti-bajnoksag/gesamtspielplan/wettbewerb/UNG1/saison_id/1985 (saison_id = ano de início)
- cobre: jogos com data, rodada e placar de 1980/81 a 1987/88 e 1989/90 a 2025/26 (1988/89 e 2000/01 vazios; antes de 1980 vazio); 2002/03 e 2003/04 com o grupo de rebaixamento (192 jogos)
- como baixar: em lote (1 página por temporada); HTML. Atenção: jogos sem ficha não têm a classe "ergebnis-link" (o leitor de revisao/AFC/tm.py perde 1980-1988; o de revisao/HUN1/tm.py lê o link "spielbericht")
- amostra: 10.268 jogos casados com o pacote (1980/81-2025/26): 46 placares diferentes; datas: 5.290 de 5.339 iguais. Nas temporadas em que só ele fecha as tabelas (1991/92, 1992/93, 1993/94, 1996/97) ele resolve a matriz; em 1980/81, 1984/85, 1985/86, 1990/91, 1994/95 e 1998/99 é ele que erra (não fecha). Erra também 2019/20 Mezőkövesd 3-0 FTC (dá 1-6) e põe jogos de 2013/14 em datas certas que o ogol errou.
- serve a: coleta-europa; buscar: datas de 1980/81 a 1999/00 (hoje o pacote não tem datas antes de 2000/01: preencheria ~5.000 jogos, em lote), mando trocado pelo ogol, o grupo de rebaixamento de 2001/02-2003/04, os jogos do Gázszer em 1999/00.

### Wikipédia húngara (temporadas e lista de campeões)
- endereço: https://hu.wikipedia.org/w/api.php?action=parse&page=1936%E2%80%931937-es_magyar_labdar%C3%BAg%C3%B3-bajnoks%C3%A1g_(els%C5%91_oszt%C3%A1ly)&prop=wikitext&format=json&formatversion=2 ; lista: https://hu.wikipedia.org/wiki/Magyar_labdarúgó-bajnokság_(első_osztály) (seção "Eddigi bajnokságok")
- cobre: matriz (kereszttáblázat) de cada temporada, tabela, artilharia, elenco do campeão; a lista tem campeão, vice, 3º e artilheiro (com clube e gols) de todas as temporadas
- como baixar: em lote (1 página por temporada, API); o nome da página varia o sufixo ("-es", "-as", "-os", "-ös")
- amostra: 9 temporadas (1909/10, 1912/13, 1927/28, 1936/37, 1947/48, 1952, 1967, 1975/76, 1985/86): 1.596 de 1.614 jogos iguais; resolve 4 placares em que a matriz da Wikipédia en não fecha (1936/37, 1947/48, 1952, 1967); erra em 1927/28 (10 jogos; não fecha). Lista: campeão, vice e 3º iguais nas 124; artilheiro igual em 118 de 124.
- serve a: coleta-europa; buscar: 3ª opinião nos placares que não fecham (1905, 1932/33, 1938/39, 1942/43, 1943/44, 1972/73, 1985/86), artilheiros, rebaixados dos anos sem temporada seguinte (1943/44, 1955).

### RSSSF (páginas da coleta, usadas como 3ª opinião)
- endereço: https://www.rsssf.org/tablesh/hong04.html (temporada) ; https://www.rsssf.org/tablesh/hongtops.html (artilheiros)
- cobre: o "Relegation Playoff" de 2001/02 a 2003/04 (que a coleta não trouxe), notas de fusão (Balaton FC + DVTK em 2004), datas por rodada
- amostra: confirmou o transfermarkt em 9 mandos trocados do ogol e em 3 de 4 datas; a lista de artilheiros erra 2007/08 (Urbán 11; certo Waltner 18).
- serve a: coleta-europa; buscar: grupos de rebaixamento 2001/02-2003/04.

### adatbank.mlsz.hu (federação)
- endereço: https://adatbank.mlsz.hu/league/61/0/27254/33.html (citado pelo magyarfutball em 2023/24)
- cobre: temporadas recentes, oficial
- amostra: não testada (o magyarfutball já cita a tabela dela)
- serve a: coleta-europa; buscar: casos de tribunal recentes (2023/24 já resolvido por 3 fontes).
