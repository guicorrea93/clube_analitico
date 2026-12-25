# Campeonato Australiano (1ª divisão) — coleta de dados

Gerado por `python coleta/aus-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/aus-1/pacote/`.

**Edições:** 49, de 1977 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): National Soccer League (1977 a
2003/04) e A-League (2005/06 em diante); 2004/05 sem liga. Campeão: a lista da RSSSF (`auschamp.html`), o vencedor da
Grand Final desde 1984 (antes, o primeiro da tabela); a melhor campanha da fase regular (Premier) na observação. Vice:
o perdedor da Grand Final (RSSSF e Wikipédia; até 1983, o 2º da tabela). Títulos: Sydney FC 5, Hakoah Sydney City East 4, Marconi Stallions 4, South Melbourne 4, Melbourne Victory 4, Adelaide City 3, Brisbane Roar 3, Central Coast Mariners 3, Sydney Olympic 2, Melbourne Knights 2, Wollongong Wolves 2, Perth Glory 2, Melbourne City 2, West Adelaide 1, St George 1, Brunswick Zebras 1, APIA Leichhardt 1, Brisbane Strikers 1, Newcastle Jets 1, Adelaide United 1, Western United de Melbourne 1, Auckland FC 1.

**Fora do pacote:** as ligas estaduais, as copas (NSL Cup, FFA Cup / Australia Cup), o Australian Championship, a
W-League / A-League Women e os campeonatos de antes de 1977.

**Fontes:** RSSSF (`data/coleta/aus-1/rsssf/`, pasta `tablesa/`: uma página por temporada, menos 1986, 1989/90 e
1990/91, que vêm das tabelas finais `aushist.html`; jogos da fase regular de 1987 em parte e de 1996/97 a 2003/04, e da
fase final de todas); ogol (competição "liga-australiana", jogos da fase regular de 1977 a 1983 e de 2005/06 em diante:
`data/coleta/aus-1/ogol/` e `data/cache/ogol-aus-1/`); ozfootball.net (arquivo de John Punshon e Greg Stock, aceito na
D-124: os jogos da fase regular de 1984 a 1993/94, e de 1994/95 e 1995/96 (estendida pelo Guilherme em 24/12/2026),
nas temporadas em que a tabela refeita fecha com a da RSSSF, a fase final de 1989/90 e 1990/91, as datas e os mandos que
faltam na RSSSF e os artilheiros; `data/coleta/aus-1/ozfootball/`);
Wikipédia em inglês (lista de campeões com o vice, artigos das temporadas e dos clubes, em `data/coleta/aus-1/wikipedia/`).
A ESPN não foi usada; o transfermarkt só confirma datas (revisão AUS1).

