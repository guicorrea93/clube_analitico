# Campeonato Tailandês (1ª divisão) — coleta de dados

Gerado por `python coleta/tha-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tha-1/pacote/`.

**Edições:** 29, de 1996/97 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026: só a liga): 1996/97 e 1997;
1998 a 2000; 2001/02 a 2004/05; 2006 a 2019; 2020/21 a 2025/26 (sem 2005). A temporada é a escrita: 1996/97 e 1997
terminam no mesmo ano. Campeão, vice e 3º: a lista da Wikipédia em inglês ("List of Thai football champions"). 2016
interrompida pela morte do rei (tabela do dia 13/10 como final). Títulos: Buriram United 12, Muangthong United 4, Air Force United 2, Police Tero 2, Krung Thai Bank 2, Bangkok Bank 1, BBCU 1, Thailand Tobacco Monopoly 1, Bangkok United 1, Chonburi 1, Chiangrai United 1, BG Pathum United 1.

**Fora do pacote:** a Yai Cup / Kor Royal Cup (1916-1995, copa em mata-mata; pode entrar na fase das copas), as copas
(Thai FA Cup, League Cup, Queen's Cup, King's Trophy), a 2ª divisão (Division 1, Thai League 2), a Provincial League e
a repescagem.

**Fontes:** RSSSF (`data/coleta/tha-1/rsssf/`, pasta `tablest/` do site; o nome do arquivo não segue o ano, ver
`ARQUIVO` no `ler_rsssf.py`; 1997 sem página; jogos de 1996/97 (43 conhecidos), 1999 (primeiras rodadas), 2000 a 2010
e 2013 em diante; autores dos gols em poucos jogos); ogol (competição "liga-tailandesa", jogos de 2009 a 2025/26, menos
2016: `data/coleta/tha-1/ogol/` e `data/cache/ogol-tha-1/`); Wikipédia em inglês (campeões, artigos das 29 temporadas,
com a tabela final até 2016 e a matriz de resultados de 2007 a 2016 e de 2025/26, e os artigos dos clubes, em
`data/coleta/tha-1/wikipedia/`). A ESPN não tem a liga. Desde a revisão de 16/12/2026 (`docs/revisao/tha-1.md`):
transfermarkt (lista de artilheiros de 2013 a 2024/25, `data/cache/tm-tha-1/`) e as fontes que a revisão usou
(transfermarkt, Soccerway e Wikipédia th, citadas nas provas do `coleta/tha-1/explicacoes.py`). Desde as pendências de
fonte de 25/12/2026: transfermarkt, páginas de rodada ("spieltag", 415 páginas de 2013 a 2025/26; `tm_rodadas.py`,
`data/coleta/tha-1/transfermarkt/`): autores dos gols (10167 gols, de 3273 jogos) e público; site oficial da Thai
League (API pública do thaileague.co.th, 2019 a 2025/26; `site_oficial.py`, `data/coleta/tha-1/thaileague/`): estádio
(1679 jogos) e público; a federação (fat.or.th/web/tplAAAA.php, 1996 a 2007, pelo archive.org): tabela oficial e o
artilheiro de 1997; o Soccerway pelo feed completo da temporada (o jogo que faltava em 2001/02, conferências de 2011 e
2012; e, pela D-228, a data do replay de 2003/04, do cache da revisão); a lista de artilheiros por temporada da Wikipédia th (artigo "ไทยลีก": 1997, 2010 e 2011).

