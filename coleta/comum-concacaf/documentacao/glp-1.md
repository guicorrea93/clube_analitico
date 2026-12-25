# Campeonato Guadalupense (`glp-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/glp-1/pacote/`, do código `coleta/glp-1/` e do relatório `docs/coleta/glp-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 88, de 1937 a 2025/26; 62 sem jogos.
- **Jogos:** 3991 (3975 com placar); **gols:** 9165; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 58; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 87 edições; **tabelas publicadas guardadas para conferência:** 392 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Campeonato de Guadalupe (Ligue Guadeloupéenne de Football) de 1937 a 2025/26: a Division d'Honneur e, de 2017/18 em diante, a Régional 1, uma edição por título da lista de campeões da RSSSF (86 títulos; 1945/46 e 1958/59 com o campeão desconhecido; 1938 não foi disputado). Até 1943 as ligas de Grande-Terre e de Basse-Terre e uma final; 1944/45 em dois grupos e uma final; de 1946/47 em diante, liga única, com grupos e playoff de 2020/21 a 2022/23. Pontuação de 4 pontos por vitória, 2 por empate e 1 por derrota de 1987/88 em diante (antes, as páginas só dão a de 1946/47, 2-1-0, e a de 1953/54, 3-2-1). 1996/97 foi a liga conjunta das Antilhas, com a Martinica: o campeão de Guadalupe é o Etoile, o clube de Guadalupe mais bem colocado (3º). Até 1998/99 quase só o campeão; de 1999/00 em diante os jogos das páginas da RSSSF (2019/20, 2020/21, 2024/25 e 2025/26 só com a tabela). A Ligue des Antilles, as copas e as divisões de baixo ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Guadalupe (glp-1), uma por título, como na lista de campeões da RSSSF (tablesg/guadchamp.html).
Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira, de 1937 a 2025/26, 86 títulos e 2 anos com o
campeão desconhecido (1945/46 e 1958/59), 88 edições:

- 1937 a 1943: os campeonatos antes e logo depois da fusão das ligas de Grande-Terre (1931) e de Basse-Terre (1933) na
  Fédération Sportive de Guadeloupe (1939); 1939 foi uma final (Racing Club bt AS Redoutable); 1941 foi o primeiro
  campeonato da ilha inteira (nota [*4] da lista);
- 1944/45: dois grupos e uma final ("Championship played by 12 teams (6 in 2 groups)"); 1945/46: só a lista (campeão
  desconhecido, o CS Moulien em 4º);
- 1946/47 a 2025/26: a liga única, Division d'Honneur e, de 2017/18 em diante, Régional 1 (4 pontos por vitória, 2 por
  empate e 1 por derrota nas páginas de 1987/88 em diante); 2020/21 a 2022/23 com grupos e playoff;
- 1996/97: a liga conjunta das Antilhas (6 clubes de Guadalupe e 6 da Martinica, tablesm/martinguad97.html); a lista dá
  como campeão o Etoile, o clube de Guadalupe mais bem colocado (3º; nota [*2]);
