# Segunda Divisão Paraguaia (`par-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/par-2/pacote/`, do código `coleta/par-2/` e do relatório `docs/coleta/par-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 108, de 1910 a 2026; 79 sem jogos.
- **Jogos:** 4879 (4868 com placar); **gols:** 12149; **gols com autor:** 1530 (13%); **cartões:** 0.
- **Clubes:** 78; **artilheiros:** 9 edições com artilheiro (10 linhas, com empates).
- **Classificação final:** 30 edições; **tabelas publicadas guardadas para conferência:** 678 linhas.
- **No banco:** ainda não; **último commit do pacote:** ae42712e.
- **Observação da competição:** 2ª divisão paraguaia de 1910 a 2026, com o torneio de cada época: Segunda División (1910-1917 e 1951-1963), División Intermedia (1918-1950), Primera División de Ascenso (1964-1996, a Primera B da RSSSF) e a División Intermedia de hoje (1997 em diante). Uma edição por título da lista da RSSSF. Jogos de 2000 a 2026 (2017 parcial; 2020 cancelado) e só as fases finais de 1994, 1998 e 1999; os outros anos com o campeão e o vice (e a tabela de 1981).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão paraguaia (par-2): o 2º nível de cada época, 1910-2026 (escopo A, ok do Guilherme em 09/12/2026;
2026 pela D-30, PAR2-012),
uma edição por título da lista da RSSSF (para2champ.html):
- Segunda División (1910-1917), División Intermedia (1918-1950), Segunda División (1951-1963) e Primera División de
  Ascenso (1964-1996, a Primera División B da RSSSF, que virou o 3º nível em 1997): só o campeão (lista da RSSSF) e o vice
  (lista da Wikipédia em espanhol, "División Intermedia (Paraguay)"), mais a tabela de 1981 e a final de 1994 das páginas
  anuais da RSSSF;
- División Intermedia (1997-2026). Não houve torneio em 1912, 1922, 1932-1936 e 1947; o de 2020 foi cancelado (pandemia).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da par-1
  (data/coleta/par-1/rsssf/, só leitura): 1994 (final), 1999 (parcial), 2000-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/par-2/wikipedia/es_<chave>.txt): jogos de 2011-2026 (2017
  parcial: a página só tem as 9 primeiras rodadas); nas edições com trechos, só as fases de wiki_fases; 1998 só os jogos
  das semifinais e da final (as outras fases não têm placar em fonte nenhuma);
- tabelas: trechos da RSSSF lidos só pelas tabelas (1981; 2011-2019, conferência).
```

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/par-1/rsssf/`): jogos de 1994, 1999 e 2000-2010, tabelas e a lista de campeões. Wikipédia em espanhol (`data/coleta/par-2/wikipedia/`, páginas "División Intermedia <ano>" e o artigo "División Intermedia (Paraguay)"): jogos de 1998 e 2011-2026, tabelas, segunda fonte do campeão e fonte do vice. A ESPN não tem a Intermedia; o ogol não tem a 2ª divisão paraguaia.

**Clubes:** a identidade segue a par-1, a par-copa e o artigo da Wikipédia em espanhol linkado nas páginas. O Cerro Porteño e o Olimpia de Asunción nunca jogaram a 2ª divisão: lá são o Cerro Porteño PF (Presidente Franco) e o Olimpia de Itá. Times B campeões (Nacional 1910, Cerro Porteño 1920) entram como "(reservas)".

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão e os desempates começam por "Desempate" e não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 9.
- **Edições com alguma tabela divergente** (15; motivo no relatório, na edição): 2001, 2003, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2018, 2019, 2021, 2025.
- **Edições sem tabela para conferir** (84): 1910, 1911, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2017.
- **Edições com menos jogos que o esperado:** 2013 (239 de 240).
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 2005 (93 de 92).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1930s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 9 | 44% | 0% | 22% | 44% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1130 | 93% | 0% | 98% | 1% | 0% | 0% | 51% | 0.0 |
| 2010s | 10 | 2232 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1508 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1910 a 1980: 0 clubes
- 1981: 10 clubes
- 1982 a 1993: 0 clubes
- 1994: 2 clubes
- 1995 a 1997: 0 clubes
- 1998: 3 clubes
- 1999: 4 clubes
- 2000 a 2001: 16 clubes
- 2002: 14 clubes
- 2003: 12 clubes
- 2004 a 2008: 10 clubes
- 2009: 12 clubes
- 2010 a 2011: 14 clubes
- 2012 a 2019: 16 clubes
- 2021: 18 clubes
- 2022 a 2026: 16 clubes

**Pontos por vitória:**

