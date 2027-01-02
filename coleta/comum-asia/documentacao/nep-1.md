# Campeonato Nepalês (`nep-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/nep-1/pacote/`, do código `coleta/nep-1/` e do relatório `docs/coleta/nep-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 45, de 1954/55 a 2023; 33 sem jogos.
- **Jogos:** 1445 (1445 com placar); **gols:** 4125; **gols com autor:** 1119 (27%); **cartões:** 0.
- **Clubes:** 34; **artilheiros:** 7 edições com artilheiro (9 linhas, com empates).
- **Classificação final:** 16 edições; **tabelas publicadas guardadas para conferência:** 215 linhas.
- **No banco:** sim; **último commit do pacote:** a16e057b.
- **Observação da competição:** a Martyr's Memorial A-Division League, a liga de Kathmandu (a 1ª divisão de fato), de 1954/55 a 2023: as 45 edições da lista de campeões da RSSSF; de 1954/55 a 1998 quase só o campeão; a National League e a Nepal Super League ficam fora

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 45. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a Martyr's Memorial A-Division League, a liga de Kathmandu (a "Kathmandu league championship", a 1ª divisão de fato, como em Bangladesh e no Butão), de 1954/55 a 2023, as 45 edições da lista de campeões da RSSSF (`nepalchamp.html`, "Number of Titles (45)", atualizada em 04/07/2026); a Wikipédia também conta 45. Os anos "not held" não têm edição (1958-60, 1961/62, 1964-66, 1988, 1990-94, 1996, 1999, 2001, 2002, 2007/08, 2008/09, 2014-17, 2020/21, 2024-25). Títulos: Manang Marshyangdi Club 8, Nepal Police Club 5, New Road Team 5, Ranipokhari Corner Team 5, Three Star Club 4, Mahabir Club 3, Sankata Club 3, Deurali Club 2, Annapurna Club 2, Machhindra FC 2, Tribhuvan Army Club 1, Bidya Byama 1, Friends Union 1, Boys Union Club 1, Sunakhari Athletic Club 1, Church Boys United 1.

