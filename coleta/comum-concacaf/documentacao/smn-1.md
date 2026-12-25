# Campeonato de Saint-Martin (`smn-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/smn-1/pacote/`, do código `coleta/smn-1/` e do relatório `docs/coleta/smn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 54, de 1970 a 2024/25; 40 sem jogos.
- **Jogos:** 310 (285 com placar); **gols:** 1150; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 22; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 54 edições; **tabelas publicadas guardadas para conferência:** 108 linhas.
- **No banco:** ainda não; **último commit do pacote:** fb33efef6.
- **Observação da competição:** Liga do lado francês da ilha de São Martinho (Saint-Martin; Première Division, depois "Ligue") de 1970 a 2024/25, uma edição por título da lista de campeões da RSSSF (52 títulos de 1970/71 a 2024/25), mais 1970 (campeão desconhecido) e 2018/19 (interrompida, com o Junior Stars campeão declarado: D-225). 2017/18 (furacões Irma e Maria) e 2019/20 não foram disputadas. A liga de Saint-Barthélemy, a outra ilha da coletividade, é outra e fica de fora. Até 2008/09 quase só o campeão; de 1999/00 em diante as tabelas e parte dos jogos das páginas da RSSSF (completos em 2013/14, 2015/16, 2016/17 e na fase regular de 2020/21).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Saint-Martin (smn-1; o lado francês de São Martinho), uma por título, como na lista de campeões
da RSSSF (tabless/stmartinchamp.html, seção "Saint-Martin"). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a liga
inteira, os 52 títulos de 1970/71 a 2024/25, mais 1970 (campeão desconhecido, "not known", com as tabelas dos dois grupos) e
2018/19 (abandonada, sem campeão):

- 2017/18 (furacões Irma e Maria) e 2019/20 não foram disputadas e ficam de fora;
- depois de 2021/22 a temporada passa a ser por ano: a lista chama de "2023" a temporada de janeiro a abril de 2023 (o ogol
  chama de 2022/23) e de 2023/24 e 2024/25 as duas seguintes (a página de 2024/25 chama de "2025");
- ficam de fora a liga de Saint-Barthélemy (a outra ilha da coletividade, com campeonato próprio, que a lista traz na 2ª
  seção), a Division d'Excellence (2011/12 a 2013/14, com clubes de Saint-Martin, Sint Maarten e Saint-Barthélemy), a Ligue
  du Nord de 2008/09 (só o registro dos 17 clubes), as copas (Coupe de Saint-Martin, Coupe de Noël, Coupe des Îles du
  Nord/CCISM, Trophée des Clubs Champions, Coupe de France), a Rencontre des Champions 2023 (o campeão de Saint-Martin x o de
  Saint-Barthélemy), o torneio Saint-Martin/Sint Maarten de 2000/01 e a 2ª divisão;
- em 1999/00 o título saiu de um quadrangular final depois da 1ª fase; em 2014/15 de semifinais e final depois da fase
  regular; em 2015/16 do "SMFA Playoff" (grupos, semifinais e final) depois da fase regular (o 1º da fase regular foi o FC
  Marigot); em 2020/21 das semifinais e da final depois da fase regular;
- pontos: 3 por vitória, 2 pelo empate e 1 pela derrota em 1999/00 e 2000/01 ("3-2-1 point system", com pontos de bônus em
  2000/01); 4, 2 e 1 de 2008/09 em diante ("the point system in Saint-Martin is 4/win, 2/draw, 1/loss"; a tabela de 2008/09
  e a da 6ª rodada de 2009/10 fecham assim; a da 2ª rodada de 2009/10 ainda era 3-2-1). Nas edições só com o campeão a
  pontuação não é conhecida e fica em branco.
