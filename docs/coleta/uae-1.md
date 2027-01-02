# Campeonato dos Emirados Árabes Unidos (1ª divisão) — coleta de dados

Gerado por `python coleta/uae-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/uae-1/pacote/`.

**Edições:** 53, de 1973/74 a 2025/26 (escopo aprovado pelo Guilherme em 25/11/2026): UAE Football League até 2007/08 e
UAE Pro League depois. O título de 1973/74 (Al-Oroba, hoje Sharjah) era "experimental" e foi declarado oficial pela
federação em 2001. 1990/91 (Guerra do Golfo) e 2019/20 (covid) sem campeão. Os torneios regionais de antes de 1973
ficam de fora. Campeão e vice: a lista da Wikipédia em inglês ("UAE Pro League"), igual à da RSSSF (`uaechamp.html`) nas
53 temporadas; em 2003/04 o vice é o Shabab Al-Ahli, 2º do grupo do título (D-309, 02/01/2027; a lista dá o Al-Shabab). Títulos: Al-Ain 15, Shabab Al-Ahli 9, Al-Wasl 8, Sharjah 6, Al-Wahda 4, Al-Nasr 3, Al-Shabab 3, Al-Jazira 3.

**Fora do pacote:** a Copa do Presidente, a Copa da Liga, a Supercopa, a 2ª divisão, a repescagem e a "Super League" de
1995/96 (torneio dos 6 primeiros depois da liga, ganho pelo Al-Nasr; o campeão oficial é o Sharjah, 1º da liga).

**Fontes:** RSSSF (`data/coleta/uae-1/rsssf/`, pasta `tablesu/` do site: tabelas de vários anos de 1973/74 a 1996/97,
a tabela de confrontos de 1993/94 e os jogos de 1996/97 a 2024/25 (1996/97: as 18 rodadas da 1ª fase, sem o dia, e as 10
da 2ª, que fecham as duas tabelas; RC5-605), com autores dos gols até 2005/06); ogol (competição
"liga-emiradense", jogos de 2006/07 a 2025/26: `data/coleta/uae-1/ogol/` e `data/cache/ogol-uae-1/`, para os escudos);
Wikipédia em inglês (campeões e vices; identidade dos clubes); site oficial da liga (uaeproleague.ae, 2008/09 em diante:
`data/coleta/uae-1/uaepl/` e `data/cache/uaepl-uae-1/`, `baixar_uaepl.py`): estádio dos jogos de 2020/21 em diante (até
2019/20 o site repete em todos os jogos o estádio de hoje de cada clube, como o Hazza bin Zayed, inaugurado em 2014, para
o Al-Ain de 2008/09: fica sem), gols com autor e cartões de
2018/19 em diante (a linha do tempo de cada jogo; antes as páginas vêm vazias) e conferência de placares, mandos e datas;
transfermarkt (datas, `data/coleta/uae-1/transfermarkt/<ano>.json`, e as rodadas, `gols_<ano>.json` e `baixar_tm_gols.py`:
autores dos gols de 2010/11 a 2017/18; o transfermarkt não tem a liga antes de 2010/11). A ESPN não tem a liga; o FBref
e o worldfootball bloqueiam o download (403), e o Kooora novo não tem os anos antigos.

