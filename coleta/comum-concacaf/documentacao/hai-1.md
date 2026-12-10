# Campeonato Haitiano (`hai-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/hai-1/pacote/`, do código `coleta/hai-1/` e do relatório `docs/coleta/hai-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 70, de 1932/33 a 2025/26 Clôture; 29 sem jogos.
- **Jogos:** 4241 (4181 com placar); **gols:** 7494; **gols com autor:** 995 (13%); **cartões:** 0.
- **Clubes:** 53; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 70 edições; **tabelas publicadas guardadas para conferência:** 669 linhas.
- **No banco:** ainda não; **último commit do pacote:** 6032dd76.
- **Observação da competição:** Coupe Vincent (1932/33 a 1971, o campeonato nacional entre os campeões regionais) e Championnat National (1987/88 a 2025/26, com os torneios de cada ano como edições à parte), como a lista da RSSSF. Ficam fora o Championnat de Port-au-Prince (liga da capital), o Trophée des Champions e o Super Huit.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão do Haiti (hai-1), como a lista de campeões da RSSSF (tablesh/haitichamp.html, seção "Championnat
National"). Escopo decidido em 02/12/2026 (ok do Guilherme):

- Coupe Vincent (1932/33 a 1971): o campeonato nacional entre os campeões regionais, 18 títulos, como os campeonatos
  nacionais entre campeões de zona de El Salvador (1926-1946); quase só o campeão (a RSSSF não tem os jogos);
- Championnat National de 1987/88 a 2025/26: uma edição por título, com os torneios de cada ano como edições à parte
  ("2002 Ouverture", "2002 Clôture", "2005/06 Fermeture", "2005/06 Troisième phase" — o terceiro turno de 2005/06, que a
  RSSSF conta como título —, "2024 Spécial"); os torneios abandonados (2019 Clôture, 2020 Ouverture, 2020/21 Clôture) sem
  campeão; o Clôture 2020 (cancelado antes de começar) e os anos sem campeonato não têm edição;
- ficam fora o Championnat de Port-au-Prince (1912-1989, liga da capital: regional), o Trophée des Champions e o Super
  Huit (copas entre os campeões e os melhores do ano).

Fontes: as páginas de temporada da RSSSF (haitiAA.html, haitiAAAA.html); o trecho de cada torneio está em TORNEIOS
(página, título do começo, título do fim; sem fim: o fim padrão). As edições sem página ficam com o campeão e o vice.
```

**Edições:** 70, uma por título, como a seção "Championnat National" da lista de campeões da RSSSF (`haitichamp.html`). Escopo decidido em 02/12/2026: a Coupe Vincent (1932/33 a 1971, 18 títulos), o campeonato nacional entre os campeões regionais, como os campeonatos nacionais entre campeões de zona de El Salvador; e o Championnat National de 1987/88 a 2025/26, com os torneios de cada ano (Ouverture, Clôture ou Fermeture, o terceiro turno de 2005/06, o Championnat Spécial de 2024 e 2025) como edições à parte; os torneios abandonados (2019 Clôture, 2020 Ouverture, 2020/21 Clôture) sem campeão. Ficam fora o Championnat de Port-au-Prince (1912-1989, liga da capital), o Trophée des Champions e o Super Huit.

**Fontes:** RSSSF (`data/coleta/hai-1/rsssf/`); o trecho de cada torneio em `coleta/hai-1/edicoes.py` (TORNEIOS). A ESPN não cobre a liga do Haiti.

**Clubes:** nomes e identidades no começo de `coleta/hai-1/clubes_hai.py`. Homônimos com a cidade: Valencia de Léogâne, Ajax des Cayes (Juventus des Cayes, América des Cayes e Racing des Gonaïves são os nomes dos clubes).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 31.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2003 Ouverture, 2003 Clôture, 2005/06 Fermeture.
- **Edições sem tabela para conferir** (36): 1932/33, 1937, 1937/38, 1939, 1941, 1942, 1944, 1945, 1947, 1949, 1950, 1951/52, 1954, 1955/56, 1960, 1962, 1970, 1971, 1987/88, 1988/89, 1990, 1992/93, 1993/94, 1994/95, 1996, 1997, 1998, 1999, 2000, 2001, 2011 Ouverture, 2011 Clôture, 2012, 2019 Clôture, 2020 Ouverture, 2025/26 Clôture.
- **Edições com menos jogos que o esperado:** 2002 Ouverture (113 de 112), 2002 Clôture (122 de 120), 2003 Ouverture (125 de 122), 2004/05 Fermeture (122 de 120), 2005/06 Troisième phase (122 de 120), 2007 Ouverture (121 de 120), 2008 Ouverture (93 de 91), 2009 Ouverture (121 de 120), 2009 Clôture (122 de 120), 2010/11 Ouverture (121 de 120), 2013 (195 de 192), 2015 Ouverture (198 de 196), 2016 Clôture (160 de 159), 2017 Ouverture (132 de 130), 2017 Clôture (131 de 130), 2018 Ouverture (131 de 130), 2018 Clôture (135 de 131), 2020/21 Clôture (74 de 73).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 2 | 18 | 100% | 0% | 0% | 0% | 0% | 0% | 3% | 0.0 |
| 1990s | 8 | 36 | 72% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 17 | 1751 | 100% | 0% | 100% | 0% | 0% | 0% | 24% | 0.0 |
| 2010s | 18 | 1966 | 100% | 0% | 96% | 0% | 0% | 0% | 7% | 0.0 |
| 2020s | 7 | 470 | 100% | 0% | 87% | 0% | 0% | 0% | 1% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1932/33 a 1987/88: 0 clubes
- 1988/89: 9 clubes
- 1990: 2 clubes
- 1992/93: 14 clubes
- 1993/94: 2 clubes
- 1994/95 a 1996: 0 clubes
- 1997: 4 clubes
- 1998: 0 clubes
- 1999 a 2007 Fermeture: 16 clubes
- 2008 Ouverture a 2008 Fermeture: 14 clubes
- 2009 Ouverture a 2010/11 Clôture: 16 clubes
- 2011 Ouverture a 2011 Clôture: 15 clubes
- 2012 a 2013: 12 clubes
- 2014 Ouverture: 16 clubes
- 2014 Clôture: 11 clubes
- 2015 Ouverture a 2015 Clôture: 20 clubes
- 2016 Ouverture a 2016 Clôture: 18 clubes
- 2017 Ouverture a 2019 Clôture: 16 clubes
- 2020 Ouverture a 2020/21 Clôture: 18 clubes
- 2024 Spécial: 15 clubes
- 2025 Spécial: 13 clubes
- 2025/26 Ouverture: 14 clubes
- 2025/26 Clôture: 0 clubes

**Pontos por vitória:**

- 1932/33 a 1994/95: 2
- 1996 a 2025/26 Clôture: 3

**Nome oficial:**

- 1932/33 a 1971: Coupe Vincent <ano>
- 1987/88 a 2001: Championnat National <ano>
- 2002 Ouverture: Championnat National <ano> Ouverture
- 2002 Clôture: Championnat National <ano> Clôture
- 2003 Ouverture: Championnat National <ano> Ouverture
- 2003 Clôture: Championnat National <ano> Clôture
- 2004/05 Ouverture: Championnat National <ano> Ouverture
- 2004/05 Fermeture: Championnat National <ano> Fermeture
- 2005/06 Ouverture: Championnat National <ano> Ouverture
- 2005/06 Fermeture: Championnat National <ano> Fermeture
- 2005/06 Troisième phase: Championnat National <ano> Troisième phase
- 2007 Ouverture: Championnat National <ano> Ouverture
- 2007 Fermeture: Championnat National <ano> Fermeture
- 2008 Ouverture: Championnat National <ano> Ouverture
- 2008 Fermeture: Championnat National <ano> Fermeture
- 2009 Ouverture: Championnat National <ano> Ouverture
- 2009 Clôture: Championnat National <ano> Clôture
- 2010/11 Ouverture: Championnat National <ano> Ouverture
- 2010/11 Clôture: Championnat National <ano> Clôture
- 2011 Ouverture: Championnat National <ano> Ouverture
- 2011 Clôture: Championnat National <ano> Clôture
- 2012 a 2013: Championnat National <ano>
- 2014 Ouverture: Championnat National <ano> Ouverture
- 2014 Clôture: Championnat National <ano> Clôture
- 2015 Ouverture: Championnat National <ano> Ouverture
- 2015 Clôture: Championnat National <ano> Clôture
- 2016 Ouverture: Championnat National <ano> Ouverture
- 2016 Clôture: Championnat National <ano> Clôture
- 2017 Ouverture: Championnat National <ano> Ouverture
- 2017 Clôture: Championnat National <ano> Clôture
- 2018 Ouverture: Championnat National <ano> Ouverture
- 2018 Clôture: Championnat National <ano> Clôture
- 2019 Ouverture: Championnat National <ano> Ouverture
- 2019 Clôture: Championnat National <ano> Clôture
- 2020 Ouverture a 2020/21 Ouverture: Championnat National <ano> Ouverture
- 2020/21 Clôture: Championnat National <ano> Clôture
- 2024 Spécial a 2025 Spécial: Championnat National <ano> Spécial
- 2025/26 Ouverture: Championnat National <ano> Ouverture
- 2025/26 Clôture: Championnat National <ano> Clôture

**Formato** (fases na ordem, do edicoes.csv):

- 1932/33 a 1987/88: sem jogos (só a tabela final)
- 1988/89: jogos incompletos; pontos corridos + mata-mata
- 1990: jogos incompletos; mata-mata
- 1992/93: jogos incompletos; pontos corridos + mata-mata
- 1993/94: jogos incompletos; mata-mata
- 1994/95 a 1996: sem jogos (só a tabela final)
- 1997: jogos incompletos; mata-mata
- 1998 a 2001: sem jogos (só a tabela final)
- 2002 Ouverture a 2010/11 Clôture: pontos corridos
- 2011 Ouverture a 2012: sem jogos (só a tabela final)
- 2013 a 2014 Clôture: pontos corridos
- 2015 Ouverture a 2017 Ouverture: pontos corridos + mata-mata
- 2017 Clôture: pontos corridos + mata-mata + desempate + mata-mata
- 2018 Ouverture: pontos corridos + mata-mata
- 2018 Clôture: pontos corridos + mata-mata + desempate
- 2019 Ouverture: pontos corridos + mata-mata
- 2019 Clôture a 2020 Ouverture: pontos corridos
- 2020/21 Ouverture: pontos corridos + mata-mata
- 2020/21 Clôture: pontos corridos
- 2024 Spécial: pontos corridos + mata-mata
- 2025 Spécial: 4 grupos + pontos corridos + mata-mata
- 2025/26 Ouverture: pontos corridos + mata-mata
- 2025/26 Clôture: sem jogos (só a tabela final)

**Fases e grupos de cada edição com mais de uma fase:**

- 1988/89: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1992/93: Primeira fase (liga); Final (mata_mata, ida_volta)
- 1997: Quartas de final (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003 Ouverture: Primeira fase (liga); Fase final (liga)
- 2013: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2015 Ouverture: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2015 Clôture: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016 Ouverture: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016 Clôture: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017 Ouverture: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017 Clôture: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Desempate do título (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2018 Ouverture: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018 Clôture: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate do título (mata_mata, jogo_unico)
- 2019 Ouverture: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2020/21 Ouverture: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024 Spécial: Primeira fase (liga); Fase final (liga); Disputa do 3º lugar (liga); Final (mata_mata, jogo_unico)
- 2025 Spécial: Primeira fase (grupos, 4 grupos); Fase final (liga); Final (mata_mata, jogo_unico)
- 2025/26 Ouverture: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 40 edições
- lista de campeões da RSSSF: 27 edições
- calculada: 2 edições
- Wikipédia en e HaitiLibre: 1 edições

**Observações das edições:**

- 1932/33: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1937: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1937/38: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1939: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1941: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1942: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1944: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1945: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1947: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1949: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1950: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1951/52: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1954: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1955/56: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1960: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1962: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1970: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1971: Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão
- 1987/88: sem página da RSSSF: só o campeão e o vice da lista
- 1988/89: jogos incompletos: só os jogos que a página traz (fase final)
- 1990: jogos incompletos: só os jogos que a página traz (fase final)
- 1992/93: jogos incompletos: só os jogos que a página traz (fase final)
- 1993/94: jogos incompletos: só os jogos que a página traz (fase final)
- 1994/95: sem página da RSSSF: só o campeão e o vice da lista
- 1996: sem página da RSSSF: só o campeão e o vice da lista; divergência (D-42 A): a Wikipédia (en e fr) dá o título de 1996 ao Racing FC (Gonaïves), vencedor da final contra o Tempête; a nota [*2] da lista da RSSSF diz que isso parece incorreto
- 1997: jogos incompletos: só os jogos que a página traz (fase final)
- 1998: sem página da RSSSF: só o campeão e o vice da lista
- 1999: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2000: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2001: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2011 Ouverture: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2011 Clôture: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2012: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2019 Clôture: torneio abandonado, sem campeão; a classificação é a tabela do momento
- 2020 Ouverture: torneio abandonado, sem campeão; a classificação é a tabela do momento
- 2020/21 Clôture: torneio abandonado, sem campeão; a classificação é a tabela do momento
- 2025/26 Clôture: a RSSSF ainda não tem o torneio: campeão e vice por Wikipédia en (Ligue Haïtienne, Previous winners: 2025–26 C Violette AC) e HaitiLibre (11/05/2026: Violette campeão da série de encerramento contra o Baltimore)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Violette: 7
- FICA: 7
- Racing Club Haïtien: 6
- Victory: 6
- Tempête: 5
- AS Capoise: 4
- Aigle Noir: 4
- Don Bosco: 4
- Baltimore: 4
- Excelsior Club: 2
- Hatüey Bacardi Club: 2
- Roulado: 2
- AS Mirebalais: 2
- Racing des Gonaïves: 2
- Real Hope: 2
- Union des Sociétés Artibonitiennes: 1
- Etoile Haïtienne: 1
- Aigle Rouge: 1
- Cavaly: 1
- Valencia de Léogâne: 1
- América des Cayes: 1
- Arcahaie: 1
- Juventus des Cayes: 1
- Sem campeão: 2019 Clôture, 2020 Ouverture, 2020/21 Clôture

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1932/33 | Union des Sociétés Artibonitiennes | — |
| 1937 | Etoile Haïtienne | — |
| 1937/38 | AS Capoise | — |
| 1939 | Violette | — |
| 1941 | Racing Club Haïtien | — |
| 1942 | Excelsior Club | — |
| 1944 | Racing Club Haïtien | USS Saint-Marc |
| 1945 | Racing Club Haïtien | — |
| 1947 | Hatüey Bacardi Club | — |
| 1949 | Hatüey Bacardi Club | — |
| 1950 | Excelsior Club | — |
| 1951/52 | Violette | — |
| 1954 | Victory | — |
| 1955/56 | Victory | Don Bosco |
| 1960 | Aigle Noir | — |
| 1962 | Victory | — |
| 1970 | Victory | — |
| 1971 | Victory | — |
| 1987/88 | Aigle Rouge | Tempête |
| 1988/89 | FICA | Violette |
| 1990 | FICA | Racing Club Haïtien |
| 1992/93 | Tempête | Roulado |
| 1993/94 | FICA | AS Capoise |
| 1994/95 | Violette | — |
| 1996 | Aigle Noir | — |
| 1997 | AS Capoise | Don Bosco |
| 1998 | FICA | Racing des Gonaïves |
| 1999 | Violette | Carioca |
| 2000 | Racing Club Haïtien | Roulado |
| 2001 | FICA | Violette |
| 2002 Ouverture | Roulado | Aigle Noir |
| 2002 Clôture | Racing Club Haïtien | Aigle Noir |
| 2003 Ouverture | Don Bosco | Cavaly |
| 2003 Clôture | Roulado | Victory |
| 2004/05 Ouverture | AS Mirebalais | Racing Club Haïtien |
| 2004/05 Fermeture | Baltimore | Zénith |
| 2005/06 Ouverture | Baltimore | Racing des Gonaïves |
| 2005/06 Fermeture | Aigle Noir | Don Bosco |
| 2005/06 Troisième phase | Aigle Noir | AS Capoise |
| 2007 Ouverture | Baltimore | Cavaly |
| 2007 Fermeture | Cavaly | AS Capoise |
| 2008 Ouverture | Tempête | AS Mirebalais |
| 2008 Fermeture | Racing des Gonaïves | Baltimore |
| 2009 Ouverture | Tempête | Racing Club Haïtien |
| 2009 Clôture | Racing Club Haïtien | Cavaly |
| 2010/11 Ouverture | Tempête | América des Cayes |
| 2010/11 Clôture | Victory | América des Cayes |
| 2011 Ouverture | Baltimore | Victory |
| 2011 Clôture | Tempête | Victory |
| 2012 | Valencia de Léogâne | América des Cayes |
| 2013 | AS Mirebalais | Valencia de Léogâne |
| 2014 Ouverture | América des Cayes | Tempête |
| 2014 Clôture | Don Bosco | Tempête |
| 2015 Ouverture | Don Bosco | América des Cayes |
| 2015 Clôture | FICA | Baltimore |
| 2016 Ouverture | Racing des Gonaïves | FICA |
| 2016 Clôture | FICA | Real Hope |
| 2017 Ouverture | Real Hope | Racing des Gonaïves |
| 2017 Clôture | AS Capoise | Racing des Gonaïves |
| 2018 Ouverture | AS Capoise | AS Mirebalais |
| 2018 Clôture | Don Bosco | Arcahaie |
| 2019 Ouverture | Arcahaie | Real Hope |
| 2019 Clôture | — | — |
| 2020 Ouverture | — | — |
| 2020/21 Ouverture | Violette | Arcahaie |
| 2020/21 Clôture | — | — |
| 2024 Spécial | Real Hope | Ouanaminthe |
| 2025 Spécial | Juventus des Cayes | AS Capoise |
| 2025/26 Ouverture | Violette | Baltimore |
| 2025/26 Clôture | Violette | Baltimore |

**Rebaixados marcados na classificação:** 38 em 14 edições (só onde a tabela publicada marca a queda); quem mais caiu: Valencia de Léogâne (4), Eclair (3), AS Grand-Goâve (3), Dynamite (3), Roulado (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2008 Ouverture: Aigle Noir +1
- 2013: Victory -5
- 2013: América des Cayes -3
- 2015 Ouverture: Racing Club Haïtien -5
- 2015 Ouverture: AS Capoise -5
- 2015 Ouverture: FICA -5
- 2015 Ouverture: Valencia de Léogâne -5
- 2020/21 Ouverture: Racing des Gonaïves -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/hai-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Divergências entre fontes já explicadas (`EXPLICACOES`, 5)

- **2003 Ouverture:** a rodada 9 foi adiada e os jogos dela não estão na página (a tabela publicada os conta): Cavaly, AS Capoise, Violette e Valencia com um ou dois jogos a menos
- **2003 Clôture:** jogos adiados que a página não completa ("FICA ppd Baltimore"): Zénith, Cavaly, Baltimore e FICA com um jogo a menos ou um resultado diferente da tabela
- **2005/06 Fermeture:** a página avisa que os oito jogos dados como derrota 0-3 ao Dynamite valem com os gols descartados nos desempates: Don Bosco e Victory com um gol de diferença entre os jogos e a tabela
- **2013:** Victory SC "(Jacmel)" na página (Port-au-Prince nas de 2002 a 2010): sem fonte que confirme a mudança de cidade, fica o mesmo clube (Victory)
- **2014 Ouverture:** Victory SC "(Jacmel)" na página, excluído: o mesmo clube de Port-au-Prince (ver 2013)

### Identidade dos clubes

Regras em `coleta/hai-1/clubes_hai.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão do Haiti: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Racing Club Haïtien, Violette, Aigle Noir, FICA, Tempête, Baltimore, Don Bosco), com
  as grafias e siglas das páginas ("Racing CH", "Racing G", "ASCAR", "ASGG", "ASSL", "USR", "PNH");
