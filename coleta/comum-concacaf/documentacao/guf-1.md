# Campeonato Franco-Guianense (`guf-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/guf-1/pacote/`, do código `coleta/guf-1/` e do relatório `docs/coleta/guf-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 63, de 1962/63 a 2024/25; 37 sem jogos.
- **Jogos:** 3226 (3207 com placar); **gols:** 9896; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 45; **artilheiros:** 3 edições com artilheiro (3 linhas, com empates).
- **Classificação final:** 63 edições; **tabelas publicadas guardadas para conferência:** 319 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga da Ligue de Football de la Guyane (criada em 1962), a Division d'Honneur até 2016/17 e a Régional 1 desde 2017/18, de 1962/63 a 2024/25: uma edição por título da lista de campeões da RSSSF (61 títulos) e 2020/21 e 2021/22, abandonados sem campeão. Pontos corridos (2021/22 e 2022/23 em dois grupos; 2022/23 com o playoff do título). Pontuação de 4 por vitória, 2 por empate e 1 por derrota de 1996/97 em diante (3-2-1 em 1992/93). Até 1995/96 quase só o campeão (e algumas tabelas finais); jogos de 1996/97 em diante (sem 2000/01, 2001/02, 2019/20 e 2020/21; os de 2024/25 do ogol). Ficam de fora os títulos de antes da liga, as copas, as divisões de baixo e a 2025/26.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão da Guiana Francesa (guf-1), uma por título, como na lista de campeões da RSSSF
(tablesf/frguychamp.html, parte "Ligue de Guyane"). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a era da liga
(a Ligue de Football de la Guyane, criada em 1962) inteira, de 1962/63 a 2024/25: os 61 títulos e as 2 temporadas
abandonadas sem título (2020/21 e 2021/22), 63 edições.

- a 1ª divisão é a Division d'Honneur até 2016/17 e a Régional 1 de 2017/18 em diante (o mesmo campeonato, só com a troca de
  nome); não há ligas paralelas nem dois torneios por ano;
- 2019/20 entra como título (Olympique de Cayenne, o 1º da tabela da parada pela pandemia); 2024/25 teve as 10 últimas
  rodadas canceladas e o campeão saiu da tabela (US Sinnamary);
- 2021/22: dois grupos, abandonado; 2022/23: dois grupos e o playoff do título entre os primeiros (Geldar x Etoile Matoury);
- 26 títulos só com o campeão, sem página, e 2 com página só com o campeão (1964/65 e 2001/02); 1984/85 e 1994/95 só com
  os dois primeiros da tabela; 1981/82, 1985/86, 1988/89, 1990/91 e 1992/93 só com a tabela (1981/82 também com os jogos das
  duas últimas rodadas); 2019/20, 2020/21 e 2024/25 só com a tabela (as duas primeiras, da parada);
