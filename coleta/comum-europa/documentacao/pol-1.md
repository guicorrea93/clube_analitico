# Campeonato Polonês (`pol-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/pol-1/pacote/` e do importador `coleta/pol-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/pol-1.md`.

## 1. O que temos

- **Edições:** 98, de 1921 a 2025/26.
- **Jogos:** 19667; **gols:** 53029; **gols com autor:** 22802 (43%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 103; **artilheiros:** 98 temporadas com artilheiro (110 linhas, com empates).
- **Classificação final:** 98 temporadas; **rodada a rodada:** 62 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2521 linhas, de 166 tabelas.
- **Observação da competição:** Os 98 títulos poloneses que a federação (PZPN) reconhece: torneios entre os campeões regionais (1921-1926, 1946 e 1947) e a liga (Liga, I liga e Ekstraklasa) de 1927 a 1938 e desde 1948; 1962 só com a primavera, na passagem para o calendário de outono a primavera. Não inclui 1920 (abandonado), 1924 (não disputado), 1939 (interrompido pela guerra) nem as ligas municipais da guerra.

## 2. Fontes e regras

**Fontes:**

- RSSSF (polhist.html): matriz dos torneios (base dos jogos de 1921-1926, 1946 e 1947), tabela e matriz de cada temporada até 2000/01 (conferência), final de 1922 e play-offs de 1962; lista de campeões e de artilheiros;
- Wikipédia (en): tabela de cada fase (ordem oficial, punições, bônus), matriz de resultados (base dos jogos de 1927 a 1962, conferência depois), fichas das finais de 1923, do desempate de 1925 e do mata-mata de 1946;
- ogol (zerozero): base dos jogos desde 1962/63, com data, hora (no horário de Brasília, convertida) e rodada; calendários em `data/cache/ogol-pol-1/`;
- 90minut.pl: data (até 2005/06), hora local, público e, desde 1988/89 (menos 1990/91 a 1993/94), autores dos gols de cada jogo;
- football-data: conferência dos placares e da hora desde 2012/13.

**Regras da importação:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (Wikipédia; nos torneios, o grupo final ou a final e depois a posição no grupo; em 1962, os play-offs de classificação). Pontos 2-1-0 até 1994/95 e 3-1-0 depois; bônus de 1986/87 a 1989/90 e pontos da fase regular divididos por dois de 2013/14 a 2019/20, em `ajuste_pontos`. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (em 1938, a marca da tabela).

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 47 fases, saldo em 37, confronto direto em 46).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 140 tabelas fecham com os jogos e 73 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1922, 1923, 1927, 1934, 1935, 1937, 1938, 1949, 1953, 1956, 1957, 1958, 1960, 1963/64, 1968/69, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1999/00, 2000/01, 2003/04, 2010/11.
- Temporadas com alguma tabela divergente: 1922, 1923, 1926, 1927, 1928, 1929, 1930, 1931, 1933, 1934, 1935, 1936, 1937, 1938, 1947, 1949, 1953, 1956, 1957, 1958, 1960, 1961, 1963/64, 1968/69, 1972/73, 1974/75, 1978/79, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1999/00, 2000/01, 2003/04, 2010/11.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 664 | 81% | 78% | 0% | 0% | 78% | 0% | 0% | 0% | 0.0 |
| 1930s | 1010 | 99% | 96% | 0% | 0% | 98% | 0% | 0% | 0% | 0.0 |
| 1940s | 581 | 54% | 37% | 0% | 0% | 54% | 0% | 0% | 0% | 0.0 |
| 1950s | 1228 | 100% | 83% | 0% | 0% | 100% | 0% | 0% | 0% | 0.0 |
| 1960s | 1868 | 99% | 99% | 78% | 0% | 99% | 0% | 0% | 0% | 0.0 |
| 1970s | 2226 | 100% | 100% | 100% | 0% | 100% | 0% | 0% | 0% | 0.0 |
| 1980s | 2400 | 100% | 100% | 100% | 0% | 100% | 0% | 0% | 20% | 0.0 |
| 1990s | 2860 | 100% | 100% | 100% | 0% | 100% | 0% | 0% | 60% | 0.0 |
| 2000s | 2268 | 100% | 100% | 95% | 0% | 99% | 0% | 0% | 100% | 0.0 |
| 2010s | 2792 | 100% | 100% | 86% | 0% | 98% | 0% | 0% | 100% | 0.0 |
| 2020s | 1770 | 100% | 100% | 100% | 0% | 89% | 0% | 0% | 100% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1921: 5 clubes
- 1922 a 1923: 8 clubes
- 1925 a 1926: 9 clubes
- 1927: 14 clubes
- 1928: 15 clubes
- 1929: 13 clubes
- 1930 a 1934: 12 clubes
- 1935: 11 clubes
- 1936: 10 clubes
- 1937: 9 clubes
- 1938: 10 clubes
- 1946: 18 clubes
- 1947: 28 clubes
- 1948: 14 clubes
- 1949 a 1953: 12 clubes
- 1954: 11 clubes
- 1955 a 1960: 12 clubes
- 1961 a 1972/73: 14 clubes
- 1973/74 a 1990/91: 16 clubes
- 1991/92 a 1997/98: 18 clubes
- 1998/99 a 2002/03: 16 clubes
- 2003/04 a 2004/05: 14 clubes
- 2005/06 a 2020/21: 16 clubes
- 2021/22 a 2025/26: 18 clubes

