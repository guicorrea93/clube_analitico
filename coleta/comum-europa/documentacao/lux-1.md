# Campeonato Luxemburguês (`lux-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/lux-1/pacote/` e do importador `coleta/lux-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/lux-1.md`.

## 1. O que temos

- **Edições:** 111, de 1909/10 a 2025/26.
- **Jogos:** 13525; **gols:** 47588; **gols com autor:** 2720 (6%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 62; **artilheiros:** 38 temporadas com artilheiro (41 linhas, com empates).
- **Classificação final:** 111 temporadas; **rodada a rodada:** 22 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2674 linhas, de 218 tabelas.
- **Observação da competição:** A 1ª divisão de Luxemburgo desde 1909/10 (Division Nationale; BGL Ligue desde 2007/08). Os 111 títulos da RSSSF, sem as temporadas não disputadas (1912/13 e 1940/41 a 1943/44) e sem a 2019/20 (abandonada sem campeão); até 1995/96 os jogos só têm o placar.

## 2. Fontes e regras

**Fontes:**

- RSSSF (tablesl): a matriz de resultados e as tabelas de 1910/11 a 1998/99 (luxhist.html: a base dos jogos até 1998/99, com os W.O. pelas notas "NB:" e os placares dados "0a3"), as páginas de temporada (lux1910.html a lux1916.html: as rodadas datadas dos primeiros anos, e os jogos conhecidos de 1909/10; lux97.html a lux2026.html: as rodadas, com a data desde 1996/97, os autores dos gols de alguns anos e as tabelas), a lista de campeões (luxchamp.html) e os desempates, o mata-mata de 1914/15 e a Coupe de la Libération de 1944/45 (luxhist.html);
- Wikipédia (en): a matriz de resultados (a 2ª fonte do placar até 1998/99, a base dos jogos de 1999/2000 a 2025/26), as tabelas (ordem oficial, ajustes, notas, os pontos de partida das fases finais de 1987/88 a 1993/94) e as chaves ({{OneLegResult}}) das finais e dos mata-matas;
- ogol (zerozero: "liga-luxemburguesa"): data, hora, rodada e o código dos jogos desde 2006/07, casados pelo par e pelo placar; calendários em `data/cache/ogol-lux-1/`; a 2019/20 e a 2026/27, para saber quem caiu em 2018/19 e em 2025/26.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da base diferente da outra fonte: fica o que fecha melhor com as tabelas da fase; no empate, o das mais fontes; a base incompleta ganha os jogos que faltam pela outra fonte quando eles cabem na tabela. Até 1998/99 a base é a matriz da RSSSF e a matriz da Wikipédia é a 2ª fonte; desde 1999/2000 a base é a matriz da Wikipédia, e o mando das rodadas da RSSSF vale sobre o dela. W.O.: `resultado_especial` "awd", com o placar do pacote (3-0 quando não houve jogo) e os gols de campo que as tabelas contam (as notas da RSSSF: "goal records unchanged", "awarded 0-0 win"). Os clubes que desistiram ou foram excluídos com os resultados anulados (1909/10, 1910/11, 1911/12, 1913/14) ficam fora das tabelas e do pacote, como na tabela oficial. Vitória sem placar conhecido ("bt" na RSSSF, 1909/10): `resultado_especial` "vit_m"/"vit_v", sem os gols. De 1987/88 a 1993/94 o grupo do título começa com a metade dos pontos da 1ª fase (sem arredondar), e os grupos de rebaixamento, com clubes da 2ª divisão, ficam fora do pacote como as barragens (como no geo-1): a classificação da 1ª divisão traz o grupo do título e depois os outros pela 1ª fase, com os números só da 1ª fase; com meio ponto, pontos e ajuste_pontos ficam vazios, com o valor na observação. De 1999/2000 a 2005/06 os grupos acumulam os jogos e os pontos da 1ª fase. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18); até 1914/15 as fontes não dão rebaixamento em campo: em 1910/11 o Racing saiu antes do início em protesto e voltou em 1911/12 (RSSSF, lux1911.html e lux1912.html); depois de 1912/13 (sem campeonato), os clubes escolheram a divisão em que jogariam em 1913/14 (RSSSF, lux1914.html: "clubs were free to register for the division in which they wished to compete"); em 1914/15 a liga foi em séries regionais por causa da guerra (lux1915.html). Quem saiu da liga nesses anos não caiu em campo. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96. Os desempates depois da tabela entre clubes da 1ª divisão ficam na fase "Desempate", fora dos números da liga; 1914/15 e 1944/45, em mata-mata, têm a classificação do mata-mata (o campeão, o vice, depois a fase alcançada; D-02).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 134 tabelas, confronto direto em 5, média de gols em 2).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 290 tabelas fecham com os jogos e 18 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1921/22.
- Temporadas com alguma tabela divergente: 1910/11, 1911/12, 1914/15, 1915/16, 1921/22, 1987/88, 1993/94, 2001/02, 2005/06, 2006/07, 2009/10, 2010/11, 2012/13, 2013/14.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 21 | 100% | 0% | 38% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1910s | 223 | 30% | 0% | 33% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 560 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 739 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 630 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1279 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1323 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1320 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1308 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1308 | 23% | 0% | 53% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1736 | 96% | 15% | 98% | 0% | 0% | 0% | 0% | 48% | 0.0 |
| 2010s | 1638 | 100% | 90% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1440 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1909/10: 6 clubes
- 1910/11 a 1911/12: 4 clubes
- 1913/14: 6 clubes
- 1914/15: 11 clubes
- 1915/16 a 1919/20: 6 clubes
- 1920/21 a 1934/35: 8 clubes
- 1935/36 a 1939/40: 10 clubes
- 1944/45: 9 clubes
- 1945/46: 10 clubes
- 1946/47 a 1950/51: 12 clubes
- 1951/52: 10 clubes
- 1952/53 a 1987/88: 12 clubes
- 1988/89 a 1993/94: 10 clubes
- 1994/95 a 2005/06: 12 clubes
- 2006/07 a 2018/19: 14 clubes
- 2020/21 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1909/10 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1909/10 a 1913/14: Championnat de Luxembourg
- 1914/15 a 1931/32: Première Division
- 1932/33 a 1956/57: Division d'Honneur
- 1957/58 a 2006/07: Division Nationale
- 2007/08 a 2025/26: BGL Ligue

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1910/11: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1911/12: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1914/15: Primeira fase (grupos, pontos_corridos); Jogos do título (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1930/31: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1931/32: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1936/37: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1944/45: Qualificação (grupos, pontos_corridos); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1948/49: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1952/53: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1960/61: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1961/62: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1987/88: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1988/89: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1989/90: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1990/91: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1991/92: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1992/93: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1993/94: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1999/00: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2000/01: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2001/02: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2002/03: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2003/04: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2004/05: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2005/06: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 103 temporadas
- jogo único; empate, novo jogo: 14 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a 1ª fase: 14 temporadas
- pontos, saldo de gols, gols marcados; começa com a metade dos pontos da 1ª fase: 7 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- pontos, média de gols (goal average): 2 temporadas
- turno único entre os da série (Centro) e jogos contra os segundos (Bassin Minier): 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1910/11: o Racing Club, campeão de 1909/10, saiu antes do início em protesto contra a entrada do Sporting Club e do SC Differdange (RSSSF, luxhist.html e lux1911.html); o Jeunesse Echternach desistiu durante a temporada, e os resultados dele foram anulados (RSSSF, luxhist.html: "Jeunesse Echternach withdrew, all results annulled")
- 1911/12: o SC Differdange foi excluído durante a temporada, e os resultados dele foram anulados (RSSSF, luxhist.html: "SC Differdange excluded and all results annulled")
- 1913/14: o Stade Dudelange e o S.Vg. Esch foram excluídos durante a temporada; a tabela oficial (a 2ª da RSSSF, "probably should read as follows") não tem os jogos deles, como nas temporadas de antes (RSSSF, luxhist.html e lux1914.html; os jornais deram W.O. nos jogos que faltavam)
- 1914/15: o Sporting Club ganhou a série 1, o jogo com o Young Boys (4-2) e a final de 30/05 com o Jeunesse (2-1), mas o protesto do US Hollerich foi aceito em 20/06/1915: o 3-2 do Sporting sobre o Hollerich virou W.O., e os jogos do Sporting no mata-mata foram anulados e refeitos com o Hollerich (RSSSF, luxhist.html e lux1915.html); a Wikipédia ainda dá o título ao Sporting
- 1924/25: o livro da federação dá 20 pontos (e não 21) ao Stade Dudelange e 18 (e não 17) ao Jeunesse, talvez por um 1-1 entre os dois com os pontos dados ao Jeunesse (RSSSF, luxhist.html: "The book of the federation shows Stade Dudelange 20 PTS ... Possibly : Stade Dudelange - Jeunesse Esch/Alzette 1-1, Points given to Jeunesse Esch/Alzette"); ficam a matriz e a tabela da RSSSF, que não mudam o campeão
- 1959/60: o Alliance Dudelange foi rebaixado pela federação por punição disciplinar, e o 11º (Fola) jogou uma barragem com o 3º da 2ª divisão (The Belval Belvaux: 1-1, 1-1 e 6-1), fora do pacote como as outras barragens com a 2ª divisão (RSSSF, luxhist.html)
- 1987/88: o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação)
- 1988/89: o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação)
- 1989/90: o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação)
- 1990/91: o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação); no grupo A da fase de rebaixamento, o Red Boys (1ª divisão) e o Jeunesse Wasserbillig (2ª) jogaram um desempate pelo 2º lugar (Red Boys 3-2; RSSSF, luxhist.html: "Playoff for 2nd place"), fora do pacote como as barragens com a 2ª divisão
- 1991/92: o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação)
- 1992/93: o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação)
- 1993/94: o grupo do título começou com a metade dos pontos da 1ª fase, sem arredondar: regulamento, não punição (a classificação traz os pontos oficiais; com meio ponto, pontos vazios e o valor na observação)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Jeunesse Esch: 28
- F91 Dudelange: 16
- Spora Luxembourg: 11
- Stade Dudelange: 10
- Fola Esch: 8
- Red Boys Differdange: 6
- Union Luxembourg: 6
- Avenir Beggen: 6
- US Hollerich Bonnevoie: 5
- Progrès Niederkorn: 3
- Aris Bonnevoie: 3
- Sporting Club Luxembourg: 2
- Differdange 03: 2
- Racing Club Luxembourg: 1
- Schifflange 95: 1
- Grevenmacher: 1
- Swift Hesperange: 1
- Atert Bissen: 1

