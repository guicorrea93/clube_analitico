# Campeonato Austríaco (`aut-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/aut-1/pacote/` e do importador `coleta/aut-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/aut-1.md`.

## 1. O que temos

- **Edições:** 114, de 1911/12 a 2025/26.
- **Jogos:** 18673; **gols:** 62589; **gols com autor:** 8349 (13%); **cartões:** 12751; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 81; **artilheiros:** 114 temporadas com artilheiro (121 linhas, com empates).
- **Classificação final:** 114 temporadas; **rodada a rodada:** 106 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2836 linhas, de 228 tabelas.
- **Observação da competição:** Os 114 títulos que a federação (ÖFB) reconhece, desde 1911/12: o campeonato de Viena até 1937/38, a Gauliga Ostmark de 1938/39 a 1943/44 (período alemão; os campeões também jogaram o Campeonato Alemão, competição ger-1), a liga nacional e a Bundesliga. Não inclui 1944/45 (interrompida, sem campeão).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em `data/cache/ogol-aut-1/`;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);
- RSSSF: página de cada temporada (tabela), lista de campeões e de artilheiros;
- football-data (hora, conferência) e ESPN (autores dos gols e cartões), nas temporadas que cobrem.

**Regras da importação:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (com grupos finais, o grupo do título, depois o de rebaixamento, depois a fase regular). Pontos 2-1-0 até 1994/95 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (antes de uma temporada sem campeão, a marca da tabela). O grupo intermediário com clubes da 2ª divisão (1985/86 a 1992/93) e os play-offs de acesso ficam de fora.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 48 tabelas, saldo em 83, confronto direto em 7).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 239 tabelas fecham com os jogos e 13 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1980/81.
- Temporadas com alguma tabela divergente: 1911/12, 1928/29, 1931/32, 1940/41, 1946/47, 1957/58, 1978/79, 1980/81, 1998/99, 2000/01, 2006/07, 2019/20.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 827 | 100% | 35% | 76% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 1420 | 100% | 17% | 89% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 1118 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 922 | 100% | 0% | 73% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1794 | 100% | 76% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1906 | 100% | 48% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 2042 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 2020 | 100% | 0% | 86% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1824 | 100% | 12% | 91% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1800 | 100% | 98% | 100% | 38% | 0% | 0% | 0% | 37% | 1.8 |
| 2010s | 1830 | 100% | 100% | 93% | 97% | 37% | 0% | 0% | 61% | 2.4 |
| 2020s | 1170 | 100% | 100% | 73% | 100% | 86% | 0% | 0% | 100% | 4.4 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1911/12: 11 clubes
- 1912/13 a 1918/19: 10 clubes
- 1919/20: 12 clubes
- 1920/21 a 1922/23: 13 clubes
- 1923/24: 12 clubes
- 1924/25: 11 clubes
- 1925/26 a 1927/28: 13 clubes
- 1928/29: 12 clubes
- 1929/30: 11 clubes
- 1930/31: 10 clubes
- 1931/32 a 1936/37: 12 clubes
- 1937/38 a 1938/39: 10 clubes
- 1939/40: 8 clubes
- 1940/41: 10 clubes
- 1941/42: 9 clubes
- 1942/43: 11 clubes
- 1943/44: 9 clubes
- 1945/46: 12 clubes
- 1946/47: 11 clubes
- 1947/48 a 1948/49: 10 clubes
- 1949/50 a 1950/51: 13 clubes
- 1951/52 a 1967/68: 14 clubes
- 1968/69: 15 clubes
- 1969/70 a 1970/71: 16 clubes
- 1971/72: 15 clubes
- 1972/73: 16 clubes
- 1973/74: 17 clubes
- 1974/75 a 1981/82: 10 clubes
- 1982/83 a 1984/85: 16 clubes
- 1985/86 a 1992/93: 12 clubes
- 1993/94 a 2017/18: 10 clubes
- 2018/19 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1911/12 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1911/12 a 1923/24: Erste Klasse
- 1924/25 a 1936/37: I. Liga
- 1937/38: Nationalliga
- 1938/39 a 1943/44: Gauliga Ostmark
- 1945/46 a 1948/49: Liga
- 1949/50 a 1964/65: Staatsliga A
- 1965/66 a 1973/74: Nationalliga
- 1974/75 a 2025/26: Bundesliga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1985/86: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1986/87: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1987/88: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1988/89: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1989/90: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1990/91: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1991/92: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1992/93: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols: 61 temporadas
- pontos, média de gols (goal average): 48 temporadas
- pontos, saldo de gols; pontos acumulados com a fase regular: 22 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 8 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1988/89: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1989/90: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1990/91: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1991/92: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1992/93: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1998/99: punições: Vorwärts Steyr -3 pontos
- 2006/07: punições: Sturm Graz -13 pontos; Grazer AK -28 pontos
- 2013/14: punições: Admira Wacker -5 pontos
- 2018/19: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2019/20: punições: LASK -12 pontos; pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2020/21: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2021/22: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2022/23: punições: Austria Viena -3 pontos; pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2023/24: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2024/25: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2025/26: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Rapid Viena: 32
- Austria Viena: 24
- Red Bull Salzburg: 17
- Wacker Innsbruck: 10
- Admira Wacker: 8
- First Vienna: 6
- Sturm Graz: 5
- Wiener Sport-Club: 3
- LASK: 2
- Wiener AF: 1
- Wiener AC: 1
- Floridsdorfer AC: 1
- Hakoah Viena: 1
- Wacker Viena: 1
- VÖEST Linz: 1
- Grazer AK: 1

