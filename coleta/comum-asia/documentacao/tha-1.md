# Campeonato Tailandês (`tha-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/tha-1/pacote/`, do código `coleta/tha-1/` e do relatório `docs/coleta/tha-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 29, de 1996/97 a 2025/26; 2 sem jogos.
- **Jogos:** 5867 (5867 com placar); **gols:** 15909; **gols com autor:** 10334 (65%); **cartões:** 0.
- **Clubes:** 54; **artilheiros:** 29 edições com artilheiro (32 linhas, com empates).
- **Classificação final:** 29 edições; **tabelas publicadas guardadas para conferência:** 441 linhas.
- **No banco:** sim; **último commit do pacote:** 8f938ad0.
- **Observação da competição:** Thailand Soccer League (1996/97-1997), Thai Premier League (1998-2000, 2009-2016), Thai League (2001/02-2004/05), Thailand Premier League (2006-2008) e Thai League 1 (2017 em diante)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 29, de 1996/97 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026: só a liga): 1996/97 e 1997; 1998 a 2000; 2001/02 a 2004/05; 2006 a 2019; 2020/21 a 2025/26 (sem 2005). A temporada é a escrita: 1996/97 e 1997 terminam no mesmo ano. Campeão, vice e 3º: a lista da Wikipédia em inglês ("List of Thai football champions"). 2016 interrompida pela morte do rei (tabela do dia 13/10 como final). Títulos: Buriram United 12, Muangthong United 4, Air Force United 2, Police Tero 2, Krung Thai Bank 2, Bangkok Bank 1, BBCU 1, Thailand Tobacco Monopoly 1, Bangkok United 1, Chonburi 1, Chiangrai United 1, BG Pathum United 1.

**Fontes:** RSSSF (`data/coleta/tha-1/rsssf/`, pasta `tablest/` do site; o nome do arquivo não segue o ano, ver `ARQUIVO` no `ler_rsssf.py`; 1997 sem página; jogos de 1996/97 (43 conhecidos), 1999 (primeiras rodadas), 2000 a 2010 e 2013 em diante; autores dos gols em poucos jogos); ogol (competição "liga-tailandesa", jogos de 2009 a 2025/26, menos 2016: `data/coleta/tha-1/ogol/` e `data/cache/ogol-tha-1/`); Wikipédia em inglês (campeões, artigos das 29 temporadas, com a tabela final até 2016 e a matriz de resultados de 2007 a 2016 e de 2025/26, e os artigos dos clubes, em `data/coleta/tha-1/wikipedia/`). A ESPN não tem a liga. Desde a revisão de 16/12/2026 (`docs/revisao/tha-1.md`): transfermarkt (lista de artilheiros de 2013 a 2024/25, `data/cache/tm-tha-1/`) e as fontes que a revisão usou (transfermarkt, Soccerway e Wikipédia th, citadas nas provas do `coleta/tha-1/explicacoes.py`). Desde as pendências de fonte de 25/12/2026: transfermarkt, páginas de rodada ("spieltag", 415 páginas de 2013 a 2025/26; `tm_rodadas.py`, `data/coleta/tha-1/transfermarkt/`): autores dos gols (10167 gols, de 3273 jogos) e público; site oficial da Thai League (API pública do thaileague.co.th, 2019 a 2025/26; `site_oficial.py`, `data/coleta/tha-1/thaileague/`): estádio (1679 jogos) e público; a federação (fat.or.th/web/tplAAAA.php, 1996 a 2007, pelo archive.org): tabela oficial e o artilheiro de 1997; o Soccerway pelo feed completo da temporada (o jogo que faltava em 2001/02, conferências de 2011 e 2012; e, pela D-228, a data do replay de 2003/04, do cache da revisão); a lista de artilheiros por temporada da Wikipédia th (artigo "ไทยลีก": 1997, 2010 e 2011).

