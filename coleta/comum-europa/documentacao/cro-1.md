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
- RSSSF: página de cada temporada (tabela e, desde 1997/98, os jogos com data, para conferir placar, mando e W.O.), lista de campeões e de artilheiros;
- revisão de 24/12/2026 (achados CRO1-001 a CRO1-012): o arquivo oficial da liga (hnl.hr, jogos e tabelas oficiais de 17 temporadas, em `data/coleta/cro-1/hnl/`), o calendário do transfermarkt (rodada e data, 12 temporadas, em `data/coleta/cro-1/transfermarkt/`), a lista oficial de artilheiros da federação (HNS, gols de cada jogador por temporada até 2024/25, em `data/coleta/cro-1/hns/`) e a Wikipédia hr (1995/96 e 2012/13, em `data/coleta/cro-1/wikipedia-hr/`); cada correção está no importador com a fonte.

**Regras da importação:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (com grupos finais, o grupo do título, depois o de rebaixamento). Pontos 2-1-0 até 1993/94 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte. Placar ou mando do ogol diferente da RSSSF: fica o da RSSSF quando a matriz da Wikipédia concorda com ela e as tabelas não fecham pior. A liga B de 1995/96 e 1996/97 (Prva B HNL) e os play-offs de rebaixamento contra a 2ª divisão ficam de fora.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 37 tabelas, confronto direto em 14, média de gols em 0).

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
| 2000s | 2034 | 100% | 82% | 85% | 0% | 0% | 0% | 0% | 0% | 0.0 |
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

- pontos, saldo de gols: 29 temporadas
- pontos, confronto direto, saldo de gols: 12 temporadas
- pontos, saldo de gols; pontos acumulados com a fase regular: 8 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1995/96: classificação final pela tabela da última fase (D-74): os números são só os dos grupos finais, com pontos de bônus pela posição na fase regular (5, 4, 3, 2 e 1 no grupo do título; 7 a 1 no play-off da liga A; 1 aos dois clubes da liga B) (os pontos levados da fase regular ficam em ajuste_pontos)
- 1997/98: classificação final pela tabela da última fase (D-74): os números são só os dos grupos finais, com a metade dos pontos da fase regular, arredondada para cima (os pontos levados da fase regular ficam em ajuste_pontos)
- 1998/99: classificação final pela tabela da última fase (D-74): os números são só os dos grupos finais, com a metade dos pontos da fase regular, arredondada para cima (os pontos levados da fase regular ficam em ajuste_pontos)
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

- **1995/96:** Dinamo Zagreb x Cibalia: o ogol e a RSSSF dão Cibalia 0-3 Croatia (agosto) e Croatia 2-2 Cibalia (novembro), o mando nominal (o de agosto foi jogado em Zagreb e o de novembro em Vinkovci; kroa96: "[ZG]", "[VI]"). Fica o mando da liga (hnl.hr: "Croatia 3:0 Cibalia" no 2. kolo e "Cibalia 2:2 Croatia" no 13. kolo), que é o da Wikipédia hr e o da matriz da Wikipédia en (D-80, CRO1-004); o mando nominal fica na observação dos jogos / a 8ª rodada do play-off da liga A fica em 24/04/1996, a data da liga (hnl.hr, "8. kolo" da Liga za "A"); o ogol e a RSSSF ("8. kolo, 28. 4. 96.") a põem no dia da 9ª rodada e a Wikipédia hr dá 23/04 (CRO1-007) / classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título e do play-off da liga A (as tabelas oficiais da hnl.hr e da Wikipédia), e os pontos de bônus da fase regular ficam em ajuste_pontos
- **1997/98:** classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título e do de rebaixamento (as tabelas oficiais da hnl.hr e da Wikipédia), e a metade dos pontos da fase regular, levada para os grupos, fica em ajuste_pontos
- **1998/99:** classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título e do de rebaixamento (as tabelas oficiais da hnl.hr e da Wikipédia), e a metade dos pontos da fase regular, levada para os grupos, fica em ajuste_pontos
- **2006/07:** a tabela da RSSSF dá 13 pontos ao Kamen Ingrad (3 vitórias e 4 empates); a da Wikipédia dá 11, com a punição de 2 pontos ("docked 2 points"), que a RSSSF não traz: fica a da Wikipédia
- **2009/10:** Inter Zaprešić e NK Zagreb terminaram com 33 pontos; o Inter fica à frente pelo confronto direto (3-0 fora e 1-3 em casa, 4 a 3 no total), como na tabela oficial da liga (hnl.hr)
- **2010/11:** a tabela da RSSSF tem dois erros de digitação (Zadar 30 gols pró e Varaždin 37 contra, a Wikipédia e os jogos dão 31 e 38): fica a da Wikipédia, que fecha com os jogos
- **2011/12:** o Varaždin não jogou duas partidas e foi excluído (rebaixado à liga do condado); as 8 partidas que faltavam ficaram 3-0 para os adversários (RSSSF, kroa2012: "(awarded)"). A tabela da RSSSF conta os 30 jogos (fecha com os jogos); a da Wikipédia e a oficial da liga (hnl.hr) dão ao Varaždin só os 24 jogados em campo e às outras os 3-0. Ficam os 30 jogos, com a tabela oficial na observação da linha (D-79, CRO1-012)

