# Campeonato Croata (`cro-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/cro-1/pacote/` e do importador `coleta/cro-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/cro-1.md`.

## 1. O que temos

- **Edições:** 35, de 1992 a 2025/26.
- **Jogos:** 7010; **gols:** 18487; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 41; **artilheiros:** 35 temporadas com artilheiro (37 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 35 temporadas.
- **Tabelas publicadas guardadas para conferência:** 884 linhas, de 65 tabelas.
- **Observação da competição:** Os 35 títulos da 1ª divisão croata (Prva HNL; desde 2022/23 SuperSport HNL) desde a independência, de 1992 a 2025/26. Não inclui os campeonatos da guerra (1940/41 a 1943/44) nem as ligas regionais da Croácia dentro da Iugoslávia.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em `data/cache/ogol-cro-1/`;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);
- RSSSF: página de cada temporada (tabela e, desde 1997/98, os jogos com data, para conferir placar, mando e W.O.), lista de campeões e de artilheiros.

**Regras da importação:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (com grupos finais, o grupo do título, depois o de rebaixamento). Pontos 2-1-0 até 1993/94 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte. Placar ou mando do ogol diferente da RSSSF: fica o da RSSSF quando a matriz da Wikipédia concorda com ela e as tabelas não fecham pior. A liga B de 1995/96 e 1996/97 (Prva B HNL) e os play-offs de rebaixamento contra a 2ª divisão ficam de fora.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 41 tabelas, confronto direto em 10, média de gols em 0).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 78 tabelas fecham com os jogos e 3 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: nenhuma.
- Temporadas com alguma tabela divergente: 2006/07, 2010/11, 2011/12.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1958 | 100% | 10% | 89% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2034 | 100% | 88% | 85% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1938 | 100% | 98% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1080 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 12 clubes
- 1992/93: 16 clubes
- 1993/94: 18 clubes
- 1994/95: 16 clubes
- 1995/96: 14 clubes
- 1996/97: 16 clubes
- 1997/98 a 2000/01: 12 clubes
- 2001/02: 16 clubes
- 2002/03 a 2008/09: 12 clubes
- 2009/10 a 2011/12: 16 clubes
- 2012/13: 12 clubes
- 2013/14 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1992 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1992 a 2021/22: Prva HNL
- 2022/23 a 2025/26: SuperSport HNL

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1995/96: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1997/98: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1998/99: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2000/01: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2002/03: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2003/04: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2004/05: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2005/06: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols: 32 temporadas
- pontos, confronto direto, saldo de gols: 9 temporadas
- pontos, saldo de gols; pontos acumulados com a fase regular: 9 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1995/96: grupos finais com pontos de bônus pela posição na fase regular (5, 4, 3, 2 e 1 no grupo do título; 7 a 1 no play-off da liga A; 1 aos dois clubes da liga B) (a diferença para os pontos dos jogos fica em ajuste_pontos)
- 1997/98: grupos finais com a metade dos pontos da fase regular, arredondada para cima (a diferença para os pontos dos jogos fica em ajuste_pontos)
- 1998/99: grupos finais com a metade dos pontos da fase regular, arredondada para cima (a diferença para os pontos dos jogos fica em ajuste_pontos)
- 2006/07: punições: Kamen Ingrad -2 pontos
- 2008/09: punições: Croatia Sesvete -1 pontos
- 2011/12: punições: Karlovac -1 pontos; Varaždin -1 pontos
- 2014/15: punições: Hajduk Split -3 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Dinamo Zagreb: 26
- Hajduk Split: 6
- Rijeka: 2
- NK Zagreb: 1

**Rebaixamentos:** 55 no total; quem mais caiu: Zadar (4), Cibalia (4), Inter Zaprešić (4), Hrvatski Dragovoljac (4), Šibenik (4).

**Punições em pontos:**