**Clubes:** 54. Nome atual (ou o último), sem patrocinador. Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no `coleta/tha-1/clubes_tha.py`): Buriram United = PEA; Samut Prakan City = Pattaya United = Coke-Bangpra; Super Power Samut Prakan = Osotspa; Port = Port Authority; Navy = Royal Thai Navy; Police Tero = BEC Tero Sasana; pela revisão de 16/12/2026 (decisões D-90 a D-93): Air Force United (Royal Thai Air Force / Air Force Central; nome trocado pelo Guilherme em 24/12) ≠ Uthai Thani (vaga vendida em 2019; os títulos de 1997 e 1999 são do Air Force), BBCU = Sinthana, RBAC = Stock Exchange of Thailand = Bangkok Metropolitan Administration = Rattana Bundit, Sisaket = Esan United (o "Sisaket United" do ogol de 2014-2017); separados: Krung Thai Bank ≠ BG Pathum United (vaga vendida) e Police United ≠ Police Tero (fusão).

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo abandonado sem placar dado e jogo anulado (Esan United, 2013) ficam de fora. Jogos: da RSSSF até 2008 e em 2016, do ogol nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Correções com prova em `coleta/tha-1/explicacoes.py`. Classificação: a tabela da RSSSF (a da Wikipédia em 1997), com o campeão e o vice em cima; 1996/97 com os semifinalistas da fase final em 3º e 4º. 3 pontos por vitória em todas. Rebaixado: o marcado na tabela da RSSSF e os 13 que ela não marca (redução da liga em 1996/97 e 2001/02, repescagem; `REBAIXADOS`). Artilheiro: o da lista de campeões da Wikipédia en, nas temporadas em que o transfermarkt, a Wikipédia th ou a federação dão o mesmo jogador com os mesmos gols (regra D-75); 2025/26, que a en ainda não tem, pela soma dos gols do transfermarkt e pela th. Hora: a da Tailândia (o ogol dá a de Brasília; igual à do site oficial em 1.669 de 1.678 jogos de 2019 a 2025/26). Autores dos gols do transfermarkt só nos jogos com o mesmo placar e com os gols somando o placar; público do site oficial (2019 em diante) e do transfermarkt (2013 a 2018). Data (regra D-228, 25/12/2026): jogo com intervalo de datas na página da RSSSF fica sem data, com "data entre X e Y (a página dá só o intervalo)" na observação: 5 jogos (1996/97, o bloco "23/25- 1-97"); com o dia exato de outra fonte, fica o dia: o replay de 2003/04 ("[Mar 7-11?]") em 11/03/2004, pelo Soccerway.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 25.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (4): 1996/97, 1997, 1998, 1999.
- **Edições com menos jogos que o esperado:** 1996/97 (44 de 306), 1999 (58 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 4 | 102 | 95% | 0% | 57% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 1386 | 100% | 17% | 90% | 0% | 0% | 0% | 5% | 0.0 |
| 2010s | 10 | 2939 | 100% | 52% | 100% | 8% | 0% | 71% | 74% | 0.0 |
| 2020s | 6 | 1440 | 100% | 100% | 100% | 100% | 0% | 94% | 99% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1996/97: 18 clubes
- 1997 a 2001/02: 12 clubes
- 2002/03 a 2004/05: 10 clubes
- 2006: 12 clubes
- 2007 a 2010: 16 clubes
- 2011 a 2012: 18 clubes
- 2013: 17 clubes
- 2014: 20 clubes
- 2015 a 2018: 18 clubes
- 2019 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1996/97 a 2025/26: 3

**Nome oficial:**

- 1996/97 a 1997: Thailand Soccer League <ano>
- 1998 a 2000: Thai Premier League <ano>
- 2001/02 a 2004/05: Thai League <ano>
- 2006 a 2008: Thailand Premier League <ano>
- 2009 a 2015: Thai Premier League <ano>
- 2016 a 2017: Thai League T1 <ano>
- 2018 a 2025/26: Thai League 1 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1996/97: pontos corridos, 18 clubes, e fase final dos 4 primeiros (semifinais e final) (jogos incompletos)
- 1997 a 1998: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1999: pontos corridos, 12 clubes (jogos incompletos)
- 2000 a 2001/02: pontos corridos, 12 clubes
- 2002/03 a 2004/05: pontos corridos, 10 clubes
- 2006: pontos corridos, 12 clubes
- 2007 a 2010: pontos corridos, 16 clubes
- 2011 a 2012: pontos corridos, 18 clubes
- 2013: pontos corridos, 17 clubes
- 2014: pontos corridos, 20 clubes
- 2015: pontos corridos, 18 clubes
- 2016: pontos corridos, 18 clubes (interrompida; jogos até a parada)
- 2017 a 2018: pontos corridos, 18 clubes
- 2019 a 2025/26: pontos corridos, 16 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1996/97: Liga (liga); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 28 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1996/97: primeira edição da liga, 18 clubes em turno e returno; os 4 primeiros jogaram a fase final (semifinais e final em jogo único) e o Bangkok Bank foi campeão; a RSSSF só tem 43 jogos da fase de liga ("known results") e a tabela (os do bloco "23/25- 1-97" ficam sem data, D-228; 2 abandonados, sem resultado, ficam de fora); A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: "total GD -5 (mistake with RTAF?)"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a Wikipédia en e a th dão ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), números que ficam na classificação (TABELA_CORRIGE; THA1-018), mas também não fecham (836 a 832); a th dá ainda Sinthana 45-53 e Police 51-39 (a RSSSF e a en, 45-45 e 53-39), que ficam como estão (só uma fonte); a tabela da federação (fat.or.th/web/tpl1996.php, arquivo de 25/02/2008), a fonte da en e da th, dá os mesmos números da th e também não fecha (834 marcados e 840 sofridos): nenhuma fonte achada fecha a tabela; TOT x Bangkok Bank (1997-01-08): divergência: a RSSSF dá os dois jogos do par em dias seguidos (TOT 1-1 Bangkok Bank em 08/01 e Bangkok Bank 0-0 TOT em 09/01/1997), e o par ainda se encontra na semifinal; um dos dois pode ser de outra competição; nenhuma outra fonte tem os jogos da fase de liga de 1996/97 (THA1-013); Bangkok Bank x TOT (1997-01-09): divergência: a RSSSF dá os dois jogos do par em dias seguidos (TOT 1-1 Bangkok Bank em 08/01 e Bangkok Bank 0-0 TOT em 09/01/1997), e o par ainda se encontra na semifinal; um dos dois pode ser de outra competição; nenhuma outra fonte tem os jogos da fase de liga de 1996/97 (THA1-013); Port x Rajvithi (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Port tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013); Navy x Police United (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Navy tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013); Thai Farmers Bank x Navy (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Navy tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013); TOT x Port (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Port tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013); classificação: campeão, vice e semifinalistas pela fase final, os demais pela tabela da fase de liga; os números são os da fase de liga; D-228: 5 jogo(s) sem data, com "data entre ..." na observação (a página da RSSSF dá só o intervalo)
- 1997: temporada de 12 clubes, de abril a outubro de 1997; sem os jogos (a RSSSF não tem página e o ogol não tem os jogos): só a tabela da Wikipédia
- 1998: sem os jogos (a RSSSF só tem a tabela)
- 1999: a RSSSF só tem os jogos das primeiras rodadas
- 2001/02: A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana); o que falta (Police Tero 1-0 Bangkok Bank, 23/06/2001, rodada 1) entra pelo Soccerway (JOGO_NOVO): 132 jogos
- 2002/03: Port x Krung Thai Bank (2002-11-12): corrigido: o Soccerway (thai-league-1-2002-2003) dá Krung Thai Bank 1-1 Port na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); Super Power Samut Prakan x Bangkok Christian College (2002-11-29): corrigido: o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 1-1 Super Power Samut Prakan na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); Krung Thai Bank x Bangkok Christian College (2003-01-19): corrigido: o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 0-1 Krung Thai Bank na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); Bangkok Bank x Bangkok Christian College (2003-03-16): corrigido: o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 0-1 Bangkok Bank na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); Air Force United x Port (2003-03-22): corrigido: o Soccerway (thai-league-1-2002-2003) dá Port 1-3 Air Force United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); BBCU x TOT (2003-03-23): corrigido: o Soccerway (thai-league-1-2002-2003) dá TOT 2-2 BBCU na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); Bangkok Christian College x Thailand Tobacco Monopoly (2003-05-17): corrigido: o Soccerway (thai-league-1-2002-2003) dá Thailand Tobacco Monopoly 2-0 Bangkok Christian College na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- 2003/04: Air Force United x Bangkok United (2004-02-27): corrigido: o Soccerway (thai-league-1-2003-2004) dá Bangkok United 3-0 Air Force United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); Thailand Tobacco Monopoly x Air Force United (data entre 7 e 11/03): corrigido: data do Soccerway (thai-league-1-2003-2004: TTM Chiangmai 0-0 Air Force Central em 11/03/2004, 20:00); a RSSSF dá só o intervalo "[Mar 7-11?]" ("date replay unknown") para o replay do jogo abandonado em 06/03 (D-228)
- 2004/05: Krung Thai Bank 24-22 na RSSSF e 24-24 na tabela da Wikipédia en: fica o da RSSSF, que os 90 jogos dão e que a tabela oficial da federação também dá (fat.or.th/web/tpl2005.php, arquivo de 26/02/2008: ธ.กรุงไทย 18 6 7 5 24 22 25); Buriram United x Port (2004-12-03): corrigido: o Soccerway (thai-league-1-2004-2005) dá Port 1-1 Buriram United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- 2006: Super Power Samut Prakan x Thailand Tobacco Monopoly (2006-06-03): corrigido: o Soccerway (thai-league-1-2006) dá Thailand Tobacco Monopoly 0-0 Super Power Samut Prakan na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006); Thailand Tobacco Monopoly x Krung Thai Bank (2006-06-17): corrigido: o Soccerway (thai-league-1-2006) dá Krung Thai Bank 2-2 Thailand Tobacco Monopoly na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- 2008: Bangkok United 27-36 na RSSSF e 28-36 na tabela da Wikipédia en: fica o da RSSSF, que os 240 jogos dão e que a matriz de resultados da própria en também dá (240 placares iguais aos do pacote)
- 2009: Navy x Thailand Tobacco Monopoly: placar da RSSSF (o ogol dá 3-0); BG Pathum United x Samut Prakan City: placar da RSSSF (o ogol dá 2-0); Thailand Tobacco Monopoly x Navy: placar da RSSSF (o ogol dá 0-1); Port x BG Pathum United: placar da RSSSF (o ogol dá 0-0); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2010: Navy x Sisaket: placar da RSSSF (o ogol dá 4-2); Chonburi x Sisaket: placar da RSSSF (o ogol dá 3-0); Port x Army United: placar da RSSSF (o ogol dá 4-0); 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2011: Chonburi, Port, Navy e Sriracha com 1 ou 2 gols de diferença entre a tabela da RSSSF e a da Wikipédia en: ficam os da RSSSF, que os 306 jogos dão e que o Soccerway também dá (feed completo da temporada: Chonburi 60-30, Port 33-37, Navy 28-52, Sriracha 33-43); a matriz de resultados da en dá os mesmos números da RSSSF, menos o Chiangrai United x Navy (3-1 na en, 3-0 na RSSSF, no ogol e no Soccerway); TOT x Sisaket (2011-05-28): corrigido: o ogol dá TOT 2-0 Esan United (o mando trocado nos dois jogos do par); a matriz de resultados da Wikipédia en dá Esan United 2-0 TOT, e o Soccerway dá o returno (10/12) com o TOT mandante; antes, a troca de placar pela matriz punha o 0-0 neste jogo (THA1-008); Samut Prakan City x Army United (2011-06-04): corrigido: o ogol dá o mando trocado nos dois jogos do par; a matriz de resultados da Wikipédia en (2011 Thai Premier League) dá Army United 3-3 Samut Prakan City, e o Soccerway dá o returno (24/12) com o Samut Prakan City mandante (THA1-008); Muangthong United x Police United (2011-12-03): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Police United 0-2 Muangthong United (THA1-007); Sisaket x TOT (2011-12-10): corrigido: o ogol dá Esan United 0-0 TOT (o mando trocado nos dois jogos do par, não o placar); o Soccerway (thai-league-1-2011) dá TOT 0-0 Esan United em 10/12 e a matriz da Wikipédia en, TOT 0-0 Esan United; antes, a troca de placar pela matriz punha o 2-0 neste jogo (THA1-008); Thailand Tobacco Monopoly x TOT (2011-12-17): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão TOT 2-3 Thailand Tobacco Monopoly (THA1-007); Army United x Samut Prakan City (2011-12-24): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Samut Prakan City 1-0 Army United (THA1-007); Muangthong United x Buriram United (2011-12-31): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Buriram United 1-0 Muangthong United (THA1-007); Samut Songkhram x TOT (2012-01-22): corrigido: o ogol dá Samut Songkhram 0-1 TOT em 22/01/2012 (o Samut Songkhram mandante nos dois jogos do par); o Soccerway (thai-league-1-2011, rodada 30) dá TOT 1-0 Samut Songkhram em 04/01/2012 e a matriz da Wikipédia en, TOT 1-0 Samut Songkhram (o Samut Songkhram 3-1 TOT é o jogo de 15/05); a data é a do Soccerway, a única fonte com o mando certo (THA1-008); Sisaket x Navy: placar da Wikipédia (o ogol dá 1-1); Chiangrai United x Police Tero: placar da Wikipédia (o ogol dá 1-0); Thailand Tobacco Monopoly x Port: placar da Wikipédia (o ogol dá 7-0); Police United x BG Pathum United: placar da Wikipédia (o ogol dá 0-1); Army United x Buriram United: placar da Wikipédia (o ogol dá 0-3)
- 2012: Police United x BG Pathum United (2012-10-10): divergência: o Soccerway (thai-league-1-2012) dá BG Pathum United 1-3 Police United nesta data, mas dá o BG mandante também no 2-0 de 07/04 (feed completo da temporada, os dois jogos do par com o mesmo mandante); o ogol, a matriz de resultados da Wikipédia en e a da th (ไทยพรีเมียร์ลีก ฤดูกาล 2555: "match_POL_BKG=3–1", "match_BKG_POL=2–0") dão o Police United mandante neste: fica o do ogol (THA1-007); 2 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo
- 2013: o Esan United (o Sisaket de 2014 em diante) foi excluído no meio da temporada e os resultados dele foram anulados (RSSSF): ficam de fora da tabela e dos jogos; autores dos gols de 272 jogos e público de 272 pelo transfermarkt (páginas de rodada, saison_id 2012)
- 2014: Buriram United x Police Tero (2014-03-15): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Police Tero 3-2 Buriram United na mesma data (a RSSSF também) (THA1-007); Sisaket x Chainat Hornbill (2014-03-15): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Chainat Hornbill 1-1 Sisaket na mesma data (a RSSSF também) (THA1-007); Samut Songkhram x TOT (2014-05-31): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá TOT 1-2 Samut Songkhram na mesma data (a RSSSF também) (THA1-007); Super Power Samut Prakan x Air Force United (2014-06-08): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Air Force Central 0-0 Super Power Samut Prakan na mesma data (a RSSSF também) (THA1-007); PTT Rayong x Chainat Hornbill (2014-08-30): corrigido: o ogol dá 30/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 23/08/2014 (THA1-009); Samut Songkhram x Super Power Samut Prakan (2014-08-31): corrigido: o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 (THA1-009); Suphanburi x Sisaket (2014-08-31): corrigido: o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 (THA1-009); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube); autores dos gols de 379 jogos e público de 378 pelo transfermarkt (páginas de rodada, saison_id 2013); 1 jogo(s) sem os autores (os gols da página não somam o placar); Muangthong United: -9 ponto(s) na tabela (RSSSF; punição de 9 pontos pela briga das torcidas no jogo com o Port (Wikipédia en, 2014 Thai Premier League: "Muangthong United and Singhtarua a nine-point deduction following a fight between their fans")); Port: -9 ponto(s) na tabela (RSSSF; punição de 9 pontos pela briga das torcidas no jogo com o Muangthong United (Wikipédia en, 2014 Thai Premier League: "Muangthong United and Singhtarua a nine-point deduction following a fight between their fans"))
- 2015: 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 306 jogos e público de 306 pelo transfermarkt (páginas de rodada, saison_id 2014)
- 2016: temporada interrompida pela morte do rei Bhumibol (13/10/2016): a federação deu como final a tabela daquele dia, com o Muangthong United campeão (RSSSF); os jogos que faltavam não foram jogados; Navy 24-40 na RSSSF e 25-40 na tabela da Wikipédia en: fica o da RSSSF, que os 277 jogos dão e que o transfermarkt (rodadas da saison_id 2015) e a matriz de resultados da en também dão; autores dos gols de 275 jogos e público de 277 pelo transfermarkt (páginas de rodada, saison_id 2015); 2 jogo(s) sem os autores (os gols da página não somam o placar)
- 2017: autores dos gols de 306 jogos e público de 304 pelo transfermarkt (páginas de rodada, saison_id 2016)
- 2018: Navy x Muangthong United (2018-04-08): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2017) dá Muangthong United 4-0 Navy na mesma data (a RSSSF também) (THA1-007); Chiangrai United x Air Force United (2018-08-08): corrigido: o ogol dá 08/08/2018 (dia das quartas da FA Cup entre os dois); a RSSSF (thai2018), o transfermarkt (saison_id 2017) e o Soccerway dão 04/08/2018 (THA1-009); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 306 jogos e público de 306 pelo transfermarkt (páginas de rodada, saison_id 2017)
- 2019: Chiangrai United x Buriram United (2019-04-03): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2018) dá Buriram United 0-0 Chiangrai United na mesma data e o returno (31/07, Chiangrai 4-0 Buriram) com o outro mando; a RSSSF repete o mando do ogol (THA1-007); Muangthong United x Chainat Hornbill (2019-04-03): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2018) dá Chainat Hornbill 3-0 Muangthong United na mesma data e o returno (31/07, Muangthong 3-0 Chainat) com o outro mando; a RSSSF repete o mando do ogol (THA1-007); Nakhon Ratchasima x Port (2019-05-25): corrigido: o ogol dá a rodada 11; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 12 (THA1-011); Muangthong United x Sukhothai (2019-05-29): corrigido: o ogol dá a rodada 12; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 13 (THA1-011); Sukhothai x Buriram United (2019-06-01): corrigido: o ogol dá a rodada 13; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 11 (THA1-011); autores dos gols de 239 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2018); 1 jogo(s) sem os autores (os gols da página não somam o placar); estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 1); a hora do pacote é a do site em 235 de 240
- 2020/21: temporada começada em fevereiro de 2020, parada pela covid de março a setembro e terminada em março de 2021; Suphanburi x Sukhothai (2020-02-15): corrigido: o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá Sukhothai 1-0 Suphanburi em 15/02/2020; Nakhon Ratchasima x Ratchaburi Mitr Phol (2020-07-05): corrigido: o ogol dá 05/07/2020, no meio da parada da covid (rodada 18); a RSSSF (thai2020), o transfermarkt (saison_id 2020) e o Soccerway dão 10/02/2021 (THA1-009); 2 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo; 1 jogo(s) sem placar no ogol entraram pela RSSSF; autores dos gols de 239 jogos e público de 176 pelo transfermarkt (páginas de rodada, saison_id 2020); 1 jogo(s) sem os autores (os gols da página não somam o placar); estádio de 240 jogos e público de 176 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 5); a hora do pacote é a do site em 238 de 239
- 2021/22: 16 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo; autores dos gols de 235 jogos e público de 211 pelo transfermarkt (páginas de rodada, saison_id 2021); 5 jogo(s) sem os autores (os gols da página não somam o placar); estádio de 240 jogos e público de 212 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 1); a hora do pacote é a do site em 240 de 240
- 2022/23: autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2022); estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 1); a hora do pacote é a do site em 240 de 240
- 2023/24: 6 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo; autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2023); estádio de 239 jogos e público de 239 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 2); a hora do pacote é a do site em 237 de 239
- 2024/25: 2 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo; autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2024); estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 3); a hora do pacote é a do site em 239 de 240
- 2025/26: autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2025); estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 2); a hora do pacote é a do site em 240 de 240

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Buriram United: 12
- Muangthong United: 4
- Air Force United: 2
- Police Tero: 2
- Krung Thai Bank: 2
- Bangkok Bank: 1
- BBCU: 1
- Thailand Tobacco Monopoly: 1
- Bangkok United: 1
- Chonburi: 1
- Chiangrai United: 1
- BG Pathum United: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1996/97 | Bangkok Bank | RBAC |
| 1997 | Air Force United | BBCU |
| 1998 | BBCU | Air Force United |
| 1999 | Air Force United | Port |
| 2000 | Police Tero | Air Force United |
| 2001/02 | Police Tero | Super Power Samut Prakan |
| 2002/03 | Krung Thai Bank | Police Tero |
| 2003/04 | Krung Thai Bank | Police Tero |
| 2004/05 | Thailand Tobacco Monopoly | Buriram United |
| 2006 | Bangkok United | Super Power Samut Prakan |
| 2007 | Chonburi | Krung Thai Bank |
| 2008 | Buriram United | Chonburi |
| 2009 | Muangthong United | Chonburi |
| 2010 | Muangthong United | Buriram United |
| 2011 | Buriram United | Chonburi |
| 2012 | Muangthong United | Chonburi |
| 2013 | Buriram United | Muangthong United |
| 2014 | Buriram United | Chonburi |
| 2015 | Buriram United | Muangthong United |
| 2016 | Muangthong United | Bangkok United |
| 2017 | Buriram United | Muangthong United |
| 2018 | Buriram United | Bangkok United |
| 2019 | Chiangrai United | Buriram United |
| 2020/21 | BG Pathum United | Buriram United |
| 2021/22 | Buriram United | BG Pathum United |
| 2022/23 | Buriram United | Bangkok United |
| 2023/24 | Buriram United | Bangkok United |
| 2024/25 | Buriram United | Bangkok United |
| 2025/26 | Buriram United | Port |