**Clubes:** 54. Nome atual (ou o último), sem patrocinador. Identidade pela regra D-29 a, pelos artigos dos clubes
(motivos no `coleta/tha-1/clubes_tha.py`): Buriram United = PEA; Samut Prakan City = Pattaya United = Coke-Bangpra;
Super Power Samut Prakan = Osotspa; Port = Port Authority; Navy = Royal Thai Navy; Police Tero = BEC Tero Sasana;
pela revisão de 16/12/2026 (decisões D-90 a D-93): Air Force United (Royal Thai Air Force / Air Force Central; nome trocado pelo Guilherme em 24/12) ≠ Uthai
Thani (vaga vendida em 2019; os títulos de 1997 e 1999 são do Air Force), BBCU = Sinthana, RBAC = Stock Exchange of
Thailand = Bangkok Metropolitan Administration = Rattana Bundit, Sisaket = Esan United (o "Sisaket United" do ogol de
2014-2017); separados: Krung Thai Bank ≠ BG Pathum United (vaga vendida) e Police United ≠ Police Tero (fusão).

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo
abandonado sem placar dado e jogo anulado (Esan United, 2013) ficam de fora. Jogos: da RSSSF até 2008 e em 2016, do ogol
nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz
da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou
põe um clube em dois jogos no dia. Correções com prova em `coleta/tha-1/explicacoes.py`. Classificação: a tabela da
RSSSF (a da Wikipédia em 1997), com o campeão e o vice em cima; 1996/97 com os semifinalistas da fase final em 3º e 4º.
3 pontos por vitória em todas. Rebaixado: o marcado na tabela da RSSSF e os 13 que ela não marca (redução da liga em
1996/97 e 2001/02, repescagem; `REBAIXADOS`). Artilheiro: o da lista de campeões da Wikipédia en, nas temporadas em que
o transfermarkt, a Wikipédia th ou a federação dão o mesmo jogador com os mesmos gols (regra D-75); 2025/26, que a en
ainda não tem, pela soma dos gols do transfermarkt e pela th. Hora: a da Tailândia (o ogol dá a de Brasília; igual à do
site oficial em 1.669 de 1.678 jogos de 2019 a 2025/26). Autores dos gols do transfermarkt só nos jogos com o mesmo
placar e com os gols somando o placar; público do site oficial (2019 em diante) e do transfermarkt (2013 a 2018).
Data (regra D-228, 25/12/2026): jogo com intervalo de datas na página da RSSSF fica sem data, com "data entre X e Y (a
página dá só o intervalo)" na observação: 5 jogos (1996/97, o bloco "23/25- 1-97"); com o dia exato de outra
fonte, fica o dia: o replay de 2003/04 ("[Mar 7-11?]") em 11/03/2004, pelo Soccerway.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia; os placares contra os do transfermarkt e do
site oficial.

**Edições sem jogos:** 2 (1997, 1998).

**Resumo:** 5867 jogos, 10334 gols com autor, 3431 jogos com público e 1679 com estádio; sem cartões (o
transfermarkt só mostra os vermelhos nas páginas de rodada; os amarelos ficam na ficha de cada jogo).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1996/97 | 18 | 44 | 111 | 0 | RSSSF | Bangkok Bank | RBAC |
| 1997 | 12 | 0 | 0 | 0 | nenhuma | Air Force United | BBCU |
| 1998 | 12 | 0 | 0 | 0 | nenhuma | BBCU | Air Force United |
| 1999 | 12 | 58 | 159 | 0 | RSSSF | Air Force United | Port |
| 2000 | 12 | 132 | 314 | 0 | RSSSF | Police Tero | Air Force United |
| 2001/02 | 12 | 132 | 275 | 0 | RSSSF | Police Tero | Super Power Samut Prakan |
| 2002/03 | 10 | 90 | 238 | 88 | RSSSF | Krung Thai Bank | Police Tero |
| 2003/04 | 10 | 90 | 258 | 19 | RSSSF | Krung Thai Bank | Police Tero |
| 2004/05 | 10 | 90 | 224 | 0 | RSSSF | Thailand Tobacco Monopoly | Buriram United |
| 2006 | 12 | 132 | 315 | 60 | RSSSF | Bangkok United | Super Power Samut Prakan |
| 2007 | 16 | 240 | 564 | 0 | RSSSF | Chonburi | Krung Thai Bank |
| 2008 | 16 | 240 | 511 | 0 | RSSSF | Buriram United | Chonburi |
| 2009 | 16 | 240 | 554 | 0 | ogol | Muangthong United | Chonburi |
| 2010 | 16 | 240 | 620 | 0 | ogol | Muangthong United | Buriram United |
| 2011 | 18 | 306 | 737 | 0 | ogol | Buriram United | Chonburi |
| 2012 | 18 | 306 | 825 | 0 | ogol | Muangthong United | Chonburi |
| 2013 | 17 | 272 | 718 | 718 | ogol | Buriram United | Muangthong United |
| 2014 | 20 | 380 | 1051 | 1049 | ogol | Buriram United | Chonburi |
| 2015 | 18 | 306 | 870 | 870 | ogol | Buriram United | Muangthong United |
| 2016 | 18 | 277 | 830 | 820 | RSSSF | Muangthong United | Bangkok United |
| 2017 | 18 | 306 | 1037 | 1037 | ogol | Buriram United | Muangthong United |
| 2018 | 18 | 306 | 936 | 936 | ogol | Buriram United | Bangkok United |
| 2019 | 16 | 240 | 687 | 686 | ogol | Chiangrai United | Buriram United |
| 2020/21 | 16 | 240 | 703 | 698 | ogol | BG Pathum United | Buriram United |
| 2021/22 | 16 | 240 | 615 | 596 | ogol | Buriram United | BG Pathum United |
| 2022/23 | 16 | 240 | 647 | 647 | ogol | Buriram United | Bangkok United |
| 2023/24 | 16 | 240 | 736 | 736 | ogol | Buriram United | Bangkok United |
| 2024/25 | 16 | 240 | 732 | 732 | ogol | Buriram United | Bangkok United |
| 2025/26 | 16 | 240 | 642 | 642 | ogol | Buriram United | Port |

