# Campeonato Omanense (1ª divisão) — coleta de dados

Gerado por `python coleta/oma-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/oma-1/pacote/`.

**Edições:** 51. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975/76 a 2025/26, as edições da lista
de campeões da RSSSF, `omanchamp.html`; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF; vice: o 2º da
tabela (a nota da lista em 1982/83, 1984/85 e 1989/90; o perdedor da decisão em 1975/76). Sem campeão: 2020/21
(abandonada pela covid e anulada), com a tabela do abandono. A Wikipédia e o ogol começam em 1976/77: a edição de
1975/76 (Fanja 4-0 Rowi) dá ao Fanja um título a mais que eles (10 na RSSSF, 9 na Wikipédia). Títulos: Dhofar 11, Fanja 10, Al-Nasr de Salalah 5, Al-Seeb 5, Al-Oruba de Sur 4, Al-Nahda de Buraimi 4, Al-Suwaiq 4, Muscat 3, Sur 2, Ahli Sidab 1, Oman Club 1.

**Fora do pacote:** a Sultan Qaboos Cup, a Supercopa, a Prime Cup, a Professional Cup, a Copa da Federação, a 1ª
divisão (2º nível) e a repescagem contra ela.

**Fontes:** RSSSF (`data/coleta/oma-1/rsssf/`, pasta `tableso/`: 36 páginas de temporada, com a tabela; os jogos com a
data de 1998/99 em diante, 4 rodadas em 1996/97; os autores em 1998/99, 1999/00, 2001/02 e em parte de 2003/04, 2004/05
e 2008/09); ogol (competição "liga-oma", id 3360; jogos de 2016/17 em diante, `data/coleta/oma-1/ogol/` e
`data/cache/ogol-oma-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2003/04 a 2016/17 e em
2024/25, a matriz de resultados; os artigos dos clubes, em `data/coleta/oma-1/wikipedia/`); Sportytrader e Sportradar
(dois jogos de 2025/26, `explicacoes.JOGO_CORRIGE`). Pendências de fonte de 26/12/2026 (`coleta/oma-1/outras_fontes.py`):
Soccerway (o feed da página de resultados, só as últimas rodadas: 104 jogos de 2010/11, 103 de 2011/12 e 106 de 2025/26,
em `data/coleta/oma-1/soccerway/`) e transfermarkt (os 182 jogos de 2025/26, em `data/coleta/oma-1/transfermarkt/`);
o jornal Oman Daily (a cidade do Al-Bashaer).

**Clubes:** 40, todos de Omã. Nome na grafia da Wikipédia em inglês, sem "SC"/"Club", com a cidade quando o nome é
também de um clube de outro país (Al-Nasr de Salalah, Al-Ittihad de Salalah, Al-Oruba de Sur, Al-Wahda de Sur,
Al-Shabab de Barka, Al-Nahda de Buraimi, Al-Salam de Sohar, Al-Shorta de Muscat, Al-Bashaer de Omã). Identidade pela
regra D-29 a (motivos no `coleta/oma-1/clubes_oma.py`): Salalah = Al-Hilal (renomeado em 2010; a nota da RSSSF de
2010/11, "Al-Itihad were renamed Salalah", está errada) e o Al-Ittihad de Salalah é outro clube; Muscat = Rowi/Ruwi
(fusão com o Al-Bustan no meio de 2003/04; o Muscat fica com a história do Ruwi); Ahli Sidab = Al-Ahli (fusão com o
Sidab em 2004; fica com o título de 1981/82); Nizwa = o "Nazwa" de 2002/03 (fusão com o Barkat Al-Moz); Al-Nahda de
Buraimi (fusão de 2003 do Buraimi com o Mehdha) separado do Buraimi; confirmados em 24/12: Muscat = Rowi, Ahli Sidab = Al-Ahli,
Nizwa = Nazwa.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora ("abd" com
a "[replay]" depois, 2014/15). Jogos: a RSSSF (as rodadas, com a data); o ogol em 2025/26 e para conferir; a matriz da
Wikipédia em 2010/11 e 2011/12 (sem jogos na RSSSF nem no ogol), com a data e a rodada do Soccerway nos jogos que ele
tem (207 dos 264) e dois placares de 2010/11 corrigidos por ele (`explicacoes.MATRIZ_CORRIGE`: com eles a tabela da
RSSSF fecha nos 12 clubes). D-228 (25/12/2026): os 15 jogos das rodadas de vários dias da RSSSF ("Round 12 [Feb 20,21]"
de 1996/97; "[Jan 27,28]" e "Round 14 [Mar 10-13]" de 1999/00) ficam sem data, com "data entre ... (a página dá só o
intervalo)" na observação; nenhuma outra fonte tem esses anos. O mando dos pares que a lista da RSSSF dá
com o mesmo clube na frente: pela matriz da Wikipédia ou pelo ogol, quando eles têm o jogo. Os desempates (1994/95,
2011/12, 2012/13 do título; 1998/99 do 2º lugar) e a decisão de 1975/76 em fases próprias. Correções com prova em
`coleta/oma-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; 1985/86 em fases
(`parte2.py`, só as tabelas). Pontos por vitória tirados da tabela (2 até 1991/92, 3 desde 1994/95). Rebaixado: o
marcado na tabela (e o excluído, Dhofar 2023/24); quem caiu no campo e ficou pela desistência ou exclusão de outro fica
rebaixado, com a nota (D-319: 2019/20 Oman Club, 2023/24 Bahla); o salvo pela ampliação da liga fica sem a marca, com a
nota (2011/12). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm
autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia; em 2001/02, os jogos das rodadas 1 a 11 contra a
tabela da 11ª rodada; em 2010/11 e 2011/12, a matriz contra o Soccerway; em 2025/26, os jogos do ogol contra o
transfermarkt e o Soccerway (os mesmos pares e placares em todos).

**Edições sem jogos:** 20 (1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1995/96, 1997/98).

**Resumo:** 4087 jogos, 680 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1975/76 |  | 1 | 4 | 0 | RSSSF | Fanja | Muscat |
| 1976/77 |  | 0 | 0 | 0 | nenhuma | Fanja | — |
| 1977/78 |  | 0 | 0 | 0 | nenhuma | Muscat | — |
| 1978/79 |  | 0 | 0 | 0 | nenhuma | Fanja | — |
| 1979/80 |  | 0 | 0 | 0 | nenhuma | Al-Nasr de Salalah | — |
| 1980/81 |  | 0 | 0 | 0 | nenhuma | Al-Nasr de Salalah | — |
| 1981/82 |  | 0 | 0 | 0 | nenhuma | Ahli Sidab | — |
| 1982/83 |  | 0 | 0 | 0 | nenhuma | Dhofar | Al-Nasr de Salalah |
| 1983/84 | 11 | 0 | 0 | 0 | nenhuma | Fanja | Ahli Sidab |
| 1984/85 |  | 0 | 0 | 0 | nenhuma | Dhofar | Al-Nasr de Salalah |
| 1985/86 | 10 | 0 | 0 | 0 | nenhuma | Fanja | Al-Ittihad de Salalah |
| 1986/87 |  | 0 | 0 | 0 | nenhuma | Fanja | — |
| 1987/88 | 12 | 0 | 0 | 0 | nenhuma | Fanja | Dhofar |
| 1988/89 |  | 0 | 0 | 0 | nenhuma | Al-Nasr de Salalah | — |
| 1989/90 |  | 0 | 0 | 0 | nenhuma | Dhofar | Al-Nasr de Salalah |
| 1990/91 |  | 0 | 0 | 0 | nenhuma | Fanja | — |
| 1991/92 | 12 | 0 | 0 | 0 | nenhuma | Dhofar | Al-Oruba de Sur |
| 1992/93 |  | 0 | 0 | 0 | nenhuma | Dhofar | — |
| 1993/94 |  | 0 | 0 | 0 | nenhuma | Dhofar | — |
| 1994/95 | 2 | 1 | 3 | 3 | RSSSF | Sur | Al-Seeb |
| 1995/96 | 14 | 0 | 0 | 0 | nenhuma | Sur | Oman Club |
| 1996/97 | 12 | 24 | 62 | 0 | RSSSF | Oman Club | Sur |
| 1997/98 | 10 | 0 | 0 | 0 | nenhuma | Al-Nasr de Salalah | Sur |
| 1998/99 | 10 | 91 | 227 | 116 | RSSSF | Dhofar | Al-Nasr de Salalah |
| 1999/00 | 10 | 90 | 249 | 179 | RSSSF | Al-Oruba de Sur | Al-Nasr de Salalah |
| 2000/01 | 10 | 90 | 231 | 0 | RSSSF | Dhofar | Al-Oruba de Sur |
| 2001/02 | 10 | 58 | 158 | 120 | RSSSF | Al-Oruba de Sur | Sur |
| 2002/03 | 14 | 182 | 553 | 0 | RSSSF | Muscat | Dhofar |
| 2003/04 | 12 | 132 | 372 | 32 | RSSSF | Al-Nasr de Salalah | Muscat |
| 2004/05 | 13 | 156 | 456 | 223 | RSSSF | Dhofar | Al-Oruba de Sur |
| 2005/06 | 12 | 132 | 327 | 0 | RSSSF | Muscat | Al-Nahda de Buraimi |
| 2006/07 | 12 | 132 | 301 | 0 | RSSSF | Al-Nahda de Buraimi | Al-Oruba de Sur |
| 2007/08 | 12 | 132 | 305 | 0 | RSSSF | Al-Oruba de Sur | Dhofar |
| 2008/09 | 12 | 132 | 314 | 7 | RSSSF | Al-Nahda de Buraimi | Muscat |
| 2009/10 | 12 | 132 | 297 | 0 | RSSSF | Al-Suwaiq | Dhofar |
| 2010/11 | 12 | 132 | 289 | 0 | Wikipédia | Al-Suwaiq | Al-Oruba de Sur |
| 2011/12 | 12 | 133 | 317 | 0 | Wikipédia | Fanja | Al-Shabab de Barka |
| 2012/13 | 14 | 183 | 429 | 0 | RSSSF | Al-Suwaiq | Fanja |
| 2013/14 | 14 | 182 | 488 | 0 | RSSSF | Al-Nahda de Buraimi | Fanja |
| 2014/15 | 14 | 182 | 479 | 0 | RSSSF | Al-Oruba de Sur | Fanja |
| 2015/16 | 14 | 182 | 405 | 0 | RSSSF | Fanja | Al-Suwaiq |
| 2016/17 | 14 | 182 | 502 | 0 | RSSSF | Dhofar | Al-Shabab de Barka |
| 2017/18 | 14 | 182 | 464 | 0 | RSSSF | Al-Suwaiq | Al-Shabab de Barka |
| 2018/19 | 14 | 182 | 459 | 0 | RSSSF | Dhofar | Al-Nasr de Salalah |
| 2019/20 | 14 | 182 | 445 | 0 | RSSSF | Al-Seeb | Dhofar |
| 2020/21 | 14 | 70 | 147 | 0 | RSSSF | — | — |
| 2021/22 | 14 | 182 | 399 | 0 | RSSSF | Al-Seeb | Al-Nahda de Buraimi |
| 2022/23 | 14 | 182 | 367 | 0 | RSSSF | Al-Nahda de Buraimi | Al-Suwaiq |
| 2023/24 | 12 | 132 | 320 | 0 | RSSSF | Al-Seeb | Al-Nahda de Buraimi |
| 2024/25 | 12 | 132 | 300 | 0 | RSSSF | Al-Seeb | Al-Nahda de Buraimi |
| 2025/26 | 14 | 182 | 455 | 0 | ogol | Al-Seeb | Al-Shabab de Barka |

## Conferência e observações, edição a edição

### 1975/76

- Formato: decisão do título em jogo único (só o jogo).
- Jogos: RSSSF.
- a lista da RSSSF dá este título ao Fanja ("Fanja defeated Rowi 4-0 to claim the title"); a Wikipédia e o ogol não têm esta edição (começam em 1976/77, o ano de fundação da liga) e contam um título a menos para o Fanja (9 na Wikipédia, 10 na RSSSF).
- primeira temporada da lista da RSSSF: só a decisão do título ("Fanja defeated Rowi 4-0 to claim the title"), sem a data; a Wikipédia e o ogol começam em 1976/77.

### 1976/77

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1977/78

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1978/79

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1979/80

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1980/81

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1981/82

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1982/83

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- vice: Al-Nasr de Salalah (nota da lista da RSSSF).

### 1983/84

- Formato: pontos corridos, 11 clubes (só a ordem final, sem os números).
- Jogos: nenhuma.
- a RSSSF só tem a ordem final ("Final Ranking", 11 clubes), sem os números; a Wikipédia lista 12 clubes (com o Muttrah), também sem os números.

### 1984/85

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- vice: Al-Nasr de Salalah (nota da lista da RSSSF).

### 1985/86

- Formato: primeira fase (2 grupos), grupo do título (sem jogos: só as tabelas).
- Jogos: nenhuma.
- "Super League": dois grupos de 5 (ida e volta) e o grupo do título com os dois primeiros de cada um (turno único); a RSSSF só tem as tabelas.
- classificação: o grupo do título, depois a primeira fase; entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela); os números somam as tabelas das duas fases.

