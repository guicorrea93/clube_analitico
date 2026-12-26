# Campeonato Letão (`lva-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/lva-1/pacote/` e do importador `coleta/lva-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/lva-1.md`.

## 1. O que temos

- **Edições:** 54, de 1922 a 2026.
- **Jogos:** 5185; **gols:** 15467; **gols com autor:** 4276 (28%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 82; **artilheiros:** 35 temporadas com artilheiro (40 linhas, com empates).
- **Classificação final:** 54 temporadas; **rodada a rodada:** 26 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1008 linhas, de 108 tabelas.
- **Observação da competição:** Os títulos da Letônia independente: o campeonato letão de 1922 a 1926, a Virslīga de 1927 a 1939/40 e o campeonato desde 1991 (Virslīga desde 1992). Fora a guerra e a liga da RSS da Letônia (1942-1990).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-leta"): base dos jogos desde 2005, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de 1992 a 2004 vêm vazias; 2008 só com a 1ª fase; de 2005 a 2007 a rodada do ogol vai de 1 a 12 e fica a da RSSSF); calendários em `data/cache/ogol-lva-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2004 e dos grupos finais de 2008, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); antes da guerra, só as tabelas (cópia da RSSSF);
- RSSSF: as tabelas finais de 1921 a 1996 (tablesl/lethist.html), a página de cada temporada (let91.html a let09.html, let2010.html a let2026.html: as tabelas; as matrizes de 1991, base dos jogos dele; os jogos rodada a rodada de 1996 a 2026, menos 2011, 2012 e 2025, com a rodada e a data dos jogos da matriz de 1996 a 2004 e de 2008 e o voto na conferência do ogol; os autores dos gols, na linha do jogo ou debaixo dela (em 1997, entre parênteses), em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026, só no jogo do mesmo par e do mesmo placar, quando a conta fecha: `coleta/lva-1/rsssf_autores.py`), a lista de campeões (letchamp.html) e a de artilheiros (lettops.html);
- kazhe.lv ("Latvijas futbola vēsture 1907-1940", a página de cada ano, `data/coleta/lva-1/kazhe/`): a matriz de resultados da liga antes da guerra (sem datas; a linha é o mandante; no turno único de 1924 a 1926 a matriz não diz o mando). Os jogos só entram na temporada em que a matriz está inteira e a tabela calculada dela é igual, clube a clube, à tabela publicada (`kazhe.py` e `jogos_kazhe`); nas outras, os gols de alguns clubes diferem da RSSSF e fica só a tabela.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); com a RSSSF como 3ª fonte, as correções ficam listadas (CORRIGE_OGOL, CORRIGE_MANDO, PLACAR_OGOL_CERTO, CORRIGE_PAR_MATRIZ). Rebaixado = clube que não está na temporada seguinte, depois de buscar o motivo (fusão, desistência, licença negada e exclusão não são queda em campo: D-18). Clube excluído com os resultados anulados (Gulbene 2015, Babīte 2017, Ventspils 2021): os jogos ficam sem placar (n/p) e ele fica no fim, sem números. Pontos: 2 por vitória até 1994, 3 desde 1995.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 34 tabelas, confronto direto em 6, número de vitórias em 1; antes da guerra e em 1991, a ordem publicada).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 93 tabelas fecham com os jogos e 14 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1993, 1931, 1939/40.
- Temporadas com alguma tabela divergente: 1992, 1993, 1995, 1999, 2009, 2011, 2014, 2015, 2026, 1931, 1939/40, 1991.
- Temporadas com número de jogos diferente do turno e returno completo: 2015 (112 de 84), 2017 (112 de 84), 2021 (125 de 112), 2026 (180 de 179).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 63 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 169 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1243 | 28% | 0% | 36% | 0% | 0% | 0% | 0% | 17% | 0.0 |
| 2000s | 1184 | 95% | 25% | 100% | 0% | 0% | 0% | 0% | 71% | 0.0 |
| 2010s | 1366 | 100% | 94% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1160 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 31% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 12 clubes
- 1993: 10 clubes
- 1994: 12 clubes
- 1995 a 1996: 10 clubes
- 1997: 9 clubes
- 1998 a 2007: 8 clubes
- 2008: 10 clubes
- 2009: 9 clubes
- 2010: 10 clubes
- 2011: 9 clubes
- 2012 a 2014: 10 clubes
- 2015 a 2018: 8 clubes
- 2019: 9 clubes
- 2020: 10 clubes
- 2021: 9 clubes
- 2022 a 2026: 10 clubes
- 1922 a 1923: 6 clubes
- 1924: 5 clubes
- 1925 a 1926: 6 clubes
- 1927: 4 clubes
- 1928 a 1929: 5 clubes
- 1930: 7 clubes
- 1931 a 1936: 8 clubes
- 1937/38: 7 clubes
- 1938/39 a 1939/40: 8 clubes
- 1991: 20 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2026: 3
- 1922 a 1991: 2

