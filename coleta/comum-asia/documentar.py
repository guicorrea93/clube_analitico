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
        "JSL (1965 a 1991/92): os jogos vêm da tabela de confrontos da RSSSF, sem data, rodada nem autores dos gols (menos "
        "1988/89, com rodada e data). Fonte que resolveria: o livro oficial 'Nihon Soccer League Zenshi' (1993), citado pela "
        "Wikipédia em japonês, ou jornais da época.",
        "1966, 1971 e 1973: a tabela de confrontos da RSSSF não fecha com a tabela final por 1 a 4 gols num confronto (há "
        "duas células possíveis; explicado na edição). A mesma fonte acima resolveria.",
        "1977 a 1979: os empates foram decididos nos pênaltis e a página não diz quem ganhou cada disputa.",
        "J1: a J.League não marca os gols de pênalti (ficam como 'normal') nem dá o nome de quem fez gol contra.",
    ],
    "kor-1": [
        "23 jogos sem os autores dos gols (o boletim do portal não fecha com o placar; os autores que ele tem estão no "
        "gols_texto). Fonte que resolveria: as páginas 'NNNN년 K리그의 경기 결과' da Wikipédia em coreano (têm os autores "
        "de cada jogo; serviram para 1987 e 1990).",
        "197 estrangeiros de antes de 2013 com o nome romanizado do hangul (aproximação; a maioria só com cartões): sem "
        "nome em inglês no site oficial nem autor na RSSSF. Lista no relatório. Fonte que resolveria: a página de jogador "
        "do site da K League (não achei a chamada de dados) ou a Wikipédia em coreano.",
        "Coreanos: grafia oficial em inglês do site da K League para quem jogou de 2013 em diante, romanização revisada "
        "para os outros (Park Yun-gi, e não Park Yoon-ki, como a Wikipédia escreve). Uns poucos cortes de sílaba esquisitos "
        "vêm da grafia do próprio site (\"Jeewong\").",
        "1997: a linha do Jeju United (Puchon SK) da RSSSF (18-35) não fecha com os jogos (19-36); a RSSSF não tem os jogos "
        "de 1997 e a Wikipédia em coreano não tem a tabela.",
        "Artilheiro: a soma dos boletins fica 1 gol abaixo da lista oficial em 1984, 1993, 1997, 1999, 2005, 2006 e 2021 "
        "(gols em jogos sem autores; em 2005 a K League parece contar o playoff); em 2013, 2022 e 2023 a soma dá empate e a "
        "lista oficial desempata pelo número de jogos. Vale a lista oficial (Wikipédia).",
        "958 jogos de antes de 2013 sem rodada (o portal não dá; a rodada sai da ordem dos jogos de cada clube quando os dois "
        "batem); classificacao_rodada só de 2013 em diante.",
        "Estádios: nome traduzido por regra do hangul do portal (cidade + tipo: 월드컵 World Cup Stadium, 종합 Sports "
        "Complex...); cidade dos jogos em branco. O Sangmu de 1985 fica sem cidade (time do Exército, sem sede).",
        "2026: entra quando acabar (em 24/11 faltavam 12 jogos).",
    ],
    "ksa-1": [
        "1957/58 a 1973/74 (His Majesty's League): só campeão, vice e, quando a RSSSF tem o mesmo par, o jogo da final da "
        "Copa do Rei; sem os outros jogos nem a data. 1968/69 sem a final (o par oficial não está na lista da RSSSF). Fonte "
        "que resolveria: o relatório oficial da federação (2025), que não está publicado em detalhe.",
        "Sem os jogos da fase de liga em 1977/78-1979/80, 1981/82, 1984/85, 1985/86 e 1987/88-1996/97 (a RSSSF só tem a "
        "tabela; o ogol só tem jogos de 1999/00 em diante); 1977/78-1981/82 com tabela só de jogos e pontos, 1985/86 só a "
        "ordem. Fonte que resolveria: os jornais da época (Arab News, citado pela RSSSF) ou o arquivo antigo do Kooora (o site "
        "mudou e não mostra mais os anos antigos).",
        "Autores dos gols só onde a RSSSF tem (1974/75-2005/06, com falhas: 1997/98 sem nenhum, 2003/04 66%) e a ESPN "
        "(2022/23-2025/26, 98-100%); 2006/07-2021/22 sem autores nem cartões. Fonte que resolveria: as súmulas do site da "
        "Saudi Pro League ou o FBref/Transfermarkt.",
        "Placares diferentes entre a RSSSF e o ogol em uns 2 a 8 jogos por ano (listados em cada edição); ficou a fonte dos "
        "jogos do ano, conferida com a tabela da RSSSF. 1997/98, 2003/04, 2011/12: diferenças de 1 gol entre os jogos e a "
        "tabela da RSSSF.",
        "Datas: 36 jogos sem data (finais antigas e playoffs da RSSSF sem data).",
    ],
    "uae-1": [
        "21 temporadas sem jogos (1974/75-1992/93, menos 1989/90, e 1994/95-1996/97): a RSSSF só tem a tabela, e em 1975/76-"
        "1982/83, 1984/85, 1986/87 e 1990/91 nem a página; o ogol só tem jogos de 2006/07 em diante. Nessas, só campeão e "
        "vice ou a tabela. Fonte que resolveria: o arquivo da federação ou da UAE Pro League, ou jornais da época.",
        "2004/05: a RSSSF tem 160 dos 182 jogos (o ogol não tem o ano); a tabela não é conferida.",
        "Autores dos gols só onde a RSSSF tem (1997/98-2005/06); sem cartões, estádio e público (a ESPN não tem a liga). "
        "Fonte que resolveria: o site da UAE Pro League (uaeproleague.ae) ou o FBref.",
        "Diferenças de 1 gol entre os jogos e a tabela da RSSSF em 1998/99 e 2010/11; placares do ogol que não batem com a "
        "RSSSF em 2008/09 e 2009/10 (a tabela fecha com o ogol): listados em cada edição.",
    ],
    "irn-1": [
        "1973/74-1997/98 (17 temporadas) sem os jogos da fase de liga: a RSSSF só tem a tabela (1978/79 sem os gols; 1994/95 "
        "com 2 linhas sem vitórias, empates e derrotas) e o ogol só tem jogos de 2005/06 em diante. Nos anos de grupos e "
        "mata-mata (1970/71, 1971/72, 1989/90, 1992/93, 1994/95) só os jogos do mata-mata; a semifinal Pas Tehran x Tractor "
        "de 1992/93 sem placares. Fonte que resolveria: o arquivo da federação iraniana ou os jornais da época (Keyhan "
        "Varzeshi).",
        "2010/11 e 2011/12: a RSSSF não tem os jogos; com as correções do transfermarkt e da Wikipédia en, sobram 2 clubes "
        "com 1 gol de diferença em cada temporada (2010/11: Zob Ahan e Naft Tehran, cujos jogos batem nas 3 fontes); "
        "2010/11 Rah Ahan x Shahrdari Tabriz com mando e placar diferentes nas 3 fontes. 1998/99: a tabela oficial não "
        "fecha com os resultados (a própria RSSSF avisa).",
        "Autores dos gols só onde a RSSSF tem (1999/00 a 2005/06, completos em 2001/02, 2004/05 e 2005/06; 2002/03 com "
        "11%); 2006/07 em diante sem autores nem cartões; público só em 1999/00 e 2000/01. Fonte que resolveria: o site da "
        "liga (iranleague.ir), o Varzesh3 ou o FBref.",
        "Identidade: Foolad ≠ Jonoob Ahvaz e Damash Gilan ≠ Esteghlal Rasht pela vaga (os artigos da Wikipédia divergem "
        "entre si).",
    ],
    "qat-1": [
        "Identidade: o Al-Oruba, campeão não oficial de 1966/67 a 1970/71, fica separado do Qatar SC (decisão do "
        "Guilherme de 15/12/2026, D-29 a), como a RSSSF (títulos à parte) e o artigo do clube (a fusão com o Al-Nasour em "
        "1972 fez um clube novo, o Al-Esteqlal); a Wikipédia en (\"Qatar Stars League\") dá os 5 títulos ao Qatar SC.",
        "Só o campeão em 26 edições (1963/64 a 1978/79, 1980/81 a 1982/83, 1985/86 a 1990/91, 1992/93, 1994/95): a RSSSF "
        "não tem a página "
        "da temporada; 1979/80 só com o jogo de desempate do título; 1993/94 só com os dois primeiros. Sem os jogos "
        "também em 1983/84, 1984/85, 1991/92, 1995/96, 1997/98, 2010/11 e 2011/12 (estas duas vêm do ogol) e 1996/97 com "
        "4 rodadas. Fonte que resolveria: o arquivo da federação (qfa.qa) ou o site da liga (qsl.qa).",
        "Mando não confiável onde a RSSSF repete o mandante nos dois jogos do par (2001/02, 2002/03, 2003/04, 2006/07 e "
        "1 confronto em outros anos; muitos clubes dividem estádio). 2003/04: 1 gol a mais do Al-Sadd contra o Al-Khor "
        "nos jogos da RSSSF (a tabela e a Wikipédia en dão 1 a menos). 2010/11: Al-Sadd x Al-Sailiya com a data errada no "
        "ogol (2 jogos dos dois clubes no mesmo dia).",
        "Autores dos gols só onde a RSSSF tem (1996/97 em parte e 1999/00 a 2005/06); 2006/07 em diante sem autores nem "
        "cartões; o transfermarkt não foi baixado (as datas do ogol só são conferidas com a RSSSF). Os artilheiros que a "
        "RSSSF publica (\"Topscorers\") não foram lidos. Fonte que resolveria: o site da liga (qsl.qa) ou o FBref.",
    ],
    "tha-1": [
        "Sem os jogos em 1997 (a RSSSF não tem a página e o ogol não tem os jogos; tabela da Wikipédia) e 1998 (só a "
        "tabela); jogos incompletos em 1996/97 (43 \"known results\" e a fase final), 1999 (primeiras rodadas) e "
        "2001/02 (falta um BEC Tero Sasana x Bangkok Bank). Fonte que resolveria: o arquivo da federação (fathailand.org), "
        "o Siam Sport ou o thaileague.co.th.",
        "Tabelas que não fecham ou divergem: 1996/97 (a RSSSF repete na linha do Royal Thai Air Force os números do Royal "
        "Thai Army e avisa; a Wikipédia dá outros, que também não fecham); 1 gol de diferença entre a tabela da RSSSF e a "
        "da Wikipédia em 2004/05, 2008, 2011 e 2016; placares que diferem só da matriz da Wikipédia em 2007, 2011, 2014, "
        "2015 e 2025/26 (listados em cada edição).",
        "Identidade a confirmar: Bangkok Metropolitan Administration ≠ Rattana Bundit (o artigo do RBAC junta os dois, mas "
        "diz que o Rattana Bundit, \"newly formed club\", substituiu o BMA em 2001); Sriracha (2009 e 2011) tem dois "
        "artigos na Wikipédia (Thawiwatthana-Sriracha e Nakhon Ratchasima United) com a mesma fundação.",
        "Autores dos gols só em poucos jogos da RSSSF; sem cartões, estádio e público; o transfermarkt não foi baixado "
        "(as datas do ogol só são conferidas com a RSSSF). Fonte que resolveria: o site da liga (thaileague.co.th) ou o "
        "FBref.",
    ],
    "mas-1": [
        "Sem os jogos de 1982 a 1988 (a RSSSF só tem as tabelas da liga, que era a fase de classificação da Malaysia Cup), "
        "de 1990 a 1993 e em 2011 e 2012 (nem a RSSSF nem o ogol têm); 1989, 1994, 1995 e 1996 com parte dos jogos; 1982 "
        "só com os 3 primeiros; 1987 e 1991 só com os pontos; 1994 com a tabela de 13/08 (27 ou 28 jogos de 30). Fonte que "
        "resolveria: o arquivo da FAM (fam.org.my), o New Straits Times (arquivo) ou o Utusan.",
        "Tabelas que não fecham com os jogos da RSSSF (2001) e diferenças com a matriz da Wikipédia (2005: 28 placares, "
        "provavelmente o mando trocado em um dos dois), listadas em cada edição.",
        "Identidade a confirmar: o \"Air Force\" de 1988 (a Força Aérea) fica separado do ATM (Armed Forces), que não "
        "joga nesse ano; o Johor FA (campeão de 1991) é hoje o Johor Darul Ta'zim II, o time B do JDT.",
        "Autores dos gols só nos jogos da RSSSF que os têm; sem cartões, estádio e público; o transfermarkt não foi "
        "baixado. Fonte que resolveria: o site da Malaysian Football League (malaysianfootballleague.com) ou o FBref.",
    ],
    "aus-1": [
        "Sem os jogos da fase regular de 1984 a 1995/96 (menos 1987, em parte): a RSSSF só tem as tabelas e a fase final, "
        "e o ogol só tem 1977 a 1983 e a A-League; 1986, 1989/90 e 1990/91 sem a página da temporada (só a tabela). "
        "Fonte que resolveria: o arquivo da Football Australia, o Ozfootball.net ou os jornais (Trove).",
        "Diferenças de placar com a matriz da Wikipédia em 1977 e 1983 (listadas em cada edição); 2000/01 com o Carlton "
        "fora da tabela e todos os jogos dele dados por 3-0 ao adversário.",
        "Identidade a confirmar: o Brisbane Lions (Queensland Lions, ainda em atividade) fica separado do Brisbane Roar, "
        "embora o artigo do Roar diga \"founded 1957 as Hollandia-Inala\"; o \"Newcastle United\" de 1984 fica com o "
        "Rosebud United (que tomou a vaga do KB United em 1984).",
        "Autores dos gols só nos jogos da RSSSF que os têm; sem cartões, estádio e público; o transfermarkt não foi "
        "baixado. Fonte que resolveria: o site da A-League (keepup.com.au) ou o FBref.",
    ],
    "uzb-1": [
        "Jogos que faltam: 1997 (a RSSSF começa na rodada 8: 64 jogos), 1996 (3), 1999 (1), 2000 (10) e 2001 (11; adiados "
        "sem o jogo depois); o ogol só tem jogos de 2008 em diante. Fonte que resolveria: o arquivo da PFL (pfl.uz), o "
        "Sport-Express ou o football.uz.",
        "2001: 4 pares com o mesmo mando duas vezes e dois jogos do Academia (rodada 33) e do Neftchi (rodada 34) na mesma "
        "rodada, como na RSSSF; 1995: o Nurafshon 0-3 Neftchi dado com a data de outro jogo do Neftchi. Tabelas da RSSSF "
        "com 1 gol de diferença dos jogos em 2005, 2011 e 2012 (listadas em cada edição).",
        "Identidade a confirmar: o Guliston de 2000 (a RSSSF diz que o Yangiyer mudou para Guliston e trocou de nome; fica "
        "com o Guliston, como no artigo dele); Kimyogar Chirchiq = Chirchiq FK (1992-1995); Kimyogar Olmaliq (1992) "
        "separado do OKMK; o Kokand (até 2011) separado do Kokand 1912 (revivido em 2012; refundação, D-29 a).",
        "Autores dos gols só nos jogos da RSSSF que os têm (quase nenhum de 2010 a 2021); sem cartões e estádio. Fonte que "
        "resolveria: o site da PFL (pfl.uz) ou o FBref.",
    ],
    "chn-1": [
        "De 1951 a 1992 quase sem jogos (a RSSSF só tem as tabelas; finais, desempates e jogos de colocação em 1953, 1955 e "
        "1956; 1993 quase todos); classificação parcial em 1953 (só o pódio da Wikipédia), 1961 (só o grupo final), 1963 "
        "(sem o 11º e o 12º); 1976 e 1983 sem classificação. Fonte que resolveria: o arquivo da CFA ou o Zhongguo Zuqiu "
        "Yundongshi (citado pela RSSSF).",
        "Identidade a confirmar (1951-1993): o Beijing Youth de 1961 a 1963 como o Beijing (Guoan); o Shanghai como o "
        "Shanghai Shenhua; Henan e Hebei (seleções de província) separados do Henan FC e do Hebei FC.",
        "Diferenças de placar RSSSF x ogol que nenhuma terceira fonte resolve (2005, 2007: a ida e a volta trocadas numa das "
        "duas; 1999: Chongqing x Shandong, 0-0 no ogol e 0-1 na RSSSF, sem data), listadas em cada edição; 2002 com 209 dos 210 "
        "jogos (só a RSSSF).",
        "2020: a classificação sai das disputas de colocação (a RSSSF não dá a tabela final); 2021: o Dalian Pro e o Qingdao "
        "FC foram para a repescagem (fora do pacote) e ficam sem a marca de rebaixado.",
        "Autores dos gols só de 2001 a 2010 (a RSSSF de 1994 a 2000 e de 2011 em diante não tem); sem cartões e estádio. Fonte "
        "que resolveria: o site da CSL (csl-china.com), o sina.com.cn ou o FBref.",
    ],
    "irq-1": [
        "Temporadas em fases (parte 2): 1988/89 sem os resultados de três dos quatro grupos regionais (só o de Bagdá; os "
        "outros 12 clubes estão na classificação sem números); 2003/04 abandonada na primeira fase; jogos que faltam na "
        "RSSSF (2003/04, 2010/11 Samarra x Zakho); pares com o mesmo mando nos dois jogos (23, como na RSSSF: campo neutro "
        "ou erro da lista, sem fonte para decidir).",
        "Diferenças de gols entre os jogos e a tabela da RSSSF que nenhuma fonte resolve: 2004/05 (Karbala e Al-Sinaa, 1 "
        "gol) e 2010/11 (Diwaniya 3-2 Al-Hasanain, com os autores, contra a tabela).",
        "Muitos jogos sem data (os que só a tabela de confrontos da RSSSF tem, de 1980/81 a 1999/00; os da matriz da "
        "Wikipédia em 1979/80, 1989/90 e 2011/12); 1974/75 sem as datas na RSSSF. Fonte que resolveria: o arquivo da IFA "
        "ou o kooora.com.",
        "1991/92: os jogos da lista da RSSSF não fecham a tabela dela (22 pontos de erro em 8 clubes; a própria RSSSF avisa "
        "que o mando nem sempre segue a ordem); 1992/93: cinco clubes saíram depois da rodada 46 e os que entraram ficaram "
        "com a campanha deles (sem linha na classificação para os que saíram).",
        "Autores dos gols só nos jogos da RSSSF que os têm (poucos); sem cartões e estádio.",
    ],
    "jor-1": [
        "Só o campeão de 1944 a 1966 (nenhuma fonte tem as tabelas) e em 1992/93 e 1994/95 (as tabelas da Wikipédia estão "
        "sem fonte e a de 1993/94 contradiz a RSSSF); 1993/94 só com os dois primeiros; 1970 a 1979, 1991/92, 1995/96, "
        "1996/97, 1997 e 2010/11 só com a tabela (sem os jogos). Fonte que resolveria: o arquivo da federação jordaniana "
        "(JFA) ou o kooora.com.",
        "Jogos de 1980 a 1990 sem data (só a tabela de confrontos da RSSSF); 2011/12 da matriz da Wikipédia, sem data e "
        "com 2 jogos a menos; 2012/13, a rodada 15 sem data (a RSSSF repete a da 14).",
        "Identidade a confirmar: Shabab Al-Ordon = Al-Qadisiya (o clube é de 2002, \"originated from\" o Al-Qadisiya; a "
        "RSSSF conta os dois títulos sob um só nome); pares com o mesmo mando nos dois jogos em 1998 a 2006/07 (como na "
        "RSSSF).",
        "Diferenças da tabela da RSSSF com os jogos dela (1984: Al-Nasr e Ain Karem; 1998: Shabab Al-Hussein, 13 jogos "
        "com 3-4-5), sem outra fonte.",
    ],
    "vie-1": [
        "1980 a 1996 com pouco: 1980 a 1985 pela RSSSF (os jogos dos grupos sem data; a tabela agregada dela não fecha "
        "com os jogos em 1982/83, 1984 e 1985); 1986 a 1996 pela Wikipédia (as tabelas dos grupos, sem os jogos; só o "
        "mata-mata; 1990 e 1993/94 só com as posições ou a lista; 1992 só a semifinal e a final; 1995 só a ordem e a "
        "final). Fonte que resolveria: o arquivo da VFF (vff.org.vn/uploads/docs/<ano>.pdf).",
        "Vice de 1991 pela Wikipédia (Quảng Nam-Đà Nẵng; a lista da RSSSF dá o Công An Hải Phòng): a confirmar.",
        "1998 sem os jogos (nenhuma fonte tem) e 1997 com um jogo só (a RSSSF tem a tabela de junho e um jogo da 22ª "
        "rodada): as duas com a tabela da Wikipédia (fonte VFF). 2011 e 2012 sem os jogos na RSSSF (só a tabela): os do "
        "ogol, conferidos com a matriz da Wikipédia. Fonte que resolveria: o arquivo da VFF (vff.org.vn) ou o "
        "bongdaplus/vnexpress.",
        "Identidade a confirmar: Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An TP Hồ Chí Minh de 2025/26; Thanh Hóa = o "
        "clube de 1962 (o atual entrou em 2010 na vaga do Viettel); Navibank Sài Gòn = Quân Khu 4; Hà Nội (1956) na vaga "
        "do Hòa Phát em 2012. Separados contra a RSSSF: Công An Hà Nội (1956) ≠ Công An Hà Nội (refundado em 2008).",
        "Diferenças de 1 gol entre a tabela da RSSSF e os jogos em 2003 (Ngân hàng Đông Á) e 2012 (4 clubes); 2008, o "
        "Sông Lam Nghệ An com 3 gols contra a mais na tabela (punição); 1999/00, os dois Đà Nẵng x Công An Hà Nội (1956) "
        "com o mesmo mando (como na RSSSF). Autores só de 2004 a 2007 e em parte de 2009.",
    ],
    "sgp-1": [
        "1975 a 1978, 1980, 1981, 1987, 1988 e 1990 ficaram só com o campeão (e o vice da Wikipédia de 1975 a 1981), e "
        "1993 e 1995 só com os primeiros colocados; as tabelas finais estão no Straits Times (NewspaperSG, "
        "eresources.nlb.gov.sg), citado pela Wikipédia, e no fórum GIFFA.",
        "2003: o Singapore Armed Forces x Tampines Rovers adiado (\"p-p\", 13/08) não tem placar na RSSSF (pela tabela, "
        "1-3); 2005: o Home United 3-2 Balestier Khalsa (31/05) é 3-3 nas tabelas da RSSSF e da Wikipédia; o Straits "
        "Times da época resolveria os dois.",
        "Lion City Sailors = Police SA (título de 1985) a confirmar: o artigo do clube conta a história desde 1945, mas a "
        "RSSSF conta o título à parte e há uma Police SA amadora na SFL de hoje; o mesmo vale, em menor grau, para Tiong "
        "Bahru CSC = Tanjong Pagar United e Balestier United = Balestier Khalsa.",
        "Autores dos gols só de 2002 a 2009 (cheios em 2002 a 2005 e em 2008) e na final de 1996; sem cartões; os autores "
        "de 2010 em diante estariam nos boletins do site da liga (spl.sg) ou no Soccerway/transfermarkt.",
        "2011 com as datas do ogol (a RSSSF não tem os jogos), que às vezes grava o dia seguinte nos jogos da noite; o "
        "transfermarkt (comum-asia/transfermarkt.py) daria as datas certas.",
    ],
    "idn-1": [
        "Galatama: a RSSSF só tem a tabela final de 1982/83, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990 e 1992/93; de "
        "1980/82 tem só os 34 jogos do Cahaya Kita; de 1983/84, só os participantes dos grupos e o mata-mata. Resolveriam "
        "os jornais da época (Pikiran Rakyat, Kompas) ou um anuário da PSSI.",
        "Liga Indonesia: sem os jogos das primeiras fases de 1993/94, 1995/96, 1996/97 e 1997/98 (só as tabelas dos "
        "grupos). Resolveriam a Wikipédia em indonésio ou o arquivo da PT Liga Indonesia.",
        "ISL 2010/11 e 2011/12 sem as datas, e 2010/11 com 195 dos 210 jogos: a RSSSF só tem a tabela, o ogol não tem os "
        "jogos e os que entraram vêm da matriz da Wikipédia. Resolveriam o transfermarkt ou o worldfootball.",
        "1999/00: 10 clubes com 1 gol de diferença entre os jogos e a tabela da RSSSF (igual à da Wikipédia); os mandos "
        "repetidos de 1990/92 e de 1994/95 e as datas duplicadas de 24/02/1991 e 29/11/1998 também precisam de uma "
        "terceira fonte (imprensa da época).",
        "Identidades a confirmar: Sriwijaya ≠ Persijatim, Bali United ≠ Putra Samarinda, Madura United ≠ Pelita Jaya, "
        "Persikabo 1973 ≠ Persiram Raja Ampat e Gresik United ≠ Petrokimia Putra; sem cartões em todas as edições "
        "(nenhuma fonte acessível os tem).",
    ],
    "cam-1": [
        "1982 a 1999 e 2002 só com o campeão: nenhuma fonte acessível tem vice, tabela ou jogos (a RSSSF diz \"1966-82 not "
        "known\" e só lista os campeões); resolveria o arquivo da federação (FFC) ou jornais cambojanos da época (Réalités "
        "Cambodgiennes, Cambodge Soir).",
        "2005 a 2008 com jogos e tabelas parciais (30, 22, 24 e 75 jogos; 2005 só o topo da tabela, 2006 só a tabela da "
        "4ª rodada de 9, 2007 só jogos, saldo e pontos; 2008 com os gols de jogos sem placar faltando) e 2000 sem os "
        "jogos da primeira fase; resolveriam os arquivos do Cambodge Soir, do Phnom Penh Post e do nationalradio.com "
        "citados pela RSSSF.",
        "Mando não confiável em 2008 e 2009 (RSSSF) e em 2011 (ogol): o mesmo mandante nos dois turnos em 20, 33 e 20 "
        "pares; em 2014 o ogol inverte o mando de 31 jogos (fica o da RSSSF); resolveria uma matriz de resultados "
        "(Soccerway ou os boletins da FFC).",
        "Identidades a confirmar: Kampong Cham (2019) = campeão de 1988 (Kampong Cham Province); Ministry of Defense "
        "(1985, 1986, 1993) = Royal Cambodian Armed Forces (o artigo do clube diz que sim; a RSSSF conta à parte); Chhlam "
        "Samuth x Wat Phnom (o ogol usa o mesmo código); um histórico oficial da FFC ou dos clubes resolveria.",
    ],
    "oma-1": [
        "2025/26: só o ogol tem os jogos. Dois jogos foram corrigidos pelo Sportytrader e pelo Sportradar, e 5 mandos "
        "foram virados por inferência, pela tabela da RSSSF. Uma fonte com o calendário completo (Sportradar statshub ou "
        "o site da OFA) confirmaria esses jogos e o par Sohar x Sur, que tem o mesmo mando nos dois jogos.",
        "2010/11: os jogos vêm só da matriz da Wikipédia, que não fecha a tabela da RSSSF em 3 clubes (Al-Oruba de Sur, "
        "Ahli Sidab, Al-Tali'aa). Uma terceira fonte com os jogos (goalzz/soccerway arquivados) resolveria.",
        "De 1998/99 a 2002/03 ficam 32 pares com o mesmo mando nos dois jogos (19 em 2002/03), e não há matriz nem ogol "
        "nessas temporadas. 2001/02 tem só 58 dos 90 jogos e a tabela final só dos 3 primeiros. Faltaria uma fonte da "
        "época (jornais omanenses, Times of Oman).",
        "As 15 temporadas sem página na RSSSF (1975/76 a 1982/83, 1984/85, 1986/87, 1988/89 a 1990/91, 1992/93 e 1993/94) "
        "têm só o campeão. As tabelas de 1987/88, 1991/92, 1995/96 e 1997/98 não têm jogos, e a de 1997/98 tem erro na "
        "linha do Al-Oruba. Faltaria o arquivo da Oman Football Association.",
        "A confirmar com o Guilherme: Muscat = Rowi, Ahli Sidab = Al-Ahli e Nizwa = Nazwa (fusões que o projeto trata "
        "como continuidade, mas que a RSSSF conta à parte). Falta ainda a cidade do Al-Bashaer.",
    ],
    "kuw-1": [
        "Sem jogos (só a tabela final): 1961/62 a 1982/83, 1992/93, 1994/95 e 1997/98 e as primeiras fases de 1991/92, "
        "1993/94, 1995/96 e 1996/97. A RSSSF e a Wikipédia não têm os jogos e o ogol só tem de 2004/05 em diante; "
        "resolveria um arquivo de jornal kuwaitiano (Al-Qabas, Al-Anba, Al-Rai) ou o site da federação (KFA).",
        "1995/96: da segunda fase a RSSSF só tem 12 dos 30 jogos (rodadas 7 a 10, sem data, com os autores abreviados); "
        "1999/2000: a 14ª rodada do grupo do rebaixamento repete a 7ª; 2001/02: falta 1 gol do Al-Sahel nos jogos (a "
        "tabela dá 15, os jogos 14). Uma terceira fonte com os jogos (goalzz.com, citada pela RSSSF, ou o arquivo da KFA) "
        "resolveria.",
        "Mandos repetidos sem segunda fonte (o par com os dois jogos com o mesmo mando na lista da RSSSF) em 1998/99, "
        "1999/2000, 2000/01, 2018/19 e no grupo do rebaixamento de 2022/23; o ogol só cobre de 2004/05 em diante e, em "
        "2018/19 e 2022/23, só parte da temporada.",
        "Autores dos gols só de 1999/2000 a 2005/06 (quase nenhum em 2002/03); sem cartões. A RSSSF não tem os de outras "
        "temporadas e o ogol não os mostra no calendário; as fichas de jogo do ogol (de 2004/05 em diante) ou o "
        "kooora.com resolveriam.",
        "A confirmar: o Al-Tadamon de depois da falência de 2015/16 como o mesmo clube; o artigo da Wikipédia em árabe ou "
        "o site do clube diriam se houve refundação.",
    ],
    "bhr-1": [
        "Al-Najma x Al-Arabi (campeão de 1974/75): o título conta para o Al-Najma pela linhagem do artigo em árabe do "
        "clube (jornal Al-Ayam, 2023) e do artigo da liga em inglês, mas a RSSSF lista o 'Al-Arabi' à parte; uma fonte da "
        "federação (BFA) ou o kooora confirmariam.",
        "2011/12: faltam 4 dos 90 jogos (Al-Hidd x Manama Club, Al-Hidd x Al-Ahli, Al-Hala x Al-Ahli, Al-Hala x East "
        "Riffa), porque a RSSSF só tem a tabela e a matriz da Wikipédia tem um placar que não fecha; o kooora ou o goalzz "
        "da época resolveriam.",
        "2000/01 só tem o 1º turno (66 de 132 jogos) e 1994/95 só 6 resultados; 1983/84, 1984/85, 1988/89, 1995/96, "
        "1997/98 e 2010/11 não têm jogos; os arquivos do jornal Al-Ayam/Akhbar Al-Khaleej ou o kooora poderiam completar.",
        "Sem cidade conhecida: Al-Nasr (Bahrein), campeão de 1958/59, e Al-Khaleej (Bahrein), de 1988/89; o kooora ou a "
        "lista de clubes do Ministério da Juventude e Esportes do Bahrein dariam a cidade.",
        "Pontos sem explicação na RSSSF: Qalali com +1 na 1ª fase de 1999/00 e Al-Muharraq com +4 em 2007/08 (a Wikipédia "
        "copia com '?'); a imprensa da época explicaria.",
    ],
    "tkm-1": [
        "Faltam jogos em 1995, 2000 e 2001 (só há a tabela final), em 1996 (4 de 127), 1997/98 (80, sem a tabela final), "
        "1998/99 (52 de 144) e em 2002, 2004, 2006 e 2008 (143/144, 121/180, 80/112, 85/110). O ogol não tem jogos antes "
        "de 2012; resolveriam as fontes russas (footballfacts.ru, KLISF, ru.wikipedia, 'Чемпионат Туркменистана по "
        "футболу') ou a imprensa turcomena da época.",
        "Identidade a confirmar: Şagadam = Khazar Krasnovodsk/Türkmenbaşy (a RSSSF de 1993 tem os dois, em divisões "
        "diferentes; o artigo do Şagadam conta o Hazar na história do clube); Pagtaçy Çärjew = Hlopkovik Chardzhou "
        "(1994); o 'Balkan' da fase preliminar de 1997/98 ficou como um clube à parte. Resolveriam os artigos da "
        "ru.wikipedia ou o site da federação (ff.gov.tm).",
        "1992: a tabela de confrontos dá 3 gols a menos ao Nebitçi do que a tabela final (três casas com 1 gol a menos, "
        "sem saber quais); 2003: um dos três Asudalyk x Şagadam com o Asudalyk em casa deve ter o mando trocado. "
        "Resolveria um jornal da época ou o KLISF.",
        "Sem cartões em nenhuma temporada e sem autores de 2008 a 2024 (a RSSSF não os dá; o ogol só tem os placares). As "
        "fichas de jogo do ogol ou do site da federação resolveriam.",
        "1997/98: a tabela final de 28 rodadas não existe (RSSSF: 'Final table unavailable'; a da Wikipédia não fecha); "
        "ficou a de 20 rodadas.",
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
        "Identidades a confirmar com a HKFA ou com os clubes: Sun Hei = Michelotti = Voicelink; Metro Gallery separado do "
        "Fourway Rangers; o Po Chai Pills de 2000/01; os três Xiangxue Pharmaceutical; o país CHN do R&F (Hong Kong).",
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
        "L'Orient ou do livro de Sakr (1992), citado pela Wikipédia; a confirmar também o Al-Irshad de 2007/08 (= Shabab "
        "Al-Bourj?) e a Jeunesse sportive de 1962/63 (= Shabiba Mazraa?).",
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
        "Identidade a confirmar com fonte do clube ou da federação (kfu.kg): a volta do Alga em 2010 e do Ala-Too em 2012 "
        "(refundação ou o mesmo clube), o Erkin Farm de 2001 no Dinamo Bishkek, e o Dinamo Osh de 1995 (o Alai-Oshpirim "
        "renomeado, pela RSSSF, ou um clube novo, pela Wikipédia).",
    ],
    "tjk-1": [
        "De 1992 a 1996 só a tabela final, e de 1997 a 2003 e em 2006 só parte dos jogos (a RSSSF tem os \"Known "
        "results\"); jornais da época (Varzish Sport) ou o arquivo da federação (fft.tj) completariam.",
        "2011: os jogos são os do ogol, que não fecham a tabela da RSSSF em 3 clubes (Energetik, Khayr Vahdat, CSKA "
        "Pamir) e têm 3 datas erradas; uma segunda fonte com os jogos (fft.tj, transfermarkt) resolveria.",
        "Autores dos gols quase só em 2000, 2022, 2025 e 2026 (e em parte de 2004, 2005, 2007 e 2008); os boletins da "
        "federação (fft.tj) ou o transfermarkt teriam os outros anos; sem cartões em nenhuma fonte.",
        "Identidades a confirmar: o Pamir Dushanbe de 1992 a 1995 separado do CSKA Pamir (a Wikipédia junta os dois e dá "
        "a ele os 2 títulos), o Istaravshan e o Hulbuk Vose um clube só apesar das paradas, Khuja Karim = Safarbek "
        "Karimov e Umed = Samar-Umed; os artigos da Wikipédia em russo e tajique ou a federação resolveriam.",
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
        "Identidades a confirmar: Jing-feng = Ming Chuan (1989 a 1993); o Tainan City de 2012 a 2014 = Taiwan Steel (ou o "
        "Taipei PEC renomeado); Taipei County Hanchuang ≠ Ming Chuan; Air Source = Hang Yuan. Resolveriam a Wikipédia em "
        "chinês (zh) dos clubes e a CTFA.",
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
        "Identidade a confirmar com o Guilherme: Barada (1926) ≠ Barada (1992) (refundação pela Wikipédia; a RSSSF dá os "
        "títulos ao clube de hoje, \"temporarily known as Thowra\"); e a cidade em português (Al-Ittihad de Alepo, e não de "
        "Aleppo).",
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
        "Identidade a confirmar: Myawady (2009) x Tatmadaw x Mawyawadi; Banner x Myanmar Railways (\"renamed or merged "
        "into MRT\", 2006); Royal FC (1999/00) x Royal Eleven (2007/08).",
    ],
    "mng-1": [
        "Os anos de 1955 a 1995 têm só o campeão (e o pódio em 5 anos): a RSSSF não tem as tabelas e diz 'not known' para "
        "1956-63, 1986 e 1991-93; os jornais mongóis da época (Novosti Mongolii, Unen) ou a MFF poderiam completar.",
        "De 1996 e de 1998 a 2002 só os três primeiros, e de 2004 e 2005 só o mata-mata; a fonte da RSSSF "
        "(mujweb.cz/maramara, de Hans Schöggl) ou o arquivo da MFF poderiam dar as tabelas.",
        "Sem data: 1997, 2003 e 2006 inteiros, as semifinais de 2005, a final de 1989 e um jogo de 2009 (data da RSSSF "
        "errada); o mando de 1997, 2003 e 2008 não é conhecido (a lista repete a ordem do 1º turno). A Wikipédia em "
        "mongol ou o site da MFF poderiam resolver.",
        "Identidade a confirmar: Darkhan (1968 e 2005/06), Zamchin (1978 e 2006) e Udriin Od = Ordiin-Od = Odriin-Od; ITR "
        "Bank (1997) x ITI Bank-Bars (1999). Os artigos dos clubes na Wikipédia em mongol poderiam decidir.",
        "2008: a RSSSF dá -3 pontos ao Ulaanbaataryn Unaganuud e +3 ao Mazaalaynuud sem motivo (talvez o 3-1 da 12ª "
        "rodada dado ao Mazaalaynuud); sem cartões e com poucos autores de gol fora de 2003 em todas as temporadas.",
    ],
    "bhu-1": [
        "De 1996 a 2000, em 2002, 2004 e 2006 só há o campeão, e em 2003, 2005, 2007 e 2008 a tabela é sem os gols ou "
        "parcial, com 5 a 10 jogos. Resolveriam o arquivo do jornal Kuensel (kuenselonline.com) ou o arquivo da federação "
        "(bhutanfootball.org).",
        "Identidade a confirmar: Tensung = Royal Bhutan Army (a lista de fundação da RSSSF de 2022 traz os dois "
        "separados); Phuentsholing City = Phuentsholing FC (a lista de fundação dá 2017 ao City); Samtse de 2024 e 2025 = "
        "o de 2012/13 (o quadro da Wikipédia diz '2023 (refounded)', sem fonte); Druk United de 2003 = o de 2014 "
        "('revived 2009'). Resolveriam o diretório de clubes da BFF ou a Kuensel.",
        "Sem autores dos gols e sem cartões de 2009 a 2026: a RSSSF não os dá e o ogol só tem os placares. As fichas de "
        "jogo do ogol, do soccerway ou do Facebook da BFF/BPL resolveriam.",
        "1986, 2009 e 2010: o mando não é conhecido (todos os jogos em Thimphu, e a lista da RSSSF põe o mesmo clube na "
        "frente nos dois jogos de 19 pares em 2009 e em 2010); 1986 também não tem as datas. A Kuensel da época "
        "resolveria.",
        "O ogol não tem a National League de 2014 e está incompleto em 2017, 2018, 2019 e 2021; o 2016 tem o Paro United "
        "x Druk United em 03/06, um mês antes da 1ª rodada (a RSSSF dá o mesmo dia, e não há terceira fonte).",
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
        "Identidade a confirmar: o Chandongcha campeão de 1989 é o Chadongcha de Chongjin (mesmo nome em coreano e mesma "
        "cidade, mas nenhuma fonte liga os dois de forma explícita); a Wikipédia em coreano ou a enciclopédia da KBS "
        "sobre o futebol do Norte poderiam confirmar.",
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
        "A confirmar a identidade de Thoddoo FC = Kalhaidhoo ZJ (renomeado e mudou de ilha) e de Mahibadhoo ZG = "
        "Mahibadhoo ZJ; a FAM ou os artigos dos clubes em divehi resolveriam.",
        "Diferenças que ficaram com a RSSSF: o Victory de 2014 (8-2-9 na Wikipédia), 4 placares das caixas de 2018 e o "
        "Eagles x Maziya de 2023 (0-0 no ogol); um relatório de jogo resolveria.",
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
        "Identidade a confirmar (artigos em árabe da Wikipédia ou o site da federação): o Silwan campeão de 1976/77 x o "
        "Silwan fundado em 1992; o Al-Bireh Group de 1976/77 x o Mosaset Al-Bireh; o Shabab Azzaririya de 1981/82; o "
        "Al-Islam de 2005/06 como Islami Bethlehem.",
        "Nenhuma fonte tem os autores dos gols nem os cartões; o kooora.com tem as súmulas das temporadas recentes. Em "
        "2009/10 o Jabal Al-Mukaber x Hilal Al-Quds tem o mesmo mando nos dois turnos, sem outra fonte para decidir.",
    ],
    "bru-1": [
        "As tabelas de 2002 são parciais: a RSSSF não tem 9 dos 56 jogos da 1ª fase nem 9 dos 28 da 2ª (um deles, Army x "
        "Kasuka, só com o vencedor). As tabelas finais dos grupos e os placares que faltam podem estar nos PDFs da Pelita "
        "Brunei de 2002 (pelitabrunei.gov.bn, Arkib Dokumen).",
        "1984 a 1993 têm só o campeão: não há vice, tabela nem jogos do playoff entre os campeões distritais. A fonte da "
        "RSSSF é [Grü 07]; um arquivo do Borneo Bulletin ou da Pelita Brunei resolveria. A final da President's Cup de "
        "1984 (ABDB 1-0 Belait District) está só na observação.",
        "Identidades a confirmar (clubes_bru.py): Kasuka de 2002 a 2007/08 = o de 2016 em diante (reformed in 2014; o "
        "ogol dá outro código); Najip I-Team x Bakes (compra de 2018, a RSSSF diz renamed). Os sites dos clubes ou da "
        "FABD (the-fabd.com) resolveriam.",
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
        "Identidades a confirmar: Vientiane FC = Vientiane Capital (o escopo separava os dois), Vientiane Municipality x "
        "Vientiane FC, CSC Champa x SHB Vientiane, Savannakhet FC de 2025/26 x Savan United, Luang Prabang FC x Luang "
        "Prabang United e a data de fundação do Lanexang United; a LFF ou os artigos em lao dos clubes resolveriam.",
        "Não há autores de gol fora de 3 jogos de 2003 e 1 de 2010, nem cartões; as caixas de jogo da Wikipédia não "
        "existem para a liga e o ogol não foi aberto jogo a jogo.",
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
        "Identidade a confirmar: as seleções de base de 2006 a 2011 e o MFA Development como um clube só; o Leng Ngan de "
        "1992/93 = o de 2000/01; a página do Leng Ngan, do Hap Kuan e do Wa Seng não existe na Wikipédia em inglês.",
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
        "A identidade de três clubes fica a confirmar: Shiva = Shiwa (vice de 1984); o Toofan Herat (o Sarrafan renomeado "
        "em 2026) à parte do Toofan Harirod da APL; o Ariana Khost (2026) à parte do Ariana de Cabul. Os artigos dos "
        "clubes ou a imprensa afegã decidiriam.",
        "O ogol não tem 2021 nem de 2024 em diante, e em 2016 e 2017 só tem o mata-mata. A ACL de 2026 não tem artigo na "
        "Wikipédia: a ACL de 2024/25 a 2026 fica só com a RSSSF (mais a Wikipédia em 2024/25 e 2025).",
    ],
    "nep-1": [
        "As 29 edições de 1954/55 a 1998 sem tabela (só o campeão) e as tabelas de 1981/82 (só o pódio) e 1985 (só os 4 "
        "primeiros): os arquivos da ANFA ou dos jornais nepaleses (The Rising Nepal, Gorkhapatra, Kathmandu Post) "
        "resolveriam.",
        "Identidade a confirmar: a \"Police Force\" de 1955/56 e 1956/57 e o \"Army XI\" de 1957/58 entram como Nepal Police "
        "Club e Tribhuvan Army Club (a Wikipédia junta, a RSSSF conta à parte). O Annapurna Club fica separado do "
        "Ranipokhari (a Wikipédia cita uma fusão sem fonte). O site da ANFA ou a história dos clubes resolveria.",
        "1997: a tabela da RSSSF não fecha nos pontos do Three Star (24 com 8-3-0) e do Friends Club (15 com 7-1-3), e a "
        "causa não é conhecida. Os jogos de 1997 (ou outra fonte da tabela) resolveriam.",
        "2000: os jogos estão sem a data (a RSSSF dá só o intervalo de cada rodada), e 7 jogos têm os autores "
        "incompletos. Faltam os autores de 2005/06 a 2023 (menos o 8-9 de 2006): o goalnepal.com ou as caixas de jogo da "
        "Wikipédia resolveriam.",
        "2023: o caso Jawalakhel x Three Star (3-0 dado em 2025, revogado pelo Tribunal de Patan em 25/02/2026) foi "
        "mandado julgar de novo pela ANFA. Se sair decisão nova, rever o placar e a tabela (explicacoes.CAMPO).",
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
        "Identidade a confirmar: o Al-Samoun (Shihr) de 1990/91 a 1991/92 = o Samoon de 2023/24; o Al-Salam do grupo de "
        "Mukalla de 2019/20 = o Al-Salam de Al-Garfa. As cidades do Al-Ain, Al-Intilaq, Al-Fath e Al-Tadamun \"(Iêmen)\", "
        "da fase regional de 2019/20, também faltam. As páginas dos clubes no kooora resolveriam.",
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
        "Identidade a confirmar: o Karachi Greens de 1984 como Karachi B (nenhum dos dois times de Karachi foi finalista) "
        "e os segundos times \"B\" das seleções de 1997 a 2003 (regra do agente).",
    ],
    "gum-1": [
        "De 1990 a 1997 só há o campeão, e de 1998 e 1999 o campeão e o vice, sem o placar da final geral: a RSSSF não "
        "tem as páginas; o arquivo do Pacific Daily News (o jornal de Guam) ou o site antigo da GFA (guamfa.com no Web "
        "Archive) poderia dar as tabelas e as finais.",
        "De 2000 a 2006 os dados são falhos: muitos jogos sem placar na RSSSF (bt, lt, drw, w/o; a fase regular da Spring "
        "de 2002 sem nenhum placar; a Spring de 2000 só com o campeão) e tabelas parciais ou presumidas; o Pacific Daily "
        "News e as notas da GFA resolveriam.",
        "Identidades a confirmar: Tigers FC (Guam) como um clube só de 2002-2006 e 2024; University of Guam = Tumon FC "
        "University of Guam (2024); Anderson Bombers = Wild Bill's II (a RSSSF de 2007/08 chama o Big Navy de Wild Bill's "
        "II); Carpet Masters como sucessor do Tumon Taivon (deixado à parte).",
        "Autores dos gols só nas finais de 2017/18 e de 2024; os PDFs de estatísticas da GFA (citados pela Wikipédia, no "
        "Web Archive) dariam os autores e os artilheiros, inclusive o de 2026, que nenhuma fonte tem.",
        "O ogol não tem jogos de 2015/16, 2016/17 e 2019/20 e tem só 28 dos 60 jogos de 2025: a conferência dessas "
        "edições ficou só com a Wikipédia (até 2019/20).",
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
        "Identidade a confirmar: se o Men's Development Team 1 de 2025 é o Development Team de 2024 e 2026, se o Korean "
        "One de 2006/07 é outro clube que o KFAS, e se o Wild Bill's deve aparecer com o nome sem patrocinador "
        "(Independents FC); um artigo da NMIFA ou dos jornais sobre os clubes resolveria.",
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
        r = subprocess.run(["git", "log", "-1", "--format=%h", "--", f"data/coleta/{slug}/pacote"], cwd=RAIZ,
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
