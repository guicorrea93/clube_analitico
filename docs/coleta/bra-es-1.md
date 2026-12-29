# Campeonato Capixaba (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-es-1/importar.py`. Pacote em `data/coleta/bra-es-1/pacote/`. Mesmo código do
Acreano (`docs/coleta/bra-ac-1.md`, que veio do Rondoniense, do Sul-Mato-Grossense e do Sergipano), com as fontes do
Espírito Santo.

**Temporadas:** 1917 a 2026, 110 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2). 1917-1929 é a Taça
Cidade de Vitória (só clubes da capital), que a federação reconhece como estadual; de 1930 a 1961, o campeão da capital
(em 1930, 1936, 1944 e 1950-1953, a Taça Estadual, contra o campeão do Sul); campeonato único desde 1962. Fica de fora
só 2027. Nenhum título dividido. Edições sem jogos (ou com 1-2 jogos) em todas as fontes entram só com campeão e vice
(27).

**Fontes:** RSSSF Brasil (`tablesae/es{ano}.htm`, 69 edições: 1932, 1936, 1940, 1942, 1944, 1945, 1947, 1948, 1950,
1953, 1954, 1958-1960, 1970, 1972-1989 e 1991-2026: jogos, fases, datas, autores e tabelas; as 74 páginas vieram do
site em 22/12/2026); ogol (calendário de cada edição e o código de cada clube, de 2006 em diante); Futebol Nacional
(futebolnacional.com.br) em 1917, 1919, 1921, 1926, 1927, 1929, 1951, 1955, 1956, 1964, 1969 e 1971 (sem página ou com
a página só com a classificação) e em 1957 e 1990 (D-60), os jogos que a página não traz em 1958 e 1975
(importar.JOGOS_DO_FN), as datas que faltam e o resumo da competição (campeão e vice); Wikipédia em português (artigo
"Campeonato Capixaba de Futebol": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1917 | RSSSF | 3 | 6 (0) | 27 | 15 | 0 / 0 | América-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1918 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 | RSSSF | 6 | 6 (0) | 19 | 1 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1920 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1921 | RSSSF | 6 | 17 (0) | 91 | 4 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1922 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1924 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1925 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 | RSSSF | 7 | 19 (0) | 90 | 3 | 0 / 0 | Floriano | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1927 | RSSSF | 5 | 5 (0) | 17 | 0 | 0 / 0 | América-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 | RSSSF | 7 | 6 (0) | 22 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1930 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1931 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1932 | RSSSF | 6 | 30 (0) | 108 | 27 | 1 / 0 | Vitória-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1933 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1934 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1935 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 | RSSSF | 4 | 3 (0) | 17 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1937 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1939 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 | RSSSF | 8 | 14 (0) | 58 | 0 | 0 / 0 | Americano-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 | RSSSF | 9 | 13 (0) | 65 | 0 | 0 / 1 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1943 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1944 | RSSSF | 7 | 12 (0) | 42 | 0 | 0 / 0 | Caxias-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1945 | RSSSF | 7 | 12 (0) | 34 | 0 | 0 / 1 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 | RSSSF | 6 | 30 (0) | 115 | 0 | 1 / 0 | Rio Branco-ES | RSSSF (classificação geral publicada) |
| 1948 | RSSSF | 2 | 3 (0) | 21 | 0 | 0 / 0 | Cachoeiro | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 | RSSSF | 2 | 3 (0) | 16 | 0 | 0 / 0 | Vitória-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1951 | RSSSF | 5 | 8 (0) | 28 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 | RSSSF | 7 | 14 (0) | 58 | 0 | 0 / 0 | Santo Antônio-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1954 | RSSSF | 6 | 10 (0) | 27 | 0 | 0 / 0 | Santo Antônio-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1955 | RSSSF | 6 | 12 (0) | 37 | 0 | 0 / 0 | Santo Antônio-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1956 | RSSSF | 5 | 4 (0) | 9 | 0 | 0 / 0 | Vitória-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1957 | RSSSF | 7 | 10 (0) | 30 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1958 | RSSSF | 8 | 15 (0) | 45 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1959 | RSSSF | 9 | 8 (0) | 19 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1960 | RSSSF | 2 | 3 (0) | 10 | 0 | 0 / 2 | Santo Antônio-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1961 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1962 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1963 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 | RSSSF | 9 | 22 (0) | 76 | 0 | 0 / 0 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1965 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1966 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 | RSSSF | 5 | 3 (0) | 15 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1970 | RSSSF | 8 | 56 (0) | 127 | 0 | 1 / 1 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1971 | RSSSF | 4 | 3 (0) | 3 | 0 | 0 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1972 | RSSSF | 5 | 23 (0) | 36 | 0 | 3 / 0 | Desportiva-ES | RSSSF (classificação geral publicada) |
| 1973 | RSSSF | 8 | 59 (0) | 124 | 0 | 2 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1974 | RSSSF | 6 | 36 (0) | 69 | 69 | 3 / 0 | Desportiva-ES | RSSSF (classificação geral publicada) |
| 1975 | RSSSF | 5 | 32 (0) | 76 | 1 | 3 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1976 | RSSSF | 10 | 68 (0) | 165 | 0 | 5 / 0 | Vitória-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1977 | RSSSF | 14 | 174 (0) | 314 | 0 | 3 / 1 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1978 | RSSSF | 10 | 103 (0) | 178 | 0 | 3 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1979 | RSSSF | 11 | 122 (0) | 218 | 0 | 2 / 1 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1980 | RSSSF | 16 | 188 (0) | 435 | 205 | 4 / 1 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1981 | RSSSF | 8 | 119 (0) | 202 | 0 | 1 / 3 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1982 | RSSSF | 8 | 99 (0) | 143 | 0 | 4 / 4 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1983 | RSSSF | 8 | 110 (0) | 195 | 0 | 1 / 1 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1984 | RSSSF | 8 | 98 (0) | 174 | 0 | 6 / 1 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1985 | RSSSF | 8 | 72 (0) | 131 | 0 | 0 / 5 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1986 | RSSSF | 8 | 69 (0) | 135 | 0 | 5 / 0 | Desportiva-ES | RSSSF (classificação geral publicada) |
| 1987 | RSSSF | 8 | 92 (0) | 164 | 0 | 5 / 1 | Guarapari | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1988 | RSSSF | 10 | 52 (0) | 113 | 0 | 1 / 2 | Ibiraçu | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1989 | RSSSF | 10 | 99 (0) | 203 | 0 | 0 / 0 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1990 | RSSSF | 10 | 88 (0) | 192 | 2 | 0 / 0 | Colatina | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1991 | RSSSF | 18 | 150 (0) | 326 | 0 | 2 / 0 | Muniz Freire | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1992 | RSSSF | 20 | 182 (0) | 374 | 0 | 0 / 0 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1993 | RSSSF | 16 | 122 (0) | 242 | 0 | 0 / 0 | Linhares EC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1994 | RSSSF | 16 | 240 (0) | 584 | 0 | 1 / 0 | Desportiva-ES | RSSSF (classificação geral publicada) |
| 1995 | RSSSF | 18 | 210 (0) | 473 | 0 | 4 / 0 | Linhares EC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1996 | RSSSF | 12 | 110 (0) | 272 | 0 | 4 / 5 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1997 | RSSSF | 12 | 138 (0) | 338 | 0 | 0 / 3 | Linhares EC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1998 | RSSSF | 11 | 122 (0) | 267 | 0 | 3 / 0 | Linhares EC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1999 | RSSSF | 12 | 144 (0) | 325 | 0 | 4 / 0 | Serra | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2000 | RSSSF | 12 | 148 (0) | 400 | 0 | 3 / 2 | Desportiva-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2001 | RSSSF | 10 | 102 (0) | 283 | 70 | 1 / 7 | Alegrense | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2002 | RSSSF | 10 | 96 (0) | 247 | 227 | 0 / 1 | Alegrense | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2003 | RSSSF | 10 | 102 (0) | 283 | 279 | 2 / 2 | Serra | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2004 | RSSSF | 9 | 72 (0) | 223 | 184 | 1 / 2 | Serra | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2005 | RSSSF | 9 | 78 (0) | 268 | 252 | 3 / 0 | Serra | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2006 | RSSSF + ogol | 10 | 51 (51) | 160 | 148 | 4 / 1 | Vitória-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2007 | RSSSF + ogol | 10 | 51 (51) | 132 | 128 | 2 / 3 | Linhares FC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2008 | RSSSF + ogol | 10 | 96 (96) | 291 | 0 | 2 / 0 | Serra | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2009 | RSSSF + ogol | 10 | 96 (96) | 283 | 0 | 0 / 2 | São Mateus | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2010 | RSSSF + ogol | 10 | 96 (96) | 308 | 308 | 2 / 0 | Rio Branco-ES | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 8 | 62 (62) | 176 | 176 | 1 / 1 | São Mateus | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2012 | RSSSF + ogol | 10 | 96 (96) | 269 | 269 | 2 / 0 | Aracruz | RSSSF (classificação geral publicada) |
| 2013 | RSSSF + ogol | 10 | 96 (96) | 284 | 279 | 2 / 0 | Desportiva-ES | RSSSF (classificação geral publicada) |
| 2014 | RSSSF + ogol | 9 | 78 (78) | 210 | 175 | 0 / 1 | Estrela do Norte | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2015 | RSSSF + ogol | 10 | 84 (84) | 197 | 2 | 5 / 0 | Rio Branco-ES | RSSSF (classificação geral publicada) |
| 2016 | RSSSF + ogol | 10 | 82 (84) | 167 | 156 | 3 / 2 | Desportiva-ES | RSSSF (classificação geral publicada) |
| 2017 | RSSSF + ogol | 10 | 51 (51) | 116 | 116 | 3 / 1 | At. Itapemirim | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2018 | RSSSF + ogol | 10 | 51 (51) | 139 | 103 | 0 / 1 | Serra | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2019 | RSSSF + ogol | 10 | 58 (59) | 161 | 144 | 1 / 0 | Vitória-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2020 | RSSSF + ogol | 10 | 59 (59) | 167 | 0 | 1 / 0 | Rio Branco de Venda Nova | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2021 | RSSSF + ogol | 10 | 59 (58) | 152 | 0 | 1 / 0 | Real Noroeste | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2022 | RSSSF + ogol | 10 | 59 (59) | 157 | 0 | 1 / 0 | Real Noroeste | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2023 | RSSSF + ogol | 10 | 59 (59) | 165 | 0 | 2 / 0 | Real Noroeste | RSSSF (classificação geral publicada) |
| 2024 | RSSSF + ogol | 10 | 59 (59) | 139 | 0 | 1 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2025 | RSSSF + ogol | 10 | 59 (59) | 131 | 0 | 1 / 0 | Rio Branco-ES | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2026 | RSSSF + ogol | 10 | 59 (59) | 126 | 0 | 1 / 0 | Porto Vitória | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |

## Conferência e correções, ano a ano

### 1917

- jogos do Futebol Nacional (7): a RSSSF Brasil não tem a página; o Futebol Nacional tem 11 jogos com placar de 12, 5 deles cancelados (o Vitória e o Moscoso saíram da liga): 6 válidos (completude de 73,9%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Victoria 19-0 Moscoso FC (1917-06-10) [Cancelado] [Nelson (7), Jair (7), Carlos (3), Luiz, Constancio]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): América 0-4 Victoria (1917-06-24) [Cancelado] [Nelson 11, Luiz 18, Adroaldo 30, Pradinho 58]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Moscoso FC 2-1 Barroso (1917-07-01) [Cancelado] [Castillani (2) | Laurindo]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Rio Branco FC 3-1 Victoria (1917-07-08) [Cancelado] [Pavão (2) 38, 65, Salema 64 | Lawrence 54]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): América 3-3 Moscoso FC (1917-07-15) [Cancelado] [Adroaldo 41, Samprini (2) 67, 70 | Albino, Duca, Lulu 73] [O Juiz colocou na súmula 3-2 para o América. O Moscoso e o Vitória questionaram e mesmo o placar sendo confirmado 3-3, abandonaram a LSES]
- campeão pela lista oficial, América-ES; o 1º pela soma dos jogos da última fase é Rio Branco-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1918

