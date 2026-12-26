# Campeonato Búlgaro (`bul-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/bul-1/pacote/` e do importador `coleta/bul-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/bul-1.md`.

## 1. O que temos

- **Edições:** 100, de 1924/25 a 2025/26.
- **Jogos:** 17773; **gols:** 47723; **gols com autor:** 55 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 137; **artilheiros:** 78 temporadas com artilheiro (86 linhas, com empates).
- **Classificação final:** 100 temporadas; **rodada a rodada:** 27 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2626 linhas, de 160 tabelas.
- **Observação da competição:** Os 100 títulos desde 1924/25: o mata-mata entre os campeões regionais (1924/25 a 1936/37 e 1940/41 a 1947/48), a Divisão Nacional (1937/38 a 1939/40) e a A Group (desde 1948/49; Primeira Liga desde 2016/17), com os campeonatos de ano civil de 1950 a 1958.

## 2. Fontes e regras

**Fontes:**

- RSSSF: a página única bulghist.html (o mata-mata, com os jogos, e as tabelas até 1992), a página de cada temporada (tablesb/bulgYY.html: as datas do mata-mata até 1936/37 e as tabelas desde 1992/93), a lista de campeões (bulgchamp.html) e a de artilheiros (bulgtops.html, desde 1948/49);
- ogol (zerozero, "liga-bulgara"): base dos jogos desde 1999/00, com data, hora (no horário de Brasília; no pacote, a hora local da Bulgária) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-bul-1/`;
- Wikipédia (en): os confrontos do mata-mata (os clubes pelos links) e as fichas das finais (data, mando, estádio, árbitro, gols); a matriz de resultados (base dos jogos de 1937/38 a 1998/99, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência, dissolução e exclusão viram "não caiu"). Pontos: 2 por vitória até 1992/93, 3 desde 1993/94; de 1984/85 a 1986/87 o 0-0 não deu ponto (aqui, empate sem ponto).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 77 tabelas, confronto direto em 28, número de vitórias em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 176 tabelas fecham com os jogos e 34 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1951, 1954, 1955, 1958/59, 1959/60, 1960/61, 1962/63, 1963/64, 1968/69, 1983/84, 1989/90, 1997/98, 1998/99, 2012/13, 1924/25, 1925/26, 1927/28, 1928/29, 1929/30, 1930/31, 1931/32, 1932/33, 1933/34, 1934/35, 1935/36, 1936/37, 1940/41, 1941/42, 1942/43, 1944/45, 1945/46, 1946/47, 1947/48.
- Temporadas com alguma tabela divergente: 1937/38, 1938/39, 1951, 1954, 1955, 1956, 1958/59, 1959/60, 1960/61, 1962/63, 1963/64, 1968/69, 1983/84, 1989/90, 1992/93, 1995/96, 1997/98, 1998/99, 2000/01, 2006/07, 2009/10, 2012/13.
- Temporadas com número de jogos diferente do turno e returno completo: 1972/73 (306 de 304).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 37 | 97% | 0% | 0% | 14% | 0% | 11% | 0% | 5% | 0.0 |
| 1930s | 364 | 23% | 0% | 0% | 2% | 0% | 1% | 0% | 2% | 0.0 |
| 1940s | 285 | 5% | 0% | 0% | 5% | 0% | 1% | 0% | 3% | 0.0 |
| 1950s | 1522 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 2284 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 2532 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 2400 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 2370 | 10% | 0% | 10% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2282 | 96% | 67% | 96% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2164 | 100% | 99% | 88% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1533 | 97% | 97% | 88% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1937/38 a 1950: 10 clubes
- 1951 a 1952: 12 clubes
- 1953: 16 clubes
- 1954 a 1955: 14 clubes
- 1956 a 1959/60: 12 clubes
- 1960/61 a 1961/62: 14 clubes
- 1962/63 a 1970/71: 16 clubes
- 1971/72 a 1972/73: 18 clubes
- 1973/74 a 1999/00: 16 clubes
- 2000/01 a 2002/03: 14 clubes
- 2003/04 a 2012/13: 16 clubes
- 2013/14: 14 clubes
- 2014/15: 12 clubes
- 2015/16: 9 clubes
- 2016/17 a 2021/22: 14 clubes
- 2022/23 a 2025/26: 16 clubes
- 1924/25: 6 clubes
- 1925/26: 11 clubes
- 1927/28: 5 clubes
- 1928/29: 10 clubes
- 1929/30: 9 clubes
- 1930/31: 12 clubes
- 1931/32 a 1932/33: 13 clubes
- 1933/34: 14 clubes
- 1934/35: 13 clubes
- 1935/36: 12 clubes
- 1936/37: 14 clubes
- 1940/41: 11 clubes
- 1941/42: 22 clubes
- 1942/43: 26 clubes
- 1944/45: 24 clubes
- 1945/46: 16 clubes
- 1946/47: 15 clubes
- 1947/48: 16 clubes

**Pontos por vitória:**

- 1937/38 a 1992/93: 2
- 1993/94 a 2025/26: 3
- 1924/25 a 1947/48: 2

**Nome oficial:**

- 1937/38 a 1939/40: Divisão Nacional
- 1948/49 a 1999/00: A Group
- 2000/01 a 2015/16: A PFG
- 2016/17 a 2025/26: Primeira Liga Profissional (efbet Liga)
- 1924/25 a 1942/43: Campeonato Estatal
- 1944/45 a 1947/48: Campeonato da República

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 2001/02: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2013/14: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2014/15: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1924/25: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925/26: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927/28: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928/29: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1929/30: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1930/31: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1931/32: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1932/33: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1933/34: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1934/35: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1935/36: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1936/37: Primeira fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1940/41: Primeira fase (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1941/42: Primeira fase (mata_mata, jogo_unico); Segunda fase (mata_mata, jogo_unico); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1942/43: Primeira fase (mata_mata, ida_volta); Segunda fase (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1944/45: Primeira fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1945/46: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1946/47: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1947/48: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 57 temporadas
- jogo único; empate, prorrogação e novo jogo: 56 temporadas
- pontos, confronto direto, saldo de gols: 23 temporadas
- soma dos placares; empate, prorrogação e terceiro jogo: 21 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 20 temporadas
- jogo único; empate, jogo extra: 7 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 5 temporadas
- pontos, número de vitórias, saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1971/72: punições: Chernomorets Burgas -2 pontos; Yantra Gabrovo -6 pontos
- 1982/83: punições: Botev Vratsa -2 pontos
- 1998/99: punições: Litex Lovech -3 pontos; Levski Sofia -3 pontos; Velbazhd Kyustendil -1 pontos; CSKA Sofia -1 pontos
- 2001/02: punições: Levski Sofia -32 pontos; Litex Lovech -27 pontos; CSKA Sofia -26 pontos; Lokomotiv Plovdiv -26 pontos; Slavia Sofia -18 pontos; Naftex Burgas -21 pontos; Marek Dupnitsa -12 pontos; Lokomotiv Sofia -14 pontos; Spartak Varna -13 pontos; Chernomorets Burgas -13 pontos; Cherno More Varna -12 pontos; Spartak Pleven -16 pontos; Belasitsa Petrich -11 pontos; Beroe Stara Zagora -7 pontos
- 2002/03: punições: Lokomotiv Plovdiv -3 pontos
- 2004/05: punições: Lokomotiv Sofia -3 pontos
- 2006/07: punições: Chernomorets Burgas Sofia -3 pontos
- 2009/10: punições: Botev Plovdiv -6 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- CSKA Sofia: 31
- Levski Sofia: 27
- Ludogorets Razgrad: 14
- Slavia Sofia: 7
- Lokomotiv Sofia: 4
- Litex Lovech: 4
- Vladislav Varna: 3
- Botev Plovdiv: 2
- Ticha Varna: 1
- Spartak Plovdiv: 1
- Beroe Stara Zagora: 1
- Etar Veliko Tarnovo: 1
- Lokomotiv Plovdiv: 1
- AS 23 Sofia: 1
- Spartak Varna: 1
- Sportklub Sofia: 1

**Rebaixamentos:** 185 no total; quem mais caiu: Spartak Varna (10), Dunav Ruse (9), Beroe Stara Zagora (9), Minyor Pernik (9), Spartak Pleven (8).

**Punições em pontos:**

- 1971/72: Chernomorets Burgas -2
- 1971/72: Yantra Gabrovo -6
- 1982/83: Botev Vratsa -2
- 1998/99: Litex Lovech -3
- 1998/99: Levski Sofia -3
- 1998/99: Velbazhd Kyustendil -1
- 1998/99: CSKA Sofia -1
- 2001/02: Levski Sofia -32
- 2001/02: Litex Lovech -27
- 2001/02: CSKA Sofia -26
- 2001/02: Lokomotiv Plovdiv -26
- 2001/02: Slavia Sofia -18
- 2001/02: Naftex Burgas -21
- 2001/02: Marek Dupnitsa -12
- 2001/02: Lokomotiv Sofia -14
- 2001/02: Spartak Varna -13
- 2001/02: Chernomorets Burgas -13
- 2001/02: Cherno More Varna -12
- 2001/02: Spartak Pleven -16
- 2001/02: Belasitsa Petrich -11
- 2001/02: Beroe Stara Zagora -7
- 2002/03: Lokomotiv Plovdiv -3
- 2004/05: Lokomotiv Sofia -3
- 2006/07: Chernomorets Burgas Sofia -3
- 2009/10: Botev Plovdiv -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bul-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1950 · Slavia Sofia:** a reforma das sociedades esportivas (DSO) de 1/1/1951 pôs o DSO Udarnik, que levava o Slavia de antes da reforma, na 2ª divisão (RSSSF: "DSO Udarnik (carrying the projection of pre-reform Slavia of Sofia) is entered into second level")
- **1953 · VSO Sofia:** era a seleção búlgara ("Sboren otbor na DSO"), posta na liga para se preparar para as eliminatórias da Copa de 1954 e tirada depois de 13 jogos, todos anulados (RSSSF; Wikipédia)
- **1955 · VVS Sofia:** tirado da liga antes de 1956 pela reorganização dos times do exército, sem ter caído em campo (RSSSF: "relegated from the group to a lower level before the start of the next season due to a reorganization of the army teams")
- **1993/94 · Yantra Gabrovo:** excluído depois da 8ª rodada por tentar subornar o Beroe, com os resultados anulados (Wikipédia: "relegated from the group after round 8 for trying to bribe Beroe Stara Zagora"; D-18: exclusão não é queda em campo)
- **2000/01 · Hebar Pazardzhik:** "fundiu-se" com o Belasitsa Petrich, que ficou com a vaga dele na 1ª divisão (RSSSF)
- **2000/01 · Velbazhd Kyustendil:** "fundiu-se" com o Lokomotiv Plovdiv, que ficou com a vaga dele na 1ª divisão (RSSSF)
- **2005/06 · Pirin Blagoevgrad:** excluído depois de dois jogos por não acertar as dívidas e mandado à 3ª divisão regional, com os resultados anulados (Wikipédia; D-18: exclusão não é queda em campo)
- **1966/67 · Spartak Plovdiv:** fundiu-se com o Botev Plovdiv e o Akademik Plovdiv no Trakia Plovdiv, que ficou com a vaga do Botev; o Maritsa Plovdiv subiu na vaga do Spartak (RSSSF)
- **1967/68 · Spartak Sofia:** jogou o 1º turno de 1968/69 e fundiu-se com o Levski no Levski-Spartak no inverno; o Akademik Sofia ficou com os pontos dele (RSSSF; a tabela da Wikipédia de 1968/69 traz o Akademik)
- **1981/82 · Marek Dupnitsa:** saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Beroe, Akademik Sofia")
- **1983/84 · Volov Shumen:** saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Lokomotiv Plovdiv, Haskovo")
- **1983/84 · Belasitsa Petrich:** saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Lokomotiv Plovdiv, Haskovo")
- **2010/11 · Pirin 1922 Blagoevgrad:** licença profissional negada para 2011/12, 13º colocado (Wikipédia: "The team did not receive a license for professional football for the next season"; RSSSF, bulg2011.html: "the forced relegation of Pirin Blagoevgrad")
- **2014/15 · Lokomotiv Sofia:** licença negada para 2015/16, 3º colocado (RSSSF, bulg2015.html: "Lokomotiv (Sofija) and CSKA were denied a top level license for 2015/16")
- **2014/15 · CSKA Sofia:** licença negada para 2015/16, 5º colocado (RSSSF, bulg2015.html: "Lokomotiv (Sofija) and CSKA were denied a top level license for 2015/16")
- **2018/19 · Vereya:** expulso da liga pela federação em 07/05/2019, depois de um aviso da UEFA (Wikipédia: "BFU expels a club from the First League"); expulsão não é queda (D-18)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1939/40:** a Divisão Nacional acabou depois de 1939/40 (o campeonato voltou ao mata-mata até 1947/48): os rebaixados são os da marca da Wikipédia (Dunav Ruse e Vladislav Varna)
- **1948/49:** 1949/50 foi abandonado depois de duas rodadas, com a reforma que trocou os clubes pelas sociedades esportivas (DSO) e remontou a liga de 1950 (RSSSF): os rebaixados são os da marca da Wikipédia (Bdin Vidin e Chernomorets Burgas)
- **1951:** o DSO Torpedo Pleven (no artigo do Spartak Pleven) caiu e o DSO Spartak Pleven (o mesmo artigo) subiu: os rebaixados são os da marca da Wikipédia, como na RSSSF (Cherveno Zname, Stroitel, Torpedo Pleven e Torpedo Ruse, este no artigo do Dunav Ruse)
- **1961/62:** o Marek Dupnitsa, marcado como rebaixado na Wikipédia, ficou na liga pelo torneio de qualificação (RSSSF)
- **1981/82:** o Marek Dupnitsa caiu no play-off com o 2º da 2ª divisão (RSSSF: Marek 0-0 e 1-2 Rozova Dolina); a Wikipédia marca só os dois últimos
- **1983/84:** o Belasitsa Petrich e o Volov Shumen caíram nos play-offs com a 2ª divisão (RSSSF); a Wikipédia marca só os dois últimos
- **1984/85:** o 0-0 não deu ponto de 1984/85 a 1986/87 (RSSSF): a tabela da Wikipédia não conta esses jogos e a da RSSSF os põe numa coluna à parte; aqui eles contam como empate sem ponto
- **1985/86:** o 0-0 não deu ponto de 1984/85 a 1986/87 (RSSSF): ver 1984/85
- **1986/87:** o 0-0 não deu ponto de 1984/85 a 1986/87 (RSSSF): ver 1984/85

## 8. O que não deu para coletar

- **Datas de 1937/38 a 1998/99:** o ogol não tem os jogos; a Wikipédia só tem a matriz.
- **Datas do mata-mata de 1940/41 a 1947/48 (fora as finais):** a RSSSF e a Wikipédia não dão.
- **Mando no mata-mata em jogo único:** as fontes não dizem; fica a ordem da RSSSF.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga búlgara.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1937/38 a 1998/99 (o ogol não tem os jogos; a base é a matriz da Wikipédia), nem no mata-mata de 1940/41 a 1947/48 fora as finais; sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; só os das fichas das finais do mata-mata).
- Mata-mata em jogo único: o mando não vem nas fontes (fica a ordem da RSSSF).
- 22 das 81 temporadas de liga: a matriz ou o ogol não fecham com as tabelas em alguns clubes (quase sempre um gol, com a Wikipédia e a RSSSF de acordo entre si): ficam os números publicados.
- Fora do escopo (decisão do Guilherme, 22/12/2026): 1923/24 e 1943/44 (não terminaram), 1926/27 (não houve), 1949/50 (abandonado), as barragens com a 2ª divisão e 2026/27.
- Sem hora em 461 jogos (quase todo 1999/00 e 2000/01): o ogol dá a meia-noite do dia vista de Brasília, a hora que ele põe quando não tem a hora. Três jogos de 30/09/2012 ficam às 23:00, como o ogol dá (o transfermarkt dá 17:00).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o mata-mata pela RSSSF (bulghist.html), os clubes pelos links da Wikipédia; a liga pelo ogol desde 1999/00 e pela matriz da Wikipédia antes (com a trava do isr-1). 2 pontos até 1992/93, 3 desde 1993/94; 0-0 sem ponto de 1984/85 a 1986/87.
- Anulados: a seleção (VSO) em 1953, o Yantra em 1993/94 e o Pirin em 2005/06 (no fim, sem números). Rebaixados pela marca da Wikipédia em 1939/40, 1948/49 e 1951; não caíram: Slavia 1950, VVS 1955, Spartak Plovdiv 1966/67, Spartak Sofia 1967/68, Yantra 1993/94, Hebar e Velbazhd 2000/01, Pirin 2005/06.
- Identidade 1 (22/12/2026): 137 clubes; deriva de link (Vladislav, Ticha, Chernomorets, Vidima-Rakovski, Pirin) e links vermelhos explicados em clubes_bul.py. A final de 1931/32 é um jogo só (bulg32.html e Wikipédia).
- Parecer de 26/12/2026. Item 4: 38 W.O. da matriz da Wikipédia com "awd" (1953: os 8 do Marek; 1968/69: os 15 do Lokomotiv Sofia; 1969/70: os 12 do Beroe; 1997/98: 3). Item 1 (D-18): não caíram Lokomotiv Sofia e CSKA 2014/15 e Pirin 1922 2010/11 (licença negada); o Vereya 2018/19 foi expulso pela federação; o Marek 1981/82 e o Volov e o Belasitsa 1983/84 saíram fora da zona sem motivo nas fontes. Os rebaixados por punição continuam: Dunav e Chernomorets 1972/73, Spartak Pleven 1982/83, Metalurg 1998/99. Nomes de época pela função comum (epocas.py): 79 entradas em 38 clubes.

## 10. Arquivos

- Código: `coleta/bul-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_bul.py`.
- Fontes baixadas: `data/coleta/bul-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-bul-1/`.
- Pacote: `data/coleta/bul-1/pacote/`; relatório: `docs/coleta/bul-1.md`.
- Refazer do zero: `python coleta/bul-1/baixar.py ...` (ver o docstring), `python coleta/bul-1/importar.py`, `python coleta/comum-europa/testar_carga.py bul-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

