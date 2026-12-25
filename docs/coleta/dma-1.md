# Campeonato Dominiquense (liga nacional de Dominica) — coleta de dados

Gerado por `python coleta/dma-1/importar.py`. Pacote em `data/coleta/dma-1/pacote/`.

**Edições:** 62, uma por título da liga nacional, como a lista de campeões da RSSSF (`domichamp.html`, 59 títulos de 1958 a 2026; 1985 dividido entre Kensborough United e Harlem Bombers, D-07), e 1975, 2017/18 e 2021, abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A). "Division I" até 1987 e "Premier League"/"Premiere Division" depois: o mesmo campeonato. O ano da lista é o ano em que a temporada termina; aqui a temporada leva o nome da página ("2001/02" é o "2002" da lista, "2009/10" é o "2010"; 2009 e 2009/10 são temporadas diferentes; "2020" é a página "2019/20", jogada em 2020). Ficam de fora os anos "unknown" (1950-57, 1960, 1982, 1984, 1990), 2022 ("not held": só a Patrick John's Cup), 1980 e 2010/11 (fora da lista), as copas, as divisões de baixo, a Intermediate, a All-Island, as ligas comunitárias e os playoffs de acesso e rebaixamento.

**Edições sem jogos (21) e com parte dos jogos (27):** sem página, só o campeão: 1961, 1981, 1983, 1985, 1989 e 1991 a 1996; página só com o campeão: 1958, 1959, 1976, 1998, 2003/04 e 2007/08; só a tabela: 1987, 1997, 2001 e 2001/02 (grupos e playoff final). Com parte dos jogos: os "Known results" de 1963 a 1979 (1966 é completo), os jogos soltos de 1962, 1968, 1975, 1986, 1999, 2000, 2002/03 e 2004/05, e 2005/06, 2006/07, 2009, 2009/10, 2011/12 e 2013/14.

**Fonte:** RSSSF (`data/coleta/dma-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/dma-1/clubes_dma.py` (Harlem United = Harlem Rovers = Harlem Bombers; Cedar United = Thunderbirds = Domfruit Rovers; Combermere SC = LIAT = Emeralds; Kensborough United = Antilles/RIC Kensbro; Bath Estate FC = Centre Bath Estate; Dublanc FC = Dublanc Strikers; South East FC = Sagicor South East; Portsmouth Bombers = Northern Concrete & Steel/LA Enterprises Bombers...).

**Pontos:** 2 por vitória até 1979; 3 de 1987 em diante (de 1980 a 1986 não há tabela).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1958 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Combermere SC | lista de campeões da RSSSF (domichamp.html) |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Arsenal (Dominica) | lista de campeões da RSSSF (domichamp.html) |
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Combermere SC | lista de campeões da RSSSF (domichamp.html) |
| 1962 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Arsenal (Dominica) | lista de campeões da RSSSF (domichamp.html) |
| 1963 | 8 | 19 (19) | 52 | 0 | 0 / 0 | Combermere SC | RSSSF (domi63) |
| 1964 | 5 | 14 (14) | 30 | 0 | 0 / 0 | Cedar United | RSSSF (domi64) |
| 1965 | 6 | 15 (15) | 50 | 0 | 0 / 0 | Spartans SC | RSSSF (domi65) |
| 1966 | 5 | 20 (20) | 101 | 0 | 1 / 0 | Cedar United | RSSSF (domi66) |
| 1967 | 7 | 39 (39) | 132 | 0 | 0 / 0 | Cedar United | RSSSF (domi67) |
| 1968 | 2 | 1 (1) | 6 | 0 | 0 / 0 | Cedar United | calculada (o único jogo da edição, na página da temporada) |
| 1969 | 8 | 18 (18) | 105 | 0 | 0 / 0 | Spartans SC | RSSSF (domi69) |
| 1970 | 7 | 19 (19) | 75 | 0 | 0 / 0 | Harlem United | RSSSF (domi70) |
| 1971 | 7 | 15 (15) | 65 | 0 | 0 / 0 | Celtic United | lista de campeões da RSSSF (domichamp.html) |
| 1972 | 6 | 12 (12) | 24 | 0 | 0 / 0 | Harlem United | RSSSF (domi72) |
| 1973 | 8 | 13 (13) | 51 | 0 | 0 / 0 | Harlem United | RSSSF (domi73) |
| 1974 | 9 | 32 (32) | 90 | 0 | 0 / 0 | Harlem United | RSSSF (domi74) |
| 1975 | 4 | 2 (2) | 5 | 0 | 0 / 0 | None | - |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Kensborough United | lista de campeões da RSSSF (domichamp.html) |
| 1977 | 7 | 23 (23) | 95 | 0 | 0 / 0 | Kensborough United | RSSSF (domi77) |
| 1978 | 7 | 13 (13) | 66 | 0 | 0 / 0 | Kensborough United | RSSSF (domi78) |
| 1979 | 7 | 18 (18) | 65 | 0 | 0 / 0 | Spartans SC | RSSSF (domi79) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Kensborough United e Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1986 | 2 | 1 (1) | 16 | 0 | 0 / 0 | Saints SC | lista de campeões da RSSSF (domichamp.html) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Guinness Stars | RSSSF (domi87, tabela parcial) |
| 1988 | 9 | 36 (36) | 105 | 0 | 1 / 0 | Kensborough United | RSSSF (domi88) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Potters United | lista de campeões da RSSSF (domichamp.html) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Black Rocks | lista de campeões da RSSSF (domichamp.html) |
| 1997 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | RSSSF (domi97) |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ACS Zebians | lista de campeões da RSSSF (domichamp.html) |
| 1999 | 3 | 2 (2) | 5 | 0 | 0 / 0 | Harlem United | RSSSF (domi99) |
| 2000 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 2001 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | RSSSF (domi01) |
| 2001/02 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Kubuli All Stars | RSSSF (domi02) |
| 2002/03 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 2003/04 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Harlem United | lista de campeões da RSSSF (domichamp.html) |
| 2004/05 | 8 | 1 (1) | 1 | 1 | 0 / 0 | Dublanc FC | RSSSF (domi05) |
| 2005/06 | 8 | 24 (24) | 70 | 0 | 0 / 0 | Harlem United | RSSSF (domi06, topo da tabela final) |
| 2006/07 | 8 | 17 (17) | 57 | 0 | 0 / 0 | South East FC | RSSSF (domi07, topo da tabela final) |
| 2007/08 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bath Estate FC | lista de campeões da RSSSF (domichamp.html) |
| 2009 | 7 | 8 (8) | 31 | 0 | 0 / 0 | Bath Estate FC | lista de campeões da RSSSF (domichamp.html) |
| 2009/10 | 8 | 22 (22) | 66 | 0 | 0 / 0 | Bath Estate FC | lista de campeões da RSSSF (domichamp.html) |
| 2011/12 | 8 | 24 (24) | 63 | 0 | 0 / 0 | Harlem United | RSSSF (domi2012) |
| 2012/13 | 9 | 72 (72) | 266 | 0 | 1 / 0 | Bath Estate FC | RSSSF (domi2013) |
| 2013/14 | 8 | 43 (43) | 163 | 0 | 0 / 0 | Portsmouth Bombers | RSSSF (domi2014) |
| 2014/15 | 8 | 56 (56) | 194 | 0 | 1 / 0 | Exodus FC | RSSSF (domi2015) |
| 2015/16 | 8 | 56 (56) | 200 | 0 | 1 / 0 | Dublanc FC | RSSSF (domi2016) |
| 2016/17 | 10 | 85 (85) | 317 | 0 | 1 / 0 | Dublanc FC | RSSSF (domi2017) |
| 2017/18 | 10 | 17 (17) | 75 | 0 | 1 / 0 | None | RSSSF (domi2018) |
| 2018/19 | 10 | 89 (89) | 295 | 0 | 0 / 1 | South East FC | RSSSF (domi2019) |
| 2020 | 10 | 90 (90) | 290 | 0 | 1 / 0 | South East FC | RSSSF (domi2020) |
| 2021 | 10 | 66 (66) | 201 | 0 | 0 / 0 | None | RSSSF (domi2021) |
| 2023 | 10 | 90 (90) | 342 | 0 | 1 / 0 | Dublanc FC | RSSSF (domi2023) |
| 2024 | 10 | 90 (90) | 437 | 0 | 1 / 0 | Dublanc FC | RSSSF (domi2024) |
| 2025 | 10 | 90 (90) | 439 | 0 | 1 / 0 | Dublanc FC | RSSSF (domi2025) |
| 2026 | 10 | 90 (90) | 396 | 0 | 1 / 0 | Dublanc FC | RSSSF (domi2026) |

## Conferência e correções, edição a edição

### 1958

- só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi58) não tem os jogos nem a tabela

### 1959

- só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi59) não tem os jogos nem a tabela

