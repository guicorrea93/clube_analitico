# Terceira Divisão Paraguaia (`par-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/par-3/pacote/`, do código `coleta/par-3/` e do relatório `docs/coleta/par-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 83, de 1939 a 2026; 59 sem jogos.
- **Jogos:** 4025 (4018 com placar); **gols:** 11607; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 61; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 25 edições; **tabelas publicadas guardadas para conferência:** 357 linhas.
- **No banco:** ainda não; **último commit do pacote:** 8c115538f.
- **Observação da competição:** 3º nível paraguaio da região de Assunção (a Primera B Metropolitana), 1939 a 2026, com o nome de cada época: Tercera División (1939-1951), Segunda de Ascenso (1952-1996), Primera de Ascenso (1997-2007) e Primera División B (2008 em diante). Uma edição por título da lista da RSSSF (2026 pela Wikipédia). O torneio do interior (Copa de Campeones da UFI, Primera B Nacional) não entra. Jogos de 2000 a 2026 (2000, 2002-2004 e 2012-2013 parciais; 2001, 2011 e 2014 sem jogos; 2020 cancelado) e o fim de 1964; os outros anos com o campeão e o vice.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível paraguaio (par-3): a Primera B da região de Assunção, 1939-2026 (escopo A, ok do Guilherme em
22/12/2026), uma edição por título da lista da RSSSF (para3champ.html, até 2025; 2026 pela Wikipédia):
- Tercera División (1939-1951) e Segunda de Ascenso (1952-1996; a RSSSF chama a época toda de "Segunda de Ascenso"): só o
  campeão (lista da RSSSF) e o vice (lista do artigo "Primera División B Metropolitana (Paraguay)" da Wikipédia em
  espanhol), mais os jogos do fim de 1964 (RSSSF);
- Primera de Ascenso (1997-2007) e Primera División B (2008-2026). Não houve torneio em 1945-1947; o de 1954 não terminou;
  o de 2020 foi cancelado (pandemia).
O torneio do interior (Copa de Campeones da UFI, 1998-2007; Primera B Nacional, 2011-2026) fica de fora (escopo A).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da par-1
  (data/coleta/par-1/rsssf/, só leitura): 1964 (os jogos finais), 2000 (parcial), 2002-2003 (semifinais e final), 2004-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/par-3/wikipedia/es_<chave>.txt): tabelas de 2005-2026 e
  jogos de 2012 e 2015-2026; nas edições com trechos, só as fases de wiki_fases;
```

**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/par-1/rsssf/`): jogos de 1964 e 2000-2010, tabelas e a lista de campeões. Wikipédia em espanhol (`data/coleta/par-3/wikipedia/`, páginas "Primera de Ascenso <ano>" e "Primera División B <ano>", e o artigo "Primera División B Metropolitana (Paraguay)"): jogos de 2012-2026, tabelas, segunda fonte do campeão e fonte do vice. A ESPN e o ogol não têm a Primera B.