- sem ocorrências

### 1919

- jogos do Futebol Nacional (30): a RSSSF Brasil não tem a página; o Futebol Nacional tem 8 jogos com placar de 32, 2 deles anulados: 6 válidos (completude de 44,2%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Victoria 1-1 Rio Branco FC (1919-11-15) [Cancelado] [Julinho 1T] [Este jogo foi anulado por irregularidades nas duas equipes]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Victoria 1-2 Rio Branco FC (1919-11-22) [Cancelado] [Esta partida foi novamente cancelada]

### 1920

- sem ocorrências

### 1921

- jogos do Futebol Nacional (19): a RSSSF Brasil não tem a página; o Futebol Nacional tem 17 jogos válidos com placar
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Moscoso FC - América (1921-10-09) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Floriano - Rio Branco FC (1921-10-12) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): América 4-1 Victoria (1921-10-16) [Cancelado]

### 1922

- sem ocorrências

### 1923

- sem ocorrências

### 1924

- sem ocorrências

### 1925

- sem ocorrências

### 1926

- jogos do Futebol Nacional (40): a RSSSF Brasil não tem a página; o Futebol Nacional tem 19 jogos com placar
- campeão pela lista oficial, Floriano; o 1º pela soma dos jogos da última fase é Rio Branco-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1927

- jogos do Futebol Nacional (13): a RSSSF Brasil não tem a página; o Futebol Nacional tem 5 jogos com placar de 13, um deles W.O. (completude de 52,2%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)

### 1928

- sem ocorrências

### 1929

- jogos do Futebol Nacional (12): a RSSSF Brasil não tem a página; o Futebol Nacional tem 6 jogos com placar de 12 (completude de 48,2%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)

### 1930

- sem ocorrências

### 1931

- sem ocorrências

### 1932

- sem ocorrências

### 1933

- sem ocorrências

