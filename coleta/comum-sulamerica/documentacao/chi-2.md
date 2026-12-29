# Segunda Divisão Chilena (`chi-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/chi-2/pacote/`, do código `coleta/chi-2/` e do relatório `docs/coleta/chi-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 92, de 1935 a 2026; 20 sem jogos.
- **Jogos:** 14339 (14325 com placar); **gols:** 39877; **gols com autor:** 6416 (16%); **cartões:** 0.
- **Clubes:** 83; **artilheiros:** 9 edições com artilheiro (9 linhas, com empates).
- **Classificação final:** 76 edições; **tabelas publicadas guardadas para conferência:** 1743 linhas.
- **No banco:** ainda não; **último commit do pacote:** e9465198d.
- **Observação da competição:** 2ª divisão chilena de 1935 a 2026, com o torneio de cada época: Serie B (1935-1941, a divisão de baixo da liga profissional), División de Ascenso (1943-1948), División de Honor Amateur (1949-1951), Segunda División (1952-1995), Primera B (1996-2024) e Liga de Ascenso (2025 em diante). Uma edição por título da lista de campeões (RSSSF até 2020, Wikipédia em espanhol de 2021 em diante); 1997 com Apertura e Clausura e os torneios de Transición de 2013 e 2017 à parte. Jogos de 1952 a 1983 e de 1996 a 2026 (2012 e 2013/14 só as fases finais); de 1984 a 1995, as tabelas e as liguillas; antes de 1952, só o campeão e o vice.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão chilena (chi-2): o 2º nível de cada época (escopo A, aprovado pelo Guilherme em 16/12/2026), 89
edições de 1935 a 2026.

- Serie B (1935-1941; sem torneio em 1939): a divisão de baixo da liga profissional (lista de campeões da RSSSF,
  chile2champ.html);
- División de Ascenso (1943-1948) e División de Honor Amateur, DIVHA (1949-1951): D-199 B (Guilherme, 23/12/2026). A
  División de Ascenso foi da Asociación Central de Football até 1945 (o campeão Iberia subiu em 1945) e depois da Asociación
  de Football de Santiago, amadora; a DIVHA (Federación de Football de Chile, 1949-1953) era a maior divisão fora do
  profissional enquanto não houve 2ª profissional (o campeão de 1949 subiu, fundido ao Badminton no Ferrobádminton). A
  lista da RSSSF chama 1943-1949 de DIVHA e não tem 1946 nem 1950-1951 ("not held"): 1946 (Fortín Mapocho), 1950
  (Maestranza Central) e 1951 (Thomas Bata = Soinca Bata) vêm dos historiais das Wikipédias em espanhol e em inglês
  (com notas de La Nación e o Almanaque de Gatica);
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

- **Edições em que todas as tabelas fecham com os jogos:** 40.
- **Edições com alguma tabela divergente** (33; motivo no relatório, na edição): 1952, 1957, 1958, 1960, 1961, 1967, 1968, 1970, 1973, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1989, 1996, 1997 Apertura, 1997 Clausura, 2002, 2003, 2004, 2005, 2008, 2009, 2010, 2016/17, 2021, 2023, 2024.
- **Edições sem tabela para conferir** (19): 1935, 1936, 1937, 1938, 1940, 1941, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1992, 1993, 1994, 1995.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 810 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 1918 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 2537 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 1839 | 1% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 11 | 1055 | 75% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 2660 | 84% | 0% | 99% | 1% | 0% | 0% | 77% | 0.0 |
| 2010s | 11 | 1781 | 100% | 0% | 97% | 2% | 0% | 0% | 20% | 0.0 |
| 2020s | 7 | 1739 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1935 a 1951:  clubes
- 1952: 8 clubes
- 1953: 7 clubes
- 1954: 10 clubes
- 1955 a 1956: 8 clubes
- 1957 a 1958: 10 clubes
- 1959 a 1962: 12 clubes
- 1963: 14 clubes
- 1964 a 1965: 13 clubes
- 1966: 16 clubes
- 1967 a 1973: 14 clubes
- 1974 a 1976: 16 clubes
- 1977: 18 clubes
- 1978: 19 clubes
- 1979: 20 clubes
- 1980 a 1982: 22 clubes
- 1983: 24 clubes
- 1984: 18 clubes
- 1985: 20 clubes
- 1986: 24 clubes
- 1987: 28 clubes
- 1988 a 1990: 24 clubes
- 1991: 20 clubes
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
- 2017 Transición a 2019: 16 clubes
- 2020: 15 clubes
- 2021: 16 clubes
- 2022: 17 clubes
- 2023 a 2026: 16 clubes

**Pontos por vitória:**

- 1935 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1935 a 1941: Serie B <ano>
- 1943 a 1948: División de Ascenso <ano>
- 1949 a 1951: División de Honor Amateur <ano>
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

