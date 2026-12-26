# Campeonato Norte-Irlandês (`nir-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/nir-1/pacote/` e do importador `coleta/nir-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/nir-1.md`.

## 1. O que temos

- **Edições:** 125, de 1890/91 a 2025/26.
- **Jogos:** 18005; **gols:** 61650; **gols com autor:** 6105 (10%); **cartões:** 37; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 47; **artilheiros:** 79 temporadas com artilheiro (89 linhas, com empates).
- **Classificação final:** 125 temporadas; **rodada a rodada:** 28 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2828 linhas, de 249 tabelas.
- **Observação da competição:** A Irish League desde 1890/91 (até 1920/21, a da ilha inteira, com os clubes de Dublin), depois a liga da Irlanda do Norte: Irish League (até 2002/03), Irish Premier League (2003/04 a 2007/08), IFA Premiership (2008/09 a 2012/13) e NIFL Premiership (desde 2013/14). Sem as temporadas não oficiais das guerras (1915/16 a 1918/19 e 1940/41 a 1946/47).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-norte-irlandesa/264"): base dos jogos desde 2003/04, com data, hora e rodada (as edições de antes vêm vazias); as edições pelo id (a página da competição não tem o seletor); calendários em `data/cache/ogol-nir-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1890/91 a 2002/03, sem datas; depois, conferência jogo a jogo, com a trava do isr-1), as tabelas (ordem oficial, punições, notas) e as fichas dos desempates pelo título (data, estádio e autores);
- RSSSF: as tabelas finais de 1890/91 a 1997/98 (tablesn/nilhist.html) e as páginas das temporadas desde 1977/78 (nil78 a nil2026): conferência das tabelas; as rodadas (desde 1995/96) e as datas (desde 1996/97) dos jogos de antes do ogol, o voto na conferência do ogol, a rodada e a data dos jogos do split que o ogol não dá e os autores dos gols de 2004/05; a lista de campeões (nilchamp.html) e a de artilheiros (niltops.html, desde 1947/48);
- ESPN (nir.1, consulta de um dia, desde 2008/09): autores dos gols (de 2008/09 a 2015/16 e em 2020/21), cartões, estádio e público, e a data dos jogos do split que o ogol dá sem data (2008/09 a 2010/11). O football-data não tem a liga.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números, e só com o mesmo número de jogos) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira; nos jogos do split, quando a RSSSF ou a ESPN concorda com a matriz. Matriz que não fecha com as duas tabelas (que concordam entre si): a classificação fica com os números publicados (observação na linha). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo; até 1993/94 a liga não tinha rebaixamento (os clubes eram eleitos), e ninguém fica como rebaixado; em 2007/08, a passagem para 12 clubes por candidatura e licença: só os dois últimos (Armagh City e Limavady United, sem a licença) ficam como rebaixados. Pontos: 2 por vitória até 1985/86 e 3 desde 1986/87.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 104 tabelas, confronto direto em 11, número de vitórias em 7, média de gols em 3).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 218 tabelas fecham com os jogos e 31 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1890/91, 1891/92, 1892/93, 1911/12, 1920/21, 1932/33, 1956/57, 1960/61, 1967/68, 1977/78, 1980/81, 1995/96, 1997/98.
- Temporadas com alguma tabela divergente: 1890/91, 1891/92, 1892/93, 1893/94, 1911/12, 1920/21, 1923/24, 1932/33, 1956/57, 1960/61, 1967/68, 1977/78, 1980/81, 1983/84, 1993/94, 1995/96, 1997/98, 2005/06, 2006/07.
- Temporadas com número de jogos diferente do turno e returno completo: 1891/92 (65 de 74), 1892/93 (26 de 30), 1899/00 (29 de 27).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1890s | 322 | 1% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1900s | 535 | 1% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1910s | 371 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 1112 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 1822 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 397 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1320 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1322 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1320 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1670 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1964 | 28% | 0% | 39% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2244 | 100% | 21% | 100% | 19% | 0% | 0% | 0% | 29% | 0.0 |
| 2010s | 2238 | 100% | 100% | 97% | 95% | 0% | 0% | 0% | 54% | 0.0 |
| 2020s | 1368 | 100% | 100% | 100% | 86% | 0% | 0% | 0% | 12% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1890/91: 8 clubes
- 1891/92: 10 clubes
- 1892/93 a 1893/94: 6 clubes
- 1894/95 a 1895/96: 4 clubes
- 1896/97 a 1900/01: 6 clubes
- 1901/02 a 1911/12: 8 clubes
- 1912/13: 10 clubes
- 1913/14 a 1919/20: 8 clubes
- 1920/21: 5 clubes
- 1921/22 a 1922/23: 6 clubes
- 1923/24: 10 clubes
- 1924/25 a 1926/27: 12 clubes
- 1927/28 a 1939/40: 14 clubes
- 1947/48 a 1982/83: 12 clubes
- 1983/84 a 1989/90: 14 clubes
- 1990/91 a 1994/95: 16 clubes
- 1995/96 a 1996/97: 8 clubes
- 1997/98 a 2001/02: 10 clubes
- 2002/03: 12 clubes
- 2003/04 a 2007/08: 16 clubes
- 2008/09 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1890/91 a 1985/86: 2
- 1986/87 a 2025/26: 3

