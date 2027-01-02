# Campeonato Afegão (`afg-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/afg-1/pacote/`, do código `coleta/afg-1/` e do relatório `docs/coleta/afg-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 37, de 1946 a 2026; 20 sem jogos.
- **Jogos:** 481 (481 com placar); **gols:** 1668; **gols com autor:** 221 (13%); **cartões:** 0.
- **Clubes:** 48; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 37 edições; **tabelas publicadas guardadas para conferência:** 139 linhas.
- **No banco:** sim; **último commit do pacote:** fd110e04.
- **Observação da competição:** a liga da cidade de Cabul (1946 a 2011, a 1ª divisão de fato, só nos anos com campeão conhecido; quase sempre só o campeão), a Afghan Premier League (2012 a 2020, as 8 franquias regionais, em grupos e mata-mata) e a Afghanistan Champions League (2021 em diante; 2023 não houve)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 37. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira de campeões da RSSSF (`afghchamp.html`, de Hans Schöggl e Neil Morrison, atualizada em 12/11/2026), em três blocos: a liga da cidade de Cabul (a "Kabul City League", a 1ª divisão de fato de 1946 a 2011, só nos 22 anos com campeão conhecido), a Afghan Premier League (2012 a 2020, as 8 franquias regionais) e a Afghanistan Champions League (2021 em diante). Títulos: Ariana de Cabul 10, Shaheen Asmayee 5, Ordu de Cabul 4, Toofan Harirod 3, National Guard 2, Feruzi 2, Sorkh Poshan 2, Attack Energy 2, Abu Muslim 2, Karlappan 1, Maiwand de Cabul 1, Seramiasht 1, Big Bear 1, De Spin Ghar Bazan 1.