### 1986/87

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1987/88

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1988/89

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1989/90

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- vice: Al-Nasr de Salalah (nota da lista da RSSSF).

### 1990/91

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1991/92

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992/93

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1993/94

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1994/95

- Formato: pontos corridos (só os 2 primeiros, com os jogos e os pontos), com desempate do título.
- Jogos: RSSSF.
- a RSSSF só tem os dois primeiros (Sur e Al-Seeb, 58 pontos em 26 jogos) e o desempate do título (Sur 2-1 Al-Seeb, a data do ogol).

### 1995/96

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1996/97

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem a tabela final e só 4 rodadas (12, 18, 19 e 22); a nota da tabela: "goal difference incorrect".
- a RSSSF avisa que o saldo de gols da tabela está errado ("Note: goal difference incorrect": 317 gols pró e 310 contra); sem outra fonte, ficam os números dela; os 24 jogos das 4 rodadas não bastam para conferir.
- 6 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).

### 1997/98

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a linha do Al-Oruba na RSSSF (16 jogos, 9-6-3, 25-20, 27 pontos) não fecha (9-6-3 são 18 jogos e 33 pontos); a Wikipédia dá 9-6-1; 6-9-1 fecharia os 16 jogos e os 27 pontos (a ordem da tabela, 3º atrás do Sur com 28), mas a tabela inteira também não fecha (59 a 62 vitórias para 56 a 58 derrotas, 249 gols pró e 247 contra): ficam os números da RSSSF, sem o ajuste de pontos (SEM_AJUSTE).
- Diferenças: tabela RSSSF x Wikipédia, Al-Oruba de Sur: 16 9-6-3 25-20 x 16 9-6-1 25-20.

