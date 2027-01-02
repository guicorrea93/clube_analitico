# Campeonato Sírio (`syr-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/syr-1/pacote/`, do código `coleta/syr-1/` e do relatório `docs/coleta/syr-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 55, de 1966/67 a 2025/26; 13 sem jogos.
- **Jogos:** 5995 (5995 com placar); **gols:** 14168; **gols com autor:** 2762 (19%); **cartões:** 0.
- **Clubes:** 36; **artilheiros:** 7 edições com artilheiro (7 linhas, com empates).
- **Classificação final:** 55 edições; **tabelas publicadas guardadas para conferência:** 751 linhas.
- **No banco:** sim; **último commit do pacote:** 627a1225.
- **Observação da competição:** liga nacional desde 1966/67 (Syrian League; First Division; Syrian Premier League); sem liga em 1970/71, 1971/72, 1973/74, 1977/78 e 1980/81; 2013 e 2014 em ano civil; 2010/11 sem campeão (abandonada pela guerra civil); dos anos 60 e 70 só as tabelas ou a ordem final

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 55. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1966/67 a 2025/26, as 55 edições da lista de campeões da RSSSF, `syrchamp.html`, "Number of Titles (55)"; os anos antigos com o que houver, sem tabela inventada; 2026/27, em andamento, as copas e as divisões de baixo ficam de fora). Não houve liga em 1970/71, 1971/72, 1973/74, 1977/78 e 1980/81, nem em 2012/13 (depois da 2011/12 vêm as temporadas de ano civil 2013 e 2014). Campeão, vice e 3º: a lista da RSSSF. **2010/11 fica sem campeão** (decisão do Guilherme de 23/12/2026, como a Wikipédia e a federação, que cancelou o título em 11/08/2011): a tabela é a do abandono (15 rodadas), e a final Al-Shorta x Al-Jaish de setembro (0-0 e 1-0) entra como fase à parte ("Final pela vaga na Copa da AFC"). A RSSSF dá esse título ao Al-Shorta e conta 55; o pacote conta 54 (o Al-Shorta de Damasco fica com 2). Títulos: Al-Jaish de Damasco 17, Al-Ittihad de Alepo 8, Al-Karama 8, Teshrin 5, Jabala 4, Al-Foutoua 4, Barada 2, Al-Shorta de Damasco 2, Al-Horriya 2, Al-Wahda de Damasco 2.

**Fontes:** RSSSF (`data/coleta/syr-1/rsssf/`, pasta `tabless/`: as 55 páginas de temporada, de `syr67.html` a `syr2026.html`, e as páginas das trocas de nome de 1970-72, `syr72.html`, e das datas de fundação, `syrfound.html`); ogol (competição "liga-siria", id 484: jogos em 2008/09, 2009/10 e de 2016/17 a 2024/25, em `data/coleta/syr-1/ogol/` e `data/cache/ogol-syr-1/`; 2018/19 só com 91 jogos); Wikipédia em inglês (o artigo da liga, os artigos das temporadas de 2006/07 a 2025/26, com a tabela e, em 2010/11 e de 2017/18 a 2024/25, a matriz de resultados; os artigos dos clubes, em `data/coleta/syr-1/wikipedia/clubes/`).

