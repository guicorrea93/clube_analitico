# Campeonato Mauriciano (`mri-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/mri-1/pacote/`, do código `coleta/mri-1/` e do relatório `docs/coleta/mri-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 82, de 1935 a 2025/26; 55 sem jogos.
- **Jogos:** 2767 (2729 com placar); **gols:** 8058; **gols com autor:** 1360 (17%); **cartões:** 0.
- **Clubes:** 51; **artilheiros:** 10 edições com artilheiro (13 linhas, com empates).
- **Classificação final:** 82 edições; **tabelas publicadas guardadas para conferência:** 372 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato de Maurício (First Division, Super League, Premier League, Barclays League) de 1935 a 2025/26, como a lista de campeões da RSSSF: 82 edições, 80 com campeão (81 títulos, 1957 dividido) e 2019/20 e 2020/21 sem campeão (Covid-19). A era colonial entra; os anos sem competição (inclusive 1970), 2000 e 2021/22 ficam de fora. De 1935 a 1996/97 quase só o campeão ou a tabela final.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato de Maurício (mri-1): de 1935 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional (First Division, Super League, Premier League, Barclays
League) desde 1935, como a lista da RSSSF (tablesm/maurichamp.html, "Number of Titles (81 of which 1 shared)") e as
Wikipédias en, fr e pt, que dão os mesmos campeões ano a ano: 82 edições, 80 com campeão (81 títulos: 1957 dividido) e
2019/20 e 2020/21 sem campeão.
Decisões do Guilherme (24/12, opção A em todas):
- a era colonial entra (desde 1935: é a mesma liga, e a RSSSF e as Wikipédias contam esses títulos);
- 1957 entra com o título dividido entre o FC Dodo e os Faucons;
- 1970 ("no competition (other source: FC Dodo)") fica de fora, como os outros anos sem competição (1940, 1941, 1943,
  1952, 1956, 1960 e 1969);
- os rótulos são os da lista: "2001" (a temporada de nov/2000 a set/2001) e "2024" (fev a jun/2024);
- 2019/20 e 2020/21 (abandonadas pela Covid-19 e anuladas) entram sem campeão, com os jogos e a tabela da interrupção;
- 2000 (marcada e nunca jogada) e 2021/22 ("not held") ficam de fora; a 2026/27 (em andamento) também;
- identidade dos clubes na reorganização de 2000 pela RSSSF (ver clubes_mri.py);
- as seleções de base que jogaram a liga (o Maurice Espoir, sub-21, de 1993/94 a 2003/04; o CTNFB sub-19 em 2010)
  entram como clubes;
- 2007/08: os jogos do Olympique de Moka (desistiu em 31/01/2008) ficam anulados, fora da tabela;
- a RSSSF é a base dos jogos em todas as edições; o ogol (Campeonato das Maurícias) confere data e placar onde tem.
Ficam de fora as copas, a 2ª divisão, o campeonato de Rodrigues, as ligas regionais e os play-offs de acesso entre
clubes da 1ª e da 2ª divisão (1997/98, 2004/05, 2005/06 e 2014/15), como na moz-1.