**Clubes:** a identidade segue a par-1, a par-copa e a par-2, com regras da par-3 antes delas. Os três General Caballero de Assunção são clubes diferentes: o de Zeballos Cué ("General Caballero", o da par-1), o de Campo Grande (Club General Bernardino Caballero) e o de San Felipe. O 3 de Febrero da Primera B é o de Assunção (Ricardo Brugada). Times B campeões (Rubio Ñu 1941-1942, Sport Colombia 1944) entram como "(reservas)". Os repechajes contra o campeonato do interior (2012-2025) trazem clubes de lá, e em 2012 a seleção da Liga Concepcionera.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela); protestos ganhos no tribunal ficam com o placar de campo quando a tabela da página também fica. O repechaje e os desempates começam por "Desempate" e não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 7.
- **Edições com alguma tabela divergente** (10; motivo no relatório, na edição): 2005, 2006, 2008, 2010, 2017, 2018, 2019, 2022, 2023, 2024.
- **Edições sem tabela para conferir** (66): 1939, 1940, 1941, 1942, 1943, 1944, 1948, 1949, 1950, 1951, 1952, 1953, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2011, 2012, 2013, 2014.
- **Edições com menos jogos que o esperado:** 2008 (132 de 133).
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 2007 (157 de 156), 2009 (113 de 110), 2010 (91 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 2 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 990 | 97% | 0% | 99% | 7% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1359 | 99% | 0% | 99% | 2% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1674 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1939 a 1963: 0 clubes
- 1964: 2 clubes
- 1965 a 1999: 0 clubes
- 2000: 11 clubes
- 2001: 0 clubes
- 2002 a 2003: 4 clubes
- 2004 a 2005: 15 clubes
- 2006: 14 clubes
- 2007: 13 clubes
- 2008: 12 clubes
- 2009: 11 clubes
- 2010: 10 clubes
- 2011 a 2012: 12 clubes
- 2013 a 2014: 14 clubes
- 2015: 13 clubes
- 2016: 14 clubes
- 2017: 18 clubes
- 2018: 17 clubes
- 2019: 18 clubes
- 2021: 16 clubes
- 2022 a 2023: 17 clubes
- 2024 a 2025: 18 clubes
- 2026: 17 clubes

**Pontos por vitória:**

- 1939 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1939 a 1951: Tercera División <ano>
- 1952 a 1996: Segunda de Ascenso <ano>
- 1997 a 2007: Primera de Ascenso <ano>
- 2008 a 2026: Primera División B <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1939 a 1963: sem jogos (só o campeão e o vice)
- 1964: desempate + mata-mata
- 1965 a 1999: sem jogos (só o campeão e o vice)
- 2000: pontos corridos
- 2001: sem jogos (só o campeão e o vice)
- 2002 a 2003: mata-mata
- 2004 a 2010: pontos corridos
- 2011: sem jogos (só a tabela final)
- 2012 a 2013: pontos corridos + desempate
- 2014: sem jogos (só a tabela final)
- 2015 a 2018: pontos corridos + desempate
- 2019: pontos corridos
- 2021: pontos corridos + desempate
- 2022: pontos corridos
- 2023: pontos corridos + desempate
- 2024: pontos corridos
- 2025: pontos corridos + desempate
- 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1964: Desempate da vaga (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta)
- 2015: Primeira fase (liga); Desempate do 2º lugar (mata_mata, ida_volta); Desempate do acesso (mata_mata, ida_volta)
- 2016: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)
- 2017: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)
- 2018: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)
- 2021: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)
- 2023: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)
- 2025: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 13 edições
- Wikipédia: 9 edições
- RSSSF: 3 edições

**Observações das edições:**

