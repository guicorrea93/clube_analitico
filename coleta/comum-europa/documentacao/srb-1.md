# Campeonato Sérvio (`srb-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/srb-1/pacote/` e do importador `coleta/srb-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/srb-1.md`.

## 1. O que temos

- **Edições:** 34, de 1992/93 a 2025/26.
- **Jogos:** 9800; **gols:** 24879; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 65; **artilheiros:** 34 temporadas com artilheiro (41 linhas, com empates).
- **Classificação final:** 34 temporadas; **rodada a rodada:** 28 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1562 linhas, de 68 tabelas.
- **Observação da competição:** A liga do país depois da dissolução da Iugoslávia, desde 1992/93: a Primeira Liga da RF Iugoslávia (1992/93 a 2001/02), a da Sérvia e Montenegro (2002/03 a 2005/06, com os clubes montenegrinos) e a SuperLiga da Sérvia (desde 2006/07).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-jugoslava", "liga-servia-e-montenegro" e "liga-servia"): base dos jogos em 1999/00 e desde 2003/04, com data, hora (no horário de Brasília; no pacote, a hora local da Sérvia) e rodada (as outras edições vêm vazias); calendários em `data/cache/ogol-srb-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992/93 a 1998/99 e de 2000/01 a 2002/03, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, bônus, notas);
- RSSSF: a página de cada temporada (tablesj/joeg93.html a joeg06.html, tabless/serv07.html a serv2026.html): as tabelas e, de 1995/96 a 2002/03, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas; desde 1999/00, voto na conferência do ogol); a lista de campeões (joegchamp.html) e a de artilheiros (joegtops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 47 tabelas, confronto direto em 16, número de vitórias em 2).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 116 tabelas fecham com os jogos e 11 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: nenhuma.
- Temporadas com alguma tabela divergente: 1993/94, 1996/97, 1997/98, 1999/00, 2002/03, 2003/04, 2007/08, 2010/11, 2022/23.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2850 | 30% | 0% | 49% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2466 | 100% | 37% | 99% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2624 | 100% | 96% | 91% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1860 | 100% | 99% | 85% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992/93: 19 clubes
- 1993/94 a 1995/96: 20 clubes
- 1996/97 a 1997/98: 24 clubes
- 1998/99: 18 clubes
- 1999/00: 21 clubes
- 2000/01 a 2002/03: 18 clubes
- 2003/04 a 2005/06: 16 clubes
- 2006/07 a 2008/09: 12 clubes
- 2009/10 a 2019/20: 16 clubes
- 2020/21: 20 clubes
- 2021/22 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1992/93 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1992/93 a 2001/02: Primeira Liga da RF Iugoslávia
- 2002/03 a 2004/05: Primeira Liga da Sérvia e Montenegro
- 2005/06: SuperLiga da Sérvia e Montenegro
- 2006/07 a 2025/26: SuperLiga da Sérvia

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1993/94: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 1994/95: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 1995/96: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 2006/07: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015/16: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 25 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 16 temporadas
- pontos, confronto direto, saldo de gols: 12 temporadas
- pontos, número de vitórias, saldo de gols; pontos acumulados com a fase regular: 2 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1993/94: pontos de bônus levados do outono para a primavera (em ajuste_pontos): Partizan 13; Red Star Belgrade 11; Vojvodina 10; OFK Beograd 7; Spartak Subotica 6; Zemun 8; Budućnost Podgorica 7; Radnički Beograd 4; Proleter Zrenjanin 7; Bečej 4; Rad 7; Rudar Pljevlja 7; Napredak Kruševac 3; Radnički Niš 6; Hajduk Kula 3; Sloboda Užice 4; Kikinda 3; Sutjeska Nikšić 4; Mogren 6; Jastrebac Niš 2
- 1994/95: pontos de bônus levados do outono para a primavera (em ajuste_pontos): Red Star Belgrade 11; Partizan 10; Vojvodina 13; Bečej 8; Zemun 7; OFK Beograd 7; Rad 8; Borac Čačak 7; Hajduk Kula 5; Radnički Beograd 6; Budućnost Podgorica 8; Radnički Niš 8; Proleter Zrenjanin 4; Napredak Kruševac 5; Obilić 5; Loznica 4; Sloboda Užice 2; Spartak Subotica 3; Sutjeska Nikšić 1; Rudar Pljevlja 3
- 1995/96: pontos de bônus levados do outono para a primavera (em ajuste_pontos): Partizan 18; Red Star Belgrade 16; Vojvodina 13; Bečej 8; Mladost Lučani 6; Čukarički 11; Rad 8; Proleter Zrenjanin 6; Radnički Niš 9; Sloboda Užice 5; Zemun 7; Borac Čačak 2; Hajduk Kula 6; Budućnost Podgorica 3; Obilić 5; OFK Beograd 4; Loznica 2; Mladost Bački Jarak 4; Napredak Kruševac 3; Radnički Beograd 7
- 2005/06: punições: Budućnost Podgorica -3 pontos
- 2015/16: punições: Spartak Subotica -2 pontos; pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2016/17: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2017/18: punições: Red Star Belgrade -2 pontos; Partizan -2 pontos; pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2018/19: pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a diferença fica em ajuste_pontos)
- 2022/23: punições: Kolubara -6 pontos
- 2024/25: punições: Tekstilac Odžaci -6 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Red Star Belgrade: 17
- Partizan: 16
- Obilić: 1

