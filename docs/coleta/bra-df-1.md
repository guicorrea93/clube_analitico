# Campeonato Brasiliense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-df-1/importar.py`. Pacote em `data/coleta/bra-df-1/pacote/`. Mesmo código do Sergipano
(`docs/coleta/bra-se-1.md`, que veio do Maranhense e do Paraibano), com as fontes do Distrito Federal.

**Temporadas:** 1959 a 2026, 71 edições (escopo aprovado pelo Guilherme em 22/12/2026). Em 1964, 1965 e 1966 houve dois
campeonatos, um amador e um profissional: o amador é a edição "<ano> Amador", só com campeão e vice. Fica de fora 2027.
Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram só com campeão e vice.

**Fontes:** RSSSF Brasil (`tablesae/df{ano}.htm`: jogos, fases, datas, autores e tabelas); ogol (calendário de cada
edição e o código de cada clube; jogos de 2001 a 2026); Futebol Nacional (futebolnacional.com.br; D-60) em 1959, 2013,
2016 e 2022, em que a página da RSSSF tem menos de 90% dos jogos dele (edicoes.FUTEBOL_NACIONAL), e o resumo da
competição (campeão e vice); Wikipédia em português (artigo "Campeonato Brasiliense de Futebol": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1959 | RSSSF | 12 | 23 (0) | 106 | 1 | 0 / 0 | Grêmio Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1960 | RSSSF | 8 | 28 (0) | 137 | 0 | 3 / 0 | Defelê-DF | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1961 | RSSSF | 8 | 51 (0) | 170 | 0 | 5 / 0 | Defelê-DF | RSSSF (classificação geral publicada) |
| 1962 | RSSSF | 10 | 66 (0) | 195 | 0 | 7 / 0 | Defelê-DF | RSSSF (classificação geral publicada) |
| 1963 | RSSSF | 9 | 72 (0) | 228 | 19 | 1 / 0 | Cruzeiro do Sul-DF | RSSSF (classificação geral publicada) |
| 1964 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 Amador |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1965 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1965 Amador |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1966 | RSSSF | 7 | 42 (0) | 148 | 0 | 2 / 0 | Rabello-DF | RSSSF (classificação geral publicada) |
| 1966 Amador |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 | RSSSF | 6 | 30 (0) | 92 | 0 | 2 / 0 | Rabello-DF | RSSSF (classificação geral publicada) |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1970 | RSSSF | 10 | 63 (0) | 171 | 167 | 0 / 1 | Grêmio Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1971 | RSSSF | 5 | 20 (0) | 49 | 49 | 1 / 0 | Colombo | RSSSF (classificação geral publicada) |
| 1972 | RSSSF | 7 | 44 (0) | 117 | 115 | 0 / 0 | Serviço Gráfico | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF | 10 | 84 (0) | 230 | 230 | 0 / 1 | CEUB | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 7 | 31 (0) | 87 | 87 | 0 / 1 | Taguatinga | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 8 | 58 (0) | 175 | 168 | 0 / 1 | Sobradinho | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1976 | RSSSF | 8 | 67 (0) | 173 | 173 | 1 / 0 | Brasília | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF | 6 | 36 (0) | 92 | 92 | 1 / 0 | Brasília | RSSSF (classificação geral publicada) |
| 1978 | RSSSF | 7 | 48 (0) | 106 | 106 | 3 / 0 | Brasília | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1979 | RSSSF | 6 | 47 (0) | 113 | 112 | 3 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1980 | RSSSF | 9 | 109 (0) | 275 | 275 | 1 / 0 | Brasília | RSSSF (classificação geral publicada) |
| 1981 | RSSSF | 6 | 59 (0) | 105 | 104 | 0 / 1 | Taguatinga | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1982 | RSSSF | 7 | 83 (0) | 147 | 0 | 2 / 5 | Brasília | RSSSF (classificação geral publicada) |
| 1983 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1984 | RSSSF | 8 | 123 (0) | 258 | 0 | 3 / 6 | Brasília | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1986 | RSSSF | 8 | 69 (0) | 162 | 0 | 0 / 2 | Sobradinho | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 8 | 92 (0) | 173 | 0 | 2 / 3 | Brasília | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF | 8 | 115 (0) | 215 | 0 | 0 / 2 | Tiradentes-DF | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 8 | 102 (0) | 202 | 0 | 2 / 6 | Taguatinga | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1991 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1992 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1993 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1994 | RSSSF | 10 | 94 (0) | 205 | 0 | 3 / 0 | Gama | RSSSF (classificação geral publicada) |
| 1995 | RSSSF | 10 | 108 (0) | 225 | 0 | 2 / 1 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 14 | 134 (0) | 352 | 0 | 3 / 1 | Guará | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 10 | 96 (0) | 273 | 0 | 2 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 10 | 102 (0) | 243 | 0 | 0 / 4 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 10 | 96 (0) | 260 | 0 | 2 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 10 | 96 (0) | 233 | 0 | 2 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 10 | 96 (96) | 238 | 0 | 2 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 11 | 102 (102) | 279 | 0 | 2 / 0 | Candango EC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 12 | 72 (72) | 263 | 0 | 2 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 12 | 72 (72) | 228 | 0 | 1 / 3 | Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 12 | 72 (72) | 243 | 0 | 2 / 1 | Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 10 | 52 (52) | 154 | 0 | 2 / 1 | Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 8 | 56 (56) | 169 | 0 | 2 / 0 | Brasiliense | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 8 | 56 (56) | 165 | 0 | 2 / 0 | Brasiliense | RSSSF (classificação geral publicada) |
| 2009 | RSSSF + ogol | 8 | 70 (70) | 191 | 0 | 5 / 0 | Brasiliense | RSSSF (classificação geral publicada) |
| 2010 | RSSSF + ogol | 8 | 70 (70) | 188 | 0 | 5 / 0 | Ceilândia | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 8 | 70 (70) | 189 | 0 | 5 / 0 | Brasiliense | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 12 | 80 (74) | 266 | 2 | 4 / 5 | Ceilândia | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 12 | 76 (76) | 194 | 107 | 0 / 0 | Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 12 | 80 (80) | 174 | 174 | 1 / 0 | Luziânia | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 11 | 69 (69) | 143 | 143 | 4 / 1 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 12 | 80 (80) | 158 | 156 | 0 / 0 | Luziânia | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 12 | 80 (80) | 208 | 208 | 8 / 0 | Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 12 | 80 (80) | 195 | 194 | 8 / 0 | Sobradinho | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 12 | 80 (80) | 188 | 185 | 8 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 12 | 80 (80) | 261 | 261 | 8 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 12 | 61 (61) | 176 | 176 | 9 / 0 | Brasiliense | RSSSF (classificação geral publicada) |
| 2022 | RSSSF + ogol | 10 | 59 (59) | 178 | 178 | 0 / 0 | Brasiliense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 10 | 51 (51) | 135 | 135 | 3 / 0 | Real Brasília | RSSSF (classificação geral publicada) |
| 2024 | RSSSF + ogol | 10 | 51 (51) | 141 | 141 | 3 / 0 | Ceilândia | RSSSF (classificação geral publicada) |
| 2025 | ogol | 10 | 50 (50) | 109 | 0 | 0 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 10 | 50 (50) | 128 | 128 | 3 / 0 | Gama | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1959

- jogos do Futebol Nacional (23): a página do Futebol Nacional só traz a campanha do Grêmio Brasiliense (15 jogos); o Futebol Nacional tem 22
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): AE Taguatinga
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Bancária
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Brasil
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Brasil Central
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Brasília Palace
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): EBE
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Expansão
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Guará
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): IPASE
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Planalto
- AE Taguatinga — clube que o ogol não tem; entra só pelo Futebol Nacional
- Bancária — clube que o ogol não tem; entra só pelo Futebol Nacional
- Brasil — clube que o ogol não tem; entra só pelo Futebol Nacional
- Brasil Central — clube que o ogol não tem; entra só pelo Futebol Nacional
- Brasília Palace — clube que o ogol não tem; entra só pelo Futebol Nacional
- EBE — clube que o ogol não tem; entra só pelo Futebol Nacional
- Expansão — clube que o ogol não tem; entra só pelo Futebol Nacional
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- IPASE — clube que o ogol não tem; entra só pelo Futebol Nacional
- Planalto — clube que o ogol não tem; entra só pelo Futebol Nacional