- 1939: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1940: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1941: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1942: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1943: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1944: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1948: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1949: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1950: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1951: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1952: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1953: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1955: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1956: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1957: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1958: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1959: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1960: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1961: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1962: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1963: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1964: jogos parciais: só o desempate da Serie A e a final (RSSSF): as duas séries têm só a tabela de pontos, sem os jogos; campeão pela lista da RSSSF e vice pela lista da Wikipédia em espanhol
- 1965: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1966: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1967: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1968: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1969: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1970: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1971: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; vice: a Wikipédia em português (Primera División B Metropolitana, lista copiada da es) dá o Sportivo Ameliano; fica o da es até uma 3ª fonte
- 1972: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1973: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1974: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1975: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1976: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1977: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1978: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1979: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1980: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1981: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1982: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1983: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1984: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1985: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1986: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1987: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1988: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1989: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1990: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1991: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1992: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1993: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1994: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1995: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1996: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1997: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1998: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1999: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 2000: jogos parciais: só 18 jogos da fase regular (rodadas 1, 3 e duas sem número); a rodada 2 falta na RSSSF; sem classificação: os 18 jogos (3 ou 4 por clube, de 11 clubes) não fazem a tabela da temporada; campeão pela RSSSF ("Eventual Champions") e vice pela lista da Wikipédia em espanhol
- 2001: só o campeão e o vice: a RSSSF dá só os pontos do Apertura e do Clausura (sem jogos) e nenhuma outra fonte tem os jogos
- 2002: jogos parciais: só as semifinais (RSSSF): a final não tem placar ("beat") e a fase regular não tem jogos
- 2003: jogos parciais: só as semifinais e a final (RSSSF): a fase regular não tem jogos
- 2004: jogos parciais: 167 de 210 jogos: a RSSSF pula as rodadas 4 a 9 e dá o Sportivo Ameliano x Deportivo Recoleta da rodada 19 sem placar ("bt"); a classificação é a ordem da "Final Standing" da RSSSF (só os pontos)
- 2011: classificação pela tabela da Wikipédia em espanhol, que só tem os jogos e os pontos; nenhuma fonte tem os jogos
- 2012: jogos parciais: só as rodadas 1 a 4 e 22 da fase regular (30 de 132 jogos; a página não tem as outras), o desempate do último lugar e o repechaje; a classificação é a tabela final da página
- 2013: jogos parciais: só o repechaje contra o vice da Primera B Nacional (Ovetense): a fase regular não tem jogos em fonte nenhuma; a classificação é a tabela final da Wikipédia em espanhol
- 2014: classificação pela tabela da Wikipédia em espanhol, que só tem os jogos e os pontos; a página só tem os jogos do repechaje contra o vice da Primera B Nacional (Ovetense), que ficam de fora
- 2026: campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Silvio Pettirossi: 7
- Fernando de la Mora: 4
- Tacuary: 4
- Independiente de Campo Grande: 4
- Sportivo Trinidense: 4
- Deportivo Pinozá: 3
- Atlético Tembetary: 3
- Cerro Corá: 3
- Atlántida: 3
- Club Oriental (Paraguai): 3
- Atlético Colegiales: 3
- 12 de Octubre: 3
- Rubio Ñu (reservas): 2
- 12 de Octubre de Villa Aurelia: 2
- Sportivo Ameliano: 2
- Atlético Juventud: 2
- 12 de Octubre de Santo Domingo: 2
- Sport Colombia: 2
- Deportivo Recoleta: 2
- Valois Rivarola: 2
- General Caballero: 2
- Sportivo San Lorenzo: 2
- Olimpia de Itá: 2
- Sport Colombia (reservas): 1
- General Caballero de San Felipe: 1
- 24 de Setiembre de Asunción: 1
- 3 de Febrero de Asunción: 1
- Capitán Figari: 1
- Sportivo Iteño: 1
- Deportivo Humaitá: 1
- 8 de Diciembre de Caacupé: 1
- General Caballero de Campo Grande: 1
- Rubio Ñu: 1
- Presidente Hayes: 1
- River Plate de Asunción: 1
- 29 de Setiembre: 1
- Cristóbal Colón de Ñemby: 1
- Martín Ledesma: 1
- Deportivo Capiatá: 1
- Benjamín Aceval: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1939 | Deportivo Pinozá | — |
| 1940 | Deportivo Pinozá | — |
| 1941 | Rubio Ñu (reservas) | — |
| 1942 | Rubio Ñu (reservas) | — |
| 1943 | 12 de Octubre de Villa Aurelia | — |
| 1944 | Sport Colombia (reservas) | — |
| 1948 | Deportivo Pinozá | — |
| 1949 | Fernando de la Mora | — |
| 1950 | Fernando de la Mora | — |
| 1951 | General Caballero de San Felipe | Tacuary |
| 1952 | Silvio Pettirossi | — |
| 1953 | Tacuary | — |
| 1955 | Atlético Tembetary | — |
| 1956 | Cerro Corá | Club Oriental (Paraguai) |
| 1957 | Silvio Pettirossi | — |
| 1958 | Fernando de la Mora | Atlético Juventud |
| 1959 | Sportivo Ameliano | — |
| 1960 | Atlántida | Independiente de Campo Grande |
| 1961 | Tacuary | Peñarol (Paraguai) |
| 1962 | Independiente de Campo Grande | Club Oriental (Paraguai) |
| 1963 | Club Oriental (Paraguai) | — |
| 1964 | Atlético Juventud | Club Oriental (Paraguai) |
| 1965 | 12 de Octubre de Santo Domingo | Club Oriental (Paraguai) |
| 1966 | 24 de Setiembre de Asunción | General Genes |
| 1967 | Club Oriental (Paraguai) | Sportivo Trinidense |
| 1968 | Cerro Corá | Sport Colonial |
| 1969 | Sport Colombia | General Díaz |
| 1970 | 12 de Octubre de Villa Aurelia | General Díaz |
| 1971 | Deportivo Recoleta | Fernando de la Mora |
| 1972 | 3 de Febrero de Asunción | — |
| 1973 | Silvio Pettirossi | — |
| 1974 | Silvio Pettirossi | — |
| 1975 | Independiente de Campo Grande | — |
| 1976 | Cerro Corá | — |
| 1977 | Capitán Figari | General Genes |
| 1978 | Atlántida | General Caballero de Campo Grande |
| 1979 | Atlético Colegiales | Tacuary |
| 1980 | Independiente de Campo Grande | Tacuary |
| 1981 | Atlántida | Tacuary |
| 1982 | Sportivo Trinidense | General Caballero de Campo Grande |
| 1983 | Tacuary | Atlántida |
| 1984 | Silvio Pettirossi | Atlántida |
| 1985 | Sportivo Iteño | Cerro Corá |
| 1986 | Valois Rivarola | 24 de Setiembre de Asunción |
| 1987 | Sportivo Trinidense | General Caballero de Campo Grande |
| 1988 | Deportivo Humaitá | 29 de Setiembre |
| 1989 | 8 de Diciembre de Caacupé | 1° de Marzo (FDM) |
| 1990 | Sportivo Trinidense | General Caballero de Campo Grande |
| 1991 | Valois Rivarola | 12 de Octubre de Santo Domingo |
| 1992 | Atlético Tembetary | General Caballero de San Felipe |
| 1993 | General Caballero | 3 de Noviembre |
| 1994 | General Caballero de Campo Grande | Silvio Pettirossi |
| 1995 | Silvio Pettirossi | 12 de Octubre de Santo Domingo |
| 1996 | Atlético Juventud | Pilcomayo |
| 1997 | 12 de Octubre de Santo Domingo | Club Oriental (Paraguai) |
| 1998 | Club Oriental (Paraguai) | Silvio Pettirossi |
| 1999 | Tacuary | Independiente de Campo Grande |
| 2000 | General Caballero | Atlético Juventud |
| 2001 | Independiente de Campo Grande | General Caballero de Campo Grande |
| 2002 | Sportivo Trinidense | General Caballero de Campo Grande |
| 2003 | Fernando de la Mora | Silvio Pettirossi |
| 2004 | Silvio Pettirossi | General Díaz |
| 2005 | Rubio Ñu | Sportivo Trinidense |
| 2006 | Presidente Hayes | General Díaz |
| 2007 | Sport Colombia | Sportivo San Lorenzo |
| 2008 | Atlético Colegiales | Independiente de Campo Grande |
| 2009 | Sportivo San Lorenzo | Cerro Corá |
| 2010 | River Plate de Asunción | Martín Ledesma |
| 2011 | 29 de Setiembre | Resistencia |
| 2012 | 12 de Octubre | Martín Ledesma |
| 2013 | Olimpia de Itá | Sportivo Iteño |
| 2014 | Cristóbal Colón de Ñemby | Fernando de la Mora |
| 2015 | Olimpia de Itá | Fulgencio Yegros |
| 2016 | Martín Ledesma | Sportivo Ameliano |
| 2017 | Sportivo San Lorenzo | Atlético Colegiales |
| 2018 | 12 de Octubre | Tacuary |
| 2019 | Sportivo Ameliano | Tacuary |
| 2021 | Atlético Colegiales | Martín Ledesma |
| 2022 | Deportivo Recoleta | 24 de Setiembre de Valle Pucú |
| 2023 | Atlético Tembetary | Cristóbal Colón de J. Augusto Saldívar |
| 2024 | Deportivo Capiatá | River Plate de Asunción |
| 2025 | Benjamín Aceval | 3 de Noviembre |
| 2026 | 12 de Octubre | Atlántida |

