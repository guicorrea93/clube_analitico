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
Fontes novas das pendências de fonte de 25/12/2026, só na A-League (2005/06 em diante) e só no jogo com o mesmo placar do
pacote: o transfermarkt (`baixar_tm.py`, rodadas e fase final, `data/coleta/aus-1/transfermarkt/`: autores dos gols
quando somam o placar, lado a lado, e público) e a ESPN (`baixar_espn.py`, liga aus.1, `data/coleta/aus-1/espn/`:
estádio, cartões amarelos e vermelhos, o público e os autores que o transfermarkt não deu, e a hora). As datas, os mandos
e os placares não mudam por elas. Artilheiros da A-League: a soma dos gols com autor contra o infobox da Wikipédia en (D-75).
Também das pendências de fonte: 1984 entra com os jogos do ozfootball (a página repetia 3 blocos de jogo; sem as cópias, a
tabela fecha com a da RSSSF); de 1996/97 a 2003/04, os autores e o público dos jogos da RSSSF pelas páginas das rodadas e
da fase final do ozfootball (quando a lista de gols de cada lado soma o placar). Procurados sem proveito: FBref (403), o
site da A-League (aleagues.com.au, jogos num widget da Opta), o Trove (a API pede chave) e os artigos de temporada dos
clubes de 1977 a 1983 na Wikipédia en (copiam o ozfootball: não são 3ª fonte para as datas e os mandos).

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
a local da cidade do mandante: a do ogol (de Brasília, convertida) de 2009/10 em diante (o transfermarkt confere); onde o
pacote não tem hora (2005/06 a 2008/09, a fase final, alguns jogos), a da ESPN quando bate, a até 5 minutos, com a do ogol
ou, sem ela, com a do transfermarkt (fica a hora marcada da outra fonte); sem as duas, fica vazia.
**D-228:** o jogo da rodada de vários dias, sem o dia em nenhuma fonte, fica sem data, com "data entre X e Y (a página dá
só o intervalo)" na observação: 181 jogos (1994/95 127, 1999/00 3, 2000/01 51). O 1º dia fica só por dentro do código (ordem e casamento
com as outras fontes).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem os jogos da fase regular:** 1 (1986).

