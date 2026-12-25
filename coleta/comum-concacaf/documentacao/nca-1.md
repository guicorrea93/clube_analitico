# Campeonato Nicaraguense (`nca-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/nca-1/pacote/`, do código `coleta/nca-1/` e do relatório `docs/coleta/nca-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 95, de 1933 a 2026 Apertura; 46 sem jogos.
- **Jogos:** 4776 (4762 com placar); **gols:** 13970; **gols com autor:** 3389 (24%); **cartões:** 0.
- **Clubes:** 48; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 95 edições; **tabelas publicadas guardadas para conferência:** 552 linhas.
- **No banco:** sim; **último commit do pacote:** 81bd364e3.
- **Observação da competição:** Campeonato Nacional da Nicarágua de 1933 ao Apertura 2026, uma edição por título, como a lista de campeões da RSSSF (95 títulos): um campeão por ano até 2002/03 (de 1933 a 1984 só o campeão; anos sem campeonato sem edição), Apertura e Clausura em 2003/04 e 2004/05, um título por temporada de 2005/06 a 2016/17 (final entre os campeões do Apertura e do Clausura) e Apertura e Clausura de 2017/18 em diante.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão da Nicarágua (nca-1): o Campeonato Nacional, uma edição por título, como na lista de campeões da
RSSSF (tablesn/nicachamp.html, 95 títulos). Escopo aprovado pelo Guilherme em 15/12/2026 (opção A: a lista inteira):

- 1933 a 1984: um campeão por ano; os anos "not played" da lista (1935-38, 1952, 1957, 1962-64, 1978-79) não têm edição.
  Quase só o campeão (a RSSSF não tem tabelas nem jogos; páginas curtas de 1933, 1934, 1948, 1981 e 1982).
- 1985 a 1994 e 1994/95 a 1996/97: um campeão por ano, com o vice da lista e os poucos jogos que as páginas trazem (finais e
  semifinais).
- 1997/98 a 2002/03: temporada inteira (fase de liga e Hexagonal / Pentagonal com mata-mata).
- 2003/04 e 2004/05: Apertura e Clausura, um título cada ("2003 Apertura", "2004 Clausura", "2004 Apertura", "2005 Clausura").
- 2005/06 a 2016/17: um título por temporada (Apertura e Clausura são fases da edição; o título é da final entre os dois
  campeões, ou de quem ganhou os dois).
- 2017/18 em diante: Apertura e Clausura, um título cada ("2017 Apertura", "2018 Clausura"), até o Apertura 2026
  (nica2027.html, depois da final de 19/12/2026; ordem do Guilherme de 23/12, nas pendências da revisão).
