# Campeonato Kuwaitiano (`kuw-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/kuw-1/pacote/`, do código `coleta/kuw-1/` e do relatório `docs/coleta/kuw-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 64, de 1961/62 a 2025/26; 22 sem jogos.
- **Jogos:** 3885 (3884 com placar); **gols:** 10998; **gols com autor:** 1602 (15%); **cartões:** 0.
- **Clubes:** 19; **artilheiros:** 2 edições com artilheiro (3 linhas, com empates).
- **Classificação final:** 64 edições; **tabelas publicadas guardadas para conferência:** 722 linhas.
- **No banco:** ainda não; **último commit do pacote:** 98d61c84.
- **Observação da competição:** a liga nacional desde 1961/62 (Kuwaiti League; hoje Kuwaiti Premier League); a liga não oficial de 1953 a 1961 não entra; 1990/91 não houve (Guerra do Golfo)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 64. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1961/62 a 2025/26, as 64 edições da lista de campeões da RSSSF; 1990/91 não houve, pela Guerra do Golfo; 2026/27, em andamento, fica de fora). De 1961/62 a 1982/83 só a tabela final e os desempates do título (1963/64, 1971/72 e 1980/81); jogos de 1983/84 em diante, onde a RSSSF ou o ogol têm. Temporadas em fases: 1991/92, 1993/94, 1995/96, 1996/97, 1998/99, 1999/2000, 2003/04, 2004/05 e 2020/21 (grupos, segunda fase, mata-mata) e 2022/23 a 2025/26 (fase regular, depois o grupo do título e o do rebaixamento com os pontos acumulados). Campeão: a lista da RSSSF (`kuwchamp.html`, igual à da Wikipédia); vice: o 2º da tabela ou o vencido da final. Títulos: Al-Kuwait 21, Al-Arabi de Kuwait City 17, Al-Qadsia de Kuwait City 17, Al-Salmiya 4, Kazma 4, Al-Jahra 1.

**Fontes:** RSSSF (`data/coleta/kuw-1/rsssf/`, pasta `tablesk/`: uma página por temporada, duas por década de 1961/62 a 1978/79; a tabela final em todas, as rodadas com as datas de 1983/84 em diante, menos 1992/93, 1994/95, 1997/98, 2010/11, 2011/12, 2025/26 e as primeiras fases de 1991/92, 1993/94, 1995/96 e 1996/97; os autores dos gols de 1999/2000 a 2005/06); ogol (competição "liga-do-kuwait", jogos de 2004/05 em diante, `data/coleta/kuw-1/ogol/` e `data/cache/ogol-kuw-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela de 1961/62 a 1973/74 e de 1983/84 em diante e a matriz de resultados em 2012/13, 2024/25 e 2025/26; os artigos dos clubes, em `data/coleta/kuw-1/wikipedia/`). Pendências de fonte (26/12/2026): Soccerway (`coleta/kuw-1/soccerway.py`, `data/coleta/kuw-1/soccerway/`: os resultados de 2014/15, 2015/16, 2018/19, 2021/22 e 2022/23, segunda fonte do mando nos pares com os dois jogos com o mesmo mando na RSSSF) e os calendários antigos do goalzz e do kooora pelo Web Archive (`coleta/kuw-1/kooora.py` e `baixar_kooora.py`, `data/cache/goalzz-kuw-1/`: os autores dos gols de 14 jogos de 2002/03 e 2003/04 que a RSSSF não tem; a tabela de 2001/02). O transfermarkt não tem a liga do Kuwait (só a Copa da AFC); as fichas do ogol vêm sem os gols; a Wikipédia em árabe não tem os jogos; o site da federação (kfa.org.kw) não guarda resultados. Do goalzz e do kooora o Web Archive só guardou a tabela final das temporadas de 1961/62 a 2001/02 (sem os jogos); os calendários do kooora de 2006/07 a 2009/10 têm os autores, mas com os nomes em árabe (não entram).

**Clubes:** 19, todos do Kuwait. Nome na grafia da Wikipédia em inglês, com a cidade quando o nome árabe é comum (Al-Arabi de Kuwait City, Al-Qadsia de Kuwait City, Al-Nasr de Jleeb Al-Shuyoukh, Al-Shabab de Ahmadi, Al-Yarmouk de Mishref, Al-Tadamon de Farwaniya, Al-Sahel de Abu Halifa, Al-Shorta de Kuwait City). Identidade pela regra D-29 a, pelos artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a da RSSSF pelos números (motivos no `coleta/kuw-1/clubes_kuw.py`): Al-Arabi = Al-Uruba; Al-Qadsia = Al-Jazira; Al-Jahra = Al-Shuhada (renomeados antes da liga); o Al-Tadamon da falência de 2015/16 continua o mesmo (jogou as copas daquela temporada); os times de colégio, de faculdade e da polícia de 1961/62 a 1963/64 (Thanwit Al-Shoike, Thanwit Kifan, Al-Kalia Al-Saneia, Al-Shorta) são clubes à parte.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2015/16: um 0-3 dado aos dois clubes); jogo abandonado sem o resultado mantido fica de fora (o resto do jogo, quando jogado depois, entra com o placar final). Jogos: a RSSSF; o ogol em 2010/11, 2011/12 e 2025/26 (a RSSSF só tem as tabelas) e para conferir. Correções com prova em `coleta/kuw-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o mata-mata e depois cada fase, pela posição no grupo (os números somam as fases de grupos), ou as tabelas finais dos grupos do título e do rebaixamento (2022/23 a 2025/26). Pontos por vitória tirados da tabela (2 até 1982/83, 3 depois). Rebaixado: o marcado na tabela ou na página. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor. Hora (só em 2025/26): a do Kuwait (o ogol dá a de Brasília; conferida com o Soccerway, 102 de 102 iguais em UTC). Datas (D-228, 25/12/2026): o jogo da rodada de vários dias da RSSSF ("Round 1 [Jan 30,31]") fica sem data, com "data entre ... (a página dá só o intervalo)" na observação: 147 jogos de 1998/99 e 1999/00 (nenhuma outra fonte tem esses anos). Mando: o par com os dois jogos com o mesmo mando na RSSSF fica com o mando do ogol, do Soccerway ou da matriz da Wikipédia quando uma delas dá o jogo invertido; quando o ogol e o Soccerway também dão os dois jogos com o mesmo mando, fica como na lista, com a nota.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 34.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2001/02.
- **Edições sem tabela para conferir** (29): 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98.
- **Edições com menos jogos que o esperado:** 1995/96 (12 de 121), 2006/07 (57 de 56).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 9 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 659 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 354 | 55% | 0% | 94% | 0% | 0% | 0% | 32% | 0.0 |
| 2000s | 10 | 853 | 100% | 0% | 98% | 0% | 0% | 0% | 54% | 0.0 |
| 2010s | 10 | 1246 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 771 | 100% | 14% | 97% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961/62: 7 clubes
- 1962/63 a 1970/71: 6 clubes
- 1971/72 a 1973/74: 7 clubes
- 1974/75 a 1978/79: 8 clubes
- 1979/80 a 1984/85: 14 clubes
- 1985/86: 7 clubes
- 1986/87 a 1989/90: 8 clubes
- 1991/92: 14 clubes
- 1992/93 a 1993/94: 8 clubes
- 1994/95 a 1995/96: 14 clubes
- 1996/97: 13 clubes
- 1997/98 a 1999/00: 14 clubes
- 2000/01 a 2002/03: 8 clubes
- 2003/04 a 2005/06: 14 clubes
- 2006/07: 8 clubes
- 2007/08: 9 clubes
- 2008/09 a 2012/13: 8 clubes
- 2013/14 a 2014/15: 14 clubes
- 2015/16: 13 clubes
- 2016/17: 15 clubes
- 2017/18: 8 clubes
- 2018/19 a 2019/20: 10 clubes
- 2020/21: 15 clubes
- 2021/22 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1961/62 a 1982/83: 2
- 1983/84 a 2025/26: 3

**Nome oficial:**

- 1961/62 a 2025/26: Kuwaiti Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1961/62: pontos corridos, 7 clubes (sem jogos: só a tabela final)
- 1962/63: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1963/64: pontos corridos, 6 clubes (sem jogos: só a tabela final), com desempate do título
- 1964/65 a 1970/71: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1971/72: pontos corridos, 7 clubes (sem jogos: só a tabela final), com desempate do título
- 1972/73 a 1973/74: pontos corridos, 7 clubes (sem jogos: só a tabela final)
- 1974/75 a 1978/79: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1979/80: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1980/81: pontos corridos, 14 clubes (sem jogos: só a tabela final), com desempate do título
- 1981/82 a 1982/83: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1983/84 a 1984/85: pontos corridos, 14 clubes
- 1985/86: pontos corridos, 7 clubes
- 1986/87 a 1989/90: pontos corridos, 8 clubes
- 1991/92: primeira fase (2 grupos: grupo a, 7, grupo b, 7), semifinais, disputa do 3º lugar, final, repescagem do rebaixamento
- 1992/93: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1993/94: primeira fase (2 grupos: grupo 1, 4, grupo 2, 4), disputa do 3º lugar, final
- 1994/95: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1995/96: primeira fase (14 clubes), segunda fase (6 clubes)
- 1996/97: primeira fase (13 clubes), semifinais, disputa do 3º lugar, final
- 1997/98: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1998/99: primeira fase (14 clubes), segunda fase (3 grupos: grupo 1, 4, grupo 2, 5, grupo 3, 5), quartas de final, semifinais, disputa do 3º lugar, final
- 1999/00: primeira fase (14 clubes), segunda fase (2 grupos: grupo do título, 6, grupo do rebaixamento, 8)
- 2000/01 a 2002/03: pontos corridos, 8 clubes
- 2003/04: primeira fase (14 clubes), semifinais do 5º ao 8º lugar, disputa do 7º lugar, disputa do 5º lugar, semifinais, disputa do 3º lugar, final
- 2004/05: primeira fase (14 clubes), segunda fase (2 grupos: grupo do título, 4, grupo do 5º ao 8º lugar, 4)
- 2005/06: pontos corridos, 14 clubes
- 2006/07: pontos corridos, 8 clubes, com desempate do título
- 2007/08: pontos corridos, 9 clubes
- 2008/09 a 2012/13: pontos corridos, 8 clubes
- 2013/14 a 2014/15: pontos corridos, 14 clubes
- 2015/16: pontos corridos, 13 clubes
- 2016/17: pontos corridos, 15 clubes
- 2017/18: pontos corridos, 8 clubes
- 2018/19 a 2019/20: pontos corridos, 10 clubes
- 2020/21: primeira fase (15 clubes), segunda fase (10 clubes)
- 2021/22: pontos corridos, 10 clubes
- 2022/23 a 2023/24: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 4) em turno e returno, com os pontos da primeira
- 2024/25 a 2025/26: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 4) em turno único, com os pontos da primeira

