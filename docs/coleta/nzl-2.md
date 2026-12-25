# Coleta: Ligas Regionais da Nova Zelândia, o 2º nível (`nzl-2`)

Gerado por `python coleta/nzl-2/importar.py`. Pacote em `data/coleta/nzl-2/pacote/`.

## Resumo

- 57 edições (1970-2026), 20670 jogos, 74060 gols, 241 clubes.
- Parte 1 (1970-1992): 23 edições, 6904 jogos, 121 clubes; campeão em 1970, 1971, 1972, 1973, 1974, 1975.
- Parte 2 (1993-2003): 11 edições, 5123 jogos, 128 clubes; campeão em 2000, 2001, 2002.
- Parte 3 (2004-2020): 17 edições, 6542 jogos, 89 clubes; campeão em nenhuma.
- Parte 4 (2021-2026): 6 edições, 2101 jogos, 103 clubes; campeão em nenhuma.
- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/nzl-2/importar.py`): as 4 partes.

## Fontes

- **Ultimate NZ Soccer** (`data/coleta/nzl-2/unzs/`, de Jeremy Ruane): página de cada ano de cada liga regional (matriz de resultados, tabela e notas) e dos subsites das federações (Capital, Central Football, Mainland, Football South), as finais da Southern League, o playoff da Northern de 2009 e os quadros de honra.
- **RSSSF** (`data/coleta/nzl-1/rsssf/`): os playoffs de acesso de 1970-1975 e de 2000-2002 (finais de zona e série de acesso, com data e estádio), as tabelas de Canterbury e Nelson de 2023-2025 e as notas sobre o acesso.
- **Wikipédia** ("Mainland Premier League"): só os campeões da Canterbury de 2022 e 2026, na observação.

## Edição a edição

| Ano | Jogos | Gols | Campeão | Vice | Campeões regionais | Formato |
|---|---|---|---|---|---|---|
| 1970 | 96 | 349 | Mount Albert | Caversham | Northern: Mount Albert / Central: Waterside / Southern: Christchurch Technical | ligas regionais (Northern 8, Central 10, Southern 10 clubes) + playoff de acesso à NSL (3 clubes) |
| 1971 | 192 | 738 | New Brighton | Takapuna | Northern: Takapuna / Central: Waterside / Southern: New Brighton | ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes) |
| 1972 | 183 | 654 | Wellington United | Hamilton AFC | Northern: Hamilton AFC / Central: Wellington United / Southern: Invercargill City | ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (ida e volta e desempate) |
| 1973 | 212 | 719 | North Shore United | Christchurch Rangers | Northern: North Shore United / Central: Waterside / Southern: Christchurch Rangers | ligas regionais (Northern 11, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes) |
| 1974 | 204 | 609 | Caversham | Porirua United | Northern: Eden / Central: Porirua United / Southern: Caversham | ligas regionais (Northern 10, Central 10, Southern Norte 8, Southern Sul 8 clubes) + playoff da Southern League (4 clubes) + playoff de acesso à NSL (4 clubes) |
| 1975 | 192 | 593 | Wellington United | Christchurch Rangers | Northern: Manurewa / Central: Wellington United / Southern: Christchurch Rangers | ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes) |
| 1976 | 180 | 584 | - | - | Northern: Hamilton AFC / Central: Nelson United / Southern: Dunedin City | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1977 | 180 | 535 | - | - | Northern: Courier Rangers / Central: Waterside / Southern: Woolston | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1978 | 90 | 277 | - | - | Northern: Manurewa / Central: Manawatu United / Southern: Dunedin City | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1979 | 90 | 283 | - | - | Northern: Hamilton AFC / Central: Gisborne City / Southern: Christchurch Rangers | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1980 | 382 | 1239 | - | - | Northern: Takapuna / Central: Miramar Rangers / Southern: Woolston | ligas regionais (Northern 11, Central 10, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1981 | 446 | 1389 | - | - | Northern: East Coast Bays / Central: Napier City Rovers / Southern: Invercargill Thistle | ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1982 | 488 | 1478 | - | - | Northern: Papatoetoe / Central: Nelson United / Southern: Dunedin Technical | ligas regionais (Northern 12, Central 12, Southern Norte 12, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1983 | 463 | 1299 | - | - | Northern: Auckland University / Central: Stop Out / Southern: Christchurch Rangers | ligas regionais (Northern 14, Central 12, Southern Norte 10, Southern Sul 10 clubes) + 2ª fase da Northern League (grupos A e B) + final da Southern League (ida e volta) |
| 1984 | 324 | 981 | - | - | Northern: Hamilton AFC / Central: Stop Out / Southern: Christchurch Rangers | ligas regionais (Northern 10, Central 12, Southern Norte 10, Southern Sul 10 clubes) + playoff da Southern League (4 clubes) |
| 1985 | 446 | 1400 | - | - | Northern: Takapuna / Central: Manawatu United / Southern: Christchurch Rangers | ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1986 | 446 | 1432 | - | - | Northern: Mount Maunganui / Central: Napier City Rovers / Southern: Caversham | ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1987 | 370 | 1167 | - | - | Northern: Waikato United / Central: Waterside / Southern: Dunedin City B | ligas regionais (Northern 14, Central 12, Southern 8 clubes) |
| 1988 | 404 | 1257 | - | - | Northern: Takapuna / Central: Waterside Karori / Southern: Christchurch United B | ligas regionais (Northern 14, Central 12, Southern 10 clubes) |
| 1989 | 404 | 1151 | - | - | Northern: Mount Roskill / Central: New Plymouth Rangers / Southern: Burndale United | ligas regionais (Northern 14, Central 12, Southern 10 clubes) |
| 1990 | 404 | 1233 | - | - | Northern: Mt Albert-Ponsonby / Central: Petone / Southern: Burndale United | ligas regionais (Northern 14, Central 12, Southern 10 clubes) |
| 1991 | 354 | 1059 | - | - | Northern: Papatoetoe / Central: Wellington Olympic / Southern: Dunedin City | ligas regionais (Northern 12, Central 12, Southern 10 clubes) |
| 1992 | 354 | 1043 | - | - | Northern: Oratia United / Central: Wanganui East Athletic / Southern: Roslyn-Wakari | ligas regionais (Northern 12, Central 12, Southern 10 clubes) |
| 1993 | 470 | 1477 | - | - | Northern: Ellerslie / Central: Manawatu United / Southern: Cashmere Wanderers | ligas regionais (Northern 12, Central 13, Southern Norte 10, Southern Sul 10 clubes) + playoff de acesso da Southern League (ida e volta) |
| 1994 | 470 | 1561 | - | - | Northern: Mount Maunganui / Central: Tawa / Southern: New Brighton | ligas regionais (Northern 12, Central 13, Southern Norte 10, Southern Sul 10 clubes) + playoff de acesso da Southern League (ida e volta) |
| 1995 | 412 | 1501 | - | - | Northern: Melville United / Central: Wainuiomata / Southern: Caversham | ligas regionais (Northern 12, Central 12, Southern Norte 8, Southern Sul 10 clubes) + playoff de acesso da Southern League (ida e volta) |
| 1996 | 444 | 1698 | - | - | Northern: Lynn-Avon United / Central: Western Suburbs / Southern Norte: Northern Hearts / Southern Sul: Mosgiel | ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) |
| 1997 | 354 | 1279 | - | - | Northern: Mount Wellington / Central: Miramar Rangers / Southern: Dunedin Technical | ligas regionais (Northern 12, Central 12, Southern 10 clubes) |
| 1998 | 411 | 1672 | - | - | Northern: Metro FC / Central: Western Suburbs / Southern: Dunedin Technical / Mainland: Christchurch United | ligas regionais (Northern 12, Central 12, Southern 7, Mainland 8 clubes) |
| 1999 | 486 | 1833 | - | - | Northern: Tauranga City / Central: Island Bay United / Southern Norte: Christchurch Technical B / Southern Sul: Dunedin Technical B / Mainland: Halswell United | ligas regionais (Northern 10, Central 12, Southern Norte 10, Southern Sul 10, Mainland 8 clubes) |
| 2000 | 539 | 2083 | Caversham | Tauranga City | Northern: Tauranga City / Capital: Western Suburbs / Central Federation: Manawatu AFC B / Mainland: Halswell United / Football South: Caversham | ligas regionais (Northern 12, Capital 11, Central Federation 10, Mainland 11, Football South 10 clubes) + finais de zona + série de acesso (3 clubes) + jogo com o último da liga nacional |
| 2001 | 539 | 2046 | North Shore United | Wellington United | Northern: North Shore United / Capital: Wellington United / Central Federation: Napier City Rovers B / Mainland: Halswell United / Football South: Caversham | ligas regionais (Northern 12, Capital 10, Central Federation 10, Mainland 12, Football South 10 clubes) + finais de zona + série de acesso (3 clubes) |
| 2002 | 524 | 2064 | Caversham | Western Suburbs | Northern: Glenfield Rovers / Capital: Western Suburbs / Central Federation: Napier City Rovers B / Mainland: Ferrymead Bays / Football South: Caversham | ligas regionais (Northern 12, Capital 10, Central Federation 10, Mainland 12, Football South 9 clubes) + finais de zona + série de acesso (4 clubes) |
| 2003 | 474 | 1840 | - | - | Northern: Glenfield Rovers / Capital: Lower Hutt City / Central Federation: Manawatu AFC B / Mainland: Nomads United / Football South: Roslyn-Wakari | ligas regionais (Northern 12, Capital 10, Central Federation 10, Mainland 10, Football South 9 clubes) |
| 2004 | 542 | 2066 | - | - | Northern: Central United / Capital: Miramar Rangers / Central Federation: Napier City Rovers / Mainland: Nelson Suburbs / Football South: Caversham | ligas regionais (Northern 14, Capital 10, Central Federation 10, Mainland 10, Football South 10 clubes) |
| 2005 | 402 | 1472 | - | - | Northern: Bay Olympic / Central: Western Suburbs / Mainland: Nelson Suburbs / Football South: Caversham | ligas regionais (Northern 12, Central 10, Mainland 10, Football South 10 clubes) |
| 2006 | 433 | 1555 | - | - | Northern: Bay Olympic / Central: Miramar Rangers / Mainland: Ferrymead Bays / Football South: Caversham | ligas regionais (Northern 12, Central 10, Mainland 10, Football South 12 clubes) |
| 2007 | 427 | 1561 | - | - | Northern: Central United / Central: Western Suburbs / Mainland: Nomads United / Football South: Caversham | ligas regionais (Northern 12, Central 10, Mainland 8, Football South 12 clubes) |
| 2008 | 382 | 1525 | - | - | Northern: Central United / Central: Miramar Rangers / Mainland: Nelson Suburbs / Football South: Caversham | ligas regionais (Northern 12, Central 10, Mainland 8, Football South 11 clubes) |
| 2009 | 322 | 1207 | - | - | Northern: Melville United / Central: Western Suburbs / Mainland: Woolston Technical / Football South: Caversham | ligas regionais (Northern 10, Central 10, Mainland 8, Football South 11 clubes) + playoff do título da Northern League (4 clubes) |
| 2010 | 445 | 1725 | - | - | Northern: East Coast Bays / Central: Wellington Olympic / Mainland: Woolston Technical / Football South: Caversham | ligas regionais (Northern 18, Central 10, Mainland 8, Football South 10 clubes) + 2ª fase da Northern League (8 clubes) |
| 2011 | 354 | 1332 | - | - | Northern: Bay Olympic / Central: Miramar Rangers / Mainland: Ferrymead Bays / Football South: Dunedin Technical | ligas regionais (Northern 10, Central 10, Mainland 8, Football South 10 clubes) |
| 2012 | 336 | 1240 | - | - | Northern: Bay Olympic / Central: Napier City Rovers / Mainland: Ferrymead Bays / Football South: Caversham | ligas regionais (Northern 10, Central 10, Mainland 8, Football South 9 clubes) |
| 2013 | 354 | 1402 | - | - | Northern: East Coast Bays / Central: Miramar Rangers / Mainland: Cashmere Technical / Football South: Dunedin Technical | ligas regionais (Northern 10, Central 10, Mainland 8, Football South 10 clubes) |
| 2014 | 348 | 1332 | - | - | Northern: Glenfield Rovers / Central: Miramar Rangers / Mainland: Cashmere Technical / Football South: Caversham | ligas regionais (Northern 10, Central 10, Mainland 8, Football South 8 clubes) |
| 2015 | 369 | 1516 | - | - | Northern: Eastern Suburbs / Central: Napier City Rovers / Mainland: Cashmere Technical / Football South: Caversham | ligas regionais (Northern 12, Central 10, Mainland 8, Football South 7 clubes) |
| 2016 | 393 | 1555 | - | - | Northern: Central United / Central: Wellington Olympic / Mainland: Cashmere Technical / Football South: Caversham | ligas regionais (Northern 13, Central 10, Mainland 8, Football South 7 clubes) |
| 2017 | 378 | 1448 | - | - | Northern: Onehunga Sports / Central: Western Suburbs / Mainland: Ferrymead Bays / Football South: Caversham | ligas regionais (Northern 12, Central 10, Mainland 8, Football South 9 clubes) |
| 2018 | 384 | 1598 | - | - | Northern: Onehunga Sports / Central: Napier City Rovers / Mainland: Cashmere Technical / Football South: Dunedin Technical / Southern: Cashmere Technical / Mainland: qualificação: FC Twenty 11 / Football South Championship: Roslyn-Wakari | ligas regionais (Northern 12, Central 10, Mainland 8, Football South 9 clubes) + 2ª fase no Sul (Southern 8, Mainland: qualificação 3, Football South Championship 6 clubes) |
| 2019 | 393 | 1754 | - | - | Northern: North Shore United / Central: Western Suburbs / Mainland: Cashmere Technical / Football South: Mosgiel / Southern: Nelson Suburbs / Football South Championship: Green Island | ligas regionais (Northern 12, Central 10, Mainland 8, Football South 10 clubes) + 2ª fase no Sul (Southern 8, Football South Championship 7 clubes) |
| 2020 | 280 | 1141 | - | - | Northern: Auckland United / Central: Miramar Rangers / Mainland: Cashmere Technical / Football South: Green Island | ligas regionais (Northern 12, Central 10, Mainland 8, Football South 9 clubes) |
| 2021 | 409 | 1590 | - | - | NRFL Championship: Waiheke United / Capital: Lower Hutt City B / Central Federation: Havelock North Wanderers / Mainland: Cashmere Technical / Football South: Dunedin City Royals / Mainland: 2ª fase: Ferrymead Bays / Football South Championship: Mosgiel | ligas regionais (NRFL Championship 11, Capital 10, Central Federation 9, Mainland 8, Football South 8 clubes) + 2ª fase no Sul (Mainland: 2ª fase 6, Football South Championship 5 clubes) |
| 2022 | 368 | 1385 | - | - | NRFL Championship: West Coast Rangers / Capital: Stop Out / Central Federation: Whanganui Athletic / Football South: Dunedin City Royals B | ligas regionais (NRFL Championship 12, Capital 10, Central Federation 8, Football South 10 clubes) |
| 2023 | 352 | 1317 | - | - | NRFL Championship: Tauranga City / Capital: Wellington Olympic B / Central Federation: Marist Palmerston North / Football South: Mosgiel / Canterbury: University of Canterbury / Nelson: Nelson United | jogos incompletos: ligas regionais (NRFL Championship 12, Capital 10, Central Federation 5, Football South 10, Canterbury 8, Nelson 8 clubes) |
| 2024 | 384 | 1580 | - | - | NRFL Championship: Fencibles United / Capital: Wellington Olympic B / Central Federation: Palmerston North United / Football South: Mosgiel / Canterbury: Waimakariri United / Nelson: Blenheim Rangers | jogos incompletos: ligas regionais (NRFL Championship 12, Capital 10, Central Federation 9, Football South 10, Canterbury 10, Nelson 8 clubes) |
| 2025 | 294 | 1165 | - | - | NRFL Championship: Manukau United / Central 2: FC Western / Football South: Northern AFC / Canterbury: Christchurch United B / Nelson: Nelson United | jogos incompletos: ligas regionais (NRFL Championship 12, Central 2 10, Football South 9, Canterbury 11, Nelson 7 clubes) |
| 2026 | 294 | 1071 | - | - | NRFL Championship: Northern Rovers / Central 2: Taradale / Football South: Northern Hearts | ligas regionais (NRFL Championship 12, Central 2 10, Football South 9 clubes) |

## Decisões

- 1970: o playoff de acesso foi entre os três campeões regionais; o da Southern League foi o Caversham, 2º, no lugar do campeão; a RSSSF chama o Mount Albert de "Mt Albert-Ponsonby" (a fusão com o Ponsonby, feita para a NSL de 1971).
- 1971: o último da NSL (Western Suburbs) jogou o playoff de acesso com os três campeões regionais e caiu; ele fica fora da classificação da edição (D-159); o New Brighton subiu.
- 1972: a RSSSF tem só o playoff entre o Hamilton (Northern) e o Wellington Diamond United (Central), com o jogo-desempate em Wanganui; o campeão da Southern League (Invercargill City) não aparece nele.
- 1973: o último da NSL (Caversham) jogou o playoff de acesso com os três campeões regionais e caiu; ele fica fora da classificação da edição (D-159).
- 1974: o campeão da Southern League saiu de um playoff entre os dois primeiros de cada zona; o último da NSL (Wellington Diamond United) jogou o playoff de acesso e caiu; ele fica fora da classificação da edição (D-159).
- 1975: o último da NSL (Wellington City) jogou o playoff de acesso e caiu; ele fica fora da classificação da edição (D-159).
- 1977: subiram para a NSL de 1978: Courier Rangers, Waterside e Woolston WMC (RSSSF nz78).
- 1978: subiram para a NSL de 1979: Manurewa, Manawatu United e Dunedin City (RSSSF nz79).
- 1979: subiram para a NSL de 1980: Hamilton, Gisborne City e Christchurch Rangers (RSSSF nz80).
- 1980: subiram para a NSL de 1981: Takapuna City, Miramar Rangers e Woolston WMC (RSSSF nz81).
- 1981: subiram para a NSL de 1982: East Coast Bays, Napier City Rovers e Invercargill Thistle (os novos da NSL de 1982).
- 1982: subiram para a NSL de 1983: Papatoetoe, Nelson United e Dunedin Technical (os novos da NSL de 1983).
- 1987: o Waikato United subiu para a NSL de 1988, no lugar do Dunedin City (RSSSF nz87 e nz88).
- 1988: subiram para a NSL de 1989: Waitakere City e Waterside Karori (RSSSF nz88).
- 1989: o New Plymouth Rangers (então New Plymouth Old Boys; o nome de hoje desde 1993, D-160), campeão da Central League, subiu para a NSL de 1990 (RSSSF nz89: "Promoted - New Plymouth Old Boys").
- 1990: o Nelson United subiu para a NSL de 1991 (RSSSF nz90).
- 1976: sem playoff: os três campeões regionais (Hamilton, Nelson United e Dunedin City) subiram direto para a NSL de 1977, que passou a 12 clubes (RSSSF).
- 1983: houve playoff de acesso, sem os jogos na fonte: a Auckland University subiu; Stop Out e Christchurch Rangers não (RSSSF).
- 1984: houve playoff de acesso, sem os jogos na fonte: Stop Out e Christchurch Rangers não subiram (RSSSF).
- 1985: houve playoff de acesso, sem os jogos na fonte, ganho pela University, último da NSL, que ficou nela; Takapuna e Christchurch Rangers não subiram (RSSSF).
- 1986: o Mount Maunganui (Northern) e o Napier City Rovers (Central) subiram para a NSL de 1987, que passou a 14 clubes, com o Hutt Valley United, time de vários clubes (RSSSF).
- 1991: o Papatoetoe (Northern) subiu depois de um playoff, sem o placar na fonte, contra o Wellington Olympic (Central); o Dunedin City (Southern) não jogou, pelo custo das viagens (RSSSF).
- 1992: a NSL acabou: as ligas regionais de 1993 viraram a 1ª fase da Superclub Competition (nzl-1).
- 1993: a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo dela (Northern e Central League Premier, Southern League Div One Norte e Sul); o campeão de cada uma subia para a fase regional da Superclub; na Southern League, playoff de acesso entre as zonas (o Roslyn Wakari B, 1º do Sul, não podia subir).
- 1994: a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo dela; na Southern League, playoff de acesso entre as zonas (o Roslyn Wakari, 1º do Sul, não jogou).
- 1995: a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo dela; na Southern League, playoff de acesso entre os campeões das zonas.
- 1996: a liga nacional virou um torneio de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, jogadas à parte, com os clubes da liga nacional entre eles, ficam aqui como o 2º nível.
- 1997: a liga nacional era de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, à parte, ficam aqui; a Southern League ganhou a Premier acima das duas zonas da Div One.
- 1998: a liga nacional era de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, à parte, ficam aqui; os clubes de Christchurch de cima (Christchurch United, Rangers, Halswell) deixaram a Southern League pela Mainland Premier League, do mesmo nível que a Southern League Premier.
- 1999: a liga nacional voltou ao inverno, em duas ligas (North e South Island Soccer League, nzl-1); aqui, as ligas regionais logo abaixo delas (a Southern League sem a Premier, só as zonas da Div One, ao lado da Mainland).
- 2000: abaixo da liga nacional, cinco ligas das federações (Northern, Capital e Central Federation Premier, Mainland e Football South, a "South of the South League" da RSSSF); finais de zona e série de acesso entre os três campeões de zona pela RSSSF: o Caversham venceu a série (campeão da edição), mas perdeu o jogo de acesso para o Metro, último da liga nacional, que ficou; o Tauranga City subiu no lugar do Nelson Suburbs, que desistiu (o Caversham recorreu à arbitragem).
- 2001: abaixo da liga nacional, as cinco ligas das federações; finais de zona e série de acesso pela RSSSF; o Halswell United (Mainland) desistiu da final da zona Sul e o Caversham foi direto à série; o North Shore United venceu a série e subiu.
- 2002: abaixo da liga nacional, as cinco ligas das federações; na zona Sul o Caversham foi direto à série (os clubes de Christchurch já estavam na liga nacional pelo Canterbury United, entidade da cidade); o Caversham venceu a série com o último da liga nacional (Waitakere City, que caiu) e subiu.
- 2003: abaixo da liga nacional, as cinco ligas das federações; não houve acesso: a liga nacional acabou e os clubes dela voltaram às ligas regionais em 2004 (RSSSF).
- 2004: não houve liga nacional no inverno: os clubes dela voltaram às ligas regionais, e a liga de franquias (NZFC, nzl-1) começou em outubro; a decisão entre os campeões regionais (New Zealand Club Championship) foi cancelada (RSSSF); os 5º e 6º da Capital e da Central Federation League jogaram um quadrangular por duas vagas na Central League de 2005 (Wellington United e Manawatu), que fica de fora.
- 2009: o título da Northern League foi decidido num playoff dos 4 primeiros, ganho pelo Melville United (2º da liga), como no quadro de honra; o Lynn-Avon United foi o 1º da liga.
- 2010: a Northern League em duas fases: classificação de 18 em turno único e os 8 primeiros na Premier, com os jogos da classificação somados (os outros 10 foram para a Div One A e B); a página da 2ª fase repete os jogos da classificação.
- 2018: Mainland e Football South Premier League como 1ª metade; os 5 primeiros da Mainland e os 3 da Football South jogaram a Southern League (2ª fase), e os outros, a qualificação da Mainland e o Championship da Football South.
- 2019: Mainland e Football South Premier League como 1ª metade; os 5 primeiros da Mainland e os 3 da Football South jogaram a Southern League (2ª fase), e os outros da Football South, o Championship.
- 2020: temporada encurtada pela COVID-19: a Northern League parou depois de 8 rodadas, sem título ("Season discontinued due to Coronavirus. No titles awarded", Ultimate NZ Soccer); as outras ligas terminaram, com menos rodadas.
- 2021: a liga nacional (National League) passou a ter as ligas regionais como 1ª fase: a Northern e a Central League ficam na nzl-1 e aqui entram a Div One da Northern (NRFL Championship) e as ligas das federações; no Sul, a Mainland e a Football South Premier League foram a classificação para a Southern League (os 5 primeiros da Mainland e os 3 da Football South), que fica de fora, e os outros jogaram uma 2ª fase; a fase nacional de 2021 foi cancelada (COVID-19).
- 2022: as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as ligas logo abaixo delas; a Canterbury Premier League (Federação 6) fica de fora, sem tabela nem jogos na fonte (a Wikipédia, "Mainland Premier League", dá só o campeão: FC Twenty 11), e a Nelson Premiership também.
- 2023: as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as ligas logo abaixo delas; Canterbury e Nelson só com a tabela da RSSSF; os campeões da Capital e da Central Federation League e os da Canterbury, da Football South e da Nelson jogavam playoffs de acesso à Central e à Southern League (só na observação).
- 2024: as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as ligas logo abaixo delas; Canterbury e Nelson só com a tabela da RSSSF; playoffs de acesso à Central e à Southern League só na observação.
- 2025: a Central League ganhou a 2ª divisão (Central League 2), que fica aqui no lugar da Capital e da Central Federation League (que caíram para o 3º nível); Canterbury e Nelson só com a tabela da RSSSF; playoffs de acesso só na observação.
- 2026: a Canterbury Premier League e a Nelson Premiership de 2026 ficam de fora (sem tabela nem jogos: o Ultimate NZ Soccer não tem as páginas e a RSSSF vai até 2025; a Wikipédia, "Mainland Premier League", dá só o campeão da Canterbury: Nomads United B).
- 2005-2020: a liga nacional era a de franquias, de verão (nzl-1), sem acesso das ligas regionais; as ligas de inverno (Northern League, Central League, Mainland e Football South Premier League) ficam aqui como o 2º nível, sem campeão.
- Jogos com nota de rodapé (jogador irregular: os pontos foram para o adversário; a matriz às vezes traz o placar de campo, às vezes o dado): o placar da matriz, com a nota na observação; a tabela publicada tem os pontos da decisão.
- Times reserva: o clube da 1ª divisão no mesmo inverno tem o time B à parte (1970-1995, 1999-2003, 2021-2026); em 1996-1998 e 2004-2020 a liga nacional era de verão e não há time B (ver `coleta/nzl-2/clubes_nzl2.py`).
- Times com nomes diferentes na matriz e na tabela (vale o da tabela):
  - 1972, Northern League: "Whangarei" (matriz) = "Whangarei City" (tabela)
  - 1973, Northern League: "Whangarei" (matriz) = "Whangarei City" (tabela)
- "Courier Rangers" (Northern League, Auckland) fica separado do Christchurch Rangers (Southern League).
- "FC Nelson" (Nelson Premiership) fica separado do Nelson Suburbs (a nzl-copa junta os dois).

## Tabelas sem os jogos (só a tabela publicada)

- 1970: Northern League, Southern League
- 1971: Southern League
- 1972: Southern League
- 1973: Southern League
- 1974: Southern League Norte, Southern League Sul
- 1975: Southern League
- 1976: Southern League
- 1977: Southern League
- 1978: Central League, Southern League
- 1979: Central League, Southern League
- 1984: Southern League Sul
- 2023: Canterbury Premier League, Nelson Premiership
- 2024: Canterbury Premier League, Nelson Premiership
- 2025: Canterbury Premier League, Nelson Premiership

## Conferência (tabela publicada x tabela dos jogos; quadro de honra)

- 1970, Central League: Waterside 18/13/4/1/56/12/30 x jogos 18/13/4/1/54/12/30; Wellington United 18/7/1/10/25/38/15 x jogos 18/7/1/10/25/36/15
- 1971, Central League: Seatoun 18/7/5/6/27/20/19 x jogos 18/8/4/6/32/20/20; Naenae 18/5/5/8/24/33/15 x jogos 18/5/4/9/24/38/14
- 1971, Playoff de acesso: Takapuna 6/3/1/2/18/14/7 x jogos 6/3/2/1/18/11/8; Western Suburbs 6/2/2/2/16/10/6 x jogos 6/1/3/2/13/10/5
- 1973, Northern League: Hamilton AFC 20/12/6/2/51/25/28 x jogos 20/12/6/2/51/25/30; Eden 20/11/4/5/48/22/27 x jogos 20/11/4/5/48/22/26; Papakura City 20/6/7/7/27/34/21 x jogos 20/6/7/7/27/34/19; Whangarei City 20/4/5/11/32/53/12 x jogos 20/4/5/11/32/53/13
- 1973, Central League: Naenae 18/5/3/10/24/51/13 x jogos 18/5/3/10/24/49/13; Miramar Rangers 18/5/2/11/22/32/12 x jogos 18/5/2/11/20/32/12
- 1974, Northern League: Manurewa 18/14/2/2/45/13/31 x jogos 18/15/1/2/45/13/31; Hamilton AFC 17/10/3/4/46/18/22 x jogos 17/10/3/4/46/18/23
- 1974, Playoff de acesso: Caversham 5/4/0/1/8/3/8 x jogos 5/3/1/1/8/4/7; Porirua United 5/1/2/2/5/7/4 x jogos 5/1/3/1/6/7/5
- 1976, Central League: Miramar Rangers 18/12/2/4/40/19/26 x jogos 18/12/2/4/39/18/26; Waterside 18/6/6/6/19/24/18 x jogos 18/7/5/6/19/23/19; Hungaria 18/5/4/9/23/27/14 x jogos 18/5/4/9/22/26/14; Kiwi United 18/3/4/11/26/45/10 x jogos 18/3/3/12/25/45/9
- 1978, Northern League: Glenfield Rovers 18/5/5/8/15/29/15 x jogos 18/5/6/7/17/29/16; Lynndale 18/2/5/11/24/40/9 x jogos 18/1/6/11/24/42/8
- 1979, Northern League: Whangarei City 18/7/3/8/26/30/16 x jogos 18/7/3/8/26/30/17; Rotorua City 18/3/3/12/14/48/10 x jogos 18/3/3/12/14/48/9
- 1980, Northern League: Takapuna 20/11/7/2/38/16/31 x jogos 20/11/7/2/38/16/29; Mount Roskill 20/6/6/8/30/29/19 x jogos 20/6/6/8/28/27/18; Metro FC 20/10/5/5/32/21/18 x jogos 20/10/5/5/30/21/25; Papakura City 20/3/5/12/17/39/13 x jogos 20/3/5/12/17/39/11; Whangarei City 20/3/3/14/17/51/11 x jogos 20/3/3/14/17/51/9
- 1982, Northern League: Eden 22/7/7/8/34/35/22 x jogos 22/7/7/8/34/35/21; Papakura City 22/5/5/12/20/34/14 x jogos 22/5/5/12/20/34/15
- 1982, Southern League Norte: Woolston 22/10/6/6/30/25/26 x jogos 22/9/6/7/27/25/24; Western AFC 22/8/8/6/36/31/24 x jogos 22/9/8/5/36/28/26
- 1983, Southern League Norte: Cashmere Wanderers 18/10/5/3/28/16/38 x jogos 18/10/5/3/28/16/35; Christchurch United B 18/7/4/7/24/22/22 x jogos 18/7/4/7/24/22/25
- 1983, Southern League Sul: Green Island 18/5/5/8/40/45/20 x jogos 18/5/5/8/30/45/20
- 1984, Central League: Seatoun 22/12/1/9/29/34/37 x jogos 22/11/2/9/27/34/35; Petone 22/6/6/10/22/26/24 x jogos 22/6/7/9/22/24/25
- 1984, Southern League (playoff): Christchurch Rangers 6/5/0/1/18/10/15 x jogos 6/5/0/1/19/10/15; Nomads United 6/3/1/2/10/11/10 x jogos 6/4/0/2/10/9/12; Roslyn-Wakari 6/2/1/3/11/10/7 x jogos 6/2/0/4/9/11/6
- 1985, Northern League: East Coast Bays 22/10/7/5/37/2/37 x jogos 22/10/7/5/37/26/37
- 1985, Central League: Wellington City 22/10/7/5/34/24/37 x jogos 22/10/7/5/34/25/37; Wellington Olympic 22/4/7/11/38/47/19 x jogos 22/4/7/11/39/47/19
- 1986, Southern League Norte: Halswell United 18/14/2/2/41/14/44 x jogos 18/14/2/2/42/14/44; Woolston 18/6/5/7/26/21/23 x jogos 18/7/5/6/26/22/26; Christchurch Rangers 18/6/4/8/23/23/22 x jogos 18/6/4/8/23/25/22; South Canterbury United 18/7/1/10/27/46/22 x jogos 18/7/1/10/29/46/22; Western AFC 18/4/3/11/23/45/15 x jogos 18/3/3/12/23/45/12
- 1987, Northern League: Takapuna 26/12/5/9/53/46/41 x jogos 26/12/6/8/53/45/42; South Auckland Rangers 26/6/8/12/30/42/26 x jogos 26/5/9/12/29/42/24
- 1988, Southern League: Christchurch United B 18/12/4/2/34/20/40 x jogos 18/13/3/2/33/18/42; Dunedin City 18/12/2/4/45/21/38 x jogos 18/12/2/4/45/20/38; Christchurch Technical 18/9/5/4/33/19/32 x jogos 18/8/6/4/33/21/30; Mosgiel 18/9/3/6/33/28/30 x jogos 18/8/3/7/30/32/27; Christchurch Rangers 18/6/3/9/22/26/21 x jogos 18/7/3/8/23/24/24; Oamaru 18/3/3/12/18/42/12 x jogos 18/3/3/12/21/41/12
- 1990, Northern League: Blockhouse Bay 26/12/10/4/43/22/48 x jogos 26/12/10/4/43/22/46; Rotorua City 26/3/6/17/22/55/14 x jogos 26/3/6/17/22/55/15
- 1990, Central League: Wellington Olympic 22/10/6/6/41/27/36 x jogos 22/10/6/6/41/28/36; Porirua Viard United 22/7/6/9/30/32/27 x jogos 22/7/6/9/31/32/27
- 1991, Central League: Wellington Olympic 22/12/6/4/53/25/42 x jogos 22/13/5/4/53/24/44; Wainuiomata 22/7/6/9/24/27/27 x jogos 22/7/5/10/23/27/26
- 1991, Southern League: Christchurch United B 18/11/4/3/45/14/37 x jogos 18/10/5/3/43/14/35; Christchurch Technical 18/11/3/4/40/32/36 x jogos 18/11/4/3/40/30/37; Western AFC 18/6/4/8/19/27/22 x jogos 18/6/4/8/19/28/22
- 1993, Southern League Norte: New Brighton 18/11/5/2/36/15/38 x jogos 18/11/5/2/38/15/38; Nomads United 18/6/5/7/22/32/23 x jogos 18/5/5/8/22/35/20; Riccarton 18/5/7/6/26/15/22 x jogos 18/6/7/5/28/15/25; Northern Hearts 18/6/3/9/25/32/21 x jogos 18/6/3/9/26/34/21
- 1995, Central League: Tararua United 22/15/1/6/7/29/46 x jogos 22/15/1/6/73/29/46
- 1996, Southern League Sul: Roslyn-Wakari 18/13/3/2/94/21/43 x jogos 18/13/3/2/94/21/42
- 1998, Central League: Lower Hutt City 22/14/0/8/51/31/42 x jogos 22/14/0/8/52/31/42; Island Bay United 22/7/3/12/37/53/24 x jogos 22/7/3/12/37/54/24
- 1999, Central League: Waterside Karori 22/16/3/3/59/26/51 x jogos 22/16/3/3/59/25/51; Paraparaumu United 22/13/3/6/66/27/42 x jogos 22/13/3/6/65/27/42
- 1999, Southern League Sul: Dunedin Technical B 18/15/2/1/58/15/47 x jogos 18/15/2/1/68/15/47; Caversham B 18/12/2/4/44/16/38 x jogos 18/12/2/4/42/16/38; Mosgiel 18/9/0/9/46/29/27 x jogos 18/9/0/9/47/29/27; Waihopai 18/3/1/14/32/52/10 x jogos 18/2/1/15/29/55/7; Timaru City 18/0/0/18/11/106/0 x jogos 18/1/0/17/14/102/3
- 2000: 242 jogos das ligas regionais com a data da RSSSF
- 2001: 207 jogos das ligas regionais com a data da RSSSF
- 2001, Football South Premier League: Roslyn-Wakari 18/4/2/11/18/55/14 x jogos 18/4/2/12/18/55/14
- 2002: 327 jogos das ligas regionais com a data da RSSSF
- 2002, Capital Premier League: Wellington Marist 18/3/5/10/24/50/11 x jogos 18/3/5/10/24/50/14
- 2003: 281 jogos das ligas regionais com a data da RSSSF
- 2003, Football South Premier League: Mosgiel 16/3/2/11/35/53/11 x jogos 16/3/2/11/35/54/11
- 2004: 329 jogos das ligas regionais com a data da RSSSF
- 2005: 244 jogos das ligas regionais com a data da RSSSF
- 2005, Central League: Gisborne City 18/10/4/4/49/23/34 x jogos 18/10/4/4/53/23/34; Red Sox Manawatu 18/0/2/16/8/64/2 x jogos 18/0/2/16/8/68/2
- 2008, Mainland Premier League: Nelson Suburbs 21/17/4/0/62/10/55 x jogos 21/16/4/1/59/13/52; Western AFC 21/9/1/11/32/31/28 x jogos 21/8/2/11/30/32/26; Ferrymead Bays 21/5/4/12/30/44/19 x jogos 21/6/5/10/34/39/23
- 2008, Football South Premier League: Queenstown Rovers 15/6/2/6/25/41/20 x jogos 15/6/2/7/25/41/20; Green Island 15/4/2/8/18/43/14 x jogos 15/4/2/9/18/43/14
- 2010, Mainland Premier League: Western AFC 21/10/6/5/43/32/33 x jogos 21/10/6/5/43/32/36
- 2013, Central League: Miramar Rangers 18/11/6/1/53/26/39 x jogos 18/11/6/1/53/27/39; Tawa 18/2/2/14/17/53/8 x jogos 18/2/2/14/18/53/8
- 2014, Football South Premier League: Otago University 21/9/3/9/31/29/30 x jogos 21/9/4/8/31/29/31; Queenstown Rovers 21/6/4/11/34/42/22 x jogos 21/6/5/10/34/42/23; Northern AFC 21/5/3/13/18/69/18 x jogos 21/4/4/13/18/69/16; Green Island 21/4/5/12/16/36/17 x jogos 21/3/6/12/16/36/15
- 2017, Football South Premier League: Dunedin Technical 16/8/5/5/43/24/29 x jogos 16/8/5/3/43/24/29
- 2018, Northern League: Manukau United 22/11/6/5/54/42/34 x jogos 22/11/6/5/54/42/39; Three Kings United 22/4/6/12/29/36/13 x jogos 22/4/6/12/29/36/18
- 2018, Football South Premier League: Green Island 8/3/1/4/14/14/10 x jogos 8/2/1/5/13/15/7; Otago University 8/0/1/7/8/29/1 x jogos 8/1/1/6/9/28/4
- 2019, Northern League: Onehunga Sports 22/13/5/4/54/33/44 x jogos 22/13/5/4/54/32/44; Melville United 22/11/2/9/45/29/35 x jogos 22/11/2/9/44/29/35; Waitakere City 22/8/2/12/33/46/22 x jogos 22/8/2/12/33/46/26; Glenfield Rovers 22/5/2/15/32/49/15 x jogos 22/5/2/15/32/49/17
- 2019, Southern League: Nelson Suburbs 7/5/2/0/16/4/17 x jogos 7/5/2/0/17/5/17; Coastal Spirit 7/4/1/2/18/11/13 x jogos 7/4/1/2/19/12/13
- 2019, Football South Championship: Queenstown Rovers 12/5/1/6/28/29/17 x jogos 12/5/1/6/28/29/16
- 2020: Northern League sem quadro de honra
- 2020, Central League: Wellington Olympic 18/12/0/6/56/24/36 x jogos 18/12/0/6/54/23/36; Waterside Karori 18/5/2/11/27/59/17 x jogos 18/5/2/11/26/57/17
- 2020, Mainland Premier League: Ferrymead Bays 21/11/5/5/35/21/38 x jogos 21/10/7/4/35/21/37
- 2022, NRFL Championship: Northern Rovers 22/8/6/8/26/30/30 x jogos 22/8/6/8/27/31/30
- 2022, Central Federation League: Massey University 14/7/1/6/27/30/22 x jogos 14/7/1/6/28/31/22; Levin 14/1/1/12/12/43/4 x jogos 14/1/1/12/13/44/4
- 2022, Football South Premier League: Wanaka 18/10/4/4/44/33/34 x jogos 18/10/4/4/46/33/34; Otago University 18/4/1/13/27/42/13 x jogos 18/4/1/13/27/44/13
- 2023, NRFL Championship: Northern Rovers 22/6/2/13/23/42/20 x jogos 22/6/2/14/23/42/20; Onehunga-Mangere United 22/3/5/13/19/44/14 x jogos 22/3/5/14/19/44/14; Metro FC 22/2/4/15/27/64/10 x jogos 22/2/4/16/27/64/10
- 2023, Central Federation League: Palmerston North United 16/9/0/7/45/30/27 x jogos 16/9/0/7/43/30/27; Gisborne Thistle 16/5/3/8/38/48/18 x jogos 16/5/3/8/38/46/18
- 2025, NRFL Championship: Takapuna 22/7/3/12/33/39/24 x jogos 22/7/3/12/30/38/24; Ellerslie 22/6/6/10/45/55/24 x jogos 22/6/6/10/48/56/24
- 2025: tabela da RSSSF (nz2025.html, linha 445): FC Twenty 11 com 20 jogos e 2/2/15 V/E/D

## O que não deu para coletar

- Datas, rodadas, autores dos gols e público (a matriz só tem o placar; os autores só nos playoffs de 2000-2002, da RSSSF, 13 jogos no gols.csv e 3 só no texto); os jogos das tabelas sem matriz; o playoff de acesso de 1983-1985 e 1991 (sem os jogos na fonte); o playoff da Southern League de 1972 (que é da Div Two).
- Partes 2 a 4: a Canterbury Premier League e a Nelson Premiership de 2022 e 2026 (sem tabela nem jogos na fonte); os jogos de Canterbury e Nelson de 2023-2025 (só a tabela da RSSSF); a South Island Football Championship (2008-2017, decisão entre os campeões da Mainland e da Football South: página não baixada); os playoffs de acesso e rebaixamento entre as divisões (só na observação, de 2023 a 2025); o quadrangular de 2004 por vagas na Central League de 2005; a Southern League de 2021 (fase regional da liga nacional).
