# Campeonato Tailandês (1ª divisão) — coleta de dados

Gerado por `python coleta/tha-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tha-1/pacote/`.

**Edições:** 29, de 1996/97 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026: só a liga): 1996/97 e 1997;
1998 a 2000; 2001/02 a 2004/05; 2006 a 2019; 2020/21 a 2025/26 (sem 2005). A temporada é a escrita: 1996/97 e 1997
terminam no mesmo ano. Campeão, vice e 3º: a lista da Wikipédia em inglês ("List of Thai football champions"). 2016
interrompida pela morte do rei (tabela do dia 13/10 como final). Títulos: Buriram United 12, Muangthong United 4, Uthai Thani 2, Police Tero 2, Krung Thai Bank 2, Bangkok Bank 1, Sinthana 1, Thailand Tobacco Monopoly 1, Bangkok United 1, Chonburi 1, Chiangrai United 1, BG Pathum United 1.

**Fora do pacote:** a Yai Cup / Kor Royal Cup (1916-1995, copa em mata-mata; pode entrar na fase das copas), as copas
(Thai FA Cup, League Cup, Queen's Cup, King's Trophy), a 2ª divisão (Division 1, Thai League 2), a Provincial League e
a repescagem.

**Fontes:** RSSSF (`data/coleta/tha-1/rsssf/`, pasta `tablest/` do site; o nome do arquivo não segue o ano, ver
`ARQUIVO` no `ler_rsssf.py`; 1997 sem página; jogos de 1996/97 (43 conhecidos), 1999 (primeiras rodadas), 2000 a 2010
e 2013 em diante; autores dos gols em poucos jogos); ogol (competição "liga-tailandesa", jogos de 2009 a 2025/26, menos
2016: `data/coleta/tha-1/ogol/` e `data/cache/ogol-tha-1/`); Wikipédia em inglês (campeões, artigos das 29 temporadas,
com a tabela final até 2016 e a matriz de resultados de 2007 a 2016 e de 2025/26, e os artigos dos clubes, em
`data/coleta/tha-1/wikipedia/`). A ESPN não tem a liga; o transfermarkt não foi baixado.

**Clubes:** 56. Nome atual (ou o último), sem patrocinador. Identidade pela regra D-29 a, pelos artigos dos clubes
(motivos no `coleta/tha-1/clubes_tha.py`): Uthai Thani = Royal Thai Air Force; Buriram United = PEA; Samut Prakan City
= Pattaya United = Coke-Bangpra; Super Power Samut Prakan = Osotspa; Port = Port Authority; Navy = Royal Thai Navy;
Police Tero = BEC Tero Sasana; Bangkok Metropolitan Administration = Stock Exchange of Thailand; Esan United = Sisaket
FC; separados: Krung Thai Bank ≠ BG Pathum United e BMA ≠ Rattana Bundit (vaga tomada por outro clube), Sinthana ≠
BBCU e Police United ≠ Police Tero (fusões), Sisaket United ≠ Esan United.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo
abandonado sem placar dado e jogo anulado (Esan United, 2013) ficam de fora. Jogos: da RSSSF até 2008 e em 2016, do ogol
nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz
da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou
põe um clube em dois jogos no dia. Correções com prova em `coleta/tha-1/explicacoes.py`. Classificação: a tabela da
RSSSF (a da Wikipédia em 1997), com o campeão e o vice em cima; 1996/97 com os semifinalistas da fase final em 3º e 4º.
3 pontos por vitória em todas. Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao
menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 2 (1997, 1998).

