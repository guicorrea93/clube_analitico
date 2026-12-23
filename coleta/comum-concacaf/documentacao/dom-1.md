# Campeonato Dominicano (`dom-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/dom-1/pacote/`, do código `coleta/dom-1/` e do relatório `docs/coleta/dom-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 48, de 1970 a 2025/26; 29 sem jogos.
- **Jogos:** 1623 (1605 com placar); **gols:** 4405; **gols com autor:** 397 (9%); **cartões:** 0.
- **Clubes:** 52; **artilheiros:** 10 edições com artilheiro (11 linhas, com empates).
- **Classificação final:** 48 edições; **tabelas publicadas guardadas para conferência:** 204 linhas.
- **No banco:** sim; **último commit do pacote:** 56be6d25.
- **Observação da competição:** 1ª divisão da República Dominicana de 1970 a 2025/26, uma edição por título, como a lista de campeões da RSSSF: o Campeonato Nacional de 1970 a 2000/01 (só o campeão; anos sem campeão conhecido sem edição), a Liga Mayor de 2001/02 a 2014 (e o Campeonato Nacional em 2005 e 2006, sem Liga Mayor) e a Liga Dominicana de Fútbol de 2015 a 2025/26.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão da República Dominicana (dom-1), uma por título, como na lista de campeões da RSSSF
(tablesd/domrepchamp.html). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo, 48 edições):

- Campeonato Nacional de 1970 a 2000/01 (26): a principal competição do país; só o campeão (a RSSSF não tem páginas). Os
  anos "not known" (1979-80, 1982-83) e "no competition" (1996) não têm edição.
- Liga Mayor (2001/02 a 2014) e Liga Dominicana de Fútbol (2015 a 2025/26), 20 títulos: 2001/02, 2002/03 e 2004/05 só com o
  campeão (sem página); as outras com a página da temporada (domrepAA.html, domrepAAAA.html).
- Campeonato Nacional de 2005 e 2006: sem Liga Mayor nesses anos, foi a competição mais alta (nota da RSSSF na lista).
  Os de 2001/02 a 2003/04 ficam de fora (eram o 2º nível, abaixo da Liga Mayor).