```

**Edições:** 95, uma por título, como a lista de campeões da RSSSF (`nicachamp.html`, 95 títulos). Escopo aprovado pelo Guilherme em 15/12/2026 (opção A: a lista inteira). Um campeão por ano de 1933 a 2002/03 (os anos "not played" da lista, 1935-38, 1952, 1957, 1962-64 e 1978-79, não têm edição); Apertura e Clausura em 2003/04 e 2004/05; um título por temporada de 2005/06 a 2016/17 (o Apertura e o Clausura são fases da edição; decide a final entre os dois campeões, ou ganha quem venceu os dois); Apertura e Clausura de 2017/18 ao Apertura 2026 (`nica2027.html`, depois da final de 19/12/2026; ordem do Guilherme de 23/12).

**Clubes:** nomes e identidades no começo de `coleta/nca-1/clubes_nca.py` (MINT = Walter Ferretti; Municipal Jalapa = ART Jalapa; Export Sébaco = Club Sport Sébaco; San Francisco FC = Masachapa FC = San Francisco Masachapa; Indígenas de Matagalpa = Matagalpa FC; Deportivo Jalapa e ART Jalapa, Deportivo Masachapa e San Francisco Masachapa separados). Homônimos de clubes de outros países levam a cidade ou o país: América de Managua, Juventus de Managua, Ferrocarril de Managua, Club Atlético de Managua, La Salle (Nicarágua), León (Nicarágua), UCA (Nicarágua).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 38.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (57): 1933, 1934, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1953, 1954, 1955, 1956, 1958, 1959, 1960, 1961, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 10): 1985, 1987, 1988, 1989, 1990, 1991, 1995/96, 1996/97, 1997/98, 2011/12.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2004 Apertura (96 de 95), 2006/07 (163 de 162), 2010/11 (143 de 142), 2013/14 (193 de 192).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 6 | 33% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 11 | 332 | 83% | 0% | 85% | 0% | 0% | 0% | 2% | 0.0 |
| 2000s | 12 | 1510 | 93% | 0% | 93% | 0% | 0% | 0% | 31% | 0.0 |
| 2010s | 12 | 1556 | 100% | 0% | 94% | 0% | 0% | 0% | 45% | 0.0 |
| 2020s | 14 | 1372 | 100% | 0% | 92% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1933 a 1984: 0 clubes
- 1985: 2 clubes
- 1986: 0 clubes
- 1987: 2 clubes
- 1988 a 1989: 3 clubes
- 1990: 4 clubes
- 1991: 3 clubes
- 1992 a 1994/95: 0 clubes
- 1995/96 a 1996/97: 4 clubes
- 1997/98 a 1998/99: 10 clubes
- 1999/00: 8 clubes
- 2000/01 a 2003 Apertura: 10 clubes
- 2004 Clausura: 8 clubes
- 2004 Apertura a 2008/09: 10 clubes
- 2009/10 a 2012/13: 8 clubes
- 2013/14 a 2026 Apertura: 10 clubes

**Pontos por vitória:**

- 1933 a 1994/95: 2
- 1995/96 a 2026 Apertura: 3

**Nome oficial:**

- 1933 a 2002/03: Campeonato Nacional de Fútbol de Nicaragua <ano>
- 2003 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2004 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2004 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2005 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2005/06 a 2016/17: Campeonato Nacional de Fútbol de Nicaragua <ano>
- 2017 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2018 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2018 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2019 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2019 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2020 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2020 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2021 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2021 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2022 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2022 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2023 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2023 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2024 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2024 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2025 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2025 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>
- 2026 Clausura: Campeonato Nacional de Fútbol de Nicaragua Clausura <ano>
- 2026 Apertura: Campeonato Nacional de Fútbol de Nicaragua Apertura <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1933 a 1947: só o campeão
- 1948: só o campeão e o vice
- 1949 a 1984: só o campeão
- 1985: jogos incompletos; mata-mata
- 1986: só o campeão
- 1987 a 1988: jogos incompletos; mata-mata
- 1989 a 1990: jogos incompletos; pontos corridos + mata-mata
- 1991: jogos incompletos; mata-mata
- 1992 a 1994: só o campeão
- 1994/95: só o campeão e o vice
- 1995/96: jogos incompletos; pontos corridos + mata-mata
- 1996/97: jogos incompletos; mata-mata
- 1997/98: jogos incompletos; pontos corridos + mata-mata
- 1998/99 a 2005 Clausura: pontos corridos + mata-mata
- 2005/06 a 2010/11: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2011/12: jogos incompletos; mata-mata
- 2012/13 a 2015/16: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2016/17 a 2026 Apertura: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1988: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989: Fase final (liga); Semifinal (mata_mata, jogo_unico)
- 1990: Fase final (liga); Final (mata_mata, jogo_unico)
- 1991: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996/97: Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1997/98: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1998/99: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999/00: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000/01: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2001/02: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2002/03: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004 Clausura: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2005 Clausura: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2005/06: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Fase final do Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2006/07: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Fase final do Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta)
- 2007/08: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta)
- 2008/09: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Fase final do Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta)
- 2009/10: Apertura (liga); Fase final do Apertura (liga); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Fase final do Clausura (liga); Final do Clausura (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010/11: Apertura (liga); Fase final do Apertura (liga); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Fase final do Clausura (liga); Final do Clausura (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011/12: Final do Apertura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta)
- 2012/13: Apertura (liga); Fase final do Apertura (liga); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Fase final do Clausura (liga); Final do Clausura (mata_mata, ida_volta)
- 2013/14: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Fase final do Clausura (liga); Final do Clausura (mata_mata, ida_volta)
- 2014/15: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2015/16: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, ida_volta); Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016/17: Apertura (liga); Fase final do Apertura (liga); Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, ida_volta)
- 2017 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2020 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2020 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2022 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2022 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025 Apertura: Primeira fase (liga); Repescagem (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2026 Clausura: Primeira fase (liga); Repescagem (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2026 Apertura: Primeira fase (liga); Repescagem (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 54 edições
- RSSSF: 40 edições
- calculada: 1 edições

**Observações das edições:**

- 1933: 1º campeonato nacional (RSSSF nica33: quatro participantes, Alas, Sporting Club de Corinto, Metropolitano de León e Diriangén); sem tabela nem jogos
- 1934: RSSSF nica34: o Diriangén abandonou quando liderava, em protesto contra a Asesoría Nacional de Deportes, e o Club Atlético ficou com o título; sem tabela nem jogos
- 1939: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1940: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1941: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1942: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1943: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1944: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1945: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1946: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1947: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1948: RSSSF nica48: Ferrocarril e Diriangén terminaram empatados em pontos; o Diriangén não aceitou o desempate em três jogos em Managua e perdeu por W.O.; Ferrocarril campeão; sem tabela completa nem jogos
- 1949: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1950: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1951: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1951-52 (mesmo campeão); fica o rótulo da lista da RSSSF
- 1953: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1954: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1955: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1956: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1956-57 (mesmo campeão); fica o rótulo da lista da RSSSF
- 1958: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1959: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1960: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1961: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1961-62 (mesmo campeão); fica o rótulo da lista da RSSSF
- 1965: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1964-65 (mesmo campeão); fica o rótulo da lista da RSSSF
- 1966: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1967: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1968: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1969: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1970: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1971: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1972: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1973: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1974: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1975: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1976: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1977: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1977-78 (mesmo campeão); fica o rótulo da lista da RSSSF
- 1980: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1979-80 (mesmo campeão); fica o rótulo da lista da RSSSF
- 1981: RSSSF nica81: Liguilla com Conarca e Diriangén (uma vitória cada); Diriangén campeão; sem tabela nem jogos
- 1982: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1983: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1984: só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época
- 1985: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1986: só o campeão (lista da RSSSF); a página de 1986 lista só os participantes
- 1987: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1988: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1989: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1990: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1991: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1992: só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada
- 1993: só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada
- 1994: só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada
- 1994/95: só o campeão e o vice (RSSSF nica95)
- 1995/96: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1996/97: jogos incompletos: a página da RSSSF só tem a final ou a fase final (semifinais e final); os outros jogos são desconhecidos
- 1997/98: jogos incompletos: a página da RSSSF tem só parte dos jogos da fase de liga (os adiados e os da fase final)
- 2011/12: jogos incompletos: a página da RSSSF tem só as tabelas e as finais do Apertura e do Clausura

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Diriangén: 34
- Real Estelí: 23
- Santa Cecilia: 5
- UCA (Nicarágua): 4
- Walter Ferretti: 4
- Aduana: 3
- América de Managua: 3
- Club Atlético de Managua: 2
- Ferrocarril de Managua: 2
- Flor de Caña: 2
- Deportivo Masaya: 2
- Juventus de Managua: 2
- Managua FC: 2
- Alas: 1
- Lido: 1
- Colegio C-A: 1
- La Salle (Nicarágua): 1
- La Nica: 1
- Búfalos: 1
- Deportivo Jalapa: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1933 | Alas | — |
| 1934 | Club Atlético de Managua | — |
| 1939 | Lido | — |
| 1940 | Diriangén | — |
| 1941 | Diriangén | — |
| 1942 | Diriangén | — |
| 1943 | Diriangén | — |
| 1944 | Diriangén | — |
| 1945 | Diriangén | — |
| 1946 | Ferrocarril de Managua | — |
| 1947 | Colegio C-A | — |
| 1948 | Ferrocarril de Managua | Diriangén |
| 1949 | Diriangén | — |
| 1950 | Aduana | — |
| 1951 | Aduana | — |
| 1953 | Diriangén | — |
| 1954 | La Salle (Nicarágua) | — |
| 1955 | Aduana | — |
| 1956 | Diriangén | — |
| 1958 | Club Atlético de Managua | — |
| 1959 | Diriangén | — |
| 1960 | La Nica | — |
| 1961 | Santa Cecilia | — |
| 1965 | Santa Cecilia | — |
| 1966 | Flor de Caña | — |
| 1967 | Flor de Caña | — |
| 1968 | UCA (Nicarágua) | — |
| 1969 | Diriangén | — |
| 1970 | Diriangén | — |
| 1971 | Santa Cecilia | — |
| 1972 | Santa Cecilia | — |
| 1973 | Santa Cecilia | — |
| 1974 | Diriangén | — |
| 1975 | UCA (Nicarágua) | — |
| 1976 | UCA (Nicarágua) | — |
| 1977 | UCA (Nicarágua) | — |
| 1980 | Búfalos | — |
| 1981 | Diriangén | — |
| 1982 | Diriangén | — |
| 1983 | Diriangén | — |
| 1984 | Deportivo Masaya | — |
| 1985 | América de Managua | Diriangén |
| 1986 | Deportivo Masaya | — |
| 1987 | Diriangén | América de Managua |
| 1988 | América de Managua | Diriangén |
| 1989 | Diriangén | — |
| 1990 | América de Managua | Walter Ferretti |
| 1991 | Real Estelí | Diriangén |
| 1992 | Diriangén | — |
| 1993 | Juventus de Managua | — |
| 1994 | Juventus de Managua | — |
| 1994/95 | Diriangén | Real Estelí |
| 1995/96 | Diriangén | Deportivo Bautista |
| 1996/97 | Diriangén | Real Estelí |
| 1997/98 | Walter Ferretti | Deportivo Masachapa |
| 1998/99 | Real Estelí | Diriangén |
| 1999/00 | Diriangén | Walter Ferretti |
| 2000/01 | Walter Ferretti | Diriangén |
| 2001/02 | Deportivo Jalapa | Walter Ferretti |
| 2002/03 | Real Estelí | Diriangén |
| 2003 Apertura | Real Estelí | Diriangén |
| 2004 Clausura | Real Estelí | Diriangén |
| 2004 Apertura | Diriangén | Real Estelí |
| 2005 Clausura | Diriangén | Parmalat |
| 2005/06 | Diriangén | Real Estelí |
| 2006/07 | Real Estelí | Real Madriz |
| 2007/08 | Real Estelí | Walter Ferretti |
| 2008/09 | Real Estelí | Walter Ferretti |
| 2009/10 | Real Estelí | Walter Ferretti |
| 2010/11 | Real Estelí | Walter Ferretti |
| 2011/12 | Real Estelí | Managua FC |
| 2012/13 | Real Estelí | Walter Ferretti |
| 2013/14 | Real Estelí | Walter Ferretti |
| 2014/15 | Walter Ferretti | Real Estelí |
| 2015/16 | Real Estelí | UNAN Managua |
| 2016/17 | Real Estelí | Walter Ferretti |
| 2017 Apertura | Walter Ferretti | Managua FC |
| 2018 Clausura | Diriangén | Real Estelí |
| 2018 Apertura | Managua FC | Real Estelí |
| 2019 Clausura | Real Estelí | Managua FC |
| 2019 Apertura | Real Estelí | Managua FC |
| 2020 Clausura | Real Estelí | Managua FC |
| 2020 Apertura | Real Estelí | Diriangén |
| 2021 Clausura | Diriangén | Managua FC |
| 2021 Apertura | Diriangén | Real Estelí |
| 2022 Clausura | Diriangén | Walter Ferretti |
| 2022 Apertura | Real Estelí | Walter Ferretti |
| 2023 Clausura | Real Estelí | Diriangén |
| 2023 Apertura | Diriangén | Real Estelí |
| 2024 Clausura | Diriangén | Real Estelí |
| 2024 Apertura | Diriangén | Real Estelí |
| 2025 Clausura | Managua FC | Real Estelí |
| 2025 Apertura | Diriangén | Managua FC |
| 2026 Clausura | Real Estelí | Diriangén |
| 2026 Apertura | Real Estelí | Managua FC |

**Rebaixados marcados na classificação:** 38 em 29 edições (só onde a tabela publicada marca a queda); quem mais caiu: Chinandega FC (4), Xilotepelt (3), San Marcos FC (3), Real Madriz (3), Barrio Cuba (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nca-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **nica04 · 175:** «[in San Marcos; Bluefields dns;» → «[awarded 0-3; in San Marcos; Bluefields dns]»: nota do W.O. quebrada em duas linhas
- **nica04 · 176:** «awarded 0-3]» → «»: pedaço da nota do jogo de cima
- **nica09 · 490:** «semifinals» → «semifinals (end of note)»: 2ª linha de nota lida como título de fase
- **nica2016 · 437:** «Aldrin Lopez, 25  Ulises Pozo 88» → «Aldrin Lopez 25, Ulises Pozo 88»: vírgula fora do lugar nos autores
- **nica98 · 23:** «Postponed Matches» → «Postponed Matches [date unknown]»: jogos adiados sem data
- **nica98 · 79:** «» → «[date unknown]»: 2º par dos jogos remarcados, sem data (o Walter Ferretti já jogou em 28/04)
- **nica98 · 85:** «» → «[date unknown]»: jogo sem data depois do de 10/05 (o Masachapa já jogou em 10/05)
- **nica06 · 154:** «[not played due to colour clash and» → «[not played due to colour clash and Estelí having no away kit; awarded 3-0 to América by match referee but ordered to be replayed by FA]»: nota quebrada em quatro linhas
- **nica06 · 155:** «Estelí having no away kit; awarded» → «»: pedaço da nota do jogo de cima
- **nica06 · 156:** «3-0 to América by match referee but» → «»: pedaço da nota do jogo de cima
- **nica06 · 157:** «ordered to be replayed by FA]» → «»: pedaço da nota do jogo de cima

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **1989 · nica89:21:** [descartado] final repetida da página de 1990; campeão de 1989 pela lista: Diriangén
- **2005/06 · nica06:154:** [descartado] não jogado em 30/10 (choque de uniformes); a federação mandou jogar de novo, e o jogo de 16/11 é o que vale

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **1998/99 · nica99:18:** tabela depois da 25ª rodada (a página a repete na linha 216; as rodadas 26 e 27 vêm depois)
- **1998/99 · nica99:218:** tabela depois da 25ª rodada (as rodadas 26 e 27 vêm depois, linha 238)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 25)

- **1988:** final América bt Diriangén: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **1989:** a página nica89 põe na final "América bt Walter Ferretti", a mesma linha da página de 1990; a lista de campeões da RSSSF dá o Diriangén campeão de 1989: vale a lista, e a final de nica89 sai (CORRIGE)
- **1989:** Diriangén 3-2 América: o único resultado conhecido do Hexagonal ("Known Result")
- **1990:** final América bt Walter Ferretti: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **1990:** do Hexagonal só os dois resultados conhecidos
- **1995/96:** nicacup96: da fase de liga só um jogo (San Marcos 1-0 Diriangén, 07/01/1996); semifinais e final
- **1997/98:** a classificação é a tabela publicada (27 rodadas, sem os gols); a ordem do Hexagonal fica no campeão e no vice da lista (Walter Ferretti campeão, Masachapa vice)
- **1997/98:** os jogos adiados e remarcados da página que vêm sem data ficam sem data (não herdam a da rodada de cima)
- **1998/99:** a tabela da página é a da 25ª rodada (as rodadas 26 e 27 vêm depois, e três jogos ficaram sem placar: "Chinandega - Jalapa", "San Marcos - Barrio Cuba", "Matagalpa - Jalapa"); a classificação é calculada (D-02: fase alcançada e todos os jogos)
- **1998/99:** "FC Carazo (San Marcos)" da tabela é o San Marcos dos jogos (San Marcos FC)
- **1999/00:** Chinandega: a tabela marca "Relegated", mas a página diz "Chinandega's relegation apparently revoked" (jogou 2000/01): não conta como rebaixado
- **1999/00:** disputa do 3º lugar "San Marcos w/o Estelí [Estelí dns]": W.O. para o San Marcos (entra na conta dos dois clubes); o San Marcos fica em 3º e o Real Estelí em 4º
- **2005/06:** América x Real Estelí de 30/10/2005 (Apertura, rodada 15): não jogado por choque de uniformes; o árbitro deu 3-0 ao América, mas a federação mandou jogar de novo: vale o jogo de 16/11 (Real Estelí 1-0), e o de 30/10 sai
- **2005/06:** título decidido na "Overall Championship Final" entre o campeão do Apertura (Diriangén) e o do Clausura (Real Estelí): Diriangén pelo gol fora
- **2006/07:** a página não traz final entre os campeões: a final do Clausura (Real Estelí x Real Madriz) é seguida de "Champions: Real Estelí"; campeão e vice pela lista
- **2006/07:** Scorpión rebaixado à força ("NB: Scorpión forcibly relegated to third level"): fica no fim, abaixo do Bluefields, como na tabela acumulada ("-.Scorpión", abaixo da linha; NCA1-003)
- **2026 Apertura:** San Marcos x Matagalpa de 24/10/2026: a RSSSF dá W.O. 0-3 ("awarded 0-3; originally 0-0"), e a tabela da Liga Primera de 03/12 (na Wikipédia es) conta o 0-0 de campo; fica a RSSSF, com a divergência na observação do jogo (a ordem final não muda; NCA1-004)
- **2026 Clausura:** Real Madriz rebaixado pela La Prensa (26/04/2026) e pela Wikipédia es: a página nica2026 não traz nota de rebaixamento (NCA1-002)
- **2007/08:** Real Estelí ganhou o Apertura e o Clausura: campeão sem final
- **2008/09:** Real Estelí ganhou o Apertura e o Clausura: campeão sem final
- **2009/10:** a "Grand Final" (Real Estelí x Walter Ferretti) vem depois da tabela acumulada na página: entra como a final da temporada
- **2011/12:** Real Estelí ganhou o Apertura e o Clausura: campeão sem final; a página só tem as tabelas e as finais, e a classificação é a tabela acumulada (o vice é o 2º dela, o Managua FC, e não o Diriangén, que perdeu a final do Clausura: a lista da RSSSF não dá vice)
- **2012/13:** Real Estelí ganhou o Apertura e o Clausura: campeão sem final
- **2013/14:** Real Estelí ganhou o Apertura e o Clausura: campeão sem final; a lista da RSSSF não dá vice, e a classificação é a calculada (D-02): o Walter Ferretti (finalista do Apertura) fica à frente do Diriangén (finalista do Clausura) pelos pontos
- **2016/17:** Real Estelí ganhou o Apertura e o Clausura: campeão sem final

### Identidade dos clubes

Regras em `coleta/nca-1/clubes_nca.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão da Nicarágua: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 15/12/2026 com a lista de fundações da RSSSF
(tablesn/nicafound.html, em data/coleta/nca-1/rsssf/) e as notas das páginas de temporada:
- nome pelo qual o clube é conhecido, com as grafias de cada fonte ("Diriangén FC (Diriamba)", "FC Diriangén", "Dirangén";
  "Real (Estelí)", "FC Real", "Estelí"; "Real (Madriz)", "Madriz"; "W. Ferretti", "Ferretti");
