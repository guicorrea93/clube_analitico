# Campeonato dos Emirados Árabes Unidos (1ª divisão) — coleta de dados

Gerado por `python coleta/uae-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/uae-1/pacote/`.

**Edições:** 53, de 1973/74 a 2025/26 (escopo aprovado pelo Guilherme em 25/11/2026): UAE Football League até 2007/08 e
UAE Pro League depois. O título de 1973/74 (Al-Oroba, hoje Sharjah) era "experimental" e foi declarado oficial pela
federação em 2001. 1990/91 (Guerra do Golfo) e 2019/20 (covid) sem campeão. Os torneios regionais de antes de 1973
ficam de fora. Campeão e vice: a lista da Wikipédia em inglês ("UAE Pro League"), igual à da RSSSF (`uaechamp.html`) nas
53 temporadas. Títulos: Al-Ain 15, Shabab Al-Ahli 9, Al-Wasl 8, Sharjah 6, Al-Wahda 4, Al-Nasr 3, Al-Shabab 3, Al-Jazira 3.

**Fora do pacote:** a Copa do Presidente, a Copa da Liga, a Supercopa, a 2ª divisão, a repescagem e a "Super League" de
1995/96 (torneio dos 6 primeiros depois da liga, ganho pelo Al-Nasr; o campeão oficial é o Sharjah, 1º da liga).

**Fontes:** RSSSF (`data/coleta/uae-1/rsssf/`, pasta `tablesu/` do site: tabelas de vários anos de 1973/74 a 1996/97,
a tabela de confrontos de 1993/94 e os jogos de 1997/98 a 2024/25, com autores dos gols até 2005/06); ogol (competição
"liga-emiradense", jogos de 2006/07 a 2025/26: `data/coleta/uae-1/ogol/` e `data/cache/ogol-uae-1/`, para os escudos);
Wikipédia em inglês (campeões e vices; identidade dos clubes). A ESPN não tem a liga.