- 2026/27 (domrep2027.html) fica para depois da final.
```

**Edições:** 48, uma por título, como a lista de campeões da RSSSF (`domrepchamp.html`). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo): o Campeonato Nacional de 1970 a 2000/01 (os anos "not known", 1979-80 e 1982-83, e o "no competition" de 1996 não têm edição); a Liga Mayor de 2001/02 a 2014 (2003/04, 2005/06 e 2007/08 sem competição) e o Campeonato Nacional de 2005 e 2006, o mais alto nesses anos sem Liga Mayor (os de 2001/02 a 2003/04 eram o 2º nível e ficam de fora); a Liga Dominicana de Fútbol de 2015 a 2025/26. A 2026/27 (`domrep2027.html`) fica para depois da final.

**Clubes:** nomes e identidades no começo de `coleta/dom-1/clubes_dom.py` (CD/Deportivo/Atlético Pantoja; Barcelona FC = Barcelona Atlético = Bancredicard (nome de época, D-82); Escuela Jorge Bauger = Bauger FC; Don Bosco (Moca) = Moca FC; Don Bosco (Jarabacoa) = SDB Jarabacoa = Don Bosco Jarabacoa (2005-2014), separado do Jarabacoa FC (2018 em diante, D-81); "La Romana" de 2005 e 2007 separado do Delfines del Este (D-83); San Cristóbal FC e Atlético San Cristóbal, Domingo Savio e Atlético Vega Real, Baninter e Don Bosco Jarabacoa (D-85), Salcedo e Salcedo FC (D-86) separados; em 2006, as seleções provinciais com nome de clube de outro ano ficam em cadastros "(seleção provincial)", D-84). Homônimos de clubes do banco levam o país: Sporting (República Dominicana), Santos (República Dominicana), San Cristóbal FC (República Dominicana), Atlético San Cristóbal (República Dominicana).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2007.
- **Edições sem tabela para conferir** (31): 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1981, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1997, 1998, 1999, 2000/01, 2001/02, 2002/03, 2004/05, 2005, 2006.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2007 (81 de 80), 2010 (84 de 79), 2011/12 (30 de 29), 2015 (96 de 95), 2024 (121 de 120).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 9 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 8 | 206 | 86% | 0% | 93% | 0% | 0% | 0% | 41% | 0.0 |
| 2010s | 9 | 796 | 100% | 0% | 95% | 0% | 0% | 0% | 6% | 0.0 |
| 2020s | 6 | 621 | 100% | 0% | 94% | 0% | 0% | 0% | 1% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970 a 2004/05: 0 clubes
- 2005: 13 clubes
- 2006: 17 clubes
- 2007: 8 clubes
- 2009: 7 clubes
- 2010: 8 clubes
- 2011/12: 5 clubes
- 2012/13: 8 clubes
- 2014: 12 clubes
- 2015 a 2017: 10 clubes
- 2018: 12 clubes
- 2019: 11 clubes
- 2020: 8 clubes
- 2021: 10 clubes
- 2022: 8 clubes
- 2023: 9 clubes
- 2024: 8 clubes
- 2025/26: 10 clubes

**Pontos por vitória:**

- 1970 a 2025/26: 3

**Nome oficial:**

- 1970 a 2000/01: Campeonato Nacional de Fútbol <ano>
- 2001/02 a 2004/05: Liga Mayor de Fútbol <ano>
- 2005 a 2006: Campeonato Nacional de Fútbol <ano>
- 2007 a 2014: Liga Mayor de Fútbol <ano>
- 2015 a 2025/26: Liga Dominicana de Fútbol <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1970 a 2004/05: sem jogos (só a tabela final)
- 2005 a 2006: jogos incompletos; pontos corridos + mata-mata
- 2007 a 2012/13: pontos corridos
- 2014: 2 grupos + mata-mata
- 2015 a 2018: pontos corridos + mata-mata
- 2019: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2020: 2 grupos + mata-mata
- 2021 a 2025/26: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2005: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2015: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2016: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2017: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2018: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2019: Apertura (liga); Semifinal do Apertura (mata_mata, ida_volta); Final do Apertura (mata_mata, jogo_unico); Clausura (liga); Semifinal do Clausura (mata_mata, ida_volta); Final do Clausura (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2020: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2022: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2024: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025/26: Primeira fase (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 30 edições
- RSSSF: 18 edições

**Observações das edições:**

- 1970: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1971: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1972: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1973: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1974: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1975: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1976: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1977: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1978: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1981: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1984: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1985: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1986: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1987: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1988: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1989: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1990: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1991: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1992: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1993: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1994: só o campeão e o vice (lista da RSSSF: "Bancredicard bt Baninter", a final sem placar)
- 1995: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1997: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1998: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 1999: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 2000/01: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada (32ª edição)
- 2001/02: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada; o vice (Moca FC) só pela Wikipédia es (Primera División de República Dominicana, tabela de campeões da Liga Mayor)
- 2002/03: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada
- 2004/05: só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada; o vice (Moca FC) só pela Wikipédia es (Primera División de República Dominicana, tabela de campeões da Liga Mayor)
- 2005: jogos incompletos: a página da RSSSF não tem todos os jogos da 1ª fase (faltam jogos da Zona Sur) e as tabelas finais só têm os pontos
- 2006: jogos incompletos: a página da RSSSF tem só parte dos jogos da 1ª fase (por zona, sem tabelas) e o mata-mata

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Moca FC: 13
- Atlético Pantoja: 6
- Barcelona Atlético: 5
- Cibao FC: 5
- UASD: 4
- PUCMM: 3
- España FC: 2
- Baninter: 2
- San Cristóbal FC (República Dominicana): 1
- Santos (República Dominicana): 1
- Domingo Savio: 1
- Don Bosco Jarabacoa: 1
- La Vega: 1
- Atlántico FC: 1
- Universidad O&M: 1
- Salcedo FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970 | España FC | — |
| 1971 | España FC | — |
| 1972 | PUCMM | — |
| 1973 | PUCMM | — |
| 1974 | PUCMM | — |
| 1975 | Moca FC | — |
| 1976 | Moca FC | — |
| 1977 | Moca FC | — |
| 1978 | Moca FC | — |
| 1981 | UASD | — |
| 1984 | Moca FC | — |
| 1985 | Moca FC | — |
| 1986 | Moca FC | — |
| 1987 | Moca FC | — |
| 1988 | UASD | — |
| 1989 | UASD | — |
| 1990 | UASD | — |
| 1991 | Barcelona Atlético | — |
| 1992 | Barcelona Atlético | — |
| 1993 | San Cristóbal FC (República Dominicana) | — |
| 1994 | Barcelona Atlético | Baninter |
| 1995 | Moca FC | — |
| 1997 | Santos (República Dominicana) | — |
| 1998 | Domingo Savio | — |
| 1999 | Moca FC | — |
| 2000/01 | Atlético Pantoja | — |
| 2001/02 | Baninter | Moca FC |
| 2002/03 | Baninter | — |
| 2004/05 | Atlético Pantoja | Moca FC |
| 2005 | Don Bosco Jarabacoa | Bayaguana |
| 2006 | La Vega | San Cristóbal (seleção provincial) |
| 2007 | Barcelona Atlético | Atlético Pantoja |
| 2009 | Atlético Pantoja | San Cristóbal FC (República Dominicana) |
| 2010 | Moca FC | Domingo Savio |
| 2011/12 | Atlético Pantoja | Bauger FC |
| 2012/13 | Moca FC | Don Bosco Jarabacoa |
| 2014 | Moca FC | Don Bosco Jarabacoa |
| 2015 | Atlético Pantoja | Atlántico FC |
| 2016 | Barcelona Atlético | Cibao FC |
| 2017 | Atlántico FC | Atlético Pantoja |
| 2018 | Cibao FC | Atlético San Francisco |
| 2019 | Atlético Pantoja | Cibao FC |
| 2020 | Universidad O&M | Delfines del Este |
| 2021 | Cibao FC | Atlético Vega Real |
| 2022 | Cibao FC | Atlético Pantoja |
| 2023 | Cibao FC | Moca FC |
| 2024 | Cibao FC | Universidad O&M |
| 2025/26 | Salcedo FC | Cibao FC |

**Rebaixados marcados na classificação:** 1 em 1 edições (só onde a tabela publicada marca a queda); quem mais caiu: Atlético San Cristóbal (República Dominicana) (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2019: Moca FC -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/dom-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **domrep07a · 106:** «Carlos Minaya 80: Francisco» → «Carlos Minaya 80; Francisco»: dois-pontos no lugar do ponto e vírgula
- **domrep2018 · 317:** «{Sep 16]» → «[Sep 16]»: chave no lugar do colchete na data
- **domrep2018 · 321:** «{Sep 18]» → «[Sep 18]»: chave no lugar do colchete na data
- **domrep2024 · 117:** «{May 5]» → «[May 5]»: chave no lugar do colchete na data

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 11)

- **2015 · domrep2015:51:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube (Moca x Bauger no Estadio Bragaña García, casa do Moca)
- **2015 · domrep2015:149:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube
- **2016 · domrep2016:136:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos
- **2016 · domrep2016:154:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos
- **2018 · domrep2018:56:** [inverter = True] o transfermarkt dá o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos
- **2018 · domrep2018:117:** [inverter = True] o transfermarkt dá o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos
- **2023 · domrep2023:69:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos
- **2023 · domrep2023:262:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos
- **2023 · domrep2023:268:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube
- **2023 · domrep2023:301:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube
- **2024 · domrep2024:40:** [inverter = True] o transfermarkt e a Wikipédia (es) dão o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **2005 · domrep06:44:** tabela da Zona Norte depois da 2ª rodada
- **2005 · domrep06:53:** tabela da Zona Sur depois da 2ª rodada

### Divergências entre fontes já explicadas (`EXPLICACOES`, 20)

- **1975:** campeão Moca FC pela lista da RSSSF; a mesma página da RSSSF também diz que o Moca foi 3º em 1975 ("Moca, who finished 4th in 1972, 2nd in 1973 and 3rd in 1975"); a Wikipédia es (Moca FC) conta o título de 1975 nos 13 do clube, e a en dá 1975 como "Unknown"
- **1984:** campeão Moca FC pela lista da RSSSF e pela Wikipédia es (Moca FC, 13 títulos); a Wikipédia en dá 1984 como "Unknown"
- **2001/02:** vice Moca FC só pela Wikipédia es (Primera División de República Dominicana, tabela de campeões da Liga Mayor: "2001-02 | Baninter Jarabacoa FC | Moca FC"); a RSSSF não dá o vice (DOM1-010)
- **2004/05:** vice Moca FC só pela Wikipédia es (Primera División de República Dominicana, tabela de campeões da Liga Mayor: "2004-05 | Deportivo Pantoja | Moca FC"); a RSSSF não dá o vice (DOM1-010)
- **1994:** campeão e vice pela lista da RSSSF ("Bancredicard bt Baninter": a final, sem placar)
- **2005:** Campeonato Nacional (XXXVI Torneo Nacional): sem Liga Mayor em 2005, a competição mais alta do ano (nota da lista da RSSSF); 1ª fase por zonas (Norte e Sur), quartas, semifinais, 3º lugar e final
- **2005:** a página não tem todos os jogos da Zona Sur ("Sporting and Bayaguana apparently have various matches in hand") e as tabelas finais só têm os pontos: as tabelas depois da 2ª rodada ficam fora da conferência
- **2005:** semifinais Jarabacoa bt Sporting e Bayaguana bt La Romana: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **2006:** Campeonato Nacional (XXXVII Torneo Nacional): sem Liga Mayor em 2006, a competição mais alta do ano; a página tem só três rodadas e algumas datas da 1ª fase (por zona, sem tabelas) e o mata-mata; a classificação é o campeão (La Vega) e o vice da final (San Cristóbal)
- **2006:** "Under-17" (Zona Este) é a seleção sub-17 da República Dominicana
- **2006:** equipes das províncias (D-84, DOM1-007): nenhuma se liga a clube; San Cristóbal, La Romana, Puerto Plata, Bayaguana, Salcedo e Castillo, que têm o nome de um clube de outro ano, ficam em cadastros "(seleção provincial)"
- **2006:** campeão: a RSSSF (lista e página) dá "La Vega", a Wikipédia es "La Vega (selección provincial)"; a Wikipédia en dá o título ao Domingo Savio (La Vega): fica o da RSSSF
- **2007:** Moca x Jarabacoa "drw" (empate sem placar): fica de fora (os empates sem placar não entram), e a tabela publicada, que conta o jogo, diverge do Moca FC e do Jarabacoa FC em um empate
- **2007:** Casa España bt Dep. Pantoja e Barcelona bt Jarabacoa: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **2007:** campeão Barcelona FC, vice Deportivo Pantoja ("Runners-Up" da página e a tabela)
- **2010:** "remaining matches not played due to irrelevance": os jogos que faltavam não foram jogados (n/p)
- **2019:** Apertura e Clausura são fases da edição; a Gran Final entre os campeões dos dois (Atlético Pantoja x Cibao FC) decide o título; a Tabla Anual fica fora do trecho
- **2019:** classificação pela D-02 (DOM1-002): campeão, vice, o finalista do Clausura (Atlético San Cristóbal), os semifinalistas do Apertura e do Clausura (pelos pontos de todos os jogos) e os que não passaram da fase de liga
- **2019:** Moca FC com 1 ponto a menos (DOM1-003): a tabela do Clausura dá "13 [-1]" e "NB: Moca 1 point deducted for incidents at semifinal Apertura" (a Tabla Anual também: 29 [-1]); a punição vai para a classificação final
- **2025/26:** Atlético San Cristóbal excluído pela FIFA (manipulação de resultados) no meio da temporada: os jogos que faltavam foram dados aos adversários (3-0); rebaixado à LDF Expansión (DOM1-004)

### Identidade dos clubes

Regras em `coleta/dom-1/clubes_dom.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão da República Dominicana: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesd/domrepchamp.html, em data/coleta/dom-1/rsssf/), as notas das páginas de temporada e a Wikipédia (en):
- o mesmo clube com outro nome:
  - CD Pantoja = Deportivo Pantoja = Atlético Pantoja (a RSSSF conta os títulos juntos: "[includes CD Pantoja]");
  - Barcelona FC = Atlético Barcelona = Barcelona Atlético (a RSSSF: "[includes Barcelona FC]");
  - Escuela de Jorge Bauger = Bauger FC ("Escuela Jorge Bauger were renamed Bauger FC", domrep2010);
  - Don Bosco (Moca) = FC Don Bosco (Moca) = Moca FC: a RSSSF diz que o Moca "reportedly won the national championship on
    13 occasions (as of March 2015)", que são os 9 do Moca FC (1975-1995) mais os 4 do Don Bosco (1999, 2010, 2012/13, 2014);
    a Wikipédia (en, "Moca FC") dá o Estadio Don Bosco Moca como a casa do Moca FC de 1971 a 2014. Nos jogos de 2007 a 2014
    a página escreve "Moca";
  - Don Bosco (Jarabacoa) = SDB Jarabacoa ("Don Bosco (Jarabacoa) were renamed SDB Jarabacoa", domrep2010) = Jarabacoa
    (2005, 2007) = Don Bosco Jarabacoa (campeão do Nacional de 2005, vice da Liga Mayor em 2012/13 e 2014);
  - Bancredicard (campeão de 1991, 1992 e 1994) = Barcelona Atlético (D-82, opção A, 16/12/2026; DOM1-005): a Wikipédia
    (es, "CBA Santo Domingo Fútbol Club") diz que o clube fundado em 1989 "se llamaría Bancredicard FC" e que em 2004, "al
    desaparecer Bancrédito", passou a "Club Barcelona Atlético (CBA)"; "Bancredicard" fica como nome de época (o
    importar.py o põe nos nomes do clube);
  - Romana FC (2014) = Delfines del Este ("Romana FC were renamed Delfines del Este", domrep2015);
  - Universidad O&M = Universidad Organización y Métodos = Universidad Dominicana O & M; ISA = Universitario del ISA
    (Instituto Superior de Agricultura); Villa Tapia = Los 30 de Villa Tapia; SPM = San Pedro de Macorís; San Juan = San
    Juan de la Maguana; Casa España = Casa de España; Moca B = Moca FC B; "La Vega" nos jogos da Liga Mayor de 2014 =
    Domingo Savio (La Vega) da tabela;
