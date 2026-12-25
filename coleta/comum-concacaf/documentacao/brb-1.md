# Campeonato Barbadiano (`brb-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/brb-1/pacote/`, do código `coleta/brb-1/` e do relatório `docs/coleta/brb-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 67, de 1937/38 a 2026; 38 sem jogos.
- **Jogos:** 2251 (2228 com placar); **gols:** 7662; **gols com autor:** 1961 (26%); **cartões:** 0.
- **Clubes:** 51; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 67 edições; **tabelas publicadas guardadas para conferência:** 302 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** 1ª divisão de Barbados (Premier League / Premier Division) de 1937/38 a 2026, uma edição por título da lista de campeões da RSSSF (66 títulos), e 2020, abandonado sem campeão. Até 1997 quase só o campeão; de 1998 em diante os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Barbados (brb-1), uma por título, como na lista de campeões da RSSSF (tablesb/barbchamp.html,
66 títulos de 1937/38 a 2026). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A):

- os 66 títulos e 2020 (abandonado, sem campeão), com os jogos das páginas que existem;
- até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); "not known" sem
  edição;
- de cada página só a 1ª divisão (Premier League / Premier Division); as copas, as divisões de baixo, o Super 8 e as
  repescagens ficam de fora; a liga da Challenge Cup de antes de 1937 (na lista das copas) também.
