# Campeonato Surinamês (`sur-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/sur-1/pacote/`, do código `coleta/sur-1/` e do relatório `docs/coleta/sur-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 89, de 1923/24 a 2025/26; 8 sem jogos.
- **Jogos:** 4869 (4741 com placar); **gols:** 16448; **gols com autor:** 1472 (9%); **cartões:** 0.
- **Clubes:** 102; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 86 edições; **tabelas publicadas guardadas para conferência:** 594 linhas.
- **No banco:** sim; **último commit do pacote:** cfdf9236b.
- **Observação da competição:** A liga da federação oficial (S.V.B., filiada à FIFA), de 1923/24 a 2025/26, como a lista de campeões da RSSSF (83 títulos). Ficam fora as tentativas anteriores (1914/15 a 1921), os títulos da R.K.S.C. (1922 e 1923) e as ligas das federações rivais (K.V.B./N.G.V.B. 1924-1955, U.V.V. 1932/33).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão do Suriname (sur-1): a liga da federação oficial (S.V.B., filiada à FIFA), como a lista de campeões
da RSSSF (tabless/surichamp.html, 83 títulos de 1923/24 a 2025/26). Escopo decidido em 02/12/2026 (ok do Guilherme):

- uma edição por temporada da lista, de 1923/24 (o primeiro campeonato completo da S.V.B.) em diante; os torneios não
  terminados, anulados ou sem título atribuído (1929, 1941/42, 1955, 1958, 1960, 2019/20) sem campeão; os anos sem
  campeonato não têm edição;
- ficam fora as tentativas anteriores (1914/15, 1919, 1921), os títulos da R.K.S.C. (1922 e 1923, não oficiais) e as ligas
  das federações rivais (K.V.B./N.G.V.B. 1924-1955, U.V.V. 1932/33);
- a RSSSF verificou nos jornais da época os títulos que outras fontes dão a mais (Robinhood 28, Transvaal 20): segue a RSSSF.