```

**Edições:** 54, uma por título da liga de Saint-Martin, como a lista de campeões da RSSSF (`stmartinchamp.html`, seção "Saint-Martin": 52 títulos de 1970/71 a 2024/25, sem o vice), mais 1970 (campeão desconhecido, "not known", com as tabelas dos dois grupos) e 2018/19 (interrompida; o Junior Stars é o campeão declarado pela D-225, de 24/12/2026, sem vice). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): 2017/18 (furacões Irma e Maria) e 2019/20 não foram disputadas; depois de 2021/22 a temporada passa a ser por ano ("2023", de janeiro a abril; o ogol a chama de 2022/23); em 1999/00 o título saiu de um quadrangular final, em 2014/15 e 2020/21 de semifinais e final e em 2015/16 do "SMFA Playoff", todos depois da fase regular. Ficam de fora a liga de Saint-Barthélemy (a outra ilha da coletividade, com campeonato próprio), a Division d'Excellence (2011/12 a 2013/14, com clubes de Sint Maarten e Saint-Barthélemy), a Ligue du Nord de 2008/09 (só o registro dos clubes), as copas (Coupe de Saint-Martin, Coupe de Noël, Coupe des Îles du Nord/CCISM, Trophée des Clubs Champions), a Rencontre des Champions 2023 e a 2ª divisão.

**Clubes:** nomes e identidades no começo de `coleta/smn-1/clubes_smn.py` (Orléans Attackers = Attackers = Attackers SM; Saint-Louis Stars = St.-Louis = Saint-Louis ACSM; Junior Stars = Junior; FC Marigot A e B em 2016/17...). O A.R.C. (Antillian Racing Club) e o Shell, do grupo B de 1970, são do lado holandês da ilha e ficam com o país SXM (Sint Maarten).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 4.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2018/19.
- **Edições sem tabela para conferir** (49): 1970, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2008/09, 2009/10, 2010/11, 2011/12, 2012/13, 2014/15, 2021/22, 2023, 2023/24, 2024/25.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 9): 1999/00, 2002/03, 2008/09, 2009/10, 2010/11, 2011/12, 2012/13, 2014/15, 2023.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 11 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 6 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 20 | 30% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 8 | 251 | 87% | 0% | 94% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 33 | 94% | 0% | 94% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970: 10 clubes
- 1970/71 a 1998/99: 0 clubes
- 1999/00: 6 clubes
- 2000/01: 8 clubes
- 2001/02: 0 clubes
- 2002/03: 10 clubes
- 2003/04: 0 clubes
- 2004/05 a 2005/06: 10 clubes
- 2006/07 a 2007/08: 0 clubes
- 2008/09: 10 clubes
- 2009/10: 6 clubes
- 2010/11 a 2011/12: 7 clubes
- 2012/13: 8 clubes
- 2013/14: 7 clubes
- 2014/15 a 2015/16: 6 clubes
- 2016/17 a 2018/19: 7 clubes
- 2020/21: 6 clubes
- 2021/22: 0 clubes
- 2023: 6 clubes
- 2023/24: 0 clubes
- 2024/25: 4 clubes

**Pontos por vitória:**

- 1970 a 1998/99: 
- 1999/00 a 2000/01: 3
- 2001/02 a 2007/08: 
- 2008/09 a 2024/25: 4

**Nome oficial:**

- 1970 a 2024/25: Campeonato de Saint-Martin <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1970: sem jogos (só a tabela final)
- 1970/71 a 1998/99: só o campeão
- 1999/00: jogos incompletos; pontos corridos + quadrangular final
- 2000/01: sem jogos (só a tabela final)
- 2001/02: só o campeão
- 2002/03: jogos incompletos; pontos corridos
- 2003/04 a 2007/08: só o campeão
- 2008/09 a 2012/13: jogos incompletos; pontos corridos
- 2013/14: pontos corridos
- 2014/15: jogos incompletos; pontos corridos + mata-mata
- 2015/16: pontos corridos + fase final (grupos, semifinais, 3º lugar e final)
- 2016/17: pontos corridos
- 2018/19: pontos corridos (interrompido; campeão declarado)
- 2020/21: pontos corridos + mata-mata
- 2021/22: só o campeão
- 2023: jogos incompletos; pontos corridos
- 2023/24: só o campeão
- 2024/25: sem jogos (só a tabela final)

**Fases e grupos de cada edição com mais de uma fase:**

- 2014/15: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020/21: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 38 edições
- RSSSF: 16 edições

**Observações das edições:**

- 1970: a página da RSSSF tem só as tabelas dos dois grupos de 17/06/1970, sem os jogos (o grupo A sem os números, o B só com os pontos dos dois primeiros); campeão desconhecido (lista da RSSSF: "not known"; a página: "eventual champions not known"; os grupos iam até 14/07, e depois vinham as semifinais)
- 1970/71: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1971/72: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1972/73: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1973/74: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1974/75: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1975/76: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1976/77: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1977/78: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1978/79: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1979/80: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1980/81: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1981/82: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1982/83: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1983/84: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1984/85: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1985/86: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1986/87: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1987/88: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1988/89: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1989/90: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1990/91: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1991/92: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1992/93: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1993/94: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1994/95: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1995/96: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1996/97: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1997/98: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1998/99: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 1999/00: jogos incompletos: a página da RSSSF tem a tabela da 1ª fase, sem os jogos, e os 6 jogos do quadrangular final ("Championship Playoff"), numa tabela de confrontos
- 2000/01: a página da RSSSF tem só a tabela final, sem os jogos
- 2001/02: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 2002/03: jogos incompletos: a página da RSSSF tem só o último jogo (18ª rodada, sem placar) e parte da tabela final (1º, 2º e 8º)
- 2003/04: só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada
- 2004/05: só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só os 10 participantes e o campeão
- 2005/06: só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só os 10 participantes, com a cidade, e o campeão
- 2006/07: só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada dá só o campeão de Saint-Martin ("Champions: Orleans Attackers FC") e a liga de Saint-Barthélemy
- 2007/08: só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só a liga e as copas de Saint-Barthélemy
- 2008/09: jogos incompletos: a página da RSSSF tem só as rodadas 8 e 9 (10 jogos) e a tabela final ("Final (?) Table")
- 2009/10: jogos incompletos: a página da RSSSF tem só as rodadas 1, 2 e 6 (9 jogos), a tabela da 2ª rodada e a da 6ª (só jogos e pontos); o campeão vem declarado
- 2010/11: jogos incompletos: a página da RSSSF tem os jogos conhecidos das 14 rodadas (parte sem placar, parte só com o vencedor) e a tabela deles ("based on known results"), mais o topo da tabela final (os 3 primeiros, sem números)
- 2011/12: jogos incompletos: a página da RSSSF tem os jogos das rodadas 1 a 11 e 14 (parte só com o vencedor), sem as rodadas 12 e 13, e a tabela sem os gols: o topo final (os 2 primeiros, 12 jogos) e os outros pelos jogos conhecidos
- 2012/13: jogos incompletos: a página da RSSSF tem só as 3 primeiras rodadas (11 jogos) e a tabela delas; o resto do calendário vem sem placar e o campeão vem só declarado
- 2014/15: jogos incompletos: a página da RSSSF tem parte dos jogos da fase regular (sem as rodadas 5, 6, 11, 13 e 14, e parte das outras sem placar), a tabela da 4ª rodada e as semifinais e a final
- 2018/19: campeonato interrompido; campeão declarado (Le Pélican, 03/12/2019: "Junior Stars (Champion 2018/2019)"; a página da RSSSF: "according to some sources Junior were declared champions"; a lista da RSSSF: "abandoned")
- 2021/22: só o campeão (lista da RSSSF, stmartinchamp.html): a página das Antilhas Francesas de 2021/22 (frant2022) não tem a seção de Saint-Martin
- 2023: jogos incompletos: a página da RSSSF tem só 1 jogo com placar (o resto do calendário sem placar); o campeão vem declarado
- 2023/24: só o campeão (lista da RSSSF, stmartinchamp.html): a página das Antilhas Francesas de 2023/24 (frant2024) não tem a seção de Saint-Martin
- 2024/25: a página da RSSSF tem só a tabela final, sem os jogos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Saint-Louis Stars: 20
- Junior Stars: 18
- Orléans Attackers: 8
- Jah Rebels: 2
- FC Concordia: 2
- Sporting Club (Saint-Martin): 1
- Juventus de Saint-Martin: 1
- FC Marigot: 1
- Sem campeão: 1970

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970 | — | — |
| 1970/71 | Junior Stars | — |
| 1971/72 | Junior Stars | — |
| 1972/73 | Junior Stars | — |
| 1973/74 | Saint-Louis Stars | — |
| 1974/75 | Saint-Louis Stars | — |
| 1975/76 | Saint-Louis Stars | — |
| 1976/77 | Saint-Louis Stars | — |
| 1977/78 | Saint-Louis Stars | — |
| 1978/79 | Saint-Louis Stars | — |
| 1979/80 | Junior Stars | — |
| 1980/81 | Junior Stars | — |
| 1981/82 | Saint-Louis Stars | — |
| 1982/83 | Saint-Louis Stars | — |
| 1983/84 | Saint-Louis Stars | — |
| 1984/85 | Saint-Louis Stars | — |
| 1985/86 | Junior Stars | — |
| 1986/87 | Saint-Louis Stars | — |
| 1987/88 | Saint-Louis Stars | — |
| 1988/89 | Saint-Louis Stars | — |
| 1989/90 | Junior Stars | — |
| 1990/91 | Junior Stars | — |
| 1991/92 | Saint-Louis Stars | — |
| 1992/93 | Saint-Louis Stars | — |
| 1993/94 | Saint-Louis Stars | — |
| 1994/95 | Saint-Louis Stars | — |
| 1995/96 | Saint-Louis Stars | — |
| 1996/97 | Saint-Louis Stars | — |
| 1997/98 | Jah Rebels | — |
| 1998/99 | Jah Rebels | — |
| 1999/00 | Junior Stars | Sporting Club (Saint-Martin) |
| 2000/01 | Sporting Club (Saint-Martin) | Saint-Louis Stars |
| 2001/02 | Orléans Attackers | — |
| 2002/03 | Junior Stars | Orléans Attackers |
| 2003/04 | Juventus de Saint-Martin | — |
| 2004/05 | Orléans Attackers | — |
| 2005/06 | Orléans Attackers | — |
| 2006/07 | Orléans Attackers | — |
| 2007/08 | Orléans Attackers | — |
| 2008/09 | Saint-Louis Stars | FC Concordia |
| 2009/10 | Orléans Attackers | — |
| 2010/11 | Junior Stars | Juventus de Saint-Martin |
| 2011/12 | FC Concordia | Orléans Attackers |
| 2012/13 | Orléans Attackers | — |
| 2013/14 | Junior Stars | FC Concordia |
| 2014/15 | Orléans Attackers | Saint-Louis Stars |
| 2015/16 | FC Concordia | FC Marigot |
| 2016/17 | FC Marigot | Saint-Louis Stars |
| 2018/19 | Junior Stars | — |
| 2020/21 | Junior Stars | Phoenicks |
| 2021/22 | Junior Stars | — |
| 2023 | Junior Stars | — |
| 2023/24 | Junior Stars | — |
| 2024/25 | Junior Stars | Saint-Louis Stars |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1999/00: Jah Rebels -1
- 1999/00: Orléans Attackers -2
- 1999/00: United Stars +1
- 2000/01: Sporting Club (Saint-Martin) +4
- 2000/01: Saint-Louis Stars +4
- 2000/01: United Stars +3
- 2000/01: Orléans Attackers -2
- 2000/01: Junior Stars +1
- 2000/01: Jah Rebels +1
- 2008/09: Mixte Stars -1
- 2011/12: FC Marigot -1
- 2015/16: Saint-Louis Stars -1
- 2015/16: Orléans Attackers -6
- 2020/21: FC Flamingo -7
- 2024/25: Junior Stars -1
- 2024/25: Orléans Attackers -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/smn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 10)

- **stmartin00 · 38:** «Cross-Table Playoff» → «Cross-Table»: título da tabela de confrontos (as siglas vêm na linha de baixo)
- **stmartin00 · 41:** «0-2 3-0» → «0-2 3*0»: W.O. do Orléans Attackers ("Orléans forfeated against Sporting Club")
- **stmartin00 · 42:** «xxx 0-3» → «xxx ---»: os dois perderam por W.O. ("Orléans and Rebels both forfeited"): vai para EXTRAS
- **frant2014 · 1585:** «[awarded 0-0 win to St.-Louis,» → «[awarded win to St.-Louis; United Stars forfeited]»: nota quebrada em duas linhas (a vitória dada sem gols, "0-0 win")
- **frant2014 · 1586:** «United Stars forfeited]» → «»: nota quebrada em duas linhas
- **frant2014 · 1726:** «{awarded 0-3, Marigot forfeited]» → «[awarded 0-3, Marigot forfeited]»: chave no lugar do colchete
- **frant2016 · 1145:** «Group 1» → «Groupe 1»: título do grupo do SMFA Playoff (a fase final continua)
- **frant2016 · 1160:** «Group 2» → «Groupe 2»: título do grupo do SMFA Playoff (a fase final continua)
- **frant2016 · 1065:** «[Jun 23]» → «[Jan 23]»: erro de digitação: a 3ª rodada foi de 22 a 24 de janeiro
- **frant2017 · 1020:** «{Feb 8]» → «[Feb 8]»: chave no lugar do colchete

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 7)

- **2013/14 · frant2014:1585:** [wo_m, gm = None, gv = None] vitória dada ao Saint-Louis Stars sem gols ("awarded 0-0 win to St.-Louis, United Stars forfeited"; o leitor não achava o lado no "St."), como a tabela conta
- **2018/19 · frant2019:1181:** [decidido fora de campo] "[forfeit Marigot]": W.O. do FC Marigot, com o placar dado de 3-0 (a tabela conta os gols)
- **2020/21 · frant2021:741:** [vale o placar de campo] "possibly annulled": a tabela final conta o jogo (Junior Stars 4-2 Saint-Louis Stars), e ele fica valendo
- **2010/11 · frant2011:1466:** [wo_m, gm = None, gv = None] "Attackers w/o St-Louis Stars": W.O. a favor do Attackers (o Saint-Louis Stars perdeu todos os jogos menos um empate)
- **2015/16 · frant2016:1084:** [obs_extra = a página lista o jogo em duas rodadas (5ª, 3-0, e 10ª, W.O. de 3-0, as duas em 19/03/2016 e com o FC Concordia em casa); a tabela final conta os dois] o jogo aparece também na 10ª rodada (SMN1-003): fica, com a observação
- **2015/16 · frant2016:1122:** [obs_extra = a página lista o jogo em duas rodadas (5ª, 3-0, e 10ª, W.O. de 3-0, as duas em 19/03/2016 e com o FC Concordia em casa); a tabela final conta os dois] o jogo aparece também na 5ª rodada (SMN1-003): fica, com a observação
- **2015/16 · frant2016:1171:** [wo_m, gm = None, gv = None] "w/o" na disputa do 3º lugar: W.O. a favor do Junior Stars ("Saint-Louis forfeited")

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 1)

- **1999/00:** Jah Rebels None-None Orléans Attackers (Fase final, rsssf:stmartin00:42) os dois clubes perderam por W.O. ("Orléans and Rebels both forfeited their encounter"; 0-3 para os dois, sem pontos); mando não conhecido (tabela de confrontos simétrica)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 57)

- **1970:** a página: 2 grupos de 5 clubes, os 2 primeiros de cada um às semifinais; o grupo B tinha 2 clubes do lado holandês da ilha (Sint Maarten), o A.R.C. (Antillian Racing Club) e o Shell, que ficam com o país SXM; os grupos iam até 14/07 e o campeão não é conhecido ("eventual champions not known, A.R.C. presumably reached at least the semifinals")
- **1970:** a classificação são os dois grupos lado a lado (1º do A, 1º do B, 2º do A...), sem números: só o A.R.C. (12) e o Shell (8) têm os pontos; o Juniors desistiu (presumido o Junior Stars, campeão de 1970/71) e o Concordia é presumido o FC Concordia (a página não diz)
- **1999/00:** "3-2-1 point system" (a página): 3 pontos por vitória, 2 pelo empate e 1 pela derrota; o W.O. dá a derrota por 0-3 sem o ponto ("forfeiting teams receive a 0-3 loss without points"): daí o -1 do Jah Rebels e o -2 do Orléans Attackers no quadrangular
- **1999/00:** o título saiu do quadrangular final ("Championship Playoff"), em turno único: a página dá os jogos numa tabela de confrontos simétrica (cada jogo aparece dos dois lados), sem o mando; Sporting Club x Orléans Attackers (3-0) foi W.O., e no Jah Rebels x Orléans Attackers os dois perderam por W.O. (entra como não disputado)
- **1999/00:** a classificação é a tabela do quadrangular e, depois, os 2 clubes que ficaram na 1ª fase (United Stars e Saint-Louis Stars), com a tabela da 1ª fase; a linha do United Stars dá 17 pontos para 1 vitória, 5 empates e 3 derrotas (16 pela conta), daí o ajuste de +1
- **1999/00:** a página não tem os jogos da 1ª fase; as copas (Coupe de Saint-Martin, Coupe du 11 Novembre, Coupe de Noël, Coupe du 14 Juillet) ficam de fora
- **2000/01:** "3-2-1 point system", com pontos de bônus entre colchetes (Sporting Club e Saint-Louis Stars 4, United Stars 3): é o ajuste da classificação; o Orléans Attackers tem 2 pontos a menos que a conta (23 para 5-2-6), e a página não diz por quê
- **2000/01:** o campeão vem com dúvida na página ("Champions (?)"); a lista dá o Sporting Club
- **2000/01:** Junior Stars e Jah Rebels desistiram depois do 1º turno (os jogos do 2º turno contra eles entraram como W.O. de 3-0, "entered as 3:0 forfeits"): ficam no fim da classificação, com a campanha do 1º turno, que a página diz que não fecha ("table does not add up"; 16 pontos para 3 vitórias, 2 empates e 2 derrotas, 15 pela conta)
- **2000/01:** a Coupe de Saint-Martin, a Coupe de France e o torneio de clubes de Saint-Martin e Sint Maarten ("Club Tournament Saint-Martin/Sint Maarten") ficam de fora
- **2001/02:** a lista dá "Attackers": é o Orléans Attackers (clubes_smn.py)
- **2002/03:** a página: o último jogo (18ª rodada, 06/04/2003: o Junior Stars venceu o FC Marigot, sem placar) e parte da tabela final (1º Junior Stars, 2º Attackers, 8º FC Marigot); 10 participantes
- **2004/05:** participantes (10, a página): United Stars, FC Concordia, Jah Rebels, Junior Stars, Juventus, FC Marigot, Orleans Attackers, ASC St-Louis Stars, Sporting Club e Tigers; a classificação tem só o campeão
- **2004/05:** a Coupe des Îles du Nord (com clubes de Saint-Barthélemy) e a liga de Saint-Barthélemy ficam de fora
- **2005/06:** participantes (10, a página, com a cidade): FC Concordia (Concordia), Jah Rebels, Junior Stars, Juventus de Saint-Martin, FC Marigot, Sporting Club e Tigers (Marigot), Orléans Attackers (Orléans), St-Louis Stars (St-Louis) e United Star (Grand-Case); a classificação tem só o campeão
- **2005/06:** campeão: a lista dá o Orleans Attackers, com a nota "other sources: Junior Stars", e a página "Champions: Attackers (other sources: Junior Stars)"; a CONCACAF ("Signals") deu o FC Beach-Hôtel, de Saint-Barthélemy, o que a RSSSF acha errado: fica o da lista
- **2008/09:** a página ("Championnat de Saint-Martin 2009") tem só as rodadas 8 e 9 e a tabela final com interrogação ("Final (?) Table"), com 9 jogos por clube (turno único de 10 clubes): a classificação é essa tabela
- **2008/09:** 4 pontos por vitória, 2 pelo empate e 1 pela derrota (a tabela fecha assim); o Mixte Stars tem 1 ponto a menos ("[-1]")
- **2008/09:** a Ligue du Nord (o registro dos 17 clubes de Saint-Martin e Saint-Barthélemy), a liga e as copas de Saint-Barthélemy ficam de fora
- **2009/10:** a página tem as rodadas 1, 2 e 6 e duas tabelas: a da 2ª rodada ("table suggest 3-2-1 point system") e a da 6ª, só com os jogos e os pontos ("table suggest 4-2-1 point system"): a classificação é a da 6ª rodada, sem vice (o 2º depois de 6 rodadas não é o vice); o campeão vem declarado ("Champions: Attackers")
- **2009/10:** a Coupe de Saint-Martin, a Coupe de Noël e a liga de Saint-Barthélemy ficam de fora
- **2010/11:** a classificação é o topo da tabela final ("Top Final Table": Junior Stars, Juventus de Saint-Martin, FC Marigot, sem números) e, depois, os outros na ordem da tabela dos jogos conhecidos ("based on known results", sem os gols de parte dos jogos); as rodadas 12 a 14 estão quase todas sem placar
- **2010/11:** parte dos jogos vem só com o vencedor ("bt"/"lt"; a diferença de gols que alguns trazem, "by 3 goals", não entra) e um foi W.O. ("Attackers w/o St-Louis Stars"); Attackers x FC Marigot ("drw") entra como empate sem placar conhecido
- **2010/11:** "Note that the point system in Saint-Martin and Saint-Barthélemy is 4/win, 2/draw, 1/loss" (a página); 5 datas em dúvida ("[Jan 29,30]", "[Mar 25?]", "[Mar ?]", "[May ?]", "[May 26?]") ficam sem data
- **2010/11:** artilheiros: a página dá John Addi "Cham" e Ryan Steward (Junior Stars), 14 gols ("Topscorers"); ficam fora do pacote, por serem de uma fonte só (D-75; a Wikipédia en não tem 2010-11: revisão de 24/12)
- **2010/11:** a Coupe de Noël e a Coupe CCISM ficam de fora
- **2011/12:** a classificação é o topo final ("Top Final Table": FC Concordia 42 pontos e Attackers 39, os dois com 12 jogos) e os outros pela tabela dos jogos conhecidos ("Table with other know results", 6 ou 7 jogos), sem os gols; o FC Marigot perdeu 1 ponto ("FC Marigot 1 point deducted")
- **2011/12:** Attackers 3-0 FC Concordia e FC Concordia 3-5 Attackers vêm com "[annulled?]" e ficam anulados: o FC Concordia terminou sem derrota (9 vitórias e 3 empates), como a tabela final mostra
- **2011/12:** FC Marigot x FC Concordia ("awarded 0-4 (inferred)") e Junior Stars x United Stars ("awarded 4-0") foram decididos fora de campo; parte dos jogos vem só com o vencedor ("bt"/"lt"), e o empate sem placar ("drw") entra como empate sem placar conhecido; não há as rodadas 12 e 13
- **2011/12:** os dois primeiros foram à Division d'Excellence 2012/13 (com clubes de Sint Maarten e Saint-Barthélemy), que fica de fora, como o Trophée des Clubs Champions, a Coupe de Saint-Martin, a Coupe CCISM e a Coupe des Îles du Nord
- **2012/13:** a página tem só as 3 primeiras rodadas (10 jogos com placar; Saint-Louis Stars x Flamingo e Juventus x Flamingo sem placar) e a tabela delas; o resto do calendário (rodadas 4 a 14) vem sem placar e o campeão vem declarado ("Champions: Attackers"): a classificação é a tabela das 3 rodadas, sem vice
- **2012/13:** Juventus de Saint-Martin 1-3 Attackers: o placar é o deduzido pela RSSSF ("inferred; reported 3-1")
- **2012/13:** a Division d'Excellence 2012/13, a Coupe de Saint-Martin e a Coupe des Îles du Nord ficam de fora
- **2013/14:** a tabela final fecha com os 63 jogos (turno triplo de 7 clubes, 18 jogos cada); 8 jogos foram decididos fora de campo (W.O.), um deles a vitória dada sem gols ao Saint-Louis Stars ("awarded 0-0 win")
- **2013/14:** os jogos remarcados para o fim de junho de 2014 ficam com a data da página; 7 jogos ficam sem data ("[Dec 7?]", "[date?]", "[dates?; originally fixtured Jan 24-26]", "[date?; originally fixtured for Mar 22]", "[date?; originally fixtured for Apr 5]")
- **2013/14:** Saint-Louis Stars 3-4 FC Marigot: o placar é o deduzido pela RSSSF ("inferred, reported 2-4")
- **2013/14:** a Division d'Excellence 2013/14 (provavelmente cancelada, sem resultado) e a Coupe de l'Alliance des Îles du Nord ficam de fora
- **2014/15:** a página tem parte da fase regular (as rodadas 5 e 6 "not known, possibly postponed", sem a 11ª, e as 13 e 14 sem placar) e a tabela da 4ª rodada; o título saiu dos playoffs (semifinais e final: Attackers 3-1 St.-Louis Stars): a classificação vai pela fase alcançada (campeão, vice, semifinalistas) e, dentro dela, pela tabela da 4ª rodada
- **2014/15:** as semifinais vêm só com o vencedor ("lt"); 2 jogos com a data em dúvida ("[Apr ?]", "[May 11?]") ficam sem data
- **2014/15:** a Coupe de Saint-Martin e a Cup Tournament 2015 ficam de fora
- **2015/16:** o título saiu do "SMFA Playoff" (grupos, semifinais, disputa do 3º lugar e final: FC Concordia 3-1 FC Marigot) depois da fase regular, que o FC Marigot venceu: a lista dá o FC Concordia
- **2015/16:** o grupo 2 do playoff não tem resultados ("Junior Stars and Saint-Louis Stars qualified for semifinals"); FC Marigot x Junior Stars (semifinal) vem só com o vencedor e a disputa do 3º lugar foi W.O. ("Saint-Louis forfeited")
- **2015/16:** a fase regular fecha com a tabela final; o Orléans Attackers, com 5 W.O., tem 6 pontos a menos que a conta e o Saint-Louis Stars, com 1, tem 1 a menos ("[-6]", "[-1]")
- **2015/16:** FC Concordia x Orléans Attackers aparece duas vezes em 19/03/2016, na 5ª rodada (3-0) e na 10ª (W.O. de 3-0), as duas com o Concordia em casa: as duas contam na tabela e ficam como a página dá, com a observação "a página lista o jogo em duas rodadas" (provavelmente a página repete o jogo da 10ª rodada na 5ª, mas não há outra fonte; SMN1-003)
- **2015/16:** "Jun 23" na 3ª rodada é erro de digitação por 23/01 (corrigido)
- **2016/17:** a tabela final fecha com os 42 jogos (turno duplo de 7 clubes); o FC Marigot teve dois times, o A (o campeão, que fica como FC Marigot) e o B (FC Marigot B, à parte)
- **2016/17:** Saint-Louis Stars e Junior Stars empatam com 32 pontos: o Saint-Louis fica em 2º pelo confronto direto, que a página dá entre colchetes
- **2016/17:** a tabela da metade ("Halfway Table") fica fora da conferência
- **2018/19:** campeonato interrompido (a lista: "abandoned"); o Junior Stars é o campeão declarado (D-225, opção A; SMN1-001): o Le Pélican de 03/12/2019 ("Les équipes engagées Saint-Martin : Junior Stars (Champion 2018/2019)") e a Wikipédia en (Saint-Martin Senior League) dão o título a ele, e a página diz "according to some sources Junior were declared champions"; sem vice; a página tem só 5 jogos de janeiro e fevereiro de 2019 e uma tabela
- **2018/19:** a tabela não traz o FC Flamingo (6-0 no United Stars em 27/01), que entra na classificação pela soma do jogo; a linha do United Stars (2 jogos, 1-9 nos gols) não fecha com os jogos (1-3 e 0-2 dão 1-5; com o 0-6 seriam 3 jogos e 1-11): a divergência é da página
- **2018/19:** "Junior" é o Junior Stars ("formerly Junior Stars")
- **2020/21:** o título saiu das semifinais e da final depois da fase regular; a página tem só uma semifinal (FC Concordia 0-2 Junior Stars; Phoenicks x Attackers não está) e a final só com o vencedor ("Junior Stars bt Phoenicks")
- **2020/21:** a fase regular fecha com a tabela final (30 jogos); Flamingo x Attackers (1-1) teve a vitória dada ao Flamingo, com os gols mantidos ("awarded win to Flamingo; originally 1-1; goals stood"); o Flamingo perdeu 7 jogos por W.O. e tem 7 pontos a menos
- **2023:** a temporada de janeiro a abril de 2023 (o ogol a chama de 2022/23): a página tem só o calendário das rodadas 1 e 10 e 1 placar (Junior Stars 5-2 Orléans Attackers, 30/04); participantes (6): Elite U-20, United Stars, Orléans Attackers, St.-Louis Stars, Phoenicks e Junior Stars
- **2023:** a classificação tem só o campeão ("Champions: Junior Stars"); a Rencontre des Champions (Junior Stars 7-0 FC Arawak, de Saint-Barthélemy) fica de fora
- **2024/25:** a página chama de "2025" a temporada; tabela final com 4 clubes; Junior Stars e Orléans Attackers com 1 ponto a menos ("[-1]")
- **2024/25:** "Saint-Louis ACSM" é o Saint-Louis Stars

### Identidade dos clubes

Regras em `coleta/smn-1/clubes_smn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Saint-Martin (lado francês de São Martinho): cada grafia -> nome de exibição único
no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tabless/stmartinchamp.html, em data/coleta/smn-1/rsssf/), as páginas das temporadas (tabless/stmartinAA.html até 2008/09) e
a seção de Saint-Martin das páginas das Antilhas Francesas (tablesf/frantAAAA.html, de 2009/10 em diante); a lista de
participantes de 2005/06 (stmartin06) dá a cidade de cada clube:
- Saint-Louis Stars (Saint-Louis; 20 títulos) = St. Louis Stars = ASC St. Louis Stars = ASC Saint-Louis Stars = St-Louis Stars
  = St.-Louis Stars = St.-Louis (2018/19 e 2020/21) = ASC St-Louis = Saint-Louis ACSM (2024/25); não é o St. Louis Stars dos
  EUA (usa-1), daí o nome hifenizado;
