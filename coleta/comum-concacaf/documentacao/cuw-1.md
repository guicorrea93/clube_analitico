# Campeonato de Curaçao (`cuw-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/cuw-1/pacote/`, do código `coleta/cuw-1/` e do relatório `docs/coleta/cuw-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 96, de 1921 a 2025/26; 60 sem jogos.
- **Jogos:** 2906 (2871 com placar); **gols:** 8246; **gols com autor:** 974 (12%); **cartões:** 0.
- **Clubes:** 50; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 93 edições; **tabelas publicadas guardadas para conferência:** 682 linhas.
- **No banco:** ainda não; **último commit do pacote:** 95bc8581.
- **Observação da competição:** Campeonato da federação de Curaçao (C.V.B., hoje F.F.K.) de 1921 a 2025/26, uma edição por temporada, como a lista da RSSSF (92 títulos); semiprofissional desde 1974 (Sekshon Pagá, depois Promé Divishon). Os torneios não terminados (1923/24, 1939, 1946, 2023/24) entram sem campeão. A Kopa Antiano (Antilhas Holandesas, 1960-2010) fica fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Curaçao (cuw-1): o campeonato da federação da ilha (C.V.B., hoje F.F.K.), como na lista de campeões
da RSSSF (tablesc/curacaochamp.html, 92 títulos de 1921 a 2025/26). Escopo decidido em 02/12/2026 (ok do Guilherme):

- uma edição por temporada da lista ("1921", "1921/22", "1940-42", "2009/10"...); os torneios que começaram e não terminaram
  (1923/24, 1939, 1946 e 2023/24) entram sem campeão; os anos sem campeonato não têm edição;
- semiprofissional desde 1974 ("Sekshon Pagá", depois "Promé Divishon"): a mesma competição;
- ficam fora a Kopa Antiano (campeonato das Antilhas Holandesas, 1960-2010, torneio regional), a liga católica (K.S.C.,
  1939-1948) e a federação dissidente V.C.V.F. (1973).

