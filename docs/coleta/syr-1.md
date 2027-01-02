# Campeonato Sírio (1ª divisão) — coleta de dados

Gerado por `python coleta/syr-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/syr-1/pacote/`.

**Edições:** 55. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1966/67 a 2025/26, as 55 edições da
lista de campeões da RSSSF, `syrchamp.html`, "Number of Titles (55)"; os anos antigos com o que houver, sem tabela
inventada; 2026/27, em andamento, as copas e as divisões de baixo ficam de fora). Não houve liga em 1970/71, 1971/72,
1973/74, 1977/78 e 1980/81, nem em 2012/13 (depois da 2011/12 vêm as temporadas de ano civil 2013 e 2014). Campeão,
vice e 3º: a lista da RSSSF. **2010/11 fica sem campeão** (decisão do Guilherme de 23/12/2026, como a Wikipédia e a
federação, que cancelou o título em 11/08/2011): a tabela é a do abandono (15 rodadas), e a final Al-Shorta x Al-Jaish
de setembro (0-0 e 1-0) entra como fase à parte ("Final pela vaga na Copa da AFC"). A RSSSF dá esse título ao Al-Shorta
e conta 55; o pacote conta 54 (o Al-Shorta de Damasco fica com 2). Títulos: Al-Jaish de Damasco 17, Al-Ittihad de Alepo 8, Al-Karama 8, Teshrin 5, Jabala 4, Al-Foutoua 4, Barada 2, Al-Shorta de Damasco 2, Al-Horriya 2, Al-Wahda de Damasco 2.

O que há em cada período:
- só o campeão (e o vice e o 3º da lista): 1994/95;
- só a ordem final: 1968/69, 1972/73, 1974/75 e 1976/77 (os 3 primeiros e os outros participantes);
- só a tabela: 1967/68, 1969/70, 1975/76, 1978/79 (só a linha do Al-Jaish inteira e os pontos dos outros), 1984/85 (sem
  os gols), 1988/89, 1990/91 e 2025/26;
- jogos sem data, da tabela de confrontos: 1966/67, 1981/82 a 1983/84 e 1991/92 (sem os jogos em casa do Al-Foutoua,
  que a página não tem);
- jogos sem data, das rodadas: 1985/86 a 1987/88, 1989/90, 1992/93, 1993/94, 1995/96 e 1996/97 (só 49 dos 182);
- jogos com data (parte deles só com o intervalo dos dias da rodada até 2002/03) de 1997/98 a 2009/10 e de 2013 a
  2024/25; autores dos gols de 1998/99 a 2004/05; 2010/11 pela matriz de resultados da Wikipédia, sem data;
- em fases: 1979/80 (dois grupos só com as tabelas e o quadrangular final), 1995/96 (quadrangular final com os pontos
  acumulados), 2011/12 (só as tabelas das fases), 2013, 2014, 2014/15 e 2015/16 (dois grupos e a fase final; bônus de
  2014 em diante), 2024/25 (turno único e quadrangular com bônus); desempates em 2008/09 (título e 5º lugar) e 2014.

**Fora do pacote:** a Syrian Cup / FA Cup / Presidents' Cup, a Super Cup, a 2ª divisão, a repescagem
("Promotion/Relegation Playoff" de 1974/75), o playoff da Copa da AFC de 2022/23 e 2023/24, as ligas de cidade
(Damasco 1942, Aleppo 1966) e 2026/27; os 28 resultados do Al-Jaish em 1978/79 e os 12 do Al-Shorta no grupo A de
1979/80 ("Results Al-Jaish", "Results Al-Shorta"), que a página dá sem o mando.

**Fontes:** RSSSF (`data/coleta/syr-1/rsssf/`, pasta `tabless/`: as 55 páginas de temporada, de `syr67.html` a
`syr2026.html`, e as páginas das trocas de nome de 1970-72, `syr72.html`, e das datas de fundação, `syrfound.html`);
ogol (competição "liga-siria", id 484: jogos em 2008/09, 2009/10 e de 2016/17 a 2024/25, em `data/coleta/syr-1/ogol/` e
`data/cache/ogol-syr-1/`; 2018/19 só com 91 jogos); Wikipédia em inglês (o artigo da liga, os artigos das temporadas
de 2006/07 a 2025/26, com a tabela e, em 2010/11 e de 2017/18 a 2024/25, a matriz de resultados; os artigos dos clubes,
em `data/coleta/syr-1/wikipedia/clubes/`).