Fontes: a página de temporada da RSSSF, casada pelo título ("Surinam 1984/85"); a lista indica os anos em que a liga de
fato começou e terminou, que às vezes diferem da página (PAGINA_DE). A 1ª divisão é a seção "Eerste Klasse" (até os anos
1950), "Hoofdklasse", "SVB Eerste Divisie" ou "Suriname Major League" (o último título antes do primeiro jogo: os de cima
são o índice), até a 2ª divisão, as copas ou a repescagem.
```

**Edições:** 89, uma por temporada da lista de campeões da RSSSF (`surichamp.html`, 83 títulos de 1923/24 a 2025/26). Escopo decidido em 02/12/2026: a liga da federação oficial (S.V.B., filiada à FIFA), do primeiro campeonato completo (1923/24) em diante; sem campeão os torneios não terminados, anulados ou sem título atribuído (1929, 1941/42, 1955, 1958, 1960, 2019/20). Ficam fora as tentativas anteriores (1914/15, 1919, 1921), os títulos da R.K.S.C. (1922 e 1923, não oficiais) e as ligas das federações rivais (K.V.B./N.G.V.B. 1924-1955, U.V.V. 1932/33). Nos títulos que outras fontes dão a mais (Robinhood 28, Transvaal 20), segue a RSSSF, que os conferiu nos jornais da época.

**Fontes:** RSSSF (`data/coleta/sur-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/sur-1/clubes_sur.py`. Homônimos com a cidade: Transvaal, M.V.V., Velocitas, Xerxes, Atlas, Ajax, Arsenal, Go Ahead, Stormvogels, Hollandia, Hercules, Barcelona, Cruzeiro e Cosmos "de Paramaribo"; Remo e Santos "de Nickerie".

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 29.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 1932, 2006/07.
- **Edições sem tabela para conferir** (58): 1928, 1929, 1936/37, 1937, 1939/40, 1940/41, 1941/42, 1946, 1947-50, 1952, 1953, 1954/55, 1955, 1955/56, 1956, 1957/58, 1959, 1960, 1961, 1962, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1973/74, 1974, 1975/76, 1976/77, 1977/78, 1978, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984, 1985/86, 1986, 1987/88, 1988, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1998/99, 1999/00, 2001/02, 2002/03, 2005/06, 2010/11, 2011/12, 2019/20.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 46): 1928, 1929, 1936/37, 1937, 1947-50, 1952, 1953, 1954/55, 1955/56, 1956, 1957/58, 1959, 1961, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1973/74, 1974, 1975/76, 1976/77, 1977/78, 1978, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984, 1985/86, 1986, 1987/88, 1988, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1999/00, 2001/02, 2002/03, 2005/06.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 1925 (21 de 20), 1930/31 (15 de 12), 1934 (46 de 45), 1935 (37 de 36), 2008/09 (111 de 110), 2009/10 (91 de 81), 2012/13 (91 de 90), 2013/14 (92 de 91), 2014/15 (91 de 90), 2015/16 (90 de 89), 2017/18 (160 de 157), 2018/19 (242 de 239), 2025 (101 de 100).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 5 | 98 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 8 | 179 | 98% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 4 | 25 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 217 | 94% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 335 | 87% | 0% | 16% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 9 | 333 | 94% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 196 | 99% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 523 | 2% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 1384 | 72% | 0% | 100% | 0% | 0% | 0% | 22% | 0.0 |
| 2010s | 10 | 977 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 602 | 100% | 0% | 97% | 0% | 0% | 0% | 20% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1923/24: 8 clubes
- 1925: 5 clubes
- 1926: 6 clubes
- 1928: 8 clubes
- 1929: 7 clubes
- 1930/31: 6 clubes
- 1932 a 1933: 7 clubes
- 1934 a 1935: 10 clubes
- 1936/37 a 1937: 9 clubes
- 1939/40 a 1946: 0 clubes
- 1947-50: 17 clubes
- 1950/51: 7 clubes
- 1952: 8 clubes
- 1953 a 1954/55: 6 clubes
- 1955: 0 clubes
- 1955/56: 10 clubes
- 1956 a 1958: 6 clubes
- 1959 a 1960: 7 clubes
- 1961: 9 clubes
- 1962: 8 clubes
- 1963/64 a 1971: 9 clubes
- 1973/74 a 1986: 10 clubes
- 1987/88: 11 clubes
- 1988 a 1989/90: 10 clubes
- 1990/91: 6 clubes
- 1991/92 a 1998/99: 10 clubes
- 1999/00: 14 clubes
- 2001/02: 21 clubes
- 2002/03: 14 clubes
- 2003/04: 13 clubes
- 2004/05 a 2005/06: 14 clubes
- 2006/07: 13 clubes
- 2007/08: 12 clubes
- 2008/09: 11 clubes
- 2009/10 a 2015/16: 10 clubes
- 2016/17: 12 clubes
- 2017/18: 13 clubes
- 2018/19: 16 clubes
- 2019/20: 14 clubes
- 2022: 12 clubes
- 2023: 13 clubes
- 2024 a 2025: 10 clubes
- 2025/26: 9 clubes

**Pontos por vitória:**

- 1923/24 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1923/24 a 1946: Campeonato Surinamês <ano>
- 1947-50: Campeonato Surinamês <ano>-50
- 1950/51 a 2025/26: Campeonato Surinamês <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1923/24 a 1926: pontos corridos
- 1928 a 1929: jogos incompletos; pontos corridos
- 1930/31 a 1935: pontos corridos
- 1936/37 a 1937: jogos incompletos; pontos corridos
- 1939/40: só o campeão
- 1940/41: só o campeão e o vice
- 1941/42: sem campeão (só a nota)
- 1946: só o campeão
- 1947-50: jogos incompletos; pontos corridos
- 1950/51: pontos corridos
- 1952 a 1954/55: jogos incompletos; pontos corridos
- 1955: sem campeão (só a nota)
- 1955/56 a 1957/58: jogos incompletos; pontos corridos
- 1958: pontos corridos + mata-mata
- 1959: jogos incompletos; pontos corridos
- 1960: pontos corridos
- 1961: jogos incompletos; pontos corridos
- 1962 a 1963/64: pontos corridos
- 1964 a 1966: jogos incompletos; pontos corridos
- 1967: jogos incompletos; pontos corridos + desempate
- 1968 a 1973/74: jogos incompletos; pontos corridos
- 1974: jogos incompletos; pontos corridos + desempate + pontos corridos
- 1975/76 a 1976/77: jogos incompletos; pontos corridos
- 1977/78: jogos incompletos; 2 grupos + pontos corridos + mata-mata
- 1978: jogos incompletos; pontos corridos + mata-mata + pontos corridos + mata-mata
- 1979/80 a 1987/88: jogos incompletos; pontos corridos
- 1988: jogos incompletos; pontos corridos + desempate
- 1989/90 a 1991/92: jogos incompletos; pontos corridos
- 1992/93: jogos incompletos; pontos corridos + desempate
- 1993/94: jogos incompletos; pontos corridos
- 1994/95: sem jogos (só a tabela final)
- 1995/96 a 1998/99: pontos corridos
- 1999/00 a 2001/02: jogos incompletos; pontos corridos
- 2002/03: jogos incompletos; pontos corridos + desempate
- 2003/04 a 2004/05: pontos corridos
- 2005/06: jogos incompletos; pontos corridos + desempate
- 2006/07 a 2007/08: pontos corridos + desempate
- 2008/09 a 2009/10: pontos corridos
- 2010/11 a 2011/12: sem jogos (só a tabela final)
- 2012/13: pontos corridos
- 2013/14: pontos corridos + desempate
- 2014/15 a 2016/17: pontos corridos
- 2017/18: pontos corridos + desempate
- 2018/19 a 2023: pontos corridos
- 2024: pontos corridos + mata-mata
- 2025 a 2025/26: pontos corridos + mata-mata + pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1937: Primeira fase (liga); Fase final (liga)
- 1958: Primeira fase (liga); Final (mata_mata, ida_volta)
- 1961: Primeira fase (liga); Fase final (liga)
- 1963/64: Primeira fase (liga); Fase final (liga)
- 1967: Primeira fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 1968: Primeira fase (liga); Segunda fase (liga); Terceira fase (liga)
- 1969: Primeira fase (liga); Segunda fase (liga); Terceira fase (liga); Disputa do 3º lugar (liga)
- 1970: Primeira fase (liga); Fase final (liga)
- 1974: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico); Disputa do 3º lugar (liga)
- 1977/78: Primeira fase (grupos, 2 grupos); Fase final (liga); Final (mata_mata, ida_volta)
- 1978: Primeira fase (liga); Grupo do rebaixamento (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 1979/80: Primeira fase (liga); Fase final (liga)
- 1980/81: Primeira fase (liga); Fase final (liga)
- 1981/82: Primeira fase (liga); Fase final (liga)
- 1982/83: Primeira fase (liga); Fase final (liga)
- 1983/84: Primeira fase (liga); Fase final (liga)
- 1984: Primeira fase (liga); Fase final (liga)
- 1986: Primeira fase (liga); Fase final (liga)
- 1988: Primeira fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 1992/93: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2002/03: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2005/06: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2006/07: Primeira fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 2007/08: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2013/14: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2016/17: Primeira fase (liga); Fase final (liga)
- 2017/18: Primeira fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 2024: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2025: Primeira fase (liga); Fase preliminar (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2025/26: Primeira fase (liga); Fase preliminar (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 71 edições
- lista de campeões da RSSSF: 6 edições
- lista de campeões: 5 edições
- calculada: 4 edições

**Observações das edições:**

- 1928: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1929: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página; torneio não terminado, anulado ou sem título atribuído
- 1936/37: jogos incompletos: faltam jogos na página (Go Ahead e Paramount com um a menos); a tabela final não tem os gols
- 1937: jogos incompletos: a liga parou com cerca de um terço dos jogos sem disputa (Transvaal e Voorwaarts decidiram o título num desempate); a página não tem todos os resultados
- 1939/40: sem página da RSSSF: só o campeão e o vice da lista
- 1940/41: sem página da RSSSF: só o campeão e o vice da lista
- 1941/42: sem página da RSSSF: só o campeão e o vice da lista; torneio não terminado, anulado ou sem título atribuído
- 1946: a página da RSSSF só tem o campeão
- 1947-50: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1952: jogos incompletos: a página só traz parte dos jogos (M.V.V., Transvaal, Mariniers e P.V.V. com dois ou três a menos)
- 1953: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1954/55: jogos incompletos: falta na página um jogo, o empate entre P.V.V. e Billiton
- 1955: sem página da RSSSF: só o campeão e o vice da lista; torneio não terminado, anulado ou sem título atribuído
- 1955/56: jogos incompletos: a página da RSSSF só traz os resultados conhecidos ("Known results") e a tabela final só do campeão: a classificação é a da página
- 1956: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1957/58: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1958: torneio não terminado, anulado ou sem título atribuído
- 1959: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1960: torneio não terminado, anulado ou sem título atribuído
- 1961: jogos incompletos: o primeiro turno só está na tabela de confrontos da página, sem o mando de campo: fica fora
- 1964: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1965: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1966: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1967: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1968: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1969: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1970: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1971: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1973/74: jogos incompletos: a página só traz parte dos jogos; a tabela final só tem os gols do Transvaal e do Robinhood
- 1974: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1975/76: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1976/77: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1977/78: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1978: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1979/80: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1980/81: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1981/82: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1982/83: jogos incompletos: a página só traz os resultados conhecidos (quase todos do Robinhood) e a tabela dos dois primeiros
- 1983/84: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1984: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1985/86: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1986: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1987/88: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1988: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1989/90: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1990/91: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1991/92: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1992/93: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1993/94: jogos incompletos: a página da RSSSF só traz parte dos jogos: a classificação é a da página
- 1994/95: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1999/00: jogos incompletos: a página só traz os jogos até a 13ª rodada, mais alguns adiados (a liga teve 26)
- 2001/02: jogos incompletos: faltam na página jogos de várias rodadas, e alguns só com o vencedor («HOB won») ou o empate sem placar
- 2002/03: jogos incompletos: faltam na página os jogos de algumas rodadas (cada clube com dois ou três a menos que a tabela)
- 2005/06: jogos incompletos: faltam na página jogos de algumas rodadas, e parte deles só com o vencedor («bt», «lt») ou o empate sem placar
- 2010/11: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2011/12: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2019/20: torneio não terminado, anulado ou sem título atribuído

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Robinhood: 27
- Transvaal de Paramaribo: 17
- Inter Moengotapoe: 11
- Voorwaarts: 6
- Leo Victor: 5
- Cicerone: 4
- Walking Bout Company: 3
- Ajax de Paramaribo: 2
- M.V.V. de Paramaribo: 2
- Olympia: 1
- Blauw-Wit-Excelsior: 1
- Arsenal de Paramaribo: 1
- S.N.L.: 1
- FCS Nacional: 1
- Broki: 1
- Sem campeão: 1929, 1941/42, 1955, 1958, 1960, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1923/24 | Olympia | Blauw-Wit |
| 1925 | Transvaal de Paramaribo | Excelsior de Paramaribo |
| 1926 | Ajax de Paramaribo | M.V.V. de Paramaribo |
| 1928 | Ajax de Paramaribo | — |
| 1929 | — | — |
| 1930/31 | Blauw-Wit-Excelsior | Ajax de Paramaribo |
| 1932 | Cicerone | Voorwaarts |
| 1933 | Cicerone | Voorwaarts |
| 1934 | Cicerone | Voorwaarts |
| 1935 | Cicerone | Go Ahead de Paramaribo |
| 1936/37 | Voorwaarts | Cicerone |
| 1937 | Transvaal de Paramaribo | Voorwaarts |
| 1939/40 | Arsenal de Paramaribo | — |
| 1940/41 | Voorwaarts | Transvaal de Paramaribo |
| 1941/42 | — | — |
| 1946 | M.V.V. de Paramaribo | — |
| 1947-50 | M.V.V. de Paramaribo | Robinhood |
| 1950/51 | Transvaal de Paramaribo | Robinhood |
| 1952 | Voorwaarts | Robinhood |
| 1953 | Robinhood | M.V.V. de Paramaribo |
| 1954/55 | Robinhood | Voorwaarts |
| 1955 | — | — |
| 1955/56 | Robinhood | Voorwaarts |
| 1956 | Robinhood | — |
| 1957/58 | Voorwaarts | Robinhood |
| 1958 | — | — |
| 1959 | Robinhood | Sonny Boys |
| 1960 | — | — |
| 1961 | Leo Victor | Transvaal de Paramaribo |
| 1962 | Transvaal de Paramaribo | Leo Victor |
| 1963/64 | Leo Victor | Robinhood |
| 1964 | Robinhood | Transvaal de Paramaribo |
| 1965 | Transvaal de Paramaribo | Robinhood |
| 1966 | Transvaal de Paramaribo | — |
| 1967 | Transvaal de Paramaribo | M.V.V. de Paramaribo |
| 1968 | Transvaal de Paramaribo | Robinhood |
| 1969 | Transvaal de Paramaribo | M.V.V. de Paramaribo |
| 1970 | Transvaal de Paramaribo | Robinhood |
| 1971 | Robinhood | Transvaal de Paramaribo |
| 1973/74 | Transvaal de Paramaribo | Robinhood |
| 1974 | Transvaal de Paramaribo | Robinhood |
| 1975/76 | Robinhood | Voorwaarts |
| 1976/77 | Robinhood | Voorwaarts |
| 1977/78 | Voorwaarts | Transvaal de Paramaribo |
| 1978 | Leo Victor | Robinhood |
| 1979/80 | Robinhood | Transvaal de Paramaribo |
| 1980/81 | Robinhood | Transvaal de Paramaribo |
| 1981/82 | Robinhood | Transvaal de Paramaribo |
| 1982/83 | Leo Victor | Robinhood |
| 1983/84 | Robinhood | Transvaal de Paramaribo |
| 1984 | Robinhood | Transvaal de Paramaribo |
| 1985/86 | Robinhood | Transvaal de Paramaribo |
| 1986 | Robinhood | Paloeloe |
| 1987/88 | Robinhood | Leo Victor |
| 1988 | Robinhood | Transvaal de Paramaribo |
| 1989/90 | Robinhood | Transvaal de Paramaribo |
| 1990/91 | Transvaal de Paramaribo | Robinhood |
| 1991/92 | Transvaal de Paramaribo | Robinhood |
| 1992/93 | Leo Victor | Robinhood |
| 1993/94 | Robinhood | Leo Victor |
| 1994/95 | Robinhood | Corona Boys |
| 1995/96 | Transvaal de Paramaribo | Prekash |
| 1997 | Transvaal de Paramaribo | Robinhood |
| 1998/99 | S.N.L. | Robinhood |
| 1999/00 | Transvaal de Paramaribo | S.N.L. |
| 2001/02 | Voorwaarts | S.N.L. |
| 2002/03 | FCS Nacional | Robinhood |
| 2003/04 | Walking Bout Company | Inter Moengotapoe |
| 2004/05 | Robinhood | Royal'95 |
| 2005/06 | Walking Bout Company | Robinhood |
| 2006/07 | Inter Moengotapoe | Leo Victor |
| 2007/08 | Inter Moengotapoe | Robinhood |
| 2008/09 | Walking Bout Company | Leo Victor |
| 2009/10 | Inter Moengotapoe | Walking Bout Company |
| 2010/11 | Inter Moengotapoe | Walking Bout Company |
| 2011/12 | Robinhood | Inter Moengotapoe |
| 2012/13 | Inter Moengotapoe | Notch |
| 2013/14 | Inter Moengotapoe | Excelsior de Meerzorg |
| 2014/15 | Inter Moengotapoe | Notch |
| 2015/16 | Inter Moengotapoe | Transvaal de Paramaribo |
| 2016/17 | Inter Moengotapoe | Leo Victor |
| 2017/18 | Robinhood | Notch |
| 2018/19 | Inter Moengotapoe | Robinhood |
| 2019/20 | — | — |
| 2022 | Robinhood | Inter Moengotapoe |
| 2023 | Robinhood | Inter Moengotapoe |
| 2024 | Robinhood | Transvaal de Paramaribo |
| 2025 | Inter Moengotapoe | P.V.V. |
| 2025/26 | Broki | Robinhood |

**Rebaixados marcados na classificação:** 96 em 53 edições (só onde a tabela publicada marca a queda); quem mais caiu: P.V.V. (6), Takdier Boys (4), Kamal Dewaker (4), N.A.K.S. (3), Coronie Boys (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1952: Mariniers -2
- 1961: De Ster -2
- 1962: Coronie Boys -2
- 1975/76: Leo Victor -2
- 2001/02: Inter Moengotapoe -3
- 2001/02: DEGO +1
- 2002/03: Transvaal de Paramaribo -2
- 2002/03: DEGO -3
- 2004/05: Ricanaumoffo -3
- 2008/09: Inter Moengotapoe -3
- 2012/13: Walking Bout Company -3
- 2015/16: Notch -3
- 2017/18: Papatam -3
- 2017/18: Nishan 42 -3
- 2018/19: ACoconut -3
- 2018/19: Botopasi -3
- 2025: Inter Wanica -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sur-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 26)

- **suri55 · 101:** «[annulled after protest Voorwaarts, but replay» → «[annulled after protest Voorwaarts; replayed Feb 3, 1956, as it was relevant for first place]»: 1955/56: nota partida em linhas ao lado de outras (das datas e de outro jogo): junta na linha do jogo e a data e o jogo de baixo ficam limpos (RC5-069)
- **suri55 · 102:** «[Jun 12]                                 only if relevant for first or last place, which» → «[Jun 12]»: 1955/56: nota partida em linhas ao lado de outras (das datas e de outro jogo): junta na linha do jogo e a data e o jogo de baixo ficam limpos (RC5-069)
- **suri55 · 103:** «Transvaal          eventually was the case; replay Feb 3, 1956]» → «Transvaal»: 1955/56: nota partida em linhas ao lado de outras (das datas e de outro jogo): junta na linha do jogo e a data e o jogo de baixo ficam limpos (RC5-069)
- **suri55 · 123:** «[as Billiton showed with 9 players only,» → «[as Billiton showed with 9 players only, Robinhood also played with 9]»: 1955/56: nota partida em linhas ao lado de outras (das datas e de outro jogo): junta na linha do jogo e a data e o jogo de baixo ficam limpos (RC5-069)
- **suri55 · 124:** «[Aug 14]                                 Robinhood also played with 9]» → «[Aug 14]»: 1955/56: nota partida em linhas ao lado de outras (das datas e de outro jogo): junta na linha do jogo e a data e o jogo de baixo ficam limpos (RC5-069)
- **suri2026 · 33:** «24   8  5 10  31-32» → «24   8  6 10  31-32»: Transvaal 2025/26: 8 V, 6 E, 10 D (a página dá 8-5-10, que soma 23 jogos; os 24 jogos do pacote e os 30 pontos dão 8-6-10; SUR1-002)
- **suri2026 · 354:** «24   8  5 10  31-32» → «24   8  6 10  31-32»: Transvaal 2025/26: 8 V, 6 E, 10 D (a página dá 8-5-10, que soma 23 jogos; os 24 jogos do pacote e os 30 pontos dão 8-6-10; SUR1-002)
- **suri61 · 39:** «Cross-Table First Half Season:» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 41:** «Cor DeS Leo MVV NAK Rob Son Tra Voo» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 42:** «Coronie Boys xxx 4-2 2-2 6-1 1-1 3-2 0-0 0-0 3-2» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 43:** «De Ster          xxx 1-1 1-4 3-5 1-3 1-4 1-5 1-3» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 44:** «Leo Victor           xxx 3-2 3-2 3-0 2-3 1-1 3-1» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 45:** «M.V.V.                   xxx 1-1 1-0 2-1 0-1 2-3» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 46:** «N.A.K.S.                     xxx 0-0 1-3 1-3 2-2» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 47:** «Robinhood                        xxx 2-0 0-2 2-2» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 48:** «Sonny Boys                           xxx 0-2 3-4» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 49:** «Transvaal                                xxx 0-2» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri61 · 50:** «Voorwaarts                                   xxx» → «»: tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem jogou em casa): fica fora da leitura; a edição fica incompleta
- **suri05 · 26:** «11. Randjiet Boys     26  7  4 12 28-46 25» → «11. Randjiet Boys     26  7  4 15 28-46 25»: erro de digitação na tabela final: 12 derrotas em vez de 15 (26 jogos, 7 vitórias, 4 empates, 25 pontos)
- **suri05 · 508:** «11. Randjiet Boys     26  7  4 12 28-46 25» → «11. Randjiet Boys     26  7  4 15 28-46 25»: o mesmo erro na tabela repetida no fim da página
- **suri63 · 158:** «Reported Table (Dec 16; includes match Jun 16 as 1-0 and match Aug 25 as 1-1):» → «Reported Table (Dec 16):»: a frase do título da tabela («as 1-0», «as 1-1») era lida como jogo; a tabela é parcial (fica fora da conferência)
- **suri01 · 134:** «Voorwaarts  1-0  Inter Moengotapoe abandoned at» → «»: Voorwaarts x Inter Moengotapoe, abandonado com 1-0 na rodada 11, teve o resto jogado depois (também 1-0): fica um jogo só, o da linha 137
- **suri01 · 137:** «Voorwaarts        - Inter Moengotapoe 1-0 (rest of cancelled match,» → «Voorwaarts  1-0  Inter Moengotapoe  [abandoned at 1-0, rest of the match played later; Inter 3 points deducted]»: a nota do jogo, em duas linhas, vai para colchetes ao lado do jogo
- **suri01 · 138:** «Inter 3 points deducted)» → «»: a segunda linha da nota foi para a linha 137
- **suri2010 · 176:** «was annulled and WBC 3 points deducted;» → «»: continuação da nota do jogo Inter Moengotapoe x WBC (o resultado deste foi anulado e depois mantido na apelação): o leitor tomava Jai Hanuman 0-4 Robinhood por anulado
- **suri2010 · 177:** «result reinstated after appeal]» → «»: continuação da nota do jogo Inter Moengotapoe x WBC

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 9)

- **1991/92 · suri91:39:** [descartado] jogo da Cup Tournament 1992, não da liga (RC5-201)
- **1926 · suri26:54:** [anulado, placar oficial None-None] o 5-0 dado ao Ajax foi anulado com os outros resultados do Transvaal, que desistiu («all results annulled»): fica fora da soma
- **1958 · suri58:17:** [descartado] amistoso: a liga começou com dois amistosos entre os campeões e vices da 1ª e da 2ª divisão de 1957/58 (Voorwaarts x Robinhood)
- **1958 · suri58:18:** [descartado] amistoso de abertura entre clubes da 2ª divisão (Coronie Boys x Rio Boys)
- **1946 · suri46:17:** [descartado] jogo de homenagem ("Erewedstrijd") do M.V.V. contra a seleção da S.V.B. ("S.V.B. XI"): não é da liga
- **1950/51 · suri51:134:** [descartado] jogo de homenagem ("Erewedstrijd") do Transvaal contra a seleção da S.V.B. ("S.V.B. XI"): não é da liga
- **1985/86 · suri85:54:** [descartado] a página não sabe quem foi o adversário do Robinhood ("Santos or S.N.L.")
- **1985/86 · suri85:56:** [descartado] a página não sabe quem foi o adversário do Robinhood ("S.N.L. or Santos")
- **2004/05 · suri05:433:** [descartado] Young Rhythm 0-2 Leo Victor aparece duas vezes na rodada 21 (29 e 30 de abril); a tabela conta um jogo só

### Tabelas da página que não são da edição (`TABELAS_FORA`, 3)

- **2025/26 · suri2026:128:** tabela de um período (o campeonato de 2025/26 teve três, de nove rodadas cada); a classificação é a soma, na tabela final
- **2025/26 · suri2026:226:** tabela de um período (o campeonato de 2025/26 teve três, de nove rodadas cada); a classificação é a soma, na tabela final
- **2025/26 · suri2026:332:** tabela de um período (o campeonato de 2025/26 teve três, de nove rodadas cada); a classificação é a soma, na tabela final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 11)

- **1926:** o empate Blauw-Wit x M.V.V. de 7 de novembro não tem placar na página ("drw"): entra como empate sem placar conhecido (a tabela o conta; revisão de 24/12)
- **1926:** Excelsior e Transvaal desistiram e tiveram todos os resultados anulados (o 5-0 dado ao Ajax sobre o Transvaal também): ficam no fim, sem números e sem a marca de rebaixado, pois foram readmitidos em abril de 1927 (RC5-117)
- **1932:** Cicerone e Transvaal com dois gols de diferença entre os jogos e a tabela: a página dá Transvaal 1-5 Cicerone e a tabela conta o jogo como 1-3
- **1935:** a vitória do Cicerone sobre o M.V.V. não tem placar na página ("bt"): entra como vitória sem placar conhecido; a página avisa que faltam os gols de um jogo do Cicerone e de um do M.V.V.
- **1950/51:** P.V.V. sem a marca de rebaixado: perdeu a repescagem para o Xerxes, que subiu, mas a página diz que «P.V.V. remained at the top level» (joga 1952; RC5-114)
- **1955/56:** Robinhood com a linha da Top Final Table (8 J, 6-1-1, 39-8, 13 pts) e não a da tabela de 05/06; Billiton rebaixado pela frase «Billiton S.C., N.A.K.S. and P.V.V. relegated» (RC5-118)
- **1956:** sem vice: a lista da RSSSF só dá o campeão e a única tabela é a do meio do campeonato («at halfway stage»), que fica como ordem dos 6, com essa observação (RC5-116)
- **1962:** Coronie Boys com a punição de 2 pontos da página («walking off with 15 minutes left to play»): 15 pts, 4º, e o Voorwaarts 3º, como na tabela de 03/12 (RC5-119); o último jogo, Leo Victor x Coronie Boys (09/12), não tem resultado
- **1976/77:** Robinhood com a linha da Top Final Table (18 J, 15-1-2, 60-9, 31 pts); os outros na ordem da tabela de 21/03, só com jogos e pontos (RC5-115)
- **1977/78:** os 4 do Championship Playoff pela tabela final dele (Voorwaarts, Transvaal, Robinhood, M.V.V.); os outros 6 pelas tabelas de 10/01 dos dois grupos da 1ª fase, por pontos; Coronie Boys e Paloeloe rebaixados (RC5-115)
- **2006/07:** Walking Bout Company e Jai Hanuman com um gol a mais para cada lado na tabela do que nos dois jogos entre eles (1-0 e 3-1 na página)

### Identidade dos clubes

Regras em `coleta/sur-1/clubes_sur.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão do Suriname: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Robinhood, Transvaal, Voorwaarts, Leo Victor, Inter Moengotapoe, S.N.L.), com as grafias
  e siglas das páginas ("Robin Hood", "SNL", "WBC", "Kamel Dewaker", "Cotonie Boys", "Inter Moengot");