### 1961

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1962

- a página tem só o campeão ("Arsenals") e um jogo, "Known result (possibly part of 1962/3 season)": Blackburns 1-1 Combermere, em setembro, talvez já da temporada seguinte (fica em 1962, como a página)

### 1963

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos

### 1964

- "Combermere SC withdrew before start"; a página tem uma tabela de 16/10 ("Reported Table", que conta jogos que a página não traz) e só a linha do campeão na tabela final (Thunderbirds, 8 jogos, 13 pontos): a classificação é a tabela de 16/10
- vitória do mandante sem placar conhecido — Spartans SC Empire (Dominica) (1964-10-11)

### 1965

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- o empate sem placar "Blackburns drw Combermere" entra como empate sem placar conhecido (conta o empate, sem gols; revisão de 24/12, DMA1-002), e a tabela da página fecha com os jogos dos dois; a linha do Spartans na tabela tem 8 jogos e 5-3-1 (9 jogos), como os jogos lidos
- vitória do visitante sem placar conhecido — Dominica Grammar School Spartans SC (1965-10-21)
- empate sem placar conhecido — Blackburns (Dominica) Combermere SC (1965-10-21)

### 1966

- "Thunderbirds renamed Domfruit Rovers" (1965): o Cedar United

### 1967

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos
- "Celtic United o/w Domfruit Rovers": W.O. para o Domfruit Rovers (a tabela conta a vitória)
- W.O./pontos para o visitante — Celtic United Cedar United (1967-08-09)
- vitória do mandante sem placar conhecido — Cedar United Dominica Grammar School (s/d)
- vitória do visitante sem placar conhecido — Blackburns (Dominica) Combermere SC (s/d)

