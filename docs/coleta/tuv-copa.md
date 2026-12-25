# Coleta: Independence Cup de Tuvalu (`tuv-copa`)

Gerado por `python coleta/tuv-copa/importar.py`. Pacote em `data/coleta/tuv-copa/pacote/`.

## Resumo

- 28 edições, 86 jogos, 333 gols, 8 clubes.
- Escopo aprovado pelo Guilherme em 23/12/2026 (docstring de `coleta/tuv-copa/importar.py`).
- Títulos pela lista da RSSSF (separa as ilhas): Nauti 7, Lakena United 6, Tofaga 5, Manu Laeva 4, Vaitupu 2, Haapai 1, Nanumea 1, Nukulaelae 1, Tamanuku 1.
- Títulos por clube (ilha = clube): Lakena United 7, Nauti 7, Tofaga 7, Manu Laeva 5, Ha'apai United 1, Tamanuku 1.

## Fontes

- **RSSSF** (`data/coleta/tuv-copa/rsssf/`): tuvalucuphist (lista de copas, baixada), tuvalucup02 (2002, baixada) e as páginas de temporada da tuv-1 (tuvalu2012, 2013, 2018, 2020, 2021, 2022, 2023).

## Edição a edição

| Ano | Jogos | Gols | Campeão | Vice | Formato |
|---|---|---|---|---|---|
| 1988 | 1 | 3 | Nauti | Manu Laeva | só a final |
| 1990 | 1 | 4 | Nauti | Manu Laeva | só a final |
| 1998 | 1 | 3 | Tofaga | Nauti | só a final |
| 1999 | 1 | 3 | Nauti | Niutao | só a final |
| 2000 | 1 | 4 | Lakena United | Niutao | só a final |
| 2001 | 1 | 7 | Lakena United | Ha'apai United | só a final |
| 2002 | 1 | 2 | Lakena United | Ha'apai United | só a final |
| 2003 | 1 | 4 | Nauti | Manu Laeva | só a final |
| 2004 | 1 | 3 | Lakena United | Nauti | só a final |
| 2005 | 1 | 1 | Tamanuku | Lakena United | só a final |
| 2006 | 1 | 1 | Tofaga | Manu Laeva | só a final |
| 2007 | 1 | 4 | Lakena United | Nauti | só a final |
| 2008 | 1 | 5 | Nauti | Tofaga | só a final |
| 2009 | 1 | 4 | Nauti | Tofaga | só a final |
| 2010 | 1 | 2 | Tofaga | Lakena United | só a final |
| 2011 | 1 | 3 | Manu Laeva | Tamanuku | só a final |
| 2012 | 15 | 77 | Tofaga | Nauti | grupos e mata-mata, a partir de: fase de grupos (jogos incompletos: a disputa do 3º lugar sem placar) |
| 2013 | 9 | 33 | Tofaga | Nauti | grupos e mata-mata, a partir de: fase de grupos |
| 2015 | 1 | 3 | Tofaga | Manu Laeva | só a final |
| 2016 | 0 | 0 | Manu Laeva | - | só o campeão (lista de copas da RSSSF) |
| 2017 | 0 | 0 | Nauti | - | só o campeão (lista de copas da RSSSF) |
| 2018 | 4 | 19 | Manu Laeva | - | grupos e mata-mata, a partir de: fase de grupos (jogos incompletos: só a 1ª rodada dos grupos) |
| 2019 | 0 | 0 | Lakena United | - | só o campeão (lista de copas da RSSSF) |
| 2020 | 15 | 58 | Tofaga | Manu Laeva | grupos e mata-mata, a partir de: fase de grupos |
| 2021 | 11 | 47 | Lakena United | Nauti | grupos e mata-mata, a partir de: fase de grupos |
| 2022 | 3 | 9 | Manu Laeva | Tofaga | mata-mata, a partir de: semifinal (jogos incompletos: os grupos, sem placar, ficam de fora) |
| 2023 | 12 | 34 | Ha'apai United | Tofaga | grupos e mata-mata, a partir de: fase de grupos |
| 2024 | 0 | 0 | Manu Laeva | - | só o campeão (lista de copas da RSSSF) |

## Decisões

