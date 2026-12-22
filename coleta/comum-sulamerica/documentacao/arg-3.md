# Terceira Divisão Argentina (`arg-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/arg-3/pacote/`, do código `coleta/arg-3/` e do relatório `docs/coleta/arg-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 139, de 1900 a 2026; 97 sem jogos.
- **Jogos:** 14339 (14317 com placar); **gols:** 31869; **gols com autor:** 167 (1%); **cartões:** 0.
- **Clubes:** 107; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 42 edições; **tabelas publicadas guardadas para conferência:** 1430 linhas.
- **No banco:** sim; **último commit do pacote:** 5a2fdd07.
- **Observação da competição:** 3º nível argentino de 1900 a 2026, com o nome de cada época: Tercera División (1900-1910), Segunda División (1911-1926), División Intermedia (1927-1932), Tercera División (1933-1949), Primera División Amateur (1950-1961), Segunda División (1962-1973), Primera División C (1974-1985) e Primera B Metropolitana (1986/87 em diante, os clubes diretamente filiados à AFA). Uma edição por título (lista de campeões da RSSSF): ligas rivais em 1912-1914 e 1919-1926; dois grupos em 2014. Jogos de 1986/87 em diante; antes, só o campeão. O 3º nível do interior (Torneo del Interior, Argentino A, Federal A) fica de fora.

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
- 1967: sem campeão ("not awarded"). 2014: dois grupos, cada um com seu campeão (Chacarita e Los Andes): duas edições.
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

**Edições:** 139, uma por título da lista de campeões do terceiro nível da RSSSF (`arg3champ.html`): ligas rivais em 1912-1914 (Asociación x Federación) e 1919-1926 (Asociación x Amateurs); dois grupos em 2014, cada um com seu campeão. 1967 sem campeão ("not awarded"). 2025 e 2026: campeão pela página da temporada (a lista vai até 2024). Sem jogos de 1900 a 1985 (só o campeão; a RSSSF tem as tabelas de 1937-1969, sem jogos, ainda não lidas).

**Fontes:** RSSSF (uma página por temporada, `data/coleta/arg-3/rsssf/arg3-*.html`, 1986/87-2009/10; de 2010/11 em diante, a seção da Primera B das páginas anuais em `data/coleta/arg-1/rsssf/`): base de jogos, fases, grupos, rodadas, datas e autores dos gols; as tabelas da página são a conferência. Wikipédia em espanhol: os jogos de 2012/13 (a página anual da RSSSF não traz o 3º nível) e de 2026, e a ficha como segunda fonte do campeão.