### 1960

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Alvorada
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Defelê
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pederneiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Planalto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rabello
- Alvorada — clube que o ogol não tem; entra só pela RSSSF
- Defelê — clube que o ogol não tem; entra só pela RSSSF
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Nacional — clube que o ogol não tem; entra só pela RSSSF
- Pederneiras — clube que o ogol não tem; entra só pela RSSSF
- Planalto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Planalto)
- Rabello — clube que o ogol não tem; entra só pela RSSSF

### 1961

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Alvorada
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Defelê
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Planalto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rabello
- Alvorada — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Alvorada-DF)
- Defelê — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Defelê-DF)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Nacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nacional-DF)
- Planalto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Planalto)
- Rabello — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rabello-DF)

### 1962

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Alvorada
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Colombo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cruzeiro do Sul
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Defelê
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guanabara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Presidência
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rabello
- Alvorada — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Alvorada-DF)
- Colombo — clube que o ogol não tem; entra só pela RSSSF
- Cruzeiro do Sul — clube que o ogol não tem; entra só pela RSSSF
- Defelê — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Defelê-DF)
- Guanabara — clube que o ogol não tem; entra só pela RSSSF
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Nacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nacional-DF)
- Presidência — clube que o ogol não tem; entra só pela RSSSF
- Rabello — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rabello-DF)
- vencedor da final pelos jogos (Colombo) diferente do campeão oficial (Defelê-DF); fica o oficial

### 1963

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Alvorada
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Colombo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cruzeiro do Sul
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Defelê
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guanabara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rabello
- Alvorada — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Alvorada-DF)
- Colombo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Colombo)
- Cruzeiro do Sul — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cruzeiro do Sul-DF)
- Defelê — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Defelê-DF)
- Guanabara — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guanabara-DF)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Nacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nacional-DF)
- Rabello — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rabello-DF)

### 1964

- sem ocorrências

### 1964 Amador

- sem ocorrências

### 1965

- sem ocorrências

### 1965 Amador

- sem ocorrências

### 1966

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Colombo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Defelê
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pederneiras
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rabello
- Colombo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Colombo)
- Defelê — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Defelê-DF)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Pederneiras — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pederneiras)
- Rabello — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rabello-DF)

### 1966 Amador

- sem ocorrências

### 1967

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Colombo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cruzeiro do Sul
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Defelê
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rabello
- Colombo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Colombo)
- Cruzeiro do Sul — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cruzeiro do Sul-DF)
- Defelê — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Defelê-DF)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Rabello — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rabello-DF)

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- tabela publicada x jogos — Fase final / -: Grêmio Brasiliense tabela [17, 10, 3, 4, 25, 18] jogos [17, 10, 3, 4, 25, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Coenge tabela [9, 4, 2, 3, 11, 12] jogos [9, 4, 2, 3, 10, 12] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Carioca
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Civilsan
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Coenge
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Colombo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Defelê
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Jaguar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Piloto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Planalto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Serviço Gráfico
- Carioca — clube que o ogol não tem; entra só pela RSSSF
- Civilsan — clube que o ogol não tem; entra só pela RSSSF
- Coenge — clube que o ogol não tem; entra só pela RSSSF
- Colombo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Colombo)
- Defelê — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Defelê-DF)
- Jaguar — clube que o ogol não tem; entra só pela RSSSF
- Piloto — clube que o ogol não tem; entra só pela RSSSF
- Planalto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Planalto)
- Serviço Gráfico — clube que o ogol não tem; entra só pela RSSSF
- vencedor da final pelos jogos (Civilsan) diferente do campeão oficial (Grêmio Brasiliense); fica o oficial

