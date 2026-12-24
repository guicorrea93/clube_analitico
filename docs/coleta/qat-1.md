# Campeonato Catariano (1ª divisão) — coleta de dados

Gerado por `python coleta/qat-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/qat-1/pacote/`.

**Edições:** 62, de 1963/64 a 2025/26 (escopo aprovado pelo Guilherme em 02/12/2026): as 9 de 1963/64 a 1971/72 não
oficiais (`oficial` = "não", só o campeão; RSSSF e Wikipédia) e as oficiais de 1972/73 em diante (Qatar League; Qatar
Stars League de 2009/10 em diante). 1974/75 sem campeonato (sem edição). Campeão: a lista da RSSSF (`qatchamp.html`),
igual à da Wikipédia em inglês ("Qatar Stars League", títulos por clube) nas 53 oficiais; nas não oficiais, a Wikipédia
dá ao Qatar SC os 5 títulos do Al-Oruba (1966/67 a 1970/71), e a RSSSF os conta à parte (ver Clubes). Vice: o 2º da
tabela da RSSSF (sem a página da temporada, só o campeão). Títulos oficiais: Al-Sadd 18, Al-Rayyan 8, Al-Duhail 8, Al-Arabi de Doha 7, Al-Gharafa 7, Qatar SC 3, Al-Wakrah 2.

**Fora do pacote:** as copas (Emir/Amir Cup, Crown Prince Cup, Sheikh Jassem/Qassim Cup, Qatar Cup, a "Golden Four" de
1995/96, o "Combined Tournament" da 1ª e da 2ª divisão de 2002/03 e 2003/04), a 2ª divisão e a repescagem contra ela.

**Fontes:** RSSSF (`data/coleta/qat-1/rsssf/`, pasta `tablesq/` do site: campeões de todos os anos; páginas de 1979/80,
1983/84, 1984/85, 1991/92, 1993/94 e de 1995/96 em diante; jogos de 1996/97 (4 rodadas), de 1998/99 a 2009/10 e de
2012/13 a 2024/25; autores dos gols de 1999/00 a 2005/06); ogol (competição "liga-catari", jogos de 2008/09 a 2025/26:
`data/coleta/qat-1/ogol/` e `data/cache/ogol-qat-1/`); Wikipédia em inglês (títulos por clube, a identidade dos clubes e,
como terceira fonte, as temporadas 2003/04, 2009/10, 2010/11, 2011/12, 2016/17 e 2025/26, em
`data/coleta/qat-1/wikipedia/`). A ESPN não tem a liga; o transfermarkt não foi baixado.