### 1934

- sem ocorrências

### 1935

- sem ocorrências

### 1936

- sem ocorrências

### 1937

- sem ocorrências

### 1938

- sem ocorrências

### 1939

- sem ocorrências

### 1940

- 14 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Americano-ES 5-2 Vilavelhense 1940
- campeão pela lista oficial, Americano-ES; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1941

- sem ocorrências

### 1942

- tabela publicada x jogos — 2º Turno / -: Rio Branco-ES tabela [12, 9, 2, 1, 39, 16] jogos [2, 1, 0, 1, 3, 3] — a tabela conta 12 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / -: Caxias-ES tabela [12, 5, 3, 4, 21, 16] jogos [3, 0, 1, 2, 4, 9] — a tabela conta 12 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Vilavelhense 1940 tabela [12, 5, 2, 5, 30, 31] jogos [2, 0, 0, 2, 5, 7] — a tabela conta 12 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / -: Americano-ES tabela [12, 5, 1, 6, 29, 32] jogos [3, 1, 0, 2, 7, 10] — a tabela conta 12 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Leopoldina Railway tabela [8, 3, 1, 4, 25, 24] jogos [1, 1, 0, 0, 4, 1] — a tabela conta 8 jogos e as fontes trazem 1
- tabela publicada x jogos — 2º Turno / -: América-ES tabela [8, 2, 0, 6, 19, 28] jogos [1, 0, 0, 1, 1, 4] — a tabela conta 8 jogos e as fontes trazem 1
- tabela publicada x jogos — 2º Turno / -: Santos de Aribiri tabela [8, 1, 2, 5, 15, 31] jogos [1, 0, 0, 1, 1, 4] — a tabela conta 8 jogos e as fontes trazem 1
- tabela publicada x jogos — 2º Turno / -: Santo Antônio-ES tabela [8, 1, 0, 7, 16, 32] jogos [1, 0, 0, 1, 2, 5] — a tabela conta 8 jogos e as fontes trazem 1
- campeão pela lista oficial, Rio Branco-ES; o 1º pela soma dos jogos da última fase é Vitória-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1943

- sem ocorrências

### 1944

- 12 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Caxias-ES 2-1 Vitória-ES

### 1945

