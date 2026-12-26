# Campeonato Estoniano — coleta de dados

Gerado por `python coleta/est-1/importar.py`. Pacote em `data/coleta/est-1/pacote/`.

**Edições:** 55, de 1921 a 2026: os 55 títulos "Republic of Estonia" da lista da RSSSF (estchamp.html): 19 do entreguerras (o mata-mata de 1921 a 1928, a liga de 1929 a 1936 e de outono-primavera de 1937/38 a 1939/40) e 36 desde 1992 (a primavera de 1992, outono-primavera de 1992/93 a 1997/98, o outono de transição de 1998 e a Meistriliiga de ano civil desde 1999). Ficam de fora 1941 e 1944 (não disputados), 1942 e 1943 (guerra), a liga da RSS da Estônia (1945-1991), os torneios de acesso e as barragens com a Esiliiga e 2027 (escopo A, Guilherme, 23/12/2026).

**Total:** 5733 jogos (4724 com data, 4682 com rodada), 19489 gols (4495 com o autor), 61 clubes. Sem a ESPN e sem o football-data (não têm a liga estoniana): sem cartões.

**Fontes:**
- Wikipédia em estoniano: os jogos do mata-mata de 1921 a 1928 ("1924. aasta Eesti jalgpalli meistrivõistluste 1. klass", pelo interlink do artigo em inglês), com a data, o estádio, o público, o árbitro e os autores dos gols (`coleta/est-1/wiki_et.py`); em 1928, só a final do Liiduklass;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1929 a 1998, sem datas; desde 1999, conferência jogo a jogo do ogol) e as tabelas (ordem oficial, punições, notas); o desempate Flora 5-2 Norma de 1993/94, pela ficha;
- RSSSF: a esthist.html (as tabelas de 1929 a 1939/40 e os jogos do mata-mata, para conferir), as tabelas de resultados de 1992 a 1996/97 (base de 1992, com cada jogo uma vez; 3º placar de 1992/93 a 1996/97), as rodadas desde 1997/98 (a rodada, a data e os autores dos gols quando a conta fecha com o placar; o voto na conferência do ogol), as tabelas dos play-offs de 2020 e 2021, a lista de campeões (estchamp.html) e a de artilheiros (esttops.html). O encoding varia de página para página (UTF-16, UTF-8, cp1252): `texto_rsssf` lê os três;
- ogol (zerozero, "liga-estoniana"): base dos jogos desde 1999, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições de antes vêm vazias. Calendários em `data/cache/ogol-est-1/`.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução, exclusão e desclassificação não são queda; `NAO_REBAIXADOS`, com a fonte). Pontos: 2 por vitória até 1993/94; 3 desde 1994/95.