**Clubes:** 20. Nome atual, na grafia da Wikipédia em inglês, com hífen; homônimo de clube de outro país leva a
cidade (Al-Ahli de Doha, Al-Arabi de Doha, Al-Oruba de Doha). Identidade (escopo, 02/12): Al-Duhail = Lekhwiya =
Al-Shorta (o El Jaish, que se juntou a ele em 2017, fica separado); Qatar SC = Al-Esteqlal; Al-Gharafa = Al-Ittihad. Do
agente, pelos artigos dos clubes: Al-Khor = Al-Taawun; Al-Markhiya = Al-Ittifaq; Al-Oruba ≠ Qatar SC (a fusão de 1972
com o Al-Nasour fez um clube novo; decisão do Guilherme de 15/12, D-29 a). Regras em `coleta/qat-1/clubes_qat.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação. Jogos: da
RSSSF até 2007/08 e do ogol de 2008/09 em diante; o ogol e a RSSSF são casados pelo par de clubes e pela data mais perto
(o par se repete nos três turnos de 2004/05 a 2008/09); onde os dois discordam, fica o placar que fecha a tabela da RSSSF,
e a data da RSSSF quando a do ogol é a do dia seguinte. Correções com prova em `coleta/qat-1/explicacoes.py`. Jogos de
desempate: o do título de 1979/80 (Al-Sadd 1-0 Al-Arabi) e o do rebaixamento de 2010/11 (Al-Ahli 1-0 Al-Siliya), em
fases próprias. Classificação: a tabela da RSSSF, com o campeão em cima. Pontos por vitória tirados da tabela: 2 até
1991/92 e 3 de 1995/96 em diante; diferenças em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF (e o perdedor
do desempate). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor. Hora: a do Catar (o ogol
dá a de Brasília; conferida com o transfermarkt, 95% iguais em UTC).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (temporadas com os jogos todos); os placares do ogol
contra os da RSSSF; o campeão em duas fontes.

**Edições sem jogos:** 32 (1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997/98).

**Resumo:** 3606 jogos, 1950 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Oficial | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|---|
| 1963/64 | não |  | 0 | 0 | 0 | nenhuma | Al-Maref | — |
| 1964/65 | não |  | 0 | 0 | 0 | nenhuma | Al-Maref | — |
| 1965/66 | não |  | 0 | 0 | 0 | nenhuma | Al-Maref | — |
| 1966/67 | não |  | 0 | 0 | 0 | nenhuma | Al-Oruba de Doha | — |
| 1967/68 | não |  | 0 | 0 | 0 | nenhuma | Al-Oruba de Doha | — |
| 1968/69 | não |  | 0 | 0 | 0 | nenhuma | Al-Oruba de Doha | — |
| 1969/70 | não |  | 0 | 0 | 0 | nenhuma | Al-Oruba de Doha | — |
| 1970/71 | não |  | 0 | 0 | 0 | nenhuma | Al-Oruba de Doha | — |
| 1971/72 | não |  | 0 | 0 | 0 | nenhuma | Al-Sadd | — |
| 1972/73 | sim |  | 0 | 0 | 0 | nenhuma | Qatar SC | — |
| 1973/74 | sim |  | 0 | 0 | 0 | nenhuma | Al-Sadd | — |
| 1975/76 | sim |  | 0 | 0 | 0 | nenhuma | Al-Rayyan | — |
| 1976/77 | sim |  | 0 | 0 | 0 | nenhuma | Qatar SC | — |
| 1977/78 | sim |  | 0 | 0 | 0 | nenhuma | Al-Rayyan | — |
| 1978/79 | sim |  | 0 | 0 | 0 | nenhuma | Al-Sadd | — |
| 1979/80 | sim |  | 1 | 1 | 0 | RSSSF | Al-Sadd | Al-Arabi de Doha |
| 1980/81 | sim |  | 0 | 0 | 0 | nenhuma | Al-Sadd | — |
| 1981/82 | sim |  | 0 | 0 | 0 | nenhuma | Al-Rayyan | — |
| 1982/83 | sim |  | 0 | 0 | 0 | nenhuma | Al-Arabi de Doha | — |
| 1983/84 | sim | 7 | 0 | 0 | 0 | nenhuma | Al-Rayyan | Al-Ahli de Doha |
| 1984/85 | sim | 7 | 0 | 0 | 0 | nenhuma | Al-Arabi de Doha | Qatar SC |
| 1985/86 | sim |  | 0 | 0 | 0 | nenhuma | Al-Rayyan | — |
| 1986/87 | sim |  | 0 | 0 | 0 | nenhuma | Al-Sadd | — |
| 1987/88 | sim |  | 0 | 0 | 0 | nenhuma | Al-Sadd | — |
| 1988/89 | sim |  | 0 | 0 | 0 | nenhuma | Al-Sadd | — |
| 1989/90 | sim |  | 0 | 0 | 0 | nenhuma | Al-Rayyan | — |
| 1990/91 | sim |  | 0 | 0 | 0 | nenhuma | Al-Arabi de Doha | — |
| 1991/92 | sim | 9 | 0 | 0 | 0 | nenhuma | Al-Gharafa | Qatar SC |
| 1992/93 | sim |  | 0 | 0 | 0 | nenhuma | Al-Arabi de Doha | — |
| 1993/94 | sim |  | 0 | 0 | 0 | nenhuma | Al-Arabi de Doha | Al-Rayyan |
| 1994/95 | sim |  | 0 | 0 | 0 | nenhuma | Al-Rayyan | — |
| 1995/96 | sim | 9 | 0 | 0 | 0 | nenhuma | Al-Arabi de Doha | Al-Rayyan |
| 1996/97 | sim | 9 | 17 | 42 | 16 | RSSSF | Al-Arabi de Doha | Al-Rayyan |
| 1997/98 | sim | 9 | 0 | 0 | 0 | nenhuma | Al-Gharafa | Al-Rayyan |
| 1998/99 | sim | 9 | 72 | 226 | 0 | RSSSF | Al-Wakrah | Al-Gharafa |
| 1999/00 | sim | 9 | 72 | 209 | 174 | RSSSF | Al-Sadd | Al-Rayyan |
| 2000/01 | sim | 9 | 72 | 228 | 205 | RSSSF | Al-Wakrah | Al-Arabi de Doha |
| 2001/02 | sim | 9 | 72 | 244 | 228 | RSSSF | Al-Gharafa | Qatar SC |
| 2002/03 | sim | 10 | 90 | 226 | 222 | RSSSF | Qatar SC | Al-Sadd |
| 2003/04 | sim | 10 | 90 | 318 | 310 | RSSSF | Al-Sadd | Qatar SC |
| 2004/05 | sim | 10 | 135 | 429 | 416 | RSSSF | Al-Gharafa | Al-Rayyan |
| 2005/06 | sim | 10 | 135 | 384 | 379 | RSSSF | Al-Sadd | Qatar SC |
| 2006/07 | sim | 10 | 135 | 367 | 0 | RSSSF | Al-Sadd | Al-Gharafa |
| 2007/08 | sim | 10 | 135 | 436 | 0 | RSSSF | Al-Gharafa | Al-Sadd |
| 2008/09 | sim | 10 | 135 | 423 | 0 | ogol | Al-Gharafa | Al-Sadd |
| 2009/10 | sim | 12 | 132 | 414 | 0 | ogol | Al-Gharafa | Al-Sadd |
| 2010/11 | sim | 12 | 133 | 388 | 0 | ogol | Al-Duhail | Al-Gharafa |
| 2011/12 | sim | 12 | 132 | 373 | 0 | ogol | Al-Duhail | El Jaish |
| 2012/13 | sim | 12 | 132 | 378 | 0 | ogol | Al-Sadd | Al-Duhail |
| 2013/14 | sim | 14 | 182 | 553 | 0 | ogol | Al-Duhail | El Jaish |
| 2014/15 | sim | 14 | 182 | 613 | 0 | ogol | Al-Duhail | Al-Sadd |
| 2015/16 | sim | 14 | 182 | 561 | 0 | ogol | Al-Rayyan | El Jaish |
| 2016/17 | sim | 14 | 182 | 570 | 0 | ogol | Al-Duhail | Al-Sadd |
| 2017/18 | sim | 12 | 132 | 475 | 0 | ogol | Al-Duhail | Al-Sadd |
| 2018/19 | sim | 12 | 132 | 429 | 0 | ogol | Al-Sadd | Al-Duhail |
| 2019/20 | sim | 12 | 132 | 350 | 0 | ogol | Al-Duhail | Al-Rayyan |
| 2020/21 | sim | 12 | 132 | 376 | 0 | ogol | Al-Sadd | Al-Duhail |
| 2021/22 | sim | 12 | 132 | 424 | 0 | ogol | Al-Sadd | Al-Duhail |
| 2022/23 | sim | 12 | 132 | 402 | 0 | ogol | Al-Duhail | Al-Arabi de Doha |
| 2023/24 | sim | 12 | 132 | 482 | 0 | ogol | Al-Sadd | Al-Rayyan |
| 2024/25 | sim | 12 | 132 | 442 | 0 | ogol | Al-Sadd | Al-Duhail |
| 2025/26 | sim | 12 | 132 | 438 | 0 | ogol | Al-Sadd | Al-Shamal |

## Conferência e observações, edição a edição

### 1963/64

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1964/65

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1965/66

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1966/67

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1967/68

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1968/69

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1969/70

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1970/71

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1971/72

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1972/73

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1973/74

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1975/76

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1976/77

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1977/78

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1978/79

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1979/80

- Formato: pontos corridos (sem a tabela: só o jogo de desempate do título).
- Jogos: RSSSF.
- os dois primeiros empataram em pontos e o título foi decidido num jogo de desempate; a RSSSF não tem a tabela.

### 1980/81

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1981/82

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1982/83

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1983/84

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1984/85

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1985/86

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1986/87

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1987/88

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1988/89

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1989/90

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1990/91

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1991/92

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992/93

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1993/94

- Formato: pontos corridos (sem jogos; a RSSSF só dá os dois primeiros da tabela).
- Jogos: nenhuma.

### 1994/95

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1995/96

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Al-Khor: +1 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1996/97

- Formato: pontos corridos, 9 clubes (jogos incompletos).
- Jogos: RSSSF.

### 1997/98

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Al-Gharafa: -3 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1998/99

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.

### 1999/00

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.

### 2000/01

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.

### 2001/02

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 6 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.

### 2002/03

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 10 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- Qatar SC: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Artilheiro: Fabrice Akwa (Qatar SC), 12.

### 2003/04

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Os jogos da RSSSF dão ao Al-Sadd 1 gol marcado a mais (39) e ao Al-Khor 1 gol sofrido a mais (26) do que a tabela da RSSSF e a da Wikipédia en (38 e 25): deve ser um dos dois Al-Sadd x Al-Khor (2-0 em 17/10/2003, com os autores, e 3-0 em 05/02/2004, sem eles; a RSSSF dá o Al-Sadd mandante nos dois). Sem outra fonte com os jogos, ficam os da RSSSF.
- a RSSSF repete o mandante em 16 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- Diferenças: tabela, Al-Sadd: RSSSF {'jogos': 18, 'vitorias': 13, 'empates': 3, 'derrotas': 2, 'gols_pro': 38, 'gols_contra': 10}, jogos {'jogos': 18, 'vitorias': 13, 'empates': 3, 'derrotas': 2, 'gols_pro': 39, 'gols_contra': 10}; tabela, Al-Khor: RSSSF {'jogos': 18, 'vitorias': 6, 'empates': 6, 'derrotas': 6, 'gols_pro': 30, 'gols_contra': 25}, jogos {'jogos': 18, 'vitorias': 6, 'empates': 6, 'derrotas': 6, 'gols_pro': 30, 'gols_contra': 26}.
- Artilheiro: Gabriel Batistuta (Al-Arabi de Doha), 25.

### 2004/05

- Formato: pontos corridos, 10 clubes, 27 rodadas (três turnos).
- Jogos: RSSSF.
- a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- Artilheiro: Sonny Anderson (Al-Rayyan), 24.

### 2005/06

- Formato: pontos corridos, 10 clubes, 27 rodadas (três turnos).
- Jogos: RSSSF.
- a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- Artilheiro: Sebastián Súria (Qatar SC), 19; Younes Mahmoud (Al-Khor), 19.

### 2006/07

- Formato: pontos corridos, 10 clubes, 27 rodadas (três turnos).
- Jogos: RSSSF.
- a RSSSF repete o mandante em 17 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.

### 2007/08

- Formato: pontos corridos, 10 clubes, 27 rodadas (três turnos).
- Jogos: RSSSF.

### 2008/09

- Formato: pontos corridos, 10 clubes, 27 rodadas (três turnos).
- Jogos: ogol.
- Qatar SC x Al-Khor: placar da RSSSF (o ogol dá 2-0).
- RSSSF: 134 placares iguais, 0 diferentes.

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Al-Kharaitiyat x Al-Sadd (2009-09-25): corrigido: o ogol dá o Al-Kharaitiyat mandante; a RSSSF (qat2010) e a tabela de resultados da Wikipédia en (2009–10 Qatar Stars League) dão Al-Sadd 1-1 Al-Kharaitiyat (o Al-Kharaitiyat 0-2 Al-Sadd é o do returno).
- Al-Wakrah x Qatar SC: placar da RSSSF (o ogol dá 1-1).
- Al-Sailiya x Umm Salal: placar da RSSSF (o ogol dá 0-2).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 130 placares iguais, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Al-Khor x Qatar SC (2010-09-20): corrigido: o ogol dá 2-5; a tabela de resultados da Wikipédia en (2010–11 Qatar Stars League) dá 3-5, e com ele o Al-Khor e o Qatar SC fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada).
- Al-Sadd x Al-Sailiya (2011-02-05): divergência: o ogol dá este jogo na rodada 12 (7 jogos; a 13 tem 5), no mesmo dia do Al-Sailiya 0-2 Al-Duhail e do Al-Rayyan 1-1 Al-Sadd: deve ser da rodada 13, com outra data; sem outra fonte com a data (a RSSSF não tem os jogos desta temporada), fica a do ogol.
- Al-Ahli de Doha e Al-Sailiya empataram em pontos no fim da tabela e jogaram o desempate do rebaixamento (Al-Ahli de Doha 1-0 Al-Sailiya); o Al-Sailiya caiu.

### 2011/12

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Al-Gharafa x Al-Wakrah (2012-02-18): corrigido: o ogol dá 3-1; a tabela de resultados da Wikipédia en (2011–12 Qatar Stars League) dá 2-1, e com ele o Al-Gharafa e o Al-Wakrah fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada).

### 2012/13

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 132 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 5 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Umm Salal x Al-Kharaitiyat (2016-11-04): corrigido: o ogol dá o Umm Salal mandante nos dois jogos do par (04/11/2016 e 04/02/2017); a RSSSF (qat2017) dá Al-Kharaitiyat 0-2 Umm Salal em 03/11/2016.
- RSSSF: 182 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 130 placares iguais, 0 diferentes.

### 2018/19

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 132 placares iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Qatar SC 3-0 Al-Wakrah (2026-04-03), decidido fora de campo: jogo de 03/04/2026 marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá o 1-4 de campo, mas a tabela final da RSSSF e a da própria Wikipédia (Qatar SC 9-5-8, 34-32; Al-Wakrah 7-6-9, 32-36) só fecham com 3-0 para o Qatar SC.
- Al-Shamal 3-0 Qatar SC (2026-04-13), decidido fora de campo: jogo marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá 3-0 com a nota "Original match ended 0–2, but due to a regulatory violation by Qatar (fielding an ineligible foreign player), Al-Shamal's protest was accepted and the result was overturned to a 3–0 administrative win for Al-Shamal" (Al Jazeera, 19/04/2026).