**Resumo:** 5866 jogos, 167 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1996/97 | 18 | 44 | 111 | 0 | RSSSF | Bangkok Bank | Bangkok Metropolitan Administration |
| 1997 | 12 | 0 | 0 | 0 | nenhuma | Uthai Thani | Sinthana |
| 1998 | 12 | 0 | 0 | 0 | nenhuma | Sinthana | Uthai Thani |
| 1999 | 12 | 58 | 159 | 0 | RSSSF | Uthai Thani | Port |
| 2000 | 12 | 132 | 314 | 0 | RSSSF | Police Tero | Uthai Thani |
| 2001/02 | 12 | 131 | 274 | 0 | RSSSF | Police Tero | Super Power Samut Prakan |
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
| 2013 | 17 | 272 | 718 | 0 | ogol | Buriram United | Muangthong United |
| 2014 | 20 | 380 | 1051 | 0 | ogol | Buriram United | Chonburi |
| 2015 | 18 | 306 | 870 | 0 | ogol | Buriram United | Muangthong United |
| 2016 | 18 | 277 | 830 | 0 | RSSSF | Muangthong United | Bangkok United |
| 2017 | 18 | 306 | 1037 | 0 | ogol | Buriram United | Muangthong United |
| 2018 | 18 | 306 | 936 | 0 | ogol | Buriram United | Bangkok United |
| 2019 | 16 | 240 | 687 | 0 | ogol | Chiangrai United | Buriram United |
| 2020/21 | 16 | 240 | 703 | 0 | ogol | BG Pathum United | Buriram United |
| 2021/22 | 16 | 240 | 615 | 0 | ogol | Buriram United | BG Pathum United |
| 2022/23 | 16 | 240 | 647 | 0 | ogol | Buriram United | Bangkok United |
| 2023/24 | 16 | 240 | 736 | 0 | ogol | Buriram United | Bangkok United |
| 2024/25 | 16 | 240 | 732 | 0 | ogol | Buriram United | Bangkok United |
| 2025/26 | 16 | 240 | 642 | 0 | ogol | Buriram United | Port |

## Conferência e observações, edição a edição

### 1996/97

- Formato: pontos corridos, 18 clubes, e fase final dos 4 primeiros (semifinais e final) (jogos incompletos).
- Jogos: RSSSF.
- primeira edição da liga, 18 clubes em turno e returno; os 4 primeiros jogaram a fase final (semifinais e final em jogo único) e o Bangkok Bank foi campeão; a RSSSF só tem 43 jogos da fase de liga ("known results") e a tabela (os do bloco "23/25- 1-97" ficam com o dia 23; 2 abandonados, sem resultado, ficam de fora).
- A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: "total GD -5 (mistake with RTAF?)"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a Wikipédia en dá ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), mas também não fecha (836 a 832). Fica a da RSSSF.
- classificação: campeão, vice e semifinalistas pela fase final, os demais pela tabela da fase de liga; os números são os da fase de liga.
- Diferenças: tabela RSSSF x Wikipédia, Uthai Thani: 34 14-12-8 60-50 x 34 14-12-8 48-35; tabela RSSSF x Wikipédia, Singha-Thamrongthai: 34 1-6-27 26-111 x 34 1-6-27 26-101.

### 1997

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- temporada de 12 clubes, de abril a outubro de 1997; sem os jogos (a RSSSF não tem página e o ogol não tem os jogos): só a tabela da Wikipédia.

### 1998

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- sem os jogos (a RSSSF só tem a tabela).

### 1999

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem os jogos das primeiras rodadas.

### 2000

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 2001/02

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana): 131 dos 132 jogos.

### 2002/03

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2003/04

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2004/05

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Krung Thai Bank: 18 6-7-5 24-22 x 18 6-7-5 24-24.

### 2006

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 2007

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Wikipédia: 235 placares iguais, 5 diferentes.
- Diferenças: 2007-03-24 Police United 0-3 Thailand Tobacco Monopoly (Wikipédia 0-2); 2007-04-21 Police United 0-0 Chonburi (Wikipédia 0-2); 2007-04-28 Buriram United 0-1 Nakhon Pathom United (Wikipédia 1-0); 2007-11-13 Chonburi 2-0 Police United (Wikipédia 0-0); 2007-10-31 Nakhon Pathom United 0-1 Buriram United (Wikipédia 1-0).

### 2008

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Customs United: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Wikipédia: 240 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Bangkok United: 30 9-8-13 27-36 x 30 9-8-13 28-36.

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

### 2010

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Navy x Esan United: placar da RSSSF (o ogol dá 4-2).
- Chonburi x Esan United: placar da RSSSF (o ogol dá 3-0).
- Port x Army United: placar da RSSSF (o ogol dá 4-0).
- 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.