**Resumo:** 8384 jogos, 19001 gols com autor, 11396 cartões (ESPN, A-League), 2919 jogos com estádio, 6390 com
público, 2681 com hora. Sem cartões e estádio na NSL (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1977 | 14 | 182 | 498 | 0 | ogol | Hakoah Sydney City East | Marconi Stallions |
| 1978 | 14 | 182 | 532 | 0 | ogol | West Adelaide | Hakoah Sydney City East |
| 1979 | 14 | 182 | 488 | 0 | ogol | Marconi Stallions | Heidelberg United |
| 1980 | 14 | 182 | 513 | 0 | ogol | Hakoah Sydney City East | Heidelberg United |
| 1981 | 16 | 240 | 626 | 0 | ogol | Hakoah Sydney City East | South Melbourne |
| 1982 | 16 | 240 | 701 | 0 | ogol | Hakoah Sydney City East | St George |
| 1983 | 16 | 240 | 638 | 0 | ogol | St George | Hakoah Sydney City East |
| 1984 | 24 | 350 | 969 | 867 | ozfootball | South Melbourne | Sydney Olympic |
| 1985 | 24 | 278 | 757 | 694 | ozfootball | Brunswick Zebras | Hakoah Sydney City East |
| 1986 | 24 | 0 | 0 | 0 | nenhuma | Adelaide City | Sydney Olympic |
| 1987 | 13 | 30 | 78 | 0 | RSSSF | APIA Leichhardt | Preston Lions |
| 1988 | 14 | 188 | 501 | 489 | ozfootball | Marconi Stallions | Sydney United |
| 1989 | 14 | 188 | 464 | 443 | ozfootball | Marconi Stallions | Sydney Olympic |
| 1989/90 | 14 | 188 | 513 | 497 | ozfootball | Sydney Olympic | Marconi Stallions |
| 1990/91 | 14 | 188 | 508 | 468 | ozfootball | South Melbourne | Melbourne Knights |
| 1991/92 | 14 | 188 | 430 | 423 | ozfootball | Adelaide City | Melbourne Knights |
| 1992/93 | 14 | 191 | 554 | 551 | ozfootball | Marconi Stallions | Adelaide City |
| 1993/94 | 14 | 191 | 515 | 508 | ozfootball | Adelaide City | Melbourne Knights |
| 1994/95 | 13 | 165 | 473 | 447 | ozfootball | Melbourne Knights | Adelaide City |
| 1995/96 | 12 | 207 | 599 | 582 | ozfootball | Melbourne Knights | Marconi Stallions |
| 1996/97 | 14 | 191 | 598 | 572 | RSSSF | Brisbane Strikers | Sydney United |
| 1997/98 | 14 | 191 | 537 | 447 | RSSSF | South Melbourne | Carlton de Melbourne |
| 1998/99 | 15 | 219 | 625 | 607 | RSSSF | South Melbourne | Sydney United |
| 1999/00 | 16 | 279 | 799 | 787 | RSSSF | Wollongong Wolves | Perth Glory |
| 2000/01 | 16 | 249 | 809 | 688 | RSSSF | Wollongong Wolves | South Melbourne |
| 2001/02 | 13 | 165 | 471 | 448 | RSSSF | Sydney Olympic | Perth Glory |
| 2002/03 | 13 | 186 | 572 | 569 | RSSSF | Perth Glory | Sydney Olympic |
| 2003/04 | 13 | 165 | 438 | 438 | RSSSF | Perth Glory | Parramatta Power |
| 2005/06 | 8 | 90 | 244 | 244 | ogol | Sydney FC | Central Coast Mariners |
| 2006/07 | 8 | 90 | 234 | 213 | ogol | Melbourne Victory | Adelaide United |
| 2007/08 | 8 | 90 | 233 | 226 | ogol | Newcastle Jets | Central Coast Mariners |
| 2008/09 | 8 | 90 | 262 | 248 | ogol | Melbourne Victory | Adelaide United |
| 2009/10 | 10 | 142 | 369 | 363 | ogol | Sydney FC | Melbourne Victory |
| 2010/11 | 11 | 172 | 452 | 448 | ogol | Brisbane Roar | Central Coast Mariners |
| 2011/12 | 10 | 142 | 390 | 384 | ogol | Brisbane Roar | Perth Glory |
| 2012/13 | 10 | 140 | 381 | 381 | ogol | Central Coast Mariners | Western Sydney Wanderers |
| 2013/14 | 10 | 140 | 381 | 381 | ogol | Brisbane Roar | Western Sydney Wanderers |
| 2014/15 | 10 | 140 | 417 | 417 | ogol | Melbourne Victory | Sydney FC |
| 2015/16 | 10 | 140 | 444 | 444 | ogol | Adelaide United | Western Sydney Wanderers |
| 2016/17 | 10 | 140 | 419 | 415 | ogol | Sydney FC | Melbourne Victory |
| 2017/18 | 10 | 140 | 422 | 422 | ogol | Melbourne Victory | Newcastle Jets |
| 2018/19 | 10 | 140 | 440 | 434 | ogol | Sydney FC | Perth Glory |
| 2019/20 | 11 | 148 | 431 | 431 | ogol | Sydney FC | Melbourne City |
| 2020/21 | 12 | 161 | 471 | 471 | ogol | Melbourne City | Sydney FC |
| 2021/22 | 12 | 163 | 473 | 467 | ogol | Western United de Melbourne | Melbourne City |
| 2022/23 | 12 | 163 | 500 | 500 | ogol | Central Coast Mariners | Melbourne City |
| 2023/24 | 12 | 169 | 556 | 554 | ogol | Central Coast Mariners | Melbourne Victory |
| 2024/25 | 13 | 176 | 573 | 573 | ogol | Melbourne City | Melbourne Victory |
| 2025/26 | 12 | 163 | 460 | 456 | ogol | Auckland FC | Sydney FC |

## Conferência e observações, edição a edição

### 1977

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- primeira edição da liga nacional; até 1983 o campeão é o primeiro da tabela.
- datas do ogol; o ozfootball dá um dia antes em 158 dos 182 jogos, e sem 3ª fonte elas ficam (AUS1-019); os artigos de temporada dos clubes na Wikipédia en dão as do ozfootball, mas copiam o ozfootball (citado em todos os jogos): não são 3ª fonte.
- os 6 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (placar e lista de gols) e fecham a tabela da RSSSF; a matriz fica sozinha.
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
- datas do ogol; o ozfootball dá um dia antes nas rodadas 1 a 6 (16 jogos), e sem 3ª fonte elas ficam (AUS1-019); os artigos de temporada dos clubes na Wikipédia en dão as do ozfootball, mas copiam o ozfootball (citado em todos os jogos): não são 3ª fonte.
- os 1 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (APIA Leichhardt 1-2 Brisbane City: a lista de gols dá 1-2; o placar escrito, 1-1) e fecham a tabela da RSSSF; a matriz fica sozinha.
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
- os 1 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (placar) e fecham a tabela da RSSSF; a matriz fica sozinha.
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
- os 2 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (pela lista de gols: St George 1-1 Preston Lions, com o gol contra de Odzakov, e Brisbane City 3-0 South Melbourne, com Glockner e Hamilton 2; o placar escrito dá 1-2 e 2-0) e fecham a tabela da RSSSF; a matriz fica sozinha.
- St George x APIA Leichhardt (0000-00-00): corrigido: o ogol não tem a data; a do ozfootball (rodada 20, 30/09/1983).
- Wikipédia: 236 placares iguais, 2 diferentes.
- Diferenças: 1983-03-26 St George 1-1 Preston Lions (Wikipédia 1-2); 1983-04-24 Brisbane City 3-0 South Melbourne (Wikipédia 2-0).
- Artilheiro: Doug Brown (South Melbourne), 16.

### 1984

- Formato: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Brunswick Zebras 1-1 West Adelaide (1984-03-11): placar da lista de gols da página (o ozfootball escreve 1-2).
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
- a NSL de 1987 voltou a uma liga só, de 14 clubes (Wikipédia en 1987: "returned to a single league of fourteen teams"): 10 clubes foram rebaixados às ligas estaduais (ozfootball 1986; Wikipédia en 1986): Newcastle Rosebud United, Wollongong Wolves, Blacktown City, Canberra City, Canterbury-Marrickville, Inter Monaro, Brisbane Lions, Brisbane City, West Adelaide e Green Gully; o Hakoah Sydney City East ficou e desistiu depois da 1ª rodada de 1987 (o jogo foi anulado; ozfootball e Wikipédia en 1987).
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
- autores e cartões: 1 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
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
- autores e cartões: 1 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- Artilheiro: Francis Awaritefe (South Melbourne), 19.

### 1993/94

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 2 placar(es) pela lista de gols da página: West Adelaide 5-0 Heidelberg United (1994-02-20): placar da lista de gols da página (o ozfootball escreve 3-0); Sydney Olympic 3-1 West Adelaide (1994-03-13): placar da lista de gols da página (o ozfootball escreve 2-1).
- o Newcastle Breakers desistiu da liga depois da temporada, por dificuldades financeiras (RSSSF aus94: "Newcastle Breakers withdrew after the season"; Wikipédia en 1994-95: "withdrew from the competition citing financial difficulties"; o ozfootball diz "relegated due to financial issues"), e voltou em 1995/96: sem a marca de rebaixado.
- melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final.
- autores e cartões: 1 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).

