# Campeonato Arubano (`aru-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/aru-1/pacote/`, do código `coleta/aru-1/` e do relatório `docs/coleta/aru-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 89, de 1930/31 a 2025/26; 45 sem jogos.
- **Jogos:** 2485 (2414 com placar); **gols:** 8715; **gols com autor:** 801 (9%); **cartões:** 0.
- **Clubes:** 49; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 88 edições; **tabelas publicadas guardadas para conferência:** 642 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga da A.V.B. (Arubaanse Voetbal Bond) de 1930/31 (o Escudo Rodger) a 2025/26 (a Division di Honor), uma edição por título da lista de campeões da RSSSF (87 títulos, com o vice; 1944 com o campeão desconhecido), e 1933/34 e 2019/20, abandonados sem campeão. De 1960 a 1985 o campeão e o vice iam para a Kopa Antiano das Antilhas Holandesas; até 1974 pontos corridos, depois fase regular e playoffs. Até 2002 muitos anos só com o campeão, só com a tabela ou com parte dos jogos; de 2003/04 em diante os jogos das páginas da RSSSF. A LIPROF de 1990 (liga dissidente) e o Torneo AVB 2021 ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Aruba (aru-1), uma por título, como na lista de campeões da RSSSF (tablesa/arubachamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 87 títulos da A.V.B. de 1930/31 a 2025/26 (1944 com o campeão
desconhecido: Aruba Juniors ou Hollandia) e os 2 campeonatos abandonados sem campeão (1933/34 e 2019/20), 89 edições:

- 1930/31 a 1959: o Escudo Rodger (Captain R. Rodger Shield; a de 1930/31 é anterior à fundação da A.V.B., em 1932);
- 1960 a 1985: o campeão e o vice de Aruba iam para a Kopa Antiano (Antilhas Holandesas); de 1959 a 1984 a liga de Aruba
  está numa seção das páginas das Antilhas (tablesn/nedantAA.html, "Aruba <temporada>"; aruba64, aruba67 e aruba68 também
  são páginas das Antilhas);
- 1986 a 2025/26: o campeonato depois do "status aparte" (a A.V.B. na FIFA desde 1988); até 1974 pontos corridos, de 1975 em
  diante fase regular e playoffs (Buelta di 6, Calle 6/Gold League, Calle 4, final);
- ficam de fora a LIPROF de 1990 (a liga dissidente semiprofissional, em itálico na lista: aruba90.html#liprof), o Torneo
  AVB 2021 (não oficial), o futebol da refinaria de Lago (aruba4856lago), a Kopa Antiano, as copas, as divisões de baixo, a
  repescagem contra os clubes da 2ª divisão e a 2026/27 (em andamento).
```

**Edições:** 89, uma por título da A.V.B., como a lista de campeões da RSSSF (`arubachamp.html`, 87 títulos de 1930/31 a 2025/26, com o vice; 1944 com o campeão desconhecido, Aruba Juniors ou Hollandia), e 1933/34 e 2019/20, abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): as três eras da lista (o Escudo Rodger, 1930/31 a 1959; a era das Antilhas, 1960 a 1985, com a liga de Aruba nas páginas das Antilhas Holandesas, `nedantAA.html`; e o campeonato depois do status aparte, 1986 a 2025/26). Ficam de fora a LIPROF de 1990 (a liga dissidente, em itálico na lista), o Torneo AVB 2021 (não oficial), o futebol da refinaria de Lago (`aruba4856lago.html`), a Kopa Antiano, as copas, as divisões de baixo, a repescagem contra os clubes da 2ª divisão (Silver League, Promotion/Relegation) e a 2026/27, em andamento.

**Clubes:** nomes e identidades no começo de `coleta/aru-1/clubes_aru.py` (Racing Club Aruba = R.C.A. = RCA Solito; Deportivo Nacional = Nacional; Juventud Tanki Leendert = JTL; Independiente Caravel e o Independiente Porto Caravel, da fusão de 2018/19, separados...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 25.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (64): 1930/31, 1933/34, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1948, 1949, 1951, 1952/53, 1953/54, 1955/56, 1956, 1957, 1958, 1959, 1960, 1961, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1969/70, 1970/71, 1971/72, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2004/05, 2011/12, 2019/20.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 18): 1933/34, 1975, 1977, 1978, 1981, 1983, 1984, 1990, 1991, 1993, 1994, 1998, 1999, 2000, 2001, 2002, 2004/05, 2011/12.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2010/11 (105 de 104), 2022/23 (83 de 82).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 5 | 42 | 88% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 10 | 23 | 91% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 36 | 97% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 56 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 9 | 23 | 100% | 0% | 52% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 84 | 100% | 0% | 61% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 99 | 42% | 0% | 9% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 799 | 86% | 0% | 90% | 0% | 0% | 0% | 23% | 0.0 |
| 2010s | 10 | 890 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 433 | 100% | 0% | 99% | 0% | 0% | 0% | 10% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1930/31: 0 clubes
- 1933/34: 9 clubes
- 1934/35: 6 clubes
- 1938 a 1941: 0 clubes
- 1942: 5 clubes
- 1943 a 1946: 0 clubes
- 1947: 8 clubes
- 1948: 0 clubes
- 1949: 7 clubes
- 1950: 6 clubes
- 1951: 8 clubes
- 1952/53: 0 clubes
- 1953/54: 10 clubes
- 1954 a 1955/56: 5 clubes
- 1956: 7 clubes
- 1957: 0 clubes
- 1958 a 1961: 6 clubes
- 1962/63 a 1970/71: 8 clubes
- 1971/72: 0 clubes
- 1973: 8 clubes
- 1974: 2 clubes
- 1975 a 1977: 8 clubes
- 1978: 2 clubes
- 1979 a 1980: 0 clubes
- 1981: 8 clubes
- 1982: 0 clubes
- 1983: 6 clubes
- 1984: 4 clubes
- 1985: 6 clubes
- 1986 a 1989: 0 clubes
- 1990: 6 clubes
- 1991: 11 clubes
- 1992: 0 clubes
- 1993 a 1994: 8 clubes
- 1995 a 1997: 0 clubes
- 1998: 4 clubes
- 1999 a 2001: 8 clubes
- 2002 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1930/31 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1930/31 a 2025/26: Campeonato Arubano <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1930/31: só o campeão
- 1933/34: jogos incompletos; pontos corridos
- 1934/35: pontos corridos + mata-mata
- 1938 a 1941: só o campeão
- 1942: sem jogos (só a tabela final)
- 1943: só o campeão e o vice
- 1944 a 1946: só o campeão
- 1947: pontos corridos
- 1948: só o campeão
- 1949: sem jogos (só a tabela final)
- 1950: pontos corridos
- 1951: sem jogos (só a tabela final)
- 1952/53: só o campeão e o vice
- 1953/54: sem jogos (só a tabela final)
- 1954: pontos corridos + desempate
- 1955/56 a 1956: sem jogos (só a tabela final)
- 1957: só o campeão e o vice
- 1958 a 1967/68: sem jogos (só a tabela final)
- 1968/69: pontos corridos
- 1969/70 a 1970/71: sem jogos (só a tabela final)
- 1971/72: só o campeão e o vice
- 1973 a 1974: sem jogos (só a tabela final)
- 1975: jogos incompletos; mata-mata
- 1976: sem jogos (só a tabela final)
- 1977: jogos incompletos; pontos corridos
- 1978: jogos incompletos; mata-mata
- 1979 a 1980: só o campeão e o vice
- 1981: jogos incompletos; pontos corridos
- 1982: só o campeão e o vice
- 1983: jogos incompletos; mata-mata
- 1984: jogos incompletos; pontos corridos + mata-mata
- 1985: pontos corridos + mata-mata
- 1986 a 1988: só o campeão e o vice
- 1989: só o campeão
- 1990: jogos incompletos; pontos corridos + mata-mata
- 1991: jogos incompletos; pontos corridos
- 1992: só o campeão e o vice
- 1993 a 1994: jogos incompletos; mata-mata
- 1995 a 1997: só o campeão e o vice
- 1998 a 2001: jogos incompletos; pontos corridos + mata-mata
- 2002: jogos incompletos; pontos corridos
- 2003/04: pontos corridos + desempate + mata-mata
- 2004/05: jogos incompletos; pontos corridos
- 2005/06 a 2010/11: pontos corridos + mata-mata
- 2011/12: jogos incompletos; mata-mata
- 2012/13 a 2018/19: pontos corridos + mata-mata
- 2019/20: pontos corridos
- 2021/22 a 2025/26: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1934/35: Primeira fase (liga); Final (mata_mata, ida_volta)
- 1954: Primeira fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 1975: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1983: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1984: Fase final (liga); Final (mata_mata, jogo_unico)
- 1985: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 1990: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 1998: Fase final (liga); Final (mata_mata, jogo_unico)
- 1999: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 2000: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2001: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2002: Primeira fase (liga); Segunda fase (liga); Fase final (liga)
- 2003/04: Primeira fase (liga); Fase final (liga); Desempate do 2º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004/05: Primeira fase (liga); Fase final (liga)
- 2005/06: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2006/07: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2007/08: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2008/09: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2009/10: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2010/11: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2012/13: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2013/14: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2014/15: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2015/16: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2016/17: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2017/18: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2018/19: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2021/22: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2022/23: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2023/24: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2024/25: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2025/26: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 64 edições
- lista de campeões da RSSSF: 24 edições

**Observações das edições:**

- 1930/31: só o campeão (lista da RSSSF): a página da temporada (aruba31) tem só os participantes
- 1933/34: jogos incompletos: a página tem só parte dos jogos (a última tabela, de 21 de maio, tem 8 a 10 jogos por clube); campeonato abandonado (lista da RSSSF: "abandoned"), sem título
- 1938: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1939: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1940: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1941: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1942: só a tabela: a página da RSSSF não tem os jogos
- 1943: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1944: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada; campeão desconhecido (lista da RSSSF: "not known"; foi o Aruba Juniors ou o Hollandia, a nota [*2] da lista)
- 1945: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1946: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1948: só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1949: só a tabela: a página da RSSSF não tem os jogos
- 1951: só a tabela: a página da RSSSF não tem os jogos
- 1952/53: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1953/54: só a tabela: a página da RSSSF não tem os jogos
- 1955/56: só a tabela: a página da RSSSF não tem os jogos
- 1956: só a tabela: a página da RSSSF não tem os jogos
- 1957: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1958: só a tabela: a página da RSSSF não tem os jogos
- 1959: só a tabela: a página da RSSSF não tem os jogos
- 1960: só a tabela: a página da RSSSF não tem os jogos
- 1961: só a tabela: a página da RSSSF não tem os jogos
- 1962/63: só a tabela: a página da RSSSF não tem os jogos
- 1963/64: só a tabela: a página da RSSSF não tem os jogos
- 1964/65: só a tabela: a página da RSSSF não tem os jogos
- 1965/66: só a tabela: a página da RSSSF não tem os jogos
- 1966/67: só a tabela: a página da RSSSF não tem os jogos
- 1967/68: só a tabela: a página da RSSSF não tem os jogos
- 1969/70: só a tabela: a página da RSSSF não tem os jogos
- 1970/71: só a tabela: a página da RSSSF não tem os jogos
- 1971/72: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só a tabela: a página da RSSSF não tem os jogos
- 1974: só a tabela: a página da RSSSF não tem os jogos
- 1975: jogos incompletos: a página tem só a tabela da fase regular (sem os gols) e os jogos das semifinais e da final
- 1976: só a tabela: a página da RSSSF não tem os jogos
- 1977: jogos incompletos: a página tem só a tabela da fase regular e os jogos da fase semifinal e da final
- 1978: jogos incompletos: a página tem só os jogos da final
- 1979: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1980: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1981: jogos incompletos: a página tem só uma tabela da fase regular antes do fim (9 de setembro) e os jogos da fase final
- 1982: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1983: jogos incompletos: a página tem só a tabela da fase regular e os jogos das semifinais (parte deles) e da final
- 1984: jogos incompletos: a página tem só os jogos da fase semifinal e da final
- 1986: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1987: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1988: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1989: só o campeão (lista da RSSSF): a página da temporada (aruba89) não tem resultados; o título foi dado ao Estrella pela A.V.B. em novembro de 1989, sem a fase semifinal (Dakota, La Fama e RCA não jogaram)
- 1990: jogos incompletos: a página tem só os jogos conhecidos ("Known fixtures and results") e o topo das tabelas
- 1991: jogos incompletos: a página tem só os jogos conhecidos ("Known fixtures and results") e o topo da tabela
- 1992: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1993: jogos incompletos: a página tem só as tabelas (fase regular e semifinal) e os jogos da final
- 1994: jogos incompletos: a página tem só as tabelas (fase regular e semifinal) e os jogos da final
- 1995: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1996: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1997: só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada
- 1998: jogos incompletos: a página tem só parte dos jogos da fase semifinal ("Partial Results") e a final
- 1999: jogos incompletos: a página tem só os jogos conhecidos ("known results") da fase regular e da fase final
- 2000: jogos incompletos: a página tem só os jogos conhecidos ("known results") da fase regular e a fase final
- 2001: jogos incompletos: a página tem só os jogos conhecidos ("known results") da fase regular e a fase final
- 2002: jogos incompletos: a página tem só os jogos conhecidos ("Known Results") da fase regular e da fase semifinal
- 2004/05: jogos incompletos: a página tem só o 1º turno da fase regular (9 rodadas) e os jogos da final
- 2011/12: jogos incompletos: a página tem só as tabelas (fase regular e fase final) e os jogos da final
- 2019/20: campeonato abandonado (pandemia de covid-19; lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Racing Club Aruba: 33
- Dakota: 17
- Estrella (Aruba): 12
- Britannia: 7
- Deportivo Nacional (Aruba): 5
- Aruba Juniors: 4
- Hollandia (Aruba): 2
- Riverplate (Aruba): 2
- Lago FC: 1
- Bubali: 1
- San Luis Deportivo: 1
- La Fama: 1
- Sem campeão: 1933/34, 1944, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1930/31 | Lago FC | — |
| 1933/34 | — | — |
| 1934/35 | Hollandia (Aruba) | Aruba Juniors |
| 1938 | Racing Club Aruba | — |
| 1939 | Racing Club Aruba | — |
| 1940 | Racing Club Aruba | — |
| 1941 | Racing Club Aruba | — |
| 1942 | Racing Club Aruba | Volharding (Aruba) |
| 1943 | Hollandia (Aruba) | Racing Club Aruba |
| 1944 | — | — |
| 1945 | Racing Club Aruba | — |
| 1946 | Racing Club Aruba | — |
| 1947 | Racing Club Aruba | Aruba Juniors |
| 1948 | Racing Club Aruba | — |
| 1949 | Aruba Juniors | Racing Club Aruba |
| 1950 | Racing Club Aruba | Hollandia (Aruba) |
| 1951 | Racing Club Aruba | Aruba Juniors |
| 1952/53 | Racing Club Aruba | Aruba Juniors |
| 1953/54 | Aruba Juniors | Racing Club Aruba |
| 1954 | Racing Club Aruba | Trappers (Aruba) |
| 1955/56 | Aruba Juniors | Racing Club Aruba |
| 1956 | Racing Club Aruba | San Nicolas Juniors |
| 1957 | Racing Club Aruba | Aruba Juniors |
| 1958 | Aruba Juniors | Dakota |
| 1959 | Racing Club Aruba | Aruba Juniors |
| 1960 | Racing Club Aruba | Estrella (Aruba) |
| 1961 | Dakota | Estrella (Aruba) |
| 1962/63 | Dakota | Racing Club Aruba |
| 1963/64 | Dakota | Racing Club Aruba |
| 1964/65 | Racing Club Aruba | Tropical |
| 1965/66 | Dakota | Estrella (Aruba) |
| 1966/67 | Dakota | Bubali |
| 1967/68 | Racing Club Aruba | Estrella (Aruba) |
| 1968/69 | Estrella (Aruba) | Racing Club Aruba |
| 1969/70 | Dakota | Estrella (Aruba) |
| 1970/71 | Dakota | Estrella (Aruba) |
| 1971/72 | Dakota | Estrella (Aruba) |
| 1973 | Estrella (Aruba) | S.C.A. |
| 1974 | Dakota | Estrella (Aruba) |
| 1975 | Bubali | S.C.A. |
| 1976 | Dakota | Estrella (Aruba) |
| 1977 | Estrella (Aruba) | Racing Club Aruba |
| 1978 | Racing Club Aruba | Estrella (Aruba) |
| 1979 | Racing Club Aruba | Dakota |
| 1980 | Dakota | Racing Club Aruba |
| 1981 | Dakota | Estrella (Aruba) |
| 1982 | Dakota | Racing Club Aruba |
| 1983 | Dakota | Racing Club Aruba |
| 1984 | San Luis Deportivo | Dakota |
| 1985 | Estrella (Aruba) | Dakota |
| 1986 | Racing Club Aruba | Bubali |
| 1987 | Racing Club Aruba | Estrella (Aruba) |
| 1988 | Estrella (Aruba) | Dakota |
| 1989 | Estrella (Aruba) | — |
| 1990 | Estrella (Aruba) | Jong San Nicolas |
| 1991 | Racing Club Aruba | Dakota |
| 1992 | Estrella (Aruba) | Racing Club Aruba |
| 1993 | Riverplate (Aruba) | Racing Club Aruba |
| 1994 | Racing Club Aruba | Deportivo Nacional (Aruba) |
| 1995 | Dakota | Estrella (Aruba) |
| 1996 | Estrella (Aruba) | Racing Club Aruba |
| 1997 | Riverplate (Aruba) | Racing Club Aruba |
| 1998 | Estrella (Aruba) | Dakota |
| 1999 | Estrella (Aruba) | Deportivo Nacional (Aruba) |
| 2000 | Deportivo Nacional (Aruba) | Dakota |
| 2001 | Deportivo Nacional (Aruba) | Racing Club Aruba |
| 2002 | Racing Club Aruba | Deportivo Nacional (Aruba) |
| 2003/04 | Deportivo Nacional (Aruba) | Estrella (Aruba) |
| 2004/05 | Britannia | Racing Club Aruba |
| 2005/06 | Estrella (Aruba) | Britannia |
| 2006/07 | Deportivo Nacional (Aruba) | Racing Club Aruba |
| 2007/08 | Racing Club Aruba | Britannia |
| 2008/09 | Britannia | La Fama |
| 2009/10 | Britannia | Estrella (Aruba) |
| 2010/11 | Racing Club Aruba | Deportivo Nacional (Aruba) |
| 2011/12 | Racing Club Aruba | La Fama |
| 2012/13 | La Fama | Britannia |
| 2013/14 | Britannia | Racing Club Aruba |
| 2014/15 | Racing Club Aruba | Estrella (Aruba) |
| 2015/16 | Racing Club Aruba | Dakota |
| 2016/17 | Deportivo Nacional (Aruba) | Racing Club Aruba |
| 2017/18 | Dakota | Deportivo Nacional (Aruba) |
| 2018/19 | Racing Club Aruba | Deportivo Nacional (Aruba) |
| 2019/20 | — | — |
| 2021/22 | Dakota | Racing Club Aruba |
| 2022/23 | Racing Club Aruba | Dakota |
| 2023/24 | Britannia | Dakota |
| 2024/25 | Britannia | Dakota |
| 2025/26 | Britannia | Sporting (Aruba) |

**Rebaixados marcados na classificação:** 54 em 40 edições (só onde a tabela publicada marca a queda); quem mais caiu: Jong Aruba (6), La Fama (4), Sportboys (Aruba) (4), Juventud Tanki Leendert (4), Caiquetio (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1949: San Nicolas Juniors -4
- 1951: Hollandia (Aruba) -9
- 1951: Volharding (Aruba) -5
- 1953/54: Arsenal (Aruba) -2
- 1953/54: Hollandia (Aruba) -4
- 1953/54: Bubali -2
- 1953/54: San Nicolas Juniors -10
- 1960: San Nicolas Juniors -1
- 1961: Jong Aruba -1
- 1962/63: Aruba Juniors -1
- 1962/63: Riverplate (Aruba) -1
- 1963/64: Tropical -1
- 1967/68: San Nicolas Juniors -1
- 1970/71: San Nicolas Juniors -1
- 2009/10: Bubali -1
- 2015/16: Bubali -1
- 2016/17: Independiente Caravel -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/aru-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 15)

- **aruba02 · 89:** «Final Round» → «Round 18»: a última rodada da fase regular, com o título de fase final
- **aruba90 · 65:** «15           23-18  17» → «15  17»: linha só com jogos, gols e pontos (os gols, 23-18, ficam no relatório)
- **aruba05 · 80:** «Round 10 start Feb 25» → «[date unknown]»: a linha não é data de jogo: a final não tem data na página
- **aruba35 · 91:** «Third Match» → «Third Match [date unknown]»: o 3º jogo, não jogado, não tem data na página
- **aruba54 · 28:** «[following a protest by Aruba Juniors,» → «[following a protest by Aruba Juniors, the last 12 minutes were to be replayed; this either did not happen or did not change the score; result annulled]»: a nota inteira na linha do jogo (ela quebrava ao lado das datas de baixo)
- **aruba54 · 29:** «the last 12 minutes were to be replayed;» → «»: a data de 22/06 sem a nota do jogo de cima
- **aruba54 · 30:** «this either did not happen or did not» → «»: o jogo sem a nota do jogo de cima
- **aruba54 · 31:** «change the score; result annulled]» → «»: a data de 29/06 sem a nota do jogo de cima
- **aruba91 · 34:** «[Aiug 13]» → «[Aug 13]»: erro de digitação no mês ("Aiug")
- **aruba99 · 32:** «[June ?]» → «[date unknown]»: só o mês, com interrogação ("June ?"): data desconhecida
- **aruba01 · 34:** «[Jun/Jul]» → «[date unknown]»: só os meses ("Jun/Jul"): data desconhecida
- **aruba01 · 39:** «[Jul]» → «[date unknown]»: só o mês ("Jul"): data desconhecida
- **aruba01 · 43:** «[?]» → «[date unknown]»: data desconhecida ("?")
- **aruba01 · 53:** «[Aug]» → «[date unknown]»: só o mês ("Aug"): data desconhecida
- **aruba2011 · 205:** «[tba]» → «[date unknown]»: jogo não jogado sem data ("tba")

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 11)

- **1947 · aruba47:67:** [wo_m, gm = None, gv = None] W.O. para o R.C.A. ("awarded 0-0 win to R.C.A.; Trappers dns")
- **1950 · aruba50:64:** [anulado] "under protest Hollandia; not homologated": o Aruba Juniors foi expulso dois dias depois e os resultados dele foram anulados
- **1954 · aruba54:28:** [anulado] o Aruba Juniors desistiu e os jogos dele foram anulados ("result annulled")
- **1954 · aruba54:74:** [descartado] o 2º tempo foi jogado de novo ("2nd half replayed after protest Lasalle"): vale o 4-1 do jogo refeito
- **1983 · nedant83:104:** [wo_m, gm = 1, gv = 1] abandonado com 1-1 ("R.C.A. assaulted referee") e dado ao Dakota ("awarded to Dakota"; a lista: "w/o")
- **1985 · aruba85:194:** [wo_v, gm = 1, gv = 0] abandonado com 1-0 aos 25' (o Dakota saiu de campo) e o título dado ao Estrella ("Estrella were then of course handed the trophy")
- **1990 · aruba90:112:** [wo_m] W.O. para o Jong San Nicolas ("Jong San Nicolas w/o C.D.R.A.")
- **1991 · aruba91:53:** [wo_m] W.O. para o Dakota ("Jong Aruba dns")
- **2000 · aruba00:61:** [wo_v] pontos para o Dakota: jogador irregular do Estrella ("Eddy Landbrug (Estrella) ineligible; awarded to Dakota")
- **2000 · aruba00:65:** [wo_m] pontos para o Nacional: jogador irregular do Estrella ("awarded to Nacional")
- **2009/10 · aruba2010:119:** [vale o placar de campo] abandonado aos 90', mas o placar valeu ("result stood")

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **1934/35 · aruba35:34:** tabela de 3 de setembro de 1934 ("Table (Sep 3)"), no meio do campeonato, com o Republiek e o Velocitas, que desistiram depois
- **2025/26 · aruba2026:263:** tabela da Calle 4 de 17 de junho ("Final Table (Jun 17)"), com os placares de campo, antes dos recursos de 14 de julho; a de 15 de julho fecha com os jogos

### Divergências entre fontes já explicadas (`EXPLICACOES`, 67)

- **1930/31:** a 1ª edição do Escudo Rodger, antes da fundação da A.V.B. (1932); a página tem só os participantes (Lago FC, campeão, Hollandia, Vitesse, Pan Am SA, Eagle FC e Nederlandse Mariniers)
- **1933/34:** campeonato abandonado ("competition apparently abandoned as a new competition started on Jun 17"), sem campeão; a página tem 23 jogos e duas tabelas (9 de abril e 21 de maio de 1934): a classificação é a de 21 de maio, que tem mais jogos do que a página
- **1934/35:** o Republiek e o Velocitas desistiram e os resultados deles foram anulados; o Trappers e o Valeria desistiram no 2º turno e os jogos que faltavam foram dados por 0-5 ao Aruba Juniors e ao Hollandia
- **1934/35:** o título foi decidido numa melhor de três entre os dois primeiros ("Championship Playoff": Hollandia 1-0 e 1-0; o 1º depois de protesto, "originally 1-1"; o 3º jogo não foi preciso)
- **1934/35:** a nota [*1] da lista: um jornal de Curaçao de 1944 diz que o Eagle ganhou o escudo em 1934, mas o clube não aparece nos jornais de Aruba de 1934; fica o Hollandia, como a lista
- **1942:** a página tem só uma tabela de 5 de agosto de 1942, sem os gols, ordenada pela média de pontos por jogo ("points/match ratio"), e os três jogos que faltavam; o La Fama desistiu (fora); a nota da página: "R.C.A. won championship"; a A.S.U. 1942, na mesma página, é outra federação e fica de fora
- **1944:** campeão desconhecido: a lista diz que foi o Aruba Juniors ou o Hollandia (nota [*2]); a edição fica sem campeão, sem vice e sem classificação
- **1947:** o Jong Holland desistiu depois de dois jogos, anulados; o Trappers não apareceu ("dns") em três jogos, dados ao adversário sem gols ("awarded 0-0 win"), como a tabela conta
- **1947:** Aruba Juniors 2-2 R.C.A. foi abandonado faltando 10 minutos, e o placar valeu ("result stood")
- **1949:** só a tabela; o La Fama iria à repescagem com o Ajax, que não foi jogada (o A-Klasse foi reduzido a seis clubes): o La Fama, abaixo da linha de corte e fora de 1950, fica como rebaixado (a regra da linha de corte, revisão de 24/12)
- **1950:** o Aruba Juniors foi expulso em 17 de outubro (jogadores do San Nicolas Juniors) e o Arsenal desistiu: os resultados dos dois foram anulados; o San Nicolas Juniors desistiu sem jogar; a classificação são os três que ficaram, e o Aruba Juniors fica de fora
- **1951:** tabela sem os gols; o Hollandia e o Volharding perderam todos os pontos por abandonar jogos; o San Nicolas Juniors desistiu ou foi excluído (fica fora)
- **1953/54:** o A-Klasse ainda era a 1ª divisão; os cinco primeiros foram para a nova Hoofdklasse de 1954
- **1954:** o Aruba Juniors desistiu em 18 de agosto e todos os jogos dele foram anulados (fica fora da classificação)
- **1954:** Trappers e Atomic, empatados em 2º, jogaram um desempate ("Second Place Playoff": Trappers 4-1); o vice da lista é o Trappers
- **1955/56:** só a tabela; o Hollandia desistiu e os resultados dele foram anulados (fica fora)
- **1956:** só a tabela; a repescagem do Hollandia com o Jong Aruba, do A-Klasse, fica fora
- **1958:** só a tabela; a repescagem do La Fama com o Jong Aruba, do A-Klasse, fica fora (o La Fama caiu)
- **1959:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant60); a repescagem do Estrella com o Bubali fica fora
- **1960:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant61); a tabela da página não fecha ("total goal difference -1")
- **1961:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant62)
- **1962/63:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant63); a tabela não fecha ("2 more losses than wins; total goal difference -2")
- **1963/64:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant64); a tabela não fecha ("total goal difference -4")
- **1964/65:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (aruba64, que é uma página das Antilhas)
- **1965/66:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant66); o desempate do 2º lugar ("Playoff for Subkampioenschap": Estrella 2-1 Jong Aruba) fica fora; o vice é o Estrella, como a lista
- **1966/67:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant67)
- **1967/68:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (aruba67); a tabela não fecha ("total goal difference -1"); o desempate do rebaixamento (Sport Boys x Tropical) fica fora
- **1968/69:** A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (aruba68), com todos os 56 jogos
- **1969/70:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant70, seção #aruba)
- **1970/71:** só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant70, seção #aruba71)
- **1973:** só as tabelas: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant73): uma tabela de 27 de setembro ("not all results Oct 1973 known") e o topo da tabela final ("Top Final Table": os cinco primeiros, os dois primeiros sem números); a classificação é o topo da tabela final e, depois, os outros três na ordem da tabela de 27 de setembro
- **1974:** só a tabela, só com os pontos (o Dakota e o Sportboys com V-E-D): a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant75, seção #aruba); a repescagem do S.C.A. com o Independiente fica fora
- **1975:** A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant75, seção #arubb): a tabela da fase regular, sem os gols, as semifinais e a final; a repescagem (Atlantico x Jong San Nicolas) fica fora
- **1975:** a semifinal Bubali x R.C.A. teve um 3º jogo (1-1 na prorrogação; "Bubali qualified on better overall record"); "S.C.A. bt Dakota" sem placar
- **1976:** só as tabelas: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant76); a classificação é a tabela da fase semifinal e, depois, a da fase regular; o desempate com o 7º (S.C.A. x La Fama) e a repescagem do La Fama com o Sportboys ficam fora
- **1977:** A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant77); a classificação é a tabela da fase semifinal e, depois, a da fase regular; o título foi decidido na final entre os dois primeiros da fase semifinal (Estrella 0-0 e 2-1 R.C.A.); a repescagem do S.C.A. com o La Fama fica fora
- **1978:** A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant78): só a final (R.C.A. 2-1 e 2-0 Estrella)
- **1981:** a página (aruba81, das Antilhas) tem uma tabela da fase regular de 9 de setembro, antes do fim, e todos os jogos da fase final ("Final Round"): a classificação é a tabela da fase final e, depois, a de 9 de setembro; a repescagem dos três últimos com o C.D.R.A. fica fora
- **1983:** A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant83): a tabela da fase regular, as semifinais e a final; a semifinal R.C.A. x Estrella não tem resultados ("R.C.A. eliminated Estrella; results not known")
- **1984:** A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant84): só a fase semifinal (a tabela sem os gols da última rodada, "missing goals last round") e a final, em jogo único
- **1985:** a final (Estrella 3-0 e 1-2 Dakota) foi jogada de novo, porque cada um venceu um jogo; o 2º jogo da final de novo foi abandonado e o título dado ao Estrella; a tabela da fase semifinal começa no 2º lugar (o Dakota, 1º da fase regular, já estava na final)
- **1990:** Bubali, Dakota, La Fama, R.C.A. e San Luis Deportivo saíram da A.V.B. e jogaram a LIPROF (fora); a classificação é o topo da tabela da fase regular ("Top Final Table"; o Jong San Nicolas com 15 jogos, 23-18 e 17 pontos), com o Jong San Nicolas, vice, em 2º; o 3º jogo da final não foi preciso
- **1991:** turno único com 11 clubes; a página tem 32 jogos e só o topo da tabela (R.C.A. e Dakota; o Jong Aruba e o Arsenal sem posição): a classificação são os dois primeiros
- **1993:** a classificação é a tabela da fase semifinal ("Play-off Semi Final") e, depois, a da fase regular; a final teve três jogos (2-2, 1-1 e Riverplate 3-2)
- **1994:** a classificação é a tabela da fase semifinal ("Play-off Semi Final") e, depois, a da fase regular
- **1998:** só a fase semifinal ("Partial Results"; a tabela sem os gols) e a final, em jogo único
- **1999:** só os jogos conhecidos; a tabela da fase final tem gols faltando ("missing goals of 1 match")
- **2000:** dois jogos da fase semifinal foram dados ao adversário do Estrella por jogador irregular (as notas da página); a final teve três jogos (1-1, 1-1 e Nacional 1-0), em março de 2001: a edição acaba em 2001 (o rótulo "2000" fica, como a lista; ARU1-005)
- **2001:** só os jogos conhecidos; a tabela da fase regular é a dos jogos conhecidos ("based on known results"), e a da fase final tem só a ordem: a classificação é essa ordem
- **2002:** a fase semifinal ("Buelta di 6") e a fase final levam os pontos da fase regular; a classificação é a tabela da fase final, depois a da fase semifinal e, depois, a da fase regular
- **2002:** a tabela da fase semifinal repete os pontos da fase regular (Estrella 35, Caravel 32, Dakota 22): na classificação o 4º, o 5º e o 6º ficam com os pontos da fase semifinal (11, 10 e 10), sem ajuste, com a nota (ARU1-002)
- **2003/04:** Caravel x Estrella (0-0) foi dado 0-2 ao Estrella, depois de recursos; o Britannia e o Estrella, empatados em 2º na fase final, jogaram um desempate de três jogos ("'Additional Playoff'") pela vaga na final
- **2003/04:** a página põe a data na frente do jogo, com o ano de dois dígitos (às vezes errado, "11-07-06"): fica o dia e o mês, com o ano da temporada
- **2003/04:** o Riverplate, 10º abaixo da linha de corte da tabela e fora de 2004/05, fica como rebaixado (ARU1-001); o Sportboys, 9º, joga 2004/05
- **2004/05:** a página tem só o 1º turno da fase regular (9 rodadas; "Round 10 start Feb 25") e a final (Britannia 2-1 e 1-0 R.C.A.); a página diz que o Nacional foi o 3º e o Dakota o 4º ("Third Place: Nacional"), ao contrário da tabela do 1º turno: fica a ordem da tabela
- **2005/06:** a tabela da fase regular tem os gols em dúvida para o Dakota e o Sportboys ("[31-18?]", "[12-61?]"); a final teve três jogos
- **2009/10:** Bubali 1-2 Sportboys foi abandonado aos 90', mas o placar valeu e o Bubali perdeu 1 ponto
- **2009/10:** o Brazil Juniors e o Sportboys caíram na repescagem com a 2ª divisão ("SV Brazil Juniors and SV Sportboys were both relegated from Division di Honor to Division Uno"; ARU1-001)
- **2006/07:** o Juventud Tanki Leendert, 10º abaixo da linha de corte da tabela e fora de 2007/08, fica como rebaixado; o Caiquetio caiu na repescagem ("Relegated" na tabela dela)
- **2013/14:** o Caiquetio jogou a repescagem com a 2ª divisão e não ficou ("SV Bubali and FC San Nicolas qualified for Division di Honor 2014/15"): rebaixado (ARU1-001)
- **2010/11:** Sporting x Bubali não foi jogado, por não valer mais nada ("not played due to irrelevance")
- **2011/12:** a página tem só as tabelas e a final: a classificação é a tabela da fase final e, depois, a da fase regular
- **2012/13:** o Sporting desistiu e os jogos dele foram anulados (fica fora); a fase regular é seguida da Calle 6, da Calle 4 e da final
- **2016/17:** o Jong Aruba desistiu depois de nove jogos, que foram anulados (fica fora)
- **2019/20:** campeonato abandonado (pandemia de covid-19), sem campeão: a classificação é a tabela da parada ("Table at abandonment", 11 rodadas)
- **2022/23:** Nacional x Dakota foi abandonado com 1-1 aos 81' (falta de luz) e jogado de novo; depois da fase regular, a Gold League (os seis primeiros), a Calle 4 e a final; a Silver League (os quatro últimos com clubes da Division Uno) é a repescagem e fica fora; o SC United e o Independiente Porto Caravel, abaixo da linha de corte e fora de 2023/24, ficam como rebaixados (Wikipédia en: "relegated: Caravel, United"; ARU1-001)
- **2025/26:** dois jogos da Calle 4 foram dados ao adversário depois de recursos (14 de julho), o que trocou os finalistas: a tabela de 17 de junho, com os placares de campo, fica fora da conferência

### Identidade dos clubes

Regras em `coleta/aru-1/clubes_aru.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Aruba: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesa/arubachamp.html, em data/coleta/aru-1/rsssf/: "Number of Wins" dá o nome e o bairro de cada campeão) e as tabelas
das páginas de 2003/04 em diante, que trazem o nome completo e o bairro ("SV Britannia [Piedra Plat, Paradera]"):
- Racing Club Aruba (Solito, Oranjestad) = R.C.A. = RCA = RCA Solito = SV Racing Club Aruba (a lista: "R.C.A. = Racing Club
  Aruba"); o Arsenal de 1947 a 1953/54 entrou no R.C.A. em 1954 ("as Arsenal merged into R.C.A. before the start of the new
  season"): fica como clube à parte, Arsenal (Aruba);
- Deportivo Nacional (Palm Beach, Noord) = Nacional = Dep. Nacional = Deportivo Nacionaal = Nacionaal (não é o Nacional do
  Uruguai);
- Estrella (Papilon, Santa Cruz) = SV Estrella = Estrella Santa Cruz = Santa Cruz Estrella = "Estrellas" (2008/09, num jogo
  de Nacional; o Estrellas de Bonaire não joga em Aruba);
- Juventud Tanki Leendert = Juventud TL = JTL = J.T.L. = Juv TL = Tanki Leendert (1999 a 2001);
- Independiente Caravel (Angochi, Santa Cruz) = Caravel = Caraval = Indep. Caravel = Deportivo Independiente Caravel =
  "Independiente Corovel" (1999, erro de digitação); o Independiente Porto Caravel (2018/19 em diante, fusão do FC Porto com o
  Independiente Caravel) fica à parte, e "Caravel" sozinho de 2018 em diante é ele;
- Riverplate (Madiki, Oranjestad) = River Plate (2008/09) = SV Riverplate; Sportboys = Sport Boys = SV Sportboys; Bubali = Bubali
  S.C.; Tropical = Tropical S.C.; Brazil Juniors = Brazil Jrs.; Aruba Juniors = Aruba Jrs.; San Nicolas Juniors = San Nicolaas
  Juniors = San Nicolas Jrs.; CD Rooi Afo = C.D.R.A.; San Luis Deportivo = San Luis Dep.; Atletico Santa Fe = Santa Fe; SC
  United = United; Atlantico Deportivo = Atlantico; Lasalle = La Salle (1964/65; o mesmo nome, presumido); Lago FC (1930/31) =
  Lago (1933/34; não é o futebol da refinaria de Lago);
- separados por falta de fonte que os ligue: Jong San Nicolas (1990, 1991) e San Nicolas Juniors; FC San Nicolas ("San
  Nicolas", 2014/15 e 2015/16) e os dois; o Arsenal de 1990 e 1991 (SV Arsenal) e o Arsenal que entrou no R.C.A. em 1954;
- homônimo de clube do banco leva o país: Estrella, Deportivo Nacional, Hollandia, Trappers, Republiek, Jong Holland,
  Volharding, Velocitas, Atomic, Lasalle, Universal, Estudiantes, Sporting e os dois Arsenal (Aruba); e, pela D-35 (nome
  único sem acento, caixa, pontuação e espaço; ARU1-003, revisão de 24/12), Riverplate (= River Plate da Argentina), Sportboys
  (= Sport Boys do Peru) e Pan Am (= Panam de Saint-Martin) (Aruba); os de Curaçao e Bonaire
  com o mesmo nome (Hollandia, Trappers, Republiek, Jong Holland, Volharding, Velocitas) são outros clubes.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (45) e com parte dos jogos (18):** 23 anos só com o campeão (e o vice, quando a lista dá; 1930/31 e 1989 têm página, mas sem resultados) e 1944, com o campeão desconhecido; 21 só com a tabela final (1942, 1949, 1951, 1953/54, 1955/56, 1956, 1958, 1959 a 1970/71, 1973, 1974 e 1976); 1933/34, 1975, 1977, 1978, 1981, 1983, 1984, 1990, 1991, 1993, 1994, 1998 a 2002, 2004/05 e 2011/12 com parte dos jogos. As 26 edições com todos os jogos fecham com as tabelas da página.
- **Edições sem jogos** (45): 1930/31, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1948, 1949, 1951, 1952/53, 1953/54, 1955/56, 1956, 1957, 1958, 1959, 1960, 1961, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1969/70, 1970/71, 1971/72, 1973, 1974, 1976, 1979, 1980, 1982, 1986, 1987, 1988, 1989, 1992, 1995, 1996, 1997.
- **Décadas com menos da metade dos gols com autor:** 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Sem página da RSSSF, 22 anos ficam só com o campeão (e o vice, quando a lista dá): 1938 a 1948 (menos 1942 e 1947), 1952/53, 1957, 1971/72, 1979, 1980, 1982, 1986 a 1988, 1992 e 1995 a 1997. Em 1930/31 e 1989 a página não tem resultados, e em 1944 o campeão é desconhecido (Aruba Juniors ou Hollandia). Fonte que resolveria: os jornais que a RSSSF usa (Amigoe di Curaçao, no Delpher; El Despertador e Arubaanse Courant, na Biblioteca Nacional de Aruba).
- 21 edições têm só a tabela final: 1942, 1949, 1951, 1953/54, 1955/56, 1956, 1958, 1959 a 1970/71, 1973, 1974 e 1976. Outras 18 têm só parte dos jogos: 1933/34, 1975, 1977, 1978, 1981, 1983, 1984, 1990, 1991, 1993, 1994, 1998 a 2002, 2004/05 (só o 1º turno) e 2011/12. Nelas a classificação é a tabela da fase final, completada pela da fase regular (COMPLETA_COM no importar.py).
- Identidades decididas sem fonte que as ligue: Lasalle = La Salle (1964/65); o Arsenal de 1947-1953/54 (entrou no R.C.A.) separado do SV Arsenal de 1990-91; Jong San Nicolas e FC San Nicolas separados do San Nicolas Juniors; o Independiente Porto Caravel (fusão de 2018/19) separado do Independiente Caravel; "Estrellas" (2008/09) = Estrella. Homônimos renomeados pela D-35 (ARU1-003): "Riverplate (Aruba)", "Sportboys (Aruba)" e "Pan Am (Aruba)".
- Rebaixados pela linha de corte (CORTE_REBAIXA) e pelas páginas (REBAIXADOS_OUTRAS_FONTES, NAO_REBAIXADOS). O corte marcou também 1949 La Fama e 2006/07 Juventud Tanki Leendert, que o revisor não listou: vale ele confirmar. Aberto (parte do ARU1-001): 2005/06 Sportboys e Estudiantes, 9º e 10º, sem texto nem linha de corte na página (não jogam 2006/07, e o Estudiantes aparece promovido na repescagem): falta uma 2ª fonte. A edição 2000 acaba em 2001 (final em março de 2001).
- Ficam fora a LIPROF de 1990 (liga dissidente; jogos parciais em aruba90.html#liprof), o Torneo AVB 2021, o futebol da refinaria de Lago e a repescagem com a 2ª divisão. O ogol tem só a Division di Honor 2026/27 (/edicao/aruban-division-di-honor-2026-27/227247), em andamento: sem escudos pelo ogol (a página dessa edição traz o menu de temporadas da liga alemã).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/aru-1.md`):

- ARU1-001 (alta) B rebaixados (repescagem) — 2009/10; 2011/12; 2013/14; 2022/23: aruba2010 l.359-364: "both SV Juventud Tanki Leendert and SV Sporting were promoted ... while SV Brazil Juniors and SV Sportboys were both relegated"; aruba2012: "(after promotion/relegation playoff in which SV Independi
- ARU1-002 (media) B classificação (ajuste de pontos) — 2002: aruba02, "Semifinal Phase - Final Table": a coluna de pontos repete a da fase regular (RCA 47, Nacional 33, Britannia 27, Estrella 35, Caravel 32, Dakota 22, os mesmos números da tabela de 18 jogos); não há punição nem b
- ARU1-004 (baixa) B classificação (ajuste de pontos) — 1951; 1953/54: aruba53: "10.San Nicolas Juniors ... 0 [-10]" e "withdrew from the league before their last match (after failing to honour four earlier fixtures)"; aruba51: "Hollandia and Volharding had all their points deducted for aba
- ARU1-005 (baixa) A edições (anos) — 2000: aruba00: "First Leg [Mar 6, 2001] ... Deportivo Nacional champions 2000 (2000/01)" | SUGESTÃO: ano_fim 2001 (o rótulo "2000" fica, como a lista); fonte: https://www.rsssf.org/tablesa/aruba00.html ; mexer em: coleta/aru-1

## 10. Arquivos e comandos

Código em `coleta/aru-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Aruba para data/coleta/aru-1/rsssf/: a lista de campeões |
| `clubes_aru.py` | Identidade dos clubes da 1ª divisão de Aruba: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Aruba (aru-1), uma por título, como na lista de campeões da RSSSF (tablesa/arubachamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Aruba, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Aruba e grava o pacote em data/coleta/aru-1/pacote/ e o relatório em docs/coleta/aru-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Aruba nas páginas da RSSSF (data/coleta/aru-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Aruba não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/aru-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`.
- Pacote: `data/coleta/aru-1/pacote/`; relatório: `docs/coleta/aru-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/aru-1/baixar_rsssf.py
python coleta/aru-1/importar.py
python coleta/aru-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py aru-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