**Fontes:** RSSSF (`data/coleta/nep-1/rsssf/`, pasta `tablesn/`: a lista de campeões, as páginas de temporada que ela liga e a lista de datas de fundação dos clubes, `nepalfound.html`); a temporada de cada página vem do rótulo da lista ("Nepal 2003/04" é a liga de 2003; "Nepal 1996/97" é a de 1997; ver `ler_rsssf.ARQUIVO`); ogol (competição "liga-nepal", id 2036: jogos só de 2018/19 em diante, com os rótulos deslocados, "2017/18" = 2018/19; `fontes.OGOL_EDICAO`; `data/coleta/nep-1/ogol/` e `data/cache/ogol-nep-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões e os artilheiros; os artigos das temporadas, com a tabela, de 2005/06, 2010, 2011, 2012/13, 2013/14, 2018/19, 2019/20, 2021/22 e 2023, e a matriz de resultados de 2021/22 e 2023; os artigos dos clubes em `data/coleta/nep-1/wikipedia/clubes/`).

**Clubes:** 34, todos do Nepal (país novo: NEP). Nome atual sem o patrocínio (Yeti, Iceberg, Mahindra, Nabil, NIB, Samsung, Kathmandu Mall). Identidade pela regra D-29 a (motivos no `coleta/nep-1/clubes_nep.py`): Nepal Police Club = Mahendra Police Club = "Police Force" (1955/56 e 1956/57; a confirmar: a RSSSF conta à parte, a Wikipédia junta, e o clube fica com 5 títulos); Tribhuvan Army Club = Nepal Army Club = "Army XI" (1957/58; "founded as Army XI Club", lista de fundação da RSSSF); Sankata Club = Sankata Boys (Sports) Club = Sankata Kathmandu Mall; APF FC = Nepal Armed Police Force = Gyanendra APF Team; Himalayan Sherpa Club = Yeti Himalayan Sherpa; Madhyapur Youth Association = Iceberg MYA; Bansbari Club = Mahindra Bansbari; FC Khumaltar = Khumaltar Youth Club; Naxal Yuwa Mandal = Naxal Youth Alliance. À parte: o Annapurna Club (campeão de 1977 e 1982) do Ranipokhari; o Friends Union (1967/68) do Friends Club (de 1972); o Brigade Boys Club do Boys Sports Club.

**Regras:** placar oficial; o jogo dado de 2023 com o placar de campo (decisão do Guilherme); o jogo interrompido e completado depois (2010, Friends Club x New Road Team; 2023, dois jogos) entra uma vez, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259); jogos abandonados e jogados de novo ("abd") fora, na observação. Jogos: a RSSSF, com a data (em 2000 só o intervalo de cada rodada; os jogos ficam sem a data, com "data entre ... (a página dá só o intervalo)", D-228). O mando: o da lista da RSSSF (a liga é jogada no Dasharath, e a lista às vezes põe o mesmo clube na frente nos dois jogos do par). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, a Super League e depois os outros pela primeira fase. Pontos por vitória: 3 em todas as edições com a tabela (a de 1981/82 não diz). Artilheiro: o publicado (a lista "Topscorers" da RSSSF de 2000 a 2005/06; a lista de campeões da Wikipédia depois), só com duas fontes que se conferem (D-75); os empatados entram todos (2005/06, 2021/22). As grafias do mesmo autor no mesmo clube e temporada ficam juntas (`explicacoes.NOME_JOGADOR`).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 12.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (33): 1954/55, 1955/56, 1956/57, 1957/58, 1960/61, 1962/63, 1963/64, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981/82, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1995, 1997, 1998, 2011.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 3 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 5 | 617 | 89% | 0% | 51% | 0% | 0% | 0% | 36% | 0.0 |
| 2010s | 6 | 555 | 100% | 0% | 100% | 0% | 0% | 0% | 26% | 0.0 |
| 2020s | 2 | 273 | 100% | 66% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1954/55 a 1995:  clubes
- 1997: 12 clubes
- 1998:  clubes
- 2000 a 2003: 12 clubes
- 2004: 13 clubes
- 2005/06: 15 clubes
- 2006/07: 14 clubes
- 2010: 12 clubes
- 2011: 18 clubes
- 2012/13: 16 clubes
- 2013/14: 13 clubes
- 2018/19 a 2023: 14 clubes

**Pontos por vitória:**

- 1954/55 a 1995: 
- 1997: 3
- 1998: 
- 2000 a 2023: 3

**Nome oficial:**

- 1954/55 a 1998: Martyr's Memorial League <ano>
- 2000 a 2023: Martyr's Memorial A-Division League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1954/55 a 1980: pontos corridos (sem a tabela: só o campeão)
- 1981/82: pontos corridos (só o campeão e o vice, com os pontos)
- 1982 a 1984: pontos corridos (sem a tabela: só o campeão)
- 1985: pontos corridos (só a ordem dos 4 primeiros)
- 1986 a 1995: pontos corridos (sem a tabela: só o campeão)
- 1997: pontos corridos, 12 clubes, turno único (só a tabela)
- 1998: pontos corridos (sem a tabela: só o campeão)
- 2000 a 2003: pontos corridos, 12 clubes, turno único
- 2004: primeira fase (13 clubes, turno único) e Super League (6 clubes, turno único, com os pontos levados)
- 2005/06: pontos corridos, 15 clubes, turno e returno
- 2006/07: pontos corridos, 14 clubes, turno e returno
- 2010: pontos corridos, 12 clubes, turno e returno
- 2011: pontos corridos, 18 clubes, turno único (só a tabela)
- 2012/13: primeira fase (16 clubes, turno único) e Super League (8 clubes, turno único, com os pontos levados)
- 2013/14: primeira fase (13 clubes, turno único) e Super League (6 clubes, turno único, com os pontos levados)
- 2018/19 a 2021/22: pontos corridos, 14 clubes, turno único
- 2023: pontos corridos, 14 clubes, turno e returno

**Fases e grupos de cada edição com mais de uma fase:**

- 2004: Primeira fase (liga); Super League (liga)
- 2012/13: Primeira fase (liga); Super League (liga)
- 2013/14: Primeira fase (liga); Super League (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 16 edições

**Observações das edições:**

- 1954/55: a primeira edição (2011 BS), continuação do Ram Janaki Football Tournament, cujo troféu a Nepal Police Force entregou à ANFA (RSSSF); só o campeão (lista de campeões da RSSSF, 2011 BS, e a da Wikipédia)
- 1955/56: o campeão é a "Police Force" da lista da RSSSF, o time da polícia (hoje Nepal Police Club; a RSSSF conta os títulos à parte, a Wikipédia junta; clubes_nep.py); só o campeão (lista de campeões da RSSSF, 2012 BS, e a da Wikipédia)
- 1956/57: o campeão é a "Police Force" da lista da RSSSF, o time da polícia (hoje Nepal Police Club; clubes_nep.py); só o campeão (lista de campeões da RSSSF, 2013 BS, e a da Wikipédia)
- 1957/58: o campeão é o "Army XI" da lista da RSSSF, o time do exército (hoje Tribhuvan Army Club, "founded as Army XI Club" na lista de fundação da RSSSF; clubes_nep.py); só o campeão (lista de campeões da RSSSF, 2014 BS, e a da Wikipédia)
- 1960/61: só o campeão (lista de campeões da RSSSF, 2017 BS, e a da Wikipédia)
- 1962/63: só o campeão (lista de campeões da RSSSF, 2019 BS, e a da Wikipédia)
- 1963/64: só o campeão (lista de campeões da RSSSF, 2020 BS, e a da Wikipédia)
- 1966/67: só o campeão (lista de campeões da RSSSF, 2023 BS, e a da Wikipédia)
- 1967/68: só o campeão (lista de campeões da RSSSF, 2024 BS, e a da Wikipédia)
- 1968/69: só o campeão (lista de campeões da RSSSF, 2025 BS, e a da Wikipédia)
- 1969/70: só o campeão (lista de campeões da RSSSF, 2026 BS, e a da Wikipédia)
- 1970/71: só o campeão (lista de campeões da RSSSF, 2027 BS, e a da Wikipédia)
- 1971/72: só o campeão (lista de campeões da RSSSF, 2028 BS, e a da Wikipédia)
- 1972/73: só o campeão (lista de campeões da RSSSF, 2029 BS, e a da Wikipédia)
- 1974: o campeão é o New Road Team, como a lista da RSSSF (2031 BS), decisão do Guilherme de 23/12/2026; a Wikipédia não tem 1974 e dá o título de "1973–74" (2030 BS) ao Ranipokhari Corner Team, sem fonte (por isso conta 6 títulos ao Ranipokhari e 4 ao New Road Team; a RSSSF, 5 e 5); só o campeão (lista de campeões da RSSSF, 2031 BS)
- 1975: só o campeão (lista de campeões da RSSSF, 2032 BS, e a da Wikipédia)
- 1976: só o campeão (lista de campeões da RSSSF, 2033 BS, e a da Wikipédia)
- 1977: só o campeão (lista de campeões da RSSSF, 2034 BS, e a da Wikipédia)
- 1978: só o campeão (lista de campeões da RSSSF, 2035 BS, e a da Wikipédia)
- 1979: só o campeão (lista de campeões da RSSSF, 2036 BS, e a da Wikipédia)
- 1980: só o campeão (lista de campeões da RSSSF, 2037 BS, e a da Wikipédia)
- 1981/82: a RSSSF (página "Nepal 1982", "Martyr's Memorial Cup 1981/82") só dá o campeão e o vice da "Division A", com os pontos: Rani Pokhari Corner 19 e New Road Team 16
- 1982: a edição de 2039 BS, a seguinte à 1981/82 (2038 BS), as duas na lista da RSSSF e na da Wikipédia; só o campeão (lista de campeões da RSSSF, 2039 BS, e a da Wikipédia)
- 1983: só o campeão (lista de campeões da RSSSF, 2040 BS, e a da Wikipédia)
- 1984: só o campeão (RSSSF, página "Nepal 1984": "Kathmandu Martyr's Memorial League 1984. Winners: Rani Pokhari Corner Team"); só o campeão (lista de campeões da RSSSF, 2041 BS, e a da Wikipédia)
- 1985: a RSSSF (página "Nepal 1985") só dá os 4 primeiros ("Final Top Placings": SBSC Sankata, New Road Team, Annapurna, Boys Sports Club), que foram à National League Cup
- 1986: a edição de 2042/43 BS; o Manang Marshyangdi, fundado em 1982, ganhou a 3ª, a 2ª e a 1ª divisão em anos seguidos (RSSSF, página de 2023); só o campeão (lista de campeões da RSSSF, 2042/43 BS, e a da Wikipédia)
- 1987: só o campeão (lista de campeões da RSSSF, 2043/44 BS, e a da Wikipédia)
- 1989: só o campeão (lista de campeões da RSSSF, 2046 BS, e a da Wikipédia)
- 1995: a edição de 2052 BS; a página da RSSSF de 1996/97 diz "1996 winners: New Road Team" (o ano de 2052 BS vai de abril de 1995 a abril de 1996); a lista dá 1996 como não disputado; só o campeão (lista de campeões da RSSSF, 2052 BS, e a da Wikipédia)
- 1997: só a tabela final (RSSSF, página "Nepal 1996/97", "Kathmandu Martyr's Memorial League", 2054 BS); Three Star e New Road Team empatados em 24 pontos, o Three Star campeão (sem derrota); a tabela da RSSSF ("Kathmandu Martyr's Memorial League", página 1996/97) não fecha nos pontos de dois clubes: o Three Star tem 8-3-0 e 24 pontos (seriam 27 com 3 por vitória) e o Friends Club 7-1-3 e 15 pontos (seriam 22); os outros 10 fecham com 3 por vitória, e as somas de vitórias, derrotas e gols batem; ficam os números da RSSSF, com a diferença em ajuste_pontos (a causa não é conhecida)
- 1998: só o campeão (RSSSF, página "Nepal 1997/98": "Martyr's Memorial League (the Kathmandu league championship) 1998: winners: Three Star Club. Qualified for 1998/99 Asian Champions' Cup"); só o campeão (lista de campeões da RSSSF, 2055 BS, e a da Wikipédia)
- 2000: a RSSSF dá a data de cada rodada só como intervalo ("Round 1 [May 3-5]"): os jogos ficam sem a data; sem artilheiro (não há duas fontes que se conferem, D-75): a RSSSF (nepal00, "Topscorers (incomplete)") dá o Niranjan Rayamajhi com 23 e a Wikipédia com 15; grafias do mesmo autor juntadas (mesmo clube e temporada): JB.dhimal = JB.Dhimal (Jawalakhel Youth Club)
- 2003: a página da RSSSF se chama "Nepal 2003/04" e a Wikipédia diz "2003–04", mas a liga ("Martyr's Memorial San Miguel League 2003", 2060 BS) foi de 3 de junho a 12 de agosto de 2003; a lista de campeões dá "2003"; Nepal Police Club: +1 ponto(s) na tabela da RSSSF; grafias do mesmo autor juntadas (mesmo clube e temporada): Basantha Gauchan = Basanta Gauchan (Manang Marshyangdi Club); Basantha Thapa = Basanta Thapa (Manang Marshyangdi Club); Dev Narayan Choudhary = Dev Narayan Chaudhary (Nepal Police Club); Jebesh Pandey = Jebish Pandey (Sankata Club); Jebesh Pandy = Jebish Pandey (Sankata Club); Jebish Pandy = Jebish Pandey (Sankata Club); Pradip Dongol = Pradip Dangol (Friends Club); Ramesh Budhatoki = Ramesh Budhathoki (Nepal Police Club); Suk Bahadur Gurung = Sukh Bahadur Gurung (Ranipokhari Corner Team)
- 2004: primeira fase com 13 clubes em turno único (o Boys Sports Club boicotou a liga; o Sahara Club, de Pokhara, e o Biratnagar FC foram convidados e não entraram) e Super League dos 6 primeiros, em turno único, com os pontos e os números da primeira fase; o último da primeira fase (Kathmandu Club) caiu; todos os jogos no Dasharath, em Kathmandu; jogo sem placar na RSSSF, fora dos jogos: Jawalakhel Youth Club "abd" Kathmandu Club (2004-06-05) [abandoned due to rain] (abandonado e jogado de novo); grafias do mesmo autor juntadas (mesmo clube e temporada): Hari Mahatto = Hari Mahato (Tribhuvan Army Club); Parbat Pandy = Parbat Pandey (Nepal Police Club); Prakash Kari = Prakash Karki (Mahabir Club); Ram Kumar Bishwas = Ram Kumar Biswas (Tribhuvan Army Club); Ramesh Budathoki = Ramesh Budhathoki (Nepal Police Club); Rramesh Byanjankar = Ramesh Byanjankar (Friends Club); Santosh Sahukala = Santosh Sahukhala (Three Star Club); Surandra Tamang = Surendra Tamang (Three Star Club); Vishan Gauchan = Bishan Gauchan (Three Star Club)
- 2005/06: 15 clubes em turno e returno; o jogo Ranipokhari 8-9 Machhindra (13/02/2006) ficou "under investigation" (RSSSF "[sic!]"; o Rishi Rai fez os 8 do Ranipokhari, e a ANFA tirou o prêmio de artilheiro); o placar fica, como a tabela da RSSSF; a tabela da Wikipédia dá 46-46 de gols ao Friends Club (a RSSSF 27-46, que os 210 jogos da RSSSF confirmam; a soma dos gols pró da Wikipédia passa a soma dos gols contra em 19); fica a RSSSF; a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 77 pares: o mandante é só a designação da RSSSF (a liga é jogada no Dasharath, em Kathmandu: "all matches at Dasrath stadium", RSSSF 2004 e 2006/07)
- 2006/07: 14 clubes de Kathmandu em turno e returno, todos os jogos no Dasharath; depois a liga parou até 2010 (o conflito entre a ANFA e os clubes; 2007/08 e 2008/09 não disputados); jogo sem placar na RSSSF, fora dos jogos: Three Star Club "abd" New Road Team (2006-12-12) [abandoned at 0-0 at half-time] (abandonado e jogado de novo); a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 59 pares: o mandante é só a designação da RSSSF (a liga é jogada no Dasharath, em Kathmandu: "all matches at Dasrath stadium", RSSSF 2004 e 2006/07); sem artilheiro (não há duas fontes que se conferem, D-75): a Wikipédia dá o Anil Gurung com 31 no quadro da liga e com 32 no artigo do jogador; nenhuma outra fonte
- 2010: 12 clubes em turno e returno (2066/67 BS), a primeira liga desde 2006/07; a liga parou por muito tempo depois da rodada 18 (greve, a AFC President's Cup do Nepal Police e "technical reasons"); Friends Club x New Road Team (2010-04-29): a linha de 29/04 ("2-3 [abandoned at 0-2 in 38' due to bad weather]") é o começo do jogo que foi completado em 30/04 ("2-3 [remaining 52']"): fica um jogo só, o de 30/04, com a data de 29/04; Friends Club x New Road Team: corrigido: suspenso em 29/04/2010 e completado em 30/04/2010: o jogo foi interrompido aos 38', com 0-2, pelo mau tempo, e os 52 minutos restantes foram jogados em 30/04 (RSSSF: "[remaining 52']"); o 2-3 é o placar final, e os autores são os da linha de 30/04; a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 27 pares: o mandante é só a designação da RSSSF (a liga é jogada no Dasharath, em Kathmandu: "all matches at Dasrath stadium", RSSSF 2004 e 2006/07); correção na página da RSSSF: Tribhuvan Army 1-2 APF (rodada 20): o segundo ";" dos autores é vírgula; o 1-2 dá um gol ao Army e dois ao APF, e o Ganesh Lawati e o Top Bahadur Bista marcaram pelo APF em outros jogos da página (rodada 3: "Ganesh Lawati 87"; rodada 18: "Top Bahadur Bista 90"); sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (Santosh Sahukhala, 19, no quadro da liga e no artigo da temporada); grafias do mesmo autor juntadas (mesmo clube e temporada): Bijaya Gurung = Bijay Gurung (Three Star Club); Chettan Ghimire = Chetan Ghimire (Nepal Police Club); Ganesh Lawoti = Ganesh Lawati (APF FC); Hari Mahatto = Hari Mahato (Tribhuvan Army Club); Ju Manu Rai = Jumanu Rai (Nepal Police Club); Lee Ji Hoon = Lee Jihon (Manang Marshyangdi Club); Nirajan Mall = Nirajan Malla (Sankata Club); Oh Suchg Hwang = Oh Suchg Hwan (Manang Marshyangdi Club); Pukar Gahadraj = Pukar Gahatraj (Friends Club); Ram Kumar Bishwas = Ram Kumar Biswas (Tribhuvan Army Club); Roshan Lamichane = Roshan Lamichhane (New Road Team); Santosh Sahukhala = Santosh Saukhala (Three Star Club); Santosh Shaukhala = Santosh Saukhala (Three Star Club); Shayan Mosavi = Shyam Mosavi (New Road Team); Shiva Choudhary = Shiva Chaudhary (Tribhuvan Army Club); Shyam Mosabi = Shyam Mosavi (New Road Team); Shyan Mosavi = Shyam Mosavi (New Road Team); Subash gurung = Subash Gurung (New Road Team); Tanka Bashnet = Tanka Basnet (Boys Union Club); Tanka Bashnyet = Tanka Basnet (Boys Union Club); Tashi Tshering = Tashi Tsering (Manang Marshyangdi Club)
- 2011: só a tabela final (RSSSF e Wikipédia, 18 clubes em turno único); Nepal Police e Manang Marshyangdi empataram em 44 pontos, e o título foi pelo saldo (47 x 35); os 8 primeiros foram à National League 2011/12; sem artilheiro (não há duas fontes que se conferem, D-75): a Wikipédia dá o Ju Manu Rai com 21 no quadro da liga e com 20 no artigo da temporada; nenhuma outra fonte
- 2012/13: primeira fase ("Regular Stage") com 16 clubes em turno único e Super League dos 8 primeiros, em turno único, com os números da primeira fase levados; os 3 últimos caíram; a tabela final da Super League da RSSSF não está na ordem dos pontos (Ranipokhari Corner Team (30 pontos) em 7º, Nepal Police Club (32 pontos) em 8º); a classificação segue os pontos, como a Wikipédia; sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (Santosh Sahukhala, 17); o blog nepali-football (05/2013) o chama só de "highest Nepali scorer"
- 2013/14: primeira fase ("Regular Stage") com 13 clubes em turno único e Super League dos 6 primeiros, em turno único, com os números da primeira fase levados; os 2 últimos caíram (o Ranipokhari perdeu 3 pontos por não jogar a Ncell Cup); Ranipokhari Corner Team: -3 ponto(s) na tabela da RSSSF
- 2018/19: anunciada com 16 clubes em turno e returno, foi jogada em turno único com os 14 de Kathmandu: os 4 dos distritos (Jhapa XI, Far Western FC, Jagadamba Lumbini FC e Morang FC) foram excluídos sem jogar; ninguém caiu (o último e o 13º perderam 2 e 1 pontos na temporada seguinte); o ogol tem os 91 jogos com os mesmos placares, mas dá aos jogos de cada rodada uma data só (62 datas diferentes: 60 com 1 ou 2 dias de diferença, e os 2 jogos da 1ª rodada jogados em 29 e 30/09 com a data do resto da rodada, 10/10); fica a data da RSSSF; sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (Afeez Olawale Oladipo, Bharat Khawas e Ranjit Dhimal, 7 cada); o national-football-teams dá 7 ao Bharat Khawas, mas não a lista
- 2019/20: 14 clubes em turno único; o Machhindra perdeu 1 ponto e o New Road Team 2 (13º e 14º de 2018/19); os 6 primeiros foram à National League; o ogol tem os 91 jogos com os mesmos placares, mas dá a todos os jogos de cada rodada a data do primeiro dela (66 datas diferentes, até 4 dias antes); fica a data da RSSSF; Machhindra FC: -1 ponto(s) na tabela da RSSSF; New Road Team: -2 ponto(s) na tabela da RSSSF
- 2021/22: 14 clubes em turno único, todos no Dasharath; o Nepal Army Club voltou ao nome Tribhuvan Army Club
- 2023: 14 clubes em turno e returno (2079/80 BS), de 3 de março a 10 de junho de 2023; a tabela é a do campo (11/06/2023), decisão do Guilherme de 23/12/2026: a RSSSF dá também a tabela de 18/06/2025, com o 3-0 dado ao Jawalakhel (o Jawalakhel 40 pontos, o Three Star rebaixado no lugar do APF), que a Wikipédia segue; a decisão foi revogada pelo Tribunal Superior de Patan em 25/02/2026, que mandou julgar de novo; o campeão (Church Boys United) não muda; o ogol dá outro placar em 3 jogos (Nepal Police 0-0 Tribhuvan Army, 21/04: ogol 1-0; Sankata 1-1 New Road Team, 10/06: ogol 0-0; Machhindra 3-1 Manang Marshyangdi, 10/06: ogol 0-1) e o resultado invertido em 3 (Three Star 1-0 Satdobato, 13/03; Friends 2-1 Jawalakhel, 14/03; APF 1-0 Tribhuvan Army, 15/03: o ogol dá a vitória ao outro clube); a matriz de resultados da Wikipédia confirma a RSSSF nos 6, e os placares da RSSSF fecham a tabela; em outros 18 jogos o ogol só põe o outro clube como mandante (todos os jogos no Dasharath; fica o mando da RSSSF); a matriz da Wikipédia dá Khumaltar 3-1 Tribhuvan Army no 1º turno (RSSSF e ogol Tribhuvan Army 2-3 Khumaltar, 15/04) e tem as duas casas de Khumaltar x Sankata do 2º turno diferentes (3-0 e 0-3; a RSSSF e o ogol 0-3, 04/06); a tabela da Wikipédia é a da decisão de 2025 (Jawalakhel 11-7-8, 40-32; Three Star 6-11-9, 17-19); fica a RSSSF

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Manang Marshyangdi Club: 8
- Nepal Police Club: 5
- New Road Team: 5
- Ranipokhari Corner Team: 5
- Three Star Club: 4
- Mahabir Club: 3
- Sankata Club: 3
- Deurali Club: 2
- Annapurna Club: 2
- Machhindra FC: 2
- Tribhuvan Army Club: 1
- Bidya Byama: 1
- Friends Union: 1
- Boys Union Club: 1
- Sunakhari Athletic Club: 1
- Church Boys United: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1954/55 | Mahabir Club | — |
| 1955/56 | Nepal Police Club | — |
| 1956/57 | Nepal Police Club | — |
| 1957/58 | Tribhuvan Army Club | — |
| 1960/61 | New Road Team | — |
| 1962/63 | New Road Team | — |
| 1963/64 | Bidya Byama | — |
| 1966/67 | Mahabir Club | — |
| 1967/68 | Friends Union | — |
| 1968/69 | Deurali Club | — |
| 1969/70 | Mahabir Club | — |
| 1970/71 | Deurali Club | — |
| 1971/72 | Ranipokhari Corner Team | — |
| 1972/73 | Ranipokhari Corner Team | — |
| 1974 | New Road Team | — |
| 1975 | Boys Union Club | — |
| 1976 | Sunakhari Athletic Club | — |
| 1977 | Annapurna Club | — |
| 1978 | New Road Team | — |
| 1979 | Ranipokhari Corner Team | — |
| 1980 | Sankata Club | — |
| 1981/82 | Ranipokhari Corner Team | New Road Team |
| 1982 | Annapurna Club | — |
| 1983 | Sankata Club | — |
| 1984 | Ranipokhari Corner Team | — |
| 1985 | Sankata Club | New Road Team |
| 1986 | Manang Marshyangdi Club | — |
| 1987 | Manang Marshyangdi Club | — |
| 1989 | Manang Marshyangdi Club | — |
| 1995 | New Road Team | — |
| 1997 | Three Star Club | New Road Team |
| 1998 | Three Star Club | — |
| 2000 | Manang Marshyangdi Club | Ranipokhari Corner Team |
| 2003 | Manang Marshyangdi Club | Nepal Police Club |
| 2004 | Three Star Club | Nepal Police Club |
| 2005/06 | Manang Marshyangdi Club | Three Star Club |
| 2006/07 | Nepal Police Club | Tribhuvan Army Club |
| 2010 | Nepal Police Club | Three Star Club |
| 2011 | Nepal Police Club | Manang Marshyangdi Club |
| 2012/13 | Three Star Club | Manang Marshyangdi Club |
| 2013/14 | Manang Marshyangdi Club | Machhindra FC |
| 2018/19 | Manang Marshyangdi Club | Sankata Club |
| 2019/20 | Machhindra FC | Tribhuvan Army Club |
| 2021/22 | Machhindra FC | Tribhuvan Army Club |
| 2023 | Church Boys United | Machhindra FC |

**Rebaixados marcados na classificação:** 23 em 12 edições (só onde a tabela publicada marca a queda); quem mais caiu: Brigade Boys Club (3), United Youth Club (2), Boudha FC (2), Saraswati Youth Club (2), Boys Union Club (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1997: Three Star Club -3
- 1997: Friends Club -7
- 2003: Nepal Police Club +1
- 2013/14: Ranipokhari Corner Team -3
- 2019/20: Machhindra FC -1
- 2019/20: New Road Team -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nep-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2010 · 1:** «[Santosh Nepali 2; Ganesh Lawoti 38; Top Bahadur Bista 68]» → «[Santosh Nepali 2; Ganesh Lawoti 38, Top Bahadur Bista 68]»: Tribhuvan Army 1-2 APF (rodada 20): o segundo ";" dos autores é vírgula; o 1-2 dá um gol ao Army e dois ao APF, e o Ganesh Lawati e o Top Bahadur Bista marcaram pelo APF em outros jogos da página (rodada 3: "Ganesh Lawati 87"; rodada 18: "Top Bahadur Bista 90")

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 5)

- **1997:** a tabela da RSSSF ("Kathmandu Martyr's Memorial League", página 1996/97) não fecha nos pontos de dois clubes: o Three Star tem 8-3-0 e 24 pontos (seriam 27 com 3 por vitória) e o Friends Club 7-1-3 e 15 pontos (seriam 22); os outros 10 fecham com 3 por vitória, e as somas de vitórias, derrotas e gols batem; ficam os números da RSSSF, com a diferença em ajuste_pontos (a causa não é conhecida)
- **2005/06:** a tabela da Wikipédia dá 46-46 de gols ao Friends Club (a RSSSF 27-46, que os 210 jogos da RSSSF confirmam; a soma dos gols pró da Wikipédia passa a soma dos gols contra em 19); fica a RSSSF
- **2018/19:** o ogol tem os 91 jogos com os mesmos placares, mas dá aos jogos de cada rodada uma data só (62 datas diferentes: 60 com 1 ou 2 dias de diferença, e os 2 jogos da 1ª rodada jogados em 29 e 30/09 com a data do resto da rodada, 10/10); fica a data da RSSSF
- **2019/20:** o ogol tem os 91 jogos com os mesmos placares, mas dá a todos os jogos de cada rodada a data do primeiro dela (66 datas diferentes, até 4 dias antes); fica a data da RSSSF
- **2023:** o ogol dá outro placar em 3 jogos (Nepal Police 0-0 Tribhuvan Army, 21/04: ogol 1-0; Sankata 1-1 New Road Team, 10/06: ogol 0-0; Machhindra 3-1 Manang Marshyangdi, 10/06: ogol 0-1) e o resultado invertido em 3 (Three Star 1-0 Satdobato, 13/03; Friends 2-1 Jawalakhel, 14/03; APF 1-0 Tribhuvan Army, 15/03: o ogol dá a vitória ao outro clube); a matriz de resultados da Wikipédia confirma a RSSSF nos 6, e os placares da RSSSF fecham a tabela; em outros 18 jogos o ogol só põe o outro clube como mandante (todos os jogos no Dasharath; fica o mando da RSSSF); a matriz da Wikipédia dá Khumaltar 3-1 Tribhuvan Army no 1º turno (RSSSF e ogol Tribhuvan Army 2-3 Khumaltar, 15/04) e tem as duas casas de Khumaltar x Sankata do 2º turno diferentes (3-0 e 0-3; a RSSSF e o ogol 0-3, 04/06); a tabela da Wikipédia é a da decisão de 2025 (Jawalakhel 11-7-8, 40-32; Three Star 6-11-9, 17-19); fica a RSSSF

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 1)

- **2010 · 2010-04-30 · Friends Club · New Road Team:** [data = 2010-04-29] suspenso em 29/04/2010 e completado em 30/04/2010: o jogo foi interrompido aos 38', com 0-2, pelo mau tempo, e os 52 minutos restantes foram jogados em 30/04 (RSSSF: "[remaining 52']"); o 2-3 é o placar final, e os autores são os da linha de 30/04

### Identidade dos clubes

Regras em `coleta/nep-1/clubes_nep.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga do Nepal: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são a lista de
campeões da RSSSF (nepalchamp.html, de 04/07/2026), a lista de datas de fundação da RSSSF (nepalfound.html, de
11/12/2025), as notas das páginas de temporada ("[*1] Mahendra Police Club were renamed Nepal Police Club", 2010), os
artigos dos clubes na Wikipédia em inglês (wikipedia/clubes/) e a lista de campeões do artigo da liga (en_a_division.txt).
As regras foram conferidas casando a tabela da RSSSF com os jogos, e com a tabela da Wikipédia pelos números.

Os casos (decisões do agente pela D-29 a):
- Nepal Police Club = Mahendra Police Club (até 2006/07) = "Police Force" (1955/56 e 1956/57): "[*1] Mahendra Police Club
  were renamed Nepal Police Club" (RSSSF 2010); "Nepal Police Club (Kathmandu) [founded as Mahendra Police Club]", 1952
  (lista de fundação); a Wikipédia liga a "Police Force" ao artigo do Nepal Police F.C. e conta os 5 títulos do clube
  (1955/56, 1956/57, 2006/07 com "(3)", 2010 e 2011). A lista de campeões da RSSSF conta a "Police Force" à parte (2) e
  o Nepal Police Club com 3: fica o time da polícia num clube só, a confirmar. A Nepal Police Force, o time da polícia,
  já ganhava o Ram Janaki, o torneio que deu origem à liga, por volta de 1950 (RSSSF).
- Tribhuvan Army Club = Nepal Army Club (2011 a 2019/20) = "Army XI" (1957/58): "Nepal Army Club (Kathmandu) [founded as
  Army XI Club; later called Tribhuvan Army Club]", 1951 (lista de fundação); "[*] Nepal Army Club reverted to their former
  name Tribhuvan Army Club" (RSSSF 2021/22); a Wikipédia liga o "Army XI" ao artigo do Nepal Army F.C. A lista de campeões
  da RSSSF conta o Army XI à parte (1), mas só lista o nome da época. Confirmado em 24/12/2026: a lista de fundação diz
  com todas as letras que o Nepal Army Club foi "founded as Army XI Club" (troca de nome, D-29 a 3). "Tribhuwan Army
  Club" (2006/07) é grafia.
