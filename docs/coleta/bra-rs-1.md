# Campeonato Gaúcho (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-rs-1/importar.py`. Pacote em `data/coleta/bra-rs-1/pacote/`. Mesmo código do Mineiro
(`docs/coleta/bra-mg-1.md`), com as fontes do Rio Grande do Sul.

**Temporadas:** 1918 a 2026 (escopo aprovado pelo Guilherme em 25/11/2026). 1923 e 1924 não foram disputados; 1918 foi suspenso e entra sem jogos, como edição não oficial com os três campeões honoríficos da FGF (D-27, 04/12/2026).
Até 1960 o campeonato era por regiões: os campeões das cidades disputavam os regionais e os campeões regionais, a fase
estadual. Entram a fase estadual e as decisões de zona e região que a página da RSSSF traz ("Fase regional"), não os
campeonatos das cidades. A Divisão Especial, com clubes de todo o estado, começou em 1961. 1930 foi organizado pela
FAGET, no lugar da FRGD.

**Fontes:** RSSSF Brasil (`tablesr/rs{ano}.htm`, 1919-2024: jogos, fases, datas, autores e tabelas); ogol (calendário
de cada edição e o código de cada clube; não tem jogos de 1925 a 1976, salvo 1965; 2025 e 2026 só nele); Wikipédia em
português (artigo do Campeonato Gaúcho: campeão e vice de cada ano, segunda fonte). Artilheiros pela lista da RSSSF
(`rstops.htm`), menos 1940-1960, em que ela traz os do campeonato de Porto Alegre.

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1918 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 | RSSSF + ogol | 2 | 1 (1) | 6 | 0 | 0 / 0 | Brasil de Pelotas | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1920 | RSSSF + ogol | 3 | 3 (3) | 5 | 0 | 0 / 0 | Guarany de Bagé | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1921 | RSSSF + ogol | 4 | 6 (6) | 13 | 8 | 1 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1922 | RSSSF + ogol | 4 | 8 (8) | 25 | 3 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1925 | RSSSF | 11 | 9 (0) | 32 | 0 | 0 / 0 | Bagé | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1926 | RSSSF | 19 | 18 (0) | 104 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1927 | RSSSF | 20 | 15 (0) | 66 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1928 | RSSSF | 14 | 15 (0) | 66 | 3 | 0 / 0 | Americano-RS | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1929 | RSSSF | 5 | 4 (0) | 11 | 0 | 0 / 0 | Cruzeiro-RS | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1930 | RSSSF | 6 | 4 (0) | 20 | 0 | 0 / 0 | Pelotas | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1931 | RSSSF | 12 | 13 (0) | 56 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1932 | RSSSF | 6 | 5 (0) | 31 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1933 | RSSSF | 11 | 9 (0) | 54 | 0 | 0 / 0 | São Paulo-RS | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1934 | RSSSF | 14 | 12 (0) | 38 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1935 | RSSSF | 20 | 23 (0) | 126 | 0 | 0 / 0 | Farroupilha | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1936 | RSSSF | 11 | 12 (0) | 64 | 0 | 0 / 0 | Rio Grande | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1937 | RSSSF | 11 | 14 (0) | 63 | 0 | 0 / 0 | Grêmio Santanense | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1938 | RSSSF | 11 | 13 (0) | 52 | 0 | 0 / 0 | Guarany de Bagé | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1939 | RSSSF | 12 | 18 (0) | 68 | 8 | 0 / 0 | FC Riograndense | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1940 | RSSSF | 12 | 10 (0) | 49 | 3 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1941 | RSSSF | 8 | 10 (0) | 63 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1942 | RSSSF | 7 | 7 (0) | 49 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1943 | RSSSF | 5 | 6 (0) | 39 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1944 | RSSSF | 5 | 6 (0) | 31 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1945 | RSSSF | 4 | 6 (0) | 32 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1946 | RSSSF | 5 | 5 (0) | 24 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1947 | RSSSF | 8 | 11 (0) | 51 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1948 | RSSSF | 8 | 8 (0) | 40 | 40 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1949 | RSSSF | 5 | 8 (0) | 34 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1950 | RSSSF | 8 | 18 (0) | 70 | 0 | 1 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1951 | RSSSF | 3 | 6 (0) | 22 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1952 | RSSSF | 4 | 12 (0) | 41 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1953 | RSSSF | 4 | 9 (0) | 41 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1954 | RSSSF | 3 | 6 (0) | 15 | 0 | 0 / 0 | Renner | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1955 | RSSSF | 5 | 12 (0) | 37 | 3 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1956 | RSSSF | 5 | 8 (0) | 30 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1957 | RSSSF | 5 | 10 (0) | 39 | 11 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1958 | RSSSF | 5 | 11 (0) | 28 | 6 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1959 | RSSSF | 4 | 12 (0) | 39 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1960 | RSSSF | 5 | 15 (0) | 65 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1961 | RSSSF | 12 | 132 (0) | 461 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1962 | RSSSF | 13 | 122 (0) | 323 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1963 | RSSSF | 12 | 131 (0) | 332 | 0 | 0 / 1 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1964 | RSSSF | 12 | 131 (0) | 346 | 0 | 1 / 2 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1965 | RSSSF + ogol | 12 | 132 (132) | 346 | 0 | 1 / 0 | Grêmio | RSSSF (classificação geral publicada) |
| 1966 | RSSSF | 12 | 131 (0) | 307 | 0 | 0 / 1 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1967 | RSSSF | 12 | 132 (0) | 309 | 0 | 0 / 1 | Grêmio | RSSSF (classificação geral publicada) |
| 1968 | RSSSF | 19 | 175 (0) | 449 | 0 | 0 / 3 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1969 | RSSSF | 18 | 199 (0) | 486 | 0 | 2 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1970 | Futebol Nacional | 18 | 234 (0) | 478 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1971 | RSSSF | 26 | 352 (0) | 818 | 0 | 1 / 3 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1972 | RSSSF | 25 | 200 (0) | 382 | 0 | 3 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1973 | RSSSF | 22 | 322 (0) | 609 | 0 | 1 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1974 | RSSSF | 16 | 178 (0) | 358 | 0 | 0 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1975 | RSSSF | 33 | 327 (0) | 672 | 4 | 8 / 3 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1976 | RSSSF | 32 | 324 (0) | 699 | 0 | 6 / 3 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1977 | RSSSF + ogol | 24 | 311 (311) | 611 | 25 | 5 / 3 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1978 | Futebol Nacional + ogol | 21 | 417 (243) | 833 | 342 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1979 | Futebol Nacional + ogol | 20 | 499 (437) | 1003 | 6 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1980 | RSSSF + ogol | 16 | 270 (270) | 513 | 0 | 1 / 2 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1981 | RSSSF + ogol | 12 | 187 (187) | 371 | 0 | 5 / 5 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1982 | RSSSF + ogol | 12 | 162 (162) | 326 | 7 | 0 / 3 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1983 | RSSSF + ogol | 12 | 193 (193) | 322 | 0 | 0 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1984 | RSSSF + ogol | 14 | 344 (344) | 601 | 0 | 4 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1985 | RSSSF + ogol | 14 | 182 (182) | 364 | 0 | 2 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1986 | RSSSF + ogol | 14 | 194 (194) | 425 | 0 | 2 / 2 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1987 | RSSSF + ogol | 14 | 237 (237) | 457 | 0 | 1 / 6 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1988 | RSSSF + ogol | 14 | 183 (127) | 349 | 5 | 3 / 5 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1989 | RSSSF + ogol | 14 | 189 (133) | 392 | 0 | 0 / 18 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1990 | RSSSF + ogol | 14 | 197 (195) | 404 | 0 | 1 / 7 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1991 | RSSSF + ogol | 20 | 217 (217) | 449 | 0 | 4 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1992 | RSSSF + ogol | 22 | 257 (257) | 541 | 0 | 2 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1993 | RSSSF + ogol | 24 | 335 (335) | 713 | 0 | 7 / 6 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1994 | RSSSF + ogol | 23 | 506 (506) | 1062 | 0 | 0 / 1 | Internacional | RSSSF (classificação geral publicada) |
| 1995 | RSSSF + ogol | 24 | 320 (30) | 770 | 0 | 1 / 6 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1996 | RSSSF + ogol | 27 | 217 (117) | 542 | 0 | 4 / 10 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1997 | RSSSF + ogol | 28 | 275 (245) | 820 | 0 | 4 / 3 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1998 | RSSSF + ogol | 27 | 189 (189) | 487 | 0 | 6 / 1 | Juventude | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1999 | RSSSF + ogol | 30 | 226 (225) | 582 | 0 | 11 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2000 | RSSSF + ogol | 17 | 142 (142) | 410 | 0 | 4 / 3 | Caxias | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2001 | RSSSF + ogol | 17 | 136 (136) | 389 | 0 | 0 / 4 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2002 | RSSSF + ogol | 17 | 174 (170) | 507 | 0 | 8 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2003 | RSSSF + ogol | 18 | 200 (200) | 566 | 0 | 1 / 2 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2004 | RSSSF + ogol | 18 | 222 (222) | 624 | 624 | 4 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2005 | RSSSF + ogol | 18 | 116 (116) | 318 | 318 | 5 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2006 | RSSSF + ogol | 18 | 116 (116) | 337 | 0 | 6 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2007 | RSSSF + ogol | 18 | 152 (152) | 428 | 0 | 5 / 2 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2008 | RSSSF + ogol | 16 | 126 (126) | 376 | 0 | 4 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2009 | RSSSF + ogol | 16 | 134 (134) | 407 | 404 | 3 / 2 | Internacional | RSSSF (classificação geral publicada) |
| 2010 | RSSSF + ogol | 16 | 136 (136) | 450 | 0 | 4 / 2 | Grêmio | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 16 | 135 (136) | 408 | 389 | 4 / 1 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2012 | RSSSF + ogol | 16 | 136 (136) | 364 | 153 | 6 / 1 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2013 | RSSSF + ogol | 16 | 134 (134) | 285 | 112 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2014 | RSSSF + ogol | 16 | 128 (128) | 311 | 308 | 2 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2015 | RSSSF + ogol | 16 | 130 (130) | 268 | 0 | 2 / 0 | Internacional | RSSSF (classificação geral publicada) |
| 2016 | RSSSF + ogol | 14 | 101 (101) | 255 | 251 | 2 / 0 | Internacional | RSSSF (classificação geral publicada) |
| 2017 | RSSSF + ogol | 12 | 80 (80) | 168 | 168 | 8 / 0 | Novo Hamburgo | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2018 | RSSSF + ogol | 12 | 80 (80) | 174 | 169 | 8 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2019 | RSSSF + ogol | 12 | 80 (80) | 179 | 174 | 8 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2020 | RSSSF + ogol | 12 | 74 (74) | 162 | 157 | 5 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2021 | RSSSF + ogol | 12 | 72 (72) | 180 | 173 | 2 / 0 | Grêmio | RSSSF (classificação geral publicada) |
| 2022 | RSSSF + ogol | 12 | 72 (72) | 149 | 0 | 2 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2023 | RSSSF + ogol | 12 | 72 (72) | 158 | 158 | 2 / 0 | Grêmio | RSSSF (classificação geral publicada) |
| 2024 | RSSSF + ogol | 12 | 76 (76) | 165 | 155 | 1 / 1 | Grêmio | RSSSF (classificação geral publicada) |
| 2025 | ogol | 12 | 72 (72) | 165 | 0 | 0 / 0 | Internacional | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2026 | ogol | 12 | 64 (64) | 146 | 0 | 0 / 0 | Grêmio | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |

## Conferência e correções, ano a ano

### 1918

- sem ocorrências

### 1919

- sem ocorrências

### 1920

- mando invertido no ogol — RSSSF Guarany de Bagé 1-0 Uruguaiana, ogol Uruguaiana 0-1 Guarany de Bagé (1920-11-21); fica a RSSSF
- 1 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1921

- mando invertido no ogol — RSSSF Uruguaiana 0-1 Brasil de Pelotas, ogol Brasil de Pelotas 1-0 Uruguaiana (1921-11-15); fica a RSSSF
- mando invertido no ogol — RSSSF Riograndense 4-1 Uruguaiana, ogol Uruguaiana 1-4 Riograndense (1921-11-19); fica a RSSSF

### 1922

- placar diferente no ogol — Grêmio x Bagé (1922-11-19): RSSSF 2-0, ogol 1-0; fica o da RSSSF

### 1925

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BAGÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bataclan
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gen. Osório - Rio Grande
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): JUVENTUDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Taquarense
- BAGÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Bataclan — clube que o ogol não tem; entra só pela RSSSF
- Gen. Osório - Rio Grande — clube que o ogol não tem; entra só pela RSSSF
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- JUVENTUDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Taquarense — clube que o ogol não tem; entra só pela RSSSF
- 4 datas corrigidas (datas_corrigidas.csv; ex.: Bagé x Grêmio Santanense  -> 1925-11-15, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Juventude 3-1 Taquarense

### 1926

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Club Athlético Gabrielense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Pedrito
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Independente
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Lajeadense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tabajara - Erechim
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Club Athlético Gabrielense — clube que o ogol não tem; entra só pela RSSSF
- Dom Pedrito — clube que o ogol não tem; entra só pela RSSSF
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Independente — clube que o ogol não tem; entra só pela RSSSF
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Lajeadense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Lajeadense)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- Tabajara - Erechim — clube que o ogol não tem; entra só pela RSSSF
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Guarany de Bagé None-None Brasil de Pelotas

### 1927

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 15 de Novembro - D. Pedrito
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Ijuhyense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Italo-Brasileiro -
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Lajeadense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Livramento
- 15 de Novembro - D. Pedrito — clube que o ogol não tem; entra só pela RSSSF
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio Ijuhyense — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Italo-Brasileiro - — clube que o ogol não tem; entra só pela RSSSF
- Lajeadense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Lajeadense)
- Livramento — clube que o ogol não tem; entra só pela RSSSF
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Riograndense x Gaúcho  -> 1927-08-25, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Nacional (São Leopoldo) 3-1 Lajeadense

### 1928

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil - Júlio de Castilhos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Ijuhyense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Santoangelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Americano — clube que o ogol não tem; entra só pela RSSSF
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Brasil - Júlio de Castilhos — clube que o ogol não tem; entra só pela RSSSF
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio Ijuhyense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio Ijuhyense)
- Grêmio Santoangelense — clube que o ogol não tem; entra só pela RSSSF
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Nacional (São Leopoldo) x Juventude  -> 1928-10-03, Futebol Nacional (jogo sem data na página; BRARS1-005))

### 1929

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Cruzeiro-RS 4-1 Juventude

### 1930

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Pelotas x São Paulo-RS  -> 1930-12-28, Futebol Nacional (jogo sem data na página; BRARS1-005))
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Pelotas

### 1931

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Lajeadense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Taquarense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitoriense
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Lajeadense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Lajeadense)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Taquarense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Taquarense)
- Vitoriense — clube que o ogol não tem; entra só pela RSSSF
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Brasil de Pelotas x São Paulo-RS  -> 1931-11-22, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 7 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: São Paulo-RS 5-0 Vitoriense

### 1932

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PELOTAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- PELOTAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Pelotas x Santa Cruz-RS  -> 1932-12-21, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Pelotas 6-1 São Paulo-RS

### 1933

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Universal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitoriense
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Universal — clube que o ogol não tem; entra só pela RSSSF
- Vitoriense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitoriense)
- 5 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: São Paulo-RS 5-3 Vitoriense

### 1934

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cruzeiro do Sul - Jaguarão
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio E. 7º RI - SM
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- Cruzeiro do Sul - Jaguarão — clube que o ogol não tem; entra só pela RSSSF
- Grêmio E. 7º RI - SM — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 8 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Farroupilha 4-0 Cruzeiro do Sul (Jaguarão)

### 1935

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil das Minas S. Jerônimo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): NOVO HAMBURGO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Operário de Uruguaiana
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Osório de Dom Pedrito
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): SC Rio Branco
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Brasil das Minas S. Jerônimo — clube que o ogol não tem; entra só pela RSSSF
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- NOVO HAMBURGO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Operário de Uruguaiana — clube que o ogol não tem; entra só pela RSSSF
- Osório de Dom Pedrito — clube que o ogol não tem; entra só pela RSSSF
- SC Rio Branco — clube que o ogol não tem; entra só pela RSSSF
- 12 datas corrigidas (datas_corrigidas.csv; ex.: Juventude x Nacional (São Leopoldo)  -> 1935-09-29, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 5 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Riograndense 3-1 Tamandaré (Cachoeira do Sul)

### 1936

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Botafogo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cruzeiro PF
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- Botafogo — clube que o ogol não tem; entra só pela RSSSF
- Cruzeiro PF — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (SC Rio Branco-RS)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 7 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Rio Grande 2-1 Farroupilha

### 1937

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano-Universitário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cruzeiro PF
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- Americano-Universitário — clube que o ogol não tem; entra só pela RSSSF
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Cruzeiro PF — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cruzeiro PF)
- Ferroviário — clube que o ogol não tem; entra só pela RSSSF
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- 7 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: FC Riograndense 1-1 Brasil de Pelotas

### 1938

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Esportivo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Renner
- Esportivo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Renner — clube que o ogol não tem; entra só pela RSSSF
- 4 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Esportivo-RS 2-2 Juventude

### 1939

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco - STV
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (SC Rio Branco-RS)
- Rio Branco - STV — clube que o ogol não tem; entra só pela RSSSF
- 5 datas corrigidas (datas_corrigidas.csv; ex.: Gaúcho x Riograndense (Cruz Alta)  -> 1939-09-24, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 6 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: FC Riograndense 7-0 SC Rio Branco-RS

### 1940

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bancário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Escola de Comércio de Carazinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Independente Alegrete
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- Bancário — clube que o ogol não tem; entra só pela RSSSF
- Escola de Comércio de Carazinho — clube que o ogol não tem; entra só pela RSSSF
- Independente Alegrete — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Bancário x FC Riograndense  -> 1940-10-20, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 4 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Guarany (Cachoeira do Sul) 5-2 Couto

### 1941

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 14 de Julho Erechim
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- 14 de Julho Erechim — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Internacional x Novo Hamburgo  -> 1942-01-20, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 5 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Guarany (Cachoeira do Sul) 2-0 Riograndense

### 1942

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Armour
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- Armour — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Armour)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Armour 0-3 Bagé

### 1943

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)

### 1944

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cachoeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Cachoeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cachoeira)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)

### 1945

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Esperança
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Esperança — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)

### 1946

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)

### 1947

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bancário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cachoeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Fluminense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- Bancário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bancário)
- Cachoeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cachoeira)
- Fluminense — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)

### 1948

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cachoeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Cachoeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cachoeira)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)

### 1949

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)

### 1950

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BRASIL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Fluminense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- BRASIL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Fluminense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Fluminense-RS)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: Brasil de Pelotas x Uruguaiana  -> 1951-01-10, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- vice pela Wikipédia: Novo Hamburgo (Wikipédia (Novo Hamburgo) e Futebol Nacional (Floriano, o nome antigo do Novo Hamburgo); o 2º da tabela é o Brasil de Pelotas)

### 1951

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)

### 1952

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)

### 1953

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- campeão pela lista oficial, Internacional; o 1º pela soma dos jogos da última fase é Brasil de Pelotas (desempate, jogo extra ou pontos tirados fora de campo)

### 1954

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Renner
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Renner — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Renner)

### 1955

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cachoeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Cachoeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cachoeira)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)

### 1956

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Veronese
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Veronese — clube que o ogol não tem; entra só pela RSSSF
- campeão pela lista oficial, Grêmio; o 1º pela soma dos jogos da última fase é Pelotas (desempate, jogo extra ou pontos tirados fora de campo)

### 1957

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- campeão pela lista oficial, Grêmio; o 1º pela soma dos jogos da última fase é Bagé (desempate, jogo extra ou pontos tirados fora de campo)

### 1958

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Veronese
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Veronese — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Veronese)
- campeão pela lista oficial, Grêmio; o 1º pela soma dos jogos da última fase é Guarany de Bagé (desempate, jogo extra ou pontos tirados fora de campo)

### 1959

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)

### 1960

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: 14 de Julho 2-1 Bagé

### 1961

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)

### 1962

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarani
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Guarani — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarani de Alegrete)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- 73 datas corrigidas (datas_corrigidas.csv; ex.: Internacional x Flamengo-RS  -> 1962-06-03, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 20 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 29 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Cruzeiro-RS 1-0 Brasil de Pelotas

### 1963

- tabela publicada x jogos — 2º Turno / -: Grêmio tabela [22, 18, 3, 1, 42, 12] jogos [21, 17, 3, 1, 41, 12] — a tabela conta 22 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno / -: Novo Hamburgo tabela [22, 7, 7, 8, 21, 28] jogos [22, 8, 6, 8, 21, 28] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Guarany de Bagé tabela [22, 4, 6, 12, 18, 32] jogos [21, 4, 6, 11, 18, 31] — a tabela conta 22 jogos e as fontes trazem 21
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BRASIL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): FARROUPILHA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GUARANY
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): JUVENTUDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PELOTAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIO GRANDE
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- BRASIL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- FARROUPILHA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- GUARANY — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- JUVENTUDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- PELOTAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- RIO GRANDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 106 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Pelotas  -> 1963-06-09, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 25 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1964

- tabela publicada x jogos — 2º Turno / -: Aimoré tabela [22, 6, 6, 10, 30, 41] jogos [21, 6, 6, 9, 29, 39] — a tabela conta 22 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno / -: Cruzeiro-RS tabela [22, 6, 4, 12, 22, 38] jogos [21, 5, 4, 12, 20, 37] — a tabela conta 22 jogos e as fontes trazem 21
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BRASIL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): FARROUPILHA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GUARANY
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): JUVENTUDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PELOTAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIO GRANDE
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- BRASIL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- FARROUPILHA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- GUARANY — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- JUVENTUDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- PELOTAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- RIO GRANDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 102 datas corrigidas (datas_corrigidas.csv; ex.: Brasil de Pelotas x Guarany de Bagé  -> 1964-05-02, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 29 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2º Turno: Aimoré com 1 pontos na classificação geral (-17), mas a linha não fecha com os jogos lidos: sem ajuste

### 1965

- placar diferente no ogol — Rio Grande x Guarany de Bagé (1965-10-24): RSSSF 3-0, ogol 0-0; fica o da RSSSF

### 1966

- tabela publicada x jogos — 2º Turno / -: Novo Hamburgo tabela [22, 7, 7, 8, 35, 32] jogos [21, 6, 7, 8, 31, 32] — a tabela conta 22 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno / -: Flamengo-RS tabela [22, 5, 5, 12, 20, 31] jogos [21, 5, 5, 11, 20, 27] — a tabela conta 22 jogos e as fontes trazem 21
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BRASIL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): FARROUPILHA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GRÊMIO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GUARANY
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): JUVENTUDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PELOTAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIO GRANDE
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- BRASIL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- FARROUPILHA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- GRÊMIO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- GUARANY — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- JUVENTUDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- PELOTAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- RIO GRANDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 100 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Pelotas  -> 1966-07-17, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 31 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- campeão pela lista oficial, Grêmio; o 1º pela soma dos jogos da última fase é Juventude (desempate, jogo extra ou pontos tirados fora de campo)

### 1967