- ficam de fora os 5 títulos de antes da liga (1936/37? a 1957/58, todos do ASL Le Sport Guyanais), as copas (Coupe de
  Guyane, Coupe de France zona Guiana, UNAF, Coupe des Savanes, Coupe Municipale de Cayenne), a 2ª divisão (Promotion
  d'Honneur / Régional 2, e a "Première Division" de 1972/73 e 1988/89, que era a 2ª divisão), a Régional 3, a repescagem
  contra o clube da 2ª divisão ("Promotion/Relegation Playoff") e a 2025/26, que não está na RSSSF.

Pontuação (conferida nas tabelas): 4 por vitória, 2 por empate e 1 por derrota ("4-2-1 points system") de 1996/97 em diante;
3-2-1 em 1992/93 (a única tabela completa antes disso); nos outros anos antigos a página não deixa ver (fica vazio).
```

**Edições:** 63, uma por título da Ligue de Guyane, como a lista de campeões da RSSSF (`frguychamp.html`, 61 títulos de 1962/63 a 2024/25), e 2020/21 e 2021/22, abandonados sem campeão. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a era da liga, criada em 1962 (a Division d'Honneur até 2016/17 e a Régional 1 desde 2017/18). 2019/20 entra como título (Olympique de Cayenne, o 1º da tabela da parada). Ficam de fora os 5 títulos de antes da liga (1936/37? a 1957/58, todos do ASL Le Sport Guyanais, com o ano incerto), as copas (Coupe de Guyane, Coupe de France, UNAF, Coupe des Savanes, Coupe Municipale de Cayenne), a 2ª divisão (Promotion d'Honneur / Régional 2, e a "Première Division" de 1972/73 e 1988/89), a Régional 3, a repescagem contra o clube da 2ª divisão e a 2025/26, que não está na RSSSF.

**Clubes:** nomes e identidades no começo de `coleta/guf-1/clubes_guf.py` (CSC de Cayenne = AS Club Colonial = CSCC, renomeado em 2006/07; ASL Sport Guyanais = ASL Le Sport Guyanais; ASC Le Geldar = Geldar; SC Kouroucien = SC Kourou; AS Javouhey = AS Jahouvey (a grafia da RSSSF) = ASJ Mana = AOJ Mana, pela D-219; o AS Etoile Matoury, o Kourou FC, o AS Oyapock e o FC Oyapock separados...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2002/03, 2005/06, 2008/09.
- **Edições sem tabela para conferir** (42): 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 2000/01, 2001/02, 2019/20, 2020/21, 2024/25.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 4): 1981/82, 1996/97, 1997/98, 1998/99.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2003/04 (92 de 90), 2004/05 (92 de 90), 2007/08 (134 de 132), 2010/11 (133 de 132), 2013/14 (133 de 132), 2014/15 (133 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 12 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 501 | 66% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 956 | 73% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1215 | 97% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 542 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1962/63 a 1980/81:  clubes
- 1981/82: 12 clubes
- 1982/83 a 1984/85:  clubes
- 1985/86: 12 clubes
- 1986/87 a 1989/90:  clubes
- 1990/91: 12 clubes
- 1991/92:  clubes
- 1992/93: 12 clubes
- 1993/94 a 1995/96:  clubes
- 1996/97 a 2000/01: 12 clubes
- 2001/02:  clubes
- 2002/03: 12 clubes
- 2003/04 a 2004/05: 10 clubes
- 2005/06: 11 clubes
- 2006/07 a 2016/17: 12 clubes
- 2017/18: 13 clubes
- 2018/19 a 2019/20: 12 clubes
- 2020/21: 15 clubes
- 2021/22: 17 clubes
- 2022/23: 19 clubes
- 2023/24 a 2024/25: 14 clubes

**Pontos por vitória:**

- 1962/63 a 1991/92: 
- 1992/93: 3
- 1993/94 a 1995/96: 
- 1996/97 a 2000/01: 4
- 2001/02: 
- 2002/03 a 2024/25: 4

**Nome oficial:**

- 1962/63 a 2024/25: Campeonato Franco-Guianense <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1962/63 a 1980/81: só o campeão
- 1981/82: jogos incompletos; pontos corridos
- 1982/83 a 1983/84: só o campeão
- 1984/85: só o campeão e o vice
- 1985/86: sem jogos (só a tabela final)
- 1986/87 a 1987/88: só o campeão
- 1988/89: sem jogos (só a tabela final)
- 1989/90: só o campeão
- 1990/91: sem jogos (só a tabela final)
- 1991/92: só o campeão
- 1992/93: sem jogos (só a tabela final)
- 1993/94: só o campeão
- 1994/95: só o campeão e o vice
- 1995/96: só o campeão
- 1996/97 a 1998/99: jogos incompletos; pontos corridos
- 1999/00: pontos corridos
- 2000/01: sem jogos (só a tabela final)
- 2001/02: só o campeão
- 2002/03 a 2018/19: pontos corridos
- 2019/20 a 2020/21: sem jogos (só a tabela final)
- 2021/22: 2 grupos
- 2022/23: 2 grupos + mata-mata
- 2023/24 a 2024/25: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2022/23: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 33 edições
- lista de campeões da RSSSF: 30 edições

**Observações das edições:**

- 1962/63: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1963/64: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1964/65: só o campeão (lista da RSSSF): a página da temporada (frguy65) tem só o campeão ("Champions: Saint-Georges (may refer to 1964 season)") e a final da copa
- 1965/66: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1966/67: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1967/68: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1968/69: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1969/70: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1970/71: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1971/72: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1972/73: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1973/74: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1974/75: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1975/76: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1976/77: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1977/78: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1978/79: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1979/80: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1980/81: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1981/82: jogos incompletos: a página tem só a tabela final (só com os pontos) e os jogos das duas últimas rodadas (21 e 22)
- 1982/83: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1983/84: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1984/85: só o campeão e o vice: a página da temporada (frguy85) tem só os dois primeiros da tabela final ("Top Final Table")
- 1985/86: só a tabela: a página da RSSSF não tem os jogos
- 1986/87: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1987/88: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1988/89: só a tabela: a página da RSSSF não tem os jogos
- 1989/90: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1990/91: só a tabela: a página da RSSSF não tem os jogos
- 1991/92: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1992/93: só a tabela: a página da RSSSF não tem os jogos
- 1993/94: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1994/95: só o campeão e o vice: a página da temporada (frguy95) tem só os dois primeiros da tabela final ("Top of Final Table")
- 1995/96: só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada
- 1996/97: jogos incompletos: a página não tem quatro jogos da 14ª rodada (três adiados e um sem resultado), e a tabela final tem só os pontos
- 1997/98: jogos incompletos: a página tem as 21 rodadas, mas sem parte dos jogos, e a tabela não é a final (18 a 21 jogos por clube)
- 1998/99: jogos incompletos: a página não tem a 21ª rodada ("missing") nem dois jogos adiados; a tabela é a dos jogos conhecidos
- 2000/01: só a tabela: a página da RSSSF não tem os jogos
- 2001/02: só o campeão (lista da RSSSF): a página da temporada (frguy02) tem só o campeão ("No further data available")
- 2019/20: só a tabela da parada ("Table at abandonment"; pandemia de covid-19): o campeão é o 1º dela (lista da RSSSF)
- 2020/21: só as tabelas dos dois grupos na parada ("Tables at abandonment"): a página da RSSSF não tem os jogos; campeonato abandonado (pandemia de covid-19; lista da RSSSF: "abandoned"; a página: "no title awarded, no relegation"), sem título; a classificação são as tabelas dos dois grupos na parada
- 2021/22: campeonato abandonado (lista da RSSSF: "abandoned"; a página: "league appears to have been abandoned"), sem título
- 2024/25: a página da RSSSF tem só a tabela: os jogos das rodadas 1 a 16 vêm do ogol (D-220); as 10 últimas rodadas foram canceladas ("the remaining 10 rounds were cancelled") e o campeão é o 1º da tabela

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- ASL Sport Guyanais: 12
- ASC Le Geldar: 11
- CSC de Cayenne: 7
- US Matoury: 7
- AJ Saint-Georges: 6
- USL Montjoly: 5
- US Sinnamary: 4
- AS Javouhey: 2
- AS Etoile Matoury: 2
- Racing Club (Guiana Francesa): 1
- SC Kouroucien: 1
- US Macouria: 1
- ASC Agouado: 1
- Olympique de Cayenne: 1
- Sem campeão: 2020/21, 2021/22

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1962/63 | Racing Club (Guiana Francesa) | — |
| 1963/64 | ASL Sport Guyanais | — |
| 1964/65 | AJ Saint-Georges | — |
| 1965/66 | ASL Sport Guyanais | — |
| 1966/67 | ASL Sport Guyanais | — |
| 1967/68 | ASL Sport Guyanais | — |
| 1968/69 | ASL Sport Guyanais | — |
| 1969/70 | ASL Sport Guyanais | — |
| 1970/71 | ASL Sport Guyanais | — |
| 1971/72 | ASL Sport Guyanais | — |
| 1972/73 | ASL Sport Guyanais | — |
| 1973/74 | ASL Sport Guyanais | — |
| 1974/75 | USL Montjoly | — |
| 1975/76 | USL Montjoly | — |
| 1976/77 | CSC de Cayenne | — |
| 1977/78 | CSC de Cayenne | — |
| 1978/79 | CSC de Cayenne | — |
| 1979/80 | USL Montjoly | — |
| 1980/81 | USL Montjoly | — |
| 1981/82 | USL Montjoly | ASL Sport Guyanais |
| 1982/83 | AJ Saint-Georges | — |
| 1983/84 | AJ Saint-Georges | — |
| 1984/85 | ASC Le Geldar | ASL Sport Guyanais |
| 1985/86 | ASL Sport Guyanais | ASC Le Geldar |
| 1986/87 | ASL Sport Guyanais | — |
| 1987/88 | ASC Le Geldar | — |
| 1988/89 | ASC Le Geldar | ASL Sport Guyanais |
| 1989/90 | SC Kouroucien | — |
| 1990/91 | CSC de Cayenne | ASC Le Geldar |
| 1991/92 | CSC de Cayenne | — |
| 1992/93 | US Sinnamary | Régina |
| 1993/94 | US Sinnamary | — |
| 1994/95 | AS Javouhey | US Sinnamary |
| 1995/96 | CSC de Cayenne | — |
| 1996/97 | US Sinnamary | ASC Le Geldar |
| 1997/98 | AS Javouhey | US Matoury |
| 1998/99 | AJ Saint-Georges | EF Iracoubo |
| 1999/00 | AJ Saint-Georges | SC Kouroucien |
| 2000/01 | ASC Le Geldar | US Sinnamary |
| 2001/02 | AJ Saint-Georges | — |
| 2002/03 | US Matoury | ASC Le Geldar |
| 2003/04 | ASC Le Geldar | CSC de Cayenne |
| 2004/05 | ASC Le Geldar | Cosma Foot |
| 2005/06 | US Matoury | ASC Le Geldar |
| 2006/07 | US Macouria | ASC Le Geldar |
| 2007/08 | ASC Le Geldar | US Matoury |
| 2008/09 | ASC Le Geldar | CSC de Cayenne |
| 2009/10 | ASC Le Geldar | US Matoury |
| 2010/11 | US Matoury | ASC Le Geldar |
| 2011/12 | US Matoury | ASC Le Geldar |
| 2012/13 | ASC Le Geldar | US Matoury |
| 2013/14 | US Matoury | ASC Le Geldar |
| 2014/15 | CSC de Cayenne | US Matoury |
| 2015/16 | US Matoury | ASC Le Geldar |
| 2016/17 | US Matoury | ASC Remire |
| 2017/18 | ASC Le Geldar | AS Etoile Matoury |
| 2018/19 | ASC Agouado | ASC Le Geldar |
| 2019/20 | Olympique de Cayenne | ASC Le Geldar |
| 2020/21 | — | — |
| 2021/22 | — | — |
| 2022/23 | AS Etoile Matoury | ASC Le Geldar |
| 2023/24 | AS Etoile Matoury | ASC Le Geldar |
| 2024/25 | US Sinnamary | AS Etoile Matoury |

**Rebaixados marcados na classificação:** 57 em 26 edições (só onde a tabela publicada marca a queda); quem mais caiu: Olympique de Cayenne (7), EF Iracoubo (6), AJ Balata Abriba (4), SC Kouroucien (4), USL Montjoly (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1999/00: Red Star (Guiana Francesa) -2
- 2003/04: CSC de Cayenne -1
- 2004/05: CSC de Cayenne -1
- 2005/06: US Sinnamary -2
- 2006/07: AJ Balata Abriba -1
- 2006/07: Cosma Foot -2
- 2006/07: AS Oyapock -1
- 2006/07: ASC Agouado -1
- 2006/07: EF Iracoubo -1
- 2006/07: AJ Saint-Georges -1
- 2007/08: CSC de Cayenne -1
- 2007/08: SC Kouroucien -4
- 2008/09: AS Oyapock -1
- 2009/10: CSC de Cayenne -1
- 2011/12: CSC de Cayenne -1
- 2011/12: AS Oyapock -1
- 2012/13: US Sinnamary -1
- 2013/14: USL Montjoly -2
- 2013/14: US Sinnamary -2
- 2014/15: US Matoury -1
- 2014/15: SC Kouroucien -1
- 2014/15: ASC Remire -1
- 2014/15: ASU Grand Santi -1
- 2014/15: US Sinnamary -1
- 2015/16: ASU Grand Santi -4
- 2015/16: USL Montjoly -2
- 2016/17: ASC Le Geldar -1
- 2016/17: CSC de Cayenne -1
- 2016/17: ASC Agouado -2
- 2016/17: ASU Grand Santi -8
- 2016/17: SC Kouroucien -1
- 2016/17: US Macouria -2
- 2016/17: Cosma Foot -2
- 2017/18: US Matoury -1
- 2017/18: ASU Grand Santi -2
- 2017/18: US Sinnamary -1
- 2017/18: EF Iracoubo -1
- 2017/18: SC Kouroucien -1
- 2018/19: US Matoury -1
- 2018/19: FC Oyapock -1
- 2018/19: ASU Grand Santi -1
- 2018/19: US Sinnamary -1
- 2018/19: ASC Ouest -2
- 2019/20: ASU Grand Santi -2
- 2019/20: AS Etoile Matoury -1
- 2020/21: AS Etoile Matoury -2
- 2020/21: US Sinnamary -1
- 2020/21: ASC Ouest -1
- 2021/22: ASC Le Geldar -1
- 2021/22: ASC Karib -1
- 2021/22: ASU Grand Santi -1
- 2021/22: FC Oyapock -1
- 2021/22: ASC Ouest -1
- 2022/23: AJ Saint-Georges -1
- 2022/23: ASC Agouado -3
- 2022/23: FC Charvein -1
- 2022/23: EF Iracoubo -1
- 2022/23: USL Montjoly -2
- 2023/24: ASU Grand Santi -1
- 2023/24: SC Kouroucien -1
- 2023/24: AJ Saint-Georges -1
- 2023/24: USC Montsinery -1
- 2023/24: ASC Karib -2
- 2023/24: Olympique de Cayenne -1
- 2024/25: ASC Agouado -1
- 2024/25: CSC de Cayenne -1
- 2024/25: Loyola OC -1
- 2024/25: SC Kouroucien -13
- 2024/25: AJ Saint-Georges -1
- 2024/25: USC Montsinery -4

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/guf-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 13)

- **frguy04 · 30:** «[reported 1-0 but apparently» → «[reported 1-0 but apparently awarded win for St.-Georges]»: a nota inteira na linha do jogo (ela quebrava ao lado do jogo de baixo)
- **frguy04 · 31:** «awarded win for St.-Georges]» → «»: o jogo sem a nota do jogo de cima
- **frguy04 · 32:** «[originally 1-2; temporarily awarded» → «[originally 1-2; temporarily awarded win for Iracoubo but later replayed]»: a nota inteira na linha do jogo (ela quebrava ao lado do jogo de baixo)
- **frguy04 · 33:** «win for Iracoubo but later replayed]» → «»: o jogo sem a nota do jogo de cima
- **frguy04 · 52:** «[originally 0-0; temporarily awarded» → «[originally 0-0; temporarily awarded win for Le Geldar but later replayed]»: a nota inteira na linha do jogo (ela quebrava ao lado do jogo de baixo)
- **frguy04 · 53:** «win for Le Geldar but later replayed]» → «»: o jogo sem a nota do jogo de cima
- **frguy04 · 35:** «[replay?]» → «»: título do jogo refeito de baixo, que ia como nota de Remire x Sinnamary
- **frguy05 · 165:** «[later]» → «[date unknown]»: "later": jogo adiado, sem data na página
- **frguy05 · 167:** «[Sep 10?, replay]» → «[date unknown]»: data com interrogação ("Sep 10?") do jogo refeito
- **frguy2011 · 204:** «[Apr 21, replay]» → «[Apr 21]»: a data do jogo refeito (a nota "replay" ia para o jogo de cima)
- **frguy2022 · 212:** «[tba]» → «[date unknown]»: "tba": jogo a marcar
- **frguy2022 · 261:** «[tba]» → «[date unknown]»: "tba": jogo a marcar
- **frguy2022 · 269:** «[tba]» → «[date unknown]»: "tba": jogo a marcar

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 6)

- **2003/04 · frguy04:30:** [wo_v, gm = None, gv = None] vitória dada ao AJ Saint-Georges ("reported 1-0 but apparently awarded win for St.-Georges"), sem gols na tabela ("w/o goals awarded match round 1")
- **2003/04 · frguy04:32:** [anulado, gm = None, gv = None] resultado anulado e jogo refeito ("temporarily awarded win for Iracoubo but later replayed"): vale o 0-2 do jogo refeito
- **2014/15 · frguy2015:211:** [decidido fora de campo, gm = None, gv = None, ambos = (0, 3, 0, 3)] derrota dada aos dois clubes ("awarded loss to both; 0-3 against Grand Santi and 1-4 against Matoury; originally 1-2"): a tabela conta 0-3 para os dois ("4 more losses than wins")
- **2014/15 · frguy2015:270:** [decidido fora de campo, gm = None, gv = None, ambos = (1, 2, 0, 4)] derrota dada aos dois clubes ("awarded loss to both; 0-4 against Sinnamary and 1-2 against Kourou"), como a tabela conta
- **2022/23 · frguy2023:336:** [decidido fora de campo, gm = None, gv = None, ambos = (0, 0, 0, 5)] o jogo refeito (5-0) valeu para o AJ Saint-Georges, que perdeu, e foi dado como derrota por 0-0 ao Agouado ("awarded 0-0 loss to Agouado; result stood for St.-Georges"): a tabela conta as duas derrotas
- **2022/23 · frguy2023:353:** [decidido fora de campo, gm = None, gv = None, ambos = (0, 0, 0, 0)] derrota por 0-0 dada aos dois clubes ("awarded 0-0 loss against both"), como a tabela conta

### Divergências entre fontes já explicadas (`EXPLICACOES`, 25)

- **1981/82:** a página tem só a tabela final, com os jogos e os pontos (sem vitórias, empates, derrotas e gols), e os jogos das duas últimas rodadas (21 e 22), sem data; a pontuação não se sabe (o campeão fez 56 pontos em 22 jogos); o "Transit" é o Transit Macouria e o "KC Kourou" fica à parte (não se sabe qual clube de Kourou é)
- **1985/86:** a classificação é a tabela da página, só com os pontos, que a própria página não sabe se é a final ("Table (unclear whether final)", da fonte [Par 88]); o topo da tabela final ("Top Final Table": Sport Guyanais e Geldar) bate com ela; o AS Sinnamary, o Mana SMA, o AS Matoury, o AC Macouria e o FC Montsinery ficam à parte (sem fonte que os ligue a outro clube)
- **1988/89:** a página tem só os seis primeiros da tabela final ("Top Final Table"), com os jogos e os pontos; a "Première Division" da mesma página (campeão US Sinnamary) é a 2ª divisão e fica fora
- **1990/91:** a página tem só a tabela final, com os jogos e os pontos; o "Maroni" e o "Saint-Laurent" ficam como na página (não se sabe o nome completo)
- **1992/93:** a página tem só a tabela final, completa; pela conta dela a pontuação era de 3 por vitória, 2 por empate e 1 por derrota; o ED Matoury e o Régina ficam à parte
- **1996/97:** a página não tem datas; faltam quatro jogos da 14ª rodada (Spatial x Mana, Montjoly x Club Colonial e Matoury x Sinnamary adiados; Saint-Georges x Kouroucien sem resultado); a tabela final, só com os pontos, põe o Geldar em 1º (67), mas a própria página diz que ela não está certa ("apparently the above table is not correct, as Sinnamary won the championship"): o Sinnamary, campeão pela lista, fica em 1º e o Geldar em 2º; a conta dos jogos da página com 4-2-1 dá os pontos da tabela de 7 dos 12 clubes (os outros 5 têm jogos faltando)
- **1997/98:** a tabela da página não é a final (18 a 21 jogos por clube; "Champions: probably ASJ Mana") e fecha com os jogos da página; as rodadas 17 a 21 não têm data; o ASJ Mana é o AS Jahouvey da lista (o AS Javouhey, D-219)
- **1998/99:** faltam a 21ª rodada ("missing") e dois jogos adiados ("ppd"); a tabela é a dos jogos conhecidos (fecha com eles, menos os gols sofridos do Red Star: 46 na tabela, 43 nos jogos) e traz entre colchetes o que seriam os pontos finais ("[69?]"), que dão a ordem da página; dois jogos "played later" ficam sem data
- **1999/00:** dois jogos da 12ª rodada não têm resultado (SC Kouroucien x ASJ Mana; Iracoubo x Club Colonial, "[home win?]") e ficam de fora: a tabela também não os conta (21 jogos para os quatro clubes), e entre colchetes traz os pontos da France Football; dois jogos adiados da 19ª rodada estão em 7 de maio, o mesmo dia da 20ª (Sinnamary, Agouado, Balata e Matoury com dois jogos no dia): fica como a página
- **2000/01:** a página tem só a tabela final, com os jogos e os pontos, sem os resultados; pontuação 4-2-1 presumida (a das páginas de antes e de depois)
- **2002/03:** Kouroucien x Cosma Foot (21ª rodada) vem só como empate ("drw"), sem placar: entra como empate sem placar conhecido, e a tabela conta o empate sem gols ("w/o goals"); Olympique x Sinnamary e Saint-Elie x Olympique vêm só com o vencedor ("lt", "bt"), sem placar; os gols do Sinnamary na tabela (43-26) têm um a mais pró e contra que os jogos (42-25), e a página não diz em qual jogo; quatro clubes caíram
- **2003/04:** Club Colonial x Saint-Georges (rodada 1) foi dado ao Saint-Georges, sem gols na tabela; Iracoubo x Matoury e Matoury x Geldar foram dados a um lado e depois jogados de novo: ficam anulados, e valem os jogos refeitos; várias rodadas em dois dias ("[Jan 17,18]") e jogos "played later" ficam sem data
- **2004/05:** Iracoubo x Sinnamary (18ª rodada, 1-3) foi anulado e jogado de novo (3-1, em setembro?): por isso só um clube caiu, e a liga seguinte teve 11 clubes; Agouado x Matoury foi abandonado aos 48' (campo impraticável) e jogado de novo
- **2005/06:** a tabela dá ao Cosma Foot 8 vitórias, 6 empates e 6 derrotas (50 pontos); os jogos da página dão 7, 8 e 5, com os mesmos gols, e os adversários fecham: a página não diz em qual jogo está a diferença; depois da temporada a 1ª divisão passou a 12 clubes, e o Iracoubo e o Saint-Georges escaparam do rebaixamento
- **2006/07:** a tabela traz entre parênteses gols de outra fonte ("differently reported goal records"): ficam os da tabela, que fecham com os jogos; o Club Colonial passou a se chamar CSCC (Club Sportif et Culturel de Cayenne)
- **2008/09:** a tabela dá um gol a mais ao Cosma Foot e um sofrido a mais ao AS Oyapock que os dois jogos entre eles na página (Oyapock 1-3 Cosma e Cosma 3-0 Oyapock); a página não sabe por que o Saint-Georges e o Oyapock ficaram na 1ª divisão e o Iracoubo caiu: fica o rebaixamento que a tabela marca (o Iracoubo)
- **2009/10:** a tabela marca o Cosma Foot e o Olympique como rebaixados, mas a página diz que no fim caiu o AS Oyapock no lugar do Olympique ("eventually Oyapock were relegated instead of Olympique")
- **2013/14:** o ASC Agouado ficou em último por não manter as categorias de base ("ranked last for failing to maintain enough youth teams"); o AJ Saint-Georges perdeu a repescagem com o SC Kouroucien, da 2ª divisão (fica fora), e caiu
- **2014/15:** dois jogos foram dados como derrota aos dois clubes ("awarded loss to both"): Grand Santi x Matoury e Kourou FC x Sinnamary; a tabela conta as duas derrotas ("4 more losses than wins"); o Kourou FC ficou em último por não manter as categorias de base
- **2015/16:** a tabela de cima da página marca o EF Iracoubo como rebaixado, e a de baixo, o Cosma Foot; a nota diz que o Cosma ficou e o Iracoubo caiu ("it is unclear why Cosma Foot remained at the top level and EF Iracoubo were relegated"): fica assim
- **2016/17:** a repescagem foi cancelada e a 1ª divisão de 2017/18 passou a 13 clubes ("unforeseen 2-month interruption of league")
- **2021/22:** dois grupos (A e B); o campeonato foi abandonado ("league appears to have been abandoned"); os jogos sem resultado (a marcar, "tba", ou sob protesto) ficam de fora; Geldar x Agouado não foi jogado ("n/p")
- **2022/23:** dois grupos (A e B) e o playoff do título entre os primeiros (AS Etoile Matoury 3-0 ASC Le Geldar); dois jogos do grupo B foram dados como derrota aos dois clubes ("awarded losses against both"), como a tabela conta
- **2024/25:** as 10 últimas rodadas foram canceladas: a tabela é a de 16 rodadas; o AJ Saint-Georges e o USC Montsinery foram excluídos ("Excluded") e ficam no fim; o SC Kouroucien perdeu a repescagem com o Cosma Foot, da 2ª divisão (fica fora), e caiu
- **2024/25:** os jogos são os 112 das rodadas 1 a 16 do ogol (data/cache/ogol-guf-1/189053.json; D-220, GUF1-002), com o placar de campo; a RSSSF não tem os jogos, e a classificação continua a tabela dela (frguy2025), com os pontos tirados e os jogos dados pela liga; ficam de fora as rodadas 17 a 26 ("ANU" no ogol), inclusive 3 jogos da 20ª rodada que o ogol traz com placar em 23/06/2025, depois do cancelamento (a tabela da RSSSF dá 16 jogos a todos); a soma dos jogos dá a tabela da RSSSF em vitórias, empates e derrotas em 9 dos 14 clubes; as diferenças maiores são do SC Kouroucien (-13 pontos na tabela) e do USC Montsinery (-4), punidos pela liga

### Identidade dos clubes

Regras em `coleta/guf-1/clubes_guf.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão da Guiana Francesa: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesf/frguychamp.html, em data/coleta/guf-1/rsssf/: "Number of Titles" dá o nome e a cidade de cada campeão) e as tabelas
das páginas de 1997/98 em diante, que trazem o nome completo ("ASC Le Geldar", "AJ Saint-Georges"), enquanto os jogos vêm com
o nome curto ("Geldar", "St-Georges"):
- CSC de Cayenne (Club Sportif et Culturel de Cayenne) = CSC Cayenne = CSCC = AS Club Colonial = Club Colonial = Colonial (a
  lista: "CSC de Cayenne [includes 6 as AS Club Colonial (Cayenne)]"; o nome mudou em 2006/07); não é o Club Colonial da
  Martinica;