**Rebaixamentos:** 213 no total; quem mais caiu: Rumelange (13), Stade Dudelange (10), Pétange (10), Fola Esch (10), Schifflange 95 (8).

**Punições em pontos:**

- nenhuma

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/lux-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1959/60 · Alliance Dudelange:** rebaixado pela federação por punição disciplinar, não pela tabela (RSSSF, luxhist.html: "Alliance Dudelange got relegated because of disciplinary measures of the Federation"): não é queda em campo (D-18)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1987/88:** a liga passou de 12 para 10 clubes em 1988/89: o Aris (3º do grupo de rebaixamento, "consolidated" na RSSSF) e o Jeunesse Wasserbillig (2º, "prom") ficaram na 2ª divisão (a RSSSF põe os dois na fase de rebaixamento de 1988/89 como clubes da Ehrenpromotion); pela regra (rebaixado = quem não está na seguinte), o Aris caiu

### Desempates pelo título fora da tabela (`DESEMPATES`)

- **1910/11:** [('Sporting Club Luxembourg', 'Red Boys Differdange', 3, 0, '1911-04-09', 'título', False, 'no campo do Racing Club (RSSSF, luxhist.html: "Playoff (Apr 9): Sporting Club Luxembourg - Sport-Club Differdange 3-0 [at Racing Club]")')] 
- **1911/12:** [('US Hollerich Bonnevoie', 'Sporting Club Luxembourg', 3, 0, '1912-06-16', 'título', True, 'W.O.: o Sporting Club se recusou a jogar, e o US Hollerich foi declarado campeão (RSSSF, luxhist.html: "Playoff (Jun 16): US Hollerich w/o Sporting Club Luxembourg [at Résidence Walferdange] Sporting Club Luxembourg refused to play"); sem jogo, o 3-0 é o placar do pacote para o W.O.')] 
- **1930/31:** [('Schifflange 95', 'Stade Dudelange', 2, 0, None, 'queda', False, 'RSSSF, luxhist.html: "Playoff : The National Schifflange - Stade Dudelange 2 - 0"')] 
- **1931/32:** [('Red Boys Differdange', 'Progrès Niederkorn', 4, 1, None, 'título', False, 'RSSSF, luxhist.html: "Playoff for championship : Red Boys Differdange - Progres Niedercorn 4 - 1"'), ('Fola Esch', 'US Dudelange', 5, 1, None, 'queda', False, 'RSSSF, luxhist.html: "Playoff for relegation : Fola Esch/Alzette - US Dudelange 5 - 1"')] 
- **1936/37:** [('Progrès Niederkorn', 'US Dudelange', 0, 1, None, 'título', False, '1º triangular (RSSSF, luxhist.html)'), ('Jeunesse Esch', 'Progrès Niederkorn', 0, 3, None, 'título', False, '1º triangular (RSSSF, luxhist.html)'), ('US Dudelange', 'Jeunesse Esch', 0, 4, None, 'título', False, '1º triangular (RSSSF, luxhist.html)'), ('Jeunesse Esch', 'Progrès Niederkorn', 4, 2, None, 'título', False, '2º triangular, depois do empate dos três no 1º (RSSSF, luxhist.html)'), ('US Dudelange', 'Jeunesse Esch', 0, 5, None, 'título', False, '2º triangular, depois do empate dos três no 1º (RSSSF, luxhist.html)'), ('Progrès Niederkorn', 'US Dudelange', 2, 1, None, 'título', False, '2º triangular, depois do empate dos três no 1º (RSSSF, luxhist.html)')] 
- **1948/49:** [('Union 05 Kayl-Tétange', 'Oberkorn', 4, 3, None, 'queda', False, 'RSSSF, luxhist.html: "Playoff : SC Tétange - CS Obercorn 4-3"')] 
- **1952/53:** [('Union 05 Kayl-Tétange', 'Alliance Dudelange', 3, 2, None, 'queda', False, 'RSSSF, luxhist.html: "Playoff : SC Tétange - Alliance Dudelange 3-2"')] 
- **1960/61:** [('Jeunesse Esch', 'Spora Luxembourg', 0, 1, None, 'título', False, 'RSSSF, luxhist.html: "Playoff : Jeunesse Esch/Alzette - Spora Luxembourg 0-1"')] 
- **1961/62:** [('Fola Esch', 'Grevenmacher', 2, 2, None, 'queda', False, '1º jogo (RSSSF, luxhist.html: "Playoff : Fola Esch/Alzette - CS Grevenmacher 2-2 and 4-2")'), ('Fola Esch', 'Grevenmacher', 4, 2, None, 'queda', False, 'jogo extra, depois do empate no 1º (RSSSF, luxhist.html)')] 