**Clubes:** 36, todos da Síria. Nome da RSSSF, sem "SC"/"Club"; o nome de hoje quando o clube mudou de nome (Homs Al-Fidaa, ex-Al-Wathba e Al-Fidaa; Al-Ahli de Damasco, ex-Al-Majd e Al-Ahly; Homenetmen Aleppo, ex-Al-Yarmouk e Al-Soori); com a cidade em português quando o nome já é de um clube de outro país (Al-Jaish de Damasco, Al-Shorta de Damasco, Al-Wahda de Damasco, Al-Ittihad de Alepo, Al-Jazira de Hasaka, Al-Arabi de Sweida, Al-Sahel de Tartus) ou de outro clube sírio (Al-Shorta de Alepo); Al-Nasr (Síria), sem a cidade conhecida. Identidade pela regra D-29 a (motivos no `coleta/syr-1/clubes_syr.py`), pela página das trocas de nome da reforma de 1971/72 (`syr72.html`), pelas datas de fundação da RSSSF e pelos artigos dos clubes: Al-Ittihad de Alepo = Al-Ahly (Aleppo); Al-Ahli de Damasco = Al-Ahly (Damascus) = Al-Majd; Homs Al-Fidaa = Al-Fidaa = Al-Wathba; Al-Karama = Al-Wahda (Homs); Al-Wahda de Damasco = Al-Qasioun; Al-Foutoua = Al-Ghazy; Al-Horriya = Al-Arabi (Aleppo); Homenetmen Aleppo = Al-Soori = Al-Yarmouk; Al-Jazira de Hasaka = Al-Hasaka; Hottin = Al-Sahel (Latakia); Teshrin = Al-Jalaa = Al-Qadisiya (Latakia) (fusão com o Al-Nahda em 1976, a história do Qadisiya); separados: Barada (1926, dissolvido) ≠ Barada (1992) (refundação), Al-Shorta de Damasco ≠ Al-Shorta de Alepo (dissolvido em 2002), Umayya (Idlib) ≠ Al-Taliya (ex-Omayya de Hama), Al-Sahel de Tartus ≠ Hottin.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora; jogos anulados (2001/02: os do Al-Jihad e do Teshrin; 2022/23: os do Al-Jazira; 1966/67, 1981/82, 1982/83: os de quem desistiu, que a página já tira) ficam de fora, e quem foi excluído sai da tabela. Jogos: a RSSSF; o ogol só confere (os placares de 2008/09 em que ele difere, a RSSSF fecha a tabela); a matriz da Wikipédia em 2010/11. O mando é o da lista da RSSSF (de 1985/86 a 2003/04 a lista às vezes põe o mesmo clube na frente nos dois jogos do par; em 2013 e 2014 todos os jogos foram em Damasco); onde a matriz da Wikipédia tem os dois jogos do par, o mando sai dela. Correções com prova em `coleta/syr-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a última fase e depois as outras (os números somam as tabelas das fases); em 1995/96 a tabela acumulada do quadrangular final; em 2011/12 a ordem das fases (`parte2.ORDEM_FINAL`). Pontos por vitória tirados da tabela (2 até 1982/83, 4 com 2 por empate em 1978/79, 1983/84 e 1993/94, 3 nos outros). Rebaixado: o marcado na tabela. Artilheiro: o publicado pela RSSSF (`explicacoes.ARTILHEIRO_RSSSF`, 11 temporadas) ou a soma dos gols com autor quando ao menos 95% dos gols têm autor (2004/05).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 38.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (17): 1967/68, 1968/69, 1969/70, 1972/73, 1974/75, 1975/76, 1976/77, 1978/79, 1979/80, 1984/85, 1988/89, 1990/91, 1991/92, 1994/95, 1996/97, 2011/12, 2025/26.
- **Edições com menos jogos que o esperado:** 1979/80 (12 de 110), 1991/92 (121 de 132), 1996/97 (49 de 182), 2008/09 (184 de 182), 2010/11 (107 de 105).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 56 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 6 | 12 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 9 | 800 | 0% | 0% | 63% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 1210 | 21% | 0% | 89% | 0% | 0% | 0% | 30% | 0.0 |
| 2000s | 10 | 1732 | 98% | 0% | 100% | 0% | 0% | 0% | 41% | 0.0 |
| 2010s | 10 | 1507 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 678 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1966/67: 8 clubes
- 1967/68 a 1968/69: 9 clubes
- 1969/70 a 1972/73: 10 clubes
- 1974/75: 9 clubes
- 1975/76: 12 clubes
- 1976/77: 10 clubes
- 1978/79 a 1979/80: 15 clubes
- 1981/82: 12 clubes
- 1982/83: 9 clubes
- 1983/84: 10 clubes
- 1984/85 a 1985/86: 12 clubes
- 1986/87: 11 clubes
- 1987/88 a 1991/92: 12 clubes
- 1992/93: 13 clubes
- 1993/94: 12 clubes
- 1994/95:  clubes
- 1995/96 a 2000/01: 14 clubes
- 2001/02: 10 clubes
- 2002/03: 13 clubes
- 2003/04: 15 clubes
- 2004/05 a 2010/11: 14 clubes
- 2011/12: 15 clubes
- 2013: 16 clubes
- 2014 a 2014/15: 18 clubes
- 2015/16: 19 clubes
- 2016/17: 16 clubes
- 2017/18 a 2021/22: 14 clubes
- 2022/23: 11 clubes
- 2023/24 a 2024/25: 12 clubes
- 2025/26: 16 clubes

**Pontos por vitória:**

- 1966/67 a 1967/68: 2
- 1968/69: 
- 1969/70: 2
- 1972/73 a 1974/75: 
- 1975/76: 2
- 1976/77: 
- 1978/79: 4
- 1979/80 a 1982/83: 2
- 1983/84: 4
- 1984/85 a 1992/93: 3
- 1993/94: 4
- 1994/95: 
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1966/67 a 2005/06: Syrian League <ano>
- 2006/07 a 2025/26: Syrian Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1966/67: pontos corridos, 8 clubes
- 1967/68: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1968/69: pontos corridos, 9 clubes (só a ordem final, sem os números)
- 1969/70: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1972/73: pontos corridos, 10 clubes (só a ordem final, sem os números)
- 1974/75: pontos corridos, 9 clubes (só a ordem final, sem os números)
- 1975/76: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1976/77: pontos corridos, 10 clubes (só os 3 primeiros e os outros participantes)
- 1978/79: pontos corridos, 15 clubes (tabela incompleta: só os pontos da maioria)
- 1979/80: dois grupos (7 e 8 clubes; só as tabelas) e o quadrangular final dos 2 primeiros de cada grupo
- 1981/82: pontos corridos, 12 clubes
- 1982/83: pontos corridos, 9 clubes
- 1983/84: pontos corridos, 10 clubes
- 1984/85: pontos corridos, 12 clubes (só a tabela, sem os gols)
- 1985/86: pontos corridos, 12 clubes
- 1986/87: pontos corridos, 11 clubes
- 1987/88: pontos corridos, 12 clubes
- 1988/89: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1989/90: pontos corridos, 12 clubes
- 1990/91: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1991/92: pontos corridos, 12 clubes (jogos incompletos)
- 1992/93: pontos corridos, 13 clubes
- 1993/94: pontos corridos, 12 clubes
- 1994/95: fase regular e quadrangular final dos 4 primeiros (só o campeão; o vice e o 3º da lista de campeões)
- 1995/96: fase regular de 14 clubes e o quadrangular final dos 4 primeiros (turno e returno duplo), com os pontos acumulados
- 1996/97: pontos corridos, 14 clubes (jogos incompletos)
- 1997/98 a 2000/01: pontos corridos, 14 clubes
- 2001/02: pontos corridos, 10 clubes
- 2002/03: pontos corridos, 13 clubes
- 2003/04: pontos corridos, 15 clubes
- 2004/05 a 2007/08: pontos corridos, 14 clubes
- 2008/09: pontos corridos, 14 clubes, com desempate do título e do 5º lugar
- 2009/10: pontos corridos, 14 clubes
- 2010/11: pontos corridos, 14 clubes (abandonada na 15ª rodada), e a final pela vaga na Copa da AFC (ida e volta)
- 2011/12: primeira fase em dois grupos (7 e 8 clubes; só as tabelas), o jogo pelo 4º lugar de cada grupo, a fase do título (6 clubes; 2 desistiram) e a fase do rebaixamento (7 clubes), só com as tabelas
- 2013: primeira fase em dois grupos de 8 em Damasco e a fase final dos 2 primeiros de cada grupo, em turno único
- 2014: primeira fase em dois grupos de 9 em Damasco, a fase final dos 3 primeiros de cada grupo em turno único (com bônus pela posição no grupo) e o desempate do título
- 2014/15: primeira fase em dois grupos de 9 e a fase final dos 3 primeiros de cada grupo em turno único (com bônus pela posição no grupo)
- 2015/16: primeira fase em dois grupos (9 e 10 clubes; o Umayya desistiu do grupo 1) e a fase final dos 3 primeiros de cada grupo em turno único, em Latáquia (com bônus pela posição no grupo)
- 2016/17: pontos corridos, 16 clubes
- 2017/18 a 2021/22: pontos corridos, 14 clubes
- 2022/23: pontos corridos, 11 clubes
- 2023/24: pontos corridos, 12 clubes
- 2024/25: fase regular de 12 clubes em turno único e o quadrangular final dos 4 primeiros em turno único (com bônus pela posição na fase regular), sem rebaixamento
- 2025/26: pontos corridos, 16 clubes (sem jogos: só a tabela final)

**Fases e grupos de cada edição com mais de uma fase:**

- 1979/80: Primeira fase (grupos, 2 grupos); Quadrangular final (liga)
- 1995/96: Fase regular (liga); Quadrangular final (liga)
- 2008/09: Liga (liga); Desempate do 5º lugar (mata_mata, jogo_unico); Desempate do título (mata_mata, jogo_unico)
- 2010/11: Liga (liga); Final pela vaga na Copa da AFC (mata_mata, ida_volta)
- 2011/12: Primeira fase (grupos, 2 grupos); Jogo pelo 4º lugar do grupo (mata_mata, jogo_unico); Fase do título (liga); Fase do rebaixamento (liga)
- 2013: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2014: Primeira fase (grupos, 2 grupos); Fase final (liga); Desempate do título (mata_mata, jogo_unico)
- 2014/15: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2015/16: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2024/25: Fase regular (liga); Quadrangular final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 55 edições

**Observações das edições:**

- 1966/67: primeira liga nacional, com 9 clubes classificados nas preliminares regionais; o Al-Ommayya (Hama) desistiu depois de um jogo e o resultado foi anulado (RSSSF: "withdrew after playing one match (annulled)"); jogos da tabela de confrontos da RSSSF, sem a data; a lista de campeões da Wikipédia põe o Al-Fotuwa (o Al-Ghazy) em 2º, mas a tabela da RSSSF dá o 2º ao Al-Soori (Homenetmen Aleppo), 18 pontos contra 16; 56 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1968/69: a RSSSF só tem a ordem final ("Final Standings"), sem os números
- 1972/73: a RSSSF só tem a ordem final ("Final Standings"), sem os números; o Al-Jaish e o Al-Shorta entram na liga nesta temporada, depois da reforma de 1971/72 (syr72.html)
- 1974/75: a RSSSF só tem a ordem final ("Final Standings"), sem os números, com o Al-Yarmouk e o Al-Majd empatados em 5º
- 1976/77: a RSSSF só tem os 3 primeiros ("Top Final Table") e a lista dos outros participantes ("Other participants"), sem as posições; o Al-Qadisiya se fundiu com o Al-Nahda no Teshrin
- 1978/79: a RSSSF só tem a linha inteira do Al-Jaish, o saldo do 2º e do 3º e os pontos dos outros (4 por vitória, 2 por empate; "total number of points 832; if all matches were played and no points were deducted from any clubs, that should be 840"); os 28 resultados do Al-Jaish ("Results Al-Jaish") ficam de fora, porque a página não diz o mando
- 1979/80: quadrangular final: a RSSSF dá 8 pontos ao Al-Horriya com 2 vitórias, 2 empates e 2 derrotas (seriam 6; os jogos da tabela de confrontos fecham as vitórias, os empates e os gols); fica o número da RSSSF, sem explicação (a ordem não muda); Al-Horriya: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1981/82: o Al-Taliya e o Al-Thawra desistiram no meio da temporada e os resultados deles foram anulados (RSSSF: "all their results were annulled"); jogos da tabela de confrontos da RSSSF, sem a data; 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1982/83: o Al-Majd desistiu no meio da temporada e os resultados dele foram anulados; jogos da tabela de confrontos da RSSSF, sem a data; 72 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1983/84: 4 pontos por vitória e 2 por empate; jogos da tabela de confrontos da RSSSF, sem a data; 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1984/85: a RSSSF só tem a tabela sem os gols ("3 pts/win")
- 1987/88: artilheiro: a RSSSF (syr88: Topscorer) dá Mahmoud Al-Sayed (Al-Ittihad de Alepo), 12 gols, e a Wikipédia en (List of Syrian Premier League top scorers), Mahmoud al-Sayed (Al-Ittihad), 11; sem duas fontes iguais, fica de fora (D-75)
- 1990/91: Al-Karama: -8 ponto(s) na tabela (RSSSF; punição ou bônus); Teshrin: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus); artilheiro: a RSSSF (syr91: Topscorer) dá Osman Bawarshi (Al-Wahda de Damasco), 12 gols, e a Wikipédia en (List of Syrian Premier League top scorers), Othman Bawarshi (Al-Wahda), 11; sem duas fontes iguais, fica de fora (D-75)
- 1991/92: jogos da tabela de confrontos da RSSSF, sem a data; a página não tem a linha do Al-Foutoua (os 11 jogos dele em casa ficam de fora); 121 jogo(s) só na tabela de confrontos da RSSSF (sem a data); Al-Ittihad de Alepo: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Shoulah: -6 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1992/93: Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Foutoua: -18 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1993/94: 4 pontos por vitória e 2 por empate ("4-2-0 points system"); Al-Karama: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Shoulah: -6 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1994/95: a RSSSF só tem o campeão do quadrangular final entre os 4 primeiros da fase regular ("Championship Playoff (between the top-4 of regular season) 1.Al Ittihad (Aleppo) Champions"); o vice e o 3º são os da lista de campeões
- 1995/96: a lista do quadrangular final põe quase sempre o mesmo clube na frente (o Al-Karama x Teshrin 4 vezes): o mando é o da lista, sem outra fonte; Hottin: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Ittihad de Alepo: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Wahda de Damasco: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Jaish de Damasco: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Foutoua: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Jihad: -8 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Shorta de Alepo: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: os 4 primeiros pela tabela acumulada do quadrangular final, depois a fase regular, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata); artilheiro: a RSSSF (syr96: Topscorer) dá Momen Khalaf (Al-Foutoua), 16 gols, e a Wikipédia en (List of Syrian Premier League top scorers), Mo'men Khalaf (Al-Fotuwa), 17; sem duas fontes iguais, fica de fora (D-75)
- 1996/97: a RSSSF só tem 7 das 26 rodadas (1 a 3, 20, 21, 25 e 26); Hottin: -6 ponto(s) na tabela (RSSSF; punição ou bônus); artilheiro: a RSSSF (syr97: Topscorer) dá Aref Agha (Hottin), 24 gols, e a Wikipédia en (List of Syrian Premier League top scorers), Aref Al Agha (Hutteen), 25; sem duas fontes iguais, fica de fora (D-75)
- 1997/98: Al-Karama: -7 ponto(s) na tabela (RSSSF; punição ou bônus); Teshrin: -1 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Ittihad de Alepo: -2 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Horriya: -1 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Jihad: -4 ponto(s) na tabela (RSSSF; punição ou bônus); Homs Al-Fidaa: -1 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Mayadin: -3 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Yaqaza: -1 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Shoulah: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1999/00: Al-Karama: -2 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Ittihad de Alepo: -1 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Horriya: -3 ponto(s) na tabela (RSSSF; punição ou bônus); correção na página da RSSSF: 3ª rodada: o jogo abandonado aos 88 minutos com 0-1 tem a nota continuada na coluna da direita da linha de baixo ("score awarded as 0-1"); fica dado 0-1 ao Jabala, como a tabela da RSSSF conta
- 2000/01: o quadrangular final entre Al-Jaish, Al-Karama, Al-Ittihad e Al-Horriya foi cancelado pela federação, que declarou o Al-Jaish campeão e dissolveu as diretorias de 7 clubes por manipulação de resultados (RSSSF); Al-Jihad: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Homs Al-Fidaa: -3 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Foutoua: -6 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2001/02: o Al-Jihad e o Teshrin foram excluídos depois da 21ª rodada e os jogos deles foram anulados (RSSSF: "excluded from the championship and their matches annulled after round 21"); saem da tabela; fora da tabela: Al-Jihad (RSSSF: "Relegated  [Qameshli]"); fora da tabela: Teshrin (RSSSF: "Relegated [Latakia]")
- 2003/04: artilheiro: a RSSSF (syr04: Topscorer) dá Rajaa Rafe (Al-Ahli de Damasco), 24 gols, e a Wikipédia en (List of Syrian Premier League top scorers), Raja Rafe (Al-Majd), 21; sem duas fontes iguais, fica de fora (D-75)
- 2004/05: correção na página da RSSSF: 1ª rodada, Al-Ittihad 5-0 Al-Horriya: a lista dos autores fecha com "}" no lugar de "]" (sem a troca, a leitura dos autores seguia pelas linhas de baixo)
- 2008/09: Al-Ittihad de Alepo e Al-Karama empataram em pontos (52): desempate do título em 12/06/2009, vencido pelo Al-Karama (2-1); no mesmo dia, o desempate do 5º lugar entre Al-Wathba e Al-Majd (37 pontos; 3-2 para o Al-Wathba); o Al-Foutoua x Umayya abandonado com 2-1 em 13/03/2009 (19ª rodada) teve o tempo que faltava ou um novo jogo em 31/03/2009 (2-2, "remaining time or replay"; o 2-2 fecha a tabela); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; correção na página da RSSSF: 10ª rodada: o jogo abandonado com 0-3 vem com "awd" e sem o "awarded"; a nota diz que o resultado ficou ("result stood"): fica 0-3
- 2009/10: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2010/11: a liga parou na 15ª rodada pela guerra civil (último jogo em 20/03/2011) e a federação cancelou o título em 11/08/2011 (decisão do Guilherme de 23/12/2026: sem campeão; a RSSSF dá o título ao Al-Shorta); a final Al-Jaish x Al-Shorta de setembro (0-0 e 1-0) só deu a vaga na Copa da AFC e fica numa fase à parte; os jogos da liga são os da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm), com a data e a rodada do Soccerway; jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data; 105 jogo(s) com a data e a rodada do Soccerway (página de resultados da Premier League 2010-2011, guardada em 30/12/2026); sem campeão: a liga parou na 15ª rodada (último jogo em 20/03/2011) pela guerra civil; a federação cancelou o título em 11/08/2011 (a Wikipédia: "No Championship"); a final Al-Shorta x Al-Jaish de setembro (0-0 e 1-0) só deu a vaga na Copa da AFC (decisão do Guilherme de 23/12/2026; a RSSSF dá o título ao Al-Shorta, "criteria for qualification unclear"); a classificação é a tabela no momento do abandono; correção na matriz da Wikipédia (Al-Shorta de Damasco x Al-Taliya, que ela põe como Al-Shorta de Damasco x Al-Nawair): a matriz dá ao Al-Nawair 16 jogos (com um 1-3 fora contra o Al-Shorta) e ao Al-Taliya 14, e as tabelas da RSSSF e da Wikipédia dão 15 a cada um: com o 3-1 do Al-Shorta contra o Al-Taliya, as duas fecham (Al-Nawair 4-8-3, 16-15; Al-Taliya 3-5-7, 12-21); os dois são de Hama e o Al-Nawair já tem o 1-1 com o Al-Shorta em casa
- 2011/12: o Umayya desistiu depois de um jogo (anulado), e o Al-Karama e o Al-Wathba desistiram da fase do título; o Hottin, o Al-Nawair e o Teshrin caíram na tabela, mas ficaram na 1ª divisão de 2013, porque o Al-Foutoua e o Al-Horriya não entraram por causa da guerra (RSSSF); classificação: a fase do título, os dois que desistiram dela e a fase do rebaixamento (ORDEM_FINAL); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2013: todos os jogos em Damasco ("all matches in Damascus"): o mando da lista da RSSSF é só o da ordem dos clubes (22 pares com o mesmo clube na frente nos dois jogos); o jogo Musfat Baniyas x Umayya da 4ª rodada, abandonado aos 80 minutos com 0-0, foi completado em 20/03/2013 ("remaining 10'", 2-0), o mesmo dia do Umayya x Al-Ittihad adiado da 1ª rodada; classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2014: todos os jogos da primeira fase em Damasco ("all matches in Damascus"): o mando da lista da RSSSF é só o da ordem dos clubes; o grupo 1 tem jogos que não foram feitos (a tabela tem de 14 a 16 jogos por clube); Al-Jaish e Al-Wahda empataram no topo da fase final (12 pontos com o bônus) e o Al-Wahda ganhou o desempate do título (1-0, 08/08/2014); Al-Wahda de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Jaish de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Mouhafaza: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Shorta de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Musfat Baniyas: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Homs Al-Fidaa: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pelo desempate do título, depois cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2014/15: a lista de campeões da Wikipédia põe o Al-Wahda em 2º; a RSSSF põe o Al-Shorta, que tem os mesmos 11 pontos na fase final e o saldo melhor (+4 contra +1); Al-Jaish de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Shorta de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Wahda de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Ahli de Damasco: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Musfat Baniyas: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Mouhafaza: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2015/16: Al-Jaish de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Wahda de Damasco: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Ittihad de Alepo: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Karama: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Shorta de Damasco: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Mouhafaza: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2016/17: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017/18: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019/20: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020/21: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022/23: o Al-Jazira desistiu e todos os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"); sai da tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2024/25: Al-Ittihad de Alepo: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Karama: +4 ponto(s) nas tabelas da RSSSF (punição ou bônus); Hottin: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Al-Wahda de Damasco: +2 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: cada fase, da última para a primeira (a fase alcançada); entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), saldo e gols pró; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2025/26: a RSSSF e a Wikipédia só têm a tabela final (o ogol não tem a edição): sem os jogos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Jaish de Damasco: 17
- Al-Ittihad de Alepo: 8
- Al-Karama: 8
- Teshrin: 5
- Jabala: 4
- Al-Foutoua: 4
- Barada: 2
- Al-Shorta de Damasco: 2
- Al-Horriya: 2
- Al-Wahda de Damasco: 2
- Sem campeão: 2010/11

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1966/67 | Al-Ittihad de Alepo | Homenetmen Aleppo |
| 1967/68 | Al-Ittihad de Alepo | Al-Foutoua |
| 1968/69 | Barada | Al-Foutoua |
| 1969/70 | Barada | Al-Ittihad de Alepo |
| 1972/73 | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 1974/75 | Al-Karama | Al-Foutoua |
| 1975/76 | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 1976/77 | Al-Ittihad de Alepo | Al-Karama |
| 1978/79 | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 1979/80 | Al-Shorta de Damasco | Al-Horriya |
| 1981/82 | Teshrin | Homs Al-Fidaa |
| 1982/83 | Al-Karama | Al-Ittihad de Alepo |
| 1983/84 | Al-Karama | Jabala |
| 1984/85 | Al-Jaish de Damasco | Al-Karama |
| 1985/86 | Al-Jaish de Damasco | Jabala |
| 1986/87 | Jabala | Al-Karama |
| 1987/88 | Jabala | Al-Ittihad de Alepo |
| 1988/89 | Jabala | Al-Shorta de Damasco |
| 1989/90 | Al-Foutoua | Al-Karama |
| 1990/91 | Al-Foutoua | Jabala |
| 1991/92 | Al-Horriya | Jabala |
| 1992/93 | Al-Ittihad de Alepo | Al-Karama |
| 1993/94 | Al-Horriya | Jabala |
| 1994/95 | Al-Ittihad de Alepo | Al-Karama |
| 1995/96 | Al-Karama | Hottin |
| 1996/97 | Teshrin | Al-Jaish de Damasco |
| 1997/98 | Al-Jaish de Damasco | Al-Karama |
| 1998/99 | Al-Jaish de Damasco | Al-Karama |
| 1999/00 | Jabala | Hottin |
| 2000/01 | Al-Jaish de Damasco | Al-Karama |
| 2001/02 | Al-Jaish de Damasco | Al-Ittihad de Alepo |
| 2002/03 | Al-Jaish de Damasco | Al-Ittihad de Alepo |
| 2003/04 | Al-Wahda de Damasco | Al-Karama |
| 2004/05 | Al-Ittihad de Alepo | Al-Karama |
| 2005/06 | Al-Karama | Al-Jaish de Damasco |
| 2006/07 | Al-Karama | Al-Ittihad de Alepo |
| 2007/08 | Al-Karama | Al-Ahli de Damasco |
| 2008/09 | Al-Karama | Al-Ittihad de Alepo |
| 2009/10 | Al-Jaish de Damasco | Al-Karama |
| 2010/11 | — | — |
| 2011/12 | Al-Shorta de Damasco | Al-Jaish de Damasco |
| 2013 | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 2014 | Al-Wahda de Damasco | Al-Jaish de Damasco |
| 2014/15 | Al-Jaish de Damasco | Al-Shorta de Damasco |
| 2015/16 | Al-Jaish de Damasco | Al-Wahda de Damasco |
| 2016/17 | Al-Jaish de Damasco | Teshrin |
| 2017/18 | Al-Jaish de Damasco | Al-Ittihad de Alepo |
| 2018/19 | Al-Jaish de Damasco | Teshrin |
| 2019/20 | Teshrin | Homs Al-Fidaa |
| 2020/21 | Teshrin | Al-Jaish de Damasco |
| 2021/22 | Teshrin | Homs Al-Fidaa |
| 2022/23 | Al-Foutoua | Al-Ittihad de Alepo |
| 2023/24 | Al-Foutoua | Jabala |
| 2024/25 | Al-Ittihad de Alepo | Al-Karama |
| 2025/26 | Al-Ittihad de Alepo | Homs Al-Fidaa |

**Rebaixados marcados na classificação:** 87 em 42 edições (só onde a tabela publicada marca a queda); quem mais caiu: Al-Jihad (7), Al-Jazira de Hasaka (6), Al-Yaqaza (6), Al-Ahli de Damasco (5), Al-Foutoua (5).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1979/80: Al-Horriya +2
- 1990/91: Al-Karama -8
- 1990/91: Teshrin -6
- 1990/91: Al-Jihad -6
- 1991/92: Al-Ittihad de Alepo -6
- 1991/92: Al-Shoulah -6
- 1992/93: Al-Jihad -6
- 1992/93: Al-Foutoua -18
- 1993/94: Al-Karama -6
- 1993/94: Al-Jihad -6
- 1993/94: Al-Shoulah -6
- 1995/96: Hottin -2
- 1995/96: Al-Ittihad de Alepo -1
- 1995/96: Al-Wahda de Damasco -1
- 1995/96: Al-Jaish de Damasco -2
- 1995/96: Al-Foutoua -1
- 1995/96: Al-Jihad -8
- 1995/96: Al-Shorta de Alepo -2
- 1996/97: Hottin -6
- 1997/98: Al-Karama -7
- 1997/98: Teshrin -1
- 1997/98: Al-Ittihad de Alepo -2
- 1997/98: Al-Horriya -1
- 1997/98: Al-Jihad -4
- 1997/98: Homs Al-Fidaa -1
- 1997/98: Al-Mayadin -3
- 1997/98: Al-Yaqaza -1
- 1997/98: Al-Shoulah -3
- 1999/00: Al-Karama -2
- 1999/00: Al-Ittihad de Alepo -1
- 1999/00: Al-Horriya -3
- 2000/01: Al-Jihad -6
- 2000/01: Homs Al-Fidaa -3
- 2000/01: Al-Foutoua -6
- 2014: Al-Wahda de Damasco +3
- 2014: Al-Jaish de Damasco +2
- 2014: Al-Mouhafaza +1
- 2014: Al-Shorta de Damasco +2
- 2014: Musfat Baniyas +3
- 2014: Homs Al-Fidaa +1
- 2014/15: Al-Jaish de Damasco +3
- 2014/15: Al-Shorta de Damasco +2
- 2014/15: Al-Wahda de Damasco +3
- 2014/15: Al-Ahli de Damasco +1
- 2014/15: Musfat Baniyas +1
- 2014/15: Al-Mouhafaza +2
- 2015/16: Al-Jaish de Damasco +3
- 2015/16: Al-Wahda de Damasco +3
- 2015/16: Al-Ittihad de Alepo +2
- 2015/16: Al-Karama +2
- 2015/16: Al-Shorta de Damasco +1
- 2015/16: Al-Mouhafaza +1
- 2024/25: Al-Ittihad de Alepo +3
- 2024/25: Al-Karama +4
- 2024/25: Hottin +1
- 2024/25: Al-Wahda de Damasco +2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/syr-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **1999/00 · 1:** «Horriya     awd Jabala      [abandoned at 0-1 in 88' due to crowd trouble; 
  [Ousama Al-Basha (19')]    score awarded as 0-1]» → «Horriya     awd Jabala      [awarded 0-1; abandoned at 0-1 in 88' due to crowd trouble]
  [Ousama Al-Basha (19')]»: 3ª rodada: o jogo abandonado aos 88 minutos com 0-1 tem a nota continuada na coluna da direita da linha de baixo ("score awarded as 0-1"); fica dado 0-1 ao Jabala, como a tabela da RSSSF conta
- **2004/05 · 1:** «Abdulfattah Al-Agha 76}» → «Abdulfattah Al-Agha 76]»: 1ª rodada, Al-Ittihad 5-0 Al-Horriya: a lista dos autores fecha com "}" no lugar de "]" (sem a troca, a leitura dos autores seguia pelas linhas de baixo)
- **2008/09 · 1:** «Hottin     awd Ittihad    [abandoned at 0-3; result stood]» → «Hottin     0-3 Ittihad    [abandoned at 0-3; result stood]»: 10ª rodada: o jogo abandonado com 0-3 vem com "awd" e sem o "awarded"; a nota diz que o resultado ficou ("result stood"): fica 0-3

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 1)

- **1979/80:** quadrangular final: a RSSSF dá 8 pontos ao Al-Horriya com 2 vitórias, 2 empates e 2 derrotas (seriam 6; os jogos da tabela de confrontos fecham as vitórias, os empates e os gols); fica o número da RSSSF, sem explicação (a ordem não muda)

### Identidade dos clubes

Regras em `coleta/syr-1/clubes_syr.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga da Síria: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da RSSSF (a fonte das 55 edições), sem "SC"/"Club"; o nome atual quando o
clube mudou de nome (a tabela da RSSSF de 2025/26: Homs Al-Fidaa, Al-Ahli de Damasco); com a cidade, em português,
quando o nome já é de um clube de outro país no banco ou nos pacotes (Al-Jaish de Damasco, Al-Shorta de Damasco,
Al-Wahda de Damasco, Al-Ittihad de Alepo, Al-Ahli de Damasco, Al-Jazira de Hasaka, Al-Arabi de
Sweida, Al-Sahel de Tartus) ou de outro clube da Síria (Al-Shorta de Alepo); "Alepo" é a forma portuguesa (Wikipédia
em português, "Alepo"; conferido em 24/12/2026). Sem a cidade conhecida, o Al-Nasr de
1976/77 a 1979/80 leva o país: "Al-Nasr (Síria)". As grafias variam muito (Hottin, Hottine; Teshrin, Teshrine,
Tishreen; Al-Shorta, Al-Shourta; Al-Foutoua, Al-Futuwa, Al-Fotuwa; Al-Horriya, Al-Hurriya; Jabala, Jabla, Jableh;
Al-Nwa'ir, Al-Nawair; Al-Sho'ola, Al-Shouleh, Al-Shoala, Al-Shoulah): a chave tira o "Al-", os apóstrofos, o
"SC"/"Club" e a cidade entre parênteses ou colchetes (que fica à parte, para os nomes que dependem dela).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pela
página das trocas de nome da RSSSF (syr72.html: "Between the 1969/70 and 1972/73 seasons ... many clubs changed name
following a national sports reform"), pela lista de fundação (syrfound.html), pela lista de campeões (syrchamp.html,
"Al-Ittihad (Aleppo) [formerly known as Al-Ahly (Aleppo)]", "Al-Foutoua [formerly known as Ghazy]", "Homs Al-Fidaa
[previously known as Al-Wathba]", "Al-Horriya [previously known as Al-Arabi]", "Al-Yarmouk [previously known as
Al-Soori]") e pelos artigos dos clubes na Wikipédia em inglês (data/coleta/syr-1/wikipedia/clubes/):
- troca de nome, o mesmo clube (a reforma de 1971/72 e as de 2025):
  - Al-Ittihad de Alepo = Al-Ahly (Aleppo) (1966/67 a 1969/70) = Al-Ittihad (1972) = Ahli Aleppo / Al-Ittihad Ahli
    (2025): a RSSSF conta os 8 títulos juntos;
  - Al-Ahli de Damasco = Al-Ahly (Damascus) (até 1970) = Al-Majd (1972 a 2025; syrfound: "Al-Majd SC - Damascus
    (founded as Al-Ahly)") = Damascus Al-Ahli (2025; a RSSSF de 2025/26: "Al-Ahli (Damascus)");
  - Homs Al-Fidaa = Al-Fidaa (Homs) (até 1970) = Al-Wathba (1972 a 2025; syrfound: "Al-Wathba - Homs (founded as
    Alfedaa Club)"; a RSSSF de 2025/26: "Al-Wathba were renamed Homs Al-Fidaa");
  - Al-Karama = Al-Wahda (Homs) (1968/69 e 1969/70) = Khalid bin Walid (syrfound: "changed to Al-Wahda in 1957 and then
    Al-Karama in 1971");
  - Al-Wahda de Damasco = Al-Qasioun (Damascus) (até 1970; syrfound: "Al-Qasioun ... now known as Al-Wahda");
  - Al-Foutoua = Al-Ghazy (Deir ez-Zor) (até 1970);
  - Al-Horriya = Al-Arabi (Aleppo) (1969/70; syrfound: "formed as Al-Arabi Sports Club and changed name on 10/08/1972");
  - Homenetmen Aleppo = Al-Soori (Aleppo) (até 1970) = Al-Yarmouk (1971 a 1981/82): o artigo da Wikipédia ("Homenetmen
    Aleppo Club, formerly known as Al-Yarmouk ... Between 1925 and 1946 ... Homenetmen Aleppo ... In 1946, the name was
    changed to Al-Nadi As-Souri ... until 1971 when it was renamed Al-Yarmouk"); o nome de hoje, como o Homs Al-Fidaa e
    o Al-Ahli de Damasco;
  - Al-Jazira de Hasaka = Al-Hasaka (Hasaka) (até 1970); a RSSSF põe o "Al-Jazira" de 2009/10 e 2010/11 em Damasco
    (os jogos da guerra), mas é o mesmo clube: a Wikipédia liga o "Al-Jazeera" dessas temporadas ao "Al-Jazeera SC
    Hasakah";
  - Al-Jihad = Al-Shabiba (Qamishli, 1971); Al-Taliya = Omayya (Hama, 1971; é outro clube que o Umayya de Idlib);
  - Hottin = Al-Sahel (Latakia) (1966/67; syr72: "Al-Sahel were renamed Hottin"; é outro clube que o Al-Sahel de Tartus
    de 2018/19 em diante, fundado em 1970);
  - Teshrin = Al-Jalaa (Latakia) (1967/68) = Al-Qadisiya (Latakia) (1974/75 e 1975/76): syr72 ("Al-Jalaa were renamed
    Al-Qadisiya"); a fusão com o Al-Nahda em 1976 continua o clube (syrfound: "Teshrine Sports Club - Latakia (formed
    as Al-Qadissiya and renamed Teshrine in 1976 after merger with Nahda)", a fundação de 1947 do Qadisiya);
  - Al-Shoulah (Daraa) = Al-Sho'ola (1991/92) = Al-Shouleh (1993/94) = Al-Shoala (1997/98);
  - Musfat Baniyas = Baniyas Refinery (a Wikipédia: "Musfat Baniyas"); Al-Herafyeen = Herafio (Alepo); Afrin = Efrin;
    Al-Nidal = Al-Nidhal (Damasco; os anos 70 e 2014/15 e 2015/16);
- refundação, outro clube: Barada (1967/68 a 1969/70, os 2 títulos) ≠ Barada (1992) (1995/96): a RSSSF diz em syr72
  que o Barada "were dissolved" depois de 1969/70, e o artigo da Wikipédia, que o clube "dissolved in 1972, but was later
  reestablished in 1992"; pela D-29 a, a refundação é outro clube (como o Kokand 1912 do Uzbequistão). A lista de
  campeões da RSSSF põe os títulos no "Barada (Damascus) [temporarily known as Thowra]", sem dizer de quem são hoje.
  Confirmado em 24/12/2026 pelo site do clube (baradaclub.net, "بردى شيخ الأندية السورية", cópia do Archive de
  20/12/2017): a licença do Barada foi cancelada em 1972 pela lei 38 e ele entrou na fusão do Al-Thawra (com Al-Fityan,
  Suriya, Al-Nidaa e Al-Midan); o clube "voltou à luz em 1992 com o mesmo nome" ("التأسيس الثاني", a 2ª fundação). É
  refundação: os 2 títulos ficam no Barada (1926); a Wikipédia em árabe ("نادي بردى") diz o mesmo ("تم حل الفريق في
  عام 1972 ... تم إعادة تأسيسه لاحقًا في عام 1992");
- separados: Al-Shorta de Damasco ≠ Al-Shorta de Alepo (syrfound: "Al-Shourta SC - Aleppo (dissolved 2002)"; jogaram
  juntos de 1993/94 a 1995/96 e de 1998/99 a 2000/01); Al-Arabi de Sweida (1986/87) ≠ Al-Horriya; Umayya (Idlib, 1991/92
  em diante) ≠ Al-Taliya; Al-Sahel de Tartus ≠ Hottin; Al-Nasr (Síria) (1976/77 a 1979/80), sem a cidade.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Syrian Cup / FA Cup / Presidents' Cup, a Super Cup, a 2ª divisão, a repescagem ("Promotion/Relegation Playoff" de 1974/75), o playoff da Copa da AFC de 2022/23 e 2023/24, as ligas de cidade (Damasco 1942, Aleppo 1966) e 2026/27; os 28 resultados do Al-Jaish em 1978/79 e os 12 do Al-Shorta no grupo A de 1979/80 ("Results Al-Jaish", "Results Al-Shorta"), que a página dá sem o mando.
- **Edições sem jogos:** 13 (1967/68, 1968/69, 1969/70, 1972/73, 1974/75, 1975/76, 1976/77, 1978/79, 1984/85, 1988/89, 1990/91, 1994/95, 2025/26).
- **Edições sem jogos** (13): 1967/68, 1968/69, 1969/70, 1972/73, 1974/75, 1975/76, 1976/77, 1978/79, 1984/85, 1988/89, 1990/91, 1994/95, 2025/26.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 2011/12 e 2025/26 sem todos os jogos: o Soccerway tem só parte (cerca de 109 jogos de 2011/12, a partir da 3ª rodada, e as rodadas 18 a 30 de 2025/26) e não fecha a tabela; os anos antigos fecharam por falta de prova em 30/12.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/syr-1.md`):

- SYR1-001 (media) B rebaixados — 2001/02; 2015/16: a RSSSF chama de queda: syr02 "Al-Jihad (Qameshli) and Teshrin (Latakia) were excluded from the championship ... are relegated and all their matches declared void" ("-.Al-Jihad 21 ... Relegated", "-.Teshrin 21 ... Relega
- SYR1-002 (media) B classificação — 1994/95: a RSSSF syr95 só tem o campeão do quadrangular e "Relegated: Al Wathba and Al Jazira"; a liga tinha 12 clubes ("League extended from 12 to 14 clubs"): os rebaixados não são o 4º e o 5º (é o caso "rebaixado sem posição co
- SYR1-003 (media) D artilheiros — 1987/88; 1990/91; 1995/96; 1996/97; 2003/04: a "List of Syrian Premier League top scorers" da Wikipédia en (fonte que a coleta não usou) dá o mesmo jogador com 11, 11, 17, 25 e 21 gols; bate em 6 (1988/89 Kdaymati 15, 1989/90 Birini 13, 1991/92 Afash 19, 1998/99 Ka
- SYR1-004 (baixa) C datas (D-228) — 1998/99: a RSSSF syr99 dá "Round 17 [Feb 31-Mar 2]", dia que não existe; as rodadas são semanais, às quintas e sextas: a 16ª em 18 e 19/02 e a 18ª em 4 e 5/03 (o padrão dá 25 e 26/02). O intervalo que a página garante é o entre a
- SYR1-008 (baixa) D autores (grafias) — 1998/99 a 2004/05: a regra da coleta e a D-313 juntam as grafias do mesmo jogador no mesmo clube e temporada (apóstrofo, "Al-", letra trocada); há falsos positivos (2003/04 Umayya "Saeed" x "Samer Al-Yaziji"). Os artilheiros da syr-1 são o

## 10. Arquivos e comandos

Código em `coleta/syr-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Liga síria no ogol ("liga-siria", id 484): guarda a página da competição (data/coleta/syr-1/ogol/ |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga da Síria para data/coleta/syr-1/rsssf/: a lista de campeões (syrchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/syr-1/wikipedia/: |
| `campeoes.py` | Campeão, vice e 3º de cada temporada da liga da Síria pela lista da RSSSF (data/coleta/syr-1/rsssf/syrchamp.html: |
| `clubes_syr.py` | Identidade dos clubes da liga da Síria: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga da Síria, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga da Síria, já com o nome de exibição dos clubes (clubes_syr.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Sírio (syr-1) em data/coleta/syr-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga da Síria (data/coleta/syr-1/rsssf/, pasta tabless/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga da Síria em fases, pela página da RSSSF. Cópia do coleta/bhr-1/parte2.py (o mesmo mecanismo, que |
| `relatorio.py` | Escreve o relatório da coleta da liga da Síria (docs/coleta/syr-1.md) a partir do pacote e de data/coleta/syr-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/syr-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-syr-1/`.
- Pacote: `data/coleta/syr-1/pacote/`; relatório: `docs/coleta/syr-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/syr-1/baixar_ogol.py
python coleta/syr-1/baixar_rsssf.py
python coleta/syr-1/baixar_wikipedia.py
python coleta/syr-1/importar.py
python coleta/syr-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py syr-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