**Clubes:** 23. Nome árabe com hífen, na grafia do ogol; homônimos com a cidade (Al-Wahda de Abu Dhabi, Al-Nasr de
Dubai, Al-Shabab de Dubai, Al-Arabi de Umm Al Quwain, Al-Urooba de Fujairah). Identidade (decisão do Guilherme, 25/11):
o Shabab Al-Ahli continua o Al-Ahli de Dubai (fusão de 2017 com o Al-Shabab e o Dubai CSC, que ficam separados); Sharjah
= Al-Oroba; Emirates Club = Oman Club (Ras Al Khaimah, 1969); Khor Fakkan = Al-Khaleej (1981); o Al-Shaab fica separado.
Regras em `coleta/uae-1/clubes_uae.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação. Jogos: da
RSSSF até 2005/06 e do ogol de 2006/07 em diante; onde os dois discordam, fica o placar que fecha a tabela da RSSSF (e o
`awd` da RSSSF vale sobre o ogol). Classificação: a tabela da RSSSF, com o campeão e o vice oficiais em cima (1997/98: a
2ª fase e depois a 1ª; 2003/04: o grupo final e os playoffs de classificação). Pontos por vitória tirados da tabela: 2 até
1994/95 (a tabela de 1987/88 fecha com 3) e 3 de 1995/96 em diante; bônus e punições em `ajuste_pontos`. Desempate do título
(fase "Desempate do título", fora da tabela) em 1989/90, 1993/94 e 2005/06. Rebaixado: o marcado na tabela da RSSSF.
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (só nas temporadas com a fase de liga completa); os
placares do ogol contra os da RSSSF; o campeão e o vice em duas fontes.

**Edições sem jogos:** 21 (1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96, 1996/97).

**Resumo:** 4581 jogos, 3158 gols com autor; sem cartões (nenhuma fonte acessível os tem).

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
| 1996/97 | 10 | 0 | 0 | 0 | nenhuma | Al-Wasl | Al-Nasr de Dubai |
| 1997/98 | 10 | 146 | 388 | 0 | RSSSF | Al-Ain | Sharjah |
| 1998/99 | 12 | 198 | 657 | 592 | RSSSF | Al-Wahda de Abu Dhabi | Al-Ain |
| 1999/00 | 12 | 132 | 403 | 329 | RSSSF | Al-Ain | Al-Nasr de Dubai |
| 2000/01 | 12 | 132 | 436 | 430 | RSSSF | Al-Wahda de Abu Dhabi | Shabab Al-Ahli |
| 2001/02 | 12 | 132 | 466 | 466 | RSSSF | Al-Ain | Al-Jazira |
| 2002/03 | 12 | 132 | 428 | 415 | RSSSF | Al-Ain | Al-Wahda de Abu Dhabi |
| 2003/04 | 12 | 80 | 261 | 257 | RSSSF | Al-Ain | Al-Shabab de Dubai |
| 2004/05 | 14 | 160 | 542 | 525 | RSSSF | Al-Wahda de Abu Dhabi | Al-Ain |
| 2005/06 | 12 | 133 | 472 | 144 | RSSSF | Shabab Al-Ahli | Al-Wahda de Abu Dhabi |
| 2006/07 | 12 | 132 | 411 | 0 | ogol | Al-Wasl | Al-Wahda de Abu Dhabi |
| 2007/08 | 12 | 132 | 462 | 0 | ogol | Al-Shabab de Dubai | Al-Jazira |
| 2008/09 | 12 | 132 | 428 | 0 | ogol | Shabab Al-Ahli | Al-Jazira |
| 2009/10 | 12 | 132 | 499 | 0 | ogol | Al-Wahda de Abu Dhabi | Al-Jazira |
| 2010/11 | 12 | 132 | 446 | 0 | ogol | Al-Jazira | Baniyas |
| 2011/12 | 12 | 132 | 449 | 0 | ogol | Al-Ain | Al-Nasr de Dubai |
| 2012/13 | 14 | 182 | 634 | 0 | ogol | Al-Ain | Shabab Al-Ahli |
| 2013/14 | 14 | 182 | 571 | 0 | ogol | Shabab Al-Ahli | Al-Wahda de Abu Dhabi |
| 2014/15 | 14 | 182 | 562 | 0 | ogol | Al-Ain | Al-Jazira |
| 2015/16 | 14 | 182 | 573 | 0 | ogol | Shabab Al-Ahli | Al-Ain |
| 2016/17 | 14 | 182 | 571 | 0 | ogol | Al-Jazira | Al-Wasl |
| 2017/18 | 12 | 132 | 394 | 0 | ogol | Al-Ain | Al-Wahda de Abu Dhabi |
| 2018/19 | 14 | 182 | 644 | 0 | ogol | Sharjah | Shabab Al-Ahli |
| 2019/20 | 14 | 133 | 385 | 0 | ogol | — | — |
| 2020/21 | 14 | 182 | 567 | 0 | ogol | Al-Jazira | Baniyas |
| 2021/22 | 14 | 182 | 519 | 0 | ogol | Al-Ain | Sharjah |
| 2022/23 | 14 | 182 | 550 | 0 | ogol | Shabab Al-Ahli | Al-Ain |
| 2023/24 | 14 | 182 | 623 | 0 | ogol | Al-Wasl | Shabab Al-Ahli |
| 2024/25 | 14 | 182 | 582 | 0 | ogol | Shabab Al-Ahli | Sharjah |
| 2025/26 | 14 | 182 | 513 | 0 | ogol | Al-Ain | Shabab Al-Ahli |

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

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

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
- Diferenças: tabela, Sharjah: RSSSF {'jogos': 33, 'vitorias': 9, 'empates': 10, 'derrotas': 14, 'gols_pro': 43, 'gols_contra': 58, 'pontos': 37}, jogos {'jogos': 33, 'vitorias': 9, 'empates': 10, 'derrotas': 14, 'gols_pro': 43, 'gols_contra': 60, 'pontos': 37}.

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
- Artilheiro: Farhad Majidi (Al-Wasl), 13.

### 2004/05

- Formato: pontos corridos, 14 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem 160 dos 182 jogos da fase de liga.
- Artilheiro: Darko Metrovic (Al-Wahda de Abu Dhabi), 17.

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
- Al-Shabab de Dubai x Al-Wasl: placar da RSSSF (o ogol dá 3-2).
- RSSSF: 131 placares iguais, 1 diferentes.
- Diferenças: 2008-09-19 Al-Jazira 1-1 Al-Wahda de Abu Dhabi (RSSSF 4-0).

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Emirates Club x Al-Wasl: placar da RSSSF (o ogol dá 4-0).
- RSSSF: 127 placares iguais, 5 diferentes.
- Diferenças: 2009-09-28 Shabab Al-Ahli 1-3 Al-Wahda de Abu Dhabi (RSSSF 1-2); 2010-01-28 Al-Dhafra 1-4 Ajman (RSSSF 4-2); 2010-01-29 Emirates Club 1-1 Sharjah (RSSSF 3-2); 2010-01-30 Al-Wasl 1-2 Baniyas (RSSSF 3-3); 2010-02-03 Al-Wahda de Abu Dhabi 2-1 Shabab Al-Ahli (RSSSF 3-1).

### 2010/11

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Diferenças: tabela, Al-Nasr de Dubai: RSSSF {'jogos': 22, 'vitorias': 10, 'empates': 5, 'derrotas': 7, 'gols_pro': 34, 'gols_contra': 30, 'pontos': 35}, jogos {'jogos': 22, 'vitorias': 10, 'empates': 5, 'derrotas': 7, 'gols_pro': 35, 'gols_contra': 30, 'pontos': 35}; tabela, Ittihad Kalba: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 2, 'derrotas': 14, 'gols_pro': 39, 'gols_contra': 56, 'pontos': 20}, jogos {'jogos': 22, 'vitorias': 6, 'empates': 2, 'derrotas': 14, 'gols_pro': 39, 'gols_contra': 57, 'pontos': 20}.

### 2011/12

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.

### 2012/13

- Formato: pontos corridos, 1 clubes.
- Jogos: ogol.
- 1 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 181 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 1 clubes.
- Jogos: ogol.
- 1 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 181 placares iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 2 clubes.
- Jogos: ogol.
- 2 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2018/19

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 1 clubes (jogos incompletos).
- Jogos: ogol.
- temporada abandonada pela covid (lista oficial: cancelada); jogos e tabela até a parada, sem campeão.
- 0 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 133 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 1 clubes.
- Jogos: ogol.
- 1 jogo(s) que faltam no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 181 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 1 clubes.
- Jogos: ogol.
- 1 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 28 clubes.
- Jogos: ogol.
- 28 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 4 clubes.
- Jogos: ogol.
- 4 data(s) do transfermarkt no lugar das do ogol (dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
