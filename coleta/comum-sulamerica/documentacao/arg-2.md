# Segunda Divisão Argentina (`arg-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/arg-2/pacote/`, do código `coleta/arg-2/` e do relatório `docs/coleta/arg-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 143, de 1899 a 2026; 28 sem jogos.
- **Jogos:** 39168 (38809 com placar); **gols:** 108990; **gols com autor:** 25669 (24%); **cartões:** 45734.
- **Clubes:** 207; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 115 edições; **tabelas publicadas guardadas para conferência:** 2950 linhas.
- **No banco:** sim; **último commit do pacote:** 95cd0159e.
- **Observação da competição:** 2ª divisão argentina de 1899 a 2026 (2026 pela Wikipédia em espanhol, D-30), com o nome de cada época: Segunda División (1899-1910), Intermedia (1911-1926), Primera División B (1927-1932), Segunda División (1933-1948), Primera B (1949-1985), Nacional B (1986/87-1995/96), Primera B Nacional (1996/97-2018/19) e Primera Nacional (2019/20 em diante). Uma edição por título (lista de campeões da RSSSF): ligas rivais em 1912-1914, 1919-1926 e 1934; dois campeonatos em 1976; duas zonas em 2014. Times reservas campeões ou participantes entram como clube à parte ("<clube> (reservas)"). A AFA conta a história da Primera Nacional desde 1986/87; a Primera B antiga seguiu como Primera B Metropolitana (hoje a 3ª divisão).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão argentina (arg-2): uma por título, como na lista de campeões do segundo nível da RSSSF
(arg2champ.html, "Argentina - Second Level Champions and Winners").

Escopo (ok do Guilherme, 25/11/2026): a 2ª divisão de cada época, de 1899 a 2025, com o nome que a AFA deu em cada era:
- Segunda División (1899-1910), Intermedia (1911-1926), Primera División B (1927-1932), Segunda División (1933-1948),
  Primera B (1949-1985), Nacional B (1986/87-1995/96), Primera B Nacional (1996/97-2018/19) e Primera Nacional (2019/20 em
  diante). A AFA conta a história da Primera Nacional desde 1986/87; a Primera B antiga seguiu como Primera B Metropolitana
  (hoje a 3ª divisão).
- Ligas rivais (1912-1914 Asociación e Federación; 1919-1926 Asociación e Amateurs; 1934 Asociación e Liga): uma edição por
  liga. Em 1931-1933 a Liga profissional não teve 2ª divisão ("not played").
- Times reservas que jogaram a 2ª divisão (1902-1906, 1922-1923, 1934 Liga, 1935, 1936, 1939) entram como clube à parte,
  "<clube> (reservas)", sem somar títulos ao time principal. Nas páginas, a marca é "[R]" na tabela ou "II" no nome.
- 1948 e 2019/20: campeonatos abandonados, sem campeão (entram com os jogos que houve).
- 1976: dois campeonatos no ano, cada um com seu campeão (Platense e Lanús): duas edições. 2014: duas zonas, cada uma com seu
  campeão (Colón e Unión): duas edições.
Ficam de fora (outros torneios na mesma página): Torneo Preparación de 1937 e 1944 (sem título da 2ª divisão), Copa de Honor
de 1964 (sem acesso nem rebaixamento), o torneio de 1933 por duas vagas na 1ª divisão (na página de 1932), o Torneo Apertura
de 1986 e o playoff por uma vaga na Primera A de 1986/87 (transição para a Nacional B), os torneios de reclassificação da
Primera A de 1967-1970 (da 1ª divisão) e as promoções contra a 3ª divisão.