### 1968

- "After problems between the clubs and the Football Association only two clubs participated in Div. I": um jogo só (Cedar United 4-2 L.I.A.T., o Combermere); o 'Keep Fit' League, dos clubes que ficaram fora da liga oficial, fica de fora; a classificação vai pelo jogo: Cedar United 1º e Combermere SC 2º (o vice pela D-02, com a nota de que a página não o chama assim; DMA1-010)

### 1969

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos; a 1ª tabela ("Reported Table", 19/9) tem "various arithmetical inconsistencies" (a página)
- "Combermere SC renamed Emeralds SC"
- abandonado/suspenso, sem valer — Los Santos Combermere SC (1969-08-31): Santos walked off

### 1970

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos
- abandonado/suspenso, sem valer — Saints SC Harlem United (s/d): abandoned at 2-1
- vitória do mandante sem placar conhecido — Harlem United Combermere SC (s/d)

### 1971

- a página não tem tabela: "Champions: Celtic United [one point ahead of Spartans and Saints]"; a classificação é só o campeão
- abandonado/suspenso, sem valer — Spartans SC Celtic United (s/d): abandoned at 2-0 in 2nd half; replay not played

### 1972

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- a tabela da página dá 7-7 nos gols do Spartans; os jogos dão 7-6 (o erro é da tabela)
- abandonado/suspenso, sem valer — Saints SC Harlem United (s/d): to be replayed
- vitória do mandante sem placar conhecido — Harlem United Paragons (s/d)

### 1973

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- a tabela não fecha com os jogos em 4 clubes (Halcyon, Kensborough United, Saints e Paragons: um gol, ou um jogo que ela deixa de fora de um lado e conta do outro): erros da própria tabela; o vice é o Kensborough United, 2º no topo da tabela final ("Top Final Table")
- W.O./pontos para o mandante — Spartans SC Gutter Crowns (1973-08-30): abandoned at 1-0; G.C. walked off; awarded to Spartans