### 1971

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CEUB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Colombo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Jaguar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Serviço Gráfico
- CEUB — clube que o ogol não tem; entra só pela RSSSF
- Colombo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Colombo)
- Jaguar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Jaguar-DF)
- Serviço Gráfico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Serviço Gráfico)

### 1972

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CEUB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Carioca
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Colombo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Piloto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Serviço Gráfico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Serviço Social
- CEUB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CEUB)
- Carioca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Carioca-DF)
- Colombo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Colombo)
- Piloto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Piloto)
- Serviço Gráfico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Serviço Gráfico)
- Serviço Social — clube que o ogol não tem; entra só pela RSSSF

### 1973

- tabela publicada x jogos — Fase final / -: CEUB tabela [20, 14, 3, 3, 41, 15] jogos [20, 14, 3, 3, 39, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Atlético (Brazlândia) tabela [17, 8, 3, 6, 26, 23] jogos [17, 8, 3, 6, 25, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Jaguar-DF tabela [17, 8, 2, 7, 20, 20] jogos [17, 8, 2, 7, 18, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Humaitá (Guará) tabela [17, 5, 7, 5, 27, 28] jogos [17, 5, 7, 5, 27, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Luziânia tabela [17, 3, 6, 8, 17, 26] jogos [17, 3, 6, 8, 17, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: América (Sobradinho) tabela [17, 4, 2, 11, 18, 42] jogos [17, 4, 2, 11, 17, 42] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Carioca-DF tabela [17, 2, 3, 12, 13, 34] jogos [17, 2, 3, 12, 13, 30] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CEUB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Carioca
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Jaguar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Relações Exteriores
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Serviço Gráfico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Unidos de Sobradinho
- CEUB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CEUB)
- Carioca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Carioca-DF)
- Jaguar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Jaguar-DF)
- Relações Exteriores — clube que o ogol não tem; entra só pela RSSSF
- Serviço Gráfico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Serviço Gráfico)
- Unidos de Sobradinho — clube que o ogol não tem; entra só pela RSSSF

### 1974

- tabela publicada x jogos — Fase final / -: Taguatinga tabela [12, 9, 2, 1, 21, 5] jogos [12, 6, 3, 3, 18, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Jaguar-DF tabela [12, 8, 0, 4, 21, 11] jogos [12, 7, 0, 5, 19, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: CEUB tabela [9, 4, 1, 4, 14, 8] jogos [9, 6, 1, 2, 17, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Humaitá (Guará) tabela [9, 3, 2, 4, 8, 15] jogos [9, 3, 2, 4, 12, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Relações Exteriores tabela [10, 3, 1, 6, 8, 22] jogos [10, 0, 2, 8, 7, 36] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Unidos de Sobradinho tabela [5, 0, 0, 5, 0, 5] jogos [6, 4, 0, 2, 12, 3] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Luziânia tabela [3, 0, 0, 3, 0, 6] jogos [4, 0, 2, 2, 2, 6] — a tabela conta 3 jogos e as fontes trazem 4
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CEUB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Jaguar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Relações Exteriores
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Unidos de Sobradinho
- CEUB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CEUB)
- Jaguar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Jaguar-DF)
- Relações Exteriores — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Relações Exteriores)
- Unidos de Sobradinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Unidos de Sobradinho)

### 1975

- tabela publicada x jogos — Fase final / -: Canarinho tabela [14, 5, 2, 7, 16, 23] jogos [14, 5, 2, 7, 15, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Humaitá (Guará) tabela [14, 1, 4, 9, 13, 38] jogos [14, 1, 4, 9, 13, 37] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CEUB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSU
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Canarinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guadalajara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Relações Exteriores
- CEUB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CEUB)
- CSU — clube que o ogol não tem; entra só pela RSSSF
- Canarinho — clube que o ogol não tem; entra só pela RSSSF
- Guadalajara — clube que o ogol não tem; entra só pela RSSSF
- Relações Exteriores — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Relações Exteriores)

### 1976

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CEUB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Canarinho
- CEUB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CEUB)
- Canarinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Canarinho)
- no fim da classificação: CEUB (NO_FIM)

### 1977

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Canarinho
- Canarinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Canarinho)

### 1978

- jogo anulado ou cancelado fica de fora: Taguatinga 0-0 Brasília EC (1978-09-17) [Cancelled]  (O Taguatinga utilizou o jogador Zecão irregularmente. Nova partida realizada em 22/11)]
- jogo anulado ou cancelado fica de fora: Taguatinga 2-0 Gama (1978-09-24) [Cancelled]  (O Taguatinga utilizou o jogador Zecão irregularmente. Nova partida realizada em 30/11)]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)

### 1979

- 2 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)

### 1980

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)

### 1981

- tabela publicada x jogos — Fase final / -: Taguatinga tabela [27, 16, 7, 4, 32, 15] jogos [27, 16, 7, 4, 33, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Guará tabela [23, 11, 5, 7, 22, 14] jogos [23, 11, 5, 7, 22, 15] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)

### 1982