### 1998/99

- Formato: pontos corridos, 10 clubes, com desempate do 2º lugar.
- Jogos: RSSSF.
- Al-Nasr e Al-Suwaiq empatados em 2º (27 pontos): desempate do 2º lugar (Al-Nasr 2-1 Al-Suwaiq).
- 3 par(es) com o mesmo mando nos dois jogos (Al-Nasr de Salalah x Oman Club; Al-Suwaiq x Al-Seeb; Dhofar x Al-Ittihad de Salalah): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda).

### 1999/00

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a 14ª rodada é "[Mar 10-13]" e a 10ª "[Jan 27,28]": os jogos delas ficam sem data, com o intervalo na observação (D-228); o Al-Nasr 3-1 Sohar da 10ª rodada, adiado, tem a data dele (10/03/2000).
- 5 par(es) com o mesmo mando nos dois jogos (Al-Nasr de Salalah x Fanja; Al-Oruba de Sur x Muscat; Fanja x Al-Seeb; Sohar x Al-Suwaiq; Sur x Muscat): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda).
- 9 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).

### 2000/01

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 3 par(es) com o mesmo mando nos dois jogos (Al-Oruba de Sur x Muscat; Al-Suwaiq x Oman Club; Dhofar x Al-Nasr de Salalah): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda).