```

**Edições:** 67, uma por título, como a lista de campeões da RSSSF (`barbchamp.html`, 66 títulos de 1937/38 a 2026; os anos "not known" e "not held" sem edição), e 2020, abandonado sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): de cada página só a 1ª divisão; as copas, as divisões de baixo e o Super 8 ficam de fora; a liga da Challenge Cup de antes de 1937 (na lista das copas) também.

**Clubes:** nomes e identidades no começo de `coleta/brb-1/clubes_brb.py` (Weymouth Wales = New South Wales = Pan-Am Wales, como a RSSSF conta; BDF = Barbados Defence Force).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 22.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (45): 1937/38, 1938/39, 1947/48, 1949, 1950, 1951, 1952, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1981, 1982, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1992, 1993, 1995, 1996, 1997, 1998, 1999, 2000, 2002, 2004.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 12): 1950, 1951, 1952, 1961, 1964, 1966, 1967, 1998, 1999, 2000, 2002, 2004.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2008 (115 de 110), 2011 (91 de 90), 2026 (91 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 4 | 75 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 18 | 72% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 767 | 94% | 0% | 80% | 0% | 0% | 0% | 61% | 0.0 |
| 2010s | 10 | 946 | 100% | 0% | 99% | 0% | 0% | 0% | 14% | 0.0 |
| 2020s | 5 | 445 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1937/38 a 1949: 0 clubes
- 1950: 6 clubes
- 1951: 5 clubes
- 1952: 6 clubes
- 1959 a 1960: 0 clubes
- 1961: 11 clubes
- 1962 a 1965: 0 clubes
- 1966 a 1967: 10 clubes
- 1968 a 1998: 0 clubes
- 1999: 9 clubes
- 2000: 8 clubes
- 2001 a 2002: 9 clubes
- 2003 a 2004: 12 clubes
- 2005 a 2007: 10 clubes
- 2008 a 2009: 11 clubes
- 2010 a 2017: 10 clubes
- 2018 a 2023: 12 clubes
- 2024 a 2026: 10 clubes

**Pontos por vitória:**

- 1937/38 a 1989: 2
- 1990 a 2026: 3

**Nome oficial:**

- 1937/38 a 2026: Campeonato de Barbados <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1937/38 a 1949: só o campeão
- 1950 a 1952: jogos incompletos; pontos corridos
- 1959 a 1960: só o campeão
- 1961: jogos incompletos; pontos corridos (só a tabela)
- 1962 a 1963: só o campeão
- 1964: jogos incompletos; pontos corridos (só a tabela)
- 1965: só o campeão
- 1966 a 1967: jogos incompletos; pontos corridos (só a tabela)
- 1968 a 1997: só o campeão
- 1998: jogos incompletos; pontos corridos (só a tabela)
- 1999 a 2000: jogos incompletos; pontos corridos
- 2001: pontos corridos
- 2002: jogos incompletos; pontos corridos
- 2003: 2 grupos + mata-mata
- 2004: jogos incompletos; pontos corridos
- 2005 a 2017: pontos corridos
- 2018 a 2019: pontos corridos + mata-mata
- 2020 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2003: Primeira fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: Primeira fase (liga); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (liga); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, melhor_de_3)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 34 edições
- RSSSF: 33 edições

**Observações das edições:**

- 1937/38: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1938/39: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1947/48: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1949: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1950: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1951: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1952: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1959: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1960: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1961: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1962: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1963: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1964: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1965: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1966: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1967: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1968: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1969: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1970: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1971: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1972: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1974: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1975: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1976: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1978: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1981: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1982: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1984: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1985: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1986: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1987: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1988: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1989: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1990: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1992: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1993: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1995: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1996: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1997: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1998: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1999: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2000: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2001: pontuação: empate decidido nos pênaltis: 2 pontos para quem ganha e 1 para quem perde (a "Final Table" dá os empates ganhos e perdidos nos pênaltis) (a classificação é a tabela publicada)
- 2002: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2004: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2020: campeonato abandonado (pandemia de covid-19; lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Weymouth Wales: 22
- Notre Dame SC: 10
- Barbados Defence Force: 6
- Spartan: 5
- Everton (Barbados): 5
- Paradise (Barbados): 4
- Pinelands: 3
- Empire (Barbados): 2
- Pride of Gall Hill: 2
- Brittons Hill: 2
- Youth Milan: 2
- Rovers (Barbados): 1
- Beverley Hills: 1
- University of the West Indies: 1
- Sem campeão: 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1937/38 | Rovers (Barbados) | — |
| 1938/39 | Spartan | — |
| 1947/48 | Spartan | — |
| 1949 | Spartan | — |
| 1950 | Spartan | Empire (Barbados) |
| 1951 | Spartan | Notre Dame SC |
| 1952 | Empire (Barbados) | Notre Dame SC |
| 1959 | Empire (Barbados) | — |
| 1960 | Everton (Barbados) | — |
| 1961 | Everton (Barbados) | Notre Dame SC |
| 1962 | Everton (Barbados) | — |
| 1963 | Weymouth Wales | — |
| 1964 | Notre Dame SC | Everton (Barbados) |
| 1965 | Weymouth Wales | — |
| 1966 | Everton (Barbados) | Weymouth Wales |
| 1967 | Weymouth Wales | Beverley Hills |
| 1968 | Beverley Hills | — |
| 1969 | Weymouth Wales | — |
| 1970 | Weymouth Wales | — |
| 1971 | Weymouth Wales | — |
| 1972 | Weymouth Wales | — |
| 1973 | Weymouth Wales | — |
| 1974 | Weymouth Wales | — |
| 1975 | Weymouth Wales | — |
| 1976 | Weymouth Wales | — |
| 1978 | Weymouth Wales | — |
| 1981 | Weymouth Wales | — |
| 1982 | Pinelands | — |
| 1984 | Weymouth Wales | — |
| 1985 | Pinelands | — |
| 1986 | Weymouth Wales | — |
| 1987 | Everton (Barbados) | — |
| 1988 | Pride of Gall Hill | — |
| 1989 | Paradise (Barbados) | — |
| 1990 | Brittons Hill | — |
| 1992 | Pinelands | — |
| 1993 | Pride of Gall Hill | — |
| 1995 | Barbados Defence Force | — |
| 1996 | Paradise (Barbados) | — |
| 1997 | Notre Dame SC | — |
| 1998 | Notre Dame SC | — |
| 1999 | Notre Dame SC | Youth Milan |
| 2000 | Notre Dame SC | Paradise (Barbados) |
| 2001 | Paradise (Barbados) | Youth Milan |
| 2002 | Notre Dame SC | Paradise (Barbados) |
| 2003 | Paradise (Barbados) | Barbados Defence Force |
| 2004 | Notre Dame SC | Beverley Hills |
| 2005 | Notre Dame SC | Barbados Defence Force |
| 2006 | Youth Milan | Notre Dame SC |
| 2007 | Barbados Defence Force | Pride of Gall Hill |
| 2008 | Notre Dame SC | Brittons Hill |
| 2009 | Brittons Hill | Barbados Defence Force |
| 2010 | Notre Dame SC | Brittons Hill |
| 2011 | Youth Milan | Notre Dame SC |
| 2012 | Weymouth Wales | Brittons Hill |
| 2013 | Barbados Defence Force | Brittons Hill |
| 2014 | Barbados Defence Force | Brittons Hill |
| 2015 | Barbados Defence Force | Rendezvous |
| 2016 | University of the West Indies | Barbados Defence Force |
| 2017 | Weymouth Wales | Barbados Defence Force |
| 2018 | Weymouth Wales | Barbados Defence Force |
| 2019 | Barbados Defence Force | Weymouth Wales |
| 2020 | — | — |
| 2023 | Weymouth Wales | Ellerton |
| 2024 | Weymouth Wales | University of the West Indies |
| 2025 | Weymouth Wales | Brittons Hill |
| 2026 | Weymouth Wales | Kickstart Rush |

**Rebaixados marcados na classificação:** 54 em 28 edições (só onde a tabela publicada marca a queda); quem mais caiu: Silver Sands (5), Pinelands (4), Empire (Barbados) (3), St. John Sonnets (3), Ellerton (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1966: Weymouth Wales -1
- 1966: Beverley Hills +1
- 1966: Notre Dame SC -4
- 2001: Paradise (Barbados) +2
- 2001: Youth Milan +1
- 2001: Notre Dame SC +3
- 2001: Pride of Gall Hill +1
- 2001: Barbados U-21 +1
- 2001: Benfica (Barbados) +2
- 2001: Brittons Hill +3
- 2003: Ivy Rovers -1
- 2005: Oxley United -1
- 2018: Rendezvous -12

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/brb-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 7)

- **barb07 · 314:** «in a 1-1 draw with» → «in a 1 to 1 draw with»: nota lida como jogo
- **barb00 · 105:** «Postponed matches [May]» → «[date unknown]»: jogos sem data (maio de 2000)
- **barb04 · 105:** «Inferred Results [dates and home/away unknown; between Apr 10 and May 2]» → «[date unknown]»: jogos sem data nem mando (entre 10/04 e 02/05/2004)
- **barb2016 · 29:** «6.Brittons Hill                 18   5  5  8  25-32  20» → «6.Notre Dame                    18   6  3  9  27-43  21»: ordem da tabela contradiz os pontos (Notre Dame 6º com 21, Brittons Hill 7º com 20)
- **barb2016 · 30:** «7.Notre Dame                    18   6  3  9  27-43  21» → «7.Brittons Hill                 18   5  5  8  25-32  20»: ordem da tabela contradiz os pontos (Notre Dame 6º com 21, Brittons Hill 7º com 20)
- **barb2016 · 222:** «6.Brittons Hill                 18   5  5  8  25-32  20» → «6.Notre Dame                    18   6  3  9  27-43  21»: a mesma tabela repetida no fim da 1ª divisão
- **barb2016 · 223:** «7.Notre Dame                    18   6  3  9  27-43  21» → «7.Brittons Hill                 18   5  5  8  25-32  20»: a mesma tabela repetida no fim da 1ª divisão

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2018 · barb2018:155:** [m = Silver Sands, v = Weymouth Wales, gm = 1, gv = 6, obs = mando trocado pelo ogol (a página repete o mando do jogo da rodada 2: Weymouth Wales 6-1 Silver Sands)] mando repetido na página; o ogol dá Silver Sands 1-6 Weymouth Wales (BRB1-020)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **2019 · barb2019:29:** tabela anterior ao último jogo (07/05/2019); a "Final Tables" fecha com os jogos
- **2019 · barb2019:41:** tabela anterior ao último jogo (07/05/2019); a "Final Tables" fecha com os jogos

### Divergências entre fontes já explicadas (`EXPLICACOES`, 16)

- **1998:** a página só conta as duas fases (sem os jogos) e dá o topo da 2ª fase
- **1999:** a página não dá a tabela final: o topo (Notre Dame 27, Youth Milan 26, Paradise 24) é o "Top of table" depois dos jogos de 16/05, o resto na ordem da "Table (mid-April)" (D-213, BRB1-003); faltam na conta os jogos de 23 e 30/05
- **1999:** os "bt"/"lt" com "[on pen]" são empates decididos nos pênaltis (2 pontos para quem ganha, 1 para quem perde), não vitórias: entram como empate sem placar (BRB1-012)
- **2001:** a seleção sub-21 do país jogou a 1ª divisão ("Under 21"; em 2002 "Barbados U-21")
- **2001:** empates decididos nos pênaltis (2 pontos para quem ganha, 1 para quem perde): a "Final Table" dá os empates ganhos/perdidos nos pênaltis ("13  2/ 0  1"); os 72 jogos estão na página e fecham com ela (BRB1-001)
- **2001:** Pinelands rebaixado: abaixo da linha de corte da "Final Table" e fora da 1ª de 2002, quando sobe o BDF ("Promoted: BDF")
- **1951:** a ordem é a da "Final Table" da página: os três primeiros empatam em 10 pontos e o desempate é o goal average (gols pró/contra: Spartan 20/9, Notre Dame 13/7, Carlton 19/12; BRB1-004)
- **1964:** só a ordem e os pontos da tabela da página ("reportedly"; BRB1-005): Pickwick Rovers rebaixado ("[relegated]"); a página diz que os times de escola parecem não cair
- **2016:** a "Final Table" põe o Brittons Hill (20 pontos) acima do Notre Dame (21): a ordem é corrigida pela soma dos jogos e pela Wikipedia en (BRB1-010)
- **2018:** Rendezvous com -5 pontos: 12 pontos de punição ("NB: Rendezvous 12 points deducted"; BRB1-009)
- **2000:** os jogos adiados para maio ("Postponed matches [May]") ficam sem data
- **2004:** os "Inferred Results" (entre 10/04 e 02/05/2004) ficam sem data e com o mando da página, que não é certo (observação em cada jogo; BRB1-023)
- **2004:** dois jogos com o adversário em dúvida na página ("Ellerton (or Eden Stars?)", "Eden Stars (or Ellerton?)"): fica o nome que a página dá primeiro
- **2019:** a tabela do começo da página ("Tables:") é anterior ao último jogo (Weymouth Wales 1-1 Empire, 07/05/2019): a "Final Tables" conta esse jogo e fecha com os jogos (BRB1-019)
- **2019:** a temporada começou em 21/10/2018 (Wikipedia en e ogol): os jogos de outubro a dezembro são de 2018 (BRB1-007)
- **2020:** campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a "Table at abandonment" da página (BRB1-021)

### Identidade dos clubes

Regras em `coleta/brb-1/clubes_brb.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Barbados: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/barbchamp.html, em data/coleta/brb-1/rsssf/) e as páginas das temporadas (a cidade vem delas e da lista; sem cidade,
fica vazia). Os nomes de patrocinador saem ("Bayer", "Budg-Buy", "PCW", "Spice", "World of Nature", "CBC"):
- como a RSSSF conta: Weymouth Wales = New South Wales (até 1972) = Pan-Am Wales (1973 a 1976) = Wales ("New South Wales
  renamed Pan-Am Wales 1973 and Weymouth Wales 1977");
- pelas páginas: Barbados Defence Force = BDF (Paragon); Pride of Gall Hill = Gall Hill; Brittons Hill = Brittons Hill United
  = Budg-Buy (Brittons Hill, 1999); Youth Milan = Milan; University of the West Indies = UWI = UWI Blackbirds (Cave Hill);
  Ellerton = Ellerton United; Haynesville United; Ivy Rovers = Ivy (separado do Benfica, também de Ivy: em 2002 "Benfica are
  not relegated while Ivy Rovers ... are promoted"); St. John Sonnets = Sonnets; St. Andrew Lions; Barbados Soccer Academy;
  Oxley United; Beverley Hills = Beverly Hills = Beverley; Deacons FC; Harrison College = "College" (1966); Lodge School =
  Lodge;
- a seleção sub-21 do país jogou a 1ª divisão em 2001 e 2002 ("Under 21", "Barbados U-21"): "Barbados U-21";
- homônimo de clube do banco leva o país: Benfica, Paradise, Empire, Everton, Rangers, Cosmos e Carlton (Barbados).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (33) e com parte dos jogos (12):** até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela); 1998 a 2002 e 2004 com parte dos jogos.
- **Edições sem jogos** (38): 1937/38, 1938/39, 1947/48, 1949, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1981, 1982, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1992, 1993, 1995, 1996, 1997, 1998.
- **Décadas com menos da metade dos gols com autor:** 1950s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1950s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); 1998, 1999, 2000, 2002 e 2004 com parte dos jogos. A 2001 está completa desde 24/12 (72 jogos e a tabela, BRB1-001). Fonte que resolveria: a BFA (Barbados Football Association) ou o Barbados Advocate / Nation da época (a RSSSF usa o Advocate).
- 1999: vice Youth Milan e 3º Paradise, pelo topo da tabela mais recente (D-213 A). 2019: a tabela do começo da página é anterior ao último jogo (07/05); a "Final Tables" fecha com os jogos (BRB1-019). 2020: abandonado, sem campeão; a classificação é a tabela da parada.
- Abertos: BRB1-013 (sobram 3 jogos com gols_texto, que não dá para dividir sem inventar: 2010-0008, 2011-0086 e a nota do jogo abandonado 2003-0009); BRB1-022 (2003: a página não diz quem caiu da 1ª e não há 2ª fonte).
- Identidades: Weymouth Wales = New South Wales = Pan-Am Wales (como a RSSSF conta); BDF = Barbados Defence Force; a seleção sub-21 jogou em 2001 e 2002 ("Barbados U-21").
- Fora a liga da Challenge Cup de antes de 1937. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-brb-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/brb-1.md`):

- BRB1-001 (alta) A campeão/vice — 2001: A página tem a 'Final Table' de 2001 (linhas 14-25 e 196-207): 1.Paradise 43, 2.Youth Milan 41, 3.Notre Dame 35, 4.Pride of Gall Hill 25, 5.Barbados U-21 24, 6.Haynesville 14, 7.Benfica 14, 8.Brittons Hill 13, linha de c
- BRB1-002 (alta) B rebaixados — 1999: Página: 'Relegated: Mike's Trading (Clarke's Hill) and World of Nature Empire.' (linha 78, em linha à parte, fora da tabela) | SUGESTÃO: Clarke's Hill rebaixado em 1999; fonte: https://www.rsssf.org/tablesb/barb99.html ;
- BRB1-003 (alta) A vice/B classificação — 1999: A página dá depois o 'Top of table' (após 16/05, linhas 59-63): 1.Notre Dame 27, 2.Youth Milan 26, 3.Paradise 24, e ainda os jogos de 23 e 30/05; o Gall Hill tinha 21 em abril e perdeu do Youth Milan em 16/05. A tabela d
- BRB1-004 (alta) A vice/B classificação — 1951: A 'Final Table' da página (linhas 12-18 e 63-69): 1.Spartan 10 (1.22, quer dizer 2.22), 2.Notre Dame 10 (1.86), 3.Carlton 10 (1.58): desempate pelo goal average (gols pró/contra: 20/9, 13/7, 19/12) | SUGESTÃO: vice Notre
- BRB1-005 (alta) A vice/B classificação — 1964: Página 'Barbados Division 1 1964, reportedly': 1.Notre Dame 29 [champion], 2.Everton 28, 3.Empire 24, 4.New South Wales 23, 5.Carlton 23, 6.Rangers 19, 7.Pickwick Rovers 11 [relegated], 8.Combermere 4, 9.College 4, 10.Lo
- BRB1-006 (alta) B rebaixados — 2007: barb07 (linhas 310-315): 'on Feb 16, 2008, it was decided to admit Haggatt Hall to the 2008 top level'; barb08 (linha 27): 'Haggatt Hall readmitted on Feb 16, 2008'. A regra de 56be6d25 ('readmitted' não marca) não pegou
- BRB1-007 (media) C datas — 2019: ogol (cache da coleta, edição 141631): os 36 jogos têm o mesmo placar e a data 365 dias antes (ex.: Porey Springs 2-2 Brittons Hill em 2018-10-21; pacote 2019-10-21); Wikipedia en 2018-19 Barbados Premier League: 'The se
- BRB1-008 (media) C datas — 2011: Página: '[Mar 15 (postponed on Mar 6 due to clash with cricket matches)]', '[Mar 22 (postponed ...)]' e '[Mar 29 (postponed on Mar 8 due to incorrect marking of field]' (linhas 81, 84 e 97): o cabeçalho com texto não é l
- BRB1-009 (media) B punição — 2018: Página: '6.Rendezvous 16 1 4 11 22-67 -5 [-12] Relegated' e 'NB: Rendezvous 12 points deducted' (linhas 43-45); Wikipedia en 2018 Barbados Premier League: startpoints_REN=-12. A linha com pontos negativos não é lida | SU
- BRB1-010 (media) B classificação — 2016: A ordem da página contradiz os próprios pontos; a Wikipedia en (2016 Barbados Premier Division: team6=NOT, team7=BRI) e a soma dos jogos (pacote e ogol) dão Notre Dame 6º com 21 e Brittons Hill 7º com 20 | SUGESTÃO: Notr
- BRB1-011 (media) D artilheiros — 2002, 2011: 2002: a página dá 'Topscorers: Kenroy Skinner (Youth Milan) 7, John Parris 5, Ryan Lucas 5' (o pacote tem só 12 dos 72 jogos); 2011: RSSSF 12, Wikipedia en 13. Defeito comum (LCA1-003, ZAM1-012, VIN1-007). D-75: só com 2
- BRB1-012 (media) C jogos — 1999, 2000: Em 1999-2001 os empates iam aos pênaltis (2 pontos para quem ganha, 1 para quem perde: tabela de 2001, '13 2/ 0 1' = 43): esses jogos foram empates decididos nos pênaltis, não vitórias. O 'drw' some sem aviso (defeito co
- BRB1-013 (baixa) D autores — 2001 a 2011: Causas: 'own goal'/'og' derruba o jogo inteiro (ex.: 2004-0011 'Ryan Lucas 3, 36, 88, own goal 49'; 2007-0032; 2011-0003); o formato de 2001 'Nome N' = N gols (2001-0001 'Kirk Cox 4'); minuto escrito como placar ('3-1');
- BRB1-014 (baixa) C datas — 1999, 2000, 2003, 2004, 2024: Página de 2024 (linhas 72 e 83): '[date unknown, but played between Feb 22 and Mar 12]': a regra de intervalo de 56be6d25 não reconhece esse formato | SUGESTÃO: observação 'data provável dd/mm (a página põe ?)' nos 12, e
- BRB1-015 (baixa) C W.O. — 2000: Página: 'Paradise awd Spooners Hill [Spooners Hill dns]' (rodada 10): vitória do Paradise por W.O. | SUGESTÃO: W.O. para o Paradise (resultado_especial wo, observação 'o Spooners Hill não compareceu'); fonte: https://www
- BRB1-016 (baixa) B ajustes — 1966, 2003, 2005: As páginas não falam de punição: a de 1966 é 'reportedly' (pontos que não fecham com V/E/D) e as de 2003 e 2005 não têm nota | SUGESTÃO: observação 'os pontos da página não fecham com V/E/D; a página não explica', sem ch
- BRB1-017 (baixa) C rodada — 2000, 2003, 2004: A página de 2004 só numera as rodadas 1 a 4; a de 2003 dá 'Third Place Match [Jun 1]' sem rodada | SUGESTÃO: rodada vazia onde a página não dá; fonte: https://www.rsssf.org/tablesb/barb04.html ; mexer em: coleta/comum-co
- BRB1-018 (baixa) A formato — 1961, 1964, 1966, 1967, 2019: As páginas dão tabelas de liga ('Division 1 partial table', 'reportedly'); a final de 2019 é em 3 jogos ('First/Second/Third Leg' e 'Final Table') | SUGESTÃO: 'só a tabela; pontos corridos' e, em 2019, 'melhor de 3'; fon
- BRB1-019 (baixa) B conferência — 2019: O jogo não é a mais: os 12 clubes têm 22 jogos no pacote, e a 'Final Tables' da página (linhas 294-316) conta o 1-1 (Weymouth 22 12 5 5 52-19 41; Empire 22 15 4 3 44-23 49). O que diverge é a tabela intermediária 'Tables
- BRB1-020 (baixa) C mando — 2018: A página repete o mando (rodadas 2 e 10); o ogol dá o 2º como Silver Sands 1-6 Weymouth Wales em 20/05/2018 (https://www.ogol.com.br/jogo/2018-05-20-silver-sands-weymouth-wales/5892654) | SUGESTÃO: 2018-05-20 Silver Sand
- BRB1-021 (baixa) B classificação — 2020: A página tem a 'Table at abandonment' (linhas 14-28), igual à ordem calculada e à da Wikipedia en (2020 Barbados Premier League); só não foi lida | SUGESTÃO: ler a tabela da parada (fonte RSSSF); fonte: https://www.rsssf
- BRB1-022 (baixa) B rebaixados — 2003: A página de 2003 não diz quem caiu na 1ª (só 'Promoted: Beverley Hills and Eden Stars' na Division One); não achei 2ª fonte, e a regra é não marcar pela ausência | SUGESTÃO: deixar como está até achar fonte (Nation ou Ad
- BRB1-023 (baixa) C jogos — 2004: Página: 'Inferred Results [dates and home/away unknown; between Apr 10 and May 2]' (linha 103); a explicação está só no relatório. Os outros jogos de 2004 não desfazem a dúvida (Notre Dame x Ellerton e Gall Hill x Eden S

## 10. Arquivos e comandos

Código em `coleta/brb-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Barbados para data/coleta/brb-1/rsssf/: a lista de campeões |
| `clubes_brb.py` | Identidade dos clubes da 1ª divisão de Barbados: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Barbados (brb-1), uma por título, como na lista de campeões da RSSSF (tablesb/barbchamp.html, |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Barbados, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Barbados e grava o pacote em data/coleta/brb-1/pacote/ e o relatório em docs/coleta/brb-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Barbados nas páginas da RSSSF (data/coleta/brb-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Barbados não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/brb-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-brb-1/`.
- Pacote: `data/coleta/brb-1/pacote/`; relatório: `docs/coleta/brb-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/brb-1/baixar_rsssf.py
python coleta/brb-1/importar.py
python coleta/brb-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py brb-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