### 1994/95

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF).
- Jogos: ozfootball.
- 4 pontos por vitória; o empate ia para os pênaltis: 2 pontos para quem vencia e 1 para quem perdia (RSSSF aushist e aus95, Wikipédia en); os empates da tabela são os jogos decididos nos pênaltis.
- jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF.
- 127 jogo(s) da rodada de vários dias do ozfootball ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Parramatta FC, Brunswick Zebras (Melbourne SC) e Heidelberg United foram excluídos da liga depois da temporada (Wikipédia en 1995-96: "Parramatta Eagles, Melbourne SC and Heidelberg United were excluded from the national league").
- autores e cartões: 1 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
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
- autores do ozfootball (páginas das rodadas e da fase final) em 169 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 183 jogo(s) que a RSSSF não tem.
- o Collingwood Warriors desistiu depois da temporada (RSSSF aus97: "Collingwood Warriors withdrew after the season").
- melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final.
- Artilheiro: David Zdrilic (Sydney United), 21.

### 1997/98

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- autores do ozfootball (páginas das rodadas e da fase final) em 151 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 178 jogo(s) que a RSSSF não tem.
- Diferenças: tabela, Sydney Olympic: RSSSF {'jogos': 26, 'vitorias': 10, 'empates': 5, 'derrotas': 11, 'gols_pro': 37, 'gols_contra': 43}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 36, 'gols_contra': 44}; tabela, Newcastle Breakers: RSSSF {'jogos': 26, 'vitorias': 4, 'empates': 9, 'derrotas': 13, 'gols_pro': 30, 'gols_contra': 50}, jogos {'jogos': 26, 'vitorias': 5, 'empates': 9, 'derrotas': 12, 'gols_pro': 31, 'gols_contra': 49}.
- Artilheiro: Damian Mori (Adelaide City), 19.

