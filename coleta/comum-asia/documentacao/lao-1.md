# Campeonato Laosiano (`lao-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/lao-1/pacote/`, do código `coleta/lao-1/` e do relatório `docs/coleta/lao-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 34, de 1990 a 2025/26; 10 sem jogos.
- **Jogos:** 1220 (1213 com placar); **gols:** 4591; **gols com autor:** 14 (0%); **cartões:** 0.
- **Clubes:** 56; **artilheiros:** 4 edições com artilheiro (4 linhas, com empates).
- **Classificação final:** 34 edições; **tabelas publicadas guardadas para conferência:** 181 linhas.
- **No banco:** sim; **último commit do pacote:** 296bc2c8.
- **Observação da competição:** a lista de campeões da RSSSF inteira, de 1990 a 2025/26 (L-League, Lao League, Lao Premier League e Lao League 1); de 1990 a 2003 só o campeão ou dados parciais (em 1993, 1995 e 1997 dois campeões, D-07); 2021 sem campeão (abandonada); 1999 e 2009 sem edição

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 34. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira (`laoschamp.html`, atualizada em 9/11/2026), de 1990 a 2025/26: 1990 a 1998, 2000 a 2005, 2005/06, 2006/07, 2008, 2010 a 2020, 2021 (sem campeão, abandonada pela covid-19), 2022, 2023, 2024/25 e 2025/26. São a L-League (até 2004), a Lao League (2005 a 2014), a Lao Premier League (2015 a 2019) e a Lao League 1 (2020 em diante). Títulos: Lao Army 8, FC Chanthabouly 5, Yotha 4, Bank of Laos 2, Vientiane FC 2, Young Elephant 2, Ezra 2, Education Team 1, Khammouan Province 1, Vientiane Municipality 1, Lao-American College 1, Lao Police 1, SHB Vientiane 1, Hoang Anh Attapeu 1, Lanexang United 1 (co-campeões: Savannakhet Province 1993, Pakse 1995, Sayaboury Province 1997).