## 8. O que não deu para coletar

- **1909/10:** só os jogos conhecidos entre os 6 que terminaram, das rodadas da RSSSF (lux1910.html, com as datas: decisão do Guilherme, 24/12/2026); faltam os gols de dois jogos ("bt", só o vencedor) e os jogos sem resultado conhecido. Os jogos não fecham com a tabela final da RSSSF (sem os gols), e a classificação fica com ela.
- **Datas de 1916/17 a 1995/96:** nenhuma fonte tem a data jogo a jogo; esses jogos ficam só com o placar das matrizes. De 1910/11 a 1915/16 as datas vêm das rodadas das páginas da RSSSF (lux1911.html a lux1916.html), onde o par e o placar casam; em 1996/97 e 1997/98 a RSSSF dá os dias da rodada, e só parte dos jogos tem a data.
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 203 jogos de 1996/97 a 2000/01 com só os dias da rodada na RSSSF ("Round 5 [Oct 2,3]", "Round 5 [Sep 18-20]", "Round 1 [Apr 30, May 1]"): 203 sem data, com "data entre ... (a página dá só o intervalo)" na observação (do 1º ao último dia do colchete), e 0 com a data exata de outra fonte (0 fora do intervalo); o ogol só tem a liga desde 2006/07. Os outros intervalos das páginas (lux05, lux07, lux2012, lux2018, lux2023) são da copa.
- **Rodadas antes de 1996/97:** não há (a matriz não tem rodada), salvo as dos primeiros anos.
- **Autores dos gols:** só onde as rodadas da RSSSF os dão (2004/05 a 2009/10); as fichas do ogol não foram baixadas. Artilheiros: só desde 1987/88 (luxtops.html).
- **1944/45:** as séries regionais não têm os jogos nas fontes (só a colocação de quem se classificou).
- **Cartões, estádio, público e árbitro:** não há fonte em lote.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Não há datas de 1916/17 a 1995/96: as matrizes da RSSSF e da Wikipédia não as têm, e o ogol só tem os jogos desde 2006/07. De 1910/11 a 1915/16, só parte dos jogos tem data, pelas rodadas das páginas da RSSSF. De 1996/97 a 2005/06 também, porque a RSSSF às vezes só dá os dias da rodada. Pela D-228, 203 desses jogos (1996/97 a 2000/01; "Round 5 [Oct 2,3]", "Round 1 [Apr 30, May 1]") levam "data entre ... (a página dá só o intervalo)". Antes de 1996/97 não há rodada, fora a desses primeiros anos. Os autores dos gols só existem de 2004/05 a 2009/10, pelas rodadas da RSSSF. Não há cartões, estádio nem público: a ESPN e o football-data não têm a liga, e as fichas do ogol não foram baixadas.
- A 1909/10 tem os 21 jogos conhecidos entre os 6 que terminaram, das rodadas da RSSSF (lux1910.html, com as datas; decisão do Guilherme, 24/12/2026). Dois deles não têm placar ("bt", vit_m), e um é W.O. Eles não fecham com a tabela final da RSSSF (26 jogos, sem os gols), e a classificação fica com ela. Os grupos de rebaixamento de 1992/93 e 1993/94 só têm as tabelas. Na 1944/45, as séries regionais não têm os jogos. De 1987/88 a 1993/94, 20 clubes do grupo do título têm meio ponto nos pontos oficiais. Nesses casos, pontos e ajuste_pontos ficam vazios, com o valor na observação, como no chn-1.
- Em 1921/22, as duas matrizes são iguais e ficam a 2 gols das duas tabelas no Red Boys e no Tricolore Muhlenweg. Em 1924/25, o Spora é campeão pela federação, como na RSSSF e na Wikipédia, mas a classificação usa os números dos jogos: o Stade fica em 2º, também com 21 pontos, sem o ponto a menos que o livro da federação lhe dá.
- Ficam fora do escopo, por decisão do Guilherme em 23/12/2026: 1912/13 e 1940/41 a 1943/44 (não disputados; a Gauliga Moselland, liga alemã da ocupação, também fica fora), 2019/20 (abandonada, sem campeão), as barragens com a 2ª divisão e 2026/27. Fica fora também o desempate pelo 2º lugar do grupo A de 1990/91, entre o Red Boys e o Jeunesse Wasserbillig, que é da 2ª divisão.
- A hora (desde 2006/07, pelo ogol) é a local de Luxemburgo, passada do horário de Brasília (PE-T1); 2006/07 fica sem hora, porque o ogol só tem a meia-noite que marca os jogos sem hora.
- D-246 (26/12/2026): 12 jogos com o dia marcado '?' na RSSSF ficam com o dia, com 'data incerta (a página: DD/MM?)': os 6 da rodada 7 de 1997/98 ('Round 7 [Oct 26?]'), 5 de 1998/99 ('[Jan 27?]', '[May 4?]', '[Apr 6?]' duas vezes, '[Mar 30?]') e o Grevenmacher x Union de 2000/01 ('[Nov 29?]'). Nenhum clube fica com dois jogos no mesmo dia.