**Formatos:** 1921 a 1928, mata-mata (jogo único; em 1924 e 1925, eliminação dupla); a classificação é a do mata-mata (D-02: o campeão, o vice, depois a fase alcançada). 1929 a 1939/40: pontos corridos em turno único (1929 a 1931 e 1935) ou em turno e returno. 1992: os grupos regionais e os torneios do título e do rebaixamento, com os jogos entre clubes do mesmo grupo levados (`liga_1992`; a classificação traz os números das tabelas dos torneios finais, D-74). 1993/94: o Tevalte desclassificado a uma rodada do fim (fora da tabela oficial, no fim da classificação, sem números; os jogos dele valem para os adversários) e o desempate Flora 5-2 Norma (fase "Desempate"). 1994/95 a 1997/98: o outono ("Fase regular") e a primavera dos 6 primeiros ("Grupo do título"), com a metade dos pontos da 1ª fase (`BONUS`); os 2 últimos foram ao torneio de acesso, fora. 2020 e 2021: 27 rodadas e os play-offs do título, do 5º lugar (2020) e do rebaixamento, com os pontos levados (`liga_playoffs`; as tabelas das fases são as da RSSSF).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 50 tabelas, confronto direto em 5, número de vitórias em 3, média de gols em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1921 | 4 | 4 | 20 | 5 | 0 / 0 | Tallinna Sport | — |
| 1922 | 4 | 3 | 15 | 13 | 0 / 0 | Tallinna Sport | — |
| 1923 | 3 | 2 | 7 | 7 | 0 / 0 | ESS Kalev Tallinn | — |
| 1924 | 4 | 8 | 23 | 23 | 0 / 0 | Tallinna Sport | — |
| 1925 | 6 | 13 | 42 | 42 | 0 / 0 | Tallinna Sport | — |
| 1926 | 9 | 8 | 32 | 28 | 0 / 0 | Tallinna JK | — |
| 1927 | 9 | 9 | 51 | 41 | 0 / 0 | Tallinna Sport | — |
| 1928 | 2 | 1 | 5 | 5 | 0 / 0 | Tallinna JK | — |
| 1929 | 6 | 15 | 60 | 0 | 2 / 0 | Tallinna Sport | — |
| 1930 | 4 | 6 | 31 | 0 | 2 / 0 | ESS Kalev Tallinn | — |
| 1931 | 6 | 15 | 55 | 0 | 2 / 0 | Tallinna Sport | — |
| 1932 | 6 | 30 | 120 | 0 | 0 / 2 | Tallinna Sport | — |
| 1933 | 6 | 30 | 126 | 0 | 1 / 1 | Tallinna Sport | — |
| 1934 | 6 | 30 | 99 | 0 | 2 / 0 | Estonia Tallinn | — |
| 1935 | 8 | 28 | 100 | 0 | 1 / 1 | Estonia Tallinn | — |
| 1936 | 8 | 56 | 248 | 0 | 2 / 0 | Estonia Tallinn | — |
| 1937/38 | 8 | 56 | 277 | 0 | 2 / 0 | Estonia Tallinn | — |
| 1938/39 | 8 | 56 | 231 | 0 | 1 / 1 | Estonia Tallinn | — |
| 1939/40 | 8 | 56 | 221 | 0 | 1 / 1 | Tartu Olümpia | — |
| 1992 | 14 | 67 | 301 | 0 | 8 / 0 | Norma Tallinn | — |
| 1992/93 | 12 | 132 | 530 | 0 | 2 / 0 | Norma Tallinn | — |
| 1993/94 | 12 | 133 | 486 | 7 | 2 / 0 | Flora (Tallinn) | — |
| 1994/95 | 8 | 86 | 282 | 0 | 3 / 1 | Flora (Tallinn) | — |
| 1995/96 | 8 | 86 | 274 | 0 | 4 / 0 | Lantana Tallinn | — |
| 1996/97 | 8 | 86 | 247 | 0 | 4 / 0 | Lantana Tallinn | — |
| 1997/98 | 8 | 86 | 276 | 111 | 3 / 1 | Flora (Tallinn) | — |
| 1998 | 8 | 56 | 199 | 199 | 2 / 0 | Flora (Tallinn) | — |
| 1999 | 8 | 112 | 324 | 10 | 2 / 0 | Levadia Tallinn | — |
| 2000 | 8 | 112 | 364 | 340 | 2 / 0 | Levadia Tallinn | — |
| 2001 | 8 | 112 | 400 | 373 | 1 / 1 | Flora (Tallinn) | — |
| 2002 | 8 | 112 | 419 | 391 | 2 / 0 | Flora (Tallinn) | — |
| 2003 | 8 | 112 | 423 | 412 | 2 / 0 | Flora (Tallinn) | — |
| 2004 | 8 | 112 | 415 | 378 | 2 / 0 | Levadia Tallinn | — |
| 2005 | 10 | 180 | 672 | 614 | 2 / 0 | TVMK | — |
| 2006 | 10 | 180 | 635 | 599 | 2 / 0 | Levadia Tallinn | — |
| 2007 | 10 | 180 | 654 | 28 | 1 / 1 | Levadia Tallinn | — |
| 2008 | 10 | 180 | 639 | 0 | 2 / 0 | Levadia Tallinn | — |
| 2009 | 10 | 180 | 590 | 0 | 2 / 0 | Levadia Tallinn | — |
| 2010 | 10 | 180 | 582 | 0 | 2 / 0 | Flora (Tallinn) | — |
| 2011 | 10 | 180 | 618 | 0 | 2 / 0 | Flora (Tallinn) | — |
| 2012 | 10 | 180 | 536 | 0 | 2 / 0 | Nõmme Kalju | — |
| 2013 | 10 | 180 | 510 | 0 | 2 / 0 | Levadia Tallinn | — |
| 2014 | 10 | 180 | 645 | 0 | 2 / 0 | Levadia Tallinn | — |
| 2015 | 10 | 180 | 544 | 0 | 2 / 0 | Flora (Tallinn) | — |
| 2016 | 10 | 180 | 582 | 0 | 2 / 0 | FCI Tallinn | — |
| 2017 | 10 | 180 | 658 | 0 | 2 / 0 | Flora (Tallinn) | — |
| 2018 | 10 | 180 | 685 | 0 | 2 / 0 | Nõmme Kalju | — |
| 2019 | 10 | 180 | 597 | 0 | 2 / 0 | Flora (Tallinn) | — |
| 2020 | 10 | 147 | 442 | 0 | 8 / 0 | Flora (Tallinn) | — |
| 2021 | 10 | 156 | 521 | 0 | 6 / 0 | Levadia Tallinn | — |
| 2022 | 10 | 180 | 549 | 379 | 2 / 0 | Flora (Tallinn) | Tallinna Legion -4 pontos |
| 2023 | 10 | 180 | 458 | 0 | 2 / 0 | Flora (Tallinn) | — |
| 2024 | 10 | 180 | 539 | 0 | 2 / 0 | Levadia Tallinn | — |
| 2025 | 10 | 180 | 572 | 0 | 2 / 0 | Flora (Tallinn) | — |
| 2026 | 10 | 180 | 558 | 490 | 2 / 0 | Levadia Tallinn | — |

## Conferência e ocorrências, temporada a temporada

### 1921

- 4 jogos pela Wikipédia em estoniano (4 com data); os da RSSSF (esthist.html): 4 iguais e 0 diferentes
- autores da Wikipédia em estoniano que não fecham com o placar (ou com o autor desconhecido): Tallinna JK 6-1 Võitleja Narva
- autores da Wikipédia em estoniano que não fecham com o placar (ou com o autor desconhecido): Tallinna Sport 5-3 Tallinna JK

### 1922

- 3 jogos pela Wikipédia em estoniano (3 com data); os da RSSSF (esthist.html): 3 iguais e 0 diferentes
- autores da Wikipédia em estoniano que não fecham com o placar (ou com o autor desconhecido): ESS Kalev Tallinn 2-0 Võitleja Narva

### 1923

- 2 jogos pela Wikipédia em estoniano (2 com data); os da RSSSF (esthist.html): 2 iguais e 0 diferentes
- Tartu ASK passou direto ("vabapääse" na Wikipédia em estoniano)

### 1924

- 8 jogos pela Wikipédia em estoniano (8 com data); os da RSSSF (esthist.html): 7 iguais e 0 diferentes
- Tallinna Jalgpalli Klubi x Narva KS Võitleja (1924-09-07): sem o jogo (Võitleja ei ilmunud kohale, EJL määras mängu uueks toimumisajaks 21. september.): fora

### 1925

- 13 jogos pela Wikipédia em estoniano (13 com data); os da RSSSF (esthist.html): 13 iguais e 0 diferentes

### 1926

- 8 jogos pela Wikipédia em estoniano (6 com data); os da RSSSF (esthist.html): 8 iguais e 0 diferentes
- autores da Wikipédia em estoniano que não fecham com o placar (ou com o autor desconhecido): Tallinna JK 4-0 Võitleja Narva

### 1927