- 1910 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1910 a 1917: Segunda División <ano>
- 1918 a 1950: División Intermedia <ano>
- 1951 a 1963: Segunda División <ano>
- 1964 a 1996: Primera División de Ascenso <ano>
- 1997 a 2026: División Intermedia <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1910 a 1993: sem jogos (só a tabela final)
- 1994: mata-mata
- 1995 a 1997: sem jogos (só a tabela final)
- 1998: mata-mata
- 1999: pontos corridos
- 2000: 2 grupos
- 2001: 2 grupos + pontos corridos + desempate
- 2002: pontos corridos + mata-mata + desempate
- 2003: pontos corridos + desempate
- 2004: pontos corridos
- 2005: pontos corridos + mata-mata
- 2006: pontos corridos
- 2007 a 2009: pontos corridos + desempate
- 2010: pontos corridos
- 2011: pontos corridos + desempate
- 2012 a 2013: pontos corridos
- 2014: pontos corridos + desempate
- 2015: pontos corridos
- 2016: pontos corridos + desempate
- 2017: pontos corridos
- 2018: pontos corridos + desempate
- 2019: pontos corridos
- 2021: pontos corridos + desempate
- 2022 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1998: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2001: Primeira fase (grupos, 2 grupos); Fase final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2002: Apertura (liga); Clausura (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2003: Primeira fase (liga); Fase final (liga); Desempate do rebaixamento (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2005: Primeira fase (liga); Final (mata_mata, ida_volta)
- 2007: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2008: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2009: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2011: Primeira fase (liga); Desempate do título (mata_mata, ida_volta)
- 2014: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)
- 2016: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2018: Primeira fase (liga); Desempate do acesso (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 17 edições
- RSSSF: 8 edições
- Wikipédia: 5 edições

**Observações das edições:**

- 1910: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1911: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1913: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1914: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1915: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1916: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1917: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; vice Cerro Porteño (reservas), o finalista: a página histórica da RSSSF (parahist, com jornais da época) dá a final Villa del Salto 3-2 Cerro Porteño B; a lista da Wikipédia dá o Olimpia B (decisão D-69 a)
- 1918: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1919: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1920: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1921: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1923: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; campeão Deportivo Meilicke, nome da época do General Caballero Sport Club (Zeballos Cué; fundado em 1918 como Deportivo Meilicke, Wikipédia em espanhol; RSSSF parahist: "later changed name to General Caballero")
- 1924: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1925: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1926: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1927: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1928: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1929: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; campeão C.A.L.T. pelas listas (RSSSF e Wikipédia); a página histórica da RSSSF (parahist, com jornais da época) diz que o C.A.L.T. ganhou a final de 3-1, mas a liga deu o título ao Presidente Hayes porque o C.A.L.T. não tinha campo (decisão D-68 A)
- 1930: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; campeão Fernando de la Mora pelas listas (RSSSF e Wikipédia); a página histórica da RSSSF (parahist, com jornais da época) dá o Sastre Sport (decisão D-68 A)
- 1931: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; campeão Sastre Sport pelas listas (RSSSF e Wikipédia); a página histórica da RSSSF (parahist, com jornais da época) diz que não houve Intermedia em 1931 e dá o Atlético Tembetary como campeão de 1932 (ano sem torneio nas listas; não subiu, Guerra do Chaco) (decisão D-68 A)
- 1937: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; campeão 12 de Octubre de Villa Aurelia pelas listas (RSSSF e Wikipédia); a página histórica da RSSSF (parahist, com jornais da época) diz que não houve Intermedia em 1937 (a de 1938 foi a primeira depois da Guerra do Chaco) e põe o 12 de Octubre de Villa Aurelia como campeão da Tercera de 1943 (decisão D-68 A)
- 1938: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1939: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1940: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; sem vice: a lista da Wikipédia dá "Club Olimpia", que jogava a 1ª divisão (decisão D-69 b)
- 1941: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1942: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1943: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1944: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1945: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1946: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1948: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1949: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1950: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1951: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1952: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1953: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1954: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; sem vice: a lista da Wikipédia dá dois, Recoleta e General Caballero (decisão D-69 b)
- 1955: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1956: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1957: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1958: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1959: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1960: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1961: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1962: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1963: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1964: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1965: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1966: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1967: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; sem vice: a lista da Wikipédia dá dois, Silvio Pettirossi e General Caballero (decisão D-69 b)
- 1968: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1969: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1970: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1971: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1972: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1973: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1974: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1975: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1976: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1977: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela; sem vice: a lista da Wikipédia dá dois, Recoleta e Oriental (decisão D-69 b)
- 1978: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1979: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1980: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1981: só a tabela final ("Reported Final Table" da RSSSF): nenhuma fonte tem os jogos
- 1982: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1983: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1984: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1985: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1986: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1987: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1988: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1989: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1990: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1991: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1992: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1993: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1994: jogos parciais: só a final (três jogos, RSSSF): a fase de pontos não tem jogos nem tabela em fonte nenhuma; só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1995: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1996: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1997: só o campeão (lista da RSSSF) e o vice (lista da Wikipédia em espanhol): nenhuma fonte tem os jogos ou a tabela
- 1998: jogos parciais: só as semifinais e a final (Wikipédia em espanhol); a fase de grupos e as quartas não têm placar em fonte nenhuma, e a semifinal Sport Colombia x Sportivo Iteño está sem placar na página
- 1999: jogos parciais: só a 5ª rodada da liguilla final (dois jogos) e a tabela dela (RSSSF): os grupos e as outras rodadas não têm jogos em fonte nenhuma
- 2000: jogos parciais: fase de grupos com 65 dos 112 jogos (a RSSSF dá os outros sem placar, com "lt"/"drw", ou sem resultado); da fase final, só a tabela
- 2017: jogos parciais: 184 de 240 jogos: as rodadas 1 a 9 (Wikipédia em espanhol, que para aí) e 17 a 30 (Soccerway); as rodadas 10 a 16 não estão em fonte nenhuma achada (a RSSSF só tem a tabela)
- 2026: campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Presidente Hayes: 8
- Rubio Ñu: 8
- Sportivo San Lorenzo: 7
- General Caballero: 6
- Sport Colombia: 6
- Atlético Tembetary: 5
- River Plate de Asunción: 4
- Sastre Sport: 4
- Sportivo Luqueño: 4
- Sol de América: 4
- Resistencia: 4
- 24 de Setiembre de Asunción: 3
- Nacional de Asunción: 3
- 3 de Febrero: 3
- Marte Atlético: 2
- Atlántida: 2
- General Genes: 2
- Silvio Pettirossi: 2
- Cerro Corá: 2
- Deportivo Recoleta: 2
- Sportivo Trinidense: 2
- Nacional de Asunción (reservas): 1
- 10 de Agosto de San Lorenzo: 1
- Villa del Salto: 1
- Cerro Porteño (reservas): 1
- Atlético Corrales: 1
- Fernando de la Mora: 1
- 12 de Octubre de Villa Aurelia: 1
- Atlético Sajonia: 1
- Deportivo Pinozá: 1
- Asunción FBC: 1
- Capitán Figari: 1
- Club Oriental (Paraguai): 1
- Atlético Colegiales: 1
- Deportivo Humaitá: 1
- 12 de Octubre: 1
- Universal de Encarnación: 1
- Libertad: 1
- Tacuary: 1
- 2 de Mayo: 1
- Cerro Porteño PF: 1
- General Díaz: 1
- Independiente de Campo Grande: 1
- Guaireña: 1
- General Caballero JLM: 1
- Deportivo Santaní: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1910 | Nacional de Asunción (reservas) | Sol de América |
| 1911 | Presidente Hayes | — |
| 1913 | River Plate de Asunción | — |
| 1914 | 10 de Agosto de San Lorenzo | — |
| 1915 | Marte Atlético | 10 de Agosto de San Lorenzo |
| 1916 | Marte Atlético | Asunción FBC |
| 1917 | Villa del Salto | Cerro Porteño (reservas) |
| 1918 | Sastre Sport | Vencedor de Luque |
| 1919 | Presidente Hayes | — |
| 1920 | Cerro Porteño (reservas) | Atlético Triunfo |
| 1921 | Sastre Sport | — |
| 1923 | General Caballero | — |
| 1924 | Sportivo Luqueño | — |
| 1925 | Sastre Sport | — |
| 1926 | Rubio Ñu | — |
| 1927 | Atlántida | — |
| 1928 | General Caballero | — |
| 1929 | Atlético Corrales | Presidente Hayes |
| 1930 | Fernando de la Mora | — |
| 1931 | Sastre Sport | — |
| 1937 | 12 de Octubre de Villa Aurelia | — |
| 1938 | Atlético Sajonia | — |
| 1939 | 24 de Setiembre de Asunción | — |
| 1940 | Sport Colombia | — |
| 1941 | Rubio Ñu | — |
| 1942 | 24 de Setiembre de Asunción | — |
| 1943 | 24 de Setiembre de Asunción | — |
| 1944 | Sport Colombia | — |
| 1945 | Sport Colombia | — |
| 1946 | Deportivo Pinozá | — |
| 1948 | Asunción FBC | — |
| 1949 | Sportivo San Lorenzo | — |
| 1950 | Sport Colombia | General Genes |
| 1951 | Atlántida | — |
| 1952 | General Genes | — |
| 1953 | Sportivo San Lorenzo | — |
| 1954 | Rubio Ñu | — |
| 1955 | General Genes | — |
| 1956 | Sportivo Luqueño | — |
| 1957 | River Plate de Asunción | — |
| 1958 | Presidente Hayes | General Caballero |
| 1959 | Atlético Tembetary | — |
| 1960 | Sportivo San Lorenzo | Presidente Hayes |
| 1961 | Rubio Ñu | — |
| 1962 | General Caballero | — |
| 1963 | Rubio Ñu | — |
| 1964 | Sportivo Luqueño | General Caballero |
| 1965 | Sol de América | Sportivo Luqueño |
| 1966 | Resistencia | Sportivo Luqueño |
| 1967 | Presidente Hayes | — |
| 1968 | Sportivo Luqueño | — |
| 1969 | Silvio Pettirossi | — |
| 1970 | General Caballero | Sportivo San Lorenzo |
| 1971 | Presidente Hayes | Resistencia |
| 1972 | Rubio Ñu | — |
| 1973 | Presidente Hayes | — |
| 1974 | Presidente Hayes | — |
| 1975 | Resistencia | Silvio Pettirossi |
| 1976 | Atlético Tembetary | General Caballero |
| 1977 | Sol de América | — |
| 1978 | Capitán Figari | General Caballero |
| 1979 | Nacional de Asunción | Sport Colombia |
| 1980 | Resistencia | Silvio Pettirossi |
| 1981 | Club Oriental (Paraguai) | Atlético Colegiales |
| 1982 | Atlético Colegiales | Capitán Figari |
| 1983 | Atlético Tembetary | Capitán Figari |
| 1984 | Sportivo San Lorenzo | Sport Colombia |
| 1985 | Sport Colombia | Tacuary |
| 1986 | General Caballero | Cerro Corá |
| 1987 | Sportivo San Lorenzo | River Plate de Asunción |
| 1988 | Atlético Tembetary | Rubio Ñu |
| 1989 | Nacional de Asunción | Rubio Ñu |
| 1990 | Cerro Corá | Deportivo Humaitá |
| 1991 | Presidente Hayes | Rubio Ñu |
| 1992 | Sport Colombia | Rubio Ñu |
| 1993 | Deportivo Humaitá | Sportivo Trinidense |
| 1994 | Sportivo San Lorenzo | Resistencia |
| 1995 | Atlético Tembetary | Tacuary |
| 1996 | Cerro Corá | Silvio Pettirossi |
| 1997 | 12 de Octubre | Olimpia de Itá |
| 1998 | Resistencia | Sportivo Iteño |
| 1999 | Universal de Encarnación | Nacional de Asunción |
| 2000 | Libertad | Sport Colombia |
| 2001 | Deportivo Recoleta | Sport Colombia |
| 2002 | Tacuary | Presidente Hayes |
| 2003 | Nacional de Asunción | 3 de Febrero |
| 2004 | 3 de Febrero | General Caballero |
| 2005 | 2 de Mayo | Fernando de la Mora |
| 2006 | Sol de América | Sportivo Trinidense |
| 2007 | Silvio Pettirossi | General Díaz |
| 2008 | Rubio Ñu | General Caballero |
| 2009 | Sportivo Trinidense | Sport Colombia |
| 2010 | General Caballero | Independiente de Campo Grande |
| 2011 | Cerro Porteño PF | Sportivo Carapeguá |
| 2012 | General Díaz | Deportivo Capiatá |
| 2013 | 3 de Febrero | 12 de Octubre |
| 2014 | Sportivo San Lorenzo | Deportivo Santaní |
| 2015 | River Plate de Asunción | General Caballero |
| 2016 | Independiente de Campo Grande | Sportivo Trinidense |
| 2017 | 3 de Febrero | Deportivo Santaní |
| 2018 | River Plate de Asunción | Sportivo San Lorenzo |
| 2019 | Guaireña | 12 de Octubre |
| 2021 | General Caballero JLM | Resistencia |
| 2022 | Sportivo Trinidense | Sportivo Luqueño |
| 2023 | Sol de América | 2 de Mayo |
| 2024 | Deportivo Recoleta | Atlético Tembetary |
| 2025 | Rubio Ñu | Sportivo San Lorenzo |
| 2026 | Deportivo Santaní | General Caballero JLM |

**Rebaixados marcados na classificação:** 70 em 26 edições (só onde a tabela publicada marca a queda); quem mais caiu: Martín Ledesma (4), Olimpia de Itá (3), 2 de Mayo (3), River Plate de Asunción (3), 12 de Octubre (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2024: Guaireña -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/par-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **para01 · 602:** «[reported 1-0 but win 3 de Febrero]» → «»: resultado sem placar ("lt": o 3 de Febrero ganhou) com uma nota que o leitor tomava por nomes de clubes; sem a nota, a linha fica fora como as outras "lt"/"drw" da página
- **para02 · 1013:** «First Leg» → «First Leg [Nov 16]»: a ida da promoção não tem data na página (herdava a da final, 8/11, dia em que o Presidente Hayes também jogou); 16/11 pela Wikipédia em espanhol, que dá o mando ao contrário nos dois jogos (fica o da RSSSF)
- **para2018 · 1022:** «11.3 Corrales» → «11.R.I. 3 Corrales»: nome do R.I. 3 Corrales sem o "R.I.": a linha não era lida
- **para2019 · 1059:** «13.3 Corrales» → «13.R.I. 3 Corrales»: nome do R.I. 3 Corrales sem o "R.I.": a linha não era lida

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 34)

- **2011 · wiki-es_2011-anexo:622:** [wo_m] 2011: o Deportivo Caaguazú perdeu os pontos de quatro jogos (um jogador irregular; "ganó uno y empató tres", nota da tabela da Wikipédia em espanhol); os jogos são os das rodadas 12 a 16 em que ele pontuou, a única sequência que fecha com as notas e com os gols da tabela (que zera os gols do Caaguazú nesses jogos); Sport Colombia 1-1 Deportivo Caaguazú (rodada 12)
- **2011 · wiki-es_2011-anexo:683:** [wo_v] 2011: o Deportivo Caaguazú perdeu os pontos de quatro jogos (um jogador irregular; "ganó uno y empató tres", nota da tabela da Wikipédia em espanhol); os jogos são os das rodadas 12 a 16 em que ele pontuou, a única sequência que fecha com as notas e com os gols da tabela (que zera os gols do Caaguazú nesses jogos); Deportivo Caaguazú 1-1 Sportivo Carapeguá (rodada 13)
- **2011 · wiki-es_2011-anexo:2083:** [wo_m] 2011: o Deportivo Caaguazú perdeu os pontos de quatro jogos (um jogador irregular; "ganó uno y empató tres", nota da tabela da Wikipédia em espanhol); os jogos são os das rodadas 12 a 16 em que ele pontuou, a única sequência que fecha com as notas e com os gols da tabela (que zera os gols do Caaguazú nesses jogos); River Plate 1-2 Deportivo Caaguazú (rodada 15)
- **2011 · wiki-es_2011-anexo:2137:** [wo_v] 2011: o Deportivo Caaguazú perdeu os pontos de quatro jogos (um jogador irregular; "ganó uno y empató tres", nota da tabela da Wikipédia em espanhol); os jogos são os das rodadas 12 a 16 em que ele pontuou, a única sequência que fecha com as notas e com os gols da tabela (que zera os gols do Caaguazú nesses jogos); Deportivo Caaguazú 1-1 Cerro Porteño PF (rodada 16)
- **2013 · wiki-es_2013:1027:** [v = Resistencia] a página dá Sport Colombia (o Martín Ledesma x Sport Colombia já está na rodada 9 e falta o Martín Ledesma x Resistencia); 3-1 contra o Resistencia fecha as tabelas
- **2013 · wiki-es_2013:2052:** [v = Sportivo Trinidense] a página dá Fernando de la Mora (o 3 de Febrero x Fernando de la Mora já está na rodada 25 e falta o 3 de Febrero x Sportivo Trinidense); 3-1 contra o Trinidense fecha as tabelas
- **2014 · wiki-es_2014:1128:** [v = Sportivo Carapeguá] a página dá Sport Colombia (o Deportivo Santaní x Sport Colombia já está na rodada 13 e falta o Deportivo Santaní x Sportivo Carapeguá); 1-0 contra o Carapeguá fecha a tabela
- **2014 · wiki-es_2014:1138:** [v = River Plate de Asunción] a página dá Deportivo Caaguazú (o Caacupé x Caaguazú já está na rodada 12 e faltam o Caacupé x River Plate e o Caacupé x Cerro Porteño PF); 2-0 contra o River Plate fecha a tabela
- **2014 · wiki-es_2014:1424:** [v = Cerro Porteño PF] a página dá General Caballero (o Caacupé x General Caballero já está na rodada 18 e falta o Caacupé x Cerro Porteño PF); 3-1 contra o Cerro Porteño PF fecha a tabela
- **2015 · wiki-es_2015:1481:** [wo_m] o 3 de Febrero ganhou um protesto contra o Fernando de la Mora (rodada 19): os três pontos são dele (nota da tabela da Wikipédia)
- **2015 · wiki-es_2015:1529:** [wo_v] o Sportivo Iteño ganhou um protesto contra o Fernando de la Mora (rodada 20): os três pontos são dele (nota da tabela da Wikipédia)
- **2016 · wiki-es_2016:2070:** [wo_m] o Caacupé ganhou um protesto contra o Sport Colombia (rodada 29): vitória do Caacupé (nota da tabela da Wikipédia: +2 para ele, -1 para o Sport Colombia)
- **2018 · wiki-es_2018:706:** [decidido fora de campo, obs = W.O.: 3-0 dado ao Resistencia] W.O. do General Caballero ZC (rodada 5); o 3-0 é o placar dado (nota da tabela da Wikipédia)
- **2018 · wiki-es_2018:840:** [wo_v] o Deportivo Caaguazú ganhou um protesto contra o Fulgencio Yegros (rodada 8): três pontos para o Caaguazú e os 2 gols do Yegros fora da tabela (nota da Wikipédia)
- **2019 · wiki-es_2019:1298:** [decidido fora de campo, obs = protesto ganho pelo Ovetense: 3-0 dado (o placar de campo não está na página)] o Ovetense ganhou um protesto contra o Atyrá (rodada 16; +2 para ele e -1 para o Atyrá: em campo foi empate); a página dá o 3-0 dado (nota da tabela da Wikipédia)
- **2019 · wiki-es_2019:1311:** [decidido fora de campo, obs = protesto ganho pelo Resistencia: 3-0 dado (o placar de campo não está na página)] o Resistencia ganhou um protesto contra o R.I. 3 Corrales (rodada 16); a página dá o 3-0 dado (nota da tabela da Wikipédia)
- **2015 · wiki-es_2015:2074:** [gm = 2, gv = 0] Soccerway (feed da página de resultados): 2-0 (a página da Wikipédia dá 0-4); o 2-0 fecha as linhas do Fernando de la Mora e do Sport Colombia na tabela da Wikipédia (PAR2-008)
- **2011 · wiki-es_2011-anexo:2595:** [gm = 1, gv = 0] Soccerway (feed da página de resultados): 1-0 (a Wikipédia dá 0-1); fecha as linhas do Colegiales (7-12-7 23-28) e do Fernando de la Mora (7-10-9 28-29) na tabela da RSSSF (PAR2-010)
- **2012 · wiki-es_2012:1544:** [gm = 0, gv = 0] Soccerway (feed da página de resultados): 0-0 (a Wikipédia dá 1-1); fecha as linhas do General Díaz (48-23) e do Paranaense (31-39) na tabela da Wikipédia (PAR2-010)
- **2014 · wiki-es_2014:1331:** [gm = 1, gv = 2] Soccerway (feed da página de resultados): 1-2 (a Wikipédia dá 2-3); fecha as linhas do San Lorenzo (40-20) e do Trinidense (39-34) na tabela da Wikipédia (PAR2-010)
- **2023 · wiki-es_2023:2228:** [gm = 2, gv = 1] Soccerway (feed da página de resultados): 2-1 (a Wikipédia dá 1-0); fecha as linhas do Sol de América (46-25) e do Atyrá (32-58) na tabela da Wikipédia (PAR2-010)
- **2011 · wiki-es_2011-anexo:2299:** [wo_v] o Deportivo Capiatá ganhou o protesto do jogo da rodada 19 (nota da tabela da Wikipédia: "tras ganar la protesta de su derrota contra Cerro Porteño PF"); o Soccerway dá vitória do Capiatá (1-2) e só assim fecha a tabela da RSSSF (Capiatá 12-8-6 39-26) (PAR2-009)
- **2014 · wiki-es_2014:1633:** [data = 2014-09-14] data do Soccerway (14/09/2014; a Wikipédia dá 14/08, um mês antes das rodadas 23 e 25) (PAR2-011)
- **2014 · wiki-es_2014:1639:** [data = 2014-09-14] data do Soccerway (14/09/2014; a Wikipédia dá 14/08, um mês antes das rodadas 23 e 25) (PAR2-011)
- **2014 · wiki-es_2014:1644:** [data = 2014-09-14] data do Soccerway (14/09/2014; a Wikipédia dá 14/08, um mês antes das rodadas 23 e 25) (PAR2-011)
- **2014 · wiki-es_2014:1649:** [data = 2014-09-14] data do Soccerway (14/09/2014; a Wikipédia dá 14/08, um mês antes das rodadas 23 e 25) (PAR2-011)
- **2012 · wiki-es_2012:2190:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)
- **2012 · wiki-es_2012:2198:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)
- **2012 · wiki-es_2012:2204:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)
- **2012 · wiki-es_2012:2210:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)
- **2012 · wiki-es_2012:2216:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)
- **2012 · wiki-es_2012:2222:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)
- **2012 · wiki-es_2012:2228:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)
- **2012 · wiki-es_2012:2234:** [data = 2012-09-29] data do Soccerway (a Wikipédia não dá data na rodada 28) (PAR2-011)

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 1)