- 1935 a 1951: sem jogos (só a tabela final)
- 1952: pontos corridos + mata-mata
- 1953 a 1955: pontos corridos
- 1956 a 1957: pontos corridos + mata-mata
- 1958 a 1969: pontos corridos
- 1970: pontos corridos + desempate
- 1971 a 1973: pontos corridos
- 1974: pontos corridos + desempate
- 1975: pontos corridos
- 1976 a 1982: pontos corridos + desempate
- 1983: pontos corridos + 2 grupos + pontos corridos
- 1984: mata-mata
- 1985: mata-mata + desempate
- 1986: mata-mata
- 1987: mata-mata + desempate
- 1988: desempate
- 1989: mata-mata + desempate
- 1990: desempate
- 1991: mata-mata + desempate
- 1992 a 1995: sem jogos (só a tabela final)
- 1996 a 1997 Apertura: pontos corridos + desempate
- 1997 Clausura: pontos corridos
- 1998: pontos corridos + desempate
- 1999: 2 grupos + pontos corridos
- 2000: pontos corridos
- 2001: 4 grupos + pontos corridos
- 2002: 2 grupos + pontos corridos + 2 grupos + pontos corridos + desempate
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
- 2017 Transición: pontos corridos + mata-mata + desempate
- 2018 a 2020: pontos corridos + mata-mata
- 2021: pontos corridos + mata-mata + desempate
- 2022 a 2026: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1952: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1956: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1957: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1968: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1970: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1974: Primeira fase (liga); Segunda fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1976: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1977: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1978: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1979: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1980: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1981: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1982: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1983: Primeira fase (liga); Grupo do rebaixamento (liga); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 1985: Final (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta)
- 1987: Final (mata_mata, jogo_unico); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1988: Desempate do título (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, ida_volta)
- 1989: Final (mata_mata, jogo_unico); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta)
- 1990: Desempate do título (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, ida_volta)
- 1991: Final (mata_mata, jogo_unico); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 1996: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 1997 Apertura: Primeira fase (liga); Desempate do título (mata_mata, ida_volta)
- 1998: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 1999: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 2000: Apertura (liga); Primeira fase (liga)
- 2001: Primeira fase (grupos, 4 grupos); Segunda fase (liga)
- 2002: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Segunda fase (grupos, 2 grupos); Fase final (liga); Desempate do 6º lugar (mata_mata, jogo_unico)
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
- 2015/16: Primeira fase (liga); Apertura: Semifinal (mata_mata, ida_volta); Apertura: Final (mata_mata, ida_volta); Clausura: Semifinal (mata_mata, ida_volta); Clausura: Final (mata_mata, ida_volta); Final da promoção (mata_mata, ida_volta)
- 2017 Transición: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2018: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Final da promoção (mata_mata, jogo_unico)
- 2020: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2022: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2026: Primeira fase (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 58 edições
- RSSSF: 18 edições

**Observações das edições:**

- 1935: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1936: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1937: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1938: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1940: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1941: a divisão de baixo da liga profissional (RSSSF: só o campeão)
- 1943: División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)
- 1944: División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)
- 1945: División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)
- 1946: División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B); campeão pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "not held"; D-199 B)
- 1947: División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)
- 1948: División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)
- 1949: División de Honor Amateur (Federación de Football de Chile, 1949-1953): a maior divisão fora do profissional enquanto não houve 2ª profissional; o campeão de 1949 subiu (D-199 B)
- 1950: División de Honor Amateur (Federación de Football de Chile, 1949-1953): a maior divisão fora do profissional enquanto não houve 2ª profissional; o campeão de 1949 subiu (D-199 B); campeão pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "not held"; D-199 B)
- 1951: División de Honor Amateur (Federación de Football de Chile, 1949-1953): a maior divisão fora do profissional enquanto não houve 2ª profissional; o campeão de 1949 subiu (D-199 B); campeão pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "not held"; D-199 B)
- 1974: campeão Santiago Morning pela página da temporada da RSSSF (chile74) e pela Wikipédia em espanhol; a lista de campeões da RSSSF dá o Everton, que foi o vice
- 1984: a fase regular e as liguillas só com as tabelas; jogos das finais (RSSSF)
- 1985: a fase regular e as liguillas só com as tabelas; jogos das finais (RSSSF)
- 1986: a fase regular e as liguillas só com as tabelas; jogos das finais (RSSSF)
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
- Maestranza Central: 2
- Soinca Bata: 2
- Palestino: 2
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
- Bernardo O'Higgins: 1
- Iberia: 1
- Fortín Mapocho: 1
- O'Higgins Braden: 1
- O'Higgins: 1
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
| 1935 | Santiago National | Carlos Walker |
| 1936 | Universidad de Chile | Ferroviarios |
| 1937 | Universidad de Chile | Santiago National |
| 1938 | Metropolitano de Santiago | Santiago National |
| 1940 | Deportivo Flecha | Colo Colo (reservas) |
| 1941 | Magallanes (reservas) | Maestranza Central |
| 1943 | Maestranza Central | Metropolitano de Santiago |
| 1944 | Bernardo O'Higgins | Iberia |
| 1945 | Iberia | Bernardo O'Higgins |
| 1946 | Fortín Mapocho | — |
| 1947 | Ferroviarios | Walter Müller |
| 1948 | Ferroviarios | — |
| 1949 | Ferroviarios | Maestranza Central |
| 1950 | Maestranza Central | Rangers de Talca |
| 1951 | Soinca Bata | Maestranza Central |
| 1952 | Palestino | Rangers de Talca |
| 1953 | Soinca Bata | América de Rancagua |
| 1954 | O'Higgins Braden | América de Rancagua |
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
| 1984 | Unión La Calera | Deportes Concepción |
| 1985 | Trasandino | Fernández Vial |
| 1986 | Lota Schwager | O'Higgins |
| 1987 | Deportes La Serena | Deportes Valdivia |
| 1988 | Rangers de Talca | Unión San Felipe |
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

