# Campeonato Paraibano (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-pb-1/importar.py`. Pacote em `data/coleta/bra-pb-1/pacote/`. Mesmo código do Potiguar
(`docs/coleta/bra-rn-1.md`, que veio do Baiano), com as fontes da Paraíba.

**Temporadas:** 1919 a 2026, 104 edições (escopo aprovado pelo Guilherme em 16/12/2026). Ficam de fora 1908-1918 (não
oficiais pela RSSSF), 1922 (Torneio Centenário da Independência: a RSSSF diz que não houve campeonato e a Wikipédia diz que
não há consenso), 1930 (abandonado pela Revolução de 1930), 1951 (não realizado), 1985 (não concluído) e 2027. Título
dividido em 1975 (Treze, Campinense e Botafogo). Edições sem página da RSSSF e sem jogos no ogol entram só com campeão e
vice.

**Fontes:** RSSSF Brasil (`tablesfq/pb{ano}.htm`, de 1919 a 2026: jogos, fases, datas, autores e tabelas); ogol
(calendário de cada edição e o código de cada clube; jogos de 2001 a 2026); Futebol Nacional (futebolnacional.com.br; D-60)
em 1929, que não tem página na RSSSF (edicoes.FUTEBOL_NACIONAL), e o resumo da competição (campeão e vice); Wikipédia em
português (artigo "Campeonato Paraibano de Futebol Masculino": campeão e vice de cada ano, segunda fonte).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1919 | RSSSF | 4 | 3 (0) | 8 | 0 | 0 / 0 | Palmeiras-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1920 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1921 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 | RSSSF | 5 | 9 (0) | 23 | 0 | 0 / 1 | América (João Pessoa) | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1924 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1925 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 | RSSSF | 5 | 16 (0) | 65 | 0 | 1 / 0 | Palmeiras-PB | RSSSF (classificação geral publicada) |
| 1929 | RSSSF | 5 | 24 (0) | 86 | 0 | 0 / 0 | Cabo Branco | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1931 | RSSSF | 6 | 19 (0) | 68 | 0 | 0 / 1 | Cabo Branco | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1932 | RSSSF | 8 | 12 (0) | 15 | 0 | 0 / 0 | Cabo Branco | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1933 | RSSSF | 7 | 41 (0) | 116 | 0 | 0 / 1 | Palmeiras-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1934 | RSSSF | 5 | 5 (0) | 20 | 0 | 0 / 0 | Cabo Branco | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1935 | RSSSF | 6 | 8 (0) | 23 | 0 | 0 / 2 | Palmeiras-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1936 | RSSSF | 6 | 30 (0) | 125 | 0 | 0 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1937 | RSSSF | 7 | 47 (0) | 135 | 0 | 0 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1938 | RSSSF | 7 | 44 (0) | 161 | 0 | 1 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1939 | RSSSF | 8 | 20 (0) | 94 | 0 | 0 / 1 | Auto Esporte | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1940 | RSSSF | 6 | 31 (0) | 170 | 0 | 4 / 1 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1941 | RSSSF | 6 | 29 (0) | 149 | 0 | 0 / 3 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1942 | RSSSF | 5 | 18 (0) | 79 | 0 | 2 / 1 | Astréa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1943 | RSSSF | 4 | 9 (0) | 61 | 0 | 5 / 0 | Astréa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1944 | RSSSF | 8 | 29 (0) | 132 | 0 | 1 / 1 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1945 | RSSSF | 5 | 21 (0) | 105 | 0 | 3 / 0 | Botafogo-PB | RSSSF (classificação geral publicada) |
| 1946 | RSSSF | 5 | 13 (0) | 43 | 0 | 3 / 0 | Felipeia | RSSSF (classificação geral publicada) |
| 1947 | RSSSF | 9 | 32 (0) | 155 | 0 | 0 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1948 | RSSSF | 6 | 25 (0) | 98 | 0 | 2 / 1 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1949 | RSSSF | 6 | 19 (0) | 85 | 0 | 0 / 3 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1950 | RSSSF | 5 | 20 (0) | 75 | 0 | 0 / 1 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1952 | RSSSF | 6 | 19 (0) | 72 | 0 | 2 / 0 | Red Cross | RSSSF (classificação geral publicada) |
| 1953 | RSSSF | 5 | 19 (0) | 73 | 0 | 0 / 1 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1954 | RSSSF | 6 | 15 (0) | 72 | 0 | 1 / 0 | Botafogo-PB | RSSSF (classificação geral publicada) |
| 1955 | RSSSF | 6 | 17 (0) | 74 | 0 | 1 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1956 | RSSSF | 6 | 29 (0) | 109 | 0 | 1 / 3 | Auto Esporte | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1957 | RSSSF | 5 | 20 (0) | 76 | 0 | 0 / 1 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1958 | RSSSF | 7 | 36 (0) | 130 | 0 | 1 / 2 | Auto Esporte | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1959 | RSSSF | 8 | 53 (0) | 174 | 0 | 2 / 1 | Estrela do Mar-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1960 | RSSSF | 8 | 58 (0) | 208 | 0 | 1 / 2 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1961 | RSSSF | 6 | 32 (0) | 121 | 0 | 5 / 0 | Campinense | RSSSF (classificação geral publicada) |
| 1962 | RSSSF | 8 | 58 (0) | 204 | 3 | 3 / 0 | Campinense | RSSSF (classificação geral publicada) |
| 1963 | RSSSF | 7 | 45 (0) | 152 | 0 | 3 / 0 | Campinense | RSSSF (classificação geral publicada) |
| 1964 | RSSSF | 9 | 77 (0) | 299 | 0 | 3 / 1 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1965 | RSSSF | 10 | 106 (0) | 342 | 0 | 0 / 3 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1966 | RSSSF | 8 | 56 (0) | 168 | 0 | 3 / 0 | Treze | RSSSF (classificação geral publicada) |
| 1967 | RSSSF | 8 | 68 (0) | 204 | 0 | 2 / 1 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1968 | RSSSF | 8 | 91 (0) | 297 | 0 | 2 / 3 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1969 | RSSSF | 8 | 51 (0) | 199 | 0 | 5 / 0 | Botafogo-PB | RSSSF (classificação geral publicada) |
| 1970 | RSSSF | 7 | 44 (0) | 160 | 0 | 4 / 0 | Botafogo-PB | RSSSF (classificação geral publicada) |
| 1971 | RSSSF | 8 | 61 (0) | 185 | 0 | 4 / 0 | Campinense | RSSSF (classificação geral publicada) |
| 1972 | RSSSF | 9 | 80 (0) | 227 | 0 | 2 / 4 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF | 8 | 60 (0) | 163 | 0 | 1 / 1 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 10 | 103 (0) | 242 | 2 | 1 / 3 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 11 | 108 (0) | 284 | 0 | 3 / 0 | Treze | RSSSF (classificação geral publicada) |
| 1976 | RSSSF | 13 | 115 (0) | 349 | 0 | 2 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF | 12 | 103 (0) | 269 | 0 | 5 / 1 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 6 | 45 (0) | 129 | 0 | 7 / 0 | Botafogo-PB | RSSSF (classificação geral publicada) |
| 1979 | RSSSF | 10 | 125 (0) | 368 | 0 | 8 / 2 | Campinense | RSSSF (classificação geral publicada) |
| 1980 | RSSSF | 9 | 99 (0) | 236 | 0 | 10 / 3 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 | RSSSF | 9 | 146 (0) | 422 | 0 | 10 / 3 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1982 | RSSSF | 10 | 175 (0) | 483 | 0 | 6 / 7 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1983 | RSSSF | 10 | 223 (0) | 657 | 0 | 2 / 7 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 10 | 145 (0) | 375 | 0 | 1 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1986 | RSSSF | 10 | 106 (0) | 270 | 0 | 2 / 3 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 10 | 136 (0) | 342 | 0 | 1 / 2 | Auto Esporte | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF | 10 | 115 (0) | 280 | 0 | 7 / 7 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 10 | 216 (0) | 524 | 0 | 9 / 0 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 | RSSSF | 10 | 102 (0) | 238 | 0 | 8 / 0 | Auto Esporte | RSSSF (classificação geral publicada) |
| 1991 | RSSSF | 10 | 144 (0) | 317 | 0 | 4 / 0 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 | RSSSF | 12 | 269 (0) | 721 | 0 | 6 / 3 | Auto Esporte | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF | 12 | 294 (0) | 704 | 4 | 11 / 2 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1994 | RSSSF | 12 | 234 (0) | 492 | 0 | 9 / 8 | Sousa | RSSSF (classificação geral publicada) |
| 1995 | RSSSF | 12 | 156 (0) | 411 | 0 | 9 / 4 | Santa Cruz-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 13 | 161 (0) | 403 | 0 | 2 / 2 | Santa Cruz-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 15 | 204 (0) | 481 | 0 | 13 / 2 | Confiança-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 12 | 216 (0) | 562 | 0 | 0 / 4 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 16 | 232 (0) | 664 | 0 | 2 / 2 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 10 | 102 (0) | 273 | 0 | 1 / 1 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 10 | 102 (102) | 296 | 0 | 0 / 4 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 15 | 88 (88) | 278 | 0 | 2 / 2 | Atlético-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 10 | 104 (104) | 340 | 171 | 2 / 0 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 9 | 86 (86) | 260 | 144 | 2 / 1 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 8 | 68 (68) | 230 | 230 | 2 / 1 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 9 | 86 (86) | 246 | 0 | 1 / 2 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 10 | 104 (104) | 356 | 0 | 2 / 3 | Nacional-PB | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 10 | 104 (104) | 317 | 0 | 2 / 3 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2009 | RSSSF + ogol | 8 | 70 (70) | 188 | 0 | 5 / 0 | Sousa | RSSSF (classificação geral publicada) |
| 2010 | RSSSF + ogol | 10 | 102 (102) | 294 | 0 | 5 / 0 | Treze | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 10 | 96 (96) | 302 | 292 | 1 / 1 | Treze | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 10 | 98 (98) | 309 | 0 | 3 / 0 | Campinense | RSSSF (classificação geral publicada) |
| 2013 | RSSSF + ogol | 10 | 118 (118) | 328 | 104 | 3 / 0 | Botafogo-PB | RSSSF (classificação geral publicada) |
| 2014 | RSSSF + ogol | 10 | 118 (118) | 353 | 349 | 2 / 0 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 10 | 102 (102) | 282 | 278 | 2 / 0 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 10 | 74 (74) | 165 | 162 | 6 / 0 | Campinense | RSSSF (classificação geral publicada) |
| 2017 | RSSSF + ogol | 10 | 96 (96) | 213 | 207 | 4 / 0 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 10 | 72 (71) | 157 | 152 | 8 / 0 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 10 | 56 (56) | 136 | 136 | 5 / 0 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 10 | 56 (56) | 128 | 126 | 4 / 1 | Treze | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 8 | 34 (34) | 64 | 0 | 1 / 0 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 10 | 48 (48) | 137 | 122 | 2 / 3 | Campinense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 10 | 51 (51) | 106 | 0 | 2 / 1 | Treze | RSSSF (classificação geral publicada) |
| 2024 | RSSSF + ogol | 10 | 51 (51) | 108 | 0 | 1 / 0 | Sousa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 10 | 51 (51) | 146 | 0 | 0 / 0 | Sousa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 10 | 51 (51) | 120 | 117 | 4 / 0 | Botafogo-PB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1919

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Royal
- Cabo Branco — clube que o ogol não tem; entra só pela RSSSF
- Palmeiras — clube que o ogol não tem; entra só pela RSSSF
- Royal — clube que o ogol não tem; entra só pela RSSSF
- campeão pela lista oficial, Palmeiras-PB; o 1º pela soma dos jogos da última fase é Cabo Branco (desempate, jogo extra ou pontos tirados fora de campo)

### 1920

- sem ocorrências

### 1921

- sem ocorrências

### 1923

- tabela publicada x jogos — Fase única / -: Cabo Branco tabela [4, 2, 2, 0, 4, 0] jogos [3, 2, 1, 0, 4, 0] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase única / -: Brasil FC-PB tabela [3, 0, 1, 2, 1, 6] jogos [2, 0, 0, 2, 1, 6] — a tabela conta 3 jogos e as fontes trazem 2
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sanhauá
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Sanhauá — clube que o ogol não tem; entra só pela RSSSF

### 1924

- sem ocorrências

### 1925

- sem ocorrências

### 1926

- sem ocorrências

### 1927

- sem ocorrências

### 1928

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)

### 1929

- jogos do Futebol Nacional (25): a RSSSF Brasil não tem a página; o Futebol Nacional tem 25 jogos (24 com placar)
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Palmeiras
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)

### 1931

