# Terceira Divisão Uruguaia (`uru-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/uru-3/pacote/`, do código `coleta/uru-3/` e do relatório `docs/coleta/uru-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 111, de 1913 a 2026; 82 sem jogos.
- **Jogos:** 2846 (2796 com placar); **gols:** 8119; **gols com autor:** 7278 (90%); **cartões:** 0.
- **Clubes:** 73; **artilheiros:** 12 edições com artilheiro (12 linhas, com empates).
- **Classificação final:** 31 edições; **tabelas publicadas guardadas para conferência:** 693 linhas.
- **No banco:** sim; **último commit do pacote:** 9b13dd49c.
- **Observação da competição:** 3º nível uruguaio de 1913 a 2026, com o torneio de cada época: División Extra (1913-1941), Divisional Intermedia (1942-1971) e Segunda División Amateur e sucessoras (1972 em diante: Primera C, Liga Metropolitana Amateur, Segunda Divisional B Amateur, Primera Divisional Amateur, Tercera Divisional). Uma edição por título das listas da RSSSF. Jogos de 1996 em diante; antes, só o campeão (1994 com as tabelas). Os torneios do interior (OFI) ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível uruguaio (uru-3): o 3º nível de cada época, de 1913 a 2026 (escopo A, ok do Guilherme em 16/12/2026),
uma edição por título das listas da RSSSF (na pasta data/coleta/uru-3/rsssf/):

- División Extra (1913-1941; uruexchamp.html): o 3º nível até 1941 (depois, o 4º). 1925 e 1929 sem torneio.
- Divisional Intermedia (1942-1971; uru3champ.html), abaixo da Primera "B". 1948 não terminou (greve).
- Segunda División Amateur e sucessoras (1972-2026; uru3champ.html): Primera C, Liga Metropolitana Amateur, Segunda
  Divisional (B) Amateur, Primera Divisional Amateur (2021) e Tercera Divisional (2022 em diante). Calendário europeu de
  2007/08 a 2015/16: a lista põe o ano do fim (2010 = 2009/10); 2007 é a temporada 2007/08.
Ficam de fora os campeonatos do interior (OFI, amadores, outra organização) e a Divisional D e as Extras de 1942 em diante
(4º nível). Antes de 1994 só há o campeão; 1994 só com as tabelas.

