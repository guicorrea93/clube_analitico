# Campeonato Lituano (`ltu-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/ltu-1/pacote/` e do importador `coleta/ltu-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/ltu-1.md`.

## 1. O que temos

- **Edições:** 56, de 1922 a 2026.
- **Jogos:** 5719; **gols:** 15700; **gols com autor:** 1834 (12%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 120; **artilheiros:** 36 temporadas com artilheiro (38 linhas, com empates).
- **Classificação final:** 56 temporadas; **rodada a rodada:** 30 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1263 linhas, de 112 tabelas.
- **Observação da competição:** Os títulos da Lituânia independente: o campeonato de 1922 a 1938/39 e o de desde 1990 (A Lyga; Toplyga desde 2026). Fora a guerra e a liga da RSS da Lituânia (1939/40-1989).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-lituana"): base dos jogos desde 2005, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (as edições de 1990 a 2004 vêm vazias; 2007 sem a rodada, que fica a da RSSSF); calendários em `data/cache/ogol-ltu-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1991 a 2004, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); antes da guerra, as tabelas (cópia da RSSSF), conferidas com a RSSSF; Wikipédia (lt): o mata-mata de 1990 ("1990 m. Lietuvos futbolo lyga");
- RSSSF: as tabelas finais e os placares das finais de 1922 a 1938/39 (tablesl/litohist.html), a página de cada temporada (lito90.html a lito99b.html, lito00.html a lito09.html, lito2010.html a lito2026.html: as tabelas; os jogos rodada a rodada de 1991, 1991/92, 1995/96, 1996/97 e de 1997/98 a 2026, menos 2011, 2012 e 2025, com a rodada e a data dos jogos da matriz e o voto na conferência do ogol; o mata-mata de 1991 e o jogo extra de 1994/95; os autores dos gols, debaixo de cada jogo, em 2004, 2006, no começo de 2007, em 2022 e em 2026, só no jogo do mesmo par e do mesmo placar, quando a conta fecha: `coleta/lva-1/rsssf_autores.py`), a lista de campeões (litochamp.html) e a de artilheiros (litotops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); com a RSSSF como 3ª fonte, as correções ficam listadas. Rebaixado = clube que não está na temporada seguinte, depois de buscar o motivo (fusão, desistência, licença negada e exclusão não são queda em campo: D-18). Clube excluído com os resultados anulados: os jogos ficam sem placar (n/p) e ele fica no fim, sem números. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96. Nas edições com grupos regionais, mata-mata ou jogo extra, os números da classificação são os da liga ou dos grupos (o mata-mata e os desempates ficam fora, como as finais da lva-1), e a ordem é a do título: o campeão, o vice e os eliminados em cada fase.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 35 tabelas, confronto direto em 10, número de vitórias em 0; antes da guerra e em 1990, a ordem publicada).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 113 tabelas fecham com os jogos e 10 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1932.
- Temporadas com alguma tabela divergente: 1992/93, 1993/94, 1994/95, 1996/97, 2001, 1927, 1928, 1932.
- Temporadas com número de jogos diferente do turno e returno completo: 1998/99 (150 de 144), 2010 (151 de 135), 2026 (161 de 144).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 12 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 18 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1535 | 45% | 1% | 67% | 0% | 0% | 1% | 0% | 1% | 0.0 |
| 2000s | 1492 | 100% | 19% | 100% | 0% | 0% | 0% | 0% | 23% | 0.0 |
| 2010s | 1541 | 99% | 94% | 96% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1121 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 30% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991: 15 clubes
- 1991/92 a 1992/93: 14 clubes
- 1993/94 a 1994/95: 12 clubes
- 1995/96: 16 clubes
- 1996/97: 8 clubes
- 1997/98: 16 clubes
- 1998/99: 14 clubes
- 1999 a 2001: 10 clubes
- 2002: 9 clubes
- 2003 a 2004: 8 clubes
- 2005 a 2007: 10 clubes
- 2008 a 2009: 8 clubes
- 2010: 11 clubes
- 2011: 12 clubes
- 2012: 10 clubes
- 2013: 9 clubes
- 2014 a 2015: 10 clubes
- 2016 a 2019: 8 clubes
- 2020: 6 clubes
- 2021 a 2026: 10 clubes
- 1922: 6 clubes
- 1923: 4 clubes
- 1924: 10 clubes
- 1925: 13 clubes
- 1926: 17 clubes
- 1927: 16 clubes
- 1928: 20 clubes
- 1929: 11 clubes
- 1930: 19 clubes
- 1931: 7 clubes
- 1932: 8 clubes
- 1933 a 1934: 7 clubes
- 1935: 25 clubes
- 1936: 8 clubes
- 1937: 9 clubes
- 1937/38: 10 clubes
- 1938/39: 8 clubes
- 1990: 20 clubes