**Rebaixamentos:** 176 no total; quem mais caiu: First Vienna (7), Simmeringer SC (7), LASK (7), Wiener AC (6), Red Bull Salzburg (6).

**Punições em pontos:**

- 1998/99: Vorwärts Steyr -3
- 2006/07: Sturm Graz -13
- 2006/07: Grazer AK -28
- 2013/14: Admira Wacker -5
- 2019/20: LASK -12
- 2022/23: Austria Viena -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/aut-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2006/07 · Pasching:** vendeu a licença, e o Austria Kärnten jogou 2007/08 no lugar dele (RSSSF, oost07)
- **1931/32 · Nicholson Viena:** o SC Nicholson jogou 1932/33 e passou a se chamar FC Wien em fevereiro de 1933 (RSSSF, oost33: "SC Nicholson changed name to FC Wien in February 1933"); no cadastro são dois clubes (pergunta ao Guilherme)
- **1943/44 · Markersdorf:** desistiu no fim da temporada, e o Wiener Sport-Club ficou com a vaga (RSSSF, oost44: "At the end of the season, LSV Markersdorf/Pielach withdrew")
- **1965/66 · SV Schwechat:** fundiu-se (por um tempo) com o Austria Viena depois da temporada e perdeu a vaga, que ficou com o 1. Wiener Neustädter SC (RSSSF, oost66)
- **1970/71 · WSG Tirol:** formou em 1971 com o Wacker Innsbruck a Spielgemeinschaft Wattens-Wacker Innsbruck (SSW Innsbruck), que jogou 1971/72 (Wikipédia de, "WSG Tirol": "1971 gelang es, mit dem zweiten Tiroler Erstligisten, dem FC Wacker Innsbruck, eine Spielgemeinschaft einzugehen")
- **1996/97 · VÖEST Linz:** o FC Linz fundiu-se com o LASK no fim da temporada, e o Admira/Wacker (10º) jogou o play-off de rebaixamento no lugar dele (RSSSF, oost97: "LASK and FC Linz are to merge into LASK Linz at the end of the season")
- **2019/20 · Mattersburg:** a falência veio depois da temporada; era o 10º, fora da zona de queda (o 12º)

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **1943/44 · Wiener Sport-Club:** ficou com a vaga do Markersdorf, que desistiu (RSSSF, oost44: "which enabled Wiener Sport-Club to keep their place")
- **1965/66 · 1. Wiener Neustädter SC:** ficou com a vaga do Schwechat, que se fundiu com o Austria (RSSSF, oost66: "thereby saving 1. Wiener Neustädter SC from relegation")
- **2019/20 · WSG Tirol:** ficou com a vaga do Mattersburg, que pediu falência em 05/08/2020

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **1960/61 · Rapid Viena · Wacker Viena · 1961-04-15:** [0, 3] interrompido aos 65' com 1-1, quando um torcedor agrediu um jogador do Wacker; a federação deu 0-3 (RSSSF, oost61)
- **1968/69 · FC Kärnten · Admira Wacker · 1968-10-20:** [3, 0] 3-1 em campo; o Admira fez 3 substituições, só 2 eram permitidas, e a federação deu 3-0 (RSSSF, oost69)
- **1971/72 · Simmeringer SC · LASK · 1971-12-14:** [0, 3] interrompido aos 70' com 0-2; a federação deu 0-3 (RSSSF, oost72)
- **2012/13 · Wacker Innsbruck (2002) · Sturm Graz · 2012-11-24:** [0, 3] interrompido aos 90+1' com 0-1; a federação deu 0-3 ao Sturm (RSSSF, oost2013; a matriz da Wikipédia dá 0-1)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1980/81:** a tabela da Wikipédia e a da RSSSF dão 46-49 ao Wiener Sport-Club, mas a soma da tabela da Wikipédia não fecha (509 gols pró, 489 contra): pelos jogos são 69 gols sofridos (erro de digitação das fontes)

## 8. O que não deu para coletar

