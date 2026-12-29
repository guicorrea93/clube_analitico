# Campeonato Acreano (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-ac-1/importar.py`. Pacote em `data/coleta/bra-ac-1/pacote/`. Mesmo código do
Rondoniense (`docs/coleta/bra-ro-1.md`, que veio do Sul-Mato-Grossense e do Sergipano), com as fontes do Acre.

**Temporadas:** 1919 a 2026, 98 edições em 96 anos (escopo aprovado pelo Guilherme em 22/12/2026). 1919-1988 é a era
amadora (1919 e 1920, o Campeonato Riobranquense, que entra com nota: o Futebol Nacional não o considera oficial; a
RSSSF e a Wikipédia o contam); profissional desde 1989. 1962 tem duas edições, "1962 Territorial" (o último
campeonato do Território) e "1962 Estadual" (o primeiro do Estado). Ficam de fora 1922-1927 e 1931-1934 (não
disputados), 1929 (só a Wikipédia dá um campeão) e 2027. Nenhum título dividido; 1978 com o Juventus (as três listas;
a página de 1978 da RSSSF, de 2010, dá o Rio Branco por decisão fora de campo). Edições sem jogos em nenhuma fonte
entram só com campeão e vice (42).

**Fontes:** RSSSF Brasil (`tablesae/ac{ano}.htm`: 1921, 1930, 1946-1949, 1951, 1957, 1973, 1976, 1978, 1980, 1984,
1988-2024 e 2026: jogos, fases, datas, autores e tabelas; o site caiu e voltou várias vezes em 22/12/2026, e as páginas
que não vieram dele são as cópias do Internet Archive, `rsssfbrasil/origem.json`); ogol (calendário de cada edição e o
código de cada clube; jogos de 2002 a 2026: o calendário de 2001 não é o do campeonato e fica de fora, importar.OGOL_FORA);
Futebol Nacional (futebolnacional.com.br; D-60) em 1919, 1920, 1950, 1958 e 2025 (sem página) e em 1978, 1993, 2009,
2016, 2022 e 2024 (a página tem menos de 90% dos jogos dele), as datas que faltam
e o resumo da competição (campeão e vice); Wikipédia em português (artigo "Campeonato Acriano de Futebol": campeão
e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1919 | RSSSF | 3 | 4 (0) | 16 | 0 | 0 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1920 | RSSSF | 4 | 6 (0) | 24 | 0 | 0 / 0 | Ypiranga-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1921 | RSSSF | 3 | 6 (0) | 33 | 0 | 1 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1930 | RSSSF | 2 | 3 (0) | 11 | 7 | 1 / 0 | AA Militar | RSSSF (classificação geral publicada) |
| 1935 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1939 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1943 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1944 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1946 | RSSSF | 5 | 9 (0) | 62 | 16 | 1 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 1947 | RSSSF | 5 | 20 (0) | 106 | 0 | 1 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 1948 | RSSSF | 4 | 12 (0) | 68 | 0 | 1 / 0 | América-AC | RSSSF (classificação geral publicada) |
| 1949 | RSSSF | 2 | 1 (0) | 4 | 0 | 0 / 0 | América-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1950 | RSSSF | 6 | 25 (0) | 171 | 145 | 0 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1951 | RSSSF | 6 | 30 (0) | 96 | 0 | 1 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1954 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1957 | RSSSF | 8 | 29 (0) | 105 | 27 | 0 / 1 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1958 | RSSSF | 4 | 4 (0) | 55 | 20 | 0 / 0 | Independência | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1959 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1960 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1961 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1962 Territorial |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1962 Estadual |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1963 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1965 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1966 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1970 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1971 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1972 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1973 | RSSSF | 2 | 1 (0) | 3 | 3 | 0 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1974 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1975 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1976 | RSSSF | 8 | 43 (0) | 155 | 0 | 1 / 2 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1977 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1978 | RSSSF | 3 | 2 (0) | 19 | 0 | 0 / 0 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1979 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1980 | RSSSF | 2 | 1 (0) | 0 | 0 | 0 / 0 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1981 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1982 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1983 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1984 | RSSSF | 10 | 28 (0) | 89 | 1 | 2 / 0 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1985 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1986 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1987 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1988 | RSSSF | 2 | 1 (0) | 2 | 0 | 0 / 0 | Independência | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1989 | RSSSF | 6 | 33 (0) | 89 | 0 | 2 / 0 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1990 | RSSSF | 6 | 33 (0) | 79 | 0 | 5 / 0 | Juventus-AC | RSSSF (classificação geral publicada) |
| 1991 | RSSSF | 6 | 33 (0) | 76 | 0 | 2 / 0 | Atlético-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1992 | RSSSF | 5 | 9 (0) | 24 | 0 | 0 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1993 | RSSSF | 5 | 33 (0) | 86 | 0 | 0 / 0 | Independência | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1994 | RSSSF | 8 | 11 (0) | 25 | 0 | 0 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1995 | RSSSF | 8 | 38 (0) | 107 | 0 | 5 / 0 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1996 | RSSSF | 8 | 47 (0) | 150 | 0 | 3 / 1 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1997 | RSSSF | 6 | 32 (0) | 133 | 0 | 2 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1998 | RSSSF | 6 | 33 (0) | 91 | 0 | 3 / 0 | Independência | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1999 | RSSSF | 6 | 32 (0) | 121 | 0 | 2 / 0 | Vasco da Gama-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2000 | RSSSF | 6 | 32 (0) | 86 | 0 | 2 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2001 | RSSSF | 6 | 33 (0) | 107 | 0 | 2 / 1 | Vasco da Gama-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2002 | RSSSF + ogol | 6 | 30 (30) | 80 | 0 | 1 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 2003 | RSSSF + ogol | 7 | 43 (43) | 146 | 0 | 2 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2004 | RSSSF + ogol | 7 | 44 (44) | 139 | 125 | 0 / 2 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2005 | RSSSF + ogol | 6 | 33 (33) | 103 | 103 | 2 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2006 | RSSSF + ogol | 8 | 34 (34) | 115 | 79 | 5 / 0 | ADESG | RSSSF (classificação geral publicada) |
| 2007 | RSSSF + ogol | 7 | 42 (42) | 135 | 0 | 3 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 9 | 51 (51) | 189 | 0 | 1 / 2 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2009 | RSSSF + ogol | 10 | 51 (26) | 205 | 152 | 0 / 0 | Juventus-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2010 | RSSSF + ogol | 10 | 51 (50) | 192 | 0 | 2 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 8 | 62 (62) | 207 | 0 | 2 / 0 | Rio Branco-AC | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 8 | 62 (62) | 223 | 0 | 0 / 2 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2013 | RSSSF + ogol | 8 | 62 (62) | 216 | 14 | 1 / 0 | Plácido de Castro | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2014 | RSSSF + ogol | 8 | 62 (62) | 195 | 195 | 1 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2015 | RSSSF + ogol | 8 | 62 (62) | 213 | 210 | 3 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2016 | RSSSF + ogol | 8 | 45 (45) | 152 | 152 | 0 / 0 | Atlético-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2017 | RSSSF + ogol | 8 | 45 (45) | 174 | 174 | 3 / 0 | Atlético-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2018 | RSSSF + ogol | 8 | 36 (36) | 120 | 119 | 5 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2019 | RSSSF + ogol | 10 | 53 (53) | 178 | 174 | 5 / 0 | Atlético-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2020 | RSSSF + ogol | 9 | 42 (42) | 177 | 163 | 4 / 0 | Galvez EC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2021 | RSSSF + ogol | 9 | 44 (44) | 134 | 36 | 2 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2022 | RSSSF + ogol | 11 | 40 (40) | 108 | 108 | 0 / 0 | SC Humaitá | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2023 | RSSSF + ogol | 11 | 40 (40) | 146 | 135 | 3 / 0 | Rio Branco-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2024 | RSSSF + ogol | 11 | 41 (41) | 109 | 109 | 0 / 0 | Independência | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2025 | RSSSF + ogol | 8 | 31 (31) | 94 | 89 | 0 / 0 | Independência | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2026 | RSSSF + ogol | 8 | 34 (34) | 100 | 96 | 3 / 0 | Santa Cruz-AC | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |

## Conferência e correções, ano a ano

### 1919

- jogos do Futebol Nacional (4): a RSSSF Brasil não tem a página; o Futebol Nacional tem 4 jogos (completude de 56,5%; decisão do Guilherme: entram os 4, é um torneio de três clubes)
- vice pela Wikipédia: Ypiranga-AC (Ypiranga: Wikipédia e Futebol Nacional (os 4 jogos do Futebol Nacional são todos do Rio Branco; o 2º pelo saldo deles é o Acreano SC))

### 1920

- jogos do Futebol Nacional (6): a RSSSF Brasil não tem a página; o Futebol Nacional tem 6 jogos (completude de 58,2%; decisão do Guilherme: entram os 6)
- campeão pela lista oficial, Ypiranga-AC; o 1º pela soma dos jogos da última fase é Rio Branco-AC (desempate, jogo extra ou pontos tirados fora de campo)

### 1921

- sem ocorrências

### 1928

- sem ocorrências

### 1930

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

- sem ocorrências

### 1941

- sem ocorrências

### 1942

- sem ocorrências

### 1943

- sem ocorrências

### 1944

- sem ocorrências

### 1945

- sem ocorrências

### 1946

- 1 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- vice pela Wikipédia: América-AC (América: Wikipédia e a tabela final da página da RSSSF (o Futebol Nacional dá o Fortaleza, com o Fortaleza x Vila Ivonete que a página não tem); o 2º pela soma dos jogos é o Fortaleza)

### 1947

- sem ocorrências

### 1948

- sem ocorrências

### 1949

- campeão pela lista oficial, América-AC; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1950

- jogos do Futebol Nacional (30): a RSSSF Brasil não tem a página; o Futebol Nacional tem 25 jogos com placar, de 30 registrados (completude de 75,5%)

### 1951

- 1 placares corrigidos (placares_corrigidos.csv, Futebol Nacional (Rio Branco 6-0 Imperial, 05/08/1951); com o 6-0 a tabela da página fecha (Rio Branco 28-3, Imperial 8-26))

### 1952

- sem ocorrências

### 1953

- sem ocorrências

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1956

- sem ocorrências

### 1957

- tabela publicada x jogos — Fase única / -: Rio Branco-AC tabela [7, 6, 0, 1, 21, 6] jogos [7, 6, 0, 1, 20, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Atlético-AC tabela [7, 5, 1, 1, 31, 5] jogos [6, 5, 0, 1, 31, 5] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Independência tabela [6, 3, 2, 1, 10, 5] jogos [5, 3, 1, 1, 10, 4] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase única / -: Vasco da Gama-AC tabela [7, 2, 4, 1, 9, 6] jogos [6, 2, 3, 1, 9, 6] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: América-AC tabela [7, 2, 2, 3, 8, 14] jogos [6, 2, 1, 3, 8, 14] — a tabela conta 7 jogos e as fontes trazem 6
- 1 placares corrigidos (placares_corrigidos.csv, página da RSSSF (29/09: jogo anulado, pontos dados ao Independência; a tabela conta a vitória dele) e Futebol Nacional ("Independência ganhou os pontos da partida"))
- vice pela Wikipédia: Independência (Independência: Wikipédia e Futebol Nacional (os jornais o davam como campeão; a lista da federação dá o Rio Branco); o 2º pela soma dos jogos é o Atlético)

### 1958

- jogos do Futebol Nacional (4): a RSSSF Brasil não tem a página; o Futebol Nacional tem 4 jogos (completude de 58,8%; decisão do Guilherme: entram os 4)
- vice de VICES_MANUAIS (Rio Branco-AC) não está nos jogos; ninguém leva "vice" na classificação

### 1959

- sem ocorrências

### 1960

- sem ocorrências

### 1961

- sem ocorrências

### 1962 Territorial

- sem ocorrências

### 1962 Estadual

- sem ocorrências

### 1963

- sem ocorrências

### 1964

- sem ocorrências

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

- sem ocorrências

### 1973

- sem ocorrências

### 1974

- sem ocorrências

### 1975

- sem ocorrências

### 1976

- tabela publicada x jogos — Primeira fase / -: Rio Branco-AC tabela [7, 5, 1, 1, 15, 4] jogos [7, 5, 2, 0, 16, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Juventus-AC tabela [7, 5, 0, 2, 15, 6] jogos [7, 4, 1, 2, 15, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Juventus-AC tabela [14, 11, 1, 2, 27, 9] jogos [14, 10, 2, 2, 27, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Rio Branco-AC tabela [12, 8, 2, 2, 28, 8] jogos [12, 8, 3, 1, 28, 8] — há jogo do clube sem conferência no ogol

### 1977

- sem ocorrências

### 1978

- jogos do Futebol Nacional (2): a página do Futebol Nacional só traz 1 jogo (Juventus 5-1 Rio Branco, a decisão do 2º turno); o Futebol Nacional tem 2 (D-60)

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

- sem ocorrências

### 1985

- sem ocorrências

### 1986

- sem ocorrências

### 1987

- sem ocorrências

### 1988

- campeão pela lista oficial, Independência; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1989

- sem ocorrências

### 1990

- sem ocorrências

### 1991

- sem ocorrências

### 1992

- vice pela Wikipédia: Independência (Independência: Wikipédia e Futebol Nacional (a página só traz a campanha do Rio Branco))

### 1993

- jogos do Futebol Nacional (33): a página do Futebol Nacional só traz a campanha do Independência (14 jogos); o Futebol Nacional tem 33 (D-60)

### 1994

- sem ocorrências

### 1995

- vencedor da final pelos jogos (Rio Branco-AC) diferente do campeão oficial (Juventus-AC); fica o oficial
- Fase final: Juventus-AC +2 ponto(s) (tabela da página: 8 pontos com 2 V e 0 E; punição ou bônus)
- Fase final: Atlético-AC +2 ponto(s) (tabela da página: 6 pontos com 1 V e 1 E; punição ou bônus)

### 1996

- tabela publicada x jogos — 2º Turno - Final / -: Rio Branco-AC tabela [7, 5, 2, 0, 14, 5] jogos [11, 7, 2, 2, 19, 11] — a tabela conta 7 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno - Final / -: Juventus-AC tabela [7, 5, 1, 1, 19, 5] jogos [11, 7, 1, 3, 25, 10] — a tabela conta 7 jogos e as fontes trazem 11

### 1997

- sem ocorrências

### 1998

- sem ocorrências

### 1999

- sem ocorrências

### 2000

- sem ocorrências

### 2001

- tabela publicada x jogos — 2º Turno / -: Rio Branco-AC tabela [10, 5, 2, 3, 27, 9] jogos [11, 6, 2, 3, 28, 9] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: ADESG tabela [10, 3, 1, 6, 9, 15] jogos [11, 3, 1, 7, 9, 16] — a tabela conta 10 jogos e as fontes trazem 11
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Vasco da Gama-AC

### 2002

- sem ocorrências

### 2003

- sem ocorrências

### 2004

- tabela publicada x jogos — Primeira fase / -: Juventus-AC tabela [6, 3, 1, 2, 13, 13] jogos [6, 4, 1, 1, 12, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Andirá-AC tabela [6, 3, 1, 2, 8, 7] jogos [6, 3, 1, 2, 9, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Atlético-AC tabela [6, 2, 1, 3, 11, 12] jogos [6, 2, 1, 3, 12, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- Primeira fase: Atlético-AC com 4 pontos na tabela (-6), fora da ordem da tabela (erro da página?): sem ajuste
- Primeira fase: Juventus-AC com 13 pontos na tabela (+3), mas a linha não fecha com os jogos lidos: sem ajuste
- Primeira fase: Atlético-AC -6 ponto(s) (AJUSTE_MANUAL)

### 2005

- sem ocorrências

### 2006

- sem ocorrências

### 2007

- sem ocorrências

### 2008

- tabela publicada x jogos — Segunda fase / -: Náuas tabela [5, 3, 0, 2, 10, 7] jogos [5, 2, 0, 3, 9, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Plácido de Castro tabela [5, 0, 1, 4, 4, 9] jogos [5, 1, 1, 3, 5, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Náuas tabela [13, 6, 2, 5, 27, 25] jogos [13, 5, 2, 6, 26, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Plácido de Castro tabela [13, 5, 2, 6, 19, 18] jogos [13, 6, 2, 5, 20, 17] — há jogo do clube sem conferência no ogol
- mando invertido no ogol — RSSSF Plácido de Castro 1-1 ADESG, ogol ADESG 1-1 Plácido de Castro (2008-06-01); fica a RSSSF
- mando invertido no ogol — RSSSF Independência 4-1 ADESG, ogol ADESG 1-4 Independência (2008-06-08); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Branco-AC 2-1 Plácido de Castro, ogol Plácido de Castro 1-2 Rio Branco-AC (2008-06-08); fica a RSSSF
- mando invertido no ogol — RSSSF Juventus-AC 3-1 Plácido de Castro, ogol Plácido de Castro 1-3 Juventus-AC (2008-06-12); fica a RSSSF
- placar diferente no ogol — Náuas x Plácido de Castro (2008-05-25): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- 1 placares corrigidos (placares_corrigidos.csv, ogol e Bola n@ Área (BRAC1-009; a página não dá os autores))

### 2009

- jogos do Futebol Nacional (51): a página do Futebol Nacional tem 23 dos 51 jogos do Futebol Nacional (D-60)

### 2010

- jogo do ogol ignorado — Rio Branco 1-1 Náuas com a data de 30/05: é a 2ª final, de 06/06 (página da RSSSF e Futebol Nacional); o ogol repete a data da 1ª final
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Náuas 0-0 Atlético-AC: RSSSF 2010-05-23, ogol 2010-05-16; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Rio Branco-AC 4-2 Juventus-AC: RSSSF 2010-05-23, ogol 2010-05-16; fica a da RSSSF
- só na RSSSF (não achado no ogol): Rio Branco-AC 1-1 Náuas (2010-06-06)
- datas_corrigidas.csv: Náuas x Atlético-AC achado pelo confronto e o placar (data no pacote 2010-05-23, na linha 2010-05-16) -> 2010-05-23
- datas_corrigidas.csv: Rio Branco-AC x Juventus-AC achado pelo confronto e o placar (data no pacote 2010-05-23, na linha 2010-05-16) -> 2010-05-23
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Náuas x Atlético-AC 2010-05-16 -> 2010-05-23, página da RSSSF e Futebol Nacional (23/05/2010); o ogol dá 16/05, o dia da 1ª semifinal)
- Primeira fase: Plácido de Castro -6 ponto(s) (tabela da página: 11 pontos com 5 V e 2 E; punição ou bônus)

### 2011

- sem ocorrências

### 2012

- tabela publicada x jogos — Primeira fase / -: Rio Branco-AC tabela [14, 10, 4, 0, 48, 20] jogos [14, 10, 4, 0, 48, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Juventus-AC tabela [14, 5, 5, 4, 29, 22] jogos [14, 5, 5, 4, 30, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Rio Branco-AC tabela [18, 14, 4, 0, 60, 27] jogos [18, 14, 4, 0, 60, 28] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Juventus-AC tabela [14, 5, 5, 4, 29, 22] jogos [14, 5, 5, 4, 30, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- só na RSSSF (não achado no ogol): Alto Acre None-None Náuas (2012-04-29)

### 2013

- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Andirá-AC x Alto Acre na FIRST STAGE: sempre na mesma ordem) — ogol Alto Acre 1-2 Andirá-AC (2013-02-21)
- mando invertido no ogol — RSSSF Galvez EC 4-0 Juventus-AC, ogol Juventus-AC 0-4 Galvez EC (2013-04-14); fica a RSSSF
- placar corrigido pelo ogol — Andirá-AC x Rio Branco-AC (2013-03-07): RSSSF 0-1, ogol 0-2; fica o do ogol, que fecha com a tabela publicada
- placar corrigido pelo ogol — Alto Acre x Atlético-AC (2013-03-07): RSSSF 0-2, ogol 0-1; fica o do ogol, que fecha com a tabela publicada

### 2014

- sem ocorrências

### 2015

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- jogo só no ogol, incluído em Semifinal: Atlético-AC 1-2 Galvez EC (2015-06-17)
- rebaixados pela regra escrita na página (os últimos da classificação final): Náuas

### 2016

- jogos do Futebol Nacional (45): a página do Futebol Nacional para na 1ª rodada (6 jogos); o Futebol Nacional tem 45 (D-60)
- rebaixados pela regra escrita na página (os últimos da classificação final): Amax

### 2017

- sem ocorrências

### 2018

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- mando invertido no ogol — RSSSF Atlético-AC 0-1 Rio Branco-AC, ogol Rio Branco-AC 1-0 Atlético-AC (2018-04-01); fica a RSSSF
- rebaixados pela regra escrita na página (os últimos da classificação final): São Francisco FC-AC

### 2019

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- rebaixados pela regra escrita na página (os últimos da classificação final): Náuas, São Francisco FC-AC

### 2020

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2021

- jogo só no ogol, incluído em Final: Rio Branco-AC 1-0 SC Humaitá (2021-10-09)

### 2022

- jogos do Futebol Nacional (40): a página do Futebol Nacional tem 25 dos 40 jogos do Futebol Nacional (D-60)

### 2023

- jogo só no ogol, incluído em Primeira fase / Group B: Atlético-AC 3-4 São Francisco FC-AC (2023-03-29)

### 2024

- jogos do Futebol Nacional (41): a página do Futebol Nacional só traz o regulamento e 2 jogos; o Futebol Nacional tem 41 (D-60)
- "Os dois piores de cada grupo serão rebaixad" na página, mas Plácido de Castro joga a edição seguinte: não marcado
- rebaixados pela regra por grupo escrita na página (os últimos de cada grupo da 1ª fase): Andirá-AC, Atlético-AC, Náuas

### 2025

- jogos do Futebol Nacional (31): a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional tem 31 jogos

### 2026

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- jogo só no ogol, incluído em Disputa do 3º lugar: Galvez EC 3-1 SC Humaitá (2026-03-21)
- rebaixados pelo nome escrito no texto da página: ADESG, São Francisco FC-AC

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-ac1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