### 1998/99

- Formato: pontos corridos, 15 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- 7 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 3 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos).
- autores do ozfootball (páginas das rodadas e da fase final) em 199 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 213 jogo(s) que a RSSSF não tem.
- o West Adelaide desistiu depois da temporada (RSSSF aus99: "West Adelaide Sharks withdrew after the season").
- melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final.
- autores e cartões: 1 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- Artilheiro: Pablo Cardozo (Sydney Olympic), 18.

### 1999/00

- Formato: pontos corridos, 16 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- 10 data(s) do ozfootball, que a RSSSF não tem (D-124).
- 21 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 3 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (sem o dia no ozfootball; D-228).
- 6 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos).
- autores do ozfootball (páginas das rodadas e da fase final) em 266 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 273 jogo(s) que a RSSSF não tem.
- os Newcastle Breakers foram desfeitos: a Soccer Australia cassou a licença (Wikipédia en Newcastle Jets); o Newcastle United de 2000/01 é outro clube (D-126 a).
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.
- autores e cartões: 3 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).

### 2000/01

- Formato: pontos corridos, 16 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- O Carlton desistiu depois da rodada 8; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário ("all matches vs Carlton awarded 3-0 to opponents") e tira o Carlton da tabela; os jogos ficam como "awd".
- 175 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 51 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (sem o dia no ozfootball; D-228).
- 7 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos).
- autores do ozfootball (páginas das rodadas e da fase final) em 196 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 208 jogo(s) que a RSSSF não tem.
- saíram depois da temporada o Canberra Cosmos (excluído; RSSSF aus01) e o Eastern Pride (rebaixado e desfeito; Wikipédia en Falcons 2000 SC); o Carlton desistiu no meio dela.
- melhor campanha da fase regular (Premier): South Melbourne; o campeão é o vencedor da Grand Final.
- Eastern Pride: -20 ponto(s) na tabela (RSSSF; perdeu todos os pontos por quebra de regulamento (RSSSF aus01: "stripped of all their points following a breach of regulations")).

### 2001/02

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- 6 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF.
- 1 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos).
- autores do ozfootball (páginas das rodadas e da fase final) em 151 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 158 jogo(s) que a RSSSF não tem.
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.
- autores e cartões: 2 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).

### 2002/03

- Formato: pontos corridos, 13 clubes, grupo dos 6 primeiros e Grand Final.
- Jogos: RSSSF.
- depois da fase regular, os 6 primeiros jogaram um grupo em turno e returno ("Championship Playoff") e os 2 primeiros dele, a Grand Final.
- autores do ozfootball (páginas das rodadas e da fase final) em 175 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 184 jogo(s) que a RSSSF não tem.
- o Adelaide City saiu da liga depois da temporada (Wikipédia en Adelaide City FC).
- melhor campanha da fase regular (Premier): Sydney Olympic; o campeão é o vencedor da Grand Final.
- autores e cartões: 1 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- Artilheiro: Damian Mori (Perth Glory), 24.

### 2003/04

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- autores do ozfootball (páginas das rodadas e da fase final) em 143 jogo(s), onde a lista de gols de cada lado soma o placar.
- público do ozfootball (páginas das rodadas) em 157 jogo(s) que a RSSSF não tem.
- Artilheiro: Ante Milicic (Parramatta Power), 20.

### 2005/06

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 63 jogo(s) e público em 67 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- ESPN (só no jogo com o mesmo placar): estádio em 87 jogo(s), 313 cartões em 83 jogo(s), público em mais 23, autores em mais 16, hora em 73 jogo(s) que não tinham.
- autores do transfermarkt x ESPN (gols de cada lado): 60 jogos iguais, 0 diferentes.
- melhor campanha da fase regular (Premier): Adelaide United; o campeão é o vencedor da Grand Final.
- autores e cartões: 2 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 84 placares iguais, 0 diferentes.
- transfermarkt: 84 placares iguais, 0 diferentes.
- ESPN: 87 placares iguais, 3 diferentes.
- Diferenças: 2005-10-14 Adelaide United 2-4 Newcastle Jets (ESPN 2-3); 2005-12-30 New Zealand Knights 2-2 Sydney FC (ESPN 1-0); 2006-02-04 Melbourne Victory 2-1 New Zealand Knights (ESPN 0-1).
- Artilheiro: Alex Brosque (Brisbane Roar), 8; Archie Thompson (Melbourne Victory), 8; Bobby Despotovski (Perth Glory), 8; Stewart Petrie (Central Coast Mariners), 8.

