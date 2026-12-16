# Segunda Divisão Chilena (`chi-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/chi-2/pacote/`, do código `coleta/chi-2/` e do relatório `docs/coleta/chi-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 89, de 1935 a 2026; 19 sem jogos.
- **Jogos:** 14187 (14181 com placar); **gols:** 39538; **gols com autor:** 6407 (16%); **cartões:** 0.
- **Clubes:** 80; **artilheiros:** 10 edições com artilheiro (11 linhas, com empates).
- **Classificação final:** 76 edições; **tabelas publicadas guardadas para conferência:** 1416 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** 2ª divisão chilena de 1935 a 2026, com o torneio de cada época: Serie B (1935-1941, a divisão de baixo da liga profissional), División de Honor Amateur (1943-1949), Segunda División (1952-1995), Primera B (1996-2024) e Liga de Ascenso (2025 em diante). Uma edição por título da lista de campeões (RSSSF até 2020, Wikipédia em espanhol de 2021 em diante); 1997 com Apertura e Clausura e os torneios de Transición de 2013 e 2017 à parte. Jogos de 1952 a 1983 e de 1996 a 2026 (2012 e 2013/14 só as fases finais); de 1984 a 1995, as tabelas e as liguillas; antes de 1952, só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão chilena (chi-2): o 2º nível de cada época (escopo A, aprovado pelo Guilherme em 16/12/2026), 89
edições de 1935 a 2026.

- Serie B (1935-1941; sem torneio em 1939): a divisão de baixo da liga profissional (lista de campeões da RSSSF,
  chile2champ.html);
- División de Honor Amateur, DIVHA (1943-1949; sem torneio em 1946): liga amadora cujo campeão subiu em 1945 e em 1949
  (RSSSF);
- Segunda División (1952-1995), Primera B (1996-2024) e Liga de Ascenso (2025 em diante): uma edição por título da lista
  da RSSSF (até 2020) e do historial do artigo "Liga de Ascenso de Chile" da Wikipédia em espanhol (2021 a 2026, D-30).
  1997 teve dois torneios com campeão (Apertura e Clausura); 2013 e 2017, os torneios de Transición, à parte. O
  "Campeonato de Apertura de la Segunda División" (1969-1990, sem título) fica de fora.
A "Segunda División Profesional" (2012 em diante) é o 3º nível: fica de fora, como a Tercera División.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da chi-1
  (data/coleta/chi-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto);
- wiki: chave da página da Wikipédia em espanhol (data/coleta/chi-2/wikipedia/es_<chave>.txt); wiki_fases "*": a
  Wikipédia é a base e da RSSSF ficam só as fases que ela não tem (de 2012 em diante a RSSSF só resume a Primera B);
- tabelas: trechos da RSSSF lidos só pelas tabelas (edições sem jogos).
```

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/chi-1/rsssf/`): base de jogos de 1952 a 1983 e de 1996 a 2013 (Transición), com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência); de 2012 em diante, só o resumo (tabelas e playoffs). Wikipédia em espanhol (páginas "Primera B de Chile <ano>" e "Liga de Ascenso de Chile <ano>", `data/coleta/chi-2/wikipedia/`): jogos de 2012 em diante; a ficha é a segunda fonte do campeão e do vice e a fonte do artilheiro.