## Conferência e observações, edição a edição

### 1996/97

- Formato: pontos corridos, 18 clubes, e fase final dos 4 primeiros (semifinais e final) (jogos incompletos).
- Jogos: RSSSF.
- primeira edição da liga, 18 clubes em turno e returno; os 4 primeiros jogaram a fase final (semifinais e final em jogo único) e o Bangkok Bank foi campeão; a RSSSF só tem 43 jogos da fase de liga ("known results") e a tabela (os do bloco "23/25- 1-97" ficam sem data, D-228; 2 abandonados, sem resultado, ficam de fora).
- A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: "total GD -5 (mistake with RTAF?)"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a Wikipédia en e a th dão ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), números que ficam na classificação (TABELA_CORRIGE; THA1-018), mas também não fecham (836 a 832); a th dá ainda Sinthana 45-53 e Police 51-39 (a RSSSF e a en, 45-45 e 53-39), que ficam como estão (só uma fonte); a tabela da federação (fat.or.th/web/tpl1996.php, arquivo de 25/02/2008), a fonte da en e da th, dá os mesmos números da th e também não fecha (834 marcados e 840 sofridos): nenhuma fonte achada fecha a tabela.
- TOT x Bangkok Bank (1997-01-08): divergência: a RSSSF dá os dois jogos do par em dias seguidos (TOT 1-1 Bangkok Bank em 08/01 e Bangkok Bank 0-0 TOT em 09/01/1997), e o par ainda se encontra na semifinal; um dos dois pode ser de outra competição; nenhuma outra fonte tem os jogos da fase de liga de 1996/97 (THA1-013).
- Bangkok Bank x TOT (1997-01-09): divergência: a RSSSF dá os dois jogos do par em dias seguidos (TOT 1-1 Bangkok Bank em 08/01 e Bangkok Bank 0-0 TOT em 09/01/1997), e o par ainda se encontra na semifinal; um dos dois pode ser de outra competição; nenhuma outra fonte tem os jogos da fase de liga de 1996/97 (THA1-013).
- Port x Rajvithi (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Port tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013).
- Navy x Police United (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Navy tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013).
- Thai Farmers Bank x Navy (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Navy tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013).
- TOT x Port (data entre 23 e 25/01): divergência: a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só ("23/25- 1-97"); o Port tem dois jogos no bloco, um deles deve ser de 25/01 (THA1-013).
- classificação: campeão, vice e semifinalistas pela fase final, os demais pela tabela da fase de liga; os números são os da fase de liga.
- D-228: 5 jogo(s) sem data, com "data entre ..." na observação (a página da RSSSF dá só o intervalo).
- Diferenças: tabela RSSSF x Wikipédia, Air Force United: 34 14-12-8 60-50 x 34 14-12-8 48-35; tabela RSSSF x Wikipédia, Singha-Thamrongthai: 34 1-6-27 26-111 x 34 1-6-27 26-101.
- Artilheiro: Ampon Ampansuwan (TOT), 21.

