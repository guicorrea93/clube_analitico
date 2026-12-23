# Campeonato Etíope (1ª divisão) — coleta de dados

Gerado por `python coleta/eth-1/importar.py`. Pacote em `data/coleta/eth-1/pacote/`.

**Edições:** 80, de 1944 a 2025/26, como a lista de campeões da RSSSF (`ethichamp.html`, "Number of Titles (79; ...)") e as Wikipédias en, fr e pt: 79 com campeão e a 2019/20 sem campeão (anulada pela Covid-19). Temporadas: ano civil de 1944 a 1997 (o National Championship, os playoffs entre os campeões regionais) e duas metades de 1997/98 a 2025/26 (a National League e a Premier League); o 1997 e o 1997/98 são edições diferentes. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** começa em 1944; as ligas regionais da ocupação italiana (1938/39 e 1939/40) e o campeonato de Shoa ficam de fora; os clubes de Asmara e da Eritreia têm país Eritreia (ERI); 2019/20 entra sem campeão, com a tabela da interrupção e os jogos; 1991, 1992 e 2006/07 (abandonadas, título dado pela federação) entram com o campeão; 2007/08 com a tabela final de 25 clubes (só com o saldo) e os poucos jogos, como incompleta; 2005/06 com os jogos reportados e o topo da tabela final como classificação parcial; rótulos como as páginas da RSSSF; o play-off de acesso e rebaixamento de 2020/21 fica de fora; o St. George e o "Brewery" (1985, 1986 e 1990) são o mesmo clube.

