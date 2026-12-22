# Coleta: Ligas Regionais da Nova Zelândia, o 2º nível (`nzl-2`)

Gerado por `python coleta/nzl-2/importar.py`. Pacote em `data/coleta/nzl-2/pacote/`.

## Resumo

- 23 edições (1970-1992), 6904 jogos, 21469 gols, 121 clubes.
- Escopo aprovado pelo Guilherme em 22/12/2026 (docstring de `coleta/nzl-2/importar.py`): parte 1 de 4.

## Fontes

- **Ultimate NZ Soccer** (`data/coleta/nzl-2/unzs/`, de Jeremy Ruane): página de cada ano de cada liga regional (matriz de resultados, tabela e notas), as finais da Southern League e o quadro de honra.
- **RSSSF** (`data/coleta/nzl-1/rsssf/nz70` a `nz92`): o playoff de acesso de 1970 a 1975 e as notas sobre o acesso.

## Edição a edição

| Ano | Jogos | Gols | Campeão | Vice | Campeões regionais (N / C / S) | Formato |
|---|---|---|---|---|---|---|
| 1970 | 96 | 349 | Mount Albert | Caversham | Mount Albert / Waterside / Christchurch Technical | ligas regionais (Northern 8, Central 10, Southern 10 clubes) + playoff de acesso à NSL (3 clubes) |
| 1971 | 192 | 738 | New Brighton | Takapuna | Takapuna / Waterside / New Brighton | ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes) |
| 1972 | 183 | 654 | Wellington United | Hamilton AFC | Hamilton AFC / Wellington United / Invercargill City | ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (ida e volta e desempate) |
| 1973 | 212 | 719 | North Shore United | Caversham | North Shore United / Waterside / Christchurch Rangers | ligas regionais (Northern 11, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes) |
| 1974 | 204 | 609 | Caversham | Wellington United | Eden / Porirua United / Caversham | ligas regionais (Northern 10, Central 10, Southern Norte 8, Southern Sul 8 clubes) + playoff da Southern League (4 clubes) + playoff de acesso à NSL (4 clubes) |
| 1975 | 192 | 593 | Wellington United | Wellington City | Manurewa / Wellington United / Christchurch Rangers | ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (4 clubes) |
| 1976 | 180 | 584 | - | - | Hamilton AFC / Nelson United / Dunedin City | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1977 | 180 | 535 | - | - | Courier Rangers / Waterside / Woolston Working Mens Club | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1978 | 90 | 277 | - | - | Manurewa / Manawatu United / Dunedin City | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1979 | 90 | 283 | - | - | Hamilton AFC / Gisborne City / Christchurch Rangers | ligas regionais (Northern 10, Central 10, Southern 10 clubes) |
| 1980 | 382 | 1239 | - | - | Takapuna / Miramar Rangers / Woolston Working Mens Club | ligas regionais (Northern 11, Central 10, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1981 | 446 | 1389 | - | - | East Coast Bays / Napier City Rovers / Invercargill Thistle | ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1982 | 488 | 1478 | - | - | Papatoetoe / Nelson United / Dunedin Technical | ligas regionais (Northern 12, Central 12, Southern Norte 12, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1983 | 463 | 1299 | - | - | Auckland University / Stop Out / Christchurch Rangers | ligas regionais (Northern 14, Central 12, Southern Norte 10, Southern Sul 10 clubes) + 2ª fase da Northern League (grupos A e B) + final da Southern League (ida e volta) |
| 1984 | 324 | 981 | - | - | Hamilton AFC / Stop Out / Christchurch Rangers | ligas regionais (Northern 10, Central 12, Southern Norte 10, Southern Sul 10 clubes) + playoff da Southern League (4 clubes) |
| 1985 | 446 | 1400 | - | - | Takapuna / Manawatu United / Christchurch Rangers | ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1986 | 446 | 1432 | - | - | Mount Maunganui / Napier City Rovers / Caversham | ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta) |
| 1987 | 370 | 1167 | - | - | Waikato United / Waterside / Dunedin City B | ligas regionais (Northern 14, Central 12, Southern 8 clubes) |
| 1988 | 404 | 1257 | - | - | Takapuna / Waterside Karori / Christchurch United B | ligas regionais (Northern 14, Central 12, Southern 10 clubes) |
| 1989 | 404 | 1151 | - | - | Mount Roskill / New Plymouth Old Boys / Burndale United | ligas regionais (Northern 14, Central 12, Southern 10 clubes) |
| 1990 | 404 | 1233 | - | - | Mt Albert-Ponsonby / Petone / Burndale United | ligas regionais (Northern 14, Central 12, Southern 10 clubes) |
| 1991 | 354 | 1059 | - | - | Papatoetoe / Wellington Olympic / Dunedin City | ligas regionais (Northern 12, Central 12, Southern 10 clubes) |
| 1992 | 354 | 1043 | - | - | Oratia United / Wanganui East Athletic / Roslyn-Wakari | ligas regionais (Northern 12, Central 12, Southern 10 clubes) |

## Decisões

- 1970: o playoff de acesso foi entre os três campeões regionais; o da Southern League foi o Caversham, 2º, no lugar do campeão; a RSSSF chama o Mount Albert de "Mt Albert-Ponsonby" (a fusão com o Ponsonby, feita para a NSL de 1971).
- 1971: o último da NSL (Western Suburbs) jogou o playoff de acesso com os três campeões regionais e caiu.
- 1972: a RSSSF tem só o playoff entre o Hamilton (Northern) e o Wellington Diamond United (Central), com o jogo-desempate em Wanganui; o campeão da Southern League (Invercargill City) não aparece nele.
- 1973: o último da NSL (Caversham) jogou o playoff de acesso com os três campeões regionais e caiu.
- 1974: o campeão da Southern League saiu de um playoff entre os dois primeiros de cada zona; o último da NSL (Wellington Diamond United) jogou o playoff de acesso e caiu.
- 1975: o último da NSL (Wellington City) jogou o playoff de acesso e caiu.
- 1976: sem playoff: os três campeões regionais (Hamilton, Nelson United e Dunedin City) subiram direto para a NSL de 1977, que passou a 12 clubes (RSSSF).
- 1983: houve playoff de acesso, sem os jogos na fonte: a Auckland University subiu; Stop Out e Christchurch Rangers não (RSSSF).
- 1984: houve playoff de acesso, sem os jogos na fonte: Stop Out e Christchurch Rangers não subiram (RSSSF).
- 1985: houve playoff de acesso, sem os jogos na fonte, ganho pela University, último da NSL, que ficou nela; Takapuna e Christchurch Rangers não subiram (RSSSF).
- 1986: o Mount Maunganui (Northern) e o Napier City Rovers (Central) subiram para a NSL de 1987, que passou a 14 clubes, com o Hutt Valley United, time de vários clubes (RSSSF).
- 1991: o Papatoetoe (Northern) subiu depois de um playoff, sem o placar na fonte, contra o Wellington Olympic (Central); o Dunedin City (Southern) não jogou, pelo custo das viagens (RSSSF).
- 1992: a NSL acabou: as ligas regionais de 1993 viraram a 1ª fase da Superclub Competition (nzl-1).
- Jogos com nota de rodapé (jogador irregular: os pontos foram para o adversário, o placar ficou): o placar da matriz, com a nota na observação; a tabela publicada tem os pontos da decisão.
- Times com nomes diferentes na matriz e na tabela (vale o da tabela):
  - 1972, Northern League: "Whangarei" (matriz) = "Whangarei City" (tabela)
  - 1973, Northern League: "Whangarei" (matriz) = "Whangarei City" (tabela)
- "Courier Rangers" (Northern League, Auckland) fica separado do Christchurch Rangers (Southern League). A nzl-1 e a nzl-copa juntam os dois: a corrigir lá, quando o Guilherme mandar.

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

## Conferência (tabela publicada x tabela dos jogos; quadro de honra)

- 1970, Central League: Waterside 18/13/4/1/56/12/30 x jogos 18/13/4/1/54/12/30; Wellington United 18/7/1/10/25/38/15 x jogos 18/7/1/10/25/36/15
- 1971, Central League: Seatoun 18/7/5/6/27/20/19 x jogos 18/8/4/6/32/20/20; Naenae Old Boys 18/5/5/8/24/33/15 x jogos 18/5/4/9/24/38/14
- 1971, Playoff de acesso: Takapuna 6/3/1/2/18/14/7 x jogos 6/3/2/1/18/11/8; Western Suburbs 6/2/2/2/16/10/6 x jogos 6/1/3/2/13/10/5
- 1973, Northern League: Hamilton AFC 20/12/6/2/51/25/28 x jogos 20/12/6/2/51/25/30; Eden 20/11/4/5/48/22/27 x jogos 20/11/4/5/48/22/26; Papakura City 20/6/7/7/27/34/21 x jogos 20/6/7/7/27/34/19; Whangarei City 20/4/5/11/32/53/12 x jogos 20/4/5/11/32/53/13
- 1973, Central League: Naenae Old Boys 18/5/3/10/24/51/13 x jogos 18/5/3/10/24/49/13; Miramar Rangers 18/5/2/11/22/32/12 x jogos 18/5/2/11/20/32/12
- 1974, Northern League: Manurewa 18/14/2/2/45/13/31 x jogos 18/15/1/2/45/13/31; Hamilton AFC 17/10/3/4/46/18/22 x jogos 17/10/3/4/46/18/23
- 1974, Playoff de acesso: Caversham 5/4/0/1/8/3/8 x jogos 5/3/1/1/8/4/7; Porirua United 5/1/2/2/5/7/4 x jogos 5/1/3/1/6/7/5
- 1976, Central League: Miramar Rangers 18/12/2/4/40/19/26 x jogos 18/12/2/4/39/18/26; Waterside 18/6/6/6/19/24/18 x jogos 18/7/5/6/19/23/19; Hungaria 18/5/4/9/23/27/14 x jogos 18/5/4/9/22/26/14; Kiwi United 18/3/4/11/26/45/10 x jogos 18/3/3/12/25/45/9
- 1978, Northern League: Glenfield Rovers 18/5/5/8/15/29/15 x jogos 18/5/6/7/17/29/16; Lynndale 18/2/5/11/24/40/9 x jogos 18/1/6/11/24/42/8
- 1979, Northern League: Whangarei City 18/7/3/8/26/30/16 x jogos 18/7/3/8/26/30/17; Rotorua City 18/3/3/12/14/48/10 x jogos 18/3/3/12/14/48/9
- 1980, Northern League: Takapuna 20/11/7/2/38/16/31 x jogos 20/11/7/2/38/16/29; Mount Roskill 20/6/6/8/30/29/19 x jogos 20/6/6/8/28/27/18; Metro FC 20/10/5/5/32/21/18 x jogos 20/10/5/5/30/21/25; Papakura City 20/3/5/12/17/39/13 x jogos 20/3/5/12/17/39/11; Whangarei City 20/3/3/14/17/51/11 x jogos 20/3/3/14/17/51/9
- 1982, Northern League: Eden 22/7/7/8/34/35/22 x jogos 22/7/7/8/34/35/21; Papakura City 22/5/5/12/20/34/14 x jogos 22/5/5/12/20/34/15
- 1982, Southern League Norte: Woolston Working Mens Club 22/10/6/6/30/25/26 x jogos 22/9/6/7/27/25/24; Western AFC 22/8/8/6/36/31/24 x jogos 22/9/8/5/36/28/26
- 1983, Southern League Norte: Cashmere Wanderers 18/10/5/3/28/16/38 x jogos 18/10/5/3/28/16/35; Christchurch United B 18/7/4/7/24/22/22 x jogos 18/7/4/7/24/22/25
- 1983, Southern League Sul: Green Island 18/5/5/8/40/45/20 x jogos 18/5/5/8/30/45/20
- 1984, Central League: Seatoun 22/12/1/9/29/34/37 x jogos 22/11/2/9/27/34/35; Petone 22/6/6/10/22/26/24 x jogos 22/6/7/9/22/24/25
- 1984, Southern League (playoff): Christchurch Rangers 6/5/0/1/18/10/15 x jogos 6/5/0/1/19/10/15; Nomads United 6/3/1/2/10/11/10 x jogos 6/4/0/2/10/9/12; Roslyn-Wakari 6/2/1/3/11/10/7 x jogos 6/2/0/4/9/11/6
- 1985, Northern League: East Coast Bays 22/10/7/5/37/2/37 x jogos 22/10/7/5/37/26/37
- 1985, Central League: Wellington City 22/10/7/5/34/24/37 x jogos 22/10/7/5/34/25/37; Wellington Olympic 22/4/7/11/38/47/19 x jogos 22/4/7/11/39/47/19
- 1986, Southern League Norte: Halswell United 18/14/2/2/41/14/44 x jogos 18/14/2/2/42/14/44; Woolston Working Mens Club 18/6/5/7/26/21/23 x jogos 18/7/5/6/26/22/26; Christchurch Rangers 18/6/4/8/23/23/22 x jogos 18/6/4/8/23/25/22; South Canterbury United 18/7/1/10/27/46/22 x jogos 18/7/1/10/29/46/22; Western AFC 18/4/3/11/23/45/15 x jogos 18/3/3/12/23/45/12
- 1987: Northern: 1º da fonte Waikato United x quadro de honra "AFC Waikato"
- 1987, Northern League: Takapuna 26/12/5/9/53/46/41 x jogos 26/12/6/8/53/45/42; South Auckland Rangers 26/6/8/12/30/42/26 x jogos 26/5/9/12/29/42/24
- 1988, Southern League: Christchurch United B 18/12/4/2/34/20/40 x jogos 18/13/3/2/33/18/42; Dunedin City 18/12/2/4/45/21/38 x jogos 18/12/2/4/45/20/38; Christchurch Technical 18/9/5/4/33/19/32 x jogos 18/8/6/4/33/21/30; Mosgiel 18/9/3/6/33/28/30 x jogos 18/8/3/7/30/32/27; Christchurch Rangers 18/6/3/9/22/26/21 x jogos 18/7/3/8/23/24/24; Oamaru 18/3/3/12/18/42/12 x jogos 18/3/3/12/21/41/12
- 1990, Northern League: Blockhouse Bay 26/12/10/4/43/22/48 x jogos 26/12/10/4/43/22/46; Rotorua City 26/3/6/17/22/55/14 x jogos 26/3/6/17/22/55/15
- 1990, Central League: Wellington Olympic 22/10/6/6/41/27/36 x jogos 22/10/6/6/41/28/36; Porirua Viard United 22/7/6/9/30/32/27 x jogos 22/7/6/9/31/32/27
- 1991, Central League: Wellington Olympic 22/12/6/4/53/25/42 x jogos 22/13/5/4/53/24/44; Wainuiomata 22/7/6/9/24/27/27 x jogos 22/7/5/10/23/27/26
- 1991, Southern League: Christchurch United B 18/11/4/3/45/14/37 x jogos 18/10/5/3/43/14/35; Christchurch Technical 18/11/3/4/40/32/36 x jogos 18/11/4/3/40/30/37; Western AFC 18/6/4/8/19/27/22 x jogos 18/6/4/8/19/28/22

## O que não deu para coletar

- Datas, rodadas, autores dos gols e público (a matriz só tem o placar); os jogos das tabelas sem matriz; o playoff de acesso de 1983-1985 e 1991 (sem os jogos na fonte); o playoff da Southern League de 1972 (que é da Div Two).
