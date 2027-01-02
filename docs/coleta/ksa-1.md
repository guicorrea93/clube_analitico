# Campeonato Saudita (1ª divisão) — coleta de dados

Gerado por `python coleta/ksa-1/importar.py`. Pacote em `data/coleta/ksa-1/pacote/`.

**Edições:** 69, as temporadas da lista oficial de campeões, de 1957/58 a 2025/26, como o relatório da federação
saudita de 2025 (reproduzido pela Wikipédia em inglês, página "Saudi Pro League"): Al-Hilal 21 títulos, Al-Ittihad 14,
Al-Nassr 11, Al-Ahli 9. Decisão do Guilherme (24/11/2026): desde 1957, como a federação conta (a RSSSF conta desde
1974/75). Eras: "His Majesty's League" (1957/58-1973/74, mata-mata; os campeões são os da antiga Copa do Rei), Liga de
Classificação (1974/75, dois grupos e final), Premier League (1975/76-2006/07; de 1990/91 a 2006/07 o título era decidido
num playoff dos 4 primeiros, o "Golden Box") e Pro League (2007/08 em diante). 1966/67 (não concluída), 1967/68 (não
disputada), 1969/70 e 1975/76 (canceladas) entram sem campeão. 2026/27 entra quando acabar.

**Fora do pacote:** a Copa do Rei (de 1957 a 1974 só a final, como a edição do campeonato que a federação conta), a Copa do
Príncipe Herdeiro, a Copa da Federação, a Supercopa, a repescagem e a 2ª divisão.

**Fontes:** RSSSF (uma página por temporada, `sauNN.html`, e a lista da Copa do Rei, `saucuphist.html`, em
`data/coleta/ksa-1/rsssf/`: tabela final de todos os anos de 1974/75 em diante, os jogos da fase de liga em 1974/75,
1976/77, 1980/81, 1982/83, 1983/84, 1986/87 e 1997/98-2024/25, os jogos do playoff e os autores dos gols até 2005/06);
ogol (calendário de 1999/00 a 2025/26, só a fase de liga: `data/coleta/ksa-1/ogol/` e `data/cache/ogol-ksa-1/`, para os
escudos); transfermarkt (as rodadas, "spieltag", da SA1 de 2006/07 a 2021/22: os autores dos gols, só nos jogos em que
o placar é o do pacote e os gols com autor contam o placar até o fim, 2797 jogos e 8100 gols; `coleta/ksa-1/baixar_tm_gols.py`,
`data/coleta/ksa-1/transfermarkt/gols_<ano>.json`, páginas em `data/cache/tm-ksa-1/`; sem cartões, que a página não tem
inteiros); ESPN (liga `ksa.1`, 2022/23 a 2025/26: autores dos gols, cartões, estádio, público e hora,
`data/coleta/ksa-1/espn/`); Wikipédia em inglês (lista oficial de campeões e vices; matrizes de resultados de 2010/11 e
2011/12 nas correções; datas e autores do playoff de 1992/93, 1993/94 e 2001/02, página da temporada, cópias em
`data/cache/wiki-ksa-1/`).

**Clubes:** 43. Nome árabe com hífen; Al-Hilal, Al-Ittihad, Al-Nassr e Al-Shabab com o nome puro (combinado entre os
agentes); os homônimos de clubes de outros países com a cidade (Al-Ahli de Jeddah, Al-Wehda de Meca, Al-Qadsiah de
Khobar, Al-Faisaly de Harmah, Al-Khaleej de Saihat, Al-Nahda de Dammam, Al-Ansar de Medina, Al-Najma de Unaizah,
Al-Orobah de Sakakah, Al-Arabi de Unaizah, Al-Ain de Al-Baha). As grafias de cada fonte estão no `nomes_fonte` do
`clubes.csv` (regras em `coleta/ksa-1/clubes_ksa.py`).

