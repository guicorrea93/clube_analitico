"""Gera a documentação completa da coleta Europa em coleta/comum-europa/documentacao/.

Uma ficha por liga (<slug>.md) e o índice (README.md). Tudo sai do que existe de fato:
- do pacote (data/coleta/<slug>/pacote/): o que cada campo cobre, década a década; formato do campeonato ao longo do
  tempo; campeões; punições; rebaixados; artilheiros; conferência com as tabelas publicadas;
- do importador (coleta/<slug>/importar.py): todas as correções e decisões tomadas, com o motivo (CORRECOES, TRIBUNAL,
  ACRESCIMOS, NAO_REBAIXADOS, EXPLICACOES...);
- do relatório (docs/coleta/<slug>.md): o que não deu para coletar;
- de PENDENCIAS, LIMITES e REVISAO, abaixo (à mão): o que falta, o que é limite de fonte e o que está com a
  revisão.

Rode depois de cada importação: python coleta/comum-europa/documentar.py
"""
from __future__ import annotations

import csv
import importlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SAIDA = AQUI / "documentacao"
LIGAS = ["eng-1", "esp-1", "ita-1", "ger-1", "fra-1", "por-1", "ned-1", "sco-1", "bel-1", "tur-1", "gdr-1", "gre-1", "cze-1", "tch-1", "pol-1", "nor-1", "den-1", "cyp-1", "sui-1", "aut-1", "hun-1", "cro-1", "swe-1", "rou-1", "ukr-1", "aze-1", "isr-1", "svn-1", "svk-1", "bul-1", "srb-1", "yug-1", "rus-1", "isl-1", "irl-1", "arm-1", "lva-1", "bih-1", "kvx-1", "fin-1", "kaz-1", "mda-1", "fro-1", "alb-1", "mkd-1", "blr-1", "ltu-1", "gib-1", "and-1", "mlt-1", "est-1", "geo-1", "nir-1", "lux-1", "mne-1", "wal-1", "smr-1", "urs-1"]

# o que falta em cada liga (manter à mão; a ordem geral está em COMECE-AQUI.md). Rodada de 24/11/2026: nada em aberto na
# coleta; o que sobrou ou é limite de fonte (LIMITES, fechado) ou está com o agente de revisão (REVISAO)
PENDENCIAS: dict[str, list[str]] = {}

