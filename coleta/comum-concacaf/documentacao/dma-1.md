# Campeonato Dominiquense (`dma-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/dma-1/pacote/`, do código `coleta/dma-1/` e do relatório `docs/coleta/dma-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 62, de 1958 a 2026; 21 sem jogos.
- **Jogos:** 1346 (1303 com placar); **gols:** 5048; **gols com autor:** 1 (0%); **cartões:** 0.
- **Clubes:** 50; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 61 edições; **tabelas publicadas guardadas para conferência:** 312 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga nacional de Dominica (Division I até 1987; Premier League depois) de 1958 a 2026, uma edição por título da lista de campeões da RSSSF (59 títulos; 1985 dividido entre Kensborough United e Harlem Bombers), e 1975, 2017/18 e 2021, abandonados sem campeão. Até 2011/12 quase só o campeão, a tabela ou os jogos conhecidos; de 2012/13 em diante os jogos rodada a rodada das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Dominica (dma-1), uma por título, como na lista de campeões da RSSSF (tablesd/domichamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 59 títulos da lista, de 1958 a 2026 (1985 com dois campeões,
Kensborough United e Harlem Bombers), e os 3 abandonados com página (1975, 2017/18 e 2021): 62 edições.

- "Division I" de 1958 a 1987 e "Premier League"/"Premiere Division" de 1988 em diante: o mesmo campeonato, só com a troca de
  nome; não há ligas paralelas;
- o ano da lista é o ano em que a temporada termina: aqui a temporada leva o nome da página ("2001/02" é o "2002" da lista,
  "2009/10" é o "2010"; 2009, de fevereiro a maio, e 2009/10 são temporadas diferentes); "2020" é a página "2019/20"
  ("Premier League 2020", jogada de janeiro a outubro de 2020);
- 11 títulos só com o campeão, sem página (1961, 1981, 1983, 1985, 1989 e 1991 a 1996); páginas só com o campeão (1958, 1959,
  1976, 1998, 2003/04 e 2007/08) ou só com a tabela (1987, 1997, 2001 e 2001/02);
- ficam de fora os anos "unknown" (1950-57, 1960, 1982, 1984, 1990), 2022 ("not held": só a Patrick John's Cup), 1980 e
  2010/11 (fora da lista), as copas, as divisões de baixo, a Intermediate, a All-Island, as ligas comunitárias e os playoffs
  de acesso e rebaixamento.
```

**Edições:** 62, uma por título da liga nacional, como a lista de campeões da RSSSF (`domichamp.html`, 59 títulos de 1958 a 2026; 1985 dividido entre Kensborough United e Harlem Bombers, D-07), e 1975, 2017/18 e 2021, abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A). "Division I" até 1987 e "Premier League"/"Premiere Division" depois: o mesmo campeonato. O ano da lista é o ano em que a temporada termina; aqui a temporada leva o nome da página ("2001/02" é o "2002" da lista, "2009/10" é o "2010"; 2009 e 2009/10 são temporadas diferentes; "2020" é a página "2019/20", jogada em 2020). Ficam de fora os anos "unknown" (1950-57, 1960, 1982, 1984, 1990), 2022 ("not held": só a Patrick John's Cup), 1980 e 2010/11 (fora da lista), as copas, as divisões de baixo, a Intermediate, a All-Island, as ligas comunitárias e os playoffs de acesso e rebaixamento.

**Clubes:** nomes e identidades no começo de `coleta/dma-1/clubes_dma.py` (Harlem United = Harlem Rovers = Harlem Bombers; Cedar United = Thunderbirds = Domfruit Rovers; Combermere SC = LIAT = Emeralds; Kensborough United = Antilles/RIC Kensbro; Bath Estate FC = Centre Bath Estate; Dublanc FC = Dublanc Strikers; South East FC = Sagicor South East; Portsmouth Bombers = Northern Concrete & Steel/LA Enterprises Bombers...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 12.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2018/19.
- **Edições sem tabela para conferir** (49): 1958, 1959, 1961, 1962, 1963, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1981, 1983, 1985, 1986, 1987, 1989, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2001/02, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2009, 2009/10, 2011/12, 2013/14, 2021.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 27): 1962, 1963, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1977, 1978, 1979, 1986, 1999, 2000, 2002/03, 2004/05, 2005/06, 2006/07, 2009, 2009/10, 2011/12, 2013/14.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2016/17 (86 de 85).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 9 | 127 | 80% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 147 | 51% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 7 | 37 | 84% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 11 | 74 | 82% | 0% | 35% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 8 | 443 | 98% | 0% | 64% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 516 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1958 a 1961: 0 clubes
- 1962: 2 clubes
- 1963: 8 clubes
- 1964: 5 clubes
- 1965: 6 clubes
- 1966: 5 clubes
- 1967: 7 clubes
- 1968: 2 clubes
- 1969: 8 clubes
- 1970 a 1971: 7 clubes
- 1972: 6 clubes
- 1973: 8 clubes
- 1974: 9 clubes
- 1975: 4 clubes
- 1976: 0 clubes
- 1977 a 1979: 7 clubes
- 1981 a 1985: 0 clubes
- 1986: 2 clubes
- 1987: 8 clubes
- 1988: 9 clubes
- 1989 a 1996: 0 clubes
- 1997: 9 clubes
- 1998: 0 clubes
- 1999: 3 clubes
- 2000: 2 clubes
- 2001 a 2001/02: 10 clubes
- 2002/03: 2 clubes
- 2003/04: 0 clubes
- 2004/05 a 2006/07: 8 clubes
- 2007/08: 0 clubes
- 2009: 7 clubes
- 2009/10 a 2011/12: 8 clubes
- 2012/13: 9 clubes
- 2013/14 a 2015/16: 8 clubes
- 2016/17 a 2026: 10 clubes

**Pontos por vitória:**

- 1958 a 1986: 2
- 1987 a 2026: 3

**Nome oficial:**

- 1958 a 2026: Campeonato Dominiquense <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1958 a 1961: só o campeão
- 1962 a 1965: jogos incompletos; pontos corridos
- 1966: pontos corridos
- 1967 a 1975: jogos incompletos; pontos corridos
- 1976: só o campeão
- 1977 a 1979: jogos incompletos; pontos corridos
- 1981 a 1985: só o campeão
- 1986: jogos incompletos; pontos corridos
- 1987: sem jogos (só a tabela final)
- 1988: pontos corridos
- 1989 a 1996: só o campeão
- 1997: sem jogos (só a tabela final)
- 1998: só o campeão e o vice
- 1999 a 2000: jogos incompletos; pontos corridos
- 2001 a 2001/02: sem jogos (só a tabela final)
- 2002/03: jogos incompletos; pontos corridos
- 2003/04: só o campeão
- 2004/05 a 2006/07: jogos incompletos; pontos corridos
- 2007/08: só o campeão
- 2009 a 2011/12: jogos incompletos; pontos corridos
- 2012/13: pontos corridos
- 2013/14: jogos incompletos; pontos corridos
- 2014/15 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 36 edições
- lista de campeões da RSSSF: 24 edições
- calculada: 1 edições

**Observações das edições:**

- 1958: só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi58) não tem os jogos nem a tabela
- 1959: só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi59) não tem os jogos nem a tabela
- 1961: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1962: jogos incompletos: a página da RSSSF tem só um jogo ("Known result", talvez da temporada 1962/63); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1963: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1964: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1965: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1966: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1967: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1968: jogos incompletos: a página da RSSSF tem só um jogo (a liga teve só dois clubes); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1969: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1970: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1971: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1972: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1973: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1974: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1975: jogos incompletos: a página da RSSSF tem só os 2 jogos de antes do abandono; campeonato abandonado (lista da RSSSF: "abandoned"), sem título ("Championship abandoned at Sep 5"); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1976: só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi76) não tem os jogos nem a tabela
- 1977: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1978: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1979: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1981: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1983: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1985: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1986: jogos incompletos: a página da RSSSF tem só um jogo; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1987: só a tabela final da página (domi87), sem os jogos; "Bottlers Saint Joseph" na página: ligado ao Kubuli All Stars pelo nome da vila (Saint Joseph) e do patrocinador (D-215)
- 1988: "Bottlers Saint Joseph" na página: ligado ao Kubuli All Stars pelo nome da vila (Saint Joseph) e do patrocinador (D-215); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 1989: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1991: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1992: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1993: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1994: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1995: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1996: só o campeão (lista da RSSSF, domichamp.html): a RSSSF não tem página desta temporada
- 1997: só a tabela final da página (domi97), sem os jogos
- 1998: só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi98) não tem os jogos nem a tabela
- 1999: jogos incompletos: a página da RSSSF tem só 2 jogos e o topo da tabela final; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2000: jogos incompletos: a página da RSSSF tem só um jogo e o topo da tabela; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2001: só a tabela final da página (domi01), sem os jogos
- 2001/02: só a tabela final da página (domi02), sem os jogos
- 2002/03: jogos incompletos: a página da RSSSF tem só um jogo (o de 29 de dezembro de 2002, que deu o título ao Harlem United); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2003/04: só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi04) não tem os jogos nem a tabela
- 2004/05: jogos incompletos: a página da RSSSF tem só um jogo e a tabela final; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2005/06: jogos incompletos: a página da RSSSF tem só parte dos jogos e duas tabelas do meio do campeonato (e o topo da tabela final); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2006/07: jogos incompletos: a página da RSSSF tem só parte dos jogos e o topo da tabela final; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2007/08: só o campeão (lista da RSSSF, domichamp.html): a página da temporada (domi08) não tem os jogos nem a tabela
- 2009: jogos incompletos: a página da RSSSF tem só parte dos jogos, sem a tabela; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2009/10: jogos incompletos: a página da RSSSF tem só parte dos jogos e o topo de duas tabelas do meio do campeonato; "Starrin and Sons St. Joseph" na página: ligado ao Kubuli All Stars pelo nome da vila (Saint Joseph) e do patrocinador (D-215); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2011/12: jogos incompletos: a página da RSSSF tem só os jogos conhecidos ("Known results") e a tabela feita com eles; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2012/13: mando do ogol onde ele tem o jogo (edição 65759; DMA1-011)
- 2013/14: jogos incompletos: a página da RSSSF tem os jogos das 9 primeiras rodadas e parte das outras 5, a tabela da 9ª rodada e só os dois primeiros da tabela final; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2014/15: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2015/16: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2016/17: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2017/18: campeonato abandonado (lista da RSSSF: "abandoned"), sem título (os estragos do furacão Maria, em setembro de 2017); a classificação é a tabela da página depois das 4 rodadas jogadas; mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2018/19: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2020: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2021: campeonato abandonado (lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada ("Table at abandonment"); mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2023: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2024: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2025: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)
- 2026: mando nominal: a ordem da página (a RSSSF não diz quem jogou em casa, e boa parte dos jogos é em campo neutro; DMA1-011)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Harlem United: 19
- Dublanc FC: 7
- Kensborough United: 5
- Cedar United: 4
- Bath Estate FC: 4
- Combermere SC: 3
- Spartans SC: 3
- South East FC: 3
- Arsenal (Dominica): 2
- Celtic United: 1
- Saints SC: 1
- Guinness Stars: 1
- Potters United: 1
- Black Rocks: 1
- ACS Zebians: 1
- Kubuli All Stars: 1
- Portsmouth Bombers: 1
- Exodus FC: 1
- Sem campeão: 1975, 2017/18, 2021

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1958 | Combermere SC | — |
| 1959 | Arsenal (Dominica) | — |
| 1961 | Combermere SC | — |
| 1962 | Arsenal (Dominica) | — |
| 1963 | Combermere SC | Blackburns (Dominica) |
| 1964 | Cedar United | Empire (Dominica) |
| 1965 | Spartans SC | Combermere SC |
| 1966 | Cedar United | Combermere SC |
| 1967 | Cedar United | Spartans SC |
| 1968 | Cedar United | Combermere SC |
| 1969 | Spartans SC | Combermere SC |
| 1970 | Harlem United | Spartans SC |
| 1971 | Celtic United | — |
| 1972 | Harlem United | Saints SC |
| 1973 | Harlem United | Kensborough United |
| 1974 | Harlem United | Kensborough United |
| 1975 | — | — |
| 1976 | Kensborough United | — |
| 1977 | Kensborough United | ACS Kens |
| 1978 | Kensborough United | Harlem United |
| 1979 | Spartans SC | Saints SC |
| 1981 | Harlem United | — |
| 1983 | Harlem United | — |
| 1985 | Kensborough United | — |
| 1986 | Saints SC | — |
| 1987 | Guinness Stars | Kensborough United |
| 1988 | Kensborough United | Guinness Stars |
| 1989 | Harlem United | — |
| 1991 | Potters United | — |
| 1992 | Harlem United | — |
| 1993 | Harlem United | — |
| 1994 | Harlem United | — |
| 1995 | Harlem United | — |
| 1996 | Black Rocks | — |
| 1997 | Harlem United | Black Rocks |
| 1998 | ACS Zebians | Pointe Michel FC |
| 1999 | Harlem United | Superwoods United |
| 2000 | Harlem United | Dublanc FC |
| 2001 | Harlem United | Dublanc FC |
| 2001/02 | Kubuli All Stars | ACS Zebians |
| 2002/03 | Harlem United | — |
| 2003/04 | Harlem United | — |
| 2004/05 | Dublanc FC | Pointe Michel FC |
| 2005/06 | Harlem United | Portsmouth Bombers |
| 2006/07 | South East FC | Portsmouth Bombers |
| 2007/08 | Bath Estate FC | — |
| 2009 | Bath Estate FC | — |
| 2009/10 | Bath Estate FC | Harlem United |
| 2011/12 | Harlem United | Bath Estate FC |
| 2012/13 | Bath Estate FC | South East FC |
| 2013/14 | Portsmouth Bombers | Exodus FC |
| 2014/15 | Exodus FC | South East FC |
| 2015/16 | Dublanc FC | Bath Estate FC |
| 2016/17 | Dublanc FC | Harlem United |
| 2017/18 | — | — |
| 2018/19 | South East FC | Dublanc FC |
| 2020 | South East FC | Bath Estate FC |
| 2021 | — | — |
| 2023 | Dublanc FC | South East FC |
| 2024 | Dublanc FC | WE United |
| 2025 | Dublanc FC | Mahaut Soca Strikers |
| 2026 | Dublanc FC | South East FC |

**Rebaixados marcados na classificação:** 21 em 17 edições (só onde a tabela publicada marca a queda); quem mais caiu: Bath Estate FC (3), Kensborough United (3), Dominica Grammar School (2), Wacky Rollers (2), Mahaut Soca Strikers (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1977: ACS Kens +1
- 1999: Harlem United +2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/dma-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 36)

- **domi67 · 34:** «o/w» → «l-w»: W.O. para o visitante ("o/w")
- **domi2019 · 97:** «o/w» → «awd»: W.O. para o visitante ("o/w"), com o placar dado na nota ("awarded 0-3")
- **domi97 · 22:** «C+M Motors Potters» → «C and M Motors Potters»: o "+" no nome impedia a leitura da linha da tabela
- **domi99 · 16:** «(Sep 19)» → «[Sep 19]»: data entre parênteses
- **domi99 · 19:** «Last Round» → «[date unknown]»: rodada sem data (herdava a data de 19/9, do último jogo do 1º turno)
- **domi2010 · 43:** «[third loss for Dublanc» → «[NB: third loss for Dublanc»: nota lida como os autores dos gols
- **domi73 · 35:** «G.C. walked off;» → «G.C. walked off; awarded to Spartans]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi73 · 36:** «awarded to Spartans]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi77 · 28:** «Rovers walked off;» → «Rovers walked off; awarded to Kensborough U.]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi77 · 29:** «awarded to Kensborough U.]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[Sep 6]" do jogo de baixo não era lida)
- **domi88 · 87:** «78', Guinness Stars» → «78', Guinness Stars walked off; result stood]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi88 · 88:** «walked off; result stood]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[Oct 2]" do jogo de baixo não era lida)
- **domi2010 · 75:** «award to Icons; originally 3-0,» → «awarded to Icons; originally 3-0, Harlem used ineligible player]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo); "award to" vira "awarded to", que o leitor entende
- **domi2010 · 76:** «Harlem used ineligible player]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2014 · 30:** «Bath Estate walked off;» → «Bath Estate walked off; result stood (apparently)]»: nota do jogo quebrada em duas linhas; "result apparently stood" vira "result stood (apparently)", que o leitor comum entende (fica o placar do momento do abandono, como a tabela conta)
- **domi2014 · 31:** «result apparently stood]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2016 · 112:** «because sprinklers on the field» → «because sprinklers on the field kept popping up; result stood]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2016 · 113:** «kept popping up; result stood]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2017 · 157:** «Kensbro fielded» → «Kensbro fielded a number of ineligible players]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2017 · 158:** «a number of ineligible players]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[Nov 22]" do jogo de baixo não era lida)
- **domi2017 · 168:** «Middleham fielded» → «Middleham fielded five unregistered players]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2017 · 169:** «five unregistered players]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[Nov 27]" do jogo de baixo não era lida)
- **domi2019 · 157:** «originally 1-0, Bath» → «originally 1-0, Bath Estate fielded ineligible player]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2019 · 158:** «Estate fielded ineligible player]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2021 · 49:** «Bombers fielded» → «Bombers fielded a suspended player]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2021 · 50:** «a suspended player]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[Apr 10]" do jogo de baixo não era lida)
- **domi2021 · 100:** «LA Stars fielded» → «LA Stars fielded ineligible player]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2021 · 101:** «ineligible player]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[May 15]" do jogo de baixo não era lida)
- **domi2021 · 147:** «half-time due to» → «half-time due to inclement weather]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2021 · 148:** «inclement weather]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[Jun 26]" do jogo de baixo não era lida)
- **domi2023 · 121:** «due to injury to» → «due to injury to Dublanc 'keeper Jerome Burkard]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2023 · 122:** «Dublanc 'keeper Jerome Burkard]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2024 · 93:** «due to waterlogged» → «due to waterlogged pitch]»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2024 · 94:** «pitch]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo)
- **domi2025 · 163:** «due to an altercation» → «due to an altercation between two DS players; result stood (apparently)]»: nota do jogo quebrada em duas linhas; "result apparently stood" vira "result stood (apparently)", que o leitor comum entende (fica o placar do momento do abandono, como a tabela conta)
- **domi2025 · 164:** «between two DS players; result apparently stood]» → «»: nota do jogo quebrada em duas linhas: o resto ia para a linha de baixo (data ou outro jogo) (a data "[Jul 11]" do jogo de baixo não era lida)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **1979 · domi79:28:** [descartado] o mesmo jogo de 21/10 (Harlem Bombers 2-3 Kensborough United) repetido com o mando trocado e sem data; as tabelas da página contam um só
- **2026 · domi2026:123:** [descartado] o jogo de 18/06, abandonado por falta de luz, é o mesmo que a página dá ao Harlem United em 01/07 (awd 3-0): fica um registro só (DMA1-009)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 62)

- **1962:** a página tem só o campeão ("Arsenals") e um jogo, "Known result (possibly part of 1962/3 season)": Blackburns 1-1 Combermere, em setembro, talvez já da temporada seguinte (fica em 1962, como a página)
- **1963:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos
- **1964:** "Combermere SC withdrew before start"; a página tem uma tabela de 16/10 ("Reported Table", que conta jogos que a página não traz) e só a linha do campeão na tabela final (Thunderbirds, 8 jogos, 13 pontos): a classificação é a tabela de 16/10
- **1965:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- **1965:** o empate sem placar "Blackburns drw Combermere" entra como empate sem placar conhecido (conta o empate, sem gols; revisão de 24/12, DMA1-002), e a tabela da página fecha com os jogos dos dois; a linha do Spartans na tabela tem 8 jogos e 5-3-1 (9 jogos), como os jogos lidos
- **1966:** "Thunderbirds renamed Domfruit Rovers" (1965): o Cedar United
- **1967:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos
- **1967:** "Celtic United o/w Domfruit Rovers": W.O. para o Domfruit Rovers (a tabela conta a vitória)
- **1968:** "After problems between the clubs and the Football Association only two clubs participated in Div. I": um jogo só (Cedar United 4-2 L.I.A.T., o Combermere); o 'Keep Fit' League, dos clubes que ficaram fora da liga oficial, fica de fora; a classificação vai pelo jogo: Cedar United 1º e Combermere SC 2º (o vice pela D-02, com a nota de que a página não o chama assim; DMA1-010)
- **1969:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos; a 1ª tabela ("Reported Table", 19/9) tem "various arithmetical inconsistencies" (a página)
- **1969:** "Combermere SC renamed Emeralds SC"
- **1970:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos
- **1971:** a página não tem tabela: "Champions: Celtic United [one point ahead of Spartans and Saints]"; a classificação é só o campeão
- **1972:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- **1972:** a tabela da página dá 7-7 nos gols do Spartans; os jogos dão 7-6 (o erro é da tabela)
- **1973:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- **1973:** a tabela não fecha com os jogos em 4 clubes (Halcyon, Kensborough United, Saints e Paragons: um gol, ou um jogo que ela deixa de fora de um lado e conta do outro): erros da própria tabela; o vice é o Kensborough United, 2º no topo da tabela final ("Top Final Table")
- **1974:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- **1974:** Harlem Rovers x Spartans (21/7), abandonado com 3-1 ("awd"): a página não diz a quem os pontos foram dados; fica decidido fora de campo, sem placar e fora das somas (a tabela da página também não o conta)
- **1974:** a tabela dos jogos conhecidos deixa de fora o "Harlem Rovers bt Potters United" (sem data); a tabela final da página tem só os 3 primeiros (Harlem Rovers, Kensborough United e Spartans): a classificação é a dos jogos conhecidos, com o campeão e o vice da tabela final no topo
- **1977:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo
- **1977:** o Harlem Rovers saiu da liga depois do abandono de 4/9 (os 11 jogadores suspensos; o jogo foi dado ao Kensborough United); a página diz "matches Harlem Rovers presumably annulled", mas a tabela dela ainda os conta, e os jogos ficam
- **1977:** a tabela não fecha com os jogos em 3 clubes (Kensborough United, Gutter Crowns/Potters United e Saints: um empate ou um jogo a mais ou a menos): erros da própria tabela; o campeão da lista e da página é o Kensborough United, 3º na tabela dos jogos conhecidos (o ACS Kens, outro clube, é o 1º dela)
- **1978:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos
- **1978:** "Harlem Rovers renamed DCP Harlem Bombers"
- **1979:** Kensborough United x Harlem Bombers aparece duas vezes ("[Oct 21] Harlem Bombers 2-3 Kensborough United" e, sem data, "Kensborough United 3-2 Harlem Bombers", num turno único): fica o de 21/10
- **1979:** a tabela dos jogos conhecidos não conta o Spartans 8-3 7up Potters; a classificação é a tabela final publicada ("Reported Final Table", 6 jogos por clube; a página avisa "total goal difference +2")
- **1985:** título dividido entre Kensborough United e Harlem Bombers (lista da RSSSF: "(shared)"; D-07): o Kensborough United fica no campeão e o Harlem United (o Harlem Bombers) no co-campeão
- **1986:** a página tem só um jogo (Guinness Stars 15-1 Celtic United: os 6 gols de Earl White ficam no texto dos autores, sem os outros 9) e o campeão (Heineken Saints)
- **1987:** a tabela final dá só os jogos e os pontos de cada clube (o campeão, Guinness Stars, também 8-2-1); a página: "missing matches not played"
- **1987:** o "Bottlers Saint Joseph" é o Kubuli All Stars, ligado pelo nome da vila e do patrocinador (D-215)
- **1988:** a temporada completa (36 jogos); Guinness Stars x Saint Joseph (1/10) foi abandonado com 1-2 e o placar ficou ("result stood")
- **1988:** o "Bottlers Saint Joseph" é o Kubuli All Stars, ligado pelo nome da vila e do patrocinador (D-215)
- **1997:** a página avisa: "the total goal difference is -3" (erro da tabela)
- **1998:** o vice é o Pointe Michel ("runners-up were Point Michel"; o ACS Zebians foi campeão invicto)
- **1999:** a página tem só o último jogo do 1º turno, o da última rodada e a linha do campeão na tabela final; o vice (Superwoods United, de Dublanc) vem da tabela final, sem números; os outros 7 clubes aparecem só pelo nome e ficam fora da classificação
- **2000:** um jogo (Harlem Bombers 1-2 Dublanc Strikers) e o topo da tabela (os dois com 13 pontos)
- **2001/02:** a fase de grupos (dois grupos de 5) e o playoff final (6 clubes, "decided by end of January 2002"), só com as tabelas: a classificação é a tabela do playoff final e, depois, os outros 4 clubes dos grupos, por pontos; o St. Joseph, campeão do playoff, é o Kubuli All Stars da lista; o Strikers (Dublanc), 2º do grupo A, não está no playoff
- **2002/03:** só o jogo de 29/12/2002 (Harlem United 2-0 ACS Zebians), que deu o título ao Harlem United ("Harlem United (Newtown) [aka Harlem Bombers] champions")
- **2004/05:** a tabela final e um jogo (Dublanc 1-0 Bombers, 6/3/2005); o "Labour Bath Estate", rebaixado, é o Bath Estate FC (volta à 1ª divisão em 2006/07 como 4D Bath Estate)
- **2005/06:** duas tabelas do meio do campeonato (a 1ª com "2 more goals scored than conceded"; a 2ª sem os gols) e o topo da tabela final (Harlem United 14 9-2-3 29 pontos, Indian River Inn Bombers 14 8-4-2 28): os dois ficam no alto com os números do topo da tabela final e os outros 6 com os da 2ª tabela, com a nota (DMA1-006); Harlem U. x Itassi não foi jogado ("n/p")
- **2006/07:** dois jogos abandonados, sem valer (ACS Zebbians x Fone Shack Bombers, com 1-0, e Harlem United x Fone Shack Bombers, por falta de segurança); o topo da tabela final tem só o campeão (Sagicor South East United, 31 pontos), o vice (Fone Shack Bombers United, 14 jogos e 29 pontos), o 7º (Cable&Wireless Pointe Michel, 14 jogos) e o 8º, o ACS Zebbians, rebaixado (14 jogos, "[1 pt behind]"): a classificação é esse topo, com as posições da página (DMA1-001, DMA1-006)
- **2006/07:** os jogos de fevereiro e março vêm só com a data, sem rodada (o "Round 7" fica só sobre os de 25 e 26/11; DMA1-008)
- **2009:** a página tem parte dos jogos (de fevereiro a maio de 2009), sem tabela: "Champions: Bath Estate"; "Bath Estate won 2 matches; Sagicor drew 1 match" (25 e 26/4) fica de fora, sem os adversários
- **2009/10:** o Harlem United x Quick Zone Icons de 21/2 (3-0 em campo) foi dado ao Quick Zone Icons ("Harlem used ineligible player"); Bath Estate x Quick Zone Icons (3/10) foi abandonado com 4-1; dois "bt" sem o adversário ("Quick Zone Icons bt [?]", "Dublanc Strikers bt [?]") ficam de fora; campeão Bath Estate e vice Harlem United (a página: "Top of Table (May 6)" só com os nomes e "Runners-up"): a classificação é só os dois, sem números (a tabela de outubro, depois de 3 rodadas, não é a final; DMA1-006)
- **2009/10:** o "Starrin and Sons St. Joseph" é o Kubuli All Stars, ligado pelo nome da vila e do patrocinador (D-215)
- **2011/12:** a página tem só os jogos conhecidos ("Known results") e a tabela feita com eles ("Table (based on known results)"), que a classificação usa, com o campeão da lista no topo; ela fecha com os jogos ("[*] missing goals of one match": os "bt", sem placar); "Harlem United bt Wacky Rollers [reported 3-1 in Oct 2011 but apparently not valid for league]"
- **2013/14:** a página tem os jogos das 9 primeiras rodadas e parte das outras 5 (os outros vêm com "-", sem placar) e a tabela depois da 9ª rodada; da tabela final, só os dois primeiros (Northern Concrete & Steel Bombers, campeão em 23/2, e Exodus): a classificação é a tabela da 9ª rodada, com o campeão e o vice no topo
- **2013/14:** Bombers x Bath Estate (31/8) foi abandonado com 3-0 e o placar ficou ("result apparently stood")
- **2015/16:** o Aicons desistiu no returno ("all remaining matches awarded 0-3 against them"); Harlem United x Bath Estate foi abandonado com 4-0 e o placar ficou ("result stood")
- **2016/17:** o empate sem placar "South East drw Exodus" (16ª rodada) entra como empate sem placar conhecido (conta o empate, sem gols; revisão de 24/12, DMA1-002): a tabela da página ("based on known results") fecha com os jogos
- **2016/17:** o Kensbro foi suspenso depois de três W.O. seguidos e perdeu os outros jogos por W.O. ("awarded 3-0"); Pointe Michel x Bombers (7/1) não foi jogado ("postponed due to colour clash uniforms") e depois foi dado ao Pointe Michel
- **2017/18:** campeonato abandonado depois de 4 rodadas (os estragos do furacão Maria): a classificação é a tabela da página; o "[C]" da tabela marca o campeão anterior (Dublanc), não um título
- **2018/19:** a tabela final não fecha com os jogos em 9 clubes, todos nos gols dos "bt"/"lt" (a página diz só quem venceu; a tabela conta os gols, que não se sabem); os dois empates sem placar ("Exodus drw Wacky Rollers" e "South East drw Bath Estate") entram como empate sem placar conhecido (contam o empate, sem gols; revisão de 24/12, DMA1-002)
- **2018/19:** 4 jogos com a data com interrogação na página ("[Sep 2?]", "[Sep 16?]", "[Sep 22?]", "[Sep 29?]") ficam sem data (a data incerta não vale, RC5-059), com a data provável na observação; o ogol dá as mesmas datas (DMA1-007)
- **2018/19:** Wacky Rollers x Bath Estate não foi jogado ("presumably not refixtured"): os dois ficam com 17 jogos; Soca Strikers x Harlem United (16/2) foi abandonado com 2-1 e completado em 28/3 (fica o placar final, 2-1)
- **2020:** a página "2019/20" ("Premier League 2020", de janeiro a outubro de 2020, com a parada da covid-19); aqui "2020", como a lista
- **2021:** campeonato abandonado (lista: "abandoned"): a classificação é a tabela da parada ("Table at abandonment"); o "[C]" da tabela marca o campeão anterior (Sagicor South East), não o de 2021
- **2025:** DS FC x Bombers (julho) foi abandonado com 0-5 e o placar ficou ("result apparently stood")
- **2026:** Harlem United x WE United (18/6) foi abandonado (falta de luz) e depois dado ao Harlem United (3-0, 1/7): um registro só, o de 1/7, com a observação do abandono (DMA1-009)
- **2007/08:** a página tem só o campeão e "Relegated: RIC Kensbro": o Kensborough United entra no fim da classificação, sem números, como rebaixado (DMA1-001)
- **2012/13:** mando do ogol (o cache da coleta): o ogol põe cada par uma vez em casa de cada um, e os jogos que ele tem ao contrário da ordem da página trocam de mando, com a observação (a Dominica News Online confirma o Bath Estate 5-1 Pointe Michel de 26/11/2012 "at Poree in Pointe Michel"; DMA1-011); nas outras edições o mando é o da ordem da página (nominal)

### Identidade dos clubes

Regras em `coleta/dma-1/clubes_dma.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Dominica: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesd/domichamp.html, em data/coleta/dma-1/rsssf/) e as notas de troca de nome das páginas das temporadas. Os nomes de
patrocinador saem ("DCP", "Harris Paints", "KFC", "Promex", "Heineken", "Coca Cola", "Sagicor", "Scotia Bank", "Happi",
"CCCUL", "RC Grand Bazaar", "RIC", "Antilles", "Petro Caribe", "LIME", "Cable & Wireless", "NAGICO", "Kairi FM"...):
- Harlem United (Newtown) = Harlem Rovers (até 1978) = Harlem Bombers/DCP Harlem Bombers (até 2002) = Harlem United, Harris
  Paints Harlem, KFC, Caribbean Cool e Promex Harlem United (a lista: "called Harlem Rovers until 1978 and Harlem Bombers until
  2002"); o "Harlem Rocks" (reserva, 2002/03) e o "Harlem United SC B" são de baixo e ficam de fora;
- Cedar United (Newtown) = Thunderbirds (até 1964) = Domfruit Rovers (1965 a 1967) ("Thunderbirds renamed Domfruit Rovers",
  "Domfruit Rovers renamed Cedar United"; a lista: "4 Cedar United [2 as Domfruit Rovers and 1 as Thunderbirds]");
- Combermere SC (Roseau) = L.I.A.T. (1968: "LIAT aka Combermere") = Emeralds SC (1969 a 1971: "Combermere SC renamed Emeralds
  SC");
- Saints SC (Goodwill) = Heineken Saints = Coca Cola Saints; o ACS Zebians (Zebbians), também de Goodwill, é outro clube (os
  dois jogam juntos em 1997);
- Kensborough United (Roseau) = Kensbro SC = Antilles Kensbro = RIC Kensboro/Kensbro (a lista: "5 Antilles Kensborough [4 as
  Kensborough United]"); o ACS Kens (1976 a 1979) é outro clube: joga contra o Kensborough United em 1977, 1978 e 1979;
- Potters United (Pottersville) = 7up Potters = C&BM Potters = C+M Motors Potters = Potters SC; a "Gutter Crowns/Potters United"
  de 1977 (time juntado dos dois) fica à parte;
- Gutter Crowns (Gutter) = Gutter Crown; Halcyon = Halcyons (Goodwill);
- Kubuli All Stars (Saint Joseph) = St. Joseph (2001 e 2001/02: o campeão de 2001/02 na página é o "St. Joseph", na lista o
  "Kubuli All Stars FC (Saint Joseph)") = Starrin and Sons St. Joseph (2009/10) = Bottlers Saint Joseph (1987 e 1988: o clube
  de Saint Joseph com o nome do patrocinador, como os outros; D-215, opção A: juntos, com a observação "ligado pelo nome da
  vila e do patrocinador"); o Exodus FC (Saint Joseph) é outro clube;
- Pointe Michel FC = Dennis Labassiere Pointe Michel (1987, 1988) = Madech, Cable & Wireless (C&W), LIME, Sam Martin e Petro
  Caribe Pointe Michel; o DS FC (Pointe Michel, de 2025) é outro clube;
- Bath Estate FC (Roseau) = Centre Bath Estate (a lista) = Madech Bath Estate (1987, 1988) = Labour Bath Estate (2004/05,
  rebaixado; volta em 2006/07) = 4D Bath Estate = Scotia Bank Bath Estate = Happi Bath Estate;
- Dublanc FC = Dublanc Strikers (2000; "Strikers" em 2001 e 2001/02) = RC Grand Bazaar Dublanc = Dublanc SC = CCCUL Dublanc (a
  lista: "Dublanc FC [includes Dublanc Strikers SC]"); o Superwoods United (Dublanc), vice de 1999, fica à parte por falta de
  fonte que o ligue;
- South East FC (La Plaine) = South East Combined (2001, 2001/02) = Sagicor South East (United);
- Portsmouth Bombers = Bombers (2001/02) = Indian River Inn, Fone Shack, NAGICO, Northern, Northern Concrete & Steel e LA
  Enterprises Bombers (de Portsmouth: não é o Harlem Bombers); o "Portsmouth" de 1978 fica à parte;
- Aicons FC = Quick Zone Icons (2009/10; o "Quik Zone AI-Cons" da liga de Newtown, promovido em 2009);
- Exodus FC (Saint Joseph) = Kairi FM e Kelver Darroux Exodus; Middleham United (Cockrane) = Signman e Dr. Mac Middleham United;
  Mahaut Soca Strikers = Belfast Estate (Mahaut) Soca Strikers = Mahaut Soccer Strikers SC = "Mahaut";
- separados por falta de fonte que os ligue: Guinness Stars (1986 a 1988) e Blue Stars (1999 a 2001/02; a Mackeson Soccer
  Championship de 1986 tem um "Guinness Blue Stars"); JD Rocks (Newtown, 1988) e Black Rocks (Roseau, campeão de 1996);
  7up Crusaders (1969, 1971) e o Roundabout Crusaders da 2ª divisão; Los Santos (1969, 1970) e o Saints SC (os dois jogam em
  1969 e 1970);
- homônimo de clube do banco leva o país: Arsenal, Empire, Shamrock, Blackburns e Portsmouth (Dominica).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (21) e com parte dos jogos (27):** sem página, só o campeão: 1961, 1981, 1983, 1985, 1989 e 1991 a 1996; página só com o campeão: 1958, 1959, 1976, 1998, 2003/04 e 2007/08; só a tabela: 1987, 1997, 2001 e 2001/02 (grupos e playoff final). Com parte dos jogos: os "Known results" de 1963 a 1979 (1966 é completo), os jogos soltos de 1962, 1968, 1975, 1986, 1999, 2000, 2002/03 e 2004/05, e 2005/06, 2006/07, 2009, 2009/10, 2011/12 e 2013/14.
- **Edições sem jogos** (21): 1958, 1959, 1961, 1976, 1981, 1983, 1985, 1987, 1989, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2001, 2001/02, 2003/04, 2007/08.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 11 títulos só com o campeão, sem página da RSSSF (1961, 1981, 1983, 1985, 1989 e 1991 a 1996). Mais 6 páginas só com o campeão (1958, 1959, 1976, 1998, 2003/04 e 2007/08) e 4 só com a tabela (1987, 1997, 2001 e 2001/02). Fonte que resolveria: a DFA (Dominica Football Association) ou os jornais da época (The Chronicle, Dominica Star, The Sun).
- 27 edições com parte dos jogos: os 'Known results' de 1963 a 1979, os jogos soltos de 1962, 1968, 1975, 1986, 1999, 2000, 2002/03 e 2004/05, e 2005/06, 2006/07, 2009, 2009/10, 2011/12 e 2013/14. Os empates sem placar ('drw') entram como empate sem placar conhecido (DMA1-002), e a 2016/17 fecha com a tabela; a 2018/19 ainda diverge, nos gols dos 'bt'/'lt' sem placar. Só 1 gol com autor; hora, estádio e cartões não existem na fonte.
- Identidades decididas em 24/12: Bottlers Saint Joseph (1987-88) e Starrin and Sons St. Joseph (2009/10) = Kubuli All Stars, com a observação (D-215 A). A confirmar: Guinness Stars x Blue Stars (a Mackeson de 1986 tem um 'Guinness Blue Stars'); Superwoods United (Dublanc, vice de 1999) x Dublanc FC; JD Rocks x Black Rocks; o 'Portsmouth' de 1978 x Portsmouth Bombers. Ficaram fora a 2022 ('not held', só a Patrick John's Cup), 1980 (fora da lista), a 2010/11 (até haver 2ª fonte do título do Bombers; D-216 A), as copas e as divisões de baixo.
- 2012/13: o mando vem do ogol (22 jogos trocados, com a observação). Aberto (parte do DMA1-011): Aicons x Wacky Rollers de 23/09/2012, que o ogol põe em 02/09: não casa com segurança e fica a ordem da página. Nas outras edições com jogos, o mando é nominal (a ordem da página).
- ogol: a liga está em /competicao/liga-dominica/2630 (a edição de 2026 é /edicao/liga-dominica-2026/212927), com rótulos de ano deslocados ('1964-65', '1980-81') e edições soltas ('premier-league-2014-2015', 'premier-league-2020', 'dominica-premier-league-2012'): só para os escudos, baixado pelo baixar_ogol.py (46 temporadas, 1964/65 a 2025, em data/cache/ogol-dma-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/dma-1.md`):

- DMA1-001 (alta) B rebaixados — 1986; 2006/07; 2007/08: domi86 linha 19: "Relegated: Celtic United"; domi07 linhas 51-52: "7.Cable&Wireless Pointe Michel 14" e "8.ACS Zebbians 14 [1 pt behind] Relegated"; domi08 linha 15: "Relegated: RIC Kensbro". Nenhum dos três joga a 1ª no
- DMA1-002 (media) C jogos (drw) — 1965; 2016/17; 2018/19: domi65 ("Blackburns drw Combermere"); domi2017 (16ª rodada, "South East drw Exodus", "[*] missing goals match round 16"); domi2019 linhas 46-47 ("[Sep 2?] Exodus drw Wacky Rollers") e 66-67 ("[Sep 22] South East drw Bath
- DMA1-003 (media) D artilheiros — 2004/05: domi05: a página tem um jogo só (Dublanc 1-0 Bombers, 06/03/2005, gol de Kelly Peters aos 73) e não dá artilheiro; a contagem de 1 jogo não é o artilheiro da edição. A RSSSF dá artilheiro em 1986 (Earl White, Guinness St
- DMA1-004 (media) A edições e títulos — 2010/11: The Sun (Dominica), 11/03/2013, "Premier League": "Sam Martin Pointe Michel beat the 2010-2011 champions Northern Concrete & Steel Bombers 2-1"; The Sun, 28/01/2013, "Harlem primed for 2013 campaign": "former champions a
- DMA1-005 (media) E clubes (identidade) — 1987; 1988; 2009/10: Provas de que St. Joseph = Kubuli All Stars em 1997-2002: domi97 ("Kubuli All Stars - St. Joseph"), domi02 (campeão "St. Joseph") x domichamp (2002 "Kubuli All Stars FC (Saint Joseph)"). A favor de juntar 1987-88: a list
- DMA1-006 (media) B classificação — 2005/06; 2006/07; 2009/10: domi06 linhas 83-86 ("Top of Final Table": 1.Harris Paints Harlem United 14 9 2 3 29 Champions; 2.Indian River Inn Bombers 14 8 4 2 28); domi07 linha 49 ("2.Fone Shack Bombers United 14 ... 29"); domi2010 linhas 49-52 ("
- DMA1-007 (baixa) C datas — 2006/07; 2018/19: domi07 linha 35-36; domi2019 linhas 63-64, 68-69, 77-78. O ogol dá 16/09, 22/09 e 29/09/2018 para os três de 2018/19 (https://www.ogol.com.br/jogo/2018-09-16-pointe-michel-wacky-rollers/7450454 ; .../2018-09-22-gb-dublan
- DMA1-008 (baixa) C jogos (rodada) — 2006/07: domi07 linhas 23-44: "Round 7" só sobre os jogos de 25 e 26/11/2006; os de fevereiro e março vêm só com a data, sem rodada | SUGESTÃO: rodada em branco nesses 6 jogos (Pointe Michel x South East e Portsmouth Bombers x Ha
- DMA1-009 (baixa) C jogos (repetido) — 2026: domi2026 linhas 123 e 130: o jogo de 18/06 foi abandonado e depois dado ao Harlem United (3-0); é o mesmo jogo, decidido fora de campo | SUGESTÃO: um registro só, o de 01/07 (awd 3-0), com a observação "abandonado em 18/
- DMA1-010 (baixa) B classificação — 1968: domi68 linhas 12-18: "only two clubs participated in Div. I"; "[Jul 21] Cedar United 4-2 L.I.A.T."; "'Champions': Cedar United" | SUGESTÃO: acrescentar Combermere SC em 2º (1 jogo, 0-0-1, 2-4, 0 pontos) e Cedar United co
- DMA1-011 (baixa) C jogos (mando) — 2012/13; 2018/19; 2021 e outras: ogol (cache da coleta, 2012/13): 23 dos 72 jogos com o mando trocado, e cada par uma vez em casa de cada um (revisao/DMA1/dma_comparar_ogol.txt). Dominica News Online, 26/11/2012: o Bath Estate 5-1 Pointe Michel foi "at 
- DMA1-012 (baixa) A textos — 1987; 1998; 1999; 2000; 2006/07: domi87 (tabela de 8 clubes); domichamp (só campeões); domi98 ("runners-up were Point Michel", sem final); domi99 (topo da tabela final, "2.Superwoods United"); domi00 (topo da tabela); domi07 (topo da tabela final) | SUG

## 10. Arquivos e comandos

Código em `coleta/dma-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Dominica para data/coleta/dma-1/rsssf/: a lista de campeões |
| `clubes_dma.py` | Identidade dos clubes da 1ª divisão de Dominica: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Dominica (dma-1), uma por título, como na lista de campeões da RSSSF (tablesd/domichamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Dominica, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Dominica e grava o pacote em data/coleta/dma-1/pacote/ e o relatório em docs/coleta/dma-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Dominica nas páginas da RSSSF (data/coleta/dma-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/dma-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-dma-1/`.
- Pacote: `data/coleta/dma-1/pacote/`; relatório: `docs/coleta/dma-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/dma-1/baixar_rsssf.py
python coleta/dma-1/importar.py
python coleta/dma-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py dma-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