Fontes dos jogos por edição: trechos [(página da RSSSF, linha inicial, linha final)]: as páginas do 3º nível de 1999 a
2008/09 (uru3-*, nesta coleta) e a seção do 3º nível das páginas anuais da uru-1 (data/coleta/uru-1/rsssf/, só leitura) em
1996-1998 e de 2009/10 em diante; tabelas: trechos lidos só pelas tabelas (1994).
```

**Fontes:** RSSSF: as páginas do 3º nível de 1999 a 2008/09 (`data/coleta/uru-3/rsssf/uru3-*`) e a seção do 3º nível das páginas anuais em `data/coleta/uru-1/rsssf/` (1994, 1996-1998 e 2009/10 em diante): jogos, fases, rodadas, datas e autores dos gols; tabelas publicadas (conferência). As listas de campeões dão o campeão.

**Clubes:** a identidade segue a uru-2, a uru-copa e a uru-1 (`coleta/uru-3/clubes_uru3.py` encadeia o da uru-2). "Huracán" de 1954 em diante é o Huracán de Paso de la Arena (o Huracán Buceo vem como "Huracán Buceo" ou "CSyD Huracán"); "Italiano" de 1990 em diante é o Deportivo Italiano (o Sportivo Italiano, campeão de 1985, vem como "C.S. Italiano").

**Regras:** o placar é o da RSSSF. A promoção contra a 2ª divisão e os desempates começam por "Desempate" e não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (10; motivo no relatório, na edição): 1996, 1997, 1998, 2000, 2004, 2006, 2009/10, 2010/11, 2013/14, 2014/15.
- **Edições sem tabela para conferir** (82): 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1926, 1927, 1928, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 2011/12.
- **Edições com menos jogos que o esperado:** 1996 (32 de 40).
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1930s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 204 | 84% | 0% | 96% | 0% | 0% | 0% | 56% | 0.0 |
| 2000s | 10 | 629 | 99% | 0% | 98% | 0% | 0% | 0% | 88% | 0.0 |
| 2010s | 9 | 870 | 100% | 0% | 99% | 0% | 0% | 0% | 89% | 0.0 |
| 2020s | 7 | 1143 | 100% | 0% | 98% | 0% | 0% | 0% | 99% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1913 a 1993: 0 clubes
- 1994: 10 clubes
- 1995: 0 clubes
- 1996: 9 clubes
- 1997: 10 clubes
- 1998: 8 clubes
- 1999 a 2000: 11 clubes
- 2001: 9 clubes
- 2002: 8 clubes
- 2003 a 2004: 7 clubes
- 2005: 8 clubes
- 2006 a 2007: 7 clubes
- 2008/09: 12 clubes
- 2009/10 a 2010/11: 13 clubes
- 2011/12: 14 clubes
- 2012/13: 4 clubes
- 2013/14: 11 clubes
- 2014/15: 12 clubes
- 2015/16: 13 clubes
- 2017: 15 clubes
- 2018: 16 clubes
- 2019: 17 clubes
- 2020: 18 clubes
- 2021: 21 clubes
- 2022: 23 clubes
- 2023: 24 clubes
- 2024: 26 clubes
- 2025: 27 clubes
- 2026: 29 clubes

**Pontos por vitória:**

- 1913 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1913 a 1931: División Extra <ano>
- 1932 a 1935: Divisional Intermedia (Liga Amateur) <ano>
- 1936 a 1941: División Extra <ano>
- 1942 a 1971: Divisional Intermedia <ano>
- 1972 a 1993: Segunda División Amateur <ano>
- 1994 a 1995: Primera C <ano>
- 1996: División de Aficionados <ano>
- 1997 a 2007: Liga Metropolitana Amateur <ano>
- 2008/09: Segunda Divisional B Amateur <ano>
- 2009/10 a 2010/11: Segunda Divisional Amateur <ano>
- 2011/12 a 2020: Segunda División B Amateur <ano>
- 2021: Primera Divisional Amateur <ano>
- 2022 a 2026: Tercera Divisional <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1913 a 1995: sem jogos (só a tabela final)
- 1996 a 1997: pontos corridos
- 1998: pontos corridos + mata-mata + desempate
- 1999: pontos corridos + mata-mata
- 2000: pontos corridos
- 2001: pontos corridos + mata-mata
- 2002: pontos corridos + desempate
- 2003: pontos corridos
- 2004: pontos corridos + mata-mata + desempate
- 2005: pontos corridos
- 2006: pontos corridos + desempate
- 2007: pontos corridos
- 2008/09: pontos corridos + desempate
- 2009/10 a 2010/11: pontos corridos + mata-mata
- 2011/12: sem jogos (só a tabela final)
- 2012/13: pontos corridos
- 2013/14: pontos corridos + mata-mata
- 2014/15: pontos corridos + desempate
- 2015/16: pontos corridos
- 2017: pontos corridos + 2 grupos
- 2018: pontos corridos + mata-mata + desempate
- 2019: pontos corridos + mata-mata
- 2020: 2 grupos + mata-mata
- 2021: 2 grupos + pontos corridos + desempate
- 2022: 2 grupos + pontos corridos
- 2023: 4 grupos + pontos corridos
- 2024: 5 grupos + mata-mata + 2 grupos + mata-mata + desempate
- 2025: 3 grupos + mata-mata + 2 grupos + mata-mata
- 2026: 3 grupos + mata-mata + pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1996: Primeira fase (liga); Segunda fase (liga)
- 1997: Primeira fase (liga); Fase final (liga)
- 1998: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 1999: Primeira fase (liga); Segunda fase (liga); Final (mata_mata, ida_volta)
- 2000: Primeira fase (liga); Segunda fase (liga)
- 2001: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2002: Primeira fase (liga); Segunda fase (liga); Desempate do título (mata_mata, jogo_unico)
- 2004: Apertura (liga); Clausura (liga); Final (mata_mata, jogo_unico); Desempate da vaga (mata_mata, jogo_unico)
- 2005: Primeira fase (liga); Segunda fase (liga)
- 2006: Apertura (liga); Clausura (liga); Desempate do título (mata_mata, jogo_unico)
- 2007: Apertura (liga); Clausura (liga)
- 2008/09: Primeira fase (liga); Clausura (liga); Desempate do título (mata_mata, jogo_unico)
- 2009/10: Primeira fase (liga); Clausura (liga); Final (mata_mata, jogo_unico)
- 2010/11: Apertura (liga); Clausura (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013/14: Apertura (liga); Fase final (liga); Semifinal (mata_mata, ida_volta)
- 2014/15: Apertura (liga); Fase final (liga); Desempate da vaga (mata_mata, jogo_unico)
- 2015/16: Apertura (liga); Fase final (liga)
- 2017: Apertura (liga); Clausura (grupos, 2 grupos)
- 2018: Apertura (liga); Clausura (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta); Desempate da vaga (mata_mata, jogo_unico)
- 2019: Apertura (liga); Clausura (liga); Semifinal (mata_mata, ida_volta)
- 2020: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Primeira fase (grupos, 2 grupos); Segunda fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 2022: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 2023: Primeira fase (grupos, 4 grupos); Segunda fase (liga)
- 2024: Primeira fase (grupos, 5 grupos); Apertura: Semifinal (mata_mata, jogo_unico); Apertura: Final (mata_mata, jogo_unico); Clausura (grupos, 2 grupos); Clausura: Final (mata_mata, jogo_unico); Desempate do acesso (mata_mata, jogo_unico); Desempate do título (mata_mata, jogo_unico)
- 2025: Primeira fase (grupos, 3 grupos); Apertura: Semifinal (mata_mata, jogo_unico); Apertura: Final (mata_mata, jogo_unico); Clausura (grupos, 2 grupos); Clausura: Final (mata_mata, jogo_unico)
- 2026: Primeira fase (grupos, 3 grupos); Torneo Inicial: Semifinal (mata_mata, jogo_unico); Torneo Inicial: Final (mata_mata, jogo_unico); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 28 edições
- RSSSF: 3 edições

**Observações das edições:**

- 1913: só o campeão (Wikipédia es, Tercera categoría de fútbol en Uruguay; decisão D-146 A do Guilherme): a RSSSF (uruexchamp.html) dá o Independencia, que é também o campeão da 2ª divisão (uru-2) de 1913
- 1914: só o campeão (lista da RSSSF)
- 1915: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1916: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1917: só o campeão (lista da RSSSF)
- 1918: só o campeão (lista da RSSSF)
- 1919: só o campeão (lista da RSSSF)
- 1920: só o campeão (lista da RSSSF)
- 1921: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1922: só o campeão (lista da RSSSF)
- 1923: só o campeão (lista da RSSSF)
- 1924: só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)
- 1926: só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)
- 1927: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1928: só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)
- 1930: só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)
- 1931: só o campeão (lista da RSSSF)
- 1932: só o campeão (Wikipédia es, Tercera categoría de fútbol en Uruguay: "Divisional Intermedia (Liga Amateur)", segunda categoría de la estructura amateur; decisão D-145 A do Guilherme): a División Extra da AUF deste ano (campeão Última Hora pela RSSSF, uruexchamp.html) fica fora
- 1933: só o campeão (Wikipédia es, Tercera categoría de fútbol en Uruguay: "Divisional Intermedia (Liga Amateur)", segunda categoría de la estructura amateur; decisão D-145 A do Guilherme): a División Extra da AUF deste ano (campeão La Luz pela RSSSF, uruexchamp.html) fica fora
- 1934: só o campeão (Wikipédia es, Tercera categoría de fútbol en Uruguay: "Divisional Intermedia (Liga Amateur)", segunda categoría de la estructura amateur; decisão D-145 A do Guilherme): a División Extra da AUF deste ano (campeão Artigas pela RSSSF, uruexchamp.html) fica fora
- 1935: só o campeão (Wikipédia es, Tercera categoría de fútbol en Uruguay: "Divisional Intermedia (Liga Amateur)", segunda categoría de la estructura amateur; decisão D-145 A do Guilherme): a División Extra da AUF deste ano (campeão Bolton Wanderers pela RSSSF, uruexchamp.html) fica fora
- 1936: só o campeão (lista da RSSSF)
- 1937: só o campeão (lista da RSSSF)
- 1938: só o campeão (lista da RSSSF)
- 1939: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1940: só o campeão (lista da RSSSF)
- 1941: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1942: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1943: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1944: só o campeão (lista da RSSSF)
- 1945: só o campeão (lista da RSSSF)
- 1946: só o campeão (lista da RSSSF)
- 1947: só o campeão (lista da RSSSF)
- 1948: campeonato não terminou (greve), sem campeão
- 1949: só o campeão (lista da RSSSF)
- 1950: só o campeão (lista da RSSSF)
- 1951: só o campeão (lista da RSSSF)
- 1952: só o campeão (lista da RSSSF)
- 1953: só o campeão (lista da RSSSF)
- 1954: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1955: só o campeão (lista da RSSSF)
- 1956: só o campeão (lista da RSSSF)
- 1957: só o campeão (lista da RSSSF)
- 1958: só o campeão (lista da RSSSF)
- 1959: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1960: só o campeão (lista da RSSSF)
- 1961: só o campeão (lista da RSSSF)
- 1962: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Tercera categoría de fútbol en Uruguay, Títulos por año): a lista da RSSSF não tem vice
- 1963: só o campeão (lista da RSSSF)
- 1964: só o campeão (lista da RSSSF)
- 1965: só o campeão (lista da RSSSF)
- 1966: só o campeão (lista da RSSSF)
- 1967: só o campeão (lista da RSSSF)
- 1968: só o campeão (lista da RSSSF)
- 1969: só o campeão (lista da RSSSF)
- 1970: só o campeão (lista da RSSSF)
- 1971: só o campeão (lista da RSSSF)
- 1972: só o campeão (lista da RSSSF)
- 1973: só o campeão (lista da RSSSF)
- 1974: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1975: só o campeão (lista da RSSSF)
- 1976: só o campeão (lista da RSSSF)
- 1977: só o campeão (lista da RSSSF)
- 1978: só o campeão (lista da RSSSF)
- 1979: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1980: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1981: só o campeão (lista da RSSSF)
- 1982: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1983: só o campeão (lista da RSSSF)
- 1984: só o campeão (lista da RSSSF)
- 1985: só o campeão (lista da RSSSF)
- 1986: só o campeão (lista da RSSSF)
- 1987: só o campeão (lista da RSSSF)
- 1988: só o campeão (lista da RSSSF)
- 1989: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1990: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1991: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1992: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1993: só o campeão (lista da RSSSF); vice só pela Wikipédia em espanhol (Primera División Amateur de Uruguay, Ediciones disputadas): a lista da RSSSF não tem vice
- 1994: só as tabelas (página anual da uru-1)
- 1995: só o campeão (lista da RSSSF)
- 1996: vice El Tanque Sisley pela RSSSF (a 2ª fase da página tem só 2 rodadas; El Tanque Sisley e Salus com 4 pontos); a Wikipédia em espanhol (Primera División Amateur, Ediciones disputadas) dá o Salus como vice e o El Tanque Sisley em 3º
- 2012/13: a RSSSF (uru2013) só traz a Liguilla Final, com 4 clubes (Canadian, Basáñez, Oriental e Uruguay Montevideo); a Wikipédia em espanhol diz que o Canadian ganhou a semifinal do Uruguay Montevideo nos pênaltis e dá o Uruguay Montevideo como vice; fica o vice da Liguilla da RSSSF (Basáñez)
- 2026: vice em aberto (decisão do Guilherme de 25/12/2026): falta a última rodada do Torneo Final e o Segundo Ascenso (Deutscher FK, vencedor do Torneo Inicial, x o 2º do Torneo Final); hoje o 2º do Torneo Final é o Deportivo Colonia, com 34 pontos em 17 jogos (RSSSF uru2026), e a Wikipédia em espanhol já dá o Bella Italia (32 pontos em 16 jogos) como promovido

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Uruguay Montevideo: 8
- Colón de Montevideo: 5
- Cerrito: 5
- La Luz: 5
- Villa Española: 5
- Fénix: 4
- Bella Vista: 4
- Mar de Fondo: 4
- Progreso: 4
- Platense de Montevideo: 4
- Oriental de La Paz: 4
- Miramar: 3
- Artigas de Montevideo: 3
- Huracán de Paso de la Arena: 3
- Villa Teresa: 3
- Tiro Federal de Montevideo: 2
- Maroñas de Montevideo: 2
- Olivol: 2
- Canillitas: 2
- Huracán Buceo: 2
- Misiones: 2
- Salus: 2
- El Tanque Sisley: 2
- Defensor Sporting: 1
- Charley: 1
- Worcester de Montevideo: 1
- Liverpool de Montevideo: 1
- Lito: 1
- Capurro: 1
- Belgrano de Montevideo: 1
- Washington de Montevideo: 1
- Oriental: 1
- Deportivo Juventud de Montevideo: 1
- Wilson: 1
- Montevideo Olimpia: 1
- San Carlos de Montevideo: 1
- Rosarino Central: 1
- Danubio: 1
- Bahía de Montevideo: 1
- Rentistas: 1
- Alto Perú: 1
- Universidad Mayor de Montevideo: 1
- Sportivo Italiano de Montevideo: 1
- Basáñez: 1
- Juventud de Las Piedras: 1
- Boston River: 1
- Montevideo City Torque: 1
- Canadian: 1
- Albion de Montevideo: 1
- Rocha FC: 1
- Miramar Misiones: 1
- Tacuarembó: 1
- Paysandú FC: 1
- Sem campeão: 1948

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1913 | Defensor Sporting | — |
| 1914 | Charley | — |
| 1915 | Worcester de Montevideo | Liverpool de Montevideo |
| 1916 | Liverpool de Montevideo | Sayago |
| 1917 | Miramar | — |
| 1918 | Fénix | — |
| 1919 | Lito | — |
| 1920 | Colón de Montevideo | — |
| 1921 | Bella Vista | Uruguayo |
| 1922 | Capurro | — |
| 1923 | Belgrano de Montevideo | — |
| 1924 | Washington de Montevideo | — |
| 1926 | Tiro Federal de Montevideo | — |
| 1927 | Tiro Federal de Montevideo | Basáñez |
| 1928 | Oriental | — |
| 1930 | Maroñas de Montevideo | — |
| 1931 | Deportivo Juventud de Montevideo | — |
| 1932 | Wilson | — |
| 1933 | Montevideo Olimpia | — |
| 1934 | Maroñas de Montevideo | — |
| 1935 | Miramar | — |
| 1936 | Uruguay Montevideo | — |
| 1937 | Miramar | — |
| 1938 | Artigas de Montevideo | — |
| 1939 | San Carlos de Montevideo | Olivol |
| 1940 | Rosarino Central | — |
| 1941 | Olivol | Maroñas de Montevideo |
| 1942 | Fénix | Olivol |
| 1943 | Danubio | Deportivo Juventud de Montevideo |
| 1944 | Olivol | — |
| 1945 | Bahía de Montevideo | — |
| 1946 | Canillitas | — |
| 1947 | Artigas de Montevideo | — |
| 1948 | — | — |
| 1949 | Fénix | — |
| 1950 | Uruguay Montevideo | — |
| 1951 | Cerrito | — |
| 1952 | Mar de Fondo | — |
| 1953 | Canillitas | — |
| 1954 | Colón de Montevideo | Misiones |
| 1955 | Uruguay Montevideo | — |
| 1956 | Progreso | — |
| 1957 | Uruguay Montevideo | — |
| 1958 | Mar de Fondo | — |
| 1959 | Bella Vista | La Luz |
| 1960 | Huracán Buceo | — |
| 1961 | Mar de Fondo | — |
| 1962 | La Luz | Boston River |
| 1963 | Progreso | — |
| 1964 | Platense de Montevideo | — |
| 1965 | Uruguay Montevideo | — |
| 1966 | Rentistas | — |
| 1967 | Huracán Buceo | — |
| 1968 | Alto Perú | — |
| 1969 | Mar de Fondo | — |
| 1970 | Cerrito | — |
| 1971 | Misiones | — |
| 1972 | Salus | — |
| 1973 | Villa Española | — |
| 1974 | Misiones | La Luz |
| 1975 | Progreso | — |
| 1976 | La Luz | — |
| 1977 | Salus | — |
| 1978 | Progreso | — |
| 1979 | Universidad Mayor de Montevideo | El Tanque Sisley |
| 1980 | Villa Española | Uruguay Montevideo |
| 1981 | Platense de Montevideo | — |
| 1982 | Cerrito | Parque del Plata |
| 1983 | Huracán de Paso de la Arena | — |
| 1984 | Villa Teresa | — |
| 1985 | Sportivo Italiano de Montevideo | — |
| 1986 | El Tanque Sisley | — |
| 1987 | Villa Española | — |
| 1988 | Colón de Montevideo | — |
| 1989 | Basáñez | La Luz |
| 1990 | Huracán de Paso de la Arena | La Luz |
| 1991 | Fénix | Villa Teresa |
| 1992 | La Luz | Villa Española |
| 1993 | Uruguay Montevideo | Juventud de Las Piedras |
| 1994 | Platense de Montevideo | Juventud de Las Piedras |
| 1995 | Juventud de Las Piedras | — |
| 1996 | Villa Española | El Tanque Sisley |
| 1997 | El Tanque Sisley | Villa Teresa |
| 1998 | Cerrito | Villa Teresa |
| 1999 | Villa Teresa | Uruguay Montevideo |
| 2000 | Colón de Montevideo | Oriental de La Paz |
| 2001 | La Luz | Boston River |
| 2002 | Uruguay Montevideo | La Luz |
| 2003 | La Luz | Albion de Montevideo |
| 2004 | Oriental de La Paz | Boston River |
| 2005 | Platense de Montevideo | Boston River |
| 2006 | Boston River | Alto Perú |
| 2007 | Oriental de La Paz | Villa Teresa |
| 2008/09 | Oriental de La Paz | Montevideo City Torque |
| 2009/10 | Huracán de Paso de la Arena | Uruguay Montevideo |
| 2010/11 | Villa Teresa | Colón de Montevideo |
| 2011/12 | Montevideo City Torque | Canadian |
| 2012/13 | Canadian | Basáñez |
| 2013/14 | Villa Española | Oriental de La Paz |
| 2014/15 | Oriental de La Paz | Basáñez |
| 2015/16 | Cerrito | Basáñez |
| 2017 | Albion de Montevideo | Colón de Montevideo |
| 2018 | Bella Vista | Colón de Montevideo |
| 2019 | Rocha FC | Uruguay Montevideo |
| 2020 | Uruguay Montevideo | Colón de Montevideo |
| 2021 | Miramar Misiones | La Luz |
| 2022 | Tacuarembó | Oriental de La Paz |
| 2023 | Colón de Montevideo | Cooper |
| 2024 | Artigas de Montevideo | Central Español |
| 2025 | Paysandú FC | Huracán de Paso de la Arena |
| 2026 | Bella Vista | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1998: Platense de Montevideo -2
- 1999: Platense de Montevideo -5
- 2002: Platense de Montevideo -3
- 2003: Albion de Montevideo -3
- 2003: Alto Perú +3
- 2010/11: Oriental de La Paz -12
- 2011/12: Canadian +3
- 2011/12: Platense de Montevideo -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/uru-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **uru2010 · 1451:** «record at disqualification:» → «»: retrospecto do Basáñez desclassificado (não é linha da tabela)
- **uru2010 · 1669:** «record at disqualification:» → «»: retrospecto do Basáñez desclassificado (não é linha da tabela)
- **uru2024 · 2141:** «;: Joaquín» → «; Joaquín»: erro de digitação da página: ';:' entre os autores dos dois clubes
- **uru2024 · 2423:** «[Dec 30. Paladino» → «[Dec 30, Paladino»: erro de digitação da página: ponto no lugar da vírgula da data

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 5)

- **2006 · uru3-06:65:** [vale o placar de campo, gm = 0, gv = 2, nota = abandonado aos 50 min com 0-2; os 40 min restantes não foram jogados (sem importância para a classificação) e o resultado ficou (RSSSF uru3-06, linhas 65 a 68)] abandonado aos 50' com 0-2; o resultado ficou (uru3-06:68): um jogo só (URU3-019)
- **2006 · uru3-06:68:** [descartado] a mesma partida da linha 65 (o 'result stood' de 01/11): sai (URU3-019)
- **1999 · uru3-99:275:** [autores = ] 0-0; o texto entre colchetes é a escalação, não autores (uru3-99:276)
- **1999 · uru3-99:289:** [autores = 20': Javier Méndez; 64': Jorge Grive] autores da linha 290; a linha 291 é a dos cartões vermelhos
- **1999 · uru3-99:294:** [autores = 41': Eduardo Rodríguez] autor da linha 295; as linhas 296-305 são escalações

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **2021 · uru2021:1696:** tabela de início da Segunda Fase (pontos e gols trazidos da Primera Fase, sem jogos)
- **2021 · uru2021:1785:** tabela final da Segunda Fase com os pontos e os gols trazidos da Primera Fase (ajustados)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 4)

- **1996:** A página da RSSSF começa na 3ª rodada da 1ª fase: faltam as rodadas 1 e 2 (por isso a tabela da 1ª fase tem 1 ou 2 jogos a mais por clube).
- **2020:** Platense: a página diz "3 points deducted" (uru2020, linha 1669), mas a tabela do Grupo A dá 2 pontos com 0 vitórias e 2 empates (0 x 3 + 2): a punição não aparece nos números, e fica de fora (URU3-011; a regra comum só aceita a punição que fecha com a tabela).
- **2021:** Segunda Fase em turno único com os pontos e os gols trazidos da Primera Fase (os do Grupo A multiplicados por 10/9): as tabelas dela somam as duas fases e ficam fora da conferência.
- **2026:** Torneo Inicial (três séries e mata-mata) e Torneo Final (turno único entre os 6 primeiros de cada série): a última rodada do Torneo Final e o Segundo Ascenso ainda sem resultado na página (D-30); os Repechajes foram cancelados.

### Identidade dos clubes

Regras em `coleta/uru-3/clubes_uru3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível uruguaio (uru-3): os da uru-2 (coleta/uru-2/clubes_uru2.py, que já inclui a uru-copa e a uru-1) mais os
que só jogaram o 3º nível. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos (como as da uru-2).

Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Uruguai)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (81):** de 1913 a 1995 (só o campeão; 1994 com as tabelas da Primera C).
- **Fora do pacote:** os torneios do interior (OFI), a Divisional D e as Divisiones Extra de 1942 em diante (4º nível) e os playoffs contra a 4ª divisão.
- **Edições sem jogos** (82): 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1926, 1927, 1928, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 2011/12.
- **Décadas com menos da metade dos gols com autor:** nenhuma.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 4 do plano único, letra a: 3ª divisão do Uruguai; escopo A: o 3º nível de cada época, 1913-2026). Ainda não está no banco.
- Sem jogos de 1913 a 1995 (só o campeão; 1994 com as tabelas). 1996: a página começa na 3ª rodada. Sem segunda fonte do campeão (a Wikipédia em espanhol do 3º nível não foi baixada).
- Identidade a conferir: "Italiano" de 1990 em diante ficou como o Deportivo Italiano (o Sportivo Italiano, campeão de 1985, é outro); "Huracán" de 1954 em diante, o de Paso de la Arena.
- 2026: falta a última rodada do Torneo Final e o Segundo Ascenso (D-30).
- Fora do escopo: os torneios do interior (OFI) e a Divisional D (4º nível).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/uru-3.md`):

- URU3-001 (alta) B classificação/jogos — 1999: RSSSF uru3-99: 'Promotion Final' UM 0-0 VT (05/12), VT 1-1 UM (11/12), VT 1-0 UM (19/12); a final decide o título; Wikipédia es (Primera División Amateur, 1999): Villa Teresa '0:0, 1:1 y 1:0', subcampeón Uruguay Montevid
- URU3-002 (alta) A vice — 2010/11; 2020: RSSSF uru2011 (Playoff): 'Final ... between winners Tabla Anual and winners semifinal': Villa Teresa 4-1 Colón (31/07/2011); uru2020 'Segunda Fase' em mata-mata, Final Colón 1-1 UM e UM 2-1 Colón [aet]; Wikipédia es: 201
- URU3-003 (alta) A vice / B ordem — 2023; 2025; 2014/15; 2024: RSSSF 'Tabla Anual' (a tabela oficial, que dá o acesso): 2023 Colón 43, Cooper 42 ('Cooper are promoted as well'), Basáñez 40 (uru2023 linha 2573); 2025 Paysandú 36, Huracán 31 'Promoted', Bella Vista 30, Terremoto 29, D
- URU3-004 (alta) B classificação — 1994: RSSSF uru94 (Third Level, Primera C): First Stage com 10 clubes e 'Liguilla Final': 1 Platense 9 'Promoted', 2 Juventud 8 'Playoff', 3 Villa Teresa 5, 4 Salús 2; Wikipédia es: 1994 Platense, subcampeón Juventud | SUGESTÃ
- URU3-005 (alta) B classificação — 2026: RSSSF uru2026 'Torneo Final' (turno único dos 18): 1 Bella Vista 37 'Promoted', 2 Deportivo Colonia 34 (17 J), 3 Bella Italia 32 (16 J), 4 Salto 30...; o 'Segundo Ascenso' (Deutscher, campeão do Torneo Inicial, x o 2º do
- URU3-006 (media) B fases / classificação — 1998: RSSSF uru98: 'Championship and Promotion Playoff' (Cerrito 3-0 e 4-2) e 'an additional playoff for the 14th place' (VT 1-0, 1-2, 1-2 ETS, março de 1999; 'El Tanque Sisley qualified for 1999 second division'); Wikipédia e
- URU3-007 (media) B fases — 2004; 2024; 2025: RSSSF uru3-04 linhas 107, 216 e 245; uru2024 (Apertura Semifinals 30/09, Apertura Final 06/10, Clausura Final 26/12, Final Promoción 30/12); uru2025 (Apertura Semifinals, Apertura Final, Clausura Final 05/10) | SUGESTÃO:
- URU3-008 (media) C grupos — 2017; 2024; 2025; 2026: RSSSF uru2017 'Torneo Clausura ... to be played in 2 groups' (Serie A 8, Serie B 7); uru2024 e uru2025 'Clausura ... played in 2 groups'; uru2026 Serie A com o Cooper ('excluded for financial reasons') | SUGESTÃO: grupo 
- URU3-009 (media) B classificação — 2011/12: RSSSF uru2012 'Segunda División B Amateur' (linha 1316): 1 Torque 64 'Promoted', 2 Canadian 63, 3 Colón 53, 4 Basáñez 51 ... 13 La Luz 9, Parque del Plata (desistiu após o Apertura); Wikipédia es: 2011-12 Torque, subcamp
- URU3-010 (media) B desempates — 2002; 2006; 2008/09; 2021; 2024: revisao/URU3/recalc_saida.txt (classificação x soma dos jogos sem as fases Desempate); plano de coleta 2.2 | SUGESTÃO: tirar os jogos das fases 'Desempate' da soma (como na par-2, PAR2-006); fonte: docs/coleta/plano-de-c
- URU3-011 (media) B punições — 1998; 1999; 2002; 2010/11; 2020: RSSSF: uru98 linha 1091 'Platense had 2 points deducted'; uru3-99 linha 27 '5 points deducted' (Platense); uru3-02 linha 28 'Platense have 3 points deducted'; uru2011 linha 1292 'Oriental 12 points deducted'; uru2020 lin
- URU3-012 (media) E clubes — 2022-2026 (uru-3); 2022-2023 (uru-copa): Wikipédia es (Primera División Amateur, equipos 2026): 'Deportivo Italiano, Montevideo, fundación 1999'; RSSSF uru2023-uru2026 'CD Italiano'; o Sportivo Italiano é o campeão de 1985 (uru3champ 'C.S. Italiano'), na uru-2 
- URU3-013 (media) D artilheiros — 1999; 2007/08; 2010/11; 2015/16; 2019; 2021; 2022: Wikipédia es, coluna 'Goleador': 1999 Raúl Gervasio Traverso (UM), 2010-11 Jorge Luis Rivero, 2019 Edwin Salazar (Rocha), 2022 Douglas Jardel (Tacuarembó), 2015-16 William Perera e Sebastián Donnángelo, 2021 Guillermo Mé
- URU3-014 (baixa) D autores — 1999: RSSSF uru3-99 escreve '[41': Jorge Borreani, ...]' (minuto antes do nome) | SUGESTÃO: tirar o ': ' que sobra do minuto; fonte: https://www.rsssf.org/tablesu/uru3-99.html ; mexer em: coleta/uru-3/autores.py (formato "<min
- URU3-015 (baixa) A vice — 1974; 1979; 1980; 1982; 1989-1993; Extra e Intermedia: Wikipédia es (Primera División Amateur): subcampeón 1974 La Luz, 1979 El Tanque, 1980 Uruguay Montevideo, 1982 Parque del Plata, 1989 La Luz, 1990 La Luz, 1991 Villa Teresa, 1992 Villa Española, 1993 Juventud; Wikipédia 
- URU3-016 (baixa) A vice — 1996; 2012/13: 1996: a 2ª fase da RSSSF tem só 2 rodadas (ETS e Salus com 4 pts); a es dá subcampeón Salus e 3º El Tanque Sisley. 2012/13: a RSSSF (uru2013) só tem a 'Liguilla Final' (Canadian, Basáñez, Oriental, UM); a es diz que Cana
- URU3-017 (baixa) A edições — 2007/08: RSSSF uru3-08: 'Two round robins: Apertura 2007 & Clausura 2007 ... single match for the championship 2007'; jogos do pacote de 26/08 a 02/12/2007; Wikipédia es: '2007' | SUGESTÃO: temporada 2007 (início e fim 2007); fon
- URU3-018 (baixa) B classificação / E clubes — 2006; 2007/08: RSSSF uru3-06: '-.CSyD Huracán Buceo excluded', '-.CSyD Villa Española excluded' (suspensos nas 2 primeiras rodadas e excluídos); '5.CSyD Huracán ... [Paso de la Arena, Montevideo]' | SUGESTÃO: tirar os dois excluídos da
- URU3-019 (baixa) C jogos — 2006: RSSSF uru3-06 linhas 63-67: 'abandoned at 0-2 in 50'' e '[Nov 1] ... remaining 40' not played due to irrelevance; result stood' (o mesmo jogo; 01/11 é a data da decisão) | SUGESTÃO: um jogo só, 0-2, em 11/10/2006, com a 
- URU3-020 (media) A campeão — 1913: RSSSF uruexchamp: 1913 Independencia; Wikipédia es (Tercera categoría): 1913 Defensor ('Primera edición de la Tercera Extra'), citando elarea (2022); Wikipédia es (Segunda División de Uruguay): 1913 Independencia | SUGES
- URU3-021 (media) A edições — 1932-1935: Wikipédia es (Tercera categoría): de 1932 a 1935 o 3º nível é a 'Divisional Intermedia (Liga Amateur)': Wilson 1932, Montevideo Olimpia 1933, Maroñas 1934, Miramar 1935 ('Segunda categoría de la estructura amateur'); a u

## 10. Arquivos e comandos

Código em `coleta/uru-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa da RSSSF as páginas do 3º nível uruguaio para data/coleta/uru-3/rsssf/: as listas de campeões (uru3champ.html: |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte (wikitexto) das páginas do 3º nível uruguaio para data/coleta/uru-3/wikipedia/ |
| `campeoes_wiki.py` | Segunda fonte do 3º nível uruguaio (uru-3): a tabela "Ediciones disputadas" do artigo "Primera División Amateur de |
| `clubes_uru3.py` | Clubes do 3º nível uruguaio (uru-3): os da uru-2 (coleta/uru-2/clubes_uru2.py, que já inclui a uru-copa e a uru-1) mais os |
| `conferir.py` | Conferência de cada edição da uru-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível uruguaio (uru-3): o 3º nível de cada época, de 1913 a 2026 (escopo A, ok do Guilherme em 16/12/2026), |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível uruguaio (uru-3), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível uruguaio e grava o pacote em data/coleta/uru-3/pacote/ e o relatório em docs/coleta/uru-3.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da uru-3: as páginas do 3º nível da RSSSF (data/coleta/uru-3/rsssf/uru3-*, 1999-2008/09) e a |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da col-2 (data/coleta/col-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/col-2/wikipedia/es_<chave>.txt): cópia do leitor da col-1 com as fases da |

- Fontes baixadas: `data/coleta/uru-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/uru-3/pacote/`; relatório: `docs/coleta/uru-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/uru-3/baixar_rsssf.py
python coleta/uru-3/baixar_wikipedia.py
python coleta/uru-3/importar.py
python coleta/uru-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py uru-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