### 1997

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- temporada de 12 clubes, de abril a outubro de 1997; sem os jogos (a RSSSF não tem página e o ogol não tem os jogos): só a tabela da Wikipédia.
- Artilheiro: Worrawoot Srimaka (Police Tero), 17.

### 1998

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- sem os jogos (a RSSSF só tem a tabela).
- Artilheiro: Ronnachai Sayomchai (Port), 23.

### 1999

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem os jogos das primeiras rodadas.
- Artilheiro: Sutee Suksomkit (Thai Farmers Bank), 13.

### 2000

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Sutee Suksomkit (Thai Farmers Bank), 16.

### 2001/02

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana); o que falta (Police Tero 1-0 Bangkok Bank, 23/06/2001, rodada 1) entra pelo Soccerway (JOGO_NOVO): 132 jogos.
- Artilheiro: Worrawoot Srimaka (Police Tero), 12; Pitipong Kuldilok (Port), 12.

### 2002/03

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Port x Krung Thai Bank (2002-11-12): corrigido: o Soccerway (thai-league-1-2002-2003) dá Krung Thai Bank 1-1 Port na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Super Power Samut Prakan x Bangkok Christian College (2002-11-29): corrigido: o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 1-1 Super Power Samut Prakan na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Krung Thai Bank x Bangkok Christian College (2003-01-19): corrigido: o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 0-1 Krung Thai Bank na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Bangkok Bank x Bangkok Christian College (2003-03-16): corrigido: o Soccerway (thai-league-1-2002-2003) dá Bangkok Christian College 0-1 Bangkok Bank na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Air Force United x Port (2003-03-22): corrigido: o Soccerway (thai-league-1-2002-2003) dá Port 1-3 Air Force United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- BBCU x TOT (2003-03-23): corrigido: o Soccerway (thai-league-1-2002-2003) dá TOT 2-2 BBCU na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Bangkok Christian College x Thailand Tobacco Monopoly (2003-05-17): corrigido: o Soccerway (thai-league-1-2002-2003) dá Thailand Tobacco Monopoly 2-0 Bangkok Christian College na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Artilheiro: Sarayoot Chaikamdee (Port), 12.

### 2003/04

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Air Force United x Bangkok United (2004-02-27): corrigido: o Soccerway (thai-league-1-2003-2004) dá Bangkok United 3-0 Air Force United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Thailand Tobacco Monopoly x Air Force United (data entre 7 e 11/03): corrigido: data entre 7 e 11/03 (a página dá só o intervalo; dia do Soccerway): a RSSSF dá "[Mar 7-11?]" ("date replay unknown") para o replay do jogo abandonado em 06/03; o Soccerway (thai-league-1-2003-2004) dá TTM Chiangmai 0-0 Air Force Central em 11/03/2004, 20:00 (D-228 e D-245).
- Artilheiro: Vimol Jankam (Super Power Samut Prakan), 14.

### 2004/05

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Krung Thai Bank 24-22 na RSSSF e 24-24 na tabela da Wikipédia en: fica o da RSSSF, que os 90 jogos dão e que a tabela oficial da federação também dá (fat.or.th/web/tpl2005.php, arquivo de 26/02/2008: ธ.กรุงไทย 18 6 7 5 24 22 25).
- Buriram United x Port (2004-12-03): corrigido: o Soccerway (thai-league-1-2004-2005) dá Port 1-1 Buriram United na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Diferenças: tabela RSSSF x Wikipédia, Krung Thai Bank: 18 6-7-5 24-22 x 18 6-7-5 24-24.
- Artilheiro: Supakit Jinajai (Buriram United), 10; Sarayoot Chaikamdee (Port), 10.

### 2006

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Super Power Samut Prakan x Thailand Tobacco Monopoly (2006-06-03): corrigido: o Soccerway (thai-league-1-2006) dá Thailand Tobacco Monopoly 0-0 Super Power Samut Prakan na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Thailand Tobacco Monopoly x Krung Thai Bank (2006-06-17): corrigido: o Soccerway (thai-league-1-2006) dá Krung Thai Bank 2-2 Thailand Tobacco Monopoly na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006).
- Artilheiro: Pipat Thonkanya (Police Tero), 12.

