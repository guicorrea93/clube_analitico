# Campeonato Martinicano (`mtq-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/mtq-1/pacote/`, do código `coleta/mtq-1/` e do relatório `docs/coleta/mtq-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 108, de 1919 a 2025/26; 42 sem jogos.
- **Jogos:** 4461 (4433 com placar); **gols:** 12299; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 65; **artilheiros:** 4 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 105 edições; **tabelas publicadas guardadas para conferência:** 458 linhas.
- **No banco:** ainda não; **último commit do pacote:** fb33efef6.
- **Observação da competição:** 1ª divisão de Martinica (departamento francês de ultramar; Ligue de Football de la Martinique), de 1919 à Régional 1 de 2025/26, uma edição por linha da lista de campeões da RSSSF (105 títulos; 1934 anulado; 1983 e 1986/87 com o campeão desconhecido). De 1923 a 1945 o título saía em geral da final entre o campeão de Fort-de-France e o do resto da ilha; de 1946 a 1950/51, três grupos e um playoff; desde 1951/52 a Division d'Honneur em liga única (Régional 1 desde 2017/18). 1996/97 é a liga das Antilhas, com 6 clubes de Guadalupe. Pontos 3-2-1 (vitória, empate, derrota) até 2008/09, menos 1996/97 a 2001/02, e 4-2-1 desde 2009/10. Até 1998/99 quase tudo só com o campeão, só com a tabela (muitas só com os pontos) ou com os resultados conhecidos; de 1999/00 em diante as rodadas das páginas da RSSSF. A Ligue des Antilles e as copas ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Martinica (mtq-1), uma por linha da lista de campeões da RSSSF (tablesm/martinchamp.html).
Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): as 108 linhas da lista, de 1919 a 2025/26 (105 títulos, 1934
anulado e 1983 e 1986/87 com o campeão desconhecido), 108 edições:

- 1919 a 1922: só os clubes de Fort-de-France ("from 1919-1922, only clubs from Fort-de-France played");
- 1923 a 1933, 1939, 1940, 1944 e 1945: o título sai da final entre o campeão de Fort-de-France (Championnat de la Ville)
  e o do resto da ilha (Championnat de la Commune): a edição tem a final ("Martinique Final"); os resultados soltos dos
  dois campeonatos regionais ficam de fora (são a eliminatória de cada região); 1927: triangular final;
- 1934: anulado com o Intrépide na frente (sem campeão);
- 1935 a 1938: campeonato da ilha inteira, com 1ª e 2ª divisão; 1941 a 1943: liga ou grupos com final;
- 1946 a 1950/51: três grupos (Nord, Sud, Centre) e o "Championship play-off" dos campeões dos grupos;
- 1951/52 em diante: a Division d'Honneur em liga única (Régional 1 desde 2017/18); 1970/71, 1976/77 a 1979/80 e 2020/21
  a 2022/23 com grupos e fase final;
- 1996/97: a liga das Antilhas (6 clubes de Martinica e 6 de Guadalupe; martinguad97.html), que é o título da lista; a liga
  local de Martinica naquele ano foi a 2ª divisão (fica de fora);
- ficam de fora a Ligue des Antilles (2004-2024, martinguadchamp.html), as copas (Coupe de la Martinique, Coupe de France,
  Coupe La Protectrice, Trophée du Conseil Général), as divisões de baixo e as repescagens com elas.