- o mesmo clube: Association Sportive Capoise (Coupe Vincent) / AS Capoise; Victory Sportif Club / Victory SC / Victory FC
  (a página de 2013 diz Jacmel: tratado como o mesmo); US Frères / Frères; AS Saint-Louis du Nord / St-Louis; AS Petit-Goâve
  (2013) / Petit-Goâve FC;
- clubes diferentes: Racing Club Haïtien (Port-au-Prince) e Racing FC (Gonaïves); AS Capoise e JS Capoise (Cap-Haïtien);
  Aigle Noir (Port-au-Prince) e Aigle Rouge (Gonaïves);
- nome que já existe no banco ou em outro pacote: a cidade (conferido com o banco, os pacotes e o teste de carga).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (29) e com jogos incompletos (5):** a Coupe Vincent (só o campeão), os anos sem página e os que a página só tem as tabelas; até 1997 a página traz só parte dos jogos.
- **Edições sem jogos** (29): 1932/33, 1937, 1937/38, 1939, 1941, 1942, 1944, 1945, 1947, 1949, 1950, 1951/52, 1954, 1955/56, 1960, 1962, 1970, 1971, 1987/88, 1994/95, 1996, 1998, 1999, 2000, 2001, 2011 Ouverture, 2011 Clôture, 2012, 2025/26 Clôture.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coupe Vincent (1932/33-1971) só com o campeão (e o vice em 1944 e 1955/56): a RSSSF não tem os jogos.
- 1987/88 a 1997 só com o campeão ou com parte dos jogos (1992/93: só os do grupo do FICA); 1999 a 2001, 2011 e 2012 só com as tabelas. Fonte que resolveria: Le Nouvelliste da época ou a FHF.
- O Championnat de Port-au-Prince (1912-1989) fora do hai-1: liga da capital (regional), fase 4.
- A ESPN não cobre a liga do Haiti.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/hai-1.md`):

- HAI1-001 (media) C datas (ano errado) — 2005/06 Ouverture (56 jogos); 2005/06 Troisième phase (122); 2025/26 Ouverture (54, com datas em 2027): RSSSF haiti06, linhas 524-528: "Deuxième Phase (Third Phase) ... two seasons are compressed into one season of three phases ... 2007 championship to start in January"; haiti2026 (datas sem ano) | SUGESTÃO: lista revisao/
- HAI1-002 (media) C datas do mata-mata (herdadas) — 2015 Clôture; 2017 Ouverture; 2018 Clôture: RSSSF haiti2017, linhas 249-262: "Quarterfinals / First Legs [Jun 7]", "Semifinals / First Legs [Jun 14]" | SUGESTÃO: datas do título da perna; lista em revisao/CCC/datas_mata_mata_herdadas.csv; fonte: https://www.rsssf.
- HAI1-003 (alta) A edição faltando (a confirmar) — 2025/26 Clôture: Wikipédia en "Ligue Haïtienne", "Previous winners": "2025–26 C Violette AC" (Violette com 9 títulos, o último "2025–26 C"); a página da RSSSF guardada (haiti2026, atualizada em 17/02/2026) e a lista haitichamp não têm o 
- HAI1-004 (baixa) A campeão (fontes divergem) — decisão — 1996: RSSSF haitichamp, nota [*2]: "according to other sources Racing FC (Gonaïves) won the 1996 title by beating Tempête in the final but this appears incorrect"; Wikipédia en "Ligue Haïtienne" e fr "Championnat d'Haïti de fo
- HAI1-005 (baixa) E identidade (cidade) — 2013; 2014: RSSSF haiti2013 e haiti2014: "Victory SC (Jacmel)"; as páginas de 2008 a 2012 e a lista de campeões: "Victory SC (Port-au-Prince)". Pela regra do plano, mudança de cidade = outro clube | SUGESTÃO: confirmar (FHF, imprens

## 10. Arquivos e comandos

Código em `coleta/hai-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão do Haiti para data/coleta/hai-1/rsssf/: a lista de campeões (haitichamp.html) e as |
| `clubes_hai.py` | Identidade dos clubes da 1ª divisão do Haiti: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão do Haiti (hai-1), como a lista de campeões da RSSSF (tablesh/haitichamp.html, seção "Championnat |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão do Haiti, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão do Haiti e grava o pacote em data/coleta/hai-1/pacote/ e o relatório em docs/coleta/hai-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão do Haiti nas páginas da RSSSF (data/coleta/hai-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com a ESPN (o ogol entra em 2025 e 2026). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/hai-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-hai-1/`.
- Pacote: `data/coleta/hai-1/pacote/`; relatório: `docs/coleta/hai-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/hai-1/baixar_rsssf.py
python coleta/hai-1/importar.py
python coleta/hai-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py hai-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

