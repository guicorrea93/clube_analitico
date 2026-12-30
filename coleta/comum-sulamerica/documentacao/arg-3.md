# Terceira Divisão Argentina (`arg-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/arg-3/pacote/`, do código `coleta/arg-3/` e do relatório `docs/coleta/arg-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 140, de 1900 a 2026; 97 sem jogos.
- **Jogos:** 14341 (14320 com placar); **gols:** 31884; **gols com autor:** 146 (0%); **cartões:** 0.
- **Clubes:** 120; **artilheiros:** 3 edições com artilheiro (3 linhas, com empates).
- **Classificação final:** 43 edições; **tabelas publicadas guardadas para conferência:** 1471 linhas.
- **No banco:** sim; **último commit do pacote:** d7c683376.
- **Observação da competição:** 3º nível argentino de 1900 a 2026, com o nome de cada época: Tercera División (1900-1910), Segunda División (1911-1926), División Intermedia (1927-1932), Tercera División (1933-1949), Primera División Amateur (1950-1961), Segunda División (1962-1973), Primera División C (1974-1985) e Primera B Metropolitana (1986/87 em diante, os clubes diretamente filiados à AFA). Uma edição por título (lista de campeões da RSSSF): ligas rivais em 1912-1914 e 1919-1926; dois grupos em 2014, sem campeão; 2019/20 cancelado, sem campeão, e o Torneo Transición 2020 à parte. Jogos de 1986/87 em diante; antes, só o campeão. O 3º nível do interior (Torneo del Interior, Argentino A, Federal A) fica de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível argentino (arg-3): uma por título, como na lista de campeões do terceiro nível da RSSSF
(arg3champ.html, "Argentina - Third Level Champions").

Escopo A (ok do Guilherme, 16/12/2026): o 3º nível de cada época, de 1900 a 2026, com o nome que ele teve:
- Tercera División (1900-1910), Segunda División (1911-1926), División Intermedia (1927-1932), Tercera División (1933-1949),
  Primera División Amateur (1950-1961), Segunda División (1962-1973), Primera División C (1974-1985) e Primera B
  Metropolitana (1986/87 em diante; os clubes diretamente filiados à AFA).
- Ligas rivais (1912-1914 Asociación e Federación; 1919-1926 Asociación e Amateurs): uma edição por liga. Em 1931-1934 a
  Liga profissional não teve 3º nível ("not played"): uma edição só, a da Asociación.
- Times reservas e terceiros times que jogaram (e ganharam) o 3º nível: "II" e "III" no nome; "A", "B", "C": o clube tinha
  vários times no mesmo nível.
- 1967: sem campeão ("not awarded"). 2014: dois grupos, duas edições, sem campeão (D-153, 23/12/2026: como a D-49 da
  arg-2; subiram Chacarita, Los Andes e Villa Dálmine). 2019/20 (cancelado, sem campeão) e o Torneo Transición 2020
  (Almirante Brown campeão, sem vice) são duas edições (D-154, 23/12/2026: como a arg-2).
- 1920 Asociación: campeão Dock Sud (D-155: a AFA, pela Wikipédia es; a RSSSF dá o Sportivo Avellaneda II).
Fora do escopo: o 3º nível do interior (Torneo del Interior, Argentino A, Federal A: competição paralela, a ver depois), os
Torneos Zonales Noroeste e Sureste de 1986/87 a 1992/93 (acesso à Nacional B com os clubes do interior), os Relegation
Tournaments e os playoffs contra a 4ª divisão (vão com a 4ª), o Torneo Apertura de 1986 da Primera C (transição) e os
torneios de reclassificação de 1995/96. As promoções contra a 2ª divisão entram ("Desempate da promoção (contra a 2ª
divisão)"), como as da arg-2 contra a 1ª.

