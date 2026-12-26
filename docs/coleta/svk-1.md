# Campeonato Eslovaco — coleta de dados

Gerado por `python coleta/svk-1/importar.py`. Pacote em `data/coleta/svk-1/pacote/`.

**Edições:** 33: a liga da Eslováquia independente, de 1993/94 a 2025/26. Ficam de fora a liga do Estado eslovaco da Segunda Guerra (1939/40 a 1943/44), os anos na liga tchecoslovaca (1945 a 1993, no tch-1), as barragens com a 2ª divisão e 2026/27.

**Total:** 6464 jogos (4568 com data, 4019 com a hora local), 17000 gols, 33 clubes. Sem a ESPN e sem o football-data (não têm a liga eslovaca): sem autores dos gols nem cartões.

**Fontes:**
- ogol (zerozero, "liga-eslovaca"): base dos jogos desde 2002/03, com data, hora (no horário de Brasília; no pacote, a hora local da Eslováquia) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-svk-1/`;
- Wikipédia (en): matriz de resultados (base dos jogos de 1993/94 a 2001/02, sem datas; depois, conferência jogo a jogo) e tabelas (ordem oficial, punições, notas);
- RSSSF: a página de cada temporada (tabless/slowYY.html; a tabela, conferida com a da Wikipédia), a lista de campeões (slowchamp.html) e a de artilheiros (slowtops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e dissolução viram "não caiu").

**Formatos:** pontos corridos em dois, três ou quatro turnos; em alguns anos, fase regular e grupos finais.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 47 tabelas, confronto direto em 11, número de vitórias em 0).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1993/94 | 12 | 192 | 514 | 0 | 3 / 2 | Slovan Bratislava | — |
| 1994/95 | 12 | 192 | 548 | 0 | 4 / 2 | Slovan Bratislava | — |
| 1995/96 | 12 | 192 | 538 | 0 | 4 / 2 | Slovan Bratislava | — |
| 1996/97 | 16 | 240 | 605 | 0 | 2 / 0 | VSS Košice | — |
| 1997/98 | 16 | 240 | 616 | 0 | 0 / 2 | VSS Košice | — |
| 1998/99 | 16 | 240 | 616 | 0 | 2 / 0 | Slovan Bratislava | — |
| 1999/00 | 16 | 240 | 591 | 0 | 0 / 2 | Inter Bratislava | — |
| 2000/01 | 10 | 180 | 515 | 0 | 2 / 0 | Inter Bratislava | — |
| 2001/02 | 10 | 180 | 453 | 0 | 2 / 0 | Žilina | — |
| 2002/03 | 10 | 180 | 502 | 0 | 2 / 0 | Žilina | — |
| 2003/04 | 10 | 180 | 449 | 0 | 2 / 0 | Žilina | — |
| 2004/05 | 10 | 180 | 447 | 0 | 2 / 0 | Petržalka | — |
| 2005/06 | 10 | 180 | 456 | 0 | 1 / 1 | Ružomberok | — |
| 2006/07 | 12 | 188 | 479 | 0 | 2 / 2 | Žilina | — |
| 2007/08 | 12 | 198 | 534 | 0 | 2 / 0 | Petržalka | — |
| 2008/09 | 12 | 198 | 516 | 0 | 2 / 0 | Slovan Bratislava | — |
| 2009/10 | 12 | 198 | 471 | 0 | 2 / 0 | Žilina | — |
| 2010/11 | 12 | 198 | 436 | 0 | 2 / 0 | Slovan Bratislava | — |
| 2011/12 | 12 | 198 | 454 | 0 | 2 / 0 | Žilina | — |
| 2012/13 | 12 | 198 | 466 | 0 | 2 / 0 | Slovan Bratislava | Nitra -3 pontos |
| 2013/14 | 12 | 198 | 566 | 0 | 2 / 0 | Slovan Bratislava | DAC Dunajská Streda -6 pontos |
| 2014/15 | 12 | 198 | 531 | 0 | 2 / 0 | AS Trenčín | — |
| 2015/16 | 12 | 198 | 524 | 0 | 2 / 0 | AS Trenčín | — |
| 2016/17 | 11 | 165 | 455 | 0 | 2 / 0 | Žilina | — |
| 2017/18 | 12 | 192 | 506 | 0 | 6 / 0 | Spartak Trnava | — |
| 2018/19 | 12 | 192 | 552 | 0 | 6 / 0 | Slovan Bratislava | — |
| 2019/20 | 12 | 165 | 424 | 0 | 6 / 0 | Slovan Bratislava | — |
| 2020/21 | 12 | 195 | 569 | 0 | 6 / 0 | Slovan Bratislava | — |
| 2021/22 | 12 | 195 | 513 | 0 | 6 / 0 | Slovan Bratislava | — |
| 2022/23 | 12 | 195 | 542 | 0 | 6 / 0 | Slovan Bratislava | — |
| 2023/24 | 12 | 192 | 523 | 0 | 6 / 0 | Slovan Bratislava | — |
| 2024/25 | 12 | 195 | 547 | 0 | 6 / 0 | Slovan Bratislava | — |
| 2025/26 | 12 | 192 | 542 | 0 | 6 / 0 | Slovan Bratislava | — |

## Conferência e ocorrências, temporada a temporada

### 1993/94

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- tabela da Wikipédia x jogos — Lokomotíva Košice tabela [32, 7, 14, 11, 30, 47, 28] jogos [32, 7, 14, 11, 31, 48, 28]
- tabela da Wikipédia x jogos — Baník Prievidza tabela [32, 9, 9, 14, 34, 42, 27] jogos [32, 10, 7, 15, 35, 43, 27]
- tabela da RSSSF x jogos — Lokomotíva Košice tabela [32, 7, 14, 11, 30, 47, 28] jogos [32, 7, 14, 11, 31, 48, 28]
- tabela da RSSSF x jogos — Baník Prievidza tabela [32, 9, 9, 14, 34, 42, 27] jogos [32, 10, 7, 15, 35, 43, 27]

### 1994/95

- tabela da Wikipédia x jogos — Lokomotíva Košice tabela [22, 9, 2, 11, 34, 43, 29] jogos [22, 9, 2, 11, 35, 44, 29]
- tabela da Wikipédia x jogos — Partizán Bardejov tabela [22, 7, 5, 10, 28, 29, 26] jogos [22, 7, 5, 10, 29, 30, 26]
- tabela da RSSSF x jogos — Lokomotíva Košice tabela [22, 9, 2, 11, 34, 43, 29] jogos [22, 9, 2, 11, 35, 44, 29]
- tabela da RSSSF x jogos — Partizán Bardejov tabela [22, 7, 5, 10, 28, 29, 26] jogos [22, 7, 5, 10, 29, 30, 26]

### 1995/96

- tabela da Wikipédia x jogos — Spartak Trnava tabela [32, 19, 6, 7, 54, 32, 63] jogos [32, 19, 6, 7, 55, 32, 63]
- tabela da Wikipédia x jogos — Dukla Banská Bystrica tabela [32, 12, 11, 9, 39, 36, 47] jogos [32, 12, 11, 9, 39, 37, 47]
- tabela da RSSSF x jogos — Spartak Trnava tabela [32, 19, 6, 7, 54, 32, 63] jogos [32, 19, 6, 7, 55, 32, 63]
- tabela da RSSSF x jogos — Dukla Banská Bystrica tabela [32, 12, 11, 9, 39, 36, 47] jogos [32, 12, 11, 9, 39, 37, 47]

### 1996/97

- sem ocorrências

### 1997/98

- tabela da Wikipédia x jogos — Žilina tabela [30, 11, 9, 10, 23, 25, 42] jogos [30, 11, 9, 10, 23, 26, 42]
- tabela da Wikipédia x jogos — Baník Prievidza tabela [30, 9, 8, 13, 35, 42, 35] jogos [30, 9, 8, 13, 36, 42, 35]
- tabela da RSSSF x jogos — Žilina tabela [30, 11, 9, 10, 23, 25, 42] jogos [30, 11, 9, 10, 23, 26, 42]
- tabela da RSSSF x jogos — Baník Prievidza tabela [30, 9, 8, 13, 35, 42, 35] jogos [30, 9, 8, 13, 36, 42, 35]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1998/99

- sem ocorrências

### 1999/00

- tabela da Wikipédia x jogos — Tatran Prešov tabela [30, 14, 5, 11, 38, 42, 47] jogos [30, 14, 5, 11, 38, 41, 47]
- tabela da Wikipédia x jogos — Baník Prievidza tabela [30, 6, 4, 20, 29, 71, 22] jogos [30, 6, 4, 20, 28, 71, 22]
- tabela da RSSSF x jogos — Tatran Prešov tabela [30, 14, 5, 11, 38, 42, 47] jogos [30, 14, 5, 11, 38, 41, 47]
- tabela da RSSSF x jogos — Futura Humenné tabela [30, 10, 7, 13, 31, 43, 34] jogos [30, 10, 7, 13, 31, 43, 37] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Baník Prievidza tabela [30, 6, 4, 20, 29, 71, 22] jogos [30, 6, 4, 20, 28, 71, 22]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Spartak Dubnica', 'Futura Humenné'])

### 2000/01

- sem ocorrências

### 2001/02

- sem ocorrências

### 2002/03

- artilheiro por dois clubes na temporada (Trenčín, MŠK Žilina): fica o primeiro, Trenčín

### 2003/04

- sem ocorrências

### 2004/05

- 56 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Dukla Banská Bystrica x AS Trenčín (2004-07-24, 20:00 no ogol); Spartak Dubnica x Púchov (2004-07-24, 20:00 no ogol); Petržalka x Inter Bratislava (2004-07-25, 20:00 no ogol); Rimavská Sobota x Ružomberok (2004-07-25, 20:00 no ogol); AS Trenčín x Rimavská Sobota (2004-07-31, 20:00 no ogol); e mais 51

### 2005/06

- Dukla Banská Bystrica x Inter Bratislava (2006-04-25): fica 3-0 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- tabela da RSSSF x jogos — Spartak Dubnica tabela [36, 10, 10, 16, 41, 55, 39] jogos [36, 10, 10, 16, 41, 55, 40] (a tabela da Wikipédia fecha com os jogos)
- 20 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Dukla Banská Bystrica x AS Trenčín (2005-07-16, 20:00 no ogol); Ružomberok x Inter Bratislava (2005-07-16, 20:00 no ogol); Petržalka x Spartak Trnava (2005-07-17, 20:00 no ogol); Žilina x Nitra (2005-07-17, 20:00 no ogol); Inter Bratislava x Dukla Banská Bystrica (2005-07-23, 20:00 no ogol); e mais 15

### 2006/07

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Rimavská Sobota x Slovan Duslo Šaľa (2007-03-03)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Inter Bratislava x Spartak Dubnica (2007-03-03)
- placar diferente na matriz da Wikipédia — Spartak Trnava x AS Trenčín: ogol 3-2; Wikipédia 3-2, 2-1
- placar diferente na matriz da Wikipédia — Spartak Trnava x Spartak Dubnica: ogol 2-2; Wikipédia 2-2, 0-2
- placar diferente na matriz da Wikipédia — Spartak Trnava x Inter Bratislava: ogol 1-0; Wikipédia 1-0, 3-1
- placar diferente na matriz da Wikipédia — AS Trenčín x Spartak Trnava: ogol 0-0; Wikipédia 0-0, 1-1
- placar diferente na matriz da Wikipédia — AS Trenčín x Spartak Dubnica: ogol 0-1; Wikipédia 0-1, 0-0
- placar diferente na matriz da Wikipédia — AS Trenčín x Inter Bratislava: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — Spartak Dubnica x Spartak Trnava: ogol 1-0; Wikipédia 1-0, 2-1
- placar diferente na matriz da Wikipédia — Spartak Dubnica x AS Trenčín: ogol 0-0; Wikipédia 0-0, 3-1
- placar diferente na matriz da Wikipédia — Spartak Dubnica x Inter Bratislava: ogol 5-2; Wikipédia 5-2, 0-0
- placar diferente na matriz da Wikipédia — Inter Bratislava x Spartak Trnava: ogol 2-0; Wikipédia 2-0, 1-1
- placar diferente na matriz da Wikipédia — Inter Bratislava x AS Trenčín: ogol 2-2; Wikipédia 2-2, 3-1
- placar diferente na matriz da Wikipédia — Inter Bratislava x Spartak Dubnica: ogol 1-1; Wikipédia 1-1, 1-0
- tabela da Wikipédia x jogos — Dukla Banská Bystrica tabela [22, 8, 7, 7, 23, 25, 31] jogos [22, 8, 7, 7, 24, 26, 31] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — AS Trenčín tabela [22, 3, 5, 14, 17, 32, 14] jogos [22, 3, 5, 14, 18, 33, 14] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Dukla Banská Bystrica tabela [28, 7, 6, 15, 24, 46, 25] jogos [28, 7, 6, 15, 24, 46, 27] (a tabela da Wikipédia fecha com os jogos)
- a classificação final traz os números das tabelas publicadas (grupo do título), não a soma dos jogos (D-74); os eliminados antes, os da fase regular

### 2007/08

- Senec não está na temporada seguinte, mas não caiu: fundiu-se com o DAC Dunajská Streda, que ficou com a vaga dele na Superliga de 2008/09 (Wikipédia: "merged with FC Senec and took their place in Superliga")

### 2008/09

- Nitra x Spartak Trnava (2009-05-09): fica 1-1 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas

### 2009/10

- sem ocorrências

### 2010/11

- sem ocorrências

### 2011/12

- sem ocorrências

### 2012/13

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Spartak Myjava x AS Trenčín: ogol 0-2; Wikipédia 2-3, 0-2
- placar diferente na matriz da Wikipédia — AS Trenčín x Spartak Myjava: ogol 1-0, 3-2; Wikipédia 1-0

### 2013/14

- placar diferente na matriz da Wikipédia — Spartak Myjava x ViOn Zlaté Moravce: ogol 0-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — ViOn Zlaté Moravce x AS Trenčín: ogol 1-2, 1-3; Wikipédia 1-3, 1-3
- placar diferente na matriz da Wikipédia — Žilina x Spartak Myjava: ogol 1-0, 2-2; Wikipédia 1-0, 1-0

### 2014/15

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Ružomberok x Spartak Myjava: ogol 1-1, 2-1, 2-2; Wikipédia 2-2, 2-1
- placar diferente na matriz da Wikipédia — Spartak Trnava x Železiarne Podbrezová: ogol 0-1, 3-1; Wikipédia 0-1
- VSS Košice não está na temporada seguinte, mas não caiu: licença negada para 2015/16, 6º colocado (RSSSF, slow2015.html: "Denied License"; "as MFK Košice did not obtain a first level license for 2015/16, ŽP Šport Podbrezová remain at the top level")
- rebaixados (Dukla Banská Bystrica) diferentes da marca da Wikipédia (Dukla Banská Bystrica, VSS Košice)

### 2015/16

- Spartak Myjava x DAC Dunajská Streda (2016-02-28): fica DAC Dunajská Streda 1-1 Spartak Myjava (mando da matriz da Wikipédia); o ogol dá Spartak Myjava 1-1 DAC Dunajská Streda
- Žilina x Zemplín Michalovce (2016-05-20): fica Zemplín Michalovce 3-0 Žilina (mando da matriz da Wikipédia); o ogol dá Žilina 0-3 Zemplín Michalovce
- ViOn Zlaté Moravce x Ružomberok (2016-03-15): fica 0-2 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas

### 2016/17

- Slovan Bratislava x DAC Dunajská Streda: data corrigida para 2016-11-06 (o ogol dá 08/04/2017 (o dia da 26ª rodada, com o mesmo par); a RSSSF dá a 15ª rodada em 06/11/2016)
- Zemplín Michalovce x ViOn Zlaté Moravce: data corrigida para 2016-11-05 (o ogol dá 08/04/2017 (o dia da 26ª rodada, com o mesmo par); a RSSSF dá a 15ª rodada em 05/11/2016)
- 33 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: ViOn Zlaté Moravce x Spartak Myjava (2016-07-16)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — AS Trenčín x Zemplín Michalovce: ogol 0-2, 4-1; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — Zemplín Michalovce x AS Trenčín: ogol 2-1; Wikipédia 2-1, 2-0
- placar diferente na matriz da Wikipédia — Slovan Bratislava x Zemplín Michalovce: ogol 3-1, 3-1, 3-1; Wikipédia 3-1, 3-1

### 2017/18

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Zemplín Michalovce', 'Železiarne Podbrezová'])

### 2018/19

- sem ocorrências

### 2019/20

- placar diferente na matriz da Wikipédia — Slovan Bratislava x Nitra: ogol 5-0; Wikipédia 4-0

### 2020/21

- sem ocorrências

### 2021/22

- Spartak Trnava x Slovan Bratislava (2021-10-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Senica x Žilina (2021-11-30): SUSP no ogol; fica 2-2 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Tatran Liptovský Mikuláš x ViOn Zlaté Moravce: ogol 0-0, 0-2; Wikipédia 0-0, 2-2
- Sereď não está na temporada seguinte, mas não caiu: licença negada para 2022/23, 5º colocado (RSSSF, slow2022.html: "Sereď were denied a license for the 2022/23 season")
- Senica não está na temporada seguinte, mas não caiu: licença negada para 2022/23, 10º colocado, fora da zona (RSSSF, slow2022.html: "Senica were denied a license for the 2022/23 season, thus Zlaté Moravce did not need to play off against relegation")
- rebaixados (Pohronie) diferentes da marca da Wikipédia (Pohronie, Senica, Sereď)

### 2022/23

- sem ocorrências

### 2023/24

- sem ocorrências

### 2024/25

- sem ocorrências

### 2025/26

- placar diferente na matriz da Wikipédia — Železiarne Podbrezová x Zemplín Michalovce: ogol 0-1, 2-2; Wikipédia 2-0, 0-1

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_svk.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Datas de 1993/94 a 2001/02:** o ogol não tem os jogos; a Wikipédia só tem a matriz.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga eslovaca.