### 2011

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Esan United x Navy: placar da Wikipédia (o ogol dá 1-1).
- TOT x Esan United: placar da Wikipédia (o ogol dá 2-0).
- Chiangrai United x Police Tero: placar da Wikipédia (o ogol dá 1-0).
- Thailand Tobacco Monopoly x Port: placar da Wikipédia (o ogol dá 7-0).
- Esan United x TOT: placar da Wikipédia (o ogol dá 0-0).
- Police United x BG Pathum United: placar da Wikipédia (o ogol dá 0-1).
- Army United x Buriram United: placar da Wikipédia (o ogol dá 0-3).
- Wikipédia: 299 placares iguais, 7 diferentes.
- Diferenças: 2011-06-04 Samut Prakan City 3-3 Army United (Wikipédia 1-0); 2011-08-01 Chiangrai United 3-0 Navy (Wikipédia 3-1); 2011-12-03 Muangthong United 2-0 Police United (Wikipédia 3-1); 2011-12-17 Thailand Tobacco Monopoly 3-2 TOT (Wikipédia 0-1); 2011-12-24 Army United 0-1 Samut Prakan City (Wikipédia 3-3); 2011-12-31 Muangthong United 0-1 Buriram United (Wikipédia 0-0); 2012-01-22 Samut Songkhram 0-1 TOT (Wikipédia 3-1); tabela RSSSF x Wikipédia, Chonburi: 34 20-9-5 60-30 x 34 20-9-5 58-29; tabela RSSSF x Wikipédia, Port: 34 12-9-13 33-37 x 34 12-9-13 33-38; tabela RSSSF x Wikipédia, Navy: 34 9-6-19 28-52 x 34 9-6-19 28-51; tabela RSSSF x Wikipédia, Sriracha: 34 7-11-16 33-43 x 34 7-11-16 32-43.

### 2012

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Wikipédia: 306 placares iguais, 0 diferentes.

### 2013

- Formato: pontos corridos, 17 clubes.
- Jogos: ogol.
- o Esan United foi excluído no meio da temporada e os resultados dele foram anulados (RSSSF): ficam de fora da tabela e dos jogos.
- RSSSF: 272 placares iguais, 0 diferentes.
- Wikipédia: 272 placares iguais, 0 diferentes.

### 2014

- Formato: pontos corridos, 20 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- Muangthong United: -9 ponto(s) na tabela (RSSSF; punição ou bônus).
- Port: -9 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 375 placares iguais, 0 diferentes.
- Wikipédia: 374 placares iguais, 5 diferentes.
- Diferenças: 2014-03-15 Buriram United 2-3 Police Tero (Wikipédia 1-1); 2014-03-15 Sisaket United 1-1 Chainat Hornbill (Wikipédia 2-0); 2014-05-31 Samut Songkhram 2-1 TOT (Wikipédia 1-2); 2014-06-08 Super Power Samut Prakan 0-0 Uthai Thani (Wikipédia 3-2); 2014-06-22 Super Power Samut Prakan 5-3 Army United (Wikipédia 2-0).

### 2015

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 306 placares iguais, 0 diferentes.
- Wikipédia: 305 placares iguais, 1 diferentes.
- Diferenças: 2015-11-14 Port 3-1 Sisaket United (Wikipédia 2-1).

### 2016

- Formato: pontos corridos, 18 clubes (interrompida; jogos até a parada).
- Jogos: RSSSF.
- temporada interrompida pela morte do rei Bhumibol (13/10/2016): a federação deu como final a tabela daquele dia, com o Muangthong United campeão (RSSSF); os jogos que faltavam não foram jogados.
- Wikipédia: 277 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Navy: 31 7-10-14 24-40 x 31 7-10-14 25-40.

### 2017

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- RSSSF: 305 placares iguais, 0 diferentes.
- Wikipédia: 306 placares iguais, 0 diferentes.

### 2018

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 305 placares iguais, 0 diferentes.

### 2019

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- temporada começada em fevereiro de 2020, parada pela covid de março a setembro e terminada em março de 2021.
- Suphanburi x Sukhothai (2020-02-15): corrigido: o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá Sukhothai 1-0 Suphanburi em 15/02/2020.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- RSSSF: 239 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 239 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 237 placares iguais, 1 diferentes.
- Diferenças: 2026-01-25 BG Pathum United 4-0 Uthai Thani (Wikipédia 3-0).
