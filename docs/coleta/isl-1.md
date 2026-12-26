# Campeonato Islandês — coleta de dados

Gerado por `python coleta/isl-1/importar.py`. Pacote em `data/coleta/isl-1/pacote/`.

**Edições:** 115, de 1912 a 2026: os títulos da lista da RSSSF (ijschamp.html), um por ano. A 1ª divisão é a Úrvalsdeild (a "Besta deild karla" desde 2022). 1913 e 1914 só com o campeão (o Fram foi o único inscrito); 1929 em eliminatória de duas derrotas; 1953 em dois grupos e a final; 2020 interrompido pela covid (o Valur declarado campeão pela média de pontos). Ficam de fora as barragens com a 2ª divisão (1968, 1969, 1975 e 1976) e 2027.

**Total:** 6538 jogos (6247 com data, 6012 com rodada), 20527 gols (10215 com autor), 32 clubes. Sem a ESPN e sem o football-data (não têm a liga islandesa): sem cartões.

**Fontes:**
- ogol (zerozero: "liga-islandesa"): base dos jogos em 1955, 1956 e desde 1970, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as outras edições vêm vazias); calendários em `data/cache/ogol-isl-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1912 a 1954 e de 1957 a 1969; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas), as fichas dos desempates e da final de 1953 e os {{OneLegResult}} de 1929;
- RSSSF: a ijshist.html (as tabelas de 1912 a 1998, os desempates e os jogos de 1929), a página de cada temporada desde 1955 (tablesi/ijs55.html a ijs2026.html: as tabelas desde 1999, os jogos rodada a rodada com a data e os autores dos gols, de 1982 a 2010 e desde 2019; nos anos sem o ogol, a rodada, a data e o 3º placar dos jogos da matriz; nos do ogol, voto na conferência), a lista de campeões (ijschamp.html) e a de artilheiros (ijstops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (até 1954 não havia 2ª divisão: ninguém caiu). Pontos: 2 por vitória até 1983, 3 desde 1984. Os desempates depois da tabela entre clubes da 1ª divisão (título, rebaixamento, vaga europeia) ficam na fase "Desempate", fora dos números da liga.

**Formatos:** de 1912 a 1954, turno único em Reykjavík, com 1 a 6 clubes; turno e returno desde 1959 (7 clubes em 1969, 8 de 1970 a 1975, 9 em 1976, 10 de 1977 a 2007, 12 desde 2008). Desde 2022, 22 rodadas e depois o grupo do título e o de rebaixamento (6 clubes cada, 5 rodadas, com os pontos da fase regular). 2020: parado depois de 18 rodadas e decidido pela média de pontos por jogo.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 118 tabelas, confronto direto em 0, número de vitórias em 2, média de pontos por jogo em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1912 | 3 | 4 | 9 | 0 | 1 / 1 | KR | — |
| 1913 | 1 | 0 | 0 | 0 | 0 / 0 | Fram | — |
| 1914 | 1 | 0 | 0 | 0 | 0 / 0 | Fram | — |
| 1915 | 3 | 3 | 17 | 0 | 2 / 0 | Fram | — |
| 1916 | 3 | 4 | 17 | 0 | 2 / 0 | Fram | — |
| 1917 | 3 | 3 | 15 | 0 | 2 / 0 | Fram | — |
| 1918 | 4 | 6 | 33 | 0 | 0 / 2 | Fram | — |
| 1919 | 4 | 6 | 22 | 0 | 2 / 0 | KR | — |
| 1920 | 3 | 3 | 17 | 0 | 2 / 0 | Víkingur Reykjavík | — |
| 1921 | 3 | 3 | 16 | 0 | 2 / 0 | Fram | — |
| 1922 | 3 | 3 | 12 | 0 | 2 / 0 | Fram | — |
| 1923 | 4 | 6 | 25 | 0 | 2 / 0 | Fram | — |
| 1924 | 4 | 6 | 24 | 0 | 0 / 2 | Víkingur Reykjavík | — |
| 1925 | 4 | 6 | 19 | 0 | 0 / 2 | Fram | — |
| 1926 | 5 | 11 | 60 | 0 | 2 / 0 | KR | — |
| 1927 | 4 | 6 | 21 | 0 | 2 / 0 | KR | — |
| 1928 | 3 | 3 | 15 | 0 | 2 / 0 | KR | — |
| 1929 | 6 | 10 | 38 | 0 | 0 / 0 | KR | — |
| 1930 | 5 | 10 | 48 | 0 | 2 / 0 | Valur | — |
| 1931 | 4 | 6 | 26 | 0 | 2 / 0 | KR | — |
| 1932 | 5 | 10 | 30 | 0 | 2 / 0 | KR | — |
| 1933 | 4 | 6 | 34 | 0 | 2 / 0 | Valur | — |
| 1934 | 5 | 10 | 55 | 0 | 0 / 2 | KR | — |
| 1935 | 4 | 6 | 24 | 0 | 2 / 0 | Valur | — |
| 1936 | 4 | 6 | 26 | 0 | 0 / 2 | Valur | — |
| 1937 | 3 | 3 | 14 | 0 | 2 / 0 | Valur | — |
| 1938 | 4 | 6 | 29 | 0 | 2 / 0 | Valur | — |
| 1939 | 4 | 6 | 18 | 0 | 2 / 0 | Fram | — |
| 1940 | 4 | 6 | 23 | 0 | 2 / 0 | Valur | — |
| 1941 | 5 | 10 | 42 | 0 | 2 / 0 | KR | — |
| 1942 | 5 | 12 | 34 | 0 | 1 / 1 | Valur | — |
| 1943 | 5 | 10 | 45 | 0 | 0 / 2 | Valur | — |
| 1944 | 4 | 6 | 16 | 0 | 2 / 0 | Valur | — |
| 1945 | 4 | 6 | 27 | 0 | 2 / 0 | Valur | — |
| 1946 | 6 | 15 | 67 | 0 | 2 / 0 | Fram | — |
| 1947 | 5 | 10 | 30 | 0 | 2 / 0 | Fram | — |
| 1948 | 4 | 6 | 20 | 0 | 2 / 0 | KR | — |
| 1949 | 5 | 11 | 43 | 0 | 2 / 0 | KR | — |
| 1950 | 5 | 10 | 34 | 0 | 1 / 1 | KR | — |
| 1951 | 5 | 10 | 41 | 0 | 2 / 0 | ÍA | — |
| 1952 | 5 | 10 | 33 | 0 | 2 / 0 | KR | — |
| 1953 | 6 | 1 | 5 | 5 | 0 / 0 | ÍA | — |
| 1954 | 6 | 15 | 61 | 0 | 2 / 0 | ÍA | — |
| 1955 | 6 | 15 | 74 | 0 | 2 / 0 | KR | — |
| 1956 | 6 | 15 | 64 | 0 | 2 / 0 | Valur | — |
| 1957 | 6 | 16 | 47 | 0 | 2 / 0 | ÍA | — |
| 1958 | 6 | 16 | 72 | 0 | 2 / 0 | ÍA | — |
| 1959 | 6 | 30 | 135 | 0 | 2 / 0 | KR | — |
| 1960 | 6 | 30 | 147 | 0 | 0 / 2 | ÍA | — |
| 1961 | 6 | 30 | 109 | 0 | 0 / 2 | KR | — |
| 1962 | 6 | 31 | 101 | 0 | 0 / 2 | Fram | — |
| 1963 | 6 | 30 | 114 | 0 | 2 / 0 | KR | — |
| 1964 | 6 | 31 | 122 | 0 | 2 / 0 | Keflavík | — |
| 1965 | 6 | 31 | 110 | 3 | 2 / 0 | KR | — |
| 1966 | 6 | 32 | 109 | 0 | 2 / 0 | Valur | — |
| 1967 | 6 | 31 | 91 | 0 | 0 / 2 | Valur | — |
| 1968 | 6 | 30 | 100 | 0 | 2 / 0 | KR | — |
| 1969 | 7 | 42 | 124 | 0 | 2 / 0 | Keflavík | — |
| 1970 | 8 | 57 | 186 | 0 | 2 / 0 | ÍA | — |
| 1971 | 8 | 57 | 199 | 0 | 2 / 0 | Keflavík | — |
| 1972 | 8 | 57 | 185 | 0 | 2 / 0 | Fram | — |
| 1973 | 8 | 56 | 199 | 0 | 2 / 0 | Keflavík | — |
| 1974 | 8 | 57 | 155 | 0 | 2 / 0 | ÍA | — |
| 1975 | 8 | 56 | 134 | 0 | 2 / 0 | ÍA | — |
| 1976 | 9 | 72 | 208 | 0 | 2 / 0 | Valur | — |
| 1977 | 10 | 90 | 273 | 0 | 2 / 0 | ÍA | — |
| 1978 | 10 | 90 | 279 | 0 | 2 / 0 | Valur | — |
| 1979 | 10 | 92 | 257 | 0 | 0 / 2 | ÍBV | — |
| 1980 | 10 | 91 | 242 | 0 | 2 / 0 | Valur | — |
| 1981 | 10 | 90 | 242 | 0 | 2 / 0 | Víkingur Reykjavík | — |
| 1982 | 10 | 90 | 201 | 149 | 1 / 1 | Víkingur Reykjavík | — |
| 1983 | 10 | 90 | 230 | 148 | 2 / 0 | ÍA | — |
| 1984 | 10 | 90 | 232 | 147 | 2 / 0 | ÍA | — |
| 1985 | 10 | 90 | 277 | 255 | 2 / 0 | Valur | — |
| 1986 | 10 | 90 | 253 | 235 | 2 / 0 | Fram | — |
| 1987 | 10 | 90 | 262 | 252 | 2 / 0 | Valur | — |
| 1988 | 10 | 90 | 255 | 242 | 2 / 0 | Fram | — |
| 1989 | 10 | 90 | 227 | 222 | 2 / 0 | KA | — |
| 1990 | 10 | 90 | 254 | 254 | 2 / 0 | Fram | — |
| 1991 | 10 | 90 | 270 | 266 | 2 / 0 | Víkingur Reykjavík | — |
| 1992 | 10 | 90 | 274 | 0 | 2 / 0 | ÍA | — |
| 1993 | 10 | 90 | 328 | 0 | 2 / 0 | ÍA | — |
| 1994 | 10 | 90 | 267 | 0 | 2 / 0 | ÍA | — |
| 1995 | 10 | 90 | 304 | 295 | 2 / 0 | ÍA | — |
| 1996 | 10 | 90 | 280 | 0 | 0 / 2 | ÍA | — |
| 1997 | 10 | 90 | 276 | 268 | 2 / 0 | ÍBV | — |
| 1998 | 10 | 90 | 249 | 0 | 2 / 0 | ÍBV | — |
| 1999 | 10 | 90 | 264 | 245 | 1 / 1 | KR | — |
| 2000 | 10 | 90 | 255 | 241 | 1 / 1 | KR | — |
| 2001 | 10 | 90 | 235 | 222 | 1 / 1 | ÍA | — |
| 2002 | 10 | 90 | 269 | 265 | 2 / 0 | KR | — |
| 2003 | 10 | 90 | 271 | 267 | 2 / 0 | KR | — |
| 2004 | 10 | 90 | 249 | 244 | 2 / 0 | FH | — |
| 2005 | 10 | 90 | 265 | 265 | 2 / 0 | FH | — |
| 2006 | 10 | 90 | 250 | 250 | 2 / 0 | FH | — |
| 2007 | 10 | 90 | 269 | 263 | 2 / 0 | Valur | — |
| 2008 | 12 | 132 | 412 | 399 | 2 / 0 | FH | — |
| 2009 | 12 | 132 | 451 | 448 | 2 / 0 | FH | — |
| 2010 | 12 | 132 | 439 | 426 | 2 / 0 | Breiðablik | — |
| 2011 | 12 | 132 | 401 | 0 | 2 / 0 | KR | — |
| 2012 | 12 | 132 | 425 | 0 | 2 / 0 | FH | — |
| 2013 | 12 | 132 | 412 | 0 | 2 / 0 | KR | — |
| 2014 | 12 | 132 | 398 | 0 | 2 / 0 | Stjarnan | — |
| 2015 | 12 | 132 | 380 | 0 | 2 / 0 | FH | — |
| 2016 | 12 | 132 | 361 | 0 | 2 / 0 | FH | — |
| 2017 | 12 | 132 | 403 | 0 | 2 / 0 | Valur | — |
| 2018 | 12 | 132 | 390 | 0 | 2 / 0 | Valur | — |
| 2019 | 12 | 132 | 412 | 405 | 2 / 0 | KR | — |
| 2020 | 12 | 107 | 351 | 346 | 2 / 0 | Valur | — |
| 2021 | 12 | 132 | 373 | 370 | 2 / 0 | Víkingur Reykjavík | — |
| 2022 | 12 | 162 | 570 | 557 | 6 / 0 | Breiðablik | — |
| 2023 | 12 | 162 | 560 | 535 | 6 / 0 | Víkingur Reykjavík | — |
| 2024 | 12 | 162 | 576 | 558 | 6 / 0 | Breiðablik | — |
| 2025 | 12 | 162 | 538 | 530 | 6 / 0 | Víkingur Reykjavík | — |
| 2026 | 12 | 162 | 646 | 638 | 6 / 0 | Víkingur Reykjavík | — |

## Conferência e ocorrências, temporada a temporada

### 1912

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): KR 3-1 Fram (1912-07-02)
- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 sem decidir (n/p)
- tabela da Wikipédia x jogos — Fram tabela [2, 1, 1, 0, 1, 1, 3] jogos [1, 0, 1, 0, 1, 1, 1] (a tabela da RSSSF fecha com os jogos)
- ÍBV não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1913

- o Fram foi o único inscrito e ficou com o título sem jogar (RSSSF, ijshist.html: "Fram Reykjavík only participant"; a Wikipédia não tem artigo da temporada, o título redireciona para o da liga)

### 1914

- o Fram foi o único inscrito e ficou com o título sem jogar (RSSSF, ijshist.html: "Fram Reykjavík only participant"; a Wikipédia não tem artigo da temporada, o título redireciona para o da liga)

### 1915

- sem ocorrências

### 1916

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Fram 3-1 KR

### 1917

- sem ocorrências

### 1918

- tabela da Wikipédia x jogos — Valur tabela [3, 1, 0, 2, 4, 7, 2] jogos [3, 1, 0, 2, 4, 8, 2]
- tabela da Wikipédia x jogos — KR tabela [3, 0, 0, 3, 3, 12, 0] jogos [3, 0, 0, 3, 4, 12, 0]
- tabela da RSSSF x jogos — Valur tabela [3, 1, 0, 2, 4, 7, 2] jogos [3, 1, 0, 2, 4, 8, 2]
- tabela da RSSSF x jogos — KR tabela [3, 0, 0, 3, 3, 12, 0] jogos [3, 0, 0, 3, 4, 12, 0]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1919

- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 1 com o vencedor pelas tabelas
- Valur não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1920

- sem ocorrências

### 1921

- sem ocorrências

### 1922

- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 1 com o vencedor pelas tabelas

### 1923

- sem ocorrências

### 1924

- tabela da Wikipédia x jogos — Víkingur Reykjavík tabela [3, 3, 0, 0, 10, 2, 6] jogos [3, 3, 0, 0, 8, 4, 6]
- tabela da Wikipédia x jogos — Fram tabela [3, 2, 0, 1, 10, 7, 4] jogos [3, 2, 0, 1, 12, 5, 4]
- tabela da Wikipédia x jogos — Valur tabela [3, 0, 1, 2, 3, 12, 1] jogos [3, 0, 1, 2, 2, 11, 1]
- tabela da RSSSF x jogos — Víkingur Reykjavík tabela [3, 3, 0, 0, 10, 2, 6] jogos [3, 3, 0, 0, 8, 4, 6]
- tabela da RSSSF x jogos — Fram tabela [3, 2, 0, 1, 10, 7, 4] jogos [3, 2, 0, 1, 12, 5, 4]
- tabela da RSSSF x jogos — Valur tabela [3, 0, 1, 2, 3, 12, 1] jogos [3, 0, 1, 2, 2, 11, 1]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1925

- tabela da Wikipédia x jogos — Víkingur Reykjavík tabela [3, 1, 2, 0, 6, 4, 4] jogos [3, 1, 2, 0, 5, 4, 4]
- tabela da Wikipédia x jogos — KR tabela [3, 1, 1, 1, 7, 4, 3] jogos [3, 1, 1, 1, 6, 3, 3]
- tabela da Wikipédia x jogos — Valur tabela [3, 0, 0, 3, 2, 11, 0] jogos [3, 0, 0, 3, 3, 11, 0]
- tabela da RSSSF x jogos — Víkingur Reykjavík tabela [3, 1, 2, 0, 6, 4, 4] jogos [3, 1, 2, 0, 5, 4, 4]
- tabela da RSSSF x jogos — KR tabela [3, 1, 1, 1, 7, 4, 3] jogos [3, 1, 1, 1, 6, 3, 3]
- tabela da RSSSF x jogos — Valur tabela [3, 0, 0, 3, 2, 11, 0] jogos [3, 0, 0, 3, 3, 11, 0]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1926

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): KR 8-2 Fram
- ÍBV não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1927

- Fram não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1928

- KR não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)
- Valur não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)
- Víkingur Reykjavík não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1929

- eliminatória de duas derrotas (o regulamento mandava o mata-mata com mais de 5 inscritos; Wikipédia): 9 jogos e a final; a classificação traz o campeão, o vice (o finalista) e os outros na ordem inversa da eliminação (KR, Valur, ÍBV, KA, Víkingur Reykjavík, Fram)

### 1930

- ÍBV não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1931

- sem ocorrências

### 1932

- KA não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1933

- sem ocorrências

### 1934

- tabela da Wikipédia x jogos — KR tabela [4, 3, 1, 0, 17, 3, 7] jogos [4, 3, 1, 0, 12, 5, 7]
- tabela da Wikipédia x jogos — Valur tabela [4, 3, 0, 1, 22, 5, 6] jogos [4, 3, 0, 1, 23, 5, 6]
- tabela da RSSSF x jogos — KR tabela [4, 3, 1, 0, 12, 4, 7] jogos [4, 3, 1, 0, 12, 5, 7]
- tabela da RSSSF x jogos — Valur tabela [4, 3, 0, 1, 22, 5, 6] jogos [4, 3, 0, 1, 23, 5, 6]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- ÍBV não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1935

- sem ocorrências

### 1936

- tabela da Wikipédia x jogos — KR tabela [3, 1, 2, 0, 10, 4, 4] jogos [3, 1, 2, 0, 7, 4, 4]
- tabela da Wikipédia x jogos — Víkingur Reykjavík tabela [3, 0, 0, 3, 1, 17, 0] jogos [3, 0, 0, 3, 1, 14, 0]
- tabela da RSSSF x jogos — KR tabela [3, 1, 2, 0, 10, 4, 4] jogos [3, 1, 2, 0, 7, 4, 4]
- tabela da RSSSF x jogos — Víkingur Reykjavík tabela [3, 0, 0, 3, 1, 17, 0] jogos [3, 0, 0, 3, 1, 14, 0]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- Víkingur Reykjavík não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1937

- sem ocorrências

### 1938

- sem ocorrências

### 1939

- sem ocorrências

### 1940

- sem ocorrências

### 1941

- KA não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1942

- 2 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Valur 0-0 Fram; Valur 1-0 Fram
- tabela da Wikipédia x jogos — Valur tabela [4, 3, 0, 1, 11, 5, 6] jogos [4, 3, 0, 1, 12, 5, 6] (a tabela da RSSSF fecha com os jogos)
- Víkingur Reykjavík não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1943

- tabela da Wikipédia x jogos — Fram tabela [4, 2, 0, 2, 10, 9, 4] jogos [4, 2, 0, 2, 10, 8, 4]
- tabela da Wikipédia x jogos — ÍBV tabela [4, 0, 1, 3, 5, 15, 1] jogos [4, 0, 1, 3, 4, 15, 1]
- tabela da RSSSF x jogos — Fram tabela [4, 2, 0, 2, 10, 9, 4] jogos [4, 2, 0, 2, 10, 8, 4]
- tabela da RSSSF x jogos — ÍBV tabela [4, 0, 1, 3, 5, 15, 1] jogos [4, 0, 1, 3, 4, 15, 1]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- ÍB Akureyri não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)
- ÍBV não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1944

- sem ocorrências

### 1945

- sem ocorrências

### 1946

- ÍB Akureyri não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1947

- ÍA não está na temporada seguinte, mas não caiu: sem 2ª divisão até 1955: o campeonato era dos clubes inscritos e quem não voltou no ano seguinte não se inscreveu (RSSSF, ijshist.html: o primeiro "Promoted" é o de 1955; a 1. deild começou em 1955)

### 1948

- sem ocorrências

### 1949

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): KR 2-1 Fram
- a ordem oficial entre KR e Fram (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1950

- tabela da Wikipédia x jogos — Valur tabela [5, 1, 1, 3, 5, 9, 3] jogos [4, 1, 1, 2, 5, 9, 3] (a tabela da RSSSF fecha com os jogos)

### 1951

- sem ocorrências

### 1952

- sem ocorrências

### 1953

- dois grupos de 3 (só as tabelas: as fontes não têm os jogos) e a final; a classificação traz o campeão, o vice e os outros pela posição no grupo, depois pontos e saldo

### 1954

- sem ocorrências

### 1955

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol

### 1956

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol

### 1957

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): KR 1-0 ÍB Akureyri (1957-08-31)
- turno único em Reykjavík: 8 jogos da matriz da Wikipédia na ordem das rodadas da RSSSF (a matriz põe o jogo na outra casa do par, sem valor de mando)
- RSSSF rodada a rodada: 15 de 15 jogos da matriz com a rodada (15 com a data)

### 1958

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Fram 6-0 ÍBH (1958-09-07)
- turno único em Reykjavík: 9 jogos da matriz da Wikipédia na ordem das rodadas da RSSSF (a matriz põe o jogo na outra casa do par, sem valor de mando)
- RSSSF rodada a rodada: 15 de 15 jogos da matriz com a rodada (15 com a data)

### 1959

- Fram x Valur (0-0): a RSSSF dá o jogo na outra casa (rodada 2, Valur x Fram); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)

### 1960

- placar diferente na RSSSF — Fram x Valur (rodada 3): matriz 2-2, RSSSF 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — ÍB Akureyri x Valur (rodada 4): matriz 2-3, RSSSF 1-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Valur x Fram (rodada 8): matriz 1-2, RSSSF 2-2 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- tabela da Wikipédia x jogos — Fram tabela [10, 4, 3, 3, 21, 24, 11] jogos [10, 4, 3, 3, 21, 25, 11]
- tabela da Wikipédia x jogos — ÍB Akureyri tabela [10, 3, 0, 7, 24, 35, 6] jogos [10, 3, 0, 7, 25, 35, 6]
- tabela da RSSSF x jogos — Fram tabela [10, 4, 3, 3, 21, 24, 11] jogos [10, 4, 3, 3, 21, 25, 11]
- tabela da RSSSF x jogos — ÍB Akureyri tabela [10, 3, 0, 7, 24, 35, 6] jogos [10, 3, 0, 7, 25, 35, 6]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1961

- placar diferente na RSSSF — Fram x Valur (rodada 1): matriz 1-1, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — KR x Valur (rodada 2): matriz 5-2, RSSSF 3-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Fram x KR (rodada 4): matriz 0-2, RSSSF 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Valur x Fram (rodada 6): matriz 1-0, RSSSF 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Valur x KR (rodada 7): matriz 2-3, RSSSF 2-5 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — KR x Fram (rodada 9): matriz 0-0, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- tabela da Wikipédia x jogos — ÍA tabela [10, 7, 1, 2, 18, 12, 15] jogos [10, 7, 1, 2, 17, 11, 15]
- tabela da Wikipédia x jogos — ÍBH tabela [10, 0, 1, 9, 6, 35, 1] jogos [10, 0, 1, 9, 5, 34, 1]
- tabela da RSSSF x jogos — ÍA tabela [10, 7, 1, 2, 18, 12, 15] jogos [10, 7, 1, 2, 17, 11, 15]
- tabela da RSSSF x jogos — ÍBH tabela [10, 0, 1, 9, 6, 35, 1] jogos [10, 0, 1, 9, 5, 34, 1]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1962

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Fram 1-0 Valur (1962-09-30)
- placar diferente na RSSSF — KR x Valur (rodada 2): matriz 2-2, RSSSF 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Valur x KR (rodada 7): matriz 2-0, RSSSF 2-2 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- tabela da Wikipédia x jogos — Fram tabela [10, 4, 5, 1, 18, 8, 13] jogos [10, 4, 5, 1, 17, 7, 13]
- tabela da Wikipédia x jogos — KR tabela [10, 3, 5, 2, 22, 16, 11] jogos [10, 3, 5, 2, 21, 15, 11]
- tabela da RSSSF x jogos — Fram tabela [10, 4, 5, 1, 18, 8, 13] jogos [10, 4, 5, 1, 17, 7, 13]
- tabela da RSSSF x jogos — KR tabela [10, 3, 5, 2, 22, 16, 11] jogos [10, 3, 5, 2, 21, 15, 11]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1963

- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)

### 1964

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Fram 4-1 Þróttur Reykjavík (1964-09-19)
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)

### 1965

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): KR 2-1 ÍA (1965-09-03)
- placar diferente na RSSSF — ÍB Akureyri x Valur (rodada 6): matriz 2-1, RSSSF 1-3 (fica a matriz, que fecha melhor com as tabelas)
- KR x Valur (rodada 7): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-0
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- a ordem oficial entre KR e ÍA (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1966

- desempates da página da temporada da RSSSF ([('Valur', 'ÍBK', 2, 2), ('Valur', 'ÍBK', 2, 1)]) diferentes dos da ijshist ([('Valur Reykjavík', 'ÍB Keflavík', 1, 1), ('Valur Reykjavík', 'ÍB Keflavík', 2, 1)]): ficam os da página da temporada
- 2 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Valur 2-2 Keflavík (1966-09-25); Valur 2-1 Keflavík (1966-10-02)
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- a ordem oficial entre Valur e Keflavík (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1967

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Valur 2-0 Fram (1967-09-24)
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- tabela da Wikipédia x jogos — Valur tabela [10, 6, 2, 2, 21, 17, 14] jogos [10, 6, 2, 2, 20, 16, 14]
- tabela da Wikipédia x jogos — ÍA tabela [10, 2, 0, 8, 10, 21, 4] jogos [10, 2, 0, 8, 9, 20, 4]
- tabela da RSSSF x jogos — Valur tabela [10, 6, 2, 2, 21, 17, 14] jogos [10, 6, 2, 2, 20, 16, 14]
- tabela da RSSSF x jogos — ÍA tabela [10, 2, 0, 8, 10, 21, 4] jogos [10, 2, 0, 8, 9, 20, 4]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1968

- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['ÍB Akureyri', 'Valur'])
- Valur em 3º: 3º à frente do ÍB Akureyri: os dois com 10 pontos e saldo +3, o Valur com mais gols (18 a 17), como na RSSSF (ijs68.html e ijshist.html) e pela regra da própria tabela da Wikipédia (pontos, saldo, gols marcados), que põe o ÍBA em 3º

### 1969

- RSSSF rodada a rodada: 42 de 42 jogos da matriz com a rodada (41 com a data)

### 1970

- 55 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: KR x ÍB Akureyri (1970-05-23, 20:00 no ogol); Víkingur Reykjavík x ÍA (1970-05-24, 20:00 no ogol); ÍBV x Valur (1970-05-24, 20:00 no ogol); Keflavík x Fram (1970-05-25, 20:00 no ogol); KR x Víkingur Reykjavík (1970-05-29, 20:00 no ogol); e mais 50
- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Fram 3-2 Keflavík (1970-09-04)

### 1971

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Keflavík 4-0 ÍBV (1971-09-19)
- Fram x ÍBV (3-1): fica 1971-08-16, a data da RSSSF; o ogol dá 1971-06-21, o dia de outro jogo de um dos dois clubes
- a ordem oficial entre Keflavík e ÍBV (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1972

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Keflavík 3-2 ÍA
- placar diferente na matriz da Wikipédia — Breiðablik x ÍA: ogol 1-0; Wikipédia 0-3
- RSSSF — Breiðablik x ÍA: ogol 1-0, RSSSF 0-3

### 1973

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KR x Breiðablik, ogol 1973-06-02, RSSSF 1973-07-02)

### 1974

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Víkingur Reykjavík 3-1 ÍB Akureyri (1974-10-05)

### 1975

- placar diferente na matriz da Wikipédia — ÍA x Fram: ogol 1-0; Wikipédia 2-2
- RSSSF — ÍBV x Valur: ogol 1-2, RSSSF 2-2
- RSSSF — ÍA x Fram: ogol 1-0, RSSSF 2-2

### 1976

- Breiðablik x Keflavík (3-1): fica 1976-08-08, a data da RSSSF; o ogol dá 1976-08-18, o dia de outro jogo de um dos dois clubes
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KR x Valur, ogol 1976-05-27, RSSSF 1976-06-27)
- placar diferente na matriz da Wikipédia — ÍA x KR: ogol 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Breiðablik x Keflavík: ogol 3-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Víkingur Reykjavík x FH: ogol 0-0; Wikipédia 5-0
- placar diferente na matriz da Wikipédia — Víkingur Reykjavík x Keflavík: ogol 2-1; Wikipédia 3-1
- RSSSF — Víkingur Reykjavík x Keflavík: ogol 2-1, RSSSF 3-1
- RSSSF — ÍA x KR: ogol 2-1, RSSSF 1-1
- RSSSF — Víkingur Reykjavík x FH: ogol 0-0, RSSSF 5-0
- RSSSF — Breiðablik x Keflavík: ogol 3-1, RSSSF 2-1
- RSSSF — Fram x Keflavík: ogol 2-1, RSSSF 3-0

### 1977

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Þór Akureyri x FH, ogol 1977-06-18, RSSSF 1977-06-17)

### 1978

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Valur x Fram, ogol 1978-05-17, RSSSF 1978-05-16)

### 1979

- desempates da página da temporada da RSSSF ([('Valur', 'ÍA', 0, 0), ('ÍA', 'Valur', 2, 1)]) diferentes dos da ijshist ([('ÍA Akranes', 'Valur Reykjavík', 0, 0), ('ÍA Akranes', 'Valur Reykjavík', 3, 1)]): ficam os da página da temporada
- 2 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Valur 0-0 ÍA (1979-09-28); ÍA 2-1 Valur (1979-10-02)
- placar diferente na matriz da Wikipédia — Keflavík x Fram: ogol 1-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Keflavík x Haukar: ogol 4-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Keflavík x KA: ogol 2-1; Wikipédia 4-1
- RSSSF — Keflavík x ÍA: ogol 0-0, RSSSF 2-1
- tabela da Wikipédia x jogos — KA tabela [18, 3, 6, 9, 21, 35, 12] jogos [18, 3, 6, 9, 21, 36, 12]
- tabela da Wikipédia x jogos — Haukar tabela [18, 1, 3, 14, 12, 46, 5] jogos [18, 1, 3, 14, 12, 45, 5]
- tabela da RSSSF x jogos — KA tabela [18, 3, 6, 9, 21, 35, 12] jogos [18, 3, 6, 9, 21, 36, 12]
- tabela da RSSSF x jogos — Haukar tabela [18, 1, 3, 14, 12, 46, 5] jogos [18, 1, 3, 14, 12, 45, 5]
- a ordem oficial entre ÍA e Valur (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1980

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga): Víkingur Reykjavík 2-1 ÍA
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Víkingur Reykjavík x Breiðablik: ogol 1-2; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Víkingur Reykjavík x Fram: ogol 0-3; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Víkingur Reykjavík x KR: ogol 2-2; Wikipédia 1-2
- RSSSF — Víkingur Reykjavík x Keflavík: ogol 2-1, RSSSF 1-2

### 1981

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Breiðablik x Fram, ogol 1981-05-15, RSSSF 1981-05-14)
- placar diferente na matriz da Wikipédia — ÍA x FH: ogol 3-1; Wikipédia 3-1, 3-0
- placar diferente na matriz da Wikipédia — Breiðablik x FH: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — Fram x FH: ogol 3-1; Wikipédia 3-1, 1-1
- placar diferente na matriz da Wikipédia — FH x ÍA: ogol 0-4; Wikipédia 0-4, 1-2
- placar diferente na matriz da Wikipédia — FH x Breiðablik: ogol 1-2; Wikipédia 1-2, 1-2
- placar diferente na matriz da Wikipédia — FH x Fram: ogol 5-1; Wikipédia 5-1, 3-3
- placar diferente na matriz da Wikipédia — FH x KA: ogol 2-3; Wikipédia 2-3, 1-0
- placar diferente na matriz da Wikipédia — FH x KR: ogol 1-1; Wikipédia 1-1, 1-1
- placar diferente na matriz da Wikipédia — FH x Valur: ogol 2-3; Wikipédia 2-3, 1-0
- placar diferente na matriz da Wikipédia — FH x Víkingur Reykjavík: ogol 2-2; Wikipédia 0-2, 1-2
- placar diferente na matriz da Wikipédia — FH x Þór Akureyri: ogol 0-3; Wikipédia 0-3, 4-1
- placar diferente na matriz da Wikipédia — KA x FH: ogol 5-1; Wikipédia 5-1, 1-0
- placar diferente na matriz da Wikipédia — KR x FH: ogol 2-0; Wikipédia 2-0, 1-3
- placar diferente na matriz da Wikipédia — Valur x FH: ogol 2-1; Wikipédia 2-1, 0-2
- placar diferente na matriz da Wikipédia — Víkingur Reykjavík x FH: ogol 2-1; Wikipédia 2-1, 1-0
- ... e mais 1 pares com placar diferente na matriz da Wikipédia

### 1982

- Valur x ÍBÍ (1982-06-12): fica 0-3 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 1-0 pela matriz; as tabelas contam os gols de campo
- KA x Valur (1982-06-16): fica 3-0 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 1-2 pela matriz; as tabelas contam os gols de campo
- 22 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Valur x KA, ogol 1982-05-15, RSSSF 1982-05-16)
- placar diferente na matriz da Wikipédia — KA x Valur: ogol 3-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Valur x ÍBÍ: ogol 0-3; Wikipédia 1-0
- RSSSF — Valur x ÍBÍ: ogol 0-3, RSSSF 1-0
- RSSSF — KA x Valur: ogol 3-0, RSSSF 1-2
- tabela da RSSSF x jogos — Víkingur Reykjavík tabela [18, 7, 9, 2, 25, 18, 23] jogos [18, 7, 9, 2, 25, 17, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — KR tabela [18, 5, 11, 2, 15, 12, 21] jogos [18, 5, 11, 2, 14, 12, 21] (a tabela da Wikipédia fecha com os jogos)

### 1983

- ÍBV x Breiðablik (1983-08-24): fica 0-3 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 2-2 pela matriz; as tabelas contam os gols de campo
- 13 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Þór Akureyri x ÍA, ogol 1983-05-19, RSSSF 1983-05-18)
- placar diferente na matriz da Wikipédia — ÍBV x Breiðablik: ogol 0-3; Wikipédia 2-2
- RSSSF — ÍBV x Breiðablik: ogol 0-3, RSSSF 2-2

### 1984

- Fram x Þróttur Reykjavík (2-2): fica 1984-05-24, a data da RSSSF; o ogol dá 1984-06-02, o dia de outro jogo de um dos dois clubes
- ÍA x Þór Akureyri (3-2): fica 1984-07-14, a data da RSSSF; o ogol dá 1984-06-23, o dia de outro jogo de um dos dois clubes
- Víkingur Reykjavík x Valur (1-0): fica 1984-05-22, a data da RSSSF; o ogol dá 1984-07-21, o dia de outro jogo de um dos dois clubes
- 11 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KA x KR, ogol 1984-06-06, RSSSF 1984-06-08)

### 1985

- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Valur x Þróttur Reykjavík, ogol 1985-05-18, RSSSF 1985-05-17)

### 1986

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: ÍA x ÍBV, ogol 1986-07-12, RSSSF 1986-07-15)

### 1987

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: FH x Valur, ogol 1987-06-14, RSSSF 1987-06-13)

### 1988

- Valur x Þór Akureyri (4-2): fica 1988-06-13, a data da RSSSF; o ogol dá 1988-06-03, o dia de outro jogo de um dos dois clubes
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Valur x KA, ogol 1988-07-11, RSSSF 1988-07-10)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Víkingur Reykjavík', 'Keflavík'])
- Keflavík em 7º: 7º à frente do Víkingur Reykjavík: os dois com 18 pontos, o Keflavík com saldo melhor (-10 a -11), como na RSSSF (ijs88.html e ijshist.html) e pela regra da própria tabela da Wikipédia, que põe o Víkingur em 7º

### 1989

- 41 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KR x ÍA, ogol 1989-05-22, RSSSF 1989-05-21)

### 1990

- 23 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Valur x ÍA, ogol 1990-05-19, RSSSF 1990-05-20)

### 1991

- 34 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: ÍBV x Víðir, ogol 1991-05-30, RSSSF 1991-05-31)

### 1992

- sem ocorrências

### 1993

- 9 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Þór Akureyri x ÍA (1993-06-07, 19:00 no ogol); Þór Akureyri x Fylkir (1993-06-20, 19:00 no ogol); Þór Akureyri x Keflavík (1993-07-01, 19:00 no ogol); Þór Akureyri x FH (1993-07-22, 19:00 no ogol); Þór Akureyri x KR (1993-07-29, 19:00 no ogol); e mais 4
- placar diferente na matriz da Wikipédia — Valur x Fylkir: ogol 4-2; Wikipédia 4-3

### 1994

- sem ocorrências

### 1995

- 20 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Fram x Breiðablik, ogol 1995-06-14, RSSSF 1995-06-15)

### 1996

- 24 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KF x ÍBV, ogol 1996-05-23, RSSSF 1996-06-16)
- tabela da Wikipédia x jogos — Breiðablik tabela [18, 3, 7, 8, 19, 34, 16] jogos [18, 3, 7, 8, 20, 35, 16]
- tabela da RSSSF x jogos — ÍBV tabela [18, 8, 1, 9, 29, 32, 25] jogos [18, 8, 1, 9, 30, 33, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Breiðablik tabela [18, 3, 7, 8, 19, 34, 16] jogos [18, 3, 7, 8, 20, 35, 16]

### 1997

- 13 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KF x Fram, ogol 1997-05-29, RSSSF 1997-05-30)
- 29 jogos de rodadas de vários dias na RSSSF ("Round 9 [Jul 6,7]", sem o dia de cada jogo; D-228 e D-245): fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)", todos dentro do intervalo

### 1998

- 18 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Keflavík x KF, ogol 1998-06-24, RSSSF 1998-06-23)
- 30 jogos de rodadas de vários dias na RSSSF ("Round 9 [Jul 6,7]", sem o dia de cada jogo; D-228 e D-245): fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)", todos dentro do intervalo

### 1999

- 26 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KR x ÍA, ogol 1999-05-20, RSSSF 1999-05-18)
- tabela da RSSSF x jogos — ÍA tabela [18, 6, 6, 5, 21, 21, 24] jogos [18, 6, 6, 6, 21, 21, 24] (a tabela da Wikipédia fecha com os jogos)

### 2000

- 29 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Stjarnan x Grindavík, ogol 2000-05-18, RSSSF 2000-05-16)
- tabela da RSSSF x jogos — Grindavík tabela [18, 8, 6, 4, 25, 18, 20] jogos [18, 8, 6, 4, 25, 18, 30] (a tabela da Wikipédia fecha com os jogos)

### 2001

- 37 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Breiðablik x ÍBV, ogol 2001-05-15, RSSSF 2001-05-17)
- tabela da RSSSF x jogos — FH tabela [18, 9, 5, 3, 23, 16, 32] jogos [18, 9, 5, 4, 23, 16, 32] (a tabela da Wikipédia fecha com os jogos)

### 2002

- 32 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: KR x ÍA (2002-05-24, 20:00 no ogol); Fram x ÍBV (2002-05-28, 20:00 no ogol); KA x Þór Akureyri (2002-05-30, 20:00 no ogol); Grindavík x ÍBV (2002-06-01, 20:00 no ogol); ÍA x FH (2002-06-01, 20:00 no ogol); e mais 27
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: ÍBV x Þór Akureyri, ogol 2002-08-25, RSSSF 2002-08-24)

### 2003

- 35 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Þróttur Reykjavík x KR, ogol 2003-05-18, RSSSF 2003-05-19)

### 2004

- 28 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Víkingur Reykjavík x KA, ogol 2004-05-20, RSSSF 2004-05-21)

### 2005

- 24 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Valur x Grindavík (2005-05-16, 20:00 no ogol); ÍA x Þróttur Reykjavík (2005-05-16, 20:00 no ogol); Fram x ÍBV (2005-05-16, 20:00 no ogol); Keflavík x FH (2005-05-16, 20:00 no ogol); Fylkir x KR (2005-05-17, 20:00 no ogol); e mais 19
- FH x Þróttur Reykjavík (2005-06-11): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 5-2, que fecha pior com as tabelas
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Valur x Fylkir, ogol 2005-07-26, RSSSF 2005-07-27)

### 2006

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Keflavík x Valur, ogol 2006-09-16, RSSSF 2006-09-17)

### 2007

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: FH x ÍA, ogol 2007-07-15, RSSSF 2007-07-14)

### 2008

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Breiðablik x Grindavík, ogol 2008-05-25, RSSSF 2008-05-26)

### 2009

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: ÍBV x KR, ogol 2009-05-24, RSSSF 2009-05-23)

### 2010

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Breiðablik x Keflavík: ogol 2-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — ÍBV x Fylkir: ogol 1-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — ÍBV x Valur: ogol 1-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Keflavík x Breiðablik: ogol 1-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Valur x ÍBV: ogol 1-3; Wikipédia 1-1
- RSSSF — Breiðablik x Keflavík: ogol 2-0, RSSSF 0-1
- RSSSF — Valur x ÍBV: ogol 1-3, RSSSF 1-1
- RSSSF — Keflavík x Breiðablik: ogol 1-0, RSSSF 0-2
- RSSSF — ÍBV x Valur: ogol 1-1, RSSSF 3-1

### 2011

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Þór Akureyri x Fylkir (2011-09-15, 20:00 no ogol)

### 2012

- sem ocorrências

### 2013

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: ÍBV x Fylkir (2013-06-02, 20:00 no ogol)
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: ÍA x KR, ogol 2013-09-26, RSSSF 2013-09-25)

### 2014

- 2 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Víkingur Reykjavík x Stjarnan (2014-09-19, 20:00 no ogol); FH x KR (2014-09-19, 20:00 no ogol)
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Fylkir x Fram, ogol 2014-07-14, RSSSF 2014-07-13)

### 2015

- sem ocorrências

### 2016

- sem ocorrências

### 2017

- sem ocorrências

### 2018

- placar diferente na matriz da Wikipédia — Keflavík x Breiðablik: ogol 1-3; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — KR x Grindavík: ogol 2-0; Wikipédia 1-0

### 2019

- artilheiro por dois clubes na temporada (Gary John Martin, IBV 12/Valur 2): fica o primeiro, IBV

### 2020

- temporada encerrada pela federação (KSÍ) em 30/10/2020 por causa da covid-19, com 25 jogos por disputar; a classificação final saiu da média de pontos por jogo: o Valur foi declarado campeão e o Fjölnir e o Grótta caíram (Wikipédia: "suspended on 7 October and abandoned on 30 October 2020 ... The standings based on the average number of points per matches played for each team were considered final"; RSSSF: "season abandoned on Oct 30 due to Covid-19 pandemic", "Final Table (on points/match basis)")
- Stjarnan x KR (2020-11-16, rodada 5): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote

### 2021

- sem ocorrências

### 2022

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KR x Valur, ogol 2022-10-09, RSSSF 2022-10-08)

### 2023

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: FH x KR, ogol 2023-04-28, RSSSF 2023-04-29)

### 2024

- KA x Vestri: data corrigida para 2024-07-14 (o ogol repete na 14ª rodada (21/04/2024) o KA 0-1 Vestri da 3ª; a RSSSF dá Vestri 0-2 KA na 14ª (14/07/2024), como a matriz da Wikipédia)
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KA x Vestri, ogol 2024-04-20, RSSSF 2024-04-21)

### 2025

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Breiðablik x KA, ogol 2025-08-03, RSSSF 2025-08-04)

### 2026

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Keflavík x KA, ogol 2026-08-05, RSSSF 2026-08-04)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_isl.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026, com os links ao clube poliesportivo e ao futebol masculino juntos (Breiðablik, ÍBV, Keflavík, Grindavík, Valur, FH, Stjarnan, Þór Akureyri, Fjölnir). O Leiftur fica no KF (o artigo para onde o link redireciona), com o nome da época. As equipes combinadas de cidade ficam à parte: ÍB Akureyri (ÍBA), ÍBH e ÍBÍ.
- Os links ao KA com o nome "ÍBA" (1965 a 1968 e 1970) são o ÍB Akureyri; em 1930, a linha "ÍBV" da matriz traz o link do KA (é o ÍBV: `LINK_TEMPORADA`).
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("ÍBK", "UBK", "Thor A.") entre os clubes da temporada (`nome_rs_curto`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1912 a 1954:** a RSSSF só tem as tabelas e a Wikipédia, a matriz (sem datas), fora os desempates e a final de 1953 com ficha.
- **Jogos dos grupos de 1953:** só as tabelas (Wikipédia e RSSSF).
- **Autores dos gols:** só de 1982 a 2010 e desde 2019 (as rodadas da RSSSF) e nas fichas da Wikipédia; não há de 1912 a 1981 nem de 2011 a 2018 (a RSSSF dessas temporadas não os traz).
- **Cartões:** a ESPN e o football-data não têm a liga.