### 1974

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- Harlem Rovers x Spartans (21/7), abandonado com 3-1 ("awd"): a página não diz a quem os pontos foram dados; fica decidido fora de campo, sem placar e fora das somas (a tabela da página também não o conta)
- a tabela dos jogos conhecidos deixa de fora o "Harlem Rovers bt Potters United" (sem data); a tabela final da página tem só os 3 primeiros (Harlem Rovers, Kensborough United e Spartans): a classificação é a dos jogos conhecidos, com o campeão e o vice da tabela final no topo
- abandonado/suspenso, sem valer — Potters United Spartans SC (1974-07-22): abandoned at 0-4 in 80'; to be replayed
- decidido fora de campo — Harlem United Spartans SC (1974-07-21): abandoned at 3-1 in 60'
- vitória do mandante sem placar conhecido — Harlem United Potters United (s/d)
- vitória do mandante sem placar conhecido — Kensborough United Spartans SC (s/d)
- vitória do mandante sem placar conhecido — Kensborough United Spurs (s/d)

### 1975

- sem ocorrências

### 1976

- só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi76) não tem os jogos nem a tabela

### 1977

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- o Harlem Rovers saiu da liga depois do abandono de 4/9 (os 11 jogadores suspensos; o jogo foi dado ao Kensborough United); a página diz "matches Harlem Rovers presumably annulled", mas a tabela dela ainda os conta, e os jogos ficam
- a tabela não fecha com os jogos em 3 clubes (Kensborough United, Gutter Crowns/Potters United e Saints: um empate ou um jogo a mais ou a menos): erros da própria tabela; o campeão da lista e da página é o Kensborough United, 3º na tabela dos jogos conhecidos (o ACS Kens, outro clube, é o 1º dela)
- W.O./pontos para o mandante — Kensborough United Harlem United (1977-09-04): abandoned at 2-1 in 70'; Rovers walked off; awarded to Kensborough U.
- W.O./pontos para o mandante — Spartans SC Spurs (1977-09-06): awarded to Spartans; Spurs dns

### 1978

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos
- "Harlem Rovers renamed DCP Harlem Bombers"

### 1979

- Kensborough United x Harlem Bombers aparece duas vezes ("[Oct 21] Harlem Bombers 2-3 Kensborough United" e, sem data, "Kensborough United 3-2 Harlem Bombers", num turno único): fica o de 21/10
- a tabela dos jogos conhecidos não conta o Spartans 8-3 7up Potters; a classificação é a tabela final publicada ("Reported Final Table", 6 jogos por clube; a página avisa "total goal difference +2")
- corrigido — Kensborough United x Harlem United (None): o mesmo jogo de 21/10 (Harlem Bombers 2-3 Kensborough United) repetido com o mando trocado e sem data; as tabelas da página contam um só
- vitória do mandante sem placar conhecido — Saints SC Kensborough United (s/d)

### 1981

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1983

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1985

- título dividido entre Kensborough United e Harlem Bombers (lista da RSSSF: "(shared)"; D-07): o Kensborough United fica no campeão e o Harlem United (o Harlem Bombers) no co-campeão
- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1986

- a página tem só um jogo (Guinness Stars 15-1 Celtic United: os 6 gols de Earl White ficam no texto dos autores, sem os outros 9) e o campeão (Heineken Saints)

### 1987

- a tabela final dá só os jogos e os pontos de cada clube (o campeão, Guinness Stars, também 8-2-1); a página: "missing matches not played"
- o "Bottlers Saint Joseph" é o Kubuli All Stars, ligado pelo nome da vila e do patrocinador (D-215)
- só a tabela final da página (domi87), sem os jogos

### 1988

- a temporada completa (36 jogos); Guinness Stars x Saint Joseph (1/10) foi abandonado com 1-2 e o placar ficou ("result stood")
- o "Bottlers Saint Joseph" é o Kubuli All Stars, ligado pelo nome da vila e do patrocinador (D-215)

### 1989

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1991

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1992

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1993

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1994

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1995

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1996

- só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada

### 1997

- a página avisa: "the total goal difference is -3" (erro da tabela)
- só a tabela final da página (domi97), sem os jogos

### 1998

- o vice é o Pointe Michel ("runners-up were Point Michel"; o ACS Zebians foi campeão invicto)
- só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi98) não tem os jogos nem a tabela

### 1999

- a página tem só o último jogo do 1º turno, o da última rodada e a linha do campeão na tabela final; o vice (Superwoods United, de Dublanc) vem da tabela final, sem números; os outros 7 clubes aparecem só pelo nome e ficam fora da classificação

### 2000

- um jogo (Harlem Bombers 1-2 Dublanc Strikers) e o topo da tabela (os dois com 13 pontos)

### 2001

