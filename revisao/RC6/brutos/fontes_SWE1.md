# Fontes avaliadas na 1ª revisão do Sueco (`swe-1`), 16/12/2026

### transfermarkt (gesamtspielplan SE1)
- endereço: https://www.transfermarkt.com/allsvenskan/gesamtspielplan/wettbewerb/SE1/saison_id/1999
  (saison_id N = temporada N/N+1 até 1957; desde 1958, saison_id N = ano civil N+1)
- cobre: data e placar. Temporadas completas: 1924/25, 1925/26, 1927/28, 1944/45, 1955/56, 1962, 1965, 1976, 1979 e 1998
  a 2026. As outras têm de 6 a 90 jogos e misturam temporadas: não servem.
- como baixar: em lote, uma página por temporada (HTML; leitor `revisao/SWE1/tm.py`, cópia do da HUN1).
- amostra: 7.666 jogos casados, 6 placares diferentes (erro dele), nenhum mando trocado. Desempata as datas do ogol (com a
  RSSSF): 83 datas erradas no pacote. Dá as datas de 1924/25, 1925/26 e 1927/28, que o pacote não tem (396 jogos).
- serve a: coleta-europa. Buscar: as datas dessas três temporadas e a conferência das datas do ogol de 1998 a 2026.

### Wikipédia sueca, "Fotbollsallsvenskan <temporada>"
- endereço: https://sv.wikipedia.org/wiki/Fotbollsallsvenskan_1984 (temporadas antigas: "Fotbollsallsvenskan_1933/1934")
- cobre: tabela (poängtabell), matriz (resultattabell), infobox (vencedor, rebaixados "Nedflyttade", artilheiro),
  play-off de 1982 a 1990 (Dubbelmöte), Mästerskapsserien de 1991 e 1992 e notas (punições, jogos decididos fora de campo).
- como baixar: em lote, a página HTML /wiki/ (a API dá 429 com vários revisores); `pandas.read_html`, consertando os
  `colspan="10;"` quebrados.
- amostra: 75 de 100 tabelas idênticas ao pacote; as outras são nome ou casos dos achados. 219 de 219 rebaixados. Matriz:
  16.434 de 16.476 células iguais. Artilheiros: iguais, fora 1968 (17, contra 16 da RSSSF e da en).
- serve a: coleta-europa. Buscar: Mästerskapsserien (D-74), play-off de 1984 e 1989, nota da SvFF de 2004 (3-0), números
  publicados de 1943/44 e 1953/54, artilheiro de 2026.

### Wikipédia en, "List of Swedish football champions"
- endereço: https://en.wikipedia.org/wiki/List_of_Swedish_football_champions
- cobre: campeão e vice de 1896 a 2026, artilheiro (com gols) desde 1930/31, notas (1901, 1912, 1924).
- como baixar: uma página (API wikitext).
- amostra: 126 de 126 campeões e 126 de 126 vices iguais ao pacote.
- serve a: coleta-europa. Buscar: 2ª fonte de campeão, vice e artilheiro (D-75).

### Wikipédia sueca, "Svenska mästare i fotboll"
- endereço: https://sv.wikipedia.org/wiki/Svenska_m%C3%A4stare_i_fotboll
- cobre: campeão de cada ano e a história dos formatos (copa, 1926-1930 sem campeão, SM-slutspel de 1982 a 1990,
  Mästerskapsserien).
- como baixar: uma página.
- amostra: 126 de 126 campeões iguais.
- serve a: coleta-europa. Buscar: lista oficial de campeões e regras de cada época (medalhas: bronze para os dois
  perdedores das semifinais).

### football-data.co.uk (já baixado pela coleta)
- endereço: data/coleta/swe-1/football-data/SWE.csv
- cobre: data, hora e placar desde 2012.
- amostra: nas datas em que o ogol diverge (2016 a 2019), o football-data concorda com o transfermarkt e a RSSSF.
- serve a: coleta-europa. Buscar: usar a data do football-data quando ela e outra fonte desmentem o ogol.
