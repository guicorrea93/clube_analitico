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
2012/13 a 2024/25; autores dos gols de 1999/00 a 2005/06; a lista de artilheiros `qattops.html`, de 1972/73 a
2003/04); ogol (competição "liga-catari", jogos de 2008/09 a 2025/26: `data/coleta/qat-1/ogol/` e
`data/cache/ogol-qat-1/`); Wikipédia em inglês (títulos por clube, artilheiros, a identidade dos clubes e, como
terceira fonte, as temporadas 2003/04, 2009/10, 2010/11, 2011/12, 2016/17 e 2025/26, em `data/coleta/qat-1/wikipedia/`).
Pendência de fonte de 25/12/2026: o site da liga (qsl.qa, "Doha Bank Stars League Archive", `baixar_qsl.py`, em
`data/coleta/qat-1/qsl/`): de 2008/09 em diante o campeão, a tabela e os 20 primeiros artilheiros de cada temporada
(em 18 das 18 o campeão e o vice iguais aos do pacote), e os jogos de 2010/11 e 2011/12 rodada a rodada, com a data e a
hora local; o transfermarkt (`baixar_tm_gols.py`, em `data/coleta/qat-1/transfermarkt/`, 2011/12 em diante): o
calendário (2ª fonte dos jogos de 2011/12) e os autores dos gols das rodadas (6782 gols, 2027 jogos). A ESPN não
tem a liga.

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
1991/92 e 3 de 1995/96 em diante; diferenças em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF, o perdedor
do desempate e o perdedor da repescagem contra a 2ª divisão ("NB: ... relegated" da página; só o Al-Markhiya em 2023/24). Datas de 2010/11: as do qsl.qa (o ogol dá a data da rodada; com mais de 3 dias de diferença, jogo
adiado, fica a do ogol). Datas (D-228, 25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 2 [Nov 25,26]",
"Round 1 [Dec 31, Jan 1]"; 1996/97, 1998/99 e 1999/00) fica sem data, com "data entre ... (a página dá só o intervalo)"
na observação (76 jogos; nenhuma outra fonte tem o dia desses jogos); o jogo "[later]" de 1999/00 fica sem data,
com "data desconhecida (a página: later, ...)". Autores dos gols do transfermarkt só onde somam o placar, lado a lado (gol contra com o clube
que ganhou o gol). Autores da RSSSF: a grafia do mesmo jogador no mesmo
clube vira uma só (`explicacoes.NOMES_JOGADOR`, revisão de 26/12/2026), o apelido entre aspas fica entre parênteses e, em
1996/97, entram os autores sem minuto. Artilheiro: até 2001/02 o publicado pela RSSSF (`qattops.html` e páginas das
temporadas, conferido com a Wikipédia en; sem 1973/74, 1976/77, 1977/78 e 1979/80); de 2002/03 a 2005/06 a soma dos gols
com autor (ao menos 95% dos gols com autor; o publicado diferente na observação; 2005/06 sem artilheiro pela D-75: a soma
e a Wikipédia não se conferem); de 2008/09 em diante a lista oficial do qsl.qa (a soma do transfermarkt e a Wikipédia
diferentes na observação; D-253); 2006/07 e 2007/08 sem artilheiro. Hora: a do Catar (o ogol dá a de Brasília;
conferida com o transfermarkt, 95% iguais em UTC); em 2010/11 e 2011/12 a hora e o estádio do qsl.qa nos jogos com a
mesma data e o mesmo placar (a hora da noite sem o "PM" ganha 12 h); nas rodadas 1 e 2 de 2009/10 (Ramadã, jogos às 21:00
e 23:00) a do qsl.qa onde o ogol troca a hora dos jogos do dia.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (temporadas com os jogos todos); os placares do ogol
contra os da RSSSF; o campeão em duas fontes.

**Edições sem jogos:** 32 (1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997/98).

**Resumo:** 3606 jogos, 8751 gols com autor (1969 da RSSSF, 6782 do transfermarkt), 43 temporadas com
artilheiro; sem cartões (o transfermarkt só tem os vermelhos; ficam fora).

