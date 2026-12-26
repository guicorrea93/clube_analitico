# Campeonato Irlandês (`irl-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/irl-1/pacote/` e do importador `coleta/irl-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/irl-1.md`.

## 1. O que temos

- **Edições:** 106, de 1921/22 a 2026.
- **Jogos:** 16189; **gols:** 48701; **gols com autor:** 3161 (6%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 50; **artilheiros:** 105 temporadas com artilheiro (125 linhas, com empates).
- **Classificação final:** 106 temporadas; **rodada a rodada:** 31 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2444 linhas, de 211 tabelas.
- **Observação da competição:** A liga da República da Irlanda desde 1921/22: a League of Ireland em divisão única (até 1984/85) e a Premier Division (desde 1985/86); de inverno até 2001/02, a temporada curta de transição 2002/03 e de ano civil desde 2003.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-rep-irlanda-116"): base dos jogos desde 1996/97, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de antes vêm vazias); as edições pelo id, porque o ogol dá o rótulo do ano do fim ("1997" = 1996/97) e repete "2003" (2002/03 e 2003); calendários em `data/cache/ogol-irl-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1921/22 a 1995/96, sem datas; depois, conferência jogo a jogo, com a trava do isr-1) e as tabelas (ordem oficial, punições, notas); os jogos extras pelo título (1961/62, 1970/71 e o triangular de 1992/93) pelo texto e pelas fichas dos artigos;
- Wikipédia (de): a matriz de resultados ("Kreuztabelle") de 1950/51, a temporada em que a matriz do artigo em inglês é cópia da de 1949/50 (MATRIZ_DE, PE-23); foot.dk (Irstilling.asp?SeasonID=30): a tabela final de 1950/51, a 3ª conferência dela (o site não tem os jogos da Irlanda);
- RSSSF: as tabelas finais de 1921/22 a 2006 (tablesi/ierhist.html) e as páginas das temporadas que existem (ier49, ier67, ier94 a ier09, ier2010 a ier2025; a de 2026 ainda não existe): conferência das tabelas e, nas rodadas, voto na conferência do ogol e a rodada dos jogos de 1995/96; os jogos anulados do Dublin City em 2006 (n/p); a lista de campeões (ierchamp.html) e a de artilheiros (iertops.html);
- football-data (/new/IRL.csv, 2012 a 2026): voto nos placares e a hora (a de Londres, convertida para a hora local); os jogos anulados do Monaghan United em 2012 (n/p); ESPN (irl.1, consulta de um dia, de 2009 a 2025; nada em 2008 e 2026): autores dos gols (só de 2009 a 2016 e em parte de 2021), hora, estádio e público.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números, e só com o mesmo número de jogos) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Matriz que não fecha com as duas tabelas (que concordam entre si): a classificação fica com os números publicados (observação na linha). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo; até 1983/84 a liga não tinha rebaixamento (os clubes eram eleitos), e ninguém fica como rebaixado. Pontos: 2 por vitória, menos 1981/82 (pontos por mando: vitória em casa 3, fora 4; empate em casa 1, fora 2; o ponto a mais de fora em `ajuste_pontos`), 1982/83 (3 por vitória) e desde 1993/94 (3 por vitória). Hora (ordem única das fontes, decisão do Guilherme de 25/12/2026): duas fontes que concordam valem contra uma; sem isso, a da ESPN, depois a do football-data, depois a do ogol.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 99 tabelas, confronto direto em 1, número de vitórias em 0, média de gols em 6).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 181 tabelas fecham com os jogos e 30 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1935/36, 1942/43, 1955/56, 1963/64, 1964/65, 1969/70, 1981/82, 1992/93, 1994/95.
- Temporadas com alguma tabela divergente: 1927/28, 1935/36, 1941/42, 1942/43, 1955/56, 1958/59, 1961/62, 1963/64, 1964/65, 1965/66, 1969/70, 1971/72, 1972/73, 1978/79, 1981/82, 1983/84, 1985/86, 1992/93, 1994/95, 2007, 2014.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 818 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 1194 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 750 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1278 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1329 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1995 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1942 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1977 | 40% | 0% | 50% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1847 | 100% | 65% | 100% | 10% | 0% | 0% | 0% | 6% | 0.0 |
| 2010s | 1889 | 100% | 100% | 100% | 94% | 0% | 0% | 0% | 54% | 0.0 |
| 2020s | 1170 | 100% | 100% | 100% | 83% | 0% | 0% | 0% | 5% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1921/22: 8 clubes
- 1922/23: 12 clubes
- 1923/24 a 1929/30: 10 clubes
- 1930/31 a 1931/32: 12 clubes
- 1932/33 a 1934/35: 10 clubes
- 1935/36 a 1939/40: 12 clubes
- 1940/41: 11 clubes
- 1941/42 a 1942/43: 10 clubes
- 1943/44 a 1947/48: 8 clubes
- 1948/49 a 1950/51: 10 clubes
- 1951/52 a 1961/62: 12 clubes
- 1962/63: 10 clubes
- 1963/64 a 1968/69: 12 clubes
- 1969/70 a 1976/77: 14 clubes
- 1977/78 a 1981/82: 16 clubes
- 1982/83 a 1983/84: 14 clubes
- 1984/85: 16 clubes
- 1985/86 a 2001/02: 12 clubes
- 2002/03 a 2004: 10 clubes
- 2005 a 2008: 12 clubes
- 2009 a 2011: 10 clubes
- 2012 a 2017: 12 clubes
- 2018 a 2026: 10 clubes