- ASL Sport Guyanais (Cayenne) = ASL Le Sport Guyanais = Sport Guyanais = Sports Guyanais = AS Sport Guyanais (2002/03) = "ASI
  Sport Guyanais" (1997/98, erro de digitação);
- ASC Le Geldar (Kourou) = Le Geldar = Geldar = ASC Geldar = Geldar Kourou = Geldar de Kourou = Le Geldar Kourou = "ASC Gelder"
  (1999/00) e "Gildar" (1997/98), erros de digitação;
- SC Kouroucien (Kourou) = Kouroucien = SC Kourou (1985/86 a 2002/03: em 2002/03 a página usa os dois nomes para o mesmo
  clube); o KC Kourou de 1981/82, o Kourou FC (2014/15 em diante) e o Geldar são outros clubes;
- AJ Saint-Georges (Cayenne) = Saint-Georges = St-Georges = St.-Georges = St Georges = AJ St-Georges = AJ St George = ASJ Saint
  Georges (1996/97); não é o AS Oyapock nem o FC Oyapock, de Saint-Georges-de-l'Oyapock;
- AS Javouhey (Mana) = AS Jahouvey (a grafia da RSSSF: "AS Jahouvey (Mana)" na lista, no título de 1997/98, que a página dá ao
  ASJ Mana) = ASJ Mana = AOJ Mana (Association omnisports Javouhey de Mana; "AO Javouhey de Mana" no ogol) = "Mana" (1990/91,
  1992/93 e de 2005 em diante): um clube só pela D-219 (opção A, 24/12/2026; GUF1-003): a Wikipédia fr tem um artigo só
  ("Association omnisports Javouhey de Mana", com os títulos de 1994/95 e 1997/98) e o ogol dá ao AOJ Mana o nome "Javouhey";
  o nome certo é Javouhey (a aldeia de Javouhey, em Mana: Wikipédia fr e en, Soccerway, ogol); o "Mana SMA" de 1985/86 e o
  FC Charvein (de Mana) ficam à parte;