**Rebaixados marcados na classificação:** 76 em 27 edições (só onde a tabela publicada marca a queda); quem mais caiu: Navy (6), Police United (4), BBCU (4), Army United (3), TOT (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2014: Muangthong United -9
- 2014: Port -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tha-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2016 · 1:** «Round 1 [postponed from Feb 26-28]» → «Round 1 [postponed]»: a RSSSF (thai2016) dá a rodada 1 adiada de 26-28/02 para 16/03; o leitor lia "26-28" como placar

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 2)

- **1996/97:** A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: "total GD -5 (mistake with RTAF?)"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a Wikipédia en e a th dão ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), números que ficam na classificação (TABELA_CORRIGE; THA1-018), mas também não fecham (836 a 832); a th dá ainda Sinthana 45-53 e Police 51-39 (a RSSSF e a en, 45-45 e 53-39), que ficam como estão (só uma fonte); a tabela da federação (fat.or.th/web/tpl1996.php, arquivo de 25/02/2008), a fonte da en e da th, dá os mesmos números da th e também não fecha (834 marcados e 840 sofridos): nenhuma fonte achada fecha a tabela
- **2001/02:** A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana); o que falta (Police Tero 1-0 Bangkok Bank, 23/06/2001, rodada 1) entra pelo Soccerway (JOGO_NOVO): 132 jogos

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 43)