- o mesmo clube com outro nome: MINT = Walter Ferretti ("founded 1987 as MINT and renamed Walter Ferretti in 1991", nica07);
  Alcaldía de Managua = Managua FC (nica06); Municipal Jalapa = ART Jalapa (ART Municipal Jalapa, 2011); Export Sébaco =
  Club Sport Sébaco ("Export Sébaco FC were renamed Club Sport Sébaco FC", nica2023); San Francisco FC (San Rafael del Sur,
  2017/18) = Masachapa FC (2023/24): os dois são o FC San Francisco Masachapa, fundado em 2009 (nicafound); FC Chinandega
  (1997-2002) = Chinandega FC (fundado em 1975); Deportivo Ocotal = CD Ocotal; UNAN-Investa (2001/02) = UNAN Managua (o time
  da universidade); Real Matagalpa (1998/99) e Indígenas de Matagalpa (2022 em diante, o apelido) = Matagalpa FC (fundado em
  1995; a RSSSF escreve "Matagalpa" nos jogos e o ogol "Matagalpa FC"); FC Carazo (San Marcos), na tabela de 1998/99 = San
  Marcos dos jogos = San Marcos FC;
- clubes diferentes (nicafound): Deportivo Jalapa (1995-2008) e ART Jalapa (2011); Deportivo Masachapa (1982) e San Francisco
  Masachapa (2009); Real Estelí e Atlético Estelí (2000-2006); Chinandega FC, VCP Chinandega (2006-2010) e Scorpión; Club de
  Sébaco (2001/02), Deportivo Sébaco (CD Sébaco, 2014-2018, dissolvido) e Club Sport Sébaco (Export Sébaco, 2018); Junior de San
  Rafael del Sur (2001/02) e Junior de Managua (2015);