- US Matoury = Matoury = "Mantoury" (1997/98, erro de digitação); o ED Matoury (1992/93), o AS Matoury (1985/86) e o AS Etoile
  Matoury (2015/16 em diante) ficam à parte;
- US Macouria = Macouria = "US Marcouria" (1996/97, erro de digitação); o Transit Macouria (= "Transit", 1981/82) e o AC
  Macouria (1985/86) ficam à parte;
- USL Montjoly = Montjoly; US Sinnamary = Sinnamary (o "AS Sinnamary" de 1985/86 fica à parte, sem fonte que ligue os dois);
  EF Iracoubo (Etoile Filante) = Iracoubo; ASC Remire = Remire = Rémire; US Saint-Élie = US Saint Elie = AS Saint-Elie =
  Saint-Elie (o único clube de Saint-Élie; a página de 2000/01 dá o "AS Saint-Elie" como promovido de volta depois do
  rebaixamento do "US Saint Elie" em 1998/99); AJ Balata Abriba = Balata Abriba = AJ Balata = Balata = "AJ Balata Abrida"
  (1999/00); Cosma Foot = Cosma; ASC Agouado = Agouado; ASC Black Stars = Black Stars; ASU Grand Santi = Grand Santi; AS
  Awala = Awala; FC Spatial = Spatial; Olympique de Cayenne = Olympique = Olympique Cayenne; AS Oyapock (2005/06 a 2011/12) e
  FC Oyapock (2018/19 em diante) separados, sem fonte que ligue os dois;
