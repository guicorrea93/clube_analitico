# Chatham Cup (`nzl-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/nzl-copa/pacote/`, do código `coleta/nzl-copa/` e do relatório `docs/coleta/nzl-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 37, de 1923 a 1964; 0 sem jogos.
- **Jogos:** 577 (564 com placar); **gols:** 2808; **gols com autor:** 1763 (63%); **cartões:** 0.
- **Clubes:** 173; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 36 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Copa nacional da Nova Zelândia, desde 1923 (sem 1937, 1941-1944 e 2020). Por enquanto, de 1923 a 1964: os jogos que a Wikipédia traz (eliminatórias regionais incompletas; das quartas, ou das finais das ilhas, em diante quase completos). 1952 sem campeão (taça dividida).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da Chatham Cup (nzl-copa), a copa nacional da Nova Zelândia, de 1923 a 2026. Escopo aprovado pelo Guilherme em
16/12/2026, depois de pesquisa a fundo:
- todas as edições, salvo as que não houve: 1937 (poucos inscritos), 1941-1944 (guerra) e 2020 (covid); a de 2021 teve a
  final em março de 2022 e fica como "2021";
- todas as fases que as fontes têm, das eliminatórias regionais à final;
- 1952: taça dividida entre North Shore United e Western: a edição fica sem campeão (D-31);
- jogo desempatado nos escanteios ou no cara ou coroa: empate, com quem passou na observação; os jogos repetidos e as finais
  de ida e volta (1986-1988) são jogos separados.
Coleta em três partes, cada uma com o seu commit: 1923-1964 (fonte principal: Wikipédia), 1965-1997 e 1998-2026 (fonte
principal: Ultimate NZ Soccer, com data, estádio e autores da RSSSF e da Wikipédia).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (8; motivo no relatório, na edição): 1923, 1925, 1930, 1931, 1934, 1935, 1936, 1964.
- **Edições sem tabela para conferir** (29): 1924, 1926, 1927, 1928, 1929, 1932, 1933, 1938, 1939, 1940, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 7 | 194 | 100% | 0% | 0% | 99% | 92% | 8% | 82% | 0.0 |
| 1930s | 9 | 93 | 100% | 0% | 0% | 100% | 92% | 6% | 84% | 0.0 |
| 1940s | 6 | 74 | 97% | 0% | 0% | 95% | 66% | 4% | 41% | 0.0 |
| 1950s | 10 | 74 | 99% | 0% | 0% | 97% | 62% | 4% | 34% | 0.0 |
| 1960s | 5 | 142 | 98% | 0% | 0% | 75% | 23% | 4% | 56% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1923: 19 clubes
- 1924: 25 clubes
- 1925: 35 clubes
- 1926: 32 clubes
- 1927: 31 clubes
- 1928: 25 clubes
- 1929: 27 clubes
- 1930 a 1931: 8 clubes
- 1932: 13 clubes
- 1933: 34 clubes
- 1934: 4 clubes
- 1935 a 1938: 8 clubes
- 1939: 4 clubes
- 1940: 28 clubes
- 1945 a 1946: 8 clubes
- 1947: 6 clubes
- 1948: 5 clubes
- 1949: 19 clubes
- 1950 a 1951: 8 clubes
- 1952: 9 clubes
- 1953 a 1955: 8 clubes
- 1956: 10 clubes
- 1957: 8 clubes
- 1958: 9 clubes
- 1959 a 1960: 8 clubes
- 1961: 37 clubes
- 1962: 25 clubes
- 1963: 24 clubes
- 1964: 57 clubes

**Pontos por vitória:**

- 1923 a 1964: 

**Nome oficial:**