**Nome oficial:**

- 1992 a 2007: Virslīga
- 2008 a 2012: Virslīga (LMT Virslīga)
- 2013 a 2026: Virslīga
- 1922 a 1926: Campeonato Letão
- 1927 a 1939/40: Virslīga
- 1991: Campeonato Letão (Augstākā līga da RSS da Letônia)

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1992: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1995: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1996: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2008: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1923: Liga (liga, pontos_corridos); Final (mata_mata, jogo_unico)
- 1924: Liga (liga, pontos_corridos); Final (mata_mata, jogo_unico)
- 1925: Liga (liga, pontos_corridos); Final (mata_mata, jogo_unico)
- 1926: Liga (liga, pontos_corridos); Torneio final (grupos, pontos_corridos)
- 1932: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1991: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 29 temporadas
- pontos (a ordem da tabela publicada): 19 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 5 temporadas
- jogo único: 4 temporadas
- pontos (a ordem da tabela publicada); resultados levados da 1ª fase: 2 temporadas
- jogo único; empate, jogo extra: 1 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas
- pontos, número de vitórias, saldo de gols: 1 temporadas
- pontos (só a tabela publicada): 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 2014: punições: Skonto -5 pontos; Jūrmala -5 pontos
- 2024: punições: Valmiera -9 pontos
- 1939/40: a RSSSF dá ao Riga Vanderer (Rīgas Vilki) 5-2-6 em 14 jogos (soma 13); a Wikipédia dá 5-2-7, que fecha com os 14 jogos e os 12 pontos: fica a Wikipédia

## 6. Campeões, rebaixados e punições

**Títulos:**

- Skonto: 15
- RFK Riga: 8
- Olimpia Liepaja: 7
- Ventspils: 6
- Riga FC: 4
- RFS: 4
- Liepājas Metalurgs: 2
- Spartaks Jūrmala: 2
- Kaiserwald: 2
- Daugava Daugavpils: 1
- Liepāja: 1
- Valmiera: 1
- ASK: 1

**Rebaixamentos:** 48 no total; quem mais caiu: Augšdaugavas NSS (2), Jūrnieks (2), Auda (2), Olimps (2), Starts (1).

**Punições em pontos:**

