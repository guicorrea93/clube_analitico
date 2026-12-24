# Coupe de Polynésie (`tah-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/tah-copa/pacote/`, do código `coleta/tah-copa/` e do relatório `docs/coleta/tah-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 82, de 1938 a 2026; 19 sem jogos.
- **Jogos:** 612 (561 com placar); **gols:** 2522; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 70; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 81 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** sim; **último commit do pacote:** f6744817.
- **Observação da competição:** A copa nacional do Taiti e da Polinésia Francesa, da federação (FTF), desde 1938: "Coupe de Tahiti" nos anos 1960 e 1970, "Coupe de Polynésie", "Coupe Tahiti Nui" de 2010 a 2019 e "Coupe de Polynésie" de novo desde 2019/20. O campeão vai à Copa da França. Não houve em 1993; 2020 parou nas quartas (covid). Até 1998 quase só o campeão e a final.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Copa da FTF (tah-copa): a copa nacional do Taiti e da Polinésia Francesa ("Coupe de Tahiti" nos anos 1960 e 1970,
"Coupe de Polynésie", "Coupe Tahiti Nui" de 2010 a 2019, "Coupe de Polynésie" de novo desde 2019/20); o campeão vai à 7ª
fase da Copa da França. Grava o pacote em data/coleta/tah-copa/pacote/ e o relatório em docs/coleta/tah-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: 1938 a 2026 pela lista principal da RSSSF (81
edições com campeão; não houve em 1993; 2020 parou depois das quartas, pela covid: entra sem campeão, com os jogos, D-31).
Anos só com o campeão entram assim; finais só com o vencedor ("bt") como vitória sem placar ("vit_m"/"vit_v"). Todo o mata-mata que as páginas
de temporada têm (1969/70, 1970, 1999-2026), com ida e volta como dois jogos; as copas das ilhas que davam vaga ficam de
fora. A "Coupe de Tahiti" paralela de 2001 a 2006 (outubro a dezembro) fica para a fase 4. Conflitos: vale a lista da
RSSSF (2001 e 2004 diferem na Wikipédia em francês, que em 2004 põe a final da outra copa). Temporada cruzada quando a
edição cruza o ano. Fora: o Trophée des Champions, as copas das ilhas e as das divisões inferiores. Clubes: os da tah-1 e
os que só jogam a copa (clubes_copa.py).