**Faltam (sem fonte):** os jogos de 1963/64 a 1995/96 (só 1979/80 com o desempate do título) e de 1997/98, e 1996/97
com 4 rodadas (nem a Wikipédia en ou ar, nem o ogol, o transfermarkt ou o qsl.qa têm os jogos; o qsl.qa começa em
2008/09); o mando dos confrontos repetidos da RSSSF (2001/02 a 2006/07; nenhuma outra fonte tem os jogos); autores dos gols de 2006/07 a 2010/11 (o transfermarkt começa em 2011/12; o "Match
Summary" do qsl.qa é um PDF por jogo, não baixado).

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
| 1996/97 | sim | 9 | 17 | 42 | 33 | RSSSF | Al-Arabi de Doha | Al-Rayyan |
| 1997/98 | sim | 9 | 0 | 0 | 0 | nenhuma | Al-Gharafa | Al-Rayyan |
| 1998/99 | sim | 9 | 72 | 226 | 0 | RSSSF | Al-Wakrah | Al-Gharafa |
| 1999/00 | sim | 9 | 72 | 209 | 174 | RSSSF | Al-Sadd | Al-Rayyan |
| 2000/01 | sim | 9 | 72 | 228 | 205 | RSSSF | Al-Wakrah | Al-Arabi de Doha |
| 2001/02 | sim | 9 | 72 | 244 | 228 | RSSSF | Al-Gharafa | Qatar SC |
| 2002/03 | sim | 10 | 90 | 226 | 222 | RSSSF | Qatar SC | Al-Sadd |
| 2003/04 | sim | 10 | 90 | 317 | 312 | RSSSF | Al-Sadd | Qatar SC |
| 2004/05 | sim | 10 | 135 | 429 | 416 | RSSSF | Al-Gharafa | Al-Rayyan |
| 2005/06 | sim | 10 | 135 | 384 | 379 | RSSSF | Al-Sadd | Qatar SC |
| 2006/07 | sim | 10 | 135 | 367 | 0 | RSSSF | Al-Sadd | Al-Gharafa |
| 2007/08 | sim | 10 | 135 | 436 | 0 | RSSSF | Al-Gharafa | Al-Sadd |
| 2008/09 | sim | 10 | 135 | 423 | 0 | ogol | Al-Gharafa | Al-Sadd |
| 2009/10 | sim | 12 | 132 | 414 | 0 | ogol | Al-Gharafa | Al-Sadd |
| 2010/11 | sim | 12 | 133 | 388 | 0 | ogol | Al-Duhail | Al-Gharafa |
| 2011/12 | sim | 12 | 132 | 373 | 373 | ogol | Al-Duhail | El Jaish |
| 2012/13 | sim | 12 | 132 | 378 | 376 | ogol | Al-Sadd | Al-Duhail |
| 2013/14 | sim | 14 | 182 | 553 | 544 | ogol | Al-Duhail | El Jaish |
| 2014/15 | sim | 14 | 182 | 613 | 612 | ogol | Al-Duhail | Al-Sadd |
| 2015/16 | sim | 14 | 182 | 561 | 561 | ogol | Al-Rayyan | El Jaish |
| 2016/17 | sim | 14 | 182 | 570 | 566 | ogol | Al-Duhail | Al-Sadd |
| 2017/18 | sim | 12 | 132 | 475 | 469 | ogol | Al-Duhail | Al-Sadd |
| 2018/19 | sim | 12 | 132 | 429 | 420 | ogol | Al-Sadd | Al-Duhail |
| 2019/20 | sim | 12 | 132 | 350 | 350 | ogol | Al-Duhail | Al-Rayyan |
| 2020/21 | sim | 12 | 132 | 376 | 360 | ogol | Al-Sadd | Al-Duhail |
| 2021/22 | sim | 12 | 132 | 424 | 414 | ogol | Al-Sadd | Al-Duhail |
| 2022/23 | sim | 12 | 132 | 402 | 393 | ogol | Al-Duhail | Al-Arabi de Doha |
| 2023/24 | sim | 12 | 132 | 482 | 481 | ogol | Al-Sadd | Al-Rayyan |
| 2024/25 | sim | 12 | 132 | 442 | 442 | ogol | Al-Sadd | Al-Duhail |
| 2025/26 | sim | 12 | 132 | 438 | 421 | ogol | Al-Sadd | Al-Shamal |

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
- Artilheiro: Awodh Hassan (Qatar SC), 10.

### 1973/74

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1975/76

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Jamal Al-Khatib (Qatar SC), 8.

### 1976/77

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1977/78

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.

### 1978/79

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Hassan Mattar (Al-Sadd), 11.

### 1979/80

- Formato: pontos corridos (sem a tabela: só o jogo de desempate do título).
- Jogos: RSSSF.
- os dois primeiros empataram em pontos e o título foi decidido num jogo de desempate; a RSSSF não tem a tabela.

### 1980/81

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Hassan Mattar (Al-Sadd), 9.

### 1981/82

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Mansour Muftah (Al-Rayyan), 19.

### 1982/83

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Mansour Muftah (Al-Rayyan), 10.

### 1983/84

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Artilheiro: Mansour Muftah (Al-Rayyan), 7.

### 1984/85

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Artilheiro: Ahmed Yaqoub (Al-Arabi de Doha), 7.

### 1985/86

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Mansour Muftah (Al-Rayyan), 22.

### 1986/87

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Hassan Sabela (Al-Ahli de Doha), 9.

### 1987/88

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Hassan Jowhar (Al-Sadd), 11.

### 1988/89

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Farshad Pious (Al-Ahli de Doha), 9.

### 1989/90

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Marco Antonio (Al-Arabi de Doha), 10.

### 1990/91

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Mahmoud Soufi (Al-Gharafa), 10; Adel Khamis (Al-Gharafa), 10; Hassan Sabela (Al-Ahli de Doha), 10.

### 1991/92

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992/93

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Mubarak Mustafa (Al-Arabi de Doha), 9.

### 1993/94

- Formato: pontos corridos (sem jogos; a RSSSF só dá os dois primeiros da tabela).
- Jogos: nenhuma.

### 1994/95

- Formato: sem tabela nem jogos: só o campeão.
- Jogos: nenhuma.
- Artilheiro: Mohammed Salem Al-Enazi (Al-Rayyan), 9.

### 1995/96

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Al-Khor: +1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Artilheiro: Richard Owebukeri (Al-Arabi de Doha), 16.

### 1996/97

- Formato: pontos corridos, 9 clubes (jogos incompletos).
- Jogos: RSSSF.
- 4 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Artilheiro: Mubarak Mustafa (Al-Arabi de Doha), 11; Albouri La (Al-Ahli de Doha), 11.

### 1997/98

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Al-Gharafa: -3 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1998/99

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- 34 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Artilheiro: Fabrice Akwa (Al-Wakrah), 11.

### 1999/00

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- 38 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Artilheiro: Mohammed Salem Al-Enazi (Al-Rayyan), 14.

### 2000/01

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- Artilheiro: Mamoun Diop (Al-Wakrah), 14.

### 2001/02

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 6 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- Artilheiro: Rashid Amran (Al-Gharafa), 16.

### 2002/03

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 10 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
- Qatar SC: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Artilheiro: Rachid Rouki (Al-Khor), 15.

### 2003/04

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a RSSSF repete o mandante em 16 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável.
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
- Artilheiro: Magno Alves (Umm Salal), 25.

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Al-Gharafa x Al-Khor (2009-09-12): corrigido: o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 1) dá 23:00.
- Al-Khor x Al-Sailiya (2009-09-18): corrigido: o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 23:00.
- Al-Sadd x Al-Ahli de Doha (2009-09-18): corrigido: o ogol dá 23:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 21:00.
- Al-Kharaitiyat x Al-Rayyan (2009-09-19): corrigido: o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 23:00.
- Qatar SC x Al-Arabi de Doha (2009-09-19): corrigido: o ogol dá 23:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 21:00.
- Al-Kharaitiyat x Al-Sadd (2009-09-25): corrigido: o ogol dá o Al-Kharaitiyat mandante; a RSSSF (qat2010) e a tabela de resultados da Wikipédia en (2009–10 Qatar Stars League) dão Al-Sadd 1-1 Al-Kharaitiyat (o Al-Kharaitiyat 0-2 Al-Sadd é o do returno).
- Al-Sailiya x Al-Kharaitiyat (2009-11-23): corrigido: o ogol dá o Al-Sailiya mandante nos dois jogos do par (23/11/2009 e 20/02/2010); o site da liga (qsl.qa, arquivo 2009/2010, Week 8: Al Kharaitiyat 1 - 1 Al Sailiya) e a tabela de resultados da Wikipédia en (2009–10 Qatar Stars League) (KHA_SAI 1–1, SAI_KHA 0–0) dão o Al-Kharaitiyat mandante no 1-1; a RSSSF (qat2010) dá o mando ao contrário nos dois jogos.
- Al-Wakrah x Qatar SC: placar da RSSSF (o ogol dá 1-1).
- Al-Sailiya x Umm Salal: placar da RSSSF (o ogol dá 0-2).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 129 placares iguais, 2 diferentes.
- Diferenças: 2009-11-23 Al-Kharaitiyat 1-1 Al-Sailiya (RSSSF 0-0); 2010-02-20 Al-Sailiya 0-0 Al-Kharaitiyat (RSSSF 1-1).
- Artilheiro: Evraldo De Pereira (Cabore) (Al-Arabi de Doha), 21; Younus Mahmoud Khalaf (Al-Gharafa), 21.