- só a tabela final da página (domi01), sem os jogos

### 2001/02

- a fase de grupos (dois grupos de 5) e o playoff final (6 clubes, "decided by end of January 2002"), só com as tabelas: a classificação é a tabela do playoff final e, depois, os outros 4 clubes dos grupos, por pontos; o St. Joseph, campeão do playoff, é o Kubuli All Stars da lista; o Strikers (Dublanc), 2º do grupo A, não está no playoff
- só a tabela final da página (domi02), sem os jogos

### 2002/03

- só o jogo de 29/12/2002 (Harlem United 2-0 ACS Zebians), que deu o título ao Harlem United ("Harlem United (Newtown) [aka Harlem Bombers] champions")

### 2003/04

- só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi04) não tem os jogos nem a tabela

### 2004/05

- a tabela final e um jogo (Dublanc 1-0 Bombers, 6/3/2005); o "Labour Bath Estate", rebaixado, é o Bath Estate FC (volta à 1ª divisão em 2006/07 como 4D Bath Estate)

### 2005/06

- duas tabelas do meio do campeonato (a 1ª com "2 more goals scored than conceded"; a 2ª sem os gols) e o topo da tabela final (Harlem United 14 9-2-3 29 pontos, Indian River Inn Bombers 14 8-4-2 28): os dois ficam no alto com os números do topo da tabela final e os outros 6 com os da 2ª tabela, com a nota (DMA1-006); Harlem U. x Itassi não foi jogado ("n/p")
- não jogado — Harlem United Itassi (2006-01-21)

### 2006/07

- dois jogos abandonados, sem valer (ACS Zebbians x Fone Shack Bombers, com 1-0, e Harlem United x Fone Shack Bombers, por falta de segurança); o topo da tabela final tem só o campeão (Sagicor South East United, 31 pontos), o vice (Fone Shack Bombers United, 14 jogos e 29 pontos), o 7º (Cable&Wireless Pointe Michel, 14 jogos) e o 8º, o ACS Zebbians, rebaixado (14 jogos, "[1 pt behind]"): a classificação é esse topo, com as posições da página (DMA1-001, DMA1-006)
- os jogos de fevereiro e março vêm só com a data, sem rodada (o "Round 7" fica só sobre os de 25 e 26/11; DMA1-008)
- abandonado/suspenso, sem valer — ACS Zebians Portsmouth Bombers (s/d): abandoned at 1-0 in 64'; data entre 14/10/2006 e 15/10/2006 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Harlem United Portsmouth Bombers (2006-11-19): abandoned due to lack of security
- vitória do visitante sem placar conhecido — Bath Estate FC Portsmouth Bombers (s/d)

### 2007/08

- a página tem só o campeão e "Relegated: RIC Kensbro": o Kensborough United entra no fim da classificação, sem números, como rebaixado (DMA1-001)
- só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi08) não tem os jogos nem a tabela

### 2009

- a página tem parte dos jogos (de fevereiro a maio de 2009), sem tabela: "Champions: Bath Estate"; "Bath Estate won 2 matches; Sagicor drew 1 match" (25 e 26/4) fica de fora, sem os adversários

### 2009/10

- o Harlem United x Quick Zone Icons de 21/2 (3-0 em campo) foi dado ao Quick Zone Icons ("Harlem used ineligible player"); Bath Estate x Quick Zone Icons (3/10) foi abandonado com 4-1; dois "bt" sem o adversário ("Quick Zone Icons bt [?]", "Dublanc Strikers bt [?]") ficam de fora; campeão Bath Estate e vice Harlem United (a página: "Top of Table (May 6)" só com os nomes e "Runners-up"): a classificação é só os dois, sem números (a tabela de outubro, depois de 3 rodadas, não é a final; DMA1-006)
- o "Starrin and Sons St. Joseph" é o Kubuli All Stars, ligado pelo nome da vila e do patrocinador (D-215)
- abandonado/suspenso, sem valer — Bath Estate FC Aicons FC (2009-10-03): abandoned at 4-1 prematurely minutes before the first half
- decidido fora de campo — Harlem United Aicons FC (2010-02-21): awarded to Icons; originally 3-0, Harlem used ineligible player

### 2011/12