**Regras:** o placar é o da RSSSF. O reducido (playoff pelo 2º acesso) é fase própria ("Reducido: ..."). A promoção contra a 2ª divisão ("Desempate da promoção (contra a 2ª divisão)") e os desempates começam por "Desempate" e não contam na tabela; os clubes da 2ª divisão que só jogam a promoção ficam fora da classificação. A classificação é a tabela publicada quando ela fecha com todos os clubes; sem isso, calculada pela fase alcançada e pelos pontos; o campeão da lista fica em 1º. Pontos por vitória: 2 até 1994/95 e 3 a partir de 1995/96.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (21; motivo no relatório, na edição): 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2005/06, 2011/12, 2015, 2017/18.
- **Edições sem tabela para conferir** (99): 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912 Asociación, 1912 Federación, 1913 Asociación, 1913 Federación, 1914 Asociación, 1914 Federación, 1915, 1916, 1917, 1918, 1919 Asociación, 1919 Amateurs, 1920 Asociación, 1920 Amateurs, 1921 Asociación, 1921 Amateurs, 1922 Asociación, 1922 Amateurs, 1923 Asociación, 1923 Amateurs, 1924 Asociación, 1924 Amateurs, 1925 Asociación, 1925 Amateurs, 1926 Asociación, 1926 Amateurs, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 2004/05, 2026.
- **Edições com menos jogos que o esperado:** 1988/89 (262 de 263), 2011/12 (431 de 432), 2024 (476 de 952).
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
| 1980s | 10 | 1095 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 3096 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 3938 | 100% | 0% | 97% | 6% | 0% | 0% | 2% | 0.0 |
| 2010s | 12 | 3973 | 100% | 0% | 98% | 2% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 2237 | 100% | 0% | 97% | 1% | 0% | 0% | 0% | 0.0 |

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
- 2004/05: 7 clubes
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
- 2019/20: 18 clubes
- 2021 a 2022: 17 clubes
- 2023: 18 clubes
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
- 2015 a 2026: Primera B Metropolitana <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1900 a 1985: mata-mata
- 1986/87: pontos corridos
- 1987/88: pontos corridos + mata-mata
- 1988/89: 2 grupos + mata-mata
- 1989/90 a 1990/91: pontos corridos
- 1991/92: pontos corridos + mata-mata
- 1992/93: pontos corridos
- 1993/94 a 1997/98: pontos corridos + mata-mata + pontos corridos + mata-mata
- 1998/99: pontos corridos + mata-mata + pontos corridos
- 1999/00 a 2001/02: pontos corridos + mata-mata
- 2002/03: pontos corridos + mata-mata + desempate + 3 grupos
- 2003/04: pontos corridos + mata-mata + desempate + pontos corridos + mata-mata
- 2004/05: mata-mata + desempate
- 2005/06: 2 grupos + mata-mata + desempate
- 2006/07: pontos corridos + mata-mata + desempate + pontos corridos + mata-mata
- 2007/08 a 2009/10: pontos corridos + mata-mata + desempate
- 2010/11: desempate + pontos corridos + mata-mata
- 2011/12: pontos corridos + mata-mata + desempate
- 2012/13 a 2013/14: pontos corridos + mata-mata
- 2014 Grupo A: pontos corridos
- 2014 Grupo B a 2015: pontos corridos + mata-mata
- 2016: pontos corridos
- 2016/17 a 2018/19: pontos corridos + mata-mata
- 2019/20: pontos corridos + mata-mata + desempate + pontos corridos
- 2021: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2022: pontos corridos + mata-mata + pontos corridos
- 2023: pontos corridos + mata-mata + desempate + pontos corridos + mata-mata
- 2024: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2025: pontos corridos + mata-mata + pontos corridos
- 2026: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1987/88: Primeira fase (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1988/89: Fase única (grupos, 2 grupos); Reducido (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico)
- 1991/92: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1993/94: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 1994/95: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 1995/96: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 1996/97: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 1997/98: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 1998/99: Apertura (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga)
- 1999/00: Fase única (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2000/01: Fase única (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2001/02: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2002/03: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta); Clausura (grupos, 3 grupos)
- 2003/04: Apertura (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 2004/05: Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: 3ª fase (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2005/06: Fase única (grupos, 2 grupos); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2006/07: Apertura (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 2007/08: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2008/09: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2009/10: Fase única (liga); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2010/11: Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta); Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta)
- 2011/12: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 2ª divisão) (mata_mata, ida_volta)
- 2012/13: Fase única (liga); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2013/14: Fase única (liga); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2014 Grupo B: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta)
- 2015: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta)
- 2016/17: Fase única (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2017/18: Primeira fase (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2018/19: Fase única (liga); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2019/20: Apertura (liga); Reducido (mata_mata, jogo_unico); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Desempate do 3º acesso (contra o Federal A) (liga); Clausura (liga); Transición: 1º acesso (liga)
- 2021: Apertura (liga); Reducido (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 2022: Apertura (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, ida_volta); Clausura (liga)
- 2023: Apertura (liga); Reducido (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate do 3º acesso (liga); Clausura (liga); Final (mata_mata, ida_volta)
- 2024: Apertura (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 2025: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga)
- 2026: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 39 edições
- RSSSF: 3 edições

**Observações das edições:**

- 1900: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1901: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1902: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1903: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1904: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1905: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1906: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1907: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1908: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1909: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1910: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1911: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1912 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1912 Federación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1913 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1913 Federación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1914 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1914 Federación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1915: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1916: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1917: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1918: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1919 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1919 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1920 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1920 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1921 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1921 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1922 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1922 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1923 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1923 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1924 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1924 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1925 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1925 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1926 Asociación: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1926 Amateurs: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1927: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1928: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1929: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1930: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1931: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível
- 1932: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível
- 1933: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível
- 1934: sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível
- 1935: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1936: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1937: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1938: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1939: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1940: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1941: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1942: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1943: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1944: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1945: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1946: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1947: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1948: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1949: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1950: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1951: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1952: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1953: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1954: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1955: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1956: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1957: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1958: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1959: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1960: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1961: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1962: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1963: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1964: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1965: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1966: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1967: sem jogos: a RSSSF só tem a tabela final (arg3hist.html); título não atribuído ("not awarded")
- 1968: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1969: sem jogos: a RSSSF só tem a tabela final (arg3hist.html)
- 1970: sem jogos: a RSSSF só tem o campeão (lista de campeões); Deportivo Morón foi o 1º da fase regular (30 rodadas); o título foi decidido no grupo final, com Ferro Carril Oeste campeão e Almirante Brown vice (D-26)
- 1971: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1972: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1973: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1974: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1975: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1976: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1977: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1978: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1979: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1980: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1981: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1982: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1983: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1984: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 1985: sem jogos: a RSSSF só tem o campeão (lista de campeões)
- 2012/13: a página anual da RSSSF não traz o 3º nível: jogos pela Wikipédia em espanhol
- 2014 Grupo A: torneio de transição de 2014 em dois grupos, cada um com seu campeão e acesso
- 2014 Grupo B: torneio de transição de 2014 em dois grupos, cada um com seu campeão e acesso; com o Torneo Reducido do ano (pelo 3º acesso, com clubes dos dois grupos)
- 2019/20: Apertura e Clausura de 2019/20 interrompidos pela pandemia (sem campeão nem rebaixamento); o título e os acessos saíram do Campeonato Transición de 2020-21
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
- Sportivo Alsina: 3
- Los Andes: 3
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
- Sportivo Acassuso: 2
- Nueva Chicago: 2
- Comunicaciones (Argentina): 2
- Argentino de Rosario: 2
- Defensa y Justicia: 2
- Chacarita Juniors: 2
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
- Sportivo Avellaneda (reservas): 1
- Oriente del Sud: 1
- Villa Crespo: 1
- Central Argentino (reservas): 1
- Nacional (Asociación Amateurs): 1
- Bristol (Argentina): 1
- Villa Acassuso: 1
- Leandro N. Alem: 1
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
- Ferro Carril Oeste: 1
- Tigre: 1
- Villa San Carlos: 1
- Brown de Adrogué: 1
- Defensores Unidos: 1
- Ferrocarril Midland: 1
- Excursionistas: 1
- Sem campeão: 1967

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1900 | Alumni (terceiro time) | — |
| 1901 | Alumni (terceiro time) | — |
| 1902 | Lomas Juniors | — |
| 1903 | Estudiantes de Buenos Aires (terceiro time) | — |
| 1904 | Estudiantes de Buenos Aires (terceiro time) | — |
| 1905 | Alumni (terceiro time) | — |
| 1906 | Gimnasia de Buenos Aires | — |
| 1907 | Atlanta (time A) | — |
| 1908 | Banfield (time A) | — |
| 1909 | Ferro Carril Oeste (reservas) | — |
| 1910 | Instituto Americano (reservas) | — |
| 1911 | Riachuelo (time B) | — |
| 1912 Asociación | Banfield | — |
| 1912 Federación | Tigre (reservas) | — |
| 1913 Asociación | Ferro Carril Oeste (terceiro time) | — |
| 1913 Federación | Estudiantes (terceiro time) | — |
| 1914 Asociación | San Lorenzo | — |
| 1914 Federación | Tigre Juniors | — |
| 1915 | Martínez | — |
| 1916 | Huracán (terceiro time) | — |
| 1917 | Sportivo Palermo | — |
| 1918 | San Fernando | — |
| 1919 Asociación | El Porvenir | — |
| 1919 Amateurs | Sportivo Barracas (terceiro time) | — |
| 1920 Asociación | Sportivo Avellaneda (reservas) | — |
| 1920 Amateurs | Oriente del Sud | — |
| 1921 Asociación | Huracán (terceiro time) | — |
| 1921 Amateurs | Villa Crespo | — |
| 1922 Asociación | Central Argentino (reservas) | — |
| 1922 Amateurs | Nacional (Asociación Amateurs) | — |
| 1923 Asociación | Bristol (Argentina) | — |
| 1923 Amateurs | Villa Acassuso | — |
| 1924 Asociación | Leandro N. Alem | — |
| 1924 Amateurs | Racing Club (terceiro time) | — |
| 1925 Asociación | Sportivo Balcarce (reservas) | — |
| 1925 Amateurs | Perla del Plata | — |
| 1926 Asociación | Libertad (Argentina) | — |
| 1926 Amateurs | Racing Club (terceiro time) | — |
| 1927 | Unión de Caseros | — |
| 1928 | Sportivo Acassuso | — |
| 1929 | Gimnasia y Esgrima de Lanús | — |
| 1930 | La Paternal | — |
| 1931 | 25 de Mayo | — |
| 1932 | Sportivo Alsina | — |
| 1933 | Sportivo Alsina (terceiro time) | — |
| 1934 | Excursionistas (terceiro time) | — |
| 1935 | Progresista | — |
| 1936 | Sportivo Alsina | — |
| 1937 | Sportivo Acassuso | — |
| 1938 | Los Andes | — |
| 1939 | Boulogne (Argentina) | — |
| 1940 | Nueva Chicago | — |
| 1941 | Sportivo Alsina | — |
| 1942 | Estudiantes de Buenos Aires | — |
| 1943 | El Porvenir | — |
| 1944 | Barracas Central | — |
| 1945 | Argentino de Quilmes | — |
| 1946 | All Boys | — |
| 1947 | Colegiales | — |
| 1948 | Barracas Central | — |
| 1949 | San Telmo | — |
| 1950 | All Boys | — |
| 1951 | Tiro Federal | — |
| 1952 | Central Córdoba de Rosario | — |
| 1953 | Defensores de Belgrano | — |
| 1954 | El Porvenir | — |
| 1955 | Colegiales | — |
| 1956 | San Telmo | — |
| 1957 | Los Andes | — |
| 1958 | Defensores de Belgrano | — |
| 1959 | Deportivo Morón | — |
| 1960 | Deportivo Español | — |
| 1961 | San Telmo | — |
| 1962 | Deportivo Italiano | — |
| 1963 | Villa Dálmine | — |
| 1964 | Arsenal de Sarandí | — |
| 1965 | Almirante Brown | — |
| 1966 | Estudiantes de Buenos Aires | — |
| 1967 | — | — |
| 1968 | Comunicaciones (Argentina) | — |
| 1969 | Comunicaciones (Argentina) | — |
| 1970 | Talleres de Remedios de Escalada | — |
| 1971 | Almagro | — |
| 1972 | Defensores de Belgrano | — |
| 1973 | Central Córdoba de Rosario | — |
| 1974 | Deportivo Italiano | — |
| 1975 | Villa Dálmine | — |
| 1976 | Deportivo Armenio | — |
| 1977 | Sarmiento | — |
| 1978 | Talleres de Remedios de Escalada | — |
| 1979 | Deportivo Español | — |
| 1980 | Deportivo Morón | — |
| 1981 | Lanús | — |
| 1982 | Villa Dálmine | — |
| 1983 | Argentino de Rosario | — |
| 1984 | San Miguel (Argentina) | — |
| 1985 | Defensa y Justicia | — |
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
| 1999/00 | Estudiantes de Buenos Aires | Deportivo Italiano |
| 2000/01 | Defensores de Belgrano | Sarmiento |
| 2001/02 | Deportivo Español | Ferro Carril Oeste |
| 2002/03 | Ferro Carril Oeste | Almirante Brown |
| 2003/04 | Sarmiento | Atlanta |
| 2004/05 | Tigre | Deportivo Morón |
| 2005/06 | Platense | Sarmiento |
| 2006/07 | Almirante Brown | Estudiantes de Buenos Aires |
| 2007/08 | All Boys | Deportivo Morón |
| 2008/09 | Deportivo Italiano | Nueva Chicago |
| 2009/10 | Almirante Brown | Sarmiento |
| 2010/11 | Atlanta | Estudiantes de Buenos Aires |
| 2011/12 | Sarmiento | Colegiales |
| 2012/13 | Villa San Carlos | Platense |
| 2013/14 | Nueva Chicago | Temperley |
| 2014 Grupo A | Chacarita Juniors | Estudiantes de Buenos Aires |
| 2014 Grupo B | Los Andes | Sportivo Acassuso |
| 2015 | Brown de Adrogué | Estudiantes de Buenos Aires |
| 2016 | Flandria | Atlanta |
| 2016/17 | Deportivo Morón | Deportivo Riestra |
| 2017/18 | Platense | Estudiantes de Buenos Aires |
| 2018/19 | Barracas Central | Atlanta |
| 2019/20 | Almirante Brown | Justo José de Urquiza |
| 2021 | Flandria | Colegiales |
| 2022 | Defensores Unidos | Colegiales |
| 2023 | Talleres de Remedios de Escalada | San Miguel (Argentina) |
| 2024 | Colegiales | Argentino de Quilmes |
| 2025 | Ferrocarril Midland | Real Pilar |
| 2026 | Excursionistas | Arsenal de Sarandí |

**Rebaixados marcados na classificação:** 23 em 13 edições (só onde a tabela publicada marca a queda); quem mais caiu: Comunicaciones (Argentina) (2), Defensores Unidos (2), Defensores de Belgrano (2), Deportivo Merlo (2), Sportivo Dock Sud (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/arg-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 12)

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

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2017/18 · arg2018:1786:** [decidido fora de campo] abandonado no intervalo com 0-0; o tribunal deu 0-1 contra o Español e 0-0 para o Sacachispas (nota da página, como na arg-2 em 2016/17)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **arg3-06 · 15:** tabela parcial no alto da página (32 dos 34 jogos); a final é a da linha 794

### Divergências entre fontes já explicadas (`EXPLICACOES`, 1)

- **2005/06:** 1ª fase em duas zonas com rodadas interzonais: a tabela da zona B (11 clubes, 20 jogos entre eles) conta também os 2 jogos interzonais de cada clube; por isso as linhas dela têm 2 jogos a mais que os jogos da zona. A tabela do alto da página (32 jogos) é parcial e fica fora (a final, com os 34, fecha).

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

- Coletada em 16/12/2026 (fase 4 do plano único, letra a: 3ª divisão da Argentina; escopo A: o 3º nível de cada época, 1900-2026, a linha metropolitana da AFA). Ainda não está no banco.
- Sem jogos de 1900 a 1985 (só o campeão da lista da RSSSF). A RSSSF tem as tabelas de 1937-1969 (arg3hist.html, só pontos), ainda não lidas; a Wikipédia em espanhol pode ter as da Primera C de 1970-1985. Gols com autor só onde a página traz (167).
- Fora do escopo, a ver depois: o 3º nível do interior (Torneo del Interior, Argentino A, Federal A) como competição paralela; os Torneos Zonales de 1986/87-1992/93; o Torneo Apertura de 1986 da Primera C.
- 2026: falta a volta da final do reducido (até 19/12/2026). 2014 Grupo B: a classificação traz os clubes do Grupo A que jogaram o reducido do ano (que vai nessa edição).
- Segunda fonte do campeão só em 2012/13 e 2026 (ficha da Wikipédia); nos outros anos, só a lista da RSSSF.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/arg-3.md`):

- ARG3-001 (alta) A/B classificação, vice e queda de 2004/05 — 2004/05: RSSSF arg3-05 (data/coleta/arg-3/rsssf/arg3-05.html) traz as tabelas Apertura, Clausura e 'Total' dos 21 clubes: 1 Tigre 40 27-12-1 72-24 93 'Champions and Promoted', 2 Platense 73, 3 Atlanta 67 ... 21 Deportivo Laferrer
- ARG3-002 (alta) B rebaixados sem marca (REBAIXADOS vazio) — 1987/88 a 2024 (23 edições): Ficha ('descendidos') das páginas de temporada da Wikipédia es, e cada um fora da arg-3 e da arg-2 seguintes (revisao/ARG3/ficha_es_saida.txt, sobe_desce_saida.txt). Causa: rebaixados_por_temporada() em coleta/arg-3/impo
- ARG3-003 (alta) A vice e ordem quando o título sai da Final ou do Reducido — 1999/00; 2000/01; 2022; 2024: Wikipédia es: 1999/00 e 2000/01 'El ganador del reducido obtuvo el único ascenso' (o Reducido decidiu o título: Estudiantes 3-3 Sarmiento na final; Defensores de Belgrano 3-0 Temperley no agregado), subcampeón Sarmiento 
- ARG3-004 (alta) E campeão de 1924 no clube errado — 1924 Asociación: Wikipédia es do clube: 'Club Deportivo y Mutual Leandro N. Alem ... fundado el 24 de mayo de 1925 ... General Rodríguez': não existia em 1924. A lista da es 'Tercera categoría' dá 'Leandro N. Alem (M)', sem link (outro c
- ARG3-005 (media) E Villa Acassuso = Acassuso (nome de época) — 1923 Amateurs: Wikipédia es do Club Atlético Acassuso: 'El 7 de septiembre de 1922 fue fundado Villa Acassuso Football Club ... hasta 1925, cuando adoptó el nombre Sportivo Acassuso'; 'En 1923, se consagró campeón de Segunda División (
- ARG3-006 (media) C datas de 2019/20 com o ano errado — 2019/20: Wikipédia es 'Campeonato de Primera B 2019-20' (Clausura de fev-mar/2020) e 'Campeonato de Primera B 2020' (Transición, 4/12/2020 a fev/2021): 32 jogos casados com 1 ano de diferença (revisao/ARG3/jogos_es_saida.txt). Me
- ARG3-007 (media) A 2019/20 e o Transición 2020 numa edição só — 2019/20: Wikipédia es (lista da 3ª categoria e 'Primera B'): '2019-20 Cancelado sin definición' e '2020 (Torneo de transición): Almirante Brown, subcampeón No hubo'. A arg-2 do banco já separa '2019/20' (sem campeão) e '2020' (Ca
- ARG3-008 (media) A 2014: dois campeões — 2014 Grupo A; 2014 Grupo B: Wikipédia es 'Tercera categoría' e 'Primera B': 2014 'No hubo' campeão; ascendidos Chacarita, Los Andes e Villa Dálmine. Na arg-2 o Guilherme decidiu 2014 sem campeão (D-49 B) | SUGESTÃO: pergunta ARG3-D1 (recomendação: 
- ARG3-009 (media) A campeão de 1920 (Asociación) — 1920 Asociación: Wikipédia es 'Campeonato de Segunda División 1920': 'consagró campeón ... a Dock Sud, tras vencer a Huracán III en la final' (ref.: Biblioteca de la AFA, libro 43, p. 6 e 27-28); Dock Sud 1º da Zona Sul (14 J, 12-2-0); o
- ARG3-010 (media) C Reducido de 1997/98 com o ano errado — 1997/98: RSSSF arg3-98 'Playoff for the Second Promotion Place' ([Jul 26] ... [Aug 22]) vem depois do Clausura, que acaba em 18/07/1998; a final do título é 26/07 e 01/08/1998 | SUGESTÃO: mesmo dia e mês em 1998 (1998-07-26 a 199
- ARG3-011 (media) C W.O. e jogos abandonados contados errado — 1987/88; 1998/99; 2002/03; 2005/06: As tabelas da RSSSF e da Wikipédia es contam os dois placares 'allowed to stand' (Tristán 34 J 51:33; All Boys 22 J no Apertura), a derrota do Laferrere em 1987/88 (Atlanta 10-9-11) e a derrota dos dois em 2005/06 (Talle
- ARG3-012 (media) C jogos que faltam — 1988/89; 2011/12: Tabelas da RSSSF e da Wikipédia es: 1988/89 Morón 30 J 11-8-11 41:40 e Arsenal 30 J 6-10-14 31:40 (vitória do Morón por 3 gols a menos no pacote); 2011/12 Nueva Chicago 40 J 20-10-10 56:36 e Acassuso 40 J 43:47; a es tem
- ARG3-013 (media) B clube do Federal A na tabela de 2023 — 2023: Douglas Haig (Pergamino) é do Federal A (o pacote: 'CA Douglas Haig:2023', só esse jogo); plano de coleta 2.2: promoção contra outra divisão fora da tabela | SUGESTÃO: renomear a fase para 'Desempate do 3º acesso (contra
- ARG3-014 (media) D gols com autor que são texto da página — 2000/01; 2001/02; 2002/03; 2003/04; 2014: RSSSF arg3-01, arg3-02, arg3-03, arg3-04 e arg2015: são as linhas de nota e o 'Bye' da rodada, não gols | SUGESTÃO: apagar os 21 (lista em revisao/ARG3/gols_lixo.txt); fonte: as páginas citadas; mexer em: leitor de gols 
- ARG3-015 (media) C grupos errados em 1988/89 e 2005/06 — 1988/89; 2005/06: Wikipédia es 2005-06: Zona A = Temperley, Def. de Belgrano, Dep. Morón, Talleres (RE), Tristán Suárez, All Boys, Central Córdoba (R), Flandria, Laferrere, Sp. Italiano, Comunicaciones; Zona B = os outros 11; 2ª fase 'a u
- ARG3-016 (media) A/F nota de 1970 copiada da arg-2 — 1970: A D-26 é da 2ª divisão de 1970 (arg-2); o 3º nível de 1970 foi ganho pelo Talleres (RSSSF; Wikipédia es: Talleres (RdE), subcampeón Argentino de Quilmes) | SUGESTÃO: tirar a nota (OBS_EDICAO e OBS_CLASSIF do 1970); fonte
- ARG3-017 (baixa) A vices de 1902-1985 vazios — 1902 a 1985: A Wikipédia es 'Tercera categoría del fútbol argentino' dá o subcampeón de cerca de 60 delas (ex.: 1935 25 de Mayo, 1944 Argentino de Quilmes, 1959 Argentino de Quilmes, 1970 Argentino de Quilmes, 1980 Central Córdoba (R
- ARG3-018 (baixa) A designação dos times antigos (II, III, A) — 1904; 1905; 1907; 1908; 1911: Wikipédia es 'Tercera categoría': 1904 'Estudiantes IV', 1905 'Alumni II', 1907 'Atlanta', 1908 'Banfield', 1911 'Riachuelo II' (com link para o Club Sportivo Barracas: o Riachuelo se fundiu ao Sportivo Barracas em 1913,
- ARG3-019 (baixa) E cidades dos campeões antigos — 1910; 1922 Amateurs: Wikipédia es 'Tercera categoría': 'Instituto Americano II' com link para 'Instituto Americano de Adrogué'; 1922 AAmF 'Nacional (A)' com link para 'Club Atlético Nacional (Adrogué)'; a página do torneo de 1920 lista 'Naci
- ARG3-020 (baixa) C datas impossíveis copiadas da RSSSF — 1987/88; 1992/93; 1998/99; 2000/01; 2009/10; 2017/18: RSSSF arg3-88 'Round 21 [Dec 12]', arg3-93 'Round 8 [Dec 12]' (erros da página); Wikipédia es 2017-18: quartas em 5 e 6/05/2018 | SUGESTÃO: 2017/18 datas da es; 1998/99 29/09/1998; nas outras, data vazia (ou a da es quan
- ARG3-021 (baixa) F ordem das fases — 1993/94 a 1998/99; 2002/03; 2003/04; 2006/07; 2010/11; 2017/18; 2021 a 2025: Datas dos próprios jogos (varredura: 'fase fora de ordem', revisao/ARG3/varredura_saida.txt) | SUGESTÃO: ordem pela 1ª data de cada fase; fonte: o pacote; mexer em: coleta/arg-3/importar.py (ordem das fases)
- ARG3-022 (baixa) C texto da página nos campos do jogo — 2014; 1998/99; 2001/02; 2002/03: RSSSF arg2015 (linha 'Bye' da rodada e o estádio ao lado do placar) | SUGESTÃO: estádio na coluna estadio; apagar 'Bye' e 'Remaining'; fonte: a página; mexer em: coleta/arg-3/ler_rsssf.py
- ARG3-023 (baixa) F ficha e conferência — 2024; 1900-1985: banco local e tabelas_publicadas.csv (2 linhas por clube em 2024) | SUGESTÃO: formato vazio ou 'liga' sem jogos; uma tabela só em 2024; fonte: o pacote; mexer em: coleta/comum-sulamerica/documentar.py (seção 9), coleta/a
- ARG3-024 (baixa) D artilheiros possíveis com 2 fontes — 1999/00 a 2009/10: As páginas arg3-00 a arg3-09 da RSSSF têm 'Topscorers' e 31 fichas da Wikipédia es têm 'goleador' (ex.: 2004/05 Carlos Luna 24) | SUGESTÃO: artilheiro onde as duas se conferem (D-75); fonte: https://es.wikipedia.org/wiki
- ARG3-025 (baixa) C placares que as duas tabelas desmentem — 1986/87; 1993/94; 1997/98; 1999/00; 2000/01; 2001/02; 2003/04: revisao/ARG3/acha_jogo_saida.txt (candidatos que fecham as duas linhas); a coleta já registra como 'placar diferente em algum jogo do clube'. Sem 3ª fonte dos jogos antes de 2010 (ogol, Soccerway e transfermarkt não têm)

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

