# Campeonato Albanês (`alb-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/alb-1/pacote/` e do importador `coleta/alb-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/alb-1.md`.

## 1. O que temos

- **Edições:** 87, de 1930 a 2025/26.
- **Jogos:** 13820; **gols:** 33206; **gols com autor:** 3909 (12%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 47; **artilheiros:** 13 temporadas com artilheiro (13 linhas, com empates).
- **Classificação final:** 87 temporadas; **rodada a rodada:** 30 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2218 linhas, de 173 tabelas.
- **Observação da competição:** A 1ª divisão da Albânia desde 1930: o Kampionati Kombëtar (a Kategoria Superiore desde 2003/04). Os 87 títulos oficiais da RSSSF, sem os torneios da ocupação italiana (1939, 1940 e 1942) e sem a 1948/49 anulada; de 1930 a 1993/94 os jogos só têm o placar.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-albanesa"): base dos jogos desde 1997/98, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-alb-1/`; a 2026/27, para saber quem caiu em 2025/26;
- Wikipédia (en): a matriz de resultados de todas as temporadas (base dos jogos de 1930 a 1996/97; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas, os bônus de 1989/90 e 1995/96) e as fichas das decisões;
- RSSSF (tablesa, uma página por temporada): as tabelas (a conferência), a matriz de 1930 a 1949 e de 2011/12 (o 3º placar e o mando), as rodadas com a data desde 1994/95 (de 1994/95 a 1996/97, a rodada e a data dos jogos da matriz; depois, voto na conferência), os autores dos gols de 1999/00 a 2008/09, as decisões depois da tabela (finais, desempates, Final Four), o artilheiro (as 13 temporadas cuja página o traz) e a lista de campeões (albachamp.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. De 1930 a 1949, o par com os dois jogos trocados de casa na matriz da Wikipédia (os mesmos resultados) fica com o mando da matriz da RSSSF, a fonte que a Wikipédia cita. Quando os jogos da matriz não fecham com as tabelas publicadas (e as duas tabelas concordam), a classificação final fica com os números publicados, com a observação na linha. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: desistência, dissolução, exclusão e troca administrativa não são queda em campo). Pontos: 2 por vitória até 1995/96 (com os bônus de 1989/90 e 1995/96), 3 desde 1996/97. As decisões depois da tabela entre clubes da 1ª divisão ficam na fase "Desempate" (título, queda, vaga europeia), "Final" (os campeões dos grupos) ou nas fases do Final Four, fora dos números da liga.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 90 tabelas, confronto direto em 13, número de vitórias em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 142 tabelas fecham com os jogos e 65 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1936, 1947, 1950, 1951, 1955, 1956, 1958, 1963/64, 1965/66, 1966/67, 1968, 1969/70, 1971/72, 1975/76, 1976/77, 1977/78, 1979/80, 1980/81, 1981/82, 1984/85, 1985/86, 1986/87, 1991/92.
- Temporadas com alguma tabela divergente: 1930, 1931, 1936, 1945, 1946, 1947, 1950, 1951, 1952, 1955, 1956, 1958, 1963/64, 1965/66, 1966/67, 1968, 1969/70, 1971/72, 1973/74, 1975/76, 1976/77, 1977/78, 1979/80, 1980/81, 1981/82, 1984/85, 1985/86, 1986/87, 1987/88, 1991/92, 2012/13.
- Temporadas com número de jogos diferente do turno e returno completo: 1966/67 (132 de 129), 1980/81 (181 de 182).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 281 | 2% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 352 | 1% | 0% | 0% | 0% | 0% | 0% | 0% | 1% | 0.0 |
| 1950s | 1125 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1207 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1732 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1905 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 2404 | 41% | 0% | 61% | 0% | 0% | 0% | 0% | 3% | 0.0 |
| 2000s | 1880 | 100% | 14% | 100% | 0% | 0% | 0% | 0% | 80% | 0.0 |
| 2010s | 1840 | 100% | 92% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1094 | 100% | 100% | 99% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1930: 6 clubes
- 1931: 7 clubes
- 1932 a 1933: 5 clubes
- 1934: 7 clubes
- 1936: 8 clubes
- 1937: 10 clubes
- 1945 a 1946: 12 clubes
- 1947: 9 clubes
- 1948: 14 clubes
- 1949: 9 clubes
- 1950: 12 clubes
- 1951: 14 clubes
- 1952: 20 clubes
- 1953: 10 clubes
- 1954: 12 clubes
- 1955: 16 clubes
- 1956: 9 clubes
- 1957 a 1959: 8 clubes
- 1960 a 1961: 10 clubes
- 1962/63 a 1966/67: 12 clubes
- 1968 a 1974/75: 14 clubes
- 1975/76 a 1977/78: 12 clubes
- 1978/79 a 1987/88: 14 clubes
- 1988/89 a 1989/90: 12 clubes
- 1990/91: 14 clubes
- 1991/92 a 1992/93: 16 clubes
- 1993/94: 14 clubes
- 1994/95: 16 clubes
- 1995/96 a 1997/98: 18 clubes
- 1998/99: 16 clubes
- 1999/00 a 2002/03: 14 clubes
- 2003/04 a 2005/06: 10 clubes
- 2006/07 a 2010/11: 12 clubes
- 2011/12 a 2012/13: 14 clubes
- 2013/14: 12 clubes
- 2014/15 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1930 a 1995/96: 2
- 1996/97 a 2025/26: 3

**Nome oficial:**

- 1930 a 2002/03: Kampionati Kombëtar
- 2003/04 a 2025/26: Kategoria Superiore

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1930: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1931: Primeira fase (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1937: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1945: Primeira fase (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1946: Primeira fase (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1948: Primeira fase (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1952: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1957: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1961: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1965/66: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1976/77: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1977/78: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1987/88: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1988/89: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1996/97: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo intermediário (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1999/00: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2002/03: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2005/06: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2023/24: Liga (liga, pontos_corridos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024/25: Liga (liga, pontos_corridos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 75 temporadas
- jogo único; empate, jogo extra: 19 temporadas
- pontos, confronto direto, saldo de gols: 13 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 9 temporadas
- pontos, número de vitórias, saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1986/87: punições: Flamurtari -3 pontos; Dinamo City -3 pontos; Tirana -3 pontos; Apolonia -6 pontos
- 1989/90: punições: Partizani Tirana -2 pontos; Apolonia -1 pontos; Besëlidhja Lezhë -3 pontos; um ponto a mais pela vitória por 3 gols ou mais e um a menos pela derrota por 3 ou mais (RSSSF, alba90.html; em ajuste_pontos)
- 1991/92: punições: Flamurtari -6 pontos; Apolonia -2 pontos
- 1995/96: um ponto a mais pela vitória fora de casa (RSSSF, alba96.html; em ajuste_pontos)
- 1996/97: punições: Flamurtari -4 pontos
- 2009/10: punições: Kastrioti -3 pontos
- 2010/11: punições: Flamurtari -3 pontos; Elbasani -3 pontos
- 2011/12: punições: Laçi -6 pontos; Pogradeci -3 pontos; Dinamo City -3 pontos
- 2013/14: punições: Flamurtari -3 pontos; Besa Kavajë -3 pontos
- 2014/15: punições: Vllaznia -3 pontos
- 2015/16: punições: Flamurtari -3 pontos
- 2016/17: punições: Flamurtari -6 pontos
- 2025/26: pontos da fase regular divididos ao meio (arredondados para baixo) no início do grupo dos 4 primeiros (a classificação dos 4 traz os pontos oficiais do grupo; a diferença fica em ajuste_pontos)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Tirana: 26
- Dinamo City: 18
- Partizani Tirana: 17
- Vllaznia: 9
- Skënderbeu: 8
- Egnatia: 3
- Elbasani: 2
- Teuta: 2
- Flamurtari: 1
- Kukësi: 1

**Rebaixamentos:** 146 no total; quem mais caiu: Luftëtari (12), Lushnja (11), Skënderbeu (11), Besëlidhja Lezhë (10), Apolonia (10).

**Punições em pontos:**

- 1986/87: Flamurtari -3
- 1986/87: Dinamo City -3
- 1986/87: Tirana -3
- 1986/87: Apolonia -6
- 1989/90: Partizani Tirana -2
- 1989/90: Apolonia -1
- 1989/90: Besëlidhja Lezhë -3
- 1991/92: Flamurtari -6
- 1991/92: Apolonia -2
- 1996/97: Flamurtari -4
- 2009/10: Kastrioti -3
- 2010/11: Flamurtari -3
- 2010/11: Elbasani -3
- 2011/12: Laçi -6
- 2011/12: Pogradeci -3
- 2011/12: Dinamo City -3
- 2013/14: Flamurtari -3
- 2013/14: Besa Kavajë -3
- 2014/15: Vllaznia -3
- 2015/16: Flamurtari -3
- 2016/17: Flamurtari -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/alb-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1931 · Flamurtari:** não houve 2ª divisão em 1931 (RSSSF, alba31.html: "Second Level: Not contested"); ficou fora da liga de 1932 sem queda em campo (o motivo não está nas fontes)
- **1931 · Tomori:** não houve 2ª divisão em 1931 (RSSSF, alba31.html: "Second Level: Not contested"); ficou fora da liga de 1932 sem queda em campo (o motivo não está nas fontes)
- **1932 · Elbasani:** a 2ª divisão de 1932 foi um torneio de demonstração (RSSSF, alba32.html: "played as a demonstration tournament"); ficou fora da liga de 1933 sem queda em campo (o motivo não está nas fontes)
- **1937 · Besëlidhja Lezhë:** o campeonato parou depois de 1937 (a ocupação italiana; os torneios de 1939 a 1942 não são oficiais) e só voltou em 1945, sem este clube (RSSSF, alba37.html: "Second Level: Not contested"; alba45.html)
- **1937 · Pogradeci:** o campeonato parou depois de 1937 (a ocupação italiana; os torneios de 1939 a 1942 não são oficiais) e só voltou em 1945, sem este clube (RSSSF, alba37.html: "Second Level: Not contested"; alba45.html)
- **1945 · Liria Korçë:** dissolvido depois da temporada (RSSSF, alba45.html: "Liria (Korçë) and Ylli (Shkodër) were disbanded after the season")
- **1945 · Ylli Shkodër:** dissolvido depois da temporada (RSSSF, alba45.html: "Liria (Korçë) and Ylli (Shkodër) were disbanded after the season")
- **1946 · Besa Kavajë:** desistiu depois da temporada (RSSSF, alba46.html: "Besa and Apolonia withdrew after the season")
- **1946 · Apolonia:** desistiu depois da temporada (RSSSF, alba46.html: "Besa and Apolonia withdrew after the season")
- **1946 · Erzeni:** desistiu depois da temporada (RSSSF, alba46.html: "Erzeni and Spartaku withdrew after the season")
- **1946 · Naftëtari:** desistiu depois da temporada (RSSSF, alba46.html: "Erzeni and Spartaku withdrew after the season")
- **1948 · Flamurtari:** a Vlora jogou a liga de 1949 e foi excluída depois de duas rodadas (Wikipédia, 1949: "Vlora were withdraw from the league after two rounds"; RSSSF, alba49a.html: "Vlora excluded")
- **1950 · Besëlidhja Lezhë:** desistiu depois da temporada (RSSSF, alba50.html: "Lezha withdrew after the season"; a Wikipédia marca a descida, "demoted to the lower league for unknown reasons")
- **1952 · Dinamo Vlora:** substituída pela Dinamo Durrës na temporada seguinte (RSSSF, alba52.html: "Dinamo Vlorë were replaced by Dinamo Durrës for next season"): troca administrativa, não queda em campo
- **1955 · Dinamo Durrës:** dissolvida depois da temporada (RSSSF, alba55.html: "Dinamo Shkodër and Dinamo Durrës were dissolved after the season")
- **1955 · Dinamo Shkodra:** dissolvida depois da temporada (RSSSF, alba55.html: "Dinamo Shkodër and Dinamo Durrës were dissolved after the season")
- **1955 · Luftëtari i Sh.B.O. "Enver Hoxha":** desistiu depois da temporada (RSSSF, alba55.html: "Luftëtari Tiranë and Tekstilisti Yzberish withdrew after the season")
- **1955 · Tekstilisti Stalin:** desistiu depois da temporada (RSSSF, alba55.html: "Luftëtari Tiranë and Tekstilisti Yzberish withdrew after the season")
- **2013/14 · Bylis:** excluído da liga depois do incidente violento no jogo contra o Laçi, na 24ª rodada (nota da tabela da Wikipédia: "Bylis was excluded from the league and relegated"; os jogos que faltavam foram dados aos adversários): exclusão, não queda em campo (D-18)
- **2018/19 · Kamza:** excluído da liga depois da agressão de dirigentes e torcedores (RSSSF, alba2019.html: "Kamza excluded from the league"; os jogos que faltavam foram dados aos adversários): exclusão, não queda em campo (D-18)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1961:** a RSSSF (alba61.html) marca o Vllaznia e o Tomori como rebaixados, mas a liga seguinte (1962/63, depois de um ano sem campeonato) passou a 12 clubes e os dois a jogaram: pela regra do projeto (rebaixado = quem não está na seguinte), não caíram

## 8. O que não deu para coletar

- **Datas de 1930 a 1993/94:** nenhuma fonte tem a data jogo a jogo (a RSSSF só dá o período da temporada e as datas das finais e desempates; o ogol está vazio antes de 1997/98). Esses jogos ficam só com o placar da matriz.
- **Rodadas de 1930 a 1993/94:** não há.
- **Placares de 1950 a 1993/94:** só a matriz da Wikipédia, sem uma 2ª fonte jogo a jogo; onde ela não fecha com as tabelas publicadas, a classificação final fica com os números publicados.
- **Autores dos gols:** só de 1999/00 a 2008/09 (as rodadas da RSSSF) e nas fichas da Wikipédia das decisões.
- **Cartões:** a ESPN e o football-data não têm a liga.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas e sem rodadas de 1930 a 1993/94: nenhuma fonte tem a data jogo a jogo. A RSSSF só dá o período da temporada e as datas das finais e dos desempates, e o ogol está vazio antes de 1997/98. Em 1995/96 só há a rodada (a RSSSF não dá os dias); em 1996/97, a data só aparece em 32 jogos.
- Placares de 1950 a 1993/94: a única fonte jogo a jogo é a matriz da Wikipédia. Em 21 temporadas ela não fecha com as tabelas publicadas (a da Wikipédia e a da RSSSF, que concordam entre si) em alguns clubes, quase sempre por um gol ou um resultado. Nesses casos a classificação fica com os números publicados: 53 linhas, com a observação.
- Autores dos gols só de 1999/00 a 2008/09 (as rodadas da RSSSF) e nas fichas da Wikipédia das finais de 1945, 1946 e 1948. Sem cartões: a ESPN ("alb.1" responde 400) e o football-data não têm a liga.
- 1950: a Wikipédia só tem a tabela final, acumulada (16 jogos). A RSSSF tem a da 1ª fase e as dos dois grupos finais, por isso a tabela dela não é conferida nesse ano.
- Artilheiro só nas 13 temporadas cuja página da RSSSF o traz.
- Fora do escopo (decisão do Guilherme, 23/12/2026): os torneios da ocupação italiana (1939, 1940 e 1942), a 1948/49 anulada (alba49.html), as barragens com a 2ª divisão e 2026/27.
- A hora do ogol vem no horário de Brasília e passa para a hora local em hora_ogol (fuso.hora_local). A que cai depois da meia-noite local é a hora desconhecida, e o jogo fica sem hora, com aviso na temporada. Os 4 jogos de 2023/24 com essa hora ficam no dia seguinte, o da RSSSF e do transfermarkt (CORRIGE_OGOL, 25/12/2026). Os 2 de 2008/09 ficam com a data do ogol, que é também a da RSSSF.
- Intervalo de datas (D-228 e D-245, 26/12/2026): 143 jogos de 1996/97 a 1998/99 estão sob intervalo nas rodadas da RSSSF ("Round 2 [Sep 20,21]"). 96 ficam com o dia do ogol dentro do intervalo, com "(...; dia do ogol)": os 72 de 1997/98, que até 25/12 (PE-58) ficavam sem data, e 24 de 1998/99. 23 ficam sem data: os 8 de 1996/97, sem outra fonte, e 15 de 1998/99 em que o ogol põe a rodada toda num dia fora do intervalo. Os outros 24 de 1998/99 ficam com o dia do ogol fora do intervalo, quase sempre 1 dia antes, porque ele dá dias diferentes na rodada; a observação diz.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 1997/98, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto; a rodada de 1998/99 (que o ogol dá como "C") vem da RSSSF. Antes de 1997/98, a base é a matriz da Wikipédia. De 1994/95 a 1996/97 ela ganha a rodada e a data das rodadas da RSSSF (casar_rsssf). De 1930 a 1949, a matriz da RSSSF é o 3º placar e define o mando (mando_matriz_rsssf): 110 jogos em 55 pares em que a Wikipédia, que cita a RSSSF, põe os dois jogos do par trocados de casa. Pontos: 2 até 1995/96, com o bônus por goleada em 1989/90 e por vitória fora em 1995/96 (bonus_jogo); 3 desde 1996/97.
- Fases: grupos e final em 1931, 1945, 1946 e 1948; 1ª fase e grupos finais acumulados em 1950, 1976/77, 1987/88 e 1988/89; grupo final do zero em 1952; três grupos em sede única em 1996/97; Final Four em 2023/24 e 2024/25; grupo dos 4 em 2025/26, com a metade dos pontos arredondada para baixo. Decisões entre clubes da 1ª divisão (desempates e ordem_decisoes): título em 1930 (os dois W.O.), 1957, 1961, 1965/66 e 1999/00; queda em 1937, 1977/78, 2002/03 e 2005/06; Intertoto em 1999/00.
- ogol corrigido: 2 placares de 2009/10 (Kastrioti 1-2 Skënderbeu e o W.O. de Vllaznia x Skënderbeu); 3 mandos (Vllaznia 1-1 Lushnja em 2008/09 e 2 jogos de Skënderbeu x Vllaznia em 2016/17); e 1 jogo trocado em 1999/00 (Bylis 2-1 Dinamo City no lugar de um Elbasani 0-0 Flamurtari repetido). Derrota para os dois: 1965/66 (Labinoti x Traktori) e 1966/67 (17 Nëntori x Partizani). Não caíram (D-18): SK Vlora e Muzaka em 1931 e Elbasani em 1932 (sem 2ª divisão em campo); Bardhyli e Dragoi em 1937 (a guerra); Liria e Ylli em 1945 (dissolvidos); Besa, Apolonia, Erzeni e Spartaku Kuçova em 1946 (desistiram); Vlora em 1948 (jogou a de 1949 e foi excluída); Lezha em 1950 (desistiu); Dinamo Vlora em 1952 (substituída); Dinamo Durrës, Dinamo Shkodra, Luftëtari Tiranë e Tekstilisti em 1955; Bylis em 2013/14 e Kamza em 2018/19 (excluídos).
- Identidade 1 (23/12/2026): 47 clubes pelos links da Wikipédia (_redirecionamentos.json). Os nomes do regime comunista e os de 1949, que são só a cidade, ficam com o clube do artigo e com o nome da época (epoca:). Uma exceção aprovada: a Dinamo Durrës fica separada do Teuta. Ficam à parte os links vermelhos (Dinamo Shkodra, Dinamo Vlora, Spartaku Korçë, Spartaku Shkodër), os nomes sem link de 1945 (Liria Korçë, Ylli Shkodër) e o AF Elbasani, que tem artigo próprio.
- Parecer de 26/12/2026. Item 4: 7 W.O. da matriz ("Match awarded.": 6 de 1966/67 e o Albpetrol x Tirana de 1996/97) com "awd". D-247: os eliminados na 1ª fase de 1931, 1948 e 1952 (grupos de tamanhos diferentes) pelos pontos por jogo. A trava "pontos fora de ordem" acusa 13 casos de 1936 a 1952: a Wikipédia e a RSSSF divergem na ordem, ou a matriz não fecha. Sem 3ª fonte, fica a ordem da Wikipédia (AVISO, decisão pendente).

## 10. Arquivos

- Código: `coleta/alb-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_alb.py`.
- Fontes baixadas: `data/coleta/alb-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-alb-1/`.
- Pacote: `data/coleta/alb-1/pacote/`; relatório: `docs/coleta/alb-1.md`.
- Refazer do zero: `python coleta/alb-1/baixar.py ...` (ver o docstring), `python coleta/alb-1/importar.py`, `python coleta/comum-europa/testar_carga.py alb-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