# limites de fonte: nenhuma fonte em lote tem o dado; fechado na coleta (só volta com uma fonte nova, jogo a jogo)
LIMITES: dict[str, list[str]] = {
    "eng-1": [
        "Autores dos gols e cartões antes de 2001/02: nenhuma fonte em lote; seria jogo a jogo (ficha do ogol).",
        "Nomes de jogadores da ESPN: os casos em formato de documento (sobrenomes na frente) que repetem um "
        "jogador com o nome de jogo no mesmo clube e temporada foram trocados "
        "(coleta/comum-europa/nomes_jogadores.py, aplicado em todas as ligas; varredura de 24/11/2026). Os "
        "outros ~2 mil nomes de 3 palavras ou mais são quase todos nomes de verdade (\"Kevin De Bruyne\"); a "
        "ESPN não dá o código do jogador para conferir um a um.",
        "Hora local de Londres (PE-T1): de 2001/02 em diante, a da ESPN e a do football-data; quando as duas "
        "diferem, fica a que o ogol confirma e, sem isso, a da ESPN (PE-57). Em 1999/00 e 2000/01 entra a hora "
        "do ogol (PE-55), conferida com o calendário do transfermarkt (99 de 99 e 375 de 379 jogos iguais), e 7 "
        "jogos dessas duas temporadas ficam sem hora. Antes de 1999/00 não há hora: em 1993/94 o ogol dá 1 hora "
        "a menos que o transfermarkt, de 1992/93 a 1998/99 o transfermarkt quase não tem a hora e, antes disso, "
        "o ogol só tem a hora desconhecida.",
    ],
    "esp-1": [
        "Autores dos gols e cartões antes de 2001/02: a RSSSF tem de 2000/01 em diante; antes, jogo a jogo "
        "(ficha do ogol).",
        "Hora local (Madri, ou Canárias nos jogos em casa do Las Palmas e do Tenerife): de 2001/02 em diante, a "
        "da ESPN e a do football-data, na ordem da PE-57. A hora do ogol entra nos 12 jogos em que a ESPN dá a "
        "hora falsa e em 3 jogos sem as duas, em 2004/05 e 2007/08 (PE-55: o ogol bate com a ESPN e o "
        "football-data em 95,9% e 97,6%). Antes de 2001/02 não há hora, porque o ogol quase só tem a hora "
        "desconhecida.",
    ],
    "ita-1": [
        "Autores dos gols e cartões antes de 2001/02: jogo a jogo (ficha do ogol).",
        "Era antiga (1898 a 1928/29, IT-017, em antigo.py): 29 edições pela Wikipédia em italiano. 138 jogos sem "
        "data: 124 vêm só do Tabellone (matriz, sem data) e 14 têm a data em branco, \"???\" ou \"a tav.\" no "
        "calendário; em 1927/28 a Wikipédia dá \"11 dic.\" a duas rodadas seguidas do Grupo B (9 clubes com 2 "
        "jogos no dia); 36 classificações de grupo diferem dos jogos (quase todas em 1 ou 2 gols, ou um jogo que "
        "o calendário não traz), listadas no relatório. A RSSSF (italhist98-25.html e ital24-29.html, em "
        "data/coleta/ita-1/rsssf-antigo/) só tem tabelas a partir de 1909/10; o próximo passo seria o Almanacco "
        "Illustrato.",
        "Era antiga: a classificação final de cada edição é montada (campeão do albo d'oro, depois a fase "
        "alcançada e a posição no grupo); não há classificação oficial além do campeão.",
        "D-247 nas eras antigas (1898 a 1928/29, 'sem classificação oficial além do campeão'): a ordem segue a "
        "fase alcançada, depois a seção e a posição no grupo, mesmo com seções de tamanhos diferentes (12 "
        "temporadas). Não foi trocada pelos pontos por jogo: a estrutura em árvore (Norte e Sul, seções, grupos "
        "nacionais) não define uma mesma fase. Fica para o Guilherme.",
    ],
    "ger-1": [
        "Autores dos gols: RSSSF (1963/64-1998/99, só os jogos em que a soma fecha, cerca de 97%), ficha do ogol "
        "(1999/00, 2000/01 e os jogos em que a ESPN falta ou não fecha) e ESPN (2001/02+). Os jogos que nenhuma "
        "das três fecha ficam sem autor; cartões só pela ESPN.",
        "Era antiga (1902/03-1962/63, em antigo.py): entra só a fase final; as ligas regionais (Oberligen, "
        "Gauligen e as ligas de antes) ficam de fora (são outras competições, por região).",
        "Era antiga: gols com autor só nas partidas com ficha (football box) na Wikipédia, quase sempre a final; "
        "não há lista de artilheiros da fase final.",
        "Era antiga: a classificação final é o campeão, o vice e depois a fase alcançada (na mesma fase, posição "
        "no grupo e campanha); não existe classificação oficial além do campeão e do vice.",
        "Hora local de Berlim (PE-T1): de 2001/02 em diante, a da ESPN e a do football-data, na ordem da PE-57. "
        "De 1980/81 a 2000/01 entra a hora do ogol (PE-55), conferida com o calendário do transfermarkt (de "
        "95,7% a 99,3% de jogos iguais em cada temporada). Em 1986/87, 1989/90 e 1991/92 o ogol bate com o "
        "transfermarkt em 92,2%, 93,2% e 94,8%, abaixo dos 95%, e por isso a hora do ogol entra jogo a jogo, só "
        "nos 867 jogos em que o transfermarkt dá a mesma hora (PE-63, decisão do Guilherme de 26/12/2026). Ficam "
        "sem hora 101 jogos dessas três temporadas (60 com outra hora no transfermarkt e 41 sem a hora dele) e "
        "os 117 jogos das outras temporadas em que o transfermarkt dá outra hora. Antes de 1980/81 não há hora, "
        "porque o ogol só tem a hora desconhecida.",
    ],
    "fra-1": [
        "Autores dos gols e cartões antes de 2001/02: jogo a jogo (ficha do ogol).",
        "Datas dos 356 jogos dos anos 1930 que nenhuma fonte tem.",
        "Revisão FR-009 (decisão PE-53, 24/12/2026): nos 99 jogos de 1948/49 a 1998/99 em que o transfermarkt e "
        "o ogol diferem da base por 1 ou 2 dias, fica a data da base. A lista, com a 3ª fonte quando há (6 "
        "jogos, nos artigos de temporada da Wikipédia fr), está no relatório (seção \"Datas com 1 ou 2 dias de "
        "diferença\") e em data/coleta/fra-1/correcoes/datas_1_2_dias.csv. Só o jornal (L'Équipe na Gallica) "
        "decidiria, jogo a jogo.",
        "Revisão FR-017: em 1935/36 e 1937/38, o jornal do dia seguinte decidiu (Gazette de Lausanne e Journal "
        "de Genève). Em 1945/46 (Bordeaux x Sète) e 1950/51 (Lille x Toulouse), a Wikipédia fr e o "
        "pari-et-gagne.com dão o outro mando ou placar e fica a base, anotada em EXPLICACOES. Edições do Journal "
        "de Genève a conferir no letempsarchives.ch: JDG_1945_09_03 (p. 2?), JDG_1946_01_21, JDG_1950_09_25 (p. "
        "6) e JDG_1951_02_12 (p. 5). Em 25/12/2026 o PDF respondeu 429 em 3 tentativas espaçadas; tentar de novo "
        "outro dia com `baixar.py jornais`.",
        "Revisão FR-005: a vitória do Marseille sobre o Bordeaux em 27/10/1946 (0-0 no tribunal) vem das tabelas "
        "das Wikipédias e fecha com elas; só o L'Équipe de 28/10/1946 decidiria.",
        "Árbitro: os arquivos do football-data da França não trazem (revisão FR-022); seria jogo a jogo pelo "
        "transfermarkt.",
        "Hora (PE-T1, hora de Paris): só em 1996/97 e de 2001/02 em diante. Em 1997/98 e 1998/99 o ogol dá 1 "
        "hora a mais que o transfermarkt e a Wikipédia fr. Antes, o ogol quase só tem o 00:00 (hora "
        "desconhecida) ou uma hora que não é a de Brasília (1946/47-1950/51). Esses jogos ficam sem hora.",
    ],
    "por-1": [
        "Autores dos gols: RSSSF (1999/00-2005/06, onde a soma fecha), ficha do ogol (2001/02, que a RSSSF não "
        "traz, e os jogos em que a ESPN falta ou não fecha) e ESPN (2006/07+). Antes de 1999/00, nenhuma fonte "
        "em lote. Sem autor ficam 103 jogos de 2001/02 e 27 de 2010/11 (a ficha do ogol também não fecha).",
        "Árbitro (revisão PT-020): pela ficha do transfermarkt de cada jogo, de 1989/90 em diante (10.840 dos "
        "10.868 jogos; antes, nenhuma fonte em lote: numa amostra de 1975/76 a 1988/89 nenhuma ficha traz o "
        "árbitro). Ficam sem árbitro 28 jogos: 26 fichas sem o árbitro e 2 de placar diferente do pacote "
        "(Benfica x Leça e Leça x Boavista, 1995/96). Uma grafia por pessoa (perfil do transfermarkt, com os "
        "acentos; correções em GRAFIA e MESMA_PESSOA de coleta/por-1/tm_arbitros.py), conferida com a ficha do "
        "ogol em 721 jogos (719 iguais). Onde as duas diferem, fica o transfermarkt, sem terceira fonte: "
        "Belenenses x V. Setúbal de 02/06/1994, Sporting x V. Guimarães de 08/11/2010 e 4 jogos de 2022/23 do "
        "Bruno Costa (perfil 37361). Público: o da ESPN; nos jogos sem ele, o do transfermarkt (5.750 jogos, de "
        "1989/90 em diante).",
        "Revisão PT-010: o Belenenses x Sporting de 1938/39 fica em 26/02/1939, pelo Diário de Lisboa de "
        "27/02/1939 (casacomum.org, cota 05764.028.07194; o ogol e o transfermarkt davam 06/02/1939). O "
        "Académico do Porto x Sporting de 1939/40 segue com a data do ogol, 04/02/1940, embora o Diário de "
        "Lisboa de 05/02/1940 mostre que nesse dia o Sporting jogou no Lumiar: nenhuma fonte achada dá o dia "
        "certo (anotado em EXPLICACOES).",
        "Hora (PE-T1): de 1996/97 em diante, na hora de Lisboa (Açores nos jogos em casa do Santa Clara). Antes, "
        "o ogol traz a hora local sem converter (1935/36-1953/54, conferido com o transfermarkt) ou o 00:00 "
        "(hora desconhecida), e o transfermarkt quase não tem hora. Esses jogos ficam sem hora.",
    ],
    "sco-1": [
        "Autores dos gols e cartões antes da ESPN (2001/02): jogo a jogo (ficha do ogol).",
        "Rodada vazia até os anos 1930 em várias temporadas: não havia rodadas fixas (como no Inglês) e o ogol não traz.",
        "Datas: o ogol grava o ano \"0000\" nos jogos antigos; o ano sai da temporada, e os 86 sem dia nem mês vêm do "
        "fitbastats (2 de 1890/91 ficam sem data: Abercorn x Cowlairs e Cambuslang x Abercorn, clubes sem página lá).",
        "Três placares em que duas fontes concordam contra outras duas (1891/92, 1924/25, 1938/39): fica o do ogol até um "
        "jornal da época decidir (SCO1-007).",
        "1938/39 (D-62): caem Queen's Park e Raith Rovers; St Johnstone, Ayr United, Albion Rovers e Arbroath só ficaram "
        "fora da Divisão A na reorganização de 1946.",
        "Hora (PE-T1): de 2000/01 em diante, na hora do Reino Unido. 2000/01 vem só do ogol, sem uma 2ª fonte. "
        "Antes, o ogol só tem o 00:00 (hora desconhecida).",
    ],
    "ned-1": [
        "Datas com 1 dia de diferença do transfermarkt (sábado x domingo) em 1975/76 (56 jogos), 1979/80 (cerca de 120), "
        "1984/85 (95) e 1993/94 (83), com o mesmo placar: a base (engsoccerdata) concorda com o ogol ou com o "
        "football-data; sem uma 3ª fonte (jornais da época, Delpher), ficam as da base (NED1-004).",
        "Era antiga (1888/89-1955/56, em antigo.py): de 1888/89 a 1896/97 e nas temporadas sem a fase final legível na "
        "RSSSF, só o campeão e a tabela da Eerste Klasse, sem jogos; os jogos da fase final vêm da matriz da RSSSF, sem data "
        "(datados só em 1954/55 e 1955/56). As ligas regionais ficam de fora.",
        "Era antiga: tabelas da fase final que não fecham com os jogos por erro de digitação da RSSSF (1906/07, 1922/23, "
        "1923/24); ficam anotadas no relatório.",
        "Autores dos gols e cartões antes de 2001/02: jogo a jogo (ficha do ogol).",
        "Hora (PE-T1): de 2001/02 em diante, na hora de Amsterdã (football-data, ESPN e, em 4 jogos, ogol). Antes, "
        "nenhuma fonte em lote tem a hora.",
    ],
    "bel-1": [
        "Antes de 1960/61: jogos só pela matriz da Wikipédia, sem data nem rodada (o ogol não tem); quando a "
        "soma não fecha com a tabela da RSSSF, a classificação final fica com os números publicados (observação "
        "na linha).",
        "1898/99, 1899/00, 1901/02, 1902/03 e 1903/04 (grupos): só as tabelas da RSSSF e os jogos finais e de "
        "desempate; sem os jogos dos grupos e sem classificação oficial além do campeão e do torneio final.",
        "Autores dos gols e cartões: só com a ESPN (2006/07+), que não tem lances de 2011/12 a 2014/15 nem dos "
        "play-offs; antes e nesses anos, jogo a jogo (ficha do ogol).",
        "Jogos de play-off de acesso e rebaixamento contra clubes da 2ª divisão (até 2008/09) ficam de fora; "
        "desde 2016/17 os clubes da 2ª divisão no play-off europeu entram nos jogos, mas não na classificação "
        "final.",
        "Artilheiros só desde 1945/46 (lista da RSSSF).",
        "Hora local de Bruxelas (PE-T1): a da ESPN e a do football-data, na ordem da PE-57. Onde as duas faltam, "
        "entra a hora do ogol (PE-55), só nas temporadas em que ela bate com outra fonte em 95% ou mais: "
        "1988/89, 1989/90, 1997/98, 1998/99 e 2005/06, conferidas com o calendário do transfermarkt, e os jogos "
        "de play-off de 2009/10 em diante, conferidos com a ESPN e o football-data da mesma temporada. Em "
        "2004/05 o ogol bate com o transfermarkt só em 94,3%, e por isso a hora do ogol entra jogo a jogo, só "
        "nos 263 jogos em que o transfermarkt dá a mesma hora (PE-63, decisão do Guilherme de 26/12/2026). Os "
        "outros 41 ficam sem hora (16 com outra hora no transfermarkt e 25 sem a hora dele). Não há hora antes "
        "de 1988/89, de 1990/91 a 1996/97 e de 1999/00 a 2003/04. Em 1994/95 o ogol dá 1 hora a menos que o "
        "transfermarkt. Os play-offs de 2012/13 e 2015/16 e os jogos que faltam de 2007/08 também ficam sem "
        "hora, porque o ogol erra 1 hora em parte dessas temporadas.",
    ],
    "gdr-1": [
        "Autores dos gols, público e estádio dos jogos da Oberliga: a RSSSF traz só o placar; fonte possível: as "
        "fichas do weltfussball.de ou o arquivo do jornal Neues Deutschland, jogo a jogo.",
        "1948 e 1949: só a fase final (mata-mata entre os campeões estaduais); os campeonatos estaduais ficam de "
        "fora.",
        "Punições de pontos (1961/62 Erzgebirge Aue, 1967/68 Vorwärts Frankfurt/Oder, 1973/74 Stahl Riesa): só "
        "quando a RSSSF e a Wikipédia concordam, ou com a fonte em PUNICOES (GDR1-002); o motivo de cada uma não "
        "está nas fontes.",
        "Datas: 1949/50 sem datas (a RSSSF não dá) e a rodada 16 de 1971/72 sem a linha de data; as outras "
        "rodadas pela linha de data da RSSSF, nunca com a data da rodada anterior (GDR1-001).",
        "Jogos extras fora da tabela (GDR1-003): desempates de 1949/50 (12º lugar), 1950/51 e 1952/53 (título) e "
        "o play-off do rebaixamento de 1983/84 (sem data na RSSSF).",
        "Escudos (CL4-036): o ogol tem a liga (\"Liga da Rep. Democrática Alemã\", "
        "/competicao/liga-da-rep-democratica-alema/1662), mas só com os jogos de 1984/85 a 1990/91, sem data. Os "
        "nomes do ogol de 20 dos 52 clubes estão em nomes_fonte e os calendários em data/cache/ogol-gdr-1/. Os "
        "32 clubes que só jogaram antes de 1984/85 precisam de outra fonte de escudo (páginas da Wikipédia no "
        "baixar_escudos.py do agente 1).",
    ],
    "tur-1": [
        "Era antiga (antes de 1959, em antigo.py): os jogos do Şampiyonası de 1924 a 1935 e as matrizes da Millî "
        "Küme não têm data (só as fichas trazem).",
        "1962/63: os jogos do grupo de classificação (7º a 9º de cada grupo) não estão no ogol nem na Wikipédia "
        "(en e tr); entra a tabela.",
        "Autores dos gols e cartões: só com a ESPN (2006/07+), que quase não tem lances de 2011/12 a 2014/15 nem "
        "dos play-offs de 2011/12; antes e nesses anos, jogo a jogo (ficha do ogol).",
        "Placares do ogol que só a matriz da Wikipédia contesta nas temporadas antigas (sem football-data nem "
        "engsoccerdata antes de 1994/95): ficam os do ogol, que fecham com as tabelas.",
        "Hora local de Istambul (PE-T1): de 2006/07 em diante, a da ESPN e a do football-data; quando as duas "
        "diferem, fica a que o ogol confirma e, sem isso, a da ESPN (PE-57). De 2001/02 a 2005/06 o ogol bate "
        "com o calendário do transfermarkt em no máximo 88,5% dos jogos (quase sempre dá 1 hora a mais), abaixo "
        "dos 95% da PE-55. Em 2005/06 a hora do ogol entra jogo a jogo, só nos 261 jogos em que o transfermarkt "
        "dá a mesma hora (PE-63, decisão do Guilherme de 26/12/2026), e 45 ficam sem hora (34 com outra hora no "
        "transfermarkt e 11 sem a hora dele). De 2001/02 a 2004/05 e antes não há hora. Pela PE-55, só 6 jogos "
        "ganharam a hora do ogol, em 2006/07, 2010/11 e 2014/15.",
    ],
    "gre-1": [
        "1959/60 a 1992/93: jogos sem data nem rodada (só a matriz da RSSSF e a da Wikipédia; o ogol não tem "
        "esses jogos). Rodadas de 1994/95 a 1996/97: o ogol não traz.",
        "Era antiga (1927/28-1958/59, em antigo.py): só a fase nacional entre os campeões regionais; as ligas "
        "regionais, a fase semifinal de 1955/56 e as eliminatórias inter-regionais ficam de fora. Datas só nas "
        "finais e em 1929/30 e 1945/46.",
        "Era antiga: em 1954/55 e 1955/56 as tabelas da RSSSF e da Wikipédia concordam entre si e não fecham com "
        "nenhuma matriz (diferenças de 1 a 4 gols); só o jornal da época decidiria.",
        "Autores dos gols e cartões: só com a ESPN (2006/07+), que quase não tem lances de 2011/12 a 2014/15; "
        "antes, só as fichas dos jogos-desempate da Wikipédia.",
        "Jogos de acesso e rebaixamento contra clubes da 2ª divisão ficam de fora (1959/60, 1967/68, 1968/69, "
        "2000/01 a 2003/04, 2013/14, 2018/19 a 2021/22).",
        "Play-off europeu de 2015/16: a tabela da Wikipédia dá 1 gol a menos a AEK (pró) e Panionios (contra) "
        "que os jogos do ogol; sem terceira fonte (a ESPN e o football-data não têm os play-offs), fica o ogol.",
        "1997/98 e 1999/00: fora dos intervalos da RSSSF, o ogol põe a rodada num dia só e o football-data dá "
        "outro dia. Em 1999/00, 58 jogos ficam com o dia da RSSSF e do football-data, que concordam (parecer de "
        "26/12/2026, item 5). Os de 1997/98 (a página não dá datas) e os de 1999/00 sem a RSSSF a favor ficam "
        "com o dia do ogol.",
        "A hora é a local de Atenas (PE-T1). Vem da ESPN (UTC) e do football-data (horário de Londres), "
        "convertidas. Quando as duas diferem, fica a que o ogol confirma e, sem isso, a da ESPN (PE-57, 8 "
        "jogos). A hora do ogol (horário de Brasília, convertida) só entra nos jogos sem as outras duas, e só "
        "nas temporadas em que ela bate com outra fonte de hora local em 95% ou mais, com 20 jogos conferidos no "
        "mínimo (PE-55, decisão do Guilherme de 25/12/2026). Nas temporadas sem ESPN e sem football-data, a "
        "conferência é feita com o calendário do transfermarkt (2004/05, 2005/06 e 2013/14). Foram 312 jogos com "
        "a hora do ogol pela PE-55. Em 2004/05 (74,5%, abaixo dos 95%), a hora do ogol entra jogo a jogo, só nos "
        "158 jogos em que o transfermarkt dá a mesma hora (PE-63, decisão do Guilherme de 26/12/2026). Seguem "
        "sem hora 140 jogos, porque o ogol não passa na conferência ou o transfermarkt dá outra hora (tabela no "
        "relatório).",
    ],
    "cze-1": [
        "Autores dos gols só de 1998/99 a 2011/12 (página da RSSSF, quando a conta fecha com o placar: 7.121 "
        "gols); antes e depois, nenhuma fonte em lote (a ESPN e o football-data não cobrem a Tchéquia). Sem "
        "cartões, público, estádio e árbitro: só a ficha de cada jogo no ogol, jogo a jogo.",
        "Jogos de acesso e rebaixamento contra clubes da 2ª divisão ficam de fora.",
        "A liga tchecoslovaca (1925-1993) e a do Protetorado (1938/39-1943/44) ficam na competição da "
        "Tchecoslováquia (decisão do Guilherme, 25/11/2026).",
        "De 1996/97 a 2000/01, 428 jogos estão sob um intervalo de datas na página da RSSSF (\"Round 21 [Mar "
        "25,26,28]\", \"[Nov 20,21]\"). Pela D-245 (26/12/2026, que revê a PE-58), eles ficam com o dia do ogol, "
        "que cai dentro do intervalo, com \"data entre ... (a página dá só o intervalo; dia do ogol)\" na "
        "observação. O ogol põe os jogos de cada intervalo num dia só, o da rodada (como na CZE1-002), então o "
        "dia de cada jogo pode ser outro dentro do intervalo. O transfermarkt, que dá o dia de cada jogo, não "
        "foi baixado para essas temporadas.",
    ],
    "tch-1": [
        "Sem datas, rodadas, autores dos gols, cartões e público: a base é a matriz da Wikipédia (en); o ogol, a ESPN e o "
        "football-data não têm esta liga.",
        "10 temporadas em que a matriz da Wikipédia não fecha com as tabelas (que concordam entre si): a classificação fica "
        "com os números publicados; só um jornal da época diria qual jogo está errado.",
        "Fora do escopo (decisão do Guilherme, 25/11/2026): Boêmia Central antes de 1925, campeonato amador, 1944/45 e liga "
        "eslovaca da guerra.",
    ],
    "pol-1": [
        "Sem datas de 1921 a 1926, 1946 e 1947 e sem rodadas até 1962 (só há as matrizes de resultados da "
        "Wikipédia e da RSSSF, fora as fichas das finais e do mata-mata de 1946); de 1927 em diante, a data, a "
        "hora local e o público vêm do 90minut (até 2005/06, a data dele vale sobre a do ogol: POL1-003, "
        "POL1-004); onde falta a hora do 90minut, a do ogol entra convertida do horário de Brasília só nas "
        "temporadas em que bate com a do 90minut em 95% ou mais dos jogos (PE-55: de 2005/06 em diante; antes "
        "ela dá 1 hora a mais ou só traz 00:00); não há cartões em nenhuma temporada (sem ESPN, e o "
        "football-data não traz os cartões da Polônia).",
        "Artilheiros de 1934, 1950 e 1981/82 pelo bloco da temporada na RSSSF (polhist) e pela Wikipédia "
        "polonesa, que concordam (a lista poltops erra por 1 gol; POL1-006); 1932 segue pela RSSSF, sem 3ª fonte.",
        "Grupo final de 1926 sem os jogos em nenhuma fonte (RSSSF, Wikipédia em inglês e em polonês): fica a "
        "tabela publicada.",
        "9 temporadas antigas em que a matriz não fecha com as tabelas (que concordam entre si): a classificação "
        "fica com os números publicados.",
        "Fora do escopo (decisão do Guilherme, 25/11/2026): 1920 (abandonado), 1924 (não disputado), 1939 "
        "(interrompido) e as ligas municipais da guerra; os jogos de acesso contra a 2ª divisão.",
        "Os autores dos gols só existem desde 1988/89, pelo 90minut, e faltam de 1990/91 a 1993/94: antes de "
        "1988/89 e nessas quatro temporadas o site não tem as fichas dos jogos, e nenhuma outra fonte em lote "
        "cobre a Polônia.",
        "O 90minut põe no minuto 90 os gols marcados nos acréscimos, sem dizer o acréscimo, e escreve em "
        "transliteração polonesa os nomes de jogadores de alfabeto cirílico (Dimityr Makrijew, que o "
        "transfermarkt chama de Dimitar Makriev).",
    ],
    "nor-1": [
        "Norgesserien (1937/38, 1938/39, 1947/48): só um grupo por temporada tem os jogos (Distrito V, grupo B, "
        "na Wikipédia em norueguês); os outros ficam com a tabela publicada.",
        "Sem datas e rodadas até 1960/61 (só matrizes e tabelas do mata-mata). Autores dos gols e cartões só com "
        "a ESPN (2008-2025) e, para os gols, com as páginas da RSSSF (1999-2003 e 2005); antes, nenhuma fonte em "
        "lote.",
        "Fora do escopo (decisão do Guilherme, 25/11/2026): Prøveligaen de 1914-16, 1939/40 (interrompida) e a "
        "copa (fase 2); 2026 entra quando a temporada terminar.",
        "Hora local de Oslo (PE-T1): a da ESPN desde 2008; antes, a do ogol convertida do horário de Brasília. "
        "Ficam sem hora 2000, 2002, 2003 e 2007, porque o ogol dá 1 hora a mais que o transfermarkt (na "
        "conferência da PE-55, em 25/12/2026: 0 de 9, 0 de 8, 0 de 175 e 33 de 178 jogos iguais). Também ficam "
        "sem hora os jogos em que a hora do ogol cai no dia seguinte (194, quase todos de 2004 e 2005).",
    ],
    "den-1": [
        "Sem os jogos das ligas de Copenhague (até 1927), da liga de 1928/29 a 1939/40 e das séries da guerra: "
        "só as tabelas (Wikipédia e RSSSF). 1928/29 só pela RSSSF (a Wikipédia não tem o artigo).",
        "Sem datas até 1944/45 e sem rodadas até 1990; de 1945/46 a 1990, data (e público, nos primeiros anos) "
        "do haslund.info quando o placar é o mesmo da matriz da Wikipédia (27 jogos sem data; em 1990 as linhas "
        "do AGF e do B 1903 no haslund têm outros placares). Autores dos gols e cartões só com a ESPN (desde "
        "2006/07; quase sem lances de 2011/12 a 2013/14) e, para os gols, com as páginas da RSSSF.",
        "Fora do escopo (decisão do Guilherme, 25/11/2026): Copenhague de 1889 a 1912, 1914/15 (suspenso), "
        "1927/28 (sem campeão) e 2026/27 (em andamento).",
        "A hora é a local de Copenhague (PE-T1): pela ESPN desde 2006/07 e pelo ogol (no horário de Brasília, "
        "convertida) desde 1991; não há hora antes de 1991, e 2004/05 fica com 127 de 198, porque o ogol dá a "
        "marca de hora desconhecida.",
        "1997/98: 120 jogos estão sob o intervalo da rodada na RSSSF (\"Round 5 [Aug 22-24]\"). Pela D-245 "
        "(26/12/2026, que revê a PE-58), 116 ficam com o dia do ogol dentro do intervalo, com \"data entre ... "
        "(a página dá só o intervalo; dia do ogol)\". Em 10 intervalos o ogol põe os jogos num dia só, o da "
        "rodada: são 60 jogos que antes ficavam sem data, e o dia de cada um pode ser outro dentro do intervalo. "
        "Os 4 adiados ficam com o dia do ogol, fora do intervalo, com aviso.",
    ],
    "cyp-1": [
        "Sem autores dos gols e cartões: nenhuma fonte em lote cobre Chipre (sem ESPN e sem football-data). Sem "
        "datas e rodadas até 1999/00 (só a matriz da Wikipédia; o ogol tem os jogos desde 2000/01). De 1997/98 a "
        "1999/00, a página da RSSSF dá só o intervalo de cada rodada: 522 jogos levam 'data entre ... (a página "
        "dá só o intervalo)' na observação (D-228). A mesma página daria a rodada desses jogos e o dia de uns "
        "poucos.",
        "Matrizes antigas incompletas (anos 1930 a 1950 e algumas depois): a classificação fica com os números "
        "publicados quando a matriz não fecha (observação na linha).",
        "Fora do escopo (decisão do Guilherme, 27/11/2026): os campeonatos não oficiais de 1931/32 a 1933/34 e "
        "as temporadas sem campeão (1941/42 a 1943/44, 1958/59, 1963/64 e 2019/20).",
        "A hora é a local de Nicósia, pelo ogol (no horário de Brasília, convertida), desde 2005/06; 2004/05 "
        "fica sem hora e 2005/06 só com 53 de 182, porque o ogol dá a marca de hora desconhecida.",
    ],
    "sui-1": [
        "Até 1932/33, as tabelas publicadas (Wikipédia, quase sempre cópia da RSSSF) divergem da lista de jogos "
        "da RSSSF em alguns gols em várias temporadas, e em alguns jogos refeitos que a RSSSF não lista "
        "(1905/06, 1915/16): os jogos ficam como na lista, com a divergência no relatório.",
        "Sem rodadas até 1932/33 (só a data); autores dos gols e cartões só onde a ESPN cobre.",
        "Fora do escopo (decisão do Guilherme, 27/11/2026): 1897/98 (não oficial), 1922/23 (título não dado) e o "
        "grupo de acesso e rebaixamento com clubes da 2ª divisão (1987/88 a 2002/03).",
        "A hora é a local de Zurique (PE-T1): pela ESPN e pelo ogol (no horário de Brasília, convertida) desde "
        "1970/71; até 1969/70 o ogol já dá a hora local e ela fica como vem. De 1933/34 a 1967/68 só um terço "
        "dos jogos tem hora, porque o ogol põe 00:00, 23:00 ou 01:00 (a marca de hora desconhecida) nos outros.",
        "Intervalo de datas (D-228, D-245): na 1ª divisão, a RSSSF dá só o intervalo numa rodada, a 24ª de "
        "1968/69 (\"[May 17-18]\"). Os 7 jogos vêm do ogol, com o dia dele, todos dentro do intervalo, e levam "
        "\"data entre 17 e 18/05 (a página dá só o intervalo; dia do ogol)\" (D-245). Nas páginas lidas jogo a "
        "jogo (até 1932/33) não há nenhum.",
    ],
    "aut-1": [
        "Autores dos gols e cartões só onde a ESPN cobre.",
        "De 1911/12 a 1915/16 e de 1938/39 a 1942/43, alguns jogos foram decididos fora de campo com o placar de "
        "campo valendo para os gols das tabelas: o jogo fica 3-0 para o vencedor (como o ogol registra), com o "
        "placar de campo na observação.",
        "Datas: o ogol erra o ano em alguns jogos antigos (corrigidos pela RSSSF). Cerca de 235 datas do ogol "
        "diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada) e ficam as do ogol, à espera de uma 3ª "
        "fonte. Nas rodadas em que a RSSSF dá só o intervalo de datas (\"Round 9 [Sep 14,15]\"; 159 jogos de "
        "1996/97 e 1997/98), fica o dia do ogol. Os 158 que caem dentro do intervalo levam \"data entre ... (a "
        "página dá só o intervalo; dia do ogol)\" (D-245, 26/12/2026). O único fora do intervalo (Admira Wacker "
        "x VÖEST Linz, W.O. de 1996/97: 11/03/1997 pelo ogol, 8 e 9/03 pela RSSSF) leva a observação.",
        "Fora do escopo (decisão do Guilherme, 02/12/2026): 1944/45 (interrompido, sem campeão) e, de 1985/86 a "
        "1992/93, o grupo intermediário com clubes da 2ª divisão (fica só o grupo do título e a 1ª fase).",
        "A hora é a local de Viena (PE-T1): pela ESPN e pelo ogol (no horário de Brasília, convertida) desde "
        "1998/99; de 1911/12 a 1964/65 o ogol já dá a hora local e ela fica como vem; de 1965/66 a 1997/98 não "
        "há hora.",
    ],
    "hun-1": [
        "Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga) e sem datas antes de 2000/01 "
        "(o ogol só tem os jogos desde então; a base é a matriz da Wikipédia). Exceções: os 17 jogos do Gázszer "
        "em 1999/00 (transfermarkt) e a final de 1970. Os 16 jogos de 1998/99 e 1999/00 que a RSSSF põe sob um "
        "intervalo de datas levam 'data entre ... (a página dá só o intervalo)' (D-228). Fonte possível: "
        "magyarfutball.hu ou transfermarkt (desde 1976), jogo a jogo, e as páginas de temporada da RSSSF desde "
        "1992/93, que trazem a data de cada rodada.",
        "Em algumas temporadas antigas a matriz (a mesma na Wikipédia e na RSSSF) não fecha com as tabelas, que "
        "concordam entre si, por um gol ou um jogo: fica a matriz nos jogos e os números publicados na "
        "classificação (observação na linha). Os 8 placares que a Wikipédia húngara ou o transfermarkt resolvem "
        "estão corrigidos (HUN1-009); as outras temporadas pedem a matriz da Wikipédia húngara.",
        "Fase nacional da era amadora (1908/09, 1922/23 a 1925/26) pela RSSSF, sem data e sem mando, fora dos "
        "números da liga (D-72): os clubes do interior jogam só essa fase e não estão na classificação.",
        "Diferenças entre as fontes sem 3ª fonte, anotadas na edição: 1905, 1912/13, 1917/18, 1918/19 e 1922/23 "
        "(um jogo ou um gol) e os gols do artilheiro em 1905, 1917/18 e 1933/34 (fica a RSSSF).",
        "Fora do escopo (decisão do Guilherme, 09/12/2026): 1914 e 1915 (não oficiais), 1944 e 1956 "
        "(abandonados), os campeonatos regionais do interior antes de 1926 e 2026/27 (em andamento).",
        "A hora é a local de Budapeste, pelo ogol (no horário de Brasília, convertida), desde 2004/05; de "
        "2000/01 a 2002/03 o ogol só dá a marca de hora desconhecida e esses jogos ficam sem hora.",
    ],
    "swe-1": [
        "Sem datas na Allsvenskan antes de 1939/40 (o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz) e sem "
        "autores dos gols antes de 2009 (sem a ESPN), fora os das fichas da copa na Wikipédia em sueco.",
        "Algumas temporadas antigas em que a matriz (a Wikipédia en) não fecha por um gol ou um resultado com as duas tabelas "
        "(Wikipédia e RSSSF), que concordam entre si: fica a matriz nos jogos e os números publicados na classificação.",
        "Fora do escopo (decisão do Guilherme, 16/12/2026): a Svenska Serien (1910 a 1924), a Kvalsvenskan de 1991 e 1992 "
        "(com a 2ª divisão) e 2027.",
        "A hora é a local de Estocolmo (PE-T1): pela ESPN desde 2008 e pelo ogol (no horário de Brasília, "
        "convertida) desde 2005; de 1939/40 a 2004 quase não há hora, porque o ogol só dá a marca de hora "
        "desconhecida (00:00, ou o 00:00 de Lisboa, que ele mostra como 19:00 a 21:00 de Brasília).",
    ],
    "rou-1": [
        "Sem os jogos de 1909/10 a 1920/21 (só a tabela final da Wikipédia; a de 1920/21 está incompleta, sem os "
        "gols), sem datas de 1932/33 a 1940/41 e de 1954 (só a matriz) e sem autores dos gols e cartões (a ESPN "
        "não tem a liga), fora os das fichas da Wikipédia no mata-mata de 1921/22 a 1931/32. No mata-mata, os "
        "jogos sem ficha ficam sem data e com o mando pela ordem da RSSSF.",
        "Datas do ogol sem 3ª fonte: dois jogos do mesmo clube no mesmo dia em 1961/62, 1981/82, 1989/90 e as "
        "rodadas 29 e 30 de 1994/95 (20/05/1995); cinco datas fora da temporada corrigidas para o mesmo dia e "
        "mês no ano dela e uma pelo football-data.",
        "1920/21: campeão o Unirea Tricolor, pela Wikipédia (a lista da RSSSF dá o Venus, com dúvida); algumas "
        "temporadas da matriz (1933/34, 1940/41) não fecham com as tabelas: ficam os números publicados.",
        "Fora do escopo (decisão do Guilherme, 16/12/2026): o torneio de guerra de 1942/43, as fases regionais "
        "de 1921/22 a 1931/32, os play-offs pela vaga europeia e as barragens com a 2ª divisão, e 2026/27.",
        "A hora é a local de Bucareste, pelo ogol (no horário de Brasília, convertida) desde 2004/05 e pelo "
        "football-data desde 2012/13, conferidos entre si (97,8% iguais). Na ordem da PE-57 (25/12/2026), quando "
        "as duas fontes divergem vale o football-data: 88 jogos de 2012/13 a 2024/25, listados nas ocorrências. "
        "2003/04 fica sem hora e 2004/05 com 138 de 240, porque o ogol dá a marca de hora desconhecida.",
    ],
    "svk-1": [
        "Sem datas de 1993/94 a 2001/02 (o ogol não tem os jogos; a base é a matriz da Wikipédia) e sem autores dos gols e "
        "cartões (a ESPN e o football-data não têm a liga).",
        "1997/98 e 1999/00: a matriz não fecha com as tabelas em 2 clubes (um gol): ficam os números publicados.",
        "2006/07: o grupo de acesso e rebaixamento (com clubes da 2ª divisão) fica fora, como a Kvalsvenskan no swe-1.",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): a liga do Estado eslovaco da Segunda Guerra (1939/40 a 1943/44), "
        "os anos na liga tchecoslovaca (no tch-1), as barragens com a 2ª divisão e 2026/27.",
    ],
    "yug-1": [
        "Sem datas nem rodadas de 1987/88 a 1991/92: a base é a matriz da Wikipédia, e a RSSSF não tem os jogos "
        "(joeg88 e joeg89 dão 404; joeg90 e joeg91 só têm a tabela). Em 1991/92 entram só 30 datas, pelos "
        "resultados parciais da RSSSF. O 1946/47 e parte do entreguerras não têm rodada (a RSSSF dá só a data).",
        "Autores dos gols só pela RSSSF, de 1927 a 1979/80 e no 1945, sem minutos, e só quando o número de "
        "autores fecha com o placar. De 1980/81 em diante não há nenhum. Não há cartões, público nem árbitros.",
        "16 das 59 temporadas com tabela não fecham inteiras, quase sempre por erro de digitação de uma das "
        "tabelas, com a outra fechando com os jogos.",
        "Em 1987/88, a matriz não fecha com as tabelas no Partizan, no Sloboda e no Vardar, e não há 3ª fonte "
        "jogo a jogo. De 1988/89 a 1991/92, alguns empates não têm o vencedor dos pênaltis (2 em 1990/91, 1 em "
        "1991/92). Nesses casos ficam os números e os pontos publicados.",
        "As fases de grupos e de qualificação do entreguerras e o 1945/46 só têm a RSSSF: a Wikipédia tem só a "
        "fase final. O mata-mata (1923 a 1926, 1932, 1936 e 1945) foi conferido com as chaves da Wikipédia em "
        "25/12/2026: dos 72 jogos das chaves, 67 são iguais à RSSSF. Ficam os placares da RSSSF, com a nota e "
        "sem 3ª fonte, em 1924 (Hajduk x Građanski 3-3; a Wikipédia dá 4-4), 1925 (Ilirija x Bačka 2-3; 0-3), "
        "1932 (Concordia x Viktorija 7-3; 3-0) e 1945 (Srbija x Crna Gora 2-1; 2-0). Em 1925, a RSSSF dá "
        "Jugoslavija x Hajduk em dois jogos (2-2 e a continuação, 3-2), e a Wikipédia em um só (3-2 na "
        "prorrogação).",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): o 1934 (cancelado), o torneio de 1935/36 "
        "(abandonado), 1940/41 a 1944/45, as ligas regionais, as copas (do rei, de inverno, o Opozicioni Kup) e "
        "as barragens com a 2ª divisão.",
    ],
    "rus-1": [
        "Sem hora antes de 2005: o ogol não a tem antes de 2004 e, em 2004, só em 39 jogos (nos outros 201 ele "
        "dá a meia-noite do dia vista de Brasília, a hora que põe quando não tem a hora, e o jogo fica sem "
        "hora); a RSSSF só dá a data. Sem autores dos gols e sem cartões antes de 2007: a ESPN não tem a liga. A "
        "RSSSF traz os autores com o minuto em todas as rodadas desde 1992, fonte possível para depois, com um "
        "leitor próprio.",
        "Datas até 2006: o ogol dá muitas vezes o dia da rodada; o calendário do transfermarkt (1992 a 2006; "
        "3.735 de 3.842 jogos casados pelo par e pelo placar) é a 3ª fonte: 501 jogos ficam com o dia em que o "
        "transfermarkt e a RSSSF concordam (334 datas mudaram em 26/12/2026; os outros 167 já tinham a data da "
        "RSSSF, de jogo remarcado). Em 1992 o transfermarkt só tem 180 dos 284 jogos: 11 ficam com a data da "
        "RSSSF sozinha (a 2 dias ou mais da do ogol) e 10, mais 1 de 2002, com a do ogol a um dia da da RSSSF, "
        "sem 3ª fonte. Tabelas: 5 têm erro de digitação (RSSSF em 1995; Wikipédia em 2005, 2006, 2011/12 e "
        "2018/19), e a outra tabela fecha com os jogos.",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): a liga soviética (1936 a 1991, competição à parte), "
        "as barragens com a 2ª divisão, o torneio por 3 vagas de 1993 e 2026/27.",
        "2010, Lokomotiv x Anzhi (10/07 e 31/10): o mando fica o da RSSSF e das matrizes da Wikipédia en e ru "
        "(`CORRIGE_MANDO`); o ogol, a ESPN e o transfermarkt dão o contrário (3 fontes contra 3), sem uma 4ª "
        "fonte consultável (RUS1-009).",
    ],
    "isl-1": [
        "Sem datas de 1912 a 1954 (a RSSSF só tem as tabelas e a Wikipédia, a matriz), fora os desempates com ficha e"
        " a final de 1953; de 1957 a 1969 as datas vêm só da RSSSF (o ogol não tem os jogos). Autores dos gols só de "
        "1982 a 1991, em 1995, 1997, de 1999 a 2010 e desde 2019 (as rodadas da RSSSF) e nas fichas da Wikipédia "
        "(1953 e 1965); sem cartões (a ESPN e o football-data não têm a liga).",
        "10 temporadas da matriz (1918, 1924, 1925, 1934, 1936, 1943, 1960, 1961, 1962 e 1967) não fecham com as "
        "tabelas (de 1 a 3 gols, com a Wikipédia e a RSSSF de acordo entre si): ficam os números publicados. 1953: só"
        " as tabelas dos grupos (sem os jogos), mais a final.",
        "8 casos de clube com 2 jogos no mesmo dia, com as fontes de acordo (1957, 1959, 1961 e 1969 só na RSSSF; "
        "1974 e 1981 no ogol e na RSSSF). Desempates de 1966 e 1979: a página da temporada da RSSSF e a ijshist dão "
        "placares diferentes (fica a página da temporada, que tem as datas).",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): as barragens com a 2ª divisão (1968, 1969, 1975 e 1976) e"
        " 2027.",
    ],
    "irl-1": [
        "Sem datas de 1921/22 a 1995/96. O ogol não tem esses jogos, e a base é a matriz da Wikipédia, de uma "
        "fonte só para os placares, conferida só pelos totais das tabelas da Wikipédia e da RSSSF. Autores dos "
        "gols só da ESPN, de 2009 a 2016 e em parte de 2021, e sem cartões: a ESPN não traz os cartões desta "
        "liga. A RSSSF traz os autores nas páginas de 1999/2000 a 2009, fonte possível para depois.",
        "1950/51 tem os 90 jogos da matriz da Wikipédia em alemão (Kreuztabelle), sem datas e de uma fonte só "
        "para os placares. A matriz do artigo em inglês é cópia da de 1949/50, a RSSSF não tem a página da "
        "temporada e o foot.dk, a fonte que o artigo cita, só tem a tabela final e o artilheiro. A matriz alemã "
        "fecha exatamente com as tabelas finais da Wikipédia, da RSSSF e do foot.dk, que concordam (PE-23, "
        "25/12/2026). O Dublin City (2006) e o Monaghan United (2012) desistiram no meio da temporada e tiveram "
        "os jogos anulados. Os jogos anulados deles entram sem placar (n/p), com o placar de campo na "
        "observação, fora das tabelas (decisão do Guilherme, 24/12/2026). Os 17 do Dublin City vêm das rodadas "
        "da RSSSF (ier06.html), com rodada e data. Os 14 do Monaghan vêm do football-data (data e hora), "
        "conferidos com a matriz da RSSSF (ier2012.html). Os dois clubes ficam no fim da classificação, sem "
        "números.",
        "8 temporadas da matriz não fecham com as duas tabelas publicadas, que concordam entre si: 1935/36, "
        "1942/43, 1955/56, 1963/64, 1969/70, 1981/82, 1992/93 e 1994/95. Quase sempre é um ou dois gols, e ficam "
        "os números publicados; nas 6 primeiras, a Kreuztabelle da Wikipédia em alemão é igual à matriz em "
        "inglês. Em 1944/45, 1945/46, 1948/49 e 1949/50, 6 placares da matriz em inglês saem pelos da "
        "Kreuztabelle alemã, com os quais essas temporadas fecham (CORRIGE_MATRIZ, 25/12/2026). Em outras 13, só "
        "uma das tabelas tem erro de digitação. Em 1961/62, 1971/72 e 1972/73, a RSSSF conta como vitória o jogo "
        "com os pontos passados.",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): a Irish League de antes de 1921 (a da Irlanda do "
        "Norte, nir-1), as barragens com a First Division e 2027.",
        "Sem hora de 1996/97 a 2000/01 e em parte de 2005 e 2006: o ogol só tem a hora que ele põe quando não a "
        "tem (a meia-noite da Europa vista de Brasília), e esses jogos não têm outra fonte de hora (a PE-55 não "
        "tem o que encher). Desde 2009, a hora local segue a ordem única das fontes (PE-57, decisão do Guilherme "
        "de 25/12/2026): duas que concordam valem contra uma; sem isso, a da ESPN, depois a do football-data, "
        "depois a do ogol. 110 jogos ficaram com a hora da ESPN ou do football-data no lugar da do ogol.",
    ],
    "arm-1": [
        "Sem datas de 1992 a 1998: o ogol só tem os jogos desde 2007, e o transfermarkt também (em 2007, só 24 "
        "jogos). A RSSSF tem só matrizes até 1995/96 e rodadas quase sem o dia de 1996/97 a 1998 (13 datas em "
        "1996/97, nenhuma em 1997 e 1998). De 1992 a 1995/96 também não há rodadas. Nenhuma página da RSSSF da "
        "Armênia dá intervalo de dias ou dia com '?' (D-228 e D-246 sem caso). Sem autores dos gols nem cartões: "
        "a ESPN e o football-data não têm a liga. A RSSSF traz os autores em 2000, de 2002 a 2010 e desde "
        "2022/23, fonte possível para depois.",
        "1998: os jogos da matriz da Wikipédia (e os das rodadas da RSSSF) não fecham com as tabelas publicadas "
        "da 1ª fase, e a RSSSF dá rodadas 'without goals'. A matriz en, a ru e as rodadas da RSSSF trocam o "
        "mando de pares inteiros (Ararat x Pyunik, Araks x Dvin), sem que duas fontes concordem nos dois jogos "
        "do par: fica a matriz en. O Ararat 5-0 Aragats (RSSSF e ru; a en dá 3-0) fecha as tabelas dos grupos "
        "finais (ARM1-011). A classificação final usa os números publicados dos grupos finais. O mesmo vale para "
        "1995 (um gol de diferença em 2 clubes; nos 5 jogos em que a ru difere, a matriz da RSSSF dá o placar da "
        "en) e para 1992 (diferença pequena nas tabelas dos grupos).",
        "W.O. do clube que saiu no meio da temporada (Ulisses em 2015/16, FC Yerevan em 2019/20, Lori em "
        "2020/21): o jogo não houve. Fica sem data, e a data marcada no ogol vai para a observação.",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): a liga da RSS da Armênia (1936 a 1991), as barragens "
        "com a 2ª divisão e 2026/27.",
        "Fontes que divergem e ficam como estão. 2020/21: a RSSSF põe o Lori (excluído) em último; a Wikipédia "
        "en e a ru o põem em 8º pelos pontos, acima do Shirak, e fica a en. 2023/24: a RSSSF e o transfermarkt "
        "dão West Armenia 1-1 Ararat-Armenia (28/02/2024) em casa do West Armenia, o que daria a ele 3 mandos "
        "contra 1 no par; o ogol e a matriz da Wikipédia põem o jogo no Ararat-Armenia, e fica o ogol. 2025/26: "
        "a RSSSF dá BKMA 0-3 Urartu (20/03/2026) como 'Technical result. Originally 0-1'; o ogol, a matriz e a "
        "tabela da Wikipédia en dão o 0-1, que fica (o vencedor é o mesmo).",
        "Artilheiro de 2025/26 (ARM1-008): Bruno Michel (Urartu) nas três fontes, mas com 17 gols na RSSSF, 18 "
        "no transfermarkt e 19 na Wikipédia ru. Nenhuma dupla confere o número (D-75). Fica o 17 da RSSSF até a "
        "decisão do Guilherme. O 23 de 2023/24 (Miranyan) tem duas fontes, a RSSSF e o transfermarkt.",
    ],
    "lva-1": [
        "De 1922 a 1939/40 entram as tabelas finais da Wikipédia, que copiam a lethist.html da RSSSF e foram "
        "conferidas com ela linha a linha. Em 1924, 1925, 1926, 1928, 1934, 1936 e 1939/40 entram também os 228 "
        "jogos da liga pela matriz do kazhe.lv, sem data e sem rodada: só nas temporadas em que a matriz está "
        "inteira e a tabela calculada dela é igual, clube a clube, à publicada. No turno único de 1924 a 1926 a "
        "matriz não diz o mando, e o clube da linha fica como mandante. Nas outras 11 temporadas, a matriz do "
        "kazhe.lv difere da tabela publicada nos gols de alguns clubes (em 1935 falta um resultado): fica só a "
        "tabela, à espera de uma 3ª fonte (os jornais da época). Entram também as finais de 1923 a 1925 e o jogo "
        "extra de 1932, da RSSSF, sem data.",
        "Sem datas de 1991 a 1995: 1991 e 1995 vêm em matrizes, e de 1992 a 1994 há só a matriz da Wikipédia. De "
        "1996 a 2004 as datas são as da rodada na RSSSF. Os 131 jogos das rodadas que a RSSSF dá só como "
        "intervalo de dias (1997, 1998 e 2001) ficam sem data, com 'data entre ... (a página dá só o intervalo)' "
        "(D-228); os adiados de 1996 também ficam sem data. Sem cartões: a ESPN e o football-data não têm a "
        "liga. Autores dos gols só onde a RSSSF os traz e a conta fecha com o placar: em 1997, de 1999 a 2006, "
        "no começo de 2007, em 2022 e em 2026 (4.276 gols em 1.301 jogos).",
        "1992: a matriz da Wikipédia fecha com a tabela dela. A tabela da RSSSF dá 3 gols a menos ao Skonto e ao "
        "Metalurgs e 3 a menos sofridos ao Dinaburg e ao Dilar, e não há 3ª fonte jogo a jogo. 1993: nenhum "
        "placar entre Skonto e Olimpija Rīga fecha as duas linhas das tabelas; a classificação fica com os "
        "números publicados. 2012: o ogol dá dois jogos do Metalurgs em 29/07, e a RSSSF de 2012 só tem a matriz.",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): 1921 (abandonado), 1940/41 e 1941 (interrompidos), "
        "1942 a 1945 (guerra), a liga da RSS da Letônia (1946-1990), as barragens com a 2ª divisão e 2027.",
        "Sem hora de 2005 a 2007: o ogol só tem a hora que ele põe quando não a tem, e nesses jogos dá o dia "
        "anterior (a meia-noite da Europa vista de Brasília). 156 jogos ficam com a data da RSSSF, o dia "
        "seguinte. Os 98 que a RSSSF não tem com o dia exato, e 6 com outra diferença, ficam com a data do ogol, "
        "que pode estar 1 dia antes. Depois de 2007, a hora é a local, convertida do horário de Brasília.",
    ],
    "bih-1": [
        "Sem datas na liga de 1997/98 e 1998/99: o ogol não tem os jogos antes de 2002/03, e a RSSSF dá as "
        "rodadas sem data. Também ficam sem data 12 jogos de 2000/01 e a rodada preliminar de 1994/95. Os 11 "
        "jogos da 41ª rodada de 2000/01 (\"[Jun 9,10]\") levam \"data entre ... (a página dá só o intervalo)\" "
        "(D-228). Nas rodadas 24 e 29 de 2002/03 (\"[Mar 15,16]\" e \"[Apr 19,20]\"), os 20 jogos ficam com o "
        "dia do ogol (1º dia do intervalo), com \"(...; dia do ogol)\" (D-245, 26/12/2026). O Jedinstvo x "
        "Đerzelez de 2000/01 fica em 20/09/2000, com \"data incerta (a página: 20/09?)\" (D-246). Sem autores "
        "dos gols e cartões: a ESPN e o football-data não têm a liga, e só as fichas do play-off de 1997/98 e "
        "1999/00 trazem autores.",
        "1995/96: a matriz da Wikipédia e as rodadas da RSSSF dão os mesmos placares, mas não fecham com as "
        "tabelas publicadas (iguais entre si) nos gols de 7 clubes; ficam os números publicados. 1994/95: a "
        "RSSSF inverte o mando de 17 jogos e dá outro placar a Natron x Sloboda (3-1 para o Sloboda, contra 3-4 "
        "na Wikipédia); fica a Wikipédia, que dá as datas.",
        "Artilheiros: faltam os de 1994/95, 1998/99 e 1999/00, que os artigos não têm (a lista \"Topscorers\" da "
        "RSSSF bih00.html é a da liga da Republika Srpska). Falta também o clube do de 2001/02, Ivica Huljev, "
        "que só aparece na ficha do artigo. O clube do de 2000/01, Dželaludin Muharemović (Željezničar "
        "Sarajevo), vem do texto do artigo e da RSSSF bih01.html (ARTILHEIRO_CLUBE, 25/12/2026).",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): as ligas da Herceg-Bosna e da Republika Srpska "
        "(1993/94 a 2001/02, sem os jogos nas fontes), o play-off da Intertoto de 1999/00, as barragens com a 2ª "
        "divisão e 2026/27.",
        "Sem hora de 2002/03 a 2007/08: o ogol só tem a hora que ele põe quando não a tem (a meia-noite da "
        "Europa vista de Brasília). Depois, a hora local, convertida do horário de Brasília.",
    ],
    "kvx-1": [
        "1991/92 a 1995/96: só o campeão (a RSSSF não tem página, o ogol tem as edições vazias e a Wikipédia não "
        "tem artigo). 1996/97, 1999/00 e 2000/01: só a tabela final da RSSSF, sem outra fonte para conferir (e a "
        "14ª rodada de 1999/00); os números de 1996/97 não fecham, como a própria RSSSF anota.",
        "Sem data nas rodadas de mais de um dia de 2001/02 a 2015/16: a RSSSF dá só o intervalo (\"Round 4 [Sep "
        "13,14]\"), e a Wikipédia não tem datas. Os 397 jogos sob intervalo (2002/03 a 2005/06, 2011/12 e "
        "2012/13; 14 deles com \"?\", \"[Nov 8,9?]\") levam \"data entre ... (a página dá só o intervalo)\" "
        "(D-228). O jogo sob \"[Nov 3?]\" de 2004/05 fica em 03/11/2004, com \"data incerta\" (D-246, "
        "26/12/2026). A hora só existe desde 2016/17: é a do ogol, convertida do horário de Brasília para a hora "
        "local. Os autores dos gols só vêm das rodadas da RSSSF de 2003/04 a 2006/07, e só em parte. Sem "
        "cartões: a ESPN e o football-data não têm a liga.",
        "2010/11: a RSSSF (tabela e rodadas) e a Wikipédia (tabela e matriz) discordam em 3 jogos (Ballkani x "
        "Ferizaj, Liria x Drenica, Ballkani x Trepça), sem 3ª fonte; fica a Wikipédia.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): 1997/98 (abandonada; a tabela \"Most titles\" do "
        "artigo da liga dá o título à Besa, e isso fica só como nota), 1998/99 (não disputada), a liga "
        "provincial iugoslava (1945 a 1990/91), as barragens com a Liga e Parë e 2026/27.",
    ],
    "fin-1": [
        "Sem datas de 1930 a 1990 e de 1993 a 1997: a matriz da Wikipédia não tem as datas, e a RSSSF só tem as "
        "tabelas, os desempates e o mata-mata de 1984, 1985 e 1990, também sem data. Também não têm data 1911, "
        "parte de 1915 e a copa de 1945. Em 1998, a RSSSF dá as rodadas como intervalo de dias ('[May 2-4]'), e "
        "110 jogos ficam sem data, com 'data entre ... (a página dá só o intervalo)' (D-228). Autores dos gols "
        "só nas rodadas da RSSSF de 1999 a 2001 e de 2004 a 2006 (2002 e 2003 vêm sem eles) e nas fichas das "
        "finais da Wikipédia em finlandês. Sem cartões: a ESPN tem a liga, mas sem jogos. Artilheiros desde "
        "1930, pelo voto das fontes (RSSSF, Wikipédia en e fi, ogol e transfermarkt). Não há artilheiro fora da "
        "liga (a era de copa, 1940, 1942 e a fase final de 1945 a 1947). 1968 também fica sem: a RSSSF dá 22 "
        "gols a Tommy Lindholm e a Wikipédia 23, sem 3ª fonte.",
        "Nove temporadas de matriz (1951, 1953, 1958, 1963, 1971, 1973, 1987, 1989 e 1994) e a liga interna da "
        "SPL de 1946/47: a matriz não fecha com as tabelas da Wikipédia e da RSSSF, que concordam entre si. A "
        "matriz da Wikipédia em finlandês é igual à inglesa, então não serve de 3ª fonte. Ficam os números "
        "publicados, com a observação na linha.",
        "Era de copa (1908 a 1929, 1940, 1942 e a copa de 1945): em 5 das 72 semifinais e finais, a RSSSF dá "
        "outro placar ou não traz o jogo anulado ou o empate antes do jogo extra (1909, 1911, 1913, 1918 e "
        "1929). Fica a Wikipédia em finlandês, que cita os jornais da época. O mando no mata-mata nem sempre é "
        "informado (fica a ordem do artigo). Em 1945, 'Visa' e 'T. Yritys' vêm sem link e ficam com o nome do "
        "artigo.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): 1914 e 1943 (não houve), os grupos de acesso e "
        "rebaixamento com a 2ª divisão (1979 a 1983, 1993 e 2002), as barragens, o play-off da vaga europeia "
        "(desde 2019), as ligas do TUL, a liga interna da SPL de 1947/48 e 2027 ('2026/27' no ogol). Em 1943/44, "
        "os jogos anulados do MKV e do TPV também ficam fora.",
        "Sem hora em 2004 (e em parte de 2005): o ogol só tem a hora que ele põe quando não a tem. Nos outros "
        "anos do ogol, a hora local, convertida do horário de Brasília. Desde 2012 ela é conferida com o "
        "football-data. Pela ordem da PE-57 (duas que concordam valem contra uma; sem isso, ESPN, depois "
        "football-data, depois ogol), fica a do football-data nos 19 jogos em que os dois diferem, e 1 jogo de "
        "2013 ganha a hora dele.",
    ],
    "kaz-1": [
        "Datas: de 1992 a 2006 o ogol não tem os jogos e a matriz da Wikipédia não tem datas. A RSSSF dá o dia "
        "de parte das rodadas desde 1997; de 1992 a 1996 não há nem as rodadas. O transfermarkt (fonte nova, "
        "parecer de 26/12/2026) dá a data de cerca de 2.100 jogos, casados pelo par e pelo placar. Ficam sem "
        "data 795 jogos: os da 2ª fase de 1992 e 1993 (o transfermarkt os mistura com a 1ª), os que ele tem com "
        "o mando invertido (1992 a 1996), os 15 W.O. do Kokshe em 1996 (não houve jogo; a data marcada fica na "
        "observação) e os que dariam a um clube dois jogos no mesmo dia. Sem hora antes de 2007; a de depois é a "
        "do ogol, convertida do horário de Brasília para a hora local (a de Almaty). Ficam sem hora 4 jogos com "
        "a hora que o ogol põe quando não a tem e os jogos com a data do ogol trocada pela do transfermarkt e da "
        "RSSSF.",
        "Autores dos gols só de 2000 a 2007 e de 2022 a 2026 (rodadas da RSSSF) e nos 3 jogos de ouro (fichas da "
        "Wikipédia). Não há cartões: a ESPN e o football-data não têm a liga. As rodadas de 1997 a 1999 têm os "
        "autores em outro formato (\"Antonov'54\"), que ficou sem leitor. A RSSSF não tem a lista de artilheiros "
        "da liga. Os artilheiros (D-75) vêm da Wikipédia ru (\"Призёры по годам\") e da en de acordo: 37 em 32 "
        "temporadas. Ficam sem artilheiro 1998 (a ru dá 23 gols ao Litvinenko, a en 14), 2013 (a ru dá o "
        "artilheiro por dois clubes) e 2026 (a ru ainda não tem).",
        "Matrizes que não fecham com as tabelas, sem 3ª fonte jogo a jogo: a 2ª fase de 2002 e um gol em 1992, "
        "1994 e 1998. Nesses clubes, a classificação fica com os números publicados. 1996, 1999 e 2006 fecham "
        "com 11 placares do transfermarkt (KAZ1-007). Em 2006 sobra o Ekibastuz na tabela da RSSSF (\"6-10-16\", "
        "erro de digitação). Em 2011, Aktobe x Astana (10/09) fica 1-1 pela matriz da Wikipédia ru, como contam "
        "as tabelas (KAZ1-009).",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): o campeonato da RSS Cazaque (1936 a 1991), as "
        "barragens com a 1ª Liga e 2027.",
    ],
    "mda-1": [
        "Sem datas de 1992 a 1995/96. O ogol não tem esses jogos. A RSSSF só traz as tabelas até 1994/95 e as "
        "rodadas sem o dia em 1995/96. De 1992 a 1994/95 não há nem as rodadas. Em 1996/97, 1997/98, 1998/99, "
        "2002/03 e 2003/04, as rodadas que a RSSSF dá com dois dias (\"[Aug 3,4]\") ficam sem data, com a nota "
        "\"data entre 3 e 4/08 (a página dá só o intervalo)\" (D-228): são 295 jogos. Em 1999/00, 3 jogos com o "
        "dia marcado \"?\" (\"[Oct 6?]\") ficam com esse dia e a nota \"data incerta\" (D-246). Em 2010/11, 91 "
        "jogos ficam sem data: o ogol para em 06/03/2011 e a página da RSSSF não tem as rodadas.",
        "Autores dos gols só pelas rodadas da RSSSF, de 1997/98 a 2008/09 e desde 2022/23, e só quando a conta "
        "fecha com o placar. De 2005/06 a 2021/22 os autores vêm sem o minuto ou faltam. Não há cartões: a ESPN "
        "e o football-data não têm a liga.",
        "1994/95: a matriz da Wikipédia não fecha com as tabelas em 2 clubes, e a RSSSF só tem a tabela. A "
        "classificação fica com os números publicados.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): o campeonato da RSS da Moldávia (1940, 1945 a "
        "1991/92), as barragens e os grupos de acesso com a Liga 1, e 2026/27. Os resultados anulados ficam fora "
        "do pacote, como na tabela oficial: o FC Hîncești em 2002/03, o Rapid Ghidighici (2005–2008) em 2007/08, "
        "o Costuleni e o Veris em 2014/15.",
    ],
    "fro-1": [
        "Sem datas de 1991 a 1996: a RSSSF tem os jogos sem o dia em 1991 e 1995, só a tabela em 1992 e 1994, só "
        "a matriz em 1993 e as rodadas sem o dia em 1996. Também faltam as datas de parte das rodadas de 1997 e "
        "1998. Na rodada 9 de cada um desses anos, a RSSSF dá só o intervalo (\"Round 9 [Jun 28,29]\" e \"[Jun "
        "28-Jul 5]\"), e os 10 jogos levam \"data entre ... (a página dá só o intervalo)\" na observação "
        "(D-228). O ogol só tem os jogos desde 2005. Nos grupos de 1943, 1945 e 1946 nem os jogos existem nas "
        "fontes (só as tabelas da RSSSF).",
        "Autores dos gols só nas páginas da RSSSF que os trazem (as revisadas por Denis Polsinelli, desde 1962 "
        "com falhas, e de 2004 a 2010 e desde 2019). Não há autores de 1942 a 1961, de 1991 a 2003, nem de 2011 "
        "a 2018. Não há cartões: a ESPN e o football-data não têm a liga, e o faroesoccer.com bloqueia o acesso. "
        "A hora é só a do ogol, desde 2005, convertida do horário de Brasília para a hora local das Ilhas Faroé; "
        "7 jogos com a hora que o ogol põe quando não a tem ficam sem hora.",
        "1994: sem 3ª fonte jogo a jogo (a RSSSF só tem a tabela, e a farhist e a far94 não batem entre si). A "
        "classificação fica com os números publicados em 4 clubes. As datas da RSSSF põem um clube em dois jogos "
        "no mesmo dia em 1960, 1966, 1970, 1971 e 1978; ficam as datas dela, explicadas.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): as barragens entre o 9º da 1ª e o 2º da 2ª divisão "
        "(1995 a 2005) e 2027. Também ficam fora os jogos anulados de 1953 (o VB) e de 1964 (o KÍ), e o TB x VB "
        "de 1973, abandonado e anulado.",
    ],
    "alb-1": [
        "Sem datas e sem rodadas de 1930 a 1993/94: nenhuma fonte tem a data jogo a jogo. A RSSSF só dá o "
        "período da temporada e as datas das finais e dos desempates, e o ogol está vazio antes de 1997/98. Em "
        "1995/96 só há a rodada (a RSSSF não dá os dias); em 1996/97, a data só aparece em 32 jogos.",
        "Placares de 1950 a 1993/94: a única fonte jogo a jogo é a matriz da Wikipédia. Em 21 temporadas ela não "
        "fecha com as tabelas publicadas (a da Wikipédia e a da RSSSF, que concordam entre si) em alguns clubes, "
        "quase sempre por um gol ou um resultado. Nesses casos a classificação fica com os números publicados: "
        "53 linhas, com a observação.",
        "Autores dos gols só de 1999/00 a 2008/09 (as rodadas da RSSSF) e nas fichas da Wikipédia das finais de "
        "1945, 1946 e 1948. Sem cartões: a ESPN (\"alb.1\" responde 400) e o football-data não têm a liga.",
        "1950: a Wikipédia só tem a tabela final, acumulada (16 jogos). A RSSSF tem a da 1ª fase e as dos dois "
        "grupos finais, por isso a tabela dela não é conferida nesse ano.",
        "Artilheiro só nas 13 temporadas cuja página da RSSSF o traz.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): os torneios da ocupação italiana (1939, 1940 e "
        "1942), a 1948/49 anulada (alba49.html), as barragens com a 2ª divisão e 2026/27.",
        "A hora do ogol vem no horário de Brasília e passa para a hora local em hora_ogol (fuso.hora_local). A "
        "que cai depois da meia-noite local é a hora desconhecida, e o jogo fica sem hora, com aviso na "
        "temporada. Os 4 jogos de 2023/24 com essa hora ficam no dia seguinte, o da RSSSF e do transfermarkt "
        "(CORRIGE_OGOL, 25/12/2026). Os 2 de 2008/09 ficam com a data do ogol, que é também a da RSSSF.",
        "Intervalo de datas (D-228 e D-245, 26/12/2026): 143 jogos de 1996/97 a 1998/99 estão sob intervalo nas "
        "rodadas da RSSSF (\"Round 2 [Sep 20,21]\"). 96 ficam com o dia do ogol dentro do intervalo, com \"(...; "
        "dia do ogol)\": os 72 de 1997/98, que até 25/12 (PE-58) ficavam sem data, e 24 de 1998/99. 23 ficam sem "
        "data: os 8 de 1996/97, sem outra fonte, e 15 de 1998/99 em que o ogol põe a rodada toda num dia fora do "
        "intervalo. Os outros 24 de 1998/99 ficam com o dia do ogol fora do intervalo, quase sempre 1 dia antes, "
        "porque ele dá dias diferentes na rodada; a observação diz.",
    ],
    "mkd-1": [
        "Sem datas nem rodadas de 1992/93 a 1996/97: o ogol vem vazio até 2004/05, a RSSSF só tem a tabela final "
        "e a Wikipédia só a matriz. Em 1997/98, só 12 das 26 rodadas têm data. Em 2002/03, as rodadas 23 a 25 "
        "ficam sem data, porque a RSSSF as dá fora da sequência. Hora só nos jogos do ogol, na hora local (a de "
        "Brasília convertida). O ogol de 2009/10 e 2010/11 vem sem hora. Em 2005/06 e em quase toda a de 2006/07 "
        "também não há hora: a que o ogol dá cai depois da meia-noite local, que é a hora do jogo sem horário. "
        "Nesses jogos a data do ogol é a da véspera: fica o dia seguinte, o da RSSSF, nos 181 de 2005/06 e nos "
        "167 de 2006/07 em que a página o dá (DIA_SEGUINTE_RSSSF, 25/12/2026). Autores dos gols só de 2000/01 a "
        "2014/15, pelas rodadas da RSSSF; em 2013/14 e 2014/15, só em parte. Sem cartões: a ESPN e o "
        "football-data não têm a liga.",
        "1993/94, 1995/96 e 1997/98: em alguns clubes, a matriz não fecha com as tabelas (um gol; em 1995/96, "
        "vitórias e empates). Não há 3ª fonte jogo a jogo (a RSSSF só tem as tabelas até 1996/97, e em 1997/98 "
        "as rodadas dela concordam com a matriz), então ficam os números publicados. 2010/11: o Vardar caiu em "
        "campo e ficou com a vaga do Miravci, comprada por fusão; fica sem a marca de rebaixado, com a "
        "observação na linha dele (D-18, regra PE-T5; decisão do Guilherme, 24/12/2026).",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): o campeonato macedônio de antes da independência (a "
        "liga da república iugoslava), as barragens com a 2ª divisão e 2026/27. Os jogos anulados de 1997/98 "
        "(Bregalnica Štip, da 14ª rodada em diante) e de 2009/10 (Pobeda, e as rodadas 12 e 13 do Makedonija "
        "G.P. e do Sloga Jugomagnat) ficam fora, como na tabela oficial.",
    ],
    "blr-1": [
        "Datas de 1992 a 1998 pelo transfermarkt (revisão de 26/12/2026, BLR1-002): o ogol não tem esses jogos, "
        "a matriz da Wikipédia não tem datas e a RSSSF não dá o dia de 1992 a 1996. De 1992 a 1996 e nas rodadas "
        "de 1998 sem data, a data é de uma fonte só (o transfermarkt, com a nota). Nas rodadas de 1997 e 1998 em "
        "que a RSSSF dá só o intervalo de dias, fica o dia do transfermarkt dentro do intervalo (D-245). Sem "
        "data: os 240 jogos de 1994/95 (o transfermarkt não tem a temporada); 19 jogos de intervalo em que o "
        "transfermarkt dá o dia fora dele ou a rodada toda num dia só (D-228, com a nota 'data entre ...'); o "
        "1992 Starye Dorogi 2-0 Rechitsa (0-0 no transfermarkt, placar que não fecha com as tabelas); o 1998 "
        "Dynamo Brest x Torpedo Mogilev (a data do transfermarkt daria dois jogos no mesmo dia); e os W.O. sem "
        "jogo (o outono de 1995, 2019 e 2021), com a data marcada na observação.",
        "Autores dos gols só pelas rodadas da RSSSF (1997, 1999 a 2006, as 7 primeiras rodadas de 2007 e desde "
        "2018) e pelas fichas dos dois desempates, e só quando a conta fecha com o placar; de 1992 a 1996, em "
        "1998, no resto de 2007 e de 2008 a 2017 a RSSSF não os traz. Não há cartões: a ESPN e o football-data "
        "não têm a liga.",
        "2022: o Shakhtyor x Belshina da 30ª rodada fica como derrota para os dois, sem gols (plano de coleta, "
        "2.2); a RSSSF conta 3 gols contra cada um e a Wikipédia conta o 4-1 de campo, e as duas tabelas ficam "
        "divergentes nesses dois clubes. Erros de digitação de uma das tabelas, com a outra fechando com os "
        "jogos: 1992/93, 2001 e 2018 na RSSSF e 2009 na Wikipédia. Em 2020 a Wikipédia não conta o 0-3 do Slutsk "
        "x Smolevichi (o Slutsk em quarentena), que a RSSSF conta.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): a liga da RSS da Bielorrússia (1922 a 1991), as "
        "barragens com a 1ª Liga e 2027. Os jogos anulados do Dinamo-93 Minsk em 1998 ficam fora, como na tabela "
        "oficial.",
        "Sem hora de 1999 a 2004 e em metade de 2005: a hora que o ogol dá (19:00 de Brasília) cai depois da "
        "meia-noite em Minsk, é a do jogo sem horário, e fica sem hora. Desde 2005, a hora é a do ogol "
        "convertida para a de Minsk, menos nos 74 jogos em que a data passou a ser a do transfermarkt e da RSSSF "
        "(revisão de 26/12/2026): a hora do ogol é a do dia errado (em 2025, 18:00 de sexta para a rodada toda) "
        "e sai.",
        "Artilheiros só com duas fontes que se conferem (D-75): a lista da RSSSF (witrtops), o quadro da "
        "Wikipédia ru e, em 1992/93, 1999 e 2026, a lista do transfermarkt. Em 1999 ficam os 22 gols de "
        "Stripeikis (ru e transfermarkt; a RSSSF dá 21). Em 1992/93 entra também Romashchenko (19, ru e "
        "transfermarkt; a RSSSF dá só Baranovsky), com o primeiro dos dois clubes da temporada (o Vedrich, chave "
        "Rechitsa). 2026 vem da página da temporada da RSSSF (witr2026) e do transfermarkt (Timofey Simanenka, "
        "15).",
        "2006, Partizan x Neman (BLR1-006): o ogol e a matriz da Wikipédia (en) dão Partizan 3-0 Neman (28/05) e "
        "Neman 2-0 Partizan (16/09); o transfermarkt e a RSSSF dão Partizan 0-2 Neman (28/05) e Neman 0-3 "
        "Partizan (17/09). São duas fontes contra duas, e a Wikipédia ru não tem a matriz: fica o ogol. A tabela "
        "não muda com nenhum dos dois lados.",
    ],
    "ltu-1": [
        "De 1922 a 1938/39 só há as tabelas finais da litohist.html da RSSSF, conferidas com as da Wikipédia, "
        "que as copia. Entram também os placares das finais, dos desempates, do mata-mata de 1930 e de 1935 e "
        "dos jogos regionais sem tabela, todos sem data, sem o local e sem o mando. Nenhuma fonte achada tem os "
        "jogos das ligas e dos grupos; a fonte para depois são os jornais da época (o Lietuvos sportas) e o "
        "lfe.lt.",
        "Em 1990, a Aukščiausioji lyga só tem a tabela: nenhuma fonte achada tem a matriz. Os jogos dos clubes "
        "lituanos na Liga Báltica ficam fora, só citados. Não há datas de 1992/93 a 1994/95, porque a RSSSF só "
        "tem as tabelas e a base é a matriz da Wikipédia. Em 1991, 1991/92, 1995/96 e 1996/97 a RSSSF dá o dia "
        "da rodada como intervalo ('16-17 Aug'): esses 233 jogos ficam sem data, com 'data entre ... (a página "
        "dá só o intervalo)' (D-228). Em 2011 e 2012 a RSSSF só tem a matriz. Os 12 jogos do REO em 2012 ficam "
        "sem data: o ogol dá 0000-00-00 e a RSSSF não tem as rodadas.",
        "Autores dos gols: o mata-mata de 1990 (Wikipédia em lituano), o jogo extra de 1994/95 e as rodadas da "
        "RSSSF de 2004, 2006, do começo de 2007, de 2022 e de 2026 (1.799 gols em 615 jogos). Nas rodadas da "
        "RSSSF, só entram no jogo do mesmo par e do mesmo placar, quando a conta fecha. Nas outras temporadas, a "
        "página da RSSSF não traz os autores da liga. Não há cartões: a ESPN e o football-data não têm a liga.",
        "Em 1992/93, no grupo de rebaixamento, a matriz da Wikipédia dá Neris 1-1 Kareda, e as duas tabelas "
        "fecham com uma vitória de 2-1 do Neris. A RSSSF dessa temporada só tem as tabelas, então não há 3ª "
        "fonte jogo a jogo: ficam os jogos da matriz e os pontos oficiais, com a diferença em ajuste_pontos. Nas "
        "outras divergências, uma das tabelas tem um erro e a outra fecha com os jogos. A da RSSSF erra em "
        "1992/93 (o FBK Kaunas no grupo do título), 1993/94, 1994/95, 1996/97 e 2001. A da Wikipédia erra em "
        "1927 (o 3º da zona do interior de Klaipėda), 1928 (os pontos da mesma zona) e 1932 (os gols sofridos do "
        "Sveikata Kybartai).",
        "Ficam fora do escopo, por decisão do Guilherme em 23/12/2026: 1939/40 (abandonada), 1941 e 1943/44 "
        "(incompletas), 1942 e 1942/43 (guerra), a liga da RSS da Lituânia (1945-1989), o grupo B de 1996/97 (2º "
        "nível pela RSSSF), as barragens com a I Lyga e 2027.",
        "A hora é a do ogol convertida para a de Vilnius. Em 2005, 2006 e em 76 jogos de 2007, ela cai depois da "
        "meia-noite local, é a do jogo sem horário, e fica sem hora. Nesses jogos, o ogol dá o dia anterior (a "
        "meia-noite da Europa vista de Brasília). 387 ficam com a data da RSSSF, o dia seguinte, e 5 de 2005 têm "
        "a mesma data nas duas fontes. 40 sem o dia exato na RSSSF e 4 com outra diferença ficam com a data do "
        "ogol, que pode estar 1 dia antes.",
    ],
    "gib-1": [
        "De 1907/08 a 1997/98, 81 edições têm só o campeão, sem o vice: a RSSSF não tem a tabela nem os jogos, a "
        "Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia. 1952/53 tem só os 2 "
        "primeiros jogos da RSSSF. 1950/51, 1951/52, 1993/94, 1994/95 e 1998/99 têm só a tabela da RSSSF, sem "
        "outra fonte para conferir. A de 1998/99 é parcial, com 10 a 13 jogos por clube. Os gols de 1993/94 não "
        "fecham, como a própria RSSSF anota.",
        "1999/00 quase não tem datas (só 10 jogos). Até 2012/13, as rodadas de mais de um dia da RSSSF ficam sem "
        "a data. Pela D-228, os 49 jogos de 2001/02 nessas rodadas (\"Round 1 [Oct 6-9]\", \"[Nov 3-6]\") levam "
        "\"data entre ... (a página dá só o intervalo)\". A hora só existe desde 2013/14: é a do ogol, "
        "convertida do horário de Brasília para o de Gibraltar; 5 jogos de 2015/16 com a hora de madrugada, um "
        "erro do ogol, ficam sem hora. Os autores dos gols vêm só das fichas do ogol desde 2017/18: as de "
        "2013/14 a 2016/17 vêm sem eles, e a RSSSF não os traz na liga. Não há cartões, porque a ESPN e o "
        "football-data não têm a liga. Os artilheiros só existem desde 2013/14, pela Wikipédia.",
        "Em 1999/00, a tabela da RSSSF tem 1 gol a mais do Lions e 1 gol sofrido a menos do Gibraltar United que "
        "os jogos da mesma página, e não há 3ª fonte; a classificação fica com os números publicados dos dois. "
        "Em 2001/02, 2009/10, 2010/11 e 1998/99, alguns clubes que não estão na temporada seguinte ficam como "
        "rebaixados pela regra, sem o motivo nas fontes: Rock Wolves e Pegasus, PwC Laguna, Lynx, Combined "
        "Services e St Theresa's.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): os 11 \"campeões\" de 1895/96 a 1905/06 do artigo da "
        "Wikipédia (para a RSSSF, a 1ª liga é de 1907, e antes havia só a Merchants Cup, uma copa); 1915/16, "
        "1941/42 a 1944/45 e 1977/78, sem competição; 2019/20, anulada pela covid; as barragens com a 2ª "
        "divisão; e 2026/27.",
        "D-246 (26/12/2026): os 2 jogos com o dia marcado '?' na RSSSF (Glacis United x Manchester 62, '[Apr "
        "19?]' de 2000/01; Manchester 62 x St Joseph's, '[Dec 22?]' de 2009/10) ficam com o dia, com 'data "
        "incerta (a página: 19/04?)'. Os '[May ?]' de 2000/01 e de 2013/14 não dão o dia e continuam sem data. O "
        "Rock Wolves de 2001/02 (6º de 8, sem a zona na página nem o motivo da saída) fica como rebaixado, pela "
        "ausência na temporada seguinte.",
    ],
    "and-1": [
        "Ficam sem data 49 jogos de 1996/97, das rodadas a que a RSSSF não dá a data, e 56 de 1997/98, porque a "
        "RSSSF só tem as rodadas 12 a 22. Pela D-228, 6 jogos de 1996/97 ('Round 5 [Dec 17-20]') levam 'data "
        "entre 17 e 20/12 (a página dá só o intervalo)'. Pela PE-61 (Guilherme, 26/12/2026), os 6 jogos da "
        "rodada 12 de 1996/97 ('Round 12 [Mar 9 or 16]', uma das duas datas) levam 'data 9 ou 16/03 (a página dá "
        "as duas)', no texto do módulo comum (intervalos.py). A hora só existe nos jogos do ogol, desde 2008/09 "
        "(em 2008/09 e 2009/10, só na 1ª fase), convertida do horário de Brasília para o de Andorra; 6 jogos de "
        "2012/13 e 2013/14 ficam sem hora, porque a do ogol cai depois da meia-noite local. Não há autores dos "
        "gols nem cartões: a RSSSF não os traz na liga, a ESPN e o football-data não têm a liga, e as fichas do "
        "ogol são parciais. Os artilheiros (ajuste de 25/12/2026) existem em 22 temporadas, pelo voto das "
        "fontes. Ficam sem artilheiro as 10 que nenhuma fonte traz: 1994/95, 1995/96, 1998/99 a 2002/03, "
        "2004/05, 2005/06 e 2007/08.",
        "1994/95 tem só o campeão e 1995/96 só a tabela final: nenhuma fonte tem os jogos dessas duas edições. "
        "Em 1995/96, a RSSSF dá 25 pontos ao Aldosa (Montanbaldosa), 3 a menos que as 9 vitórias e o empate, sem "
        "dar o motivo; fica o número da RSSSF.",
        "Mando sem uma 3ª fonte: em 7 jogos, a RSSSF dá o mando ao contrário do da matriz da Wikipédia (1 em "
        "1996/97, 5 em 2001/02 e 1 em 2003/04, sem o ogol nesses anos). Fica o mando da matriz, com a rodada e a "
        "data da RSSSF.",
        "Fora do escopo (opção B, decisão do Guilherme de 23/12/2026): a barragem com a Segona Divisió (Partit "
        "de Promoció) e 2026/27. Os jogos anulados ficam fora, como na tabela oficial: os do CE Benito em "
        "1999/2000 e os do Pas de la Casa em 2025/26.",
    ],
    "mlt-1": [
        "Não há datas de 1909/10 a 1991/92 nem de 1993/94 a 1995/96: o ogol só tem os jogos desde 2008/09, e as "
        "rodadas da RSSSF só trazem o dia do jogo desde 1998/99. Em 1992/93, 86 dos 90 jogos têm data pela "
        "RSSSF, que não dá o mando. Em 1996/97 e 1997/98, só 31 e 21 jogos têm data, porque a RSSSF dá os dias "
        "da rodada. Pela D-228, 198 jogos dessas duas temporadas levam \"data entre ... (a página dá só o "
        "intervalo)\", do 1º ao último dia do colchete da rodada (\"[Aug 24,25,26]\", \"[Oct 15, Nov 8, Dec "
        "3]\"). Antes de 1995/96 não há rodada. Os autores dos gols existem só em 2004/05, pelas rodadas da "
        "RSSSF. Não há cartões, estádio nem público: a ESPN só cobre de 2016/17 a 2024/25, sem os autores, e o "
        "football-data não tem Malta.",
        "Em 21 temporadas antes de 1995/96, a matriz da Wikipédia não fecha com as tabelas publicadas em alguns "
        "clubes, com as duas tabelas de acordo entre si: a classificação fica com os números publicados. Três "
        "casos seguem divergentes, sem uma 3ª fonte jogo a jogo: 1909/10 (8 dos 10 jogos na matriz), 1978/79 "
        "(grupo B e grupo de rebaixamento) e 2011/12. Neste último, o ogol e a matriz dão Marsaxlokk 2-2 Tarxien "
        "Rainbows, e as duas tabelas contam o jogo como vitória do Tarxien por 2-0.",
        "Em 1988/89, o mini-torneio de rebaixamento entre Naxxar Lions, Hibernians e Rabat Ajax só tem a tabela "
        "na RSSSF, sem os jogos. Os 4 jogos de 1933/34 vêm da tabela de confrontos do artigo, sem data e sem o "
        "mando.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): 1910/11, 1915/16 e 1940/41 a 1943/44, que não foram "
        "disputados; as barragens com a 2ª divisão; os play-offs de vaga europeia; e 2026/27. Os W.O. de "
        "desempate de 1929/30 e 1932/33, que não tiveram jogo, ficam só como observação na edição.",
    ],
    "est-1": [
        "Sem datas de 1929 a 1997/98, a não ser no mata-mata de 1921 a 1928 (Wikipédia em estoniano), no "
        "desempate de 1993/94 e em parte das rodadas de 1997/98 (RSSSF): a matriz da Wikipédia e as tabelas de "
        "resultados da RSSSF não as têm, e o ogol vem vazio antes de 1999. Os 22 jogos das 6 rodadas de 1997/98 "
        "que a RSSSF dá só como intervalo de dias ficam sem data, com 'data entre ... (a página dá só o "
        "intervalo)' (D-228). Os 3 jogos da 9ª rodada da primavera de 1998 ('[Jun 7,8?]') também ficam sem data, "
        "com 'data entre 7 e 8/06 (a página dá só o intervalo, com \"?\")'. O Narva Trans x TVMK de '[Jun 10?]' "
        "fica com o dia, com 'data incerta (a página: 10/06?)' (D-246, 26/12/2026). Em 1992, a RSSSF só dá a "
        "tabela de resultados, com cada jogo dos dois lados: o mandante do pacote é o clube da linha de cima, e "
        "o mando real não está nas fontes. Sem cartões (a ESPN e o football-data não têm a liga). Autores dos "
        "gols: só no mata-mata (Wikipédia em estoniano), no desempate de 1993/94 e nas rodadas da RSSSF de "
        "1997/98 a 2007, 2022 e 2026; a RSSSF não os tem de 1992 a 1996/97, de 2008 a 2021 e de 2023 a 2025.",
        "Em 1932, a matriz da Wikipédia dá um gol a menos ao Narva THK e um gol sofrido a menos ao Puhkekodu que "
        "as duas tabelas: a classificação fica com os números publicados. Em 2025, o ogol dá dois jogos do Flora "
        "e do Paide em 21/06, e a RSSSF desse ano não tem as rodadas para dizer qual data está errada. A ordem "
        "de 1995/96 (a fase regular) e a de 2017 não saem de nenhum critério calculado; ficam as oficiais.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): 1941 e 1944 (não disputados), 1942 e 1943 (guerra), "
        "a liga da RSS da Estônia (1945 a 1991), os torneios de acesso, as barragens com a Esiliiga e 2027. Em "
        "1928 entra só a final do Liiduklass (TJK 4-1 Merkur), sem as rodadas distritais. Os jogos de 1993/94 do "
        "Tevalte, desclassificado, valem para os adversários, e ele fica no fim da classificação sem números, "
        "como na tabela oficial.",
        "A hora do ogol vai convertida para a de Tallinn. De 1999 a 2002, ela cai depois da meia-noite local, é "
        "a do jogo sem horário, e fica sem hora: a hora dos jogos do ogol existe desde 2003. A data desses jogos "
        "sem hora bate com a da RSSSF (406 de 431 conferidos), ao contrário do lva-1 e do ltu-1, e fica a do "
        "ogol.",
    ],
    "geo-1": [
        "Sem datas de 1990 a 1994/95 nem em 1997/98. Antes de 2005/06 o ogol não tem os jogos: as edições de "
        "1991 a 2004/05 vêm vazias, e não há 1990 nem 2016. A matriz da Wikipédia não tem datas, e a RSSSF só "
        "tem as matrizes até 1994/95 e as rodadas sem os dias em 1997/98. De 1995/96 a 2004/05 e em 2016, a data "
        "é a da rodada ou a do jogo na RSSSF, só em parte dos jogos de 1996/97 e de 1998/99 a 2000/01. Quando a "
        "rodada dá só o intervalo (\"[Aug 14-16]\"), o jogo fica sem data, com \"data entre ... (a página dá só "
        "o intervalo)\" (D-228: 159 jogos, 16 em 1996/97, 78 em 1998/99, 62 em 1999/2000 e 3 em 2000/01). O dia "
        "marcado com \"?\" fica, com \"data incerta\" (D-246: 1 jogo em 1999/2000). Desde 2017, quando o "
        "transfermarkt e a RSSSF concordam num dia diferente do do ogol (o ogol dá a data da rodada), fica o "
        "deles, sem a hora (13 jogos de 2017, 2018, 2019 e 2025: GEO1-001). A hora é a do ogol, convertida do "
        "horário de Brasília para o de Tbilisi, e a das fichas da Wikipédia nos play-offs de 2016. Em 2005/06, a "
        "hora do ogol cai depois da meia-noite local, é a do jogo sem horário, e fica sem hora (só 2 jogos a "
        "têm). Na prática, a hora existe desde 2006/07.",
        "Autores dos gols só onde a RSSSF os traz e a conta fecha com o placar: de 1999/2000 a 2005/06 (em parte "
        "em 2000/01 e 2003/04) e de 2022 a 2026 (metade em 2024). Também há os do desempate de 2003/04 e dos "
        "play-offs de 2016, pelas fichas da Wikipédia. De 2006/07 a 2021 quase não há autores. Não há cartões, "
        "porque a ESPN e o football-data não têm a liga, e a RSSSF não tem a lista de artilheiros da liga.",
        "De 1990 a 1993/94, a matriz da Wikipédia en (que cita o globalsportsarchive) e a da RSSSF divergem no "
        "mando de centenas de jogos (o mesmo placar no campo do outro clube). A matriz da Wikipédia ru dá sempre "
        "o mesmo que a RSSSF. Nos 206 pares em que as duas põem os dois jogos no campo do outro clube, fica o "
        "mando delas, e as tabelas não mudam (2 contra 1, GEO1-003). São 412 jogos: 82 em 1990, 180 em 1991/92, "
        "124 em 1992/93 e 26 em 1993/94. Em 1991 (turno único) a ru só dá o triângulo da matriz, sem o mando, e "
        "fica o da en. A RSSSF e a ru podem ter a mesma origem. Em 1990 (o Iveria Khashuri, por um gol) e em "
        "1992/93 (6 clubes, nos gols), a matriz não fecha com as tabelas, que concordam entre si, e a "
        "classificação fica com os números publicados nesses clubes. Nas outras divergências (1994/95, "
        "1999/2000, 2011/12 e 2014/15), uma das tabelas tem erro de digitação e a outra fecha com os jogos.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): a liga da RSS da Geórgia (1927 a 1989), as barragens "
        "com a 2ª divisão, o grupo misto de acesso e rebaixamento de 2011/12 e 2027.",
    ],
    "nir-1": [
        "Sem datas de 1890/91 a 1995/96: o ogol só tem os jogos desde 2003/04, a matriz da Wikipédia e a nilhist "
        "não trazem o dia, e as páginas da RSSSF de 1977/78 a 1994/95 só têm a tabela (a de 1995/96 dá as "
        "rodadas, sem o dia). Só os desempates pelo título têm data, pelas fichas da Wikipédia. Em 1997/98 (23 "
        "jogos) e 1998/99 (5), a RSSSF dá só o intervalo da rodada (\"Round 12 [Oct 30, Nov 1]\"): esses jogos "
        "ficam sem data, com \"data entre ... (a página dá só o intervalo)\" na observação (D-228). Os autores "
        "dos gols vêm da ESPN de 2008/09 a 2015/16 e em 2020/21, da página da RSSSF de 2004/05 e das fichas dos "
        "desempates (a ESPN não traz os lances nos outros anos). A hora é a local de Belfast, desde 2003/04, "
        "pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem "
        "contra uma; sem isso, a da ESPN (desde 2008/09, no dia do jogo e com o mesmo placar), depois a do ogol, "
        "passada do horário de Brasília para o fuso da liga (PE-T1). 62 jogos ficaram com a hora da ESPN no "
        "lugar da do ogol, e 202 sem hora no ogol ganharam a da ESPN. Os jogos que o ogol marca com a meia-noite "
        "do dia seguinte (jogo sem hora) ficam sem hora quando a ESPN não os tem. Um jogo do split de 2010/11 "
        "(Coleraine x Glenavon) fica sem data: o ogol dá \"0000-00-00\", a página da RSSSF dessa temporada só "
        "tem as tabelas e a ESPN não tem o jogo com o mesmo placar.",
        "19 das 125 temporadas não fecham inteiras. Em 13, a matriz da Wikipédia tem jogos a menos ou gols "
        "diferentes das tabelas, e a classificação fica com os números publicados: 1890/91 a 1892/93, 1911/12, "
        "1920/21, 1932/33, 1956/57, 1960/61, 1967/68, 1977/78, 1980/81, 1995/96 e 1997/98. Nas outras 6, só a "
        "tabela da RSSSF difere (os pontos ou um gol), e a da Wikipédia fecha com os jogos: 1893/94, 1923/24, "
        "1983/84, 1993/94, 2005/06 e 2006/07. Em 1983/84 e 1993/94, a RSSSF não desconta os pontos que a "
        "Wikipédia tira do Larne (2) e do Omagh Town (9).",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): as 11 temporadas não oficiais das guerras (Belfast & "
        "District League de 1915/16 a 1918/19 e Northern Regional League de 1940/41 a 1946/47), as barragens com "
        "a 2ª divisão, os play-offs da vaga europeia e 2026/27.",
    ],
    "lux-1": [
        "Não há datas de 1916/17 a 1995/96: as matrizes da RSSSF e da Wikipédia não as têm, e o ogol só tem os "
        "jogos desde 2006/07. De 1910/11 a 1915/16, só parte dos jogos tem data, pelas rodadas das páginas da "
        "RSSSF. De 1996/97 a 2005/06 também, porque a RSSSF às vezes só dá os dias da rodada. Pela D-228, 203 "
        "desses jogos (1996/97 a 2000/01; \"Round 5 [Oct 2,3]\", \"Round 1 [Apr 30, May 1]\") levam \"data entre "
        "... (a página dá só o intervalo)\". Antes de 1996/97 não há rodada, fora a desses primeiros anos. Os "
        "autores dos gols só existem de 2004/05 a 2009/10, pelas rodadas da RSSSF. Não há cartões, estádio nem "
        "público: a ESPN e o football-data não têm a liga, e as fichas do ogol não foram baixadas.",
        "A 1909/10 tem os 21 jogos conhecidos entre os 6 que terminaram, das rodadas da RSSSF (lux1910.html, com "
        "as datas; decisão do Guilherme, 24/12/2026). Dois deles não têm placar (\"bt\", vit_m), e um é W.O. "
        "Eles não fecham com a tabela final da RSSSF (26 jogos, sem os gols), e a classificação fica com ela. Os "
        "grupos de rebaixamento de 1992/93 e 1993/94 só têm as tabelas. Na 1944/45, as séries regionais não têm "
        "os jogos. De 1987/88 a 1993/94, 20 clubes do grupo do título têm meio ponto nos pontos oficiais. Nesses "
        "casos, pontos e ajuste_pontos ficam vazios, com o valor na observação, como no chn-1.",
        "Em 1921/22, as duas matrizes são iguais e ficam a 2 gols das duas tabelas no Red Boys e no Tricolore "
        "Muhlenweg. Em 1924/25, o Spora é campeão pela federação, como na RSSSF e na Wikipédia, mas a "
        "classificação usa os números dos jogos: o Stade fica em 2º, também com 21 pontos, sem o ponto a menos "
        "que o livro da federação lhe dá.",
        "Ficam fora do escopo, por decisão do Guilherme em 23/12/2026: 1912/13 e 1940/41 a 1943/44 (não "
        "disputados; a Gauliga Moselland, liga alemã da ocupação, também fica fora), 2019/20 (abandonada, sem "
        "campeão), as barragens com a 2ª divisão e 2026/27. Fica fora também o desempate pelo 2º lugar do grupo "
        "A de 1990/91, entre o Red Boys e o Jeunesse Wasserbillig, que é da 2ª divisão.",
        "A hora (desde 2006/07, pelo ogol) é a local de Luxemburgo, passada do horário de Brasília (PE-T1); "
        "2006/07 fica sem hora, porque o ogol só tem a meia-noite que marca os jogos sem hora.",
        "D-246 (26/12/2026): 12 jogos com o dia marcado '?' na RSSSF ficam com o dia, com 'data incerta (a "
        "página: DD/MM?)': os 6 da rodada 7 de 1997/98 ('Round 7 [Oct 26?]'), 5 de 1998/99 ('[Jan 27?]', '[May "
        "4?]', '[Apr 6?]' duas vezes, '[Mar 30?]') e o Grevenmacher x Union de 2000/01 ('[Nov 29?]'). Nenhum "
        "clube fica com dois jogos no mesmo dia.",
    ],
    "mne-1": [
        "Os autores dos gols só existem em 2006/07 (403 dos 414 gols; 2 jogos em que a RSSSF escreve os autores "
        "com erro ficaram sem eles) e na 1ª rodada de 2007/08 (13 gols). Não há cartões: a ESPN e o "
        "football-data não têm a liga, e a Wikipédia só traz autores nas barragens, que ficaram fora do escopo. "
        "A hora é a local de Podgorica, a do ogol passada do horário de Brasília (PE-T1). Falta em 2006/07 e em "
        "parte das temporadas de 2007/08 a 2012/13, porque o ogol não a dá; em 2008/09, 36 jogos que o ogol marca "
        "com a meia-noite (sem hora) ficam sem hora.",
        "Em 2011/12 e 2025/26 a RSSSF só tem a tabela final, então os jogos foram conferidos só com a matriz da "
        "Wikipédia. Em 2008/09 as duas tabelas publicadas não concordam entre si nos gols de 7 clubes, e cada "
        "uma fecha com uma parte dos jogos; ficaram os placares do ogol, sem uma 4ª fonte jogo a jogo para "
        "desempatar. Em 2006/07, 2012/13 e 2024/25 uma das tabelas diverge e a outra fecha com os jogos: a "
        "Wikipédia não tem a punição do Zeta, erra gols do Budućnost e do Lovćen e não conta o W.O. de 2025.",
        "Ficaram fora do escopo, por decisão do Guilherme em 23/12/2026: as ligas regionais e da república na "
        "Iugoslávia (1922 a 2005/06), a fase na Sérvia e Montenegro (que está no srb-1), as barragens com a 2ª "
        "divisão e 2026/27.",
    ],
    "wal-1": [
        "Sem datas em 1992/93, 1994/95, 1996/97 e 1997/98, porque nenhuma fonte as tem. O ogol traz 1992/93 sem "
        "datas e com as rodadas R1 a R40 numa liga de 38 rodadas, e as edições de 1994/95 a 1998/99 vêm vazias; "
        "a RSSSF só tem as tabelas e, em 1997/98, a matriz. Esses jogos ficam só com o placar da matriz da "
        "Wikipédia. Antes de 1998/99, só 1993/94 tem rodada (pelo ogol). 1995/96 tem a data e o público da "
        "RSSSF, mas não a rodada. Em 1998/99, só 202 dos 272 jogos têm data, porque a RSSSF dá vários dias em 9 "
        "rodadas: 70 desses jogos levam 'data entre ... (a página dá só o intervalo)' na observação (D-228). Os "
        "2 com a data com '?' na RSSSF ficam com o dia e 'data incerta (a página: 24/03?)' (D-246, 26/12/2026). "
        "A hora é a local do País de Gales, pela ordem única das fontes (PE-57, decisão do Guilherme de "
        "25/12/2026): duas que concordam valem contra uma; sem isso, a da ESPN (desde 2010/11), depois a do "
        "ogol, passada do horário de Brasília (PE-T1). 101 jogos ficaram com a hora da ESPN no lugar da do ogol, "
        "e 235 sem hora no ogol ganharam a da ESPN. De 1999/2000 a 2001/02, o ogol só tem a meia-noite que marca "
        "os jogos sem hora, e esses 935 jogos ficam sem hora.",
        "Os autores dos gols só aparecem onde a RSSSF os dá (sobretudo de 1999/2000 a 2004/05) e nos jogos que a "
        "ESPN tem, de 2010/11 a 2024/25, quando os gols dela fecham com o placar. 2025/26 fica sem autores. Não "
        "há fonte em lote para cartões, artilheiros, estádio e árbitro.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): os play-offs de vaga europeia (desde 2010/11), as "
        "barragens e promoções com a 2ª divisão, as ligas regionais de antes de 1992/93 e 2026/27.",
    ],
    "smr-1": [
        "Faltam datas de 1985/86 a 1997/98: só há a da 1ª rodada de 1985/86 e a de algumas finais. Faltam também "
        "em 2010/11 e 2011/12, em que a RSSSF só tem as tabelas e o play-off e a base é a matriz da Wikipédia, "
        "sem datas. Pela D-228, 79 jogos de 1996/97, 1998/99 e 1999/2000, das rodadas de dois dias da RSSSF "
        "(\"[Mar 1,2]\", \"[Dec 8, 9]\"), levam \"data entre ... (a página dá só o intervalo)\". A hora só vem "
        "nos jogos do ogol: 2008/09 (só a fase de grupos), 2012/13 e desde 2018/19, passada do horário de "
        "Brasília para a hora local de San Marino (PE-T1); um jogo de 2023 (ogol:8905956), cuja hora cairia às "
        "02:00 do dia seguinte, fica sem hora. Os autores dos gols só entram onde a RSSSF os traz e a conta "
        "fecha com o placar: 645 gols, 499 de 2004/05. Não há cartões, porque a ESPN e o football-data não têm a "
        "liga. Os artilheiros (ajuste de 25/12/2026) existem em 21 temporadas, pelo voto das fontes. Faltam nas "
        "17 que nenhuma fonte traz (1986/87 a 1989/90, 1991/92 a 1996/97, 1999/2000 a 2002/03, 2005/06, 2006/07 "
        "e 2008/09) e em 3 com as fontes divergentes (2010/11, 2015/16 e 2016/17).",
        "1987/88, 1988/89 e 1989/90 têm a fase de liga só com a tabela final: nenhuma fonte tem os jogos, e as "
        "duas tabelas, iguais, nem fecham sozinhas nos gols. Os jogos do play-off entram. Em 1985/86, 1986/87 e "
        "1992/93, a matriz da Wikipédia é a única fonte dos jogos (a RSSSF só tem a 1ª rodada de 1985/86) e não "
        "fecha com as tabelas da Wikipédia e da RSSSF, que concordam entre si. Por isso, a classificação final "
        "fica com os números publicados.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): a tabela da Serie A2 de 1986/87 a 1995/96 (os clubes "
        "dela que jogaram o play-off do título entram só com esses jogos), o play-off do 2º lugar e da vaga "
        "europeia de 2022/23 a 2025/26 (como no mlt-1) e 2026/27.",
    ],
    "urs-1": [
        "Hora só de 1970 a 1990 (menos 1980), pelo ogol, na hora local de cada cidade (PE-T1): o ogol guarda a "
        "hora local no relógio de Madri (Lisboa em 1989 e 1990) e a mostra em Brasília, e o importador a passa "
        "de volta; os 3554 jogos que o ogol marca com a meia-noite ou com 00:00 ficam sem hora, e o ogol não tem "
        "a hora de 1991 nem os jogos do outono de 1976, e as edições de 1936 a 1969 vêm vazias. O público é o da "
        "RSSSF, que falta em 1940, de 1949 a 1953 e de 1955 a 1962, e em parte de 1954. Os autores dos gols são "
        "os da RSSSF (31.248 dos 31.307 gols), só quando a soma fecha com o placar; o gol de 1962 que a RSSSF dá "
        "sem autor (\"? 48\") fica fora do gols.csv. Não há cartões, árbitros nem estádios.",
        "Os jogos dos desistentes de 1952 (o CDSA, 3 jogos) e de 1953 (o MVO, 6 jogos) só estão na Wikipédia ru "
        "(seção \"Аннулированные матчи\", com a data, o mandante e o placar de campo): entram como n/p, sem "
        "rodada, fora das tabelas. Os 3 do CDSA somam a linha da RSSSF; os 6 do MVO somam 6-6 nos gols, como a "
        "tabela da ru, e a RSSSF dá 6-5. Os 20 jogos do Lokomotiv Tbilisi em 1940 e o do Žalgiris em 1990 também "
        "entram como n/p, com o placar de campo na observação.",
        "A matriz da Wikipédia de 1980 não serve de conferência: 91 placares diferentes da RSSSF, e o ogol fica "
        "do lado da RSSSF em todos. Em 1938, 1960, 1983 e 1985 uma das duas tabelas publicadas tem erro de "
        "digitação; a outra fecha com os jogos.",
        "Fora do escopo (decisão do Guilherme, 23/12/2026): o 1941 (abandonado pela guerra), 1942 a 1944 (não "
        "jogados), os torneios de seleções de cidades e repúblicas de 1922 a 1935, as barragens com a 1ª Liga "
        "(1960, 1961, 1985 e 1990), as divisões de baixo e a Copa.",
        "Datas e mandos: fica a RSSSF. De 1970 a 1991, quando o ogol e a lista de jogos da Wikipédia ru dão o "
        "mesmo dia, diferente do da RSSSF, fica o dia delas (21 jogos, 2 fontes contra 1). As outras 37 datas e "
        "os 19 mandos em que só a ru discorda ficam com a RSSSF, com a nota \"a Wikipédia ru dá ...\". Os mandos "
        "são 2 contra 2 (RSSSF e matriz en contra ogol e ru) ou 1 contra 1, e não houve 3ª fonte independente "
        "(os protocolos do fc-dynamo.ru e do cska-games.ru não foram consultados).",
    ],
    "srb-1": [
        "Sem datas de 1992/93 a 1995/96 e na maior parte de 1996/97 e 1997/98: o ogol não tem os jogos, e a "
        "RSSSF só tem as rodadas da IA, quase sempre sem o dia do jogo. Os 152 jogos das rodadas que a RSSSF dá "
        "em dois dias (\"Round 1 [Aug 9,10]\"; 48 em 1996/97 e 104 em 1997/98) ficam sem data, com \"data entre "
        "9 e 10/08 (a página dá só o intervalo)\" (D-228, o texto do módulo comum). O Mladost Lučani x Obilić de "
        "1997/98 fica em 11/10/1997, com \"data incerta (a página: 11/10?)\" (D-246). Sem autores dos gols e "
        "cartões: a ESPN e o football-data não têm a liga; a RSSSF traz os autores nas rodadas desde 1998/99, "
        "fonte possível para depois.",
        "1993/94 (a IB: Rudar Pljevlja, Hajduk Kula e Jastrebac) e 1997/98 (a IB): a matriz não fecha com as "
        "tabelas e a RSSSF não tem as rodadas da IB para conferir.",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): a liga iugoslava de 1923 a 1991/92 (a competição "
        "seguinte, yug-1), as barragens com a 2ª divisão e 2026/27.",
    ],
    "bul-1": [
        "Sem datas de 1937/38 a 1998/99 (o ogol não tem os jogos; a base é a matriz da Wikipédia), nem no mata-mata de "
        "1940/41 a 1947/48 fora as finais; sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; só os "
        "das fichas das finais do mata-mata).",
        "Mata-mata em jogo único: o mando não vem nas fontes (fica a ordem da RSSSF).",
        "22 das 81 temporadas de liga: a matriz ou o ogol não fecham com as tabelas em alguns clubes (quase sempre um gol, "
        "com a Wikipédia e a RSSSF de acordo entre si): ficam os números publicados.",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): 1923/24 e 1943/44 (não terminaram), 1926/27 (não houve), "
        "1949/50 (abandonado), as barragens com a 2ª divisão e 2026/27.",
        "Sem hora em 461 jogos (quase todo 1999/00 e 2000/01): o ogol dá a meia-noite do dia vista de Brasília, a "
        "hora que ele põe quando não tem a hora. Três jogos de 30/09/2012 ficam às 23:00, como o ogol dá (o "
        "transfermarkt dá 17:00).",
    ],
    "svn-1": [
        "Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; a RSSSF traz os autores nas "
        "páginas das temporadas, fonte possível para depois). Sem datas nos jogos de 1995/96 e de metade de "
        "1996/97 (o ogol não as tem) e nos grupos finais de 2004/05 (só a matriz). Os 328 jogos de 1997/98 a "
        "2001/02 sob intervalo de datas nas rodadas da RSSSF (\"Round 7 [Sep 18,19]\") ficam com o dia do ogol, "
        "que põe todos os jogos de cada intervalo num dia só, o da rodada. A observação diz \"data entre ... (a "
        "página dá só o intervalo; dia do ogol)\" (D-245, 26/12/2026, no lugar da PE-58 de 25/12).",
        "1993/94: o Svoboda Ljubljana, 13º, não está em 1994/95 e as fontes não dão o motivo. A zona eram os 2 "
        "últimos, então ele fica sem a marca de rebaixado, com \"não caiu: saiu da liga fora da zona de queda "
        "(as fontes não dão o motivo)\" (D-18, item 1 do parecer de 26/12/2026).",
        "Fora do escopo (decisão do Guilherme, 22/12/2026): a liga da república da Eslovênia na Iugoslávia (1920 "
        "a 1991), as barragens com a 2ª divisão e 2026/27.",
    ],
    "isr-1": [
        "Sem datas de 1949/50 a 1984/85 (o ogol não tem os jogos; a base é a matriz da Wikipédia) e sem autores dos gols e "
        "cartões fora de 2020/21 (a ESPN só tem os lances nesse ano).",
        "Temporadas da matriz (1961/62 a 1980/81) com diferenças pequenas entre os jogos e as tabelas: ficam os números "
        "publicados na classificação. 2011/12 e 2013/14: um ou dois jogos que nem o ogol nem a matriz dão como as tabelas.",
        "1949/50: o jogo Hapoel Petah Tikva 2-3 Beitar Tel Aviv foi anulado (nota da Wikipédia), mas está na matriz.",
        "Fora do escopo (decisão do Guilherme, 16/12/2026): a Liga da Palestina (1931/32 a 1946/47, no Mandato Britânico), as "
        "barragens com a 2ª divisão e 2026/27.",
        "Sem hora em 2.445 jogos (1990/91 a 1994/95, 1999/00 a 2005/06 e alguns outros): o ogol dá a meia-noite do "
        "dia vista de Brasília (19:00 a 22:00), a hora que ele põe quando não tem a hora; na hora local cairia de "
        "madrugada, e o jogo fica sem hora.",
    ],
    "aze-1": [
        "Sem datas de 1992 a 2000/01 (o ogol não tem os jogos; só as da fase final de 1993, pelas fichas da "
        "Wikipédia) e sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; a RSSSF traz os "
        "autores nas páginas recentes).",
        "1992 a 2000/01: a matriz da Wikipédia não fecha com as tabelas em vários clubes (gols e W.O.), e a "
        "classificação fica com os números publicados. W.O. sem placar (\"–\") com o vencedor pelas tabelas; os "
        "2 de 1993/94 (İnşaatçı Bakı x Viləş Masallı) pela matriz da RSSSF (\"+:-\"). Os gols do İnşaatçı em "
        "1993/94 não fecham com nenhuma das tabelas, que divergem entre si.",
        "Saída sem motivo nas fontes: o Fərid Bakı (7º em 1996/97) não está em 1997/98. Fica 'não caiu' (D-18), "
        "sem o motivo. 1997/98: o Kür-Nur (Energetik Mingəçevir) fica rebaixado pela RSSSF ('Relegated: Kur Nur, "
        "U18 and Garabagh'); a Wikipédia en diz que ele desistiu no fim da temporada.",
        "Fora do escopo (decisão do Guilherme, 16/12/2026): 2001/02 (abandonado, resultados anulados), 2002/03 "
        "(não houve), os campeonatos da república soviética do Azerbaijão (1928 a 1991), as barragens e 2026/27.",
        "Artilheiros só com 2 fontes (D-75): a lista da Wikipédia en conferida com a Wikipédia ru e com a RSSSF. "
        "Ficam fora 2000/01 (Pasha Aliyev: en 12, ru 13, sem 3ª fonte) e dois dos quatro de 2019/20 (Babaei e "
        "Dabo, só na en).",
        "Datas: o transfermarkt só tem a liga desde 2008/09. As datas do ogol só mudam quando o transfermarkt e "
        "a RSSSF concordam noutro dia (43 jogos); as outras diferenças com a RSSSF ficam as do ogol e estão "
        "contadas na ficha.",
    ],
    "ukr-1": [
        "Sem autores dos gols e cartões: a ESPN e o football-data não têm a liga ucraniana (fonte possível: a "
        "ficha de cada jogo no ogol ou no site da UPL).",
        "Mando com as fontes divididas em 4 pares (UKR1-007): 2009/10 Shakhtar x Zorya e 2014/15 Mariupol x "
        "Volyn, Chornomorets e Dynamo (em 2014 houve troca de mando por causa da guerra). O ogol e as matrizes "
        "da Wikipédia en e uk dão um mando, o transfermarkt e a RSSSF o outro. Fica o do ogol, com a nota no "
        "jogo, até uma 4ª fonte (o site da UPL ou dos clubes).",
        "1999/00 e 2001/02: empates no confronto direto desfeitos pelos gols fora de casa nele (nota da "
        "Wikipédia), critério que o cálculo não tem. Tabelas da RSSSF que não fecham (a da Wikipédia fecha): "
        "1993/94 (Zorya), 2008/09 (FC Kharkiv, sem a punição) e 2016/17 (Dnipro x Volyn, interrompido e dado "
        "0-3).",
        "Fora do escopo (decisão do Guilherme, 16/12/2026): os campeonatos da república soviética da Ucrânia "
        "(1921 a 1991), as barragens com a 2ª divisão, o play-off pela vaga europeia de 2019/20 e 2026/27.",
        "Cidade de cada época (D-29 a 1; UKR1-010): o Shakhtar, o Zorya, o Olimpik e o Stal jogaram longe de "
        "casa desde 2014 (guerra no Donbass). O texto, feito com as notas da RSSSF, está em CIDADES_DA_EPOCA do "
        "clubes_ukr.py e entra no pacote quando o clubes.csv da Europa tiver a coluna observacao.",
        "Datas: ficam as do ogol, menos as 211 em que o transfermarkt e a RSSSF dão o mesmo outro dia "
        "(UKR1-005). Em 4 jogos (1995/96 1, 1996/97 2, 1998/99 1) o ogol dá a data da rodada, mas o "
        "transfermarkt e a RSSSF diferem em 1 dia entre si: fica o ogol, com a nota das duas datas. O "
        "transfermarkt não tem 1992/93, e as páginas da RSSSF de 1993/94 e 1994/95 não trazem as rodadas.",
    ],
    "cro-1": [
        "Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; as páginas da RSSSF não trazem "
        "os autores). Fonte possível: a ficha de cada jogo no ogol ou o hrnogomet.com, jogo a jogo.",
        "Datas: algumas datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as "
        "do ogol, menos as 17 que o transfermarkt e o site da liga (hnl.hr) corrigem (CORRIGE_OGOL, CRO1-006, "
        "24/12/2026).",
        "Fora do escopo (decisão do Guilherme, 09/12/2026): os campeonatos regionais antes de 1941, os da guerra "
        "(1940/41 a 1943/44), 1946 e as ligas da república dentro da Iugoslávia, a liga B de 1995/96 e 1996/97, "
        "os play-offs de rebaixamento e 2026/27 (em andamento).",
        "A hora é a local de Zagreb, pelo ogol (no horário de Brasília, convertida), desde 1999/00; 2004/05 fica "
        "com 57 de 192, porque o ogol dá a marca de hora desconhecida; em 2005/06 o transfermarkt dá 1 h a mais em "
        "76 de 187 jogos, sem uma 3ª fonte.",
    ],
}