- clubes diferentes (sem fonte de continuidade): San Cristóbal FC (até 2014) e Atlético San Cristóbal (criado em 2014/15,
  Wikipédia en); Domingo Savio (La Vega) e Atlético Vega Real (2014); Puerto Plata e Atlántico FC (2015); Bayaguana e
  Inter RD (Bayaguana, 2018); FC Santos (San Cristóbal, 1997) e San Cristóbal FC; e, pelas decisões do Guilherme de
  16/12/2026 (docs/revisao/decisoes-guilherme.md, todas opção A):
  - D-81 (DOM1-001): Don Bosco Jarabacoa (2005-2014) e Jarabacoa FC (LDF, 2018 em diante): a Wikipédia en ("Don Bosco
    Jarabacoa FC": "Not to be confused with Jarabacoa FC") e a es ("Jarabacoa FC", fundado em 2017) os separam;
  - D-83 (DOM1-006): "La Romana" de 2005 e 2007 (cadastro "La Romana") e Delfines del Este (fundado em 2014, Wikipédia es;
    só o Romana FC de 2014 é o Delfines);
  - D-85 (DOM1-016): Baninter (Jarabacoa, vice de 1994, campeão de 2001/02 e 2002/03) e Don Bosco Jarabacoa, até uma 2ª
    fonte (só a Wikipédia es, sem citação, dá os títulos de 2001-02 e 2002-03 ao "SDB Jarabacoa"; a en diz que o Don Bosco
    "won its first title in 2005");
  - D-86 (DOM1-017): Salcedo (2005) e Salcedo FC (2025/26): só a data de fundação (1992, Wikipédia es) não liga os dois;
- nos Campeonatos Nacionais de 2005 e 2006 jogam equipes das províncias e das universidades ("La Vega", "Santiago", "Azua",
  "UCN"), e em 2006 a seleção sub-17 ("Under-17"): ficam com o nome da página. O de 2006 (Torneo Nacional Superior) é
  todo de seleções provinciais (zonas com "Distrito Nacional", "San Cristóbal", "Azua", domrep07): pela D-84 (opção A;
  DOM1-007) nenhuma equipe de 2006 se liga a clube; as que têm o nome de um clube de outro ano ficam num cadastro de
  2006, "<nome da página> (seleção provincial)" (a Wikipédia es chama o campeão de "La Vega (selección provincial)"):
  San Cristóbal, La Romana, Puerto Plata, Bayaguana, Salcedo e Castillo;
- homônimo de clube do banco leva o país: Sporting (República Dominicana), Santos (República Dominicana), San Cristóbal FC
  (República Dominicana) e Atlético San Cristóbal (República Dominicana) (os dois nomes são de clubes da Venezuela).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (29) e com parte dos jogos (2):** de 1970 a 2000/01, 2001/02, 2002/03 e 2004/05 só o campeão (a RSSSF não tem páginas; 1994 com o vice); 2006, parte da 1ª fase e o mata-mata.
- **Edições sem jogos** (29): 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1981, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1997, 1998, 1999, 2000/01, 2001/02, 2002/03, 2004/05.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 29 edições só com o campeão (o Campeonato Nacional de 1970 a 2000/01 e a Liga Mayor de 2001/02, 2002/03 e 2004/05): a RSSSF não tem páginas; os anos "not known" (1979-80, 1982-83) e o "no competition" de 1996 não têm edição. Fonte que resolveria: Listín Diario / Hoy da época ou a Fedofútbol.
- 2005 e 2006 (Campeonato Nacional, o mais alto nos anos sem Liga Mayor): parte dos jogos da 1ª fase e o mata-mata.
- Identidades pelas notas da RSSSF: Don Bosco (Moca) = Moca FC (os 13 títulos da nota de 2015); Don Bosco (Jarabacoa) = SDB Jarabacoa = Jarabacoa FC; Romana FC = Delfines del Este; Escuela Jorge Bauger = Bauger FC. Separados sem fonte de continuidade: San Cristóbal FC e Atlético San Cristóbal, Domingo Savio e Atlético Vega Real, Puerto Plata e Atlántico FC, Baninter e Jarabacoa FC.
- A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-dom-1/).
- A 2026/27 (domrep2027.html) entra depois da final.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/dom-1.md`):

- DOM1-001 (alta) E clubes / A títulos — 2005; 2007; 2009; 2010; 2012/13; 2014: a Wikipédia en "Don Bosco Jarabacoa FC" abre com "Not to be confused with Jarabacoa FC": fundado em 1986, hoje nas ligas amadoras, e jogou contra o Jarabacoa FC sub-23 em 30/09/2026 (LDF 2da Expansión); a Wikipédia es: J
- DOM1-002 (alta) B classificação (D-02) — 2019: a D-02 manda a fase alcançada: o Atlético San Cristóbal foi finalista do Clausura (perdeu para o Cibao), Jarabacoa e Moca semifinalistas do Apertura, Vega Real e Atlántico do Clausura; a Universidad O&M não passou da fas
- DOM1-003 (media) B punição — 2019: RSSSF: Clausura "8.Moca FC 10 3 5 2 9-10 13 [-1]" e "NB: Moca 1 point deducted for incidents at semifinal Apertura" (Tabla Anual 29 [-1]); a Wikipédia es 2019 também dá 13 no Clausura | SUGESTÃO: Moca FC 30 pts, ajuste_p
- DOM1-004 (alta) B rebaixados — 2025/26: RSSSF domrep2025: "NB: Atlético San Cristóbal excluded by FIFA for match fixing" (os jogos que faltavam dados 3-0 aos adversários) e domrep2027: "Atlético San Cristóbal expelled"; Wikipédia en (LDF): "Atlético San Cristó
- DOM1-005 (media) E clubes — 1991; 1992; 1994 (e 2007, 2016): Wikipédia es "CBA Santo Domingo Fútbol Club": "fundado en marzo de 1989 ... El club se llamaría Bancredicard FC ... en 2004, al desaparecer Bancrédito ... se cambiaría su nombre a Club Barcelona Atlético (CBA)"; a Primer
- DOM1-006 (media) E clubes — 2005; 2006; 2007: a RSSSF só liga o Romana FC de 2014 ao Delfines ("Romana FC were renamed Delfines del Este", domrep2015); a Wikipédia es: Delfines del Este "fundado en el año 2014 ... se estableció en 2014 después de que la FDF anunciar
- DOM1-007 (media) E clubes / A vice — 2006: RSSSF domrep07: as zonas de 2006 são de províncias ("Zona Surcentral: Distrito Nacional, San Cristóbal, ... Azua"); a Wikipédia en (Primera División) dá o título de 2006 ao "Domingo Savio (La Vega)" | SUGESTÃO: em 2006, 
- DOM1-008 (media) C jogos (mando) — 2015; 2016; 2018; 2023; 2024: o transfermarkt inverte os 12; a Wikipédia es inverte 9 (com o estádio do mandante: Moca x Bauger no Bragaña García, casa do Moca); em 7 a própria página fica com o mesmo mando duas vezes na fase (varredura). Em 2016 o M
- DOM1-009 (media) C datas — 2018; 2024: a página da RSSSF escreve "{Sep 16]", "{Sep 18]" (domrep2018) e "{May 5]" (domrep2024) com chave no lugar do colchete, e o leitor não reconhece a data (o jogo herda a de cima ou fica sem). Transfermarkt: 16/09/2018 e 05/
- DOM1-010 (media) A vice — 2001/02; 2004/05: Wikipédia es (Primera División, tabela de campeões da Liga Mayor): 2001-02 Baninter Jarabacoa, subcampeón Moca FC; 2004-05 Deportivo Pantoja, subcampeón Moca FC (a RSSSF não dá vice) | SUGESTÃO: vice Moca FC nas duas, co
- DOM1-011 (media) D artilheiros — 2001/02 a 2025/26: a Wikipédia es (LDF, "Campeones de la LDF") dá o artilheiro das 11 edições da LDF: 2015 Jonathan Faña (Bauger) 17; 2016 Anderson Arias (Barcelona Atlético) 11; 2017 Armando Maita (Pantoja) 11; 2018 Fredys Arrieta (Atléti
- DOM1-012 (baixa) A títulos — 1975; 1984: a própria lista da RSSSF diz "Moca, who finished 4th in 1972, 2nd in 1973 and 3rd in 1975"; a Wikipédia en (Primera División) dá 1975 e 1984 como "Unknown"; a Wikipédia es (Moca FC) conta os dois nos 13 títulos | SUGESTÃ
- DOM1-013 (baixa) B classificação (fonte) — 2020: a página tem as duas tabelas finais ("Final Tables: Zona Norte ... Zona Sur"); os números do pacote estão certos (iguais à Wikipédia es 2020) | SUGESTÃO: guardar as duas tabelas e a fonte "RSSSF (domrep2020 + jogos da fa
- DOM1-014 (baixa) B tabelas publicadas — 2018; 2021 a 2025/26: na página é a tabela da "Liguilla" (fase "Fase final" no partidas.csv) | SUGESTÃO: fase "Fase final" nessas tabelas e grupo vazio quando não há grupo; fonte: https://www.rsssf.org/tablesd/domrep2021.html ; mexer em: cole
- DOM1-015 (baixa) F ficha — 2007; 2010; 2011/12; 2015; 2024: conferencia.csv: jogos > jogos_esperados nessas cinco | SUGESTÃO: rótulo "Edições com número de jogos diferente do esperado" e rodar o documentar.py de novo; mexer em: coleta/comum-concacaf/documentar.py (seção 3, "incom
- DOM1-016 (baixa) E clubes — 1994; 2001/02; 2002/03: a Wikipédia es (Primera División, "Títulos por equipo") dá os títulos de 2001-02 e 2002-03 ao "SDB Jarabacoa"; o banco Baninter quebrou em 2003 e em 2004/05 a Liga Mayor tem um "Jarabacoa" (rebaixado, nota da lista da RS
- DOM1-017 (baixa) E clubes — 2005; 2006 x 2025/26: a Wikipédia es (LDF, Equipos participantes) dá ao Salcedo FC a fundação em 1992; o Salcedo de 2005 jogou um Nacional de clubes (o de 2006 era de províncias) | SUGESTÃO: decisão do Guilherme; rec.: manter separado (a data
- DOM1-018 (baixa) E escudos — 2018 a 2025/26: o Don Bosco Jarabacoa é outro clube (DOM1-001): o escudo baixado pelo nome "Don Bosco" pode ser o dele | SUGESTÃO: baixar o escudo do Jarabacoa FC pela página "Jarabacoa FC" do ogol e conferir na folha de escudos; mexer 

## 10. Arquivos e comandos

Código em `coleta/dom-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão da República Dominicana para data/coleta/dom-1/rsssf/: a lista de campeões |
| `clubes_dom.py` | Identidade dos clubes da 1ª divisão da República Dominicana: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão da República Dominicana (dom-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da República Dominicana, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão da República Dominicana e grava o pacote em data/coleta/dom-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão da República Dominicana nas páginas da RSSSF (data/coleta/dom-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Na República Dominicana não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/dom-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-dom-1/`.
- Pacote: `data/coleta/dom-1/pacote/`; relatório: `docs/coleta/dom-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/dom-1/baixar_rsssf.py
python coleta/dom-1/importar.py
python coleta/dom-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py dom-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