Páginas: martinpre61.html (1919 a 1977/78, um bloco por ano), martinAA.html (1978/79 a 2008/09), martinguad97.html (1996/97)
e as seções de Martinica das páginas das Antilhas Francesas (tablesf/frantAAAA.html, 2009/10 a 2025/26).
```

**Edições:** 108, uma por linha da lista de campeões da RSSSF (`martinchamp.html`, de 1919 a 2025/26: 105 títulos, 1934 anulado e 1983 e 1986/87 com o campeão desconhecido). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira, com as finais entre o campeão de Fort-de-France e o do resto da ilha (1923 a 1945), os grupos com playoff dos anos 1940, a Division d'Honneur (1951/52 em diante; Régional 1 desde 2017/18) e 1996/97, a liga das Antilhas, com 6 clubes de Guadalupe como adversários. Ficam de fora a Ligue des Antilles (2004-2024), as copas (Coupe de la Martinique, Coupe de France, Coupe La Protectrice, Trophée du Conseil Général), as divisões de baixo e as repescagens com elas.

**Clubes:** nomes e identidades no começo de `coleta/mtq-1/clubes_mtq.py` (Aiglon du Lamentin = Aiglon = L'Aiglon; RC Rivière-Pilote = Racing Club (Rivière-Pilote) = RCR Pilote; Rapid Club Lorrain = RC Lorrain; Golden Lion e RC Saint-Joseph separados; JA Trénelle e CO Trénelle separados; o Essor de Le Robert dos anos 1920 e 1930 separado do Essor-Préchotain; os 6 clubes de Guadalupe de 1996/97 com os nomes da glp-1).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2005/06, 2006/07.
- **Edições sem tabela para conferir** (88): 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1982, 1983, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2019/20, 2020/21, 2021/22, 2024/25, 2025/26.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 46): 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1935, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1970/71, 1976/77, 1977/78, 1978/79, 1979/80, 1991/92, 1996/97, 1999/00, 2000/01, 2020/21, 2021/22.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2001/02 (183 de 182), 2002/03 (183 de 182), 2003/04 (184 de 182), 2005/06 (183 de 182), 2006/07 (184 de 182).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 10 | 9 | 44% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 10 | 9 | 11% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 11 | 147 | 1% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 140 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 36 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 15 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 275 | 60% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1804 | 73% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1638 | 97% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 388 | 98% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1919: 3 clubes
- 1920 a 1922: 0 clubes
- 1923 a 1926: 2 clubes
- 1927: 3 clubes
- 1928 a 1933: 2 clubes
- 1934: 0 clubes
- 1935: 4 clubes
- 1936 a 1938: 0 clubes
- 1939 a 1940: 2 clubes
- 1941: 7 clubes
- 1942: 9 clubes
- 1943: 8 clubes
- 1944 a 1945: 2 clubes
- 1946: 15 clubes
- 1947: 14 clubes
- 1948 a 1949: 20 clubes
- 1949/50: 12 clubes
- 1950/51: 10 clubes
- 1951/52 a 1953/54: 8 clubes
- 1954/55: 9 clubes
- 1955/56: 11 clubes
- 1956/57 a 1968/69: 10 clubes
- 1969/70: 6 clubes
- 1970/71: 18 clubes
- 1971/72 a 1975/76: 12 clubes
- 1976/77 a 1979/80: 20 clubes
- 1980/81 a 1986/87: 0 clubes
- 1987/88 a 1988/89: 14 clubes
- 1989/90 a 1990/91: 0 clubes
- 1991/92 a 1992/93: 14 clubes
- 1993/94 a 1995/96: 0 clubes
- 1996/97: 12 clubes
- 1997/98 a 1998/99: 0 clubes
- 1999/00 a 2019/20: 14 clubes
- 2020/21: 16 clubes
- 2021/22: 20 clubes
- 2022/23: 16 clubes
- 2023/24 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1919 a 1922: 
- 1923 a 1933: 3
- 1934: 
- 1935: 3
- 1936 a 1938: 
- 1939 a 1969/70: 3
- 1970/71: 2
- 1971/72 a 1979/80: 3
- 1980/81 a 1986/87: 
- 1987/88 a 1988/89: 3
- 1989/90 a 1990/91: 
- 1991/92 a 1992/93: 3
- 1993/94 a 1995/96: 
- 1996/97: 4
- 1997/98 a 1998/99: 
- 1999/00 a 2001/02: 4
- 2002/03 a 2008/09: 3
- 2009/10 a 2025/26: 4

**Nome oficial:**

- 1919 a 2025/26: Campeonato Martinicano <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1919: só o campeão e o vice
- 1920 a 1922: só o campeão
- 1923 a 1926: jogos incompletos; mata-mata
- 1927: jogos incompletos; pontos corridos
- 1928 a 1933: jogos incompletos; mata-mata
- 1934: só o campeão
- 1935: jogos incompletos; pontos corridos
- 1936 a 1938: só o campeão
- 1939 a 1940: jogos incompletos; mata-mata
- 1941: jogos incompletos; pontos corridos
- 1942 a 1943: jogos incompletos; pontos corridos + mata-mata
- 1944 a 1945: jogos incompletos; mata-mata
- 1946 a 1949/50: jogos incompletos; 3 grupos + pontos corridos
- 1950/51 a 1960/61: jogos incompletos; pontos corridos
- 1961/62 a 1969/70: sem jogos (só a tabela final)
- 1970/71: jogos incompletos; pontos corridos
- 1971/72 a 1975/76: sem jogos (só a tabela final)
- 1976/77 a 1977/78: jogos incompletos; mata-mata
- 1978/79: jogos incompletos; mata-mata + desempate
- 1979/80: jogos incompletos; mata-mata
- 1980/81 a 1986/87: só o campeão
- 1987/88 a 1988/89: sem jogos (só a tabela final)
- 1989/90 a 1990/91: só o campeão
- 1991/92: jogos incompletos; pontos corridos
- 1992/93: sem jogos (só a tabela final)
- 1993/94 a 1995/96: só o campeão
- 1996/97: jogos incompletos; pontos corridos
- 1997/98 a 1998/99: só o campeão
- 1999/00 a 2000/01: jogos incompletos; pontos corridos
- 2001/02 a 2018/19: pontos corridos
- 2019/20: sem jogos (só a tabela final)
- 2020/21: jogos incompletos; pontos corridos
- 2021/22: jogos incompletos; mata-mata
- 2022/23: 2 grupos + pontos corridos
- 2023/24: pontos corridos
- 2024/25 a 2025/26: sem jogos (só a tabela final)

**Fases e grupos de cada edição com mais de uma fase:**

- 1942: Primeira fase (liga); Final (mata_mata, ida_volta)
- 1943: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1946: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1947: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1948: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1949: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1949/50: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1978/79: Final (mata_mata, ida_volta); Desempate do título (mata_mata, jogo_unico)
- 2021/22: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022/23: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 68 edições
- lista de campeões da RSSSF: 37 edições

**Observações das edições:**

- 1919: só o campeão (lista da RSSSF): a página tem só "3 clubs" e "Final: Intrépide beat Club Colonial", sem o placar
- 1920: só o campeão (lista da RSSSF): a página tem só um jogo do Championnat de la Commune ("inofficial?"), que fica de fora
- 1921: só o campeão (lista da RSSSF): a página tem só um jogo do Championnat de la Commune ("inofficial?"), que fica de fora
- 1922: só o campeão (lista da RSSSF): a página tem só a final da Coupe de la Martinique dos clubes "secundários"
- 1923: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1924: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1925: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1926: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1927: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1928: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1929: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1930: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1931: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1932: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1933: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1934: sem jogos: a página diz só que o campeonato foi anulado com o Intrépide na frente do campeonato de Fort-de-France ("needing only a draw against Club Colonial to win"); campeonato anulado (lista da RSSSF: "annulled"; a página: "Championship annulled with Intrépide leading the Fort-de-France championship"), sem título
- 1935: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1936: só o campeão (lista da RSSSF): a página tem só a 2ª divisão e a repescagem com ela, que ficam de fora
- 1937: só o campeão (lista da RSSSF): a página tem só a 2ª divisão e a repescagem com ela, que ficam de fora
- 1938: só o campeão (lista da RSSSF): a página tem só a 2ª divisão e a repescagem com ela, que ficam de fora
- 1939: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1940: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1941: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1942: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1943: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1944: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1945: jogos incompletos: a página tem só a final do campeonato da Martinica (o campeão de Fort-de-France contra o campeão do resto da ilha); os resultados soltos dos campeonatos regionais ficam de fora
- 1946: jogos incompletos: a página tem só os resultados conhecidos dos três grupos ("Known results") e os jogos do "Championship play-off"
- 1947: vice não definido: o play-off do título teve Aigle Sportif, Assaut e Club Franciscain, sem os resultados ("Other participants: Assaut, Club Franciscain"); jogos incompletos: a página tem só os resultados conhecidos dos três grupos ("Known results") e os jogos do "Championship play-off"
- 1948: jogos incompletos: a página tem só os resultados conhecidos dos três grupos ("Known results") e os jogos do "Championship play-off"
- 1949: jogos incompletos: a página tem só os resultados conhecidos dos três grupos ("Known results") e os jogos do "Championship play-off"
- 1949/50: jogos incompletos: a página tem só os resultados conhecidos dos três grupos ("Known results") e os jogos do "Championship play-off"
- 1950/51: jogos incompletos: a página tem só a tabela do Groupe Centre (com parte dos números) e os jogos do "Championship play-off"
- 1951/52: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1952/53: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1953/54: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1954/55: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1955/56: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1956/57: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1957/58: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1958/59: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1959/60: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1960/61: jogos incompletos: a página tem só os resultados conhecidos ("Known results") e a tabela
- 1961/62: só a tabela: a página da RSSSF não tem os jogos
- 1962/63: só a tabela: a página da RSSSF não tem os jogos
- 1963/64: só a tabela: a página da RSSSF não tem os jogos
- 1964/65: só a tabela: a página da RSSSF não tem os jogos
- 1965/66: só a tabela: a página da RSSSF não tem os jogos
- 1966/67: só a tabela: a página da RSSSF não tem os jogos
- 1967/68: só a tabela: a página da RSSSF não tem os jogos
- 1968/69: só a tabela: a página da RSSSF não tem os jogos
- 1969/70: só a tabela: a página da RSSSF não tem os jogos
- 1970/71: jogos incompletos: a página tem só o topo das tabelas dos quatro grupos (só os pontos) e os jogos do playoff dos campeões dos grupos
- 1971/72: só a tabela: a página da RSSSF não tem os jogos
- 1972/73: só a tabela: a página da RSSSF não tem os jogos
- 1973/74: só a tabela: a página da RSSSF não tem os jogos
- 1974/75: só a tabela: a página da RSSSF não tem os jogos
- 1975/76: só a tabela: a página da RSSSF não tem os jogos
- 1976/77: jogos incompletos: a página tem só as tabelas dos dois grupos (só os pontos) e a final
- 1977/78: jogos incompletos: a página tem só as tabelas dos dois grupos (só os pontos) e a final
- 1978/79: jogos incompletos: a página tem só as tabelas dos dois grupos (só os pontos) e a final
- 1979/80: jogos incompletos: a página tem só as tabelas dos dois grupos (só os pontos; o grupo II só com a ordem do 5º em diante) e a final
- 1980/81: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1982: só o campeão (lista da RSSSF; a página martin82 tem só a lista dos participantes e diz "unclear whether season is 1981/82 or 1982/83"; a lista: "[1981/82 or 1982/83?]")
- 1983: campeão desconhecido (lista da RSSSF: "not known"; a lista dá o RC Rivière-Pilote em "1982", 1981/82 ou 1982/83, e esta é a outra das duas temporadas); a Wikipédia fr e o ogol dão o RC Rivière-Pilote, que a RSSSF não confirma
- 1983/84: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1984/85: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1985/86: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1986/87: campeão desconhecido (lista da RSSSF: "not known"); a Wikipédia fr e o ogol dão o Excelsior, que a RSSSF não confirma
- 1987/88: só a tabela: a página da RSSSF não tem os jogos
- 1988/89: só a tabela: a página da RSSSF não tem os jogos
- 1989/90: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1990/91: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1991/92: jogos incompletos: a página tem só a última rodada (26ª) e a tabela final
- 1992/93: só a tabela: a página da RSSSF não tem os jogos
- 1993/94: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1994/95: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1995/96: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1996/97: jogos incompletos: a página não tem as rodadas 1, 7 e 13 nem os placares de parte dos jogos adiados; a tabela final só tem os pontos
- 1997/98: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1998/99: só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada
- 1999/00: jogos incompletos: a página não tem os placares das rodadas 13 e 14 nem os de dois jogos adiados; a tabela é a dos jogos conhecidos (23 ou 24 por clube), na ordem dos totais da France Football (entre colchetes na página)
- 2000/01: jogos incompletos: a página não tem a 22ª rodada ("missing") nem os placares de parte dos jogos adiados ("ppd"); a tabela final é a do campeonato inteiro
- 2019/20: só a tabela: a página da RSSSF não tem os jogos
- 2020/21: jogos incompletos: a página tem só as tabelas dos dois grupos e os jogos da fase final ("Compétition 6 MAJO")
- 2021/22: jogos incompletos: a página tem só as tabelas dos dois grupos e os jogos do mata-mata do título ("Championship Playoff")
- 2024/25: só a tabela: a página da RSSSF não tem os jogos
- 2025/26: só a tabela: a página da RSSSF não tem os jogos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Club Franciscain: 20
- Club Colonial: 19
- Golden Star (Martinica): 16
- La Gauloise de Trinité: 5
- Assaut: 5
- Golden Lion: 5
- RC Rivière-Pilote: 4
- Aiglon du Lamentin: 4
- Intrépide: 3
- Stade Spiritain: 3
- Samaritaine: 3
- Renaissance (Martinica): 3
- Good Luck: 2
- Aigle Sportif: 2
- CS Vauclinois: 2
- Excelsior (Martinica): 2
- US Marinoise: 2
- RC Saint-Joseph: 2
- Eclair (Martinica): 1
- Olympique (Martinica): 1
- US Robert: 1
- Sem campeão: 1934, 1983, 1986/87

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1919 | Intrépide | Club Colonial |
| 1920 | Club Colonial | — |
| 1921 | Club Colonial | — |
| 1922 | Club Colonial | — |
| 1923 | Club Colonial | Stade Spiritain |
| 1924 | Club Colonial | La Gauloise de Trinité |
| 1925 | Intrépide | La Gauloise de Trinité |
| 1926 | Club Colonial | La Gauloise de Trinité |
| 1927 | Golden Star (Martinica) | Club Colonial |
| 1928 | Golden Star (Martinica) | Stade Spiritain |
| 1929 | Golden Star (Martinica) | Stade Spiritain |
| 1930 | Club Colonial | Essor (Le Robert) |
| 1931 | Club Colonial | Essor (Le Robert) |
| 1932 | Stade Spiritain | Golden Star (Martinica) |
| 1933 | Intrépide | Stade Spiritain |
| 1934 | — | — |
| 1935 | Club Colonial | Golden Star (Martinica) |
| 1936 | Golden Star (Martinica) | — |
| 1937 | Golden Star (Martinica) | — |
| 1938 | Club Colonial | — |
| 1939 | Golden Star (Martinica) | Stade Spiritain |
| 1940 | Club Colonial | Club Franciscain |
| 1941 | Club Colonial | Golden Star (Martinica) |
| 1942 | Club Colonial | La Gauloise de Trinité |
| 1943 | Club Colonial | La Gauloise de Trinité |
| 1944 | La Gauloise de Trinité | Club Colonial |
| 1945 | Good Luck | La Gauloise de Trinité |
| 1946 | Aigle Sportif | La Gauloise de Trinité |
| 1947 | Aigle Sportif | — |
| 1948 | Golden Star (Martinica) | Assaut |
| 1949 | Club Colonial | La Gauloise de Trinité |
| 1949/50 | La Gauloise de Trinité | Golden Star (Martinica) |
| 1950/51 | La Gauloise de Trinité | Good Luck |
| 1951/52 | Golden Star (Martinica) | Good Luck |
| 1952/53 | Golden Star (Martinica) | Good Luck |
| 1953/54 | Golden Star (Martinica) | Good Luck |
| 1954/55 | La Gauloise de Trinité | Golden Star (Martinica) |
| 1955/56 | Golden Star (Martinica) | Club Colonial |
| 1956/57 | Good Luck | La Gauloise de Trinité |
| 1957/58 | Golden Star (Martinica) | — |
| 1958/59 | Golden Star (Martinica) | Stade Spiritain |
| 1959/60 | Stade Spiritain | Aiglon du Lamentin |
| 1960/61 | Stade Spiritain | Golden Star (Martinica) |
| 1961/62 | Golden Star (Martinica) | US Robert |
| 1962/63 | Assaut | Stade Spiritain |
| 1963/64 | Club Colonial | Assaut |
| 1964/65 | Club Colonial | Golden Star (Martinica) |
| 1965/66 | Assaut | Club Colonial |
| 1966/67 | Assaut | Club Franciscain |
| 1967/68 | Assaut | Golden Star (Martinica) |
| 1968/69 | Eclair (Martinica) | Assaut |
| 1969/70 | Club Franciscain | Assaut |
| 1970/71 | CS Vauclinois | Assaut |
| 1971/72 | Club Colonial | Club Franciscain |
| 1972/73 | Assaut | CS Vauclinois |
| 1973/74 | CS Vauclinois | Assaut |
| 1974/75 | Samaritaine | Good Luck |
| 1975/76 | Golden Star (Martinica) | RC Rivière-Pilote |
| 1976/77 | Renaissance (Martinica) | RC Rivière-Pilote |
| 1977/78 | Renaissance (Martinica) | Golden Star (Martinica) |
| 1978/79 | Renaissance (Martinica) | RC Rivière-Pilote |
| 1979/80 | La Gauloise de Trinité | Réal Tartane |
| 1980/81 | Samaritaine | — |
| 1982 | RC Rivière-Pilote | — |
| 1983 | — | — |
| 1983/84 | Aiglon du Lamentin | — |
| 1984/85 | Olympique (Martinica) | — |
| 1985/86 | Golden Star (Martinica) | — |
| 1986/87 | — | — |
| 1987/88 | Excelsior (Martinica) | RC Rivière-Pilote |
| 1988/89 | Excelsior (Martinica) | RC Rivière-Pilote |
| 1989/90 | US Marinoise | — |
| 1990/91 | Aiglon du Lamentin | — |
| 1991/92 | Aiglon du Lamentin | US Robert |
| 1992/93 | US Robert | Club Franciscain |
| 1993/94 | Club Franciscain | — |
| 1994/95 | US Marinoise | — |
| 1995/96 | Club Franciscain | — |
| 1996/97 | Club Franciscain | Aiglon du Lamentin |
| 1997/98 | Aiglon du Lamentin | — |
| 1998/99 | Club Franciscain | — |
| 1999/00 | Club Franciscain | Aiglon du Lamentin |
| 2000/01 | Club Franciscain | CS Case-Pilote |
| 2001/02 | Club Franciscain | US Robert |
| 2002/03 | Club Franciscain | CS Case-Pilote |
| 2003/04 | Club Franciscain | RC Rivière-Pilote |
| 2004/05 | Club Franciscain | RC Rivière-Pilote |
| 2005/06 | Club Franciscain | RC Rivière-Pilote |
| 2006/07 | Club Franciscain | RC Rivière-Pilote |
| 2007/08 | RC Rivière-Pilote | Samaritaine |
| 2008/09 | Club Franciscain | RC Rivière-Pilote |
| 2009/10 | RC Rivière-Pilote | Aiglon du Lamentin |
| 2010/11 | Club Colonial | Club Franciscain |
| 2011/12 | RC Rivière-Pilote | Club Franciscain |
| 2012/13 | Club Franciscain | Club Colonial |
| 2013/14 | Club Franciscain | RC Rivière-Pilote |
| 2014/15 | Golden Lion | Club Franciscain |
| 2015/16 | Golden Lion | Club Franciscain |
| 2016/17 | Club Franciscain | Golden Lion |
| 2017/18 | Club Franciscain | Golden Lion |
| 2018/19 | Club Franciscain | Golden Lion |
| 2019/20 | Samaritaine | Essor-Préchotain |
| 2020/21 | Golden Lion | Samaritaine |
| 2021/22 | Golden Lion | Club Franciscain |
| 2022/23 | Golden Lion | Club Franciscain |
| 2023/24 | Club Franciscain | Samaritaine |
| 2024/25 | RC Saint-Joseph | Club Franciscain |
| 2025/26 | RC Saint-Joseph | Club Franciscain |

**Rebaixados marcados na classificação:** 158 em 51 edições (só onde a tabela publicada marca a queda); quem mais caiu: US Robert (9), Good Luck (8), Olympique (Martinica) (7), Excelsior (Martinica) (7), Stade Spiritain (7).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1942: Club Franciscain +1
- 1942: Stade Spiritain +1
- 1999/00: Rapid Club Lorrain -2
- 2004/05: Etoile de Basse-Pointe +1
- 2008/09: Essor-Préchotain -1
- 2008/09: Anses d'Arlet FC -1
- 2009/10: Club Franciscain -3
- 2011/12: Etoile de Basse-Pointe -1
- 2012/13: Essor-Préchotain -1
- 2014/15: Club Colonial -1
- 2014/15: Samaritaine -3
- 2015/16: Excelsior (Martinica) -1
- 2015/16: US Marinoise -1
- 2016/17: New Club (Martinica) -1
- 2017/18: New Star (Martinica) -1
- 2018/19: Samaritaine -1
- 2018/19: RC Saint-Joseph -1
- 2020/21: RC Rivière-Pilote -1
- 2021/22: Samaritaine -1
- 2021/22: Essor-Préchotain -1
- 2021/22: Eclair (Martinica) -2
- 2021/22: UJ Monnérot -1
- 2022/23: Good Luck -1
- 2023/24: Golden Lion -1
- 2023/24: RC Saint-Joseph -2
- 2023/24: US Riveraine -10
- 2024/25: Golden Star (Martinica) -1
- 2024/25: CS Case-Pilote -2
- 2025/26: US Robert -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mtq-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **martinpre61 · 913:** «Club  Colonial» → «Club Colonial»: dois espaços no meio do nome

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2009/10 · frant2010:1478:** [wo_v, gm = None, gv = None] vitória dada ao Club Colonial ("awarded 0-0 win to Club Colonial"; abandonado com 2-4 aos 75'), como a tabela conta
- **2023/24 · frant2024:980:** [vale o placar de campo, gm = 0, gv = 1] abandonado com 0-1 aos 85' ("result presumably to stand"); a tabela da página conta o 0-1 ("under assumption result of abandoned match May 18 stood")

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 21)

- **1923:** Club Colonial 4-1 Stade Spiritain (Final, rsssf:martinpre61:117) 
- **1924:** Club Colonial 4-0 La Gauloise de Trinité (Final, rsssf:martinpre61:127) em Fort-de-France
- **1925:** La Gauloise de Trinité 2-4 Intrépide (Final, rsssf:martinpre61:135) em Trinité; na prorrogação ("aet")
- **1926:** Club Colonial 3-0 La Gauloise de Trinité (Final, rsssf:martinpre61:143) 
- **1927:** Golden Star (Martinica) 2-0 Club Colonial (Fase final, rsssf:martinpre61:164) 
- **1927:** Club Colonial 1-0 La Gauloise de Trinité (Fase final, rsssf:martinpre61:165) 
- **1927:** Golden Star (Martinica) 9-2 La Gauloise de Trinité (Fase final, rsssf:martinpre61:166) 
- **1928:** Golden Star (Martinica) 3-1 Stade Spiritain (Final, rsssf:martinpre61:175) 
- **1929:** Golden Star (Martinica) 2-1 Stade Spiritain (Final, rsssf:martinpre61:183) 
- **1930:** Club Colonial 5-0 Essor (Le Robert) (Final, rsssf:martinpre61:191) 
- **1931:** Club Colonial 2-0 Essor (Le Robert) (Final, rsssf:martinpre61:199) 
- **1932:** Stade Spiritain 2-1 Golden Star (Martinica) (Final, rsssf:martinpre61:219) o primeiro título de um clube de fora de Fort-de-France
- **1933:** Intrépide 3-1 Stade Spiritain (Final, rsssf:martinpre61:237) 
- **1939:** Golden Star (Martinica) 0-0 Stade Spiritain (Final, rsssf:martinpre61:296) o 1º jogo da final ("replay after 0-0 draw")
- **1939:** Golden Star (Martinica) 2-0 Stade Spiritain (Final, rsssf:martinpre61:296) o jogo de desempate da final ("replay")
- **1940:** Club Colonial 7-0 Club Franciscain (Final, rsssf:martinpre61:323) 
- **1942:** Club Colonial 1-1 La Gauloise de Trinité (Final, rsssf:martinpre61:373) 
- **1942:** Club Colonial 2-0 La Gauloise de Trinité (Final, rsssf:martinpre61:374) o jogo de desempate da final ("Replay")
- **1943:** Club Colonial None-None La Gauloise de Trinité (Final, rsssf:martinpre61:407) W.O.: a Gauloise não conseguiu formar um time ("Gauloise unable to raise a team")
- **1944:** La Gauloise de Trinité 2-1 Club Colonial (Final, rsssf:martinpre61:422) 
- **1945:** Good Luck 2-0 La Gauloise de Trinité (Final, rsssf:martinpre61:472) 

### Divergências entre fontes já explicadas (`EXPLICACOES`, 89)

- **1919:** só os clubes de Fort-de-France ("3 clubs"); a página tem só "Final: Intrépide beat Club Colonial", sem o placar: o Club Colonial é o vice
- **1923:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1924:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1925:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1926:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1928:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1929:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1930:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1931:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1933:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1944:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1945:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1927:** o campeonato de Fort-de-France foi anulado (Club Colonial x Golden Star abandonado depois que o Club Colonial foi todo expulso; o Good Luck não jogou com o Intrépide) e o Club Colonial e o Golden Star, empatados, foram os dois à final, que virou um triangular com a Gauloise ("Final Triangular"): a classificação é a do triangular
- **1932:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1932:** o Stade Spiritain foi o primeiro campeão de fora de Fort-de-France
- **1934:** campeonato anulado com o Intrépide na frente do campeonato de Fort-de-France: sem campeão, sem jogos e sem classificação
- **1935:** campeonato da ilha inteira, com 1ª e 2ª divisão: a 1ª teve 4 clubes; a página tem a tabela do meio do campeonato (6 jogos, só os pontos), 3 jogos depois dela e o topo da tabela final (Club Colonial e Golden Star): a classificação é a tabela do meio do campeonato, que já tem os dois primeiros da tabela final em 1º e 2º
- **1939:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1939:** a final teve dois jogos (0-0 e Golden Star 2-0 no desempate, "replay after 0-0 draw")
- **1940:** o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- **1940:** a página diz que outras fontes dão o Club Franciscain como campeão da Commune (é o finalista)
- **1941:** liga única de 7 clubes em turno único; a página tem 7 dos 21 jogos e a tabela final completa ("3 points for win, 2 for draw, 1 for defeat"; "NB: total goal difference +6"): a classificação é a tabela
- **1942:** dois grupos da 1ª divisão (West e East) e a final entre os campeões (1-1 e Club Colonial 2-0 no desempate); a página tem 6 jogos do grupo West, as tabelas dos dois grupos (a do West sem os gols; a do East com os gols só dos dois primeiros) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos
- **1943:** grupos A (6 clubes) e B (3; o grupo C foi cancelado, "cancelled due to transportation problems"); a página tem parte dos jogos e só a linha do 1º de cada grupo; a final foi W.O. para o Club Colonial ("Gauloise unable to raise a team"): a classificação são os dois finalistas, e os outros clubes dos jogos conhecidos ficam fora
- **1946:** três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- **1948:** três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- **1949:** três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- **1949/50:** três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- **1947:** três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- **1947:** o vice não é conhecido: o play-off do título ("Championship play-off: Aigle Sportif champions; Other participants: Assaut, Club Franciscain") não tem os jogos; o Assaut e o Club Franciscain (campeões dos grupos Nord e Sud) ficam logo abaixo do campeão, sem ordem e sem ser vice, e depois o Groupe Centre ("Final Ranking"), com o Good Luck, que não jogou o play-off (revisão de 24/12, MTQ1-003; D-02 e D-31)
- **1950/51:** três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- **1950/51:** a tabela do Groupe Centre tem os números só do 1º, os gols dos três primeiros e os pontos de todos, com um erro que a própria página aponta ("point totals apparently contain error")
- **1951/52:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1952/53:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1955/56:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1956/57:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1958/59:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1959/60:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1960/61:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1953/54:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1953/54:** a tabela final tem só a ordem, com o 3º ao 5º empatados (".Club Colonial, Gauloise, Stade Spiritain"), na ordem da página
- **1954/55:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1954/55:** o SC Lamentin está num resultado conhecido (Gauloise 5-1 SC Lamentin), mas não na tabela final: fica fora da classificação
- **1957/58:** Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- **1957/58:** a tabela final tem só o 1º, o 5º, o 9º e o 10º ("Final placings"): a classificação são esses quatro, com a posição da página
- **1961/62:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1962/63:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1963/64:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1964/65:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1965/66:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1966/67:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1967/68:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1968/69:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1971/72:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1972/73:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1973/74:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1974/75:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1975/76:** só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- **1969/70:** o CS Vauclinois, o Stade Spiritain, o Eclair e o Olympique foram desclassificados no meio do campeonato; a tabela final tem só os 6 que ficaram, só com os pontos: a classificação é ela; a tabela depois de 15 rodadas ("Table after 15 rounds", com os 10) não entra
- **1970/71:** 4 grupos de 11 clubes e o playoff dos campeões dos grupos; a página tem só os 4 ou 5 primeiros de cada grupo (só os pontos; os outros clubes só pelo nome, "other entrants") e os 6 jogos do playoff, com a tabela: a classificação é a tabela do playoff e depois os outros dos grupos, pelos pontos; a tabela do playoff conta 2 pontos por vitória e 1 por empate
- **1976/77:** dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos
- **1977/78:** dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos
- **1979/80:** dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos
- **1978/79:** dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos
- **1978/79:** os dois jogos da final terminaram 1-1, e o jogo extra ("Playoff") também, decidido nos pênaltis (Renaissance 4-3)
- **1982:** a lista dá o RC Rivière-Pilote em "1982", sem saber se é 1981/82 ou 1982/83 ("[1981/82 or 1982/83?]"); a página tem só os participantes
- **1983:** campeão desconhecido ("not known"): é a outra das duas temporadas de 1981/82 e 1982/83 (a de "1982" é do RC Rivière-Pilote); sem jogos e sem classificação; a Wikipédia fr e o ogol dão o RC Rivière-Pilote, que fica na observação (D-217 A)
- **1986/87:** campeão desconhecido ("not known"): sem jogos e sem classificação; a Wikipédia fr e o ogol dão o Excelsior, que fica na observação (D-217 A)
- **1987/88:** só a tabela depois de 25 das 26 rodadas, só com os jogos e os pontos, com posições empatadas sem número; a página: "NB: Excelsior won championship"
- **1988/89:** só a tabela final, só com os jogos e os pontos
- **1991/92:** a página tem só a 26ª rodada e a tabela final completa ("3 points for win, 2 for draw, 1 for loss")
- **1991/92:** a linha do RC Arlésien ("7.RC Arlesian 26 10 4 10 25-34 50") soma 24 jogos em 26: é a linha da página que não fecha, e não um bônus de pontos; fica sem ajuste, com a nota (MTQ1-010)
- **1992/93:** só a tabela final completa (3-2-1); a linha do Espoir ("6.Espoirs 25 11 4 11") soma 26 jogos em 25, que fica na nota (MTQ1-010)
- **1996/97:** o título da lista (Club Franciscain) é o da liga das Antilhas ("combined first level of Guadeloupe and Martinique"), com 6 clubes de Martinica e 6 de Guadalupe (Arsenal, Etoile, Racing, Red Star, Siroco e CS Bouillante); a liga local de Martinica foi a 2ª divisão ("Antilles Second Division Group 2") e fica de fora, como a 2ª divisão de Guadalupe
- **1996/97:** a página não tem as rodadas 1, 7 e 13, tem só 2 jogos da 3ª e não tem o placar de 10 jogos adiados; a tabela final só tem os pontos: a classificação é ela; a pontuação 4-2-1 é presumida (a de Guadalupe e a da Martinica de 1999/00 a 2001/02)
- **1999/00:** a página não tem os placares das rodadas 13 e 14 ("[home win?]", "[draw?]") nem os de 2 jogos adiados; a tabela da página fecha com os jogos conhecidos e vem na ordem dos totais da France Football (entre colchetes, "[87]"): a classificação é a ordem da tabela
- **2000/01:** a página não tem a 22ª rodada ("missing") nem os placares de parte dos jogos (adiados, "ppd", ou sem resultado): são 158 dos 182 jogos; a tabela final é a do campeonato inteiro (26 jogos): a classificação é ela
- **2001/02:** Rapid Club Lorrain x US Robert (2-0) foi anulado e jogado de novo (1-1); Stade Spiritain x US Ducos e Emulation x US Robert foram dados sem gols ("awarded 0-0 win"), como a tabela conta
- **2002/03:** New Club x Club Franciscain (1-2) foi anulado por jogadores irregulares e jogado de novo (0-1, 14 de maio)
- **2003/04:** Golden Star x Club Franciscain (1-3) e Santana x Club Colonial (0-0) foram anulados e jogados de novo; três jogos foram dados fora de campo ("awarded"), com o placar oficial na tabela
- **2003/04:** a página dá o mesmo dia (25 de abril) ao jogo de novo de Golden Star x Club Franciscain e a US Robert x Club Franciscain: fica como a página
- **2005/06:** a tabela da página tem os gols de 7 clubes diferentes da soma dos jogos, e ela mesma dá a soma entre colchetes ("goal records between square brackets based on reported results": RC Rivière-Pilote [61-21?], Aiglon [45-33?], RC Saint-Joseph [29-30?], Golden Star [27-29?], Eclair [21-41?], Silver Star [17-49?] e CS Vauclinois [18-67?]): os jogos fecham com os números entre colchetes
- **2019/20:** campeonato abandonado (pandemia de covid-19) depois de 15 rodadas, com o título dado à Samaritaine, como a lista: só a tabela da parada ("Table at abandonment")
- **2020/21:** dois grupos de 8 e a fase final ("Compétition 6 MAJO") com os três primeiros de cada grupo, em turno único contra os do outro grupo; a página tem só as tabelas dos grupos e os 9 jogos da fase final: a classificação é a tabela da fase final e depois os dois grupos juntos, pelos pontos
- **2021/22:** dois grupos de 10 e o mata-mata do título ("Championship Playoff", com os três primeiros de cada grupo); a página tem só as tabelas dos grupos e os 5 jogos do mata-mata: a classificação vai pela fase alcançada e, dentro dela, pelos pontos dos grupos; a repescagem com a 2ª divisão fica de fora
- **2022/23:** dois grupos de 8 e depois a Poule Haute (os três primeiros de cada grupo, que levam os pontos da 1ª fase) e a Poule Basse (os outros 10, que levam os resultados entre eles da 1ª fase): a classificação é a ordem das tabelas da Poule Haute e da Poule Basse, com os números de todos os jogos
- **2006/07:** o Réveil Sportif tem 33-21 na tabela e 35-23 nos jogos; a página dá outros gols entre parênteses para 8 clubes ("differently reported goal records"), mas não para ele, e Assaut 2-2 Réveil Sportif é "[inferred; reported 2-1]": a diferença é da página
- **2009/10:** Club Franciscain x Club Colonial (12/03/2010) foi abandonado com 2-4 e dado ao Club Colonial sem gols ("awarded 0-0 win"), como a tabela conta; a tabela não tira os 2 pontos do Club Franciscain pelo jogador irregular contra o mesmo Club Colonial (30/10/2009): fica a ordem da tabela
- **2023/24:** Aiglon x RC Saint-Joseph (18/05/2024) foi abandonado com 0-1 aos 85'; a tabela da página conta o 0-1 ("under assumption result of abandoned match May 18 stood")

### Identidade dos clubes

Regras em `coleta/mtq-1/clubes_mtq.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Martinica: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesm/martinchamp.html, em data/coleta/mtq-1/rsssf/: o nome e a cidade de cada campeão), as tabelas das páginas de
2001/02 em diante, que trazem a cidade ("Club Péléen (Morne Rouge)"), e as notas da martinpre61.html:
- Club Franciscain (Le François) = Franciscain = C. Franciscain = Cl. Franciscain = "Club Françiscain", "Club Francisain"
  (erros de digitação); o Stade Franciscain (1949, Groupe Sud) é outro clube;
