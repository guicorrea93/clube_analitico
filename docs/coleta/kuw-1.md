# Campeonato Kuwaitiano (1ª divisão) — coleta de dados

Gerado por `python coleta/kuw-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/kuw-1/pacote/`.

**Edições:** 64. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1961/62 a 2025/26, as 64 edições da lista
de campeões da RSSSF; 1990/91 não houve, pela Guerra do Golfo; 2026/27, em andamento, fica de fora). De 1961/62 a
1982/83 só a tabela final e os desempates do título (1963/64, 1971/72 e 1980/81); jogos de 1983/84 em diante, onde a
RSSSF ou o ogol têm. Temporadas em fases: 1991/92, 1993/94, 1995/96, 1996/97, 1998/99, 1999/2000, 2003/04, 2004/05 e
2020/21 (grupos, segunda fase, mata-mata) e 2022/23 a 2025/26 (fase regular, depois o grupo do título e o do
rebaixamento com os pontos acumulados). Campeão: a lista da RSSSF (`kuwchamp.html`, igual à da Wikipédia); vice: o 2º
da tabela ou o vencido da final. Títulos: Al-Kuwait 21, Al-Arabi de Kuwait City 17, Al-Qadsia de Kuwait City 17, Al-Salmiya 4, Kazma 4, Al-Jahra 1.

**Fora do pacote:** as copas (Emir Cup, Crown Prince Cup, Federation Cup, Super Cup, Kharafi Cup), a repescagem contra a
2ª divisão, a 2ª divisão ("Division 1"; em 2020/21, a "First League" dos 5 últimos da fase de classificação), a
repescagem interna do rebaixamento de 1977/78 (o escopo só traz os desempates do título antes de 1983/84) e a liga não
oficial de 1953 a 1961.

**Fontes:** RSSSF (`data/coleta/kuw-1/rsssf/`, pasta `tablesk/`: uma página por temporada, duas por década de 1961/62 a
1978/79; a tabela final em todas, as rodadas com as datas de 1983/84 em diante, menos 1992/93, 1994/95, 1997/98, 2010/11,
2011/12, 2025/26 e as primeiras fases de 1991/92, 1993/94, 1995/96 e 1996/97; os autores dos gols de 1999/2000 a 2005/06);
ogol (competição "liga-do-kuwait", jogos de 2004/05 em diante, `data/coleta/kuw-1/ogol/` e `data/cache/ogol-kuw-1/`);
Wikipédia em inglês (artigos das temporadas, com a tabela de 1961/62 a 1973/74 e de 1983/84 em diante e a matriz de
resultados em 2012/13, 2024/25 e 2025/26; os artigos dos clubes, em `data/coleta/kuw-1/wikipedia/`). Pendências de
fonte (26/12/2026): Soccerway (`coleta/kuw-1/soccerway.py`, `data/coleta/kuw-1/soccerway/`: os resultados de 2014/15,
2015/16, 2018/19, 2021/22 e 2022/23, segunda fonte do mando nos pares com os dois jogos com o mesmo mando na RSSSF) e
os calendários antigos do goalzz e do kooora pelo Web Archive (`coleta/kuw-1/kooora.py` e `baixar_kooora.py`,
`data/cache/goalzz-kuw-1/`: os autores dos gols de 14 jogos de 2002/03 e 2003/04 que a RSSSF não tem; a tabela
de 2001/02). O transfermarkt não tem a liga do Kuwait (só a Copa da AFC); as fichas do ogol vêm sem os gols; a
Wikipédia em árabe não tem os jogos; o site da federação (kfa.org.kw) não guarda resultados. Do goalzz e do kooora o
Web Archive só guardou a tabela final das temporadas de 1961/62 a 2001/02 (sem os jogos); os calendários do kooora de
2006/07 a 2009/10 têm os autores, mas com os nomes em árabe (não entram).

