# Segunda Divisão Uruguaia (`uru-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/uru-2/pacote/`, do código `coleta/uru-2/` e do relatório `docs/coleta/uru-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 119, de 1903 a 2025; 67 sem jogos.
- **Jogos:** 6108 (6064 com placar); **gols:** 15608; **gols com autor:** 7607 (49%); **cartões:** 0.
- **Clubes:** 69; **artilheiros:** 17 edições com artilheiro (21 linhas, com empates).
- **Classificação final:** 57 edições; **tabelas publicadas guardadas para conferência:** 798 linhas.
- **No banco:** ainda não; **último commit do pacote:** e71b7f4e.
- **Observação da competição:** 2ª divisão uruguaia de 1903 a 2025, com o torneio de cada época: Segunda División (1903-1914, com times reservas), Divisional Intermedia (1915-1931 e 1936-1941), Primera División da Liga Uruguaya de Football Amateur (1932-1934) e Primera "B" / Segunda División Profesional (1942 em diante). Antes de 1942 só o campeão; de 1942 em diante, jogos de 1942-1956, 1960, 1965, 1969, 1970, 1983-1998, 2005, 2006 e 2009/10-2025; os outros anos com o campeão (e a tabela, quando há).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão uruguaia (uru-2): a 2ª divisão de cada época, de 1903 a 2025 (escopo A, ok do Guilherme em 02/12/2026).

- Segunda División (1903-1914): reservas dos clubes da 1ª misturados com primeiros times; 1904 sem torneio (guerra civil).
- Divisional Intermedia (1915-1931): 1925 não terminou, 1926 não foi jogada (Laudo Serrato), 1930 sem torneio.
- Liga Uruguaya de Football Amateur (1932-1934): com o profissionalismo, os clubes da Intermedia jogaram a Primera División
  da liga amadora, o 2º nível de fato (a Intermedia da liga amadora era o 3º); 1935 sem torneio.
- Divisional Intermedia (1936-1941), de novo ligada à 1ª (repescagem contra o último da 1ª de 1937 a 1940).
- Primera "B" / Segunda División Profesional (1942-2025): uma edição por título da lista da RSSSF (uru2champ.html), mais
  1948 (abandonado, sem campeão) e o torneio de transição de 2016. Calendário europeu de 2006/07 a 2015/16 (a lista da RSSSF
  põe o ano do fim: 2010 = 2009/10); 2006 foi o "Torneo Especial" do 1º semestre.

Antes de 1942 só há o campeão (listas da Wikipédia em espanhol): as edições entram sem jogos.
Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da uru-1
  (data/coleta/uru-1/rsssf/, só leitura): 1942-1956, 1965, 1969, 1983-1998 e 2009/10-2025;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/uru-2/wikipedia/es_<chave>.txt): base de 1960, 1970, 2005 e
  2006; nas edições com trechos, só as tabelas (conferência) e as fases de wiki_fases;
- tabelas: trechos da RSSSF lidos só pelas tabelas (1957-1959).
```

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/uru-1/rsssf/`): base de jogos de 1942-1956, 1965, 1969, 1983-1998 e 2009/10-2025, com fases, rodadas, datas e autores dos gols; tabelas publicadas (conferência). Wikipédia em espanhol (`data/coleta/uru-2/wikipedia/`): jogos de 1960, 1970, 2005 e 2006, tabelas de classificação, segunda fonte do campeão e as listas de campeões de antes de 1942. A liga `uru.2` da ESPN não tem jogos; o ogol só tem a 1ª divisão.