**Rebaixados marcados na classificação:** 76 em 53 edições (só onde a tabela publicada marca a queda); quem mais caiu: Colchagua (4), Deportes Linares (3), Deportes Ovalle (3), Ñublense (3), San Marcos de Arica (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1965: Universidad Técnica del Estado +10
- 1979: San Marcos de Arica +1
- 1979: San Luis de Quillota +1
- 1979: Huachipato +2
- 1979: Deportes Ovalle +1
- 1980: San Luis de Quillota +2
- 1980: Deportes La Serena +1
- 1980: Huachipato +1
- 1980: Rangers de Talca +1
- 1981: San Marcos de Arica +2
- 1981: Santiago Morning +1
- 1981: Deportes Linares +1
- 1981: Trasandino +1
- 1982: Everton de Viña del Mar +2
- 1982: Trasandino +1
- 1982: Cobresal +1
- 1982: Colchagua +1
- 1983: Cobresal +1
- 1983: San Luis de Quillota +1
- 1983: Coquimbo Unido +1
- 1990: Ñublense -8
- 1990: Lozapenco -3
- 1991: Ñublense -3
- 1993: Magallanes -4
- 1996: Cobresal -3
- 2002: Everton de Viña del Mar -1
- 2002: O'Higgins -9
- 2002: Deportes Antofagasta -3
- 2002: Fernández Vial -3
- 2003: Provincial Osorno -3
- 2003: Deportes Copiapó -3
- 2003: Fernández Vial -6
- 2003: Naval de Talcahuano -3
- 2003: San Marcos de Arica -3
- 2003: Deportes Ovalle -6
- 2004: Deportes Antofagasta -3
- 2004: Deportes Ovalle -9
- 2004: San Luis de Quillota -6
- 2004: Lota Schwager -6
- 2005: Deportes Ovalle -4
- 2005: Deportes Copiapó -3
- 2005: Naval de Talcahuano -23
- 2006: Lota Schwager -1
- 2006: Deportes Temuco -3
- 2007: Rangers de Talca -3
- 2007: Deportes Copiapó -5
- 2007: Fernández Vial -3
- 2009: Deportes Concepción -6
- 2009: Deportes Melipilla -21
- 2009: Lota Schwager -3
- 2014/15: Curicó Unido -1
- 2016/17: Deportes Puerto Montt -3
- 2016/17: Unión La Calera -3
- 2021: Cobreloa -1
- 2021: San Marcos de Arica -23
- 2024: Curicó Unido -9
- 2024: Deportes Barnechea -45
- 2025: Santiago Morning -9
- 2026: Curicó Unido -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/chi-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 16)