**Fases e grupos de cada edição com mais de uma fase:**

- 1963/64: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1971/72: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1980/81: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1991/92: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Repescagem do rebaixamento (mata_mata, jogo_unico)
- 1993/94: Primeira fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Primeira fase (liga); Segunda fase (liga)
- 1996/97: Primeira fase (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1998/99: Primeira fase (liga); Segunda fase (grupos, 3 grupos); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999/00: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2003/04: Primeira fase (liga); Semifinais do 5º ao 8º lugar (mata_mata, ida_volta); Disputa do 7º lugar (mata_mata, jogo_unico); Disputa do 5º lugar (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004/05: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2006/07: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 2020/21: Primeira fase (liga); Segunda fase (liga)
- 2022/23: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2023/24: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2024/25: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2025/26: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 64 edições

**Observações das edições:**

- 1961/62: a liga tinha times de colégio, de faculdade e da polícia (Thanwit Al-Shoike, Thanwit Kifan, Al-Kalia Al-Saneia, Al-Shorta); "since 1963/64 only 'proper' sports or football clubs were represented" (RSSSF)
- 1977/78: o Al-Shabab e o Al-Sulaibikhat, empatados em 7º, fizeram a repescagem interna do rebaixamento (Al-Shabab 3-2, 18/4/1978): fica fora do pacote, como as outras repescagens das temporadas sem jogos
- 1978/79: a liga passou a 14 clubes em 1979/80 ("league extended to 14 clubs"; 6 promovidos)
- 1980/81: o Al-Tadamon e o Al-Sulaibikhat saíram depois do primeiro turno (RSSSF: "withdrew or excluded after first half season"): ficam no fim da tabela, sem posição, com os 13 jogos que fizeram
- 1983/84: sem rebaixamento nem acesso (RSSSF: "no relegation nor promotion"); pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)
- 1984/85: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)
- 1985/86: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)
- 1986/87: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)
- 1987/88: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)
- 1988/89: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)
- 1989/90: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte)
- 1991/92: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte); Primeira fase Grupo A: só a tabela (a RSSSF não tem os 42 jogos); Primeira fase Grupo B: só a tabela (a RSSSF não tem os 42 jogos); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1992/93: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte); vice: Al-Salmiya (27 pontos, à frente do Al-Qadsia pelo saldo); com 2 pontos por vitória, como na Wikipédia ar (Al-Arabi 21, Al-Qadsia 20, Al-Salmiya 19), o vice seria o Al-Qadsia
- 1993/94: pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte); Primeira fase Grupo 1: só a tabela (a RSSSF não tem os 12 jogos); Primeira fase Grupo 2: só a tabela (a RSSSF não tem os 12 jogos); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1995/96: Primeira fase: só a tabela (a RSSSF não tem os 91 jogos); Segunda fase: 12 dos 30 jogos na RSSSF; Kazma: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Qadsia de Kuwait City: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Khaitan: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1996/97: Primeira fase: só a tabela (a RSSSF não tem os 156 jogos); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1998/99: a temporada começou em janeiro de 1999 (RSSSF: "season started only in January 1999 due to several other competitions"); dois placares da primeira fase com dúvida na RSSSF ("[0-1?]"): ficam os da lista, que fecham a tabela; segunda fase, grupo 3: o Al-Fahaheel tem 4 pontos na tabela da RSSSF, e os jogos e a linha dele dão 1 vitória e 2 empates (5 pontos): fica o ajuste de -1 (punição sem nota ou erro da tabela); Al-Qadsia de Kuwait City: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Tadamon de Farwaniya: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Salmiya: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Arabi de Kuwait City: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Yarmouk de Mishref: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Sahel de Abu Halifa: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Nasr de Jleeb Al-Shuyoukh: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Kazma: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Jahra: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Fahaheel: -1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, os eliminados nas quartas, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); 67 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 1999/00: os 6 primeiros da primeira fase jogaram o título ("Premier League") e os 8 últimos, duas vagas na 1ª divisão de 2000/01 ("First Division", numerada de 7 a 14 na RSSSF): a classificação junta os dois grupos; a 14ª rodada do grupo do rebaixamento ("First Division") repete a 7ª na RSSSF: os mesmos quatro jogos, com o mesmo mando e o mesmo placar (o returno teria o mando trocado); a tabela final da RSSSF fecha com eles, então ficam como na página, com esta nota; classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); 80 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228); 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 16 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos)
- 2000/01: 2 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos)
- 2001/02: os jogos dão ao Al-Sahel 14 gols pró e a tabela da RSSSF (e a da Wikipédia, que cita a RSSSF), 15; a tabela do goalzz e do kooora (Web Archive, temporada c=1588) também dá 15 ao Al-Sahel e dá 14 gols contra ao Al-Qadsia (a da RSSSF dá 13 e não soma: 162 gols pró e 161 contra): o gol que falta é do Al-Sahel num dos dois jogos com o Al-Qadsia (Al-Sahel 0-2 Al-Qadsia, 29/10, e Al-Qadsia 4-0 Al-Sahel, 19/12, os dois com os autores da RSSSF), sem fonte que diga qual (o calendário do goalzz dessa temporada não foi guardado); ficam os jogos e a tabela publicada; 3 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos)
- 2002/03: a temporada parou em março de 2003 pela guerra do Iraque e voltou em outubro (RSSSF: "season suspended due to attack on Iraq and resumed in October"): jogada toda em 2003; o Al-Sahel caiu (RSSSF: "Relegated: Al-Sahel") e o Al-Nasr perdeu a repescagem (Al-Nasr 1-3 Khitan), mas a liga de 2003/04 passou a 14 clubes e os dois ficaram ("in January 2004, it was announced that the top level 2004 will comprise all 14 first and second level clubs 2003"): sem a marca de rebaixado; autores dos gols de 9 jogo(s) pelo goalzz (calendário arquivado; a RSSSF não os tem); 1 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos)
- 2003/04: a volta da semifinal do 5º ao 8º lugar (Al-Shabab x Al-Tadamon) foi abandonada com 2-1 e dada ao Al-Shabab; fica sem placar, com a vitória do Al-Shabab (D-59): o 3-0 é só o que a RSSSF presume ("presumably by 3-0"); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, 5º a 8º pelas disputas do 5º e do 7º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); autores dos gols de 5 jogo(s) pelo goalzz (calendário arquivado; a RSSSF não os tem); 10 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos)
- 2004/05: Al-Qadsia de Kuwait City: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Kuwait: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Yarmouk de Mishref: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Kazma: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Nasr de Jleeb Al-Shuyoukh: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); Al-Sahel de Abu Halifa: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição); classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); 14 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos)
- 2005/06: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Salmiya x Al-Arabi de Kuwait City (2005-11-19): mando trocado (o ogol dá Al-Salmiya 1-5 Al-Arabi de Kuwait City em 2005-11-19; a RSSSF dá os dois jogos com o Al-Arabi de Kuwait City em casa); Al-Arabi de Kuwait City x Al-Kuwait (2005-12-08): mando trocado (o ogol dá Al-Arabi de Kuwait City 1-0 Al-Kuwait em 2005-12-08; a RSSSF dá os dois jogos com o Al-Kuwait em casa); Al-Kuwait x Al-Shabab de Ahmadi (2005-12-12): mando trocado (o ogol dá Al-Kuwait 3-1 Al-Shabab de Ahmadi em 2005-12-12; a RSSSF dá os dois jogos com o Al-Shabab de Ahmadi em casa); Al-Kuwait x Al-Jahra (2005-12-15): mando trocado (o ogol dá Al-Kuwait 2-0 Al-Jahra em 2005-12-15; a RSSSF dá os dois jogos com o Al-Jahra em casa); Al-Yarmouk de Mishref x Al-Salmiya (2005-12-24): mando trocado (o ogol dá Al-Yarmouk de Mishref 1-5 Al-Salmiya em 2005-12-24; a RSSSF dá os dois jogos com o Al-Salmiya em casa); 10 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos)
- 2006/07: o desempate do rebaixamento (Al-Arabi x Al-Tadamon, empatados em 6º) não foi jogado (RSSSF: "relegation playoff cancelled after 3 postponements; both clubs remain at 1st level"); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2007/08: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica
- 2008/09: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Nasr de Jleeb Al-Shuyoukh x Al-Qadsia de Kuwait City (2008-11-10): mando pelo ogol e pelo Soccerway (a RSSSF dá Al-Qadsia de Kuwait City 1-0 Al-Nasr de Jleeb Al-Shuyoukh); Al-Qadsia de Kuwait City x Al-Arabi de Kuwait City (2009-04-11): mando pelo ogol e pelo Soccerway (a RSSSF dá Al-Arabi de Kuwait City 3-0 Al-Qadsia de Kuwait City); a tabela do artigo da Wikipédia difere da da RSSSF em 3 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica
- 2009/10: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2011/12: a tabela do artigo da Wikipédia difere da da RSSSF em 4 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (ogol) e fica
- 2012/13: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2013/14: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2014/15: a tabela do artigo da Wikipédia tem outros números em 13 dos 14 clubes (sem fonte); a da RSSSF fecha com os jogos dela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Qadsia de Kuwait City x Al-Fahaheel: os dois jogos com o Al-Qadsia de Kuwait City em casa na RSSSF e no Soccerway e no ogol (fica); Al-Sahel de Abu Halifa x Al-Salmiya (2014-08-28): mando trocado (o ogol dá Al-Sahel de Abu Halifa 1-6 Al-Salmiya em 2014-08-28; a RSSSF dá os dois jogos com o Al-Salmiya em casa); Al-Shabab de Ahmadi x Al-Sahel de Abu Halifa: os dois jogos com o Al-Shabab de Ahmadi em casa na RSSSF e no Soccerway e no ogol (fica); Al-Tadamon de Farwaniya x Al-Fahaheel: os dois jogos com o Al-Tadamon de Farwaniya em casa na RSSSF e no Soccerway e no ogol (fica)
- 2015/16: o Al-Tadamon não jogou (RSSSF: "Al-Tadamon went bankrupt"); voltou em 2016/17; o Al-Nasr x Al-Sahel da segunda volta (28/2/2016, 1-2 em campo) foi dado como derrota por 0-3 aos dois clubes (RSSSF: "awarded 0-3 loss against both"; "2 more losses than wins and overall goal difference -6"): no placar fica 0-3 ao mandante, e a tabela conta a derrota para os dois; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Sulaibikhat x Khaitan (2016-01-23): mando trocado (o ogol dá Al-Sulaibikhat 1-1 Khaitan em 2016-01-23; a RSSSF dá os dois jogos com o Khaitan em casa); Al-Qadsia de Kuwait City x Al-Nasr de Jleeb Al-Shuyoukh (2016-03-12): mando trocado (o ogol dá Al-Qadsia de Kuwait City 4-0 Al-Nasr de Jleeb Al-Shuyoukh em 2016-03-12; a RSSSF dá os dois jogos com o Al-Nasr de Jleeb Al-Shuyoukh em casa); Al-Arabi de Kuwait City x Al-Sulaibikhat: os dois jogos com o Al-Arabi de Kuwait City em casa na RSSSF e no Soccerway e no ogol (fica); Al-Fahaheel x Kazma (2016-01-16): mando trocado (o ogol dá Al-Fahaheel 2-2 Kazma em 2016-01-16; a RSSSF dá os dois jogos com o Kazma em casa); a tabela do artigo da Wikipédia difere da da RSSSF em 3 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica
- 2016/17: 15 clubes (a volta do Al-Tadamon e a estreia do Burgan); 7 rebaixados, a liga passou a 8 clubes; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica
- 2017/18: o Al-Tadamon (8º) ficou na 1ª divisão com a ampliação da liga a 10 clubes (RSSSF: "Tadamon reprieved from relegation as top level was extended to 10 clubs for 2018/19"), e o Al-Jahra (7º) ganhou a repescagem (Jahra 6-0 Fehayheel, 22/04/2018; "both remain at former level"): ninguém caiu; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Salmiya: -3 pontos depois da tabela da RSSSF (a FIFA tirou 3 pontos do Al-Salmiya na liga 2017/18 em 23/06/2018, por dívida com o técnico (kora.com, 23/06/2018, cópia do Web Archive: "قرر الاتحاد الدولي لكرة القدم فيفا خصم ثلاث نقاط من نادي السالمية"; o porta-voz da federação: o Al-Salmiya cai para 3º, trocando de lugar com o Al-Qadsia; a Wikipédia ar 2017-18 dá a mesma ordem e "خسر نادي السالمية 3 نقاط بقرار من الفيفا في 24 يونيو 2018 ليصبح رصيده 30 نقطة"); a tabela da RSSSF (kuw2018) é a de antes da punição); vice: Al-Qadsia, pela punição ao Al-Salmiya: a FIFA tirou 3 pontos do Al-Salmiya na liga 2017/18 em 23/06/2018, por dívida com o técnico (kora.com, 23/06/2018, cópia do Web Archive: "قرر الاتحاد الدولي لكرة القدم فيفا خصم ثلاث نقاط من نادي السالمية"; o porta-voz da federação: o Al-Salmiya cai para 3º, trocando de lugar com o Al-Qadsia; a Wikipédia ar 2017-18 dá a mesma ordem e "خسر نادي السالمية 3 نقاط بقرار من الفيفا في 24 يونيو 2018 ليصبح رصيده 30 نقطة"); a tabela da RSSSF (kuw2018) é a de antes da punição
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Kuwait x Al-Qadsia de Kuwait City: os dois jogos com o Al-Kuwait em casa na RSSSF e no Soccerway e no ogol (fica)
- 2019/20: parada pela pandemia de covid-19 e retomada em agosto de 2020; ninguém caiu (RSSSF: "no clubs were relegated and all five second level clubs promoted"); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020/21: fase de classificação em turno único (15 clubes); os 10 primeiros jogaram a "Premier League" (tabela nova, sem os pontos da primeira fase) e os 5 últimos a "First League", que é a 2ª divisão de 2021/22 e fica de fora (os 11º a 15º saem da fase de classificação); classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Qadsia de Kuwait City x Al-Arabi de Kuwait City: os dois jogos com o Al-Qadsia de Kuwait City em casa na RSSSF e no Soccerway e no ogol (fica); Al-Yarmouk de Mishref x Al-Nasr de Jleeb Al-Shuyoukh: os dois jogos com o Al-Yarmouk de Mishref em casa na RSSSF e no Soccerway e no ogol (fica)
- 2022/23: Al-Kuwait x Al-Qadsia de Kuwait City (2022-10-15): mando trocado (o ogol dá Al-Kuwait 1-1 Al-Qadsia de Kuwait City em 2022-10-15; a RSSSF dá os dois jogos com o Al-Qadsia de Kuwait City em casa); Al-Nasr de Jleeb Al-Shuyoukh x Al-Tadamon de Farwaniya (2023-03-31): mando trocado (o Soccerway dá Al-Nasr de Jleeb Al-Shuyoukh 2-0 Al-Tadamon de Farwaniya em 2023-03-31; a RSSSF dá os dois jogos com o Al-Tadamon de Farwaniya em casa); classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2023/24: classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2024/25: Al-Arabi de Kuwait City x Al-Fahaheel (2024-09-15): mando trocado (o ogol dá Al-Arabi de Kuwait City 3-0 Al-Fahaheel em 2024-09-15; a RSSSF dá os dois jogos com o Al-Fahaheel em casa); Al-Salmiya x Al-Yarmouk de Mishref (2024-10-27): mando trocado (o ogol dá Al-Salmiya 2-1 Al-Yarmouk de Mishref em 2024-10-27; a RSSSF dá os dois jogos com o Al-Yarmouk de Mishref em casa); classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2025/26: ninguém caiu: a liga passou a 12 clubes (RSSSF: "eventually no clubs were relegated as the top level is extended to 12 clubs"); jogos do ogol (a RSSSF só tem as tabelas finais); Al-Jahra x Al-Kuwait (2026-01-14): mando trocado (a matriz de resultados da Wikipédia dá Al-Jahra 0-2 Al-Kuwait; a RSSSF dá os dois jogos com o Al-Kuwait em casa); classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Kuwait: 21
- Al-Arabi de Kuwait City: 17
- Al-Qadsia de Kuwait City: 17
- Al-Salmiya: 4
- Kazma: 4
- Al-Jahra: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961/62 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1962/63 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1963/64 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1964/65 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 1965/66 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1966/67 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1967/68 | Al-Kuwait | Al-Arabi de Kuwait City |
| 1968/69 | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 1969/70 | Al-Arabi de Kuwait City | Al-Kuwait |
| 1970/71 | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 1971/72 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 1972/73 | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 1973/74 | Al-Kuwait | Al-Arabi de Kuwait City |
| 1974/75 | Al-Qadsia de Kuwait City | Al-Kuwait |
| 1975/76 | Al-Qadsia de Kuwait City | Al-Kuwait |
| 1976/77 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 1977/78 | Al-Qadsia de Kuwait City | Kazma |
| 1978/79 | Al-Kuwait | Al-Arabi de Kuwait City |
| 1979/80 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1980/81 | Al-Salmiya | Al-Arabi de Kuwait City |
| 1981/82 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1982/83 | Al-Arabi de Kuwait City | Kazma |
| 1983/84 | Al-Arabi de Kuwait City | Al-Salmiya |
| 1984/85 | Al-Arabi de Kuwait City | Al-Kuwait |
| 1985/86 | Kazma | Al-Qadsia de Kuwait City |
| 1986/87 | Kazma | Al-Arabi de Kuwait City |
| 1987/88 | Al-Arabi de Kuwait City | Al-Kuwait |
| 1988/89 | Al-Arabi de Kuwait City | Kazma |
| 1989/90 | Al-Jahra | Al-Arabi de Kuwait City |
| 1991/92 | Al-Qadsia de Kuwait City | Al-Yarmouk de Mishref |
| 1992/93 | Al-Arabi de Kuwait City | Al-Salmiya |
| 1993/94 | Kazma | Al-Qadsia de Kuwait City |
| 1994/95 | Al-Salmiya | Al-Qadsia de Kuwait City |
| 1995/96 | Kazma | Al-Salmiya |
| 1996/97 | Al-Arabi de Kuwait City | Al-Nasr de Jleeb Al-Shuyoukh |
| 1997/98 | Al-Salmiya | Kazma |
| 1998/99 | Al-Qadsia de Kuwait City | Al-Tadamon de Farwaniya |
| 1999/00 | Al-Salmiya | Al-Qadsia de Kuwait City |
| 2000/01 | Al-Kuwait | Al-Salmiya |
| 2001/02 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 2002/03 | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 2003/04 | Al-Qadsia de Kuwait City | Al-Salmiya |
| 2004/05 | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2005/06 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2006/07 | Al-Kuwait | Kazma |
| 2007/08 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2008/09 | Al-Qadsia de Kuwait City | Kazma |
| 2009/10 | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2010/11 | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2011/12 | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2012/13 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2013/14 | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2014/15 | Al-Kuwait | Al-Arabi de Kuwait City |
| 2015/16 | Al-Qadsia de Kuwait City | Al-Salmiya |
| 2016/17 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2017/18 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2018/19 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2019/20 | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2020/21 | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 2021/22 | Al-Kuwait | Kazma |
| 2022/23 | Al-Kuwait | Al-Arabi de Kuwait City |
| 2023/24 | Al-Kuwait | Al-Arabi de Kuwait City |
| 2024/25 | Al-Kuwait | Al-Arabi de Kuwait City |
| 2025/26 | Al-Kuwait | Al-Arabi de Kuwait City |

