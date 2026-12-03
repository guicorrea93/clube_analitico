# Fontes avaliadas — grupo AFB (rsa-1, nga-1, gha-1, cmr-1), 03/12/2026

### Transfermarkt (gesamtspielplan)
- endereço: https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/<COD>/saison_id/<ano> — SFA1 (África do Sul), NPFL (Nigéria), GHPL (Gana); saison_id = ano de início (temporada de ano civil: ano - 1, ex.: NPFL 2014 = 2013)
- cobre: data, hora, mandante, placar, visitante, rodada; África do Sul de 2008/09 em diante; Nigéria de 2013/14 (2014) em diante; Gana de 2018 em diante (2016 e 2017 com 3 jogos). Sem Camarões (códigos KAM1, CMR1, KAM não existem).
- como baixar: em lote (uma página por temporada, HTML); a ficha de cada jogo tem autores, cartões e público (jogo a jogo)
- amostra: placares 4.618 de 4.626 iguais em 18 temporadas (rsa 1.409/1.410, nga 1.887/1.892, gha 1.322/1.324); achou o ano errado de rsa 2019/20 e um mando invertido (rsa 2008/09); errou o Dreams 8-1 RTU (2023/24, a Wikipédia confirma o 8-1)
- serve a: coleta-africa; buscar: datas e rodadas de 2008/09 em diante, autores dos gols e cartões (ficha do jogo), 3ª opinião em divergência RSSSF x ogol; script revisao/AFB/tm.py

### Wikipédia en — Nigeria Premier Football League ("Champions by season", "Most titles won")
- endereço: https://en.wikipedia.org/wiki/Nigeria_Premier_Football_League
- cobre: campeão de 1972 a 2025/26, contagem de títulos, artilheiros de 1990 em diante
- como baixar: em lote (API parse, wikitext)
- amostra: 55 de 55 batem com a RSSSF; mostrou os 3 títulos que faltam no pacote (1985, 1995, 1998)
- serve a: coleta-africa; buscar: 2ª fonte do campeão (wiki_tabelas.campeoes) e artilheiros

### Wikipédia en — South African Premiership ("Previous winners, runners-up, relegated and promoted teams")
- endereço: https://en.wikipedia.org/wiki/South_African_Premiership
- cobre: campeão, vice, rebaixados e promovidos de 1996/97 a 2025/26
- como baixar: em lote (API); cuidado com rowspan (a coluna do vice se desloca: 1997/98 sai Pirates, o artigo da temporada diz Chiefs)
- amostra: campeões 30/30, vices 29/30 (o 30º é erro da lista), rebaixados 30/30
- serve a: coleta-africa; buscar: 2ª fonte do campeão, do vice e dos rebaixados da PSL

### Wikipédia fr — Championnat d'Afrique du Sud / du Ghana / du Cameroun ("Palmarès")
- endereço: https://fr.wikipedia.org/wiki/Championnat_du_Ghana_de_football (idem Cameroun, Afrique du Sud)
- cobre: campeão de cada edição; África do Sul por liga (NFL, SASL/FPL, NPSL, NSL) e artilheiro desde 1996/97
- como baixar: em lote (API)
- amostra: gha 65/65, cmr 66/66, rsa 55/55 (na linha NPSL-NSL-PSL); a tabela sul-africana de 1978-1995 tem os cabeçalhos trocados (NPSL/NSL/FPL), ler com cuidado
- serve a: coleta-africa; buscar: 2ª fonte do campeão; ligas paralelas do apartheid, se um dia entrarem

### Wikipédia en — artigos de clube (Highlands Park F.C. (1959) e (1990), Free State Stars F.C.)
- endereço: https://en.wikipedia.org/wiki/Highlands_Park_F.C._(1990)
- cobre: linhagem dos clubes, vendas de franquia, trocas de nome e de cidade
- como baixar: jogo a jogo (API extracts)
- amostra: confirmou 2 problemas de identidade (RSA1-002, RSA1-003)
- serve a: coleta-africa; buscar: identidade de clubes sul-africanos (franquias)

### RSSSF (notas das páginas por ano, já baixadas pela coleta)
- endereço: https://www.rsssf.org/tablesz/zaf89.html (e zaf90, zaf93, kam2014, ghahist)
- cobre: notas de troca de nome, compra, mudança de cidade; Upper League do Gana em 1969 e 1970
- como baixar: já em data/coleta/<slug>/rsssf/
- amostra: as notas explicam RSA1-002/003/004, CMR1-001 e GHA1-001; não são lidas pelo importar
- serve a: coleta-africa; buscar: notas depois das tabelas ("renamed", "changed name", "bought", "relocated", "Upper League")

### ogol (calendários guardados pela coleta)
- endereço: data/coleta/<slug>/ogol/*.json
- cobre: data e placar de 2005/06 (rsa), 2008/09 (nga, gha), 2005 (cmr) em diante
- como baixar: já guardado
- amostra: placares iguais à RSSSF em 99,7% (não é independente: copia a RSSSF); datas divergem muito em nga 2014 (127) e 2008/09 (28), cmr 2017 (33) e 2018 (12); em nga 2014 o Transfermarkt deu razão à RSSSF
- serve a: coleta-africa; buscar: datas quando a linha de data da RSSSF é recusada (cmr 2022 "Intermediate Half-Round")

### Descartadas / não testadas
- Wikipédia fr, páginas de temporada (Championnat du Cameroun 2003, 2016; Nigeria 2003; Ghana 2003): só tabela, sem resultados.
- footballdatabase.eu e soccerway: não testados (limite diário dividido; soccerway exige ids por temporada). Seriam a 3ª fonte para cmr e para as datas de CMR1-004.
