# Campeonato Maltês (`mlt-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/mlt-1/pacote/` e do importador `coleta/mlt-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/mlt-1.md`.

## 1. O que temos

- **Edições:** 111, de 1909/10 a 2025/26.
- **Jogos:** 8514; **gols:** 25258; **gols com autor:** 411 (2%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 54; **artilheiros:** 91 temporadas com artilheiro (106 linhas, com empates).
- **Classificação final:** 111 temporadas; **rodada a rodada:** 11 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2466 linhas, de 222 tabelas.
- **Observação da competição:** A 1ª divisão de Malta desde 1909/10: a First Division (até 1979/80) e a Premier League (desde 1980/81). Os 111 títulos da RSSSF, sem as temporadas não disputadas (1910/11, 1915/16 e 1940/41 a 1943/44); até 1991/92 os jogos só têm o placar.

## 2. Fontes e regras

**Fontes:**

- Wikipédia (en): a matriz de resultados de todas as temporadas e as tabelas com os jogos das fases finais (base dos jogos), as tabelas (ordem oficial, ajustes, notas, a classificação agregada de 2024/25 e 2025/26) e as fichas das decisões; em 1933/34, a tabela de confrontos do artigo;
- ogol (zerozero: "liga-maltesa/513"): data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora), rodada e o código dos jogos desde 2008/09 (as edições de antes vêm vazias), casados pelo par e pelo placar em cada fase; calendários em `data/cache/ogol-mlt-1/`; a 2026/27, para saber quem caiu em 2025/26;
- RSSSF (tablesm): as tabelas finais de 1909/10 a 1998/99 e os desempates (malthist.html); as páginas de temporada desde 1992/93 (as tabelas; as rodadas de 1995/96 a 2024/25, com a data desde 1998/99 e sem 2010/11 e 2011/12, que dão a data e a rodada antes do ogol, a 2ª fonte do mando e o 3º placar; os autores dos gols de 2004/05; as decisões depois da tabela); a lista de campeões (maltchamp.html) e a de artilheiros (malttops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da matriz diferente do ogol ou da RSSSF: fica o que fecha melhor com as tabelas da fase; no empate, o das mais fontes; a matriz incompleta (2014/15, 2025/26) ganha os jogos que faltam pelo ogol. Mando: o mando da matriz da Wikipédia só muda quando as duas outras fontes (o ogol e a RSSSF) concordam com a outra casa; com uma fonte só contra, fica o da matriz, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); a nota da própria matriz conta como a base (2009/10, Hibernians x Valletta). Antes de 1992/93, quando os jogos da matriz não fecham com as tabelas publicadas (e as duas concordam), a classificação final fica com os números publicados, com a observação na linha. As fases finais de 1999/2000 a 2015/16 começam com a metade dos pontos da 1ª fase (arredondada para cima): é regulamento, e a classificação final traz os pontos oficiais da última fase (a diferença em ajuste_pontos); onde a tabela da Wikipédia arredonda para baixo ou troca os ajustes, ficam os da RSSSF, que seguem a regra. Os clubes com os resultados anulados (1912/13, 2009/10) ficam fora das tabelas e do pacote, como na tabela oficial. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18); até 1944/45 as fontes não dão rebaixamento: as tabelas da RSSSF (malthist.html) só trazem a linha de rebaixamento desde 1945/46, e os artigos da Wikipédia só marcam rebaixados desde 1945/46 (o "relegated" da ficha vem vazio antes); quem saiu da liga não caiu em campo (o motivo não está nas fontes). Pontos: 2 por vitória até 1993/94, 3 desde 1994/95. As decisões depois da tabela entre clubes da 1ª divisão ficam na fase "Desempate" (título, colocação, barragem interna) ou nas fases da Final Four, fora dos números da liga.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 141 tabelas, confronto direto em 18, média de gols em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 247 tabelas fecham com os jogos e 75 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1909/10, 1914/15, 1917/18, 1920/21, 1922/23, 1925/26, 1927/28, 1931/32, 1932/33, 1934/35, 1947/48, 1948/49, 1953/54, 1955/56, 1956/57, 1960/61, 1966/67, 1975/76, 1980/81, 1987/88, 1989/90, 1994/95, 2011/12.
- Temporadas com alguma tabela divergente: 1909/10, 1912/13, 1914/15, 1916/17, 1917/18, 1918/19, 1920/21, 1922/23, 1925/26, 1927/28, 1931/32, 1932/33, 1934/35, 1939/40, 1947/48, 1948/49, 1953/54, 1955/56, 1956/57, 1960/61, 1965/66, 1966/67, 1967/68, 1974/75, 1975/76, 1978/79, 1980/81, 1982/83, 1987/88, 1989/90, 1990/91, 1992/93, 1994/95, 1999/00, 2000/01, 2003/04, 2004/05, 2006/07, 2007/08, 2009/10, 2011/12, 2012/13, 2013/14.
- Temporadas com número de jogos diferente do turno e returno completo: 1909/10 (8 de 10), 1914/15 (14 de 15).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 8 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1910s | 136 | 1% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 171 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 122 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 273 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 560 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 495 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 865 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 587 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1060 | 38% | 0% | 59% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1323 | 100% | 10% | 100% | 0% | 0% | 0% | 0% | 10% | 0.0 |
| 2010s | 1808 | 100% | 94% | 94% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1106 | 100% | 100% | 93% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1909/10 a 1911/12: 5 clubes
- 1912/13 a 1913/14: 7 clubes
- 1914/15 a 1916/17: 6 clubes
- 1917/18: 8 clubes
- 1918/19: 5 clubes
- 1919/20: 6 clubes
- 1920/21: 9 clubes
- 1921/22: 7 clubes
- 1922/23: 6 clubes
- 1923/24: 5 clubes
- 1924/25: 8 clubes
- 1925/26: 7 clubes
- 1926/27: 4 clubes
- 1927/28: 7 clubes
- 1928/29: 3 clubes
- 1929/30: 5 clubes
- 1930/31 a 1932/33: 4 clubes
- 1933/34: 2 clubes
- 1934/35: 7 clubes
- 1935/36: 3 clubes
- 1936/37 a 1938/39: 4 clubes
- 1939/40: 6 clubes
- 1944/45: 4 clubes
- 1945/46: 7 clubes
- 1946/47 a 1963/64: 8 clubes
- 1964/65: 7 clubes
- 1965/66 a 1966/67: 6 clubes
- 1967/68 a 1970/71: 8 clubes
- 1971/72 a 1979/80: 10 clubes
- 1980/81 a 1987/88: 8 clubes
- 1988/89 a 1990/91: 9 clubes
- 1991/92 a 2010/11: 10 clubes
- 2011/12 a 2016/17: 12 clubes
- 2017/18 a 2019/20: 14 clubes
- 2020/21: 16 clubes
- 2021/22: 12 clubes
- 2022/23 a 2023/24: 14 clubes
- 2024/25 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1909/10 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1909/10 a 1979/80: Maltese First Division
- 1980/81 a 2025/26: Maltese Premier League

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1916/17: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1917/18: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1939/40: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1948/49: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1968/69: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1970/71: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1971/72: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1972/73: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1973/74: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1975/76: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1976/77: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1978/79: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1981/82: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1983/84: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1986/87: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1989/90: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1991/92: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1999/00: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2000/01: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2001/02: Primeira fase (liga, pontos_corridos); Desempate (mata_mata, jogo_unico); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2002/03: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2003/04: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2004/05: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2005/06: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2006/07: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2007/08: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2008/09: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2009/10: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2010/11: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2011/12: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2012/13: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2013/14: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014/15: Primeira fase (liga, pontos_corridos); Segunda fase (liga, pontos_corridos)
- 2015/16: Primeira fase (liga, pontos_corridos); Segunda fase (liga, pontos_corridos)
- 2018/19: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2021/22: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2024/25: 1º Turno - Primeira fase (liga, pontos_corridos); 1º Turno - Grupo do título (grupos, pontos_corridos); 1º Turno - Grupo de rebaixamento (grupos, pontos_corridos); 2º Turno - Primeira fase (liga, pontos_corridos); 2º Turno - Grupo do título (grupos, pontos_corridos); 2º Turno - Grupo de rebaixamento (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Desempate (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025/26: 1º Turno - Primeira fase (liga, pontos_corridos); 1º Turno - Grupo do título (grupos, pontos_corridos); 1º Turno - Grupo de rebaixamento (grupos, pontos_corridos); 2º Turno - Primeira fase (liga, pontos_corridos); 2º Turno - Grupo de rebaixamento (grupos, pontos_corridos); 2º Turno - Grupo do título (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 117 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a 1ª fase: 23 temporadas
- jogo único; empate, prorrogação ou pênaltis: 18 temporadas
- pontos, confronto direto, saldo de gols: 15 temporadas
- jogo único; empate, jogo extra: 10 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a 1ª fase: 3 temporadas
- pontos, média de gols (goal average): 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1912/13: o Valletta United foi desclassificado (RSSSF, malthist.html: "disqualified with 7 4-1-2 16-4 record"); os jogos dele saem da tabela oficial
- 1929/30: Sliema Wanderers e Old St. George's empataram em pontos; o desempate ficou para a temporada seguinte e foi dado ao Sliema por W.O., porque o St. George's não formou time (RSSSF, malthist.html: "A decider was due to be played the following season but since St. George's did not form a team, Sliema were awarded a walk-over"); sem jogo, fica só esta observação
- 1932/33: Sliema Wanderers e Hibernians empataram em pontos; o desempate foi dado ao Sliema por W.O., porque o Hibernians não apareceu (RSSSF, malthist.html: "A decider was due to be played but since Hibernians did not show, Sliema were awarded a walk-over"); sem jogo, fica só esta observação
- 1951/52: punições: Hibernians -2 pontos; pontos de bônus dados pela liga (os 2 pontos tirados do Hibernians; RSSSF, malthist.html: "[+2]") (em ajuste_pontos): Żabbar St. Patrick +2
- 1966/67: punições: Valletta -2 pontos
- 1977/78: punições: Floriana -1 ponto; pontos de bônus dado pela liga (o ponto tirado do Floriana; RSSSF, malthist.html: "[+1]") (em ajuste_pontos): Hamrun Spartans +1
- 1978/79: pontos de bônus levados da fase de grupos para o grupo de rebaixamento (em ajuste_pontos): Għaxaq +1; Hamrun Spartans +1; Marsa +2; St. George's +2
- 1983/84: punições: Valletta -1 ponto; o Valletta perdeu 1 ponto no grupo do título, como na tabela da RSSSF e da Wikipédia; a RSSSF avisa que algumas fontes dão a punição e outras não (malthist.html: "last match between Rabat Ajax and Valletta was abandoned after a pitch invasion and replayed behind closed doors ... some sources indicate a point deduction for Valletta as a result of this, others do not"); não muda o campeão
- 1984/85: a 6ª rodada não foi jogada (greve dos jogadores) nem remarcada: 13 jogos por clube (RSSSF, malthist.html)
- 1988/89: Naxxar Lions, Hibernians e Rabat Ajax empataram com 12 pontos; a RSSSF dá um mini-torneio de rebaixamento ("Relegation Mini-League", só a tabela, sem os jogos) e a Wikipédia, o confronto direto: o Rabat Ajax caiu. Os jogos do mini-torneio não estão nas fontes
- 1989/90: punições: Valletta -2 pontos
- 1999/00: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2000/01: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2001/02: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2002/03: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2003/04: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2004/05: punições: Msida Saint-Joseph -2 pontos; pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2005/06: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2006/07: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2007/08: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2008/09: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2009/10: punições: Msida Saint-Joseph -10 pontos; pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos); Vittoriosa Stars e Marsaxlokk foram rebaixados no começo da temporada por suborno em jogos de 2008/09 (RSSSF, malt2010.html: "Vittoriosa Stars and Marsaxlokk excluded after start of season and replaced by Msida St. Joseph and Ħamrun Spartans"; os resultados deles foram anulados, e a tabela oficial não os tem)
- 2010/11: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2011/12: punições: Marsaxlokk -4 pontos; pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2012/13: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2013/14: punições: Floriana -6 pontos; pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2014/15: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2015/16: pontos da 1ª fase divididos ao meio (arredondados para cima) no início da 2ª fase: regulamento, não punição (a classificação traz os pontos oficiais; a diferença fica em ajuste_pontos)
- 2016/17: punições: Mosta -5 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Floriana: 27
- Sliema Wanderers: 26
- Valletta: 25
- Hibernians: 13
- Hamrun Spartans: 11
- Birkirkara: 4
- Rabat Ajax: 2
- St. George's: 1
- King's Own Malta Regiment: 1
- Marsaxlokk: 1

**Rebaixamentos:** 135 no total; quem mais caiu: Birkirkara (11), St. George's (10), Rabat Ajax (8), Żabbar St. Patrick (7), Marsa (7).

**Punições em pontos:**

- 1951/52: Hibernians -2
- 1966/67: Valletta -2
- 1977/78: Floriana -1
- 1983/84: Valletta -1
- 1989/90: Valletta -2
- 2004/05: Msida Saint-Joseph -2
- 2009/10: Msida Saint-Joseph -10
- 2011/12: Marsaxlokk -4
- 2013/14: Floriana -6
- 2016/17: Mosta -5

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mlt-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2008/09 · Marsaxlokk:** começou a temporada de 2009/10 na 1ª divisão e foi rebaixado em 11/09/2009, com os resultados anulados, por suborno num jogo de 23/11/2008 contra o Msida St. Joseph (RSSSF, malt2010.html): exclusão, não queda em campo (D-18)
- **1993/94 · St. Andrews:** 7º de 10, fora da zona de queda (RSSSF, malt94.html: "Rabat and Mqabba relegated"): o Luxol St Andrews fundiu-se com o Birkirkara no Birkirkara Luxol de 1994/95 (RSSSF: "Birkirkara and Luxol merged to form Birkirkara Luxol for the 1994/95 season"; a Wikipédia, 1993–94 Maltese Premier League, diz que ele foi para a 3ª divisão "due to the refresh the team"): não queda em campo (D-18)

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **2008/09 · Msida Saint-Joseph:** perdeu a barragem de rebaixamento (RSSSF, malt09.html: "Msida St. Joseph relegated"), mas foi readmitido em 2009/10, depois da exclusão do Vittoriosa Stars e do Marsaxlokk (RSSSF, malt2010.html); pela regra do projeto (rebaixado = quem não está na seguinte), não caiu
- **2008/09 · Hamrun Spartans:** terminou em último (RSSSF, malt09.html: "Relegated"), mas foi readmitido em 2009/10, depois da exclusão do Vittoriosa Stars e do Marsaxlokk (RSSSF, malt2010.html); pela regra do projeto (rebaixado = quem não está na seguinte), não caiu

## 8. O que não deu para coletar

- **Datas de 1909/10 a 1991/92 e de 1993/94 a 1995/96:** nenhuma fonte tem a data jogo a jogo (só algumas fichas de desempate da Wikipédia); esses jogos ficam só com o placar da matriz. Em 1996/97 e 1997/98 a RSSSF dá os dias da rodada ("[Aug 24,25,26]"), e só 31 e 21 jogos têm a data; em 1992/93 a RSSSF tem as datas, mas sem o mando (86 dos 90 jogos casados pelo par e pelo placar).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 198 jogos de 1996/97 e 1997/98 com só os dias da rodada na RSSSF ("Round 1 [Aug 24,25,26]", "Round 2 [Sep 5-7]", "Round 6 [Oct 15, Nov 8, Dec 3]"): 198 sem data, com "data entre ... (a página dá só o intervalo)" na observação (do 1º ao último dia do colchete), e 0 com a data exata de outra fonte (0 fora do intervalo); nessas temporadas não há o ogol nem as fichas da Wikipédia.
- **Rodadas antes de 1995/96:** não há (1993/94: a matriz da RSSSF, sem rodada).
- **2010/11, 2011/12 e 2025/26:** a RSSSF só tem as tabelas; a data, a hora e a rodada são as do ogol, sem a 3ª fonte do placar.
- **Autores dos gols:** só em 2004/05 (as rodadas da RSSSF); as fichas do ogol não foram baixadas.
- **Cartões, estádio, público e árbitro:** não há fonte em lote.
- **O mini-torneio de rebaixamento de 1988/89:** a RSSSF só dá a tabela.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Não há datas de 1909/10 a 1991/92 nem de 1993/94 a 1995/96: o ogol só tem os jogos desde 2008/09, e as rodadas da RSSSF só trazem o dia do jogo desde 1998/99. Em 1992/93, 86 dos 90 jogos têm data pela RSSSF, que não dá o mando. Em 1996/97 e 1997/98, só 31 e 21 jogos têm data, porque a RSSSF dá os dias da rodada. Pela D-228, 198 jogos dessas duas temporadas levam "data entre ... (a página dá só o intervalo)", do 1º ao último dia do colchete da rodada ("[Aug 24,25,26]", "[Oct 15, Nov 8, Dec 3]"). Antes de 1995/96 não há rodada. Os autores dos gols existem só em 2004/05, pelas rodadas da RSSSF. Não há cartões, estádio nem público: a ESPN só cobre de 2016/17 a 2024/25, sem os autores, e o football-data não tem Malta.
- Em 21 temporadas antes de 1995/96, a matriz da Wikipédia não fecha com as tabelas publicadas em alguns clubes, com as duas tabelas de acordo entre si: a classificação fica com os números publicados. Três casos seguem divergentes, sem uma 3ª fonte jogo a jogo: 1909/10 (8 dos 10 jogos na matriz), 1978/79 (grupo B e grupo de rebaixamento) e 2011/12. Neste último, o ogol e a matriz dão Marsaxlokk 2-2 Tarxien Rainbows, e as duas tabelas contam o jogo como vitória do Tarxien por 2-0.
- Em 1988/89, o mini-torneio de rebaixamento entre Naxxar Lions, Hibernians e Rabat Ajax só tem a tabela na RSSSF, sem os jogos. Os 4 jogos de 1933/34 vêm da tabela de confrontos do artigo, sem data e sem o mando.
- Fora do escopo (decisão do Guilherme, 23/12/2026): 1910/11, 1915/16 e 1940/41 a 1943/44, que não foram disputados; as barragens com a 2ª divisão; os play-offs de vaga europeia; e 2026/27. Os W.O. de desempate de 1929/30 e 1932/33, que não tiveram jogo, ficam só como observação na edição.

**Com o agente de revisão:** decisões da coleta que ele confere.

- A base é a matriz da Wikipédia de cada fase: as tabelas com show_matches nas fases finais e, em 1933/34, a tabela de confrontos do artigo. A data, a hora, a rodada e o código do jogo vêm do ogol desde 2008/09 e das rodadas da RSSSF de 1995/96 a 2007/08, casados par a par (casar). Quando o placar difere, fica o que fecha melhor com as tabelas, testando as trocas uma a uma e duas a duas (resolver_placares, 39 trocas). O mando das rodadas da RSSSF vale sobre o da matriz: são 91 jogos em 12 temporadas, quase todos em 1997/98. As matrizes incompletas de 2014/15 (42 dos 66 jogos da 3ª volta) e de 2025/26 (escrita com o travessão longo) ganham os jogos que faltam pelo ogol. Pontos: 2 por vitória até 1993/94, 3 desde 1994/95.
- De 1999/2000 a 2015/16, a fase final começa com a metade dos pontos da 1ª fase, arredondada para cima. É regulamento, e a diferença fica em ajuste_pontos; a classificação traz os pontos oficiais da última fase. Onde a Wikipédia arredonda para baixo (2000/01, 2007/08) ou troca os ajustes (2003/04, 2011/12), ficam os pontos da RSSSF, que seguem a regra (15 clubes). Punições aplicadas: 1951/52, 1966/67, 1977/78, 1983/84 (o -1 do Valletta, que a RSSSF diz incerto), 1989/90, 2004/05, 2009/10 (Msida -10, só na Wikipédia), 2011/12 (Marsaxlokk -4), 2013/14 e 2016/17. Os -2 de 1999/2000 e o -5 do Qormi em 2020/21 foram na 2ª divisão e não entram.
- As decisões somam 25 desempates (pelo título, de colocação e barragens internas) e as Final Four de 2024/25 e 2025/26. Vêm da malthist e das páginas da RSSSF, com a data das fichas da Wikipédia e o código do ogol. Os dois turnos de 2024/25 e 2025/26 viram as fases "1º Turno - ..." e "2º Turno - ...". A classificação dessas duas temporadas sai da Final Four e da tabela agregada, que fecha com os jogos. Os resultados anulados ficam fora das tabelas e do pacote: o Valletta United em 1912/13, o Vittoriosa Stars e o Marsaxlokk em 2009/10. 2019/20 e 2020/21 ficam como interrompidas, com campeão declarado; em 2020/21 caem 4.
- Identidade 1 (23/12/2026), 54 clubes. Seguem as junções da Wikipédia (Valletta United, Ħamrun United, Sliema Athletics, Vittoriosa Rovers). Os links que não são de clube têm chave própria: King's Own Malta Regiment, Malta University, Cottonera e Malta Police. O Sliema Rangers de 1920/21 fica separado do Sliema Wanderers (LINK_NOME), e os rótulos do Ħamrun e do Valletta, trocados na matriz de 1992/93, foram corrigidos (TROCA_MATRIZ). O Marsaxlokk de 2008/09 não caiu em campo (D-18). O Msida e o Ħamrun caíram em 2008/09, mas foram readmitidos. Até 1944/45, as fontes não dão rebaixamento.
- Ajuste de 26/12/2026 (parecer da revisão do lote 1, item 1; D-18): o St. Andrews (Luxol) de 1993/94, 7º, fora da zona ('Rabat and Mqabba relegated', malt94.html), fundiu-se com o Birkirkara no Birkirkara Luxol, então não caiu. O Floriana x Hamrun de 1977/78 ('rated as a win for Ħamrun with the same result') fica com o 0-0 de campo e os pontos passados (-1 e +1), como as tabelas.

## 10. Arquivos

- Código: `coleta/mlt-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_mlt.py`.
- Fontes baixadas: `data/coleta/mlt-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-mlt-1/`.
- Pacote: `data/coleta/mlt-1/pacote/`; relatório: `docs/coleta/mlt-1.md`.
- Refazer do zero: `python coleta/mlt-1/baixar.py ...` (ver o docstring), `python coleta/mlt-1/importar.py`, `python coleta/comum-europa/testar_carga.py mlt-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

