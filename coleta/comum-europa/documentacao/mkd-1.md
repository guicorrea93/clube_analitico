# Campeonato Macedônio (`mkd-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/mkd-1/pacote/` e do importador `coleta/mkd-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/mkd-1.md`.

## 1. O que temos

- **Edições:** 34, de 1992/93 a 2025/26.
- **Jogos:** 6492; **gols:** 17308; **gols com autor:** 6029 (35%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 47; **artilheiros:** 34 temporadas com artilheiro (38 linhas, com empates).
- **Classificação final:** 34 temporadas; **rodada a rodada:** 26 temporadas.
- **Tabelas publicadas guardadas para conferência:** 904 linhas, de 68 tabelas.
- **Observação da competição:** A Prva Liga da Macedônia (do Norte, desde 2019) independente, desde 1992/93. O campeonato macedônio de antes, a liga da república iugoslava, era regional (a liga nacional da época é a iugoslava).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-macedonia"): base dos jogos desde 2005/06, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (de 1992/93 a 2004/05 as edições vêm vazias; o mesmo slug tem a liga da república iugoslava, fora do escopo); em 2010/11 sem as datas ("0000-00-00", que vêm da RSSSF); em 2014/15 (só as rodadas 1 a 18) e 2015/16 (três turnos e grupos), a base é a matriz, com as datas do ogol; calendários em `data/cache/ogol-mkd-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992/93 a 2004/05, 2014/15 e 2015/16; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas), a ficha da barragem de 1993/94 e os artilheiros (a ficha do artigo e a tabela "Top goalscorers");
- RSSSF: a página de cada temporada (tablesf/fyrom93.html a fyrom2019.html, tablesn/nmkd2020.html a nmkd2026.html): as tabelas e, desde 1997/98, os jogos rodada a rodada (a rodada, a data, o 3º placar e os autores dos gols dos jogos da matriz; na era do ogol, voto na conferência, a data que falta e os autores); a lista de campeões (fyromchamp.html) e a de artilheiros (fyromtops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); o jogo do ogol diferente da RSSSF da mesma rodada e da matriz, que concordam, fica como elas se a tabela não piora (o mando trocado, que a trava não vê). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. Pontos: 2 por vitória em 1992/93 e 1993/94, 3 desde 1994/95.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 35 tabelas, confronto direto em 4, número de vitórias em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 71 tabelas fecham com os jogos e 9 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1993/94, 1995/96, 1997/98.
- Temporadas com alguma tabela divergente: 1993/94, 1995/96, 1996/97, 1997/98, 2009/10, 2025/26.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1712 | 26% | 0% | 31% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1854 | 99% | 13% | 100% | 0% | 0% | 0% | 0% | 87% | 0.0 |
| 2010s | 1771 | 100% | 73% | 100% | 0% | 0% | 0% | 0% | 33% | 0.0 |
| 2020s | 1155 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992/93: 18 clubes
- 1993/94 a 1994/95: 16 clubes
- 1995/96: 15 clubes
- 1996/97 a 2000/01: 14 clubes
- 2001/02 a 2007/08: 12 clubes
- 2008/09: 11 clubes
- 2009/10 a 2013/14: 12 clubes
- 2014/15 a 2019/20: 10 clubes
- 2020/21 a 2021/22: 12 clubes
- 2022/23: 11 clubes
- 2023/24 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1992/93 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1992/93 a 2018/19: Prva Liga da Macedônia
- 2019/20 a 2025/26: Prva Liga da Macedônia do Norte

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1993/94: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2001/02: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014/15: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015/16: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 30 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 5 temporadas
- pontos, confronto direto, saldo de gols: 3 temporadas
- jogo único; empate, jogo extra: 1 temporadas
- pontos, número de vitórias, saldo de gols: 1 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1993/94: punições: Ljuboten -3 pontos; Borec -3 pontos
- 1994/95: punições: Kozhuf -3 pontos
- 1996/97: punições: Vardar -3 pontos
- 2003/04: punições: Bregalnica Delčevo -3 pontos
- 2004/05: punições: Cementarnica 55 -3 pontos
- 2009/10: punições: Vardar -3 pontos; Horizont Turnovo -3 pontos; pontos oficiais: Makedonija G.P., 0 (excluído em 2009/10: perdeu todos os pontos das rodadas 1 a 11 (RSSSF, fyrom2010.html: "they forfeited all their points gained in rounds 1-11"; a tabela da Wikipédia dá os pontos de campo); os jogos continuam valendo para os adversários); Sloga Jugomagnat, 0 (excluído em 2009/10: perdeu todos os pontos das rodadas 1 a 11 (RSSSF, fyrom2010.html: "they forfeited all their points gained in rounds 1-11"; a tabela da Wikipédia dá os pontos de campo); os jogos continuam valendo para os adversários)
- 2010/11: punições: Vardar -3 pontos; o Vardar caiu em campo (11º) e ficou na 1ª divisão com a vaga do Miravci, comprada por fusão (RSSSF, fyrom2011.html); sem a marca de rebaixado (decisão do Guilherme de 24/12/2026)
- 2012/13: punições: Shkëndija -3 pontos
- 2019/20: sem campeão, como na RSSSF (fyromchamp.html: "season not finished"; nmkd2020.html: "table at abandonment", descrita como "frozen" em 26/06/2020); segundo a Wikipédia (o artigo da temporada, a lista de campeões e o da liga), a federação deu o título ao Vardar; o Sileks foi à Liga dos Campeões, porque o Vardar não tinha a licença da UEFA (RSSSF)
- 2024/25: punições: Gostivari -18 pontos; Voska Sport -18 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Vardar: 11
- Shkëndija: 5
- Rabotnički: 4
- Sileks: 3
- Sloga Jugomagnat: 3
- Pobeda (1941): 2
- Struga: 2
- Makedonija G.P.: 1
- Renova: 1
- Shkupi: 1
- Sem campeão: 2019/20

**Rebaixamentos:** 76 no total; quem mais caiu: Makedonija G.P. (6), Pelister (6), Bregalnica Štip (4), Belasica (4), Skopje (4).

**Punições em pontos:**

- 1993/94: Ljuboten -3
- 1993/94: Borec -3
- 1994/95: Kozhuf -3
- 1996/97: Vardar -3
- 2003/04: Bregalnica Delčevo -3
- 2004/05: Cementarnica 55 -3
- 2009/10: Vardar -3
- 2009/10: Horizont Turnovo -3
- 2010/11: Vardar -3
- 2012/13: Shkëndija -3
- 2024/25: Gostivari -18
- 2024/25: Voska Sport -18

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mkd-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1997/98 · Bregalnica Štip:** tirado do campeonato depois da 19ª rodada por não ter ido ao jogo com o Sloga Jugomagnat, com os jogos desde a 14ª rodada anulados (RSSSF, fyrom98.html: "Bregalnica removed from the championship"; a RSSSF e a Wikipédia o marcam como rebaixado)
- **2009/10 · Makedonija G.P.:** excluído da liga em 2009/10 (RSSSF, fyrom2010.html: "due to their refusal to honour two consecutive matches, Sloga and Makedonija were disqualified from the league"; Wikipédia: "suspended and expelled from Prva Liga")
- **2009/10 · Sloga Jugomagnat:** excluído da liga em 2009/10 (RSSSF, fyrom2010.html: "due to their refusal to honour two consecutive matches, Sloga and Makedonija were disqualified from the league"; Wikipédia: "suspended and expelled from Prva Liga")
- **2009/10 · Pobeda (1941):** excluído depois da 28ª rodada, com todos os resultados anulados (RSSSF, fyrom2010.html: "Pobeda were excluded after round 28; all results were annulled"), e extinto em 2010 (Wikipédia: o artigo FK Pobeda (1941–2010))
- **2024/25 · Gostivari:** abandonou o campeonato depois de deixar o campo, com 18 pontos descontados, e foi banido da temporada 2025/26 (RSSSF, nmkd2025.html: "withdrew after walking off ... they are banned from the 2025/26 season and will have to restart at the lowest league level in 2026/27")
- **2024/25 · Voska Sport:** abandonou o campeonato depois de deixar o campo, com 18 pontos descontados, e foi banido da temporada 2025/26 (RSSSF, nmkd2025.html: "withdrew after walking off ... they are banned from the 2025/26 season and will have to restart at the lowest league level in 2026/27")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1993/94:** a matriz da Wikipédia dá ao Sileks 55 gols pró e ao Borec 42 contra; as duas tabelas publicadas (iguais entre si, e com a soma dos gols fechando) dão 56 e 43: um gol a mais num jogo entre os dois, sem 3ª fonte jogo a jogo (a RSSSF só tem a tabela). A classificação fica com os números publicados
- **1995/96:** as duas tabelas publicadas diferem entre si nos gols (Sileks, Pobeda, Makedonija G.P., Tikvesh, Rudar Probištip e Osogovo) e diferem da matriz da Wikipédia: nas tabelas, o Pobeda tem 2 vitórias a menos e 2 empates a mais, e o Sloga Jugomagnat e o Tikvesh, 1 derrota a menos e 1 empate a mais; sem 3ª fonte jogo a jogo (a RSSSF só tem a tabela). A classificação fica com os números publicados (os da Wikipédia para o Pobeda e o Tikvesh, cujas vitórias, empates e derrotas as duas tabelas dão iguais)
- **1997/98:** o Borec (28-30) e o Cementarnica 55 (28-32) têm nas duas tabelas um gol a mais que nos jogos (27-30 e 28-31), em que a matriz e as rodadas da RSSSF concordam (Cementarnica 3-0 Borec na 2ª rodada; a tabela da RSSSF marca os dois números com dúvida, "[28-31?]" e "[29-32?]"): a classificação fica com os números publicados
- **2008/09:** o Bashkimi (1947) foi dissolvido antes do início (RSSSF, fyrom09.html: "Baškimi (Kumanovo) were dissolved"): a liga teve 11 clubes, em três turnos (30 jogos cada)
- **2010/11:** o Vardar caiu em campo (11º; RSSSF: "Relegated") e ficou na 1ª divisão com a vaga do Miravci, que subiu da 2ª e a vendeu por uma fusão (RSSSF, fyrom2011.html: "Miravci sold their place to Vardar through a complicated merger procedure"); fica sem a marca de rebaixado, com a observação na linha dele (fusão não é queda: D-18, regra PE-T5; decisão do Guilherme de 24/12/2026)
- **2019/20:** temporada parada depois da 23ª rodada (de 36) pela covid-19 e encerrada em 04/06/2020, sem campeão (RSSSF) e sem rebaixamento; segundo a Wikipédia, a federação deu o título ao Vardar (12 títulos na Wikipédia, 11 na RSSSF); fica como na RSSSF (escopo A, Guilherme, 23/12/2026)
- **2025/26:** a liga de 2026/27 tem 10 clubes: caíram o 10º, o 11º e o 12º (Makedonija G.P., Rabotnički e Shkupi) e os dois que perderam a barragem (Pelister e AP Brera Strumica; RSSSF, nmkd2026.html: "AP Brera (Strumica) and Pelister (Bitola) relegated")

## 8. O que não deu para coletar

- **Datas e rodadas de 1992/93 a 1996/97:** o ogol vem vazio, a RSSSF só tem a tabela final e a Wikipédia só a matriz. Em 1997/98, a RSSSF dá a data de 12 das 26 rodadas; em 2002/03, as rodadas 23 a 25 vêm com data fora da sequência (antes da 22ª) e ficam sem data. Hora só nos jogos do ogol.
- **Autores dos gols:** a RSSSF só os tem de 2000/01 a 2014/15 (em 2013/14 e 2014/15, em parte); a ESPN e o football-data não têm a liga. Sem cartões.
- **1993/94, 1995/96 e 1997/98:** a matriz não fecha com as tabelas em alguns clubes (um gol, ou empates e vitórias em 1995/96), sem 3ª fonte jogo a jogo: ficam os números publicados.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas nem rodadas de 1992/93 a 1996/97: o ogol vem vazio até 2004/05, a RSSSF só tem a tabela final e a Wikipédia só a matriz. Em 1997/98, só 12 das 26 rodadas têm data. Em 2002/03, as rodadas 23 a 25 ficam sem data, porque a RSSSF as dá fora da sequência. Hora só nos jogos do ogol, na hora local (a de Brasília convertida). O ogol de 2009/10 e 2010/11 vem sem hora. Em 2005/06 e em quase toda a de 2006/07 também não há hora: a que o ogol dá cai depois da meia-noite local, que é a hora do jogo sem horário. Nesses jogos a data do ogol é a da véspera: fica o dia seguinte, o da RSSSF, nos 181 de 2005/06 e nos 167 de 2006/07 em que a página o dá (DIA_SEGUINTE_RSSSF, 25/12/2026). Autores dos gols só de 2000/01 a 2014/15, pelas rodadas da RSSSF; em 2013/14 e 2014/15, só em parte. Sem cartões: a ESPN e o football-data não têm a liga.
- 1993/94, 1995/96 e 1997/98: em alguns clubes, a matriz não fecha com as tabelas (um gol; em 1995/96, vitórias e empates). Não há 3ª fonte jogo a jogo (a RSSSF só tem as tabelas até 1996/97, e em 1997/98 as rodadas dela concordam com a matriz), então ficam os números publicados. 2010/11: o Vardar caiu em campo e ficou com a vaga do Miravci, comprada por fusão; fica sem a marca de rebaixado, com a observação na linha dele (D-18, regra PE-T5; decisão do Guilherme, 24/12/2026).
- Fora do escopo (decisão do Guilherme, 23/12/2026): o campeonato macedônio de antes da independência (a liga da república iugoslava), as barragens com a 2ª divisão e 2026/27. Os jogos anulados de 1997/98 (Bregalnica Štip, da 14ª rodada em diante) e de 2009/10 (Pobeda, e as rodadas 12 e 13 do Makedonija G.P. e do Sloga Jugomagnat) ficam fora, como na tabela oficial.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2005/06, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF, que votam, dão a data que falta e os autores. Antes de 2005/06, e também em 2014/15 (o ogol só tem as rodadas 1 a 18) e em 2015/16 (três turnos mais os grupos), a base é a matriz, com a rodada, a data, o 3º placar e os autores das rodadas da RSSSF (casar_rsssf). Pontos: 2 até 1993/94 e 3 desde 1994/95. A barragem 14º x 15º de 1993/94 vem da ficha (montar_barragem). 2019/20 fica interrompida e sem campeão, como na RSSSF.
- O ogol foi corrigido em seis pontos: os mandos trocados nas rodadas 19 e 20 de 2018/19 (10 jogos; a RSSSF da mesma rodada e a matriz concordam, e a trava não via isso porque o mando não muda a tabela); 5 cópias da 19ª rodada de 2016/17, sem fase, que ficam fora; a data da 27ª rodada de 2015/16; o Milano posto na página do FK Kumanovo de 2007/08 a 2009/10; as datas de 2010/11 ("0000-00-00"), que vêm da RSSSF; e os 22 jogos "ANU" do Renova em 2022/23, que desistiu antes do início e ficam fora.
- Excluídos: o Bregalnica Štip em 1997/98; o Makedonija G.P. e o Sloga Jugomagnat em 2009/10 (0 ponto, como na RSSSF; o Milano em 9º); e o Pobeda (1941) em 2009/10 (no fim da classificação, sem números). Não caíram (D-18): os quatro excluídos, mais o Gostivari e o Voska Sport em 2024/25. Identidade 1 (23/12/2026): 47 artigos. O Pobeda (1941) e o Pobeda, e o Bashkimi (1947) e o Bashkimi, ficam separados pela temporada (o ogol usa um código só para cada par). Vardar, Pelister, Rabotnički e Teteks têm a chave do clubes_yug.py.
- Para conferir (25/12/2026): os 4 jogos de 15/03/2026 estão às 10:00 pelo ogol, que dá 06:00 de Brasília, fora do padrão das outras rodadas. O transfermarkt dá Struga x Makedonija G.P. em 14/03 às 12:00, Vardar x AP Brera Strumica em 14/03 às 14:30, Tikvesh x Shkupi às 12:00 e Shkëndija x Arsimi às 14:30. Fica o ogol, com a observação em cada jogo (OBS_OGOL), porque falta uma 3ª fonte.
- Parecer de 26/12/2026. Item 3 (D-74): em 2001/02 os grupos do título e de rebaixamento levam só o confronto direto da fase regular. A classificação traz os números publicados dos grupos (20 jogos, ajuste 0; ULTIMA_FASE). Item 4: 13 W.O. da matriz de 1992/93 a 1998/99 com "awd" e o placar de campo na observação.

## 10. Arquivos

- Código: `coleta/mkd-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_mkd.py`.
- Fontes baixadas: `data/coleta/mkd-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-mkd-1/`.
- Pacote: `data/coleta/mkd-1/pacote/`; relatório: `docs/coleta/mkd-1.md`.
- Refazer do zero: `python coleta/mkd-1/baixar.py ...` (ver o docstring), `python coleta/mkd-1/importar.py`, `python coleta/comum-europa/testar_carga.py mkd-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