**Rebaixamentos:** 96 no total; quem mais caiu: Javor Ivanjica (7), Napredak Kruševac (6), Čukarički (4), Borac Čačak (4), Mogren (3).

**Punições em pontos:**

- 2005/06: Budućnost Podgorica -3
- 2015/16: Spartak Subotica -2
- 2017/18: Red Star Belgrade -2
- 2017/18: Partizan -2
- 2022/23: Kolubara -6
- 2024/25: Tekstilac Odžaci -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/srb-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1998/99 · Priština:** a temporada parou sem rebaixamento (Wikipédia: "relegated = none"); o clube de Priština, no Kosovo, não voltou à liga depois da guerra de 1999 (a Wikipédia e a RSSSF de 1999/00 não o trazem)
- **2004/05 · Železnik:** fundiu-se com o Voždovac em 28/06/2005, e o Voždovac ficou com a vaga dele na 1ª divisão (Wikipédia, artigo do FK Voždovac: "merged with Voždovac... Voždovac gained access to the 2005–06 First League")
- **2005/06 · Zeta:** com a independência de Montenegro (junho de 2006), foi para a 1ª divisão montenegrina (tabela da Wikipédia: "Qualification for Montenegrin First League")
- **2005/06 · Budućnost Podgorica:** com a independência de Montenegro (junho de 2006), foi para a 1ª divisão montenegrina (tabela da Wikipédia: "Qualification for Montenegrin First League")
- **2005/06 · Jedinstvo Bijelo Polje:** com a independência de Montenegro (junho de 2006), foi para a 1ª divisão montenegrina (tabela da Wikipédia: "Qualification for Montenegrin First League")
- **2005/06 · Budućnost Banatski Dvor:** fundiu-se com o Banat Zrenjanin em junho de 2006, e o Banat ficou com a vaga na SuperLiga (Wikipédia, artigo do FK Banat Zrenjanin: "founded in June 2006 by the merger of Budućnost Banatski Dvor and Proleter Zrenjanin"; RSSSF)
- **2006/07 · Mladost Apatin:** desistiu no fim de julho de 2007, por problemas financeiros, e foi substituído pelo Napredak (RSSSF, serv08.html: "withdrew at the end of July for financial problems and were replaced by Napredak")
- **2012/13 · Hajduk Kula:** dissolvido em 30/07/2013 por problemas financeiros (RSSSF, serv2013.html: "Hajduk Kula were dissolved because of financial problems")
- **2004/05 · Radnički Beograd:** desistiu da liga depois da temporada, 12º colocado, fora da zona (RSSSF, joeg05.html: "Withdraw")
- **2007/08 · Mladost Lučani:** desistiu da SuperLiga de 2008/09 por problemas financeiros em 02/07/2008, 7º colocado; a vaga foi para o Banat (Wikipédia, 2008/09: "Mladost Lučani declined their participation for the 2008–09 season due to financial problems")

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **2007/08 · Banat Zrenjanin:** ficou com a vaga do Mladost Lučani, que desistiu, por decisão da federação (Wikipédia, 2008/09: "The spot left behind by Mladost was given to 11th placed FK Banat Zrenjanin by the Serbian Football Association")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **2007/08:** a tabela da Wikipédia marca o Banat e o Bežanija como rebaixados; o quadro do artigo dá Bežanija, Mladost Lučani e Smederevo, os que não estão em 2008/09 (o Banat está)