- a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos ("[*] missing goals of one match": os "bt", sem placar); "Harlem United bt Wacky Rollers [reported 3-1 in Oct 2011 but apparently not valid for league]"
- vitória do mandante sem placar conhecido — Harlem United Wacky Rollers (s/d)
- vitória do mandante sem placar conhecido — Bath Estate FC Aicons FC (s/d)

### 2012/13

- mando do ogol (o cache da coleta): o ogol põe cada par uma vez em casa de cada um, e os jogos que ele tem ao contrário da ordem da página trocam de mando, com a observação (a Dominica News Online confirma o Bath Estate 5-1 Pointe Michel de 26/11/2012 "at Poree in Pointe Michel"; DMA1-011); nas outras edições o mando é o da ordem da página (nominal)
- mando do ogol (edição 65759, cache da coleta): 22 jogos com o mando trocado em relação à ordem da página (DMA1-011)

### 2013/14

- a página tem os jogos das 9 primeiras rodadas e parte das outras 5 (os outros vêm com "-", sem placar) e a tabela depois da 9ª rodada; da tabela final, só os dois primeiros (Northern Concrete & Steel Bombers, campeão em 23/2, e Exodus): a classificação é a tabela da 9ª rodada, com o campeão e o vice no topo
- Bombers x Bath Estate (31/8) foi abandonado com 3-0 e o placar ficou ("result apparently stood")
- decidido fora de campo — Bath Estate FC Aicons FC (2013-09-22): awarded 3-0; originally 1-1
- decidido fora de campo — Aicons FC South East FC (2013-10-05): awarded 0-3; originally 1-0
- abandonado/suspenso, sem valer — Dublanc FC Portsmouth Bombers (2013-10-05): abandoned at 0-2 at half-time due to thunderstorm

### 2014/15

- decidido fora de campo — Harlem United Portsmouth Bombers (2015-02-07): awarded 3-0, Bombers defaulted
- decidido fora de campo — Aicons FC South East FC (2015-02-07): awarded 0-3, Aicons defaulted
- decidido fora de campo — Bath Estate FC Exodus FC (2015-03-01): awarded 3-0, Exodus defaulted

### 2015/16

- o Aicons desistiu no returno ("all remaining matches awarded 0-3 against them"); Harlem United x Bath Estate foi abandonado com 4-0 e o placar ficou ("result stood")
- decidido fora de campo — Bath Estate FC Aicons FC (2015-11-21): awarded 3-0, Aicons dns
- decidido fora de campo — Middleham United Aicons FC (2016-01-23): awarded 3-0, Aicons dns
- decidido fora de campo — Aicons FC Exodus FC (2016-01-31): awarded 0-3
- decidido fora de campo — Aicons FC Dublanc FC (2016-02-13): awarded 0-3
- decidido fora de campo — Aicons FC Portsmouth Bombers (2016-02-20): awarded 0-3
- decidido fora de campo — Middleham United Exodus FC (2016-02-27): awarded 0-3, Signman dns
- decidido fora de campo — Aicons FC South East FC (2016-02-28): awarded 0-3

### 2016/17

- o empate sem placar "South East drw Exodus" (16ª rodada) entra como empate sem placar conhecido (conta o empate, sem gols; revisão de 24/12, DMA1-002): a tabela da página ("based on known results") fecha com os jogos
- o Kensbro foi suspenso depois de três W.O. seguidos e perdeu os outros jogos por W.O. ("awarded 3-0"); Pointe Michel x Bombers (7/1) não foi jogado ("postponed due to colour clash uniforms") e depois foi dado ao Pointe Michel
- corrigido — Pointe Michel FC x Portsmouth Bombers (2017-01-07): o jogo adiado de 07/01 é o mesmo que a página dá ao Pointe Michel em 12/02 (awd 3-0): fica um registro só (RC5-190)
- decidido fora de campo — Dublanc FC Kensborough United (2016-09-03): awarded 3-0, Kensbro dns
- decidido fora de campo — Exodus FC Kensborough United (2016-09-25): awarded 3-0, Kensbro dns
- decidido fora de campo — South East FC Kensborough United (2016-11-11): awarded 3-0, Kensbro dns
- decidido fora de campo — Kensborough United 1-0 Bath Estate FC (2016-11-20): awarded 0-3; originally 1-0 but Kensbro fielded a number of ineligible players
- decidido fora de campo — Pointe Michel FC Middleham United (2016-11-26): awarded 3-0; originally 1-3 but Middleham fielded five unregistered players
- decidido fora de campo — Pointe Michel FC Portsmouth Bombers (2017-02-12): awarded 3-0; Bombers dns
- empate sem placar conhecido — South East FC Exodus FC (2017-01-14)
- decidido fora de campo — Kensborough United Harlem United (2017-01-15): awarded 0-3; Kensbro dns
- decidido fora de campo — Dublanc FC Kensborough United (2017-01-20): awarded 3-0; Kensbro dns
- decidido fora de campo — Bath Estate FC Wacky Rollers (2017-01-21): awarded 3-0; Wacky Rollers dns
- decidido fora de campo — Harlem United Middleham United (2017-02-12): awarded 3-0; Middleham dns
- decidido fora de campo — Kensborough United Pointe Michel FC (2017-01-28): awarded 0-3; Kensbro dns