**Rebaixados marcados na classificação:** 40 em 22 edições (só onde a tabela publicada marca a queda); quem mais caiu: Pilcomayo (3), Atlántida (3), General Caballero de Campo Grande (3), 12 de Octubre de Santo Domingo (3), Sportivo Ameliano (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004: General Díaz -1
- 2004: Atlético Colegiales -6
- 2015: Fulgencio Yegros +3
- 2015: Capitán Figari -3
- 2015: Atlético Colegiales +3
- 2015: Club Oriental (Paraguai) -3
- 2016: Deportivo Recoleta +5
- 2016: Capitán Figari +3
- 2016: Benjamín Aceval +3
- 2016: Cerro Corá -6
- 2016: 29 de Setiembre -3
- 2016: Club Oriental (Paraguai) -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/par-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **para03 · 1072:** «1-1 *» → «1-1 [* Fernando de la Mora qualify on season record]»: semifinal de ida e volta com a marca da nota no fim da linha: vai para a nota
- **para03 · 1078:** «1-0  2-4 pen» → «1-0  [2-4 pen]»: final de ida e volta com os pênaltis na mesma linha: vão para a nota, para o leitor ver os dois jogos

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **2008 · para08:1238:** [m = Club Oriental (Paraguai), v = 3 de Febrero de Asunción] a RSSSF repete o confronto (o jogo de volta com o mandante da ida) e deixa o inverso de fora (3 de Febrero x Oriental na rodada 4 e na 15): na 15 o mandante é o Oriental; 1-1
- **2025 · wiki-es_2025:1666:** [m = Benjamín Aceval, v = 29 de Setiembre] a página repete o confronto (o jogo de volta com o mandante da ida) e deixa o inverso de fora (29 de Setiembre x Benjamín Aceval na rodada 4 e na 21): na 21 o mandante é o Benjamín Aceval e o 3-0 é dele, como a tabela da página conta
- **2025 · wiki-es_2025:2434:** [m = Atlético Colegiales, v = 3 de Noviembre] a página repete o confronto (o jogo de volta com o mandante da ida) e deixa o inverso de fora (3 de Noviembre x Colegiales na rodada 16 e na 33): na 33 o mandante é o Colegiales; 2-2

### Divergências entre fontes já explicadas (`EXPLICACOES`, 16)

- **1964:** A RSSSF dá só a tabela de pontos das duas séries (Serie A e Serie B, sem os jogos): entram o desempate da Serie A (Atlético Juventud 2-0 Sport América) e a final (Atlético Juventud 4-0 Oriental). O desempate de promoção contra o General Genes (2º nível) fica de fora.
- **2000:** A RSSSF dá "Silvio Pettirossi (Encarnación)" na Primera B, que é da região de Assunção; o Pettirossi da Primera B em 2001 é o de Assunção (Barrio Republicano) e o de Encarnación joga a liga do interior: fica o de Assunção (a conferir com uma terceira fonte).
- **2002:** A final (Sportivo Trinidense x General Caballero de Campo Grande) não tem placar na RSSSF ("beat"): entram só as semifinais.
- **2005:** Cerro Corá 1-2 Resistencia (rodada 1): as duas tabelas (RSSSF e Wikipédia) dão a vitória ao Cerro Corá com os gols de campo (pontos dados no tribunal, sem nota); o jogo fica com o placar de campo. A RSSSF ainda dá 48 pontos ao Resistencia (12 vitórias e 9 empates fazem 45, como na Wikipédia).
- **2006:** Sportivo San Lorenzo: as duas tabelas dão 37-27 de gols e os jogos da RSSSF somam 35-25 (dois gols a mais de cada lado em algum jogo, sem nota).
- **2006:** Pilcomayo 1-0 Resistencia (rodada 18, para06:1331, "points awarded to Resistencia"): fica decidido fora de campo ("awd", sem placar oficial; o 1-0 de campo na observação). As duas tabelas (RSSSF para06:1139 e 1142; Wikipédia "Primera de Ascenso 2006") dão a vitória ao Resistencia (9-7-10, 34 pontos; Pilcomayo 7-8-11, 29) e contam os gols de campo (Resistencia 40-45, Pilcomayo 35-39), como a classificação do pacote. O 1-0 de campo como jogo normal, como sugere o PAR3-002 (23/12/2026), daria 8-7-11 e 31 pontos ao Resistencia, contra as duas tabelas: não entra.
- **2008:** a tabela da Wikipédia em espanhol não bate com os resultados da própria página: Atlántida e Pilcomayo com 23 jogos (são 22) e o Atlético Tembetary com uma derrota a mais. A tabela da RSSSF fecha.
- **2010:** Silvio Pettirossi: as duas tabelas dão 23-16 de gols e os jogos somam 24-17 (um gol a mais de cada lado em algum jogo, sem nota).
- **2016:** Quatro protestos ganhos no tribunal (nota da tabela da Wikipédia): Benjamín Aceval contra o 29 de Setiembre (rodada 13), Recoleta contra o Oriental (19) e contra o Cerro Corá (18), Capitán Figari contra o Cerro Corá. A tabela fecha com os jogos da página (os placares já vêm como o tribunal deu).
- **2017:** a tabela da Wikipédia em espanhol não bate com os resultados da própria página em 12 clubes (até 7 gols de diferença; os jogos são 306, os de todas as rodadas, sem confronto repetido). Há três protestos ganhos no tribunal mudam os pontos (nota da tabela da Wikipédia), mas a tabela continua contando o placar de campo nas vitórias, empates e derrotas: os jogos ficam com o placar de campo (Colegiales x Sport Colombia, rodada 3; Ameliano x Cerro Corá, 26; San Lorenzo x Pilcomayo, 27), mas eles não explicam o resto: sem outra fonte, ficam os jogos da página.
- **2017:** O repechaje pela permanência (Benjamín Aceval x Sportivo Limpeño) está só no texto da página, sem placar.
- **2018:** Dois protestos ganhos no tribunal mudam os pontos (nota da tabela da Wikipédia), mas a tabela continua contando o placar de campo nas vitórias, empates e derrotas: os jogos ficam com o placar de campo (Colegiales x Capitán Figari, rodada 18; Presidente Hayes x Cristóbal Colón de Ñemby, 17). No segundo, a tabela também tira os três gols do Cristóbal Colón no 3-3: daí os 3 gols de diferença dos dois.
- **2019:** a tabela da Wikipédia em espanhol não bate com os resultados da própria página em 11 clubes (1 a 4 gols e duas vitórias do Atlético Tembetary; sem nota de protesto e sem confronto repetido): sem outra fonte, ficam os jogos da página.
- **2022:** a tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol num jogo do Atlético Tembetary contra o General Caballero (a página não diz qual).
- **2023:** a tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol num jogo do 3 de Noviembre contra o Sportivo Limpeño (a página não diz qual).
- **2024:** a tabela da Wikipédia em espanhol não bate com os resultados da própria página em 4 clubes (Deportivo Capiatá, River Plate, Benjamín Aceval e 3 de Febrero: 1 ou 2 gols e um resultado). Sem outra fonte, ficam os jogos da página.

### Identidade dos clubes

Regras em `coleta/par-3/clubes_par3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível paraguaio (par-3): os da par-2 (coleta/par-2/clubes_par2.py, que já inclui a par-copa e a par-1) mais
os que só jogaram a Primera B. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos.

Times B (reservas) de clubes da 1ª, campeões da Tercera División ("Rubio Ñu (B)", "Sport Colombia (B)"), entram como
"<clube> (reservas)". Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Paraguai)"; conferido com todos os
pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (59):** 1939-1999 (menos 1964), 2001, 2011 e 2014 entram com o campeão (lista da RSSSF) e o vice (Wikipédia em espanhol; antes de 1951 a lista não tem vice). **Jogos parciais:** 1964 (desempate e final), 2000 (18 jogos), 2002 (semifinais), 2003 (semifinais e final), 2004 (sem as rodadas 4 a 9), 2012 (5 rodadas) e 2013 (só o repechaje).
- **Fora do pacote:** o torneio do interior (Copa de Campeones da UFI, 1998-2007; Primera B Nacional, 2011-2026), que é outro 3º nível paralelo; o desempate de promoção contra o 2º nível de 1964 e de 2008.
- **Edições sem jogos** (59): 1939, 1940, 1941, 1942, 1943, 1944, 1948, 1949, 1950, 1951, 1952, 1953, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2011, 2014.
- **Décadas com menos da metade dos gols com autor:** 1960s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Paraguai; escopo A: a Primera B da região de Assunção, 1939-2026). Ainda não está no banco.
- Fora: o torneio do interior, outro 3º nível paralelo (Copa de Campeones da UFI, 1998-2007; Primera B Nacional, 2011-2026), que pode virar uma competição à parte.
- Sem jogos de 1939 a 1999 (menos o fim de 1964), em 2001, 2011 e 2014 (só o campeão e o vice; antes de 1951 a lista não tem vice). Parciais: 2000, 2002-2004, 2012 e 2013.
- Divergências jogos x tabela em 10 edições, todas da fonte (explicadas no relatório); 2017 e 2019 com mais de 10 clubes fora na tabela da Wikipédia (sem outra fonte).
- Identidade a conferir: os três General Caballero de Assunção separados (Zeballos Cué, Campo Grande, San Felipe); a par-copa junta o de Campo Grande ao de Zeballos Cué ("General Caballero (CG)" e "(Campo Grande)", 2018-2023). 2000: o "Silvio Pettirossi (Encarnación)" da RSSSF ficou como o de Assunção.
- 8 clubes sem cidade (Atlético Juventud, Pilcomayo, 3 de Noviembre, Sport Colonial, Valois Rivarola e Deportivo Pinozá, como já estavam nos outros pacotes; Peñarol e Sport América, novos).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/par-3.md`):

