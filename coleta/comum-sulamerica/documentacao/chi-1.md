# Campeonato Chileno (`chi-1`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/chi-1/pacote/`, do código `coleta/chi-1/` e do relatório `docs/coleta/chi-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 109, de 1933 a 2025; 0 sem jogos.
- **Jogos:** 22587 (22566 com placar); **gols:** 69180; **gols com autor:** 21343 (31%); **cartões:** 26756.
- **Clubes:** 53; **artilheiros:** 91 edições com artilheiro (111 linhas, com empates).
- **Classificação final:** 109 edições; **tabelas publicadas guardadas para conferência:** 2047 linhas.
- **No banco:** sim; **último commit do pacote:** d7c683376.
- **Observação da competição:** 1ª divisão chilena de 1933 a 2025: uma edição por torneio que deu título de campeão (Apertura e Clausura em 1997, 2002-2009, 2011, 2012 e 2013/14-2016/17; Transición em 2013 e 2017; "2020" é a temporada 2020/21). Sem a Copa Chile, as liguillas e os jogos de promoção.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão chilena (chi-1): uma por torneio que deu título de campeão chileno.

Lista de títulos: RSSSF (chilechamp.html), conferida com a Wikipédia. De 1933 a 1996 um campeão por ano; Apertura e
Clausura deram título cada um em 1997, de 2002 a 2009, 2011, 2012 e de 2013/14 a 2016/17 (uma edição por torneio, como no
arg-1); os torneios de Transición de 2013 e 2017 também. 2010 e de 2018 em diante, um campeão por ano ("2020" é a temporada
2020/21). Ficam de fora a Copa Chile, as liguillas pré-Libertadores e pré-Sudamericana e os jogos de promoção contra clubes da
2ª divisão.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)], com as linhas do texto puro (rsssf_sul.texto); linha final None: até
  o primeiro título de outra competição (FIM_PADRAO).
- ogol: os anos em que a RSSSF só tem a tabela final (1984 a 1995 e 2025): o calendário do ogol é a base (ogol_jogos).
- espn: (início, fim) das datas da fase de pontos corridos do Clausura 2011 e de 2012, que a página da RSSSF não traz
  (só os mata-matas).