**Fontes:** RSSSF (`data/coleta/afg-1/rsssf/`, pasta `tablesa/`: a lista de campeões, as 20 páginas de temporada que ela liga e as 5 que só as páginas ligam; a temporada sai do título: `afgh2025.html` é a 2024/25, `afgh2026.html` a 2025 e `afgh2026b.html` a 2026); ogol (competição "liga-afeganistao", id 2291, jogos de 2012 a 2020 e de 2022; sem 2021 nem de 2024 em diante; em 2016 e 2017 só o mata-mata; `data/coleta/afg-1/ogol/` e `data/cache/ogol-afg-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela de 2007, de 2012 a 2020, de 2022 e de 2024 a 2025, as caixas de jogo de 2012 a 2018 (em 2016 e 2017 só o mata-mata), de 2020, de 2022 e de 2024, com autores em parte de 2012, 2014, 2015, 2020 e 2024, e a matriz de 2024/25; o artigo da liga com a lista de campeões e vices da ACL; os artigos dos clubes, em `data/coleta/afg-1/wikipedia/clubes/`). 2021 e 2026 não têm artigo.

**Clubes:** 48, todos do Afeganistão (país novo: AFG). Nome sem "FC"/"Club" e sem patrocinador; com a cidade quando o nome já existe no banco ou em outro clube da liga (Ariana de Cabul, Ordu de Cabul, Pamir de Cabul, Pas de Cabul, Maiwand de Cabul, Maiwand de Helmand, Arman de Cabul, Jawanan de Laghman). Identidade pela regra D-29 a (motivos no `coleta/afg-1/clubes_afg.py`): Feruzi = Kabul Bank FC; Ordu de Cabul = Urdo (2006); Seramiasht = Red Crescent Society (2003) = Sarmiyasht (2007); Maiwand de Cabul = Maiwand CSC; Shiva = Shiwa (1984; a confirmar); Sorkh Poshan = Sorkh Poshan Khafi; Maiwand de Helmand = Esmat Laghmani (2021); Toofan Herat = Sarrafan (à parte do Toofan Harirod da APL; a confirmar); Ariana Khost à parte do Ariana de Cabul; Khadim = MGM Khadim; Wahidy = Jawanan Wahidy; Jawanan Perozi = Perozi Kabul. As 8 franquias da APL (2012) não têm ligação com os clubes de Cabul nem com os da ACL.

**Regras:** placar oficial; jogos anulados fora (2013: 1; 2024/25: 9); resultados sem placar ("-", 2021) fora dos jogos, na observação; prorrogação e pênaltis do mata-mata da APL ("[aet, 7-8 pen]"). Jogos: a RSSSF (com a data; a 2024/25 de dezembro a janeiro; o dia com "?" fica, com "data incerta (a página: 25/03?)", D-246). Todos os jogos da APL e da ACL de 2025 e 2026 em Cabul (o mandante é só a designação; a RSSSF e o ogol trocam o mando de alguns jogos). Classificação: a tabela final da RSSSF (2007 e ACL); na APL, o mata-mata e depois os eliminados na fase de grupos pelos pontos dela, saldo e gols pró (D-263), com os números da fase de grupos (sem disputa do 3º, os semifinalistas pela campanha toda, D-295); em 1984 o pódio; nas outras da liga de Cabul e em 2021 o campeão (e o vice), com os rebaixados de 2021 sem posição. Pontos por vitória: 3. Artilheiro: só com duas fontes que se conferem (D-75): nenhum (ver `explicacoes.SEM_ARTILHEIRO`). As grafias do mesmo autor no mesmo clube e temporada ficam juntas (`explicacoes.NOME_JOGADOR`).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 14.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (23): 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1983, 1984, 1995, 1997/98, 2003, 2004, 2005, 2006, 2007, 2009, 2010, 2011, 2021.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 2 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 6 | 1 | 100% | 0% | 0% | 0% | 100% | 0% | 0% | 0.0 |
| 2010s | 10 | 138 | 100% | 59% | 54% | 0% | 100% | 0% | 18% | 0.0 |
| 2020s | 7 | 342 | 100% | 13% | 94% | 0% | 44% | 0% | 12% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1946 a 1983:  clubes
- 1984: 13 clubes
- 1995 a 2006:  clubes
- 2007: 12 clubes
- 2009 a 2011:  clubes
- 2012 a 2020: 8 clubes
- 2021 a 2024: 12 clubes
- 2024/25: 11 clubes
- 2025 a 2026: 10 clubes

**Pontos por vitória:**

- 1946 a 2006: 
- 2007: 3
- 2009 a 2011: 
- 2012 a 2026: 3

**Nome oficial:**

- 1946 a 2006: Kabul City League <ano>
- 2007 a 2011: Kabul Premier League <ano>
- 2012 a 2020: Afghan Premier League <ano>
- 2021 a 2026: Afghanistan Champions League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1946 a 1983: pontos corridos (sem a tabela: só o campeão)
- 1984: pontos corridos, 13 clubes (só os 3 primeiros)
- 1995 a 2005: pontos corridos (sem a tabela: só o campeão)
- 2006: primeira fase em 2 grupos (só o campeão e 1 jogo)
- 2007: pontos corridos, 12 clubes, turno único (só a tabela final, sem os jogos)
- 2009: pontos corridos (sem a tabela: só o campeão)
- 2010: pontos corridos (só o campeão e 2 jogos)
- 2011: pontos corridos (sem a tabela: só o campeão)
- 2012: primeira fase (2 grupos de 4, turno único), semifinais em jogo único, disputa do 3º lugar, final
- 2013 a 2017: primeira fase (2 grupos de 4, turno único), semifinais em ida e volta, disputa do 3º lugar, final
- 2018 a 2020: primeira fase (2 grupos de 4, turno único), semifinais em jogo único, final
- 2021: pontos corridos, 12 clubes (só o campeão, o vice e 5 jogos)
- 2022 a 2024: pontos corridos, 12 clubes, turno único
- 2024/25: pontos corridos, 11 clubes, turno único
- 2025: pontos corridos, 10 clubes, turno único
- 2026: pontos corridos, 10 clubes, dois turnos

**Fases e grupos de cada edição com mais de uma fase:**

- 2012: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 37 edições

**Observações das edições:**

- 1946: a liga da cidade de Cabul ("Kabul City League", 12 clubes), criada em 1946, a primeira liga de clubes do país; só o campeão (lista da RSSSF, de fonte secundária: [Grü 07])
- 1955: só o campeão; de 1956 a 1982 não há campeão conhecido ("temporarily no championship played but resumed in 1970/71", RSSSF) e não há edição
- 1983: só o campeão (lista da RSSSF)
- 1984: "1984 Championship", no estádio nacional, de 27 de maio ao fim de junho, com 13 clubes ("a mixture of state organizations and 'free' clubs"); a RSSSF só tem os 3 primeiros (fonte: Kabul New Times); de 1985 a 1994 não há campeão conhecido e não há edição
- 1995: só o campeão ("Champions 1995: Karlappan", RSSSF); 1996 não tem campeão conhecido e não tem edição
- 1997/98: só o campeão: o Maiwand CSC ("1376 (1997/98) Maiwand CSC won Kabul City League", RSSSF, dos dados do próprio clube); a RSSSF anota que "Pamir Kabul FC claim to have won 5 consecutive titles between 1997 and 2001" (wikipedia page on Pamir Kabul FC): de 1999 a 2002 não há campeão conhecido ("not known") e não há edição; fica o Maiwand CSC, da RSSSF
- 2003: só o campeão: o "Red Crescent Society" da RSSSF é o Seramiasht (o clube do Crescente Vermelho afegão; "In 2003, the team won the Kabul A Division Football League", Wikipédia)
- 2004: só o campeão (lista da RSSSF; o artigo do Ordu na Wikipédia conta os títulos de 2004, 2005 e 2006)
- 2005: só o campeão; a página da RSSSF de 2005 só tem o "Kabul Tournament", um torneio de seleção ("trials for picking a new Kabul football team"), que não entra
- 2006: a "Kabul League" em dois grupos; a RSSSF só tem um jogo do grupo B e o topo dos grupos em 25 de junho (grupo A: Urdo, Sanayi, Shoa; grupo B: Kabul Bank, Maiwand, Solh) e o campeão ("Champions: Ordu (presumably identical to Urdo)")
- 2007: a Kabul Premier League, criada pela federação com os 12 melhores clubes da A-Division de Cabul; início em 7 de junho, todos os jogos no Ghazi Stadium; a RSSSF tem a tabela final (fonte: AFF), sem os jogos; ela anota "2 more losses than wins; apparently one match awarded against both clubs" (47 vitórias e 49 derrotas); 2008 não foi disputada e não tem edição
- 2009: só o campeão; a RSSSF só tem o topo da tabela em 8 de julho (Kabul Bank FC: 5 jogos, 5 vitórias, 15 pontos)
- 2010: o Kabul "A" League; a RSSSF só tem 2 jogos do campeão (rodadas 1 e 2); a lista de campeões dá "Feruzi FC [formerly Kabul Bank FC]"
- 2011: só o campeão; a página da RSSSF de 2011 não tem a liga de Cabul (só o Inter-zone Soccer Trophy e torneios regionais); de 2012 em diante a liga de Cabul é regional e fica fora (a 1ª divisão é a Afghan Premier League)
- 2012: primeira Afghan Premier League ("Roshan Afghan Premier League"), com as 8 franquias regionais criadas para ela (os jogadores escolhidos num programa de televisão, "Maidan-e-Sabz"); todos os jogos no estádio da federação, em Cabul; autores dos gols de 2 jogo(s) pelas caixas de jogo da Wikipédia (13 gols); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; Grupo 1: De Maiwand Atalan à frente de De Spin Ghar Bazan com os mesmos 7 pontos (pelo saldo de gols); Grupo 2: Oqaban Hindukush à frente de Mawjhai Amu com 1 ponto cada (pelo saldo de gols); sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2012 Afghan Premier League, quadro: Hamidullah Karimi, 9); nenhuma 2ª fonte
- 2013: o Shaheen Asmayee 3-1 Oqaban Hindukush de 23/08 foi anulado ("annulled as both clubs fielded ineligible players") e jogado de novo em 23/09 (1-1): fica só o jogo de novo; a tabela da Wikipédia dá 0-2-1 ao Mawjhai Amu no grupo 1 (com 1 ponto: a soma não fecha) e 8-2 de gols ao Oqaban Hindukush no grupo 2; a RSSSF dá 0-1-2 e 8-3, que os jogos confirmam (Simorgh 2-2 Mawjhai, Toofan 3-0 Mawjhai, Mawjhai 1-2 Spinghar; Shaheen 1-1 Oqaban, Maiwand 1-2 Oqaban, Abasin 1-5 Oqaban); o ogol dá Simorgh Alborz 12-0 Mawjhai Amu (29/08; a RSSSF e a caixa da Wikipédia 2-2, que fecha a tabela) e só tem o Shaheen 3-1 Oqaban anulado de 23/08, sem o jogo de novo de 23/09; fica a RSSSF; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; Grupo 2: Oqaban Hindukush à frente de Shaheen Asmayee com os mesmos 7 pontos (pelo saldo de gols); fora dos jogos (anulado): 2013-08-23 Shaheen Asmayee 3-1 Oqaban Hindukush (RSSSF: "annulled as both clubs fielded ineligible players"); correção na página da RSSSF: grupo 1: a tabela dá "4." ao De Spinghar Bazan (3 pontos) e "3." ao Mawjhai Amu (1 ponto), nessa ordem; pelos pontos e pela Wikipédia o De Spinghar Bazan é o 3º e o Mawjhai Amu o 4º; correção na página da RSSSF: grupo 1: a outra metade da troca das posições; sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2013 Afghan Premier League, quadro: Hamidullah Karimi e Hashmatullah Barakzai, 7 cada); nenhuma 2ª fonte
- 2014: a caixa de jogo e a tabela da Wikipédia dão Toofan Harirod 0-2 De Maiwand Atalan (11/09); a RSSSF e o ogol dão 0-1, que fecha a tabela da RSSSF; a Wikipédia também dá 10 gols sofridos ao Mawjhai Amu (a RSSSF 9, que os jogos confirmam: Oqaban 5-2, Shaheen 4-2 e 2-0 no Abasin); fica a RSSSF; autores dos gols de 7 jogo(s) pelas caixas de jogo da Wikipédia (33 gols); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2014 Afghan Premier League, quadro: M. Riza Rizayee, 6); nenhuma 2ª fonte
- 2015: a tabela da Wikipédia dá 2-1-0 ao Mawjhai Amu e 1-1-2 em 3 jogos ao Oqaban Hindukush no grupo A, e 2 pontos ao Simorgh Alborz (1-0-2) no grupo B (as somas não fecham); a RSSSF dá 1-1-1, 1-1-1 e 3 pontos, que os jogos (os mesmos 18 placares no ogol e nas caixas da Wikipédia) confirmam; fica a RSSSF; autores dos gols de 13 jogo(s) pelas caixas de jogo da Wikipédia (34 gols); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; Grupo A: Mawjhai Amu à frente de Oqaban Hindukush com os mesmos 4 pontos (pelo saldo de gols); Grupo B: De Maiwand Atalan à frente de Toofan Harirod com os mesmos 4 pontos (pelo saldo de gols); sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2015 Afghan Premier League, quadro: Mustafa Afshar, 5); nenhuma 2ª fonte; grafias do mesmo autor juntadas (mesmo clube e temporada): Faqeer Husain Himati = Faqeer Hussain Himati (De Spin Ghar Bazan)
- 2016: grupo A: De Maiwand Atalan, Shaheen Asmayee e Toofan Harirod com 6 pontos; "De Maiwand Atalan second thanks to head-to-head tie-breaker" (RSSSF); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; Grupo A: Shaheen Asmayee à frente de De Maiwand Atalan com os mesmos 6 pontos (pelo saldo de gols); Grupo A: De Maiwand Atalan à frente de Toofan Harirod com os mesmos 6 pontos; Grupo B: Simorgh Alborz à frente de Oqaban Hindukush com os mesmos 4 pontos (pelo saldo de gols)
- 2017: classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; Grupo A: Shaheen Asmayee à frente de De Spin Ghar Bazan com os mesmos 6 pontos (pelos gols pró); Grupo A: Oqaban Hindukush à frente de Mawjhai Amu com os mesmos 3 pontos (pelo saldo de gols)
- 2018: sem disputa do 3º lugar: os semifinalistas eliminados ficam em 3º e 4º pela campanha toda (a fase de grupos e a semifinal; D-295: pontos, saldo, gols pró); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos
- 2019: sem disputa do 3º lugar: os semifinalistas eliminados ficam em 3º e 4º pela campanha toda (a fase de grupos e a semifinal; D-295: pontos, saldo, gols pró); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; Grupo 1: Mawjhai Amu à frente de De Maiwand Atalan com 1 ponto cada (pelo saldo de gols)
- 2020: a última Afghan Premier League ("discontinued after 2020", RSSSF); autores dos gols de 14 jogo(s) pelas caixas de jogo da Wikipédia (42 gols); sem disputa do 3º lugar: os semifinalistas eliminados ficam em 3º e 4º pela campanha toda (a fase de grupos e a semifinal; D-295: pontos, saldo, gols pró); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos; Grupo B: De Maiwand Atalan à frente de Oqaban Hindukush com os mesmos 2 pontos (pelo saldo de gols); sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2020 Afghan Premier League, quadro: Javid Mirzad e Mostafa Rezaei, 3 cada); nenhuma 2ª fonte
- 2021: primeira Afghanistan Champions League, de 23 de março a 20 de agosto, em Cabul, Balkh e Herat, com 12 clubes de 6 zonas (Atalan Club, Jabal Siraj, Jawanan, Istiqlal, Sorkh Poshan, Esmat Laghmani, Abu Muslim, Mawj Sahel, Aino Mina, Khadim FC, Wahidy, Khurasan FC); a RSSSF só tem 8 jogos (5 com placar) e o campeão (Sorkh Poshan, "aka Red Army"); o vice (Istiqlal) é o da lista da Wikipédia; rebaixados: Jabal Siraj e Jawanan (Laghman); a classificação só tem o campeão e o vice; sem placar na RSSSF, fora dos jogos: Istiqlal x Jabal Siraj (2021-03-28); sem placar na RSSSF, fora dos jogos: Mawj Sahel x Wahidy (2021-04-04); sem placar na RSSSF, fora dos jogos: Maiwand de Helmand x Sorkh Poshan (2021-04-14)
- 2022: o Esmat Laghmani de 2021 joga como Maiwand FC ("apparently renamed", RSSSF); Mawj Sahel à frente de Maiwand de Helmand com os mesmos 17 pontos (pelo saldo de gols); Sorkh Poshan à frente de Istiqlal com os mesmos 12 pontos (pelo saldo de gols)
- 2024: autores dos gols de 30 jogo(s) pelas caixas de jogo da Wikipédia (97 gols); Sarsabz Yashlar à frente de Istiqlal com os mesmos 15 pontos (pelo saldo de gols); grafias do mesmo autor juntadas (mesmo clube e temporada): Abdul Ali Wahedi = Abdul Ali Wahidi (Adalat); Esmat Hadfmand = Esmat Hadafmand (Mawj Sahel)
- 2024/25: de 6 de dezembro de 2024 a 7 de janeiro de 2025; o MGM Khadim foi excluído depois da 9ª rodada ("failing to show for their match in round 10") e todos os seus resultados foram anulados (RSSSF: "all their results were annulled"): os 9 jogos dele ficam fora e a tabela tem 11 clubes com 10 jogos cada; o Khadim tinha 9 jogos, 0-4-5, 8-20, 4 pontos; a Wikipédia conta que o Attack Energy acusou o Abu Muslim de combinar o 8-0 contra o Adalat (os dois clubes do mesmo dono), a federação manteve o título e o Attack Energy se dissolveu em janeiro de 2025; a matriz de resultados da Wikipédia (de um turno, com cada par numa casa só) dá 1-2 no Jawanan Perozi x Abu Muslim de 30/12 (a RSSSF 2-3) e põe o Adalat 2-3 Khurasan de 07/01 na casa do Khurasan; a tabela da Wikipédia é igual à da RSSSF, que fecha com os jogos da RSSSF; fica a RSSSF; 9 jogos anulados fora dos jogos: 2024-12-07 Khadim 1-3 Abu Muslim; 2024-12-09 Sorkh Poshan 0-0 Khadim; 2024-12-12 Khadim 0-3 Mawj Sahel; 2024-12-15 Istiqlal 3-3 Khadim; 2024-12-19 Khadim 0-1 Khurasan; 2024-12-22 Sarsabz Yashlar 1-1 Khadim; 2024-12-26 Khadim 2-2 Toofan Herat; 2024-12-29 Khadim 1-2 Aino Mina; 2025-01-01 Khadim 0-5 Adalat; Abu Muslim à frente de Attack Energy com os mesmos 28 pontos (pelo saldo de gols); Toofan Herat à frente de Khurasan com os mesmos 12 pontos (pelo saldo de gols); Aino Mina à frente de Jawanan Perozi com os mesmos 8 pontos (pelo saldo de gols); sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2024–25 Afghanistan Champions League, quadro: Farhad Alizada, Sorkh Poshan, 18); nenhuma 2ª fonte
- 2025: todos os jogos em Cabul, de 22 de novembro a 18 de dezembro de 2025 (a "2025–26" da Wikipédia); "Arman FC were admitted for unknown reasons, whereas three clubs which had qualified to enter did not: Attack Energy FC (Herat), Mawj Sahel (Takhar) and promoted side Piruzi (Kunduz)" (RSSSF); a tabela da Wikipédia dá 10-11 de gols ao Khurasan (a RSSSF 9-10, que os 9 jogos da RSSSF confirmam); fica a RSSSF; Istiqlal à frente de Sarsabz Yashlar com os mesmos 8 pontos (pelo confronto direto, RSSSF: "[3-1]" e "[1-3]"); sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2025 Afghanistan Champions League, quadro: Farhad Alizada, Abu Muslim, 9); nenhuma 2ª fonte
- 2026: dois turnos, de 10 de setembro a 16 de novembro, no estádio da federação, em Cabul; o Sarrafan joga como Toofan Herat ("Sarrafan were renamed Toofan Herat", RSSSF); Arman de Cabul à frente de Ariana Khost com os mesmos 25 pontos (o confronto direto empatado, RSSSF: "[2 1 0 1 3-3 3]" para os dois, e à frente pelo saldo de gols)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Ariana de Cabul: 10
- Shaheen Asmayee: 5
- Ordu de Cabul: 4
- Toofan Harirod: 3
- National Guard: 2
- Feruzi: 2
- Sorkh Poshan: 2
- Attack Energy: 2
- Abu Muslim: 2
- Karlappan: 1
- Maiwand de Cabul: 1
- Seramiasht: 1
- Big Bear: 1
- De Spin Ghar Bazan: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1946 | Ariana de Cabul | — |
| 1947 | Ariana de Cabul | — |
| 1948 | Ariana de Cabul | — |
| 1949 | Ariana de Cabul | — |
| 1950 | Ariana de Cabul | — |
| 1951 | Ariana de Cabul | — |
| 1952 | Ariana de Cabul | — |
| 1953 | Ariana de Cabul | — |
| 1954 | Ariana de Cabul | — |
| 1955 | Ariana de Cabul | — |
| 1983 | National Guard | — |
| 1984 | National Guard | Shiva |
| 1995 | Karlappan | — |
| 1997/98 | Maiwand de Cabul | — |
| 2003 | Seramiasht | — |
| 2004 | Ordu de Cabul | — |
| 2005 | Ordu de Cabul | — |
| 2006 | Ordu de Cabul | — |
| 2007 | Ordu de Cabul | Feruzi |
| 2009 | Feruzi | — |
| 2010 | Feruzi | — |
| 2011 | Big Bear | — |
| 2012 | Toofan Harirod | Simorgh Alborz |
| 2013 | Shaheen Asmayee | Simorgh Alborz |
| 2014 | Shaheen Asmayee | Oqaban Hindukush |
| 2015 | De Spin Ghar Bazan | Shaheen Asmayee |
| 2016 | Shaheen Asmayee | De Maiwand Atalan |
| 2017 | Shaheen Asmayee | De Maiwand Atalan |
| 2018 | Toofan Harirod | Shaheen Asmayee |
| 2019 | Toofan Harirod | Shaheen Asmayee |
| 2020 | Shaheen Asmayee | Simorgh Alborz |
| 2021 | Sorkh Poshan | Istiqlal |
| 2022 | Attack Energy | Abu Muslim |
| 2024 | Attack Energy | Sorkh Poshan |
| 2024/25 | Abu Muslim | Attack Energy |
| 2025 | Abu Muslim | Sorkh Poshan |
| 2026 | Sorkh Poshan | Abu Muslim |

**Rebaixados marcados na classificação:** 11 em 6 edições (só onde a tabela publicada marca a queda); quem mais caiu: Jabal Siraj (1), Jawanan de Laghman (1), Azadi (1), Atalan (1), Maiwand de Helmand (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/afg-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **2013 · 1:** «4.De Spinghar Bazan FC» → «3.De Spinghar Bazan FC»: grupo 1: a tabela dá "4." ao De Spinghar Bazan (3 pontos) e "3." ao Mawjhai Amu (1 ponto), nessa ordem; pelos pontos e pela Wikipédia o De Spinghar Bazan é o 3º e o Mawjhai Amu o 4º
- **2013 · 2:** «3.Mawjhai Amu FC» → «4.Mawjhai Amu FC»: grupo 1: a outra metade da troca das posições

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 5)

- **2013:** a tabela da Wikipédia dá 0-2-1 ao Mawjhai Amu no grupo 1 (com 1 ponto: a soma não fecha) e 8-2 de gols ao Oqaban Hindukush no grupo 2; a RSSSF dá 0-1-2 e 8-3, que os jogos confirmam (Simorgh 2-2 Mawjhai, Toofan 3-0 Mawjhai, Mawjhai 1-2 Spinghar; Shaheen 1-1 Oqaban, Maiwand 1-2 Oqaban, Abasin 1-5 Oqaban); o ogol dá Simorgh Alborz 12-0 Mawjhai Amu (29/08; a RSSSF e a caixa da Wikipédia 2-2, que fecha a tabela) e só tem o Shaheen 3-1 Oqaban anulado de 23/08, sem o jogo de novo de 23/09; fica a RSSSF
- **2014:** a caixa de jogo e a tabela da Wikipédia dão Toofan Harirod 0-2 De Maiwand Atalan (11/09); a RSSSF e o ogol dão 0-1, que fecha a tabela da RSSSF; a Wikipédia também dá 10 gols sofridos ao Mawjhai Amu (a RSSSF 9, que os jogos confirmam: Oqaban 5-2, Shaheen 4-2 e 2-0 no Abasin); fica a RSSSF
- **2015:** a tabela da Wikipédia dá 2-1-0 ao Mawjhai Amu e 1-1-2 em 3 jogos ao Oqaban Hindukush no grupo A, e 2 pontos ao Simorgh Alborz (1-0-2) no grupo B (as somas não fecham); a RSSSF dá 1-1-1, 1-1-1 e 3 pontos, que os jogos (os mesmos 18 placares no ogol e nas caixas da Wikipédia) confirmam; fica a RSSSF
- **2024/25:** a matriz de resultados da Wikipédia (de um turno, com cada par numa casa só) dá 1-2 no Jawanan Perozi x Abu Muslim de 30/12 (a RSSSF 2-3) e põe o Adalat 2-3 Khurasan de 07/01 na casa do Khurasan; a tabela da Wikipédia é igual à da RSSSF, que fecha com os jogos da RSSSF; fica a RSSSF
- **2025:** a tabela da Wikipédia dá 10-11 de gols ao Khurasan (a RSSSF 9-10, que os 9 jogos da RSSSF confirmam); fica a RSSSF

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 2)

- **2013 · 2013-10-06 · Toofan Harirod · Shaheen Asmayee:** [mandante = Shaheen Asmayee, visitante = Toofan Harirod, gm = 3, gv = 0] ida e volta nas semifinais, todos os jogos no estádio de Cabul: a RSSSF e a Wikipédia repetem no jogo de volta o mandante do jogo de ida; o ogol dá o mando trocado, como em todas as outras semifinais de ida e volta (2014 a 2017) (Shaheen Asmayee 3-0 Toofan Harirod, 06/10/2013)
- **2013 · 2013-10-07 · Oqaban Hindukush · Simorgh Alborz:** [mandante = Simorgh Alborz, visitante = Oqaban Hindukush, gm = 3, gv = 1] ida e volta nas semifinais, todos os jogos no estádio de Cabul: a RSSSF e a Wikipédia repetem no jogo de volta o mandante do jogo de ida; o ogol dá o mando trocado, como em todas as outras semifinais de ida e volta (2014 a 2017) (Simorgh Alborz 3-1 Oqaban Hindukush, 07/10/2013, com prorrogação)

### Identidade dos clubes

Regras em `coleta/afg-1/clubes_afg.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga do Afeganistão: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são as notas
da RSSSF (lista de campeões afghchamp.html e as páginas das temporadas) e os artigos dos clubes na Wikipédia em inglês
(data/coleta/afg-1/wikipedia/clubes/). As regras foram conferidas casando a tabela da RSSSF com os jogos e com a tabela
da Wikipédia pelos números (todas as linhas das tabelas de 2007, 2012 a 2020, 2022 e 2024 a 2025 casam).

São três ligas, sem clube em comum:
1) A liga de Cabul (1946 a 2011): clubes da capital.
- Feruzi = Kabul Bank FC (2006, 2007, 2009, 2010): "Feruzi FC [formerly Kabul Bank FC]" (RSSSF, lista de campeões de
  2010); o artigo da Wikipédia ("Ferozi Football Club, formerly known as Kabul Bank FC") conta o 2º lugar de 2007 e os
  títulos de 2009 e 2010. Nome de exibição: Feruzi (a grafia da RSSSF).