**Regras:** placar oficial, com a prorrogação; jogos decididos fora de campo (`awd`) com o placar dado e o de campo na
observação. Os jogos da fase de liga vêm da RSSSF até 2005/06 quando ela tem a fase completa e do ogol nos outros anos
(1999/00 em diante); o playoff do título vem sempre da RSSSF. Anos sem os jogos na RSSSF nem no ogol (1977/78-1979/80,
1984/85, 1985/86, 1987/88-1996/97): só a tabela final (e os jogos do playoff que a RSSSF tem). Classificação final: a
tabela da fase de liga da RSSSF, com o campeão e o vice oficiais em cima; os números são só da fase de liga (sem o
playoff); nos anos em que a RSSSF dá só jogos e pontos (1977/78-1981/82) ou só a ordem (1985/86), o resto fica vazio.
Pontos por vitória: 2 até 1992/93, 3 de 1993/94 em diante (tirado das tabelas). `ajuste_pontos`: punições e bônus da
tabela da RSSSF. Rebaixado (RC5-600, 02/01/2027): a linha "Relegated" da tabela da RSSSF (a "Relegation Playoff" não
conta), o perdedor da repescagem, o "Relegated: X" depois da tabela e a linha de corte com a temporada seguinte
(`explicacoes.REBAIXADO`); sem a marca quem ganhou a repescagem (`explicacoes.NAO_REBAIXADO`), com a prova na observação.
1993/94: a 12ª linha da RSSSF ("Al-Ta'ee") é o Ohod (`explicacoes.TABELA_CLUBE`). Nos anos de playoff, os eliminados na
mesma fase pela campanha toda (liga e playoff; D-295). Autores: as grafias do mesmo jogador que só diferem por acento,
hífen, apóstrofo ou maiúscula ficam juntas no mesmo clube e temporada e em temporadas seguidas no mesmo clube (D-313).
1957/58-1973/74: campeão e vice da lista oficial; o jogo da final
da Copa do Rei da RSSSF quando ela tem o mesmo par (o rótulo da temporada às vezes é o anterior). Artilheiro: o da lista da
página da RSSSF; sem ela, a soma dos gols com autor quando ao menos 95% dos gols têm autor. Datas (D-228, 25/12/2026):
jogo da RSSSF em rodada de vários dias ("Round 2 [Oct 20,21]", "[Oct 27,29,30]"; 1997/98 e 1999/00) fica sem data, com
"data entre ... (a página dá só o intervalo)" na observação (126 jogos), ou com o dia do ogol quando ele tem o mesmo
par e placar dentro do intervalo (78 jogos de 1999/00; em 13 o dia do ogol não é o 1º do intervalo).

**Conferência:** a tabela calculada dos jogos contra a tabela da RSSSF (jogos, vitórias, empates, derrotas, gols e pontos
sem o ajuste); os placares da fonte dos jogos contra a outra (RSSSF x ogol) e contra a ESPN; o campeão contra a final do
playoff. Correções do ogol com prova em `coleta/ksa-1/explicacoes.py`.

**Edições sem jogos:** 12 (1966/67, 1967/68, 1968/69, 1969/70, 1977/78, 1978/79, 1979/80, 1984/85, 1985/86, 1987/88, 1988/89, 1989/90).

**Edições com jogos incompletos:** 1976/77 (a RSSSF tem 55 dos 56: o 56º é o awd Al-Ittihad x Al-Ahli, que entra; ver
a edição) e os anos de playoff sem a final na RSSSF (1994/95, 1995/96).