- tabela publicada x jogos — 2º Turno / -: Novo Hamburgo tabela [22, 5, 3, 14, 25, 35] jogos [22, 5, 3, 14, 25, 36] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BRASIL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): FARROUPILHA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GAÚCHO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GRÊMIO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GUARANY
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): JUVENTUDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PELOTAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIO GRANDE
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- BRASIL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- FARROUPILHA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- GAÚCHO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- GRÊMIO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- GUARANY — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- JUVENTUDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- PELOTAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- RIO GRANDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 101 datas corrigidas (datas_corrigidas.csv; ex.: Internacional x Guarany de Bagé  -> 1967-07-09, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 31 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1968

- tabela publicada x jogos — Fase preliminar / GRUPO A: Brasil de Pelotas tabela [14, 9, 2, 3, 28, 14] jogos [13, 8, 2, 3, 26, 14] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase preliminar / GRUPO A: Gaúcho tabela [14, 6, 3, 5, 16, 30] jogos [13, 6, 3, 4, 16, 28] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase preliminar / GRUPO A: Rio Grande tabela [14, 4, 5, 5, 27, 28] jogos [13, 3, 5, 5, 24, 26] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase preliminar / GRUPO A: São José-RS tabela [14, 4, 4, 6, 18, 19] jogos [14, 4, 4, 6, 18, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase preliminar / GRUPO A: Flamengo-RS tabela [8, 2, 1, 5, 11, 17] jogos [7, 2, 1, 4, 9, 14] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase preliminar / GRUPO B: Juventude tabela [14, 9, 2, 3, 27, 16] jogos [14, 8, 3, 3, 27, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Grêmio tabela [14, 9, 4, 1, 25, 6] jogos [28, 18, 7, 3, 66, 18] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Internacional tabela [14, 7, 4, 3, 18, 14] jogos [28, 15, 8, 5, 37, 22] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Cruzeiro-RS tabela [14, 7, 1, 6, 19, 18] jogos [28, 12, 5, 11, 32, 32] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Brasil de Pelotas tabela [14, 4, 4, 6, 13, 15] jogos [27, 12, 6, 9, 39, 29] — a tabela conta 14 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno / -: Juventude tabela [14, 3, 6, 5, 7, 12] jogos [28, 11, 9, 8, 34, 28] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Santa Cruz-RS tabela [14, 3, 6, 5, 11, 22] jogos [28, 10, 7, 11, 37, 41] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Pelotas tabela [14, 3, 5, 6, 19, 18] jogos [28, 10, 8, 10, 35, 31] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Gaúcho tabela [14, 2, 6, 6, 12, 19] jogos [27, 8, 9, 10, 28, 47] — a tabela conta 14 jogos e as fontes trazem 27
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BRASIL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): FARROUPILHA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GAÚCHO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GRÊMIO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GUARANY
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): JUVENTUDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): NOVO HAMBURGO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PELOTAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIO GRANDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- BRASIL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- FARROUPILHA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- GAÚCHO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- GRÊMIO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- GUARANY — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- JUVENTUDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- NOVO HAMBURGO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- PELOTAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- RIO GRANDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 159 datas corrigidas (datas_corrigidas.csv; ex.: Gaúcho x São José-RS  -> 1968-02-04, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 9 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- "Os dois

últimos são rebaixad" na página, mas São Paulo-RS joga a edição seguinte: não marcado
- rebaixados pela regra escrita na página (os últimos da classificação final): Riograndense

### 1969

- tabela publicada x jogos — 2º Turno / -: Internacional tabela [14, 9, 4, 1, 19, 4] jogos [29, 21, 5, 3, 52, 12] — a tabela conta 14 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno / -: Grêmio tabela [14, 7, 7, 0, 14, 2] jogos [30, 17, 11, 2, 38, 9] — a tabela conta 14 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Cruzeiro-RS tabela [14, 4, 5, 5, 12, 9] jogos [30, 12, 9, 9, 39, 27] — a tabela conta 14 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Gaúcho tabela [14, 2, 4, 8, 8, 23] jogos [30, 8, 10, 12, 38, 44] — a tabela conta 14 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Brasil de Pelotas tabela [14, 4, 4, 6, 16, 19] jogos [30, 12, 7, 11, 41, 39] — a tabela conta 14 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: 14 de Julho-PF tabela [14, 2, 8, 4, 10, 18] jogos [30, 9, 11, 10, 33, 42] — a tabela conta 14 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Santa Cruz-RS tabela [14, 3, 4, 7, 17, 24] jogos [30, 10, 7, 13, 41, 49] — a tabela conta 14 jogos e as fontes trazem 30
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BRASIL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): FARROUPILHA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GAÚCHO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GRÊMIO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): JUVENTUDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): NOVO HAMBURGO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PELOTAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIO GRANDE
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- BRASIL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- FARROUPILHA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- GAÚCHO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- GRÊMIO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- JUVENTUDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- NOVO HAMBURGO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- PELOTAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- RIO GRANDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- 176 datas corrigidas (datas_corrigidas.csv; ex.: Gaúcho x Juventude  -> 1969-01-26, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 22 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Rio Grande None-None Flamengo-RS
- campeão pela lista oficial, Internacional; o 1º pela soma dos jogos da última fase é Grêmio (desempate, jogo extra ou pontos tirados fora de campo)

### 1970

- jogos do Futebol Nacional (234): a página do Futebol Nacional tem 190 dos 234 jogos do Futebol Nacional
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): 14 de Julho(PF)
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Brasil
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Esportivo
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Internacional
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Juventude
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Pelotas
- 14 de Julho(PF) — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (14 de Julho-PF)
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Esportivo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)

### 1971

- tabela publicada x jogos — Primeira fase / GRUPO B: Flamengo-RS tabela [24, 13, 6, 5, 39, 20] jogos [23, 12, 6, 5, 38, 20] — a tabela conta 24 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / GRUPO B: Inter de Santa Maria tabela [24, 7, 8, 9, 27, 32] jogos [23, 7, 8, 8, 26, 30] — a tabela conta 24 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / GRUPO B: Guarany de Bagé tabela [24, 6, 9, 9, 17, 21] jogos [23, 6, 8, 9, 16, 20] — a tabela conta 24 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / GRUPO B: Ypiranga-RS tabela [24, 7, 6, 11, 24, 25] jogos [25, 7, 6, 12, 24, 27] — a tabela conta 24 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / GRUPO B: Avenida tabela [24, 6, 7, 11, 25, 37] jogos [23, 6, 7, 10, 25, 36] — a tabela conta 24 jogos e as fontes trazem 23
- tabela publicada x jogos — 2º Turno / -: Internacional tabela [14, 10, 3, 1, 22, 6] jogos [38, 25, 11, 2, 67, 16] — a tabela conta 14 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Grêmio tabela [14, 9, 2, 3, 17, 8] jogos [38, 25, 8, 5, 66, 24] — a tabela conta 14 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Esportivo-RS tabela [14, 6, 2, 6, 13, 13] jogos [37, 22, 4, 11, 66, 37] — a tabela conta 14 jogos e as fontes trazem 37
- tabela publicada x jogos — 2º Turno / -: São José-RS tabela [14, 6, 1, 7, 18, 16] jogos [38, 19, 6, 13, 54, 44] — a tabela conta 14 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Novo Hamburgo tabela [14, 4, 5, 5, 9, 13] jogos [38, 16, 13, 9, 47, 29] — a tabela conta 14 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Cruzeiro-RS tabela [14, 4, 4, 6, 9, 13] jogos [38, 15, 13, 10, 49, 30] — a tabela conta 14 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Gaúcho tabela [14, 2, 5, 7, 8, 18] jogos [38, 13, 13, 12, 32, 29] — a tabela conta 14 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Flamengo-RS tabela [14, 2, 4, 8, 9, 18] jogos [37, 14, 10, 13, 47, 38] — a tabela conta 14 jogos e as fontes trazem 37
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlântico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Avenida
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Esportivo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarani
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tamoio
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Atlântico — clube que o ogol não tem; entra só pela RSSSF
- Avenida — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Avenida)
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Esportivo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Guarani — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarani de Alegrete)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- Tamoio — clube que o ogol não tem; entra só pela RSSSF
- 306 datas corrigidas (datas_corrigidas.csv; ex.: Tamoio x Internacional  -> 1971-01-24, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 44 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Guarani de Alegrete 1-1 Rio Grande

### 1972

- tabela publicada x jogos — Fase final / Grupo C: Cruzeiro-RS tabela [10, 5, 3, 2, 10, 5] jogos [10, 4, 4, 2, 10, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / Grupo C: Riograndense tabela [10, 2, 1, 7, 4, 8] jogos [10, 2, 2, 6, 4, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Novo Hamburgo tabela [18, 9, 3, 6, 15, 13] jogos [28, 13, 8, 7, 23, 16] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Caxias tabela [18, 8, 4, 6, 17, 16] jogos [28, 14, 6, 8, 35, 23] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Esportivo-RS tabela [18, 6, 5, 7, 15, 18] jogos [26, 10, 9, 7, 26, 24] — a tabela conta 18 jogos e as fontes trazem 26
- tabela publicada x jogos — Segunda fase / -: Gaúcho tabela [18, 5, 6, 7, 12, 18] jogos [26, 10, 9, 7, 30, 27] — a tabela conta 18 jogos e as fontes trazem 26
- tabela publicada x jogos — Segunda fase / -: Cruzeiro-RS tabela [18, 5, 6, 7, 12, 20] jogos [28, 9, 10, 9, 22, 25] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Brasil de Pelotas tabela [18, 3, 4, 11, 9, 24] jogos [28, 10, 7, 11, 25, 29] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Aimoré tabela [18, 2, 5, 11, 7, 18] jogos [28, 6, 9, 13, 14, 23] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-RS tabela [18, 1, 6, 11, 9, 29] jogos [28, 6, 8, 14, 21, 36] — a tabela conta 18 jogos e as fontes trazem 28
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cachoeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caxias
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Esportivo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sá Viana
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tamoio
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Cachoeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cachoeira)
- Caxias — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caxias)
- Esportivo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Nacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nacional (São Leopoldo))
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Sá Viana — clube que o ogol não tem; entra só pela RSSSF
- Tamoio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tamoio)
- 179 datas corrigidas (datas_corrigidas.csv; ex.: Internacional x Cruzeiro-RS  -> 1972-04-02, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 21 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- vencedor da final pelos jogos (Brasil de Pelotas) diferente do campeão oficial (Internacional); fica o oficial
- vice pela Wikipédia: Grêmio (Futebol Nacional (Grêmio) e Wikipédia (Grêmio); o 2º da tabela é o Brasil de Pelotas)

### 1973

- tabela publicada x jogos — Primeira fase / -: Cruzeiro-RS tabela [19, 5, 7, 7, 11, 14] jogos [18, 4, 7, 7, 10, 14] — a tabela conta 19 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Atlético-RS tabela [19, 4, 6, 9, 16, 24] jogos [20, 5, 6, 9, 17, 24] — a tabela conta 19 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Guarany de Bagé tabela [19, 4, 6, 9, 19, 28] jogos [19, 4, 6, 9, 19, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Riograndense tabela [19, 1, 6, 12, 13, 32] jogos [19, 1, 6, 12, 13, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Gaúcho tabela [11, 4, 4, 3, 13, 11] jogos [30, 13, 10, 7, 47, 34] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [11, 4, 4, 3, 15, 14] jogos [30, 14, 10, 6, 44, 22] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: AE Santo Ângelo tabela [11, 3, 6, 2, 6, 10] jogos [30, 11, 15, 4, 28, 17] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: Brasil de Pelotas tabela [11, 4, 3, 4, 7, 8] jogos [30, 17, 6, 7, 35, 16] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: Esportivo-RS tabela [11, 3, 5, 3, 8, 10] jogos [30, 12, 12, 6, 32, 21] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: Pelotas tabela [11, 2, 6, 3, 8, 12] jogos [30, 8, 16, 6, 27, 25] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: Bagé tabela [11, 2, 4, 5, 10, 9] jogos [30, 8, 13, 9, 28, 25] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: Inter de Santa Maria tabela [11, 1, 6, 4, 6, 12] jogos [30, 8, 12, 10, 25, 28] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: São José-RS tabela [11, 2, 2, 7, 5, 12] jogos [30, 10, 7, 13, 16, 23] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / -: Aimoré tabela [11, 0, 6, 5, 4, 13] jogos [30, 9, 14, 7, 29, 26] — a tabela conta 11 jogos e as fontes trazem 30
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Avenida
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cachoeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caxias
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Esportivo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Fluminense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Avenida — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Avenida)
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil de Pelotas)
- Cachoeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cachoeira)
- Caxias — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caxias)
- Esportivo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- Fluminense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Fluminense-RS)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany de Bagé)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- 239 datas corrigidas (datas_corrigidas.csv; ex.: Gaúcho x Riograndense  -> 1972-08-13, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 81 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Atlético-RS 1-0 Esportivo-RS

### 1974

- tabela publicada x jogos — Primeira fase / -: Internacional tabela [9, 9, 0, 0, 21, 1] jogos [6, 6, 0, 0, 18, 1] — a tabela conta 9 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [9, 4, 2, 3, 10, 8] jogos [8, 4, 2, 2, 10, 7] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Gaúcho tabela [9, 3, 2, 4, 7, 10] jogos [8, 3, 2, 3, 7, 9] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Atlético-RS tabela [9, 2, 3, 4, 6, 7] jogos [8, 2, 3, 3, 6, 6] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Disputa do 3º lugar / -: Internacional tabela [9, 9, 0, 0, 22, 1] jogos [7, 7, 0, 0, 20, 1] — a tabela conta 9 jogos e as fontes trazem 7
- tabela publicada x jogos — Disputa do 3º lugar / -: Santa Cruz-RS tabela [9, 2, 3, 4, 4, 5] jogos [8, 2, 3, 3, 4, 4] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Disputa do 3º lugar / -: Esportivo-RS tabela [9, 1, 3, 5, 5, 10] jogos [8, 1, 3, 4, 5, 9] — a tabela conta 9 jogos e as fontes trazem 8
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ARMOUR
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CAXIAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ESPORTIVO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GAÚCHO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): GRÊMIO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): INTERNACIONAL
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): NOVO HAMBURGO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): SÃO LUIZ
- ARMOUR — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Armour)
- CAXIAS — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caxias)
- ESPORTIVO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- GAÚCHO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- GRÊMIO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- INTERNACIONAL — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- NOVO HAMBURGO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- SÃO LUIZ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (São Luiz)
- 113 datas corrigidas (datas_corrigidas.csv; ex.: São José-RS x Riograndense  -> 1974-03-09, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 63 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Esportivo-RS 3-1 Caxias
- campeão pela lista oficial, Internacional; o 1º pela soma dos jogos da última fase é Atlético-RS (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Grêmio (Futebol Nacional (Grêmio) e Wikipédia (Grêmio); o 2º da tabela é o Atlético-RS)

### 1975

- tabela publicada x jogos — Primeira fase - Final / Grupo C: AE Santo Ângelo tabela [8, 1, 4, 3, 8, 9] jogos [8, 1, 4, 3, 6, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase - Final / Grupo F: Internacional (São Borja) tabela [8, 2, 2, 4, 5, 5] jogos [8, 2, 2, 4, 5, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [19, 10, 6, 3, 27, 10] jogos [19, 10, 6, 3, 22, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Bagé tabela [19, 7, 6, 6, 15, 12] jogos [19, 6, 7, 6, 15, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: AE Santo Ângelo tabela [19, 7, 5, 7, 21, 21] jogos [19, 7, 6, 6, 22, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Guarany de Bagé tabela [19, 5, 7, 7, 17, 17] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Alegrete
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlântico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cachoeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caxias
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Elite
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Esportivo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarani
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Lajeado
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Novo Hamburgo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Grande
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Luiz
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Alegrete — clube que o ogol não tem; entra só pela RSSSF
- Atlântico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlântico)
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Cachoeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cachoeira)
- Caxias — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caxias)
- Elite — clube que o ogol não tem; entra só pela RSSSF
- Esportivo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Guarani — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarani de Alegrete)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Lajeado — clube que o ogol não tem; entra só pela RSSSF
- Novo Hamburgo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Novo Hamburgo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Rio Grande — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- São Luiz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (São Luiz)

### 1976

- tabela publicada x jogos — Fase preliminar / Grupo 6: Gaúcho tabela [8, 3, 5, 0, 18, 4] jogos [8, 3, 5, 0, 17, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — CLASSIFICAÇÃO PRIMEIRA TURNO / -: Estrela-RS tabela [19, 7, 5, 7, 16, 17] jogos [27, 11, 5, 11, 27, 26] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — CLASSIFICAÇÃO PRIMEIRA TURNO / -: Inter de Santa Maria tabela [19, 5, 9, 5, 18, 19] jogos [27, 8, 13, 6, 30, 24] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Estrela-RS tabela [19, 7, 5, 7, 16, 17] jogos [27, 11, 5, 11, 27, 26] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Inter de Santa Maria tabela [19, 5, 9, 5, 18, 19] jogos [27, 8, 13, 6, 30, 24] — a tabela conta 19 jogos e as fontes trazem 27
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Alegrete
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Armour
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlântico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Bagé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caxias
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Esportivo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Farroupilha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gaúcho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventude-gup
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Lajeadense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pradense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sá Viana
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Luiz
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Alegrete — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Alegrete)
- Armour — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Armour)
- Atlântico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlântico)
- Bagé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Caxias — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caxias)
- Esportivo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Esportivo-RS)
- Farroupilha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Farroupilha)
- Gaúcho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gaúcho)
- Grêmio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio)
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional)
- Juventude — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventude)
- Juventude-gup — clube que o ogol não tem; entra só pela RSSSF
- Lajeadense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Lajeadense)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- Pradense — clube que o ogol não tem; entra só pela RSSSF
- Santa Rosa — clube que o ogol não tem; entra só pela RSSSF
- Sá Viana — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sá Viana)
- São Luiz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (São Luiz)
- 11 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Internacional  -> 1976-07-28, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- Fase preliminar / Grupo 1: Ferro Carril -1 ponto(s) (tabela da página: 8 pontos com 3 V e 3 E; punição ou bônus)
- Fase preliminar / Grupo 2: Guarany de Bagé -1 ponto(s) (tabela da página: 9 pontos com 3 V e 4 E; punição ou bônus)
- Fase preliminar / Grupo 2: Farroupilha -1 ponto(s) (tabela da página: 8 pontos com 3 V e 3 E; punição ou bônus)

### 1977