- **Autores dos gols e cartões** antes da cobertura da ESPN.
- **O grupo intermediário de 1985/86 a 1992/93** (com clubes da 2ª divisão; fora do escopo).
- **Datas conferidas:** cerca de 235 datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol, à espera de uma 3ª fonte (contadas temporada a temporada acima).
- **Rodadas com só o intervalo de datas na RSSSF** ("Round 9 [Sep 14,15]", 159 jogos de 1996/97 e 1997/98; D-228 e D-245): todos ficam com o dia do ogol; os que caem dentro do intervalo levam "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245, 26/12/2026), e o único fora do intervalo (Admira Wacker x VÖEST Linz, W.O. de 1996/97: ogol 11/03/1997, RSSSF 8 e 9/03) leva a observação. Nenhum jogo ficou sem data por isso.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Autores dos gols e cartões só onde a ESPN cobre.
- De 1911/12 a 1915/16 e de 1938/39 a 1942/43, alguns jogos foram decididos fora de campo com o placar de campo valendo para os gols das tabelas: o jogo fica 3-0 para o vencedor (como o ogol registra), com o placar de campo na observação.
- Datas: o ogol erra o ano em alguns jogos antigos (corrigidos pela RSSSF). Cerca de 235 datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada) e ficam as do ogol, à espera de uma 3ª fonte. Nas rodadas em que a RSSSF dá só o intervalo de datas ("Round 9 [Sep 14,15]"; 159 jogos de 1996/97 e 1997/98), fica o dia do ogol. Os 158 que caem dentro do intervalo levam "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245, 26/12/2026). O único fora do intervalo (Admira Wacker x VÖEST Linz, W.O. de 1996/97: 11/03/1997 pelo ogol, 8 e 9/03 pela RSSSF) leva a observação.
- Fora do escopo (decisão do Guilherme, 02/12/2026): 1944/45 (interrompido, sem campeão) e, de 1985/86 a 1992/93, o grupo intermediário com clubes da 2ª divisão (fica só o grupo do título e a 1ª fase).
- A hora é a local de Viena (PE-T1): pela ESPN e pelo ogol (no horário de Brasília, convertida) desde 1998/99; de 1911/12 a 1964/65 o ogol já dá a hora local e ela fica como vem; de 1965/66 a 1997/98 não há hora.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia, com duas exceções: o artigo do Admira Wacker cobre também o SC Wacker Wien (até a fusão de 1971) e o VfB Mödling (até a de 1997), que jogaram contra o Admira, e aí vale o nome visível; e o link "SV Austria Salzburg" (o clube refundado em 2005) nas temporadas antigas é o Austria Salzburg de antes de 2005, que fica com o Red Bull Salzburg. Rapid Viena, First Vienna e Admira Wacker com o mesmo nome do ger-1.
- Decisão D-29 h (04/12/2026): Wacker Innsbruck, Swarovski Tirol e Tirol Innsbruck num clube; o de 2002 à parte. 1. Wiener Neustädter SC (1908) e SC Wiener Neustadt (2008) separados (AUT1-003).
- Clubes que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt, Linz, Nicholson/FC Wien, Reichsbahn/Ostbahn): o importador escolhe o membro que está nas tabelas da temporada (FAMILIAS).
- W.O. de mesa com o placar de campo nas tabelas (1911/12 a 1915/16, 1938/39 a 1942/43): fica o 3-0, e o cálculo das tabelas usa os gols de campo (MESA e a regra do 3-0 do ogol). Os demais W.O. pelas notas "awd" da RSSSF, com a nota na observação. O 3-0 do ogol que fecha com as tabelas e difere da matriz da Wikipédia é placar de campo (a matriz troca o mando nesses jogos).
- 1935/36: Austria x Libertas não disputado, derrota por 0-0 para os dois; 1941/42: os jogos do Sturm, que desistiu, anulados; 1980/81: a tabela da Wikipédia dá 49 gols sofridos ao Sport-Club (são 69; a soma não fecha).
- Rebaixados (D-18, parecer de 26/12/2026): fusão, troca de nome, desistência e falência fora da zona de queda não são queda (NAO_REBAIXADOS, com "não caiu: ..."). Os casos: 1931/32 Nicholson (passou a FC Wien em 1933, RSSSF), 1943/44 Markersdorf (desistiu), 1965/66 Schwechat (fusão com o Austria), 1970/71 WSG Wattens (Spielgemeinschaft com o Wacker Innsbruck, Wikipédia de), 1996/97 FC Linz (fusão com o LASK) e 2019/20 Mattersburg (falência). Quem ficou com a vaga na zona de queda leva "rebaixado em campo, readmitido" (D-18 d; READMITIDOS): 1943/44 Wiener Sport-Club, 1965/66 1. Wiener Neustädter SC e 2019/20 WSG Tirol.

## 10. Arquivos

- Código: `coleta/aut-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_aut.py`.
- Fontes baixadas: `data/coleta/aut-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-aut-1/`.
- Pacote: `data/coleta/aut-1/pacote/`; relatório: `docs/coleta/aut-1.md`.
- Refazer do zero: `python coleta/aut-1/baixar.py ...` (ver o docstring), `python coleta/aut-1/importar.py`, `python coleta/comum-europa/testar_carga.py aut-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

