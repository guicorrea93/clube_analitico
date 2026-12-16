# Coleta: Chatham Cup (`nzl-copa`)

Gerado por `python coleta/nzl-copa/importar.py`. Pacote em `data/coleta/nzl-copa/pacote/`.

## Resumo

- Parte 1: 37 edições (1923 a 1964, sem 1937, 1941, 1942, 1943, 1944); 577 jogos, 2808 gols, 1763 com autor.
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
- 1949: Petone 7-1 Wellington Marist (fase regional) acrescentado: eliminatória de Wellington que a Wikipédia não tem, pela RSSSF (sem data).
- 1949: Petone 1-1 Waterside (fase regional) acrescentado: o segundo 1-1 entre Petone e Waterside ("1-1, 1-1 [1-0 on corners]"), que a Wikipédia não tem, pela RSSSF (sem data).
- 1961: Western AFC 4-1 Christchurch City AFC (fase regional) acrescentado: semifinal da eliminatória de Canterbury que a Wikipédia não tem, pela RSSSF (sem data; a final dela, Western x Nomads, só com o vencedor).
- 1961: Nomads United 5-2 Shamrock (Christchurch) (fase regional) acrescentado: semifinal da eliminatória de Canterbury que a Wikipédia não tem, pela RSSSF (sem data).
- 1952: Western AFC 6-2 Roslyn-Wakari (semifinal) acrescentado: a final da ilha Sul, que a Wikipédia não tem (ela só traz o caminho do North Shore), pelo Ultimate NZ Soccer (sem data nem local); a RSSSF dá o Roslyn-Wakari como o representante de Otago.

## Divergências entre as fontes que ficam

Na final da ilha (a semifinal), quando a Wikipédia e o Ultimate NZ Soccer divergem e a RSSSF não tem o jogo, fica o da Wikipédia, que tem data e estádio e cita os jornais da época.

- **1923:** final da ilha Norte: Wellington YMCA 2-0 Huntly pela Wikipédia; 4-1 contra o Huntly Thistle pelo Ultimate NZ Soccer (a RSSSF só diz que o YMCA venceu); final da ilha Sul: Seacliff 7-0 Oamaru Rangers pela Wikipédia, "bye" do Seacliff pelo Ultimate NZ Soccer e pela RSSSF ("Seacliff played no matches before the final").
- **1925:** final da ilha Sul: Seacliff 2-0 Nomads pela Wikipédia; 2-1 pelo Ultimate NZ Soccer.
- **1930:** final da ilha Sul: Western 2-0 Port Chalmers pela Wikipédia; 2-1 pelo Ultimate NZ Soccer.
- **1931:** final da ilha Norte: Tramurewa 2-0 Petone pela Wikipédia; 2-1 pelo Ultimate NZ Soccer.
- **1934:** final da ilha Sul: Christchurch Thistle 3-0 Dobson pela Wikipédia; 1-0 contra o Northern pelo Ultimate NZ Soccer (a RSSSF dá o Northern como representante de Otago, sem o jogo).
- **1935:** final da ilha Sul: 0-0 e, no jogo repetido, Western 2-1 Millerton All Blacks pela Wikipédia; 8-1 no jogo repetido pelo Ultimate NZ Soccer.
- **1936:** final da ilha Sul: Western 2-1 Millerton All Blacks pela Wikipédia; W.O. do Maori Hill (2-0) pelo Ultimate NZ Soccer (a RSSSF dá o Maori Hill como representante de Otago, sem o jogo).
- **1964:** final da ilha Sul: Dunedin Technical 4-1 Nelson Rangers pela Wikipédia; o Ultimate NZ Soccer põe o Christchurch Technical, mas a final dele mesmo e a RSSSF dão o Dunedin Technical ("Tech Old Boys (Dunedin)") como finalista.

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

## O que não deu para coletar

- As eliminatórias regionais quase todas (só as que a Wikipédia traz; em vários anos, nenhuma, ou só o caminho de um finalista, como em 1952); os jogos de 1965 em diante entram nas partes 2 e 3.
- Jogos sem placar na Wikipédia ("? – ?", adiados) ficam de fora.
- Minuto dos gols (só os autores), cartões e, na maioria dos jogos antes das finais, o público.