- Ordu de Cabul = Urdo (2006) = Ordu Kabul FC (2007): "Ordu (presumably identical to Urdo)" (RSSSF 2006); o artigo da
  Wikipédia ("Ordu Football Club ... associated with the Afghan Army") conta os títulos de 2004, 2005 e 2006. Com a
  cidade porque há o Orduspor e o Altınordu (Turquia) no banco.
- Seramiasht = Red Crescent Society (2003) = Sarmiyasht Kabul FC (2007): "Seramiasht Football Club ... associated with
  the Afghan Red Crescent Society. In 2003, the team won the Kabul A Division Football League" (Wikipédia); "Sre
  Miasht" é "crescente vermelho" em pashto. Troca de nome na mesma cidade.
- Maiwand de Cabul = Maiwand CSC (1997/98) = Maiwand (2006) = Maiwand Kabul FC (2007): o Maiwand Cultural Sports Club,
  fundado em 1969/70 em Chindawol, Cabul (RSSSF afgh-maiwand.html; Wikipédia: "won the league title in 1376 SH
  (1997-98)", "In June 2006, Maiwand was listed second in Group B"). Com a cidade: há o De Maiwand Atalan (franquia da
  APL de Kandahar) e o Maiwand de Helmand (ACL), outros clubes.
- Ariana de Cabul: o Ariana dos 10 títulos de 1946 a 1955 ("Ariana Kabul FC", fundado em 1941, Wikipédia). Com a cidade:
  há o AS Ariana (Tunísia) no banco e o Ariana Khost (ACL 2026), outro clube.
