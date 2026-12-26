# Campeonato Letão — coleta de dados

Gerado por `python coleta/lva-1/importar.py`. Pacote em `data/coleta/lva-1/pacote/`.

**Edições:** 54, de 1922 a 2026: os títulos da Letônia independente na lista da RSSSF ("as independent state"). O campeonato letão de 1922 a 1926 (o grupo de Riga, com o jogo ou o torneio final com a província), a Virslīga de 1927 a 1939/40 (outono-primavera de 1937/38 a 1939/40; não houve campeão em 1937) e o campeonato desde 1991 (1991 ainda com o nome da RSS; Virslīga desde 1992). Ficam de fora 1921 (abandonado), 1940/41 e 1941 (interrompidos), 1942 a 1945 (guerra), a liga da RSS da Letônia (1946-1990), as barragens com a 2ª divisão e 2027.

**Total:** 5185 jogos (4003 com data, 4149 com rodada), 15467 gols (4276 com o autor, pela RSSSF, em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026), 82 clubes. Sem a ESPN e sem o football-data (não têm a liga letã): sem cartões, e sem autores dos gols nas outras temporadas. De 1922 a 1939/40, as tabelas finais e, em 1924, 1925, 1926, 1928, 1934, 1936 e 1939/40, os jogos da liga pelo kazhe.lv (228, sem datas).