- Sankata Club = Sankata Boys Sports Club = Sankata Boys Club (os títulos de 1980, 1983 e 1985) = SBSC Sankata (1985) =
  Sankata Kathmandu Mall Club (2010, "[*2] Sankata Boys Sports Club were renamed Sankata Kathmandu Mall Club") = "Sankata
  Badge SC" (2000, a tabela; nos jogos, "Sankata"); hoje Sankata FC (Wikipédia).
- APF FC = Nepal Armed Police Force Club (2010, 2011) = Nepal Armed Police Force Team (2012/13, 2013/14) = Nepal APF =
  Armed Police Force (2006/07) = Gyanendra APF Team (2005/06, "[APF = Armed Police Force]"): o time da Polícia Armada,
  "Armed Police Force Club (Kathmandu)", 2001 (lista de fundação; a Wikipédia dá 24/10/2001).
- Himalayan Sherpa Club = Yeti Himalayan Sherpa Club (2011 a 2013/14; o "Yeti" é o patrocínio, a Yeti Airlines): fundado em
  25/09/2006 (lista de fundação e Wikipédia).
- Madhyapur Youth Association = Iceberg Madhayapur Youth Association (2012/13; "Iceberg" é o patrocínio), de Thimi
  (Bhaktapur).
- Bansbari Club = Mahindra Bansbari Club/FC (2011, 2012/13; "Mahindra" é o patrocínio) = "Bansbari" (2000): "Mahindra
  Bansbari Club (Kathmandu)", 1980 (lista de fundação).