**Fora do pacote:** 1938/39 e 1939/40 (ligas regionais italianas), 1945 a 1947 (sem competição), o campeonato de Shoa, as ligas regionais das páginas (Addis Abeba, Asmara, Tigré...), o play-off de acesso e rebaixamento de 2020/21, a 2026/27 (em andamento), as copas, a Supercopa, a Copa da Cidade de Addis Abeba e a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1944 a 1997 só alguns jogos soltos, duas tabelas e duas classificações incompletas; a temporada inteira de 1997/98 em diante, menos 2000/01, 2004/05, 2005/06 e 2007/08, incompletas, e 2010/11 e 2011/12, só com a tabela); ogol (Campeonato da Etiópia: os jogos de 2015/16 a 2018/19 e de 2020/21 a 2025/26 e as finais de 1953 e 1997, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão; os artilheiros do en e do pt; as tabelas dos artigos de temporada em inglês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Os clubes de Asmara e da Eritreia (Asmara Brewery, Embassoyra, Tele SC e Key Baher) levam o país ERI. Regras em `coleta/eth-1/clubes_eth.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993, 3 de 1994 em diante). Jogo com só o vencedor conhecido ("bt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1944 | 2 | 1 (1) | 0 | 0 | 0 / 0 | BMME | jogos incompletos (só os resultados que a página traz) |
| 1948 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 1949 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1950 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1951 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1952 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1953 | 2 | 1 (1) | 7 | 0 | 0 / 0 | Mekelakeya | jogos incompletos (só os resultados que a página traz) |
| 1954 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1955 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Asmara Brewery | sem jogos (só o campeão) |
| 1956 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1957 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Asmara Brewery | sem jogos (só o campeão) |
| 1958 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Embassoyra | sem jogos (só o campeão) |
| 1959 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tele SC | sem jogos (só o campeão) |
| 1960 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cotton de Dire Dawa | sem jogos (só o campeão) |
| 1961 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Ethio-Cement | sem jogos (só o campeão) |
| 1962 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cotton de Dire Dawa | sem jogos (só o campeão) |
| 1963 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cotton de Dire Dawa | sem jogos (só o campeão) |
| 1964 | 4 | 5 (5) | 22 | 0 | 0 / 0 | Ethio-Cement | jogos incompletos (só os resultados que a página traz) |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cotton de Dire Dawa | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tele SC | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tele SC | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1972 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Asmara Brewery | sem jogos (só a classificação incompleta) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Asmara Brewery | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Embassoyra | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dire Dawa Railway | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Ogaden Anbassa | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Omedla | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tegl Fre | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Ermejachen | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cotton de Dire Dawa | sem jogos (só o campeão) |
| 1984 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só a tabela final) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mekelakeya | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1993 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Ethio Electric | sem jogos (só o campeão) |
| 1994 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só a classificação incompleta) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só o campeão) |
| 1996 | 4 | 2 (2) | 4 | 3 | 0 / 0 | Saint George | jogos incompletos (só os resultados que a página traz) |
| 1997 | 4 | 3 (3) | 4 | 0 | 0 / 0 | Ethiopian Coffee | jogos incompletos (só os resultados que a página traz) |
| 1997/98 | 8 | 56 (56) | 188 | 0 | 1 / 0 | Ethio Electric | pontos corridos |
| 1998/99 | 10 | 90 (90) | 248 | 0 | 1 / 0 | Saint George | pontos corridos |
| 1999/00 | 12 | 132 (132) | 378 | 0 | 0 / 1 | Saint George | pontos corridos |
| 2000/01 | 14 | 151 (151) | 412 | 0 | 0 / 0 | Ethio Electric | jogos incompletos (a página traz 151 dos 182) |
| 2001/02 | 14 | 182 (182) | 446 | 0 | 0 / 1 | Saint George | pontos corridos |
| 2002/03 | 14 | 181 (181) | 458 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2003/04 | 14 | 182 (182) | 445 | 0 | 1 / 0 | Hawassa City | pontos corridos |
| 2004/05 | 14 | 182 (182) | 424 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2005/06 | 2 | 123 (123) | 259 | 3 | 0 / 0 | Saint George | jogos incompletos (só os resultados reportados) |
| 2006/07 | 16 | 146 (145) | 301 | 0 | 0 / 1 | Hawassa City | pontos corridos |
| 2007/08 | 25 | 18 (18) | 45 | 0 | 0 / 0 | Saint George | jogos incompletos (a página traz só uns poucos resultados) |
| 2008/09 | 16 | 241 (241) | 515 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2009/10 | 18 | 306 (306) | 662 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2010/11 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Ethiopian Coffee | sem jogos (só a tabela final) |
| 2011/12 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Saint George | sem jogos (só a tabela final) |
| 2012/13 | 14 | 182 (182) | 417 | 0 | 1 / 0 | Dedebit | pontos corridos |
| 2013/14 | 14 | 182 (182) | 363 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2014/15 | 14 | 182 (182) | 385 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2015/16 | 14 | 182 (182) | 363 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2016/17 | 16 | 240 (240) | 442 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2017/18 | 16 | 242 (242) | 447 | 0 | 1 / 0 | Jimma Aba Jifar | pontos corridos |
| 2018/19 | 16 | 242 (242) | 524 | 0 | 1 / 0 | Mekelle 70 Enderta | pontos corridos |
| 2019/20 | 16 | 136 (136) | 316 | 0 | 1 / 0 | — | temporada não terminada |
| 2020/21 | 13 | 156 (156) | 371 | 0 | 1 / 0 | Fasil Kenema | pontos corridos |
| 2021/22 | 16 | 240 (240) | 513 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2022/23 | 16 | 242 (242) | 586 | 0 | 1 / 0 | Saint George | pontos corridos |
| 2023/24 | 16 | 240 (240) | 554 | 0 | 1 / 0 | Commercial Bank of Ethiopia | pontos corridos |
| 2024/25 | 19 | 325 (325) | 584 | 0 | 1 / 0 | Ethiopia Medhin | pontos corridos |
| 2025/26 | 20 | 382 (382) | 673 | 0 | 1 / 0 | Sidama Coffee | pontos corridos |

## Conferência e correções, edição a edição

### 1944

- jogos incompletos (só os resultados que a página traz)
- o primeiro campeonato, em Addis Abeba, com 5 clubes das comunidades da capital (St. George, BMME, Fortitudo, Ararat e Olympiakos); a página só traz a final, sem o placar ("BMME bt Fortitudo")
- W.O./pontos para o mandante — BMME Fortitudo de Addis Abeba (s/d): bt

### 1948

- a página ("Ethiopia 1947/48") só traz os 3 participantes (St. George, Mechal e Key Baher) e o campeão; o Key Baher era de Asmara (a NB da lista da RSSSF, por um artigo do Ethiopian Herald de 1965)

### 1949

- sem ocorrências

### 1950

- sem ocorrências

### 1951

- sem ocorrências

### 1952

- sem ocorrências

### 1953

- jogos incompletos (só os resultados que a página traz)
- o primeiro campeonato entre as províncias, com os clubes de Hararghe e da Eritreia pela primeira vez; a página só traz a final
- ogol: 1 jogos casados (edição 93984 do ogol, 1 jogos)

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1956

- sem ocorrências

### 1957

- sem ocorrências

### 1958

- sem ocorrências

### 1959

- sem ocorrências

### 1960

- sem ocorrências

### 1961

- sem ocorrências

### 1962

- sem ocorrências

### 1963

- sem ocorrências

### 1964

- jogos incompletos (só os resultados que a página traz)
- mini-liga dos 4 campeões regionais; o jogo Tele x Gessete não tem resultado ("result not found"); o Ethio-Cement campeão pelo saldo ("won the championship on goal average")

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- sem ocorrências

### 1971

- sem ocorrências

### 1972

- a página só traz a tabela final, com o saldo e sem os gols pró e contra

### 1973

- sem ocorrências

### 1974

- sem ocorrências

### 1975

- sem ocorrências

### 1976

- sem ocorrências

### 1977

- sem ocorrências

### 1978

- sem ocorrências

### 1979

- sem ocorrências

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- sem ocorrências

### 1984

- a página só traz a tabela (10 clubes com 17 jogos cada; "total goal difference -5"), sem os jogos; o Ground Forces é o Mechal

### 1985

- a página só traz o campeão (e ligas regionais, que ficam de fora)

### 1986

- sem ocorrências

### 1987

- sem ocorrências

### 1988

- a página só traz o campeão (e ligas regionais, que ficam de fora)

### 1989

- a página só traz o campeão (e ligas regionais, que ficam de fora)

### 1990

- sem ocorrências

### 1991

- campeonato abandonado; o título foi dado ao líder, o St. George (a nota da lista da RSSSF); sem página de temporada

### 1992

- campeonato abandonado; o título foi dado ao líder, o St. George (a nota da lista da RSSSF); sem página de temporada

### 1993

- sem ocorrências

### 1994

- a página só traz a ordem da "National Super League" e os pontos do 1º, do 2º, do 3º e do 7º (o 4º e o 5º sem posição)

### 1995

- sem ocorrências

### 1996

- Final: os autores dos gols vêm com o minuto e o apóstrofo ("Getnet Motbainor 18' 24'"); a linha foi ajustada para ser lida (ver CONSERTA_TEXTO).
- jogos incompletos (só os resultados que a página traz)
- a página só traz a final e o jogo do 3º lugar da "Super League Championship Cup"; a liga da Região 14 (Addis Abeba) é regional e fica de fora

### 1997

- jogos incompletos (só os resultados que a página traz)
- a página só traz as semifinais e a final do playoff
- ogol: 1 jogos casados (edição 93983 do ogol, 1 jogos)
- W.O./pontos para o mandante — Wolayta Toussa Amhara Development Association (s/d): bt

### 1997/98

- a primeira National League (antes o título saía dos playoffs entre os campeões regionais)

### 1998/99

- sem ocorrências

### 1999/00

- A tabela publicada não fecha consigo mesma (381 gols pró e 383 contra; a soma dos jogos dá 378): as cinco linhas que não fecham com os jogos (Ethiopian Coffee com 2 gols pró a mais; Dire Dawa Railway, Trans Ethiopia e Dire Dawa Textiles com 1 ou 2 gols contra a mais; Adama City com 1 gol pró a mais) não têm terceira fonte (não há artigo da temporada na Wikipédia nem jogos no ogol); os placares ficam como a RSSSF os dá.
- tabela publicada x jogos — ethi00:16: Ethiopian Coffee tabela [22, 10, 8, 4, 40, 24] jogos [22, 10, 8, 4, 38, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ethi00:16: Dire Dawa Railway tabela [22, 9, 5, 8, 27, 35] jogos [22, 9, 5, 8, 27, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ethi00:16: Trans Ethiopia tabela [22, 7, 5, 10, 23, 34] jogos [22, 7, 5, 10, 23, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ethi00:16: Adama City tabela [22, 5, 8, 9, 28, 38] jogos [22, 5, 8, 9, 27, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ethi00:16: Dire Dawa Textiles tabela [22, 4, 2, 16, 28, 53] jogos [22, 4, 2, 16, 28, 51] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: Ethiopian Coffee 2-1 Trans Ethiopia (1999-12-26, ethi00:82); com 4-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Trans Ethiopia 1-3 Ethiopian Coffee (2000-06-06, ethi00:191); com 1-5 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Ethiopian Coffee 3-0 Dire Dawa Textiles (2000-01-16, ethi00:113); com 5-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Dire Dawa Textiles 0-1 Ethiopian Coffee (2000-06-13, ethi00:226); com 0-3 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- W.O./pontos para o mandante — Hawassa City Adama City (s/d): bt; inferred
- W.O./pontos para o visitante — Dire Dawa Railway Trans Ethiopia (s/d): lt; inferred
- W.O./pontos para o mandante — Adama City Dire Dawa Textiles (s/d): bt; inferred

### 2000/01

- jogos incompletos (a página traz 151 dos 182)
- a tabela final da página tem erros ("6 more wins than losses (!), 2 more goals conceded than scored"; a linha do Wonji Sugar, 7 vitórias, 6 empates e 10 derrotas, soma 23 jogos e não 26): é a classificação, como a página a traz
- tabela ethi01:16 fora da conferência: pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página
- tabela ethi01:29 fora da conferência: pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página
- tabela ethi01:309 fora da conferência: pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página
- tabela ethi01:322 fora da conferência: pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página

### 2001/02

- Divergência que fica (sem terceira fonte): o Muger Cement tem na tabela 1 gol pró a menos e 1 contra a mais que nos jogos, e o Ethiopia Medhin o contrário; nenhum dos dois jogos entre eles (3-3 e 1-0 para o Muger) explica a diferença sem mudar o resultado.
- tabela publicada x jogos — ethi02:16: Muger Cement tabela [26, 10, 5, 11, 30, 38] jogos [26, 10, 5, 11, 31, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ethi02:16: Ethiopia Medhin tabela [26, 8, 7, 11, 28, 35] jogos [26, 8, 7, 11, 27, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- W.O./pontos para o mandante — Trans Ethiopia Hawassa City (s/d): bt
- W.O./pontos para o visitante — Dire Dawa Railway Ethiopian Coffee (s/d): lt; by 1 goal?
- W.O./pontos para o mandante — Ethiopia Medhin Wonji Sugar (s/d): bt; by 1 goal?
- W.O./pontos para o mandante — Dire Dawa Railway Arba Minch City (s/d): bt; by 6 goals?
- W.O./pontos para o visitante — Nyala Muger Cement (s/d): lt; by 1 goal?
- W.O./pontos para o mandante — Hawassa City Commercial Bank of Ethiopia (s/d): bt; by 1 goal?
- W.O./pontos para o visitante — Commercial Bank of Ethiopia Saint George (2002-04-28): lt
- W.O./pontos para o visitante — Trans Ethiopia Ethiopia Medhin (2002-04-28): lt
- W.O./pontos para o mandante — Hawassa City Nyala (2002-04-28): bt
- W.O./pontos para o mandante — Muger Cement Dire Dawa Railway (2002-04-28): bt
- W.O./pontos para o visitante — Wonji Sugar Adama City (2002-04-28): lt

### 2002/03

- W.O./pontos para o visitante — Commercial Bank of Ethiopia Ethio Electric (2003-04-23): lt; reported 0-0
- W.O./pontos para o visitante — Adama City Hawassa City (2003-04-23): lt; reported 2-2

### 2003/04

- sem ocorrências

### 2004/05

- A pesquisa dava a temporada como incompleta; a página traz os 182 jogos, e a soma fecha com a tabela final.
- decidido fora de campo — Arba Minch City Wonji Sugar (2005-06-18): awarded 0-2, Arba Minch dns

### 2005/06

- jogos incompletos (só os resultados reportados)
- a RSSSF só traz os resultados reportados, tabelas intermediárias (uma da federação, com erro) e o topo da tabela final (St. George 56, Ethiopian Coffee 52); rebaixados o Wonji Sugar e o Air Force
- tabela ethi06:59 fora da conferência: tabela depois da 5ª rodada ("Table:" logo depois da rodada 5): não é a final
- decidido fora de campo — Saint George Wonji Sugar (2006-01-11): awarded 2-0, Wonji dns
- abandonado/suspenso, sem valer — Saint George Ethiopian Coffee (2006-01-29): abandoned at 0-0 in 36' due to crowd trouble
- não jogado — Saint George Ethiopian Coffee (2006-02-26): Coffee dns; jogo repetido (o primeiro foi suspenso)

### 2006/07

- O jogo Air Force 7-0 Metahara Sugar (de junho, sem dia) vem depois da tabela da interrupção, que conta 18 jogos dos dois clubes: por isso as linhas do Air Force e do Metehara Sugar não fecham (19 jogos na soma). A classificação é a tabela da interrupção; o jogo fica no pacote.
- O "[tba]" de 6/2 é a data a definir do jogo Trans Ethiopia x Awassa City (sem resultado), e não o autor do gol do St. George 2-1 Defence de cima (ver CONSERTA_TEXTO).
- campeonato abandonado em junho, depois do boicote da maioria dos clubes (todos os grandes de Addis Abeba); a federação deu o título ao Awassa City; a classificação é a tabela da interrupção
- tabela publicada x jogos — ethi07:261: Metehara Sugar tabela [18, 7, 5, 6, 23, 20] jogos [19, 7, 5, 7, 23, 27] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — ethi07:261: Air Force de Debre Zeit tabela [18, 4, 4, 10, 18, 23] jogos [19, 5, 4, 10, 25, 23] — sobram 1 jogo(s) do clube na fonte dos jogos
- corrigido — Air Force de Debre Zeit x Metehara Sugar (None): jogo de junho sem dia ("[Jun ?]"); ficava com a data de 20/05 dos jogos de cima

### 2007/08

- jogos incompletos (a página traz só uns poucos resultados)
- cisão: 11 dos 16 clubes romperam com a federação; uma liga oficial de 14 clubes começou em dezembro de 2007 e os 11 foram readmitidos em fevereiro de 2008, num total de 25; a tabela final traz os 25 com 24 jogos cada e só o saldo; os 14 primeiros ficaram na Premier League

### 2008/09

- decidido fora de campo — Dire Dawa City Harar Beer (2009-01-21): awarded 0-3, originally 0-0
- abandonado/suspenso, sem valer — Nyala Hawassa City (2009-04-11): abandoned at 4-0 due to rain

### 2009/10

- A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 2 linhas (Sidama Coffee e Harar Beer com 33 jogos, um a menos); a da RSSSF fecha com a soma dos jogos e fica.
- W.O./pontos para o mandante — Harar Beer Sidama Coffee (s/d): bt; by 1 goal

### 2010/11

- A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 6 linhas (Mekelakeya, Adama City, Harar Beer, Trans Ethiopia, Nyala e Fincha Sugar: 1 ou 2 gols, ou um empate no lugar de uma vitória ou derrota); sem os jogos, fica a tabela da RSSSF.
- a página só traz a tabela final, sem os jogos; o Banks passou a se chamar CBE SA em dezembro de 2010

### 2011/12

- A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 10 das 14 linhas (gols e, em 5 clubes, vitórias, empates ou derrotas); sem os jogos, fica a tabela da RSSSF, cujos pontos fecham com as vitórias e os empates de cada linha.
- a página só traz a tabela final, sem os jogos

### 2012/13

- A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 6 linhas (1 ou 2 gols; o Ethiopia Medhin com 27 jogos); a da RSSSF fecha com a soma dos jogos e fica.

### 2013/14

- A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 1 linhas (o Commercial Bank of Ethiopia com 16 gols pró e 23 contra; a RSSSF: 27 e 25); a da RSSSF fecha com a soma dos jogos e fica.

### 2014/15

- sem ocorrências

### 2015/16

- ogol: 182 jogos casados (edição 98266 do ogol, 182 jogos)
- decidido fora de campo — Ethiopian Coffee Hawassa City (2016-06-10): awarded 0-3; abandoned at half-time due to crowd trouble

### 2016/17

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Dedebit x Ethiopian Coffee e Ethiopian Coffee x Ethio Electric); fica o mando da RSSSF.
- O ogol chama o Jimma Aba Coffee (o Jimma Aba Bunna, promovido em 2015/16) de "Jimma Aba Jifar", com o código 229511, o do Jimma Aba Jifar de 2017/18 em diante (o Jimma City, promovido no fim de 2016/17 e renomeado depois do acesso): os 30 jogos dele foram casados pela regra de clubes_eth.py.
- Commercial Bank of Ethiopia x Dire Dawa City: a RSSSF dá 0-0 e o ogol 1-1; a soma dos jogos da RSSSF fecha com a tabela dela, e fica o 0-0.
- ogol: 238 jogos casados (edição 125931 do ogol, 240 jogos)
- placar diferente no ogol — Commercial Bank of Ethiopia x Dire Dawa City (2017-04-02): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- decidido fora de campo — Arba Minch City Welayta Dicha (2017-06-16): awarded 0-3; originally 0-1

### 2017/18

- O ogol dá a data marcada da rodada, e não a do jogo adiado ou antecipado, em 53 jogos (as "datas diferentes" abaixo, de 4 dias a alguns meses): fica a data da RSSSF.
- ogol: 240 jogos casados (edição 125367 do ogol, 240 jogos)
- data diferente no ogol — Dedebit x Jimma Aba Jifar: RSSSF 2018-01-31, ogol 2018-01-27; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Arba Minch City: RSSSF 2018-04-16, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Welwalo Adigrat University: RSSSF 2018-04-16, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Mekelle 70 Enderta x Woldia SC: RSSSF 2018-04-17, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Sidama Coffee x Jimma Aba Jifar: RSSSF 2018-04-17, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Hawassa City x Adama City: RSSSF 2018-04-17, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Fasil Kenema x Dedebit: RSSSF 2018-04-17, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Dedebit x Mekelle 70 Enderta: RSSSF 2018-04-21, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Woldia SC x Sidama Coffee: RSSSF 2018-04-22, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Hawassa City x Mekelakeya: RSSSF 2018-04-22, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Adama City x Dire Dawa City: RSSSF 2018-04-22, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Ethio Electric: RSSSF 2018-04-22, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Fasil Kenema: RSSSF 2018-04-22, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Saint George x Ethiopian Coffee: RSSSF 2018-04-23, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Fasil Kenema x Adama City: RSSSF 2018-04-27, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Sidama Coffee x Dedebit: RSSSF 2018-04-28, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Dire Dawa City x Hawassa City: RSSSF 2018-04-28, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Ethio Electric x Woldia SC: RSSSF 2018-04-28, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Mekelle 70 Enderta x Welayta Dicha: RSSSF 2018-04-29, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Jimma Aba Jifar: RSSSF 2018-04-29, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Welwalo Adigrat University: RSSSF 2018-04-30, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Arba Minch City x Saint George: RSSSF 2018-04-30, ogol 2018-05-05; fica a da RSSSF
- data diferente no ogol — Saint George x Welwalo Adigrat University: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Dire Dawa City x Mekelakeya: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Hawassa City x Fasil Kenema: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Adama City x Mekelle 70 Enderta: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Sidama Coffee: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Woldia SC x Ethiopian Coffee: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Arba Minch City: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Dedebit x Ethio Electric: RSSSF 2018-05-23, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Sidama Coffee: RSSSF 2017-11-23, ogol 2017-11-04; fica a da RSSSF
- data diferente no ogol — Saint George x Dire Dawa City: RSSSF 2018-02-01, ogol 2017-11-04; fica a da RSSSF
- data diferente no ogol — Ethio Electric x Ethiopian Coffee: RSSSF 2017-12-27, ogol 2017-11-11; fica a da RSSSF
- data diferente no ogol — Fasil Kenema x Saint George: RSSSF 2018-01-17, ogol 2017-11-11; fica a da RSSSF
- data diferente no ogol — Woldia SC x Mekelle 70 Enderta: RSSSF 2018-01-17, ogol 2017-12-02; fica a da RSSSF
- data diferente no ogol — Woldia SC x Ethio Electric: RSSSF 2018-02-24, ogol 2017-12-16; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Hawassa City: RSSSF 2018-02-17, ogol 2018-01-20; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Mekelle 70 Enderta: RSSSF 2018-02-18, ogol 2018-01-20; fica a da RSSSF
- data diferente no ogol — Ethio Electric x Dire Dawa City: RSSSF 2018-02-19, ogol 2018-01-20; fica a da RSSSF
- data diferente no ogol — Saint George x Dedebit: RSSSF 2018-02-25, ogol 2018-01-20; fica a da RSSSF
- data diferente no ogol — Woldia SC x Mekelakeya: RSSSF 2018-03-01, ogol 2018-01-27; fica a da RSSSF
- data diferente no ogol — Saint George x Adama City: RSSSF 2018-02-15, ogol 2018-02-03; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Welayta Dicha: RSSSF 2018-02-27, ogol 2018-02-03; fica a da RSSSF
- data diferente no ogol — Woldia SC x Dedebit: RSSSF 2018-03-05, ogol 2018-02-03; fica a da RSSSF
- data diferente no ogol — Hawassa City x Saint George: RSSSF 2018-03-01, ogol 2018-02-10; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Woldia SC: RSSSF 2018-03-11, ogol 2018-02-10; fica a da RSSSF
- data diferente no ogol — Adama City x Welayta Dicha: RSSSF 2018-05-14, ogol 2018-04-07; fica a da RSSSF
- data diferente no ogol — Mekelle 70 Enderta x Saint George: RSSSF 2018-05-18, ogol 2018-04-07; fica a da RSSSF
- data diferente no ogol — Ethio Electric x Saint George: RSSSF 2018-05-14, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Dire Dawa City x Welayta Dicha: RSSSF 2018-05-18, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — Dedebit x Arba Minch City: RSSSF 2018-06-25, ogol 2018-06-02; fica a da RSSSF
- data diferente no ogol — Hawassa City x Ethiopian Coffee: RSSSF 2018-06-27, ogol 2018-06-16; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Welwalo Adigrat University: RSSSF 2018-06-27, ogol 2018-06-16; fica a da RSSSF
- abandonado/suspenso, sem valer — Welwalo Adigrat University Mekelle 70 Enderta (2018-03-29): abandoned at 1-0 at half-time due to crowd trouble
- decidido fora de campo — Ethiopian Coffee Ethio Electric (2018-03-30): awarded 3-0, originally 1-0
- decidido fora de campo — Woldia SC Fasil Kenema (2018-04-11): awarded 0-3; abandoned at 1-2 in 90' due to crowd trouble
- decidido fora de campo — Mekelakeya Welwalo Adigrat University (2018-04-30): awarded 3-0; abandoned at 2-1 in 84' after players Welwalo attacked referee
- decidido fora de campo — Sidama Coffee Adama City (2018-05-28): awarded 0-3; originally 1-0, Sidama fielded suspended player
- abandonado/suspenso, sem valer — Welwalo Adigrat University Dire Dawa City (2018-07-14): abandoned at 0-0 in 63' due to rain

### 2018/19

- O ogol dá a data marcada da rodada, e não a do jogo adiado ou antecipado, em 36 jogos (as "datas diferentes" abaixo, de 4 dias a alguns meses): fica a data da RSSSF.
- ogol: 240 jogos casados (edição 141451 do ogol, 240 jogos)
- data diferente no ogol — Midre Genet Shire x Welayta Dicha: RSSSF 2018-11-04, ogol 2018-10-27; fica a da RSSSF
- data diferente no ogol — Southern Police de Hawassa x Mekelakeya: RSSSF 2018-11-04, ogol 2018-10-27; fica a da RSSSF
- data diferente no ogol — Saint George x Bahir Dar City: RSSSF 2018-11-04, ogol 2018-10-27; fica a da RSSSF
- data diferente no ogol — Hawassa City x Saint George: RSSSF 2019-04-25, ogol 2019-04-19; fica a da RSSSF
- data diferente no ogol — Southern Police de Hawassa x Welayta Dicha: RSSSF 2019-04-25, ogol 2019-04-19; fica a da RSSSF
- data diferente no ogol — Adama City x Fasil Kenema: RSSSF 2019-06-29, ogol 2019-06-22; fica a da RSSSF
- data diferente no ogol — Mekelle 70 Enderta x Southern Police de Hawassa: RSSSF 2019-06-29, ogol 2019-06-22; fica a da RSSSF
- data diferente no ogol — Sidama Coffee x Dire Dawa City: RSSSF 2019-06-29, ogol 2019-06-22; fica a da RSSSF
- data diferente no ogol — Saint George x Welwalo Adigrat University: RSSSF 2019-06-29, ogol 2019-06-22; fica a da RSSSF
- data diferente no ogol — Dire Dawa City x Southern Police de Hawassa: RSSSF 2018-12-26, ogol 2018-11-03; fica a da RSSSF
- data diferente no ogol — Adama City x Saint George: RSSSF 2019-02-06, ogol 2018-11-03; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Sidama Coffee: RSSSF 2019-02-06, ogol 2018-11-03; fica a da RSSSF
- data diferente no ogol — Bahir Dar City x Midre Genet Shire: RSSSF 2019-02-07, ogol 2018-11-03; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Mekelakeya: RSSSF 2019-02-21, ogol 2018-11-03; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Welwalo Adigrat University: RSSSF 2018-12-26, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Saint George x Jimma Aba Jifar: RSSSF 2018-12-27, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Mekelle 70 Enderta x Fasil Kenema: RSSSF 2019-02-07, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Dire Dawa City: RSSSF 2019-02-17, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Dedebit x Mekelakeya: RSSSF 2019-02-06, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Dire Dawa City: RSSSF 2019-02-07, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Mekelle 70 Enderta x Bahir Dar City: RSSSF 2019-02-17, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Dedebit: RSSSF 2019-02-16, ogol 2018-12-15; fica a da RSSSF
- data diferente no ogol — Sidama Coffee x Jimma Aba Jifar: RSSSF 2019-01-03, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — Fasil Kenema x Dedebit: RSSSF 2019-01-16, ogol 2018-12-29; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Fasil Kenema: RSSSF 2019-02-24, ogol 2019-01-12; fica a da RSSSF
- data diferente no ogol — Mekelle 70 Enderta x Jimma Aba Jifar: RSSSF 2019-02-28, ogol 2019-01-19; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Dedebit: RSSSF 2019-04-04, ogol 2019-03-22; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Mekelle 70 Enderta: RSSSF 2019-06-18, ogol 2019-06-01; fica a da RSSSF
- data diferente no ogol — Southern Police de Hawassa x Mekelle 70 Enderta: RSSSF 2019-01-27, ogol 2019-10-27; fica a da RSSSF
- data diferente no ogol — Welwalo Adigrat University x Saint George: RSSSF 2019-01-27, ogol 2019-10-27; fica a da RSSSF
- data diferente no ogol — Fasil Kenema x Adama City: RSSSF 2019-01-27, ogol 2019-10-27; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Jimma Aba Jifar: RSSSF 2019-01-27, ogol 2019-10-27; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Bahir Dar City: RSSSF 2019-01-28, ogol 2019-10-27; fica a da RSSSF
- data diferente no ogol — Dedebit x Midre Genet Shire: RSSSF 2019-01-28, ogol 2019-10-27; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Hawassa City: RSSSF 2019-01-28, ogol 2019-10-27; fica a da RSSSF
- data diferente no ogol — Dire Dawa City x Sidama Coffee: RSSSF 2019-02-21, ogol 2019-10-27; fica a da RSSSF
- abandonado/suspenso, sem valer — Saint George Hawassa City (2018-12-16): abandoned at 0-0 in 70'
- decidido fora de campo — Welayta Dicha Dedebit (2019-05-11): awarded 3-0, Dedebit dns
- abandonado/suspenso, sem valer — Hawassa City Ethiopian Coffee (2019-05-25): abandoned at 0-0 half-time due to rain
- decidido fora de campo — Welayta Dicha Jimma Aba Jifar (2019-06-02): awarded 3-0, Jimma Aba forfeited
- não jogado — Saint George Welwalo Adigrat University (2019-06-29)
- decidido fora de campo — Fasil Kenema Saint George (2019-07-03): awarded 3-0, Saint George forfeited
- decidido fora de campo — Saint George Welayta Dicha (2019-07-07): awarded 0-3, Saint George forfeited

### 2019/20

- A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 16 linhas (a tabela da Wikipédia é de depois da 12ª rodada; a da RSSSF, da interrupção, depois da 17ª); a da RSSSF fecha com a soma dos jogos e fica.
- temporada anulada pela pandemia de Covid-19 (suspensa em março e anulada em 5/5/2020: "season declared void"); a classificação é a tabela da interrupção, depois de 17 rodadas

### 2020/21

- os 3 clubes de Tigré (Mekelle 70 Enderta, Suhul Shire e Welwalo Adigrat University) não jogaram ("no matches fixtured") e ficam fora da tabela; o play-off de acesso e rebaixamento (6 clubes, 15 jogos, ninguém mudou de divisão) fica de fora
- ogol: 156 jogos casados (edição 150132 do ogol, 156 jogos)

### 2021/22

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Addis Ababa City x Arba Minch City, que o ogol põe em 25/10 e a RSSSF em 24/10); fica o mando da RSSSF.
- O ogol dá a data marcada da rodada, e não a do jogo adiado ou antecipado, em 36 jogos (as "datas diferentes" abaixo, de 4 dias a alguns meses): fica a data da RSSSF.
- ogol: 239 jogos casados (edição 158773 do ogol, 240 jogos)
- data diferente no ogol — Jimma Aba Jifar x Addis Ababa City: RSSSF 2022-01-30, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Dire Dawa City x Mekelakeya: RSSSF 2022-01-31, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Arba Minch City: RSSSF 2022-01-31, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Sebeta City x Adama City: RSSSF 2022-01-30, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Wolkite City x Hadiya Hossana: RSSSF 2022-01-29, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Saint George x Fasil Kenema: RSSSF 2022-01-29, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Sidama Coffee: RSSSF 2022-02-12, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Wolkite City x Saint George: RSSSF 2022-02-12, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Bahir Dar City x Adama City: RSSSF 2022-05-17, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Arba Minch City x Hawassa City: RSSSF 2022-05-17, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Jimma Aba Jifar x Saint George: RSSSF 2022-05-16, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Wolkite City x Sebeta City: RSSSF 2022-05-18, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Hadiya Hossana x Ethiopian Coffee: RSSSF 2022-05-16, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Welayta Dicha x Sidama Coffee: RSSSF 2022-05-18, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Addis Ababa City x Dire Dawa City: RSSSF 2022-05-17, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Fasil Kenema: RSSSF 2022-05-18, ogol 2022-05-23; fica a da RSSSF
- data diferente no ogol — Arba Minch City x Welayta Dicha: RSSSF 2022-05-22, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Adama City x Sebeta City: RSSSF 2022-05-22, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Fasil Kenema x Saint George: RSSSF 2022-05-22, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Bahir Dar City x Sidama Coffee: RSSSF 2022-05-23, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Dire Dawa City: RSSSF 2022-05-23, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Addis Ababa City x Jimma Aba Jifar: RSSSF 2022-05-21, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Hadiya Hossana x Wolkite City: RSSSF 2022-05-23, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Hawassa City x Ethiopian Coffee: RSSSF 2022-05-21, ogol 2022-05-27; fica a da RSSSF
- data diferente no ogol — Bahir Dar City x Sebeta City: RSSSF 2022-06-26, ogol 2022-06-30; fica a da RSSSF
- data diferente no ogol — Sebeta City x Arba Minch City: RSSSF 2022-06-30, ogol 2022-07-04; fica a da RSSSF
- data diferente no ogol — Addis Ababa City x Welayta Dicha: RSSSF 2022-02-05, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Bahir Dar City x Saint George: RSSSF 2022-02-03, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Adama City x Ethiopian Coffee: RSSSF 2022-02-04, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Mekelakeya x Wolkite City: RSSSF 2022-02-06, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Fasil Kenema x Sebeta City: RSSSF 2022-02-04, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Arba Minch City x Sidama Coffee: RSSSF 2022-02-06, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Hadiya Hossana x Jimma Aba Jifar: RSSSF 2022-02-03, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Hawassa City x Dire Dawa City: RSSSF 2022-02-05, ogol 2021-12-23; fica a da RSSSF
- data diferente no ogol — Sidama Coffee x Bahir Dar City: RSSSF 2022-01-28, ogol 2022-02-08; fica a da RSSSF
- data diferente no ogol — Ethiopian Coffee x Hawassa City: RSSSF 2022-01-28, ogol 2022-02-08; fica a da RSSSF
- decidido fora de campo — Wolkite City Bahir Dar City (2022-04-14): awarded 0-3, originally 2-2

### 2022/23

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Mekelakeya x Wolkite City, que o ogol põe em 13/12 e a RSSSF em 12/12); fica o mando da RSSSF.
- Em 4 jogos de junho e julho o ogol troca o Ethio Electric pelo Ethiopia Medhin (na RSSSF: Ethio Electric 1-2 Hawassa City, Fasil Kenema 0-0 Ethiopia Medhin, Sidama Coffee 1-2 Ethio Electric e Ethiopia Medhin 0-2 Hadiya Hossana): a soma dos jogos da RSSSF fecha com a tabela dela e com a da Wikipédia en; ficam os da RSSSF.
- ogol: 235 jogos casados (edição 167099 do ogol, 240 jogos)
- decidido fora de campo — Legetafo Legedadi Mekelakeya (2023-02-24): awarded 0-3, Legetafo Legedadi forfeited
- abandonado/suspenso, sem valer — Ethio Electric Sidama Coffee (2023-02-25): abandoned at 0-0 in 18' due to heavy rain
- decidido fora de campo — Sidama Coffee Dire Dawa City (2023-03-07): awarded 0-3; originally 0-2
- abandonado/suspenso, sem valer — Sidama Coffee Welayta Dicha (2023-05-28): abandoned at 0-0 at half-time due to heavy rain

### 2023/24

- Mekelakeya x Shashemene City: a RSSSF dá 2-2 e o ogol 0-0; a soma dos jogos da RSSSF fecha com a tabela dela, e fica o 2-2.
- ogol: 240 jogos casados (edição 177588 do ogol, 240 jogos)
- placar diferente no ogol — Mekelakeya x Shashemene City (2024-05-24): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Commercial Bank of Ethiopia x Bahir Dar City: RSSSF 2024-06-13, ogol 2024-05-30; fica a da RSSSF
- data diferente no ogol — Wolkite City x Ethiopian Coffee: RSSSF 2024-06-13, ogol 2024-05-30; fica a da RSSSF

### 2024/25

- Em 2 jogos de janeiro o ogol dá outro adversário: Welwalo Adigrat University 0-2 "Wolkite City" (na RSSSF, 0-2 Welayta Dicha, em 15/01; o Wolkite já tinha sido excluído) e Ethiopia Medhin 2-0 "Bahir Dar City" (na RSSSF, 2-0 Hawassa City, em 16/01); a soma dos jogos da RSSSF fecha com a tabela dela e com a da Wikipédia en; ficam os da RSSSF.
- ogol: 314 jogos casados (edição 189437 do ogol, 318 jogos)
- jogos do Wolkite City anulados: excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- data diferente no ogol — Midre Genet Shire x Adama City: RSSSF 2025-06-08, ogol 2025-06-16; fica a da RSSSF
- anulado — Wolkite City Mekelakeya (2024-09-21): award of 0-3 annulled, Wolkite forfeited and were excluded after round 2; excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Commercial Bank of Ethiopia (2024-09-25): award of 0-3 annulled, Wolkite forfeited and were excluded after round 2; excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Adama City (2024-10-01): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Arba Minch City Wolkite City (2024-10-21): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Saint George (2024-10-30): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Sidama Coffee (2024-11-03): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Mekelle 70 Enderta Wolkite City (2024-11-24): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Welwalo Adigrat University Wolkite City (2024-11-28): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Ethiopia Medhin Wolkite City (2024-12-05): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Fasil Kenema Wolkite City (2024-12-09): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Welayta Dicha (2025-01-04): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Ethio Electric Wolkite City (2025-01-08): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Hadiya Hossana (2025-01-16): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Ethiopian Coffee Wolkite City (2025-01-21): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Dire Dawa City (2025-01-26): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Midre Genet Shire Wolkite City (2025-01-31): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Wolkite City Bahir Dar City (2025-02-05): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- anulado — Hawassa City Wolkite City (2025-02-10): excluído depois de faltar aos dois primeiros jogos ("excluded after two no-shows"); os 0-3 dados foram anulados e os outros jogos não foram jogados
- abandonado/suspenso, sem valer — Dire Dawa City Ethio Electric (2025-04-27): abandoned at 0-2 in 87' due to floodlight failure

### 2025/26

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (os dois Mekelakeya x Negele Arsii); fica o mando da RSSSF.
- ogol: 376 jogos casados (edição 207627 do ogol, 380 jogos)
- data diferente no ogol — Welayta Dicha x Negele Arsii: RSSSF 2026-06-04, ogol 2026-05-29; fica a da RSSSF
- decidido fora de campo — Mekelle 70 Enderta Mekelakeya (2025-10-24): awarded 0-3, originally 2-2
- decidido fora de campo — Dire Dawa City Mekelle 70 Enderta (2025-10-30): awarded 3-0, originally 2-1
- decidido fora de campo — Mekelle 70 Enderta Hawassa City (2025-11-03): awarded 0-3, originally 1-3
- abandonado/suspenso, sem valer — Commercial Bank of Ethiopia Ethio Electric (2026-05-29): abandoned at 0-0 in first half due to heavy rain
- abandonado/suspenso, sem valer — Midre Genet Shire Saint George (2026-06-21): abandoned at 0-0 in 90' due to power cut