- 2019/20 e 2020/21: abandonados, com o campeão dado (AS Gosier);
- ficam de fora 1938 (não disputado), os campeões alternativos da Coupe D.O.M. (nota [*1]), a Ligue des Antilles de 2004 a
  2024, a Coupe de Guadeloupe, a Coupe de France (fase regional), as divisões de baixo (Promotion d'Honneur, Régional 2) e
  a 2ª divisão da liga conjunta de 1996/97.
```

**Edições:** 88, uma por título da lista de campeões da RSSSF (`guadchamp.html`: 86 títulos de 1937 a 2025/26) e 1945/46 e 1958/59, com o campeão desconhecido. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira, com as quatro eras (1937 a 1943, antes e logo depois da fusão das ligas de Grande-Terre e de Basse-Terre; 1944/45 e 1945/46, dois grupos e uma final; a liga única de 1946/47 em diante; e os casos especiais: 1996/97, a liga conjunta das Antilhas com a Martinica, com o Etoile, 3º, como campeão de Guadalupe; 2019/20 e 2020/21, abandonados com o título dado ao AS Gosier). Ficam de fora 1938 (não disputado), os campeões alternativos da Coupe D.O.M. (nota [*1] da lista), a Ligue des Antilles, a Coupe de Guadeloupe, a Coupe de France (fase regional), as divisões de baixo (Promotion d'Honneur, Régional 2) e a 2ª divisão da liga conjunta de 1996/97.

**Clubes:** nomes e identidades no começo de `coleta/glp-1/clubes_glp.py` (CS Moulien = CSM = CS Moule; Juventus de Sainte-Anne = ASG Juventus; Solidarité Scolaire e Red Star, de Pointe-à-Pitre a Baie-Mahault; SC Baie-Mahault = Sporting Club B/M; CA Marquisat = Club Amical Marquisat, outro clube que o Amical Club; os 6 da Martinica em 1996/97 com o país MTQ...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2003/04, 2006/07.
- **Edições sem tabela para conferir** (68): 1937, 1939, 1940, 1941, 1942, 1943, 1944/45, 1945/46, 1946/47, 1947/48, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 2000/01, 2002/03, 2019/20, 2020/21, 2021/22, 2024/25, 2025/26.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 6): 1944/45, 1953/54, 1996/97, 2000/01, 2002/03, 2021/22.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2004/05 (183 de 182), 2007/08 (183 de 182), 2011/12 (183 de 182).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 10 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 17 | 12% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 213 | 49% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1673 | 81% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1639 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 448 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1937 a 1943: 0 clubes
- 1944/45: 2 clubes
- 1945/46 a 1952/53: 0 clubes
- 1953/54: 8 clubes
- 1954/55 a 1995/96: 0 clubes
- 1996/97: 6 clubes
- 1997/98 a 1998/99: 0 clubes
- 1999/00 a 2001/02: 12 clubes
- 2002/03 a 2019/20: 14 clubes
- 2020/21: 18 clubes
- 2021/22: 20 clubes
- 2022/23: 18 clubes
- 2023/24: 15 clubes
- 2024/25: 13 clubes
- 2025/26: 14 clubes

**Pontos por vitória:**

- 1937 a 1945/46: 
- 1946/47: 2
- 1947/48 a 1952/53: 
- 1953/54: 3
- 1954/55 a 1986/87: 
- 1987/88 a 1988/89: 4
- 1989/90 a 1995/96: 
- 1996/97: 4
- 1997/98 a 1998/99: 
- 1999/00 a 2025/26: 4

**Nome oficial:**

- 1937 a 2025/26: Campeonato Guadalupense <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1937: só o campeão
- 1939: só o campeão e o vice
- 1940: só o campeão
- 1941: só o campeão e o vice
- 1942 a 1943: só o campeão
- 1944/45: jogos incompletos; mata-mata
- 1945/46 a 1951/52: só o campeão
- 1952/53: só o campeão e o vice
- 1953/54: jogos incompletos; pontos corridos
- 1954/55: só o campeão
- 1955/56 a 1956/57: só o campeão e o vice
- 1957/58 a 1965/66: só o campeão
- 1966/67: só o campeão e o vice
- 1967/68: só o campeão
- 1968/69 a 1975/76: sem jogos (só a tabela final)
- 1976/77: só o campeão
- 1977/78 a 1979/80: sem jogos (só a tabela final)
- 1980/81 a 1986/87: só o campeão
- 1987/88 a 1988/89: sem jogos (só a tabela final)
- 1989/90 a 1992/93: só o campeão
- 1993/94: só o campeão e o vice
- 1994/95 a 1995/96: só o campeão
- 1996/97: jogos incompletos; pontos corridos
- 1997/98 a 1998/99: só o campeão
- 1999/00: pontos corridos
- 2000/01: jogos incompletos; pontos corridos
- 2001/02: pontos corridos
- 2002/03: jogos incompletos; pontos corridos
- 2003/04 a 2018/19: pontos corridos
- 2019/20 a 2020/21: sem jogos (só a tabela final)
- 2021/22: jogos incompletos; desempate + mata-mata
- 2022/23: 2 grupos + pontos corridos
- 2023/24: pontos corridos
- 2024/25 a 2025/26: sem jogos (só a tabela final)

**Fases e grupos de cada edição com mais de uma fase:**

- 2021/22: Desempate do rebaixamento (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022/23: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 43 edições
- RSSSF: 43 edições

**Observações das edições:**

- 1937: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1939: só o campeão e o vice (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1940: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1941: só o campeão e o vice (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1942: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1943: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1944/45: jogos incompletos: a página tem só a final entre os vencedores dos dois grupos (CS Moulien 6-3 Racing Club)
- 1945/46: campeão desconhecido (lista da RSSSF: "unknown [CS Moulien finished 4th]"); o CS Moulien foi o 4º (lista da RSSSF)
- 1946/47: só o campeão: a página (guad47) tem só o 1º (CS Moulien, 14 jogos, 11 vitórias e 3 empates, 25 pontos) e o 5º (Juventus)
- 1947/48: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1948/49: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1949/50: só o campeão: a página (guad50) diz só o campeão
- 1950/51: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1951/52: só o campeão: a página (guad52) tem só os participantes e o campeão
- 1952/53: só o campeão: a página (guad53) tem só o 1º, o 2º, o 7º e o 8º da tabela final, sem números
- 1953/54: jogos incompletos: a página tem só os 14 jogos do campeão, o Arsenal, e o topo da tabela
- 1954/55: só o campeão: a página (guad55) diz só o campeão e que o Juventus foi o 3º
- 1955/56: só o campeão: a página (guad56) tem só os dois primeiros, sem números
- 1956/57: só o campeão: a página (guad57) tem só os dois primeiros, sem números
- 1957/58: só o campeão: a página (guad58) diz só o campeão
- 1958/59: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada; campeão desconhecido (lista da RSSSF: "unknown")
- 1959/60: só o campeão: a página (guad60) diz só o campeão
- 1960/61: só o campeão: a página (guad61) diz só o campeão
- 1961/62: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1962/63: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1963/64: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1964/65: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1965/66: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1966/67: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1967/68: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1968/69: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1969/70: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1970/71: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1971/72: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1972/73: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1973/74: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1974/75: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1975/76: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1976/77: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1977/78: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1978/79: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1979/80: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1980/81: só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos
- 1981/82: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1982/83: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1983/84: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1984/85: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1985/86: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1986/87: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1987/88: só a tabela: a página da RSSSF não tem os jogos
- 1988/89: só a tabela: a página da RSSSF não tem os jogos
- 1989/90: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1990/91: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1991/92: só o campeão: a página (guad92) tem só o topo de uma tabela antes da última rodada
- 1992/93: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1993/94: só o campeão e o vice (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1994/95: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1995/96: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1996/97: jogos incompletos: a página não tem as rodadas 1, 7 e 13 e seis jogos adiados da liga conjunta das Antilhas
- 1997/98: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 1998/99: só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada
- 2000/01: jogos incompletos: a página não tem parte dos jogos ("missing", "ppd" e "-")
- 2002/03: jogos incompletos: a página não tem parte dos jogos (adiados e cancelados na greve dos funcionários municipais); os "drw" (empate) e os "bt"/"lt" (vitória) entram sem placar
- 2019/20: só a tabela: a página da RSSSF não tem os jogos; jogos incompletos: a página tem só a tabela da parada ("Table at abandonment")
- 2020/21: só a tabela: a página da RSSSF não tem os jogos; jogos incompletos: a página tem só as tabelas dos dois grupos e as do playoff do título e do rebaixamento, na parada
- 2021/22: jogos incompletos: a página tem só as tabelas dos dois grupos e os jogos do playoff
- 2024/25: só a tabela: a página da RSSSF não tem os jogos; o US Cambrefort foi excluído ("excluded"; a página não dá os números) e fica fora da classificação
- 2025/26: só a tabela: a página da RSSSF não tem os jogos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- CS Moulien: 20
- Juventus (Guadalupe): 10
- Etoile de Morne-à-l'Eau: 9
- Racing Club (Guadalupe): 7
- Solidarité Scolaire: 6
- Cygne Noir: 4
- La Gauloise de Basse-Terre: 4
- Red Star (Guadalupe): 3
- CS Capesterrien: 3
- AS Gosier: 3
- AS Redoutable: 2
- Arsenal (Guadalupe): 2
- US Ansoise: 2
- JS Vieux-Habitants: 2
- USR: 2
- JS Capesterre: 1
- Zénith (Guadalupe): 1
- Phare du Canal: 1
- Evolucas: 1
- AJSS: 1
- Amical Club: 1
- Siroco: 1
- Sem campeão: 1945/46, 1958/59

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1937 | Racing Club (Guadalupe) | — |
| 1939 | Racing Club (Guadalupe) | AS Redoutable |
| 1940 | AS Redoutable | — |
| 1941 | Cygne Noir | AS Redoutable |
| 1942 | AS Redoutable | — |
| 1943 | Racing Club (Guadalupe) | — |
| 1944/45 | CS Moulien | Racing Club (Guadalupe) |
| 1945/46 | — | — |
| 1946/47 | CS Moulien | — |
| 1947/48 | CS Moulien | — |
| 1948/49 | CS Moulien | — |
| 1949/50 | Racing Club (Guadalupe) | — |
| 1950/51 | CS Moulien | — |
| 1951/52 | Red Star (Guadalupe) | — |
| 1952/53 | CS Moulien | AS Redoutable |
| 1953/54 | Arsenal (Guadalupe) | — |
| 1954/55 | CS Moulien | — |
| 1955/56 | CS Moulien | Juventus (Guadalupe) |
| 1956/57 | CS Capesterrien | Juventus (Guadalupe) |
| 1957/58 | Juventus (Guadalupe) | — |
| 1958/59 | — | — |
| 1959/60 | La Gauloise de Basse-Terre | — |
| 1960/61 | Juventus (Guadalupe) | — |
| 1961/62 | CS Capesterrien | — |
| 1962/63 | Cygne Noir | — |
| 1963/64 | CS Capesterrien | — |
| 1964/65 | CS Moulien | — |
| 1965/66 | Red Star (Guadalupe) | — |
| 1966/67 | Juventus (Guadalupe) | Etoile de Morne-à-l'Eau |
| 1967/68 | Racing Club (Guadalupe) | — |
| 1968/69 | Juventus (Guadalupe) | US Baie-Mahault |
| 1969/70 | Red Star (Guadalupe) | Etoile de Morne-à-l'Eau |
| 1970/71 | La Gauloise de Basse-Terre | US Baie-Mahault |
| 1971/72 | Cygne Noir | US Baie-Mahault |
| 1972/73 | Juventus (Guadalupe) | US Baie-Mahault |
| 1973/74 | Juventus (Guadalupe) | Etoile de Morne-à-l'Eau |
| 1974/75 | Juventus (Guadalupe) | Etoile de Morne-à-l'Eau |
| 1975/76 | Juventus (Guadalupe) | US Baie-Mahault |
| 1976/77 | La Gauloise de Basse-Terre | — |
| 1977/78 | La Gauloise de Basse-Terre | Etoile de Morne-à-l'Eau |
| 1978/79 | Juventus (Guadalupe) | Etoile de Morne-à-l'Eau |
| 1979/80 | Etoile de Morne-à-l'Eau | CS Moulien |
| 1980/81 | Etoile de Morne-à-l'Eau | — |
| 1981/82 | Etoile de Morne-à-l'Eau | — |
| 1982/83 | Cygne Noir | — |
| 1983/84 | JS Capesterre | — |
| 1984/85 | CS Moulien | — |
| 1985/86 | US Ansoise | — |
| 1986/87 | US Ansoise | — |
| 1987/88 | Solidarité Scolaire | Etoile de Morne-à-l'Eau |
| 1988/89 | Zénith (Guadalupe) | La Gauloise de Basse-Terre |
| 1989/90 | Solidarité Scolaire | — |
| 1990/91 | Solidarité Scolaire | — |
| 1991/92 | Solidarité Scolaire | — |
| 1992/93 | Solidarité Scolaire | — |
| 1993/94 | CS Moulien | Arsenal (Guadalupe) |
| 1994/95 | Arsenal (Guadalupe) | — |
| 1995/96 | Etoile de Morne-à-l'Eau | — |
| 1996/97 | Etoile de Morne-à-l'Eau | Red Star (Guadalupe) |
| 1997/98 | Etoile de Morne-à-l'Eau | — |
| 1998/99 | Racing Club (Guadalupe) | — |
| 1999/00 | Juventus (Guadalupe) | Racing Club (Guadalupe) |
| 2000/01 | Etoile de Morne-à-l'Eau | Arsenal (Guadalupe) |
| 2001/02 | Etoile de Morne-à-l'Eau | AS Gosier |
| 2002/03 | Phare du Canal | Etoile de Morne-à-l'Eau |
| 2003/04 | Racing Club (Guadalupe) | AS Gosier |
| 2004/05 | AS Gosier | Evolucas |
| 2005/06 | JS Vieux-Habitants | Etoile de Morne-à-l'Eau |
| 2006/07 | Etoile de Morne-à-l'Eau | CS Moulien |
| 2007/08 | Evolucas | Etoile de Morne-à-l'Eau |
| 2008/09 | CS Moulien | Etoile de Morne-à-l'Eau |
| 2009/10 | JS Vieux-Habitants | CS Moulien |
| 2010/11 | CS Moulien | JS Vieux-Habitants |
| 2011/12 | AJSS | Etoile de Morne-à-l'Eau |
| 2012/13 | CS Moulien | Etoile de Morne-à-l'Eau |
| 2013/14 | CS Moulien | USR |
| 2014/15 | CS Moulien | La Gauloise de Basse-Terre |
| 2015/16 | USR | CS Moulien |
| 2016/17 | USR | La Gauloise de Basse-Terre |
| 2017/18 | CS Moulien | US Baie-Mahault |
| 2018/19 | Amical Club | CS Moulien |
| 2019/20 | AS Gosier | Jeunesse Evolution |
| 2020/21 | AS Gosier | Jeunesse Evolution |
| 2021/22 | Solidarité Scolaire | La Gauloise de Basse-Terre |
| 2022/23 | CS Moulien | La Gauloise de Basse-Terre |
| 2023/24 | CS Moulien | Siroco |
| 2024/25 | CS Moulien | AS Gosier |
| 2025/26 | Siroco | CS Moulien |

**Rebaixados marcados na classificação:** 80 em 27 edições (só onde a tabela publicada marca a queda); quem mais caiu: Juventus (Guadalupe) (5), Red Star (Guadalupe) (5), Racing Club (Guadalupe) (5), CS Capesterrien (4), AS Gosier (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: Intrépide (Guadalupe) -1
- 2001/02: Arsenal (Guadalupe) -1
- 2001/02: Racing Club (Guadalupe) -1
- 2001/02: Frégate -2
- 2001/02: Phare du Canal -6
- 2001/02: Juventus (Guadalupe) -1
- 2003/04: Phare du Canal -2
- 2003/04: Fumerolles -1
- 2003/04: JS Capesterre -4
- 2006/07: Juventus (Guadalupe) -2
- 2007/08: AS Gosier -1
- 2008/09: Amical Club -2
- 2008/09: Racing Club (Guadalupe) -1
- 2010/11: Evolucas -1
- 2011/12: USR -1
- 2012/13: Etoile de Morne-à-l'Eau -1
- 2012/13: Siroco -2
- 2012/13: Stade Lamentinois -1
- 2013/14: USR -1
- 2014/15: Etoile de Morne-à-l'Eau -1
- 2014/15: Red Star (Guadalupe) -1
- 2015/16: Solidarité Scolaire -1
- 2016/17: La Gauloise de Basse-Terre -1
- 2016/17: Siroco -1
- 2016/17: Juventus (Guadalupe) -1
- 2016/17: AO Gourbeyrienne -1
- 2016/17: Red Star (Guadalupe) -1
- 2018/19: Etoile de Morne-à-l'Eau -1
- 2021/22: Juventus (Guadalupe) -1
- 2021/22: USR -1
- 2021/22: Racing Club (Guadalupe) -2
- 2022/23: Red Star (Guadalupe) -1
- 2023/24: SC Baie-Mahault -1
- 2023/24: Jeunesse Evolution -1
- 2023/24: Phare du Canal -4
- 2023/24: Solidarité Scolaire -1
- 2024/25: Etoile de Morne-à-l'Eau -1
- 2025/26: SC Baie-Mahault -1
- 2025/26: Arsenal (Guadalupe) -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/glp-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 6)

- **guad88 · 12:** «[4-2-1 point system]» → «Final Table: [4-2-1 point system]»: a tabela final sem título
- **guad89 · 12:** «[4-2-1 point system]» → «Final Table: [4-2-1 point system]»: a tabela final sem título
- **guad00 · 171:** «[played later]» → «[date unknown; played later]»: jogo jogado depois, sem data na página
- **guad07 · 95:** «[inferred; played later?]» → «[date unknown; inferred; played later?]»: jogo jogado depois ("played later?"), sem data na página
- **frant2022 · 168:** «Semifinals» → «Relegation Playoff Semifinals»: as semifinais do playoff do rebaixamento
- **frant2022 · 180:** «Final [Jun 28]» → «Relegation Playoff Final [Jun 28]»: a final do playoff do rebaixamento

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **1953/54 · guad54:43:** [vale o placar de campo, gm = 0, gv = 1] abandonado com 0-1 (invasão de campo), e o placar valeu ("result apparently stood"; a página conta assim a campanha do Arsenal)
- **2002/03 · guad03:223:** [descartado] linha repetida da rodada 18 ("Phare 2-1 Arsenal" duas vezes; a rodada tem os 14 clubes sem ela)
- **2005/06 · guad06:244:** [vale o placar de campo, placar oficial 0-3] o 0-3 da página é o placar deduzido da tabela ("inferred; awarded?"); o jornal deu 1-0 para o Phare ("reported 1-0"): fica o 0-3, que a tabela conta

### Divergências entre fontes já explicadas (`EXPLICACOES`, 65)

- **1937:** os campeonatos de 1937 a 1943 são de antes e de logo depois da fusão das ligas de Grande-Terre (1931) e de Basse-Terre (1933) na Fédération Sportive de Guadeloupe (1939); a RSSSF tem só o campeão; 1938 não foi disputado ("not played") e fica fora
- **1939:** uma final: Racing Club bt AS Redoutable (a lista, sem o placar)
- **1941:** a nota [*4] da lista: vice o AS Redoutable; 9 participantes, entre eles o CS Moulien; organizado pelo Comité d'Education Physique e o primeiro campeonato da ilha inteira
- **1944/45:** 12 clubes em dois grupos de 6; a página tem só a final entre os vencedores dos grupos (CS Moulien 6-3 Racing Club): a classificação são os dois finalistas
- **1945/46:** campeão desconhecido (lista: "unknown"); a lista diz que o CS Moulien foi o 4º, que fica na classificação com essa posição
- **1946/47:** a 1ª temporada em grupo único (antes, as ligas de Grande-Terre e de Basse-Terre) e a 1ª do Juventus na 1ª divisão; a página tem só o 1º (CS Moulien: 14 jogos, 11 vitórias, 3 empates, 25 pontos, o que dá 2 pontos por vitória) e o 5º (Juventus), que ficam na classificação com essas posições
- **1951/52:** a página tem só os 9 participantes (Arsenal, C.S.C, CSM, Cygne Noir, Gauloise, Juventus, Racing, Redoubtable e Red-Star) e o campeão; os outros ficam fora da classificação, que não tem a ordem deles
- **1952/53:** a tabela final da página tem só o 1º, o 2º, o 7º e o 8º, sem números; o Juventus (7º) perdeu a repescagem com o Arsenal (6-3, da Promotion d'Honneur, fora) e caiu, com o Jeunesse de Trois-Rivières (8º)
- **1953/54:** a página tem só os 14 jogos do campeão, o Arsenal (e dois de outros clubes: CSM 2-1 Racing Club e CSC 2-1 CSM), e o topo da tabela; 3 pontos por vitória, 2 por empate e 1 por derrota (a linha do Arsenal: 14 jogos, 9-2-3, 34 pontos)
- **1953/54:** dois jogos do Arsenal foram abandonados por invasão de campo: Gauloise x Arsenal (2-1), jogado de novo (Gauloise 2-1), e Red Star x Arsenal (0-1), em que o placar valeu (a página supõe que não foi jogado de novo); o CS Moulien foi o 8º e último, depois de vários W.O., e não caiu (a 1ª divisão passou a 10 clubes)
- **1954/55:** a página diz só o campeão e que o Juventus, que subiu em 1954, foi o 3º
- **1957/58:** o 1º título do Juventus ("first ever title")
- **1958/59:** campeão desconhecido (lista: "unknown"); a página de 1959/60 diz que o Juventus, campeão de 1957/58, foi o último em 1958/59 e caiu (sem a posição em número: a edição fica sem classificação)
- **1962/63:** o Cygne Noir foi campeão invicto (lista: "unbeaten")
- **1965/66:** a nota [*5] da lista: o US Baie-Mahaultienne (o US Baie-Mahault) foi o 4º
- **1966/67:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1967/68:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; a página dá o 3º (Etoile), sem o 2º
- **1968/69:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1969/70:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; o Juventus caiu como campeão (sem a posição: fica fora da classificação)
- **1970/71:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; o Juventus foi campeão da Promotion d'Honneur e subiu
- **1971/72:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1972/73:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1973/74:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1974/75:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1975/76:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1976/77:** só o campeão: a página do Etoile (guadetoile) não tem 1976/77
- **1977/78:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1978/79:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- **1979/80:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; a página dá só um jogo, o da última rodada (Etoile 4-0 AS Gosier), que fica fora
- **1980/81:** só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; o Juventus caiu (sem a posição: fica fora da classificação)
- **1987/88:** só a tabela final, com os jogos e os pontos ("[4-2-1 point system]"); os empatados vêm na página sem o número da posição e levam o de quem está empatado com eles; AZ 83, Indomptable e o Sporting (o mesmo nome do SC Baie-Mahault, sem fonte que os ligue) só aparecem aqui
- **1988/89:** só a tabela final, com os jogos e os pontos ("[4-2-1 point system]"); os empatados vêm na página sem o número da posição e levam o de quem está empatado com eles
- **1989/90:** a nota [*1] da lista diz que, pela Coupe D.O.M., o campeão teria sido outro (o Etoile), mas que não se sabe se o torneio teve sempre os campeões: fica o campeão da lista
- **1991/92:** a página tem só o topo de uma tabela com uma rodada a jogar (o Solidarité Scolaire seis pontos à frente do Olympic Morne-à-l'Eau, "only one game left"): fica só o campeão
- **1991/92:** a nota [*1] da lista diz que, pela Coupe D.O.M., o campeão teria sido outro (o Etoile), mas que não se sabe se o torneio teve sempre os campeões: fica o campeão da lista
- **1993/94:** a nota [*3] da lista dá o vice, o Arsenal
- **1995/96:** a nota [*1] da lista diz que, pela Coupe D.O.M., o campeão teria sido outro (o Red Star), mas que não se sabe se o torneio teve sempre os campeões: fica o campeão da lista
- **1996/97:** a liga conjunta das Antilhas ("combined first level of Guadeloupe and Martinique"; tablesm/martinguad97): 6 clubes de Guadalupe e 6 da Martinica; o campeão foi o Club Franciscain (Martinica), e a lista dá como campeão de Guadalupe o Etoile, o clube de Guadalupe mais bem colocado (3º; nota [*2])
- **1996/97:** a classificação são os 6 clubes de Guadalupe na ordem da tabela conjunta (a posição nela vai na observação); os 6 da Martinica (Club Franciscain, Aiglon du Lamentin, Rapid Club Lorrain, RC Rivière-Pilote, US Robert e CS Vauclinois) ficam só nos jogos, como adversários (país MTQ); o vice é o Red Star, 2º clube de Guadalupe (4º na tabela conjunta; D-218 b A)
- **1996/97:** jogos: só os 83 com pelo menos um clube de Guadalupe (60 contra clubes da Martinica e 23 entre dois de Guadalupe); os 24 entre dois clubes da Martinica ficam só no campeonato da Martinica (mtq-1), que tem a liga inteira (D-218 a B)
- **1996/97:** a página não tem as rodadas 1, 7 e 13, e seis jogos adiados ficam sem placar; a tabela só dá os pontos (o Club Franciscain com 72 em 22 jogos, o que só fecha com 4 por vitória); a 2ª divisão de Guadalupe (o grupo 1 da 2ª divisão das Antilhas, campeão o Phare) fica de fora
- **1999/00:** o Racing Club e o Juventus terminaram empatados com 69 pontos, o Racing com saldo melhor; o campeão é o Juventus ("Champions: ASG Juventus", e a lista), e a página não diz o desempate
- **1999/00:** dois jogos da rodada 6 não têm placar ("-") e a tabela também não os conta (21 jogos para o Phare, o CS Moulien, o Solidarité Scolaire e o US Baie-Mahault); a nota da página: a France Football dá uma tabela com um empate a menos para cada clube
- **2000/01:** a página não tem parte das rodadas ("missing") e vários jogos adiados ("ppd") ou sem placar ("-"): a classificação é a tabela final da página (22 jogos por clube), que não dá para conferir; a nota dela: "1 more loss than win; odd number of draws"
- **2000/01:** "US Rosienne" é o USR (Union Sportive Rosienne) e "US Gosier" é o AS Gosier (presumido: o mesmo clube das outras temporadas)
- **2001/02:** os pontos da tabela têm descontos: Arsenal "presumably 1 point deducted", Racing Club, Frégate (a página marca [-1], mas os números dão 2 a menos) e Juventus [-1], Phare "6 points deducted?"; o AS Dragon entrou no lugar do US Rosienne ("replacing US Rosienne?")
- **2002/03:** a greve dos funcionários municipais cancelou parte da rodada 16 e de outras; a tabela final tem 24 jogos por clube (23 para o Red Star e o Evolucas) e só o saldo de gols (o saldo vai na observação); a classificação é essa tabela, sem conferência
- **2002/03:** a nota da página: "total goal difference +2; apparently various matches were awarded, in particular involving Evolucas, and the 3 points deduction for Jeunesse Evolution was revoked"
- **2003/04:** a tabela dá ao Etoile um gol a mais (38 a 23; os jogos dão 37 a 23): os gols pró da tabela somam 460 e os contra 459, o erro é da tabela
- **2003/04:** seis jogos dados fora de campo (o JS Capesterre e o Phare, com jogadores irregulares), vários deles deduzidos pela RSSSF da tabela ("inferred")
- **2005/06:** Phare x CSM: o 0-3 da página é o placar deduzido da tabela ("inferred; awarded?"), e o jornal deu 1-0 para o Phare ("reported 1-0"): fica o 0-3, que a tabela conta
- **2006/07:** a tabela dá ao CS Moulien dois gols pró a mais e ao Phare dois gols contra a mais (CSM 43-14 e Phare 18-35; os jogos dão 41-14 e 18-33), com as mesmas vitórias, empates e derrotas: a diferença está num jogo entre os dois (provavelmente o CSM 3-0 Phare de 7 de março; o outro, Phare 3-0 CSM, é deduzido pela RSSSF, "inferred"); a página não diz qual
- **2006/07:** AJSS x Gauloise foi abandonado com 3-0 e o placar valeu ("result apparently stood")
- **2007/08:** Gauloise 2-0 Red Star foi anulado e jogado de novo em 13 de abril (Gauloise 1-0)
- **2010/11:** a página dá 18 de março a dois jogos do CS Moulien e do AS Dragon (CSM 0-1 AS Dragon, da rodada 18, e Juventus 0-1 CSM e AS Dragon 1-0 Gauloise, da 19): fica como na página
- **2011/12:** Stade Lamentinois 0-1 Etoile foi anulado e jogado de novo em 14 de março (0-2, deduzido pela RSSSF, "inferred")
- **2019/20:** campeonato abandonado (pandemia de covid-19), com o título dado ao AS Gosier (a lista): a classificação é a tabela da parada ("Table at abandonment"); a página não tem os jogos
- **2020/21:** dois grupos de 9 e, depois, o playoff do título (os 4 primeiros de cada grupo) e o do rebaixamento (os outros 10), abandonados; o título foi dado ao AS Gosier (a lista): a classificação é a tabela do playoff do título na parada e, depois, a do rebaixamento (a página numera de 1 a 18); a página não tem os jogos; o CERFA foi admitido ("[N]")
- **2021/22:** dois grupos de 10; os dois primeiros de cada grupo jogaram o playoff do título (semifinais, disputa do 3º lugar e final: Solidarité Scolaire 1-1 La Gauloise, 5-4 nos pênaltis) e o 8º e o 9º, o do rebaixamento (o USR e o CA Marquisat caíram nas semifinais e o Amical Club na final; o Arsenal e o Racing Club, 10ºs, caíram direto); a página não tem os jogos dos grupos
- **2021/22:** a classificação vai pela fase alcançada (campeão, vice, o vencedor da disputa do 3º lugar), depois pela ordem das tabelas dos grupos; a disputa do 3º lugar e a final foram no mesmo dia (29 de junho)
- **2022/23:** dois grupos de 9; os 4 primeiros de cada grupo jogaram o playoff do título e os outros o "Playdown", contra os do outro grupo, com os pontos da 1ª fase; o CERFA é isento de rebaixamento
- **2022/23:** Solidarité Scolaire x USBM foi abandonado com 1-1 e jogado de novo (4-0); Red Star x Siroco e Siroco x CSC não foram jogados ("n/p")
- **2023/24:** a tabela final numera os clubes fora da ordem das linhas (o 5º, Etoile, com 78 pontos, vem antes do 4º, SC Baie-Mahault, com 75 e 1 ponto a menos; o 8º, Phare, com 68 e 4 a menos, vem antes do 6º e do 7º): vale o número da página; o CERFA é isento de rebaixamento
- **2024/25:** só a tabela final; o US Cambrefort foi excluído ("excluded", sem números) e fica fora da classificação; o CERFA é isento de rebaixamento
- **2025/26:** só a tabela final; o CERFA é isento de rebaixamento

### Identidade dos clubes

Regras em `coleta/glp-1/clubes_glp.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Guadalupe: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesg/guadchamp.html, em data/coleta/glp-1/rsssf/: o nome e a cidade de cada campeão) e as tabelas das páginas de 1999/00
em diante, que trazem a cidade ("Etoile (Morne-à-l'Eau)", "CSM (Moule)"):
- CS Moulien (Le Moule) = CSM = CS Moule = Moule = Le Moule; é outro clube que o AS Le Moule (2024/25; "AS Moulienne" no
  ogol, com os 26 jogos dele em 2024/25: revisão de 24/12, GLP1-006), o Dynamo (Le Moule) e o AS Nénuphars (Le Moule);