- Three Star Club = Nabil Three Star Club (2010; "Nabil" é o banco patrocinador) = "Three Star (Patan)" (1997).
- Friends Club = NIB Friends Club (2010; "NIB = Nepal Investment Bank"). O Friends Union, campeão de 1967/68, é outro
  clube: o Friends Club é de 16/05/1972 (lista de fundação e Wikipédia).
- Jawalakhel Youth Club = Samsung Jawalakhel Youth Club (2010).
- Machhindra FC = Machhindra Club (2010, 2011).
- Mahabir Club = Mahavir Club (2004).
- Saraswati Youth Club = Saraswoti Youth Club/YC = Saraswoti Club (2011): de Koteshwor, Kathmandu, 1977.
- Naxal Yuwa Mandal = Naxal Youth Alliance = Naxal YA (2003) = Naxal Yuwa (1997) = "Naxal" (2000): "Naxal Yuba Mandal
  (Kathmandu)", 1975 (lista de fundação); "Youth Alliance" é a tradução de "Yuwa Mandal".
- Ranipokhari Corner Team = Rani Pokhari (RCT) = RCT = Ranipokhari CT. O Annapurna Club, campeão de 1977 e 1982, fica à
  parte: a RSSSF e a Wikipédia contam os títulos dele separados (Annapurna 2, Ranipokhari 5 ou 6); o artigo da Wikipédia
  do Ranipokhari diz "also known as Annapurna Club R.C.T. (after merge with Annapurna Club)", sem data e sem fonte (a
  confirmar). Em 1985 o Annapurna foi o 3º e o Ranipokhari não aparece entre os 4 primeiros.