- homônimo de clube do banco leva o país: Racing Club e Red Star (Guiana Francesa);
- cidades da Wikipédia en (Clubs, 2022/23) e fr (2016/17) (GUF1-006, revisão de 24/12): ASC Agouado = Apatou, ASC Karib =
  Cayenne, ASC Ouest = Saint-Laurent-du-Maroni, Loyola OC = Remire-Montjoly, Dynamo de Soula = Macouria, Cosma Foot =
  Saint-Laurent-du-Maroni.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (38) e com parte dos jogos (4):** 28 só com o campeão (26 sem página; 1964/65 e 2001/02 com página só com o campeão); 1984/85 e 1994/95 só com o campeão e o vice (os dois primeiros da tabela); 1985/86, 1988/89 (os seis primeiros), 1990/91, 1992/93, 2000/01, 2019/20 e 2020/21 só com a tabela; 2024/25 com a tabela da RSSSF e os 112 jogos do ogol (D-220); 1981/82 (a tabela e as duas últimas rodadas), 1996/97, 1997/98 e 1998/99 com parte dos jogos. Das 21 edições com todos os jogos, 18 fecham com as tabelas da página; 2002/03, 2005/06 e 2008/09 têm uma diferença da própria página (explicada abaixo).
- **Edições sem jogos** (37): 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 2000/01, 2001/02, 2019/20, 2020/21.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Sem página da RSSSF, 26 títulos ficam só com o campeão: 1962/63, 1963/64, 1965/66 a 1980/81, 1982/83, 1983/84, 1986/87, 1987/88, 1989/90, 1991/92, 1993/94 e 1995/96. Mais 2 têm página só com o campeão (1964/65 e 2001/02) e 2 só com os dois primeiros da tabela (1984/85 e 1994/95). Fonte que resolveria: a Ligue de Football de la Guyane, o France-Guyane da época ou a France Football, que a página de 1999/00 cita.
- 7 edições têm só a tabela: 1985/86 (só pontos, e a página não sabe se é a final), 1988/89 (os seis primeiros), 1990/91 e 2000/01 (só pontos), 1992/93, 2019/20 e 2020/21 (na parada). A 2020/21 fica só com a tabela: os 60 jogos do ogol do cache (150135.json) ficam fora (D-220). A 2024/25 tem os 112 jogos das rodadas 1 a 16 do ogol (D-220 A, 189053.json), e a classificação é a tabela da RSSSF. Outras 4 têm só parte dos jogos: 1981/82 (as rodadas 21 e 22), 1996/97, 1997/98 e 1998/99. Nos anos antigos a pontuação fica vazia (só 1992/93, com 3-2-1, deixa conferir); 0 gols com autor; artilheiros só o 1º de cada ano, de 2004/05 a 2006/07 (RSSSF + Wikipédia en, D-75).
- Identidades: AS Javouhey = ASJ Mana = AOJ Mana = "AO Javouhey de Mana" (ogol) = "Mana" (D-219 A; o "AOJ Mana" deixou de ser clube à parte, e a grafia "Jahouvey" fica nos nomes da fonte); US Saint-Élie = AS Saint-Elie. Ficam separados: AS Sinnamary (1985/86) do US Sinnamary, AS Oyapock do FC Oyapock, KC Kourou do SC Kouroucien e do Kourou FC, Mana SMA, FC Charvein, AS Matoury, AC Macouria e FC Montsinery.
- Rebaixados: US Macouria em 2001/02, no fim, sem posição (frguy02); o Olympique de Cayenne de 2010/11 e 2011/12 fica rebaixado, com a nota de que jogou a seguinte. 2002/03: o "drw" Kouroucien x Cosma Foot entra como empate sem placar conhecido.
- Ficam fora os 5 títulos de antes de 1962, as copas, a Promotion d'Honneur/Régional 2 e 3, a repescagem e a 2025/26, que não está na RSSSF. Escudos: o ogol tem a liga (competição 1738, edição /edicao/liga-da-guiana-francesa-2026-27/222067), mas às vezes devolve a página de outra competição no mesmo endereço; conferir o <title> antes de usar. 67 temporadas baixadas (data/cache/ogol-guf-1/), 28 clubes com nome no ogol.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/guf-1.md`):

