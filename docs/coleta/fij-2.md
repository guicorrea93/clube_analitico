# Coleta: 2ª Divisão Fijiana (`fij-2`)

Gerado por `python coleta/fij-2/importar.py`. Pacote em `data/coleta/fij-2/pacote/`.

## Resumo

- 26 edições (1985 a 2026), 23 com jogos; 526 jogos, 1617 gols, 17 com autor; 18 clubes (9 novos: Bua, Lami, Levuka, Nadogo, Nalawa, Seaqaqa, Tailevu North, Taveuni, Vatukoula).
- Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`, seção "Fiji"; detalhe na docstring de `coleta/fij-2/importar.py`).
- Zonas = grupos da 1ª fase; finais de zona, triangular/quadrangular e final nacional = fases seguintes; o campeão é o vencedor da final (2013: Dreketi, sem acesso; 2021: Tailevu Naitasiri, sem final; 2018: Nasinu, só se sabe que subiu; 2004: Tailevu Naitasiri, no tribunal). A repescagem com o último da 1ª divisão fica fora (observação).

## Fontes

- **RSSSF** (as páginas da fij-1, `data/coleta/fij-1/rsssf/`): a seção do 2º nível de cada temporada (trechos em `EDICOES`, linhas de `rsssf_oce.texto`).
- **Plataforma de resultados da federação** (fijifootball.com.fj) **e da OFC** (oceaniafootball.com), em `data/coleta/fij-2/plataforma/` (`baixar.py`, leitor `plataforma.py`): as zonas de 2019 (Vanua Levu), 2020, 2025 e 2026, com data, hora e estádio; 2024 só para completar hora e estádio dos jogos da RSSSF.
- **Wikipédia em inglês** (`data/coleta/fij-2/wikipedia/`): a matriz de Viti Levu de 2019 (sem datas) e os vencedores das zonas desde 2014 ("Fiji Senior League"), para conferir o campeão; os artilheiros de 2024 e 2026 ("2024 Fiji Senior League", "2026 Fiji Senior League"), a 2ª fonte da lista da plataforma.

## Decisões desta coleta

- 2003: "Naitasiri" = Tailevu Naitasiri e "Tailevu" = Tailevu North (a pesquisa não recomendou; a mesma página escreve "Tailevu Naitasiri" no jogo de 12/11, ele estava no 2º nível desde 1982 e os dois Tailevu jogam a zona Sul nos outros anos).
- 2019, Dreketi x Bua: sem placar na OFC; W.O. 3-0 pela Wikipédia ("3-0 (WO)"), que fecha a tabela.
- 2021, Dreketi x Nadogo: "possibly cancelled due to irrelevance": `n/p`.
- 1998: só os pontos; 3 por vitória, como a 1ª divisão (não dá para conferir).
- Jogos em que a tabela publicada (a da RSSSF, igual à da própria plataforma ou à da Wikipédia) conta outro placar e um só jogo explica a diferença: "awd" com o placar da tabela, e o de campo na observação (2019: Bua 3-2 Seaqaqa, "Forfeit" na OFC, vale 0-3; Tailevu Naitasiri 0-1 Tailevu North, na matriz da Wikipédia, vale 3-0; 2020: Rakiraki 2-3 Tavua, "Forfeit", vale 3-0; 2025: Nadogo 2-3 Dreketi, os dois com jogador irregular, vale 0-0; Seaqaqa 1-1 Taveuni vale 3-0).
- A matriz da Wikipédia de 2019 e os jogos da OFC somam 72 jogos e 254 gols, como o quadro da página da Wikipédia.
- A plataforma escreve o placar com os pênaltis somados na final de 2026 ("8:9"): a final vem da RSSSF (2-2, 6-7 nos pênaltis) em todos os anos.

## Conferência das tabelas

- 2026 Primeira fase Viti Levu: Tailevu North publicado [9, 2, 1, 6, 14, 22, 7], jogos [9, 2, 1, 6, 14, 21, 7]
- 2026 Primeira fase Viti Levu: Rakiraki publicado [9, 1, 2, 6, 10, 22, 5], jogos [9, 1, 2, 6, 9, 22, 5]
- 2026 Primeira fase Vanua Levu: Savusavu publicado [10, 3, 3, 4, 16, 18, 12], jogos [10, 4, 2, 4, 16, 16, 14]
- 2026 Primeira fase Vanua Levu: Nadogo publicado [10, 2, 3, 5, 13, 20, 9], jogos [10, 2, 2, 6, 12, 20, 8]
- 2026 Primeira fase Vanua Levu: Bua publicado [10, 2, 1, 7, 9, 19, 7], jogos [10, 2, 1, 7, 8, 19, 7]
- **2026, explicação:** Viti Levu: a tabela dá ao Rakiraki um gol a mais contra o Tailevu North; Vanua Levu: a tabela conta Savusavu x Nadogo (3-2 na plataforma) como empate com um gol a mais do Nadogo e dá ao Bua um gol a mais contra o Savusavu; a lista de artilheiros da própria plataforma soma para o Rakiraki, o Nadogo e o Bua os gols dos jogos (9, 12 e 8), não os da tabela, por isso ficam os placares dos jogos.

## Avisos

- nenhum.

## Jogos sem resultado na RSSSF (ficam de fora)

- 2003: Tailevu North x Tailevu Naitasiri (RSSSF fiji03, linha 566)
- 2003: Rakiraki x Vatukoula (RSSSF fiji03, linha 576)
- 2003: Vatukoula x Rakiraki (RSSSF fiji03, linha 578)
- 2003: Rakiraki x Tailevu Naitasiri (RSSSF fiji03, linha 595: "draw or win Rakiraki")
- 2003: Dreketi x Rakiraki (RSSSF fiji03, linha 610)
- 2008: Rakiraki x Vatukoula (RSSSF fiji08, linha 602)
- 2008: Nalawa x Rakiraki (RSSSF fiji08, linha 604)
- 2010: Vatukoula x Nalawa (RSSSF fiji2010, linha 436)
- 2010: Rakiraki x Nalawa (RSSSF fiji2010, linha 439)
- 2010: Rakiraki x Vatukoula (RSSSF fiji2010, linha 442)

## Edição a edição

| Ano | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Tabelas conferidas | Formato |
|---|---|---|---|---|---|---|---|---|
| 1985 | 0 | 55 | 0 | 0 | Tailevu Naitasiri | Savusavu | 0 | só as tabelas (sem jogos) |
| 1986 | 3 | 55 | 8 | 0 | Navua | Tavua | 1 | jogos incompletos: zonas (Zona Norte: 5 clubes, Zona Oeste: 4 clubes, Zona Sul: 5 clubes) + fase final (3 clubes); 2 pontos por vitória |
| 1998 | 0 | 0 | 0 | 0 | Nasinu | Savusavu | 0 | só a tabela final (só os pontos) |
| 1999 | 12 | 26 | 45 | 0 | Nadroga | Rewa | 0 | jogos incompletos: pontos corridos (6 clubes); 3 pontos por vitória |
| 2003 | 7 | 7 | 15 | 0 | Rakiraki | Dreketi | 1 | jogos incompletos: zonas (Viti Levu Sul: 4 clubes) + playoff de Viti Levu (4 clubes) + final nacional; 3 pontos por vitória |
| 2004 | 2 | 2 | 2 | 0 | Tailevu Naitasiri | Savusavu | 0 | jogos incompletos: final nacional; 3 pontos por vitória |
| 2005 | 2 | 2 | 6 | 0 | Tailevu Naitasiri | Taveuni | 0 | jogos incompletos: final nacional; 3 pontos por vitória |
| 2006 | 6 | 6 | 15 | 7 | Savusavu | Rakiraki | 0 | jogos incompletos: final de Viti Levu + final de Vanua Levu + final nacional; 3 pontos por vitória |
| 2007 | 22 | 22 | 58 | 2 | Savusavu | Rakiraki | 2 | jogos incompletos: zonas (Viti Levu Oeste: 3 clubes, Viti Levu Sul: 4 clubes) + final de Viti Levu + final nacional; 3 pontos por vitória |
| 2008 | 10 | 10 | 40 | 3 | Tailevu Naitasiri | Dreketi | 0 | jogos incompletos: zonas (Viti Levu Oeste: 3 clubes, Viti Levu Sul: 3 clubes) + final de Viti Levu + final nacional; 3 pontos por vitória |
| 2009 | 12 | 12 | 31 | 0 | Savusavu | Tailevu Naitasiri | 0 | jogos incompletos: zonas (Viti Levu Centro-Leste: 2 clubes, Viti Levu Oeste: 3 clubes) + final de Viti Levu + final de Vanua Levu + final nacional; 3 pontos por vitória |
| 2010 | 23 | 23 | 50 | 5 | Savusavu | Tailevu Naitasiri | 3 | jogos incompletos: zonas (Vanua Levu 1: 3 clubes, Vanua Levu 2: 3 clubes, Viti Levu Oeste: 3 clubes, Viti Levu Sul: 3 clubes) + final de Viti Levu + semifinais de Vanua Levu + final de Vanua Levu + final nacional; 3 pontos por vitória |
| 2013 | 43 | 43 | 120 | 0 | Dreketi | Nasinu | 2 | zonas (Vanua Levu: 5 clubes, Viti Levu: 5 clubes) + final nacional; 3 pontos por vitória |
| 2014 | 2 | 74 | 8 | 0 | Tailevu Naitasiri | Savusavu | 0 | jogos incompletos: zonas (Vanua Levu: 6 clubes, Viti Levu: 7 clubes) + final nacional; 3 pontos por vitória |
| 2015 | 6 | 35 | 13 | 0 | Dreketi | Nasinu | 0 | jogos incompletos: zonas (Vanua Levu A: 3 clubes, Vanua Levu B: 3 clubes, Viti Levu Oeste: 3 clubes, Viti Levu Sul: 4 clubes) + final de Viti Levu + final de Vanua Levu + final nacional; 3 pontos por vitória |
| 2016 | 3 | 49 | 6 | 0 | Rakiraki | Bua | 1 | jogos incompletos: zonas (Vanua Levu: 5 clubes, Viti Levu Oeste: 3 clubes, Viti Levu Sul: 5 clubes) + triangular de acesso (3 clubes); 3 pontos por vitória |
| 2017 | 2 | 2 | 6 | 0 | Tavua | Seaqaqa | 0 | jogos incompletos: final nacional; 3 pontos por vitória |
| 2018 | 0 | 0 | 0 | 0 | Nasinu | - | 0 | só o campeão (sem jogos nem tabela) |
| 2019 | 72 | 72 | 254 | 0 | Navua | Lami | 3 | zonas (Vanua Levu: 6 clubes, Viti Levu: 6 clubes) + quadrangular de acesso (4 clubes); 3 pontos por vitória |
| 2020 | 52 | 52 | 161 | 0 | Nadroga | Bua | 2 | zonas (Vanua Levu: 6 clubes, Viti Levu: 5 clubes) + final nacional; 3 pontos por vitória |
| 2021 | 45 | 45 | 139 | 0 | Tailevu Naitasiri | - | 2 | zonas (Vanua Levu: 6 clubes, Viti Levu: 6 clubes); 3 pontos por vitória |
| 2022 | 2 | 50 | 5 | 0 | Tavua | Seaqaqa | 0 | jogos incompletos: zonas (Vanua Levu: 6 clubes, Viti Levu: 4 clubes) + final nacional; 3 pontos por vitória |
| 2023 | 50 | 50 | 142 | 0 | Nasinu | Savusavu | 2 | zonas (Vanua Levu: 6 clubes, Viti Levu: 4 clubes) + final nacional; 3 pontos por vitória |
| 2024 | 50 | 50 | 163 | 0 | Tavua | Bua | 2 | zonas (Vanua Levu: 6 clubes, Viti Levu: 4 clubes) + final nacional; 3 pontos por vitória |
| 2025 | 50 | 50 | 176 | 0 | Tailevu Naitasiri | Seaqaqa | 2 | zonas (Vanua Levu: 6 clubes, Viti Levu: 4 clubes) + final nacional; 3 pontos por vitória |
| 2026 | 50 | 50 | 154 | 0 | Seaqaqa | Tavua | 2 | zonas (Vanua Levu: 6 clubes, Viti Levu: 4 clubes) + final nacional; 3 pontos por vitória |

## Observações por edição

- **1985:** três zonas e o triangular final entre os campeões; só as tabelas (a RSSSF escreve "Tailevu-Naitisiri"); as notas da RSSSF dizem que o saldo das zonas não fecha (Norte +5, Oeste -4, Sul +1).
- **1986:** três zonas e o triangular final (Championship Playoff); das zonas só as tabelas; na zona Oeste o Vatukoula, 1º, perdeu pontos depois por escalar jogadores sem registro e o Tavua foi ao triangular; o Navua empatou 1-1 com o Nasinu (último da 1ª) e perdeu nos pênaltis (2-3): os dois ficaram onde estavam.
- **1998:** a RSSSF tem só os pontos da tabela de 21/09 (6 clubes); a pontuação (3 por vitória, como a 1ª divisão) não dá para conferir; o Nasinu subiu.
- **1999:** liga única de 6 clubes; a RSSSF tem 12 dos 24 jogos (2 deles abandonados, sem o replay) e a tabela; o Nadroga e o Rewa subiram.
- **2003:** zonas Sul e Oeste de Viti Levu (o Norte, Vanua Levu, sem dados: o Dreketi foi o representante), o playoff de Viti Levu (Tailevu Naitasiri, Lami, Rakiraki e Nalawa) e a final; da zona Sul só 2 jogos, da Oeste nenhum, a última rodada do playoff e a ida da final sem placar; a RSSSF escreve "Naitasiri" (Tailevu Naitasiri) e "Tailevu" (Tailevu North); o Rakiraki perdeu a ida da repescagem para o Nasinu (1-3); a volta não é conhecida, e o Rakiraki ficou na 2ª.
- **2004:** grupos Norte (Savusavu, Nadogo, Dreketi, Bua, Seaqaqa) e Sul (Rakiraki, Lami, Levuka, Tailevu Naitasiri), sem jogos na RSSSF, e a final (Second Division Final); depois de 1-1 e 0-0, o jogo-desempate de 03/10 em Nadi não se sabe se foi jogado: o Tailevu Naitasiri ganhou o confronto e o título no tribunal (o Savusavu escalou um jogador irregular, vindo do Rakiraki); o "Second Level Tournament" da mesma página (três pools, vencedor Rakiraki) é outro torneio e fica fora; o Tailevu Naitasiri perdeu a repescagem para o Labasa (0-1 e 0-2).
- **2005:** só a final (as duas em Suva); o Taveuni foi à final depois de ganhar um protesto contra o Savusavu; o Tailevu Naitasiri perdeu a repescagem para o Suva (0-0, 0-0 e 0-2 na prorrogação do jogo extra).
- **2006:** só os mata-matas: a final de Viti Levu (campeões das zonas Oeste, Rakiraki, e Sul, Lami), a de Vanua Levu e a final; o Savusavu perdeu a repescagem para o Nadroga (1-3 e 0-2).
- **2007:** zonas Sul e Oeste de Viti Levu completas; da zona de Vanua Levu (Taveuni, Savusavu, Nadogo, Seaqaqa, Bua, Dreketi; 2 e 3/09) só o vencedor, o Savusavu; o Rakiraki protestou contra 3 jogadores do Savusavu na final (negado); o Savusavu perdeu a repescagem para o Nadroga (3-2 e 1-5, em janeiro de 2008).
- **2008:** zonas Sul (o Lami foi excluído) e Oeste de Viti Levu com parte dos jogos; a zona de Vanua Levu (Bua, Dreketi, Nadogo, Savusavu, Seaqaqa, Taveuni) foi em mata-mata e só se sabe o campeão, o Dreketi; o Tailevu Naitasiri perdeu a repescagem para o Nadroga (1-1 e 1-2).
- **2009:** zonas Centro-Leste (o Levuka e o Lami foram descredenciados) e Oeste de Viti Levu; Vanua Levu em dois grupos de 3 (sem os jogos: o Savusavu venceu o Nadogo e o Seaqaqa duas vezes, o Dreketi venceu o Bua duas vezes por 2-0) e a final de Vanua Levu; o Savusavu perdeu a repescagem para o Nasinu (1-2 e 1-2).
- **2010:** zonas Sul (o Lami desistiu) e Oeste de Viti Levu (3 jogos da Oeste sem placar); Vanua Levu num dia só (31/07 e 01/08): dois grupos de 3, semifinais e final; a final nacional teve um jogo extra (2-0 na prorrogação); o Savusavu ganhou a repescagem do Nasinu (1-0 e 0-0) e subiu.
- **2013:** o Dreketi ganhou a final (jogo extra 3-1 em Ba, depois de 1-1 e 1-1), mas ninguém subiu: a 1ª divisão foi reduzida a 8 clubes em 2014.
- **2014:** das zonas só as tabelas (o "Northland Tailevu" da RSSSF é o Tailevu North); o Tailevu Naitasiri subiu.
- **2015:** quatro subzonas (só as tabelas; a Oeste com um jogo a menos), as finais de Viti Levu e de Vanua Levu e a final; o Dreketi foi campeão pelo gol fora de casa (2-2 e 0-0); o Dreketi subiu.
- **2016:** três zonas (só as tabelas) e o triangular de acesso entre os campeões; o Rakiraki subiu.
- **2017:** das zonas só os vencedores (Viti Levu: Tavua; Vanua Levu: Seaqaqa) e a final; o Tavua subiu.
- **2018:** a RSSSF só diz "Promoted: Nasinu" (fiji2018, linha 163) e a Wikipédia dá o Nasinu como vencedor de Viti Levu e promovido; o acesso foi decidido num triangular de ida e volta entre Nasinu, Lami e Savusavu (Fiji Village, 13 e 21/08/2018: Nasinu 1-0 Savusavu, Nasinu 1-0 Lami; a FBC dá o 1-1 com o Lami em Nausori, que deu o acesso); a ordem do Lami e do Savusavu não é conhecida (FIJ2-003); o Nasinu subiu.
- **2019:** zonas de Viti Levu (jogos da matriz da Wikipédia, sem data) e de Vanua Levu (jogos da plataforma da OFC, com data e estádio) e o quadrangular de acesso entre os dois primeiros de cada zona (RSSSF); o Navua subiu.
- **2020:** jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF; o Nadroga subiu.
- **2021:** não houve final: os times de Vanua Levu abriram mão do mata-mata com o campeão de Viti Levu, e o Tailevu Naitasiri subiu direto; o Nasinu, 2º de Viti Levu, também subiu (a 1ª divisão passou a 10 clubes); Vanua Levu em turno único.
- **2022:** das zonas só as tabelas (Viti Levu com 4 times em turno triplo); o Tavua subiu.
- **2023:** o Nasinu subiu.
- **2024:** jogos da RSSSF; hora e estádio da plataforma da federação (os placares batem); o Tavua subiu.
- **2025:** jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF; o Tailevu Naitasiri subiu.
- **2026:** jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF; o Seaqaqa foi campeão nos pênaltis (1-1 e 2-2, 7-6 nos pênaltis); o Seaqaqa subiu.

## O que não deu para coletar

- 1982, 1984, 1991, 1993, 1994, 1996, 2001, 2011 e 2012: só se sabe quem jogou a repescagem (fora); 1977-1981, 1983, 1987-1990, 1992, 1995, 1997, 2000 e 2002: nada.
- Jogos das zonas de 1985, 1986, 1998, 2004-2006, 2014-2017 e 2022 (só tabelas ou nada); parte dos jogos de 1999, 2003, 2007-2010; a zona de Vanua Levu de 2007-2009 (só o vencedor); 2018 só o campeão.
- Público e cartões; artilheiros só de 2024 e 2026, os anos em que a lista das zonas da plataforma e a Wikipédia fecham (D-75); autores dos gols só em alguns mata-matas da RSSSF.