**Clubes:** 19, todos do Kuwait. Nome na grafia da Wikipédia em inglês, com a cidade quando o nome árabe é comum
(Al-Arabi de Kuwait City, Al-Qadsia de Kuwait City, Al-Nasr de Jleeb Al-Shuyoukh, Al-Shabab de Ahmadi, Al-Yarmouk de
Mishref, Al-Tadamon de Farwaniya, Al-Sahel de Abu Halifa, Al-Shorta de Kuwait City). Identidade pela regra D-29 a, pelos
artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a da RSSSF pelos números (motivos no
`coleta/kuw-1/clubes_kuw.py`): Al-Arabi = Al-Uruba; Al-Qadsia = Al-Jazira; Al-Jahra = Al-Shuhada (renomeados antes da
liga); o Al-Tadamon da falência de 2015/16 continua o mesmo (jogou as copas daquela temporada); os times de colégio, de faculdade e da
polícia de 1961/62 a 1963/64 (Thanwit Al-Shoike, Thanwit Kifan, Al-Kalia Al-Saneia, Al-Shorta) são clubes à parte.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2015/16: um 0-3 dado aos dois clubes); jogo dado sem
placar com vencedor é W.O. (`wo_m`/`wo_v`, sem gols; 2003/04, Al-Shabab de Ahmadi x Al-Tadamon; D-59, D-229, RC5-651); jogo abandonado
sem o resultado mantido fica de fora (o resto do jogo, quando jogado depois, entra com o placar final). Jogos: a RSSSF; o
ogol em 2010/11, 2011/12 e 2025/26 (a RSSSF só tem as tabelas) e para conferir. Correções com prova em
`coleta/kuw-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o
mata-mata e depois cada fase, pela posição no grupo (os números somam as fases de grupos), ou as tabelas finais dos grupos
do título e do rebaixamento (2022/23 a 2025/26). Pontos por vitória tirados da tabela (2 até 1982/83, 3 depois).
Rebaixado: o marcado na tabela ou na página; quem caiu na fase de classificação e subiu na mesma temporada fica sem a
marca, com a nota (D-323: 2020/21 Al-Tadamon e Al-Yarmouk, pela First League; como 1999/00 Al-Arabi e Al-Nasr); o salvo
pela ampliação da liga fica sem a marca, com a nota
(2012/13, 2017/18, 2019/20, 2025/26). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.
Hora (só em 2025/26): a do Kuwait (o ogol dá a de Brasília; conferida com o Soccerway, 102 de 102 iguais em UTC).
Datas (D-228, 25/12/2026): o jogo da rodada de vários dias da RSSSF ("Round 1 [Jan 30,31]") fica sem data, com "data
entre ... (a página dá só o intervalo)" na observação: 147 jogos de 1998/99 e 1999/00 (nenhuma outra fonte tem
esses anos). Mando: o par com os dois jogos com o mesmo mando na RSSSF fica com o mando do ogol, do Soccerway ou da
matriz da Wikipédia quando uma delas dá o jogo invertido; quando o ogol e o Soccerway também dão os dois jogos com o
mesmo mando, fica como na lista, com a nota.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 22 (1961/62, 1962/63, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1981/82, 1982/83, 1992/93, 1994/95, 1997/98).

**Resumo:** 3885 jogos, 1602 gols com autor; sem cartões (só o calendário arquivado do kooora de 2009/10 os tem, com
os nomes em árabe).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1961/62 | 7 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1962/63 | 6 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1963/64 | 6 | 1 | 3 | 0 | RSSSF | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1964/65 | 6 | 0 | 0 | 0 | nenhuma | Al-Kuwait | Al-Qadsia de Kuwait City |
| 1965/66 | 6 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1966/67 | 6 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1967/68 | 6 | 0 | 0 | 0 | nenhuma | Al-Kuwait | Al-Arabi de Kuwait City |
| 1968/69 | 6 | 0 | 0 | 0 | nenhuma | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 1969/70 | 6 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Kuwait |
| 1970/71 | 6 | 0 | 0 | 0 | nenhuma | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 1971/72 | 7 | 1 | 1 | 0 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 1972/73 | 7 | 0 | 0 | 0 | nenhuma | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 1973/74 | 7 | 0 | 0 | 0 | nenhuma | Al-Kuwait | Al-Arabi de Kuwait City |
| 1974/75 | 8 | 0 | 0 | 0 | nenhuma | Al-Qadsia de Kuwait City | Al-Kuwait |
| 1975/76 | 8 | 0 | 0 | 0 | nenhuma | Al-Qadsia de Kuwait City | Al-Kuwait |
| 1976/77 | 8 | 0 | 0 | 0 | nenhuma | Al-Kuwait | Al-Qadsia de Kuwait City |
| 1977/78 | 8 | 0 | 0 | 0 | nenhuma | Al-Qadsia de Kuwait City | Kazma |
| 1978/79 | 8 | 0 | 0 | 0 | nenhuma | Al-Kuwait | Al-Arabi de Kuwait City |
| 1979/80 | 14 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1980/81 | 14 | 1 | 5 | 0 | RSSSF | Al-Salmiya | Al-Arabi de Kuwait City |
| 1981/82 | 14 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 1982/83 | 14 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Kazma |
| 1983/84 | 14 | 182 | 531 | 0 | RSSSF | Al-Arabi de Kuwait City | Al-Salmiya |
| 1984/85 | 14 | 182 | 512 | 0 | RSSSF | Al-Arabi de Kuwait City | Al-Kuwait |
| 1985/86 | 7 | 42 | 98 | 0 | RSSSF | Kazma | Al-Qadsia de Kuwait City |
| 1986/87 | 8 | 56 | 123 | 0 | RSSSF | Kazma | Al-Arabi de Kuwait City |
| 1987/88 | 8 | 56 | 146 | 0 | RSSSF | Al-Arabi de Kuwait City | Al-Kuwait |
| 1988/89 | 8 | 56 | 101 | 0 | RSSSF | Al-Arabi de Kuwait City | Kazma |
| 1989/90 | 8 | 84 | 154 | 0 | RSSSF | Al-Jahra | Al-Arabi de Kuwait City |
| 1991/92 | 14 | 6 | 10 | 2 | RSSSF | Al-Qadsia de Kuwait City | Al-Yarmouk de Mishref |
| 1992/93 | 8 | 0 | 0 | 0 | nenhuma | Al-Arabi de Kuwait City | Al-Salmiya |
| 1993/94 | 8 | 2 | 4 | 0 | RSSSF | Kazma | Al-Qadsia de Kuwait City |
| 1994/95 | 14 | 0 | 0 | 0 | nenhuma | Al-Salmiya | Al-Qadsia de Kuwait City |
| 1995/96 | 14 | 12 | 40 | 23 | RSSSF | Kazma | Al-Salmiya |
| 1996/97 | 13 | 6 | 12 | 0 | RSSSF | Al-Arabi de Kuwait City | Al-Nasr de Jleeb Al-Shuyoukh |
| 1997/98 | 14 | 0 | 0 | 0 | nenhuma | Al-Salmiya | Kazma |
| 1998/99 | 14 | 151 | 430 | 5 | RSSSF | Al-Qadsia de Kuwait City | Al-Tadamon de Farwaniya |
| 1999/00 | 14 | 177 | 521 | 298 | RSSSF | Al-Salmiya | Al-Qadsia de Kuwait City |
| 2000/01 | 8 | 56 | 131 | 131 | RSSSF | Al-Kuwait | Al-Salmiya |
| 2001/02 | 8 | 56 | 161 | 156 | RSSSF | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 2002/03 | 8 | 56 | 156 | 22 | RSSSF | Al-Qadsia de Kuwait City | Al-Arabi de Kuwait City |
| 2003/04 | 14 | 103 | 269 | 248 | RSSSF | Al-Qadsia de Kuwait City | Al-Salmiya |
| 2004/05 | 14 | 103 | 312 | 292 | RSSSF | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2005/06 | 14 | 182 | 518 | 423 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2006/07 | 8 | 57 | 157 | 2 | RSSSF | Al-Kuwait | Kazma |
| 2007/08 | 9 | 72 | 192 | 0 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2008/09 | 8 | 84 | 203 | 0 | RSSSF | Al-Qadsia de Kuwait City | Kazma |
| 2009/10 | 8 | 84 | 243 | 0 | RSSSF | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2010/11 | 8 | 84 | 214 | 0 | ogol | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2011/12 | 8 | 84 | 221 | 0 | ogol | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2012/13 | 8 | 84 | 213 | 0 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2013/14 | 14 | 182 | 552 | 0 | RSSSF | Al-Qadsia de Kuwait City | Al-Kuwait |
| 2014/15 | 14 | 182 | 578 | 0 | RSSSF | Al-Kuwait | Al-Arabi de Kuwait City |
| 2015/16 | 13 | 156 | 484 | 0 | RSSSF | Al-Qadsia de Kuwait City | Al-Salmiya |
| 2016/17 | 15 | 210 | 640 | 0 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2017/18 | 8 | 84 | 279 | 0 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2018/19 | 10 | 90 | 263 | 0 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2019/20 | 10 | 90 | 263 | 0 | RSSSF | Al-Kuwait | Al-Qadsia de Kuwait City |
| 2020/21 | 15 | 195 | 545 | 0 | RSSSF | Al-Arabi de Kuwait City | Al-Qadsia de Kuwait City |
| 2021/22 | 10 | 90 | 253 | 0 | RSSSF | Al-Kuwait | Kazma |
| 2022/23 | 10 | 132 | 422 | 0 | RSSSF | Al-Kuwait | Al-Arabi de Kuwait City |
| 2023/24 | 10 | 132 | 400 | 0 | RSSSF | Al-Kuwait | Al-Arabi de Kuwait City |
| 2024/25 | 10 | 111 | 356 | 0 | RSSSF | Al-Kuwait | Al-Arabi de Kuwait City |
| 2025/26 | 10 | 111 | 282 | 0 | ogol | Al-Kuwait | Al-Arabi de Kuwait City |

## Conferência e observações, edição a edição

### 1961/62

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a liga tinha times de colégio, de faculdade e da polícia (Thanwit Al-Shoike, Thanwit Kifan, Al-Kalia Al-Saneia, Al-Shorta); "since 1963/64 only 'proper' sports or football clubs were represented" (RSSSF).

### 1962/63

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1963/64

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.

### 1964/65

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1965/66

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1966/67

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1967/68

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1968/69

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1969/70

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1970/71

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1971/72

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.

### 1972/73

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1973/74

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1974/75

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1975/76

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1976/77

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1977/78

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Al-Shabab e o Al-Sulaibikhat, empatados em 7º, fizeram a repescagem interna do rebaixamento (Al-Shabab 3-2, 18/4/1978): fica fora do pacote, como as outras repescagens das temporadas sem jogos.

### 1978/79

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a liga passou a 14 clubes em 1979/80 ("league extended to 14 clubs"; 6 promovidos).

### 1979/80

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1980/81

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.
- o Al-Tadamon e o Al-Sulaibikhat saíram depois do primeiro turno (RSSSF: "withdrew or excluded after first half season"): ficam no fim da tabela, sem posição, com os 13 jogos que fizeram.

### 1981/82

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1982/83

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1983/84

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- sem rebaixamento nem acesso (RSSSF: "no relegation nor promotion"); pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).

### 1984/85

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).

### 1985/86

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).

### 1986/87

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).

### 1987/88

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).

### 1988/89

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).

### 1989/90

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).

### 1991/92

- Formato: primeira fase (2 grupos: grupo a, 7, grupo b, 7), semifinais, disputa do 3º lugar, final, repescagem do rebaixamento.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).
- Primeira fase Grupo A: só a tabela (a RSSSF não tem os 42 jogos).
- Primeira fase Grupo B: só a tabela (a RSSSF não tem os 42 jogos).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1992/93

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte); vice: Al-Salmiya (27 pontos, à frente do Al-Qadsia pelo saldo); com 2 pontos por vitória, como na Wikipédia ar (Al-Arabi 21, Al-Qadsia 20, Al-Salmiya 19), o vice seria o Al-Qadsia.

### 1993/94

- Formato: primeira fase (2 grupos: grupo 1, 4, grupo 2, 4), disputa do 3º lugar, final.
- Jogos: RSSSF.
- pontos por vitória: 3, como na RSSSF (que cita o goalzz); a Wikipédia ar dá 2 pontos por vitória de 1981/82 a 1993/94, o que muda a ordem de clubes empatados (D-289: fica a RSSSF até uma 3ª fonte).
- Primeira fase Grupo 1: só a tabela (a RSSSF não tem os 12 jogos).
- Primeira fase Grupo 2: só a tabela (a RSSSF não tem os 12 jogos).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1994/95

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1995/96

- Formato: primeira fase (14 clubes), segunda fase (6 clubes).
- Jogos: RSSSF.
- Primeira fase: só a tabela (a RSSSF não tem os 91 jogos).
- Segunda fase: 12 dos 30 jogos na RSSSF.
- Kazma: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Qadsia de Kuwait City: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Khaitan: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1996/97

- Formato: primeira fase (13 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- Primeira fase: só a tabela (a RSSSF não tem os 156 jogos).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1997/98

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1998/99

- Formato: primeira fase (14 clubes), segunda fase (3 grupos: grupo 1, 4, grupo 2, 5, grupo 3, 5), quartas de final, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a temporada começou em janeiro de 1999 (RSSSF: "season started only in January 1999 due to several other competitions"); dois placares da primeira fase com dúvida na RSSSF ("[0-1?]"): ficam os da lista, que fecham a tabela.
- segunda fase, grupo 3: o Al-Fahaheel tem 4 pontos na tabela da RSSSF, e os jogos e a linha dele dão 1 vitória e 2 empates (5 pontos): fica o ajuste de -1 (punição sem nota ou erro da tabela).
- Al-Qadsia de Kuwait City: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Tadamon de Farwaniya: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Salmiya: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Yarmouk de Mishref: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Arabi de Kuwait City: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Sahel de Abu Halifa: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Nasr de Jleeb Al-Shuyoukh: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Kazma: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Jahra: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Fahaheel: -1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, os eliminados nas quartas, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 67 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).

### 1999/00

- Formato: primeira fase (14 clubes), segunda fase (2 grupos: grupo do título, 6, grupo do rebaixamento, 8).
- Jogos: RSSSF.
- os 6 primeiros da primeira fase jogaram o título ("Premier League") e os 8 últimos, duas vagas na 1ª divisão de 2000/01 ("First Division", numerada de 7 a 14 na RSSSF): a classificação junta os dois grupos.
- a 14ª rodada do grupo do rebaixamento ("First Division") repete a 7ª na RSSSF: os mesmos quatro jogos, com o mesmo mando e o mesmo placar (o returno teria o mando trocado); a tabela final da RSSSF fecha com eles, então ficam como na página, com esta nota.
- classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 80 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 16 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos).

### 2000/01

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- 2 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos).
- Artilheiro: Bashar Abdullah (Al-Salmiya), 10.

### 2001/02

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- os jogos dão ao Al-Sahel 14 gols pró e a tabela da RSSSF (e a da Wikipédia, que cita a RSSSF), 15; a tabela do goalzz e do kooora (Web Archive, temporada c=1588) também dá 15 ao Al-Sahel e dá 14 gols contra ao Al-Qadsia (a da RSSSF dá 13 e não soma: 162 gols pró e 161 contra): o gol que falta é do Al-Sahel num dos dois jogos com o Al-Qadsia (Al-Sahel 0-2 Al-Qadsia, 29/10, e Al-Qadsia 4-0 Al-Sahel, 19/12, os dois com os autores da RSSSF), sem fonte que diga qual (o calendário do goalzz dessa temporada não foi guardado); ficam os jogos e a tabela publicada.
- 3 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos).
- Diferenças: tabela, Al-Sahel de Abu Halifa: RSSSF {'jogos': 14, 'vitorias': 3, 'empates': 5, 'derrotas': 6, 'gols_pro': 15, 'gols_contra': 25}, jogos {'jogos': 14, 'vitorias': 3, 'empates': 5, 'derrotas': 6, 'gols_pro': 14, 'gols_contra': 25}.
- Artilheiro: Malek John (Kazma), 10.

### 2002/03

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- a temporada parou em março de 2003 pela guerra do Iraque e voltou em outubro (RSSSF: "season suspended due to attack on Iraq and resumed in October"): jogada toda em 2003; o Al-Sahel caiu (RSSSF: "Relegated: Al-Sahel") e o Al-Nasr perdeu a repescagem (Al-Nasr 1-3 Khitan), mas a liga de 2003/04 passou a 14 clubes e os dois ficaram ("in January 2004, it was announced that the top level 2004 will comprise all 14 first and second level clubs 2003"): sem a marca de rebaixado.
- autores dos gols de 9 jogo(s) pelo goalzz (calendário arquivado; a RSSSF não os tem).
- 1 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos).

### 2003/04

- Formato: primeira fase (14 clubes), semifinais do 5º ao 8º lugar, disputa do 7º lugar, disputa do 5º lugar, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a volta da semifinal do 5º ao 8º lugar (Al-Shabab x Al-Tadamon) foi abandonada com 2-1 e dada ao Al-Shabab; fica sem placar, com a vitória do Al-Shabab (D-59): o 3-0 é só o que a RSSSF presume ("presumably by 3-0").
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, 5º a 8º pelas disputas do 5º e do 7º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- autores dos gols de 5 jogo(s) pelo goalzz (calendário arquivado; a RSSSF não os tem).
- 10 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos).

### 2004/05

- Formato: primeira fase (14 clubes), segunda fase (2 grupos: grupo do título, 4, grupo do 5º ao 8º lugar, 4).
- Jogos: RSSSF.
- Al-Qadsia de Kuwait City: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Kuwait: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Yarmouk de Mishref: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Kazma: +2 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Nasr de Jleeb Al-Shuyoukh: +1 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- Al-Sahel de Abu Halifa: +3 ponto(s) nas tabelas da RSSSF (pontos de bônus da primeira fase ou punição).
- classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 14 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos).
- ogol: 101 placares iguais, 0 diferentes.

### 2005/06

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Salmiya x Al-Arabi de Kuwait City (2005-11-19): mando trocado (o ogol dá Al-Salmiya 1-5 Al-Arabi de Kuwait City em 2005-11-19; a RSSSF dá os dois jogos com o Al-Arabi de Kuwait City em casa).
- Al-Arabi de Kuwait City x Al-Kuwait (2005-12-08): mando trocado (o ogol dá Al-Arabi de Kuwait City 1-0 Al-Kuwait em 2005-12-08; a RSSSF dá os dois jogos com o Al-Kuwait em casa).
- Al-Kuwait x Al-Shabab de Ahmadi (2005-12-12): mando trocado (o ogol dá Al-Kuwait 3-1 Al-Shabab de Ahmadi em 2005-12-12; a RSSSF dá os dois jogos com o Al-Shabab de Ahmadi em casa).
- Al-Kuwait x Al-Jahra (2005-12-15): mando trocado (o ogol dá Al-Kuwait 2-0 Al-Jahra em 2005-12-15; a RSSSF dá os dois jogos com o Al-Jahra em casa).
- Al-Yarmouk de Mishref x Al-Salmiya (2005-12-24): mando trocado (o ogol dá Al-Yarmouk de Mishref 1-5 Al-Salmiya em 2005-12-24; a RSSSF dá os dois jogos com o Al-Salmiya em casa).
- 10 gol(s) com a grafia do jogador unificada no clube (a RSSSF e o goalzz escrevem o mesmo jogador de vários jeitos).
- ogol: 182 placares iguais, 0 diferentes.

### 2006/07

- Formato: pontos corridos, 8 clubes, com desempate do título.
- Jogos: RSSSF.
- o desempate do rebaixamento (Al-Arabi x Al-Tadamon, empatados em 6º) não foi jogado (RSSSF: "relegation playoff cancelled after 3 postponements; both clubs remain at 1st level").
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 55 placares iguais, 0 diferentes.

### 2007/08

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica.
- ogol: 72 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Nasr de Jleeb Al-Shuyoukh: 16 4-3-9 16-31 x 16 4-3-9 16-30; tabela RSSSF x Wikipédia, Al-Sahel de Abu Halifa: 16 2-2-12 10-32 x 16 2-2-12 9-32.

### 2008/09

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Nasr de Jleeb Al-Shuyoukh x Al-Qadsia de Kuwait City (2008-11-10): mando pelo ogol e pelo Soccerway (a RSSSF dá Al-Qadsia de Kuwait City 1-0 Al-Nasr de Jleeb Al-Shuyoukh).
- Al-Qadsia de Kuwait City x Al-Arabi de Kuwait City (2009-04-11): mando pelo ogol e pelo Soccerway (a RSSSF dá Al-Arabi de Kuwait City 3-0 Al-Qadsia de Kuwait City).
- a tabela do artigo da Wikipédia difere da da RSSSF em 3 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica.
- ogol: 84 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Qadsia de Kuwait City: 21 12-4-5 32-22 x 21 12-4-5 31-23; tabela RSSSF x Wikipédia, Al-Tadamon de Farwaniya: 21 4-7-10 19-30 x 21 4-7-10 18-29; tabela RSSSF x Wikipédia, Al-Shabab de Ahmadi: 21 2-7-12 22-35 x 21 2-7-12 21-34.

### 2009/10

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 83 placares iguais, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 8 clubes.
- Jogos: ogol.

### 2011/12

- Formato: pontos corridos, 8 clubes.
- Jogos: ogol.
- a tabela do artigo da Wikipédia difere da da RSSSF em 4 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (ogol) e fica.
- Diferenças: tabela RSSSF x Wikipédia, Al-Qadsia de Kuwait City: 21 16-3-2 40-10 x 21 16-3-2 39-10; tabela RSSSF x Wikipédia, Al-Salmiya: 21 7-4-10 26-34 x 21 7-4-10 26-33; tabela RSSSF x Wikipédia, Kazma: 21 5-7-9 31-38 x 21 5-7-9 31-37; tabela RSSSF x Wikipédia, Al-Nasr de Jleeb Al-Shuyoukh: 21 4-5-12 23-35 x 21 4-5-12 22-35.

### 2012/13

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 83 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 180 placares iguais, 1 diferentes.
- Diferenças: 2014-02-01 Al-Shabab de Ahmadi 1-1 Al-Sulaibikhat (ogol 0-0).

### 2014/15

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- a tabela do artigo da Wikipédia tem outros números em 13 dos 14 clubes (sem fonte); a da RSSSF fecha com os jogos dela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Qadsia de Kuwait City x Al-Fahaheel: os dois jogos com o Al-Qadsia de Kuwait City em casa na RSSSF e no Soccerway e no ogol (fica).
- Al-Sahel de Abu Halifa x Al-Salmiya (2014-08-28): mando trocado (o ogol dá Al-Sahel de Abu Halifa 1-6 Al-Salmiya em 2014-08-28; a RSSSF dá os dois jogos com o Al-Salmiya em casa).
- Al-Shabab de Ahmadi x Al-Sahel de Abu Halifa: os dois jogos com o Al-Shabab de Ahmadi em casa na RSSSF e no Soccerway e no ogol (fica).
- Al-Tadamon de Farwaniya x Al-Fahaheel: os dois jogos com o Al-Tadamon de Farwaniya em casa na RSSSF e no Soccerway e no ogol (fica).
- ogol: 169 placares iguais, 3 diferentes.
- Diferenças: 2014-09-19 Al-Fahaheel 1-3 Al-Arabi de Kuwait City (ogol 0-1); 2015-02-28 Al-Arabi de Kuwait City 1-0 Al-Fahaheel (ogol 3-1); 2015-05-09 Al-Fahaheel 1-4 Khaitan (ogol 0-3); tabela RSSSF x Wikipédia, Al-Kuwait: 26 20-6-0 70-12 x 26 20-6-0 78-12; tabela RSSSF x Wikipédia, Al-Arabi de Kuwait City: 26 21-3-2 66-12 x 26 21-3-2 74-12; tabela RSSSF x Wikipédia, Al-Jahra: 26 17-6-3 57-23 x 26 18-4-4 46-35; tabela RSSSF x Wikipédia, Al-Qadsia de Kuwait City: 26 17-5-4 61-21 x 26 17-5-4 60-20; tabela RSSSF x Wikipédia, Al-Salmiya: 26 16-6-4 70-25 x 26 16-7-3 69-24; tabela RSSSF x Wikipédia, Kazma: 26 16-5-5 60-30 x 26 15-6-5 54-47; tabela RSSSF x Wikipédia, Al-Sulaibikhat: 26 9-6-11 26-34 x 26 11-3-12 45-47; tabela RSSSF x Wikipédia, Khaitan: 26 8-6-12 32-40 x 26 8-4-14 23-44; tabela RSSSF x Wikipédia, Al-Nasr de Jleeb Al-Shuyoukh: 26 6-5-15 25-41 x 26 9-6-11 40-42; tabela RSSSF x Wikipédia, Al-Shabab de Ahmadi: 26 4-7-15 21-58 x 26 4-6-16 19-48; tabela RSSSF x Wikipédia, Al-Yarmouk de Mishref: 26 3-8-15 26-50 x 26 7-6-13 21-41; tabela RSSSF x Wikipédia, Al-Sahel de Abu Halifa: 26 3-5-18 25-73 x 26 5-3-18 28-51; tabela RSSSF x Wikipédia, Al-Fahaheel: 26 3-4-19 24-70 x 26 3-4-19 21-58; tabela RSSSF x Wikipédia, Al-Tadamon de Farwaniya: 26 2-2-22 15-89 x 26 4-7-15 27-51.

### 2015/16

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- o Al-Tadamon não jogou (RSSSF: "Al-Tadamon went bankrupt"); voltou em 2016/17; o Al-Nasr x Al-Sahel da segunda volta (28/2/2016, 1-2 em campo) foi dado como derrota por 0-3 aos dois clubes (RSSSF: "awarded 0-3 loss against both"; "2 more losses than wins and overall goal difference -6"): no placar fica 0-3 ao mandante, e a tabela conta a derrota para os dois.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Sulaibikhat x Khaitan (2016-01-23): mando trocado (o ogol dá Al-Sulaibikhat 1-1 Khaitan em 2016-01-23; a RSSSF dá os dois jogos com o Khaitan em casa).
- Al-Qadsia de Kuwait City x Al-Nasr de Jleeb Al-Shuyoukh (2016-03-12): mando trocado (o ogol dá Al-Qadsia de Kuwait City 4-0 Al-Nasr de Jleeb Al-Shuyoukh em 2016-03-12; a RSSSF dá os dois jogos com o Al-Nasr de Jleeb Al-Shuyoukh em casa).
- Al-Arabi de Kuwait City x Al-Sulaibikhat: os dois jogos com o Al-Arabi de Kuwait City em casa na RSSSF e no Soccerway e no ogol (fica).
- Al-Fahaheel x Kazma (2016-01-16): mando trocado (o ogol dá Al-Fahaheel 2-2 Kazma em 2016-01-16; a RSSSF dá os dois jogos com o Kazma em casa).
- a tabela do artigo da Wikipédia difere da da RSSSF em 3 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica.
- ogol: 144 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Kuwait: 24 17-5-2 54-16 x 24 17-5-2 52-19; tabela RSSSF x Wikipédia, Al-Sahel de Abu Halifa: 24 6-6-12 22-41 x 24 7-6-11 22-41; tabela RSSSF x Wikipédia, Al-Nasr de Jleeb Al-Shuyoukh: 24 1-4-19 12-56 x 24 1-4-19 13-55.

### 2016/17

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.
- 15 clubes (a volta do Al-Tadamon e a estreia do Burgan); 7 rebaixados, a liga passou a 8 clubes.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica.
- ogol: 208 placares iguais, 2 diferentes.
- Diferenças: 2016-11-18 Al-Arabi de Kuwait City 1-2 Al-Kuwait (ogol 3-0); 2017-05-24 Al-Sulaibikhat 0-0 Al-Yarmouk de Mishref (ogol 5-3); tabela RSSSF x Wikipédia, Al-Yarmouk de Mishref: 28 6-9-13 37-46 x 28 6-8-14 40-51; tabela RSSSF x Wikipédia, Al-Sulaibikhat: 28 5-6-17 27-41 x 28 6-5-17 32-44.

### 2017/18

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Al-Tadamon (8º) ficou na 1ª divisão com a ampliação da liga a 10 clubes (RSSSF: "Tadamon reprieved from relegation as top level was extended to 10 clubs for 2018/19"), e o Al-Jahra (7º) ganhou a repescagem (Jahra 6-0 Fehayheel, 22/04/2018; "both remain at former level"): ninguém caiu.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Salmiya: -3 pontos depois da tabela da RSSSF (a FIFA tirou 3 pontos do Al-Salmiya na liga 2017/18 em 23/06/2018, por dívida com o técnico (kora.com, 23/06/2018, cópia do Web Archive: "قرر الاتحاد الدولي لكرة القدم فيفا خصم ثلاث نقاط من نادي السالمية"; o porta-voz da federação: o Al-Salmiya cai para 3º, trocando de lugar com o Al-Qadsia; a Wikipédia ar 2017-18 dá a mesma ordem e "خسر نادي السالمية 3 نقاط بقرار من الفيفا في 24 يونيو 2018 ليصبح رصيده 30 نقطة"); a tabela da RSSSF (kuw2018) é a de antes da punição).
- vice: Al-Qadsia, pela punição ao Al-Salmiya: a FIFA tirou 3 pontos do Al-Salmiya na liga 2017/18 em 23/06/2018, por dívida com o técnico (kora.com, 23/06/2018, cópia do Web Archive: "قرر الاتحاد الدولي لكرة القدم فيفا خصم ثلاث نقاط من نادي السالمية"; o porta-voz da federação: o Al-Salmiya cai para 3º, trocando de lugar com o Al-Qadsia; a Wikipédia ar 2017-18 dá a mesma ordem e "خسر نادي السالمية 3 نقاط بقرار من الفيفا في 24 يونيو 2018 ليصبح رصيده 30 نقطة"); a tabela da RSSSF (kuw2018) é a de antes da punição.
- ogol: 81 placares iguais, 1 diferentes.
- Diferenças: 2018-04-10 Kazma 4-2 Al-Nasr de Jleeb Al-Shuyoukh (ogol 1-1).

### 2018/19

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Kuwait x Al-Qadsia de Kuwait City: os dois jogos com o Al-Kuwait em casa na RSSSF e no Soccerway e no ogol (fica).
- ogol: 43 placares iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- parada pela pandemia de covid-19 e retomada em agosto de 2020; ninguém caiu (RSSSF: "no clubs were relegated and all five second level clubs promoted").
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 30 placares iguais, 0 diferentes.

### 2020/21

- Formato: primeira fase (15 clubes), segunda fase (10 clubes).
- Jogos: RSSSF.
- fase de classificação em turno único (15 clubes); os 10 primeiros jogaram a "Premier League" (tabela nova, sem os pontos da primeira fase) e os 5 últimos a "First League", que é a 2ª divisão de 2021/22 e fica de fora (os 11º a 15º saem da fase de classificação).
- classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pela campanha toda (todos os jogos da edição, sem os pontos de bônus da primeira fase e com os mata-matas que todos jogaram; por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (a ordem da tabela só desempata; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- ogol: 194 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Qadsia de Kuwait City x Al-Arabi de Kuwait City: os dois jogos com o Al-Qadsia de Kuwait City em casa na RSSSF e no Soccerway e no ogol (fica).
- Al-Yarmouk de Mishref x Al-Nasr de Jleeb Al-Shuyoukh: os dois jogos com o Al-Yarmouk de Mishref em casa na RSSSF e no Soccerway e no ogol (fica).
- ogol: 90 placares iguais, 0 diferentes.

### 2022/23

- Formato: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 4) em turno e returno, com os pontos da primeira.
- Jogos: RSSSF.
- Al-Kuwait x Al-Qadsia de Kuwait City (2022-10-15): mando trocado (o ogol dá Al-Kuwait 1-1 Al-Qadsia de Kuwait City em 2022-10-15; a RSSSF dá os dois jogos com o Al-Qadsia de Kuwait City em casa).
- Al-Nasr de Jleeb Al-Shuyoukh x Al-Tadamon de Farwaniya (2023-03-31): mando trocado (o Soccerway dá Al-Nasr de Jleeb Al-Shuyoukh 2-0 Al-Tadamon de Farwaniya em 2023-03-31; a RSSSF dá os dois jogos com o Al-Tadamon de Farwaniya em casa).
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 88 placares iguais, 1 diferentes.
- Diferenças: 2023-03-04 Al-Salmiya 3-1 Al-Jahra (ogol 0-0).

### 2023/24

- Formato: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 4) em turno e returno, com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 132 placares iguais, 0 diferentes.

### 2024/25

- Formato: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 4) em turno único, com os pontos da primeira.
- Jogos: RSSSF.
- Al-Arabi de Kuwait City x Al-Fahaheel (2024-09-15): mando trocado (o ogol dá Al-Arabi de Kuwait City 3-0 Al-Fahaheel em 2024-09-15; a RSSSF dá os dois jogos com o Al-Fahaheel em casa).
- Al-Salmiya x Al-Yarmouk de Mishref (2024-10-27): mando trocado (o ogol dá Al-Salmiya 2-1 Al-Yarmouk de Mishref em 2024-10-27; a RSSSF dá os dois jogos com o Al-Yarmouk de Mishref em casa).
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 111 placares iguais, 0 diferentes.
- Wikipédia: 88 placares iguais, 0 diferentes.

### 2025/26

- Formato: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 4) em turno único, com os pontos da primeira.
- Jogos: ogol.
- ninguém caiu: a liga passou a 12 clubes (RSSSF: "eventually no clubs were relegated as the top level is extended to 12 clubs").
- jogos do ogol (a RSSSF só tem as tabelas finais).
- Al-Jahra x Al-Kuwait (2026-01-14): mando trocado (a matriz de resultados da Wikipédia dá Al-Jahra 0-2 Al-Kuwait; a RSSSF dá os dois jogos com o Al-Kuwait em casa).
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- Wikipédia: 87 placares iguais, 1 diferentes.
- Diferenças: 2026-05-25 Al-Tadamon de Farwaniya 0-1 Al-Qadsia de Kuwait City (Wikipédia 1-0).
