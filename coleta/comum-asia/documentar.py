"""Gera a documentação completa da coleta Ásia em coleta/comum-asia/documentacao/.

Uma ficha por competição (<slug>.md) e o índice (README.md). Tudo sai do que existe de fato:
- do pacote (data/coleta/<slug>/pacote/): o que cada campo cobre, década a década; formato do campeonato ao longo do
  tempo; campeões, vices, rebaixados e ajustes de pontos; artilheiros; conferência com as tabelas publicadas;
- do código (coleta/<slug>/): como as edições foram definidas (docstring de edicoes.py), identidade dos clubes (docstring
  de clubes_<pais>.py) e todas as correções e decisões com o motivo (explicacoes.py: EXTRAS, CONSERTA_TEXTO, CORRIGE,
  TABELAS_FORA, EXPLICACOES);
- do relatório da importação (docs/coleta/<slug>.md): fontes, regras e o que ficou de fora;
- dos achados da revisão (docs/revisao/achados.csv, quem_corrige = coleta-asia) ainda abertos;
- de PENDENCIAS, abaixo: o que falta, mantido à mão.

Rode depois de cada importação ou correção: python coleta/comum-asia/documentar.py
"""
from __future__ import annotations

import ast
import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SAIDA = AQUI / "documentacao"
LIGAS: list[str] = ["jpn-1", "kor-1", "ksa-1", "uae-1", "irn-1", "qat-1", "tha-1", "mas-1", "aus-1", "uzb-1", "chn-1", "irq-1", "jor-1", "vie-1", "sgp-1", "idn-1", "cam-1", "oma-1", "kuw-1", "bhr-1", "tkm-1", "hkg-1", "lib-1", "ind-1", "kgz-1", "tjk-1", "ban-1", "phi-1", "tpe-1", "syr-1", "mya-1", "mng-1", "bhu-1", "prk-1", "mdv-1", "ple-1", "bru-1", "lao-1", "mac-1", "afg-1", "nep-1", "tls-1", "sri-1", "yem-1", "pak-1", "gum-1", "nmi-1"]              # slugs prontos, na ordem da coleta (jpn-1, kor-1, ...)
PAIS: dict[str, str] = {"jpn-1": "jpn", "kor-1": "kor", "ksa-1": "ksa", "uae-1": "uae", "irn-1": "irn", "qat-1": "qat", "tha-1": "tha", "mas-1": "mas", "aus-1": "aus", "uzb-1": "uzb", "chn-1": "chn", "irq-1": "irq", "jor-1": "jor", "vie-1": "vie", "sgp-1": "sgp", "idn-1": "idn", "cam-1": "cam", "oma-1": "oma", "kuw-1": "kuw", "bhr-1": "bhr", "tkm-1": "tkm", "hkg-1": "hkg", "lib-1": "lib", "ind-1": "ind", "kgz-1": "kgz", "tjk-1": "tjk", "ban-1": "ban", "phi-1": "phi", "tpe-1": "tpe", "syr-1": "syr", "mya-1": "mya", "mng-1": "mng", "bhu-1": "bhu", "prk-1": "prk", "mdv-1": "mdv", "ple-1": "ple", "bru-1": "bru", "lao-1": "lao", "mac-1": "mac", "afg-1": "afg", "nep-1": "nep", "tls-1": "tls", "sri-1": "sri", "yem-1": "yem", "pak-1": "pak", "gum-1": "gum", "nmi-1": "nmi"}  # slug -> sufixo do clubes_<pais>.py