- **2002/03 · 2002-11-12 · Port · Krung Thai Bank:** [fonte = RSSSF, mandante = Krung Thai Bank, visitante = Port, gm = 1, gv = 1] o Soccerway (thai-league-1-2002-2003) dá Krung Thai Bank 1-1 Port na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2002/03 · 2002-11-29 · Super Power Samut Prakan · Bangkok Christian College:** [fonte = RSSSF, mandante = Bangkok Christian College, visitante = Super Power Samut Prakan, gm = 1, gv = 1] o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 1-1 Super Power Samut Prakan na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2002/03 · 2003-01-19 · Krung Thai Bank · Bangkok Christian College:** [fonte = RSSSF, mandante = Bangkok Christian College, visitante = Krung Thai Bank, gm = 0, gv = 1] o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 0-1 Krung Thai Bank na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2002/03 · 2003-03-16 · Bangkok Bank · Bangkok Christian College:** [fonte = RSSSF, mandante = Bangkok Christian College, visitante = Bangkok Bank, gm = 0, gv = 1] o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 0-1 Bangkok Bank na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2002/03 · 2003-03-22 · Air Force United · Port:** [fonte = RSSSF, mandante = Port, visitante = Air Force United, gm = 1, gv = 3] o Soccerway (thai-league-1-2002-2003) dá Port 1-3 Air Force United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2002/03 · 2003-03-23 · BBCU · TOT:** [fonte = RSSSF, mandante = TOT, visitante = BBCU, gm = 2, gv = 2] o Soccerway (thai-league-1-2002-2003) dá TOT 2-2 BBCU na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2002/03 · 2003-05-17 · Bangkok Christian College · Thailand Tobacco Monopoly:** [fonte = RSSSF, mandante = Thailand Tobacco Monopoly, visitante = Bangkok Christian College, gm = 2, gv = 0] o Soccerway (thai-league-1-2002-2003) dá Thailand Tobacco Monopoly 2-0 Bangkok Christian College na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2003/04 · 2004-02-27 · Air Force United · Bangkok United:** [fonte = RSSSF, mandante = Bangkok United, visitante = Air Force United, gm = 3, gv = 0] o Soccerway (thai-league-1-2003-2004) dá Bangkok United 3-0 Air Force United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2004/05 · 2004-12-03 · Buriram United · Port:** [fonte = RSSSF, mandante = Port, visitante = Buriram United, gm = 1, gv = 1] o Soccerway (thai-league-1-2004-2005) dá Port 1-1 Buriram United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2006 · 2006-06-03 · Super Power Samut Prakan · Thailand Tobacco Monopoly:** [fonte = RSSSF, mandante = Thailand Tobacco Monopoly, visitante = Super Power Samut Prakan, gm = 0, gv = 0] o Soccerway (thai-league-1-2006) dá Thailand Tobacco Monopoly 0-0 Super Power Samut Prakan na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2006 · 2006-06-17 · Thailand Tobacco Monopoly · Krung Thai Bank:** [fonte = RSSSF, mandante = Krung Thai Bank, visitante = Thailand Tobacco Monopoly, gm = 2, gv = 2] o Soccerway (thai-league-1-2006) dá Krung Thai Bank 2-2 Thailand Tobacco Monopoly na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)
- **2020/21 · 2020-02-15 · Suphanburi · Sukhothai:** [mandante = Sukhothai, visitante = Suphanburi, gm = 1, gv = 0] o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá Sukhothai 1-0 Suphanburi em 15/02/2020
- **2011 · 2011-12-03 · Muangthong United · Police United:** [mandante = Police United, visitante = Muangthong United, gm = 0, gv = 2] o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Police United 0-2 Muangthong United (THA1-007)
- **2011 · 2011-12-17 · Thailand Tobacco Monopoly · TOT:** [mandante = TOT, visitante = Thailand Tobacco Monopoly, gm = 2, gv = 3] o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão TOT 2-3 Thailand Tobacco Monopoly (THA1-007)
- **2011 · 2011-12-31 · Muangthong United · Buriram United:** [mandante = Buriram United, visitante = Muangthong United, gm = 1, gv = 0] o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Buriram United 1-0 Muangthong United (THA1-007)
- **2011 · 2011-12-24 · Army United · Samut Prakan City:** [mandante = Samut Prakan City, visitante = Army United, gm = 1, gv = 0] o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Samut Prakan City 1-0 Army United (THA1-007)
- **2011 · 2011-06-04 · Samut Prakan City · Army United:** [mandante = Army United, visitante = Samut Prakan City, gm = 3, gv = 3] o ogol dá o mando trocado nos dois jogos do par; a matriz de resultados da Wikipédia en (2011 Thai Premier League) dá Army United 3-3 Samut Prakan City, e o Soccerway dá o returno (24/12) com o Samut Prakan City mandante (THA1-008)
- **2011 · 2011-12-10 · Sisaket · TOT:** [mandante = TOT, visitante = Sisaket, gm = 0, gv = 0] o ogol dá Esan United 0-0 TOT (o mando trocado nos dois jogos do par, não o placar); o Soccerway (thai-league-1-2011) dá TOT 0-0 Esan United em 10/12 e a matriz da Wikipédia en, TOT 0-0 Esan United; antes, a troca de placar pela matriz punha o 2-0 neste jogo (THA1-008)
- **2011 · 2011-05-28 · TOT · Sisaket:** [mandante = Sisaket, visitante = TOT, gm = 2, gv = 0] o ogol dá TOT 2-0 Esan United (o mando trocado nos dois jogos do par); a matriz de resultados da Wikipédia en dá Esan United 2-0 TOT, e o Soccerway dá o returno (10/12) com o TOT mandante; antes, a troca de placar pela matriz punha o 0-0 neste jogo (THA1-008)
- **2011 · 2012-01-22 · Samut Songkhram · TOT:** [mandante = TOT, visitante = Samut Songkhram, gm = 1, gv = 0, data = 2012-01-04] o ogol dá Samut Songkhram 0-1 TOT em 22/01/2012 (o Samut Songkhram mandante nos dois jogos do par); o Soccerway (thai-league-1-2011, rodada 30) dá TOT 1-0 Samut Songkhram em 04/01/2012 e a matriz da Wikipédia en, TOT 1-0 Samut Songkhram (o Samut Songkhram 3-1 TOT é o jogo de 15/05); a data é a do Soccerway, a única fonte com o mando certo (THA1-008)
- **2012 · 2012-10-10 · Police United · BG Pathum United:** o Soccerway (thai-league-1-2012) dá BG Pathum United 1-3 Police United nesta data, mas dá o BG mandante também no 2-0 de 07/04 (feed completo da temporada, os dois jogos do par com o mesmo mandante); o ogol, a matriz de resultados da Wikipédia en e a da th (ไทยพรีเมียร์ลีก ฤดูกาล 2555: "match_POL_BKG=3–1", "match_BKG_POL=2–0") dão o Police United mandante neste: fica o do ogol (THA1-007)
- **2014 · 2014-03-15 · Buriram United · Police Tero:** [mandante = Police Tero, visitante = Buriram United, gm = 3, gv = 2] o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Police Tero 3-2 Buriram United na mesma data (a RSSSF também) (THA1-007)
- **2014 · 2014-03-15 · Sisaket · Chainat Hornbill:** [mandante = Chainat Hornbill, visitante = Sisaket, gm = 1, gv = 1] o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Chainat Hornbill 1-1 Sisaket na mesma data (a RSSSF também) (THA1-007)
- **2014 · 2014-05-31 · Samut Songkhram · TOT:** [mandante = TOT, visitante = Samut Songkhram, gm = 1, gv = 2] o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá TOT 1-2 Samut Songkhram na mesma data (a RSSSF também) (THA1-007)
- **2014 · 2014-06-08 · Super Power Samut Prakan · Air Force United:** [mandante = Air Force United, visitante = Super Power Samut Prakan, gm = 0, gv = 0] o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Air Force Central 0-0 Super Power Samut Prakan na mesma data (a RSSSF também) (THA1-007)
- **2018 · 2018-04-08 · Navy · Muangthong United:** [mandante = Muangthong United, visitante = Navy, gm = 4, gv = 0] o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2017) dá Muangthong United 4-0 Navy na mesma data (a RSSSF também) (THA1-007)
- **2019 · 2019-04-03 · Chiangrai United · Buriram United:** [mandante = Buriram United, visitante = Chiangrai United, gm = 0, gv = 0] o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2018) dá Buriram United 0-0 Chiangrai United na mesma data e o returno (31/07, Chiangrai 4-0 Buriram) com o outro mando; a RSSSF repete o mando do ogol (THA1-007)
- **2019 · 2019-04-03 · Muangthong United · Chainat Hornbill:** [mandante = Chainat Hornbill, visitante = Muangthong United, gm = 3, gv = 0] o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2018) dá Chainat Hornbill 3-0 Muangthong United na mesma data e o returno (31/07, Muangthong 3-0 Chainat) com o outro mando; a RSSSF repete o mando do ogol (THA1-007)
- **2014 · 2014-08-30 · PTT Rayong · Chainat Hornbill:** [data = 2014-08-23] o ogol dá 30/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 23/08/2014 (THA1-009)
- **2014 · 2014-08-31 · Samut Songkhram · Super Power Samut Prakan:** [data = 2014-08-24] o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 (THA1-009)
- **2014 · 2014-08-31 · Suphanburi · Sisaket:** [data = 2014-08-24] o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 (THA1-009)
- **2018 · 2018-08-08 · Chiangrai United · Air Force United:** [data = 2018-08-04] o ogol dá 08/08/2018 (dia das quartas da FA Cup entre os dois); a RSSSF (thai2018), o transfermarkt (saison_id 2017) e o Soccerway dão 04/08/2018 (THA1-009)
- **2020/21 · 2020-07-05 · Nakhon Ratchasima · Ratchaburi Mitr Phol:** [data = 2021-02-10] o ogol dá 05/07/2020, no meio da parada da covid (rodada 18); a RSSSF (thai2020), o transfermarkt (saison_id 2020) e o Soccerway dão 10/02/2021 (THA1-009)
- **2019 · 2019-06-01 · Sukhothai · Buriram United:** [rodada = 11] o ogol dá a rodada 13; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 11 (THA1-011)
- **2019 · 2019-05-25 · Nakhon Ratchasima · Port:** [rodada = 12] o ogol dá a rodada 11; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 12 (THA1-011)
- **2019 · 2019-05-29 · Muangthong United · Sukhothai:** [rodada = 13] o ogol dá a rodada 12; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 13 (THA1-011)
- **1996/97 · 1997-01-08 · TOT · Bangkok Bank:** [fonte = RSSSF] a RSSSF dá os dois jogos do par em dias seguidos (TOT 1-1 Bangkok Bank em 08/01 e Bangkok Bank 0-0 TOT em 09/01/1997), e o par ainda se encontra na semifinal; um dos dois pode ser de outra competição; nenhuma outra fonte tem os jogos da fase de liga de 1996/97 (THA1-013)
- **1996/97 · 1997-01-09 · Bangkok Bank · TOT:** [fonte = RSSSF] a RSSSF dá os dois jogos do par em dias seguidos (TOT 1-1 Bangkok Bank em 08/01 e Bangkok Bank 0-0 TOT em 09/01/1997), e o par ainda se encontra na semifinal; um dos dois pode ser de outra competição; nenhuma outra fonte tem os jogos da fase de liga de 1996/97 (THA1-013)
- **1996/97 · 1997-01-23 · Port · Rajvithi:** [fonte = RSSSF] a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Port tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013)
- **1996/97 · 1997-01-23 · TOT · Port:** [fonte = RSSSF] a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Port tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013)
- **1996/97 · 1997-01-23 · Navy · Police United:** [fonte = RSSSF] a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Navy tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013)
- **1996/97 · 1997-01-23 · Thai Farmers Bank · Navy:** [fonte = RSSSF] a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Navy tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013)
- **2003/04 · 2004-03-07 · Thailand Tobacco Monopoly · Air Force United:** [fonte = RSSSF, data = 2004-03-11] data do Soccerway (thai-league-1-2003-2004: TTM Chiangmai 0-0 Air Force Central em 11/03/2004, 20:00); a RSSSF dá só o intervalo "[Mar 7-11?]" ("date replay unknown") para o replay do jogo abandonado em 06/03 (D-228)