- 9 jogos pela Wikipédia em estoniano (9 com data); os da RSSSF (esthist.html): 7 iguais e 0 diferentes
- Võitleja Narva x SS Kalju Nõmme (1927-08-21): 4-1 em campo; a vitória foi dada depois ao Kalju, porque o Võitleja Narva usou um jogador irregular (Remmel, do Rakvere Kalev; Wikipédia em estoniano)
- Võitleja Narva x Võitleja Tallinn (1927-08-28): 4-0 em campo; a vitória foi dada depois ao Võitleja Tallinn, porque o Võitleja Narva usou um jogador irregular (Remmel, do Rakvere Kalev; Wikipédia em estoniano)
- Tallinna Sport x SS Tervis Pärnu (1927-08-30): fica 16-0 (a RSSSF (esthist.html) e a Wikipédia em inglês dão 16-0; a Wikipédia em estoniano dá 16:1, sem o autor do gol do Tervis)
- autores da Wikipédia em estoniano que não fecham com o placar (ou com o autor desconhecido): Võitleja Tallinn 4-1 SS Kalju Nõmme
- autores da Wikipédia em estoniano que não fecham com o placar (ou com o autor desconhecido): Tallinna Sport 4-1 Võitleja Tallinn

### 1928

- 1 jogos pela Wikipédia em estoniano (1 com data); os da RSSSF (esthist.html): 1 iguais e 0 diferentes

### 1929

- sem ocorrências

### 1930

- sem ocorrências

### 1931

- a Wikipédia marca o Narva THK como rebaixado, mas ele jogou 1932; a RSSSF (esthist.html): "Relegated: none"
- rebaixados (—) diferentes da marca da Wikipédia (Narva THK)

### 1932

- a matriz da Wikipédia dá ao Narva THK 1 gol a menos e ao Puhkekodu 1 gol sofrido a menos que as tabelas da Wikipédia e da RSSSF, que concordam entre si (um placar do Narva THK x Puhkekodu); sem outra fonte jogo a jogo, a classificação fica com os números publicados
- tabela da Wikipédia x jogos — Puhkekodu Tallinn tabela [10, 6, 1, 3, 18, 17, 13] jogos [10, 6, 1, 3, 18, 16, 13]
- tabela da Wikipédia x jogos — Narva THK tabela [10, 3, 1, 6, 14, 21, 7] jogos [10, 3, 1, 6, 13, 21, 7]
- tabela da RSSSF x jogos — Puhkekodu Tallinn tabela [10, 6, 1, 3, 18, 17, 13] jogos [10, 6, 1, 3, 18, 16, 13]
- tabela da RSSSF x jogos — Narva THK tabela [10, 3, 1, 6, 14, 21, 7] jogos [10, 3, 1, 6, 13, 21, 7]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1933

- tabela da RSSSF x jogos — Estonia Tallinn tabela [10, 7, 1, 3, 35, 10, 15] jogos [10, 7, 1, 2, 35, 10, 15] (a tabela da Wikipédia fecha com os jogos)

### 1934

- sem ocorrências

### 1935

- tabela da Wikipédia x jogos — Puhkekodu Tallinn tabela [7, 4, 1, 2, 11, 14, 9] jogos [7, 3, 2, 2, 11, 14, 8] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Võitleja Narva tabela [7, 2, 0, 5, 10, 15, 4] jogos [7, 2, 1, 4, 10, 15, 5] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Puhkekodu Tallinn', 'Tallinna JK'])
- ordem da tabela da RSSSF: a Wikipédia dá ao Puhkekodu 4 vitórias e 1 empate (9 pontos, 2º) e ao Võitleja 0 empate; a RSSSF e os jogos da matriz dão 3 e 2 (8 pontos) e 1 empate: o Puhkekodu fica em 4º, atrás do TJK e do Sport (8 pontos, pelo saldo), como na RSSSF

### 1936

- sem ocorrências

### 1937/38

- sem ocorrências

### 1938/39

- tabela da RSSSF x jogos — Tallinna JK tabela [14, 7, 3, 4, 36, 26, 17] jogos [14, 7, 3, 4, 43, 26, 17] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — SS Tervis Pärnu tabela [14, 4, 1, 9, 21, 35, 9] jogos [14, 4, 1, 9, 21, 42, 9] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Narva THK tabela [14, 2, 1, 12, 18, 46, 5] jogos [14, 2, 1, 11, 18, 46, 5] (a tabela da Wikipédia fecha com os jogos)

### 1939/40

- tabela da Wikipédia x jogos — Tallinna JK tabela [14, 5, 2, 7, 26, 32, 12] jogos [14, 4, 3, 7, 26, 32, 11] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — ÜENÜTO Tallinn tabela [14, 3, 2, 9, 22, 38, 8] jogos [14, 3, 3, 8, 22, 38, 9] (a tabela da RSSSF fecha com os jogos)

### 1992

- 67 jogos pelas tabelas de resultados da RSSSF (est92.html), cada um uma vez e sem o mando: os grupos regionais (turno único) e os jogos novos dos torneios finais (os entre clubes do mesmo grupo regional foram levados)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos
- Pärnu JK não está na temporada seguinte, mas não caiu: desistiu do campeonato de 1992/93, o que manteve o Viljandi na liga (RSSSF, est92.html: "as Pärnu JK withdrew from the 1992/93 championship, Viljandi JK stayed in Meistriliiga")
- rebaixados (FK Maardu) diferentes da marca da Wikipédia (FK Maardu, Viljandi Tulevik)

### 1992/93

