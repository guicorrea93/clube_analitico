# Campeonato Porto-Riquenho (`pur-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/pur-1/pacote/`, do código `coleta/pur-1/` e do relatório `docs/coleta/pur-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 90, de 1911 a 2026 Apertura; 65 sem jogos.
- **Jogos:** 1228 (1225 com placar); **gols:** 5413; **gols com autor:** 223 (4%); **cartões:** 0.
- **Clubes:** 78; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 90 edições; **tabelas publicadas guardadas para conferência:** 238 linhas.
- **No banco:** sim; **último commit do pacote:** 2fd710ea.
- **Observação da competição:** 1ª divisão de Porto Rico de 1911 ao Apertura 2026, uma edição por título da linha oficial da lista de campeões da RSSSF (88 títulos) e as de 1982 e 1990, que a lista não tem (futbolboricua e Wikipédia en; 90 edições): Torneo Nacional Superior (1911 a 2001/02; até 1997/98 só o campeão), Campeonato Nacional (2005 a 2007), Puerto Rico Soccer League e Liga Nacional (2008 a 2016) e Liga Puerto Rico (2018/19 em diante, com Apertura e Clausura de 2022 em diante). Fica de fora a Liga Mayor dissidente (1997 a 2005).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Porto Rico (pur-1), uma por título, como na lista de campeões da RSSSF (tablesp/p-ricochamp.html).
Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: a linha oficial, 88 edições; 90 com 1982 e 1990, D-118):

- Torneo Nacional Superior (a liga oficial), 1911 a 2001/02: um campeão por ano (os "not known" sem edição; 1963 com o
  Apertura e o Clausura); até 1997/98 só o campeão (1957 com a tabela da página de 1957/58); de 1998/99 a 2001/02 as páginas.
- Campeonato Nacional (2005 a 2007), da federação, que reunificou o futebol do país.
- Puerto Rico Soccer League (2008 a 2011 e 2016) e Liga Nacional (2012 a 2015): 2010 é a Supercopa DirecTV 2010, a temporada
  da PRSL (Wikipédias en e es; D-117 A, revisão de 16/12, PUR1-001).
- 1982 (Brujos de Guayama) e 1990 (Guayama Cruz Azul), que a lista da RSSSF não tem: só o campeão, pelo futbolboricua e pela
  Wikipédia en (D-118 A, PUR1-002).
- 2024 e 2025 da lista são o Apertura 2024 e o Clausura 2025 da temporada 2024-25 (Wikipédia en, futbolboricua,
  transfermarkt; PUR1-014).