- **2012:** 3 de Febrero None-None Sportivo Iteño (, wikipedia:es_2012:2093) sem placar na Wikipédia (data e rodada do Soccerway, que dá 3-0: PAR2-011); as tabelas da Wikipédia e da RSSSF contam vitória do 3 de Febrero sem gols (W.O.)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 6)

- **2000 · para00:545:** tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir
- **2000 · para00:558:** tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir
- **2000 · para00:657:** tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir
- **2000 · para00:670:** tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir
- **2000 · wiki-es_2000:185:** tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir
- **2000 · wiki-es_2000:301:** tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir

### Divergências entre fontes já explicadas (`EXPLICACOES`, 34)

- **1910:** Campeão: Nacional (B), o time de reservas do Nacional; subiu o vice, Sol de América (RSSSF e Wikipédia).
- **1913:** Campeão River Plate pela lista da RSSSF (e por a página histórica da RSSSF (parahist.html)); a lista da Wikipédia em espanhol diz que o torneio não foi disputado. Fica a RSSSF.
- **1914:** Campeão 10 de Agosto, de San Lorenzo, antecessor do Sportivo San Lorenzo (RSSSF): clube à parte.
- **1917:** Vice Cerro Porteño (reservas), o finalista (decisão D-69 a): a lista da Wikipédia dá o Olimpia B, mas a página histórica da RSSSF (parahist.html) diz que a final foi Villa del Salto 3-2 Cerro Porteño B. O Villa del Salto não subiu (razões econômicas).
- **1920:** Campeão Cerro Porteño (B) pela lista da RSSSF (e por a página histórica da RSSSF (parahist.html)); a lista da Wikipédia dá o Olimpia B. Fica a RSSSF. Subiu o Atlético Triunfo (vice).
- **1923:** Campeão Deportivo Meilicke, nome da época do General Caballero Sport Club (Wikipédia): mesmo clube, com o nome da época (PAR2-015; D-29 a e D-03).
- **1929:** Campeão C.A.L.T. (nome da época do Atlético Corrales, mesmo cadastro: PAR2-015) pelas duas listas; a página histórica da RSSSF (parahist.html) diz que o C.A.L.T. ganhou a final de 3-1 do Presidente Hayes, mas a liga deu o título ao Presidente Hayes porque o C.A.L.T. não tinha campo. Ficam as listas (decisão D-68 A); vice Presidente Hayes (Wikipédia).
- **1930:** Campeão Fernando de la Mora pelas duas listas (a da Wikipédia linka o Club Fernando de la Mora); a página histórica da RSSSF (parahist.html) dá o Sastre Sport.
- **1931:** A página histórica da RSSSF (parahist.html) não traz a Intermedia de 1931 e dá o Atlético Tembetary como campeão de 1932, ano sem torneio nas duas listas. Ficam as listas.
- **1937:** Campeão 12 de Octubre de Villa Aurelia (bairro de Asunción; extinto), não o de Itauguá (Wikipédia). A página histórica da RSSSF (parahist.html) diz que não houve Intermedia em 1937 e põe esse clube como campeão da Tercera de 1943; ficam as listas (decisão D-68 A).
- **1939:** Campeão 24 de Septiembre, do bairro Mburicaó de Asunción, não o de Valle Pucú (Wikipédia); idem em 1942 e 1943.
- **1940:** Vice fora: a lista da Wikipédia dá "Club Olimpia", que jogava a 1ª divisão (seria o time B?).
- **1954:** Vice fora: a lista da Wikipédia dá dois (Recoleta e General Caballero).
- **1967:** Vice fora: a lista da Wikipédia dá dois (Silvio Pettirossi e General Caballero).
- **1977:** Vice fora: a lista da Wikipédia dá dois (Recoleta e Oriental).
- **1994:** A "Promotion Final" da RSSSF é a final do título: San Lorenzo e Resistencia (o vice da Wikipédia), três jogos (o último 1-1, 4-2 nos pênaltis).
- **2001:** 4 clubes com um jogo a menos que a tabela: dois jogos da página não têm placar ("River Plate lt Gen. Caballero", "Rubio Ñu lt 3 de Febrero": só quem perdeu) e ficam fora; as tabelas contam os dois.
- **2003:** Deportivo Recoleta: a tabela da RSSSF tem 1 gol a mais para cada lado que os jogos da página.
- **2011:** Fase regular pelo anexo de resultados da Wikipédia (a página da temporada só tem a matriz, sem data); o anexo e a matriz dão os mesmos placares. As duas tabelas (Wikipédia e RSSSF) contam os jogos decididos fora de campo cada uma de um jeito (a da Wikipédia zera os gols de quem perdeu os pontos); o Colegiales 0-1 Fernando de la Mora da rodada 25 fica 1-0 pelo Soccerway (fecha a tabela da RSSSF); o Sportivo Iteño tem 1 gol de diferença, de uma tabela só.
- **2011:** Protesto do Deportivo Capiatá contra o Cerro Porteño PF: é o jogo da rodada 19 (Soccerway: 1-2), que vai como decidido fora de campo, com o placar da Wikipédia (2-1) na observação (antes, o ajuste ia só na classificação).
- **2011:** Cerro Porteño PF e Sportivo Carapeguá terminaram empatados em pontos: dois jogos de desempate pelo título.
- **2012:** Sport Colombia e River Plate: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol). O General Díaz 1-1 Paranaense da rodada 18 fica 0-0 pelo Soccerway (fecha a tabela). Rodada 28 com a data do Soccerway (29/09); o W.O. 3 de Febrero x Sportivo Iteño em 16/09 (rodada 26).
- **2012:** Ficam os placares da Wikipédia (D-13) em que o Soccerway diverge e a tabela não decide: Sportivo Trinidense 1-0 General Caballero (Soccerway 3-0), Sport Colombia 1-2 2 de Mayo (1-1), Sport Colombia 4-1 River Plate (5-1), Sportivo Iteño 3-0 General Díaz (2-0, e 22/08 em vez de 11/08) (PAR2-020).
- **2013:** Falta na página o River Plate x 12 de Octubre (as tabelas contam). Independiente CG e River Plate: um resultado diferente (1-0 para um lado ou para o outro) e Paranaense: 1 gol — a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol).
- **2014:** Tacuary e General Caballero: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol). O San Lorenzo 2-3 Trinidense da rodada 18 fica 1-2 pelo Soccerway (fecha a tabela); a rodada 24 em 14/09 pelo Soccerway (a Wikipédia dá 14/08).
- **2014:** Ficam os placares da Wikipédia (D-13) em que o Soccerway diverge e a tabela não decide: Olimpia de Itá 1-2 Cerro Porteño PF (Soccerway 2-1) e River Plate 1-2 Deportivo Caaguazú (2-1) (PAR2-020).
- **2015:** Fernando de la Mora 0-4 Sport Colombia (rodada 29, Wikipédia) fica 2-0 pelo Soccerway: fecha as duas linhas da tabela da Wikipédia (PAR2-008). Ficam os placares da Wikipédia (D-13) em que o Soccerway diverge e a tabela não decide: Liberación 3-1 River Plate (Soccerway 3-0), Cristóbal Colón 3-1 3 de Febrero (2-1), Deportivo Caaguazú 3-0 Sportivo Carapeguá (2-0) (PAR2-020); e a data do 3 de Febrero x Resistencia (rodada 21: Wikipédia 15/08, Soccerway 17/09). A tabela conta os dois protestos do Fernando de la Mora (rodadas 19 e 20) pelo resultado de campo.
- **2016:** A tabela da Wikipédia conta o Caacupé x Sport Colombia (protesto) pelo resultado de campo e corrige só os pontos.
- **2017:** A página da Wikipédia só tem as 9 primeiras rodadas; as rodadas 17 a 30 (112 jogos) vêm do Soccerway; faltam as rodadas 10 a 16. A classificação é a tabela final publicada (RSSSF e Wikipédia).
- **2018:** Fulgencio Yegros e Deportivo Caaguazú: a RSSSF conta o jogo do protesto (rodada 8) como vitória de campo do Yegros; a Wikipédia tira os 2 gols do Yegros.
- **2019:** A tabela conta os dois protestos da rodada 16 (Ovetense e Resistencia) pelo resultado de campo, que a página não dá; Resistencia (1 gol), R.I. 3 Corrales e Fulgencio Yegros (2 gols): a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol) (a RSSSF dá a mesma tabela).
- **2021:** Tacuary e Sportivo Iteño: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol).
- **2023:** O Sol de América 1-0 Atyrá da rodada 23 fica 2-1 pelo Soccerway: fecha as duas linhas da tabela da Wikipédia (PAR2-010).
- **2025:** Sportivo Carapeguá: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol).