### 2010/11

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Al-Ahli de Doha x Al-Gharafa (2010-09-15): corrigido: jogo adiado da rodada 1: o ogol dá 15/09/2010, a data da rodada; o site da liga (qsl.qa, arquivo 2010/2011, Week 1: 2010-11-14 17:30 Al Ahli 1-7 Al Gharafa) e o transfermarkt (gesamtspielplan QSL 2010: Sun 14/11/10 Al-Ahli SC 1:7 Al-Gharafa) dão 14/11/2010.
- Al-Khor x Qatar SC (2010-09-20): corrigido: o ogol dá 2-5; a tabela de resultados da Wikipédia en (2010–11 Qatar Stars League) dá 3-5, e com ele o Al-Khor e o Qatar SC fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada).
- Qatar SC x Al-Khor (2011-02-13): corrigido: o ogol dá 13/02/2011, a data da rodada 13; o site da liga (qsl.qa, arquivo 2010/2011, Week 13: 2011-03-13 18:00 Qatar SC 3-1 Al Khor, listado entre os jogos de 12/03 e de 18/03) dá 13/03/2011 (jogo adiado?); sem 3ª fonte, fica a do site da liga.
- 61 datas do site da liga (qsl.qa) no lugar das do ogol; o ogol dá quase sempre uma data só para a rodada inteira (13 das 22 rodadas com todos os jogos no mesmo dia; o Al-Sadd x Al-Sailiya da rodada 13 no mesmo dia de dois jogos dos dois clubes na rodada 12); o site da liga (qsl.qa, arquivo da temporada 2010/2011, rodada a rodada) dá a data e a hora de cada jogo, com os 133 placares e mandos iguais aos do pacote. Entra a data do qsl.qa até 3 dias da do ogol (a mesma semana); com mais (jogo adiado), ou quando o qsl.qa põe o mesmo clube em dois jogos no mesmo dia, fica a do ogol, com a do qsl.qa na observação. Conferência em 2011/12 (já corrigida a data do Qatar SC x El Jaish): das 132 datas do qsl.qa, 128 iguais às do ogol e do transfermarkt; as outras 4 são de jogos adiados ou remarcados (o Al-Sadd 4-1 Al-Arabi de 16/01/2012 e o Al-Duhail 0-1 Al-Sadd de 20/11/2011, confirmados pela Wikipédia en, "2011–12 Al Sadd SC season", com a ficha do Soccerway, aparecem no qsl.qa em 23/10 e 29/11/2011; o Al-Wakrah x Al-Kharaitiyat e o Al-Rayyan x Al-Gharafa da rodada 7, em 28 e 29/11); em 2011/12 o qsl.qa ainda dá o Al-Ahli mandante contra o Al-Arabi (12/01/2012; o ogol, o transfermarkt e a Wikipédia dão o Al-Arabi) e Al-Ahli 0-1 El Jaish (09/03/2012; o ogol, o transfermarkt e a tabela da RSSSF dão 0-2); ficam as do ogol: Al-Rayyan x Al-Sadd (ogol 2011-02-05, qsl.qa 2011-03-02); Al-Ahli de Doha x Al-Sadd (ogol 2011-03-05, qsl.qa 2011-03-02); Al-Ahli de Doha x Al-Wakrah (ogol 2011-03-23, qsl.qa 2011-03-27).
- hora e estádio do site da liga (qsl.qa) em 130 jogos (com a mesma data e o mesmo placar; em 5 a hora do ogol era outra).
- Al-Ahli de Doha e Al-Sailiya empataram em pontos no fim da tabela e jogaram o desempate do rebaixamento (Al-Ahli de Doha 1-0 Al-Sailiya); o Al-Sailiya caiu.
- Artilheiro: Younus Mahmoud Khalaf (Al-Gharafa), 15.