### 2017/18

- campeonato abandonado depois de 4 rodadas (os estragos do furacão Maria): a classificação é a tabela da página; o "[C]" da tabela marca o campeão anterior (Dublanc), não um título

### 2018/19

- a tabela final não fecha com os jogos em 9 clubes, todos nos gols dos "bt"/"lt" (a página diz só quem venceu; a tabela conta os gols, que não se sabem); os dois empates sem placar ("Exodus drw Wacky Rollers" e "South East drw Bath Estate") entram como empate sem placar conhecido (contam o empate, sem gols; revisão de 24/12, DMA1-002)
- 4 jogos com a data com interrogação na página ("[Sep 2?]", "[Sep 16?]", "[Sep 22?]", "[Sep 29?]") ficam sem data (a data incerta não vale, RC5-059), com a data provável na observação; o ogol dá as mesmas datas (DMA1-007)
- Wacky Rollers x Bath Estate não foi jogado ("presumably not refixtured"): os dois ficam com 17 jogos; Soca Strikers x Harlem United (16/2) foi abandonado com 2-1 e completado em 28/3 (fica o placar final, 2-1)
- tabela publicada x jogos — domi2019:20: South East FC tabela [18, 13, 2, 3, 55, 18] jogos [18, 13, 2, 3, 42, 15] — a diferença vem de South East FC x Mahaut Soca Strikers (2018-09-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Dublanc FC tabela [18, 12, 3, 3, 44, 16] jogos [18, 12, 3, 3, 40, 16] — a diferença vem de Mahaut Soca Strikers x Dublanc FC (2018-09-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Portsmouth Bombers tabela [18, 12, 2, 4, 49, 20] jogos [18, 12, 2, 4, 46, 18] — a diferença vem de Portsmouth Bombers x Pointe Michel FC (2018-09-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Pointe Michel FC tabela [18, 9, 1, 8, 36, 41] jogos [18, 9, 1, 8, 31, 40] — a diferença vem de Portsmouth Bombers x Pointe Michel FC (2018-09-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Bath Estate FC tabela [17, 8, 3, 6, 33, 21] jogos [17, 8, 3, 6, 26, 20] — a diferença vem de Bath Estate FC x Exodus FC (2018-09-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Mahaut Soca Strikers tabela [18, 6, 2, 10, 21, 36] jogos [18, 6, 2, 10, 19, 28] — a diferença vem de Mahaut Soca Strikers x Dublanc FC (2018-09-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Exodus FC tabela [18, 4, 3, 11, 18, 43] jogos [18, 4, 3, 11, 17, 34] — a diferença vem de Bath Estate FC x Exodus FC (2018-09-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Middleham United tabela [18, 3, 2, 13, 21, 45] jogos [18, 3, 2, 13, 19, 44] — a diferença vem de Wacky Rollers x Middleham United (2018-09-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — domi2019:20: Wacky Rollers tabela [17, 1, 1, 15, 14, 67] jogos [17, 1, 1, 15, 11, 52] — a diferença vem de Wacky Rollers x Middleham United (2018-09-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- empate sem placar conhecido — Exodus FC Wacky Rollers (s/d)
- vitória do visitante sem placar conhecido — Portsmouth Bombers Pointe Michel FC (2018-09-08)
- vitória do mandante sem placar conhecido — Bath Estate FC Exodus FC (2018-09-08)
- vitória do visitante sem placar conhecido — Wacky Rollers Middleham United (2018-09-09)
- vitória do visitante sem placar conhecido — Mahaut Soca Strikers Dublanc FC (2018-09-09)
- vitória do mandante sem placar conhecido — South East FC Mahaut Soca Strikers (2018-09-15)
- vitória do mandante sem placar conhecido — Pointe Michel FC Wacky Rollers (s/d)
- empate sem placar conhecido — South East FC Bath Estate FC (2018-09-22)
- vitória do mandante sem placar conhecido — Dublanc FC Wacky Rollers (s/d)
- vitória do mandante sem placar conhecido — South East FC Wacky Rollers (s/d)
- vitória do mandante sem placar conhecido — Portsmouth Bombers Exodus FC (2018-09-30)
- decidido fora de campo — Harlem United Wacky Rollers (2018-10-06): awarded 3-0, Wacky Rollers dns
- decidido fora de campo — Mahaut Soca Strikers Harlem United (2018-11-24): awarded 0-3, Mahaut dns
- decidido fora de campo — Bath Estate FC Mahaut Soca Strikers (2018-12-09): awarded 3-0; Mahaut dns
- decidido fora de campo — Bath Estate FC Exodus FC (2019-01-20): awarded 0-3; originally 1-0, Bath Estate fielded ineligible player
- decidido fora de campo — Portsmouth Bombers Wacky Rollers (2019-04-06): awarded 3-0, Wacky Rollers dns

### 2020

- a página "2019/20" ("Premier League 2020", de janeiro a outubro de 2020, com a parada da covid-19); aqui "2020", como a lista
- decidido fora de campo — South East FC Exodus FC (2020-01-24): awarded 3-0, Exodus dns
- decidido fora de campo — Pointe Michel FC Exodus FC (2020-03-07): awarded 3-0, Exodus dns
- decidido fora de campo — Exodus FC East Central FC (2020-03-15): awarded 0-3, Exodus dns
- decidido fora de campo — Exodus FC Dublanc FC (2020-09-05): awarded 0-3, Exodus dns
- decidido fora de campo — Exodus FC Pointe Michel FC (2020-09-18): awarded 0-3, Exodus showed late
- decidido fora de campo — East Central FC Exodus FC (2020-09-26): awarded 3-0, Exodus dns

### 2021

- campeonato abandonado (lista: "abandoned"): a classificação é a tabela da parada ("Table at abandonment"); o "[C]" da tabela marca o campeão anterior (Sagicor South East), não o de 2021
- decidido fora de campo — Portsmouth Bombers LA Stars (2021-04-09): awarded 0-3; originally 1-0, Bombers fielded a suspended player
- decidido fora de campo — Middleham United LA Stars (2021-03-13): awarded 3-0, originally 2-4; LA Stars fielded ineligible player
- abandonado/suspenso, sem valer — WE United Pointe Michel FC (2021-06-25): abandoned at 1-0 at half-time due to inclement weather

### 2023

- decidido fora de campo — LA Stars Middleham United (2023-07-12): awarded 3-0; abandoned at 1-1 in 42'
- decidido fora de campo — Portsmouth Bombers Bath Estate FC (2023-08-27): awarded 3-0, Bath Estate forfeited

### 2024

- decidido fora de campo — South East FC Pointe Michel FC (2024-08-09): awarded 0-3, originally 1-0

### 2025

- DS FC x Bombers (julho) foi abandonado com 0-5 e o placar ficou ("result apparently stood")
- decidido fora de campo — Pointe Michel FC DS FC (2025-08-10): awarded 3-0, DS could not field a team
- decidido fora de campo — Mahaut Soca Strikers DS FC (2025-08-22): awarded 3-0, DS forfeited
- decidido fora de campo — Portsmouth Bombers Pointe Michel FC (2025-08-26): awarded 3-0, Pointe Michel forfeited

### 2026

- Harlem United x WE United (18/6) foi abandonado (falta de luz) e depois dado ao Harlem United (3-0, 1/7): um registro só, o de 1/7, com a observação do abandono (DMA1-009)
- corrigido — Harlem United x WE United (2026-06-18): o jogo de 18/06, abandonado por falta de luz, é o mesmo que a página dá ao Harlem United em 01/07 (awd 3-0): fica um registro só (DMA1-009)
- decidido fora de campo — Harlem United WE United (2026-07-01): awarded 3-0; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — Portsmouth Bombers Middleham United (2026-09-09): awarded 3-0, Middleham dns