**Clubes:** 55, com o país (os da Nova Zelândia: Football Kingz, New Zealand Knights, Wellington Phoenix e Auckland
FC). Nome atual (ou o último); homônimos de outro país com a cidade (Western United de Melbourne, Carlton de Melbourne,
Western Suburbs de Sydney). Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no
`coleta/aus-1/clubes_aus.py`): trocas de nome (Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne;
Melbourne Knights = Melbourne Croatia; Sydney United = Sydney Croatia; Brisbane Roar = Queensland Roar; Melbourne City =
Melbourne Heart; Newcastle Jets = o Newcastle United da NSL...); separados: Newcastle KB United, Rosebud United,
Breakers e Jets; Football Kingz e New Zealand Knights; Brisbane Lions e Brisbane Roar (D-125 e D-126). O clube de
Morwell da NSL tem o nome de exibição "Eastern Pride", o último dele (D-126 c; antes, "Falcons 2000").

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação (2000/01:
todos os jogos do Carlton, que desistiu). A fase final em fases próprias ("Eliminatória", "Semifinal maior", "Semifinal
menor", "Preliminar da Grand Final", "Final"...), na ordem das datas; 2002/03 com o "Grupo do título" dos 6 primeiros;
1984 e 1985 com a "Decisão da conferência" e a final nacional em ida e volta. Jogos: do ogol onde ele tem, da RSSSF nos
outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da
Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe
um clube em dois jogos no dia (menos onde o transfermarkt confirma a do ogol). Correções com prova em
`coleta/aus-1/explicacoes.py`. Classificação (D-02): o campeão e o vice; em 2002/03 o grupo dos 6 pela tabela publicada
(D-74); depois os eliminados por fase alcançada e, na mesma fase, pelos pontos da campanha toda; os outros pela tabela.
Os números somam a fase regular (tabela da RSSSF) e a fase final. Artilheiros só onde duas fontes conferem (D-75). Hora:
a local da cidade do mandante, de 2009/10 em diante (o ogol dá a de Brasília).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem os jogos da fase regular:** 2 (1984, 1986).

**Resumo:** 8048 jogos, 5256 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1977 | 14 | 182 | 498 | 0 | ogol | Hakoah Sydney City East | Marconi Stallions |
| 1978 | 14 | 182 | 532 | 0 | ogol | West Adelaide | Hakoah Sydney City East |
| 1979 | 14 | 182 | 488 | 0 | ogol | Marconi Stallions | Heidelberg United |
| 1980 | 14 | 182 | 513 | 0 | ogol | Hakoah Sydney City East | Heidelberg United |
| 1981 | 16 | 240 | 626 | 0 | ogol | Hakoah Sydney City East | South Melbourne |
| 1982 | 16 | 240 | 701 | 0 | ogol | Hakoah Sydney City East | St George |
| 1983 | 16 | 240 | 638 | 0 | ogol | St George | Hakoah Sydney City East |
| 1984 | 24 | 14 | 51 | 0 | RSSSF | South Melbourne | Sydney Olympic |
| 1985 | 24 | 278 | 757 | 694 | ozfootball | Brunswick Zebras | Hakoah Sydney City East |
| 1986 | 24 | 0 | 0 | 0 | nenhuma | Adelaide City | Sydney Olympic |
| 1987 | 13 | 30 | 78 | 0 | RSSSF | APIA Leichhardt | Preston Lions |
| 1988 | 14 | 188 | 501 | 489 | ozfootball | Marconi Stallions | Sydney United |
| 1989 | 14 | 188 | 464 | 443 | ozfootball | Marconi Stallions | Sydney Olympic |
| 1989/90 | 14 | 188 | 513 | 497 | ozfootball | Sydney Olympic | Marconi Stallions |
| 1990/91 | 14 | 188 | 508 | 468 | ozfootball | South Melbourne | Melbourne Knights |
| 1991/92 | 14 | 188 | 430 | 423 | ozfootball | Adelaide City | Melbourne Knights |
| 1992/93 | 14 | 191 | 554 | 552 | ozfootball | Marconi Stallions | Adelaide City |
| 1993/94 | 14 | 191 | 515 | 509 | ozfootball | Adelaide City | Melbourne Knights |
| 1994/95 | 13 | 165 | 473 | 447 | ozfootball | Melbourne Knights | Adelaide City |
| 1995/96 | 12 | 207 | 599 | 582 | ozfootball | Melbourne Knights | Marconi Stallions |
| 1996/97 | 14 | 191 | 598 | 0 | RSSSF | Brisbane Strikers | Sydney United |
| 1997/98 | 14 | 191 | 537 | 0 | RSSSF | South Melbourne | Carlton de Melbourne |
| 1998/99 | 15 | 219 | 625 | 0 | RSSSF | South Melbourne | Sydney United |
| 1999/00 | 16 | 279 | 799 | 7 | RSSSF | Wollongong Wolves | Perth Glory |
| 2000/01 | 16 | 249 | 809 | 3 | RSSSF | Wollongong Wolves | South Melbourne |
| 2001/02 | 13 | 165 | 471 | 1 | RSSSF | Sydney Olympic | Perth Glory |
| 2002/03 | 13 | 186 | 572 | 64 | RSSSF | Perth Glory | Sydney Olympic |
| 2003/04 | 13 | 165 | 438 | 27 | RSSSF | Perth Glory | Parramatta Power |
| 2005/06 | 8 | 90 | 244 | 12 | ogol | Sydney FC | Central Coast Mariners |
| 2006/07 | 8 | 90 | 234 | 0 | ogol | Melbourne Victory | Adelaide United |
| 2007/08 | 8 | 90 | 233 | 0 | ogol | Newcastle Jets | Central Coast Mariners |
| 2008/09 | 8 | 90 | 262 | 13 | ogol | Melbourne Victory | Adelaide United |
| 2009/10 | 10 | 142 | 369 | 21 | ogol | Sydney FC | Melbourne Victory |
| 2010/11 | 11 | 172 | 452 | 0 | ogol | Brisbane Roar | Central Coast Mariners |
| 2011/12 | 10 | 142 | 390 | 3 | ogol | Brisbane Roar | Perth Glory |
| 2012/13 | 10 | 140 | 381 | 0 | ogol | Central Coast Mariners | Western Sydney Wanderers |
| 2013/14 | 10 | 140 | 381 | 0 | ogol | Brisbane Roar | Western Sydney Wanderers |
| 2014/15 | 10 | 140 | 417 | 0 | ogol | Melbourne Victory | Sydney FC |
| 2015/16 | 10 | 140 | 444 | 0 | ogol | Adelaide United | Western Sydney Wanderers |
| 2016/17 | 10 | 140 | 419 | 0 | ogol | Sydney FC | Melbourne Victory |
| 2017/18 | 10 | 140 | 422 | 0 | ogol | Melbourne Victory | Newcastle Jets |
| 2018/19 | 10 | 140 | 440 | 0 | ogol | Sydney FC | Perth Glory |
| 2019/20 | 11 | 148 | 431 | 1 | ogol | Sydney FC | Melbourne City |
| 2020/21 | 12 | 161 | 471 | 0 | ogol | Melbourne City | Sydney FC |
| 2021/22 | 12 | 163 | 473 | 0 | ogol | Western United de Melbourne | Melbourne City |
| 2022/23 | 12 | 163 | 500 | 0 | ogol | Central Coast Mariners | Melbourne City |
| 2023/24 | 12 | 169 | 556 | 0 | ogol | Central Coast Mariners | Melbourne Victory |
| 2024/25 | 13 | 176 | 573 | 0 | ogol | Melbourne City | Melbourne Victory |
| 2025/26 | 12 | 163 | 460 | 0 | ogol | Auckland FC | Sydney FC |

## Conferência e observações, edição a edição

### 1977

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- primeira edição da liga nacional; até 1983 o campeão é o primeiro da tabela.
- datas do ogol; o ozfootball dá um dia antes em 158 dos 182 jogos, e sem 3ª fonte elas ficam (AUS1-019).
- Wikipédia: 173 placares iguais, 6 diferentes.
- Diferenças: 1977-04-11 West Adelaide 0-1 Western Suburbs de Sydney (Wikipédia 0-3); 1977-05-23 West Adelaide 3-3 St George (Wikipédia 2-0); 1977-06-06 West Adelaide 1-1 South Melbourne (Wikipédia 0-2); 1977-06-27 St George 2-2 Heidelberg United (Wikipédia 1-2); 1977-07-11 St George 2-0 Footscray JUST (Wikipédia 2-2); 1977-07-25 West Adelaide 1-0 Sydney Olympic (Wikipédia 0-4).
- Artilheiro: John Deans (Adelaide City), 16.

### 1978

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- houve uma fase final depois da tabela (vencedor: Eastern Suburbs), que não valia o título (Wikipédia en, National Soccer League); os jogos dela não entram.
- o Western Suburbs se juntou ao APIA Leichhardt depois da temporada (ozfootball: "Western Suburbs amalgamated with APIA Leichhardt").
- Wikipédia: 182 placares iguais, 0 diferentes.
- Artilheiro: Ken Boden (Newcastle KB United), 14; Clive Eaton (Western Suburbs de Sydney), 14.

### 1979

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 2 pontos por vitória e 1 por empate, e 1 ponto de bônus por vitória por 4 gols ou mais (ozfootball e Wikipédia en; o bônus está no ajuste de pontos).
- houve uma fase final com Grand Final em ida e volta (vencedor: Sydney City), que não valia o título (Wikipédia en); os jogos dela não entram.
- datas do ogol; o ozfootball dá um dia antes nas rodadas 1 a 6 (16 jogos), e sem 3ª fonte elas ficam (AUS1-019).
- Newcastle KB United 3-0 South Melbourne, decidido fora de campo: jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979).
- South Melbourne 0-3 Sydney Olympic, decidido fora de campo: jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979).
- Heidelberg United 3-0 South Melbourne, decidido fora de campo: jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979).
- Marconi Stallions: +4 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- Heidelberg United: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- Hakoah Sydney City East: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- Brisbane City: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- Adelaide City: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- Newcastle KB United: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- West Adelaide: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- Footscray JUST: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- South Melbourne: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)).
- Wikipédia: 178 placares iguais, 1 diferentes.
- Diferenças: 1979-06-24 APIA Leichhardt 1-2 Brisbane City (Wikipédia 1-1).
- Artilheiro: Mark Jankovics (Marconi Stallions), 18.