- Liga Puerto Rico (2018/19 ao Apertura 2026), com os títulos da lista (de 2022 em diante Apertura e Clausura e a temporada).
- Fica de fora a Liga Mayor de Fútbol (1997 a 2005), liga dissidente paralela à oficial, e a Copa Excelencia de 2017.
```

**Edições:** 90, uma por título da linha oficial da lista de campeões da RSSSF (`p-ricochamp.html`), mais 1982 e 1990, que a lista não tem (futbolboricua e Wikipédia en; D-118, revisão de 16/12). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): Torneo Nacional Superior de 1911 a 2001/02 (os anos "not known" sem edição; 1963 com Apertura e Clausura), Campeonato Nacional de 2005 a 2007, Puerto Rico Soccer League e Liga Nacional de 2008 a 2016 e Liga Puerto Rico de 2018/19 ao Apertura 2026. Ficam de fora a Liga Mayor de Fútbol (1997 a 2005, dissidente) e a Copa Excelencia de 2017.

**Clubes:** nomes e identidades no começo de `coleta/pur-1/clubes_pur.py` (Academia Quintana; Atléticos Fraigcomar = Fraigcomar; Nacional de Carolina; dois Leones, de Ponce e de Maunabo; pelas decisões D-119 a D-123 da revisão de 16/12: San Juan FC = Real San Juan FC; Interguayamés, Atlético Guayamés, Brujos de Guayama e Guayama Cruz Azul = Guayama FC; Vaqueros de Bayamón = Bayamón FC; o Guaynabo do Apertura 2023 é o Guaynabo Gol; o CF Maunabo de 2001/02 à parte dos Leones). Homônimos de clubes do banco levam o país: River Plate Ponce, Sevilla FC, Don Bosco, España FC e Deportivo Español (Porto Rico).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2014.
- **Edições sem tabela para conferir** (68): 1911, 1914, 1915, 1920, 1921, 1922, 1926, 1927, 1928, 1929, 1930, 1934, 1935, 1936, 1946, 1947, 1948, 1949, 1951, 1953, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963 Apertura, 1963 Clausura, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2011, 2012, 2016.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2013 (79 de 78).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1930s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 28 | 25% | 0% | 64% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 7 | 280 | 95% | 0% | 80% | 0% | 0% | 0% | 18% | 0.0 |
| 2010s | 8 | 311 | 99% | 0% | 81% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 11 | 609 | 100% | 0% | 95% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1911 a 1997/98: 0 clubes
- 1998/99: 9 clubes
- 1999/00: 10 clubes
- 2000/01: 9 clubes
- 2001/02 a 2005: 8 clubes
- 2006 a 2007: 6 clubes
- 2008: 8 clubes
- 2009: 9 clubes
- 2010: 8 clubes
- 2011: 6 clubes
- 2012: 8 clubes
- 2013: 9 clubes
- 2014: 12 clubes
- 2015: 6 clubes
- 2016: 14 clubes
- 2018/19: 8 clubes
- 2021: 7 clubes
- 2022: 8 clubes
- 2022 Apertura: 5 clubes
- 2023 Clausura: 6 clubes
- 2023 Apertura a 2024 Clausura: 8 clubes
- 2024 Apertura a 2025 Apertura: 10 clubes
- 2026 Clausura: 11 clubes
- 2026 Apertura: 9 clubes

**Pontos por vitória:**

- 1911 a 1997/98: 2
- 1998/99: 3
- 1999/00: 2
- 2000/01 a 2026 Apertura: 3

**Nome oficial:**

- 1911 a 1962: Campeonato de Porto Rico <ano>
- 1963 Apertura: Campeonato de Porto Rico <ano> Apertura
- 1963 Clausura: Campeonato de Porto Rico <ano> Clausura
- 1964 a 2022: Campeonato de Porto Rico <ano>
- 2022 Apertura: Campeonato de Porto Rico <ano> Apertura
- 2023 Clausura: Campeonato de Porto Rico <ano> Clausura
- 2023 Apertura: Campeonato de Porto Rico <ano> Apertura
- 2024 Clausura: Campeonato de Porto Rico <ano> Clausura
- 2024 Apertura: Campeonato de Porto Rico <ano> Apertura
- 2025 Clausura: Campeonato de Porto Rico <ano> Clausura
- 2025 Apertura: Campeonato de Porto Rico <ano> Apertura
- 2026 Clausura: Campeonato de Porto Rico <ano> Clausura
- 2026 Apertura: Campeonato de Porto Rico <ano> Apertura

**Formato** (fases na ordem, do edicoes.csv):

- 1911 a 1997/98: sem jogos (só a tabela final)
- 1998/99: jogos incompletos; pontos corridos
- 1999/00 a 2000/01: sem jogos (só a tabela final)
- 2001/02: pontos corridos
- 2005: 2 grupos + mata-mata
- 2006 a 2009: pontos corridos + mata-mata
- 2010: 2 grupos + mata-mata
- 2011: jogos incompletos; mata-mata
- 2012: sem jogos (só a tabela final)
- 2013 a 2015: pontos corridos + mata-mata
- 2016: jogos incompletos; mata-mata
- 2018/19 a 2024 Apertura: pontos corridos + mata-mata
- 2025 Clausura: pontos corridos
- 2025 Apertura a 2026 Apertura: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2005: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2006: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2009: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2011: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018/19: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022 Apertura: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023 Apertura: Primeira fase (liga); Repescagem (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024 Clausura: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024 Apertura: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025 Apertura: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026 Clausura: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026 Apertura: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 60 edições
- RSSSF: 28 edições
- futbolboricua e Wikipédia en: 2 edições

**Observações das edições:**

- 1911: só o campeão (lista da RSSSF); a página p-rico-oud.html tem alguns resultados "status of matches uncertain", que não entram
- 1914: só o campeão (lista da RSSSF); a página p-rico-oud.html tem alguns resultados "status of matches uncertain", que não entram
- 1915: só o campeão (lista da RSSSF); a página p-rico-oud.html tem alguns resultados "status of matches uncertain", que não entram
- 1920: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1921: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1922: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1926: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1927: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1928: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1929: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1930: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1934: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1935: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1936: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1946: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1947: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1948: só o campeão (a página p-rico-oud.html só tem os participantes do Campeonato Nacional 1948)
- 1949: só o campeão (lista da RSSSF); a página p-rico-oud.html tem alguns resultados "status of matches uncertain", que não entram
- 1951: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1953: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1956: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1957: só o campeão (lista da RSSSF); a tabela da página p-rico58 (1957/58) só tem jogos e pontos
- 1958: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1959: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1960: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1961: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1962: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1963 Apertura: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1963 Clausura: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1964: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1965: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1967: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1968: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1969: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1970: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1971: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1972: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1974: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1975: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1976: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1977: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1978: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1979: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1980: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1981: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1982: só o campeão: a lista da RSSSF diz "not known"; o campeão é do futbolboricua ("1982 – Brujos de Guayama", história do Guayama FC) e da Wikipédia en ("Guayama FC"); D-118
- 1983: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1984: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1985: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1986: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1987: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1988: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1989: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1990: só o campeão: a lista da RSSSF não tem o ano; o campeão é do futbolboricua ("1990 – Guayama Cruz Azul") e das Wikipédias en ("Cruz Azul (Guayama)") e es ("1990-91 Cruz Azul (Guayama)"); D-118
- 1991: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1992: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1993: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1994: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada; as Wikipédias en e es dão também um "Rafael Santiago" campeão de 1994 (es: 1993-94), que o futbolboricua não tem (lá 1994 = Don Bosco)
- 1995/96: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1996/97: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1997/98: só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada
- 1998/99: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é a tabela publicada ou o campeão e o vice)
- 1999/00: só a tabela publicada: a página da RSSSF não tem os jogos
- 2000/01: só a tabela publicada: a página da RSSSF não tem os jogos; gols pró e contra fora: a tabela da RSSSF repete os de 1999/00 e avisa "goal differences obviously incorrect" (PUR1-009)
- 2010: a temporada 2010 da Puerto Rico Soccer League foi a Supercopa DirecTV 2010 (Wikipédia en: "officially known as the SúperCopa DirecTV 2010 for sponsorship reasons"; es diz o mesmo); D-117
- 2011: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é a tabela publicada ou o campeão e o vice)
- 2012: só a tabela publicada: a página da RSSSF não tem os jogos
- 2014: o "FC Leones (Ponce)" fica no Leones FC de Ponce pela cidade da RSSSF; a Wikipédia en liga o mesmo time ao Leones de Maunabo (PUR1-019)
- 2016: classificação: campeão e vice da final e os outros pela soma das tabelas do Apertura e do Clausura (PUR1-008); jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é a tabela publicada ou o campeão e o vice)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Academia Quintana: 18
- Guayama FC: 11
- Metropolitan FA: 6
- Real San Juan FC: 5
- España FC (Porto Rico): 5
- Don Bosco (Porto Rico): 4
- Roosevelt FC: 4
- América FC (Porto Rico): 3
- Arqueros Verdes: 3
- Atlético de Añasco: 3
- Fraigcomar: 3
- Bayamón FC: 3
- Arecibo FC: 2
- Caribes FC: 2
- Bucaneros de Arroyo: 2
- Sevilla FC (Porto Rico): 2
- Minerva FC: 1
- Celtics FC: 1
- Santurce FC: 1
- Millonarios FC: 1
- Suizos FC: 1
- Deportivo Español (Porto Rico): 1
- Remanso FC: 1
- YaMa Sun Oil: 1
- Nacional de Carolina: 1
- River Plate Ponce: 1
- Leones FC (Ponce): 1
- Yabuco SUAL: 1
- Criollos de Caguas: 1
- Ponce FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1911 | Minerva FC | — |
| 1914 | Celtics FC | — |
| 1915 | Real San Juan FC | — |
| 1920 | Real San Juan FC | — |
| 1921 | España FC (Porto Rico) | — |
| 1922 | Real San Juan FC | — |
| 1926 | Real San Juan FC | — |
| 1927 | España FC (Porto Rico) | — |
| 1928 | España FC (Porto Rico) | — |
| 1929 | España FC (Porto Rico) | — |
| 1930 | España FC (Porto Rico) | — |
| 1934 | Arecibo FC | — |
| 1935 | Arecibo FC | — |
| 1936 | Real San Juan FC | — |
| 1946 | América FC (Porto Rico) | — |
| 1947 | América FC (Porto Rico) | — |
| 1948 | América FC (Porto Rico) | — |
| 1949 | Arqueros Verdes | — |
| 1951 | Arqueros Verdes | — |
| 1953 | Santurce FC | — |
| 1956 | Caribes FC | — |
| 1957 | Caribes FC | — |
| 1958 | Arqueros Verdes | — |
| 1959 | Millonarios FC | — |
| 1960 | Suizos FC | — |
| 1961 | Atlético de Añasco | — |
| 1962 | Atlético de Añasco | — |
| 1963 Apertura | Don Bosco (Porto Rico) | — |
| 1963 Clausura | Deportivo Español (Porto Rico) | — |
| 1964 | Guayama FC | — |
| 1965 | Atlético de Añasco | — |
| 1967 | Roosevelt FC | — |
| 1968 | Roosevelt FC | — |
| 1969 | Don Bosco (Porto Rico) | — |
| 1970 | Don Bosco (Porto Rico) | — |
| 1971 | Guayama FC | — |
| 1972 | Roosevelt FC | — |
| 1973 | Roosevelt FC | — |
| 1974 | Guayama FC | — |
| 1975 | Academia Quintana | — |
| 1976 | Guayama FC | — |
| 1977 | Guayama FC | — |
| 1978 | Academia Quintana | — |
| 1979 | Remanso FC | — |
| 1980 | YaMa Sun Oil | — |
| 1981 | Academia Quintana | — |
| 1982 | Guayama FC | — |
| 1983 | Guayama FC | — |
| 1984 | Academia Quintana | — |
| 1985 | Guayama FC | — |
| 1986 | Academia Quintana | — |
| 1987 | Guayama FC | — |
| 1988 | Academia Quintana | — |
| 1989 | Academia Quintana | — |
| 1990 | Guayama FC | — |
| 1991 | Guayama FC | — |
| 1992 | Bucaneros de Arroyo | — |
| 1993 | Bucaneros de Arroyo | — |
| 1994 | Don Bosco (Porto Rico) | — |
| 1995/96 | Academia Quintana | — |
| 1996/97 | Academia Quintana | — |
| 1997/98 | Academia Quintana | — |
| 1998/99 | Nacional de Carolina | Academia Quintana |
| 1999/00 | Academia Quintana | Nacional de Carolina |
| 2000/01 | Academia Quintana | Sporting San Juan |
| 2001/02 | Academia Quintana | Sporting San Juan |
| 2005 | Fraigcomar | Huracanes de Caguas |
| 2006 | Fraigcomar | Academia Quintana |
| 2007 | Fraigcomar | Atléticos de Levittown |
| 2008 | Sevilla FC (Porto Rico) | River Plate Ponce |
| 2009 | Bayamón FC | Atlético San Juan FC |
| 2010 | River Plate Ponce | Puerto Rico Islanders |
| 2011 | Leones FC (Ponce) | Sevilla FC (Porto Rico) |
| 2012 | Bayamón FC | Sevilla FC (Porto Rico) |
| 2013 | Sevilla FC (Porto Rico) | Bayamón FC |
| 2014 | Yabuco SUAL | Guayama FC |
| 2015 | Criollos de Caguas | Guayama FC |
| 2016 | Metropolitan FA | Bayamón FC |
| 2018/19 | Metropolitan FA | Bayamón FC |
| 2021 | Bayamón FC | Metropolitan FA |
| 2022 | Metropolitan FA | Puerto Rico Sol |
| 2022 Apertura | Metropolitan FA | Puerto Rico Sol |
| 2023 Clausura | Metropolitan FA | Academia Quintana |
| 2023 Apertura | Academia Quintana | Metropolitan FA |
| 2024 Clausura | Academia Quintana | Metropolitan FA |
| 2024 Apertura | Academia Quintana | Metropolitan FA |
| 2025 Clausura | Metropolitan FA | Academia Quintana |
| 2025 Apertura | Academia Quintana | Puerto Rico Surf SC |
| 2026 Clausura | Ponce FC | Academia Quintana |
| 2026 Apertura | Academia Quintana | Metropolitan FA |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/pur-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **p-rico02 · 48:** «Sporting        5-1     Quintana» → «Sporting        1-5     Quintana»: placar invertido (a tabela: Quintana sem derrota)
- **p-rico2013 · 130:** «3-0 Atlético Levittown    [probably awarded; originally reported 0-0]» → «awd Atlético Levittown    [awarded 3-0; probably awarded; originally reported 0-0]»: vitória dada fora de campo (a tabela conta o 3-0)
- **p-rico2014 · 93:** «Fenix SC              n/p Universitarios FC» → «Fenix SC              awd Universitarios FC»: empate dado fora de campo (a tabela conta o jogo)
- **p-rico05 · 204:** «Rounds 1-2 [inferred]» → «Rounds 1-2 [date unknown]»: rodadas sem data
- **p-rico05 · 179:** «Round 1 [Oct 23; inferred]» → «Round 1 [date unknown]»: data inferida, não publicada
- **p-rico2023 · 172:** «Round 1 [May 20]» → «Quarterfinals [May 20]»: 1ª fase dos playoffs (mata-mata)
- **p-rico2026 · 38:** «DS Edusoccer        2-2 San Juan» → «San Juan            2-2 DS Edusoccer»: mando trocado (transfermarkt: San Juan FC em casa)
- **p-rico2026 · 119:** «San Juan            2-3 DS Edusoccer» → «DS Edusoccer        3-2 San Juan»: mando trocado (transfermarkt e ogol: Edusoccer em casa)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 34)

- **1957:** a página p-rico58 (1957/58) tem a tabela final com só jogos e pontos (Caribes FC 8, Arqueros Verdes 7, Millonarios FC 6, Diablos Rojos 3): não entra; fica o campeão da lista
- **1963 Apertura:** 1963 com dois títulos na lista: Apertura (Don Bosco FC) e Clausura (Deportivo Español)
- **1982:** a lista da RSSSF diz "not known": o campeão (Brujos de Guayama, o Guayama FC) é do futbolboricua e da Wikipédia en (D-118 A, PUR1-002)
- **1990:** a lista da RSSSF não tem o ano: o campeão (Guayama Cruz Azul, o Guayama FC) é do futbolboricua e das Wikipédias en e es (D-118 A, PUR1-002)
- **1994:** as Wikipédias en e es dão também um "Rafael Santiago" campeão (es: 1993-94), que o futbolboricua não tem: fica o Don Bosco da lista da RSSSF (D-118 A)
- **1998/99:** Torneo Nacional Superior 1998/99: a página só tem resultados parciais e a tabela incompleta (o topo e o resto depois de 13 rodadas, só os pontos): a classificação é o campeão (Nacional de Carolina, 36 pontos) e o vice (Academia Quintana, 33), o topo da tabela final (PUR1-007); os outros 7, só com os pontos de 13 rodadas, ficam fora (D-38)
- **1998/99:** 3 pontos por vitória: com 9 clubes em turno e returno (16 jogos), os 36 pontos do Nacional não cabem com 2 (o máximo seria 32; PUR1-007)
- **1998/99:** "Atléticos Fraigcomar (Rio Piedras)" e "Atléticos (Rio Piedras)" são dois clubes (Fraigcomar e Atléticos de Río Piedras); "Carolina" nos jogos é o Nacional de Carolina
- **1999/00:** só a tabela final (a página não tem os jogos); 2 pontos por vitória
- **1999/00:** a tabela da página não fecha (gols pró 276 x contra 286; "NB: 18 more losses than wins, overall GD -10"): fica como publicada
- **2000/01:** só a tabela final (a página não tem os jogos); a Liga Mayor dissidente da mesma página fica de fora
- **2000/01:** os gols pró e contra da tabela repetem, linha a linha, os de 1999/00 (55-8, 31-19, 30-21...), e a página avisa "goal differences obviously incorrect for bottom 3 clubs": a classificação fica sem os gols; a tabela publicada guarda o que a página escreve (PUR1-009)
- **2001/02:** "Sporting 5-1 Quintana" na página: a tabela (Quintana sem derrota, 75-12) fecha com o Quintana vencendo por 5-1 (consertado)
- **2005:** Campeonato Nacional ("National League Championship 2005"), da federação: grupos 1 e 2, 3º lugar e final; o grupo 3 (2º nível) e a Liga Mayor da mesma página ficam de fora
- **2005:** as rodadas 1 e 2 do grupo 2 vêm juntas e sem data ("Rounds 1-2 [inferred]"): ficam sem data e sem rodada; a rodada 1 do grupo 1 ("[Oct 23; inferred]", data deduzida) fica sem data (PUR1-010)
- **2010:** Supercopa DirecTV 2010, a temporada 2010 da Puerto Rico Soccer League (Wikipédias en e es; D-117 A, PUR1-001): grupos A e B (ida e volta), semifinais de ida e volta, 3º lugar e final (River Plate 1-0 e 2-0 Puerto Rico Islanders); a lista da RSSSF dá o campeão na linha da PRSL e a final no bloco da Supercopa DirecTV
- **2010:** Puerto Rico Islanders (o clube da USL, de Bayamón) e Fajardo FC entram como clubes novos; Fajardo FC e Atlético Fajardo (2016) ficam separados (nenhuma fonte liga os dois)
- **2006:** a Liga Mayor de Fútbol Nacional (LMFN) de 2006 é o Campeonato Nacional da lista (final Fraigcomar 4-1 Quintana)
- **2007:** a Liga Mayor (LMFN; First Level) de 2007 é o Campeonato Nacional da lista (final Fraigcomar 2-1 Atléticos)
- **2011:** a página só tem a tabela da fase de grupos e três jogos do mata-mata: a classificação é a tabela, com o campeão (Leones FC, de Ponce) no topo
- **2011:** mata-mata em playoff de Page: "Match Against Fourth Place" (3º x 4º) como quartas de final e "Match Against Third Place" (o vencedor x 2º) como semifinal; a final com o 1º (PUR1-012)
- **2012:** só a tabela final (a página não tem os jogos)
- **2013:** Caguas Criollos 3-0 Atlético Levittown "[probably awarded; originally reported 0-0]": vale o 3-0 dado fora de campo, como a tabela conta
- **2014:** Fenix SC x Universitarios FC "n/p [awarded 0-0]": empate dado fora de campo (a tabela conta o jogo)
- **2014:** PR United: a tabela dá 20 gols pró e os jogos 23 (a vitória sobre o Universitarios, "possibly by award", entra como 3-0 dado; a tabela não conta os gols)
- **2014:** o "FC Leones (Ponce)" (7º) fica no Leones FC de Ponce, pela cidade que a RSSSF dá; a Wikipédia en (2014 Liga Nacional) liga o mesmo time, com os mesmos números (4-3-4, 23-18), ao Leones de Maunabo; sem 3ª fonte (PUR1-019)
- **2016:** Puerto Rico Soccer League 2016: Apertura e Clausura (só as tabelas na página) e a final entre os campeões (Metropolitan FA 2-2 Bayamón FC, 3-1 nos pênaltis)
- **2016:** classificação com os 14 clubes (D-02/D-74, PUR1-008): campeão e vice no topo e os outros pela soma das duas tabelas publicadas (pontos, saldo, gols pró); a do Apertura não fecha ("one more win than loss"); a Wikipédia en dá no Clausura Mayagüez 5-0-5 24-27 e Ballista 0-1-8 8-37 (a RSSSF: 6-0-4 30-30 e 0-1-9 8-40): fica a RSSSF
- **2023 Clausura:** o "Round 1" do "Playoff Stage" (Puerto Rico Sol 5-1 Caguas Sporting, Don Bosco 3-2 Mayagüez) é mata-mata: quartas de final (PUR1-012)
- **2023 Apertura:** o "Guaynabo" da página é o Guaynabo Gol (Wikipédia en 2023-24: "Guaynabo Gol SC"; o ogol dá os 7 jogos ao Guaynabo Gol); o Guaynabo FC só entra no Clausura 2024 (D-122 A, PUR1-006)
- **2024 Apertura:** a lista da RSSSF escreve "2024": é o Apertura 2024 da temporada 2024-25 (Wikipédia en, futbolboricua, transfermarkt PRA1 24/25; PUR1-014)
- **2025 Clausura:** a lista da RSSSF escreve "2025": é o Clausura 2025 da temporada 2024-25, sem playoffs (Wikipédia en: "No playoff tournament was played, Metropolitan FA was named champions of the Clausura season"; PUR1-014)
- **2025 Apertura:** DS Edusoccer x San Juan FC: o mando dos dois jogos (10/08 e 04/10) está trocado na página; vale o do transfermarkt (e do ogol, no de 04/10), com o placar igual (PUR1-011)
- **2026 Apertura:** Caguas Sporting FC 5-0 Academia Quintana (28/10/2026, "awarded 5-0, originally 2-3"): fica o 5-0 da página, que a tabela conta; o transfermarkt dá 3-0 e a Wikipédia en o placar de campo 2-3; conferir quando a federação publicar (PUR1-018)

### Identidade dos clubes

Regras em `coleta/pur-1/clubes_pur.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Porto Rico: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesp/p-ricochamp.html, em data/coleta/pur-1/rsssf/) e as tabelas das páginas de temporada (o nome completo de cada ano):
- o mesmo clube com outro nome: Academia de Quintana = CAF Quintana = Quintana FC = Quintana = "Academia" / "Académica"
  (2008-2009); Atléticos Fraigcomar (Rio Piedras, tabela de 1998/99) = CF Fraigcomar = Fraigcomar; Nacional (Carolina) =
  Club Nacional de Carolina = "Carolina" (o único de Carolina no Torneo Nacional de 1998/99); Balompié Lincoln = CF
  Bayamón-Lincoln = "Bayamón" até 2002; Atléticos (Rio Piedras) = Club Atléticos de Rio Piedras = "Rio Piedras" (1998/99) =
  "Atlético" (2001/02); Atléticos de Levittown FC = Atlético Levittown = Levittown; Gigantes de Carolina = Carolina Gigantes
  FC = Puerto Rico Giants de Carolina = Giants; Huracanes de Caguas = Caguas Huracán = Huracán; Criollos de Caguas =
  Criollos FC = Caguas Criollos; Tornados de Humacao = Pachuca Tornados de Humacao (2008) = Tornados FC; CA River Plate =
  River Plate Ponce = River Plate PR; Sevilla FC Puerto Rico = Sevilla FC (Bayamón); Metropolitan Football Academy =
  Metropolitan FA; Guaynabo Fluminense FC = Fluminense; Yabuco SUAL = Yabuco FC; PR United Sporting Club = Puerto Rico
  United (2010: "Puerto Rico United SC (Aguada)", a cidade da página); Spartans = SPDP Spartans; Millonarios FC (tabela
  de 1957/58 e futbolboricua; a lista escreve "Millionarios FC", PUR1-015); Diablos Rojos (los Suizos) = Suizos FC; Fenix SC = Fénix FC (Vega Baja); Taurinos EFTC = Escuela de Futbol Taurinos de Cayey;
  Sporting (San Juan) = Club Sporting = SC San Juan; Roosevelt FC (os títulos de 1967 a 1973) = CF Roosevelt = Club
  Roosevelt de Fútbol (Hato Rey); Guayama FC (títulos de 1971, 1974 e 1991) = Guayama FC (2012 em diante); Don Bosco FC
  (títulos de 1963 a 1994) = Don Bosco FC (2016 em diante; de San Juan, comunidade Cantera, PUR1-016);