Cada edição diz onde estão os jogos: [(página da RSSSF, linha inicial, linha final)], com as linhas do texto puro
(rsssf_sul.texto). Páginas: arg3-<aa> (1986/87 = arg3-87 ... 2008/09 = arg3-09) e arg3-2010 (2009/10), em
data/coleta/arg-3/rsssf/; de 2010/11 em diante, a seção da Primera B nas páginas anuais (arg2011 ... arg2025, em
data/coleta/arg-1/rsssf/). 2012/13 (a página anual não traz o 3º nível) e 2026: Wikipédia em espanhol. Sem página: só o
campeão da lista.
```

**Edições:** 140, uma por título da lista de campeões do terceiro nível da RSSSF (`arg3champ.html`): ligas rivais em 1912-1914 (Asociación x Federación) e 1919-1926 (Asociación x Amateurs); dois grupos em 2014, sem campeão (D-153, como a D-49 da arg-2). 2019/20 cancelado pela pandemia, sem campeão, e o Torneo Transición 2020 como edição própria, com o Almirante Brown campeão e sem vice (D-154). 1920 da Asociación: campeão o Dock Sud (D-155; a RSSSF dá o Sportivo Avellaneda II). 1967 sem campeão ("not awarded"). 2025 e 2026: campeão pela página da temporada (a lista vai até 2024). Sem jogos de 1900 a 1985 (só o campeão e, onde a lista da Wikipédia es tem, o vice; a RSSSF tem as tabelas de 1937-1969, sem jogos, ainda não lidas). 2004/05 sem os jogos da fase regular (só as tabelas).

**Fontes:** RSSSF (uma página por temporada, `data/coleta/arg-3/rsssf/arg3-*.html`, 1986/87-2009/10; de 2010/11 em diante, a seção da Primera B das páginas anuais em `data/coleta/arg-1/rsssf/`): base de jogos, fases, grupos, rodadas, datas e autores dos gols; as tabelas da página são a conferência. Wikipédia em espanhol: os jogos de 2012/13 (a página anual da RSSSF não traz o 3º nível) e de 2026, e a ficha como segunda fonte do campeão.

**Regras:** o placar é o da RSSSF. O reducido (playoff pelo 2º acesso) é fase própria ("Reducido: ..."). A promoção contra a 2ª divisão ("Desempate da promoção (contra a 2ª divisão)") e os desempates começam por "Desempate" e não contam na tabela; os clubes da 2ª divisão que só jogam a promoção ficam fora da classificação. A classificação é a tabela publicada quando ela fecha com todos os clubes; sem isso, calculada pela fase alcançada e pelos pontos; o campeão da lista fica em 1º. Pontos por vitória: 2 até 1994/95 e 3 a partir de 1995/96.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 22.
- **Edições com alguma tabela divergente** (19; motivo no relatório, na edição): 1986/87, 1988/89, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2001/02, 2002/03, 2003/04, 2005/06, 2011/12, 2015, 2017/18.
- **Edições sem tabela para conferir** (99): 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912 Asociación, 1912 Federación, 1913 Asociación, 1913 Federación, 1914 Asociación, 1914 Federación, 1915, 1916, 1917, 1918, 1919 Asociación, 1919 Amateurs, 1920 Asociación, 1920 Amateurs, 1921 Asociación, 1921 Amateurs, 1922 Asociación, 1922 Amateurs, 1923 Asociación, 1923 Amateurs, 1924 Asociación, 1924 Amateurs, 1925 Asociación, 1925 Amateurs, 1926 Asociación, 1926 Amateurs, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 2004/05, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 1998/99 (319 de 318), 2000/01 (393 de 392), 2001/02 (482 de 480), 2002/03 (426 de 424), 2005/06 (384 de 383), 2006/07 (476 de 475), 2007/08 (433 de 432), 2009/10 (426 de 425).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1910s | 14 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 17 | 0 | — | — | — | — | — | — | — | — |
| 1930s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 1096 | 99% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 3096 | 95% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 3938 | 100% | 0% | 97% | 6% | 0% | 0% | 2% | 0.0 |
| 2010s | 12 | 3922 | 100% | 0% | 98% | 58% | 49% | 0% | 0% | 0.0 |
| 2020s | 7 | 2289 | 100% | 0% | 97% | 80% | 79% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1900 a 1985: 0 clubes
- 1986/87: 18 clubes
- 1987/88 a 1988/89: 16 clubes
- 1989/90: 17 clubes
- 1990/91: 16 clubes
- 1991/92: 17 clubes
- 1992/93 a 1994/95: 18 clubes
- 1995/96: 19 clubes
- 1996/97 a 1999/00: 18 clubes
- 2000/01: 20 clubes
- 2001/02: 22 clubes
- 2002/03: 23 clubes
- 2003/04: 22 clubes
- 2004/05: 21 clubes
- 2005/06 a 2006/07: 22 clubes
- 2007/08 a 2009/10: 21 clubes
- 2010/11: 22 clubes
- 2011/12 a 2013/14: 21 clubes
- 2014 Grupo A: 11 clubes
- 2014 Grupo B: 14 clubes
- 2015: 22 clubes
- 2016: 20 clubes
- 2016/17: 19 clubes
- 2017/18: 18 clubes
- 2018/19: 20 clubes
- 2019/20 a 2020: 18 clubes
- 2021 a 2023: 17 clubes
- 2024: 22 clubes
- 2025: 21 clubes
- 2026: 22 clubes

**Pontos por vitória:**

- 1900 a 1994/95: 2
- 1995/96 a 2026: 3

**Nome oficial:**

- 1900 a 1910: Tercera División <ano>
- 1911: Segunda División <ano>
- 1912 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1912 Federación: Federación Argentina de Football – Segunda División <ano>
- 1913 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1913 Federación: Federación Argentina de Football – Segunda División <ano>
- 1914 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1914 Federación: Federación Argentina de Football – Segunda División <ano>
- 1915 a 1918: Segunda División <ano>
- 1919 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1919 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1920 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1920 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1921 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1921 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1922 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1922 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1923 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1923 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1924 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1924 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1925 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1925 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1926 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1926 Amateurs: Asociación Amateurs de Football – Segunda División <ano>
- 1927 a 1930: División Intermedia <ano>
- 1931 a 1932: Asociación Argentina de Football – División Intermedia <ano>
- 1933 a 1934: Asociación Argentina de Football – Tercera División <ano>
- 1935 a 1949: Tercera División <ano>
- 1950 a 1961: Primera División Amateur <ano>
- 1962 a 1973: Segunda División <ano>
- 1974 a 1985: Primera División C <ano>
- 1986/87 a 2013/14: Primera B Metropolitana <ano>
- 2014 Grupo A: Primera B Metropolitana <ano> – Grupo A
- 2014 Grupo B: Primera B Metropolitana <ano> – Grupo B
- 2015 a 2019/20: Primera B Metropolitana <ano>
- 2020: Primera B Metropolitana <ano> – Torneo Transición
- 2021 a 2026: Primera B Metropolitana <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1900 a 1985: 
- 1986/87: pontos corridos
- 1987/88 a 1988/89: pontos corridos + mata-mata
- 1989/90 a 1990/91: pontos corridos
- 1991/92: pontos corridos + mata-mata
- 1992/93: pontos corridos
- 1993/94 a 2001/02: pontos corridos + mata-mata
- 2002/03: pontos corridos + 3 grupos + mata-mata + desempate
- 2003/04: pontos corridos + mata-mata + desempate
- 2004/05: pontos corridos (Apertura e Clausura, só as tabelas) + mata-mata + desempate
- 2005/06: 2 grupos + mata-mata + desempate
- 2006/07 a 2011/12: pontos corridos + mata-mata + desempate
- 2012/13 a 2013/14: pontos corridos + mata-mata
- 2014 Grupo A: pontos corridos
- 2014 Grupo B a 2015: pontos corridos + mata-mata
- 2016: pontos corridos
- 2016/17 a 2018/19: pontos corridos + mata-mata
- 2019/20: pontos corridos
- 2020: pontos corridos + mata-mata + desempate
- 2021 a 2022: pontos corridos + mata-mata
- 2023: pontos corridos + mata-mata + desempate
- 2024 a 2026: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1987/88: Primeira fase (liga); Reducido: quartas de final (mata_mata, ida_volta); Final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1988/89: Fase única (liga); Reducido (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico)
- 1991/92: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1993/94: Apertura (liga); Clausura (liga); Reducido: quartas de final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1994/95: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1995/96: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1996/97: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1997/98: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1998/99: Apertura (liga); Clausura (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1999/00: Fase única (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2000/01: Fase única (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2001/02: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2002/03: Apertura (liga); Clausura (grupos, 3 grupos); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2003/04: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2004/05: Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: 3ª fase (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2005/06: Fase única (grupos, 2 grupos); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2006/07: Apertura (liga); Clausura (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2007/08: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2008/09: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2009/10: Fase única (liga); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2010/11: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2011/12: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2012/13: Fase única (liga); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2013/14: Fase única (liga); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2014 Grupo B: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta)
- 2015: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta)
- 2016/17: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2017/18: Primeira fase (liga); Final (mata_mata, jogo_unico); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2018/19: Fase única (liga); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2019/20: Apertura (liga); Clausura (liga)
- 2020: Transición: 1º acesso (liga); Reducido (mata_mata, jogo_unico); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate do 3º acesso (contra o Federal A) (liga)
- 2021: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta); Reducido (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2022: Apertura (liga); Clausura (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta)
- 2023: Apertura (liga); Clausura (liga); Reducido (mata_mata, ida_volta); Final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate do 3º acesso (contra o Federal A) (liga)
- 2024: Apertura (liga); Clausura (liga); Reducido: 1ª fase (mata_mata, ida_volta); Final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2025: Apertura (liga); Clausura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2026: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 37 edições
- RSSSF: 5 edições
- calculada: tabelas publicadas da 1ª fase: 1 edições

**Observações das edições:**

- 1900: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1901: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1902: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá o vice "Colegio Nacional del Sud" (clube fora do cadastro: fica sem vice)
- 1903: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Lomas Juniors pela lista da Wikipédia es ("Lomas Juniors"; fonte única)
- 1904: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Estudiantes IV" (quarto time); fica o da RSSSF (III "B"); vice Alumni (terceiro time) pela lista da Wikipédia es ("Alumni III"; fonte única)
- 1905: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Alumni II" (reservas); fica o da RSSSF (Alumni III); a lista da Wikipédia es dá o vice "Tiro Federal Argentino (SF)" (clube fora do cadastro: fica sem vice)
- 1906: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá o vice "Gath & Chávez II" (clube fora do cadastro: fica sem vice)
- 1907: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Atlanta", sem designação; fica o da RSSSF (Atlanta "A"); vice Gimnasia de Buenos Aires (reservas) pela lista da Wikipédia es ("Gimnasia y Esgrima II"; fonte única)
- 1908: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Banfield", sem designação; fica o da RSSSF (Banfield FC "A"); vice Independiente (reservas) pela lista da Wikipédia es ("Independiente II"; fonte única)
- 1909: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1910: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Argentino de Quilmes (terceiro time) pela lista da Wikipédia es ("Argentino de Quilmes III"; fonte única)
- 1911: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Riachuelo II" (reservas), com link para o Club Sportivo Barracas (o Riachuelo se fundiu a ele em 1913); fica o da RSSSF (Riachuelo "B"); vice Olivos pela lista da Wikipédia es ("Olivos"; fonte única)
- 1912 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1912 Federación: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Vélez Sarsfield pela lista da Wikipédia es ("Argentino de Vélez Sarsfield"; fonte única)
- 1913 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1913 Federación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1914 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Germinal pela lista da Wikipédia es ("Germinal"; fonte única)
- 1914 Federación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1915: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1916: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice San Telmo pela lista da Wikipédia es ("San Telmo"; fonte única)
- 1917: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Almagro pela lista da Wikipédia es ("Almagro"; fonte única)
- 1918: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Del Plata pela lista da Wikipédia es ("Del Plata"; fonte única)
- 1919 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1919 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1920 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões); campeão Dock Sud (D-155: a AFA, pela Wikipédia es, que o dá campeão vencendo o Huracán III na final; a lista da RSSSF dá o Sportivo Avellaneda II, que não está entre os participantes); vice Huracán (terceiro time) pela lista da Wikipédia es ("Huracán III"; fonte única)
- 1920 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Racing Club (terceiro time) pela lista da Wikipédia es ("Racing III"; fonte única)
- 1921 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1921 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Rañó pela lista da Wikipédia es ("Rañó"; fonte única)
- 1922 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1922 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1923 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1923 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões); campeão com o nome de época Villa Acassuso (o Sportivo Acassuso de hoje, que usou esse nome de 1922 a 1925; Wikipédia es do Club Atlético Acassuso; D-29 a 3)
- 1924 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões); o campeão "Leandro N. Alem" é outro clube, não o de General Rodríguez (fundado em 1925, pela Wikipédia es do clube; a lista da es dá "Leandro N. Alem (M)", sem link): clube à parte, sem cidade
- 1924 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Platense (terceiro time) pela lista da Wikipédia es ("Platense III"; fonte única)
- 1925 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1925 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Sportivo Palermo pela lista da Wikipédia es ("Sp. Palermo"; fonte única)
- 1926 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1926 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá o vice "Villa Fischer" (clube fora do cadastro: fica sem vice)
- 1927: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá o vice "Liniers" (clube fora do cadastro: fica sem vice)
- 1928: sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá o vice "Caseros" (clube fora do cadastro: fica sem vice)
- 1929: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Libertad (Argentina) pela lista da Wikipédia es ("Libertad"; fonte única)
- 1930: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Barracas Juniors pela lista da Wikipédia es ("Barracas Juniors"; fonte única)
- 1931: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível; vice Albion (Argentina) pela lista da Wikipédia es ("Albión"; fonte única)
- 1932: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível
- 1933: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível; vice Excursionistas (terceiro time) pela lista da Wikipédia es ("Excursionistas III"; fonte única)
- 1934: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível; vice Almagro (terceiro time) pela lista da Wikipédia es ("Almagro III B"; fonte única)
- 1935: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice 25 de Mayo pela lista da Wikipédia es ("25 de mayo"; fonte única)
- 1936: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Boulogne (Argentina) pela lista da Wikipédia es ("Boulogne"; fonte única)
- 1937: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Los Andes pela lista da Wikipédia es ("Los Andes"; fonte única)
- 1938: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Sportivo Palermo pela lista da Wikipédia es ("Sportivo Palermo"; fonte única)
- 1939: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Nueva Chicago pela lista da Wikipédia es ("Nueva Chicago"; fonte única)
- 1940: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Sportivo Alsina pela lista da Wikipédia es ("Sportivo Alsina"; fonte única)
- 1941: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Justo José de Urquiza pela lista da Wikipédia es ("J. J. Urquiza"; fonte única)
- 1942: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Social y Deportivo Liniers pela lista da Wikipédia es ("Liniers"; fonte única)
- 1943: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Sportivo Alsina pela lista da Wikipédia es ("Sportivo Alsina"; fonte única)
- 1944: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Argentino de Quilmes pela lista da Wikipédia es ("Argentino de Quilmes"; fonte única)
- 1945: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Colegiales pela lista da Wikipédia es ("Colegiales"; fonte única)
- 1946: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Colegiales pela lista da Wikipédia es ("Colegiales"; fonte única)
- 1947: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Barracas Central pela lista da Wikipédia es ("Barracas Central"; fonte única)
- 1948: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Sportivo Acassuso pela lista da Wikipédia es ("Acassuso"; fonte única)
- 1949: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Justo José de Urquiza pela lista da Wikipédia es ("J. J. Urquiza"; fonte única)
- 1950: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Tiro Federal pela lista da Wikipédia es ("Tiro Federal (R)"; fonte única)
- 1951: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Central Córdoba de Rosario pela lista da Wikipédia es ("Central Córdoba (R)"; fonte única)
- 1952: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Colegiales pela lista da Wikipédia es ("Colegiales"; fonte única)
- 1953: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Flandria pela lista da Wikipédia es ("Flandria"; fonte única)
- 1954: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Colegiales pela lista da Wikipédia es ("Colegiales"; fonte única)
- 1955: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Tiro Federal pela lista da Wikipédia es ("Tiro Federal (R)"; fonte única)
- 1956: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Los Andes pela lista da Wikipédia es ("Los Andes"; fonte única)
- 1957: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Defensores de Belgrano pela lista da Wikipédia es ("Defensores de Belgrano"; fonte única)
- 1958: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Argentino de Quilmes pela lista da Wikipédia es ("Argentino de Quilmes"; fonte única)
- 1959: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Argentino de Quilmes pela lista da Wikipédia es ("Argentino de Quilmes"; fonte única)
- 1960: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Almirante Brown pela lista da Wikipédia es ("Almirante Brown"; fonte única)
- 1961: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Colón pela lista da Wikipédia es ("Colón"; fonte única)
- 1962: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Villa Dálmine pela lista da Wikipédia es ("Villa Dálmine"; fonte única)
- 1963: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice All Boys pela lista da Wikipédia es ("All Boys"; fonte única)
- 1964: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Defensores de Cambaceres pela lista da Wikipédia es ("Defensores de Cambaceres"; fonte única)
- 1965: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Estudiantes de Buenos Aires pela lista da Wikipédia es ("Estudiantes (BA)"; fonte única)
- 1966: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice General Mitre pela lista da Wikipédia es ("General Mitre"; fonte única)
- 1967: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); título não atribuído ("not awarded")
- 1968: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Justo José de Urquiza pela lista da Wikipédia es ("J. J. Urquiza"; fonte única)
- 1969: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); vice Central Córdoba de Rosario pela lista da Wikipédia es ("Central Córdoba (R)"; fonte única)
- 1970: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Argentino de Quilmes pela lista da Wikipédia es ("Argentino de Quilmes"; fonte única)
- 1971: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Tigre pela lista da Wikipédia es ("Tigre"; fonte única)
- 1972: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Flandria pela lista da Wikipédia es ("Flandria"; fonte única)
- 1973: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Sportivo Dock Sud pela lista da Wikipédia es ("Dock Sud"; fonte única)
- 1974: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Sarmiento pela lista da Wikipédia es ("Sarmiento (J)"; fonte única)
- 1975: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice El Porvenir pela lista da Wikipédia es ("El Porvenir"; fonte única)
- 1976: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Argentino de Quilmes pela lista da Wikipédia es ("Argentino de Quilmes"; fonte única)
- 1977: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Deportivo Español pela lista da Wikipédia es ("Deportivo Español"; fonte única)
- 1978: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Deportivo Morón pela lista da Wikipédia es ("Deportivo Morón"; fonte única)
- 1979: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Deportivo Morón pela lista da Wikipédia es ("Deportivo Morón"; fonte única)
- 1980: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Central Córdoba de Rosario pela lista da Wikipédia es ("Central Córdoba (R)"; fonte única)
- 1981: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Chacarita Juniors pela lista da Wikipédia es ("Chacarita Juniors"; fonte única)
- 1982: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Defensores Unidos pela lista da Wikipédia es ("Defensores Unidos"; fonte única)
- 1983: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Almagro pela lista da Wikipédia es ("Almagro"; fonte única)
- 1984: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Almagro pela lista da Wikipédia es ("Almagro"; fonte única)
- 1985: sem jogos: a RSSSF só tem o campeão (lista de campeões); vice Tristán Suárez pela lista da Wikipédia es ("Tristán Suárez"; fonte única)
- 1986/87: a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Nueva Chicago x All Boys (fecham All Boys 0-1 Nueva Chicago em 16/08/1986 ou Nueva Chicago 3-2 All Boys em 13/12/1986); fica o placar da RSSSF (sem 3ª fonte)
- 1993/94: a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Colegiales x Argentino de Rosario (fecham 2-1 em 21/08/1993 ou 0-1 em 18/12/1993); fica o placar da RSSSF (sem 3ª fonte)
- 1999/00: a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Sarmiento x Berazategui (fecham 2-2 em 30/10/1999 ou Berazategui 3-6 Sarmiento em 08/04/2000); fica o placar da RSSSF (sem 3ª fonte)
- 2001/02: a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em San Telmo x Argentino de Quilmes (3-2 em 28/07/2001), Defensores de Cambaceres x Flandria (0-2 em 12/08/2001 ou Flandria 3-1 em 23/02/2002) e San Miguel x Ituzaingó (3-1 em 31/07/2001 ou Ituzaingó 1-2 em 05/03/2002); fica o placar da RSSSF (sem 3ª fonte)
- 2003/04: a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Deportivo Español x Talleres (0-2 em 07/12/2003) e Deportivo Laferrere x Tigre (2-0 em 02/12/2003 ou Tigre 3-0 em 29/02/2004); fica o placar da RSSSF (sem 3ª fonte)
- 2004/05: jogos da fase regular sem fonte (a RSSSF e a Wikipédia es só têm as tabelas do Apertura, do Clausura e a "Total"): a classificação é a tabela "Total" da RSSSF (21 clubes, na ordem dela) com os jogos do Reducido somados (D-02); vice Platense, vencedor do Reducido (a Wikipédia es: subcampeón Platense)
- 2012/13: a página anual da RSSSF não traz o 3º nível: jogos pela Wikipédia em espanhol
- 2014 Grupo A: torneio de transição de 2014 em dois grupos, sem campeão (D-153): subiram o 1º de cada grupo (Chacarita Juniors e Los Andes) e o vencedor do Reducido (Villa Dálmine); a RSSSF dá o Chacarita, 1º do Grupo A, como campeão
- 2014 Grupo B: torneio de transição de 2014 em dois grupos, sem campeão (D-153): subiram o 1º de cada grupo (Chacarita Juniors e Los Andes) e o vencedor do Reducido (Villa Dálmine); a RSSSF dá o Los Andes, 1º do Grupo B, como campeão; com o Torneo Reducido do ano (pelo 3º acesso, com clubes dos dois grupos)
- 2019/20: cancelado pela pandemia, sem campeão nem rebaixamento (D-154; a Wikipédia es: "Cancelado sin definición"): o Apertura foi jogado e o Clausura, interrompido; o título e os acessos saíram do Torneo Transición (edição 2020)
- 2020: Torneo Transición (dez/2020 a fev/2021), separado do 2019/20 cancelado (D-154): campeão Almirante Brown, sem vice (a Wikipédia es: "subcampeón: No hubo"); subiram também o Tristán Suárez (vencedor do Reducido) e o San Telmo
- 2025: a lista de campeões da RSSSF vai até 2024: campeão pela página da temporada (o Midland ganhou o Apertura e o Clausura e subiu direto, sem final)
- 2026: pela Wikipédia em espanhol (a RSSSF ainda não tem; D-30): campeão Excursionistas; falta a volta da final do reducido (até 19/12/2026)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- El Porvenir: 4
- All Boys: 4
- Defensores de Belgrano: 4
- Deportivo Morón: 4
- Deportivo Italiano: 4
- Villa Dálmine: 4
- Almirante Brown: 4
- Talleres de Remedios de Escalada: 4
- Alumni (terceiro time): 3
- Sportivo Acassuso: 3
- Sportivo Alsina: 3
- Estudiantes de Buenos Aires: 3
- Barracas Central: 3
- Colegiales: 3
- San Telmo: 3
- Central Córdoba de Rosario: 3
- Deportivo Español: 3
- Sarmiento: 3
- Estudiantes de Buenos Aires (terceiro time): 2
- Huracán (terceiro time): 2
- Racing Club (terceiro time): 2
- Los Andes: 2
- Nueva Chicago: 2
- Comunicaciones (Argentina): 2
- Argentino de Rosario: 2
- Defensa y Justicia: 2
- Atlanta: 2
- Platense: 2
- Flandria: 2
- Lomas Juniors: 1
- Gimnasia de Buenos Aires: 1
- Atlanta (time A): 1
- Banfield (time A): 1
- Ferro Carril Oeste (reservas): 1
- Instituto Americano (reservas): 1
- Riachuelo (time B): 1
- Banfield: 1
- Tigre (reservas): 1
- Ferro Carril Oeste (terceiro time): 1
- Estudiantes (terceiro time): 1
- San Lorenzo: 1
- Tigre Juniors: 1
- Martínez: 1
- Sportivo Palermo: 1
- San Fernando: 1
- Sportivo Barracas (terceiro time): 1
- Sportivo Dock Sud: 1
- Oriente del Sud: 1
- Villa Crespo: 1
- Central Argentino (reservas): 1
- Nacional de Adrogué: 1
- Bristol (Argentina): 1
- Leandro N. Alem (1924): 1
- Sportivo Balcarce (reservas): 1
- Perla del Plata: 1
- Libertad (Argentina): 1
- Unión de Caseros: 1
- Gimnasia y Esgrima de Lanús: 1
- La Paternal: 1
- 25 de Mayo: 1
- Sportivo Alsina (terceiro time): 1
- Excursionistas (terceiro time): 1
- Progresista: 1
- Boulogne (Argentina): 1
- Argentino de Quilmes: 1
- Tiro Federal: 1
- Arsenal de Sarandí: 1
- Almagro: 1
- Deportivo Armenio: 1
- Lanús: 1
- San Miguel (Argentina): 1
- Quilmes: 1
- Ituzaingó: 1
- Chacarita Juniors: 1
- Ferro Carril Oeste: 1
- Tigre: 1
- Villa San Carlos: 1
- Brown de Adrogué: 1
- Defensores Unidos: 1
- Ferrocarril Midland: 1
- Excursionistas: 1
- Sem campeão: 1967, 2014 Grupo A, 2014 Grupo B, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1900 | Alumni (terceiro time) | — |
| 1901 | Alumni (terceiro time) | — |
| 1902 | Lomas Juniors | — |
| 1903 | Estudiantes de Buenos Aires (terceiro time) | Lomas Juniors |
| 1904 | Estudiantes de Buenos Aires (terceiro time) | Alumni (terceiro time) |
| 1905 | Alumni (terceiro time) | — |
| 1906 | Gimnasia de Buenos Aires | — |
| 1907 | Atlanta (time A) | Gimnasia de Buenos Aires (reservas) |
| 1908 | Banfield (time A) | Independiente (reservas) |
| 1909 | Ferro Carril Oeste (reservas) | — |
| 1910 | Instituto Americano (reservas) | Argentino de Quilmes (terceiro time) |
| 1911 | Riachuelo (time B) | Olivos |
| 1912 Asociación | Banfield | — |
| 1912 Federación | Tigre (reservas) | Vélez Sarsfield |
| 1913 Asociación | Ferro Carril Oeste (terceiro time) | — |
| 1913 Federación | Estudiantes (terceiro time) | — |
| 1914 Asociación | San Lorenzo | Germinal |
| 1914 Federación | Tigre Juniors | — |
| 1915 | Martínez | — |
| 1916 | Huracán (terceiro time) | San Telmo |
| 1917 | Sportivo Palermo | Almagro |
| 1918 | San Fernando | Del Plata |
| 1919 Asociación | El Porvenir | — |
| 1919 Amateurs | Sportivo Barracas (terceiro time) | — |
| 1920 Asociación | Sportivo Dock Sud | Huracán (terceiro time) |
| 1920 Amateurs | Oriente del Sud | Racing Club (terceiro time) |
| 1921 Asociación | Huracán (terceiro time) | — |
| 1921 Amateurs | Villa Crespo | Rañó |
| 1922 Asociación | Central Argentino (reservas) | — |
| 1922 Amateurs | Nacional de Adrogué | — |
| 1923 Asociación | Bristol (Argentina) | — |
| 1923 Amateurs | Sportivo Acassuso | — |
| 1924 Asociación | Leandro N. Alem (1924) | — |
| 1924 Amateurs | Racing Club (terceiro time) | Platense (terceiro time) |
| 1925 Asociación | Sportivo Balcarce (reservas) | — |
| 1925 Amateurs | Perla del Plata | Sportivo Palermo |
| 1926 Asociación | Libertad (Argentina) | — |
| 1926 Amateurs | Racing Club (terceiro time) | — |
| 1927 | Unión de Caseros | — |
| 1928 | Sportivo Acassuso | — |
| 1929 | Gimnasia y Esgrima de Lanús | Libertad (Argentina) |
| 1930 | La Paternal | Barracas Juniors |
| 1931 | 25 de Mayo | Albion (Argentina) |
| 1932 | Sportivo Alsina | — |
| 1933 | Sportivo Alsina (terceiro time) | Excursionistas (terceiro time) |
| 1934 | Excursionistas (terceiro time) | Almagro (terceiro time) |
| 1935 | Progresista | 25 de Mayo |
| 1936 | Sportivo Alsina | Boulogne (Argentina) |
| 1937 | Sportivo Acassuso | Los Andes |
| 1938 | Los Andes | Sportivo Palermo |
| 1939 | Boulogne (Argentina) | Nueva Chicago |
| 1940 | Nueva Chicago | Sportivo Alsina |
| 1941 | Sportivo Alsina | Justo José de Urquiza |
| 1942 | Estudiantes de Buenos Aires | Social y Deportivo Liniers |
| 1943 | El Porvenir | Sportivo Alsina |
| 1944 | Barracas Central | Argentino de Quilmes |
| 1945 | Argentino de Quilmes | Colegiales |
| 1946 | All Boys | Colegiales |
| 1947 | Colegiales | Barracas Central |
| 1948 | Barracas Central | Sportivo Acassuso |
| 1949 | San Telmo | Justo José de Urquiza |
| 1950 | All Boys | Tiro Federal |
| 1951 | Tiro Federal | Central Córdoba de Rosario |
| 1952 | Central Córdoba de Rosario | Colegiales |
| 1953 | Defensores de Belgrano | Flandria |
| 1954 | El Porvenir | Colegiales |
| 1955 | Colegiales | Tiro Federal |
| 1956 | San Telmo | Los Andes |
| 1957 | Los Andes | Defensores de Belgrano |
| 1958 | Defensores de Belgrano | Argentino de Quilmes |
| 1959 | Deportivo Morón | Argentino de Quilmes |
| 1960 | Deportivo Español | Almirante Brown |
| 1961 | San Telmo | Colón |
| 1962 | Deportivo Italiano | Villa Dálmine |
| 1963 | Villa Dálmine | All Boys |
| 1964 | Arsenal de Sarandí | Defensores de Cambaceres |
| 1965 | Almirante Brown | Estudiantes de Buenos Aires |
| 1966 | Estudiantes de Buenos Aires | General Mitre |
| 1967 | — | — |
| 1968 | Comunicaciones (Argentina) | Justo José de Urquiza |
| 1969 | Comunicaciones (Argentina) | Central Córdoba de Rosario |
| 1970 | Talleres de Remedios de Escalada | Argentino de Quilmes |
| 1971 | Almagro | Tigre |
| 1972 | Defensores de Belgrano | Flandria |
| 1973 | Central Córdoba de Rosario | Sportivo Dock Sud |
| 1974 | Deportivo Italiano | Sarmiento |
| 1975 | Villa Dálmine | El Porvenir |
| 1976 | Deportivo Armenio | Argentino de Quilmes |
| 1977 | Sarmiento | Deportivo Español |
| 1978 | Talleres de Remedios de Escalada | Deportivo Morón |
| 1979 | Deportivo Español | Deportivo Morón |
| 1980 | Deportivo Morón | Central Córdoba de Rosario |
| 1981 | Lanús | Chacarita Juniors |
| 1982 | Villa Dálmine | Defensores Unidos |
| 1983 | Argentino de Rosario | Almagro |
| 1984 | San Miguel (Argentina) | Almagro |
| 1985 | Defensa y Justicia | Tristán Suárez |
| 1986/87 | Quilmes | Almirante Brown |
| 1987/88 | Talleres de Remedios de Escalada | Almagro |
| 1988/89 | Villa Dálmine | Argentino de Rosario |
| 1989/90 | Deportivo Morón | Atlanta |
| 1990/91 | Central Córdoba de Rosario | Almagro |
| 1991/92 | Ituzaingó | Los Andes |
| 1992/93 | All Boys | Sarmiento |
| 1993/94 | Chacarita Juniors | Tigre |
| 1994/95 | Atlanta | Sportivo Dock Sud |
| 1995/96 | Deportivo Italiano | Almagro |
| 1996/97 | Defensa y Justicia | Tristán Suárez |
| 1997/98 | El Porvenir | Deportivo Armenio |
| 1998/99 | Argentino de Rosario | Defensores de Belgrano |
| 1999/00 | Estudiantes de Buenos Aires | Sarmiento |
| 2000/01 | Defensores de Belgrano | Temperley |
| 2001/02 | Deportivo Español | Ferro Carril Oeste |
| 2002/03 | Ferro Carril Oeste | Almirante Brown |
| 2003/04 | Sarmiento | Atlanta |
| 2004/05 | Tigre | Platense |
| 2005/06 | Platense | Sarmiento |
| 2006/07 | Almirante Brown | Estudiantes de Buenos Aires |
| 2007/08 | All Boys | Deportivo Morón |
| 2008/09 | Deportivo Italiano | Nueva Chicago |
| 2009/10 | Almirante Brown | Sarmiento |
| 2010/11 | Atlanta | Estudiantes de Buenos Aires |
| 2011/12 | Sarmiento | Colegiales |
| 2012/13 | Villa San Carlos | Platense |
| 2013/14 | Nueva Chicago | Temperley |
| 2014 Grupo A | — | — |
| 2014 Grupo B | — | — |
| 2015 | Brown de Adrogué | Estudiantes de Buenos Aires |
| 2016 | Flandria | Atlanta |
| 2016/17 | Deportivo Morón | Deportivo Riestra |
| 2017/18 | Platense | Estudiantes de Buenos Aires |
| 2018/19 | Barracas Central | Atlanta |
| 2019/20 | — | — |
| 2020 | Almirante Brown | — |
| 2021 | Flandria | Colegiales |
| 2022 | Defensores Unidos | Villa San Carlos |
| 2023 | Talleres de Remedios de Escalada | San Miguel (Argentina) |
| 2024 | Colegiales | Los Andes |
| 2025 | Ferrocarril Midland | Real Pilar |
| 2026 | Excursionistas | Arsenal de Sarandí |

**Rebaixados marcados na classificação:** 56 em 37 edições (só onde a tabela publicada marca a queda); quem mais caiu: Ituzaingó (4), Berazategui (3), Deportivo Merlo (3), Colegiales (3), Comunicaciones (Argentina) (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1988/89: Deportivo Laferrere -2
- 1989/90: Chacarita Juniors -2
- 1990/91: All Boys -2
- 1994/95: Argentino de Rosario -2
- 1995/96: Estudiantes de Buenos Aires -3
- 1995/96: Colegiales -3
- 1999/00: Defensores de Cambaceres -3
- 2000/01: Almirante Brown -3
- 2000/01: Deportivo Merlo -3
- 2001/02: All Boys -3
- 2001/02: Temperley -3
- 2002/03: Tigre -3
- 2006/07: Almirante Brown -3
- 2006/07: Deportivo Morón -6
- 2006/07: Los Andes -2
- 2006/07: Talleres de Remedios de Escalada -5
- 2015: Deportivo Merlo -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/arg-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 22)

- **arg2011 · 1501:** linha de «Svo Desamparados» apagada: confronto do 3º nível do interior (Argentino A): fora do escopo
- **arg2011 · 1505:** linha de «Svo Desamparados» apagada: confronto do 3º nível do interior (Argentino A): fora do escopo
- **arg2018 · 1786:** «0-1                                        abandoned at 0-0 in 45m+3 (90m+9), awarded» → «0-1      Sacachispas FC   [abandoned at 0-0 in 45m+3, awarded on Jan 24]»: o visitante (Sacachispas) e a data da decisão estão na linha de baixo da página
- **arg2018 · 1787:** «0-0      Sacachispas FC                    on Jan 24» → «»: continuação da linha de cima (já juntada)
- **arg3-94 · 654:** «[May 28]» → «»: a volta da final traz a data da ida (erro da página): fica sem data
- **arg2015a · 1894:** «Reducido» → «Reducido Table»: título da tabela do reducido, antes das rodadas do campeonato
- **arg2015a · 1867:** «Championship» → «Championship Table»: título da tabela do campeonato (não é a fase final)
- **arg2021 · 1944:** «Torneo Apertura - Opening Tournament» → «»: linha do índice da seção (não é título de fase)
- **arg2021 · 1945:** «Torneo Clausura - Closing Tournament» → «»: linha do índice da seção (não é título de fase)
- **arg2021 · 1946:** «Championship Final» → «»: linha do índice da seção (não é título de fase)
- **arg2021 · 1947:** «Torneo Reducido - Second Promotion Tournament» → «»: linha do índice da seção (não é título de fase)
- **arg2021 · 1948:** «Torneo Complemento - Complement Tournament» → «»: linha do índice da seção (não é título de fase)
- **arg3-89 · 355:** «[Suspended in 83'; not continued]» → «»: a nota fazia o leitor apagar o jogo e passá-la ao Morón x Arsenal do Reducido (a nota vai na observação do jogo, CORRIGE)
- **arg2012 · 2383:** linha de «Suspended in 45'; continued Mar 14» apagada: 1º tempo de Nueva Chicago x Acassuso (suspenso aos 45'); o jogo, completado em 14/03, está na linha 2393 (a nota fazia o leitor apagar os dois e passá-la à final do Reducido)
- **arg3-99 · 70:** «[Sep 29]» → «»: o [Sep 29] é o dia em que o resto do jogo suspenso foi jogado (ARG3-020, D-259)
- **arg3-88 · 318:** «[Dec 12]» → «[dates?]»: rodada 21 com a data da rodada 20 ([Dec 12]): erro da página, sem data
- **arg3-93 · 147:** «[Dec 12]» → «[dates?]»: rodada 8 em [Dec 12], entre a 7 (22/08) e a 9 (05/09): erro da página, sem data
- **arg3-01 · 84:** «[Sep 12]» → «[dates?]»: rodada 6 em [Sep 12], o dia dos jogos adiados da rodada 1, com os mesmos clubes (Talleres, Merlo, Español, Brown e Colegiales com dois jogos no dia): sem data
- **arg3-2010 · 570:** «[Apr 27]» → «[dates?]»: jogos da rodada 34 (26/03) em 27/04, o dia da rodada 40, com os mesmos clubes (provável 27/03): sem data
- **arg3-2010 · 575:** «[Apr 28]» → «[dates?]»: jogos da rodada 34 (26/03) em 28/04, véspera da rodada 40 com os mesmos clubes (provável 28/03): sem data
- **arg2018 · 2177:** «[Jun 5, Tue]» → «[May 5, Sat]»: quartas do Reducido em 5 de maio (Wikipédia es 2017-18; a página dá junho, depois das semifinais de 10 e 15/05)
- **arg2018 · 2180:** «[Jun 6, Wed]» → «[May 6, Sun]»: quartas do Reducido em 6 de maio (Wikipédia es 2017-18; a página dá junho)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 47)

- **2017/18 · arg2018:1786:** [decidido fora de campo] abandonado no intervalo com 0-0; o tribunal deu 0-1 contra o Español e 0-0 para o Sacachispas (nota da página, como na arg-2 em 2016/17)
- **1998/99 · arg3-99:111:** [vale o placar de campo, gm = 3, gv = 1, obs = abandonado aos 89' com 3-1; o placar valeu ("score allowed to stand")] abandonado aos 89' com 3-1, "score allowed to stand": vale o 3-1 (as tabelas contam: Tristán Suárez 34 J 51-33) (ARG3-011)
- **2002/03 · arg3-03:113:** [vale o placar de campo, gm = 0, gv = 1, obs = abandonado aos 90' com 0-1; o placar valeu ("score allowed to stand")] abandonado aos 90' com 0-1, "score allowed to stand": vale o 0-1 (as tabelas contam: All Boys 22 J no Apertura) (ARG3-011)
- **2001/02 · arg3-02:433:** [vale o placar de campo, gm = 0, gv = 5, obs = abandonado aos 83' com 0-5; o placar valeu ("score allowed to stand")] abandonado aos 83' com 0-5, "score allowed to stand": vale o 0-5 (as tabelas da RSSSF e da Wikipédia es só fecham assim: Sportivo Italiano 42 J 67-46, Sarmiento 42 J 62-72) (mesmo caso do ARG3-011)
- **2002/03 · arg3-03:782:** [nota = ] jogo do Clausura, não a repetição do abandonado do Apertura (a nota "jogo repetido" sai) (ARG3-011)
- **1987/88 · arg3-88:352:** [decidido fora de campo, gm = 0, gv = 1, obs = pontos para o Atlanta (decisão fora de campo: "later Deportivo Laferrere lost points (0-1)"); placar em campo 1-1, suspenso aos 55'] suspenso aos 55' com 1-1; depois o Laferrere perdeu os pontos (0-1): as tabelas contam a derrota (Atlanta 10-9-11) (ARG3-011)
- **2005/06 · arg3-06:532:** [decidido fora de campo, gm = None, gv = None, obs = não jogado; o tribunal deu derrota aos dois ("awarded 0-1 against both"): a tabela publicada conta derrota para o San Telmo e para o Talleres] não jogado, derrota para os dois ("awarded 0-1 against both"): sem placar; a tabela publicada conta a derrota dos dois (Talleres 15-6-13 42-44) (ARG3-011)
- **1988/89 · arg3-89:355:** [obs = suspenso aos 83' e não continuado; o placar valeu (as tabelas da RSSSF e da Wikipédia es contam o 3-0: Morón 30 J 41-40, Arsenal 30 J 31-40)] suspenso aos 83' e não continuado: vale o 3-0, que as tabelas contam (ARG3-012)
- **2011/12 · arg2012:2393:** [data = 2012-03-03, obs = suspenso em 03/03/2012 (aos 45', rodada 29) e completado em 14/03/2012 (QU-005)] suspenso aos 45' e completado em 14/03 (a Wikipédia es: fecha 29, Nueva Chicago 2-0 Acassuso, 14/03/2012) (ARG3-012)
- **1998/99 · arg3-99:70:** [obs = suspenso aos 67', com 2-2, pela chuva, num dia da rodada 5 (a página dá só o intervalo de 26/09 a 29/09/1998) e completado em 29/09/1998 (os 23' que faltavam) (QU-005, ARG3-020)] o resto do jogo (23') foi em 29/09/1998, a data ao lado do placar na página; o jogo começou na rodada 5, que a página dá como intervalo: sem data (D-228, QU-005, ARG3-020)
- **1997/98 · arg3-98:159:** [gm = 3, gv = 0, obs = placar trocado: a página da RSSSF dá 0-0; as tabelas da RSSSF e da Wikipédia es só fecham com 3-0 (Deportivo Armenio 52-39, San Telmo 31-45)] 0-0 na página; o 3-0 é o único placar que fecha as tabelas da RSSSF e da es (ARG3-025)
- **2000/01 · arg3-01:18:** [gm = 0, gv = 0, obs = placar trocado: a página da RSSSF dá 0-1; as tabelas da RSSSF e da Wikipédia es só fecham com 0-0 (Defensores de Belgrano 57-40, Deportivo Morón 32-32)] 0-1 na página; o 0-0 é o único placar que fecha as tabelas da RSSSF e da es (ARG3-025)
- **1999/00 · arg3-00:375:** [wo_v, nota = , gols_texto = , obs = a AFA deu a derrota ao Leandro N. Alem, que não pagou a segurança policial (a página: "Deportivo Armenio won the match")] "L.N. Alem awd Deportivo Armenio": a AFA deu a vitória ao Deportivo Armenio, sem placar (RC5-407)
- **1994/95 · arg3-95:390:** [nota = Suspended in 62'; continued Feb 8][Argentino de Rosario com 2 pontos a menos] "Argentino (Rosario) deducted 2 points" em português (RC5-421)
- **1987/88 · arg3-88:319:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1987/88 · arg3-88:320:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1987/88 · arg3-88:321:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1987/88 · arg3-88:322:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1987/88 · arg3-88:323:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1987/88 · arg3-88:324:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1987/88 · arg3-88:325:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1987/88 · arg3-88:326:** [obs = sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- **1992/93 · arg3-93:148:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:149:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:150:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:151:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:152:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:153:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:154:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:155:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **1992/93 · arg3-93:156:** [obs = sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)] sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- **2000/01 · arg3-01:85:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2000/01 · arg3-01:86:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2000/01 · arg3-01:87:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2000/01 · arg3-01:88:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2000/01 · arg3-01:89:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2000/01 · arg3-01:90:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2000/01 · arg3-01:91:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2000/01 · arg3-01:92:** [obs = sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)] sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- **2009/10 · arg3-2010:571:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- **2009/10 · arg3-2010:572:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- **2009/10 · arg3-2010:573:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- **2009/10 · arg3-2010:574:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- **2009/10 · arg3-2010:576:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)
- **2009/10 · arg3-2010:577:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)
- **2009/10 · arg3-2010:578:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)
- **2009/10 · arg3-2010:579:** [obs = sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)] sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **arg3-06 · 15:** tabela parcial no alto da página (32 dos 34 jogos); a final é a da linha 794

### Divergências entre fontes já explicadas (`EXPLICACOES`, 5)

- **2005/06:** 1ª fase em duas zonas com rodadas interzonais: as tabelas das zonas (11 clubes, 20 jogos entre eles) contam também os 2 jogos interzonais de cada clube; por isso as linhas delas têm 2 jogos a mais que os jogos da zona. A tabela do alto da página (32 jogos) é parcial e fica fora (a final, com os 34, fecha).
- **2005/06:** ARG3-015 (23/12/2026): o grupo de cada jogo da 1ª fase sai da zona dos dois clubes (os títulos "Zone B [Aug 20]", com a data, não eram lidos, e os jogos ficavam no grupo de cima); a 2ª fase (turno único contra os 11 da outra zona) fica sem grupo (antes, toda no grupo B).
- **2005/06:** ARG3-011: San Telmo x Talleres (11/02/2006) não foi jogado e o tribunal deu derrota aos dois ("awarded 0-1 against both"): o jogo fica sem placar, e os números da fase regular na classificação vêm da tabela final publicada (34 jogos, com as duas derrotas), mais os do Reducido.
- **2004/05:** ARG3-001 (23/12/2026): a página da RSSSF e a Wikipédia es não trazem os jogos do Apertura e do Clausura; as três tabelas da página (Apertura, Clausura e "Total") não eram lidas (a posição vem sem ponto).
- **2019/20:** D-154 (23/12/2026, ARG3-006 e ARG3-007): só o Apertura e o Clausura interrompido; o Torneo Transición é a edição 2020. Antes, numa edição de 2019 a 2021, o leitor punha o Clausura (jan-mar/2020) em 2021 e o Transición de dezembro de 2020 em 2019.

### Identidade dos clubes

Regras em `coleta/arg-3/clubes_arg3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível argentino (arg-3): os da arg-2 (coleta/arg-2/clubes_arg2.py, que já inclui a arg-copa e a arg-1) mais
os que só jogaram a Primera B Metropolitana e as divisões de baixo. As regras daqui vêm antes e casam o nome inteiro, por
faixa de anos (como as da arg-2).