- 1995/96: Dinamo Zagreb -42
- 1995/96: Hajduk Split -38
- 1995/96: Varaždin -37
- 1995/96: Osijek -37
- 1995/96: Hrvatski Dragovoljac 1
- 1995/96: NK Zagreb -28
- 1995/96: Šibenik -23
- 1995/96: Segesta -21
- 1995/96: Rijeka -15
- 1995/96: Suhopolje 1
- 1995/96: Istra -16
- 1995/96: Cibalia -21
- 1995/96: Inter Zaprešić -22
- 1995/96: Marsonia -18
- 1997/98: Dinamo Zagreb -24
- 1997/98: Hajduk Split -21
- 1997/98: Osijek -16
- 1997/98: Hrvatski Dragovoljac -18
- 1997/98: NK Zagreb -20
- 1997/98: Zadar -14
- 1997/98: Rijeka -13
- 1997/98: Šibenik -8
- 1997/98: Slaven Belupo -11
- 1997/98: Varaždin -12
- 1997/98: Suhopolje -11
- 1997/98: Samobor -11
- 1998/99: Dinamo Zagreb -26
- 1998/99: Rijeka -26
- 1998/99: Hajduk Split -21
- 1998/99: Osijek -18
- 1998/99: Hrvatski Dragovoljac -12
- 1998/99: Varaždin -15
- 1998/99: Slaven Belupo -10
- 1998/99: Šibenik -12
- 1998/99: Cibalia -11
- 1998/99: NK Zagreb -11
- 1998/99: Zadar -10
- 1998/99: Suhopolje -9
- 2006/07: Kamen Ingrad -2
- 2008/09: Croatia Sesvete -1
- 2011/12: Karlovac -1
- 2011/12: Varaždin -1
- 2014/15: Hajduk Split -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cro-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **1995/96 · Marsonia · Istra · 1995-10-22:** [0, 3] W.O. (RSSSF, kroa96: "0-3 (awd)")
- **1995/96 · Marsonia · Suhopolje · 1996-04-07:** [0, 3] W.O. (RSSSF, kroa96: "0-3 awd")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1995/96:** Cibalia x Croatia Zagreb (0-3) foi jogado em Zagreb e Croatia x Cibalia (2-2) em Vinkovci, com o mando trocado (RSSSF, kroa96: "[ZG]", "[VI]"); a matriz da Wikipédia põe os placares pelo estádio. Fica o mando do ogol e da RSSSF / as rodadas 8 e 9 do play-off da liga A têm a mesma data (28/04/1996) no ogol e na RSSSF ("8. kolo, 28. 4. 96.", "9. kolo, 28. 4. 96."): uma das duas está errada, sem uma 3ª fonte para dizer qual; ficam as do ogol
- **2006/07:** a tabela da RSSSF dá 13 pontos ao Kamen Ingrad (3 vitórias e 4 empates); a da Wikipédia dá 11, com a punição de 2 pontos ("docked 2 points"), que a RSSSF não traz: fica a da Wikipédia
- **2009/10:** Inter Zaprešić e NK Zagreb terminaram com 33 pontos; o Inter fica à frente pelo confronto direto (3-0 fora e 1-3 em casa, 4 a 3 no total), a regra da federação para o título, as vagas europeias e o rebaixamento; nas outras posições vale o saldo de gols. Por isso nenhum critério calculado sozinho reproduz a ordem toda
- **2010/11:** a tabela da RSSSF tem dois erros de digitação (Zadar 30 gols pró e Varaždin 37 contra, a Wikipédia e os jogos dão 31 e 38): fica a da Wikipédia, que fecha com os jogos
- **2011/12:** o Varaždin não jogou duas partidas e foi excluído (rebaixado à liga do condado); as 8 partidas que faltavam ficaram 3-0 para os adversários (RSSSF, kroa2012: "(awarded)"). A tabela da RSSSF conta os 30 jogos (fecha com os jogos); a da Wikipédia dá ao Varaždin só os 24 jogados em campo e às outras os 3-0

## 8. O que não deu para coletar

- **Autores dos gols e cartões:** nem a ESPN nem o football-data cobrem a liga croata, e as páginas da RSSSF não trazem os autores.
- **A liga B de 1995/96 e 1996/97** (a 2ª divisão de fato) e os play-offs de rebaixamento: fora do escopo.
- **Datas conferidas:** em 17 temporadas há datas do ogol diferentes da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol (contadas temporada a temporada acima).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; as páginas da RSSSF não trazem os autores). Fonte possível: a ficha de cada jogo no ogol ou o hrnogomet.com, jogo a jogo.
- 1995/96: as rodadas 8 e 9 do play-off da liga A têm a mesma data (28/04/1996) no ogol e na RSSSF; uma delas está errada, sem 3ª fonte (a Wikipédia croata respondeu 429 em 09/12/2026).
- Datas: algumas datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol.
- Fora do escopo (decisão do Guilherme, 09/12/2026): os campeonatos regionais antes de 1941, os da guerra (1940/41 a 1943/44), 1946 e as ligas da república dentro da Iugoslávia, a liga B de 1995/96 e 1996/97, os play-offs de rebaixamento e 2026/27 (em andamento).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia: HAŠK Građanski, Croatia Zagreb e Dinamo Zagreb são um clube; Varteks = Varaždin (1931-2015), separado do Varaždin (2012); Istra (antigo) separado do Istra 1961 (NK Pula, Pula 1856); Vukovar '91 separado do Vukovar 1991; Radnik Velika Gorica separado do Gorica (2009). O código 12437 do ogol ("Pomorac") é o Primorac Stobreč em 1993/94 e 1994/95.
- 1995/96: a 2ª fase da liga A entra inteira (grupo do título e play-off da liga A), com os dois clubes da liga B que a jogaram (Hrvatski Dragovoljac e Suhopolje) só com esses jogos; a liga B fica de fora. Classificação: o grupo do título, depois o play-off; pontos de bônus da fase regular em ajuste_pontos.
- Placar ou mando do ogol trocados pelo da RSSSF quando a matriz da Wikipédia concorda com ela e as tabelas não fecham pior (2008/09, 2014/15, 2016/17, 2017/18, 2018/19); W.O. pela RSSSF com o placar dado pela federação (2013/14 Dinamo x Hajduk 3-0, abandonado com 1-0).
- 2011/12: o Varaždin, excluído depois de não jogar duas partidas, fica como rebaixado (foi mandado à liga do condado), com os 30 jogos (os 8 que faltavam ficaram 3-0 para os adversários), como a tabela da RSSSF; a da Wikipédia dá a ele só os 24 jogados.

## 10. Arquivos

- Código: `coleta/cro-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_cro.py`.
- Fontes baixadas: `data/coleta/cro-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-cro-1/`.
- Pacote: `data/coleta/cro-1/pacote/`; relatório: `docs/coleta/cro-1.md`.
- Refazer do zero: `python coleta/cro-1/baixar.py ...` (ver o docstring), `python coleta/cro-1/importar.py`, `python coleta/comum-europa/testar_carga.py cro-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