**Nome oficial:**

- 1890/91 a 2002/03: Irish League
- 2003/04 a 2007/08: Irish Premier League
- 2008/09 a 2012/13: IFA Premiership
- 2013/14 a 2025/26: NIFL Premiership

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1895/96: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1898/99: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1904/05: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1905/06: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1910/11: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1937/38: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1949/50: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1960/61: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1961/62: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2002/03: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2008/09: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2009/10: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2010/11: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2011/12: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2012/13: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2013/14: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014/15: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015/16: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 104 temporadas
- pontos (acumulados com a fase regular), saldo de gols, gols marcados: 36 temporadas
- pontos, confronto direto, saldo de gols: 11 temporadas
- jogo único; empate, jogo extra: 9 temporadas
- pontos, número de vitórias, saldo de gols: 7 temporadas
- pontos, média de gols (goal average): 3 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1891/92: punições: Lisburn Distillery -2 pontos
- 1902/03: punições: Cliftonville -2 pontos
- 1923/24: punições: Queen's Island -2 pontos
- 1983/84: punições: Larne -2 pontos
- 1986/87: punições: Glentoran -8 pontos; Crusaders -4 pontos
- 1991/92: punições: Bangor -3 pontos
- 1993/94: punições: Cliftonville -3 pontos; Omagh Town -9 pontos
- 2016/17: punições: Portadown -12 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Linfield: 57
- Glentoran: 23
- Belfast Celtic: 14
- Crusaders: 7
- Lisburn Distillery: 5
- Cliftonville: 5
- Portadown: 4
- Glenavon: 3
- Larne: 3
- Queen's Island: 1
- Ards: 1
- Derry City: 1
- Coleraine: 1

**Rebaixamentos:** 41 no total; quem mais caiu: Ards (4), Institute (4), Omagh Town (3), Lisburn Distillery (3), Carrick Rangers (3).

**Punições em pontos:**