### 1980

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- houve uma fase final depois da tabela (vencedor: Heidelberg United), que não valia o título (Wikipédia en); os jogos dela não entram.
- Wikipédia: 178 placares iguais, 1 diferentes.
- Diferenças: 1980-03-16 Adelaide City 0-0 Brisbane City (Wikipédia 1-1).
- Artilheiro: Gary Cole (Heidelberg United), 21.

### 1981

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Marconi Stallions x Newcastle KB United (1981-06-17): divergência: o ozfootball dá 17/05/1981; sem 3ª fonte, fica a do ogol.
- Marconi Stallions x Blacktown City (1981-08-26): divergência: o ozfootball dá 16/08/1981; sem 3ª fonte, fica a do ogol.
- Artilheiro: Gary Cole (Heidelberg United), 16.

### 1982

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- houve uma fase final depois da tabela (vencedor: St George), que não valia o título (Wikipédia en); os jogos dela não entram.
- Canberra City x Wollongong Wolves (1982-03-23): divergência: o ozfootball dá 28/03/1982; sem 3ª fonte, fica a do ogol.
- Wikipédia: 240 placares iguais, 0 diferentes.
- Artilheiro: John Kosmina (Hakoah Sydney City East), 23.

### 1983

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- St George x APIA Leichhardt (0000-00-00): corrigido: o ogol não tem a data; a do ozfootball (rodada 20, 30/09/1983).
- Wikipédia: 236 placares iguais, 2 diferentes.
- Diferenças: 1983-03-26 St George 1-1 Preston Lions (Wikipédia 1-2); 1983-04-24 Brisbane City 3-0 South Melbourne (Wikipédia 2-0).
- Artilheiro: Doug Brown (South Melbourne), 16.