- 2014: Skonto -5
- 2014: Jūrmala -5
- 2024: Valmiera -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/lva-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1994 · VEF Rīga:** o DAG Rīga (o VEF) fundiu-se em 1995 com o FK Liepāja (o Liepājas Metalurgs), formando o DAG Liepāja (Wikipédia, artigo do FK Liepājas Metalurgs: "In 1995 FK Liepāja was merged with FC Dag Rīga to form DAG Liepāja")
- **1994 · Interskonto:** 8º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º); não está em 1995 e as fontes não dizem por quê (o time B do Skonto em 1995 é o Skonto/Metāls; suposição: foi a mesma vaga)
- **1997 · RAF Jelgava:** o Universitāte (RAF Jelgava) recusou-se a jogar a Virslīga de 1998 por problemas financeiros (RSSSF, let98.html: "Universitate refused to play in Virsliga due to financial problems")
- **1998 · Torpedo Rīga:** o LU/Daugava (Torpedo Rīga) foi dissolvido, e o FK Rīga, novo, ficou com a vaga (RSSSF, let99.html: "LU/Daugava were dissolved; their place is taken by newly founded FK Riga")
- **2002 · Policijas FK:** o PFK/Daugava desistiu de 2003 por dificuldades financeiras, e o Auda, que tinha caído, ficou com a vaga (RSSSF, let03.html: "kept their place due to the withdrawal of PFK/Daugava Rîga due to financial difficulties")
- **2003 · Valmiera:** o Gauja (Valmiera) desistiu de 2004 por problemas financeiros, e a vaga foi ao Ditton (RSSSF, let04.html: "Gauja Valmiera withdrew due to financial troubles, their place was given to Ditton")
- **2014 · Daugava Daugavpils:** excluído antes de 2015 (RSSSF, let2015.html: "FC Daugava Daugavpils and FK Daugava Rīga were excluded before the season")
- **2014 · Daugava Rīga (2003):** excluído antes de 2015 (RSSSF, let2015.html: "FC Daugava Daugavpils and FK Daugava Rīga were excluded before the season")
- **2022 · Spartaks Jūrmala:** sem licença para 2023 (RSSSF, let2022.html: "Denied License")
- **2008 · Daugava Daugavpils:** fundiu-se com o Dinaburg para 2009 (RSSSF, let09.html: "FC Dinaburg (Daugavpils) and FC Daugava (Daugavpils) merged into FC Dinaburg"); voltou à liga em 2010, com o fim da fusão (let2010.html)
- **2008 · FK Rīga:** desistiu antes de 2009 (RSSSF, let09.html: "FK Rīga and FK Vindava (Ventspils) apparently withdrew")
- **2008 · Vindava:** desistiu antes de 2009 (RSSSF, let09.html: "FK Rīga and FK Vindava (Ventspils) apparently withdrew")
- **2009 · Dinaburg:** excluído em 7/10/2009 por apostas nos próprios jogos, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, let09.html: "excluded and relegated on Oct 7 due to betting on own matches; remaining matches awarded 0-3 losses"; Wikipédia); a exclusão não é queda em campo (D-18)
- **2010 · Blāzma:** desistiu antes de 2011 (RSSSF, let2011.html: "SK Blāzma Rēzekne withdrew before the start of the season")
- **2013 · Liepājas Metalurgs:** dissolvido depois de 2013, com a falência do patrocinador, e substituído pelo FK Liepāja (RSSSF, let2014.html: "SK Liepājas Metalurgs were replaced by FK Liepāja"; Wikipédia, artigo do clube)
- **2015 · Skonto:** sem licença para 2016 (RSSSF, let2016.html: "Skonto FC (Rīga) were denied a license for the 2016 Virslīga")
- **2020 · Jelgava:** sem licença para 2021 (RSSSF, let2021.html: "FK Jelgava were denied a license")
- **2021 · Noah Jurmala:** desistiu depois de 14 jogos, com os outros dados por W.O. de 0-3 (RSSSF, let2021.html: "they withdrew after playing 14 matches and had all others awarded 0-3 losses against them"); a desistência não é queda em campo (D-18)
- **2024 · Valmiera:** 9 pontos a menos por quebra das regras de licença e sem licença para 2025: rebaixado à força para a 3ª divisão, o que salvou o FS Jelgava (RSSSF, let2024.html: "denied a license of the 2025 season and forcibly relegated to the third level; because of that, FS Jelgava were reprieved from relegation"); o rebaixamento à força não é queda em campo (D-18)
- **1994 · Pārdaugava:** 6º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º; a Wikipédia, 1994 Latvian Higher League, dá como rebaixados só o FK Liepāja e o Ķīmiķis): dissolvido depois da temporada (Wikipédia: "Dissolved after the season")
- **1994 · Gemma:** 10º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º; a Wikipédia, 1994 Latvian Higher League, dá como rebaixados só o FK Liepāja e o Ķīmiķis): dissolvido depois da temporada (Wikipédia: "Dissolved after the season")
- **1996 · Starts:** 6º, no grupo do título (a zona de queda era o grupo B: o 9º na barragem e o 10º rebaixado): não cumpriu as exigências da federação para a Virslīga e jogou a Pirmā līga de 1997 (RSSSF, let97.html: "like Starts, Jurnieks could not fulfill all requirements that the LFF imposes on Virsliga clubs, and therefore both will play in the Pirma liga in 1997")
- **1997 · Lokomotīve Daugavpils:** 8º de 9, fora da zona de queda (a RSSSF, let97.html, risca a linha depois do 8º): desistiu da Virslīga de 1998 e o FK Rēzekne ficou na liga (RSSSF, let97.html: "after the season, Universitate and Lokomotive withdrew from the Virsliga 1998, and FK Rezekne retained its first division status"; let98.html: "Lokomotive do not exist anymore due to financial problems")
- **1936 · V Kuze:** jogou a temporada seguinte (1937/38) e desistiu depois de 7 rodadas (RSSSF, lethist.html: "V. Kuze withdrew after 7 rounds"): não caiu em 1936

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **1997 · Blāzma:** o Universitāte e o Lokomotīve desistiram de 1998 (RSSSF, let97.html: "FK Rezekne retained its first division status")
- **2024 · FS Jelgava:** o Valmiera ficou sem licença para 2025 (RSSSF, let2024.html: "because of that, FS Jelgava were reprieved from relegation")

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2009 · Dinaburg · Olimps · 2009-11-01:** [0, 3] W.O. depois da exclusão do Dinaburg (RSSSF, let09.html: "awarded 3-0, Dinaburg excluded", com o Olimps/RFS como mandante; o mando fica o do ogol e da matriz da Wikipédia)
- **2026 · Riga FC · RFS · 2026-11-08:** [0, 3] o Riga FC não entrou em campo e perdeu por W.O. de 0-3 (RSSSF, let2026.html: "Rīga FC have been handed a 0–3 forfeit defeat for refusing to take the pitch"; e começa 2027 com -3 pontos); o ogol dá "ANU" e a matriz e a tabela da Wikipédia ainda não têm o jogo

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1992:** a matriz da Wikipédia fecha com a tabela dela; a da RSSSF (só a tabela) dá 3 gols a menos ao Skonto e ao Metalurgs e 3 a menos sofridos ao Dinaburg e ao Dilar (Augšdaugavas NSS): sem 3ª fonte jogo a jogo, ficam os jogos da matriz
- **1939/40:** a RSSSF dá ao Riga Vanderer (Rīgas Vilki) 5-2-6 em 14 jogos (soma 13); a Wikipédia dá 5-2-7, que fecha com os 14 jogos e os 12 pontos: fica a Wikipédia
- **1994:** a Wikipédia marca o FK Liepāja (Liepājas Metalurgs) como rebaixado (11º), mas ele se fundiu com o DAG Rīga (VEF) e o DAG Liepāja (o mesmo clube, pela Wikipédia) jogou 1995: pela regra (rebaixado é quem não está na seguinte), não caiu
- **1993:** a matriz da Wikipédia dá ao Skonto 61-6 gols e ao Olimpija Rīga 33-18; as duas tabelas (a da Wikipédia é cópia da RSSSF) dão 63-7 e 31-17. Nenhum placar entre os dois fecha as duas linhas ao mesmo tempo (os outros clubes fecham): sem 3ª fonte, os jogos ficam os da matriz e a classificação fica com os números publicados
- **2008:** o grupo de rebaixamento começou em 17/08/2008, o dia da última rodada da 1ª fase (a RSSSF: "Round 1 [Aug 17]"), uma semana antes do grupo do título
- **2012:** o ogol dá dois jogos do Liepājas Metalurgs em 29/07/2012 (o 1-0 sobre o Daugava Rīga, da 17ª rodada, e o 3-2 sobre o Jūrmala, da 20ª); a RSSSF de 2012 só tem a matriz, sem datas: um dos dois está com a data errada, mas não há fonte para saber qual (ficam as do ogol)
- **2009:** o Dinaburg, excluído em 7/10/2009, fica em 9º (último) na tabela oficial, com os pontos dos jogos que fez e as derrotas por W.O. depois da exclusão; por isso nenhum critério reproduz a ordem só pelos números