### 2001/02

- Formato: pontos corridos, 10 clubes (só os 3 primeiros da tabela) (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem os jogos das rodadas 1 a 11 e 18 (58 de 90) e a tabela final só dos três primeiros (o Al-Seeb só com os pontos); os outros 7 clubes ficam fora da classificação (a ordem final não é conhecida); sem rebaixamento ("no relegation this season").
- 2 par(es) com o mesmo mando nos dois jogos (Al-Nasr de Salalah x Oman Club; Sur x Sidab): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda).
- a tabela da 11ª rodada da RSSSF fecha com os jogos das rodadas 1 a 11.

### 2002/03

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- 19 par(es) com o mesmo mando nos dois jogos (Ahli Sidab x Al-Suwaiq; Ahli Sidab x Oman Club; Al-Khaburah x Muscat; Al-Salam de Sohar x Sidab; Al-Seeb x Al-Khaburah; Al-Suwaiq x Al-Salam de Sohar; Al-Suwaiq x Nizwa; Dhofar x Sidab; Muscat x Ahli Sidab; Muscat x Al-Nasr de Salalah; Muscat x Nizwa; Muscat x Oman Club; Oman Club x Al-Seeb; Oman Club x Nizwa; Saham x Ahli Sidab; Saham x Al-Seeb; Saham x Al-Suwaiq; Sur x Al-Oruba de Sur; Sur x Sidab): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda).

### 2003/04

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Rowi e o Al-Bustan se fundiram no meio da temporada e o time passou a se chamar Muscat (RSSSF: "Rowi and Bustan merged to form Muscat during the season"): fica o Muscat.
- 7 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Muscat: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2004-03-18 Al-Tali'aa 0-2 Muscat (Wikipédia 0-1).