Times reservas: "II" e "[R]" (a arg-2 já trata: "<clube> (reservas)"); "III" (terceiro time do clube, nos anos antigos)
vira "<clube> (terceiro time)"; "A", "B", "C" entre aspas (o clube tinha vários times no mesmo nível) vira "<clube> (time A)".
Nome único no mundo (plano de coleta): cidade antes; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o 3º nível do interior (Torneo del Interior, Argentino A, Federal A: competição paralela), os Torneos Zonales Noroeste e Sureste de 1986/87 a 1992/93 (acesso à Nacional B com os clubes do interior), os Relegation Tournaments e os playoffs contra a 4ª divisão (vão com a 4ª), o Torneo Apertura de 1986 da Primera C (transição), os torneios de reclassificação de 1995/96 e o Torneo Complemento de 2021 (vaga na Copa Argentina).
- **Edições sem jogos** (97): 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912 Asociación, 1912 Federación, 1913 Asociación, 1913 Federación, 1914 Asociación, 1914 Federación, 1915, 1916, 1917, 1918, 1919 Asociación, 1919 Amateurs, 1920 Asociación, 1920 Amateurs, 1921 Asociación, 1921 Amateurs, 1922 Asociación, 1922 Amateurs, 1923 Asociación, 1923 Amateurs, 1924 Asociación, 1924 Amateurs, 1925 Asociación, 1925 Amateurs, 1926 Asociación, 1926 Amateurs, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 4 do plano único, letra a: 3ª divisão da Argentina; escopo A: o 3º nível de cada época, 1900-2026, a linha metropolitana da AFA). No banco desde 16/12/2026; a versão com os achados ARG3-001 a ARG3-025 da revisão corrigidos (23/12/2026) ainda espera a recarga.
- Sem jogos de 1900 a 1985 (o campeão da lista da RSSSF e, em 71 edições, o vice da lista da Wikipédia em espanhol, fonte única). A RSSSF tem as tabelas de 1937-1969 (arg3hist.html, só pontos), ainda não lidas; a Wikipédia em espanhol pode ter as da Primera C de 1970-1985. Gols com autor só onde a página traz (167).
- Fora do escopo, a ver depois: o 3º nível do interior (Torneo del Interior, Argentino A, Federal A) como competição paralela; os Torneos Zonales de 1986/87-1992/93; o Torneo Apertura de 1986 da Primera C.
- 2026: falta a volta da final do reducido (até 19/12/2026). 2014 sem campeão (D-153, como a D-49 da arg-2): Grupo B com o reducido do ano. 2019/20 sem campeão e o Torneo Transición 2020 à parte (D-154).
- Leitor comum (rsssf_sul.py), contornado na arg-3: "not continued" lido como "continued"; título de grupo com data ("Zone B [Aug 20]") e tabela com a posição sem ponto não são lidos.
- Segunda fonte do campeão só em 2012/13 e 2026 (ficha da Wikipédia); nos outros anos, só a lista da RSSSF.