- tabela publicada x jogos — 7-14 de Julho       13  5  3  5  12-14  13  Repescagem / -: Cachoeira tabela [13, 3, 3, 7, 12, 35] jogos [13, 3, 3, 7, 14, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Grêmio tabela [9, 6, 3, 0, 21, 1] jogos [34, 26, 5, 3, 70, 9] — a tabela conta 9 jogos e as fontes trazem 34
- tabela publicada x jogos — Segunda fase / -: Internacional tabela [9, 6, 2, 1, 13, 3] jogos [34, 22, 6, 6, 61, 21] — a tabela conta 9 jogos e as fontes trazem 34
- tabela publicada x jogos — Segunda fase / -: Juventude tabela [9, 5, 2, 2, 13, 5] jogos [33, 19, 5, 9, 43, 19] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-RS tabela [9, 3, 3, 3, 8, 10] jogos [33, 10, 12, 11, 33, 35] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Cruzeiro-RS tabela [9, 3, 2, 4, 7, 13] jogos [41, 9, 18, 14, 30, 49] — a tabela conta 9 jogos e as fontes trazem 41
- tabela publicada x jogos — Segunda fase / -: Caxias tabela [9, 2, 3, 4, 7, 9] jogos [33, 16, 9, 8, 33, 19] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Esportivo-RS tabela [9, 2, 3, 4, 6, 8] jogos [33, 15, 9, 9, 39, 28] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Brasil de Pelotas tabela [9, 2, 3, 4, 4, 10] jogos [33, 7, 14, 12, 19, 33] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Pelotas tabela [9, 1, 4, 4, 4, 16] jogos [33, 8, 14, 11, 28, 39] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Novo Hamburgo tabela [9, 1, 3, 5, 3, 11] jogos [41, 14, 12, 15, 21, 33] — a tabela conta 9 jogos e as fontes trazem 41
- tabela publicada x jogos — Segunda fase / -: Grêmio tabela [9, 7, 1, 1, 19, 3] jogos [34, 26, 5, 3, 70, 9] — a tabela conta 9 jogos e as fontes trazem 34
- tabela publicada x jogos — Segunda fase / -: Caxias tabela [9, 6, 2, 1, 11, 3] jogos [33, 16, 9, 8, 33, 19] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Internacional tabela [9, 6, 1, 2, 14, 4] jogos [34, 22, 6, 6, 61, 21] — a tabela conta 9 jogos e as fontes trazem 34
- tabela publicada x jogos — Segunda fase / -: Juventude tabela [9, 5, 2, 2, 9, 4] jogos [33, 19, 5, 9, 43, 19] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Esportivo-RS tabela [9, 5, 1, 3, 11, 9] jogos [33, 15, 9, 9, 39, 28] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Novo Hamburgo tabela [9, 2, 3, 4, 2, 10] jogos [41, 14, 12, 15, 21, 33] — a tabela conta 9 jogos e as fontes trazem 41
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-RS tabela [9, 0, 5, 4, 4, 9] jogos [33, 10, 12, 11, 33, 35] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Pelotas tabela [9, 0, 5, 4, 2, 10] jogos [33, 8, 14, 11, 28, 39] — a tabela conta 9 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Cruzeiro-RS tabela [9, 0, 5, 4, 3, 12] jogos [41, 9, 18, 14, 30, 49] — a tabela conta 9 jogos e as fontes trazem 41
- tabela publicada x jogos — Segunda fase / -: Brasil de Pelotas tabela [9, 0, 3, 6, 1, 12] jogos [33, 7, 14, 12, 19, 33] — a tabela conta 9 jogos e as fontes trazem 33
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Estrela-RS 1-1 Bagé: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Inter de Santa Maria 1-1 São Luiz: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 0-0 Cachoeira: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 4-2 São Paulo-RS: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — 14 de Julho-PF 0-3 Internacional: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 1-0 Juventude: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Guarany de Bagé 3-1 Riograndense: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 1-0 Gaúcho: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — AE Santo Ângelo 0-0 SE São Borja: RSSSF 1977-04-20, ogol 1977-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Atlético-RS 0-1 Caxias: RSSSF 1977-04-21, ogol 1977-04-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Ypiranga-RS 2-1 Cruzeiro-RS: RSSSF 1977-04-21, ogol 1977-04-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 1-0 Santa Cruz-RS: RSSSF 1977-04-21, ogol 1977-04-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cachoeira 1-1 Bagé: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Paulo-RS 0-2 Inter de Santa Maria: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 1-0 Caxias: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Atlético-RS 1-0 14 de Julho-PF: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Luiz 4-2 Estrela-RS: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — AE Santo Ângelo 0-0 Novo Hamburgo: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Riograndense 0-0 Pelotas: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 0-1 Grêmio: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Gaúcho 0-1 Santa Cruz-RS: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 2-0 Guarany de Bagé: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — SE São Borja 1-0 Ypiranga-RS: RSSSF 1977-04-24, ogol 1977-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 0-0 Brasil de Pelotas: RSSSF 1977-04-26, ogol 1977-05-03; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Luiz 1-0 Atlético-RS: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Bagé 0-0 Esportivo-RS: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 0-0 14 de Julho-PF: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cachoeira 0-1 Inter de Santa Maria: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 1-0 Ypiranga-RS: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Gaúcho 2-1 Guarany de Bagé: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — SE São Borja 1-1 Novo Hamburgo: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Riograndense 2-3 AE Santo Ângelo: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 1-2 Juventude: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-3 Grêmio: RSSSF 1977-04-27, ogol 1977-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Paulo-RS 0-1 Internacional: RSSSF 1977-04-28, ogol 1977-05-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Inter de Santa Maria 1-2 Bagé: RSSSF 1977-04-30, ogol 1977-05-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 2-0 Atlético-RS: RSSSF 1977-04-30, ogol 1977-05-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 1-0 AE Santo Ângelo: RSSSF 1977-04-30, ogol 1977-05-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Luiz 1-1 São Paulo-RS: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 1-0 Estrela-RS: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — 14 de Julho-PF 1-0 Cachoeira: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 1-0 Gaúcho: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Riograndense 1-1 Cruzeiro-RS: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Guarany de Bagé 1-0 Santa Cruz-RS: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Ypiranga-RS 0-1 Juventude: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — SE São Borja 2-1 Pelotas: RSSSF 1977-05-01, ogol 1977-05-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Paulo-RS 1-0 Cachoeira: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 1-1 Brasil de Pelotas: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Atlético-RS 0-0 Estrela-RS: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 1-0 14 de Julho-PF: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Bagé 1-0 São Luiz: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — AE Santo Ângelo 1-5 Pelotas: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Ypiranga-RS 1-0 Novo Hamburgo: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 5-0 SE São Borja: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 2-0 Riograndense: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 1-0 Guarany de Bagé: RSSSF 1977-05-04, ogol 1977-05-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 6-1 Atlético-RS: RSSSF 1977-05-10, ogol 1977-05-17; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cachoeira 2-3 Internacional: RSSSF 1977-05-13, ogol 1977-05-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Estrela-RS 0-1 Brasil de Pelotas: RSSSF 1977-05-15, ogol 1977-05-22; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 0-0 Gaúcho: RSSSF 1977-05-15, ogol 1977-05-22; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 1-2 Esportivo-RS: RSSSF 1977-05-16, ogol 1977-05-23; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Luiz 0-3 Internacional: RSSSF 1977-05-19, ogol 1977-05-26; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 3-2 Caxias: RSSSF 1977-05-22, ogol 1977-05-29; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 3-0 Inter de Santa Maria: RSSSF 1977-05-25, ogol 1977-06-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 1-0 Grêmio: RSSSF 1977-05-29, ogol 1977-06-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 0-0 Internacional: RSSSF 1977-06-03, ogol 1977-06-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 1-0 Pelotas: RSSSF 1977-06-19, ogol 1977-06-26; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 2-0 Esportivo-RS: RSSSF 1977-06-25, ogol 1977-07-02; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 1-0 Juventude: RSSSF 1977-06-26, ogol 1977-07-03; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 3-0 Pelotas: RSSSF 1977-06-29, ogol 1977-07-06; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 3-0 Brasil de Pelotas: RSSSF 1977-07-02, ogol 1977-07-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 0-0 Grêmio: RSSSF 1977-07-03, ogol 1977-07-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-0 Santa Cruz-RS: RSSSF 1977-07-03, ogol 1977-07-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-1 Caxias: RSSSF 1977-07-09, ogol 1977-07-16; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 1-0 Esportivo-RS: RSSSF 1977-07-09, ogol 1977-07-16; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 0-3 Grêmio: RSSSF 1977-07-10, ogol 1977-07-17; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 1-1 Juventude: RSSSF 1977-07-10, ogol 1977-07-17; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 1-2 Santa Cruz-RS: RSSSF 1977-07-14, ogol 1977-07-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 3-0 Novo Hamburgo: RSSSF 1977-07-15, ogol 1977-07-22; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 3-1 Brasil de Pelotas: RSSSF 1977-07-15, ogol 1977-07-22; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 1-1 Internacional: RSSSF 1977-07-17, ogol 1977-07-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 0-1 Juventude: RSSSF 1977-07-17, ogol 1977-07-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 0-2 Grêmio: RSSSF 1977-07-17, ogol 1977-07-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 0-0 Pelotas: RSSSF 1977-07-17, ogol 1977-07-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 2-1 Caxias: RSSSF 1977-07-17, ogol 1977-07-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 1-1 Esportivo-RS: RSSSF 1977-07-20, ogol 1977-07-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 2-1 Santa Cruz-RS: RSSSF 1977-07-20, ogol 1977-07-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 2-0 Cruzeiro-RS: RSSSF 1977-07-24, ogol 1977-07-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 0-0 Pelotas: RSSSF 1977-07-24, ogol 1977-07-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 0-0 Juventude: RSSSF 1977-07-24, ogol 1977-07-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 1-0 Caxias: RSSSF 1977-07-24, ogol 1977-07-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 1-0 Novo Hamburgo: RSSSF 1977-07-28, ogol 1977-08-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 1-0 Brasil de Pelotas: RSSSF 1977-07-28, ogol 1977-08-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 1-2 Cruzeiro-RS: RSSSF 1977-07-30, ogol 1977-08-06; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 2-0 Brasil de Pelotas: RSSSF 1977-07-31, ogol 1977-08-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 0-1 Esportivo-RS: RSSSF 1977-07-31, ogol 1977-08-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 10-0 Pelotas: RSSSF 1977-07-31, ogol 1977-08-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 2-0 Cruzeiro-RS: RSSSF 1977-08-03, ogol 1977-08-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 1-1 Esportivo-RS: RSSSF 1977-08-04, ogol 1977-08-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 0-3 Internacional: RSSSF 1977-08-07, ogol 1977-08-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 2-0 Cruzeiro-RS: RSSSF 1977-08-07, ogol 1977-08-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 0-0 Caxias: RSSSF 1977-08-07, ogol 1977-08-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 0-1 Internacional: RSSSF 1977-08-09, ogol 1977-08-16; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 1-1 Novo Hamburgo: RSSSF 1977-08-10, ogol 1977-08-17; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 3-0 Cruzeiro-RS: RSSSF 1977-08-13, ogol 1977-08-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 1-0 Novo Hamburgo: RSSSF 1977-08-14, ogol 1977-08-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 3-1 Caxias: RSSSF 1977-08-14, ogol 1977-08-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 2-1 Internacional: RSSSF 1977-08-14, ogol 1977-08-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 0-0 Grêmio: RSSSF 1977-08-17, ogol 1977-08-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 0-0 Internacional: RSSSF 1977-08-17, ogol 1977-08-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 1-1 Santa Cruz-RS: RSSSF 1977-08-18, ogol 1977-08-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 2-0 Pelotas: RSSSF 1977-08-20, ogol 1977-08-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 6-0 Novo Hamburgo: RSSSF 1977-08-20, ogol 1977-08-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 2-0 Santa Cruz-RS: RSSSF 1977-08-21, ogol 1977-08-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 4-0 Cruzeiro-RS: RSSSF 1977-08-21, ogol 1977-08-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 1-0 Brasil de Pelotas: RSSSF 1977-08-21, ogol 1977-08-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-1 Juventude: RSSSF 1977-08-24, ogol 1977-08-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 0-0 Cruzeiro-RS: RSSSF 1977-08-24, ogol 1977-08-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 3-0 Brasil de Pelotas: RSSSF 1977-08-24, ogol 1977-08-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 0-0 Caxias: RSSSF 1977-08-24, ogol 1977-08-31; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 1-1 Santa Cruz-RS: RSSSF 1977-08-25, ogol 1977-09-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 0-2 Caxias: RSSSF 1977-08-27, ogol 1977-09-03; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 1-0 Grêmio: RSSSF 1977-08-28, ogol 1977-09-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 1-1 Juventude: RSSSF 1977-08-28, ogol 1977-09-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-0 Internacional: RSSSF 1977-08-28, ogol 1977-09-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 0-0 Novo Hamburgo: RSSSF 1977-08-28, ogol 1977-09-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 2-1 Esportivo-RS: RSSSF 1977-08-31, ogol 1977-09-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 3-0 Brasil de Pelotas: RSSSF 1977-08-31, ogol 1977-09-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-0 Novo Hamburgo: RSSSF 1977-08-31, ogol 1977-09-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 0-0 Santa Cruz-RS: RSSSF 1977-09-01, ogol 1977-09-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 3-1 Cruzeiro-RS: RSSSF 1977-09-01, ogol 1977-09-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 0-1 Esportivo-RS: RSSSF 1977-09-03, ogol 1977-09-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 2-1 Caxias: RSSSF 1977-09-04, ogol 1977-09-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 1-0 Brasil de Pelotas: RSSSF 1977-09-04, ogol 1977-09-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 0-1 Internacional: RSSSF 1977-09-04, ogol 1977-09-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 1-1 Pelotas: RSSSF 1977-09-04, ogol 1977-09-11; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 4-0 Esportivo-RS: RSSSF 1977-09-07, ogol 1977-09-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 0-2 Juventude: RSSSF 1977-09-07, ogol 1977-09-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-2 Grêmio: RSSSF 1977-09-07, ogol 1977-09-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 3-1 Cruzeiro-RS: RSSSF 1977-09-07, ogol 1977-09-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 1-1 Santa Cruz-RS: RSSSF 1977-09-08, ogol 1977-09-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 0-1 Caxias: RSSSF 1977-09-11, ogol 1977-09-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 0-1 Novo Hamburgo: RSSSF 1977-09-11, ogol 1977-09-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 0-0 Grêmio: RSSSF 1977-09-11, ogol 1977-09-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 0-0 Cruzeiro-RS: RSSSF 1977-09-11, ogol 1977-09-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Pelotas 0-0 Brasil de Pelotas: RSSSF 1977-09-11, ogol 1977-09-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 1-0 Santa Cruz-RS: RSSSF 1977-09-14, ogol 1977-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 4-1 Pelotas: RSSSF 1977-09-14, ogol 1977-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 0-1 Internacional: RSSSF 1977-09-14, ogol 1977-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 1-0 Juventude: RSSSF 1977-09-14, ogol 1977-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 0-0 Cruzeiro-RS: RSSSF 1977-09-14, ogol 1977-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cruzeiro-RS 0-0 Pelotas: RSSSF 1977-09-17, ogol 1977-09-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasil de Pelotas 0-1 Juventude: RSSSF 1977-09-18, ogol 1977-09-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 1-3 Esportivo-RS: RSSSF 1977-09-18, ogol 1977-09-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 2-0 Internacional: RSSSF 1977-09-18, ogol 1977-09-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 1-0 Novo Hamburgo: RSSSF 1977-09-18, ogol 1977-09-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 1-0 Internacional: RSSSF 1977-09-25, ogol 1977-10-02; fica a da RSSSF
- datas_corrigidas.csv: Estrela-RS x Bagé achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: Brasil de Pelotas x Cachoeira achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: Esportivo-RS x São Paulo-RS achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: 14 de Julho-PF x Internacional achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: Cachoeira x Bagé achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Esportivo-RS x Caxias achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: São Luiz x Estrela-RS achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Internacional x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-04-26, na linha 1977-05-03) -> 1977-04-26
- datas_corrigidas.csv: Bagé x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Caxias x 14 de Julho-PF achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: São Paulo-RS x Internacional achado pelo confronto e o placar (data no pacote 1977-04-28, na linha 1977-05-05) -> 1977-04-28
- datas_corrigidas.csv: São Luiz x São Paulo-RS achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: Caxias x Estrela-RS achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: 14 de Julho-PF x Cachoeira achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: São Paulo-RS x Cachoeira achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Caxias x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Esportivo-RS x 14 de Julho-PF achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Bagé x São Luiz achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Cachoeira x Internacional achado pelo confronto e o placar (data no pacote 1977-05-13, na linha 1977-05-20) -> 1977-05-13
- datas_corrigidas.csv: Estrela-RS x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-05-15, na linha 1977-05-22) -> 1977-05-15
- datas_corrigidas.csv: Internacional x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-05-16, na linha 1977-05-23) -> 1977-05-16
- datas_corrigidas.csv: São Luiz x Internacional achado pelo confronto e o placar (data no pacote 1977-05-19, na linha 1977-05-26) -> 1977-05-19
- datas_corrigidas.csv: Internacional x Caxias achado pelo confronto e o placar (data no pacote 1977-05-22, na linha 1977-05-29) -> 1977-05-22
- datas_corrigidas.csv: Novo Hamburgo x Juventude achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: Guarany de Bagé x Riograndense achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: Grêmio x Gaúcho achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: AE Santo Ângelo x SE São Borja achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: Ypiranga-RS x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-04-21, na linha 1977-04-28) -> 1977-04-21
- datas_corrigidas.csv: Pelotas x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-04-21, na linha 1977-04-28) -> 1977-04-21
- datas_corrigidas.csv: AE Santo Ângelo x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Riograndense x Pelotas achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Juventude x Grêmio achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Gaúcho x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Cruzeiro-RS x Guarany de Bagé achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: SE São Borja x Ypiranga-RS achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Santa Cruz-RS x Ypiranga-RS achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Gaúcho x Guarany de Bagé achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: SE São Borja x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Riograndense x AE Santo Ângelo achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Cruzeiro-RS x Juventude achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Pelotas x Grêmio achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Grêmio x AE Santo Ângelo achado pelo confronto e o placar (data no pacote 1977-04-30, na linha 1977-05-07) -> 1977-04-30
- datas_corrigidas.csv: Novo Hamburgo x Gaúcho achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: Riograndense x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: Guarany de Bagé x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: Ypiranga-RS x Juventude achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: SE São Borja x Pelotas achado pelo confronto e o placar (data no pacote 1977-05-01, na linha 1977-05-08) -> 1977-05-01
- datas_corrigidas.csv: AE Santo Ângelo x Pelotas achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Ypiranga-RS x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Grêmio x SE São Borja achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Santa Cruz-RS x Riograndense achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Juventude x Guarany de Bagé achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Cruzeiro-RS x Gaúcho achado pelo confronto e o placar (data no pacote 1977-05-15, na linha 1977-05-22) -> 1977-05-15
- datas_corrigidas.csv: Internacional x Pelotas achado pelo confronto e o placar (data no pacote 1977-06-19, na linha 1977-06-26) -> 1977-06-19
- datas_corrigidas.csv: Grêmio x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-06-25, na linha 1977-07-02) -> 1977-06-25
- datas_corrigidas.csv: Internacional x Juventude achado pelo confronto e o placar (data no pacote 1977-06-26, na linha 1977-07-03) -> 1977-06-26
- datas_corrigidas.csv: Juventude x Pelotas achado pelo confronto e o placar (data no pacote 1977-06-29, na linha 1977-07-06) -> 1977-06-29
- datas_corrigidas.csv: Caxias x Grêmio achado pelo confronto e o placar (data no pacote 1977-07-03, na linha 1977-07-10) -> 1977-07-03
- datas_corrigidas.csv: Pelotas x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-07-03, na linha 1977-07-10) -> 1977-07-03
- datas_corrigidas.csv: Pelotas x Caxias achado pelo confronto e o placar (data no pacote 1977-07-09, na linha 1977-07-16) -> 1977-07-09
- datas_corrigidas.csv: Novo Hamburgo x Grêmio achado pelo confronto e o placar (data no pacote 1977-07-10, na linha 1977-07-17) -> 1977-07-10
- datas_corrigidas.csv: Santa Cruz-RS x Juventude achado pelo confronto e o placar (data no pacote 1977-07-10, na linha 1977-07-17) -> 1977-07-10
- datas_corrigidas.csv: Esportivo-RS x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-07-14, na linha 1977-07-21) -> 1977-07-14
- datas_corrigidas.csv: Internacional x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-07-15, na linha 1977-07-22) -> 1977-07-15
- datas_corrigidas.csv: Caxias x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-07-15, na linha 1977-07-22) -> 1977-07-15
- datas_corrigidas.csv: Brasil de Pelotas x Internacional achado pelo confronto e o placar (data no pacote 1977-07-17, na linha 1977-07-24) -> 1977-07-17
- datas_corrigidas.csv: Esportivo-RS x Juventude achado pelo confronto e o placar (data no pacote 1977-07-17, na linha 1977-07-24) -> 1977-07-17
- datas_corrigidas.csv: Santa Cruz-RS x Grêmio achado pelo confronto e o placar (data no pacote 1977-07-17, na linha 1977-07-24) -> 1977-07-17
- datas_corrigidas.csv: Novo Hamburgo x Pelotas achado pelo confronto e o placar (data no pacote 1977-07-17, na linha 1977-07-24) -> 1977-07-17
- datas_corrigidas.csv: Cruzeiro-RS x Caxias achado pelo confronto e o placar (data no pacote 1977-07-17, na linha 1977-07-24) -> 1977-07-17
- datas_corrigidas.csv: Caxias x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-07-20, na linha 1977-07-27) -> 1977-07-20
- datas_corrigidas.csv: Novo Hamburgo x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-07-20, na linha 1977-07-27) -> 1977-07-20
- datas_corrigidas.csv: Esportivo-RS x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-07-24, na linha 1977-07-31) -> 1977-07-24
- datas_corrigidas.csv: Brasil de Pelotas x Pelotas achado pelo confronto e o placar (data no pacote 1977-07-24, na linha 1977-07-31) -> 1977-07-24
- datas_corrigidas.csv: Grêmio x Juventude achado pelo confronto e o placar (data no pacote 1977-07-24, na linha 1977-07-31) -> 1977-07-24
- datas_corrigidas.csv: Santa Cruz-RS x Caxias achado pelo confronto e o placar (data no pacote 1977-07-24, na linha 1977-07-31) -> 1977-07-24
- datas_corrigidas.csv: Juventude x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-07-28, na linha 1977-08-04) -> 1977-07-28
- datas_corrigidas.csv: Cruzeiro-RS x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-07-28, na linha 1977-08-04) -> 1977-07-28
- datas_corrigidas.csv: Juventude x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-07-30, na linha 1977-08-06) -> 1977-07-30
- datas_corrigidas.csv: Santa Cruz-RS x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-07-31, na linha 1977-08-07) -> 1977-07-31
- datas_corrigidas.csv: Novo Hamburgo x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-07-31, na linha 1977-08-07) -> 1977-07-31
- datas_corrigidas.csv: Grêmio x Pelotas achado pelo confronto e o placar (data no pacote 1977-07-31, na linha 1977-08-07) -> 1977-07-31
- datas_corrigidas.csv: Internacional x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-08-03, na linha 1977-08-10) -> 1977-08-03
- datas_corrigidas.csv: Pelotas x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-08-04, na linha 1977-08-11) -> 1977-08-04
- datas_corrigidas.csv: Santa Cruz-RS x Internacional achado pelo confronto e o placar (data no pacote 1977-08-07, na linha 1977-08-14) -> 1977-08-07
- datas_corrigidas.csv: Grêmio x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-08-07, na linha 1977-08-14) -> 1977-08-07
- datas_corrigidas.csv: Novo Hamburgo x Caxias achado pelo confronto e o placar (data no pacote 1977-08-07, na linha 1977-08-14) -> 1977-08-07
- datas_corrigidas.csv: Caxias x Internacional achado pelo confronto e o placar (data no pacote 1977-08-09, na linha 1977-08-16) -> 1977-08-09
- datas_corrigidas.csv: Cruzeiro-RS x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-08-10, na linha 1977-08-17) -> 1977-08-10
- datas_corrigidas.csv: Pelotas x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-08-13, na linha 1977-08-20) -> 1977-08-13
- datas_corrigidas.csv: Brasil de Pelotas x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-08-14, na linha 1977-08-21) -> 1977-08-14
- datas_corrigidas.csv: Juventude x Caxias achado pelo confronto e o placar (data no pacote 1977-08-14, na linha 1977-08-21) -> 1977-08-14
- datas_corrigidas.csv: Grêmio x Internacional achado pelo confronto e o placar (data no pacote 1977-08-14, na linha 1977-08-21) -> 1977-08-14
- datas_corrigidas.csv: Brasil de Pelotas x Grêmio achado pelo confronto e o placar (data no pacote 1977-08-17, na linha 1977-08-24) -> 1977-08-17
- datas_corrigidas.csv: Esportivo-RS x Internacional achado pelo confronto e o placar (data no pacote 1977-08-17, na linha 1977-08-24) -> 1977-08-17
- datas_corrigidas.csv: Caxias x Pelotas achado pelo confronto e o placar (data no pacote 1977-08-20, na linha 1977-08-27) -> 1977-08-20
- datas_corrigidas.csv: Grêmio x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-08-20, na linha 1977-08-27) -> 1977-08-20
- datas_corrigidas.csv: Juventude x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-08-21, na linha 1977-08-28) -> 1977-08-21
- datas_corrigidas.csv: Internacional x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-08-21, na linha 1977-08-28) -> 1977-08-21
- datas_corrigidas.csv: Esportivo-RS x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-08-21, na linha 1977-08-28) -> 1977-08-21
- datas_corrigidas.csv: Pelotas x Juventude achado pelo confronto e o placar (data no pacote 1977-08-24, na linha 1977-08-31) -> 1977-08-24
- datas_corrigidas.csv: Novo Hamburgo x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-08-24, na linha 1977-08-31) -> 1977-08-24
- datas_corrigidas.csv: Grêmio x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-08-24, na linha 1977-08-31) -> 1977-08-24
- datas_corrigidas.csv: Esportivo-RS x Caxias achado pelo confronto e o placar (data no pacote 1977-08-24, na linha 1977-08-31) -> 1977-08-24
- datas_corrigidas.csv: Internacional x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-08-25, na linha 1977-09-01) -> 1977-08-25
- datas_corrigidas.csv: Brasil de Pelotas x Caxias achado pelo confronto e o placar (data no pacote 1977-08-27, na linha 1977-09-03) -> 1977-08-27
- datas_corrigidas.csv: Esportivo-RS x Grêmio achado pelo confronto e o placar (data no pacote 1977-08-28, na linha 1977-09-04) -> 1977-08-28
- datas_corrigidas.csv: Cruzeiro-RS x Juventude achado pelo confronto e o placar (data no pacote 1977-08-28, na linha 1977-09-04) -> 1977-08-28
- datas_corrigidas.csv: Pelotas x Internacional achado pelo confronto e o placar (data no pacote 1977-08-28, na linha 1977-09-04) -> 1977-08-28
- datas_corrigidas.csv: Santa Cruz-RS x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-08-28, na linha 1977-09-04) -> 1977-08-28
- datas_corrigidas.csv: Juventude x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-08-31, na linha 1977-09-07) -> 1977-08-31
- datas_corrigidas.csv: Internacional x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-08-31, na linha 1977-09-07) -> 1977-08-31
- datas_corrigidas.csv: Pelotas x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-08-31, na linha 1977-09-07) -> 1977-08-31
- datas_corrigidas.csv: Caxias x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-09-01, na linha 1977-09-08) -> 1977-09-01
- datas_corrigidas.csv: Grêmio x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-09-01, na linha 1977-09-08) -> 1977-09-01
- datas_corrigidas.csv: Cruzeiro-RS x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-09-03, na linha 1977-09-10) -> 1977-09-03
- datas_corrigidas.csv: Grêmio x Caxias achado pelo confronto e o placar (data no pacote 1977-09-04, na linha 1977-09-11) -> 1977-09-04
- datas_corrigidas.csv: Novo Hamburgo x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-09-04, na linha 1977-09-11) -> 1977-09-04
- datas_corrigidas.csv: Juventude x Internacional achado pelo confronto e o placar (data no pacote 1977-09-04, na linha 1977-09-11) -> 1977-09-04
- datas_corrigidas.csv: Santa Cruz-RS x Pelotas achado pelo confronto e o placar (data no pacote 1977-09-04, na linha 1977-09-11) -> 1977-09-04
- datas_corrigidas.csv: Internacional x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-09-07, na linha 1977-09-14) -> 1977-09-07
- datas_corrigidas.csv: Novo Hamburgo x Juventude achado pelo confronto e o placar (data no pacote 1977-09-07, na linha 1977-09-14) -> 1977-09-07
- datas_corrigidas.csv: Pelotas x Grêmio achado pelo confronto e o placar (data no pacote 1977-09-07, na linha 1977-09-14) -> 1977-09-07
- datas_corrigidas.csv: Caxias x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-09-07, na linha 1977-09-14) -> 1977-09-07
- datas_corrigidas.csv: Brasil de Pelotas x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-09-08, na linha 1977-09-15) -> 1977-09-08
- datas_corrigidas.csv: Internacional x Caxias achado pelo confronto e o placar (data no pacote 1977-09-11, na linha 1977-09-18) -> 1977-09-11
- datas_corrigidas.csv: Esportivo-RS x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-09-11, na linha 1977-09-18) -> 1977-09-11
- datas_corrigidas.csv: Juventude x Grêmio achado pelo confronto e o placar (data no pacote 1977-09-11, na linha 1977-09-18) -> 1977-09-11
- datas_corrigidas.csv: Santa Cruz-RS x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-09-11, na linha 1977-09-18) -> 1977-09-11
- datas_corrigidas.csv: Pelotas x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-09-11, na linha 1977-09-18) -> 1977-09-11
- datas_corrigidas.csv: Grêmio x Santa Cruz-RS achado pelo confronto e o placar (data no pacote 1977-09-14, na linha 1977-09-21) -> 1977-09-14
- datas_corrigidas.csv: Esportivo-RS x Pelotas achado pelo confronto e o placar (data no pacote 1977-09-14, na linha 1977-09-21) -> 1977-09-14
- datas_corrigidas.csv: Novo Hamburgo x Internacional achado pelo confronto e o placar (data no pacote 1977-09-14, na linha 1977-09-21) -> 1977-09-14
- datas_corrigidas.csv: Brasil de Pelotas x Cruzeiro-RS achado pelo confronto e o placar (data no pacote 1977-09-14, na linha 1977-09-21) -> 1977-09-14
- datas_corrigidas.csv: Santa Cruz-RS x Esportivo-RS achado pelo confronto e o placar (data no pacote 1977-09-18, na linha 1977-09-25) -> 1977-09-18
- datas_corrigidas.csv: Grêmio x Internacional achado pelo confronto e o placar (data no pacote 1977-09-18, na linha 1977-09-25) -> 1977-09-18
- datas_corrigidas.csv: Caxias x Novo Hamburgo achado pelo confronto e o placar (data no pacote 1977-09-18, na linha 1977-09-25) -> 1977-09-18
- datas_corrigidas.csv: Grêmio x Internacional achado pelo confronto e o placar (data no pacote 1977-06-03, na linha 1977-06-10) -> 1977-06-03
- datas_corrigidas.csv: Grêmio x Internacional achado pelo confronto e o placar (data no pacote 1977-09-25, na linha 1977-10-02) -> 1977-09-25
- datas_corrigidas.csv: Inter de Santa Maria x São Luiz achado pelo confronto e o placar (data no pacote 1977-04-20, na linha 1977-04-27) -> 1977-04-20
- datas_corrigidas.csv: Atlético-RS x Caxias achado pelo confronto e o placar (data no pacote 1977-04-21, na linha 1977-04-28) -> 1977-04-21
- datas_corrigidas.csv: São Paulo-RS x Inter de Santa Maria achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: Atlético-RS x 14 de Julho-PF achado pelo confronto e o placar (data no pacote 1977-04-24, na linha 1977-05-01) -> 1977-04-24
- datas_corrigidas.csv: São Luiz x Atlético-RS achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Cachoeira x Inter de Santa Maria achado pelo confronto e o placar (data no pacote 1977-04-27, na linha 1977-05-04) -> 1977-04-27
- datas_corrigidas.csv: Inter de Santa Maria x Bagé achado pelo confronto e o placar (data no pacote 1977-04-30, na linha 1977-05-07) -> 1977-04-30
- datas_corrigidas.csv: Brasil de Pelotas x Atlético-RS achado pelo confronto e o placar (data no pacote 1977-04-30, na linha 1977-05-07) -> 1977-04-30
- datas_corrigidas.csv: Atlético-RS x Estrela-RS achado pelo confronto e o placar (data no pacote 1977-05-04, na linha 1977-05-11) -> 1977-05-04
- datas_corrigidas.csv: Internacional x Atlético-RS achado pelo confronto e o placar (data no pacote 1977-05-10, na linha 1977-05-17) -> 1977-05-10
- datas_corrigidas.csv: Internacional x Inter de Santa Maria achado pelo confronto e o placar (data no pacote 1977-05-25, na linha 1977-06-01) -> 1977-05-25
- datas_corrigidas.csv: Juventude x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 1977-07-02, na linha 1977-07-09) -> 1977-07-02
- datas_corrigidas.csv: Brasil de Pelotas x Juventude achado pelo confronto e o placar (data no pacote 1977-09-18, na linha 1977-09-25) -> 1977-09-18
- 5 linha(s) do datas_corrigidas.csv já com a data certa pela página (o leitor lê a data): podem sair do arquivo
- 152 datas corrigidas (datas_corrigidas.csv; ex.: Estrela-RS x Bagé 1977-04-27 -> 1977-04-20, Futebol Nacional e RSSSF (o ogol dá a semana seguinte; BRARS1-007))