### 2006/07

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 25 jogo(s) e público em 27 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- ESPN (só no jogo com o mesmo placar): estádio em 88 jogo(s), 315 cartões em 84 jogo(s), sem 3 cartão(ões) repetido(s) do feed em 2 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), público em mais 20, autores em mais 51, hora em 68 jogo(s) que não tinham.
- autores do transfermarkt x ESPN (gols de cada lado): 22 jogos iguais, 0 diferentes.
- o New Zealand Knights perdeu a licença depois da temporada (Wikipédia en New Zealand Knights FC).
- Sydney FC: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados por estourar o teto salarial (Wikipédia en: "penalised three competition points following round 18 due to salary cap breaches")).
- autores e cartões: 2 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- artilheiro: a soma dos gols com autor dá Archie Thompson (10) e a Wikipédia en, Archie Thompson (15); sem as duas fontes iguais, fica de fora (D-75).
- RSSSF: 84 placares iguais, 0 diferentes.
- transfermarkt: 89 placares iguais, 1 diferentes.
- ESPN: 88 placares iguais, 2 diferentes.
- Diferenças: 2007-02-11 Adelaide United 1-1 Newcastle Jets (transfermarkt 5-4); 2006-09-02 Melbourne Victory 3-2 Sydney FC (ESPN 1-0); 2006-09-15 Brisbane Roar 5-0 New Zealand Knights (ESPN 1-0).

### 2007/08

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 8 jogo(s) e público em 15 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- ESPN (só no jogo com o mesmo placar): estádio em 88 jogo(s), 423 cartões em 88 jogo(s), sem 25 cartão(ões) repetido(s) do feed em 7 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), público em mais 3, autores em mais 69, hora em 46 jogo(s) que não tinham.
- autores do transfermarkt x ESPN (gols de cada lado): 5 jogos iguais, 0 diferentes.
- melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final.
- autores e cartões: 1 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 84 placares iguais, 0 diferentes.
- transfermarkt: 18 placares iguais, 0 diferentes.
- ESPN: 88 placares iguais, 1 diferentes.
- Diferenças: 2007-10-12 Adelaide United 4-1 Melbourne Victory (ESPN 3-2).
- Artilheiro: Joel Griffiths (Newcastle Jets), 12.

### 2008/09

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 14 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 28 jogo(s) e público em 67 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- ESPN (só no jogo com o mesmo placar): estádio em 90 jogo(s), 322 cartões em 85 jogo(s), sem 2 cartão(ões) repetido(s) do feed em 2 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), público em mais 2, autores em mais 49, hora em 25 jogo(s) que não tinham.
- autores do transfermarkt x ESPN (gols de cada lado): 24 jogos iguais, 1 diferentes.
- autores e cartões: 4 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 84 placares iguais, 0 diferentes.
- transfermarkt: 87 placares iguais, 1 diferentes.
- ESPN: 90 placares iguais, 0 diferentes.
- Diferenças: 2008-11-15 Central Coast Mariners 3-0 Adelaide United (transfermarkt 2-0).
- Artilheiro: Shane Smeltz (Wellington Phoenix), 12.

### 2009/10

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (130 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 126 jogo(s) e público em 136 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 82 iguais (até 5 minutos), 16 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 138 jogo(s), 386 cartões em 120 jogo(s), sem 39 cartão(ões) repetido(s) do feed em 17 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), hora em 2 jogo(s) que não tinham.
- hora do ogol x ESPN: 68 iguais (até 5 minutos), 58 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 71 jogos iguais, 1 diferentes.
- autores e cartões: 4 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 135 placares iguais, 0 diferentes.
- transfermarkt: 136 placares iguais, 2 diferentes.
- ESPN: 138 placares iguais, 1 diferentes.
- Diferenças: 2010-02-20 Gold Coast United 0-0 Newcastle Jets (transfermarkt 5-6); 2010-02-21 Wellington Phoenix 1-1 Perth Glory (transfermarkt 5-3); 2009-10-18 Gold Coast United 2-1 Perth Glory (ESPN 1-1).
- Artilheiro: Shane Smeltz (Gold Coast United), 19.

### 2010/11