# o que falta em cada competição (manter à mão; os achados abertos da revisão entram sozinhos; a ordem geral está em
# COMECE-AQUI.md)
PENDENCIAS: dict[str, list[str]] = {
    "jpn-1": [
        "JSL (1965 a 1991/92): os jogos vêm da tabela de confrontos da RSSSF, sem data, rodada nem autores dos gols "
        "(menos 1988/89, com rodada e data). A Wikipédia ja e en só traz a tabela final, os artilheiros e as assistências "
        "(procurado em 25/12/2026). Fonte que resolveria: o livro oficial 'Nihon Soccer League Zenshi' (1993) ou jornais "
        "da época.",
        "1966, 1971 e 1973: a tabela de confrontos da RSSSF não fecha com a tabela final por 1 a 4 gols num confronto (há "
        "duas células possíveis; explicado na edição). A Wikipédia ja confirma a tabela final, mas não tem os placares. "
        "Só o livro oficial da JSL ou jornais da época resolveriam.",
        "1977 e 1979: em 38 empates (21 em 1977 e 17 em 1979) a página não diz quem ganhou a disputa de pênaltis, e as "
        "vitórias e derrotas nos pênaltis da tabela final permitem mais de uma resposta. Nos 25 decididos pela tabela "
        "(1978 inteiro), falta o placar da disputa. Fonte que resolveria: o livro oficial da JSL ou jornais da época.",
        "J1: de 1993 a 2005 a ESPN não tem lances, e de 2006 a 2015 marca pouquíssimos pênaltis. Por isso os pênaltis "
        "desses anos seguem quase todos como 'normal', e 280 gols contra seguem sem o nome (188 de 1993 a 2005, 92 de "
        "2006 a 2018). De 2016 em diante faltam só os jogos em que a lista de gols da ESPN não fecha com a da J.League (0 "
        "a 19 por ano). Fonte que resolveria: a página de cada jogo no ogol (marca pênalti e o autor do gol contra; tem "
        "1993-1996 e 2004-2025, uns 8 mil jogos, não baixados) ou no transfermarkt.",
    ],
    "kor-1": [
        "150 estrangeiros de antes de 2013 seguem com o nome romanizado do hangul (aproximação; a maioria só com cartões, "
        "ou sem artigo em inglês na Wikipédia em coreano). Lista no relatório. Fonte que resolveria: a página de jogador "
        "do site da K League (não achei a chamada de dados) ou a súmula com os cartões.",
        "958 jogos de antes de 2013 sem rodada (o portal não dá; a rodada sai da ordem dos jogos de cada clube quando os "
        "dois batem); classificacao_rodada só de 2013 em diante. A Wikipédia em coreano tem a rodada do calendário de "
        "1984 a 2012, mas ela difere da rodada por ordem em 647 jogos: falta decidir qual regra vale.",
        "Estádios: nome traduzido por regra do hangul do portal (cidade + tipo: 월드컵 World Cup Stadium, 종합 Sports "
        "Complex...); cidade dos jogos em branco (o portal só dá o estádio; dá para fazer uma tabela estádio -> cidade "
        "com os 85 estádios, mas falta decidir os nomes antigos de cidade: Masan, Jinhae, Iri, Chungmu). O Sangmu de 1985 "
        "fica sem cidade (time do Exército, sem sede).",
    ],
    "ksa-1": [
        "1957/58 a 1973/74 (His Majesty's League): só campeão, vice e, quando a RSSSF tem o mesmo par, o jogo da final da "
        "Copa do Rei; sem os outros jogos nem a data. 1968/69 sem a final (o par oficial não está na lista da RSSSF). "
        "Fonte que resolveria: o relatório oficial da federação (2025), que não está publicado em detalhe; a Wikipédia en "
        "da Copa do Rei não tem as datas (procurado em 25/12/2026).",
        "Sem os jogos da fase de liga em 1977/78-1979/80, 1981/82, 1984/85, 1985/86 e 1987/88-1996/97 (a RSSSF só tem a "
        "tabela; o ogol só tem jogos de 1999/00 em diante; o transfermarkt também só a partir de 1999/00; as páginas da "
        "temporada na Wikipédia en e ar não têm a matriz de resultados); 1977/78-1981/82 com tabela só de jogos e pontos, "
        "1985/86 só a ordem. Fonte que resolveria: os jornais da época (Arab News, citado pela RSSSF) ou o arquivo antigo "
        "do Kooora.",
        "Autores dos gols: RSSSF (1974/75-2005/06, com falhas: 1997/98 sem nenhum, 2003/04 66%), transfermarkt "
        "(2006/07-2021/22: completo em 8 temporadas; 2006/07 81 de 132 jogos, 2007/08 91 de 132, 2012/13 164, 2013/14 "
        "155, 2014/15 178, 2016/17 181 e 2017/18 178 de 182, 2020/21 239 de 240: a página da rodada não tem todos os "
        "autores) e ESPN (2022/23-2025/26). Sem cartões de 2006/07 a 2021/22: a página da rodada do transfermarkt só "
        "mostra os vermelhos; os amarelos estão no relatório de cada jogo (spielbericht, cerca de 3.000 páginas) ou no "
        "FBref.",
        "Placares diferentes entre a RSSSF e o ogol, sem terceira fonte, em 1999/00 (4), 2000/01 (Al-Qadsiah x Sadous, "
        "awd), 2001/02 (1), 2002/03 (1) e 2005/06 (2). Fica a fonte dos jogos do ano, conferida com a tabela da RSSSF: o "
        "transfermarkt cobre esses anos só em parte, e onde cobre (1999/00 Al-Tai x Al-Hilal, 2005/06 Al-Hazem x "
        "Al-Ittihad) a tabela da RSSSF fecha com o placar que ficou. 1997/98 e 2003/04: diferenças de 1 gol entre os "
        "jogos e a tabela da RSSSF (Al-Najma x Al-Ettifaq e Al-Ahli x Al-Taawoun em 1997/98; Al-Tai x Al-Shabab e "
        "Al-Khaleej x Al-Riyadh em 2003/04), sem fonte de jogos para desempatar.",
        "Datas: 41 jogos sem data. São as 13 finais da Copa do Rei de 1957/58 a 1973/74, os 4 jogos do playoff de "
        "1981/82, as 4 semifinais de 1991/92 (a Wikipédia en dá datas, mas com mando e ordem diferentes dos da RSSSF), 16 "
        "jogos da liga de 1997/98 sem data na RSSSF e 4 de 2004/05 (o ogol põe dois jogos do Al-Ansar e dois do Ohod no "
        "mesmo dia, e o transfermarkt não tem esses jogos). Os jogos do 3º lugar de 1992/93 e 1993/94 só estão na "
        "Wikipédia en e ficaram fora.",
    ],
    "uae-1": [
        "21 temporadas sem jogos (1974/75-1992/93, menos 1989/90, e 1994/95-1996/97): a RSSSF só tem a tabela, e em "
        "1975/76-1982/83, 1984/85, 1986/87 e 1990/91 nem a página. O ogol só tem jogos de 2006/07 em diante e o "
        "transfermarkt de 2010/11. A Wikipédia ar tem só fichas, algumas com tabela sem fonte. Nessas, só campeão e vice "
        "ou a tabela. Fonte que resolveria: o arquivo da federação ou da UAE Pro League, ou jornais da época (procurado "
        "em 25/12: RSSSF, ogol, Wikipédia ar e en, transfermarkt, Kooora; FBref e worldfootball bloqueados).",
        "2004/05: a RSSSF tem 160 dos 182 jogos; o ogol, o transfermarkt e o site oficial não têm o ano, e a Wikipédia só "
        "a tabela. A tabela não é conferida (procurado em 25/12).",
        "Autores dos gols só de 1997/98 a 2005/06 (RSSSF) e de 2010/11 em diante (transfermarkt até 2017/18, site oficial "
        "depois). Faltam 2006/07 a 2009/10: o transfermarkt não tem esses anos e o site oficial tem a página vazia. "
        "Faltam também 15 jogos de 2010/11-2025/26 em que os gols não somam o placar. Cartões só de 2018/19 em diante "
        "(156 jogos sem, por cartão sem clube); estádio só de 2020/21 em diante. Sem público (o site oficial esconde). O "
        "artilheiro da soma difere da Wikipédia en em 6 temporadas (anotado). Fonte que resolveria: o arquivo da liga ou "
        "o Kooora antigo para 2006/07-2009/10.",
        "2009/10 Shabab Al-Ahli x Al-Wahda de Abu Dhabi: o site oficial e a RSSSF põem o 3-1 em casa do Al-Wahda "
        "(28/09/2009) e o 2-1 em casa do Shabab Al-Ahli; o ogol e a matriz da Wikipédia en, o contrário. Fica o do ogol, "
        "a tabela é a mesma; sem 3ª fonte. 2011/12 Al-Ain x Ajman: o ogol e o site põem o Al-Ain em casa nos dois turnos, "
        "e só a matriz da Wikipédia en dá o outro mando.",
    ],
    "irn-1": [
        "1973/74-1997/98 (17 temporadas) sem os jogos da fase de liga: a RSSSF só tem a tabela, e as matrizes da "
        "Wikipédia fa de 1974/75 a 1978/79 (jornal Ettela'at) não fecham com a tabela (1 a 9 gols em vários clubes). A "
        "tabela de 1978/79 não tem os gols. Em 1994/95, Zob Ahan e Nassaji continuam sem V-E-D: as Wikipédias dão 6-11-5 "
        "ao Zob Ahan (23 pontos, contra 24 na RSSSF) e discordam no Nassaji. Nos anos de grupos (1970/71, 1971/72, "
        "1989/90, 1992/93, 1994/95) só há jogos do mata-mata. Fonte que resolveria: o arquivo da federação iraniana ou os "
        "jornais da época (Keyhan Varzeshi, Ettela'at).",
        "2010/11 e 2011/12: os jogos (ogol, transfermarkt e Wikipédias en e fa) fecham com as tabelas da en, e o gol de "
        "diferença de 2 clubes por temporada é da tabela da RSSSF, que fica na classificação. 1998/99: a tabela oficial "
        "não fecha com os resultados, que a Wikipédia en confirma. 2001/02: Paykan 1-0 Saipa nas rodadas 2 e 15, com o "
        "mesmo mando; a en dá Saipa 0-1 Paykan, mas não diz qual dos dois jogos é.",
        "Autores dos gols só onde a RSSSF tem até 2005/06 (2002/03 com 11%, 1998/99 sem nenhum, 1999/00 e 2000/01 em "
        "parte). De 2006/07 em diante vêm das fichas do transfermarkt e do ogol (uma fonte por jogo), e faltam cerca de "
        "20 jogos (os que nenhuma ficha soma). Sem cartões. Sem público de 2001/02 em diante: as fichas do transfermarkt "
        "em data/cache/tm-ficha-irn-1/ têm os dois ('sb-karten', 'Attendance'), mas só dos jogos com gol; falta escrever "
        "o leitor e baixar os 0-0. Artilheiro de 2018/19 e de 2025/26 sem conferência com a Wikipédia en.",
    ],
    "qat-1": [
        "Só o campeão em 26 edições (1963/64 a 1978/79, 1980/81 a 1982/83, 1985/86 a 1990/91, 1992/93, 1994/95): a RSSSF "
        "não tem a página da temporada. 1979/80 só com o jogo de desempate do título; 1993/94 só com os dois primeiros. "
        "Sem os jogos também em 1983/84, 1984/85, 1991/92, 1995/96 e 1997/98, e 1996/97 com 4 rodadas. Procurado em "
        "25/12/2026, sem achar: Wikipédia en e ar, ogol, transfermarkt (desde 2011/12), qsl.qa (desde 2008/09), qfa.qa e "
        "Kooora. Em 2010/11, 5 datas ficaram as do ogol (jogo adiado ou o mesmo clube em dois jogos no mesmo dia no "
        "qsl.qa), com a do qsl.qa na observação.",
        "Mando não confiável onde a RSSSF repete o mandante nos dois jogos do par (2001/02, 2002/03, 2003/04, 2006/07 e 1 "
        "confronto em outros anos; muitos clubes dividem estádio). 2003/04: 1 gol a mais do Al-Sadd contra o Al-Khor nos "
        "jogos da RSSSF (a tabela e a Wikipédia en dão 1 a menos). Nenhuma outra fonte tem os jogos desses anos "
        "(procurado em 25/12/2026: Wikipédia en e ar, ogol, transfermarkt, qsl.qa, qfa.qa).",
        "Autores dos gols de 2006/07 a 2010/11 e de 1996/97 (16 dos 42) só onde a RSSSF tem. O transfermarkt começa em "
        "2011/12. O \"Match Summary\" do qsl.qa (2008/09 em diante) é um PDF por jogo, 132 por temporada, e não foi "
        "baixado. De 2011/12 em diante faltam os autores de 24 jogos (84 gols), em que o transfermarkt não soma o placar. "
        "Sem cartões: o transfermarkt só tem os vermelhos. Sem artilheiro em 1973/74, 1976/77, 1977/78 e 1979/80 (só a "
        "Wikipédia, ou a RSSSF sem os gols). Também sem artilheiro em 1991/92, 1993/94 e 1997/98 (a RSSSF e a Wikipédia "
        "discordam entre si) e em 2006/07 e 2007/08 (só a Wikipédia).",
    ],
    "tha-1": [
        "Sem os jogos em 1997 e 1998 (só a tabela) e jogos incompletos em 1996/97 (43 \"known results\" e a fase final) e "
        "1999 (primeiras rodadas): nenhuma fonte achada tem esses jogos. A RSSSF não tem, o Soccerway começa em 2000, o "
        "transfermarkt em 2013, o site oficial em 2019, e o site antigo da federação (fat.or.th/web/tpl1996.php a "
        "tpl1999.php, no archive.org) só tem a tabela. Fonte que resolveria: um arquivo de jornal desses anos (Siam "
        "Sport, Siamrath).",
        "A tabela de 1996/97 não fecha em nenhuma fonte. A RSSSF repete na linha do Air Force United os números do Royal "
        "Thai Army. Ficam os da Wikipédia en e da th (48-35), iguais aos da tabela da federação "
        "(fat.or.th/web/tpl1996.php), que também não fecha (834 gols marcados e 840 sofridos; THA1-018). Fonte que "
        "resolveria: os jogos da temporada.",
        "Sem autores dos gols de 1996/97 a 2012 (só os poucos jogos da RSSSF) e em 10 jogos de 2014 a 2021/22, em que o "
        "transfermarkt não soma o placar. Sem cartões, sem estádio antes de 2019 e sem público antes de 2013. Fontes que "
        "resolveriam, uma página por jogo: as fichas do ogol (2009 a 2012, cerca de 1.100 jogos, com os autores); o feed "
        "de detalhe do Soccerway (2000 a 2012); a ficha (spielbericht) do transfermarkt para os cartões de 2013 em diante "
        "(cerca de 3.300 jogos).",
    ],
    "mas-1": [
        "Sem os jogos de 1982 a 1986, 1988 e 1990 a 1993: a RSSSF só tem as tabelas, e o arquivo dimos (1986, 1988, 1990 "
        "a 1992) não fecha com a tabela da RSSSF e fica fora (D-98). 1994, 1995 e 1996 com parte dos jogos; 1982 só com "
        "os 3 primeiros; 1991 só com os pontos. 2011 tem 69 jogos sem data (rodadas 1 a 10: as matrizes da Wikipédia não "
        "têm data, e o Soccerway só tem as rodadas 7 e 11 a 26). Fonte que resolveria: o arquivo da FAM (fam.org.my), o "
        "New Straits Times (arquivo) ou o Utusan.",
        "Os mandos repetidos de 1997 e 1998 (4 pares, MAS1-018) só têm a RSSSF. Fonte que resolveria: um arquivo de "
        "jornal da época (New Straits Times, Utusan) ou da federação do Brunei. O artilheiro de 2023 vem da soma dos "
        "autores do transfermarkt (22); a Wikipédia ms dá 23.",
        "Sem autores de 1982 a 2008 fora dos jogos da RSSSF que os têm, e de 2010, 2011, 2013, 2014 e 2015 (o "
        "transfermarkt não tem o \"Course of play\" antes de 2016, e a Wikipédia ms só tem as caixas de 2009, 2012 e 2016 "
        "em diante; a de 2015 só tem 36, com sobrenomes); 2009 com 514 de 544. Sem cartões (o transfermarkt por rodada só "
        "tem as expulsões) e sem estádio (as caixas da ms escrevem o mesmo estádio de vários jeitos). Fonte que "
        "resolveria: o site da Malaysian Football League (malaysianfootballleague.com) ou o FBref.",
    ],
    "aus-1": [
        "Sem os jogos da fase regular de 1986, e 1987 só em parte. 1986: a tabela refeita com o ozfootball não fecha em 6 "
        "clubes, e falta um APIA Leichhardt x Canterbury-Marrickville. 1987: falta 1 gol pró do Marconi e 1 contra do "
        "Footscray, que a RSSSF, a Wikipédia e a tabela do ozfootball dão e os jogos não. A D-124 só aceita as que "
        "fecham. 161 jogos sem data, com \"data entre ...\" (D-228): 1994/95 129 (a página do ozfootball só dá os dias da "
        "rodada), 1999/00 3 e 2000/01 29 (rodada de vários dias da RSSSF). Fonte que resolveria: o arquivo da Football "
        "Australia ou os jornais (o Trove pede chave na API).",
        "Sem 3ª fonte: as datas do ogol de 1977 a 1982 que o ozfootball dá diferentes (AUS1-019), o mando de 6 jogos "
        "(AUS1-020) e o Morwell x South Melbourne de 1995/96, que a página dá antes da rodada 1. Os artigos de temporada "
        "dos clubes na Wikipédia en copiam o ozfootball e não servem. Fonte que resolveria: os jornais da época (Trove, "
        "com chave da API).",
        "Hora: de 2009/10 em diante, a do ogol na hora local do mandante (AUS1-013). Antes disso e onde o ogol não tem, "
        "só onde a ESPN bate com o ogol ou com o transfermarkt. Ficam sem hora 263 jogos da A-League: 2005/06 17, 2006/07 "
        "22, 2007/08 44, 2008/09 65, 2020/21 e 2021/22 26 cada (jogos fora de casa da covid) e alguns outros. A NSL não "
        "tem hora (nenhuma fonte).",
        "Autores dos gols: faltam 1977 a 1983, 1986 e 1987 (nenhuma fonte além do ozfootball, que não tem as listas "
        "nessas páginas ou não fecha). Faltam também os jogos em que a lista do ozfootball não soma o placar: 1997/98 90 "
        "gols, 2000/01 121, 1985 63 e outros poucos. Na A-League faltam 164 gols (2006/07 21, 2008/09 14...). Cartões e "
        "estádio só na A-League (ESPN); na NSL sem fonte. Fonte que resolveria: os jornais (Trove) para a NSL.",
    ],
    "uzb-1": [
        "314 jogos sem data: 90 da matriz da Wikipédia ru (1996 3, 1997 64, 1999 1, 2000 10, 2001 12; D-136) e 224 das "
        "rodadas de vários dias da RSSSF (1997 89, 1998 135; \"data entre ...\", D-228). Em 2000 ficam 5 diferenças de 1 "
        "gol entre a tabela da RSSSF e os jogos. O pfl.uz só começa em 2016, o transfermarkt em 2007 e o ogol em 2008. O "
        "Sport-Express não publica a liga, e o wildstat e o fbref bloqueiam (403). Falta um arquivo de jornal uzbeque da "
        "época.",
        "Sem a hora dos jogos. A do ogol não é a hora local e saiu (UZB1-020, decisão do Guilherme de 24/12). O site da "
        "liga (pfl.uz) tem a hora de 2018 a 2026, mas só cerca de 85% bate com as páginas dos clubes na Wikipédia en "
        "(conferir_hora.py), e há horas de lançamento em 2020. Espera a decisão do Guilherme.",
        "Sem 3ª fonte: os placares de 3 jogos em que a RSSSF e a ru divergem (UZB1-016: 1994 Pakhtakor x Neftchi, 2002 "
        "Mash'al x Zarafshon e Nasaf x Traktor) e a ordem da RSSSF nos empates sem o regulamento da época (UZB1-017). A "
        "Wikipédia en não tem a matriz desses anos, o transfermarkt e o pfl.uz não cobrem e o Sport-Express não publica a "
        "liga.",
        "Autores dos gols ainda faltam de 1994, 1995, 1997, 1998 e 2001 (nenhum), de 2003 (90 de 779), de partes de 1996, "
        "1999, 2000 e 2002, de 71 gols de 2016 (o transfermarkt tem 0-0 provisório em 14 jogos) e da 2ª fase de 2018 (o "
        "transfermarkt só tem a 1ª fase). Sem cartões e estádio antes de 2018: o pfl.uz só tem 2018 a 2026, com só 16 "
        "jogos de 2018, e 2016 vazio. Fonte que resolveria: o FBref (403) ou um arquivo de jornal.",
    ],
    "chn-1": [
        "De 1951 a 1992 faltam jogos: 1955, 1957, 1958, 1964 a 1966, 1978 a 1987 e 1989 a 1992. Os quadros do zuqiuziliao "
        "não fecham com a RSSSF ou não existem, e os de ida e volta (1978, 1989, 1991, 1992) fecham, mas não dizem o "
        "mando. Faltam também os autores dos gols do zuqiuziliao, que estão nas células sem o lado. A classificação de "
        "1953 continua só com o pódio. As de 1961 (do 10º em diante), 1976 e 1983 não existem como ranking nacional: o "
        "zuqiuziliao também só dá a posição em cada sede. Divergências que não apliquei: 1953 (vice, ver a proposta) e "
        "1955, onde o zuqiuziliao põe o East China SI em 5º (1:0 no desempate) e a RSSSF põe o North East SI (1-1 e 1-0 "
        "na repetição). Fonte que resolveria: o arquivo da CFA ou o Zhongguo Zuqiu Yundongshi.",
        "Autores dos gols: de 1994 a 2000 há poucos lances no transfermarkt (só 51 a 87 gols com autor por temporada). De "
        "2002 a 2005 o transfermarkt não tem os jogos. Em 2008 faltam 96 gols, e em 2020 faltam os 48 jogos da segunda "
        "fase (o transfermarkt só tem a primeira). Os artilheiros de 1994 a 2000, 2008 e 2020 ficam sem soma. Cartões: o "
        "transfermarkt só mostra os vermelhos, e ficaram fora (como no ksa-1). Estádio: sem fonte. Fonte que resolveria: "
        "o site da CSL (csl-china.com, fora do ar), o sina.com.cn ou o FBref.",
    ],
    "irq-1": [
        "Temporadas em fases (parte 2): 1988/89 sem os resultados de três dos quatro grupos regionais (só o de Bagdá; a "
        "Wikipédia en e a ar só listam os classificados e os rebaixados); 2003/04 abandonada na primeira fase; 2004/05, "
        "Al-Kut x Al-Minaa (grupo 4) com o Al-Kut em casa nos dois jogos, como na RSSSF (a matriz da Wikipédia não tem o "
        "par).",
        "Diferença de 1 gol entre os jogos e a tabela da RSSSF em 2004/05 (Karbala e Al-Sinaa, grupo 2) que nenhuma fonte "
        "resolve (a matriz da Wikipédia en de 2004/05 diverge da RSSSF em muitos jogos; a ar não tem matriz).",
        "Muitos jogos sem data: os que só a tabela de confrontos da RSSSF tem (1980/81 a 1999/00), os da matriz da "
        "Wikipédia em 2011/12, 1974/75 inteira (a RSSSF não dá as datas), 2 de 1989/90 (\"date ?\") e os 396 sob cabeçalho "
        "de vários dias (D-228: 1975/76 12, 1991/92 370, 2004/05 14). O kooora.com antigo saiu do ar (o endereço leva ao "
        "site novo) e o site da federação não responde.",
        "1991/92: os jogos da lista da RSSSF não fecham a tabela dela (22 pontos de erro em 8 clubes; a própria RSSSF "
        "avisa que o mando nem sempre segue a ordem; a matriz da Wikipédia en e a ar, do mesmo arquivo, ficam mais "
        "longe); 1992/93: cinco clubes saíram depois da rodada 46 e os que entraram ficaram com a campanha deles (sem "
        "linha na classificação para os que saíram).",
        "Autores dos gols só nos jogos da RSSSF que os têm (até 2010/11, em parte) e nos do transfermarkt de 2023/24 em "
        "diante (2023/24 só 20 gols; 2024/25 847 de 866; 2025/26 868 de 904); de 2011/12 a 2022/23 quase nada (o "
        "transfermarkt tem as rodadas desde 2018/19, mas sem os gols até 2022/23); sem cartões e estádio.",
    ],
    "jor-1": [
        "Só o campeão de 1944 a 1966 (nenhuma fonte tem as tabelas) e em 1992/93 e 1994/95 (as tabelas das Wikipédias en "
        "e ar estão sem fonte e a de 1993/94 contradiz a RSSSF); 1993/94 só com os dois primeiros; 1970 a 1979, 1991/92, "
        "1995/96, 1996/97 e 1997 só com a tabela (sem os jogos); 2010/11 com 103 dos 110 jogos (Soccerway; faltam os 7 "
        "primeiros, que a página não mostra: pela tabela da RSSSF cada um teria um placar só, mas é dedução, sem fonte). "
        "Fonte que resolveria: o arquivo da federação jordaniana (JFA) ou o kooora (2007/08 em diante, só pelo "
        "aplicativo).",
        "Jogos de 1980 a 1990 sem data (só a tabela de confrontos da RSSSF); 2011/12, 31 jogos sem data: os das rodadas 1 "
        "a 5, que a página do Soccerway não mostra, e os dois Al-Ramtha x Al-Jazeera de Amman (o Soccerway dá os dois com "
        "o Al-Ramtha em casa e 1-0, em 26/11/2011 e 03/05/2012: não dá para saber qual é qual).",
        "Diferenças da tabela da RSSSF com os jogos dela (1984: Al-Nasr e Ain Karem; 1998: Shabab Al-Hussein, 13 jogos "
        "com 3-4-5), sem outra fonte (o Soccerway e o kooora só têm de 2004/05 e 2007/08 em diante; os artigos ar não têm "
        "a tabela).",
        "Identidade sem fonte depois das pesquisas de 24 e 25/12/2026 (onde se procurou está na docstring do "
        "clubes_jor.py): Shabab Al-Ordon; Al-Qadisiya (Amman, 1968).",
    ],
    "vie-1": [
        "1980 a 1996 com pouco, mas o PDF da VFF (vff.org.vn/uploads/docs/<ano>.pdf) já está baixado, com o texto em "
        "data/coleta/vie-1/vff/ e o leitor em coleta/vie-1/vff.py. Já entraram 3 grupos (1987 B, 1987 grupo 3, 1989 B: "
        "123 jogos). Os outros grupos de 1986, 1987, 1989 e 1996 (cerca de 450 jogos) não fecham por linhas que o PDF "
        "parte em duas ou por placares sem par: dá para consertar um a um em vff.CONSERTA (o \"python coleta/vie-1/vff.py "
        "<ano>\" mostra as diferenças). Em 1993/94 e 1995 há jogos no PDF, mas a Wikipédia só tem a ordem: dá para "
        "conferir com a tabela do próprio PDF. 1990 e 1992 só com as posições, também no PDF. Em 1991 o PDF está "
        "incompleto, como o Vietnamnet. 1980 a 1985: falta comparar os jogos do PDF com os da RSSSF (as tabelas agregadas "
        "de 1982/83, 1984 e 1985 não fecham) e procurar datas nele.",
        "1997: An Giang e Lâm Đồng não fecham a tabela da Wikipédia com os jogos do PDF da VFF (um resultado; a tabela do "
        "próprio PDF dá outros números aos dois). 115 jogos de 1997 sem data (o PDF só dá a rodada). 2011 e 2012 sem os "
        "jogos na RSSSF: os do ogol, conferidos com a matriz da Wikipédia. Fonte que resolveria: bongdaplus ou vnexpress "
        "da época.",
        "Diferenças de 1 gol entre a tabela da RSSSF e os jogos em 2003 (Ngân hàng Đông Á; a Wikipédia vi discorda em 6 "
        "placares, e nenhum fecha a tabela) e em 2012 (4 clubes; a tabela da Wikipédia vi é igual à da RSSSF, e os jogos "
        "do ogol batem com a matriz da en). 2008, o SLNA com 3 gols contra a mais na tabela da RSSSF (punição; a vi e os "
        "jogos dão 46-35). Autores: faltam 2001/02, 2008, 2010 a 2016 e parte de 2009, 2017 (352 de 530) e 2018 (185 de "
        "541); em 1997, 1998, 1999/00, 2000/01 e 2003, só os jogos da Wikipédia vi. O transfermarkt só tem os gols de "
        "2017 em diante. Fonte que resolveria: os relatórios da VPF (vpf.vn) ou da imprensa (bongdaplus, vnexpress).",
    ],
    "sgp-1": [
        "1975, 1977, 1978, 1980, 1981, 1988 e 1990 seguem só com o campeão (e o vice, quando há). Há tabelas do GIFFA "
        "para esses anos (em data/coleta/sgp-1/giffa/tabelas.json), mas não fecham. 1975: GP 419 x GC 425. 1977: 23 "
        "empates, V 79 x D 78, um clube com os pontos errados. 1978: GP 351 x GC 345. 1980: GP 334 x GC 330. 1981: a "
        "tabela não é a final. 1990: o SAFSA com 15 jogos em 14, V 46 x D 47. 1988 fecha, mas traz um vice novo (espera o "
        "Guilherme). O Straits Times no NewspaperSG resolveria; ele barra a leitura automática.",
        "2003: o Singapore Armed Forces x Tampines Rovers adiado (\"p-p\", 13/08) não tem placar na RSSSF (pela tabela, "
        "1-3). O transfermarkt só tem a 1ª rodada de 2003 e a Wikipédia não tem a matriz. O Straits Times de agosto a "
        "outubro de 2003 (NewspaperSG, que barra a leitura automática) resolveria.",
        "Faltam autores em: 2007 (271 de 619; o transfermarkt da saison 2006 não tem o 'Course of play'); 2013 e 2014 na "
        "2ª fase (o transfermarkt só tem a fase regular); 1996 a 2001 (o transfermarkt não tem; a RSSSF só tem parte de "
        "1999); 2003 e 2004, onde faltam 12 gols cada. Sem cartões: o transfermarkt só mostra os vermelhos. Os boletins "
        "da spl.sg (Web Archive) dariam os cartões e o resto.",
    ],
    "idn-1": [
        "Galatama: a RSSSF só tem a tabela final de 1982/83, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990 e 1992/93. De "
        "1980/82 tem só os 34 jogos do Cahaya Kita; de 1983/84, só os participantes dos grupos e o mata-mata. A Wikipédia "
        "em indonésio só tem tabelas: as dos grupos de 1983/84 (da monografia de Erik Destiawan, 2010) não fecham no "
        "Wilayah Barat e no Grupo A, e a monografia não tem resultados. Resolveriam os jornais da época (Pikiran Rakyat, "
        "Kompas) ou um anuário da PSSI.",
        "Liga Indonesia: sem os jogos das primeiras fases de 1993/94, 1995/96, 1996/97 e 1997/98 (só as tabelas dos "
        "grupos). A Wikipédia em indonésio (artigos Divisi Utama), o transfermarkt (saisons vazias) e o ogol não têm os "
        "jogos; o site da PT Liga Indonesia no Internet Archive só tem de 2008 em diante. Resolveriam os jornais da época "
        "(Kompas, Pikiran Rakyat) ou o arquivo da PT Liga Indonesia.",
        "1999/00: 10 clubes com 1 gol de diferença entre os jogos e a tabela da RSSSF. A tabela é igual nas Wikipédias em "
        "inglês e em indonésio, nenhuma das duas tem os jogos, e só a RSSSF tem a lista. Os mandos repetidos de 1990/92 e "
        "de 1994/95 e as datas duplicadas de 24/02/1991 e 29/11/1998 também precisam de uma terceira fonte (imprensa da "
        "época).",
    ],
    "cam-1": [
        "1982 a 1999 e 2002 só com o campeão: nenhuma fonte acessível tem vice, tabela ou jogos. A RSSSF diz \"1966-82 not "
        "known\" e só lista os campeões; as Wikipédias en e km e o globalsportsarchive (campeões só desde 2007) também não "
        "ajudam (pesquisa de 26/12/2026). Resolveria o arquivo da federação (FFC) ou jornais cambojanos da época "
        "(Réalités Cambodgiennes, Cambodge Soir).",
        "2005 a 2008 com jogos e tabelas parciais (30, 22, 24 e 75 jogos): 2005 só com o topo da tabela; 2006 só com a "
        "tabela da 4ª rodada de 9; 2007 só com jogos, saldo e pontos; 2008 sem os gols dos jogos sem placar. 2000 está "
        "sem os jogos da primeira fase. Em 26/12/2026 não deram nada: as colunas do nationalradio.com no Web Archive (só "
        "prosa), o globalsportsarchive (2006 a 2008 sem jogos) e o Soccerway (começa em 2010). Resolveriam os arquivos do "
        "Cambodge Soir ou do Phnom Penh Post (o site bloqueia, 403).",
        "Mando não confiável em 2008 e 2009 (RSSSF) e em 2011 (ogol): o mesmo mandante nos dois turnos em 20, 33 e 20 "
        "pares. O globalsportsarchive de 2009 copia a RSSSF; o Soccerway e o globalsportsarchive de 2011 dão o mesmo "
        "mando do ogol (conferido em 26/12/2026, coleta/cam-1/conferir_sw_gsa.py). Em 2014 o ogol, o Soccerway e o "
        "globalsportsarchive invertem o mando de 22 a 32 jogos; fica o da RSSSF, que só repete 1 par (eles repetem 7 a "
        "9). Resolveriam os boletins da FFC ou uma matriz de resultados de fonte independente.",
        "Identidade sem fonte depois das pesquisas de 24/12 e 26/12/2026 (onde se procurou está na docstring do "
        "clubes_cam.py): Kampong Cham (2019) x Kampong Cham Province (campeão de 1988), juntos como \"a confirmar\".",
    ],
    "oma-1": [
        "2025/26: as datas de 10 jogos divergem entre as fontes e ficam as do ogol. Rodada 3: o ogol dá 25 a 27/09/2025 e "
        "o Sportradar também dá 25/09 para Al-Rustaq x Bahla; o transfermarkt dá 20 a 22/09. Al-Nasr x Ibri: 29/10 no "
        "ogol, 07/11 no transfermarkt. Oman Club x Al-Shabab: 07/03 no ogol e no Soccerway, 06/03 no transfermarkt. Bahla "
        "x Samail: 07/02 no ogol, 08/02 no Soccerway. Falta uma terceira fonte (site da OFA) para essas datas.",
        "De 1998/99 a 2002/03 ficam 32 pares com o mesmo mando nos dois jogos (19 em 2002/03). Não há matriz nem ogol "
        "nessas temporadas, e o Soccerway e o transfermarkt começam depois. 2001/02 tem só 58 dos 90 jogos, e a tabela "
        "final só dos 3 primeiros. Faltaria uma fonte da época: jornais omanenses (Times of Oman, Oman Daily) ou o "
        "arquivo do Kooora.",
        "As 15 temporadas sem página na RSSSF (1975/76 a 1982/83, 1984/85, 1986/87, 1988/89 a 1990/91, 1992/93 e 1993/94) "
        "têm só o campeão. As tabelas de 1987/88, 1991/92, 1995/96 e 1997/98 não têm jogos. A de 1997/98 tem erro na "
        "linha do Al-Oruba (a Wikipédia en e a ar dão 9-6-1, que também não fecha). Faltaria o arquivo da Oman Football "
        "Association.",
        "Falta a cidade (a sede) do Al-Bashaer. Ele é a fusão de 2002 dos clubes de Adam e de Manah, e a região Ad "
        "Dakhiliyah já está no pacote (Oman Daily). A assembleia aprovou desfazer a fusão em 21/11/2026: se ela sair, a "
        "identidade dos clubes novos terá de ser vista. (Muscat = Rowi, Ahli Sidab = Al-Ahli e Nizwa = Nazwa confirmados "
        "em 24/12: jornal Al-Jazirah de 2006, site da federação e Oman Daily; docstring do clubes_oma.py.)",
    ],
    "kuw-1": [
        "Sem jogos (só a tabela final): 1961/62 a 1982/83, 1992/93, 1994/95 e 1997/98 e as primeiras fases de 1991/92, "
        "1993/94, 1995/96 e 1996/97. A RSSSF e a Wikipédia (en e ar) não têm os jogos. O ogol e o Soccerway começam em "
        "2004/05. Do goalzz e do kooora o Web Archive só guardou a tabela final desses anos. O transfermarkt não tem a "
        "liga. Resolveria um arquivo de jornal kuwaitiano (Al-Qabas, Al-Anba, Al-Rai) ou o arquivo da federação (KFA).",
        "1995/96: da segunda fase a RSSSF só tem 12 dos 30 jogos (rodadas 7 a 10, sem data, com os autores abreviados). "
        "1999/2000: a 14ª rodada do grupo do rebaixamento repete a 7ª. 2001/02: falta 1 gol do Al-Sahel num dos dois "
        "jogos com o Al-Qadsia (0-2 em 29/10 ou 4-0 em 19/12; a tabela do goalzz e do kooora confirma o gol que falta). "
        "Do goalzz e do kooora o Web Archive só guardou a tabela final dessas temporadas, não o calendário. Resolveria o "
        "arquivo da KFA ou um jornal kuwaitiano.",
        "Mandos repetidos sem segunda fonte (o par com os dois jogos com o mesmo mando na lista da RSSSF) em 1998/99 (3 "
        "pares), 1999/2000 (9 pares, 4 deles da rodada 14 repetida) e 2000/01 (2 pares). O ogol e o Soccerway só cobrem "
        "de 2004/05 em diante, e o calendário do goalzz e do kooora desses anos não foi guardado no Web Archive.",
        "Autores dos gols só de 1999/2000 a 2005/06 (2002/03 com 22 dos 156 gols, 18 deles do goalzz arquivado); sem "
        "cartões. A RSSSF não tem os de outras temporadas, as fichas do ogol vêm sem os gols e o transfermarkt não tem a "
        "liga. O calendário arquivado do kooora (data/cache/goalzz-kuw-1/k*_sch_*.html; leitor kooora.jogos) tem os "
        "autores de 2006/07 (55 de 56 jogos completos), 2007/08 (72 de 72), 2008/09 (52 jogos, até 15/02/2009) e 2009/10 "
        "(64 de 80, até 25/04/2010), e os cartões em 2009/10. Mas os nomes estão em árabe. Pelo id do jogador, só 40% a "
        "60% ganham o nome latino do goalzz, e há id com nome diferente (8378: \"Fahad Al-hamad\" no goalzz, \"Fahad "
        "Al-Fahad\" na RSSSF). A decidir com o Guilherme: aceitar nomes em árabe (nenhuma liga tem hoje) ou esperar uma "
        "fonte em letras latinas.",
    ],
    "bhr-1": [
        "2000/01 só tem o 1º turno (66 de 132 jogos) e 1994/95 só 6 resultados; 1983/84, 1984/85, 1988/89, 1995/96 e "
        "1997/98 não têm jogos; o Soccerway começa em 2002 e o goalzz/kooora antigo não está no Web Archive; os arquivos "
        "do jornal Al-Ayam/Akhbar Al-Khaleej poderiam completar.",
        "Sem cidade conhecida: Al-Nasr (Bahrein), campeão de 1958/59, e Al-Khaleej (Bahrein), de 1988/89; o kooora ou a "
        "lista de clubes do Ministério da Juventude e Esportes do Bahrein dariam a cidade (a busca na Wikipédia ar e na "
        "web de 26/12/2026 não achou).",
        "Pontos sem explicação na RSSSF: Qalali com +1 na 1ª fase de 1999/00 e Al-Muharraq com +4 em 2007/08 (a Wikipédia "
        "copia com '?'; o Soccerway de 2007/08 não tem a tabela na página); a imprensa da época explicaria.",
        "Identidade sem fonte depois da pesquisa de 24/12 e 26/12/2026 (onde se procurou está na docstring do "
        "clubes_bhr.py): Al-Nasr (Bahrein); Al-Khaleej (Bahrein).",
    ],
    "tkm-1": [
        "Faltam jogos em 1995, 2000 e 2001 (só há a tabela final), em 1996 (4 de 127), 1997/98 (80, sem a tabela final), "
        "1998/99 (52 de 144) e em 2002, 2004, 2006 e 2008 (143/144, 121/180, 80/112, 85/110). Procurados em 26/12/2026, "
        "sem achar os jogos: ogol (nada antes de 2012), Wikipédia ru (só tabelas; os confrontos de 1997/98 e 1998/99 são "
        "cópia da RSSSF), KLISF (fora do ar), footballfacts (sem a liga), transfermarkt (sem a liga) e Soccerway (só "
        "desde 2010). Resolveria a imprensa turcomena da época.",
        "1992: a tabela de confrontos dá 3 gols a menos ao Nebitçi do que a tabela final (três casas com 1 gol a menos, "
        "sem saber quais). A tabela da Wikipédia ru (93-12) é a soma dos confrontos, sem fonte, e não decide. 2003: um "
        "dos três Asudalyk x Şagadam com o Asudalyk em casa deve ter o mando trocado. Resolveria um jornal da época ou o "
        "KLISF (fora do ar em 26/12/2026).",
        "Sem cartões em nenhuma temporada e sem autores de 2008 a 2024. A RSSSF não os dá. As fichas do ogol vêm sem "
        "autores e sem cartões (amostra de 18 fichas, de 2012 a 2024, em 26/12/2026). O transfermarkt não tem a liga. O "
        "Soccerway só dá o placar. Resolveria o site da federação ou a imprensa turcomena, jogo a jogo.",
        "1997/98: a tabela final de 28 rodadas existe no Sport-Express de 20/08/1998 (data/cache/se-tkm-1/) e fecha com "
        "uma correção (Şagadam 1-2-25). Ela dá o Dagdan em 2º e o Nisa em 3º. Espera a decisão do Guilherme: trocar a "
        "tabela de 20 rodadas da RSSSF por esta muda o vice.",
    ],
    "hkg-1": [
        "Os jogos de 1908/09 a 1994/95 não existem nas fontes acessíveis. Só há as tabelas, o campeão e os jogos de "
        "1963/64. Os arquivos de jornal de Hong Kong (South China Morning Post, Hong Kong Sunday Herald) e o blog "
        "elevenstrokes, citado pela RSSSF, resolveriam.",
        "Faltam os autores dos gols antes de 2004/05 e em parte de 2004/05, 2006/07, 2011/12, 2013/14 e 2023/24. 2016/17, "
        "2024/25 e 2025/26 ficam sem nenhum, porque a Wikipédia não tem caixas de jogo. As súmulas da HKFA (hkfa.com) "
        "resolveriam, e trariam os cartões.",
        "Cinco tabelas não fecham com os jogos (1995/96, 1996/97, 1997/98, 1998/99 e 2010/11). O Tai Chung x South China "
        "de 2009/10 também está em aberto (1-1 ou 0-3). Os relatórios da HKFA ou os jornais da época resolveriam.",
        "As datas de três jogos da tabela de confrontos de 1996/97 estão erradas, e 2010/11 está sem datas. As súmulas da "
        "HKFA resolveriam.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Po Chai Pills; Lai Sun.",
    ],
    "lib-1": [
        "2025/26: faltam 5 jogos da fase regular (Racing x Safa, Safa x Shabab Al-Sahel, Shabab Al-Sahel x Al-Ansar, "
        "Al-Ansar x Al-Bourj; Racing x Al-Mabarra, \"ANU\" no ogol) e todos os jogos da segunda fase (só as tabelas); "
        "resolveriam o Kooora/Goalzz, a Global Sports Archive ou o site da federação (the-lfa.com.lb).",
        "2010/11 e 2011/12 sem as datas (jogos da matriz da Wikipédia; a RSSSF só tem a tabela) e 2011/12 com 9 jogos a "
        "menos, mais 1997/98 sem as rodadas 24 a 26: Kooora ou os jornais da época (An-Nahar, As-Safir).",
        "O mando de 68 pares de 1987/88 a 2021/22, em que a lista da RSSSF põe o mesmo clube na frente nos dois jogos: só "
        "uma matriz de resultados ou a escala da federação resolveria (Kooora).",
        "Autores de gol só em 1987/88 e de 1998/99 a 2007/08; nas outras temporadas, só o artilheiro da RSSSF: Kooora ou "
        "a federação.",
        "De 1934/35 a 1972/73 só o campeão (e 1962/63 só jogos e pontos): as tabelas sairiam dos jornais Le Jour e "
        "L'Orient ou do livro de Sakr (1992), citado pela Wikipédia.",
    ],
    "ind-1": [
        "Autores de 2009/10 em diante (I-League e ISL) e cartões de todas as edições: a RSSSF não tem. Resolveriam as "
        "páginas de jogo do ogol (não baixadas) ou o site oficial da ISL e da AIFF.",
        "NFL 1996/97: os 30 jogos da primeira fase estão sem data, porque a RSSSF dá só os dias da rodada e o ogol só tem "
        "a segunda fase. Resolveriam jornais da época (The Telegraph, Sportstar).",
        "Mando de 37 pares das NFL de 1996/97 a 2005/06: a RSSSF e o ogol põem o mesmo clube na frente nos dois jogos, e "
        "a Wikipédia não tem a matriz. Resolveriam o arquivo da AIFF (the-aiff.com) ou o Indian Football Network.",
        "ISL 2025/26: o Odisha 2-3 Punjab veio só da matriz da Wikipédia, sem data, e o mando de Inter Kashi x NorthEast "
        "diverge entre o ogol e a Wikipédia. Resolveria o site da ISL (indiansuperleague.com).",
        "26 jogos de 1997/98 a 2008/09 têm os autores só no gols_texto (marca de clube ambígua, \"2x\" sem minuto, minuto "
        "com \"?\"). Resolveria a revisão à mão contra o ogol ou o Sportstar.",
    ],
    "kgz-1": [
        "1999, 2000 e 2001 têm só parte dos jogos (92 de 132, 70 de 132 e 65 de 112). A RSSSF não tem o resto, o ogol não "
        "cobre esses anos e a Wikipédia só tem a tabela. A imprensa quirguiz da época (por exemplo, o arquivo do "
        "kyrgyzfootball/ffkr) ou o klisf.info poderiam completar.",
        "Os autores dos gols faltam em 1992 a 1996, em 2003 (liga) e de 2010 a 2021, 2023 e 2024: a RSSSF não os publica. "
        "O ogol tem os jogos de 2010 a 2013 e de 2016 em diante, mas o calendário não traz autores; as fichas dos jogos "
        "do ogol ou o kpl.kg resolveriam.",
        "1996 e a Zona B de 1995: a tabela de confrontos da RSSSF não fecha com a tabela final (casas trocadas). Só outra "
        "fonte com os jogos, como o klisf.info ou a imprensa de 1995 e 1996, diria quais casas estão erradas.",
        "Mando incerto em uns 15 pares de ligas de 2 turnos (1997, 2002, 2003, 2008, 2013), em que a lista da RSSSF põe o "
        "mesmo clube em casa nos dois jogos. Não há outra fonte de mando para esses anos.",
    ],
    "tjk-1": [
        "De 1992 a 1996 só a tabela final, e de 1997 a 2003 e em 2006 só parte dos jogos (a RSSSF tem os \"Known "
        "results\"); jornais da época (Varzish Sport) ou o arquivo da federação (fft.tj) completariam.",
        "2011: os jogos são os do ogol, que não fecham a tabela da RSSSF em 3 clubes (Energetik, Khayr Vahdat, CSKA "
        "Pamir) e têm 3 datas erradas; uma segunda fonte com os jogos (fft.tj, transfermarkt) resolveria.",
        "Autores dos gols quase só em 2000, 2022, 2025 e 2026 (e em parte de 2004, 2005, 2007 e 2008); os boletins da "
        "federação (fft.tj) ou o transfermarkt teriam os outros anos; sem cartões em nenhuma fonte.",
    ],
    "ban-1": [
        "Só o campeão em 29 edições da liga de Dhaka (1949 a 1961, 1967, 1968, 1970 e 1973 a 1983) e só a tabela de 1984 "
        "a 1996, sem jogos: o arquivo do Pakistan Observer e do Bangladesh Observer no gpa.eastview.com, que a Wikipédia "
        "já usa para as fichas de 1962 a 1969, resolveria.",
        "1969 tem 121 fichas para 124 jogos da tabela da Wikipédia e não fecha em 11 clubes; 1964 a 1966 não têm tabela "
        "publicada (a classificação é a calculada dos jogos); faltam fichas de 1967, 1968 e 1970 (o mesmo arquivo de "
        "jornais).",
        "1997/98: a tabela da 1ª fase da RSSSF não fecha em si (61 vitórias, 60 derrotas) e o grupo do rebaixamento tem 5 "
        "dos 10 jogos; 1999: o grupo do rebaixamento só até a 12ª rodada; 2001: só as tabelas da Wikipédia, sem jogos "
        "(não há página da RSSSF); 2012: só a tabela (o ogol e a Wikipédia não têm os jogos). A Daily Star e o arquivo da "
        "BFF resolveriam.",
        "2010/11: o 2º turno só pelo ogol, sem segunda fonte; autores só de 1962 a 1969 (Wikipédia) e em 2008/09 e "
        "2009/10 (RSSSF); sem cartões; o mando de quase todos os jogos é o da ordem da lista da RSSSF (jogos em campo "
        "neutro em Dhaka).",
        "Pontos sem explicação na RSSSF: Muktijoddha +1 em 1996 e Abahani -3 em 1997/98.",
    ],
    "phi-1": [
        "Autores de gol só na final de 2017 (5 gols) e nenhum cartão: a RSSSF, o ogol e a Wikipédia não têm os outros; o "
        "site da PFL (pfl.org.ph) ou o Matchday.ph (citado pela Wikipédia) poderiam resolver.",
        "2022/23: o mando dos dois jogos do returno Mendiola 1991 x Kaya-Iloilo diverge entre a RSSSF e a matriz da "
        "Wikipédia, e o ogol tem a edição vazia; o transfermarkt ou o site da PFL resolveriam.",
        "2019: United City x Kaya-Iloilo de 18/09 (0-2 na RSSSF, 0-1 na Wikipédia) não tem terceira fonte (o ogol de 2019 "
        "confirma só o 1-0 de 03/08).",
        "Confirmar se o Philippine Youth National Team (2024/25) continua o Azkals Development Team (2020, 2022/23): hoje "
        "ficam separados; um comunicado da PFF resolveria.",
        "O ogol de 2017 só tem a Final Series e o de 2022/23 está vazio: os jogos dessas temporadas ficam conferidos só "
        "com a matriz da Wikipédia.",
    ],
    "tpe-1": [
        "Autores dos gols só de 2005 a 2007, das caixas de jogo da Wikipédia (143 de 319 gols; completos em 2007), muitos "
        "nomes em caracteres chineses sem romanização. Nenhuma página da RSSSF tem autores; resolveria o site da CTFA "
        "(ctfa.com.tw, os boletins da TFPL) ou o Soccerway.",
        "De 1983 a 2004 não há jogos. 1984, 1998, 1999, 2001/02, 2002/03 e 2004 só têm o top-4; 1983, 1986 a 1993, 1995 e "
        "1996 só têm o top-4 e a lista dos participantes, sem pontos. Resolveriam o site de Michael Chen (em chinês, "
        "fonte da RSSSF) ou os jornais de Taiwan (United Daily News, China Times).",
        "O mando de 2005 a 2013 é a ordem da lista da RSSSF: os jogos eram em sede fixa por rodada, e em 2023 o ogol "
        "troca o mando de 24 jogos. Uma fonte de mando e estádio por jogo (os boletins da CTFA) resolveria.",
        "O ogol não tem 1983 a 2008, 2010 e 2015/16, e em 2013 dá o mesmo código ao Taichung City e aos Taipei City "
        "Dragons; em 2010 e 2015/16 só a RSSSF e a Wikipédia conferem.",
    ],
    "syr-1": [
        "1978/79 só com a linha inteira do Al-Jaish e os pontos dos outros, e os grupos de 1979/80 sem jogos: os 28 "
        "resultados do Al-Jaish e os 12 do Al-Shorta da RSSSF vêm sem o mando; um jornal sírio da época (Tishreen, "
        "Al-Thawra) ou o kooora diriam o mando.",
        "Sem os jogos em 1967/68, 1969/70, 1975/76, 1984/85, 1988/89, 1990/91, 2011/12 e 2025/26, e com só 49 dos 182 "
        "jogos em 1996/97; em 1991/92 faltam os 11 jogos em casa do Al-Foutoua (a linha que falta na tabela de confrontos "
        "da RSSSF): o kooora e o goalzz têm partes desses anos.",
        "Datas: os jogos de 1966/67 a 1996/97 não têm data, e de 1997/98 a 2002/03 parte dos jogos só tem o intervalo dos "
        "dias da rodada; 2010/11 (pela matriz da Wikipédia) também sem data. O ogol não tem esses anos; o kooora teria.",
        "O mando da lista da RSSSF repete o mesmo clube nos dois jogos do par em 78 casos (1985/86 a 2003/04, 1995/96, "
        "2013 e 2014); sem matriz de resultados nesses anos, não há como conferir.",
    ],
    "mya-1": [
        "Premier League de Rangum: 1995/96, 1996/97, 1997/98, 1998/99, 2000/01 e 2001/02 só com o campeão, e 2006/07 só "
        "com os participantes. Uma fonte birmanesa (New Light of Myanmar, Myanmar Times, arquivos da MFF) poderia dar as "
        "tabelas.",
        "Jogos parciais: 2002/03 (42 dos 91), 2003/04 (7 dos 120) e 2004/05 (41 dos 120; o Padamya Naga sem os números). "
        "2008/09 tem só a tabela de março, os 5 primeiros e 2 jogos. 1999/00 e 2007/08 não têm jogos, e a tabela de "
        "2007/08 é incoerente. A imprensa birmanesa da época resolveria.",
        "Mando de 2009/10 (20 pares) e de 2010 (12 pares) com o mesmo clube na frente nos dois jogos, na RSSSF e no ogol. "
        "Em 2011, 1 par no ogol. O site da MNL (themnl.com, arquivado) ou o soccermyanmar.com resolveriam.",
        "Autores: só de 2013 em diante, pelas caixas da Wikipédia (2015 quase sem autores). 2009/10 a 2012 estão sem "
        "autores; a imprensa ou o arquivo do themnl.com dariam. 2016-08-13 Ayeyawady United 3-1 Zeyar Shwe Myay: a RSSSF "
        "dá 3-1; o ogol e a Wikipédia dão 2-1.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Myawady x Tatmadaw (e Ministry of Defence); Banner x Myanmar Railways (MRT); Royal FC (Mianmar) (1999/00) x "
        "Royal Eleven (2007/08).",
    ],
    "mng-1": [
        "Os anos de 1955 a 1995 têm só o campeão (e o pódio em 5 anos): a RSSSF não tem as tabelas e diz 'not known' para "
        "1956-63, 1986 e 1991-93; os jornais mongóis da época (Novosti Mongolii, Unen) ou a MFF poderiam completar.",
        "De 1996 e de 1998 a 2002 só os três primeiros, e de 2004 e 2005 só o mata-mata; a fonte da RSSSF "
        "(mujweb.cz/maramara, de Hans Schöggl) ou o arquivo da MFF poderiam dar as tabelas.",
        "Sem data: 1997, 2003 e 2006 inteiros, as semifinais de 2005, a final de 1989 e um jogo de 2009 (data da RSSSF "
        "errada); o mando de 1997, 2003 e 2008 não é conhecido (a lista repete a ordem do 1º turno). A Wikipédia em "
        "mongol ou o site da MFF poderiam resolver.",
        "2008: a RSSSF dá -3 pontos ao Ulaanbaataryn Unaganuud e +3 ao Mazaalaynuud sem motivo (talvez o 3-1 da 12ª "
        "rodada dado ao Mazaalaynuud); sem cartões e com poucos autores de gol fora de 2003 em todas as temporadas.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Darkhan; Zamchin; Udriin Od (Ordiin-Od, Odriin-Od); ITR Bank; ITI Bank-Bars.",
    ],
    "bhu-1": [
        "De 1996 a 2000, em 2002, 2004 e 2006 só há o campeão, e em 2003, 2005, 2007 e 2008 a tabela é sem os gols ou "
        "parcial, com 5 a 10 jogos. Resolveriam o arquivo do jornal Kuensel (kuenselonline.com) ou o arquivo da federação "
        "(bhutanfootball.org).",
        "Sem autores dos gols e sem cartões de 2009 a 2026: a RSSSF não os dá e o ogol só tem os placares. As fichas de "
        "jogo do ogol, do soccerway ou do Facebook da BFF/BPL resolveriam.",
        "1986, 2009 e 2010: o mando não é conhecido (todos os jogos em Thimphu, e a lista da RSSSF põe o mesmo clube na "
        "frente nos dois jogos de 19 pares em 2009 e em 2010); 1986 também não tem as datas. A Kuensel da época "
        "resolveria.",
        "O ogol não tem a National League de 2014 e está incompleto em 2017, 2018, 2019 e 2021; o 2016 tem o Paro United "
        "x Druk United em 03/06, um mês antes da 1ª rodada (a RSSSF dá o mesmo dia, e não há terceira fonte).",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Samtse FC (2012/13) = Samtse FC (2024, 2025); Samtse FC (2001) à parte.",
    ],
    "prk-1": [
        "2013: faltam 7 dos 45 jogos (3 sem resultado conhecido e 4 só com o vencedor provável); os boletins da KCNA e do "
        "Pyongyang Times de outubro de 2013 (arquivados no Naenara ou no KCNA Watch) resolveriam.",
        "2014 e 2016 ficaram sem jogos: os 16 resultados soltos de 2014 misturam a liga com o Pochonbo Torch Prize, e de "
        "2016 só há 2 jogos das quartas; as notas da KCNA e do Pyongyang Times desses anos diriam quais jogos são da "
        "liga.",
        "26 edições só com o campeão e 12 só com o pódio (1985-1994, os anos 2000, 2010, 2015 a 2017 e de 2021/22 em "
        "diante); as tabelas poderiam vir do livro norte-coreano citado pela Wikipédia (현대조선축구가 걸어온 길, 2014) ou do KCNA "
        "Watch.",
        "2017/18: o placar do Sobaeksu x Ryomyong da 8ª rodada (0-1 na RSSSF, 0-2 na matriz da Wikipédia) e as datas "
        "exatas (a RSSSF só dá os dois dias do fim de semana; 10 jogos vêm da matriz, sem data); os boletins da KCNA de "
        "2017-2018 (\"Result of 2017-2018 DPRK Premier Football League\") resolveriam.",
    ],
    "mdv-1": [
        "Autores dos gols só onde há fonte: RSSSF de 2001 a 2004 e de 2007 a 2009, e caixas da Wikipédia em 2015, 2017, "
        "2023 e 2025/26. Faltam 2000, 2005, 2006, 2010 a 2014, 2016, 2018, 2019/20, 2020/21 e 2022 (as caixas de 2016, "
        "2018 e 2019/20 estão sem os gols); os relatórios de jogo do Sun Online, do Maldives Soccer e do adhadhu.com, "
        "ligados nas caixas, resolveriam.",
        "2000 tem só os 22 jogos conhecidos da RSSSF (um 23º sem placar), e o número de jogos da liga não é conhecido; um "
        "jornal da época (Haveeru) ou a FAM resolveriam.",
        "O ogol só tem jogos de 2017 em diante, e 2018 incompleto (34 de 73); de 2000 a 2016 não há uma segunda fonte "
        "para os placares, fora a tabela e a matriz da Wikipédia de 2007 em diante.",
        "Diferenças que ficaram com a RSSSF: o Victory de 2014 (8-2-9 na Wikipédia), 4 placares das caixas de 2018 e o "
        "Eagles x Maziya de 2023 (0-0 no ogol); um relatório de jogo resolveria.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Thoddoo FC (2010) = Kalhaidhoo ZJ (2008, 2009); Mahibadhoo ZG (2004) = Mahibadhoo ZJ (2006).",
    ],
    "ple-1": [
        "2005/06 só tem as 7 primeiras rodadas e fica sem campeão (\"not known, possibly abandoned\"). O fim da temporada e "
        "o campeão que o ogol e a Wikipédia dão (Markaz Tulkarm) poderiam sair do kooora.com ou do arquivo da federação "
        "(pfa.ps).",
        "2010/11 e 2011/12 só têm a tabela final da RSSSF: nem o ogol nem a Wikipédia têm os jogos. As rodadas poderiam "
        "vir do kooora.com ou do goalzz. Em 2011/12 elas também decidiriam a divergência Jabal Al-Mukaber x Thaqafi "
        "Tulkarm com a Wikipédia.",
        "De 1976/77 a 1997 e em 2006/07 só há o campeão ou os primeiros colocados. As tabelas completas poderiam vir da "
        "fonte [Kha 13] da RSSSF (Issam Khalidi) ou da imprensa da época (al-Fajr). A Wikipédia dá números sem fonte para "
        "1981/82, 1984, 1985/86 e 1997.",
        "Nenhuma fonte tem os autores dos gols nem os cartões; o kooora.com tem as súmulas das temporadas recentes. Em "
        "2009/10 o Jabal Al-Mukaber x Hilal Al-Quds tem o mesmo mando nos dois turnos, sem outra fonte para decidir.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Shabab Azzaririya (1981/82); Islami Bethlehem = 'Al-Islam' (2005/06).",
    ],
    "bru-1": [
        "As tabelas de 2002 são parciais: a RSSSF não tem 9 dos 56 jogos da 1ª fase nem 9 dos 28 da 2ª (um deles, Army x "
        "Kasuka, só com o vencedor). As tabelas finais dos grupos e os placares que faltam podem estar nos PDFs da Pelita "
        "Brunei de 2002 (pelitabrunei.gov.bn, Arkib Dokumen).",
        "1984 a 1993 têm só o campeão: não há vice, tabela nem jogos do playoff entre os campeões distritais. A fonte da "
        "RSSSF é [Grü 07]; um arquivo do Borneo Bulletin ou da Pelita Brunei resolveria. A final da President's Cup de "
        "1984 (ABDB 1-0 Belait District) está só na observação.",
        "Autores dos gols só em 2007/08 e 2009/10 (701 de 822 gols), da RSSSF. As outras temporadas não têm autores em "
        "nenhuma das fontes baixadas. Os relatórios de jogo da FABD (2023 em diante) ou o Borneo Bulletin poderiam "
        "completar.",
        "Mando desconhecido em 10 pares (2004, 2005/06, 2007/08, 2015 e 2018/19), em que a RSSSF põe o mesmo clube na "
        "frente nos dois jogos. Não há matriz de resultados na Wikipédia nesses anos.",
    ],
    "lao-1": [
        "De 1990 a 2003 só há o campeão (às vezes o vice ou a final): nem a RSSSF, nem a Wikipédia, nem o ogol têm tabela "
        "ou jogos; jornais laosianos (Vientiane Times) ou a federação (LFF) resolveriam.",
        "2002, 2003, 2005/06, 2006/07, 2008, 2010, 2011 e 2012 têm só parte dos jogos (de 3 a 18) e, de 2002 a 2008, "
        "nenhuma tabela final; os blogs citados pela RSSSF (Lao Football Fanclub, laofootball.blogspot.com, Kanlagna FC) "
        "e o arquivo do Vientiane Times poderiam completar.",
        "O mando de 37 pares de 2004, 2005, 2008, 2014 e 2015 não é conhecido (a RSSSF põe o mesmo clube na frente nos "
        "dois jogos; a matriz da Wikipédia de 2004 não fecha com a tabela do próprio artigo); uma súmula oficial ou o "
        "soccerway resolveriam.",
        "Não há autores de gol fora de 3 jogos de 2003 e 1 de 2010, nem cartões; as caixas de jogo da Wikipédia não "
        "existem para a liga e o ogol não foi aberto jogo a jogo.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Vientiane Municipality x Vientiane FC; Education Team (1995) x Education Ministry (2003).",
    ],
    "mac-1": [
        "De 1984/85 a 1998/99 só há o campeão (a RSSSF não tem a página do ano): a imprensa de Macau (Jornal Tribuna de "
        "Macau, Ponto Final, Macao Daily) ou o arquivo da AFM resolveriam tabelas e vices.",
        "2001/02, 2002/03 e 2003/04 têm só 34, 13 e 21 dos 56 jogos, muitos sem placar, e 2003/04 não tem a tabela final "
        "(vice pela Wikipédia em português, a confirmar); a mesma imprensa resolveria.",
        "Números da RSSSF a confirmar: 2006 (um gol a mais num dos dois jogos Polícia x sub-18), Polícia 2000/01 (20 "
        "pontos para 6-5-3) e Sporting de Macau 2024 (9 pontos para 3-3-11, os jogos dão 12); os relatórios de jogo da "
        "AFM (macaufa.com) resolveriam.",
        "Autores só em 2007/08, 2009, parte de 2005 e 2011 (RSSSF) e nas caixas da Wikipédia de 2014 a 2016; cartões "
        "nenhum: os PDFs de jogo da AFM (macaufa.com/pdf/<ano>/match_info, citados nas caixas de 2014) dariam autores e "
        "cartões de 2014 em diante.",
    ],
    "afg-1": [
        "A liga de Cabul (1946 a 2011) tem só o campeão em 18 das 22 edições, de fonte secundária ([Grü 07]). Há o pódio "
        "de 1984, a tabela de 2007 e 3 jogos soltos de 2006 e 2010. Os anos 'not known' (1956 a 1982, 1985 a 1994, 1996, "
        "1999 a 2002) ficaram sem edição. O Kabul New Times e os jornais persas citados na Wikipédia (avapress, 8am) "
        "resolveriam parte.",
        "A Champions League de 2021 só tem 5 placares (3 jogos sem placar), o campeão e o vice (este pela Wikipédia). Os "
        "relatórios da federação (aff.org.af) ou da Ariana News/Tolo News resolveriam a tabela e os jogos.",
        "Autores dos gols só em 2012 (2 jogos), 2014, 2015, 2018 (final), 2020 e 2024 (30 jogos), pelas caixas da "
        "Wikipédia e pela RSSSF. Faltam 2013, 2016 a 2019, 2022 e de 2024/25 em diante. O site da Afghan Premier League "
        "(arquivado) e a Sofascore resolveriam.",
        "O ogol não tem 2021 nem de 2024 em diante, e em 2016 e 2017 só tem o mata-mata. A ACL de 2026 não tem artigo na "
        "Wikipédia: a ACL de 2024/25 a 2026 fica só com a RSSSF (mais a Wikipédia em 2024/25 e 2025).",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Shiva (vice de 1984, \"Shiwa\") = Shiva Kabul FC (2007); Toofan Herat (= Sarrafan, 2024/25 a 2026) x Toofan "
        "Harirod (franquia da APL); Ariana Khost (2026) x Ariana de Cabul (1946 a 1955).",
    ],
    "nep-1": [
        "As 29 edições de 1954/55 a 1998 sem tabela (só o campeão) e as tabelas de 1981/82 (só o pódio) e 1985 (só os 4 "
        "primeiros): os arquivos da ANFA ou dos jornais nepaleses (The Rising Nepal, Gorkhapatra, Kathmandu Post) "
        "resolveriam.",
        "1997: a tabela da RSSSF não fecha nos pontos do Three Star (24 com 8-3-0) e do Friends Club (15 com 7-1-3), e a "
        "causa não é conhecida. Os jogos de 1997 (ou outra fonte da tabela) resolveriam.",
        "2000: os jogos estão sem a data (a RSSSF dá só o intervalo de cada rodada), e 7 jogos têm os autores "
        "incompletos. Faltam os autores de 2005/06 a 2023 (menos o 8-9 de 2006): o goalnepal.com ou as caixas de jogo da "
        "Wikipédia resolveriam.",
        "2023: o caso Jawalakhel x Three Star (3-0 dado em 2025, revogado pelo Tribunal de Patan em 25/02/2026) foi "
        "mandado julgar de novo pela ANFA. Se sair decisão nova, rever o placar e a tabela (explicacoes.CAMPO).",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "\"Police Force\" (1955/56, 1956/57) = Nepal Police Club (Mahendra Police Club); Annapurna Club (títulos de 1977 e "
        "1982) x Ranipokhari Corner Team.",
    ],
    "tls-1": [
        "Autores de gol só em 2021 (52 de 52). De 2016 a 2019 e em 2023, 2025 e 2026 nenhuma fonte acessível tem os "
        "autores. As páginas da LFTL no Facebook e as fichas do ogol de cada jogo poderiam resolver.",
        "Sem cartões em nenhuma temporada. Só as súmulas da FFTL/LFTL teriam.",
        "Mando sem prova em dois jogos. Em 2017, Carsae x Cacusan de 01/07: a Wikipédia dá o mando ao Cacusan, a RSSSF e "
        "o ogol ao Carsae. Em 2026, Emmanuel x Aitana de 27/06: o ogol dá ao Aitana. As postagens da LFTL ou o "
        "globalsportsarchive poderiam decidir.",
        "Artilheiros só pela Wikipédia (o artigo da Primeira Divisão). Em 2026 o artigo da temporada dá 7 gols ao Ítalo "
        "Pimentel e a tabela dá 8. Em 2021 a RSSSF tem um \"Husen Costa\" que deve ser o Hasan Costa. Falta uma fonte "
        "oficial da LFTL.",
        "Não há artigo da temporada 2023 na Wikipédia (404). A conferência dessa edição foi só com o ogol.",
    ],
    "sri-1": [
        "Super League 2026 fora por decisão do Guilherme: está em andamento (grupo, Super 6 e rodada do rebaixamento; "
        "ogol 221143 e RSSSF srilanka2026.html). Entra quando acabar.",
        "Anos antigos só com o campeão (1986, 1987, 1990, 1992 a 1995, 1997, 1999/00) e o vice de 1991: a RSSSF não tem "
        "as tabelas. Jornais cingaleses (Daily News, Sunday Observer, The Island) ou o AFC Media Guide poderiam dar "
        "tabelas e jogos.",
        "Jogos parciais e tabelas parciais em 1996, 1998/99, 2000/01, 2001/02, 2002 e 2003; 8 jogos de 2005/06 só com o "
        "vencedor ou o empate. O arquivo do Daily News e do Sunday Times do Sri Lanka resolveria.",
        "2011/12: os jogos do ogol não fecham a tabela da RSSSF em 4 clubes (Navy, Don Bosco, Air Force, New Young's). Um "
        "placar de New Young's x Air Force e um de Navy x Don Bosco a confirmar na imprensa local.",
        "Autores de gol só em 140 gols (as finais e o mata-mata na RSSSF; 2021 pelas caixas da Wikipédia); faltam o York "
        "SC de 1996 (Kandy ou Colombo) e a cidade do Sunny Mount e do Serendib.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "\"York\" de 1996 = York SC (Kandy); Sunny Mount SC (1985, 1988, 1989) e Serendib SC (1985): cidade; Navy, Don "
        "Bosco, Air Force, New Young's (2011/12).",
    ],
    "yem-1": [
        "A 2025/26, suspensa desde 04/10/2026 pela volta da guerra, ficou fora (decisão do Guilherme): entra quando "
        "acabar ou for encerrada. O ogol já tem 83 jogos com placar (edição 218934) e a RSSSF tem 76 até a 11ª rodada "
        "(yemen2026.html), as duas já baixadas.",
        "Edições sem os jogos: só as tabelas nos grupos de 1990/91, de 1991/92 a 1997/98, em 2010/11, em 2011/12 e nas "
        "duas fases de grupos de 2019/20. Faltam ainda 43 jogos de 1998/99, 121 de 2000/01 e 15 de 2002, sem resultado na "
        "RSSSF. O yemsport.com (a fonte da RSSSF) ou o kooora.com resolveriam.",
        "Sem a data de cada jogo, só o intervalo dos dias da rodada: a maior parte de 1998/99, 1999/2000, 2002/03 e "
        "2003/04. Há também 44 pares com o mesmo mandante nos dois jogos na lista da RSSSF (28 só em 2002/03), sem matriz "
        "de resultados para decidir o mando. O kooora resolveria.",
        "2002/03: o Al-Ahli de Hodeida x Al-Ahli de Sanaa da 15ª rodada vem 0-1, e a tabela da RSSSF só fecha com 1-0. "
        "Ficou a lista. Os autores dos gols de 2002/03 estão incompletos (103 de 314), e não há autores antes de 2002/03 "
        "nem depois de 2005.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Al-Samoon (Al-Samoun de 1990/91 e 1991/92; Samoon de 2023/24).",
    ],
    "pak-1": [
        "De 1948 a 1991, 28 edições só com o campeão e o vice e 3 só com a final da lista (1975-1, 1982, 1995); os "
        "jornais da época (Dawn, The Pakistan Observer e o Civil & Military Gazette no British Newspaper Archive, as "
        "fontes dos artigos de 1957 a 1961/62) dariam os jogos.",
        "1985, 1992/93, 1993/94 e 1994 só com as tabelas; 1981, 1991, 1997-1 e 1997-2 sem a fase de grupos; 1983 e 1984 "
        "com fichas sem placar (\"N/A\"): a RSSSF e a Wikipédia não têm mais.",
        "2004: 51 jogos sem data (pela matriz de resultados da Wikipédia) e a tabela da RSSSF não fecha em 4 clubes (Navy "
        "2-0 KPT ou 1-1; os gols de Naka x Mardan); 2005 sem o segundo PTCL x WAPDA; 2011 sem os jogos (a RSSSF só tem a "
        "tabela; o ogol só o campeão).",
        "Autores de gols só até 2009 (RSSSF) e nas fichas da Wikipédia; de 2010 a 2021/22 nenhum (a RSSSF quase não dá e "
        "o ogol só tem o calendário de 2018/19 e 2021/22, sem os eventos baixados).",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Karachi Greens (1984) como Karachi B; Karachi Blues como Karachi; Segundos times \"B\" das seleções de 1997 a 2003 "
        "(as \"Green\": Punjab B, Sindh B, Balochistan B, NWFP B).",
    ],
    "gum-1": [
        "De 1990 a 1997 só há o campeão, e de 1998 e 1999 o campeão e o vice, sem o placar da final geral: a RSSSF não "
        "tem as páginas; o arquivo do Pacific Daily News (o jornal de Guam) ou o site antigo da GFA (guamfa.com no Web "
        "Archive) poderia dar as tabelas e as finais.",
        "De 2000 a 2006 os dados são falhos: muitos jogos sem placar na RSSSF (bt, lt, drw, w/o; a fase regular da Spring "
        "de 2002 sem nenhum placar; a Spring de 2000 só com o campeão) e tabelas parciais ou presumidas; o Pacific Daily "
        "News e as notas da GFA resolveriam.",
        "Autores dos gols só nas finais de 2017/18 e de 2024; os PDFs de estatísticas da GFA (citados pela Wikipédia, no "
        "Web Archive) dariam os autores e os artilheiros, inclusive o de 2026, que nenhuma fonte tem.",
        "O ogol não tem jogos de 2015/16, 2016/17 e 2019/20 e tem só 28 dos 60 jogos de 2025: a conferência dessas "
        "edições ficou só com a Wikipédia (até 2019/20).",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Tigers FC (Guam): 2002 a 2006 x 2024; Anderson Bombers x Wild Bill's II; Carpet Masters x Tumon Taivon.",
    ],
    "nmi-1": [
        "Jogos incompletos em 2010 (36 de 56), 2011, 2013/14 (55 de 84), 2016 Fall, 2021 Fall, 2022 Spring (8 de 14), "
        "2023 Spring, 2023 Fall e 2024 Spring (15 de 20): a RSSSF não tem os outros. Os resultados semanais da NMIFA "
        "(nmifa.com, nmifa.powerupsports.com) e as notas do Saipan Tribune e do Marianas Variety resolveriam.",
        "2013 Spring e 2016 Spring estão sem jogos: só os 2 primeiros da tabela final e a tabela de 21/04, e 2016 Spring "
        "sem vice. 2010, 2011, 2021 Fall e 2023 Fall estão só com o topo da classificação. Os jornais de Saipan (Saipan "
        "Tribune, Marianas Variety) dariam a tabela final.",
        "2011: falta confirmar se o título é o da Division A (o que a RSSSF marca) ou o da Cup/Fall League de dezembro, "
        "que o Marianas Variety de 19/12/2011 chama de \"men's league title\"; os dois são do Inter Godfather's.",
        "Artilheiros sem edição certa: Martin Jambor (Tan Holdings, 14, \"2016\") e Sunjoon Tenorio (MP United, 15, \"2018\") "
        "na Wikipédia, sem dizer se Spring ou Fall; Masatoshi Otsuka (2007) sem o número. O artigo \"Marianas Soccer "
        "League 1\" e as fontes dele resolveriam.",
        "Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "
        "Marianas Development Team (2024, 2026) x Men's Development Team 1 (2025); Korean One (2006/07) x KFAS (Korean FA "
        "/ FC Arirang); Wild Bill's x Independents (nome de exibição); Inter Godfather's (2011).",
    ],
}

# rótulo de cada dicionário de explicacoes.py
DICIONARIOS = {
    "CONSERTA_TEXTO": "Erros de digitação da página da RSSSF corrigidos antes da leitura",
    "CORRIGE": "Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados)",
    "EXTRAS": "Jogos acrescentados à mão (a página traz em texto corrido)",
    "TABELAS_FORA": "Tabelas da página que não são da edição",
    "EXPLICACOES": "Divergências entre fontes já explicadas",
    "WO": "Jogos dados por W.O. (sem placar; o vencedor na observação)",
    "GOL_FALTANDO": "Gols que faltam no boletim da fonte, acrescentados com a prova",
    "TABELA_RSSSF": "Linhas da tabela da RSSSF que não fecham com os jogos (e a prova)",
    "SORTEIO": "Empate nos pênaltis decidido no sorteio",
    "OBS_CLASSIFICACAO": "Saídas da liga que não foram rebaixamento comum",
    "AWD": "Jogos decididos fora de campo (placar oficial; o de campo no gols_texto)",
    "JOGO_CORRIGE": "Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova)",
    "OGOL_CORRIGE": "Jogos do ogol corrigidos (com a prova)",
    "DATA_RSSSF": "Datas que a página da RSSSF não tem (com a fonte)",
    "RSSSF_CORRIGE": "Jogos da RSSSF corrigidos ou com divergência sem terceira fonte (com a prova)",
}

CAMPOS_COBERTURA = [("data", "data"), ("hora", "hora"), ("rodada", "rodada"), ("estadio", "estádio"), ("cidade", "cidade"),
                    ("publico", "público")]


def ler(slug: str, nome: str) -> list[dict]:
    arq = RAIZ / "data" / "coleta" / slug / "pacote" / f"{nome}.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def modulo(slug: str, nome: str):
    """Carrega coleta/<slug>/<nome>.py com nome único (os módulos das ligas têm o mesmo nome)."""
    caminho = RAIZ / "coleta" / slug / f"{nome}.py"
    if not caminho.exists():
        return None
    sys.path.insert(0, str(AQUI))
    spec = importlib.util.spec_from_file_location(f"{slug.replace('-', '_')}_{nome}", caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def docstring(slug: str, nome: str) -> str:
    caminho = RAIZ / "coleta" / slug / f"{nome}.py"
    return (ast.get_docstring(ast.parse(caminho.read_text(encoding="utf-8"))) or "") if caminho.exists() else ""


def pct(a: int, b: int) -> str:
    return "—" if not b else f"{100 * a / b:.0f}%"


def num(x: str) -> int:
    return int(x) if x not in ("", None) else 0


def texto_chave(k) -> str:
    return " · ".join(str(x) for x in k) if isinstance(k, tuple) else str(k)


def texto_correcao(v) -> str:
    """Valor de CONSERTA_TEXTO ((antes, depois, motivo)) ou de CORRIGE ({esp, gm_of, descartar, motivo})."""
    if isinstance(v, tuple) and len(v) == 3:
        return f"«{v[0].strip()}» → «{v[1].strip()}»: {v[2]}"
    if isinstance(v, tuple) and len(v) == 2:   # (dado, motivo): kor-1 WO e GOL_FALTANDO
        return str(v[1])
    if isinstance(v, dict):
        o_que = []
        if v.get("descartar"):
            o_que.append("descartado")
        if "esp" in v:
            o_que.append({"": "vale o placar de campo", "awd": "decidido fora de campo", "n/p": "não jogado",
                          "anulado": "anulado", "abd": "abandonado"}.get(v["esp"], v["esp"]))
        if "gm_of" in v:
            o_que.append(f"placar oficial {v['gm_of']}-{v['gv_of']}")
        outros = {k: x for k, x in v.items() if k not in ("descartar", "esp", "gm_of", "gv_of", "motivo")}
        o_que += [f"{k} = {x}" for k, x in outros.items()]
        return (f"[{', '.join(o_que)}] " if o_que else "") + str(v.get("motivo", ""))
    return str(v)


def decada(ano: str) -> str:
    return f"{ano[:3]}0s"


def paragrafos(rel: str) -> dict[str, str]:
    """Parágrafos "**Rótulo:** texto" do cabeçalho do relatório (antes da tabela de edições)."""
    cab = rel.split("\n| Temporada")[0]
    saida = {}
    for p in re.split(r"\n\s*\n", cab):
        if m := re.match(r"\*\*(.+?):?\*\*:?\s*(.*)", p.strip(), re.S):
            saida[m.group(1).rstrip(":")] = re.sub(r"\s*\n\s*", " ", m.group(2)).strip()
    return saida


def faixas(ed: list[dict], chave_fn) -> list[list]:
    res, atual = [], None
    for e in ed:
        v = chave_fn(e)
        if atual and atual[0] == v:
            atual[2] = e["temporada"]
        else:
            atual = [v, e["temporada"], e["temporada"]]
            res.append(atual)
    return res


def achados_abertos(slug: str) -> list[dict]:
    arq = RAIZ / "docs" / "revisao" / "achados.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return [x for x in csv.DictReader(f) if x["competicao"] == slug and x["quem_corrige"] == "coleta-asia"
                and x["situacao"] == "aberto"]


def ficha(slug: str, no_banco: set[str], commits: dict[str, str]) -> tuple[str, dict]:
    comp = json.loads((RAIZ / "data" / "coleta" / slug / "pacote" / "competicao.json").read_text(encoding="utf-8"))
    ed, part, gols, cart = ler(slug, "edicoes"), ler(slug, "partidas"), ler(slug, "gols"), ler(slug, "cartoes")
    clf, fases, art, conf = ler(slug, "classificacao_final"), ler(slug, "fases"), ler(slug, "artilheiros"), ler(slug, "conferencia")
    clubes, pub = ler(slug, "clubes"), ler(slug, "tabelas_publicadas")
    ano_de = {e["temporada"]: e["ano_inicio"] for e in ed}
    temporada_de = {p["id"]: p["temporada"] for p in part}
    com_placar = [p for p in part if p["gols_mandante"] != ""]
    total_gols = sum(num(p["gols_mandante"]) + num(p["gols_visitante"]) for p in com_placar)
    sem_jogos = [c["temporada"] for c in conf if num(c["jogos"]) == 0]
    rel = (RAIZ / "docs" / "coleta" / f"{slug}.md").read_text(encoding="utf-8")
    par = paragrafos(rel)

    out = [f"# {comp['nome']} (`{slug}`) — documentação", "",
           f"Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/{slug}/pacote/`, do "
           f"código `coleta/{slug}/` e do relatório `docs/coleta/{slug}.md` (que tem o detalhe edição a edição).", ""]

    # ---- 1. visão geral
    out += ["## 1. O que temos", "",
            f"- **Edições:** {len(ed)}, de {ed[0]['temporada']} a {ed[-1]['temporada']}; {len(sem_jogos)} sem jogos.",
            f"- **Jogos:** {len(part)} ({len(com_placar)} com placar); **gols:** {total_gols}; **gols com autor:** {len(gols)} "
            f"({pct(len(gols), total_gols)}); **cartões:** {len(cart)}.",
            f"- **Clubes:** {len(clubes)}; **artilheiros:** {len({a['temporada'] for a in art})} edições com artilheiro "
            f"({len(art)} linhas, com empates).",
            f"- **Classificação final:** {len({c['temporada'] for c in clf})} edições; **tabelas publicadas guardadas para "
            f"conferência:** {len(pub)} linhas.",
            f"- **No banco:** {'sim' if slug in no_banco else 'ainda não'}; **último commit do pacote:** "
            f"{commits.get(slug) or 'nenhum (pacote ainda não commitado)'}.",
            f"- **Observação da competição:** {comp.get('observacao') or '—'}", ""]

    # ---- 2. definição das edições, fontes e regras
    out += ["## 2. Edições, fontes e regras", "", "**Como as edições foram definidas** (docstring de `edicoes.py`):", "",
            "```", docstring(slug, "edicoes"), "```", ""]
    for rot in par:
        if rot in ("Fontes", "Regras", "Clubes", "Edições") or rot.startswith(("Até", "Tabela anual", "1912")):
            out += [f"**{rot}:** {par[rot]}", ""]

    # ---- 3. conferência
    ok = [c["temporada"] for c in conf if num(c["tabelas_conferidas"]) > 0 and num(c["tabelas_divergentes"]) == 0]
    div = [c["temporada"] for c in conf if num(c["tabelas_divergentes"]) > 0]
    sem_conf = [c["temporada"] for c in conf if c["temporada"] not in ok and c["temporada"] not in div]
    incompletas = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
                   if num(c["jogos"]) and c["jogos_esperados"] and c["jogos"] != c["jogos_esperados"]]
    out += ["## 3. Conferência", "",
            "Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a "
            "lista de campeões da Wikipédia.", "",
            f"- **Edições em que todas as tabelas fecham com os jogos:** {len(ok)}.",
            f"- **Edições com alguma tabela divergente** ({len(div)}; motivo no relatório, na edição): {', '.join(div) or 'nenhuma'}.",
            f"- **Edições sem tabela para conferir** ({len(sem_conf)}): {', '.join(sem_conf) or 'nenhuma'}.",
            f"- **Edições com menos jogos que o esperado:** {', '.join(incompletas) or 'nenhuma'}.", ""]

    # ---- 4. cobertura por década
    por_dec = defaultdict(list)
    for p in part:
        por_dec[decada(ano_de[p["temporada"]])].append(p)
    gols_dec, golsaut_dec, cart_dec = Counter(), Counter(), Counter()
    for p in com_placar:
        gols_dec[decada(ano_de[p["temporada"]])] += num(p["gols_mandante"]) + num(p["gols_visitante"])
    for g in gols:
        golsaut_dec[decada(ano_de[temporada_de[g["partida_id"]]])] += 1
    for c in cart:
        cart_dec[decada(ano_de[temporada_de[c["partida_id"]]])] += 1
    ed_dec = Counter(decada(e["ano_inicio"]) for e in ed)
    out += ["## 4. Cobertura de cada campo, por década", "",
            "Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início "
            "da edição.", "",
            "| Década | Edições | Jogos | " + " | ".join(r for _, r in CAMPOS_COBERTURA) + " | gols c/ autor | cartões/jogo |",
            "|" + "---|" * (len(CAMPOS_COBERTURA) + 5)]
    for d in sorted(ed_dec):
        ps = por_dec.get(d, [])
        cel = [pct(sum(1 for p in ps if p[c]), len(ps)) for c, _ in CAMPOS_COBERTURA]
        out.append(f"| {d} | {ed_dec[d]} | {len(ps)} | " + " | ".join(cel) + f" | {pct(golsaut_dec[d], gols_dec[d])} | "
                   + (f"{cart_dec[d] / len(ps):.1f}" if ps else "—") + " |")
    out += ["", "Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) "
            "não são coletadas.", ""]

    # ---- 5. formato
    out += ["## 5. Formato do campeonato ao longo do tempo", "", "**Número de clubes:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v} clubes" for v, a, b in faixas(ed, lambda e: e["num_clubes"])]
    out += ["", "**Pontos por vitória:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: e["pontos_vitoria"])]
    out += ["", "**Nome oficial:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: re.sub(r"\d{4}(/\d{2,4})?", "<ano>", e["nome_oficial"]))]
    out += ["", "**Formato** (fases na ordem, do edicoes.csv):", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: e["formato"])]
    por_t = defaultdict(list)
    for f in fases:
        por_t[f["temporada"]].append(f)
    out += ["", "**Fases e grupos de cada edição com mais de uma fase:**", ""]
    out += [f"- {t}: " + "; ".join(f"{f['fase']} ({f['tipo']}" + (f", {f['num_grupos']} grupos" if f["num_grupos"] else "")
                                   + (f", {f['formato_serie']}" if f["tipo"] == "mata_mata" else "") + ")" for f in fs)
            for t, fs in por_t.items() if len(fs) > 1] or ["- nenhuma"]
    out += ["", "**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos "
            "os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` "
            "do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.", ""]
    fonte_clf = Counter(re.sub(r"\(.*", "", c["fonte"]).strip() for c in clf if c["posicao"] == "1")
    out += [f"- {f}: {n} edições" for f, n in fonte_clf.most_common()]
    obs = [(e["temporada"], e["observacao"]) for e in ed if e["observacao"]]
    out += ["", "**Observações das edições:**", ""]
    out += [f"- {t}: {o}" for t, o in obs] or ["- nenhuma"]
    out.append("")

    # ---- 6. campeões, rebaixados e ajustes
    camp = Counter(e["campeao"] for e in ed if e["campeao"])
    sem_campeao = [e["temporada"] for e in ed if not e["campeao"]]
    reb = [(c["temporada"], c["clube"]) for c in clf if c["situacao"] == "rebaixado"]
    ajuste = [(c["temporada"], c["clube"], c["ajuste_pontos"]) for c in clf if c["ajuste_pontos"] not in ("", "0")]
    out += ["## 6. Campeões, rebaixados e ajustes de pontos", "", "**Títulos:**", ""]
    out += [f"- {c}: {n}" for c, n in camp.most_common()]
    if sem_campeao:
        out += [f"- Sem campeão: {', '.join(sem_campeao)}"]
    out += ["", "**Campeão e vice de cada edição:**", "", "| Edição | Campeão | Vice |", "|---|---|---|"]
    out += [f"| {e['temporada']} | {e['campeao'] or '—'} | {e['vice'] or '—'} |" for e in ed]
    rb = Counter(c for _, c in reb)
    out += ["", f"**Rebaixados marcados na classificação:** {len(reb)} em {len({t for t, _ in reb})} edições (só onde a "
            "tabela publicada marca a queda)" + (("; quem mais caiu: " + ", ".join(f"{c} ({n})" for c, n in rb.most_common(5)))
                                                if rb else "") + ".", "",
            "**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de "
            "pênaltis):", ""]
    out += [f"- {t}: {c} {'+' if not a.startswith('-') else ''}{a}" for t, c, a in ajuste] or ["- nenhum"]
    out.append("")

    # ---- 7. correções e decisões
    exp = modulo(slug, "explicacoes")
    out += ["## 7. Correções e decisões (com o motivo)", "",
            f"Registradas em `coleta/{slug}/explicacoes.py`; cada uma também aparece no relatório, na edição.", ""]
    for nome, rotulo in DICIONARIOS.items():
        v = getattr(exp, nome, None)
        if not v:
            continue
        out += [f"### {rotulo} (`{nome}`, {sum(len(x) if isinstance(x, list) else 1 for x in v.values())})", ""]
        for k, x in v.items():
            if isinstance(x, list):
                for i in x:
                    out.append(f"- **{texto_chave(k)}:** " + (f"{i['mandante']} {i['gm']}-{i['gv']} {i['visitante']} "
                                                              f"({i.get('fase', '')}, {i.get('fonte_id', '')}) {i.get('obs', '')}"
                                                              if isinstance(i, dict) else str(i)))
            else:
                out.append(f"- **{texto_chave(k)}:** {texto_correcao(x)}")
        out.append("")
    clu = docstring(slug, f"clubes_{PAIS[slug]}")
    out += ["### Identidade dos clubes", "", f"Regras em `coleta/{slug}/clubes_{PAIS[slug]}.py` (docstring abaixo; os nomes de "
            "cada fonte estão na coluna `nomes_fonte` do clubes.csv).", "", "```", clu, "```", ""]

    # ---- 8. o que não deu para coletar
    out += ["## 8. O que não deu para coletar", ""]
    for rot in par:
        if rot.startswith(("Edições sem jogos", "Edições com jogos incompletos", "Fora do pacote")):
            out += [f"- **{rot}:** {par[rot]}"]
    sem_aut = [d for d in sorted(ed_dec) if gols_dec[d] and golsaut_dec[d] < 0.5 * gols_dec[d]]
    sem_cart = [d for d in sorted(ed_dec) if por_dec.get(d) and cart_dec[d] == 0]
    out += [f"- **Edições sem jogos** ({len(sem_jogos)}): {', '.join(sem_jogos) or 'nenhuma'}.",
            f"- **Décadas com menos da metade dos gols com autor:** {', '.join(sem_aut) or 'nenhuma'}.",
            f"- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): {', '.join(sem_cart) or 'nenhuma'}.",
            "- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.", ""]

    # ---- 9. pendências
    ach = achados_abertos(slug)
    out += ["## 9. Pendências e próximos passos", ""]
    out += [f"- {p}" for p in PENDENCIAS.get(slug, [])] or ["- nenhuma"]
    if ach:
        out += ["", f"**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/{slug}.md`):", ""]
        out += [f"- {x['id']} ({x['gravidade']}) {x['item']} — {x['edicao']}: {x['o_que_a_fonte_diz'][:220]}" for x in ach]
    out.append("")

    # ---- 10. arquivos e comandos
    arquivos = sorted(p.name for p in (RAIZ / "coleta" / slug).glob("*.py"))
    baixar = [a for a in arquivos if a.startswith("baixar")]
    out += ["## 10. Arquivos e comandos", "", f"Código em `coleta/{slug}/`:", "", "| Arquivo | O que faz |", "|---|---|"]
    for a in arquivos:
        d = docstring(slug, a[:-3]).split("\n")[0]
        out.append(f"| `{a}` | {d} |")
    out += ["", f"- Fontes baixadas: `data/coleta/{slug}/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); "
            "cache da ESPN em `data/cache/espn-asia/`" + (f", do ogol em `data/cache/ogol-{slug}/`" if (RAIZ / "data" / "cache" / f"ogol-{slug}").exists() else "") + ".",
            f"- Pacote: `data/coleta/{slug}/pacote/`; relatório: `docs/coleta/{slug}.md`.",
            "- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):", "", "```"]
    out += [f"python coleta/{slug}/{a}" for a in baixar]
    out += [f"python coleta/{slug}/importar.py", f"python coleta/{slug}/conferir.py [-v temporada]   # divergências",
            f"python coleta/comum-asia/testar_carga.py {slug} <scratchpad>", "python coleta/comum-asia/documentar.py",
            "```", ""]
    resumo = {"slug": slug, "nome": comp["nome"], "edicoes": len(ed), "de": ed[0]["temporada"], "ate": ed[-1]["temporada"],
              "sem_jogos": len(sem_jogos), "jogos": len(part), "gols_autor": len(gols), "cartoes": len(cart),
              "clubes": len(clubes), "ok": len(ok), "div": len(div), "pendencias": len(PENDENCIAS.get(slug, [])),
              "achados": len(ach), "banco": slug in no_banco, "commit": commits.get(slug, "")}
    return "\n".join(out) + "\n", resumo


def main() -> None:
    import sqlite3
    import subprocess
    sys.stdout.reconfigure(encoding="utf-8")
    SAIDA.mkdir(exist_ok=True)
    con = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    no_banco = {r[0] for r in con.execute("select slug from competicao")}
    commits = {}
    for slug in LIGAS:
        r = subprocess.run(["git", "log", "-1", "--format=%h", "--abbrev=8", "--", f"data/coleta/{slug}/pacote"], cwd=RAIZ,
                           capture_output=True, text=True)
        commits[slug] = r.stdout.strip()
    resumos = []
    for slug in LIGAS:
        txt, r = ficha(slug, no_banco, commits)
        (SAIDA / f"{slug}.md").write_text(txt, encoding="utf-8")
        resumos.append(r)
        print(f"{slug}: {r['edicoes']} edições, {r['jogos']} jogos", flush=True)
    idx = ["# Coleta Ásia — documentação", "",
           "Gerado por `python coleta/comum-asia/documentar.py`. Uma ficha por competição, com tudo o que o pacote "
           "tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, "
           "o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o "
           "que não deu para coletar e as pendências.", "",
           "Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-asia/COMECE-AQUI.md`. "
           "Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-asia.md`. Achados da revisão: "
           "`docs/revisao/achados.csv` (`quem_corrige` = `coleta-asia`).", "",
           "| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | "
           "Commit | Achados abertos | Ficha |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in resumos:
        idx.append(f"| {r['nome']} | {r['edicoes']} ({r['de']}–{r['ate']}) | {r['sem_jogos']} | {r['jogos']} | {r['gols_autor']} | "
                   f"{r['cartoes']} | {r['clubes']} | {r['ok']} / {r['div']} | {'sim' if r['banco'] else 'não'} | "
                   f"{r['commit'] or '—'} | {r['achados']} | [{r['slug']}]({r['slug']}.md) |")
    idx += ["", "## Pendências de todas as competições", ""]
    for slug in LIGAS:
        for p in PENDENCIAS.get(slug, []):
            idx.append(f"- **{slug}:** {p}")
    idx += ["", "## Próximas competições", "",
            "- Fase 1 do plano único (`docs/coleta/plano-de-coleta.md`): 1ª divisão de todas as federações da AFC, na "
            "ordem do ranking de clubes da AFC (foto de 25/11/2026, no `COMECE-AQUI.md`, seção 3). Próxima: Catar "
            "(`qat-1`), com o escopo antes. Como fazer: `COMECE-AQUI.md`, seção 4.", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