### 1984

- Formato: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta.
- o ozfootball tem os 339 jogos da fase regular, mas a tabela refeita deles não fecha com a da RSSSF (Sydney Olympic 28 16-8-4 61-27 na RSSSF, 29 16-9-4 62-28 nos jogos; Canberra City 28 12-1-15 47-39 na RSSSF, 29 13-1-15 49-40 nos jogos; St George 28 8-9-11 38-41 na RSSSF, 29 8-9-12 39-43 nos jogos; Brisbane Lions 28 12-6-10 38-36 na RSSSF, 29 12-7-10 39-37 nos jogos...): ficam de fora (D-124).
- o Newcastle KB United jogou as 7 primeiras rodadas e o Adamstown Rosebud assumiu o time, que seguiu como Newcastle Rosebud United (ozfootball, tabela de 1984; Wikipédia en Newcastle KB United); a linha e os jogos ficam com o Rosebud (D-29 e B).
- melhor campanha da fase regular (Premier): Hakoah Sydney City East (conferência norte) e South Melbourne (conferência sul); o campeão é o vencedor da Grand Final.
- Artilheiro: Doug Brown (South Melbourne), 22.

### 1985

- Formato: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Sydney Olympic 1-0 Wollongong Wolves (1985-06-30): placar da lista de gols da página (o ozfootball escreve 2-0).
- melhor campanha da fase regular (Premier): Hakoah Sydney City East (conferência norte) e South Melbourne (conferência sul); o campeão é o vencedor da Grand Final.
- Wikipédia: 130 placares iguais, 1 diferentes.
- Diferenças: 1985-06-30 Sydney Olympic 1-0 Wollongong Wolves (Wikipédia 2-0).