- revisão de 16/12 (decisões do Guilherme D-119 a D-122, opção A; nomes de época pela D-03):
  - San Juan FC (títulos de 1915 e 1920) = Real San Juan FC (o título de "Real" veio em 20/01/1921; D-119, PUR1-003);
  - Interguayamés FC (1964), Atlético Guayamés (1976, 1977), Brujos de Guayama (1982 a 1987) e Guayama Cruz Azul (1990) =
    Guayama FC (futbolboricua e Wikipédia en; D-120, PUR1-004);
  - Vaqueros de Bayamón (2005) = Bayamón FC (fundado em 1999, campeão da Liga Mayor como "Vaqueros"; D-121, PUR1-005);
  - o "Guaynabo" do Apertura 2023 é o Guaynabo Gol (Wikipédia en e ogol; D-122, PUR1-006);
- dois Leones: o de Ponce (Leones FC, campeão de 2011; FC Leones 2014: a Wikipédia en liga o de 2014 ao de Maunabo, a RSSSF
  dá Ponce, PUR1-019) e o de Maunabo (Leones de Maunabo, 2013 e 2015);
- clubes diferentes: Atléticos de Rio Piedras (até 2001/02) e Atléticos de Levittown (2005 em diante); Bayamón-Lincoln (até
  2002), Bayamón FC (2005 em diante) e Sevilla FC (Bayamón); San Juan FC (Real San Juan) dos títulos de 1915 e 1920 e
  San Juan FC de 2024 em diante; Guaynabo Fluminense, San Francisco Guaynabo, Guaynabo Gol e Guaynabo FC; Huracanes, Criollos
  e Caguas Sporting (Caguas); o "Club de Fútbol (Maunabo)" de 2001/02 (CF Maunabo) e os Leones de Maunabo (nenhuma fonte
  liga os dois; D-123, PUR1-017); Fajardo FC (Supercopa DirecTV 2010) e Atlético Fajardo (2016): nenhuma fonte liga os dois;