### 2004/05

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 151 placares iguais, 5 diferentes.
- Diferenças: 2004-10-28 Al-Nasr de Salalah 4-2 Ahli Sidab (Wikipédia 2-1); 2005-01-13 Oman Club 0-1 Muscat (Wikipédia 2-2); 2005-01-14 Ahli Sidab 1-3 Al-Seeb (Wikipédia 1-2); 2005-03-03 Al-Nasr de Salalah 2-1 Al-Seeb (Wikipédia 1-2); 2005-04-29 Al-Tali'aa 1-1 Al-Seeb (Wikipédia 3-0); tabela RSSSF x Wikipédia, Al-Seeb: 24 8-8-8 44-36 x 24 8-7-9 43-38; tabela RSSSF x Wikipédia, Al-Tali'aa: 24 6-7-11 31-38 x 24 7-6-11 33-37.

### 2005/06

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2006/07

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 9 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- 2 par(es) com o mesmo mando nos dois jogos (Al-Nahda de Buraimi x Al-Salam de Sohar; Dhofar x Sur): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda).
- Wikipédia: 129 placares iguais, 2 diferentes.
- Diferenças: 2006-12-07 Al-Nahda de Buraimi 3-0 Al-Salam de Sohar (Wikipédia 2-2); 2007-02-08 Al-Khaburah 2-1 Sur (Wikipédia 2-2); tabela RSSSF x Wikipédia, Al-Salam de Sohar: 22 4-5-13 24-43 x 22 5-5-12 24-43.

### 2007/08

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 11 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- 1 par(es) com o mesmo mando nos dois jogos (Oman Club x Dhofar): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda).
- Wikipédia: 128 placares iguais, 3 diferentes.
- Diferenças: 2007-11-08 Oman Club 0-0 Dhofar (Wikipédia 1-3); 2008-03-06 Dhofar 2-0 Al-Wahda de Sur (Wikipédia 3-0); 2008-03-13 Al-Oruba de Sur 1-1 Dhofar (Wikipédia 4-1); tabela RSSSF x Wikipédia, Al-Khaburah: 22 9-7-6 29-20 x 22 9-7-6 29-2.

### 2008/09

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 131 placares iguais, 0 diferentes.

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Wikipédia: 131 placares iguais, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 12 clubes.
- Jogos: Wikipédia.
- a RSSSF só tem a tabela: os jogos são os da matriz de resultados da Wikipédia (a data, do Soccerway, só nas últimas rodadas); a nota da RSSSF "promoted side Al-Itihad were renamed Salalah" está errada: o Salalah é o antigo Al-Hilal (clubes_oma.py).
- os jogos são os da matriz de resultados da Wikipédia, com dois placares corrigidos pelo Soccerway (Al-Oruba 0-1 Al-Tali'aa e Al-Oruba 0-1 Ahli Sidab; MATRIZ_CORRIGE): com eles a tabela da RSSSF fecha nos 12 clubes; o Soccerway dá outros 4 placares diferentes da matriz (Ahli Sidab 0-1 Oman Club, Al-Shabab 0-2 Saham, Salalah 1-2 Al-Nasr, Saham 3-0 Oman Club), mas com eles a tabela deixa de fechar: fica a matriz; a tabela da Wikipédia dá ao Al-Nasr 5-7-10 (a RSSSF, 4-7-11, que fecha com os 19 pontos e com os jogos).
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos).
- Al-Oruba de Sur 0-1 Ahli Sidab: corrigido: a matriz da Wikipédia dá 2-1; o Soccerway dá Al-Oruba 0-1 Ahli Sidab em 11/02/2011 (13ª rodada), e só com ele a tabela da RSSSF fecha (Al-Oruba 12-4-6 31-14, Ahli Sidab 7-5-10 14-23).
- Al-Oruba de Sur 0-1 Al-Tali'aa: corrigido: a matriz da Wikipédia dá 3-2; o Soccerway dá Al-Oruba 0-1 Al-Tali'aa em 03/01/2011 (8ª rodada), e só com ele a tabela da RSSSF fecha (Al-Oruba 12-4-6 31-14, Al-Tali'aa 6-8-8 27-27).
- data e rodada do Soccerway em 104 jogos (o feed só tem as últimas rodadas); os outros ficam sem a data; em 4 o Soccerway dá outro placar e fica o da matriz, que fecha a tabela da RSSSF.
- Soccerway: 100 placares iguais, 4 diferentes.
- Diferenças: 2011-03-20 Al-Shabab de Barka 0-1 Saham (Soccerway 0-2); 2011-03-20 Ahli Sidab 1-0 Oman Club (Soccerway 0-1); 2011-04-30 Saham 3-2 Oman Club (Soccerway 3-0); 2011-04-22 Salalah 3-0 Al-Nasr de Salalah (Soccerway 1-2); tabela RSSSF x Wikipédia, Al-Nasr de Salalah: 22 4-7-11 17-33 x 22 5-7-10 17-33.

### 2011/12

- Formato: pontos corridos, 12 clubes, com desempate do título.
- Jogos: Wikipédia.
- a RSSSF só tem a tabela e o desempate do título (Fanja 3-3 Al-Shabab, 7-6 nos pênaltis): os jogos são os da matriz de resultados da Wikipédia (a data, do Soccerway, só nas últimas rodadas); depois da temporada a liga passou a 14 clubes e o Salalah e o Al-Musannah ficaram na 1ª divisão.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos).
- data e rodada do Soccerway em 103 jogos (o feed só tem as últimas rodadas); os outros ficam sem a data.
- Soccerway: 103 placares iguais, 0 diferentes.