- Manang Marshyangdi Club = Manang Marsyangdi = Manang Marsyandi: um clube só (de Kathmandu; a lista de clubes atuais da
  Wikipédia o põe em Pokhara, para onde se mudou).
- Brigade Boys Club ≠ Boys Sports Club: a lista de fundação diz "Brigade Boys Club (Lalitpur) [founded as Boys Sport
  Club]", de 1987, mas o Boys Sports Club (Kathmandu, 1979) jogou a A-Division de 1985 a 2003 enquanto o Brigade Boys
  jogava a B-Division (2000: 3º da B, com o Boys Sports na A): são dois clubes.
- Boudha FC: o de 2005/06 e o de 2011 a 2012/13 são o mesmo (o mesmo nome, de Kathmandu). A lista de fundação dá 2011,
  mas o clube já existia: confirmado em 24/12/2026 pelo The Himalayan Times de 14/12/2008 ("Boudha FC promoted": "Boudha
  Football Club got promoted to the upper Division", "Boudha are back into the top flight after three years").
- FC Khumaltar = Khumaltar Youth Club (2023; "known until 2023 as Khumaltar Youth Club", Wikipédia).
- Os excluídos de 2018/19 sem jogos (Far Western, Jagadamba Lumbini, Jhapa XI, Morang FC) ficam fora do pacote.
Nome de exibição: o nome atual sem o patrocínio, com o "Club" ou o "FC" quando faz parte do nome ("Three Star Club",
"Friends Club", "Machhindra FC"). Nenhum nome existe no banco nem nos outros pacotes (conferido em 23/12/2026).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (província), país).
```

## 8. O que não deu para coletar

- **Fora do pacote:** os torneios de antes da liga (1934, 1947, o Ram Janaki de 1951); a National League (2011/12, 2015, 2026) e a Nepal Super League (2021, 2023, 2025); a B e a C Division; as copas (National League Cup, Tribhuvan Challenge Shield, Khukuri Gold Cup, Budha Subba Gold Cup, Aaha Rara Gold Cup e outras); a 2026/27 (começou em 18/12/2026).
- **Edições sem jogos:** 33 (1954/55, 1955/56, 1956/57, 1957/58, 1960/61, 1962/63, 1963/64, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981/82, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1995, 1997, 1998, 2011).
- **Edições sem jogos** (33): 1954/55, 1955/56, 1956/57, 1957/58, 1960/61, 1962/63, 1963/64, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981/82, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1995, 1997, 1998, 2011.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Autores dos gols de 2005/06 a 2023: só nos relatos de jornal jogo a jogo (Kathmandu Post, Himalayan Times, ANFA); o ogol não os tem. As datas de 2000 fecharam por falta de prova em 30/12.
- 2023: o caso Jawalakhel x Three Star (3-0 dado em 2025, revogado pelo Tribunal de Patan em 25/02/2026) foi mandado julgar de novo pela ANFA. Se sair decisão nova, rever o placar e a tabela (explicacoes.CAMPO).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/nep-1.md`):