- 1923 a 1964: Chatham Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1923 a 1964: mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1923: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1926: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1929: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1930: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1931: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1932: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1933: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1934: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1935: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1936: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1938: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1939: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1940: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1945: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1946: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1947: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1948: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1949: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1950: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1951: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1952: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1953: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1954: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1955: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1956: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1957: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1958: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1959: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1960: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1961: Fase regional (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1962: 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1963: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); Fase de 32 (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1964: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 36 edições

**Observações das edições:**

- 1923: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1924: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1925: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1926: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1927: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1928: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1929: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1930: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1931: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1932: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1933: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1934: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1935: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1936: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1938: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1939: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1940: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1945: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1946: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1947: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1948: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1949: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1950: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1951: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1952: taça dividida entre North Shore United e Western (1-1 depois da prorrogação, que contava gols e escanteios; empatado também nos escanteios): a edição fica sem campeão (D-31); jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1953: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1954: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1955: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1956: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1957: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1958: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1959: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1960: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1961: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1962: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1963: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1964: jogos das fases regionais incompletos (só os que a Wikipédia tem)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Waterside: 4
- Petone: 3
- Western AFC: 3
- Ponsonby: 2
- Wellington Marist: 2
- Eastern Suburbs: 2
- Seatoun: 2
- Northern AFC: 2
- North Shore United: 2
- Seacliff: 1
- Auckland Harbour Board: 1
- Wellington YMCA: 1
- Sunnyside: 1
- Tramways (Auckland): 1
- Tramurewa: 1
- Auckland Thistle: 1
- Hospital: 1
- Christchurch Technical: 1
- Eden: 1
- Onehunga: 1
- Stop Out: 1
- Hamilton Technical Old Boys: 1
- Mount Roskill: 1
- Sem campeão: 1952

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1923 | Seacliff | Wellington YMCA |
| 1924 | Auckland Harbour Board | Seacliff |
| 1925 | Wellington YMCA | Seacliff |
| 1926 | Sunnyside | North Shore United |
| 1927 | Ponsonby | Northern AFC |
| 1928 | Petone | Northern AFC |
| 1929 | Tramways (Auckland) | Seacliff |
| 1930 | Petone | Western AFC |
| 1931 | Tramurewa | Nomads United |
| 1932 | Wellington Marist | Millerton All Blacks |
| 1933 | Ponsonby | Millerton All Blacks |
| 1934 | Auckland Thistle | Christchurch Thistle |
| 1935 | Hospital | Western AFC |
| 1936 | Western AFC | Auckland Thistle |
| 1938 | Waterside | Mosgiel |
| 1939 | Waterside | Western AFC |
| 1940 | Waterside | Mosgiel |
| 1945 | Western AFC | Wellington Marist |
| 1946 | Wellington Marist | Christchurch Technical |
| 1947 | Waterside | Christchurch Technical |
| 1948 | Christchurch Technical | Waterside |
| 1949 | Petone | Northern AFC |
| 1950 | Eden | Christchurch Technical |
| 1951 | Eastern Suburbs | Northern AFC |
| 1952 | — | — |
| 1953 | Eastern Suburbs | Northern AFC |
| 1954 | Onehunga | Western AFC |
| 1955 | Western AFC | Eastern Suburbs |
| 1956 | Stop Out | Shamrock (Christchurch) |
| 1957 | Seatoun | Christchurch Technical |
| 1958 | Seatoun | Christchurch City AFC |
| 1959 | Northern AFC | North Shore United |
| 1960 | North Shore United | Christchurch Technical |
| 1961 | Northern AFC | North Shore United |
| 1962 | Hamilton Technical Old Boys | Northern AFC |
| 1963 | North Shore United | Nomads United |
| 1964 | Mount Roskill | Dunedin Technical |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nzl-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 8)

- **wikipedia:1925:491:** ({'especial': 'wo_v'}, '"RSA won by default": W.O. a favor do Palmerston North RSA')
- **wikipedia:1925:571:** ({'especial': 'wo_v'}, '"RSA won by default": W.O. a favor do Palmerston North RSA')
- **wikipedia:1928:384:** ({'especial': 'wo_v'}, '"Thistle withdrawn by N.Z.F.A", "Ponsonby win by default": W.O. a favor do Ponsonby (o Auckland Thistle foi tirado da copa pela federação)')
- **wikipedia:1929:237:** ({'especial': 'wo_m'}, 'W.O. sem o vencedor na página: o Gisborne Thistle jogou as quartas de final')
- **wikipedia:1933:131:** ({'especial': 'anulado', 'nota': ''}, '"Match result void after protest by Swifts": resultado anulado depois do protesto do Swifts (o jogo foi jogado de novo); não conta')
- **wikipedia:1949:148:** ({'grupo': 'Wellington', 'nota': 'jogo repetido (de novo 1-1)'}, 'a RSSSF dá dois empates em 1-1 entre Petone e Waterside na eliminatória de Wellington e o Petone passando nos escanteios (1-0) no segundo; a Wikipédia só tem um dos jogos')
- **wikipedia:1952:75:** ({'fase': 'Quartas de final', 'grupo': ''}, 'a página põe todos os jogos em "Results", sem a fase; o Mangakino (Bay of Plenty) contra o North Shore (Auckland) uma semana antes da final da ilha Norte é o jogo entre as zonas (quartas de final); a página dá o Mangakino como representante da federação da Bay of Plenty')
- **wikipedia:1963:384:** ({'gm': 3, 'nota': ''}, 'a Wikipédia dá 4-1, mas lista só 3 autores do North Shore; o Ultimate NZ Soccer e a RSSSF dão 3-1')

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 5)

