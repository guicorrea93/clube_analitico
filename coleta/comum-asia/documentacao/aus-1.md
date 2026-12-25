# Campeonato Australiano (`aus-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/aus-1/pacote/`, do código `coleta/aus-1/` e do relatório `docs/coleta/aus-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 49, de 1977 a 2025/26; 1 sem jogos.
- **Jogos:** 8384 (8383 com placar); **gols:** 23758; **gols com autor:** 19001 (80%); **cartões:** 11503.
- **Clubes:** 55; **artilheiros:** 36 edições com artilheiro (44 linhas, com empates).
- **Classificação final:** 49 edições; **tabelas publicadas guardadas para conferência:** 648 linhas.
- **No banco:** sim; **último commit do pacote:** e5879c0f.
- **Observação da competição:** National Soccer League (1977-2003/04) e A-League (2005/06 em diante; A-League Men desde 2021/22); campeão = vencedor da Grand Final desde 1984

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 49, de 1977 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): National Soccer League (1977 a 2003/04) e A-League (2005/06 em diante); 2004/05 sem liga. Campeão: a lista da RSSSF (`auschamp.html`), o vencedor da Grand Final desde 1984 (antes, o primeiro da tabela); a melhor campanha da fase regular (Premier) na observação. Vice: o perdedor da Grand Final (RSSSF e Wikipédia; até 1983, o 2º da tabela). Títulos: Sydney FC 5, Hakoah Sydney City East 4, Marconi Stallions 4, South Melbourne 4, Melbourne Victory 4, Adelaide City 3, Brisbane Roar 3, Central Coast Mariners 3, Sydney Olympic 2, Melbourne Knights 2, Wollongong Wolves 2, Perth Glory 2, Melbourne City 2, West Adelaide 1, St George 1, Brunswick Zebras 1, APIA Leichhardt 1, Brisbane Strikers 1, Newcastle Jets 1, Adelaide United 1, Western United de Melbourne 1, Auckland FC 1.

**Fontes:** RSSSF (`data/coleta/aus-1/rsssf/`, pasta `tablesa/`: uma página por temporada, menos 1986, 1989/90 e 1990/91, que vêm das tabelas finais `aushist.html`; jogos da fase regular de 1987 em parte e de 1996/97 a 2003/04, e da fase final de todas); ogol (competição "liga-australiana", jogos da fase regular de 1977 a 1983 e de 2005/06 em diante: `data/coleta/aus-1/ogol/` e `data/cache/ogol-aus-1/`); ozfootball.net (arquivo de John Punshon e Greg Stock, aceito na D-124: os jogos da fase regular de 1984 a 1993/94, e de 1994/95 e 1995/96 (estendida pelo Guilherme em 24/12/2026), nas temporadas em que a tabela refeita fecha com a da RSSSF, a fase final de 1989/90 e 1990/91, as datas e os mandos que faltam na RSSSF e os artilheiros; `data/coleta/aus-1/ozfootball/`); Wikipédia em inglês (lista de campeões com o vice, artigos das temporadas e dos clubes, em `data/coleta/aus-1/wikipedia/`). Fontes novas das pendências de fonte de 25/12/2026, só na A-League (2005/06 em diante) e só no jogo com o mesmo placar do pacote: o transfermarkt (`baixar_tm.py`, rodadas e fase final, `data/coleta/aus-1/transfermarkt/`: autores dos gols quando somam o placar, lado a lado, e público) e a ESPN (`baixar_espn.py`, liga aus.1, `data/coleta/aus-1/espn/`: estádio, cartões amarelos e vermelhos, o público e os autores que o transfermarkt não deu, e a hora). As datas, os mandos e os placares não mudam por elas. Artilheiros da A-League: a soma dos gols com autor contra o infobox da Wikipédia en (D-75). Também das pendências de fonte: 1984 entra com os jogos do ozfootball (a página repetia 3 blocos de jogo; sem as cópias, a tabela fecha com a da RSSSF); de 1996/97 a 2003/04, os autores e o público dos jogos da RSSSF pelas páginas das rodadas e da fase final do ozfootball (quando a lista de gols de cada lado soma o placar). Procurados sem proveito: FBref (403), o site da A-League (aleagues.com.au, jogos num widget da Opta), o Trove (a API pede chave) e os artigos de temporada dos clubes de 1977 a 1983 na Wikipédia en (copiam o ozfootball: não são 3ª fonte para as datas e os mandos).

**Clubes:** 55, com o país (os da Nova Zelândia: Football Kingz, New Zealand Knights, Wellington Phoenix e Auckland FC). Nome atual (ou o último); homônimos de outro país com a cidade (Western United de Melbourne, Carlton de Melbourne, Western Suburbs de Sydney). Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no `coleta/aus-1/clubes_aus.py`): trocas de nome (Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne; Melbourne Knights = Melbourne Croatia; Sydney United = Sydney Croatia; Brisbane Roar = Queensland Roar; Melbourne City = Melbourne Heart; Newcastle Jets = o Newcastle United da NSL...); separados: Newcastle KB United, Rosebud United, Breakers e Jets; Football Kingz e New Zealand Knights; Brisbane Lions e Brisbane Roar (D-125 e D-126). O clube de Morwell da NSL tem o nome de exibição "Eastern Pride", o último dele (D-126 c; antes, "Falcons 2000").

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação (2000/01: todos os jogos do Carlton, que desistiu). A fase final em fases próprias ("Eliminatória", "Semifinal maior", "Semifinal menor", "Preliminar da Grand Final", "Final"...), na ordem das datas; 2002/03 com o "Grupo do título" dos 6 primeiros; 1984 e 1985 com a "Decisão da conferência" e a final nacional em ida e volta. Jogos: do ogol onde ele tem, da RSSSF nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia (menos onde o transfermarkt confirma a do ogol). Correções com prova em `coleta/aus-1/explicacoes.py`. Classificação (D-02): o campeão e o vice; em 2002/03 o grupo dos 6 pela tabela publicada (D-74); depois os eliminados por fase alcançada e, na mesma fase, pelos pontos da campanha toda; os outros pela tabela. Os números somam a fase regular (tabela da RSSSF) e a fase final. Artilheiros só onde duas fontes conferem (D-75). Hora: a local da cidade do mandante: a do ogol (de Brasília, convertida) de 2009/10 em diante (o transfermarkt confere); onde o pacote não tem hora (2005/06 a 2008/09, a fase final, alguns jogos), a da ESPN quando bate, a até 5 minutos, com a do ogol ou, sem ela, com a do transfermarkt (fica a hora marcada da outra fonte); sem as duas, fica vazia. **D-228:** o jogo da rodada de vários dias, sem o dia em nenhuma fonte, fica sem data, com "data entre X e Y (a página dá só o intervalo)" na observação: 161 jogos (1994/95 129, 1999/00 3, 2000/01 29). O 1º dia fica só por dentro do código (ordem e casamento com as outras fontes).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 46.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 1997/98.
- **Edições sem tabela para conferir** (2): 1986, 1987.
- **Edições com menos jogos que o esperado:** 1984 (350 de 336), 1985 (278 de 264), 1987 (30 de 156), 1988 (188 de 182), 1989 (188 de 182), 1989/90 (188 de 182), 1990/91 (188 de 182), 1991/92 (188 de 182), 1992/93 (191 de 182), 1993/94 (191 de 182), 1994/95 (165 de 156), 1995/96 (207 de 198), 1996/97 (191 de 182), 1997/98 (191 de 182), 1998/99 (219 de 210), 1999/00 (279 de 272), 2000/01 (249 de 225), 2001/02 (165 de 156), 2002/03 (186 de 156), 2003/04 (165 de 156), 2005/06 (90 de 84), 2006/07 (90 de 84), 2007/08 (90 de 84), 2008/09 (90 de 84), 2009/10 (142 de 135), 2010/11 (172 de 165), 2011/12 (142 de 135), 2012/13 (140 de 135), 2013/14 (140 de 135), 2014/15 (140 de 135), 2015/16 (140 de 135), 2016/17 (140 de 135), 2017/18 (140 de 135), 2018/19 (140 de 135), 2019/20 (148 de 143), 2020/21 (161 de 156), 2021/22 (163 de 156), 2022/23 (163 de 156), 2023/24 (169 de 162), 2024/25 (176 de 169), 2025/26 (163 de 156).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 3 | 546 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 11 | 2124 | 100% | 0% | 98% | 0% | 0% | 54% | 52% | 0.0 |
| 1990s | 10 | 2010 | 93% | 0% | 96% | 0% | 0% | 88% | 96% | 0.0 |
| 2000s | 9 | 1267 | 98% | 27% | 92% | 39% | 0% | 84% | 95% | 1.4 |
| 2010s | 10 | 1442 | 100% | 97% | 96% | 99% | 0% | 98% | 100% | 3.9 |
| 2020s | 6 | 995 | 100% | 94% | 96% | 100% | 0% | 99% | 100% | 4.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1977 a 1980: 14 clubes
- 1981 a 1983: 16 clubes
- 1984 a 1986: 24 clubes
- 1987: 13 clubes
- 1988 a 1993/94: 14 clubes
- 1994/95: 13 clubes
- 1995/96: 12 clubes
- 1996/97 a 1997/98: 14 clubes
- 1998/99: 15 clubes
- 1999/00 a 2000/01: 16 clubes
- 2001/02 a 2003/04: 13 clubes
- 2005/06 a 2008/09: 8 clubes
- 2009/10: 10 clubes
- 2010/11: 11 clubes
- 2011/12 a 2018/19: 10 clubes
- 2019/20: 11 clubes
- 2020/21 a 2023/24: 12 clubes
- 2024/25: 13 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1977 a 1982: 2
- 1983: 3
- 1984 a 1991/92: 2
- 1992/93 a 1993/94: 3
- 1994/95: 4
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1977 a 2003/04: National Soccer League <ano>
- 2005/06 a 2025/26: A-League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1977 a 1980: pontos corridos, 14 clubes
- 1981 a 1983: pontos corridos, 16 clubes
- 1984 a 1985: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF)
- 1986: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (sem os jogos da fase regular)
- 1987: pontos corridos, 13 clubes (jogos incompletos)
- 1988 a 1993/94: pontos corridos, 14 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF)
- 1994/95: pontos corridos, 13 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF)
- 1995/96: pontos corridos, 12 clubes, e fase final (Grand Final) (jogos do ozfootball, conferidos com a tabela da RSSSF)
- 1996/97 a 1997/98: pontos corridos, 14 clubes, e fase final (Grand Final)
- 1998/99: pontos corridos, 15 clubes, e fase final (Grand Final)
- 1999/00 a 2000/01: pontos corridos, 16 clubes, e fase final (Grand Final)
- 2001/02: pontos corridos, 13 clubes, e fase final (Grand Final)
- 2002/03: pontos corridos, 13 clubes, grupo dos 6 primeiros e Grand Final
- 2003/04: pontos corridos, 13 clubes, e fase final (Grand Final)
- 2005/06 a 2008/09: pontos corridos, 8 clubes, e fase final (Grand Final)
- 2009/10: pontos corridos, 10 clubes, e fase final (Grand Final)
- 2010/11: pontos corridos, 11 clubes, e fase final (Grand Final)
- 2011/12 a 2018/19: pontos corridos, 10 clubes, e fase final (Grand Final)
- 2019/20: pontos corridos, 11 clubes, e fase final (Grand Final)
- 2020/21 a 2023/24: pontos corridos, 12 clubes, e fase final (Grand Final)
- 2024/25: pontos corridos, 13 clubes, e fase final (Grand Final)
- 2025/26: pontos corridos, 12 clubes, e fase final (Grand Final)