### 2011/12

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Qatar SC x El Jaish (2011-09-25): corrigido: o ogol dá 25/09/2011; o transfermarkt e o qsl.qa (Week 2, 24/09/11 20:30) dão 24/09/2011 (o dia seguinte nos jogos da noite).
- Umm Salal x Al-Ahli de Doha (2011-10-30): corrigido: o ogol dá Umm Salal 1-3 Al-Ahli (rodada 6) e Umm Salal 3-0 Al-Ahli (rodada 17), o Umm Salal mandante nos dois; o transfermarkt (gesamtspielplan 2011), o qsl.qa (Week 6, Al Ahli 3 - 1 Umm Salal, 30/10/2011) e a tabela de resultados da Wikipédia en (2011–12 Qatar Stars League) (AHL_UMM 3–1) dão o Al-Ahli mandante.
- Al-Gharafa x Al-Wakrah (2012-02-18): corrigido: o ogol dá 3-1; a tabela de resultados da Wikipédia en (2011–12 Qatar Stars League) dá 2-1, e com ele o Al-Gharafa e o Al-Wakrah fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada).
- hora e estádio do site da liga (qsl.qa) em 126 jogos (com a mesma data e o mesmo placar; em 10 a hora do ogol era outra).
- autores dos gols do transfermarkt (rodadas): 132 dos 132 jogos casados com os gols somando o placar.
- Artilheiro: Adriano (El Jaish), 19.