**Clubes:** 36, todos da Síria. Nome da RSSSF, sem "SC"/"Club"; o nome de hoje quando o clube mudou de nome (Homs
Al-Fidaa, ex-Al-Wathba e Al-Fidaa; Al-Ahli de Damasco, ex-Al-Majd e Al-Ahly; Homenetmen Aleppo, ex-Al-Yarmouk e
Al-Soori); com a cidade em português quando o nome já é de um clube de outro país (Al-Jaish de Damasco, Al-Shorta de
Damasco, Al-Wahda de Damasco, Al-Ittihad de Alepo, Al-Jazira de Hasaka, Al-Arabi de Sweida, Al-Sahel de Tartus) ou de
outro clube sírio (Al-Shorta de Alepo); Al-Nasr (Síria), sem a cidade conhecida. Identidade pela regra D-29 a (motivos
no `coleta/syr-1/clubes_syr.py`), pela página das trocas de nome da reforma de 1971/72 (`syr72.html`), pelas datas de
fundação da RSSSF e pelos artigos dos clubes: Al-Ittihad de Alepo = Al-Ahly (Aleppo); Al-Ahli de Damasco = Al-Ahly
(Damascus) = Al-Majd; Homs Al-Fidaa = Al-Fidaa = Al-Wathba; Al-Karama = Al-Wahda (Homs); Al-Wahda de Damasco =
Al-Qasioun; Al-Foutoua = Al-Ghazy; Al-Horriya = Al-Arabi (Aleppo); Homenetmen Aleppo = Al-Soori = Al-Yarmouk;
Al-Jazira de Hasaka = Al-Hasaka; Hottin = Al-Sahel (Latakia); Teshrin = Al-Jalaa = Al-Qadisiya (Latakia) (fusão com o
Al-Nahda em 1976, a história do Qadisiya); separados: Barada (1926, dissolvido) ≠ Barada (1992) (refundação), Al-Shorta
de Damasco ≠ Al-Shorta de Alepo (dissolvido em 2002), Umayya (Idlib) ≠ Al-Taliya (ex-Omayya de Hama), Al-Sahel de Tartus
≠ Hottin.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (2001/02: os do Al-Jihad e do Teshrin; 2022/23: os do Al-Jazira; 1966/67, 1981/82, 1982/83: os de quem
desistiu, que a página já tira) ficam de fora, e quem foi excluído sai da tabela. Jogos: a RSSSF; o ogol só confere (os
placares de 2008/09 em que ele difere, a RSSSF fecha a tabela); a matriz da Wikipédia em 2010/11. O mando é o da lista
da RSSSF (de 1985/86 a 2003/04 a lista às vezes põe o mesmo clube na frente nos dois jogos do par; em 2013 e 2014 todos
os jogos foram em Damasco); onde a matriz da Wikipédia tem os dois jogos do par, o mando sai dela. Correções com prova
em `coleta/syr-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em
fases, a última fase e depois as outras (os números somam as tabelas das fases); em 1995/96 a tabela acumulada do
quadrangular final; em 2011/12 a ordem das fases (`parte2.ORDEM_FINAL`). Pontos por vitória tirados da tabela (2 até
1982/83, 4 com 2 por empate em 1978/79, 1983/84 e 1993/94, 3 nos outros). Rebaixado: o marcado na tabela. Artilheiro:
o publicado pela RSSSF (`explicacoes.ARTILHEIRO_RSSSF`, 11 temporadas) ou a soma dos gols com autor quando ao menos 95%
dos gols têm autor (2004/05).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** classificação das temporadas em fases (D-263, D-247,
D-268): a fase alcançada primeiro; entre os eliminados na mesma fase, pelos pontos dela, depois o saldo e os gols pró,
por jogo quando vêm de grupos de tamanhos diferentes (1979/80, 7 e 8 clubes; 2015/16, 9 e 10) e crus quando os grupos
têm o mesmo tamanho (2013, 2014, 2014/15); a posição no grupo não vem antes dos pontos. 2011/12 fica pela numeração da
página (`parte2.ORDEM_FINAL`). Datas: a rodada só com o intervalo dos dias (1996/97 a 1999/00) fica sem data, com "data
entre 13 e 14/02 (a página dá só o intervalo)" (D-228; nenhuma outra fonte tem esses anos); os 7 jogos da rodada 17 de
1998/99 ("[Feb 31-Mar 2]", um dia que não existe) ficam sem data, com "data entre 20/02 e 03/03" (as rodadas vizinhas;
SYR1-004); o jogo abandonado e completado depois do
minuto em que parou (2013, Musfat Baniyas x Umayya) é um jogo só, com a data do início e "suspenso em 11/03/2013 e
completado em 20/03/2013" (D-259); o "[remaining time or replay]" de 2008/09 (Al-Foutoua x Umayya) fica como estava (a
página não diz se foi completado ou jogado de novo).

**Recado da revisão de 02/01/2027 (SYR1-001 a 004, 008 e o código comum):** os excluídos de 2001/02 (Al-Jihad, Teshrin)
e o desistente de 2015/16 (Umayya), rebaixados pela RSSSF, entram no fim da classificação sem números e sem posição, com
a nota; os rebaixados de 1994/95 ficam sem posição (a liga tinha 12 clubes); 2011/12: Hottin, Al-Nawair e Teshrin com a
marca de rebaixado e a nota (D-319: ficaram pela desistência de outros); o artilheiro da RSSSF só onde a lista da
Wikipédia en confere os gols (D-75: ficam 1988/89, 1989/90, 1991/92, 1998/99, 1999/00 e 2000/01; saem 1987/88,
1990/91, 1995/96, 1996/97 e 2003/04, com as duas fontes na observação) e 2004/05 pela soma dos gols com autor e a
Wikipédia; as grafias do mesmo jogador no mesmo clube e temporada juntas (`importar.juntar_grafias_temporada` e
`explicacoes.GRAFIAS`); a ordem dos eliminados de grupos diferentes pela campanha toda (D-295; nenhuma posição muda); a
cidade de época do Al-Jazira (Damasco na RSSSF em 2009/10 e 2010/11). O Soccerway de 2013 e 2014 (guardado em
`data/coleta/syr-1/soccerway/`) confere os placares, mas não resolve o mando repetido (todos os jogos em Damasco).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e contra a matriz da Wikipédia.

**Edições sem jogos:** 13 (1967/68, 1968/69, 1969/70, 1972/73, 1974/75, 1975/76, 1976/77, 1978/79, 1984/85, 1988/89, 1990/91, 1994/95, 2025/26).

**Resumo:** 5995 jogos, 2762 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1966/67 | 8 | 56 | 122 | 0 | RSSSF | Al-Ittihad de Alepo | Homenetmen Aleppo |
| 1967/68 | 9 | 0 | 0 | 0 | nenhuma | Al-Ittihad de Alepo | Al-Foutoua |
| 1968/69 | 9 | 0 | 0 | 0 | nenhuma | Barada | Al-Foutoua |
| 1969/70 | 10 | 0 | 0 | 0 | nenhuma | Barada | Al-Ittihad de Alepo |
| 1972/73 | 10 | 0 | 0 | 0 | nenhuma | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 1974/75 | 9 | 0 | 0 | 0 | nenhuma | Al-Karama | Al-Foutoua |
| 1975/76 | 12 | 0 | 0 | 0 | nenhuma | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 1976/77 | 10 | 0 | 0 | 0 | nenhuma | Al-Ittihad de Alepo | Al-Karama |
| 1978/79 | 15 | 0 | 0 | 0 | nenhuma | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 1979/80 | 15 | 12 | 24 | 0 | RSSSF | Al-Shorta de Damasco | Al-Horriya |
| 1981/82 | 12 | 132 | 247 | 0 | RSSSF | Teshrin | Homs Al-Fidaa |
| 1982/83 | 9 | 72 | 140 | 0 | RSSSF | Al-Karama | Al-Ittihad de Alepo |
| 1983/84 | 10 | 90 | 176 | 0 | RSSSF | Al-Karama | Jabala |
| 1984/85 | 12 | 0 | 0 | 0 | nenhuma | Al-Jaish de Damasco | Al-Karama |
| 1985/86 | 12 | 132 | 324 | 0 | RSSSF | Al-Jaish de Damasco | Jabala |
| 1986/87 | 11 | 110 | 294 | 0 | RSSSF | Jabala | Al-Karama |
| 1987/88 | 12 | 132 | 253 | 0 | RSSSF | Jabala | Al-Ittihad de Alepo |
| 1988/89 | 12 | 0 | 0 | 0 | nenhuma | Jabala | Al-Shorta de Damasco |
| 1989/90 | 12 | 132 | 260 | 0 | RSSSF | Al-Foutoua | Al-Karama |
| 1990/91 | 12 | 0 | 0 | 0 | nenhuma | Al-Foutoua | Jabala |
| 1991/92 | 12 | 121 | 291 | 0 | RSSSF | Al-Horriya | Jabala |
| 1992/93 | 13 | 156 | 355 | 0 | RSSSF | Al-Ittihad de Alepo | Al-Karama |
| 1993/94 | 12 | 132 | 281 | 0 | RSSSF | Al-Horriya | Jabala |
| 1994/95 |  | 0 | 0 | 0 | nenhuma | Al-Ittihad de Alepo | Al-Karama |
| 1995/96 | 14 | 206 | 477 | 0 | RSSSF | Al-Karama | Hottin |
| 1996/97 | 14 | 49 | 142 | 0 | RSSSF | Teshrin | Al-Jaish de Damasco |
| 1997/98 | 14 | 182 | 533 | 0 | RSSSF | Al-Jaish de Damasco | Al-Karama |
| 1998/99 | 14 | 182 | 485 | 436 | RSSSF | Al-Jaish de Damasco | Al-Karama |
| 1999/00 | 14 | 182 | 481 | 470 | RSSSF | Jabala | Hottin |
| 2000/01 | 14 | 182 | 486 | 483 | RSSSF | Al-Jaish de Damasco | Al-Karama |
| 2001/02 | 10 | 90 | 258 | 242 | RSSSF | Al-Jaish de Damasco | Al-Ittihad de Alepo |
| 2002/03 | 13 | 156 | 458 | 329 | RSSSF | Al-Jaish de Damasco | Al-Ittihad de Alepo |
| 2003/04 | 15 | 210 | 572 | 391 | RSSSF | Al-Wahda de Damasco | Al-Karama |
| 2004/05 | 14 | 182 | 418 | 409 | RSSSF | Al-Ittihad de Alepo | Al-Karama |
| 2005/06 | 14 | 182 | 478 | 0 | RSSSF | Al-Karama | Al-Jaish de Damasco |
| 2006/07 | 14 | 182 | 413 | 0 | RSSSF | Al-Karama | Al-Ittihad de Alepo |
| 2007/08 | 14 | 182 | 476 | 0 | RSSSF | Al-Karama | Al-Ahli de Damasco |
| 2008/09 | 14 | 184 | 458 | 0 | RSSSF | Al-Karama | Al-Ittihad de Alepo |
| 2009/10 | 14 | 182 | 456 | 0 | RSSSF | Al-Jaish de Damasco | Al-Karama |
| 2010/11 | 14 | 107 | 248 | 0 | Wikipédia | — | — |
| 2011/12 | 15 | 2 | 7 | 0 | RSSSF | Al-Shorta de Damasco | Al-Jaish de Damasco |
| 2013 | 16 | 118 | 283 | 0 | RSSSF | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 2014 | 18 | 158 | 316 | 2 | RSSSF | Al-Wahda de Damasco | Al-Jaish de Damasco |
| 2014/15 | 18 | 159 | 329 | 0 | RSSSF | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 2015/16 | 19 | 177 | 399 | 0 | RSSSF | Al-Jaish de Damasco | Al-Wahda de Damasco |
| 2016/17 | 16 | 240 | 524 | 0 | RSSSF | Al-Jaish de Damasco | Teshrin |
| 2017/18 | 14 | 182 | 423 | 0 | RSSSF | Al-Jaish de Damasco | Al-Ittihad de Alepo |
| 2018/19 | 14 | 182 | 401 | 0 | RSSSF | Al-Jaish de Damasco | Teshrin |
| 2019/20 | 14 | 182 | 408 | 0 | RSSSF | Teshrin | Homs Al-Fidaa |
| 2020/21 | 14 | 182 | 392 | 0 | RSSSF | Teshrin | Al-Jaish de Damasco |
| 2021/22 | 14 | 182 | 425 | 0 | RSSSF | Teshrin | Homs Al-Fidaa |
| 2022/23 | 11 | 110 | 213 | 0 | RSSSF | Al-Foutoua | Al-Ittihad de Alepo |
| 2023/24 | 12 | 132 | 278 | 0 | RSSSF | Al-Foutoua | Jabala |
| 2024/25 | 12 | 72 | 164 | 0 | RSSSF | Al-Ittihad de Alepo | Al-Karama |
| 2025/26 | 16 | 0 | 0 | 0 | nenhuma | Al-Ittihad de Alepo | Homs Al-Fidaa |

## Conferência e observações, edição a edição

### 1966/67

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- primeira liga nacional, com 9 clubes classificados nas preliminares regionais; o Al-Ommayya (Hama) desistiu depois de um jogo e o resultado foi anulado (RSSSF: "withdrew after playing one match (annulled)"); jogos da tabela de confrontos da RSSSF, sem a data; a lista de campeões da Wikipédia põe o Al-Fotuwa (o Al-Ghazy) em 2º, mas a tabela da RSSSF dá o 2º ao Al-Soori (Homenetmen Aleppo), 18 pontos contra 16.
- 56 jogo(s) só na tabela de confrontos da RSSSF (sem a data).

### 1967/68

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1968/69

- Formato: pontos corridos, 9 clubes (só a ordem final, sem os números).
- Jogos: nenhuma.
- a RSSSF só tem a ordem final ("Final Standings"), sem os números.

### 1969/70

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1972/73

- Formato: pontos corridos, 10 clubes (só a ordem final, sem os números).
- Jogos: nenhuma.
- a RSSSF só tem a ordem final ("Final Standings"), sem os números; o Al-Jaish e o Al-Shorta entram na liga nesta temporada, depois da reforma de 1971/72 (syr72.html).

### 1974/75

- Formato: pontos corridos, 9 clubes (só a ordem final, sem os números).
- Jogos: nenhuma.
- a RSSSF só tem a ordem final ("Final Standings"), sem os números, com o Al-Yarmouk e o Al-Majd empatados em 5º.

### 1975/76

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1976/77

- Formato: pontos corridos, 10 clubes (só os 3 primeiros e os outros participantes).
- Jogos: nenhuma.
- a RSSSF só tem os 3 primeiros ("Top Final Table") e a lista dos outros participantes ("Other participants"), sem as posições; o Al-Qadisiya se fundiu com o Al-Nahda no Teshrin.

### 1978/79

- Formato: pontos corridos, 15 clubes (tabela incompleta: só os pontos da maioria).
- Jogos: nenhuma.
- a RSSSF só tem a linha inteira do Al-Jaish, o saldo do 2º e do 3º e os pontos dos outros (4 por vitória, 2 por empate; "total number of points 832; if all matches were played and no points were deducted from any clubs, that should be 840"); os 28 resultados do Al-Jaish ("Results Al-Jaish") ficam de fora, porque a página não diz o mando.

### 1979/80

- Formato: dois grupos (7 e 8 clubes; só as tabelas) e o quadrangular final dos 2 primeiros de cada grupo.
- Jogos: RSSSF.
- quadrangular final: a RSSSF dá 8 pontos ao Al-Horriya com 2 vitórias, 2 empates e 2 derrotas (seriam 6; os jogos da tabela de confrontos fecham as vitórias, os empates e os gols); fica o número da RSSSF, sem explicação (a ordem não muda).
- Al-Horriya: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1981/82

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Al-Taliya e o Al-Thawra desistiram no meio da temporada e os resultados deles foram anulados (RSSSF: "all their results were annulled"); jogos da tabela de confrontos da RSSSF, sem a data.
- 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data).

### 1982/83

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- o Al-Majd desistiu no meio da temporada e os resultados dele foram anulados; jogos da tabela de confrontos da RSSSF, sem a data.
- 72 jogo(s) só na tabela de confrontos da RSSSF (sem a data).

### 1983/84

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 4 pontos por vitória e 2 por empate; jogos da tabela de confrontos da RSSSF, sem a data.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).

### 1984/85

- Formato: pontos corridos, 12 clubes (só a tabela, sem os gols).
- Jogos: nenhuma.
- a RSSSF só tem a tabela sem os gols ("3 pts/win").

### 1985/86

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 1986/87

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.

### 1987/88

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 1988/89

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Artilheiro: Nidal Kdaymati (Teshrin), 15.

### 1989/90

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Abdulhalim Birini (Homs Al-Fidaa), 13.

### 1990/91

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Al-Karama: -8 ponto(s) na tabela (RSSSF; punição ou bônus).
- Teshrin: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus).

### 1991/92

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- jogos da tabela de confrontos da RSSSF, sem a data; a página não tem a linha do Al-Foutoua (os 11 jogos dele em casa ficam de fora).
- 121 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Al-Ittihad de Alepo: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Shoulah: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Mohamed Afash (Al-Ittihad de Alepo), 19.

### 1992/93

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Foutoua: -18 ponto(s) na tabela (RSSSF; punição ou bônus).

### 1993/94

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 4 pontos por vitória e 2 por empate ("4-2-0 points system").
- Al-Karama: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Shoulah: -6 ponto(s) na tabela (RSSSF; punição ou bônus).

### 1994/95

- Formato: fase regular e quadrangular final dos 4 primeiros (só o campeão; o vice e o 3º da lista de campeões).
- Jogos: nenhuma.
- a RSSSF só tem o campeão do quadrangular final entre os 4 primeiros da fase regular ("Championship Playoff (between the top-4 of regular season) 1.Al Ittihad (Aleppo) Champions"); o vice e o 3º são os da lista de campeões.

### 1995/96

- Formato: fase regular de 14 clubes e o quadrangular final dos 4 primeiros (turno e returno duplo), com os pontos acumulados.
- Jogos: RSSSF.
- a lista do quadrangular final põe quase sempre o mesmo clube na frente (o Al-Karama x Teshrin 4 vezes): o mando é o da lista, sem outra fonte.
- Hottin: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Ittihad de Alepo: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Wahda de Damasco: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Jaish de Damasco: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Foutoua: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Jihad: -8 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Shorta de Alepo: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: os 4 primeiros pela tabela acumulada do quadrangular final, depois a fase regular, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1996/97

- Formato: pontos corridos, 14 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem 7 das 26 rodadas (1 a 3, 20, 21, 25 e 26).
- Hottin: -6 ponto(s) na tabela (RSSSF; punição ou bônus).

### 1997/98

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Al-Karama: -7 ponto(s) na tabela (RSSSF; punição ou bônus).
- Teshrin: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Ittihad de Alepo: -2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Horriya: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Jihad: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Homs Al-Fidaa: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Mayadin: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Yaqaza: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Shoulah: -3 ponto(s) na tabela (RSSSF; punição ou bônus).

### 1998/99

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Artilheiro: Haytham Kajjo (Al-Jihad), 18.

### 1999/00

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Al-Karama: -2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Ittihad de Alepo: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Horriya: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- correção na página da RSSSF: 3ª rodada: o jogo abandonado aos 88 minutos com 0-1 tem a nota continuada na coluna da direita da linha de baixo ("score awarded as 0-1"); fica dado 0-1 ao Jabala, como a tabela da RSSSF conta.
- Artilheiro: Aref Al-Agha (Hottin), 21.

### 2000/01

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o quadrangular final entre Al-Jaish, Al-Karama, Al-Ittihad e Al-Horriya foi cancelado pela federação, que declarou o Al-Jaish campeão e dissolveu as diretorias de 7 clubes por manipulação de resultados (RSSSF).
- Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Homs Al-Fidaa: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Foutoua: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Haytham Kajjo (Al-Jihad), 22.

### 2001/02

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Al-Jihad e o Teshrin foram excluídos depois da 21ª rodada e os jogos deles foram anulados (RSSSF: "excluded from the championship and their matches annulled after round 21"); saem da tabela.
- fora da tabela: Al-Jihad (RSSSF: "Relegated  [Qameshli]").
- fora da tabela: Teshrin (RSSSF: "Relegated [Latakia]").

### 2002/03

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.

### 2003/04

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.

### 2004/05

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: 1ª rodada, Al-Ittihad 5-0 Al-Horriya: a lista dos autores fecha com "}" no lugar de "]" (sem a troca, a leitura dos autores seguia pelas linhas de baixo).
- Artilheiro: Raja Rafee (Al-Ahli de Damasco), 14.

### 2005/06

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.

### 2006/07

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.

### 2007/08

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Al-Karama: 26 20-4-2 55-19 x 26 20-4-2 56-19; tabela RSSSF x Wikipédia, Al-Ittihad de Alepo: 26 14-10-2 50-31 x 26 15-9-2 51-31; tabela RSSSF x Wikipédia, Al-Foutoua: 26 12-4-10 29-25 x 26 12-4-10 29-26; tabela RSSSF x Wikipédia, Al-Shorta de Damasco: 26 7-5-14 27-38 x 26 7-5-14 23-35; tabela RSSSF x Wikipédia, Al-Nawair: 26 7-5-14 20-32 x 26 7-4-15 20-33; tabela RSSSF x Wikipédia, Al-Horriya: 26 2-8-16 28-53 x 26 2-8-16 25-49.

### 2008/09

- Formato: pontos corridos, 14 clubes, com desempate do título e do 5º lugar.
- Jogos: RSSSF.
- Al-Ittihad de Alepo e Al-Karama empataram em pontos (52): desempate do título em 12/06/2009, vencido pelo Al-Karama (2-1); no mesmo dia, o desempate do 5º lugar entre Al-Wathba e Al-Majd (37 pontos; 3-2 para o Al-Wathba); o Al-Foutoua x Umayya abandonado com 2-1 em 13/03/2009 (19ª rodada) teve o tempo que faltava ou um novo jogo em 31/03/2009 (2-2, "remaining time or replay"; o 2-2 fecha a tabela).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- correção na página da RSSSF: 10ª rodada: o jogo abandonado com 0-3 vem com "awd" e sem o "awarded"; a nota diz que o resultado ficou ("result stood"): fica 0-3.
- ogol: 143 placares iguais, 6 diferentes.
- Diferenças: 2008-10-10 Hottin 1-3 Al-Jaish de Damasco (ogol 0-3); 2008-11-17 Al-Wahda de Damasco 3-0 Homs Al-Fidaa (ogol 3-1); 2008-11-21 Homs Al-Fidaa 3-3 Umayya (ogol 3-2); 2008-12-21 Hottin 1-2 Al-Shorta de Damasco (ogol 2-3); 2009-03-31 Al-Foutoua 2-2 Umayya (ogol 2-1); 2009-04-11 Al-Karama 2-1 Umayya (ogol 2-0).

### 2009/10

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Wahda de Damasco: 26 6-9-11 32-43 x 25 6-8-11 32-43.

### 2010/11

- Formato: pontos corridos, 14 clubes (abandonada na 15ª rodada), e a final pela vaga na Copa da AFC (ida e volta).
- Jogos: Wikipédia.
- a liga parou na 15ª rodada pela guerra civil (último jogo em 20/03/2011) e a federação cancelou o título em 11/08/2011 (decisão do Guilherme de 23/12/2026: sem campeão; a RSSSF dá o título ao Al-Shorta); a final Al-Jaish x Al-Shorta de setembro (0-0 e 1-0) só deu a vaga na Copa da AFC e fica numa fase à parte; os jogos da liga são os da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm), com a data e a rodada do Soccerway.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data.
- 105 jogo(s) com a data e a rodada do Soccerway (página de resultados da Premier League 2010-2011, guardada em 30/12/2026).
- sem campeão: a liga parou na 15ª rodada (último jogo em 20/03/2011) pela guerra civil; a federação cancelou o título em 11/08/2011 (a Wikipédia: "No Championship"); a final Al-Shorta x Al-Jaish de setembro (0-0 e 1-0) só deu a vaga na Copa da AFC (decisão do Guilherme de 23/12/2026; a RSSSF dá o título ao Al-Shorta, "criteria for qualification unclear"); a classificação é a tabela no momento do abandono.
- correção na matriz da Wikipédia (Al-Shorta de Damasco x Al-Taliya, que ela põe como Al-Shorta de Damasco x Al-Nawair): a matriz dá ao Al-Nawair 16 jogos (com um 1-3 fora contra o Al-Shorta) e ao Al-Taliya 14, e as tabelas da RSSSF e da Wikipédia dão 15 a cada um: com o 3-1 do Al-Shorta contra o Al-Taliya, as duas fecham (Al-Nawair 4-8-3, 16-15; Al-Taliya 3-5-7, 12-21); os dois são de Hama e o Al-Nawair já tem o 1-1 com o Al-Shorta em casa.

### 2011/12

- Formato: primeira fase em dois grupos (7 e 8 clubes; só as tabelas), o jogo pelo 4º lugar de cada grupo, a fase do título (6 clubes; 2 desistiram) e a fase do rebaixamento (7 clubes), só com as tabelas.
- Jogos: RSSSF.
- o Umayya desistiu depois de um jogo (anulado), e o Al-Karama e o Al-Wathba desistiram da fase do título; o Hottin, o Al-Nawair e o Teshrin caíram na tabela, mas ficaram na 1ª divisão de 2013, porque o Al-Foutoua e o Al-Horriya não entraram por causa da guerra (RSSSF).
- classificação: a fase do título, os dois que desistiram dela e a fase do rebaixamento (ORDEM_FINAL); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2013

- Formato: primeira fase em dois grupos de 8 em Damasco e a fase final dos 2 primeiros de cada grupo, em turno único.
- Jogos: RSSSF.
- todos os jogos em Damasco ("all matches in Damascus"): o mando da lista da RSSSF é só o da ordem dos clubes (22 pares com o mesmo clube na frente nos dois jogos); o jogo Musfat Baniyas x Umayya da 4ª rodada, abandonado aos 80 minutos com 0-0, foi completado em 20/03/2013 ("remaining 10'", 2-0), o mesmo dia do Umayya x Al-Ittihad adiado da 1ª rodada.
- classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2014

- Formato: primeira fase em dois grupos de 9 em Damasco, a fase final dos 3 primeiros de cada grupo em turno único (com bônus pela posição no grupo) e o desempate do título.
- Jogos: RSSSF.
- todos os jogos da primeira fase em Damasco ("all matches in Damascus"): o mando da lista da RSSSF é só o da ordem dos clubes; o grupo 1 tem jogos que não foram feitos (a tabela tem de 14 a 16 jogos por clube); Al-Jaish e Al-Wahda empataram no topo da fase final (12 pontos com o bônus) e o Al-Wahda ganhou o desempate do título (1-0, 08/08/2014).
- Al-Wahda de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Jaish de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Mouhafaza: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Shorta de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Musfat Baniyas: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Homs Al-Fidaa: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pelo desempate do título, depois cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2014/15

- Formato: primeira fase em dois grupos de 9 e a fase final dos 3 primeiros de cada grupo em turno único (com bônus pela posição no grupo).
- Jogos: RSSSF.
- a lista de campeões da Wikipédia põe o Al-Wahda em 2º; a RSSSF põe o Al-Shorta, que tem os mesmos 11 pontos na fase final e o saldo melhor (+4 contra +1).
- Al-Jaish de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Shorta de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Wahda de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Ahli de Damasco: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Musfat Baniyas: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Mouhafaza: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2015/16

- Formato: primeira fase em dois grupos (9 e 10 clubes; o Umayya desistiu do grupo 1) e a fase final dos 3 primeiros de cada grupo em turno único, em Latáquia (com bônus pela posição no grupo).
- Jogos: RSSSF.
- Al-Jaish de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Wahda de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Ittihad de Alepo: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Karama: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Shorta de Damasco: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Mouhafaza: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2016/17

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 239 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 181 placares iguais, 0 diferentes.
- Wikipédia: 177 placares iguais, 4 diferentes.
- Diferenças: 2017-10-24 Al-Mouhafaza 2-1 Homs Al-Fidaa (Wikipédia 2-5); 2017-12-15 Al-Mouhafaza 0-2 Al-Nawair (Wikipédia 0-1); 2017-12-29 Al-Wahda de Damasco 1-0 Al-Ahli de Damasco (Wikipédia 3-1); 2018-05-11 Al-Mouhafaza 2-5 Al-Wahda de Damasco (Wikipédia 4-1); tabela RSSSF x Wikipédia, Al-Ahli de Damasco: 26 8-6-12 26-30 x 26 8-6-12 26-29; tabela RSSSF x Wikipédia, Al-Jihad: 26 2-3-21 21-57 x 26 2-3-21 21-56.

### 2018/19

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 180 placares iguais, 1 diferentes.
- Diferenças: 2018-09-28 Al-Taliya 2-0 Al-Herafyeen (Wikipédia 2-1).

### 2019/20

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 179 placares iguais, 0 diferentes.
- Wikipédia: 178 placares iguais, 1 diferentes.
- Diferenças: 2020-03-06 Hottin 3-1 Jabala (Wikipédia 3-0); tabela RSSSF x Wikipédia, Hottin: 26 15-8-3 40-18 x 26 15-8-3 40-17; tabela RSSSF x Wikipédia, Jabala: 26 4-10-12 20-37 x 26 4-10-12 19-37.

### 2020/21

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 181 placares iguais, 0 diferentes.
- Wikipédia: 179 placares iguais, 2 diferentes.
- Diferenças: 2021-01-02 Al-Taliya 0-0 Homs Al-Fidaa (Wikipédia 1-0); 2021-01-22 Homs Al-Fidaa 0-1 Hottin (Wikipédia 1-1).

### 2021/22

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 179 placares iguais, 1 diferentes.
- Wikipédia: 178 placares iguais, 2 diferentes.
- Diferenças: 2022-04-12 Al-Ittihad de Alepo 3-0 Homs Al-Fidaa (ogol 0-0); 2021-11-19 Al-Jaish de Damasco 2-0 Al-Shorta de Damasco (Wikipédia 4-0); 2022-03-18 Teshrin 2-0 Hottin (Wikipédia 3-0).

### 2022/23

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- o Al-Jazira desistiu e todos os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"); sai da tabela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 109 placares iguais, 0 diferentes.
- Wikipédia: 109 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 130 placares iguais, 1 diferentes.
- Wikipédia: 131 placares iguais, 0 diferentes.
- Diferenças: 2023-11-11 Al-Ittihad de Alepo 1-1 Al-Karama (ogol 0-0).

### 2024/25

- Formato: fase regular de 12 clubes em turno único e o quadrangular final dos 4 primeiros em turno único (com bônus pela posição na fase regular), sem rebaixamento.
- Jogos: RSSSF.
- Al-Ittihad de Alepo: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Karama: +4 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Hottin: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Al-Wahda de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata).
- ogol: 65 placares iguais, 0 diferentes.
- Wikipédia: 64 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia só têm a tabela final (o ogol não tem a edição): sem os jogos.
- Diferenças: tabela RSSSF x Wikipédia, Homs Al-Fidaa: 30 22-6-2 55-12 x 30 22-6-2 56-11; tabela RSSSF x Wikipédia, Al-Ahli de Damasco: 30 11-6-13 37-44 x 30 11-6-13 37-45; tabela RSSSF x Wikipédia, Al-Horriya: 30 10-5-15 30-34 x 30 9-6-15 30-35; tabela RSSSF x Wikipédia, Al-Shorta de Damasco: 30 8-9-13 29-47 x 30 8-10-12 30-47; tabela RSSSF x Wikipédia, Umayya: 30 5-9-16 27-44 x 30 5-9-16 26-45; tabela RSSSF x Wikipédia, Al-Shoulah: 30 4-5-21 14-51 x 30 4-5-21 15-51.