- NEP1-001 (baixa) B saída sem marca (rebaixado por prova indireta) — 2000: RSSSF nepal00: o B-Division de 2000 tem o Galaxian Club "Promoted" (a liga segue com 12); nepal03: o Bansbari joga a 2ª divisão em 2003 ("7.Bansbari Club ... Relegated", da B para a C). A página de 2000 não escreve "Rele
- NEP1-002 (baixa) D artilheiro empatado — 2021/22: ANFA (the-anfa.com/news-detail/1472, a fonte da coleta): o prêmio ao Jamoul Anthony Francois, "empatado com o Messouke Oloumou em 7", dado por ter marcado em menos tempo: o critério do prêmio não é o do artilheiro; nas o

## 10. Arquivos e comandos

Código em `coleta/nep-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga do Nepal ("liga-nepal", id 2036) para data/coleta/nep-1/ogol/: a página da competição, o |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Nepal para data/coleta/nep-1/rsssf/: a lista de campeões (nepalchamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/nep-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da liga do Nepal (a Martyr's Memorial A-Division League, a liga de Kathmandu). |
| `clubes_nep.py` | Clubes da liga do Nepal: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade. |
| `explicacoes.py` | Correções e casos especiais da liga do Nepal, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Nepal, já com o nome de exibição dos clubes (clubes_nep.py). |
| `importar.py` | Monta o pacote do Campeonato Nepalês (nep-1) em data/coleta/nep-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Nepal (data/coleta/nep-1/rsssf/, pasta tablesn/ da RSSSF). |
| `parte2.py` | As edições em fases da liga do Nepal: 2004, 2012/13 e 2013/14, a primeira fase e a Super League com os pontos levados. |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/nep-1.md) a partir do pacote e de data/coleta/nep-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final dos artigos de temporada da Wikipédia em inglês (data/coleta/nep-1/wikipedia/temporadas/), pelo módulo |

- Fontes baixadas: `data/coleta/nep-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-nep-1/`.
- Pacote: `data/coleta/nep-1/pacote/`; relatório: `docs/coleta/nep-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nep-1/baixar_ogol.py
python coleta/nep-1/baixar_rsssf.py
python coleta/nep-1/baixar_wikipedia.py
python coleta/nep-1/importar.py
python coleta/nep-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py nep-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

