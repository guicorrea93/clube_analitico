# 2ª divisão boliviana (Copa Simón Bolívar, Nacional B) — coleta de dados

Gerado por `python coleta/bol-2/importar.py`. Pacote em `data/coleta/bol-2/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível nacional, de 1989 a 2026. **Edições:** 38, uma por título da lista da RSSSF (`bolcuphist.html`): a Copa Simón Bolívar como torneio de acesso (1989-2010 e 2016/17 em diante) e a Nacional B (2011/12 a 2015/16); 2026 pela Wikipédia em espanhol (D-30). Antes de 1989 não houve 2º nível nacional: a Copa Simón Bolívar de 1960-1976 foi o campeonato nacional (bol-1). Fora: as ligas departamentais que as páginas trazem antes ou depois da etapa nacional (Primera A, liga de La Paz) e a Copa Bolivia de 2012-2016 (acesso à Nacional B, o 3º nível).

**Edições sem jogos (9):** 1989 a 1997: o campeão e o vice da lista.

**Fontes:** RSSSF (etapa nacional da 2ª divisão nas páginas anuais em `data/coleta/bol-1/rsssf/`): jogos de 1998 a 2025, com fases, grupos, datas e autores dos gols, e tabelas publicadas. Wikipédia em espanhol (`data/coleta/bol-2/wikipedia/`): jogos de 2009 em diante; em cada fase fica a fonte com mais jogos, e o jogo que as duas trazem com outro nome de fase entra uma vez; a ficha é a segunda fonte do campeão e do vice.

**Clubes:** a identidade segue a da bol-1 (`coleta/bol-1/clubes_bol.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/bol-2/clubes_bol2.py`. Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nas fases dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a calculada pela fase alcançada e pelos pontos (com as tabelas das fases que só têm tabela); o campeão e o vice da lista ficam em 1º e 2º. 3 pontos por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Enrique Happ | - |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad Cruceña | - |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Enrique Happ | - |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Enrique Happ | - |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Santa Cruz | - |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Stormers | - |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Municipal de La Paz | - |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Blooming | - |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Potosí | - |
| 1998 | 18 | 41 (41) | 187 | 1 | 0 / 0 | Unión Central | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1999 | 18 | 42 (42) | 151 | 0 | 0 / 0 | Atlético Pompeya | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000 | 18 | 42 (42) | 158 | 5 | 0 / 0 | Iberoamericana | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 18 | 27 (27) | 93 | 0 | 1 / 2 | San José | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 | 8 | 16 (16) | 47 | 12 | 0 / 0 | Aurora | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 | 18 | 70 (70) | 233 | 22 | 3 / 0 | La Paz FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004 | 18 | 62 (62) | 214 | 55 | 3 / 0 | Destroyers | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 | 18 | 61 (61) | 203 | 175 | 3 / 0 | Universitario de Sucre | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 | 18 | 72 (72) | 240 | 240 | 6 / 0 | Real Mamoré | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 | 18 | 69 (69) | 241 | 44 | 5 / 0 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 17 | 60 (60) | 196 | 0 | 4 / 0 | Nacional Potosí | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 18 | 68 (68) | 241 | 212 | 5 / 0 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 | 18 | 66 (66) | 192 | 191 | 5 / 0 | Nacional Potosí | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011/12 | 13 | 91 (91) | 270 | 0 | 3 / 0 | Petrolero de Yacuiba | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012/13 | 15 | 93 (93) | 316 | 0 | 4 / 0 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013/14 | 15 | 93 (93) | 307 | 0 | 5 / 0 | Universitario de Pando | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014/15 | 15 | 93 (93) | 344 | 0 | 5 / 0 | Ciclón | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015/16 | 14 | 84 (84) | 255 | 0 | 5 / 0 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016/17 | 14 | 92 (92) | 273 | 0 | 5 / 1 | Aurora | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 20 | 121 (121) | 484 | 0 | 2 / 1 | Royal Pari | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 21 | 143 (143) | 514 | 0 | 3 / 1 | Always Ready | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 21 | 140 (140) | 530 | 0 | 3 / 1 | Palmaflor | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 29 | 44 (44) | 143 | 0 | 9 / 0 | Real Tomayapo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 35 | 46 (46) | 150 | 0 | 9 / 0 | Universitario de Vinto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 34 | 31 (31) | 95 | 0 | 17 / 0 | Vaca Díez | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 40 | 225 (225) | 722 | 0 | 16 / 1 | Gualberto Villarroel | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 65 | 58 (58) | 193 | 0 | 22 / 0 | ABB | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 24 | 32 (32) | 98 | 0 | 6 / 0 | Real Potosí | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 69 | 408 (408) | 1514 | 0 | 33 / 1 | Integración del Norte San Juan | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1989

- só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)

### 1990

- só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)

### 1991

- só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)

### 1992

- só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)

### 1993

- só o campeão e o vice (lista da RSSSF)

### 1994

- só o campeão e o vice (lista da RSSSF)

### 1995

- só o campeão e o vice (lista da RSSSF)

### 1996

- só o campeão e o vice (lista da RSSSF)
- artilheiro: a lista da Wikipédia es dá Víctor Hugo Antelo (14); a 2ª fonte dá nada: sem artilheiro (D-75)

### 1997

- só o campeão e o vice (lista da RSSSF)

### 1998

- sem ocorrências

### 1999

- sem ocorrências

### 2000

- corrigido — Iberoamericana x Aurora (2000-12-17): divergência dos pênaltis da final (BOL2-022)

### 2001

- tabela publicada x jogos — bol01:921: Aurora tabela [5, 4, 1, 0, None, None] jogos [1, 1, 0, 0, 3, 1] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Universitario de Tarija tabela [5, 2, 2, 1, None, None] jogos [1, 1, 0, 0, 1, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Atlético Independiente de Cochabamba tabela [5, 2, 1, 2, None, None] jogos [1, 1, 0, 0, 2, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Guaraní de Sucre tabela [5, 2, 0, 3, None, None] jogos [1, 0, 0, 1, 0, 2] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Fancesa tabela [5, 2, 0, 3, None, None] jogos [1, 0, 0, 1, 0, 1] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Ciclón tabela [5, 1, 0, 4, None, None] jogos [1, 0, 0, 1, 1, 3] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:939: San José tabela [5, 4, 1, 0, None, None] jogos [1, 1, 0, 0, 2, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:939: Ingenieros tabela [5, 3, 1, 1, None, None] jogos [1, 1, 0, 0, 1, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:939: Litoral de La Paz tabela [5, 3, 0, 2, None, None] jogos [2, 0, 0, 2, 0, 3] — faltam 3 jogo(s) do clube na página

### 2002

- sem ocorrências

### 2003

- artilheiro: a lista da Wikipédia es dá Ronald Justiniano (14); a 2ª fonte dá Ricardo Moreno (2); Juan Maraude (2); Juan Jose Gonzales (2); Juan Vallejos (2) na contagem dos gols com autor: sem artilheiro (D-75)

### 2004

- sem ocorrências

### 2005

- sem ocorrências

### 2006

- artilheiro: a lista da Wikipédia es dá Juan Maraude (15); a 2ª fonte dá Juan Maraude (8); Aldo Peña (8) na contagem dos gols com autor: sem artilheiro (D-75)
- não jogado — Universidad Cruceña Guabirá (2006-09-02): annulled; originally 2-2, irregularities

### 2007

- sem ocorrências

### 2008

- sem ocorrências

### 2009

- corrigido — Ciclón x Guabirá (2009-12-03): nota da vitória dada ao Guabirá em português (BOL2-022)
- artilheiro: a lista da Wikipédia es dá Gonzalo Acosta (16); a 2ª fonte dá Wellington Martins (11) na contagem dos gols com autor: sem artilheiro (D-75)
- decidido fora de campo — 31 de Octubre Fraternidad Tigres (2009-10-13): awarded 0-3, originally 3-3; 31 de Octubre used ineligible player
- W.O./pontos para o visitante — Ciclón Guabirá (2009-12-03)

### 2010

- sem ocorrências

### 2011/12

- sem ocorrências

### 2012/13

- Fase de grupos: os jogos são os da Wikipédia (ela tem os 60; a RSSSF, 56). Dois placares divergem entre as fontes, e a própria RSSSF marca a dúvida: Universitario de Cochabamba x Guabirá, 1-2 na RSSSF ("[3-1?]") e 3-1 na Wikipédia; Ciclón x García Agreda, 2-2 na RSSSF ("[0-0?]") e 0-0 na Wikipédia. O Soccerway dá os da RSSSF, e com eles as tabelas dos grupos B e C da RSSSF fecham: ficam 1-2 e 2-2 (BOL2-004, 23/12/2026; antes ficava o da Wikipédia).
- Mandos que o Soccerway dá ao contrário (BOL2-011, 25/12/2026): Vaca Díez x Universitario de Beni e Real Mamoré x Real Santa Cruz (07/11), Vaca Díez x Real Santa Cruz (05/11), Universitario de Beni x Real Santa Cruz e Vaca Díez x Sport Boys (01/11/2012): a RSSSF (bol2013:914-929, Serie A) dá o mesmo mando da Wikipédia; ficam (duas fontes contra uma). A data do Flamengo x Oruro Royal do hexagonal (Wikipédia 23/03/2013, Soccerway 04/04; BOL2-010) fica a da Wikipédia, que traz a data na linha do jogo (sem 3ª fonte).
- Sport Boys Warnes +2 e Flamengo de Sucre -3 na classificação (BOL2-003): o Flamengo x Sport Boys de 09/03/2013 (1-1) contou como empate, mas os 3 pontos foram dados ao Sport Boys (o Flamengo usou estrangeiros demais) e o Flamengo perdeu mais 2 pontos (RSSSF bol2013:1043-1052, "[+2]" e "[-3]" na tabela do hexagonal).
- corrigido — Universitario de Cochabamba x Guabirá (2012-11-25): RSSSF (1-2) e Soccerway contra a Wikipédia (3-1); a tabela do grupo B da RSSSF fecha com 1-2 (BOL2-004)
- corrigido — Ciclón x García Agreda (2012-11-18): RSSSF (2-2) e Soccerway contra a Wikipédia (0-0); a tabela do grupo C da RSSSF fecha com 2-2 (BOL2-004)
- corrigido — Flamengo de Sucre x Sport Boys Warnes (2013-03-09): pontos do Flamengo x Sport Boys dados ao Sport Boys (BOL2-003)

### 2013/14

- Datas da 1ª fase que o Soccerway dá diferentes (BOL2-010, 25/12/2026): Universidad Cruceña 9-0 Municipalidad de Yacuiba (Wikipédia 18/11/2013, Soccerway 29/11) e PSJ La Palmera 0-2 Universitario de Pando (29/11 e 18/11): as duas datas parecem trocadas entre as duas linhas da Fecha 1, mas nenhuma 3ª fonte decide e a Wikipédia dá a data na linha de cada jogo (coluna "Fecha"): ficam as da Wikipédia; o mesmo no Municipalidad de Yacuiba 1-7 PSJ La Palmera (11/11 e 13/11). O PSJ La Palmera tinha 2 jogos em 15/11/2013 na Wikipédia (Universitario de Pando 4-0 e 2-2 Municipalidad de Yacuiba): o 2º vai para 16/11, a data do Soccerway (um clube não joga duas vezes no dia). O mando do García Agreda x Ciclón (20/10, o Soccerway dá o García Agreda em casa; BOL2-011) fica o da Wikipédia: a RSSSF (bol2014) só tem as tabelas desta fase.
- corrigido — PSJ La Palmera x Municipalidad de Yacuiba (2013-11-15): o PSJ La Palmera com 2 jogos no mesmo dia; o Soccerway dá 16/11 (BOL2-010)

### 2014/15

- Universitario de Beni 3-0 Real Mapajo (Wikipédia, 30/11/2014): o Soccerway dá 1-0 em 05/11 (BOL2-010 e BOL2-012); pode ser o outro jogo do par; sem 3ª fonte, fica a Wikipédia.

### 2015/16

- sem ocorrências

### 2016/17

- tabela publicada x jogos — bol2017:1375: Fancesa tabela [8, 4, 1, 3, 17, 9] jogos [8, 4, 1, 3, 17, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1375: Quebracho tabela [8, 3, 1, 4, 22, 12] jogos [8, 3, 1, 4, 21, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2017

- Flamengo de Sucre 1-11 Ciclón: Wikipédia 12/11/2017, Soccerway 10/11 (BOL2-010); fica a Wikipédia (sem 3ª fonte). A final extra Deportivo Kala x Royal Pari (20/12): o Soccerway dá o Royal Pari em casa em 21/12 (BOL2-011); a RSSSF (bol2017:1488, "Deportivo Kala 2-6 Royal Pari FC") dá o mesmo mando da Wikipédia: fica.
- torneio curto para o acesso de mais um clube (a 1ª divisão passou a 14 clubes)
- tabela publicada x jogos — bol2017:1456: Atlético Bermejo tabela [12, 9, 3, 0, 29, 8] jogos [12, 9, 3, 0, 28, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1456: Quebracho tabela [12, 8, 2, 2, 28, 9] jogos [12, 8, 2, 2, 29, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1456: Wilstermann Cooperativas tabela [12, 4, 1, 7, 16, 33] jogos [12, 4, 1, 7, 16, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1456: Atlético Sucre tabela [12, 3, 2, 7, 23, 30] jogos [12, 3, 2, 7, 23, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2018

- Final extra Always Ready x Avilés Industrial (18/12): o Soccerway dá o Avilés em casa (BOL2-011); a RSSSF (bol2018:1190, "Always Ready 3-0 Avilés Industrial") dá o mesmo mando da Wikipédia: fica.
- tabela publicada x jogos — bol2018:1134: Gatty Ribeiro tabela [10, 6, 3, 1, 19, 6] jogos [10, 6, 3, 1, 21, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2018:1134: Mariscal Sucre de Cobija tabela [10, 6, 1, 3, 28, 14] jogos [10, 6, 1, 3, 29, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2018:1134: Deportivo Kivón tabela [10, 3, 1, 6, 16, 26] jogos [10, 3, 1, 6, 15, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- artilheiro: a lista da Wikipédia es dá Primo Romero (15); a 2ª fonte dá nada: sem artilheiro (D-75)

### 2019

- tabela publicada x jogos — bol2019:1247: Independiente Petrolero tabela [14, 7, 4, 3, 43, 21] jogos [14, 7, 4, 3, 45, 19] — a diferença vem de Deportivo Fortaleza x Independiente Petrolero (2019-08-18), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — bol2019:1247: Deportivo Fortaleza tabela [14, 1, 3, 10, 14, 62] jogos [14, 1, 3, 10, 12, 64] — a diferença vem de Deportivo Fortaleza x Independiente Petrolero (2019-08-18), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — Real Tomayapo x Real Santa Cruz (2019-12-15): pênaltis 2-4 da RSSSF (bol2019:1285) e das cobranças da Wikipédia, contra o 3:4 do campo "resultado penalti" (BOL2-012)
- artilheiro: a lista da Wikipédia es dá Juan Carlos Silos (16); a 2ª fonte dá Juan Godoy (7) na página da temporada: sem artilheiro (D-75)
- decidido fora de campo — Deportivo Fortaleza 2-1 Independiente Petrolero (2019-08-18): o tribunal deu 0-3 (nota da Wikipédia)

### 2020

- corrigido — Cochabamba FC x Stormers San Lorenzo (2020-12-02): a página repete na ida os pênaltis da volta (a série foi decidida nos pênaltis só na volta; o Soccerway dá os pênaltis só na volta) (BOL2-012)
- corrigido — Real Tomayapo x Fancesa (2020-12-20): RSSSF 2-1 [5-4 pen] e os três gols da Wikipédia contra o "0:1" do campo resultado dela (BOL2-005)
- fases só com a tabela publicada (sem os jogos): Primeira fase A (bol2020:586); Primeira fase B (bol2020:592); Primeira fase C (bol2020:598); Primeira fase D (bol2020:604); Primeira fase E (bol2020:608); Primeira fase F (bol2020:615); Primeira fase G (bol2020:621); Primeira fase H (bol2020:628); Primeira fase I (bol2020:634): os números delas entram na campanha da classificação
- artilheiro: a lista da Wikipédia es dá Maximiliano Martínez (13); a 2ª fonte dá Matías Vicedo (4) na página da temporada: sem artilheiro (D-75)

### 2021

- corrigido — Mojocoya FC x García Agreda (2021-10-12): a página repete na ida os pênaltis da volta (a série foi decidida nos pênaltis só na volta; o Soccerway dá os pênaltis só na volta) (BOL2-012)
- fases só com a tabela publicada (sem os jogos): Primeira fase A (bol2021:819); Primeira fase B (bol2021:826); Primeira fase C (bol2021:833); Primeira fase D (bol2021:840); Primeira fase E (bol2021:847); Primeira fase F (bol2021:854); Primeira fase G (bol2021:860); Primeira fase H (bol2021:867); Primeira fase I (bol2021:874): os números delas entram na campanha da classificação

### 2022

- Final única Vaca Díez 2-2 Libertad Gran Mamoré (24/11, 4-2 nos pênaltis): o Soccerway dá o Libertad como mandante (BOL2-011); fica a RSSSF (bol2022:1291-1292).
- corrigido — Stormers x Real Trópico (2022-10-05): a página repete na ida os pênaltis da volta (a série foi decidida nos pênaltis só na volta; o Soccerway dá os pênaltis só na volta) (BOL2-012)
- fases só com a tabela publicada (sem os jogos): Primeira fase 1 (bol2022:1110); Primeira fase 2 (bol2022:1118); Primeira fase 3 (bol2022:1126); Primeira fase 4 (bol2022:1134); Primeira fase 5 (bol2022:1142); Primeira fase 6 (bol2022:1150); Primeira fase 7 (bol2022:1156); Primeira fase 8 (bol2022:1164); Primeira fase 9 (bol2022:1172); Segunda fase A (bol2022:1185); Segunda fase B (bol2022:1191); Segunda fase C (bol2022:1197); Segunda fase D (bol2022:1203); Segunda fase E (bol2022:1209); Segunda fase F (bol2022:1215); Segunda fase G (bol2022:1221); Segunda fase H (bol2022:1227): os números delas entram na campanha da classificação

### 2023

- Huayna Potosí Palcoco (grupo 4, La Paz): a tabela da RSSSF (bol2023:1322) dá "-2 [-3]" com 0 vitórias e 0 empates: os pontos não fecham com a punição (0 - 3 = -3) e o leitor de tabela comum perde o sinal (grava 2): a punição fica de fora da classificação (BOL2-003; o sinal é do código comum). O River 66 1-2 Universidad Cruceña de 18/06 não é o jogo de 16/07 que o Soccerway dá (2-2, com o mando ao contrário): é o outro jogo do par (BOL2-011).
- tabela publicada x jogos — bol2023:1344: Ciudad Nueva Santa Cruz tabela [8, 6, 1, 1, 25, 8] jogos [8, 5, 1, 2, 23, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2023:1344: Torre Fuerte tabela [8, 5, 0, 3, 15, 7] jogos [8, 6, 0, 2, 17, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2023:1344: River 66 tabela [8, 1, 2, 5, 9, 22] jogos [7, 1, 1, 5, 7, 20] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — bol2023:1344: Universidad Cruceña tabela [8, 1, 2, 5, 6, 20] jogos [7, 1, 1, 5, 4, 18] — faltam 1 jogo(s) do clube na página
- punição sem conferir com a linha: Huayna Potosí Palcoco -3 (RSSSF bol2023, linha 1317: 0V 0E -2 pts, marca «[-3]»): fora do ajuste

### 2024

- Mata-mata departamental (Cochabamba, La Paz, Potosí e Tarija): fase da 1ª etapa, que conta na campanha de todos os clubes dela (era "Desempate departamental", que não contava para quem só jogou a 1ª etapa; BOL2-002). Quartas, semifinais e final com a data da Wikipédia ("{{fecha|6|11|}}", sem o ano: BOL2-009), que bate com o Soccerway.
- fases só com a tabela publicada (sem os jogos): Primeira fase 1 (bol2024:1127); Primeira fase 2 (bol2024:1152); Primeira fase 2A (bol2024:1138); Primeira fase 2B (bol2024:1145); Primeira fase 3A (bol2024:1161); Primeira fase 3B (bol2024:1168); Primeira fase 4A (bol2024:1200); Primeira fase 4B (bol2024:1207); Primeira fase 5 (bol2024:1227); Primeira fase 6A (bol2024:1238); Primeira fase 6B (bol2024:1244); Primeira fase 7A (bol2024:1252); Primeira fase 7B (bol2024:1259); Primeira fase 8 (bol2024:1296); Primeira fase 9A (bol2024:1310); Primeira fase 9B (bol2024:1317); Segunda fase A (bol2024:1358); Segunda fase B (bol2024:1366); Segunda fase C (bol2024:1374); Segunda fase D (bol2024:1382); Segunda fase E (bol2024:1390); Segunda fase F (bol2024:1398): os números delas entram na campanha da classificação
- artilheiro: a lista da Wikipédia es dá Ulises Navarro (25); a 2ª fonte dá nada: sem artilheiro (D-75)

### 2025

- Mata-mata (oitavas à final): a RSSSF não dá as datas; ficam as do Soccerway, jogo a jogo pelo par e pelo placar (BOL2-009).
- Soccerway (BOL2-008/009): 30 jogos do mata-mata com a data do Soccerway
- fases só com a tabela publicada (sem os jogos): Segunda fase A (bol2025:1320); Segunda fase B (bol2025:1328); Segunda fase C (bol2025:1336); Segunda fase D (bol2025:1344); Segunda fase E (bol2025:1352); Segunda fase F (bol2025:1360): os números delas entram na campanha da classificação

### 2026

- Mata-mata (oitavas à final, 30 jogos): o chaveamento da Wikipédia não dá data nem mando; data e mando são os do Soccerway (o mesmo placar nos 30; 22 com o mando trocado em relação ao presumido; BOL2-008).
- campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025; D-30: a temporada terminou em 05/12/2026)
- tabela publicada x jogos — wiki-es_2026:2969: Primero de Mayo de Trinidad tabela [6, 6, 0, 0, 40, 3] jogos [6, 6, 0, 0, 38, 3] — a outra tabela publicada (wiki-es_2026) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2026:2969: Universitario de Beni tabela [6, 3, 0, 3, 9, 10] jogos [6, 3, 0, 3, 9, 8] — a outra tabela publicada (wiki-es_2026) fecha com os jogos: o erro é desta tabela
- Soccerway (BOL2-008/009): 30 jogos do mata-mata com a data do Soccerway, 22 com o mando trocado (o do chaveamento da Wikipédia era presumido)