Cada edição diz onde estão os jogos: [(página da RSSSF, linha inicial, linha final)], com as linhas do texto puro
(rsssf_sul.texto). Linha final None: até o primeiro título de outra competição (FIM_PADRAO). Páginas: arg2-<ano> (1903-1905),
arg2-<aa> (1917-1985, 1986/87 = arg2-87 ... 2008/09 = arg2-09), arg2-2010 (2009/10); de 2010/11 em diante, a seção da
2ª divisão nas páginas anuais (arg2011 ... arg2025, em data/coleta/arg-1/rsssf/). Sem página: só campeão (e vice, quando
houver fonte). 2026 (ARG2-013, D-01 e D-30): a RSSSF ainda não tem; jogos e tabelas da Wikipédia em espanhol (Edicao.wiki).
```

**Edições:** 143, uma por título da lista de campeões do segundo nível da RSSSF (`arg2champ.html`): ligas rivais em 1912-1914 (Asociación x Federación), 1919-1926 (Asociación x Amateurs) e 1934 (Asociación x Liga); dois campeonatos em 1976; duas zonas em 2014, sem campeão (D-49: subiram os 5 primeiros de cada zona). 1948 e 2019/20 foram abandonados, sem campeão. 2025: campeão pela página da temporada (a lista vai até 2024). 2026 (ARG2-013, D-30): jogos e tabelas da Wikipédia em espanhol, conferidos com a ESPN (a RSSSF ainda não tem a temporada). 28 edições sem jogos: 25 só com o campeão (sem página da RSSSF: 1899-1902, 1906-1916, a Asociación de 1921-1926 e a Amateurs de 1919) e 3 com a tabela final (Amateurs de 1920 a 1922).

**Fontes:** RSSSF (uma página por temporada, `data/coleta/arg-2/rsssf/arg2-*.html`, 1903-2009/10; de 2010/11 em diante, a seção da 2ª divisão das páginas anuais em `data/coleta/arg-1/rsssf/`): base de jogos, fases, grupos, rodadas, datas e autores dos gols; as tabelas da página e o índice `arg2hist.html` são a conferência. ESPN (liga `arg.2`, de 2008 em diante; em 2007 ela só tem os jogos agendados, sem resultado): hora, estádio, público, gols com minuto e cartões. Wikipédia em inglês (Intermedia 1911-1926, Primera B Metropolitana 1899-1910 e 1927-1985, Primera Nacional 1986/87 em diante): segunda fonte do campeão e do vice. Wikipédia em espanhol: os jogos e as tabelas de 2026 (a RSSSF ainda não tem; `data/coleta/arg-2/wikipedia/es_2026.txt`).

**Regras:** o placar é o da RSSSF. O reducido (playoff pelo 2º acesso) é fase própria ("Reducido: ..."). A promoção contra a 1ª divisão ("Desempate da promoção (contra a 1ª divisão)") e os desempates de acesso, de vaga e de rebaixamento começam por "Desempate" e não contam na tabela; os clubes da 1ª divisão que só jogam a promoção ficam fora da classificação. Jogo suspenso que não foi repetido fica com o placar (as tabelas o contam); clube que abandonou o campeonato tem os jogos anulados (1931). A classificação é a tabela publicada quando ela fecha com todos os clubes; sem isso, calculada pela fase alcançada e pelos pontos da temporada regular; o campeão da lista fica em 1º e o vice da Wikipédia em 2º. Pontos por vitória: 2 até 1994/95 e 3 a partir de 1995/96. Divergências entre jogos e tabelas que ficam (quase todas de 1 gol ou de um jogo que falta na página) estão explicadas edição a edição.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 43.
- **Edições com alguma tabela divergente** (64; motivo no relatório, na edição): 1903, 1904, 1905, 1927, 1928, 1929, 1930, 1931, 1932, 1934 Asociación, 1934 Liga, 1935, 1936, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1947, 1948, 1949, 1952, 1953, 1955, 1956, 1957, 1959, 1960, 1961, 1962, 1964, 1965, 1966, 1970, 1971, 1973, 1975, 1976 1º, 1976 2º, 1977, 1978, 1981, 1982, 1983, 1985, 1991/92, 1993/94, 1996/97, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2004/05, 2006/07, 2009/10, 2011/12, 2012/13, 2015, 2016/17, 2025.
- **Edições sem tabela para conferir** (36): 1899, 1900, 1901, 1902, 1906, 1907, 1908, 1909, 1910, 1911, 1912 Asociación, 1912 Federación, 1913 Asociación, 1913 Federación, 1914 Asociación, 1914 Federación, 1915, 1916, 1917, 1918, 1919 Asociación, 1919 Amateurs, 1920 Asociación, 1920 Amateurs, 1921 Asociación, 1921 Amateurs, 1922 Asociación, 1922 Amateurs, 1923 Asociación, 1923 Amateurs, 1924 Asociación, 1924 Amateurs, 1925 Asociación, 1925 Amateurs, 1926 Asociación, 1926 Amateurs.
- **Edições com menos jogos que o esperado:** 2003/04 (389 de 390), 2021 (590 de 1167).
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 1928 (342 de 341), 1936 (567 de 561), 1939 (546 de 544), 1943 (308 de 306), 1956 (307 de 306), 2006/07 (395 de 394), 2007/08 (385 de 384), 2009/10 (385 de 384).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1890s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1900s | 10 | 137 | 100% | 0% | 61% | 21% | 0% | 0% | 3% | 0.0 |
| 1910s | 14 | 6 | 67% | 0% | 0% | 50% | 0% | 0% | 0% | 0.0 |
| 1920s | 17 | 870 | 100% | 0% | 99% | 1% | 0% | 0% | 0% | 0.0 |
| 1930s | 11 | 3232 | 100% | 0% | 100% | 1% | 0% | 0% | 0% | 0.0 |
| 1940s | 10 | 3549 | 100% | 0% | 100% | 2% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 2823 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 3102 | 100% | 0% | 99% | 4% | 0% | 0% | 0% | 0.0 |
| 1970s | 11 | 3260 | 100% | 0% | 100% | 2% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 4680 | 100% | 0% | 97% | 1% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 5339 | 84% | 0% | 96% | 0% | 0% | 0% | 11% | 0.0 |
| 2000s | 10 | 4054 | 97% | 19% | 97% | 23% | 22% | 0% | 83% | 1.1 |
| 2010s | 12 | 3997 | 100% | 93% | 99% | 94% | 92% | 0% | 95% | 5.1 |
| 2020s | 7 | 4119 | 100% | 97% | 97% | 97% | 97% | 0% | 99% | 5.1 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1899 a 1902: 0 clubes
- 1903 a 1904: 10 clubes
- 1905: 12 clubes
- 1906 a 1916: 0 clubes
- 1917: 3 clubes
- 1918: 2 clubes
- 1919 Asociación: 3 clubes
- 1919 Amateurs: 0 clubes
- 1920 Asociación: 3 clubes
- 1920 Amateurs a 1923 Asociación: 0 clubes
- 1923 Amateurs: 3 clubes
- 1924 Asociación: 0 clubes
- 1924 Amateurs: 2 clubes
- 1925 Asociación: 0 clubes
- 1925 Amateurs: 2 clubes
- 1926 Asociación: 0 clubes
- 1926 Amateurs: 3 clubes
- 1927: 18 clubes
- 1928: 19 clubes
- 1929 a 1931: 21 clubes
- 1932: 16 clubes
- 1933: 21 clubes
- 1934 Asociación: 20 clubes
- 1934 Liga: 17 clubes
- 1935 a 1936: 34 clubes
- 1937: 17 clubes
- 1938: 16 clubes
- 1939: 33 clubes
- 1940 a 1941: 18 clubes
- 1942: 17 clubes
- 1943: 18 clubes
- 1944 a 1946: 21 clubes
- 1947: 20 clubes
- 1948: 22 clubes
- 1949: 21 clubes
- 1950: 12 clubes
- 1951: 16 clubes
- 1952 a 1962: 18 clubes
- 1963: 17 clubes
- 1964: 24 clubes
- 1965: 23 clubes
- 1966: 22 clubes
- 1967: 21 clubes
- 1968: 19 clubes
- 1969: 17 clubes
- 1970: 16 clubes
- 1971: 15 clubes
- 1972: 17 clubes
- 1973: 19 clubes
- 1974 a 1976 1º: 20 clubes
- 1976 2º a 1977: 19 clubes
- 1978 a 1979: 18 clubes
- 1980: 20 clubes
- 1981 a 1986/87: 22 clubes
- 1987/88 a 1990/91: 25 clubes
- 1991/92: 24 clubes
- 1992/93 a 1995/96: 23 clubes
- 1996/97 a 1997/98: 32 clubes
- 1998/99: 33 clubes
- 1999/00: 34 clubes
- 2000/01: 30 clubes
- 2001/02: 25 clubes
- 2002/03 a 2012/13: 20 clubes
- 2013/14: 22 clubes
- 2014 Zona A a 2014 Zona B: 11 clubes
- 2015 a 2016: 22 clubes
- 2016/17: 23 clubes
- 2017/18 a 2018/19: 25 clubes
- 2019/20 a 2020: 32 clubes
- 2021: 35 clubes
- 2022 a 2023: 37 clubes
- 2024: 38 clubes
- 2025 a 2026: 36 clubes

**Pontos por vitória:**

- 1899 a 1994/95: 2
- 1995/96 a 2026: 3

**Nome oficial:**

- 1899 a 1910: Segunda División <ano>
- 1911: Intermedia <ano>
- 1912 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1912 Federación: Federación Argentina de Football – Intermedia <ano>
- 1913 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1913 Federación: Federación Argentina de Football – Intermedia <ano>
- 1914 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1914 Federación: Federación Argentina de Football – Intermedia <ano>
- 1915 a 1916: Intermedia <ano>
- 1917 a 1919 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1919 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1920 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1920 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1921 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1921 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1922 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1922 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1923 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1923 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1924 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1924 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1925 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1925 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1926 Asociación: Asociación Argentina de Football – Intermedia <ano>
- 1926 Amateurs: Asociación Amateurs de Football – Intermedia <ano>
- 1927 a 1930: Primera División B <ano>
- 1931 a 1932: Asociación Argentina de Football – Primera División B <ano>
- 1933 a 1934 Asociación: Asociación Argentina de Football – Segunda División <ano>
- 1934 Liga: Liga Argentina de Football – Segunda División <ano>
- 1935 a 1948: Segunda División <ano>
- 1949 a 1975: Primera B <ano>
- 1976 1º: Primera B <ano> – Primer Campeonato
- 1976 2º: Primera B <ano> – Segundo Campeonato
- 1977 a 1985: Primera B <ano>
- 1986/87 a 1995/96: Nacional B <ano>
- 1996/97 a 2013/14: Primera B Nacional <ano>
- 2014 Zona A: Primera B Nacional <ano> – Zona A
- 2014 Zona B: Primera B Nacional <ano> – Zona B
- 2015 a 2018/19: Primera B Nacional <ano>
- 2019/20: Primera Nacional <ano>
- 2020: Primera Nacional <ano> – Campeonato Transición
- 2021 a 2026: Primera Nacional <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1899 a 1902: mata-mata
- 1903 a 1904: 2 grupos + mata-mata
- 1905: 2 grupos + desempate + mata-mata
- 1906 a 1916: mata-mata
- 1917: pontos corridos + mata-mata
- 1918 a 1923 Asociación: mata-mata
- 1923 Amateurs: pontos corridos + mata-mata
- 1924 Asociación a 1926 Amateurs: mata-mata
- 1927 a 1930: pontos corridos
- 1931: pontos corridos + desempate
- 1932: pontos corridos
- 1933: 3 grupos + pontos corridos
- 1934 Asociación: 2 grupos + mata-mata
- 1934 Liga a 1937: pontos corridos
- 1938: pontos corridos + mata-mata
- 1939: pontos corridos + desempate + pontos corridos
- 1940 a 1947: pontos corridos
- 1948: 2 grupos + pontos corridos
- 1949 a 1956: pontos corridos
- 1957: pontos corridos + desempate
- 1958 a 1962: pontos corridos
- 1963: pontos corridos + desempate
- 1964: 2 grupos + desempate + pontos corridos
- 1965: pontos corridos
- 1966 a 1967: pontos corridos + mata-mata
- 1968 a 1973: pontos corridos
- 1974: 2 grupos + pontos corridos + mata-mata + pontos corridos
- 1975: pontos corridos + mata-mata
- 1976 1º: pontos corridos + desempate + pontos corridos
- 1976 2º: pontos corridos
- 1977 a 1978: pontos corridos + desempate
- 1979 a 1981: pontos corridos
- 1982 a 1985: pontos corridos + mata-mata
- 1986/87: pontos corridos + mata-mata + desempate
- 1987/88 a 1989/90: pontos corridos + mata-mata
- 1990/91: pontos corridos + mata-mata + desempate
- 1991/92 a 1994/95: pontos corridos + mata-mata
- 1995/96: pontos corridos + mata-mata + pontos corridos + mata-mata
- 1996/97: 4 grupos + desempate + 2 grupos + mata-mata + pontos corridos
- 1997/98: 2 grupos + mata-mata + 2 grupos
- 1998/99: pontos corridos + mata-mata
- 1999/00 a 2000/01: pontos corridos + mata-mata + desempate + mata-mata
- 2001/02: pontos corridos + mata-mata + desempate + 3 grupos
- 2002/03: pontos corridos + mata-mata + desempate + pontos corridos
- 2003/04 a 2005/06: pontos corridos + mata-mata + desempate + pontos corridos + mata-mata
- 2006/07: pontos corridos + mata-mata + desempate + pontos corridos
- 2007/08: pontos corridos + desempate
- 2008/09: pontos corridos
- 2009/10: pontos corridos + desempate
- 2010/11: pontos corridos
- 2011/12: pontos corridos + desempate
- 2012/13: pontos corridos
- 2013/14: pontos corridos + desempate
- 2014 Zona A a 2014 Zona B: pontos corridos + mata-mata
- 2015: pontos corridos + mata-mata + desempate
- 2016 a 2016/17: pontos corridos
- 2017/18 a 2018/19: pontos corridos + mata-mata
- 2019/20: 2 grupos
- 2020 a 2021: 2 grupos + mata-mata
- 2022: pontos corridos + mata-mata
- 2023: 2 grupos + mata-mata
- 2024: 2 grupos + mata-mata + desempate + mata-mata
- 2025 a 2026: 2 grupos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1903: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1904: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1905: Primeira fase (grupos, 2 grupos); Desempate do 2º lugar (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1917: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1919 Asociación: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1920 Asociación: Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1923 Amateurs: Primeira fase (liga); Final (mata_mata, ida_volta)
- 1926 Amateurs: Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1930: Primeira fase (liga); Fase final (liga)
- 1931: Fase única (liga); Desempate do 2º lugar (mata_mata, ida_volta)
- 1933: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1934 Asociación: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 1938: Primeira fase (liga); Final (mata_mata, ida_volta)
- 1939: Primeira fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico); Fase final (liga)
- 1948: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 1957: Fase única (liga); Desempate do rebaixamento (mata_mata, ida_volta)
- 1963: Fase única (liga); Desempate do acesso (liga)
- 1964: Primeira fase (grupos, 2 grupos); Desempate do acesso (liga); Fase final (liga)
- 1966: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1967: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1969: Primeira fase (liga); Fase final (liga)
- 1970: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1974: Torneo Preparación (grupos, 2 grupos); Copa Campeonato (grupos, 2 grupos); Grupo final do Torneo Preparación (liga); Grupo final da Copa Campeonato (liga); Reducido (mata_mata, jogo_unico); Fase final (liga)
- 1975: Fase única (liga); Reducido (mata_mata, jogo_unico)
- 1976 1º: Fase única (liga); Desempate da vaga (liga); Torneio de promoção (liga)
- 1976 2º: Fase única (liga); Grupo do rebaixamento (liga); Torneio de promoção (liga)
- 1977: Fase única (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1978: Fase única (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1981: Fase única (liga); Grupo do rebaixamento (liga)
- 1982: Fase única (liga); Grupo do rebaixamento (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1983: Fase única (liga); Grupo do rebaixamento (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1984: Fase única (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1985: Fase única (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1986/87: Fase única (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1987/88: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1988/89: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1989/90: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1990/91: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1991/92: Fase única (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1992/93: Primeira fase (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1993/94: Fase única (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1994/95: Fase única (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 1995/96: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 1996/97: Primeira fase (grupos, 4 grupos); Desempate do 4º lugar (liga); Grupo do rebaixamento (grupos, 2 grupos); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Fase final (liga)
- 1997/98: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (grupos, 2 grupos); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Fase final (grupos, 2 grupos)
- 1998/99: Primeira fase (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1999/00: Primeira fase (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2000/01: Primeira fase (liga); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2001/02: Apertura (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Clausura (grupos, 3 grupos)
- 2002/03: Apertura (liga); Reducido (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Clausura (liga)
- 2003/04: Apertura (liga); Reducido (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 2004/05: Apertura (liga); Reducido (mata_mata, ida_volta); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, jogo_unico); Clausura (liga); Final (mata_mata, ida_volta)
- 2005/06: Apertura (liga); Reducido (mata_mata, ida_volta); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Clausura (liga); Final (mata_mata, ida_volta)
- 2006/07: Apertura (liga); Reducido (mata_mata, ida_volta); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, jogo_unico); Clausura (liga)
- 2007/08: Fase única (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2009/10: Fase única (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2011/12: Fase única (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2013/14: Fase única (liga); Desempate do acesso (liga)
- 2014 Zona A: Fase única (liga); Reducido (mata_mata, jogo_unico)
- 2014 Zona B: Fase única (liga); Reducido (mata_mata, jogo_unico)
- 2015: Fase única (liga); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2017/18: Primeira fase (liga); Reducido: quartas de final (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2018/19: Primeira fase (liga); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2020: Primeira fase (grupos, 2 grupos); Reducido (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, jogo_unico); Reducido: final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (grupos, 2 grupos); Reducido: 1ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Fase única (liga); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, jogo_unico); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta)
- 2023: Primeira fase (grupos, 2 grupos); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: quartas de final (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: Primeira fase (grupos, 2 grupos); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Primeira fase (grupos, 2 grupos); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2026: Primeira fase (grupos, 2 grupos); Reducido: 1ª fase (mata_mata, jogo_unico); Reducido: 2ª fase (mata_mata, ida_volta); Reducido: semifinal (mata_mata, ida_volta); Reducido: final (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 99 edições
- RSSSF: 16 edições

**Observações das edições:**

- 1899: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1900: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1901: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1902: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1906: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1907: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1908: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1909: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1910: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1911: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1912 Asociación: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1912 Federación: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1913 Asociación: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1913 Federación: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1914 Asociación: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1914 Federación: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1915: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1916: sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- 1919 Amateurs: sem jogos: a página da RSSSF só traz a Intermedia da Asociación (só o campeão da lista)
- 1921 Asociación: sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)
- 1922 Asociación: sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)
- 1923 Asociación: sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)
- 1924 Asociación: sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)
- 1925 Asociación: sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)
- 1926 Asociación: sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)
- 1931: Retiro (o antigo Universal) e Argentino del Sud abandonaram o campeonato; os jogos deles foram anulados (a tabela não os conta)
- 1934 Liga: reservas dos clubes da Liga profissional junto com Quilmes e Tigre (melhor time de 2ª divisão: Quilmes)
- 1935: reservas dos clubes da 1ª divisão junto com os de 2ª divisão; campeão: os reservas do Estudiantes (melhor time de 2ª divisão: Defensores de Belgrano)
- 1936: reservas dos clubes da 1ª divisão junto com os de 2ª divisão; campeão: os reservas do Boca (melhor time de 2ª divisão: Sportivo Dock Sud)
- 1939: reservas dos clubes da 1ª divisão junto com os de 2ª divisão na 1ª fase; o título e o acesso saíram dos torneios de promoção e final, só com os de 2ª divisão
- 1948: campeonato interrompido pela greve dos jogadores e abandonado, sem campeão (o Argentinos Juniors liderava); a AFA devolveu à 1ª divisão os últimos rebaixados (Atlanta e Ferro Carril Oeste) e não houve rebaixamento
- 1963: Ferro Carril Oeste, Sarmiento, Unión e San Telmo empataram com 42 pontos e jogaram o desempate do acesso; ordem do 2º ao 4º pela tabela do desempate da RSSSF (2 Sarmiento, 3 Unión, 4 San Telmo, os três com 2 pontos; D-74 A); a página não diz o critério; pelo saldo do desempate seria o Unión
- 1970: Deportivo Morón foi o 1º da fase regular (30 rodadas); o título foi decidido no grupo final, com Ferro Carril Oeste campeão e Almirante Brown vice (D-26)
- 1976 1º: primeiro dos dois campeonatos de 1976, cada um com seu campeão e acesso
- 1976 2º: segundo dos dois campeonatos de 1976, com o grupo do rebaixamento do ano
- 2014 Zona A: torneio de transição de 2014 em duas zonas, sem campeão (D-49): subiram os 5 primeiros de cada zona (a RSSSF dá o Colón, 1º da Zona A, como campeão)
- 2014 Zona B: torneio de transição de 2014 em duas zonas, sem campeão (D-49): subiram os 5 primeiros de cada zona (a RSSSF dá o Unión, 1º da Zona B, como campeão)
- 2019/20: abandonado pela pandemia, sem campeão (Atlanta e San Martín de Tucumán lideravam as zonas)
- 2025: campeão pela final do 1º acesso (Gimnasia de Mendoza 1-1 Deportivo Madryn, 3-0 nos pênaltis); o 2º acesso, pelo reducido, foi do Estudiantes de Río Cuarto (a lista de campeões da RSSSF vai até 2024; campeão pela página da temporada)
- 2026: pela Wikipédia em espanhol (a RSSSF ainda não tem; D-30), conferida com a ESPN: campeão Godoy Cruz pela final do 1º acesso (Godoy Cruz 3-1 Tristán Suárez, em Córdoba, 15/11/2026); o 2º acesso, pelo reducido, foi do Deportivo Madryn (final contra o Colón, 1-1 e 3-2)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Banfield: 10
- Ferro Carril Oeste: 6
- Tigre: 5
- Lanús: 5
- Gimnasia La Plata: 4
- Argentinos Juniors: 4
- Rosario Central: 4
- Quilmes: 4
- Estudiantes: 3
- Huracán: 3
- Defensores de Belgrano: 3
- Boca Juniors (reservas): 3
- Chacarita Juniors: 3
- Olimpo: 3
- Barracas Athletic (reservas): 2
- River Plate: 2
- El Porvenir: 2
- Sportivo Dock Sud: 2
- Liberal Argentino: 2
- Honor y Patria: 2
- Nueva Chicago: 2
- Almagro: 2
- Atlanta: 2
- Sarmiento: 2
- Talleres: 2
- Instituto: 2
- Atlético Rafaela: 2
- Godoy Cruz: 2
- Atlético Tucumán: 2
- Aldosivi: 2
- Barracas Athletic: 1
- Belgrano Athletic (reservas): 1
- América (Argentina): 1
- Estudiantes de Buenos Aires (reservas): 1
- Nacional de Buenos Aires: 1
- Gimnasia de Buenos Aires: 1
- Racing Club: 1
- Floresta: 1
- Honor y Patria de Floresta: 1
- Sportivo Barracas: 1
- Eureka: 1
- Barracas Central: 1
- General Mitre: 1
- Palermo: 1
- Argentino del Sud: 1
- Excursionistas: 1
- Sportivo Balcarce: 1
- Talleres de Remedios de Escalada: 1
- Nacional de Adrogué: 1
- Colegiales: 1
- Ramsar: 1
- Bella Vista (Argentina): 1
- River Plate (reservas): 1
- Estudiantes (reservas): 1
- Argentino de Quilmes: 1
- Vélez Sarsfield: 1
- Central Córdoba de Rosario: 1
- Los Andes: 1
- Colón: 1
- Unión: 1
- All Boys: 1
- Temperley: 1
- Platense: 1
- Estudiantes de Buenos Aires: 1
- San Lorenzo: 1
- Deportivo Español: 1
- Deportivo Armenio: 1
- Deportivo Mandiyú: 1
- Chaco For Ever: 1
- Gimnasia de Jujuy: 1
- Huracán de Corrientes: 1
- Tiro Federal: 1
- San Martín de Tucumán: 1
- Arsenal de Sarandí: 1
- Belgrano: 1
- Independiente Rivadavia: 1
- Gimnasia de Mendoza: 1
- Sem campeão: 1948, 2014 Zona A, 2014 Zona B, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1899 | Banfield | — |
| 1900 | Banfield | — |
| 1901 | Barracas Athletic | — |
| 1902 | Belgrano Athletic (reservas) | — |
| 1903 | Barracas Athletic (reservas) | Estudiantes de Buenos Aires (time B) |
| 1904 | Barracas Athletic (reservas) | Alumni (reservas) |
| 1905 | América (Argentina) | Belgrano Athletic (reservas) B |
| 1906 | Estudiantes de Buenos Aires (reservas) | — |
| 1907 | Nacional de Buenos Aires | — |
| 1908 | River Plate | — |
| 1909 | Gimnasia de Buenos Aires | — |
| 1910 | Racing Club | — |
| 1911 | Estudiantes | — |
| 1912 Asociación | Ferro Carril Oeste | — |
| 1912 Federación | Tigre | — |
| 1913 Asociación | Huracán | — |
| 1913 Federación | Floresta | — |
| 1914 Asociación | Honor y Patria de Floresta | — |
| 1914 Federación | Defensores de Belgrano | — |
| 1915 | Gimnasia La Plata | — |
| 1916 | Sportivo Barracas | — |
| 1917 | Defensores de Belgrano | Vélez Sarsfield |
| 1918 | Eureka | Almagro |
| 1919 Asociación | Banfield | Del Plata |
| 1919 Amateurs | Barracas Central | — |
| 1920 Asociación | El Porvenir | Argentinos Juniors |
| 1920 Amateurs | General Mitre | — |
| 1921 Asociación | Sportivo Dock Sud | — |
| 1921 Amateurs | Palermo | — |
| 1922 Asociación | Boca Juniors (reservas) | — |
| 1922 Amateurs | Argentino del Sud | — |
| 1923 Asociación | Boca Juniors (reservas) | — |
| 1923 Amateurs | Liberal Argentino | Talleres de Remedios de Escalada |
| 1924 Asociación | Chacarita Juniors | — |
| 1924 Amateurs | Excursionistas | Talleres de Remedios de Escalada |
| 1925 Asociación | Sportivo Balcarce | — |
| 1925 Amateurs | Talleres de Remedios de Escalada | San Telmo |
| 1926 Asociación | Nacional de Adrogué | — |
| 1926 Amateurs | Honor y Patria | San Telmo |
| 1927 | El Porvenir | Argentino de Lomas |
| 1928 | Colegiales | Temperley |
| 1929 | Honor y Patria | Porteño |
| 1930 | Nueva Chicago | All Boys |
| 1931 | Liberal Argentino | All Boys |
| 1932 | Sportivo Dock Sud | Sportivo Balcarce |
| 1933 | Ramsar | 25 de Mayo |
| 1934 Asociación | Bella Vista (Argentina) | Los Andes |
| 1934 Liga | River Plate (reservas) | San Lorenzo (reservas) |
| 1935 | Estudiantes (reservas) | Independiente (reservas) |
| 1936 | Boca Juniors (reservas) | San Lorenzo (reservas) |
| 1937 | Almagro | Excursionistas |
| 1938 | Argentino de Quilmes | Quilmes |
| 1939 | Banfield | All Boys |
| 1940 | Argentinos Juniors | Sportivo Acassuso |
| 1941 | Chacarita Juniors | Colegiales |
| 1942 | Rosario Central | Excursionistas |
| 1943 | Vélez Sarsfield | Unión |
| 1944 | Gimnasia La Plata | Tigre |
| 1945 | Tigre | Argentino de Rosario |
| 1946 | Banfield | Gimnasia La Plata |
| 1947 | Gimnasia La Plata | Quilmes |
| 1948 | — | — |
| 1949 | Quilmes | Colón |
| 1950 | Lanús | Colón |
| 1951 | Rosario Central | Colón |
| 1952 | Gimnasia La Plata | Tigre |
| 1953 | Tigre | Atlanta |
| 1954 | Estudiantes | Argentinos Juniors |
| 1955 | Argentinos Juniors | Unión |
| 1956 | Atlanta | Central Córdoba de Rosario |
| 1957 | Central Córdoba de Rosario | Platense |
| 1958 | Ferro Carril Oeste | Nueva Chicago |
| 1959 | Chacarita Juniors | Quilmes |
| 1960 | Los Andes | Tigre |
| 1961 | Quilmes | Banfield |
| 1962 | Banfield | Platense |
| 1963 | Ferro Carril Oeste | Sarmiento |
| 1964 | Lanús | Platense |
| 1965 | Colón | Quilmes |
| 1966 | Unión | Argentino de Quilmes |
| 1967 | Defensores de Belgrano | Tigre |
| 1968 | Almagro | Nueva Chicago |
| 1969 | Ferro Carril Oeste | San Telmo |
| 1970 | Ferro Carril Oeste | Almirante Brown |
| 1971 | Lanús | Arsenal de Sarandí |
| 1972 | All Boys | Almirante Brown |
| 1973 | Banfield | Temperley |
| 1974 | Temperley | Unión |
| 1975 | Quilmes | San Telmo |
| 1976 1º | Platense | Lanús |
| 1976 2º | Lanús | Almirante Brown |
| 1977 | Estudiantes de Buenos Aires | Los Andes |
| 1978 | Ferro Carril Oeste | Almirante Brown |
| 1979 | Tigre | Deportivo Italiano |
| 1980 | Sarmiento | Atlanta |
| 1981 | Nueva Chicago | Quilmes |
| 1982 | San Lorenzo | Atlanta |
| 1983 | Atlanta | Chacarita Juniors |
| 1984 | Deportivo Español | Defensores de Belgrano |
| 1985 | Rosario Central | San Miguel (Argentina) |
| 1986/87 | Deportivo Armenio | Banfield |
| 1987/88 | Deportivo Mandiyú | Quilmes |
| 1988/89 | Chaco For Ever | Lanús |
| 1989/90 | Huracán | Quilmes |
| 1990/91 | Quilmes | Atlético Tucumán |
| 1991/92 | Lanús | Almirante Brown |
| 1992/93 | Banfield | Colón |
| 1993/94 | Gimnasia de Jujuy | Quilmes |
| 1994/95 | Estudiantes | Atlético Rafaela |
| 1995/96 | Huracán de Corrientes | Talleres |
| 1996/97 | Argentinos Juniors | Talleres |
| 1997/98 | Talleres | Belgrano |
| 1998/99 | Instituto | Chacarita Juniors |
| 1999/00 | Huracán | Quilmes |
| 2000/01 | Banfield | Quilmes |
| 2001/02 | Olimpo | Quilmes |
| 2002/03 | Atlético Rafaela | Argentinos Juniors |
| 2003/04 | Instituto | Almagro |
| 2004/05 | Tiro Federal | Gimnasia de Jujuy |
| 2005/06 | Godoy Cruz | Nueva Chicago |
| 2006/07 | Olimpo | San Martín de San Juan |
| 2007/08 | San Martín de Tucumán | Godoy Cruz |
| 2008/09 | Atlético Tucumán | Chacarita Juniors |
| 2009/10 | Olimpo | Quilmes |
| 2010/11 | Atlético Rafaela | Unión |
| 2011/12 | River Plate | Quilmes |
| 2012/13 | Rosario Central | Gimnasia La Plata |
| 2013/14 | Banfield | Defensa y Justicia |
| 2014 Zona A | — | — |
| 2014 Zona B | — | — |
| 2015 | Atlético Tucumán | Patronato |
| 2016 | Talleres | Chacarita Juniors |
| 2016/17 | Argentinos Juniors | Chacarita Juniors |
| 2017/18 | Aldosivi | Almagro |
| 2018/19 | Arsenal de Sarandí | Sarmiento |
| 2019/20 | — | — |
| 2020 | Sarmiento | Estudiantes de Río Cuarto |
| 2021 | Tigre | Barracas Central |
| 2022 | Belgrano | Instituto |
| 2023 | Independiente Rivadavia | Almirante Brown |
| 2024 | Aldosivi | San Martín de Tucumán |
| 2025 | Gimnasia de Mendoza | Deportivo Madryn |
| 2026 | Godoy Cruz | Tristán Suárez |

**Rebaixados marcados na classificação:** 118 em 54 edições (só onde a tabela publicada marca a queda); quem mais caiu: Defensores de Belgrano (5), Talleres de Remedios de Escalada (4), Sarmiento (4), Nueva Chicago (3), Argentino de Quilmes (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1936: Argentino de Quilmes -2
- 1942: Sportivo Alsina -10
- 1962: Newell's Old Boys -2
- 1965: Central Córdoba de Rosario -10
- 1971: Nueva Chicago -14
- 1973: Los Andes -16
- 1975: Tigre -6
- 1975: Sportivo Dock Sud -2
- 1988/89: Douglas Haig -2
- 1988/89: Chacarita Juniors -3
- 1989/90: Central Córdoba de Santiago del Estero -2
- 1990/91: Atlanta -8
- 1994/95: Unión -2
- 1995/96: Atlético Tucumán -3
- 1996/97: Atlético Rafaela -3
- 1996/97: San Martín de San Juan -4
- 1998/99: Deportivo Morón -5
- 1999/00: Banfield -3
- 1999/00: Cipolletti -3
- 2001/02: Quilmes -3
- 2006/07: Talleres -2
- 2007/08: Almagro -3
- 2007/08: Almirante Brown -18
- 2007/08: Nueva Chicago -18

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/arg-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 19)

- **arg2-01 · 911:** «Atlético  Tucumán» → «Atlético Tucumán»: espaço duplo no nome (o leitor cortava o visitante)
- **arg2-01 · 294:** «Defensa  y Justicia» → «Defensa y Justicia»: espaço duplo no nome: o mandante virava "y Justicia" e a linha não era lida (revisão de 23/12, item 7)
- **arg2-27 · 177:** «[Jan 8, 1932]» → «[Jan 8, 1928]»: erro de ano da página: o jogo é do fim da temporada de 1927, em 1928 (ARG2-004)
- **arg2-04 · 808:** «Huracán  (Buenos Aires)» → «Huracán (Buenos Aires)»: espaço duplo no nome
- **arg2-04 · 860:** «Huracán  (Buenos Aires)» → «Huracán (Buenos Aires)»: espaço duplo no nome
- **arg2-76 · 916:** «lp-lp» → «awd»: derrota dada aos dois ("awarded 0-1 to both teams"): resultado especial do tribunal
- **arg2-87 · 1431:** «Ch 1-0 CN ; CN 1-1 Ch ; G 2-2 Ch ; Ch 2-2 G ; CN 1-2 G ; G 3-2 CN» → «»: resumo dos jogos da temporada entre os três clubes do desempate (já contados na tabela)
- **arg2-02 · 23:** «8 Instituto» → «8.Instituto»: posição sem o ponto (" 8 Instituto"): o leitor quebrava a tabela e perdia a linha
- **arg2-02 · 27:** «12 Atlético Rafaela» → «12.Atlético Rafaela»: posição sem o ponto (" 8 Instituto"): o leitor quebrava a tabela e perdia a linha
- **arg2-02 · 780:** «8 Instituto» → «8.Instituto»: posição sem o ponto (" 8 Instituto"): o leitor quebrava a tabela e perdia a linha
- **arg2-02 · 784:** «12 Atlético Rafaela» → «12.Atlético Rafaela»: posição sem o ponto (" 8 Instituto"): o leitor quebrava a tabela e perdia a linha
- **arg2-02 · 975:** «3 Instituto» → «3.Instituto»: posição sem o ponto (" 8 Instituto"): o leitor quebrava a tabela e perdia a linha
- **arg2-02 · 1158:** «4 Atlético Rafaela» → «4.Atlético Rafaela»: posição sem o ponto (" 8 Instituto"): o leitor quebrava a tabela e perdia a linha
- **arg2017 · 1985:** «0-1                                        abandoned at 0-0 in 78m, awarded» → «0-1      Club Atlético All Boys   [abandoned at 0-0 in 78m, awarded on Jul 14]»: o visitante (All Boys) e a data da decisão estão na linha de baixo da página
- **arg2017 · 1986:** «0-0      Club Atlético All Boys            on Jul 14, Pedro Mutio, Paraná, E» → «»: continuação da linha de cima (já juntada)
- **arg2-39 · 45:** «[R]» → «»: o "[R]" do Talleres (RE) está errado: é o time principal, que joga o Promotion Tournament (ARG2-005)
- **arg2-39 · 875:** «[R]» → «»: o "[R]" do Talleres (RE) está errado: é o time principal, que joga o Promotion Tournament (ARG2-005)
- **arg2024 · 2318:** linha de «CSyD Madryn» apagada: linha repetida: Madryn 0-0 San Miguel é um jogo só (ARG2-008)
- **arg2024 · 2321:** linha de «CA All Boys» apagada: linha repetida: All Boys 1-1 Colón é um jogo só (ARG2-008)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 61)

- **2016/17 · arg2017:1985:** [decidido fora de campo] abandonado aos 78' com 0-0; o tribunal deu 0-1 contra o Paraná e 0-0 para o All Boys (nota da página): a tabela conta derrota para um e empate para o outro
- **2018/19 · arg2019:1447:** [vale o placar de campo] Sarmiento 2-0 Arsenal suspenso aos 81' com 1-0 e completado em 14/11 (os 9 minutos restantes): vale o 2-0, que a tabela conta
- **1938 · arg2-38:62:** [gm = 2, gv = 7] Sportivo Acassuso 2-7 Argentino de Quilmes, como diz a Wikipédia em espanhol (a página da RSSSF dá 0-6): só assim a tabela publicada da página fecha com os jogos (Acassuso 67-69 e Argentino de Quilmes 89-50) (ARG2-012)
- **1938 · arg2-38:259:** [gm = 6, gv = 1] All Boys 6-1 Temperley, como diz a Wikipédia em espanhol (a página da RSSSF dá 6-0): só assim a tabela publicada da página fecha com os jogos (All Boys 75-50 e Temperley 65-77) (ARG2-012)
- **1955 · arg2-55:336:** [gm = 3, gv = 1] Almagro 3-1 Temperley, como diz a Wikipédia em espanhol (a página da RSSSF dá 3-0): só assim a tabela publicada da página fecha com os jogos (Almagro 61-86 e Temperley 71-77) (ARG2-012)
- **1955 · arg2-55:344:** [gm = 0, gv = 3] Colón 0-3 Sarmiento, como diz a Wikipédia em espanhol (a página da RSSSF dá 0-2): só assim a tabela publicada da página fecha com os jogos (Sarmiento 56-49; o Colón (59-63) só fecha com esta troca e a de El Porvenir 2-0 Colón juntas) (ARG2-012)
- **1955 · arg2-55:529:** [gm = 2, gv = 0] El Porvenir 2-0 Colón, como diz a Wikipédia em espanhol (a página da RSSSF dá 3-0): só assim a tabela publicada da página fecha com os jogos (El Porvenir 71-47; o Colón (59-63) só fecha com esta troca e a de Colón 0-3 Sarmiento juntas) (ARG2-012)
- **2026 · wiki-es_2026:3714:** [obs = abandonado (ESPN, jogo 401844023: "STATUS_ABANDONED"); o placar valeu (a tabela da Zona B da Wikipédia em espanhol fecha com o 1-3) (RC5-149), gols = [('m', 'Juan Sánchez Sotelo', 11, 'normal', 'ESPN'), ('v', 'Francisco Ramírez', 15, 'normal', 'ESPN'), ('v', 'Agustín Baldi', 57, 'normal', 'ESPN'), ('v', 'Alejandro Molina', 74, 'normal', 'ESPN')]] Güemes 1-3 Tristán Suárez (03/08/2026): abandonado segundo a ESPN; o placar valeu (a tabela da Zona B fecha); autores pelos lances da ESPN, que fecham com o 1-3 (RC5-149)
- **2026 · wiki-es_2026:5615:** [obs = suspenso aos 81' (36' do 2º tempo) com 3-1, por agressão ao goleiro visitante; o Tribunal de Disciplina da AFA deu o jogo por terminado com esse placar (Wikipédia em espanhol) (RC5-149), gols = [('m', 'Fernando Bersano', 20, 'normal', 'Wikipédia (es)'), ('m', 'Nazareno Solís', 48, 'normal', 'Wikipédia (es)'), ('m', 'Luis Silba', 63, 'penalti', 'Wikipédia (es)'), ('v', 'Brian Orosco', 75, 'penalti', 'Wikipédia (es)')]] Deportivo Madryn 3-1 Deportivo Maipú (14/11/2026, reducido): suspenso aos 81' com 3-1; o Tribunal de Disciplina da AFA deu o jogo por terminado com esse placar (es); autores pela es (RC5-149)
- **1965 · arg2-65:149:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:148:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:147:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:145:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:143:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:142:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:140:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:141:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:139:** [data = 1965-04-10, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 10/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:146:** [data = 1965-04-11, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 11/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 11/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:144:** [data = 1965-04-11, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 11/04/1965 (a RSSSF dá 17/04/1965) (ARG2-012)] data 11/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- **1965 · arg2-65:166:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:165:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:164:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:163:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:162:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:160:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:159:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:158:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:157:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:156:** [data = 1965-04-17, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 17/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:161:** [data = 1965-04-18, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 18/04/1965 (a RSSSF dá 24/04/1965) (ARG2-012)] data 18/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- **1965 · arg2-65:183:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:182:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:181:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:180:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:178:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:176:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:175:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:174:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:173:** [data = 1965-04-24, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 24/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:179:** [data = 1965-04-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 25/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 25/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:177:** [data = 1965-04-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 25/04/1965 (a RSSSF dá 28/04/1965) (ARG2-012)] data 25/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- **1965 · arg2-65:721:** [data = 1965-11-09, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 09/11/1965 (a RSSSF dá 10/11/1965) (ARG2-012)] data 09/11/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 10/11/1965 (ARG2-012)
- **1965 · arg2-65:821:** [data = 1965-12-15, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou): 15/12/1965 (a RSSSF dá 14/12/1965) (ARG2-012)] data 15/12/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 14/12/1965 (ARG2-012)
- **1970 · arg2-70:254:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:255:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:256:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:257:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:258:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:259:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:260:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:261:** [data = 1970-07-25, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 25/07/1970 (a RSSSF dá 27/07/1970) (ARG2-012)] data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- **1970 · arg2-70:502:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **1970 · arg2-70:503:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **1970 · arg2-70:504:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **1970 · arg2-70:505:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **1970 · arg2-70:692:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **1970 · arg2-70:693:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **1970 · arg2-70:694:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **1970 · arg2-70:695:** [data = 1970-11-07, obs = data pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11): 07/11/1970 (a RSSSF dá 05/11/1970) (ARG2-012)] data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- **2023 · arg2023:1785:** [data = 2023-09-03, obs = data pela Wikipédia em espanhol e pela ESPN (jogo 670386: 03/09/2023, 15h30): 03/09/2023 (a RSSSF dá 02/09/2023) (ARG2-012)] data 03/09/2023 pela Wikipédia em espanhol e pela ESPN (jogo 670386: 03/09/2023, 15h30); a RSSSF dá 02/09/2023 (ARG2-012)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 15)

- **2016/17:** Paraná x All Boys (27/06/2017): abandonado aos 78' com 0-0; o tribunal deu derrota de 0-1 ao Paraná e empate de 0-0 ao All Boys. O pacote guarda o jogo como 0-1 (awd); a tabela publicada dá ao All Boys um empate, e não uma vitória, desse jogo (1 linha de diferença que fica).
- **1963:** desempate do acesso (Ferro Carril Oeste, Sarmiento, Unión e San Telmo, todos com 42): ordem do 2º ao 4º pela tabela do desempate da RSSSF (arg2-63, D-74 A): 2 Sarmiento (vice), 3 Unión, 4 San Telmo, os três com 2 pontos; a página não diz o critério; pelo saldo do desempate seria o Unión (+1; San Telmo -2, Sarmiento -4)
- **1938:** placar da RSSSF fica (ARG2-012): Quilmes 1-1 Argentino de Quilmes (es: 0-1): com o placar da RSSSF as linhas dos dois clubes fecham com a tabela publicada; com o da es, não
- **1945:** placar da RSSSF fica (ARG2-012): All Boys 1-5 Argentinos Juniors (es: 0-4) e Central Córdoba (Rosario) 5-1 Los Andes (es: 3-1): com os placares da RSSSF as linhas dos quatro clubes fecham com a tabela publicada; com os da es, não
- **1955:** placar da RSSSF fica (ARG2-012): Central Córdoba (Rosario) 2-1 Argentino de Quilmes (es: 2-2), Sarmiento 1-4 Nueva Chicago (es: 0-3), Sarmiento 2-1 Banfield (es: 2-3), Unión 1-0 Nueva Chicago (es: 2-1), Sarmiento 1-1 Argentino de Quilmes (es: 2-0), Unión 7-0 Dock Sud (es: 6-0) e Talleres (RE) 3-2 Dock Sud (es: 4-2): nenhuma destas trocas, sozinha ou junto com as outras, faz a tabela publicada fechar melhor (sobra 1 gol de diferença em Unión, Talleres, Central Córdoba, Argentino de Quilmes e Banfield); Temperley x Banfield (2-2 em campo) e Nueva Chicago x Argentinos Juniors (1-1 em campo) ficam com a decisão do tribunal, que a es não mostra
- **1965:** placar da RSSSF fica (ARG2-012): Sarmiento 1-4 Deportivo Morón (es: 0-1): com o placar da RSSSF as linhas dos dois clubes fecham com a tabela publicada; com o da es, não. Das 68 datas diferentes de 1965, 35 vão para a da es, que o sitio do Almagro confirma (rodadas 6, 7 e 8 inteiras, uma semana antes da RSSSF, e dois jogos do Almagro; 29/12/2026); as outras 33 (quase todas de 1 dia: sábado x domingo) ficam com a RSSSF, sem 3ª fonte, com a nota no jogo
- **1970:** placar da RSSSF fica (ARG2-012): San Telmo 4-2 Defensores de Belgrano (es: 4-3), Deportivo Morón 1-0 Excursionistas (es: 2-0), Defensores de Belgrano 3-1 Liniers (es: 5-2) e Deportivo Español 0-0 Comunicaciones (es: 2-2): com os placares da RSSSF a tabela da 1ª fase fecha (menos 1 gol do Defensores, que a outra tabela da página confirma); com os da es, não
- **1975:** placar da RSSSF fica (ARG2-012): Tigre 3-1 Lanús (es: 2-1) e Sarmiento 4-3 Dock Sud (es: 3-0): com os placares da RSSSF as linhas fecham com a tabela publicada; com os da es, não. Nueva Chicago x Flandria (2-0 em campo), Central Córdoba (Rosario) x Dock Sud e San Telmo x Sarmiento (W.O.; a es dá 2-1 e 3-1) ficam com a decisão da página
- **1985:** placar da RSSSF fica (ARG2-012): Talleres (RE) x Deportivo Italiano (1-0 na es): fica a decisão do tribunal da página
- **1990/91:** placar da RSSSF fica (ARG2-012): Almirante Brown 3-1 Deportivo Morón (es: 3-0): com o placar da RSSSF a tabela publicada fecha; com o da es, não
- **2015:** placar da RSSSF fica (ARG2-012): Sportivo Belgrano 2-1 Gimnasia de Jujuy (es: 3-0; a ESPN também dá 2-1): com o placar da RSSSF a tabela publicada fecha; com o da es, não
- **2026:** jogos e tabelas das zonas pela Wikipédia em espanhol ("Campeonato de Primera Nacional 2026", baixada em 23/12/2026 para data/coleta/arg-2/wikipedia/es_2026.txt): 670 jogos (648 das zonas, com 36 interzonais, a final do título e 21 do reducido); as tabelas das duas zonas fecham com os jogos (ARG2-013)
- **2026:** segunda fonte: a ESPN (liga arg.2, 670 jogos): 668 casados com o mesmo placar e a mesma data; os outros 2 (Güemes 1-3 Tristán Suárez, 03/08, e Deportivo Madryn 3-1 Deportivo Maipú, 14/11, reducido) estão na ESPN com o mesmo placar e a situação "abandonado"/"suspenso"; o placar valeu (a tabela da Zona B fecha com ele e o Madryn seguiu no reducido)
- **2026:** rebaixados (4) pela legenda das tabelas da Wikipédia: Acassuso e San Miguel (Zona A), Nueva Chicago e Güemes (Zona B)
- **2026:** conferir com a RSSSF quando ela publicar a temporada (D-30)

### Identidade dos clubes

Regras em `coleta/arg-2/clubes_arg2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão argentina: os do arg-1 e da arg-copa (coleta/arg-copa/clubes_copa.py, que já inclui as regras do
arg-1) mais os que só jogaram o acesso. As regras daqui vêm antes e casam o nome inteiro (as do arg-1 casam o começo do
nome e confundem, no acesso, "Gimnasia y Esgrima (Lanús)" com o Gimnasia La Plata, "Racing Club de Córdoba" com o Racing
Club, "Ferro Carril Oeste (G.Pico)" com o Ferro de Buenos Aires...).

