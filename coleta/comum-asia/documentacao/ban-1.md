# Campeonato Bangladês (`ban-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/ban-1/pacote/`, do código `coleta/ban-1/` e do relatório `docs/coleta/ban-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 71, de 1948 a 2025/26; 38 sem jogos.
- **Jogos:** 3421 (3410 com placar); **gols:** 9887; **gols com autor:** 2878 (29%); **cartões:** 0.
- **Clubes:** 55; **artilheiros:** 11 edições com artilheiro (12 linhas, com empates).
- **Classificação final:** 43 edições; **tabelas publicadas guardadas para conferência:** 538 linhas.
- **No banco:** ainda não; **último commit do pacote:** b7e5bbae.
- **Observação da competição:** a liga de Dhaka de 1948 a 2005 (Dhaka First Division League até 1991/92, Dhaka Premier Division League de 1993 em diante; a 1ª divisão do país, com os anos do Paquistão Oriental) e a liga nacional desde 2007 (B.League, Bangladesh League, Bangladesh Premier League, Bangladesh Football League): a contagem oficial de 69 títulos; de 1949 a 1983 quase só os campeões

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 71. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1948 a 2025/26, a contagem oficial de 69 títulos da RSSSF e da Wikipédia): a liga de Dhaka de 1948 a 2005 (53 edições, contada como a 1ª divisão do país, com os anos do Paquistão Oriental, 1948 a 1970; First Division até 1991/92, Premier Division de 1993 em diante) e a liga nacional de 2007 a 2025/26 (18 edições: B.League, Bangladesh League, Bangladesh Premier League e Bangladesh Football League). 1972 e 2020 (abandonadas) entram sem campeão. A temporada é a da lista de campeões da RSSSF (`bangchamp.html`): um ano quando a liga coube num ano civil ("2012", "2019"...), dois quando passou a virada; a "2004/05" da lista é a 2005 (jogada de maio a setembro de 2005). Campeão e vice: a lista da RSSSF (o vice de 1962 pela tabela). Títulos: Mohammedan de Dhaka 20, Abahani de Dhaka 17, Dhaka Wanderers 7, Bashundhara Kings 6, Team BJMC 5, Victoria SC 3, Dhanmondi SC 3, Muktijoddha Sangsad KC 2, Brothers Union 2, EP Gymkhana 1, BG Press 1, Azad SC 1, Sheikh Russel KC 1.

**Fontes:** RSSSF (`data/coleta/ban-1/rsssf/`, pasta `tablesb/`: a lista de campeões e as páginas das temporadas, com a tabela e as rodadas com as datas; autores em 2008/09 e 2009/10); ogol (competição "liga-bangladexe", jogos de 2008/09 em diante, menos 2011/12 e 2016; `data/coleta/ban-1/ogol/` e `data/cache/ogol-ban-1/`); Wikipédia em inglês (a lista de campeões, os artigos das temporadas da liga nacional, em `wikipedia/temporadas/`, e da liga de Dhaka, em `wikipedia/dhaka/`, com as fichas dos jogos de 1962 a 1966 e 1969 e a matriz de resultados de 1997/98, 2003/04, 2005 e de 2016 em diante; os artigos dos clubes, em `wikipedia/clubes/`).