### 2012/13

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols do transfermarkt (rodadas): 131 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Sebastián Soria (Al-Duhail), 20.

### 2013/14

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 181 dos 182 jogos casados com os gols somando o placar.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Dioko Kaluyituka (Al-Ahli de Doha), 22.

### 2014/15

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols do transfermarkt (rodadas): 181 dos 182 jogos casados com os gols somando o placar.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Dioko Kaluyituka (Al-Ahli de Doha), 25.

### 2015/16

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 5 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols do transfermarkt (rodadas): 182 dos 182 jogos casados com os gols somando o placar.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Abderrazak Hamdallah (El Jaish), 21; Rodrigo Tabata (Al-Rayyan), 21.

### 2016/17

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Umm Salal x Al-Kharaitiyat (2016-11-04): corrigido: o ogol dá o Umm Salal mandante nos dois jogos do par (04/11/2016 e 04/02/2017); a RSSSF (qat2017) dá Al-Kharaitiyat 0-2 Umm Salal em 03/11/2016.
- autores dos gols do transfermarkt (rodadas): 180 dos 182 jogos casados com os gols somando o placar.
- RSSSF: 182 placares iguais, 0 diferentes.
- Artilheiro: Youssef El Arabi (Al-Duhail), 24.

### 2017/18

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 130 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 130 placares iguais, 0 diferentes.
- Artilheiro: Youssef El Arabi (Al-Duhail), 26.

### 2018/19

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols do transfermarkt (rodadas): 130 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Baghdad Bounedjah (Al-Sadd), 39.

### 2019/20

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 132 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Yacine Brahimi (Al-Rayyan), 15; Akram Afif (Al-Sadd), 15.

### 2020/21

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 126 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Baghdad Bounedjah (Al-Sadd), 21.

### 2021/22

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 128 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Michael Olunga (Al-Duhail), 24.

### 2022/23

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 130 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Michael Olunga (Al-Duhail), 22.

### 2023/24

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 131 dos 132 jogos casados com os gols somando o placar.
- o Al-Markhiya perdeu a repescagem contra o Al-Shahania (2ª divisão; Al-Markhiya 1-3 Al-Shahania) e caiu.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Akram Afif (Al-Sadd), 26.

### 2024/25

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols do transfermarkt (rodadas): 131 dos 132 jogos casados com os gols somando o placar.
- RSSSF: 132 placares iguais, 0 diferentes.
- Artilheiro: Róger Guedes (Al-Rayyan), 21.

### 2025/26

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Qatar SC 3-0 Al-Wakrah (2026-04-03), decidido fora de campo: jogo de 03/04/2026 marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá o 1-4 de campo, mas a tabela final da RSSSF e a da própria Wikipédia (Qatar SC 9-5-8, 34-32; Al-Wakrah 7-6-9, 32-36) só fecham com 3-0 para o Qatar SC.
- Al-Shamal 3-0 Qatar SC (2026-04-13), decidido fora de campo: jogo marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá 3-0 com a nota "Original match ended 0–2, but due to a regulatory violation by Qatar (fielding an ineligible foreign player), Al-Shamal's protest was accepted and the result was overturned to a 3–0 administrative win for Al-Shamal" (Al Jazeera, 19/04/2026).
- autores dos gols do transfermarkt (rodadas): 129 dos 132 jogos casados com os gols somando o placar.
- Artilheiro: Róger Guedes (Al-Rayyan), 21.