- o mesmo clube: P.V.V. / PVV; Remo / Remo Nickerie; Walking Bout Company / Walking Boyz Company / WBC; FCS Nacional / FSC
  Nacional / Nacional; Jai Hind / Jai Hind '92 / Jai Hind Nickerie; De Roode Duivels / D.R.D.; Notch / SV Notch; Kamal /
  Kamel Dewaker; Ricanaumoffo / Ricanaumofo; Royal'95 / Royal 95;
- clubes diferentes: Inter Moengotapoe, SV Moengotapoe (1999-2001) e Real Moengotapoe (1986); Corona Boys (anos 1990) e Coronie
  Boys (1958-1977); Excelsior de Paramaribo (até 1929) e Excelsior de Meerzorg (2008 em diante); Blauw-Wit (até 1929) e
  Blauw-Wit-Excelsior (fusão de 1929); Ajax e Jong Ajax; Arsenal de Paramaribo (campeão de 1939/40) e Arsenal de Coronie (2002);
- nome que já existe no banco ou em outro pacote (conferido em 02/12): a cidade (Transvaal, M.V.V., Velocitas, Xerxes, Atlas,
  Ajax, Arsenal, Go Ahead, Stormvogels, Hollandia, Hercules, Barcelona, Cruzeiro e Cosmos "de Paramaribo"; Remo e Santos
  "de Nickerie"); as linhas que a página deixa em dúvida ("S.N.L. or Santos", 1985) e a seleção ("S.V.B. XI") ficam fora.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (8) e com jogos incompletos (46):** até os anos 1990 a RSSSF quase sempre só tem os resultados conhecidos ("Known results") e a tabela final, às vezes só com os primeiros; de 1999/00 a 2005/06 faltam rodadas. Os jogos que a página traz ficam; a classificação é a da página. Ficam fora os torneios entre os primeiros depois da liga (Sterrentoernooi, Vierhoekstoernooi), as copas e a repescagem com os clubes da 2ª divisão; os desempates do título, do 2º lugar e do rebaixamento entre clubes da liga ficam, como fases.