### 1986

- Formato: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: nenhuma.
- duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta; a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html).
- o ozfootball tem os 263 jogos da fase regular, mas a tabela refeita deles não fecha com a da RSSSF (Marconi Stallions 22 9-7-6 35-22 na RSSSF, 22 9-7-6 35-23 nos jogos; APIA Leichhardt 22 9-6-7 25-23 na RSSSF, 21 9-5-7 23-21 nos jogos; Canterbury-Marrickville 22 2-7-13 17-41 na RSSSF, 21 2-6-13 15-39 nos jogos; Inter Monaro 22 3-5-14 17-43 na RSSSF, 22 3-5-14 18-43 nos jogos...): ficam de fora (D-124).
- a liga cortou 11 clubes para 1987 (Wikipédia en, National Soccer League: "the league dumped 11 teams"; ozfootball): Hakoah Sydney City East, Newcastle Rosebud United, Wollongong Wolves, Blacktown City, Canberra City, Canterbury-Marrickville, Inter Monaro, Brisbane Lions, Brisbane City, West Adelaide e Green Gully.
- melhor campanha da fase regular (Premier): Sydney United (conferência norte) e Brunswick Zebras (conferência sul); o campeão é o vencedor da Grand Final.

### 1987

- Formato: pontos corridos, 13 clubes (jogos incompletos).
- Jogos: RSSSF.
- sem fase final pelo título (Wikipédia en: "the league also dispensed with finals for the 1987 season"); a Grand Final pós-temporada (St George 4-0 APIA Leichhardt) não valia o título (ozfootball) e não entra.
- Heidelberg United 0-3 Footscray JUST, decidido fora de campo: jogo dado ao Footscray JUST: o Heidelberg usou um jogador sem registro (Scott Fraser; ozfootball 1987; a matriz da Wikipédia en dá 0-3).
- o ozfootball tem os 156 jogos da fase regular, mas a tabela refeita deles não fecha com a da RSSSF (Marconi Stallions 24 11-5-8 41-25 na RSSSF, 24 11-5-8 40-25 nos jogos; Footscray JUST 24 7-8-9 17-27 na RSSSF, 24 7-8-9 17-26 nos jogos): ficam de fora (D-124).
- Wikipédia: 29 placares iguais, 0 diferentes.

### 1988

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Footscray JUST 3-0 APIA Leichhardt (1988-01-29): placar da lista de gols da página (o ozfootball escreve 2-0).
- melhor campanha da fase regular (Premier): Wollongong Wolves; o campeão é o vencedor da Grand Final.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 1988-01-29 Footscray JUST 3-0 APIA Leichhardt (Wikipédia 2-0).
- Artilheiro: Frank Farina (Marconi Stallions), 17.

### 1989

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF.

### 1989/90

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html).
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF.
- fase final do ozfootball (a RSSSF não tem os jogos).
- melhor campanha da fase regular (Premier): Marconi Stallions; o campeão é o vencedor da Grand Final.
- Artilheiro: David Seal (Sydney United), 15.

### 1990/91

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html).
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 2 placar(es) pela lista de gols da página: Sydney Olympic 2-0 Sunshine George Cross (1990-12-02): placar da lista de gols da página (o ozfootball escreve 2-2); Parramatta FC 3-0 Wollongong United (1991-01-06): placar da lista de gols da página (o ozfootball escreve 2-0).
- fase final do ozfootball (a RSSSF não tem os jogos).
- melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final.
- Artilheiro: David Seal (Marconi Stallions), 19.

### 1991/92

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF.
- melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final.
- Artilheiro: Tim Bredbury (Sydney Olympic), 15; Kimon Taliadoros (South Melbourne), 15.