**Resumo:** 5968 jogos, 15474 gols com autor, 4801 cartões.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1957/58 |  | 1 | 4 | 0 | Copa do Rei (RSSSF), só a final | Al-Wehda de Meca | Al-Ittihad |
| 1958/59 |  | 1 | 3 | 0 | Copa do Rei (RSSSF), só a final | Al-Ittihad | Al-Wehda de Meca |
| 1959/60 |  | 1 | 2 | 0 | Copa do Rei (RSSSF), só a final | Al-Ittihad | Al-Wehda de Meca |
| 1960/61 |  | 1 | 3 | 0 | Copa do Rei (RSSSF), só a final | Al-Ittihad | Al-Wehda de Meca |
| 1961/62 |  | 1 | 5 | 0 | Copa do Rei (RSSSF), só a final | Al-Hilal | Al-Wehda de Meca |
| 1962/63 |  | 1 | 1 | 0 | Copa do Rei (RSSSF), só a final | Al-Ahli de Jeddah | Al-Riyadh |
| 1963/64 |  | 1 | 3 | 0 | Copa do Rei (RSSSF), só a final | Al-Ittihad | Al-Hilal |
| 1964/65 |  | 1 | 0 | 0 | Copa do Rei (RSSSF), só a final | Al-Hilal | Al-Ittihad |
| 1965/66 |  | 1 | 4 | 0 | Copa do Rei (RSSSF), só a final | Al-Ahli de Jeddah | Al-Ettifaq |
| 1966/67 |  | 0 | 0 | 0 | nenhuma | — | — |
| 1967/68 |  | 0 | 0 | 0 | nenhuma | — | — |
| 1968/69 |  | 0 | 0 | 0 | Copa do Rei (RSSSF), só a final | Al-Ahli de Jeddah | Al-Ettifaq |
| 1969/70 |  | 0 | 0 | 0 | nenhuma | — | — |
| 1970/71 |  | 1 | 2 | 0 | Copa do Rei (RSSSF), só a final | Al-Ahli de Jeddah | Al-Wehda de Meca |
| 1971/72 |  | 1 | 2 | 0 | Copa do Rei (RSSSF), só a final | Al-Ahli de Jeddah | Al-Nassr |
| 1972/73 |  | 1 | 3 | 0 | Copa do Rei (RSSSF), só a final | Al-Ahli de Jeddah | Al-Nassr |
| 1973/74 |  | 1 | 1 | 0 | Copa do Rei (RSSSF), só a final | Al-Nassr | Al-Ahli de Jeddah |
| 1974/75 | 16 | 113 | 364 | 4 | RSSSF | Al-Nassr | Al-Hilal |
| 1975/76 | 8 | 16 | 42 | 25 | RSSSF (temporada abandonada: 16 jogos) | — | — |
| 1976/77 | 8 | 56 | 117 | 55 | RSSSF | Al-Hilal | Al-Nassr |
| 1977/78 | 10 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Ahli de Jeddah | Al-Nassr |
| 1978/79 | 10 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Hilal | Al-Nassr |
| 1979/80 | 10 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Nassr | Al-Hilal |
| 1980/81 | 10 | 90 | 281 | 259 | RSSSF | Al-Nassr | Al-Hilal |
| 1981/82 | 20 | 4 | 8 | 0 | nenhuma (só a tabela) | Al-Ittihad | Al-Shabab |
| 1982/83 | 10 | 90 | 218 | 216 | RSSSF | Al-Ettifaq | Al-Hilal |
| 1983/84 | 10 | 90 | 221 | 215 | RSSSF | Al-Ahli de Jeddah | Al-Ittihad |
| 1984/85 | 12 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Hilal | Al-Shabab |
| 1985/86 | 12 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Hilal | Al-Ittihad |
| 1986/87 | 12 | 132 | 309 | 307 | RSSSF | Al-Ettifaq | Al-Hilal |
| 1987/88 | 12 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Hilal | Al-Ettifaq |
| 1988/89 | 12 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Nassr | Al-Shabab |
| 1989/90 | 12 | 0 | 0 | 0 | nenhuma (só a tabela) | Al-Hilal | Al-Ahli de Jeddah |
| 1990/91 | 12 | 6 | 16 | 0 | nenhuma (só a tabela) | Al-Shabab | Al-Nassr |
| 1991/92 | 12 | 5 | 9 | 2 | nenhuma (só a tabela) | Al-Shabab | Al-Ettifaq |
| 1992/93 | 12 | 5 | 12 | 12 | nenhuma (só a tabela) | Al-Shabab | Al-Hilal |
| 1993/94 | 12 | 3 | 6 | 6 | nenhuma (só a tabela) | Al-Nassr | Al-Riyadh |
| 1994/95 | 12 | 4 | 12 | 0 | nenhuma (só a tabela) | Al-Nassr | Al-Hilal |
| 1995/96 | 12 | 6 | 16 | 3 | nenhuma (só a tabela) | Al-Hilal | Al-Ahli de Jeddah |
| 1996/97 | 12 | 6 | 21 | 17 | RSSSF incompleta (6 jogos): fora | Al-Ittihad | Al-Hilal |
| 1997/98 | 12 | 138 | 407 | 0 | RSSSF | Al-Hilal | Al-Shabab |
| 1998/99 | 12 | 137 | 390 | 361 | RSSSF | Al-Ittihad | Al-Ahli de Jeddah |
| 1999/00 | 12 | 137 | 408 | 362 | RSSSF | Al-Ittihad | Al-Ahli de Jeddah |
| 2000/01 | 12 | 137 | 353 | 341 | RSSSF | Al-Ittihad | Al-Nassr |
| 2001/02 | 12 | 135 | 416 | 405 | ogol | Al-Hilal | Al-Ittihad |
| 2002/03 | 12 | 135 | 412 | 399 | RSSSF | Al-Ittihad | Al-Ahli de Jeddah |
| 2003/04 | 12 | 135 | 403 | 269 | ogol | Al-Shabab | Al-Ittihad |
| 2004/05 | 12 | 135 | 415 | 364 | ogol | Al-Hilal | Al-Shabab |
| 2005/06 | 12 | 135 | 406 | 387 | RSSSF | Al-Shabab | Al-Hilal |
| 2006/07 | 12 | 135 | 400 | 246 | ogol | Al-Ittihad | Al-Hilal |
| 2007/08 | 12 | 132 | 354 | 242 | ogol | Al-Hilal | Al-Ittihad |
| 2008/09 | 12 | 132 | 364 | 364 | ogol | Al-Ittihad | Al-Hilal |
| 2009/10 | 12 | 132 | 377 | 377 | ogol | Al-Hilal | Al-Ittihad |
| 2010/11 | 14 | 182 | 534 | 534 | ogol | Al-Hilal | Al-Ittihad |
| 2011/12 | 14 | 182 | 537 | 537 | ogol | Al-Shabab | Al-Ahli de Jeddah |
| 2012/13 | 14 | 182 | 531 | 491 | ogol | Al-Fateh | Al-Hilal |
| 2013/14 | 14 | 182 | 515 | 440 | ogol | Al-Nassr | Al-Hilal |
| 2014/15 | 14 | 182 | 528 | 516 | ogol | Al-Nassr | Al-Ahli de Jeddah |
| 2015/16 | 14 | 182 | 508 | 508 | ogol | Al-Ahli de Jeddah | Al-Hilal |
| 2016/17 | 14 | 182 | 549 | 544 | ogol | Al-Hilal | Al-Ahli de Jeddah |
| 2017/18 | 14 | 182 | 542 | 525 | ogol | Al-Hilal | Al-Ahli de Jeddah |
| 2018/19 | 16 | 240 | 706 | 706 | ogol | Al-Nassr | Al-Hilal |
| 2019/20 | 16 | 240 | 690 | 690 | ogol | Al-Hilal | Al-Nassr |
| 2020/21 | 16 | 240 | 746 | 743 | ogol | Al-Hilal | Al-Shabab |
| 2021/22 | 16 | 240 | 637 | 637 | ogol | Al-Hilal | Al-Ittihad |
| 2022/23 | 16 | 240 | 648 | 636 | ogol | Al-Ittihad | Al-Nassr |
| 2023/24 | 18 | 306 | 909 | 909 | ogol | Al-Hilal | Al-Nassr |
| 2024/25 | 18 | 306 | 902 | 899 | ogol | Al-Ittihad | Al-Hilal |
| 2025/26 | 18 | 306 | 921 | 921 | ogol | Al-Nassr | Al-Hilal |