- **1949:** Petone 7-1 Wellington Marist (Fase regional, ) 
- **1949:** Petone 1-1 Waterside (Fase regional, ) 
- **1961:** Western AFC 4-1 Christchurch City AFC (Fase regional, ) 
- **1961:** Nomads United 5-2 Shamrock (Christchurch) (Fase regional, ) 
- **1952:** Western AFC 6-2 Roslyn-Wakari (Semifinal, ) 

### Divergências entre fontes já explicadas (`EXPLICACOES`, 8)

- **1923:** final da ilha Norte: Wellington YMCA 2-0 Huntly pela Wikipédia; 4-1 contra o Huntly Thistle pelo Ultimate NZ Soccer (a RSSSF só diz que o YMCA venceu); final da ilha Sul: Seacliff 7-0 Oamaru Rangers pela Wikipédia, "bye" do Seacliff pelo Ultimate NZ Soccer e pela RSSSF ("Seacliff played no matches before the final")
- **1925:** final da ilha Sul: Seacliff 2-0 Nomads pela Wikipédia; 2-1 pelo Ultimate NZ Soccer
- **1930:** final da ilha Sul: Western 2-0 Port Chalmers pela Wikipédia; 2-1 pelo Ultimate NZ Soccer
- **1931:** final da ilha Norte: Tramurewa 2-0 Petone pela Wikipédia; 2-1 pelo Ultimate NZ Soccer
- **1934:** final da ilha Sul: Christchurch Thistle 3-0 Dobson pela Wikipédia; 1-0 contra o Northern pelo Ultimate NZ Soccer (a RSSSF dá o Northern como representante de Otago, sem o jogo)
- **1935:** final da ilha Sul: 0-0 e, no jogo repetido, Western 2-1 Millerton All Blacks pela Wikipédia; 8-1 no jogo repetido pelo Ultimate NZ Soccer
- **1936:** final da ilha Sul: Western 2-1 Millerton All Blacks pela Wikipédia; W.O. do Maori Hill (2-0) pelo Ultimate NZ Soccer (a RSSSF dá o Maori Hill como representante de Otago, sem o jogo)
- **1964:** final da ilha Sul: Dunedin Technical 4-1 Nelson Rangers pela Wikipédia; o Ultimate NZ Soccer põe o Christchurch Technical, mas a final dele mesmo e a RSSSF dão o Dunedin Technical ("Tech Old Boys (Dunedin)") como finalista

### Identidade dos clubes