### Identidade dos clubes

Regras em `coleta/par-2/clubes_par2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão paraguaia (par-2): as regras daqui vêm antes das da Copa Paraguay (coleta/par-copa/clubes_copa.py) e da
1ª divisão (coleta/par-1/clubes_par.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times B (reservas) de clubes da 1ª, campeões antes de 1921 ("Nacional (B)", "Cerro Porteño (B)"), entram como "<clube>
(reservas)". Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Paraguai)"; conferido com todos os pacotes e
o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (79):** de 1910 a 1997 nenhuma fonte tem os jogos: entram com o campeão (lista da RSSSF) e o vice (lista da Wikipédia), mais a tabela de 1981 (RSSSF). **Jogos parciais:** 1994 (só a final), 1998 (semifinais e final), 1999 (5ª rodada da liguilla final) e 2017 (9 primeiras rodadas).
- **Fora do pacote:** a 3ª divisão (Primera B, Primera de Ascenso de 1997 em diante, torneios da UFI) e os playoffs 2º x 3º nível (2008).
- **Edições sem jogos** (79): 1910, 1911, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1995, 1996, 1997.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 09/12/2026 (fase 3 do plano único, 2ª divisão do Paraguai; escopo A: o 2º nível de cada época, 1910-2025). Ainda não está no banco.
- Sem jogos: 1910-1997 (só o campeão e o vice; 1981 com a tabela). Jogos parciais: 1994 (final), 1998 (semifinais e final), 1999 (5ª rodada da liguilla final), 2000 (65 dos 112 jogos da fase de grupos; a fase final só com tabela) e 2017 (9 das 30 rodadas). Fonte que resolveria: jornais da época (ABC Color, Última Hora) e a APF.
- Terceira fonte pedida: qual dos dois Cerro Porteño PF x Deportivo Capiatá de 2011 (os dois 2-1) foi o do protesto (o ajuste de pontos está só na classificação); o River Plate x 12 de Octubre de 2013 (falta na Wikipédia); o Fernando de la Mora 0-4 Sport Colombia de 2015 (a tabela pede outro placar); as datas da rodada 28 de 2012 e de uma rodada de 2015 (a Wikipédia repete a de outra rodada: ficaram sem data).
- Divergências entre a lista da RSSSF e a página histórica dela (parahist) em 1913, 1920, 1929-1932: ficam as listas.
- Marte Atlético (campeão de 1915 e 1916): cidade corrigida para Luque na par-1 em 10/12 (Wikipédia e RSSSF).
- Sem autores dos gols de 2011 em diante (a Wikipédia não traz nas tabelas de resultados); a ESPN não tem a Intermedia; o ogol não tem a 2ª divisão paraguaia.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/par-2.md`):

