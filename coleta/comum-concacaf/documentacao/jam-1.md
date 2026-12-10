# Campeonato Jamaicano (`jam-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/jam-1/pacote/`, do código `coleta/jam-1/` e do relatório `docs/coleta/jam-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 52, de 1973/74 a 2025/26; 17 sem jogos.
- **Jogos:** 5672 (5651 com placar); **gols:** 13356; **gols com autor:** 2461 (18%); **cartões:** 0.
- **Clubes:** 55; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 51 edições; **tabelas publicadas guardadas para conferência:** 451 linhas.
- **No banco:** ainda não; **último commit do pacote:** 74715107.
- **Observação da competição:** National League (hoje Jamaica Premier League) de 1973/74 a 2025/26, uma edição por temporada, como a lista da RSSSF (50 títulos; 1978/79 e 2019/20 abandonadas, sem campeão). Até 1996/97 só as finais (quando a página tem) ou só o campeão e o vice. O All-Island Championship (1933/34 e 1951/52) fica fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão da Jamaica (jam-1): a National League, hoje Jamaica Premier League, como na lista de campeões da
RSSSF (tablesj/jamchamp.html, 50 títulos de 1973/74 a 2025/26). Escopo decidido em 02/12/2026 (ok do Guilherme):

- uma edição por temporada da lista ("1973/74"... "2021", "2022", "2022/23"...); 1978/79 e 2019/20 (abandonadas) entram sem
  campeão; 1981/82 e 2020/21 (sem campeonato) não têm edição;
- o All-Island Football Championship (1933/34 e 1951/52, duas finais avulsas) fica fora.