### 1992/93

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Parramatta FC 2-2 Melbourne Knights (1993-01-03): placar da lista de gols da página (o ozfootball escreve 3-2).
- melhor campanha da fase regular (Premier): South Melbourne; o campeão é o vencedor da Grand Final.
- Preston Lions: -4 ponto(s) na tabela (RSSSF; 4 pontos tirados por punição disciplinar (briga de torcida; Wikipédia en: "Preston Makedonia deducted 4 points for crowd disturbances"; ozfootball)).
- Artilheiro: Francis Awaritefe (South Melbourne), 19.

### 1993/94

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 2 placar(es) pela lista de gols da página: West Adelaide 5-0 Heidelberg United (1994-02-20): placar da lista de gols da página (o ozfootball escreve 3-0); Sydney Olympic 3-1 West Adelaide (1994-03-13): placar da lista de gols da página (o ozfootball escreve 2-1).
- melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final.

### 1994/95

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- 4 pontos por vitória; o empate ia para os pênaltis: 2 pontos para quem vencia e 1 para quem perdia (RSSSF aushist e aus95, Wikipédia en); os empates da tabela são os jogos decididos nos pênaltis.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF.
- 129 jogo(s) da rodada de vários dias do ozfootball ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Parramatta FC, Brunswick Zebras (Melbourne SC) e Heidelberg United foram excluídos da liga depois da temporada (Wikipédia en 1995-96: "Parramatta Eagles, Melbourne SC and Heidelberg United were excluded from the national league").
- Artilheiro: Mark Viduka (Melbourne Knights), 18.

### 1995/96

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- fase regular em três turnos: 33 rodadas e cada par se enfrentou 3 vezes, um dos dois com 2 jogos em casa (33 jogos por clube na tabela da RSSSF; as rodadas do ozfootball).
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF.
- melhor campanha da fase regular (Premier): Marconi Stallions; o campeão é o vencedor da Grand Final.
- Artilheiro: Damian Mori (Adelaide City), 31.

### 1996/97

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- o Collingwood Warriors desistiu depois da temporada (RSSSF aus97: "Collingwood Warriors withdrew after the season").
- melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final.
- Artilheiro: David Zdrilic (Sydney United), 21.

### 1997/98

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- Diferenças: tabela, Sydney Olympic: RSSSF {'jogos': 26, 'vitorias': 10, 'empates': 5, 'derrotas': 11, 'gols_pro': 37, 'gols_contra': 43}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 36, 'gols_contra': 44}; tabela, Newcastle Breakers: RSSSF {'jogos': 26, 'vitorias': 4, 'empates': 9, 'derrotas': 13, 'gols_pro': 30, 'gols_contra': 50}, jogos {'jogos': 26, 'vitorias': 5, 'empates': 9, 'derrotas': 12, 'gols_pro': 31, 'gols_contra': 49}.
- Artilheiro: Damian Mori (Adelaide City), 19.

### 1998/99

- Formato: pontos corridos, 15 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- 7 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 3 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos).
- o West Adelaide desistiu depois da temporada (RSSSF aus99: "West Adelaide Sharks withdrew after the season").
- melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final.
- Artilheiro: Pablo Cardozo (Sydney Olympic), 18.

### 1999/00

- Formato: pontos corridos, 16 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- 10 data(s) do ozfootball, que a RSSSF não tem (D-124).
- 16 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 3 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (sem o dia no ozfootball; D-228).
- os Newcastle Breakers foram desfeitos: a Soccer Australia cassou a licença (Wikipédia en Newcastle Jets); o Newcastle United de 2000/01 é outro clube (D-126 a).
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.

### 2000/01

