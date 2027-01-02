# Campeonato Mongol (`mng-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/mng-1/pacote/`, do código `coleta/mng-1/` e do relatório `docs/coleta/mng-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 58, de 1955 a 2025/26; 31 sem jogos.
- **Jogos:** 1725 (1724 com placar); **gols:** 7413; **gols com autor:** 195 (3%); **cartões:** 0.
- **Clubes:** 57; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 58 edições; **tabelas publicadas guardadas para conferência:** 241 linhas.
- **No banco:** ainda não; **último commit do pacote:** 1fd86ade.
- **Observação da competição:** o campeonato nacional desde 1955 (National Championship até 1995, só com os campeões e alguns pódios) e a MFF League desde 1996 (Niislel Lig de 2012 a 2014, National Premier League desde 2015); 2006 sem campeão (a MFF não conta o título); a temporada de transição de 2026 não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 58. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1955 a 2025/26, as 58 edições da lista de campeões da RSSSF, `mongchamp.html`, de Neil Morrison e Andre Zlotkowski, atualizada em 10/11/2026). Campeão e vice: a lista. Títulos: Erchim 13, Tengeriin Bugnuud 9, Khudulmur 4, Aldar 4, Khangarid 4, Khuch 3, FC Ulaanbaatar 3, Sükhbaatar 2, Khoromkhon 2, Athletic 220 2, SP Falcons 2, Soyol 1, Darkhan 1, Zamchin 1, Ajilchin 1, Idsskh 1, Delger 1, ITI Bank-Bars 1, Ulaanbaataryn Unaganuud 1, Ulaanbaatar City 1.

**Fontes:** RSSSF (`data/coleta/mng-1/rsssf/`, pasta `tablesm/`: as 38 páginas que a lista liga, com a temporada pelo título: `mong2022.html` é a 2021/22 e `mong2026.html` a 2025/26; as rodadas com as datas de 2007 em diante; os autores de todos os gols em 2003); ogol (competição "liga-mongolia", id 2627; jogos de 2011 em diante, menos 2016, que o ogol não tem; a edição de cada temporada em `fontes.OGOL_ID`, pelas datas: os rótulos do seletor enganam, a "2015/16" é a de 2015 e a "2018/19" a de 2019; `data/coleta/mng-1/ogol/` e `data/cache/ogol-mng-1/`); Wikipédia em inglês (o artigo da liga, os 58 artigos das temporadas, com a tabela de 1997, 2003 e de 2006 em diante e a matriz de resultados em 1997, 2003, 2007, 2009, 2013 a 2017 e 2020; os artigos dos clubes, em `data/coleta/mng-1/wikipedia/clubes/`).

**Clubes:** 57, todos da Mongólia. Nome atual do clube, sem patrocinador e sem "FC" (o "FC" fica no FC Ulaanbaatar), na grafia do artigo da Wikipédia ou, sem artigo, na da RSSSF. Identidade pela regra D-29 a (motivos no `coleta/mng-1/clubes_mng.py`): - Erchim = Khaan Khuns-Erchim (a fusão de 2020 com o Khaan Khuns Titem ficou com a história do Erchim: a RSSSF conta 13 títulos "[includes Erchim]"; voltou a ser Erchim em 2024/25); o Khaan Khuns Titem de 2019 é outro clube; - Ulaanbaataryn Unaganuud = Ulaanbaatar University = Ulaanbaatar DS (UBDES) = Ulaanbaatar IS = "UB College" (2007) = "Ulaanbaatar" (2006): o time da universidade, campeão de 2009; não é o FC Ulaanbaatar nem o Ulaanbaatar City (que comprou a vaga do Khangarid City em 2016: clube novo); - SP Falcons = Selenge Press = Bulgan SP Falcons; Ulaanbaataryn Mazaalaynuud = Mazaalai; Khoromkhon = Bishrelt Khoromkhon; Central Stallions = Tuv Buganuud = Tuv Azarganuud; Brera Ilch = Erdenes Ilch = Bayanzurkh Sporting Ilch; Anduud City = Goyo; Sumida-Gepro = Gepro; New Mongol Bayangol = Bayangol FC; Khovdyn Khuleguud = Khovd (o Khovd Western é outro); Hunters = Hunters Mongolia; - antigos: Khuch (a polícia, "aka Dynamo Ulan Bator") = "Strength" (Public Security Sports Association), vice de 1987; Khudulmur = "Labour Ulan Bator"; Sükhbaatar = o distrito Sükhbaatar de Ulaanbaatar ("Sukhe-Bator District"); Darkhan (o campeão de 1968, o "Darchan" de 2002 e o Darkhan de 2005 e 2006), Zamchin (1974, 1978 e 2006) e Udriin Od = Ordiin-Od = Odriin-Od: o mesmo nome na mesma cidade (a confirmar); - separados, sem ligação conhecida: ITR Bank (1997) e ITI Bank-Bars (1999); Selenge CBB (1997) e SP Falcons; Erdenet Ninj (1997) e Khangarid; Bajangol (1999 e 2000) e New Mongol Bayangol; o Friendship Darkhan (a base militar soviética) e o Darkhan; os clubes antigos (Soyol, Aldar, Tengeriin Bugnuud, Ajilchin, October District, Idsskh) e os de hoje.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados de quem desistiu (2012, o Mazaalaynuud; 2022/23, o Ulaanbaatar City; 2025/26, o SP Falcons) ficam fora, também os do ogol. Jogos: a RSSSF; o ogol e a matriz da Wikipédia conferem. O mando: o da lista da RSSSF; nos pares com os dois jogos com o mesmo mandante na lista (a RSSSF não diz o mando; em 1997 e 2007), o mando sai da matriz da Wikipédia quando ela bate com os placares. Correções com prova em `coleta/mng-1/explicacoes.py` (`CONSERTA_TEXTO`, `EXTRAS`, `TABELA_RSSSF`). Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o mata-mata e depois cada fase, da última para a primeira, e na mesma fase pelos pontos dela, o saldo e os gols pró (D-263, D-268; a fase de tabela única, pela ordem da tabela; os números somam as fases de liga e de grupos), ou as tabelas finais dos grupos do título e de baixo (2019 e 2025/26); datas: o dia com "?" fica, com "data incerta (a página: 18/08?)" (D-246, 2003); o jogo sob o intervalo da rodada fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228, 2010); nas edições só com o campeão ou o pódio, os clubes sem números. Pontos por vitória tirados da tabela (3 em todas as temporadas com tabela). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (2003).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (35): 1955, 1964, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1987, 1988, 1989, 1990, 1994, 1995, 1996, 1998, 1999, 2000, 2001, 2002, 2004, 2005.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 7 | 48 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 251 | 73% | 0% | 36% | 0% | 0% | 0% | 16% | 0.0 |
| 2010s | 10 | 682 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 742 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1955 a 1996:  clubes
- 1997: 8 clubes
- 1998 a 2002:  clubes
- 2003: 5 clubes
- 2004: 6 clubes
- 2005: 5 clubes
- 2006: 12 clubes
- 2007: 9 clubes
- 2008 a 2009: 8 clubes
- 2010: 7 clubes
- 2011: 8 clubes
- 2012 a 2014: 7 clubes
- 2015: 9 clubes
- 2016 a 2021/22: 10 clubes
- 2022/23: 9 clubes
- 2023/24 a 2024/25: 10 clubes
- 2025/26: 9 clubes