Fontes: RSSSF (tahiticuphist; páginas de temporada), Wikipédia (lista em francês e em inglês; artigos de 2015/16 a
2020/21) e FTF (calendário de 2016/17 a 2024/25: confere o placar e completa data e estádio). Classificação calculada
(fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/tah-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (82): 1938, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969/70, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2007/08, 2009, 2009/10, 2011, 2011/12, 2013, 2014, 2015, 2015/16, 2016/17, 2017/18, 2018/19, 2019/20, 2021, 2022, 2023, 2024, 2025, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 5 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 11 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 35 | 74% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 29 | 93% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 4 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 6 | 17% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 11 | 237 | 70% | 0% | 0% | 5% | 1% | 0% | 0% | 0.0 |
| 2010s | 10 | 143 | 97% | 0% | 0% | 55% | 4% | 0% | 0% | 0.0 |
| 2020s | 6 | 144 | 100% | 0% | 0% | 84% | 1% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1938 a 1968: sem a informação (só o campeão ou só a final)
- 1969/70 a 1970: 25 clubes
- 1971 a 1998: sem a informação (só o campeão ou só a final)
- 1999: 2 clubes
- 2000: 9 clubes
- 2001: 10 clubes
- 2002: 14 clubes
- 2003: 29 clubes
- 2004: 16 clubes
- 2005: 8 clubes
- 2006: 24 clubes
- 2007: 36 clubes
- 2007/08: 34 clubes
- 2009: 16 clubes
- 2009/10: 24 clubes
- 2011: 2 clubes
- 2011/12: 9 clubes
- 2013: 18 clubes
- 2014: 20 clubes
- 2015: 8 clubes
- 2015/16: 19 clubes
- 2016/17 a 2017/18: 20 clubes
- 2018/19: 16 clubes
- 2019/20: 25 clubes
- 2021: 24 clubes
- 2022: 25 clubes
- 2023: 27 clubes
- 2024: 26 clubes
- 2025 a 2026: 24 clubes

**Pontos por vitória:**

- 1938 a 2026: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1938 a 2026: Coupe de Polynésie <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1938 a 1946: só o campeão (lista da RSSSF)
- 1947 a 1968: só a final (lista da RSSSF)
- 1969/70: mata-mata, a partir de: primeira fase preliminar
- 1970: mata-mata, a partir de: fase preliminar
- 1971 a 1976: só o campeão (lista da RSSSF)
- 1977: só a final (lista da RSSSF)
- 1978: só o campeão (lista da RSSSF)
- 1979: só a final (lista da RSSSF)
- 1980 a 1983: só o campeão (lista da RSSSF)
- 1984 a 1986: só a final (lista da RSSSF)
- 1987: só o campeão (lista da RSSSF)
- 1988: só a final (lista da RSSSF)
- 1989: só o campeão (lista da RSSSF)
- 1990: só a final (lista da RSSSF)
- 1991: só o campeão (lista da RSSSF)
- 1992: só a final (lista da RSSSF)
- 1994: só o campeão (lista da RSSSF)
- 1995 a 1997: só a final (lista da RSSSF)
- 1998: só o campeão (lista da RSSSF)
- 1999: mata-mata, a partir de: final
- 2000 a 2001: jogos incompletos: mata-mata, a partir de: dezesseis-avos de final
- 2002: jogos incompletos: mata-mata, a partir de: 2ª fase
- 2003: mata-mata, a partir de: dezesseis-avos de final
- 2004: mata-mata, a partir de: oitavas de final
- 2005: jogos incompletos: mata-mata, a partir de: quartas de final; ida e volta em: quartas de final, semifinal
- 2006: mata-mata, a partir de: dezesseis-avos de final; ida e volta em: quartas de final, semifinal
- 2007: mata-mata, a partir de: 1ª fase; ida e volta em: quartas de final, semifinal, final
- 2007/08: mata-mata, a partir de: fase preliminar; ida e volta em: quartas de final, semifinal, final
- 2009: mata-mata, a partir de: oitavas de final; ida e volta em: quartas de final, semifinal
- 2009/10: mata-mata, a partir de: 1ª fase; ida e volta em: quartas de final, semifinal
- 2011: jogos incompletos: mata-mata, a partir de: final
- 2011/12: jogos incompletos: mata-mata, a partir de: 1ª fase
- 2013: mata-mata, a partir de: fase preliminar
- 2014: jogos incompletos: mata-mata, a partir de: fase preliminar - 1ª fase
- 2015: jogos incompletos: mata-mata, a partir de: quartas de final
- 2015/16 a 2017/18: mata-mata, a partir de: 1ª fase
- 2018/19: mata-mata, a partir de: oitavas de final
- 2019/20 a 2026: mata-mata, a partir de: 1ª fase

**Fases e grupos de cada edição com mais de uma fase:**

- 1969/70: Primeira fase preliminar (mata_mata, jogo_unico); Segunda fase preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1970: Fase preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: 2ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2006: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2007: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007/08: Fase preliminar (mata_mata, jogo_unico); Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2009: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2009/10: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2011/12: 1ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Fase preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Fase preliminar - 1ª fase (mata_mata, jogo_unico); Fase preliminar - 2ª fase (mata_mata, jogo_unico); Fase preliminar - quartas de final (mata_mata, jogo_unico); Fase preliminar - semifinal (mata_mata, jogo_unico); Fase preliminar - final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016/17: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017/18: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018/19: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019/20: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico)
- 2021: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026: 1ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 62 edições
- só o campeão: 19 edições

**Observações das edições:**