### 2007

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Wikipédia: 235 placares iguais, 5 diferentes.
- Diferenças: 2007-03-24 Police United 0-3 Thailand Tobacco Monopoly (Wikipédia 0-2); 2007-04-21 Police United 0-0 Chonburi (Wikipédia 0-2); 2007-04-28 Buriram United 0-1 Nakhon Pathom United (Wikipédia 1-0); 2007-11-13 Chonburi 2-0 Police United (Wikipédia 0-0); 2007-10-31 Nakhon Pathom United 0-1 Buriram United (Wikipédia 1-0).
- Artilheiro: Ney Fabiano (Thailand Tobacco Monopoly), 18.

### 2008

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Bangkok United 27-36 na RSSSF e 28-36 na tabela da Wikipédia en: fica o da RSSSF, que os 240 jogos dão e que a matriz de resultados da própria en também dá (240 placares iguais aos do pacote).
- Wikipédia: 240 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Bangkok United: 30 9-8-13 27-36 x 30 9-8-13 28-36.
- Artilheiro: Anon Sangsanoi (Police Tero), 20.

### 2009

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Navy x Thailand Tobacco Monopoly: placar da RSSSF (o ogol dá 3-0).
- BG Pathum United x Samut Prakan City: placar da RSSSF (o ogol dá 2-0).
- Thailand Tobacco Monopoly x Navy: placar da RSSSF (o ogol dá 0-1).
- Port x BG Pathum United: placar da RSSSF (o ogol dá 0-0).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- Artilheiro: Anon Sangsanoi (Police Tero), 18.

### 2010

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Navy x Sisaket: placar da RSSSF (o ogol dá 4-2).
- Chonburi x Sisaket: placar da RSSSF (o ogol dá 3-0).
- Port x Army United: placar da RSSSF (o ogol dá 4-0).
- 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- Artilheiro: Kengne Ludovick (Samut Prakan City), 17.

### 2011

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Chonburi, Port, Navy e Sriracha com 1 ou 2 gols de diferença entre a tabela da RSSSF e a da Wikipédia en: ficam os da RSSSF, que os 306 jogos dão e que o Soccerway também dá (feed completo da temporada: Chonburi 60-30, Port 33-37, Navy 28-52, Sriracha 33-43); a matriz de resultados da en dá os mesmos números da RSSSF, menos o Chiangrai United x Navy (3-1 na en, 3-0 na RSSSF, no ogol e no Soccerway).
- TOT x Sisaket (2011-05-28): corrigido: o ogol dá TOT 2-0 Esan United (o mando trocado nos dois jogos do par); a matriz de resultados da Wikipédia en dá Esan United 2-0 TOT, e o Soccerway dá o returno (10/12) com o TOT mandante; antes, a troca de placar pela matriz punha o 0-0 neste jogo (THA1-008).
- Samut Prakan City x Army United (2011-06-04): corrigido: o ogol dá o mando trocado nos dois jogos do par; a matriz de resultados da Wikipédia en (2011 Thai Premier League) dá Army United 3-3 Samut Prakan City, e o Soccerway dá o returno (24/12) com o Samut Prakan City mandante (THA1-008).
- Muangthong United x Police United (2011-12-03): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Police United 0-2 Muangthong United (THA1-007).
- Sisaket x TOT (2011-12-10): corrigido: o ogol dá Esan United 0-0 TOT (o mando trocado nos dois jogos do par, não o placar); o Soccerway (thai-league-1-2011) dá TOT 0-0 Esan United em 10/12 e a matriz da Wikipédia en, TOT 0-0 Esan United; antes, a troca de placar pela matriz punha o 2-0 neste jogo (THA1-008).
- Thailand Tobacco Monopoly x TOT (2011-12-17): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão TOT 2-3 Thailand Tobacco Monopoly (THA1-007).
- Army United x Samut Prakan City (2011-12-24): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Samut Prakan City 1-0 Army United (THA1-007).
- Muangthong United x Buriram United (2011-12-31): corrigido: o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai Premier League) dão Buriram United 1-0 Muangthong United (THA1-007).
- Samut Songkhram x TOT (2012-01-22): corrigido: o ogol dá Samut Songkhram 0-1 TOT em 22/01/2012 (o Samut Songkhram mandante nos dois jogos do par); o Soccerway (thai-league-1-2011, rodada 30) dá TOT 1-0 Samut Songkhram em 04/01/2012 e a matriz da Wikipédia en, TOT 1-0 Samut Songkhram (o Samut Songkhram 3-1 TOT é o jogo de 15/05); a data é a do Soccerway, a única fonte com o mando certo (THA1-008).
- Sisaket x Navy: placar da Wikipédia (o ogol dá 1-1).
- Chiangrai United x Police Tero: placar da Wikipédia (o ogol dá 1-0).
- Thailand Tobacco Monopoly x Port: placar da Wikipédia (o ogol dá 7-0).
- Police United x BG Pathum United: placar da Wikipédia (o ogol dá 0-1).
- Army United x Buriram United: placar da Wikipédia (o ogol dá 0-3).
- Wikipédia: 305 placares iguais, 1 diferentes.
- Diferenças: 2011-08-01 Chiangrai United 3-0 Navy (Wikipédia 3-1); tabela RSSSF x Wikipédia, Chonburi: 34 20-9-5 60-30 x 34 20-9-5 58-29; tabela RSSSF x Wikipédia, Port: 34 12-9-13 33-37 x 34 12-9-13 33-38; tabela RSSSF x Wikipédia, Navy: 34 9-6-19 28-52 x 34 9-6-19 28-51; tabela RSSSF x Wikipédia, Sriracha: 34 7-11-16 33-43 x 34 7-11-16 32-43.
- Artilheiro: Franck Ohandza (Buriram United), 19.