**Rebaixados marcados na classificação:** 71 em 33 edições (só onde a tabela publicada marca a queda); quem mais caiu: Al-Shabab de Ahmadi (10), Khaitan (9), Al-Fahaheel (9), Al-Tadamon de Farwaniya (8), Al-Sulaibikhat (8).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1995/96: Kazma +3
- 1995/96: Al-Qadsia de Kuwait City +2
- 1995/96: Khaitan +1
- 1998/99: Al-Qadsia de Kuwait City +3
- 1998/99: Al-Tadamon de Farwaniya +2
- 1998/99: Al-Salmiya +3
- 1998/99: Al-Arabi de Kuwait City +2
- 1998/99: Al-Yarmouk de Mishref +1
- 1998/99: Al-Sahel de Abu Halifa +2
- 1998/99: Al-Nasr de Jleeb Al-Shuyoukh +1
- 1998/99: Kazma +3
- 1998/99: Al-Jahra +1
- 1998/99: Al-Fahaheel -1
- 2004/05: Al-Qadsia de Kuwait City +3
- 2004/05: Al-Kuwait +2
- 2004/05: Al-Yarmouk de Mishref +1
- 2004/05: Kazma +2
- 2004/05: Al-Nasr de Jleeb Al-Shuyoukh +1
- 2004/05: Al-Sahel de Abu Halifa +3
- 2017/18: Al-Salmiya -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/kuw-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **2007/08 · 1:** «[abandoned at 2-0; result
Sahel        bye                   apparently stood]» → «[abandoned at 2-0; result stood]
Sahel        bye»: a nota do Kuwait 2-0 Jahra (abandonado com 2-0, "result apparently stood") vem partida em duas linhas, com a folga do Sahel no meio: o jogo ficava de fora como abandonado
- **2009/10 · 1:** «Roiund 2» → «Round 2»: "Roiund" no lugar de "Round" (o título da 2ª rodada)
- **1998/99 · 1:** «Roudn 7» → «Round 7»: "Roudn" no lugar de "Round" (o título da 7ª rodada do grupo 2)
- **1998/99 · 2:** «Rodun 9» → «Round 9»: "Rodun" no lugar de "Round" (o título da 9ª rodada do grupo 3)
- **1999/00 · 1:** «[Nawwaf Al-Otaibi (42')9» → «[Nawwaf Al-Otaibi (42')]»: 7ª rodada: o colchete dos autores do Fehayheel 1-0 Khitan fechado com "9" engolia o jogo de baixo (Solaybeekhat 0-2 Tadamon), que ficava fora
- **1999/00 · 2:** «10.Al-Yarmouk      13  5  5  4  15-17  19» → «10.Al-Yarmouk      13  5  4  4  15-17  19»: primeira fase: a linha do Al-Yarmouk dá 5 empates, mas 5+5+4 são 14 jogos e não 13; os 13 jogos da página dão 5-4-4, que fazem os 19 pontos da linha (5x3+4)
- **2003/04 · 1:** «Al-Shabab    abd Al-Tadamon          [abandoned at 2-1 and awarded to
                                      Al-Shabab (presumably by 3-0)]» → «Al-Shabab    awd Al-Tadamon          [awarded 3-0; abandoned at 2-1 and awarded to Al-Shabab, presumably by 3-0]»: Silver 4 (5º ao 8º lugar), volta da semifinal: o jogo abandonado com 2-1 e dado ao Al-Shabab vem como "abd" (abandonado) e ficava fora; entra como jogo dado (o 3-0 do texto só serve à leitura: o jogo fica sem placar, AWD_SEM_PLACAR, KUW1-013)
