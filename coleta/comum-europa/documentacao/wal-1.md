# Campeonato Galês (`wal-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/wal-1/pacote/` e do importador `coleta/wal-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/wal-1.md`.

## 1. O que temos

- **Edições:** 34, de 1992/93 a 2025/26.
- **Jogos:** 8963; **gols:** 28192; **gols com autor:** 11603 (41%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 44; **artilheiros:** 0 temporadas com artilheiro (0 linhas, com empates).
- **Classificação final:** 34 temporadas; **rodada a rodada:** 13 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1270 linhas, de 68 tabelas.
- **Observação da competição:** A liga nacional do País de Gales desde 1992/93: League of Wales (até 2001/02), Welsh Premier League (2002/03 a 2018/19) e Cymru Premier (desde 2019/20). Os 34 títulos da RSSSF; desde 2010/11, a fase regular e o split (grupo do título e grupo de rebaixamento, com os pontos acumulados), sem os play-offs de vaga europeia.

## 2. Fontes e regras

**Fontes:**

- Wikipédia (en): a matriz de resultados de cada temporada (desde 2010/11, a da fase regular e as dos dois grupos do split; em 2019/20 só a da fase regular), base dos jogos; a tabela da temporada (ordem oficial, ajustes, notas; desde 2010/11 com os pontos acumulados, os 6 primeiros no grupo do título);
- ogol (zerozero: "liga-pais-de-gales/248"): data, hora, rodada e o código dos jogos de 1993/94 e desde 1999/00 (as edições de 1994/95 a 1998/99 vêm vazias e a de 1992/93 sem datas), casados pelo par e pelo placar em cada fase; calendários em `data/cache/ogol-wal-1/`; a 2026/27, para saber quem caiu em 2025/26;
- RSSSF (tablesw): as tabelas de cada temporada (desde 2010/11 a da fase regular e as do split, acumuladas); as rodadas de 1998/99 a 2024/25 (em 2010/11 só as 12 primeiras; a data, a rodada, os autores dos gols, sobretudo de 1999/2000 a 2004/05, e o 3º placar); os jogos por data de 1995/96 (com o público); a matriz de 1997/98; a lista de campeões (walchamp.html);
- ESPN ("wal.1"): os autores dos gols de 2010/11 a 2024/25 (a ESPN não tem 2025/26), nos jogos que ela tem (2540 casados pelo dia, pelo par e pelo placar; 196 sem os gols fechando com o placar ficam sem autores).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF) é comparada com a tabela calculada dos jogos, fase a fase (as do split com os jogos da fase regular). Placar da matriz diferente do ogol ou da RSSSF: fica o que fecha melhor com as tabelas da fase; no empate, o das duas outras fontes quando concordam. O mando da matriz só muda quando o ogol e a RSSSF concordam com a outra casa. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18). 3 pontos por vitória em todas as temporadas.

**Desempate:** pontos, saldo de gols, gols marcados (a ordem oficial reproduzida em 34 das 34 temporadas; em 2019/20 a média de pontos por jogo).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 105 tabelas fecham com os jogos e 13 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1998/99, 1999/00.
- Temporadas com alguma tabela divergente: 1992/93, 1993/94, 1994/95, 1995/96, 1998/99, 1999/00, 2001/02, 2004/05, 2011/12, 2012/13.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2938 | 44% | 13% | 33% | 0% | 13% | 0% | 0% | 1% | 0.0 |
| 2000s | 2992 | 100% | 70% | 100% | 0% | 0% | 0% | 0% | 34% | 0.0 |
| 2010s | 1881 | 100% | 98% | 97% | 0% | 0% | 0% | 0% | 93% | 0.0 |
| 2020s | 1152 | 100% | 98% | 100% | 0% | 0% | 0% | 0% | 83% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992/93 a 1994/95: 20 clubes
- 1995/96 a 1996/97: 21 clubes
- 1997/98: 20 clubes
- 1998/99: 17 clubes
- 1999/00 a 2002/03: 18 clubes
- 2003/04: 17 clubes
- 2004/05 a 2005/06: 18 clubes
- 2006/07: 17 clubes
- 2007/08 a 2009/10: 18 clubes
- 2010/11 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1992/93 a 2025/26: 3

**Nome oficial:**