- PAR3-001 (media) B classificação (números parciais e punições) — 2004: RSSSF para04 ('Final Standing', 3º nível): todos com 28 jogos; 1 Silvio Pettirossi 58, 2 General Díaz 53 (-1), 3 Trinidense 47, 4 Presidente Hayes 43, 5 Independiente 37, 6 Humaitá 36, 7 Ameliano 36, 8 Resistencia 35, 9 
- PAR3-002 (media) C W.O. contra a regra da própria coleta — 2006: As duas tabelas (RSSSF para06 linha 1130 e Wikipédia es 'Primera de Ascenso 2006') contam o 1-0 de campo: Resistencia 26 9-7-10 40-45 34 pts, Pilcomayo 26 7-8-11 35-39 29 pts. A regra escrita da coleta ('protestos ganhos
- PAR3-003 (baixa) B punições sem motivo — 2015: Wikipédia es 'Primera División B 2015', notas da tabela (linhas 217-218 do texto) e dos resultados (603, 1052): 'Atlético Colegiales ganó una protesta contra el club Capitán Figari por el partido de la séptima fecha' (al
- PAR3-004 (baixa) D artilheiros de uma fonte só (D-75) — 2006; 2007; 2008; 2009; 2010: As páginas de temporada da Wikipédia es (2005-2010) não têm goleadores; a lista 'List of goalscorers' da Wikipédia en (2005-2008) cita a própria RSSSF e dá só o Víctor Aquino em 2007 (o pacote tem também o Fabio Brizuela
- PAR3-005 (baixa) A vice de fonte única com divergência — 1971: Wikipédia pt 'Primera División B Metropolitana' (lista de campeões e vices de 1952 a 1996, copiada da es: 44 dos 45 vices iguais): 1971 vice Sportivo Ameliano. A RSSSF (para3champ) e a en não têm vice antes de 1997 | SUG
- PAR3-006 (baixa) B edições sem classificação que a fonte permite — 1964; 2011; 2014: Wikipédia es 'Primera División B 2011' e '2014': a tabela final dá a ordem e os pontos de todos os clubes, e a ficha, os 'descendidos' (2011 Silvio Pettirossi; 2014 Atlántida e Presidente Hayes); RSSSF para64: a tabela d
- PAR3-007 (baixa) B classificação de 18 jogos — 2000: RSSSF para00, 'Third Level (Primera B) 2000': só as rodadas 1, 3 e duas sem número ('Round 2 missing'), sem tabela; 'Eventual Champions: General Caballero (Zeballos Cué)'. A tabela de 3 ou 4 jogos parece a classificação 
- PAR3-008 (baixa) F textos e cadastro da edição — 1939-1999; 1964; 2013: Docs da coleta (docs/coleta/par-3.md, 1964 e 1939-1999) e RSSSF para64 (o desempate da Serie A decide quem joga a final) | SUGESTÃO: formato 'sem jogos (só o campeão e o vice)'; em 1964 só a 1ª observação; 2013 num_clube

## 10. Arquivos e comandos

Código em `coleta/par-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas do 3º nível paraguaio (Primera B, região de Assunção) para |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da par-3 (Wikipédia em espanhol): |
| `clubes_par3.py` | Clubes do 3º nível paraguaio (par-3): os da par-2 (coleta/par-2/clubes_par2.py, que já inclui a par-copa e a par-1) mais |
| `conferir.py` | Conferência de cada edição da par-3: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível paraguaio (par-3): a Primera B da região de Assunção, 1939-2026 (escopo A, ok do Guilherme em |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível paraguaio (par-3, Primera B), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível paraguaio (Primera B, região de Assunção) e grava o pacote em data/coleta/par-3/pacote/ e o |
| `ler_rsssf.py` | Lê os jogos de cada edição da par-3: trechos da seção do 3º nível das páginas anuais da RSSSF (data/coleta/par-1/rsssf/, |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da par-3 (data/coleta/par-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/par-3/wikipedia/es_<chave>.txt): cópia do leitor da par-2 (que veio da ecu-2 e da col-1), |

- Fontes baixadas: `data/coleta/par-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/par-3/pacote/`; relatório: `docs/coleta/par-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/par-3/baixar_wikipedia.py
python coleta/par-3/importar.py
python coleta/par-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py par-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