- RSSSF (tabela de resultados): 132 de 132 jogos da matriz com o par da RSSSF
- Vigri Tallinn não está na temporada seguinte, mas não caiu: comprado em 1993 por Sergei Belov para formar o FC Tevalte, que jogou 1993/94 (Wikipédia, artigo FC Lantana Tallinn: "In 1993 Sergei Belov purchased KSK Vigri to establish FC Tevalte"; o Tevalte tem o link do FC Lantana Tallinn)
- Kohtla-Järve Keemik não está na temporada seguinte, mas não caiu: desistiu do campeonato de 1993/94, o que manteve o Kalev Sillamäe na liga (RSSSF, est93.html: "As Keemik Kohtla-Järve withdrew from 1993/94 championship, Kalev Sillamäe stayed in Meistriliiga"; Wikipédia: "Keemik were disbanded after the season")
- rebaixados (Viljandi Tulevik) diferentes da marca da Wikipédia (Sillamäe Kalev, Viljandi Tulevik)

### 1993/94

- o Tevalte (FC Lantana Tallinn) fica fora da tabela oficial (desclassificado), mas os 22 jogos dele contam para os adversários: por isso 132 jogos para os 11 clubes da tabela
- Flora (Tallinn) 5-2 Norma Tallinn (1994-06-30): jogo extra pelo título: Flora e Norma terminaram empatados em 36 pontos (RSSSF, est94.html: "Championship Final FC Flora - FC Norma 5-2"; Wikipédia: "Champion was decided in a play-off match")
- RSSSF (tabela de resultados): 132 de 132 jogos da matriz com o par da RSSSF
- 132 jogos para 11 clubes (esperados 121)
- TVMK não está na temporada seguinte, mas não caiu: a licença do Nikol passou ao novo Lantana-Marlekor de 1994/95 (Wikipédia, artigo FC Lantana Tallinn: "he went on to establish a new club using FC Nikol license"); o TVMK voltou em 1995/96, como Tevalte-Marlekor, com a vaga devolvida ao Tevalte
- artilheiro por dois clubes na temporada (Trans/FC Tevalte): fica o primeiro, Trans

### 1994/95

- a RSSSF dá dois rebaixados, o Norma e o DAG ("Relegated: FC Norma Tallinn, DAG Tartu"); a Wikipédia marca só o Norma
- RSSSF (tabela de resultados): 86 de 86 jogos da matriz com o par da RSSSF
- tabela da RSSSF x jogos — Lantana Tallinn tabela [14, 10, 3, 1, 44, 7, 31] jogos [14, 10, 3, 1, 44, 7, 33] (a tabela da Wikipédia fecha com os jogos)
- rebaixados (Norma Tallinn, Tartu DAG) diferentes da marca da Wikipédia (Norma Tallinn)
- artilheiro por dois clubes na temporada (Lantana/Marlekor): fica o primeiro, Lantana

### 1995/96

- placar diferente na RSSSF — Pärnu Tervis x TVMK (rodada None): matriz 0-3, RSSSF 3-0 (fica a matriz, que fecha melhor com as tabelas)
- Narva Trans x Tallinna Sadam (rodada None): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- TVMK x Lantana Tallinn (rodada None): fica 0-3 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- RSSSF (tabela de resultados): 86 de 86 jogos da matriz com o par da RSSSF
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Narva Trans', 'Flora (Tallinn)'])

### 1996/97

- placar diferente na RSSSF — Narva Trans x Lantana Tallinn (rodada None): matriz 1-2, RSSSF 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Narva Trans x Tallinna Sadam (rodada None): matriz 1-0, RSSSF 1-2 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF (tabela de resultados): 86 de 86 jogos da matriz com o par da RSSSF
- Pärnu Tervis não está na temporada seguinte, mas não caiu: o Lelle SK (o antigo Tervis Pärnu) mudou-se para Viljandi e passou a ser o Tulevik Viljandi (RSSSF, est97.html: "Lelle SK moved to Viljandi and are now Tulevik Viljandi")
- Vall Tallinn não está na temporada seguinte, mas não caiu: vendeu a vaga na Meistriliiga ao FC Lelle (RSSSF, est97.html: "Vall Tallinn had financial problems, sold its Master League place to FC Lelle (2nd level), who were then renamed Lelle SK")

### 1997/98

- D-228: 25 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 83 de 86 jogos da matriz com a rodada (50 com a data); 3 jogos da RSSSF sem par na matriz (ex.: Lelle 2-1 Jõhvi, rodada 6)
- tabela da Wikipédia x jogos — Lantana Tallinn tabela [10, 4, 3, 3, 13, 9, 25] jogos [10, 4, 3, 3, 17, 17, 25] (a tabela da RSSSF fecha com os jogos)

### 1998

- a Wikipédia marca o Lelle como rebaixado, mas ele ficou na liga com a fusão do Tallinna Sadam e do Levadia Maardu (RSSSF, est99.html: "Thanks to this, Lelle SK kept its place in the Meistriiliga for 1999")
- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (52 com a data)
- Tallinna Sadam não está na temporada seguinte, mas não caiu: fundiu-se com o Levadia Maardu antes de 1999 (RSSSF, est99.html: "Before the 1999 season, Tallina Sadam and FC Levadia Maardu merged")
- rebaixados (—) diferentes da marca da Wikipédia (Lelle)

### 1999

- 112 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Levadia Tallinn x Eesti Põlevkivi Jõhvi (1999-10-27): fica 3-0 (W.O.: o Eesti Põlevkivi não apareceu (nota da matriz da Wikipédia: "The victory was awarded to Levadia, as the Eesti Põlevkivi Jõhvi did not show up"))
- Levadia Tallinn x TVMK (1999-06-30): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-1
- Levadia Tallinn x Eesti Põlevkivi Jõhvi (1999-10-27): W.O., fica 3-0 sem os gols nas tabelas
- Lantana Tallinn não está na temporada seguinte, mas não caiu: dissolvido antes de 2000 (RSSSF, est00.html: "Before the 2000 season, FC Lantana Tallinn dissolved and were replaced by FC Lootus")
- Lelle não está na temporada seguinte, mas não caiu: ganhou a barragem, mas o Flora o trocou pelo FC Valga no seu sistema de clubes (RSSSF, est99.html: "As FC Flora decided to replace Lelle SK by FC Valga in their system, FC Valga will replace Lelle SK in Meistriiliga 2000")