- 1992/93 a 2001/02: League of Wales
- 2002/03 a 2018/19: Welsh Premier League
- 2019/20 a 2025/26: Cymru Premier

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 2010/11: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2011/12: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2012/13: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2013/14: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2014/15: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2015/16: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2019/20: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2020/21: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2021/22: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2022/23: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2023/24: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024/25: Primeira fase (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025/26: Primeira fase (liga, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 34 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 30 temporadas
- média de pontos por jogo (temporada interrompida), pontos, saldo de gols; pontos acumulados com a fase regular: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1992/93: punições: Mold Alexandra -3 pontos
- 1999/00: punições: Conwy Borough -3 pontos; Inter Cardiff -1 ponto
- 2004/05: punições: Afan Lido -3 pontos
- 2005/06: punições: Cardiff Grange Harlequins -1 ponto; Cwmbrân Town -13 pontos; Newtown -5 pontos
- 2006/07: punições: Porthmadog -3 pontos
- 2008/09: punições: Caernarfon Town -3 pontos
- 2009/10: a liga foi reduzida a 12 clubes para 2010/11: caíram os 5 últimos e o Rhyl (6º), sem a licença (RSSSF, wal2010.html)
- 2011/12: punições: Aberystwyth Town -1 ponto; Newtown -3 pontos; ninguém caiu em campo: o Neath foi rebaixado pela licença e só um clube da 2ª divisão podia subir (RSSSF, wal2012.html: "no clubs relegated as Neath were demoted for failing to obtain a FAW license")
- 2012/13: punições: Connah's Quay Nomads -1 ponto
- 2013/14: punições: Aberystwyth Town -3 pontos; Airbus UK Broughton -1 ponto
- 2018/19: punições: Carmarthen Town -3 pontos
- 2020/21: ninguém caiu: as duas ligas da 2ª divisão foram canceladas pela covid (RSSSF, wal2021.html: "no clubs will be relegated at the end of the season")
- 2021/22: punições: Connah's Quay Nomads -18 pontos
- 2022/23: punições: Airbus UK Broughton -6 pontos; Penybont -6 pontos
- 2023/24: punições: Cardiff Met -3 pontos; Penybont -6 pontos; Pontypridd United -9 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- The New Saints: 18
- Barry Town United: 7
- Bangor City: 3
- Rhyl: 2
- Connah's Quay Nomads: 2
- Cwmbrân Town: 1
- Llanelli Town: 1

**Rebaixamentos:** 52 no total; quem mais caiu: Llanelli Town (4), Afan Lido (3), Cefn Druids (3), Airbus UK Broughton (3), Briton Ferry Athletic (2).

**Punições em pontos:**

- 1992/93: Mold Alexandra -3
- 1999/00: Conwy Borough -3
- 1999/00: Inter Cardiff -1
- 2004/05: Afan Lido -3
- 2005/06: Cardiff Grange Harlequins -1
- 2005/06: Cwmbrân Town -13
- 2005/06: Newtown -5
- 2006/07: Porthmadog -3
- 2008/09: Caernarfon Town -3
- 2011/12: Aberystwyth Town -1
- 2011/12: Newtown -3
- 2012/13: Connah's Quay Nomads -1
- 2013/14: Aberystwyth Town -3
- 2013/14: Airbus UK Broughton -1
- 2018/19: Carmarthen Town -3
- 2021/22: Connah's Quay Nomads -18
- 2022/23: Airbus UK Broughton -6
- 2022/23: Penybont -6
- 2023/24: Cardiff Met -3
- 2023/24: Penybont -6
- 2023/24: Pontypridd United -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/wal-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1996/97 · Ton Pentre:** 18º, fora da zona de rebaixamento, decidiu jogar a 2ª divisão (RSSSF, wal97.html: "Ton Pentre have decided to play in Division 2 South from next season"): desistência, não queda em campo (D-18)
- **1997/98 · Ebbw Vale:** 3º, foi excluído antes da temporada seguinte por dificuldades financeiras e fechou (Wikipédia, 1998–99 League of Wales: "were expelled from the league before the season began due to financial difficulties, and promptly went out of business"; RSSSF, wal99.html: "Ebbw Vale withdrew just before the start of the season"): exclusão, não queda em campo (D-18)
- **1999/00 · Inter Cardiff:** 16º, fora da zona de rebaixamento, fundiu-se em 2000 com o time da UWIC no UWIC Inter Cardiff, que jogou 2000/01 (Wikipédia, Inter Cardiff F.C.: "In 2000, Inter Cardiff merged with ... UWIC to form UWIC Inter Cardiff F.C."): fusão, não queda em campo (D-18)
- **2002/03 · Oswestry Town:** 16º, fora da zona de rebaixamento, fundiu-se com o TNS (RSSSF, wal03.html: "TNS (Llansantffraid) and Oswestry Town merged into TNS (Llansantffraid) for 2003/04"): fusão, não queda em campo (D-18)
- **2009/10 · Rhyl:** 6º, não recebeu a licença da federação para a liga reduzida a 12 clubes (RSSSF, wal2010.html: "Rhyl ... had their licence applications rejected and Rhyl were relegated along with the bottom-5 of the league"): exclusão pela licença, não queda em campo (D-18)
- **2011/12 · Neath:** 3º, rebaixado por não obter a licença da federação (RSSSF, wal2012.html: "Neath demoted for failing to obtain a FAW license"): exclusão pela licença, não queda em campo (D-18)
- **2015/16 · Port Talbot Town:** 10º, rebaixado por não obter a licença para 2016/17 (RSSSF, wal2016.html: "Port Talbot Town are relegated after failing to obtain a license for 2016/17; because of this, Rhyl remain at the top level"): exclusão pela licença, não queda em campo (D-18)
- **2017/18 · Bangor City:** 2º, não recebeu a licença para 2018/19 (RSSSF, wal2018.html: "Bangor City were denied a first level license for 2018/19"): exclusão pela licença, não queda em campo (D-18)
- **1993/94 · Haverfordwest County:** 16º, saiu para a Welsh Division One por conta própria (Wikipédia, 1993–94 League of Wales: "Resigned for Welsh Division One", a marca do 16º; a RSSSF, wal94.html, não dá a zona): desistência, não queda em campo (D-18)
- **2012/13 · Llanelli Town:** 11º, liquidado depois de jogar todos os jogos, o que salvou o Afan Lido (RSSSF, wal2013.html: "on Apr 22, Llanelli were liquidated, after having played all their fixtures; due to this, Afan Lido escaped relegation"): não queda em campo (D-18)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1999/00:** Rhayader Town e Conwy United: as duas tabelas têm erros de digitação diferentes, e os jogos (o ogol, a RSSSF e a matriz concordam) fecham com o que as duas têm em comum: o Rhayader com 34-47 gols e 34 pontos (a RSSSF dá 36 pontos, que não fecham com 9 V e 7 E; a Wikipédia, 35-48 gols); o Conwy com 6 V, 5 E, 23 D, 33-97 gols e 20 pontos com os -3 (a RSSSF dá 6 V, 4 E e 24 D, que com os -3 dariam 19; a Wikipédia, 96 gols sofridos)

## 8. O que não deu para coletar

- **Datas de 1992/93, 1994/95, 1996/97 e 1997/98:** nenhuma fonte tem a data jogo a jogo (o ogol tem 1992/93 sem datas e com as rodadas R1 a R40 numa liga de 38 rodadas; as edições de 1994/95 a 1998/99 vêm vazias; a RSSSF só tem as tabelas e, em 1997/98, a matriz); esses jogos ficam só com o placar da matriz.
- **Rodadas antes de 1998/99:** só em 1993/94 (o ogol); 1995/96 tem a data e não a rodada.
- **2010/11 e 2025/26:** a RSSSF só tem 12 rodadas em 2010/11 e nenhuma em 2025/26; a data, a hora e a rodada são as do ogol.
- **Autores dos gols:** só onde a RSSSF os dá (sobretudo de 1999/2000 a 2004/05) e nos jogos que a ESPN tem (de 2010/11 a 2024/25); as fichas do ogol não foram baixadas.
- **Artilheiros, cartões, estádio, árbitro e o público (fora 1995/96):** não há fonte em lote.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas em 1992/93, 1994/95, 1996/97 e 1997/98, porque nenhuma fonte as tem. O ogol traz 1992/93 sem datas e com as rodadas R1 a R40 numa liga de 38 rodadas, e as edições de 1994/95 a 1998/99 vêm vazias; a RSSSF só tem as tabelas e, em 1997/98, a matriz. Esses jogos ficam só com o placar da matriz da Wikipédia. Antes de 1998/99, só 1993/94 tem rodada (pelo ogol). 1995/96 tem a data e o público da RSSSF, mas não a rodada. Em 1998/99, só 202 dos 272 jogos têm data, porque a RSSSF dá vários dias em 9 rodadas: 70 desses jogos levam 'data entre ... (a página dá só o intervalo)' na observação (D-228). Os 2 com a data com '?' na RSSSF ficam com o dia e 'data incerta (a página: 24/03?)' (D-246, 26/12/2026). A hora é a local do País de Gales, pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem contra uma; sem isso, a da ESPN (desde 2010/11), depois a do ogol, passada do horário de Brasília (PE-T1). 101 jogos ficaram com a hora da ESPN no lugar da do ogol, e 235 sem hora no ogol ganharam a da ESPN. De 1999/2000 a 2001/02, o ogol só tem a meia-noite que marca os jogos sem hora, e esses 935 jogos ficam sem hora.
- Os autores dos gols só aparecem onde a RSSSF os dá (sobretudo de 1999/2000 a 2004/05) e nos jogos que a ESPN tem, de 2010/11 a 2024/25, quando os gols dela fecham com o placar. 2025/26 fica sem autores. Não há fonte em lote para cartões, artilheiros, estádio e árbitro.
- Fora do escopo (decisão do Guilherme, 23/12/2026): os play-offs de vaga europeia (desde 2010/11), as barragens e promoções com a 2ª divisão, as ligas regionais de antes de 1992/93 e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- A base é a matriz da Wikipédia de cada temporada. O ogol (1993/94 e desde 1999/00) e a RSSSF são casados com ela par a par, fase a fase, com as funções casar, aplicar_externo e resolver_placares copiadas do mlt-1. Da RSSSF entram as rodadas de 1998/99 a 2024/25, os jogos por data de 1995/96 (lidos por jogos_por_data) e a matriz de 1997/98 (lida por cruzada), todos com o leitor coleta/wal-1/rsssf_wal.py. O placar diferente fica com quem fecha melhor com as tabelas, o que trocou 19 placares, 12 deles no Caersws de 1998/99. O mando da matriz só muda quando o ogol e a RSSSF concordam com a outra casa (5 jogos); com uma fonte só contra, fica o da matriz, com a observação. Os autores dos gols vêm da RSSSF e da ESPN. A vitória vale 3 pontos em todas as temporadas.
- Desde 2010/11 cada temporada tem a Primeira fase (22 rodadas) e o split em Grupo do título e Grupo de rebaixamento, com os jogos e os pontos acumulados da fase regular. A tabela da Wikipédia é a da temporada inteira, e os 6 primeiros formam o grupo do título. Em 2024/25 e 2025/26 a Wikipédia tem três tabelas, e o ogol numera as rodadas do split de 1 a 10, que o importador separa pela data. 2019/20 entra como INTERROMPIDA: os jogos do split vêm da RSSSF (a matriz não os tem), os não disputados saem e a classificação é pela média de pontos por jogo, com o Connah's Quay campeão e dois clubes rebaixados. Em 2011/12 e 2020/21 ninguém caiu.
- Correções com fonte. LINK_NOME devolve o Inter Cardiff de 1992/93, 1997/98 e 1998/99 ao seu artigo, porque a Wikipédia o liga ao artigo do UWIC. CORRIGE_RSSSF troca o Caernarfon pelo Carmarthen num jogo de 2003/04 e tira um jogo repetido de 2005/06. Do ogol, sai o Bala 4-0 Aberystwyth repetido em 2016/17 e fica sem data o Cefn Druids x Rhayader de 2000/01. Em 7 jogos fica a data da RSSSF onde o ogol repete a data de outra rodada. Não caíram (D-18): Ton Pentre 1996/97 (desistiu), Ebbw Vale 1997/98 (excluído e fechado), Inter Cardiff 1999/00 e Oswestry Town 2002/03 (fusões), e Rhyl 2009/10, Neath 2011/12, Port Talbot 2015/16 e Bangor City 2017/18 (sem a licença).
- Hora (PE-57, 25/12/2026): onde o ogol e a ESPN discordam sem uma 3ª fonte, fica a ESPN (101 jogos). De 2010/11 a 2015/16, o ogol bate com a ESPN em 88% a 95% dos jogos conferidos, com algumas diferenças grandes (ex.: em 2010/11, um jogo às 14:00 no ogol e às 19:30 na ESPN); vale conferir por amostra. Os jogos casados com a ESPN (mesmo dia, par e placar) têm "+ ESPN" na fonte. D-228: os 9 jogos da rodada 29 de 1999/00 ("[Mar 24,25]" na RSSSF) ficam com o dia do ogol, todos dentro do intervalo.
- Ajustes de 26/12/2026 (parecer da revisão do lote 1). Rebaixamento (D-18): o Haverfordwest de 1993/94 saiu por conta própria para a Welsh Division One (Wikipédia: 'Resigned'), e o Llanelli de 2012/13 (11º) foi liquidado depois de jogar todos os jogos (wal2013.html); os dois não caíram. O Afan Lido de 2012/13 leva 'rebaixado em campo, readmitido'. D-245: os 9 jogos da rodada 29 de 1999/00 ('[Mar 24,25]') ficam com o dia do ogol e 'data entre 24 e 25/03 (a página dá só o intervalo; dia do ogol)', pelo intervalos.decidir.

## 10. Arquivos

- Código: `coleta/wal-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_wal.py`.
- Fontes baixadas: `data/coleta/wal-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-wal-1/`.
- Pacote: `data/coleta/wal-1/pacote/`; relatório: `docs/coleta/wal-1.md`.
- Refazer do zero: `python coleta/wal-1/baixar.py ...` (ver o docstring), `python coleta/wal-1/importar.py`, `python coleta/comum-europa/testar_carga.py wal-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