- tabela publicada x jogos — Fase única / -: Guará tabela [6, 3, 3, 0, 7, 0] jogos [29, 11, 14, 4, 29, 15] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — Fase única / -: Gama tabela [6, 3, 2, 1, 8, 5] jogos [24, 6, 10, 8, 23, 26] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase única / -: Tiradentes-DF tabela [6, 2, 4, 0, 8, 1] jogos [27, 12, 9, 6, 34, 15] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase única / -: Taguatinga tabela [6, 2, 3, 1, 4, 2] jogos [21, 8, 10, 3, 19, 10] — a tabela conta 6 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase única / -: Brasília tabela [6, 2, 2, 2, 5, 6] jogos [29, 12, 12, 5, 28, 19] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — Fase única / -: Ceilândia tabela [6, 1, 1, 4, 3, 11] jogos [18, 3, 4, 11, 8, 32] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase única / -: Sobradinho tabela [6, 0, 1, 5, 2, 12] jogos [18, 0, 3, 15, 6, 30] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 1º Turno / -: Guará tabela [3, 3, 0, 0, 7, 3] jogos [29, 11, 14, 4, 29, 15] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 1º Turno / -: Brasília tabela [3, 1, 1, 1, 4, 4] jogos [29, 12, 12, 5, 28, 19] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 1º Turno / -: Gama tabela [3, 0, 2, 1, 3, 4] jogos [24, 6, 10, 8, 23, 26] — a tabela conta 3 jogos e as fontes trazem 24
- tabela publicada x jogos — 1º Turno / -: Tiradentes-DF tabela [3, 0, 1, 2, 1, 4] jogos [27, 12, 9, 6, 34, 15] — a tabela conta 3 jogos e as fontes trazem 27
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Tiradentes-DF tabela [6, 4, 0, 2, 10, 5] jogos [27, 12, 9, 6, 34, 15] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Guará tabela [6, 3, 2, 1, 8, 3] jogos [29, 11, 14, 4, 29, 15] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Brasília tabela [6, 3, 2, 1, 8, 5] jogos [29, 12, 12, 5, 28, 19] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Taguatinga tabela [6, 3, 2, 1, 5, 4] jogos [21, 8, 10, 3, 19, 10] — a tabela conta 6 jogos e as fontes trazem 21
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Gama tabela [6, 1, 2, 3, 5, 8] jogos [24, 6, 10, 8, 23, 26] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Ceilândia tabela [6, 1, 2, 3, 2, 9] jogos [18, 3, 4, 11, 8, 32] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Sobradinho tabela [6, 0, 2, 4, 3, 7] jogos [18, 0, 3, 15, 6, 30] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Brasília tabela [3, 2, 1, 0, 4, 1] jogos [29, 12, 12, 5, 28, 19] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Gama tabela [3, 1, 1, 1, 3, 3] jogos [24, 6, 10, 8, 23, 26] — a tabela conta 3 jogos e as fontes trazem 24
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Tiradentes-DF tabela [3, 0, 2, 1, 1, 2] jogos [27, 12, 9, 6, 34, 15] — a tabela conta 3 jogos e as fontes trazem 27
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Guará tabela [3, 0, 2, 1, 2, 4] jogos [29, 11, 14, 4, 29, 15] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 1º Turno / -: Tiradentes-DF tabela [6, 4, 2, 0, 8, 1] jogos [9, 4, 4, 1, 9, 3] — a tabela conta 6 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Guará tabela [6, 2, 4, 0, 4, 1] jogos [9, 2, 6, 1, 6, 5] — a tabela conta 6 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Brasília tabela [6, 2, 3, 1, 4, 2] jogos [9, 4, 4, 1, 8, 3] — a tabela conta 6 jogos e as fontes trazem 9
- tabela publicada x jogos — 1º Turno / -: Gama tabela [6, 1, 3, 2, 4, 6] jogos [9, 2, 4, 3, 7, 9] — a tabela conta 6 jogos e as fontes trazem 9
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- campeão pela lista oficial, Brasília; o 1º pela soma dos jogos da última fase é Guará (desempate, jogo extra ou pontos tirados fora de campo)

### 1983

- sem ocorrências

### 1984

- tabela publicada x jogos — 2º Turno / Grupo A: Sobradinho tabela [7, 4, 2, 1, 9, 6] jogos [9, 4, 2, 3, 9, 9] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / Grupo B: Brasília tabela [7, 5, 2, 0, 14, 2] jogos [9, 7, 2, 0, 17, 2] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 3º Turno / Grupo A: Taguatinga tabela [7, 4, 1, 2, 10, 5] jogos [9, 6, 1, 2, 18, 6] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 3º Turno / Grupo B: Tiradentes-DF tabela [7, 5, 1, 1, 8, 3] jogos [9, 5, 1, 3, 9, 11] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 4º Turno / Grupo A: Sobradinho tabela [7, 2, 3, 2, 8, 9] jogos [9, 2, 3, 4, 10, 15] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 4º Turno / Grupo B: Taguatinga tabela [7, 5, 1, 1, 13, 6] jogos [9, 7, 1, 1, 19, 8] — a tabela conta 7 jogos e as fontes trazem 9
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco da Gama
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Vasco da Gama — clube que o ogol não tem; entra só pela RSSSF
- vice pela Wikipédia: Sobradinho (Wikipédia e Futebol Nacional (Sobradinho); o 2º da tabela é o Taguatinga)

### 1985

- sem ocorrências

### 1986

