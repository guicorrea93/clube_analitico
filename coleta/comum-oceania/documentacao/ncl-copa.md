# Coupe de Calédonie (`ncl-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/ncl-copa/pacote/`, do código `coleta/ncl-copa/` e do relatório `docs/coleta/ncl-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 71, de 1954 a 2026; 0 sem jogos.
- **Jogos:** 549 (527 com placar); **gols:** 2242; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 112; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 70 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** sim; **último commit do pacote:** 66d93b53.
- **Observação da competição:** A copa nacional da Nova Caledônia, desde 1954, aberta a todos os clubes (o campeão vai à 7ª fase da Copa da França). Não houve em 1955 nem em 2024; 2021 parou nas quartas (covid). De 1954 a 1998, só as finais; de 1999 em diante, a fase nacional (as eliminatórias das províncias ficam de fora).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Coupe de Calédonie (ncl-copa): a copa nacional da Nova Caledônia, desde 1954, aberta a todos os clubes; o campeão vai à
7ª fase da Copa da França. Grava o pacote em data/coleta/ncl-copa/pacote/ e o relatório em docs/coleta/ncl-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: 1954 a 2026 (não houve em 1955 nem em 2024;
2021 parou nas quartas, pela covid: entra sem campeão, com as oitavas, D-31); só a fase nacional (a partir de onde entram
os clubes da 1ª divisão): as eliminatórias das províncias ficam de fora; finais repetidas (1961, 1967, 1968, 1976) com
os dois jogos; 1964 pela lista da RSSSF, com a versão duvidosa na observação; edições de 2003 a 2009 com a temporada
cruzada ("2002/03" a "2008/09", como a Wikipédia e a ncl-1). Fora: o Trophée des Champions, a Coupe T.O.M. e as copas de
futsal, femininas e de base. Clubes: os da ncl-1 e os que só jogam a copa (clubes_copa.py).

Fontes: RSSSF (newcalcuphist: as finais de todos os anos; as páginas de temporada de 1999 a 2026: a fase nacional) e
Wikipédia (listas de finais em inglês e francês; os artigos de 2018 e 2019). Classificação calculada (fase alcançada;
depois pontos, 3 por vitória, saldo e gols pró), como nas outras copas.

Uso: python coleta/ncl-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (71): 1954, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2008/09, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2025, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 5 | 5 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 13 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 11 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 10 | 20% | 0% | 0% | 10% | 10% | 0% | 0% | 0.0 |
| 1990s | 10 | 24 | 12% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 203 | 86% | 0% | 0% | 5% | 5% | 1% | 0% | 0.0 |
| 2010s | 10 | 152 | 97% | 0% | 0% | 8% | 8% | 1% | 0% | 0.0 |
| 2020s | 6 | 131 | 97% | 0% | 0% | 26% | 23% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1954 a 1998: sem a informação (só o campeão ou só a final)
- 1999 a 2001: 16 clubes
- 2002 a 2004/05: 29 clubes
- 2005/06 a 2008/09: 16 clubes
- 2010: sem a informação (só o campeão ou só a final)
- 2011 a 2012: 16 clubes
- 2013: 32 clubes
- 2014 a 2019: 16 clubes
- 2020: 32 clubes
- 2021 a 2022: 16 clubes
- 2023: 31 clubes
- 2025: 16 clubes
- 2026: 32 clubes

**Pontos por vitória:**