```

**Edições:** 109, uma por torneio que deu título de campeão chileno da 1ª divisão, de 1933 a 2025, como na lista de campeões da RSSSF (`chilechamp.html`) e na Wikipédia em inglês (as duas trazem os mesmos campeões). Apertura e Clausura deram título cada um em 1997, de 2002 a 2009, em 2011, 2012 e de 2013/14 a 2016/17: uma edição por torneio, como no arg-1; os torneios de Transición de 2013 e 2017 também. "2020" é a temporada 2020/21 (pandemia); 2019 foi encerrado na 24ª rodada pelos protestos de outubro.

**Fontes:** RSSSF (uma página por temporada, `data/coleta/chi-1/rsssf/`: base de jogos de 1933 a 1983 e de 1996 a 2024, com fases, grupos, rodadas, datas e autores dos gols; as tabelas da própria página e a lista de tabelas finais `chilehist.html`, de 1933 a 1996, são a conferência); ogol (base dos jogos de 1984 a 1995 e de 2025, anos em que a RSSSF só traz a tabela final; nos outros anos, rodada e data que faltam, conferência de placar e o nome de cada clube no ogol); ESPN (liga `chi.1`, 2001 em diante: base da fase de pontos corridos do Clausura 2011 e de 2012, que a RSSSF não traz; hora, estádio, público, gols com minuto e cartões); Wikipédia em inglês (lista de campeões, segunda fonte do campeão).

**Clubes:** Green Cross (Santiago, campeão em 1945), Green Cross-Temuco (1965) e Deportes Temuco (1985) são um clube só, como a RSSSF conta; Ferroviarios e Badminton (até 1949) e Ferrobádminton (fusão de 1950) ficam separados. Homônimos de clubes do banco levam a cidade: Everton de Viña del Mar, Rangers de Talca, Naval de Talcahuano, Metropolitano de Santiago.

**Regras:** o placar é o da RSSSF (ou do ogol e da ESPN, nos anos em que são a base); o ogol entra como conferência nos outros anos. Jogo decidido no tribunal leva o placar dado (`awd`) ou, sem placar, a vitória (`wo`, com o placar de campo na observação). Autores dos gols só entram quando a soma bate com o placar (senão ficam em `gols_texto`). Com a ESPN, os gols levam o minuto. Pontos por vitória: 2 até 1994 e 3 a partir de 1995 (várias temporadas tiveram pontos de bônus, que a tabela publicada mostra; a diferença vai em `ajuste_pontos`).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 81.
- **Edições com alguma tabela divergente** (27; motivo no relatório, na edição): 1937, 1941, 1946, 1947, 1948, 1951, 1953, 1961, 1962, 1963, 1964, 1965, 1968, 1969, 1970, 1973, 1976, 1977, 1979, 1982, 1987, 1991, 1993, 1999, 2001, 2004 Clausura, 2012 Clausura.
- **Edições sem tabela para conferir** (1): 1984.
- **Edições com menos jogos que o esperado:** 1939 (109 de 173).
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 1941 (90 de 88), 2009 Clausura (168 de 167), 2010 (307 de 306), 2019 (195 de 194), 2020 (308 de 307), 2023 (241 de 240), 2024 (240 de 239).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 7 | 348 | 56% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 10 | 1260 | 91% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 1858 | 16% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 2851 | 94% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 3099 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 2974 | 100% | 0% | 89% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 11 | 2514 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 18 | 3366 | 100% | 48% | 92% | 51% | 49% | 0% | 98% | 1.2 |
| 2010s | 17 | 2776 | 100% | 97% | 81% | 99% | 95% | 42% | 94% | 5.2 |
| 2020s | 6 | 1541 | 100% | 97% | 100% | 100% | 100% | 73% | 98% | 5.3 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1933: 8 clubes
- 1934: 12 clubes
- 1935 a 1936: 6 clubes
- 1937 a 1938: 7 clubes
- 1939 a 1943: 10 clubes
- 1944 a 1945: 12 clubes
- 1946 a 1948: 13 clubes
- 1949 a 1952: 12 clubes
- 1953 a 1961: 14 clubes
- 1962 a 1980: 18 clubes
- 1981 a 1982: 16 clubes
- 1983: 22 clubes
- 1984: 26 clubes
- 1985: 20 clubes
- 1986: 18 clubes
- 1987 a 2003 Clausura: 16 clubes
- 2004 Apertura a 2004 Clausura: 18 clubes
- 2005 Apertura a 2005 Clausura: 20 clubes
- 2006 Apertura a 2006 Clausura: 19 clubes
- 2007 Apertura a 2007 Clausura: 21 clubes
- 2008 Apertura a 2008 Clausura: 20 clubes
- 2009 Apertura a 2014/15 Clausura: 18 clubes
- 2015/16 Apertura a 2019: 16 clubes
- 2020: 18 clubes
- 2021: 17 clubes
- 2022 a 2025: 16 clubes

**Pontos por vitória:**

- 1933 a 1994: 2
- 1995 a 2025: 3

**Nome oficial:**

- 1933 a 1996: Campeonato Nacional de Primera División <ano>
- 1997 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 1997 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 1998 a 2001: Campeonato Nacional de Primera División <ano>
- 2002 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2002 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2003 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2003 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2004 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2004 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2005 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2005 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2006 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2006 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2007 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2007 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2008 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2008 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2009 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2009 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2010: Campeonato Nacional de Primera División <ano>
- 2011 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2011 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2012 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2012 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2013 Transición: Campeonato Nacional de Primera División <ano> – Torneo de Transición
- 2013/14 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2013/14 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2014/15 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2014/15 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2015/16 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2015/16 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2016/17 Apertura: Campeonato Nacional de Primera División <ano> – Apertura
- 2016/17 Clausura: Campeonato Nacional de Primera División <ano> – Clausura
- 2017 Transición: Campeonato Nacional de Primera División <ano> – Torneo de Transición
- 2018 a 2025: Campeonato Nacional de Primera División <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1933: pontos corridos + mata-mata
- 1934 a 1949: pontos corridos
- 1950 a 1951: pontos corridos + mata-mata
- 1952 a 1958: pontos corridos
- 1959: pontos corridos + desempate
- 1960: pontos corridos
- 1961: pontos corridos + desempate
- 1962 a 1967: pontos corridos
- 1968: pontos corridos + desempate + pontos corridos + desempate + pontos corridos
- 1969: pontos corridos + desempate + 2 grupos + pontos corridos
- 1970: pontos corridos + desempate + 2 grupos + pontos corridos + mata-mata
- 1971: pontos corridos + desempate
- 1972 a 1974: pontos corridos
- 1975 a 1977: pontos corridos + desempate
- 1978 a 1983: pontos corridos
- 1984: 2 grupos + desempate + pontos corridos
- 1985: pontos corridos
- 1986: pontos corridos + mata-mata
- 1987 a 1996: pontos corridos
- 1997 Apertura: pontos corridos + desempate
- 1997 Clausura a 2001: pontos corridos
- 2002 Apertura a 2006 Clausura: pontos corridos + mata-mata
- 2007 Apertura: pontos corridos
- 2007 Clausura a 2009 Clausura: pontos corridos + mata-mata
- 2010: pontos corridos
- 2011 Apertura a 2012 Clausura: pontos corridos + mata-mata
- 2013 Transición: pontos corridos
- 2013/14 Apertura: pontos corridos + desempate
- 2013/14 Clausura a 2019: pontos corridos
- 2020: pontos corridos + desempate
- 2021 a 2025: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1933: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1939: Primeira fase (liga); Segunda fase (liga); Terceira fase (liga)
- 1946: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1950: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1951: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 1954: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1955: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1957: Primeira fase (liga); Grupo do rebaixamento (liga)
- 1959: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)
- 1961: Primeira fase (liga); Desempate do título (mata_mata, ida_volta)
- 1968: Metropolitano (liga); Desempate do 5º lugar (mata_mata, jogo_unico); Provincial (liga); Desempate do 5º lugar do Provincial (mata_mata, jogo_unico); Promocional (liga); Promocional – Série A (liga); Promocional – Série B (liga); Nacional (liga)
- 1969: Metropolitano (liga); Provincial (liga); Desempate do rebaixamento (mata_mata, ida_volta); Nacional (grupos, 2 grupos); Fase final (liga)
- 1970: Metropolitano (liga); Provincial (liga); Desempate do rebaixamento (mata_mata, ida_volta); Nacional (grupos, 2 grupos); Fase final (liga); Final (mata_mata, jogo_unico)
- 1971: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1975: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1976: Primeira fase (liga); Desempate do título (mata_mata, ida_volta)
- 1977: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1984: Primeira fase (grupos, 2 grupos); Desempate do rebaixamento (mata_mata, jogo_unico); Fase final (liga)
- 1986: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1997 Apertura: Primeira fase (liga); Desempate do título (mata_mata, ida_volta)
- 1999: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2002 Apertura: Primeira fase (liga); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2002 Clausura: Primeira fase (liga); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003 Apertura: Primeira fase (liga); Repechaje (liga); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003 Clausura: Primeira fase (liga); Repechaje (liga); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004 Apertura: Primeira fase (liga); Repechaje (liga); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004 Clausura: Primeira fase (liga); Repechaje (liga); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2005 Apertura: Primeira fase (liga); Repechaje (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2005 Clausura: Primeira fase (liga); Repechaje (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2006 Apertura: Primeira fase (liga); Repechaje (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2006 Clausura: Primeira fase (liga); Repechaje (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007 Clausura: Primeira fase (liga); Repechaje (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2008 Apertura: Primeira fase (liga); Repechaje (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2008 Clausura: Primeira fase (liga); Repechaje (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2009 Apertura: Primeira fase (liga); Final (mata_mata, ida_volta)
- 2009 Clausura: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011 Apertura: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011 Clausura: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012 Apertura: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012 Clausura: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2013/14 Apertura: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)
- 2020: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 62 edições
- calculada: 47 edições

**Observações das edições:**

- 1984: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1985: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1986: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1987: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1988: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1989: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1990: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1991: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1992: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1993: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1994: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 1995: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol
- 2011 Clausura: a página da RSSSF traz só os mata-matas: a fase de pontos corridos vem da ESPN
- 2012 Apertura: a página da RSSSF traz só os mata-matas: a fase de pontos corridos vem da ESPN
- 2012 Clausura: a página da RSSSF traz só os mata-matas: a fase de pontos corridos vem da ESPN
- 2013 Transición: torneio de transição para o calendário europeu
- 2017 Transición: torneio de transição de volta ao calendário anual
- 2019: campeonato encerrado na 24ª rodada pelos protestos de outubro de 2019; a ANFP declarou campeão o líder
- 2020: temporada esticada até fevereiro de 2021 pela pandemia (a RSSSF chama de 2020/21)
- 2025: a RSSSF só traz a tabela final: os jogos vêm do calendário do ogol

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Colo Colo: 34
- Universidad de Chile: 18
- Universidad Católica: 16
- Cobreloa: 8
- Unión Española: 7
- Magallanes: 4
- Audax Italiano: 4
- Everton de Viña del Mar: 4
- Santiago Wanderers: 3
- Huachipato: 3
- Palestino: 2
- Santiago Morning: 1
- Green Cross de Santiago: 1
- Unión San Felipe: 1
- O'Higgins: 1
- Cobresal: 1
- Coquimbo Unido: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1933 | Magallanes | Colo Colo |
| 1934 | Magallanes | Audax Italiano |
| 1935 | Magallanes | Audax Italiano |
| 1936 | Audax Italiano | Magallanes |
| 1937 | Colo Colo | Magallanes |
| 1938 | Magallanes | Audax Italiano |
| 1939 | Colo Colo | Santiago Morning |
| 1940 | Universidad de Chile | Audax Italiano |
| 1941 | Colo Colo | Santiago Morning |
| 1942 | Santiago Morning | Magallanes |
| 1943 | Unión Española | Colo Colo |
| 1944 | Colo Colo | Audax Italiano |
| 1945 | Green Cross de Santiago | Unión Española |
| 1946 | Audax Italiano | Magallanes |
| 1947 | Colo Colo | Audax Italiano |
| 1948 | Audax Italiano | Unión Española |
| 1949 | Universidad Católica | Santiago Wanderers |
| 1950 | Everton de Viña del Mar | Unión Española |
| 1951 | Unión Española | Audax Italiano |
| 1952 | Everton de Viña del Mar | Colo Colo |
| 1953 | Colo Colo | Palestino |
| 1954 | Universidad Católica | Colo Colo |
| 1955 | Palestino | Colo Colo |
| 1956 | Colo Colo | Santiago Wanderers |
| 1957 | Audax Italiano | Universidad de Chile |
| 1958 | Santiago Wanderers | Colo Colo |
| 1959 | Universidad de Chile | Colo Colo |
| 1960 | Colo Colo | Santiago Wanderers |
| 1961 | Universidad Católica | Universidad de Chile |
| 1962 | Universidad de Chile | Universidad Católica |
| 1963 | Colo Colo | Universidad de Chile |
| 1964 | Universidad de Chile | Universidad Católica |
| 1965 | Universidad de Chile | Universidad Católica |
| 1966 | Universidad Católica | Colo Colo |
| 1967 | Universidad de Chile | Universidad Católica |
| 1968 | Santiago Wanderers | Universidad Católica |
| 1969 | Universidad de Chile | Rangers de Talca |
| 1970 | Colo Colo | Unión Española |
| 1971 | Unión San Felipe | Universidad de Chile |
| 1972 | Colo Colo | Unión Española |
| 1973 | Unión Española | Colo Colo |
| 1974 | Huachipato | Palestino |
| 1975 | Unión Española | Deportes Concepción |
| 1976 | Everton de Viña del Mar | Unión Española |
| 1977 | Unión Española | Everton de Viña del Mar |
| 1978 | Palestino | Cobreloa |
| 1979 | Colo Colo | Cobreloa |
| 1980 | Cobreloa | Universidad de Chile |
| 1981 | Colo Colo | Cobreloa |
| 1982 | Cobreloa | Colo Colo |
| 1983 | Colo Colo | Cobreloa |
| 1984 | Universidad Católica | Cobresal |
| 1985 | Cobreloa | Everton de Viña del Mar |
| 1986 | Colo Colo | Palestino |
| 1987 | Universidad Católica | Colo Colo |
| 1988 | Cobreloa | Cobresal |
| 1989 | Colo Colo | Universidad Católica |
| 1990 | Colo Colo | Universidad Católica |
| 1991 | Colo Colo | Coquimbo Unido |
| 1992 | Cobreloa | Colo Colo |
| 1993 | Colo Colo | Cobreloa |
| 1994 | Universidad de Chile | Universidad Católica |
| 1995 | Universidad de Chile | Universidad Católica |
| 1996 | Colo Colo | Universidad Católica |
| 1997 Apertura | Universidad Católica | Colo Colo |
| 1997 Clausura | Colo Colo | Universidad Católica |
| 1998 | Colo Colo | Universidad de Chile |
| 1999 | Universidad de Chile | Universidad Católica |
| 2000 | Universidad de Chile | Cobreloa |
| 2001 | Santiago Wanderers | Universidad Católica |
| 2002 Apertura | Universidad Católica | Rangers de Talca |
| 2002 Clausura | Colo Colo | Universidad Católica |
| 2003 Apertura | Cobreloa | Colo Colo |
| 2003 Clausura | Cobreloa | Colo Colo |
| 2004 Apertura | Universidad de Chile | Cobreloa |
| 2004 Clausura | Cobreloa | Unión Española |
| 2005 Apertura | Unión Española | Coquimbo Unido |
| 2005 Clausura | Universidad Católica | Universidad de Chile |
| 2006 Apertura | Colo Colo | Universidad de Chile |
| 2006 Clausura | Colo Colo | Audax Italiano |
| 2007 Apertura | Colo Colo | Universidad Católica |
| 2007 Clausura | Colo Colo | Universidad de Concepción |
| 2008 Apertura | Everton de Viña del Mar | Colo Colo |
| 2008 Clausura | Colo Colo | Palestino |
| 2009 Apertura | Universidad de Chile | Unión Española |
| 2009 Clausura | Colo Colo | Universidad Católica |
| 2010 | Universidad Católica | Colo Colo |
| 2011 Apertura | Universidad de Chile | Universidad Católica |
| 2011 Clausura | Universidad de Chile | Cobreloa |
| 2012 Apertura | Universidad de Chile | O'Higgins |
| 2012 Clausura | Huachipato | Unión Española |
| 2013 Transición | Unión Española | Universidad Católica |
| 2013/14 Apertura | O'Higgins | Universidad Católica |
| 2013/14 Clausura | Colo Colo | Universidad Católica |
| 2014/15 Apertura | Universidad de Chile | Santiago Wanderers |
| 2014/15 Clausura | Cobresal | Colo Colo |
| 2015/16 Apertura | Colo Colo | Universidad Católica |
| 2015/16 Clausura | Universidad Católica | Colo Colo |
| 2016/17 Apertura | Universidad Católica | Deportes Iquique |
| 2016/17 Clausura | Universidad de Chile | Colo Colo |
| 2017 Transición | Colo Colo | Unión Española |
| 2018 | Universidad Católica | Universidad de Concepción |
| 2019 | Universidad Católica | Colo Colo |
| 2020 | Universidad Católica | Unión La Calera |
| 2021 | Universidad Católica | Colo Colo |
| 2022 | Colo Colo | Ñublense |
| 2023 | Huachipato | Cobresal |
| 2024 | Colo Colo | Universidad de Chile |
| 2025 | Coquimbo Unido | Universidad Católica |

**Rebaixados marcados na classificação:** 109 em 54 edições (só onde a tabela publicada marca a queda); quem mais caiu: Deportes La Serena (7), San Luis de Quillota (6), Rangers de Talca (6), Santiago Wanderers (6), O'Higgins (5).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1934: Audax Italiano -1
- 1934: Colo Colo +1
- 1934: Unión Española +2
- 1934: Badminton -2
- 1934: Morning Star +1
- 1935: Audax Italiano -1
- 1935: Badminton +1
- 1935: Colo Colo -1
- 1935: Unión Española +1
- 1957: San Luis de Quillota -13
- 1969: Universidad de Chile +5
- 1969: Rangers de Talca +5
- 1969: Deportes Temuco +4
- 1969: Unión Española +4
- 1969: Colo Colo +2
- 1969: Huachipato +2
- 1969: Everton de Viña del Mar +3
- 1969: Unión La Calera +1
- 1969: Audax Italiano +1
- 1969: Palestino +3
- 1970: Colo Colo +3
- 1970: Unión Española +5
- 1970: Universidad de Chile +2
- 1970: Universidad Católica +4
- 1970: Deportes Concepción +5
- 1970: Everton de Viña del Mar +1
- 1970: Deportes Temuco +4
- 1970: Huachipato +3
- 1970: Deportes La Serena +2
- 1970: O'Higgins +1
- 1979: Colo Colo +1
- 1979: Cobreloa +1
- 1979: Unión Española +1
- 1979: Universidad de Chile +2
- 1980: Cobreloa +1
- 1980: Universidad de Chile +1
- 1980: Colo Colo +1
- 1980: Deportes Iquique +2
- 1981: Colo Colo +2
- 1981: Unión Española +1
- 1981: Audax Italiano +1
- 1981: Everton de Viña del Mar +1
- 1982: Cobreloa +1
- 1982: Colo Colo +2
- 1982: Universidad de Chile +1
- 1982: Universidad Católica +1
- 1983: Universidad Católica +2
- 1983: Naval de Talcahuano +1
- 1983: Deportes Iquique +1
- 1983: Santiago Wanderers +1
- 1990: Colo Colo +2
- 1990: Universidad Católica +1
- 1990: Unión Española +1
- 1990: O'Higgins +1
- 1998: Deportes Temuco -15
- 2003 Clausura: Unión San Felipe -3
- 2004 Clausura: Universidad de Chile -3
- 2004 Clausura: Unión San Felipe -3
- 2004 Clausura: Deportes Puerto Montt -3
- 2007 Apertura: Santiago Wanderers -3
- 2008 Apertura: Deportes Concepción -6
- 2009 Clausura: Rangers de Talca -3
- 2009 Clausura: Curicó Unido -3
- 2011 Apertura: Colo Colo -1
- 2014/15 Clausura: Cobreloa -3
- 2021: Deportes Melipilla -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/chi-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 38)

- **chile44 · 167:** «Everton                 0-2 Santiago Morning» → «Everton                 0-2 Universidad Católica»: clube trocado na rodada (um clube aparece duas vezes, o outro nenhuma); com a troca a tabela publicada fecha (CH-002)
- **chile43 · 186:** «Audax Italiano          3-4 Santiago Morning» → «Audax Italiano          3-4 Badminton»: clube trocado na rodada (um clube aparece duas vezes, o outro nenhuma); com a troca a tabela publicada fecha (CH-002)
- **chile53 · 198:** «Magallanes              1-1 Rangers» → «Unión Española          1-1 Rangers»: clube trocado na rodada (um clube aparece duas vezes, o outro nenhuma); com a troca a tabela publicada fecha (CH-002)
- **chile72 · 214:** «Universidad Católica    2-0 Unión San Felipe» → «Unión Española          2-0 Unión San Felipe»: clube trocado na rodada (um clube aparece duas vezes, o outro nenhuma); com a troca a tabela publicada fecha (CH-002)
- **chiletops · 16:** «Costa Rica Audax» → «Costa Rica  Audax»: um espaço só entre o país e o clube: a linha não era lida (CH-018)
- **chiletops · 17:** «Costa Rica Audax» → «Costa Rica  Audax»: um espaço só entre o país e o clube (CH-018)
- **chile70 · 667:** «- 1-71 Colo Colo» → «Colo Colo»: a data "- 1-71" (janeiro de 1971, sem o dia) não deixava o leitor pegar a final do título (RC5-618); o dia vem do solofutbol.cl
- **chile2020 · 47:** «[Jan 24]» → «[Jan 24, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 50:** «[Jan 25]» → «[Jan 25, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 53:** «[Jan 26]» → «[Jan 26, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 57:** «[Jan 28]» → «[Jan 28, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 62:** «[Jan 31]» → «[Jan 31, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 64:** «[Feb 1]» → «[Feb 1, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 68:** «[Feb 2]» → «[Feb 2, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 72:** «[Feb 3]» → «[Feb 3, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 78:** «[Feb 7]» → «[Feb 7, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 80:** «[Feb 8]» → «[Feb 8, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 84:** «[Feb 9]» → «[Feb 9, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 88:** «[Feb 10]» → «[Feb 10, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 93:** «[Feb 14]» → «[Feb 14, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 95:** «[Feb 15]» → «[Feb 15, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 99:** «[Feb 16]» → «[Feb 16, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 103:** «[Feb 17]» → «[Feb 17, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 109:** «[Feb 21]» → «[Feb 21, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 112:** «[Feb 22]» → «[Feb 22, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 115:** «[Feb 23]» → «[Feb 23, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 119:** «[Feb 24]» → «[Feb 24, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 124:** «[Feb 28]» → «[Feb 28, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 126:** «[Feb 29]» → «[Feb 29, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 130:** «[Mar 1]» → «[Mar 1, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 134:** «[Mar 2]» → «[Mar 2, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 136:** «[Mar 3]» → «[Mar 3, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 140:** «[Mar 5]» → «[Mar 5, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 143:** «[Mar 7]» → «[Mar 7, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 147:** «[Mar 9]» → «[Mar 9, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 149:** «[Mar 10]» → «[Mar 10, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 156:** «[Mar 14]» → «[Mar 14, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia
- **chile2020 · 159:** «[Mar 15]» → «[Mar 15, 2020]»: rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da pausa da pandemia

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 31)

- **1968 · chile68:656:** [descartado] Second Place Playoff, U. Católica bt U. de Chile: vitória sem placar ("bt") num desempate, que o leitor comum passou a ler como W.O. (revisão de 23/12/2026): fica fora, como antes, porque sem placar ela tira do ogol as datas dos outros jogos do mesmo par na edição (outras_fontes); pendência: entrar com o vencedor quando o casamento com o ogol aceitar o 3º jogo
- **1969 · chile69:133:** [descartado] Fifth Place Playoff, Audax Italiano bt U. Católica: vitória sem placar ("bt") num desempate, que o leitor comum passou a ler como W.O. (revisão de 23/12/2026): fica fora, como antes, porque sem placar ela tira do ogol as datas dos outros jogos do mesmo par na edição (outras_fontes); pendência: entrar com o vencedor quando o casamento com o ogol aceitar o 3º jogo
- **1986 · ogol:5324357:** [m = Cobreloa, v = San Luis de Quillota] Cobreloa 1-1 San Luis: adversários trocados no ogol na última rodada de 1986 (25/01/1987); com os jogos dos rounds 5/22 e 7/24, os que faltam são o returno do round 17 (Cobreloa x San Luis e Rangers x Cobresal), e a tabela da chilehist decide o placar (Cobreloa 53-28 e Cobresal 53-35 só fecham assim) (CH-014)
- **1986 · ogol:5324358:** [v = Cobresal] Rangers 0-0 Cobresal: adversários trocados no ogol na última rodada de 1986 (25/01/1987); com os jogos dos rounds 5/22 e 7/24, os que faltam são o returno do round 17 (Cobreloa x San Luis e Rangers x Cobresal), e a tabela da chilehist decide o placar (Cobreloa 53-28 e Cobresal 53-35 só fecham assim) (CH-014)
- **1968 · chile68:294:** [fase = Desempate do 5º lugar do Provincial, grupo = ] quadrangular do 5º lugar do Provincial ("Fifth Place Playoff:"), não a 1ª fase (CH-022)
- **1968 · chile68:295:** [fase = Desempate do 5º lugar do Provincial, grupo = ] quadrangular do 5º lugar do Provincial ("Fifth Place Playoff:"), não a 1ª fase (CH-022)
- **1968 · chile68:298:** [fase = Desempate do 5º lugar do Provincial, grupo = ] quadrangular do 5º lugar do Provincial ("Fifth Place Playoff:"), não a 1ª fase (CH-022)
- **1968 · chile68:299:** [fase = Desempate do 5º lugar do Provincial, grupo = ] quadrangular do 5º lugar do Provincial ("Fifth Place Playoff:"), não a 1ª fase (CH-022)
- **1968 · chile68:302:** [fase = Desempate do 5º lugar do Provincial, grupo = ] quadrangular do 5º lugar do Provincial ("Fifth Place Playoff:"), não a 1ª fase (CH-022)
- **1968 · chile68:303:** [fase = Desempate do 5º lugar do Provincial, grupo = ] quadrangular do 5º lugar do Provincial ("Fifth Place Playoff:"), não a 1ª fase (CH-022)
- **1990 · ogol:5257815:** [gm = 2, gv = 1, obs = placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz 2-0] Universidad Católica 2-1 Everton: o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013)
- **1990 · ogol:5257902:** [gm = 1, gv = 1, obs = placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz 0-0] Unión Española 1-1 La Serena: o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013)
- **1990 · ogol:5257949:** [gm = 0, gv = 0, obs = placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz 1-1] Huachipato 0-0 Palestino: o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013)
- **1991 · ogol:5249721:** [gm = 4, gv = 2, obs = placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz 4-1] O'Higgins 4-2 Deportes Concepción: o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013)
- **1993 · ogol:5247516:** [gm = 2, gv = 1, obs = placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz 3-1] Everton 2-1 Unión Española: o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013)
- **1994 · ogol:5241920:** [gm = 1, gv = 0, obs = placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz 0-1] Universidad Católica 1-0 Universidad de Chile: o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013)
- **1995 · ogol:5237549:** [gm = 2, gv = 0, obs = placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz 2-1; data 11/06 do ogol e da Wikipédia em espanhol (o Transfermarkt dá 10/06)] Palestino 2-0 La Serena: o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013); a data fica 11/06/1995 (ogol e Wikipédia em espanhol; o Transfermarkt dá 10/06)
- **1985 · ogol:5326708:** [gm = 0, gv = 2, obs = o ogol traz 0-0; La Nación de 05/08/1985 e Wikipédia em inglês: 0-2 (CH-007)] Deportes Arica 0-2 Everton (04/08/1985): ficha do jogo no La Nación de 05/08/1985 (Arica 0, Everton 2; gols 57' Baeza e 89' P.P. Díaz); a matriz de resultados da Wikipédia em inglês (1985 Campeonato Nacional Primera División) dá o mesmo placar, e com os 4 jogos a tabela da chilehist fecha (CH-007)
- **1985 · ogol:5326898:** [gm = 3, gv = 1, obs = o ogol traz 5-1; La Nación de 05/12/1985 e Wikipédia em inglês: 3-1 (CH-007)] Everton 3-1 Deportes Arica (04/12/1985): ficha do jogo no La Nación de 05/12/1985 (gols 24' P.P. Díaz, 65' e 72' Figueroa; 74' Cabrera); a matriz de resultados da Wikipédia em inglês (1985 Campeonato Nacional Primera División) dá o mesmo placar, e com os 4 jogos a tabela da chilehist fecha (CH-007)
- **1985 · ogol:5326634:** [gm = 3, gv = 0, obs = o ogol traz 4-0; La Nación de 24/06/1985 e Wikipédia em inglês: 3-0 (CH-007)] O'Higgins 3-0 San Luis (23/06/1985): ficha do jogo no La Nación de 24/06/1985 (gols 35' e 65' Aníbal González, 77' Butti); a matriz de resultados da Wikipédia em inglês (1985 Campeonato Nacional Primera División) dá o mesmo placar, e com os 4 jogos a tabela da chilehist fecha (CH-007)
- **1985 · ogol:5326822:** [gm = 2, gv = 2, obs = o ogol traz 2-1; La Nación de 21/10/1985 e Wikipédia em inglês: 2-2 (CH-007)] San Luis 2-2 O'Higgins (20/10/1985): ficha do jogo no La Nación de 21/10/1985 (gols 43' Arancibia, 52' Quiroz, 71' Garrido, 89' Orellana de pênalti); a matriz de resultados da Wikipédia em inglês (1985 Campeonato Nacional Primera División) dá o mesmo placar, e com os 4 jogos a tabela da chilehist fecha (CH-007)
- **1985 · ogol:5326870:** [m = Audax Italiano, v = Palestino, gm = 1, gv = 5, obs = o ogol traz Palestino 5-1 Audax Italiano; La Nación de 17/11/1985 e Wikipédia em inglês dão o Audax como mandante (CH-007)] Audax Italiano 1-5 Palestino (16/11/1985): o ogol põe o Palestino em casa nos dois jogos com o Audax; La Nación de 17/11/1985 (Audax Italiano 1, Palestino 5, Santa Laura) e a matriz da Wikipédia em inglês dão o Audax como mandante (CH-007)
- **1986 · ogol:5324237:** [gm = 3, gv = 0, obs = o ogol traz 1-0; Wikipédia em inglês: 3-0, que fecha a tabela da RSSSF (CH-013)] Everton 3-0 Rangers (09/11/1986): matriz de resultados da Wikipédia em inglês (1986 Campeonato Nacional Primera División), com o placar que fecha a tabela da chilehist dos dois clubes; a base do ano é o próprio ogol, então o "mesmo placar no ogol" não provava erro da tabela (CH-013)
- **1988 · ogol:5276042:** [gm = 3, gv = 1, obs = o ogol traz 3-0; La Nación de 31/12/1988 e Wikipédia em inglês: 3-1 (CH-013)] Unión Española 3-1 Deportes Concepción (30/12/1988): La Nación de 31/12/1988 ("Hispanos ganaron 3 a 1 a Concepción", ficha com o gol de pênalti de Carlos Díaz aos 83') e matriz de resultados da Wikipédia em inglês (1988 Campeonato Nacional Primera División), com o placar que fecha a tabela da chilehist dos dois clubes; a base do ano é o próprio ogol, então o "mesmo placar no ogol" não provava erro da tabela (CH-013)
- **1988 · ogol:5276064:** [gm = 4, gv = 2, obs = o ogol traz 4-1; Wikipédia em inglês: 4-2, que fecha a tabela da RSSSF (CH-013)] Deportes Iquique 4-2 Everton (15/01/1989): matriz de resultados da Wikipédia em inglês (1988 Campeonato Nacional Primera División), com o placar que fecha a tabela da chilehist dos dois clubes; a base do ano é o próprio ogol, então o "mesmo placar no ogol" não provava erro da tabela (CH-013)
- **1989 · ogol:5272402:** [gm = 2, gv = 2, obs = o ogol traz 1-1; Wikipédia em inglês: 2-2, que fecha a tabela da RSSSF (CH-013)] Unión Española 2-2 Fernández Vial (11/11/1989): matriz de resultados da Wikipédia em inglês (1989 Campeonato Nacional Primera División), com o placar que fecha a tabela da chilehist dos dois clubes; a base do ano é o próprio ogol, então o "mesmo placar no ogol" não provava erro da tabela (CH-013)
- **1990 · ogol:5258048:** [gm = 0, gv = 0, obs = o ogol traz 1-0; Wikipédia em inglês: 0-0, que fecha a tabela da RSSSF (CH-013)] O'Higgins 0-0 Cobresal (29/12/1990): matriz de resultados da Wikipédia em inglês (1990 Campeonato Nacional Primera División), com o placar que fecha a tabela da chilehist dos dois clubes; a base do ano é o próprio ogol, então o "mesmo placar no ogol" não provava erro da tabela (CH-013); o Transfermarkt não serve aqui (na 28ª rodada põe O'Higgins 1-0 Huachipato, o 3º jogo do par, e Universidad Católica 1-0 Cobresal)
- **1988 · ogol:5293713:** [m = Naval de Talcahuano, v = O'Higgins, gm = 1, gv = 1, data = None, rodada = None] o ogol repete O'Higgins 0-2 Naval (com a mesma data, 28/08/1988, e a rodada 8); o jogo que falta é Naval 1-1 O'Higgins, de data desconhecida (CH-014)
- **1970 · chile70:463:** [gm = 2, gv = 3, obs = placar do solofutbol.cl (2-3), que fecha a tabela do Nacional da RSSSF e a da chilehist; a RSSSF dá 0-3 (RC5-622)] Deportes Temuco 2-3 Everton (18/10/1970): placar do solofutbol.cl, que fecha a tabela do Nacional da página e a da chilehist no Temuco (24:21); a RSSSF dá 0-3 (RC5-622)
- **1969 · chile69:80:** [obs = sem data: o solofutbol.cl dá Universidad Católica 1-3 Magallanes em 04/06/1969 (Santa Laura), com outro placar e 6 semanas depois da 8ª rodada (26-27/04); pode ser outro jogo (RC5-622)] Magallanes 0-1 Universidad Católica (8ª rodada do Metropolitano): sem data; o solofutbol.cl dá Universidad Católica 1-3 Magallanes em 04/06/1969, com outro placar e 6 semanas depois da rodada: não é o mesmo jogo (RC5-622)
- **2011 Apertura · chile2011:67:** [vale o placar de campo, gm = 2, gv = 0] Ñublense 2-0 Wanderers: a decisão do tribunal foi revogada ("award revoked") (CH-015)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 26)

- **1998:** Artilheiro Pedro González 23 (RSSSF chiletops; o próprio jogador, em entrevista à Cooperativa de 2005, diz 23); a Wikipédia em espanhol e o national-football-teams dão 25 (CH-018, D-17 d).
- **1968:** Artilheiro Eladio Zárate 32 (Wikipédia em espanhol, campeonatochileno.cl e national-football-teams); a RSSSF chiletops dá Carlos Reinoso 21 (CH-018, D-17 d).
- **1986:** Everton e Rangers: a tabela da chilehist dá ao Everton 2 gols a mais contra o Rangers (33-38 e 33-42); só cabe no Everton 1-0 Rangers de 09/11/1986, e a matriz de resultados da Wikipédia em inglês dá 3-0: o placar foi corrigido (CH-013, 23/12/2026; o La Nación de 10 e 11/11/1986 não traz a ficha legível)
- **1985:** CH-007 (23/12/2026): vice Everton (19-12-7, 50 pontos), como a chilehist e a Wikipédia em espanhol. Os jogos do ogol davam Everton 18-13-7 e San Luis 9-11-18: o ogol erra 4 placares (Arica 0-0 Everton e Everton 5-1 Arica, que são 0-2 e 3-1; O'Higgins 4-0 San Luis e San Luis 2-1 O'Higgins, que são 3-0 e 2-2), conferidos na ficha de cada jogo no La Nación do dia seguinte (arpa.udp.cl) e na matriz de resultados da Wikipédia em inglês; com eles, a tabela da chilehist fecha com os jogos. O mando de Audax Italiano 1-5 Palestino (16/11/1985) também vem dessas duas fontes (o ogol punha o Palestino em casa nos dois jogos).
- **1984:** duas zonas (Norte e Sul) de 13 clubes e um quadrangular final. As tabelas das zonas (chilehist.html) dão 26 jogos por clube: os 24 da zona e 2 interzonais. O calendário do ogol, a base deste ano, não tem os 26 jogos interzonais; nenhuma outra fonte que baixamos os traz. A classificação é calculada com os jogos que há
- **1951:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1952:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1953:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1954:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1955:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1956:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1957:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1959:** CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a dia. A pendência reabre com fonte nova
- **1967:** CH-028 (02/01/2027): o calendário do ogol desta edição não tem os jogos da temporada (baixado de novo em 02/01/2027, igual) e a RSSSF não traz as datas; as datas vêm do solofutbol.cl (cópia do Wayback Machine, solofutbol.py), rodada por rodada, só nos jogos sem data
- **1967:** RC5-619 (02/01/2027): o mando é o do solofutbol.cl nos jogos ligados a ele. No site o 1º clube joga sempre no próprio estádio (1967: Everton 17 de 17 em Sausalito, O'Higgins 17 de 17 no Braden; 1969: Green Cross 9 de 9 em Temuco; 1970: Huachipato 10 de 10 em Las Higueras) e o ogol da liguilla de 1969 dá o mesmo mando em 6 dos 8 jogos em que o site e a RSSSF diferem; a RSSSF não põe o mandante primeiro. Nesses jogos mandante e visitante (e os gols) foram trocados, com o mesmo id e a nota; a classificação não muda
- **1967:** RC5-624 (02/01/2027): Deportes Temuco 2-4 Unión Española (18ª rodada, 27/08/1967, a 1ª do 2º turno): a RSSSF (chile67) e o solofutbol.cl põem a Unión Española primeiro, mas a linha do site dá o jogo em Temuco ("Temuco | Union Española 4 / Green Cross 2") e a revista Estadio nº 1264 (1º/09/1967, "Para la historia", Memoria Chilena) dá "Estadio Municipal de Temuco. Público: 5.783"; a 1ª rodada (Unión Española 1-2 Green Cross, 09/04/1967) foi no Nacional. Mandante e visitante (e os gols) trocados, com o mesmo id, o estádio e a cidade; a classificação não muda. Nos 791 jogos ligados ao site, é o único em que o estádio da linha é a cidade do 2º clube sem troca do RC5-619
- **1969:** CH-028 (02/01/2027): o calendário do ogol desta edição não tem os jogos da temporada (baixado de novo em 02/01/2027, igual) e a RSSSF não traz as datas; as datas vêm do solofutbol.cl (cópia do Wayback Machine, solofutbol.py), rodada por rodada, só nos jogos sem data. Ficam sem data, por falta de prova (D-266), os 162 jogos da 2ª fase (Nacional; a página do solofutbol dela não está no Wayback Machine), os 2 do desempate do rebaixamento (fora do solofutbol) e 2 da 10ª rodada do Metropolitano, que o solofutbol traz com outros pares de clubes (Universidad Católica 4-3 Magallanes e Unión Española 3-3 Santiago Morning; na RSSSF, Santiago Morning 3-4 Universidad Católica e Magallanes 3-3 Unión Española)
- **1969:** RC5-619 (02/01/2027): o mando é o do solofutbol.cl nos jogos ligados a ele. No site o 1º clube joga sempre no próprio estádio (1967: Everton 17 de 17 em Sausalito, O'Higgins 17 de 17 no Braden; 1969: Green Cross 9 de 9 em Temuco; 1970: Huachipato 10 de 10 em Las Higueras) e o ogol da liguilla de 1969 dá o mesmo mando em 6 dos 8 jogos em que o site e a RSSSF diferem; a RSSSF não põe o mandante primeiro. Nesses jogos mandante e visitante (e os gols) foram trocados, com o mesmo id e a nota; a classificação não muda; nos 2 da liguilla em que o ogol dá o mando da RSSSF (Unión Española 0-2 Green Cross e Unión Española 2-2 Rangers), duas fontes contra uma, fica o da RSSSF
- **1969:** RC5-622 (02/01/2027): Magallanes 0-1 Universidad Católica (8ª rodada do Metropolitano) fica sem data: a linha do solofutbol.cl que dava 04/06/1969 traz Universidad Católica 1-3 Magallanes, com outro placar, 6 semanas depois da rodada (26-27/04) e depois da última (31/05-01/06); o site traz o par 3 vezes (1ª, 8ª e 10ª rodadas) e o 0-1 da RSSSF fecha a tabela do Metropolitano: não é o mesmo jogo (talvez um jogo repetido)
- **1970:** CH-028 (02/01/2027): o calendário do ogol desta edição não tem os jogos da temporada (baixado de novo em 02/01/2027, igual) e a RSSSF não traz as datas; as datas vêm do solofutbol.cl (cópia do Wayback Machine, solofutbol.py), rodada por rodada, só nos jogos sem data. Ficam sem data 4 jogos com a data errada no solofutbol ("1900-07-28" na 14ª rodada do Metropolitano e "1970-09-12" na 1ª da liguilla final, jogada de 9 a 16 de dezembro)
- **1970:** RC5-619 (02/01/2027): o mando é o do solofutbol.cl nos jogos ligados a ele. No site o 1º clube joga sempre no próprio estádio (1967: Everton 17 de 17 em Sausalito, O'Higgins 17 de 17 no Braden; 1969: Green Cross 9 de 9 em Temuco; 1970: Huachipato 10 de 10 em Las Higueras) e o ogol da liguilla de 1969 dá o mesmo mando em 6 dos 8 jogos em que o site e a RSSSF diferem; a RSSSF não põe o mandante primeiro. Nesses jogos mandante e visitante (e os gols) foram trocados, com o mesmo id e a nota; a classificação não muda
- **1970:** RC5-623 (02/01/2027): em 2 jogos da 2ª fase o solofutbol.cl põe primeiro o clube de fora, e o estádio da própria linha mostra o mando da RSSSF: "La Calera | Audax Italiano 2 / Unión Calera 1" (6ª rodada, 06/09/1970) e "Nacional | Concepción 2 / Audax Italiano 0" (9ª rodada, 27/09/1970; o Nacional é a casa do Audax). Ficam Unión La Calera 1-2 Audax Italiano e Audax Italiano 0-2 Deportes Concepción, como na RSSSF (chile70). A regra (solofutbol.py): não troca o mando quando o estádio da linha está na cidade do 2º clube e não na do 1º, salvo em campo neutro (a liguilla final, quase toda no Nacional) e nos clássicos de Santiago; nos 244 jogos do RC5-619, só esses 2
- **1970:** RC5-618 (02/01/2027): a final do título ("Final", chile70: Unión Española e Colo Colo empataram em 12 pontos na liguilla) entrou: Colo Colo 2-1 Unión Española, 27/01/1971, em Santiago (a RSSSF dá só "- 1-71"; o dia vem do ogol, jogo 7416012, e do solofutbol.cl, 1970_liguilla_final:84, iguais). Campeão e vice não mudam.
- **1970:** RC5-622 (02/01/2027): Deportes Temuco 2-3 Everton (Nacional, 11ª rodada) pelo solofutbol.cl; a RSSSF dá 0-3, e só o 2-3 fecha a tabela do Temuco (24:21) na página e na chilehist. Santiago Wanderers 2-1 Temuco (16ª rodada) fica o da RSSSF (o 1-1 do solofutbol não fecha o 6-6-6 do Temuco).
- **1970:** RC5-622 (02/01/2027): Nacional, Serie A: as duas tabelas da página (chile70:293 e :570) dão Audax Italiano 7-2-9 (18:21, 16 pontos) e a 1ª dá Universidad Católica 32 gols pró (a 2ª, 35); a chilehist (Sector A) dá Audax 6-4-8 e Universidad Católica 35-27, como os jogos da RSSSF e do solofutbol.cl (iguais em todos os 18 jogos do Audax): o erro é das tabelas da página, nenhum jogo muda. Serie B: Everton (33:21 nos jogos, 34:22 na página e na chilehist) e Magallanes (28:29 e 29:30) ainda não fecham; caberia um 2-2 no Magallanes 1-1 Everton de 26/08/1970 (4ª rodada), mas a RSSSF e o solofutbol dão 1-1: fica, sem prova.
- **1999:** o octogonal final ("Championship Playoff") somou aos clubes um quarto dos pontos e todos os gols da 1ª fase: a tabela publicada mostra esses gols acumulados. Vitórias, empates e derrotas fecham com os jogos

### Identidade dos clubes

Regras em `coleta/chi-1/clubes_chi.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes chilenos: cada grafia de cada fonte -> nome de exibição único no mundo.