Fontes: as páginas de temporada da RSSSF. Até 1959 e de 2011 em diante a página é só de Curaçao ("Curaçao 1922/23"); de
1960 a 2010 a página é das Antilhas Holandesas e a seção de Curaçao começa no título "Curaçao <temporada>" (o índice do alto
o repete numa linha com "|"). A seção vai até a próxima ilha, a Kopa Antiano ou a 2ª divisão; a repescagem contra clube da
2ª divisão ("Promotion/Relegation Playoff") sai do trecho. A edição entra só com as tabelas quando o trecho tem menos de 90%
dos jogos.
```

**Edições:** 96, uma por temporada, como a lista de campeões da RSSSF (`curacaochamp.html`, 92 títulos de 1921 a 2025/26). Escopo decidido em 02/12/2026: o campeonato da federação da ilha desde o primeiro, de 1921 (em mata-mata); semiprofissional desde 1974 (Sekshon Pagá, depois Promé Divishon), a mesma competição; os torneios não terminados (1923/24, 1939, 1946, 2023/24) entram sem campeão; os anos sem campeonato não têm edição. Ficam fora a Kopa Antiano (campeonato das Antilhas Holandesas entre os melhores de Curaçao, Aruba e Bonaire, 1960-2010, torneio regional), a liga católica (K.S.C., 1939-1948) e a federação dissidente V.C.V.F. (1973).

**Fontes:** RSSSF (`data/coleta/cuw-1/rsssf/`): de 1960 a 2010 a página é das Antilhas Holandesas e a seção de Curaçao começa no título "Curaçao <temporada>"; a repescagem contra clube da 2ª divisão fica fora. A ESPN não cobre a liga de Curaçao.

**Clubes:** nomes e identidades no começo de `coleta/cuw-1/clubes_cuw.py`. Homônimos de clubes do banco (holandeses e outros) levam a cidade: Veendam, Progreso, Stormvogels, Ajax, P.S.V., Arsenal, Independiente, Juliana, Volharding e Deportivo Portugués "de Willemstad"; Santa Cruz de Curaçao.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (6; motivo no relatório, na edição): 1966/67, 1969/70, 2003/04, 2004/05, 2006/07, 2009/10.
- **Edições sem tabela para conferir** (69): 1921, 1921/22, 1923/24, 1924/25, 1925/26, 1926/27, 1928, 1929, 1930, 1931, 1932, 1934/35, 1935/36, 1936/37, 1937/38, 1938, 1939, 1940, 1940-42, 1942/43, 1943/44, 1944-46, 1946, 1947, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1955/56, 1956, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1964/65, 1967/68, 1968/69, 1971/72, 1973, 1974/75, 1976, 1976/77, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990/91, 1991, 1992, 1993, 1994, 1995/96, 1996, 1997, 1998/99, 2000, 2012, 2023/24.
- **Edições com menos jogos que o esperado:** 1963/64 (59 de 57), 1965/66 (57 de 56), 1966/67 (57 de 56), 1969/70 (69 de 68), 2001/02 (113 de 203), 2002/03 (111 de 201), 2005/06 (92 de 182), 2006/07 (110 de 199), 2007/08 (97 de 187), 2009 (154 de 153), 2009/10 (132 de 131).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 9 | 54 | 72% | 0% | 0% | 0% | 0% | 0% | 2% | 0.0 |
| 1930s | 10 | 108 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 242 | 100% | 0% | 27% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 6 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 8 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1071 | 99% | 0% | 99% | 0% | 0% | 0% | 24% | 0.0 |
| 2010s | 10 | 1010 | 100% | 0% | 99% | 0% | 0% | 0% | 1% | 0.0 |
| 2020s | 4 | 407 | 100% | 0% | 99% | 0% | 0% | 0% | 22% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1921: 8 clubes
- 1921/22: 0 clubes
- 1922/23: 7 clubes
- 1923/24 a 1924/25: 0 clubes
- 1925/26: 6 clubes
- 1926/27 a 1930: 0 clubes
- 1931: 8 clubes
- 1932 a 1933: 10 clubes
- 1934/35 a 1935/36: 9 clubes
- 1936/37: 8 clubes
- 1937/38 a 1938: 9 clubes
- 1939 a 1962/63: 0 clubes
- 1963/64: 8 clubes
- 1964/65: 0 clubes
- 1965/66 a 1966/67: 8 clubes
- 1967/68 a 1968/69: 0 clubes
- 1969/70 a 1973: 8 clubes
- 1974/75: 10 clubes
- 1976: 9 clubes
- 1976/77 a 1979: 8 clubes
- 1980: 4 clubes
- 1981: 0 clubes
- 1982 a 1985: 8 clubes
- 1986 a 1992: 0 clubes
- 1993 a 1994: 2 clubes
- 1995/96 a 1996: 0 clubes
- 1997: 4 clubes
- 1998/99 a 2007/08: 10 clubes
- 2009: 12 clubes
- 2009/10: 11 clubes
- 2010/11: 10 clubes
- 2012: 9 clubes
- 2013 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1921 a 1994: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1921 a 1940: Campeonato de Curaçao <ano>
- 1940-42: Campeonato de Curaçao <ano>-42
- 1942/43 a 1943/44: Campeonato de Curaçao <ano>
- 1944-46: Campeonato de Curaçao <ano>-46
- 1946 a 2025/26: Campeonato de Curaçao <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1921: mata-mata
- 1921/22: sem jogos (só a tabela final)
- 1922/23: pontos corridos
- 1923/24 a 1924/25: sem jogos (só a tabela final)
- 1925/26: pontos corridos
- 1926/27 a 1932: sem jogos (só a tabela final)
- 1933: pontos corridos
- 1934/35 a 1936/37: sem jogos (só a tabela final)
- 1937/38: pontos corridos
- 1938 a 1962/63: sem jogos (só a tabela final)
- 1963/64: pontos corridos + desempate
- 1964/65: sem jogos (só a tabela final)
- 1965/66 a 1966/67: pontos corridos
- 1967/68 a 1968/69: sem jogos (só a tabela final)
- 1969/70: pontos corridos
- 1971/72 a 1979: sem jogos (só a tabela final)
- 1980: jogos incompletos; mata-mata
- 1981 a 1992: sem jogos (só a tabela final)
- 1993 a 1994: jogos incompletos; mata-mata
- 1995/96 a 1996: sem jogos (só a tabela final)
- 1997: jogos incompletos; pontos corridos
- 1998/99: sem jogos (só a tabela final)
- 2000: jogos incompletos; pontos corridos
- 2001/02 a 2004/05: pontos corridos + mata-mata
- 2005/06: pontos corridos
- 2006/07 a 2010/11: pontos corridos + mata-mata
- 2012: sem jogos (só a tabela final)
- 2013 a 2022: pontos corridos + mata-mata
- 2023/24: pontos corridos
- 2025/26: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1921: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1933: Primeira fase (liga); Fase final (liga)
- 1963/64: Primeira fase (liga); Desempate do 2º lugar (mata_mata, ida_volta)
- 1969/70: Primeira fase (liga); Grupo do rebaixamento (liga)
- 1980: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2001/02: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2002/03: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2003/04: Primeira fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2004/05: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2006/07: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2007/08: Primeira fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2009: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2009/10: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2010/11: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2013: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2015: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2016: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2017: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2017/18: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2018/19: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2019/20: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2022: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2025/26: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 49 edições
- lista de campeões da RSSSF: 40 edições
- calculada: 4 edições

**Observações das edições:**

- 1921: torneio em mata-mata: os jogos da página
- 1921/22: sem página da RSSSF: só o campeão e o vice
- 1923/24: sem página da RSSSF: só o campeão e o vice; torneio não terminado (abandonado), sem campeão
- 1924/25: sem página da RSSSF: só o campeão e o vice
- 1926/27: sem página da RSSSF: só o campeão e o vice
- 1928: sem página da RSSSF: só o campeão e o vice
- 1929: sem página da RSSSF: só o campeão e o vice
- 1930: sem página da RSSSF: só o campeão e o vice
- 1931: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1932: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1934/35: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1935/36: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1936/37: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1938: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1939: sem página da RSSSF: só o campeão e o vice; torneio não terminado (abandonado), sem campeão
- 1940: sem página da RSSSF: só o campeão e o vice
- 1940-42: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1942/43: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1943/44: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1944-46: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1946: sem página da RSSSF: só o campeão e o vice; torneio não terminado (abandonado), sem campeão
- 1947: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1948/49: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1949/50: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1950/51: sem página da RSSSF: só o campeão e o vice
- 1951/52: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1952/53: sem página da RSSSF: só o campeão e o vice
- 1953/54: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1955/56: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1956: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1958/59: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1959/60: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1960/61: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1961/62: sem página da RSSSF: só o campeão e o vice
- 1962/63: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1964/65: sem página da RSSSF: só o campeão e o vice
- 1967/68: sem página da RSSSF: só o campeão e o vice
- 1968/69: sem página da RSSSF: só o campeão e o vice
- 1971/72: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1973: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1974/75: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1976: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1976/77: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1978: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1979: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1980: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora); jogos incompletos: só os jogos da fase final: a tabela da fase regular na página só tem jogos e pontos
- 1981: sem página da RSSSF: só o campeão e o vice
- 1982: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1983: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1984: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1985: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1986: sem página da RSSSF: só o campeão e o vice
- 1987: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1988: sem página da RSSSF: só o campeão e o vice
- 1989: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1990/91: sem página da RSSSF: só o campeão e o vice
- 1991: sem página da RSSSF: só o campeão e o vice
- 1992: sem página da RSSSF: só o campeão e o vice
- 1993: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora); jogos incompletos: só os jogos da fase final: a tabela da fase regular na página só tem jogos e pontos
- 1994: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora); jogos incompletos: só os jogos da fase final: a tabela da fase regular na página só tem jogos e pontos
- 1995/96: sem página da RSSSF: só o campeão e o vice
- 1996: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1997: jogos incompletos: da segunda fase a página só conhece os resultados do Jong Colombia; da terceira, parte dos resultados sem placar
- 1998/99: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2000: jogos incompletos: a página traz boa parte dos jogos da fase regular sem placar e não traz os playoffs
- 2003/04: a repescagem contra clube da 2ª divisão fica fora
- 2004/05: a repescagem contra clube da 2ª divisão fica fora
- 2009: a repescagem contra clube da 2ª divisão fica fora
- 2012: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2013: a repescagem contra clube da 2ª divisão fica fora
- 2014: a repescagem contra clube da 2ª divisão fica fora
- 2015: a repescagem contra clube da 2ª divisão fica fora
- 2016: a repescagem contra clube da 2ª divisão fica fora
- 2023/24: torneio não terminado (abandonado), sem campeão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- S.U.B.T.: 18
- Jong Holland: 17
- Jong Colombia: 11
- Sithoc: 9
- Centro Dominguito: 6
- Centro Barber: 6
- Undeba: 4
- Sparta: 3
- Asiento: 3
- Scherpenheuvel: 3
- Hubentut Fortuna: 3
- Juliana de Willemstad: 1
- D.F.C.: 1
- Volharding de Willemstad: 1
- Transvaal: 1
- R.C.C.: 1
- Independiente de Willemstad: 1
- Veendam de Willemstad: 1
- Vesta: 1
- Inter Willemstad: 1
- Sem campeão: 1923/24, 1939, 1946, 2023/24

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1921 | Sparta | Juliana de Willemstad |
| 1921/22 | Juliana de Willemstad | — |
| 1922/23 | Sparta | Volharding de Willemstad |
| 1923/24 | — | — |
| 1924/25 | Sparta | — |
| 1925/26 | Jong Holland | Paramaribo |
| 1926/27 | D.F.C. | — |
| 1928 | Jong Holland | R.C.C. |
| 1929 | Asiento | — |
| 1930 | Asiento | — |
| 1931 | Volharding de Willemstad | Transvaal |
| 1932 | Jong Holland | Volharding de Willemstad |
| 1933 | Transvaal | Jong Holland |
| 1934/35 | Asiento | Hercules |
| 1935/36 | Jong Holland | Bismarck |
| 1936/37 | R.C.C. | Jong Holland |
| 1937/38 | Jong Holland | Volharding de Willemstad |
| 1938 | S.U.B.T. | Jong Holland |
| 1939 | — | — |
| 1940 | Jong Holland | S.U.B.T. |
| 1940-42 | S.U.B.T. | Jong Holland |
| 1942/43 | Independiente de Willemstad | S.U.B.T. |
| 1943/44 | Jong Holland | S.U.B.T. |
| 1944-46 | S.U.B.T. | Jong Holland |
| 1946 | — | — |
| 1947 | S.U.B.T. | Jong Holland |
| 1948/49 | Jong Holland | S.U.B.T. |
| 1949/50 | Jong Holland | Sithoc |
| 1950/51 | S.U.B.T. | Sithoc |
| 1951/52 | S.U.B.T. | Jong Holland |
| 1952/53 | Jong Holland | S.U.B.T. |
| 1953/54 | S.U.B.T. | Sithoc |
| 1955/56 | S.U.B.T. | Sithoc |
| 1956 | S.U.B.T. | Jong Colombia |
| 1958/59 | S.U.B.T. | Centro Dominguito |
| 1959/60 | Jong Holland | S.U.B.T. |
| 1960/61 | Sithoc | Jong Colombia |
| 1961/62 | Sithoc | Scherpenheuvel |
| 1962/63 | Veendam de Willemstad | Sithoc |
| 1963/64 | Jong Colombia | S.U.B.T. |
| 1964/65 | Scherpenheuvel | Jong Holland |
| 1965/66 | Jong Colombia | Veendam de Willemstad |
| 1966/67 | Jong Colombia | Scherpenheuvel |
| 1967/68 | Jong Colombia | Scherpenheuvel |
| 1968/69 | Scherpenheuvel | S.U.B.T. |
| 1969/70 | Jong Colombia | S.U.B.T. |
| 1971/72 | S.U.B.T. | Jong Colombia |
| 1973 | Jong Colombia | Veendam de Willemstad |
| 1974/75 | Jong Colombia | S.U.B.T. |
| 1976 | Jong Colombia | Jong Holland |
| 1976/77 | S.U.B.T. | Jong Holland |
| 1978 | Jong Holland | Jong Colombia |
| 1979 | S.U.B.T. | Jong Colombia |
| 1980 | S.U.B.T. | Sithoc |
| 1981 | Jong Holland | S.U.B.T. |
| 1982 | S.U.B.T. | Undeba |
| 1983 | S.U.B.T. | Victory Boys |
| 1984 | S.U.B.T. | Jong Holland |
| 1985 | S.U.B.T. | Undeba |
| 1986 | Sithoc | Victory Boys |
| 1987 | Centro Dominguito | Undeba |
| 1988 | Jong Colombia | Centro Dominguito |
| 1989 | Sithoc | Undeba |
| 1990/91 | Sithoc | S.U.B.T. |
| 1991 | Sithoc | Jong Colombia |
| 1992 | Sithoc | Jong Holland |
| 1993 | Sithoc | Jong Colombia |
| 1994 | Jong Colombia | Sithoc |
| 1995/96 | Sithoc | Centro Dominguito |
| 1996 | Undeba | Jong Colombia |
| 1997 | Undeba | Jong Colombia |
| 1998/99 | Jong Holland | Sithoc |
| 2000 | Jong Colombia | Centro Barber |
| 2001/02 | Centro Barber | S.U.B.T. |
| 2002/03 | Centro Barber | Jong Colombia |
| 2003/04 | Centro Barber | Victory Boys |
| 2004/05 | Centro Barber | Victory Boys |
| 2005/06 | Undeba | Centro Barber |
| 2006/07 | Centro Barber | Jong Colombia |
| 2007/08 | Undeba | Centro Barber |
| 2009 | Hubentut Fortuna | Centro Barber |
| 2009/10 | Hubentut Fortuna | Centro Barber |
| 2010/11 | Hubentut Fortuna | Centro Barber |
| 2012 | Centro Dominguito | Undeba |
| 2013 | Centro Dominguito | Centro Barber |
| 2014 | Centro Barber | Centro Dominguito |
| 2015 | Centro Dominguito | Centro Barber |
| 2016 | Centro Dominguito | Scherpenheuvel |
| 2017 | Centro Dominguito | Scherpenheuvel |
| 2017/18 | Jong Holland | Vesta |
| 2018/19 | Vesta | Scherpenheuvel |
| 2019/20 | Scherpenheuvel | Vesta |
| 2021 | Jong Holland | Inter Willemstad |
| 2022 | Jong Holland | Jong Colombia |
| 2023/24 | — | — |
| 2025/26 | Inter Willemstad | Scherpenheuvel |

**Rebaixados marcados na classificação:** 24 em 24 edições (só onde a tabela publicada marca a queda); quem mais caiu: Vesta (3), Centro Dominguito (3), Centro Deportivo Mahuma (2), Sithoc (2), Jong Colombia (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1935/36: M.S.V. -2
- 1974/75: Jong Holland -1
- 1974/75: Undeba -2
- 1982: S.U.B.T. +1
- 1982: Undeba +1
- 1985: S.U.B.T. -2
- 2005/06: Victory Boys -3
- 2006/07: Centro Dominguito -3
- 2009: Centro Barber -3
- 2009/10: Centro Dominguito -3
- 2012: Sithoc -3
- 2012: Hubentut Fortuna -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cuw-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **nedant23 · 105:** «Cross-Table:» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura
- **nedant23 · 106:** «Spa Vol JHo Pro Leo Asi Jul» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura
- **nedant23 · 107:** «Sparta         xxx 2-0 3-0 2-0 0-0 0-0 0x0» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura
- **nedant23 · 108:** «Volharding     1-2 xxx 1-0 2-0 3-0 8-0» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura
- **nedant23 · 109:** «Jong Holland   1-1 2-1 xxx 0-1 2-1 4-0 0x0» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura
- **nedant23 · 110:** «Progreso       0-1 0-0 0-2 xxx 0-0 1-0» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura
- **nedant23 · 111:** «Leonidas       0-2 0-2 2-0 0-1 xxx 0-1» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura
- **nedant23 · 112:** «Asiento        0-1 0-5 0-4 1-1 0-4 xxx 1x2» → «»: tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria ("0x0" = jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura

### Tabelas da página que não são da edição (`TABELAS_FORA`, 5)

- **2015 · curacao2015:141:** parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial
- **2017 · curacao2017:150:** parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial
- **2021 · curacao2021:143:** parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial
- **2022 · curacao2022:191:** parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial
- **1937/38 · nedant37:156:** tabela parcial de 22/12/1937 (depois a liga foi encurtada a quatro jogos)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 8)

- **1937/38:** a liga foi encurtada depois de dezembro (nascimento da princesa Beatriz): dois dos quatro jogos finais estão na página sem placar ("presumably win", "presumably drawn"); o Volharding saiu da federação e o Jong Holland foi declarado campeão
- **1966/67:** Sithoc x Veendam: um jogo entre eles falta na página (a tabela o conta, empate 1-1)
- **1969/70:** Jong Holland: um gol a mais pró e contra nos jogos da página do que na tabela
- **2003/04:** a página traz jogos só com o resultado ("lt", "bt") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: por isso clubes com um jogo a menos
- **2003/04:** Centro Barber, Victory Boys e Jong Colombia: placares da página com dois gols de diferença da tabela
- **2004/05:** a página traz jogos só com o resultado ("lt", "bt") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: por isso clubes com um jogo a menos
- **2006/07:** a página traz jogos só com o resultado ("lt", "bt") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: por isso clubes com um jogo a menos
- **2009/10:** Sithoc: um gol a mais nos jogos da página do que na tabela da fase final

### Identidade dos clubes

Regras em `coleta/cuw-1/clubes_cuw.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Curaçao: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Jong Holland, S.U.B.T., Sithoc, Jong Colombia, Centro Barber, Centro Dominguito), com
  as grafias das páginas, as siglas com e sem pontos ("S.U.B.T", "SUBT") e os prefixos (CRKSV, RKSV, SV, CVV, FC);