- **1991/92 · 1:** «Final [Kazma FC Stadium, Mar 12]» → «Final [Mar 12]»: o estádio antes da data no título da final (o leitor só lê a data no começo do colchete)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 3)

- **1998/99:** segunda fase, grupo 3: o Al-Fahaheel tem 4 pontos na tabela da RSSSF, e os jogos e a linha dele dão 1 vitória e 2 empates (5 pontos): fica o ajuste de -1 (punição sem nota ou erro da tabela)
- **2001/02:** os jogos dão ao Al-Sahel 14 gols pró e a tabela da RSSSF (e a da Wikipédia, que cita a RSSSF), 15; a tabela do goalzz e do kooora (Web Archive, temporada c=1588) também dá 15 ao Al-Sahel e dá 14 gols contra ao Al-Qadsia (a da RSSSF dá 13 e não soma: 162 gols pró e 161 contra): o gol que falta é do Al-Sahel num dos dois jogos com o Al-Qadsia (Al-Sahel 0-2 Al-Qadsia, 29/10, e Al-Qadsia 4-0 Al-Sahel, 19/12, os dois com os autores da RSSSF), sem fonte que diga qual (o calendário do goalzz dessa temporada não foi guardado); ficam os jogos e a tabela publicada
- **2014/15:** a tabela do artigo da Wikipédia tem outros números em 13 dos 14 clubes (sem fonte); a da RSSSF fecha com os jogos dela