**Fontes:** RSSSF (`data/coleta/lao-1/rsssf/`, pasta `tablesl/`: a lista de campeões e as 28 páginas de temporada do escopo; a temporada sai do título, em `rsssf/paginas.json`; `laos08.html` é a "League 2008" e `laos2025.html` a 2024/25); ogol (competição "liga-do-laos", id 2303; jogos em 2013, 2014, 2015, de 2017 a 2020 e de 2023 em diante; o rótulo do seletor é o ano em que a temporada termina, "2024" = 2024/25 e "2026" = 2025/26; `fontes.OGOL_EDICAO`; `data/coleta/lao-1/ogol/` e `data/cache/ogol-lao-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões copiada da RSSSF; os artigos das temporadas, com a tabela em 2004, 2005, de 2012 a 2020 e de 2022 a 2025/26 e a matriz em 2004, 2019, 2020 e 2025/26; os artigos dos clubes, em `data/coleta/lao-1/wikipedia/clubes/`).

**Clubes:** 56, todos de Laos (país novo: LAO). Nome sem o patrocinador (FC Chanthabouly, e não Lao Toyota; Viengchanh, e não Mazda Laos GB); com o "(Laos)" onde o nome já existe no banco (Eastern Star (Laos), Education Ministry (Laos)). Identidade pela regra D-29 a (motivos no `coleta/lao-1/clubes_lao.py`): Lao Army = Army = Army FC; Bank of Laos = Bank = Banks; Yotha = MCTPC = Telecom and Transportation = MPWT; Lao Police = National Public Security = MPS = Police; Vientiane FC = Vientiane Capital; Ministry of Information and Culture = National Radio = Lao Journalists' Association; Lanexang United = Lao Lane Xang = Laolangxang = Lanexang Intra; FC Chanthabouly = Lao Toyota; National University of Laos = NUoL/NUOL; Pheuanphatthana = Friends Development; Savan United = Savannakhet FC (2014) = Savan FC; SHB Vientiane = SHB Champasak; Champasak Avenir = IDSEA Champasak United = Champasak FC; Viengchanh = Mazda Laos GB; Master 7 = BIS Master. À parte: Vientiane Municipality (2000 a 2003), CSC Champa (2016; a RSSSF diz que é o SHB, a Wikipédia e o ZNews de 20/03/2016 que o SHB parou depois de 2015), Savannakhet FC (2025/26), TIP Savan, Vientiane United, Vientiane FT, Luang Prabang United (2018) e Luang Prabang FC (2022 em diante), Education Team (1995) e as seleções de província (Savannakhet Province, Pakse, Sayaboury Province, Khammouan Province, Champasak Province).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2005: National University x Na Video, 0-3); jogo abandonado e jogado de novo (2014, 2017) com o placar final, e o abandonado fora; o terminado depois (2019) é um jogo só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259); os resultados só com o vencedor ("bt", "lt") entram sem gols, com resultado_especial vit_m/vit_v, no fim da temporada (código comum de 02/01/2027: 2001, 2002 e 2006/07); os sem placar ("-", "abd") e os de adversário desconhecido (2008: "MIC/Ezra"; 2005/06: "[unknown] bt") ficam fora dos jogos, na observação da edição; o dia com "?" ("[Oct 23?]") fica, com "data incerta (a página: 23/10?)", ou com o dia do ogol quando ele tem o jogo (D-246); o jogo com só o intervalo ("[Jan 5,6]", "[Jun 6-14?]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228); as outras datas incertas ("[Oct?]", "[date?]") deixam o jogo sem a data, com o texto na observação. O mando: o da lista da RSSSF; nos pares em que ela põe o mesmo clube na frente nos dois jogos (2004, 2005, 2013 a 2015), o mando do ogol quando ele tem o jogo com o mesmo placar (3 jogos, que o Soccerway confirma), senão a ordem da RSSSF, com a nota; onde o transfermarkt dá outro mando ou outra data, a nota diz o que o Soccerway dá (`explicacoes.MANDO_NOTA`); o placar de 2022 Master 7 2-2 Ezra e a data de 18/01/2026 da 10ª rodada de 2025/26 pelo transfermarkt e pelo Soccerway (`explicacoes.JOGO_CORRIGE`). Classificação: a tabela final da RSSSF, com o campeão em cima; os rebaixados das edições sem tabela (2003, 2005/06) sem posição; o rebaixado no campo que ficou porque outros não entraram fica com a marca e a nota (D-319: 2012 Eastern Star); a cidade de época (D-29 a: o SHB em Pakse em 2013 e 2014). Pontos por vitória: 3. Artilheiro: o publicado (RSSSF em 2004, 2005 e 2010; Wikipédia em 2015, 2016, 2020 e de 2022 em diante).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 14.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2022.
- **Edições sem tabela para conferir** (19): 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2000, 2001, 2002, 2003, 2005/06, 2006/07, 2008, 2010, 2011, 2012.
- **Edições com menos jogos que o esperado:** 2010 (18 de 56), 2011 (11 de 90), 2012 (8 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 9 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 9 | 275 | 93% | 0% | 49% | 0% | 0% | 0% | 1% | 0.0 |
| 2010s | 10 | 632 | 100% | 17% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 313 | 100% | 41% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1990 a 2002:  clubes
- 2003: 8 clubes
- 2004 a 2005: 11 clubes
- 2005/06: 12 clubes
- 2006/07 a 2008: 10 clubes
- 2010: 8 clubes
- 2011 a 2012: 10 clubes
- 2013: 8 clubes
- 2014: 10 clubes
- 2015: 11 clubes
- 2016: 14 clubes
- 2017 a 2018: 8 clubes
- 2019: 6 clubes
- 2020: 7 clubes
- 2021: 5 clubes
- 2022: 7 clubes
- 2023 a 2024/25: 8 clubes
- 2025/26: 10 clubes

**Pontos por vitória:**

- 1990 a 2000: 
- 2001 a 2025/26: 3

**Nome oficial:**

- 1990 a 1998: Lao League <ano>
- 2000: 6th National Games <ano>
- 2001: National Club Championship <ano>
- 2002 a 2004: L-League <ano>
- 2005 a 2014: Lao League <ano>
- 2015 a 2019: Lao Premier League <ano>
- 2020 a 2025/26: Lao League 1 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1990: só o campeão (a RSSSF não tem a tabela)
- 1991: só o campeão e o vice (a RSSSF não tem a tabela)
- 1992: só o campeão (a RSSSF não tem a tabela)
- 1993: só os dois campeões, de dois torneios no ano (a RSSSF não tem a tabela)
- 1994: só o campeão (a RSSSF não tem a tabela)
- 1995: só os dois campeões, de dois torneios no ano (a RSSSF não tem a tabela)
- 1996: só o campeão (a RSSSF não tem a tabela)
- 1997: só os dois campeões, de dois torneios no ano (a RSSSF não tem a tabela)
- 1998: só o campeão (a RSSSF não tem a tabela)
- 2000: só o campeão e o vice (a RSSSF não tem a tabela)
- 2001: só o pódio, as semifinais, a disputa do 3º e a final (a RSSSF não tem os números dos grupos)
- 2002: pontos corridos (sem a tabela final: só o campeão e o vice e parte dos jogos)
- 2003: pontos corridos (sem a tabela final: só o campeão e parte dos jogos)
- 2004 a 2005: pontos corridos, 11 clubes
- 2005/06 a 2008: pontos corridos (sem a tabela final: só o campeão e parte dos jogos)
- 2010: pontos corridos, 8 clubes (só a ordem final, os números do campeão e parte dos jogos)
- 2011: pontos corridos, 10 clubes (tabela sem os gols e parte dos jogos)
- 2012: pontos corridos, 10 clubes (jogos incompletos)
- 2013: pontos corridos, 8 clubes
- 2014: pontos corridos, 10 clubes
- 2015: pontos corridos, 11 clubes
- 2016: pontos corridos, 14 clubes
- 2017 a 2018: pontos corridos, 8 clubes
- 2019: pontos corridos, 6 clubes, três turnos
- 2020: pontos corridos, 7 clubes
- 2021: pontos corridos, 5 clubes (abandonada depois de 3 rodadas)
- 2022: pontos corridos, 7 clubes, três turnos
- 2023 a 2024/25: pontos corridos, 8 clubes
- 2025/26: pontos corridos, 10 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2001: Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 34 edições

**Observações das edições:**

- 1990: só o campeão (a RSSSF não tem a página do ano)
- 1991: só o campeão e o vice (RSSSF laos91: "Champions: Lao Army", "Runners-Up: Public Health Ministry (best ever league finish)")
- 1992: só o campeão (a RSSSF não tem a página do ano)
- 1993: dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Lao Army ganhou o de Vientiane e o Savannakhet (a seleção da província) o outro, jogado em Thakhek; a RSSSF: "the tournaments won 1993 by Savannakhet and 1995 by Pakse were held without Vientiane teams, who were excluded, and apparently organised a second championship"; só os dois campeões (a RSSSF não tem a página do ano)
- 1994: só o campeão (a RSSSF não tem a página do ano)
- 1995: dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Education Team ganhou o de Vientiane e o Pakse (a seleção da cidade) o outro, sem os times de Vientiane, que foram excluídos (RSSSF); só os dois campeões (a RSSSF não tem a página do ano)
- 1996: só o campeão (RSSSF laos96: "Champions: Lao Army")
- 1997: dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Lao Army ganhou o de Vientiane, que a RSSSF diz ter sido "the first official championship, played by 4 teams from Vientiane and 4 from the provinces"; o Sayaboury (a seleção da província) ganhou o outro, jogado em Luang Prabang; só os dois campeões (a RSSSF não tem a página do ano)
- 1998: a RSSSF não sabe se o título do Khammouan Province Team foi de liga ("unclear whether league championship"); entra como na lista (decisão do Guilherme de 23/12/2026, (3)); o Public Health Ministry deixou a liga, onde estava sem interrupção desde pelo menos 1982; só o campeão (RSSSF laos98)
- 2000: o campeão da lista é o vencedor dos 6º Jogos Nacionais (Vientiane, novembro de 2000), "Vientiane Municipality bt Champassak Province" na final, sem o placar; pode não ser a liga (decisão do Guilherme de 23/12/2026, (3)); a RSSSF diz ainda que o National Bank jogou a A-Division (campeão não conhecido) e ganhou o "National Trophy" ("presumably a cup competition, maybe the league title"); só o campeão e o vice, sem o placar da final
- 2001: a National Club Championship de 2001 (o campeão da lista é o Banks, que ganhou a final de 22/03): dois grupos (Pool 1: Banks, Interior Ministry, Luang Prabang Province, Education Ministry e Army; Pool 2: Champassak Province, Vientiane Municipality, Industry Ministry, Khammuan Province e Savannakhet Province), dos quais a RSSSF só tem os dois primeiros de cada, sem números; semifinais "Banks bt Vientiance Municipality" e "Ministry of the Interior bt Champassak Province", sem o placar; a "Championship League 2001" de outubro a dezembro (grupos de 4, sem resultados; "National Bank apparently finished second") fica fora
- 2002: a RSSSF só tem 3 jogos com placar da "L League (First Division) 2002", o campeão e o vice; não há tabela; sem placar na RSSSF, fora dos jogos: Ministry of Information and Culture "-" Lao Army (2002-11-09); sem placar na RSSSF, fora dos jogos: Lao Army "-" National University of Laos (2002-11-20); sem placar na RSSSF, fora dos jogos: Yotha "-" Ministry of the Interior (2002-11-20)
- 2003: a RSSSF tem 11 jogos (rodadas 1, 2, 5? e a última, 7?) e a tabela depois da 2ª rodada (em tabelas_publicadas); a classificação final só tem o campeão; caíram o National Radio (hoje Ministry of Information and Culture) e o Education Ministry; sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao Army (2003-05-11)
- 2004: 11 clubes, dois turnos (o National Radio desistiu antes do começo); o Thongkahnkham South perdeu a repescagem para o Na Video FC (3-2); a matriz de resultados do artigo da Wikipédia tem 15 casas diferentes da RSSSF e não fecha com a tabela do próprio artigo (que é a da RSSSF, igual nos 11 clubes): fica a RSSSF; o Bank 3-0 National University de 16/06 tem a nota "earlier reported 2-3; awarded?" (com o 3-0 a tabela fecha); a lista da RSSSF põe o mesmo clube na frente nos jogos de 8 pares, e nenhuma outra fonte dá o mando (Kanlagna x ?; Lao Army x ?; Lao Police x ?; Lao-American College x ?; National University of Laos x ?; Public Health Ministry x ?; Public Health Ministry x ?; Public Health Ministry x ?): fica a ordem da RSSSF; correção na página da RSSSF: a nota "[earlier reported 2-3; awarded?]" do Bank 3-0 National University (16/06) continua na linha de baixo, na coluna da direita do Public Health Ministry 0-1 National Public Security: juntada na linha do jogo a que pertence; sem artilheiro (não há duas fontes que se conferem, D-75): só a RSSSF (laos04: "Topscorers: 24 Bounlap Khenkittisack (MCTPC)"); a Wikipédia e o transfermarkt não têm
- 2005: 11 clubes, dois turnos; a RSSSF anota entre colchetes os gols da tabela do site do Kanlagna FC, que dão "a total goal difference of +5" (National Public Security 41-25, Lao-American College 47-18, No. 8 Road Construction 9-68); 8 resultados (7 de 6 a 14/06 e um sem data) são inferidos pela RSSSF ("Inferred Results"); o Prime Minister's Office ganhou a repescagem do Trio FC (sem placar); nenhuma outra fonte tem os jogos; a tabela da Wikipédia (copiada da RSSSF) troca os gols do Bank (16-33; a RSSSF 35-16, que os jogos confirmam); a lista da RSSSF põe o mesmo clube na frente nos jogos de 28 pares, e nenhuma outra fonte dá o mando (Bank of Laos x ?; Bank of Laos x ?; Lao Army x ?; Lao Army x ?; Lao Army x ?; Lao Army x ?; Lao Army x ?; Lao Police x ?; Lao Police x ?; Lao Police x ?; Lao Police x ?; Lao-American College x ?; Lao-American College x ?; Lao-American College x ?; Lao-American College x ?; National University of Laos x ?; National University of Laos x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Yotha x ?; Yotha x ?; Yotha x ?; Yotha x ?; Yotha x ?): fica a ordem da RSSSF; correção na página da RSSSF: a nota do jogo dado National University awd Na Video (13/02, "[awarded 0-3, University dns]") continua na linha de baixo, na coluna da direita do Vientiane FC 2-2 MCTPC: juntada na linha do jogo dado; sem artilheiro (não há duas fontes que se conferem, D-75): só a RSSSF (laos05: "Topscorer: 24 Vongsackda Chansavang (Lao Journalists' Association)"); 7 jogo(s) com só o intervalo de datas na RSSSF ("[Jan 5,6]"): sem data, com a nota "data entre ..." (D-228)
- 2005/06: 12 clubes (a lista "(Known) Participants" da RSSSF: Vientiane FC, MCTPC, Ministry of Public Security, Lao-American College, Army, Bank, National University, Lao Journalists' Association, Vilakone, Kavin College, Prime Minister's Office e Vientiane Province); a RSSSF só tem 9 jogos com placar; o Prime Minister's Office desistiu por volta de 18/05; caiu o Vilakone; a classificação final só tem o campeão; sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Yotha (2005-10-01); sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao-American College (2005-10-01); sem placar na RSSSF, fora dos jogos: Lao Army "-" Bank of Laos (2005-10-02); sem placar na RSSSF, fora dos jogos: Ministry of Information and Culture "-" National University of Laos (2005-10-02); sem placar na RSSSF, fora dos jogos: Ministry of Information and Culture "-" Kavin College ([Nov 5 or 12?]); sem placar na RSSSF, fora dos jogos: Lao Police "-" Vientiane FC ([Nov 6 or 13?]); sem placar na RSSSF, fora dos jogos: (desconhecido) "bt" Lao Police ([Nov 5,6]); sem placar na RSSSF, fora dos jogos: (desconhecido) "bt" Prime Minister's Office ([Nov 5,6]); sem placar na RSSSF, fora dos jogos: Lao Army "-" Lao-American College ([Jan 14?]); sem placar na RSSSF, fora dos jogos: Lao Army "-" Prime Minister's Office (2006-01-22); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Lao-American College (2006-04-27); sem placar na RSSSF, fora dos jogos: Lao Army "-" Kavin College (2006-04-29); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Lao Army (2006-06-07); 4 jogo(s) com o dia marcado como incerto na RSSSF ("[Oct 23?]"): fica o dia, com a nota (D-246)
- 2006/07: 10 clubes no começo; o Kavin College e a Vientiane Province desistiram ou foram excluídos ("the league is played with 8 clubs"); a RSSSF só tem 13 jogos com placar, o topo da tabela depois de 11 e de 12 rodadas (o Lao-American College campeão, o Vientiane FC em 2º, 7 pontos atrás, com duas rodadas por jogar) e os dois últimos da tabela final (Ministry of Public Security 7º, à repescagem, e National University 8º, "Relegated", em tabelas_publicadas; "possibly not held as top level extended to 10 clubs"); sem placar na RSSSF, fora dos jogos: Lao-American College "-" Kavin College (2006-12-09); sem placar na RSSSF, fora dos jogos: Lao Army "-" Bank of Laos (2006-12-09); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" National University of Laos (2006-12-10); sem placar na RSSSF, fora dos jogos: Yotha "-" Vientiane Province (2006-12-10); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Lao Army (2007-03-24); sem placar na RSSSF, fora dos jogos: Yotha "-" Bank of Laos (2007-03-24)
- 2008: a "League 2008" (página "Laos 2007/08" da RSSSF), de janeiro a junho de 2008, com 10 clubes; a RSSSF só tem 11 jogos com placar (3 deles da 2ª rodada sem o adversário certo, "MIC/Ezra", fora) e a tabela depois da 3ª rodada (em tabelas_publicadas); a classificação final só tem o campeão ("Army", o Lao Army, decisão do Guilherme de 23/12/2026); sem placar na RSSSF, fora dos jogos: Lao Army "1-0" MIC/Ezra ([Jan 12,13]); sem placar na RSSSF, fora dos jogos: Lao-American College "1-0" Banks/MIC/Ezra ([Jan 12,13]); sem placar na RSSSF, fora dos jogos: Moon the Night "1-0" Banks/MIC/Ezra ([Jan 12,13]); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Ministry of Information and Culture (2008-01-20); sem placar na RSSSF, fora dos jogos: Moon the Night "-" National University of Laos ([tba]); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Yotha (2008-06-15); 4 jogo(s) com só o intervalo de datas na RSSSF ("[Jan 5,6]"): sem data, com a nota "data entre ..." (D-228)
- 2010: 8 clubes, dois turnos (14 rodadas); a RSSSF tem as rodadas 1 a 4, um jogo da 5ª e um da 14ª, a tabela de 28/05 depois de 10 rodadas ("2 mores losses than wins; total goal difference +10", em tabelas_publicadas) e a ordem final ("Final Ranking") com os números só do campeão (14 jogos, 9-2-3, 29 pontos, sem os gols); caiu o City Copy Centre; sem placar na RSSSF, fora dos jogos: Ezra "-" Yotha (2010-03-27); sem placar na RSSSF, fora dos jogos: Lao Police "-" City Copy Centre (2010-03-27); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Bank of Laos (2010-03-28); sem placar na RSSSF, fora dos jogos: Ezra "-" Lao Police (2010-04-03); sem placar na RSSSF, fora dos jogos: Lao-American College "-" Yotha (2010-04-03); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" City Copy Centre (2010-04-04); sem placar na RSSSF, fora dos jogos: Lao Army "-" Bank of Laos (2010-04-04); sem placar na RSSSF, fora dos jogos: Bank of Laos "-" City Copy Centre (2010-04-10); sem placar na RSSSF, fora dos jogos: Lao Army "-" Yotha (2010-04-10); sem placar na RSSSF, fora dos jogos: Lao-American College "-" Lao Police (2010-04-11); sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Ezra (2010-04-11); sem artilheiro (não há duas fontes que se conferem, D-75): só a RSSSF (laos2010: "Topscorer: 17 Lamnao Singto (MPWT)")
- 2011: 10 clubes, dois turnos; a RSSSF tem a tabela final sem os gols (só o saldo do Ezra, +55, e do Army, +36, empatados em pontos) e 11 jogos com placar; sem placar na RSSSF, fora dos jogos: Bank of Laos "-" Vientiane FC (2011-03-26); sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao-American College (2011-03-26); sem placar na RSSSF, fora dos jogos: Lanexang United "-" Lao Army (2011-03-27); sem placar na RSSSF, fora dos jogos: Eastern Star (Laos) "-" Yotha (2011-03-27); sem placar na RSSSF, fora dos jogos: Bank of Laos "-" Lanexang United (2011-04-02); sem placar na RSSSF, fora dos jogos: Yotha "-" Vientiane FC (2011-04-02); sem placar na RSSSF, fora dos jogos: Eastern Star (Laos) "-" Lao Army (2011-04-03); sem placar na RSSSF, fora dos jogos: Lao-American College "-" Pheuanphatthana (2011-04-03); sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao Army (2011-05-01); sem placar na RSSSF, fora dos jogos: Lao Police "-" Ezra; sem placar na RSSSF, fora dos jogos: Lao-American College "-" Yotha (2011-06-18); sem placar na RSSSF, fora dos jogos: Lao Army "-" Vientiane FC (2011-06-18); 1 jogo(s) com o dia marcado como incerto na RSSSF ("[Oct 23?]"): fica o dia, com a nota (D-246)
- 2012: 10 clubes, dois turnos; a RSSSF tem a tabela final publicada ("Reported Final Table", "total goal difference -12") e só 8 jogos
- 2013: o ogol dá Hoang Anh Attapeu 2-1 Eastern Star (a RSSSF 6-2) e Lao Police 10-0 Pheuanphatthana (a RSSSF 19-3), os dois em 12/06; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; SHB Vientiane 1-0 Hoang Anh Attapeu (2013-05-05): mando do ogol (a lista da RSSSF põe o mesmo clube na frente nos dois jogos do par)
- 2014: o ogol dá outro placar em 6 jogos, não tem 2 e dá outras datas em 55 (quase sempre um dia antes); a tabela da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; o SHB Champasak x Hoang Anh Attapeu de 27/04 foi abandonado com 0-0 e jogado de novo em 08/05 (0-3, "replay"); sem placar na RSSSF, fora dos jogos: SHB Vientiane "abd" Hoang Anh Attapeu (2014-04-27) [abandoned at 0-0]; a lista da RSSSF põe o mesmo clube na frente nos jogos de 1 pares, e nenhuma outra fonte dá o mando (Hoang Anh Attapeu x ?): fica a ordem da RSSSF; 1 jogo(s) com o dia marcado como incerto na RSSSF ("[Oct 23?]"): fica o dia, com a nota (D-246)
- 2015: o ogol dá ao IDSEA Champasak United o nome do SHB Vientiane (os 20 jogos dele e 4 do SHB ficam sem par) e outro placar em 3 jogos; a tabela da Wikipédia tem um gol a mais no SHB Vientiane e no EDL; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; Lao Toyota e Lanexang United empataram em pontos (48), e o título foi pelo confronto direto ("[2 1 1 0 3-1 4]", RSSSF); Savan United 2-1 Eastern Star (Laos) (2015-05-24): mando do ogol (a lista da RSSSF põe o mesmo clube na frente nos dois jogos do par); FC Chanthabouly 3-1 EDL (2015-06-24): mando do ogol (a lista da RSSSF põe o mesmo clube na frente nos dois jogos do par); a lista da RSSSF põe o mesmo clube na frente nos jogos de 1 pares, e nenhuma outra fonte dá o mando (Lanexang United x ?): fica a ordem da RSSSF; sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2015 Lao Premier League: Kazuo Homma, Lao Toyota, 17); o transfermarkt não tem a lista
- 2016: o ogol não tem jogos; a tabela da Wikipédia dá 60-83 de gols ao IDSEA Champasak United (a RSSSF 19-60, que os jogos confirmam); sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2016 Lao Premier League: Abu Kamara, 19); o transfermarkt não tem a lista
- 2017: nove clubes, entre eles o campeão de 2016, Lanexang United, desistiram antes do começo pelo escândalo de manipulação de resultados; 8 clubes, dois turnos; a tabela da Wikipédia dá 46-10 ao Lao Toyota e 21-31 ao Vientiane United (a RSSSF 48-12 e 21-39, que os jogos da RSSSF e do ogol confirmam); o Police x TIP Savan de 01/07 foi abandonado ("at 1-1?") e jogado de novo em 02/08 (3-2, "replay"); sem placar na RSSSF, fora dos jogos: Lao Police "abd" TIP Savan (2017-07-01) [abandoned (at 1-1?) in second half]
- 2018: o Luang Prabang United 2-2 Police (17/05, "postponed from Mar 11 due to crash Police bus on way to Luang Prabang on Mar 8", RSSSF) e o Lao Army 3-2 Police (09/05) o ogol dá em 10/03, sem par na conferência; correção na página da RSSSF: a nota do Luang Prabang United 2-2 Police (17/05, adiado de 11/03) continua em duas linhas, a última na linha do título da 4ª rodada: juntada na linha do jogo
- 2019: 6 clubes, três turnos (15 rodadas); o Young Elephant x Lao Army de 17/08 foi interrompido pela chuva aos 81 minutos, com 3-1, e os 9 minutos restantes foram jogados em 18/08 (4-1, o placar final, como a RSSSF e o ogol); o ogol dá 4 jogos do Lao Toyota de março a maio, e a RSSSF de junho a julho (adiados, ao que parece), sem par na conferência
- 2020: sem artilheiro (não há duas fontes que se conferem, D-75): a Wikipédia (2020 Lao League 1) dá o Keoviengphet Liththideth com 10 e o transfermarkt (saison_id 2019) dá o Laércio (Lao Toyota) e o Keoviengphet Lithideth (Master 7) com 12
- 2021: abandonada pela covid-19 depois de 3 rodadas, sem campeão; a classificação é a tabela do abandono ("Table at abandonment", 6 jogos; 4 jogos da 3ª rodada não foram jogados); sem placar na RSSSF, fora dos jogos: FC Chanthabouly "-" Ezra ([not played]); sem placar na RSSSF, fora dos jogos: Lao Army "-" Young Elephant ([not played]); sem placar na RSSSF, fora dos jogos: Viengchanh "-" Ezra ([not played]); sem placar na RSSSF, fora dos jogos: Young Elephant "-" FC Chanthabouly ([not played])
- 2022: 7 clubes, três turnos (21 rodadas); o ogol não tem jogos; a tabela da Wikipédia ("update=20 August 2022") tem outros gols em todos os 7 clubes, com as mesmas vitórias, empates e derrotas; com os placares da RSSSF a tabela dela fecha; fica a RSSSF, menos o Master 7 x Ezra de 17/08/2022, 2-2 pelo transfermarkt e pelo Soccerway (a RSSSF 1-1): a tabela da RSSSF fica com um gol pró e um contra a menos no Master 7 (36-22) e no Ezra (28-24) (LAO1-003); Master 7 x Ezra: corrigido: 2-2 pelo transfermarkt (gesamtspielplan LAO1 2021, "Master 7 FC 2-2 Ezra FC") e pelo Soccerway ("BIS 2-2 Ezra", 17/08/2022); a RSSSF dá 1-1 (e a tabela dela fecha com o 1-1); correção na página da RSSSF: o índice do topo da página escreve "LFF Lao Ford Cup Cup 2022" ("Cup" repetido) e o título da copa é "LFF Lao Ford Cup 2022": sem a correção, os jogos da copa entravam na liga; correção na página da RSSSF: "Rouund 17" é a 17ª rodada
- 2023: correção na página da RSSSF: a 14ª rodada (a última) foi em 2 de julho, e não em 2 de abril ("Round 14 [Apr 2]"; com 2 de abril o Namtha United e o Champasak jogavam duas vezes no mesmo dia, também na 6ª rodada): o artigo da temporada na Wikipédia ("Viengchanh 0–18 Luang Prabang (2 July 2023)") e os do Luang Prabang FC e do Mazda GB ("On 2 July 2023, Luang Prabang defeated Viengchanh FC 18–0"); o ogol copia o 2 de abril
- 2024/25: o ogol dá outro placar em 10 jogos (6 deles 0-0, que parecem jogos sem o placar lançado, e o Ezra 12-0 Viengchanh de 03/11 invertido); a tabela da Wikipédia tem outros gols no Lao Army e no Namtha United; com os placares da RSSSF a tabela dela fecha; fica a RSSSF
- 2025/26: o Master 7 joga como BIS Master ("Master 7 FC were renamed BIS Master FC", RSSSF); o transfermarkt dá um id novo ao BIS Master e a Wikipédia en ("BIS Football Club") dá "founded 2025", mas também "formerly known as Master": fica o mesmo clube (LAO1-005); o ogol não tem o Savannakhet FC 0-4 Lao Army de 14/02/2026; a matriz da Wikipédia dá Master 7 1-2 Namtha United (a RSSSF e o ogol 0-2); a tabela da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; Champasak Avenir x Master 7: corrigido: data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01; Viengchanh x Luang Prabang FC: corrigido: data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01; Savannakhet FC x Young Elephant: corrigido: data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Lao Army: 8
- FC Chanthabouly: 5
- Yotha: 4
- Bank of Laos: 2
- Vientiane FC: 2
- Young Elephant: 2
- Ezra: 2
- Education Team: 1
- Khammouan Province: 1
- Vientiane Municipality: 1
- Lao-American College: 1
- Lao Police: 1
- SHB Vientiane: 1
- Hoang Anh Attapeu: 1
- Lanexang United: 1
- Sem campeão: 2021

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1990 | Lao Army | — |
| 1991 | Lao Army | Public Health Ministry |
| 1992 | Lao Army | — |
| 1993 | Lao Army | — |
| 1994 | Lao Army | — |
| 1995 | Education Team | — |
| 1996 | Lao Army | — |
| 1997 | Lao Army | — |
| 1998 | Khammouan Province | — |
| 2000 | Vientiane Municipality | Champasak Province |
| 2001 | Bank of Laos | Ministry of the Interior |
| 2002 | Yotha | Vientiane Municipality |
| 2003 | Yotha | — |
| 2004 | Yotha | Lao-American College |
| 2005 | Vientiane FC | Yotha |
| 2005/06 | Vientiane FC | — |
| 2006/07 | Lao-American College | — |
| 2008 | Lao Army | — |
| 2010 | Bank of Laos | Lao Police |
| 2011 | Yotha | Bank of Laos |
| 2012 | Lao Police | Yotha |
| 2013 | SHB Vientiane | Hoang Anh Attapeu |
| 2014 | Hoang Anh Attapeu | FC Chanthabouly |
| 2015 | FC Chanthabouly | Lanexang United |
| 2016 | Lanexang United | FC Chanthabouly |
| 2017 | FC Chanthabouly | Lao Police |
| 2018 | FC Chanthabouly | Lao Police |
| 2019 | FC Chanthabouly | Master 7 |
| 2020 | FC Chanthabouly | Master 7 |
| 2021 | — | — |
| 2022 | Young Elephant | Master 7 |
| 2023 | Young Elephant | Master 7 |
| 2024/25 | Ezra | Young Elephant |
| 2025/26 | Ezra | Young Elephant |

**Rebaixados marcados na classificação:** 11 em 7 edições (só onde a tabela publicada marca a queda); quem mais caiu: Ministry of Information and Culture (1), Education Ministry (Laos) (1), Thongkahnkham South (1), Net-Tech (1), Public Health Ministry (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/lao-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 6)

- **2004 · 1:** «National University          [earlier reported 2-3;
Public Health Ministry    0-1  National Public Security      awarded?]» → «National University          [earlier reported 2-3; awarded?]
Public Health Ministry    0-1  National Public Security»: a nota "[earlier reported 2-3; awarded?]" do Bank 3-0 National University (16/06) continua na linha de baixo, na coluna da direita do Public Health Ministry 0-1 National Public Security: juntada na linha do jogo a que pertence
- **2005 · 1:** «Na Video                  [awarded 0-3, 
Vientiane FC              2-2  MCTPC                      University dns]» → «Na Video                  [awarded 0-3, University dns]
Vientiane FC              2-2  MCTPC»: a nota do jogo dado National University awd Na Video (13/02, "[awarded 0-3, University dns]") continua na linha de baixo, na coluna da direita do Vientiane FC 2-2 MCTPC: juntada na linha do jogo dado
- **2018 · 1:** «Police                     [postponed from Mar 11 due
                                                           to crash Police bus on way
Round 4                                                    to Luang Prabang on Mar 8]» → «Police                     [postponed from Mar 11 due to crash Police bus on way to Luang Prabang on Mar 8]
Round 4»: a nota do Luang Prabang United 2-2 Police (17/05, adiado de 11/03) continua em duas linhas, a última na linha do título da 4ª rodada: juntada na linha do jogo
- **2022 · 1:** «LFF Lao Ford Cup Cup 2022» → «LFF Lao Ford Cup 2022»: o índice do topo da página escreve "LFF Lao Ford Cup Cup 2022" ("Cup" repetido) e o título da copa é "LFF Lao Ford Cup 2022": sem a correção, os jogos da copa entravam na liga
- **2022 · 2:** «Rouund 17 [Aug 7]» → «Round 17 [Aug 7]»: "Rouund 17" é a 17ª rodada
- **2023 · 1:** «Round 14 [Apr 2]» → «Round 14 [Jul 2]»: a 14ª rodada (a última) foi em 2 de julho, e não em 2 de abril ("Round 14 [Apr 2]"; com 2 de abril o Namtha United e o Champasak jogavam duas vezes no mesmo dia, também na 6ª rodada): o artigo da temporada na Wikipédia ("Viengchanh 0–18 Luang Prabang (2 July 2023)") e os do Luang Prabang FC e do Mazda GB ("On 2 July 2023, Luang Prabang defeated Viengchanh FC 18–0"); o ogol copia o 2 de abril

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 12)

- **2004:** a matriz de resultados do artigo da Wikipédia tem 15 casas diferentes da RSSSF e não fecha com a tabela do próprio artigo (que é a da RSSSF, igual nos 11 clubes): fica a RSSSF; o Bank 3-0 National University de 16/06 tem a nota "earlier reported 2-3; awarded?" (com o 3-0 a tabela fecha)
- **2005:** nenhuma outra fonte tem os jogos; a tabela da Wikipédia (copiada da RSSSF) troca os gols do Bank (16-33; a RSSSF 35-16, que os jogos confirmam)
- **2013:** o ogol dá Hoang Anh Attapeu 2-1 Eastern Star (a RSSSF 6-2) e Lao Police 10-0 Pheuanphatthana (a RSSSF 19-3), os dois em 12/06; com os placares da RSSSF a tabela dela fecha; fica a RSSSF
- **2014:** o ogol dá outro placar em 6 jogos, não tem 2 e dá outras datas em 55 (quase sempre um dia antes); a tabela da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; o SHB Champasak x Hoang Anh Attapeu de 27/04 foi abandonado com 0-0 e jogado de novo em 08/05 (0-3, "replay")
- **2015:** o ogol dá ao IDSEA Champasak United o nome do SHB Vientiane (os 20 jogos dele e 4 do SHB ficam sem par) e outro placar em 3 jogos; a tabela da Wikipédia tem um gol a mais no SHB Vientiane e no EDL; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; Lao Toyota e Lanexang United empataram em pontos (48), e o título foi pelo confronto direto ("[2 1 1 0 3-1 4]", RSSSF)
- **2016:** o ogol não tem jogos; a tabela da Wikipédia dá 60-83 de gols ao IDSEA Champasak United (a RSSSF 19-60, que os jogos confirmam)
- **2017:** a tabela da Wikipédia dá 46-10 ao Lao Toyota e 21-31 ao Vientiane United (a RSSSF 48-12 e 21-39, que os jogos da RSSSF e do ogol confirmam); o Police x TIP Savan de 01/07 foi abandonado ("at 1-1?") e jogado de novo em 02/08 (3-2, "replay")
- **2018:** o Luang Prabang United 2-2 Police (17/05, "postponed from Mar 11 due to crash Police bus on way to Luang Prabang on Mar 8", RSSSF) e o Lao Army 3-2 Police (09/05) o ogol dá em 10/03, sem par na conferência
- **2019:** o Young Elephant x Lao Army de 17/08 foi interrompido pela chuva aos 81 minutos, com 3-1, e os 9 minutos restantes foram jogados em 18/08 (4-1, o placar final, como a RSSSF e o ogol); o ogol dá 4 jogos do Lao Toyota de março a maio, e a RSSSF de junho a julho (adiados, ao que parece), sem par na conferência
- **2022:** o ogol não tem jogos; a tabela da Wikipédia ("update=20 August 2022") tem outros gols em todos os 7 clubes, com as mesmas vitórias, empates e derrotas; com os placares da RSSSF a tabela dela fecha; fica a RSSSF, menos o Master 7 x Ezra de 17/08/2022, 2-2 pelo transfermarkt e pelo Soccerway (a RSSSF 1-1): a tabela da RSSSF fica com um gol pró e um contra a menos no Master 7 (36-22) e no Ezra (28-24) (LAO1-003)
- **2024/25:** o ogol dá outro placar em 10 jogos (6 deles 0-0, que parecem jogos sem o placar lançado, e o Ezra 12-0 Viengchanh de 03/11 invertido); a tabela da Wikipédia tem outros gols no Lao Army e no Namtha United; com os placares da RSSSF a tabela dela fecha; fica a RSSSF
- **2025/26:** o ogol não tem o Savannakhet FC 0-4 Lao Army de 14/02/2026; a matriz da Wikipédia dá Master 7 1-2 Namtha United (a RSSSF e o ogol 0-2); a tabela da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os placares da RSSSF a tabela dela fecha; fica a RSSSF

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 4)

- **2022 · 2022-08-17 · Master 7 · Ezra:** [gm = 2, gv = 2] 2-2 pelo transfermarkt (gesamtspielplan LAO1 2021, "Master 7 FC 2-2 Ezra FC") e pelo Soccerway ("BIS 2-2 Ezra", 17/08/2022); a RSSSF dá 1-1 (e a tabela dela fecha com o 1-1)
- **2025/26 · 2026-01-17 · Champasak Avenir · Master 7:** [data = 2026-01-18] data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01
- **2025/26 · 2026-01-17 · Viengchanh · Luang Prabang FC:** [data = 2026-01-18] data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01
- **2025/26 · 2026-01-17 · Savannakhet FC · Young Elephant:** [data = 2026-01-18] data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01

### Identidade dos clubes

Regras em `coleta/lao-1/clubes_lao.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga de Laos: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são as notas
das páginas da RSSSF ("[*] Laolangxang were renamed Lanexang Intra FC", "NB: MPWT aka Yotha aka MCTPC"), a nota da
lista de campeões (laoschamp.html: "The 2001 and 2010 champions Bank(s) are identical"), os artigos dos clubes na
Wikipédia em inglês (wikipedia/clubes/) e o código do clube no ogol. As regras foram conferidas casando a tabela da
RSSSF com os jogos e com a tabela da Wikipédia pelos números. Decisões do Guilherme de 23/12/2026 (4): "Army" de 2008 =
Lao Army; Telecom and Transportation = MCTPC = MPWT = Yotha; Banks 2001 = Bank of Laos; Lao Toyota = FC Chanthabouly;
National Public Security = MPS = Lao Police.

Os casos:
- Lao Army = Army = Army FC = Lao People's Army Club (2001) = Laos Army FC (ogol): o time do Ministério da Defesa, campeão
  de 1990 a 1997 e de 2008 ("Army" na lista de campeões; decisão (4)).
- Bank of Laos = Bank = Banks = Bank FC = National Bank (2001): "The 2001 and 2010 champions Bank(s) are identical"
  (RSSSF); o artigo da Wikipédia ("Bank FC") conta os títulos de 2001 e 2010.
- Yotha = MCTPC (Ministry of Communication, Transportation, Post and Construction; "MCFPC" em 2002 é erro de digitação) =
  Telecom and Transportation (2002 a 2004 na lista) = MPWT (Ministry of Public Works and Transport, 2008 a 2011) = YOTHA
  (2012 a 2014): "MPWT aka Yotha aka MCTPC" (RSSSF 2010), "MPWT were renamed YOTHA" (RSSSF 2012); o artigo da Wikipédia
  ("Yotha F.C.") conta a mesma história. Fica com 4 títulos (2002, 2003, 2004 e 2011).
- Lao Police = National Public Security (2003 a 2005) = Security Ministry (2003) = Ministry of Public Security (MPS,
  2005/06 a 2010) = Police = Lao Police Club: "Ministry of Public Security (MPS) [formerly National Public Security]"
  (RSSSF 2005/06), "MPS aka Police" (RSSSF 2010).
- Vientiane FC = Vientiane Capital (2010, 2011; "aka Nakhon Luang"): a RSSSF chama o mesmo clube de "Vientiane FC" nos
  jogos de 2011 e de "Vientiane Capital" na tabela final; o clube de 2010 ("Vientiane Capital") é o de 2011 e o de
  2012 ("Vientiane FC"); o artigo da Wikipédia "Vientiane F.C." é o do "Vientiane Capital Football Club", com os títulos
  de 2005 e 2006, e o do Mazda GB diz "the historical Vientiane F.C. (also known as Vientiane Capital)". Confirmado em
  24/12/2026: o artigo "Vientiane F.C." é o do "Vientiane Capital Football Club" (fundado em 1990, da federação de
  futebol de Vientiane) e conta os títulos de 2005 e 2006, ganhos como "Vientiane FC"; o blog Lao Football Fanclub
  (calendário de 2010) chama o clube de "Vientiane Capital" (data/cache/ident-lao-1/).
- Vientiane Municipality (2000 a 2003) fica à parte, como o escopo aprovado: era também a seleção da capital nos Jogos
  Nacionais de 2000. Pela lista de clubes, ele é o único de 2003 que falta em 2004, quando entra o Vientiane FC (a
  RSSSF não diz que é o mesmo; sem fonte em 24/12/2026: a RSSSF, a Wikipédia e o blog Lao Football Fanclub não ligam
  os dois. O Vientiane Capital FC diz "founded 1990", o que deixa a dúvida aberta).
- Ministry of Information and Culture (MIC, 2008) = Lao Journalists' Association (LJA, 2005 a 2006/07) = National Radio
  (2002, 2003): "Lao Journalists' Association FC are a new name for National Radio FC" (RSSSF 2005), "MIC new name for
  Lao Journalists' Association (LJA)" (RSSSF 2008).
- Lanexang United = Lao Lane Xang (2011) = Lao Lanexang (2012) = Laolangxang (2013) = Lanexang Intra (2014) = Lane Xang
  Intra (ogol): "Laolangxang were renamed Lanexang Intra FC" (RSSSF 2014), "Lanexang Intra FC were renamed Lanexang
  United FC" (RSSSF 2015); a Wikipédia liga "Lao Lane Xang FC" ao artigo do Lanexang United nas tabelas de 2012 a 2014
  (o artigo diz "founded 2014"). Confirmado em 24/12/2026 pela lista de fundação da RSSSF (laosfound.html, de
  18/03/2025): "2005 Lanexang United FC (Vientiane) [founded as Lao Lanexang FC]"; o 2014 é o ano do nome Lanexang Intra.
- FC Chanthabouly = Lao Toyota (2014 a 2020): "Lao Toyota FC were renamed FC Chanthabouly" (RSSSF 2021); decisão (4).
  Nome sem o patrocinador (Toyota).
- National University of Laos = National University (2002 a 2005/06) = NUoL (2008) = NUOL (2016, 2017): o time da
  universidade, "NUOL denotes National University of Laos" (RSSSF 2016).
- Pheuanphatthana = Friends Development (2011, 2012) = Friend Development (2013): "Pheuanphatthana FC aka Friends
  Development" (RSSSF 2012).
- Savan United = Savannakhet FC (2014) = Savan FC (2015): "Savannakhet FC were renamed Savan FC" (RSSSF 2015), "Savan FC
  were renamed Savan United FC" (RSSSF 2016). O ogol dá ao Savannakhet de 2014 e 2015 o mesmo código (83422) do TIP Savan
  de 2017 e do Savannakhet FC de 2025/26, e outro (224615) ao Savan United de 2017 e 2018: fica a RSSSF.
- Savannakhet FC (2025/26) é outro clube: novo na liga ("[N]", RSSSF), do grupo Zelos. A Wikipédia liga o "Savan FC"
  de 2014 ao artigo dele. Confirmado em 24/12/2026 pela lista de fundação da RSSSF (laosfound.html), que tem duas
  entradas: "1993 Savannakhet FC (Savannakhet)" e "2010 Savan United FC (Savannakhet) [founded as Savannakhet FC]"; o
  artigo do Savannakhet Zelos dá "founded 1993", e não 2010. TIP Savan (2017, "[N]"; "2014 Tip Savan FC" na mesma lista)
  também é outro.
- SHB Vientiane = SHB Champasak (2013, 2014): "SHB Champasak were relocated to Vientiane" (RSSSF 2015). O CSC Champa de
  2016 é outro clube: a RSSSF diz que o SHB "apparently returned to Champasak and were renamed CSC Champa FC", mas o
  artigo da Wikipédia diz que o SHB Vientiane se desfez em 2016 ("withdrew from the 2016 Lao Premier League and
  dissolved") e o do CSC Champa diz "founded 2016". Confirmado em 24/12/2026 pelo ZNews de 20/03/2016 (fonte do
  artigo): "CLB SHB Vientiane (tiền thân là SHB Champasak) đã không còn duy trì hoạt động sau khi mùa bóng 2015 kết thúc"
  (o SHB parou depois de 2015). Nome com o do dono (o banco SHB), como nas fontes.
- Champasak Avenir = IDSEA Champasak United (2015 a 2017; "Idsea Champasak" e "Champasak United" no ogol) = Champasak FC
  (2022 a 2024/25): o artigo da Wikipédia conta a história desde 2015 ("established in 2015 ... rebranded to Champasak
  Avenir in 2025"); "Champasak FC were renamed Champasak Avenir FC" (RSSSF 2025/26).
- Viengchanh = Mazda Laos GB (2025/26): "Viengchanh FC were renamed Mazda Laos GB FC" (RSSSF 2025/26); nome sem o
  patrocinador (Mazda). O artigo da Wikipédia diz que é "a separate entity from the historical Vientiane F.C.".
- Master 7 = BIS Master (2025/26): "Master 7 FC were renamed BIS Master FC" (RSSSF 2025/26); fica o nome das 6 temporadas
  de 2018 a 2024/25 (o "BIS" entrou com o novo dono). O transfermarkt dá um id novo em 2025/26 ("BIS Master FC" 133178;
  o Master 7 é o 66242) e a Wikipédia en ("BIS Football Club") diz "formerly known as Master", mas "founded = 2025" no
  quadro: fica a junção (a RSSSF e o "formerly known as Master" contam uma história só; o Soccerway chama o Master 7 de
  "BIS" também em 2019 e 2022), com a nota na edição de 2025/26 (LAO1-005, 02/01/2027); se aparecer prova de compra da
  vaga, D-29 a (outro clube).
- Luang Prabang FC (Luangprabang FC, 2022 em diante) ≠ Luang Prabang United (2018): o artigo da Wikipédia diz que o
  Luang Prabang FC foi fundado em 2022 pela província; o ogol usa o nome e o código do Luang Prabang United (231238) nas
  duas fases. Confirmado em 24/12/2026: o site do clube (luangprabangfc.com) diz "Founded in 2022", e a lista de
  fundação da RSSSF dá "2018 Luang Prabang United FC".
- Vientiane United (2017) e Vientiane FT (2020) são clubes à parte ("[N]" na RSSSF); o ogol chama os dois de "Vientiane"
  (código 46313).
- Eastern Star (Laos) = Eastern Star Bilingual (School) FC: "(Laos)" porque o nome já existe no banco.
- Ezra = Ezra Training Centre (2011); Young Elephant = Young Elephants (ogol, Wikipédia); EDL = Electricité du Laos;
  DK FC = Dragon King; Lao-American College = LAC = LAC Tigers; Kavin College = Kevin College (2006/07); No. 8 Road
  Construction = Road Construction No 8.
- As seleções de província dos anos 90 e dos Jogos Nacionais (Savannakhet Province em 1993, Pakse em 1995, Sayaboury
  Province em 1997, Khammouan Province em 1998, Champasak Province em 2000 e 2001) não são os clubes de hoje com o nome
  da província (Savannakhet FC, Champasak Avenir).
- Education Team (1995, o campeão do torneio de Vientiane) fica à parte do Education Ministry de 2003 (a RSSSF conta
  à parte; sem ligação clara).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (província), país).
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1999 e 2009; a 2026/27; a Prime Minister's Cup, a LFF Cup (Commando LFF Cup, Lao Ford Cup), a Celebration Football Tournament, a Minister Cup, o Trio Cup, o PSI Cup e as outras copas; os Jogos Nacionais (menos o de 2000, a edição da lista); a Championship League de outubro a dezembro de 2001; a 2ª divisão (Lao League 2, Division One) e a repescagem.
- **Edições sem jogos:** 10 (1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2000).
- **Edições sem jogos** (10): 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2000.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Autores e cartões: o ogol não os tem; de 2013 em diante só as fichas do transfermarkt, jogo a jogo (não feito); antes de 2013 não há fonte.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/lao-1.md`):

- LAO1-001 (baixa) B rebaixado readmitido (D-18 d x D-269) — 2012: RSSSF laos2012: "10.Eastern Star FC ... Relegated" e "as Eastern Star FC were readmitted, this left the league with 8 clubs". Pela D-269 (30/12) o rebaixado em campo que fica pela desistência de outro fica marcado, com a
- LAO1-002 (baixa) B rebaixados só na observação (classificação parcial) — 2003; 2005/06: RSSSF laos03 ("Relegated: National Radio and Education Ministry") e laos06 ("Relegated: Vilakone FC") | SUGESTÃO: linha na classificação com situacao=rebaixado e sem números (se o formato aceitar linha sem posição; senão
- LAO1-003 (baixa) C placares, mando e datas x transfermarkt — 2013; 2015; 2017; 2019; 2022; 2025/26: transfermarkt (LAO1, 12 temporadas de 2013 a 2025/26; fonte que a coleta usou só para hora e artilheiro): 902 jogos casados, 884 iguais. Diferenças: placar 2022 Master 7 2-2 Ezra; mando trocado em 11 (nos 3 do ogol o TM 
- LAO1-004 (baixa) C jogos (resultado sem placar "bt"/"lt" fora) — 2001; 2002; 2006/07: RSSSF laos01, laos02, laos07. A regra das outras coletas (RC5-084) e da nmi-1: "bt"/"lt" = vit_m/vit_v; o painel já mostra esses códigos. Em 2001 a classificação (3º Vientiane Municipality pela disputa do 3º) usa um jogo
- LAO1-005 (baixa) E clubes (identidade a confirmar) — 2025/26: transfermarkt: id novo em 2025/26 ("BIS Master FC" 133178; o Master 7 é o 66242 de 2018 a 2024/25); Wikipédia en "BIS Football Club": "formerly known as Master", mas "founded = 2025" no quadro. O mesmo vale para o "GB Fo

## 10. Arquivos e comandos

Código em `coleta/lao-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga de Laos para data/coleta/lao-1/ogol/: |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Laos para data/coleta/lao-1/rsssf/: a lista de campeões (laoschamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/lao-1/wikipedia/: |
| `campeoes.py` | Campeão, co-campeão e vice de cada edição da liga de Laos. |
| `clubes_lao.py` | Clubes da liga de Laos: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade. |
| `explicacoes.py` | Correções e casos especiais da liga de Laos, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Laos, já com o nome de exibição dos clubes (clubes_lao.py). |
| `importar.py` | Monta o pacote do Campeonato Laosiano (lao-1) em data/coleta/lao-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Laos (data/coleta/lao-1/rsssf/, pasta tablesl/ da RSSSF). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/lao-1.md) a partir do pacote e de data/coleta/lao-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/lao-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-lao-1/`.
- Pacote: `data/coleta/lao-1/pacote/`; relatório: `docs/coleta/lao-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/lao-1/baixar_ogol.py
python coleta/lao-1/baixar_rsssf.py
python coleta/lao-1/baixar_wikipedia.py
python coleta/lao-1/importar.py
python coleta/lao-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py lao-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