- o mesmo clube com outro nome: D.D.V.O. / DVVO; Feijenoord / Feyenoord / Feĳenoord; Wacao / Country Club Wacao; Inter /
  Inter Willemstad; Santa Cruz / Deportivo Santa Cruz; Buena Vista / Real Buena Vista; Mahuma / Centro Dep. Mahuma (anos
  1960);
- clubes diferentes: Centro Deportivo Mahuma (anos 1960) e Centro Hubenil Mahuma (2009); Hubentut Korsou (anos 1980) e
  Hubentut Fortuna;
- nome que já existe no banco ou em outro pacote (conferido em 02/12): a cidade (Veendam, Progreso, Stormvogels, Ajax,
  P.S.V., Arsenal, Independiente, Juliana, Volharding e Deportivo Portugués "de Willemstad"); o Santa Cruz (vila de Santa Cruz, em Curaçao) leva
  a ilha: "Santa Cruz de Curaçao".

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (60) e com jogos incompletos (5):** os anos sem página da RSSSF (só o campeão e o vice) e os que a página só tem as tabelas.
- **Edições sem jogos** (60): 1921/22, 1923/24, 1924/25, 1926/27, 1928, 1929, 1930, 1931, 1932, 1934/35, 1935/36, 1936/37, 1938, 1939, 1940, 1940-42, 1942/43, 1943/44, 1944-46, 1946, 1947, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1955/56, 1956, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1964/65, 1967/68, 1968/69, 1971/72, 1973, 1974/75, 1976, 1976/77, 1978, 1979, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990/91, 1991, 1992, 1995/96, 1996, 1998/99, 2012.
- **Décadas com menos da metade dos gols com autor:** 1920s, 1930s, 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1920s, 1930s, 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 60 edições sem jogos: anos sem página da RSSSF (só o campeão e o vice) e anos em que a página só tem as tabelas. Fonte que resolveria: Amigoe di Curaçao (Delpher) e a F.F.K.
- 1980, 1993, 1994, 1997 e 2000 com jogos incompletos (só a fase final, ou boa parte dos jogos sem placar).
- A Kopa Antiano (Antilhas Holandesas, 1960-2010) fora do cuw-1: torneio regional, fase 4.
- A ESPN não cobre a liga de Curaçao.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/cuw-1.md`):

- CUW1-001 (alta) B classificação (clube perdido) — 2009/10; 2010/11; 2013; 2014; 2015; 2016; 2017; 2018/19; 2019/20; 2021; 2022; 2025/26: RSSSF curacao2013, linha 27: " 7.SV SUBT (Kintjan, Willemstad) 18 4 8 6 15-17 20"; curacao2026: "10.SV SUBT (Kintjan, Willemstad) 18 1 2 15 16-61 5 Relegated"; nedant2010: " 8.SUBT (Kintjan, Willemstad) 20 5 5 10 22-43 2
- CUW1-002 (alta) A/B classificação de edição abandonada — 2023/24: RSSSF curacao2024, linhas 18-29, "Table at abandonment": 1.Jong Colombia 14 j 29, 2.Scherpenheuvel 28, 3.Centro Dominguito 27, 4.Inter Willemstad 26, 5.Jong Holland 23, 6.Victory Boys 18, 7.SUBT 16, 8.Undeba 15, 9.Saliña
- CUW1-003 (media) C datas (ano errado) — 2003/04 (59 jogos); 2006/07 (90); 2010/11 (102): RSSSF curacao2011, nedant07 e nedant04 (datas sem ano; uma temporada por ano) | SUGESTÃO: lista revisao/CCC/datas_ano_errado.csv; fonte: https://www.rsssf.org/tablesc/curacao2011.html; mexer em: coleta/comum-concacaf/rss
- CUW1-004 (media) C data da final (herdada) — 2015; 2017; 2025/26 (provável também 2002/03, 2004/05, 2010/11): RSSSF curacao2015 linha 362 "[Oct 25, Stadion Ergilio Hato, Willemstad]"; curacao2017 linha 355 "[Sep 17, Stadion dr. Antoine Maduro, ...]"; curacao2026 "[May 31, Stadion Ergilio Hato]" (data com estádio no colchete não 
- CUW1-005 (media) B classificação incompleta (fonte com J e pontos) — 1980 (e 1993, 1994): RSSSF nedant80, linhas 38-48: tabela da fase regular com J e pontos dos 8 (Jong Holland 32, S.U.B.T. 27, Undeba 23, Sithoc 22, Victory Boys 19, Jong Colombia 18, Scherpenheuvel 17, Centro Dominguito 10, rebaixado) | SUGE

## 10. Arquivos e comandos

Código em `coleta/cuw-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Curaçao para data/coleta/cuw-1/rsssf/: a lista de campeões (curacaochamp.html) |
| `clubes_cuw.py` | Identidade dos clubes da 1ª divisão de Curaçao: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Curaçao (cuw-1): o campeonato da federação da ilha (C.V.B., hoje F.F.K.), como na lista de campeões |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Curaçao, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Curaçao e grava o pacote em data/coleta/cuw-1/pacote/ e o relatório em docs/coleta/cuw-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Curaçao nas páginas da RSSSF (data/coleta/cuw-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com a ESPN (o ogol entra em 2025 e 2026). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/cuw-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-cuw-1/`.
- Pacote: `data/coleta/cuw-1/pacote/`; relatório: `docs/coleta/cuw-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cuw-1/baixar_rsssf.py
python coleta/cuw-1/importar.py
python coleta/cuw-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py cuw-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

