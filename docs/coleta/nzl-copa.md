# Coleta: Chatham Cup (`nzl-copa`)

Gerado por `python coleta/nzl-copa/importar.py`. Pacote em `data/coleta/nzl-copa/pacote/`.

## Resumo

- Partes 1 e 2: 70 edições (1923 a 1997, sem 1937, 1941, 1942, 1943, 1944); 4776 jogos, 20445 gols, 1915 com autor.
  - parte 1 (1923-1964): 37 edições, 577 jogos, 2808 gols, 1763 com autor;
  - parte 2 (1965-1997): 33 edições, 4199 jogos, 17637 gols, 152 com autor;
- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/nzl-copa/edicoes.py`): de 1923 a 2026, todas as fases que as fontes têm, em três partes (1923-1964, 1965-1997, 1998-2026); 1952 sem campeão (D-31); escanteios e cara ou coroa = empate com quem passou na observação; jogos repetidos separados.
- Clubes: o critério da nzl-1 (troca de nome = um clube; fusão = outro); os que estão na nzl-1 com o nome de lá; o link da Wikipédia não decide (docstring de `coleta/nzl-copa/clubes_copa.py`).

## Fontes

- **Wikipédia em inglês** (`data/coleta/nzl-copa/wikipedia/`, `baixar_wikipedia.py`): um artigo por edição; os jogos em {{football box}} (data, estádio, cidade, autores), tirados dos jornais da época (Papers Past).
- **Ultimate NZ Soccer** (`data/coleta/nzl-copa/unzs/`, `baixar_unzs.py`): todas as finais (com os autores e a província) e as finais das ilhas Norte e Sul; o campeão e o vice. Tem também todas as fases de 1965 em diante.
- **RSSSF** (`data/coleta/nzl-copa/rsssf/`, `baixar_rsssf.py`): a lista de finais (2ª fonte do campeão) e a final de cada ano, com escalações, árbitro e público.

## Correções e decisões

- `wikipedia:1925:491`: "RSA won by default": W.O. a favor do Palmerston North RSA.
- `wikipedia:1925:571`: "RSA won by default": W.O. a favor do Palmerston North RSA.
- `wikipedia:1928:384`: "Thistle withdrawn by N.Z.F.A", "Ponsonby win by default": W.O. a favor do Ponsonby (o Auckland Thistle foi tirado da copa pela federação).
- `wikipedia:1929:237`: W.O. sem o vencedor na página: o Gisborne Thistle jogou as quartas de final.
- `wikipedia:1933:131`: "Match result void after protest by Swifts": resultado anulado depois do protesto do Swifts (o jogo foi jogado de novo); não conta.
- `wikipedia:1949:148`: a RSSSF dá dois empates em 1-1 entre Petone e Waterside na eliminatória de Wellington e o Petone passando nos escanteios (1-0) no segundo; a Wikipédia só tem um dos jogos.
- `wikipedia:1952:75`: a página põe todos os jogos em "Results", sem a fase; o Mangakino (Bay of Plenty) contra o North Shore (Auckland) uma semana antes da final da ilha Norte é o jogo entre as zonas (quartas de final); a página dá o Mangakino como representante da federação da Bay of Plenty.
- `wikipedia:1963:384`: a Wikipédia dá 4-1, mas lista só 3 autores do North Shore; o Ultimate NZ Soccer e a RSSSF dão 3-1.
- `unzs:1986:78:1`: descartado.
- `unzs:1987:79:1`: descartado.
- `unzs:1988:80:1`: descartado.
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

Parte 2 (1965-1997): cada jogo do Ultimate NZ Soccer foi casado com o da RSSSF e o da Wikipédia (mesmo par de clubes; o placar desempata o par que se repete). Placar diferente: vale o que duas fontes dão; sem isso, a RSSSF; sem a RSSSF, a Wikipédia. Os jogos em que isso aconteceu (a observação diz o placar de cada fonte):

- 1965, 2ª fase: Waterside 2-0 Wellington Marist (placar do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 0-2)
- 1965, 4ª fase: Northern (Wellington) 5-1 Hungaria (placar da RSSSF; o Ultimate NZ Soccer dá 5-0)
- 1966, 2ª fase: Miramar Rangers 4-0 Western Suburbs (placar da RSSSF; o Ultimate NZ Soccer dá 3-0)
- 1968, 2ª fase: Wanganui East Athletic 3-0 Wanganui United (placar do Ultimate NZ Soccer, que tem o Wanganui East Athletic na fase seguinte; o placar da Wikipédia dava o contrário)
- 1968, 3ª fase: Roslyn-Wakari 5-3 Northern AFC (placar da Wikipédia; o Ultimate NZ Soccer dá 4-3)
- 1970, 1ª fase: Stratford 2-1 New Plymouth City (placar da RSSSF; o Ultimate NZ Soccer dá 3-1)
- 1970, 4ª fase: Timaru City 4-0 Northern Hearts (placar do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 4-1)
- 1973, 4ª fase: Eden 4-1 Takapuna (placar do Ultimate NZ Soccer e da RSSSF; a Wikipédia dá 1-4)
- 1980, 3ª fase: Ngaruawahia Affco United 0-0 Rotorua City (placar do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 4-2)
- 1981, 4ª fase: Takapuna 1-4 Ellerslie (placar do Ultimate NZ Soccer e da Wikipédia; a RSSSF dá 0-1)
- 1986, 1ª fase: Tauranga City 4-0 Matamata (placar do Ultimate NZ Soccer, que tem o Tauranga City na fase seguinte; o placar da RSSSF dava o contrário)
- 1989, 3ª fase: Waihopai 2-2 Roslyn-Wakari (placar da Wikipédia; o Ultimate NZ Soccer dá 1-1)
- 1992, 3ª fase: Christchurch Rangers 5-2 Halswell United (placar da Wikipédia; o Ultimate NZ Soccer dá 5-3)

Nomes da RSSSF e da Wikipédia que não casaram com nenhum jogo do Ultimate NZ Soccer (54; em geral seleções provinciais e outros torneios da página, patrocinadores e abreviações): esses jogos só ficam sem a segunda fonte.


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
| 1931 | 8 | 33 | 30 | Fase regional, Semifinal, Final | Tramurewa | Nomads United | divergência explicada |
| 1932 | 12 | 63 | 49 | Fase regional, Semifinal, Final | Wellington Marist | Millerton All Blacks | final e semifinais iguais nas fontes |
| 1933 | 37 | 180 | 140 | Fase regional, Semifinal, Final | Ponsonby | Millerton All Blacks | final e semifinais iguais nas fontes |
| 1934 | 3 | 11 | 11 | Semifinal, Final | Auckland Thistle | Christchurch Thistle | divergência explicada |
| 1935 | 8 | 29 | 29 | Fase regional, Semifinal, Final | Hospital | Western AFC | divergência explicada |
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
| 1952 | 8 | 37 | 2 | Fase regional, Quartas de final, Semifinal, Final | (sem campeão) |  | final e semifinais iguais nas fontes |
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
| 1965 | 111 | 622 | 5 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Eastern Suburbs | St Kilda | final e semifinais iguais nas fontes |
| 1966 | 93 | 437 | 1 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Miramar Rangers | Western AFC | final e semifinais iguais nas fontes |
| 1967 | 95 | 459 | 3 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | North Shore United | Christchurch City AFC | final e semifinais iguais nas fontes |
| 1968 | 91 | 415 | 2 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Eastern Suburbs | Christchurch Technical | final e semifinais iguais nas fontes |
| 1969 | 88 | 384 | 2 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Eastern Suburbs | New Brighton | final e semifinais iguais nas fontes |
| 1970 | 105 | 471 | 9 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, 6ª fase, Quartas de final, Semifinal, Final | Blockhouse Bay | Western Suburbs | final e semifinais iguais nas fontes |
| 1971 | 96 | 392 | 5 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Oitavas de final, Quartas de final, Semifinal, Final | Western Suburbs | Wellington City | final e semifinais iguais nas fontes |
| 1972 | 98 | 389 | 13 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Mount Wellington | final e semifinais iguais nas fontes |
| 1973 | 102 | 427 | 3 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | North Shore United | final e semifinais iguais nas fontes |
| 1974 | 115 | 457 | 2 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Wellington United | final e semifinais iguais nas fontes |
| 1975 | 122 | 534 | 6 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Blockhouse Bay | final e semifinais iguais nas fontes |
| 1976 | 146 | 638 | 4 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Christchurch United | Eastern Suburbs | final e semifinais iguais nas fontes |
| 1977 | 141 | 598 | 1 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Nelson United | Mount Wellington | final e semifinais iguais nas fontes |
| 1978 | 144 | 604 | 1 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Manurewa | Nelson United | final e semifinais iguais nas fontes |
| 1979 | 130 | 514 | 3 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | North Shore United | Mount Wellington | final e semifinais iguais nas fontes |
| 1980 | 136 | 551 | 2 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Dunedin City | final e semifinais iguais nas fontes |
| 1981 | 123 | 487 | 4 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Dunedin City | Mount Wellington | final e semifinais iguais nas fontes |
| 1982 | 125 | 500 | 1 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Miramar Rangers | final e semifinais iguais nas fontes |
| 1983 | 139 | 513 | 6 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Mount Wellington | Gisborne City | final e semifinais iguais nas fontes |
| 1984 | 127 | 469 | 3 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Manurewa | Gisborne City | final e semifinais iguais nas fontes |
| 1985 | 140 | 559 | 4 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Napier City Rovers | North Shore United | final e semifinais iguais nas fontes |
| 1986 | 143 | 586 | 5 | 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | North Shore United | Mount Maunganui | final e semifinais iguais nas fontes |
| 1987 | 141 | 531 | 10 | Fase preliminar, 1ª fase, 2ª fase, 3ª fase, 4ª fase, 5ª fase, Quartas de final, Semifinal, Final | Gisborne City | Christchurch United | final e semifinais iguais nas fontes |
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

## O que não deu para coletar

- 1923-1964: as eliminatórias regionais quase todas (só as que a Wikipédia traz; em vários anos, nenhuma, ou só o caminho de um finalista, como em 1952). 1998-2026: a parte 3.
- 1965-1997: a data, o estádio e os autores só nos jogos que a Wikipédia tem (em geral da 3ª fase em diante); a cidade e a região dos clubes automáticos (os que não estão na nzl-1 nem na parte 1).
- Jogos sem placar na Wikipédia ("? – ?", adiados) ficam de fora.
- Minuto dos gols (só os autores), cartões e, na maioria dos jogos antes das finais, o público.