### 1978

- jogos do Futebol Nacional (417): a página do Futebol Nacional tem 245 dos 417 jogos do Futebol Nacional (faltam as etapas da 1ª fase)

### 1979

- jogos do Futebol Nacional (499): a página do Futebol Nacional tem 437 dos 499 jogos do Futebol Nacional (falta o Torneio de Descenso)
- 9 datas corrigidas (datas_corrigidas.csv; ex.: Brasil de Pelotas x Bagé 1979-04-01 -> 1979-04-04, página do Futebol Nacional (a rodada do meio da semana em 04/04); o Futebol Nacional põe duas rodadas em 01/04 (RC5-143))

### 1980

- tabela publicada x jogos — CLASSIFICAÇÂO SEGUNDO TURNO / -: Juventude tabela [15, 6, 7, 2, 10, 12] jogos [15, 6, 7, 2, 16, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Critério de desempate: Numero de Vitorias / -: Juventude tabela [40, 11, 16, 13, 29, 38] jogos [40, 10, 18, 12, 29, 38] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Internacional 0-0 Grêmio, ogol Grêmio 0-0 Internacional (1980-11-05); fica a RSSSF
- placar diferente no ogol — Pelotas x São Paulo-RS (1980-07-27): RSSSF 0-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Esportivo-RS x Farroupilha (1980-10-01): RSSSF 2-2, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Guarany de Bagé x Farroupilha (1980-10-16): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 97 jogos, com o Futebol Nacional dando a do ogol (ex.: Grêmio x Caxias, ogol 1980-07-20); fica a do ogol
- mando invertido no ogol — RSSSF Grêmio 0-0 Internacional, ogol Internacional 0-0 Grêmio (1980-11-23); fica a RSSSF
- 5 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Internacional  -> 1980-11-05, Futebol Nacional (jogo sem data na página; BRARS1-005))
- Fase final: Grêmio +1 ponto(s) (tabela da página: 18 pontos com 7 V e 3 E; punição ou bônus)
- Fase final: Internacional +1 ponto(s) (tabela da página: 17 pontos com 7 V e 2 E; punição ou bônus)

### 1981