**Clubes:** 55, todos de Bangladesh. Nome do artigo da Wikipédia em inglês, sem o "Limited" e sem o patrocinador; os de mesmo nome em cidades diferentes levam a cidade: Abahani de Dhaka, Abahani de Chittagong e Abahani de Khulna; Mohammedan de Dhaka e Mohammedan de Chittagong (o Mohammedan de Calcutá, da Índia, é outro). Identidade pela regra D-29 a (motivos no `coleta/ban-1/clubes_ban.py`): Abahani de Dhaka = Abahani Krira Chakra (1972, a reorganização do Iqbal SC) = Abahani Ltd.; Dhanmondi SC = Dhanmondi Club (1962) = Lt. Sheikh Jamal Dhanmondi Club (2010) = Dhanmondi Sports Club (2026); Team BJMC = EPIDC = BIDC/BJIC (a RSSSF soma os 5 títulos); Bangladesh Police = Police AC; PWD SC = B.P.W.D.; BG Press = Bengal Government Press = EGP Press; Bangladesh Railway = East Bengal Railway = P.E. Railway; Border Guard Bangladesh = East Pakistan Rifles; Adamjee SSC = Adamjee Jute Mills; Fakirerpool YMC = Fakirerpool SC; Mirpur Chalantika = Chalantika KC; AFC Uttara = Azampur FC Uttara.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; vitória sem o placar ("bt": `vit_m`, sem gols; 2002 e 2003/04), empate sem o placar ("drw", "draw": `emp`; 2000 e 1997/98) e W.O. das fichas da Wikipédia (o adversário não compareceu: `wo_m`; 1962 a 1964), sem placar, contando na tabela (regra comum de 02/01/2027); jogo abandonado e repetido: fica o repetido; jogos do clube que desistiu e saiu da tabela (1962, 1963) ficam de fora; a derrota dada aos dois (2001) fica sem placar. Jogos: a RSSSF; o ogol confere e completa o 2º turno de 2010/11 (conferido com o transfermarkt) (o ogol junta os dois Mohammedan num clube só de 2008/09 a 2010/11: qual é qual sai da RSSSF, `fontes._mohammedan`); a Wikipédia nas fichas dos anos 60 e na 1ª fase de 1997/98. O mando: o da lista da RSSSF; onde a matriz da Wikipédia tem os dois jogos do par, o mando sai dela. Classificação: a tabela final da RSSSF (ou da Wikipédia), com o campeão em cima; nas temporadas em fases, cada clube com a linha da última fase em que jogou, na ordem da posição da RSSSF; em 1964 a 1966, a tabela calculada dos jogos. Pontos por vitória tirados da tabela: 2 até 1983 e de 1987 a 1994, 3 de 1984 a 1986 e de 1995 em diante; de 2000 a 2002 o empate era decidido nos pênaltis (3, 2 e 1 pontos; o ponto a mais da vitória nos pênaltis fica em `ajuste_pontos`). Artilheiro: a soma dos gols com autor quando todos os jogos estão e ao menos 95% dos gols têm autor e a Wikipédia confere (2008/09 e 2009/10; D-75); nas outras, a lista quando a RSSSF e a Wikipédia dão o mesmo nome e os mesmos gols (`explicacoes.ARTILHEIRO`: 1987, 1989/90, 1993, 1995, 1997/98, 2001, 2002, 2003/04 e 2007). As grafias do mesmo jogador num nome só (`explicacoes.GRAFIA_AUTOR` e `GRAFIA_AUTOR_ED`: no mesmo clube e temporada, e entre temporadas seguidas no mesmo clube, D-313). Rebaixado: o marcado na tabela, conferido contra a temporada seguinte e corrigido por prova (`explicacoes.REBAIXAMENTO`: 1999 Fakirerpool e Mirpur Chalantika, pela nota da RSSSF depois da repescagem; 2016 Feni e Uttar Baridhara, rebaixados pela BFF; 1991/92, os 10 de baixo, pela reforma de 1993, D-113 e D-290; 1989/90 Dhaka Wanderers sem a marca, salvo pela ampliação da liga, D-319). Em 1999, o Fakirerpool fica em 9º e o Brothers Union em 8º pela posição final da RSSSF (`explicacoes.POSICAO_FINAL`).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 25.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 1997/98, 1999.
- **Edições sem tabela para conferir** (44): 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988/89, 1989/90, 1991/92, 1993, 1994, 1995, 1996.
- **Edições com menos jogos que o esperado:** 1969 (121 de 124), 1991/92 (1 de 190), 1997/98 (106 de 110), 1999 (74 de 72), 2005 (91 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 778 | 100% | 0% | 0% | 0% | 0% | 1% | 81% | 0.0 |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 100% | 0.0 |
| 1990s | 7 | 181 | 34% | 0% | 40% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 8 | 778 | 99% | 0% | 97% | 0% | 0% | 0% | 33% | 0.0 |
| 2010s | 8 | 979 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 704 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1948: 9 clubes
- 1949 a 1961:  clubes
- 1962: 13 clubes
- 1963 a 1965: 12 clubes
- 1966: 13 clubes
- 1967 a 1968:  clubes
- 1969: 12 clubes
- 1970 a 1983:  clubes
- 1984: 17 clubes
- 1985 a 1988/89: 16 clubes
- 1989/90: 18 clubes
- 1991/92: 20 clubes
- 1993 a 2005: 10 clubes
- 2007 a 2008/09: 11 clubes
- 2009/10: 13 clubes
- 2010/11: 12 clubes
- 2012: 11 clubes
- 2012/13: 9 clubes
- 2013/14: 10 clubes
- 2015: 11 clubes
- 2016 a 2017/18: 12 clubes
- 2019 a 2021: 13 clubes
- 2022: 12 clubes
- 2022/23: 11 clubes
- 2023/24 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1948 a 1961: 
- 1962 a 1966: 2
- 1967 a 1968: 
- 1969: 2
- 1970 a 1983: 
- 1984 a 1986: 3
- 1987 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1948 a 1991/92: Dhaka First Division League <ano>
- 1993 a 2005: Dhaka Premier Division League <ano>
- 2007 a 2008/09: B.League <ano>
- 2009/10 a 2010/11: Bangladesh League <ano>
- 2012 a 2024/25: Bangladesh Premier League <ano>
- 2025/26: Bangladesh Football League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1948: pontos corridos, 9 clubes (só a lista dos clubes e o campeão)
- 1949 a 1961: pontos corridos (sem a tabela: só o campeão)
- 1962: pontos corridos, 13 clubes
- 1963 a 1965: pontos corridos, 12 clubes
- 1966: pontos corridos, 13 clubes
- 1967 a 1968: pontos corridos (sem a tabela: só o campeão)
- 1969: pontos corridos, 12 clubes (jogos incompletos)
- 1970 a 1983: pontos corridos (sem a tabela: só o campeão)
- 1984: primeira fase em turno único (17 clubes) e depois grupos do título e do rebaixamento com os pontos acumulados (sem jogos: só a tabela final, que soma as fases)
- 1985 a 1986: primeira fase em turno único (16 clubes) e depois grupos do título e do rebaixamento com os pontos acumulados (sem jogos: só a tabela final, que soma as fases)
- 1987: pontos corridos, 16 clubes (sem jogos: só a tabela final), com desempate do título
- 1988/89: primeira fase em turno único (16 clubes) e depois grupos do título e do rebaixamento com os pontos acumulados (sem jogos: só a tabela final, que soma as fases)
- 1989/90: pontos corridos, 18 clubes (sem jogos: só a tabela final)
- 1991/92: pontos corridos, 20 clubes (jogos incompletos)
- 1993 a 1996: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1997/98: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira
- 1999: primeira fase em turno único (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira
- 2000 a 2001: primeira fase em turno único (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira, e fase final nas duas pontas, de novo com os pontos acumulados
- 2002: primeira fase em turno único (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira
- 2003/04: pontos corridos, 10 clubes
- 2005: pontos corridos, 10 clubes, com desempate do título
- 2007 a 2008/09: pontos corridos, 11 clubes
- 2009/10: pontos corridos, 13 clubes
- 2010/11: pontos corridos, 12 clubes
- 2012: pontos corridos, 11 clubes
- 2012/13: pontos corridos, 9 clubes
- 2013/14: pontos corridos, 10 clubes
- 2015: pontos corridos, 11 clubes
- 2016 a 2017/18: pontos corridos, 12 clubes
- 2019: pontos corridos, 13 clubes
- 2020: pontos corridos, 13 clubes (abandonada)
- 2021: pontos corridos, 13 clubes
- 2022: pontos corridos, 12 clubes
- 2022/23: pontos corridos, 11 clubes
- 2023/24 a 2025/26: pontos corridos, 10 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1987: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1997/98: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 1999: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2000: Primeira fase (liga); Segunda fase (grupos, 2 grupos); Fase final (grupos, 2 grupos)
- 2001: Primeira fase (liga); Segunda fase (grupos, 2 grupos); Fase final (grupos, 1 grupos)
- 2002: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2005: Liga (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 37 edições
- Wikipédia: 3 edições
- jogos: 3 edições

**Observações das edições:**

- 1948: a RSSSF só tem a lista dos 9 participantes; o campeão (Victoria) e o vice (Wari Club) pela lista de campeões
- 1953: sem vice: a lista de campeões da Wikipédia en dá o Azad como vice, mas é uma fonte só (a lista da RSSSF não tem o vice de 1953; a Wikipédia bn só lista os campeões)
- 1954: sem vice: a lista de campeões da Wikipédia en dá o EBG Press como vice, mas é uma fonte só (a lista da RSSSF não tem o vice de 1954; a Wikipédia bn só lista os campeões)
- 1960: vice: o Victoria, pela lista da RSSSF; a lista de campeões da Wikipédia en dá o Mohammedan, e não há uma 3ª fonte (a Wikipédia bn só lista os campeões)
- 1962: jogos de 60 minutos (Wikipédia); o East Pakistan Rifles desistiu depois de 8 jogos; Border Guard Bangladesh desistiu no meio da liga e não está na tabela da Wikipédia: os 10 jogos dele ficam de fora (anulados); 1 ficha(s) sem placar nem vencedor ficam de fora: 1962-06-19 Azad SC x PWD SC; jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores; vice: a lista da RSSSF dá o Mohammedan, mas a tabela da Wikipédia (do Pakistan Observer, que fecha com as fichas dos jogos) tem o Dhaka Wanderers em 2º com 35 pontos e o Mohammedan em 3º com 34, e a lista de campeões da Wikipédia também dá o Dhaka Wanderers
- 1963: Victoria SC desistiu no meio da liga e não está na tabela da Wikipédia: os 19 jogos dele ficam de fora (anulados); a ficha de 1963-06-05 (Victoria 1–0 Rest XI) fica de fora: o jogo beneficente do campeão contra uma seleção dos outros clubes; a ficha de 1963-06-05 (Victoria 1–0 Rest XI) fica de fora: o jogo beneficente do campeão contra uma seleção dos outros clubes; jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores
- 1964: nem a RSSSF nem a Wikipédia têm a tabela: a classificação é a tabela calculada dos jogos das fichas (2 pontos por vitória), com o campeão e o vice da lista em cima; 4 ficha(s) sem placar nem vencedor ficam de fora: 1964-06-03 Wari Club x Dhaka Central Jail (W.O.); 1964-07-11 Fire Service AC x Bangladesh Police (abandonado); 1964-07-17 Dhaka Wanderers x PWD SC (abandonado); 1964-07-22 PWD SC x Azad SC (abandonado); jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores
- 1965: nem a RSSSF nem a Wikipédia têm a tabela: a classificação é a tabela calculada dos jogos das fichas (2 pontos por vitória), com o campeão e o vice da lista em cima; jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores
- 1966: nem a RSSSF nem a Wikipédia têm a tabela: a classificação é a tabela calculada dos jogos das fichas (2 pontos por vitória), com o campeão e o vice da lista em cima; 2 ficha(s) sem placar nem vencedor ficam de fora: 1966-09-08 Team BJMC x BG Press (abandonado); ? Mohammedan de Dhaka x Victoria SC (W.O.); 4 jogo(s) abandonado(s) e repetido(s) depois: fica o jogo repetido; a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário; a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário; a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário; a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário; jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores
- 1969: a tabela da Wikipédia (124 jogos) não fecha com as 121 fichas do mesmo artigo: faltam fichas de alguns jogos e há diferenças de placar em 11 clubes (o Mohammedan, 19-1-0 e 107-15 na tabela, 18-2-0 e 101-14 nas fichas); ficam as duas como estão, a classificação pela tabela; jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores
- 1972: sem campeão: abandonada (RSSSF: "abandoned"; nenhuma fonte tem a tabela nem os jogos); a classificação é a tabela no momento do abandono
- 1973: a lista da RSSSF dá três vices empatados (Abahani, Mohammedan e Dhaka Wanderers): o vice fica vazio
- 1981: a lista da RSSSF não tem o vice ("not decided")
- 1984: a 1ª fase em turno único (16 rodadas, 17 clubes) e depois os 8 primeiros num turno único pelo título ("Super Eight") e os 4 últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final, com as três partes
- 1985: a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros num turno único pelo título e os 4 últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final
- 1986: a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros num turno único pelo título e os 4 últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final; o Brothers Union perdeu 1 ponto por indisciplina (RSSSF: "1 point deducted for disciplinary reasons"); Brothers Union: -1 ponto(s) na tabela (RSSSF; punição ou bônus); correção na página da RSSSF: a posição do Dhanmondi Club na tabela está como "19." (é a 10ª: a "Single Round League" vai do 9º ao 12º); correção na página da RSSSF: a posição do East End Club na tabela está como "10." (é a 16ª, a última da "Relegation League", do 13º ao 16º)
- 1987: turno único (15 rodadas, 16 clubes, de 13/05 a 10/09/1987); Abahani e Mohammedan empataram em 27 pontos e jogaram o desempate do título: o jogo do título de 09/09/1987 (0-0) foi anulado: os dois clubes se recusaram a jogar a prorrogação e se declararam campeões juntos; a federação e o comitê da liga não aceitaram, suspenderam os dois capitães por um ano e mandaram repetir o jogo de portões fechados (RSSSF); fica só o jogo extra de 26/10/1987; correção na página da RSSSF: o colchete dos autores do jogo extra do título abre com "{"
- 1988/89: a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros no grupo do título, com os pontos acumulados; os 8 últimos pararam (RSSSF: "the bottom-8 were finished after the regular season"; ninguém caiu); a RSSSF só tem a tabela final
- 1989/90: turno único (17 rodadas, 18 clubes), jogado de 26/01 a 19/04/1990 (Wikipédia); o Dhaka Wanderers e o Sadharan Bima perderam 1 ponto cada por combinar o resultado (2-2) do jogo entre eles (RSSSF: "1 point deducted for fixing the result"); Sadharan Bima CSC: -1 ponto(s) na tabela (RSSSF; punição ou bônus); Dhaka Wanderers: -1 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1991/92: turno único (19 rodadas, 20 clubes); a RSSSF tem a tabela final e só um resultado solto (Abahani 1-1 Mohammedan, da 18ª rodada)
- 1994: correção na página da RSSSF: os gols sofridos do Wari Club estão como 29; a própria RSSSF avisa "[total GD -9]" (a soma dos saldos dá -9), e a Wikipédia dá 16-20, que zera a soma
- 1996: a RSSSF dá 33 pontos ao Muktijoddha com 10 vitórias e 2 empates (seriam 32); a Wikipédia também; fica o número da fonte, sem explicação; Muktijoddha Sangsad KC: +1 ponto(s) na tabela (RSSSF; punição ou bônus); correção na página da RSSSF: os gols do Mohammedan estão como 30-6 e os do Abahani como 31-11; a própria RSSSF avisa "7 more goals conceded than scored", e a Wikipédia dá 36-9 e 36-12, que fecham a soma (205 a 205); correção na página da RSSSF: os gols do Abahani (ver a correção anterior)
- 1997/98: a tabela da 1ª fase da RSSSF não fecha em si (61 vitórias e 60 derrotas): o Abahani tem 11-6-1, com a vitória do jogo repetido contra o Agrani Bank (13/12/1997), e o Agrani 2-8-8, com o empate do jogo abandonado (10/12/1997); os jogos ficam com o repetido. Brothers Union, Rahmatganj e Fakirerpool têm 1 ou 2 gols de diferença entre a matriz da Wikipédia e a tabela. Na 2ª fase, a RSSSF avisa que os gols do Brothers Union e do Farashganj não batem com a 1ª fase ("[17-24]", "[18-33]"), e o grupo do rebaixamento só tem 6 dos 10 jogos (o "Fakirerpool draw Agrani Bank" entra como empate sem placar, regra comum de 02/01/2027; o "Rahmatganj - Victoria", sem resultado, fica de fora); a RSSSF dá 36 pontos ao Abahani na 1ª fase com 11 vitórias e 6 empates (seriam 39) e 42 na tabela final (seriam 45); a Wikipédia também; sem explicação (talvez uma punição); a primeira fase pela matriz de resultados da Wikipédia (a RSSSF só tem parte dos jogos, os "Known results", que dão as datas); as fases finais pela RSSSF; Abahani de Dhaka: -3 ponto(s) na tabela (RSSSF; punição, bônus ou erro da fonte)
- 1999: o grupo do rebaixamento: a RSSSF tem a tabela depois da 12ª rodada e mais dois jogos de 18/09/1999 (Rahmatganj 3-1 Fakirerpool e Mirpur Chalantika 3-2 Fakirerpool, os dois no mesmo dia), com os pontos finais de só três clubes ("Rahmatganj MFS 17 23", "Fakirerpool SC 17 14", "Mirpur Chalantika SC 17 4"); a classificação do 5º ao 10º é a da tabela da 12ª rodada; correção na página da RSSSF: grupo do rebaixamento, 12ª rodada: o jogo repetido do Badda Jagarani com o Rahmatganj (o primeiro foi abandonado com 1-1 pela chuva) está numa linha só com "Replay 2-2", sem os clubes
- 2000: a RSSSF põe dois jogos do Rahmatganj em 06/09/2000 (a 2ª rodada contra o Abahani e a 3ª contra o Mohammedan; a 3ª rodada vai de 6 a 11/09) e dois do Brothers Union em 24/11/2000 ("[Nov 24]" e "[Nov 24?]" na fase final do rebaixamento); as datas ficam como estão. O jogo da 12ª rodada Farashganj x Arambagh ("drw", "Farashganj on pen") entra sem placar: a tabela conta o empate sem os gols ("[*12] w/o goals rd 12"); empate decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela derrota nos pênaltis ("empates" na tabela = as vitórias e as derrotas nos pênaltis)
- 2001: a liga de Dhaka de 2001 está no fim da página "Bangladesh 2001/02" da RSSSF (bang01), depois do Campeonato Nacional de 2001/02: os jogos e as tabelas são os dela (as tabelas são as mesmas do artigo da Wikipédia, que era a fonte até a pendência de 30/12/2026); empate decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela derrota nos pênaltis ("empates" na tabela = as vitórias e as derrotas nos pênaltis); correção na página da RSSSF: o cabeçalho da data do Abahani 1-0 Mohammedan do grupo do título está sem o colchete de abrir ("Sep 3]"): sem a correção, o jogo herdava a data de cima (31/08, a do jogo repetido); correção na página da RSSSF: o último jogo da repescagem, Farashganj 1-1 Agrani Bank, tem só o mês ("[Sep ?]"): fica sem a data (em setembro, depois de 10/09), em vez de herdar a do jogo de cima
- 2002: empate decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela derrota nos pênaltis ("empates" na tabela = as vitórias e as derrotas nos pênaltis)
- 2003/04: a vitória do Arambagh sobre o Dhaka Wanderers na 8ª rodada é uma vitória sem placar conhecido ("bt", "[*] w/o goals rd 8"; vit_m, não W.O.): a tabela da RSSSF não conta gols e a da Wikipédia conta 1-0; o Mohammedan perdeu 1 ponto além do jogo dado ao Muktijoddha, por abandonar o campo na 8ª rodada (RSSSF: "with an additional 1-point deduction for Mohammedan"); 5 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); Mohammedan de Dhaka: -1 ponto(s) na tabela (RSSSF; punição ou bônus); correção na página da RSSSF: 8ª rodada: o placar dado ("awarded 0-2") está na 2ª linha da nota do jogo abandonado; juntadas numa linha só para o leitor achar o placar dado
- 2005: 21 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); correção na página da RSSSF: a data da 18ª rodada está como "[Sep m6]"
- 2007: correção na página da RSSSF: a posição do Abahani de Chittagong está como "11." (é o 10º; o Rahmatganj é o 11º)
- 2008/09: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2009/10: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2010/11: a RSSSF só tem os jogos do 1º turno (11 rodadas, 66 dos 132 jogos); o 2º turno vem do ogol, conferido com o calendário do transfermarkt (os 132 jogos com o mesmo placar e a mesma data)
- 2012: a RSSSF e a Wikipédia só têm a tabela final; os jogos são os do transfermarkt; jogos do calendário do transfermarkt (os 110 fecham a tabela final da RSSSF em todas as linhas), com a data e a rodada, sem a hora e sem os autores
- 2012/13: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2013/14: três turnos (27 rodadas, cada par se enfrenta três vezes): o mesmo mando aparece duas vezes em cada par; os 4 placares do ogol diferentes da RSSSF são de pares que se enfrentam três vezes, com os placares trocados entre os jogos; a RSSSF fecha a tabela final; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2015: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017/18: o Mohammedan e o Sheikh Russel perderam 3 pontos cada depois do fim da temporada, por ordem da FIFA (RSSSF: "3 points deducted after the end of the season due to directions from FIFA"); os 10 placares do ogol diferentes da RSSSF são de jogos de ida e volta com os placares trocados entre os dois turnos (Muktijoddha x Rahmatganj 3-2 em agosto e 2-2 em novembro; o ogol dá 2-2 e 2-3); a RSSSF fecha a tabela final; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Mohammedan de Dhaka: -3 ponto(s) na tabela (RSSSF; punição ou bônus); Sheikh Russel KC: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020: a temporada parou em 15/03/2020 pela covid-19 e foi anulada em 17/05/2020 ("null and void"); a tabela e os 36 jogos são os do momento da parada; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; sem campeão: abandonada pela covid-19 em 17/05/2020 (a federação anulou a temporada, "null and void"); a classificação é a tabela no momento do abandono
- 2021: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022/23: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Mohammedan de Dhaka: 20
- Abahani de Dhaka: 17
- Dhaka Wanderers: 7
- Bashundhara Kings: 6
- Team BJMC: 5
- Victoria SC: 3
- Dhanmondi SC: 3
- Muktijoddha Sangsad KC: 2
- Brothers Union: 2
- EP Gymkhana: 1
- BG Press: 1
- Azad SC: 1
- Sheikh Russel KC: 1
- Sem campeão: 1972, 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1948 | Victoria SC | Wari Club |
| 1949 | EP Gymkhana | Dhaka Wanderers |
| 1950 | Dhaka Wanderers | EP Gymkhana |
| 1951 | Dhaka Wanderers | — |
| 1952 | BG Press | Dhaka Wanderers |
| 1953 | Dhaka Wanderers | — |
| 1954 | Dhaka Wanderers | — |
| 1955 | Dhaka Wanderers | — |
| 1956 | Dhaka Wanderers | Mohammedan de Dhaka |
| 1957 | Mohammedan de Dhaka | Dhaka Wanderers |
| 1958 | Azad SC | Central Printing Press |
| 1959 | Mohammedan de Dhaka | Dhaka Wanderers |
| 1960 | Dhaka Wanderers | Victoria SC |
| 1961 | Mohammedan de Dhaka | Victoria SC |
| 1962 | Victoria SC | Dhaka Wanderers |
| 1963 | Mohammedan de Dhaka | Dhaka Wanderers |
| 1964 | Victoria SC | Mohammedan de Dhaka |
| 1965 | Mohammedan de Dhaka | Victoria SC |
| 1966 | Mohammedan de Dhaka | Dhaka Wanderers |
| 1967 | Team BJMC | Mohammedan de Dhaka |
| 1968 | Team BJMC | Mohammedan de Dhaka |
| 1969 | Mohammedan de Dhaka | Dilkusha SC |
| 1970 | Team BJMC | Dhaka Wanderers |
| 1972 | — | — |
| 1973 | Team BJMC | — |
| 1974 | Abahani de Dhaka | Dilkusha SC |
| 1975 | Mohammedan de Dhaka | Team BJMC |
| 1976 | Mohammedan de Dhaka | Abahani de Dhaka |
| 1977 | Abahani de Dhaka | Rahmatganj MFS |
| 1978 | Mohammedan de Dhaka | Brothers Union |
| 1979 | Team BJMC | Abahani de Dhaka |
| 1980 | Mohammedan de Dhaka | Team BJMC |
| 1981 | Abahani de Dhaka | — |
| 1982 | Mohammedan de Dhaka | Abahani de Dhaka |
| 1983 | Abahani de Dhaka | Mohammedan de Dhaka |
| 1984 | Abahani de Dhaka | Mohammedan de Dhaka |
| 1985 | Abahani de Dhaka | Brothers Union |
| 1986 | Mohammedan de Dhaka | Abahani de Dhaka |
| 1987 | Mohammedan de Dhaka | Abahani de Dhaka |
| 1988/89 | Mohammedan de Dhaka | Abahani de Dhaka |
| 1989/90 | Abahani de Dhaka | Mohammedan de Dhaka |
| 1991/92 | Abahani de Dhaka | Mohammedan de Dhaka |
| 1993 | Mohammedan de Dhaka | Abahani de Dhaka |
| 1994 | Abahani de Dhaka | Muktijoddha Sangsad KC |
| 1995 | Abahani de Dhaka | Mohammedan de Dhaka |
| 1996 | Mohammedan de Dhaka | Abahani de Dhaka |
| 1997/98 | Muktijoddha Sangsad KC | Mohammedan de Dhaka |
| 1999 | Mohammedan de Dhaka | Abahani de Dhaka |
| 2000 | Muktijoddha Sangsad KC | Abahani de Dhaka |
| 2001 | Abahani de Dhaka | Mohammedan de Dhaka |
| 2002 | Mohammedan de Dhaka | Abahani de Dhaka |
| 2003/04 | Brothers Union | Sheikh Russel KC |
| 2005 | Brothers Union | Mohammedan de Dhaka |
| 2007 | Abahani de Dhaka | Mohammedan de Dhaka |
| 2008/09 | Abahani de Dhaka | Mohammedan de Dhaka |
| 2009/10 | Abahani de Dhaka | Mohammedan de Dhaka |
| 2010/11 | Dhanmondi SC | Muktijoddha Sangsad KC |
| 2012 | Abahani de Dhaka | Muktijoddha Sangsad KC |
| 2012/13 | Sheikh Russel KC | Dhanmondi SC |
| 2013/14 | Dhanmondi SC | Abahani de Dhaka |
| 2015 | Dhanmondi SC | Sheikh Russel KC |
| 2016 | Abahani de Dhaka | Abahani de Chittagong |
| 2017/18 | Abahani de Dhaka | Dhanmondi SC |
| 2019 | Bashundhara Kings | Abahani de Dhaka |
| 2020 | — | — |
| 2021 | Bashundhara Kings | Dhanmondi SC |
| 2022 | Bashundhara Kings | Abahani de Dhaka |
| 2022/23 | Bashundhara Kings | Abahani de Dhaka |
| 2023/24 | Bashundhara Kings | Mohammedan de Dhaka |
| 2024/25 | Mohammedan de Dhaka | Abahani de Dhaka |
| 2025/26 | Bashundhara Kings | Abahani de Dhaka |

**Rebaixados marcados na classificação:** 64 em 31 edições (só onde a tabela publicada marca a queda); quem mais caiu: Farashganj SC (5), Fakirerpool YMC (4), Rahmatganj MFS (4), Victoria SC (4), Dhaka Wanderers (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1986: Brothers Union -1
- 1989/90: Sadharan Bima CSC -1
- 1989/90: Dhaka Wanderers -1
- 1996: Muktijoddha Sangsad KC +1
- 1997/98: Abahani de Dhaka -3
- 2000: Muktijoddha Sangsad KC +4
- 2000: Abahani de Dhaka +1
- 2000: Mohammedan de Dhaka +1
- 2000: Rahmatganj MFS +1
- 2000: Arambagh KS +3
- 2000: Dhanmondi SC +2
- 2000: Farashganj SC +3
- 2000: Brothers Union +1
- 2000: Victoria SC +1
- 2001: Abahani de Dhaka +1
- 2001: Mohammedan de Dhaka +2
- 2001: Rahmatganj MFS +2
- 2001: Muktijoddha Sangsad KC +3
- 2001: Arambagh KS +2
- 2001: Brothers Union +2
- 2001: Dhanmondi SC +1
- 2001: Farashganj SC +6
- 2001: Agrani Bank SC +3
- 2001: Fakirerpool YMC +1
- 2002: Mohammedan de Dhaka +1
- 2002: Abahani de Dhaka +1
- 2002: Muktijoddha Sangsad KC +2
- 2002: Arambagh KS +1
- 2002: Dhanmondi SC +2
- 2002: Badda Jagoroni Sangsad +5
- 2002: Brothers Union +1
- 2002: Victoria SC +5
- 2002: Rahmatganj MFS +1
- 2002: Farashganj SC +1
- 2003/04: Mohammedan de Dhaka -1
- 2017/18: Mohammedan de Dhaka -3
- 2017/18: Sheikh Russel KC -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ban-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 12)

- **2001 · 1:** «Sep 3]
Abahani         1-0     Mohammedan» → «[Sep 3]
Abahani         1-0     Mohammedan»: o cabeçalho da data do Abahani 1-0 Mohammedan do grupo do título está sem o colchete de abrir ("Sep 3]"): sem a correção, o jogo herdava a data de cima (31/08, a do jogo repetido)
- **2001 · 2:** «[Sep ?]
Farashganj      1-1     Agrani Bank» → «[?]
Farashganj      1-1     Agrani Bank»: o último jogo da repescagem, Farashganj 1-1 Agrani Bank, tem só o mês ("[Sep ?]"): fica sem a data (em setembro, depois de 10/09), em vez de herdar a do jogo de cima
- **1987 · 1:** «{Samrat Hossain Emily 19, Emeka Ezeugo 55]» → «[Samrat Hossain Emily 19, Emeka Ezeugo 55]»: o colchete dos autores do jogo extra do título abre com "{"
- **1986 · 1:** «19.Dhanmondi Club» → «10.Dhanmondi Club»: a posição do Dhanmondi Club na tabela está como "19." (é a 10ª: a "Single Round League" vai do 9º ao 12º)
- **1986 · 2:** «10.East End Club» → «16.East End Club»: a posição do East End Club na tabela está como "10." (é a 16ª, a última da "Relegation League", do 13º ao 16º)
- **1994 · 1:** «5.Wari SC               18   7  4  7  16-29  18» → «5.Wari SC               18   7  4  7  16-20  18»: os gols sofridos do Wari Club estão como 29; a própria RSSSF avisa "[total GD -9]" (a soma dos saldos dá -9), e a Wikipédia dá 16-20, que zera a soma
- **1996 · 1:** «1.Mohammedan SC         18  15  3  0  30- 6  48» → «1.Mohammedan SC         18  15  3  0  36- 9  48»: os gols do Mohammedan estão como 30-6 e os do Abahani como 31-11; a própria RSSSF avisa "7 more goals conceded than scored", e a Wikipédia dá 36-9 e 36-12, que fecham a soma (205 a 205)
- **1996 · 2:** «2.Abahani KC            18  13  4  1  31-11  43» → «2.Abahani KC            18  13  4  1  36-12  43»: os gols do Abahani (ver a correção anterior)
- **1999 · 1:** «Replay   2-2» → «Badda Jagarani   2-2   Rahmatganj      [replay]»: grupo do rebaixamento, 12ª rodada: o jogo repetido do Badda Jagarani com o Rahmatganj (o primeiro foi abandonado com 1-1 pela chuva) está numa linha só com "Replay 2-2", sem os clubes
- **2005 · 1:** «[Sep m6]» → «[Sep 6]»: a data da 18ª rodada está como "[Sep m6]"
- **2003/04 · 1:** «Mohammedan             awd      Muktijoddha        [abandoned at 1-1 in 84';
   Mohammedan walked off protesting Mutkijoddha's equaliser; awarded 0-2,
   with an additional 1-point deduction for Mohammedan]» → «Mohammedan             awd      Muktijoddha        [awarded 0-2; abandoned at 1-1 in 84', Mohammedan walked off protesting Muktijoddha's equaliser, with an additional 1-point deduction for Mohammedan]»: 8ª rodada: o placar dado ("awarded 0-2") está na 2ª linha da nota do jogo abandonado; juntadas numa linha só para o leitor achar o placar dado
- **2007 · 1:** «11.Abahani Ltd. (Chittagong)» → «10.Abahani Ltd. (Chittagong)»: a posição do Abahani de Chittagong está como "11." (é o 10º; o Rahmatganj é o 11º)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 17)

- **1969:** a tabela da Wikipédia (124 jogos) não fecha com as 121 fichas do mesmo artigo: faltam fichas de alguns jogos e há diferenças de placar em 11 clubes (o Mohammedan, 19-1-0 e 107-15 na tabela, 18-2-0 e 101-14 nas fichas); ficam as duas como estão, a classificação pela tabela
- **1997/98:** a tabela da 1ª fase da RSSSF não fecha em si (61 vitórias e 60 derrotas): o Abahani tem 11-6-1, com a vitória do jogo repetido contra o Agrani Bank (13/12/1997), e o Agrani 2-8-8, com o empate do jogo abandonado (10/12/1997); os jogos ficam com o repetido. Brothers Union, Rahmatganj e Fakirerpool têm 1 ou 2 gols de diferença entre a matriz da Wikipédia e a tabela. Na 2ª fase, a RSSSF avisa que os gols do Brothers Union e do Farashganj não batem com a 1ª fase ("[17-24]", "[18-33]"), e o grupo do rebaixamento só tem 6 dos 10 jogos (o "Fakirerpool draw Agrani Bank" entra como empate sem placar, regra comum de 02/01/2027; o "Rahmatganj - Victoria", sem resultado, fica de fora)
- **1999:** o grupo do rebaixamento: a RSSSF tem a tabela depois da 12ª rodada e mais dois jogos de 18/09/1999 (Rahmatganj 3-1 Fakirerpool e Mirpur Chalantika 3-2 Fakirerpool, os dois no mesmo dia), com os pontos finais de só três clubes ("Rahmatganj MFS 17 23", "Fakirerpool SC 17 14", "Mirpur Chalantika SC 17 4"); a classificação do 5º ao 10º é a da tabela da 12ª rodada
- **2000:** a RSSSF põe dois jogos do Rahmatganj em 06/09/2000 (a 2ª rodada contra o Abahani e a 3ª contra o Mohammedan; a 3ª rodada vai de 6 a 11/09) e dois do Brothers Union em 24/11/2000 ("[Nov 24]" e "[Nov 24?]" na fase final do rebaixamento); as datas ficam como estão. O jogo da 12ª rodada Farashganj x Arambagh ("drw", "Farashganj on pen") entra sem placar: a tabela conta o empate sem os gols ("[*12] w/o goals rd 12")
- **2003/04:** a vitória do Arambagh sobre o Dhaka Wanderers na 8ª rodada é uma vitória sem placar conhecido ("bt", "[*] w/o goals rd 8"; vit_m, não W.O.): a tabela da RSSSF não conta gols e a da Wikipédia conta 1-0
- **1953/vice:** sem vice: a lista de campeões da Wikipédia en dá o Azad como vice, mas é uma fonte só (a lista da RSSSF não tem o vice de 1953; a Wikipédia bn só lista os campeões)
- **1954/vice:** sem vice: a lista de campeões da Wikipédia en dá o EBG Press como vice, mas é uma fonte só (a lista da RSSSF não tem o vice de 1954; a Wikipédia bn só lista os campeões)
- **1960/vice:** vice: o Victoria, pela lista da RSSSF; a lista de campeões da Wikipédia en dá o Mohammedan, e não há uma 3ª fonte (a Wikipédia bn só lista os campeões)
- **1986/pontos:** o Brothers Union perdeu 1 ponto por indisciplina (RSSSF: "1 point deducted for disciplinary reasons")
- **1989/90/pontos:** o Dhaka Wanderers e o Sadharan Bima perderam 1 ponto cada por combinar o resultado (2-2) do jogo entre eles (RSSSF: "1 point deducted for fixing the result")
- **1996/pontos:** a RSSSF dá 33 pontos ao Muktijoddha com 10 vitórias e 2 empates (seriam 32); a Wikipédia também; fica o número da fonte, sem explicação
- **1997/98/pontos:** a RSSSF dá 36 pontos ao Abahani na 1ª fase com 11 vitórias e 6 empates (seriam 39) e 42 na tabela final (seriam 45); a Wikipédia também; sem explicação (talvez uma punição)
- **2003/04/pontos:** o Mohammedan perdeu 1 ponto além do jogo dado ao Muktijoddha, por abandonar o campo na 8ª rodada (RSSSF: "with an additional 1-point deduction for Mohammedan")
- **2017/18/pontos:** o Mohammedan e o Sheikh Russel perderam 3 pontos cada depois do fim da temporada, por ordem da FIFA (RSSSF: "3 points deducted after the end of the season due to directions from FIFA")
- **2013/14:** três turnos (27 rodadas, cada par se enfrenta três vezes): o mesmo mando aparece duas vezes em cada par
- **2013/14/ogol:** os 4 placares do ogol diferentes da RSSSF são de pares que se enfrentam três vezes, com os placares trocados entre os jogos; a RSSSF fecha a tabela final
- **2017/18/ogol:** os 10 placares do ogol diferentes da RSSSF são de jogos de ida e volta com os placares trocados entre os dois turnos (Muktijoddha x Rahmatganj 3-2 em agosto e 2-2 em novembro; o ogol dá 2-2 e 2-3); a RSSSF fecha a tabela final

### Identidade dos clubes

Regras em `coleta/ban-1/clubes_ban.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga de Bangladesh: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do artigo da Wikipédia em inglês, sem o "Limited"/"Ltd." e sem o patrocinador ("Saif Power
Battery", "Citycell", "Grameenphone" ficam no nome da edição, não no do clube). Os clubes de mesmo nome em cidades
diferentes de Bangladesh levam a cidade: Abahani de Dhaka, Abahani de Chittagong e Abahani de Khulna; Mohammedan de
Dhaka e Mohammedan de Chittagong (o "Mohammedan SC" de Calcutá, na Índia, é outro clube). As fontes escrevem a cidade de
três jeitos: na frente ("Dhaka Abahani", a RSSSF nos jogos), entre parênteses ("Abahani Ltd. (Dhaka)", a RSSSF nas
tabelas de 2007 em diante) ou sem ela ("Abahani KC", a liga de Dhaka, onde só jogavam os de Dhaka). A chave tira os
pontos, os apóstrofos e o "SC"/"FC"/"KC"/"Ltd." do fim; a cidade entre parênteses fica (é o que separa os Abahani).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/ban-1/wikipedia/clubes/, consulta de 23/12/2026) e pela lista de
campeões da RSSSF (bangchamp.html), conferida casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia:
- troca de nome, o mesmo clube:
  - Abahani de Dhaka = Abahani Krira Chakra (1972) = Abahani Ltd. (1989, virou empresa): o artigo, "founded as Abahani
    Krira Chakra ... through the re-organisation of Iqbal Sporting Club in 1972"; a RSSSF soma os títulos ("Abahani Ltd.
    (includes Abahani KC)"). O Iqbal SC só jogou a 2ª divisão (campeão em 1970) e não aparece aqui;
  - Dhanmondi SC = Dhanmondi Club (1962) = Lt. Sheikh Jamal Dhanmondi Club (renomeado em 2010, quando virou empresa)
    = Dhanmondi Sports Club (renomeado em 08/05/2026): o artigo, "founded 1962 (as Dhanmondi Club) ... 2010 (renamed as
    Lt. Sheikh Jamal Dhanmondi Club Limited) ... 2026 (renamed as Dhanmondi Sports Club)"; a RSSSF chama o campeão de
    2010/11, 2013/14 e 2015 de "Sheikh Jamal Dhanmondi Club";
  - Team BJMC = East Pakistan IDC (EPIDC, até 1971) = Bangladesh IDC (BIDC) / Bangladesh JIC (BJIC, 1971 a 1975) = BJMC
    (1975): o artigo, "formerly known as East Pakistan IDC prior to 1971 and Bangladesh JIC from 1971 until 1975, when
    the club was renamed as Team BJMC"; a RSSSF soma os 5 títulos ("BJMC [includes EPIDC, BIDC, BJIC]"; a Wikipédia liga
    o BIDC de 1973 ao Team BJMC). O clube parou de 1981 a 2010 e voltou com o mesmo nome: o mesmo clube (o artigo conta a
    história inteira);
  - Bangladesh Police = Police AC = East Pakistan Police: o artigo, "previously known as Bangladesh Police Athletic Club
    ... founded by the Bangladesh Police and formerly the East Pakistan Police", e a tabela de 1962 da Wikipédia liga o
    "Police" ao Bangladesh Police FC;
  - PWD SC = B.P.W.D. = "Public Works Department SC" (2025/26; o artigo "PWD Sports Club", 1954);
  - BG Press = Bengal Government Press = EBG Press = EGP Press (o artigo "BG Press S&RC", 1949);
  - Bangladesh Railway = East Bengal Railway = Pakistan Eastern Railway (P.E. Railway; o artigo "Bangladesh Railway
    S.A."); Border Guard Bangladesh = East Pakistan Rifles (EP Rifles; o artigo "Border Guard Bangladesh S.A.");
  - Adamjee SSC = Adamjee Jute Mills = Adamjee SCC; Fakirerpool YMC = Fakirerpool SC (a RSSSF: "Fakirerpool aka Young
    Men's Fakirerpool"; "YC Fakirerpool" em 2001); Mirpur Chalantika = Chalantika KC; BRTC SC = Road Transport
    Corporation; Bangladesh WAPDA = EPWAPDA; Muktijoddha Sangsad KC = Muktijoddha SKC; Azampur FC Uttara = AFC Uttara;
- 1948 (a lista dos participantes da RSSSF): o East Bengal Railway é o Bangladesh Railway; o Mahuttuli Club, o New
  East Bengal, o Tikatuli SC e o Dhaka Electric Supply só aparecem ali (clubes à parte, sem artigo);
- separados: os três Abahani e os dois Mohammedan (clubes de cidades diferentes, cada um com o seu artigo: o Abahani de
  Chittagong é de 1980); o Dhaka Wanderers ≠ o Wari Club; o Bangladesh Boys Club (1954) ≠ o Chattogram City.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o Campeonato Nacional (2000 a 2005/06, uma copa em paralelo, que a federação não contava como 1º nível), a Federation Cup, a Independence Cup, a Super Cup, a Sher-e-Bangla Cup, as divisões de baixo de Dhaka, a Championship League (2ª divisão nacional), as ligas de Chittagong e das outras cidades, os campeonatos de Dhaka antes de 1948 (não reconhecidos) e a 2026/27 (em andamento).
- **Edições sem jogos:** 38 (1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1967, 1968, 1970, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1988/89, 1989/90, 1993, 1994, 1995, 1996).
- **Edições sem jogos** (38): 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1967, 1968, 1970, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1988/89, 1989/90, 1993, 1994, 1995, 1996.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Só o campeão em 29 edições da liga de Dhaka (1949 a 1961, 1967, 1968, 1970 e 1973 a 1983) e só a tabela de 1984 a 1996, sem jogos: o arquivo do Pakistan Observer e do Bangladesh Observer no gpa.eastview.com, que a Wikipédia já usa para as fichas de 1962 a 1969, resolveria.
- 1969 tem 121 fichas para 124 jogos da tabela da Wikipédia e não fecha em 11 clubes; 1964 a 1966 não têm tabela publicada (a classificação é a calculada dos jogos); faltam fichas de 1967, 1968 e 1970 (o mesmo arquivo de jornais).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ban-1.md`):