- PAR2-001 (alta) A títulos (lista x página histórica da RSSSF) — 1929; 1930; 1931; 1932; 1937: Página histórica da RSSSF (parahist, atualizada 07/03/2025, com jornais da época): 1929 Presidente Hayes declarado campeão pela liga (C.A.L.T. ganhou a final 3-1 mas não tinha campo); 1930 Sastre Sport; 1931 sem Intermed
- PAR2-002 (alta) B rebaixados (faltam) — 2000; 2001; 2002; 2009; 2015; 2016; 2017; 2019; 2021; 2022; 2023; 2024; 2025: Campo 'descendidos' da ficha da Wikipédia es de cada temporada (e 'Relegated' da RSSSF quando há): 2000 12 de Octubre de Santo Domingo e Sport Barrio Guaraní (RSSSF para00); 2001 Cerro Porteño PF, Rubio Ñu, Club Oriental
- PAR2-003 (alta) B rebaixado errado — 2008: RSSSF para08: 'CD Capiatá promoted, Fernando de la Mora relegated; playoff later annulled and Fernando de la Mora remained at second level'; Wikipédia es 2008: descendidos só Presidente Hayes. | SUGESTÃO: 2008 sem rebaix
- PAR2-004 (alta) B classificação (ordem x tabela publicada) — 2013; 2015: 2013: RSSSF para2013 e Wikipédia es dão a mesma tabela: Trinidense 3º 49, Tacuary 4º 48, Sport Colombia 5º 47, Independiente CG 6º 47 (12-11-7), River Plate 13º 33 (30 j), San Lorenzo 14º, Martín Ledesma 15º. 2015: Wikip
- PAR2-005 (alta) B classificação (fase final, D-02) — 1999; 2000; 2001; 2003: D-02 (A): abaixo do vice, a ordem da última fase de liga. RSSSF: 1999 liguilla final (5 j): Universal 13, Nacional 9, Sport Colombia 6, Iteño 1 (para99); 2000 'Final Stage' (top-5 dos dois grupos): Libertad 40, Sport Col
- PAR2-006 (media) B classificação (desempates somados) — 2002; 2003; 2011; 2014; 2016; 2018: Plano de coleta 2.2: fase que começa por 'Desempate' fica fora da tabela; as tabelas publicadas (Wikipédia, RSSSF) dão 26/30 j: 2014 San Lorenzo e Santaní 30 j 57 pts; 2018 San Lorenzo e FdlM 30 j 51 pts; 2016 Ovetense 3
- PAR2-007 (media) C grupos falsos — 2018; 2019: Wikipédia es 2018 e 2019: 'Clasificación' única de 16 clubes, 30 rodadas; RSSSF: uma tabela só (partida em duas pela linha do rebaixamento; a linha do R.I. 3 Corrales também não é lida nas duas). | SUGESTÃO: 2018 e 2019 
- PAR2-008 (media) C placar (item 7 do recado) — 2015: Soccerway (feed da página de resultados de 2015): Fernando de la Mora 2-0 Sport Colombia em 26/09/2015, rodada 29; é o placar que fecha as duas linhas da tabela da Wikipédia (o próprio relatório da coleta diz que 'um 2-0
- PAR2-009 (media) C jogo do protesto (item 7 do recado) — 2011: O jogo é o da rodada 19 (2011-08-07, Cerro Porteño PF x Capiatá): o Soccerway dá vitória do Capiatá (1-2) nesse jogo, e a tabela da RSSSF (Capiatá 12-8-6 39-26) só fecha com ele a favor do Capiatá; a tabela da Wikipédia 
- PAR2-010 (media) C placares — 2011; 2012; 2014; 2023: Soccerway dá 1-0, 0-0, 1-2 e 2-1, e cada um fecha a linha da tabela publicada que hoje não bate: 2011 Colegiales 7-12-7 23-28 e FdlM 7-10-9 28-29 (RSSSF para2011); 2012 General Díaz e Paranaense 48-23 / 31-39 (Wikipédia)
- PAR2-011 (media) C datas — 2012; 2014: Soccerway: rodada 24 de 2014 em 2014-09-14; rodada 28 de 2012 em 2012-09-29; 3 de Febrero x Sportivo Iteño em 2012-09-16 (rodada 26, 3-0). | SUGESTÃO: datas do Soccerway (resolve a pendência 'datas da rodada 28 de 2012')
- PAR2-012 (media) A edição faltando — 2026: A División Intermedia 2026 terminou (30 rodadas): campeão Deportivo Santaní, vice General Caballero JLM; caem 3 de Noviembre, Tacuary e Fernando de la Mora (Wikipédia es e en). D-01 (A) e D-30 (A): edições de 2026 termin
- PAR2-013 (media) B classificação (ajuste inventado) — 2017: RSSSF para2017: Ovetense FC 30 10 12 8 42-39 42, sem punição; a linha da Wikipédia tem 11 vitórias por erro de digitação (11+12+8=31). | SUGESTÃO: Ovetense 10V, ajuste 0 (a tabela da RSSSF bate com a da Wikipédia em todo
- PAR2-014 (media) D artilheiros — 2004; 2007; 2008; 2009: RSSSF ('Topscorer(s)' da seção da 2ª divisão): 2004 Adolfo Fatecha (General Caballero) 11; 2007 Cristián Ovelar (Cerro Porteño PF) 14, Walter López 9, Raúl Ducló 8; 2008 Victor Gómez (Rubio Ñu) 10, Fernando López 9; 2009
- PAR2-015 (media) E identidade (D-29 a) — 1923: Wikipédia es (General Caballero Sport Club): 'Fundado el 6 de septiembre de 1918, inicialmente con el nombre de Deportivo Meilicke ... con esa denominación ganó la Segunda División en 1923'; RSSSF parahist: 'later change
- PAR2-016 (baixa) A vice — 1917: RSSSF parahist: 'Villa del Salto (won championship final 3-2 against Cerro Porteño B ...)'. | SUGESTÃO: decisão D-PAR2-2 (recomendação: vice 'Cerro Porteño (reservas)', o finalista, como na D-54); fonte: https://www.rsss
- PAR2-017 (baixa) E cidade — 2000: Wikipédia es: 'Club 12 de Octubre de Santo Domingo ... con sede en el barrio Santo Domingo de la ciudad de Asunción', fundado em 12/10/1922. | SUGESTÃO: região Asunción, cidade Asunción; fonte: https://es.wikipedia.org/w
- PAR2-018 (baixa) C ordem das fases — 2002; 2003: Datas dos próprios jogos (RSSSF para02, para03). | SUGESTÃO: ordenar as fases 'Desempate' pela data; fonte: https://www.rsssf.org/tablesp/para02.html ; mexer em: coleta/par-2/importar.py (ordem_f)
- PAR2-019 (baixa) B punição sem motivo — 2024: A tabela da Wikipédia es 2024 tem 'ajustar_puntos_GRÑ=-3' sem nota; a RSSSF de 2024 não traz a tabela da Intermedia. | SUGESTÃO: confirmar o motivo (APF/ABC Color) e escrever na observação; fonte: https://es.wikipedia.or
- PAR2-020 (baixa) C placares e datas a conferir (uma fonte só) — 2012; 2013; 2014; 2015; 2025: Soccerway: 3-0, 1-1, 5-1, 2-0; 0-2; 2-1, 2-1; 3-0, 2-1, 2-0; transfermarkt 2025-06-25. As tabelas da Wikipédia batem com o placar do pacote nesses jogos (salvo os casos de 1 gol de 2012 já explicados). | SUGESTÃO: manter
- PAR2-021 (baixa) C conferência (tabelas da RSSSF não lidas) — 2012; 2013; 2014; 2017; 2018; 2019: RSSSF para2012/para2013/para2014/para2017: 'División Intermedia <ano> — Final Table' completa; para2018 '11.R.I. 3 Corrales'. | SUGESTÃO: ler essas tabelas na conferência (teriam mostrado o PAR2-004 e o PAR2-013); fonte:

## 10. Arquivos e comandos

Código em `coleta/par-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas da 2ª divisão paraguaia para data/coleta/par-2/wikipedia/: |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da par-2 (Wikipédia em espanhol): |
| `clubes_par2.py` | Clubes da 2ª divisão paraguaia (par-2): as regras daqui vêm antes das da Copa Paraguay (coleta/par-copa/clubes_copa.py) e da |
| `conferir.py` | Conferência de cada edição da par-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão paraguaia (par-2): o 2º nível de cada época, 1910-2026 (escopo A, ok do Guilherme em 09/12/2026; |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão paraguaia (par-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão paraguaia e grava o pacote em data/coleta/par-2/pacote/ e o relatório em docs/coleta/par-2.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da par-2: trechos da seção da 2ª divisão das páginas anuais da RSSSF (data/coleta/par-1/rsssf/, |
| `soccerway.py` | Soccerway (3ª fonte da par-2, achada pela revisão em 10/12/2026): o feed de resultados embutido na página |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da col-2 (data/coleta/col-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/par-2/wikipedia/es_<chave>.txt): cópia do leitor da ecu-2 (que veio da col-1), |

- Fontes baixadas: `data/coleta/par-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/par-2/pacote/`; relatório: `docs/coleta/par-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/par-2/baixar_wikipedia.py
python coleta/par-2/importar.py
python coleta/par-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py par-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