**Clubes:** a identidade segue a uru-1, a uru-copa e o artigo da Wikipédia em espanhol linkado nas páginas: o "Huracán" de 2010-11 a 2016 é o Huracán de Paso de la Arena (não o Huracán Buceo); "Platense Wanderers" é o Platense; o Artigas de 2025 é o de Montevideo (mando levado ao departamento de Artigas). Os segundos times da Segunda División de 1903-1914 ("C.U.R.C.C. (II)", "Nacional (II)") entram como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). As linhas de ida e volta ("A - B  3-0  1-1") dão dois jogos: o 2º placar está escrito do lado do clube da esquerda. A promoção contra a 1ª divisão e os desempates começam por "Desempate" e não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 39.
- **Edições com alguma tabela divergente** (13; motivo no relatório, na edição): 1943, 1945, 1960, 1970, 1984, 1986, 1992, 1995, 2011/12, 2012/13, 2015/16, 2017, 2018.
- **Edições sem tabela para conferir** (67): 1903, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1927, 1928, 1929, 1931, 1932 Liga Amateur, 1933 Liga Amateur, 1934 Liga Amateur, 1936, 1937, 1938, 1939, 1940, 1941, 1957, 1958, 1959, 1961, 1962, 1963, 1964, 1966, 1967, 1968, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2006/07, 2007/08, 2008/09.
- **Edições com menos jogos que o esperado:** 1945 (55 de 56).
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 2018 (184 de 182), 2019 (139 de 138).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1910s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1930s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 10 | 425 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 479 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 246 | 0% | 0% | 34% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 78 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 656 | 0% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 1240 | 24% | 0% | 100% | 0% | 0% | 0% | 16% | 0.0 |
| 2000s | 11 | 140 | 100% | 0% | 100% | 0% | 0% | 0% | 93% | 0.0 |
| 2010s | 10 | 1702 | 100% | 0% | 100% | 0% | 0% | 0% | 99% | 0.0 |
| 2020s | 6 | 1142 | 100% | 0% | 100% | 0% | 0% | 0% | 100% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1903 a 1941: 0 clubes
- 1942 a 1960: 8 clubes
- 1961 a 1964: 0 clubes
- 1965: 10 clubes
- 1966 a 1968: 0 clubes
- 1969 a 1970: 9 clubes
- 1971 a 1982: 0 clubes
- 1983 a 1991: 10 clubes
- 1992 a 1994: 12 clubes
- 1995: 13 clubes
- 1996: 12 clubes
- 1997: 13 clubes
- 1998: 14 clubes
- 1999 a 2004: 0 clubes
- 2005: 15 clubes
- 2006: 11 clubes
- 2006/07 a 2008/09: 0 clubes
- 2009/10 a 2010/11: 12 clubes
- 2011/12: 13 clubes
- 2012/13 a 2013/14: 14 clubes
- 2014/15 a 2015/16: 15 clubes
- 2016: 13 clubes
- 2017: 15 clubes
- 2018: 14 clubes
- 2019 a 2022: 12 clubes
- 2023 a 2025: 14 clubes

**Pontos por vitória:**

- 1903 a 1994: 2
- 1995 a 2025: 3

**Nome oficial:**

