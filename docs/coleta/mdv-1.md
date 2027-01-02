# Campeonato Maldívio (1ª divisão) — coleta de dados

Gerado por `python coleta/mdv-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mdv-1/pacote/`.

**Edições:** 24. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga, de 2000 a 2025/26, as 24 edições
da lista de campeões da RSSSF e da Wikipédia): a Dhivehi League (2000 a 2014) e a Dhivehi Premier League (2015 a
2025/26). 2024 e 2025 sem campeonato (a briga entre a FAM e os clubes). Campeão: a lista da RSSSF (`maledchamp.html`).
De 2000 a 2008 a liga era a fase classificatória do playoff nacional (o "National Championship", depois President's Cup):
decisão do Guilherme, o campeão da edição é o da liga, com o vencedor do playoff nacional na observação. Vice: o 2º da
classificação. Títulos: New Radiant 6, Maziya 6, Club Valencia 5, VB Addu FC 3, Victory Sports Club 2, Hurriyya SC 1, TC Sports Club 1.

**Fora do pacote:** o National Championship (1946 a 2005) e a President's Cup (2006 em diante), que entram depois com as
copas; a Malé League e os torneios dos atóis (as classificatórias da Dhivehi League de 2001 a 2008 e de 2017 e 2018); a
repescagem ("Promotion/Relegation Playoff"); a 2ª divisão; a 2026/27 (em andamento).

**O que há por período:** 2000 com os 22 jogos conhecidos e a tabela da RSSSF montada com eles (dados incompletos,
decisão do Guilherme); de 2001 a 2025/26, todos os jogos com a data e a tabela final. Em duas fases (decisão do
Guilherme): 2002 a 2008 (a "Second Stage" entre os 6 primeiros, com os números da primeira fase) e 2011 a 2014 e 2019/20
(a "Fase do título", o "Championship Playoff" dos 6 primeiros, com os pontos levados). 2025/26 com os jogos do ogol (a
RSSSF só tem a tabela de confrontos).

**Fontes:** RSSSF (`data/coleta/mdv-1/rsssf/`, pasta `tablesm/`: uma página por ano, com a liga e o resto do futebol do
país; os autores dos gols de 2001 a 2004 e de 2007 a 2009); ogol (competição "liga-das-maldivas", jogos de 2017 em
diante, `data/coleta/mdv-1/ogol/` e `data/cache/ogol-mdv-1/`); Wikipédia em inglês (o artigo da liga; as temporadas de
2007 em diante, com a tabela, a matriz por turno e, de 2015 a 2019/20, em 2023 e em 2025/26, as caixas de jogo, com os
autores e os cartões; os artigos dos clubes, em `data/coleta/mdv-1/wikipedia/`).

**Clubes:** 38. Nome sem o patrocinador, por extenso quando o curto já existe (Victory Sports Club, Club Valencia, Club
Eagles, Club Green Streets); os times de ilha da Minivan Championship com o código do atol (AA. Maalhos). Identidade pela
regra D-29 a, pelos artigos dos clubes, pelas notas da RSSSF e pela tabela histórica do artigo da liga (motivos no
`coleta/mdv-1/clubes_mdv.py`): VB Addu FC = VB Sports = IFC (Island FC) = New Lagoons (o Club Lagoons, campeão de 1989,
é outro clube); Thoddoo FC = Kalhaidhoo ZJ ("renamed", a confirmar: outra ilha); Foakaidhoo FC = Foakaidhoo EJ/ZJ = Sh.
Foakaidhoo; Maziya = Maaziya SRC; TC Sports Club = Trust and Care; Mahibadhoo ZJ (2004, 2006) ≠ Mahibadhoo SC (2014, 2015,
refundado em 2010); United Victory ≠ Victory Sports Club; o New Radiant de 2025/26 é o mesmo de 1979.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (os W.O. do Victory Sports Club em 2019/20, os dos que
desistiram em 2023, o Green Streets em 2025/26). Todos os jogos no Estádio Nacional, em Malé: o mandante é só a
designação, e há pares com o mesmo mandante nos dois jogos (as matrizes da Wikipédia são por turno e a tabela de
confrontos da RSSSF de 2025/26 põe o 2º jogo na casa trocada: a conferência com elas é pelo par de clubes). Correções
com prova em `coleta/mdv-1/explicacoes.py`. Classificação: a tabela final da RSSSF; nas de duas fases, a da segunda (que
soma as duas) e, depois, os outros pela da primeira. 3 pontos por vitória. Artilheiro: a soma dos gols com autor quando
ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (de cada fase); a tabela da RSSSF contra a da Wikipédia;
os placares da RSSSF contra os do ogol, da matriz e das caixas de jogo da Wikipédia.

**Edições sem jogos:** 0.

**Resumo:** 1411 jogos, 2131 gols com autor, 147 cartões (das caixas de jogo da Wikipédia).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 2000 | 6 | 22 | 70 | 0 | RSSSF | Victory Sports Club | Club Valencia |
| 2001 | 6 | 15 | 67 | 67 | RSSSF | Club Valencia | Victory Sports Club |
| 2002 | 8 | 43 | 172 | 172 | RSSSF | Club Valencia | Victory Sports Club |
| 2003 | 8 | 43 | 187 | 131 | RSSSF | Club Valencia | Victory Sports Club |
| 2004 | 8 | 43 | 172 | 161 | RSSSF | Club Valencia | New Radiant |
| 2005 | 8 | 43 | 182 | 0 | RSSSF | Hurriyya SC | New Radiant |
| 2006 | 8 | 43 | 151 | 0 | RSSSF | New Radiant | Victory Sports Club |
| 2007 | 8 | 43 | 133 | 130 | RSSSF | Victory Sports Club | New Radiant |
| 2008 | 8 | 43 | 150 | 142 | RSSSF | Club Valencia | VB Addu FC |
| 2009 | 7 | 63 | 258 | 258 | RSSSF | VB Addu FC | Victory Sports Club |
| 2010 | 8 | 84 | 265 | 0 | RSSSF | VB Addu FC | Victory Sports Club |
| 2011 | 8 | 71 | 239 | 0 | RSSSF | VB Addu FC | Victory Sports Club |
| 2012 | 8 | 71 | 258 | 111 | RSSSF | New Radiant | Victory Sports Club |
| 2013 | 8 | 71 | 207 | 0 | RSSSF | New Radiant | Maziya |
| 2014 | 8 | 71 | 252 | 248 | RSSSF | New Radiant | Maziya |
| 2015 | 8 | 56 | 181 | 111 | RSSSF | New Radiant | TC Sports Club |
| 2016 | 8 | 84 | 214 | 0 | RSSSF | Maziya | TC Sports Club |
| 2017 | 8 | 56 | 181 | 146 | RSSSF | New Radiant | TC Sports Club |
| 2018 | 10 | 73 | 291 | 0 | RSSSF | TC Sports Club | Maziya |
| 2019/20 | 9 | 87 | 305 | 0 | RSSSF | Maziya | Club Eagles |
| 2020/21 | 8 | 56 | 140 | 0 | RSSSF | Maziya | Club Valencia |
| 2022 | 8 | 84 | 274 | 0 | RSSSF | Maziya | Club Eagles |
| 2023 | 8 | 56 | 192 | 183 | RSSSF | Maziya | Club Eagles |
| 2025/26 | 10 | 90 | 283 | 271 | ogol | Maziya | Odi Sports Club |

## Conferência e observações, edição a edição

### 2000

- Formato: pontos corridos, 6 clubes (só os 22 jogos conhecidos).
- Jogos: RSSSF.
- dados incompletos: a RSSSF só tem os 22 jogos conhecidos da "First Division" (de 06/08 a 12/11/2000; um 23º, Victory x Hurriyya de 18/08, sem o placar) e a tabela montada com eles ("Table (based on known results)"), com o Victory como campeão do "50th National Football Tournament" (a tabela fecha com os 22 jogos); a primeira edição da Dhivehi League na lista de campeões da RSSSF e da Wikipédia.
- campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club (o mesmo campeão da liga).

### 2001

- Formato: pontos corridos, 6 clubes, turno único.
- Jogos: RSSSF.
- a Dhivehi League em turno único entre os 4 primeiros da Malé League e os 2 finalistas do torneio dos atóis (Haspress Club e Veymandoo ZJ), como "playoff for national championship": os 2 primeiros foram à final nacional.
- o artilheiro da soma dos gols com autor (Fidadi Mohamed, Victory, 9; a lista "Leading Scorers (Dhivehi League)" da mesma página da RSSSF também) fica de fora: a Wikipédia dá o Ali Shiham, sem o número e sem fonte (D-75).
- 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 2-1 na final contra o Club Valencia.

### 2002

- Formato: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- o artilheiro da soma dos gols com autor (Segno Rafael, Victory, 23; a lista da mesma página da RSSSF também) fica de fora: a Wikipédia dá o Ali Shiham, sem o número e sem fonte (D-75).
- 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 4-2 na final contra o Club Valencia.

### 2003

- Formato: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 2-1 na final contra o Club Valencia.

### 2004

- Formato: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- 5 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- campeão nacional do ano (o playoff nacional, fora do pacote): New Radiant, 1-1 [aet, 6-5 pen] na final contra o Club Valencia.

### 2005

- Formato: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- a primeira fase com os 6 primeiros da Malé League e os 2 finalistas do torneio dos atóis; a segunda fase com os 6 primeiros, com os números da primeira ("teams keep records of first stage; winners are Dhivehi League Champion").
- campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 1-0 na final contra o New Radiant.

### 2006

- Formato: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 0-0 [aet, 3-1 pen] na final contra o Club Valencia.

### 2007

- Formato: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- o artilheiro da soma dos gols com autor (Fazeel, VB Addu FC, 11; 130 dos 133 gols com autor) fica de fora: nenhuma outra fonte dá o artilheiro (D-75).
- 4 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- Club Valencia: +2 ponto(s) na tabela da RSSSF (punição ou bônus).
- campeão nacional do ano (o playoff nacional, fora do pacote): New Radiant, 3-1 na final contra o Victory Sports Club.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2008

- Formato: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- campeão nacional do ano (o playoff nacional, fora do pacote): Club Valencia, 3-2 [aet] na final contra o Victory Sports Club (o mesmo campeão da liga).
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- caixas da Wikipédia: 0 iguais, 0 diferentes.

### 2009

- Formato: pontos corridos, 7 clubes, três turnos.
- Jogos: RSSSF.
- a liga passou a valer como o campeonato nacional (RSSSF: "since 2009 apparently considered the national championship"); a Malé League deixou de ser a classificatória.
- 6 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- tabela da Wikipédia: 7 iguais, 0 diferentes.
- Artilheiro: Ali Ashfaq (VB Addu FC), 25.

### 2010

- Formato: pontos corridos, 8 clubes, três turnos.
- Jogos: RSSSF.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2011

- Formato: primeira fase em turno e returno (8 clubes) e fase do título em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2012

- Formato: primeira fase em turno e returno (8 clubes) e fase do título em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- autores dos gols de 31 jogo(s) pelas caixas de jogo da Wikipédia (111 gols).
- 117 cartões pelas caixas de jogo da Wikipédia.
- 3 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- caixas da Wikipédia: 38 iguais, 0 diferentes.

### 2013

- Formato: primeira fase em turno e returno (8 clubes) e fase do título em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- caixas da Wikipédia: 0 iguais, 0 diferentes.

### 2014

- Formato: primeira fase em turno e returno (8 clubes) e fase do título em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- a tabela da Wikipédia dá ao Victory Sports Club 8-2-9 (26 pontos) na classificação final, com os mesmos 30-33 gols; a da RSSSF, 7-2-10 (23 pontos), que fecha com os jogos dela; ficam os da RSSSF (a ordem dos 6 do playoff do título é a mesma nas duas). As caixas de jogo da Wikipédia ("footballbox", lidas desde 30/12/2026) casam com 70 dos 71 jogos da RSSSF com o mesmo placar e dão ao Victory os mesmos resultados da RSSSF; a única diferença é o Mahibadhoo SC x Victory de 31/07 (1-3 na RSSSF, 2-3 na caixa), que não muda a campanha do Victory.
- sem artilheiro: a soma dos gols com autor das caixas da Wikipédia (248 dos 252) e a lista da Wikipédia ("Leading scorers by season, before 2015") dão o Assadhulla Abdulla (Maziya) com 22, mas as duas são da Wikipédia (D-75: falta uma segunda fonte).
- autores dos gols de 67 jogo(s) pelas caixas de jogo da Wikipédia (248 gols).
- 5 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- tabela da Wikipédia: 7 iguais, 1 diferentes.
- caixas da Wikipédia: 70 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, classificação, Victory Sports Club: 19 7-2-10 30-33 x 19 8-2-9 30-33; 2014-07-31 Mahibadhoo SC 1-3 Victory Sports Club (caixa da Wikipédia 2-3).

### 2015

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- a primeira Dhivehi Premier League (a Dhivehi League com outro nome, no mesmo formato); sem o playoff do título ("this year no championship playoff between the top-6 is held").
- rodadas 3 a 6: a data das caixas de jogo da Wikipédia (as datas da RSSSF das rodadas 3 a 6 estão uma ou duas rodadas atrasadas: a rodada 3 da RSSSF tem as datas da rodada 5 das caixas (21 a 24/06), e a rodada 6 fica de 12 a 16/07; as caixas de jogo da Wikipédia dão a data de cada jogo com o relatório do jogo (Sun Online e Maldives Soccer), de 18/05 a 01/07, na ordem das rodadas, e a rodada 7 das duas fontes começa em 17/10).
- autores dos gols de 35 jogo(s) pelas caixas de jogo da Wikipédia (111 gols).
- 10 cartões pelas caixas de jogo da Wikipédia.
- 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- matriz da Wikipédia (pelo par): 56 iguais, 0 diferentes.
- caixas da Wikipédia: 56 iguais, 0 diferentes.

### 2016

- Formato: pontos corridos, 8 clubes, três turnos.
- Jogos: RSSSF.
- a matriz da Wikipédia dá um New Radiant 1-2 TC Sports Club que a RSSSF não tem (os três jogos do par na RSSSF: TC 2-0 New Radiant e mais dois, que casam com a matriz); a tabela da RSSSF fecha com os jogos dela e é igual à da Wikipédia: fica a RSSSF.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- matriz da Wikipédia (pelo par): 83 iguais, 1 diferentes.
- caixas da Wikipédia: 84 iguais, 0 diferentes.
- Diferenças: New Radiant x TC Sports Club: matriz da Wikipédia 1-2, sem jogo do par com esse placar (jogos: TC Sports Club 2-0 New Radiant).

### 2017

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- entre os 4 primeiros da Malé League e os 4 semifinalistas da Minivan Championship (os times das ilhas de fora de Malé, com o código do atol: "GDH. Thinadhoo").
- autores dos gols de 43 jogo(s) pelas caixas de jogo da Wikipédia (146 gols).
- 19 cartões pelas caixas de jogo da Wikipédia.
- 1 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- ogol: 54 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- matriz da Wikipédia (pelo par): 56 iguais, 0 diferentes.
- caixas da Wikipédia: 54 iguais, 0 diferentes.

### 2018

- Formato: pontos corridos, 10 clubes (turno único de 10 clubes e, depois, os 8 primeiros em mais um turno, com os números do primeiro).
- Jogos: RSSSF.
- entre os 6 primeiros da Malé League e os 4 da Minivan Championship; depois do turno (9 rodadas), só os 8 primeiros seguiram ("only top-8 entered second stage"), e o B. Fehendhoo e o TH. Thimarafushi, sem posição na tabela da RSSSF, ficam nos dois últimos lugares, com os 9 jogos; a tabela da RSSSF soma as duas partes.
- o ogol só tem 34 dos 73 jogos (e dá o Maziya x B. Fehendhoo e o Club Eagles x Nilandhoo SC com o mando trocado); as caixas da Wikipédia dão outro placar em 4 jogos (Club Eagles 2-2 Maziya em 29/06, 3-2 na caixa; B. Fehendhoo 0-3 TC Sports Club em 04/07, 3-0 na caixa; Maziya 0-1 New Radiant em 09/07, 1-0 na caixa; TC Sports Club 3-4 Club Eagles em 30/11, 4-4 na caixa). O Soccerway (int.soccerway.com, os 73 jogos, lidos em 02/01/2027) dá os placares da RSSSF nos três primeiros (o 0-3 e o 0-1 com o mando trocado, o mesmo resultado): ficam os da RSSSF. O TC Sports Club x Club Eagles de 30/11 foi 4-4 (D-315: o relatório do raajje.mv de 01/12, raajje.mv/45571, ligado na caixa, "TC took the shield after tying 4-4 in the last match with Club Eagles", com "Maziya received second place with 38 points and Eagles received third with 36"; o Soccerway 4-4; a lista de vices da Wikipédia dá o Maziya): a RSSSF dá 3-4, e a tabela dela (TC Sports Club 13-0-3, 52-12, 39; Club Eagles 12-2-2, 62-12, 38, 2º) conta esse 3-4; a classificação fica com o 4-4 (TC Sports Club 13-1-2, 53-12, 40; Club Eagles 11-3-2, 62-13, 36, 3º; vice Maziya) e a tabela publicada, como a RSSSF dá.
- TC Sports Club x Club Eagles (2018-11-30): 4-4; D-315: 4-4 pelo relatório do raajje.mv de 01/12/2018 (raajje.mv/45571, "tying 4-4 in the last match with Club Eagles", gol a gol), pelo Soccerway e pela caixa de jogo da Wikipédia; RSSSF: 3-4.
- ogol: 32 iguais, 2 diferentes.
- tabela da Wikipédia: 8 iguais, 2 diferentes.
- caixas da Wikipédia: 68 iguais, 3 diferentes.
- Diferenças: 2018-10-16 Maziya 2-0 B. Fehendhoo (ogol 0-2); 2018-10-17 Club Eagles 7-2 Nilandhoo SC (ogol 2-7); tabela RSSSF x Wikipédia, Liga, TC Sports Club: 16 13-1-2 53-12 x 16 13-0-3 53-12; tabela RSSSF x Wikipédia, Liga, Club Eagles: 16 11-3-2 62-13 x 16 12-2-2 62-12; 2018-06-29 Club Eagles 2-2 Maziya (caixa da Wikipédia 3-2); 2018-07-04 B. Fehendhoo 0-3 TC Sports Club (caixa da Wikipédia 3-0); 2018-07-09 Maziya 0-1 New Radiant (caixa da Wikipédia 1-0).

### 2019/20

- Formato: primeira fase em turno e returno (9 clubes) e fase do título em turno único entre os 6 primeiros, com os pontos e os números da primeira.
- Jogos: RSSSF.
- o New Radiant, suspenso pela FAM (salários e multas atrasados), não jogou; o Victory Sports Club foi excluído depois de vários W.O. e os jogos que faltavam foram dados 2-0 aos adversários ("all remaining matches were awarded 0-2 losses against them"), e ele fica em último, sem posição na tabela da RSSSF; a primeira fase de junho a dezembro de 2019 (dois jogos adiados para janeiro de 2020) e o playoff do título de janeiro a março de 2020.
- o Soccerway (int.soccerway.com, lido em 02/01/2027; cópia em data/coleta/mdv-1/soccerway/) dá os 87 jogos: 81 iguais; o Green Streets x Victory dado (awarded) com 3-0 (a RSSSF 2-0), 3 dos jogos dados ao adversário do Victory com outra data e 2 com o mando trocado: fica a RSSSF.
- tabela da Wikipédia: 9 iguais, 0 diferentes.
- matriz da Wikipédia (pelo par): 87 iguais, 0 diferentes.
- caixas da Wikipédia: 79 iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- o terceiro turno foi cancelado pela FAM em 30/05/2021 (a covid-19) e a tabela depois da 14ª rodada ficou como a final ("declaring the standings after round 14 final").
- ogol: 56 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2022

- Formato: pontos corridos, 8 clubes, três turnos.
- Jogos: RSSSF.
- ogol: 81 iguais, 0 diferentes.

### 2023

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- o Club Valencia desistiu depois da 9ª rodada e o Club Green Streets depois da 10ª: os jogos que faltavam foram dados 2-0 aos adversários (os 8 sem data, "not played"); depois de 2023 a liga parou dois anos (2024 e 2025, a briga entre a FAM e os clubes).
- o ogol dá Club Eagles 0-0 Maziya (19/12) e a RSSSF 0-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF (o Sidibari, sidibari.com/?p=6948, confirma a vitória: "Maziya defeated Eagles on December 19, 2023, to secure the title on the final day of the season"; o Soccerway também dá Maziya 1-0 Club Eagles, lido em 02/01/2027); os 8 jogos dados dos que desistiram (Club Valencia e Club Green Streets) ficam sem data ("not played").
- o artilheiro da soma dos gols com autor (Ahmed Rizuvan, Club Eagles, 22; as caixas da Wikipédia) fica de fora: a outra fonte que o dá é a própria Wikipédia (23 gols no artigo da temporada e no da liga; D-75).
- 9 jogos com o mando do ogol e do Soccerway (a RSSSF dá o outro clube como mandante; todos os jogos no Estádio Nacional de Malé).
- autores dos gols de 42 jogo(s) pelas caixas de jogo da Wikipédia (183 gols).
- 1 cartões pelas caixas de jogo da Wikipédia.
- 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- ogol: 43 iguais, 1 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- caixas da Wikipédia: 44 iguais, 0 diferentes.
- Diferenças: 2023-12-19 Club Eagles 0-1 Maziya (ogol 0-0).

### 2025/26

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: ogol.
- a primeira desde 2023, de 18/09/2025 a 06/02/2026; o New Radiant voltou no lugar do Super United Sports, que faliu (RSSSF: "New Radiant SC replaced Super United Sports, who went bankrupt").
- a matriz da Wikipédia repete a tabela de confrontos da RSSSF, menos 4 casas com outro placar (Buru Sports Club x TC Sports Club 3-0, Club Green Streets x Club Eagles 2-3, Club Valencia x Club Eagles 0-3 e TC Sports Club x New Radiant 5-0), que nenhum jogo do par tem no ogol, nas caixas de jogo e na tabela de confrontos da RSSSF (que fecha a tabela dela): erros da matriz.
- artilheiro: o transfermarkt (lista de artilheiros da MLD1 2025/26, baixada em 02/01/2027: "Sergio Mendi", 1º com 12 gols) e a Wikipédia (a tabela "Top scorers" do artigo da temporada, 12) conferem o Sergio Mendigutxia (Maziya); a Wikipédia também dá 12 ao Mohamed Naim (Buru Sports Club, 12 na soma) e ao Ali Fasir (New Radiant, 10 na soma), que o transfermarkt não dá com 12: fonte única (a soma vem das caixas de jogo da mesma Wikipédia e não conta como 2ª fonte), ficam de fora (D-75, D-324).
- Odi Sports Club x Victory Sports Club (2025-10-02) no ogol: corrigido (o ogol dá 3-1; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia (com os 5 autores) dão 3-2, e a tabela da RSSSF fecha com ele).
- Maziya x Club Green Streets (2025-12-11) no ogol: corrigido (o ogol dá o Maziya como mandante nos dois jogos do par (9-0 em 25/10 e 2-1 em 11/12); a tabela de confrontos da RSSSF (Green Streets 1-2 Maziya) e a caixa de jogo da Wikipédia de 11/12 dão o Green Streets como mandante deste jogo).
- New Radiant x Club Green Streets (2026-02-05) no ogol: corrigido (o ogol dá 3-0; o Green Streets não se apresentou na última rodada e perdeu por W.O., 2-0 (o artigo do clube na Wikipédia: "failed to fulfill their fixture against New Radiant, resulting in a 2-0 forfeit loss"; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 2-0, e a tabela da RSSSF fecha com ele)).
- Maziya x Odi Sports Club (2026-02-06) no ogol: corrigido (o ogol dá 2-0; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 1-0, e a tabela da RSSSF fecha com ele).
- jogos pelo ogol, com a data e a hora (a RSSSF só tem a tabela de confrontos, sem as datas), conferidos com a tabela de confrontos da RSSSF pelo par de clubes (todos os jogos no Estádio Nacional: o mandante é só a designação, e há pares com o mesmo mandante nos dois jogos).
- autores dos gols de 83 jogo(s) pelas caixas de jogo da Wikipédia (271 gols).
- 7 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo).
- tabela de confrontos da RSSSF (pelo par): 90 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- matriz da Wikipédia (pelo par): 86 iguais, 4 diferentes.
- caixas da Wikipédia: 89 iguais, 0 diferentes.
- Diferenças: Buru Sports Club x TC Sports Club: matriz da Wikipédia 3-0, sem jogo do par com esse placar (jogos: TC Sports Club 1-1 Buru Sports Club, Buru Sports Club 0-3 TC Sports Club); Club Green Streets x Club Eagles: matriz da Wikipédia 2-3, sem jogo do par com esse placar (jogos: Club Eagles 1-1 Club Green Streets); Club Valencia x Club Eagles: matriz da Wikipédia 0-3, sem jogo do par com esse placar (jogos: Club Eagles 0-2 Club Valencia); TC Sports Club x New Radiant: matriz da Wikipédia 5-0, sem jogo do par com esse placar (jogos: TC Sports Club 0-6 New Radiant).
- Artilheiro: Sergio Mendigutxia (Maziya), 12.