### 2012

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Police United x BG Pathum United (2012-10-10): divergência: o Soccerway (thai-league-1-2012) dá BG Pathum United 1-3 Police United nesta data, mas dá o BG mandante também no 2-0 de 07/04 (feed completo da temporada, os dois jogos do par com o mesmo mandante); o ogol, a matriz de resultados da Wikipédia en e a da th (ไทยพรีเมียร์ลีก ฤดูกาล 2555: "match_POL_BKG=3–1", "match_BKG_POL=2–0") dão o Police United mandante neste: fica o do ogol (THA1-007).
- 2 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo.
- Wikipédia: 306 placares iguais, 0 diferentes.
- Artilheiro: Cleiton Silva (Police Tero), 24; Teerasil Dangda (Muangthong United), 24.

### 2013

- Formato: pontos corridos, 17 clubes.
- Jogos: ogol.
- o Esan United (o Sisaket de 2014 em diante) foi excluído no meio da temporada e os resultados dele foram anulados (RSSSF): ficam de fora da tabela e dos jogos.
- autores dos gols de 272 jogos e público de 272 pelo transfermarkt (páginas de rodada, saison_id 2012).
- RSSSF: 272 placares iguais, 0 diferentes.
- Wikipédia: 272 placares iguais, 0 diferentes.
- transfermarkt: 272 placares iguais, 0 diferentes.
- Artilheiro: Carmelo González (Buriram United), 23.

### 2014