- 1956: a primeira final foi abandonada com 2-2; a repetição (4-1) foi em 1957
- 1966: a final foi em dezembro de 1965 (RSSSF)
- 1968: a final também aparece como 4-1 (RSSSF)
- 1969/70: a edição 1969/70 (final em 08/02/1970); jogos de desempate repetidos depois de empate
- 2000: a RSSSF tem só parte dos jogos e dois "Tiaré" diferentes nos 16-avos (um do Taiti, outro de Mooréa): os dois jogos com "Tiaré" ficam de fora; a RSSSF põe o AS Pirae perdendo nas oitavas ("Central Sport (Div 1) 2-1 AS Pirae") e jogando a semifinal e a final, que ganhou (contradição da página; TAHC-002)
- 2001: a RSSSF põe o Pirae perdendo nas oitavas (2-1 para o Juventus) e jogando a semifinal ("apparently Pirae progressed after all?!"); a Wikipédia em francês dá a final 2-1 (a RSSSF, 2-2 e 6-5 nos pênaltis); a RSSSF chama esta copa de "Coupe de Tahiti 2001" na página do ano e de Coupe de Polynésie na lista
- 2002: de 2001 a 2006 houve também uma "Coupe de Tahiti" de outubro a dezembro (fica de fora)
- 2003: de 2001 a 2006 houve também uma "Coupe de Tahiti" de outubro a dezembro (fica de fora)
- 2004: a Wikipédia em francês põe como final de 2004 a da outra copa (Tefana 1-1 Pirae, 5-4 nos pênaltis); vale a lista da RSSSF (Dragon 1-0 Manu Ura); de 2001 a 2006 houve também uma "Coupe de Tahiti" de outubro a dezembro (fica de fora)
- 2005: de 2001 a 2006 houve também uma "Coupe de Tahiti" de outubro a dezembro (fica de fora)
- 2006: de 2001 a 2006 houve também uma "Coupe de Tahiti" de outubro a dezembro (fica de fora)
- 2009/10: a RSSSF põe as oitavas em 9 e 10 de outubro, antes da 2ª fase (novembro): ficam sem data
- 2011: a RSSSF só tem a final (as quartas sem resultado)
- 2011/12: a RSSSF tem só parte dos jogos (a 2ª fase e as semifinais "not known")
- 2014: a fase preliminar foi só dos clubes menores (com o time B do Tefana); os dois finalistas foram às quartas com os seis da fase final do campeonato
- 2015: a RSSSF só tem as quartas em diante
- 2019/20: a copa parou depois das quartas, pela covid (a FTF encerrou todas as competições em 27/05/2020); edição sem campeão (D-31); o AS Tiare Tahiti foi à Copa da França pela posição na liga

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Central Sport: 18
- AS Pirae: 11
- AS Vénus: 9
- AS Fei Pi: 8
- AS Tefana: 8
- AS Dragon: 7
- AS Jeunes Tahitiens: 5
- AS Excelsior: 4
- AS Tamarii Punaruu: 2
- AS PTT: 2
- AS Manu-Ura: 2
- Marine: 1
- CAICT: 1
- AS Arue: 1
- AS Vaiete: 1
- AS Tamarii Temanava: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1938 | Marine | — |
| 1945 | CAICT | — |
| 1946 | AS Fei Pi | — |
| 1947 | AS Fei Pi | CAICT |
| 1948 | AS Fei Pi | AS Excelsior |
| 1949 | AS Fei Pi | AS Excelsior |
| 1950 | Central Sport | AS Vénus |
| 1951 | AS Jeunes Tahitiens | AS Fei Pi |
| 1952 | AS Vénus | AS Jeunes Tahitiens |
| 1953 | Central Sport | AS Fei Pi |
| 1954 | Central Sport | AS Excelsior |
| 1955 | AS Fei Pi | Central Sport |
| 1956 | AS Fei Pi | AS Vénus |
| 1957 | Central Sport | AS Vaiete |
| 1958 | AS Fei Pi | AS Excelsior |
| 1959 | AS Fei Pi | AS Jeunes Tahitiens |
| 1960 | AS Excelsior | AS Fei Pi |
| 1961 | Central Sport | AS Fei Pi |
| 1962 | Central Sport | AS Excelsior |
| 1963 | AS Excelsior | AS Fei Pi |
| 1964 | AS Excelsior | Central Sport |
| 1965 | AS Excelsior | AS Jeunes Tahitiens |
| 1966 | Central Sport | AS Excelsior |
| 1967 | Central Sport | AS Jeunes Tahitiens |
| 1968 | AS Tamarii Punaruu | AS PTT |
| 1969/70 | AS Tamarii Punaruu | AS Arue |
| 1970 | AS Arue | AS Tamarii Punaruu |
| 1971 | AS Jeunes Tahitiens | — |
| 1972 | Central Sport | — |
| 1973 | Central Sport | — |
| 1974 | AS Vaiete | — |
| 1975 | Central Sport | — |
| 1976 | Central Sport | — |
| 1977 | Central Sport | AS Pirae |
| 1978 | AS Pirae | — |
| 1979 | Central Sport | AS Pirae |
| 1980 | AS Pirae | — |
| 1981 | Central Sport | — |
| 1982 | AS Jeunes Tahitiens | — |
| 1983 | Central Sport | — |
| 1984 | AS Pirae | Central Sport |
| 1985 | AS PTT | AS Excelsior |
| 1986 | AS PTT | AS Pirae |
| 1987 | AS Jeunes Tahitiens | — |
| 1988 | Central Sport | AS Dragon |
| 1989 | AS Jeunes Tahitiens | — |
| 1990 | AS Vénus | AS Pirae |
| 1991 | AS Vénus | — |
| 1992 | AS Vénus | AS Pirae |
| 1994 | AS Pirae | — |
| 1995 | Central Sport | AS Manu-Ura |
| 1996 | AS Pirae | AS Dragon |
| 1997 | AS Dragon | AS Tefana |
| 1998 | AS Vénus | — |
| 1999 | AS Vénus | AS Tefana |
| 2000 | AS Pirae | AS Vénus |
| 2001 | AS Dragon | AS Vénus |
| 2002 | AS Pirae | AS Vénus |
| 2003 | AS Manu-Ura | AS Pirae |
| 2004 | AS Dragon | AS Manu-Ura |
| 2005 | AS Pirae | AS Manu-Ura |
| 2006 | AS Tamarii Temanava | AS Dragon |
| 2007 | AS Tefana | AS Manu-Ura |
| 2007/08 | AS Tefana | Central Sport |
| 2009 | AS Manu-Ura | Tahiti U-20 |
| 2009/10 | AS Tefana | AS Dragon |
| 2011 | AS Tefana | AS Dragon |
| 2011/12 | AS Tefana | AS Tamarii Faa'a |
| 2013 | AS Dragon | AS Tefana |
| 2014 | AS Tefana | AS Dragon |
| 2015 | AS Pirae | AS Tefana |
| 2015/16 | AS Dragon | AS Vénus |
| 2016/17 | AS Tefana | AS Tamarii Temanava |
| 2017/18 | AS Dragon | AS Vénus |
| 2018/19 | AS Vénus | AS Tefana |
| 2019/20 | — | — |
| 2021 | AS Vénus | AS Pirae |
| 2022 | AS Vénus | AS Dragon |
| 2023 | AS Pirae | Central Sport |
| 2024 | AS Dragon | AS Tiare Hinano |
| 2025 | AS Pirae | AS Tamarii Punaruu |
| 2026 | AS Tefana | AS Mira |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tah-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/tah-copa/clubes_copa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da copa da FTF (tah-copa): os da tah-1 (coleta/tah-1/clubes_tah.py, carregado com importlib) e os
que só jogam a copa (EXTRA), com cidade e ilha; também as grafias do calendário da FTF ("AS T.HINANO", "AS O.M", "AS TFC").