### Identidade dos clubes

Regras em `coleta/kuw-1/clubes_kuw.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Kuwait: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"FC", com o "Al-" com hífen; com a cidade
quando o nome árabe é comum e já é (ou pode ser) de um clube de outro país (regra dos nomes árabes do COMECE-AQUI da
comum-asia, seção 5, como na Jordânia): Al-Arabi de Kuwait City (há o de Doha, o de Irbid e o de Unaizah), Al-Qadsia de
Kuwait City (há o Al-Qadsiah de Khobar e o Al-Qadisiyah de Bani Walid), Al-Nasr de Jleeb Al-Shuyoukh (há os de Dubai,
Amman, Benghazi e do Cairo; a RSSSF dá a cidade "Jleeb al-Shyookh"), Al-Shabab de Ahmadi (há o da Arábia Saudita e os de
Dubai, Amman e Baghdad), Al-Yarmouk de Mishref (há o da Líbia e o de Amman), Al-Shorta de Kuwait City (há o do Iraque),
Al-Tadamon de Farwaniya e Al-Sahel de Abu Halifa (nomes comuns na região). Os nomes de lugar ficam puros: Al-Kuwait
(Kaifan), Kazma, Al-Salmiya, Al-Fahaheel, Khaitan, Al-Sulaibikhat, Al-Jahra, Burgan.

As grafias variam muito entre as páginas da RSSSF (Al-Qadisiya, Al-Qadissiyah, Qadeseya, Qadisiyyah; Salmiya, Salemeya,
Salimiya; Fehayheel, Fehaihil, Fehaiheel; Solaybeekhat, Selaibekhat, Sulabkhat; Khitan, Kheetan; Yarmouk, Yarmook,
Yarmuk; Tadamon, Tadamun, Tadhamon) e no ogol ("Qadsia SC", "Kuwait SC", "Al-Fahaheel", "Khaitan SC"): a chave tira os
acentos, o "Al-", o "SC"/"FC"/"Club", a cidade entre parênteses e, nos nomes da Wikipédia, o "Kuwait" do fim ("Al
Qadisiya Kuwait", "Al Kazma Kuwait").

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/kuw-1/wikipedia/clubes/, consulta de 23/12/2026), pelas tabelas
dos artigos das temporadas (o artigo ligado a cada linha, casado com a tabela da RSSSF pelos números) e pela lista de
campeões da RSSSF (rsssf/kuwchamp.html):
- troca de nome, o mesmo clube: Al-Arabi = Al-Uruba (1953; "On 20 October 1960, the name was changed to Al-Arabi");
  Al-Qadsia = Al-Jazira (1953; o mesmo dia de 1960); Al-Jahra = Al-Shuhada (1966; Al-Jahra desde 1972, antes da 1ª
  divisão); o Al-Kuwait é o "Kuwait SC" de Kaifan ("Al Kuwait Kaifan" na Wikipédia), fundado em 1960;
- o Al-Tadamon "went bankrupt" (RSSSF 2015/16: a liga teve 13 clubes, sem ele; Wikipédia: "bankruptcy, did not
  compete") e voltou em 2016/17 marcado "[N]"
  (novo na 1ª divisão, como o Burgan): nenhuma fonte fala em refundação nem em clube novo (a Wikipédia dá a fundação de
  1965 e a mesma sede, Farwaniya): o mesmo clube. Confirmado em 24/12/2026: na mesma temporada de 2015/16 o
  Al-Tadamon jogou a Copa da Federação (grupo B, 6 jogos) e a Copa do Emir (Tadamon 0-1 Burgan, 21/10/2015) na
  página da RSSSF (kuw2016.html): o clube seguiu existindo, só saiu da liga; o artigo ar ("نادي التضامن
  (الكويت)") dá a fundação de 1965, o registro nº 37 e o estatuto renovado em 1995, sem refundação;
- o Al-Shabab de 1964/65 e 1965/66 (rebaixado em 1965/66, de volta em 1974/75) é o de Ahmadi (fundado em 1963; o artigo
  da temporada 1964/65 liga a linha dele ao "Al-Shabab SC (Al Ahmadi)"; a RSSSF dá a cidade "[Ahmadi]" de 1999/2000 em
  diante e o nome não muda): o mesmo clube;
- separados: os times de escola, de faculdade e da polícia das três primeiras temporadas (1961/62 a 1963/64; a lista de
  campeões da RSSSF: "Originally the league included teams from high schools, university or the police force; since
  1963/64 only 'proper' sports or football clubs were represented"): Thanwit Al-Shoike (o colégio de Shuwaikh), Thanwit
  Kifan (o colégio de Kaifan), Al-Kalia Al-Saneia (a faculdade industrial) e Al-Shorta de Kuwait City (a polícia), cada
  um um clube à parte, sem ligação com os clubes de hoje; o Burgan (fundado em 2007) é um clube novo, sem ligação com
  outro.
As regras foram conferidas casando, temporada a temporada, a tabela da RSSSF com a da Wikipédia (o artigo de cada linha)
pelos números: as duas batem clube a clube em todas as temporadas com as duas tabelas, menos as poucas diferenças de gols
do relatório (docs/coleta/kuw-1.md), sempre no mesmo clube; e os jogos de cada temporada fecham a tabela da RSSSF com os
nomes dados por estas regras.
```