- Formato: pontos corridos, 20 clubes.
- Jogos: ogol.
- Buriram United x Police Tero (2014-03-15): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Police Tero 3-2 Buriram United na mesma data (a RSSSF também) (THA1-007).
- Sisaket x Chainat Hornbill (2014-03-15): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Chainat Hornbill 1-1 Sisaket na mesma data (a RSSSF também) (THA1-007).
- Samut Songkhram x TOT (2014-05-31): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá TOT 1-2 Samut Songkhram na mesma data (a RSSSF também) (THA1-007).
- Super Power Samut Prakan x Air Force United (2014-06-08): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2013) dá Air Force Central 0-0 Super Power Samut Prakan na mesma data (a RSSSF também) (THA1-007).
- PTT Rayong x Chainat Hornbill (2014-08-30): corrigido: o ogol dá 30/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 23/08/2014 (THA1-009).
- Samut Songkhram x Super Power Samut Prakan (2014-08-31): corrigido: o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 (THA1-009).
- Suphanburi x Sisaket (2014-08-31): corrigido: o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 (THA1-009).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- autores dos gols de 379 jogos e público de 378 pelo transfermarkt (páginas de rodada, saison_id 2013); 1 jogo(s) sem os autores (os gols da página não somam o placar).
- Muangthong United: -9 ponto(s) na tabela (RSSSF; punição de 9 pontos pela briga das torcidas no jogo com o Port (Wikipédia en, 2014 Thai Premier League: "Muangthong United and Singhtarua a nine-point deduction following a fight between their fans")).
- Port: -9 ponto(s) na tabela (RSSSF; punição de 9 pontos pela briga das torcidas no jogo com o Muangthong United (Wikipédia en, 2014 Thai Premier League: "Muangthong United and Singhtarua a nine-point deduction following a fight between their fans")).
- RSSSF: 379 placares iguais, 0 diferentes.
- Wikipédia: 378 placares iguais, 1 diferentes.
- transfermarkt: 380 placares iguais, 0 diferentes.
- Diferenças: 2014-06-22 Super Power Samut Prakan 5-3 Army United (Wikipédia 2-0).
- Artilheiro: Heberty (Ratchaburi Mitr Phol), 26.

### 2015

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 306 jogos e público de 306 pelo transfermarkt (páginas de rodada, saison_id 2014).
- RSSSF: 306 placares iguais, 0 diferentes.
- Wikipédia: 305 placares iguais, 1 diferentes.
- transfermarkt: 306 placares iguais, 0 diferentes.
- Diferenças: 2015-11-14 Port 3-1 Sisaket (Wikipédia 2-1).
- Artilheiro: Diogo (Buriram United), 33.

### 2016

- Formato: pontos corridos, 18 clubes (interrompida; jogos até a parada).
- Jogos: RSSSF.
- temporada interrompida pela morte do rei Bhumibol (13/10/2016): a federação deu como final a tabela daquele dia, com o Muangthong United campeão (RSSSF); os jogos que faltavam não foram jogados.
- Navy 24-40 na RSSSF e 25-40 na tabela da Wikipédia en: fica o da RSSSF, que os 277 jogos dão e que o transfermarkt (rodadas da saison_id 2015) e a matriz de resultados da en também dão.
- autores dos gols de 275 jogos e público de 277 pelo transfermarkt (páginas de rodada, saison_id 2015); 2 jogo(s) sem os autores (os gols da página não somam o placar).
- Wikipédia: 277 placares iguais, 0 diferentes.
- transfermarkt: 277 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Navy: 31 7-10-14 24-40 x 31 7-10-14 25-40.
- Artilheiro: Cleiton Silva (Muangthong United), 27.

### 2017

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- autores dos gols de 306 jogos e público de 304 pelo transfermarkt (páginas de rodada, saison_id 2016).
- RSSSF: 305 placares iguais, 0 diferentes.
- Wikipédia: 306 placares iguais, 0 diferentes.
- transfermarkt: 306 placares iguais, 0 diferentes.
- Artilheiro: Dragan Bošković (Bangkok United), 38.

### 2018

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Navy x Muangthong United (2018-04-08): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2017) dá Muangthong United 4-0 Navy na mesma data (a RSSSF também) (THA1-007).
- Chiangrai United x Air Force United (2018-08-08): corrigido: o ogol dá 08/08/2018 (dia das quartas da FA Cup entre os dois); a RSSSF (thai2018), o transfermarkt (saison_id 2017) e o Soccerway dão 04/08/2018 (THA1-009).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 306 jogos e público de 306 pelo transfermarkt (páginas de rodada, saison_id 2017).
- RSSSF: 306 placares iguais, 0 diferentes.
- transfermarkt: 306 placares iguais, 0 diferentes.
- Artilheiro: Diogo (Buriram United), 34.