- 1903 a 1914: Segunda División <ano>
- 1915 a 1931: Divisional Intermedia <ano>
- 1932 Liga Amateur a 1934 Liga Amateur: Liga Uruguaya de Football Amateur <ano> – Primera División
- 1936 a 1941: Divisional Intermedia <ano>
- 1942 a 1995: Primera División "B" <ano>
- 1996 a 2005: Segunda División Profesional <ano>
- 2006: Segunda División Profesional <ano> – Torneo Especial
- 2006/07 a 2015/16: Segunda División Profesional <ano>
- 2016: Segunda División Profesional <ano> – Torneo de Transición
- 2017 a 2025: Segunda División Profesional <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1903 a 1941: sem jogos (só a tabela final)
- 1942: pontos corridos
- 1943: pontos corridos + desempate
- 1944 a 1952: pontos corridos
- 1953: pontos corridos + desempate
- 1954 a 1956: pontos corridos
- 1957 a 1959: sem jogos (só a tabela final)
- 1960: pontos corridos
- 1961 a 1964: sem jogos (só a tabela final)
- 1965: pontos corridos
- 1966 a 1968: sem jogos (só a tabela final)
- 1969: pontos corridos
- 1970: pontos corridos + desempate
- 1971 a 1982: sem jogos (só a tabela final)
- 1983 a 1984: pontos corridos
- 1985 a 1987: pontos corridos + desempate
- 1988 a 1990: pontos corridos
- 1991: pontos corridos + desempate
- 1992 a 1993: pontos corridos
- 1994: pontos corridos + desempate
- 1995: pontos corridos
- 1996 a 1998: pontos corridos + desempate
- 1999 a 2008/09: sem jogos (só a tabela final)
- 2009/10: pontos corridos + mata-mata + desempate
- 2010/11 a 2011/12: pontos corridos + mata-mata
- 2012/13: pontos corridos + mata-mata + desempate
- 2013/14 a 2014/15: pontos corridos + mata-mata
- 2015/16: 2 grupos + pontos corridos + desempate
- 2016: pontos corridos
- 2017: pontos corridos + mata-mata
- 2018: pontos corridos
- 2019 a 2021: pontos corridos + mata-mata
- 2022 a 2023: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2024: pontos corridos + mata-mata + pontos corridos + mata-mata + desempate
- 2025: pontos corridos + mata-mata + pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1943: Primeira fase (liga); Desempate do acesso (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1953: Primeira fase (liga); Desempate do acesso (mata_mata, jogo_unico)
- 1970: Primeira fase (liga); Desempate do acesso (mata_mata, jogo_unico)
- 1985: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1986: Primeira fase (liga); Fase final (liga); Desempate da vaga (mata_mata, jogo_unico)
- 1987: Primeira fase (liga); Fase final (liga); Desempate da vaga (mata_mata, jogo_unico)
- 1988: Primeira fase (liga); Fase final (liga)
- 1989: Primeira fase (liga); Fase final (liga)
- 1990: Primeira fase (liga); Fase final (liga)
- 1991: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1992: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1994: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)
- 1996: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 1997: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)
- 1998: Apertura (liga); Clausura (liga); Fase final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2009/10: Apertura (liga); Clausura (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate do acesso (mata_mata, ida_volta)
- 2010/11: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011/12: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012/13: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate do 2º lugar (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta)
- 2013/14: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2014/15: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2015/16: Primeira fase (grupos, 2 grupos); Segunda fase (liga); Desempate da vaga (mata_mata, jogo_unico)
- 2017: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2020: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2022: Competencia (liga); Competencia: Final (mata_mata, jogo_unico); Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023: Competencia (liga); Competencia: Final (mata_mata, jogo_unico); Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024: Competencia (liga); Competencia: Final (mata_mata, jogo_unico); Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate do 2º lugar (mata_mata, ida_volta)
- 2025: Competencia (liga); Competencia: Final (mata_mata, jogo_unico); Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 33 edições
- RSSSF: 22 edições
- Wikipédia: 2 edições

**Observações das edições:**

- 1903: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1905: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1906: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1907: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1908: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1909: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914); o campeão é o segundo time (reservas) de um clube da 1ª
- 1910: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914); o campeão é o segundo time (reservas) de um clube da 1ª
- 1911: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1912: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1913: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1914: só o campeão (lista de campeões da Wikipédia em espanhol: Segunda División de Uruguay 1903-1914)
- 1915: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1916: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1917: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1918: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1919: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1920: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1921: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1922: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1923: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1924: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1927: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1928: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1929: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1931: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia); o Colón não subiu (1932: profissionalismo)
- 1932 Liga Amateur: só o campeão (lista de campeões da Wikipédia em espanhol: Liga Uruguaya de Football Amateur); com a 1ª divisão profissional (1932), os clubes da Intermedia jogaram a Primera División da liga amadora, o 2º nível de fato
- 1933 Liga Amateur: só o campeão (lista de campeões da Wikipédia em espanhol: Liga Uruguaya de Football Amateur); com a 1ª divisão profissional (1932), os clubes da Intermedia jogaram a Primera División da liga amadora, o 2º nível de fato
- 1934 Liga Amateur: só o campeão (lista de campeões da Wikipédia em espanhol: Liga Uruguaya de Football Amateur); com a 1ª divisão profissional (1932), os clubes da Intermedia jogaram a Primera División da liga amadora, o 2º nível de fato
- 1936: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia); não houve acesso
- 1937: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia)
- 1938: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia); o campeão perdeu a repescagem e não subiu
- 1939: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia); o campeão perdeu a repescagem e não subiu
- 1940: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia); o campeão perdeu a repescagem e não subiu
- 1941: só o campeão (lista de campeões da Wikipédia em espanhol: Divisional Intermedia); não houve acesso
- 1948: campeonato abandonado (greve dos jogadores); sem campeão
- 1961: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1962: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1963: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1964: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1966: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1967: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1968: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1971: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1972: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1973: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1974: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1975: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1976: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1977: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1978: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1979: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1980: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1981: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1982: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 1999: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2000: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2001: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2002: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2003: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2004: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2005: só as tabelas (Apertura, Clausura e anual) da Wikipédia em espanhol: nenhuma fonte tem os jogos
- 2006: torneio especial do 1º semestre, de transição para o calendário europeu; só a tabela (Wikipédia em espanhol): nenhuma fonte tem os jogos
- 2006/07: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2007/08: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2008/09: só o campeão (nem a RSSSF nem a Wikipédia têm os jogos ou a tabela)
- 2016: torneio de transição de volta ao calendário anual
- 2020: temporada esticada até 2021 pela pandemia

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Liverpool de Montevideo: 8
- Racing de Montevideo: 8
- Sud América: 7
- Fénix: 7
- Bella Vista: 6
- River Plate de Montevideo: 6
- Central Español: 5
- Rampla Juniors: 5
- Colón de Montevideo: 5
- Progreso: 5
- Cerro: 4
- Montevideo Wanderers: 4
- Rentistas: 4
- El Tanque Sisley: 4
- River Plate FC: 3
- Defensor Sporting: 3
- Danubio: 3
- Misiones: 2
- Miramar: 2
- Huracán Buceo: 2
- Miramar Misiones: 2
- Cerrito: 2
- Montevideo City Torque: 2
- Albion de Montevideo: 2
- Bristol: 1
- Peñarol (reservas): 1
- Nacional (reservas): 1
- Universal de Montevideo: 1
- Reformers: 1
- Independencia: 1
- Dublin: 1
- Charley: 1
- Belgrano de Montevideo: 1
- Lito: 1
- Capurro: 1
- Basáñez: 1
- Juventud de Las Piedras: 1
- Villa Española: 1
- Tacuarembó: 1
- Cerro Largo: 1
- Plaza Colonia: 1
- Sem campeão: 1948

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1903 | River Plate FC | — |
| 1905 | River Plate FC | — |
| 1906 | River Plate FC | — |
| 1907 | Bristol | — |
| 1908 | Central Español | — |
| 1909 | Peñarol (reservas) | — |
| 1910 | Nacional (reservas) | — |
| 1911 | Universal de Montevideo | — |
| 1912 | Reformers | — |
| 1913 | Independencia | — |
| 1914 | Defensor Sporting | Bristol |
| 1915 | Dublin | — |
| 1916 | Charley | — |
| 1917 | Misiones | — |
| 1918 | Belgrano de Montevideo | — |
| 1919 | Liverpool de Montevideo | Misiones |
| 1920 | Lito | — |
| 1921 | Rampla Juniors | — |
| 1922 | Bella Vista | Fénix |
| 1923 | Racing de Montevideo | — |
| 1924 | Capurro | — |
| 1927 | Colón de Montevideo | — |
| 1928 | Central Español | — |
| 1929 | Racing de Montevideo | — |
| 1931 | Colón de Montevideo | — |
| 1932 Liga Amateur | Misiones | — |
| 1933 Liga Amateur | Colón de Montevideo | Progreso |
| 1934 Liga Amateur | Liverpool de Montevideo | — |
| 1936 | Liverpool de Montevideo | Colón de Montevideo |
| 1937 | Liverpool de Montevideo | Cerro |
| 1938 | Progreso | — |
| 1939 | Progreso | Cerro |
| 1940 | Cerro | — |
| 1941 | Cerro | — |
| 1942 | Miramar | Progreso |
| 1943 | River Plate de Montevideo | Cerro |
| 1944 | Rampla Juniors | Cerro |
| 1945 | Progreso | Racing de Montevideo |
| 1946 | Cerro | Racing de Montevideo |
| 1947 | Danubio | Bella Vista |
| 1948 | — | — |
| 1949 | Bella Vista | Racing de Montevideo |
| 1950 | Defensor Sporting | Sud América |
| 1951 | Sud América | Fénix |
| 1952 | Montevideo Wanderers | Bella Vista |
| 1953 | Miramar | Progreso |
| 1954 | Sud América | Central Español |
| 1955 | Racing de Montevideo | Fénix |
| 1956 | Fénix | Central Español |
| 1957 | Sud América | Central Español |
| 1958 | Racing de Montevideo | Progreso |
| 1959 | Fénix | Colón de Montevideo |
| 1960 | Danubio | Central Español |
| 1961 | Central Español | Sud América |
| 1962 | Montevideo Wanderers | Sud América |
| 1963 | Sud América | Colón de Montevideo |
| 1964 | Colón de Montevideo | Liverpool de Montevideo |
| 1965 | Defensor Sporting | La Luz |
| 1966 | Liverpool de Montevideo | River Plate de Montevideo |
| 1967 | River Plate de Montevideo | La Luz |
| 1968 | Bella Vista | Huracán Buceo |
| 1969 | Huracán Buceo | Central Español |
| 1970 | Danubio | Central Español |
| 1971 | Rentistas | Fénix |
| 1972 | Montevideo Wanderers | Fénix |
| 1973 | Fénix | Rampla Juniors |
| 1974 | Racing de Montevideo | Colón de Montevideo |
| 1975 | Sud América | El Tanque Sisley |
| 1976 | Bella Vista | Rampla Juniors |
| 1977 | Fénix | Rampla Juniors |
| 1978 | River Plate de Montevideo | La Luz |
| 1979 | Progreso | Miramar |
| 1980 | Rampla Juniors | Racing de Montevideo |
| 1981 | El Tanque Sisley | Racing de Montevideo |
| 1982 | Colón de Montevideo | Fénix |
| 1983 | Central Español | Racing de Montevideo |
| 1984 | River Plate de Montevideo | Huracán de Paso de la Arena |
| 1985 | Fénix | Liverpool de Montevideo |
| 1986 | Miramar Misiones | Sud América |
| 1987 | Liverpool de Montevideo | Racing de Montevideo |
| 1988 | Rentistas | Racing de Montevideo |
| 1989 | Racing de Montevideo | Cerrito |
| 1990 | El Tanque Sisley | Sud América |
| 1991 | River Plate de Montevideo | Huracán de Paso de la Arena |
| 1992 | Rampla Juniors | Huracán Buceo |
| 1993 | Basáñez | Central Español |
| 1994 | Sud América | Racing de Montevideo |
| 1995 | Huracán Buceo | Racing de Montevideo |
| 1996 | Rentistas | Racing de Montevideo |
| 1997 | Bella Vista | Villa Española |
| 1998 | Cerro | Progreso |
| 1999 | Juventud de Las Piedras | Villa Española |
| 2000 | Montevideo Wanderers | Central Español |
| 2001 | Villa Española | Progreso |
| 2002 | Liverpool de Montevideo | Miramar Misiones |
| 2003 | Cerrito | Rentistas |
| 2004 | River Plate de Montevideo | Rampla Juniors |
| 2005 | Bella Vista | Central Español |
| 2006 | Progreso | Juventud de Las Piedras |
| 2006/07 | Fénix | Cerro |
| 2007/08 | Racing de Montevideo | Cerro Largo |
| 2008/09 | Fénix | Cerrito |
| 2009/10 | El Tanque Sisley | Bella Vista |
| 2010/11 | Rentistas | Cerrito |
| 2011/12 | Central Español | Juventud de Las Piedras |
| 2012/13 | Sud América | Rentistas |
| 2013/14 | Tacuarembó | Atenas de San Carlos |
| 2014/15 | Liverpool de Montevideo | Plaza Colonia |
| 2015/16 | Rampla Juniors | Villa Española |
| 2016 | El Tanque Sisley | Atenas de San Carlos |
| 2017 | Montevideo City Torque | Atenas de San Carlos |
| 2018 | Cerro Largo | Juventud de Las Piedras |
| 2019 | Montevideo City Torque | Deportivo Maldonado |
| 2020 | Cerrito | Villa Española |
| 2021 | Albion de Montevideo | Danubio |
| 2022 | Racing de Montevideo | La Luz |
| 2023 | Miramar Misiones | Progreso |
| 2024 | Plaza Colonia | Montevideo City Torque |
| 2025 | Albion de Montevideo | Central Español |