## Correções do ogol

- jogo 915942 do ogol: o ogol dá Al-Raed 0-1 Al-Ittihad em 22/08/2009; a RSSSF e o transfermarkt dão 0-2 e com ele a tabela da RSSSF fecha (KSA1-003).
- jogo 915987 do ogol: o ogol dá Al-Ittihad 2-0 Al-Ahli em 05/12/2009; a RSSSF e o transfermarkt dão 2-1 e com ele a tabela da RSSSF fecha (KSA1-003).
- jogo 915999 do ogol: o ogol dá Al-Hilal 1-1 Al-Qadsiah em 15/12/2009; a RSSSF e o transfermarkt dão 2-1 e com ele a tabela da RSSSF fecha (Al-Hilal 18-2-2, 56-18) (KSA1-003).
- jogo 1898702 do ogol: o ogol dá Al-Ansar 2-0 Al-Taawoun em 09/02/2012; o transfermarkt dá 2-1 e com ele a tabela da RSSSF fecha (Al-Taawoun 28 gols pró, Al-Ansar 60 contra) (KSA1-003).
- jogo 6165199 do ogol: o ogol dá Al-Ettifaq 2-3 Al-Batin em 13/09/2018; a tabela de resultados da Wikipédia en (2018–19 Saudi Professional League) e o transfermarkt dão 3-2 (KSA1-003).
- jogo 6165272 do ogol: o ogol dá Al-Taawoun 2-0 Al-Fateh em 01/12/2018, com o Al-Taawoun mandante duas vezes; a Wikipédia en e o transfermarkt dão Al-Fateh 0-2 Al-Taawoun (KSA1-003).
- jogo 6165358 do ogol: o ogol dá Al-Ettifaq 1-4 Al-Taawoun em 28/02/2019, com o Al-Ettifaq mandante duas vezes; a Wikipédia en e o transfermarkt dão Al-Taawoun 4-1 Al-Ettifaq (KSA1-003).
- jogo 2271954 do ogol: o ogol põe o jogo em 28/09/2012, dia em que o Al-Ettifaq teria dois jogos; o transfermarkt (gesamtspielplan SA1 2012) dá o jogo adiado para 17/11/2012 (KSA1-005).
- jogo 2271987 do ogol: o ogol põe o jogo em 28/09/2012, dia em que o Al-Ettifaq teria dois jogos; o transfermarkt (gesamtspielplan SA1 2012) dá o jogo adiado para 17/11/2012 (KSA1-005).
- jogo 2271996 do ogol: o ogol põe o jogo em 28/09/2012, dia em que o Al-Ettifaq teria dois jogos; o transfermarkt (gesamtspielplan SA1 2012) dá o jogo adiado para 26/11/2012 (KSA1-005).
- jogo 11209338 do ogol: o ogol põe dois jogos do Al-Ansar de Medina em 06/01/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005).
- jogo 11209386 do ogol: o ogol põe dois jogos do Al-Ansar de Medina em 06/01/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005).
- jogo 11209279 do ogol: o ogol põe dois jogos do Ohod em 29/05/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005).
- jogo 11209375 do ogol: o ogol põe dois jogos do Ohod em 29/05/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005).
- jogo 1898735 do ogol: o ogol dá Al-Hilal 1-0 Najran em 31/03/2012 (rodada 24), mas o Al-Hilal já jogou na rodada (Al-Fateh 0-5 Al-Hilal), recebe o Najran outra vez em 09/12/2011 e falta o Hajer x Najran: é Hajer 1-0 Najran (Wikipédia, 2011–12 Saudi Professional League: HJR_NAJ 1–0); com isso a tabela da RSSSF fecha.
- jogo 1415575 do ogol: o ogol dá Najran 3-0 Al-Taawoun em 04/03/2011; a Wikipédia (2010–11 Saudi Professional League: NAJ_TWN 0–3) e a tabela da RSSSF dão 0-3.
- jogo 6344837 do ogol: o ogol dá Al-Ittihad 1-0 Al-Hazem em 12/01/2008; a RSSSF e o transfermarkt (rodada 16) dão 2-0 e com ele a tabela da RSSSF fecha (Al-Ittihad 40 gols pró, Al-Hazem 28 contra).
- jogo 6344872 do ogol: o ogol dá Al-Tai 1-2 Al-Hazem em 13/04/2008; a RSSSF e o transfermarkt (rodada 22) dão 1-3 e com ele a tabela da RSSSF fecha (Al-Hazem 26 gols pró, Al-Tai 38 contra).