- tabela publicada x jogos — 2º Turno / -: Grêmio tabela [11, 8, 3, 0, 20, 3] jogos [11, 8, 3, 0, 22, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: São Paulo-RS tabela [11, 4, 3, 4, 8, 9] jogos [11, 4, 3, 4, 8, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Internacional tabela [22, 15, 5, 2, 34, 8] jogos [36, 23, 9, 4, 62, 17] — a tabela conta 22 jogos e as fontes trazem 36
- tabela publicada x jogos — Fase final / -: Inter de Santa Maria tabela [22, 6, 11, 5, 22, 18] jogos [20, 5, 10, 5, 18, 17] — a tabela conta 22 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Inter de Santa Maria tabela [14, 6, 7, 1, 18, 9] jogos [13, 6, 6, 1, 18, 9] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Caxias tabela [14, 4, 3, 7, 15, 12] jogos [13, 4, 2, 7, 13, 12] — a tabela conta 14 jogos e as fontes trazem 13
- jogo só no ogol, incluído em 1. TURNO: Guarany de Bagé 1-1 Internacional (1981-06-21)
- jogo só no ogol, incluído em 1. TURNO: Juventude 0-0 Internacional (1981-07-05)
- jogo só no ogol, incluído em 1. TURNO: SE São Borja 0-1 Internacional (1981-07-09)
- jogo só no ogol, incluído em 1. TURNO: Internacional 0-1 São Paulo-RS (1981-07-19)
- jogo só no ogol, incluído em 1. TURNO: Grêmio 0-0 Internacional (1981-07-26)
- jogo só no ogol, incluído em 1. TURNO: Inter de Santa Maria 0-0 Caxias (1981-08-02)
- jogo só no ogol, incluído em 1. TURNO: SE São Borja 4-1 Juventude (1981-08-08)
- jogo só no ogol, incluído em 2 TURNO: Internacional 2-0 SE São Borja (1981-09-06)
- jogo só no ogol, incluído em 2 TURNO: Inter de Santa Maria 4-1 São Gabriel (1981-09-06)
- jogo só no ogol, incluído em 2 TURNO: Brasil de Pelotas 1-0 Caxias (1981-09-06)
- jogo só no ogol, incluído em 2 TURNO: Guarany de Bagé 1-1 Armour (1981-09-06)
- jogo só no ogol, incluído em 2 TURNO: São Paulo-RS 0-1 Internacional (1981-09-20)
- jogo só no ogol, incluído em 2 TURNO: Armour 1-2 Internacional (1981-09-30)
- jogo só no ogol, incluído em 2 TURNO: Internacional 0-0 Grêmio (1981-10-07)
- jogo só no ogol, incluído em FASE FINAL: SE São Borja 0-2 Internacional (1981-10-14)
- jogo só no ogol, incluído em FASE FINAL: Internacional 3-0 São Paulo-RS (1981-10-21)
- jogo só no ogol, incluído em FASE FINAL: Internacional 2-1 Grêmio (1981-11-04)
- jogo só no ogol, incluído em FASE FINAL: Novo Hamburgo 1-1 Internacional (1981-11-25)
- jogo só no ogol, incluído em FASE FINAL: Grêmio 1-1 Internacional (1981-11-29)
- rebaixados pelo nome escrito no texto da página: São Gabriel

### 1982

- tabela publicada x jogos — 1º Turno / -: Internacional tabela [11, 9, 1, 1, 24, 5] jogos [11, 9, 1, 1, 26, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Grêmio tabela [11, 9, 1, 1, 20, 4] jogos [11, 9, 1, 1, 20, 3] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Inter de Santa Maria tabela [11, 6, 2, 3, 15, 7] jogos [11, 5, 3, 3, 14, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: SE São Borja tabela [11, 4, 4, 3, 13, 12] jogos [11, 3, 4, 4, 12, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Esportivo-RS tabela [11, 4, 1, 6, 12, 13] jogos [11, 4, 1, 6, 11, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Juventude tabela [11, 2, 4, 5, 6, 17] jogos [11, 3, 5, 3, 7, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Grêmio tabela [11, 7, 3, 1, 16, 6] jogos [11, 7, 3, 1, 19, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Esportivo-RS tabela [11, 7, 2, 2, 14, 7] jogos [10, 6, 2, 2, 12, 6] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: Novo Hamburgo tabela [11, 3, 5, 3, 12, 13] jogos [11, 3, 5, 3, 11, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Inter de Santa Maria tabela [11, 3, 3, 5, 12, 14] jogos [10, 3, 3, 4, 11, 12] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: SE São Borja tabela [11, 3, 3, 5, 7, 13] jogos [11, 3, 3, 5, 7, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Esportivo-RS tabela [10, 3, 5, 2, 10, 9] jogos [11, 4, 5, 2, 12, 10] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Inter de Santa Maria tabela [10, 0, 3, 7, 6, 18] jogos [11, 0, 3, 8, 7, 20] — a tabela conta 10 jogos e as fontes trazem 11
- jogo só no ogol, incluído em PRIMEIRO TURNO: São Paulo-RS 0-1 Internacional (1982-07-26)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Inter de Santa Maria 2-0 Novo Hamburgo (1982-08-01)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Brasil de Pelotas 0-0 Guarany de Bagé (1982-08-01)
- jogo só no ogol, incluído em PRIMEIRO TURNO: SE São Borja 4-1 Esportivo-RS (1982-08-01)
- jogo só no ogol, incluído em 2. TURNO: Juventude 2-1 Internacional (1982-09-19)
- jogo só no ogol, incluído em 2. TURNO: Internacional 1-1 São Paulo-RS (1982-10-06)
- jogo só no ogol, incluído em 2. TURNO: SE São Borja 2-0 Novo Hamburgo (1982-10-06)
- jogo só no ogol, incluído em FASE FINAL: São Paulo-RS 0-1 Internacional (1982-10-20)
- jogo só no ogol, incluído em FASE FINAL: Esportivo-RS 2-1 Inter de Santa Maria (1982-11-07)
- jogo só no ogol, incluído em FASE FINAL: Internacional 3-1 Grêmio (1982-11-07)
- jogo só no ogol, incluído em FASE FINAL: Novo Hamburgo 0-0 Internacional (1982-11-14)
- só na RSSSF (não achado no ogol): Grêmio 0-2 Internacional (None)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Internacional  -> 1982-11-28, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 1983

- tabela publicada x jogos — 2º Turno / -: Internacional tabela [22, 8, 11, 3, 20, 11] jogos [37, 16, 18, 3, 41, 18] — a tabela conta 22 jogos e as fontes trazem 37
- tabela publicada x jogos — 2º Turno / -: Grêmio tabela [22, 8, 10, 4, 23, 14] jogos [40, 14, 16, 10, 41, 29] — a tabela conta 22 jogos e as fontes trazem 40
- tabela publicada x jogos — 2º Turno / -: São Paulo-RS tabela [22, 8, 10, 4, 24, 15] jogos [38, 11, 16, 11, 39, 39] — a tabela conta 22 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Esportivo-RS tabela [22, 8, 10, 4, 21, 17] jogos [37, 10, 18, 9, 32, 31] — a tabela conta 22 jogos e as fontes trazem 37
- tabela publicada x jogos — 2º Turno / -: SE São Borja tabela [22, 8, 8, 6, 21, 17] jogos [36, 10, 14, 12, 28, 32] — a tabela conta 22 jogos e as fontes trazem 36
- tabela publicada x jogos — 2º Turno / -: Novo Hamburgo tabela [22, 7, 10, 5, 17, 13] jogos [36, 11, 15, 10, 27, 26] — a tabela conta 22 jogos e as fontes trazem 36
- tabela publicada x jogos — 2º Turno / -: Brasil de Pelotas tabela [22, 7, 9, 6, 15, 18] jogos [38, 13, 16, 9, 33, 29] — a tabela conta 22 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Juventude tabela [22, 6, 10, 6, 18, 14] jogos [36, 12, 13, 11, 32, 31] — a tabela conta 22 jogos e as fontes trazem 36
- tabela publicada x jogos — Fase final / -: Grêmio tabela [14, 6, 4, 4, 18, 11] jogos [15, 6, 4, 5, 19, 13] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Novo Hamburgo tabela [14, 4, 5, 5, 10, 13] jogos [15, 5, 5, 5, 12, 14] — a tabela conta 14 jogos e as fontes trazem 15
- jogo só no ogol, incluído em 1" TURNO: Internacional 2-1 São Paulo-RS (1983-07-06)
- jogo só no ogol, incluído em 1" TURNO: Internacional 0-0 Caxias (1983-07-26)
- jogo só no ogol, incluído em 1" TURNO: Brasil de Pelotas 0-0 Grêmio (1983-08-07)
- jogo só no ogol, incluído em 2" TURNO: Internacional 0-0 SE São Borja (1983-09-07)
- jogo só no ogol, incluído em 2" TURNO: Inter de Santa Maria 0-1 Grêmio (1983-09-07)
- jogo só no ogol, incluído em 2" TURNO: Grêmio 0-0 Brasil de Pelotas (1983-09-11)
- jogo só no ogol, incluído em 2" TURNO: Caxias 0-1 Internacional (1983-09-29)
- jogo só no ogol, incluído em 2" TURNO: Brasil de Pelotas 0-0 Internacional (1983-10-04)
- jogo só no ogol, incluído em 2" TURNO: Internacional 2-0 Esportivo-RS (1983-10-09)
- jogo só no ogol, incluído em FASE FINAL: SE São Borja 0-0 Internacional (1983-10-12)
- jogo só no ogol, incluído em FASE FINAL: SE São Borja 1-0 Grêmio (1983-10-23)
- jogo só no ogol, incluído em FASE FINAL: Internacional 2-0 Brasil de Pelotas (1983-10-26)
- jogo só no ogol, incluído em FASE FINAL: Novo Hamburgo 2-1 Grêmio (1983-11-23)
- Fase final: Internacional +1 ponto(s) (tabela da página: 22 pontos com 7 V e 7 E; punição ou bônus)
- Fase final: São Paulo-RS +2 ponto(s) (tabela da página: 11 pontos com 2 V e 5 E; punição ou bônus)

### 1984

- sem ocorrências

### 1985

- jogo só no ogol, incluído em 1. TURNO: Esportivo-RS 0-0 Internacional (1985-09-15)
- jogo só no ogol, incluído em 1. TURNO: Internacional 0-1 Novo Hamburgo (1985-09-29)
- jogo só no ogol, incluído em 1. TURNO: Internacional 2-0 Grêmio (1985-10-20)
- jogo só no ogol, incluído em 2. TURNO: Caxias 1-1 Internacional (1985-10-23)

### 1986

- tabela publicada x jogos — Primeira fase / -: Esportivo-RS tabela [13, 4, 6, 3, 13, 10] jogos [13, 4, 6, 3, 13, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [13, 3, 8, 2, 12, 16] jogos [13, 3, 8, 2, 12, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: SE São Borja tabela [13, 4, 3, 6, 10, 18] jogos [13, 4, 3, 6, 16, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Esportivo-RS tabela [13, 3, 3, 7, 12, 26] jogos [13, 3, 3, 7, 12, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- Fase final: Grêmio +1 ponto(s) (tabela da página: 11 pontos com 4 V e 2 E; punição ou bônus)
- Fase final: Internacional +1 ponto(s) (tabela da página: 8 pontos com 2 V e 3 E; punição ou bônus)

### 1987

- tabela publicada x jogos — Primeira fase / -: Caxias tabela [6, 3, 1, 2, 6, 5] jogos [42, 14, 19, 9, 44, 37] — a tabela conta 6 jogos e as fontes trazem 42
- tabela publicada x jogos — Primeira fase / -: Grêmio tabela [6, 3, 1, 2, 6, 5] jogos [49, 23, 18, 8, 65, 33] — a tabela conta 6 jogos e as fontes trazem 49
- tabela publicada x jogos — Primeira fase / -: Internacional tabela [6, 2, 1, 3, 6, 6] jogos [49, 25, 16, 8, 74, 29] — a tabela conta 6 jogos e as fontes trazem 49
- tabela publicada x jogos — Primeira fase / -: Juventude tabela [6, 1, 3, 2, 4, 6] jogos [48, 16, 21, 11, 45, 39] — a tabela conta 6 jogos e as fontes trazem 48
- tabela publicada x jogos — Segunda fase / -: Internacional tabela [13, 6, 6, 1, 19, 5] jogos [20, 10, 8, 2, 27, 8] — a tabela conta 13 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Juventude tabela [13, 5, 8, 0, 15, 8] jogos [20, 7, 10, 3, 21, 14] — a tabela conta 13 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Inter de Santa Maria tabela [13, 4, 8, 1, 11, 3] jogos [19, 5, 8, 6, 12, 11] — a tabela conta 13 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Grêmio tabela [13, 6, 3, 4, 15, 6] jogos [20, 9, 6, 5, 23, 12] — a tabela conta 13 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Caxias tabela [13, 4, 4, 5, 12, 14] jogos [16, 5, 5, 6, 15, 17] — a tabela conta 13 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Internacional tabela [6, 4, 1, 1, 10, 4] jogos [49, 25, 16, 8, 74, 29] — a tabela conta 6 jogos e as fontes trazem 49
- tabela publicada x jogos — Segunda fase / -: Grêmio tabela [6, 3, 3, 0, 8, 3] jogos [49, 23, 18, 8, 65, 33] — a tabela conta 6 jogos e as fontes trazem 49
- tabela publicada x jogos — Segunda fase / -: Juventude tabela [6, 1, 2, 3, 4, 8] jogos [48, 16, 21, 11, 45, 39] — a tabela conta 6 jogos e as fontes trazem 48
- tabela publicada x jogos — Segunda fase / -: Inter de Santa Maria tabela [6, 1, 0, 5, 1, 8] jogos [32, 7, 13, 12, 19, 26] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Primeira fase / -: Esportivo-RS tabela [26, 10, 8, 8, 27, 25] jogos [25, 10, 7, 8, 26, 25] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Brasil de Pelotas tabela [26, 6, 15, 5, 22, 18] jogos [25, 6, 14, 5, 21, 17] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Novo Hamburgo tabela [26, 5, 8, 13, 25, 37] jogos [26, 5, 8, 13, 26, 37] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — CHAMPIONSHIP TOURNAMENT STANDINGS / -: Grêmio tabela [10, 6, 4, 0, 17, 7] jogos [13, 7, 6, 0, 20, 7] — a tabela conta 10 jogos e as fontes trazem 13
- tabela publicada x jogos — CHAMPIONSHIP TOURNAMENT STANDINGS / -: Internacional tabela [10, 5, 3, 2, 11, 6] jogos [13, 6, 4, 3, 15, 9] — a tabela conta 10 jogos e as fontes trazem 13
- tabela publicada x jogos — CHAMPIONSHIP TOURNAMENT STANDINGS / -: Juventude tabela [10, 3, 3, 4, 8, 9] jogos [12, 3, 4, 5, 8, 13] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Grêmio tabela [48, 24, 15, 9, 65, 33] jogos [49, 23, 18, 8, 65, 33] — a tabela conta 48 jogos e as fontes trazem 49
- tabela publicada x jogos — Fase final / -: Internacional tabela [42, 21, 14, 7, 64, 25] jogos [49, 25, 16, 8, 74, 29] — a tabela conta 42 jogos e as fontes trazem 49
- tabela publicada x jogos — Fase final / -: Esportivo-RS tabela [36, 13, 13, 10, 33, 33] jogos [36, 13, 13, 10, 33, 34] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Caxias tabela [42, 15, 17, 10, 44, 37] jogos [42, 14, 19, 9, 44, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Novo Hamburgo tabela [26, 5, 8, 13, 25, 37] jogos [26, 5, 8, 13, 26, 37] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar corrigido pelo ogol — Santa Cruz-RS x Lajeadense (1987-02-23): RSSSF 2-1, ogol 2-2; fica o do ogol, que fecha com a tabela publicada
- placar corrigido pelo ogol — Inter de Santa Maria x Pelotas (1987-05-20): RSSSF 0-0, ogol 1-1; fica o do ogol, que fecha com a tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 2-1 Lajeadense: RSSSF 1987-02-06, ogol 1987-02-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Inter de Santa Maria 1-1 Pelotas: RSSSF 1987-05-20, ogol 1987-05-26; fica a da RSSSF
- jogo só no ogol, incluído em FIRST STAGE(FIRST TURN): Internacional 2-0 Juventude (1987-03-22)
- jogo só no ogol, incluído em FIRST STAGE(FIRST TURN): Caxias 0-0 Grêmio (1987-03-22)
- jogo só no ogol, incluído em FIRST STAGE(FIRST TURN): Grêmio 1-1 Juventude (1987-03-25)
- jogo só no ogol, incluído em FIRST STAGE(FIRST TURN): Caxias 2-1 Internacional (1987-03-25)
- jogo só no ogol, incluído em FIRST STAGE(FIRST TURN): Grêmio 2-1 Internacional (1987-03-29)
- jogo só no ogol, incluído em FIRST STAGE(FIRST TURN): Juventude 1-1 Caxias (1987-03-29)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Internacional 1-0 Caxias (1987-04-01)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Juventude 1-0 Grêmio (1987-04-01)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Internacional 0-1 Grêmio (1987-04-05)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Caxias 1-0 Juventude (1987-04-05)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Grêmio 2-2 Caxias (1987-04-08)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Juventude 1-1 Internacional (1987-04-08)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Esportivo-RS 1-1 Brasil de Pelotas (1987-05-17)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Grêmio 2-2 Juventude (1987-05-28)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Inter de Santa Maria 0-1 Internacional (1987-05-28)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Internacional 1-1 Grêmio (1987-05-31)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Juventude 0-1 Inter de Santa Maria (1987-05-31)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Grêmio 1-0 Inter de Santa Maria (1987-06-03)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Juventude 0-1 Internacional (1987-06-03)
- jogo só no ogol, incluído em CHAMPIONSHIP TOURNAMENT: Juventude 0-0 Grêmio (1987-06-07)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Internacional 3-0 Inter de Santa Maria (1987-06-07)
- jogo só no ogol, incluído em CHAMPIONSHIP TOURNAMENT: Internacional 4-0 Juventude (1987-06-10)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Inter de Santa Maria 0-1 Grêmio (1987-06-10)
- jogo só no ogol, incluído em SECOND STAGE(SECOND TURN): Inter de Santa Maria 0-2 Juventude (1987-06-13)
- jogo só no ogol, incluído em CHAMPIONSHIP TOURNAMENT: Grêmio 3-0 Internacional (1987-06-14)
- jogo só no ogol, incluído em CHAMPIONSHIP TOURNAMENT: Grêmio 0-0 Internacional (1987-06-16)
- Fase final: Caxias com 48 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste
- classificação geral da página: Internacional +1 ponto(s) no total (57 pontos com 21 V e 14 E)
- classificação geral da página: Caxias +1 ponto(s) no total (10 pontos com 2 V e 5 E)

### 1988

- tabela publicada x jogos — 1º Turno / -: Aimoré tabela [7, 3, 2, 2, 8, 6] jogos [7, 3, 2, 2, 8, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Guarany-RS tabela [7, 2, 2, 3, 10, 13] jogos [7, 2, 2, 3, 10, 15] — placar diverge entre RSSSF e ogol em Santa Cruz-RS x Guarany-RS (5-1 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 1º Turno / -: Santa Cruz-RS tabela [7, 3, 3, 1, 9, 6] jogos [7, 3, 3, 1, 11, 6] — placar diverge entre RSSSF e ogol em Santa Cruz-RS x Guarany-RS (5-1 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / GRUPO A: Juventude tabela [6, 2, 2, 2, 5, 7] jogos [6, 2, 2, 2, 5, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Grêmio tabela [13, 9, 2, 2, 28, 10] jogos [17, 13, 2, 2, 36, 12] — a tabela conta 13 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [13, 7, 4, 2, 17, 14] jogos [15, 7, 5, 3, 19, 17] — a tabela conta 13 jogos e as fontes trazem 15
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [13, 5, 6, 2, 13, 9] jogos [14, 5, 6, 3, 15, 12] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Inter de Santa Maria tabela [13, 5, 5, 3, 10, 4] jogos [14, 4, 4, 6, 9, 10] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Juventude tabela [13, 4, 7, 2, 14, 14] jogos [14, 4, 8, 2, 15, 16] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Pelotas tabela [13, 4, 6, 3, 10, 8] jogos [14, 4, 6, 4, 10, 10] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Aimoré tabela [13, 4, 6, 3, 12, 10] jogos [13, 4, 6, 3, 12, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Guarany-RS tabela [13, 3, 6, 4, 15, 18] jogos [13, 3, 6, 4, 15, 20] — placar diverge entre RSSSF e ogol em Santa Cruz-RS x Guarany-RS (5-1 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Grêmio tabela [10, 4, 5, 1, 12, 7] jogos [12, 6, 5, 1, 17, 9] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Caxias tabela [10, 0, 6, 4, 3, 9] jogos [11, 0, 6, 5, 4, 11] — a tabela conta 10 jogos e as fontes trazem 11
- placar diferente no ogol — Santa Cruz-RS x Guarany-RS (1988-03-06): RSSSF 5-1, ogol 3-1; fica o da RSSSF
- mando invertido no ogol — RSSSF Pelotas 2-0 Brasil de Pelotas, ogol Brasil de Pelotas 0-2 Pelotas (1988-03-06); fica a RSSSF
- só na RSSSF (não achado no ogol): Aimoré 1-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Guarany-RS 0-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 0-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 2-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Lajeadense 0-1 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 2-1 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Aimoré 0-4 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-0 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Guarany-RS 1-2 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Lajeadense 0-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Aimoré 1-0 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 0-1 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 0-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Guarany-RS 0-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 3-2 Lajeadense (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-0 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 0-0 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-1 Lajeadense (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Aimoré 3-1 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Guarany-RS 2-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Lajeadense 4-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 4-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Passo Fundo 0-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Lajeadense 1-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 2-0 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Guarany-RS 1-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 2-1 Lajeadense (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Aimoré 1-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Guarany-RS 1-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Lajeadense 1-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-0 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 3-2 Aimoré (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 3-1 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Aimoré 2-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 0-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Lajeadense 2-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Lajeadense 2-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Guarany-RS 3-2 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Aimoré 2-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 0-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Caxias 0-0 Grêmio (None)
- 41 datas corrigidas (datas_corrigidas.csv; ex.: Pelotas x Brasil de Pelotas  -> 1988-03-06, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 17 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- Fase final: Grêmio +2 ponto(s) (tabela da página: 15 pontos com 4 V e 5 E; a página fala em pontos de bônus)

### 1989

- tabela publicada x jogos — Primeira fase / -: Internacional tabela [7, 3, 1, 3, 0, 9] jogos [26, 14, 7, 5, 40, 18] — a tabela conta 7 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [7, 4, 3, 0, 0, 9] jogos [29, 12, 8, 9, 35, 31] — a tabela conta 7 jogos e as fontes trazem 29
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [7, 1, 3, 3, 1, 4] jogos [27, 8, 11, 8, 23, 33] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Inter de Santa Maria tabela [7, 1, 4, 2, 0, 6] jogos [27, 6, 8, 13, 22, 33] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: São Paulo-RS tabela [7, 1, 5, 1, 0, 5] jogos [27, 4, 8, 15, 13, 38] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Lajeadense tabela [7, 5, 0, 2, 5, 15] jogos [27, 5, 9, 13, 24, 39] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Grêmio tabela [13, 7, 4, 2, 0, 1] jogos [26, 14, 9, 3, 45, 20] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Esportivo-RS tabela [12, 7, 3, 2, 0, 2] jogos [27, 10, 10, 7, 26, 17] — a tabela conta 12 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Novo Hamburgo tabela [7, 3, 3, 1, 0, 10] jogos [27, 7, 10, 10, 26, 26] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Quadrangular First Stage Standings / -: Internacional tabela [3, 2, 0, 1, 0, 5] jogos [26, 14, 7, 5, 40, 18] — a tabela conta 3 jogos e as fontes trazem 26
- tabela publicada x jogos — Quadrangular First Stage Standings / -: Passo Fundo tabela [3, 1, 2, 0, 0, 3] jogos [26, 7, 10, 9, 29, 33] — a tabela conta 3 jogos e as fontes trazem 26
- tabela publicada x jogos — Quadrangular First Stage Standings / -: Glória tabela [3, 1, 1, 1, 1, 2] jogos [26, 7, 13, 6, 27, 26] — a tabela conta 3 jogos e as fontes trazem 26
- tabela publicada x jogos — Segunda fase / -: Aimoré tabela [6, 3, 1, 2, 0, 6] jogos [30, 7, 14, 9, 15, 23] — a tabela conta 6 jogos e as fontes trazem 30
- tabela publicada x jogos — Segunda fase / Grupo A: Internacional tabela [6, 3, 3, 0, 0, 10] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Lajeadense tabela [6, 1, 4, 1, 0, 6] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: São Paulo-RS tabela [6, 5, 0, 1, 1, 10] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / -: Juventude tabela [9, 6, 1, 2, 3, 0] jogos [27, 12, 9, 6, 42, 27] — a tabela conta 9 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Novo Hamburgo tabela [6, 4, 1, 1, 4, 9] jogos [27, 7, 10, 10, 26, 26] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — QUADRANGULAR SECOND STAGE STANDINGS / -: Grêmio tabela [3, 1, 0, 2, 0, 2] jogos [26, 14, 9, 3, 45, 20] — a tabela conta 3 jogos e as fontes trazem 26
- tabela publicada x jogos — QUADRANGULAR SECOND STAGE STANDINGS / -: Pelotas tabela [5, 3, 1, 1, 1, 0] jogos [26, 9, 8, 9, 25, 28] — a tabela conta 5 jogos e as fontes trazem 26
- tabela publicada x jogos — QUADRANGULAR SECOND STAGE STANDINGS / -: Aimoré tabela [3, 2, 0, 1, 0, 3] jogos [30, 7, 14, 9, 15, 23] — a tabela conta 3 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Caxias tabela [13, 8, 5, 0, 0, 17] jogos [29, 12, 8, 9, 35, 31] — a tabela conta 13 jogos e as fontes trazem 29
- tabela publicada x jogos — Fase final / -: Inter de Santa Maria tabela [13, 6, 4, 3, 0, 19] jogos [27, 6, 8, 13, 22, 33] — a tabela conta 13 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Esportivo-RS tabela [20, 13, 4, 3, 2, 4] jogos [27, 10, 10, 7, 26, 17] — a tabela conta 20 jogos e as fontes trazem 27
- tabela publicada x jogos — Torneio de rebaixamento / -: Novo Hamburgo tabela [22, 14, 4, 4, 4, 1] jogos [27, 7, 10, 10, 26, 26] — a tabela conta 22 jogos e as fontes trazem 27
- tabela publicada x jogos — Torneio de rebaixamento / -: Santa Cruz-RS tabela [21, 14, 4, 3, 4, 2] jogos [27, 8, 11, 8, 23, 33] — a tabela conta 21 jogos e as fontes trazem 27
- tabela publicada x jogos — Torneio de rebaixamento / -: Aimoré tabela [20, 14, 3, 3, 5, 3] jogos [30, 7, 14, 9, 15, 23] — a tabela conta 20 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Passo Fundo tabela [10, 5, 2, 3, 7, 17] jogos [26, 7, 10, 9, 29, 33] — a tabela conta 10 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Santa Cruz-RS tabela [42, 27, 8, 7, 7, 4] jogos [27, 8, 11, 8, 23, 33] — a tabela conta 42 jogos e as fontes trazem 27
- placar diferente no ogol — Novo Hamburgo x Lajeadense (1989-03-01): RSSSF 4-0, ogol 4-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 4 jogos, com o Futebol Nacional dando a do ogol (ex.: São Paulo-RS x Aimoré, ogol 1989-04-27); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Internacional 3-0 São Paulo-RS: RSSSF 1989-04-13, ogol 1989-04-06; fica a da RSSSF
- jogo só no ogol, incluído em FIRST STAGE: Passo Fundo 1-1 Aimoré (1989-03-01)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-2 Juventude (1989-05-17)
- só na RSSSF (não achado no ogol): Juventude 2-0 Aimoré (1989-05-21)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-0 Novo Hamburgo (1989-05-14)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-1 Santa Cruz-RS (1989-05-21)
- só na RSSSF (não achado no ogol): Aimoré 1-0 Esportivo-RS (1989-05-14)
- só na RSSSF (não achado no ogol): Novo Hamburgo 4-1 Inter de Santa Maria (1989-05-21)
- só na RSSSF (não achado no ogol): Lajeadense 0-0 São Paulo-RS (1989-05-14)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-0 Lajeadense (1989-05-21)
- só na RSSSF (não achado no ogol): Juventude 2-0 Novo Hamburgo (1989-05-28)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-4 Juventude (1989-06-04)
- só na RSSSF (não achado no ogol): Aimoré 1-0 São Paulo-RS (1989-05-27)
- só na RSSSF (não achado no ogol): Novo Hamburgo 1-0 Esportivo-RS (1989-06-03)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-2 Lajeadense (1989-05-28)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 3-1 Aimoré (1989-06-04)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-3 Esportivo-RS (1989-05-28)
- só na RSSSF (não achado no ogol): Lajeadense 3-0 Santa Cruz-RS (1989-06-04)
- só na RSSSF (não achado no ogol): Lajeadense 2-3 Juventude (1989-06-11)
- só na RSSSF (não achado no ogol): Juventude 2-1 Santa Cruz-RS (1989-06-17)
- só na RSSSF (não achado no ogol): Aimoré 0-0 Novo Hamburgo (1989-06-10)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-1 Esportivo-RS (1989-06-17)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 2-0 Inter de Santa Maria (1989-06-11)
- só na RSSSF (não achado no ogol): Novo Hamburgo 3-0 São Paulo-RS (1989-06-18)
- só na RSSSF (não achado no ogol): Esportivo-RS 2-0 São Paulo-RS (1989-06-11)
- só na RSSSF (não achado no ogol): Aimoré 1-1 Lajeadense (1989-06-17)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-1 Juventude (1989-06-25)
- só na RSSSF (não achado no ogol): Juventude 5-0 Inter de Santa Maria (1989-07-02)
- só na RSSSF (não achado no ogol): São Paulo-RS 0-0 Inter de Santa Maria (1989-06-25)
- só na RSSSF (não achado no ogol): Novo Hamburgo 1-1 Santa Cruz-RS (1989-07-02)
- só na RSSSF (não achado no ogol): Lajeadense 0-0 Novo Hamburgo (1989-06-25)
- só na RSSSF (não achado no ogol): Esportivo-RS 0-0 Aimoré (1989-07-02)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-0 Aimoré (1989-06-25)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-0 Lajeadense (1989-07-02)
- só na RSSSF (não achado no ogol): Aimoré 1-0 Juventude (1989-07-09)
- só na RSSSF (não achado no ogol): Novo Hamburgo 0-2 Juventude (1989-07-16)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-0 São Paulo-RS (1989-07-09)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-1 Santa Cruz-RS (1989-07-15)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-1 Novo Hamburgo (1989-07-09)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-0 Aimoré (1989-07-16)
- só na RSSSF (não achado no ogol): Lajeadense 0-0 Esportivo-RS (1989-07-09)
- só na RSSSF (não achado no ogol): Lajeadense 1-0 Inter de Santa Maria (1989-07-16)
- só na RSSSF (não achado no ogol): Juventude 0-0 São Paulo-RS (1989-07-22)
- só na RSSSF (não achado no ogol): Juventude 0-0 Lajeadense (1989-07-30)
- só na RSSSF (não achado no ogol): Aimoré 0-0 Inter de Santa Maria (1989-07-22)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-0 Esportivo-RS (1989-07-29)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 4-2 Lajeadense (1989-07-23)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 3-0 Santa Cruz-RS (1989-07-29)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-0 Novo Hamburgo (1989-07-23)
- só na RSSSF (não achado no ogol): Novo Hamburgo 0-0 Aimoré (1989-07-30)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-0 Juventude (1989-08-06)
- só na RSSSF (não achado no ogol): Juventude 1-0 Esportivo-RS (1989-08-12)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-0 Inter de Santa Maria (1989-08-05)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-1 São Paulo-RS (1989-08-13)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-2 Novo Hamburgo (1989-08-06)
- só na RSSSF (não achado no ogol): Novo Hamburgo 0-0 Lajeadense (1989-08-13)
- só na RSSSF (não achado no ogol): Lajeadense 3-0 Aimoré (1989-08-06)
- só na RSSSF (não achado no ogol): Aimoré 1-1 Santa Cruz-RS (1989-08-13)
- vencedor da final pelos jogos (Juventude) diferente do campeão oficial (Grêmio); fica o oficial
- Quadrangular First Stage Standings: Passo Fundo com 3 pontos na classificação geral (-1), mas a linha não fecha com os jogos lidos: sem ajuste
- Segunda fase: Inter de Santa Maria -5 ponto(s) (AJUSTE_MANUAL)
- Segunda fase: Aimoré +2 ponto(s) (AJUSTE_MANUAL)
- Segunda fase: Esportivo-RS +1 ponto(s) (AJUSTE_MANUAL)
- vice pela Wikipédia: Internacional (Futebol Nacional (Internacional) e Wikipédia (Internacional-RS); o 2º da tabela é o Juventude)
- "The Last two are relegated" na página, mas Passo Fundo joga a edição seguinte: não marcado
- rebaixados pela regra escrita na página (os últimos da classificação final): Inter de Santa Maria

### 1990

- tabela publicada x jogos — Fase final / -: Grêmio tabela [13, 9, 3, 1, 28, 6] jogos [32, 18, 9, 5, 62, 23] — a tabela conta 13 jogos e as fontes trazem 32
- tabela publicada x jogos — Fase classificatória / -: Santa Cruz-RS tabela [13, 2, 7, 4, 12, 15] jogos [13, 3, 6, 4, 12, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Caxias tabela [13, 7, 4, 2, 22, 13] jogos [33, 15, 14, 4, 43, 29] — a tabela conta 13 jogos e as fontes trazem 33
- tabela publicada x jogos — Fase classificatória / -: Grêmio tabela [13, 6, 4, 3, 22, 10] jogos [32, 18, 9, 5, 62, 23] — a tabela conta 13 jogos e as fontes trazem 32
- tabela publicada x jogos — Fase classificatória / -: Pelotas tabela [13, 5, 5, 3, 16, 11] jogos [27, 9, 11, 7, 29, 23] — a tabela conta 13 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase classificatória / -: Guarany-RS tabela [13, 5, 5, 3, 13, 10] jogos [27, 9, 10, 8, 23, 24] — a tabela conta 13 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase classificatória / -: Ypiranga-RS tabela [13, 4, 7, 2, 15, 11] jogos [27, 9, 10, 8, 34, 29] — a tabela conta 13 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase classificatória / -: Santa Cruz-RS tabela [13, 4, 7, 2, 10, 10] jogos [26, 7, 13, 6, 22, 24] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase classificatória / -: Glória tabela [13, 4, 6, 3, 10, 13] jogos [26, 7, 10, 9, 22, 30] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase classificatória / -: Juventude tabela [13, 5, 3, 5, 10, 11] jogos [34, 11, 12, 11, 33, 34] — a tabela conta 13 jogos e as fontes trazem 34
- tabela publicada x jogos — Fase classificatória / -: Internacional tabela [13, 4, 5, 4, 12, 8] jogos [32, 12, 12, 8, 32, 20] — a tabela conta 13 jogos e as fontes trazem 32
- tabela publicada x jogos — Fase classificatória / -: Esportivo-RS tabela [13, 4, 3, 6, 12, 14] jogos [26, 8, 7, 11, 28, 30] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase classificatória / -: Lajeadense tabela [13, 3, 5, 5, 6, 13] jogos [26, 6, 10, 10, 16, 30] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase classificatória / -: Passo Fundo tabela [13, 2, 7, 4, 9, 14] jogos [26, 6, 9, 11, 22, 34] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase classificatória / -: Novo Hamburgo tabela [13, 3, 2, 8, 14, 19] jogos [26, 6, 6, 14, 22, 38] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase classificatória / -: Aimoré tabela [13, 1, 5, 7, 9, 23] jogos [26, 1, 13, 12, 16, 36] — a tabela conta 13 jogos e as fontes trazem 26
- tabela publicada x jogos — Desempate da vaga / -: Santa Cruz-RS tabela [26, 6, 14, 6, 22, 27] jogos [26, 7, 13, 6, 22, 24] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Melhor do interior nessa fase sera o Campeao do Interior / -: Juventude tabela [6, 0, 4, 2, 6, 10] jogos [7, 1, 4, 2, 7, 10] — a tabela conta 6 jogos e as fontes trazem 7
- placar diferente no ogol — Caxias x Aimoré (1990-05-09): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Pelotas x Guarany-RS (1990-06-22): RSSSF 0-0, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Aimoré x Caxias (1990-02-19): RSSSF 0-1, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — Caxias x Juventude (1990-07-29): RSSSF 1-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Internacional x Grêmio (1990-07-15): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar corrigido pelo ogol — Caxias x Novo Hamburgo (1990-06-18): RSSSF 0-1, ogol 2-1; fica o do ogol, que fecha com a tabela publicada
- placar diferente no ogol — Grêmio x Internacional (1990-03-22): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- mando invertido no ogol — RSSSF Caxias 3-0 Lajeadense, ogol Lajeadense 0-3 Caxias (1990-05-06); fica a RSSSF
- mando invertido no ogol — RSSSF Pelotas 5-1 Lajeadense, ogol Lajeadense 1-5 Pelotas (1990-05-09); fica a RSSSF
- jogo só no ogol, incluído em Top 2 qualified to finals: Guarany-RS 0-0 Pelotas (1990-04-14)
- jogo só no ogol, incluído em Top 2 qualified to finals: Juventude 0-1 Caxias (1990-05-20)
- só na RSSSF (não achado no ogol): Aimoré 1-1 Ypiranga-RS (None)
- só na RSSSF (não achado no ogol): Pelotas 2-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Caxias 1-1 Juventude (None)
- 12 datas corrigidas (datas_corrigidas.csv; ex.: Aimoré x Ypiranga-RS  -> 1990-04-15, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Caxias 1-1 Juventude
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- classificação geral da página: Grêmio +1 ponto(s) no total (10 pontos com 3 V e 3 E)

### 1991

- placar diferente no ogol — Novo Hamburgo x Santa Cruz-RS (1991-08-28): RSSSF 0-0, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Grêmio x Lajeadense (1991-11-13): RSSSF 3-1, ogol 4-2; fica o da RSSSF
- placar diferente no ogol — Internacional x Grêmio (1991-12-08): RSSSF 1-0, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Grêmio x Internacional (1991-12-01): RSSSF 2-0, ogol 0-1; fica o da RSSSF
- jogo só no ogol, incluído em First Phase: Lajeadense 1-3 Grêmio (1991-09-05)
- só na RSSSF (não achado no ogol): Grêmio 4-2 Lajeadense (None)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Lajeadense  -> 1991-11-13, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- vencedor da final pelos jogos (Grêmio) diferente do campeão oficial (Internacional); fica o oficial

### 1992

- tabela publicada x jogos — Primeira fase / GRUPO 1: Grêmio tabela [21, 10, 9, 2, 33, 13] jogos [22, 11, 9, 2, 34, 13] — a tabela conta 21 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / GRUPO 1: Inter de Santa Maria tabela [21, 9, 7, 5, 27, 20] jogos [22, 9, 7, 6, 27, 21] — a tabela conta 21 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / GRUPO 1: Aimoré tabela [21, 5, 6, 10, 21, 27] jogos [21, 4, 7, 10, 19, 27] — placar diverge entre RSSSF e ogol em Lajeadense x Aimoré (0-0 x 0-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / GRUPO 1: Lajeadense tabela [21, 3, 8, 10, 12, 26] jogos [21, 3, 9, 9, 12, 24] — placar diverge entre RSSSF e ogol em Lajeadense x Aimoré (0-0 x 0-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Segunda fase / GRUPO 1: Grêmio tabela [6, 3, 2, 1, 7, 3] jogos [5, 2, 2, 1, 6, 3] — a tabela conta 6 jogos e as fontes trazem 5
- placar diferente no ogol — São Luiz x Pelotas (1992-07-29): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Passo Fundo x Pelotas (1992-08-02): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lajeadense x Aimoré (1992-11-05): RSSSF 0-0, ogol 0-2; fica o da RSSSF
- mando invertido no ogol — RSSSF Grêmio 1-0 Guarany-RS, ogol Guarany-RS 0-1 Grêmio (1992-09-04); fica a RSSSF
- jogo só no ogol, incluído em PRIMEIRA FASE: Guarani V. Aires 4-1 Ypiranga-RS (1992-08-09)
- jogo só no ogol, incluído em PRIMEIRA FASE: Internacional 1-1 Grêmio (1992-09-13)
- jogo só no ogol, incluído em FINAL: Grêmio 1-3 Internacional (1992-12-20)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Guarany-RS  -> 1992-09-02, Futebol Nacional (jogo sem data na página; BRARS1-005))

### 1993

- tabela publicada x jogos — CLASSIFICAÇÂO PRIMEIRA FASE / -: Lajeadense tabela [21, 10, 6, 5, 30, 23] jogos [41, 16, 12, 13, 47, 39] — a tabela conta 21 jogos e as fontes trazem 41
- tabela publicada x jogos — CLASSIFICAÇÂO PRIMEIRA FASE / -: GA Guarany tabela [21, 10, 4, 7, 26, 23] jogos [26, 10, 7, 9, 30, 29] — a tabela conta 21 jogos e as fontes trazem 26
- tabela publicada x jogos — CLASSIFICAÇÂO PRIMEIRA FASE / -: Santa Cruz-RS tabela [21, 9, 5, 7, 24, 20] jogos [28, 9, 7, 12, 27, 31] — a tabela conta 21 jogos e as fontes trazem 28
- tabela publicada x jogos — CLASSIFICAÇÂO PRIMEIRA FASE / -: Guarany-RS tabela [21, 8, 5, 8, 25, 26] jogos [22, 8, 6, 8, 26, 27] — a tabela conta 21 jogos e as fontes trazem 22
- tabela publicada x jogos — CLASSIFICAÇÂO PRIMEIRA FASE / -: Grêmio Santanense tabela [21, 8, 5, 8, 23, 22] jogos [21, 8, 5, 8, 23, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Ypiranga-RS tabela [6, 3, 1, 2, 6, 6] jogos [6, 3, 2, 1, 5, 4] — placar diverge entre RSSSF e ogol em Lajeadense x Ypiranga-RS (0-0 x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Segunda fase / -: Lajeadense tabela [6, 3, 1, 2, 5, 3] jogos [41, 16, 12, 13, 47, 39] — a tabela conta 6 jogos e as fontes trazem 41
- tabela publicada x jogos — Segunda fase / -: Passo Fundo tabela [6, 0, 3, 3, 5, 8] jogos [27, 7, 10, 10, 30, 37] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Inter de Santa Maria tabela [14, 1, 9, 4, 3, 8] jogos [14, 1, 8, 5, 3, 10] — placar diverge entre RSSSF e ogol em Inter de Santa Maria x Guarany-RS (0-2 x 0-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Guarany-RS tabela [14, 1, 7, 6, 6, 14] jogos [14, 2, 7, 5, 7, 12] — placar diverge entre RSSSF e ogol em Grêmio Santanense x Guarany-RS (0-0 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Grêmio Santanense tabela [14, 3, 2, 9, 13, 21] jogos [14, 2, 3, 9, 11, 20] — placar diverge entre RSSSF e ogol em Grêmio Santanense x Guarany-RS (0-0 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — Santa Cruz-RS x São Luiz (1993-03-24): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Glória x São Luiz (1993-04-07): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Juventude x Ypiranga-RS (1993-05-09): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lajeadense x Ypiranga-RS (1993-06-02): RSSSF 0-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Ypiranga-RS x Passo Fundo (1993-06-10): RSSSF 1-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Grêmio Santanense x Guarany-RS (1993-06-24): RSSSF 0-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Inter de Santa Maria x Guarany-RS (1993-07-11): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 3-1 Grêmio Santanense: RSSSF 1993-07-11, ogol 1993-06-11; fica a da RSSSF
- adversário diferente no ogol — RSSSF Guarany-RS 1-1 Lajeadense, ogol GA Guarany 1-1 Lajeadense (1993-03-03); fica a RSSSF
- adversário diferente no ogol — RSSSF Santa Cruz-RS 2-2 Brasil de Pelotas, ogol São Luiz 2-2 Brasil de Pelotas (1993-03-28); fica a RSSSF
- Fase final: Lajeadense -5 ponto(s) (tabela da página: 7 pontos com 4 V e 4 E; punição ou bônus)

### 1994

- tabela publicada x jogos — 2º Turno / -: Brasil de Farroupilha tabela [44, 15, 18, 11, 44, 35] jogos [44, 14, 19, 11, 43, 35] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Guarani V. Aires tabela [44, 12, 19, 13, 41, 41] jogos [44, 12, 20, 12, 41, 40] — placar diverge entre RSSSF e ogol em Santa Cruz-RS x Guarani V. Aires (1-1 x 0-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — Esportivo-RS x Guarany-RS (1994-03-27): RSSSF 3-0, ogol 3-2; fica o da RSSSF
- placar diferente no ogol — Santa Cruz-RS x Guarani V. Aires (1994-06-22): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Caxias x São Paulo-RS (1994-06-18): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Grêmio x Guarani V. Aires (1994-09-04): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Guarani V. Aires x Glória (1994-10-16): RSSSF 1-2, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Guarani V. Aires x Veranópolis (1994-11-20): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Pelotas x Grêmio (1994-12-13): RSSSF 0-1, ogol 1-1; fica o da RSSSF
- jogo só no ogol, incluído em PRIMEIRO TURNO: Brasil de Farroupilha 0-0 Internacional (1994-03-19)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Ypiranga-RS 4-1 Grêmio Santanense (1994-03-20)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Brasil de Pelotas 1-0 Lajeadense (1994-03-31)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Internacional 1-0 São Paulo-RS (1994-04-10)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Internacional 1-0 Guarany-RS (1994-04-13)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Santa Cruz-RS 3-0 GA Guarany (1994-04-17)
- jogo só no ogol, incluído em PRIMEIRO TURNO: GA Guarany 2-0 São Paulo-RS (1994-04-20)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Santa Cruz-RS 0-0 Internacional (1994-05-01)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Inter de Santa Maria 2-1 Brasil de Pelotas (1994-05-29)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Veranópolis 1-2 Internacional (1994-06-02)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Ypiranga-RS 0-0 Internacional (1994-06-15)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Internacional 0-0 Brasil de Pelotas (1994-06-29)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Caxias 1-0 Internacional (1994-07-12)
- jogo só no ogol, incluído em PRIMEIRO TURNO: Internacional 2-0 Lajeadense (1994-07-21)
- jogo só no ogol, incluído em SEGUNDO TURNO: Esportivo-RS 2-0 Aimoré (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Caxias 1-0 Pelotas (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Guarani V. Aires 0-0 São Luiz (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Lajeadense 0-0 Grêmio Santanense (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Ypiranga-RS 2-0 GA Guarany (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Brasil de Pelotas 0-0 Glória (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Passo Fundo 0-1 Internacional (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Brasil de Farroupilha 2-0 Veranópolis (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Santa Cruz-RS 1-6 Juventude (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: Bagé 1-1 Inter de Santa Maria (1994-07-24)
- jogo só no ogol, incluído em SEGUNDO TURNO: São Luiz 2-0 Aimoré (1994-07-27)
- jogo só no ogol, incluído em SEGUNDO TURNO: Glória 1-0 Esportivo-RS (1994-07-27)
- jogo só no ogol, incluído em SEGUNDO TURNO: São Luiz 1-0 Caxias (1994-07-30)
- jogo só no ogol, incluído em SEGUNDO TURNO: Grêmio Santanense 0-3 Guarani V. Aires (1994-07-31)
- jogo só no ogol, incluído em SEGUNDO TURNO: Glória 0-1 Ypiranga-RS (1994-07-31)
- jogo só no ogol, incluído em SEGUNDO TURNO: Veranópolis 1-0 Passo Fundo (1994-07-31)
- jogo só no ogol, incluído em SEGUNDO TURNO: Juventude 2-0 Brasil de Farroupilha (1994-07-31)
- jogo só no ogol, incluído em SEGUNDO TURNO: Inter de Santa Maria 1-0 Santa Cruz-RS (1994-07-31)
- jogo só no ogol, incluído em SEGUNDO TURNO: Guarany-RS 1-1 Bagé (1994-07-31)
- jogo só no ogol, incluído em SEGUNDO TURNO: Pelotas 3-0 Esportivo-RS (1994-08-03)
- jogo só no ogol, incluído em SEGUNDO TURNO: Brasil de Farroupilha 0-0 Guarani V. Aires (1994-08-28)
- jogo só no ogol, incluído em SEGUNDO TURNO: Brasil de Farroupilha 0-1 São Luiz (1994-09-04)
- jogo só no ogol, incluído em SEGUNDO TURNO: Caxias 1-0 Lajeadense (1994-09-04)
- jogo só no ogol, incluído em SEGUNDO TURNO: GA Guarany 1-1 Inter de Santa Maria (1994-09-07)
- jogo só no ogol, incluído em SEGUNDO TURNO: Glória 1-1 Brasil de Farroupilha (1994-09-07)
- jogo só no ogol, incluído em SEGUNDO TURNO: Internacional 2-0 Pelotas (1994-09-14)
- jogo só no ogol, incluído em SEGUNDO TURNO: São Paulo-RS 0-2 Guarani V. Aires (1994-09-18)
- jogo só no ogol, incluído em SEGUNDO TURNO: Internacional 1-0 Esportivo-RS (1994-10-19)
- jogo só no ogol, incluído em SEGUNDO TURNO: GA Guarany 4-0 Lajeadense (1994-10-27)
- jogo só no ogol, incluído em SEGUNDO TURNO: Internacional 1-0 Aimoré (1994-11-14)
- jogo só no ogol, incluído em SEGUNDO TURNO: Brasil de Pelotas 1-0 Guarany-RS (1994-11-19)
- jogo só no ogol, incluído em SEGUNDO TURNO: Brasil de Pelotas 0-0 Internacional (1994-12-01)
- jogo só no ogol, incluído em SEGUNDO TURNO: Guarany-RS 1-1 Grêmio (1994-12-04)
- jogo só no ogol, incluído em SEGUNDO TURNO: Guarani V. Aires 1-1 Internacional (1994-12-05)
- jogo só no ogol, incluído em SEGUNDO TURNO: São Luiz 0-2 Internacional (1994-12-07)
- jogo só no ogol, incluído em SEGUNDO TURNO: Internacional 0-1 Juventude (1994-12-16)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio Santanense x Internacional 1994-09-11 -> 1994-12-11, Futebol Nacional (clube com 2 jogos no mesmo dia; RC5-100))
- campeão pela lista oficial, Internacional; o 1º pela soma dos jogos da última fase é Juventude (desempate, jogo extra ou pontos tirados fora de campo)

### 1995

- tabela publicada x jogos — Primeira fase / -: Juventude tabela [26, 10, 15, 1, 46, 24] jogos [26, 10, 14, 2, 44, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Grêmio tabela [26, 11, 9, 6, 52, 27] jogos [26, 13, 8, 5, 59, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Internacional tabela [26, 12, 6, 8, 36, 28] jogos [26, 12, 6, 8, 35, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Ypiranga-RS tabela [26, 10, 10, 6, 43, 30] jogos [25, 10, 9, 6, 42, 29] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Brasil de Farroupilha tabela [26, 9, 10, 7, 38, 39] jogos [27, 9, 11, 7, 38, 39] — a tabela conta 26 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Glória tabela [26, 8, 10, 8, 33, 30] jogos [25, 8, 10, 7, 34, 30] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [26, 8, 9, 9, 35, 27] jogos [25, 8, 8, 9, 34, 26] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Guarany-RS tabela [26, 8, 8, 10, 35, 37] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / -: Veranópolis tabela [26, 6, 12, 8, 25, 27] jogos [25, 4, 14, 7, 20, 25] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Grêmio Santanense tabela [26, 6, 12, 8, 23, 38] jogos [25, 6, 11, 8, 20, 41] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Pelotas tabela [26, 5, 12, 9, 28, 43] jogos [25, 4, 13, 8, 28, 42] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Brasil de Pelotas tabela [26, 4, 12, 10, 27, 38] jogos [22, 4, 8, 10, 22, 33] — a tabela conta 26 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [26, 5, 6, 15, 26, 58] jogos [27, 5, 7, 15, 26, 58] — a tabela conta 26 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: GA Guarany tabela [18, 8, 5, 5, 23, 13] jogos [18, 7, 6, 5, 22, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Passo Fundo tabela [18, 8, 5, 5, 31, 23] jogos [17, 8, 4, 5, 30, 22] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Aimoré tabela [18, 5, 8, 5, 23, 26] jogos [17, 5, 7, 5, 22, 25] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Guarany-RS tabela [18, 4, 5, 9, 14, 19] jogos [17, 4, 4, 9, 13, 18] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / Grupo A: Esportivo-RS tabela [4, 3, 0, 1, 9, 3] jogos [8, 6, 0, 2, 16, 6] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: 15 de Novembro tabela [4, 1, 2, 1, 2, 5] jogos [8, 2, 2, 4, 5, 11] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Inter de Santa Maria tabela [4, 0, 2, 2, 1, 4] jogos [8, 2, 2, 4, 3, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / GRUPO B: Atlético-RS tabela [4, 2, 1, 1, 9, 4] jogos [8, 4, 2, 2, 15, 8] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / GRUPO B: GA Guarany tabela [4, 1, 2, 1, 5, 6] jogos [8, 3, 2, 3, 11, 11] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / GRUPO B: Passo Fundo tabela [4, 0, 3, 1, 3, 7] jogos [8, 1, 4, 3, 8, 15] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Grêmio tabela [36, 17, 12, 7, 73, 36] jogos [36, 19, 11, 6, 78, 36] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Internacional tabela [36, 17, 8, 11, 56, 36] jogos [36, 17, 8, 11, 55, 35] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Juventude tabela [34, 14, 16, 4, 57, 34] jogos [34, 14, 15, 5, 55, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Ypiranga-RS tabela [32, 13, 11, 8, 50, 37] jogos [31, 13, 10, 8, 49, 36] — a tabela conta 32 jogos e as fontes trazem 31
- tabela publicada x jogos — Fase final / -: Glória tabela [26, 8, 10, 8, 33, 30] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Caxias tabela [26, 8, 9, 9, 35, 27] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Guarani V. Aires tabela [26, 8, 8, 10, 35, 37] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Veranópolis tabela [26, 6, 12, 8, 25, 27] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Grêmio Santanense tabela [26, 6, 12, 8, 23, 38] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Pelotas tabela [26, 5, 12, 9, 28, 43] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Brasil de Pelotas tabela [26, 4, 12, 10, 27, 38] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Santa Cruz-RS tabela [26, 5, 6, 15, 26, 58] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aimoré
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): BAGÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caxias
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Glória
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): LAJEADENSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Lajeadense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PASSO FUNDO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pelotas
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- Aimoré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- BAGÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Bagé)
- Caxias — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caxias)
- Glória — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Glória)
- LAJEADENSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Lajeadense)
- Lajeadense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Lajeadense)
- PASSO FUNDO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passo Fundo)
- Pelotas — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pelotas)
- só na RSSSF (não achado no ogol): Grêmio 5-2 Brasil de Farroupilha (1995-02-17)
- só na RSSSF (não achado no ogol): Internacional 2-2 Caxias (1995-02-20)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-2 Internacional (1995-02-12)
- só na RSSSF (não achado no ogol): Juventude 0-3 Grêmio (1995-04-30)
- só na RSSSF (não achado no ogol): Glória 1-1 Pelotas (1995-04-12)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-0 Glória (1995-02-19)
- só na RSSSF (não achado no ogol): Veranópolis 1-0 São Luiz (1995-04-12)
- só na RSSSF (não achado no ogol): São Luiz 1-0 Brasil de Pelotas (1995-02-19)
- só na RSSSF (não achado no ogol): Guarani V. Aires 1-1 Juventude (1995-02-11)
- só na RSSSF (não achado no ogol): Ypiranga-RS 2-0 Veranópolis (1995-02-19)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-1 Ypiranga-RS (1995-02-11)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 2-1 Guarani V. Aires (1995-02-19)
- só na RSSSF (não achado no ogol): Caxias 4-1 Santa Cruz-RS (1995-02-23)
- só na RSSSF (não achado no ogol): Pelotas 0-0 Grêmio Santanense (1995-02-18)
- só na RSSSF (não achado no ogol): Grêmio 3-1 Brasil de Pelotas (1995-03-04)
- só na RSSSF (não achado no ogol): Internacional 1-0 Veranópolis (1995-03-12)
- só na RSSSF (não achado no ogol): Guarani V. Aires 2-1 Internacional (1995-05-17)
- só na RSSSF (não achado no ogol): São Luiz 2-1 Grêmio (1995-05-17)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-1 Ypiranga-RS (1995-03-05)
- só na RSSSF (não achado no ogol): Glória 2-2 Guarani V. Aires (1995-03-12)
- só na RSSSF (não achado no ogol): Caxias 3-1 Pelotas (1995-03-05)
- só na RSSSF (não achado no ogol): Juventude 4-4 Brasil de Farroupilha (1995-03-12)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 2-1 São Luiz (1995-03-05)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 2-0 Santa Cruz-RS (1995-03-12)
- só na RSSSF (não achado no ogol): Grêmio Santanense 0-0 Juventude (1995-03-05)
- só na RSSSF (não achado no ogol): Ypiranga-RS 4-1 Pelotas (1995-03-12)
- só na RSSSF (não achado no ogol): Veranópolis 0-1 Glória (1995-03-05)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-0 Caxias (1995-03-12)
- só na RSSSF (não achado no ogol): Grêmio 4-3 Ypiranga-RS (None)
- só na RSSSF (não achado no ogol): Internacional 1-0 Santa Cruz-RS (1995-03-19)
- só na RSSSF (não achado no ogol): Pelotas 0-2 Internacional (1995-03-15)
- só na RSSSF (não achado no ogol): Veranópolis 1-1 Grêmio (1995-04-21)
- só na RSSSF (não achado no ogol): Guarani V. Aires 1-0 Veranópolis (1995-03-15)
- só na RSSSF (não achado no ogol): Ypiranga-RS 2-2 Glória (1995-03-15)
- só na RSSSF (não achado no ogol): Caxias 4-1 Brasil de Pelotas (1995-03-15)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-1 Guarani V. Aires (1995-03-15)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-1 Juventude (1995-03-07)
- só na RSSSF (não achado no ogol): Juventude 3-2 Brasil de Pelotas (1995-03-15)
- só na RSSSF (não achado no ogol): São Luiz 2-0 Grêmio Santanense (1995-03-15)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 3-1 Caxias (1995-03-15)
- só na RSSSF (não achado no ogol): Glória 0-1 Brasil de Farroupilha (1995-03-15)
- só na RSSSF (não achado no ogol): Pelotas 2-2 São Luiz (1995-03-15)
- só na RSSSF (não achado no ogol): Internacional 0-0 Grêmio Santanense (1995-03-26)
- só na RSSSF (não achado no ogol): Grêmio 4-3 Santa Cruz-RS (1995-04-29)
- só na RSSSF (não achado no ogol): Glória 2-2 Grêmio (1995-03-25)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 3-1 Internacional (1995-03-29)
- só na RSSSF (não achado no ogol): Ypiranga-RS 3-1 Guarani V. Aires (1995-03-26)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-0 Glória (1995-03-29)
- só na RSSSF (não achado no ogol): Caxias 0-1 Juventude (1995-03-26)
- só na RSSSF (não achado no ogol): São Luiz 0-0 Caxias (1995-03-29)
- só na RSSSF (não achado no ogol): Veranópolis 2-2 Brasil de Farroupilha (1995-03-26)
- só na RSSSF (não achado no ogol): Juventude 2-2 Ypiranga-RS (1995-03-29)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 2-2 Pelotas (1995-03-26)
- só na RSSSF (não achado no ogol): Guarani V. Aires 4-2 Pelotas (1995-03-29)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-1 São Luiz (1995-03-26)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-1 Veranópolis (1995-03-29)
- só na RSSSF (não achado no ogol): Internacional 2-1 Grêmio (1995-04-02)
- só na RSSSF (não achado no ogol): Internacional 2-0 Glória (1995-04-05)
- só na RSSSF (não achado no ogol): São Luiz 1-0 Guarani V. Aires (1995-04-02)
- só na RSSSF (não achado no ogol): Grêmio 7-0 Grêmio Santanense (1995-04-05)
- só na RSSSF (não achado no ogol): Caxias 2-0 Ypiranga-RS (1995-04-02)
- só na RSSSF (não achado no ogol): Ypiranga-RS 3-0 São Luiz (1995-04-05)
- só na RSSSF (não achado no ogol): Veranópolis 1-1 Juventude (1995-04-02)
- só na RSSSF (não achado no ogol): Pelotas 0-0 Juventude (1995-04-05)
- só na RSSSF (não achado no ogol): Pelotas 4-3 Brasil de Farroupilha (1995-04-02)
- só na RSSSF (não achado no ogol): Guarani V. Aires 1-1 Brasil de Pelotas (1995-04-05)
- só na RSSSF (não achado no ogol): Glória 3-0 Brasil de Pelotas (1995-04-02)
- só na RSSSF (não achado no ogol): Caxias 2-0 Veranópolis (1995-04-05)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 3-2 Grêmio Santanense (1995-04-02)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 2-1 Brasil de Farroupilha (1995-04-05)
- só na RSSSF (não achado no ogol): Grêmio 0-0 Pelotas (1995-06-05)
- só na RSSSF (não achado no ogol): São Luiz 0-2 Internacional (1995-04-08)
- só na RSSSF (não achado no ogol): Grêmio 3-0 Guarani V. Aires (1995-04-12)
- só na RSSSF (não achado no ogol): Juventude 4-0 Glória (1995-05-09)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 2-2 Pelotas (1995-04-12)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-0 Brasil de Farroupilha (1995-04-12)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 2-2 Grêmio Santanense (1995-05-09)
- só na RSSSF (não achado no ogol): Ypiranga-RS 1-0 Internacional (1995-04-12)
- só na RSSSF (não achado no ogol): Veranópolis 2-2 Santa Cruz-RS (1995-05-09)
- só na RSSSF (não achado no ogol): Glória 2-1 Caxias (1995-04-16)
- só na RSSSF (não achado no ogol): Guarani V. Aires 0-0 Caxias (1995-05-09)
- só na RSSSF (não achado no ogol): Juventude 1-1 São Luiz (1995-04-16)
- só na RSSSF (não achado no ogol): Internacional 1-1 Juventude (1995-04-19)
- só na RSSSF (não achado no ogol): Caxias 2-0 Grêmio (1995-05-14)
- só na RSSSF (não achado no ogol): São Luiz 2-1 Glória (1995-04-19)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 1-0 Ypiranga-RS (1995-04-19)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-0 Brasil de Pelotas (1995-04-19)
- só na RSSSF (não achado no ogol): Pelotas 0-1 Veranópolis (1995-04-19)
- só na RSSSF (não achado no ogol): Guarani V. Aires 3-0 Santa Cruz-RS (1995-04-19)
- só na RSSSF (não achado no ogol): Internacional 0-0 Brasil de Pelotas (1995-04-23)
- só na RSSSF (não achado no ogol): Caxias 0-1 Internacional (1995-04-27)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-0 Caxias (1995-04-23)
- só na RSSSF (não achado no ogol): Juventude 0-3 Grêmio (1995-04-27)
- só na RSSSF (não achado no ogol): Juventude 2-0 Guarani V. Aires (1995-04-23)
- só na RSSSF (não achado no ogol): Glória 4-0 Santa Cruz-RS (1995-04-30)
- só na RSSSF (não achado no ogol): Glória 1-1 Pelotas (1995-04-23)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 2-1 São Luiz (1995-04-30)
- só na RSSSF (não achado no ogol): São Luiz 0-0 Veranópolis (1995-04-23)
- só na RSSSF (não achado no ogol): Veranópolis 3-0 Ypiranga-RS (1995-04-30)
- só na RSSSF (não achado no ogol): Ypiranga-RS 3-0 Grêmio Santanense (1995-04-23)
- só na RSSSF (não achado no ogol): Guarani V. Aires 5-1 Brasil de Farroupilha (1995-04-30)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 2-2 Grêmio (1995-06-29)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-1 Pelotas (1995-04-30)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-1 Grêmio (1995-05-27)
- só na RSSSF (não achado no ogol): Veranópolis 2-1 Internacional (1995-06-15)
- só na RSSSF (não achado no ogol): Internacional 5-0 Guarani V. Aires (1995-05-03)
- só na RSSSF (não achado no ogol): Grêmio 0-0 São Luiz (1995-06-16)
- só na RSSSF (não achado no ogol): Ypiranga-RS 5-1 Santa Cruz-RS (1995-05-03)
- só na RSSSF (não achado no ogol): Guarani V. Aires 2-2 Glória (1995-06-15)
- só na RSSSF (não achado no ogol): Pelotas 1-4 Caxias (1995-05-03)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 1-1 Juventude (1995-06-24)
- só na RSSSF (não achado no ogol): São Luiz 1-1 Brasil de Farroupilha (1995-05-03)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 3-1 Brasil de Pelotas (1995-05-17)
- só na RSSSF (não achado no ogol): Juventude 5-0 Grêmio Santanense (1995-05-04)
- só na RSSSF (não achado no ogol): Pelotas 0-0 Ypiranga-RS (1995-05-17)
- só na RSSSF (não achado no ogol): Glória 3-0 Veranópolis (1995-05-03)
- só na RSSSF (não achado no ogol): Caxias 1-2 Grêmio Santanense (1995-05-17)
- só na RSSSF (não achado no ogol): Ypiranga-RS 0-0 Grêmio (1995-06-25)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-4 Internacional (1995-05-13)
- só na RSSSF (não achado no ogol): Internacional 1-1 Pelotas (1995-05-10)
- só na RSSSF (não achado no ogol): Grêmio 1-1 Veranópolis (1995-06-08)
- só na RSSSF (não achado no ogol): Veranópolis 0-0 Guarani V. Aires (1995-05-10)
- só na RSSSF (não achado no ogol): Glória 2-1 Ypiranga-RS (1995-05-14)
- só na RSSSF (não achado no ogol): Juventude 2-0 Santa Cruz-RS (1995-05-10)
- só na RSSSF (não achado no ogol): Guarani V. Aires 2-0 Grêmio Santanense (1995-05-14)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-1 Caxias (1995-05-10)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-2 Juventude (1995-05-14)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-1 São Luiz (1995-05-10)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 2-2 Veranópolis (1995-05-14)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 0-0 Glória (1995-05-10)
- só na RSSSF (não achado no ogol): São Luiz 2-2 Pelotas (1995-05-14)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-1 Internacional (1995-05-21)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-2 Grêmio (1995-06-23)
- só na RSSSF (não achado no ogol): Grêmio 3-0 Glória (1995-05-20)
- só na RSSSF (não achado no ogol): Internacional 0-1 Brasil de Farroupilha (1995-05-24)
- só na RSSSF (não achado no ogol): Guarani V. Aires 1-1 Ypiranga-RS (1995-05-21)
- só na RSSSF (não achado no ogol): Glória 4-1 Grêmio Santanense (1995-05-24)
- só na RSSSF (não achado no ogol): Juventude 1-1 Caxias (1995-05-21)
- só na RSSSF (não achado no ogol): Caxias 0-0 São Luiz (1995-05-25)
- só na RSSSF (não achado no ogol): Pelotas 1-1 Brasil de Pelotas (1995-05-21)
- só na RSSSF (não achado no ogol): Ypiranga-RS 1-1 Juventude (1995-05-24)
- só na RSSSF (não achado no ogol): São Luiz 4-1 Santa Cruz-RS (1995-05-21)
- só na RSSSF (não achado no ogol): Pelotas 2-0 Guarani V. Aires (1995-05-24)
- só na RSSSF (não achado no ogol): Veranópolis 1-1 Brasil de Farroupilha (1995-06-18)
- só na RSSSF (não achado no ogol): Grêmio 2-0 Internacional (1995-06-28)
- só na RSSSF (não achado no ogol): Glória 1-2 Internacional (1995-06-01)
- só na RSSSF (não achado no ogol): Guarani V. Aires 0-2 São Luiz (1995-05-29)
- só na RSSSF (não achado no ogol): Grêmio 7-0 Grêmio Santanense (1995-05-31)
- só na RSSSF (não achado no ogol): Ypiranga-RS 2-1 Caxias (1995-05-29)
- só na RSSSF (não achado no ogol): São Luiz 2-1 Ypiranga-RS (1995-05-31)
- só na RSSSF (não achado no ogol): Juventude 1-1 Veranópolis (1995-05-29)
- só na RSSSF (não achado no ogol): Juventude 4-0 Pelotas (1995-05-31)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 2-0 Pelotas (1995-05-29)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-0 Guarani V. Aires (1995-05-31)
- só na RSSSF (não achado no ogol): Veranópolis 1-1 Caxias (1995-05-31)
- só na RSSSF (não achado no ogol): Grêmio Santanense 4-0 Santa Cruz-RS (1995-05-29)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 0-1 Santa Cruz-RS (1995-06-01)
- só na RSSSF (não achado no ogol): Pelotas 2-1 Grêmio (1995-06-03)
- só na RSSSF (não achado no ogol): Guarani V. Aires 1-0 Grêmio (1995-06-10)
- só na RSSSF (não achado no ogol): Internacional 1-0 São Luiz (1995-06-04)
- só na RSSSF (não achado no ogol): Internacional 1-2 Ypiranga-RS (1995-06-11)
- só na RSSSF (não achado no ogol): Glória 1-1 Juventude (1995-06-04)
- só na RSSSF (não achado no ogol): São Luiz 0-0 Juventude (1995-06-11)
- só na RSSSF (não achado no ogol): Ypiranga-RS 2-2 Brasil de Pelotas (1995-06-04)
- só na RSSSF (não achado no ogol): Brasil de Farroupilha 1-0 Brasil de Pelotas (1995-06-11)
- só na RSSSF (não achado no ogol): Grêmio Santanense 0-0 Brasil de Farroupilha (1995-06-04)
- só na RSSSF (não achado no ogol): Grêmio Santanense 1-0 Veranópolis (1995-06-11)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-0 Veranópolis (1995-06-04)
- só na RSSSF (não achado no ogol): Pelotas 2-1 Santa Cruz-RS (1995-06-11)
- só na RSSSF (não achado no ogol): Caxias 3-1 Guarani V. Aires (1995-06-04)
- só na RSSSF (não achado no ogol): Caxias 0-0 Glória (1995-06-11)
- só na RSSSF (não achado no ogol): Juventude 5-1 Internacional (1995-06-17)
- só na RSSSF (não achado no ogol): Glória 2-1 São Luiz (1995-06-18)
- só na RSSSF (não achado no ogol): Grêmio 3-1 Caxias (1995-06-24)
- só na RSSSF (não achado no ogol): Ypiranga-RS 2-0 Brasil de Farroupilha (1995-06-18)
- só na RSSSF (não achado no ogol): Grêmio Santanense 0-0 Brasil de Farroupilha (1995-06-18)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-0 Veranópolis (1995-06-18)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-6 Guarani V. Aires (1995-06-25)
- só na RSSSF (não achado no ogol): Bagé 0-1 Lajeadense (None)
- só na RSSSF (não achado no ogol): Guarany-RS 2-2 Aimoré (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-0 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 0-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Lajeadense 2-1 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Aimoré 3-6 15 de Novembro (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 2-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Atlético-RS 3-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): GA Guarany 0-0 Bagé (None)
- só na RSSSF (não achado no ogol): Aimoré 0-1 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 3-0 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 1-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Guarany-RS 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): Bagé 0-1 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Lajeadense 0-0 15 de Novembro (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 3-0 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-0 Bagé (None)
- só na RSSSF (não achado no ogol): GA Guarany 1-2 Aimoré (None)
- só na RSSSF (não achado no ogol): Atlético-RS 0-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 3-1 15 de Novembro (None)
- só na RSSSF (não achado no ogol): GA Guarany 1-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Aimoré 1-1 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Bagé 2-2 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Guarany-RS 0-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-1 Aimoré (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 1-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-2 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Lajeadense 2-0 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Bagé 1-3 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 0-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 0-1 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Atlético-RS 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 1-1 Bagé (None)
- só na RSSSF (não achado no ogol): Aimoré 2-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): GA Guarany 1-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Atlético-RS 3-0 15 de Novembro (None)
- só na RSSSF (não achado no ogol): Guarany-RS 0-0 Bagé (None)
- só na RSSSF (não achado no ogol): Aimoré 2-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Lajeadense 0-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 2-0 Atlético-RS (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 1-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Bagé 2-2 Aimoré (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): Aimoré 2-1 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Atlético-RS 2-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): GA Guarany 4-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 4-2 15 de Novembro (None)
- só na RSSSF (não achado no ogol): Lajeadense 0-0 Bagé (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 1-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Guarany-RS 1-2 Lajeadense (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-0 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-1 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Bagé 0-4 GA Guarany (None)
- só na RSSSF (não achado no ogol): Lajeadense 2-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 1-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-0 15 de Novembro (None)
- só na RSSSF (não achado no ogol): GA Guarany 1-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Atlético-RS 1-0 Bagé (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 3-2 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 0-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Aimoré 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): Guarany-RS 0-0 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Bagé 1-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 1-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Lajeadense 1-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): Atlético-RS 0-2 Aimoré (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-0 Bagé (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 2-1 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Aimoré 1-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): GA Guarany 4-1 15 de Novembro (None)
- só na RSSSF (não achado no ogol): Guarany-RS 1-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Atlético-RS 1-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 6-1 Bagé (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 0-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 3-0 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Bagé 3-1 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 1-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Lajeadense 1-0 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): GA Guarany 2-1 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Bagé 1-2 15 de Novembro (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Atlético-RS 2-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Guarany-RS 1-2 15 de Novembro (None)
- só na RSSSF (não achado no ogol): Lajeadense 1-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): GA Guarany 0-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 2-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-0 15 de Novembro (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 2-1 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): Esportivo-RS 4-0 15 de Novembro (None)
- só na RSSSF (não achado no ogol): 15 de Novembro 0-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-2 Esportivo-RS (None)
- só na RSSSF (não achado no ogol): GA Guarany 0-0 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Passo Fundo 0-4 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Atlético-RS 2-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): GA Guarany 3-2 Atlético-RS (None)
- só na RSSSF (não achado no ogol): Atlético-RS 1-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-2 GA Guarany (None)
- só na RSSSF (não achado no ogol): Bagé 1-1 Lajeadense (None)
- só na RSSSF (não achado no ogol): Guarany-RS 0-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Lajeadense 2-2 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Aimoré 1-1 Bagé (None)
- só na RSSSF (não achado no ogol): Aimoré 1-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Bagé 0-0 Guarany-RS (None)
- só na RSSSF (não achado no ogol): Guarany-RS 2-1 Bagé (None)
- só na RSSSF (não achado no ogol): Lajeadense 0-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Guarany-RS 2-0 Lajeadense (None)
- só na RSSSF (não achado no ogol): Bagé 0-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Lajeadense 0-1 Bagé (None)
- só na RSSSF (não achado no ogol): Aimoré 0-0 Guarany-RS (None)
- datas_corrigidas.csv: São Luiz x Internacional achado pelo confronto e o placar (data no pacote 1995-04-08, na linha 1995-07-22) -> 1995-04-08
- datas_corrigidas.csv: Ypiranga-RS x Juventude achado pelo confronto e o placar (data no pacote 1995-05-24, na linha 1995-07-01) -> 1995-05-24
- datas_corrigidas.csv: Internacional x Ypiranga-RS achado pelo confronto e o placar (data no pacote 1995-06-11, na linha 1995-07-05) -> 1995-06-11
- datas_corrigidas.csv: Juventude x Internacional achado pelo confronto e o placar (data no pacote 1995-06-17, na linha 1995-07-12) -> 1995-06-17
- datas_corrigidas.csv: Grêmio x São Luiz achado pelo confronto e o placar (data no pacote 1995-06-16, na linha 1995-07-19) -> 1995-06-16
- datas_corrigidas.csv: Brasil de Farroupilha x Grêmio achado pelo confronto e o placar (data no pacote 1995-06-29, na linha 1995-07-08) -> 1995-06-30
- datas_corrigidas.csv: Grêmio x Ypiranga-RS achado pelo confronto e o placar (data no pacote nenhuma, na linha 1995-03-12) -> 1995-05-09
- 79 datas corrigidas (datas_corrigidas.csv; ex.: São Luiz x Internacional 1995-07-22 -> 1995-04-08, Futebol Nacional (dois jogos do confronto no mesmo dia; revisão de 03/12))
- 47 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- Primeira fase: Grêmio com 43 pontos na classificação geral (+1), mas a linha não fecha com os jogos lidos: sem ajuste
- Primeira fase: Veranópolis com 31 pontos na classificação geral (+1), mas a linha não fecha com os jogos lidos: sem ajuste
- Fase final: São Luiz com 42 pontos na tabela (-1), fora da ordem da tabela (erro da página?): sem ajuste
- Fase final: Grêmio com 64 pontos na classificação geral (+1), mas a linha não fecha com os jogos lidos: sem ajuste
- Fase final: Veranópolis com 31 pontos na classificação geral (+1), mas a linha não fecha com os jogos lidos: sem ajuste

### 1996

- tabela publicada x jogos — Segunda fase / Grupo 1: Internacional tabela [6, 1, 3, 2, 5, 6] jogos [12, 3, 5, 4, 16, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / Grupo 2: Grêmio tabela [6, 1, 3, 2, 5, 5] jogos [12, 4, 5, 3, 14, 9] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 1: Brasil de Pelotas tabela [12, 6, 4, 2, 18, 14] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 1: Santa Cruz-RS tabela [12, 5, 4, 3, 19, 13] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 1: Taquariense tabela [12, 4, 5, 3, 14, 12] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 1: Aimoré tabela [12, 4, 4, 4, 17, 15] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 1: 14 de Julho tabela [12, 5, 1, 6, 14, 19] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / -: São Paulo-RS tabela [12, 3, 3, 6, 11, 16] jogos [13, 4, 3, 6, 12, 15] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 3: Brasil de Pelotas tabela [6, 4, 1, 1, 8, 5] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 3: Aimoré tabela [6, 3, 0, 3, 6, 6] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 3: Inter de Santa Maria tabela [6, 2, 1, 3, 13, 10] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 3: Palmeirense tabela [6, 1, 2, 3, 5, 11] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 4: Santo Ângelo tabela [6, 4, 1, 1, 9, 6] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 4: Santa Cruz-RS tabela [6, 3, 0, 3, 10, 8] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 4: Passo Fundo tabela [6, 2, 2, 2, 6, 6] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Combined Table (First and Second Stages) / SÉRIE 4: Taquariense tabela [6, 1, 1, 4, 6, 11] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Torneio de rebaixamento / -: São Paulo-RS tabela [6, 4, 0, 2, 5, 5] jogos [13, 4, 3, 6, 12, 15] — a tabela conta 6 jogos e as fontes trazem 13
- tabela publicada x jogos — Torneio de rebaixamento / -: Pratense tabela [6, 3, 1, 2, 9, 7] jogos [15, 3, 4, 8, 11, 19] — a tabela conta 6 jogos e as fontes trazem 15
- tabela publicada x jogos — Torneio de rebaixamento / -: Rio Grande tabela [6, 0, 2, 4, 3, 9] jogos [14, 3, 1, 10, 12, 24] — a tabela conta 6 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / Grupo 1: Internacional tabela [6, 2, 2, 2, 11, 6] jogos [12, 3, 5, 4, 16, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / Grupo 2: Grêmio tabela [6, 3, 2, 1, 9, 4] jogos [12, 4, 5, 3, 14, 9] — a tabela conta 6 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AIMORÉ
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PALMEIRENSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): PASSO FUNDO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIO GRANDE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): TAQUARIENSE
- AIMORÉ — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Aimoré)
- PALMEIRENSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeirense)
- PASSO FUNDO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passo Fundo)
- RIO GRANDE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Grande)
- TAQUARIENSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Taquariense)
- só na RSSSF (não achado no ogol): Taquariense 1-1 Aimoré (None)
- só na RSSSF (não achado no ogol): 14 de Julho 1-2 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Aimoré 2-1 14 de Julho (None)
- só na RSSSF (não achado no ogol): 14 de Julho 2-1 Taquariense (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 2-2 Aimoré (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 3-3 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Taquariense 1-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Aimoré 0-0 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 1-0 14 de Julho (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 2-2 Taquariense (None)
- só na RSSSF (não achado no ogol): Aimoré 0-0 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): 14 de Julho 0-5 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-1 Taquariense (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 3-0 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): Taquariense 0-1 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 3-2 Aimoré (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 0-1 14 de Julho (None)
- só na RSSSF (não achado no ogol): 14 de Julho 2-1 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Taquariense 0-1 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 0-0 Taquariense (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 2-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Taquariense 2-1 14 de Julho (None)
- só na RSSSF (não achado no ogol): Aimoré 5-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 3-1 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 2-0 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): 14 de Julho 1-2 Aimoré (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 0-1 14 de Julho (None)
- só na RSSSF (não achado no ogol): Aimoré 1-3 Taquariense (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 1-2 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-0 Rio Grande (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): GA Guarany 1-0 Pratense (None)
- só na RSSSF (não achado no ogol): Rio Grande 0-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-2 Palmeirense (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-0 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Pratense 1-0 Rio Grande (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 2-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-0 Pratense (None)
- só na RSSSF (não achado no ogol): Rio Grande 1-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-1 Palmeirense (None)
- só na RSSSF (não achado no ogol): Pratense 1-3 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-0 Pratense (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 4-1 Rio Grande (None)
- só na RSSSF (não achado no ogol): Pratense 0-2 Passo Fundo (None)
- só na RSSSF (não achado no ogol): GA Guarany 2-0 Palmeirense (None)
- só na RSSSF (não achado no ogol): Rio Grande 0-2 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-1 Pratense (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 3-1 Rio Grande (None)
- só na RSSSF (não achado no ogol): GA Guarany 0-2 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Pratense 1-1 Palmeirense (None)
- só na RSSSF (não achado no ogol): GA Guarany 2-1 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Rio Grande 1-2 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 1-1 Pratense (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 3-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): Passo Fundo 0-0 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Pratense 1-1 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): GA Guarany 3-0 Rio Grande (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 1-0 Palmeirense (None)
- só na RSSSF (não achado no ogol): Rio Grande 2-0 Pratense (None)
- só na RSSSF (não achado no ogol): Passo Fundo 3-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Pratense 1-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-1 Rio Grande (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-0 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-0 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): GA Guarany 1-0 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Rio Grande 3-1 Palmeirense (None)
- só na RSSSF (não achado no ogol): Aimoré 3-2 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-2 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 5-0 Palmeirense (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 1-0 Aimoré (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 2-1 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Aimoré 1-0 Palmeirense (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 3-2 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Palmeirense 2-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Palmeirense 2-2 Inter de Santa Maria (None)
- só na RSSSF (não achado no ogol): Aimoré 0-1 Brasil de Pelotas (None)
- só na RSSSF (não achado no ogol): Inter de Santa Maria 0-1 Aimoré (None)
- só na RSSSF (não achado no ogol): Brasil de Pelotas 0-0 Palmeirense (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 2-1 Taquariense (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 2-0 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Taquariense 1-0 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 1-1 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Taquariense 1-1 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 3-2 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-0 Taquariense (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 1-0 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Santa Cruz-RS 4-2 Taquariense (None)
- só na RSSSF (não achado no ogol): Santo Ângelo 1-0 Passo Fundo (None)
- só na RSSSF (não achado no ogol): Taquariense 1-2 Santo Ângelo (None)
- só na RSSSF (não achado no ogol): Passo Fundo 2-1 Santa Cruz-RS (None)
- só na RSSSF (não achado no ogol): Pratense 1-0 São Paulo-RS (None)
- só na RSSSF (não achado no ogol): São Paulo-RS 2-1 Pratense (None)
- só na RSSSF (não achado no ogol): Pratense 2-0 Rio Grande (None)
- só na RSSSF (não achado no ogol): Rio Grande 2-1 São Paulo-RS (None)
- 82 datas corrigidas (datas_corrigidas.csv; ex.: Taquariense x Aimoré  -> 1996-02-04, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 18 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- Segunda fase / Grupo 2: Grêmio com 5 pontos na tabela (-1), mas a linha não fecha com os jogos lidos: sem ajuste
- Segunda fase / Grupo 2: Veranópolis -1 ponto(s) (tabela da página: 4 pontos com 1 V e 2 E; punição ou bônus)
- classificação geral da página: Brasil de Pelotas +1 ponto(s) no total (14 pontos com 4 V e 1 E)
- classificação geral da página: Passo Fundo +1 ponto(s) no total (9 pontos com 2 V e 2 E)
- Segunda fase: Veranópolis sem o ajuste de -1 (a classificação geral da página fecha sem ajuste e a página não o explica)

### 1997

- tabela publicada x jogos — Primeira fase / Grupo A: Grêmio tabela [13, 2, 4, 7, 8, 26] jogos [13, 9, 3, 1, 31, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo 1: Novo Hamburgo tabela [12, 2, 3, 7, 10, 18] jogos [12, 2, 3, 7, 10, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo 1: 14 de Julho tabela [12, 1, 3, 8, 8, 29] jogos [12, 1, 3, 8, 8, 28] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Torneio de rebaixamento / -: GA Guarany tabela [10, 3, 3, 4, 16, 16] jogos [9, 2, 3, 4, 13, 15] — a tabela conta 10 jogos e as fontes trazem 9
- placar corrigido pelo ogol — Farroupilha x Novo Hamburgo (1997-02-08): RSSSF 0-0, ogol 2-0; fica o do ogol, que fecha com a tabela publicada
- placar diferente no ogol — Santa Cruz-RS x Grêmio (1997-06-11): RSSSF 0-1, ogol 1-1; fica o da RSSSF
- data com dia e mês trocados na RSSSF em 1 jogos (ex.: Brasil de Pelotas x Brasil de Farroupilha); fica a data do ogol
- só na RSSSF (não achado no ogol): SE São Borja 3-2 São José-RS (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-0 Novo Hamburgo (None)
- só na RSSSF (não achado no ogol): 14 de Julho 1-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): São José-RS 2-3 Palmeirense (None)
- só na RSSSF (não achado no ogol): GA Guarany 4-1 SE São Borja (None)
- só na RSSSF (não achado no ogol): Novo Hamburgo 1-0 14 de Julho (None)
- só na RSSSF (não achado no ogol): São José-RS 4-1 Novo Hamburgo (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): SE São Borja 2-2 14 de Julho (None)
- só na RSSSF (não achado no ogol): 14 de Julho 1-1 Palmeirense (None)
- só na RSSSF (não achado no ogol): SE São Borja 2-1 Novo Hamburgo (None)
- só na RSSSF (não achado no ogol): GA Guarany 1-2 São José-RS (None)
- só na RSSSF (não achado no ogol): São José-RS 0-0 14 de Julho (None)
- só na RSSSF (não achado no ogol): Palmeirense 5-2 SE São Borja (None)
- só na RSSSF (não achado no ogol): Novo Hamburgo 1-0 GA Guarany (None)
- só na RSSSF (não achado no ogol): 14 de Julho 1-1 São José-RS (None)
- só na RSSSF (não achado no ogol): Guarani V. Aires 3-1 Novo Hamburgo (None)
- só na RSSSF (não achado no ogol): SE São Borja 3-3 Palmeirense (None)
- só na RSSSF (não achado no ogol): São José-RS 1-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): Novo Hamburgo 3-2 SE São Borja (None)
- só na RSSSF (não achado no ogol): Palmeirense 4-2 14 de Julho (None)
- só na RSSSF (não achado no ogol): 14 de Julho 2-1 SE São Borja (None)
- só na RSSSF (não achado no ogol): GA Guarany 3-2 Palmeirense (None)
- só na RSSSF (não achado no ogol): Novo Hamburgo 2-0 São José-RS (None)
- só na RSSSF (não achado no ogol): Palmeirense 1-1 São José-RS (None)
- só na RSSSF (não achado no ogol): SE São Borja 4-1 GA Guarany (None)
- só na RSSSF (não achado no ogol): 14 de Julho 1-1 Novo Hamburgo (None)
- só na RSSSF (não achado no ogol): São José-RS 3-2 SE São Borja (None)
- só na RSSSF (não achado no ogol): GA Guarany 2-2 14 de Julho (None)
- só na RSSSF (não achado no ogol): Novo Hamburgo 5-2 Palmeirense (None)
- 44 datas corrigidas (datas_corrigidas.csv; ex.: Passo Fundo x SE São Borja  -> 1997-02-02, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 5 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Guarani V. Aires 3-1 Novo Hamburgo
- Primeira fase / Grupo A: Esportivo-RS -1 ponto(s) (tabela da página: 7 pontos com 1 V e 5 E; punição ou bônus)
- Segunda fase / Grupo 3: 15 de Novembro +1 ponto(s) (tabela da página: 5 pontos com 1 V e 1 E; punição ou bônus)
- Segunda fase / Grupo 4: Guarani V. Aires +1 ponto(s) (tabela da página: 14 pontos com 4 V e 1 E; punição ou bônus)
- Primeira fase / Grupo I: Caxias +1 ponto(s) (tabela da página: 8 pontos com 1 V e 4 E; punição ou bônus)

### 1998

- tabela publicada x jogos — Primeira fase / Grupo B: São Paulo-RS tabela [12, 4, 6, 2, 13, 8] jogos [12, 3, 6, 3, 12, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo B: Novo Hamburgo tabela [12, 5, 1, 6, 17, 23] jogos [12, 6, 1, 5, 18, 22] — há jogo do clube sem conferência no ogol
- mando invertido e placar diferente no ogol — RSSSF São Paulo-RS 0-1 Novo Hamburgo, ogol Novo Hamburgo 0-1 São Paulo-RS (1998-03-29); fica a RSSSF

### 1999

- placar diferente no ogol — Grêmio x Pelotas (1999-05-09): RSSSF 2-0, ogol 3-0; fica o da RSSSF
- só na RSSSF (não achado no ogol): Grêmio 2-1 Veranópolis (1999-06-09)
- Segunda fase / Grupo 5: Santo Ângelo +1 ponto(s) (tabela da página: 9 pontos com 2 V e 2 E; punição ou bônus)
- Segunda fase / Grupo 6: Caxias +1 ponto(s) (tabela da página: 9 pontos com 2 V e 2 E; punição ou bônus)

### 2000

- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [12, 6, 3, 3, 21, 16] jogos [12, 6, 3, 3, 22, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Avenida tabela [12, 1, 2, 9, 14, 24] jogos [12, 1, 2, 9, 14, 25] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [7, 5, 1, 1, 13, 6] jogos [19, 10, 4, 5, 32, 21] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [7, 2, 1, 4, 9, 11] jogos [26, 8, 6, 12, 38, 42] — a tabela conta 7 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Esportivo-RS tabela [7, 1, 2, 4, 6, 9] jogos [26, 9, 9, 8, 32, 31] — a tabela conta 7 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Passo Fundo tabela [7, 0, 2, 5, 5, 20] jogos [26, 8, 7, 11, 34, 53] — a tabela conta 7 jogos e as fontes trazem 26

### 2001

- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [12, 7, 3, 2, 18, 12] jogos [12, 7, 3, 2, 18, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: São José-RS tabela [12, 7, 1, 4, 19, 11] jogos [12, 7, 1, 4, 24, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Veranópolis tabela [12, 4, 1, 7, 17, 21] jogos [12, 4, 1, 7, 17, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Pelotas tabela [7, 4, 0, 3, 9, 9] jogos [19, 11, 3, 5, 32, 20] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: São José-RS tabela [7, 3, 2, 2, 8, 6] jogos [19, 10, 3, 6, 32, 17] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RS tabela [7, 2, 2, 3, 7, 9] jogos [19, 9, 5, 5, 25, 22] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Esportivo-RS tabela [7, 0, 1, 6, 5, 16] jogos [19, 5, 6, 8, 32, 33] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Pelotas tabela [7, 2, 3, 2, 6, 10] jogos [7, 2, 3, 2, 8, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Grêmio 2-0 São José-RS, ogol São José-RS 0-2 Grêmio (2001-05-18); fica a RSSSF

### 2002

- tabela publicada x jogos — Primeira fase / -: Santo Ângelo tabela [12, 5, 1, 6, 17, 17] jogos [11, 4, 1, 6, 14, 16] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Passo Fundo tabela [24, 9, 4, 11, 34, 40] jogos [24, 9, 4, 11, 35, 40] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- jogo só no ogol, incluído em First Stage: Santo Ângelo 3-1 15 de Novembro (2002-02-28)
- só na RSSSF (não achado no ogol): Guarani V. Aires 1-1 15 de Novembro (2002-05-05)
- só na RSSSF (não achado no ogol): São Gabriel 6-0 Esportivo-RS (2002-05-05)
- só na RSSSF (não achado no ogol): Guarani V. Aires 0-0 São Gabriel (2002-05-08)
- só na RSSSF (não achado no ogol): São Gabriel 0-1 Guarani V. Aires (2002-05-12)
- datas_corrigidas.csv: São Gabriel x Esportivo-RS achado pelo confronto e o placar (data no pacote 2002-05-05, na linha 2002-05-19) -> 2002-05-05
- 1 datas corrigidas (datas_corrigidas.csv; ex.: São Gabriel x Esportivo-RS 2002-05-19 -> 2002-05-05, Futebol Nacional (dois jogos do confronto no mesmo dia; revisão de 03/12))

### 2003

- tabela publicada x jogos — Primeira fase / Grupo 2: São Gabriel tabela [26, 13, 5, 8, 42, 34] jogos [26, 13, 5, 8, 42, 33] — placar diverge entre RSSSF e ogol em Palmeirense x São Gabriel (None-None x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / Grupo 2: Esportivo-RS tabela [26, 10, 8, 8, 37, 31] jogos [26, 10, 8, 8, 36, 31] — placar diverge entre RSSSF e ogol em Palmeirense x Esportivo-RS (None-None x 0-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / Grupo 2: Palmeirense tabela [26, 5, 6, 15, 25, 52] jogos [26, 5, 6, 15, 24, 51] — placar diverge entre RSSSF e ogol em Palmeirense x São Gabriel (None-None x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- Primeira fase / Grupo 2: Palmeirense com 19 pontos na tabela (-2), mas a linha não fecha com os jogos lidos: sem ajuste
- Primeira fase / Grupo 2: São Luiz -1 ponto(s) (tabela da página: 17 pontos com 4 V e 6 E; punição ou bônus)

### 2004

- placar diferente no ogol — Internacional x Juventude (2004-03-14): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- vencedor da final pelos jogos (Canoas) diferente do campeão oficial (Internacional); fica o oficial
- Fase final / Grupo B: São Gabriel +1 ponto(s) (tabela da página: 35 pontos com 9 V e 7 E; punição ou bônus)

### 2005

- placar diferente no ogol — São José-RS x 15 de Novembro (2005-02-24): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Esportivo-RS x Canoas (2005-02-24): RSSSF 0-2, ogol 1-2; fica o da RSSSF

### 2006

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Grêmio

### 2007

- tabela publicada x jogos — Primeira fase / -: Glória tabela [16, 2, 4, 10, 18, 26] jogos [16, 2, 4, 10, 19, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Glória tabela [16, 2, 4, 10, 18, 26] jogos [16, 2, 4, 10, 19, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — Brasil de Pelotas x Caxias (2007-02-25): RSSSF 1-1, ogol 2-2; fica o da RSSSF
- placar diferente no ogol — São Luiz x 15 de Novembro (2007-02-26): RSSSF 2-2, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Veranópolis x Santa Cruz-RS (2007-03-25): RSSSF 3-1, ogol 2-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novo Hamburgo 2-3 Glória: RSSSF 2007-04-04, ogol 2007-03-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Gaúcho 1-1 Juventude: RSSSF 2007-04-04, ogol 2007-03-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RS 0-1 Canoas: RSSSF 2007-04-04, ogol 2007-03-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Grêmio 4-1 Grêmio São José: RSSSF 2007-04-04, ogol 2007-03-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Caxias 2-3 Brasil de Pelotas: RSSSF 2007-04-04, ogol 2007-03-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — 15 de Novembro 2-0 São Luiz: RSSSF 2007-04-04, ogol 2007-03-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Esportivo-RS 3-1 São José-RS: RSSSF 2007-04-04, ogol 2007-03-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Juventude 1-2 Veranópolis: RSSSF 2007-04-22, ogol 2007-04-15; fica a da RSSSF
- datas_corrigidas.csv: Novo Hamburgo x Glória achado pelo confronto e o placar (data no pacote 2007-04-04, na linha 2007-03-04) -> 2007-04-04
- datas_corrigidas.csv: Gaúcho x Juventude achado pelo confronto e o placar (data no pacote 2007-04-04, na linha 2007-03-04) -> 2007-04-04
- datas_corrigidas.csv: Santa Cruz-RS x Canoas achado pelo confronto e o placar (data no pacote 2007-04-04, na linha 2007-03-04) -> 2007-04-04
- datas_corrigidas.csv: Grêmio x Grêmio São José achado pelo confronto e o placar (data no pacote 2007-04-04, na linha 2007-03-04) -> 2007-04-04
- datas_corrigidas.csv: Caxias x Brasil de Pelotas achado pelo confronto e o placar (data no pacote 2007-04-04, na linha 2007-03-04) -> 2007-04-04
- datas_corrigidas.csv: 15 de Novembro x São Luiz achado pelo confronto e o placar (data no pacote 2007-04-04, na linha 2007-03-04) -> 2007-04-04
- datas_corrigidas.csv: Esportivo-RS x São José-RS achado pelo confronto e o placar (data no pacote 2007-04-04, na linha 2007-03-04) -> 2007-04-04
- 8 datas corrigidas (datas_corrigidas.csv; ex.: Canoas x Gaúcho 2007-03-04 -> 2007-03-03, Futebol Nacional (clube com 2 jogos no mesmo dia; RC5-100))
- regra de rebaixamento por grupo na página ("os dois últimos de cada grupo são rebaixad"), sem as tabelas dos grupos: não aplicada

### 2008

- Fase final: Inter de Santa Maria com 29 pontos na classificação geral (-3), sem desconto nem bônus escrito na página: sem ajuste

### 2009

- tabela publicada x jogos — 1º Turno / Grupo 2: São Luiz tabela [8, 3, 2, 3, 8, 7] jogos [8, 3, 2, 3, 6, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo 2: Caxias tabela [7, 3, 2, 2, 15, 10] jogos [7, 3, 2, 2, 16, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo 2: São Luiz tabela [7, 1, 1, 5, 10, 17] jogos [7, 1, 1, 5, 5, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar corrigido pelo ogol — Internacional x Avenida (2009-04-02): RSSSF 4-0, ogol 3-0; fica o do ogol, que fecha com a tabela publicada

### 2010

- tabela publicada x jogos — 2º Turno / Grupo 2: Grêmio tabela [15, 12, 2, 1, 33, 14] jogos [18, 15, 2, 1, 42, 17] — a tabela conta 15 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo 2: Internacional tabela [15, 10, 3, 2, 31, 15] jogos [17, 11, 3, 3, 34, 17] — a tabela conta 15 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / Grupo 2: São José-RS tabela [15, 9, 4, 2, 34, 20] jogos [16, 9, 4, 3, 34, 22] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno / Grupo 2: Veranópolis tabela [15, 7, 4, 4, 34, 24] jogos [16, 7, 4, 5, 36, 28] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno / Grupo 2: São Luiz tabela [15, 6, 5, 4, 29, 20] jogos [16, 6, 5, 5, 29, 22] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno / Grupo 2: Novo Hamburgo tabela [15, 6, 3, 6, 23, 22] jogos [18, 8, 3, 7, 27, 24] — a tabela conta 15 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo 2: Inter de Santa Maria tabela [15, 5, 3, 7, 21, 32] jogos [17, 6, 3, 8, 24, 36] — a tabela conta 15 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / Grupo 2: Juventude tabela [15, 2, 6, 7, 19, 29] jogos [16, 2, 6, 8, 19, 31] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: São José-RS tabela [18, 9, 5, 4, 34, 22] jogos [18, 9, 6, 3, 35, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar corrigido pelo ogol — Esportivo-RS x Veranópolis (2010-02-03): RSSSF 1-3, ogol 0-3; fica o do ogol, que fecha com a tabela publicada

### 2011

- tabela publicada x jogos — Final / -: Grêmio tabela [15, 9, 3, 3, 28, 16] jogos [23, 13, 6, 4, 49, 29] — a tabela conta 15 jogos e as fontes trazem 23
- tabela publicada x jogos — Final / -: Internacional tabela [15, 8, 4, 3, 29, 15] jogos [21, 11, 6, 4, 39, 23] — a tabela conta 15 jogos e as fontes trazem 21
- tabela publicada x jogos — Final / -: Juventude tabela [15, 8, 4, 3, 27, 16] jogos [18, 9, 4, 5, 31, 20] — a tabela conta 15 jogos e as fontes trazem 18
- tabela publicada x jogos — Final / -: Cruzeiro-RS tabela [15, 8, 2, 5, 29, 18] jogos [19, 9, 3, 7, 36, 26] — a tabela conta 15 jogos e as fontes trazem 19
- tabela publicada x jogos — Final / -: Ypiranga-RS tabela [15, 7, 3, 5, 26, 25] jogos [17, 7, 4, 6, 27, 31] — a tabela conta 15 jogos e as fontes trazem 17
- tabela publicada x jogos — Final / -: São José-RS tabela [15, 6, 4, 5, 28, 19] jogos [17, 7, 5, 5, 31, 20] — a tabela conta 15 jogos e as fontes trazem 17
- tabela publicada x jogos — Final / -: Caxias tabela [15, 6, 4, 5, 24, 23] jogos [18, 7, 6, 5, 28, 26] — a tabela conta 15 jogos e as fontes trazem 18
- tabela publicada x jogos — Final / -: Lajeadense tabela [15, 5, 7, 3, 26, 19] jogos [16, 5, 7, 4, 26, 22] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — Final / -: Veranópolis tabela [15, 5, 3, 7, 23, 30] jogos [16, 5, 3, 8, 23, 31] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — Final / -: Santa Cruz-RS tabela [15, 4, 6, 5, 16, 21] jogos [16, 4, 6, 6, 16, 22] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — Final / -: São Luiz tabela [15, 4, 5, 6, 23, 21] jogos [16, 4, 5, 7, 23, 23] — a tabela conta 15 jogos e as fontes trazem 16
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Internacional

### 2012

- tabela publicada x jogos — Final / -: Canoas tabela [15, 3, 4, 8, 17, 27] jogos [8, 0, 1, 7, 8, 21] — a tabela conta 15 jogos e as fontes trazem 8
- tabela publicada x jogos — Final / -: Avenida tabela [15, 3, 4, 8, 15, 27] jogos [8, 2, 2, 4, 10, 16] — a tabela conta 15 jogos e as fontes trazem 8
- tabela publicada x jogos — Final / -: Ypiranga-RS tabela [15, 2, 6, 7, 11, 18] jogos [8, 0, 3, 5, 6, 12] — a tabela conta 15 jogos e as fontes trazem 8
- mando invertido no ogol — RSSSF Caxias 1-1 Grêmio, ogol Grêmio 1-1 Caxias (2012-02-26); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 4 jogos, com o Futebol Nacional dando a do ogol (ex.: Caxias x São José-RS, ogol 2012-02-22); fica a do ogol
- Final: Cruzeiro-RS com 8 pontos na tabela (-6), fora da ordem da tabela (erro da página?): sem ajuste
- classificação geral da página: Cruzeiro-RS -6 ponto(s) no total (8 pontos com 4 V e 2 E)

### 2013

- jogo só no ogol, incluído em 1º Turno - Quartas de final: Lajeadense 1-1 Esportivo-RS (2013-02-24)
- jogo só no ogol, incluído em 2º Turno - Quartas de final: Passo Fundo 0-0 Veranópolis (2013-04-21)
- jogo só no ogol, incluído em 2º Turno: Grêmio 0-0 São Luiz (2013-04-23)
- jogo só no ogol, incluído em 2º Turno - Semifinal: Juventude 1-1 Grêmio (2013-04-27)
- jogo só no ogol, incluído em 2º Turno - Quartas de final: Internacional 0-0 Juventude (2013-05-05)
- campeão pela lista oficial, Internacional; o 1º pela soma dos jogos da última fase é Juventude (desempate, jogo extra ou pontos tirados fora de campo)

### 2014

- Primeira fase: Esportivo-RS -3 ponto(s) (tabela da página: 13 pontos com 4 V e 4 E; punição ou bônus)

### 2015

- sem ocorrências

### 2016

- sem ocorrências

### 2017

- sem ocorrências

### 2018

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Avenida 1-0 Caxias: RSSSF 2018-03-03, ogol 2018-03-17; fica a da RSSSF
- datas_corrigidas.csv: Avenida x Caxias achado pelo confronto e o placar (data no pacote 2018-03-03, na linha 2018-03-17) -> 2018-03-03
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Avenida x Caxias 2018-03-17 -> 2018-03-03, Futebol Nacional (dois jogos do confronto no mesmo dia; revisão de 03/12))

### 2019

- rebaixados pela regra escrita na página (os últimos da classificação final): Avenida, Veranópolis

### 2020

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2021

- só na RSSSF (não achado no ogol): Grêmio 1-1 Internacional (None)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Grêmio x Internacional  -> 2021-05-23, Futebol Nacional (jogo sem data na página; BRARS1-005))
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- Fase final: Internacional com 28 pontos na classificação geral (+1), sem desconto nem bônus escrito na página: sem ajuste

### 2022

- sem ocorrências

### 2023

- sem ocorrências

### 2024

- tabela publicada x jogos — Primeira fase / -: Internacional tabela [11, 9, 1, 1, 21, 7] jogos [12, 10, 1, 1, 24, 7] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Grêmio tabela [11, 7, 2, 2, 23, 10] jogos [12, 8, 2, 2, 25, 10] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Caxias tabela [11, 4, 4, 3, 15, 14] jogos [12, 5, 4, 3, 16, 14] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Guarany de Bagé tabela [11, 4, 4, 3, 12, 15] jogos [12, 4, 4, 4, 12, 19] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Juventude tabela [11, 4, 3, 4, 15, 9] jogos [12, 5, 3, 4, 19, 9] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: São José-RS tabela [11, 3, 6, 2, 11, 10] jogos [12, 3, 6, 3, 11, 11] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Brasil de Pelotas tabela [11, 3, 6, 2, 9, 8] jogos [12, 3, 6, 3, 9, 10] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: São Luiz tabela [11, 2, 7, 2, 9, 9] jogos [12, 2, 7, 3, 9, 12] — a tabela conta 11 jogos e as fontes trazem 12
- jogo só no ogol, incluído em FIRST STAGE:: Caxias 1-0 São José-RS (2024-03-08)
- jogo só no ogol, incluído em FIRST STAGE:: Internacional 3-0 São Luiz (2024-03-09)
- jogo só no ogol, incluído em FIRST STAGE:: Guarany de Bagé 0-4 Juventude (2024-03-09)
- jogo só no ogol, incluído em FIRST STAGE:: Grêmio 2-0 Brasil de Pelotas (2024-03-10)

### 2025

- sem página da RSSSF (a lista de campeões ainda não tem o link): os jogos vêm do ogol
- vencedor da final pelos jogos (Ypiranga-RS) diferente do campeão oficial (Internacional); fica o oficial

### 2026

- sem página da RSSSF: os jogos vêm do ogol

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- De 1925 a 1976 o ogol não tem os jogos: o clube é casado pelo nome com o das outras temporadas.
- Clube que o ogol não tem entra pela RSSSF, com código "rs-<nome>". Nunca com o nome exato de outro clube (regra 6b).

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