**Pontos por vitória:**

- 1921 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1921 a 1926: Mistrzostwa Polski (torneio final)
- 1927 a 1938: Liga
- 1946 a 1947: Mistrzostwa Polski (torneio final)
- 1948 a 2007/08: I liga
- 2008/09 a 2025/26: Ekstraklasa

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1921: Grupo final (grupos, pontos_corridos)
- 1922: Grupos (grupos, pontos_corridos); Final (mata_mata, ida_volta)
- 1923: Grupos (grupos, pontos_corridos); Final (mata_mata, ida_volta); Desempate da final (mata_mata, jogo_unico)
- 1925: Grupos (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico); Grupo final (grupos, pontos_corridos)
- 1926: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1933: Grupos (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1946: Preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Grupo final (grupos, pontos_corridos)
- 1947: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1948: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1952: Grupos (grupos, pontos_corridos); Final (mata_mata, ida_volta)
- 1962: Grupos (grupos, pontos_corridos); Play-off de classificação (mata_mata, ida_volta)
- 2001/02: Grupos (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2013/14: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014/15: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015/16: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, média de gols (goal average): 37 temporadas
- pontos, saldo de gols: 34 temporadas
- pontos, confronto direto, saldo de gols: 34 temporadas
- pontos, confronto direto, saldo de gols; pontos da fase regular divididos por dois: 11 temporadas
- jogo único: 6 temporadas
- pontos nos dois jogos, depois saldo: 3 temporadas
- pontos, saldo de gols; pontos da fase regular divididos por dois: 3 temporadas
- pontos nos dois jogos; empate, jogo extra: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1937: Dąb Katowice saiu do campeonato e teve os jogos anulados (linha vazia na tabela da Wikipédia)
- 1951: o título polonês foi para o vencedor da Copa da Polônia de 1950/51 (decisão da federação antes da temporada): o Ruch, 6º na liga; a Wisła venceu a liga
- 1954: Wawel Cracóvia saiu do campeonato e teve os jogos anulados (linha vazia na tabela da Wikipédia)
- 1986/87: os pontos de bônus estão em ajuste_pontos
- 1987/88: os pontos de bônus estão em ajuste_pontos
- 1988/89: os pontos de bônus estão em ajuste_pontos
- 1989/90: os pontos de bônus estão em ajuste_pontos
- 1992/93: dois jogos da última rodada anulados pela federação (ŁKS 7-1 Olimpia Poznań e Wisła 0-6 Legia, suspeita de manipulação): Legia e ŁKS, 1º e 2º no campo, perderam a vantagem e o título foi do Lech
- 1993/94: punições: Legia Varsóvia -3 pontos; ŁKS Łódź -3 pontos; Wisła Cracóvia -3 pontos
- 2009/10: punições: Jagiellonia Białystok -10 pontos
- 2012/13: punições: Zagłębie Lubin -3 pontos
- 2013/14: pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)
- 2014/15: pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)
- 2015/16: pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)
- 2016/17: pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)
- 2017/18: pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)
- 2018/19: pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)
- 2019/20: pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)
- 2020/21: punições: Cracovia -5 pontos
- 2025/26: punições: Lechia Gdańsk -5 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Legia Varsóvia: 15
- Ruch Chorzów: 14
- Górnik Zabrze: 14
- Wisła Cracóvia: 13
- Lech Poznań: 10
- Cracovia: 5
- Pogoń Lwów: 4
- Widzew Łódź: 4
- Warta Poznań: 2
- Polonia Varsóvia: 2
- Polonia Bytom: 2
- ŁKS Łódź: 2
- Stal Mielec: 2
- Śląsk Wrocław: 2
- Zagłębie Lubin: 2
- Garbarnia Cracóvia: 1
- Szombierki Bytom: 1
- Piast Gliwice: 1
- Raków Częstochowa: 1
- Jagiellonia Białystok: 1