# decisões que a coleta tomou e entregou ao agente de revisão para conferir (não é pendência da coleta)
REVISAO: dict[str, list[str]] = {
    "ita-1": [
        "Era antiga: as 36 classificações de grupo que diferem dos jogos e a identidade dos clubes antigos "
        "(clubes_ita.py, _ANTIGOS).",
        "Era antiga (revisão de 03/12/2026): vice = o finalista derrotado quando a última fase do campeão é uma "
        "final (1901 Genoa, 1902 Milan, 1921/22 CCI Fortitudo, 1923/24 Savoia; RC4-004); mando invertido no jogo "
        "de volta do calendário da it.wiki (RC4-005); finais em tabela simples lidas (1921/22, 1923/24 a "
        "1925/26).",
        "Era antiga (revisão de 03/12/2026, 2ª parte): datas com \"&nbsp;\" e \"1° apr.\" lidas, cada data só "
        "pelas linhas do rowspan e linhas de tabela escritas em várias linhas de texto juntadas (713 jogos sem "
        "data caem para 138; RC4-007); o calendário de um lado só (data, jogo, placar) é o jogo como escrito, "
        "sem inverter o mando (128 jogos de 1921/22 CCI, 1922/23 e 1924/25 voltam ao mando certo); 1912/13: os 6 "
        "jogos das seções que o regulamento manteve no grupo final ficam uma vez só (RC4-006) e o \"Verona\" da "
        "tabela é o Hellas de 1907; 1909: fichas lidas antes do calendário não duplicam o jogo; fases em "
        "português e na ordem das datas (RC4-008).",
        "Regra D-228 (25/12/2026), intervalo de datas: o único intervalo nas fontes da 1ª divisão é a 30ª rodada "
        "de 1947/48 na RSSSF (ital48.html, '15-22 apr 1948'). Os 10 jogos têm o dia exato do engsoccerdata e do "
        "ogol (Inter x Livorno em 15/04 e os outros em 21/04), todos dentro do intervalo, e ficam como estão. A "
        "Wikipédia it não dá intervalo em nenhuma célula de data de jogo.",
        "Parecer de 26/12/2026: D-247 em 1945/46 (grupos Norte de 14 e Centro-Sul de 11): os 17 que não foram ao "
        "grupo final seguem pelos pontos por jogo, depois o saldo e os gols pró por jogo (do 10º ao 24º mudam; o "
        "Brescia segue 9º). Item 1 (D-18): a Triestina 1946/47, 20ª, foi readmitida por razões políticas "
        "('rebaixado em campo e readmitido'). A Udinese (2ª) e o Catania (12º) de 1954/55 seguem rebaixados pela "
        "FIGC por corrupção, com o motivo. Item 2: 1979/80, Pescara acima de Milan e Lazio (rebaixados pelo "
        "Totonero), exceção declarada da trava de ordem.",
    ],
    "sco-1": [
        "Temporadas em que as duas tabelas publicadas erram em clubes diferentes: o ogol fecha com uma delas em "
        "cada clube; conferir com uma terceira fonte (jornais da época, fitbastats.com, statto.com).",
        "Parecer de 26/12/2026, item 2: o split da Premiership (desde 2000/01: depois da 33ª rodada, dois grupos "
        "de 6) é exceção declarada da trava de ordem (EXCECOES_ORDEM ('*', 6)). São os 35 casos de clubes do "
        "grupo de baixo com mais pontos que os de cima.",
    ],
    "ned-1": [
        "Identidade de clubes em fusões (GVAV x FC Groningen, SC Enschede x FC Twente, Rapid JC x Roda JC, Alkmaar '54 x AZ, "
        "BVV x FC Den Bosch): separados como clubes diferentes, contra o ogol, que junta alguns na ficha do sucessor.",
        "Decisão D-40 (04/12/2026; NED1-001): 1892/93 para o Koninklijke HFC e 1896/97 para o RAP, como o voetbalarchieven.nl; "
        "1888/89 e 1889/90 seguem sem campeão.",
    ],
    "gdr-1": [
        "Identidade dos clubes (coleta/comum-europa/clubes_gdr.py), sobretudo Chemie Leipzig, e o título de "
        "1952/53 (Dynamo Dresden, como a RSSSF); as 19 tabelas que diferem dos jogos.",
        "Decisões de 04/12/2026: mudança de cidade imposta pelo regime = o mesmo clube (D-29 a e c: Empor "
        "Lauter/Hansa Rostock, Vorwärts Leipzig/Berlim/Frankfurt); SG Planitz e Planitzer SC no FSV Zwickau "
        "(D-64 e); Waggonbau/Motor Dessau no Dessau 05, e o SG Friedrichstadt à parte do Dresdner SC (D-64 f); o "
        "SC Lokomotive Leipzig (1954-1963) no VfB Leipzig, e não no Chemie Leipzig, como a Wikipédia en (D-64 g; "
        "a alemã liga ao Chemie).",
        "D-228 (intervalo de datas): nenhum caso. Todas as linhas de data das páginas da RSSSF são de um dia só, "
        "e cada \"ROUND\" zera a data (GDR1-001), sem herdar a da rodada anterior.",
        "Nomes de época (D-03, item 6 do parecer de 26/12/2026): o nome da tabela da Wikipédia em cada temporada "
        "vira \"epoca:\" pela regra comum (epocas.py), sem contar a sigla da RDA (BSG, SC, ZSG, ASK...). São 52 "
        "faixas em 24 clubes (SC Aufbau Magdeburg, ZSG Horch Zwickau, FC Karl-Marx-Stadt...); \"Berliner FC "
        "Dynamo\" fica de fora (é o BFC por extenso).",
        "Parecer de 26/12/2026: o W.O. que só a nota da RSSSF diz (1990/91 Chemie Leipzig 0:2 Carl Zeiss Jena, "
        "\"awarded; abandoned due riots at 83' (0:1)\") fica awd, com \"em campo 0-1\". Rebaixados (D-18): o "
        "Franz Mehring Marga de 1949/50 (6º) não caiu, porque passou a se chamar Aktivist Brieske-Ost em 1950 "
        "(Wikipédia de). O cadastro ainda tem os dois nomes à parte.",
    ],
    "gre-1": [
        "1959/60 a 1992/93: onde a matriz da RSSSF e a da Wikipédia discordam, ficou o placar que fecha com as "
        "duas tabelas publicadas (a maioria é da Wikipédia; trocas jogo a jogo e em pares, anotadas no relatório "
        "e na observação do jogo).",
        "Era antiga: o mesmo critério na fase nacional (1930/31, 1931/32, 1953/54, 1956/57, 1957/58, 1958/59 com "
        "trocas).",
        "Identidade: Chalkidona em 2004/05 (o ogol põe no Atromitos, que absorveu o clube em 2005); Rodos x AE "
        "Rodos e AO Kerkyra x PAE Kerkyra separados como na Wikipédia; Megas Alexandros (1959/60) como Pierikos.",
        "Desempates de posição que só estão nas notas da Wikipédia (1959/60 a 1966/67, 1973/74, 1982/83, "
        "1983/84), sem data.",
        "Decisão D-32 b (04/12/2026; GRE1-001): de 2007/08 a 2016/17, do 2º ao 5º pela tabela do play-off "
        "europeu, com os números da fase regular. 1932/33: AEK 1-2 Aris e Aris x AEK não disputado (as "
        "Wikipédias e as listas de campeões contra a RSSSF; GRE1-002). 2019/20: a punição de Xanthi e Panionios "
        "contada uma vez (GRE1-004).",
        "D-228 e D-245 (26/12/2026): os 335 jogos de 1998/99 e 1999/00 que a RSSSF põe sob um intervalo de datas "
        "('Round 3 [Oct 2-4]') ficam com o dia exato do football-data (igual ao do engsoccerdata), com a nota do "
        "módulo comum: 'data entre X e Y (a página dá só o intervalo; dia do football-data e do engsoccerdata)'. "
        "Em 58 deles esse dia troca o do ogol, que põe a rodada num dia só, e a nota guarda o dia do ogol. 4 "
        "caem fora do intervalo (adiados ou antecipados): o dia fica, com 'fora dele (fica: jogo adiado ou "
        "antecipado)'. Nenhum ficou sem data.",
        "Parecer de 26/12/2026, item 5 (datas por duas fontes): onde a RSSSF dá a data própria do jogo e o "
        "football-data dá o mesmo dia, contra o ogol, fica o dia das duas, com 'data do football-data e da "
        "RSSSF; o ogol dá ... (a data da rodada)'. Fica o ogol quando a ESPN dá o dia dele. São 78 jogos: 58 de "
        "1999/00 (10 deles o ogol punha em dez/2000), 3 de 2006/07, 6 de 2007/08, 7 de 2008/09, 2 de 2014/15 e 2 "
        "de 2023/24. O id do jogo segue a data de antes. Item 2: o play-off europeu (2007/08 a 2016/17) é "
        "exceção declarada da trava de ordem. Item 1: Iraklis 1979/80 (suborno) e 2010/11 (posto em último), "
        "Kavala e Olympiacos Volos 2010/11 (Koriopolis), rebaixados fora de campo com o motivo na observação.",
    ],
    "cze-1": [
        "Identidade: o Dukla Praha histórico (1993/94) separado do 1. FK Příbram (o ogol usa o mesmo código) e "
        "do FK Dukla Praha de hoje; Bohemians 1905 x Bohemians de Střížkov (2008/09 e 2009/10).",
        "Classificação com grupos (2018/19, 2019/20, desde 2021/22): do 7º ao 10º pela fase regular (o play-off "
        "europeu não muda a posição).",
        "D-228 e D-245: o leitor rsssf_cze.jogos(dois_dias=True) lê todo intervalo de datas, também na linha da "
        "rodada e quando atravessa o mês. Os 428 jogos sob intervalo (1996/97 a 2000/01) ficam com o dia do ogol "
        "e a nota \"data entre ... (a página dá só o intervalo; dia do ogol)\" (D-245, 26/12/2026, módulo comum "
        "intervalos.py). Antes, pela D-228 e pela PE-58, ficavam sem data. O id dos jogos não muda.",
        "Rebaixados (D-18, parecer de 26/12/2026): quem saiu por desistência fora da zona de queda não caiu "
        "(NAO_REBAIXADOS, com \"não caiu: ...\" na observação): 1995/96 Union Cheb (\"Resigned\", RSSSF tsje96) "
        "e 2004/05 Drnovice (desistiu para a 2ª divisão por motivo financeiro, tsje05). A Karviná de 2025/26 "
        "fica rebaixada (FORA_DE_CAMPO), com a observação: a FAČR a rebaixou administrativamente em 15/06/2026 "
        "por manipulação de resultados.",
    ],
    "tch-1": [
        "Identidade pelos links da Wikipédia através das trocas de nome da era comunista; o Dukla Praha "
        "histórico é o mesmo do `cze-1` em 1993/94, mas a RSSSF diz que ele é hoje o Marila Příbram (no `cze-1`, "
        "Příbram ficou à parte, pela Wikipédia).",
        "Classificação de 1945/46: a final (Sparta x Slavia) e depois a posição nos grupos; títulos do "
        "Protetorado contados (Sparta 21, Slavia 13 no total).",
        "Rebaixados (D-18, parecer de 26/12/2026): não caíram, com \"não caiu: ...\" (NAO_REBAIXADOS), 1925 DFC "
        "Praga (desistiu, RSSSF tsjslhist), 1937/38 Slovan Bratislava (a liga de 1938/39 é a do Protetorado, sem "
        "os eslovacos) e 1946/47 Kladno, Zlín e Zbrojovka Brno (expulsos, RSSSF). 1952 segue com 7 rebaixados "
        "fora de um bloco de queda: a liga de 1953 foi reorganizada e as fontes baixadas não dão o motivo.",
        "Nomes de época (D-03, item 6 do parecer de 26/12/2026): o nome da tabela da Wikipédia em cada temporada "
        "vira \"epoca:<nome>:<faixa>\" pela regra comum (epocas.py). São 86 faixas em 34 clubes (Železničáři "
        "Prague, ATK Prague, Spartak Prague Sokolovo, Baťa Zlín...). \"Prague\" e \"Praha\" contam como a cidade "
        "de hoje, então \"Sparta Prague\" não é nome de época.",
    ],
    "pol-1": [
        "Identidade pelos links da Wikipédia: o PKS Szczecin de 1946-47 como o Pogoń Szczecin, o Motor Białystok "
        "(1947) como o Jagiellonia, o Grochów (1947) como o Gwardia Varsóvia, o RKU Sosnowiec como o Zagłębie; o "
        "Olimpia/Lechia Gdańsk de 1995/96 à parte do Lechia (o ogol junta) e o Sokół Tychy como o GKS Tychy; o "
        "22 pp Siedlce e o Strzelec Siedlce como um clube só (a RSSSF diz que mudou de nome).",
        "1922: a RSSSF trocou as matrizes dos dois grupos; os jogos vêm da matriz certa, e os números fecham com "
        "a Wikipédia polonesa. 1951: campeão o Ruch (6º na liga, pela Copa); 1992/93: os dois jogos anulados "
        "ficam fora.",
        "Placares do ogol trocados pela matriz da Wikipédia só quando ela fecha melhor com as tabelas, ou "
        "empatada com o football-data ou a RSSSF a favor (2004/05, 2006/07, 2007/08, 2022/23, 2025/26); o ogol "
        "rotula o Zagłębie Sosnowiec de 1985/86 como Zagłębie Wałbrzych (os 30 placares são os do Sosnowiec).",
        "Os autores dos gols do 90minut (22.802 gols em 8.174 jogos de 1988/89, 1989/90 e 1994/95 a 2025/26) "
        "foram conferidos com o transfermarkt numa amostra de 47 jogos: os 133 gols têm o mesmo lado e o mesmo "
        "tipo, o minuto é igual ou difere em 1, e o sobrenome bate em 132 (o outro é a transliteração polonesa "
        "de um nome búlgaro).",
        "O 90minut distingue jogadores com o mesmo nome por I e II (Tomasz Sokołowski I e Tomasz Sokołowski II, "
        "os dois do Legia), e o pacote mantém essa marca para não juntar dois jogadores.",
        "Os artilheiros da RSSSF batem com a contagem dos autores do 90minut em 35 de 38 temporadas; nas outras "
        "três (2000/01 Frankowski, 18 contra 19; 2013/14 Robak, 22 contra 21; 2022/23 Gual, 16 contra 15) fica o "
        "número da RSSSF, à espera de uma terceira fonte.",
        "Em três jogos o 90minut dá o mando ao contrário do ogol (2003/04 Widzew x Polonia, 2008/09 Górnik "
        "Zabrze x Piast, 2011/12 Polonia x Lechia): os autores vêm do 90minut, cada gol com o seu clube, e o "
        "mando fica o do ogol até aparecer uma terceira fonte.",
        "Pela PE-57, em 9 jogos desde 2012/13 a hora passou a ser a do football-data e do ogol, que concordam "
        "contra a do 90minut (o 90minut costuma dar a hora real do início, com o atraso). Nos 2 jogos em que as "
        "três fontes dão três horas diferentes (GKS Bełchatów x Jagiellonia Białystok, 30/05/2013: 90minut "
        "18:50, football-data 18:45, ogol 18:00; Korona Kielce x Warta Poznań, 06/10/2023: 90minut 18:50, "
        "football-data 18:00, ogol 18:45), fica a do football-data, pela PE-57 ao pé da letra: não há duas que "
        "concordem e a ESPN não tem a liga polonesa (PE-64, decisão do Guilherme de 26/12/2026).",
        "D-228 (25/12/2026): conferida, sem caso. As datas vêm do 90minut (19.282 jogos, todos com dia simples), "
        "do ogol e de dias simples da RSSSF e das fichas. Nas páginas de temporada da RSSSF, os intervalos são "
        "da 2ª e da 3ª divisões.",
        "Parecer de 26/12/2026. Item 2, 1988/89: do 7º ao 9º vale a tabela do 90minut.pl (liga585), que fecha "
        "com os jogos (ogol e 90minut). Ficam Widzew 7º, Jagiellonia 8º e Śląsk 9º, com 28 pontos (a Wikipédia "
        "en dá 7-15-8, 29 pontos, e o põe em 7º). Item 3/D-74, 2001/02: os grupos finais levam o bônus da 1ª "
        "fase (a metade dos pontos, arredondada), pelas tabelas do 90minut.pl e da RSSSF (ex.: Legia 42, Odra "
        "27). Item 2: 2005/06, o Lech posto em último (sem licença; 90minut.pl), exceção declarada da trava. "
        "Item 1, observações: ŁKS 2008/09 (posto em último sem licença), Cracovia 2008/09, Polonia 2012/13 "
        "(rebaixado fora de campo sem licença, 6º) e Ruch 2012/13 (readmitido).",
    ],
    "nor-1": [
        "Identidade: clube e departamento de futebol com artigos separados na Wikipédia como um clube só "
        "(Vålerengens IF e Vålerenga Fotball, como a RSSSF; Mjøndalen, Sogndal, Ranheim, Strømsgodset, "
        "Kongsvinger, Lyn); refundados à parte (Sarpsborg FK x Sarpsborg 08, Kristiansund FK x BK, Sandefjord BK "
        "x Sandefjord Fotball, que o ogol junta num código).",
        "Norgesserien: classificação pelo mata-mata e depois pela posição no grupo, com os números da tabela do "
        "grupo; jogos extras do mata-mata sem o mando (a Wikipédia não diz).",
        "1987: o vencedor dos pênaltis de Molde x Lillestrøm (0-0) saiu da contagem da tabela da Wikipédia (o "
        "placar dos pênaltis não está nas fontes).",
        "D-228 (25/12/2026): conferida, sem caso. Todas as datas vêm do ogol; a RSSSF é lida só para placar e "
        "autores, e na seção da liga não há intervalo (os de noo00, noo02 e noo03 são da Copa).",
    ],
    "den-1": [
        "Identidade: KB, B 1903 e FC København separados (como a RSSSF); pelos links, Farum = Nordsjælland; o "
        "clube de base fica separado da 'overbygning' que o sucedeu (D-64 c): B 1901 e Nykøbing FC, Horsens fS e "
        "AC Horsens, Haderslev FK e SønderjyskE, Helsingør IF e FC Helsingør; em 1976 a matriz da Wikipédia liga "
        "o Randers Freja ao Randers FC (fica o Freja, pela tabela); o BK Viktoria de 1928/29 sem cidade "
        "confirmada.",
        "Antes de 1945: ordem pela final e pelo mata-mata, depois pela tabela; números da tabela mais os do "
        "mata-mata.",
        "Superliga com grupos (1991/92-1994/95 e desde 2016/17): fase regular pelo primeiro encontro de cada par "
        "(o ogol não numera as rodadas); 2016/17 completado pelo football-data nos grupos de classificação; do "
        "7º ao 14º de 2016/17 a 2019/20 pela fase regular.",
        "D-228 e D-245: 120 jogos de 1997/98 estão sob intervalo de datas na RSSSF. 116 ficam com o dia de uma "
        "fonte independente dentro do intervalo, com \"data entre ... (a página dá só o intervalo; dia do "
        "ogol)\" (D-245, 26/12/2026; entram os 60 que a PE-58 deixava sem data). 4 adiados ficam com o dia do "
        "ogol, fora do intervalo, com aviso. O id dos jogos não muda.",
    ],
    "cyp-1": [
        "Pontos 3-2-1 de 1960/61 a 1969/70, como a RSSSF anota (a Wikipédia calcula com 2-1-0).",
        "Identidade: AEK Larnaca separado do EPA e do Pezoporikos; AEP Paphos separado do Evagoras e do APOP "
        "Paphos; APOEL, AEL Limassol, EPA Larnaca e Olympiakos Nicosia com o mesmo nome do gre-1.",
        "2008/09: APOEL x Omonia suspenso, como derrota para os dois (a tabela da Wikipédia); 2007/08 e 2008/09: "
        "grupos intermediário e de rebaixamento pela matriz da Wikipédia (o ogol não tem).",
        "1999/00, AEL x Apollon: as rodadas da RSSSF dão AEL 3-1 Apollon (R5) e Apollon 2-1 AEL (R17). A matriz "
        "da própria RSSSF e a da Wikipédia dão AEL 1-2 Apollon e Apollon 1-3 AEL, ou seja, o mando invertido nos "
        "dois jogos. Fica a matriz, com aviso na observação. As tabelas não decidem.",
    ],
    "aut-1": [
        "Identidade pelos links da Wikipédia, com duas exceções: o artigo do Admira Wacker cobre também o SC "
        "Wacker Wien (até a fusão de 1971) e o VfB Mödling (até a de 1997), que jogaram contra o Admira, e aí "
        "vale o nome visível; e o link \"SV Austria Salzburg\" (o clube refundado em 2005) nas temporadas "
        "antigas é o Austria Salzburg de antes de 2005, que fica com o Red Bull Salzburg. Rapid Viena, First "
        "Vienna e Admira Wacker com o mesmo nome do ger-1.",
        "Decisão D-29 h (04/12/2026): Wacker Innsbruck, Swarovski Tirol e Tirol Innsbruck num clube; o de 2002 à "
        "parte. 1. Wiener Neustädter SC (1908) e SC Wiener Neustadt (2008) separados (AUT1-003).",
        "Clubes que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt, Linz, Nicholson/FC "
        "Wien, Reichsbahn/Ostbahn): o importador escolhe o membro que está nas tabelas da temporada (FAMILIAS).",
        "W.O. de mesa com o placar de campo nas tabelas (1911/12 a 1915/16, 1938/39 a 1942/43): fica o 3-0, e o "
        "cálculo das tabelas usa os gols de campo (MESA e a regra do 3-0 do ogol). Os demais W.O. pelas notas "
        "\"awd\" da RSSSF, com a nota na observação. O 3-0 do ogol que fecha com as tabelas e difere da matriz "
        "da Wikipédia é placar de campo (a matriz troca o mando nesses jogos).",
        "1935/36: Austria x Libertas não disputado, derrota por 0-0 para os dois; 1941/42: os jogos do Sturm, "
        "que desistiu, anulados; 1980/81: a tabela da Wikipédia dá 49 gols sofridos ao Sport-Club (são 69; a "
        "soma não fecha).",
        "Rebaixados (D-18, parecer de 26/12/2026): fusão, troca de nome, desistência e falência fora da zona de "
        "queda não são queda (NAO_REBAIXADOS, com \"não caiu: ...\"). Os casos: 1931/32 Nicholson (passou a FC "
        "Wien em 1933, RSSSF), 1943/44 Markersdorf (desistiu), 1965/66 Schwechat (fusão com o Austria), 1970/71 "
        "WSG Wattens (Spielgemeinschaft com o Wacker Innsbruck, Wikipédia de), 1996/97 FC Linz (fusão com o "
        "LASK) e 2019/20 Mattersburg (falência). Quem ficou com a vaga na zona de queda leva \"rebaixado em "
        "campo, readmitido\" (D-18 d; READMITIDOS): 1943/44 Wiener Sport-Club, 1965/66 1. Wiener Neustädter SC e "
        "2019/20 WSG Tirol.",
    ],
    "sui-1": [
        "Identidade pelos links da Wikipédia: Cantonal Neuchâtel = Neuchâtel Xamax, Montriond = Lausanne-Sport, "
        "FC Genf = Urania Genève, SC Zug = Zug 94; Montreux Narcisse (até 1916/17) separado do Montreux-Sports "
        "(desde 1917/18), como os links (a RSSSF trata como o mesmo clube); American Wanderers = Anglo-American; "
        "Chiasso com o mesmo nome do ita-1.",
        "Jogos extras pelo título e contra o rebaixamento que o ogol não tem (1941/42, 1956/57, 1957/58, "
        "1966/67, 1970/71) pela RSSSF e pela Wikipédia; 1967/68: triangular do título.",
        "2011/12: o Xamax, excluído depois de 18 rodadas, fica sem números na classificação, mas os jogos dele "
        "contam para os adversários (como a tabela da Wikipédia).",
        "W.O. da RSSSF (\"awd 3-0\") com a direção que fecha com a tabela do grupo quando a nota é ambígua "
        "(1905/06).",
        "D-247 (26/12/2026): até 1932/33, os eliminados nos grupos regionais (de tamanhos e números de jogos "
        "diferentes) ficam pelos pontos por jogo da tabela publicada do grupo, depois o saldo por jogo e os gols "
        "pró por jogo. Dentro de cada grupo vale a ordem da tabela publicada. Antes valia a posição no grupo "
        "primeiro (todos os 2ºs, depois os 3ºs...). Mudam 293 posições em 33 temporadas, do 3º lugar para baixo; "
        "campeão, vice e rebaixados não mudam.",
        "Trava \"pontos fora de ordem\" (parecer de 26/12/2026): o EXCECOES_ORDEM do importar.py declara os "
        "casos legítimos. São eles o grupo final de 8 temporadas de 1909/10 a 1929/30 (a ordem é a do grupo "
        "final e os pontos somam os do grupo regional, D-02); 6 pares de 1918/19, 1921/22 e 1925/26 em que a "
        "tabela publicada do grupo (Wikipédia) dá a ordem e os jogos da RSSSF, base dos números, somam outros "
        "pontos; e o split da Super League depois do 6º em 2024/25 (o pacote não separa as fases). O "
        "testar_carga passa com --estrito.",
    ],
    "hun-1": [
        "Identidade pelos links da Wikipédia, com três exceções: o artigo do Dunaújváros PASE (1998) usado para "
        "o clube de 1952 (Dunaferr) em 1969, 1977/78 e de 1998/99 a 2002/03; o \"MOGÜRT\" de 1947/48 ligado à "
        "fábrica Ikarus na matriz (fica o FőTAXI da tabela); \"FC Nagykanizsa\" e \"Nagykanizsai Olajbányász\" "
        "num cadastro (o mesmo time em 1994/95). Clubes das regiões anexadas (1938-1944) com o país de hoje; o "
        "Kassai AC é o VSS Košice do tch-1.",
        "Zugló (D-71): VII. Kerületi SC (1920/21-1921/22) e Zuglói AC em dois cadastros; o Zuglói MADISZ de 1945 "
        "e 1945/46 é o Zuglói SE. O SZEOL é o Szegedi EAC. 1999/00 (D-70): os 17 jogos do Gázszer com ele; a "
        "classificação com a linha oficial do Pécsi MFC; os jogos do Szeged LC, que desistiu, anulados (n/p).",
        "W.O. (\"+:-\" na matriz da Wikipédia): 3-0 para o vencedor, sem gols nas tabelas. Placar invertido na "
        "matriz só quando os dois clubes passam a fechar com as duas tabelas. Clubes com os jogos trocados na "
        "matriz (1910/11, 1916/17, 2001/02) e mando invertido no ogol (8 jogos pela matriz; 2023/24 pelo "
        "transfermarkt e pela RSSSF): corrigidos, com a observação no jogo.",
        "2000/01 e 2001/02: base na matriz da Wikipédia (o ogol não separa as fases), com as datas do ogol pelo "
        "par e o placar; 1945/46 e 1970: fases pelas tabelas da Wikipédia (grupos, grupo do título e de "
        "rebaixamento, confrontos de colocação de 1970). Classificação de 1945/46 e 2000/01: a tabela publicada "
        "da última fase (D-74); de 2001/02 a 2003/04, os grupos do título e de rebaixamento (este só com clubes "
        "da NB I) somando os pontos da fase regular.",
        "Rebaixados: quem não está na seguinte, depois de buscar o motivo. Fusão, extinção, desistência, vaga "
        "vendida, expulsão ou falta de licença viram \"não caiu\" com o motivo: 19 casos, pelas notas do "
        "magyarfutball, da RSSSF e da Wikipédia. Os 5 de expulsão e licença vêm do parecer de 26/12/2026: "
        "2005/06 Ferencváros (\"Expelled\") e 2014/15 Győri ETO, Kecskemét, Pécsi MFC e Nyíregyháza (\"Denied "
        "Licence\"). Quem ficou com a vaga na zona de queda leva \"rebaixado em campo, readmitido\" (2005/06 "
        "Vasas, D-18 d). Punições que a Wikipédia não tem entram só com a RSSSF e o magyarfutball (1983/84, "
        "1994/95, 1998/99, 1999/00; 1971/72 sem o desconto do Ferencváros).",
        "Nomes de época (D-03, item 6 do parecer de 26/12/2026): o nome da tabela da Wikipédia em cada temporada "
        "vira \"epoca:<nome>:<faixa>\" no nomes_fonte pela regra comum (epocas.py). São 109 faixas em 44 clubes "
        "(BSZKRT, Kispest AC, Vörös Lobogó, Bp. Dózsa...). Ficam de fora (EPOCAS_IGNORAR) a sigla por extenso "
        "(\"Budapesti AK\" do BAK, \"FTC\", \"ZTE\") e o nome de hoje mais longo que o de exibição (\"Debreceni "
        "VSC\", \"Diósgyőri VTK\").",
    ],
    "swe-1": [
        "A copa Svenska Mästerskapet (1896 a 1925) pela Wikipédia em sueco (modelos {{Resultat}}): o vencedor do "
        "W.O. é quem joga a fase seguinte (a marca \"w.o.\" da página às vezes fica no clube que desistiu); na "
        "final, o campeão da RSSSF; W.O. dos dois lados = não disputado. Classificação como no ger-1 antes da "
        "Bundesliga: campeão, vice, depois a fase alcançada e a campanha.",
        "Allsvenskan de 1924/25 a 1929/30: edições não oficiais (oficial = não), com o vencedor e o vice. "
        "Play-off do título (1982 a 1990): o campeão e o vice em 1º e 2º, depois a ordem da liga; os jogos do "
        "play-off ficam fora dos números. 1991 e 1992: a Mästerskapsserien com a metade dos pontos da 1ª fase.",
        "Identidade pelos links das duas Wikipédias (os mesmos artigos); \"Örgryte IS 2\" é o segundo time do "
        "Örgryte nas finais de 1897 e 1901. 1933/34: o Malmö FF, excluído depois de 13 rodadas, sem números.",
        "PE-52: o IK Sleipner 1-3 IFK Stockholm da 1ª eliminatória de 1915 sai (a ficha copia a do jogo de "
        "06/09/1914); PE-54: o Örgryte IS 0-1 AIK de 1998 fica sem data (ogol 05/04, transfermarkt 11/06, RSSSF "
        "12/06).",
        "D-228 e D-245 (intervalo de datas): nenhum jogo do pacote perde a data por um intervalo. A data da "
        "Allsvenskan é a do ogol (o dia exato); ela só é trocada pela do transfermarkt quando esta é igual ao "
        "dia da RSSSF ou à do football-data. Só 1998 tem rodadas de vários dias na página (zwed98, \"[Apr "
        "25-26]\"): são 146 jogos, todos com o dia do ogol dentro do intervalo. Os 109 que o importador casa "
        "levam \"data entre ... (a página dá só o intervalo; dia do ogol)\" (D-245, 26/12/2026). Os outros 37 "
        "aparecem na página com nomes que o cadastro não lê (\"Oster\", \"V Frolunda\"). Se o dia do ogol cair "
        "fora do intervalo, a observação do jogo diz. Na copa (1896 a 1925, Wikipédia em sueco), os 703 campos "
        "de data dão o dia exato, sem intervalo.",
        "W.O. pela nota da matriz da Wikipédia (parecer de 26/12/2026, item 4; WO_NOTA): 1930/31 IFK Göteborg x "
        "Sandvikens IF foi W.O. para o Sandvikens, contado 0-0 nas tabelas com os 2 pontos (em campo 4-1), e "
        "fica marcado awd.",
    ],
    "rou-1": [
        "1909/10 a 1920/21: só a tabela final da Wikipédia (sem jogos). 1921/22 a 1931/32: o mata-mata nacional "
        "pela RSSSF, com data, mando, estádio, árbitro e gols da ficha da Wikipédia quando ela tem o jogo; o "
        "vencedor do W.O. é quem joga a fase seguinte (na final, o campeão da RSSSF). Classificação como no "
        "ger-1 antes da Bundesliga.",
        "1932/33, 1933/34 e 1937/38: dois grupos (matriz da Wikipédia) e final de ida e volta (RSSSF, sem data); "
        "o campeão e o vice pela final, os outros pela posição no grupo. Desde 2015/16, play-off e play-out com "
        "a metade dos pontos da fase regular (em ajuste_pontos).",
        "Identidade 1 (16/12/2026): FCSB = CCA/Steaua; Universitatea Craiova (CS) e FC U Craiova 1948; Farul "
        "antigo e FCV Farul (Viitorul); o Dinamo Orașul Stalin e o Dinamo Cluj juntos (Dinamo Brașov); os "
        "Politehnica Timișoara de 2002 a 2011 juntos com o FC Politehnica; o ogol de 1997/98 dá o Universitatea "
        "Cluj como CFR Cluj; o de 1954 a 1956, o Dinamo Brașov com o código do FC Brașov e as edições com o ano "
        "seguinte.",
        "W.O. da matriz (3-0) que as tabelas contam sem os gols e derrota para os dois (1936/37, 1940/41) pelas "
        "notas da matriz e da RSSSF; 1989/90: a matriz troca o Petrolul e o Politehnica Timișoara (fica o ogol).",
        "D-228 e D-245 (25 e 26/12/2026): só a página de 1998/99 da RSSSF tem rodadas da liga com intervalo de "
        "datas (a 6ª, \"[Sep 12,13]\", e a 22ª, \"[Apr 2-4]\"; 18 jogos), todos com a data do ogol. Os 17 que "
        "caem dentro do intervalo levam \"data entre ... (a página dá só o intervalo; dia do ogol)\" "
        "(INTERVALOS_RSSSF). O Ceahlăul x Argeș (11/09/1998) cai fora e fica com a data do ogol, com a "
        "observação (FORA_DO_INTERVALO).",
        "Item 1 do parecer de 26/12/2026 (D-18). Não caíram, por licença negada (notas da Wikipédia): Sportul "
        "Studențesc 2005/06, Internațional 2009/10, Politehnica Timișoara e Gloria Bistrița 2010/11, Rapid "
        "2012/13 e FC Vaslui 2013/14. Também não caiu o CA Câmpulung Moldovenesc em 1953 (dissolvido). Ficaram, "
        "com \"rebaixado em campo, readmitido\" (READMITIDOS): Pandurii 2005/06 e 2009/10, Gaz Metan 2008/09, "
        "Sportul 2010/11 e Concordia 2012/13. O Argeș 2008/09, rebaixado por suborno de árbitros, continua "
        "rebaixado.",
    ],
    "svk-1": [
        "Base: o ogol desde 2002/03 e a matriz da Wikipédia antes (com a trava do isr-1); 1993/94 com 2 pontos "
        "por vitória.",
        "2006/07: o grupo do título leva só o confronto direto da 1ª fase (14 + 14 jogos). A classificação traz "
        "os números da tabela publicada do grupo (28 jogos, ajuste 0; D-74, ULTIMA_FASE, 26/12/2026), e os 4 "
        "eliminados, os da fase regular (22). Mando invertido no ogol corrigido pela matriz (2006/07, 2017/18); "
        "duas datas de 2016/17 pela RSSSF.",
        "Identidade 1 (22/12/2026): VSS Košice (o antigo) e FC Košice (de 2018) separados; 11 clubes são os "
        "mesmos do tch-1 (nomes iguais nos dois cadastros). Não caiu: o Senec em 2007/08 (fusão com o DAC).",
        "Parecer de 26/12/2026. Item 2: o Humenné 1999/00 com 3 pontos a menos (RSSSF: \"HFC Humenné 3 points "
        "deducted\"; a ordem da Wikipédia já o punha abaixo do Dubnica). Item 1 (D-18): não caíram o VSS Košice "
        "2014/15 e o Sereď e o Senica 2021/22, com a licença negada (RSSSF); o Podbrezová 2014/15 fica "
        "\"rebaixado em campo, readmitido\".",
    ],
    "yug-1": [
        "Base: a RSSSF jogo a jogo de 1923 a 1986/87, pelo leitor rsssf_yug.py: o formato de Terzić até 1979/80 "
        "(com os autores) e o de Bešir de 1980/81 a 1986/87. Ela é conferida com a matriz e com a tabela da "
        "Wikipédia da mesma fase (conferir_matriz, com a trava do isr-1): houve 105 placares diferentes, nenhuma "
        "troca, e a RSSSF fecha melhor em todos.",
        "De 1987/88 a 1991/92 a base é a matriz da Wikipédia, conferida com as tabelas do joeghist.html. A "
        "pontuação é 2-1-0; de 1988/89 a 1991/92, o empate vale 0 e o vencedor dos pênaltis ganha 1 ponto. "
        "Quando a matriz não traz o vencedor, ele sai da contagem PKwin e PKloss da tabela. Foram 4 vencedores "
        "invertidos na matriz, corrigidos pela tabela.",
        "Ordem com fases pela fase alcançada (D-02). Os números são os da última fase, e os eliminados antes "
        "ficam com os números da fase em que caíram (D-74 A). O 1952 tem duas fases (A/B e depois I/II/III).",
        "Datas: as do 1934/35 seguem o ano da fase ('Final Stage (1935)'). Os jogos de julho no fim da temporada "
        "ficam no ano do fim (1946/47, 1966/67, 1968/69, 1975/76).",
        "1985/86 fica com a tabela original. Em 1986/87 o título é do Partizan sem os -6, e a 2ª tabela da "
        "Wikipédia (a de antes da anulação) fica de fora.",
        "Anulados: em 1977/78, dois jogos do Borac foram anulados e repetidos (vale o novo). Em 1991/92, 8 jogos "
        "do Željezničar ficam como n/p (em itálico na matriz). Em 1939/40, o Slavija Osijek x Split foi "
        "abandonado e as tabelas não o contam (n/p).",
        "Identidade 1 pelos redirecionamentos de 22/12/2026: BSK e Metalac são o OFK Beograd; Pobeda (1946/47) é "
        "o Vardar; Građanski Niš é o Radnički Niš. O HAŠK fica como um clube só ('HAŠK', 'NK HAŠK' e 'HAŠK "
        "Mladost' nos links). O 'Prishtina' (FC Prishtina) fica separado do 'Priština' do srb-1. As seleções de "
        "1945 têm o país YUG.",
        "Não caíram: Naša Krila em 1950 (dissolvido); Dinamo, Hajduk, Osijek, Rijeka e Olimpija em 1990/91 "
        "(saíram para as ligas croata e eslovena); os bósnios e os macedônios em 1991/92. O Vardar em 1963/64 "
        "(terremoto de Skopje) e o Velež em 1989/90 (liga de 19) ficaram, apesar da marca de rebaixado.",
        "1936, 1/8 de final: Građanski Niš (Radnički Niš) 2-1 Građanski Skopje, pela chave da Wikipédia "
        "(agregado 2-5) e pelos autores da própria RSSSF (Tričković 2; Atanacković); a linha da RSSSF dá 1-2 "
        "(PLACAR_RSSSF, 25/12/2026). A troca muda a ordem do 5º ao 12º lugar da classificação de 1936 (campeão e "
        "vice iguais). Ver também o 1925 Jugoslavija x Hajduk: um jogo ou dois.",
        "Parecer de 26/12/2026. Não caiu o Sparta Zemun em 1938/39: fundiu-se com o ZAŠK no SK Zemun (RSSSF, "
        "joeg39.html). D-247: em 1934/35, os eliminados nos grupos (de 4 e de 5 clubes) pelos pontos por jogo. "
        "Nomes de época pela função comum (epocas.py): 23 entradas em 15 clubes, sem as traduções em inglês das "
        "seleções de 1945.",
    ],
    "rus-1": [
        "Base: o ogol (\"liga-russa\") em todas as edições, conferido com a matriz da Wikipédia (trava do isr-1) "
        "e com as rodadas da RSSSF como voto. O leitor `rodadas_rsssf` lê a página UTF-16, para no detalhe dos "
        "jogos e nas divisões de baixo e aceita os diacríticos desde 2024/25. Em 1992 a base é a matriz, com as "
        "datas do ogol e as rodadas da RSSSF (`casar_rsssf`). Pontos: 2 por vitória até 1994 e 3 desde 1995.",
        "Formatos: em 1992, dois grupos e depois os grupos finais, que levam só os jogos com os do mesmo grupo "
        "(`LEVA_SO_DO_GRUPO`). Em 2011/12, os grupos finais ficam nas rodadas 31 a 44, pela rodada da RSSSF "
        "(`RODADA_RSSSF`). Os desempates pelo título de 1996 e 2002 ficam na fase \"Desempate da final\". Os 17 "
        "resultados dados fora de campo ficam com o placar técnico e o de campo na observação (`awd_rsssf`).",
        "Correções do ogol: 6 jogos com o mando trocado (2009, 2010, 2011/12, 2014/15 e 2018/19, em "
        "`CORRIGE_MANDO`), o \"WO\" de 2005, que foi jogado (3-1), as datas até 2006 pelo transfermarkt e pela "
        "RSSSF quando os dois concordam (501 jogos, `decidir_datas`) mais 11 de 1992 só pela RSSSF (remarcados), "
        "e 9 desde 2007, pela RSSSF com a ESPN. A hora fica a de Moscou: a da ESPN (UTC) ou a do ogol, que vem "
        "no horário de Brasília, convertida pelo fuso.py; a meia-noite que o ogol põe quando não tem a hora "
        "(19:00 a 22:00 de Brasília) fica sem hora. Não caíram: FC Moscow em 2009, Saturn em 2010, Amkar em "
        "2017/18 e Khimki em 2024/25; o Anzhi de 2017/18 perdeu o play-off e ficou com a vaga do Amkar "
        "(\"rebaixado em campo, readmitido\", `READMITIDOS`, D-18 d).",
        "Revisão de 26/12/2026 (1ª revisão, docs/revisao/rus-1.md, 11 achados). Ordem oficial: a dupla de fontes "
        "que concorda entre a Wikipédia en, a RSSSF e a Wikipédia ru (`ordem.ordem_oficial`; 1993 CSKA 9º, 2001 "
        "Alania 11º e 2006 Spartak Nalchik 9º, pela RSSSF e pela ru); a trava \"pontos fora de ordem\" passa com "
        "--estrito, sem exceções declaradas. 1992: os números das tabelas publicadas dos grupos finais (14 e 22 "
        "jogos, `ULTIMA_FASE`, D-74), sem o \"ajuste\" de -2 a -20. O ano da data da RSSSF nas temporadas de ano "
        "civil é o da temporada (Spartak x Krylia Sovetov de 1999 em 07/04/1999). Artilheiros: o leitor comum "
        "`artilheiros_rsssf` (entra 2004, Kerzhakov, 18), só com a 2ª fonte, a tabela da Wikipédia en (D-75; os "
        "37 conferem). Identidade: o Torpedo-ZIL e o Torpedo-Metallurg (2001 a 2003) no FC Moscow, com os nomes "
        "de época (D-237), e o Rotor de 2020/21 com chave própria, \"Rotor Volgograd (2016)\" (D-231, pela "
        "D-230). Conferidos sem mudança: os W.O. (17, todos com \"awd\") e os nomes de época (`EPOCAS` igual ao "
        "`epocas.epocas()` comum). As regras de intervalo de datas (D-228, D-245, D-246) não se aplicam: a data "
        "vem sempre do ogol, que dá o dia.",
    ],
    "isl-1": [
        "Base: o ogol em 1955, 1956 e desde 1970, conferido com a matriz da Wikipédia (trava do isr-1) e com as "
        "rodadas da RSSSF (voto, datas e autores dos gols); de 1957 a 1969, a matriz, com a rodada, a data e o "
        "3º placar das rodadas da RSSSF (casar_rsssf, com a troca conjunta, o jogo na outra casa do par e "
        "virar_turno_unico até 1958); até 1954, a matriz sem datas. 2 pontos até 1983, 3 desde 1984; as tabelas "
        "da RSSSF pela ijshist até 1998 e pelas páginas de temporada depois (leitor coleta/isl-1/rsssf_isl.py, "
        "com os formatos de 1996 e 1997).",
        "Especiais: 1913 e 1914 só com o campeão (o Fram, único inscrito: SEM_JOGOS); 1929 em eliminatória de "
        "duas derrotas (eliminatoria_1929); 1953 em dois grupos, só com as tabelas, e a final (grupos_1953); "
        "2020 interrompido, com a ordem pela média de pontos (critério \"ppj\") e com o rebaixamento "
        "(INTERROMPIDA_COM_QUEDA); desde 2022, o grupo do título e o de rebaixamento, com os pontos da fase "
        "regular. 21 desempates depois da tabela (desempates; 1912 com o 3-1 da RSSSF e a nota do 3-2 da "
        "Wikipédia; o \"Finale\" de 1916 entra). Até 1954 ninguém caiu: não havia 2ª divisão (SEM_2A).",
        "ogol corrigido: o KA x Vestri da 14ª rodada de 2024 (cópia da 3ª; pela RSSSF, Vestri 0-2 KA) e 6 datas "
        "de jogos adiados pela RSSSF (1971, 1976, três em 1984 e 1988: resolver_mesmo_dia). Ordem oficial pela "
        "RSSSF em 1968 (Valur em 3º) e 1988 (Keflavík em 7º). Identidade 1 (22/12/2026): 32 clubes, com os links "
        "ao clube poliesportivo e ao futebol masculino juntos; ÍB Akureyri, ÍBH e ÍBÍ à parte; o Leiftur no KF, "
        "com o nome da época; os links ao KA com o nome \"ÍBA\" (1965 a 1968 e 1970) são o ÍB Akureyri; em 1930, "
        "a linha do ÍBV com o link do KA (LINK_TEMPORADA).",
        "D-228 e D-245 (25 e 26/12/2026): os 59 jogos das rodadas de vários dias da RSSSF em 1997 (29) e 1998 "
        "(30) ('Round 9 [Jul 6,7]', 'Round 8 [Jul 1,2,3]') ficam com o dia do ogol, todos dentro do intervalo, "
        "com 'data entre ... (a página dá só o intervalo; dia do ogol)'. 1993: os 9 jogos em casa do Þór "
        "Akureyri com 19:00 no ogol (a meia-noite da Europa Central vista de Brasília; 22:00 na Islândia) ficam "
        "sem hora. É a hora desconhecida do ogol, os outros 81 jogos do ano não têm hora e não há outra fonte "
        "para conferir; a PE-55 não se aplica.",
    ],
    "irl-1": [
        "Base: o ogol desde 1996/97, com as edições pelo id (OGOL_ID: o rótulo é o ano do fim, e \"2003\" se "
        "repete para 2002/03 e 2003). Ele é conferido com a matriz da Wikipédia (trava do isr-1), com o "
        "football-data (2012 a 2026) e com as rodadas da RSSSF (voto). Antes de 1996/97, a matriz, conferida com "
        "ierhist.html e com as páginas das temporadas. Pontos: 2 por vitória, menos 1981/82 (pontos por mando, "
        "CASA_FORA: o ponto a mais de fora fica em ajuste_pontos) e 1982/83 (3). Desde 1993/94, 3 por vitória.",
        "1992/93 e 1993/94 lidos como uma liga só (SO_A_LIGA, 32 jogos; os dois grupos da RSSSF juntados numa "
        "tabela). Jogos extras pelo título (EXTRA_TITULO): 1961/62, 1970/71 e o triangular de 1992/93, com o "
        "Cork City em 1º por POSICAO_OFICIAL. 1940/41 com o título dado sem jogo. Matriz corrigida: 1950/51 é "
        "cópia da de 1949/50 (MATRIZ_COPIADA), e os jogos vêm da Kreuztabelle da Wikipédia em alemão (MATRIZ_DE, "
        "PE-23), que nas temporadas vizinhas é igual à matriz em inglês (1951/52 e 1952/53, os 90 placares). A "
        "mesma Kreuztabelle corrige 6 placares em 1944/45, 1945/46, 1948/49 e 1949/50 (CORRIGE_MATRIZ), com os "
        "quais essas temporadas fecham com as duas tabelas. 1992/93 tem os rótulos do grupo de cima trocados "
        "(PERMUTA_MATRIZ, provado pelas tabelas da RSSSF da 1ª e da 2ª fase). 1940/41 troca Brideville e "
        "Limerick (TROCA_MATRIZ). 1941/42 e 1961/62 têm o resultado de campo sem os gols e os pontos passados "
        "(PONTOS_PASSADOS). 1922/23 tem o empate dado pela liga.",
        "ogol corrigido pela RSSSF e pelas duas tabelas: Shamrock Rovers 3-1 Derry City em 1997/98, e Derry 0-0 "
        "Drogheda em 2006 (placar e as rodadas 7 e 29 trocadas). Não caíram: ninguém até 1983/84 (a liga era por "
        "eleição); Shelbourne em 2006 (rebaixado por dívidas), Cork City e Derry City em 2009 (expulsos) e "
        "Sporting Fingal em 2010 (desistiu). Identidade 1: Cork United (1940-48) e Cork Athletic separados, Cork "
        "City (1938) à parte. Dolphin, Olympia e St Patrick's Athletic levam \"(Dublin)\", porque o nome já "
        "existe em outro país do banco. Os jogos anulados do Dublin City (2006) e do Monaghan United (2012) "
        "estão como n/p (JOGOS_ANULADOS). 2006 vem das rodadas da RSSSF. 2012 vem do football-data, com a rodada "
        "do ogol em que o adversário folga. O Sligo 1-3 Monaghan da matriz da RSSSF é o jogo da copa e fica de "
        "fora (ANULADOS_FORA).",
        "D-228 e D-245 (25 e 26/12/2026): de 1996/97 a 1998/99, 196 jogos estão em rodadas de vários dias da "
        "RSSSF ('Round 13 [Nov 21-23]'). 187 foram casados um a um com o ogol (mesmo par e placar; a mesma "
        "rodada ou a data mais perto). 176 ficam com o dia do ogol e 'data entre ... (a página dá só o "
        "intervalo; dia do ogol)'. Os 11 em que o ogol dá um dia fora do intervalo (sempre o dia anterior, quase "
        "sempre a sexta, o dia que o ogol dá quando não tem a hora) ficam sem data e sem hora, com '...; o ogol "
        "dá DD/MM/AAAA, fora dele' (intervalos.decidir). A data no começo da nota do jogo ('[Jan 28; originally "
        "abandoned ...]') vale como a do jogo e anula o intervalo. A trava 'pontos fora de ordem' tem declarado "
        "o split depois do 6º em 1992/93 e 1993/94 (EXCECOES_ORDEM).",
    ],
    "arm-1": [
        "Base: o ogol desde 2007, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF "
        "(voto). De 1992 a 2006, a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF de 1996/97 a "
        "2006 (casar_rsssf). O rodadas_rsssf foi adaptado: lê \"A - B 1-0\" em 1996/97 e 1997, \"(annulled)\" no "
        "fim da linha e o índice no topo das páginas desde 2019/20. A página da competição no ogol não tem o "
        "seletor de edições, e o baixador usa a de uma edição. 2 pontos por vitória de 1992 a 1994.",
        "Formatos: em 1992, grupos e grupos finais com o confronto direto da 1ª fase (LEVA_SO_DO_GRUPO; "
        "classificação pelas tabelas finais, ULTIMA_FASE), e o título dividido (CO_CAMPEAO, coluna co_campeao = "
        "Pyunik, D-07). 1995 sem campeão (SEM_CAMPEAO). Em 2005, a tabela de partida do grupo do título fica "
        "fora (TABELAS_FORA) e o grupo de rebaixamento vem do \"OneLegResult\". O desempate de 2008 entra por "
        "EXTRAS_OGOL. 1994: um 14-1 da matriz vira 4-1 pela matriz da RSSSF.",
        "Correções do ogol: nos jogos adiados de 2007 e 2022/23, o ogol repete o resultado e o mando do outro "
        "jogo do par e troca as rodadas (4 jogos, CORRIGE_MANDO e CORRIGE_RODADA). Também foram corrigidos 2 "
        "placares de 2012/13, o W.O. de 2017/18 (0-2 em campo, 0-3 valendo), o W.O. de 2011 Shirak 3-0 Gandzasar "
        "(1-0 em campo; ARM1-005), o jogo adiado de 2011 Pyunik 2-2 Impuls em 14/10 (o ogol dá 1-0 em 18/09; "
        "ARM1-009), o mando de 2015/16 Gandzasar 0-0 Urartu (RSSSF e transfermarkt) e o Lori x Ararat de 2019/20 "
        "(cancelado, fica fora). Anulados (n/p, com o placar de campo da RSSSF): Karabakh Stepanakert em 1999, "
        "Kilikia em 2001, Gandzasar em 2020/21 e Sevan em 2021/22. Rebaixado só na zona (D-18, "
        "rebaixados.situacao_queda): a marca R da en, mais a linha da RSSSF onde a en não marca (ZONA_EXTRA). "
        "Não caíram (NAO_REBAIXADOS): Kilikia (1992), Lernagorts Kapan e Shengavit (1992), Impuls (1993), Van "
        "Yerevan e BKMA (1996/97), Kotayk (1997 e 2005), Pyunik (1998), FC Yerevan e Erebuni (1999), Araks "
        "Ararat (2000), Spartak Yerevan, Ararat Yerevan, Lernayin Artsakh e Zvartnots-AAL (2002), Lernagorts "
        "Kapan e Lernayin Artsakh (2005), Kilikia (2010), Impuls (2009) (2012/13), Ulisses e Mika (2015/16), FC "
        "Yerevan (2019/20), Lori (2017) (2020/21), Noravank (2021/22) e West Armenia (2024/25). Rebaixados em "
        "campo e readmitidos (READMITIDOS, com o motivo): Malatia (1992), Kilikia (1999), Lori (2001), Shirak "
        "(2004, 2010 e 2025/26), BKMA Yerevan (2019) (2023/24) e Gandzasar (2024/25). 1995: os rebaixados da "
        "RSSSF, com a nota da divergência (D-244).",
        "Identidade 1 (22/12/2026) com as decisões de 26/12: 49 clubes. Banants = Urartu, Tsement = Araks "
        "Ararat, Artsakh = Noah, Zvartnots Echmiadzin = BMA-Arai, Lori Vanadzor = Lori. D-235: o Pyunik junta o "
        "[I] e o [II] (o de 2001 assumiu a história, como a federação), com nota no Pyunik e no Kilikia. D-234 "
        "(refundação = outro clube): Kilikia (1992), Lori (2017), Impuls (2009), BKMA Yerevan (2019) e Araks "
        "Ararat (2002) à parte, por temporada (clubes_arm.por_temporada), com a nota 'o clube atual se diz o "
        "mesmo'. O Karabakh Stepanakert de 1999 é o Lernayin Artsakh. Lernayin Artsakh e Yerazank "
        "(Nagorno-Karabakh) têm país ARM, com a observação na coluna observacao do clubes.csv.",
        "Revisão de 26/12/2026 (1ª revisão, docs/revisao/arm-1.md). W.O. pela nota, com o leitor comum "
        "fora_de_campo.ler: os 26 'Match awarded.' da matriz e 7 notas das rodadas da RSSSF (2009, 2010, 2015/16 "
        "e os 'Technical result' de 2024/25) agora têm 'awd'. Datas por duas fontes (datas.data_por_fontes): o "
        "transfermarkt (data/coleta/arm-1/transfermarkt/calendario.csv, baixar.py tm; o saison_id de 2007 e 2008 "
        "é o ano anterior) e a data de um dia só da RSSSF contra o ogol mudam 16 datas, com a nota. As datas da "
        "RSSSF passam pelo intervalos.py (D-228, D-246). Os nomes de época saem pelo epocas.py (21 entradas). A "
        "ordem da en é conferida com a da RSSSF pelo ordem.ordem_oficial (só diverge em 2008, pelo desempate, e "
        "em 2020/21, onde a ru dá a ordem da en); a trava 'pontos fora de ordem' passa com --estrito. "
        "Artilheiros: Ara Hakobyan em 1998, 2000 e 2003 (CORRIGE_ARTILHEIRO, pela ru e pelo artigo en). A "
        "Wikipédia ru entra como 3ª fonte nos casos do parecer, pelas páginas baixadas pela revisão.",
    ],
    "lva-1": [
        "Base: o ogol desde 2005, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF "
        "como voto. De 1992 a 2004 e nos grupos finais de 2008 (o ogol só tem a 1ª fase), a base é a matriz, com "
        "a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf). De 2005 a 2007, a rodada vem da "
        "RSSSF, porque a do ogol vai só de 1 a 12. 1991 sai das matrizes da RSSSF (montar_1991). De 1922 a "
        "1939/40 saem as tabelas e, em 7 temporadas, os jogos do kazhe.lv (montar_antigas, jogos_kazhe, "
        "coleta/lva-1/kazhe.py). 2 pontos até 1994, 3 desde 1995.",
        "Correções com fonte. ogol: 2 placares de Tukums x Liepāja em 2022; 6 datas (2009 e a 12ª rodada de "
        "2013); 5 mandos (2009 e 2013); 2 placares do ogol mantidos contra a matriz em 2014 (PLACAR_OGOL_CERTO); "
        "o W.O. de 0-3 do Riga FC x RFS na última rodada de 2026; os W.O. do Dinaburg excluído em 2009. Matriz: "
        "o 3º turno do Skonto em 1997 estava em colunas trocadas (CORRIGE_PAR_MATRIZ); os links do Daugava e do "
        "Universitāte de 1997 foram corrigidos. Anulados (n/p, o clube no fim e sem números): Gulbene 2015, "
        "Babīte 2017, Ventspils 2021.",
        "Não caíram (D-18): VEF 1994 (fusão no DAG Liepāja), Interskonto 1994 (sem motivo nas fontes), "
        "Pārdaugava e Gemma 1994 (dissolvidos depois da temporada, 6º e 10º, fora da zona: Wikipédia 'Dissolved "
        "after the season'), Starts 1996 (6º, no grupo do título: não cumpriu as exigências da LFF, let97.html), "
        "Universitāte 1997, Lokomotīve 1997 (8º, fora da zona: desistiu da Virslīga de 1998, let97.html), "
        "LU/Daugava 1998, PFK/Daugava 2002, Gauja 2003, Daugava Daugavpils, FK Rīga e Vindava em 2008, Dinaburg "
        "2009 (excluído), Blāzma 2010, Metalurgs 2013, os dois Daugava de 2014 (excluídos), Skonto 2015, Jelgava "
        "2020, Noah 2021, Spartaks 2022 e Valmiera 2024 (rebaixado à força). Readmitidos (D-18 d, 26/12/2026): o "
        "FK Rēzekne (Blāzma) em 1997 e o FS Jelgava em 2024. Antes da guerra: V Kuze 1936. Identidade: o "
        "Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs; o Interskonto, o Skonto/Metāls e o Ķīmiķis "
        "ficam à parte (NOME_TEMPORADA); o ogol usa um só código para dois clubes em 5 casos (OGOL_TEMPORADA).",
        "Ajustes de 25/12/2026, antes da 1ª revisão. Os jogos do kazhe.lv entram só onde a matriz fecha, clube a "
        "clube, com a tabela publicada. Os autores dos gols das rodadas da RSSSF saem por "
        "coleta/lva-1/rsssf_autores.py, que o ltu-1 também usa; em 1997 o formato é entre parênteses. Também "
        "entram a D-228 e a data dos jogos do ogol com a hora desconhecida pela RSSSF (data_hora_desconhecida). "
        "Os pedaços de autores que iam para a observação como nota da RSSSF (76 jogos de 1999 a 2001) saíram. Os "
        "3 jogos com autores da RSSSF que não fecham ficam sem autores, com aviso no relatório.",
        "Nomes de época (D-03; parecer de 26/12/2026, item 6): o EPOCAS, antes vazio, sai da função comum "
        "(epocas_d03, com epocas.faixas), pelos nomes das tabelas da Wikipédia de cada temporada, sem a cidade "
        "do começo do nome de exibição. São 16 clubes, por exemplo Vairogs e FK Rēzekne (Blāzma), Auseklis e "
        "Vilan-D (Dinaburg), DAG-Liepāja e Baltika (Liepājas Metalurgs), Vidus, Amstrig e LU-Daugava (Torpedo "
        "Rīga) e Valmiera Glass ViA. 5 formas curtas ou siglas ficam em EPOCAS_IGNORAR (Daugavpils, Tukums, "
        "Rīgas FK, Rīgas FS, US).",
    ],
    "bih-1": [
        "Base: o ogol desde 2002/03, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF (voto e datas). De 1995/96 a 2001/02, a base é a matriz, com a rodada, a data e o 3º placar das "
        "rodadas da RSSSF (casar_rsssf: 8 placares trocados). 1994/95 vem dos quadros de resultados da Wikipédia "
        "(montar_1995). Em 1997/98 e 1999/00, a liga e depois o play-off do título com os croatas "
        "(montar_playoff): o campeão e o vice saem da final, e a classificação soma a liga e o play-off. 3 "
        "pontos por vitória em todas as temporadas.",
        "Correções no ogol. Clube trocado (OGOL_CLUBE_ERRADO): o \"Novi Travnik\" de 2003/04 a 2007/08 é o NK "
        "Travnik, e o \"Rudar Ugljevik\" de 2009/10 é o Rudar Prijedor. 3 datas de jogos marcados no dia de "
        "outra rodada (2003/04 e 2007/08). 2 placares, pela matriz e pela RSSSF: Žepče 4-0 Jedinstvo (2002/03) e "
        "Čelik 0-1 Modriča (2006/07). 9 datas de 2021/22 com o ano errado. 2019/20 foi interrompida (22 de 33 "
        "rodadas): o Sarajevo foi declarado campeão e o Čelik e o Zvijezda 09 caíram (QUEDA_NA_INTERROMPIDA).",
        "Identidade 1 (22/12/2026): o NK Zenica (ZSK) junto com o NK Đerzelez, o FK Olimpic com o FK Olimpik e o "
        "Alfa Modriča com o FK Modriča. Exceção: o Drina Zvornik (Živinice) dos anos 1990 fica separado do FK "
        "Drina Zvornik. 7 clubes sem artigo em inglês têm chave própria. 1994/95: os 7 clubes que não estão na "
        "liga de 1995/96 ficam como não rebaixados (D-18): foi um torneio de guerra, e nenhuma fonte dá queda em "
        "campo (decisão do Guilherme, 24/12/2026).",
        "Parecer de 26/12/2026. Item 1: não caíram o Mladost Doboj Kakanj e o Krupa em 2020/21 (licença negada, "
        "RSSSF bih2021.html); o Radnik, 11º, fica \"rebaixado em campo, readmitido\". Item 2: exceções da trava "
        "\"pontos fora de ordem\" em EXCECOES_ORDEM (o grupo final de 1994/95 e os play-offs do título de "
        "1997/98 e 1999/00). D-247: os 14 eliminados na 1ª fase de 1994/95 (grupos de 6 e de 4) pelos pontos por "
        "jogo. Nomes de época pela função comum (epocas.py).",
    ],
    "kvx-1": [
        "Base: o ogol desde 2016/17, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF (rsssf_no_ogol: os W.O. e o jogo que o ogol não tem). De 2007/08 a 2015/16, a matriz, com a "
        "rodada, a data e o 3º placar da RSSSF (casar_rsssf, agora em duas passadas e com o mando invertido da "
        "RSSSF). De 2001/02 a 2006/07, as rodadas da RSSSF (liga_rsssf, com o leitor próprio rsssf_kvx.py); "
        "antes, montar_antigas. 3 pontos por vitória em todas as temporadas.",
        "Correções: no ogol de 2017/18, o Gjilani 4-0 Vllaznia da 25ª rodada (CORRIGE_OGOL) e o Vllaznia 1-4 "
        "Besa que o ogol põe no Vëllaznimi (CLUBE_OGOL_JOGO). W.O. pela RSSSF em 2016/17, 2017/18, 2021/22 e "
        "2024/25, e o Gjilani 0-2 Llapi de 2023/24 entra pela RSSSF. As datas da 21ª rodada de 2021/22 vêm da "
        "RSSSF, e a da 8ª rodada de 2010/11 ficou vazia. Em 2007/08, Trepça '89 e Fushë Kosova ficam na ordem da "
        "RSSSF (confronto direto e saldo). Em 2013/14, o Prishtina fica com 51 pontos (-6, pela nota da "
        "Wikipédia; a RSSSF dá 57). Em 2025/26, ficam os números publicados do Drenica e do Prishtina e Re "
        "(PUBLICADOS_CONFIRMADOS).",
        "Anulados e não rebaixados: em 2003/04, o Gjilani foi desclassificado, com 13 jogos anulados (n/p, sem "
        "números); em 2004/05, o Llapi x Kosova abandonado foi jogado de novo, e fica o jogo novo. Não caíram "
        "(D-18): Getoari e Gjilani em 2003/04, Ferizaj em 2006/07 (excluído) e Hysi em 2013/14 (desistiu). "
        "Identidade 1 (23/12/2026): Kosova Vushtrri, Llamkos Kosova e Vushtrria juntos (FC Vushtrria); Minatori "
        "'89 com o Trepça '89; Gjilani '95 com o Gjilani; \"Kitka\" (1996/97) no Kika; \"Flamurtari "
        "(Prishtinë)\" na exibição.",
        "W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py): o Drita x Besa Peja de 2002/03 "
        "(RSSSF: \"probably not played and awarded 3-0\") fica \"awd\". O Besa Peja x Kosova (\"awarded 3-0?\") "
        "fica com o 4-1 de campo, que as tabelas contam (WO_NAO_E).",
    ],
    "fin-1": [
        "Base: a Wikipédia em finlandês na era de copa (1908 a 1929, 1940 e 1942: montar_copa, com as tabelas "
        "das rodadas, as chaves e as fichas) e de 1945 a 1947 (montar_fase_final: a liga interna da SPL e a fase "
        "final com o TUL). Na liga, o ogol em 1991, 1992, 2000, 2001 e desde 2003, conferido com a matriz da "
        "Wikipédia (trava do isr-1), com as rodadas da RSSSF e com o football-data. Nos outros anos, a matriz, "
        "com a rodada, a data e o 3º placar das rodadas da RSSSF em 1998, 1999 e 2002 (casar_rsssf). 2 pontos "
        "por vitória até 1990, 3 desde 1991.",
        "Fases: o grupo do título, com os pontos levados, de 1979 a 1983, em 1988, 1989, 1993, 1996, 1999, 2002 "
        "e desde 2019 (menos 2020, em que a fase final foi cancelada pela covid e a tabela das 22 rodadas "
        "valeu). O mata-mata do título de 1984, 1985 e 1990 vem da finhist.html, sem datas. 11 desempates entre "
        "clubes da 1ª divisão (finhist.html) ficam na fase 'Desempate'. Em 2019, as tabelas da fase regular e "
        "dos grupos vêm da RSSSF, porque a Wikipédia só tem a tabela final. Correções do ogol: AC Oulu 0-3 Inter "
        "Turku em 2022 (W.O.; RSSSF: 'awarded 0-3; originally 1-0'); o fase '' do ogol em 2023 e 2024 é o "
        "play-off europeu (fora).",
        "Identidade 1 (23/12/2026), 159 clubes. Nome de exibição (PE-T3, decisão do Guilherme, 24/12/2026, como "
        "na isl-1): os 32 clubes de nome por extenso aparecem com o nome curto do artigo ou das tabelas (HJK, "
        "TPS, KuPS, MyPa, VPS, KTP, RoPS, SJK...); a chave do cadastro não muda (EXIBICAO em clubes_fin.py). "
        "Juntos o clube poliesportivo e o futebol de HIFK, Ilves e TPS (o mesmo time aparece ligado aos dois "
        "artigos na mesma temporada). Separados: IKissat e Ilves (o redirecionamento 'IKissat Tampere' -> "
        "'Ilves' engana); Kuusysi e FC Lahti antes de 1996. O código 1906 do ogol é o KooTeePee até 2008 e o KTP "
        "desde 2015. Não caíram (D-18): OTP 1991 (fusão no FC Oulu), PK-35 1998 (virou o Jokerit), Atlantis 2001 "
        "(virou o Allianssi), Jokerit 2003 (desistiu), Allianssi 2005 (sem licença), Tampere United 2010 "
        "(banido) e AC Oulu 2010 (sem licença).",
        "Artilheiros (ajustes de 25/12/2026): a lista da RSSSF (fintops.html, a principal; as da 1ª fase e da "
        "liga interna da SPL ficam fora) vota com a ficha de cada artigo, as 'Top scorers' dos artigos "
        "Mestaruussarja e Veikkausliiga (en), a 'Maalikuninkaat' do Veikkausliiga (fi), as estatísticas do ogol "
        "(desde 2008) e a lista do transfermarkt (só nas temporadas de fase única). PE-T2: vale o fato (jogador "
        "e gols) que dois sites dão, e o artigo e a lista da mesma Wikipédia contam como um site. O nome é o da "
        "Wikipédia em inglês e o clube o que mais fontes dão (coleta/fin-1/artilheiros_fontes.py). O que ficou "
        "de fora de cada temporada está nas ocorrências; por exemplo, o Kimmo Tarkkio de 1990 e o Leo Turunen de "
        "1944, cujo clube é o Sudet pela RSSSF e o HJK nas outras fontes.",
        "Ajustes de 26/12/2026 (parecer da revisão do lote 1, item 1; D-18): o MyPa (8º) e o Honka (11º) de 2014 "
        "ficaram sem licença para 2015 por problemas financeiros, e o Honka de 2023 (5º, grupo do título) ficou "
        "sem a licença da 1ª divisão para 2024 (RSSSF, fin2014.html e fin2023.html). Os três deixam de ser "
        "rebaixados ('não caiu', NAO_REBAIXADOS). Conferi com a linha tracejada e os grupos de rebaixamento da "
        "RSSSF os outros rebaixados que ficam fora do fim da tabela (1955, 1958, 1971, 1975, 1980, 1982, 1989, "
        "2002, 2005, 2015, 2017, 2018, 2020): todos estão na zona ou perderam a barragem.",
    ],
    "kaz-1": [
        "Base: o ogol desde 2007 (as edições de 1992 a 2006 vêm vazias), conferido com a matriz da Wikipédia "
        "(trava do isr-1) e com as rodadas da RSSSF. Desde 26/12/2026, o \"2 fontes contra 1\" (a matriz e a "
        "RSSSF de acordo contra o ogol) passa pelo datas.corrigir_par: primeiro a troca de mando, só depois a de "
        "placar. Em 2009, os pares Tobol x Vostok e Atyrau x Shakhter ficam com o mando trocado, não o placar "
        "(KAZ1-013). A data do ogol sai quando o transfermarkt e a RSSSF dão o mesmo dia, diferente "
        "(datas.data_por_fontes: 27 jogos de 2007 a 2025, KAZ1-014). Antes de 2007 a base é a matriz, com a "
        "rodada, a data e o 3º placar das rodadas da RSSSF (1997 a 2006: casar_rsssf); o jogo sem data recebe a "
        "data do transfermarkt (KAZ1-017). De 1992 a 1994 entram as matrizes da RSSSF (casar_cruzada). 2016 fica "
        "na matriz, com as datas do ogol, porque o calendário dele troca jogos entre as fases. A Wikipédia ru é "
        "a 3ª fonte (tabelas, matriz, \"Изменения\" e artilheiros). Pontos: 2 por vitória até 1994 e 3 desde "
        "1995.",
        "Formatos: 1992 e 1993 em grupos A e B, e depois o grupo do título e o de rebaixamento (ULTIMA_FASE). Em "
        "1992 os grupos levam o confronto do grupo da 1ª fase; em 1993 recomeçam do zero. 1993 tem 26 clubes: o "
        "Kokshetau (Okzhetpes) desistiu depois da 8ª rodada, com os resultados anulados, e fica no fim, sem "
        "números (KAZ1-020). Em 2002, 2010, 2011 e 2013 a 2016 há 1ª fase e grupos finais. Em 2010 e 2011 a "
        "tabela da 2ª fase com \"split6\" é dividida em dois grupos. A metade dos pontos vale em 2011 e de 2013 "
        "a 2016. Os jogos de ouro (1997, 2000, 2008) estão na fase \"Desempate\". 2020 foi interrompida, tem o "
        "Kairat como campeão e teve rebaixamento. Os \"ANU\" do ogol ficam fora em 2020 e em 2024 (o FK Aksu, "
        "que não jogou).",
        "Corrigido com fonte: 2008 (o Vostok expulso, com 0-3 nos jogos restantes; o Shakhter 2-1 Vostok "
        "anulado; dois W.O. do MegaSport revogados), 2012 (dois placares), 2015, 2019 (duas datas), 2023 e 2026 "
        "(W.O. e um jogo repetido pelo ogol). Pontos da RSSSF: 2002 (a Wikipédia troca as linhas do Aktobe e do "
        "Shakhter), 2012 (Akzhayik com -3) e 2013 (a punição do Irtysh). Parecer de 26/12/2026: 11 placares do "
        "transfermarkt em 1996, 1999 e 2006 (KAZ1-007); 2011 Aktobe 1-1 Astana pela matriz da ru (KAZ1-009); o "
        "W.O. de 2014 Aktobe x Kairat com os gols do 3-0, como a RSSSF e a ru (DECIDIDOS, KAZ1-016); Kyzylzhar e "
        "Okzhetpes de 2002 com os números publicados (KAZ1-010); Zhenis 2007 com 41 pontos e Vostok 2011 com 14 "
        "(KAZ1-011, KAZ1-012). W.O. pela nota da matriz em 11 jogos de 1996, 1999 e 2001, e os 8 do Kokshe "
        "depois da desistência em 1996 (fora_de_campo e WO_DESISTENTE). Nos empates em pontos vale a ordem da "
        "RSSSF e da ru: 2004 (Ordabasy 13º) e 2021 (Aktobe 6º) (KAZ1-001, KAZ1-002). Rebaixado = só a zona "
        "(ZONA; D-18): não caíram o Kyzylzhar de 1992, o Caspiy, o Zhetysu e o Tobol de 1996 (D-243) e o Taraz "
        "de 2022. NAO_REBAIXADOS tem 27 saídas com o motivo, e READMITIDOS os 11 que ficaram na zona (D-18 d).",
        "Identidade 1 (23/12/2026): 43 clubes. Os dois FK Astana ficam separados: o de 1964 é o Zhenis, o de "
        "2009 é o Astana. O CSKA Kairat liga ao CSKA Almaty. Pela exceção aprovada, o Zhiger fica à parte do "
        "Ordabasy como \"Zhiger (Shymkent)\". \"Dostyk (Almaty)\" é o de 1993. Pela D-230 (26/12/2026, "
        "refundação = outro clube): o time de Shortandy/Stepnogorsk de 1997 a 1999 (Avtomobilist, Khimik, "
        "Akmola) é o \"Akmola (Stepnogorsk)\", rebaixado em 1999 (D-239, KAZ1-005); o Elimai de 2024 a 2026 é o "
        "\"Elimai\" (D-233, KAZ1-021). O Altai de Oskemen aparece como \"Altai (Oskemen)\" (D-35, KAZ1-015). O "
        "Okzhetpes (Kokshetau) jogou 1993 e desistiu depois da 8ª rodada (KAZ1-020); o Azhar de 1993 é o Zenit "
        "de 1992, rebaixado em campo e readmitido.",
    ],
    "mda-1": [
        "Base: o ogol desde 2007/08, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF, que votam e dão os autores. Em 2008/09, 2010/11 e 2014/15 o ogol para em março; o resto vem da "
        "matriz, com a data e a rodada da RSSSF. Antes de 2007/08, a base é a matriz, com a rodada, a data, os "
        "autores e o 3º placar das rodadas da RSSSF (casar_rsssf, desde 1995/96). Desde 2022/23, a matriz das "
        "duas fases, com a data do ogol (MATRIZ_COM_DATAS_OGOL), e o 2º quadro \"match2_\" da Faza 2. Pontos: 2 "
        "até 1993/94, 3 desde 1994/95.",
        "Fases: 1998/99 tem o grupo do título e o de rebaixamento, com os pontos levados. Na Faza 2, 2022/23 a "
        "2024/25 começam do zero, e 2025/26 começa com a metade dos pontos que os 6 fizeram entre si (BONUS). De "
        "2022/23 a 2025/26, a classificação final é a tabela publicada da Faza 2 para os 6 (10 jogos; D-74, "
        "ULTIMA_FASE, como na arm-1; MDA1-001). Em 2025/26 os pontos levados ficam em ajuste_pontos. Os 2 "
        "últimos ficam com os jogos da Faza 1. Os jogos de ouro de 2015/16 (Dacia 0-1 Sheriff) e de 2016/17 "
        "(1-1, 0-3 nos pênaltis) estão na fase \"Desempate\". FORA_ANULADOS tira os jogos anulados do ogol, da "
        "matriz e da RSSSF. Não caíram (D-18): Spumante 1996/97, Unisport 1998/99, Haiduc/Politehnica 2000/01, "
        "Tiligul-Tiras 2008/09, Sfîntul Gheorghe 2011/12 (sem a licença), Iskra-Stal 2012/13, Rapid 2013/14, FC "
        "Tiraspol 2014/15, Academia e Saksan 2016/17, Dacia 2017, Dacia Buiucani e Speranța 2020/21, Florești "
        "2021/22, Sfîntul Gheorghe e Dinamo-Auto 2022/23. Rebaixados em campo e readmitidos (D-18 d, "
        "READMITIDOS, sem a marca e com a nota): Progresul/Vilia Briceni 1993/94, CSCA-Rapid e Costuleni "
        "2011/12, Speranța Crihana Veche 2012/13, FC Bălți 2013/14 e Dinamo-Auto 2017. A zona de queda foi "
        "conferida com a linha da RSSSF e a marca da Wikipédia (parecer de 26/12/2026).",
        "Correções com fonte: no ogol, Iskra-Stal 1-0 Nistru (2011/12), Zimbru 3-1 FC Tiraspol (2014/15) e duas "
        "datas e duas rodadas trocadas (Saksan 2016/17, Petrocub x Codru 2020/21). Na matriz, FC Tiraspol 4-0 "
        "Dinamo-Auto (2014/15). Desde 2017, a data do ogol é conferida com o calendário do transfermarkt "
        "(data/coleta/mda-1/transfermarkt/, as páginas que a revisão baixou) e com a RSSSF "
        "(datas.data_por_fontes). Em 6 jogos os dois concordam contra o ogol e fica a data deles, sem a hora do "
        "ogol. O Moldova-Gaz x Unisport de 1998/99 fica sem data (a data da RSSSF é impossível). Os 4 jogos da "
        "27ª rodada de 2005/06 ficam em 27/03/2006 (\"moved forward from May 14\"). Identidade 1 (23/12/2026), "
        "seguindo os links: o Constructorul fica com o FC Tiraspol; o Victoria Cahul de 1996 a 1998 e o "
        "CSCA-Steaua de 2007/08 com o Rapid Ghidighici; o Haiduc-Sporting com o Politehnica UTM; o FC Hîncești "
        "com o Petrocub. Revisão de 26/12/2026: o Steaua de 2004/05 vai para o Rapid Ghidighici, o clube de "
        "1950, com as cidades de cada época na observação (D-242). O Codru Călărași de 1992/93 a 1996/97 fica "
        "com o nome e a cidade da época no cadastro, e não como ULIM Chișinău (MDA1-003). Os nomes de época vêm "
        "do epocas.py comum (MDA1-004). A RSSSF mistura UTF-8, entidades e bytes ISO-8859-2 (texto_rsssf).",
    ],
    "fro-1": [
        "Base: de 1942 a 1946, o torneio da farhist da RSSSF (rsssf_fro.torneio), com o vencedor dos W.O. pela "
        "Wikipédia (WO_TORNEIO) e os grupos sem os jogos pela tabela da RSSSF. De 1947 a 2004, a matriz da "
        "Wikipédia, com a rodada, a data, os W.O. e o 3º placar da RSSSF (casar_rsssf e resolver_vazios_rsssf; "
        "em 1993, 2011 e 2012, a matriz da RSSSF). Desde 2005, o ogol, conferido com a matriz e com a RSSSF "
        "(trava do isr-1, e a RSSSF conferida de novo depois da trava). Pontos: 2 até 1994 e 3 desde 1995.",
        "W.O.: a célula vazia ou \"–\" da matriz recebe o vencedor do \"awd ... win to\" da RSSSF, com 3-0 sem "
        "os gols. O tribunal deu 3-0 ao TB/FC Suðuroy/Royn em 2017 e 0-3 contra o B36 em 2022, e as tabelas "
        "contam esses gols. Não caíram: VB 2004, GÍ 2007 e TB 2016 (fusões) e TB/FC Suðuroy/Royn 2018 (fim da "
        "fusão). Até 1975 não havia rebaixamento. A ordem de 1983 e de 2004 é a da RSSSF (POSICAO_OFICIAL).",
        "Identidade 1 (23/12/2026): nas fusões, os clubes antigos ficam separados dos novos (GÍ e LÍF do "
        "Víkingur; VB do Suðuroy, que é o VB/Sumba de 2005 a 2009; SÍF e MB do 07 Vestur, que é o FS Vágar; EB "
        "do EB/Streymur; TB do TB/FC Suðuroy/Royn). Os reservas de 1948 e 1949 ficam à parte: HB (reservas) e "
        "B36 (reservas). O Sumba de 1991 a 2000 é o SÍ Sumba. Em 2005 e 2006, a tabela da Wikipédia liga o \"VB "
        "Vágur\" (LINK_TEMPORADA).",
        "2009: o ogol troca as rodadas dos dois ÍF x B68 e põe os dois em 21/06. Pela RSSSF (far09.html), o ÍF "
        "3-2 B68 é da rodada 4 (26/04, a data que o pacote já usava) e o B68 2-1 ÍF da rodada 13 (21/06), com os "
        "outros jogos de cada rodada no ogol. As duas rodadas foram corrigidas (CORRIGE_RODADA). O ÍF 3-2 B68 "
        "segue sem hora, porque a do ogol é a do dia errado.",
    ],
    "alb-1": [
        "Base: o ogol desde 1997/98, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF como voto; a rodada de 1998/99 (que o ogol dá como \"C\") vem da RSSSF. Antes de 1997/98, a base "
        "é a matriz da Wikipédia. De 1994/95 a 1996/97 ela ganha a rodada e a data das rodadas da RSSSF "
        "(casar_rsssf). De 1930 a 1949, a matriz da RSSSF é o 3º placar e define o mando (mando_matriz_rsssf): "
        "110 jogos em 55 pares em que a Wikipédia, que cita a RSSSF, põe os dois jogos do par trocados de casa. "
        "Pontos: 2 até 1995/96, com o bônus por goleada em 1989/90 e por vitória fora em 1995/96 (bonus_jogo); 3 "
        "desde 1996/97.",
        "Fases: grupos e final em 1931, 1945, 1946 e 1948; 1ª fase e grupos finais acumulados em 1950, 1976/77, "
        "1987/88 e 1988/89; grupo final do zero em 1952; três grupos em sede única em 1996/97; Final Four em "
        "2023/24 e 2024/25; grupo dos 4 em 2025/26, com a metade dos pontos arredondada para baixo. Decisões "
        "entre clubes da 1ª divisão (desempates e ordem_decisoes): título em 1930 (os dois W.O.), 1957, 1961, "
        "1965/66 e 1999/00; queda em 1937, 1977/78, 2002/03 e 2005/06; Intertoto em 1999/00.",
        "ogol corrigido: 2 placares de 2009/10 (Kastrioti 1-2 Skënderbeu e o W.O. de Vllaznia x Skënderbeu); 3 "
        "mandos (Vllaznia 1-1 Lushnja em 2008/09 e 2 jogos de Skënderbeu x Vllaznia em 2016/17); e 1 jogo "
        "trocado em 1999/00 (Bylis 2-1 Dinamo City no lugar de um Elbasani 0-0 Flamurtari repetido). Derrota "
        "para os dois: 1965/66 (Labinoti x Traktori) e 1966/67 (17 Nëntori x Partizani). Não caíram (D-18): SK "
        "Vlora e Muzaka em 1931 e Elbasani em 1932 (sem 2ª divisão em campo); Bardhyli e Dragoi em 1937 (a "
        "guerra); Liria e Ylli em 1945 (dissolvidos); Besa, Apolonia, Erzeni e Spartaku Kuçova em 1946 "
        "(desistiram); Vlora em 1948 (jogou a de 1949 e foi excluída); Lezha em 1950 (desistiu); Dinamo Vlora em "
        "1952 (substituída); Dinamo Durrës, Dinamo Shkodra, Luftëtari Tiranë e Tekstilisti em 1955; Bylis em "
        "2013/14 e Kamza em 2018/19 (excluídos).",
        "Identidade 1 (23/12/2026): 47 clubes pelos links da Wikipédia (_redirecionamentos.json). Os nomes do "
        "regime comunista e os de 1949, que são só a cidade, ficam com o clube do artigo e com o nome da época "
        "(epoca:). Uma exceção aprovada: a Dinamo Durrës fica separada do Teuta. Ficam à parte os links "
        "vermelhos (Dinamo Shkodra, Dinamo Vlora, Spartaku Korçë, Spartaku Shkodër), os nomes sem link de 1945 "
        "(Liria Korçë, Ylli Shkodër) e o AF Elbasani, que tem artigo próprio.",
        "Parecer de 26/12/2026. Item 4: 7 W.O. da matriz (\"Match awarded.\": 6 de 1966/67 e o Albpetrol x "
        "Tirana de 1996/97) com \"awd\". D-247: os eliminados na 1ª fase de 1931, 1948 e 1952 (grupos de "
        "tamanhos diferentes) pelos pontos por jogo. A trava \"pontos fora de ordem\" acusa 13 casos de 1936 a "
        "1952: a Wikipédia e a RSSSF divergem na ordem, ou a matriz não fecha. Sem 3ª fonte, fica a ordem da "
        "Wikipédia (AVISO, decisão pendente).",
    ],
    "mkd-1": [
        "Base: o ogol desde 2005/06, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF, que votam, dão a data que falta e os autores. Antes de 2005/06, e também em 2014/15 (o ogol só "
        "tem as rodadas 1 a 18) e em 2015/16 (três turnos mais os grupos), a base é a matriz, com a rodada, a "
        "data, o 3º placar e os autores das rodadas da RSSSF (casar_rsssf). Pontos: 2 até 1993/94 e 3 desde "
        "1994/95. A barragem 14º x 15º de 1993/94 vem da ficha (montar_barragem). 2019/20 fica interrompida e "
        "sem campeão, como na RSSSF.",
        "O ogol foi corrigido em seis pontos: os mandos trocados nas rodadas 19 e 20 de 2018/19 (10 jogos; a "
        "RSSSF da mesma rodada e a matriz concordam, e a trava não via isso porque o mando não muda a tabela); 5 "
        "cópias da 19ª rodada de 2016/17, sem fase, que ficam fora; a data da 27ª rodada de 2015/16; o Milano "
        "posto na página do FK Kumanovo de 2007/08 a 2009/10; as datas de 2010/11 (\"0000-00-00\"), que vêm da "
        "RSSSF; e os 22 jogos \"ANU\" do Renova em 2022/23, que desistiu antes do início e ficam fora.",
        "Excluídos: o Bregalnica Štip em 1997/98; o Makedonija G.P. e o Sloga Jugomagnat em 2009/10 (0 ponto, "
        "como na RSSSF; o Milano em 9º); e o Pobeda (1941) em 2009/10 (no fim da classificação, sem números). "
        "Não caíram (D-18): os quatro excluídos, mais o Gostivari e o Voska Sport em 2024/25. Identidade 1 "
        "(23/12/2026): 47 artigos. O Pobeda (1941) e o Pobeda, e o Bashkimi (1947) e o Bashkimi, ficam separados "
        "pela temporada (o ogol usa um código só para cada par). Vardar, Pelister, Rabotnički e Teteks têm a "
        "chave do clubes_yug.py.",
        "Para conferir (25/12/2026): os 4 jogos de 15/03/2026 estão às 10:00 pelo ogol, que dá 06:00 de "
        "Brasília, fora do padrão das outras rodadas. O transfermarkt dá Struga x Makedonija G.P. em 14/03 às "
        "12:00, Vardar x AP Brera Strumica em 14/03 às 14:30, Tikvesh x Shkupi às 12:00 e Shkëndija x Arsimi às "
        "14:30. Fica o ogol, com a observação em cada jogo (OBS_OGOL), porque falta uma 3ª fonte.",
        "Parecer de 26/12/2026. Item 3 (D-74): em 2001/02 os grupos do título e de rebaixamento levam só o "
        "confronto direto da fase regular. A classificação traz os números publicados dos grupos (20 jogos, "
        "ajuste 0; ULTIMA_FASE). Item 4: 13 W.O. da matriz de 1992/93 a 1998/99 com \"awd\" e o placar de campo "
        "na observação.",
    ],
    "blr-1": [
        "Base: o ogol desde 1999, pelos ids das edições (OGOL_ID em edicoes.py; numa das vezes o ogol devolveu a "
        "página de outra competição, com o seletor dela), conferido com a matriz da Wikipédia (trava do isr-1) e "
        "com as rodadas da RSSSF, que votam e dão os autores. De 1992 a 1998 a base é a matriz, com a rodada, a "
        "data, os autores e o 3º placar das rodadas da RSSSF (casar_rsssf, desde o outono de 1995). Em 2025 a "
        "matriz vem com o sinal de menos. Pontos: 2 até 1994/95 e 3 desde o outono de 1995. Até 2013 o critério "
        "de desempate é pontos, vitórias e confronto direto (vitorias_confronto, novo).",
        "Formatos: turno único em 1992 e no outono de 1995; três turnos de 2010 a 2012; em 2013 e 2014, a 1ª "
        "fase e os grupos do título e do rebaixamento, com os pontos inteiros. Os desempates de 2002 (BATE 1-0 "
        "Neman, título) e de 2004 (Lokomotiv Vitebsk 1-4 MTZ-RIPO, rebaixamento) estão na fase \"Desempate\", "
        "das fichas da Wikipédia (EXTRAS_OGOL). 2022 fica sem campeão (SEM_CAMPEAO e OBS_CLASSIF), e o Shakhtyor "
        "x Belshina conta como derrota para os dois (DERROTA_DOIS_OGOL). Ficam fora os jogos do Dinamo-93 de "
        "1998 (FORA_ANULADOS). Os W.O.: em 1992/93, os que a matriz mostra com placar (WO_MATRIZ); os dos "
        "desistentes de 2019 e 2021 (WO_DA); os de tribunal de 2016, 2020 e 2023 (DECIDIDOS). Em 2013 o Belshina "
        "perde 6 pontos (PONTOS_OFICIAIS e PUNICAO_EXTRA, pela RSSSF e pela Wikipédia em russo).",
        "Correções com fonte, com a RSSSF e a matriz de acordo contra o ogol: o mando trocado pelo ogol em 2006, "
        "2007, 2009, 2015, 2016, 2021, 2023, 2025 e 2026 (MANDO_RSSSF e CORRIGE_MANDO; em 2012, pela tabela "
        "cruzada da RSSSF); as datas que davam dois jogos no mesmo dia a um clube em 2006, 2016, 2023, 2024 e "
        "2025; as rodadas trocadas em 2021, 2023 e 2026; e placares de 2005, 2008 e 2012 (regra '2 fontes contra "
        "1'). Não caíram (D-18): Ataka e Transmash em 1997, Torpedo Minsk em 2004 e em 2019, Krumkachy em 2017, "
        "Luch em 2018 (a fusão com o Dnepr), Gorodeya em 2020, Rukh e Sputnik em 2021. O Dnepr de 2018 (16º, "
        "abaixo da linha da RSSSF) fica 'rebaixado em campo, readmitido' (D-18 d, READMITIDOS). Rebaixados "
        "conferidos em 26/12/2026 com a zona e as notas das tabelas da RSSSF (rebaixados.notas_rsssf): sem outra "
        "mudança.",
        "Identidade 1 (23/12/2026), com 44 clubes. Juntos pelos links: o FC Dinamo Brest com o FC Dynamo Brest; "
        "o SKB-Lokomotiv com o Lokomotiv Vitebsk (1986); o Energetik-BGU com o SKA-1938; o Rukh com o Football "
        "Center Brest; o Granit com o Mikashevichi; o Vedrich com o Rechitsa (FC Rechitsa-2014). Pela D-238 "
        "(26/12/2026), o Dnepr e o Dnyapro Mogilev de 2019 num cadastro só, com 'Dnyapro Mogilev' como nome da "
        "época. Separados: o FC Vitebsk, o Lokomotiv Vitebsk e o Maxline Vitebsk; o FC Bobruisk e o Belshina. Os "
        "nomes da época (D-03) saem da 1ª tabela da Wikipédia de cada temporada (epocas.epocas): 35 entradas. As "
        "páginas da RSSSF vêm em ASCII, cp1252, UTF-16 e UTF-8 (texto_rsssf), e os nomes em três grafias: russa, "
        "bielorrussa e latina bielorrussa (PADROES e esd).",
        "Revisão de 26/12/2026 (BLR1-001 a 006, D-238, itens comuns 1 a 8). O transfermarkt entra como fonte "
        "(datas_tm): casado pelo par e pelo placar, com os nomes votados por transfermarkt.votar_nomes. 74 datas "
        "do ogol passam a ser as do transfermarkt e da RSSSF (datas.data_por_fontes), e 3 jogos ganham a rodada "
        "dos dois. Entram 1.315 datas novas de 1992 a 1998: 1.095 só do transfermarkt e 220 pela D-245; 19 ficam "
        "pela D-228. Os 3 W.O. só com a nota da matriz (1993/94 e o outono de 1995) ganham 'awd' "
        "(fora_de_campo.ler). Artilheiros pela D-75 (RSSSF, Wikipédia ru, transfermarkt). Ordem oficial "
        "conferida com a Wikipédia ru (ordem_ru, ordem.ordem_oficial): nas 6 tabelas em que en e RSSSF divergem, "
        "a ru fica com a en em 5; a fase regular de 2014 fica com a RSSSF e a ru, fora da classificação final. A "
        "trava de pontos fora de ordem não acusa nada (--estrito OK). As partidas de 1992 a 1996 e parte das "
        "outras temporadas foram renumeradas pela ordem de data.",
    ],
    "ltu-1": [
        "A base é o ogol desde 2005, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF como voto. O ogol de 2007 vem sem rodada, e fica a da RSSSF. De 2016 a 2019, a fase regular tem "
        "quatro turnos (REGULAR_QUATRO_TURNOS) e o grupo do título vem do \"POff\" do ogol. De 1991 a 2004, a "
        "base é a matriz da Wikipédia, com a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf). "
        "Para isso, um leitor novo lê os formatos lituanos: rodadas em algarismos romanos, datas por intervalo, "
        "a hora na frente, \"Time - Time 1-3\" e o W.O. \"+ - -\". O mata-mata de 1991 e o jogo extra de 1994/95 "
        "vêm da RSSSF. 1990 sai da Wikipédia (montar_1990): a tabela da Aukščiausioji lyga na versão em inglês e "
        "as fichas do mata-mata na versão em lituano. O entreguerras sai da litohist.html (montar_antigas). "
        "Pontos: 2 por vitória até 1994/95, 3 desde 1995/96.",
        "Formatos. De 1924 a 1930 e em 1935 há grupos regionais e mata-mata: a ordem é a do título (o campeão, o "
        "vice e os eliminados em cada fase), e os números são os dos grupos. Em 1990 e 1991, o mata-mata fica "
        "fora dos números, e a classificação põe os 4 do mata-mata na frente. Em 1990, os eliminados nas quartas "
        "seguem a ordem do saldo no confronto, e os clubes da Liga Báltica ficam sem números. 1992/93 e 1995/96 "
        "têm a 1ª fase e depois o grupo do título e o de rebaixamento. Em 1995/96 há o bônus do outono: os "
        "números somam as fases, os pontos são os oficiais e a diferença fica em ajuste_pontos. Em 1996/97 entra "
        "só o grupo A (FORA_TABELA).",
        "Correções do ogol, todas com fonte. O Ekranas x FBK Kaunas de 2008 vinha em dobro e foi corrigido na "
        "data, no mando, no placar e na rodada. Placares: Kauno Žalgiris x Sūduva em 2018 e Atlantas x Riteriai "
        "em 2016. Mandos: Tauras x Banga em 2009, com o placar; Palanga x Atlantas em 2018; Panevėžys x "
        "Hegelmann em 2024, com o placar; Kruoja x Stumbras em 2015, com o W.O. Datas: os dois pares trocados de "
        "2013 e o Sūduva x Klaipėda de 2010. Quatro jogos que o ogol não tem entram pela matriz com a data da "
        "RSSSF (2007 e o grupo do título de 2016). Os anulados ficam n/p, com o clube no fim e sem números: "
        "ROMAR em 1995/96 e Panerys em 1998/99 (jogos pela RSSSF), Vėtra em 2010 (pela matriz, com as datas da "
        "RSSSF) e Riteriai em 2026 (os 17 jogos da RSSSF, porque o ogol dá \"ANU\" sem placar; os outros 19 "
        "ficam fora).",
        "Não caíram em campo (D-18). Por fusão ou renomeação: Vilija 1991 (fusão com o Banga), Mažeikiai 1991/92 "
        "(virou o ROMAR), Žalgiris-2 1995/96, Žalgiris-Volmeta 1996/97 e Geležinis Vilkas 1997/98. Por "
        "desistência, exclusão ou licença: ROMAR 1994/95 e 1995/96; Ranga-Politechnika 1997/98; Žalgiris-2, "
        "Jėgeriai, Mastis, Lokomotyvas e Panerys em 1998/99; Polonija e Kareda em 2000 (times-satélite "
        "excluídos); Inkaras 2002; FC Vilnius 2007; FBK Kaunas, Atlantas e Žalgiris em 2008; Vėtra 2010; "
        "Mažeikiai, FC Klaipėda e FBK Kaunas em 2011; REO 2012; Ekranas 2014; Kruoja e Klaipėdos Granitas em "
        "2015; Utenis 2017; Stumbras, Atlantas e Palanga em 2019. Antes da guerra, o Švyturys em 1938/39; em "
        "1990, o Sirijietis. Identidade: o \"Sakalas Šiauliai\" de antes da guerra e o de 2001 a 2003 têm chave "
        "própria (PE-29, decisão do Guilherme, 24/12/2026), porque as fontes discordam: o link vai para o FC "
        "Šiauliai, a nota do topo desse artigo o manda para o FK Kareda e a RSSSF diz que o de 2001 é o Klevas "
        "renomeado. O Sakalas de 1991 a 1994/95 continua no FK Kareda. O Tauras Šiauliai fica à parte. As "
        "renomeações que a RSSSF dá como o mesmo clube ficam separadas pela identidade 1: ROMAR, "
        "Žalgiris-Volmeta e Ardena. O ogol usa um só código para dois clubes em 2 casos (OGOL_TEMPORADA).",
        "Ajustes de 25/12/2026, antes da 1ª revisão. Os autores dos gols das rodadas da RSSSF saem por "
        "coleta/lva-1/rsssf_autores.py; ficam fora o Šilutė 1-1 Atlantas de 2004 (a RSSSF dá um autor só) e os "
        "14 jogos anulados do Riteriai em 2026. Também entram a D-228 (_intervalo_rs no leitor das rodadas) e a "
        "data da RSSSF nos jogos do ogol com a hora desconhecida (data_hora_desconhecida), em 2005 a 2007. Com a "
        "ordem por data, 5 ids de 2005 trocaram de jogo.",
        "Ajustes de 26/12/2026 (parecer da revisão do lote 1): o Freya Klaipėda de 1931 (3º; só o 7º caiu, na "
        "barragem) jogou 1932 como Freya VfR Klaipėda, então não caiu. D-246: em 2000, o FBK Kaunas 5-1 "
        "Atlantas, que a página dá recuado e sem hora logo abaixo de '[Oct 24?]', agora é lido (rodada 18) e "
        "fica em 24/10/2000, com 'data incerta (a página: 24/10?)'. Em 1933, o Spielvereinigung e o Makabi "
        "Kaunas (com '*', sem nota) continuam rebaixados: não há prova da zona.",
    ],
    "gib-1": [
        "Base: o ogol desde 2013/14 (\"liga-gibraltina/2631\", pelo id de cada edição, porque o endereço sem o "
        "id cai em \"Competições\"), conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF (voto e W.O.). Em 2011/12 e 2012/13, a matriz, com a rodada, a data e o 3º placar da RSSSF "
        "(casar_rsssf). De 1999/00 a 2010/11, as rodadas da RSSSF (liga_rsssf), lidas pelo leitor próprio "
        "rsssf_gib.py, que entende os dois formatos de jogo, o empatado sem posição na tabela e os W.O. \"awd\", "
        "\"w/o\" e \"o/w\" (o vencedor pela nota). Antes, montar_antigas: o campeão ou a tabela da RSSSF, e o "
        "desempate do título de 1950/51. Pontos: 2 por vitória nas tabelas até 1994/95 e 3 desde 1998/99.",
        "Desde 2020/21, a liga tem fase regular, \"Grupo do título\" e \"Grupo inferior\" (o Challenge Group, "
        "sem rebaixamento, porque a liga é a única divisão), com os pontos acumulados. Na falta da rodada do "
        "ogol, os grupos saem dos códigos POff, POut e FF ou de jogo sem código, e a fase regular é só a das "
        "rodadas \"R\". Em 2001/02, a rodada é a ordem do cabeçalho na página: a RSSSF repete \"Round 17\".",
        "Correções, todas com fonte. Em 2012/13, o Lynx 2-5 St Joseph's vem da RSSSF. Em 2015/16, 4 placares vêm "
        "da matriz e da RSSSF, e o Manchester 62 x St Joseph's é W.O. pela RSSSF. Em 2025/26, 2 jogos do Magpies "
        "vêm da matriz. Os \"DA\" do ogol ficam com o placar dado pela RSSSF ou pela matriz. Em 2022/23, o St "
        "Joseph's 3-0 Mons Calpe vem da nota da Wikipédia (DECIDIDOS; o jogo terminou 2-2). Os Glacis 3-0 Mons "
        "Calpe e Mons Calpe 0-3 Lynx da matriz não entram: a tabela da Wikipédia não fecha neles. Em 2025/26, o "
        "Magpies e o Manchester 62 ficam com os números das duas tabelas publicadas (PUBLICADOS_CONFIRMADOS: o "
        "2-2 da 2ª rodada contado como 0-3). Em 2020/21, os 5 jogos anulados do Boca entram sem placar (n/p), "
        "com o placar de campo da RSSSF, e os 4 não jogados ficam de fora.",
        "Não caíram (D-18): o Shamrock 101 em 2008/09 (desistiu ou foi excluído); o Gibraltar United em 2010/11 "
        "(juntou-se ao Lions); o Gibraltar Phoenix e o Gibraltar United em 2018/19 (desistência e exclusão antes "
        "de 2019/20); o Boca Gibraltar em 2020/21 (excluído); e o Manchester 62 em 2025/26 (dissolvido em 2026). "
        "Em 1999/00, o Lions tem a marca \"Relegated\", mas a RSSSF diz que a queda não foi feita. Identidade 1: "
        "o Lincoln, o Newcastle FC e o Lincoln Red Imps são um clube só, e o Manchester United FC é o Manchester "
        "62. O Europa é um clube só desde 1925, com o College Cosmos e o College Europa, contra a versão do "
        "artigo do College 1975. O Lions FC é o Lions Gibraltar, e o Gibraltar United fica separado. O Britannia "
        "FC é o Britannia XI, o Pegasus é o Europa Pegasus e o Chief Construction e o Chief Constructor são um "
        "clube só. Para não repetir nome de outro país, ficam \"Europa (Gibraltar)\", \"Sheffield (Gibraltar)\", "
        "\"St Joseph's (Gibraltar)\" (24/12/2026) e \"Gibraltar FC\".",
    ],
    "and-1": [
        "Base: a matriz da Wikipédia em todas as temporadas com jogos (1996/97 a 2025/26), fase a fase. A rodada "
        "e a data vêm das rodadas da RSSSF (casar_rsssf, que também dá o 3º placar). Desde 2008/09, a data, a "
        "hora e a rodada vêm do ogol pelo par e pelo placar (casar_ogol). A matriz é a base também nos anos do "
        "ogol porque o ogol não separa as fases (ele dá a fase regular de três turnos como uma só, e os grupos "
        "como POff e POut, sem rodada). Placar diferente: fica o da RSSSF ou o do ogol (testar_ogol) só quando "
        "fecha melhor com as tabelas (9 trocas pela RSSSF e 1 pelo ogol). 3 pontos por vitória em todas as "
        "edições.",
        "Correções com fonte. Mando: 12 jogos de 2022/23 e 1 de 2023/24 ficam com o mando do ogol e das rodadas "
        "da RSSSF, que a matriz inverte. Em 2011/12, um jogo fica com o mando da matriz, que a tabela cruzada da "
        "RSSSF confirma, e com a data do ogol. Em 2025/26 saem dois jogos repetidos na matriz. Em 2017/18, os 24 "
        "jogos dos grupos finais vêm do ogol, porque o artigo não tem a matriz; são 108 jogos, não os 104 da "
        "ficha da Wikipédia. Em 2024/25 há uma derrota para os dois (Penya Encarnada x Atlètic), com o 0-3 de "
        "cada um que as tabelas contam. Em 2000/01 entra o bônus de um terço dos pontos nos grupos finais. Não "
        "caíram (D-18): Construccions Emprim (1995/96); Aldosa, Les Bons e Spordany Juvenil (1996/97, quando não "
        "havia rebaixamento); Veterans d'Andorra (1997/98); Constel·lació (1999/2000, suspenso pela FAF); UE "
        "Santa Coloma (2025/26, 2º colocado, com o rebaixamento administrativo a confirmar).",
        "Identidade 1 (23/12/2026): 31 clubes pelos links e redirecionamentos da Wikipédia. Os nomes de "
        "patrocínio e os nomes só de patrocínio de 1997/98 foram casados pelos números com a tabela da "
        "Wikipédia. O Sporting Engordany vai para o Sporting Club d'Escaldes, pelo artigo do clube. O Spordany "
        "Juvenil fica separado, ao contrário da nota da RSSSF. O Francfurt Cerni e o FC Cerni vão para a UE "
        "Extremenya, pelo redirecionamento. O Veterans d'Andorra tem chave própria, embora a Wikipédia o ligue "
        "ao FC Andorra. O FC Santa Coloma e o UE Santa Coloma ficam com a sigla na chave.",
        "Artilheiros (ajuste de 25/12/2026): saem do voto das fontes (PE-T2, um voto por site; `artilheiros` e "
        "coleta/and-1/artilheiros_fontes.py). As fontes: a Wikipédia em inglês (ficha e tabela de cada temporada "
        "e a lista \"Top scorers\" do artigo da liga), a RSSSF (\"Topscorer\" de 1996/97, 1997/98 e 2003/04), a "
        "Wikipédia em espanhol (ficha, tabela \"Máximos goleadores\" e o \"Historial\"), as estatísticas do ogol "
        "(desde 2016/17) e o transfermarkt (só nas temporadas de fase única; nas do split, a lista dele é só da "
        "fase regular). Mudaram 7 das 10 temporadas que já tinham artilheiro: 2011/12 (Victor Bernat, 14, no "
        "lugar de \"Victor Cuadros\", 13, que é o mesmo Victor Bernat Cuadros), 2014/15 (Cristian Martínez, 22, "
        "não 20), 2019/20 (Genís Soldevila, 16, não 14), 2021/22 (Guillaume Lopez, 21, no lugar do empate a 14 "
        "com Jaime Grondona), 2022/23 (Lopez, 15, no lugar de Faysal Chouaib, 19, que só a Wikipédia em inglês "
        "dá), 2023/24 (Lopez, 20, no lugar de Domi Berlanga, 14) e 2024/25 (Lopez, 20, não 24). Entraram 12 "
        "temporadas novas, e as que não tinham o clube ganharam o clube. Onde olhar: 2025/26, em que Borja "
        "Arellano tem 17 gols na Wikipédia em inglês e no transfermarkt e 18 na espanhola e no ogol; fica o 17, "
        "da fonte preferida, e o clube Inter Club d'Escaldes, embora ele tenha jogado também pelo UE Santa "
        "Coloma. Também 2015/16, em que o Aguilar Gómez, empatado a 12 só na ficha espanhola, fica de fora, e "
        "2018/19, com três empatados a 10.",
        "Hora: os 3 jogos antes das 11:00 foram conferidos em 25/12/2026: 25/10/2009 às 10:30, 16/05/2025 às "
        "10:30 e 12/10/2025 às 10:00. A nota da seção 3a das pendências diz 2023/24, mas nenhum é dessa "
        "temporada. O calendário do transfermarkt (gesamtspielplan AND1, hora da Europa Central) dá as mesmas "
        "horas nos de 2024/25 e 2025/26; o de 2009/10 não tem outra fonte, porque o transfermarkt só tem a liga "
        "desde 2014/15. Ficam como estão.",
    ],
    "mlt-1": [
        "A base é a matriz da Wikipédia de cada fase: as tabelas com show_matches nas fases finais e, em "
        "1933/34, a tabela de confrontos do artigo. A data, a hora, a rodada e o código do jogo vêm do ogol "
        "desde 2008/09 e das rodadas da RSSSF de 1995/96 a 2007/08, casados par a par (casar). Quando o placar "
        "difere, fica o que fecha melhor com as tabelas, testando as trocas uma a uma e duas a duas "
        "(resolver_placares, 39 trocas). O mando das rodadas da RSSSF vale sobre o da matriz: são 91 jogos em 12 "
        "temporadas, quase todos em 1997/98. As matrizes incompletas de 2014/15 (42 dos 66 jogos da 3ª volta) e "
        "de 2025/26 (escrita com o travessão longo) ganham os jogos que faltam pelo ogol. Pontos: 2 por vitória "
        "até 1993/94, 3 desde 1994/95.",
        "De 1999/2000 a 2015/16, a fase final começa com a metade dos pontos da 1ª fase, arredondada para cima. "
        "É regulamento, e a diferença fica em ajuste_pontos; a classificação traz os pontos oficiais da última "
        "fase. Onde a Wikipédia arredonda para baixo (2000/01, 2007/08) ou troca os ajustes (2003/04, 2011/12), "
        "ficam os pontos da RSSSF, que seguem a regra (15 clubes). Punições aplicadas: 1951/52, 1966/67, "
        "1977/78, 1983/84 (o -1 do Valletta, que a RSSSF diz incerto), 1989/90, 2004/05, 2009/10 (Msida -10, só "
        "na Wikipédia), 2011/12 (Marsaxlokk -4), 2013/14 e 2016/17. Os -2 de 1999/2000 e o -5 do Qormi em "
        "2020/21 foram na 2ª divisão e não entram.",
        "As decisões somam 25 desempates (pelo título, de colocação e barragens internas) e as Final Four de "
        "2024/25 e 2025/26. Vêm da malthist e das páginas da RSSSF, com a data das fichas da Wikipédia e o "
        "código do ogol. Os dois turnos de 2024/25 e 2025/26 viram as fases \"1º Turno - ...\" e \"2º Turno - "
        "...\". A classificação dessas duas temporadas sai da Final Four e da tabela agregada, que fecha com os "
        "jogos. Os resultados anulados ficam fora das tabelas e do pacote: o Valletta United em 1912/13, o "
        "Vittoriosa Stars e o Marsaxlokk em 2009/10. 2019/20 e 2020/21 ficam como interrompidas, com campeão "
        "declarado; em 2020/21 caem 4.",
        "Identidade 1 (23/12/2026), 54 clubes. Seguem as junções da Wikipédia (Valletta United, Ħamrun United, "
        "Sliema Athletics, Vittoriosa Rovers). Os links que não são de clube têm chave própria: King's Own Malta "
        "Regiment, Malta University, Cottonera e Malta Police. O Sliema Rangers de 1920/21 fica separado do "
        "Sliema Wanderers (LINK_NOME), e os rótulos do Ħamrun e do Valletta, trocados na matriz de 1992/93, "
        "foram corrigidos (TROCA_MATRIZ). O Marsaxlokk de 2008/09 não caiu em campo (D-18). O Msida e o Ħamrun "
        "caíram em 2008/09, mas foram readmitidos. Até 1944/45, as fontes não dão rebaixamento.",
        "Ajuste de 26/12/2026 (parecer da revisão do lote 1, item 1; D-18): o St. Andrews (Luxol) de 1993/94, "
        "7º, fora da zona ('Rabat and Mqabba relegated', malt94.html), fundiu-se com o Birkirkara no Birkirkara "
        "Luxol, então não caiu. O Floriana x Hamrun de 1977/78 ('rated as a win for Ħamrun with the same "
        "result') fica com o 0-0 de campo e os pontos passados (-1 e +1), como as tabelas.",
    ],
    "est-1": [
        "Base: de 1921 a 1928, o mata-mata pela Wikipédia em estoniano (coleta/est-1/wiki_et.py: data, hora, "
        "estádio, público, árbitro e autores), conferido com os jogos da esthist.html da RSSSF. De 1929 a 1998, "
        "a matriz da Wikipédia, com o 3º placar das tabelas de resultados da RSSSF de 1992/93 a 1996/97 e com a "
        "rodada, a data e os autores das rodadas da RSSSF em 1997/98 e 1998 (casar_rsssf). 1992 sai das tabelas "
        "de resultados da RSSSF (liga_1992), com os jogos levados dos grupos regionais para os torneios finais e "
        "a classificação pelas tabelas desses torneios (D-74). Desde 1999, o ogol, conferido com a matriz da "
        "Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto; 2020 e 2021 em fases pelas tabelas da "
        "RSSSF (liga_playoffs). 2 pontos até 1993/94, 3 desde 1994/95.",
        "Correções com fonte. No ogol: jogos copiados de outra rodada em 2023 e 2026, datas trocadas em 2018 e "
        "2021, um placar de 2000, um mando de 2014 e o mesmo Levadia dos dois lados nos clássicos de 2001 e "
        "2002. W.O. pelas notas da RSSSF e da matriz em 1999, 2010, 2011, 2014 e 2021; a derrota para os dois de "
        "2009; o jogo cancelado pela covid em 2020, fora do pacote. Na matriz: um placar de 1995/96. No "
        "mata-mata: o 16-0 de 1927 (a Wikipédia em estoniano dá 16:1) e os dois jogos de 1927 dados depois aos "
        "adversários do Võitleja Narva. 1935 fica na ordem da RSSSF, porque a tabela da Wikipédia tem um erro de "
        "digitação. Não caíram (D-18): Pärnu JK 1992, Keemik e Vigri 1992/93, TVMK 1993/94, Vall e Tervis "
        "1996/97, Sadam 1998, Lantana e Lelle 1999, Levadia II 2003, Valga 2005, Merkuur 2006, TVMK 2008, "
        "Tulevik 2010, Viljandi 2012, Pärnu LM 2016, FCI Tallinn e Sillamäe 2017 e Tulevik 2021. 1939/40 pela "
        "marca da Wikipédia.",
        "Identidade 1 (23/12/2026), com dois mapas à mão aprovados. Levadia: de 2001 a 2003, o 'FC Levadia "
        "Tallinn' é o 'Levadia II' (FCI Levadia U21); o ogol já separa os dois códigos. Lelle SK: o de 1996/97 é "
        "o Pärnu Tervis, e o de 1997/98 a 1999 é o FC Lelle, pela RSSSF; o artigo do FC Lelle diz outra coisa. O "
        "'Tartu FC Merkuur' (fundado em 2013) que a Wikipédia liga em algumas temporadas é o Tartu JK Merkuur. O "
        "Tartu Kalev, o EsDAG e o DAG, links vermelhos, ficam num clube só pelo artigo da Wikipédia em estoniano "
        "(Tartu FC DAG). Os clubes do entreguerras com o nome de um clube de hoje ficam separados (ESS Kalev "
        "Tallinn, SS Tervis Pärnu, SS Kalju Nõmme, SS Kalev Pärnu). 'Flora (Tallinn)' leva a cidade por causa do "
        "Flora do Suriname.",
        "Ajustes de 26/12/2026 (parecer da revisão do lote 1). Rebaixamento (D-18): o Legion de 2022 ganhou a "
        "barragem e desistiu antes de 2023, então não caiu. O Vaprus de 2021 e de 2022 e o Tammeka de 2012 levam "
        "'rebaixado em campo, readmitido' (READMITIDOS), pelo texto da RSSSF. Trava 'pontos fora de ordem': os 7 "
        "casos do TVMK de 2008, posto em 10º pela federação, estão declarados em EXCECOES_ORDEM. Datas: os jogos "
        "de junho da primavera de 1997/98 ficavam em 1997 (o ano de início valia desde junho); agora ficam em "
        "1998. Nomes de época (D-03): saem da função comum (epocas_d03, com epocas.faixas), sem a cidade do "
        "começo do nome de exibição; 4 formas curtas ficam em EPOCAS_IGNORAR (Kalju, Paide e o 'Jalgpalliklubi' "
        "por extenso).",
    ],
    "geo-1": [
        "Base: desde 2005/06, o ogol, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da "
        "RSSSF, que dão o voto, os autores dos gols e os resultados \"awd\". As edições de 1991 a 2004/05 do "
        "ogol vêm vazias, e ele não tem 1990 nem 2016. Antes de 2005/06, e em 2016, a base é a matriz da "
        "Wikipédia, com a rodada, a data, os autores e o 3º placar das rodadas da RSSSF (casar_rsssf, de 1995/96 "
        "a 2004/05 e em 2016). Quando trocar um jogo só não basta, o casar_rsssf agora testa a fase inteira, "
        "como nos 8 jogos do grupo do título de 2003/04. De 1990 a 1995/96 entram também as matrizes da RSSSF "
        "(casar_cruzada), lidas pela coluna do cabeçalho, com \"3-0*\" como jogo não disputado e o turno único "
        "de 1991 tratado à parte. Pontos: 3 por vitória desde 1990.",
        "Formatos: 1991 em turno único. 1993/94 em grupos Leste e Oeste e depois o grupo do título e o de "
        "rebaixamento, que recomeçam do zero. 1999/2000 em grupos A e B e depois os grupos finais. De 2000/01 a "
        "2003/04 e de 2011/12 a 2013/14, 1ª fase e grupos finais. De 1999/2000 a 2003/04, cada clube leva para o "
        "grupo final a metade dos pontos da 1ª fase, arredondada para cima (METADE). Em 2000/01, as punições do "
        "Merani (o FC Tbilisi) e do Sioni saem desse bônus (PUNICAO_NO_BONUS). Em 2011/12, o grupo do título "
        "leva os jogos da 1ª fase entre os 8 clubes dele (LEVA_SO_DO_GRUPO), e o grupo misto com a Pirveli Liga "
        "fica fora. A classificação final traz a tabela publicada da última fase (D-74, ULTIMA_FASE) em 1993/94, "
        "de 1999/2000 a 2003/04 (o bônus fica em ajuste_pontos) e em 2011/12. Nessa última, a tabela é a de 28 "
        "jogos, com o Kolkheti pela linha da RSSSF, e os 4 que foram para o grupo de acesso ficam com os 22 "
        "jogos da 1ª fase. O desempate de 2003/04 e os play-offs de 2016 vêm das fichas da Wikipédia "
        "(fichas_wiki), com os autores dos gols, o estádio, o público e o árbitro. Em 2016, depois dos "
        "play-offs, os eliminados na fase de grupos vão pelos pontos por jogo (D-02 e D-247, GEO1-002), e os "
        "números somam os grupos, a final e o playoff de 3º, sem as barragens. No W.O. duplo, a derrota para os "
        "dois conta 0-3 para cada um, com os 3 gols nas tabelas, menos em 1994/95 (DOIS_SEM_GOLS); no ogol, o de "
        "2009/10 (DOIS_OGOL).",
        "Corrigido com fonte: o clube trocado no ogol, que dá o FC Rustavi de 2018, 2019 e 2026 com o código do "
        "Metalurgi e o Merani Martvili de 2011/12 a 2013/14 com o do Merani Tbilisi. Também: 4 mandos (2011/12, "
        "2012/13, 2013/14 e 2025); 3 placares e 2 datas do ogol (2005/06, 2008/09, 2009/10, 2013/14 e 2025); os "
        "7 W.O. do Zestaponi em 2014/15; e os pontos do Kolkheti em 2011/12, pela RSSSF. Na revisão de "
        "26/12/2026 entraram: os 412 mandos de 1990 a 1993/94 pela RSSSF e pela Wikipédia ru; as 13 datas do "
        "transfermarkt e da RSSSF no lugar das do ogol; os 21 W.O. com a nota \"Match awarded\" da matriz, que "
        "ficaram com \"awd\"; e o autor \"Imedadze (\" de 2000/01. Não caíram: o Liakhvi em 1990; o Mziuri, o "
        "Amirani e o Kolkheti Khobi em 1991/92; o Tskhumi em 1992/93; o Shevardeni em 1995/96; o FC Tbilisi, o "
        "Kolkheti Poti e o Tskhinvali em 2005/06; o Torpedo e o Chikhura em 2006/07; o Meskheti em 2008/09; e o "
        "Zestaponi em 2014/15. Uma trava (D-18) para o importador se alguém sair fora da zona de queda sem "
        "motivo. Em 2011/12, a zona é o grupo de acesso e rebaixamento (ZONA_QUEDA).",
        "Identidade 1 (23/12/2026): 55 clubes. O FC Rustavi fica separado do Metalurgi Rustavi, que inclui o "
        "Gorda e o Olimpi. O Merani Tbilisi (2015) leva o ano na chave. O TSU Tbilisi, link vermelho, tem a "
        "chave do nome e fica à parte do Shevardeni-1906 (D-240, 26/12/2026). O Merani-91 / Merani-Olimpi "
        "(1996/97 a 2002/03) é o FC Tbilisi, com troca de nome (D-241, 26/12/2026, pela RSSSF e pela Wikipédia "
        "ru), e o Merani Tbilisi é só o de 2006/07 e 2007/08. Os nomes de época saem do epocas.py comum "
        "(GEO1-004): Batumi, Kutaisi, Iberia, Sanavardo, Lokomotivi, Liakhvi, Spartaki Tskhinvali, Magharoeli, "
        "Merani-91 e outros. Os redirecionamentos e as exceções estão explicados em clubes_geo.py, e os apelidos "
        "de temporada da RSSSF em RSSSF_APELIDOS_T.",
        "Revisão de 26/12/2026 (parecer do lote 1 da ex-URSS: 11 achados GEO1, nenhum alto; D-240 e D-241). "
        "Fontes novas: o transfermarkt (só tem a liga desde 2017; calendários em "
        "data/coleta/geo-1/transfermarkt/) e a Wikipédia ru (páginas de temporada em "
        "data/coleta/geo-1/wikipedia_ru/). As duas vieram do cache da revisão. A ru é o 3º voto no mando de 1990 "
        "a 1993/94, e os clubes dela são casados pelos números das tabelas. O '2 contra 1' do ogol agora tenta a "
        "troca de mando antes da de placar (datas.corrigir_par); nada mudou na geo-1. O W.O. pela nota da matriz "
        "passa pelo fora_de_campo.ler. As datas da RSSSF seguem a D-228 e a D-246 (intervalos.py). A trava de "
        "ordem (testar_carga --estrito) não acusa nada. Artilheiros: a RSSSF não tem a lista da liga, e o pacote "
        "segue sem eles (D-75).",
    ],
    "nir-1": [
        "Base: o ogol desde 2003/04, conferido com a matriz da Wikipédia (trava do isr-1), com as rodadas da "
        "RSSSF (voto) e com a ESPN. Antes de 2003/04, a matriz, com a rodada e a data das rodadas da RSSSF desde "
        "1995/96 (casar_rsssf). Pontos: 2 até 1985/86 e 3 desde 1986/87. Os desempates pelo título vêm das "
        "fichas da Wikipédia, conferidas com a nilhist (desempates_wiki). Em 1905/06, o 2º jogo fica 2-2, como "
        "na ficha, e a nilhist dá 3-3; o título dividido vai em co_campeao.",
        "O split, desde 2008/09 e também em 2002/03 (liga_split), tem a fase regular de 33 rodadas e os grupos "
        "do título e de rebaixamento, com os pontos acumulados. A conferência usa a tabela final de 38 jogos; em "
        "2024/25 e 2025/26, a da Section A seguida da da Section B. conferir_split confere os jogos do split com "
        "a matriz da seção, a RSSSF e a ESPN. Os play-offs da vaga europeia saem (cada clube faz 5 jogos no "
        "split). Em 2019/20, interrompida, o Linfield foi campeão pela média e o Institute caiu.",
        "A matriz foi corrigida em quatro pontos: os rótulos trocados em 1914/15 (Glentoran e Linfield) e em "
        "1967/68 (Ards e Derry City), o link do Portadown em 1950/51 e o Ballymena de 1928/29 a 1933/34. No "
        "ogol, 9 jogos vinham com data, placar ou mando copiados de outro jogo (2006/07, 2008/09, 2015/16, "
        "2016/17, 2018/19 e 2025/26). Também no ogol: um jogo repetido de 2010/11 ficou fora, os dois W.O. de "
        "2016/17 entraram como decididos fora de campo e a derrota para os dois de 2014/15 entrou com os 3 gols "
        "contra. Não caíram: quem saiu até 1993/94 (não havia rebaixamento) e, em 2007/08, na passagem para 12 "
        "clubes, Larne, Portadown e Donegal Celtic.",
        "Hora (PE-55 e PE-57, 25/12/2026): o Coleraine x Institute de 01/11/2014 (a derrota para os dois, "
        "DERROTA_DOIS) fica com 15:00, a hora da ESPN, igual à do ogol (13:00 em Brasília). Em 2014/15 o ogol "
        "bate com a ESPN em 192 de 200 jogos. Onde o ogol e a ESPN discordam sem uma 3ª fonte, fica a ESPN: 62 "
        "jogos, a maior parte em 2008/09 e 2009/10 (o ogol bate com a ESPN em 92% e 90% dos jogos conferidos "
        "dessas temporadas) e em 2013/14 (95%). Vale conferir por amostra.",
    ],
    "lux-1": [
        "De 1910/11 a 1998/99, a base é a matriz da RSSSF (luxhist.html), lida por coleta/lux-1/rsssf_lux.py. O "
        "clube de cada coluna vem da linha que tem o \"***\" nela. A matriz da Wikipédia é a 2ª fonte do placar: "
        "nas 153 diferenças, fica a base, que fecha com as tabelas. As rodadas das páginas da RSSSF dão a data e "
        "a rodada, de 1910/11 a 1915/16 e desde 1996/97. De 1999/2000 a 2025/26, a base é a matriz da Wikipédia, "
        "com as rodadas da RSSSF e, desde 2006/07, o ogol. A casar e a resolver_placares vieram do mlt-1 e "
        "fizeram 26 trocas. As tabelas da RSSSF de cada temporada servem de conferência. São 2 pontos por "
        "vitória até 1994/95 e 3 desde 1995/96.",
        "Os W.O. da matriz da RSSSF seguem as notas dela. Os \"awd\" estão em AWD, com os gols de campo que as "
        "tabelas contam. Os \"0a3\" são forfait, com os gols do placar dado. Em 1916/17, o Fola x Jeunesse é "
        "derrota para os dois. No F91 x Käerjéng de 2010/11, fica o placar dado pela federação. Ficam fora os "
        "resultados anulados: o Sporting, o Chiers e o Sparta em 1909/10 (NOMES_1910), o Jeunesse Echternach em "
        "1910/11, o SC Differdange em 1911/12, o Stade Dudelange e o S.Vg. Esch em 1913/14, e os jogos do "
        "Sporting no mata-mata de 1914/15, anulados pelo protesto do US Hollerich. Os rótulos da matriz da RSSSF "
        "foram corrigidos em 1946/47 (US Dudelange e Progrès trocados), em 1996/97 (Aris e Avenir trocados) e na "
        "fase final de 1993/94 (rótulos deslocados). Em 1909/10, o Hollerich x National é W.O. sem gols "
        "(WO_1910).",
        "De 1987/88 a 1993/94, o grupo do título começa com a metade dos pontos da 1ª fase, sem arredondar. Os "
        "grupos de rebaixamento, com clubes da 2ª divisão, ficam fora do pacote como as barragens (decisão do "
        "Guilherme, 24/12/2026, como o grupo misto do geo-1). A classificação traz os outros clubes da 1ª "
        "divisão pela 1ª fase, com os números só dela. De 1999/2000 a 2005/06, os grupos acumulam a 1ª fase, e "
        "os dois de rebaixamento são juntados pelos pontos acumulados. A 1914/15 (cinco séries e o mata-mata do "
        "título) e a 1944/45 (Coupe de la Libération) têm a classificação do mata-mata (D-02). São 16 desempates "
        "na fase \"Desempate\": 1910/11, 1911/12 (W.O.), 1930/31, 1931/32, 1936/37 (os dois triangulares), "
        "1948/49, 1952/53, 1960/61 e 1961/62. Em 1924/25, o Spora é o campeão pela federação.",
        "Até 1914/15, não há rebaixamento em campo: em 1910/11 o Racing saiu em protesto, depois de 1912/13 os "
        "clubes escolheram a divisão, e em 1914/15 a liga foi em séries por causa da guerra. O Alliance "
        "Dudelange de 1959/60 não caiu em campo: foi uma punição disciplinar (D-18). O Aris de 1987/88 caiu na "
        "redução da liga para 10 clubes. Do ogol, saíram 2 duplicatas: a 22ª rodada de 2024/25 e a 20ª de "
        "2025/26, que repetem a 8ª e a 6ª. Da RSSSF, saiu a data de 29/04/2001 do Rodange x Rumelange. Na "
        "identidade 1, a exceção aprovada separa pelo nome o Alliance e o US Dudelange, e o Chiers e o Racing "
        "Rodange. Em 1953/54, o Red Boys estava ligado ao F91 Dudelange, e o link errado foi corrigido pelo "
        "nome; em 1959/60 e 1968/69, o \"CA Fola Esch\" é o clube de atletismo, e esses jogos ficam com o Fola "
        "Esch.",
    ],
    "mne-1": [
        "A base é o ogol em todas as temporadas, conferido com a matriz da Wikipédia pela trava do isr-1. O voto "
        "da RSSSF conta só para o jogo da mesma rodada, porque na liga de três turnos o mesmo par tem dois jogos "
        "com o mesmo mando. A RSSSF entra rodada a rodada em 18 das 20 temporadas. Vitória vale 3 pontos. Até "
        "2016/17 são 12 clubes em três turnos; desde 2017/18, 10 em quatro. 2019/20 foi abandonada depois da 31ª "
        "rodada, com o Budućnost campeão e a queda do Grbalj e do Kom, que a RSSSF e a Wikipédia registram.",
        "Os W.O. vêm das rodadas da RSSSF (wo_rsssf): 10 jogos ficam com o placar dado, o motivo e o placar de "
        "campo. Um exemplo é o Budućnost x Dečić de 2024/25, que o ogol dá 0-0 e fica 0-3. Correções no ogol: o "
        "Kom x Petrovac de 2007/08 (o W.O. foi revogado e o jogo, disputado em 28/11/2007, terminou 1-0); os 2 "
        "jogos \"SUSP\" de 2017/18, com o placar da RSSSF e da matriz; a data do Sutjeska x OFK Titograd de "
        "2018/19; e 2 jogos repetidos de 2025/26, que saíram. As barragens (\"POff\" e \"POut\") ficam de fora. "
        "O Zeta fica com 78 pontos em 2006/07, como na RSSSF. O Čelik não caiu em 2013/14: desistiu.",
        "Identidade 1 (23/12/2026): 23 clubes, um por artigo da Wikipédia. O OFK Titograd mantém a sigla e tem "
        "\"Mladost Podgorica\" como nome da época de 2006/07 a 2017/18. Os três Mladost de Podgorica ficam "
        "separados pelo código do ogol. O \"Arsenal\" das tabelas virou \"Arsenal Tivat\". Budućnost Podgorica, "
        "Sutjeska Nikšić, Zeta, Mogren, Kom, Rudar Pljevlja e Jedinstvo Bijelo Polje usam as chaves do "
        "clubes_srb.py.",
    ],
    "wal-1": [
        "A base é a matriz da Wikipédia de cada temporada. O ogol (1993/94 e desde 1999/00) e a RSSSF são "
        "casados com ela par a par, fase a fase, com as funções casar, aplicar_externo e resolver_placares "
        "copiadas do mlt-1. Da RSSSF entram as rodadas de 1998/99 a 2024/25, os jogos por data de 1995/96 (lidos "
        "por jogos_por_data) e a matriz de 1997/98 (lida por cruzada), todos com o leitor "
        "coleta/wal-1/rsssf_wal.py. O placar diferente fica com quem fecha melhor com as tabelas, o que trocou "
        "19 placares, 12 deles no Caersws de 1998/99. O mando da matriz só muda quando o ogol e a RSSSF "
        "concordam com a outra casa (5 jogos); com uma fonte só contra, fica o da matriz, com a observação. Os "
        "autores dos gols vêm da RSSSF e da ESPN. A vitória vale 3 pontos em todas as temporadas.",
        "Desde 2010/11 cada temporada tem a Primeira fase (22 rodadas) e o split em Grupo do título e Grupo de "
        "rebaixamento, com os jogos e os pontos acumulados da fase regular. A tabela da Wikipédia é a da "
        "temporada inteira, e os 6 primeiros formam o grupo do título. Em 2024/25 e 2025/26 a Wikipédia tem três "
        "tabelas, e o ogol numera as rodadas do split de 1 a 10, que o importador separa pela data. 2019/20 "
        "entra como INTERROMPIDA: os jogos do split vêm da RSSSF (a matriz não os tem), os não disputados saem e "
        "a classificação é pela média de pontos por jogo, com o Connah's Quay campeão e dois clubes rebaixados. "
        "Em 2011/12 e 2020/21 ninguém caiu.",
        "Correções com fonte. LINK_NOME devolve o Inter Cardiff de 1992/93, 1997/98 e 1998/99 ao seu artigo, "
        "porque a Wikipédia o liga ao artigo do UWIC. CORRIGE_RSSSF troca o Caernarfon pelo Carmarthen num jogo "
        "de 2003/04 e tira um jogo repetido de 2005/06. Do ogol, sai o Bala 4-0 Aberystwyth repetido em 2016/17 "
        "e fica sem data o Cefn Druids x Rhayader de 2000/01. Em 7 jogos fica a data da RSSSF onde o ogol repete "
        "a data de outra rodada. Não caíram (D-18): Ton Pentre 1996/97 (desistiu), Ebbw Vale 1997/98 (excluído e "
        "fechado), Inter Cardiff 1999/00 e Oswestry Town 2002/03 (fusões), e Rhyl 2009/10, Neath 2011/12, Port "
        "Talbot 2015/16 e Bangor City 2017/18 (sem a licença).",
        "Hora (PE-57, 25/12/2026): onde o ogol e a ESPN discordam sem uma 3ª fonte, fica a ESPN (101 jogos). De "
        "2010/11 a 2015/16, o ogol bate com a ESPN em 88% a 95% dos jogos conferidos, com algumas diferenças "
        "grandes (ex.: em 2010/11, um jogo às 14:00 no ogol e às 19:30 na ESPN); vale conferir por amostra. Os "
        "jogos casados com a ESPN (mesmo dia, par e placar) têm \"+ ESPN\" na fonte. D-228: os 9 jogos da rodada "
        "29 de 1999/00 (\"[Mar 24,25]\" na RSSSF) ficam com o dia do ogol, todos dentro do intervalo.",
        "Ajustes de 26/12/2026 (parecer da revisão do lote 1). Rebaixamento (D-18): o Haverfordwest de 1993/94 "
        "saiu por conta própria para a Welsh Division One (Wikipédia: 'Resigned'), e o Llanelli de 2012/13 (11º) "
        "foi liquidado depois de jogar todos os jogos (wal2013.html); os dois não caíram. O Afan Lido de 2012/13 "
        "leva 'rebaixado em campo, readmitido'. D-245: os 9 jogos da rodada 29 de 1999/00 ('[Mar 24,25]') ficam "
        "com o dia do ogol e 'data entre 24 e 25/03 (a página dá só o intervalo; dia do ogol)', pelo "
        "intervalos.decidir.",
    ],
    "smr-1": [
        "A base de cada fase de liga é a fonte completa (com o número de jogos das tabelas publicadas) que fecha "
        "melhor com as tabelas; no empate, a RSSSF, depois o ogol, depois a matriz da Wikipédia. Na prática: a "
        "RSSSF em quase todas as fases desde 1995/96; a matriz de 1985/86 a 1994/95 e em 2010/11 e 2011/12; o "
        "ogol em 2025/26, quando a RSSSF só tem a tabela. As outras fontes dão a data, a hora e a rodada e "
        "conferem o placar, com a trava do isr-1. Os jogos entre clubes de grupos diferentes (intergirone, "
        "1996/97 a 2017/18) ficam sem grupo e contam na tabela dos dois grupos. Os pontos são 2 por vitória até "
        "1994/95 e 3 desde 1995/96.",
        "O play-off do título vem da RSSSF. É conferido com a Wikipédia (listas, OneLegResult e as fichas, que "
        "dão a data, o estádio e o árbitro) e com o ogol, que só casa pelo mesmo placar. A eliminação dupla de "
        "1987/88 a 2017/18 fica na fase Eliminatória, com a rodada da RSSSF, e a final fica à parte. A "
        "classificação segue a D-02: primeiro os clubes do play-off, pela fase alcançada (as disputas do 3º, 5º "
        "e 7º lugar dão a ordem em 2018/19 a 2021/22), depois a última fase de liga. Os clubes da Serie A2 que "
        "jogaram o play-off (1987/88 a 1995/96) entram na classificação com uma observação. 2019/20 foi "
        "interrompida, e o Tre Fiori é o campeão declarado (o 1º do grupo 1 da 2ª fase), sem vice. Em 2022/23 e "
        "2023/24, o vice é o 2º da liga, e não o vencedor do play-off do 2º lugar que a RSSSF dá.",
        "Onde olhar primeiro: (1) os pares que a RSSSF repete com o mesmo mando. De 1996/97 a 2006/07 ficam com "
        "o mando da matriz; em 2008/09 e 2012/13 ficam os dois jogos, porque o ogol também os repete. (2) A "
        "ordem dos empatados, que segue a RSSSF pelo confronto direto em 2014/15 (grupo A), 2018/19 (grupo Q1) e "
        "2020/21. (3) A matriz de 2007/08: tem 121 placares diferentes da RSSSF, que fecha com as tabelas. (4) O "
        "mando de 5 jogos da 1ª rodada de 1985/86, que a matriz (a base) dá ao contrário da RSSSF. (5) As "
        "semifinais de 2021/22, em que o ogol dá outros mandos e as duas no mesmo dia. (6) Os pênaltis da final "
        "de 1987/88.",
        "Artilheiros (ajuste de 25/12/2026): saem do voto das fontes (PE-T2, um voto por site; `artilheiros`, "
        "com a leitura do ogol e do transfermarkt e o voto em coleta/and-1/artilheiros_fontes.py). As fontes: a "
        "Wikipédia em inglês (ficha, tabela \"Top scorers\" e a lista do artigo da liga), a italiana (\"miglior "
        "marcatore\" e \"Classifica marcatori\"), a RSSSF, o ogol (desde 2019/20) e o transfermarkt (desde "
        "2013/14). Com um site só, fica o dele: 1985/86 (Teodoro Bernardini, 16, sem o clube, só pela ficha "
        "italiana), 1990/91 e 1998/99 (pela RSSSF; em 1998/99 ela dá um artilheiro por grupo e só o sobrenome, "
        "Renzi), 2007/08 (pela italiana) e 2009/10 (pela inglesa). Onde olhar: em 2012/13, Alberto Cannini é do "
        "Tre Fiori na Wikipédia inglesa e do Juvenes/Dogana na italiana; fica Tre Fiori. Em 2021/22, Imre "
        "Badalassi tem 24 gols na inglesa e na italiana e 23 no ogol e no transfermarkt; fica o 24. Em 2025/26, "
        "Augusto Garcia Rufer e Matthias Bonetti estão empatados a 24 no ogol e no transfermarkt; as Wikipédias "
        "dão de 25 a 28, contados antes do fim. Em 1997/98, o \"Davide Vanucci\" da RSSSF é o Damiano Vannucci "
        "da lista da liga.",
        "Ajustes de 26/12/2026 (parecer da revisão do lote 1). D-247: nas temporadas com a Fase de grupos de "
        "dois grupos (de tamanhos diferentes), os que não foram ao play-off eram ordenados pela posição no "
        "grupo; agora vão por pontos por jogo, saldo por jogo e gols pró por jogo (ordem.chave_d247). Mudam "
        "posições do 5º ao 15º em 21 temporadas, sem mudar campeão nem vice. A trava 'pontos fora de ordem' tem "
        "declarada a Segunda fase de 2018/19 e 2019/20 (EXCECOES_ORDEM): a ordem é a da tabela do grupo, que "
        "começa do zero, e a coluna pontos soma a temporada. W.O. da nota da matriz (item 4): o Tre Fiori 3-0 La "
        "Fiorita de 2011/12 é 'awd', com 'em campo 0-0'.",
    ],
    "urs-1": [
        "Base: a RSSSF jogo a jogo, lida por rsssf_urs.py, só na seção da 1ª divisão. As páginas vêm em cp1252 "
        "até 1977 e em UTF-16 desde 1978. Ela é conferida com a matriz e a tabela da Wikipédia (trava do isr-1), "
        "e o ogol entra como 3ª fonte de 1970 a 1991, com a hora e o código do jogo. O ogol casa pelo par e pela "
        "data, e também pelo mando invertido, que ele troca em alguns jogos. Pontos: 3-2-1 em 1936 e 1937 e "
        "2-1-0 depois. Em 1973, pontos_empate 0 e o ponto do vencedor dos pênaltis em ajuste_pontos. De 1978 a "
        "1988, o limite de empates entra em ajuste_pontos negativo, pelo adjust_points da Wikipédia conferido "
        "com os pontos da RSSSF. A exceção é o Torpedo Kutaisi de 1983: lá fica o da RSSSF, que fecha com os "
        "jogos. Na classificação rodada a rodada, o desconto entra no empate que passa do limite.",
        "1936 e 1976 viram duas edições cada. As tabelas e as matrizes do mesmo artigo da Wikipédia são "
        "separadas pela 2ª tabela. Em 1960, 1961, 1962 e 1969, a classificação segue os grupos de colocação da "
        "2ª fase (D-02 e D-74 A). Os jogos que cada grupo leva da 1ª fase seguem a regra que reproduz o número "
        "de jogos das tabelas: nenhum em 1960; todos em 1961 e no grupo do 15º ao 20º de 1969; os jogos entre os "
        "clubes do grupo em 1962 e no grupo do 1º ao 14º de 1969. Os desempates pelo título de 1964 e 1970 e o "
        "de permanência de 1964 ficam na fase \"Desempate\".",
        "Os jogos com \"Awarded\" na RSSSF (1938, 1947 e 1961) e o \"–:+\" da matriz em 1960 (CSKA x Dinamo "
        "Kiev) ficam como W.O. sem gols, porque é assim que as tabelas os contam; os \"+:-\" de 1940 e 1976 "
        "também. A RSSSF repete o mando do par em 5 jogos (1939, 1940, 1953, 1965 e 1972), e neles fica o mando "
        "da matriz. Dois placares vêm da matriz, um em 1984 e outro em 1985, e o ogol confirma os dois. Não "
        "caíram: Dinamo Tbilisi em 1989 e Žalgiris em 1990 (saíram para as ligas nacionais) e Admiralteyets em "
        "1961 (dissolvido). O CDKA de 1936 outono voltou ao Grupo A em 1937. Em 1940, os rebaixados saem pela "
        "marca da RSSSF. Em 1991 ninguém caiu, porque as tabelas não marcam rebaixados. Identidade: em 1938, o "
        "Zenit Leningrad fica separado do Stalinets, que é o Zenit de hoje.",
        "Parecer da revisão de 26/12/2026 (URS1-001 a 012). A ordem oficial sai de ordem.ordem_oficial: quando a "
        "Wikipédia en e a RSSSF divergem, vale a dupla que concorda com a Wikipédia ru. Isso só acontece em "
        "1980: 8º Ararat, 9º SKA, 10º Dinamo Minsk, pela RSSSF e pela ru (URS1-003). A trava \"pontos fora de "
        "ordem\" fecha com --estrito. Identidade (D-230): o Volga de 1964 é \"Volga Gorky\" e o Spartak Tbilisi "
        "de 1950-1951 é \"Spartak Tbilisi (1946)\", à parte dos clubes refundados do rus-1 e do geo-1. O Dinamo "
        "Odessa de 1938-1939 continua à parte do Chornomorets (D-236 A), e o Torpedo de Gorky é \"Torpedo Nizhny "
        "Novgorod\". Nomes de época (D-03) pela epocas.py comum, com o CDKA, o CDSA e o CSK MO forçados à mão. "
        "Artilheiros só com 2 fontes (D-75): a lista da RSSSF pelo leitor comum, a tabela de medalhistas da ru e "
        "a página da en. Por isso 1938 fica com Goncharenko 20 (ru e en; a RSSSF dá Ponomarev 19) e 1962 com "
        "Mustygin 17 (ru e en; a RSSSF dá 4 empatados com 16). As páginas da ru usadas ficam em "
        "data/coleta/urs-1/wikipedia_ru/. Os rebaixados foram conferidos com a linha tracejada e a marca da "
        "RSSSF (rebaixados.notas_rsssf): nenhum caiu fora da zona. Nenhuma nota da RSSSF lida por "
        "fora_de_campo.ler ficou sem o resultado especial. As notas \"Played in\" e a do jogo anulado de 1976 "
        "estão em português.",
    ],
    "srb-1": [
        "Base: o ogol em 1999/00 e desde 2003/04, conferido com a matriz da Wikipédia (trava do isr-1) e com as "
        "rodadas da RSSSF (voto); nos outros anos, a matriz, com a rodada, a data e o 3º placar das rodadas da "
        "RSSSF (1995/96 a 2002/03: casar_rsssf). 2 pontos até 1994/95, 3 desde 1995/96.",
        "Formato IA/IB de 1993/94 a 1997/98 (liga_ia_ib): as duas ligas são a 1ª divisão; até 1995/96, outono e "
        "primavera, com o bônus (em 1993/94, o da \"Final table\"). 1998/99 parado pela OTAN, com o Partizan "
        "declarado campeão. Metade dos pontos nos grupos finais de 2015/16 a 2018/19.",
        "ogol corrigido: 3 datas da 30ª rodada (2015/16 e 2018/19) e 2 placares do play-off de 2015/16; o clube "
        "de 2 jogos (Železnik 2004/05, Budućnost Banatski Dvor 2005/06, Vojvodina num jogo de 2004/05); o 2-2 "
        "\"adiado\" de 2024/25. Não caíram: Priština 1998/99, Železnik 2004/05, os montenegrinos e o Budućnost "
        "Banatski Dvor em 2005/06, Mladost Apatin 2006/07 e Hajduk Kula 2012/13.",
        "Parecer de 26/12/2026 (D-18). Não caíram o Radnički Beograd em 2004/05 (desistiu, RSSSF) e o Mladost "
        "Lučani em 2007/08 (desistiu por problemas financeiros; o Banat, 11º, ficou com a vaga e está como "
        "\"rebaixado em campo, readmitido\"). O \"?\" do placar na nota da RSSSF (\"[4-1?]\") não tira mais a "
        "data da rodada. O Kolubara de 2022/23 continua rebaixado (punição da federação).",
    ],
    "bul-1": [
        "Base: o mata-mata pela RSSSF (bulghist.html), os clubes pelos links da Wikipédia; a liga pelo ogol "
        "desde 1999/00 e pela matriz da Wikipédia antes (com a trava do isr-1). 2 pontos até 1992/93, 3 desde "
        "1993/94; 0-0 sem ponto de 1984/85 a 1986/87.",
        "Anulados: a seleção (VSO) em 1953, o Yantra em 1993/94 e o Pirin em 2005/06 (no fim, sem números). "
        "Rebaixados pela marca da Wikipédia em 1939/40, 1948/49 e 1951; não caíram: Slavia 1950, VVS 1955, "
        "Spartak Plovdiv 1966/67, Spartak Sofia 1967/68, Yantra 1993/94, Hebar e Velbazhd 2000/01, Pirin 2005/06.",
        "Identidade 1 (22/12/2026): 137 clubes; deriva de link (Vladislav, Ticha, Chernomorets, Vidima-Rakovski, "
        "Pirin) e links vermelhos explicados em clubes_bul.py. A final de 1931/32 é um jogo só (bulg32.html e "
        "Wikipédia).",
        "Parecer de 26/12/2026. Item 4: 38 W.O. da matriz da Wikipédia com \"awd\" (1953: os 8 do Marek; "
        "1968/69: os 15 do Lokomotiv Sofia; 1969/70: os 12 do Beroe; 1997/98: 3). Item 1 (D-18): não caíram "
        "Lokomotiv Sofia e CSKA 2014/15 e Pirin 1922 2010/11 (licença negada); o Vereya 2018/19 foi expulso pela "
        "federação; o Marek 1981/82 e o Volov e o Belasitsa 1983/84 saíram fora da zona sem motivo nas fontes. "
        "Os rebaixados por punição continuam: Dunav e Chernomorets 1972/73, Spartak Pleven 1982/83, Metalurg "
        "1998/99. Nomes de época pela função comum (epocas.py): 79 entradas em 38 clubes.",
    ],
    "svn-1": [
        "Base: o ogol, conferido com a matriz da Wikipédia (com a trava do isr-1). A matriz de 2025/26 usa "
        "\"match1_\" e \"match2_\" no mesmo quadro (dois quadros na leitura); a de 1998/99 a 2003/04 lia "
        "\"1962–2004\" (nome de artigo) como placar (filtro de placar impossível).",
        "2002/03: o Korotan Prevalje excluído, só os jogos até a 11ª rodada valem (os outros n/p). 2004/05: o "
        "ogol chama o NK Ljubljana de \"IB 1975 Ljubljana\" e o Olimpija antigo de \"NK Bežigrad\"; Olimpija, "
        "Mura e Ljubljana dissolvidos no meio da temporada (não caiu).",
        "Identidade 1 (22/12/2026): Olimpija antigo (1945) e novo separados; NK Mura, ND Mura 05 e NŠ Mura "
        "separados; Maribor com o Branik; \"ND Gorica\" (já há um Gorica croata no banco).",
        "Item 1 do parecer de 26/12/2026 (D-18: só a zona e a barragem perdida são queda). Não caíram o Šmartno "
        "ob Paki em 2003/04, rebaixado administrativamente por razões financeiras (Wikipédia), e o Koper em "
        "2016/17 e o Rogaška em 2023/24, com a licença negada (RSSSF: \"Denied License\"). Intervalos (D-228, "
        "D-245, D-246) pela cópia local coleta/svn-1/intervalos.py, que usa o módulo comum.",
    ],
    "isr-1": [
        "Base: o ogol desde 1985/86 (os jogos \"0000-00-00\" ficam sem data) e a matriz da Wikipédia antes. As "
        "trocas de placar e mando pela matriz só ficam quando melhoram a conferência da temporada inteira "
        "(2000/01: a matriz troca o Maccabi Netanya e o Maccabi Petah Tikva; o ogol fecha sozinho).",
        "2024/25: o ogol repete o jogo da 17ª rodada na 4ª; a 4ª (Beitar 3-2 Maccabi Haifa, 22/10/2024) pela "
        "RSSSF.",
        "Identidade 1 (16/12/2026), um clube por artigo da Wikipédia depois dos redirecionamentos: Hakoah Amidar "
        "Ramat Gan, Hapoel Ramat Gan Givatayim, F.C. Ashdod (desde 1999) separado do Maccabi Ironi Ashdod "
        "(fundiu-se nele).",
        "Pontos 2-1-0 até 1981/82, 3-1-0 desde 1982/83; artilheiros pela RSSSF (isratops.html).",
        "Hora na ordem da PE-57 (25/12/2026): duas fontes que concordam valem contra uma; sem isso, vale a ESPN, "
        "depois o ogol. A ESPN e o ogol divergem em 29 jogos de 2016/17 a 2024/25 (14 com 1 hora de diferença, "
        "vários no domingo da troca de horário, com o ogol 1 hora depois). Fica a hora da ESPN, com a lista nas "
        "ocorrências da temporada.",
        "Parecer de 26/12/2026. Item 4: 3 W.O. de 1954/55 com \"awd\" e o placar de campo. Item 2: em 1955/56, o "
        "Beitar Tel Aviv fica com os números publicados (10-0-12, 20 pontos; Wikipédia e RSSSF). Em 2000/01 a "
        "tabela se divide depois da 33ª rodada (EXCECOES_ORDEM). Pendente com o Guilherme: 1985/86, cujo \"Grupo "
        "do título\" é a tabela depois da 29ª rodada.",
    ],
    "aze-1": [
        "1992: dois grupos e depois os grupos finais. A classificação traz os números das tabelas publicadas dos "
        "grupos finais (D-74, AZE1-004), que contam as vitórias por W.O. contra o Nicat Maştağa, retirado do "
        "grupo A (nota em cada linha); o Nicat fica no fim, sem números. 1995/96, 1998/99 e 2009/10 também usam "
        "a tabela publicada da última fase (ULTIMA_FASE, AZE1-003). 1993: dois grupos, semifinais e final; os "
        "outros pelos pontos por jogo (D-02, D-247).",
        "W.O. e jogos decididos fora de campo: \"–\" na matriz com a nota (vencedor pelas tabelas; os 2 de "
        "1993/94 pela matriz da RSSSF). Os 147 W.O. que a matriz marca só na nota (\"Walkover.\", \"Match rated "
        "as walkover\") ganham a marca awd (AZE1-006), e a célula [[Walkover|3–0]] de 2014/15 também (Sumqayıt "
        "3-0 Qarabağ, em campo 0-3). \"ANU\"/\"DA\"/\"SUSP\" no ogol levam o placar da matriz; o resultado "
        "técnico de 2025/26 (İmişli 0-3 Sumqayıt) vem da RSSSF. 2014/15: o Araz-Naxçıvan desistiu, os resultados "
        "foram anulados e ele fica no fim, sem números. 2000/01: o jogo extra pelo título, Şəmkir 1-0 Neftçi "
        "Bakı em 15/05/2001 (AZE1-007), fica fora da tabela.",
        "Identidade 1 (16/12/2026), um clube por artigo da Wikipédia depois dos redirecionamentos: Şamaxı = "
        "İnter Bakı = Keşla; FK Bakı = Dinamo Bakı; Kəpəz com o FK Gəncə; o código \"Araz FK\" do ogol é o "
        "MKT-Araz (İmişli) até 2006/07.",
        "Rebaixado só na zona de queda (D-18, AZE1-001; rebaixados.situacao_queda): a zona é a marca da "
        "Wikipédia, ou a linha da RSSSF ou o regulamento (ZONA_QUEDA). Quem saiu da liga fora da zona não caiu, "
        "com o motivo: desistências e dissoluções; 1993 Daşqın (rebaixado por finanças); 2003/04 Lokomotiv "
        "(excluído) e Xəzər Sumqayıt (dissolvido); 2004/05 Karat e Şəmkir. Quem estava na zona e jogou a "
        "seguinte foi readmitido, com o motivo: 1993 Şahdağ, 1995/96, 1996/97 U-18, 1999/00 Xəzər Universiteti, "
        "2000/01 Araz, 2004/05 MOİK, 2010/11 Simurq e 2011/12.",
        "Ordem oficial (AZE1-002; ordem.ordem_oficial): a da RSSSF e da Wikipédia ru quando as duas concordam "
        "contra a en. Valeu em 1996/97 (do 9º ao 12º) e em 2012/13 (Rəvan Bakı 8º, Xəzər Lənkəran 9º). A trava "
        "'pontos fora de ordem' não acusa nada com --estrito.",
        "Datas e rodadas do ogol (AZE1-008, AZE1-014): 43 datas trocadas onde o transfermarkt e a RSSSF "
        "concordam (datas.data_por_fontes), sem a hora do ogol, entre elas os 10 de 2023/24 e os 5 de 2017/18. "
        "Os pares de 2023/24 (Kəpəz x Qarabağ) e 2024/25 (Şamaxı x Qarabağ) estão incluídos. 2024/25 Zirə x "
        "Şamaxı: as rodadas são as da RSSSF. A troca de mando por duas fontes (corrigir_par) está ligada e não "
        "mudou nenhum jogo.",
    ],
    "ukr-1": [
        "1992: dois grupos de 10 (matriz da Wikipédia, datas do ogol), final e disputa do 3º lugar em jogo único "
        "(RSSSF, datas do ogol); do 1º ao 4º pelos dois jogos, os outros pela posição no grupo. 2021/22: "
        "interrompida na 18ª rodada (invasão russa), sem campeão e sem rebaixamento.",
        "W.O. e jogos decididos fora de campo: \"ANU\", \"DA\" e \"WO\" no ogol levam o placar da matriz (marca "
        "awd); até 2004/05, em 2015/16 (Metalurh Zaporizhzhia desistiu) e em 2019/20 (Karpaty excluído), o 3-0 "
        "sem os gols nas tabelas. 2013/14: o Arsenal Kyiv desistiu e os 14 jogos dele ficam anulados (n/p), ele "
        "no fim sem números.",
        "Identidade 1 (16/12/2026), um clube por artigo da Wikipédia depois dos redirecionamentos, com a D-230 e "
        "a D-232 por cima (26/12/2026: refundado é outro clube): Karpaty Lviv (2020), Metalist Kharkiv (2019) e "
        "Obolon Kyiv (2013, o ex-Obolon-Brovar, desde 2023/24) têm chave própria. Os dois Kryvbas ficam juntos "
        "(as duas Wikipédias têm um artigo só). Metalist e Metalist 1925 ficam separados (este hoje se chama FC "
        "Kharkiv), e o FC Kharkiv de 2005 a 2009 fica à parte; Dnipro e Dnipro-1, separados.",
        "Rebaixado só na zona de queda (D-18; UKR1-001/002), pela linha da RSSSF e pela marca da Wikipédia. Não "
        "caiu: falência (Oleksandriya 2003), expulsão (Kryvbas 2013), a anexação da Crimeia (Sevastopol 2014), "
        "falta de licença (Metalist e Hoverla 2016), desistência (Olimpik 2021), fusões (Metalurh Donetsk 2015, "
        "Veres 2018), desistências e exclusões (Metalurh Zaporizhzhia 2016, Karpaty 2020, Dnipro-1 2024, Rukh "
        "2026) e a guerra (Desna e Mariupol, 2022). Rebaixados em campo e readmitidos, com o motivo: Veres e "
        "Zorya (1992/93, rebaixamento cancelado), Metalurh Zaporizhzhia (2002/03 e 2012/13), Hoverla (2012/13) e "
        "Mynai (2020/21).",
        "Decisões fora de campo depois do jogo (TRIBUNAL): o Metalist 4-0 Karpaty de 2007/08 foi anulado (FFU "
        "09/08/2010, CAS 02/08/2013) e vira derrota para os dois, como na tabela da Wikipédia uk (as tabelas en "
        "e RSSSF contam o 4-0); o Zorya x Dnipro de 2012/13, 3-2 em campo, fica W.O. 3-0 (o Dnipro escalou 8 "
        "estrangeiros). Em 2005/06, o jogo extra pelo título (14/05/2006, Kryvyi Rih, Shakhtar 2-1 Dynamo na "
        "prorrogação) entra numa fase Desempate, fora da classificação.",
        "Datas (UKR1-005 e UKR1-008; datas_fontes.py): quando o transfermarkt e a RSSSF (a data própria do jogo "
        "nas rodadas) concordam contra o ogol, fica a data delas, sem a hora do ogol: 211 jogos, 98 com 2 dias "
        "ou mais e 113 com 1 dia. Os 14 anulados do Arsenal (2013/14) ficam com a data do transfermarkt. O "
        "casamento é pelo par e pelo placar (sem o mando quando uma fonte o troca) e só vale para o jogo único; "
        "o calendário do tm é a cópia, reduzida, das páginas da revisão UKR1.",
    ],
    "cro-1": [
        "Identidade pelos links da Wikipédia: HAŠK Građanski, Croatia Zagreb e Dinamo Zagreb são um clube; "
        "Varteks = Varaždin (1931-2015), separado do Varaždin (2012); Istra (antigo) separado do Istra 1961 (NK "
        "Pula, Pula 1856); Vukovar '91 separado do Vukovar 1991; Radnik Velika Gorica separado do Gorica (2009). "
        "O código 12437 do ogol (\"Pomorac\") é o Primorac Stobreč em 1993/94 e 1994/95.",
        "1995/96: a 2ª fase da liga A entra inteira (grupo do título e play-off da liga A), com os dois clubes "
        "da liga B que a jogaram (Hrvatski Dragovoljac e Suhopolje) só com esses jogos; a liga B fica de fora. "
        "Classificação: o grupo do título, depois o play-off; a tabela da última fase (D-74): os números só dos "
        "jogos do grupo e os pontos levados da fase regular em ajuste_pontos (positivo), também em 1997/98 e "
        "1998/99. O mando do Dinamo x Cibalia de 1995/96 segue a liga (D-80).",
        "Placar ou mando do ogol trocados pelo da RSSSF quando a matriz da Wikipédia concorda com ela e as "
        "tabelas não fecham pior (2008/09, 2014/15, 2016/17, 2017/18, 2018/19); W.O. pela RSSSF com o placar "
        "dado pela federação (2013/14 Dinamo x Hajduk 3-0, abandonado com 1-0).",
        "2011/12: o Varaždin, excluído depois de não jogar duas partidas, fica como rebaixado (foi mandado à "
        "liga do condado), com os 30 jogos (os 8 que faltavam ficaram 3-0 para os adversários), como a tabela da "
        "RSSSF; a da Wikipédia dá a ele só os 24 jogados. A tabela oficial (24 j, 2-3-19, 16-52) fica na "
        "observação da linha (D-79).",
        "Achados da revisão de 16/12 (CRO1-001 a CRO1-012, corrigidos em 24/12/2026), com as fontes novas: o "
        "site da liga (hnl.hr), o transfermarkt, a lista oficial de artilheiros da federação (HNS) e a Wikipédia "
        "croata. Os empates de 2005/06 e de 2009/10 a 2011/12 seguem a ordem oficial da hnl.hr (confronto "
        "direto, CRO1-002); a rodada de 12 jogos vem do transfermarkt (CORRIGE_RODADA); os nomes dos artilheiros "
        "têm os acentos da Wikipédia (grafia()).",
        "D-228 (intervalo de datas, regra do Guilherme de 25/12/2026): nenhum caso. As datas são as do ogol (o "
        "dia exato), menos as trocadas pelo transfermarkt e pelo site da liga, que também dão o dia exato. Nas "
        "37 páginas da RSSSF não há cabeçalho de vários dias (o \"[Aug 26, in Novo Selo Rok]\" da kroa03 é um "
        "dia só, com o local). O leitor da RSSSF, que lia \"[Nov 15,16]\" como o 1º dia, passa a ler o "
        "intervalo; se o dia do ogol cair fora dele, a observação do jogo diz.",
    ],
    "tur-1": [
        "Kayseri: o Kayserispor de 1966 a 2004 está como Kayseri Erciyesspor (troca de nomes de 2004, como na "
        "Wikipédia); o ogol e boa parte da imprensa contam a história no Kayserispor de hoje.",
        "Parecer de 26/12/2026, item 1 (D-18 d): o Samsunspor 1988/89 (19º) não foi rebaixado. A federação o "
        "poupou depois do acidente com o ônibus do clube em 20/01/1989, e os 18 jogos restantes valeram 3-0 para "
        "os adversários. O motivo está na observação.",
    ],
    "ger-1": [
        "Regra D-228 (25/12/2026), intervalo de datas: nenhum jogo da 1ª divisão. Os intervalos da RSSSF estão "
        "na 2. Bundesliga 1999/2000 (duit00) e no DFB-Pokal (duit97); nas eras antigas (duit1903 a duit1944 e "
        "duithist4763) toda data de jogo é de um dia só.",
        "Parecer de 26/12/2026: D-247 em 1938/39, 1939/40 e 1940/41 (fase de grupos com grupos de 3 e de 4): "
        "quem parou nos grupos segue pelos pontos por jogo, não pela posição no grupo. Nas outras temporadas com "
        "grupos do mesmo tamanho segue a posição no grupo. Item 2: 1954/55, 1957/58, 1958/59 e 1961/62 são "
        "exceções declaradas da trava de ordem: a ordem é a do grupo da fase final, e os pontos da linha somam a "
        "eliminatória. Item 1: o Hertha 1964/65 segue rebaixado (licença cassada por pagamentos irregulares); "
        "Karlsruhe e Schalke ficam 'rebaixado em campo e readmitido', porque a liga passou a 18 clubes.",
    ],
    "esp-1": [
        "Regra D-228 (25/12/2026), intervalo de datas: nenhum jogo da 1ª divisão. Os intervalos estão nos "
        "playoffs da Segunda B e na Copa del Rey (span01, span02) e no torneio de qualificação de 1929, que não "
        "está no pacote.",
    ],
    "fra-1": [
        "Regra D-228 (25/12/2026), intervalo de datas: nenhum jogo da 1ª divisão. Os intervalos das páginas da "
        "RSSSF (fran01, fran02, fran98) são da Division 2 e das copas, e o importador não lê data de jogo da "
        "RSSSF; as datas são do engsoccerdata, ogol, football-data e ESPN, com o dia exato.",
        "Parecer de 26/12/2026, item 1 (D-18; desistência não é queda): Colmar 1948/49 (11º) e Rouen 1969/70 "
        "(12º) renunciaram ao status profissional e ficam sem 'rebaixado', com 'não caiu: ...' (nota da tabela "
        "da Wikipédia). O PSG 1971/72 segue rebaixado, para a Division 3 depois da separação do Paris FC. "
        "Ajaccio e Valenciennes 1969/70 ficam 'rebaixado em campo e readmitido' (a D1 passou a 20 clubes).",
    ],
    "por-1": [
        "D-228 (intervalo de datas): nenhum caso. As datas são as do ogol, todas de dia exato, ou as das "
        "correções; as páginas da RSSSF (port00-port2026) não dão datas ao pacote e não têm intervalo de datas "
        "nos jogos da liga.",
        "PT-020 (25/12/2026): árbitro de 0 para 10.840 jogos e público de 4.542 para 10.292, pelas fichas do "
        "transfermarkt de 1989/90 a 2025/26 (10.864 fichas, casadas pelo par mandante x visitante com o placar "
        "conferido). 111 fichas com a data a mais de 1 dia da do pacote ficam anotadas no relatório (65 em "
        "1990/91), e vale a data do pacote.",
    ],
    "bel-1": [
        "Parecer de 26/12/2026: no play-off do título de 2010/11, o Standard sai com 25 pontos de partida e 51 "
        "no fim, empatado com o Genk (RSSSF belg2011: 51 [25]). A Wikipédia escreve 24,5 e o leitor lia 0; antes "
        "ele tinha 26 pontos. O Standard segue em 2º: o meio ponto do arredondamento sai no desempate "
        "(PONTO_PARTIDA). Item 1, observações: Turnhout 1963/64 (excluído por corrupção), RWD Molenbeek 2001/02 "
        "(10º, rebaixado sem a licença profissional), Eendracht Aalst 2001/02 (também sem licença) e KSK Beveren "
        "2001/02 (rebaixado em campo e readmitido).",
    ],
}