Regras do guia internacional (docs/agentes-internacionais-COMECE-AQUI.md, seção 4):
- nome pelo qual o clube é conhecido no Brasil ("Colo Colo", "Universidad de Chile", "Universidad Católica", "Cobreloa");
- homônimo de clube do banco ou de outro pacote leva a cidade: "Everton de Viña del Mar" (o Everton inglês está no eng-1),
  "Rangers de Talca", "Naval de Talcahuano";
- o mesmo clube com outro nome é um só, com o nome atual; os nomes antigos ficam no nomes_fonte: Green Cross-Temuco
  (1965) -> Deportes Temuco (1985); o Green Cross de Santiago (1933-1964, campeão de 1945; o nome leva a cidade por causa do Green Cross
  de Manta, do Equador) fica à parte (D-25 a, decisão do
  Guilherme de 22/11/2026: a lista oficial dá o título ao Green Cross); Deportes Arica = San Marcos de Arica (D-25 b); Unión Calera -> Unión La
  Calera; Municipal Iquique -> Deportes Iquique; Provincial Curicó Unido -> Curicó Unido;
- fusões que criaram clube novo ficam separadas: Ferroviarios e Badminton (até 1949) e Ferrobádminton (1950);
- D-200 A (Guilherme, 23/12/2026; CHI2-021, CHI3-015): o Unión Santa Cruz (nome de 1983 a 1997) é o Deportes Santa Cruz,
  fundado em 1913 como Unión Comercio (Wikipédia es, "Club de Deportes Santa Cruz"; D-29 a 3): um clube só, com o nome atual.