### 2012/13

- Formato: pontos corridos, 14 clubes, com desempate do título.
- Jogos: RSSSF.
- Al-Suwaiq e Fanja empatados em 1º (50 pontos): desempate do título (Al-Suwaiq 3-1 Fanja).
- Wikipédia: 176 placares iguais, 5 diferentes.
- Diferenças: 2012-10-19 Oman Club 1-3 Sur (Wikipédia 2-1); 2012-11-26 Oman Club 1-3 Fanja (Wikipédia 5-0); 2012-12-12 Oman Club 0-1 Dhofar (Wikipédia 3-0); 2013-01-14 Oman Club 2-0 Al-Tali'aa (Wikipédia 0-2); 2013-02-02 Oman Club 0-1 Saham (Wikipédia 4-1).

### 2013/14

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 2014-04-26 Al-Musannah 0-0 Al-Ittihad de Salalah (Wikipédia 1-0); tabela RSSSF x Wikipédia, Al-Musannah: 26 9-10-7 25-24 x 26 9-10-7 26-24; tabela RSSSF x Wikipédia, Al-Ittihad de Salalah: 26 1-5-20 20-57 x 26 1-4-21 20-58.

### 2014/15

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Wikipédia: 181 placares iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- 3 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Nasr de Salalah: 26 9-10-7 22-23 x 26 9-10-7 22-22; tabela RSSSF x Wikipédia, Saham: 26 8-9-9 27-28 x 26 8-9-9 26-28.

### 2016/17

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 181 placares iguais, 1 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: 2016-11-04 Al-Nasr de Salalah 2-2 Ja'lan (ogol 1-1).

### 2017/18

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.