- 1891/92: Lisburn Distillery -2
- 1902/03: Cliftonville -2
- 1923/24: Queen's Island -2
- 1983/84: Larne -2
- 1986/87: Glentoran -8
- 1986/87: Crusaders -4
- 1991/92: Bangor -3
- 1993/94: Cliftonville -3
- 1993/94: Omagh Town -9
- 2016/17: Portadown -12

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nir-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2007/08 · Larne:** não se candidatou à nova IFA Premiership de 12 clubes (Wikipédia, 2007–08 Irish Premier League: "while Larne did not apply")
- **2007/08 · Portadown:** tinha a licença, mas ficou fora da nova IFA Premiership por entregar a candidatura 29 minutos depois do prazo (Wikipédia, 2007–08 Irish Premier League: "submitting their application for the IFA Premiership 29 minutes past the deadline")
- **2007/08 · Donegal Celtic:** tinha a licença, mas ficou em 13º na lista de entrada da nova IFA Premiership de 12 clubes (pontos pelos resultados das três últimas temporadas e por critérios de fora de campo; Wikipédia, 2007–08 Irish Premier League: "obtained a licence, but were ranked thirteenth in the entry list, and thus missed out by one place")

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2016/17 · Coleraine · Portadown · 2016-08-06:** [3, 0] dado ao Coleraine porque o Portadown estava suspenso de toda atividade por não pagar uma multa (Wikipédia, nota da matriz: "Match awarded 3–0 to Coleraine due to Portadown forfeiting the game"; RSSSF, nil2017.html: "awarded 3-0, Portadown suspended")
- **2016/17 · Portadown · Ards · 2016-10-29:** [0, 3] dado ao Ards porque o Portadown escalou um jogador suspenso; em campo, 3-1 para o Portadown (Wikipédia, nota da matriz: "Match awarded 3–0 to Ards due to Portadown fielding a suspended player; original result was Portadown 3–1 Ards"; RSSSF, nil2017.html: "awarded 0-3; originally 3-1")

## 8. O que não deu para coletar