Temporadas: ano civil de 1935 a 1976; duas metades de 1976/77 a 1998/99; 2001, 2002 e 2003 (ano civil; a 2001 vai de
novembro de 2000 a setembro de 2001); duas metades de 2003/04 a 2008/09; 2010 e 2011 (ano civil); duas metades de
2011/12 a 2022/23; 2024 (ano civil); 2024/25 e 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (mauri83 ... mauri99, mauri01 ... mauri09, mauri2010 ...
mauri2026). De 1935 a 1981/82 não há página: só o campeão da lista. trechos: [(página, linha inicial, linha final)];
linha inicial 0: logo depois do título da 1ª divisão ("Premier League 2016/17", "Barclays League 2010"); linha final
None: as copas ou outra competição (FIM_PADRAO / ler_rsssf.FIM_SEMPRE). O ogol tem os jogos de 2016/17 em diante (menos
a 2019/20): 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 82, de 1935 a 2025/26, como a lista de campeões da RSSSF (`maurichamp.html`, "Number of Titles (81 of which 1 shared)") e as Wikipédias en, fr e pt, que dão os mesmos campeões: 80 com campeão (81 títulos: 1957 dividido entre o FC Dodo e os Faucons) e 2019/20 e 2020/21 sem campeão (abandonadas pela Covid-19 e anuladas). Temporadas: ano civil de 1935 a 1976; duas metades de 1976/77 a 1998/99; 2001 (nov/2000 a set/2001), 2002 e 2003; duas metades de 2003/04 a 2008/09; 2010 e 2011; duas metades de 2011/12 a 2022/23; 2024; 2024/25 e 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1982/83 a 1996/97 só a tabela final ou o campeão, a 1ª fase de 1997/98 pela metade, a temporada inteira de 1998/99 em diante, menos 2011 e 2011/12, só com a tabela); ogol (Campeonato das Maurícias: os jogos de 2016/17 a 2025/26, sem a 2019/20, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, a de artilheiros do mesmo artigo e as tabelas dos artigos de temporada en e fr, 3ª fonte).