- homônimo de clube do banco ou de outro pacote leva a cidade ou o país: América de Managua, Juventus de Managua, Ferrocarril
  de Managua, Club Atlético de Managua, La Salle (Nicarágua), León (Nicarágua), UCA (Nicarágua).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (46) e com parte dos jogos (10):** de 1933 a 1984 só o campeão; de 1985 a 1996/97 o campeão, o vice e as finais ou semifinais que as páginas trazem; 1997/98 e 2011/12, as tabelas e a fase final (a página não tem todos os jogos da fase de liga).
- **Edições sem jogos** (46): 1933, 1934, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1953, 1954, 1955, 1956, 1958, 1959, 1960, 1961, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1980, 1981, 1982, 1983, 1984, 1986, 1992, 1993, 1994, 1994/95.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 41 edições só com o campeão (1933 a 1984): a RSSSF não tem tabelas nem jogos; os anos "not played" da lista não têm edição. Fonte que resolveria: La Prensa / El Nuevo Diario da época ou a FENIFUT.
- De 1985 a 1996/97, só o campeão, o vice e as finais ou semifinais que as páginas trazem; 1997/98 e 2011/12 com a tabela publicada e parte dos jogos.
- Vitórias sem placar ("bt") entram como vitória sem placar conhecido; as que a página marca como W.O. ("forfeit", "dns") entram como W.O.
- 1989: a final da página é a de 1990 repetida; vale o campeão da lista (Diriangén) e a linha sai.
- Identidades pela lista de fundações da RSSSF (nicafound.html): Indígenas de Matagalpa = Matagalpa FC; San Francisco FC = Masachapa FC; Deportivo Jalapa e ART Jalapa, Deportivo Masachapa e San Francisco Masachapa separados. Club de Sébaco (2001/02) e Deportivo Sébaco (2014-2018) separados sem fonte que diga se são o mesmo clube.
- A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-nca-1/).
- O Apertura 2026 (nica2027.html) entrou em 23/12, depois da final de 19/12 (Real Estelí nos pênaltis), nas pendências da revisão.
- Abertos da revisão de 24/12: NCA1-007 (as tabelas da Wikipédia es de 2023 Apertura e 2025 Clausura divergem da RSSSF; falta uma 3ª fonte, e fica a RSSSF); NCA1-008 (recarga do banco e do painel: o pacote está pronto, o testar_carga dá OK); NCA1-010 (no painel, mostrar "–" onde o pacote não tem gols, 1997/98).
- 1999/00: quem ganhou por W.O. a disputa do 3º lugar fica em 3º (San Marcos 3º, Real Estelí 4º). 2006/07: Scorpión em 10º, abaixo da linha (ABAIXO_DA_LINHA). 2026 Clausura: Real Madriz rebaixado pela La Prensa.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/nca-1.md`):

- NCA1-001 (alta) B rebaixados — 1998/99; 2006/07; 2007/08; 2013/14: nica99 l.243: "First six (after 27 rounds) qualify for Hexagonal, bottom team relegated" (o último é o Matagalpa; Bautista e Masachapa "apparently withdrew", não caíram); nica07 l.397-399: "-.Scorpión (Chinandega) 27 7 2
- NCA1-002 (alta) B rebaixados — 2026 Clausura: A página nica2026 da RSSSF não tem tabela anual nem nota de rebaixamento, mas: La Prensa 26/04/2026 ("el Real Madriz descendió una temporada después de haber regresado a la máxima categoría"; "La UNAN quedó en el penúlti
- NCA1-003 (media) B classificação — 2006/07: nica07 l.384-399 (Aggregate Table): "9.Deportivo Bluefields ... 23 Relegation Playoff" e, abaixo da linha, "-.Scorpión ... 23 Relegated"; "due to this, Bluefields (who had otherwise finished last on goal difference) will
- NCA1-004 (media) C jogos — 2026 Apertura: Wikipédia es, Torneo Apertura 2026 (Nicaragua): matriz "partido_SMA_MAT = 0-0" e tabela (fonte ligaprimera.com, atualizada em 03/12/2026) com San Marcos 5-3-10 18-28 e Matagalpa 3-1-14 9-41, isto é, o 0-0 de campo; a RSS
- NCA1-005 (media) D artilheiros — 2008/09; 2009/10; 2010/11; 2013/14: D-75: artilheiro só onde duas fontes se conferem. As páginas nica09, nica2010, nica2011 e nica2014 não têm lista de artilheiros; a Wikipédia es (Liga Primera de Nicaragua, "Máximo goleador") só tem de 2017 Apertura em di
- NCA1-006 (baixa) A edições — 1951; 1956; 1961; 1965; 1977; 1980: Wikipédia es (Liga Primera de Nicaragua, tabela de campeões e Palmarés) e en (Liga Primera, List of champions) dão 1951-52, 1956-57, 1961-62, 1964-65, 1977-78 e 1979-80 para os mesmos campeões; a en "List of Liga Primera
- NCA1-007 (baixa) C jogos — 2023 Apertura; 2025 Clausura: Wikipédia es (Torneo Apertura 2023 e Torneo Clausura 2025 (Nicaragua), tabelas com fonte ligaprimera.com): 2023 Apertura SF Masachapa 5-3-10 16-35, Real Estelí 13-2-3 37-10, Matagalpa 5-4-9 24-27; 2025 Clausura Sébaco 18
- NCA1-009 (baixa) E clubes — várias (1933-1986): A coleta não usou a Wikipédia (só a RSSSF; não há data/coleta/nca-1/wikipedia/); o nome vem da lista da RSSSF (nicachamp.html). | SUGESTÃO: rótulo "rsssf-lista:" em vez de "wikipedia:"; mexer em: coleta/nca-1/importar.py

## 10. Arquivos e comandos

Código em `coleta/nca-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão da Nicarágua para data/coleta/nca-1/rsssf/: a lista de campeões |
| `clubes_nca.py` | Identidade dos clubes da 1ª divisão da Nicarágua: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão da Nicarágua (nca-1): o Campeonato Nacional, uma edição por título, como na lista de campeões da |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Nicarágua, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão da Nicarágua e grava o pacote em data/coleta/nca-1/pacote/ e o relatório em docs/coleta/nca-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão da Nicarágua nas páginas da RSSSF (data/coleta/nca-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Na Nicarágua não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/nca-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-nca-1/`.
- Pacote: `data/coleta/nca-1/pacote/`; relatório: `docs/coleta/nca-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nca-1/baixar_rsssf.py
python coleta/nca-1/importar.py
python coleta/nca-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py nca-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