# rótulo de cada dicionário de decisões dos importadores
DICIONARIOS = {
    "CORRECOES": "Placares corrigidos",
    "TRIBUNAL": "Resultados decididos fora de campo",
    "CAMPO": "Jogos sem placar na base em que valeu o placar de campo",
    "ACRESCIMOS": "Jogos que faltavam na base e foram acrescentados",
    "INVERTIDOS": "Mando de campo corrigido",
    "DATAS": "Datas corrigidas",
    "GOLS_ARTILHEIRO": "Gols de artilheiro corrigidos",
    "NAO_REBAIXADOS": "Fora da temporada seguinte sem ter sido rebaixado",
    "NAO_REELEITOS": "Não reeleitos (sem rebaixamento na época)",
    "REBAIXADOS_EXTRA": "Rebaixados que a regra geral não pega",
    "FORCAR_OGOL": "Temporadas montadas pelo calendário do ogol",
    "INTERROMPIDAS": "Temporadas interrompidas",
    "SEM_REBAIXAMENTO": "Temporadas sem rebaixamento",
    "LIGUILLA": "Liguilla / jogos extras fora da tabela",
    "WIKI_TROCADA": "Wikipédia com linhas trocadas",
    "OGOL_WIKI": "Ogol x Wikipédia",
    "WIKI_GOLS": "Gols da Wikipédia",
    "DECLASSADOS": "Declassados para o último lugar fora de campo",
    "ORDEM_RSSSF": "Temporadas com a ordem oficial da RSSSF",
    "READMITIDOS": "Rebaixados em campo e readmitidos",
    "SUSPENSOS": "Jogos suspensos e completados em outro dia",
    "GOLS_MANUAIS": "Autores dos gols pela ficha do BDFutbol (a ESPN não fecha)",
    "NOTA_ARTILHEIRO": "Artilheiros com divergência entre fontes anotada",
    "FUSOES": "Fora da temporada seguinte por fusão",
    "ADMINISTRATIVOS": "Rebaixamentos fora de campo (observação na classificação)",
    "IGNORAR_AJUSTE": "Ajustes da Wikipédia que não são punição",
    "NAO_PUNIR": "Punições que só a RSSSF traz e não se confirmam",
    "ORDEM_PELO_CRITERIO": "Ordem pelo critério de desempate da época",
    "ARTILHEIROS_EXTRA": "Artilheiros empatados que a RSSSF não lista",
    "NOMES_ARTILHEIRO": "Nomes de artilheiros acertados",
    "GOLS_ARTILHEIRO": "Gols de artilheiro corrigidos",
    "PUNICOES": "Punições que nenhuma tabela usada traz",
    "FORA_DE_CAMPO": "Rebaixamentos fora de campo e casos especiais (observação da edição)",
    "ORDEM_FIXA": "Posições fixadas por decisão de tribunal",
    "AJUSTES": "Ajustes de pontos que valem hoje",
    "OBS_CLASSIF": "Observações na classificação final",
    "ORDEM_RSSSF": "Temporadas com a ordem oficial da RSSSF",
    "ORDEM_ITWIKI": "Ordem entre empatados pela Wikipédia it (classifica avulsa)",
    "NOMES_ESPN": "Nomes de jogadores da ESPN acertados",
    "NOTAS_MATRIZ": "Células da matriz da RSSSF com nota (placar dado na nota)",
    "DERROTA_DOIS_OGOL": "Jogos que valeram derrota para os dois",
    "DECIDIDOS": "Jogos decididos fora de campo, com o placar oficial dado à mão",
    "EXPLICACOES": "Divergências entre fontes já explicadas",
    "EXCLUIDOS": "Clubes excluídos no meio da temporada (jogos anulados)",
    "DESEMPATES": "Desempates pelo título fora da tabela",
    "TABELA_OFICIAL": "Classificação pelos números da tabela publicada (punição só para um lado)",
    "DADOS_FORA": "Jogos dados pela federação (o ogol traz o placar; marcados awd)",
    "SEM_TITULO": "Edições sem título oficial",
    "PONTOS_2_1_0": "Edições com 2 pontos por vitória, 1 por empate e 0 por derrota",
}