Reservas: "<nome> [R]" (marca da tabela, ler_rsssf) e "<nome> II" viram "<clube> (reservas)", clube à parte (escopo de
25/11/2026). Em 1905, o "B" de um clube que tinha dois times na 2ª divisão vira "<clube> (time B)".

Identidades decididas (com o motivo):
- "Unión" de 1928-1932 é o Unión de Caseros (a página escreve "Unión (Caseros)" nas tabelas); de 1940 em diante, o de Santa Fe;
  "Unión (San Juan)" (1986) é o Unión de Villa Krause (Rawson, San Juan).
- "Retiro" (1928-1931) é o antigo Universal ("Universal was renamed Retiro", arg2-28), a mesma linhagem do arg-1.
- "Nacional" de 1927-1931 é o Nacional de Adrogué (campeão da Intermedia da Asociación em 1926); o "Nacional" das tabelas
  da Intermedia da Amateurs (1923-1926) é outro clube (o de Adrogué jogava a outra liga): "Nacional (Asociación Amateurs)".
- "Liniers" de 1933 em diante é o Social y Deportivo Liniers (fundado em 1931; Primera B 1968-1970 pela Wikipédia); o da
  Amateurs de 1923-1926, anterior à fundação, é outro: "Liniers (Asociación Amateurs)". Do mesmo jeito "Rivadavia" (Amateurs).