## 8. O que não deu para coletar

- **Autores dos gols e cartões:** nem a ESPN nem o football-data cobrem a liga croata, e as páginas da RSSSF não trazem os autores.
- **A liga B de 1995/96 e 1996/97** (a 2ª divisão de fato) e os play-offs de rebaixamento: fora do escopo.
- **Datas conferidas:** em 13 temporadas há datas do ogol diferentes da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol (contadas temporada a temporada acima).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; as páginas da RSSSF não trazem os autores). Fonte possível: a ficha de cada jogo no ogol ou o hrnogomet.com, jogo a jogo.
- Datas: algumas datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol, menos as 17 que o transfermarkt e o site da liga (hnl.hr) corrigem (CORRIGE_OGOL, CRO1-006, 24/12/2026).
- Fora do escopo (decisão do Guilherme, 09/12/2026): os campeonatos regionais antes de 1941, os da guerra (1940/41 a 1943/44), 1946 e as ligas da república dentro da Iugoslávia, a liga B de 1995/96 e 1996/97, os play-offs de rebaixamento e 2026/27 (em andamento).
- A hora é a local de Zagreb, pelo ogol (no horário de Brasília, convertida), desde 1999/00; 2004/05 fica com 57 de 192, porque o ogol dá a marca de hora desconhecida; em 2005/06 o transfermarkt dá 1 h a mais em 76 de 187 jogos, sem uma 3ª fonte.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia: HAŠK Građanski, Croatia Zagreb e Dinamo Zagreb são um clube; Varteks = Varaždin (1931-2015), separado do Varaždin (2012); Istra (antigo) separado do Istra 1961 (NK Pula, Pula 1856); Vukovar '91 separado do Vukovar 1991; Radnik Velika Gorica separado do Gorica (2009). O código 12437 do ogol ("Pomorac") é o Primorac Stobreč em 1993/94 e 1994/95.
- 1995/96: a 2ª fase da liga A entra inteira (grupo do título e play-off da liga A), com os dois clubes da liga B que a jogaram (Hrvatski Dragovoljac e Suhopolje) só com esses jogos; a liga B fica de fora. Classificação: o grupo do título, depois o play-off; a tabela da última fase (D-74): os números só dos jogos do grupo e os pontos levados da fase regular em ajuste_pontos (positivo), também em 1997/98 e 1998/99. O mando do Dinamo x Cibalia de 1995/96 segue a liga (D-80).
- Placar ou mando do ogol trocados pelo da RSSSF quando a matriz da Wikipédia concorda com ela e as tabelas não fecham pior (2008/09, 2014/15, 2016/17, 2017/18, 2018/19); W.O. pela RSSSF com o placar dado pela federação (2013/14 Dinamo x Hajduk 3-0, abandonado com 1-0).
- 2011/12: o Varaždin, excluído depois de não jogar duas partidas, fica como rebaixado (foi mandado à liga do condado), com os 30 jogos (os 8 que faltavam ficaram 3-0 para os adversários), como a tabela da RSSSF; a da Wikipédia dá a ele só os 24 jogados. A tabela oficial (24 j, 2-3-19, 16-52) fica na observação da linha (D-79).
- Achados da revisão de 16/12 (CRO1-001 a CRO1-012, corrigidos em 24/12/2026), com as fontes novas: o site da liga (hnl.hr), o transfermarkt, a lista oficial de artilheiros da federação (HNS) e a Wikipédia croata. Os empates de 2005/06 e de 2009/10 a 2011/12 seguem a ordem oficial da hnl.hr (confronto direto, CRO1-002); a rodada de 12 jogos vem do transfermarkt (CORRIGE_RODADA); os nomes dos artilheiros têm os acentos da Wikipédia (grafia()).
- D-228 (intervalo de datas, regra do Guilherme de 25/12/2026): nenhum caso. As datas são as do ogol (o dia exato), menos as trocadas pelo transfermarkt e pelo site da liga, que também dão o dia exato. Nas 37 páginas da RSSSF não há cabeçalho de vários dias (o "[Aug 26, in Novo Selo Rok]" da kroa03 é um dia só, com o local). O leitor da RSSSF, que lia "[Nov 15,16]" como o 1º dia, passa a ler o intervalo; se o dia do ogol cair fora dele, a observação do jogo diz.

## 10. Arquivos

- Código: `coleta/cro-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_cro.py`.
- Fontes baixadas: `data/coleta/cro-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-cro-1/`.
- Pacote: `data/coleta/cro-1/pacote/`; relatório: `docs/coleta/cro-1.md`.
- Refazer do zero: `python coleta/cro-1/baixar.py ...` (ver o docstring), `python coleta/cro-1/importar.py`, `python coleta/comum-europa/testar_carga.py cro-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