- Juventus (Guadalupe) = ASG Juventus = Juventus de Sainte-Anne; é outro clube que o Juventa (Abymes) e o Intrépide
  (Sainte-Anne);
- Etoile de Morne-à-l'Eau = Etoile = "Etoile Morne" e "Etoile Mome" (2000/01, erro de digitação); é outro que o Zénith e o
  Olympic Morne-à-l'Eau, da mesma cidade, e o Etoile du Carmel (Basse-Terre);
- Solidarité Scolaire = Solidarite Sc. = Scolaire: de Pointe-à-Pitre na lista e até 1999/00, de Baie-Mahault de 2005/06
  em diante (o mesmo clube, que mudou de cidade; fica a cidade de agora);
- Red Star (Guadalupe) = Red-Star: de Pointe-à-Pitre na lista e em 1999/00, 2000/01, 2015/16 e 2016/17, de Baie-Mahault nas
  outras páginas (o mesmo clube; fica Baie-Mahault, a das páginas mais recentes);
- em Baie-Mahault: USBM = US Baie-Mahault = US Baie-Mahaultienne (nota [*5] da lista); SC Baie-Mahault = Sporting Club B/M
  (2020/21 a 2022/23: "SC Baie-Mahault" nas tabelas e "Sporting Club B/M" nos jogos do mesmo ano, o mesmo clube);