- "San Martín" de 1924-1930 é o General San Martín do arg-1 (Buenos Aires); de 2000 em diante, o de Tucumán ("San Martín
  (San Miguel de Tucumán)", campeão de 2007/08).
- "Tiro Federal" (1944-1953 e 2003-2011) é o Tiro Federal de Rosario nos dois períodos (os clubes de Rosario jogaram a 2ª
  divisão de 1939 a 1949; a lista de campeões dá "Tiro Federal Argentino (Rosario)" em 2004/05).
- "Almirante Brown (A)", "Brown (Arr.)" (1997-2002) é o Almirante Brown de Arrecifes; o de Isidro Casanova é o "Almirante Brown".
- "Gimnasia (ER)", "Gimnasia y Esgrima (CU)" é o de Concepción del Uruguay; "Gimnasia y Esgrima (Lanús)" (1930-1934) é o de
  Lanús, outro clube; "Gimnasia y Esgrima" sem cidade de 2000 em diante é o de Jujuy.
- "Asociación Atlética Estudiantes" (2019-2025) é o Estudiantes de Río Cuarto.
```

## 8. O que não deu para coletar

- **Fora do pacote:** Torneo Preparación de 1937 e 1944, Copa de Honor de 1964, o torneio de 1933 por duas vagas na 1ª divisão (página de 1932), o Torneo Apertura de 1986 e o playoff por uma vaga na Primera A de 1986/87 (transição), os torneios de reclassificação da Primera A (1967-1970) e os playoffs contra a 3ª divisão ("Playoff to confirm participation in Nacional B" de 1987/88 a 1991/92, o torneio de reclassificação de 1995/96 e os "Promotion/Relegation Playoff" de 2ª x 3ª de 1997/98 a 2007/08 e de 2011/12).
- **Edições sem jogos** (28): 1899, 1900, 1901, 1902, 1906, 1907, 1908, 1909, 1910, 1911, 1912 Asociación, 1912 Federación, 1913 Asociación, 1913 Federación, 1914 Asociación, 1914 Federación, 1915, 1916, 1919 Amateurs, 1920 Amateurs, 1921 Asociación, 1921 Amateurs, 1922 Asociación, 1922 Amateurs, 1923 Asociación, 1924 Asociación, 1925 Asociación, 1926 Asociación.
- **Décadas com menos da metade dos gols com autor:** 1900s, 1910s, 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1900s, 1910s, 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 25/11 e 02/12/2026 (fase 3 do plano único, 1ª 2ª divisão pelo ranking FIFA). No banco desde 02/12 (agente 1); a promoção contra a 1ª divisão virou fase de desempate no mesmo dia (b2412889).
- 1970: Ferro Carril Oeste campeão e Almirante Brown vice (D-26, 04/12); o Deportivo Morón, que a lista da RSSSF dá como campeão, com a nota de 1º da fase regular.
- 2026 (ARG2-013, 23/12/2026): a temporada inteira pela Wikipédia em espanhol (a RSSSF ainda não tem a 2ª divisão de 2026; D-30), 670 jogos, com a ESPN de prova (668 iguais em placar e data); campeão Godoy Cruz, vice Tristán Suárez.
- ARG2-012 (23/12/2026): 5 placares trocados pela Wikipédia em espanhol (1938: 2; 1955: 3), onde só ela fecha a tabela publicada; nos outros 25, fica a RSSSF (explicado). As 104 datas diferentes da amostra não foram tratadas.
- 1906: a RSSSF dá o título aos reservas do Estudiantes (Buenos Aires); a Wikipédia, ao Estudiantes. Ficou o da RSSSF.
- 28 edições sem jogos: 25 só com o campeão (sem página da RSSSF: 1899-1902, 1906-1916, Asociación de 1921-1926 e Amateurs de 1919) e 3 só com a tabela (Amateurs de 1920 a 1922). Pré-1927 com jogos só parciais (tabelas e finais). Fonte que resolveria: jornais da época.
- Divergências que ficam: quase todas de 1 gol ou de um jogo que falta na página (explicadas edição a edição no relatório); sem 3ª fonte antes de 2008 (a ESPN de 2007 só tem os jogos agendados).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/arg-2.md`):