- tabela publicada x jogos — Fase única / -: Pitaguares tabela [8, 4, 1, 3, 9, 8] jogos [4, 2, 0, 2, 8, 8] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase única / -: Santa Cruz (João Pessoa) tabela [8, 4, 1, 3, 8, 12] jogos [7, 3, 1, 3, 8, 12] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Internacional (João Pessoa) tabela [8, 3, 1, 4, 14, 12] jogos [7, 3, 1, 3, 14, 12] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Vasco da Gama-PB tabela [8, 1, 3, 4, 6, 14] jogos [6, 0, 2, 4, 6, 14] — a tabela conta 8 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Palmeiras-PB tabela [8, 1, 0, 7, 6, 16] jogos [6, 1, 0, 5, 6, 15] — a tabela conta 8 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)

### 1932

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Miramar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vencedor
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Miramar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Miramar-PB)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- Vencedor — clube que o ogol não tem; entra só pela RSSSF
- campeão pela lista oficial, Cabo Branco; o 1º pela soma dos jogos da última fase é Pitaguares (desempate, jogo extra ou pontos tirados fora de campo)

### 1933

- tabela publicada x jogos — Fase única / -: Cabo Branco tabela [12, 9, 3, 0, 30, 9] jogos [11, 8, 3, 0, 30, 9] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase única / -: Sol Levante tabela [11, 5, 2, 4, 10, 17] jogos [9, 4, 1, 4, 10, 17] — a tabela conta 11 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase única / -: Vencedor tabela [12, 3, 3, 6, 7, 20] jogos [11, 3, 3, 5, 7, 20] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase única / -: Pitaguares tabela [11, 1, 3, 7, 7, 22] jogos [11, 1, 4, 6, 7, 22] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sol Levante
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vencedor
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- Sol Levante — clube que o ogol não tem; entra só pela RSSSF
- Vencedor — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vencedor)
- campeão pela lista oficial, Palmeiras-PB; o 1º pela soma dos jogos da última fase é Cabo Branco (desempate, jogo extra ou pontos tirados fora de campo)

### 1934

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sol Levante
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Sol Levante — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sol Levante)
- campeão pela lista oficial, Cabo Branco; o 1º pela soma dos jogos da última fase é Sol Levante (desempate, jogo extra ou pontos tirados fora de campo)

### 1935