**Pontos por vitória:**

- 1955 a 1996: 
- 1997: 3
- 1998 a 2002: 
- 2003: 3
- 2004 a 2005: 
- 2006 a 2025/26: 3

**Nome oficial:**

- 1955 a 1995: Mongolian National Championship <ano>
- 1996 a 2011: MFF League <ano>
- 2012 a 2014: Niislel Lig <ano>
- 2015 a 2025/26: National Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1955 a 1969: só o campeão (a RSSSF não tem a tabela)
- 1970: só o pódio (a RSSSF não tem a tabela)
- 1971 a 1973: só o campeão (a RSSSF não tem a tabela)
- 1974: só o pódio (a RSSSF não tem a tabela)
- 1975 a 1984: só o campeão (a RSSSF não tem a tabela)
- 1985: só o pódio (a RSSSF não tem a tabela)
- 1987: só o pódio e a final (a RSSSF não tem a tabela)
- 1988: só o campeão (a RSSSF não tem a tabela)
- 1989: só o pódio e a final (a RSSSF não tem a tabela)
- 1990 a 1995: só o campeão (a RSSSF não tem a tabela)
- 1996: só o pódio (a RSSSF não tem a tabela)
- 1997: primeira fase (7 clubes), semifinais, disputa do 3º lugar, final
- 1998 a 2002: só o pódio (a RSSSF não tem a tabela)
- 2003: primeira fase (5 clubes), semifinais, disputa do 3º lugar, final
- 2004: 6 clubes; fase regular sem os jogos, semifinais, disputa do 3º lugar, final
- 2005: 5 clubes; fase regular sem os jogos, semifinais, disputa do 3º lugar, final
- 2006: primeira fase (3 grupos: grupo a, 4, grupo b, 4, grupo c, 4), segunda fase (2 grupos: grupo d, 4, grupo e, 4), disputa do 3º lugar, final
- 2007: primeira fase (9 clubes), semifinais, disputa do 3º lugar, final
- 2008: primeira fase (8 clubes), semifinais, disputa do 3º lugar, final
- 2009: primeira fase (8 clubes), segunda fase (2 grupos: grupo a, 3, grupo b, 3), semifinais, disputa do 5º lugar, disputa do 3º lugar, final
- 2010: primeira fase (7 clubes), segunda fase (2 grupos: grupo a, 3, grupo b, 3), semifinais, disputa do 3º lugar, final
- 2011: primeira fase (8 clubes), semifinais, disputa do 3º lugar, final
- 2012: pontos corridos, 7 clubes
- 2013: primeira fase (7 clubes), disputa da 4ª vaga, semifinais, disputa do 3º lugar, final
- 2014: primeira fase (7 clubes), semifinais, disputa do 3º lugar, final
- 2015: pontos corridos, 9 clubes
- 2016 a 2018: pontos corridos, 10 clubes
- 2019: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 5 clubes, em turno único; de baixo, 5, em turno único), com os pontos da primeira
- 2020 a 2021/22: pontos corridos, 10 clubes
- 2022/23: pontos corridos, 9 clubes
- 2023/24 a 2024/25: pontos corridos, 10 clubes
- 2025/26: primeira fase em turno e returno (9 clubes), segunda fase em dois grupos (título, 4 clubes, em turno e returno; de baixo, 5, em turno único), com os pontos da primeira