## 8. O que não deu para coletar

- **Jogos de 1922 a 1939/40:** o kazhe.lv tem a matriz de quase todas as temporadas, mas em 1922, 1923, 1927, 1929 a 1933, 1937/38 e 1938/39 a tabela calculada dela não fecha com a tabela publicada (RSSSF e Wikipédia) nos gols de alguns clubes, e em 1935 falta um resultado (a célula vem ":12"): sem uma 3ª fonte (os jornais da época), essas temporadas ficam só com a tabela. Não há datas.
- **Datas de 1991 a 1995:** não há fonte com a data de cada jogo (1991 e 1995 em matrizes; de 1992 a 1994, a matriz da Wikipédia sem datas); de 1996 a 2004, as datas são as da rodada na RSSSF (as rodadas com só o intervalo de dias, em 1997, 1998 e 2001, ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação: D-228).
- **Data dos jogos do ogol sem hora (2005 a 2007):** o ogol dá o dia anterior (a meia-noite da Europa vista de Brasília); fica a data da RSSSF quando ela tem o jogo com o dia seguinte; sem ela, a do ogol, que pode estar 1 dia antes.
- **Autores dos gols:** só onde a RSSSF os traz, em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026 (lidos nos ajustes de 25/12/2026); nas outras temporadas nenhuma fonte em lote os tem.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- De 1922 a 1939/40 entram as tabelas finais da Wikipédia, que copiam a lethist.html da RSSSF e foram conferidas com ela linha a linha. Em 1924, 1925, 1926, 1928, 1934, 1936 e 1939/40 entram também os 228 jogos da liga pela matriz do kazhe.lv, sem data e sem rodada: só nas temporadas em que a matriz está inteira e a tabela calculada dela é igual, clube a clube, à publicada. No turno único de 1924 a 1926 a matriz não diz o mando, e o clube da linha fica como mandante. Nas outras 11 temporadas, a matriz do kazhe.lv difere da tabela publicada nos gols de alguns clubes (em 1935 falta um resultado): fica só a tabela, à espera de uma 3ª fonte (os jornais da época). Entram também as finais de 1923 a 1925 e o jogo extra de 1932, da RSSSF, sem data.
- Sem datas de 1991 a 1995: 1991 e 1995 vêm em matrizes, e de 1992 a 1994 há só a matriz da Wikipédia. De 1996 a 2004 as datas são as da rodada na RSSSF. Os 131 jogos das rodadas que a RSSSF dá só como intervalo de dias (1997, 1998 e 2001) ficam sem data, com 'data entre ... (a página dá só o intervalo)' (D-228); os adiados de 1996 também ficam sem data. Sem cartões: a ESPN e o football-data não têm a liga. Autores dos gols só onde a RSSSF os traz e a conta fecha com o placar: em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026 (4.276 gols em 1.301 jogos).
- 1992: a matriz da Wikipédia fecha com a tabela dela. A tabela da RSSSF dá 3 gols a menos ao Skonto e ao Metalurgs e 3 a menos sofridos ao Dinaburg e ao Dilar, e não há 3ª fonte jogo a jogo. 1993: nenhum placar entre Skonto e Olimpija Rīga fecha as duas linhas das tabelas; a classificação fica com os números publicados. 2012: o ogol dá dois jogos do Metalurgs em 29/07, e a RSSSF de 2012 só tem a matriz.
- Fora do escopo (decisão do Guilherme, 22/12/2026): 1921 (abandonado), 1940/41 e 1941 (interrompidos), 1942 a 1945 (guerra), a liga da RSS da Letônia (1946-1990), as barragens com a 2ª divisão e 2027.
- Sem hora de 2005 a 2007: o ogol só tem a hora que ele põe quando não a tem, e nesses jogos dá o dia anterior (a meia-noite da Europa vista de Brasília). 156 jogos ficam com a data da RSSSF, o dia seguinte. Os 98 que a RSSSF não tem com o dia exato, e 6 com outra diferença, ficam com a data do ogol, que pode estar 1 dia antes. Depois de 2007, a hora é a local, convertida do horário de Brasília.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2005, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto. De 1992 a 2004 e nos grupos finais de 2008 (o ogol só tem a 1ª fase), a base é a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf). De 2005 a 2007, a rodada vem da RSSSF, porque a do ogol vai só de 1 a 12. 1991 sai das matrizes da RSSSF (montar_1991). De 1922 a 1939/40 saem as tabelas e, em 7 temporadas, os jogos do kazhe.lv (montar_antigas, jogos_kazhe, coleta/lva-1/kazhe.py). 2 pontos até 1994, 3 desde 1995.
- Correções com fonte. ogol: 2 placares de Tukums x Liepāja em 2022; 6 datas (2009 e a 12ª rodada de 2013); 5 mandos (2009 e 2013); 2 placares do ogol mantidos contra a matriz em 2014 (PLACAR_OGOL_CERTO); o W.O. de 0-3 do Riga FC x RFS na última rodada de 2026; os W.O. do Dinaburg excluído em 2009. Matriz: o 3º turno do Skonto em 1997 estava em colunas trocadas (CORRIGE_PAR_MATRIZ); os links do Daugava e do Universitāte de 1997 foram corrigidos. Anulados (n/p, o clube no fim e sem números): Gulbene 2015, Babīte 2017, Ventspils 2021.
- Não caíram (D-18): VEF 1994 (fusão no DAG Liepāja), Interskonto 1994 (sem motivo nas fontes), Pārdaugava e Gemma 1994 (dissolvidos depois da temporada, 6º e 10º, fora da zona: Wikipédia 'Dissolved after the season'), Starts 1996 (6º, no grupo do título: não cumpriu as exigências da LFF, let97.html), Universitāte 1997, Lokomotīve 1997 (8º, fora da zona: desistiu da Virslīga de 1998, let97.html), LU/Daugava 1998, PFK/Daugava 2002, Gauja 2003, Daugava Daugavpils, FK Rīga e Vindava em 2008, Dinaburg 2009 (excluído), Blāzma 2010, Metalurgs 2013, os dois Daugava de 2014 (excluídos), Skonto 2015, Jelgava 2020, Noah 2021, Spartaks 2022 e Valmiera 2024 (rebaixado à força). Readmitidos (D-18 d, 26/12/2026): o FK Rēzekne (Blāzma) em 1997 e o FS Jelgava em 2024. Antes da guerra: V Kuze 1936. Identidade: o Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs; o Interskonto, o Skonto/Metāls e o Ķīmiķis ficam à parte (NOME_TEMPORADA); o ogol usa um só código para dois clubes em 5 casos (OGOL_TEMPORADA).
- Ajustes de 25/12/2026, antes da 1ª revisão. Os jogos do kazhe.lv entram só onde a matriz fecha, clube a clube, com a tabela publicada. Os autores dos gols das rodadas da RSSSF saem por coleta/lva-1/rsssf_autores.py, que o ltu-1 também usa; em 1997 o formato é entre parênteses. Também entram a D-228 e a data dos jogos do ogol com a hora desconhecida pela RSSSF (data_hora_desconhecida). Os pedaços de autores que iam para a observação como nota da RSSSF (76 jogos de 1999 a 2001) saíram. Os 3 jogos com autores da RSSSF que não fecham ficam sem autores, com aviso no relatório.
- Nomes de época (D-03; parecer de 26/12/2026, item 6): o EPOCAS, antes vazio, sai da função comum (epocas_d03, com epocas.faixas), pelos nomes das tabelas da Wikipédia de cada temporada, sem a cidade do começo do nome de exibição. São 16 clubes, por exemplo Vairogs e FK Rēzekne (Blāzma), Auseklis e Vilan-D (Dinaburg), DAG-Liepāja e Baltika (Liepājas Metalurgs), Vidus, Amstrig e LU-Daugava (Torpedo Rīga) e Valmiera Glass ViA. 5 formas curtas ou siglas ficam em EPOCAS_IGNORAR (Daugavpils, Tukums, Rīgas FK, Rīgas FS, US).

## 10. Arquivos

- Código: `coleta/lva-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_lva.py`.
- Fontes baixadas: `data/coleta/lva-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-lva-1/`.
- Pacote: `data/coleta/lva-1/pacote/`; relatório: `docs/coleta/lva-1.md`.
- Refazer do zero: `python coleta/lva-1/baixar.py ...` (ver o docstring), `python coleta/lva-1/importar.py`, `python coleta/comum-europa/testar_carga.py lva-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

