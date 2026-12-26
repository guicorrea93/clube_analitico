# Campeonato Bósnio (`bih-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/bih-1/pacote/` e do importador `coleta/bih-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/bih-1.md`.

## 1. O que temos

- **Edições:** 32, de 1994/95 a 2025/26.
- **Jogos:** 7379; **gols:** 18869; **gols com autor:** 22 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 61; **artilheiros:** 29 temporadas com artilheiro (31 linhas, com empates).
- **Classificação final:** 32 temporadas; **rodada a rodada:** 30 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1056 linhas, de 64 tabelas.
- **Observação da competição:** Os títulos nacionais reconhecidos pela federação (N/FSBiH) e pela RSSSF, desde 1994/95: a liga da NSBiH (bosníaca) até 1999/00, com o play-off do título com os clubes croatas em 1997/98 e 1999/00; a Premijer Liga da Federação (bosníacos e croatas) em 2000/01 e 2001/02; e a Premijer Liga nacional, com os clubes da Republika Srpska, desde 2002/03.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-bosnia"): base dos jogos desde 2002/03, com data, hora (convertida do horário de Brasília para a hora local) e rodada (2000/01 e 2001/02 vêm vazias; antes, não há edição); calendários em `data/cache/ogol-bih-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1995/96 a 2001/02; depois, conferência jogo a jogo), os quadros de resultados com data (1994/95 e os grupos do play-off de 1999/00), as fichas (o play-off de 1997/98 e a final de 1999/00, com autores dos gols, estádio, público e árbitro), as tabelas (ordem oficial, punições, notas) e os artilheiros (a ficha do artigo e a tabela "Top goalscorers");
- RSSSF: a página de cada temporada (tablesb/bih95.html a bih09.html, bih2010.html a bih2026.html): as tabelas e os jogos rodada a rodada (de 1995/96 a 2001/02, a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas; desde 2002/03, voto na conferência do ogol e conferência das datas); a lista de campeões (bihchamp.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. 3 pontos por vitória em todas as temporadas.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 41 tabelas, confronto direto em 3, número de vitórias em 0).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 72 tabelas fecham com os jogos e 16 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1995/96, 2008/09.
- Temporadas com alguma tabela divergente: 1994/95, 1995/96, 1997/98, 2002/03, 2005/06, 2006/07, 2008/09, 2009/10, 2012/13, 2014/15, 2018/19.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1293 | 63% | 0% | 95% | 1% | 0% | 0% | 0% | 1% | 0.0 |
| 2000s | 2762 | 100% | 14% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2154 | 100% | 88% | 94% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1170 | 100% | 99% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1994/95: 22 clubes
- 1995/96 a 1996/97: 16 clubes
- 1997/98: 18 clubes
- 1998/99: 16 clubes
- 1999/00: 19 clubes
- 2000/01: 22 clubes
- 2001/02: 16 clubes
- 2002/03: 20 clubes
- 2003/04 a 2015/16: 16 clubes
- 2016/17 a 2024/25: 12 clubes
- 2025/26: 10 clubes

**Pontos por vitória:**

- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1994/95 a 1999/00: Primeira Liga da Bósnia e Herzegovina (NSBiH)
- 2000/01 a 2001/02: Premijer Liga da Bósnia e Herzegovina (Federação)
- 2002/03 a 2025/26: Premijer Liga da Bósnia e Herzegovina

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1994/95: Primeira fase (grupos, pontos_corridos); Rodada preliminar (mata_mata, jogo_unico); Grupo final (grupos, pontos_corridos)
- 1997/98: Liga (liga, pontos_corridos); Play-off do título (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1999/00: Liga (liga, pontos_corridos); Play-off do título (grupos, pontos_corridos); Final (mata_mata, ida_volta)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 32 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 4 temporadas
- pontos, confronto direto, saldo de gols: 3 temporadas
- jogo único; empate, jogo extra: 2 temporadas
- soma dos placares; empate, gols fora de casa: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1994/95: torneio curto em tempo de guerra, jogado em julho e agosto de 1994; liga da NSBiH, só com os clubes do território bosníaco (as ligas croata, da Herceg-Bosna, e sérvia, da Republika Srpska, eram à parte e ficam fora)
- 1995/96: liga da NSBiH, só com os clubes do território bosníaco (as ligas croata, da Herceg-Bosna, e sérvia, da Republika Srpska, eram à parte e ficam fora)
- 1996/97: liga da NSBiH, só com os clubes do território bosníaco (as ligas croata, da Herceg-Bosna, e sérvia, da Republika Srpska, eram à parte e ficam fora)
- 1997/98: liga da NSBiH, só com os clubes do território bosníaco (as ligas croata, da Herceg-Bosna, e sérvia, da Republika Srpska, eram à parte e ficam fora); o título saiu do play-off com os clubes croatas (sem os da Republika Srpska)
- 1998/99: liga da NSBiH, só com os clubes do território bosníaco (as ligas croata, da Herceg-Bosna, e sérvia, da Republika Srpska, eram à parte e ficam fora); o play-off do título com os clubes croatas foi cancelado (sem acordo sobre o estádio em Mostar) e a NSBiH proclamou campeão o 1º da liga (RSSSF, bihchamp.html)
- 1999/00: liga da NSBiH, só com os clubes do território bosníaco (as ligas croata, da Herceg-Bosna, e sérvia, da Republika Srpska, eram à parte e ficam fora); o título saiu do play-off com os clubes croatas (o Brotnjo, campeão, não jogou a liga bosníaca)
- 2000/01: Premijer Liga da Federação da Bósnia e Herzegovina (clubes bosníacos e croatas); os da Republika Srpska não quiseram jogar (RSSSF)
- 2001/02: Premijer Liga da Federação da Bósnia e Herzegovina (clubes bosníacos e croatas); os da Republika Srpska não quiseram jogar (RSSSF)
- 2004/05: punições: Borac Banja Luka -1 pontos
- 2006/07: punições: Zrinjski Mostar -1 pontos
- 2013/14: punições: Slavija Sarajevo -3 pontos
- 2019/20: punições: Čelik Zenica -3 pontos
- 2021/22: punições: Velež Mostar -3 pontos
- 2023/24: punições: Sarajevo -3 pontos
- 2024/25: punições: Sloboda Tuzla -3 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Zrinjski Mostar: 9
- Željezničar Sarajevo: 6
- Sarajevo: 5
- Borac Banja Luka: 4
- Čelik Zenica: 3
- Široki Brijeg: 2
- Brotnjo: 1
- Leotar: 1
- Modriča: 1

**Rebaixamentos:** 82 no total; quem mais caiu: Olimpik (5), Travnik (4), Budućnost Banovići (4), Borac Banja Luka (4), Rudar Prijedor (4).

**Punições em pontos:**

- 2004/05: Borac Banja Luka -1
- 2006/07: Zrinjski Mostar -1
- 2013/14: Slavija Sarajevo -3
- 2019/20: Čelik Zenica -3
- 2021/22: Velež Mostar -3
- 2023/24: Sarajevo -3
- 2024/25: Sloboda Tuzla -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bih-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1994/95 · Bosna Visoko:** torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- **1994/95 · Slaven Živinice:** torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- **1994/95 · Rudar Zenica:** torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- **1994/95 · Natron Maglaj:** torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- **1994/95 · Budućnost Banovići:** torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- **1994/95 · Vrbanjuša Sarajevo:** torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- **1994/95 · Usora Žabljak:** torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- **2020/21 · Mladost Doboj Kakanj:** licença negada para 2021/22, 9º colocado (RSSSF, bih2021.html: "Mladost and Krupa failed to obtain a license for the 2021/22 season; because of that, Radnik were reprieved from relegation")
- **2020/21 · Krupa:** licença negada para 2021/22, 10º colocado (RSSSF, bih2021.html: "Mladost and Krupa failed to obtain a license for the 2021/22 season")

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **2020/21 · Radnik Bijeljina:** ficou na liga porque o Mladost e o Krupa não tiveram a licença (RSSSF, bih2021.html: "Radnik were reprieved from relegation")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1994/95:** a liga de 1995/96 foi formada com 16 clubes; os 7 de 1994/95 que não estão nela (Bosna Visoko, Slaven Živinice, Rudar Zenica, Natron Maglaj, Budućnost Banovići, Vrbanjuša Sarajevo e Usora Žabljak) ficam como não rebaixados (D-18): foi um torneio de guerra, e nenhuma fonte dá queda em campo (decisão do Guilherme de 24/12/2026; antes, ficavam como rebaixados pela regra de quem não está na seguinte) / os grupos regionais (e o grupo final, em Zenica) foram jogados numa cidade só; o mando dos quadros da Wikipédia e o da RSSSF diferem em 17 jogos: fica o da Wikipédia, que dá as datas
- **1995/96:** a matriz da Wikipédia e as rodadas da RSSSF (240 jogos) dão os mesmos placares, mas as duas tabelas publicadas (iguais entre si) diferem deles nos gols de 7 clubes (de 1 a 2 gols; as vitórias, os empates e as derrotas batem): a classificação fica com os números publicados
- **1997/98:** a tabela da Wikipédia e a da RSSSF dão ao Jedinstvo Bihać 30 gols pró, e os jogos (a matriz e as rodadas da RSSSF) dão 39; com 30, a soma dos gols pró da tabela (624) não fecha com a dos gols contra (633): é erro de digitação das tabelas, e ficam os números dos jogos / a tabela da RSSSF dos grupos do play-off dá 3 jogos a cada clube, com 2 jogados (turno único entre 3): a da Wikipédia fecha com os jogos / a final foi no Koševo, o estádio do Sarajevo: a ficha da Wikipédia dá o Sarajevo como mandante, e a RSSSF escreve "Zeljeznicar - Sarajevo"
- **1998/99:** a RSSSF dá o Zenica (14º) como rebaixado, e ele está em 1999/00 com o nome de Đerzelez (Wikipédia: o artigo "NK Zenica" redireciona para "NK Đerzelez"; pela identidade 1, o mesmo clube); a Wikipédia não o marca como rebaixado / play-off do título com os clubes croatas cancelado: a NSBiH proclamou campeão o Sarajevo, 1º da liga (RSSSF, bihchamp.html: "as the 'Muslim'/Croat playoff was cancelled, NSBiH proclaimed the winners of their regular season as champions")
- **1999/00:** o grupo B do play-off terminou com Brotnjo, Jedinstvo Bihać e Sarajevo com 12 pontos: a Wikipédia os ordena pela tabela do confronto direto entre os três ("Head-to-head table"), que nenhum critério calculado reproduz
- **2018/19:** a tabela da Wikipédia dá ao Široki Brijeg 40 gols pró (os jogos e a RSSSF, 37) e ao Radnik Bijeljina 25 contra (26): a soma dos gols da tabela não fecha (442 pró, 438 contra); a da RSSSF fecha com os jogos
- **2019/20:** caíram os dois últimos, Čelik e Zvijezda 09, mesmo com a temporada interrompida (Klix.ba, 01/06/2020, citado na Wikipédia: "Čelik i Zvijezda ispadaju"); a Wikipédia marca só o Zvijezda 09 como rebaixado porque o Čelik, depois, foi excluído da Prva Liga FBiH (13/07/2020) e foi para a liga cantonal

## 8. O que não deu para coletar

- **Datas de 1997/98 e 1998/99** (a liga): a RSSSF dá as rodadas sem data e a Wikipédia não as tem; em 2000/01, 13 jogos sem data. Sem hora antes de 2002/03 (fora as fichas do play-off).
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga, e a RSSSF quase não traz autores; só os das fichas do play-off de 1997/98 e 1999/00.
- **Artilheiros de 1994/95, 1998/99 e 1999/00** (os artigos não têm) e o clube dos de 2000/01 e 2001/02 (só a ficha do artigo, sem a tabela).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas na liga de 1997/98 e 1998/99: o ogol não tem os jogos antes de 2002/03, e a RSSSF dá as rodadas sem data. Também ficam sem data 12 jogos de 2000/01 e a rodada preliminar de 1994/95. Os 11 jogos da 41ª rodada de 2000/01 ("[Jun 9,10]") levam "data entre ... (a página dá só o intervalo)" (D-228). Nas rodadas 24 e 29 de 2002/03 ("[Mar 15,16]" e "[Apr 19,20]"), os 20 jogos ficam com o dia do ogol (1º dia do intervalo), com "(...; dia do ogol)" (D-245, 26/12/2026). O Jedinstvo x Đerzelez de 2000/01 fica em 20/09/2000, com "data incerta (a página: 20/09?)" (D-246). Sem autores dos gols e cartões: a ESPN e o football-data não têm a liga, e só as fichas do play-off de 1997/98 e 1999/00 trazem autores.
- 1995/96: a matriz da Wikipédia e as rodadas da RSSSF dão os mesmos placares, mas não fecham com as tabelas publicadas (iguais entre si) nos gols de 7 clubes; ficam os números publicados. 1994/95: a RSSSF inverte o mando de 17 jogos e dá outro placar a Natron x Sloboda (3-1 para o Sloboda, contra 3-4 na Wikipédia); fica a Wikipédia, que dá as datas.
- Artilheiros: faltam os de 1994/95, 1998/99 e 1999/00, que os artigos não têm (a lista "Topscorers" da RSSSF bih00.html é a da liga da Republika Srpska). Falta também o clube do de 2001/02, Ivica Huljev, que só aparece na ficha do artigo. O clube do de 2000/01, Dželaludin Muharemović (Željezničar Sarajevo), vem do texto do artigo e da RSSSF bih01.html (ARTILHEIRO_CLUBE, 25/12/2026).
- Fora do escopo (decisão do Guilherme, 22/12/2026): as ligas da Herceg-Bosna e da Republika Srpska (1993/94 a 2001/02, sem os jogos nas fontes), o play-off da Intertoto de 1999/00, as barragens com a 2ª divisão e 2026/27.
- Sem hora de 2002/03 a 2007/08: o ogol só tem a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília). Depois, a hora local, convertida do horário de Brasília.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2002/03, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF (voto e datas). De 1995/96 a 2001/02, a base é a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf: 8 placares trocados). 1994/95 vem dos quadros de resultados da Wikipédia (montar_1995). Em 1997/98 e 1999/00, a liga e depois o play-off do título com os croatas (montar_playoff): o campeão e o vice saem da final, e a classificação soma a liga e o play-off. 3 pontos por vitória em todas as temporadas.
- Correções no ogol. Clube trocado (OGOL_CLUBE_ERRADO): o "Novi Travnik" de 2003/04 a 2007/08 é o NK Travnik, e o "Rudar Ugljevik" de 2009/10 é o Rudar Prijedor. 3 datas de jogos marcados no dia de outra rodada (2003/04 e 2007/08). 2 placares, pela matriz e pela RSSSF: Žepče 4-0 Jedinstvo (2002/03) e Čelik 0-1 Modriča (2006/07). 9 datas de 2021/22 com o ano errado. 2019/20 foi interrompida (22 de 33 rodadas): o Sarajevo foi declarado campeão e o Čelik e o Zvijezda 09 caíram (QUEDA_NA_INTERROMPIDA).
- Identidade 1 (22/12/2026): o NK Zenica (ZSK) junto com o NK Đerzelez, o FK Olimpic com o FK Olimpik e o Alfa Modriča com o FK Modriča. Exceção: o Drina Zvornik (Živinice) dos anos 1990 fica separado do FK Drina Zvornik. 7 clubes sem artigo em inglês têm chave própria. 1994/95: os 7 clubes que não estão na liga de 1995/96 ficam como não rebaixados (D-18): foi um torneio de guerra, e nenhuma fonte dá queda em campo (decisão do Guilherme, 24/12/2026).
- Parecer de 26/12/2026. Item 1: não caíram o Mladost Doboj Kakanj e o Krupa em 2020/21 (licença negada, RSSSF bih2021.html); o Radnik, 11º, fica "rebaixado em campo, readmitido". Item 2: exceções da trava "pontos fora de ordem" em EXCECOES_ORDEM (o grupo final de 1994/95 e os play-offs do título de 1997/98 e 1999/00). D-247: os 14 eliminados na 1ª fase de 1994/95 (grupos de 6 e de 4) pelos pontos por jogo. Nomes de época pela função comum (epocas.py).

## 10. Arquivos

- Código: `coleta/bih-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_bih.py`.
- Fontes baixadas: `data/coleta/bih-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-bih-1/`.
- Pacote: `data/coleta/bih-1/pacote/`; relatório: `docs/coleta/bih-1.md`.
- Refazer do zero: `python coleta/bih-1/baixar.py ...` (ver o docstring), `python coleta/bih-1/importar.py`, `python coleta/comum-europa/testar_carga.py bih-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