- Pamir de Cabul = Pamir Kabul FC (2007) = Pamir FC (2010) (Wikipédia: "Pamir Kabul Football Club", fundado em
  1968/69). Com a cidade: há o Pamir Dushanbe (Tajiquistão). A pretensão do Pamir aos títulos de 1997 a 2001 fica na
  observação de 1997/98 (decisão do Guilherme).
- Shiva = Shiwa (vice de 1984; "Shiwa (also spelled Sheva)", RSSSF 1984) = Shiva Kabul FC (2007). Mesmo nome na mesma
  cidade; a confirmar (23 anos entre as duas aparições).
- Pas de Cabul (3º de 1984, "Pas", RSSSF): com a cidade, porque há vários Pas no Irã.
- Hakim Sanayi = Hakim Sanayi Kabul FC (2007); Sabawoon = Sabavan Kabul FC (RSSSF 2007; "Sabawoon Kabul FC" na
  Wikipédia); Javanan Mihan, Javanan Azadi, Shoa, Solh: os nomes da tabela de 2007 sem o "Kabul FC".
- National Guard (1983, 1984), Karlappan (1995), Big Bear (2011), Rosta (2006): só o nome da RSSSF.
2) A Afghan Premier League (2012 a 2020): as 8 franquias regionais, fundadas em 2012 para a liga e sem ligação com os
   clubes de Cabul (Wikipédia: "The club was founded in August 2012, coinciding with the creation of Afghan Premier
   League"). Os nomes da Wikipédia: Shaheen Asmayee (Cabul), Toofan Harirod (Herat; "Toofaan Harirod" no ogol e na
   Wikipédia), Simorgh Alborz (Mazar-i-Sharif), De Maiwand Atalan (Kandahar), De Spin Ghar Bazan (Jalalabad; "De
   Spinghar Bazan" na RSSSF), Oqaban Hindukush (Ghazni; "Oqaban Hindukosh" na RSSSF), Mawjhai Amu (Kunduz; "Mawjhal
   Amu" na Wikipédia de 2016 a 2018) e De Abasin Sape (Khost). A RSSSF escreve os jogos com o nome curto ("Toofan",
   "Maiwand", "Spinghar"): as regras desses nomes valem de 2012 a 2020.