**Rebaixamentos:** 207 no total; quem mais caiu: Cracovia (8), ŁKS Łódź (8), Pogoń Szczecin (7), Polonia Varsóvia (6), Polonia Bytom (6).

**Punições em pontos:**

- 1993/94: Legia Varsóvia -3
- 1993/94: ŁKS Łódź -3
- 1993/94: Wisła Cracóvia -3
- 2009/10: Jagiellonia Białystok -10
- 2012/13: Zagłębie Lubin -3
- 2020/21: Cracovia -5
- 2025/26: Lechia Gdańsk -5

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/pol-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1994/95 · Olimpia Poznań:** fundiu-se com o Lechia Gdańsk (Olimpia/Lechia Gdańsk, que ficou com a vaga em 1995/96)
- **1994/95 · Sokół Pniewy:** mudou-se para Tychy (Sokół Tychy, hoje GKS Tychy, que ficou com a vaga em 1995/96)
- **2005/06 · Amica Wronki:** fundiu-se com o Lech Poznań depois da temporada (nota da tabela da Wikipédia)
- **2007/08 · Dyskobolia:** fundiu-se com a Polonia Varsóvia, que ficou com a vaga em 2008/09

### Observações na classificação final (`OBS_CLASSIF`)

- **2008/09 · ŁKS Łódź:** posto em último e rebaixado: ficou sem a licença para 2009/10 por problemas financeiros (em campo, 35 pontos)
- **2008/09 · Cracovia:** ficaria na zona de queda em campo; ficou porque o ŁKS Łódź, sem licença, foi posto em último
- **2012/13 · Polonia Varsóvia:** rebaixado fora de campo: ficou sem a licença da Ekstraklasa para 2013/14 por problemas financeiros (terminou em 6º)
- **2012/13 · Ruch Chorzów:** rebaixado em campo (15º) e readmitido: ficou com a vaga da Polonia Varsóvia, sem licença

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1922:** a Wikipédia polonesa dá Warta 23:6, Pogoń 37:6 e Ruch 6:38 (gols), como os jogos; a Wikipédia em inglês e a RSSSF dão 33:6, 37:8 e 8:38 (https://pl.wikipedia.org/wiki/Mistrzostwa_Polski_w_piłce_nożnej_(1922))

### Desempates pelo título fora da tabela (`DESEMPATES`)

- **1948:** [('1948-12-05', 'Cracovia', 'Wisła Cracóvia', 3, 1, 'jogo extra pelo título: Cracovia e Wisła terminaram empatadas em pontos (38) (RSSSF e Wikipédia)')] 

## 8. O que não deu para coletar

- **Datas de 1921 a 1926, 1946 e 1947 e rodadas até 1962** (só a matriz de resultados, fora as fichas da Wikipédia e a final de 1952); de 1927 a 1962 as datas vêm do 90minut, menos os jogos que ele não tem ou com outro placar.
- **Os jogos do grupo final de 1926:** nenhuma fonte traz (a Wikipédia polonesa só cita a vitória decisiva do Pogoń sobre a Polonia, 2-0, sem o mando); fica a tabela publicada.
- **Autores dos gols antes de 1988/89 e de 1990/91 a 1993/94:** o 90minut não tem as fichas desses jogos (de 1927 a 1962 ele não tem os autores, POL1-004) e nenhuma fonte em lote cobre a Polônia (sem ESPN).
- **Cartões, estádio e árbitro:** nenhuma fonte em lote (o football-data não traz cartões da Polônia). A ficha de cada jogo no 90minut (mecz.php, desde 1988/89, menos 1990/91 a 1993/94) traz o árbitro e as escalações: fonte possível para depois (cerca de 9 mil fichas). Público só onde o 90minut tem.
- **Jogos de acesso e rebaixamento contra clubes da 2ª divisão:** ficam de fora.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1921 a 1926, 1946 e 1947 e sem rodadas até 1962 (só há as matrizes de resultados da Wikipédia e da RSSSF, fora as fichas das finais e do mata-mata de 1946); de 1927 em diante, a data, a hora local e o público vêm do 90minut (até 2005/06, a data dele vale sobre a do ogol: POL1-003, POL1-004); onde falta a hora do 90minut, a do ogol entra convertida do horário de Brasília só nas temporadas em que bate com a do 90minut em 95% ou mais dos jogos (PE-55: de 2005/06 em diante; antes ela dá 1 hora a mais ou só traz 00:00); não há cartões em nenhuma temporada (sem ESPN, e o football-data não traz os cartões da Polônia).
- Artilheiros de 1934, 1950 e 1981/82 pelo bloco da temporada na RSSSF (polhist) e pela Wikipédia polonesa, que concordam (a lista poltops erra por 1 gol; POL1-006); 1932 segue pela RSSSF, sem 3ª fonte.
- Grupo final de 1926 sem os jogos em nenhuma fonte (RSSSF, Wikipédia em inglês e em polonês): fica a tabela publicada.
- 9 temporadas antigas em que a matriz não fecha com as tabelas (que concordam entre si): a classificação fica com os números publicados.
- Fora do escopo (decisão do Guilherme, 25/11/2026): 1920 (abandonado), 1924 (não disputado), 1939 (interrompido) e as ligas municipais da guerra; os jogos de acesso contra a 2ª divisão.
- Os autores dos gols só existem desde 1988/89, pelo 90minut, e faltam de 1990/91 a 1993/94: antes de 1988/89 e nessas quatro temporadas o site não tem as fichas dos jogos, e nenhuma outra fonte em lote cobre a Polônia.
- O 90minut põe no minuto 90 os gols marcados nos acréscimos, sem dizer o acréscimo, e escreve em transliteração polonesa os nomes de jogadores de alfabeto cirílico (Dimityr Makrijew, que o transfermarkt chama de Dimitar Makriev).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia: o PKS Szczecin de 1946-47 como o Pogoń Szczecin, o Motor Białystok (1947) como o Jagiellonia, o Grochów (1947) como o Gwardia Varsóvia, o RKU Sosnowiec como o Zagłębie; o Olimpia/Lechia Gdańsk de 1995/96 à parte do Lechia (o ogol junta) e o Sokół Tychy como o GKS Tychy; o 22 pp Siedlce e o Strzelec Siedlce como um clube só (a RSSSF diz que mudou de nome).
- 1922: a RSSSF trocou as matrizes dos dois grupos; os jogos vêm da matriz certa, e os números fecham com a Wikipédia polonesa. 1951: campeão o Ruch (6º na liga, pela Copa); 1992/93: os dois jogos anulados ficam fora.
- Placares do ogol trocados pela matriz da Wikipédia só quando ela fecha melhor com as tabelas, ou empatada com o football-data ou a RSSSF a favor (2004/05, 2006/07, 2007/08, 2022/23, 2025/26); o ogol rotula o Zagłębie Sosnowiec de 1985/86 como Zagłębie Wałbrzych (os 30 placares são os do Sosnowiec).
- Os autores dos gols do 90minut (22.802 gols em 8.174 jogos de 1988/89, 1989/90 e 1994/95 a 2025/26) foram conferidos com o transfermarkt numa amostra de 47 jogos: os 133 gols têm o mesmo lado e o mesmo tipo, o minuto é igual ou difere em 1, e o sobrenome bate em 132 (o outro é a transliteração polonesa de um nome búlgaro).
- O 90minut distingue jogadores com o mesmo nome por I e II (Tomasz Sokołowski I e Tomasz Sokołowski II, os dois do Legia), e o pacote mantém essa marca para não juntar dois jogadores.
- Os artilheiros da RSSSF batem com a contagem dos autores do 90minut em 35 de 38 temporadas; nas outras três (2000/01 Frankowski, 18 contra 19; 2013/14 Robak, 22 contra 21; 2022/23 Gual, 16 contra 15) fica o número da RSSSF, à espera de uma terceira fonte.
- Em três jogos o 90minut dá o mando ao contrário do ogol (2003/04 Widzew x Polonia, 2008/09 Górnik Zabrze x Piast, 2011/12 Polonia x Lechia): os autores vêm do 90minut, cada gol com o seu clube, e o mando fica o do ogol até aparecer uma terceira fonte.
- Pela PE-57, em 9 jogos desde 2012/13 a hora passou a ser a do football-data e do ogol, que concordam contra a do 90minut (o 90minut costuma dar a hora real do início, com o atraso). Nos 2 jogos em que as três fontes dão três horas diferentes (GKS Bełchatów x Jagiellonia Białystok, 30/05/2013: 90minut 18:50, football-data 18:45, ogol 18:00; Korona Kielce x Warta Poznań, 06/10/2023: 90minut 18:50, football-data 18:00, ogol 18:45), fica a do football-data, pela PE-57 ao pé da letra: não há duas que concordem e a ESPN não tem a liga polonesa (PE-64, decisão do Guilherme de 26/12/2026).
- D-228 (25/12/2026): conferida, sem caso. As datas vêm do 90minut (19.282 jogos, todos com dia simples), do ogol e de dias simples da RSSSF e das fichas. Nas páginas de temporada da RSSSF, os intervalos são da 2ª e da 3ª divisões.
- Parecer de 26/12/2026. Item 2, 1988/89: do 7º ao 9º vale a tabela do 90minut.pl (liga585), que fecha com os jogos (ogol e 90minut). Ficam Widzew 7º, Jagiellonia 8º e Śląsk 9º, com 28 pontos (a Wikipédia en dá 7-15-8, 29 pontos, e o põe em 7º). Item 3/D-74, 2001/02: os grupos finais levam o bônus da 1ª fase (a metade dos pontos, arredondada), pelas tabelas do 90minut.pl e da RSSSF (ex.: Legia 42, Odra 27). Item 2: 2005/06, o Lech posto em último (sem licença; 90minut.pl), exceção declarada da trava. Item 1, observações: ŁKS 2008/09 (posto em último sem licença), Cracovia 2008/09, Polonia 2012/13 (rebaixado fora de campo sem licença, 6º) e Ruch 2012/13 (readmitido).

## 10. Arquivos

- Código: `coleta/pol-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_pol.py`.
- Fontes baixadas: `data/coleta/pol-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-pol-1/`.
- Pacote: `data/coleta/pol-1/pacote/`; relatório: `docs/coleta/pol-1.md`.
- Refazer do zero: `python coleta/pol-1/baixar.py ...` (ver o docstring), `python coleta/pol-1/importar.py`, `python coleta/comum-europa/testar_carga.py pol-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