- tabela publicada x jogos — 1º Turno / -: Gama tabela [7, 3, 2, 2, 7, 7] jogos [7, 2, 3, 2, 7, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Tiradentes-DF tabela [7, 2, 3, 2, 8, 5] jogos [7, 2, 4, 1, 8, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Taguatinga tabela [7, 4, 1, 2, 10, 8] jogos [7, 3, 2, 2, 10, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Sobradinho tabela [7, 3, 1, 3, 7, 8] jogos [7, 3, 2, 2, 5, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Guará tabela [7, 1, 1, 5, 5, 12] jogos [7, 1, 1, 5, 4, 10] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)

### 1987

- tabela publicada x jogos — 2º Turno / -: Taguatinga tabela [7, 4, 3, 0, 8, 2] jogos [7, 3, 4, 0, 7, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Gama tabela [7, 2, 2, 3, 6, 7] jogos [7, 2, 3, 2, 6, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Guará tabela [7, 2, 5, 0, 8, 5] jogos [7, 3, 4, 0, 8, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Sobradinho tabela [7, 1, 3, 3, 5, 10] jogos [7, 1, 2, 4, 3, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Brasília tabela [21, 10, 8, 3, 28, 14] jogos [26, 12, 10, 4, 32, 17] — a tabela conta 21 jogos e as fontes trazem 26
- tabela publicada x jogos — 3º Turno / -: Taguatinga tabela [21, 9, 8, 4, 24, 10] jogos [26, 10, 11, 5, 29, 14] — a tabela conta 21 jogos e as fontes trazem 26
- tabela publicada x jogos — 3º Turno / -: Guará tabela [21, 9, 8, 4, 27, 19] jogos [26, 11, 8, 7, 29, 22] — a tabela conta 21 jogos e as fontes trazem 26
- tabela publicada x jogos — 3º Turno / -: Ceilândia tabela [21, 8, 8, 5, 21, 16] jogos [22, 8, 9, 5, 21, 16] — a tabela conta 21 jogos e as fontes trazem 22
- tabela publicada x jogos — 3º Turno / -: Sobradinho tabela [21, 5, 10, 6, 15, 19] jogos [21, 5, 9, 7, 13, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Gama tabela [21, 5, 7, 9, 16, 26] jogos [21, 5, 8, 8, 16, 25] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)

### 1988

- tabela publicada x jogos — 1º Turno / -: Tiradentes-DF tabela [14, 8, 4, 2, 18, 6] jogos [14, 8, 5, 1, 18, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Brasília tabela [14, 5, 3, 6, 13, 13] jogos [14, 5, 3, 6, 13, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Planaltina tabela [14, 4, 5, 5, 10, 14] jogos [14, 3, 6, 5, 10, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Gama tabela [14, 3, 7, 4, 3, 8] jogos [14, 2, 8, 4, 3, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Sobradinho tabela [14, 1, 3, 10, 3, 24] jogos [14, 1, 4, 9, 3, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Planaltina tabela [14, 3, 4, 7, 7, 15] jogos [14, 3, 4, 7, 8, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Ceilândia tabela [14, 1, 5, 8, 9, 19] jogos [14, 1, 5, 8, 9, 20] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- campeão pela lista oficial, Tiradentes-DF; o 1º pela soma dos jogos da última fase é Guará (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Guará (Wikipédia e Futebol Nacional (Guará); o 2º da tabela é o Taguatinga)

### 1989

- tabela publicada x jogos — 2º Turno / -: Tiradentes-DF tabela [4, 3, 1, 0, 7, 3] jogos [23, 11, 9, 3, 28, 14] — a tabela conta 4 jogos e as fontes trazem 23
- tabela publicada x jogos — 2º Turno / -: Brasília tabela [7, 2, 3, 2, 2, 6] jogos [21, 4, 9, 8, 15, 22] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno / -: Guará tabela [7, 1, 4, 2, 2, 9] jogos [29, 9, 8, 12, 30, 37] — a tabela conta 7 jogos e as fontes trazem 29
- tabela publicada x jogos — 3º Turno / -: Ceilândia tabela [4, 2, 1, 1, 9, 6] jogos [29, 11, 11, 7, 29, 23] — a tabela conta 4 jogos e as fontes trazem 29
- tabela publicada x jogos — 3º Turno / -: Tiradentes-DF tabela [7, 3, 3, 1, 1, 11] jogos [23, 11, 9, 3, 28, 14] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — 3º Turno / -: Brasília tabela [7, 1, 3, 3, 3, 5] jogos [21, 4, 9, 8, 15, 22] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — 3º Turno - Final / -: Sobradinho tabela [21, 14, 4, 3, 3, 32] jogos [31, 17, 7, 7, 41, 26] — a tabela conta 21 jogos e as fontes trazem 31
- tabela publicada x jogos — 3º Turno - Final / -: Tiradentes-DF tabela [21, 11, 8, 2, 2, 26] jogos [23, 11, 9, 3, 28, 14] — a tabela conta 21 jogos e as fontes trazem 23
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- vencedor da final pelos jogos (Sobradinho) diferente do campeão oficial (Taguatinga); fica o oficial

### 1990

- sem ocorrências

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Samambaia
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Samambaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Samambaia)

### 1995

- tabela publicada x jogos — 2º Turno - Final / -: Gama tabela [18, 11, 4, 3, 25, 9] jogos [30, 15, 11, 4, 36, 13] — a tabela conta 18 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno - Final / -: Brasília tabela [18, 8, 7, 3, 27, 17] jogos [28, 11, 10, 7, 34, 28] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno - Final / -: Guará tabela [18, 6, 10, 2, 22, 10] jogos [24, 9, 11, 4, 28, 14] — a tabela conta 18 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno - Final / -: Planaltina tabela [18, 9, 2, 7, 26, 16] jogos [22, 9, 4, 9, 28, 21] — a tabela conta 18 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno - Final / -: Sobradinho tabela [18, 7, 3, 6, 22, 19] jogos [20, 7, 6, 7, 22, 20] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno - Final / -: Tiradentes-DF tabela [18, 6, 4, 8, 14, 23] jogos [20, 7, 4, 9, 15, 25] — a tabela conta 18 jogos e as fontes trazem 20
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Samambaia
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Samambaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Samambaia)

### 1996

- tabela publicada x jogos — Torneio de rebaixamento / -: Brasília tabela [6, 4, 2, 0, 11, 3] jogos [6, 4, 2, 0, 12, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Torneio de rebaixamento / -: Tiradentes-DF tabela [6, 1, 3, 2, 6, 12] jogos [6, 1, 3, 2, 4, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Torneio de rebaixamento / -: Samambaia tabela [6, 0, 4, 2, 3, 4] jogos [6, 1, 4, 1, 4, 4] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brazlândia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Samambaia
- Brazlândia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Braz FC)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Samambaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Samambaia)

### 1997

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brazlândia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Pedro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Brazlândia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Braz FC)
- Dom Pedro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Pedro)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)

### 1998

- tabela publicada x jogos — Primeira fase / -: Itapuã tabela [9, 2, 3, 4, 10, 18] jogos [9, 2, 3, 4, 11, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Guará tabela [9, 6, 1, 2, 12, 7] jogos [15, 9, 3, 3, 18, 8] — a tabela conta 9 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Ceilandense tabela [9, 5, 2, 2, 14, 9] jogos [15, 6, 3, 6, 20, 22] — a tabela conta 9 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Taguatinga tabela [9, 4, 4, 1, 7, 1] jogos [15, 5, 5, 5, 13, 15] — a tabela conta 9 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Gama tabela [9, 4, 3, 2, 12, 7] jogos [15, 9, 4, 2, 25, 10] — a tabela conta 9 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Brasília tabela [9, 4, 0, 5, 12, 14] jogos [9, 4, 0, 5, 12, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Botafogo Sobradinho tabela [9, 3, 0, 6, 8, 11] jogos [9, 2, 1, 6, 8, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Ceilandense tabela [18, 9, 4, 5, 24, 18] jogos [18, 9, 5, 4, 24, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Botafogo Sobradinho tabela [18, 6, 4, 8, 15, 18] jogos [18, 5, 5, 8, 15, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Brasília tabela [18, 6, 4, 8, 23, 28] jogos [18, 6, 4, 8, 23, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Itapuã tabela [18, 4, 4, 10, 20, 36] jogos [18, 4, 4, 10, 21, 36] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Gama tabela [6, 5, 1, 0, 13, 3] jogos [24, 16, 6, 2, 46, 15] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Guará tabela [6, 3, 2, 1, 6, 1] jogos [24, 12, 7, 5, 28, 18] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Taguatinga tabela [6, 1, 1, 4, 6, 14] jogos [24, 9, 7, 8, 24, 23] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Ceilandense tabela [6, 1, 0, 5, 6, 13] jogos [24, 10, 5, 9, 30, 31] — a tabela conta 6 jogos e as fontes trazem 24
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Itapuã
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- Itapuã — clube que o ogol não tem; entra só pela RSSSF
- Segunda fase: Gama +1 ponto(s) (tabela da página: 17 pontos com 5 V e 1 E; a página fala em pontos de bônus)
- Segunda fase: Guará +1 ponto(s) (tabela da página: 12 pontos com 3 V e 2 E; a página fala em pontos de bônus)

### 1999

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brazlândia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Brazlândia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Braz FC)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- 5 datas corrigidas (datas_corrigidas.csv; ex.: Brasília x Taguatinga 1999-06-03 -> 1999-06-06, Futebol Nacional (06/06/1999): a página da RSSSF dá a mesma data, 03/06, a duas rodadas seguidas)

### 2000

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brazlândia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Pedro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guará
- Brazlândia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Braz FC)
- Dom Pedro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Pedro)
- Guará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guará)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Gama

### 2001

- sem ocorrências

### 2002

- Fase classificatória: Candango EC -2 ponto(s) (tabela da página: 38 pontos com 12 V e 4 E; punição ou bônus)

### 2003

- sem ocorrências

### 2004

- tabela publicada x jogos — 1º Turno / Grupo B: Braz FC tabela [5, 0, 1, 4, 4, 16] jogos [5, 0, 1, 4, 4, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Gama tabela [6, 4, 0, 2, 13, 10] jogos [6, 4, 0, 2, 13, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Dom Pedro tabela [6, 3, 0, 3, 7, 9] jogos [6, 3, 0, 3, 11, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Bandeirante-DF tabela [6, 1, 1, 4, 9, 13] jogos [6, 1, 1, 4, 7, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Brasiliense 2-0 Candango EC, ogol Candango EC 0-2 Brasiliense (2004-02-29); fica a RSSSF
- 1º Turno / Grupo B: Sobradinho +3 ponto(s) (tabela da página: 5 pontos com 0 V e 2 E; punição ou bônus)

### 2005

- tabela publicada x jogos — Primeira fase / Grupo B: Luziânia tabela [10, 4, 3, 3, 11, 7] jogos [10, 4, 3, 3, 13, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 2006

- tabela publicada x jogos — Primeira fase / Grupo B: Luziânia tabela [8, 4, 2, 2, 14, 7] jogos [8, 4, 2, 2, 13, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Guará tabela [8, 1, 0, 7, 5, 27] jogos [8, 1, 0, 7, 5, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Ceilândia 1-2 Luziânia: RSSSF 2006-03-05, ogol 2006-02-12; fica a da RSSSF

### 2007

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Paranoá 2-0 Dom Pedro: RSSSF 2007-04-21, ogol 2007-04-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Luziânia 0-1 Botafogo-DF: RSSSF 2007-04-21, ogol 2007-04-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Ceilândia 0-1 Unaí EC: RSSSF 2007-04-21, ogol 2007-04-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasiliense 2-2 Gama: RSSSF 2007-04-21, ogol 2007-04-14; fica a da RSSSF
- datas_corrigidas.csv: Paranoá x Dom Pedro achado pelo confronto e o placar (data no pacote 2007-04-21, na linha 2007-04-14) -> 2007-04-21
- datas_corrigidas.csv: Luziânia x Botafogo-DF achado pelo confronto e o placar (data no pacote 2007-04-21, na linha 2007-04-14) -> 2007-04-21
- datas_corrigidas.csv: Brasiliense x Gama achado pelo confronto e o placar (data no pacote 2007-04-21, na linha 2007-04-14) -> 2007-04-21
- datas_corrigidas.csv: Ceilândia x Unaí EC achado pelo confronto e o placar (data no pacote 2007-04-21, na linha 2007-04-14) -> 2007-04-21
- 4 datas corrigidas (datas_corrigidas.csv; ex.: Paranoá x Dom Pedro 2007-04-14 -> 2007-04-21, página da RSSSF ("Round 13 [Apr 21]") e Futebol Nacional (21/04/2007); o ogol dá 14/04, a data da rodada anterior)
- Fase única: Luziânia -3 ponto(s) (tabela da página: 7 pontos com 2 V e 4 E; punição ou bônus)

### 2008

- sem ocorrências

### 2009

- sem ocorrências

### 2010

- sem ocorrências

### 2011

- placar diferente no ogol — Formosa x Gama (2011-01-30): RSSSF 3-1, ogol 2-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Brasília 0-4 Brasiliense: RSSSF 2011-02-05, ogol 2011-02-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Candango EC 1-1 Botafogo-DF: RSSSF 2011-02-05, ogol 2011-02-09; fica a da RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Brasiliense

### 2012

- tabela publicada x jogos — 2º Turno / Grupo A: Sobradinho tabela [5, 4, 1, 0, 16, 10] jogos [5, 4, 1, 0, 14, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo A: Legião tabela [5, 3, 0, 2, 9, 6] jogos [5, 3, 0, 2, 9, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo A: Brasiliense tabela [5, 2, 1, 2, 14, 7] jogos [5, 2, 1, 2, 10, 6] — placar diverge entre RSSSF e ogol em Luziânia x Brasiliense (3-0 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / Grupo A: Sobradinho tabela [5, 4, 1, 0, 16, 10] jogos [5, 4, 1, 0, 14, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo A: Legião tabela [5, 3, 0, 2, 9, 6] jogos [5, 3, 0, 2, 9, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo A: Brasiliense tabela [5, 2, 1, 2, 14, 7] jogos [5, 2, 1, 2, 10, 6] — placar diverge entre RSSSF e ogol em Luziânia x Brasiliense (3-0 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / Grupo B: Ceilândia tabela [5, 4, 1, 0, 18, 6] jogos [5, 4, 1, 0, 12, 5] — placar diverge entre RSSSF e ogol em Ceilandense x Ceilândia (2-2 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / Grupo B: Capital CF tabela [5, 3, 1, 1, 9, 7] jogos [5, 3, 1, 1, 8, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo B: Gama tabela [5, 2, 0, 3, 7, 11] jogos [5, 2, 0, 3, 6, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo B: Ceilândia tabela [5, 4, 1, 0, 18, 6] jogos [5, 4, 1, 0, 12, 5] — placar diverge entre RSSSF e ogol em Ceilandense x Ceilândia (2-2 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / Grupo B: Capital CF tabela [5, 3, 1, 1, 9, 7] jogos [5, 3, 1, 1, 8, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo B: Gama tabela [5, 2, 0, 3, 7, 11] jogos [5, 2, 0, 3, 6, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Ceilândia tabela [17, 11, 3, 3, 37, 15] jogos [17, 11, 3, 3, 31, 14] — placar diverge entre RSSSF e ogol em Ceilandense x Ceilândia (2-2 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Brasiliense tabela [14, 8, 3, 3, 39, 13] jogos [14, 8, 3, 3, 35, 12] — placar diverge entre RSSSF e ogol em Luziânia x Brasiliense (3-0 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Sobradinho tabela [14, 7, 2, 5, 32, 28] jogos [14, 7, 2, 5, 30, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Gama tabela [14, 6, 1, 7, 30, 25] jogos [14, 6, 1, 7, 29, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Capital CF tabela [12, 4, 2, 6, 17, 22] jogos [12, 4, 2, 6, 16, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Legião tabela [12, 4, 1, 7, 14, 23] jogos [12, 4, 1, 7, 14, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — Luziânia x Brasiliense (2012-04-08): RSSSF 3-0, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Ceilandense x Ceilândia (2012-04-08): RSSSF 2-2, ogol 2-1; fica o da RSSSF
- só na RSSSF (não achado no ogol): Botafogo-DF 1-3 Formosa (2012-03-21)
- só na RSSSF (não achado no ogol): Gama 4-2 Sobradinho (2012-03-22)
- só na RSSSF (não achado no ogol): Gama 0-0 Formosa (2012-03-25)
- só na RSSSF (não achado no ogol): Brasiliense 4-1 Gama (2012-05-02)
- só na RSSSF (não achado no ogol): Ceilandense 1-3 Luziânia (2012-05-03)
- só na RSSSF (não achado no ogol): Brasiliense 6-0 Luziânia (2012-05-05)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Ceilândia

### 2013

- jogos do Futebol Nacional (76): a página do Futebol Nacional para na 6ª rodada da 1ª fase (38 jogos); o Futebol Nacional tem 76

### 2014

- jogo anulado ou cancelado fica de fora: Unaí - Brasiliense (2014-03-28) [W.O.: victory awarded to Brasiliense; Cancelled] (Unaí não compareceu (na verdade compareceu ao Estádio Frei Norberto, em Paracatu) em 28/03. Após liminar conseguiu o segundo jogo em 12/04, cancelado os jogos de ida e volta.)]
- jogo anulado ou cancelado fica de fora: Brasiliense 1-0 Unaí (2014-03-30) [Cancelled] (Como o Unaí conseguiu na justiça o direito de jogar a primeira partida novamente, a segunda partida foi cancelada e reagendada para o dia 20/04.)]
- placar diferente no ogol — Brasília x Luziânia (2014-03-17): RSSSF 0-0, ogol 3-2; fica o da RSSSF
- só na RSSSF (não achado no ogol): Brasília 3-2 Formosa (2014-03-13)
- W.O. do ogol sem vencedor que a tabela publicada decida, fica de fora: Brasília x Formosa (2014-01-18)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Luziânia

### 2015

- tabela publicada x jogos — Primeira fase / -: Ceilândia tabela [10, 4, 4, 2, 14, 8] jogos [10, 4, 4, 2, 11, 8] — placar diverge entre RSSSF e ogol em Ceilândia x Unaí EC (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Unaí EC tabela [10, 3, 3, 4, 11, 14] jogos [10, 3, 3, 4, 11, 11] — placar diverge entre RSSSF e ogol em Ceilândia x Unaí EC (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Cruzeiro-DF tabela [10, 2, 3, 5, 7, 13] jogos [10, 2, 3, 5, 7, 10] — placar diverge entre RSSSF e ogol em Cruzeiro-DF x Santa Maria-DF (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Santa Maria-DF tabela [10, 1, 3, 6, 10, 16] jogos [10, 1, 3, 6, 7, 16] — placar diverge entre RSSSF e ogol em Cruzeiro-DF x Santa Maria-DF (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — Brasília x Santa Maria-DF (2015-03-25): RSSSF 2-1, ogol 3-1; fica o da RSSSF

### 2016

- jogos do Futebol Nacional (80): a página do Futebol Nacional só tem a 1ª rodada (8 jogos); o Futebol Nacional tem 80
- rebaixados pela regra escrita na página (os últimos da classificação final): Cruzeiro-DF, SESP Brasília

### 2017

- sem ocorrências

### 2018

- sem ocorrências

### 2019

- sem ocorrências

### 2020

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Gama

### 2021

- sem ocorrências

### 2022

- jogos do Futebol Nacional (59): a página do Futebol Nacional para na 1ª rodada da 2ª fase, sem a final (48 jogos); o Futebol Nacional tem 59
- rebaixados pela regra escrita na página (os últimos da classificação final): Luziânia, Unaí EC

### 2023

- sem ocorrências

### 2024

- sem ocorrências

### 2025

- jogo só no ogol, incluído em Primeira fase: Paranoá 2-0 Legião (2025-01-18)
- jogo só no ogol, incluído em Primeira fase: Ceilândia 1-0 Real Brasília (2025-01-18)
- jogo só no ogol, incluído em Primeira fase: Gama 0-0 Sobradinho (2025-01-18)
- jogo só no ogol, incluído em Primeira fase: Capital CF 4-1 Ceilandense (2025-01-19)
- jogo só no ogol, incluído em Primeira fase: Brasiliense 2-1 Samambaia (2025-01-19)
- jogo só no ogol, incluído em Primeira fase: Real Brasília 0-3 Brasiliense (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Ceilandense 0-2 Ceilândia (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Legião 0-3 Gama (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Sobradinho 0-1 Paranoá (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Samambaia 1-0 Capital CF (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Ceilândia 1-0 Sobradinho (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Paranoá 2-0 Samambaia (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Capital CF 2-0 Real Brasília (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Gama 1-0 Ceilandense (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Brasiliense 3-0 Legião (2025-01-30)
- jogo só no ogol, incluído em Primeira fase: Ceilandense 1-1 Real Brasília (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Sobradinho 1-1 Capital CF (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Gama 1-0 Paranoá (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Ceilândia 0-1 Brasiliense (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: Legião 0-4 Samambaia (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: Samambaia 0-1 Gama (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: Paranoá 1-2 Ceilândia (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: Real Brasília 1-3 Sobradinho (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Capital CF 1-0 Legião (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Brasiliense 2-0 Ceilandense (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Ceilandense 3-4 Paranoá (2025-02-12)
- jogo só no ogol, incluído em Primeira fase: Samambaia 1-0 Sobradinho (2025-02-12)
- jogo só no ogol, incluído em Primeira fase: Gama 1-0 Real Brasília (2025-02-13)
- jogo só no ogol, incluído em Primeira fase: Legião 1-2 Ceilândia (2025-02-13)
- jogo só no ogol, incluído em Primeira fase: Paranoá 1-2 Capital CF (2025-02-15)
- jogo só no ogol, incluído em Primeira fase: Sobradinho 0-0 Brasiliense (2025-02-16)
- jogo só no ogol, incluído em Primeira fase: Legião 1-1 Ceilandense (2025-02-16)
- jogo só no ogol, incluído em Primeira fase: Real Brasília 1-1 Samambaia (2025-02-17)
- jogo só no ogol, incluído em Primeira fase: Ceilândia 2-0 Gama (2025-02-17)
- jogo só no ogol, incluído em Primeira fase: Samambaia 0-1 Ceilandense (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Paranoá 2-1 Real Brasília (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Sobradinho 2-0 Legião (2025-02-23)
- jogo só no ogol, incluído em Primeira fase: Brasiliense 2-0 Gama (2025-02-23)
- jogo só no ogol, incluído em Primeira fase: Capital CF 4-1 Ceilândia (2025-02-23)
- jogo só no ogol, incluído em Primeira fase: Capital CF 3-0 Brasiliense (2025-02-27)
- jogo só no ogol, incluído em Primeira fase: Ceilândia 1-1 Samambaia (2025-03-08)
- jogo só no ogol, incluído em Primeira fase: Real Brasília 2-1 Legião (2025-03-08)
- jogo só no ogol, incluído em Primeira fase: Ceilandense 1-3 Sobradinho (2025-03-08)
- jogo só no ogol, incluído em Primeira fase: Brasiliense 2-0 Paranoá (2025-03-08)
- jogo só no ogol, incluído em Primeira fase: Gama 0-0 Capital CF (2025-03-08)
- jogo só no ogol, incluído em Semifinal: Gama 3-0 Brasiliense (2025-03-15)
- jogo só no ogol, incluído em Semifinal: Ceilândia 1-1 Capital CF (2025-03-16)
- jogo só no ogol, incluído em Semifinal: Capital CF 2-1 Ceilândia (2025-03-22)
- jogo só no ogol, incluído em Semifinal: Brasiliense 0-0 Gama (2025-03-26)
- jogo só no ogol, incluído em Final: Capital CF 1-1 Gama (2025-03-29)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Gama

### 2026

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- rebaixados pelo nome escrito no texto da página: ARUC, Brasília

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-df1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