3) A Afghanistan Champions League (2021 em diante): clubes das províncias.
- Sorkh Poshan = FC Sorkh Poshan = Sorkh Poshan Khafi (Herat): "Sorkh Poshan aka Red Army or Red Shirts" (RSSSF 2022); a
  Wikipédia liga os dois nomes ao mesmo artigo ("FC Sorkh Poshan").
- Maiwand de Helmand = Esmat Laghmani (2021) = Maiwand FC (2022, 2024): "Esmat Laghmani apparently renamed Maiwand FC"
  (RSSSF 2022), os dois de Helmand. Outro clube que o Maiwand de Cabul e o De Maiwand Atalan.
- Toofan Herat = Sarrafan (2024/25, 2025): "Sarrafan were renamed Toofan Herat" (RSSSF 2026). A Wikipédia liga o nome
  ao artigo do Toofan Harirod (a franquia da APL, que deixou de existir em 2020), mas nenhuma fonte diz que o Sarrafan
  continua a franquia: fica à parte do Toofan Harirod (a confirmar).
- Ariana Khost (2026, "[N]", novo): "Ariana Khost FC" na RSSSF; a Wikipédia chama de "Ariana Kabul" e liga ao artigo do
  Ariana de 1941, sem fonte. Fica à parte do Ariana de Cabul.