## Conferência e observações, edição a edição

### 1957/58

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1958/59

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1959/60

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1960/61

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1961/62

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1962/63

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1963/64

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1964/65

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1965/66

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1966/67

- Formato: mata-mata (His Majesty's League).
- Jogos: nenhuma.
- temporada não concluída (lista oficial).

### 1967/68

- Formato: mata-mata (His Majesty's League).
- Jogos: nenhuma.
- temporada não disputada (lista oficial).

### 1968/69

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.
- a RSSSF não tem a final com esse par de clubes (só campeão e vice da lista oficial).

### 1969/70

- Formato: mata-mata (His Majesty's League).
- Jogos: nenhuma.
- temporada cancelada (lista oficial).

### 1970/71

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1971/72

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1972/73

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1973/74

- Formato: mata-mata (His Majesty's League).
- Jogos: Copa do Rei (RSSSF), só a final.

### 1974/75

- Formato: dois grupos de 8 e final.
- Jogos: RSSSF.
- Al-Ansar de Medina: +2 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1975/76

- Formato: pontos corridos (8 clubes), abandonado.
- Jogos: RSSSF (temporada abandonada: 16 jogos).
- temporada abandonada no meio (lista oficial: cancelada); jogos e tabela até a parada, sem campeão.

### 1976/77

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.

### 1977/78

- Formato: pontos corridos, 10 clubes.
- Jogos: nenhuma (só a tabela).

### 1978/79

- Formato: pontos corridos, 10 clubes.
- Jogos: nenhuma (só a tabela).

### 1979/80

- Formato: pontos corridos, 10 clubes.
- Jogos: nenhuma (só a tabela).

### 1980/81

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 1981/82

- Formato: dois grupos de 10 e playoff (semifinais, 3º lugar e final).
- Jogos: nenhuma (só a tabela).

### 1982/83

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Artilheiro: Majed Abdullah (Al-Nassr), 14 (soma dos gols com autor (216 de 218) e Wikipédia en (Top scorers by season); outro jogador: Wikipédia ar (الدوري السعودي الممتاز 1982–83) dá ماجد عبد الله (?) 14).

### 1983/84

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Artilheiro: Hussam Abo Dawood (Al-Ahli de Jeddah), 14 (Wikipédia en (Top scorers by season): Hussam Abu Dawood e Wikipédia ar (الدوري السعودي الممتاز 1983–84) (D-312); soma dos gols com autor (215 de 221) dá 12).

### 1984/85

- Formato: pontos corridos, 12 clubes.
- Jogos: nenhuma (só a tabela).

### 1985/86

- Formato: dois grupos de 6 e grupos finais (título, classificação, rebaixamento).
- Jogos: nenhuma (só a tabela).

### 1986/87

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Mohammed Al-Suwayed (Al-Ittihad), 17 (soma dos gols com autor (307 de 309) e Wikipédia en (Top scorers by season): Mohammad Suwaidi).

### 1987/88

- Formato: pontos corridos, 12 clubes.
- Jogos: nenhuma (só a tabela).

### 1988/89

- Formato: pontos corridos, 12 clubes.
- Jogos: nenhuma (só a tabela).

### 1989/90

- Formato: pontos corridos, 12 clubes.
- Jogos: nenhuma (só a tabela).

### 1990/91

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: nenhuma (só a tabela).

### 1991/92

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: nenhuma (só a tabela).
- Artilheiro: Said Oweiran (Al-Shabab), 16 (RSSSF (sau1992, artilheiros) e Wikipédia en (Top scorers by season): Saeed Al-Owairan; outro jogador: Wikipédia ar (الدوري السعودي الممتاز 1991–92) dá سعيد العويران (?) 16).

### 1992/93

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: nenhuma (só a tabela).

### 1993/94

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: nenhuma (só a tabela).

### 1994/95

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: nenhuma (só a tabela).

### 1995/96

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: nenhuma (só a tabela).
- Artilheiro: Ohene Kennedy (Al-Nassr), 14 (Wikipédia en (Top scorers by season) e Wikipédia ar (الدوري السعودي الممتاز 1995–96) (D-312); outro jogador: RSSSF (sau1996, artilheiros) dá A Da Silva (Al-Ahli de Jeddah) 12).

### 1996/97

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: RSSSF incompleta (6 jogos): fora.

### 1997/98

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: RSSSF.
- 107 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Diferenças: tabela, Al-Najma de Unaizah: RSSSF {'jogos': 22, 'vitorias': 13, 'empates': 2, 'derrotas': 7, 'gols_pro': 34, 'gols_contra': 28, 'pontos': 41}, jogos {'jogos': 22, 'vitorias': 13, 'empates': 2, 'derrotas': 7, 'gols_pro': 34, 'gols_contra': 29, 'pontos': 41}; tabela, Al-Ahli de Jeddah: RSSSF {'jogos': 22, 'vitorias': 12, 'empates': 2, 'derrotas': 8, 'gols_pro': 38, 'gols_contra': 30, 'pontos': 38}, jogos {'jogos': 22, 'vitorias': 12, 'empates': 2, 'derrotas': 8, 'gols_pro': 39, 'gols_contra': 31, 'pontos': 38}; tabela, Al-Ettifaq: RSSSF {'jogos': 22, 'vitorias': 8, 'empates': 7, 'derrotas': 7, 'gols_pro': 28, 'gols_contra': 33, 'pontos': 31}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 7, 'derrotas': 7, 'gols_pro': 29, 'gols_contra': 33, 'pontos': 31}; tabela, Al-Taawoun: RSSSF {'jogos': 22, 'vitorias': 3, 'empates': 5, 'derrotas': 14, 'gols_pro': 17, 'gols_contra': 37, 'pontos': 14}, jogos {'jogos': 22, 'vitorias': 3, 'empates': 5, 'derrotas': 14, 'gols_pro': 18, 'gols_contra': 38, 'pontos': 14}.

### 1998/99

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: RSSSF.
- Artilheiro: Obaid Al-Dossari (Al-Wehda de Meca), 20 (RSSSF (sau1999, artilheiros) e Wikipédia en (Top scorers by season): Obeid Al-Dosari; outro jogador: Wikipédia ar (الدوري السعودي الممتاز 1998–99) dá عبيد الدوسري (?) 20).

### 1999/00

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: RSSSF.
- 78 jogo(s) da rodada de vários dias da RSSSF com o dia do ogol (D-228 e D-245).
- 19 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Al-Wehda de Meca: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Al-Tai: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- ogol: 126 placares iguais, 6 diferentes.
- Diferenças: 1999-12-02 Al-Nassr 2-1 Al-Wehda de Meca (ogol 1-2); 2000-01-13 Al-Ettifaq 1-2 Al-Riyadh (ogol 0-2); 2000-04-04 Al-Tai 1-1 Al-Hilal (ogol 0-1); 2000-03-05 Al-Hilal 2-0 Al-Najma de Unaizah (ogol 2-1); tabela, Al-Wehda de Meca: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 5, 'derrotas': 11, 'gols_pro': 31, 'gols_contra': 58, 'pontos': 23}, jogos {'jogos': 22, 'vitorias': 6, 'empates': 4, 'derrotas': 12, 'gols_pro': 31, 'gols_contra': 58, 'pontos': 22}.
- Artilheiro: Hamza Idriss Falatah (Al-Ittihad), 33 (RSSSF (sau2000, artilheiros) e Wikipédia en (Top scorers by season): Hamzah Idris; outro jogador: Wikipédia ar (الدوري السعودي الممتاز 1999–00) dá حمزة إدريس (?) 33).

### 2000/01

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: RSSSF.
- Al-Hilal: -3 ponto(s) na tabela da RSSSF (punição ou bônus).
- ogol: 129 placares iguais, 3 diferentes.
- Diferenças: 2000-11-07 Al-Qadsiah de Khobar 0-3 Sadous (ogol 2-2).
- Artilheiro: Paulo Da Silva (Al-Ettifaq), 13 (RSSSF (sau2001, artilheiros) e Wikipédia en (Top scorers by season): Paulo Silva; soma dos gols com autor (341 de 353) dá 12; outro jogador: soma dos gols com autor (341 de 353) dá Riyadh Al-Gelassi (Al-Shabab) 12; Wikipédia ar (الدوري السعودي الممتاز 2000–01) dá باولو دا سيلفا (?) 13).

### 2001/02

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: ogol.
- RSSSF: 129 placares iguais, 3 diferentes.
- Diferenças: 2001-11-01 Al-Shoulla 2-1 Al-Ansar de Medina (RSSSF 1-1); tabela, Al-Ettifaq: RSSSF {'jogos': 21, 'vitorias': 6, 'empates': 5, 'derrotas': 10, 'gols_pro': 23, 'gols_contra': 38, 'pontos': 23}, jogos {'jogos': 22, 'vitorias': 7, 'empates': 5, 'derrotas': 10, 'gols_pro': 25, 'gols_contra': 39, 'pontos': 26}; tabela, Al-Shabab: RSSSF {'jogos': 21, 'vitorias': 5, 'empates': 7, 'derrotas': 9, 'gols_pro': 23, 'gols_contra': 28, 'pontos': 22}, jogos {'jogos': 22, 'vitorias': 5, 'empates': 7, 'derrotas': 10, 'gols_pro': 24, 'gols_contra': 30, 'pontos': 22}. A página da RSSSF não tem o jogo adiado Al-Ettifaq 2-1 Al-Shabab (05/04/2002, no ogol) e a tabela dela conta 21 jogos para os dois clubes; com o jogo, os dois fecham com 22.
- Artilheiro: Ricardo Sergio (Al-Ittihad), 16 (RSSSF (sau2002, artilheiros) e Wikipédia en (Top scorers by season): Sérgio Ricardo; soma dos gols com autor (405 de 416) dá 16; outro jogador: Wikipédia ar (الدوري السعودي الممتاز 2001–02) dá داين فالي (?) 10).

### 2002/03

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: RSSSF.
- ogol: 131 placares iguais, 1 diferentes.
- Diferenças: 2003-01-23 Al-Tai 0-0 Al-Raed (ogol 1-1); tabela, Al-Nassr: RSSSF {'jogos': 22, 'vitorias': 12, 'empates': 6, 'derrotas': 4, 'gols_pro': 49, 'gols_contra': 26, 'pontos': 42}, jogos {'jogos': 22, 'vitorias': 12, 'empates': 6, 'derrotas': 4, 'gols_pro': 49, 'gols_contra': 27, 'pontos': 42}; tabela, Al-Raed: RSSSF {'jogos': 22, 'vitorias': 3, 'empates': 4, 'derrotas': 15, 'gols_pro': 24, 'gols_contra': 55, 'pontos': 13}, jogos {'jogos': 22, 'vitorias': 3, 'empates': 4, 'derrotas': 15, 'gols_pro': 25, 'gols_contra': 55, 'pontos': 13}. A tabela da RSSSF conta o Al-Nassr 6-1 Al-Raed da página (erro de digitação: a linha de autores, o ogol e o transfermarkt dão 6-2); com o 6-2, Al-Nassr 49-27 e Al-Raed 25-55. A classificação fica com os números da RSSSF (KSA1-004).
- Artilheiro: Carlos Tenorio (Al-Nassr), 15 (Wikipédia en (Top scorers by season) e Wikipédia ar (الدوري السعودي الممتاز 2002–03) (D-312); soma dos gols com autor (399 de 412) dá 14).

### 2003/04

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: ogol.
- Diferenças: tabela, Al-Shabab: RSSSF {'jogos': 22, 'vitorias': 12, 'empates': 6, 'derrotas': 4, 'gols_pro': 50, 'gols_contra': 26, 'pontos': 42}, jogos {'jogos': 22, 'vitorias': 12, 'empates': 6, 'derrotas': 4, 'gols_pro': 50, 'gols_contra': 27, 'pontos': 42}; tabela, Al-Tai: RSSSF {'jogos': 22, 'vitorias': 7, 'empates': 3, 'derrotas': 12, 'gols_pro': 20, 'gols_contra': 41, 'pontos': 24}, jogos {'jogos': 22, 'vitorias': 7, 'empates': 3, 'derrotas': 12, 'gols_pro': 21, 'gols_contra': 41, 'pontos': 24}; tabela, Al-Riyadh: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 4, 'derrotas': 12, 'gols_pro': 22, 'gols_contra': 40, 'pontos': 22}, jogos {'jogos': 22, 'vitorias': 6, 'empates': 4, 'derrotas': 12, 'gols_pro': 22, 'gols_contra': 41, 'pontos': 22}; tabela, Al-Khaleej de Saihat: RSSSF {'jogos': 22, 'vitorias': 3, 'empates': 2, 'derrotas': 17, 'gols_pro': 25, 'gols_contra': 50, 'pontos': 11}, jogos {'jogos': 22, 'vitorias': 3, 'empates': 2, 'derrotas': 17, 'gols_pro': 26, 'gols_contra': 50, 'pontos': 11}.

### 2004/05

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: ogol.

### 2005/06

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: RSSSF.
- ogol: 130 placares iguais, 2 diferentes.
- Diferenças: 2005-11-12 Al-Hazem 3-7 Al-Ittihad (ogol 2-0); 2006-03-04 Al-Qadsiah de Khobar 2-0 Abha (ogol 2-1).
- Artilheiro: Eissa Al-Mahyani (Al-Wehda de Meca), 16 (Wikipédia en (Top scorers by season): Essa Al-Mehyani e Wikipédia ar (الدوري السعودي الممتاز 2005–06) (D-312); soma dos gols com autor (387 de 406) dá 17).

### 2006/07

- Formato: pontos corridos, 12 clubes; playoff do título entre os 4 primeiros.
- Jogos: ogol.
- transfermarkt: 131 placares iguais, 0 diferentes.
- RSSSF: 132 placares iguais, 0 diferentes.
- Autores do transfermarkt: 81 jogos (os outros: a página não tem todos os autores, ou não contam o placar).

### 2007/08

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- transfermarkt: 132 placares iguais, 0 diferentes.
- RSSSF: 132 placares iguais, 0 diferentes.
- Autores do transfermarkt: 91 jogos (os outros: a página não tem todos os autores, ou não contam o placar).

### 2008/09

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- transfermarkt: 132 placares iguais, 0 diferentes.
- RSSSF: 132 placares iguais, 0 diferentes.
- Autores do transfermarkt: 132 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Nasser Al-Shamrani (Al-Shabab), 12 (soma dos gols com autor (364 de 364) e Wikipédia en (Top scorers by season)); Hicham Aboucherouane (Al-Ittihad), 12 (soma dos gols com autor (364 de 364) e Wikipédia en (Top scorers by season)).

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- transfermarkt: 132 placares iguais, 0 diferentes.
- RSSSF: 132 placares iguais, 0 diferentes.
- Autores do transfermarkt: 132 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Mohammad Al-Shalhoub (Al-Hilal), 12 (soma dos gols com autor (377 de 377) e Wikipédia en (Top scorers by season)).

### 2010/11

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Al-Taawoun: -3 ponto(s) na tabela da RSSSF (punição ou bônus).
- Al-Wehda de Meca: -3 ponto(s) na tabela da RSSSF (punição ou bônus).
- transfermarkt: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 182 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Nasser Al-Shamrani (Al-Shabab), 17 (soma dos gols com autor (534 de 534) e Wikipédia en (Top scorers by season)).

### 2011/12

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 182 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Nasser Al-Shamrani (Al-Shabab), 21 (soma dos gols com autor (537 de 537) e Wikipédia en (Top scorers by season)); Victor Simões (Al-Ahli de Jeddah), 21 (soma dos gols com autor (537 de 537) e Wikipédia en (Top scorers by season)).

### 2012/13

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- transfermarkt: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 164 jogos (os outros: a página não tem todos os autores, ou não contam o placar).

### 2013/14

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- transfermarkt: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 155 jogos (os outros: a página não tem todos os autores, ou não contam o placar).

### 2014/15

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- transfermarkt: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 178 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Omar Al-Somah (Al-Ahli de Jeddah), 22 (soma dos gols com autor (516 de 528) e Wikipédia en (Top scorers by season)).

### 2015/16

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- transfermarkt: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 182 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Omar Al-Somah (Al-Ahli de Jeddah), 27 (soma dos gols com autor (508 de 508) e Wikipédia en (Top scorers by season)).

### 2016/17

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Al-Ittihad: -3 ponto(s) na tabela da RSSSF (punição ou bônus).
- transfermarkt: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 181 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Omar Al-Somah (Al-Ahli de Jeddah), 24 (soma dos gols com autor (544 de 549) e Wikipédia en (Top scorers by season)).

### 2017/18

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- transfermarkt: 182 placares iguais, 0 diferentes.
- RSSSF: 182 placares iguais, 0 diferentes.
- Autores do transfermarkt: 178 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Ronnie Fernández (Al-Fayha), 13 (soma dos gols com autor (525 de 542) e Wikipédia en (Top scorers by season)).

### 2018/19

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- transfermarkt: 240 placares iguais, 0 diferentes.
- RSSSF: 237 placares iguais, 3 diferentes.
- Diferenças: 2018-08-30 Al-Hazem 0-0 Al-Wehda de Meca (RSSSF 1-1); 2019-01-28 Al-Wehda de Meca 1-1 Al-Hazem (RSSSF 0-0).
- Autores do transfermarkt: 240 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Abderrazak Hamdallah (Al-Nassr), 34 (soma dos gols com autor (706 de 706) e Wikipédia en (Top scorers by season)).

### 2019/20

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- transfermarkt: 240 placares iguais, 0 diferentes.
- RSSSF: 240 placares iguais, 0 diferentes.
- Autores do transfermarkt: 240 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Abderrazak Hamdallah (Al-Nassr), 29 (soma dos gols com autor (690 de 690) e Wikipédia en (Top scorers by season)).

### 2020/21

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- transfermarkt: 240 placares iguais, 0 diferentes.
- RSSSF: 240 placares iguais, 0 diferentes.
- Autores do transfermarkt: 239 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Bafétimbi Gomis (Al-Hilal), 24 (soma dos gols com autor (743 de 746) e Wikipédia en (Top scorers by season)).

### 2021/22

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- transfermarkt: 240 placares iguais, 0 diferentes.
- RSSSF: 240 placares iguais, 0 diferentes.
- Autores do transfermarkt: 240 jogos (os outros: a página não tem todos os autores, ou não contam o placar).
- Artilheiro: Odion Ighalo (Al-Shabab), 24 (soma dos gols com autor (637 de 637) e Wikipédia en (Top scorers by season)).

### 2022/23

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- ESPN: 239 placares iguais, 0 diferentes.
- RSSSF: 240 placares iguais, 0 diferentes.
- Jogos sem os autores (a ESPN não fecha com o placar): Al-Nassr 2-2 Al-Hilal: ESPN 0+0 autores; Al-Wehda de Meca 0-2 Al-Fateh: ESPN 0+0 autores; Al-Batin 2-2 Al-Adalah: ESPN 2+1 autores.
- Artilheiro: Abderrazak Hamdallah (Al-Ittihad), 21 (soma dos gols com autor (636 de 648) e Wikipédia en (Top scorers by season)).

### 2023/24

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- ESPN: 306 placares iguais, 0 diferentes.
- RSSSF: 306 placares iguais, 0 diferentes.
- Artilheiro: Cristiano Ronaldo (Al-Nassr), 35 (soma dos gols com autor (909 de 909) e Wikipédia en (Top scorers by season)).

### 2024/25

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- ESPN: 305 placares iguais, 0 diferentes.
- RSSSF: 306 placares iguais, 0 diferentes.
- Artilheiro: Cristiano Ronaldo (Al-Nassr), 25 (soma dos gols com autor (899 de 902) e Wikipédia en (Top scorers by season)).

### 2025/26

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- ESPN: 306 placares iguais, 0 diferentes.
- Artilheiro: Julián Quiñones (Al-Qadsiah de Khobar), 33 (soma dos gols com autor (921 de 921) e Wikipédia en (Top scorers by season)).