- JS Capesterre (Capesterre-de-Marie-Galante, campeão de 1983/84) = JSC; é outro que o CS Capesterrien (Capesterre-Belle-
  Eau) = CSC;
- Amical Club (Grand-Bourg de Marie-Galante) = Amical; é outro que o CA Marquisat (Capesterre-Belle-Eau) = Club Amical
  Marquisat = C.A. Marquisat = CAM;
- Olympic Marie-Galante (Olympic MG) e Olympic Morne-à-l'Eau (Olympic MAL, Olympique) são clubes diferentes;
- Phare du Canal (Petit-Canal) = Phare = "Phare du Cana", "Phare de Canal"; Siroco (Abymes) = Sirocco = "Siroco (Gosier)"
  (2000/01, presumido o mesmo); AS Redoutable = Redoutable = Redoubtable; JS Vieux-Habitants = JSVH; USR (Sainte-Rose) = US
  Ste.-Rose = US Rosienne (2000/01: "Union Sportive Rosienne", presumido o mesmo) = "USR Sainte-Rose" (ogol, 2017/18 a
  2021/22; GLP1-006); US Ansoise (Anse-Bertrand; a lista
  escreve "Anse-Betrand") = Ansoise; AS Gosier = Gosier = "US Gosier" (2000/01, presumido o mesmo); AS Dragon (Guadalupe,
  Gosier) = Dragon; Evolucas (Lamentin; Petit-Bourg de 2009/10 em diante) = "Evoculas" (erro de digitação); Jeunesse
  Evolution (Abymes) = Evolution = Jeunesse (2002/03); AO Gourbeyrienne = Gourbeyrienne; USC Bananier = USCB; Stade
  Lamentinois = Stade Lamentinoise; Frégate (Deshaies) = La Frégate; AJSS (Les Saintes) = A.J.S.S.; Arsenal (Guadalupe,
  Petit-Bourg) = Arsenal Club = "Arsenal (Grand-Bois)" (1999/00) = "Asenal" (1996/97, erro de digitação); Racing Club
  (Guadalupe, Basse-Terre) = Racing = "Rcaing Club" (1999/00, erro de digitação); La Gauloise de Basse-Terre = Gauloise;