Regras em `coleta/nzl-copa/clubes_copa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Chatham Cup (nzl-copa): cada grafia das fontes (Wikipédia, RSSSF, Ultimate NZ Soccer) vira um
clube, com cidade e região (a província da federação).

Critério (o mesmo da nzl-1, coleta/nzl-1/clubes_nzl.py): o mesmo clube com outro nome é um clube só; fusão ou clube novo é
outro clube; na dúvida, clubes separados. Os clubes que estão na nzl-1 ficam com o nome de lá. O artigo para onde a
Wikipédia liga o nome NÃO decide a identidade: muitas vezes é o clube que nasceu de uma fusão anos depois ("Tramways" ->
Manurewa AFC, "Ponsonby" -> Mount Albert-Ponsonby, "Swifts" -> Waterside Karori, "Hospital" -> Western Suburbs FC); fica
só como pista, em nomes_fonte.

Decisões (1923-1964):
- trocas de nome (um clube): King Edward TCOB = Dunedin Technical; Christchurch Technical Old Boys = Technical Old Boys
  (de Christchurch) = Christchurch Technical; Remuera Thistle (1930, 1934, 1936) = Auckland Thistle; Institute Old Boys =
  Wellington Institute; Metro College = Metro FC; Petone Settlers = Petone; Rotowaro Tigers = Rotowaro; Wanganui New
  Settlers = Wanganui Settlers; Wanganui Athletic = Whanganui Athletic; Brigadiers = Invercargill Boys Brigade Old Boys
  = Invercargill Brigadiers; Navy = Royal Navy (Auckland); Pukemiro Junction Athletic = Pukemiro Junction;
- separados: Tramways, Manurewa e Tramurewa (a fusão dos dois, 1931-1932); Ponsonby e Mt Albert-Ponsonby (fusão de
  1970); Hospital e Western Suburbs; Swifts e Waterside Karori; Diamond e Wellington United; Brooklyn e Institute Old Boys;
  Pukemiro e Pukemiro Junction; Millerton All Blacks e Millerton Thistle; Oamaru e Oamaru Rangers; Cobden e
  Cobden-Greymouth; Belmont e North Shore United; Waterside (Wellington) e Waterside Canterbury; Huntly e Huntly Thistle
  (jogam um contra o outro em 1928; o finalista da ilha Norte de 1923 é o Huntly pela Wikipédia, que cita os jornais, e
  o Huntly Thistle pelo Ultimate NZ Soccer);
- o Christchurch City dos anos 1950-1960 é "Christchurch City AFC" (o "Christchurch City" da nzl-1 é a fusão de 2000);
- nomes genéricos com a cidade: "Northern" é o Northern AFC de Dunedin ("Northern (Wellington)" é outro); "Technical Old
  Boys" é o de Christchurch, salvo o de Hamilton (campeão de 1962: "Hamilton Technical Old Boys") e os de Wellington e
  Wanganui; "Rovers" (1961) é o de Invercargill; "Rangers (Auckland)", "Celtic (Auckland)", "Corinthians (Auckland)";
- homônimos de clubes de outros países ganham a cidade: "Scottish Wanderers (Wellington)" e "Tramways (Auckland)"
  (há os do Brasil), "Shamrock (Christchurch)" (há o de Trinidad e Tobago);
- times B e reservas são clubes separados (Wellington YMCA B, Nomads B, Hamilton AFC B, Christchurch Technical B).

Uso: clube(nome, ano, alvo=None) -> nome de exibição (ou None). alvo = artigo do link da Wikipédia (desfaz "Northern").
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1940s, 1950s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1920s, 1930s, 1940s, 1950s, 1960s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Por enquanto só a parte 1 (1923-1964); 1965-1997 e 1998-2026 entram nas partes 2 e 3 (o Ultimate NZ Soccer tem todas as fases dessas edições).
- 1923-1964: as eliminatórias regionais quase todas faltam (só as que a Wikipédia traz; em vários anos só o caminho de um finalista); jogos sem placar na Wikipédia ficam de fora.
- Finais das ilhas (semifinais) com placar diferente entre a Wikipédia e o Ultimate NZ Soccer em 1923, 1925, 1930, 1931, 1934, 1935, 1936 e 1964: vale a Wikipédia (cita os jornais da época); a RSSSF não tem esses jogos.
- 1952 sem campeão (taça dividida, D-31). Clubes que a Wikipédia liga a um clube atual (fusão ou troca de nome) ficaram separados quando não há prova de que é o mesmo clube.

## 10. Arquivos e comandos

Código em `coleta/nzl-copa/`:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da Nova Zelândia com a Chatham Cup para data/coleta/nzl-copa/rsssf/: a lista de finais |
| `baixar_unzs.py` | Baixa as páginas da Chatham Cup do Ultimate New Zealand Soccer (ultimatenzsoccer.com, de Jeremy Ruane) para |
| `baixar_wikipedia.py` | Baixa o wikitexto das páginas da Wikipédia em inglês da Chatham Cup para data/coleta/nzl-copa/wikipedia/: a página geral |
| `clubes_copa.py` | Identidade dos clubes da Chatham Cup (nzl-copa): cada grafia das fontes (Wikipédia, RSSSF, Ultimate NZ Soccer) vira um |
| `conferir.py` | Confere a final e as semifinais (as finais das ilhas, até 1969) de cada edição com as outras fontes: |
| `edicoes.py` | Edições da Chatham Cup (nzl-copa), a copa nacional da Nova Zelândia, de 1923 a 2026. Escopo aprovado pelo Guilherme em |
| `explicacoes.py` | Correções e decisões da coleta da Chatham Cup (nzl-copa), sempre com o motivo. |
| `importar.py` | Junta as fontes da Chatham Cup e grava o pacote em data/coleta/nzl-copa/pacote/ e o relatório em docs/coleta/nzl-copa.md. |
| `ler.py` | Jogos de cada edição da Chatham Cup, das fontes juntas. |
| `unzs.py` | Leitor das páginas do Ultimate New Zealand Soccer (data/coleta/nzl-copa/unzs/, baixadas por baixar_unzs.py). |
| `wikipedia_cc.py` | Jogos das páginas da Wikipédia em inglês da Chatham Cup (data/coleta/nzl-copa/wikipedia/<ano>.wiki), um por |

- Fontes baixadas: `data/coleta/nzl-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/nzl-copa/pacote/`; relatório: `docs/coleta/nzl-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nzl-copa/baixar_rsssf.py
python coleta/nzl-copa/baixar_unzs.py
python coleta/nzl-copa/baixar_wikipedia.py
python coleta/nzl-copa/importar.py
python coleta/nzl-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py nzl-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