### 2018/19

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o calendário do ogol tem só 90 dos 182 jogos e 51 placares diferentes dos da RSSSF (16 invertidos); a RSSSF fecha a tabela final com os seus jogos: fica ela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 33 placares iguais, 51 diferentes.
- Diferenças: 2018-08-25 Al-Oruba de Sur 0-1 Al-Rustaq (ogol 1-0); 2018-08-25 Sohar 3-0 Saham (ogol 0-3); 2018-08-06 Dhofar 2-0 Mirbat (ogol 0-2); 2018-08-06 Muscat 1-0 Oman Club (ogol 0-1); 2018-09-14 Al-Nahda de Buraimi 4-0 Majees (ogol 0-4); 2018-09-14 Sohar 3-2 Oman Club (ogol 2-3); 2018-09-14 Al-Nasr de Salalah 2-1 Al-Shabab de Barka (ogol 1-2); 2018-09-24 Al-Rustaq 2-1 Sohar (ogol 1-2); 2018-09-24 Al-Nahda de Buraimi 3-2 Al-Nasr de Salalah (ogol 2-3); 2018-09-24 Oman Club 3-5 Saham (ogol 5-3); 2018-09-28 Al-Oruba de Sur 2-1 Al-Nahda de Buraimi (ogol 1-2); 2018-09-28 Mirbat 1-0 Oman Club (ogol 0-1); 2018-09-28 Saham 1-0 Al-Rustaq (ogol 0-1); 2018-09-29 Al-Nasr de Salalah 3-0 Majees (ogol 0-3); 2019-02-24 Dhofar 3-0 Oman Club (ogol 1-0); 2019-02-24 Al-Nahda de Buraimi 1-4 Al-Shabab de Barka (ogol 2-0); 2019-02-24 Sohar 3-2 Mirbat (ogol 0-1); 2019-03-01 Sur 1-1 Muscat (ogol 0-1); 2019-03-01 Mirbat 0-0 Saham (ogol 1-2); 2019-03-02 Al-Suwaiq 3-1 Al-Oruba de Sur (ogol 1-1); 2019-03-02 Al-Rustaq 0-0 Dhofar (ogol 1-2); 2019-04-17 Saham 4-1 Sur (ogol 2-1); 2019-04-17 Mirbat 0-1 Al-Rustaq (ogol 0-0); 2019-04-17 Dhofar 3-0 Al-Shabab de Barka (ogol 2-0); 2019-04-18 Oman Club 1-0 Majees (ogol 3-2); 2019-04-18 Muscat 1-2 Al-Nahda de Buraimi (ogol 0-2); 2019-04-20 Al-Oruba de Sur 1-1 Al-Nasr de Salalah (ogol 0-0); 2019-04-20 Sohar 1-2 Al-Suwaiq (ogol 3-1); 2019-05-08 Al-Nahda de Buraimi 1-0 Saham (ogol 0-0); 2019-05-08 Al-Oruba de Sur 0-0 Dhofar (ogol 0-1); 2019-05-09 Sur 1-2 Al-Rustaq (ogol 0-1); 2019-05-09 Al-Shabab de Barka 2-0 Mirbat (ogol 2-1); 2019-05-09 Al-Suwaiq 3-3 Oman Club (ogol 1-2); 2019-05-09 Al-Nasr de Salalah 1-1 Sohar (ogol 1-0); 2019-05-18 Mirbat 1-3 Al-Nahda de Buraimi (ogol 1-0); 2019-05-18 Oman Club 1-0 Al-Shabab de Barka (ogol 1-2); 2019-05-18 Sohar 2-0 Al-Oruba de Sur (ogol 2-1); 2019-05-19 Dhofar 5-1 Muscat (ogol 1-3); 2019-05-19 Al-Rustaq 0-2 Al-Suwaiq (ogol 0-0); 2019-05-19 Saham 1-2 Al-Nasr de Salalah (ogol 2-1); 2019-05-23 Muscat 2-3 Sohar (ogol 1-0); 2019-05-23 Al-Oruba de Sur 3-1 Saham (ogol 0-2); 2019-05-24 Al-Nasr de Salalah 4-0 Mirbat (ogol 0-1); 2019-05-24 Al-Nahda de Buraimi 1-0 Oman Club (ogol 1-1); 2019-05-24 Al-Shabab de Barka 0-2 Al-Rustaq (ogol 4-0); 2019-05-24 Al-Suwaiq 4-0 Sur (ogol 1-1); 2019-05-28 Mirbat 3-3 Al-Oruba de Sur (ogol 0-0); 2019-05-28 Oman Club 1-2 Al-Nasr de Salalah (ogol 3-1); 2019-05-28 Saham 2-1 Muscat (ogol 2-0); 2019-05-28 Sohar 0-2 Dhofar (ogol 2-0); 2019-05-28 Sur 2-2 Al-Shabab de Barka (ogol 1-4).

### 2019/20

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- parada em março de 2020 pela covid e retomada em 23/10/2020 (rodadas 24 a 26); o Fanja desistiu depois da temporada ("withdrew", por motivos financeiros) e o Oman Club ficou na 1ª divisão.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 178 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 14 clubes (abandonada).
- Jogos: RSSSF.
- a lista da Wikipédia põe "2020–21 Dhofar (12)", mas o artigo da temporada diz "No Champion", e a RSSSF e o ogol dão sem campeão.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- sem campeão: campeonato abandonado em 01/04/2021 pela pandemia de covid-19 e anulado (RSSSF: "abandoned"; "season declared void"); a classificação é a tabela no momento do abandono.
- Dhofar: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Nahda de Buraimi: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Saham: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 70 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Ittihad de Salalah x Al-Nahda de Buraimi: mando do ogol (a lista da RSSSF repete o mando do par).
- ogol: 181 placares iguais, 1 diferentes.
- Diferenças: 2022-04-07 Nizwa 2-0 Oman Club (ogol 1-0).

### 2022/23

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 180 placares iguais, 2 diferentes.
- Diferenças: 2023-03-19 Al-Bashaer de Omã 2-4 Al-Suwaiq (ogol 1-1); 2023-05-15 Dhofar 4-1 Al-Rustaq (ogol 4-0).