**Clubes:** o nome da lista de campeões da RSSSF ou o mais usado pelas páginas recentes; os que mudaram de nome são um só pela lista (Cadets Club = Hindu Cadets, Scouts Club = Muslim Scouts Club); os clubes refeitos na reorganização de 2000 ficam separados dos de antes. Regras em `coleta/mri-1/clubes_mri.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993/94). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (5; motivo no relatório, na edição): 2001, 2002, 2003, 2005/06, 2006/07.
- **Edições sem tabela para conferir** (58): 1935, 1936, 1937, 1938, 1939, 1942, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1953, 1954, 1955, 1957, 1958, 1959, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1971, 1972, 1973, 1974, 1975, 1976, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 2011, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 107 | 59% | 0% | 99% | 0% | 0% | 0% | 1% | 0.0 |
| 2000s | 9 | 1060 | 100% | 0% | 100% | 0% | 0% | 0% | 30% | 0.0 |
| 2010s | 11 | 1170 | 100% | 0% | 100% | 0% | 0% | 0% | 13% | 0.0 |
| 2020s | 5 | 429 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1935 a 1981/82:  clubes
- 1982/83: 8 clubes
- 1983/84 a 1987/88:  clubes
- 1988/89: 10 clubes
- 1989/90:  clubes
- 1990/91: 10 clubes
- 1991/92:  clubes
- 1992/93: 11 clubes
- 1993/94:  clubes
- 1994/95: 8 clubes
- 1995/96: 12 clubes
- 1996/97: 11 clubes
- 1997/98: 8 clubes
- 1998/99: 9 clubes
- 2001: 11 clubes
- 2002 a 2007/08: 12 clubes
- 2008/09: 11 clubes
- 2010: 13 clubes
- 2011: 12 clubes
- 2011/12 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1935 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1935 a 1993/94: First Division
- 1994/95: Super League
- 1995/96 a 1996/97: Premier League
- 1997/98 a 1998/99: Super League
- 2001 a 2006/07: Premier League
- 2007/08 a 2012/13: Barclays League
- 2013/14 a 2025/26: Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1935 a 1981/82: sem jogos (só o campeão)
- 1982/83: sem jogos (só a classificação incompleta)
- 1983/84 a 1984/85: sem jogos (só o campeão)
- 1985/86: jogos incompletos (só o jogo da última rodada)
- 1986/87 a 1987/88: sem jogos (só o campeão)
- 1988/89: sem jogos (só a tabela final)
- 1989/90: sem jogos (só o campeão)
- 1990/91: sem jogos (só a tabela final)
- 1991/92: sem jogos (só o campeão)
- 1992/93: sem jogos (só a tabela final)
- 1993/94: jogos incompletos (só o jogo decisivo)
- 1994/95 a 1996/97: sem jogos (só a tabela final)
- 1997/98: jogos incompletos (a 1ª fase só com as rodadas 1 a 7 de 14)
- 1998/99 a 2003/04: pontos corridos
- 2004/05 a 2005/06: pontos corridos + fase final
- 2006/07 a 2010: pontos corridos
- 2011 a 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2018/19: pontos corridos
- 2019/20 a 2020/21: temporada não terminada
- 2022/23 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1997/98: Primeira fase (liga); Fase final (liga)
- 2004/05: Primeira fase (liga); Fase final (liga)
- 2005/06: Primeira fase (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 48 edições
- RSSSF: 34 edições

**Observações das edições:**

- 1982/83: a RSSSF só traz a ordem e os pontos da tabela final ("assuming all clubs played 14 matches, 3 points are 'missing' from the above ranking")
- 1985/86: turno único; a página só traz o campeão ("Cadets Club (by 1 point ahead of Fire Brigade)") e o jogo da última rodada
- 1993/94: a página só traz o campeão e o jogo decisivo (Fire Brigade 3-1 Maurice Espoir, 8 de maio)
- 1994/95: a página só traz a tabela final da "WORLD Super League"; os pontos não fecham com as vitórias e os empates em nenhum sistema (o campeão tem 54 pontos com 12 vitórias e 2 empates): a classificação fica com os pontos da página
- 1997/98: a 1ª fase ("Miko" Super League) só traz as rodadas 1 a 7 de 14 e a tabela com os jogos e os pontos; os 4 primeiros jogaram a Super League (a classificação de cima); o play-off do rebaixamento (Faucon x Young Eagles, da 2ª divisão) fica de fora, como o acesso: o Faucon ficou na 1ª divisão
- 2001: a temporada de 2000 (marcada para março) foi adiada e jogada de novembro de 2000 a setembro de 2001; a RSSSF dá duas tabelas, a dos resultados conhecidos e a divulgada ("Reported Table"), que é a classificação; o Maurice Espoir (seleção sub-21) não foi rebaixado
- 2004/05: os 4 últimos da fase preliminar jogaram um play-off com 4 clubes da 2ª divisão (fora, como o acesso): o Arsenal Wanderers e o Grand Port United ficaram, o Sodnac Quatre-Bornes United e o AS Rivière du Rempart caíram
- 2005/06: o Arsenal Wanderers, 12º da fase preliminar, caiu; os 9º, 10º e 11º jogaram um play-off com 3 clubes da 2ª divisão e o 8º da Super League (Faucon Flacq) um mata-mata com o 4º desse play-off (fora, como o acesso): todos ficaram na 1ª divisão
- 2010: ano civil; o CTNFB sub-19 ("CTNFB -19 ans", a seleção de base do Centre technique national François-Blaquart) jogou a liga
- 2014/15: o play-off de acesso e rebaixamento fica de fora ("all clubs remain at former level")
- 2019/20: temporada suspensa em 19/03/2020 pela pandemia de Covid-19, abandonada em 06/04 e anulada; a classificação é a tabela da interrupção
- 2020/21: temporada suspensa em 08/03/2021 pela pandemia de Covid-19, abandonada e declarada nula em 15/07 (sem campeão, sem acesso e sem rebaixamento); a classificação é a tabela da interrupção

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- FC Dodo: 13
- Fire Brigade SC: 13
- Sunrise Flacq United: 8
- Police Club de Port-Louis: 7
- AS Port-Louis 2000: 6
- Pamplemousses SC: 6
- Faucons: 4
- Cadets Club: 4
- Curepipe Starlight SC: 4
- Cercle de Joachim: 4
- Garrison (Maurício): 2
- Racing Club de Quatre Bornes: 2
- Scouts Club: 2
- Curepipe SC: 1
- Collège St. Esprit: 1
- Olympique de Moka: 1
- Grande Rivière Sud Est Wanderers: 1
- La Cure Waves: 1
- Sem campeão: 2019/20, 2020/21

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1935 | Curepipe SC | — |
| 1936 | Garrison (Maurício) | — |
| 1937 | Garrison (Maurício) | — |
| 1938 | FC Dodo | — |
| 1939 | FC Dodo | — |
| 1942 | Fire Brigade SC | — |
| 1944 | FC Dodo | — |
| 1945 | FC Dodo | — |
| 1946 | FC Dodo | — |
| 1947 | Collège St. Esprit | — |
| 1948 | FC Dodo | — |
| 1949 | Faucons | — |
| 1950 | Fire Brigade SC | — |
| 1951 | FC Dodo | — |
| 1953 | FC Dodo | — |
| 1954 | Faucons | — |
| 1955 | Faucons | — |
| 1957 | FC Dodo | — |
| 1958 | Faucons | — |
| 1959 | FC Dodo | — |
| 1961 | Fire Brigade SC | — |
| 1962 | Police Club de Port-Louis | — |
| 1963 | Racing Club de Quatre Bornes | — |
| 1964 | FC Dodo | — |
| 1965 | Police Club de Port-Louis | — |
| 1966 | FC Dodo | — |
| 1967 | Police Club de Port-Louis | — |
| 1968 | FC Dodo | — |
| 1971 | Police Club de Port-Louis | — |
| 1972 | Police Club de Port-Louis | — |
| 1973 | Fire Brigade SC | — |
| 1974 | Fire Brigade SC | — |
| 1975 | Cadets Club | — |
| 1976 | Scouts Club | — |
| 1976/77 | Cadets Club | — |
| 1977/78 | Racing Club de Quatre Bornes | — |
| 1978/79 | Cadets Club | — |
| 1979/80 | Fire Brigade SC | — |
| 1980/81 | Police Club de Port-Louis | — |
| 1981/82 | Police Club de Port-Louis | — |
| 1982/83 | Fire Brigade SC | Cadets Club |
| 1983/84 | Fire Brigade SC | — |
| 1984/85 | Fire Brigade SC | — |
| 1985/86 | Cadets Club | Fire Brigade SC |
| 1986/87 | Sunrise Flacq United | — |
| 1987/88 | Fire Brigade SC | — |
| 1988/89 | Sunrise Flacq United | Cadets Club |
| 1989/90 | Sunrise Flacq United | — |
| 1990/91 | Sunrise Flacq United | Fire Brigade SC |
| 1991/92 | Sunrise Flacq United | — |
| 1992/93 | Fire Brigade SC | Sunrise Flacq United |
| 1993/94 | Fire Brigade SC | — |
| 1994/95 | Sunrise Flacq United | Fire Brigade SC |
| 1995/96 | Sunrise Flacq United | Fire Brigade SC |
| 1996/97 | Sunrise Flacq United | Fire Brigade SC |
| 1997/98 | Scouts Club | Sunrise Flacq United |
| 1998/99 | Fire Brigade SC | Scouts Club |
| 2001 | Olympique de Moka | AS Port-Louis 2000 |
| 2002 | AS Port-Louis 2000 | US Beau-Bassin/Rose Hill |
| 2003 | AS Port-Louis 2000 | Faucon Flacq SC |
| 2003/04 | AS Port-Louis 2000 | Pamplemousses SC |
| 2004/05 | AS Port-Louis 2000 | Savanne SC |
| 2005/06 | Pamplemousses SC | AS Vacoas-Phoenix |
| 2006/07 | Curepipe Starlight SC | Pamplemousses SC |
| 2007/08 | Curepipe Starlight SC | Pamplemousses SC |
| 2008/09 | Curepipe Starlight SC | AS Vacoas-Phoenix |
| 2010 | Pamplemousses SC | AS Port-Louis 2000 |
| 2011 | AS Port-Louis 2000 | AS Vacoas-Phoenix |
| 2011/12 | Pamplemousses SC | AS Port-Louis 2000 |
| 2012/13 | Curepipe Starlight SC | AS Port-Louis 2000 |
| 2013/14 | Cercle de Joachim | Pamplemousses SC |
| 2014/15 | Cercle de Joachim | AS Port-Louis 2000 |
| 2015/16 | AS Port-Louis 2000 | Pamplemousses SC |
| 2016/17 | Pamplemousses SC | Petite Rivière Noire FC |
| 2017/18 | Pamplemousses SC | Roche-Bois Bolton City |
| 2018/19 | Pamplemousses SC | Roche-Bois Bolton City |
| 2019/20 | — | — |
| 2020/21 | — | — |
| 2022/23 | Grande Rivière Sud Est Wanderers | Pamplemousses SC |
| 2024 | Cercle de Joachim | Pamplemousses SC |
| 2024/25 | Cercle de Joachim | La Cure Waves |
| 2025/26 | La Cure Waves | Pamplemousses SC |

**Rebaixados marcados na classificação:** 41 em 25 edições (só onde a tabela publicada marca a queda); quem mais caiu: AS Rivière du Rempart (4), Entente Boulet Rouge-Riche Mare Rovers (4), Faucon Flacq SC (3), Roche-Bois Bolton City (3), AS Quatre-Bornes (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1992/93: Young Tigers de Saint-Pierre +1
- 1994/95: Sunrise Flacq United +16
- 1994/95: Fire Brigade SC +14
- 1994/95: Cadets Club +12
- 1994/95: Curepipe Cosmos +8
- 1994/95: Roche Bois Boy Scouts +9
- 1994/95: Maurice Espoir +9
- 1994/95: Police Club de Port-Louis +10
- 1994/95: Olympique de l'Ouest +6
- 2002: AS Port-Louis 2000 -3
- 2014/15: Curepipe Starlight SC -1
- 2014/15: Petite Rivière Noire FC -1
- 2014/15: AS Rivière du Rempart -2
- 2014/15: AS Quatre-Bornes -1
- 2015/16: AS Rivière du Rempart -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mri-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **mauri96 · 18:** «3,Cadets» → «3.Cadets»: vírgula no lugar do ponto depois da posição
- **mauri98 · 21:** «5 Cadets» → «5.Cadets»: falta o ponto depois da posição
- **mauri98 · 79:** «5 Cadets» → «5.Cadets»: falta o ponto depois da posição

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2015/16 · mauri2016:71:** [vale o placar de campo] abandonado com 5-0 aos 67' (o Petite Rivière Noire ficou com 6 jogadores), mas o resultado valeu ("result apparently stood"; a tabela conta o jogo nas linhas dos dois clubes)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 14)

- **1957:** Título dividido entre o FC Dodo e os Faucons ("FC Dodo (Curepipe) and Faucons [shared]"; as Wikipédias en, fr e pt também dão os dois): o FC Dodo na coluna campeao e os Faucons na co_campeao, sem vice (D-07).
- **2001:** A RSSSF dá duas tabelas: a dos resultados conhecidos (linha 331), que fecha com os jogos, e a divulgada ("Reported Table", linha 345), que é a classificação e difere em 7 linhas. A página marca com "?" a alternativa de alguns placares, e quatro delas explicam quase tudo: Grand Port 3-0 US BBRH "[0-3?]" (a linha do US Beau-Bassin/Rose Hill fecha), Rivière du Rempart 3-1 Maurice Espoir "[1-3?]" (as linhas do AS Rivière du Rempart e do Maurice Espoir fecham), Quatre-Bornes 3-1 Black River "[3-0?]" (as linhas do AS Quatre-Bornes e do Black River FC fecham) e ASPL 2000 1-0 Maurice Espoir "[4-0?]" (a do AS Port-Louis 2000 fecha). Sem terceira fonte (a tabela da Wikipédia fr é a divulgada), os placares ficam os da página.
- **2002:** Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Faucon Flacq SC tem na tabela uma vitória e 2 gols a mais e um empate a menos que nos jogos, e o AS Rivière du Rempart uma vitória e 2 gols a menos e um empate a mais; nenhum placar trocado faz as duas linhas fecharem (os dois jogos entre eles são 0-1 e 0-0).
- **2003:** Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Grand Port United tem na tabela 1 gol pró e 3 gols contra a mais, e o AS Quatre-Bornes 1 gol pró e 3 contra a menos; a página também diz que o AS Port-Louis 2000 "are reported to have scored 28 goals" (26 na tabela e nos jogos). O Grand Port United x Savanne SC da 1ª rodada (4-3) foi anulado (o Grand Port escalou um suspenso) e não foi refeito: os dois têm 10 jogos na tabela.
- **2005/06:** Super League: a tabela marca com "[*14]" os clubes cujos gols não contam a 14ª rodada ("w/o goals rd 14"), e dois jogos dessa rodada só têm o vencedor ("lt"); o Pointe-aux-Sables Mates x US Beau-Bassin/Rose Hill da 14ª rodada não tem placar ("[draw?]") e fica de fora, como na tabela (13 jogos de cada um). Divergência que fica: o US Beau-Bassin/Rose Hill tem na tabela 1 gol pró e 1 contra a mais que nos jogos (sem terceira fonte: a Wikipédia fr só tem a fase preliminar).
- **2006/07:** Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Curepipe Starlight SC tem na tabela 1 gol pró e 1 contra a menos que nos jogos (48-16; os jogos dão 49-17).
- **2016/17:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Roche-Bois Bolton City x Petite Rivière Noire FC e AS Rivière du Rempart x Grande Rivière Sud Est Wanderers); fica o mando da RSSSF.
- **2016/17:** Petite Rivière Noire FC x AS Rivière du Rempart (25/01/2017): RSSSF 1-1, ogol 3-0; fica o da RSSSF, que fecha com a tabela.
- **2017/18:** O ogol dá a data marcada dos jogos adiados (a RSSSF: "round 10 played after round 15", "round 12 played after round 15", "round 14 played after round 18") e o ano anterior em 5 jogos de 14/01/2018 ("2017-01-14"): casados pelo par de clubes e pelo placar (3º passo do outras_fontes); fica a data da RSSSF.
- **2018/19:** O ogol dá a data marcada dos jogos adiados (9 jogos, de 2 a 7 semanas antes da data da RSSSF): casados pelo par de clubes e pelo placar; fica a data da RSSSF.
- **2020/21:** O ogol lista os 90 jogos da temporada: os 64 jogados (casados com a RSSSF) e 26 marcados "ANU" (anulados: não foram jogados, a temporada parou em 08/03/2021).
- **2024:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Savanne SC x AS Vacoas-Phoenix e AS Vacoas-Phoenix x Chebel Citizens SC); fica o mando da RSSSF.
- **2024:** O ogol só tem 59 dos 91 jogos (de 10/02 a 15/06/2024).
- **2024/25:** O ogol dá 0-0 em 11 jogos de janeiro a março de 2025 que a RSSSF tem com outro placar (placar não preenchido no ogol) e o placar ao contrário, com o mesmo mando, em 5 jogos (abril e maio de 2025); fica o da RSSSF, que fecha com a tabela.

### Identidade dos clubes

Regras em `coleta/mri-1/clubes_mri.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Maurício: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o da lista de campeões da RSSSF ou o mais usado pelas páginas recentes ("Fire Brigade SC",
  "Curepipe Starlight SC", "AS Port-Louis 2000"); nome genérico leva a cidade ("Police Club de Port-Louis", "Racing Club
  de Quatre Bornes", "Young Tigers de Saint-Pierre", "Étoile de l'Ouest de Bambous") ou, sem cidade conhecida, o país
  ("Garrison (Maurício)", "Cadets United (Maurício)", "Saint Martin (Maurício)").
- Os que mudaram de nome são um só pela lista da RSSSF: o Cadets Club inclui o Hindu Cadets ("[includes Hindu Cadets]";
  a Wikipédia en chama o campeão de 1985/86 de Hindu Cadets) e o Scouts Club inclui o Muslim Scouts Club ("[includes
  Muslim Scouts Club]").
- Reorganização de 2000 (decisão do Guilherme, 24/12/2026, opção A: seguir a RSSSF, que conta "Titles since 2000
  reorganisation of clubs" à parte): em 2000 os clubes ligados a grupos étnicos ou religiosos foram refeitos por região,
  com fusões e trocas de nome em cadeia (notas da mauri01: "Sunrise Flacq United moves from Flacq to Moka and is renamed
  Olympique de Moka", "Cadets Club is renamed Quatre-Bornes FC", "Fire Brigade SC moves ... and is renamed Vacoas-Phoenix
  FC; later Fire Brigade merged with Real Pamplemousses into Pamplemousses SC", "Young Eagles is renamed Association de
  Rivière du Rempart", "Mahébourg United is renamed Le Grand Port United FC", "Curepipe Cosmos is renamed Curepipe
  Starlight", "Century Welfare Association and Roche Bois Boy Scouts/St. Martin United merged into AS Port Louis 2000").
  Os clubes de depois de 2000 ficam separados dos de antes (o Olympique de Moka do Sunrise Flacq United, o Curepipe
  Starlight do Curepipe SC de 1935 e do Curepipe Cosmos, o Grand Port United do Mahébourg United, o AS Port-Louis 2000 do
  Roche Bois Boy Scouts...): juntar exigiria uma 3ª fonte. Ficam um só os que não mudaram de nome: o US Beau-Bassin/Rose
  Hill ("US Beau Bassin-Rose Hill was not renamed"), o Maurice Espoir ("apparently not renamed") e o Faucon Flacq SC (o
  "Faucon Noir" de 1995/96 e 1996/97, que a Wikipédia fr põe também em 1997/98; o "Faucon SC (Curepipe)" de 1997/98 e o
  "Faucon Flacq SC (Curepipe)" de 1998/99, que se mudou para Flacq e continua com o nome nas páginas de 2001 em diante:
  "Faucon Flacq United", "Faucon Flacq SC").
- Separados (sem nota que os ligue): os Faucons (campeões de 1949 a 1958; a Wikipédia en os liga ao Faucon Flacq SC,
  mas a opção A os mantém à parte) e o Faucon Flacq SC; o Hindu Cadets/Cadets Club e
  o Cadets United (1982/83); o Roche Bois Boy Scouts (R.B.B.S.) e a Entente RBBS/St. Martin (1997/98 e 1998/99, "Entente
  Roche Bois Boy Scouts/St.Martin"); o Curepipe SC (1935) e o Curepipe Starlight; o La Cure Sylvester SC e o La Cure
  Waves (os dois na mesma temporada em 2024/25, em divisões diferentes); o AS Quatre-Bornes e o Sodnac Quatre-Bornes
  United.
- Seleções de base que jogaram a liga (decisão do Guilherme, opção A): o Maurice Espoir (a sub-21, de 1993/94 a 2003/04)
  e o CTNFB sub-19 (o "CTNFB -19 ans" de 2010, do Centre technique national François-Blaquart), com o país Maurício.
- Nomes curtos que dependem do ano: "Curepipe" (2001 a 2003) é o Curepipe Starlight; "Quatre Bornes" (2001 a 2003) é o
  AS Quatre-Bornes; "Moka" e "OM" são o Olympique de Moka; "Faucon" e "Flacq" são o Faucon Flacq SC; "Police" (até
  1998/99) é o Police Club.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** os anos sem competição (1940, 1941, 1943, 1952, 1956, 1960, 1969 e 1970), 2000, 2021/22 e a 2026/27 (em andamento); os play-offs de acesso entre clubes da 1ª e da 2ª divisão (1997/98, 2004/05, 2005/06 e 2014/15, como na moz-1); as copas, a 2ª divisão, o campeonato de Rodrigues e as ligas regionais.
- **Edições sem jogos** (55): 1935, 1936, 1937, 1938, 1939, 1942, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1953, 1954, 1955, 1957, 1958, 1959, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1971, 1972, 1973, 1974, 1975, 1976, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96, 1996/97, 2011, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1935 a 1996/97 pela lista de campeões e pelas poucas páginas de temporada da RSSSF: só o campeão em 46 edições (1935 a 1981/82, 1983/84, 1984/85, 1986/87, 1987/88, 1989/90 e 1991/92); 1985/86 e 1993/94 com um jogo só; só a ordem e os pontos em 1982/83; só a tabela final em 1988/89, 1990/91, 1992/93 e de 1994/95 a 1996/97 (e em 2011 e 2011/12); 1997/98 só com as rodadas 1 a 7 da 1ª fase (de 14). Fonte que resolveria: o arquivo da Mauritius Football Association ou a imprensa de Port Louis (L'Express, Le Mauricien).
- Decisões do Guilherme (24/12, opção A em todas): a era colonial entra (desde 1935); 1957 com o FC Dodo e os Faucons (co_campeao, sem vice); 1970 fica fora ("other source: FC Dodo"), como os outros anos sem competição, 2000 e 2021/22; os rótulos da lista (2001 = nov/2000 a set/2001; 2024); 2019/20 e 2020/21 sem campeão, com a tabela da interrupção; os clubes refeitos na reorganização de 2000 separados dos de antes; Maurice Espoir e CTNFB sub-19 como clubes; 2007/08 sem os jogos do Olympique de Moka. Ficam fora também os play-offs de acesso de 1997/98, 2004/05, 2005/06 e 2014/15.
- Tabelas conferidas com a soma dos jogos em 27 tabelas: 22 fecham. Em 2002, 2003, 2005/06 e 2006/07 ficam divergências pequenas, sem terceira fonte (a tabela da Wikipédia fr é a da RSSSF). Em 2001 a tabela divulgada, que é a classificação, difere da dos resultados conhecidos em 7 linhas; a página marca com "?" os placares alternativos que explicam quase tudo. 1994/95: os pontos da tabela não fecham com nenhum sistema.
- Artilheiros com duas fontes em 10 anos (COD1-009: 1992/93, 1996/97, 2001 a 2004/05 e 2006/07 a 2008/09). Ficam de fora 2005/06 (a lista da RSSSF é só da fase preliminar) e 2014/15 (RSSSF: Sewram Gobin, 26; Wikipédia: Ashley Nazira, 18); de 2010 em diante só a Wikipédia tem. Autores dos gols só de 2006/07 a 2010; cartões, nenhum.
- Identidade a conferir: Cadets Club = Hindu Cadets; Scouts Club = Muslim Scouts Club. Os clubes de depois de 2000 ficam separados dos de antes: Olympique de Moka x Sunrise Flacq United; Curepipe Starlight SC x Curepipe Cosmos e Curepipe SC; Grand Port United x Mahébourg United; AS Port-Louis 2000 x Roche Bois Boy Scouts e Entente RBBS/St. Martin. Faucon Flacq SC = Faucon Noir (1995/96 e 1996/97; a Wikipédia fr põe esse nome em 1997/98) = Faucon SC (Curepipe), separado dos Faucons de 1949 a 1958. O La Cure Waves, campeão de 2025/26, fica separado do La Cure Sylvester SC. O ogol troca o mando em 4 jogos (2016/17 e 2024), dá 0-0 em 11 jogos e o placar ao contrário em 5 jogos de 2024/25, e dá as datas marcadas dos jogos adiados de 2017/18 e 2018/19.

## 10. Arquivos e comandos

Código em `coleta/mri-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Maurício no ogol ("Campeonato das Maurícias") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato de Maurício para data/coleta/mri-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Maurício, em inglês ("Mauritian Premier League"), em |
| `clubes_mri.py` | Identidade dos clubes de Maurício: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato de Maurício: nomes reconhecidos e soma dos jogos x tabelas publicadas pela |
| `edicoes.py` | Edições do campeonato de Maurício (mri-1): de 1935 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato de Maurício, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato de Maurício e grava o pacote em data/coleta/mri-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato de Maurício: trechos das páginas da RSSSF (data/coleta/mri-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF do campeonato de Maurício com o ogol ("Campeonato das Maurícias", de 2016/17 a 2025/26, sem a |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato de Maurício: as tabelas finais dos artigos de temporada (data/coleta/mri-1/wikipedia/ |

- Fontes baixadas: `data/coleta/mri-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-mri-1/`.
- Pacote: `data/coleta/mri-1/pacote/`; relatório: `docs/coleta/mri-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mri-1/baixar_ogol.py
python coleta/mri-1/baixar_rsssf.py
python coleta/mri-1/baixar_wikipedia.py
python coleta/mri-1/importar.py
python coleta/mri-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py mri-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