- BAN1-001 (alta) B rebaixados — 1991/92: a Premier Division de 1993 ficou com os 10 primeiros da 1991/92 e a First Division virou o 2º nível: "The inaugural Premier Division season featured the ten highest-placed clubs from the 1991–92 First Division" (Wikipédi
- BAN1-002 (media) B classificação — 1999: a RSSSF dá a posição final dos rebaixados: "9.Fakirerpool SC 17 14" e "10.Mirpur Chalantika SC 17 4", logo depois de "Fakirerpool SC and Mirpur Chalantika SC relegated." (o Rahmatganj termina com 23): o rebaixado não fic
- BAN1-003 (media) C resultado especial — 1962; 1963; 1964; 2000; 2002; 2003/04: a regra da coleta Ásia (coleta/comum-asia/COMECE-AQUI.md, regras de leitura): "bt"/"lt" = vit_m/vit_v, "drw" = emp, "w/o" e "[awarded to X]" = wo_m/wo_v; "awd" só com o placar dado; a observação do próprio pacote já diz 
- BAN1-004 (baixa) D artilheiros — 1987; 1989/90; 1993; 1995; 1997/98; 2001; 2002; 2003/04; 2007: a RSSSF e a Wikipédia en da temporada dão o mesmo artilheiro com os mesmos gols (D-75): 1987 Sheikh Mohammad Aslam (Abahani) 14; 1989/90 Sheikh Mohammad Aslam (Abahani) 11; 1993 Oleg Zhivotnikov ("Jivotnikov" na RSSSF; M
- BAN1-005 (baixa) A vice — 1953; 1954; 1960: a lista da Wikipédia en dá 1953 Azad, 1954 EBG Press e 1960 Mohammedan; a RSSSF bangchamp não tem vice em 1953 e 1954 e dá o Victoria em 1960 | SUGESTÃO: fica como está (uma fonte só em 1953 e 1954; em 1960 as duas diver
- BAN1-009 (baixa) D autores (grafias) — 1962 a 1969; 2008/09; 2009/10: a regra da coleta (explicacoes.GRAFIA_AUTOR) e a D-313 juntam as grafias do mesmo jogador no mesmo clube e temporada; há falsos positivos na lista (Yousuf Jr. x Yousuf Sr. e Selim Jr. x Sr. são dois jogadores). Os artilh

## 10. Arquivos e comandos

Código em `coleta/ban-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa a liga de Bangladesh do ogol ("liga-bangladexe"; as edições com o nome "liga-bangladexe-AAAA-AAAA") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Bangladesh para data/coleta/ban-1/rsssf/: a lista de campeões (bangchamp.html) |
| `baixar_transfermarkt.py` | Baixa do transfermarkt o calendário com os placares ("gesamtspielplan", competição BGD1) das temporadas em que a |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/ban-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada temporada da liga de Bangladesh pela lista da RSSSF (data/coleta/ban-1/rsssf/bangchamp.html, de |
| `clubes_ban.py` | Identidade dos clubes da liga de Bangladesh: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) |
| `explicacoes.py` | Correções e casos especiais da liga de Bangladesh, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Bangladesh, já com o nome de exibição dos clubes (clubes_ban.py). A |
| `importar.py` | Monta o pacote do Campeonato Bangladês (ban-1) em data/coleta/ban-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Bangladesh (data/coleta/ban-1/rsssf/, pasta tablesb/ da RSSSF). A temporada de |
| `parte2.py` | Temporadas da liga de Dhaka em fases (1997/98 a 2002), pela página da RSSSF e pelo artigo da Wikipédia. |
| `relatorio.py` | Escreve o relatório da coleta da liga de Bangladesh (docs/coleta/ban-1.md) a partir do pacote e de |
| `wiki.py` | Tabela final, matriz de resultados e fichas de jogo dos artigos de temporada da Wikipédia em inglês: |

- Fontes baixadas: `data/coleta/ban-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-ban-1/`.
- Pacote: `data/coleta/ban-1/pacote/`; relatório: `docs/coleta/ban-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ban-1/baixar_ogol.py
python coleta/ban-1/baixar_rsssf.py
python coleta/ban-1/baixar_transfermarkt.py
python coleta/ban-1/baixar_wikipedia.py
python coleta/ban-1/importar.py
python coleta/ban-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py ban-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