### 2000

- 112 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Narva Trans x Viljandi Tulevik: placar corrigido para 2-0 (o ogol dá Narva Trans 3-0 Viljandi Tulevik (12ª rodada); a RSSSF (est00.html) dá 2-0, que fecha com as tabelas da Wikipédia e da RSSSF)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — TVMK x Narva Trans: ogol 1-1, 1-2; Wikipédia 1-2, 0-2
- placar diferente na matriz da Wikipédia — Narva Trans x TVMK: ogol 0-2, 0-3; Wikipédia 0-3, 0-3
- placar diferente na matriz da Wikipédia — Narva Trans x Viljandi Tulevik: ogol 2-0, 4-1; Wikipédia 3-0, 4-1

### 2001

- 112 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Levadia II x Levadia II (2001-04-16): fica Levadia Tallinn no lugar do Levadia II (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est01.html, 3ª rodada) dá Levadia Tallinn 1-4 Levadia Maardu)
- Levadia Tallinn x Levadia Tallinn (2001-07-07): fica Levadia II no lugar do Levadia Tallinn (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est01.html, 12ª rodada) dá Levadia Maardu 6-2 Levadia Tallinn)
- Levadia II x Levadia II (2001-08-11): fica Levadia Tallinn no lugar do Levadia II (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est01.html, 17ª rodada) dá Levadia Tallinn 2-0 Levadia Maardu)
- Levadia Tallinn x Levadia Tallinn (2001-10-21): fica Levadia II no lugar do Levadia Tallinn (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est01.html, 26ª rodada) dá Levadia Maardu 6-2 Levadia Tallinn)
- tabela da RSSSF x jogos — Levadia Tallinn tabela [28, 15, 7, 5, 72, 35, 55] jogos [28, 16, 7, 5, 72, 35, 55] (a tabela da Wikipédia fecha com os jogos)

### 2002

- 112 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Levadia Tallinn x Levadia Tallinn (2002-04-27): fica Levadia II no lugar do Levadia Tallinn (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est02.html, 5ª rodada) dá Levadia Maardu 6-2 Levadia Tallinn)
- Levadia II x Levadia II (2002-06-09): fica Levadia Tallinn no lugar do Levadia II (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est02.html, 10ª rodada) dá Levadia Tallinn 0-3 Levadia Maardu)
- Levadia Tallinn x Levadia Tallinn (2002-08-05): fica Levadia II no lugar do Levadia Tallinn (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est02.html, 17ª rodada) dá Levadia Maardu 2-0 Levadia Tallinn)
- Levadia II x Levadia II (2002-10-20): fica Levadia Tallinn no lugar do Levadia II (o ogol põe o mesmo Levadia dos dois lados do clássico; a RSSSF (est02.html, 26ª rodada) dá Levadia Tallinn 0-5 Levadia Maardu)

### 2003

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — TVMK x Levadia Tallinn: ogol 2-0, 3-0; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — Levadia Tallinn x TVMK: ogol 1-1, 1-4; Wikipédia 0-3, 1-4
- placar diferente na matriz da Wikipédia — Narva Trans x Levadia Tallinn: ogol 1-0, 1-5; Wikipédia 1-0, 5-1
- placar diferente na matriz da Wikipédia — Narva Trans x Levadia II: ogol 1-2, 3-1; Wikipédia 2-1, 1-2
- placar diferente na matriz da Wikipédia — Levadia II x Narva Trans: ogol 0-1, 1-2; Wikipédia 0-1, 1-3
- RSSSF — TVMK x Levadia Tallinn: ogol 3-0, 2-0, RSSSF 1-1
- RSSSF — Levadia Tallinn x TVMK: ogol 1-1, 1-4, RSSSF 0-3
- Levadia II não está na temporada seguinte, mas não caiu: vendeu a licença da Meistriliiga ao JK Merkuur Tartu (RSSSF, est04.html: "FC Levadia Tallinn sold their license to JK Merkuur Tartu")

### 2004

- sem ocorrências

### 2005

- o Kuressaare (9º) perdeu a barragem com o Ajax Lasnamäe, da Esiliiga (RSSSF, est05.html: "Ajax promoted, Kuressaare relegated"): rebaixado, como na regra; a Wikipédia marca só o Dünamo
- Viljandi Tulevik x Tartu Merkuur (2005-10-30): fica 5-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 5-1, que fecha pior com as tabelas
- Narva Trans x Viljandi Tulevik (2005-08-28): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-0
- placar diferente na matriz da Wikipédia — TVMK x Flora (Tallinn): ogol 4-2, 4-2; Wikipédia 3-2, 4-2
- placar diferente na matriz da Wikipédia — Tartu Tammeka x Kuressaare: ogol 2-2, 3-1; Wikipédia 2-2, 3-0
- Valga não está na temporada seguinte, mas não caiu: passou a se chamar FC Warrior Valga (RSSSF, est06.html: "FC Valga were renamed FC Warrior Valga"); a Wikipédia tem artigos diferentes para os dois (identidade 1)
- rebaixados (Kuressaare, Tallinna Dünamo) diferentes da marca da Wikipédia (Tallinna Dünamo)

### 2006

- Flora (Tallinn) x Viljandi Tulevik (2006-03-29): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- Levadia Tallinn x Viljandi Tulevik (2006-04-09): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Levadia Tallinn x Tartu Merkuur: ogol 2-0, 2-1; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — TVMK x Ajax Lasnamäe: ogol 1-0, 8-0; Wikipédia 8-1, 1-0
- placar diferente na matriz da Wikipédia — Tartu Merkuur x Pärnu Vaprus: ogol 0-3, 4-3; Wikipédia 0-3, 4-2
- Tartu Merkuur não está na temporada seguinte, mas não caiu: fundiu-se com o Tammeka, que ficou com a vaga como Maag Tammeka (RSSSF, est06.html: "following merger of Maag and Tammeka"; Wikipédia, artigo Tartu JK Merkuur)