- Formato: pontos corridos, 11 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (154 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 157 jogo(s) e público em 171 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 133 iguais (até 5 minutos), 19 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 171 jogo(s), 567 cartões em 162 jogo(s), sem 13 cartão(ões) repetido(s) do feed em 5 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), autores em mais 1, hora em 8 jogo(s) que não tinham.
- hora do ogol x ESPN: 76 iguais (até 5 minutos), 77 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 140 jogos iguais, 0 diferentes.
- o North Queensland Fury foi tirado da liga em 01/03/2011, depois da temporada (Wikipédia en).
- autores e cartões: 6 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 165 placares iguais, 0 diferentes.
- transfermarkt: 171 placares iguais, 1 diferentes.
- ESPN: 171 placares iguais, 0 diferentes.
- Diferenças: 2011-03-13 Brisbane Roar 2-2 Central Coast Mariners (transfermarkt 6-4).
- Artilheiro: Sergio van Dijk (Adelaide United), 16.

### 2011/12

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (132 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 129 jogo(s) e público em 136 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 122 iguais (até 5 minutos), 4 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 139 jogo(s), 433 cartões em 129 jogo(s), sem 6 cartão(ões) repetido(s) do feed em 4 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), autores em mais 2, hora em 2 jogo(s) que não tinham.
- hora do ogol x ESPN: 36 iguais (até 5 minutos), 94 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 97 jogos iguais, 1 diferentes.
- o Gold Coast United perdeu a licença em 29/02/2012 ("FFA revoked Palmer's Gold Coast United A-League licence"; Wikipédia en).
- melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final.
- autores e cartões: 4 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- transfermarkt: 136 placares iguais, 0 diferentes.
- ESPN: 139 placares iguais, 0 diferentes.
- Artilheiro: Besart Berisha (Brisbane Roar), 19.

### 2012/13

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (134 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 131 jogo(s) e público em 137 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 130 iguais (até 5 minutos), 3 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 647 cartões em 138 jogo(s), sem 13 cartão(ões) repetido(s) do feed em 4 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), autores em mais 4, hora em 1 jogo(s) que não tinham.
- hora do ogol x ESPN: 28 iguais (até 5 minutos), 106 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 118 jogos iguais, 0 diferentes.
- melhor campanha da fase regular (Premier): Western Sydney Wanderers; o campeão é o vencedor da Grand Final.
- autores e cartões: 5 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- artilheiro: a soma dos gols com autor dá Daniel McBreen (17) e a Wikipédia en, Daniel McBreen (19); sem as duas fontes iguais, fica de fora (D-75).
- RSSSF: 135 placares iguais, 0 diferentes.
- transfermarkt: 137 placares iguais, 0 diferentes.
- ESPN: 140 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 128 jogo(s) e público em 137 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 115 iguais (até 5 minutos), 20 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 138 jogo(s), 241 cartões em 51 jogo(s), estádio "TBC" (a definir) da ESPN deixado de lado em 1 jogo(s), público em mais 1, autores em mais 3, hora em 2 jogo(s) que não tinham.
- hora do ogol x ESPN: 55 iguais (até 5 minutos), 80 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 48 jogos iguais, 1 diferentes.
- autores e cartões: 5 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 135 placares iguais, 0 diferentes.
- transfermarkt: 137 placares iguais, 0 diferentes.
- ESPN: 140 placares iguais, 0 diferentes.
- Artilheiro: Adam Taggart (Newcastle Jets), 16.