### 2023/24

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Al-Musannah e o Al-Suwaiq desistiram ou foram excluídos antes da temporada (12 clubes); depois da temporada o Dhofar foi excluído (sem as licenças local e asiática) e o Bahla ficou na 1ª divisão.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 131 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Bahla foi readmitido em 08/09/2024, no lugar do Dhofar, e começou a jogar depois das três primeiras rodadas.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 63 placares iguais, 1 diferentes.
- Diferenças: 2025-02-10 Al-Nasr de Salalah 0-3 Oman Club (Wikipédia 0-0); tabela RSSSF x Wikipédia, Al-Nahda de Buraimi: 22 13-8-1 36-10 x 22 13-8-1 35-10; tabela RSSSF x Wikipédia, Al-Khaburah: 22 9-4-9 22-28 x 22 9-4-9 22-27.

### 2025/26

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- os jogos são os do ogol (a RSSSF só tem a tabela; a Wikipédia não tem o artigo), com 2 placares corrigidos (JOGO_CORRIGE), 5 mandos virados porque fecham a tabela da RSSSF e o mando do Sur 3-3 Sohar da 26ª rodada; o transfermarkt (os 182 jogos) e o Soccerway (106 jogos, rodadas 13 a 26) dão os mesmos pares e placares em todos os jogos, também nos corrigidos e nos virados.
- Al-Rustaq x Bahla (2025-09-20): corrigido: o ogol dá Al-Rustaq 0-0 Bahla em 20/09/2025; o Sportradar (statshub, 3ª rodada) e o Planet Sport dão Al-Rustaq 0-1 Bahla em 25/09/2025 (0-1 no intervalo), e a tabela da RSSSF (Bahla 12-4-10 39-32, Al-Rustaq 3-6-17 24-46) só fecha com a vitória do Bahla.
- Ibri x Al-Seeb (2026-05-23): corrigido: o ogol dá "Ibri Club 7-1 Al-Seeb" na 26ª rodada; o Sportytrader dá "Al-Seeb vs Ibri", 7-1, em 23/05/2026 (o turno em Ibri foi o 1-0 do Ibri em 07/02/2026), e a tabela da RSSSF (Al-Seeb 59-14 e uma derrota; Ibri 27-52) só fecha com a vitória do Al-Seeb por 7-1: mando e placar invertidos no ogol.
- Sohar x Sur (2026-05-23): corrigido: o ogol dá Sohar 3-3 Sur na 26ª rodada, com o mesmo mando do 1-1 da 13ª (08/02/2026); o transfermarkt (calendário OM1L, 26ª rodada) e o Soccerway dão Sur 3-3 Sohar em 23/05/2026: mando trocado no ogol (a tabela não muda).
- Al-Khaburah x Dhofar (2026-05-23): o ogol repete o mando do par; fica Dhofar 2-1 Al-Khaburah, que fecha a tabela da RSSSF.
- Al-Nasr de Salalah x Saham (2026-05-23): o ogol repete o mando do par; fica Saham 0-2 Al-Nasr de Salalah, que fecha a tabela da RSSSF.
- Al-Shabab de Barka x Al-Nahda de Buraimi (2026-05-23): o ogol repete o mando do par; fica Al-Nahda de Buraimi 2-3 Al-Shabab de Barka, que fecha a tabela da RSSSF.
- Bahla x Samail (2026-05-23): o ogol repete o mando do par; fica Samail 0-1 Bahla, que fecha a tabela da RSSSF.
- Oman Club x Al-Rustaq (2026-05-23): o ogol repete o mando do par; fica Al-Rustaq 0-1 Oman Club, que fecha a tabela da RSSSF.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Soccerway: 106 placares iguais, 0 diferentes.
- Diferenças: data, Al-Rustaq x Bahla: 2025-09-25 (transfermarkt 2025-09-20); data, Sur x Samail: 2025-09-25 (transfermarkt 2025-09-20); data, Al-Nahda de Buraimi x Saham: 2025-09-25 (transfermarkt 2025-09-20); data, Al-Shabab de Barka x Oman Club: 2025-09-26 (transfermarkt 2025-09-21); data, Dhofar x Al-Nasr de Salalah: 2025-09-26 (transfermarkt 2025-09-21); data, Ibri x Al-Khaburah: 2025-09-27 (transfermarkt 2025-09-22); data, Al-Seeb x Sohar: 2025-09-27 (transfermarkt 2025-09-22); data, Al-Nasr de Salalah x Ibri: 2025-10-29 (transfermarkt 2025-11-07); data, Oman Club x Al-Shabab de Barka: 2026-03-07 (transfermarkt 2026-03-06); data, Bahla x Samail: 2026-02-07 (Soccerway 2026-02-08).