- **Datas de 1890/91 a 1995/96:** o ogol não tem os jogos, a matriz da Wikipédia e a nilhist não trazem datas, e as páginas da RSSSF de 1977/78 a 1994/95 só têm a tabela (a de 1995/96 dá as rodadas, sem o dia). Os jogos de desempate pelo título têm a data (as fichas da Wikipédia).
- **Placar de uma fonte só de 1890/91 a 2002/03:** a matriz da Wikipédia, conferida pelos totais das tabelas da Wikipédia e da RSSSF (e, desde 1995/96, com as rodadas da RSSSF). Nas primeiras temporadas faltam jogos na matriz (não disputados ou sem o placar): a classificação fica com os números publicados.
- **Autores dos gols antes de 2008/09 (menos 2004/05), de 2016/17 a 2019/20 e desde 2021/22:** a ESPN não traz os lances nesses anos; a RSSSF traz os autores de 1999/2000 só em parte.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1890/91 a 1995/96: o ogol só tem os jogos desde 2003/04, a matriz da Wikipédia e a nilhist não trazem o dia, e as páginas da RSSSF de 1977/78 a 1994/95 só têm a tabela (a de 1995/96 dá as rodadas, sem o dia). Só os desempates pelo título têm data, pelas fichas da Wikipédia. Em 1997/98 (23 jogos) e 1998/99 (5), a RSSSF dá só o intervalo da rodada ("Round 12 [Oct 30, Nov 1]"): esses jogos ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação (D-228). Os autores dos gols vêm da ESPN de 2008/09 a 2015/16 e em 2020/21, da página da RSSSF de 2004/05 e das fichas dos desempates (a ESPN não traz os lances nos outros anos). A hora é a local de Belfast, desde 2003/04, pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem contra uma; sem isso, a da ESPN (desde 2008/09, no dia do jogo e com o mesmo placar), depois a do ogol, passada do horário de Brasília para o fuso da liga (PE-T1). 62 jogos ficaram com a hora da ESPN no lugar da do ogol, e 202 sem hora no ogol ganharam a da ESPN. Os jogos que o ogol marca com a meia-noite do dia seguinte (jogo sem hora) ficam sem hora quando a ESPN não os tem. Um jogo do split de 2010/11 (Coleraine x Glenavon) fica sem data: o ogol dá "0000-00-00", a página da RSSSF dessa temporada só tem as tabelas e a ESPN não tem o jogo com o mesmo placar.
- 19 das 125 temporadas não fecham inteiras. Em 13, a matriz da Wikipédia tem jogos a menos ou gols diferentes das tabelas, e a classificação fica com os números publicados: 1890/91 a 1892/93, 1911/12, 1920/21, 1932/33, 1956/57, 1960/61, 1967/68, 1977/78, 1980/81, 1995/96 e 1997/98. Nas outras 6, só a tabela da RSSSF difere (os pontos ou um gol), e a da Wikipédia fecha com os jogos: 1893/94, 1923/24, 1983/84, 1993/94, 2005/06 e 2006/07. Em 1983/84 e 1993/94, a RSSSF não desconta os pontos que a Wikipédia tira do Larne (2) e do Omagh Town (9).
- Fora do escopo (decisão do Guilherme, 23/12/2026): as 11 temporadas não oficiais das guerras (Belfast & District League de 1915/16 a 1918/19 e Northern Regional League de 1940/41 a 1946/47), as barragens com a 2ª divisão, os play-offs da vaga europeia e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2003/04, conferido com a matriz da Wikipédia (trava do isr-1), com as rodadas da RSSSF (voto) e com a ESPN. Antes de 2003/04, a matriz, com a rodada e a data das rodadas da RSSSF desde 1995/96 (casar_rsssf). Pontos: 2 até 1985/86 e 3 desde 1986/87. Os desempates pelo título vêm das fichas da Wikipédia, conferidas com a nilhist (desempates_wiki). Em 1905/06, o 2º jogo fica 2-2, como na ficha, e a nilhist dá 3-3; o título dividido vai em co_campeao.
- O split, desde 2008/09 e também em 2002/03 (liga_split), tem a fase regular de 33 rodadas e os grupos do título e de rebaixamento, com os pontos acumulados. A conferência usa a tabela final de 38 jogos; em 2024/25 e 2025/26, a da Section A seguida da da Section B. conferir_split confere os jogos do split com a matriz da seção, a RSSSF e a ESPN. Os play-offs da vaga europeia saem (cada clube faz 5 jogos no split). Em 2019/20, interrompida, o Linfield foi campeão pela média e o Institute caiu.
- A matriz foi corrigida em quatro pontos: os rótulos trocados em 1914/15 (Glentoran e Linfield) e em 1967/68 (Ards e Derry City), o link do Portadown em 1950/51 e o Ballymena de 1928/29 a 1933/34. No ogol, 9 jogos vinham com data, placar ou mando copiados de outro jogo (2006/07, 2008/09, 2015/16, 2016/17, 2018/19 e 2025/26). Também no ogol: um jogo repetido de 2010/11 ficou fora, os dois W.O. de 2016/17 entraram como decididos fora de campo e a derrota para os dois de 2014/15 entrou com os 3 gols contra. Não caíram: quem saiu até 1993/94 (não havia rebaixamento) e, em 2007/08, na passagem para 12 clubes, Larne, Portadown e Donegal Celtic.
- Hora (PE-55 e PE-57, 25/12/2026): o Coleraine x Institute de 01/11/2014 (a derrota para os dois, DERROTA_DOIS) fica com 15:00, a hora da ESPN, igual à do ogol (13:00 em Brasília). Em 2014/15 o ogol bate com a ESPN em 192 de 200 jogos. Onde o ogol e a ESPN discordam sem uma 3ª fonte, fica a ESPN: 62 jogos, a maior parte em 2008/09 e 2009/10 (o ogol bate com a ESPN em 92% e 90% dos jogos conferidos dessas temporadas) e em 2013/14 (95%). Vale conferir por amostra.

## 10. Arquivos

- Código: `coleta/nir-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_nir.py`.
- Fontes baixadas: `data/coleta/nir-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-nir-1/`.
- Pacote: `data/coleta/nir-1/pacote/`; relatório: `docs/coleta/nir-1.md`.
- Refazer do zero: `python coleta/nir-1/baixar.py ...` (ver o docstring), `python coleta/nir-1/importar.py`, `python coleta/comum-europa/testar_carga.py nir-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