- Khadim = Khadim FC (2021) = MGM Khadim (2022 em diante, Sar-e Pol); nome sem o "MGM".
- Wahidy = Wahidy FC = Jawanan Wahidy FC (2024, Kunduz).
- Jawanan Perozi = Perozi Kabul = Jawanan Perouzi (Cabul, promovido em 2024).
- Mawj Sahel = Mawj Sahil = Mawj Sahel Sehat (Takhar); Adalat = Adalat FC = Adalat Farah (Farah); Ekat Khanzadeh =
  Ettefaq Khanzada (Kandahar, promovido em 2025); Azadi = Azadi Club (Ghazni); Atalan = Atalan Club (Khost).
- Istiqlal (Cabul, fundado em 2004; outro clube que o Esteghlal do Irã e o Istiklol do Tajiquistão); Arman de Cabul
  (com a cidade: há o Arman do Cazaquistão no banco); Jawanan de Laghman (2021; "Jawanan" sozinho é genérico);
  Omar Zawak (de Herat pela RSSSF); Abu Muslim (Farah), Attack Energy (Herat), Aino Mina (Kandahar), Khurasan (Faryab),
  Sarsabz Yashlar (Faryab), Jabal Siraj (Parwan).
Nome de exibição sem "FC"/"Club" e sem patrocinador; com a cidade ("de Cabul", "de Helmand", "de Laghman") só quando o
nome já existe no banco ou em outro clube desta liga.

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (província), país).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga de Cabul de 2012 em diante (regional) e a B-League de Cabul; o Inter-zone Soccer Trophy, a National Unity Cup (Herat, 2008) e os torneios regionais e provinciais; a repescagem e as ligas zonais de acesso à Champions League (2024 e 2024/25); as copas; o "Kabul Tournament" de 2005 (torneio de seleção).
- **Edições sem jogos:** 20 (1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1983, 1984, 1995, 1997/98, 2003, 2004, 2005, 2007, 2009, 2011).
- **Edições sem jogos** (20): 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1983, 1984, 1995, 1997/98, 2003, 2004, 2005, 2007, 2009, 2011.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/afg-1.md`):

- AFG1-001 (baixa) B rebaixados só na observação (classificação parcial) — 2021: RSSSF afgh2021: "Relegated: Jabal Siraj (Parwan), Jawanan (Laghman)" | SUGESTÃO: como a LAO1-002 (linha com situacao=rebaixado sem números, se o formato aceitar), ou deixar como limite; fonte: https://www.rsssf.org/table

## 10. Arquivos e comandos

Código em `coleta/afg-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga do Afeganistão ("liga-afeganistao", id 2291) para data/coleta/afg-1/ogol/: a página da |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Afeganistão para data/coleta/afg-1/rsssf/: a lista de campeões (afghchamp.html) |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/afg-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada edição da liga do Afeganistão. |
| `clubes_afg.py` | Clubes da liga do Afeganistão: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade. |
| `explicacoes.py` | Correções e casos especiais da liga do Afeganistão, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Afeganistão, já com o nome de exibição dos clubes (clubes_afg.py). |
| `importar.py` | Monta o pacote do Campeonato Afegão (afg-1) em data/coleta/afg-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Afeganistão (data/coleta/afg-1/rsssf/, pasta tablesa/ da RSSSF). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/afg-1.md) a partir do pacote e de data/coleta/afg-1/conferencia_detalhe.json. |
| `wiki.py` | Tabelas, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/afg-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-afg-1/`.
- Pacote: `data/coleta/afg-1/pacote/`; relatório: `docs/coleta/afg-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/afg-1/baixar_ogol.py
python coleta/afg-1/baixar_rsssf.py
python coleta/afg-1/baixar_wikipedia.py
python coleta/afg-1/importar.py
python coleta/afg-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py afg-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