Fontes: a página da temporada da RSSSF (casada pelo título, "Jamaica 1999/2000"). Até 1996/97 as páginas misturam a liga
de Kingston (KSAFA) e trazem da National League no máximo a final: entram só as finais (FINAIS); os anos sem final na
página ficam só com o campeão e o vice. Atenção: a página jam83 traz a temporada que as fontes atuais chamam de 1983/84
(e a jam82 a de 1982/83), como a nota da lista de campeões. De 1997/98 em diante, o trecho da 1ª divisão vai do título
("Craven "A" National Premier League", "Jamaica Premier League"...) até as copas ou a 2ª divisão.
```

**Edições:** 52, uma por temporada, como a lista de campeões da RSSSF (`jamchamp.html`, 50 títulos de 1973/74 a 2025/26). Escopo decidido em 02/12/2026: a National League, hoje Jamaica Premier League; 1978/79 e 2019/20 (abandonadas) entram sem campeão; 1981/82 e 2020/21 (sem campeonato) não têm edição; o All-Island Football Championship (1933/34 e 1951/52, duas finais avulsas) fica fora.

**Fontes:** RSSSF (`data/coleta/jam-1/rsssf/`). A ESPN não cobre a liga jamaicana.

**Clubes:** nomes e identidades no começo de `coleta/jam-1/clubes_jam.py`. Pela regra do plano (mudança de cidade = outro clube), o Hazard United de May Pen (até 2000/01, campeão de 1992/93) é outro clube que o Portmore United (Hazard United em Portmore de 2001 a 2003): a RSSSF e o clube contam os 8 títulos juntos, aqui são 1 + 7. Seba United = Montego Bay United (mesma cidade).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (8; motivo no relatório, na edição): 1998/99, 1999/00, 2000/01, 2002/03, 2003/04, 2004/05, 2009/10, 2022/23.
- **Edições sem tabela para conferir** (25): 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 2019/20.
- **Edições com menos jogos que o esperado:** 1998/99 (130 de 134), 1999/00 (130 de 167), 2000/01 (146 de 286), 2001/02 (149 de 198), 2002/03 (195 de 252), 2003/04 (200 de 260), 2004/05 (206 de 404), 2008/09 (233 de 230), 2014/15 (205 de 203), 2015/16 (204 de 203), 2016/17 (212 de 207), 2025/26 (284 de 283).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 7 | 3 | 33% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 9 | 6 | 33% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 415 | 94% | 0% | 93% | 0% | 0% | 0% | 1% | 0.0 |
| 2000s | 10 | 1990 | 100% | 0% | 98% | 1% | 0% | 0% | 52% | 0.0 |
| 2010s | 10 | 2100 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1158 | 100% | 0% | 95% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1973/74 a 1974/75: 2 clubes
- 1975/76: 0 clubes
- 1976/77: 2 clubes
- 1977/78 a 1982/83: 0 clubes
- 1983/84: 3 clubes
- 1984/85: 2 clubes
- 1985/86 a 1995/96: 0 clubes
- 1996/97: 4 clubes
- 1997/98: 14 clubes
- 1998/99: 12 clubes
- 1999/00 a 2001/02: 10 clubes
- 2002/03 a 2019/20: 12 clubes
- 2021: 11 clubes
- 2022: 12 clubes
- 2022/23 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1973/74 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1973/74 a 1996/97: National League <ano>
- 1997/98 a 2021: National Premier League <ano>
- 2022 a 2025/26: Jamaica Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1973/74 a 1974/75: jogos incompletos; mata-mata
- 1975/76: sem jogos (só a tabela final)
- 1976/77: jogos incompletos; mata-mata
- 1977/78 a 1982/83: sem jogos (só a tabela final)
- 1983/84 a 1984/85: jogos incompletos; mata-mata
- 1985/86 a 1995/96: sem jogos (só a tabela final)
- 1996/97: jogos incompletos; mata-mata
- 1997/98: jogos incompletos; pontos corridos + desempate + mata-mata
- 1998/99 a 1999/00: pontos corridos + mata-mata
- 2000/01 a 2004/05: pontos corridos + desempate + pontos corridos + mata-mata
- 2005/06 a 2006/07: pontos corridos + desempate
- 2007/08 a 2010/11: pontos corridos + desempate + pontos corridos
- 2011/12: pontos corridos
- 2012/13: pontos corridos + desempate + pontos corridos
- 2013/14 a 2017/18: pontos corridos + mata-mata
- 2018/19: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2019/20: pontos corridos
- 2021 a 2025/26: pontos corridos + mata-mata + pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1983/84: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1996/97: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1997/98: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1998/99: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1999/00: Primeira fase (liga); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2000/01: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Segunda fase (liga); Terceira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2001/02: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Terceira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2002/03: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Terceira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003/04: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Terceira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004/05: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Segunda fase (liga); Terceira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2005/06: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico)
- 2006/07: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico)
- 2007/08: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Grupo do rebaixamento (liga); Fase final (liga)
- 2008/09: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Grupo do rebaixamento (liga); Fase final (liga)
- 2009/10: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Grupo do rebaixamento (liga); Fase final (liga)
- 2010/11: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Grupo do rebaixamento (liga); Fase final (liga)
- 2011/12: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2012/13: Primeira fase (liga); Desempate - final de turno (mata_mata, jogo_unico); Grupo do rebaixamento (liga); Fase final (liga)
- 2013/14: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2014/15: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2015/16: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2016/17: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2017/18: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2018/19: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2022: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2022/23: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2023/24: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2024/25: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2025/26: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 28 edições
- lista de campeões da RSSSF: 22 edições
- calculada: 1 edições

**Observações das edições:**

- 1973/74: jogos incompletos: só a final (e as semifinais, quando há) da National League: a página não tem a fase anterior
- 1974/75: jogos incompletos: só a final (e as semifinais, quando há) da National League: a página não tem a fase anterior
- 1975/76: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1976/77: jogos incompletos: só a final (e as semifinais, quando há) da National League: a página não tem a fase anterior
- 1977/78: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1978/79: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista; temporada abandonada, sem título
- 1979/80: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1980/81: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1982/83: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1983/84: jogos incompletos: só a final (e as semifinais, quando há) da National League: a página não tem a fase anterior
- 1984/85: jogos incompletos: só a final (e as semifinais, quando há) da National League: a página não tem a fase anterior
- 1985/86: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1986/87: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1987/88: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1988/89: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1989/90: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1990/91: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1991/92: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1992/93: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1993/94: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1994/95: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1995/96: sem a fase de liga na página da RSSSF: só o campeão e o vice da lista
- 1996/97: jogos incompletos: só a final (e as semifinais, quando há) da National League: a página não tem a fase anterior
- 1997/98: jogos incompletos: a página só tem parte dos resultados da fase de liga; a tabela publicada só traz os pontos
- 2011/12: jogos do ogol (a página da RSSSF só tem as tabelas); sem as finais de turno, que o ogol não traz
- 2019/20: temporada abandonada, sem título (pandemia de covid-19); a classificação é a tabela do momento

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Portmore United: 7
- Santos de Kingston: 5
- Arnett Gardens: 5
- Tivoli Gardens: 5
- Harbour View: 5
- Cavalier: 4
- Montego Bay United: 4
- Boys' Town: 3
- Reno: 3
- Wadadah: 2
- Violet Kickers: 2
- Waterhouse: 2
- Jamaica Defence Force: 1
- Hazard United: 1
- Mount Pleasant: 1
- Sem campeão: 1978/79, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1973/74 | Santos de Kingston | Boys' Town |
| 1974/75 | Santos de Kingston | Boys' Town |
| 1975/76 | Santos de Kingston | Cavalier |
| 1976/77 | Santos de Kingston | Cavalier |
| 1977/78 | Arnett Gardens | Harbour View |
| 1978/79 | — | — |
| 1979/80 | Santos de Kingston | Cavalier |
| 1980/81 | Cavalier | Thunderbolts |
| 1982/83 | Tivoli Gardens | Santos de Kingston |
| 1983/84 | Boys' Town | Tivoli Gardens |
| 1984/85 | Jamaica Defence Force | Montego Bay United |
| 1985/86 | Boys' Town | Harbour View |
| 1986/87 | Montego Bay United | Boys' Town |
| 1987/88 | Wadadah | Reno |
| 1988/89 | Boys' Town | Montego Bay United |
| 1989/90 | Reno | Black Lions |
| 1990/91 | Reno | Arnett Gardens |
| 1991/92 | Wadadah | Reno |
| 1992/93 | Hazard United | Arnett Gardens |
| 1993/94 | Violet Kickers | Montego Bay United |
| 1994/95 | Reno | Constant Spring |
| 1995/96 | Violet Kickers | Reno |
| 1996/97 | Montego Bay United | Arnett Gardens |
| 1997/98 | Waterhouse | Montego Bay United |
| 1998/99 | Tivoli Gardens | Harbour View |
| 1999/00 | Harbour View | Waterhouse |
| 2000/01 | Arnett Gardens | Waterhouse |
| 2001/02 | Arnett Gardens | Portmore United |
| 2002/03 | Portmore United | Arnett Gardens |
| 2003/04 | Tivoli Gardens | Harbour View |
| 2004/05 | Portmore United | Tivoli Gardens |
| 2005/06 | Waterhouse | Harbour View |
| 2006/07 | Harbour View | Portmore United |
| 2007/08 | Portmore United | Tivoli Gardens |
| 2008/09 | Tivoli Gardens | Portmore United |
| 2009/10 | Harbour View | Tivoli Gardens |
| 2010/11 | Tivoli Gardens | Boys' Town |
| 2011/12 | Portmore United | Boys' Town |
| 2012/13 | Harbour View | Waterhouse |
| 2013/14 | Montego Bay United | Waterhouse |
| 2014/15 | Arnett Gardens | Montego Bay United |
| 2015/16 | Montego Bay United | Portmore United |
| 2016/17 | Arnett Gardens | Portmore United |
| 2017/18 | Portmore United | Waterhouse |
| 2018/19 | Portmore United | Waterhouse |
| 2019/20 | — | — |
| 2021 | Cavalier | Waterhouse |
| 2022 | Harbour View | Dunbeholden |
| 2022/23 | Mount Pleasant | Cavalier |
| 2023/24 | Cavalier | Mount Pleasant |
| 2024/25 | Cavalier | Mount Pleasant |
| 2025/26 | Portmore United | Cavalier |

**Rebaixados marcados na classificação:** 48 em 24 edições (só onde a tabela publicada marca a queda); quem mais caiu: Montego Bay United (4), Reno (4), Constant Spring (2), Wadadah (2), Rivoli United (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1999/00: Reno +1
- 2000/01: Arnett Gardens +3
- 2000/01: Waterhouse +1
- 2000/01: Harbour View +4
- 2001/02: Arnett Gardens +3
- 2001/02: Harbour View +3
- 2001/02: Tivoli Gardens +1
- 2001/02: Constant Spring +1
- 2002/03: Portmore United +3
- 2002/03: Arnett Gardens +3
- 2002/03: Harbour View +1
- 2002/03: Waterhouse +1
- 2002/03: Constant Spring +2
- 2002/03: Bull Bay -2
- 2003/04: Tivoli Gardens +3
- 2003/04: Harbour View +1
- 2003/04: Waterhouse +3
- 2003/04: Rivoli United +1
- 2004/05: Portmore United +3
- 2004/05: Harbour View +3
- 2004/05: Waterhouse +2
- 2022/23: Chapelton Maroons -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/jam-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **jam01 · 308:** «bt      Seba U.         [inferred (awarded 0-0 win?)]» → «awd     Seba U.         [awarded to Hazard U. (inferred)]»: "bt" (venceu) sem placar, com a nota da RSSSF de que a vitória foi dada fora de campo (inferida): vira jogo decidido a favor do Hazard United; o leitor lia a nota como clube

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **1997/98 · jam98:258:** [descartado] "Constant 3-0 Waterside": o Waterside não é da liga (a tabela publicada tem 14 clubes, sem ele); provável erro da página, a conferir no Gleaner

### Divergências entre fontes já explicadas (`EXPLICACOES`, 11)

- **1998/99:** a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- **1999/00:** a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- **1999/00:** a própria página avisa que a tabela somada tem jogos faltando ("NB: matches missing!") e dá a tabela do jornal à parte; pontos de bônus da Heroes Cup e das finais de turno
- **2000/01:** a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- **2002/03:** a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- **2003/04:** a página avisa que a tabela publicada tem pontos que não fecham (Waterhouse com 53 em vez de 51, Village com 56 em vez de 57, um empate dado como vitória 2-0 contra o Star Cosmos); um ou dois resultados divergem
- **2004/05:** a página avisa que a campanha do Waterhouse na segunda fase não fecha com os jogos confirmados pelos jornais; Waterhouse e Wadadah com um resultado trocado entre os jogos e a tabela
- **2008/09:** Portmore United e Rivoli United: um jogo a menos nos jogos da página do que na tabela (com um empate)
- **2009/10:** Arnett Gardens e August Town: um resultado invertido entre os jogos da página e a tabela do grupo do rebaixamento
- **2010/11:** Tivoli Gardens e Benfica: dois jogos entre eles faltam na página (a tabela os conta)
- **2022/23:** Cavalier: um resultado diferente entre os jogos da página e a tabela (vitória a mais e três gols)

### Identidade dos clubes

Regras em `coleta/jam-1/clubes_jam.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão da Jamaica: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Tivoli Gardens, Harbour View, Arnett Gardens, Waterhouse, Portmore United, Cavalier),
  com as grafias e abreviações das páginas ("Tivoli G", "Seba U", "J.D.F", "Wahdadah");