**Pontos por vitória:**

- 1921/22 a 1980/81: 2
- 1981/82 a 1982/83: 3
- 1983/84 a 1992/93: 2
- 1993/94 a 2026: 3

**Nome oficial:**

- 1921/22 a 1984/85: League of Ireland
- 1985/86 a 2026: League of Ireland Premier Division

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1961/62: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 1970/71: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 1992/93: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 99 temporadas
- pontos, média de gols (goal average): 6 temporadas
- jogo único; empate, jogo extra: 3 temporadas
- pontos, confronto direto, saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1925/26: punições: Cork +2 pontos; Bohemian -2 pontos
- 1941/42: punições: St James's Gate +2 pontos; Limerick -2 pontos
- 1956/57: punições: Shelbourne -2 pontos
- 1961/62: punições: Cork Hibernians +1 pontos; Limerick -1 pontos
- 1971/72: punições: Shelbourne +2 pontos; Athlone Town -2 pontos
- 1972/73: punições: Limerick -2 pontos; Sligo Rovers +2 pontos
- 1978/79: punições: Drogheda United +2 pontos; Limerick +1 pontos; Finn Harps -2 pontos; Thurles Town +2 pontos; Cork Celtic -3 pontos
- 1981/82: pontos por mando (a experiência de 1981/82): vitória em casa 3, fora 4; empate em casa 1, fora 2 (o ponto a mais das vitórias e dos empates fora em ajuste_pontos; Wikipédia e RSSSF)
- 1991/92: punições: Drogheda United -1 pontos
- 1995/96: punições: Cork City -3 pontos
- 2001/02: punições: St Patrick's Athletic (Dublin) -15 pontos
- 2005: punições: Shamrock Rovers -8 pontos
- 2006: punições: Bohemian -3 pontos
- 2007: punições: Longford Town -6 pontos
- 2008: punições: Cork City -10 pontos; Drogheda United -10 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Shamrock Rovers: 23
- Shelbourne: 14
- Dundalk: 14
- Bohemian: 11
- St Patrick's Athletic (Dublin): 8
- Waterford: 6
- Cork United: 5
- Drumcondra: 5
- Sligo Rovers: 3
- Cork City: 3
- St James's Gate: 2
- Cork Athletic: 2
- Limerick: 2
- Athlone Town: 2
- Derry City: 2
- Dolphin (Dublin): 1
- Cork Hibernians: 1
- Cork Celtic: 1
- Drogheda United: 1

**Rebaixamentos:** 77 no total; quem mais caiu: Drogheda United (9), University College Dublin (7), Finn Harps (6), Bray Wanderers (6), Waterford (6).

**Punições em pontos:**