- Ilha = clube em todos os anos (Funafuti = Nauti, Vaitupu = Tofaga, Nanumea = Lakena United, Nukulaelae = Manu Laeva, Nanumaga/Nanumanga = Ha'apai United, Nukufetau = Tamanuku, Nui = Vaoloa, Niutao = Niutao; "Manu Leava" = Manu Laeva); clubes e nomes da tuv-1.
- Finais sem página (1988, 1990, 1998-2001, 2003-2011, 2015): pela lista de copas, o vencedor como mandante, sem data.
- "bt" (finais de 2020 e 2023): vitória sem placar conhecido (`vit_m`/`vit_v`, como na tuv-1).
- Autores dos gols (2020) só no `gols_texto`, como na tuv-1; sem artilheiros de 2020: a linha "Topscorers" da RSSSF (5 gols) é fonte única e não bate com os autores dos jogos (o Kelesoma tem 6), D-75.
- Estádio "Funafuti Sports Ground" de 2011 em diante e cidade Funafuti em todos os jogos, como na tuv-1.
- 1988: a 1ª edição, no 10º aniversário da independência ("TATI tournament"); só a final, pela lista de copas da RSSSF ("Manu Leava" = Manu Laeva).
- 1990: a 2ª edição; só a final, pela lista de copas da RSSSF; de 1991 a 1997 não houve futebol em Funafuti (obra no aeroporto).
- 2002: só a final (página tuvalucup02: "Lakena United A 2-0 Nanumanga A", em 1º de outubro).
- 2012: dois grupos de 4, semifinais e final; a disputa do 3º lugar (Lakena United x Manu Laeva, 29/09) está sem placar e fica de fora.
- 2013: dois grupos de 3, semifinais e final.
- 2015: só a final, pela lista de copas da RSSSF, que dá o campeão como "Vaitupu" (a ilha do Tofaga): contado como Tofaga; dúvida: a NBT Cup de 2015 foi de um "All White (Vaitupu)", que pode ser outro time da ilha.
- 2016: só o campeão (lista de copas da RSSSF).
- 2017: só o campeão (lista de copas da RSSSF).
- 2018: a RSSSF tem só a 1ª rodada dos grupos do lado "A" de Funafuti (times de quem mora na capital); as rodadas 2 e 3, as semifinais (22/09) e a final (29/09) estão sem resultado; os grupos são os da tabela da RSSSF, que marca "Pool A?" e "Pool B?"; o Manu Laeva ganhou o lado de Funafuti e a "Overall Final" de 1º de outubro contra o campeão das ilhas de fora (Tamanuku, pela lista de copas); as Outer Islands e a final geral ficam de fora.
- 2019: só o campeão (lista de copas da RSSSF).
- 2020: dois grupos de 4, semifinais e final; os times com o nome da ilha (Funafuti = Nauti, Vaitupu = Tofaga...); a final (10/10) só com o vencedor ("Vaitupu bt Nukulaelae"); a Divisão B fica de fora.
- 2021: dois grupos (de 4 e de 3), semifinais e final; Nanumea x Funafuti (3ª rodada do grupo B) não foi jogado ("n/p") e fica de fora; a final pela página ("Funafuti 2-2 Nanumea, 3-4 pen"; a lista escreve ao contrário).
- 2022: os jogos dos grupos estão sem placar na RSSSF e ficam de fora; semifinais e final; a final 2-0, que a RSSSF diz ter sido noticiada também como 1-0.
- 2023: só os grupos "Taulaga" (os times de Funafuti), semifinais e final (30/09, só o vencedor: "Haapai bt Tofaga"); o torneio "Outer Island" fica de fora.
- 2024: só o campeão (lista de copas da RSSSF).

## Conferência (página x lista de copas; tabelas dos grupos)

- Tudo bate.

## Jogos sem resultado na RSSSF (ficam de fora)

- 2012: Lakena United x Manu Laeva (sem placar)
- 2018: Niutao x Manu Laeva (sem placar)
- 2018: Lakena United x Nauti (sem placar)
- 2018: Tamanuku x Ha'apai (sem placar)
- 2018: Vaoloa x Tofaga (sem placar)
- 2018: Lakena United x Niutao (sem placar)
- 2018: Manu Laeva x Nauti (sem placar)
- 2018: Ha'apai x Tofaga (sem placar)
- 2018: Vaoloa x Tamanuku (sem placar)
- 2021: Nanumea x Funafuti (não jogado, "n/p")
- 2022: Nukufetau x Nanumea (sem placar)
- 2022: Funafuti x Nukulaelae (sem placar)
- 2022: Nukufetau x Funafuti (sem placar)
- 2022: Nukulaelae x Nanumea (sem placar)
- 2022: Nukufetau x Nukulaelae (sem placar)
- 2022: Nanumea x Funafuti (sem placar)
- 2022: Nui x Nanumaga (sem placar)
- 2022: Vaitupu x Nui (sem placar)
- 2022: Nanumaga x Vaitupu (sem placar)

## O que não deu para coletar

- Os jogos antes da final em 1988-2011 e 2015 (só a final da lista, sem data, salvo 2002); 2016, 2017, 2019 e 2024 só com o campeão; 2018 só com a 1ª rodada dos grupos; os grupos de 2022 sem placar; o placar das finais de 2020 e 2023; a disputa do 3º lugar de 2012; autores dos gols (salvo 2020), cartões e público.