CAMPOS_COBERTURA = [("data", "data"), ("hora", "hora"), ("rodada", "rodada"), ("estadio", "estádio"), ("publico", "público"),
                    ("arbitro", "árbitro")]


def punicoes_da_edicao(obs: str | None) -> list[tuple[str, str]]:
    """As punições da observação da edição: "punições: Standard Liège -3 pontos; Genoa -18 pontos" -> [(clube, "-3")]."""
    m = re.search(r"punições: (.*)", obs or "")
    res = []
    for parte in (m.group(1).split("; ") if m else []):
        x = re.fullmatch(r"(.+?) ([-+]\d+) pontos?", parte.strip())
        if not x:
            break
        res.append((x.group(1), x.group(2)))
    return res


def ler(slug: str, nome: str) -> list[dict]:
    arq = RAIZ / "data" / "coleta" / slug / "pacote" / f"{nome}.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def importador(slug: str):
    """Carrega coleta/<slug>/importar.py sem rodar (os importadores têm o mesmo nome de módulo: limpa entre um e outro)."""
    # sai também todo módulo carregado da pasta de uma liga (and-1 e fin-1 têm, cada um, o seu artilheiros_fontes.py)
    pastas = {str((RAIZ / "coleta" / s).resolve()).lower() for s in LIGAS}
    for m in [m for m, mod in list(sys.modules.items()) if m in ("importar", "edicoes") or m.startswith("rsssf_")
              or str(Path(getattr(mod, "__file__", None) or "").resolve().parent).lower() in pastas]:
        del sys.modules[m]
    sys.path[:] = [p for p in sys.path if not p.replace("\\", "/").rstrip("/").split("/")[-1] in LIGAS]
    sys.path.insert(0, str(RAIZ / "coleta" / slug))
    sys.path.insert(1, str(AQUI))
    return importlib.import_module("importar")