- **chile09 · 2170:** «Dep.  Concepción» → «Dep. Concepción»: espaço duplo no nome partia o visitante em "Dep"
- **chile72 · 673:** «Bádminton» → «San Luis»: o Bádminton caiu em 1971 e não joga 1972; o San Luis é o clube que falta na rodada 25 e a linha dele na tabela fecha com o jogo
- **chile02 · 1366:** «Quintanilla 78-pen» → «Quintanilla 78pen»: "78-pen": pênalti aos 78'
- **chile02 · 1756:** «Jirón 39pe,» → «Jirón 39pen,»: "39pe": pênalti aos 39'
- **chile03 · 1938:** «[abandoned in 83';» → «[abandoned in 83'; result stood]»: o "result stood]" da linha de baixo (a dos autores) é o fim da nota do jogo
- **chile03 · 1939:** «Sergio Núñez 53]                   result stood]» → «Sergio Núñez 53]»: o "result stood]" vai para a nota do jogo (linha de cima)
- **chile05 · 1573:** «David Bascuñant 82pe]» → «David Bascuñant 82pen]»: "82pe": pênalti aos 82'
- **chile05 · 1743:** «Leonardo Bascur 33)9]» → «Leonardo Bascur]»: "33)9": minuto ilegível (33 ou 39), fica sem minuto
- **chile05 · 1836:** «[abandoned in 91'; score» → «[abandoned in 91'; score stood]»: o "stood]" da linha de baixo (a dos autores) é o fim da nota do jogo
- **chile05 · 1837:** «Cristián Vera 90]            stood]» → «Cristián Vera 90]»: o "stood]" vai para a nota do jogo
- **chile06 · 1510:** «Héctor Pericás 26)]» → «Héctor Pericás 26]»: parêntese que sobra
- **chile06 · 1901:** «Carlos Galdames 20)]» → «Carlos Galdames 20]»: parêntese que sobra
- **chile07 · 1777:** «Marco González 86}» → «Marco González 86]»: "}" no lugar do "]"
- **chile09 · 1743:** «Carlos Escudero 34] ´» → «Carlos Escudero 34]»: acento solto depois do colchete
- **chile09 · 2192:** «Pablo López   [38]» → «Pablo López 38]»: colchete a mais antes do minuto
- **chile2010 · 1658:** «Marcelo Corrales 1 (40")]» → «Marcelo Corrales]»: "1 (40\")": minuto ilegível (1 ou 40), fica sem minuto

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 8)

- **2021 · wiki-es_2021:1769:** [wo_v, gm = 2, gv = 1] 0-3 do Tribunal de Disciplina da ANFP ("San Marcos de Arica fue sancionado con un marcador de 0-3 frente a Barnechea", Wikipédia em espanhol (Primera B de Chile 2021, seção "Sanciones")); em campo 2-1 (transfermarkt)
- **2023 · wiki-es_2023:2678:** [wo_v, gm = 0, gv = 0] 0-3 do Tribunal de Disciplina da ANFP (05/10/2023: o La Serena escalou Henry Sanhueza, suspenso); em campo 0-0 (nota da Wikipédia em espanhol, Primera B de Chile 2023)
- **2024 · wiki-es_2024:2170:** [wo_v, gm = None, gv = None, obs = não disputado (cancelado): o Tribunal Autónomo de Disciplina deu a vitória ao Deportes Recoleta ("Barnechea es perdedor de este partido por el marcador de 3 - 0")] cancelado; 0-3 do Tribunal Autónomo de Disciplina contra o Barnechea (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- **2024 · wiki-es_2024:2228:** [wo_m, gm = None, gv = None, obs = não disputado (cancelado): o Tribunal Autónomo de Disciplina deu a vitória ao Rangers de Talca ("Barnechea es perdedor de este partido por el marcador de 3 - 0")] cancelado; 0-3 do Tribunal Autónomo de Disciplina contra o Barnechea (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- **2024 · wiki-es_2024:2288:** [wo_v, gm = None, gv = None, obs = não disputado (cancelado): o Tribunal Autónomo de Disciplina deu a vitória ao Deportes La Serena ("Barnechea es perdedor de este partido por el marcador de 3 - 0")] cancelado; 0-3 do Tribunal Autónomo de Disciplina contra o Barnechea (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- **2024 · wiki-es_2024:2896:** [wo_v, gm = None, gv = None, obs = não disputado (falta de garantias de segurança): o Tribunal deu a vitória à Universidad de Concepción ("Santiago Wanderers es perdedor de este partido por el marcador de 0 - 3")] não disputado; 0-3 do tribunal contra o Santiago Wanderers (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- **2024 · wiki-es_2024:2217:** [gm = 1, gv = 0] 1-0 pela tabela da RSSSF (chile2024:793), pela tabela da própria Wikipédia (Deportes La Serena 42-15, Santiago Morning 35-35) e pelo transfermarkt; a linha do jogo na Wikipédia dá 2-1
- **2002 · chile02:1659:** [fase = Desempate do 6º lugar, grupo = , rodada = None] "Sixth Place Playoff" (chile02:1658), desempate entre os empatados em 6º do grupo A: fora da tabela do grupo (que fecha com os 14 jogos de cada um)

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 1)

- **2021:** Cobreloa None-None San Marcos de Arica (, wikipedia:es_2021:2082) rodada 17 (Zorros del Desierto); sem placar na página ("# - #"): o Tribunal de Disciplina da ANFP deu o 0-3 ao San Marcos de Arica (Wikipédia em espanhol (Primera B de Chile 2021, seção "Sanciones"))

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2020 · wiki-es_2020:2798:** tabela da Wikipédia com vitórias, empates e derrotas zerados (a da RSSSF, chile2020, fecha com os jogos)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 92)

- **1935:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1936:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1937:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1938:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1940:** Serie B: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final.
- **1941:** Serie B: o campeão é o Magallanes B (time reserva do Magallanes da 1ª): entra como "Magallanes (reservas)". Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes.
- **1943:** División de Ascenso: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- **1944:** División de Ascenso: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- **1945:** División de Ascenso: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- **1947:** División de Ascenso: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- **1948:** División de Ascenso: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- **1946:** División de Ascenso: campeão Fortín Mapocho pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "1946 not held"); sem vice nem jogos nas fontes (D-199 B).
- **1949:** División de Honor Amateur: Só o campeão (lista da RSSSF, chile2champ.html); sem jogos nem tabela completa nas fontes. Vice Maestranza Central pelas Wikipédias em espanhol e em inglês.
- **1950:** División de Honor Amateur: campeão Maestranza Central e vice Rangers pelos historiais das Wikipédias em espanhol (com nota de La Nación) e em inglês (a lista da RSSSF diz "1950-51 not held"); sem jogos nas fontes (D-199 B).
- **1951:** División de Honor Amateur: campeão Thomas Bata (o Soinca Bata de Peñaflor) e vice Maestranza Central pelos historiais das Wikipédias em espanhol (com nota de La Nación) e em inglês (a lista da RSSSF diz "1950-51 not held"); sem jogos nas fontes (D-199 B).
- **1954:** Campeão O'Higgins Braden, clube à parte do O'Higgins (D-198 A, 23/12/2026): o O'Higgins de Rancagua nasceu em 1955 da fusão do América com o O'Higgins Braden e não conta o título (Wikipédia es); a lista da RSSSF soma os dois ("O'Higgins-Braden").
- **1972:** Rodada 25: "Lister Rossel 1-1 Bádminton" na RSSSF é o jogo do San Luis (o Bádminton caiu em 1971 e não joga 1972; com o jogo a linha do San Luis fecha com a tabela): CONSERTA_TEXTO.
- **1972:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2017 Transición:** A final da Liguilla de Promoción (Unión La Calera x Santiago Wanderers, o último da 1ª divisão) é a promoção contra a 1ª divisão: fase "Desempate da promoção", fora da campanha; o Wanderers sai da classificação (CHI2-006). A semifinal (San Marcos de Arica x La Calera) é interna da 2ª e fica.
- **2017 Transición:** CHI2-025: os pênaltis da volta da final da promoção (Santiago Wanderers 0-1 Unión La Calera, 4-5) já estavam no pacote desde a parte 1c (leitor comum da Wikipédia, {{small}}).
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
- **2009:** CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- **2012:** A RSSSF e a Wikipédia em espanhol só têm as tabelas e as fases finais da Primera B de 2012.
- **2013/14:** A RSSSF e a Wikipédia em espanhol só têm as tabelas e a liguilla do 2º acesso.
- **2015/16:** Os jogos são os da Wikipédia em espanhol (primeira e segunda rodada e a liguilla pós-temporada); da RSSSF ficam as tabelas e os jogos que a Wikipédia não traz (o mesmo jogo com outro nome de fase sai).
- **2015/16:** CHI2-026: as liguillas pós-temporada da Wikipédia em espanhol são do Apertura ("primera rueda") e do Clausura ("segunda rueda"): "Apertura: Semifinal/Final" e "Clausura: Semifinal/Final"; a "Final de la Liguilla por el 2º Ascenso" (Everton x Deportes Puerto Montt) é a "Final da promoção".
- **2020:** A tabela da Wikipédia em espanhol (linha 2798) vem com vitórias, empates e derrotas zerados: fica fora da conferência; a da RSSSF fecha com os jogos.
- **2021:** Os jogos são os da Wikipédia em espanhol; a tabela da RSSSF difere em gols de alguns clubes (sem outra fonte com os jogos).
- **2021:** San Marcos de Arica (CHI2-010, CHI2-016): o Tribunal de Disciplina da ANFP tirou 23 pontos (caso Zederick Vega, jogador mal inscrito em 12 jogos) e deu 0-3 ao Barnechea (em campo 2-1, 25/07); o Cobreloa x San Marcos da rodada 17 ("# - #" na página) foi dado 0-3 ao San Marcos. Com isso a campanha dá os 16 pontos das tabelas da RSSSF e da Wikipédia (Wikipédia em espanhol (Primera B de Chile 2021, seção "Sanciones")). O "[-1]" da RSSSF no San Marcos sai (é a outra forma de chegar aos 16); o do Cobreloa fica (marca explícita da RSSSF; a Wikipédia não tem punição do Cobreloa).
- **2021:** A promoção Deportes Copiapó x Huachipato (22 e 26/01/2022, seção "Promoción") é contra o 15º da 1ª divisão: fase "Desempate da promoção (contra a 1ª divisão)", fora da campanha (CHI2-006).
- **1952:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1957:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1958:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1960:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1961:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1967:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1968:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1973:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1975:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1975:** CHI2-018 (D-75): o artilheiro da ficha da Wikipédia em espanhol (Jaime Fonseca, 24) saiu: fonte única (a RSSSF não tem o artilheiro da 2ª divisão de 1975).
- **1977:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1978:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1997 Apertura:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **1997 Clausura:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2002:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2002:** CHI2-023: autores com erro de digitação da página ("78-pen", "39pe") corrigidos no texto (CONSERTA_TEXTO).
- **2002:** O "Sixth Place Playoff" do grupo A (Deportes Melipilla 2-1 Deportes La Serena, 15/09, em Viña del Mar, com juvenis; chile02:1658) é desempate do 6º lugar: sai da tabela do grupo e da campanha.
- **2003:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2003:** CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- **2004:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2005:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2005:** CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- **2008:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2010:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2010:** CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- **2024:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2024:** CHI2-016: os três jogos cancelados do Barnechea (com Recoleta, Rangers e La Serena) e Santiago Wanderers x Universidad de Concepción (não disputado) são decisão do tribunal: W.O. sem gols (D-59), com a nota.
- **2024:** CHI2-017: La Serena x Santiago Morning (31/07) é 1-0 (tabela da RSSSF, tabela da Wikipédia e transfermarkt), não 2-1 como a linha do jogo na Wikipédia.
- **2014/15:** CHI2-025: as datas dos jogos da fase regular vêm do anexo da Wikipédia em espanhol ("Anexo:Primera B de Chile 2014-2015 - Resultados de la Fase Regular", es_2014-15-resultados.txt), pelo mesmo mandante, visitante e placar.
- **2023:** CHI2-016: La Serena x Deportes Iquique (23/09) foi 0-0 em campo; o Tribunal de Disciplina deu o 0-3 ao Iquique (La Serena escalou um suspenso): sem gols, pontos para o Iquique (D-59).
- **2023:** CHI2-017: Deportes Puerto Montt 0-0 Cobreloa e San Luis 1-0 Deportes Temuco (06/03) ficam: a tabela da RSSSF (chile2023) fecha com os dois placares da Wikipédia; o transfermarkt (1-2 e 0-3) fica sozinho.
- **2006:** CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- **2007:** CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.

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

- **Edições sem jogos (19):** 1935 a 1951 (só o campeão e o vice), 1993 a 1995 (só as tabelas da RSSSF) e 1992 (só o campeão). De 1987 a 1991, as tabelas e os jogos das liguillas.
- **Edições sem jogos** (20): 1935, 1936, 1937, 1938, 1940, 1941, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1986, 1992, 1993, 1994, 1995.
- **Décadas com menos da metade dos gols com autor:** 1950s, 1960s, 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão do Chile; escopo A: o 2º nível de cada época, 1935-2026). Ainda não está no banco.
- Sem jogos: 1935-1949 (Serie B e DIVHA, só o campeão), 1984-1986 e 1993-1995 (só as tabelas da RSSSF) e 1992 (só o campeão). Jogos parciais: 1987-1991 (só as liguillas), 2012 e 2013/14 (só as fases finais), 2018 (143 dos 240 jogos da fase regular na Wikipédia). Fonte que resolveria: o ogol (zerozero) para 1984-1995 e 2012-2014, não baixado.
- Artilheiros só onde a ficha da Wikipédia traz (11 edições); as listas "Topscorers" da RSSSF não entraram.
- Sem autores dos gols nas edições da Wikipédia (2012 em diante); a ESPN não entra.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/chi-2.md`):

- CHI2-001 (alta) A campeão (identidade) — 1954: As três listas dão O'Higgins Braden (en, pt, es), com artigo próprio; o O'Higgins nasceu da fusão do América com o O'Higgins Braden e conta 1 título da 2ª divisão (1964) e 10 temporadas na 1ªB, sem 1954 (es, Palmarés e '
- CHI2-002 (alta) A vice — 1984; 1985; 1986; 1988: 1984 Deportes Concepción (perdeu a final para o La Calera: 3-0 e 2-2); 1985 Fernández Vial (perdeu a final de 3 jogos para o Trasandino); 1986 O'Higgins (o clube também conta o vice de 1986; na Liguilla Final da RSSSF em
- CHI2-003 (alta) B classificação — 1984; 1985; 1986: RSSSF: Zona Norte e Zona Sur (9+9, 10+10, 12+12 clubes), as liguillas de ascenso/descenso e os jogos da final (1984 La Calera 3-0 e 2-2 Concepción; 1985 Fernández Vial 0-2, Trasandino 0-1, Trasandino 1-0 [Nov 17/24/26]; 
- CHI2-004 (alta) B classificação — 1987; 1988: RSSSF chile87: Zona Norte e Zona Sur com 14 clubes cada ('Final', 'Promotion Playoff', 'Relegation Playoff', 'Relegated'); chile88 ('Segunda División 1988/89'): 2 zonas de 12, Liguilla Ascenso Norte e Sur, Descenso Norte
- CHI2-005 (alta) B classificação (D-02) — 1976-1982: RSSSF chile76-82: 'Promotion/Relegation Liguilla' à parte (ex. 1976: Huachipato fica, Audax sobe, Trasandino fica, Rangers cai; 'Relegated: None' na 2ª); 1976 'First Stage', 'Promotion Stage', 'Relegation Stage' | SUGEST
- CHI2-006 (media) B classificação (promoção) — 1989; 1990; 1991; 2017 Transición; 2021: RSSSF chile89-91: 'Promotion/Relegation Playoff' (1989: 'Santiago Wanderers promoted, Unión San Felipe relegated'); es 2017 Transición: 'Liguilla de Promoción' (semifinal San Marcos x La Calera, final La Calera x Wandere
- CHI2-007 (media) B fases (D-02) — 2019; 2023; 2024; 2025: es (seções 'Liguilla de Promoción') e o transfermarkt ('Liguilla de Promoción Primera B', CL2P) dão uma liguilla interna da 2ª divisão | SUGESTÃO: fase 'Liguilla: primeira fase' (2023-2025, nível 2 ou 3) e 'Final da prom
- CHI2-008 (alta) B rebaixados (faltam) — 1970; 1974; 1984; 1985; 1987; 1988; 1989; 1990; 1991; 1993; 1994; 1995; 1997 Clausura; 2005; 2010; 2013/14; 2014/15; 2015/16; 2017 Transición; 2018; 2020; 2022; 2026: Campo 'descendidos' das fichas da Wikipédia es de cada temporada (a coleta leu só campeão, vice e goleador), as linhas 'Relegated: ...' do fim da seção da RSSSF (1970 'Relegated: Municipal', 1974 'Relegated: Coquimbo Uni
- CHI2-009 (media) B rebaixados (a mais) — 1968; 1976; 1977; 1980; 1987: RSSSF chile68: 'Iberia-Puente Alto were relegated but later readmitted'; os outros caem DA 1ª (a marca é da chi-1) | SUGESTÃO: tirar a marca de 1968 (readmitido, observação) e sair com os clubes da 1ª pelos CHI2-004/005;
- CHI2-010 (alta) B punições (ajuste de pontos) — 2009; 2021; 2024; 2025; 2026; 2002; 2004; 2006; 2007; 1991; 1996: Tabelas da RSSSF no próprio pacote (tabelas_publicadas.csv: pontos abaixo de pv*V+E; lista em revisao/CHI2/ajustes_saida.txt) e notas das tabelas da es ('Se le descontaron ... puntos'; 2021: 'San Marcos de Arica fue sanc
- CHI2-011 (media) B bônus de pontos — 1979-1983: RSSSF chile79-83 (tabelas do Campeonato Oficial com o bônus; 1983 'Coquimbo Unido 1 bonus point') | SUGESTÃO: ajuste = bônus da tabela, como no CH-005 da chi-1; mexer em: coleta/chi-2/importar.py (classificacao) e ler_rs
- CHI2-012 (alta) B classificação (soma em dobro) — 2008; 2009; 2011; 2012; 2015/16: As tabelas 'Apertura', 'Clausura' e 'Primeira fase' (anual) da RSSSF entram como 'fase só com tabela' e somam com os jogos das mesmas fases (o defeito do BOL2-001) | SUGESTÃO: não somar tabela de fase que já tem jogos; 2
- CHI2-013 (media) B classificação (D-02) — 1989; 1990; 1991: RSSSF chile89-91: tabelas da fase regular (2 zonas de 12) e das liguillas, com os pontos da 1ª fase levados ('points regular phase carried over') | SUGESTÃO: números = tabela da fase regular + liguilla (D-02: a campanha 
- CHI2-014 (alta) C jogos (faltam) — 2015/16; 2016/17; 2018: Os placares estão dentro de {{Enlace roto|1=[url N - N]|...}} e o leitor não os lê (lista em revisao/CHI2/es_linhas_placar_saida.txt) | SUGESTÃO: aceitar o placar dentro de {{Enlace roto}} (e de link) na célula do result
- CHI2-015 (media) C datas (ano) e temporada que cruza o ano — 1987; 1988; 1989; 1990; 2019; 2020; 2021: RSSSF: 'Segunda División 1988/89', '1989/90', '1990/91' (playoffs em jan/fev do ano seguinte); es 2019 (foto 'Deportes La Serena v Deportes Temuco 20200124'), transfermarkt CL2P (2019: 11-13/01/2020; 2020: 20-21/01/2021)
- CHI2-016 (media) C jogos de mesa (W.O./tribunal) — 2021; 2023; 2024: Notas da es ('El encuentro originalmente terminó con un empate 0-0...', 'Cancelado... Barnechea es perdedor por 3 - 0', 'sancionado con un marcador de 0-3'); transfermarkt 2021 San Marcos 2:1 Barnechea | SUGESTÃO: D-59: 
- CHI2-017 (baixa) C placares (a conferir) — 2023; 2024: transfermarkt: Puerto Montt 1:2 Cobreloa e San Luis 0:3 Temuco (07/03/2023); La Serena 1:0 Santiago Morning (01/08/2024). Fora isso, 1.918 de 1.923 placares de 2019 a 2026 iguais | SUGESTÃO: 3ª fonte (ANFP, campeonatochi
- CHI2-018 (media) D artilheiros (D-75) — 1975; 2002-2010: Lista 'Goleadores por torneo' da es e 'Topscorers' da RSSSF: 1975 Fonseca (Trasandino) 24; 2005 Paredes 25 (RSSSF 25); 2008 Estay 27; 2009 Vildozo 27 (RSSSF 26, ano todo); 2010 Ariel Pereyra (La Calera) 19 (RSSSF: Pereyr
- CHI2-019 (media) A edições antes de 1952 — 1942; 1943; 1946; 1949; 1950; 1951: es e en: Serie B até 1943 (1942 Green Cross 'B', 1943 Colo-Colo 'B'); de 1943 a 1951 a 'División de Ascenso' (1946 Fortín Mapocho; 1949 Copal y Flecha; 1950-51 Cuarta Zona), e a DIVHA só de 1949 a 1953 (1949 Ferroviarios
- CHI2-020 (baixa) A vices antes de 1952 — 1935-1949: es e en: 1935 Carlos Walker, 1936 Ferroviarios, 1937 Santiago National, 1938 Santiago National, 1940 Colo-Colo 'B', 1941 Maestranza Central, 1943 Metropolitano, 1944 Iberia, 1949 Maestranza Central; 1947 sem vice nas dua
- CHI2-021 (media) E clube (identidade) — 1983-1987; 1992-1997; 2019-2026: es 'Club de Deportes Santa Cruz': fundado em 1913 como Unión Comercio, 'se cambia el nombre a Club Unión Santa Cruz (2 de marzo de 1983)', 'En el año 1998 regresa a la Tercera División con el nombre de Deportes Santa Cru
- CHI2-022 (baixa) E clubes (cadastro) — -: RSSSF chile83 (Tercera): 'Iván Mayo (Villa Alemana) - Promoted'; PN4-016 ('Metropolitana de Santiago' em todos); es 1970-1972: 'Bádminton de Curicó' (mesmo artigo do Badminton), RSSSF chile68 'Iberia-Puente Alto (Puente 
- CHI2-023 (baixa) D autores (lixo) — 2002-2010: Linhas de autores da RSSSF com erro de digitação ('pe', ']', '}') que o leitor não limpa | SUGESTÃO: nome sem o resto, minuto e tipo (pênalti) lidos; 'result stood' vai para a observação do jogo; mexer em: coleta/chi-2/a
- CHI2-024 (baixa) C datas e fases (2002) — 2002: RSSSF chile02: '[Oct 16 - with professional teams]' e '[Oct 23 - with professional teams]' (cabeçalho de data com texto, não lido); 'Sixth Place Playoff [Sep 15 in Viña del Mar; played with youth teams]' | SUGESTÃO: data
- CHI2-025 (baixa) C datas e pênaltis — 2014/15; 2017 Transición: es 2014-15 remete ao 'Anexo: ... Resultados' com as datas; es 2017 Transición: '0 - 1 {{small|(4:5 [[Tiros desde el punto penal|p.]])}}' | SUGESTÃO: datas do anexo da es; pênaltis 4-5; mexer em: coleta/chi-2/wikipedia_jo
- CHI2-026 (baixa) C fases (nomes) — 2015/16: es 2015-16: 'Liguilla Postemporada de la Primera Rueda' (Everton), da Segunda Rueda (Puerto Montt) e a 'Final de la Liguilla por el 2º Ascenso' | SUGESTÃO: 'Apertura: Semifinal/Final', 'Clausura: Semifinal/Final' e 'Fina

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