**Clubes:** 23. Nome árabe com hífen, na grafia do ogol; homônimos com a cidade (Al-Wahda de Abu Dhabi, Al-Nasr de
Dubai, Al-Shabab de Dubai, Al-Arabi de Umm Al Quwain, Al-Urooba de Fujairah). Identidade (decisão do Guilherme, 25/11):
o Shabab Al-Ahli continua o Al-Ahli de Dubai (fusão de 2017 com o Al-Shabab e o Dubai CSC, que ficam separados); Sharjah
= Al-Oroba; Emirates Club = Oman Club (Ras Al Khaimah, 1969); Khor Fakkan = Al-Khaleej (1981); o Al-Shaab fica separado.
Regras em `coleta/uae-1/clubes_uae.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação. Jogos: da
RSSSF até 2005/06 e do ogol de 2006/07 em diante; onde os dois discordam, fica o placar que fecha a tabela da RSSSF (e o
`awd` da RSSSF vale sobre o ogol); mando corrigido onde o ogol põe o mesmo clube em casa nos dois turnos e o site oficial
dá o outro (`OGOL_MANDO`: 1 jogo em 2008/09 e 5 em 2009/10; a RSSSF confirma 5); data do ogol trocada pela do site
oficial quando a RSSSF dá a mesma (26 jogos de 2008/09). Rodada com intervalo de datas na RSSSF ("[Sep 11-15]",
"[Dec 5,6]"; 1997/98 e 1999/00): jogo sem data, com "data entre ... (a página dá só o intervalo)" (D-228, 25/12/2026). Classificação: a tabela da RSSSF, com o campeão e o vice oficiais em cima (1997/98: a
2ª fase e depois a 1ª; 2003/04: o grupo final e os playoffs de classificação). Pontos por vitória tirados da tabela: 2 até
1994/95 (a tabela de 1987/88 fecha com 3) e 3 de 1995/96 em diante; bônus e punições em `ajuste_pontos`. Desempate do título
(fase "Desempate do título", fora da tabela) em 1989/90, 1993/94 e 2005/06. Rebaixado (RC5-601, 02/01/2027): a linha "Relegated" da tabela da RSSSF
(a "Relegation Playoff" não conta), o perdedor da repescagem e quem ficou na 2ª divisão pela 2ª fase de 1996/97
(`explicacoes.REBAIXADO`); sem a marca quem ganhou a repescagem (`explicacoes.NAO_REBAIXADO`), com a prova na observação.
Autores: as grafias do mesmo jogador que só diferem por acento, hífen, espaço, apóstrofo ou maiúscula ficam juntas no mesmo
clube e temporada e em temporadas seguidas no mesmo clube (D-313).
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, conferida com a ficha da temporada na
Wikipédia en (2008/09 em diante; a diferença vai para a observação da edição); em 2011/12, 2016/17, 2020/21, 2022/23 e 2025/26, o do site oficial da liga
(notícia "Golden Boot Legends"), que confere com a Wikipédia en (D-75, `ARTILHEIRO_OFICIAL`). 1998/99: a tabela da RSSSF dá 58 gols
contra ao Sharjah e não soma (657 pró, 655 contra); a classificação fica com os 60 dos jogos (`TABELA_RSSSF`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (só nas temporadas com a fase de liga completa); os
placares do ogol contra os da RSSSF e os do site oficial (2008/09 em diante); o campeão e o vice em duas fontes. Gols com
autor do site oficial só nos jogos em que a linha do tempo soma o placar (o lado pelo ícone do gol; o gol contra pelo clube
do jogador); cartões só nos jogos em que todos têm o clube (lista de jogadores e substituições da página, ou o clube do
jogador na temporada). O site não marca o gol de pênalti nem dá o público: de 2018/19 em diante (autores do site) nenhum
gol é de pênalti, o pênalti conta como gol normal. Gols com autor do transfermarkt só nos jogos
em que somam o placar, lado a lado (o lado pelo placar depois de cada gol); os cartões do transfermarkt ficam fora (só
tem os vermelhos).

**Edições sem jogos:** 20 (1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96).

**Resumo:** 4701 jogos, 11693 gols com autor, 5209 cartões, 1092 jogos com estádio; sem público (nenhuma fonte acessível o tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1973/74 | 3 | 3 | 5 | 0 | RSSSF | Sharjah | Shabab Al-Ahli |
| 1974/75 | 6 | 0 | 0 | 0 | nenhuma | Shabab Al-Ahli | Sharjah |
| 1975/76 |  | 0 | 0 | 0 | nenhuma | Shabab Al-Ahli | Al-Ain |
| 1976/77 |  | 0 | 0 | 0 | nenhuma | Al-Ain | Sharjah |
| 1977/78 |  | 0 | 0 | 0 | nenhuma | Al-Nasr de Dubai | Al-Ain |
| 1978/79 |  | 0 | 0 | 0 | nenhuma | Al-Nasr de Dubai | Sharjah |
| 1979/80 |  | 0 | 0 | 0 | nenhuma | Shabab Al-Ahli | Al-Shaab |
| 1980/81 |  | 0 | 0 | 0 | nenhuma | Al-Ain | Al-Nasr de Dubai |
| 1981/82 |  | 0 | 0 | 0 | nenhuma | Al-Wasl | Al-Ain |
| 1982/83 |  | 0 | 0 | 0 | nenhuma | Al-Wasl | Sharjah |
| 1983/84 | 9 | 0 | 0 | 0 | nenhuma | Al-Ain | Al-Wasl |
| 1984/85 |  | 0 | 0 | 0 | nenhuma | Al-Wasl | Al-Shaab |
| 1985/86 | 10 | 0 | 0 | 0 | nenhuma | Al-Nasr de Dubai | Al-Wasl |
| 1986/87 |  | 0 | 0 | 0 | nenhuma | Sharjah | Al-Wasl |
| 1987/88 | 12 | 0 | 0 | 0 | nenhuma | Al-Wasl | Sharjah |
| 1988/89 | 12 | 0 | 0 | 0 | nenhuma | Sharjah | Al-Wasl |
| 1989/90 | 14 | 1 | 3 | 0 | nenhuma | Al-Shabab de Dubai | Al-Wasl |
| 1990/91 |  | 0 | 0 | 0 | nenhuma | — | — |
| 1991/92 | 16 | 0 | 0 | 0 | nenhuma | Al-Wasl | Sharjah |
| 1992/93 | 12 | 0 | 0 | 0 | nenhuma | Al-Ain | Al-Wasl |
| 1993/94 | 10 | 91 | 235 | 0 | RSSSF (tabela de confrontos) | Sharjah | Al-Ain |
| 1994/95 | 10 | 0 | 0 | 0 | nenhuma | Al-Shabab de Dubai | Al-Ain |
| 1995/96 | 10 | 0 | 0 | 0 | nenhuma | Sharjah | Al-Wasl |
| 1996/97 | 10 | 120 | 290 | 0 | RSSSF | Al-Wasl | Al-Nasr de Dubai |
| 1997/98 | 10 | 146 | 388 | 0 | RSSSF | Al-Ain | Sharjah |
| 1998/99 | 12 | 198 | 657 | 592 | RSSSF | Al-Wahda de Abu Dhabi | Al-Ain |
| 1999/00 | 12 | 132 | 403 | 329 | RSSSF | Al-Ain | Al-Nasr de Dubai |
| 2000/01 | 12 | 132 | 436 | 430 | RSSSF | Al-Wahda de Abu Dhabi | Shabab Al-Ahli |
| 2001/02 | 12 | 132 | 466 | 466 | RSSSF | Al-Ain | Al-Jazira |
| 2002/03 | 12 | 132 | 428 | 415 | RSSSF | Al-Ain | Al-Wahda de Abu Dhabi |
| 2003/04 | 12 | 80 | 261 | 257 | RSSSF | Al-Ain | Shabab Al-Ahli |
| 2004/05 | 14 | 160 | 542 | 525 | RSSSF | Al-Wahda de Abu Dhabi | Al-Ain |
| 2005/06 | 12 | 133 | 472 | 144 | RSSSF | Shabab Al-Ahli | Al-Wahda de Abu Dhabi |
| 2006/07 | 12 | 132 | 411 | 0 | ogol | Al-Wasl | Al-Wahda de Abu Dhabi |
| 2007/08 | 12 | 132 | 462 | 0 | ogol | Al-Shabab de Dubai | Al-Jazira |
| 2008/09 | 12 | 132 | 428 | 0 | ogol | Shabab Al-Ahli | Al-Jazira |
| 2009/10 | 12 | 132 | 499 | 0 | ogol | Al-Wahda de Abu Dhabi | Al-Jazira |
| 2010/11 | 12 | 132 | 445 | 445 | ogol | Al-Jazira | Baniyas |
| 2011/12 | 12 | 132 | 449 | 431 | ogol | Al-Ain | Al-Nasr de Dubai |
| 2012/13 | 14 | 182 | 634 | 628 | ogol | Al-Ain | Shabab Al-Ahli |
| 2013/14 | 14 | 182 | 571 | 564 | ogol | Shabab Al-Ahli | Al-Wahda de Abu Dhabi |
| 2014/15 | 14 | 182 | 562 | 562 | ogol | Al-Ain | Al-Jazira |
| 2015/16 | 14 | 182 | 573 | 568 | ogol | Shabab Al-Ahli | Al-Ain |
| 2016/17 | 14 | 182 | 571 | 571 | ogol | Al-Jazira | Al-Wasl |
| 2017/18 | 12 | 132 | 394 | 394 | ogol | Al-Ain | Al-Wahda de Abu Dhabi |
| 2018/19 | 14 | 182 | 644 | 644 | ogol | Sharjah | Shabab Al-Ahli |
| 2019/20 | 14 | 133 | 385 | 385 | ogol | — | — |
| 2020/21 | 14 | 182 | 567 | 564 | ogol | Al-Jazira | Baniyas |
| 2021/22 | 14 | 182 | 519 | 516 | ogol | Al-Ain | Sharjah |
| 2022/23 | 14 | 182 | 551 | 548 | ogol | Shabab Al-Ahli | Al-Ain |
| 2023/24 | 14 | 182 | 623 | 620 | ogol | Al-Wasl | Shabab Al-Ahli |
| 2024/25 | 14 | 182 | 582 | 582 | ogol | Shabab Al-Ahli | Sharjah |
| 2025/26 | 14 | 182 | 513 | 513 | ogol | Al-Ain | Shabab Al-Ahli |

## Conferência e observações, edição a edição

### 1973/74

- Formato: pontos corridos, 3 clubes.
- Jogos: RSSSF.

### 1974/75

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1975/76

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1976/77

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1977/78

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1978/79

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1979/80

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1980/81

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1981/82

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1982/83

- Formato: pontos corridos (sem jogos; a RSSSF só dá os 2 primeiros da tabela).
- Jogos: nenhuma.

### 1983/84

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1984/85

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1985/86

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1986/87

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1987/88

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1988/89

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF tem só 2 jogo(s) da liga: ficam de fora.

### 1989/90

- Formato: pontos corridos, 14 clubes (jogos incompletos); desempate do título.
- Jogos: nenhuma.

### 1990/91

- Formato: só campeão e vice.
- Jogos: nenhuma.

### 1991/92

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992/93

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1993/94

- Formato: pontos corridos, 10 clubes; desempate do título.
- Jogos: RSSSF (tabela de confrontos).

### 1994/95

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1995/96

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a "Super League" dos 6 primeiros, disputada depois da liga e ganha pelo Al-Nasr, é outro torneio: o campeão oficial de 1995/96 é o Sharjah, 1º da liga (lista oficial).

### 1996/97

- Formato: duas fases de pontos corridos (10 clubes e depois 6, com bônus).
- Jogos: RSSSF.
- duas fases: a 1ª com 10 clubes; os 6 primeiros foram à 2ª (o Al-Wahda com 3 pontos de bônus, no ajuste_pontos); os 4 últimos foram à 2ª fase da 2ª divisão (fora da edição). Ordem (D-02/D-74, bloco de 30/12/2026): a tabela da 2ª fase e depois os 4 últimos da 1ª.
- Al-Wahda de Abu Dhabi: +3 ponto(s) na tabela da RSSSF (bônus da 1ª fase).

### 1997/98

- Formato: duas fases de pontos corridos (10 clubes e depois 8, com bônus).
- Jogos: RSSSF.
- duas fases: a 1ª com 10 clubes; os 8 primeiros foram à 2ª com bônus de 3, 2 e 1 ponto aos três primeiros da 1ª fase (o bônus está no ajuste_pontos).
- Al-Ain: +1 ponto(s) na tabela da RSSSF (bônus da 1ª fase).
- Sharjah: +2 ponto(s) na tabela da RSSSF (bônus da 1ª fase).
- Al-Wahda de Abu Dhabi: +3 ponto(s) na tabela da RSSSF (bônus da 1ª fase).

### 1998/99

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 1999/00

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Al-Ain: +1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Al-Nasr de Dubai: +4 ponto(s) na tabela da RSSSF (punição ou bônus).
- Al-Wahda de Abu Dhabi: +3 ponto(s) na tabela da RSSSF (punição ou bônus).
- Al-Wasl: +2 ponto(s) na tabela da RSSSF (punição ou bônus).

### 2000/01

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Ittihad Kalba: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Artilheiro: Mohamed Salem Al-Enazi (Al-Wahda de Abu Dhabi), 22.

### 2001/02

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Mohammed Al-Anazi (Al-Wahda de Abu Dhabi), 22.

### 2002/03

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Cristián Montecinos (Dubai CSC), 17.

### 2003/04

- Formato: dois grupos de 6, grupo final de 4 e playoffs de classificação.
- Jogos: RSSSF.
- fase de grupos (2 grupos de 6), grupo final dos 2 primeiros de cada grupo e playoffs de ida e volta pelo 5º, 7º, 9º e 11º lugares; sem rebaixamento.
- vice: Shabab Al-Ahli (D-309, 02/01/2027), 2º da tabela do grupo do título na RSSSF (uae04: 13 pontos contra 7 do Al-Shabab; D-74) e um dos dois clubes da vaga na Liga dos Campeões da AFC de 2005 na Wikipédia en (2003–04 UAE Football League), com o Al-Ain; a lista de campeões da Wikipédia en dá o Al-Shabab.
- artilheiro fora do pacote (D-324: sem duas fontes que confirmem o jogador e o número): a soma dos gols com autor dá 13 a Farhad Majidi; a Wikipédia en (Top scorers by season) dá Ali Karimi 14.

### 2004/05

- Formato: pontos corridos, 14 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem 160 dos 182 jogos da fase de liga.
- artilheiro fora do pacote (D-324: sem duas fontes que confirmem o jogador e o número): a soma dos gols com autor dá 17 a Darko Metrovic (a temporada não tem todos os jogos); a Wikipédia en (Top scorers by season) dá Valdir 23 e Anderson Barbosa 23.

### 2005/06

- Formato: pontos corridos, 12 clubes; desempate do título.
- Jogos: RSSSF.

### 2006/07

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2007/08

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Hatta x Al-Dhafra: placar da RSSSF (o ogol dá 2-1).
- RSSSF: 132 placares iguais, 0 diferentes.

### 2008/09

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Al-Wahda de Abu Dhabi x Al-Jazira: mando corrigido (o ogol dá Al-Jazira 1-1 Al-Wahda de Abu Dhabi em 2008-09-19).
- Al-Shabab de Dubai x Al-Wasl: placar da RSSSF (o ogol dá 3-2).
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 92, a 1 dia em 11 e a 2 ou 3 dias em 3 (o pacote fica com as suas); 26 data(s) do ogol trocadas pela do site, igual à da RSSSF.
- site oficial: 129 placares iguais, 3 diferentes.
- RSSSF: 131 placares iguais, 0 diferentes.
- Diferenças: 2008-12-05 Al-Shabab de Dubai 2-1 Al-Wahda de Abu Dhabi (site oficial 1-2; fica o placar do ogol e da RSSSF (2-1), com que a tabela da RSSSF fecha); 2009-02-22 Al-Nasr de Dubai 1-3 Al-Shaab (site oficial 3-1; fica o placar do ogol e da RSSSF (1-3), com que a tabela da RSSSF fecha); 2009-03-03 Sharjah 2-3 Al-Nasr de Dubai (site oficial 3-2; fica o placar do ogol e da RSSSF (2-3), com que a tabela da RSSSF fecha); 2009-04-12 Shabab Al-Ahli 3-2 Al-Wasl: data do site oficial 2009-03-14; 2009-04-12 Al-Shaab 0-0 Al-Jazira: data do site oficial 2009-03-14; 2009-04-12 Sharjah 1-2 Al-Wahda de Abu Dhabi: data do site oficial 2009-03-15.

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Ajman x Al-Dhafra: mando corrigido (o ogol dá Al-Dhafra 1-4 Ajman).
- Al-Shabab de Dubai x Al-Jazira: mando corrigido (o ogol dá Al-Jazira 2-1 Al-Shabab de Dubai).
- Sharjah x Emirates Club: mando corrigido (o ogol dá Emirates Club 1-1 Sharjah).
- Al-Nasr de Dubai x Al-Ain: mando corrigido (o ogol dá Al-Ain 2-0 Al-Nasr de Dubai).
- Baniyas x Al-Wasl: mando corrigido (o ogol dá Al-Wasl 1-2 Baniyas).
- Emirates Club x Al-Wasl: placar da RSSSF (o ogol dá 4-0).
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 120, a 1 dia em 8 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: 128 placares iguais, 4 diferentes.
- RSSSF: 130 placares iguais, 2 diferentes.
- Diferenças: 2009-09-25 Al-Jazira 2-1 Al-Shabab de Dubai (site oficial: mando trocado; o site troca os mandos dos dois jogos (ver OGOL_MANDO)); 2009-09-28 Shabab Al-Ahli 1-3 Al-Wahda de Abu Dhabi (site oficial: mando trocado; mando trocado no site e na RSSSF (Al-Wahda 3-1 em 28/09/2009, Shabab Al-Ahli 1-2 em 03/02/2010); fica o do ogol e da matriz da Wikipédia en; a tabela é a mesma); 2010-01-28 Al-Shabab de Dubai 1-2 Al-Jazira (site oficial: mando trocado; o site troca os mandos dos dois jogos (ver OGOL_MANDO)); 2010-02-03 Al-Wahda de Abu Dhabi 2-1 Shabab Al-Ahli (site oficial: mando trocado; mando trocado no site e na RSSSF (ver o jogo do 1º turno)); 2009-09-28 Shabab Al-Ahli 1-3 Al-Wahda de Abu Dhabi (RSSSF 1-2); 2010-02-03 Al-Wahda de Abu Dhabi 2-1 Shabab Al-Ahli (RSSSF 3-1).

### 2010/11

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 132, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 132 jogos.
- site oficial: 132 placares iguais, 0 diferentes.
- Artilheiro: André Senghor (Baniyas), 18.

### 2011/12

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 131, a 1 dia em 0 e a 2 ou 3 dias em 1 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 127 jogos; 2 sem o jogo ou com outro placar; 3 em que os gols não somam o placar.
- artilheiro: Asamoah Gyan, 22 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (431 de 449) dá 19 a Asamoah Gyan; o transfermarkt dá 21.
- site oficial: 132 placares iguais, 0 diferentes.
- Diferenças: 2012-01-14 Al-Ain 4-1 Ajman: data do site oficial 2012-05-26 (o ogol e o site põem o Al-Ain em casa nos dois turnos (4-1 na 11ª rodada, 4-0 na 22ª; o site dá a data de 26/05/2012 aos dois); a matriz da Wikipédia en dá Ajman 1-4 Al-Ain; sem segunda fonte do mando, fica o do ogol).
- Artilheiro: Asamoah Gyan (Al-Ain), 22.

### 2012/13

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 180 jogos; 1 em que os gols não somam o placar.
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 181 placares iguais, 0 diferentes.
- Artilheiro: Asamoah Gyan (Al-Ain), 31.

### 2013/14

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 179 jogos; 1 sem o jogo ou com outro placar; 1 em que os gols não somam o placar.
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 181 placares iguais, 0 diferentes.
- Artilheiro: Asamoah Gyan (Al-Ain), 29.

### 2014/15

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 182 jogos.
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Mirko Vučinić (Al-Jazira), 25.

### 2015/16

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 181 jogos; 1 em que os gols não somam o placar.
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Sebastián Tagliabúe (Al-Wahda de Abu Dhabi), 25.

### 2016/17

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 3 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 180, a 1 dia em 2 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 182 jogos.
- artilheiro: Ali Mabkhout, 33 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (571 de 571) dá 31 a Ali Mabkhout; o transfermarkt dá 31, como a soma (os autores de 2016/17 são os do transfermarkt).
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Ali Mabkhout (Al-Jazira), 33.

### 2017/18

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 132, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- transfermarkt (rodadas): autores dos gols em 132 jogos.
- site oficial: 132 placares iguais, 0 diferentes.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Marcus Berg (Al-Ain), 25.

### 2018/19

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: linha do tempo em 182 jogos; gols com autor em 182 (onde a soma fecha com o placar) e cartões em 138 (onde todos têm o clube).
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: S. Tagliabúe (Al-Wahda de Abu Dhabi), 27.

### 2019/20

- Formato: pontos corridos, 14 clubes (jogos incompletos).
- Jogos: ogol.
- temporada abandonada pela covid (lista oficial: cancelada); jogos e tabela até a parada, sem campeão.
- 0 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 132, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: linha do tempo em 133 jogos; gols com autor em 133 (onde a soma fecha com o placar) e cartões em 118 (onde todos têm o clube).
- site oficial: 133 placares iguais, 0 diferentes.
- RSSSF: 133 placares iguais, 0 diferentes.
- Artilheiro: Laba Kodjo (Al-Ain), 19.

### 2020/21

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 173 (onde todos têm o clube).
- artilheiro: Ali Mabkhout, 25 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (564 de 567) dá 24 a Ali Mabkhout; o transfermarkt também dá 25.
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Ali Mabkhout (Al-Jazira), 25.

### 2021/22

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 173 (onde todos têm o clube).
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 181 placares iguais, 0 diferentes.
- Artilheiro: Laba Kodjo (Al-Ain), 26.

### 2022/23

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 172 (onde todos têm o clube).
- artilheiro: Laba Kodjo, 28 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (548 de 551) dá 27 a Ali Mabkhout e Laba Kodjo; o transfermarkt também dá 28 a ele e 27 ao Ali Mabkhout.
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 181 placares iguais, 0 diferentes.
- Artilheiro: Laba Kodjo (Al-Ain), 28.

### 2023/24

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 28 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 154, a 1 dia em 19 e a 2 ou 3 dias em 9 (o pacote fica com as suas).
- site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 173 (onde todos têm o clube).
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Diferenças: 2023-09-22 Al-Wahda de Abu Dhabi 1-0 Hatta: data do site oficial 2023-09-24; 2023-09-22 Al-Wasl 3-2 Baniyas: data do site oficial 2023-09-24; 2023-09-28 Al-Jazira 3-1 Al-Bataeh: data do site oficial 2023-09-30; 2023-09-28 Khor Fakkan 3-3 Al-Wasl: data do site oficial 2023-09-30; 2023-10-06 Emirates Club 1-3 Sharjah: data do site oficial 2023-10-08; 2023-10-06 Al-Nasr de Dubai 1-0 Al-Ain: data do site oficial 2023-10-08; 2024-02-16 Al-Wahda de Abu Dhabi 1-1 Sharjah: data do site oficial 2024-02-13; 2024-02-16 Ittihad Kalba 1-1 Khor Fakkan: data do site oficial 2024-02-13; 2024-02-16 Al-Wasl 1-0 Al-Nasr de Dubai: data do site oficial 2024-02-13.
- Artilheiro: Omar Khribin (Al-Wahda de Abu Dhabi), 18.

### 2024/25

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 4 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 178, a 1 dia em 4 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: linha do tempo em 182 jogos; gols com autor em 182 (onde a soma fecha com o placar) e cartões em 175 (onde todos têm o clube).
- site oficial: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Laba Kodjo (Al-Ain), 20.

### 2025/26

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas).
- site oficial: linha do tempo em 182 jogos; gols com autor em 182 (onde a soma fecha com o placar) e cartões em 171 (onde todos têm o clube).
- artilheiro: Laba Kodjo, 25 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (513 de 513) dá 25 a Laba Kodjo; o transfermarkt dá 23.
- site oficial: 182 placares iguais, 0 diferentes.
- Artilheiro: Laba Kodjo (Al-Ain), 25.