**Rebaixados marcados na classificação:** 38 em 33 edições (só onde a tabela publicada marca a queda); quem mais caiu: Uruguay Montevideo (3), Cerrito (3), Misiones (2), Fénix (2), Mar de Fondo (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1947: Sud América -6
- 1996: Miramar Misiones +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/uru-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Divergências entre fontes já explicadas (`EXPLICACOES`, 11)

- **1943:** Progreso e Fénix: diferença de 1 gol num jogo entre os dois clubes: placar da página x tabela da página (a RSSSF não diz qual vale).
- **1945:** A página da RSSSF traz 55 dos 56 jogos (falta um do Progreso; o Bella Vista e o San Carlos também ficam com um a menos). A Wikipédia em espanhol não tem os jogos de 1945.
- **1960:** Central Español x Canillitas: a tabela da Wikipédia dá a vitória ao Canillitas num jogo que os resultados da própria página dão ao Central Español (única fonte com os jogos).
- **1970:** A tabela da Wikipédia não bate com os resultados da própria página em 4 linhas (Danubio, Colón: gols; Progreso e Rentistas: um jogo trocado entre os dois); única fonte com os jogos.
- **1984:** River Plate e Racing: diferença de 1 gol num jogo entre os dois clubes: placar da página x tabela da página (a RSSSF não diz qual vale).
- **1986:** Villa Teresa: a tabela da fase final conta 21 jogos e os jogos lidos dão 22 (o desempate pelo 4º lugar, "Fourth Place Playoff", entra como fase de desempate).
- **1992:** Rampla Juniors e Villa Teresa: diferença de 1 gol num jogo entre os dois clubes: placar da página x tabela da página (a RSSSF não diz qual vale).
- **1995:** Rentistas x Platense: a tabela da página conta uma vitória do Rentistas que os jogos lidos dão como empate (provável jogo decidido fora de campo sem nota na página).
- **2011/12:** Progreso x Miramar Misiones: a página traz 23 jogos de cada um e a tabela 24 (falta um jogo entre os dois na página; pela tabela, vitória do Miramar por 5-0).
- **2012/13:** Rampla Juniors: na tabela da Wikipédia, diferença de 1 gol num jogo entre os dois clubes: placar da página x tabela da página (a RSSSF não diz qual vale); a tabela da RSSSF fecha.
- **2015/16:** Segunda fase: a tabela da página (uru2016:1003) dá 20-21 jogos ao Rampla Juniors e ao Cerro Largo e os jogos lidos 22-23 (o "Playoff First Place Serie B" e o "First Phase Playoff" entram como desempate); Deportivo Maldonado: 1 gol na tabela da Wikipédia.

### Identidade dos clubes

Regras em `coleta/uru-2/clubes_uru2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão uruguaia (uru-2): as regras daqui vêm antes das da Copa AUF Uruguay (coleta/uru-copa/clubes_copa.py)
e da 1ª divisão (coleta/uru-1/clubes_uru.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de
anos.

Times reservas de clubes da 1ª (a Segunda División de 1903-1914 os tinha: "C.U.R.C.C. (II)", "Nacional (II)") entram como
clube à parte, "<clube> (reservas)", como na 2ª divisão argentina.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Uruguai)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (67):** antes de 1942 todas (só o campeão, pelas listas da Wikipédia em espanhol); de 1942 em diante, 1957-1959 (só a tabela), 1961-1964, 1966-1968, 1971-1982, 1999-2004 e 2006/07-2008/09 (só o campeão: nem a RSSSF nem a Wikipédia têm os jogos ou a tabela).
- **Fora do pacote:** a 3ª divisão (Intermedia de 1942 em diante, Primera "C", Divisional Extra, Liga Metropolitana Amateur), os torneios da OFI e os playoffs contra a 3ª divisão.
- **Edições sem jogos** (67): 1903, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1927, 1928, 1929, 1931, 1932 Liga Amateur, 1933 Liga Amateur, 1934 Liga Amateur, 1936, 1937, 1938, 1939, 1940, 1941, 1957, 1958, 1959, 1961, 1962, 1963, 1964, 1966, 1967, 1968, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2006/07, 2007/08, 2008/09.
- **Décadas com menos da metade dos gols com autor:** 1940s, 1950s, 1960s, 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 02/12/2026 (fase 3 do plano único, 2ª divisão do Uruguai, 4º no ranking FIFA da CONMEBOL; escopo A: a 2ª divisão de cada época). Ainda não está no banco.
- Antes de 1942 só o campeão (listas da Wikipédia em espanhol: Segunda División 1903-1914, Divisional Intermedia, Liga Amateur 1932-1934). Em 1932-1934 o 2º nível de fato foi a Primera División da Liga Uruguaya de Football Amateur (com o profissionalismo, os clubes da Intermedia jogaram a liga amadora); a Intermedia da FUF (1923-1925) não tem lista.
- Sem jogos de 1942 em diante: 1957-1959, 2005 e 2006 (só tabelas), 1961-1964, 1966-1968, 1971-1982, 1999-2004 e 2006/07-2008/09 (só o campeão). Fonte que resolveria: jornais da época (El País, El Día).
- Identidade: o Huracán de 1993 e de 2010-11 a 2016 é o de Paso de la Arena (a RSSSF e os links da Wikipédia), não o Huracán Buceo; o Artigas de 2025 é o de Montevideo (mando no departamento de Artigas).
- A liga uru.2 da ESPN não tem jogos; o ogol só tem a 1ª divisão.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/uru-2.md`):