**Pontos por vitória:**

- 1991 a 1994/95: 2
- 1995/96 a 2026: 3
- 1922 a 1990: 2

**Nome oficial:**

- 1991 a 2025: A Lyga
- 2026: Toplyga
- 1922 a 1938/39: LFF Lyga
- 1990: Aukščiausioji lyga e mata-mata

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1991: Liga (liga, pontos_corridos); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1992/93: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1994/95: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1995/96: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2017: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2018: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2019: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1924: Fase regional (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1925: Fase regional (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1926: Fase regional (grupos, pontos_corridos); Final regional (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927: Fase regional (grupos, pontos_corridos); Final regional (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928: Fase regional (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1929: Fase regional (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1930: Fase regional (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1932: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1934: Liga (liga, pontos_corridos); Desempate (mata_mata, ida_volta)
- 1935: Fase regional (grupos, pontos_corridos); Final regional (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1937/38: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1990: Primeira fase (liga, pontos_corridos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 29 temporadas
- pontos (a ordem da tabela publicada): 19 temporadas
- jogo único: 16 temporadas
- pontos, confronto direto, saldo de gols: 10 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 6 temporadas
- jogo único; empate, jogo extra: 3 temporadas
- dois jogos (o 2º desempata): 2 temporadas
- soma dos placares; empate, prorrogação: 2 temporadas
- jogo único; empate, prorrogação e pênaltis: 2 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1995/96: os pontos oficiais são os do grupo da primavera mais os de bônus levados do outono para a primavera (Inkaras Kaunas 19; Kareda Kaunas 17; Žalgiris 20; FBK Kaunas 14; Panerys Vilnius 12; Atlantas 16; Ekranas 10; Žalgiris-2 Vilnius 9; Banga Gargždai 6; Lokomotyvas Vilnius 6; Tauras Tauragė 5; FK Ukmergė 5; Mastis Telšiai 5; Alsa Vilnius 2; Sirijus Klaipėda 8); os números da classificação somam o outono e a primavera, e a diferença para os pontos oficiais fica em ajuste_pontos
- 2010: punições: Atletas Kaunas -6 pontos
- 2011: punições: FBK Kaunas -6 pontos
- 2021: punições: Dainava -3 pontos
- 1927: na zona do interior de Klaipėda, a RSSSF dá em 3º o Natkiškių Sportverein e a Wikipédia (que a cita) o SV Juknaičiai, com os mesmos pontos: fica a RSSSF (as tabelas antigas vêm dela)
- 1932: a Wikipédia, que cita a RSSSF, dá ao Sveikata Kybartai 12-3 gols; a RSSSF dá 12-9, e os totais da tabela da RSSSF fecham (113 marcados e 113 sofridos): ficam os números da RSSSF
- 1990: a Liga Báltica de 1990 (o Žalgiris em 1º) fica fora: só os 4 clubes dela no mata-mata

## 6. Campeões, rebaixados e punições

**Títulos:**

- Žalgiris: 11
- FBK Kaunas: 8
- Ekranas: 7
- Kovas Kaunas: 6
- KSS Klaipėda: 6
- LFLS Kaunas: 4
- Sūduva: 3
- Inkaras Kaunas: 2
- Kareda Kaunas: 2
- Kauno Žalgiris: 2
- ROMAR Mažeikiai: 1
- Panevėžys: 1
- MSK Kaunas: 1
- LGSF Kaunas: 1
- Sirijus Klaipėda: 1

**Rebaixamentos:** 61 no total; quem mais caiu: Tauras Tauragė (4), Nevėžis (4), Dainava Alytus (3), Geležinis Vilkas (3), Interas Visaginas (3).

**Punições em pontos:**

- 2010: Atletas Kaunas -6
- 2011: FBK Kaunas -6
- 2021: Dainava -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ltu-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1991 · Vilija Kaunas:** fundiu-se com o Banga Kaunas (o FBK Kaunas) no verão de 1991 (Wikipédia, artigo do FBK Kaunas: "Banga Kaunas was merged with FK Vilija Kaunas in the summer of 1991")
- **1991/92 · Mažeikiai:** jogou 1992/93 com o nome de ROMAR Mažeikiai (RSSSF, lito92.html: "Atmosfera -> Yovaras -> FK -> Romar Mazeikiai"); o ROMAR tem artigo próprio na Wikipédia e fica separado (identidade 1), mas não houve queda
- **1995/96 · Žalgiris-2 Vilnius:** ganhou a barragem pela vaga no grupo A de 1996/97 (RSSSF, lito96.html: "To Group A: Zalgiris 2 Vilnius - Banga Gargzdai 1-1 2-1") e o jogou como Žalgiris-Volmeta (a RSSSF de 1996/97 chama o clube de "Zalgiris 2 Vilnius" nas primeiras rodadas); na Wikipédia, os dois nomes são links vermelhos diferentes (identidade 1)
- **1996/97 · Žalgiris-Volmeta Vilnius:** jogou 1997/98 com o nome de Geležinis Vilkas (RSSSF, lito97.html: "Zalgiris-Volmeta Vilnius renamed Gelezinis Vilkas Vilnius"), que a Wikipédia liga ao artigo FK Geležinis Vilkas (identidade 1): não caiu
- **1997/98 · Geležinis Vilkas:** jogou 1998/99 e passou a se chamar Žalgiris-2 na pausa de inverno (RSSSF, lito99.html: "Gelezinis Vilkas Vilnius -> Zalgiris-2 Vilnius"); a Wikipédia de 1998/99 só tem o Žalgiris-2 (identidade 1): não caiu
- **1998/99 · Žalgiris-2 Vilnius:** rebaixado porque os times-satélite (farm clubs) não podiam mais jogar a 1ª divisão (RSSSF, lito99.html: "Zalgiris-2 Vilnius and Kauno Jegeriai Kaunas are relegated because next season farm clubs are not allowed to play in the 1st division"); a regra não é queda em campo (D-18)
- **1998/99 · Kauno Jėgeriai:** rebaixado porque os times-satélite (farm clubs) não podiam mais jogar a 1ª divisão (RSSSF, lito99.html: "Zalgiris-2 Vilnius and Kauno Jegeriai Kaunas are relegated because next season farm clubs are not allowed to play in the 1st division"); a regra não é queda em campo (D-18)
- **1998/99 · Mastis Telšiai:** desistiu depois de 13 rodadas, e só os jogos do 1º turno contam (RSSSF, lito99.html: "After 13 rounds, Mastis Telsiai withdrew; its first round matches count"); a desistência não é queda em campo (D-18)
- **1998/99 · Lokomotyvas Vilnius:** ganhou a barragem com o Lietava Jonava (RSSSF, lito99.html: 3-0 e 5-1) e jogou 1999 com o nome de Ardena Vilnius (lito99b.html: "After 3rd Round Lokomotyvas Vilnius change name to Ardena Vilnius"), que a Wikipédia liga ao KS Polonia Wilno (identidade 1); a nota da Wikipédia ("later were withdrew from the league and dissolved") contradiz a RSSSF: não caiu em campo
- **2000 · Polonia Wilno:** ganhou a barragem para ficar na 1ª divisão (RSSSF, lito00.html: "Inkaras and Polonija remain at 1st level"), mas foi excluído por ser time-satélite do Žalgiris (lito01.html: "Kareda Kaunas and Polonija Vilnius were not anymore eligible to play as being farm clubs of FBK Kaunas and Zalgiris Vilnius"); não caiu em campo (D-18)
- **2000 · Kareda Kaunas:** foi excluído por ser time-satélite do FBK Kaunas (RSSSF, lito01.html: "Kareda Kaunas and Polonija Vilnius were not anymore eligible to play as being farm clubs of FBK Kaunas and Zalgiris Vilnius"); a exclusão não é queda em campo (D-18)
- **1931 · Freya Klaipėda:** 3º de 7, fora da zona (o 7º, o Tauras, jogou a barragem e caiu: RSSSF, litohist.html, "Promotion: Makabi Kaunas - Tauras Kaunas +:-"): jogou a liga de 1932 como Freya VfR Klaipėda (RSSSF, litohist.html, tabela de 1932), que tem cadastro próprio
- **1994/95 · ROMAR Mažeikiai:** começou 1995/96 e saiu depois de 4 rodadas, com os jogos anulados (RSSSF, lito96.html: "The Lithuanian FA threw ROMAR out of the league"; a Wikipédia de 1994/95: "Defunct after end of season"): não caiu em campo (D-18)
- **1995/96 · ROMAR Mažeikiai:** tirado da liga depois de 4 rodadas, com os jogos anulados (RSSSF, lito96.html): não caiu em campo (D-18)
- **1997/98 · Ranga-Politechnika Kaunas:** 8º; abandonou a 1ª divisão antes de 1998/99 (RSSSF, lito99.html: "Before season: ... Ranga-Politechnika Kaunas retired"); a saída não é queda em campo (D-18)
- **2002 · Inkaras Kaunas:** 5º; desistiu antes de 2003 (RSSSF, lito03.html: "Inkaras Kaunas apparently withdrew"); a saída não é queda em campo (D-18)
- **2007 · FC Vilnius:** 7º; excluído ou desistente pouco antes de 2008 (RSSSF, lito08.html: "FK Vilnius excluded or withdrawn shortly before start season"); a saída não é queda em campo (D-18)
- **2008 · FBK Kaunas:** 2º; saiu da liga em 20/03/2009 e foi rebaixado à 3ª divisão por "conduta antiética" (RSSSF, lito09.html: "FBK Kaunas and Atlantas (Klaipėda) withdrew from the league on Mar 20, 2009"); a saída não é queda em campo (D-18)
- **2008 · Atlantas:** 6º; saiu da liga em 20/03/2009 e foi rebaixado à 3ª divisão por "conduta antiética" (RSSSF, lito09.html: "FBK Kaunas and Atlantas (Klaipėda) withdrew from the league on Mar 20, 2009"); a saída não é queda em campo (D-18)
- **2008 · Žalgiris:** 5º; teve a licença negada e foi rebaixado à 2ª divisão em 06/03/2009 (RSSSF, lito09.html: "Žalgiris (Vilnius) were denied a license and demoted to the second level on Mar 6, 2009"); a saída não é queda em campo (D-18)
- **2011 · Mažeikiai:** não pediu a licença para 2012 (RSSSF, lito2011.html: "FK Mažeikiai and FC Klaipėda did not apply for a license for the 2012 season"); a saída não é queda em campo (D-18)
- **2011 · FC Klaipėda:** não pediu a licença para 2012 (RSSSF, lito2011.html: "FK Mažeikiai and FC Klaipėda did not apply for a license for the 2012 season"); a saída não é queda em campo (D-18)
- **2011 · FBK Kaunas:** só teve a licença para a 2ª divisão, e o clube foi refundado como Kauno FBK, na 4ª (RSSSF, lito2011.html: "FBK Kaunas were only granted a license for the second level"); a saída não é queda em campo (D-18)
- **2012 · REO Vilnius:** desistiu em agosto, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2012.html: "REO Vilnius withdrew in August 2012 and had all remaining matches awarded 0-3 losses against them"); a saída não é queda em campo (D-18)
- **2014 · Ekranas:** 6º; rebaixado à força ("Demoted"), sem a licença para 2015 (RSSSF, lito2014.html: "Demoted"); a saída não é queda em campo (D-18)
- **2015 · Kruoja Pakruojis:** desistiu depois da 24ª rodada, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2015.html: "Kruoja (Pakruojis) withdrew after round 24"); a saída não é queda em campo (D-18)
- **2015 · Klaipėdos Granitas:** desclassificado depois da 34ª rodada, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2015.html: "Klaipėdos Granitas disqualified after round 34"); a saída não é queda em campo (D-18)
- **2017 · Utenis Utena:** desistiu antes de 2018 (RSSSF, lito2017.html: "Kauno Žalgiris were reprieved from relegation after Utenis withdrew for the 2018 season"); a saída não é queda em campo (D-18)
- **2019 · Stumbras:** teve a licença cassada em 28/06/2019, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2019.html: "on Jun 28, Stumbras' license to play in the A Lyga was cancelled"); a saída não é queda em campo (D-18)
- **2019 · Atlantas:** excluído da liga e rebaixado à II Lyga por manipulação de resultados (Wikipédia, temporada de 2019: "FK Atlantas Klaipėda and FK Palanga have been excluded from the A Lyga due to manipulation of the match results"); a exclusão não é queda em campo (D-18)
- **2019 · Palanga:** excluído da liga e rebaixado à II Lyga por manipulação de resultados (Wikipédia, temporada de 2019: "FK Atlantas Klaipėda and FK Palanga have been excluded from the A Lyga due to manipulation of the match results"); a exclusão não é queda em campo (D-18)
- **1998/99 · Panerys Vilnius:** desistiu depois de 6 rodadas, com os jogos anulados (RSSSF, lito99.html): não caiu em campo (D-18)
- **2010 · Vėtra:** desistiu depois da 17ª rodada, com os resultados anulados (RSSSF, lito2010.html): não caiu em campo (D-18)
- **1938/39 · Švyturys Klaipėda:** saiu no meio da temporada, com a anexação de Klaipėda pela Alemanha em março de 1939 (RSSSF, litohist.html: "Germany Invasion in Klaipeda"; 7 jogos): não caiu em campo
- **1990 · Sirijietis Klaipėda:** 3º da Aukščiausioji lyga, classificado para a liga de 1991 (Wikipédia en: "Qualification to ... the 1991 LFF Lyga"), que ele não jogou; as fontes não dizem por quê: não caiu em campo

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2015 · Kruoja Pakruojis · Stumbras · 2015-09-16:** [0, 3] W.O. ("walkover" na matriz da Wikipédia; RSSSF, lito2015.html: "Kruoja 0-3 Stumbras", 27ª rodada); o ogol dá o jogo com o mando invertido e sem placar ("DA")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1927:** na zona do interior de Klaipėda, a RSSSF dá em 3º o Natkiškių Sportverein e a Wikipédia (que a cita) o SV Juknaičiai, com os mesmos pontos: fica a RSSSF (as tabelas antigas vêm dela)
- **1932:** a Wikipédia, que cita a RSSSF, dá ao Sveikata Kybartai 12-3 gols; a RSSSF dá 12-9, e os totais da tabela da RSSSF fecham (113 marcados e 113 sofridos): ficam os números da RSSSF
- **1992/93:** no grupo de rebaixamento, a matriz da Wikipédia dá Neris 1-1 Kareda; as duas tabelas (a da Wikipédia e a da RSSSF, que concordam) fecham com uma vitória de 2-1 do Neris; sem 3ª fonte jogo a jogo (a RSSSF de 1992/93 só tem as tabelas), ficam os jogos da matriz, e os pontos da classificação são os oficiais (o ajuste fica em ajuste_pontos) / a RSSSF dá ao FBK Kaunas (Banga) no grupo do título 12-5-10; a Wikipédia dá 11-5-11, que fecha com os jogos da matriz: ficam a matriz e a tabela da Wikipédia
- **1994/95:** o Inkaras-Grifas e o Žalgiris acabaram empatados em 36 pontos, e o título saiu do jogo extra (2-0 para o Inkaras); a ordem oficial põe o Inkaras em 1º, à frente pelo jogo extra, não pelo saldo
- **1995/96:** a reorganização de 1996/97 juntou na 1ª divisão os 8 clubes do grupo A (os do grupo do título de 1995/96, com o Žalgiris-2 depois da barragem com o Banga) e mandou os do grupo B, que a RSSSF trata como o 2º nível, para o "I Lyga Group B" (decisão do Guilherme, 23/12/2026): os clubes do grupo de rebaixamento de 1995/96 ficam como rebaixados (a Wikipédia só marca o Alsa e o JR Klaipėda/Sirijus, que caíram para a 3ª)
- **2000:** a Wikipédia marca o Kareda e o Polonija como rebaixados: os dois foram excluídos por serem times-satélite do FBK Kaunas e do Žalgiris (RSSSF, lito01.html), o que não é queda em campo (D-18); o "Sakalas Šiauliai" de 2001 a 2003 fica com chave própria, separado do FK Kareda (PE-29, decisão do Guilherme, 24/12/2026): o link redireciona para o FC Šiauliai, a nota do topo desse artigo o manda para o FK Kareda e a RSSSF diz que é o Klevas Šiauliai renomeado ("Klevas (renamed Sakalas) Siauliai")
- **2006:** a Wikipédia marca o Šilutė como rebaixado (perdeu a barragem com o Interas nos pênaltis), mas ele ficou na 1ª divisão porque o Alytis Alytus, que tinha subido, desistiu (RSSSF, lito06.html: "Šilutė remained at the top level")
- **2016:** a Wikipédia não marca rebaixado: o Kauno Žalgiris (8º) ficou porque o Šilas, que subiria, desistiu (RSSSF, lito2016.html)

## 8. O que não deu para coletar

- **Jogos de 1922 a 1938/39:** só as tabelas finais (a RSSSF e a Wikipédia) e os placares das finais e dos desempates, sem datas; fonte para depois: os jornais da época ("Lietuvos sportas") e o lfe.lt.
- **1990:** a Aukščiausioji lyga só tem a tabela (sem matriz em nenhuma fonte achada); os jogos dos clubes lituanos na Liga Báltica ficam fora (só citados).
- **Datas de 1991 a 2004:** a RSSSF dá a data de cada rodada, muitas vezes como intervalo de dias ("16-17 Aug"): esses jogos (1991, 1991/92, 1995/96 e 1996/97) ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação (D-228); de 1992/93 a 1994/95 a RSSSF só tem as tabelas, e os jogos da matriz ficam sem data e sem rodada.
- **Data dos jogos do ogol sem hora (2005 a 2007):** o ogol dá o dia anterior (a meia-noite da Europa vista de Brasília); fica a data da RSSSF quando ela tem o jogo com o dia seguinte; sem ela, a do ogol, que pode estar 1 dia antes.
- **Autores dos gols:** só onde a RSSSF os traz, em 2004, 2006, no começo de 2007, em 2022 e em 2026 (lidos nos ajustes de 25/12/2026), além do mata-mata de 1990 e do jogo extra de 1994/95; nas outras temporadas nenhuma fonte em lote os tem.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- De 1922 a 1938/39 só há as tabelas finais da litohist.html da RSSSF, conferidas com as da Wikipédia, que as copia. Entram também os placares das finais, dos desempates, do mata-mata de 1930 e de 1935 e dos jogos regionais sem tabela, todos sem data, sem o local e sem o mando. Nenhuma fonte achada tem os jogos das ligas e dos grupos; a fonte para depois são os jornais da época (o Lietuvos sportas) e o lfe.lt.
- Em 1990, a Aukščiausioji lyga só tem a tabela: nenhuma fonte achada tem a matriz. Os jogos dos clubes lituanos na Liga Báltica ficam fora, só citados. Não há datas de 1992/93 a 1994/95, porque a RSSSF só tem as tabelas e a base é a matriz da Wikipédia. Em 1991, 1991/92, 1995/96 e 1996/97 a RSSSF dá o dia da rodada como intervalo ('16-17 Aug'): esses 233 jogos ficam sem data, com 'data entre ... (a página dá só o intervalo)' (D-228). Em 2011 e 2012 a RSSSF só tem a matriz. Os 12 jogos do REO em 2012 ficam sem data: o ogol dá 0000-00-00 e a RSSSF não tem as rodadas.
- Autores dos gols: o mata-mata de 1990 (Wikipédia em lituano), o jogo extra de 1994/95 e as rodadas da RSSSF de 2004, 2006, do começo de 2007, de 2022 e de 2026 (1.799 gols em 615 jogos). Nas rodadas da RSSSF, só entram no jogo do mesmo par e do mesmo placar, quando a conta fecha. Nas outras temporadas, a página da RSSSF não traz os autores da liga. Não há cartões: a ESPN e o football-data não têm a liga.
- Em 1992/93, no grupo de rebaixamento, a matriz da Wikipédia dá Neris 1-1 Kareda, e as duas tabelas fecham com uma vitória de 2-1 do Neris. A RSSSF dessa temporada só tem as tabelas, então não há 3ª fonte jogo a jogo: ficam os jogos da matriz e os pontos oficiais, com a diferença em ajuste_pontos. Nas outras divergências, uma das tabelas tem um erro e a outra fecha com os jogos. A da RSSSF erra em 1992/93 (o FBK Kaunas no grupo do título), 1993/94, 1994/95, 1996/97 e 2001. A da Wikipédia erra em 1927 (o 3º da zona do interior de Klaipėda), 1928 (os pontos da mesma zona) e 1932 (os gols sofridos do Sveikata Kybartai).
- Ficam fora do escopo, por decisão do Guilherme em 23/12/2026: 1939/40 (abandonada), 1941 e 1943/44 (incompletas), 1942 e 1942/43 (guerra), a liga da RSS da Lituânia (1945-1989), o grupo B de 1996/97 (2º nível pela RSSSF), as barragens com a I Lyga e 2027.
- A hora é a do ogol convertida para a de Vilnius. Em 2005, 2006 e em 76 jogos de 2007, ela cai depois da meia-noite local, é a do jogo sem horário, e fica sem hora. Nesses jogos, o ogol dá o dia anterior (a meia-noite da Europa vista de Brasília). 387 ficam com a data da RSSSF, o dia seguinte, e 5 de 2005 têm a mesma data nas duas fontes. 40 sem o dia exato na RSSSF e 4 com outra diferença ficam com a data do ogol, que pode estar 1 dia antes.

**Com o agente de revisão:** decisões da coleta que ele confere.

- A base é o ogol desde 2005, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto. O ogol de 2007 vem sem rodada, e fica a da RSSSF. De 2016 a 2019, a fase regular tem quatro turnos (REGULAR_QUATRO_TURNOS) e o grupo do título vem do "POff" do ogol. De 1991 a 2004, a base é a matriz da Wikipédia, com a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf). Para isso, um leitor novo lê os formatos lituanos: rodadas em algarismos romanos, datas por intervalo, a hora na frente, "Time - Time 1-3" e o W.O. "+ - -". O mata-mata de 1991 e o jogo extra de 1994/95 vêm da RSSSF. 1990 sai da Wikipédia (montar_1990): a tabela da Aukščiausioji lyga na versão em inglês e as fichas do mata-mata na versão em lituano. O entreguerras sai da litohist.html (montar_antigas). Pontos: 2 por vitória até 1994/95, 3 desde 1995/96.
- Formatos. De 1924 a 1930 e em 1935 há grupos regionais e mata-mata: a ordem é a do título (o campeão, o vice e os eliminados em cada fase), e os números são os dos grupos. Em 1990 e 1991, o mata-mata fica fora dos números, e a classificação põe os 4 do mata-mata na frente. Em 1990, os eliminados nas quartas seguem a ordem do saldo no confronto, e os clubes da Liga Báltica ficam sem números. 1992/93 e 1995/96 têm a 1ª fase e depois o grupo do título e o de rebaixamento. Em 1995/96 há o bônus do outono: os números somam as fases, os pontos são os oficiais e a diferença fica em ajuste_pontos. Em 1996/97 entra só o grupo A (FORA_TABELA).
- Correções do ogol, todas com fonte. O Ekranas x FBK Kaunas de 2008 vinha em dobro e foi corrigido na data, no mando, no placar e na rodada. Placares: Kauno Žalgiris x Sūduva em 2018 e Atlantas x Riteriai em 2016. Mandos: Tauras x Banga em 2009, com o placar; Palanga x Atlantas em 2018; Panevėžys x Hegelmann em 2024, com o placar; Kruoja x Stumbras em 2015, com o W.O. Datas: os dois pares trocados de 2013 e o Sūduva x Klaipėda de 2010. Quatro jogos que o ogol não tem entram pela matriz com a data da RSSSF (2007 e o grupo do título de 2016). Os anulados ficam n/p, com o clube no fim e sem números: ROMAR em 1995/96 e Panerys em 1998/99 (jogos pela RSSSF), Vėtra em 2010 (pela matriz, com as datas da RSSSF) e Riteriai em 2026 (os 17 jogos da RSSSF, porque o ogol dá "ANU" sem placar; os outros 19 ficam fora).
- Não caíram em campo (D-18). Por fusão ou renomeação: Vilija 1991 (fusão com o Banga), Mažeikiai 1991/92 (virou o ROMAR), Žalgiris-2 1995/96, Žalgiris-Volmeta 1996/97 e Geležinis Vilkas 1997/98. Por desistência, exclusão ou licença: ROMAR 1994/95 e 1995/96; Ranga-Politechnika 1997/98; Žalgiris-2, Jėgeriai, Mastis, Lokomotyvas e Panerys em 1998/99; Polonija e Kareda em 2000 (times-satélite excluídos); Inkaras 2002; FC Vilnius 2007; FBK Kaunas, Atlantas e Žalgiris em 2008; Vėtra 2010; Mažeikiai, FC Klaipėda e FBK Kaunas em 2011; REO 2012; Ekranas 2014; Kruoja e Klaipėdos Granitas em 2015; Utenis 2017; Stumbras, Atlantas e Palanga em 2019. Antes da guerra, o Švyturys em 1938/39; em 1990, o Sirijietis. Identidade: o "Sakalas Šiauliai" de antes da guerra e o de 2001 a 2003 têm chave própria (PE-29, decisão do Guilherme, 24/12/2026), porque as fontes discordam: o link vai para o FC Šiauliai, a nota do topo desse artigo o manda para o FK Kareda e a RSSSF diz que o de 2001 é o Klevas renomeado. O Sakalas de 1991 a 1994/95 continua no FK Kareda. O Tauras Šiauliai fica à parte. As renomeações que a RSSSF dá como o mesmo clube ficam separadas pela identidade 1: ROMAR, Žalgiris-Volmeta e Ardena. O ogol usa um só código para dois clubes em 2 casos (OGOL_TEMPORADA).
- Ajustes de 25/12/2026, antes da 1ª revisão. Os autores dos gols das rodadas da RSSSF saem por coleta/lva-1/rsssf_autores.py; ficam fora o Šilutė 1-1 Atlantas de 2004 (a RSSSF dá um autor só) e os 14 jogos anulados do Riteriai em 2026. Também entram a D-228 (_intervalo_rs no leitor das rodadas) e a data da RSSSF nos jogos do ogol com a hora desconhecida (data_hora_desconhecida), em 2005 a 2007. Com a ordem por data, 5 ids de 2005 trocaram de jogo.
- Ajustes de 26/12/2026 (parecer da revisão do lote 1): o Freya Klaipėda de 1931 (3º; só o 7º caiu, na barragem) jogou 1932 como Freya VfR Klaipėda, então não caiu. D-246: em 2000, o FBK Kaunas 5-1 Atlantas, que a página dá recuado e sem hora logo abaixo de '[Oct 24?]', agora é lido (rodada 18) e fica em 24/10/2000, com 'data incerta (a página: 24/10?)'. Em 1933, o Spielvereinigung e o Makabi Kaunas (com '*', sem nota) continuam rebaixados: não há prova da zona.

## 10. Arquivos

- Código: `coleta/ltu-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_ltu.py`.
- Fontes baixadas: `data/coleta/ltu-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-ltu-1/`.
- Pacote: `data/coleta/ltu-1/pacote/`; relatório: `docs/coleta/ltu-1.md`.
- Refazer do zero: `python coleta/ltu-1/baixar.py ...` (ver o docstring), `python coleta/ltu-1/importar.py`, `python coleta/comum-europa/testar_carga.py ltu-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