### 2019

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Chiangrai United x Buriram United (2019-04-03): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2018) dá Buriram United 0-0 Chiangrai United na mesma data e o returno (31/07, Chiangrai 4-0 Buriram) com o outro mando; a RSSSF repete o mando do ogol (THA1-007).
- Muangthong United x Chainat Hornbill (2019-04-03): corrigido: o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan THA1, saison_id 2018) dá Chainat Hornbill 3-0 Muangthong United na mesma data e o returno (31/07, Muangthong 3-0 Chainat) com o outro mando; a RSSSF repete o mando do ogol (THA1-007).
- Nakhon Ratchasima x Port (2019-05-25): corrigido: o ogol dá a rodada 11; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 12 (THA1-011).
- Muangthong United x Sukhothai (2019-05-29): corrigido: o ogol dá a rodada 12; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 13 (THA1-011).
- Sukhothai x Buriram United (2019-06-01): corrigido: o ogol dá a rodada 13; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 11 (THA1-011).
- autores dos gols de 239 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2018); 1 jogo(s) sem os autores (os gols da página não somam o placar).
- estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 1); a hora do pacote é a do site em 235 de 240.
- RSSSF: 238 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- site oficial: 240 placares iguais, 0 diferentes.
- Artilheiro: Lonsana Doumbouya (Trat), 20.

### 2020/21

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- temporada começada em fevereiro de 2020, parada pela covid de março a setembro e terminada em março de 2021.
- Suphanburi x Sukhothai (2020-02-15): corrigido: o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá Sukhothai 1-0 Suphanburi em 15/02/2020.
- Nakhon Ratchasima x Ratchaburi Mitr Phol (2020-07-05): corrigido: o ogol dá 05/07/2020, no meio da parada da covid (rodada 18); a RSSSF (thai2020), o transfermarkt (saison_id 2020) e o Soccerway dão 10/02/2021 (THA1-009).
- 2 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- autores dos gols de 239 jogos e público de 176 pelo transfermarkt (páginas de rodada, saison_id 2020); 1 jogo(s) sem os autores (os gols da página não somam o placar).
- estádio de 240 jogos e público de 176 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 5); a hora do pacote é a do site em 238 de 239.
- RSSSF: 239 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- site oficial: 240 placares iguais, 0 diferentes.
- Artilheiro: Barros Tardeli (Samut Prakan City), 25.

### 2021/22

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 16 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo.
- autores dos gols de 235 jogos e público de 211 pelo transfermarkt (páginas de rodada, saison_id 2021); 5 jogo(s) sem os autores (os gols da página não somam o placar).
- estádio de 240 jogos e público de 212 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 1); a hora do pacote é a do site em 240 de 240.
- RSSSF: 239 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- site oficial: 240 placares iguais, 0 diferentes.
- Artilheiro: Hamilton Soares (Nongbua Pitchaya), 19.

### 2022/23

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2022).
- estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 1); a hora do pacote é a do site em 240 de 240.
- Police Tero x Port: suspenso em 04/09/2022 e completado em 28/09/2022 (D-259).
- RSSSF: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- site oficial: 240 placares iguais, 0 diferentes.
- Artilheiro: Supachai Chaided (Buriram United), 19.

### 2023/24

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 6 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo.
- autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2023).
- estádio de 239 jogos e público de 239 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 2); a hora do pacote é a do site em 237 de 239.
- RSSSF: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- site oficial: 239 placares iguais, 1 diferentes.
- Diferenças: 2023-08-11 Nakhon Pathom United 2-2 Port (site oficial 0-0).
- Artilheiro: Supachai Chaided (Buriram United), 21.

### 2024/25

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 jogos com a rodada da ida trocada com a da volta no ogol: ficam com a do outro jogo.
- autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2024).
- estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 3); a hora do pacote é a do site em 239 de 240.
- RSSSF: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- site oficial: 240 placares iguais, 0 diferentes.
- Artilheiro: Guilherme Bissoli (Buriram United), 25.

### 2025/26

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- autores dos gols de 240 jogos e público de 240 pelo transfermarkt (páginas de rodada, saison_id 2025).
- estádio de 240 jogos e público de 240 pelo site oficial da Thai League (vale sobre o do transfermarkt, diferente em 2); a hora do pacote é a do site em 240 de 240.
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 237 placares iguais, 1 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- site oficial: 240 placares iguais, 0 diferentes.
- Diferenças: 2026-01-25 BG Pathum United 4-0 Uthai Thani (Wikipédia 3-0).
- Artilheiro: Guilherme Bissoli (Buriram United), 23.