### 2014/15

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (131 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 130 jogo(s) e público em 140 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 86 iguais (até 5 minutos), 45 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 139 jogo(s), 586 cartões em 134 jogo(s), hora em 5 jogo(s) que não tinham.
- hora do ogol x ESPN: 88 iguais (até 5 minutos), 42 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 124 jogos iguais, 1 diferentes.
- autores e cartões: 6 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 134 placares iguais, 0 diferentes.
- transfermarkt: 140 placares iguais, 0 diferentes.
- ESPN: 139 placares iguais, 0 diferentes.
- Artilheiro: Marc Janko (Sydney FC), 16.

### 2015/16

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 130 jogo(s) e público em 140 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 121 iguais (até 5 minutos), 12 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 719 cartões em 140 jogo(s), hora em 2 jogo(s) que não tinham.
- hora do ogol x ESPN: 124 iguais (até 5 minutos), 11 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 128 jogos iguais, 2 diferentes.
- autores e cartões: 4 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- artilheiro: a soma dos gols com autor dá Bruno Fornaroli (24) e a Wikipédia en, Bruno Fornaroli (25); sem as duas fontes iguais, fica de fora (D-75).
- RSSSF: 135 placares iguais, 0 diferentes.
- transfermarkt: 140 placares iguais, 0 diferentes.
- ESPN: 140 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 130 jogo(s) e público em 138 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 122 iguais (até 5 minutos), 12 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 662 cartões em 137 jogo(s), público em mais 2, autores em mais 1, hora em 1 jogo(s) que não tinham.
- hora do ogol x ESPN: 132 iguais (até 5 minutos), 3 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 126 jogos iguais, 4 diferentes.
- autores e cartões: 3 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 135 placares iguais, 0 diferentes.
- transfermarkt: 138 placares iguais, 2 diferentes.
- ESPN: 140 placares iguais, 0 diferentes.
- Diferenças: 2017-04-21 Brisbane Roar 1-1 Western Sydney Wanderers (transfermarkt 7-6); 2017-05-07 Sydney FC 1-1 Melbourne Victory (transfermarkt 5-3).
- Artilheiro: Besart Berisha (Melbourne Victory), 19; Jamie Maclaren (Brisbane Roar), 19.

### 2017/18

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 136 jogo(s) e público em 136 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 127 iguais (até 5 minutos), 7 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 604 cartões em 138 jogo(s), público em mais 4, hora em 2 jogo(s) que não tinham.
- hora do ogol x ESPN: 131 iguais (até 5 minutos), 4 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 133 jogos iguais, 3 diferentes.
- melhor campanha da fase regular (Premier): Sydney FC; o campeão é o vencedor da Grand Final.
- autores e cartões: 3 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 135 placares iguais, 0 diferentes.
- transfermarkt: 140 placares iguais, 0 diferentes.
- ESPN: 140 placares iguais, 0 diferentes.
- Artilheiro: Bobô (Sydney FC), 27.

### 2018/19

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 132 jogo(s) e público em 138 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 117 iguais (até 5 minutos), 16 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 605 cartões em 139 jogo(s), sem 2 cartão(ões) repetido(s) do feed em 1 jogo(s) (o mesmo jogador, cor e minuto a até 1; RC5-313), público em mais 2, hora em 1 jogo(s) que não tinham.
- hora do ogol x ESPN: 121 iguais (até 5 minutos), 14 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 130 jogos iguais, 1 diferentes.
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.
- autores e cartões: 3 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 135 placares iguais, 0 diferentes.
- transfermarkt: 138 placares iguais, 2 diferentes.
- ESPN: 140 placares iguais, 0 diferentes.
- Diferenças: 2019-05-10 Perth Glory 3-3 Adelaide United (transfermarkt 8-7); 2019-05-19 Perth Glory 0-0 Sydney FC (transfermarkt 1-4).
- Artilheiro: Roy Krishna (Wellington Phoenix), 18.

### 2019/20

- Formato: pontos corridos, 11 clubes, e fase final (Grand Final).
- Jogos: ogol.
- temporada parada pela covid de março a julho de 2020 e terminada em agosto.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (142 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 137 jogo(s) e público em 125 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 78 iguais (até 5 minutos), 3 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 146 jogo(s), 568 cartões em 144 jogo(s), público em mais 1, autores em mais 3, hora em 6 jogo(s) que não tinham.
- hora do ogol x ESPN: 135 iguais (até 5 minutos), 7 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 135 jogos iguais, 2 diferentes.
- autores e cartões: 4 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- artilheiro: a soma dos gols com autor dá Jamie Maclaren (22) e a Wikipédia en, Jamie Maclaren (23); sem as duas fontes iguais, fica de fora (D-75).
- RSSSF: 143 placares iguais, 0 diferentes.
- transfermarkt: 148 placares iguais, 0 diferentes.
- ESPN: 148 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (129 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 152 jogo(s) e público em 1 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 124 iguais (até 5 minutos), 5 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 161 jogo(s), 667 cartões em 158 jogo(s), público em mais 155, hora em 6 jogo(s) que não tinham.
- hora do ogol x ESPN: 124 iguais (até 5 minutos), 5 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 149 jogos iguais, 3 diferentes.
- autores e cartões: 4 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 156 placares iguais, 0 diferentes.
- transfermarkt: 161 placares iguais, 0 diferentes.
- ESPN: 161 placares iguais, 0 diferentes.
- Artilheiro: Jamie Maclaren (Melbourne City), 25.

### 2021/22

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- Melbourne City x Western Sydney Wanderers (2021-12-22): corrigido: o ogol dá 22/12/2021 (data marcada antes do adiamento); a RSSSF e o transfermarkt dão 09/01/2022.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (129 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 148 jogo(s) e público em 140 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 127 iguais (até 5 minutos), 0 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 163 jogo(s), 690 cartões em 161 jogo(s), público em mais 19, autores em mais 6, hora em 8 jogo(s) que não tinham.
- hora do ogol x ESPN: 128 iguais (até 5 minutos), 1 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 145 jogos iguais, 3 diferentes.
- melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final.
- autores e cartões: 3 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 154 placares iguais, 0 diferentes.
- transfermarkt: 161 placares iguais, 0 diferentes.
- ESPN: 163 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (145 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 159 jogo(s) e público em 163 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 141 iguais (até 5 minutos), 4 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 163 jogo(s), 753 cartões em 162 jogo(s), hora em 18 jogo(s) que não tinham.
- hora do ogol x ESPN: 140 iguais (até 5 minutos), 5 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 159 jogos iguais, 0 diferentes.
- melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final.
- autores e cartões: 5 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 156 placares iguais, 0 diferentes.
- transfermarkt: 163 placares iguais, 0 diferentes.
- ESPN: 163 placares iguais, 0 diferentes.
- Artilheiro: Jamie Maclaren (Melbourne City), 24.

### 2023/24

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (161 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 159 jogo(s) e público em 167 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 160 iguais (até 5 minutos), 1 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 169 jogo(s), 682 cartões em 167 jogo(s), público em mais 2, hora em 6 jogo(s) que não tinham.
- hora do ogol x ESPN: 159 iguais (até 5 minutos), 2 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 157 jogos iguais, 2 diferentes.
- autores e cartões: 4 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 162 placares iguais, 0 diferentes.
- transfermarkt: 168 placares iguais, 1 diferentes.
- ESPN: 169 placares iguais, 0 diferentes.
- Diferenças: 2024-05-05 Melbourne Victory 1-1 Melbourne City (transfermarkt 4-3).
- Artilheiro: Adam Taggart (Perth Glory), 20.

### 2024/25

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (168 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 168 jogo(s) e público em 174 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 166 iguais (até 5 minutos), 2 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 176 jogo(s), 600 cartões em 168 jogo(s), público em mais 2, hora em 8 jogo(s) que não tinham.
- hora do ogol x ESPN: 166 iguais (até 5 minutos), 2 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 166 jogos iguais, 0 diferentes.
- o Western United de Melbourne não jogou a 2025/26 (transfermarkt: "Western United FC (- 2026)").
- melhor campanha da fase regular (Premier): Auckland FC; o campeão é o vencedor da Grand Final.
- autores e cartões: 6 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- RSSSF: 169 placares iguais, 0 diferentes.
- transfermarkt: 176 placares iguais, 0 diferentes.
- ESPN: 176 placares iguais, 0 diferentes.
- Artilheiro: Adrian Segečić (Sydney FC), 13; Archie Goodwin (Adelaide United), 13.

### 2025/26

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (146 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn).
- transfermarkt (rodadas e fase final): autores dos gols em 152 jogo(s) e público em 159 (só onde o placar é o do pacote e os gols somam o placar, lado a lado).
- hora do ogol x transfermarkt: 145 iguais (até 5 minutos), 0 diferentes.
- ESPN (só no jogo com o mesmo placar): estádio em 163 jogo(s), 613 cartões em 160 jogo(s), público em mais 4, hora em 15 jogo(s) que não tinham.
- hora do ogol x ESPN: 144 iguais (até 5 minutos), 1 diferentes (fica a do ogol).
- autores do transfermarkt x ESPN (gols de cada lado): 151 jogos iguais, 1 diferentes.
- melhor campanha da fase regular (Premier): Newcastle Jets; o campeão é o vencedor da Grand Final.
- autores e cartões: 2 jogador(es) com 2 ou mais grafias no mesmo clube ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols e cartões não mudam).
- transfermarkt: 161 placares iguais, 2 diferentes.
- ESPN: 163 placares iguais, 0 diferentes.
- Diferenças: 2026-05-02 Auckland FC 1-1 Melbourne City (transfermarkt 8-7); 2026-05-16 Newcastle Jets 1-1 Sydney FC (transfermarkt 3-5).
- Artilheiro: Luka Jovanović (Adelaide United), 11; Sam Cosgrove (Auckland FC), 11.