### 2007

- tabela da Wikipédia x jogos — Tallinna Kalev tabela [36, 13, 4, 19, 44, 74, 43] jogos [36, 13, 4, 19, 44, 77, 43] (a tabela da RSSSF fecha com os jogos)

### 2008

- o TVMK terminou em 3º em campo, mas a federação o pôs em 10º por falta de licença (nota da tabela da Wikipédia; a RSSSF dá o mesmo 10º lugar): por isso nenhum critério reproduz a ordem só pelos números
- 1 jogo do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica sem hora, com a data do ogol, que pode estar um dia antes
- Levadia Tallinn x Flora (Tallinn) (2008-06-14): fica 2-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-1, que fecha pior com as tabelas
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 7 posições (ex.: ['Narva Trans', 'Nõmme Kalju'])
- TVMK não está na temporada seguinte, mas não caiu: ficou sem licença para 2009 por problemas financeiros e foi posto em 10º na tabela oficial, embora tenha terminado em 3º em campo (Wikipédia: "the Estonian Football Association decided not to grant TVMK a license ... the club itself was dropped to 10th place"; RSSSF, est08.html: 10º, "Relegated"); o rebaixamento à força não é queda em campo (D-18)
- rebaixados (Pärnu Vaprus) diferentes da marca da Wikipédia (Pärnu Vaprus, TVMK)

### 2009

- Kuressaare x Nõmme Kalju (2009-07-14): derrota para os dois (o Kalju escalou estrangeiros de fora da UE demais (RSSSF, est09.html, 19ª rodada: "awarded 0-0 loss to both; originally 2-3, Kalju fielded too many non-EU ..."; "2 more losses than wins due to award of one match against both clubs"))
- placar diferente na matriz da Wikipédia — Kuressaare x Nõmme Kalju: ogol 1-2; Wikipédia 1-2, 0-0
- RSSSF — Kuressaare x Nõmme Kalju: ogol 1-2, RSSSF 0-0

### 2010

- Sillamäe Kalev x Kuressaare (2010-05-29): fica 0-3 (W.O. dado ao Kuressaare, sem gols nas tabelas: o Sillamäe escalou um jogador irregular, 6-0 em campo (RSSSF, est2010.html: "awarded 0-0 win to Kuressaare; originally 6-0"; nota da matriz da Wikipédia); "WO" no ogol)
- Narva Trans x Paide Linnameeskond (2010-10-23): fica 3-0 (W.O. dado ao Trans, sem gols nas tabelas: o Paide escalou um jogador irregular, 0-0 em campo (RSSSF, est2010.html: "awarded 0-0 win to Trans"; nota da matriz da Wikipédia))
- Sillamäe Kalev x Kuressaare (2010-05-29): W.O., fica 0-3 sem os gols nas tabelas
- Narva Trans x Paide Linnameeskond (2010-10-23): W.O., fica 3-0 sem os gols nas tabelas
- placar diferente na matriz da Wikipédia — Sillamäe Kalev x Kuressaare: ogol 0-3, 2-0; Wikipédia 0-0, 2-0
- placar diferente na matriz da Wikipédia — Narva Trans x Paide Linnameeskond: ogol 3-0, 4-1; Wikipédia 4-1, 0-0
- Viljandi Tulevik não está na temporada seguinte, mas não caiu: passou a se chamar FC Viljandi (RSSSF, est2011.html: "JK Tulevik Viljandi were renamed FC Viljandi"); a Wikipédia tem artigos diferentes para os dois (identidade 1)

### 2011

- Kuressaare x Levadia Tallinn (2011-07-09): fica 3-0 (W.O. dado ao Kuressaare: o Levadia escalou um jogador suspenso, 0-2 em campo (nota da matriz da Wikipédia: "The original score was 0–2, but was awarded 0–X to Kuressaare as Levadia used a suspended player"); "DA" no ogol)
- Kuressaare x Levadia Tallinn (2011-07-09): W.O., fica 3-0 sem os gols nas tabelas
- placar diferente na matriz da Wikipédia — Kuressaare x Levadia Tallinn: ogol 1-5, 3-0; Wikipédia 1-5, 0-0

### 2012

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Sillamäe Kalev x Narva Trans: ogol 0-1, 0-3; Wikipédia 2-0, 0-3
- placar diferente na matriz da Wikipédia — Narva Trans x Kuressaare: ogol 1-2, 2-0; Wikipédia 1-3, 2-0
- placar diferente na matriz da Wikipédia — Narva Trans x Sillamäe Kalev: ogol 0-1, 0-2; Wikipédia 1-0, 0-1
- Viljandi não está na temporada seguinte, mas não caiu: desistiu de 2013, o que manteve o Tammeka na liga (RSSSF, est2012.html: "FC Viljandi later withdrew for 2013 ... because of this, Tartu JK Tammeka remained in Meistriliiga")
- rebaixados (—) diferentes da marca da Wikipédia (Tartu Tammeka)
- artilheiro por dois clubes na temporada (Sillamäe Kalev/Trans): fica o primeiro, Sillamäe Kalev

### 2013

- Tartu Tammeka x Narva Trans (2013-06-04): fica Narva Trans 1-2 Tartu Tammeka (mando da matriz da Wikipédia); o ogol dá Tartu Tammeka 2-1 Narva Trans
- Narva Trans x Tartu Tammeka (2013-09-21): fica Tartu Tammeka 1-2 Narva Trans (mando da matriz da Wikipédia); o ogol dá Narva Trans 2-1 Tartu Tammeka
- Narva Trans x Flora (Tallinn) (2013-08-20): fica 1-4 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-4, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — FCI Tallinn x Sillamäe Kalev: ogol 0-1, 1-0; Wikipédia 1-0

### 2014