def pct(a: int, b: int) -> str:
    return "—" if not b else f"{100 * a / b:.0f}%"


def texto_valor(v) -> str:
    """Valor de um dicionário de decisões: o motivo (texto mais longo) e os números/rótulos curtos antes."""
    if isinstance(v, str):
        return v
    if isinstance(v, (tuple, list)):
        textos = [x for x in v if isinstance(x, str)]
        motivo = max(textos, key=len) if textos else ""
        outros = [str(x) for x in v if x is not None and not (isinstance(x, str) and x == motivo)]
        return (f"[{', '.join(outros)}] " if outros else "") + motivo
    if isinstance(v, list):
        return "; ".join(map(str, v))
    return str(v)


ROTULO_TEMPORADA = None   # temporada() do importador da liga em curso (a Turquia chama a de 1959 de "1959")


def texto_chave(k) -> str:
    """(1994, "Benfica", "Sporting") -> "1994/95 · Benfica · Sporting": o ano de início vira a temporada."""
    partes = list(k) if isinstance(k, tuple) else [k]
    if partes and isinstance(partes[0], int) and 1850 < partes[0] < 2100:
        partes[0] = ROTULO_TEMPORADA(partes[0]) if ROTULO_TEMPORADA else f"{partes[0]}/{str(partes[0] + 1)[-2:]}"
    return " · ".join(str(x) for x in partes)


