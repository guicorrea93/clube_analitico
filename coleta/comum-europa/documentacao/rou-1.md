# Campeonato Romeno (`rou-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/rou-1/pacote/` e do importador `coleta/rou-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/rou-1.md`.

## 1. O que temos

- **Edições:** 108, de 1909/10 a 2025/26.
- **Jogos:** 21657; **gols:** 59299; **gols com autor:** 30 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 143; **artilheiros:** 88 temporadas com artilheiro (97 linhas, com empates).
- **Classificação final:** 108 temporadas; **rodada a rodada:** 78 temporadas.
- **Tabelas publicadas guardadas para conferência:** 3159 linhas, de 185 tabelas.
- **Observação da competição:** Os 108 títulos da lista da RSSSF e da Wikipédia: os torneios de Bucareste e Ploiești de 1909/10 a 1920/21 (sem 1916-1919, guerra), o campeonato nacional em mata-mata entre os campeões regionais de 1921/22 a 1931/32 e a Divizia A desde 1932/33 (Liga I desde 2006/07; sem 1941/42 a 1945/46, guerra). Não inclui o torneio de guerra de 1942/43.

## 2. Fontes e regras

**Fontes:**

- Wikipédia (en): tabela final dos torneios de 1909/10 a 1920/21; fichas do mata-mata (data, estádio, árbitro, gols); matriz de resultados da Divizia A (base dos jogos de 1932/33 a 1940/41 e de 1954) e tabelas (ordem oficial, punições);
- RSSSF: os jogos do mata-mata nacional e a final dos anos de dois grupos (roemhist.html), as tabelas finais (roemhist.html até 1997/98 e a página de cada temporada desde 1998/99), a lista de campeões e de artilheiros;
- ogol (zerozero): base dos jogos desde 1946/47 (menos 1954), com data, hora e rodada; calendários em `data/cache/ogol-rou-1/`;
- football-data (desde 2012/13): conferência de placar e hora.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e retirada viram "não caiu"); em 1940/41 (antes da guerra), a marca da Wikipédia. Mando invertido no ogol: vale a matriz da Wikipédia quando ela tem o par ao contrário com o mesmo placar. Mata-mata: o vencedor do W.O. é quem joga a fase seguinte; na final, o campeão da RSSSF.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 65 tabelas, confronto direto em 25, média de gols em 23).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 215 tabelas fecham com os jogos e 11 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1940/41, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1914/15, 1915/16, 1919/20, 1920/21, 1921/22, 1922/23, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1928/29, 1929/30, 1930/31, 1931/32.
- Temporadas com alguma tabela divergente: 1933/34, 1940/41, 1946/47, 1947/48, 1990/91, 2004/05, 2005/06, 2007/08, 2021/22.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 92 | 12% | 0% | 0% | 12% | 0% | 7% | 0% | 8% | 0.0 |
| 1930s | 1050 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 760 | 79% | 0% | 79% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1407 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1950 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 2862 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 3059 | 100% | 0% | 90% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 3060 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2664 | 100% | 58% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2863 | 100% | 100% | 88% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1890 | 100% | 99% | 80% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1932/33: 14 clubes
- 1933/34: 16 clubes
- 1934/35 a 1936/37: 12 clubes
- 1937/38: 20 clubes
- 1938/39 a 1939/40: 12 clubes
- 1940/41: 13 clubes
- 1946/47: 14 clubes
- 1947/48: 16 clubes
- 1948/49: 14 clubes
- 1950 a 1953: 12 clubes
- 1954: 14 clubes
- 1955 a 1956: 13 clubes
- 1957/58 a 1959/60: 12 clubes
- 1960/61 a 1961/62: 14 clubes
- 1962/63: 15 clubes
- 1963/64 a 1967/68: 14 clubes
- 1968/69 a 1972/73: 16 clubes
- 1973/74 a 1999/00: 18 clubes
- 2000/01 a 2005/06: 16 clubes
- 2006/07 a 2014/15: 18 clubes
- 2015/16 a 2019/20: 14 clubes
- 2020/21 a 2025/26: 16 clubes
- 1909/10 a 1911/12: 3 clubes
- 1912/13: 6 clubes
- 1913/14: 4 clubes
- 1914/15: 6 clubes
- 1915/16 a 1919/20: 4 clubes
- 1920/21: 6 clubes
- 1921/22: 7 clubes
- 1922/23: 8 clubes
- 1923/24: 9 clubes
- 1924/25: 10 clubes
- 1925/26: 11 clubes
- 1926/27: 10 clubes
- 1927/28 a 1929/30: 12 clubes
- 1930/31 a 1931/32: 5 clubes