**Fases e grupos de cada edição com mais de uma fase:**

- 1997: Primeira fase (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004: Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Primeira fase (grupos, 3 grupos); Segunda fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Primeira fase (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009: Primeira fase (liga); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 5º lugar (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Primeira fase (liga); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011: Primeira fase (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Primeira fase (liga); Disputa da 4ª vaga (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2025/26: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 58 edições

**Observações das edições:**

- 1955: o primeiro campeonato nacional (RSSSF: "The first national championship was apparently held in 1955"); o vice foi o time reserva do Soyol ("Soyol (2nd team)")
- 1970: a RSSSF só tem o pódio (fonte: Novosti Mongolii, 8/8/1970)
- 1974: a RSSSF só tem o pódio ("Top of Final Ranking"; fonte: Deutsches Sportecho, 1974)
- 1985: a RSSSF só tem o pódio ("National Championship (biennial)"; fonte: [MB 86])
- 1987: 13 clubes; a RSSSF só tem o pódio e a final (fonte: Xinhua)
- 1989: a RSSSF só tem a final (fonte: Deutsches Sportecho, 13/9/1989)
- 1995: o campeão foi a seleção das universidades (RSSSF: "Idsskh (Mongolian All-University Team)")
- 1996: a primeira temporada da MFF League (liga semiprofissional); a RSSSF só tem os três primeiros
- 1997: os dois turnos vêm só nas tabelas de confrontos (sem o mando e sem a data); depois os 3 primeiros da tabela geral e o HET, que não jogou a liga (a Wikipédia: "It is not clear how they became involved at this stage"), jogaram as semifinais em ida e volta, o 3º lugar e a final; Delger x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Delger 2-2 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Selenge CBB x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Selenge CBB 4-3 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Erdenet Ninj x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 1-7 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Hurmastyn Ezed x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 0-8 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Erdenet Ninj x Delger (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-5 Delger; na lista da RSSSF os dois jogos têm o Delger na frente); Hurmastyn Ezed x Delger (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 0-1 Delger; na lista da RSSSF os dois jogos têm o Delger na frente); Erdenet Ninj x Selenge CBB (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-3 Selenge CBB; na lista da RSSSF os dois jogos têm o Selenge CBB na frente); Hurmastyn Ezed x Selenge CBB (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 1-3 Selenge CBB; na lista da RSSSF os dois jogos têm o Selenge CBB na frente); Udriin Od x ITR Bank (sem data): mando trocado (a matriz de resultados da Wikipédia dá Udriin Od 0-2 ITR Bank; na lista da RSSSF os dois jogos têm o ITR Bank na frente); Erdenet Ninj x ITR Bank (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-2 ITR Bank; na lista da RSSSF os dois jogos têm o ITR Bank na frente); Hurmastyn Ezed x ITR Bank (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 1-6 ITR Bank; na lista da RSSSF os dois jogos têm o ITR Bank na frente); Erdenet Ninj x Udriin Od (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-3 Udriin Od; na lista da RSSSF os dois jogos têm o Udriin Od na frente); Hurmastyn Ezed x Udriin Od (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 0-2 Udriin Od; na lista da RSSSF os dois jogos têm o Udriin Od na frente); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata); correção na página da RSSSF: 1º turno, Erchim x Hurmastyn Ezed: a casa do Erchim dá 8:1 e a do Hurmastyn Ezed, 0:8; com 8-0 fecham a tabela do turno (Erchim 29-7, Hurmastyn Ezed 3-22) e a geral (52-15 e 11-37), e a matriz da Wikipédia dá 0-8
- 2002: a RSSSF só tem o pódio, com o 3º lugar dividido ("Third: Darchan and Mon-Uran")
- 2003: a fase regular, em três turnos (12 jogos por clube), tem os jogos com os autores dos gols, sem a data e sem dizer o mando (cada par tem dois jogos com o mesmo mandante na lista); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2004: a RSSSF só tem o mata-mata dos 4 primeiros (6 participantes; "Erchim and Mazaalai eliminted in regular stage"); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela)
- 2005: a RSSSF só tem o mata-mata (5 participantes; "first round matches eliminated Kharaatsai"); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela)
- 2006: jogada em duas fases de grupos de 4 por causa da reforma do único campo de futebol do país; a MFF não conta o título (decisão do Guilherme de 23/12/2026: sem campeão); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase de grupos pela campanha toda (D-295), pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2007: na lista da RSSSF o 2º turno repete a ordem dos jogos do 1º, com o mesmo mandante; o mando dos pares sai da matriz de resultados da Wikipédia (que dá um jogo para cada lado), onde ela bate com os placares. A RSSSF põe dois jogos do UB United no mesmo dia, em 28/7 e em 24/8 (o UB United não joga em 1/7 nem em 25/7, e o Khangarid e o Erchim folgam em 28/7): um dos dois deve ser de outro dia, que não se sabe; ficam as datas da RSSSF; Cowboys x Khoromkhon (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 2-1 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente); Erchim x Ulaanbaataryn Unaganuud (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Erchim 3-0 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente); Khasiin Khulguud x Ulaanbaataryn Mazaalaynuud (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Khasiin Khulguud 2-5 Ulaanbaataryn Mazaalaynuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Mazaalaynuud na frente); Kharaatsai x Khangarid (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 2-5 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); Ulaanbaataryn Unaganuud x Cowboys (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 3-0 Cowboys; na lista da RSSSF os dois jogos têm o Cowboys na frente); Ulaanbaataryn Mazaalaynuud x Erchim (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 2-2 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Kharaatsai x Khasiin Khulguud (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 2-0 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente); UB United x Khangarid (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-11 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); Khasiin Khulguud x UB United (2007-08-05): mando trocado (a matriz de resultados da Wikipédia dá Khasiin Khulguud 14-0 UB United; na lista da RSSSF os dois jogos têm o UB United na frente); Kharaatsai x Erchim (2007-08-05): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 1-1 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Khoromkhon x Khangarid (2007-08-05): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 1-5 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); Khasiin Khulguud x Khangarid (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá Khasiin Khulguud 4-1 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); UB United x Erchim (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-15 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Kharaatsai x Cowboys (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 4-3 Cowboys; na lista da RSSSF os dois jogos têm o Cowboys na frente); Ulaanbaataryn Unaganuud x Khoromkhon (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 2-2 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente); Khoromkhon x Erchim (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 2-0 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Ulaanbaataryn Unaganuud x Khasiin Khulguud (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 1-4 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente); Ulaanbaataryn Mazaalaynuud x Khangarid (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 3-8 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); UB United x Kharaatsai (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-8 Kharaatsai; na lista da RSSSF os dois jogos têm o Kharaatsai na frente); Khoromkhon x Khasiin Khulguud (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 0-4 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente); Ulaanbaataryn Unaganuud x Khangarid (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 2-2 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); UB United x Ulaanbaataryn Mazaalaynuud (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá UB United 5-4 Ulaanbaataryn Mazaalaynuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Mazaalaynuud na frente); Cowboys x Erchim (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 0-5 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente); Ulaanbaataryn Mazaalaynuud x Khoromkhon (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 1-4 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente); Kharaatsai x Ulaanbaataryn Unaganuud (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 5-1 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente); UB United x Cowboys (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-7 Cowboys; na lista da RSSSF os dois jogos têm o Cowboys na frente); Erchim x Khangarid (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá Erchim 1-1 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); Khoromkhon x Kharaatsai (2007-08-21): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 5-3 Kharaatsai; na lista da RSSSF os dois jogos têm o Kharaatsai na frente); Ulaanbaataryn Mazaalaynuud x Ulaanbaataryn Unaganuud (2007-07-25): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 1-3 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente); Cowboys x Khangarid (2007-08-21): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 2-1 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente); Erchim x Khasiin Khulguud (2007-08-21): mando trocado (a matriz de resultados da Wikipédia dá Erchim 1-0 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente); Cowboys x Khasiin Khulguud (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 0-3 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente); UB United x Ulaanbaataryn Unaganuud (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá UB United 0-10 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente); Kharaatsai x Ulaanbaataryn Mazaalaynuud (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 2-4 Ulaanbaataryn Mazaalaynuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Mazaalaynuud na frente); UB United x Khoromkhon (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-6 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2008: na lista da RSSSF o 2º turno repete a ordem dos jogos do 1º, com o mesmo mandante, e não há outra fonte com o mando (nem matriz na Wikipédia, nem o ogol): fica o mando da lista; a tabela da RSSSF dá 10 pontos ao Ulaanbaataryn Unaganuud com 4 vitórias, 1 empate e 9 derrotas (seriam 13) e 9 ao Ulaanbaataryn Mazaalaynuud com 1-3-10 (seriam 6); os jogos fecham com as vitórias, os empates e os gols da tabela, e a Wikipédia copia com "-3 points?" e "+3 points?". Os 3 pontos passariam do 3-1 do Ulaanbaataryn Unaganuud sobre o Mazaalaynuud (12ª rodada) se o jogo tivesse sido dado ao Mazaalaynuud, mas nenhuma fonte diz isso: fica o número da RSSSF, sem explicação (não muda o mata-mata: os dois ficaram fora dos 4 primeiros). As notas "[31-25?]" e "[41-51?]" da RSSSF põem em dúvida os gols do Khoromkhon e do Ulaanbaataryn Unaganuud; os jogos dão os números da tabela (32-25 e 40-51); Ulaanbaataryn Unaganuud: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Ulaanbaataryn Mazaalaynuud: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2009: classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, 5º e 6º pela disputa do 5º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase de grupos pela campanha toda (D-295), pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata); correção na página da RSSSF: 1ª fase, 6ª rodada: a RSSSF dá ao Erchim x Khangarid a data de 1/8, mas os dois jogaram nesse dia pela 4ª rodada (Khangarid 2-5 Selenge Press e Erchim 2-5 Khasiin Khulguud) e os outros jogos da 6ª rodada são de 8 a 10/8: a data está errada (talvez 11/8) e o jogo fica sem a data
- 2010: um jogo da 7ª rodada só com o vencedor ("Ulaanbaatar DS   lt  Erchim"; a tabela: "missing goals rd 7"): fica sem placar, e a tabela conta a vitória do Erchim sem os gols; classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase de grupos pela campanha toda (D-295), pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2011: o FC Ulaanbaatar, recém-admitido, ganhou a final na prorrogação; classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2012: o Ulaanbaataryn Mazaalaynuud desistiu depois do primeiro turno e os jogos dele foram anulados (RSSSF: "withdrew after first half of season; all results annulled"): fica fora da tabela e dos jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2013: classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2014: Erchim x Ulaanbaataryn Unaganuud (2014-08-22): mando trocado (a matriz de resultados da Wikipédia dá Erchim 2-1 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente); classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)
- 2015: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: classificação: o grupo do título (1º ao 5º) e o de baixo (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2020: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022/23: três turnos (27 jogos por clube); o Ulaanbaatar City desistiu e os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"; o clube fechou); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; FC Ulaanbaatar: -3 ponto(s) na tabela (RSSSF; punição ou bônus); Khovdyn Khuleguud: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Central Stallions: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Erchim: -3 ponto(s) na tabela (RSSSF; punição ou bônus); correção na página da RSSSF: o fim da nota do jogo anulado do Ulaanbaatar City vem na coluna da direita da linha de baixo, a do BCH Lions 2-10 Tuv Buganuud: a nota volta para o jogo dela
- 2023/24: três turnos (27 jogos por clube); um par de clubes tem dois jogos com o mesmo mandante; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; a tabela do artigo da Wikipédia difere da da RSSSF em 4 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica
- 2024/25: três turnos (27 jogos por clube); a liga parou depois da eleição da MFF de 28/4/2025 e voltou cinco semanas depois (RSSSF); o Tuv Azarganuud x Khangarid foi abandonado aos 10 minutos e dado 0-4; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; SP Falcons x FC Ulaanbaatar (2025-03-15): mando pelo ogol e pelo Soccerway (a lista da RSSSF dá o outro); Khoromkhon x Brera Ilch (2025-03-15): mando pelo ogol e pelo Soccerway (a lista da RSSSF dá o outro); Khovdyn Khuleguud x Khangarid (2025-03-16): mando pelo ogol e pelo Soccerway (a lista da RSSSF dá o outro); a tabela do artigo da Wikipédia difere da da RSSSF em 1 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica; correção na página da RSSSF: a nota do jogo dado Tuv Azarganuud x Khangarid continua na coluna da direita das três linhas de baixo (a da data de 14/9 e as de dois jogos): a nota volta para o jogo dela
- 2025/26: o SP Falcons desistiu nas férias de inverno e os jogos dele foram anulados; o Erchim desistiu antes da temporada. O ogol dá o nome do Khovd Broncos (o Khovdyn Khuleguud, código 259894) a vários jogos do Khovd Western: esses jogos não conferem; classificação: o grupo do título (1º ao 4º) e o de baixo (5º ao 9º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Erchim: 13
- Tengeriin Bugnuud: 9
- Khudulmur: 4
- Aldar: 4
- Khangarid: 4
- Khuch: 3
- FC Ulaanbaatar: 3
- Sükhbaatar: 2
- Khoromkhon: 2
- Athletic 220: 2
- SP Falcons: 2
- Soyol: 1
- Darkhan: 1
- Zamchin: 1
- Ajilchin: 1
- Idsskh: 1
- Delger: 1
- ITI Bank-Bars: 1
- Ulaanbaataryn Unaganuud: 1
- Ulaanbaatar City: 1
- Sem campeão: 2006

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1955 | Soyol | — |
| 1964 | Khudulmur | — |
| 1966 | Khudulmur | — |
| 1967 | Tengeriin Bugnuud | — |
| 1968 | Darkhan | — |
| 1969 | Tengeriin Bugnuud | — |
| 1970 | Aldar | Khudulmur |
| 1971 | Tengeriin Bugnuud | — |
| 1972 | Khudulmur | — |
| 1973 | Tengeriin Bugnuud | — |
| 1974 | Aldar | Zamchin |
| 1975 | Tengeriin Bugnuud | — |
| 1976 | Aldar | — |
| 1978 | Zamchin | — |
| 1979 | Tengeriin Bugnuud | — |
| 1980 | Aldar | — |
| 1981 | Tengeriin Bugnuud | — |
| 1982 | Tengeriin Bugnuud | — |
| 1983 | Ajilchin | — |
| 1984 | Tengeriin Bugnuud | — |
| 1985 | Khuch | Friendship Darkhan |
| 1987 | Sükhbaatar | Khuch |
| 1988 | Sükhbaatar | — |
| 1989 | Khudulmur | Sükhbaatar |
| 1990 | Khuch | — |
| 1994 | Khuch | — |
| 1995 | Idsskh | — |
| 1996 | Erchim | Biznesijn Cengeruud |
| 1997 | Delger | Erchim |
| 1998 | Erchim | Delger |
| 1999 | ITI Bank-Bars | Erchim |
| 2000 | Erchim | Sonor |
| 2001 | Khangarid | Mon-Uran |
| 2002 | Erchim | Khangarid |
| 2003 | Khangarid | Mon-Uran |
| 2004 | Khangarid | Khoromkhon |
| 2005 | Khoromkhon | Khangarid |
| 2006 | — | — |
| 2007 | Erchim | Khangarid |
| 2008 | Erchim | Khoromkhon |
| 2009 | Ulaanbaataryn Unaganuud | Erchim |
| 2010 | Khangarid | Ulaanbaataryn Mazaalaynuud |
| 2011 | FC Ulaanbaatar | Ulaanbaataryn Unaganuud |
| 2012 | Erchim | Khoromkhon |
| 2013 | Erchim | Khangarid |
| 2014 | Khoromkhon | Erchim |
| 2015 | Erchim | FC Ulaanbaatar |
| 2016 | Erchim | Khangarid |
| 2017 | Erchim | Ulaanbaatar City |
| 2018 | Erchim | FC Ulaanbaatar |
| 2019 | Ulaanbaatar City | Erchim |
| 2020 | Athletic 220 | FC Ulaanbaatar |
| 2021 | Athletic 220 | Deren |
| 2021/22 | Erchim | FC Ulaanbaatar |
| 2022/23 | FC Ulaanbaatar | Deren |
| 2023/24 | SP Falcons | Khangarid |
| 2024/25 | SP Falcons | Khangarid |
| 2025/26 | FC Ulaanbaatar | Central Stallions |

**Rebaixados marcados na classificação:** 17 em 12 edições (só onde a tabela publicada marca a queda); quem mais caiu: Khoromkhon (4), Ulaanbaataryn Mazaalaynuud (2), Sumida-Gepro (2), BCH Lions (2), Soyombiin Barsuud (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2008: Ulaanbaataryn Unaganuud -3
- 2008: Ulaanbaataryn Mazaalaynuud +3
- 2022/23: FC Ulaanbaatar -3
- 2022/23: Khovdyn Khuleguud -6
- 2022/23: Central Stallions -6
- 2022/23: Erchim -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mng-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **1997 · 1:** «Erchim          -       2:2     4:1     4:2     4:1     7:1     8:1» → «Erchim          -       2:2     4:1     4:2     4:1     7:1     8:0»: 1º turno, Erchim x Hurmastyn Ezed: a casa do Erchim dá 8:1 e a do Hurmastyn Ezed, 0:8; com 8-0 fecham a tabela do turno (Erchim 29-7, Hurmastyn Ezed 3-22) e a geral (52-15 e 11-37), e a matriz da Wikipédia dá 0-8
- **2009 · 1:** «[Aug 1]
Erchim           2-3 Khangarid» → «[?]
Erchim           2-3 Khangarid»: 1ª fase, 6ª rodada: a RSSSF dá ao Erchim x Khangarid a data de 1/8, mas os dois jogaram nesse dia pela 4ª rodada (Khangarid 2-5 Selenge Press e Erchim 2-5 Khasiin Khulguud) e os outros jogos da 6ª rodada são de 8 a 10/8: a data está errada (talvez 11/8) e o jogo fica sem a data
- **2022/23 · 1:** «[annulled; originally awarded 0-3,
BCH Lions             2-10 Tuv Buganuud            Ulaanbaatar City forfeited]» → «[annulled; originally awarded 0-3, Ulaanbaatar City forfeited]
BCH Lions             2-10 Tuv Buganuud»: o fim da nota do jogo anulado do Ulaanbaatar City vem na coluna da direita da linha de baixo, a do BCH Lions 2-10 Tuv Buganuud: a nota volta para o jogo dela
- **2024/25 · 1:** «[awarded 0-4; match abandoned after 10' when
[Sep 14]                                           Tuv Azarganuud had insufficiently many players
Khovd                  3-4 Khoromkhon              left; score at abandonment presumably 0-1 or
Hunters                1-1 FC Ulaanbaatar          0-4]» → «[awarded 0-4; match abandoned after 10' when Tuv Azarganuud had insufficiently many players left; score at abandonment presumably 0-1 or 0-4]
[Sep 14]
Khovd                  3-4 Khoromkhon
Hunters                1-1 FC Ulaanbaatar»: a nota do jogo dado Tuv Azarganuud x Khangarid continua na coluna da direita das três linhas de baixo (a da data de 14/9 e as de dois jogos): a nota volta para o jogo dela

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 2)

- **1987:** Sükhbaatar 5-0 Khuch (Final, ) 
- **1989:** Khudulmur 1-0 Sükhbaatar (Final, ) 

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 1)

- **2008:** a tabela da RSSSF dá 10 pontos ao Ulaanbaataryn Unaganuud com 4 vitórias, 1 empate e 9 derrotas (seriam 13) e 9 ao Ulaanbaataryn Mazaalaynuud com 1-3-10 (seriam 6); os jogos fecham com as vitórias, os empates e os gols da tabela, e a Wikipédia copia com "-3 points?" e "+3 points?". Os 3 pontos passariam do 3-1 do Ulaanbaataryn Unaganuud sobre o Mazaalaynuud (12ª rodada) se o jogo tivesse sido dado ao Mazaalaynuud, mas nenhuma fonte diz isso: fica o número da RSSSF, sem explicação (não muda o mata-mata: os dois ficaram fora dos 4 primeiros). As notas "[31-25?]" e "[41-51?]" da RSSSF põem em dúvida os gols do Khoromkhon e do Ulaanbaataryn Unaganuud; os jogos dão os números da tabela (32-25 e 40-51)

### Identidade dos clubes

Regras em `coleta/mng-1/clubes_mng.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga da Mongólia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome atual do clube, sem patrocinador e sem "FC" (Erchim, Khangarid, Khoromkhon, SP Falcons,
Central Stallions, Brera Ilch, Anduud City...), na grafia do artigo da Wikipédia em inglês ou, sem artigo, na da RSSSF.
O "FC" fica no FC Ulaanbaatar, que é o nome do clube e o separa do Ulaanbaatar City e do time da universidade. Nenhum
nome se repete no banco nem nos outros pacotes (conferido em 23/12/2026); o Hunters fica sem a cidade porque nenhum outro
clube do banco tem esse nome.

As grafias mudam muito: a RSSSF translitera o mongol de vários jeitos (Mazaalai, Mazaalainuud, Mazaalaynuud;
Ordiin-Od, Odriin-Od, Udriin Od; Soëmbyn e Soyombiin Barsuud; Khoromkon) e o patrocinador entra e sai do nome (Khaan
Khuns-Erchim, Bulgan SP Falcons, Bishrelt Khoromkhon, Bayanzurkh Sporting Ilch). A chave tira os acentos, as aspas, o
"FC" do fim e os hífens.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF (lista de campeões mongchamp.html e as páginas das temporadas) e pelos artigos dos clubes na Wikipédia em
inglês (data/coleta/mng-1/wikipedia/clubes/, consulta de 23/12/2026), conferidas casando a tabela da RSSSF com os jogos
e com a tabela da Wikipédia pelos números:
- Erchim = Khaan Khuns-Erchim = Erchim FC: em 2020 o Erchim se fundiu com o Khaan Khuns Titem e o clube novo ficou com a
  história do Erchim (a RSSSF conta 13 títulos do "Khaan Khuns-Erchim FC (Ulaanbaatar) [includes Erchim]"; o artigo do
  Khaan Khuns Titem: "merged with Erchim FC for the 2020 season"; a RSSSF de 2024/25: "Khaan Khuns-Erchim FC were renamed
  Erchim FC"). O Khaan Khuns Titem (2008, ex-Black Morgan, na liga em 2019) é outro clube.
- Ulaanbaataryn Unaganuud = Ulaanbaatar University = Ulaanbaatar DS (UBDES, "Ulaanbaatar Deed Surguul'") = Ulaanbaatar IS
  = "UB College" (2007) = "Ulaanbaatar" (2006, "team from Ulaanbaatar University"): o time da universidade, com nomes
  diferentes (a RSSSF de 2009: "Ulaanbaatar DS (aka UBDES) = Ulaanbaatar University"; a lista: "Ulaanbaatar University
  [aka Ulaanbatar DS]"; o artigo "FC UBU": "Ulaanbaataryn Unaganuud ... also known as UBU FC ... the university team",
  campeão de 2009). Não é o FC Ulaanbaatar (fundado em 2010) nem o Ulaanbaatar City.
- Ulaanbaatar City (2016) comprou a vaga do Khangarid City (hoje Khaan Khuns Titem; o artigo: "purchasing the Mongolian
  Premier League license of Khangarid City FC"): clube novo; o Khangarid City não jogou a 1ª divisão.
- SP Falcons = Selenge Press = Bulgan SP Falcons (2003; a RSSSF de 2019: "Selenge Press FC were renamed SP Falcons"). O BCH
  Lions (2018) saiu do Selenge Press e é outro clube.
- Ulaanbaataryn Mazaalaynuud = Mazaalai = Ulaanbator Mazaalai (2004) = Mazaalainuud (1998; "Mazaalai (or Mazaalaj) means
  bear").
- Khoromkhon = Bishrelt Khoromkhon (patrocínio, 2024/25; o artigo: o clube começou como "Heiniken" em 2000).
- Central Stallions = Tuv Buganuud (2018) = Tuv Azarganuud-Tuv Buganuud = Tuv Azarganuud (o artigo do Central Stallions: o
  clube trocou de nome; a fusão com o Tuv Azarganuud em 2022/23 continuou o Tuv Buganuud, com os jogos dele na tabela).
- Brera Ilch = Erdenes Ilch = Bayanzurkh Sporting Ilch (2020; troca de nome, o artigo do Brera Ilch).
- Anduud City = Goyo (2013; "The club was named Goyo FC until the 2018 season").
- Sumida-Gepro = Gepro (2013; a fusão com o FC Sumida em 2020 manteve a história do Gepro, o artigo do Sumida-Gepro conta
  as temporadas desde 2016).
- New Mongol Bayangol = Bayangol FC = SM Bayangol (2013). O Bajangol do pódio de 1999 e 2000 é outro clube (sem ligação).
- Khovdyn Khuleguud = Khovd = Khovd Club = Khovd Broncos (de Khovd, 2018; o artigo: "also known as Khovdyn Khuleguud ...
  or Khovd Broncos"). O Khovd Western é outro clube.
- Hunters = Hunters Mongolia (patrocínio, 2024/25).
- Khuch (o time da polícia, "aka Dynamo Ulan Bator - police team") = "Strength" (Public Security Sports Association), o vice
  de 1987: "khuch" é "força" em mongol, e os dois são o clube da segurança pública.
- Khudulmur = "Labour Ulan Bator", o 3º de 1985 ("[aka Khudulmur]"; "Khudulmur ('Labour')").
- Darkhan: o campeão de 1968 (3º em 1970 e 1974), o "Darchan" do pódio de 2002 e o Darkhan de 2005 e 2006 ("town in
  northern Mongolia"): o time da cidade de Darkhan, com o mesmo nome (a confirmar; nenhuma fonte diz se é o mesmo). O
  "Friendship Darkhan" de 1985 é outro (o time da base militar soviética).
- Zamchin: o campeão de 1978 (vice em 1974; "Railwaymen") e o de 2006 (Ulaanbaatar): o mesmo nome na mesma cidade (a
  confirmar).
- Udriin Od = Ordiin-Od (2003) = Odriin-Od (2004): grafias do mesmo nome ("Өдрийн од") (a confirmar).
- Separados, sem ligação conhecida: ITR Bank (1997) e ITI Bank-Bars (1999); Selenge CBB (1997) e SP Falcons (2003);
  Erdenet Ninj (1997) e Khangarid; os clubes antigos (Soyol, Aldar, Tengeriin Bugnuud, Ajilchin, Sükhbaatar, October
  District, Idsskh) e os de hoje.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a temporada de transição de 2026 (MFF Development League, decisão do Guilherme); as Spartakiadas de 1946 a 1961 e o campeonato da cidade de Ulaanbaatar; a copa (MFF Tsom / Federation Cup), a Supercopa, a National Cup das províncias; a 2ª e a 3ª divisões; a repescagem contra a 2ª divisão; a Tiger League (amadora).
- **Edições sem jogos:** 31 (1955, 1964, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1988, 1990, 1994, 1995, 1996, 1998, 1999, 2000, 2001, 2002).
- **Edições sem jogos** (31): 1955, 1964, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1988, 1990, 1994, 1995, 1996, 1998, 1999, 2000, 2001, 2002.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mng-1.md`):

- MNG1-001 (alta) B rebaixados — 2015: a tabela da 2ª divisão de 2016 na página seguinte da RSSSF marca o clube como rebaixado da 1ª ("3.Soëmbyn Barsuud 17 10 1 6 47-27 31 [R]"); a liga de 2016 tem 10 clubes sem ele (os 8 de cima de 2015 mais Khangarid City/U
- MNG1-002 (media) C mando — 2024/25: o ogol (Selenge Press 0-0 FC Ulaanbaatar; Khoromkhon 3-0 Brera Ilch FC; Khovd Broncos FC 1-3 Khangarid, jogos 10814377/76/78) e o Soccerway (results da 2024-2025) dão o outro mando nos três; são os únicos jogos da tempor
- MNG1-003 (baixa) C jogos — 2007: é o que a página dá ("[Jul 28] Ulaanbaatar College 6-1 UB United / Khoromkhon 7-0 UB United"; "[Aug 24] ... 10-0 ... / 6-1 ..."): limite da fonte, não há outra com as datas de 2007 | SUGESTÃO: nota nos 4 jogos "a página 

## 10. Arquivos e comandos

Código em `coleta/mng-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa a liga da Mongólia no ogol ("liga-mongolia", id 2627; as edições com o nome "national-premier-league-AAAA-AA") |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga da Mongólia para data/coleta/mng-1/rsssf/: a lista de campeões (mongchamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/mng-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada temporada da liga da Mongólia pela lista da RSSSF (data/coleta/mng-1/rsssf/mongchamp.html, de Neil |
| `clubes_mng.py` | Identidade dos clubes da liga da Mongólia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga da Mongólia, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga da Mongólia, já com o nome de exibição dos clubes (clubes_mng.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Mongol (mng-1) em data/coleta/mng-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga da Mongólia (data/coleta/mng-1/rsssf/, pasta tablesm/ da RSSSF). A temporada de cada |
| `parte2.py` | Temporadas da liga da Mongólia em fases, pela página da RSSSF (cópia adaptada do coleta/kuw-1/parte2.py, o mesmo |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/mng-1.md) a partir do pacote e de data/coleta/mng-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/mng-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-mng-1/`.
- Pacote: `data/coleta/mng-1/pacote/`; relatório: `docs/coleta/mng-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mng-1/baixar_ogol.py
python coleta/mng-1/baixar_rsssf.py
python coleta/mng-1/baixar_wikipedia.py
python coleta/mng-1/importar.py
python coleta/mng-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py mng-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