- Formato: pontos corridos, 16 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- O Carlton desistiu depois da rodada 8; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário ("all matches vs Carlton awarded 3-0 to opponents") e tira o Carlton da tabela; os jogos ficam como "awd".
- 93 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 29 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (sem o dia no ozfootball; D-228).
- 7 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos).
- saíram depois da temporada o Canberra Cosmos (excluído; RSSSF aus01) e o Eastern Pride (rebaixado e desfeito; Wikipédia en Falcons 2000 SC); o Carlton desistiu no meio dela.
- melhor campanha da fase regular (Premier): South Melbourne; o campeão é o vencedor da Grand Final.
- Eastern Pride: -20 ponto(s) na tabela (RSSSF; perdeu todos os pontos por quebra de regulamento (RSSSF aus01: "stripped of all their points following a breach of regulations")).

### 2001/02

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- 4 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 1 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos).
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.

### 2002/03

- Formato: pontos corridos, 13 clubes, grupo dos 6 primeiros e Grand Final.
- Jogos: RSSSF.
- depois da fase regular, os 6 primeiros jogaram um grupo em turno e returno ("Championship Playoff") e os 2 primeiros dele, a Grand Final.
- o Adelaide City saiu da liga depois da temporada (Wikipédia en Adelaide City FC).
- melhor campanha da fase regular (Premier): Sydney Olympic; o campeão é o vencedor da Grand Final.
- Artilheiro: Damian Mori (Perth Glory), 24.

### 2003/04

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- Artilheiro: Ante Milicic (Parramatta Power), 20.

### 2005/06

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo.
- melhor campanha da fase regular (Premier): Adelaide United; o campeão é o vencedor da Grand Final.
- RSSSF: 84 placares iguais, 0 diferentes.

### 2006/07

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo.
- o New Zealand Knights perdeu a licença depois da temporada (Wikipédia en New Zealand Knights FC).
- Sydney FC: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados por estourar o teto salarial (Wikipédia en: "penalised three competition points following round 18 due to salary cap breaches")).
- RSSSF: 84 placares iguais, 0 diferentes.

### 2007/08

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo.
- melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final.
- RSSSF: 84 placares iguais, 0 diferentes.

### 2008/09

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 14 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo.
- RSSSF: 84 placares iguais, 0 diferentes.

### 2009/10

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (130 jogos com hora).
- RSSSF: 135 placares iguais, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 11 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (154 jogos com hora).
- o North Queensland Fury foi tirado da liga em 01/03/2011, depois da temporada (Wikipédia en).
- RSSSF: 165 placares iguais, 0 diferentes.

### 2011/12

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (132 jogos com hora).
- o Gold Coast United perdeu a licença em 29/02/2012 ("FFA revoked Palmer's Gold Coast United A-League licence"; Wikipédia en).
- melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final.

### 2012/13

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (134 jogos com hora).
- melhor campanha da fase regular (Premier): Western Sydney Wanderers; o campeão é o vencedor da Grand Final.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com hora).
- RSSSF: 135 placares iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (131 jogos com hora).
- RSSSF: 134 placares iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com hora).
- RSSSF: 135 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com hora).
- RSSSF: 135 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com hora).
- melhor campanha da fase regular (Premier): Sydney FC; o campeão é o vencedor da Grand Final.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2018/19

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com hora).
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 11 clubes, e fase final (Grand Final).
- Jogos: ogol.
- temporada parada pela covid de março a julho de 2020 e terminada em agosto.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (142 jogos com hora).
- RSSSF: 143 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (129 jogos com hora).
- RSSSF: 156 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- Melbourne City x Western Sydney Wanderers (2021-12-22): corrigido: o ogol dá 22/12/2021 (data marcada antes do adiamento); a RSSSF e o transfermarkt dão 09/01/2022.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (129 jogos com hora).
- melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final.
- RSSSF: 154 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (145 jogos com hora).
- melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final.
- RSSSF: 156 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (161 jogos com hora).
- RSSSF: 162 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (168 jogos com hora).
- o Western United de Melbourne não jogou a 2025/26 (transfermarkt: "Western United FC (- 2026)").
- melhor campanha da fase regular (Premier): Auckland FC; o campeão é o vencedor da Grand Final.
- RSSSF: 169 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); sem hora antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (146 jogos com hora).
- melhor campanha da fase regular (Premier): Newcastle Jets; o campeão é o vencedor da Grand Final.