- Junior Stars (Marigot; 17 títulos; "founded May 1965", a lista) = AS Junior Stars = Junior (2018/19: "formerly Junior Stars")
  = Juniors (1970, no grupo B, "withdrew": presumido o mesmo clube, que já existia e foi campeão em 1970/71; a página não diz);
- Orléans Attackers (Quartier d'Orléans; 8 títulos) = Orléans Attackers FC = Orleans Attackers = Attackers = FC Attackers =
  Attackers FC = Attackers SM (a lista separa "Attackers", 2001/02 e 2012/13, de "Orleans Attackers", 2004/05 a 2009/10, mas a
  própria página de 2005/06 chama de "Attackers" o campeão que a lista chama de "Orleans Attackers"); não é o Attackers de
  Antígua (atg-1) nem o de Anguila (aia-1);
- FC Concordia (Concordia, bairro de Marigot) = Concordia; o Concordia de 1970 (grupo A) é presumido o mesmo clube (a página
  não diz);
- FC Marigot (Marigot) = Marigot; em 2016/17 o clube teve dois times na liga, FC Marigot A (o campeão: fica FC Marigot) e
  FC Marigot B (o time B, à parte);
- Juventus de Saint-Martin (Marigot) = Juventus = Juventus de St-Martin = Juventus de St.-Martin = Juventus Saint-Martin;
- Sporting Club (Marigot; campeão de 2000/01) = Sporting-Club; não é o Sporting Club de Port of Spain (tri-1);
- Jah Rebels (Marigot); United Stars (Grand-Case) = United Star = United Stars de Grande-Case; Tigers (Marigot) = Tigers FC;
  Mixte Stars = Saint-Martin Mixte Stars = Mixtes Stars; FC Flamingo = Flamingo; Phoenicks (2020/21);
- 1970 (página de 17/06/1970, as tabelas dos dois grupos): Jeunesse, Panam, Red Star SS, La Flèche, Dynamo e Apollo Stars,
  sem ligação conhecida com os clubes de depois; o grupo B tinha dois clubes do lado holandês da ilha (Sint Maarten), o
  A.R.C. (Antillian Racing Club, fundado em abril de 1970, "continued to play in the league of Saint Martin until at least
  1973") e o Shell, os dois de Cul de Sac: ficam com o país SXM (a liga de Sint Maarten é a sxm-1, de outro agente);
- homônimo de clube do banco (ou de outra liga nova) leva o lugar: Sporting Club (Saint-Martin), Tigers (Saint-Martin) (há um
  Tigers FC nas Ilhas Cayman), Jeunesse (Saint-Martin), Dynamo (Saint-Martin), Shell (Sint Maarten), Panam (Saint-Martin)
  (o "Pan Am" de Aruba, aru-1, tem a mesma chave da D-35: SMN1-002, revisão de 24/12).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (40) e com parte dos jogos (9):** 1970/71 a 1998/99, 2001/02, 2003/04 a 2007/08, 2021/22 e 2023/24 só o campeão; 1970 só as tabelas dos grupos (sem números quase); 2000/01 e 2024/25 só a tabela final; 1999/00 (o quadrangular final), 2002/03, 2008/09 a 2012/13, 2014/15 e 2023 com parte dos jogos. Completos: 2013/14, 2015/16, 2016/17 e a fase regular de 2020/21; 2018/19, interrompida, com os 5 jogos conhecidos.
- **Edições sem jogos** (40): 1970, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 2000/01, 2001/02, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2021/22, 2023/24, 2024/25.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1970/71 a 1998/99, 2001/02, 2003/04 a 2007/08, 2021/22 e 2023/24 só com o campeão; 1970 só com as tabelas dos grupos (campeão desconhecido); 2000/01 e 2024/25 só com a tabela; 1999/00, 2002/03, 2008/09 a 2012/13, 2014/15 e 2023 com parte dos jogos; 2020/21 sem uma semifinal (Phoenicks x Attackers) e com a final sem placar. Fonte que resolveria: a Ligue de Football de Saint-Martin (saintmartinfootball.com, a fonte da página de 2020/21) ou os jornais locais da época.
- Identidades a confirmar: o Juniors de 1970 (grupo B, desistiu) ficou como Junior Stars e o Concordia de 1970 como FC Concordia (presumidos; a página não diz); Attackers e Orleans Attackers da lista ficaram como um clube só (Orléans Attackers); o FC Marigot B de 2016/17 fica à parte do FC Marigot. Se não forem, separar em clubes_smn.py. O "Panam" de 1970 se chama "Panam (Saint-Martin)" (D-35, pelo Pan Am de Aruba).
- 2018/19: o Junior Stars é o campeão declarado, sem vice (D-225 A; Le Pélican, 03/12/2019), e a liga tem 53 títulos no pacote. 2015/16: o FC Concordia x Orléans Attackers que a página põe em duas rodadas fica duas vezes (DOBROS_OK). Os "drw" de 2010/11 e 2011/12 entram como empate sem placar conhecido. Os artilheiros de 2010/11 saíram (uma fonte só, D-75).
- Consertos e escolhas explicados no relatório: a tabela de confrontos simétrica do quadrangular de 1999/00 (só a metade de cima, sem mando; o W.O. duplo de Jah Rebels x Orléans Attackers como não disputado); os dois "annulled?" de 2011/12 anulados (o FC Concordia terminou invicto); o "possibly annulled" de 2020/21 valendo (a tabela conta o jogo); 2009/10 e 2012/13 sem vice (tabelas da 6ª e da 3ª rodada); a linha do United Stars em 2018/19, que não fecha com os jogos.
- Fora: a liga de Saint-Barthélemy, a Division d'Excellence (com Sint Maarten e Saint-Barthélemy), a Ligue du Nord 2008/09, as copas e a Rencontre des Champions 2023. A ESPN não cobre a liga; no ogol a liga é /competicao/liga-sao-martinho-franca/2869 (48 edições, as antigas só com o campeão, quase sem escudos), só para os escudos.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/smn-1.md`):

- SMN1-001 (alta) A campeões (edição abandonada) — 2018/19: Le Pélican (03/12/2019, sobre a Sxm Unity Champions League): "Les équipes engagées Saint-Martin : Junior Stars (Champion 2018/2019)"; a Wikipédia en lista o Junior Stars em 2018–19 com essa referência; a RSSSF diz que al
- SMN1-002 (media) E homônimos (D-35) — 1970: Sem espaço e caixa (D-35) é igual ao "Pan Am" de Aruba (aru-1, 1933/34) | SUGESTÃO: "Panam (Saint-Martin)" (e "Pan Am (Aruba)", ARU1-003); fonte: revisao/SMN1/homonimos.txt; mexer em: coleta/smn-1/clubes_smn.py
- SMN1-003 (baixa) C jogos (jogo em dobro) — 2015/16: frant2016 l.1040-1041 ("Round 5 ... [Mar 19] Concordia 3-0 Attackers") e l.1078-1079 ("Round 10 [Mar 19] Concordia awd Attackers [awarded 3-0, Attackers forfeited]"); os dois com o Concordia em casa num turno e returno: 

## 10. Arquivos e comandos

Código em `coleta/smn-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Saint-Martin (lado francês de São Martinho) para |
| `clubes_smn.py` | Identidade dos clubes da 1ª divisão de Saint-Martin (lado francês de São Martinho): cada grafia -> nome de exibição único |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Saint-Martin (smn-1; o lado francês de São Martinho), uma por título, como na lista de campeões |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Saint-Martin, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Saint-Martin (o lado francês de São Martinho) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Saint-Martin nas páginas da RSSSF (data/coleta/smn-1/rsssf/) com o leitor |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Saint-Martin não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/smn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-smn-1/`.
- Pacote: `data/coleta/smn-1/pacote/`; relatório: `docs/coleta/smn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/smn-1/baixar_rsssf.py
python coleta/smn-1/importar.py
python coleta/smn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py smn-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