## 8. O que não deu para coletar

- **Datas de 1992/93 a 1997/98:** o ogol não tem os jogos e a RSSSF só tem as rodadas da IA (1995/96 a 1997/98), quase sempre sem o dia do jogo ("Aug 9,10"); de 1992/93 a 1994/95, nem as rodadas.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores nas rodadas desde 1998/99 (fonte possível para depois).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1992/93 a 1995/96 e na maior parte de 1996/97 e 1997/98: o ogol não tem os jogos, e a RSSSF só tem as rodadas da IA, quase sempre sem o dia do jogo. Os 152 jogos das rodadas que a RSSSF dá em dois dias ("Round 1 [Aug 9,10]"; 48 em 1996/97 e 104 em 1997/98) ficam sem data, com "data entre 9 e 10/08 (a página dá só o intervalo)" (D-228, o texto do módulo comum). O Mladost Lučani x Obilić de 1997/98 fica em 11/10/1997, com "data incerta (a página: 11/10?)" (D-246). Sem autores dos gols e cartões: a ESPN e o football-data não têm a liga; a RSSSF traz os autores nas rodadas desde 1998/99, fonte possível para depois.
- 1993/94 (a IB: Rudar Pljevlja, Hajduk Kula e Jastrebac) e 1997/98 (a IB): a matriz não fecha com as tabelas e a RSSSF não tem as rodadas da IB para conferir.
- Fora do escopo (decisão do Guilherme, 22/12/2026): a liga iugoslava de 1923 a 1991/92 (a competição seguinte, yug-1), as barragens com a 2ª divisão e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol em 1999/00 e desde 2003/04, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF (voto); nos outros anos, a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF (1995/96 a 2002/03: casar_rsssf). 2 pontos até 1994/95, 3 desde 1995/96.
- Formato IA/IB de 1993/94 a 1997/98 (liga_ia_ib): as duas ligas são a 1ª divisão; até 1995/96, outono e primavera, com o bônus (em 1993/94, o da "Final table"). 1998/99 parado pela OTAN, com o Partizan declarado campeão. Metade dos pontos nos grupos finais de 2015/16 a 2018/19.
- ogol corrigido: 3 datas da 30ª rodada (2015/16 e 2018/19) e 2 placares do play-off de 2015/16; o clube de 2 jogos (Železnik 2004/05, Budućnost Banatski Dvor 2005/06, Vojvodina num jogo de 2004/05); o 2-2 "adiado" de 2024/25. Não caíram: Priština 1998/99, Železnik 2004/05, os montenegrinos e o Budućnost Banatski Dvor em 2005/06, Mladost Apatin 2006/07 e Hajduk Kula 2012/13.
- Parecer de 26/12/2026 (D-18). Não caíram o Radnički Beograd em 2004/05 (desistiu, RSSSF) e o Mladost Lučani em 2007/08 (desistiu por problemas financeiros; o Banat, 11º, ficou com a vaga e está como "rebaixado em campo, readmitido"). O "?" do placar na nota da RSSSF ("[4-1?]") não tira mais a data da rodada. O Kolubara de 2022/23 continua rebaixado (punição da federação).

## 10. Arquivos

- Código: `coleta/srb-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_srb.py`.
- Fontes baixadas: `data/coleta/srb-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-srb-1/`.
- Pacote: `data/coleta/srb-1/pacote/`; relatório: `docs/coleta/srb-1.md`.
- Refazer do zero: `python coleta/srb-1/baixar.py ...` (ver o docstring), `python coleta/srb-1/importar.py`, `python coleta/comum-europa/testar_carga.py srb-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