### Identidade dos clubes

Regras em `coleta/tha-1/clubes_tha.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga tailandesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem o nome
do patrocinador (Prachuap, e não PT Prachuap); as siglas e apelidos da RSSSF (PAT, KTB, BBL, "University") vão para o
nome do clube.

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a mudança de cidade do mesmo clube também;
a compra da vaga e a refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história
dele). Do agente, pelos artigos dos clubes na Wikipédia em inglês (data/coleta/tha-1/wikipedia/clubes/, consulta de
16/12/2026):
- Royal Thai Air Force = Air Force Central = Air Force United (1937-2019) ≠ Uthai Thani (revisão de 16/12/2026,
  THA1-001, decisão D-90 B do Guilherme): a Wikipédia th do Air Force United diz que em 25/12/2019 o clube "ขายสิทธิ์
  การทำทีม" (vendeu o direito de fazer o time) ao deputado Chada Thaiset, de Uthai Thani, "ปิดฉาก 73 ปี" (fim dos 73
  anos), citando a Thai PBS (https://news.thaipbs.or.th/content/287402, "แอร์ฟอร์ซขายสิทธิ์ทำทีม"); a th do Uthai
  Thani dá a fundação em 2010 (Uthai Thani Forest); transfermarkt e Soccerway separam os dois. Venda da vaga = outro
  clube (D-29 a 2), como o Krung Thai Bank / Bangkok Glass. Os títulos de 1997 e 1999 ficam com o Air Force United
  (o último nome do clube; decisão do Guilherme de 24/12/2026, que trocou o "Air Force United" da D-90 para não
  confundir com o Royal Thai Air Force F.C., outro clube, criado pela Força Aérea em 2019, que joga a T3);
- Buriram United = PEA (Provincial Electricity Authority, 1970) = Buriram PEA (levado de Ayutthaya para Buriram em 2010,
  renomeado em 2012);
- Samut Prakan City = Coke-Bangpra = Pattaya United (Pattaya em 2008, Samut Prakan em 2019);
- Super Power Samut Prakan = Osotspa = Osotspa M-150 Saraburi = Osotspa Samut Prakan (mudanças de cidade e de nome,
  1977-2017);
- Thailand Tobacco Monopoly = TTM Samut Sakhon = TTM Phichit = TTM Chiangmai (mudanças de cidade, 2009-2012);
- Port = Port Authority of Thailand = Thai Port = Singhtarua; Navy = Royal Thai Navy = Rajnavy Rayong = Siam Navy;
  TOT = Telephone Organization of Thailand = TOT-CAT; Army United = Royal Thai Army (até 2010); Police United = Royal
  Thai Police (o "Police" de 1996/97 a 2007);
  Bangkok United = Bangkok University (2009); Police Tero = BEC Tero Sasana = Tero Sasana = Singha Tero Sasana; Songkhla United = Wuachon United (2012);
  Chainat Hornbill = Chainat; Ratchaburi Mitr Phol = Ratchaburi; Customs United = Customs Department; Thai Honda =
  Thai Honda Ladkrabang; Nakhon Pathom United = Nakhon Pathom; PTT Rayong = PTT;
- RBAC = Stock Exchange of Thailand (SET) = Bangkok Metropolitan Administration (1997) = Rattana Bundit (2001) (revisão
  de 16/12/2026, THA1-003, decisão D-92 A; antes, o Rattana Bundit era outro cadastro, "a confirmar"): a Wikipédia th
  do RBAC diz que o grupo de Bangkok "เทคโอเวอร์ทีม ในปี 2540" (assumiu o time em 1997) e jogou como Bangkok
  Metropolitan Administration até cair "ในฤดูกาล 2544/45 ซึ่งเป็นปีแรกที่รวมทีมเข้ากับทาง มหาวิทยาลัยรัตนบัณฑิต" (em
  2001/02, o primeiro ano junto com a Universidade Rattana Bundit); a lista de resultados do artigo vai de 1996/97 a
  2001/02; o Soccerway dá "RBAC FC" em 2000 e 2001/02. Troca de dono e de nome na mesma cidade (D-29 a 3);
- BBCU = Sinthana (1990) = Chula-Sinthana (2004) = Chula United = Big Bang Chula United (revisão de 16/12/2026,
  THA1-002, decisão D-91 A; antes, separados): a Wikipédia th do BBCU dá "ก่อตั้ง พ.ศ. 2519 ในชื่อ ทีมฟุตบอลบางเตย / พ.ศ.
  2533 ในชื่อ สโมสรสินธนา" (o Bangtoey de 1976 é a origem do Sinthana, não do Chula) e o título da liga como Sinthana;
  a en do BBCU (wikipedia/clubes/BBCU_F.C..txt): "BBCU's predecessor, Sinthana FC... won one Thai League 1 title"; o
  Soccerway chama o Sinthana de "BBCU" de 2000 a 2003/04. A fusão de 2004 continua o Sinthana (D-29 a 4);
- Sisaket = Sisaket FC (1999) = Esan United (2012-2013, em Ubon Ratchathani) = o "Sisaket United" do ogol de 2014-2017
  (revisão de 16/12/2026, THA1-004, decisão D-93 A; antes, o de 2014 em diante era outro cadastro): a en do Sisaket F.C.
  (wikipedia/clubes/Sisaket_F.C..txt): "In 2013 the Football Association of Thailand found Esan United guilty of forging
  documents, causing the club return to Sisaket... The club returned to the Thai Premier League in 2014, returning to
  their old name of Sisaket"; o Sisaket United de verdade (2012) nunca jogou a 1ª divisão
  (https://en.wikipedia.org/wiki/Sisaket_United_F.C.); transfermarkt "Sisaket FC (1999-2022)", Soccerway "Sisaket" de
  2010 a 2017;
- separados: Krung Thai Bank ≠ BG Pathum United (o Bangkok Glass "took over the league position and assets of Krung
  Thai Bank" em 2009: compra da vaga); Police United ≠ Police Tero (em 2017 o Police United foi desfeito e juntado ao BEC Tero, que
  continuou com a história dele); Sriracha (2009 e 2011) é um clube só, o de Sriracha (Chonburi), embora a en tenha dois
  artigos com a mesma fundação (Thawiwatthana e Nakhon Ratchasima United): conferido em 24/12/2026 pela th "สโมสรฟุตบอล
  ศรีราชา", que dá as duas temporadas da Thai League ao Sriracha, o fim do time em 2557 (2014) e, na seção "ขายสิทธิ์
  ให้ทวีวัฒนา เอฟซี", a venda do direito de jogar ao Thawiwatthana em 2558 (2015), que depois passou ao Pattaya City e
  ao Nakhon Ratchasima United; os dois são outros clubes (venda da vaga, regra 2) e nenhum jogou a 1ª divisão; Khon Kaen
  (2005) ≠ Khon Kaen United (2014); Chiangmai FC (1999) ≠ Chiangmai United
  (2015); Rayong (2009) ≠ PTT Rayong; Saraburi (2015) é outro clube, não o Osotspa de Saraburi.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Yai Cup / Kor Royal Cup (1916-1995, copa em mata-mata; pode entrar na fase das copas), as copas (Thai FA Cup, League Cup, Queen's Cup, King's Trophy), a 2ª divisão (Division 1, Thai League 2), a Provincial League e a repescagem.
- **Edições sem jogos:** 2 (1997, 1998).
- **Edições sem jogos** (2): 1997, 1998.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Sem os jogos em 1997 e 1998 (só a tabela) e jogos incompletos em 1996/97 (43 "known results" e a fase final) e 1999 (primeiras rodadas): nenhuma fonte achada tem esses jogos. A RSSSF não tem, o Soccerway começa em 2000, o transfermarkt em 2013, o site oficial em 2019, e o site antigo da federação (fat.or.th/web/tpl1996.php a tpl1999.php, no archive.org) só tem a tabela. Fonte que resolveria: um arquivo de jornal desses anos (Siam Sport, Siamrath).
- A tabela de 1996/97 não fecha em nenhuma fonte. A RSSSF repete na linha do Air Force United os números do Royal Thai Army. Ficam os da Wikipédia en e da th (48-35), iguais aos da tabela da federação (fat.or.th/web/tpl1996.php), que também não fecha (834 gols marcados e 840 sofridos; THA1-018). Fonte que resolveria: os jogos da temporada.
- Sem autores dos gols de 1996/97 a 2012 (só os poucos jogos da RSSSF) e em 10 jogos de 2014 a 2021/22, em que o transfermarkt não soma o placar. Sem cartões, sem estádio antes de 2019 e sem público antes de 2013. Fontes que resolveriam, uma página por jogo: as fichas do ogol (2009 a 2012, cerca de 1.100 jogos, com os autores); o feed de detalhe do Soccerway (2000 a 2012); a ficha (spielbericht) do transfermarkt para os cartões de 2013 em diante (cerca de 3.300 jogos).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tha-1.md`):

