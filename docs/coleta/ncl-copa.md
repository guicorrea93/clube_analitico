# Coleta: Coupe de Calédonie (`ncl-copa`)

Gerado por `python coleta/ncl-copa/importar.py`. Pacote em `data/coleta/ncl-copa/pacote/`.

## Resumo

- 71 edições (1954 a 2026; não houve em 1955 nem em 2024), 549 jogos, 2242 gols, 112 clubes (57 que só jogam a copa).
- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/ncl-copa/importar.py`): de 1954 a 1998 só as finais (as finais repetidas com os dois jogos); de 1999 a 2026 a fase nacional, a partir de onde entram os clubes da 1ª divisão (16-avos ou oitavas); as eliminatórias das províncias ficam de fora.
- 2021: a copa parou depois das oitavas (covid); edição sem campeão (D-31), sem classificação.

## Fontes

- **RSSSF** (`data/coleta/ncl-copa/rsssf/`, `baixar_rsssf.py`): newcalcuphist (as finais de 1954 a 2026) e as páginas de temporada de 1999 a 2026 (o trecho da fase nacional de cada uma está em `ler.TRECHOS`).
- **Wikipédia** (`baixar_wikipedia.py`): as listas de finais em inglês ("Coupe de Calédonie", sem 2021 nem 2026) e em francês ("Coupe de Nouvelle-Calédonie de football", completa), para conferir o campeão; os artigos de 2018 e 2019 (oitavas em diante), para conferir os jogos.

## Edição a edição

| Temporada | Jogos | Gols | Campeão | Vice | Formato |
|---|---|---|---|---|---|
| 1954 | 1 | 8 | SS Indépendante | Uniforme Fayaoué | só a final (da lista de finais da RSSSF) |
| 1956 | 1 | 3 | PLGC | Seleção de Ouvéa | só a final (da lista de finais da RSSSF) |
| 1957 | 1 | 7 | Impassible | PLGC | só a final (da lista de finais da RSSSF) |
| 1958 | 1 | 6 | PLGC | Impassible | só a final (da lista de finais da RSSSF) |
| 1959 | 1 | 6 | Wé-Luécilla | Impassible | só a final (da lista de finais da RSSSF) |
| 1960 | 1 | 6 | Uniforme Fayaoué | SS Indépendante | só a final (da lista de finais da RSSSF) |
| 1961 | 2 | 7 | AS Kunié | Impassible | só a final (da lista de finais da RSSSF) |
| 1962 | 1 | 5 | Olympique Nouméa | PLGC | só a final (da lista de finais da RSSSF) |
| 1963 | 1 | 6 | Olympique Nouméa | AS Kunié | só a final (da lista de finais da RSSSF) |
| 1964 | 1 | 1 | JS Vallée du Tir | USC Nouméa | só a final (da lista de finais da RSSSF) |
| 1965 | 1 | 7 | JS Vallée du Tir | AS Kunié | só a final (da lista de finais da RSSSF) |
| 1966 | 1 | 3 | JS Vallée du Tir | Thio Sport | só a final (da lista de finais da RSSSF) |
| 1967 | 2 | 7 | JS Vallée du Tir | Club Sportif Militaire | só a final (da lista de finais da RSSSF) |
| 1968 | 2 | 7 | JS Vallée du Tir | AS Magenta | só a final (da lista de finais da RSSSF) |
| 1969 | 1 | 3 | AS Magenta | JS Vallée du Tir | só a final (da lista de finais da RSSSF) |
| 1970 | 1 | 4 | AS Magenta | Saint Jean-Baptiste Nathalo | só a final (da lista de finais da RSSSF) |
| 1971 | 1 | 3 | AS Magenta | Gaïtcha FC | só a final (da lista de finais da RSSSF) |
| 1972 | 1 | 4 | AS Magenta | Croix Bleue | só a final (da lista de finais da RSSSF) |
| 1973 | 1 | 1 | UAC Yaté | JS Vallée du Tir | só a final (da lista de finais da RSSSF) |
| 1974 | 1 | 7 | UAC Yaté | AS Magenta | só a final (da lista de finais da RSSSF) |
| 1975 | 1 | 1 | AS Magenta | JS Vallée du Tir | só a final (da lista de finais da RSSSF) |
| 1976 | 2 | 5 | Kehdek de Koumac | AS Magenta | só a final (da lista de finais da RSSSF) |
| 1977 | 1 | 3 | USL Gélima | AS Magenta | só a final (da lista de finais da RSSSF) |
| 1978 | 1 | 5 | USL Gélima | JS Maré | só a final (da lista de finais da RSSSF) |
| 1979 | 1 | 3 | USL Gélima | JS Maré | só a final (da lista de finais da RSSSF) |
| 1980 | 1 | 5 | JS Baco | CA Saint-Louis | só a final (da lista de finais da RSSSF) |
| 1981 | 1 | 3 | CA Saint-Louis | AS Ponoz | só a final (da lista de finais da RSSSF) |
| 1982 | 1 | 2 | USL Gélima | JS Baco | só a final (da lista de finais da RSSSF) |
| 1983 | 1 | 2 | AS Païta | Croix Bleue | só a final (da lista de finais da RSSSF) |
| 1984 | 1 | 2 | JS Baco | AS Kunié | só a final (da lista de finais da RSSSF) |
| 1985 | 1 | 4 | CA Saint-Louis | AS Kunié | só a final (da lista de finais da RSSSF) |
| 1986 | 1 | 3 | CA Saint-Louis | AS 6e km | só a final (da lista de finais da RSSSF) |
| 1987 | 1 | 2 | JS Baco | AS Kunié | só a final (da lista de finais da RSSSF) |
| 1988 | 1 | 1 | Wé-Luécilla | CA Saint-Louis | só a final (da lista de finais da RSSSF) |
| 1989 | 1 | 5 | AS Frégate | JS Baco | só a final (da lista de finais da RSSSF) |
| 1990 | 1 | 1 | CA Saint-Louis | Entente Gélima | só a final (da lista de finais da RSSSF) |
| 1991 | 1 | 4 | JS Baco | AS Magenta | só a final (da lista de finais da RSSSF) |
| 1992 | 1 | 3 | Wé-Luécilla | AS Kunié | só a final (da lista de finais da RSSSF) |
| 1993 | 1 | 5 | Thio Sport | CA Saint-Louis | só a final (da lista de finais da RSSSF) |
| 1994 | 1 | 6 | CA Saint-Louis | AS Qanono | só a final (da lista de finais da RSSSF) |
| 1995 | 1 | 5 | JS Baco | Wé-Luécilla | só a final (da lista de finais da RSSSF) |
| 1996 | 1 | 3 | AS Magenta | Uniforme Fayaoué | só a final (da lista de finais da RSSSF) |
| 1997 | 1 | 2 | CA Saint-Louis | Gaïtcha FC | só a final (da lista de finais da RSSSF) |
| 1998 | 1 | 2 | JS Traput | CS Nékoué | só a final (da lista de finais da RSSSF) |
| 1999 | 15 | 44 | JS Traput | AS Auteuil | mata-mata, fase nacional a partir das oitavas de final |
| 2000 | 15 | 57 | AS Magenta | JS Traput | mata-mata, fase nacional a partir das oitavas de final |
| 2001 | 15 | 55 | AS Magenta | AS Mont-Dore | mata-mata, fase nacional a partir das oitavas de final |
| 2002 | 28 | 110 | AS Magenta | JS Ouvéa | mata-mata, fase nacional a partir das dezesseis-avos de final |
| 2002/03 | 28 | 136 | AS Magenta | JS Baco | mata-mata, fase nacional a partir das dezesseis-avos de final |
| 2003/04 | 28 | 133 | AS Magenta | AS Mont-Dore | mata-mata, fase nacional a partir das dezesseis-avos de final |
| 2004/05 | 28 | 156 | AS Magenta | JS Baco | mata-mata, fase nacional a partir das dezesseis-avos de final |
| 2005/06 | 15 | 69 | AS Mont-Dore | JS Baco | mata-mata, fase nacional a partir das oitavas de final |
| 2006/07 | 15 | 70 | AS Lössi | AS Mont-Dore | mata-mata, fase nacional a partir das oitavas de final |
| 2007/08 | 15 | 70 | AS Mont-Dore | AS Lössi | mata-mata, fase nacional a partir das oitavas de final |
| 2008/09 | 16 | 81 | AS Mont-Dore | AS Magenta | mata-mata, fase nacional a partir das oitavas de final |
| 2010 | 1 | 3 | AS Magenta | Gaïtcha FC | mata-mata; só a final (jogos incompletos) |
| 2011 | 15 | 49 | Gaïtcha FC | AS Magenta | mata-mata, fase nacional a partir das oitavas de final (6 jogos só com o vencedor) |
| 2012 | 15 | 64 | AS Lössi | AS Magenta | mata-mata, fase nacional a partir das oitavas de final |
| 2013 | 31 | 123 | Hienghène Sport | AS Qanono | mata-mata, fase nacional a partir das dezesseis-avos de final |
| 2014 | 15 | 69 | AS Magenta | AS Lössi | mata-mata, fase nacional a partir das oitavas de final |
| 2015 | 15 | 52 | Hienghène Sport | AS Mont-Dore | mata-mata, fase nacional a partir das oitavas de final |
| 2016 | 15 | 59 | AS Magenta | Hienghène Sport | mata-mata, fase nacional a partir das oitavas de final |
| 2017 | 15 | 57 | AS Lössi | Hienghène Sport | mata-mata, fase nacional a partir das oitavas de final |
| 2018 | 15 | 67 | AS Magenta | Hienghène Sport | mata-mata, fase nacional a partir das oitavas de final |
| 2019 | 15 | 56 | Hienghène Sport | AS Lössi | mata-mata, fase nacional a partir das oitavas de final |
| 2020 | 31 | 109 | Hienghène Sport | SC Ne Drehu | mata-mata, fase nacional a partir das dezesseis-avos de final |
| 2021 | 8 | 36 | - | - | mata-mata, fase nacional a partir das oitavas de final |
| 2022 | 15 | 51 | Hienghène Sport | AS Tiga Sport | mata-mata, fase nacional a partir das oitavas de final |
| 2023 | 30 | 100 | Hienghène Sport | AS Magenta | mata-mata, fase nacional a partir das dezesseis-avos de final |
| 2025 | 15 | 65 | AS Magenta | AS Tiga Sport | mata-mata, fase nacional a partir das oitavas de final |
| 2026 | 32 | 123 | AS Horizon Patho | AS Kunié | mata-mata, fase nacional a partir das dezesseis-avos de final |

## Decisões

- 1956: o vice é a seleção da ilha de Ouvéa ("Ouvéa (island selection)" na RSSSF; "JS Ouvéa" na Wikipédia em francês).
- 1964: a RSSSF marca esta final com dúvida: segundo Dick Saihu (Facebook), a final de 1964 foi USC Nouméa bt Pôms de Mou (Lifou).
- 1991: o campeão aparece como "AS Magenta Le Nickel", fusão temporária do AS Magenta e do AS Le Nickel (a RSSSF conta o título para o Magenta).
- 2004: a RSSSF dá os resultados dos 16-avos como "unofficial" em parte (a zona norte).
- 2010: a RSSSF só tem a final ("1/8 Finals not known", e também as quartas e as semifinais).
- 2011: 6 jogos das quartas e semifinais só com o vencedor ("bt"/"lt" na RSSSF).
- 2021: a copa parou depois das oitavas: as quartas não foram jogadas pelo confinamento da covid (a RSSSF diz "abandoned on Oct 7 due to Covid-19"); edição sem campeão (D-31).
- Jogos em que a RSSSF diz só quem venceu ("bt", "lt") entram como vitória sem placar (`vit_m`/`vit_v`); "w/o" como W.O. sem gols, com a observação; "awarded 3-0" entra como "awd" com o placar dado; jogo abandonado e repetido: os dois, o primeiro como "abd".
- Clubes: os da ncl-1 com os mesmos nomes; os outros em `coleta/ncl-copa/clubes_copa.py` (EXTRA), com as separações explicadas na docstring (AC Thio x Thio Sport, CS Traput x JS Traput, AS Wet x AS Wetr, US Yaté x UAC Yaté, US Gélima x USL Gélima, FC Auteuil-Dumbéa).
- Croix Bleue: a lista de finais da RSSSF diz "Croix Bleue (Ponérihouen)" (1972, 1983); a ncl-1 tem o clube em Nouméa. É o mesmo clube; a cidade fica como na ncl-1 (para a revisão conferir).

## Jogos sem resultado na RSSSF (ficam de fora)

- 2021: Mont-Dore x Baco (quartas de final)
- 2021: Horizon Patho x Hienghène (quartas de final)
- 2021: Lössi x Magenta (quartas de final)
- 2021: Tiga x Kunié (quartas de final)

## Conferência das finais e dos jogos de 2018 e 2019

- Todas as finais batem com a lista da RSSSF e com as duas Wikipédias; os jogos de 2018 e 2019 batem com a Wikipédia.

## O que não deu para coletar

- De 1954 a 1998, tudo menos as finais; 2010 só com a final; as eliminatórias das províncias (fora do escopo).
- Autores dos gols só em algumas finais e semifinais (no `gols_texto`); cartões; estádio e público na maioria dos jogos.