## 8. O que não deu para coletar

- **Fora do pacote:** as copas (Emir Cup, Crown Prince Cup, Federation Cup, Super Cup, Kharafi Cup), a repescagem contra a 2ª divisão, a 2ª divisão ("Division 1"; em 2020/21, a "First League" dos 5 últimos da fase de classificação), a repescagem interna do rebaixamento de 1977/78 (o escopo só traz os desempates do título antes de 1983/84) e a liga não oficial de 1953 a 1961.
- **Edições sem jogos:** 22 (1961/62, 1962/63, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1981/82, 1982/83, 1992/93, 1994/95, 1997/98).
- **Edições sem jogos** (22): 1961/62, 1962/63, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1981/82, 1982/83, 1992/93, 1994/95, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Sem jogos (só a tabela final): 1961/62 a 1982/83, 1992/93, 1994/95 e 1997/98 e as primeiras fases de 1991/92, 1993/94, 1995/96 e 1996/97. A RSSSF e a Wikipédia (en e ar) não têm os jogos. O ogol e o Soccerway começam em 2004/05. Do goalzz e do kooora o Web Archive só guardou a tabela final desses anos. O transfermarkt não tem a liga. Resolveria um arquivo de jornal kuwaitiano (Al-Qabas, Al-Anba, Al-Rai) ou o arquivo da federação (KFA).
- 1995/96: da segunda fase a RSSSF só tem 12 dos 30 jogos (rodadas 7 a 10, sem data, com os autores abreviados). 1999/2000: a 14ª rodada do grupo do rebaixamento repete a 7ª. 2001/02: falta 1 gol do Al-Sahel num dos dois jogos com o Al-Qadsia (0-2 em 29/10 ou 4-0 em 19/12; a tabela do goalzz e do kooora confirma o gol que falta). Do goalzz e do kooora o Web Archive só guardou a tabela final dessas temporadas, não o calendário. Resolveria o arquivo da KFA ou um jornal kuwaitiano.
- Mandos repetidos sem segunda fonte (o par com os dois jogos com o mesmo mando na lista da RSSSF) em 1998/99 (3 pares), 1999/2000 (9 pares, 4 deles da rodada 14 repetida) e 2000/01 (2 pares). O ogol e o Soccerway só cobrem de 2004/05 em diante, e o calendário do goalzz e do kooora desses anos não foi guardado no Web Archive.
- Autores dos gols só de 1999/2000 a 2005/06 (2002/03 com 22 dos 156 gols, 18 deles do goalzz arquivado); sem cartões. A RSSSF não tem os de outras temporadas, as fichas do ogol vêm sem os gols e o transfermarkt não tem a liga. O calendário arquivado do kooora (data/cache/goalzz-kuw-1/k*_sch_*.html; leitor kooora.jogos) tem os autores de 2006/07 (55 de 56 jogos completos), 2007/08 (72 de 72), 2008/09 (52 jogos, até 15/02/2009) e 2009/10 (64 de 80, até 25/04/2010), e os cartões em 2009/10. Mas os nomes estão em árabe. Pelo id do jogador, só 40% a 60% ganham o nome latino do goalzz, e há id com nome diferente (8378: "Fahad Al-hamad" no goalzz, "Fahad Al-Fahad" na RSSSF). A decidir com o Guilherme: aceitar nomes em árabe (nenhuma liga tem hoje) ou esperar uma fonte em letras latinas.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/kuw-1.md`):

- KUW1-001 (alta) B rebaixados sem marca — 1984/85; 1999/00; 2009/10: RSSSF kuw85: "NB: top-5 plus Al-Yarmouk and Fehayheel (presumably after playoffs) remained at top level; remaining 7 clubs relegated"; kuw00: a "First Division (Relegation Playoff)" tem a linha tracejada depois do 8º e "
- KUW1-002 (alta) A vice e punição sem ajuste — 2017/18: kora.com, 23/06/2018 (cópia do Web Archive): "قرر الاتحاد الدولي لكرة القدم فيفا خصم ثلاث نقاط من نادي السالمية في بطولة الدوري الكويتي الممتاز للموسم 2017/2018 ... ومن المقرر أن يتراجع السالمية الي المركز الثالث بدلاً م
- KUW1-003 (media) B rebaixados na fase de classificação — 2020/21: Wikipédia ar 2020–21: "لُعب الدوري الرئيسي، المكون من 15 فريقًا ... لتحديد الأندية المتنافسة في الدوري والهابطة إلى دوري الدرجة الأولى" (a fase de 15 clubes decidiu quem ficava e quem caía para a 2ª divisão); RSSSF kuw20
- KUW1-004 (media) C data (ano errado) — 2019/20: RSSSF kuw2020: "Round 17 [Aug 30] ... [Aug 31]" e "Round 18 [Sep 3]", a última rodada depois da volta da covid (agosto de 2020); Soccerway (results 2019-2020, Round 18): os 5 jogos em 03/09/2020, com os mesmos placares. 
- KUW1-005 (media) B ordem (D-263/D-268) — 1991/92: D-263: mesma fase e grupos do mesmo tamanho -> critério oficial (pontos, saldo): Al-Jahra 19, Kazma 19, Al-Shabab 16, Al-Nasr 16, Al-Kuwait 15, Khaitan 13, Al-Tadamon 12, Al-Sahel 9, Al-Sulaibikhat 5, Al-Fahaheel 2. Nas 
- KUW1-006 (media) D grafias do mesmo jogador — 1999/00 a 2005/06: A RSSSF e o goalzz arquivado escrevem o mesmo jogador de vários jeitos; a artilharia por clube vai dividir o jogador (QAT1-005, OMA1-004) | SUGESTÃO: dicionário de grafias por temporada e clube antes de gravar gols.csv (
- KUW1-007 (media) C jogo repetido — 1999/00: Num turno e returno de 8 clubes a 14ª rodada é a 7ª com o mando trocado; quatro placares iguais e o mesmo mando nos quatro é erro de cópia da página, e a tabela final da RSSSF "fechar" com eles não prova nada se ela foi 
- KUW1-008 (media) A vice (pontos por vitória) — 1992/93: Wikipédia ar 1992–93: tabela com 2 pontos por vitória (Al-Arabi 21, Al-Qadsia 20, Al-Salmiya 19), e com isso o vice é o Al-Qadsia. A ar usa 2 pontos de 1981/82 a 1993/94 (1983/84: Al-Arabi 45; 1985/86: Kazma 18; 1991/92:
- KUW1-009 (baixa) A desempate do título — 1980/81: RSSSF kuw81: "Championship Playoff [Mar 5] Salmiya 4-1 Al-Arabi"; Wikipédia ar 1980–81: "نادي السالمية × النادي العربي (1:4) ضربات جزاء ترجيحية" (4-1 nos pênaltis, sem o placar do jogo). O campeão não muda; muda o placar
- KUW1-010 (baixa) B excluídos com posição — 1980/81: RSSSF kuw81: " -.Al-Tadamon 13 ... -.Solaybeekhat 13 ..." e "NB: Al-Tadamon and Solaybkeehat withdrew or excluded after first half season". A Wikipédia ar põe os dois entre os outros (10º e 11º), pelos pontos | SUGESTÃO:
- KUW1-011 (baixa) D artilheiro de uma fonte só (D-75) — 2000/01: A soma e a lista "Topscorers: 10 Faraj Laheeb, Bashar Abdullah" vêm da mesma página da RSSSF; a Wikipédia ar dá só Bashar Abdullah, 10. 2001/02 (Malek John 10) bate com a ar | SUGESTÃO: manter os dois, com a nota "a Wiki
- KUW1-012 (baixa) C mando — 2008/09: Soccerway (results 2008-2009): Al Qadisiya 0-3 Al Arabi (11/04/2009) e Al Naser 0-1 Al Qadisiya (10/11/2008), com o mando invertido. Temporada de três turnos: o mando de cada par não se deduz pela troca. Os outros 82 jog
- KUW1-013 (baixa) C placar presumido — 2003/04: RSSSF kuw04: "abandoned at 2-1 and awarded to Al-Shabab, presumably by 3-0": o 3-0 é palpite da página, não o placar dado | SUGESTÃO: awd sem placar inventado (gols vazios, vitória do Al-Shabab, como a D-59), com a nota 
- KUW1-014 (baixa) B rebaixado mantido sem nota — 2002/03: RSSSF kuw03: "Relegated: Al-Sahel", repescagem "Al-Nasr 1-3 Khitan" e "NB: in January 2004, it was announced that the top level 2004 will comprise all 14 first and second level clubs 2003". Não é erro de marca (como o Ka

## 10. Arquivos e comandos

Código em `coleta/kuw-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_kooora.py` | Baixa do Web Archive os calendários antigos do kooora (árabe) e do goalzz (inglês) da liga do Kuwait (pendências de |
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Kuwait no ogol ("liga-do-kuwait", id 593; as edições com o nome |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Kuwait para data/coleta/kuw-1/rsssf/: a lista de campeões (kuwchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/kuw-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga do Kuwait pela lista da RSSSF (data/coleta/kuw-1/rsssf/kuwchamp.html, de Atsushi |
| `clubes_kuw.py` | Identidade dos clubes da liga do Kuwait: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga do Kuwait, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Kuwait, já com o nome de exibição dos clubes (clubes_kuw.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Kuwaitiano (kuw-1) em data/coleta/kuw-1/pacote/. |
| `kooora.py` | Calendários antigos do kooora.com (árabe) e do goalzz.com (a versão em inglês do mesmo site), pelo Web Archive |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Kuwait (data/coleta/kuw-1/rsssf/, pasta tablesk/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga do Kuwait em fases, pela página da RSSSF (cópia adaptada do coleta/vie-1/parte2.py, o mesmo |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/kuw-1.md) a partir do pacote e de data/coleta/kuw-1/conferencia_detalhe.json. |
| `soccerway.py` | Soccerway (pendências de fonte, 26/12/2026; leitor copiado do coleta/jor-1/soccerway.py): os jogos da página de |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/kuw-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-kuw-1/`.
- Pacote: `data/coleta/kuw-1/pacote/`; relatório: `docs/coleta/kuw-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/kuw-1/baixar_kooora.py
python coleta/kuw-1/baixar_ogol.py
python coleta/kuw-1/baixar_rsssf.py
python coleta/kuw-1/baixar_wikipedia.py
python coleta/kuw-1/importar.py
python coleta/kuw-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py kuw-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