- Puerto Rico Islanders (o clube da USL, de Bayamón; vice de 2010) não é o "Islanders (San Juan)" da Liga Mayor (fora);
- homônimo de clube do banco leva o país: River Plate Ponce, Sevilla FC (Porto Rico), Don Bosco (Porto Rico), España FC
  (Porto Rico), Deportivo Español (Porto Rico).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (65) e com parte dos jogos (3):** de 1911 a 1997/98 só o campeão (1957 com a tabela; os resultados de 1911 a 1949 da RSSSF são de status incerto e não entram). A PRSL 2010 é a Supercopa DirecTV 2010 (a página p-rico2010, 31 jogos; D-117).
- **Edições sem jogos** (65): 1911, 1914, 1915, 1920, 1921, 1922, 1926, 1927, 1928, 1929, 1930, 1934, 1935, 1936, 1946, 1947, 1948, 1949, 1951, 1953, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963 Apertura, 1963 Clausura, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995/96, 1996/97, 1997/98, 1999/00, 2000/01, 2012.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Até 1997/98 só o campeão (os resultados de 1911 a 1949 da RSSSF são de status incerto e não entram; a tabela de 1957/58 só tem jogos e pontos); PRSL 2010 só o campeão; 1999/00, 2000/01 e 2012 só a tabela; 1998/99, 2011 e 2016 com parte dos jogos. Fonte que resolveria: El Nuevo Día / El Vocero da época ou a FPF.
- 2 pontos por vitória até 1999/00.
- A Liga Mayor de Fútbol (1997 a 2005, dissidente) fica de fora (escopo A); pode virar competição própria.
- Identidades pelas tabelas: Atléticos Fraigcomar = Fraigcomar, separado dos Atléticos de Río Piedras; dois Leones (Ponce e Maunabo); Roosevelt, Guayama e Don Bosco dos títulos antigos = os clubes de mesmo nome de 1998 em diante.
- A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-pur-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/pur-1.md`):

- PUR1-001 (media) A edições — 2010: A Wikipédia en e a es dizem que a temporada 2010 da Puerto Rico Soccer League FOI a Supercopa DirecTV 2010 ("The 2010 Puerto Rico Soccer League season (officially known as the SúperCopa DirecTV 2010 for sponsorship reaso
- PUR1-002 (media) A edições — 1982; 1990 (e 1994): O futbolboricua.co (fonte que a própria lista da RSSSF cita, com fotos e recortes do El Nuevo Día/El Vocero) dá, na história do Guayama FC: "1982 – Brujos de Guayama" e "1990 – Guayama Cruz Azul". A lista da Wikipédia en
- PUR1-003 (media) E clubes — 1915; 1920 | 1922; 1926; 1936: É o mesmo clube com o título de "Real": o futbolboricua publicou o edito do Palácio Real de Madrid de 20/01/1921 que concede o título Real à "Sociedad Deportiva San Juan Foot-Ball Club" ("El San Juan FC, previo a la otor
- PUR1-004 (media) E clubes — 1964; 1976; 1977; 1983; 1985; 1987 (e 1971; 1974; 1991): O futbolboricua põe todos esses títulos na história do Guayama FC ("Guayama FC: 1964 – Interguayamés FC, 1971 – Guayama FC, 1974 – Guayama FC, 1976 – Atlético Guayamés*, 1977 – Atlético Guayamés, 1982 – Brujos de Guayama
- PUR1-005 (media) E clubes — 2005 | 2009 em diante: A Wikipédia en do Bayamón FC: "Bayamón FC was formed on May 15, 1999. They began to play in the Liga Mayor de Fútbol Nacional ... champions in the years 2000 and 2002 ... The team was inactive from 2006 to 2008"; os camp
- PUR1-006 (media) E clubes — 2023 Apertura: A Wikipédia en da temporada 2023-24 lista no Apertura 2023 o "Guaynabo Gol SC" (Guaynabo; na tabela "name_GFC=Guaynabo Gol SC"; "Apertura Changes: Joining ... Guaynabo Gol SC") e só no Clausura 2024 o "Guaynabo FC" (outr
- PUR1-007 (media) A vice — 1998/99: A p-rico99 traz "Top of Final Table: 1.Nacional (Carolina) 36 Champions, 2.Academia Quintana (Hato Rey) 33" e o "Remainder of Table after 13 rounds" (3º a 9º só com os pontos). Com 9 clubes em turno e returno são 16 jogo
- PUR1-008 (media) B classificação — 2016: A p-rico2016 tem as duas tabelas completas ("Reported Final Table" do Apertura e "Final Table" do Clausura) e a final; o recado da coleta diz "2016 com o Apertura e o Clausura como fases e a final", mas o fases.csv só te
- PUR1-009 (media) B classificação — 2000/01 (e 1999/00): É a tabela da RSSSF, que avisa "NB: goal differences obviously incorrect for bottom 3 clubs" (p-rico01); a coluna de gols de 2000/01 repete a de 1999/00 posição a posição (p-rico00), sinal de cópia na página. A de 1999/0
- PUR1-010 (media) C jogos — 2005: A p-rico05 (National League Championship 2005) separa "Grupo 1" (Quintana, Huracanes, Magic, Mayagüez) e "Grupo 2" (Fraigcomar, Gigantes, Atléticos de Levittown, Vaqueros), cada um com a sua tabela, e escreve "Rounds 1-2
- PUR1-011 (media) C jogos — 2025 Apertura: O transfermarkt (fonte nova, PRA1 2025) dá os dois mandos ao contrário (10/08 San Juan FC x DS Edusoccer; 04/10 DS Edusoccer x San Juan FC); o ogol também dá o de 04/10 ao Edusoccer (https://www.ogol.com.br/jogo/2025-10-
- PUR1-012 (baixa) B fases — 2011; 2023 Clausura: Nas duas páginas são jogos de mata-mata: 2011 "Knockout Stage" (playoff de Page: 3º x 4º, vencedor x 2º, final com o 1º); 2023 "Playoff Stage: Round 1" (3º x 6º e 4º x 5º; os vencedores vão à semifinal com o 1º e o 2º). 
- PUR1-013 (baixa) F textos — (relatório e ficha): Mesmo defeito do DOM1-015 e do GUY1-013 no documentar.py; o "3 por vitória" é texto fixo do relatorio() | SUGESTÃO: no relatório, "Pontos: 2 por vitória até 1999/00 (e 1998/99 com 3, PUR1-007), 3 depois"; na ficha, separ
- PUR1-014 (baixa) A edições — 2024; 2025: São o Apertura 2024 e o Clausura 2025 da temporada 2024-25: Wikipédia en (lista e temporada 2024-25: "2024 Apertura ... Academia Quintana", "2025 Clausura ... Metropolitan FA", "No playoff tournament was played, Metropol
- PUR1-015 (baixa) E clubes — 1959: A grafia "Millionarios" é só da lista da RSSSF (e da Wikipédia en, que a copia); a tabela da própria RSSSF (p-rico58: "Millonarios FC") e o futbolboricua ("Millonarios FC 1959", foto de 1957) escrevem Millonarios. O club
- PUR1-016 (baixa) E clubes — (cadastro): A Wikipédia en: "based in the Cantera community of San Juan", estádio Parque de Fútbol San Juan Bosco (San Juan); a RSSSF 2007 escreve "Don Bosco (San Juan)" | SUGESTÃO: cidade e região San Juan; fonte: https://en.wikipe
- PUR1-017 (baixa) E clubes — 2001/02: A tabela da p-rico02 dá "Club de Fútbol (Maunabo)"; os Leones (Maunabo) são da Liga Mayor dissidente (campeões de 1997; tabela de 1998 em p-rico98) e voltam em 2005 (grupo 3) e 2013. Nenhuma fonte liga o CF Maunabo da li
- PUR1-018 (baixa) C jogos — 2026 Apertura: O transfermarkt (PRA1 26/27) dá 3-0; a Wikipédia en (2026-27) dá o placar de campo 2-3. A tabela da RSSSF conta o 5-0 (Caguas 35-17) | SUGESTÃO: manter o 5-0 da página (a tabela fecha com ele) e pôr na observação que o t
- PUR1-019 (baixa) E clubes — 2014: A RSSSF dá "FC Leones (Ponce)" na tabela; a Wikipédia en (2014 Liga Nacional) liga o mesmo time ao "Maunabo Leones" (Leones de Maunabo), com os mesmos números (4-3-4, 23-18). Sem 3ª fonte | SUGESTÃO: manter (a RSSSF dá a

## 10. Arquivos e comandos

Código em `coleta/pur-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Porto Rico para data/coleta/pur-1/rsssf/: a lista de campeões |
| `clubes_pur.py` | Identidade dos clubes da 1ª divisão de Porto Rico: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Porto Rico (pur-1), uma por título, como na lista de campeões da RSSSF (tablesp/p-ricochamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Porto Rico, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Porto Rico e grava o pacote em data/coleta/pur-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Porto Rico nas páginas da RSSSF (data/coleta/pur-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Porto Rico não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/pur-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-pur-1/`.
- Pacote: `data/coleta/pur-1/pacote/`; relatório: `docs/coleta/pur-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/pur-1/baixar_rsssf.py
python coleta/pur-1/importar.py
python coleta/pur-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py pur-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