- 1925/26: Cork +2
- 1925/26: Bohemian -2
- 1941/42: St James's Gate +2
- 1941/42: Limerick -2
- 1956/57: Shelbourne -2
- 1961/62: Cork Hibernians +1
- 1961/62: Limerick -1
- 1971/72: Shelbourne +2
- 1971/72: Athlone Town -2
- 1972/73: Limerick -2
- 1972/73: Sligo Rovers +2
- 1978/79: Drogheda United +2
- 1978/79: Limerick +1
- 1978/79: Finn Harps -2
- 1978/79: Thurles Town +2
- 1978/79: Cork Celtic -3
- 1991/92: Drogheda United -1
- 1995/96: Cork City -3
- 2001/02: St Patrick's Athletic (Dublin) -15
- 2005: Shamrock Rovers -8
- 2006: Bohemian -3
- 2007: Longford Town -6
- 2008: Cork City -10
- 2008: Drogheda United -10

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/irl-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2006 · Shelbourne:** o campeão foi rebaixado pela liga para a First Division de 2007 por causa das dívidas, e o Waterford United, que tinha perdido a barragem, ficou com a vaga (Wikipédia: "Shelbourne were subsequently demoted to the First Division ... because of their financial difficulties"; "Waterford United lost promotion/relegation play-off but subsequently replaced Shelbourne")
- **2009 · Cork City:** expulso da Premier Division depois que a holding do clube foi liquidada pela Justiça (Wikipédia: "Cork City were expelled from Premier Division after its holding company was wound up by the High Court"); o clube recomeçou na First Division de 2010
- **2009 · Derry City:** expulso da Premier Division por pagar os jogadores com contratos paralelos, decisão tomada depois do fim da temporada (Wikipédia: "Derry City were expelled from Premier Division after accusations of making extra payments to players using unofficial secondary contracts"); o clube recomeçou na First Division de 2010; o Bray Wanderers, que tinha perdido a barragem, ficou
- **2010 · Sporting Fingal:** desistiu da liga por problemas financeiros pouco antes da temporada de 2011 e se dissolveu (Wikipédia, tabela de 2010: "Sporting Fingal withdrew from League of Ireland due to financial difficulties shortly before the 2011 League of Ireland Premier Division")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1940/41:** Cork United e Waterford empataram em 30 pontos; o jogo extra pelo título (Mardyke, 11/05/1941) não houve: o Waterford recusou as condições, e o título foi dado ao Cork United (Wikipédia: "Waterford refused to compete due to a failure to agree terms for the playoff and Cork United were subsequently awarded the title")
- **1992/93:** a matriz do grupo dos 6 primeiros (rodadas 23 a 32) vem com os rótulos trocados (Bohemians e Cork City; Derry City, Shelbourne e Dundalk em rodízio): corrigidos, os cinco fecham com as tabelas da RSSSF (1ª e 2ª fase) e da Wikipédia (PERMUTA_MATRIZ) / a ordem oficial põe os 6 do grupo de cima à frente dos 6 de baixo, pelos pontos dentro de cada grupo (Limerick, 6º com 27 pontos, à frente do St Patrick's Athletic, 7º com 30): nenhum critério de uma tabela só a reproduz
- **1993/94:** a ordem oficial põe os 6 do grupo de cima à frente dos 6 de baixo, pelos pontos dentro de cada grupo (Bohemians, 6º com 41 pontos, à frente do Monaghan United, 7º com 47): nenhum critério de uma tabela só a reproduz
- **1961/62:** a tabela da RSSSF conta o Cork Hibernians x Limerick anulado como vitória e derrota (9-7-6 e 10-4-8); a da Wikipédia, como empate com o ponto passado (8-8-6 e 10-5-7, ajuste de +1 e -1): os pontos são os mesmos

## 8. O que não deu para coletar

- **Datas de 1921/22 a 1995/96:** o ogol não tem os jogos, e a matriz da Wikipédia não traz datas; as páginas da RSSSF dessas temporadas só têm tabelas (a de 1995/96 dá as rodadas, sem o dia).
- **Placar de uma fonte só de 1921/22 a 1995/96:** a matriz da Wikipédia, conferida só pelos totais das tabelas da Wikipédia e da RSSSF.
- **1950/51 de uma fonte só, sem datas:** a matriz do artigo em inglês é a de 1949/50, a RSSSF não tem a página da temporada e o foot.dk (a fonte que o artigo cita) só tem a tabela final e o artilheiro; os jogos vêm da matriz do artigo em alemão (Kreuztabelle), que fecha exatamente com as três tabelas finais (PE-23).
- **Placar dos jogos anulados do Dublin City (2006) e do Monaghan United (2012):** o ogol e a matriz da Wikipédia não têm os jogos. Eles entram sem placar (n/p), com o placar de campo na observação, fora das tabelas (decisão do Guilherme, 24/12/2026): os do Dublin City pelas rodadas da RSSSF (ier06.html, com a rodada e a data); os do Monaghan pelo football-data (data e hora), conferidos com a matriz da RSSSF (ier2012.html, que não tem datas). Os dois clubes ficam no fim da classificação, sem números.
- **Autores dos gols antes de 2009, de 2017 a 2020 e de 2022 a 2026, e os cartões:** a ESPN não traz os lances nesses anos (nem os cartões em nenhum); a RSSSF traz os autores nas páginas de 1999/2000 a 2009 (fonte possível para depois).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1921/22 a 1995/96. O ogol não tem esses jogos, e a base é a matriz da Wikipédia, de uma fonte só para os placares, conferida só pelos totais das tabelas da Wikipédia e da RSSSF. Autores dos gols só da ESPN, de 2009 a 2016 e em parte de 2021, e sem cartões: a ESPN não traz os cartões desta liga. A RSSSF traz os autores nas páginas de 1999/2000 a 2009, fonte possível para depois.
- 1950/51 tem os 90 jogos da matriz da Wikipédia em alemão (Kreuztabelle), sem datas e de uma fonte só para os placares. A matriz do artigo em inglês é cópia da de 1949/50, a RSSSF não tem a página da temporada e o foot.dk, a fonte que o artigo cita, só tem a tabela final e o artilheiro. A matriz alemã fecha exatamente com as tabelas finais da Wikipédia, da RSSSF e do foot.dk, que concordam (PE-23, 25/12/2026). O Dublin City (2006) e o Monaghan United (2012) desistiram no meio da temporada e tiveram os jogos anulados. Os jogos anulados deles entram sem placar (n/p), com o placar de campo na observação, fora das tabelas (decisão do Guilherme, 24/12/2026). Os 17 do Dublin City vêm das rodadas da RSSSF (ier06.html), com rodada e data. Os 14 do Monaghan vêm do football-data (data e hora), conferidos com a matriz da RSSSF (ier2012.html). Os dois clubes ficam no fim da classificação, sem números.
- 8 temporadas da matriz não fecham com as duas tabelas publicadas, que concordam entre si: 1935/36, 1942/43, 1955/56, 1963/64, 1969/70, 1981/82, 1992/93 e 1994/95. Quase sempre é um ou dois gols, e ficam os números publicados; nas 6 primeiras, a Kreuztabelle da Wikipédia em alemão é igual à matriz em inglês. Em 1944/45, 1945/46, 1948/49 e 1949/50, 6 placares da matriz em inglês saem pelos da Kreuztabelle alemã, com os quais essas temporadas fecham (CORRIGE_MATRIZ, 25/12/2026). Em outras 13, só uma das tabelas tem erro de digitação. Em 1961/62, 1971/72 e 1972/73, a RSSSF conta como vitória o jogo com os pontos passados.
- Fora do escopo (decisão do Guilherme, 22/12/2026): a Irish League de antes de 1921 (a da Irlanda do Norte, nir-1), as barragens com a First Division e 2027.
- Sem hora de 1996/97 a 2000/01 e em parte de 2005 e 2006: o ogol só tem a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília), e esses jogos não têm outra fonte de hora (a PE-55 não tem o que encher). Desde 2009, a hora local segue a ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem contra uma; sem isso, a da ESPN, depois a do football-data, depois a do ogol. 110 jogos ficaram com a hora da ESPN ou do football-data no lugar da do ogol.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 1996/97, com as edições pelo id (OGOL_ID: o rótulo é o ano do fim, e "2003" se repete para 2002/03 e 2003). Ele é conferido com a matriz da Wikipédia (trava do isr-1), com o football-data (2012 a 2026) e com as rodadas da RSSSF (voto). Antes de 1996/97, a matriz, conferida com ierhist.html e com as páginas das temporadas. Pontos: 2 por vitória, menos 1981/82 (pontos por mando, CASA_FORA: o ponto a mais de fora fica em ajuste_pontos) e 1982/83 (3). Desde 1993/94, 3 por vitória.
- 1992/93 e 1993/94 lidos como uma liga só (SO_A_LIGA, 32 jogos; os dois grupos da RSSSF juntados numa tabela). Jogos extras pelo título (EXTRA_TITULO): 1961/62, 1970/71 e o triangular de 1992/93, com o Cork City em 1º por POSICAO_OFICIAL. 1940/41 com o título dado sem jogo. Matriz corrigida: 1950/51 é cópia da de 1949/50 (MATRIZ_COPIADA), e os jogos vêm da Kreuztabelle da Wikipédia em alemão (MATRIZ_DE, PE-23), que nas temporadas vizinhas é igual à matriz em inglês (1951/52 e 1952/53, os 90 placares). A mesma Kreuztabelle corrige 6 placares em 1944/45, 1945/46, 1948/49 e 1949/50 (CORRIGE_MATRIZ), com os quais essas temporadas fecham com as duas tabelas. 1992/93 tem os rótulos do grupo de cima trocados (PERMUTA_MATRIZ, provado pelas tabelas da RSSSF da 1ª e da 2ª fase). 1940/41 troca Brideville e Limerick (TROCA_MATRIZ). 1941/42 e 1961/62 têm o resultado de campo sem os gols e os pontos passados (PONTOS_PASSADOS). 1922/23 tem o empate dado pela liga.
- ogol corrigido pela RSSSF e pelas duas tabelas: Shamrock Rovers 3-1 Derry City em 1997/98, e Derry 0-0 Drogheda em 2006 (placar e as rodadas 7 e 29 trocadas). Não caíram: ninguém até 1983/84 (a liga era por eleição); Shelbourne em 2006 (rebaixado por dívidas), Cork City e Derry City em 2009 (expulsos) e Sporting Fingal em 2010 (desistiu). Identidade 1: Cork United (1940-48) e Cork Athletic separados, Cork City (1938) à parte. Dolphin, Olympia e St Patrick's Athletic levam "(Dublin)", porque o nome já existe em outro país do banco. Os jogos anulados do Dublin City (2006) e do Monaghan United (2012) estão como n/p (JOGOS_ANULADOS). 2006 vem das rodadas da RSSSF. 2012 vem do football-data, com a rodada do ogol em que o adversário folga. O Sligo 1-3 Monaghan da matriz da RSSSF é o jogo da copa e fica de fora (ANULADOS_FORA).
- D-228 e D-245 (25 e 26/12/2026): de 1996/97 a 1998/99, 196 jogos estão em rodadas de vários dias da RSSSF ('Round 13 [Nov 21-23]'). 187 foram casados um a um com o ogol (mesmo par e placar; a mesma rodada ou a data mais perto). 176 ficam com o dia do ogol e 'data entre ... (a página dá só o intervalo; dia do ogol)'. Os 11 em que o ogol dá um dia fora do intervalo (sempre o dia anterior, quase sempre a sexta, o dia que o ogol dá quando não tem a hora) ficam sem data e sem hora, com '...; o ogol dá DD/MM/AAAA, fora dele' (intervalos.decidir). A data no começo da nota do jogo ('[Jan 28; originally abandoned ...]') vale como a do jogo e anula o intervalo. A trava 'pontos fora de ordem' tem declarado o split depois do 6º em 1992/93 e 1993/94 (EXCECOES_ORDEM).

## 10. Arquivos

- Código: `coleta/irl-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_irl.py`.
- Fontes baixadas: `data/coleta/irl-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-irl-1/`.
- Pacote: `data/coleta/irl-1/pacote/`; relatório: `docs/coleta/irl-1.md`.
- Refazer do zero: `python coleta/irl-1/baixar.py ...` (ver o docstring), `python coleta/irl-1/importar.py`, `python coleta/comum-europa/testar_carga.py irl-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