**Com o agente de revisão:** decisões da coleta que ele confere.

- De 1910/11 a 1998/99, a base é a matriz da RSSSF (luxhist.html), lida por coleta/lux-1/rsssf_lux.py. O clube de cada coluna vem da linha que tem o "***" nela. A matriz da Wikipédia é a 2ª fonte do placar: nas 153 diferenças, fica a base, que fecha com as tabelas. As rodadas das páginas da RSSSF dão a data e a rodada, de 1910/11 a 1915/16 e desde 1996/97. De 1999/2000 a 2025/26, a base é a matriz da Wikipédia, com as rodadas da RSSSF e, desde 2006/07, o ogol. A casar e a resolver_placares vieram do mlt-1 e fizeram 26 trocas. As tabelas da RSSSF de cada temporada servem de conferência. São 2 pontos por vitória até 1994/95 e 3 desde 1995/96.
- Os W.O. da matriz da RSSSF seguem as notas dela. Os "awd" estão em AWD, com os gols de campo que as tabelas contam. Os "0a3" são forfait, com os gols do placar dado. Em 1916/17, o Fola x Jeunesse é derrota para os dois. No F91 x Käerjéng de 2010/11, fica o placar dado pela federação. Ficam fora os resultados anulados: o Sporting, o Chiers e o Sparta em 1909/10 (NOMES_1910), o Jeunesse Echternach em 1910/11, o SC Differdange em 1911/12, o Stade Dudelange e o S.Vg. Esch em 1913/14, e os jogos do Sporting no mata-mata de 1914/15, anulados pelo protesto do US Hollerich. Os rótulos da matriz da RSSSF foram corrigidos em 1946/47 (US Dudelange e Progrès trocados), em 1996/97 (Aris e Avenir trocados) e na fase final de 1993/94 (rótulos deslocados). Em 1909/10, o Hollerich x National é W.O. sem gols (WO_1910).
- De 1987/88 a 1993/94, o grupo do título começa com a metade dos pontos da 1ª fase, sem arredondar. Os grupos de rebaixamento, com clubes da 2ª divisão, ficam fora do pacote como as barragens (decisão do Guilherme, 24/12/2026, como o grupo misto do geo-1). A classificação traz os outros clubes da 1ª divisão pela 1ª fase, com os números só dela. De 1999/2000 a 2005/06, os grupos acumulam a 1ª fase, e os dois de rebaixamento são juntados pelos pontos acumulados. A 1914/15 (cinco séries e o mata-mata do título) e a 1944/45 (Coupe de la Libération) têm a classificação do mata-mata (D-02). São 16 desempates na fase "Desempate": 1910/11, 1911/12 (W.O.), 1930/31, 1931/32, 1936/37 (os dois triangulares), 1948/49, 1952/53, 1960/61 e 1961/62. Em 1924/25, o Spora é o campeão pela federação.
- Até 1914/15, não há rebaixamento em campo: em 1910/11 o Racing saiu em protesto, depois de 1912/13 os clubes escolheram a divisão, e em 1914/15 a liga foi em séries por causa da guerra. O Alliance Dudelange de 1959/60 não caiu em campo: foi uma punição disciplinar (D-18). O Aris de 1987/88 caiu na redução da liga para 10 clubes. Do ogol, saíram 2 duplicatas: a 22ª rodada de 2024/25 e a 20ª de 2025/26, que repetem a 8ª e a 6ª. Da RSSSF, saiu a data de 29/04/2001 do Rodange x Rumelange. Na identidade 1, a exceção aprovada separa pelo nome o Alliance e o US Dudelange, e o Chiers e o Racing Rodange. Em 1953/54, o Red Boys estava ligado ao F91 Dudelange, e o link errado foi corrigido pelo nome; em 1959/60 e 1968/69, o "CA Fola Esch" é o clube de atletismo, e esses jogos ficam com o Fola Esch.

## 10. Arquivos

- Código: `coleta/lux-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_lux.py`.
- Fontes baixadas: `data/coleta/lux-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-lux-1/`.
- Pacote: `data/coleta/lux-1/pacote/`; relatório: `docs/coleta/lux-1.md`.
- Refazer do zero: `python coleta/lux-1/baixar.py ...` (ver o docstring), `python coleta/lux-1/importar.py`, `python coleta/comum-europa/testar_carga.py lux-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