- 1954 a 2026: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1954 a 2026: Coupe de Calédonie <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1954 a 1998: só a final (da lista de finais da RSSSF)
- 1999 a 2001: mata-mata, fase nacional a partir das oitavas de final
- 2002 a 2004/05: mata-mata, fase nacional a partir das dezesseis-avos de final
- 2005/06 a 2008/09: mata-mata, fase nacional a partir das oitavas de final
- 2010: jogos incompletos: mata-mata; só a final
- 2011: mata-mata, fase nacional a partir das oitavas de final (6 jogos só com o vencedor)
- 2012: mata-mata, fase nacional a partir das oitavas de final
- 2013: mata-mata, fase nacional a partir das dezesseis-avos de final
- 2014 a 2019: mata-mata, fase nacional a partir das oitavas de final
- 2020: mata-mata, fase nacional a partir das dezesseis-avos de final
- 2021 a 2022: mata-mata, fase nacional a partir das oitavas de final
- 2023: mata-mata, fase nacional a partir das dezesseis-avos de final
- 2025: mata-mata, fase nacional a partir das oitavas de final
- 2026: mata-mata, fase nacional a partir das dezesseis-avos de final

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002/03: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003/04: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004/05: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006/07: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007/08: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026: Dezesseis-avos de final (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 70 edições

**Observações das edições:**

- 1956: o vice é a seleção da ilha de Ouvéa ("Ouvéa (island selection)" na RSSSF; "JS Ouvéa" na Wikipédia em francês)
- 1964: a RSSSF marca esta final com dúvida: segundo Dick Saihu (Facebook), a final de 1964 foi USC Nouméa bt Pôms de Mou (Lifou)
- 1991: o vice aparece como "AS Magenta Le Nickel", fusão temporária do AS Magenta e do AS Le Nickel (contado como AS Magenta)
- 1999: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2000: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2001: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2002: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2002/03: edição 2002/03 (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em 2003; só a fase nacional; as eliminatórias das províncias ficam de fora
- 2003/04: a RSSSF dá os resultados dos 16-avos como "unofficial" em parte (a zona norte); edição 2003/04 (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em 2004; só a fase nacional; as eliminatórias das províncias ficam de fora
- 2004/05: edição 2004/05 (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em 2005; só a fase nacional; as eliminatórias das províncias ficam de fora
- 2005/06: edição 2005/06 (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em 2006; só a fase nacional; as eliminatórias das províncias ficam de fora
- 2006/07: edição 2006/07 (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em 2007; só a fase nacional; as eliminatórias das províncias ficam de fora
- 2007/08: edição 2007/08 (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em 2008; só a fase nacional; as eliminatórias das províncias ficam de fora
- 2008/09: edição 2008/09 (assim na RSSSF e na Wikipédia em inglês); a fase nacional e a final foram em 2009; só a fase nacional; as eliminatórias das províncias ficam de fora
- 2010: a RSSSF só tem a final ("1/8 Finals not known", e também as quartas e as semifinais)
- 2011: 6 jogos das quartas e semifinais só com o vencedor ("bt"/"lt" na RSSSF); só a fase nacional; as eliminatórias das províncias ficam de fora
- 2012: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2013: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2014: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2015: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2016: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2017: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2018: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2019: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2020: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2021: a copa parou depois das oitavas: as quartas não foram jogadas pelo confinamento da covid (a RSSSF diz "abandoned on Oct 7 due to Covid-19"); edição sem campeão (D-31); só a fase nacional; as eliminatórias das províncias ficam de fora
- 2022: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2023: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2025: só a fase nacional; as eliminatórias das províncias ficam de fora
- 2026: só a fase nacional; as eliminatórias das províncias ficam de fora

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- AS Magenta: 17
- CA Saint-Louis: 6
- Hienghène Sport: 6
- JS Vallée du Tir: 5
- JS Baco: 5
- USL Gélima: 4
- Wé-Luécilla: 3
- AS Mont-Dore: 3
- AS Lössi: 3
- PLGC: 2
- Olympique Nouméa: 2
- UAC Yaté: 2
- JS Traput: 2
- SS Indépendante: 1
- Impassible: 1
- Uniforme Fayaoué: 1
- AS Kunié: 1
- Kehdek de Koumac: 1
- AS Païta: 1
- AS Frégate: 1
- Thio Sport: 1
- Gaïtcha FC: 1
- AS Horizon Patho: 1
- Sem campeão: 2021

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1954 | SS Indépendante | Uniforme Fayaoué |
| 1956 | PLGC | Seleção de Ouvéa |
| 1957 | Impassible | PLGC |
| 1958 | PLGC | Impassible |
| 1959 | Wé-Luécilla | Impassible |
| 1960 | Uniforme Fayaoué | SS Indépendante |
| 1961 | AS Kunié | Impassible |
| 1962 | Olympique Nouméa | PLGC |
| 1963 | Olympique Nouméa | AS Kunié |
| 1964 | JS Vallée du Tir | USC Nouméa |
| 1965 | JS Vallée du Tir | AS Kunié |
| 1966 | JS Vallée du Tir | Thio Sport |
| 1967 | JS Vallée du Tir | Club Sportif Militaire |
| 1968 | JS Vallée du Tir | AS Magenta |
| 1969 | AS Magenta | JS Vallée du Tir |
| 1970 | AS Magenta | Saint Jean-Baptiste Nathalo |
| 1971 | AS Magenta | Gaïtcha FC |
| 1972 | AS Magenta | Croix Bleue |
| 1973 | UAC Yaté | JS Vallée du Tir |
| 1974 | UAC Yaté | AS Magenta |
| 1975 | AS Magenta | JS Vallée du Tir |
| 1976 | Kehdek de Koumac | AS Magenta |
| 1977 | USL Gélima | AS Magenta |
| 1978 | USL Gélima | JS Maré |
| 1979 | USL Gélima | JS Maré |
| 1980 | JS Baco | CA Saint-Louis |
| 1981 | CA Saint-Louis | AS Ponoz |
| 1982 | USL Gélima | JS Baco |
| 1983 | AS Païta | Croix Bleue |
| 1984 | JS Baco | AS Kunié |
| 1985 | CA Saint-Louis | AS Kunié |
| 1986 | CA Saint-Louis | AS 6e km |
| 1987 | JS Baco | AS Kunié |
| 1988 | Wé-Luécilla | CA Saint-Louis |
| 1989 | AS Frégate | JS Baco |
| 1990 | CA Saint-Louis | Entente Gélima |
| 1991 | JS Baco | AS Magenta |
| 1992 | Wé-Luécilla | AS Kunié |
| 1993 | Thio Sport | CA Saint-Louis |
| 1994 | CA Saint-Louis | AS Qanono |
| 1995 | JS Baco | Wé-Luécilla |
| 1996 | AS Magenta | Uniforme Fayaoué |
| 1997 | CA Saint-Louis | Gaïtcha FC |
| 1998 | JS Traput | CS Nékoué |
| 1999 | JS Traput | AS Auteuil |
| 2000 | AS Magenta | JS Traput |
| 2001 | AS Magenta | AS Mont-Dore |
| 2002 | AS Magenta | JS Ouvéa |
| 2002/03 | AS Magenta | JS Baco |
| 2003/04 | AS Magenta | AS Mont-Dore |
| 2004/05 | AS Magenta | JS Baco |
| 2005/06 | AS Mont-Dore | JS Baco |
| 2006/07 | AS Lössi | AS Mont-Dore |
| 2007/08 | AS Mont-Dore | AS Lössi |
| 2008/09 | AS Mont-Dore | AS Magenta |
| 2010 | AS Magenta | Gaïtcha FC |
| 2011 | Gaïtcha FC | AS Magenta |
| 2012 | AS Lössi | AS Magenta |
| 2013 | Hienghène Sport | AS Qanono |
| 2014 | AS Magenta | AS Lössi |
| 2015 | Hienghène Sport | AS Mont-Dore |
| 2016 | AS Magenta | Hienghène Sport |
| 2017 | AS Lössi | Hienghène Sport |
| 2018 | AS Magenta | Hienghène Sport |
| 2019 | Hienghène Sport | AS Lössi |
| 2020 | Hienghène Sport | SC Ne Drehu |
| 2021 | — | — |
| 2022 | Hienghène Sport | AS Tiga Sport |
| 2023 | Hienghène Sport | AS Magenta |
| 2025 | AS Magenta | AS Tiga Sport |
| 2026 | AS Horizon Patho | AS Kunié |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ncl-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/ncl-copa/clubes_copa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Coupe de Calédonie (ncl-copa): os da ncl-1 (coleta/ncl-1/clubes_ncl.py, carregado com importlib)
e os que só jogam a copa (EXTRA), com cidade e província.

Ordem: ANTES (regras que separam o que a ncl-1 juntaria pelo nome sem prefixo), depois a ncl-1, depois REGRAS (grafias
dos clubes da copa). Decisões do agente (16/12/2026), sem fonte que ligue os clubes:
- "AC Thio" (2000, 2002) é outro clube que o Thio Sport (em 2002 os dois jogaram a mesma rodada);
- "CS Traput" (zona Sul) é outro clube que o JS Traput (Lifou); o "AS Wet" (zona Sul) é o AS Wetr, da Grande Terre ("AS Wet [aka AS Wetr]" na RSSSF de 2007/08: D-171, 23/12/2026); o "ES
  Wetr" da liga de Lifou (2009) é outro clube;
- "US Yaté" (2023) separado do UAC Yaté (1973-1974); "US Gélima" (2003 em diante) separado da USL Gélima (1977-1982);
- "FC Auteuil-Dumbéa" (2016) separado do FC Auteuil e do Dumbéa FC; "Païta FC", "AS Païta" e "US Païta 2000" separados;
- "AS Magenta Le Nickel" (1991, fusão temporária) = AS Magenta (a RSSSF conta o título para o Magenta; a ncl-1 já trata o
  Le Nickel como o Magenta); "CSM" (1967) = Club Sportif Militaire; "Wé" (1959) = Wé-Luécilla (a RSSSF soma os dois);
- "Ouvéa (island selection)" (1956) = a seleção da ilha de Ouvéa ("Seleção de Ouvéa").

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A Coupe de Calédonie, 1954-2026 (sem 1955 e 2024; 2021 parou nas quartas pela covid: sem campeão, D-31).
- 1954-1998: só as finais (lista da RSSSF; finais repetidas de 1961, 1967, 1968 e 1976 com os dois jogos); 1999-2026: só a fase nacional (16-avos ou oitavas em diante); as eliminatórias das províncias ficam de fora; 2010 só com a final.
- Jogos só com o vencedor ("bt"/"lt") como W.O. sem gols (6 em 2011). Clubes da ncl-1 e 57 que só jogam a copa (clubes_copa.py), vários sem cidade; Croix Bleue: a RSSSF diz Ponérihouen, a ncl-1 Nouméa.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ncl-copa.md`):

- NCLC-001 (baixa) F observação da edição — 1991: RSSSF newcalcuphist: "1991 JS Baco 3-1 AS Magenta Le Nickel"; Wikipédia de e nl: "JS Baco 3:1 AS Magenta Le Nickel" (finalista). O Magenta Le Nickel é o VICE, e não há título dele a contar | SUGESTÃO: "o vice aparece com
- NCLC-002 (baixa) E clube (cidade) — 1972; 1983: RSSSF newcalcuphist: "Croix Bleue (Ponérihouen)" (1972 e 1983); Wikipédia de, nl e es: "CB Ponérihouen"; Les Nouvelles Calédoniennes, 12/08/2010 ("La légende de la Coupe"): "la Croix Bleue de Ponérihouen, encore battue 1
- NCLC-003 (baixa) C data da final — 2010: Les Nouvelles Calédoniennes, quinta 12/08/2010: "En s'imposant samedi, Gaïtcha deviendrait le vingt-deuxième club vainqueur"; e no mesmo site, 16/08/2010 (segunda): "Samedi, Pierre Wajoka a remporté sa huitième Coupe de 
- NCLC-004 (baixa) C W.O. (vitória sem placar) — 1999; 2001; 2002; 2003/04; 2011; 2012; 2013: RSSSF newcal2011 (linhas 278-288) e as outras páginas: bt/lt = venceu, placar desconhecido. É o CIV1-014 / LCA1-007 | SUGESTÃO: código próprio de "vitória sem placar", sem "W.O."; fonte: https://www.rsssf.org/tablesn/new
- NCLC-005 (baixa) B classificação (edições só com a final) — 1954-1998: Regra que a coleta diz usar (D-31): edição só com o campeão tem uma linha; com a final, campeão e vice | SUGESTÃO: gravar campeão (1º) e vice (2º) com a campanha da final, como a fij-copa; fonte: data/coleta/fij-copa/pac
- NCLC-006 (baixa) C data da final (rastreio) — 1988: RSSSF newcal88 linha 11: "Final [Oct 16]" (domingo); nenhuma 2ª fonte com a data (Wikipédias de/nl/es e LNC só dão o placar 1-0, que bate) | SUGESTÃO: citar a newcal88 na fonte ou na observação do jogo ("data: RSSSF newc
- NCLC-007 (baixa) E identidade de clube — 2008/09: RSSSF newcal08 (linhas 803 e 826): "AS Wet [aka AS Wetr]" na Promotion d'Honneur do Sul; Wikipédia de "Coupe de Calédonie 2009": "ES Wetr 0:5 FC Gaitcha". Nenhuma fonte liga o Wet/Wetr do Sul ao AS Wetr de Lifou (Super L

## 10. Arquivos e comandos

Código em `coleta/ncl-copa/`:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py` | Guarda em data/coleta/ncl-copa/rsssf/ as páginas da RSSSF com a Coupe de Calédonie: a lista de finais (newcalcuphist), |
| `baixar_wikipedia.py` | Baixa da Wikipédia os artigos da Coupe de Calédonie para data/coleta/ncl-copa/wikipedia/: a lista de finais em inglês |
| `clubes_copa.py` | Identidade dos clubes da Coupe de Calédonie (ncl-copa): os da ncl-1 (coleta/ncl-1/clubes_ncl.py, carregado com importlib) |
| `importar.py` | Coupe de Calédonie (ncl-copa): a copa nacional da Nova Caledônia, desde 1954, aberta a todos os clubes; o campeão vai à |
| `ler.py` | Leitor da Coupe de Calédonie nas páginas da RSSSF (data/coleta/ncl-copa/rsssf/). |

- Fontes baixadas: `data/coleta/ncl-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/ncl-copa/pacote/`; relatório: `docs/coleta/ncl-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ncl-copa/baixar_rsssf.py
python coleta/ncl-copa/baixar_wikipedia.py
python coleta/ncl-copa/importar.py
python coleta/ncl-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py ncl-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