- ARG2-012 (media) C placares e datas (amostra) — 1938, 1945, 1955, 1965, 1970, 1975, 1985, 1990/91, 2005/06, 2015, 2023: Wikipédia es (temporadas) x RSSSF (base do pacote); a es cita a RSSSF em parte, então não decide sozinha. | SUGESTÃO: conferir as 30 linhas numa 3ª fonte (jornais El Gráfico/Clarín, BDFA) antes de mexer; lista em revisao
- RC5-421 (baixa) C observação em inglês — vários (arg-1, arg-2, arg-3): as páginas da RSSSF | SUGESTÃO: quando a nota em português existe, tirar o texto em inglês (ou traduzir: 'suspenso aos 42 min'); fonte: as páginas; mexer em: coleta/comum-sulamerica/rsssf_sul.py (nota dos jogos suspensos
- RC5-474 (alta) A pódio (3º) / B classificação: jogo anulado contado como W.O. — 1932: RSSSF arg2-32 (data/coleta/arg-2/rsssf/arg2-32.html): '25 de Mayo wp-lp Sportsman [annulled]' e a nota 'Sportsman lost affiliation and forfeited 25 matches'; a Table da página: 3. Acassuso 24 15-4-5 46:25 34; 4. 25 de Ma
- RC5-477 (baixa) B classificação (ordem abaixo do pódio contra a página) — 1971: RSSSF arg2-71 (Table, l.25): '7. Almirante Brown 28 8 11 9 32 35 27 / 8. Deportivo Morón 28 9 9 10 26 27 27' (D-263: a tabela da página quando houver) | SUGESTÃO: a ordem da página; mexer em: coleta/arg-2 (ordem da class

## 10. Arquivos e comandos

Código em `coleta/arg-2/`:

| Arquivo | O que faz |
|---|---|
| `baixar_espn.py` | Baixa o placar diário da ESPN (liga arg.2) para data/coleta/arg-2/espn/arg.2_<ano>.json (cópia do baixar_espn.py da |
| `campeoes_wiki.py` | Campeão e vice da 2ª divisão argentina pela Wikipédia em inglês (segunda fonte do campeão e do vice). |
| `clubes_arg2.py` | Clubes da 2ª divisão argentina: os do arg-1 e da arg-copa (coleta/arg-copa/clubes_copa.py, que já inclui as regras do |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão argentina (arg-2): uma por título, como na lista de campeões do segundo nível da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão argentina, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão argentina e grava o pacote em data/coleta/arg-2/pacote/ e o relatório em docs/coleta/arg-2.md. |
| `ler_rsssf.py` | Lê o trecho de cada edição nas páginas da RSSSF com o leitor comum (rsssf_sul): as da 2ª divisão em |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol e com a ESPN. |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação da página da Wikipédia em espanhol de uma temporada da arg-2 que a RSSSF ainda não traz |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/arg-2/wikipedia/es_<chave>.txt) das temporadas da Primera Nacional que a |

- Fontes baixadas: `data/coleta/arg-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/arg-2/pacote/`; relatório: `docs/coleta/arg-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/arg-2/baixar_espn.py
python coleta/arg-2/importar.py
python coleta/arg-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py arg-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