- tabela publicada x jogos — 2º Turno / -: Rio Branco-ES tabela [12, 10, 2, 0, 31, 7] jogos [2, 2, 0, 0, 4, 1] — a tabela conta 12 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / -: Caxias-ES tabela [12, 9, 1, 2, 27, 12] jogos [2, 2, 0, 0, 4, 2] — a tabela conta 12 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / -: Vale do Rio Doce tabela [11, 5, 1, 5, 16, 14] jogos [2, 2, 0, 0, 2, 0] — a tabela conta 11 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / -: Vilavelhense 1940 tabela [12, 3, 1, 8, 13, 29] jogos [2, 0, 0, 2, 0, 5] — a tabela conta 12 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / -: Santo Antônio-ES tabela [11, 2, 2, 7, 9, 19] jogos [2, 0, 0, 2, 0, 4] — a tabela conta 11 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / -: Americano-ES tabela [12, 2, 1, 9, 13, 40] jogos [2, 0, 0, 2, 1, 11] — a tabela conta 12 jogos e as fontes trazem 2
- campeão pela lista oficial, Rio Branco-ES; o 1º pela soma dos jogos da última fase é Vitória-ES (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Caxias-ES (Caxias: Wikipédia, Futebol Nacional e a tabela final da página (a página e o Futebol Nacional só trazem os jogos do Vitória, e o 2º pela soma dos jogos é o Vitória))

### 1946

- sem ocorrências

### 1947

- sem ocorrências

### 1948

- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Cachoeiro 4-3 Vale do Rio Doce
- campeão pela lista oficial, Cachoeiro; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1949

- sem ocorrências

### 1950

- sem ocorrências

### 1951

- jogos do Futebol Nacional (10): a RSSSF Brasil não tem a página; o Futebol Nacional tem 8 jogos com placar de 10, 2 deles W.O. do Cachoeiro (completude de 50,5%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)

### 1952

- sem ocorrências

### 1953

- sem ocorrências

### 1954

- sem ocorrências

### 1955

- jogos do Futebol Nacional (12): a RSSSF Brasil não tem a página; o Futebol Nacional tem 12 jogos com placar

### 1956

- jogos do Futebol Nacional (5): a RSSSF Brasil não tem a página; o Futebol Nacional tem 4 jogos com placar de 5 (completude de 56,9%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)

### 1957

- jogos do Futebol Nacional (10): a RSSSF Brasil só traz os 6 jogos do Vitória no 1º turno; o Futebol Nacional tem 10, esses 6 inclusive (D-60)
- campeão pela lista oficial, Rio Branco-ES; o 1º pela soma dos jogos da última fase é Santo Antônio-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1958

- jogo do Futebol Nacional incluído (2º Turno): Ferroviário 2-0 Atlético(VV) (1958-11-15) — Ferroviário 2-0 Atlético de Vila Velha (15/11): a página só traz os jogos do Vitória
- campeão pela lista oficial, Rio Branco-ES; o 1º pela soma dos jogos da última fase é Vitória-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1959

- campeão pela lista oficial, Rio Branco-ES; o 1º pela soma dos jogos da última fase é Vitória-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1960

- tabela publicada x jogos — Fase única / -: Santo Antônio-ES tabela [9, 7, 1, 1, 25, 7] jogos [3, 2, 1, 0, 8, 2] — a tabela conta 9 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase única / -: Rio Branco-ES tabela [9, 3, 3, 3, 16, 12] jogos [3, 0, 1, 2, 2, 8] — a tabela conta 9 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase única / -: Rio Branco-ES tabela [9, 7, 2, 0, 23, 8] jogos [3, 0, 1, 2, 2, 8] — a tabela conta 9 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase única / -: Santo Antônio-ES tabela [9, 5, 0, 4, 21, 15] jogos [3, 2, 1, 0, 8, 2] — a tabela conta 9 jogos e as fontes trazem 3

### 1961

- sem ocorrências

### 1962

- sem ocorrências

### 1963

- sem ocorrências

### 1964

- jogos do Futebol Nacional (22): a RSSSF Brasil não tem a página; o Futebol Nacional tem 22 jogos com placar

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1969

- jogos do Futebol Nacional (5): a RSSSF Brasil só traz a classificação final; o Futebol Nacional tem 3 jogos com placar de 5 (completude de 53,1%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)
- campeão pela lista oficial, Rio Branco-ES; o 1º pela soma dos jogos da última fase é Desportiva-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1970

- tabela publicada x jogos — 2º Turno / -: Vitória-ES tabela [7, 2, 2, 3, 8, 8] jogos [7, 2, 2, 3, 6, 8] — há jogo do clube sem conferência no ogol

### 1971

- jogos do Futebol Nacional (3): a RSSSF Brasil não tem a página (o site responde 404, e a lista de campeões a liga); o Futebol Nacional tem 3 jogos com placar ("Turno Desconhecido", completude de 59,7%; decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional)
- campeão pela lista oficial, Rio Branco-ES; o 1º pela soma dos jogos da última fase é Desportiva-ES (desempate, jogo extra ou pontos tirados fora de campo)

### 1972

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Desportiva-ES

### 1973

- 56 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: América de Linhares 1-1 Desportiva-ES

### 1974

- sem ocorrências

### 1975

- jogo do Futebol Nacional incluído (3º Turno): Vitória 1-0 Santo Antônio (1975-07-16) — Vitória 1-0 Santo Antônio (16/07): a página não o traz, e a tabela do 3º turno o conta

### 1976

- sem ocorrências

### 1977

- tabela publicada x jogos — Segunda fase / Grupo dos perdedores: Industrial-ES tabela [8, 4, 4, 0, 8, 3] jogos [8, 4, 4, 0, 10, 3] — há jogo do clube sem conferência no ogol
- Fase final: Desportiva-ES +1 ponto(s) (tabela da página: 5 pontos com 2 V e 0 E; punição ou bônus)

### 1978

- Fase final: Rio Branco-ES +1 ponto(s) (tabela da página: 9 pontos com 3 V e 2 E; punição ou bônus)
- Fase final: Desportiva-ES +1 ponto(s) (tabela da página: 8 pontos com 2 V e 3 E; punição ou bônus)

### 1979

- tabela publicada x jogos — 1º Turno / -: Vitória-ES tabela [10, 6, 3, 1, 16, 4] jogos [10, 6, 3, 1, 16, 5] — há jogo do clube sem conferência no ogol
- Fase final: Desportiva-ES +1 ponto(s) (tabela da página: 8 pontos com 2 V e 3 E; punição ou bônus)
- Fase final: Vitória-ES +1 ponto(s) (tabela da página: 7 pontos com 1 V e 4 E; punição ou bônus)

### 1980

- tabela publicada x jogos — Fase final / -: Ordem e Progresso-ES tabela [14, 5, 4, 5, 23, 27] jogos [17, 7, 4, 6, 29, 30] — a tabela conta 14 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Castelo tabela [14, 3, 5, 6, 11, 16] jogos [16, 4, 5, 7, 14, 19] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: São Mateus tabela [14, 4, 2, 8, 16, 23] jogos [15, 5, 2, 8, 19, 23] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Leão de São Marcos tabela [14, 4, 1, 9, 10, 26] jogos [16, 5, 2, 9, 14, 28] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: Ibiraçu tabela [14, 3, 3, 8, 17, 21] jogos [15, 3, 4, 8, 18, 22] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Grêmio Santo Agostinho tabela [14, 3, 0, 11, 15, 29] jogos [17, 4, 1, 12, 17, 32] — a tabela conta 14 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Santo Antônio-ES tabela [14, 1, 4, 9, 13, 28] jogos [16, 1, 5, 10, 15, 32] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: Nacional-ES tabela [14, 1, 2, 11, 6, 33] jogos [16, 1, 2, 13, 7, 39] — a tabela conta 14 jogos e as fontes trazem 16

### 1981

- tabela publicada x jogos — 1º Turno / -: Desportiva-ES tabela [7, 2, 5, 0, 7, 4] jogos [7, 2, 5, 0, 9, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Vitória-ES tabela [7, 2, 1, 4, 7, 8] jogos [7, 2, 1, 4, 5, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Colatina tabela [7, 3, 3, 1, 5, 6] jogos [7, 4, 1, 2, 4, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Estrela do Norte tabela [7, 2, 3, 2, 6, 4] jogos [7, 2, 3, 2, 5, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Guarapari tabela [7, 1, 4, 2, 2, 3] jogos [7, 1, 4, 2, 2, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: América de Linhares tabela [7, 0, 2, 5, 2, 8] jogos [7, 0, 2, 5, 2, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Rio Branco-ES tabela [7, 4, 1, 2, 9, 5] jogos [7, 4, 1, 2, 10, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Ordem e Progresso-ES tabela [7, 3, 2, 2, 11, 8] jogos [7, 3, 2, 2, 11, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Colatina tabela [7, 1, 2, 4, 5, 10] jogos [7, 1, 2, 4, 5, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: América de Linhares tabela [7, 0, 1, 6, 3, 15] jogos [7, 0, 1, 6, 2, 15] — há jogo do clube sem conferência no ogol
- 1 placares corrigidos (placares_corrigidos.csv, página da RSSSF ("Colatina ganhou os pontos, pois o Estrela do Norte escalou o jogador Danjão, sem condições de jogo"))
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Desportiva-ES

### 1982

- tabela publicada x jogos — 2º Turno / -: Colatina tabela [8, 1, 4, 3, 1, 3] jogos [9, 1, 5, 3, 1, 3] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Desportiva-ES tabela [8, 1, 5, 2, 3, 4] jogos [9, 1, 6, 2, 3, 4] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 3º Turno - Final / -: Rio Branco-ES tabela [20, 7, 11, 2, 19, 12] jogos [28, 14, 12, 2, 30, 14] — a tabela conta 20 jogos e as fontes trazem 28
- tabela publicada x jogos — 3º Turno - Final / -: Desportiva-ES tabela [20, 5, 13, 2, 14, 7] jogos [31, 8, 16, 7, 22, 19] — a tabela conta 20 jogos e as fontes trazem 31
- tabela publicada x jogos — 3º Turno - Final / -: Guarapari tabela [20, 6, 9, 5, 15, 12] jogos [28, 9, 10, 9, 24, 21] — a tabela conta 20 jogos e as fontes trazem 28
- tabela publicada x jogos — 3º Turno - Final / -: Colatina tabela [20, 6, 8, 6, 17, 14] jogos [29, 8, 11, 10, 23, 23] — a tabela conta 20 jogos e as fontes trazem 29
- tabela publicada x jogos — 3º Turno - Final / -: Vitória-ES tabela [20, 5, 8, 7, 10, 17] jogos [22, 5, 8, 9, 10, 19] — a tabela conta 20 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Rio Branco-ES tabela [12, 6, 5, 1, 0, 9] jogos [6, 5, 1, 0, 9, 2] — a tabela conta 12 jogos e as fontes trazem 6

### 1983

- tabela publicada x jogos — 2º Turno / -: Desportiva-ES tabela [14, 8, 5, 1, 16, 5] jogos [30, 15, 12, 3, 38, 14] — a tabela conta 14 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Rio Branco-ES tabela [14, 5, 6, 3, 18, 13] jogos [30, 15, 12, 3, 39, 16] — a tabela conta 14 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Guarapari tabela [13, 3, 9, 1, 13, 11] jogos [26, 6, 13, 7, 21, 25] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — 2º Turno / -: Ibiraçu tabela [14, 3, 8, 3, 10, 13] jogos [27, 8, 10, 9, 19, 28] — a tabela conta 14 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno / -: Ordem e Progresso-ES tabela [14, 3, 7, 4, 10, 13] jogos [27, 7, 8, 12, 17, 30] — a tabela conta 14 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno / -: Vitória-ES tabela [14, 4, 5, 5, 12, 13] jogos [27, 5, 10, 12, 17, 25] — a tabela conta 14 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno / -: Colatina tabela [14, 3, 6, 5, 13, 14] jogos [27, 10, 8, 9, 25, 20] — a tabela conta 14 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno / -: Estrela do Norte tabela [13, 0, 6, 7, 10, 20] jogos [26, 3, 9, 14, 19, 37] — a tabela conta 13 jogos e as fontes trazem 26
- 4 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 1984

- tabela publicada x jogos — Fase final / -: Rio Branco-ES tabela [6, 2, 2, 2, 4, 5] jogos [6, 2, 2, 2, 2, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Colatina tabela [6, 0, 2, 4, 5, 13] jogos [6, 0, 2, 4, 3, 11] — há jogo do clube sem conferência no ogol
- 1 placares corrigidos (placares_corrigidos.csv, página da RSSSF ("awarded to Rio Branco, ineligible players Colatina"); com a vitória do Rio Branco as vitórias, os empates e as derrotas da tabela do quadrangular final fecham (Rio Branco 2-2-2, Colatina 0-2-4; a tabela conta os gols do 2-2 de campo))

### 1985

- tabela publicada x jogos — Fase única / -: Desportiva-ES tabela [6, 2, 4, 0, 6, 4] jogos [7, 3, 4, 0, 9, 5] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Ordem e Progresso-ES tabela [6, 3, 1, 2, 10, 7] jogos [7, 3, 1, 3, 11, 10] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Estrela do Norte tabela [6, 1, 4, 1, 3, 3] jogos [7, 1, 4, 2, 3, 4] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno - Final / -: Desportiva-ES tabela [14, 4, 10, 0, 13, 8] jogos [22, 8, 11, 3, 21, 15] — a tabela conta 14 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno - Final / -: Vitória-ES tabela [14, 7, 4, 3, 16, 14] jogos [22, 7, 7, 8, 21, 26] — a tabela conta 14 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno - Final / -: Rio Branco-ES tabela [14, 6, 4, 4, 16, 13] jogos [22, 10, 7, 5, 25, 18] — a tabela conta 14 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno - Final / -: Estrela do Norte tabela [13, 4, 7, 2, 10, 7] jogos [22, 8, 8, 6, 19, 15] — a tabela conta 13 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Desportiva-ES tabela [5, 3, 1, 1, 6, 5] jogos [6, 3, 1, 2, 6, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Estrela do Norte tabela [21, 8, 8, 5, 19, 13] jogos [22, 8, 8, 6, 19, 15] — a tabela conta 21 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Desportiva-ES tabela [21, 8, 11, 2, 20, 14] jogos [22, 8, 11, 3, 21, 15] — a tabela conta 21 jogos e as fontes trazem 22

### 1986

- Fase final: Desportiva-ES +1 ponto(s) (tabela da página: 10 pontos com 4 V e 1 E; punição ou bônus)
- Fase final: Guarapari +1 ponto(s) (tabela da página: 9 pontos com 3 V e 2 E; punição ou bônus)

### 1987

- tabela publicada x jogos — 2º Turno - Fase final / -: Desportiva-ES tabela [14, 7, 6, 1, 17, 6] jogos [32, 11, 16, 5, 31, 19] — a tabela conta 14 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Fase final / -: Estrela do Norte tabela [14, 9, 1, 4, 17, 10] jogos [32, 19, 5, 8, 40, 25] — a tabela conta 14 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Fase final / -: Ibiraçu tabela [14, 6, 7, 1, 16, 9] jogos [32, 8, 17, 7, 31, 31] — a tabela conta 14 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Fase final / -: Guarapari tabela [14, 4, 9, 1, 14, 8] jogos [32, 8, 17, 7, 28, 24] — a tabela conta 14 jogos e as fontes trazem 32

### 1988

- tabela publicada x jogos — Primeira fase / Grupo Sul: Rio Branco-ES tabela [8, 4, 3, 1, 9, 4] jogos [8, 4, 3, 1, 15, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo Sul: Estrela do Norte tabela [8, 4, 1, 3, 6, 8] jogos [8, 4, 1, 3, 8, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo Sul: Ordem e Progresso-ES tabela [7, 3, 2, 2, 9, 7] jogos [7, 3, 2, 2, 11, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo Sul: Santo Antônio-ES tabela [7, 0, 3, 4, 1, 7] jogos [7, 0, 3, 4, 1, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo Norte: Desportiva-ES tabela [8, 3, 2, 3, 5, 4] jogos [8, 3, 2, 3, 8, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo Norte: Colatina tabela [8, 1, 4, 3, 4, 7] jogos [8, 1, 4, 3, 5, 10] — há jogo do clube sem conferência no ogol
- rebaixados pelo nome escrito no texto da página: São Mateus

### 1989

- sem ocorrências

### 1990

- jogos do Futebol Nacional (93): a RSSSF Brasil tem 79 jogos com placar; o Futebol Nacional tem 88 (89,8%; D-60)

### 1991

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)

### 1992

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)

### 1993

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Linhares EC

### 1994

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)

### 1995

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Linhares EC
- Segunda fase / Grupo C: Mimosense com 14 pontos na tabela (-3), fora da ordem da tabela (erro da página?): sem ajuste
- Segunda fase / Grupo C: Desportiva-ES +1 ponto(s) (tabela da página: 22 pontos com 6 V e 3 E; punição ou bônus)
- Segunda fase / Grupo D: Alfredo Chaves +1 ponto(s) (tabela da página: 5 pontos com 1 V e 1 E; punição ou bônus)

### 1996

- tabela publicada x jogos — Primeira fase / Grupo Norte: Desportiva-ES tabela [5, 3, 2, 0, 7, 3] jogos [11, 7, 3, 1, 17, 8] — a tabela conta 5 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / Grupo Norte: Linhares EC tabela [5, 2, 3, 0, 7, 4] jogos [11, 6, 3, 2, 19, 8] — a tabela conta 5 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / Grupo Norte: Colatina tabela [5, 2, 2, 1, 6, 3] jogos [10, 4, 2, 4, 11, 10] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo Norte: Rio Branco-ES tabela [5, 1, 3, 1, 4, 4] jogos [10, 2, 4, 4, 6, 13] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo Norte: São Mateus tabela [5, 1, 2, 2, 6, 7] jogos [10, 2, 2, 6, 9, 17] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo Norte: Vitória-ES tabela [5, 0, 0, 5, 3, 12] jogos [10, 2, 2, 6, 8, 14] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo Sul: Muniz Freire tabela [5, 3, 1, 1, 10, 4] jogos [11, 6, 2, 3, 18, 9] — a tabela conta 5 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / Grupo Sul: Alfredo Chaves tabela [5, 3, 1, 1, 8, 6] jogos [11, 7, 2, 2, 21, 14] — a tabela conta 5 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / Grupo Sul: Rio Pardo-ES tabela [5, 3, 0, 2, 8, 7] jogos [10, 5, 1, 4, 12, 12] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo Sul: Mimosense tabela [5, 2, 0, 3, 4, 7] jogos [10, 2, 3, 5, 8, 13] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo Sul: Rio Branco de Venda Nova tabela [5, 1, 1, 3, 5, 8] jogos [10, 3, 1, 6, 8, 15] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo Sul: Comercial de Alegre tabela [5, 1, 1, 3, 6, 9] jogos [10, 3, 1, 6, 13, 17] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Desportiva-ES tabela [16, 11, 3, 2, 30, 10] jogos [17, 12, 3, 2, 31, 10] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Linhares EC tabela [16, 10, 4, 2, 35, 9] jogos [17, 10, 4, 3, 35, 10] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Alfredo Chaves tabela [16, 9, 3, 4, 27, 20] jogos [17, 10, 3, 4, 28, 20] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Muniz Freire tabela [16, 7, 3, 6, 23, 25] jogos [17, 7, 3, 7, 23, 26] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Desportiva-ES tabela [3, 1, 1, 1, 4, 3] jogos [6, 3, 2, 1, 9, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Linhares EC tabela [3, 1, 2, 0, 3, 2] jogos [6, 2, 4, 0, 9, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Rio Pardo-ES tabela [3, 1, 1, 1, 2, 2] jogos [6, 1, 2, 3, 4, 8] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Alfredo Chaves tabela [3, 1, 0, 2, 4, 6] jogos [6, 1, 2, 3, 7, 11] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Desportiva-ES tabela [3, 2, 1, 0, 5, 2] jogos [23, 15, 5, 3, 40, 15] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Linhares EC tabela [3, 1, 2, 0, 6, 3] jogos [23, 12, 8, 3, 44, 15] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Alfredo Chaves tabela [3, 0, 2, 1, 3, 5] jogos [23, 11, 5, 7, 35, 31] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Rio Pardo-ES tabela [3, 0, 1, 2, 2, 6] jogos [22, 10, 3, 9, 23, 28] — a tabela conta 3 jogos e as fontes trazem 22
- rebaixamento cancelado (página da RSSSF): ninguém cai (as marcas "Relegated" de Mimosense, Vitória-ES saem)

### 1997

- tabela publicada x jogos — 1º Turno / -: Rio Branco-ES tabela [11, 3, 3, 5, 10, 18] jogos [11, 4, 5, 2, 17, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Rio Branco-ES tabela [11, 4, 2, 5, 14, 16] jogos [11, 4, 3, 4, 10, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Combined Table both stages / -: Rio Branco-ES tabela [22, 7, 5, 10, 24, 34] jogos [22, 8, 8, 6, 27, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Combined Table both stages / -: Vitória-ES tabela [22, 3, 7, 12, 12, 31] jogos [22, 3, 7, 12, 12, 29] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)

### 1998

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)

### 1999

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)

### 2000

- tabela publicada x jogos — 2º Turno - Final / -: Serra tabela [22, 11, 7, 4, 32, 19] jogos [29, 13, 9, 7, 40, 29] — a tabela conta 22 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Final / -: Estrela do Norte tabela [22, 10, 8, 4, 41, 26] jogos [28, 11, 11, 6, 47, 32] — a tabela conta 22 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno - Final / -: Desportiva-ES tabela [22, 10, 7, 5, 35, 25] jogos [29, 13, 11, 5, 46, 31] — a tabela conta 22 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Final / -: São Mateus tabela [22, 8, 9, 5, 29, 26] jogos [25, 9, 10, 6, 32, 27] — a tabela conta 22 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno - Final / -: Riachuelo-ES tabela [22, 8, 5, 9, 24, 24] jogos [25, 10, 5, 10, 26, 26] — a tabela conta 22 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno - Final / -: Santa Maria-ES tabela [22, 8, 5, 9, 29, 41] jogos [23, 8, 5, 10, 29, 44] — a tabela conta 22 jogos e as fontes trazem 23
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aracruz
- Aracruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aracruz)
- 4 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Estrela do Norte 2-2 Desportiva-ES
- 1º Turno: Estrela do Norte com 15 pontos na tabela (-1), fora da ordem da tabela (erro da página?): sem ajuste

### 2001

- tabela publicada x jogos — 1º Turno / -: Estrela do Norte tabela [9, 4, 2, 3, 9, 6] jogos [8, 3, 2, 3, 7, 5] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 1º Turno / -: Riachuelo-ES tabela [9, 2, 2, 5, 8, 16] jogos [8, 2, 2, 4, 7, 14] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: Desportiva-ES tabela [5, 3, 1, 1, 12, 5] jogos [18, 7, 6, 5, 30, 24] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Linhares EC tabela [5, 2, 2, 1, 9, 6] jogos [18, 4, 8, 6, 22, 24] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Serra tabela [5, 2, 2, 1, 8, 8] jogos [24, 13, 6, 5, 45, 36] — a tabela conta 5 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno / -: Cachoeiro tabela [5, 1, 4, 0, 7, 5] jogos [24, 8, 9, 7, 31, 23] — a tabela conta 5 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno / -: Estrela do Norte tabela [5, 1, 4, 0, 8, 7] jogos [23, 8, 7, 8, 35, 29] — a tabela conta 5 jogos e as fontes trazem 23
- tabela publicada x jogos — 2º Turno / -: Riachuelo-ES tabela [5, 1, 3, 1, 6, 8] jogos [17, 3, 6, 8, 21, 34] — a tabela conta 5 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: Santa Maria-ES tabela [5, 0, 3, 2, 7, 11] jogos [18, 0, 6, 12, 15, 36] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Rio Branco-ES tabela [5, 0, 2, 3, 4, 8] jogos [18, 4, 6, 8, 21, 25] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Estrela do Norte tabela [18, 7, 6, 5, 26, 18] jogos [17, 6, 6, 5, 24, 17] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Riachuelo-ES tabela [18, 3, 6, 9, 22, 36] jogos [17, 3, 6, 8, 21, 34] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Alegrense tabela [3, 3, 0, 0, 11, 6] jogos [24, 17, 3, 4, 48, 30] — a tabela conta 3 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Serra tabela [3, 1, 1, 1, 7, 8] jogos [24, 13, 6, 5, 45, 36] — a tabela conta 3 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Cachoeiro tabela [3, 0, 2, 1, 4, 5] jogos [24, 8, 9, 7, 31, 23] — a tabela conta 3 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Estrela do Norte tabela [3, 0, 1, 2, 6, 9] jogos [23, 8, 7, 8, 35, 29] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Alegrense tabela [5, 4, 0, 1, 14, 10] jogos [24, 17, 3, 4, 48, 30] — a tabela conta 5 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Estrela do Norte tabela [5, 2, 1, 2, 11, 10] jogos [23, 8, 7, 8, 35, 29] — a tabela conta 5 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Cachoeiro tabela [5, 1, 2, 2, 9, 7] jogos [24, 8, 9, 7, 31, 23] — a tabela conta 5 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Serra tabela [5, 1, 1, 3, 8, 15] jogos [24, 13, 6, 5, 45, 36] — a tabela conta 5 jogos e as fontes trazem 24
- Segunda fase: Serra com 36 pontos na classificação geral (-2), mas a linha não fecha com os jogos lidos: sem ajuste
- vice pela Wikipédia: Estrela do Norte (Estrela do Norte: Wikipédia e a tabela do quadrangular final da página (com os pontos de bonificação); o 2º pela soma dos jogos é o Serra)

### 2002

- tabela publicada x jogos — Fase única / -: Linhares EC tabela [18, 4, 6, 8, 25, 31] jogos [18, 3, 7, 8, 25, 31] — há jogo do clube sem conferência no ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Alegrense
- Fase única: Linhares EC com 16 pontos na tabela (-2), mas a linha não fecha com os jogos lidos: sem ajuste

### 2003

- tabela publicada x jogos — 1º Turno / -: São Mateus tabela [9, 4, 1, 4, 11, 12] jogos [9, 4, 1, 4, 9, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Estrela do Norte tabela [9, 3, 4, 2, 12, 9] jogos [9, 3, 4, 2, 12, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Estrela do Norte tabela [18, 10, 6, 2, 23, 11] jogos [18, 10, 6, 2, 23, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: São Mateus tabela [18, 5, 5, 8, 19, 28] jogos [18, 5, 5, 8, 17, 28] — há jogo do clube sem conferência no ogol

### 2004

- tabela publicada x jogos — 1º Turno / -: Vilavelhense tabela [8, 2, 1, 5, 16, 20] jogos [8, 2, 1, 5, 15, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Vilavelhense tabela [16, 5, 2, 9, 26, 35] jogos [16, 5, 2, 9, 25, 35] — há jogo do clube sem conferência no ogol

### 2005

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Jaguaré
- Jaguaré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Jaguaré)
- 4 datas corrigidas (datas_corrigidas.csv; ex.: Estrela do Norte x Vitória-ES 2005-04-10 -> 2005-04-09, Futebol Nacional e Bola n@ Área; o ogol não tem o jogo (BRES1-005))

### 2006

- tabela publicada x jogos — Final / -: Vitória-ES tabela [9, 6, 1, 2, 19, 9] jogos [13, 7, 4, 2, 25, 13] — a tabela conta 9 jogos e as fontes trazem 13
- tabela publicada x jogos — Final / -: Estrela do Norte tabela [9, 5, 3, 1, 15, 5] jogos [13, 7, 4, 2, 21, 11] — a tabela conta 9 jogos e as fontes trazem 13
- tabela publicada x jogos — Final / -: Linhares FC tabela [9, 5, 2, 2, 17, 11] jogos [11, 5, 2, 4, 19, 15] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Final / -: Jaguaré tabela [9, 4, 2, 3, 11, 12] jogos [11, 4, 4, 3, 13, 14] — a tabela conta 9 jogos e as fontes trazem 11

### 2007

- tabela publicada x jogos — 2º Turno / -: Pinheiros-ES tabela [5, 2, 0, 3, 6, 10] jogos [5, 2, 0, 3, 4, 10] — placar diverge entre RSSSF e ogol em Vitória-ES x Pinheiros-ES (None-None x 0-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Estrela do Norte tabela [5, 1, 1, 3, 10, 8] jogos [5, 1, 1, 3, 9, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Vitória-ES tabela [5, 1, 2, 2, 5, 7] jogos [5, 1, 2, 2, 5, 5] — placar diverge entre RSSSF e ogol em Vitória-ES x Pinheiros-ES (None-None x 0-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Colatinense tabela [9, 6, 1, 2, 13, 9] jogos [11, 6, 1, 4, 13, 11] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Vilavelhense tabela [9, 5, 3, 1, 21, 11] jogos [11, 5, 4, 2, 23, 15] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Jaguaré tabela [9, 4, 2, 3, 17, 19] jogos [13, 5, 4, 4, 21, 22] — a tabela conta 9 jogos e as fontes trazem 13
- tabela publicada x jogos — 2º Turno / -: Pinheiros-ES tabela [9, 3, 1, 5, 9, 14] jogos [9, 3, 1, 5, 7, 14] — placar diverge entre RSSSF e ogol em Vitória-ES x Pinheiros-ES (None-None x 0-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Linhares FC tabela [9, 2, 4, 3, 7, 7] jogos [13, 5, 5, 3, 10, 7] — a tabela conta 9 jogos e as fontes trazem 13
- tabela publicada x jogos — 2º Turno / -: Vitória-ES tabela [9, 1, 2, 6, 8, 17] jogos [9, 1, 2, 6, 8, 15] — placar diverge entre RSSSF e ogol em Vitória-ES x Pinheiros-ES (None-None x 0-2) e nenhuma das versões fecha com a tabela; fica a RSSSF

### 2008

- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos, com o Futebol Nacional dando a do ogol (ex.: Serra x Linhares FC, ogol 2008-03-01); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Jaguaré 4-1 Rio Branco-ES: RSSSF 2008-03-19, ogol 2008-03-05; fica a da RSSSF
- rebaixados pela regra escrita na página (os últimos da classificação final): CTE Colatina

### 2009

- tabela publicada x jogos — Primeira fase / -: Rio Branco-ES tabela [18, 8, 7, 3, 36, 22] jogos [18, 8, 7, 3, 35, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: São Mateus tabela [22, 13, 3, 6, 33, 24] jogos [22, 13, 3, 6, 31, 24] — placar diverge entre RSSSF e ogol em São Mateus x Rio Branco-ES (None-None x 2-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Rio Branco-ES tabela [22, 10, 8, 4, 43, 28] jogos [22, 10, 8, 4, 42, 25] — placar diverge entre RSSSF e ogol em São Mateus x Rio Branco-ES (None-None x 2-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar corrigido pelo ogol — Colatinense x Serra (2009-02-14): RSSSF 1-2, ogol 1-3; fica o do ogol, que fecha com a tabela publicada
- 12 datas corrigidas (datas_corrigidas.csv; ex.: Rio Bananal x São Mateus 2009-02-20 -> 2009-02-19, Futebol Nacional, Bola n@ Área e ogol (BRES1-005))
- vencedor da final pelos jogos (Rio Branco-ES) diferente do campeão oficial (São Mateus); fica o oficial
- Primeira fase: GEL -6 ponto(s) (tabela da página: 14 pontos com 6 V e 2 E; punição ou bônus)

### 2010

- Primeira fase: Jaguaré -3 ponto(s) (tabela da página: 29 pontos com 9 V e 5 E; punição ou bônus)

### 2011

- tabela publicada x jogos — Fase final / -: Linhares FC tabela [18, 8, 3, 7, 28, 27] jogos [18, 8, 3, 7, 26, 27] — placar diverge entre RSSSF e ogol em Serra x Linhares FC (None-None x 0-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Vitória-ES tabela [16, 7, 3, 6, 24, 16] jogos [16, 7, 3, 6, 22, 16] — placar diverge entre RSSSF e ogol em Vitória-ES x Serra (None-None x 2-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Serra tabela [14, 1, 4, 9, 12, 23] jogos [14, 1, 4, 9, 12, 19] — placar diverge entre RSSSF e ogol em Vitória-ES x Serra (None-None x 2-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- Primeira fase: Aracruz -6 ponto(s) (tabela da página: 18 pontos com 6 V e 6 E; punição ou bônus)

### 2012

- placar diferente no ogol — Linhares FC x Aracruz (2012-03-10): RSSSF 2-3, ogol 1-3; fica o da RSSSF
- Primeira fase: Linhares FC -6 ponto(s) (tabela da página: 24 pontos com 9 V e 3 E; punição ou bônus)

### 2013

- mando invertido no ogol — RSSSF Espírito Santo FC 0-0 Real Noroeste, ogol Real Noroeste 0-0 Espírito Santo FC (2013-03-20); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Real Noroeste 2-0 Aracruz: RSSSF 2013-05-01, ogol 2013-05-06; fica a da RSSSF
- 6 datas corrigidas (datas_corrigidas.csv; ex.: Real Noroeste x Conilon 2013-02-07 -> 2013-02-06, Futebol Nacional, Bola n@ Área e ogol (BRES1-005))

### 2014

- tabela publicada x jogos — Primeira fase / -: Colatina SE tabela [16, 3, 4, 9, 16, 23] jogos [16, 3, 4, 9, 16, 33] — há jogo do clube sem conferência no ogol
- mando invertido no ogol — RSSSF Real Noroeste 1-1 São Mateus, ogol São Mateus 1-1 Real Noroeste (2014-01-18); fica a RSSSF
- mando invertido no ogol — RSSSF Castelo 2-2 Colatina SE, ogol Colatina SE 2-2 Castelo (2014-02-03); fica a RSSSF
- mando invertido no ogol — RSSSF Colatina SE 0-3 Castelo, ogol Castelo 3-0 Colatina SE (2014-04-06); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Desportiva-ES 2-0 Vitória-ES: RSSSF 2014-02-22, ogol 2014-03-26; fica a da RSSSF
- Primeira fase: Conilon -2 ponto(s) (tabela da página: 2 pontos com 1 V e 1 E; punição ou bônus)

### 2015

- placar diferente no ogol — Real Noroeste x Linhares FC (2015-03-11): RSSSF 2-1, ogol 3-0; fica o da RSSSF
- jogo só no ogol, incluído em Segunda fase: Real Noroeste 3-0 Estrela do Norte (2015-04-30)
- Primeira fase / Chave Norte: São Mateus -6 ponto(s) (tabela da página: 0 pontos com 2 V e 0 E; punição ou bônus)
- Torneio de rebaixamento: São Mateus -6 ponto(s) (tabela da página: 7 pontos com 4 V e 1 E; punição ou bônus)
- classificação geral da página: São Mateus -6 ponto(s) no total (13 pontos com 6 V e 1 E); nas fases, -12

### 2016

- tabela publicada x jogos — Primeira fase / Chave Sul: Espírito Santo FC tabela [8, 3, 3, 2, 6, 2] jogos [8, 3, 3, 2, 3, 2] — placar diverge entre RSSSF e ogol em Espírito Santo FC x Doze (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / Chave Sul: Doze tabela [8, 1, 2, 5, 1, 10] jogos [8, 1, 2, 5, 1, 7] — placar diverge entre RSSSF e ogol em Espírito Santo FC x Doze (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Desportiva-ES tabela [20, 12, 5, 3, 25, 11] jogos [20, 12, 5, 3, 27, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- Primeira fase / Chave Sul: Desportiva-ES -4 ponto(s) (tabela da página: 14 pontos com 5 V e 3 E; punição ou bônus)

### 2017

- tabela publicada x jogos — Primeira fase / -: Doze tabela [9, 6, 1, 2, 15, 11] jogos [9, 6, 1, 2, 15, 8] — placar diverge entre RSSSF e ogol em Tupy-ES x Doze (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Tupy-ES tabela [9, 3, 3, 3, 9, 12] jogos [9, 3, 3, 3, 6, 12] — placar diverge entre RSSSF e ogol em Tupy-ES x Doze (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF

### 2018

- tabela publicada x jogos — Primeira fase / -: Tupy-ES tabela [8, 1, 2, 5, 7, 15] jogos [9, 1, 2, 6, 7, 17] — a tabela conta 8 jogos e as fontes trazem 9
- mando invertido no ogol — RSSSF Desportiva-ES 1-1 Vitória-ES, ogol Vitória-ES 1-1 Desportiva-ES (2018-03-10); fica a RSSSF
- placar corrigido pelo ogol — São Mateus x Serra (2018-02-03): RSSSF 0-0, ogol 0-2; fica o do ogol, que fecha com a tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Serra
- rebaixados pela regra escrita na página (os últimos da classificação final): Doze, São Mateus

### 2019

- sem ocorrências

### 2020

- placar diferente no ogol — Estrela do Norte x Vitória-ES (2020-11-25): RSSSF 0-1, ogol 1-0; fica o da RSSSF

### 2021

- só na RSSSF (não achado no ogol): Vitória-ES 3-1 Vilavelhense (2021-05-09)

### 2022

- placar corrigido pelo ogol — Serra x Rio Branco-ES (2022-02-25): RSSSF 0-2, ogol 2-0; fica o do ogol, que fecha com a tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Real Noroeste 3-0 Desportiva-ES: RSSSF 2022-02-02, ogol 2022-02-09; fica a da RSSSF
- jogo só no ogol, incluído em FIRST STAGE:: Nova Venécia FC 1-1 Rio Branco de Venda Nova (2022-02-05)

### 2023

- sem ocorrências

### 2024

- jogo só no ogol, incluído em Final: Rio Branco de Venda Nova 1-2 Rio Branco-ES (2024-04-07)
- jogo só no ogol, incluído em Final: Rio Branco-ES 0-1 Rio Branco de Venda Nova (2024-04-13)
- datas_corrigidas.csv: Vitória-ES x Serra achado pelo confronto e o placar (data no pacote 2024-01-23, na linha 2024-01-20) -> 2024-01-23
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Vitória-ES x Serra 2024-01-20 -> 2024-01-23, ogol (23/01/2024, 2ª rodada); a página dá 20/01, o dia do Vitória 2-0 Estrela do Norte da 1ª rodada)

### 2025

- jogo só no ogol, incluído em FIRST STAGE:: Rio Branco de Venda Nova 1-1 Vitória-ES (2025-01-29)
- jogo só no ogol, incluído em FIRST STAGE:: Rio Branco de Venda Nova 1-0 Capixaba (2025-02-05)
- jogo só no ogol, incluído em Quartas de Final (jogos de volta): Rio Branco-ES 2-1 Capixaba (2025-03-07)
- rebaixados pela regra escrita na página (os últimos da classificação final): Jaguaré, Nova Venécia FC

### 2026

- jogo só no ogol, incluído em Semifinal: Vilavelhense 1-2 Serra (2026-03-07)
- jogo só no ogol, incluído em Semifinal: Porto Vitória 0-4 Vitória-ES (2026-03-08)
- rebaixados pela regra escrita na página (os últimos da classificação final): Capixaba, Rio Branco de Venda Nova

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-es1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