- Narva Trans 3-0 Tallinna Kalev (2014-09-16): fica Tallinna Kalev 0-3 Narva Trans (o ogol dá Narva Trans 3-0 Tallinna Kalev (29ª rodada, 16/09/2014); a RSSSF (est2014.html) e a matriz da Wikipédia dão Tallinna Kalev 0-3 Narva Trans)
- Nõmme Kalju x FCI Tallinn (2014-03-01): fica 0-3 (W.O. dado ao Infonet, sem gols nas tabelas: o Kalju escalou um jogador suspenso, 1-0 em campo (RSSSF, est2014.html: "awarded 0-0 win to Infonet; originally 1-0"; nota da matriz da Wikipédia); o ogol dá 0-0)
- Nõmme Kalju x FCI Tallinn (2014-03-01): W.O., fica 0-3 sem os gols nas tabelas
- placar diferente na matriz da Wikipédia — Narva Trans x Flora (Tallinn): ogol 0-1, 2-5; Wikipédia 0-1, 0-1
- placar diferente na matriz da Wikipédia — Nõmme Kalju x FCI Tallinn: ogol 0-3, 1-1; Wikipédia 1-1

### 2015

- placar diferente na matriz da Wikipédia — Tartu Tammeka x Nõmme Kalju: ogol 0-3, 1-2; Wikipédia 1-2, 0-2

### 2016

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Levadia Tallinn x Rakvere Tarvas: ogol 4-0; Wikipédia 2-0, 4-0
- placar diferente na matriz da Wikipédia — Pärnu Linnameeskond x Rakvere Tarvas: ogol 1-1, 2-1, 3-0; Wikipédia 3-0, 2-1
- placar diferente na matriz da Wikipédia — Tartu Tammeka x Flora (Tallinn): ogol 0-4, 3-2; Wikipédia 0-4, 3-1
- placar diferente na matriz da Wikipédia — Rakvere Tarvas x Levadia Tallinn: ogol 0-1, 0-2, 0-4; Wikipédia 0-4, 0-1
- placar diferente na matriz da Wikipédia — Rakvere Tarvas x Pärnu Linnameeskond: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Narva Trans x Flora (Tallinn): ogol 0-2, 1-2; Wikipédia 1-2
- RSSSF — Levadia Tallinn x Rakvere Tarvas: ogol 4-0, RSSSF 2-0
- RSSSF — Rakvere Tarvas x Pärnu Linnameeskond: ogol 1-2, RSSSF 1-1
- Pärnu Linnameeskond não está na temporada seguinte, mas não caiu: dividido nos clubes que o formaram, com o Vaprus herdando a vaga (RSSSF, est2017.html: "Pärnu linnameeskond ... split into its original parts, with Pärnu JK Vaprus inheriting the top level place")

### 2017

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Viljandi Tulevik', 'Pärnu Vaprus'])
- FCI Tallinn não está na temporada seguinte, mas não caiu: fundiu-se com o Levadia, formando o FCI Levadia (RSSSF, est2017.html: "the merger of Levadia and Infonet into FCI Levadia")
- Sillamäe Kalev não está na temporada seguinte, mas não caiu: excluído por problemas financeiros (RSSSF, est2017.html: "the exclusion of Kalev Sillamäe for financial reasons"); a exclusão não é queda em campo (D-18)
- rebaixados (—) diferentes da marca da Wikipédia (Sillamäe Kalev)

### 2018

- Tallinna Kalev x Nõmme Kalju: data corrigida para 2018-09-23 (o ogol dá 19/09/2018, o dia de outro jogo do clube; a RSSSF (est2018.html, 29ª rodada) dá Kalev 0-2 Kalju em 23/09/2018)
- placar diferente na matriz da Wikipédia — Flora (Tallinn) x Nõmme Kalju: ogol 2-2, 3-3; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Levadia Tallinn x Tallinna Kalev: ogol 3-0, 3-2; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Levadia Tallinn x Viljandi Tulevik: ogol 2-1, 5-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Narva Trans x Kuressaare: ogol 2-1, 3-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Tallinna Kalev x Flora (Tallinn): ogol 1-3, 2-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Tallinna Kalev x Viljandi Tulevik: ogol 0-2, 1-2; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Pärnu Vaprus x Nõmme Kalju: ogol 0-5, 0-6; Wikipédia 0-5
- placar diferente na matriz da Wikipédia — Pärnu Vaprus x Paide Linnameeskond: ogol 0-3, 1-1; Wikipédia 0-3

### 2019

- sem ocorrências

### 2020

- jogo do ogol fora do pacote: Flora x Levadia (12/12/2020, play-off do título): não houve, cancelado pela covid nos dois clubes (RSSSF, est2020.html: "n/p ... cancelled due to positive Covid-19 cases in both clubs"; "remaining match not played"); "DA" no ogol
- placar diferente na matriz da Wikipédia — Narva Trans x Tallinna Kalev: ogol 1-0, 1-1; Wikipédia 0-0, 1-1
- tabela total da Wikipédia (todas as fases) x jogos: fecha

### 2021

- Viljandi Tulevik x FCI Levadia (2021-10-16): fica 3-2 (o ogol dá "ANU" sem placar; a RSSSF (est2021.html, 27ª rodada, 16/10) e a matriz da Wikipédia dão Viljandi Tulevik 3-2 Levadia, jogado)
- Kuressaare x Nõmme Kalju: data corrigida para 2021-05-30 (o ogol dá 20/11/2021, o dia de outro jogo do clube; a RSSSF (est2021.html, 16ª rodada) dá Kuressaare 0-2 Kalju em 30/05/2021)
- Levadia Tallinn x Tartu Tammeka: data corrigida para 2021-08-13 (o ogol dá 05/12/2021, o dia de outro jogo do clube; a RSSSF (est2021.html, 20ª rodada) dá Levadia 4-0 Tammeka em 13/08/2021)
- Pärnu Vaprus x Viljandi Tulevik (2021-06-21): fica 3-0 (W.O. dado ao Vaprus, sem gols nas tabelas (RSSSF, est2021.html: "awarded 0-0 win to Vaprus; originally 0-1, Tulevik fielded unregistered player"); no ogol, "IJ" sem placar)
- Pärnu Vaprus x Viljandi Tulevik (2021-06-21): W.O., fica 3-0 sem os gols nas tabelas
- tabela total da Wikipédia (todas as fases) x jogos: fecha
- Viljandi Tulevik não está na temporada seguinte, mas não caiu: desistiu por problemas financeiros depois da temporada, o que manteve o Vaprus na liga (RSSSF, est2021.html: "after the season, Viljandi Tulevik voluntary withdrew because of financial reasons; because of this Pärnu Vaprus remained at the top level")