- Club Colonial (Fort-de-France) = "Club Colonal", "Club Ciolonial" (1952/53, erros de digitação);
- Aiglon du Lamentin = Aiglon = Aiglons = L'Aiglon = "Aiglon (Le Lamartin)" (1999/00, erro de digitação);
- La Gauloise de Trinité = Gauloise (a lista: "Gauloise (Trinité)"; a página de 1982: "La Gauloise [Trinite]"); a La Gauloise
  de Basse-Terre (Guadalupe) é outro clube;
- RC Rivière-Pilote = Racing Club (Rivière-Pilote) = RCR Pilote = Rivière-Pilote = RC Riv.-Pilote = "CS Rivière-Pilote" (2007/08,
  num jogo); o Racing Club de Fort-de-France (1949 a 1952/53, "Racing Club Fort-de-France") é outro: Racing Club (Martinica);
- RC Saint-Joseph = RCS Joseph = RC St-Joseph = Saint-Joseph = St Joseph; o Golden Lion (Saint-Joseph) = Golden Lion FC é outro
  clube da mesma cidade (a lista separa os dois);
- CS Case-Pilote = Case-Pilote = CSC Pilote = C.S. Case Pilote = "US Case Pilote" (2000/01, num jogo);
- Rapid Club Lorrain = RC Lorrain = Lorrain = "Lorraine" (2001/02) = Rapid Club (1949 e 1949/50, Groupe Nord; a página de
  1965/66: "RC (Rapid Club) Lorrain promoted");