- separados por falta de fonte que os ligue: AJCS (Terre-de-Haut, 2000/01) e o AJSS (Les Saintes); o "Sporting" de 1987/88
  e o SC Baie-Mahault;
- homônimo de clube do banco leva o país: Racing Club, Red Star, Arsenal, Juventus, Zénith e AS Dragon (Guadalupe); o Etoile
  e La Gauloise levam a cidade, como o nome oficial ("Etoile de Morne-à-l'Eau", "La Gauloise de Basse-Terre"), porque a
  Martinica também tem um Etoile e um La Gauloise (Trinité);
- 1996/97 (liga conjunta das Antilhas): os 6 clubes da Martinica entram como adversários, país MTQ, com o nome da página
  (Club Franciscain, Aiglon du Lamentin, Rapid Club Lorrain, RC Rivière-Pilote, US Robert e CS Vauclinois, com os nomes da mtq-1; "Lorrain", "Pilote", "Robert" e "Vauclinois"
  na 2ª metade da página); o agente da mtq-1 acerta os nomes entre as duas ligas.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
- homônimo com o país: Intrépide (Guadalupe), de Sainte-Anne (o Intrépide da Martinica, de Fort-de-France, é outro clube).
```

## 8. O que não deu para coletar

- **Edições sem jogos (62) e com parte dos jogos (6):** 54 anos só com o campeão (e o vice, quando a lista dá), 21 deles com algumas posições que as páginas dão sem tabela (`guadetoile.html` de 1966/67 a 1980/81, as páginas dos anos 1940 e 1950 e as notas da lista); 1945/46 e 1958/59 com o campeão desconhecido; 6 só com a tabela final (1987/88 e 1988/89, só com jogos e pontos; 2019/20 e 2020/21, as tabelas da parada; 2024/25 e 2025/26); 1944/45 (só a final), 1953/54 (só os jogos do Arsenal), 1996/97, 2000/01, 2002/03 e 2021/22 (só as tabelas dos grupos e o playoff) com parte dos jogos. Das 20 edições com todos os jogos, 18 fecham com as tabelas da página; 2003/04 e 2006/07 têm diferenças de gols da própria tabela, explicadas abaixo.
- **Edições sem jogos** (62): 1937, 1939, 1940, 1941, 1942, 1943, 1945/46, 1946/47, 1947/48, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997/98, 1998/99, 2019/20, 2020/21, 2024/25, 2025/26.
- **Décadas com menos da metade dos gols com autor:** 1940s, 1950s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1940s, 1950s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 56 edições ficam só com o campeão (e o vice, quando a lista ou a página dá). 21 delas têm algumas posições que as páginas dão sem tabela: a página do Etoile de 1966/67 a 1980/81, os anos 1940 e 1950 e as notas da lista. 1945/46 e 1958/59 ficam com o campeão desconhecido. 6 edições têm só a tabela final: 1987/88 e 1988/89, só com jogos e pontos; 2019/20 e 2020/21, a tabela da parada; 2024/25 e 2025/26. Fonte que resolveria: a Ligue Guadeloupéenne de Football (liguefoot-guadeloupe.fff.fr) ou os jornais da época (France-Antilles). O ogol do cache tem 156 jogos de 2024/25 e 181 de 2025/26, sem ordem de importar.
- Têm só parte dos jogos: 1944/45 (só a final), 1953/54 (só os jogos do Arsenal), 1996/97 (só os 83 jogos com clube de Guadalupe, D-218; faltam as rodadas 1, 7 e 13 da liga conjunta), 2000/01, 2002/03 (greve; a tabela só tem o saldo de gols; os 3 "drw" entram como empate sem placar conhecido) e 2021/22 (só as tabelas dos grupos e o playoff). Não há autores dos gols, hora, estádio nem cartões. Não há artilheiros: as listas das páginas de 2002/03, 2003/04 e 2005/06 são uma fonte só (D-75).
- Identidades presumidas ou separadas por falta de fonte (clubes_glp.py): US Rosienne = USR; US Gosier = AS Gosier; Siroco (Gosier, 2000/01) = Siroco (Abymes); Arsenal (Grand-Bois, 1999/00) = Arsenal (Petit-Bourg). O AJCS (Terre-de-Haut) fica separado do AJSS (Les Saintes), e o Sporting de 1987/88 do SC Baie-Mahault. Em 1996/97, os 6 clubes da Martinica entram com país MTQ e o nome da página; os 12 clubes de 1996/97 têm o mesmo nome, país e cidade na glp-1 e na mtq-1, e os 83 jogos são iguais aos da mtq-1. O vice é o Red Star, "2º clube de Guadalupe; 4º na tabela conjunta das Antilhas" (D-218).
- Ficam fora 1938 (não disputado), os campeões alternativos da Coupe D.O.M. (nota [*1]: Etoile em 1990 e 1992, Red Star em 1996), a Ligue des Antilles, as copas, as divisões de baixo e a 2ª divisão da liga conjunta de 1996/97. A ESPN não cobre a liga. O ogol tem a liga: 81 temporadas baixadas para os escudos (data/cache/ogol-glp-1/; o endereço /edicao/division-d-honneur-2026-27/223631 às vezes devolve a lista geral: conferir o título), 26 clubes com nome no ogol; o "USR Sainte-Rose" do ogol é o USR e o "AS Moulienne" é o AS Le Moule (outro clube que o CS Moulien), pelas regras de clubes_glp.py (GLP1-006); o CS Moulien tem 2 ids no ogol, 265390 e 265391.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/glp-1.md`):