- o mesmo clube com outro nome na mesma cidade: Seba United = Montego Bay United (renomeado em 2011); Hazard United em
  Portmore (2001-2003) = Portmore United (renomeado em 2003);
- clube diferente por mudança de cidade (regra do plano; decisão do Guilherme em 02/12): o Hazard United de May Pen (até
  2000/01, campeão de 1992/93) é outro clube que o Hazard United / Portmore United de Portmore (2001/02 em diante); a RSSSF
  e o clube contam os 8 títulos juntos (divergência no relatório);
- o Village United aparece em Falmouth e, em 2010/11, em Montego Bay: tratado como o mesmo clube (só a página muda o lugar);
- nome que já existe no banco ou em outro pacote: a cidade ("Santos de Kingston", "Benfica de Lime Hall",
  "Waterside de Kingston").

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (17) e só com a final (7):** até 1996/97 as páginas da RSSSF misturam a liga de Kingston (KSAFA) e trazem da National League no máximo a final; entram só as finais (1973/74, 1974/75, 1976/77, 1983/84, 1984/85 e 1996/97) e os outros anos só com o campeão e o vice. A página `jam83` traz a temporada que as fontes atuais chamam de 1983/84 (nota da lista de campeões). 2011/12: a página só tem as tabelas; os jogos vêm do ogol.
- **Edições sem jogos** (17): 1975/76, 1977/78, 1978/79, 1979/80, 1980/81, 1982/83, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1973/74 a 1996/97: só as finais (6 anos) ou só o campeão e o vice; a RSSSF não tem a fase de liga (e não tem página de 1985/86 a 1995/96). Fonte que resolveria: Gleaner / Jamaica Observer da época ou a JFF.
- 1998/99 a 2002/03: jogos só com o resultado (sem placar) na página, fora dos jogos; 2011/12 só com a tabela.
- Hazard United de May Pen separado do Portmore United (regra do plano); a RSSSF conta os 8 títulos juntos.
- A ESPN não cobre a liga; o ogol tem a liga (`/competicao/liga-jamaicana`) e pode completar hora e data num passo futuro.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/jam-1.md`):

- JAM1-001 (alta) B classificação (clube perdido) — 1998/99: RSSSF jam99, linha 22: " 7.Olympic Gardens (Kingston?) 22 8 4 10 25-33 28" (12 clubes); a "?" dentro dos parênteses derruba a linha | SUGESTÃO: Olympic Gardens 7º (22 j, 8-4-10, 25-33, 28 pts), Constant Spring 8º ... Leg
- JAM1-002 (alta) A/B pódio (3º e 4º lugar) — 2009/10; 2012/13; 2018/19; 2021; 2022; 2023/24 (e semifinalista abaixo do 4º em 1999/00 e 2017/18): Wikipédia en "Jamaica Premier League", tabela "Finalists by Season" (3º/4º): 2009/10 Waterhouse/St. George's; 2012/13 Portmore/Arnett; 2018/19 Cavalier 1-0 Mount Pleasant; 2021 Tivoli 1-1 (4-3 pen) Mount Pleasant; 2022 C
- JAM1-003 (alta) B classificação (calculada com resultados parciais) — 1997/98: RSSSF jam98, linhas 13-30, "Table [only points totals of top-4 confirmed]": Arnett 54, Waterhouse 51, Tivoli 49, Seba United 44, Constant Spring 42, Harbour View 39, Wadadah 36, Hazard 35, Legend 34, Olympic Gardens 30, 
- JAM1-004 (media) C fases e jogos repetidos — 1997/98: RSSSF jam98: "Championship Playoff" no alto (linhas 32-41) e repetido no fim (285-294); "Available results" = liga; linha 156 "Mid-season Final [not league match]"; datas "[Apr 15 ...; Apr 22 ...]" e "[Apr 25 ...; May 3 
- JAM1-005 (media) C jogos de outra competição — 2000/01: RSSSF jam01, linhas 449-478: "\"Jackie Bell Knockout Competition\" 2000/01 [cup tournament for the Kingston and St. Andrew district]", logo depois de "Arnett Gardens (Kingston) Champions 2000/01" | SUGESTÃO: cortar o tre
- JAM1-006 (media) C datas (ano errado) — 2007/08 (150 jogos); 2018/19 (100); 2023/24 (143); 2025/26 (231, 223 deles com data em 2027): RSSSF jam2026, linhas 142-163: "Round 10 [Dec 7] [Dec 8] [Jan 1] / Round 11 [Dec 10] ..." (o leitor faz dezembro->janeiro duas vezes); Wikipédia en "2025–26 Jamaica Premier League": temporada de set/2025 a mai/2026 | SUG
- JAM1-007 (media) C datas do mata-mata (herdadas) — 1998/99; 2001/02 a 2004/05; 2015/16; 2018/19; 2021; 2022; 2022/23; 2023/24; 2025/26: RSSSF jam2022, linhas 300-326: "First Legs [Jun 20]", "Second Legs [Jun 23]", "Third Place Match [Jul 3]", "Final [Jul 3]"; Wikipédia en "2015–16 National Premier League": final em 01/05/2016 | SUGESTÃO: data do título d
- JAM1-008 (baixa) C fase fora da tabela sem "Desempate" — 2000/01 a 2012/13: Plano de coleta, seção 2.2: "os jogos extras ... que não contam na tabela ficam numa fase cujo nome começa por \"Desempate\"" | SUGESTÃO: renomear para "Desempate - final de turno" (ou o agente 1 aceitar uma lista de fas
- JAM1-009 (baixa) C cobertura (fonte nova) — 2011/12: ogol tem o calendário da National Premier League 2011/2012 (edição 52890; página 2 baixada, com jogos desde 02/11/2011) | SUGESTÃO: completar os jogos pelo ogol (em lote, página a página; o ogol às vezes devolve a página
- JAM1-011 (baixa) F ordem das fases — 2000/01; 2004/05: data/coleta/jam-1/pacote/fases.csv: "2000/01,3,Terceira fase" e "2000/01,4,Segunda fase" (o mesmo em 2004/05); pelas datas, a Segunda fase (2000-11-29 a 2001-01-07) vem antes da Terceira (2001-01-31 a 2001-04-25) | SUGES

## 10. Arquivos e comandos

Código em `coleta/jam-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão da Jamaica para data/coleta/jam-1/rsssf/: a lista de campeões (jamchamp.html), as |
| `clubes_jam.py` | Identidade dos clubes da 1ª divisão da Jamaica: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão da Jamaica (jam-1): a National League, hoje Jamaica Premier League, como na lista de campeões da |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Jamaica, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão da Jamaica e grava o pacote em data/coleta/jam-1/pacote/ e o relatório em docs/coleta/jam-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão da Jamaica nas páginas da RSSSF (data/coleta/jam-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com a ESPN (o ogol entra em 2025 e 2026). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/jam-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-jam-1/`.
- Pacote: `data/coleta/jam-1/pacote/`; relatório: `docs/coleta/jam-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/jam-1/baixar_rsssf.py
python coleta/jam-1/importar.py
python coleta/jam-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py jam-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