**Pontos por vitória:**

- 1932/33 a 1993/94: 2
- 1994/95 a 2025/26: 3
- 1909/10 a 1931/32: 2

**Nome oficial:**

- 1932/33 a 2005/06: Divizia A
- 2006/07 a 2025/26: Liga I
- 1909/10 a 1920/21: Campionatul de Fotbal (Bucareste e Ploiești)
- 1921/22 a 1931/32: Campionatul Național

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1932/33: Primeira fase (grupos, pontos_corridos); Final (mata_mata, ida_volta)
- 1933/34: Primeira fase (grupos, pontos_corridos); Final (mata_mata, ida_volta)
- 1937/38: Primeira fase (grupos, pontos_corridos); Final (mata_mata, ida_volta)
- 2015/16: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1921/22: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1922/23: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1923/24: Preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924/25: Preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925/26: Preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1926/27: Preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927/28: Preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928/29: Preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1929/30: Preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1930/31: Preliminar (mata_mata, jogo_unico); Primeira fase (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1931/32: Preliminar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols: 64 temporadas
- jogo único; empate, novo jogo: 40 temporadas
- pontos, confronto direto, saldo de gols: 25 temporadas
- pontos, média de gols (goal average): 21 temporadas
- pontos: 9 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 3 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1990/91: punições: Corvinul Hunedoara -2 pontos
- 2001/02: punições: Rapid București -1 pontos
- 2005/06: punições: Sportul Studențesc -1 pontos
- 2012/13: punições: Oțelul Galați -2 pontos
- 2015/16: punições: CFR Cluj -10 pontos; Petrolul Ploiești -6 pontos; pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2016/17: punições: CFR Cluj -6 pontos; Pandurii Târgu Jiu -6 pontos; ACS Poli Timișoara -14 pontos; ASA 2013 Târgu Mureș -9 pontos; pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2017/18: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2018/19: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2019/20: punições: Astra Giurgiu -3 pontos; pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2020/21: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2021/22: punições: Gaz Metan Mediaș -22 pontos; pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2022/23: punições: FC Hermannstadt -9 pontos; pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2023/24: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2024/25: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2025/26: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 1919/20: a RSSSF duvida dos títulos do Venus București de 1919/20 e 1920/21: só torneios com clubes da capital (e de Ploiești), sem os da Transilvânia, e não está claro que o Venus os venceu; o título fica, como na lista da RSSSF e na Wikipédia
- 1920/21: a RSSSF duvida dos títulos do Venus București de 1919/20 e 1920/21: só torneios com clubes da capital (e de Ploiești), sem os da Transilvânia, e não está claro que o Venus os venceu; o título fica, como na lista da RSSSF e na Wikipédia

## 6. Campeões, rebaixados e punições

**Títulos:**

- FCSB: 28
- Dinamo București: 18
- CFR Cluj: 8
- Venus București: 7
- UTA Arad: 6
- Chinezul Timișoara: 6
- Universitatea Craiova: 5
- Ripensia Timișoara: 4
- Petrolul Ploiești: 4
- Rapid București: 3
- Unirea Tricolor București: 2
- Argeș Pitești: 2
- FCV Farul Constanța: 2
- Olympia București: 2
- Prahova Ploiești: 2
- Colentina București: 2
- CA Oradea: 1
- Unirea Urziceni: 1
- Oțelul Galați: 1
- Astra Giurgiu: 1
- Româno-Americană București: 1
- Colțea Brașov: 1
- CSM Reșița: 1

**Rebaixamentos:** 221 no total; quem mais caiu: Universitatea Cluj (9), Petrolul Ploiești (9), Politehnica Timișoara (9), Jiul Petroșani (8), Politehnica Iași (7).

**Punições em pontos:**

- 1990/91: Corvinul Hunedoara -2
- 2001/02: Rapid București -1
- 2005/06: Sportul Studențesc -1
- 2012/13: Oțelul Galați -2
- 2015/16: CFR Cluj -10
- 2015/16: Petrolul Ploiești -6
- 2016/17: CFR Cluj -6
- 2016/17: Pandurii Târgu Jiu -6
- 2016/17: ACS Poli Timișoara -14
- 2016/17: ASA 2013 Târgu Mureș -9
- 2019/20: Astra Giurgiu -3
- 2021/22: Gaz Metan Mediaș -22
- 2022/23: FC Hermannstadt -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/rou-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1939/40 · Phoenix Baia Mare:** não começou 1940/41: com a Segunda Arbitragem de Viena, Baia Mare passou à Hungria (Wikipédia; RSSSF: "left 1st division")
- **1939/40 · CAM Timișoara:** proibido de disputar 1940/41 por razões políticas, por ser um time operário (Wikipédia; RSSSF: "left 1st division")
- **1939/40 · Vagonul Arad:** proibido de disputar 1940/41 por razões políticas, por ser um time operário (Wikipédia; RSSSF: "left 1st division")
- **1946/47 · Carmen București:** dissolvido em 1947 (RSSSF: "Carmen were dissolved")
- **1946/47 · Ferar Cluj:** passou a se chamar CFR Cluj (RSSSF: "Ferar Cluj becomes CFR Cluj"); a Wikipédia tem um artigo para cada, e o cadastro segue os links
- **1947/48 · Maccabi București:** o Ciocanul deu lugar ao Dinamo București, que entrou em 1948/49 (RSSSF: "Ciocanul becomes Dinamo Bucuresti")
- **1957/58 · Dinamo Brașov:** a vaga passou ao Dinamo Bacău em 1958/59 (RSSSF: "Dinamo Cluj becomes Dinamo Bacau")
- **1962/63 · Viitorul București:** dissolvido depois do 1º turno (Wikipédia)
- **1989/90 · Victoria București:** dissolvido depois da Revolução Romena de 1989 (Wikipédia)
- **1989/90 · Olt Scornicești:** dissolvido depois da Revolução Romena de 1989 (Wikipédia)
- **1990/91 · Universitatea Craiova:** o mesmo time seguiu em 1991/92 como FC Universitatea Craiova; pela identidade combinada (16/12/2026), o cadastro separa o CS Universitatea Craiova (até 1990/91) do FC U Craiova 1948 (de 1991/92 a 2011/12)
- **2002/03 · Astra Giurgiu:** fundiu-se com o Petrolul Ploiești, campeão da Divizia B, que vendeu a vaga de acesso ao Oțelul Galați (Wikipédia, 2002/03 e 2003/04)
- **2021/22 · Academica Clinceni:** desistiu da liga (Wikipédia: "clubs withdrew from the league")
- **2021/22 · Gaz Metan Mediaș:** desistiu da liga (Wikipédia: "clubs withdrew from the league")
- **1953 · CA Câmpulung Moldovenesc:** dissolvido no verão de 1953, depois do 1º turno (Wikipédia: "CA Câmpulung Moldovenesc was disbanded in the summer of 1953, after the first part of the season")
- **2005/06 · Sportul Studențesc:** impedido de jogar 2006/07 por não cumprir os requisitos da licença, 4º colocado; o Pandurii, 15º, ficou na Liga I (Wikipédia: "was denied the right to participate ... because it failed to meet the licensing requirements")
- **2009/10 · Internațional Curtea de Argeș:** licença negada para 2010/11, 12º colocado; o Pandurii, o melhor dos rebaixados, ficou (Wikipédia: "Internațional were denied a licence for the 2010–11 season")
- **2010/11 · Politehnica Timișoara:** licença negada para 2011/12 pelas dívidas, 2º colocado (Wikipédia: "Timișoara and Gloria Bistrița were denied a licence for the 2011–12 season because of accumulated debt")
- **2010/11 · Gloria Bistrița:** licença negada para 2011/12 pelas dívidas, 14º colocado, fora da zona (Wikipédia: "Timișoara and Gloria Bistrița were denied a licence for the 2011–12 season because of accumulated debt")
- **2012/13 · Rapid București:** licença negada para 2013/14, 8º colocado; o Concordia Chiajna, 15º, ficou (Wikipédia: "Rapid did not obtain a licence for the 2013–14 season, therefore Concordia Chiajna were spared from relegation")
- **2013/14 · FC Vaslui:** licença negada para 2014/15 por razões financeiras, 6º colocado (Wikipédia: "Vaslui did not receive a license for financial reasons")

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **2005/06 · Pandurii Târgu Jiu:** ficou na Liga I porque o Sportul Studențesc não teve a licença (Wikipédia: "Pandurii Lignitul Târgu Jiu (15th place) was spared from relegation")
- **2008/09 · Gaz Metan Mediaș:** ficou na Liga I como o melhor dos rebaixados, porque o Argeș Pitești foi rebaixado por suborno de árbitros (Wikipédia: "Gaz Metan as best-placed relegated team were therefore spared from relegation")
- **2009/10 · Pandurii Târgu Jiu:** ficou na Liga I como o melhor dos rebaixados, porque o Internațional não teve a licença (Wikipédia: "Pandurii Târgu Jiu as the best-placed relegated team were therefore spared from relegation")
- **2010/11 · Sportul Studențesc:** ficou na Liga I, o único dos rebaixados com a licença (Wikipédia: "Sportul Studențesc as the only team from the relegated sides holding a Liga I licence were hence spared from relegation")
- **2012/13 · Concordia Chiajna:** ficou na Liga I porque o Rapid não teve a licença (Wikipédia: "therefore Concordia Chiajna were spared from relegation")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1919/20:** a RSSSF duvida dos títulos do Venus București de 1919/20 e 1920/21: só torneios com clubes da capital (e de Ploiești), sem os da Transilvânia, e não está claro que o Venus os venceu; o título fica, como na lista da RSSSF e na Wikipédia
- **1920/21:** a RSSSF duvida dos títulos do Venus București de 1919/20 e 1920/21: só torneios com clubes da capital (e de Ploiești), sem os da Transilvânia, e não está claro que o Venus os venceu; o título fica, como na lista da RSSSF e na Wikipédia
- **1961/62:** o ogol dá dois jogos do mesmo clube no mesmo dia (FC Brașov em 03/12/1961, rodadas 11 e 13); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol
- **1981/82:** o ogol dá dois jogos do mesmo clube no mesmo dia (Politehnica Timișoara em 25/10/1981); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol
- **1989/90:** o ogol dá dois jogos do mesmo clube no mesmo dia (Universitatea Craiova em 29/04/1990, rodadas 25 e 28; FCM Bacău em 05/06/1990, rodadas 25 e 34); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol
- **1994/95:** o ogol dá dois jogos do mesmo clube no mesmo dia (as rodadas 29 e 30 inteiras em 20/05/1995); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol

## 8. O que não deu para coletar

- **Jogos de 1909/10 a 1920/21:** só a tabela final (a RSSSF tem resultados soltos de alguns torneios).
- **Datas de 1932/33 a 1940/41 e de 1954:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz.
- **Autores dos gols e cartões:** sem a ESPN; só os das fichas da Wikipédia no mata-mata.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem os jogos de 1909/10 a 1920/21 (só a tabela final da Wikipédia; a de 1920/21 está incompleta, sem os gols), sem datas de 1932/33 a 1940/41 e de 1954 (só a matriz) e sem autores dos gols e cartões (a ESPN não tem a liga), fora os das fichas da Wikipédia no mata-mata de 1921/22 a 1931/32. No mata-mata, os jogos sem ficha ficam sem data e com o mando pela ordem da RSSSF.
- Datas do ogol sem 3ª fonte: dois jogos do mesmo clube no mesmo dia em 1961/62, 1981/82, 1989/90 e as rodadas 29 e 30 de 1994/95 (20/05/1995); cinco datas fora da temporada corrigidas para o mesmo dia e mês no ano dela e uma pelo football-data.
- 1920/21: campeão o Unirea Tricolor, pela Wikipédia (a lista da RSSSF dá o Venus, com dúvida); algumas temporadas da matriz (1933/34, 1940/41) não fecham com as tabelas: ficam os números publicados.
- Fora do escopo (decisão do Guilherme, 16/12/2026): o torneio de guerra de 1942/43, as fases regionais de 1921/22 a 1931/32, os play-offs pela vaga europeia e as barragens com a 2ª divisão, e 2026/27.
- A hora é a local de Bucareste, pelo ogol (no horário de Brasília, convertida) desde 2004/05 e pelo football-data desde 2012/13, conferidos entre si (97,8% iguais). Na ordem da PE-57 (25/12/2026), quando as duas fontes divergem vale o football-data: 88 jogos de 2012/13 a 2024/25, listados nas ocorrências. 2003/04 fica sem hora e 2004/05 com 138 de 240, porque o ogol dá a marca de hora desconhecida.

**Com o agente de revisão:** decisões da coleta que ele confere.

- 1909/10 a 1920/21: só a tabela final da Wikipédia (sem jogos). 1921/22 a 1931/32: o mata-mata nacional pela RSSSF, com data, mando, estádio, árbitro e gols da ficha da Wikipédia quando ela tem o jogo; o vencedor do W.O. é quem joga a fase seguinte (na final, o campeão da RSSSF). Classificação como no ger-1 antes da Bundesliga.
- 1932/33, 1933/34 e 1937/38: dois grupos (matriz da Wikipédia) e final de ida e volta (RSSSF, sem data); o campeão e o vice pela final, os outros pela posição no grupo. Desde 2015/16, play-off e play-out com a metade dos pontos da fase regular (em ajuste_pontos).
- Identidade 1 (16/12/2026): FCSB = CCA/Steaua; Universitatea Craiova (CS) e FC U Craiova 1948; Farul antigo e FCV Farul (Viitorul); o Dinamo Orașul Stalin e o Dinamo Cluj juntos (Dinamo Brașov); os Politehnica Timișoara de 2002 a 2011 juntos com o FC Politehnica; o ogol de 1997/98 dá o Universitatea Cluj como CFR Cluj; o de 1954 a 1956, o Dinamo Brașov com o código do FC Brașov e as edições com o ano seguinte.
- W.O. da matriz (3-0) que as tabelas contam sem os gols e derrota para os dois (1936/37, 1940/41) pelas notas da matriz e da RSSSF; 1989/90: a matriz troca o Petrolul e o Politehnica Timișoara (fica o ogol).
- D-228 e D-245 (25 e 26/12/2026): só a página de 1998/99 da RSSSF tem rodadas da liga com intervalo de datas (a 6ª, "[Sep 12,13]", e a 22ª, "[Apr 2-4]"; 18 jogos), todos com a data do ogol. Os 17 que caem dentro do intervalo levam "data entre ... (a página dá só o intervalo; dia do ogol)" (INTERVALOS_RSSSF). O Ceahlăul x Argeș (11/09/1998) cai fora e fica com a data do ogol, com a observação (FORA_DO_INTERVALO).
- Item 1 do parecer de 26/12/2026 (D-18). Não caíram, por licença negada (notas da Wikipédia): Sportul Studențesc 2005/06, Internațional 2009/10, Politehnica Timișoara e Gloria Bistrița 2010/11, Rapid 2012/13 e FC Vaslui 2013/14. Também não caiu o CA Câmpulung Moldovenesc em 1953 (dissolvido). Ficaram, com "rebaixado em campo, readmitido" (READMITIDOS): Pandurii 2005/06 e 2009/10, Gaz Metan 2008/09, Sportul 2010/11 e Concordia 2012/13. O Argeș 2008/09, rebaixado por suborno de árbitros, continua rebaixado.

## 10. Arquivos

- Código: `coleta/rou-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_rou.py`.
- Fontes baixadas: `data/coleta/rou-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-rou-1/`.
- Pacote: `data/coleta/rou-1/pacote/`; relatório: `docs/coleta/rou-1.md`.
- Refazer do zero: `python coleta/rou-1/baixar.py ...` (ver o docstring), `python coleta/rou-1/importar.py`, `python coleta/comum-europa/testar_carga.py rou-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