def decada(t: str) -> str:
    return f"{t[:3]}0s"


def ficha(slug: str) -> tuple[str, dict]:
    global ROTULO_TEMPORADA
    imp = importador(slug)
    ROTULO_TEMPORADA = getattr(imp, "temporada", None)
    comp = json.loads((RAIZ / "data" / "coleta" / slug / "pacote" / "competicao.json").read_text(encoding="utf-8"))
    ed, part, gols, cart = ler(slug, "edicoes"), ler(slug, "partidas"), ler(slug, "gols"), ler(slug, "cartoes")
    # a era antiga vem depois no arquivo: a primeira e a última temporada saem do ano, não da ordem das linhas
    por_ano = sorted(ed, key=lambda e: e["temporada"][:4])
    primeira, ultima = por_ano[0]["temporada"], por_ano[-1]["temporada"]
    clf, fases, art, conf = ler(slug, "classificacao_final"), ler(slug, "fases"), ler(slug, "artilheiros"), ler(slug, "conferencia")
    est, clubes, pub = ler(slug, "estatisticas"), ler(slug, "clubes"), ler(slug, "tabelas_publicadas")
    rod = ler(slug, "classificacao_rodada")
    temporada_de = {p["id"]: p["temporada"] for p in part}
    gols_por_t = Counter(temporada_de.get(g["partida_id"]) for g in gols)
    cart_por_t = Counter(temporada_de.get(c["partida_id"]) for c in cart)
    est_jogos = {e["partida_id"] for e in est}
    total_gols = sum(int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0) for p in part)

    out = [f"# {comp['nome']} (`{slug}`) — documentação", "",
           f"Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/{slug}/pacote/` e do "
           f"importador `coleta/{slug}/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, "
           f"está em `docs/coleta/{slug}.md`.", ""]

    # ---- 1. visão geral
    out += ["## 1. O que temos", "",
            f"- **Edições:** {len(ed)}, de {primeira} a {ultima}.",
            f"- **Jogos:** {len(part)}; **gols:** {total_gols}; **gols com autor:** {len(gols)} ({pct(len(gols), total_gols)}); "
            f"**cartões:** {len(cart)}; **jogos com estatísticas** (chutes, faltas, escanteios): {len(est_jogos)}.",
            f"- **Clubes:** {len(clubes)}; **artilheiros:** {len({a['temporada'] for a in art})} temporadas com artilheiro "
            f"({len(art)} linhas, com empates).",
            f"- **Classificação final:** {len({c['temporada'] for c in clf})} temporadas; **rodada a rodada:** "
            f"{len({r['temporada'] for r in rod})} temporadas.",
            f"- **Tabelas publicadas guardadas para conferência:** {len(pub)} linhas, de "
            f"{len({(p['temporada'], p['fonte']) for p in pub})} tabelas.",
            f"- **Observação da competição:** {comp.get('observacao') or '—'}", ""]

    # ---- 2. fontes e regras (do relatório da importação)
    rel = (RAIZ / "docs" / "coleta" / f"{slug}.md").read_text(encoding="utf-8")
    fontes = re.search(r"\*\*Fontes:\*\*\s*\n(.*?)\n\s*\n", rel, re.S)
    regras = re.search(r"\*\*Regras:\*\*\s*(.*?)\n\s*\n", rel, re.S)
    desempate = re.search(r"\*\*Desempate:\*\*\s*(.*?)\n\s*\n", rel, re.S)
    out += ["## 2. Fontes e regras", "", "**Fontes:**", "", fontes.group(1).strip() if fontes else "- (ver relatório)", "",
            "**Regras da importação:** " + (regras.group(1).strip() if regras else "(ver relatório)"), ""]
    if desempate:
        out += ["**Desempate:** " + desempate.group(1).strip(), ""]

    # ---- 3. conferência
    ok = sum(int(c["tabelas_conferidas"] or 0) for c in conf)
    div = sum(int(c["tabelas_divergentes"] or 0) for c in conf)
    sem_ok = [c["temporada"] for c in conf if int(c["tabelas_conferidas"] or 0) == 0]
    com_div = [c["temporada"] for c in conf if int(c["tabelas_divergentes"] or 0) > 0]
    incompletas = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
                   if c["jogos_esperados"] and c["jogos"] != c["jogos_esperados"]]
    out += ["## 3. Conferência", "",
            f"- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): {ok} tabelas fecham com os jogos e {div} "
            f"divergem (divergência sempre explicada no relatório).",
            f"- Temporadas em que nenhuma tabela publicada fecha: {', '.join(sem_ok) or 'nenhuma'}.",
            f"- Temporadas com alguma tabela divergente: {', '.join(com_div) or 'nenhuma'}.",
            f"- Temporadas com número de jogos diferente do turno e returno completo: {', '.join(incompletas) or 'nenhuma'}.", ""]

    # ---- 4. cobertura por década
    por_dec = defaultdict(list)
    for p in part:
        por_dec[decada(p["temporada"])].append(p)
    gols_dec, cart_dec, golsaut_dec, est_dec = Counter(), Counter(), Counter(), Counter()
    for p in part:
        gols_dec[decada(p["temporada"])] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        if p["id"] in est_jogos:
            est_dec[decada(p["temporada"])] += 1
    for t, n in gols_por_t.items():
        if t:
            golsaut_dec[decada(t)] += n
    for t, n in cart_por_t.items():
        if t:
            cart_dec[decada(t)] += n
    cab = "| Década | Jogos | " + " | ".join(r for _, r in CAMPOS_COBERTURA) + " | estatísticas | gols c/ autor | cartões/jogo |"
    out += ["## 4. Cobertura de cada campo, por década", "",
            "Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).", "", cab,
            "|" + "---|" * (len(CAMPOS_COBERTURA) + 5)]
    for d in sorted(por_dec):
        ps = por_dec[d]
        cel = [pct(sum(1 for p in ps if p[c]), len(ps)) for c, _ in CAMPOS_COBERTURA]
        out.append(f"| {d} | {len(ps)} | " + " | ".join(cel) + f" | {pct(est_dec[d], len(ps))} | {pct(golsaut_dec[d], gols_dec[d])} | "
                   f"{cart_dec[d] / len(ps):.1f} |")
    out.append("")

    # ---- 5. formato ao longo do tempo
    def faixas(chave_fn):
        res, atual = [], None
        for e in ed:
            v = chave_fn(e)
            if atual and atual[0] == v:
                atual[2] = e["temporada"]
            else:
                atual = [v, e["temporada"], e["temporada"]]
                res.append(atual)
        return res
    out += ["## 5. Formato do campeonato ao longo do tempo", "", "**Número de clubes:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v} clubes" for v, a, b in faixas(lambda e: e["num_clubes"])]
    out += ["", "**Pontos por vitória:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(lambda e: e["pontos_vitoria"])]
    out += ["", "**Nome oficial:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(lambda e: e["nome_oficial"])]
    multi = defaultdict(list)
    for f in fases:
        multi[f["temporada"]].append(f)
    especiais = {t: fs for t, fs in multi.items() if len(fs) > 1 or fs[0]["tipo"] != "liga"}
    out += ["", "**Temporadas com mais de uma fase ou fora dos pontos corridos:**", ""]
    out += [f"- {t}: " + "; ".join(f"{f['fase']} ({f['tipo']}, {f['formato_serie']})" for f in fs) for t, fs in especiais.items()] \
        or ["- nenhuma"]
    crit = Counter(f["criterio"] for f in fases if f["criterio"])
    out += ["", "**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):", ""]
    out += [f"- {c}: {n} temporadas" for c, n in crit.most_common()]
    obs = [(e["temporada"], e["observacao"]) for e in ed if e["observacao"]]
    out += ["", "**Observações das edições** (formato, punições, casos especiais):", ""]
    out += [f"- {t}: {o}" for t, o in obs] or ["- nenhuma"]
    out.append("")

    # ---- 6. campeões e rebaixados
    # títulos só das edições oficiais (oficial vazio ou "sim"; TUR1-013), como o painel; as não oficiais à parte
    camp = Counter(e["campeao"] for e in ed if e["campeao"] and e.get("oficial") != "não")
    nao_oficiais = Counter(e["campeao"] for e in ed if e["campeao"] and e.get("oficial") == "não")
    sem_campeao = [e["temporada"] for e in ed if not e["campeao"] and e.get("oficial") != "não"]
    reb = Counter(c["clube"] for c in clf if c["situacao"] == "rebaixado")
    # as punições que o importador lista na observação da edição ("punições: Clube -3 pontos; ..."), não o ajuste_pontos,
    # que soma os pontos de partida dos play-offs, os bônus e os ajustes das tabelas publicadas (BEL1-006)
    puni = [(e["temporada"], c, a) for e in ed for c, a in punicoes_da_edicao(e["observacao"])]
    out += ["## 6. Campeões, rebaixados e punições", "", "**Títulos:**", ""]
    out += [f"- {c}: {n}" for c, n in camp.most_common()]
    if sem_campeao:
        out += [f"- Sem campeão: {', '.join(sem_campeao)}"]
    if nao_oficiais:
        out += [f"- Vencedores das edições não oficiais (fora da contagem): "
                + ", ".join(f"{c} {n}" for c, n in nao_oficiais.most_common())]
    out += ["", f"**Rebaixamentos:** {sum(reb.values())} no total; quem mais caiu: "
            + ", ".join(f"{c} ({n})" for c, n in reb.most_common(5)) + ".", "",
            "**Punições em pontos:**", ""]
    out += [f"- {t}: {c} {a}" for t, c, a in puni] or ["- nenhuma"]
    out.append("")

    # ---- 7. correções e decisões
    out += ["## 7. Correções e decisões (com o motivo)", "",
            f"Registradas em `coleta/{slug}/importar.py`; cada uma também aparece no relatório, na temporada.", ""]
    achou = False
    for nome, rotulo in DICIONARIOS.items():
        v = getattr(imp, nome, None)
        if not v or isinstance(v, re.Pattern):   # (FORA_DE_CAMPO também é o nome de uma regex em vários importadores)
            continue
        achou = True
        out += [f"### {rotulo} (`{nome}`)", ""]
        if isinstance(v, dict):
            for k, x in v.items():
                if isinstance(x, list) and all(isinstance(i, str) for i in x):
                    out += [f"- **{texto_chave(k)}:** " + " / ".join(x)]
                else:
                    out += [f"- **{texto_chave(k)}:** {texto_valor(x)}"]
        elif isinstance(v, (set, frozenset, list, tuple, range)):
            out += [f"- {', '.join(map(str, sorted(v)))}"]
        else:
            out += [f"- {v}"]
        out.append("")
    if not achou:
        out += ["- nenhuma", ""]

    # ---- 8. limites e pendências
    m = re.search(r"## O que não deu para coletar\s*\n(.*?)(?:\n## |\Z)", rel, re.S)
    out += ["## 8. O que não deu para coletar", "", (m.group(1).strip() if m else "- (ver relatório)"), "",
            "## 9. Pendências", ""]
    out += [f"- {p}" for p in PENDENCIAS.get(slug, [])] or ["- nenhuma em aberto na coleta."]
    out += ["", "**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.", ""]
    out += [f"- {p}" for p in LIMITES.get(slug, [])] or ["- nenhum"]
    if REVISAO.get(slug):
        out += ["", "**Com o agente de revisão:** decisões da coleta que ele confere.", ""]
        out += [f"- {p}" for p in REVISAO[slug]]
    out += ["", "## 10. Arquivos", "",
            f"- Código: `coleta/{slug}/` (`edicoes.py`, `baixar.py`, `importar.py`" + (", leitor da RSSSF" if list((RAIZ / 'coleta' / slug).glob('rsssf_*.py')) else "")
            + f"); cadastro dos clubes em `coleta/comum-europa/clubes_{slug[:3]}.py`.",
            f"- Fontes baixadas: `data/coleta/{slug}/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-{slug}/`.",
            f"- Pacote: `data/coleta/{slug}/pacote/`; relatório: `docs/coleta/{slug}.md`.",
            f"- Refazer do zero: `python coleta/{slug}/baixar.py ...` (ver o docstring), `python coleta/{slug}/importar.py`, "
            f"`python coleta/comum-europa/testar_carga.py {slug} <pasta temporária>` e `python coleta/comum-europa/documentar.py`.", ""]
    resumo = {"slug": slug, "nome": comp["nome"], "edicoes": len(ed), "de": primeira, "ate": ultima,
              "jogos": len(part), "gols_autor": len(gols), "cartoes": len(cart), "clubes": len(clubes), "tabelas_ok": ok,
              "tabelas_div": div, "pendencias": len(PENDENCIAS.get(slug, []))}
    return "\n".join(out) + "\n", resumo


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    SAIDA.mkdir(exist_ok=True)
    resumos = []
    for slug in LIGAS:
        txt, r = ficha(slug)
        (SAIDA / f"{slug}.md").write_text(txt, encoding="utf-8")
        resumos.append(r)
        print(f"{slug}: {r['edicoes']} edições, {r['jogos']} jogos", flush=True)
    idx = ["# Coleta Europa — documentação", "",
           "Gerado por `python coleta/comum-europa/documentar.py`. Uma ficha por liga, com tudo o que o pacote tem, a "
           "cobertura de cada campo década a década, o formato do campeonato ao longo do tempo, campeões, punições, todas "
           "as correções e decisões com o motivo, o que não deu para coletar e as pendências.", "",
           "Regras de trabalho, ordem das pendências e como fazer uma liga nova: `coleta/comum-europa/COMECE-AQUI.md`. "
           "Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-europa.md`. Achados da revisão: "
           "`docs/revisao/achados.csv` (`quem_corrige` = `coleta-europa`).", "",
           "| Liga | Temporadas | Jogos | Gols c/ autor | Cartões | Clubes | Tabelas ok / div. | Pendências | Ficha |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in resumos:
        idx.append(f"| {r['nome']} | {r['edicoes']} ({r['de']}–{r['ate']}) | {r['jogos']} | {r['gols_autor']} | {r['cartoes']} | "
                   f"{r['clubes']} | {r['tabelas_ok']} / {r['tabelas_div']} | {r['pendencias']} | [{r['slug']}]({r['slug']}.md) |")
    idx += ["", "## Pendências de todas as ligas", ""]
    abertas = [f"- **{slug}:** {p}" for slug in LIGAS for p in PENDENCIAS.get(slug, [])]
    idx += abertas or ["Nenhuma em aberto na coleta (rodada de 24/11/2026). O que sobrou está abaixo."]
    idx += ["", "## Limites de fonte (fechados)", "", "Nenhuma fonte em lote tem o dado; só volta com uma fonte nova.", ""]
    idx += [f"- **{slug}:** {p}" for slug in LIGAS for p in LIMITES.get(slug, [])]
    idx += ["", "## Com o agente de revisão", "", "Decisões da coleta que a revisão confere.", ""]
    idx += [f"- **{slug}:** {p}" for slug in LIGAS for p in REVISAO.get(slug, [])]
    idx += ["", "## Próximas ligas", "",
            "- Na ordem do ranking de coeficientes da UEFA (foto de 24/11/2026), da mais bem colocada à menos: a tabela "
            "está em `COMECE-AQUI.md`, seção 3. Prontas desde a nova ordem: Grécia (`gre-1`), Tchéquia (`cze-1`), "
            "Tchecoslováquia (`tch-1`), Polônia (`pol-1`), Noruega (`nor-1`) e Dinamarca (`den-1`), Chipre (`cyp-1`), Suíça "
            "(`sui-1`) e Áustria (`aut-1`); a próxima é a Hungria. Uma por vez, com o escopo antes.", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