## 10. Arquivos e comandos

Código em `coleta/arg-3/`:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py` | Baixa da RSSSF as páginas do 3º nível argentino para data/coleta/arg-3/rsssf/: a lista de campeões (arg3champ.html), as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das temporadas da Primera B Metropolitana que a RSSSF não traz para |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice do 3º nível argentino (arg-3): a ficha das páginas da Wikipédia em espanhol que a |
| `clubes_arg3.py` | Clubes do 3º nível argentino (arg-3): os da arg-2 (coleta/arg-2/clubes_arg2.py, que já inclui a arg-copa e a arg-1) mais |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível argentino (arg-3): uma por título, como na lista de campeões do terceiro nível da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível argentino (arg-3), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível argentino e grava o pacote em data/coleta/arg-3/pacote/ e o relatório em docs/coleta/arg-3.md. |
| `ler_rsssf.py` | Lê o trecho de cada edição nas páginas da RSSSF com o leitor comum (rsssf_sul): as do 3º nível em |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol e com a ESPN. |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da per-2 (data/coleta/arg-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/arg-3/wikipedia/es_<chave>.txt) das temporadas da Primera B Metropolitana |

- Fontes baixadas: `data/coleta/arg-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/arg-3/pacote/`; relatório: `docs/coleta/arg-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/arg-3/baixar_rsssf.py
python coleta/arg-3/baixar_wikipedia.py
python coleta/arg-3/importar.py
python coleta/arg-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py arg-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