### 2022

- Narva Trans x Flora (Tallinn) (2022-09-17): fica 0-4 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-3, que fecha pior com as tabelas
- Tartu Tammeka x Tallinna Legion (2022-08-27): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-4, que fecha pior com as tabelas
- Tallinna Legion não está na temporada seguinte, mas não caiu: 9º, ganhou a barragem (Elva 0-3 Legion), mas desistiu antes de 2023, o que manteve o Vaprus na liga (RSSSF, est2022.html: "as Legion withdrew before the 2023 season, Vaprus were reprieved from relegation")
- rebaixados (—) diferentes da marca da Wikipédia (Tallinna Legion)

### 2023

- Paide Linnameeskond x Narva Trans: data corrigida para 2023-11-04 (o ogol repete aqui o jogo da 1ª rodada (o mesmo par, placar e data); a RSSSF (est2023.html) dá na 35ª rodada Narva Trans 1-3 Paide em 04/11/2023)
- Paide Linnameeskond 2-1 Narva Trans (2023-11-04): fica Narva Trans 1-3 Paide Linnameeskond (o ogol repete aqui o jogo da 1ª rodada (o mesmo par, placar e data); a RSSSF (est2023.html) dá na 35ª rodada Narva Trans 1-3 Paide)

### 2024

- sem ocorrências

### 2025

- o ogol dá dois jogos do Flora e do Paide em 21/06/2025, às 13:00 (o Flora 1-2 Paide da 16ª rodada e o Paide 2-1 Flora da 20ª); os dois placares fecham com as tabelas e com a matriz da Wikipédia, mas a data de um deles está errada; a RSSSF de 2025 não tem as rodadas: sem fonte para saber qual (ficam as do ogol)

### 2026

- Pärnu Vaprus x Levadia Tallinn: data corrigida para 2026-04-08 (o ogol repete aqui o jogo da 13ª rodada (o mesmo par, placar e data); a RSSSF (est2026.html) dá na 5ª rodada Levadia 2-1 Vaprus em 08/04/2026)
- Pärnu Vaprus 1-6 Levadia Tallinn (2026-04-08): fica Levadia Tallinn 2-1 Pärnu Vaprus (o ogol repete aqui o jogo da 13ª rodada (o mesmo par, placar e data); a RSSSF (est2026.html) dá na 5ª rodada Levadia 2-1 Vaprus)
- Tartu Tammeka x Flora (Tallinn): data corrigida para 2026-09-02 (o ogol repete aqui o jogo da 13ª rodada (o mesmo par, placar e data); a RSSSF (est2026.html) dá na 22ª rodada Flora 3-2 Tammeka em 02/09/2026)
- Tartu Tammeka 3-1 Flora (Tallinn) (2026-09-02): fica Flora (Tallinn) 3-2 Tartu Tammeka (o ogol repete aqui o jogo da 13ª rodada (o mesmo par, placar e data); a RSSSF (est2026.html) dá na 22ª rodada Flora 3-2 Tammeka)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_est.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/est-1/wikipedia/_redirecionamentos.json`): o TVMV, o Nikol, o Tevalte-Marlekor e o Marlekor com o FC TVMK; o Tevalte (1993/94) e o Lantana-Marlekor com o FC Lantana; o Levadia Maardu (1999 a 2003) com o FCI Levadia Tallinn; o Maag Tartu com o Tartu JK Merkuur; o Levadia Pärnu com o Pärnu Linnameeskond; o Infonet com o FCI Tallinn.
- Mapa à mão (escopo aprovado): de 2001 a 2003 o "FC Levadia Tallinn" (o antigo FC Maardu) é o FCI Levadia U21 ("Levadia II"), como os links da Wikipédia; o ogol usa um código só para os dois Levadia (`OGOL_TEMPORADA`). O Lelle SK de 1996/97 é o Pärnu JK Tervis (o Tervis renomeado) e o de 1997/98 a 1999 é o antigo FC Lelle ("Lelle"), pelas notas da RSSSF. O "Tartu FC Merkuur" (fundado em 2013) que a Wikipédia liga em algumas temporadas é o Tartu JK Merkuur.
- Entreguerras: os clubes são outros, mesmo com o nome igual ao de um clube de depois de 1945 (o ESS Kalev, o SS Tervis Pärnu, o SS Kalju Nõmme e o SS Kalev Pärnu ficam com o nome da época: `por_temporada`). Os jogos de 1921 a 1928 levam o clube pelo artigo da Wikipédia em estoniano (`LINKS`).
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1929 a 1997/98:** a matriz da Wikipédia e a RSSSF não as têm (só a final de 1928 e o mata-mata, pela Wikipédia em estoniano, e o desempate de 1993/94); em 1997/98, as rodadas da RSSSF dão a data de parte dos jogos (as rodadas com só o intervalo de dias ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação: D-228).
- **Mando de 1992:** a RSSSF dá só a tabela de resultados (cada jogo dos dois lados); o mandante do pacote é o da linha de cima.
- **Autores dos gols:** a RSSSF não os tem de 1992 a 1996/97 nem de 2008 a 2021 e de 2023 a 2025; nos outros anos, ficam só os jogos em que a conta fecha com o placar. Sem a ESPN, sem cartões.