A lista de tabelas finais (chilehist.html) põe os pontos de bônus entre parênteses no nome ("Colo Colo (2)"): saem antes da
regra. REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Copa Chile (e as copas de começo e de fim de ano dos anos 1930-1980, "Campeonato de Apertura" e "Campeonato de Clausura"), as liguillas pré-Libertadores e pré-Sudamericana e os jogos de promoção contra clubes da 2ª divisão.
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): coluna de bônus das tabelas de 1979-1983, 1988 e 1989, vice pela lista oficial, tabela publicada como classificação em 14 edições, desempates, liguillas pré-Libertadores fora, 2020 no ano certo, placares de 1990-1995, clubes (D-25 a e b) e artilheiros.
- Abertos fechados em 24/11: CH-006 (1984, 1969 e 1970: a ordem da fase final de pontos vem antes da soma do ano, D-02 A; 1946 e 1951 ficam com a tabela acumulada, como a chilehist), CH-014 (1986: adversários da última rodada), CH-017 (gol da ESPN sem lado; 'Gabriel 2Vargas'), CH-022 (grupos herdados; 5º lugar do Provincial de 1968), CH-023 (1969: datas do ogol da fase final fora dos outros jogos; par repetido sem data só casa com placar igual) e CH-028 (calendário do ogol de 1964, 1971, 1977 e 1982 completo: 918 jogos ganharam data).
- Em 23/12/2026: CH-007 (4 placares e 1 mando corrigidos com o La Nación), CH-013 (7 trocas e mais 5 correções de 1986-1990) e CH-028 em parte (17 datas novas; o resto sem fonte).
- Sem fonte: o ogol não tem jogos de 1952 a 1957 (calendários vazios na origem); 1986, Everton x Rangers com 2 gols a menos que a tabela da chilehist (explicado no relatório).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/chi-1.md`):

- RC5-624 (baixa) C mando de campo (estádio da cidade do visitante) — 1967: a linha do solofutbol (1967_partidos:379) diz que o jogo foi em Temuco; a regra nova só barra troca, e este jogo nunca teve o mando trocado (apontado pela própria coleta em 02/01) | SUGESTÃO: conferir com uma 3ª fonte (o

## 10. Arquivos e comandos

Código em `coleta/chi-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_espn.py` | Baixa o placar diário da ESPN (liga chi.1) de 2001 a 2025 para data/coleta/chi-1/espn/chi1_<ano>.json. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão chilena no ogol para data/coleta/chi-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão chilena para data/coleta/chi-1/rsssf/. |
| `campeoes_wiki.py` | Lista de campeões da Wikipédia em inglês (página "Chilean Primera División", seção "List of champions"), segunda fonte |
| `clubes_chi.py` | Identidade dos clubes chilenos: cada grafia de cada fonte -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão chilena (chi-1): uma por torneio que deu título de campeão chileno. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão chilena, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 1ª divisão chilena e grava o pacote em data/coleta/chi-1/pacote/ e o relatório em docs/coleta/chi-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/chi-1/rsssf/) com o leitor comum (rsssf_sul) e, |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol e com a ESPN. |
| `solofutbol.py` | CH-028 (02/01/2027): datas dos jogos de 1967, 1969 e 1970 pelo solofutbol.cl (cópia do Wayback Machine). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/chi-1/wikipedia/es_<ano>.txt), para os anos que a RSSSF não tem. |

- Fontes baixadas: `data/coleta/chi-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`, do ogol em `data/cache/ogol-chi-1/`.
- Pacote: `data/coleta/chi-1/pacote/`; relatório: `docs/coleta/chi-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/chi-1/baixar_espn.py
python coleta/chi-1/baixar_ogol.py
python coleta/chi-1/baixar_rsssf.py
python coleta/chi-1/importar.py
python coleta/chi-1/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py chi-1 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