- tabela publicada x jogos — Fase única / -: Palmeiras-PB tabela [9, 8, 0, 1, 28, 10] jogos [3, 3, 0, 0, 4, 2] — a tabela conta 9 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase única / -: Botafogo-PB tabela [9, 6, 1, 2, 25, 13] jogos [2, 1, 0, 1, 4, 5] — a tabela conta 9 jogos e as fontes trazem 2
- tabela publicada x jogos — Fase única / -: Sol Levante tabela [9, 6, 0, 3, 23, 12] jogos [4, 3, 0, 1, 9, 4] — a tabela conta 9 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase única / -: Felipeia tabela [9, 2, 0, 7, 12, 25] jogos [2, 0, 0, 2, 2, 4] — a tabela conta 9 jogos e as fontes trazem 2
- tabela publicada x jogos — Fase única / -: Pitaguares tabela [9, 1, 0, 8, 8, 38] jogos [2, 0, 0, 2, 1, 7] — a tabela conta 9 jogos e as fontes trazem 2
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sol Levante
- Felipeia — clube que o ogol não tem; entra só pela RSSSF
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- Sol Levante — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sol Levante)
- campeão pela lista oficial, Palmeiras-PB; o 1º pela soma dos jogos da última fase é Sol Levante (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Botafogo-PB (Wikipédia e Futebol Nacional (Botafogo); o 2º da tabela é o Sol Levante)

### 1936

- tabela publicada x jogos — Fase única / -: Palmeiras-PB tabela [10, 6, 2, 2, 25, 19] jogos [10, 5, 2, 3, 25, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Pitaguares tabela [10, 6, 0, 4, 24, 20] jogos [10, 7, 0, 3, 24, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: União-PB tabela [10, 3, 0, 7, 11, 30] jogos [10, 2, 0, 8, 11, 30] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Felipeia tabela [10, 1, 0, 9, 7, 27] jogos [10, 2, 0, 8, 7, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Palmeiras-PB tabela [10, 6, 2, 2, 25, 19] jogos [10, 5, 2, 3, 25, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Pitaguares tabela [10, 6, 0, 4, 24, 20] jogos [10, 7, 0, 3, 24, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: União-PB tabela [10, 3, 0, 7, 11, 30] jogos [10, 2, 0, 8, 11, 30] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Felipeia tabela [10, 1, 0, 9, 7, 27] jogos [10, 2, 0, 8, 7, 27] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sol Levante
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- Sol Levante — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sol Levante)
- União — clube que o ogol não tem; entra só pela RSSSF
- vice pela Wikipédia: Palmeiras-PB (Wikipédia e Futebol Nacional (Palmeiras); o 2º da tabela é o Pitaguares)

### 1937

- tabela publicada x jogos — Fase única / -: Botafogo-PB tabela [12, 8, 2, 2, 29, 8] jogos [12, 10, 2, 0, 29, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Felipeia tabela [12, 6, 2, 4, 18, 15] jogos [16, 6, 4, 6, 29, 21] — a tabela conta 12 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase única / -: Sol Levante tabela [12, 6, 2, 4, 17, 17] jogos [13, 4, 2, 7, 17, 21] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase única / -: União-PB tabela [12, 6, 2, 4, 17, 17] jogos [13, 4, 4, 5, 18, 18] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase única / -: Sport-PB tabela [12, 6, 2, 4, 13, 17] jogos [16, 3, 6, 7, 20, 25] — a tabela conta 12 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase única / -: Palmeiras-PB tabela [12, 2, 5, 5, 16, 18] jogos [12, 3, 5, 4, 16, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Pitaguares tabela [12, 0, 1, 11, 6, 24] jogos [12, 5, 1, 6, 6, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [12, 8, 2, 2, 29, 8] jogos [12, 10, 2, 0, 29, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Felipeia tabela [12, 6, 2, 4, 18, 15] jogos [16, 6, 4, 6, 29, 21] — a tabela conta 12 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: Sport-PB tabela [12, 6, 2, 4, 13, 17] jogos [16, 3, 6, 7, 20, 25] — a tabela conta 12 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: União-PB tabela [12, 6, 2, 4, 17, 17] jogos [13, 4, 4, 5, 18, 18] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Sol Levante tabela [12, 6, 2, 4, 17, 17] jogos [13, 4, 2, 7, 17, 21] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Palmeiras-PB tabela [12, 2, 5, 5, 16, 18] jogos [12, 3, 5, 4, 16, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Pitaguares tabela [12, 0, 1, 11, 6, 24] jogos [12, 5, 1, 6, 6, 24] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sol Levante
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- Sol Levante — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sol Levante)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- vencedor da final pelos jogos (Felipeia) diferente do campeão oficial (Botafogo-PB); fica o oficial

### 1938

- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [6, 4, 1, 1, 18, 9] jogos [7, 4, 1, 2, 19, 11] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Palmeiras-PB tabela [6, 4, 1, 1, 16, 8] jogos [7, 5, 1, 1, 17, 9] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Sport-PB tabela [6, 1, 1, 4, 7, 19] jogos [6, 1, 1, 4, 7, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [15, 10, 3, 2, 40, 20] jogos [17, 11, 3, 3, 44, 24] — a tabela conta 15 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Palmeiras-PB tabela [15, 8, 3, 4, 32, 18] jogos [17, 9, 3, 5, 35, 22] — a tabela conta 15 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Sport-PB tabela [12, 3, 1, 8, 11, 38] jogos [12, 3, 1, 8, 11, 37] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1939

- tabela publicada x jogos — Fase única / -: Auto Esporte tabela [7, 6, 1, 0, 19, 8] jogos [7, 6, 1, 0, 18, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Brasil SC tabela [5, 2, 1, 2, 15, 9] jogos [5, 2, 1, 2, 15, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Sport-PB tabela [5, 2, 0, 3, 5, 26] jogos [4, 1, 0, 3, 5, 17] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase única / -: Botafogo-PB tabela [4, 1, 1, 2, 14, 10] jogos [3, 1, 1, 1, 5, 10] — a tabela conta 4 jogos e as fontes trazem 3
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)

### 1940

- tabela publicada x jogos — Fase final / -: Treze tabela [12, 8, 0, 4, 39, 24] jogos [14, 8, 2, 4, 44, 29] — a tabela conta 12 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [12, 7, 2, 3, 37, 28] jogos [15, 8, 4, 3, 44, 33] — a tabela conta 12 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [9, 5, 0, 4, 31, 19] jogos [10, 5, 0, 5, 31, 21] — a tabela conta 9 jogos e as fontes trazem 10
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1941

- tabela publicada x jogos — 1º Turno / -: Botafogo-PB tabela [5, 4, 0, 1, 31, 7] jogos [5, 4, 0, 1, 30, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Palmeiras-PB tabela [5, 3, 1, 1, 10, 10] jogos [5, 3, 1, 1, 8, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Auto Esporte tabela [5, 2, 0, 3, 17, 13] jogos [5, 2, 0, 3, 16, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Sport-PB tabela [5, 1, 0, 4, 5, 40] jogos [5, 1, 0, 4, 4, 40] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Treze tabela [5, 0, 0, 5, 3, 8] jogos [5, 0, 0, 5, 3, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Treze tabela [4, 4, 0, 0, 18, 0] jogos [4, 4, 0, 0, 16, 0] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Palmeiras-PB tabela [4, 3, 0, 1, 10, 4] jogos [4, 3, 0, 1, 9, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [4, 1, 0, 3, 5, 9] jogos [5, 2, 0, 3, 4, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Sport-PB tabela [4, 0, 0, 4, 5, 28] jogos [4, 0, 0, 4, 5, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Treze tabela [12, 6, 0, 6, 30, 13] jogos [12, 6, 0, 6, 28, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Palmeiras-PB tabela [9, 6, 1, 2, 20, 14] jogos [9, 6, 1, 2, 17, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Botafogo-PB tabela [5, 4, 0, 1, 31, 7] jogos [6, 4, 0, 2, 30, 7] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Final / -: Auto Esporte tabela [9, 3, 0, 6, 22, 22] jogos [10, 4, 0, 6, 20, 19] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Final / -: Sport-PB tabela [9, 1, 0, 8, 10, 68] jogos [9, 1, 0, 8, 9, 67] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1942

- tabela publicada x jogos — Fase final / -: Astréa tabela [9, 7, 1, 1, 28, 15] jogos [9, 7, 1, 1, 26, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Treze tabela [9, 4, 1, 4, 22, 16] jogos [9, 4, 1, 4, 22, 14] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Cabo Branco 6-1 Auto Esporte (1942-04-21) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 0-2 Palmeiras (1942-05-10) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 0-4 Astréa (1942-05-24) [annulled]
- jogo anulado ou cancelado fica de fora: Cabo Branco 0-3 Astréa (1942-07-19) [annulled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Astréa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cabo Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dolaport
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- Astréa — clube que o ogol não tem; entra só pela RSSSF
- Cabo Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cabo Branco)
- Dolaport — clube que o ogol não tem; entra só pela RSSSF
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Astréa None-None Treze
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Astréa

### 1943

- jogo anulado ou cancelado fica de fora: Dolaport 6-1 19 de Março (1943-08-15) [annulled]
- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 19 de Março
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Astréa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- 19 de Março — clube que o ogol não tem; entra só pela RSSSF
- Astréa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Astréa)
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)

### 1944

- tabela publicada x jogos — 1º Turno / -: Felipeia tabela [6, 1, 1, 4, 8, 16] jogos [9, 4, 1, 4, 9, 17] — a tabela conta 6 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Palmeiras-PB tabela [6, 1, 0, 5, 4, 36] jogos [7, 0, 0, 7, 3, 37] — a tabela conta 6 jogos e as fontes trazem 7
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 19 de Março
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dolaport
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Industrial
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- 19 de Março — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (19 de Março)
- Dolaport — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dolaport)
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Industrial — clube que o ogol não tem; entra só pela RSSSF
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- campeão pela lista oficial, Botafogo-PB; o 1º pela soma dos jogos da última fase é Treze (desempate, jogo extra ou pontos tirados fora de campo)

### 1945

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1946

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)

### 1947

- tabela publicada x jogos — 1º Turno / -: Ipiranga-PB tabela [6, 5, 1, 0, 16, 6] jogos [5, 5, 0, 0, 16, 6] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / -: Auto Esporte tabela [6, 2, 3, 1, 12, 12] jogos [5, 2, 2, 1, 12, 12] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Equador-PB tabela [3, 2, 1, 0, 7, 2] jogos [4, 2, 1, 1, 10, 6] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [3, 2, 1, 0, 3, 1] jogos [3, 2, 1, 0, 7, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Central-PB tabela [3, 0, 0, 3, 2, 9] jogos [2, 0, 0, 2, 2, 9] — a tabela conta 3 jogos e as fontes trazem 2
- jogo anulado ou cancelado fica de fora: Ipiranga 1-2 Botafogo (1948-04-11) [annulled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Central
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Equador
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Felipeia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ipiranga
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Central — clube que o ogol não tem; entra só pela RSSSF
- Equador — clube que o ogol não tem; entra só pela RSSSF
- Felipeia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Felipeia)
- Ipiranga — clube que o ogol não tem; entra só pela RSSSF
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 1 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1948

- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [11, 7, 2, 2, 30, 11] jogos [12, 7, 2, 3, 30, 15] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [11, 5, 2, 4, 25, 15] jogos [12, 6, 2, 4, 29, 15] — a tabela conta 11 jogos e as fontes trazem 12
- jogo anulado ou cancelado fica de fora: 19 de Março 2-1 Equador (1948-11-28) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 5-1 19 de Março (1948-12-26) [annulled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 19 de Março
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Central
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Equador
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ipiranga
- 19 de Março — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (19 de Março)
- Central — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Central-PB)
- Equador — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Equador-PB)
- Ipiranga — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ipiranga-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1949

- tabela publicada x jogos — 1º Turno / -: AFA tabela [5, 3, 2, 0, 15, 4] jogos [5, 3, 2, 0, 14, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Ipiranga-PB tabela [4, 0, 0, 4, 2, 16] jogos [4, 0, 0, 4, 2, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [2, 1, 1, 0, 3, 2] jogos [2, 1, 1, 0, 2, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [7, 5, 2, 0, 30, 11] jogos [8, 6, 2, 0, 32, 12] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [7, 3, 2, 2, 19, 11] jogos [8, 3, 2, 3, 19, 13] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: AFA tabela [5, 3, 2, 0, 15, 4] jogos [5, 3, 2, 0, 14, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Ipiranga-PB tabela [4, 0, 0, 4, 2, 16] jogos [4, 0, 0, 4, 2, 15] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Ipiranga 0-1 Auto Esporte (1949-08-28) [annulled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 19 de Março
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): AFA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Central
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ipiranga
- 19 de Março — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (19 de Março)
- AFA — clube que o ogol não tem; entra só pela RSSSF
- Central — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Central-PB)
- Ipiranga — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ipiranga-PB)
- vice pela Wikipédia: Auto Esporte (Wikipédia e Futebol Nacional (Auto Esporte); o 2º da tabela é o AFA)

### 1950

- tabela publicada x jogos — Fase única / -: Auto Esporte tabela [8, 5, 1, 2, 10, 8] jogos [8, 5, 1, 2, 9, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Palmeiras-PB tabela [8, 4, 0, 4, 14, 20] jogos [8, 4, 0, 4, 13, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Ipiranga-PB tabela [8, 2, 2, 4, 11, 16] jogos [8, 2, 2, 4, 11, 14] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ipiranga
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palmeiras
- Ipiranga — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ipiranga-PB)
- Palmeiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palmeiras-PB)

### 1952

- jogo anulado ou cancelado fica de fora: Botafogo 0-0 Rio Tinto (1952-08-03) [match annulled and rescheduled]
- jogo anulado ou cancelado fica de fora: Botafogo - Rio Tinto (1952-09-21) [match cancelled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 5-2 Guarabira (1953-02-22) [annulled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Red Cross
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Tinto
- Paulistano — clube que o ogol não tem; entra só pela RSSSF
- Red Cross — clube que o ogol não tem; entra só pela RSSSF
- Rio Tinto — clube que o ogol não tem; entra só pela RSSSF
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- vencedor da final pelos jogos (Botafogo-PB) diferente do campeão oficial (Red Cross); fica o oficial

### 1953

- tabela publicada x jogos — Fase única / -: Treze tabela [7, 5, 1, 1, 16, 8] jogos [7, 5, 1, 1, 15, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Red Cross tabela [8, 0, 1, 7, 8, 30] jogos [8, 0, 1, 7, 8, 29] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Red Cross
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Red Cross — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Red Cross)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)

### 1954

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): DER
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Red Cross
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- DER — clube que o ogol não tem; entra só pela RSSSF
- Red Cross — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Red Cross)
- Santos — clube que o ogol não tem; entra só pela RSSSF
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)

### 1955

- tabela publicada x jogos — 1º Turno / -: Botafogo-PB tabela [4, 3, 1, 0, 11, 3] jogos [3, 2, 1, 0, 11, 3] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 1º Turno / -: Oitizeiro tabela [4, 2, 1, 1, 6, 9] jogos [3, 1, 1, 1, 6, 9] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 1º Turno / -: União-PB tabela [5, 1, 2, 2, 8, 7] jogos [4, 1, 2, 1, 8, 7] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 1º Turno / -: Santos-PB tabela [4, 1, 0, 3, 6, 8] jogos [3, 1, 0, 2, 6, 8] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [9, 6, 2, 1, 25, 6] jogos [8, 5, 2, 1, 25, 6] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Oitizeiro tabela [6, 2, 1, 3, 7, 19] jogos [5, 1, 1, 3, 7, 19] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: União-PB tabela [5, 1, 2, 2, 8, 7] jogos [4, 1, 2, 1, 8, 7] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase final / -: Santos-PB tabela [4, 1, 0, 3, 6, 8] jogos [3, 1, 0, 2, 6, 8] — a tabela conta 4 jogos e as fontes trazem 3
- jogo anulado ou cancelado fica de fora: Auto Esporte 3-1 Red Cross (1955-09-07) [annulled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Arsenal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Oitizeiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Arsenal — clube que o ogol não tem; entra só pela RSSSF
- Oitizeiro — clube que o ogol não tem; entra só pela RSSSF
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1956

- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [4, 3, 0, 1, 14, 4] jogos [3, 3, 0, 0, 10, 4] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [4, 3, 0, 1, 9, 5] jogos [5, 4, 0, 1, 9, 5] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Santos-PB tabela [4, 3, 0, 1, 3, 7] jogos [2, 1, 0, 1, 3, 3] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — Updated second stage standings / -: Botafogo-PB tabela [4, 4, 0, 0, 14, 4] jogos [3, 3, 0, 0, 10, 4] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Updated second stage standings / -: Auto Esporte tabela [4, 3, 0, 1, 9, 5] jogos [5, 4, 0, 1, 9, 5] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Updated second stage standings / -: Santos-PB tabela [4, 2, 0, 2, 3, 7] jogos [2, 1, 0, 1, 3, 3] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [11, 10, 0, 1, 42, 11] jogos [15, 13, 1, 1, 42, 11] — a tabela conta 11 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [11, 7, 1, 3, 29, 16] jogos [11, 6, 1, 4, 25, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Santos-PB tabela [9, 5, 1, 3, 19, 17] jogos [9, 4, 2, 3, 19, 13] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Arsenal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Oitizeiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Arsenal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Arsenal-PB)
- Oitizeiro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Oitizeiro)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- 5 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Auto Esporte 0-0 Santos-PB

### 1957

- tabela publicada x jogos — Fase única / -: Botafogo-PB tabela [8, 6, 1, 1, 26, 7] jogos [8, 6, 1, 1, 26, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Santos-PB tabela [8, 3, 1, 4, 8, 13] jogos [8, 3, 1, 4, 7, 13] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Estrela do Mar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Oitizeiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Estrela do Mar — clube que o ogol não tem; entra só pela RSSSF
- Oitizeiro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Oitizeiro)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1958

- tabela publicada x jogos — 2º Turno / -: Comerciários tabela [5, 3, 0, 2, 4, 4] jogos [4, 2, 0, 2, 4, 4] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [11, 9, 1, 1, 39, 12] jogos [12, 10, 1, 1, 42, 13] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Comerciários tabela [11, 5, 1, 5, 13, 15] jogos [10, 4, 1, 5, 13, 15] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase final / -: Íbis-PB tabela [11, 4, 2, 5, 12, 18] jogos [12, 4, 2, 6, 13, 21] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Santos-PB tabela [11, 4, 0, 7, 17, 21] jogos [10, 4, 0, 6, 17, 21] — a tabela conta 11 jogos e as fontes trazem 10
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Arsenal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comerciários
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Estrela do Mar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Oitizeiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Íbis
- Arsenal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Arsenal-PB)
- Comerciários — clube que o ogol não tem; entra só pela RSSSF
- Estrela do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Estrela do Mar-PB)
- Oitizeiro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Oitizeiro)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- Íbis — clube que o ogol não tem; entra só pela RSSSF

### 1959

- tabela publicada x jogos — Fase final / -: Estrela do Mar-PB tabela [16, 9, 1, 6, 26, 22] jogos [17, 10, 1, 6, 27, 22] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [16, 12, 2, 2, 42, 15] jogos [17, 12, 2, 3, 42, 16] — a tabela conta 16 jogos e as fontes trazem 17
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comerciários
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Estrela do Mar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Oitizeiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Red Cross
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Íbis
- Comerciários — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Comerciários)
- Estrela do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Estrela do Mar-PB)
- Oitizeiro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Oitizeiro)
- Red Cross — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Red Cross)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- Íbis — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Íbis-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- vencedor da final pelos jogos (Auto Esporte) diferente do campeão oficial (Estrela do Mar-PB); fica o oficial

### 1960

- tabela publicada x jogos — 2º Turno / -: Campinense tabela [10, 10, 0, 0, 36, 6] jogos [9, 9, 0, 0, 35, 6] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Paulistano-PB tabela [10, 6, 0, 4, 25, 14] jogos [9, 5, 0, 4, 24, 14] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [10, 2, 1, 7, 9, 15] jogos [8, 2, 1, 5, 9, 13] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Campinense tabela [17, 17, 0, 0, 64, 9] jogos [16, 16, 0, 0, 63, 9] — a tabela conta 17 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: Paulistano-PB tabela [17, 11, 0, 6, 46, 24] jogos [16, 10, 0, 6, 45, 24] — a tabela conta 17 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [17, 7, 2, 8, 28, 24] jogos [15, 7, 2, 6, 28, 22] — a tabela conta 17 jogos e as fontes trazem 15
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comerciários
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Estrela do Mar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Íbis
- Comerciários — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Comerciários)
- Estrela do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Estrela do Mar-PB)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-PB)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- Íbis — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Íbis-PB)

### 1961

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-PB)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1962

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Red Cross
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-PB)
- Red Cross — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Red Cross)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1963

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Red Cross
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Grêmio — clube que o ogol não tem; entra só pela RSSSF
- Red Cross — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Red Cross)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1964

- tabela publicada x jogos — Fase final / -: Campinense tabela [19, 16, 2, 1, 67, 16] jogos [22, 16, 5, 1, 71, 20] — a tabela conta 19 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Treze tabela [19, 14, 3, 2, 50, 13] jogos [22, 14, 6, 2, 54, 17] — a tabela conta 19 jogos e as fontes trazem 22
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 5 de Agosto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Red Cross
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- 5 de Agosto — clube que o ogol não tem; entra só pela RSSSF
- Red Cross — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Red Cross)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 6 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1965

- tabela publicada x jogos — 1º Turno / -: Nacional-PB tabela [16, 6, 4, 6, 26, 21] jogos [17, 7, 4, 6, 30, 24] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: União-PB tabela [9, 4, 2, 3, 10, 11] jogos [9, 3, 2, 4, 9, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [10, 1, 1, 8, 12, 22] jogos [10, 2, 1, 7, 13, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: União-PB tabela [25, 9, 8, 8, 40, 32] jogos [25, 8, 8, 9, 39, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Nacional-PB tabela [25, 9, 5, 11, 36, 36] jogos [26, 10, 5, 11, 40, 39] — a tabela conta 25 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Guarabira EC tabela [26, 7, 5, 14, 36, 44] jogos [26, 8, 5, 13, 37, 43] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Esporte 7-2 Auto Esporte (1965-05-30) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 3-0 5 de Agosto (1965-06-09) [annulled]
- jogo anulado ou cancelado fica de fora: Treze 5-0 Auto Esporte (1965-06-27) [annulled]
- jogo anulado ou cancelado fica de fora: Botafogo 2-1 Auto Esporte (1965-07-08) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 0-2 União (1965-07-21) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 2-6 Campinense (1965-08-01) [annulled]
- jogo anulado ou cancelado fica de fora: Santos 2-2 Auto Esporte (1965-08-04) [annulled]
- jogo anulado ou cancelado fica de fora: Guarabira 4-0 Auto Esporte (1965-08-08) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 2-1 Esporte (1965-09-12) [annulled]
- jogo anulado ou cancelado fica de fora: 5 de Agosto 1-1 Auto Esporte (1965-09-29) [annulled]
- jogo anulado ou cancelado fica de fora: Auto Esporte 1-1 Botafogo (1965-10-06) [annulled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 5 de Agosto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- 5 de Agosto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (5 de Agosto)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1966

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)

### 1967

- tabela publicada x jogos — 4º Turno / -: Treze tabela [6, 3, 1, 2, 13, 8] jogos [3, 1, 1, 1, 7, 5] — a tabela conta 6 jogos e as fontes trazem 3
- tabela publicada x jogos — 4º Turno / -: Botafogo-PB tabela [6, 3, 1, 2, 9, 7] jogos [3, 2, 1, 0, 7, 5] — a tabela conta 6 jogos e as fontes trazem 3
- tabela publicada x jogos — 4º Turno / -: União-PB tabela [6, 0, 0, 6, 5, 19] jogos [3, 0, 0, 3, 3, 11] — a tabela conta 6 jogos e as fontes trazem 3
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- campeão pela lista oficial, Campinense; o 1º pela soma dos jogos da última fase é Botafogo-PB (desempate, jogo extra ou pontos tirados fora de campo)

### 1968

- tabela publicada x jogos — 1st and 2nd stage combined standings / -: Treze tabela [14, 10, 3, 1, 36, 12] jogos [16, 10, 4, 2, 36, 13] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — 1st and 2nd stage combined standings / -: Botafogo-PB tabela [14, 9, 3, 2, 35, 12] jogos [16, 10, 4, 2, 36, 12] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — 3º Turno / -: Botafogo-PB tabela [10, 8, 0, 2, 22, 5] jogos [11, 8, 0, 3, 22, 6] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — 3º Turno / -: Treze tabela [10, 6, 2, 2, 26, 9] jogos [11, 7, 2, 2, 27, 9] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [27, 18, 4, 5, 61, 20] jogos [29, 19, 5, 5, 62, 20] — a tabela conta 27 jogos e as fontes trazem 29
- tabela publicada x jogos — Fase final / -: Treze tabela [27, 17, 6, 4, 65, 25] jogos [29, 17, 7, 5, 65, 26] — a tabela conta 27 jogos e as fontes trazem 29
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 4 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1969

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1970

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)

### 1971

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1972

- tabela publicada x jogos — 1º Turno / -: Botafogo-PB tabela [8, 7, 1, 0, 17, 5] jogos [9, 7, 1, 1, 17, 6] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Campinense tabela [8, 4, 2, 2, 17, 8] jogos [9, 5, 2, 2, 18, 8] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Campinense tabela [5, 3, 1, 1, 10, 4] jogos [10, 4, 4, 2, 14, 8] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [5, 3, 1, 1, 8, 3] jogos [9, 4, 2, 3, 12, 9] — a tabela conta 5 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Treze tabela [5, 2, 3, 0, 8, 3] jogos [9, 4, 4, 1, 13, 6] — a tabela conta 5 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [5, 2, 0, 3, 7, 10] jogos [6, 2, 1, 3, 7, 10] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Desempate / -: Treze tabela [4, 2, 1, 1, 5, 3] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Desempate / -: Campinense tabela [4, 1, 2, 1, 4, 4] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Desempate / -: Botafogo-PB tabela [4, 1, 1, 2, 4, 6] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Campinense tabela [22, 14, 5, 3, 49, 16] jogos [28, 16, 8, 4, 54, 20] — a tabela conta 22 jogos e as fontes trazem 28
- tabela publicada x jogos — Fase final / -: Treze tabela [22, 10, 7, 5, 44, 25] jogos [26, 12, 8, 6, 49, 28] — a tabela conta 22 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [22, 13, 5, 4, 39, 18] jogos [27, 14, 6, 7, 43, 25] — a tabela conta 22 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Guarabira EC tabela [18, 4, 3, 11, 20, 39] jogos [19, 4, 4, 11, 20, 39] — a tabela conta 18 jogos e as fontes trazem 19
- jogo anulado ou cancelado fica de fora: Guarabira 1-0 Auto Esporte (1972-02-28) [annulled]
- jogo anulado ou cancelado fica de fora: Treze 0-2 Botafogo (1972-08-02) [Match ended at 62' after pitch invasion and after the referee was assaulted by Zé Luiz (Treze). Match annulled and rescheduled to May 27, 1963]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- União — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União-PB)

### 1973

- tabela publicada x jogos — 2º Turno / -: Santos-PB tabela [7, 1, 1, 5, 2, 14] jogos [6, 0, 1, 5, 2, 14] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [7, 0, 3, 4, 6, 18] jogos [6, 0, 3, 3, 6, 18] — a tabela conta 7 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- 53 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Treze 2-0 Nacional-PB

### 1974

- tabela publicada x jogos — Primeira fase / -: Treze tabela [9, 4, 4, 1, 19, 8] jogos [8, 3, 4, 1, 15, 8] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Auto Esporte tabela [9, 4, 2, 3, 12, 6] jogos [9, 4, 2, 3, 11, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Botafogo (Cajazeiras) tabela [9, 4, 2, 3, 10, 10] jogos [8, 4, 2, 2, 10, 6] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Santos-PB tabela [9, 3, 0, 6, 8, 17] jogos [9, 4, 0, 5, 8, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Campinense tabela [7, 6, 1, 0, 8, 2] jogos [7, 5, 2, 0, 8, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Treze tabela [7, 3, 3, 1, 6, 5] jogos [7, 3, 3, 1, 5, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Botafogo (Cajazeiras) tabela [7, 1, 2, 4, 7, 7] jogos [7, 1, 3, 3, 5, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Quarta fase / -: Santos-PB tabela [5, 1, 0, 4, 2, 12] jogos [5, 1, 0, 4, 1, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Quarta fase / -: Nacional-PB tabela [5, 0, 1, 4, 1, 15] jogos [5, 0, 1, 4, 1, 4] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1975

- jogo anulado ou cancelado fica de fora: Auto Esporte 1-0 Nacional-P (1975-06-11) [Suspended at 75' due to rain. Match annulled and rescheduled to Jul 2]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1976

- tabela publicada x jogos — 1º Turno / -: Botafogo-PB tabela [12, 11, 1, 0, 31, 3] jogos [11, 10, 1, 0, 30, 3] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Treze tabela [12, 10, 1, 1, 27, 5] jogos [11, 10, 1, 0, 27, 4] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [19, 16, 3, 0, 54, 7] jogos [18, 15, 3, 0, 53, 7] — a tabela conta 19 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Treze tabela [17, 11, 5, 1, 29, 6] jogos [16, 11, 5, 0, 29, 5] — a tabela conta 17 jogos e as fontes trazem 16
- jogo anulado ou cancelado fica de fora: Esporte 1-1 Campinense (1976-06-13) [match annulled and rescheduled by the Paraíba Sports Court]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1977

- tabela publicada x jogos — 1º Turno - Segunda fase / -: Botafogo-PB tabela [8, 5, 2, 1, 12, 6] jogos [28, 21, 6, 1, 68, 9] — a tabela conta 8 jogos e as fontes trazem 28
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Campinense tabela [8, 5, 2, 1, 12, 7] jogos [29, 20, 4, 5, 49, 18] — a tabela conta 8 jogos e as fontes trazem 29
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Treze tabela [8, 3, 2, 3, 6, 7] jogos [28, 16, 4, 8, 46, 19] — a tabela conta 8 jogos e as fontes trazem 28
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Auto Esporte tabela [8, 1, 3, 4, 8, 10] jogos [26, 9, 5, 12, 40, 32] — a tabela conta 8 jogos e as fontes trazem 26
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Santos-PB tabela [8, 1, 1, 6, 4, 12] jogos [27, 4, 4, 19, 14, 58] — a tabela conta 8 jogos e as fontes trazem 27
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1978

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- campeão pela lista oficial, Botafogo-PB; o 1º pela soma dos jogos da última fase é Nacional-PB (desempate, jogo extra ou pontos tirados fora de campo)

### 1979

- tabela publicada x jogos — 3º Turno / Grupo E: Botafogo-PB tabela [5, 4, 1, 0, 17, 6] jogos [6, 4, 2, 0, 18, 7] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno / Grupo F: Campinense tabela [5, 2, 1, 2, 6, 3] jogos [6, 2, 2, 2, 7, 4] — a tabela conta 5 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- campeão pela lista oficial, Campinense; o 1º pela soma dos jogos da última fase é Botafogo-PB (desempate, jogo extra ou pontos tirados fora de campo)

### 1980

- tabela publicada x jogos — 1º Turno - Fase final / -: Botafogo-PB tabela [6, 3, 2, 1, 7, 4] jogos [6, 2, 3, 1, 6, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Treze tabela [6, 1, 3, 2, 6, 4] jogos [6, 1, 4, 1, 6, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Botafogo-PB tabela [6, 3, 2, 1, 7, 4] jogos [6, 2, 3, 1, 6, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Treze tabela [6, 1, 3, 2, 6, 4] jogos [6, 1, 4, 1, 6, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [31, 13, 12, 6, 41, 25] jogos [31, 12, 13, 6, 40, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Treze tabela [22, 12, 6, 4, 45, 13] jogos [22, 12, 7, 3, 45, 12] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1981

- tabela publicada x jogos — 3º Turno / -: Auto Esporte tabela [8, 5, 1, 2, 15, 13] jogos [8, 4, 1, 3, 15, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Nacional de Cabedelo tabela [8, 0, 1, 7, 10, 29] jogos [8, 1, 1, 6, 10, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Auto Esporte tabela [8, 5, 1, 2, 15, 13] jogos [8, 4, 1, 3, 15, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Nacional de Cabedelo tabela [8, 0, 1, 7, 10, 29] jogos [8, 1, 1, 6, 10, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [36, 13, 14, 9, 52, 44] jogos [36, 12, 14, 10, 52, 44] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Nacional de Cabedelo tabela [24, 1, 2, 21, 22, 94] jogos [24, 2, 2, 20, 22, 94] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1982

- tabela publicada x jogos — 1º Turno - Fase final / -: Botafogo-PB tabela [6, 2, 4, 0, 6, 3] jogos [6, 2, 4, 0, 6, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Treze tabela [6, 3, 1, 2, 12, 9] jogos [6, 3, 1, 2, 11, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Botafogo-PB tabela [6, 2, 4, 0, 6, 3] jogos [6, 2, 4, 0, 6, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Treze tabela [6, 3, 1, 2, 12, 9] jogos [6, 3, 1, 2, 11, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Fase final / -: Campinense tabela [6, 3, 3, 0, 13, 8] jogos [6, 3, 3, 0, 12, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Fase final / -: Treze tabela [6, 2, 3, 1, 10, 5] jogos [6, 2, 3, 1, 8, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Fase final / -: Campinense tabela [6, 3, 3, 0, 13, 8] jogos [6, 3, 3, 0, 12, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Fase final / -: Treze tabela [6, 2, 3, 1, 10, 5] jogos [6, 2, 3, 1, 8, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Fase final / -: Campinense tabela [6, 5, 1, 0, 16, 4] jogos [6, 5, 1, 0, 13, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Fase final / -: Treze tabela [6, 3, 1, 2, 10, 7] jogos [6, 3, 1, 2, 8, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Fase final / -: Nacional-PB tabela [6, 1, 2, 3, 7, 9] jogos [6, 1, 2, 3, 7, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Fase final / -: Campinense tabela [6, 5, 1, 0, 16, 4] jogos [6, 5, 1, 0, 13, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Fase final / -: Treze tabela [6, 3, 1, 2, 10, 7] jogos [6, 3, 1, 2, 8, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Fase final / -: Nacional-PB tabela [6, 1, 2, 3, 7, 9] jogos [6, 1, 2, 3, 7, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Treze tabela [48, 30, 13, 5, 105, 31] jogos [48, 30, 13, 5, 100, 28] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Campinense tabela [48, 27, 17, 4, 104, 33] jogos [48, 27, 17, 4, 100, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Nacional-PB tabela [46, 21, 10, 15, 80, 54] jogos [46, 21, 10, 15, 80, 53] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [40, 15, 15, 10, 47, 38] jogos [40, 15, 15, 10, 47, 37] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- campeão pela lista oficial, Treze; o 1º pela soma dos jogos da última fase é Campinense (desempate, jogo extra ou pontos tirados fora de campo)

### 1983

- tabela publicada x jogos — 1º Turno / -: Treze tabela [18, 15, 2, 1, 63, 10] jogos [17, 14, 2, 1, 58, 10] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 1º Turno / -: Campinense tabela [18, 14, 3, 1, 61, 15] jogos [19, 15, 3, 1, 66, 15] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — 1º Turno / -: Treze tabela [18, 15, 2, 1, 63, 10] jogos [17, 14, 2, 1, 58, 10] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 1º Turno / -: Campinense tabela [18, 14, 3, 1, 61, 15] jogos [19, 15, 3, 1, 66, 15] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — 1º Turno - Fase final / -: Treze tabela [8, 4, 2, 2, 13, 4] jogos [8, 4, 2, 2, 12, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Nacional-PB tabela [8, 1, 3, 4, 8, 13] jogos [8, 1, 3, 4, 8, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Treze tabela [8, 4, 2, 2, 13, 4] jogos [8, 4, 2, 2, 12, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Nacional-PB tabela [8, 1, 3, 4, 8, 13] jogos [8, 1, 3, 4, 8, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Treze tabela [18, 12, 5, 1, 41, 11] jogos [17, 11, 5, 1, 39, 10] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [18, 11, 4, 3, 31, 18] jogos [17, 11, 4, 2, 30, 16] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: Treze tabela [18, 12, 5, 1, 41, 11] jogos [17, 11, 5, 1, 39, 10] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [18, 11, 4, 3, 31, 18] jogos [17, 11, 4, 2, 30, 16] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Treze tabela [56, 39, 12, 5, 133, 32] jogos [55, 38, 12, 5, 127, 32] — a tabela conta 56 jogos e as fontes trazem 55
- tabela publicada x jogos — Fase final / -: Campinense tabela [56, 37, 10, 9, 136, 46] jogos [57, 38, 10, 9, 141, 46] — a tabela conta 56 jogos e as fontes trazem 57
- tabela publicada x jogos — Fase final / -: Nacional-PB tabela [52, 20, 16, 16, 68, 57] jogos [52, 20, 16, 16, 68, 56] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Treze 0-0 Campinense
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 1984

- tabela publicada x jogos — 2º Turno - Fase final / -: Botafogo-PB tabela [15, 9, 4, 2, 30, 7] jogos [9, 6, 3, 0, 25, 4] — a tabela conta 15 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno - Fase final / -: Treze tabela [15, 7, 6, 2, 26, 14] jogos [9, 5, 4, 0, 17, 3] — a tabela conta 15 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno - Fase final / -: Campinense tabela [15, 7, 5, 3, 26, 16] jogos [9, 4, 4, 1, 15, 8] — a tabela conta 15 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno - Fase final / -: Auto Esporte tabela [15, 7, 1, 7, 20, 18] jogos [9, 5, 1, 3, 13, 8] — a tabela conta 15 jogos e as fontes trazem 9
- tabela publicada x jogos — 3º Turno - Fase final / -: Campinense tabela [10, 6, 2, 2, 13, 7] jogos [41, 21, 8, 12, 61, 39] — a tabela conta 10 jogos e as fontes trazem 41
- tabela publicada x jogos — 3º Turno - Fase final / -: Treze tabela [10, 5, 4, 1, 25, 11] jogos [40, 21, 13, 6, 77, 33] — a tabela conta 10 jogos e as fontes trazem 40
- tabela publicada x jogos — 3º Turno - Fase final / -: Botafogo-PB tabela [10, 3, 4, 3, 16, 19] jogos [41, 24, 10, 7, 76, 31] — a tabela conta 10 jogos e as fontes trazem 41
- tabela publicada x jogos — 3º Turno - Fase final / -: Auto Esporte tabela [10, 2, 4, 4, 13, 15] jogos [34, 10, 11, 13, 40, 39] — a tabela conta 10 jogos e as fontes trazem 34
- tabela publicada x jogos — 3º Turno - Fase final / -: Santa Cruz-PB tabela [10, 2, 4, 4, 8, 14] jogos [34, 12, 8, 14, 37, 33] — a tabela conta 10 jogos e as fontes trazem 34
- tabela publicada x jogos — 3º Turno - Fase final / -: Nacional-PB tabela [10, 1, 4, 5, 11, 20] jogos [28, 9, 8, 11, 39, 39] — a tabela conta 10 jogos e as fontes trazem 28
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1986

- tabela publicada x jogos — 2º Turno / -: Treze tabela [9, 9, 0, 0, 19, 4] jogos [12, 11, 1, 0, 24, 7] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Santa Cruz-PB tabela [9, 4, 4, 1, 12, 9] jogos [12, 5, 4, 3, 18, 13] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Nacional-PB tabela [9, 4, 3, 2, 15, 11] jogos [12, 5, 4, 3, 21, 17] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Esporte de Patos tabela [9, 4, 3, 2, 12, 10] jogos [12, 5, 3, 4, 14, 15] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Campinense tabela [9, 4, 3, 2, 8, 6] jogos [12, 6, 3, 3, 14, 10] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Nacional de Cabedelo tabela [9, 3, 4, 2, 13, 8] jogos [11, 5, 4, 2, 20, 8] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [9, 2, 4, 3, 9, 13] jogos [12, 4, 4, 4, 16, 18] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [9, 1, 3, 5, 5, 8] jogos [12, 2, 3, 7, 10, 19] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Santos-PB tabela [9, 1, 0, 8, 4, 18] jogos [12, 1, 0, 11, 5, 25] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [9, 0, 2, 7, 6, 16] jogos [11, 1, 2, 8, 9, 19] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Treze tabela [9, 9, 0, 0, 19, 4] jogos [12, 11, 1, 0, 24, 7] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Santa Cruz-PB tabela [9, 4, 4, 1, 12, 9] jogos [12, 5, 4, 3, 18, 13] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Nacional-PB tabela [9, 4, 3, 2, 15, 11] jogos [12, 5, 4, 3, 21, 17] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Esporte de Patos tabela [9, 4, 3, 2, 12, 10] jogos [12, 5, 3, 4, 14, 15] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Campinense tabela [9, 4, 3, 2, 8, 6] jogos [12, 6, 3, 3, 14, 10] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Nacional de Cabedelo tabela [9, 3, 4, 2, 13, 8] jogos [11, 5, 4, 2, 20, 8] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [9, 2, 4, 3, 9, 13] jogos [12, 4, 4, 4, 16, 18] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [9, 1, 3, 5, 5, 8] jogos [12, 2, 3, 7, 10, 19] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Santos-PB tabela [9, 1, 0, 8, 4, 18] jogos [12, 1, 0, 11, 5, 25] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [9, 0, 2, 7, 6, 16] jogos [11, 1, 2, 8, 9, 19] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [20, 11, 5, 4, 28, 21] jogos [23, 13, 5, 5, 35, 26] — a tabela conta 20 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Treze tabela [20, 16, 1, 3, 34, 14] jogos [23, 18, 2, 3, 39, 17] — a tabela conta 20 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Campinense tabela [18, 8, 6, 4, 23, 15] jogos [21, 10, 6, 5, 29, 19] — a tabela conta 18 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Nacional-PB tabela [18, 6, 7, 5, 26, 23] jogos [21, 7, 8, 6, 32, 29] — a tabela conta 18 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Nacional de Cabedelo tabela [18, 6, 6, 6, 24, 15] jogos [20, 8, 6, 6, 31, 15] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Santa Cruz-PB tabela [18, 6, 6, 6, 24, 19] jogos [21, 7, 6, 8, 30, 23] — a tabela conta 18 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Esporte de Patos tabela [18, 5, 6, 7, 17, 26] jogos [21, 6, 6, 9, 19, 31] — a tabela conta 18 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [18, 4, 6, 8, 19, 26] jogos [21, 5, 6, 10, 24, 37] — a tabela conta 18 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Guarabira EC tabela [18, 3, 6, 9, 18, 28] jogos [20, 4, 6, 10, 21, 31] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Santos-PB tabela [18, 2, 1, 15, 9, 35] jogos [21, 2, 1, 18, 10, 42] — a tabela conta 18 jogos e as fontes trazem 21
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- 31 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 1987

- tabela publicada x jogos — 1º Turno / -: Santa Cruz-PB tabela [9, 3, 3, 3, 12, 9] jogos [9, 3, 4, 2, 12, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Santa Cruz-PB tabela [9, 4, 3, 2, 11, 5] jogos [9, 4, 3, 2, 10, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Nacional-PB tabela [9, 4, 1, 4, 19, 18] jogos [9, 4, 1, 4, 18, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Esporte de Patos tabela [9, 2, 1, 6, 12, 21] jogos [9, 2, 1, 6, 12, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Nacional de Cabedelo tabela [9, 0, 2, 7, 5, 21] jogos [9, 0, 2, 7, 5, 20] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1988

- tabela publicada x jogos — 1º Turno / -: Treze tabela [8, 6, 2, 0, 15, 5] jogos [9, 6, 3, 0, 15, 5] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Campinense tabela [8, 4, 3, 1, 12, 5] jogos [9, 4, 4, 1, 12, 5] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Treze tabela [8, 6, 2, 0, 15, 5] jogos [9, 6, 3, 0, 15, 5] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Campinense tabela [8, 4, 3, 1, 12, 5] jogos [9, 4, 4, 1, 12, 5] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / Grupo A: Auto Esporte tabela [6, 3, 2, 1, 5, 2] jogos [5, 2, 2, 1, 5, 2] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo A: Santos-PB tabela [6, 0, 0, 6, 1, 14] jogos [5, 0, 0, 5, 1, 14] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo A: Auto Esporte tabela [6, 3, 2, 1, 5, 2] jogos [5, 2, 2, 1, 5, 2] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo A: Santos-PB tabela [6, 0, 0, 6, 1, 14] jogos [5, 0, 0, 5, 1, 14] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo B: Campinense tabela [6, 2, 3, 1, 8, 5] jogos [6, 2, 3, 1, 8, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo B: Campinense tabela [6, 2, 3, 1, 8, 5] jogos [6, 2, 3, 1, 8, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Treze tabela [35, 18, 11, 6, 55, 31] jogos [36, 18, 12, 6, 55, 31] — a tabela conta 35 jogos e as fontes trazem 36
- tabela publicada x jogos — Fase final / -: Campinense tabela [31, 15, 9, 7, 45, 28] jogos [32, 15, 10, 7, 45, 27] — a tabela conta 31 jogos e as fontes trazem 32
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [31, 10, 7, 14, 30, 38] jogos [30, 9, 7, 14, 30, 38] — a tabela conta 31 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Santos-PB tabela [14, 2, 0, 12, 6, 29] jogos [13, 2, 0, 11, 6, 29] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Guarabira EC tabela [13, 0, 2, 11, 7, 36] jogos [14, 0, 2, 12, 7, 36] — a tabela conta 13 jogos e as fontes trazem 14
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Treze 2-2 Botafogo-PB

### 1989

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- vice pela Wikipédia: Botafogo-PB (Wikipédia e a tabela da fase final da página (Botafogo, 2º); a classificação geral da página e o 2º da tabela calculada dão o Nacional de Patos; o Futebol Nacional não dá vice)

### 1990

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1991

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)

### 1992

- tabela publicada x jogos — 2º Turno - Segunda fase / -: Auto Esporte tabela [11, 5, 4, 2, 12, 8] jogos [10, 4, 4, 2, 11, 8] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Santa Cruz-PB tabela [11, 3, 4, 4, 11, 26] jogos [12, 3, 4, 5, 13, 29] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Esporte de Patos tabela [11, 1, 3, 7, 11, 14] jogos [10, 1, 3, 6, 11, 13] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Santos-PB tabela [11, 0, 1, 10, 7, 50] jogos [10, 0, 1, 9, 5, 47] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Auto Esporte tabela [11, 5, 4, 2, 12, 8] jogos [10, 4, 4, 2, 11, 8] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Santa Cruz-PB tabela [11, 3, 4, 4, 11, 26] jogos [12, 3, 4, 5, 13, 29] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Esporte de Patos tabela [11, 1, 3, 7, 11, 14] jogos [10, 1, 3, 6, 11, 13] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Santos-PB tabela [11, 0, 1, 10, 7, 50] jogos [10, 0, 1, 9, 5, 47] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [47, 29, 11, 7, 70, 33] jogos [47, 28, 12, 7, 69, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Treze tabela [47, 29, 14, 4, 74, 23] jogos [49, 30, 15, 4, 76, 24] — a tabela conta 47 jogos e as fontes trazem 49
- tabela publicada x jogos — Fase final / -: Nacional-PB tabela [44, 27, 8, 9, 86, 38] jogos [45, 27, 8, 10, 87, 40] — a tabela conta 44 jogos e as fontes trazem 45
- tabela publicada x jogos — Fase final / -: Esporte de Patos tabela [44, 18, 12, 14, 65, 47] jogos [43, 18, 12, 13, 65, 46] — a tabela conta 44 jogos e as fontes trazem 43
- tabela publicada x jogos — Fase final / -: Santa Cruz-PB tabela [44, 9, 9, 26, 37, 98] jogos [45, 9, 9, 27, 39, 101] — a tabela conta 44 jogos e as fontes trazem 45
- tabela publicada x jogos — Fase final / -: Santos-PB tabela [44, 4, 9, 31, 27, 108] jogos [43, 4, 9, 30, 25, 105] — a tabela conta 44 jogos e as fontes trazem 43
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Treze 0-0 Auto Esporte
- campeão pela lista oficial, Auto Esporte; o 1º pela soma dos jogos da última fase é Treze (desempate, jogo extra ou pontos tirados fora de campo)

### 1993

- tabela publicada x jogos — 3º Turno - Segunda fase / -: Auto Esporte tabela [46, 25, 14, 7, 69, 37] jogos [55, 28, 17, 10, 83, 51] — a tabela conta 46 jogos e as fontes trazem 55
- tabela publicada x jogos — 3º Turno - Segunda fase / -: Treze tabela [46, 22, 18, 6, 70, 30] jogos [55, 23, 20, 12, 80, 47] — a tabela conta 46 jogos e as fontes trazem 55
- tabela publicada x jogos — 3º Turno - Segunda fase / -: Botafogo-PB tabela [46, 23, 11, 12, 82, 40] jogos [55, 25, 17, 13, 90, 48] — a tabela conta 46 jogos e as fontes trazem 55
- tabela publicada x jogos — 3º Turno - Segunda fase / -: Campinense tabela [46, 21, 13, 12, 59, 39] jogos [55, 26, 16, 13, 74, 47] — a tabela conta 46 jogos e as fontes trazem 55
- tabela publicada x jogos — Fase final / -: Campinense tabela [52, 24, 16, 12, 69, 44] jogos [55, 26, 16, 13, 74, 47] — a tabela conta 52 jogos e as fontes trazem 55
- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [52, 24, 16, 12, 88, 45] jogos [55, 25, 17, 13, 90, 48] — a tabela conta 52 jogos e as fontes trazem 55
- tabela publicada x jogos — Fase final / -: Auto Esporte tabela [52, 27, 16, 9, 78, 46] jogos [55, 28, 17, 10, 83, 51] — a tabela conta 52 jogos e as fontes trazem 55
- tabela publicada x jogos — Fase final / -: Treze tabela [52, 22, 20, 10, 76, 42] jogos [55, 23, 20, 12, 80, 47] — a tabela conta 52 jogos e as fontes trazem 55
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atalaia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socremo
- Atalaia — clube que o ogol não tem; entra só pela RSSSF
- Socremo — clube que o ogol não tem; entra só pela RSSSF
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Botafogo-PB 1-1 Auto Esporte

### 1994

- tabela publicada x jogos — 2º Turno / Grupo A: Auto Esporte tabela [12, 3, 6, 3, 8, 9] jogos [18, 4, 10, 4, 12, 13] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo A: Vila Branca tabela [12, 2, 5, 5, 9, 14] jogos [18, 4, 9, 5, 14, 16] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo B: Treze tabela [12, 3, 5, 4, 11, 15] jogos [18, 3, 9, 6, 15, 22] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo B: Guarabira EC tabela [12, 1, 3, 8, 13, 26] jogos [18, 3, 5, 10, 20, 33] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo A: Auto Esporte tabela [12, 3, 6, 3, 8, 9] jogos [18, 4, 10, 4, 12, 13] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo A: Vila Branca tabela [12, 2, 5, 5, 9, 14] jogos [18, 4, 9, 5, 14, 16] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo B: Treze tabela [12, 3, 5, 4, 11, 15] jogos [18, 3, 9, 6, 15, 22] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / Grupo B: Guarabira EC tabela [12, 1, 3, 8, 13, 26] jogos [18, 3, 5, 10, 20, 33] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno - Final / -: Botafogo-PB tabela [24, 13, 6, 5, 35, 18] jogos [30, 17, 7, 6, 44, 24] — a tabela conta 24 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno - Final / -: Atlético-PB tabela [24, 10, 8, 6, 20, 14] jogos [27, 12, 9, 6, 24, 16] — a tabela conta 24 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno - Final / -: Campinense tabela [24, 7, 13, 4, 25, 18] jogos [25, 7, 13, 5, 26, 20] — a tabela conta 24 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno - Final / -: Sousa tabela [24, 9, 8, 7, 24, 25] jogos [25, 9, 8, 8, 25, 29] — a tabela conta 24 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno - Final / -: Nacional-PB tabela [24, 9, 7, 8, 24, 21] jogos [25, 9, 7, 9, 24, 22] — a tabela conta 24 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno - Final / -: Sociedade tabela [24, 9, 6, 9, 30, 31] jogos [25, 9, 6, 10, 32, 34] — a tabela conta 24 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno - Final / -: Socremo tabela [24, 9, 6, 9, 26, 31] jogos [27, 10, 6, 11, 30, 34] — a tabela conta 24 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno / -: Vila Branca tabela [6, 2, 4, 0, 5, 2] jogos [18, 4, 9, 5, 14, 16] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [6, 2, 2, 2, 7, 7] jogos [18, 3, 5, 10, 20, 33] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [6, 1, 4, 1, 4, 4] jogos [18, 4, 10, 4, 12, 13] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Treze tabela [6, 0, 4, 2, 4, 7] jogos [18, 3, 9, 6, 15, 22] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Vila Branca tabela [6, 2, 4, 0, 5, 2] jogos [18, 4, 9, 5, 14, 16] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [6, 2, 2, 2, 7, 7] jogos [18, 3, 5, 10, 20, 33] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [6, 1, 4, 1, 4, 4] jogos [18, 4, 10, 4, 12, 13] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Treze tabela [6, 0, 4, 2, 4, 7] jogos [18, 3, 9, 6, 15, 22] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 3º Turno - Final / -: Sousa tabela [6, 4, 2, 0, 11, 4] jogos [8, 5, 2, 1, 13, 6] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno - Final / -: Nacional-PB tabela [6, 1, 1, 4, 6, 11] jogos [8, 2, 1, 5, 8, 13] — a tabela conta 6 jogos e as fontes trazem 8
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sociedade
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socremo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Branca
- Sociedade — clube que o ogol não tem; entra só pela RSSSF
- Socremo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socremo)
- Vila Branca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Branca)
- vice pela Wikipédia: Atlético-PB (Wikipédia e a classificação final da página (Atlético, "Final stage runners-up"); o 2º da tabela é o Botafogo)

### 1995

- tabela publicada x jogos — 2º Turno - Fase final / -: Santa Cruz-PB tabela [6, 5, 1, 0, 16, 2] jogos [12, 10, 1, 1, 26, 4] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Fase final / -: Botafogo-PB tabela [6, 2, 0, 4, 10, 11] jogos [12, 4, 1, 7, 14, 17] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Fase final / -: Esporte de Patos tabela [6, 1, 0, 5, 8, 16] jogos [12, 2, 0, 10, 12, 25] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [20, 12, 2, 6, 35, 21] jogos [32, 15, 6, 11, 53, 38] — a tabela conta 20 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno / -: Santa Cruz-PB tabela [20, 11, 4, 5, 40, 19] jogos [32, 17, 10, 5, 60, 23] — a tabela conta 20 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno / -: Esporte de Patos tabela [20, 9, 10, 1, 34, 19] jogos [32, 11, 13, 8, 44, 43] — a tabela conta 20 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno / -: Sousa tabela [20, 11, 3, 6, 44, 24] jogos [26, 13, 5, 8, 55, 33] — a tabela conta 20 jogos e as fontes trazem 26
- tabela publicada x jogos — 2º Turno / -: Nacional-PB tabela [20, 9, 7, 4, 26, 17] jogos [26, 12, 8, 6, 32, 28] — a tabela conta 20 jogos e as fontes trazem 26
- tabela publicada x jogos — 2º Turno - Fase final / -: Santa Cruz-PB tabela [6, 5, 0, 1, 10, 2] jogos [12, 10, 1, 1, 26, 4] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Fase final / -: Botafogo-PB tabela [6, 2, 1, 3, 4, 6] jogos [12, 4, 1, 7, 14, 17] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Fase final / -: Esporte de Patos tabela [6, 1, 0, 5, 4, 9] jogos [12, 2, 0, 10, 12, 25] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Final / -: Santa Cruz-PB tabela [26, 16, 4, 6, 50, 21] jogos [38, 22, 10, 6, 70, 25] — a tabela conta 26 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno - Final / -: Sousa tabela [26, 14, 4, 8, 49, 30] jogos [32, 16, 6, 10, 60, 39] — a tabela conta 26 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Final / -: Botafogo-PB tabela [26, 14, 3, 9, 39, 27] jogos [38, 17, 7, 14, 57, 44] — a tabela conta 26 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno - Final / -: Esporte de Patos tabela [26, 10, 10, 6, 38, 28] jogos [38, 12, 13, 13, 48, 52] — a tabela conta 26 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno - Final / -: Nacional-PB tabela [20, 9, 7, 4, 26, 17] jogos [26, 12, 8, 6, 32, 28] — a tabela conta 20 jogos e as fontes trazem 26
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mil Réis
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sociedade
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socremo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Branca
- Mil Réis — clube que o ogol não tem; entra só pela RSSSF
- Sociedade — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sociedade)
- Socremo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socremo)
- Vila Branca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Branca)
- vice pela Wikipédia: Sousa (Wikipédia e Futebol Nacional (Sousa); o 2º da tabela é o Botafogo)

### 1996

- tabela publicada x jogos — 1º Turno / -: Conceição tabela [12, 5, 5, 2, 14, 11] jogos [10, 3, 5, 2, 13, 11] — a tabela conta 12 jogos e as fontes trazem 10
- tabela publicada x jogos — 1º Turno / -: Auto Esporte tabela [12, 2, 2, 8, 12, 28] jogos [11, 2, 2, 7, 12, 27] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Guarabira EC tabela [12, 1, 1, 10, 3, 18] jogos [11, 1, 1, 9, 3, 18] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Conceição tabela [24, 11, 7, 6, 32, 24] jogos [22, 9, 7, 6, 31, 24] — a tabela conta 24 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [24, 7, 4, 13, 28, 49] jogos [23, 7, 4, 12, 28, 48] — a tabela conta 24 jogos e as fontes trazem 23
- tabela publicada x jogos — 2º Turno / -: Atlético-PB tabela [24, 6, 6, 12, 48, 22] jogos [24, 6, 6, 12, 18, 32] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [24, 3, 4, 17, 12, 41] jogos [23, 3, 4, 16, 12, 41] — a tabela conta 24 jogos e as fontes trazem 23
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atalaia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Conceição
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ouro Velho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): SOCREMO
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Branca
- Atalaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atalaia)
- Conceição — clube que o ogol não tem; entra só pela RSSSF
- Ouro Velho — clube que o ogol não tem; entra só pela RSSSF
- SOCREMO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socremo)
- Vila Branca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Branca)
- vice pela Wikipédia: Botafogo-PB (Wikipédia e a tabela da fase final da página, com o ponto de bônus (Botafogo); o 2º da tabela é o Sousa)

### 1997

- tabela publicada x jogos — Combined first and second stage table / -: Santa Cruz-PB tabela [16, 11, 3, 2, 26, 10] jogos [22, 13, 5, 4, 33, 16] — a tabela conta 16 jogos e as fontes trazem 22
- tabela publicada x jogos — Combined first and second stage table / -: Botafogo-PB tabela [16, 10, 3, 3, 30, 13] jogos [22, 14, 3, 5, 37, 18] — a tabela conta 16 jogos e as fontes trazem 22
- tabela publicada x jogos — Combined first and second stage table / -: Treze tabela [16, 6, 7, 3, 24, 15] jogos [24, 8, 9, 7, 31, 22] — a tabela conta 16 jogos e as fontes trazem 24
- tabela publicada x jogos — Combined first and second stage table / -: Auto Esporte tabela [16, 7, 4, 5, 23, 13] jogos [18, 7, 4, 7, 24, 16] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Combined first and second stage table / -: Vila Branca tabela [16, 5, 8, 3, 16, 14] jogos [18, 6, 8, 4, 18, 17] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Combined first and second stage table / -: Atlético-PB tabela [16, 7, 5, 4, 21, 12] jogos [26, 13, 6, 7, 33, 21] — a tabela conta 16 jogos e as fontes trazem 26
- tabela publicada x jogos — Combined first and second stage table / -: Confiança-PB tabela [16, 7, 4, 5, 16, 17] jogos [22, 10, 5, 7, 23, 21] — a tabela conta 16 jogos e as fontes trazem 22
- tabela publicada x jogos — Combined first and second stage table / -: Sousa tabela [16, 5, 7, 4, 18, 18] jogos [22, 8, 8, 6, 31, 28] — a tabela conta 16 jogos e as fontes trazem 22
- tabela publicada x jogos — Combined first and second stage table / -: Esporte de Patos tabela [16, 4, 10, 2, 16, 10] jogos [18, 4, 11, 3, 17, 14] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Combined first and second stage table / -: Socremo tabela [16, 4, 5, 7, 19, 26] jogos [18, 5, 5, 8, 20, 27] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Combined first and second stage table / -: Nacional-PB tabela [16, 2, 8, 6, 12, 19] jogos [18, 2, 9, 7, 15, 25] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Combined first and second stage table / -: Atalaia tabela [16, 3, 6, 7, 12, 15] jogos [20, 4, 7, 9, 16, 22] — a tabela conta 16 jogos e as fontes trazem 20
- tabela publicada x jogos — Combined first and second stage table / -: Nacional de Cabedelo tabela [16, 1, 5, 10, 10, 24] jogos [16, 1, 5, 10, 10, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Confiança-PB tabela [30, 14, 9, 7, 38, 33] jogos [36, 17, 10, 9, 45, 37] — a tabela conta 30 jogos e as fontes trazem 36
- tabela publicada x jogos — Primeira fase / -: Botafogo-PB tabela [30, 16, 8, 6, 47, 23] jogos [36, 20, 8, 8, 54, 28] — a tabela conta 30 jogos e as fontes trazem 36
- tabela publicada x jogos — Primeira fase / -: Atlético-PB tabela [30, 13, 9, 8, 43, 31] jogos [40, 19, 10, 11, 55, 40] — a tabela conta 30 jogos e as fontes trazem 40
- tabela publicada x jogos — Primeira fase / -: Treze tabela [30, 13, 9, 8, 44, 35] jogos [38, 15, 11, 12, 51, 42] — a tabela conta 30 jogos e as fontes trazem 38
- tabela publicada x jogos — Primeira fase / -: Vila Branca tabela [30, 11, 9, 10, 30, 31] jogos [32, 12, 9, 11, 32, 34] — a tabela conta 30 jogos e as fontes trazem 32
- tabela publicada x jogos — Primeira fase / -: Sousa tabela [30, 11, 10, 11, 39, 41] jogos [36, 12, 11, 13, 52, 51] — a tabela conta 30 jogos e as fontes trazem 36
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-PB tabela [30, 14, 7, 9, 45, 33] jogos [36, 16, 9, 11, 52, 39] — a tabela conta 30 jogos e as fontes trazem 36
- tabela publicada x jogos — Primeira fase / -: Auto Esporte tabela [30, 10, 8, 12, 42, 39] jogos [32, 10, 8, 14, 43, 42] — a tabela conta 30 jogos e as fontes trazem 32
- tabela publicada x jogos — Primeira fase / -: Esporte de Patos tabela [16, 4, 10, 2, 16, 10] jogos [18, 4, 11, 3, 17, 14] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Socremo tabela [16, 4, 5, 7, 19, 26] jogos [18, 5, 5, 8, 20, 27] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Nacional-PB tabela [16, 2, 8, 6, 12, 19] jogos [18, 2, 9, 7, 15, 25] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Atalaia tabela [16, 3, 6, 7, 12, 15] jogos [20, 4, 7, 9, 16, 22] — a tabela conta 16 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Nacional de Cabedelo tabela [16, 1, 5, 10, 10, 24] jogos [16, 1, 5, 10, 10, 25] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Sousa 1-2 Esporte (1997-03-30) [match abandoned at 61' due to heavy rains. Annulled and rescheduled to Apr 3]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atalaia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Conceição
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socremo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Branca
- Atalaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atalaia)
- Conceição — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Conceição)
- Santos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos-PB)
- Socremo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socremo)
- Vila Branca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Branca)

### 1998

- tabela publicada x jogos — Primeira fase / -: Botafogo-PB tabela [11, 7, 3, 1, 23, 8] jogos [10, 6, 3, 1, 22, 8] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / -: Confiança-PB tabela [11, 1, 2, 8, 8, 24] jogos [10, 1, 2, 7, 8, 23] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Botafogo-PB tabela [11, 9, 0, 2, 26, 8] jogos [11, 9, 0, 2, 27, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Campinense tabela [11, 6, 3, 2, 16, 8] jogos [11, 6, 3, 2, 20, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Treze tabela [11, 6, 2, 3, 17, 9] jogos [11, 6, 2, 3, 20, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Sousa tabela [11, 6, 1, 4, 15, 12] jogos [11, 6, 1, 4, 17, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Confiança-PB tabela [11, 5, 1, 5, 17, 12] jogos [11, 5, 1, 5, 17, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Atlético-PB tabela [11, 4, 3, 4, 6, 9] jogos [11, 4, 3, 4, 7, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Esporte de Patos tabela [11, 4, 2, 5, 5, 12] jogos [11, 4, 2, 5, 6, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Atalaia tabela [11, 3, 4, 4, 5, 16] jogos [11, 3, 4, 4, 7, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-PB tabela [11, 2, 5, 4, 10, 13] jogos [11, 2, 5, 4, 8, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Auto Esporte tabela [11, 2, 3, 6, 11, 16] jogos [11, 2, 3, 6, 11, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Nacional-PB tabela [11, 2, 3, 6, 11, 17] jogos [11, 2, 3, 6, 11, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Vila Branca tabela [11, 2, 3, 6, 9, 16] jogos [11, 2, 3, 6, 10, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Terceira fase / -: Botafogo-PB tabela [11, 8, 2, 1, 25, 6] jogos [15, 12, 2, 1, 32, 6] — a tabela conta 11 jogos e as fontes trazem 15
- tabela publicada x jogos — Terceira fase / -: Campinense tabela [11, 8, 1, 2, 23, 8] jogos [15, 9, 2, 4, 29, 15] — a tabela conta 11 jogos e as fontes trazem 15
- tabela publicada x jogos — Terceira fase / -: Atlético-PB tabela [11, 6, 1, 4, 15, 13] jogos [13, 7, 1, 5, 19, 18] — a tabela conta 11 jogos e as fontes trazem 13
- tabela publicada x jogos — Terceira fase / -: Sousa tabela [11, 5, 3, 3, 21, 19] jogos [13, 5, 3, 5, 21, 23] — a tabela conta 11 jogos e as fontes trazem 13
- tabela publicada x jogos — Terceira fase / -: Auto Esporte tabela [11, 4, 2, 5, 25, 26] jogos [11, 4, 1, 6, 24, 26] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Botafogo-PB tabela [45, 32, 7, 6, 97, 34] jogos [44, 32, 6, 6, 96, 33] — a tabela conta 45 jogos e as fontes trazem 44
- tabela publicada x jogos — Primeira fase / -: Auto Esporte tabela [35, 12, 7, 16, 54, 58] jogos [35, 12, 6, 17, 53, 58] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Confiança-PB tabela [33, 10, 5, 18, 38, 58] jogos [32, 10, 5, 17, 38, 57] — a tabela conta 33 jogos e as fontes trazem 32
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atalaia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Branca
- Atalaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atalaia)
- Vila Branca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Branca)

### 1999

- tabela publicada x jogos — 2º Turno / -: Serrano-PB tabela [9, 4, 1, 4, 12, 9] jogos [9, 4, 1, 4, 11, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [9, 4, 0, 5, 16, 17] jogos [9, 4, 0, 5, 16, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Confiança-PB tabela [9, 1, 1, 7, 7, 20] jogos [9, 1, 1, 7, 8, 19] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atalaia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Perilima
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sociedade
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socremo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Branca
- Atalaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atalaia)
- Perilima — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Perilima)
- Sociedade — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sociedade)
- Socremo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socremo)
- Vila Branca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Branca)

### 2000

- tabela publicada x jogos — Primeira fase / -: Treze tabela [9, 7, 0, 2, 25, 7] jogos [9, 7, 2, 0, 25, 7] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socremo
- Socremo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socremo)

### 2001

- tabela publicada x jogos — 1º Turno / -: Botafogo-PB tabela [9, 6, 1, 2, 21, 7] jogos [9, 6, 1, 2, 21, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Auto Esporte tabela [9, 4, 2, 3, 11, 10] jogos [9, 4, 2, 3, 10, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Guarabira EC tabela [9, 4, 2, 3, 11, 10] jogos [9, 4, 2, 3, 11, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Botafogo-PB tabela [9, 6, 1, 2, 21, 7] jogos [9, 6, 1, 2, 21, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Auto Esporte tabela [9, 4, 2, 3, 11, 10] jogos [9, 4, 2, 3, 10, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Guarabira EC tabela [9, 4, 2, 3, 11, 10] jogos [9, 4, 2, 3, 11, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Botafogo-PB tabela [8, 5, 1, 2, 17, 13] jogos [24, 12, 3, 9, 47, 36] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno / -: Campinense tabela [8, 4, 4, 0, 9, 3] jogos [22, 9, 9, 4, 36, 26] — a tabela conta 8 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Atlético-PB tabela [8, 5, 0, 3, 16, 9] jogos [22, 11, 3, 8, 38, 28] — a tabela conta 8 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Treze tabela [8, 4, 3, 1, 13, 7] jogos [26, 18, 4, 4, 45, 20] — a tabela conta 8 jogos e as fontes trazem 26
- tabela publicada x jogos — 2º Turno / -: Serrano-PB tabela [8, 4, 1, 3, 12, 9] jogos [18, 5, 3, 10, 19, 30] — a tabela conta 8 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Sousa tabela [8, 2, 4, 2, 10, 11] jogos [18, 5, 6, 7, 25, 25] — a tabela conta 8 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Guarabira EC tabela [8, 2, 2, 4, 11, 14] jogos [18, 6, 4, 8, 23, 30] — a tabela conta 8 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Auto Esporte tabela [8, 2, 2, 4, 13, 19] jogos [20, 7, 4, 9, 28, 36] — a tabela conta 8 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno / -: Nacional-PB tabela [8, 1, 3, 4, 8, 15] jogos [18, 5, 5, 8, 18, 26] — a tabela conta 8 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Santa Cruz-PB tabela [8, 1, 0, 7, 7, 17] jogos [18, 1, 5, 12, 17, 39] — a tabela conta 8 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Nacional-PB tabela [9, 1, 4, 4, 9, 16] jogos [9, 1, 4, 4, 10, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- campeão pela lista oficial, Treze; o 1º pela soma dos jogos da última fase é Atlético-PB (desempate, jogo extra ou pontos tirados fora de campo)

### 2002

- tabela publicada x jogos — Fase classificatória / Grupo A: Santa Cruz-PB tabela [6, 2, 2, 2, 6, 8] jogos [7, 2, 3, 2, 6, 8] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase classificatória / Grupo A: Auto Esporte tabela [6, 2, 1, 3, 8, 7] jogos [7, 2, 2, 3, 8, 7] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase classificatória / Grupo B: Perilima tabela [8, 2, 2, 4, 12, 15] jogos [8, 2, 2, 4, 13, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): dns Atlético
- dns Atlético — casado pelo nome com o clube do calendário do ogol deste ano (Atlético-PB)
- placar diferente no ogol — Vila Branca x Sousa (2002-05-02): RSSSF 2-2, ogol 2-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Santa Cruz-PB x Auto Esporte, ogol 2002-04-24); fica a do ogol
- só na RSSSF (não achado no ogol): Santa Cruz-PB 0-0 Auto Esporte (2002-03-31)
- W.O. do ogol sem vencedor que a tabela publicada decida, fica de fora: Atlético-PB x Campinense (2002-05-30)

### 2003

- placar diferente no ogol — Atlético-PB x Sousa (2003-05-14): RSSSF 1-1, ogol 0-0; fica o da RSSSF

### 2004

- tabela publicada x jogos — Primeira fase / -: Botafogo-PB tabela [22, 10, 5, 7, 37, 24] jogos [22, 11, 4, 7, 42, 24] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Atlético-PB tabela [18, 7, 4, 7, 31, 33] jogos [18, 7, 3, 8, 31, 38] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Sousa tabela [18, 7, 2, 9, 27, 37] jogos [18, 7, 2, 9, 30, 37] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Miramar-PB tabela [16, 2, 1, 13, 15, 45] jogos [16, 2, 1, 13, 15, 48] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos (ex.: Botafogo-PB x Treze, ogol 2004-03-28); fica a do ogol

### 2005

- tabela publicada x jogos — Fase final / -: Botafogo-PB tabela [14, 9, 3, 2, 38, 15] jogos [20, 10, 4, 6, 42, 24] — a tabela conta 14 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Treze tabela [14, 8, 3, 3, 32, 16] jogos [22, 14, 4, 4, 49, 22] — a tabela conta 14 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Campinense tabela [14, 7, 3, 4, 30, 16] jogos [18, 8, 4, 6, 32, 22] — a tabela conta 14 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Atlético-PB tabela [14, 6, 1, 7, 24, 20] jogos [16, 7, 1, 8, 27, 23] — a tabela conta 14 jogos e as fontes trazem 16

### 2006

- tabela publicada x jogos — 1º Turno / -: Campinense tabela [8, 5, 2, 1, 13, 10] jogos [8, 5, 2, 1, 14, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Campinense tabela [20, 9, 4, 7, 27, 28] jogos [20, 9, 4, 7, 28, 28] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Treze

### 2007

- tabela publicada x jogos — 1º Turno / -: Desportiva Guarabira tabela [9, 2, 1, 6, 10, 22] jogos [9, 2, 1, 6, 8, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Desportiva Guarabira tabela [9, 2, 1, 6, 10, 22] jogos [9, 2, 1, 6, 8, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Desportiva Guarabira tabela [18, 6, 3, 9, 29, 37] jogos [18, 6, 3, 9, 27, 37] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias) em 5 jogos (ex.: Botafogo-PB x Esporte de Patos, ogol 2007-02-18); fica a do ogol

### 2008

- tabela publicada x jogos — 1º Turno / -: Campinense tabela [9, 5, 2, 2, 15, 12] jogos [9, 5, 2, 2, 16, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Atlético-PB tabela [9, 0, 1, 8, 5, 13] jogos [9, 0, 1, 8, 5, 15] — placar diverge entre RSSSF e ogol em Esporte de Patos x Atlético-PB (1-0 x 3-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 1º Turno / -: Campinense tabela [9, 5, 2, 2, 15, 12] jogos [9, 5, 2, 2, 16, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Atlético-PB tabela [9, 0, 1, 8, 5, 13] jogos [9, 0, 1, 8, 5, 15] — placar diverge entre RSSSF e ogol em Esporte de Patos x Atlético-PB (1-0 x 3-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Treze tabela [23, 10, 4, 9, 40, 40] jogos [24, 10, 4, 10, 40, 43] — a tabela conta 23 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Atlético-PB tabela [18, 2, 3, 13, 16, 29] jogos [18, 2, 3, 13, 16, 31] — placar diverge entre RSSSF e ogol em Esporte de Patos x Atlético-PB (1-0 x 3-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- mando invertido no ogol — RSSSF Nacional-PB 2-0 Cruzeiro-PB, ogol Cruzeiro-PB 0-2 Nacional-PB (2008-01-20); fica a RSSSF
- placar diferente no ogol — Esporte de Patos x Atlético-PB (2008-01-20): RSSSF 1-0, ogol 3-2; fica o da RSSSF
- placar diferente no ogol — Atlético-PB x Sousa (2008-02-10): RSSSF 1-2, ogol 1-3; fica o da RSSSF

### 2009

- sem ocorrências

### 2010

- sem ocorrências

### 2011

- tabela publicada x jogos — Primeira fase / -: Botafogo-PB tabela [18, 9, 4, 5, 30, 20] jogos [18, 9, 4, 5, 31, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Desportiva Guarabira tabela [18, 2, 6, 10, 21, 31] jogos [18, 2, 6, 10, 21, 32] — placar diverge entre RSSSF e ogol em Desportiva Guarabira x Miramar-PB (2-0 x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar corrigido pelo ogol — Treze x Miramar-PB (2011-03-16): RSSSF 3-0, ogol 4-0; fica o do ogol, que fecha com a tabela publicada
- placar diferente no ogol — Desportiva Guarabira x Miramar-PB (2011-05-01): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Treze

### 2012

- mando invertido no ogol — RSSSF Flamengo-PB 1-1 CSP, ogol CSP 1-1 Flamengo-PB (2012-02-27); fica a RSSSF

### 2013

- data diferente entre RSSSF e ogol (mais de 3 dias) em 3 jogos (ex.: Treze x Sousa, ogol 2013-03-31); fica a do ogol

### 2014

- placar diferente no ogol — Campinense x Sousa (2014-02-20): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Auto Esporte x CSP, ogol 2014-01-25); fica a do ogol

### 2015

- sem ocorrências

### 2016

- data diferente entre RSSSF e ogol (mais de 3 dias) em 6 jogos (ex.: Campinense x Botafogo-PB, ogol 2016-02-10); fica a do ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Campinense

### 2017

- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Internacional-PB x Treze, ogol 2017-04-10); fica a do ogol

### 2018

- jogo do ogol ignorado — o ogol traz Desportiva Guarabira x Campinense de 04/02 duas vezes (0-3 e 0-2); a RSSSF e o Futebol Nacional dão 0-2 (o jogo 5879385 fica)
- só na RSSSF (não achado no ogol): Campinense 3-0 Desportiva Guarabira (2018-01-09)

### 2019

- sem ocorrências

### 2020

- tabela publicada x jogos — Fase final / -: Campinense tabela [14, 7, 3, 4, 19, 11] jogos [14, 6, 4, 4, 19, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Sousa tabela [12, 4, 4, 4, 14, 14] jogos [12, 4, 5, 3, 14, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 2021

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): SP Crystal
- SP Crystal — clube que o ogol não tem; entra só pela RSSSF
- jogo só no ogol, incluído em FIRST STAGE:: Campinense 1-0 Treze (2021-05-23)
- jogo só no ogol, incluído em FIRST STAGE:: Sousa 1-0 Nacional-PB (2021-05-23)
- jogo só no ogol, incluído em FIRST STAGE:: Perilima 0-0 São Paulo Crystal (2021-05-23)
- jogo só no ogol, incluído em FIRST STAGE:: Botafogo-PB 5-0 Atlético-PB (2021-05-23)
- jogo só no ogol, incluído em FIRST STAGE:: Treze 0-0 São Paulo Crystal (2021-05-28)
- jogo só no ogol, incluído em FIRST STAGE:: Campinense 0-0 Atlético-PB (2021-05-29)
- jogo só no ogol, incluído em Semifinal: Sousa 1-0 São Paulo Crystal (2021-06-01)
- jogo só no ogol, incluído em Semifinal: Botafogo-PB 0-0 Campinense (2021-06-03)
- jogo só no ogol, incluído em Final: Campinense 1-0 Sousa (2021-06-17)
- jogo só no ogol, incluído em Final: Sousa 0-0 Campinense (2021-06-20)

### 2022

- tabela publicada x jogos — Primeira fase / Grupo B: Campinense tabela [8, 7, 1, 0, 21, 4] jogos [8, 7, 1, 0, 18, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Nacional-PB tabela [8, 4, 1, 3, 20, 15] jogos [8, 4, 1, 3, 20, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Sport Jacaraú tabela [8, 1, 1, 6, 3, 33] jogos [8, 1, 0, 7, 3, 33] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Campinense tabela [8, 7, 1, 0, 21, 4] jogos [8, 7, 1, 0, 18, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Nacional-PB tabela [8, 4, 1, 3, 20, 15] jogos [8, 4, 1, 3, 20, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Sport Jacaraú tabela [8, 1, 1, 6, 3, 33] jogos [8, 1, 0, 7, 3, 33] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Campinense tabela [12, 10, 2, 0, 26, 6] jogos [12, 10, 2, 0, 23, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Nacional-PB tabela [11, 6, 1, 4, 27, 19] jogos [11, 6, 1, 4, 27, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Sport Jacaraú tabela [8, 1, 1, 6, 3, 33] jogos [8, 1, 0, 7, 3, 33] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): SP Crystal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sp. Lagoa Seca
- SP Crystal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (SP Crystal)
- Sp. Lagoa Seca — clube que o ogol não tem; entra só pela RSSSF
- jogo só no ogol, incluído em Segunda fase: Sousa 1-0 Treze (2022-04-10)
- jogo só no ogol, incluído em Segunda fase: Nacional-PB 4-0 São Paulo Crystal (2022-04-10)
- jogo só no ogol, incluído em Semifinal: Nacional-PB 3-1 Botafogo-PB (2022-04-21)
- jogo só no ogol, incluído em Semifinal: Sousa 0-1 Campinense (2022-04-21)
- jogo só no ogol, incluído em Semifinal: Botafogo-PB 3-0 Nacional-PB (2022-04-27)
- jogo só no ogol, incluído em Semifinal: Campinense 1-1 Sousa (2022-04-28)

### 2023

- tabela publicada x jogos — Primeira fase / -: Sousa tabela [13, 8, 2, 3, 20, 9] jogos [13, 8, 2, 3, 21, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Botafogo-PB 1-1 Queimadense, ogol Queimadense 1-1 Botafogo-PB (2023-01-26); fica a RSSSF
- placar corrigido pelo ogol — Nacional-PB x CSP (2023-02-23): RSSSF 2-0, ogol 2-1; fica o do ogol, que fecha com a tabela publicada

### 2024

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Sousa

### 2025

- jogo só no ogol, incluído em Primeira fase: Serra Branca-PB 1-0 Campinense (2025-01-11)
- jogo só no ogol, incluído em Primeira fase: Botafogo-PB 4-2 Nacional-PB (2025-01-12)
- jogo só no ogol, incluído em Primeira fase: Treze 1-1 Auto Esporte (2025-01-12)
- jogo só no ogol, incluído em Primeira fase: Pombal EC 0-3 Esporte de Patos (2025-01-12)
- jogo só no ogol, incluído em Primeira fase: Picuiense 0-2 Sousa (2025-01-13)
- jogo só no ogol, incluído em Primeira fase: Nacional-PB 2-1 Pombal EC (2025-01-15)
- jogo só no ogol, incluído em Primeira fase: Botafogo-PB 3-0 Esporte de Patos (2025-01-15)
- jogo só no ogol, incluído em Primeira fase: Sousa 2-0 Serra Branca-PB (2025-01-16)
- jogo só no ogol, incluído em Primeira fase: Auto Esporte 0-1 Botafogo-PB (2025-01-18)
- jogo só no ogol, incluído em Primeira fase: Campinense 2-0 Treze (2025-01-19)
- jogo só no ogol, incluído em Primeira fase: Esporte de Patos 1-3 Sousa (2025-01-19)
- jogo só no ogol, incluído em Primeira fase: Serra Branca-PB 2-1 Pombal EC (2025-01-20)
- jogo só no ogol, incluído em Primeira fase: Auto Esporte 1-1 Campinense (2025-01-22)
- jogo só no ogol, incluído em Primeira fase: Nacional-PB 2-2 Picuiense (2025-01-22)
- jogo só no ogol, incluído em Primeira fase: Pombal EC 1-0 Botafogo-PB (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Treze 1-0 Serra Branca-PB (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Auto Esporte 0-0 Sousa (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Campinense 6-0 Picuiense (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Esporte de Patos 2-2 Nacional-PB (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Picuiense 0-1 Pombal EC (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Botafogo-PB 1-1 Serra Branca-PB (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Sousa 2-0 Campinense (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Treze 3-0 Esporte de Patos (2025-01-30)
- jogo só no ogol, incluído em Primeira fase: Campinense 2-1 Nacional-PB (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Sousa 1-0 Pombal EC (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Treze 2-1 Botafogo-PB (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: Auto Esporte 2-3 Esporte de Patos (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: Serra Branca-PB 8-0 Picuiense (2025-02-03)
- jogo só no ogol, incluído em Primeira fase: Pombal EC 1-1 Treze (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: Sousa 3-0 Nacional-PB (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: Botafogo-PB 4-1 Campinense (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Picuiense 1-2 Auto Esporte (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Esporte de Patos 0-2 Serra Branca-PB (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Picuiense 2-6 Treze (2025-02-12)
- jogo só no ogol, incluído em Primeira fase: Serra Branca-PB 2-2 Nacional-PB (2025-02-13)
- jogo só no ogol, incluído em Primeira fase: Pombal EC 1-1 Auto Esporte (2025-02-13)
- jogo só no ogol, incluído em Primeira fase: Botafogo-PB 3-0 Picuiense (2025-02-15)
- jogo só no ogol, incluído em Primeira fase: Esporte de Patos 0-1 Campinense (2025-02-15)
- jogo só no ogol, incluído em Primeira fase: Treze 0-0 Sousa (2025-02-16)
- jogo só no ogol, incluído em Primeira fase: Nacional-PB 3-1 Auto Esporte (2025-02-16)
- jogo só no ogol, incluído em Primeira fase: Picuiense 0-5 Esporte de Patos (2025-02-19)
- jogo só no ogol, incluído em Primeira fase: Nacional-PB 1-4 Treze (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Sousa 1-2 Botafogo-PB (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Campinense 1-1 Pombal EC (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Serra Branca-PB 5-1 Auto Esporte (2025-02-22)
- jogo só no ogol, incluído em Semifinal: Treze 1-2 Botafogo-PB (2025-03-08)
- jogo só no ogol, incluído em Semifinal: Serra Branca-PB 1-1 Sousa (2025-03-09)
- jogo só no ogol, incluído em Semifinal: Botafogo-PB 0-0 Treze (2025-03-15)
- jogo só no ogol, incluído em Semifinal: Sousa 1-1 Serra Branca-PB (2025-03-16)
- jogo só no ogol, incluído em Final: Sousa 1-0 Botafogo-PB (2025-03-23)
- jogo só no ogol, incluído em Final: Botafogo-PB 1-1 Sousa (2025-03-30)

### 2026

- sem ocorrências

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-pb1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