- **Edições sem jogos** (8): 1939/40, 1940/41, 1941/42, 1946, 1955, 1994/95, 2010/11, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 46 edições com parte dos jogos: até os anos 1990 a RSSSF quase sempre só tem os resultados conhecidos ("Known results") e a tabela final, às vezes só com os primeiros; de 1999/00 a 2005/06 faltam rodadas. Fonte que resolveria: De West / De Ware Tijd da época ou a S.V.B.
- 8 edições sem jogos (1939/40, 1940/41, 1941/42, 1946, 1955, 1994/95, 2010/11, 2011/12): só o campeão ou a tabela. O ogol do cache tem 132 jogos de 2010/11 e 90 de 2011/12, sem ordem de importar (D-78/D-139).
- Vitórias sem placar ("bt", "lt") entram como vitória sem placar conhecido; os empates sem placar ("drw") entram como empate sem placar conhecido (código comum, 24/12; os de siglas com pontos, como M.V.V. e P.V.V., pelo leitor da liga).
- Nas edições com parte dos jogos, a Top Final Table dá também as posições das linhas sem números (1964, 1965, 1968, 1971, 1980/81, 1981/82; RC5-157). Rebaixados: 1960 sem o M.V.V. (campeonato anulado, "no relegation took place"); 2023 com S.N.L., Slee Junior e Santos ("effectively relegated").
- Ficam fora os torneios entre os primeiros depois da liga (Sterrentoernooi, Vierhoekstoernooi): fase 4.
- A ESPN não cobre a liga.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sur-1.md`):

- RC5-201 (media) C jogo de outra competição (regressão do drw) — 1991/92: RSSSF suri91 l.32-39: 'Promoted: Boxel, Santos' e, depois da tabela da liga, '<b>Cup Tournament 1992</b> / Known result [Feb 9, 1992] / Robinhood drw Santos [7-8 pen] / Winners: P.V.V.': é jogo da copa, e o Santos (promo
- RC5-206 (baixa) F formato da edição sem campeão — jam-1 1978/79; tri-1 1971; sur-1 1941/42, 1955; cuw-1 1923/24, 1939, 1946: a observação dessas edições diz que não há campeão; o texto novo do formato (cfdf9236, item 6) é o das edições com só o campeão | SUGESTÃO: formato 'sem campeão (só a nota)' (ou 'sem título') quando sem_campeao; fonte: a
- RC5-207 (baixa) B nota do rebaixado perdida — 1955/56: o recado (seção 1) diz que a nota da lista REBAIXADOS_OUTRAS_FONTES 'vai também quando a marca já existia'; coleta/sur-1/explicacoes.py l.123 ainda tem a entrada ('1955/56', 'Billiton') | SUGESTÃO: voltar a nota (nas trê

## 10. Arquivos e comandos

Código em `coleta/sur-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão do Suriname para data/coleta/sur-1/rsssf/: a lista de campeões (surichamp.html) e as |
| `clubes_sur.py` | Identidade dos clubes da 1ª divisão do Suriname: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão do Suriname (sur-1): a liga da federação oficial (S.V.B., filiada à FIFA), como a lista de campeões |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão do Suriname, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão do Suriname e grava o pacote em data/coleta/sur-1/pacote/ e o relatório em docs/coleta/sur-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão do Suriname nas páginas da RSSSF (data/coleta/sur-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com a ESPN (o ogol entra em 2025 e 2026). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/sur-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-sur-1/`.
- Pacote: `data/coleta/sur-1/pacote/`; relatório: `docs/coleta/sur-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sur-1/baixar_rsssf.py
python coleta/sur-1/importar.py
python coleta/sur-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py sur-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