**Clubes:** a identidade segue a da chi-1 e a da chi-copa (`coleta/chi-1/clubes_chi.py`, `coleta/chi-copa/clubes_copa.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/chi-2/clubes_chi2.py`. Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 37.
- **Edições com alguma tabela divergente** (30; motivo no relatório, na edição): 1952, 1957, 1958, 1960, 1961, 1967, 1968, 1970, 1972, 1973, 1975, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1996, 1997 Apertura, 1997 Clausura, 2002, 2003, 2004, 2005, 2008, 2009, 2010, 2021, 2024.
- **Edições sem tabela para conferir** (22): 1935, 1936, 1937, 1938, 1940, 1941, 1943, 1944, 1945, 1947, 1948, 1949, 1976, 1984, 1985, 1986, 1992, 1993, 1994, 1995, 2016/17, 2018.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 8 | 810 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 1918 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 2536 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 1832 | 1% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 11 | 1055 | 75% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 2658 | 100% | 0% | 99% | 1% | 0% | 0% | 77% | 0.0 |
| 2010s | 11 | 1646 | 84% | 0% | 97% | 2% | 0% | 0% | 21% | 0.0 |
| 2020s | 7 | 1732 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1935 a 1949:  clubes
- 1952: 8 clubes
- 1953: 7 clubes
- 1954: 10 clubes
- 1955 a 1956: 8 clubes
- 1957 a 1958: 10 clubes
- 1959 a 1962: 12 clubes
- 1963: 14 clubes
- 1964 a 1965: 13 clubes
- 1966: 16 clubes
- 1967 a 1971: 14 clubes
- 1972: 15 clubes
- 1973: 14 clubes
- 1974 a 1975: 16 clubes
- 1976: 18 clubes
- 1977: 20 clubes
- 1978: 21 clubes
- 1979: 22 clubes
- 1980 a 1983: 24 clubes
- 1984: 9 clubes
- 1985: 10 clubes
- 1986: 12 clubes
- 1987: 5 clubes
- 1988: 9 clubes
- 1989: 21 clubes
- 1990: 26 clubes
- 1991: 22 clubes
- 1992:  clubes
- 1993 a 1998: 16 clubes
- 1999: 15 clubes
- 2000 a 2003: 16 clubes
- 2004: 15 clubes
- 2005: 14 clubes
- 2006: 12 clubes
- 2007: 11 clubes
- 2008: 12 clubes
- 2009 a 2014/15: 14 clubes
- 2015/16: 16 clubes
- 2016/17: 15 clubes
- 2017 Transición: 17 clubes
- 2018 a 2019: 16 clubes
- 2020: 15 clubes
- 2021 a 2022: 17 clubes
- 2023 a 2026: 16 clubes

**Pontos por vitória:**

- 1935 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1935 a 1941: Serie B <ano>
- 1943 a 1949: División de Honor Amateur <ano>
- 1952 a 1995: Segunda División <ano>
- 1996: Primera B <ano>
- 1997 Apertura: Primera B <ano> (Torneo Apertura)
- 1997 Clausura: Primera B <ano> (Torneo Clausura)
- 1998 a 2012: Primera B <ano>
- 2013 Transición: Primera B <ano> (Torneo de Transición)
- 2013/14 a 2016/17: Primera B <ano>
- 2017 Transición: Primera B <ano> (Torneo de Transición)
- 2018 a 2024: Primera B <ano>
- 2025 a 2026: Liga de Ascenso <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1935 a 1949: sem jogos (só a tabela final)
- 1952: pontos corridos + mata-mata
- 1953 a 1955: pontos corridos
- 1956 a 1957: pontos corridos + mata-mata
- 1958 a 1969: pontos corridos
- 1970: pontos corridos + desempate
- 1971 a 1982: pontos corridos
- 1983: pontos corridos + 2 grupos + pontos corridos
- 1984 a 1986: sem jogos (só a tabela final)
- 1987: pontos corridos + mata-mata + desempate
- 1988: pontos corridos + desempate
- 1989: pontos corridos + mata-mata + desempate
- 1990: pontos corridos + desempate
- 1991: pontos corridos + mata-mata
- 1992 a 1995: sem jogos (só a tabela final)
- 1996 a 1997 Apertura: pontos corridos + desempate
- 1997 Clausura: pontos corridos
- 1998: pontos corridos + desempate
- 1999: 2 grupos + pontos corridos
- 2000: pontos corridos
- 2001: 4 grupos + pontos corridos
- 2002: 2 grupos + pontos corridos + 2 grupos + pontos corridos
- 2003: 4 grupos + pontos corridos
- 2004: 3 grupos + pontos corridos
- 2005: 3 grupos + pontos corridos + desempate
- 2006 a 2009: pontos corridos + desempate
- 2010: 2 grupos + pontos corridos + desempate
- 2011: pontos corridos + desempate
- 2012: desempate
- 2013 Transición: 2 grupos + mata-mata
- 2013/14: pontos corridos + mata-mata
- 2014/15: pontos corridos
- 2015/16: pontos corridos + mata-mata
- 2016/17: pontos corridos
- 2017 Transición a 2018: pontos corridos + mata-mata
- 2019: pontos corridos + mata-mata + desempate
- 2020 a 2022: pontos corridos + mata-mata
- 2023 a 2025: pontos corridos + mata-mata + desempate
- 2026: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1952: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1956: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1957: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1968: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1970: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1974: Primeira fase (liga); Segunda fase (liga)
- 1983: Primeira fase (liga); Grupo do rebaixamento (liga); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 1987: Primeira fase (liga); Final (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1988: Primeira fase (liga); Desempate do título (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta)
- 1989: Primeira fase (liga); Final (mata_mata, jogo_unico); Desempate do título (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, ida_volta)
- 1990: Primeira fase (liga); Desempate do título (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, ida_volta)
- 1991: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1996: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 1997 Apertura: Primeira fase (liga); Desempate do título (mata_mata, ida_volta)
- 1998: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 1999: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 2000: Apertura (liga); Primeira fase (liga)
- 2001: Primeira fase (grupos, 4 grupos); Segunda fase (liga)
- 2002: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2003: Primeira fase (grupos, 4 grupos); Segunda fase (liga)
- 2004: Primeira fase (grupos, 3 grupos); Terceira fase (liga); Segunda fase (liga)
- 2005: Primeira fase (grupos, 3 grupos); Segunda fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2006: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2007: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2008: Apertura (liga); Clausura (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2009: Apertura (liga); Clausura (liga); Apertura: Segunda fase (liga); Clausura: Segunda fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 2 grupos); Fase final (liga); Desempate do rebaixamento (mata_mata, ida_volta)
- 2011: Apertura (liga); Apertura: Segunda fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2013 Transición: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2013/14: Primeira fase (liga); Final (mata_mata, ida_volta)
- 2015/16: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017 Transición: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 2020: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2022: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2024: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2025: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2026: Primeira fase (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 57 edições
- RSSSF: 19 edições

**Observações das edições:**

- 1935: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1936: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1937: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1938: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1940: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1941: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1943: División de Honor Amateur: liga amadora; o campeão subiu à 1ª divisão em 1945 e em 1949 (RSSSF)
- 1944: División de Honor Amateur: liga amadora; o campeão subiu à 1ª divisão em 1945 e em 1949 (RSSSF)
- 1945: División de Honor Amateur: liga amadora; o campeão subiu à 1ª divisão em 1945 e em 1949 (RSSSF)
- 1947: División de Honor Amateur: liga amadora; o campeão subiu à 1ª divisão em 1945 e em 1949 (RSSSF)
- 1948: División de Honor Amateur: liga amadora; o campeão subiu à 1ª divisão em 1945 e em 1949 (RSSSF)
- 1949: División de Honor Amateur: liga amadora; o campeão subiu à 1ª divisão em 1945 e em 1949 (RSSSF)
- 1974: campeão Santiago Morning pela página da temporada da RSSSF (chile74) e pela Wikipédia em espanhol; a lista de campeões da RSSSF dá o Everton, que foi o vice
- 1984: só as tabelas (RSSSF)
- 1985: só as tabelas (RSSSF)
- 1986: só as tabelas (RSSSF)
- 1987: a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- 1988: a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- 1989: a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- 1990: a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- 1991: a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- 1992: só o campeão (lista da RSSSF); sem jogos nas fontes
- 1993: só as tabelas (RSSSF)
- 1994: só as tabelas (RSSSF)
- 1995: só as tabelas (RSSSF)
- 2012: a RSSSF e a Wikipédia só têm as tabelas e as fases finais
- 2025: campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2020)
- 2026: campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2020; D-30: a temporada terminou em 13/12/2026)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- San Luis de Quillota: 4
- Deportes La Serena: 4
- Coquimbo Unido: 4
- Universidad de Chile: 3
- Ferroviarios: 3
- Santiago Morning: 3
- Unión La Calera: 3
- Unión San Felipe: 3
- Santiago Wanderers: 3
- Deportes Iquique: 3
- San Marcos de Arica: 3
- Rangers de Talca: 3
- Provincial Osorno: 3
- Deportes Temuco: 3
- Palestino: 2
- O'Higgins: 2
- Universidad Católica: 2
- Green Cross de Santiago: 2
- Deportes Concepción: 2
- Deportes Antofagasta: 2
- Lota Schwager: 2
- Ñublense: 2
- Cobresal: 2
- Deportes Melipilla: 2
- Curicó Unido: 2
- Universidad de Concepción: 2
- Cobreloa: 2
- Santiago National: 1
- Metropolitano de Santiago: 1
- Deportivo Flecha: 1
- Magallanes (reservas): 1
- Maestranza Central: 1
- Bernardo O'Higgins: 1
- Iberia: 1
- Soinca Bata: 1
- Ferrobádminton: 1
- Huachipato: 1
- Naval de Talcahuano: 1
- Deportes Aviación: 1
- Fernández Vial: 1
- Trasandino: 1
- Unión Española: 1
- Deportes Puerto Montt: 1
- Everton de Viña del Mar: 1
- Magallanes: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1935 | Santiago National | — |
| 1936 | Universidad de Chile | — |
| 1937 | Universidad de Chile | — |
| 1938 | Metropolitano de Santiago | — |
| 1940 | Deportivo Flecha | — |
| 1941 | Magallanes (reservas) | — |
| 1943 | Maestranza Central | — |
| 1944 | Bernardo O'Higgins | — |
| 1945 | Iberia | Bernardo O'Higgins |
| 1947 | Ferroviarios | Walter Müller |
| 1948 | Ferroviarios | — |
| 1949 | Ferroviarios | — |
| 1952 | Palestino | Rangers de Talca |
| 1953 | Soinca Bata | América de Rancagua |
| 1954 | O'Higgins | América de Rancagua |
| 1955 | San Luis de Quillota | Unión La Calera |
| 1956 | Universidad Católica | Deportes La Serena |
| 1957 | Deportes La Serena | Santiago Morning |
| 1958 | San Luis de Quillota | Santiago Morning |
| 1959 | Santiago Morning | Green Cross de Santiago |
| 1960 | Green Cross de Santiago | Deportes La Serena |
| 1961 | Unión La Calera | Unión San Felipe |
| 1962 | Coquimbo Unido | San Antonio Unido |
| 1963 | Green Cross de Santiago | Trasandino |
| 1964 | O'Higgins | Deportes Linares |
| 1965 | Ferrobádminton | Huachipato |
| 1966 | Huachipato | Coquimbo Unido |
| 1967 | Deportes Concepción | Lota Schwager |
| 1968 | Deportes Antofagasta | San Luis de Quillota |
| 1969 | Lota Schwager | Ñublense |
| 1970 | Unión San Felipe | Iberia |
| 1971 | Naval de Talcahuano | Ñublense |
| 1972 | Palestino | Ferroviarios |
| 1973 | Deportes Aviación | Ñublense |
| 1974 | Santiago Morning | Everton de Viña del Mar |
| 1975 | Universidad Católica | Deportes Ovalle |
| 1976 | Ñublense | O'Higgins |
| 1977 | Coquimbo Unido | Rangers de Talca |
| 1978 | Santiago Wanderers | Naval de Talcahuano |
| 1979 | Deportes Iquique | Magallanes |
| 1980 | San Luis de Quillota | Ñublense |
| 1981 | San Marcos de Arica | Santiago Morning |
| 1982 | Fernández Vial | Everton de Viña del Mar |
| 1983 | Cobresal | San Luis de Quillota |
| 1984 | Unión La Calera | Unión Santa Cruz |
| 1985 | Trasandino | Lota Schwager |
| 1986 | Lota Schwager | Cobreandino |
| 1987 | Deportes La Serena | Deportes Valdivia |
| 1988 | Rangers de Talca | Cobreandino |
| 1989 | Universidad de Chile | Palestino |
| 1990 | Provincial Osorno | Coquimbo Unido |
| 1991 | Deportes Temuco | Huachipato |
| 1992 | Provincial Osorno | Deportes Iquique |
| 1993 | Rangers de Talca | Cobresal |
| 1994 | Deportes Concepción | Huachipato |
| 1995 | Santiago Wanderers | Audax Italiano |
| 1996 | Deportes La Serena | Deportes Puerto Montt |
| 1997 Apertura | Rangers de Talca | Everton de Viña del Mar |
| 1997 Clausura | Deportes Iquique | Everton de Viña del Mar |
| 1998 | Cobresal | O'Higgins |
| 1999 | Unión Española | Santiago Wanderers |
| 2000 | Unión San Felipe | Rangers de Talca |
| 2001 | Deportes Temuco | Cobresal |
| 2002 | Deportes Puerto Montt | Universidad de Concepción |
| 2003 | Everton de Viña del Mar | Deportes La Serena |
| 2004 | Deportes Melipilla | Deportes Concepción |
| 2005 | Santiago Morning | Deportes Antofagasta |
| 2006 | Deportes Melipilla | Ñublense |
| 2007 | Provincial Osorno | Rangers de Talca |
| 2008 | Curicó Unido | Deportes Iquique |
| 2009 | Unión San Felipe | Santiago Wanderers |
| 2010 | Deportes Iquique | Unión La Calera |
| 2011 | Deportes Antofagasta | Rangers de Talca |
| 2012 | San Marcos de Arica | Ñublense |
| 2013 Transición | Universidad de Concepción | Curicó Unido |
| 2013/14 | San Marcos de Arica | Deportes Barnechea |
| 2014/15 | San Luis de Quillota | Unión San Felipe |
| 2015/16 | Deportes Temuco | Curicó Unido |
| 2016/17 | Curicó Unido | San Marcos de Arica |
| 2017 Transición | Unión La Calera | Deportes Copiapó |
| 2018 | Coquimbo Unido | Cobreloa |
| 2019 | Santiago Wanderers | Deportes La Serena |
| 2020 | Ñublense | Unión San Felipe |
| 2021 | Coquimbo Unido | Deportes Copiapó |
| 2022 | Magallanes | Cobreloa |
| 2023 | Cobreloa | Deportes Iquique |
| 2024 | Deportes La Serena | Magallanes |
| 2025 | Universidad de Concepción | Deportes Copiapó |
| 2026 | Cobreloa | San Luis de Quillota |

**Rebaixados marcados na classificação:** 41 em 35 edições (só onde a tabela publicada marca a queda); quem mais caiu: Colchagua (4), Deportes Linares (2), Ñublense (2), Santiago Morning (2), Deportes Puerto Montt (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1965: Universidad Técnica del Estado +10
- 1986: O'Higgins +2
- 1986: Coquimbo Unido +1
- 1986: Santiago Wanderers +1
- 1993: Magallanes -4
- 2014/15: Curicó Unido -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/chi-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **chile09 · 2170:** «Dep.  Concepción» → «Dep. Concepción»: espaço duplo no nome partia o visitante em "Dep"

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2020 · wiki-es_2020:2798:** tabela da Wikipédia com vitórias, empates e derrotas zerados (a da RSSSF, chile2020, fecha com os jogos)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 68)

- **1935:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1936:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1937:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1938:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1940:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1941:** Serie B: o campeão é o Magallanes B (time reserva do Magallanes da 1ª): entra como "Magallanes (reservas)". Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1943:** División de Honor Amateur: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1944:** División de Honor Amateur: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1945:** División de Honor Amateur: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1947:** División de Honor Amateur: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1948:** División de Honor Amateur: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1949:** División de Honor Amateur: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1974:** A lista de campeões da RSSSF dá o Everton; a página da temporada da própria RSSSF (chile74, "Santiago Morning - Champions" na tabela final) e a Wikipédia em espanhol (as duas finais, com a revista Estadio) dão o Santiago Morning, com o Everton de vice: fica o Santiago Morning.
- **1969:** De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- **1970:** De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- **1970:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1971:** De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- **1979:** De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- **1979:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1980:** De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- **1980:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1981:** De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- **1981:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1982:** De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- **1982:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1983:** O Campeonato de Apertura e a copa curta entre clubes da 2ª divisão (linhas 1558-1645) ficam de fora; o trecho começa no Campeonato Oficial.
- **1983:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1984:** Só as tabelas da RSSSF (as páginas de 1984 a 1986 são as da Copa Chile; a "Second Level Cup" fica de fora).
- **1985:** Só as tabelas da RSSSF (as páginas de 1984 a 1986 são as da Copa Chile; a "Second Level Cup" fica de fora).
- **1986:** Só as tabelas da RSSSF (as páginas de 1984 a 1986 são as da Copa Chile; a "Second Level Cup" fica de fora).
- **1987:** A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- **1988:** A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- **1989:** A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- **1990:** A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- **1991:** A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- **1992:** A RSSSF não tem a 2ª divisão de 1992 (nem tabela); a Wikipédia em espanhol também não tem os jogos. Só o campeão.
- **1962:** A "Regional Zona Central (Fourth Level)" da página (linha 703 em diante) fica de fora.
- **1996:** A Tercera División da página (linha 1177 em diante) fica de fora.
- **1996:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1998:** A Tercera División da página (linha 1002 em diante) fica de fora.
- **2000:** O "APERTURA" (fase de grupos) e o "NACIONAL" (o campeonato de 30 rodadas) estão juntos na página: o Apertura vira fase ("Apertura").
- **2009:** Apertura e Clausura com a etapa regional (zonas Norte e Sul) e a nacional: a tabela de cada torneio inteiro é conferida com as duas etapas. as linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2012:** A RSSSF e a Wikipédia em espanhol só têm as tabelas e as fases finais da Primera B de 2012.
- **2013/14:** A RSSSF e a Wikipédia em espanhol só têm as tabelas e a liguilla do 2º acesso.
- **2015/16:** Os jogos são os da Wikipédia em espanhol (primeira e segunda rodada e a liguilla pós-temporada); da RSSSF ficam as tabelas e os jogos que a Wikipédia não traz (o mesmo jogo com outro nome de fase sai).
- **2020:** A tabela da Wikipédia em espanhol (linha 2798) vem com vitórias, empates e derrotas zerados: fica fora da conferência; a da RSSSF fecha com os jogos.
- **2021:** Os jogos são os da Wikipédia em espanhol; a tabela da RSSSF difere em gols de alguns clubes (sem outra fonte com os jogos).
- **1952:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1957:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1958:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1960:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1961:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1967:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1968:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1972:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1973:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1975:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1977:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1978:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1997 Apertura:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1997 Clausura:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2002:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2003:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2004:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2005:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2008:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2010:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2024:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.

### Identidade dos clubes

Regras em `coleta/chi-2/clubes_chi2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão chilena (chi-2): as regras daqui vêm antes das da Copa Chile (coleta/chi-copa/clubes_copa.py) e da 1ª
divisão (coleta/chi-1/clubes_chi.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Magallanes B", campeão da Serie B de 1941) entram como clube à parte, "<clube> (reservas)",
como na 2ª divisão argentina, colombiana e venezuelana.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Chile)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (19):** 1935 a 1949 (só o campeão), 1984 a 1986 e 1993 a 1995 (só as tabelas da RSSSF) e 1992 (só o campeão). De 1987 a 1991, as tabelas e os jogos das liguillas.
- **Edições sem jogos** (19): 1935, 1936, 1937, 1938, 1940, 1941, 1943, 1944, 1945, 1947, 1948, 1949, 1984, 1985, 1986, 1992, 1993, 1994, 1995.
- **Décadas com menos da metade dos gols com autor:** 1950s, 1960s, 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão do Chile; escopo A: o 2º nível de cada época, 1935-2026). Ainda não está no banco.
- Sem jogos: 1935-1949 (Serie B e DIVHA, só o campeão), 1984-1986 e 1993-1995 (só as tabelas da RSSSF) e 1992 (só o campeão). Jogos parciais: 1987-1991 (só as liguillas), 2012 e 2013/14 (só as fases finais), 2018 (143 dos 240 jogos da fase regular na Wikipédia). Fonte que resolveria: o ogol (zerozero) para 1984-1995 e 2012-2014, não baixado.
- Artilheiros só onde a ficha da Wikipédia traz (11 edições); as listas "Topscorers" da RSSSF não entraram.
- Sem autores dos gols nas edições da Wikipédia (2012 em diante); a ESPN não entra.

## 10. Arquivos e comandos

Código em `coleta/chi-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão chilena (1952 a 2026; os títulos são |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da chi-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_chi2.py` | Clubes da 2ª divisão chilena (chi-2): as regras daqui vêm antes das da Copa Chile (coleta/chi-copa/clubes_copa.py) e da 1ª |
| `conferir.py` | Conferência de cada edição da chi-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão chilena (chi-2): o 2º nível de cada época (escopo A, aprovado pelo Guilherme em 16/12/2026), 89 |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão chilena (chi-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão chilena (Serie B, DIVHA, Segunda División, Primera B, Liga de Ascenso) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da chi-2: trechos da seção da 2ª divisão ("Second Division", "Second Level (Primera B)", |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da chi-2 (data/coleta/chi-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/chi-2/wikipedia/es_<chave>.txt): cópia do leitor da ven-2 (2ª divisão chilena: "Local / Resultado / Visita", data sem ano em temporada de dois |

- Fontes baixadas: `data/coleta/chi-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/chi-2/pacote/`; relatório: `docs/coleta/chi-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/chi-2/baixar_wikipedia.py
python coleta/chi-2/importar.py
python coleta/chi-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py chi-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