- GUF1-001 (alta) B rebaixados — 2001/02: a página da temporada diz "Champions: AJ Saint-Georges. No further data available. Relegated: US Macouria. Promoted: EF Iracoubo" (linhas 11-13); o US Macouria não joga 2002/03 e volta em 2003/04 ("Promoted: ASC Remire a
- GUF1-002 (media) C jogos (fonte nova) — 2024/25 (e 2020/21): o ogol (cache da coleta, data/cache/ogol-guf-1/189053.json, baixado só para os escudos) tem os 112 jogos das rodadas 1 a 16 da 2024/25 com placar (as rodadas 17 a 26 vêm "ANU"); a soma dá a tabela da RSSSF em vitórias, e
- GUF1-003 (media) E clubes (identidade e nome) — 1994/95 a 2000/01; 2008/09 a 2016/17: o nome certo é Javouhey (a aldeia de Javouhey, em Mana): Wikipédia fr e en ("AS Javouhey", "AS Javouhey Mana"), Soccerway ("AS Javouhey Mana") e ogol ("AO Javouhey de Mana"); "Jahouvey" é a grafia da RSSSF. E a Wikipédia
- GUF1-004 (baixa) A edições (texto) — 1962/63 a 1995/96 (30 edições), 1985/86, 1988/89, 1990/91, 2000/01, 2001/02: a classificacao_final.csv tem 12 clubes em 1985/86, 1990/91 e 2000/01 (as páginas frguy86, frguy91 e frguy01 dão a tabela inteira) | SUGESTÃO: num_clubes 12 nas três (e vazio, não 0, onde não se sabe); formato "sem jogos
- GUF1-005 (baixa) D artilheiros — 2004/05; 2006/07: a Wikipédia en (Top goalscorers) confirma só o 1º de cada ano: 2004/05 Saint-Ange Golitin (Saint-Georges) 20, 2005/06 Guy Diagne (Le Geldar) 23 e 2006/07 Anson "Hudson" (Macouria) 19 (a RSSSF escreve "Udson"); do 2º para
- GUF1-006 (baixa) E clubes (cidade) — todas: a Wikipédia en (Clubs, 2022/23) dá Agouado = Apatou, Karib = Cayenne, Ouest = Saint-Laurent-du-Maroni, Loyola = Rémire-Montjoly, Dynamo de Soula = Macouria; a fr de 2016/17 dá Cosma Foot = Saint-Laurent-du-Maroni | SUGES

## 10. Arquivos e comandos

Código em `coleta/guf-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão da Guiana Francesa para data/coleta/guf-1/rsssf/: a lista de campeões |
| `clubes_guf.py` | Identidade dos clubes da 1ª divisão da Guiana Francesa: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão da Guiana Francesa (guf-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Guiana Francesa, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão da Guiana Francesa e grava o pacote em data/coleta/guf-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão da Guiana Francesa nas páginas da RSSSF (data/coleta/guf-1/rsssf/) com o leitor |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Aruba não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/guf-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-guf-1/`.
- Pacote: `data/coleta/guf-1/pacote/`; relatório: `docs/coleta/guf-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/guf-1/baixar_rsssf.py
python coleta/guf-1/importar.py
python coleta/guf-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py guf-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