Decisões do agente (16/12/2026):
- "AS Postes" (1968, 1985, 1986) = AS PTT (a Wikipédia em francês escreve "AS PTT");
- "Tefana A" (2014) = AS Tefana; "Tefana B" (2014, o time reserva) é outro clube ("AS Tefana B");
- "Paea" de 1969 e 1970 = AS Manu-Ura (a tah-1 já liga o "Paea" de 1971; "A.S. Manu Ura de Paea");
- "Papeari" (1969-1970) separado do AS Juventus (de Papeari, 2001 em diante): nenhuma fonte liga os dois;
- "Entente Tefana/CSA" (1969-1970, a entente do Tefana com o CSA) separada do AS Tefana; "ASPT" e "ASTG" como a RSSSF
  escreve (as siglas não são explicadas);
- "Marine" (1938) e "CAICT" (1945, Compagnie Autonome d'Infanterie Coloniale de Tahiti): times militares.

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (19): 1938, 1945, 1946, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1980, 1981, 1982, 1983, 1987, 1989, 1991, 1994, 1998.
- **Décadas com menos da metade dos gols com autor:** 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A copa da FTF (Coupe de Tahiti / Coupe de Polynésie / Coupe Tahiti Nui), 1938-2026 pela lista principal da RSSSF (sem 1993; 2020 parou nas quartas: sem campeão, D-31); a Coupe de Tahiti paralela de 2001-2006 fica de fora.
- Até 1998: 19 anos só com o campeão, os outros com a final (6 só com o vencedor); 1969/70 e 1970 completos; 1999-2026 o mata-mata da RSSSF, com lacunas em 2000-2002, 2011, 2012 e 2015.
- 2016/17 a 2024/25 conferidos com o calendário da FTF (placar igual; 6 datas diferentes, vale a RSSSF; estádio e data completados pela FTF). Clubes da tah-1 e 38 só da copa (clubes_copa.py).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tah-copa.md`):

- TAHC-001 (media) C datas (cabeçalho com intervalo) — 2005: RSSSF tahiti05 linhas 173 e 189: "Second Legs [Apr 9-11]" e "Second Legs [May 6-8]": o leitor não aceita o intervalo e o jogo herda a data de cima (o mesmo defeito do RC5-048) | SUGESTÃO: data vazia com observação "entre
- TAHC-002 (media) A chaveamento (perdedor segue) — 2000: RSSSF tahiti00 linhas 105-111: "1/8 Final: Central Sport (Div 1) 2-1 AS Pirae" e "Cup Semifinals: Pirae 3-1 Manu Ura"; a Wikipédia es e en dão o Pirae campeão de 2000. A própria página se contradiz ("(Div 1)" pode indica
- TAHC-003 (media) E clube duplicado — 1969/70; 1970: RSSSF tahiti69 linha 253 e tahiti70 linha 269: "[*] A.S.P.T. aka A.S. Postes"; a regra da própria coleta (clubes_copa.py, linha 5) diz "AS Postes" = AS PTT. Também apontado pelo agente da tah-2 (pedidos-oceania, recado d
- TAHC-004 (media) C W.O. (vitória sem placar) — 1969/70; 1977; 1979; 1986; 1990; 1992; 1996; 2001-2014: RSSSF tahiticuphist ("bt" nas finais), tahiti07 linhas 344-372; Wikipédia es: "venció a" nas mesmas finais (vitória, não W.O.). É o CIV1-014 / LCA1-007 | SUGESTÃO: código próprio de "vitória sem placar", sem "W.O."; font
- TAHC-005 (baixa) C datas (RSSSF x FTF) — 2016/17; 2019/20: FTF (tps.ftf.pf, a organizadora): 24/05/2017, 19/02/2020 e 28/02/2020; Wikipédia en "Tahiti Cup" (hat-tricks): "Vénus Tohie'a 10–0, 19 February 2020" (a 3ª fonte fica com a FTF) | SUGESTÃO: usar a data da FTF nos 6 jogos
- TAHC-006 (baixa) D nome de fase — 2016/17; 2017/18; 2018/19; 2019/20; 2021; 2023; 2024: FTF 2016-2017: "1/8 FINALE" (01 a 05/02/2017: Teva 1-13 Temanava etc.); Wikipédia en: "round of 16, season 2016–17" | SUGESTÃO: "Oitavas de final" sempre que a fase tiver 8 jogos e vier logo antes das quartas; fonte: dat
- TAHC-007 (baixa) D autores (lixo) — 2005: RSSSF tahiti05 linha 187: "[?, ?; ?, Walea Kalama (2)]" (autores desconhecidos marcados com "?") | SUGESTÃO: gols_texto "Walea Kalama (2) (Pirae); outros autores desconhecidos" ou vazio; fonte: https://www.rsssf.org/tabl
- TAHC-008 (baixa) B classificação (edições só com a final ou só com o campeão) — 1938-1998: Regra que a coleta diz usar (D-31): edição só com o campeão tem uma linha só na classificação | SUGESTÃO: 1 linha (campeão) nas 19 só com o campeão e 2 (campeão e vice) nas 33 com a final, como a fij-copa; fonte: data/co

## 10. Arquivos e comandos

Código em `coleta/tah-copa/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ftf.py` | Baixa do site da FTF (tps.ftf.pf, aberto sem login) a página de cada temporada da copa, de 2016/17 a 2024/25, para |
| `baixar_rsssf.py` | Guarda em data/coleta/tah-copa/rsssf/ as páginas da RSSSF com a copa da FTF (Coupe de Tahiti, Coupe de Polynésie, Coupe |
| `baixar_wikipedia.py` | Baixa da Wikipédia os artigos da copa da FTF para data/coleta/tah-copa/wikipedia/: a lista de finais em francês ("Coupe |
| `clubes_copa.py` | Identidade dos clubes da copa da FTF (tah-copa): os da tah-1 (coleta/tah-1/clubes_tah.py, carregado com importlib) e os |
| `importar.py` | Copa da FTF (tah-copa): a copa nacional do Taiti e da Polinésia Francesa ("Coupe de Tahiti" nos anos 1960 e 1970, |
| `ler.py` | Leitor da copa da FTF (Coupe de Tahiti / Coupe de Polynésie / Coupe Tahiti Nui) nas páginas da RSSSF |

- Fontes baixadas: `data/coleta/tah-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/tah-copa/pacote/`; relatório: `docs/coleta/tah-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tah-copa/baixar_ftf.py
python coleta/tah-copa/baixar_rsssf.py
python coleta/tah-copa/baixar_wikipedia.py
python coleta/tah-copa/importar.py
python coleta/tah-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py tah-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