- Essor-Préchotain (Le Prêcheur) = Essor (de 1956/57 em diante; a página de 1956/57: "Essor Préchotain"); o Essor de 1924 a
  1932, campeão do Championnat de la Commune, é "Essor (Le Robert)" na página de 1924 e fica à parte: Essor (Le Robert);
- Excelsior (Martinica) = Excelsior (Fort-de-France na lista e nos anos 1940; Schoelcher nos anos 2010);
- Etoile de Basse-Pointe = Etoile = AS Etoile (Basse-Pointe) (de 1976/77 em diante); o Etoile de 1996/97 é o de Guadalupe;
- Réal Tartane (Trinité) = AC Real Tartane = Real Tartane = Réal de Tartane; RC Arlésien (Les Anses-d'Arlet) = RC Arlesian =
  Arlesien; o Anses d'Arlet FC (2008/09, fusão do RC Arlésien com o AS Gallochat) fica à parte;
- Santana (Martinica) (Sainte-Anne) = Santana Club = Santana FC; Renaissance (Martinica) (Sainte-Anne; a nota da RSSSF de que o
  Sainte-Anne Cap 110 seria o novo nome não entra: o Cap 110 só aparece na copa);
- US Diamantinoise = Diamantinoise = "US Diamantinois", "US Diamantoise", "US Diamantonoise" (erros de digitação); Réveil
  Sportif (Gros-Morne) = Réveil-Sportif = "Reveil Sportiv"; Club Péléen (Morne-Rouge) = Peléen; Espoir de Sainte-Luce =
  Espoir = Espoirs; SC Lamentinois = SC Lamentin; AC Vert-Pré = AS Vert-Pré = Vert-Pré; UJ Monnérot = Union des Jeunes
  Monnérot (Robert); US Ducos = US Ducos Durivage = Ducos Durivage = Ducos; Stade Spiritain (Saint-Esprit) = Stade
  Spiritaine = St. Spiritaine = Spiritain = "Stade Soiritain"; Golden Lion = Golden Lion FC;
- separados por falta de fonte que os ligue: JA Trénelle (1987/88 a 1992/93) e CO Trénelle (2019/20 em diante); FR Durivage
  (1992/93) e US Ducos; US Robert e UJ Monnérot (os dois de Le Robert);
- homônimo de clube do banco (ou de Guadalupe, a glp-1) leva o país: Golden Star, Eclair, Excelsior, Racing Club, Santana,
  New Club, New Star, Olympique, Renaissance e Avenir (Martinica);
- 1996/97 (a liga das Antilhas, martinguad97): os 6 clubes de Guadalupe entram como adversários, país GLP, com o nome que a
  coleta da glp-1 usa: Arsenal (Guadalupe) = "Asenal", Racing Club (Guadalupe) = Racing, Red Star (Guadalupe), Etoile de
  Morne-à-l'Eau = Etoile, Siroco = Sirocco, CS Bouillante = Bouillante.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (42) e com parte dos jogos (46):** 22 só com o campeão (1919 a 1922, 1936 a 1938, 1980/81 a 1986/87, 1989/90, 1990/91, 1993/94 a 1995/96, 1997/98 e 1998/99; 1934 anulado; 1983 e 1986/87 com o campeão desconhecido); 20 só com a tabela final (1961/62 a 1975/76, menos 1970/71, quase todas só com os jogos e os pontos; 1987/88, 1988/89, 1992/93, 2019/20, 2024/25 e 2025/26); 15 só com a final (ou o triangular de 1927) entre o campeão de Fort-de-France e o do resto da ilha; 31 com parte dos jogos (os resultados conhecidos de 1935 a 1960/61, os playoffs e as finais de 1970/71 e 1976/77 a 1979/80, 1991/92, 1996/97, 1999/00, 2000/01, 2020/21 e 2021/22). Das 20 edições com todos os jogos (2001/02 a 2018/19, 2022/23 e 2023/24), 18 fecham com as tabelas da página; 2005/06 e 2006/07 têm divergências da própria página (explicadas abaixo).
- **Edições sem jogos** (42): 1919, 1920, 1921, 1922, 1934, 1936, 1937, 1938, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1980/81, 1982, 1983, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95, 1995/96, 1997/98, 1998/99, 2019/20, 2024/25, 2025/26.
- **Décadas com menos da metade dos gols com autor:** 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Sem jogos: 22 edições só com o campeão (1919 a 1922, 1936 a 1938, 1980/81 a 1986/87, 1989/90, 1990/91, 1993/94 a 1995/96, 1997/98 e 1998/99; 1934 anulado; 1983 e 1986/87 com o campeão desconhecido, e a alternativa da Wikipédia fr e do ogol na observação, D-217 A) e 20 só com a tabela final, quase todas só com os jogos e os pontos (1961/62 a 1975/76 menos 1970/71, 1987/88, 1988/89, 1992/93, 2019/20, 2024/25 e 2025/26). O ogol do cache tem 182 jogos de 2024/25 e 177 de 2025/26, sem ordem de importar. Fonte que resolveria: a Ligue de Football de la Martinique, o France-Antilles da época (Archives de Martinique) ou a France Football, que a página de 1999/00 já cita.
- Com parte dos jogos (46 edições): as 15 finais Ville x Commune (1923 a 1945, sem os campeonatos regionais), os resultados conhecidos de 1935 a 1960/61, as finais e os playoffs de 1970/71 e 1976/77 a 1979/80, 1991/92 (só a última rodada), 1996/97 (sem as rodadas 1, 7 e 13), 1999/00, 2000/01 e as fases finais de 2020/21 e 2021/22. As tabelas só com pontos são lidas por tabelas_ordem (ler_rsssf.py) e _tabela_pagina (importar.py). Não há gols com autor, hora, estádio nem cartões; os artilheiros vêm das linhas 'Topscorer' de 2005/06, 2007/08, 2008/09 e 2021/22, conferidas com a Wikipédia fr (o de 1991/92 saiu: uma fonte só, D-75). 1946 a 1949/50: os jogos levam o grupo da página (Nord, Sud, Centre). 1947: sem vice (o play-off do título não tem os jogos). Os "drw" entram como empate sem placar conhecido, e as datas com intervalo ficam com "data entre ...".
- Rebaixados (158): de 1951/52 a 1978/79 pela linha de corte da tabela (CORTE_REBAIXA) e mais 6 da página (1952/53, 1953/54 e 1957/58: tabelas cortadas por " ." e perdedores da repescagem); 2012/13 sem rebaixar Bélimois e Marinoise. Mando de 7 jogos (2011/12 a 2013/14) pelo ogol; em 8 jogos fica o placar da RSSSF, com o do ogol na observação.
- Identidades a confirmar: o Essor (Le Robert) dos anos 1920 e 1930 contra o Essor-Préchotain; JA Trénelle (anos 1980 e 1990) contra CO Trénelle (2019/20 em diante); FR Durivage (1992/93) contra US Ducos; o Rapid Club de 1949 e 1949/50 como o Rapid Club Lorrain; Excelsior de Fort-de-France e de Schoelcher como um clube só. Os 6 clubes de Guadalupe de 1996/97 usam os nomes da glp-1, e a glp-1 usa os nomes daqui para os 6 da Martinica (Aiglon du Lamentin, RC Rivière-Pilote e Rapid Club Lorrain, acertados na integração de 23/12).
- Ficam fora: a Ligue des Antilles (2004-2024, martinguadchamp.html), as copas, a 2ª divisão (e a liga local de 1996/97, que foi a 2ª divisão das Antilhas) e as repescagens. A ESPN não cobre a liga. O ogol tem a Liga Martinica de 1996/97 a 2026/27 (/competicao/liga-martinica; a edição 2025/26 é /edicao/liga-martinica-2025-26/206445, sem os clubes no HTML estático, e a 2026/27 redireciona com 301), só para os escudos, a baixar pelo agente principal.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mtq-1.md`):

- MTQ1-001 (alta) B rebaixados (faltam: linha de corte) — 1951/52; 1955/56; 1956/57; 1958/59 a 1968/69; 1970/71 a 1978/79: RSSSF martinpre61 e martin79: as tabelas finais têm a linha "-----" de corte (ex.: 1968/69: "8.Stade Spiritain 18 32 / ---- / 9.Good Luck 18 31 / 10.US Robert 18 23"; de 1976/77 a 1978/79 dois grupos com a linha depois d
- MTQ1-002 (alta) B rebaixados (a mais) — 2012/13: RSSSF frant2013 (Martinica, 2ª versão da tabela, no fim da página): "11.CS Bélimois ... 53 / 12.US Marinoise ... 50" sem "Relegated" e a nota "it was decided to keep 14 clubs in the league; therefore, Bélimois and Marino
- MTQ1-003 (alta) A vice / B classificação (D-02) — 1947: RSSSF martinpre61, bloco de 1947: "Final Ranking 1.Aigle Sportif 2.Good Luck 3.Intrépide ..." é a do Groupe Centre; o título saiu do "Championship play-off: Aigle Sportif champions; Other participants: Assaut, Club Franc
- MTQ1-004 (media) A campeão (edição sem campeão x 2ª fonte) — 1983; 1986/87: Wikipédia fr (Palmarès e Bilan par club): "1983 : Racing Club de Rivière-Pilote" (5 títulos: 1982, 1983, 2008, 2010 e 2012) e "1987 : Excelsior" (3 títulos: 1987, 1988 e 1989). Os artigos do RC Rivière-Pilote na fr (info
- MTQ1-005 (media) C mando (ogol) — 2011/12; 2012/13; 2013/14: ogol (cache da coleta, só usado para os escudos): os jogos de 23/10/2011, 05/01/2013 e 04/12/2013 são Golden Lion x RC Rivière-Pilote, Aiglon x Golden Star e US Robert x RC Rivière-Pilote, o que desfaz os 3 mandos repeti
- MTQ1-006 (media) C placar (ogol) — 2011/12; 2012/13; 2013/14; 2014/15; 2023/24: ogol: 4-2, 1-0, 1-0, 3-0; 3-1; 4-0; 4-1; 6-1. Dos 1.106 jogos casados (2011/12 a 2014/15, 2017/18 e 2021/22 a 2023/24), 1.095 têm o mesmo placar; dos 11 diferentes, 3 são W.O. que o ogol mostra com o placar de campo (202
- MTQ1-007 (media) D artilheiros (D-75) — 1991/92: D-75: artilheiro só com duas fontes que se conferem. Os outros 4 anos têm a 2ª fonte e batem: Wikipédia fr (infobox "meilleur buteur") 2005/06 Patrick Louis 25, 2007/08 Patrick Louis 18, 2008/09 Patrick Louis e Léonel Pa
- MTQ1-008 (media) B fases (grupos fundidos) — 1946; 1947; 1948; 1949; 1949/50: RSSSF martinpre61: cada ano de 1946 a 1950/51 tem "Groupe Nord", "Groupe Sud" e "Groupe Centre" com os resultados conhecidos e o "Championship play-off" dos campeões dos grupos (ex.: o bloco de 1948) | SUGESTÃO: "Primeir
- MTQ1-009 (baixa) C datas (intervalo, decisão de 23/12) — 1999/00 a 2025/26 (cerca de 116 linhas de data): Decisão do Guilherme de 23/12 (docs/coleta/pedidos-concacaf.md, "Pendências da revisão", item 1): nas 41 ligas, o jogo fica sem data e com "data entre dd/mm/aaaa e dd/mm/aaaa (a página dá só o intervalo)" na observação. 
- MTQ1-010 (baixa) B pontuação e textos — 1919 a 1945 e 1980/81 a 1998/99 (edições sem tabela); 1919; 1986/87; 1991/92; 1992/93: RSSSF martin92: "7.RC Arlesian 26 10 4 10 25-34 50" (10+4+10 = 24 jogos em 26: é a linha da página que não fecha, não um bônus); martin93: "6.Espoirs 25 11 4 11" (26 em 25); martinpre61: 1919 "3 clubs" | SUGESTÃO: pontua

## 10. Arquivos e comandos

Código em `coleta/mtq-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Martinica para data/coleta/mtq-1/rsssf/: a lista de campeões |
| `clubes_mtq.py` | Identidade dos clubes da 1ª divisão de Martinica: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Martinica (mtq-1), uma por linha da lista de campeões da RSSSF (tablesm/martinchamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Martinica, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Martinica e grava o pacote em data/coleta/mtq-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Martinica nas páginas da RSSSF (data/coleta/mtq-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/aru-1/). Na Martinica não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/mtq-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-mtq-1/`.
- Pacote: `data/coleta/mtq-1/pacote/`; relatório: `docs/coleta/mtq-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mtq-1/baixar_rsssf.py
python coleta/mtq-1/importar.py
python coleta/mtq-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py mtq-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