- THA1-001 (alta) E clube (identidade) / A títulos — 1996/97 a 2018; 2023/24 a 2025/26: Wikipédia th do Air Force United (25/12/2019): "ขายสิทธิ์การทำทีมให้กับนายชาดา ไทยเศรษฐ์" (vendeu o direito de fazer o time ao deputado de Uthai Thani), "ปิดฉาก 73 ปี" (fim dos 73 anos); a en cita a Thai PBS "แอร์ฟอร์ซ ข
- THA1-002 (media) E clube (identidade) — 1996/97 a 2003/04; 2008 a 2016: o Bangtoey de 1976 é a origem do Sinthana, não do Chula: Wikipédia th do BBCU "ก่อตั้ง พ.ศ. 2519 ในชื่อ ทีมฟุตบอลบางเตย / พ.ศ. 2533 ในชื่อ สโมสรสินธนา", dono a "สมาคมสโมสรสินธนา", 1 título da liga como Sinthana, e "outro
- THA1-003 (media) E clube (identidade) — 1996/97 a 2001/02: Wikipédia th do RBAC: a BMA "เทคโอเวอร์ทีม ในปี 2540" e o time "ตกชั้นใน ฤดูกาล 2544/45 ซึ่งเป็นปีแรกที่รวมทีมเข้ากับทาง มหาวิทยาลัยรัตนบัณฑิต" (caiu em 2001/02, primeiro ano junto com a universidade); a lista de resulta
- THA1-004 (media) E clube (identidade) — 2014 a 2017: o Sisaket United (2012) nunca jogou a 1ª divisão (Regional League Division 2 / T3: https://en.wikipedia.org/wiki/Sisaket_United_F.C.); en do Sisaket F.C. (arquivo da coleta): "The club returned to the Thai Premier League
- THA1-006 (media) C jogos (mando invertido, RSSSF) — 2002/03; 2003/04; 2004/05; 2006: Soccerway dá o mando trocado na MESMA data e com o mesmo placar nos 11 (e o par fica com um jogo em cada casa); a RSSSF escreveu os dois jogos do par com o mesmo mandante | SUGESTÃO: inverter mandante e visitante (e o pl
- THA1-007 (media) C jogos (mando invertido, ogol) — 2011; 2012; 2014; 2018; 2019: transfermarkt (2014, 2018, 2019) e Soccerway (2011, 2012) dão o mando trocado na mesma data e com o mesmo placar; a RSSSF e a matriz da Wikipédia en dão o mesmo mando que eles em 2014; 10 dos 13 são pares com o mesmo man
- THA1-008 (media) C jogos (placar da Wikipédia, 2011) — 2011: Soccerway 10/12/2011: TOT 0-0 Esan United (TOT mandante); matriz en: Esan-TOT 2-0, TOT-Esan 0-0; o ogol tinha o mando trocado nos dois jogos, não o placar | SUGESTÃO: 28/05 Esan United 2-0 TOT e 10/12 TOT 0-0 Esan United
- THA1-009 (media) C datas (ogol x RSSSF + 2 fontes) — 2014; 2018; 2020/21: RSSSF, transfermarkt e Soccerway: 23/08/2014, 24/08/2014, 24/08/2014, 04/08/2018 e 10/02/2021; o importar.py só troca a data do ogol pela da RSSSF quando a diferença é de 1 dia ou a do ogol cai fora da janela | SUGESTÃO:
- THA1-011 (baixa) C rodadas — 2016; 2019; 2020/21; 2021/22; 2023/24; 2024/25: transfermarkt (mesma data e mando) dá a rodada pela ordem do calendário | SUGESTÃO: rodada do transfermarkt nesses 58 jogos (2016: rodada - 1 nas rodadas 2 a 4); fonte: https://www.transfermarkt.com/thai-league/gesamtspi
- THA1-012 (baixa) C hora — 2009 a 2025/26 (jogos do ogol): transfermarkt 11/08/2023 "2:00 PM" (hora da Europa Central, 19:00 em Bangkok); o ogol.com.br mostra a hora de Brasília | SUGESTÃO: somar 10 h (Tailândia, UTC+7) às horas do ogol, ou guardar sem hora; vale para o qat-1 (+
- THA1-013 (baixa) C 1996/97 jogos repetidos — 1996/97: é como a RSSSF escreve ("known results"); nenhuma outra fonte tem os jogos de 1996/97 (Soccerway começa em 2000; a th só tem a fase final) | SUGESTÃO: nota nos dois jogos de janeiro ("a RSSSF dá os dois; um pode ser de o
- THA1-015 (media) B rebaixados (sem marca) — 1996/97; 1997; 1999; 2001/02; 2010: RSSSF thai97 NB: "Another six teams, who failed to make it into the top 12 elite... will join... a new second tier"; tabelas da Wikipédia th (revisao/THA1/th_tabelas.txt): 1996/97 status R nos 13º-18º, 1997 R no 11º e 12
- THA1-016 (baixa) B saídas sem explicação — 2000; 2008; 2015; 2019: Wikipédia th do KTB: em 2009 a BGFC Sport "เทคโอเวอร์" o clube e jogou no lugar dele (a ficha já diz); en/th: Thai Farmers Bank desfeito depois de 2000, Saraburi saiu depois de 2015, PTT Rayong desfeito no fim de 2019 | 
- THA1-017 (baixa) B punições sem motivo — 2008; 2014: a tabela da RSSSF dá os pontos, não o motivo | SUGESTÃO: escrever o motivo quando a fonte der (2014: Muangthong e Port punidos depois do jogo de 2014 entre os dois; conferir no artigo en/th de 2014); fonte: https://en.wi
- THA1-018 (media) B classificação (números) — 1996/97: Wikipédia th 1996/97 (módulo da tabela, fonte: fat.or.th/web/tpl1996.php pelo archive.org): Air Force 48-35, Singha-Thamrongthai 26-101, Sinthana 45-53, Police 51-39; a en dá os dois primeiros iguais à th | SUGESTÃO: Air
- THA1-021 (baixa) D artilheiros — todas: a Wikipédia en dá o artilheiro das 29 temporadas (infobox) e a th dá a lista de cada temporada (seção "ผู้ทำประตูสูงสุด"); transfermarkt tem a lista de 2013 em diante | SUGESTÃO (D-75): importar o artilheiro onde duas fo

## 10. Arquivos e comandos

Código em `coleta/tha-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga tailandesa no ogol ("liga-tailandesa") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga tailandesa para data/coleta/tha-1/rsssf/: a lista de campeões (thaichamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/tha-1/wikipedia/: |
| `campeoes.py` | Campeão, vice e 3º de cada temporada da liga tailandesa pela Wikipédia em inglês ("List of Thai football champions", |
| `clubes_tha.py` | Identidade dos clubes da liga tailandesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga tailandesa, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga tailandesa, já com o nome de exibição dos clubes (clubes_tha.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Tailandês (tha-1) em data/coleta/tha-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga tailandesa (data/coleta/tha-1/rsssf/thaiNN.html e thaiNNNN.html, uma por temporada). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/tha-1.md) a partir do pacote e de data/coleta/tha-1/conferencia_detalhe.json. |
| `site_oficial.py` | Estádio e público pelo site oficial da Thai League (thaileague.co.th), 2019 a 2025/26 (pendências de fonte, 25/12/2026). |
| `tm_rodadas.py` | Autores dos gols e público pelas páginas de rodada ("spieltag") do transfermarkt (pendências de fonte, 25/12/2026). |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/tha-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-tha-1/`.
- Pacote: `data/coleta/tha-1/pacote/`; relatório: `docs/coleta/tha-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tha-1/baixar_ogol.py
python coleta/tha-1/baixar_rsssf.py
python coleta/tha-1/baixar_wikipedia.py
python coleta/tha-1/importar.py
python coleta/tha-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py tha-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