- URU2-001 (alta) A vice / B classificação — 2009/10, 2010/11, 2011/12, 2012/13, 2013/14, 2014/15, 2015/16, 2017, 2019, 2020, 2021, 2022, 2023, 2024, 2025: Wikipédia es: ficha de cada temporada ('segundo') e lista 'Títulos de Liga por año' dão o 2º da tabela/2º acesso: 2009/10 Bella Vista, 2010/11 Cerrito, 2011/12 Juventud, 2012/13 Rentistas, 2013/14 Atenas, 2014/15 Plaza C
- URU2-002 (baixa) A vices que faltam — 1961-1964, 1966-1968, 1971-1982, 1999-2004, 2006/07-2008/09: A lista 'Títulos de Liga por año' da Wikipédia es tem o vice (ex.: 1961 Sud América, 1971 Fénix, 1999 Villa Española). | SUGESTÃO: preencher pela lista es (2ª fonte: RSSSF anual quando houver); fonte: https://es.wikipedi
- URU2-003 (baixa) C datas — 2022; 2023: RSSSF uru2022 '[Apr 24, Estadio Centenario]' e uru2023 '[Apr 29, Estadio Parque Viera]': a data com o estádio entre colchetes não é lida e fica a anterior. | SUGESTÃO: aceitar '[Mmm d, <texto>]' como data no leitor (e co
- URU2-004 (baixa) C jogo suspenso — 2018: RSSSF uru2018: suspenso por campo alagado, os 51' restantes em 6/out. | SUGESTÃO: data 2018-10-06 no 2º registro e texto na observação; fonte: https://www.rsssf.org/tablesu/uru2018.html ; mexer em: coleta/uru-2/explicaco
- URU2-005 (media) C placares e datas (amostra) — 1943, 1947, 1950, 1953, 1955, 1993, 2014/15, 2019, 2022, 2024: Wikipédia es x RSSSF (base). | SUGESTÃO: conferir as 3 numa 3ª fonte (AUF, Ovación) antes de mexer; mexer em: coleta/uru-2/explicacoes.py, só com prova

## 10. Arquivos e comandos

Código em `coleta/uru-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas da 2ª divisão uruguaia para data/coleta/uru-2/wikipedia/: |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da uru-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_uru2.py` | Clubes da 2ª divisão uruguaia (uru-2): as regras daqui vêm antes das da Copa AUF Uruguay (coleta/uru-copa/clubes_copa.py) |
| `conferir.py` | Conferência de cada edição da uru-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão uruguaia (uru-2): a 2ª divisão de cada época, de 1903 a 2025 (escopo A, ok do Guilherme em 02/12/2026). |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão uruguaia (uru-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão uruguaia e grava o pacote em data/coleta/uru-2/pacote/ e o relatório em docs/coleta/uru-2.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da uru-2: trechos da seção da 2ª divisão das páginas anuais da RSSSF (data/coleta/uru-1/rsssf/, |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da col-2 (data/coleta/col-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/col-2/wikipedia/es_<chave>.txt): cópia do leitor da col-1 com as fases da |

- Fontes baixadas: `data/coleta/uru-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/uru-2/pacote/`; relatório: `docs/coleta/uru-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/uru-2/baixar_wikipedia.py
python coleta/uru-2/importar.py
python coleta/uru-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py uru-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

