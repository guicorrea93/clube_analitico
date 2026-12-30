# Coleta: Chatham Cup (`nzl-copa`)

Gerado por `python coleta/nzl-copa/importar.py`. Pacote em `data/coleta/nzl-copa/pacote/`.

## Resumo

- 98 edições (1923 a 2026, sem 1937, 1941, 1942, 1943, 1944, 2020); 8360 jogos, 36707 gols, 4934 com autor.
  - parte 1 (1923-1964): 37 edições, 577 jogos, 2808 gols, 1763 com autor;
  - parte 2 (1965-1997): 33 edições, 4190 jogos, 17551 gols, 153 com autor;
  - parte 3 (1998-2026): 28 edições, 3593 jogos, 16348 gols, 3018 com autor;
- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/nzl-copa/edicoes.py`): de 1923 a 2026, todas as fases que as fontes têm, em três partes (1923-1964, 1965-1997, 1998-2026); 1952 com dois campeões (D-162); escanteios e cara ou coroa = empate com quem passou na observação; jogos repetidos separados.
- Clubes: o critério da nzl-1 (troca de nome = um clube; fusão = outro); os que estão na nzl-1 com o nome de lá; o link da Wikipédia não decide (docstring de `coleta/nzl-copa/clubes_copa.py`).

## Fontes

- **Wikipédia em inglês** (`data/coleta/nzl-copa/wikipedia/`, `baixar_wikipedia.py`): um artigo por edição; os jogos em {{football box}} (data, estádio, cidade, autores), tirados dos jornais da época (Papers Past).
- **Ultimate NZ Soccer** (`data/coleta/nzl-copa/unzs/`, `baixar_unzs.py`): todas as finais (com os autores e a província) e as finais das ilhas Norte e Sul; o campeão e o vice. Tem também todas as fases de 1965 em diante.
- **RSSSF** (`data/coleta/nzl-copa/rsssf/`, `baixar_rsssf.py`): a lista de finais (2ª fonte do campeão) e a final de cada ano, com escalações, árbitro e público.

## Correções e decisões

- `unzs:1999:41:5`: o adversário é o West Harbour, não o Otahuhu United (que caiu antes, 5-3 para o West Harbour): NZ Herald (Terry Maddaford, "Soccer: Chatham Cup cakewalk for champions Central", maio de 1999): "Suburbs should go at least another round after being drawn against non-league West Harbour".
- `unzs:2000:32:1`: o mandante é o Palmerston North Marist, como na RSSSF (nz00: "Palm Nth Marist 0-2 Wairarapa United"); o Ultimate NZ Soccer escreve Palmerston North End, que caiu na fase anterior.
- `wikipedia:1925:491`: "RSA won by default": W.O. a favor do Palmerston North RSA.
- `wikipedia:1925:571`: "RSA won by default": W.O. a favor do Palmerston North RSA.
- `wikipedia:1928:384`: "Thistle withdrawn by N.Z.F.A", "Ponsonby win by default": W.O. a favor do Ponsonby (o Auckland Thistle foi tirado da copa pela federação).
- `wikipedia:1929:237`: W.O. sem o vencedor na página: o Gisborne Thistle jogou as quartas de final.
- `wikipedia:1933:131`: "Match result void after protest by Swifts": resultado anulado depois do protesto do Swifts (o jogo foi jogado de novo); não conta.
- `wikipedia:1949:148`: a RSSSF dá dois empates em 1-1 entre Petone e Waterside na eliminatória de Wellington e o Petone passando nos escanteios (1-0) no segundo; a Wikipédia só tem um dos jogos.
- `wikipedia:1952:75`: a página põe todos os jogos em "Results", sem a fase; o Mangakino (Bay of Plenty) contra o North Shore (Auckland) uma semana antes da final da ilha Norte é o jogo entre as zonas (quartas de final); a página dá o Mangakino como representante da federação da Bay of Plenty.
- `wikipedia:1963:384`: a Wikipédia dá 4-1, mas lista só 3 autores do North Shore; o Ultimate NZ Soccer e a RSSSF dão 3-1.
- `rsssf:nz04:1384`: descartado.
- `unzs:1965:42:1`: RSSSF nz65, seção de Wanganui: "Final: Wanganui United 1-0 Western Suburbs"; o Western Suburbs de Wellington já tinha caído na 2ª fase (Northern (Wellington) 6-2 Western Suburbs).
- `unzs:1968:13:1`: o "Northern" do Lower Hutt City (Wellington) é o Northern de Wellington (1965-1971), não o Northern AFC de Dunedin, que joga a 3ª fase.
- `rsssf:nz05:384`: RSSSF nz05: "Navy lbd Three Kings United" no "Round 1" Northern, que é a 2ª fase do pacote (a 1ª é a preliminar do Ultimate NZ Soccer); o Three Kings joga a 3ª fase.
- `unzs:1966:3:1`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1966:17:5`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1967:38:5`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1967:48:1`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1967:53:5`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1968:36:5`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1968:42:1`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1968:50:1`: o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu).
- `unzs:1969:13:5`: o Shamrock de Napier (RSSSF nz69: "Napier Shamrock", na liga de Hawke's Bay), não o de Christchurch, que joga em Canterbury no mesmo ano.
- `unzs:2023:21:1`: o "Central" do Ultimate NZ Soccer é o Central SC da RSSSF (o jogo é no A&P Showgrounds de Blenheim), não o Central United de Auckland.
- `unzs:1979:15:1`: RSSSF nz79: "Porirua City 1-13 Victoria University" (o Porirua United segue na copa: o Ultimate NZ Soccer trocou os nomes).
- `unzs:1987:30:1`: RSSSF nz87: "Massey University bt Red Sox" (o Massey joga a 3ª fase); o Ultimate NZ Soccer dá 1-2.
- `wikipedia:1947:97`: RSSSF nzcuphist: "2-1 *aet"; a Wikipédia: "The only goal of extra time came through Waterside's Toby Janes" (NZLC-012).
- `wikipedia:1962:124`: Wikipédia: "* Won on corners by St. Kilda" (NZLC-018).
- `wikipedia:1962:360`: Wikipédia: "*Won on corners by Nelson" (NZLC-018).
- `wikipedia:1976:638`: a semifinal Blockhouse Bay 2-2 Christchurch United foi repetida (0-1) (NZLC-018).
- `unzs:1976:77:1`: o jogo repetido da semifinal, depois do 2-2 (NZLC-018).
- `unzs:2023:45:5`: a Wikipédia e a RSSSF dão "w/o" a favor do West Auckland; o Ultimate NZ Soccer, 3-0 (NZLC-003).
- `unzs:1986:78:1`: descartado.
- `unzs:1987:79:1`: descartado.
- `unzs:1988:80:1`: descartado.
- `wikipedia:2014:676`: a Wikipédia dá "Nelson Suburbs", mas a lista de participantes da própria página dá o FC Nelson, e o Ultimate NZ Soccer e a RSSSF dão FC Nelson 0-3 Richmond Athletic (o FC Nelson e o Nelson Suburbs são dois clubes: correção de 23/12/2026).
- `wikipedia:1965:407`: o primeiro jogo (3-2 para o Nelson Suburbs) foi anulado e jogado de novo (4-2), como diz o Ultimate NZ Soccer ("replayed after Nelson won first game 3-2").
- `rsssf:nz66:554`: "Technical OB 2-0 University" na eliminatória de Otago é o King Edward Tech. OB (Dunedin Technical) contra o Otago University, como no Ultimate NZ Soccer.
- `rsssf:nz77:90`: a RSSSF dá "Takapuna"; o Ultimate NZ Soccer dá Tauranga City 1-5 Rotorua City, na eliminatória do Norte.
- `rsssf:nz79:121`: "Ellerslie disqualified": passou o Cornwall (que joga a 3ª fase no Ultimate NZ Soccer, que não tem este jogo).
- `rsssf:nz79:136`: "Petone disqualified": passou o Seatoun (3ª fase no Ultimate NZ Soccer, que não tem este jogo).
- `rsssf:nz79:176`: "City disqualified": passou o Porirua United (4ª fase no Ultimate NZ Soccer, que não tem este jogo).
- `rsssf:nz79:181`: "Halswell disqualified": passou o Christchurch Technical (4ª fase no Ultimate NZ Soccer, que não tem este jogo).
- `wikipedia:1979:63`: descartado.
- `wikipedia:1979:183`: descartado.
- `rsssf:nz79:216`: a RSSSF dá "Manurewa"; o Ultimate NZ Soccer dá Wellington Diamond United 4-3 Manawatu United (o Manurewa joga outro jogo na mesma fase).
- `rsssf:nz82:163`: o "Northern" da eliminatória Central é o North Wellington do Ultimate NZ Soccer (North Wellington 1-0 Island Bay United).
- `rsssf:nz82:191`: "Result reversed after NZFA upheld Stop Out protests": passou o Stop Out (5ª fase no Ultimate NZ Soccer, que não tem este jogo).
- `wikipedia:1982:400`: descartado.
- `rsssf:nz83:152`: o "Wellington WMC" da eliminatória do Sul é o Woolston WMC (Ultimate NZ Soccer: New Brighton 2-3 Woolston WMC).
- `rsssf:nz84:135`: "Technical disqualified for playing an ineligible player": passou o Green Island (3ª fase no Ultimate NZ Soccer, que não tem este jogo).
- `rsssf:nz85:142`: "Island Bay disqualified for playing an ineligible player": passou o Tawa (3ª fase no Ultimate NZ Soccer, que não tem este jogo).
- `wikipedia:1991:99`: a Wikipédia dá "Dunedin City"; o Ultimate NZ Soccer dá Roslyn-Wakari 1-0 Halswell United.
- `wikipedia:1991:439`: a Wikipédia dá "Dunedin City"; o Ultimate NZ Soccer dá Roslyn-Wakari 0-2 Green Island.
- `wikipedia:1991:291`: a Wikipédia dá o St Patrick's College; o Ultimate NZ Soccer, que tem os dois clubes em 1991, dá o St Patrick's Athletic.
- `wikipedia:1995:280`: W.O. sem o vencedor na página: o Otahuhu United jogou a 4ª fase.
- `rsssf:nz77:66`: descartado.
- `rsssf:nz80:125`: a RSSSF dá 7-6, a soma do 2-2 com os pênaltis (5-4, como no Ultimate NZ Soccer).
- `wikipedia:1988:336`: descartado.
- `rsssf:nz99:558`: descartado.
- `unzs:2014:47:1`: a nota grudou no nome ("Hamilton Wanderers Mangere won tie 5-4 on pens after 3-3 draw, but fielded ineligible player") e o placar é o dado (0-3*); a RSSSF dá o mesmo (3-3, 5-4, Mangere desclassificado).
- `rsssf:nz2014:267`: o mesmo jogo do Ultimate NZ Soccer.
- `wikipedia:2017:115`: a Wikipédia dá o Uni-Mount Bohemian Celtic; o Ultimate NZ Soccer dá Warkworth 2-0 Bohemian Celtic, e o Uni-Mount Bohemian joga a 2ª e a 3ª fase.
- `unzs:2026:80:1`: descartado.
- `unzs:2013:12:1`: o Ultimate NZ Soccer marca só a desclassificação do University of Canterbury, mas o FC Twenty 11 também não joga a fase seguinte; a RSSSF: "both sides used unregistered players and were disqualified".
- `rsssf:nz2023:269`: a RSSSF dá "Bohemian Celtic"; o Ultimate NZ Soccer dá Otumoetai 4-2 Uni-Mount Bohemian (o Bohemian Celtic perdeu de 0-9 para o Tauranga City na mesma fase).
- `rsssf:nz2023:334`: o "Western" da RSSSF é o FC Western (Ultimate NZ Soccer: Petone 3-0 FC Western).
- `wikipedia:2026:311`: o "Rangers" da Wikipédia é o Blenheim Rangers (Ultimate NZ Soccer: Golden Bay 0-5 Blenheim Rangers).
- `wikipedia:2026:960`: o "Rangers" da Wikipédia é o Blenheim Rangers (o mesmo de Golden Bay 0-5 Blenheim Rangers).
- 1949: Petone 7-1 Wellington Marist (fase regional) acrescentado: eliminatória de Wellington que a Wikipédia não tem, pela RSSSF (sem data).
- 1949: Petone 1-1 Waterside (fase regional) acrescentado: o segundo 1-1 entre Petone e Waterside ("1-1, 1-1 [1-0 on corners]"), que a Wikipédia não tem, pela RSSSF (sem data).
- 1961: Western AFC 4-1 Christchurch City AFC (fase regional) acrescentado: semifinal da eliminatória de Canterbury que a Wikipédia não tem, pela RSSSF (sem data; a final dela, Western x Nomads, só com o vencedor).
- 1961: Nomads United 5-2 Shamrock (Christchurch) (fase regional) acrescentado: semifinal da eliminatória de Canterbury que a Wikipédia não tem, pela RSSSF (sem data).
- 1952: Western AFC 6-2 Roslyn-Wakari (semifinal) acrescentado: a final da ilha Sul, que a Wikipédia não tem (ela só traz o caminho do North Shore), pelo Ultimate NZ Soccer (sem data nem local); a RSSSF dá o Roslyn-Wakari como o representante de Otago.

## Divergências entre as fontes que ficam

Parte 1: na final da ilha (a semifinal), quando a Wikipédia e o Ultimate NZ Soccer divergem e a RSSSF não tem o jogo, fica o da Wikipédia, que tem data e estádio e cita os jornais da época.

- **1923:** final da ilha Norte: Wellington YMCA 2-0 Huntly pela Wikipédia; 4-1 contra o Huntly Thistle pelo Ultimate NZ Soccer (a RSSSF só diz que o YMCA venceu); final da ilha Sul: Seacliff 7-0 Oamaru Rangers pela Wikipédia, "bye" do Seacliff pelo Ultimate NZ Soccer e pela RSSSF ("Seacliff played no matches before the final").
- **1925:** final da ilha Sul: Seacliff 2-0 Nomads pela Wikipédia; 2-1 pelo Ultimate NZ Soccer.
- **1930:** final da ilha Sul: Western 2-0 Port Chalmers pela Wikipédia; 2-1 pelo Ultimate NZ Soccer.
- **1931:** final da ilha Norte: Tramurewa 2-0 Petone pela Wikipédia; 2-1 pelo Ultimate NZ Soccer.
- **1934:** final da ilha Sul: Christchurch Thistle 3-0 Dobson pela Wikipédia; 1-0 contra o Northern pelo Ultimate NZ Soccer (a RSSSF dá o Northern como representante de Otago, sem o jogo).
- **1935:** final da ilha Sul: 0-0 e, no jogo repetido, Western 2-1 Millerton All Blacks pela Wikipédia; 8-1 no jogo repetido pelo Ultimate NZ Soccer.
- **1936:** final da ilha Sul: Western 2-1 Millerton All Blacks pela Wikipédia; W.O. do Maori Hill (2-0) pelo Ultimate NZ Soccer (a RSSSF dá o Maori Hill como representante de Otago, sem o jogo).
- **1964:** final da ilha Sul: Dunedin Technical 4-1 Nelson Rangers pela Wikipédia; o Ultimate NZ Soccer põe o Christchurch Technical, mas a final dele mesmo e a RSSSF dão o Dunedin Technical ("Tech Old Boys (Dunedin)") como finalista.

Partes 2 e 3 (1965-2026): cada jogo do Ultimate NZ Soccer foi casado com o da RSSSF e o da Wikipédia (mesmo par de clubes; o placar desempata o par que se repete). Placar diferente: vale o que duas fontes dão; sem isso, a RSSSF; sem a RSSSF, a Wikipédia. Os jogos em que isso aconteceu (a observação diz o placar de cada fonte):

- 1965, 4ª fase: Northern (Wellington) 5-1 Hungaria (placar 5-1 da RSSSF; o Ultimate NZ Soccer dá 5-0)
- 1966, 2ª fase: Miramar Rangers 4-0 Western Suburbs (placar 4-0 da RSSSF; o Ultimate NZ Soccer dá 3-0)
- 1968, 2ª fase: Wanganui East Athletic 3-0 Wanganui United (placar do Ultimate NZ Soccer, que tem o Wanganui East Athletic na fase seguinte; o placar 0-2 da Wikipédia dava o contrário)
- 1968, 3ª fase: Roslyn-Wakari 5-3 Northern AFC (placar 5-3 da Wikipédia; o Ultimate NZ Soccer dá 4-3)
- 1970, 1ª fase: Stratford 2-1 New Plymouth City (placar 2-1 da RSSSF; o Ultimate NZ Soccer dá 3-1)
- 1970, 4ª fase: Timaru City 4-0 Northern Hearts (placar 4-0 do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 4-1)
- 1973, 4ª fase: Eden 4-1 Takapuna (placar 4-1 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 1-4)
- 1981, 4ª fase: Takapuna 1-4 Ellerslie (placar 1-4 do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 0-1)
- 1986, 1ª fase: Tauranga City 4-0 Matamata (placar do Ultimate NZ Soccer, que tem o Tauranga City na fase seguinte; o placar 0-4 da RSSSF dava o contrário)
- 1989, 3ª fase: Waihopai 2-2 Roslyn-Wakari (placar 2-2 da Wikipédia; o Ultimate NZ Soccer dá 1-1)
- 1992, 3ª fase: Christchurch Rangers 5-2 Halswell United (placar 5-2 da Wikipédia; o Ultimate NZ Soccer dá 5-3)
- 1998, 3ª fase: Auckland University 7-1 Manurewa (placar 7-1 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 7-0)
- 1999, 2ª fase: Marist Palmerston North 1-3 Gisborne Thistle (placar 1-3 da RSSSF; o Ultimate NZ Soccer dá 1-2)
- 1999, 2ª fase: Waihopai 5-0 Green Island (placar 5-0 da RSSSF; o Ultimate NZ Soccer dá 5-4)
- 1999, 3ª fase: Eastern Suburbs 1-1 West Harbour (placar 1-1 do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 3-2)
- 1999, semifinal: Dunedin Technical 2-1 Napier City Rovers (placar 2-1 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 2-0)
- 1999, semifinal: Waitakere City 4-0 Takapuna (placar 4-0 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 3-1)
- 2001, 1ª fase: Pukekohe 1-1 Dispensary Bar (placar 1-1 da RSSSF; o Ultimate NZ Soccer dá 3-3)
- 2001, 1ª fase: Woodleigh Cosmos 3-2 Naenae (placar 3-2 da RSSSF; o Ultimate NZ Soccer dá 3-1)
- 2001, 3ª fase: Greerton Rovers 0-5 Bay Olympic (placar 0-5 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 1-2)
- 2001, semifinal: Mount Wellington 2-0 Christchurch City (placar 2-0 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 3-0)
- 2002, 3ª fase: Halswell United 3-1 Christchurch United (placar 3-1 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 2-1)
- 2003, 4ª fase: Brooklyn Northern United 0-4 Lower Hutt City (placar 0-4 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 4-0)
- 2004, 2ª fase: Wellington Marist 0-6 Miramar Rangers (placar 0-6 da RSSSF; o Ultimate NZ Soccer dá 2-6)
- 2005, 3ª fase: Western Suburbs 0-2 Petone (placar 0-2 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 3-0)
- 2007, 2ª fase: Mount Albert Grammar 10-1 Waitemata (placar 10-1 da RSSSF; o Ultimate NZ Soccer dá 9-1)
- 2008, 3ª fase: NZ Celtic Supporters 2-0 North Shore United (placar do Ultimate NZ Soccer, que tem o NZ Celtic Supporters na fase seguinte; o placar 0-4 da RSSSF dava o contrário)
- 2012, 3ª fase: Papatoetoe 2-1 Lynn-Avon United (placar 2-1 da Wikipédia; o Ultimate NZ Soccer dá 3-1)
- 2013, 2ª fase: Hibiscus Coast 4-0 Bohemian Celtic (placar 4-0 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 3-0)
- 2013, 2ª fase: Old Blues 5-0 Hukanui Rototuna (placar 5-0 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 5-1)
- 2013, quartas de final: Melville United 3-2 Birkenhead United (placar 3-2 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 2-1)
- 2014, 2ª fase: Forrest Hill-Milford United 14-1 Papamoa (placar 14-1 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 12-1)
- 2014, 2ª fase: Invercargill Old Boys 1-0 Queens Park (Invercargill) (placar 1-0 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 3-0)
- 2014, 3ª fase: Mangere United 3-3 Hamilton Wanderers (placar 3-3 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 0-3)
- 2015, 4ª fase: Central United 1-0 Onehunga Sports (placar 1-0 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 2-0)
- 2016, 1ª fase: Colo Boys 0-8 Cambridge (placar 0-8 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 1-3)
- 2016, 1ª fase: West End United 9-0 Waihopai (placar 9-0 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 1-3)
- 2017, 2ª fase: Dunedin Technical 7-0 Melchester Rovers (placar 7-0 do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 6-0)
- 2018, 2ª fase: Mt Albert-Ponsonby 8-0 Royal Navy (Auckland) (placar 8-0 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 7-0)
- 2018, 3ª fase: Greenhithe 2-2 Hibiscus Coast (placar 2-2 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 3-3)
- 2018, 5ª fase: Birkenhead United 4-2 Western Springs (placar 4-2 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 4-3)
- 2019, 2ª fase: Wellington Marist 0-4 Wellington Olympic (placar 0-4 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 1-4)
- 2021, 2ª fase: Ferrymead Bays 3-1 Nomads United (placar 3-1 do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 2-1)
- 2022, 2ª fase: Queens Park (Invercargill) 7-0 Grant Braes (placar 7-0 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 8-0)
- 2022, 3ª fase: West Auckland 2-0 Bucklands Beach (placar 2-0 do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 1-0)
- 2023, 1ª fase: Bohemian Celtic 2-1 Otorohanga Wanderers (placar 2-1 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 3-1)
- 2023, 2ª fase: Kapiti Coast United 3-0 Lower Hutt City (placar 3-0 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 3-1)
- 2023, 4ª fase: Fencibles United 4-1 West Auckland (placar 4-1 da RSSSF e da Wikipédia; o Ultimate NZ Soccer dá 3-1)
- 2024, 3ª fase: Ferrymead Bays 2-1 University of Canterbury (placar 2-1 da Wikipédia; o Ultimate NZ Soccer dá 2-0)
- 2025, 2ª fase: Beachlands Maraetai 1-4 Hibiscus Coast (placar 1-4 da Wikipédia; o Ultimate NZ Soccer dá 0-4)
- 2025, 3ª fase: Marist Palmerston North 0-4 Waterside Karori (placar 0-4 da Wikipédia; o Ultimate NZ Soccer dá 0-2)
- 2026, 2ª fase: Ferrymead Bays 2-1 Western AFC (placar 2-1 da Wikipédia; o Ultimate NZ Soccer dá 3-0)
- 2026, 3ª fase: Tawa 1-4 Stop Out (placar 1-4 da Wikipédia; o Ultimate NZ Soccer dá 1-3)

Nomes da RSSSF e da Wikipédia que não casaram com nenhum jogo do Ultimate NZ Soccer (142; em geral seleções provinciais e outros torneios da página, patrocinadores e abreviações): esses jogos só ficam sem a segunda fonte.


## Edição a edição

| Ano | Jogos | Gols | Com autor | Fases | Campeão | Vice | Conferência |
|---|---|---|---|---|---|---|---|
| 1923 | 20 | 93 | 67 | Fase regional, Semifinal, Final | Seacliff | Wellington YMCA | divergência explicada |
| 1924 | 26 | 112 | 96 | Fase regional, Semifinal, Final | Auckland Harbour Board | Seacliff | final e semifinais iguais nas fontes |
| 1925 | 36 | 130 | 121 | Fase regional, Semifinal, Final | Wellington YMCA | Seacliff | divergência explicada |
| 1926 | 33 | 170 | 139 | Fase regional, Semifinal, Final | Sunnyside | North Shore United | final e semifinais iguais nas fontes |
| 1927 | 31 | 138 | 97 | Fase regional, Semifinal, Final | Ponsonby | Northern AFC | final e semifinais iguais nas fontes |
| 1928 | 25 | 85 | 80 | Fase regional, Semifinal, Final | Petone | Northern AFC | final e semifinais iguais nas fontes |
| 1929 | 23 | 99 | 80 | Fase regional, Quartas de final, Semifinal, Final | Tramways (Auckland) | Seacliff | final e semifinais iguais nas fontes |
| 1930 | 7 | 24 | 17 | Quartas de final, Semifinal, Final | Petone | Western AFC | divergência explicada |
| 1931 | 8 | 33 | 30 | Fase regional, Semifinal, Final | Manurewa | Nomads United | divergência explicada |
| 1932 | 12 | 63 | 49 | Fase regional, Semifinal, Final | Wellington Marist | Millerton All Blacks | final e semifinais iguais nas fontes |
| 1933 | 37 | 180 | 140 | Fase regional, Semifinal, Final | Ponsonby | Millerton All Blacks | final e semifinais iguais nas fontes |
| 1934 | 3 | 11 | 11 | Semifinal, Final | Auckland Thistle | Christchurch Thistle | divergência explicada |
| 1935 | 8 | 29 | 29 | Fase regional, Semifinal, Final | Western Suburbs | Western AFC | divergência explicada |
| 1936 | 7 | 34 | 34 | Fase regional, Semifinal, Final | Western AFC | Auckland Thistle | divergência explicada |
| 1938 | 8 | 41 | 38 | Fase regional, Semifinal, Final | Waterside | Mosgiel | final e semifinais iguais nas fontes |
| 1939 | 3 | 17 | 17 | Semifinal, Final | Waterside | Western AFC | final e semifinais iguais nas fontes |
| 1940 | 30 | 160 | 47 | Fase regional, Quartas de final, Semifinal, Final | Waterside | Mosgiel | final e semifinais iguais nas fontes |
| 1945 | 8 | 48 | 7 | Quartas de final, Semifinal, Final | Western AFC | Wellington Marist | final e semifinais iguais nas fontes |
| 1946 | 7 | 39 | 3 | Quartas de final, Semifinal, Final | Wellington Marist | Christchurch Technical | final e semifinais iguais nas fontes |
| 1947 | 5 | 28 | 28 | Quartas de final, Semifinal, Final | Waterside | Christchurch Technical | final e semifinais iguais nas fontes |
| 1948 | 4 | 16 | 16 | Fase regional, Semifinal, Final | Christchurch Technical | Waterside | final e semifinais iguais nas fontes |
| 1949 | 20 | 109 | 62 | Fase regional, Quartas de final, Semifinal, Final | Petone | Northern AFC | final e semifinais iguais nas fontes |
| 1950 | 7 | 35 | 22 | Quartas de final, Semifinal, Final | Eden | Christchurch Technical | final e semifinais iguais nas fontes |
| 1951 | 7 | 49 | 6 | Quartas de final, Semifinal, Final | Eastern Suburbs | Northern AFC | final e semifinais iguais nas fontes |
| 1952 | 8 | 37 | 2 | Fase regional, Quartas de final, Semifinal, Final | North Shore United |  | final e semifinais iguais nas fontes |
| 1953 | 7 | 35 | 7 | Quartas de final, Semifinal, Final | Eastern Suburbs | Northern AFC | final e semifinais iguais nas fontes |
| 1954 | 7 | 30 | 10 | Quartas de final, Semifinal, Final | Onehunga | Western AFC | final e semifinais iguais nas fontes |
| 1955 | 7 | 32 | 13 | Quartas de final, Semifinal, Final | Western AFC | Eastern Suburbs | final e semifinais iguais nas fontes |
| 1956 | 9 | 48 | 10 | Fase regional, Quartas de final, Semifinal, Final | Stop Out | Shamrock (Christchurch) | final e semifinais iguais nas fontes |
| 1957 | 7 | 33 | 18 | Quartas de final, Semifinal, Final | Seatoun | Christchurch Technical | final e semifinais iguais nas fontes |
| 1958 | 8 | 60 | 15 | Fase regional, Quartas de final, Semifinal, Final | Seatoun | Christchurch City AFC | final e semifinais iguais nas fontes |
| 1959 | 7 | 30 | 30 | Quartas de final, Semifinal, Final | Northern AFC | North Shore United | final e semifinais iguais nas fontes |
| 1960 | 7 | 46 | 37 | Quartas de final, Semifinal, Final | North Shore United | Christchurch Technical | final e semifinais iguais nas fontes |
| 1961 | 36 | 178 | 62 | Fase regional, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Northern AFC | North Shore United | final e semifinais iguais nas fontes |
| 1962 | 24 | 110 | 66 | 2ª fase, 3ª fase, Oitavas de final, Quartas de final, Semifinal, Final | Hamilton Technical Old Boys | Northern AFC | final e semifinais iguais nas fontes |
| 1963 | 22 | 127 | 40 | 1ª fase, 2ª fase, Fase de 32, Oitavas de final, Quartas de final, Semifinal, Final | North Shore United | Nomads United | final e semifinais iguais nas fontes |
| 1964 | 53 | 299 | 217 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Roskill | Dunedin Technical | divergência explicada |
| 1965 | 105 | 588 | 5 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Eastern Suburbs | St Kilda | final e semifinais iguais nas fontes |
| 1966 | 92 | 432 | 1 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Miramar Rangers | Western AFC | final e semifinais iguais nas fontes |
| 1967 | 94 | 454 | 3 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | North Shore United | Christchurch City AFC | final e semifinais iguais nas fontes |
| 1968 | 91 | 415 | 2 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Eastern Suburbs | Christchurch Technical | final e semifinais iguais nas fontes |
| 1969 | 88 | 382 | 2 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Eastern Suburbs | New Brighton | final e semifinais iguais nas fontes |
| 1970 | 105 | 463 | 9 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, 6ª fase, Quartas de final, Semifinal, Final | Blockhouse Bay | Western Suburbs | final e semifinais iguais nas fontes |
| 1971 | 96 | 388 | 5 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Oitavas de final, Quartas de final, Semifinal, Final | Western Suburbs | Wellington City | final e semifinais iguais nas fontes |
| 1972 | 98 | 389 | 13 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Mount Wellington | final e semifinais iguais nas fontes |
| 1973 | 102 | 427 | 3 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | North Shore United | final e semifinais iguais nas fontes |
| 1974 | 115 | 457 | 2 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Wellington United | final e semifinais iguais nas fontes |
| 1975 | 122 | 534 | 6 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Blockhouse Bay | final e semifinais iguais nas fontes |
| 1976 | 146 | 636 | 4 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Eastern Suburbs | final e semifinais iguais nas fontes |
| 1977 | 141 | 596 | 1 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Nelson United | Mount Wellington | final e semifinais iguais nas fontes |
| 1978 | 144 | 602 | 1 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Manurewa | Nelson United | final e semifinais iguais nas fontes |
| 1979 | 130 | 512 | 3 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | North Shore United | Mount Wellington | final e semifinais iguais nas fontes |
| 1980 | 136 | 547 | 2 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Dunedin City | final e semifinais iguais nas fontes |
| 1981 | 123 | 487 | 4 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Dunedin City | Mount Wellington | final e semifinais iguais nas fontes |
| 1982 | 124 | 497 | 1 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Miramar Rangers | final e semifinais iguais nas fontes |
| 1983 | 139 | 513 | 6 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Gisborne City | final e semifinais iguais nas fontes |
| 1984 | 127 | 469 | 3 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Manurewa | Gisborne City | final e semifinais iguais nas fontes |
| 1985 | 140 | 557 | 4 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Napier City Rovers | North Shore United | final e semifinais iguais nas fontes |
| 1986 | 143 | 586 | 6 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | North Shore United | Mount Maunganui | final e semifinais iguais nas fontes |
| 1987 | 141 | 520 | 10 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Gisborne City | Christchurch United | final e semifinais iguais nas fontes |
| 1988 | 147 | 577 | 6 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Waikato United | Christchurch United | final e semifinais iguais nas fontes |
| 1989 | 152 | 646 | 8 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Rotorua City | final e semifinais iguais nas fontes |
| 1990 | 146 | 572 | 6 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Christchurch United | final e semifinais iguais nas fontes |
| 1991 | 170 | 674 | 3 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Wellington United | final e semifinais iguais nas fontes |
| 1992 | 141 | 602 | 10 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Miramar Rangers | Waikato United | final e semifinais iguais nas fontes |
| 1993 | 152 | 603 | 0 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Napier City Rovers | Christchurch Rangers | final e semifinais iguais nas fontes |
| 1994 | 141 | 572 | 1 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Waitakere City | Wellington Olympic | final e semifinais iguais nas fontes |
| 1995 | 140 | 642 | 0 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Waitakere City | North Shore United | final e semifinais iguais nas fontes |
| 1996 | 126 | 584 | 4 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Waitakere City | Mount Wellington | final e semifinais iguais nas fontes |
| 1997 | 133 | 628 | 19 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Central United | Napier City Rovers | final e semifinais iguais nas fontes |
| 1998 | 129 | 583 | 5 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Central United | Dunedin Technical | final e semifinais iguais nas fontes |
| 1999 | 131 | 688 | 11 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Dunedin Technical | Waitakere City | final e semifinais iguais nas fontes |
| 2000 | 127 | 571 | 59 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Napier City Rovers | Central United | final e semifinais iguais nas fontes |
| 2001 | 135 | 574 | 54 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Central United | final e semifinais iguais nas fontes |
| 2002 | 135 | 528 | 20 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Napier City Rovers | Tauranga City | final e semifinais iguais nas fontes |
| 2003 | 130 | 513 | 50 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Melville United | final e semifinais iguais nas fontes |
| 2004 | 132 | 594 | 54 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Miramar Rangers | Waitakere City | final e semifinais iguais nas fontes |
| 2005 | 128 | 569 | 56 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Central United | Marist Palmerston North | final e semifinais iguais nas fontes |
| 2006 | 136 | 590 | 0 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Western Suburbs | Eastern Suburbs | final e semifinais iguais nas fontes |
| 2007 | 122 | 526 | 0 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Central United | Western Suburbs | final e semifinais iguais nas fontes |
| 2008 | 131 | 585 | 60 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | East Coast Bays | Dunedin Technical | final e semifinais iguais nas fontes |
| 2009 | 129 | 565 | 16 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Wellington Olympic | Three Kings United | final e semifinais iguais nas fontes |
| 2010 | 132 | 614 | 72 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Miramar Rangers | Bay Olympic | final e semifinais iguais nas fontes |
| 2011 | 119 | 530 | 63 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Wairarapa United | Napier City Rovers | final e semifinais iguais nas fontes |
| 2012 | 123 | 533 | 92 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Central United | Lower Hutt City | final e semifinais iguais nas fontes |
| 2013 | 130 | 607 | 17 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Cashmere Technical | Waitakere City | final e semifinais iguais nas fontes |
| 2014 | 125 | 570 | 42 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Cashmere Technical | Central United | final e semifinais iguais nas fontes |
| 2015 | 124 | 592 | 0 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Eastern Suburbs | Napier City Rovers | final e semifinais iguais nas fontes |
| 2016 | 131 | 614 | 5 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Birkenhead United | Waitakere City | final e semifinais iguais nas fontes |
| 2017 | 126 | 611 | 404 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Onehunga Sports | Central United | final e semifinais iguais nas fontes |
| 2018 | 136 | 639 | 150 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Birkenhead United | Western Suburbs | final e semifinais iguais nas fontes |
| 2019 | 132 | 687 | 133 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Napier City Rovers | Melville United | final e semifinais iguais nas fontes |
| 2021 | 125 | 567 | 546 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Cashmere Technical | Miramar Rangers | final e semifinais iguais nas fontes |
| 2022 | 128 | 602 | 539 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Auckland City | Eastern Suburbs | final e semifinais iguais nas fontes |
| 2023 | 129 | 619 | 529 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Melville United | final e semifinais iguais nas fontes |
| 2024 | 127 | 614 | 27 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Wellington Olympic | Auckland City | final e semifinais iguais nas fontes |
| 2025 | 121 | 533 | 8 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Wellington Olympic | Auckland United | final e semifinais iguais nas fontes |
| 2026 | 120 | 530 | 6 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Fencibles United | Cashmere Technical | final e semifinais iguais nas fontes |

## O que não deu para coletar

- 1923-1964: as eliminatórias regionais quase todas (só as que a Wikipédia traz; em vários anos, nenhuma, ou só o caminho de um finalista, como em 1952).
- 1965-2026: a data, o estádio e os autores só nos jogos que a Wikipédia tem (antes de 2009, quase nunca a data; de 2013 em diante, quase todos os jogos); a cidade e a região dos clubes automáticos (os que não estão na nzl-1 nem na parte 1).
- Jogos sem placar na Wikipédia ("? – ?", adiados) ficam de fora.
- Minuto dos gols (só os autores), cartões e, na maioria dos jogos antes das finais, o público.