**Fases e grupos de cada edição com mais de uma fase:**

- 1984: Liga (grupos, 2 grupos); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Decisão da conferência (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1985: Liga (grupos, 2 grupos); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Decisão da conferência (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1988: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989/90: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1990/91: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1991/92: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1992/93: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico)
- 1993/94: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1994/95: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996/97: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1997/98: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1998/99: Liga (liga); Eliminatória (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999/00: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000/01: Liga (liga); Eliminatória (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001/02: Liga (liga); Eliminatória (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002/03: Liga (liga); Grupo do título (liga); Final (mata_mata, jogo_unico)
- 2003/04: Liga (liga); Eliminatória (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006/07: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007/08: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009/10: Liga (liga); Semifinal maior (mata_mata, ida_volta); Eliminatória (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010/11: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011/12: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012/13: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013/14: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014/15: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016/17: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017/18: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018/19: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019/20: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020/21: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021/22: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2022/23: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2023/24: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024/25: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2025/26: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 49 edições

**Observações das edições:**

- 1977: primeira edição da liga nacional; até 1983 o campeão é o primeiro da tabela; datas do ogol; o ozfootball dá um dia antes em 158 dos 182 jogos, e sem 3ª fonte elas ficam (AUS1-019); os artigos de temporada dos clubes na Wikipédia en dão as do ozfootball, mas copiam o ozfootball (citado em todos os jogos): não são 3ª fonte; os 6 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (placar e lista de gols) e fecham a tabela da RSSSF; a matriz fica sozinha
- 1978: houve uma fase final depois da tabela (vencedor: Eastern Suburbs), que não valia o título (Wikipédia en, National Soccer League); os jogos dela não entram; o Western Suburbs se juntou ao APIA Leichhardt depois da temporada (ozfootball: "Western Suburbs amalgamated with APIA Leichhardt")
- 1979: 2 pontos por vitória e 1 por empate, e 1 ponto de bônus por vitória por 4 gols ou mais (ozfootball e Wikipédia en; o bônus está no ajuste de pontos); houve uma fase final com Grand Final em ida e volta (vencedor: Sydney City), que não valia o título (Wikipédia en); os jogos dela não entram; datas do ogol; o ozfootball dá um dia antes nas rodadas 1 a 6 (16 jogos), e sem 3ª fonte elas ficam (AUS1-019); os artigos de temporada dos clubes na Wikipédia en dão as do ozfootball, mas copiam o ozfootball (citado em todos os jogos): não são 3ª fonte; os 1 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (APIA Leichhardt 1-2 Brisbane City: a lista de gols dá 1-2; o placar escrito, 1-1) e fecham a tabela da RSSSF; a matriz fica sozinha; Newcastle KB United 3-0 South Melbourne, decidido fora de campo: jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979); South Melbourne 0-3 Sydney Olympic, decidido fora de campo: jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979); Heidelberg United 3-0 South Melbourne, decidido fora de campo: jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979); Marconi Stallions: +4 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); Heidelberg United: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); Hakoah Sydney City East: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); Brisbane City: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); Adelaide City: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); Newcastle KB United: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); West Adelaide: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); Footscray JUST: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)); South Melbourne: +1 ponto(s) na tabela (RSSSF; bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en))
- 1980: houve uma fase final depois da tabela (vencedor: Heidelberg United), que não valia o título (Wikipédia en); os jogos dela não entram; os 1 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (placar) e fecham a tabela da RSSSF; a matriz fica sozinha
- 1981: Marconi Stallions x Newcastle KB United (1981-06-17): divergência: o ozfootball dá 17/05/1981; sem 3ª fonte, fica a do ogol; Marconi Stallions x Blacktown City (1981-08-26): divergência: o ozfootball dá 16/08/1981; sem 3ª fonte, fica a do ogol
- 1982: houve uma fase final depois da tabela (vencedor: St George), que não valia o título (Wikipédia en); os jogos dela não entram; Canberra City x Wollongong Wolves (1982-03-23): divergência: o ozfootball dá 28/03/1982; sem 3ª fonte, fica a do ogol
- 1983: os 2 placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball (pela lista de gols: St George 1-1 Preston Lions, com o gol contra de Odzakov, e Brisbane City 3-0 South Melbourne, com Glockner e Hamilton 2; o placar escrito dá 1-2 e 2-0) e fecham a tabela da RSSSF; a matriz fica sozinha; St George x APIA Leichhardt (0000-00-00): corrigido: o ogol não tem a data; a do ozfootball (rodada 20, 30/09/1983)
- 1984: duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta; jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Brunswick Zebras 1-1 West Adelaide (1984-03-11): placar da lista de gols da página (o ozfootball escreve 1-2); o Newcastle KB United jogou as 7 primeiras rodadas e o Adamstown Rosebud assumiu o time, que seguiu como Newcastle Rosebud United (ozfootball, tabela de 1984; Wikipédia en Newcastle KB United); a linha e os jogos ficam com o Rosebud (D-29 e B); melhor campanha da fase regular (Premier): Hakoah Sydney City East (conferência norte) e South Melbourne (conferência sul); o campeão é o vencedor da Grand Final
- 1985: duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta; jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Sydney Olympic 1-0 Wollongong Wolves (1985-06-30): placar da lista de gols da página (o ozfootball escreve 2-0); melhor campanha da fase regular (Premier): Hakoah Sydney City East (conferência norte) e South Melbourne (conferência sul); o campeão é o vencedor da Grand Final
- 1986: duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta; a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html); o ozfootball tem os 263 jogos da fase regular, mas a tabela refeita deles não fecha com a da RSSSF (Marconi Stallions 22 9-7-6 35-22 na RSSSF, 22 9-7-6 35-23 nos jogos; APIA Leichhardt 22 9-6-7 25-23 na RSSSF, 21 9-5-7 23-21 nos jogos; Canterbury-Marrickville 22 2-7-13 17-41 na RSSSF, 21 2-6-13 15-39 nos jogos; Inter Monaro 22 3-5-14 17-43 na RSSSF, 22 3-5-14 18-43 nos jogos...): ficam de fora (D-124); a liga cortou 11 clubes para 1987 (Wikipédia en, National Soccer League: "the league dumped 11 teams"; ozfootball): Hakoah Sydney City East, Newcastle Rosebud United, Wollongong Wolves, Blacktown City, Canberra City, Canterbury-Marrickville, Inter Monaro, Brisbane Lions, Brisbane City, West Adelaide e Green Gully; melhor campanha da fase regular (Premier): Sydney United (conferência norte) e Brunswick Zebras (conferência sul); o campeão é o vencedor da Grand Final
- 1987: sem fase final pelo título (Wikipédia en: "the league also dispensed with finals for the 1987 season"); a Grand Final pós-temporada (St George 4-0 APIA Leichhardt) não valia o título (ozfootball) e não entra; Heidelberg United 0-3 Footscray JUST, decidido fora de campo: jogo dado ao Footscray JUST: o Heidelberg usou um jogador sem registro (Scott Fraser; ozfootball 1987; a matriz da Wikipédia en dá 0-3); o ozfootball tem os 156 jogos da fase regular, mas a tabela refeita deles não fecha com a da RSSSF (Marconi Stallions 24 11-5-8 41-25 na RSSSF, 24 11-5-8 40-25 nos jogos; Footscray JUST 24 7-8-9 17-27 na RSSSF, 24 7-8-9 17-26 nos jogos): ficam de fora (D-124)
- 1988: jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Footscray JUST 3-0 APIA Leichhardt (1988-01-29): placar da lista de gols da página (o ozfootball escreve 2-0); melhor campanha da fase regular (Premier): Wollongong Wolves; o campeão é o vencedor da Grand Final
- 1989: jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF
- 1989/90: a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html); jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; fase final do ozfootball (a RSSSF não tem os jogos); melhor campanha da fase regular (Premier): Marconi Stallions; o campeão é o vencedor da Grand Final
- 1990/91: a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html); jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 2 placar(es) pela lista de gols da página: Sydney Olympic 2-0 Sunshine George Cross (1990-12-02): placar da lista de gols da página (o ozfootball escreve 2-2); Parramatta FC 3-0 Wollongong United (1991-01-06): placar da lista de gols da página (o ozfootball escreve 2-0); fase final do ozfootball (a RSSSF não tem os jogos); melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final
- 1991/92: jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final
- 1992/93: jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 1 placar(es) pela lista de gols da página: Parramatta FC 2-2 Melbourne Knights (1993-01-03): placar da lista de gols da página (o ozfootball escreve 3-2); melhor campanha da fase regular (Premier): South Melbourne; o campeão é o vencedor da Grand Final; Preston Lions: -4 ponto(s) na tabela (RSSSF; 4 pontos tirados por punição disciplinar (briga de torcida; Wikipédia en: "Preston Makedonia deducted 4 points for crowd disturbances"; ozfootball))
- 1993/94: jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 2 placar(es) pela lista de gols da página: West Adelaide 5-0 Heidelberg United (1994-02-20): placar da lista de gols da página (o ozfootball escreve 3-0); Sydney Olympic 3-1 West Adelaide (1994-03-13): placar da lista de gols da página (o ozfootball escreve 2-1); melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final
- 1994/95: 4 pontos por vitória; o empate ia para os pênaltis: 2 pontos para quem vencia e 1 para quem perdia (RSSSF aushist e aus95, Wikipédia en); os empates da tabela são os jogos decididos nos pênaltis; jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; 129 jogo(s) da rodada de vários dias do ozfootball ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228); Parramatta FC, Brunswick Zebras (Melbourne SC) e Heidelberg United foram excluídos da liga depois da temporada (Wikipédia en 1995-96: "Parramatta Eagles, Melbourne SC and Heidelberg United were excluded from the national league")
- 1995/96: fase regular em três turnos: 33 rodadas e cada par se enfrentou 3 vezes, um dos dois com 2 jogos em casa (33 jogos por clube na tabela da RSSSF; as rodadas do ozfootball); jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha com a da RSSSF; melhor campanha da fase regular (Premier): Marconi Stallions; o campeão é o vencedor da Grand Final
- 1996/97: autores do ozfootball (páginas das rodadas e da fase final) em 169 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 183 jogo(s) que a RSSSF não tem; o Collingwood Warriors desistiu depois da temporada (RSSSF aus97: "Collingwood Warriors withdrew after the season"); melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final
- 1997/98: autores do ozfootball (páginas das rodadas e da fase final) em 151 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 178 jogo(s) que a RSSSF não tem
- 1998/99: 7 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF; 3 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos); autores do ozfootball (páginas das rodadas e da fase final) em 199 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 213 jogo(s) que a RSSSF não tem; o West Adelaide desistiu depois da temporada (RSSSF aus99: "West Adelaide Sharks withdrew after the season"); melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final
- 1999/00: 10 data(s) do ozfootball, que a RSSSF não tem (D-124); 16 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF; 3 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (sem o dia no ozfootball; D-228); autores do ozfootball (páginas das rodadas e da fase final) em 266 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 273 jogo(s) que a RSSSF não tem; os Newcastle Breakers foram desfeitos: a Soccer Australia cassou a licença (Wikipédia en Newcastle Jets); o Newcastle United de 2000/01 é outro clube (D-126 a); melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final
- 2000/01: O Carlton desistiu depois da rodada 8; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário ("all matches vs Carlton awarded 3-0 to opponents") e tira o Carlton da tabela; os jogos ficam como "awd"; 93 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF; 29 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (sem o dia no ozfootball; D-228); 7 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos); autores do ozfootball (páginas das rodadas e da fase final) em 196 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 208 jogo(s) que a RSSSF não tem; saíram depois da temporada o Canberra Cosmos (excluído; RSSSF aus01) e o Eastern Pride (rebaixado e desfeito; Wikipédia en Falcons 2000 SC); o Carlton desistiu no meio dela; melhor campanha da fase regular (Premier): South Melbourne; o campeão é o vencedor da Grand Final; Eastern Pride: -20 ponto(s) na tabela (RSSSF; perdeu todos os pontos por quebra de regulamento (RSSSF aus01: "stripped of all their points following a breach of regulations"))
- 2001/02: 4 jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF; 1 mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos); autores do ozfootball (páginas das rodadas e da fase final) em 151 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 158 jogo(s) que a RSSSF não tem; melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final
- 2002/03: depois da fase regular, os 6 primeiros jogaram um grupo em turno e returno ("Championship Playoff") e os 2 primeiros dele, a Grand Final; autores do ozfootball (páginas das rodadas e da fase final) em 175 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 184 jogo(s) que a RSSSF não tem; o Adelaide City saiu da liga depois da temporada (Wikipédia en Adelaide City FC); melhor campanha da fase regular (Premier): Sydney Olympic; o campeão é o vencedor da Grand Final
- 2003/04: autores do ozfootball (páginas das rodadas e da fase final) em 143 jogo(s), onde a lista de gols de cada lado soma o placar; público do ozfootball (páginas das rodadas) em 157 jogo(s) que a RSSSF não tem
- 2005/06: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 63 jogo(s) e público em 67 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); ESPN (só no jogo com o mesmo placar): estádio em 87 jogo(s), 313 cartões em 83 jogo(s), público em mais 23, autores em mais 16, hora em 73 jogo(s) que não tinham; autores do transfermarkt x ESPN (gols de cada lado): 60 jogos iguais, 0 diferentes; melhor campanha da fase regular (Premier): Adelaide United; o campeão é o vencedor da Grand Final
- 2006/07: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 25 jogo(s) e público em 27 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); ESPN (só no jogo com o mesmo placar): estádio em 88 jogo(s), 317 cartões em 84 jogo(s), público em mais 20, autores em mais 51, hora em 68 jogo(s) que não tinham; autores do transfermarkt x ESPN (gols de cada lado): 22 jogos iguais, 0 diferentes; o New Zealand Knights perdeu a licença depois da temporada (Wikipédia en New Zealand Knights FC); Sydney FC: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados por estourar o teto salarial (Wikipédia en: "penalised three competition points following round 18 due to salary cap breaches")); artilheiro: a soma dos gols com autor dá Archie Thompson (10) e a Wikipédia en, Archie Thompson (15); sem as duas fontes iguais, fica de fora (D-75)
- 2007/08: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 8 jogo(s) e público em 15 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); ESPN (só no jogo com o mesmo placar): estádio em 88 jogo(s), 449 cartões em 88 jogo(s), público em mais 3, autores em mais 69, hora em 46 jogo(s) que não tinham; autores do transfermarkt x ESPN (gols de cada lado): 5 jogos iguais, 0 diferentes; melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final
- 2008/09: 14 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo; a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 28 jogo(s) e público em 67 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); ESPN (só no jogo com o mesmo placar): estádio em 90 jogo(s), 324 cartões em 85 jogo(s), público em mais 2, autores em mais 49, hora em 25 jogo(s) que não tinham; autores do transfermarkt x ESPN (gols de cada lado): 24 jogos iguais, 1 diferentes
- 2009/10: 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (130 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 126 jogo(s) e público em 136 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 82 iguais (até 5 minutos), 16 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 138 jogo(s), 428 cartões em 120 jogo(s), hora em 2 jogo(s) que não tinham; hora do ogol x ESPN: 68 iguais (até 5 minutos), 58 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 71 jogos iguais, 1 diferentes
- 2010/11: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (154 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 157 jogo(s) e público em 171 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 133 iguais (até 5 minutos), 19 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 171 jogo(s), 581 cartões em 162 jogo(s), autores em mais 1, hora em 8 jogo(s) que não tinham; hora do ogol x ESPN: 76 iguais (até 5 minutos), 77 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 140 jogos iguais, 0 diferentes; o North Queensland Fury foi tirado da liga em 01/03/2011, depois da temporada (Wikipédia en)
- 2011/12: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (132 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 129 jogo(s) e público em 136 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 122 iguais (até 5 minutos), 4 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 139 jogo(s), 438 cartões em 129 jogo(s), autores em mais 2, hora em 2 jogo(s) que não tinham; hora do ogol x ESPN: 36 iguais (até 5 minutos), 94 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 97 jogos iguais, 1 diferentes; o Gold Coast United perdeu a licença em 29/02/2012 ("FFA revoked Palmer's Gold Coast United A-League licence"; Wikipédia en); melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final
- 2012/13: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (134 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 131 jogo(s) e público em 137 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 130 iguais (até 5 minutos), 3 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 660 cartões em 138 jogo(s), autores em mais 4, hora em 1 jogo(s) que não tinham; hora do ogol x ESPN: 28 iguais (até 5 minutos), 106 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 118 jogos iguais, 0 diferentes; melhor campanha da fase regular (Premier): Western Sydney Wanderers; o campeão é o vencedor da Grand Final; artilheiro: a soma dos gols com autor dá Daniel McBreen (17) e a Wikipédia en, Daniel McBreen (19); sem as duas fontes iguais, fica de fora (D-75)
- 2013/14: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 128 jogo(s) e público em 137 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 115 iguais (até 5 minutos), 20 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 139 jogo(s), 241 cartões em 51 jogo(s), público em mais 1, autores em mais 3, hora em 2 jogo(s) que não tinham; hora do ogol x ESPN: 55 iguais (até 5 minutos), 80 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 48 jogos iguais, 1 diferentes
- 2014/15: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (131 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 130 jogo(s) e público em 140 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 86 iguais (até 5 minutos), 45 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 139 jogo(s), 587 cartões em 134 jogo(s), hora em 5 jogo(s) que não tinham; hora do ogol x ESPN: 88 iguais (até 5 minutos), 42 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 124 jogos iguais, 1 diferentes
- 2015/16: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 130 jogo(s) e público em 140 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 121 iguais (até 5 minutos), 12 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 719 cartões em 140 jogo(s), hora em 2 jogo(s) que não tinham; hora do ogol x ESPN: 124 iguais (até 5 minutos), 11 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 128 jogos iguais, 2 diferentes; artilheiro: a soma dos gols com autor dá Bruno Fornaroli (24) e a Wikipédia en, Bruno Fornaroli (25); sem as duas fontes iguais, fica de fora (D-75)
- 2016/17: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 130 jogo(s) e público em 138 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 122 iguais (até 5 minutos), 12 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 662 cartões em 137 jogo(s), público em mais 2, autores em mais 1, hora em 1 jogo(s) que não tinham; hora do ogol x ESPN: 132 iguais (até 5 minutos), 3 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 126 jogos iguais, 4 diferentes
- 2017/18: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 136 jogo(s) e público em 136 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 127 iguais (até 5 minutos), 7 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 604 cartões em 138 jogo(s), público em mais 4, hora em 2 jogo(s) que não tinham; hora do ogol x ESPN: 131 iguais (até 5 minutos), 4 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 133 jogos iguais, 3 diferentes; melhor campanha da fase regular (Premier): Sydney FC; o campeão é o vencedor da Grand Final
- 2018/19: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (135 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 132 jogo(s) e público em 138 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 117 iguais (até 5 minutos), 16 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 140 jogo(s), 607 cartões em 139 jogo(s), público em mais 2, hora em 1 jogo(s) que não tinham; hora do ogol x ESPN: 121 iguais (até 5 minutos), 14 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 130 jogos iguais, 1 diferentes; melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final
- 2019/20: temporada parada pela covid de março a julho de 2020 e terminada em agosto; 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (142 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 137 jogo(s) e público em 125 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 78 iguais (até 5 minutos), 3 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 146 jogo(s), 568 cartões em 144 jogo(s), público em mais 1, autores em mais 3, hora em 6 jogo(s) que não tinham; hora do ogol x ESPN: 135 iguais (até 5 minutos), 7 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 135 jogos iguais, 2 diferentes; artilheiro: a soma dos gols com autor dá Jamie Maclaren (22) e a Wikipédia en, Jamie Maclaren (23); sem as duas fontes iguais, fica de fora (D-75)
- 2020/21: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (129 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 152 jogo(s) e público em 1 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 124 iguais (até 5 minutos), 5 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 161 jogo(s), 667 cartões em 158 jogo(s), público em mais 155, hora em 6 jogo(s) que não tinham; hora do ogol x ESPN: 124 iguais (até 5 minutos), 5 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 149 jogos iguais, 3 diferentes
- 2021/22: Melbourne City x Western Sydney Wanderers (2021-12-22): corrigido: o ogol dá 22/12/2021 (data marcada antes do adiamento); a RSSSF e o transfermarkt dão 09/01/2022; hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (129 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 148 jogo(s) e público em 140 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 127 iguais (até 5 minutos), 0 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 163 jogo(s), 690 cartões em 161 jogo(s), público em mais 19, autores em mais 6, hora em 8 jogo(s) que não tinham; hora do ogol x ESPN: 128 iguais (até 5 minutos), 1 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 145 jogos iguais, 3 diferentes; melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final
- 2022/23: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (145 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 159 jogo(s) e público em 163 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 141 iguais (até 5 minutos), 4 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 163 jogo(s), 753 cartões em 162 jogo(s), hora em 18 jogo(s) que não tinham; hora do ogol x ESPN: 140 iguais (até 5 minutos), 5 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 159 jogos iguais, 0 diferentes; melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final
- 2023/24: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (161 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 159 jogo(s) e público em 167 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 160 iguais (até 5 minutos), 1 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 169 jogo(s), 682 cartões em 167 jogo(s), público em mais 2, hora em 6 jogo(s) que não tinham; hora do ogol x ESPN: 159 iguais (até 5 minutos), 2 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 157 jogos iguais, 2 diferentes
- 2024/25: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (168 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 168 jogo(s) e público em 174 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 166 iguais (até 5 minutos), 2 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 176 jogo(s), 600 cartões em 168 jogo(s), público em mais 2, hora em 8 jogo(s) que não tinham; hora do ogol x ESPN: 166 iguais (até 5 minutos), 2 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 166 jogos iguais, 0 diferentes; o Western United de Melbourne não jogou a 2025/26 (transfermarkt: "Western United FC (- 2026)"); melhor campanha da fase regular (Premier): Auckland FC; o campeão é o vencedor da Grand Final
- 2025/26: hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, nos jogos fora de casa da covid e quando a data local não é a do jogo (146 jogos com a hora do ogol); a ESPN completa onde pode (dados_espn); transfermarkt (rodadas e fase final): autores dos gols em 152 jogo(s) e público em 159 (só onde o placar é o do pacote e os gols somam o placar, lado a lado); hora do ogol x transfermarkt: 145 iguais (até 5 minutos), 0 diferentes; ESPN (só no jogo com o mesmo placar): estádio em 163 jogo(s), 613 cartões em 160 jogo(s), público em mais 4, hora em 15 jogo(s) que não tinham; hora do ogol x ESPN: 144 iguais (até 5 minutos), 1 diferentes (fica a do ogol); autores do transfermarkt x ESPN (gols de cada lado): 151 jogos iguais, 1 diferentes; melhor campanha da fase regular (Premier): Newcastle Jets; o campeão é o vencedor da Grand Final

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Sydney FC: 5
- Hakoah Sydney City East: 4
- Marconi Stallions: 4
- South Melbourne: 4
- Melbourne Victory: 4
- Adelaide City: 3
- Brisbane Roar: 3
- Central Coast Mariners: 3
- Sydney Olympic: 2
- Melbourne Knights: 2
- Wollongong Wolves: 2
- Perth Glory: 2
- Melbourne City: 2
- West Adelaide: 1
- St George: 1
- Brunswick Zebras: 1
- APIA Leichhardt: 1
- Brisbane Strikers: 1
- Newcastle Jets: 1
- Adelaide United: 1
- Western United de Melbourne: 1
- Auckland FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1977 | Hakoah Sydney City East | Marconi Stallions |
| 1978 | West Adelaide | Hakoah Sydney City East |
| 1979 | Marconi Stallions | Heidelberg United |
| 1980 | Hakoah Sydney City East | Heidelberg United |
| 1981 | Hakoah Sydney City East | South Melbourne |
| 1982 | Hakoah Sydney City East | St George |
| 1983 | St George | Hakoah Sydney City East |
| 1984 | South Melbourne | Sydney Olympic |
| 1985 | Brunswick Zebras | Hakoah Sydney City East |
| 1986 | Adelaide City | Sydney Olympic |
| 1987 | APIA Leichhardt | Preston Lions |
| 1988 | Marconi Stallions | Sydney United |
| 1989 | Marconi Stallions | Sydney Olympic |
| 1989/90 | Sydney Olympic | Marconi Stallions |
| 1990/91 | South Melbourne | Melbourne Knights |
| 1991/92 | Adelaide City | Melbourne Knights |
| 1992/93 | Marconi Stallions | Adelaide City |
| 1993/94 | Adelaide City | Melbourne Knights |
| 1994/95 | Melbourne Knights | Adelaide City |
| 1995/96 | Melbourne Knights | Marconi Stallions |
| 1996/97 | Brisbane Strikers | Sydney United |
| 1997/98 | South Melbourne | Carlton de Melbourne |
| 1998/99 | South Melbourne | Sydney United |
| 1999/00 | Wollongong Wolves | Perth Glory |
| 2000/01 | Wollongong Wolves | South Melbourne |
| 2001/02 | Sydney Olympic | Perth Glory |
| 2002/03 | Perth Glory | Sydney Olympic |
| 2003/04 | Perth Glory | Parramatta Power |
| 2005/06 | Sydney FC | Central Coast Mariners |
| 2006/07 | Melbourne Victory | Adelaide United |
| 2007/08 | Newcastle Jets | Central Coast Mariners |
| 2008/09 | Melbourne Victory | Adelaide United |
| 2009/10 | Sydney FC | Melbourne Victory |
| 2010/11 | Brisbane Roar | Central Coast Mariners |
| 2011/12 | Brisbane Roar | Perth Glory |
| 2012/13 | Central Coast Mariners | Western Sydney Wanderers |
| 2013/14 | Brisbane Roar | Western Sydney Wanderers |
| 2014/15 | Melbourne Victory | Sydney FC |
| 2015/16 | Adelaide United | Western Sydney Wanderers |
| 2016/17 | Sydney FC | Melbourne Victory |
| 2017/18 | Melbourne Victory | Newcastle Jets |
| 2018/19 | Sydney FC | Perth Glory |
| 2019/20 | Sydney FC | Melbourne City |
| 2020/21 | Melbourne City | Sydney FC |
| 2021/22 | Western United de Melbourne | Melbourne City |
| 2022/23 | Central Coast Mariners | Melbourne City |
| 2023/24 | Central Coast Mariners | Melbourne Victory |
| 2024/25 | Melbourne City | Melbourne Victory |
| 2025/26 | Auckland FC | Sydney FC |

**Rebaixados marcados na classificação:** 19 em 14 edições (só onde a tabela publicada marca a queda); quem mais caiu: St George (2), Blacktown City (2), Heidelberg United (2), Mooroolbark (1), Sydney Olympic (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1979: Marconi Stallions +4
- 1979: Heidelberg United +1
- 1979: Hakoah Sydney City East +1
- 1979: Brisbane City +1
- 1979: Adelaide City +1
- 1979: Newcastle KB United +1
- 1979: West Adelaide +1
- 1979: Footscray JUST +1
- 1979: South Melbourne +1
- 1992/93: Preston Lions -4
- 1994/95: Melbourne Knights +2
- 1994/95: Adelaide City +1
- 1994/95: South Melbourne +3
- 1994/95: Sydney United +3
- 1994/95: Eastern Pride +4
- 1994/95: West Adelaide +5
- 1994/95: Brisbane Strikers +3
- 1994/95: Wollongong Wolves +2
- 1994/95: Sydney Olympic +1
- 1994/95: Marconi Stallions +4
- 1994/95: Brunswick Zebras +4
- 1994/95: Parramatta FC +2
- 1994/95: Heidelberg United +1
- 2000/01: Eastern Pride -20
- 2006/07: Sydney FC -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/aus-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 6)

- **1999/00 · 1:** «Major Semifinal [Jun 4]» → «Preliminary Final [Jun 4]»: a RSSSF (aus00) chama de "Major Semifinal" o Wollongong x Carlton de 04/06/2000: o Wollongong tinha perdido a semifinal maior para o Perth Glory (1-0 e 0-2) e o Carlton vencido a menor; é a Preliminary Final
- **1999/00 · 2:** «Grand Final [Perth, Jun 11;» → «Grand Final [Jun 11, Perth;»: com a cidade antes da data ("[Perth, Jun 11"), a data da Grand Final não era lida e o jogo ficava com a da Preliminary Final
- **2002/03 · 1:** «Round 25
[Feb 12]
South Melbourne     1-0 Brisbane Strikers
[Feb 7]
Adelaide Force      2-1 Wollongong Wolves  
Newcastle United    1-2 Football Kingz      
Northern Spirit     2-1 Marconi Stallions  
[Feb 8]
Perth Glory         3-1 Melbourne Knights  
[Feb 9]» → «Round 25
[Mar 12]
South Melbourne     1-0 Brisbane Strikers
[Mar 7]
Adelaide Force      2-1 Wollongong Wolves  
Newcastle United    1-2 Football Kingz      
Northern Spirit     2-1 Marconi Stallions  
[Mar 8]
Perth Glory         3-1 Melbourne Knights  
[Mar 9]»: a RSSSF (aus03) dá a rodada 25 em fevereiro ([Feb 7], [Feb 8], [Feb 9], [Feb 12]), entre a rodada 24 (28/02 a 02/03) e a 26: é março (com fevereiro, 5 clubes ficavam com 2 jogos no mesmo dia)
- **1990/91 · 1:** «14. Wollongong Makedonia26     3» → «14. Wollongong Makedonia 26     3»: na aushist o nome do 14º vem colado no número de jogos ("Wollongong Makedonia26"); com o espaço, a linha é a do ozfootball (26 jogos, 3-9-14, 23-53, 15 pontos; AUS1-006)
- **1983 · 1:** «8. APIA Leichhardt          30  11  6 13  42-36  39» → «8. APIA Leichhardt          30  11  6 13  43-36  39»: a RSSSF dá o APIA com 42 gols pró; os jogos (ogol), o ozfootball e a Wikipédia en dão 43 (AUS1-017)
- **1983 · 2:** «13. West Adelaide Hellas     30   7 12 11  25-36  33» → «13. West Adelaide Hellas     30   7 12 11  25-37  33»: a RSSSF dá o West Adelaide com 36 gols contra; os jogos (ogol), o ozfootball e a Wikipédia en dão 37 (AUS1-017)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 1)

- **2000/01:** O Carlton desistiu depois da rodada 8; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário ("all matches vs Carlton awarded 3-0 to opponents") e tira o Carlton da tabela; os jogos ficam como "awd"

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 6)

- **1979 · Newcastle KB United · South Melbourne:** [gm = 3, gv = 0, campo = (2, 1)] jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979)
- **1979 · South Melbourne · Sydney Olympic:** [gm = 0, gv = 3, campo = (1, 0)] jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979)
- **1979 · Heidelberg United · South Melbourne:** [gm = 3, gv = 0, campo = (2, 2)] jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979)
- **1987 · Heidelberg United · Footscray JUST:** [gm = 0, gv = 3, campo = (3, 0)] jogo dado ao Footscray JUST: o Heidelberg usou um jogador sem registro (Scott Fraser; ozfootball 1987; a matriz da Wikipédia en dá 0-3)
- **1987 · APIA Leichhardt · Melbourne Knights:** [gm = 3, gv = 0, campo = (1, 1)] jogo dado ao APIA: o Melbourne Croatia usou um jogador sem registro (Matthew Tomas; ozfootball 1987)
- **1985 · Marconi Stallions · APIA Leichhardt:** [wo_v, gm = None, gv = None, campo = (4, 0)] pontos dados ao APIA: o Marconi usou um jogador suspenso (Tony Henderson; ozfootball 1985); a tabela da RSSSF conta a vitória do APIA sem os gols

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 5)

- **1983 · 0000-00-00 · St George · APIA Leichhardt:** [data = 1983-09-30] o ogol não tem a data; a do ozfootball (rodada 20, 30/09/1983)
- **1981 · 1981-06-17 · Marconi Stallions · Newcastle KB United:** o ozfootball dá 17/05/1981; sem 3ª fonte, fica a do ogol
- **1981 · 1981-08-26 · Marconi Stallions · Blacktown City:** o ozfootball dá 16/08/1981; sem 3ª fonte, fica a do ogol
- **1982 · 1982-03-23 · Canberra City · Wollongong Wolves:** o ozfootball dá 28/03/1982; sem 3ª fonte, fica a do ogol
- **2021/22 · 2021-12-22 · Melbourne City · Western Sydney Wanderers:** [data = 2022-01-09] o ogol dá 22/12/2021 (data marcada antes do adiamento); a RSSSF e o transfermarkt dão 09/01/2022

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 10)

- **1977 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1977, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1978 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1978, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1979 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1979, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1980 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1980, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1981 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1981, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1982 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1982, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1983 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1983, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **2009/10 · North Queensland Thunder:** [clube = North Queensland Fury] o ogol põe o "North Queensland Thunder" na A-League de 2009/10; quem jogou foi o North Queensland Fury (2009-2011, tabela da RSSSF)
- **2010/11 · North Queensland Thunder:** [clube = North Queensland Fury] o ogol põe o "North Queensland Thunder" na A-League de 2010/11; quem jogou foi o North Queensland Fury (2009-2011, tabela da RSSSF)
- **1983 · Sydney FC:** [clube = Hakoah Sydney City East] o ogol põe o "Sydney FC" (de 2004) na NSL de 1983; a tabela da RSSSF tem o Sydney City (o Hakoah Sydney City East de hoje)

### Jogos da RSSSF corrigidos ou com divergência sem terceira fonte (com a prova) (`RSSSF_CORRIGE`, 1)

- **2018/19 · 2019-05-04 · Adelaide United · Melbourne City:** [data = 2019-05-05] a RSSSF dá 04/05/2019; o ogol e a Wikipédia en dão 05/05/2019

### Identidade dos clubes

Regras em `coleta/aus-1/clubes_aus.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga australiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês. Os da Nova
Zelândia entram com o país dele (NZL) e o mesmo nome que o agente da Oceania usa (Wellington Phoenix, Auckland FC).
Homônimo de clube de outro país leva a cidade: "Western United de Melbourne" (há o Western United das Ilhas Salomão;
plano 2.2), "Carlton de Melbourne" e "Western Suburbs de Sydney" (há o Carlton e o Western Suburbs da Nova Zelândia). As grafias curtas da RSSSF ("Sydney", "Newcastle", "Adelaide") dependem da época (POR_ANO).

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a compra da vaga e a refundação geram
outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos artigos dos clubes
na Wikipédia em inglês (data/coleta/aus-1/wikipedia/clubes/, consulta de 16/12/2026):
- troca de nome: Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne = South Melbourne Hellas =
  South Melbourne Lakers; Melbourne Knights = Melbourne Croatia = Melbourne CSC; Sydney United = Sydney Croatia = Sydney
  CSC; Sydney Olympic = UTS Olympic = Olympic Sharks; Marconi Stallions = Marconi Fairfield; Adelaide City = Adelaide
  Juventus (1977, o nome Adelaide City) = Adelaide City Force; West Adelaide = West Adelaide Hellas = Adelaide Sharks;
  Heidelberg United = Fitzroy United Alexander (o "Fitzroy" de 1977 a 1979); Wollongong Wolves = Wollongong City;
  Preston Lions = Preston Makedonia; Eastern Pride = Morwell Falcons = Gippsland Falcons; Brunswick
  Zebras = Brunswick Juventus = Melbourne Zebras; Parramatta FC = Parramatta Melita Eagles ("Melita"); Canberra City =
  Canberra Arrows; Brisbane Strikers = Brisbane United ("founded 1991 as Brisbane United"); Brisbane Roar = Queensland
  Roar; Melbourne City = Melbourne Heart; Newcastle Jets = Newcastle United (NSL de 2000/01 a 2003/04; "founded 1
  August 1999");
- separados: Newcastle KB United (1977-1983) ≠ Newcastle Rosebud United (o Adamstown Rosebuds "took over" a vaga em
  1984) ≠ Newcastle Breakers (1991-2000) ≠ Newcastle Jets; Football Kingz (1999-2004) ≠ New Zealand Knights (2005-2007,
  "replaced" o Kingz) ≠ Wellington Phoenix ≠ Auckland FC; Canberra City ≠ Canberra Cosmos (1995-2001); Parramatta FC ≠
  Parramatta Power (1999-2004); Wollongong Wolves ≠ Wollongong United (o "Wollongong Macedonia"); North Queensland Fury
  (2009-2011) ≠ North Queensland Thunder;
- o "Newcastle United" de 1984 fica com o Rosebud United (que tomou a vaga do KB United em 1984; os jogos das 7 primeiras
  rodadas, que o ozfootball dá ao KB United, também ficam com ele, com a observação; AUS1-025).
Decisões do Guilherme de 16/12/2026 (revisão AUS1):
- D-125 (AUS1-D2) B: o Brisbane Lions (o Queensland Lions, 1957, ainda em atividade, com a história da NSL) fica separado
  do Brisbane Roar (franquia nova da A-League, 2004, que o Lions dirigiu três anos e largou; D-29 a 2);
- D-126 (AUS1-D3) a e b, A: Newcastle Breakers ≠ Newcastle Jets (licença cassada e clube novo de Con Constantine em 2000)
  e Football Kingz ≠ New Zealand Knights (o Kingz foi desfeito e trocado por uma licença nova);
- D-126 c, A: o clube de Morwell da NSL (Morwell Falcons 1992/93-1994/95, Gippsland Falcons, Eastern Pride 2000/01) tem o
  nome de exibição "Eastern Pride", o último dele; o "Falcons 2000" é o clube refundado em 2001, que nunca jogou a NSL
  (Wikipédia en Falcons 2000 SC: "dissolved = 2001 as Eastern Pride"; refundação = outro clube, D-29 a 2).
```

## 8. O que não deu para coletar

- **Fora do pacote:** as ligas estaduais, as copas (NSL Cup, FFA Cup / Australia Cup), o Australian Championship, a W-League / A-League Women e os campeonatos de antes de 1977.
- **Edições sem jogos** (1): 1986.
- **Décadas com menos da metade dos gols com autor:** 1970s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Sem os jogos da fase regular de 1986, e 1987 só em parte. 1986: a tabela refeita com o ozfootball não fecha em 6 clubes, e falta um APIA Leichhardt x Canterbury-Marrickville. 1987: falta 1 gol pró do Marconi e 1 contra do Footscray, que a RSSSF, a Wikipédia e a tabela do ozfootball dão e os jogos não. A D-124 só aceita as que fecham. 161 jogos sem data, com "data entre ..." (D-228): 1994/95 129 (a página do ozfootball só dá os dias da rodada), 1999/00 3 e 2000/01 29 (rodada de vários dias da RSSSF). Fonte que resolveria: o arquivo da Football Australia ou os jornais (o Trove pede chave na API).
- Sem 3ª fonte: as datas do ogol de 1977 a 1982 que o ozfootball dá diferentes (AUS1-019), o mando de 6 jogos (AUS1-020) e o Morwell x South Melbourne de 1995/96, que a página dá antes da rodada 1. Os artigos de temporada dos clubes na Wikipédia en copiam o ozfootball e não servem. Fonte que resolveria: os jornais da época (Trove, com chave da API).
- Hora: de 2009/10 em diante, a do ogol na hora local do mandante (AUS1-013). Antes disso e onde o ogol não tem, só onde a ESPN bate com o ogol ou com o transfermarkt. Ficam sem hora 263 jogos da A-League: 2005/06 17, 2006/07 22, 2007/08 44, 2008/09 65, 2020/21 e 2021/22 26 cada (jogos fora de casa da covid) e alguns outros. A NSL não tem hora (nenhuma fonte).
- Autores dos gols: faltam 1977 a 1983, 1986 e 1987 (nenhuma fonte além do ozfootball, que não tem as listas nessas páginas ou não fecha). Faltam também os jogos em que a lista do ozfootball não soma o placar: 1997/98 90 gols, 2000/01 121, 1985 63 e outros poucos. Na A-League faltam 164 gols (2006/07 21, 2008/09 14...). Cartões e estádio só na A-League (ESPN); na NSL sem fonte. Fonte que resolveria: os jornais (Trove) para a NSL.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/aus-1.md`):

- AUS1-001 (alta) B classificação (D-02) — 1984 a 2025/26 (26 temporadas) e 2002/03: D-02 A (22/11): campeão e vice; depois a última fase de liga; depois os eliminados por fase alcançada e, na mesma fase, pelos pontos da campanha toda; números = soma de todos os jogos da edição (a usa-1, MLS, já faz assi
- AUS1-002 (alta) B classificação — 1994/95: Vitória 4, vitória nos pênaltis 2, derrota nos pênaltis 1. RSSSF (aushist, 1994/95): "Melbourne Knights 24 16 2 2 4 56 25 70; Adelaide City 24 16 1 3 4 41 20 69; Sydney United 24 15 3 2 4 34 19 68; Morwell Falcons 24 8 4
- AUS1-003 (media) C jogos (fase final) — 1997/98, 1998/99, 2000/01: As páginas da RSSSF têm a fase final inteira (aus98 9 jogos, aus99 9, aus01 9); o leitor marca os jogos como "fora" porque a seção "Topscorers Regular Season" vem antes da "Finals Series" (em 2000/01, depois do "Minor Se
- AUS1-004 (media) C datas — 1983, 1984, 1985, 1987, 1992/93, 1996/97, 1997/98, 1999/00: A RSSSF de 1996/97 e 1997/98 escreve a data "[11 Oct 96]" (dia, mês, ano de 2 dígitos), que o leitor não lê; o ozfootball dá as datas dos jogos de 1983 a 1993/94 e das rodadas de 1996/97 a 2000/01 (ex.: St George 2-1 API
- AUS1-005 (media) D artilheiros — 1988, 1991/92, 1992/93, 1993/94: Artilheiro da temporada (ozfootball "Top Goalscorers" e infobox da Wikipédia en): 1988 Frank Farina (Marconi) 17; 1991/92 Tim Bredbury (Sydney Olympic) e Kimon Taliadoros (South Melbourne) 15; 1992/93 Francis Awaritefe (
- AUS1-006 (media) B classificação — 1990/91: RSSSF aushist: "Wollongong Makedonia26     3        9      14       23-53   15" (o nome colado no número de jogos); ozfootball: 26 jogos 3-9-14 23-53 15 pts. | SUGESTÃO: 26, 3, 9, 14, 23, 53, 15; fonte: https://www.ozfoo
- AUS1-007 (media) B rebaixados — 1979, 1981, 1984, 1985, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94: RSSSF aushist: "Relegated: Blacktown" (1981), "Relegated: Blacktown and West Adelaide" (1989/90), "Relegated: Sunshine George Cross, Wollongong Makedonia and St. George" (1990/91); ozfootball (notas das tabelas): Sydney 
- AUS1-008 (baixa) B saídas sem nota — várias (1978 a 2024/25): ozfootball 1978: "Western Suburbs amalgamated with APIA Leichhardt"; Wikipédia en NSL: em 1987 "the league dumped 11 teams"; RSSSF aus99: "West Adelaide Sharks withdrew after the season"; Wikipédia en Newcastle Jets: os 
- AUS1-009 (baixa) B classificação (clube excluído) — 2000/01: RSSSF aus01: tabela sem o Carlton e, embaixo, "-.Carlton Blues 8 3 4 1 13- 9 13"; "all matches vs Carlton awarded 3-0 to opponents, also those already played". Regra comum RSA1-006 (pedidos-africa.md): o clube fica no fi
- AUS1-010 (baixa) B punições — 1992/93, 2000/01, 2006/07: Wikipédia en das temporadas (hth_): "Preston Makedonia deducted 4 points for crowd disturbances"; "Eastern Pride were stripped of all their points following a breach of regulations" (também na RSSSF aus01); "Sydney FC we
- AUS1-011 (media) C datas — 2010/11, 2013/14, 2018/19, 2021/22, 2023/24: transfermarkt (gesamtspielplan, fonte nova) e as fontes da coleta; lista em revisao/AUS1/datas_rsssf_tm.txt e comparar_tm.txt. Herdado de THA1-009 / MAS1-007. | SUGESTÃO: as 9 datas das duas fontes que concordam; regra: 
- AUS1-012 (media) C jogos decididos fora de campo — 1979, 1987: ozfootball: "Match awarded to Newcastle KB United 3-0 / Sydney Olympic 3-0 / Heidelberg United 3-0 as South Melbourne fielded an ineligible player (Tony Turner)" (de campo 2-1, 1-0 e 2-2); 1987: "Match awarded to Footscr
- AUS1-013 (baixa) C hora — 1977 a 2025/26 (jogos do ogol): ogol (os JSON da coleta: Brisbane Roar x Melbourne Victory 07/10/2016 "05:50" = 19:50 AEST). | SUGESTÃO: converter para a hora local (AEST/AEDT, AWST em Perth, NZ nos clubes da Nova Zelândia) ou deixar vazia; fonte: http
- AUS1-014 (baixa) A edições (pontos) — 1979: ozfootball e Wikipédia en: "1 bonus point for a win of 4 or more goals" (1979). | SUGESTÃO: pontos_vitoria 2, a regra na observação e o bônus em ajuste_pontos (Marconi +4, Heidelberg +1...); fonte: https://www.ozfootball
- AUS1-015 (baixa) A observação (Premier) — 1984, 1985, 1986, 1989/90, 1990/91, 1998/99, 2000/01: ozfootball (notas das tabelas): "Marconi were crowned 1989/90 National Soccer League Premiers", "Melbourne Croatia were crowned 1990/91 ... Premiers", "South Melbourne were crowned 1984 ... Southern Division Premiers", "
- AUS1-016 (baixa) A formato / fase pós-temporada — 1978, 1979, 1980, 1982, 1987: Wikipédia en (National Soccer League): "In 1978, 1979 (two-legged Grand Final), 1980 and 1982 a finals series was conducted but the winner of the Grand Final did not determine who won the title"; "the league also dispens
- AUS1-017 (baixa) B classificação — 1983: ozfootball (tabela de 1983): APIA 43-36 e West Adelaide 25-37; a Wikipédia en também (43-36 e 25-37): três contra um. | SUGESTÃO: 43 e 37; fonte: https://www.ozfootball.net/ark/NSL/1983/1983NSLTable.html ; mexer em: cole
- AUS1-018 (media) C cobertura (fonte nova) — 1984 a 1993/94; fases finais de 1986, 1989/90, 1990/91: ozfootball.net (Punshon e Stock, fonte "National Soccer League Season Guide"), uma página por temporada com TODOS os jogos: 2.259 da fase regular de 1984 a 1993/94 (data, estádio, árbitro, público, escalações e autores) 
- AUS1-019 (baixa) C datas (sem 3ª fonte) — 1977, 1979, 1981, 1982: ozfootball (Results de 1977, 1979, 1981, 1982). O infobox da Wikipédia en de 1977 fica com o ozfootball em 2 jogos e com o ogol em outros 2: não dá para decidir. | SUGESTÃO: não mudar até uma 3ª fonte (Trove, jornais do 
- AUS1-020 (baixa) C mando (fase final, sem 3ª fonte) — 1984, 1985, 1989, 1992/93: ozfootball dá o outro mando nos 5 (Melbourne Croatia 2-1 Heidelberg em 10/10/1984; Melbourne Croatia 1-2 Preston em 21/08/1985; Melbourne Croatia 2-3 Sydney Olympic em 30/07/1989; Adelaide City 0-1 West Adelaide em 25/04
- AUS1-021 (media) E identidade — 1977 a 1988 (NSL) e 2005/06 em diante: Wikipédia en Brisbane Roar: "founded 1957 as Hollandia-Inala"; "Lions FC entered the A-League as Queensland Roar as a foundation member"; "Queensland Lions ... withdrew their senior men's team from local competition to e
- AUS1-022 (baixa) E identidade — 1991/92 a 1999/00 e 2000/01 em diante: RSSSF aus01: "Newcastle Breakers were renamed Newcastle United"; Wikipédia en Newcastle Jets: "formed in 2000 by Con Constantine from the remnants of the Newcastle Breakers. The Breakers were dissolved when Soccer Austra
- AUS1-023 (baixa) E identidade — 1999/00 a 2003/04 e 2005/06 a 2006/07: Wikipédia en New Zealand Knights: "formed from the Football Kingz Football Club in 2004", "founded 2004 (from disestablished Football Kingz FC)"; Football Kingz: "dissolved 2004 (replaced by New Zealand Knights FC)". | S
- AUS1-024 (baixa) E nome de exibição — 1992/93 a 2000/01: Wikipédia en Falcons 2000 SC: "dissolved = 2001 as Eastern Pride"; "The club was re-established in 2001 as Falcons 2000 and rejoined the Tier 9 Latrobe Valley Soccer League". Pela D-29 a (2), refundação é outro clube; a 
- AUS1-025 (baixa) E identidade (troca no meio da temporada) — 1984: ozfootball 1984: "Adamstown Rosebud took over the running of Newcastle KB United and became Newcastle Rosebud United after round seven"; Wikipédia en KB United: jogou "from 1978 until early in the 1984 season". | SUGESTÃ
- AUS1-029 (baixa) C jogos decididos fora de campo (só uma fonte) — 2021/22: Só a RSSSF (aus2022) diz "awarded"; ogol e transfermarkt dão o placar de campo e nenhum outro registro achado fala de W.O. (o vencedor é o mesmo; mudam só os gols). | SUGESTÃO: confirmar com uma 3ª fonte (aleagues.com.au
- AUS1-031 (media) C mando (RSSSF) — 1998/99, 2000/01, 2001/02: ozfootball (páginas das rodadas, fonte nova) dá o outro mando, com o mesmo placar, nos 10 de 1998/99 e 2000/01 (ex.: Round 12 de 1998/99 "Brisbane Strikers 0-1 South Melbourne", "Wollongong Wolves 1-2 Newcastle Breakers"
- AUS1-032 (media) C datas (cabeçalho de vários dias) — 2000/01 (e 1996/97, 1998/99, 1999/00, 2001/02): RSSSF aus01 e aus99 (o próprio cabeçalho já diz que a data é "14 ou 15"); ozfootball, páginas das rodadas, com a data de cada jogo ("Played (15/10/2000)"). | SUGESTÃO: data do ozfootball quando ela cai dentro dos dias do

## 10. Arquivos e comandos

Código em `coleta/aus-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_espn.py` | Baixa o placar diário da ESPN (liga aus.1, a A-League, 2005/06 em diante) para data/coleta/aus-1/espn/aus1_<ini>.json |
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga australiana no ogol ("liga-australiana") para |
| `baixar_ozfootball.py` | Baixa as páginas da NSL no ozfootball.net (arquivo de John Punshon e Greg Stock) para data/coleta/aus-1/ozfootball/. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga australiana para data/coleta/aus-1/rsssf/: a lista de campeões (auschamp.html) e |
| `baixar_tm.py` | Baixa as rodadas ("spieltag") da A-League no transfermarkt (AUS1) e grava, de cada jogo, a data, a hora, o placar, |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/aus-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada temporada da liga australiana. |
| `clubes_aus.py` | Identidade dos clubes da liga australiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga australiana, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga australiana, já com o nome de exibição dos clubes (clubes_aus.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Australiano (aus-1) em data/coleta/aus-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga australiana (data/coleta/aus-1/rsssf/ausNN.html e ausNNNN.html, uma por temporada; a |
| `ozfootball.py` | Lê as páginas da NSL no ozfootball.net (data/coleta/aus-1/ozfootball/; baixar_ozfootball.py). Fonte aceita pelo |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/aus-1.md) a partir do pacote e de data/coleta/aus-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/aus-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-aus-1/`.
- Pacote: `data/coleta/aus-1/pacote/`; relatório: `docs/coleta/aus-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/aus-1/baixar_espn.py
python coleta/aus-1/baixar_ogol.py
python coleta/aus-1/baixar_ozfootball.py
python coleta/aus-1/baixar_rsssf.py
python coleta/aus-1/baixar_tm.py
python coleta/aus-1/baixar_wikipedia.py
python coleta/aus-1/importar.py
python coleta/aus-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py aus-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