**Fontes:**
- ogol (zerozero, "liga-leta"): base dos jogos desde 2005, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de 1992 a 2004 vêm vazias; 2008 só com a 1ª fase; de 2005 a 2007 a rodada do ogol vai de 1 a 12 e fica a da RSSSF); calendários em `data/cache/ogol-lva-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2004 e dos grupos finais de 2008, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); antes da guerra, só as tabelas (cópia da RSSSF);
- RSSSF: as tabelas finais de 1921 a 1996 (tablesl/lethist.html), a página de cada temporada (let91.html a let09.html, let2010.html a let2026.html: as tabelas; as matrizes de 1991, base dos jogos dele; os jogos rodada a rodada de 1996 a 2026, menos 2011, 2012 e 2025, com a rodada e a data dos jogos da matriz de 1996 a 2004 e de 2008 e o voto na conferência do ogol; os autores dos gols, na linha do jogo ou debaixo dela (em 1997, entre parênteses), em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026, só no jogo do mesmo par e do mesmo placar, quando a conta fecha: `coleta/lva-1/rsssf_autores.py`), a lista de campeões (letchamp.html) e a de artilheiros (lettops.html);
- kazhe.lv ("Latvijas futbola vēsture 1907-1940", a página de cada ano, `data/coleta/lva-1/kazhe/`): a matriz de resultados da liga antes da guerra (sem datas; a linha é o mandante; no turno único de 1924 a 1926 a matriz não diz o mando). Os jogos só entram na temporada em que a matriz está inteira e a tabela calculada dela é igual, clube a clube, à tabela publicada (`kazhe.py` e `jogos_kazhe`); nas outras, os gols de alguns clubes diferem da RSSSF e fica só a tabela.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); com a RSSSF como 3ª fonte, as correções ficam listadas (CORRIGE_OGOL, CORRIGE_MANDO, PLACAR_OGOL_CERTO, CORRIGE_PAR_MATRIZ). Rebaixado = clube que não está na temporada seguinte, depois de buscar o motivo (fusão, desistência, licença negada e exclusão não são queda em campo: D-18). Clube excluído com os resultados anulados (Gulbene 2015, Babīte 2017, Ventspils 2021): os jogos ficam sem placar (n/p) e ele fica no fim, sem números. Pontos: 2 por vitória até 1994, 3 desde 1995.

**Formatos:** 1922 a 1926, o grupo de Riga e depois o jogo final (1923 a 1925) ou o torneio final (1926) com a província, numa fase à parte (a classificação é a do grupo de Riga, como a fase nacional do hun-1, D-72); 1927 a 1939/40, Virslīga em turno e returno (1932 com jogo extra pelo título); 1991, dois grupos de 10 e depois o grupo do título e o de rebaixamento; 1992 a 1994, turno e returno (1992 com jogo extra pelo título); 1995, 1996 e 2008, 1ª fase e depois o grupo do título e o de rebaixamento; desde 1997, três ou quatro turnos (8 a 10 clubes).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 34 tabelas, confronto direto em 6, número de vitórias em 1; antes da guerra e em 1991, a ordem publicada).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1922 | 6 | 0 | 0 | 0 | 1 / 0 | Kaiserwald | — |
| 1923 | 6 | 1 | 4 | 0 | 1 / 0 | Kaiserwald | — |
| 1924 | 5 | 11 | 31 | 0 | 1 / 0 | RFK Riga | — |
| 1925 | 6 | 16 | 74 | 0 | 1 / 0 | RFK Riga | — |
| 1926 | 6 | 15 | 80 | 0 | 2 / 0 | RFK Riga | — |
| 1927 | 4 | 0 | 0 | 0 | 1 / 0 | Olimpia Liepaja | — |
| 1928 | 5 | 20 | 87 | 0 | 1 / 0 | Olimpia Liepaja | — |
| 1929 | 5 | 0 | 0 | 0 | 1 / 0 | Olimpia Liepaja | — |
| 1930 | 7 | 0 | 0 | 0 | 1 / 0 | RFK Riga | — |
| 1931 | 8 | 0 | 0 | 0 | 0 / 1 | RFK Riga | — |
| 1932 | 8 | 1 | 4 | 0 | 1 / 0 | ASK | — |
| 1933 | 8 | 0 | 0 | 0 | 1 / 0 | Olimpia Liepaja | — |
| 1934 | 8 | 56 | 202 | 0 | 1 / 0 | RFK Riga | — |
| 1935 | 8 | 0 | 0 | 0 | 1 / 0 | RFK Riga | — |
| 1936 | 8 | 56 | 202 | 0 | 1 / 0 | Olimpia Liepaja | — |
| 1937/38 | 7 | 0 | 0 | 0 | 1 / 0 | Olimpia Liepaja | — |
| 1938/39 | 8 | 0 | 0 | 0 | 1 / 0 | Olimpia Liepaja | — |
| 1939/40 | 8 | 56 | 235 | 0 | 0 / 1 | RFK Riga | — |
| 1991 | 20 | 280 | 932 | 0 | 4 / 2 | Skonto | — |
| 1992 | 12 | 133 | 408 | 0 | 1 / 1 | Skonto | — |
| 1993 | 10 | 90 | 263 | 0 | 0 / 2 | Skonto | — |
| 1994 | 12 | 132 | 340 | 0 | 2 / 0 | Skonto | — |
| 1995 | 10 | 132 | 411 | 0 | 5 / 1 | Skonto | — |
| 1996 | 10 | 144 | 432 | 0 | 6 / 0 | Skonto | — |
| 1997 | 9 | 108 | 313 | 281 | 2 / 0 | Skonto | — |
| 1998 | 8 | 112 | 393 | 0 | 2 / 0 | Skonto | — |
| 1999 | 8 | 112 | 365 | 362 | 1 / 1 | Skonto | — |
| 2000 | 8 | 112 | 318 | 312 | 2 / 0 | Skonto | — |
| 2001 | 8 | 112 | 384 | 384 | 2 / 0 | Skonto | — |
| 2002 | 8 | 112 | 367 | 367 | 2 / 0 | Skonto | — |
| 2003 | 8 | 112 | 428 | 428 | 2 / 0 | Skonto | — |
| 2004 | 8 | 112 | 344 | 339 | 2 / 0 | Skonto | — |
| 2005 | 8 | 112 | 348 | 345 | 2 / 0 | Liepājas Metalurgs | — |
| 2006 | 8 | 112 | 303 | 293 | 2 / 0 | Ventspils | — |
| 2007 | 8 | 112 | 302 | 109 | 2 / 0 | Ventspils | — |
| 2008 | 10 | 144 | 356 | 0 | 6 / 0 | Ventspils | — |
| 2009 | 9 | 144 | 485 | 0 | 1 / 1 | Liepājas Metalurgs | — |
| 2010 | 10 | 135 | 416 | 0 | 2 / 0 | Skonto | — |
| 2011 | 9 | 144 | 453 | 0 | 1 / 1 | Ventspils | — |
| 2012 | 10 | 180 | 494 | 0 | 2 / 0 | Daugava Daugavpils | — |
| 2013 | 10 | 135 | 392 | 0 | 2 / 0 | Ventspils | — |
| 2014 | 10 | 180 | 505 | 0 | 1 / 1 | Ventspils | Skonto -5 pontos; Jūrmala -5 pontos |
| 2015 | 8 | 112 | 208 | 0 | 1 / 1 | Liepāja | — |
| 2016 | 8 | 112 | 263 | 0 | 2 / 0 | Spartaks Jūrmala | — |
| 2017 | 8 | 112 | 200 | 0 | 2 / 0 | Spartaks Jūrmala | — |
| 2018 | 8 | 112 | 315 | 0 | 2 / 0 | Riga FC | — |
| 2019 | 9 | 144 | 384 | 0 | 2 / 0 | Riga FC | — |
| 2020 | 10 | 135 | 415 | 0 | 2 / 0 | Riga FC | — |
| 2021 | 9 | 125 | 338 | 0 | 2 / 0 | RFS | — |
| 2022 | 10 | 180 | 536 | 533 | 2 / 0 | Valmiera | — |
| 2023 | 10 | 180 | 523 | 0 | 2 / 0 | RFS | — |
| 2024 | 10 | 180 | 554 | 0 | 2 / 0 | RFS | Valmiera -9 pontos |
| 2025 | 10 | 180 | 534 | 0 | 2 / 0 | Riga FC | — |
| 2026 | 10 | 180 | 526 | 523 | 1 / 1 | RFS | — |

## Conferência e ocorrências, temporada a temporada

### 1922

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 3 de 6 clubes (ex.: Kaiserwald: 44-11 gols e 18 pontos nos jogos do kazhe.lv, 43-11 e 18 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)

### 1923

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 4 de 6 clubes (ex.: Kaiserwald: 47-9 gols e 16 pontos nos jogos do kazhe.lv, 44-8 e 16 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)
- Kaiserwald 4-0 LNJS: final (jogo final entre o campeão de Riga e o da província (RSSSF, lethist.html); sem data, sem o local e sem o mando)

### 1924

- kazhe.lv: os jogos de Kaiserwald saem (desistiu, e a tabela publicada não os conta)
- jogos da liga pelo kazhe.lv (10, a matriz da página de 1924): a tabela calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem rodada; turno único, e a matriz não diz o mando (o clube da linha fica como mandante)
- RFK Riga 5-1 Cēsu VB: final (jogo final entre o campeão de Riga e o da província (RSSSF, lethist.html); sem data, sem o local e sem o mando)
- o Kaiserwald desistiu depois de 2 rodadas, quando a federação proibiu os jogadores estrangeiros (RSSSF, lethist.html: "Kaiserwald withdrew after 2 rounds"); fica fora da tabela

### 1925

- jogos da liga pelo kazhe.lv (15, a matriz da página de 1925): a tabela calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem rodada; turno único, e a matriz não diz o mando (o clube da linha fica como mandante)
- RFK Riga 4-3 Olimpia Liepaja: final (jogo final entre o campeão de Riga e o da província (RSSSF, lethist.html); sem data, sem o local e sem o mando)

### 1926

- jogos da liga pelo kazhe.lv (15, a matriz da página de 1926): a tabela calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem rodada; turno único, e a matriz não diz o mando (o clube da linha fica como mandante)
- torneio final (RFK, Olimpija, ASK de Daugavpils, 1. Jelgavas SB e Valkas SB): só a tabela, numa fase à parte, fora da classificação (a classificação é a do grupo de Riga, como a fase nacional do hun-1, D-72); o RFK venceu os dois

### 1927

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 2 de 4 clubes (ex.: Liepājas Olimpija: 13-7 gols e 10 pontos nos jogos do kazhe.lv, 12-5 e 10 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)

### 1928

- jogos da liga pelo kazhe.lv (20, a matriz da página de 1928): a tabela calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem rodada

### 1929

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 3 de 5 clubes (ex.: Olimpija: 34-8 gols e 14 pontos nos jogos do kazhe.lv, 27-9 e 14 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)

### 1930

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 3 de 7 clubes (ex.: ASK: 28-21 gols e 11 pontos nos jogos do kazhe.lv, 25-21 e 11 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)

### 1931

- tabela (liga) da Wikipédia x RSSSF: Cēsu Sporta biedrība: Wikipédia [14, 1, 1, 12, 15, 45, 3], RSSSF [14, 1, 1, 12, 13, 43, 3]
- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 3 de 8 clubes (ex.: Union: 31-31 gols e 15 pontos nos jogos do kazhe.lv, 30-30 e 15 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)
- Cēsu Sporta biedrība: a Wikipédia, que cita a lethist.html da RSSSF, dá 15-45 gols; a RSSSF dá 13-43 (os totais da tabela da RSSSF fecham: 210 marcados e 210 sofridos)

### 1932

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 3 de 8 clubes (ex.: Vanderers: 26-17 gols e 20 pontos nos jogos do kazhe.lv, 24-17 e 20 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)
- ASK 3-1 Riga Vanderer: desempate (jogo extra pelo título, com os dois empatados em pontos no 1º lugar (RSSSF, lethist.html: "Additional match to decide the champions"); sem data e sem o local)

### 1933

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 4 de 8 clubes (ex.: RFK: 40-21 gols e 20 pontos nos jogos do kazhe.lv, 38-21 e 20 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)

### 1934

- jogos da liga pelo kazhe.lv (56, a matriz da página de 1934): a tabela calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem rodada

### 1935

- kazhe.lv: a matriz da liga tem 55 jogos e 8 clubes, e a tabela publicada pede 56 jogos e 8 clubes (faltam resultados); fica sem os jogos, só com a tabela publicada

### 1936

- jogos da liga pelo kazhe.lv (56, a matriz da página de 1936): a tabela calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem rodada
- V Kuze não está na temporada seguinte, mas não caiu: jogou a temporada seguinte (1937/38) e desistiu depois de 7 rodadas (RSSSF, lethist.html: "V. Kuze withdrew after 7 rounds"): não caiu em 1936

### 1937/38

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 2 de 7 clubes (ex.: Vanderers: 33-15 gols e 12 pontos nos jogos do kazhe.lv, 31-15 e 12 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)
- o V. Kuze desistiu depois de 7 rodadas (RSSSF, lethist.html: "V. Kuze withdrew after 7 rounds"); fica fora da tabela

### 1938/39

- kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em 4 de 8 clubes (ex.: Olimpija: 51-13 gols e 23 pontos nos jogos do kazhe.lv, 45-12 e 23 na tabela publicada); fica sem os jogos, só com a tabela publicada (PE-T2: uma fonte contra a outra, sem a terceira)

### 1939/40

- a RSSSF dá ao Riga Vanderer (Rīgas Vilki) 5-2-6 em 14 jogos (soma 13); a Wikipédia dá 5-2-7, que fecha com os 14 jogos e os 12 pontos: fica a Wikipédia
- tabela (liga) da Wikipédia x RSSSF: Riga Vanderer: Wikipédia [14, 5, 2, 7, 29, 26, 12], RSSSF [14, 5, 2, 6, 29, 26, 12]
- jogos da liga pelo kazhe.lv (56, a matriz da página de 1940): a tabela calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem rodada

### 1991

- tabela (grupo do título) da Wikipédia x RSSSF — 6º Gauja [18, 6, 4, 8, 21, 33, 16] x RSSSF Gauja
- tabela (grupo de rebaixamento) da Wikipédia x RSSSF — 12º Rīgas Audums [28, 11, 5, 12, 55, 57, 27] x RSSSF Rīgas Audums
- 5 W.O. de 3-0 nas matrizes da RSSSF ("#"): Blāzma x Celtnieks Rīga; Dinaburg x Apgaismes tehnika; Skonto x Dinaburg; Liepājas Metalurgs x Blāzma; Sarkanais Kvadrāts x Jūrnieks (as tabelas contam os gols do 3-0)
- rebaixados: os 10 clubes que não estão em 1992 (a liga passou de 20 para 12 clubes); a RSSSF dá a barragem do Faless e do Auda com dois clubes da 2ª divisão (fora do escopo), com o resultado "Promotion / Relegation unknown"

### 1992

- a matriz da Wikipédia fecha com a tabela dela; a da RSSSF (só a tabela) dá 3 gols a menos ao Skonto e ao Metalurgs e 3 a menos sofridos ao Dinaburg e ao Dilar (Augšdaugavas NSS): sem 3ª fonte jogo a jogo, ficam os jogos da matriz
- link corrigido: o Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs (os artigos do Olimpia Liepaja e do FK Liepājas Metalurgs: "The name of Olimpija was briefly adopted by the club FK Liepājas Metalurgs from 1990 to 1993"; a tabela de 1992 já liga ao Metalurgs)
- Skonto 3-2 RAF Jelgava: jogo extra pelo título (RSSSF, let92.html: "Championship Match (because of equality on points): Skonto 3-2 RAF"; sem data e sem o local)
- tabela da RSSSF x jogos — Skonto tabela [22, 18, 2, 2, 48, 10, 38] jogos [22, 18, 2, 2, 51, 10, 38] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Liepājas Metalurgs tabela [22, 10, 5, 7, 30, 25, 25] jogos [22, 10, 5, 7, 33, 25, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Dinaburg tabela [22, 8, 3, 11, 25, 32, 19] jogos [22, 8, 3, 11, 25, 35, 19] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Augšdaugavas NSS tabela [22, 0, 2, 20, 10, 62, 2] jogos [22, 0, 2, 20, 10, 65, 2] (a tabela da Wikipédia fecha com os jogos)

### 1993

- a matriz da Wikipédia dá ao Skonto 61-6 gols e ao Olimpija Rīga 33-18; as duas tabelas (a da Wikipédia é cópia da RSSSF) dão 63-7 e 31-17. Nenhum placar entre os dois fecha as duas linhas ao mesmo tempo (os outros clubes fecham): sem 3ª fonte, os jogos ficam os da matriz e a classificação fica com os números publicados
- link corrigido: o Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs (os artigos do Olimpia Liepaja e do FK Liepājas Metalurgs: "The name of Olimpija was briefly adopted by the club FK Liepājas Metalurgs from 1990 to 1993"; a tabela de 1992 já liga ao Metalurgs)
- tabela da Wikipédia x jogos — Skonto tabela [18, 17, 0, 1, 63, 7, 34] jogos [18, 17, 0, 1, 61, 6, 34]
- tabela da Wikipédia x jogos — Olimpija Rīga tabela [18, 12, 2, 4, 31, 17, 26] jogos [18, 12, 2, 4, 33, 18, 26]
- tabela da RSSSF x jogos — Skonto tabela [18, 17, 0, 1, 63, 7, 34] jogos [18, 17, 0, 1, 61, 6, 34]
- tabela da RSSSF x jogos — Olimpija Rīga tabela [18, 12, 2, 4, 31, 17, 26] jogos [18, 12, 2, 4, 33, 18, 26]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Dinaburg', 'Torpedo Rīga'])

### 1994

- a Wikipédia marca o FK Liepāja (Liepājas Metalurgs) como rebaixado (11º), mas ele se fundiu com o DAG Rīga (VEF) e o DAG Liepāja (o mesmo clube, pela Wikipédia) jogou 1995: pela regra (rebaixado é quem não está na seguinte), não caiu
- Interskonto: o Interskonto, o time B do Skonto, tem o link do Skonto FC na Wikipédia, mas jogou a mesma liga que ele (RSSSF: "INTERSKONTO Riga"): clube à parte
- Ķīmiķis: o Ķīmiķis tem o link do Dinaburg FC na Wikipédia (o nome soviético do clube), mas jogou a mesma liga que o Auseklis, que o artigo do Dinaburg dá como o clube em 1994 ("In 1992-1994 the team briefly played as Auseklis Daugavpils"): clube à parte
- VEF Rīga não está na temporada seguinte, mas não caiu: o DAG Rīga (o VEF) fundiu-se em 1995 com o FK Liepāja (o Liepājas Metalurgs), formando o DAG Liepāja (Wikipédia, artigo do FK Liepājas Metalurgs: "In 1995 FK Liepāja was merged with FC Dag Rīga to form DAG Liepāja")
- Pārdaugava não está na temporada seguinte, mas não caiu: 6º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º; a Wikipédia, 1994 Latvian Higher League, dá como rebaixados só o FK Liepāja e o Ķīmiķis): dissolvido depois da temporada (Wikipédia: "Dissolved after the season")
- Interskonto não está na temporada seguinte, mas não caiu: 8º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º); não está em 1995 e as fontes não dizem por quê (o time B do Skonto em 1995 é o Skonto/Metāls; suposição: foi a mesma vaga)
- Gemma não está na temporada seguinte, mas não caiu: 10º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º; a Wikipédia, 1994 Latvian Higher League, dá como rebaixados só o FK Liepāja e o Ķīmiķis): dissolvido depois da temporada (Wikipédia: "Dissolved after the season")
- rebaixados (Ķīmiķis) diferentes da marca da Wikipédia (Gemma, Liepājas Metalurgs, Pārdaugava, Ķīmiķis)

### 1995

- Skonto/Metāls: o Skonto/Metāls, time ligado ao Skonto, tem o link do Skonto FC na Wikipédia, mas jogou a mesma liga que ele (RSSSF: "Skonto/Metals"): clube à parte
- tabela da Wikipédia x jogos — Olimpija Rīga tabela [18, 5, 3, 10, 24, 40, 18] jogos [18, 5, 3, 10, 23, 40, 18] (a tabela da RSSSF fecha com os jogos)

### 1996

- Skonto/Metāls: o Skonto/Metāls, time ligado ao Skonto, tem o link do Skonto FC na Wikipédia, mas jogou a mesma liga que ele (RSSSF: "Skonto/Metals"): clube à parte
- RSSSF rodada a rodada: 126 de 144 jogos da matriz com a rodada (109 com a data); 3 jogos da RSSSF sem par na matriz (ex.: RAF 2-1 Skonto/Metals, rodada 14)
- Starts não está na temporada seguinte, mas não caiu: 6º, no grupo do título (a zona de queda era o grupo B: o 9º na barragem e o 10º rebaixado): não cumpriu as exigências da federação para a Virslīga e jogou a Pirmā līga de 1997 (RSSSF, let97.html: "like Starts, Jurnieks could not fulfill all requirements that the LFF imposes on Virsliga clubs, and therefore both will play in the Pirma liga in 1997")
- rebaixados (Jūrnieks, Skonto/Metāls) diferentes da marca da Wikipédia (Jūrnieks, Skonto/Metāls, Starts)

### 1997

- link corrigido: a matriz da Wikipédia liga o Daugava Rīga ao FC Daugava (de Daugavpils, fundado em 2001) e o Universitāte ao FK Jelgava (fundado em 2004); a tabela do mesmo artigo liga os dois ao Torpedo Rīga e ao RAF Jelgava, como as temporadas de antes: ficam os da tabela
- D-228: 63 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 107 de 108 jogos da matriz com a rodada (44 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Lokomotive 2-3 FK Valmiera, rodada 27)
- RAF Jelgava não está na temporada seguinte, mas não caiu: o Universitāte (RAF Jelgava) recusou-se a jogar a Virslīga de 1998 por problemas financeiros (RSSSF, let98.html: "Universitate refused to play in Virsliga due to financial problems")
- Lokomotīve Daugavpils não está na temporada seguinte, mas não caiu: 8º de 9, fora da zona de queda (a RSSSF, let97.html, risca a linha depois do 8º): desistiu da Virslīga de 1998 e o FK Rēzekne ficou na liga (RSSSF, let97.html: "after the season, Universitate and Lokomotive withdrew from the Virsliga 1998, and FK Rezekne retained its first division status"; let98.html: "Lokomotive do not exist anymore due to financial problems")
- rebaixados (—) diferentes da marca da Wikipédia (Lokomotīve Daugavpils, RAF Jelgava)
- autores dos gols pela RSSSF (rodadas da página da temporada): 89 jogos, 281 gols
- autores da RSSSF fora: Lokomotīve Daugavpils 1-1 Valmiera (rodada 9): os autores da RSSSF não fecham com o placar ("[Molotkovs 67, Krasovskis 49]"); sem autores

### 1998

- D-228: 19 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (93 com a data)
- Torpedo Rīga não está na temporada seguinte, mas não caiu: o LU/Daugava (Torpedo Rīga) foi dissolvido, e o FK Rīga, novo, ficou com a vaga (RSSSF, let99.html: "LU/Daugava were dissolved; their place is taken by newly founded FK Riga")
- rebaixados (Ranto-Miks) diferentes da marca da Wikipédia (Ranto-Miks, Torpedo Rīga)

### 1999

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (103 com a data)
- tabela da RSSSF x jogos — Policijas FK tabela [28, 5, 5, 19, 25, 93, 20] jogos [28, 5, 5, 18, 25, 93, 20] (a tabela da Wikipédia fecha com os jogos)
- autores dos gols pela RSSSF (rodadas da página da temporada): 104 jogos, 362 gols

### 2000

- RSSSF rodada a rodada: 111 de 112 jogos da matriz com a rodada (111 com a data); 1 jogos da RSSSF sem par na matriz (ex.: LU Daugava 2-4 Dinaburg     Laurisas 25, Cernovs 43 - Prihodko 48, Dubrovin 56,, rodada 17)
- autores dos gols pela RSSSF (rodadas da página da temporada): 101 jogos, 312 gols

### 2001

- D-228: 49 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (60 com a data)
- autores dos gols pela RSSSF (rodadas da página da temporada): 110 jogos, 384 gols

### 2002

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- Policijas FK não está na temporada seguinte, mas não caiu: o PFK/Daugava desistiu de 2003 por dificuldades financeiras, e o Auda, que tinha caído, ficou com a vaga (RSSSF, let03.html: "kept their place due to the withdrawal of PFK/Daugava Rîga due to financial difficulties")
- rebaixados (—) diferentes da marca da Wikipédia (Policijas FK)
- autores dos gols pela RSSSF (rodadas da página da temporada): 107 jogos, 367 gols

### 2003

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- Valmiera não está na temporada seguinte, mas não caiu: o Gauja (Valmiera) desistiu de 2004 por problemas financeiros, e a vaga foi ao Ditton (RSSSF, let04.html: "Gauja Valmiera withdrew due to financial troubles, their place was given to Ditton")
- rebaixados (RKB-Arma) diferentes da marca da Wikipédia (RKB-Arma, Valmiera)
- autores dos gols pela RSSSF (rodadas da página da temporada): 105 jogos, 428 gols

### 2004

- placar diferente na RSSSF — Daugava Daugavpils x Dinaburg (rodada 5): matriz 0-4, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Dinaburg x Daugava Daugavpils (rodada 26): matriz 1-0, RSSSF 4-0 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- autores dos gols pela RSSSF (rodadas da página da temporada): 104 jogos, 339 gols
- autores da RSSSF fora: Daugava Daugavpils x Dinaburg (rodada 5): a RSSSF dá 0-1, e os jogos do par no pacote estão 0-4 e 2-0; sem autores
- autores da RSSSF fora: Dinaburg x Daugava Daugavpils (rodada 26): placar 1-0 no pacote e 4-0 na RSSSF; sem autores

### 2005

- rodada do ogol errada (vai de 1 a 12): fica a da RSSSF em 110 de 110 jogos (o mesmo par e o mesmo placar)
- 110 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Dinaburg x Daugava Rīga (2003) (2005-04-09, 19:00 no ogol); Liepājas Metalurgs x Olimps (2005-04-09, 19:00 no ogol); FK Rīga x Ventspils (2005-04-09, 19:00 no ogol); Venta x Skonto (2005-04-09, 19:00 no ogol); FK Rīga x Liepājas Metalurgs (2005-04-15, 19:00 no ogol); e mais 105
- Ventspils x Dinaburg: o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Olimps x Daugava Rīga (2003): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- autores dos gols pela RSSSF (rodadas da página da temporada): 107 jogos, 345 gols
- data dos 110 jogos do ogol com a hora desconhecida, pela RSSSF: 84 ficam com o dia seguinte, o da RSSSF (ex.: Dinaburg x Daugava Rīga (2003) (ogol 2005-04-09, RSSSF 2005-04-10); Liepājas Metalurgs x Olimps (ogol 2005-04-09, RSSSF 2005-04-10); FK Rīga x Ventspils (ogol 2005-04-09, RSSSF 2005-04-10)); 0 com a mesma data nas duas; 2 com outra diferença (fica a do ogol); 24 sem o jogo com a data exata na RSSSF (fica a do ogol, que pode estar 1 dia antes)

### 2006

- rodada do ogol errada (vai de 1 a 12): fica a da RSSSF em 111 de 111 jogos (o mesmo par e o mesmo placar)
- 111 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Daugava Rīga (2003) x Daugava Daugavpils (2006-04-07, 19:00 no ogol); FK Rīga x Ventspils (2006-04-07, 19:00 no ogol); Dinaburg x Dižvanagi (2006-04-07, 19:00 no ogol); Skonto x Liepājas Metalurgs (2006-04-08, 19:00 no ogol); Liepājas Metalurgs x Daugava Rīga (2003) (2006-04-14, 19:00 no ogol); e mais 106
- Dinaburg x Daugava Daugavpils: o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- autores dos gols pela RSSSF (rodadas da página da temporada): 101 jogos, 293 gols
- data dos 111 jogos do ogol com a hora desconhecida, pela RSSSF: 55 ficam com o dia seguinte, o da RSSSF (ex.: Daugava Rīga (2003) x Daugava Daugavpils (ogol 2006-04-07, RSSSF 2006-04-08); FK Rīga x Ventspils (ogol 2006-04-07, RSSSF 2006-04-08); Dinaburg x Dižvanagi (ogol 2006-04-07, RSSSF 2006-04-08)); 0 com a mesma data nas duas; 4 com outra diferença (fica a do ogol); 52 sem o jogo com a data exata na RSSSF (fica a do ogol, que pode estar 1 dia antes)

### 2007

- rodada do ogol errada (vai de 1 a 12): fica a da RSSSF em 112 de 112 jogos (o mesmo par e o mesmo placar)
- 39 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Liepājas Metalurgs x Daugava Daugavpils (2007-04-06, 19:00 no ogol); Daugava Rīga (2003) x Dinaburg (2007-04-06, 19:00 no ogol); FK Rīga x Ventspils (2007-04-06, 19:00 no ogol); Skonto x Olimps (2007-04-06, 19:00 no ogol); Olimps x Daugava Rīga (2003) (2007-04-13, 19:00 no ogol); e mais 34
- autores dos gols pela RSSSF (rodadas da página da temporada): 37 jogos, 109 gols
- data dos 39 jogos do ogol com a hora desconhecida, pela RSSSF: 17 ficam com o dia seguinte, o da RSSSF (ex.: Olimps x Daugava Rīga (2003) (ogol 2007-04-13, RSSSF 2007-04-14); Ventspils x Skonto (ogol 2007-04-14, RSSSF 2007-04-15); FK Rīga x Liepājas Metalurgs (ogol 2007-04-18, RSSSF 2007-04-19)); 0 com a mesma data nas duas; 22 sem o jogo com a data exata na RSSSF (fica a do ogol, que pode estar 1 dia antes)

### 2008

- o grupo de rebaixamento começou em 17/08/2008, o dia da última rodada da 1ª fase (a RSSSF: "Round 1 [Aug 17]"), uma semana antes do grupo do título
- 55 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Daugava Rīga (2003) x Skonto 1-1)
- RSSSF rodada a rodada: 144 de 144 jogos da matriz com a rodada (144 com a data)
- Daugava Daugavpils não está na temporada seguinte, mas não caiu: fundiu-se com o Dinaburg para 2009 (RSSSF, let09.html: "FC Dinaburg (Daugavpils) and FC Daugava (Daugavpils) merged into FC Dinaburg"); voltou à liga em 2010, com o fim da fusão (let2010.html)
- FK Rīga não está na temporada seguinte, mas não caiu: desistiu antes de 2009 (RSSSF, let09.html: "FK Rīga and FK Vindava (Ventspils) apparently withdrew")
- Vindava não está na temporada seguinte, mas não caiu: desistiu antes de 2009 (RSSSF, let09.html: "FK Rīga and FK Vindava (Ventspils) apparently withdrew")
- rebaixados (—) diferentes da marca da Wikipédia (Olimps)

### 2009

- o Dinaburg, excluído em 7/10/2009, fica em 9º (último) na tabela oficial, com os pontos dos jogos que fez e as derrotas por W.O. depois da exclusão; por isso nenhum critério reproduz a ordem só pelos números
- Skonto x Daugava Rīga (2003): data corrigida para 2009-04-04 (o ogol dá Skonto 3-0 Daugava Rīga (2003) em 27/05/2009, o dia do jogo de volta (0-3, 12ª rodada); a RSSSF dá o 3-0 na 3ª rodada, em 04/04/2009)
- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: RFS x Ventspils (2009-06-30, 20:00 no ogol)
- Dinaburg x Olimps (2009-11-01): fica 0-3 (W.O. depois da exclusão do Dinaburg (RSSSF, let09.html: "awarded 3-0, Dinaburg excluded", com o Olimps/RFS como mandante; o mando fica o do ogol e da matriz da Wikipédia))
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- nota de W.O. da RSSSF sem um jogo do ogol: ['Olimps'] x ['Dinaburg'] [awarded 3-0, Dinaburg excluded]
- placar diferente na matriz da Wikipédia — Blāzma x Tranzit: ogol 1-0, 1-1; Wikipédia 1-0, 1-0
- placar diferente na matriz da Wikipédia — Olimps x Skonto: ogol 0-2, 1-8, 3-3; Wikipédia 1-8, 0-2
- placar diferente na matriz da Wikipédia — Skonto x Olimps: ogol 2-0; Wikipédia 2-0, 3-3
- RSSSF — Olimps x Dinaburg: ogol 1-1, 0-1, RSSSF 3-0
- tabela da Wikipédia x jogos — Skonto tabela [32, 23, 4, 5, 98, 30, 73] jogos [32, 23, 4, 5, 96, 30, 73] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 6 posições (ex.: ['Daugava Rīga (2003)', 'Olimps'])
- Dinaburg não está na temporada seguinte, mas não caiu: excluído em 7/10/2009 por apostas nos próprios jogos, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, let09.html: "excluded and relegated on Oct 7 due to betting on own matches; remaining matches awarded 0-3 losses"; Wikipédia); a exclusão não é queda em campo (D-18)
- rebaixados (RFS) diferentes da marca da Wikipédia (Dinaburg, RFS)
- data dos 1 jogos do ogol com a hora desconhecida, pela RSSSF: 0 ficam com o dia seguinte, o da RSSSF; 1 com a mesma data nas duas

### 2010

- Tranzit x Jelgava (2010-05-08): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- RSSSF — Jelgava x Olimps: ogol 4-0, RSSSF 1-2
- Blāzma não está na temporada seguinte, mas não caiu: desistiu antes de 2011 (RSSSF, let2011.html: "SK Blāzma Rēzekne withdrew before the start of the season")

### 2011

- Daugava Daugavpils x Gulbene (2011-05-18): fica Gulbene 0-2 Daugava Daugavpils (mando da matriz da Wikipédia); o ogol dá Daugava Daugavpils 2-0 Gulbene
- Gulbene x Daugava Daugavpils (2011-09-16): fica Daugava Daugavpils 2-1 Gulbene (mando da matriz da Wikipédia); o ogol dá Gulbene 1-2 Daugava Daugavpils
- Olimps x Liepājas Metalurgs (2011-07-17): fica 0-3 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Daugava Rīga (2003) x Jūrmala: ogol 1-1, 3-1; Wikipédia 3-1, 0-0
- tabela da Wikipédia x jogos — Liepājas Metalurgs tabela [32, 22, 4, 6, 74, 26, 70] jogos [32, 22, 4, 6, 72, 26, 70] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Jūrmala tabela [32, 12, 8, 12, 45, 42, 44] jogos [32, 12, 8, 12, 46, 43, 44] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Daugava Rīga (2003) tabela [32, 5, 6, 21, 34, 75, 21] jogos [32, 5, 6, 21, 35, 76, 21] (a tabela da RSSSF fecha com os jogos)

### 2012

- o ogol dá dois jogos do Liepājas Metalurgs em 29/07/2012 (o 1-0 sobre o Daugava Rīga, da 17ª rodada, e o 3-2 sobre o Jūrmala, da 20ª); a RSSSF de 2012 só tem a matriz, sem datas: um dos dois está com a data errada, mas não há fonte para saber qual (ficam as do ogol)
- Spartaks Jūrmala x Skonto (2012-04-07): fica Skonto 1-0 Spartaks Jūrmala (mando da matriz da Wikipédia); o ogol dá Spartaks Jūrmala 0-1 Skonto
- Skonto x Spartaks Jūrmala (2012-05-26): fica Spartaks Jūrmala 2-2 Skonto (mando da matriz da Wikipédia); o ogol dá Skonto 2-2 Spartaks Jūrmala
- Daugava Daugavpils x Spartaks Jūrmala (2012-03-31): fica 1-0 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- Spartaks Jūrmala x Metta (2012-04-28): fica 3-1 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas

### 2013

- Augšdaugavas NSS x Jūrmala: data corrigida para 2013-06-26 (o ogol dá à 12ª rodada de 2013 a data da 10ª (16/06/2013), em que os clubes já jogavam; a RSSSF dá 26/06/2013)
- Metta x Skonto: data corrigida para 2013-06-26 (o ogol dá à 12ª rodada de 2013 a data da 10ª (16/06/2013), em que os clubes já jogavam; a RSSSF dá 26/06/2013)
- Ventspils x Liepājas Metalurgs: data corrigida para 2013-06-26 (o ogol dá à 12ª rodada de 2013 a data da 10ª (16/06/2013), em que os clubes já jogavam; a RSSSF dá 26/06/2013)
- Daugava Rīga (2003) x Spartaks Jūrmala: data corrigida para 2013-06-26 (o ogol dá à 12ª rodada de 2013 a data da 10ª (16/06/2013), em que os clubes já jogavam; a RSSSF dá 26/06/2013)
- Jelgava x Daugava Daugavpils: data corrigida para 2013-06-27 (o ogol dá à 12ª rodada de 2013 a data da 10ª (16/06/2013), em que os clubes já jogavam; a RSSSF dá 27/06/2013)
- 2 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Skonto x Daugava Daugavpils (2013-08-03, 22:00 no ogol); Metta x Jelgava (2013-08-03, 00:00 no ogol)
- RSSSF — Augšdaugavas NSS x Liepājas Metalurgs: ogol 1-2, 2-10, RSSSF 1-3
- Liepājas Metalurgs não está na temporada seguinte, mas não caiu: dissolvido depois de 2013, com a falência do patrocinador, e substituído pelo FK Liepāja (RSSSF, let2014.html: "SK Liepājas Metalurgs were replaced by FK Liepāja"; Wikipédia, artigo do clube)
- data dos 2 jogos do ogol com a hora desconhecida, pela RSSSF: 0 ficam com o dia seguinte, o da RSSSF; 1 com a mesma data nas duas; 1 com outra diferença (fica a do ogol)

### 2014

- Daugava Rīga (2003) x Ventspils (2014-07-05): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- Skonto x Jelgava (2014-09-29): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Daugava Daugavpils x Jūrmala: ogol 1-0, 2-0; Wikipédia 1-0, 1-0
- placar diferente na matriz da Wikipédia — Daugava Daugavpils x Ventspils: ogol 1-1, 1-1; Wikipédia 0-3, 1-1
- placar diferente na matriz da Wikipédia — Jūrmala x Ventspils: ogol 0-6, 0-7; Wikipédia 0-6, 0-6
- placar diferente na matriz da Wikipédia — Liepāja x Jelgava: ogol 2-1, 2-3; Wikipédia 2-1, 2-1
- placar diferente na matriz da Wikipédia — Spartaks Jūrmala x Skonto: ogol 0-2, 1-0; Wikipédia 0-2, 0-2
- tabela da Wikipédia x jogos — Ventspils tabela [36, 26, 5, 5, 73, 20, 83] jogos [36, 26, 5, 5, 75, 20, 83] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Jūrmala tabela [36, 2, 6, 28, 29, 108, 7] jogos [36, 2, 6, 28, 29, 110, 7] (a tabela da RSSSF fecha com os jogos)
- Daugava Daugavpils não está na temporada seguinte, mas não caiu: excluído antes de 2015 (RSSSF, let2015.html: "FC Daugava Daugavpils and FK Daugava Rīga were excluded before the season")
- Daugava Rīga (2003) não está na temporada seguinte, mas não caiu: excluído antes de 2015 (RSSSF, let2015.html: "FC Daugava Daugavpils and FK Daugava Rīga were excluded before the season")
- rebaixados (Jūrmala) diferentes da marca da Wikipédia (Daugava Daugavpils, Daugava Rīga (2003), Jūrmala)

### 2015

- 28 jogos do Gulbene anulados (n/p, sem placar; o de campo na observação): o FB Gulbene foi excluído depois de 8 jogos e teve todos os resultados anulados (RSSSF, let2015.html: "excluded; all results annulled"; os anulados entre colchetes)
- Skonto x Liepāja (2015-09-18): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- tabela da Wikipédia x jogos — Skonto tabela [24, 13, 6, 5, 43, 23, 45] jogos [24, 13, 6, 5, 42, 23, 45] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Jelgava tabela [24, 11, 8, 5, 26, 18, 41] jogos [24, 11, 8, 5, 26, 17, 41] (a tabela da RSSSF fecha com os jogos)
- Skonto não está na temporada seguinte, mas não caiu: sem licença para 2016 (RSSSF, let2016.html: "Skonto FC (Rīga) were denied a license for the 2016 Virslīga")
- rebaixados (—) diferentes da marca da Wikipédia (Skonto)

### 2016

- Spartaks Jūrmala x Riga FC (2016-11-05): DA no ogol; fica 0-3 pela matriz da Wikipédia

### 2017

- 28 jogos do Babīte anulados (n/p, sem placar; o de campo na observação): o SK Babīte foi excluído depois de 12 jogos e teve todos os resultados anulados (RSSSF, let2017.html: "they were excluded after playing 12 matches and had all results annulled")

### 2018

- sem ocorrências

### 2019

- sem ocorrências

### 2020

- Liepāja x RFS (2020-11-20): SUSP no ogol; fica 1-0 pela matriz da Wikipédia
- Valmiera x BFC Daugavpils (2020-11-26): SUSP no ogol; fica 3-0 pela matriz da Wikipédia
- Riga FC x Ventspils (2020-11-29): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Jelgava não está na temporada seguinte, mas não caiu: sem licença para 2021 (RSSSF, let2021.html: "FK Jelgava were denied a license")

### 2021

- 13 jogos do Ventspils anulados (n/p, sem placar; o de campo na observação): o FK Ventspils desistiu depois de 13 jogos e teve todos os resultados anulados (RSSSF, let2021.html: "withdrew; all results annulled")
- Valmiera x Noah Jurmala (2021-07-18): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Noah Jurmala x BFC Daugavpils (2021-07-24): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Noah Jurmala x Liepāja (2021-08-01): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Noah Jurmala x Valmiera (2021-08-11): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Spartaks Jūrmala x Noah Jurmala (2021-08-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Noah Jurmala x Metta (2021-08-28): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Noah Jurmala x Riga FC (2021-09-11): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Noah Jurmala x RFS (2021-09-15): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Noah Jurmala x RFS (2021-09-26): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Noah Jurmala x Valmiera (2021-10-02): DA no ogol; fica 0-3 pela matriz da Wikipédia
- BFC Daugavpils x Noah Jurmala (2021-10-17): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Liepāja x Noah Jurmala (2021-10-23): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Liepāja x Noah Jurmala (2021-10-27): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Metta x Noah Jurmala (2021-11-06): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Noah Jurmala não está na temporada seguinte, mas não caiu: desistiu depois de 14 jogos, com os outros dados por W.O. de 0-3 (RSSSF, let2021.html: "they withdrew after playing 14 matches and had all others awarded 0-3 losses against them"); a desistência não é queda em campo (D-18)

### 2022

- Tukums 2000 x Liepāja: placar corrigido para 1-4 (o ogol dá Tukums 2000 0-3 Liepāja (7ª rodada); a RSSSF dá 1-4, como a matriz da Wikipédia, e as duas tabelas fecham com ele)
- Tukums 2000 x Liepāja: placar corrigido para 2-1 (o ogol dá Tukums 2000 1-2 Liepāja (25ª rodada); a RSSSF dá 2-1, como a matriz da Wikipédia, e as duas tabelas fecham com ele)
- Metta x Auda (2022-06-27): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Liepāja x Auda: o ogol dá 2023-04-14 (fora da temporada); fica 2022-04-14, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 6)
- Liepāja x Tukums 2000: o ogol dá 2023-10-28 (fora da temporada); fica 2022-10-28, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 34)
- Spartaks Jūrmala não está na temporada seguinte, mas não caiu: sem licença para 2023 (RSSSF, let2022.html: "Denied License")
- rebaixados (—) diferentes da marca da Wikipédia (Spartaks Jūrmala)
- autores dos gols pela RSSSF (rodadas da página da temporada): 167 jogos, 533 gols

### 2023

- sem ocorrências

### 2024

- Valmiera não está na temporada seguinte, mas não caiu: 9 pontos a menos por quebra das regras de licença e sem licença para 2025: rebaixado à força para a 3ª divisão, o que salvou o FS Jelgava (RSSSF, let2024.html: "denied a license of the 2025 season and forcibly relegated to the third level; because of that, FS Jelgava were reprieved from relegation"); o rebaixamento à força não é queda em campo (D-18)
- rebaixados (—) diferentes da marca da Wikipédia (Valmiera)

### 2025

- placar diferente na matriz da Wikipédia — Metta x Liepāja: ogol 1-2, 2-4; Wikipédia 2-3, 1-2

### 2026

- Riga FC x RFS (2026-11-08): fica 0-3 (o Riga FC não entrou em campo e perdeu por W.O. de 0-3 (RSSSF, let2026.html: "Rīga FC have been handed a 0–3 forfeit defeat for refusing to take the pitch"; e começa 2027 com -3 pontos); o ogol dá "ANU" e a matriz e a tabela da Wikipédia ainda não têm o jogo)
- placar diferente na matriz da Wikipédia — Riga FC x RFS: ogol 0-3, 2-1; Wikipédia 2-1
- tabela da Wikipédia x jogos — RFS tabela [35, 28, 5, 2, 87, 24, 89] jogos [36, 29, 5, 2, 90, 24, 92] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Riga FC tabela [35, 25, 8, 2, 95, 33, 83] jogos [36, 25, 8, 3, 95, 36, 83] (a tabela da RSSSF fecha com os jogos)
- 180 jogos para 10 clubes (esperados 179)
- autores dos gols pela RSSSF (rodadas da página da temporada): 169 jogos, 523 gols

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_lva.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026 (o Auseklis e o Celtnieks Daugavpils com o Dinaburg; o Strautmala, o Vairogs, o FK Rēzekne e o Blāzma num só; o FK Jūrmala e o Jūrmala-VV com o FK Daugava (2003); o Riga Wanderer e o Rīgas Vilki com o Riga Vanderer). O Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs (os dois artigos dizem), e o de antes da guerra é o Olimpia Liepaja; o FK Liepāja (desde 2014) fica separado do Metalurgs (até 2013).
- Times B com o link do clube principal na Wikipédia (Interskonto 1994, Skonto/Metāls 1995 e 1996) e o Ķīmiķis de 1994 (com o link do Dinaburg, no ano em que o Auseklis era o Dinaburg) ficam à parte (NOME_TEMPORADA).
- Nas fontes sem link (ogol, RSSSF), o código do ogol (com a temporada, quando o ogol usa o mesmo código para dois clubes: OGOL_TEMPORADA) e os padrões do cadastro; os nomes curtos da RSSSF entre os clubes da temporada (`nome_rs_curto`, RSSSF_NOMES por temporada).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Jogos de 1922 a 1939/40:** o kazhe.lv tem a matriz de quase todas as temporadas, mas em 1922, 1923, 1927, 1929 a 1933, 1937/38 e 1938/39 a tabela calculada dela não fecha com a tabela publicada (RSSSF e Wikipédia) nos gols de alguns clubes, e em 1935 falta um resultado (a célula vem ":12"): sem uma 3ª fonte (os jornais da época), essas temporadas ficam só com a tabela. Não há datas.
- **Datas de 1991 a 1995:** não há fonte com a data de cada jogo (1991 e 1995 em matrizes; de 1992 a 1994, a matriz da Wikipédia sem datas); de 1996 a 2004, as datas são as da rodada na RSSSF (as rodadas com só o intervalo de dias, em 1997, 1998 e 2001, ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação: D-228).
- **Data dos jogos do ogol sem hora (2005 a 2007):** o ogol dá o dia anterior (a meia-noite da Europa vista de Brasília); fica a data da RSSSF quando ela tem o jogo com o dia seguinte; sem ela, a do ogol, que pode estar 1 dia antes.
- **Autores dos gols:** só onde a RSSSF os traz, em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026 (lidos nos ajustes de 25/12/2026); nas outras temporadas nenhuma fonte em lote os tem.