- GLP1-001 (alta) B rebaixados (a mais) — 2012/13: RSSSF frant2013, Guadalupe: "3.Gauloise (Basse-Terre) 26 12 9 5 40-29 71" sem "Relegated"; caem só Stade Lamentinois, Evolucas e Phare. O "Relegated" lido é o de "13.Gauloise (Trinité) 26 4 6 16 29-53 44 Relegated", da P
- GLP1-002 (media) D artilheiros (D-75) — 2002/03; 2003/04; 2005/06: D-75: artilheiro só com duas fontes que se conferem. A Wikipédia fr só tem páginas de temporada de 2008/09 em diante (e sem artilheiro); a en não tem; o ogol não tem esses anos. Nenhuma 2ª fonte achada | SUGESTÃO: tirar 
- GLP1-003 (media) B 1996/97 (liga conjunta das Antilhas) — 1996/97: RSSSF guadchamp nota [*2]: "Etoile (Morne-á-l'Eau) finished highest (3rd) of the Guadeloupe clubs in the combined league with Martinique" (só o campeão; a lista não dá vice); martinguad97: a tabela conjunta "1.Club Franc
- GLP1-004 (baixa) C observação (nota de várias linhas no jogo errado) — 2001/02; 2010/11: RSSSF guad02 (rodada 1 e rodada 22) e frant2011 (30/04/2011): a nota entre colchetes do jogo de cima continua na linha de baixo, recuada na coluna da direita ("Gosier awd Frégate [awarded 3-0; originally reported 0-0: / 
- GLP1-005 (baixa) C datas (intervalo, decisão de 23/12) — 1999/00 a 2023/24 (cerca de 58 linhas de data): Decisão do Guilherme de 23/12 (docs/coleta/pedidos-concacaf.md, "Pendências da revisão", item 1): nas 41 ligas, o jogo fica sem data e com "data entre dd/mm/aaaa e dd/mm/aaaa (a página dá só o intervalo)" na observação. 
- GLP1-006 (baixa) E nomes do ogol / clube excluído — 2015/16 a 2024/25: O ogol tem o "USR Sainte-Rose" nos calendários de 2017/18, 2018/19 e 2021/22 (o campeão de 2015/16 e 2016/17 na página do ogol) e o "AS Moulienne" com 26 jogos em 2024/25: são o USR (Sainte-Rose; Wikipédia fr "Unité sain
- GLP1-007 (baixa) A textos da competição e das edições — 1945/46; 1987/88 em diante; 1996/97: RSSSF guad45: "Championship played by 12 teams (6 in 2 groups)" só em 1944/45; guad47: "first season played in single group (before there were separate leagues for Grande-Terre and Basse-Terre)"; não há página de 1945/46

## 10. Arquivos e comandos

Código em `coleta/glp-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Guadalupe para data/coleta/glp-1/rsssf/: a lista de campeões |
| `clubes_glp.py` | Identidade dos clubes da 1ª divisão de Guadalupe: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Guadalupe (glp-1), uma por título, como na lista de campeões da RSSSF (tablesg/guadchamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Guadalupe, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Guadalupe e grava o pacote em data/coleta/glp-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Guadalupe nas páginas da RSSSF (data/coleta/glp-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Guadalupe não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/glp-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-glp-1/`.
- Pacote: `data/coleta/glp-1/pacote/`; relatório: `docs/coleta/glp-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/glp-1/baixar_rsssf.py
python coleta/glp-1/importar.py
python coleta/glp-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py glp-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

