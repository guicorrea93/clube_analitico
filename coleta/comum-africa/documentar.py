"""Gera a documentação completa da coleta África em coleta/comum-africa/documentacao/.

Uma ficha por competição (<slug>.md) e o índice (README.md). Tudo sai do que existe de fato:
- do pacote (data/coleta/<slug>/pacote/): o que cada campo cobre, década a década; formato do campeonato ao longo do
  tempo; campeões, vices, rebaixados e ajustes de pontos; artilheiros; conferência com as tabelas publicadas;
- do código (coleta/<slug>/): como as edições foram definidas (docstring de edicoes.py), identidade dos clubes (docstring
  de clubes_<pais>.py) e todas as correções e decisões com o motivo (explicacoes.py: EXTRAS, CONSERTA_TEXTO, CORRIGE,
  TABELAS_FORA, EXPLICACOES);
- do relatório da importação (docs/coleta/<slug>.md): fontes, regras e o que ficou de fora;
- dos achados da revisão (docs/revisao/achados.csv, quem_corrige = coleta-africa) ainda abertos;
- de PENDENCIAS, abaixo: o que falta, mantido à mão.

Rode depois de cada importação ou correção: python coleta/comum-africa/documentar.py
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
LIGAS: list[str] = ["egy-1", "mar-1", "tun-1", "alg-1", "rsa-1", "nga-1", "gha-1", "cmr-1", "tan-1", "ang-1", "cod-1", "sdn-1", "mli-1", "civ-1", "lby-1", "cgo-1", "zam-1", "gui-1", "mtn-1", "bot-1", "sen-1", "ken-1", "uga-1", "moz-1", "tog-1", "nig-1", "swz-1", "bfa-1", "cpv-1", "ben-1", "gab-1", "com-1", "gam-1", "eqg-1", "mad-1", "gnb-1", "rwa-1", "zim-1", "nam-1", "mwi-1", "sle-1", "bdi-1", "lbr-1", "eth-1", "les-1", "cta-1", "ssd-1", "mri-1", "cha-1", "eri-1", "stp-1", "dji-1", "som-1", "sey-1"]
PAIS: dict[str, str] = {"egy-1": "egy", "mar-1": "mar", "tun-1": "tun", "alg-1": "alg", "rsa-1": "rsa", "nga-1": "nga", "gha-1": "gha",
                       "cmr-1": "cmr", "tan-1": "tan", "ang-1": "ang", "cod-1": "cod",
                       "sdn-1": "sdn", "mli-1": "mli", "civ-1": "civ", "lby-1": "lby", "cgo-1": "cgo", "zam-1": "zam", "gui-1": "gui", "mtn-1": "mtn", "bot-1": "bot", "sen-1": "sen", "ken-1": "ken", "uga-1": "uga", "moz-1": "moz", "tog-1": "tog", "nig-1": "nig", "swz-1": "swz", "bfa-1": "bfa", "cpv-1": "cpv", "ben-1": "ben", "gab-1": "gab", "com-1": "com", "gam-1": "gam", "eqg-1": "eqg", "mad-1": "mad", "gnb-1": "gnb", "rwa-1": "rwa", "zim-1": "zim", "nam-1": "nam", "mwi-1": "mwi", "sle-1": "sle", "bdi-1": "bdi", "lbr-1": "lbr", "eth-1": "eth", "les-1": "les", "cta-1": "cta", "ssd-1": "ssd", "mri-1": "mri", "cha-1": "cha", "eri-1": "eri", "stp-1": "stp", "dji-1": "dji", "som-1": "som", "sey-1": "sey"}

# o que falta em cada competição (manter à mão; os achados abertos da revisão entram sozinhos; a ordem geral está em
# COMECE-AQUI.md)
PENDENCIAS: dict[str, list[str]] = {
    "egy-1": [
        "1948/49 a 1963/64 sem jogos (nenhuma fonte pública tem): só a tabela final, e a final ou o desempate do "
        "título quando a página da RSSSF traz (1948/49, 1957/58, 1962/63, 1963/64, 1975/76). As listas \"Results Ahly\""
        " (só os jogos do Al-Ahly, sem data nem mando) ficaram de fora. Fonte que resolveria: o site do Dr. Tarek "
        "Said (drtareksaid.net, arquivado) ou jornais egípcios da época.",
        "1954/55, 1971/72 e 1973/74 (não terminadas): nenhuma fonte tem jogos nem tabela; entram só com a observação.",
        "Autores dos gols só onde a RSSSF traz (1998/99 a 2006/07, nem sempre a temporada inteira); de 2007/08 em "
        "diante a página não tem autores e a ESPN não cobre a liga. Fonte que resolveria: o ogol jogo a jogo (página "
        "de cada partida).",
        "Divergências entre a tabela da RSSSF e os jogos do ogol sem terceira fonte (1979/80, 1980/81) e as que a "
        "Wikipédia confirma a tabela (1977/78 Zamalek, 1991/92 Damanhour 0-0 Zamalek = 1-2?, 2010/11): o jogo "
        "provável está no relatório; nenhum placar foi mudado.",
        "Identidade a conferir: o \"Sohag Railways\" de 2000/01 e o \"Sohag\" de 2001/02 entraram como um clube só; o "
        "Al-Shourta de 1975/76 entrou como Ittihad El-Shorta; o \"Suez Club\" do ogol é o Ittihad Suez só em 1965/66.",
        "Revisão de 24/12: EGY1-001, EGY1-008 e RC5-123 feitos.",
    ],
    "mar-1": [
        "Era colonial (1915/16 a 1954/55): 9 anos sem página da RSSSF (só o campeão); nos outros, jogos incompletos (ligas "
        "regionais com os resultados conhecidos e o mata-mata nacional) ou só a classificação (1949/50 a 1953/54, a maioria "
        "dos clubes só com os pontos). Fonte que resolveria: os jornais da época (Le Petit Marocain, La Vigie Marocaine) na "
        "Gallica (BnF).",
        "1968/69 a 1994/95 (fora 1980/81, 1989/90 e 1990/91): só a tabela final; o ogol só tem os jogos de 2004/05 em diante. "
        "1970/71, 1973/74 e 1981/82 sem página da RSSSF: só o campeão e o vice.",
        "Tabelas de confrontos (1956/57 a 1967/68, 1980/81, 1989/90): os jogos não têm data nem rodada, e vários resultados "
        "não batem com a tabela final da página (vitórias e empates trocados com os mesmos gols); sem terceira fonte.",
        "Autores dos gols quase nenhum (a RSSSF do Marrocos não traz) e nenhum cartão. Fonte que resolveria: o ogol jogo a jogo "
        "(2004/05 em diante).",
        "Identidade a conferir: Racing Casablanca (colonial) = Racing AC = ADM Casablanca (como a RSSSF conta); AS Salé = SA "
        "Salé = Sporting Salé; JS Massira = Forces Auxiliaires (a página de 1994/95 diz que o clube mudou para El Ayoun); "
        "\"ASM\" (1957/58) sem nome completo; \"US Casablanca\" = USA Casablanca.",
        "1946/47: campeão USA Casablanca (página da temporada e Wikipédia); a lista de campeões da RSSSF põe a US Marocaine "
        "(erro da lista; avisar a RSSSF?).",
    ],
    "tun-1": [
        "Era colonial (1907 a 1954/55): só 9 anos têm jogos na RSSSF, e só a final ou o mata-mata (1949/50: os "
        "resultados conhecidos); os outros, só o campeão. 1951/52 (abandonado) tem só a tabela do abandono. Fonte que"
        " resolveria: os jornais da época (La Dépêche tunisienne, Le Petit Matin) na Gallica (BnF).",
        "1955/56 a 1995/96: só a tabela final (lista de tabelas finais da RSSSF), fora os anos da tabela de "
        "confrontos (1968/69, 1970/71, 1977/78, 1980/81, 1982/83 e 1987/88 a 1995/96), que não têm data nem rodada, "
        "1962/63 (tabela de resultados da Wikipédia fr, que cita o kawarji.com; D-61) e 1986/87 (resultados das "
        "rodadas 13 a 26 da RSSSF). O ogol só tem jogos de 2005/06 em diante.",
        "Wikipédia fr com a tabela de resultados e sem fonte que se confira (ficam só com a tabela final, pela "
        "leitura estrita da D-61, 10/12): 1981/82, 1983/84, 1984/85 e 1985/86 citam páginas da RSSSF que não existem "
        "(tun82, tun84, tun85, tun86 dão 404); 1955/56 e 1956/57 não citam fonte; 1986/87 cita a tun87, que só tem as"
        " rodadas 13 a 26.",
        "Tabelas de confrontos que não fecham com a tabela final da página: um par de jogos em 1968/69, 1977/78, "
        "1980/81, 1982/83, 1987/88 a 1990/91 e 1993/94; 1994/95 em 13 dos 14 clubes. Sem terceira fonte; nenhum "
        "placar mudado (jogo provável no relatório).",
        "Autores dos gols quase só em 2004/05 e 2010/11 (a RSSSF da Tunísia quase não traz) e nenhum cartão. Fonte "
        "que resolveria: o ogol jogo a jogo (2005/06 em diante).",
        "Identidade a conferir: Railway Sports de Sfax (colonial) = Sfax Railways Sports; US Ferryville = USM "
        "Bourguiba; Olympique Tunis = US Musulmane Olympique; \"ES\" de 1949/50 lido como Espérance de Tunis.",
        "1909/10: a Wikipédia dá um título ao Racing Club de Tunis; a RSSSF diz que não houve campeonato (ficou de "
        "fora).",
        "Revisão de 24/12: RC5-080 e RC5-122 feitos.",
    ],
    "alg-1": [
        "1964/65 a 1998/99: a lista de jogos da RSSSF não fecha com a tabela da mesma página em vários clubes por ano "
        "(placar ou resultado trocado, jogo repetido ou faltando); o ogol (desde 1985/86) repete os placares da RSSSF e a "
        "Wikipédia quase sempre confirma a tabela. Nenhum placar mudado; jogo provável no relatório. Fonte que resolveria: "
        "jornais argelinos da época (El Moudjahid) ou o arquivo da federação.",
        "1974/75 e 1975/76: uma rodada inteira copiada na página (os jogos verdadeiros das rodadas 4 e 18 faltam); 1972/73: "
        "rodada 10 repetida (cópia descartada).",
        "Mando provavelmente trocado: o mesmo mandante x visitante duas vezes na temporada, com placares diferentes (1964/65, "
        "1966/67, 1973/74, 1976/77, 1979/80, 1980/81, 1983/84, 1986/87, 1988/89...): ficou como na página.",
        "1962/63 e 1963/64: ligas regionais incompletas (1962/63 sem a 1ª fase; 1963/64 só os resultados conhecidos, grupo "
        "Leste de Constantine sem números).",
        "2009/10: CA Bordj Bou Arréridj x MC Alger com \"derrota para os dois\" (o formato do pacote não representa; jogo sem "
        "placar).",
        "Identidade a conferir: DNC Alger = OC Alger = CS DNC Alger = JH Djazaïr (nome de exibição \"DNC Alger\"); WKF Collo "
        "= Entente Collo; o USM Annaba até 1979 é o Hamra Annaba; \"US Constantine\" de 1996/97 = US Chaouia; MB Rouissat = "
        "Olympique Rouissat (2025/26).",
    ],
    "rsa-1": [
        "1971 a 1995: só a tabela final (a RSSSF não tem os jogos), fora 1987, 1992 e 1993 (parte dos jogos); 1972, 1973, "
        "1975 e 1977: só o campeão (a página do ano é da NFL). 1996/97: parte dos jogos. O ogol só tem jogos de 2005/06 em "
        "diante. Fonte que resolveria: jornais sul-africanos (The World, Sowetan, Rand Daily Mail) ou o arquivo da PSL.",
        "Sem rodada: 2001/02, 2002/03 e 2004/05 (a página só dá as datas), 2003/04 da 14ª rodada em diante, 2005/06 da 4ª "
        "em diante (a rodada do ogol não fecha) e metade de 2006/07 (o ogol só tem a rodada de metade dos jogos).",
        "Rebaixamento pelos desempates de acesso (2004/05 a 2025/26) marcado à mão (o 15º que não está na 1ª divisão do ano "
        "seguinte); clubes que saíram por venda da vaga, fusão ou redução da liga ficam sem marca.",
        "Autores dos gols só onde a RSSSF traz; artilheiros de poucas temporadas (contagem dos gols com autor). Fonte que "
        "resolveria: o ogol jogo a jogo (2005/06 em diante).",
        "Identidade a conferir: Cape Town Spurs = Ajax Cape Town (fusão de 1999 e volta ao nome em 2020); SuperSport United "
        "= Pretoria City = Albany City; Free State Stars = Qwa Qwa Stars = Score Stars = Fairway Stars (D-66 b); Durban Bush "
        "Bucks (até 1987) x Bush Bucks de Umtata (desde 1988); Mpumalanga Black Aces = Witbank "
        "Aces = Total Aces.",
    ],
    "nga-1": [
        "1972 a 1997: só a tabela final (1972, 1989, 1991 a 1997) ou só o campeão (1973 a 1988 e 1990); faltam as páginas de "
        "1980 a 1982. 1998 a 2003, 2007/08 e 2019/20: só parte dos jogos. Fonte que resolveria: jornais nigerianos (Daily "
        "Times, The Guardian, Complete Sports) ou o arquivo da NPFL.",
        "2009/10 a 2011/12: os jogos do ogol não fecham com a tabela da RSSSF em vários clubes (placar de campo de jogos "
        "decididos de outro jeito?); nenhum placar mudado.",
        "Rebaixamento marcado só onde a página diz (tabela ou nota); nos anos 1970 e 1980, sem informação.",
        "Autores dos gols quase nenhum; artilheiros, nenhum. Fonte que resolveria: o ogol jogo a jogo (2008/09 em diante).",
        "2008/09: 28 datas do ogol diferentes das da RSSSF; fica a RSSSF (CMR1-004, fechado em 25/12): o Soccerway "
        "guardado no Internet Archive dá a data da RSSSF em 25 (os outros 3 sem fonte).",
        "Identidade a conferir: Heartland = Iwuanyanwu Nationale; Dolphin = Eagle Cement; Ifeanyi Ubah = Gabros "
        "International; ABS = Bukola Babes; NITEL Vasco = P&T Vasco da Gama; o \"Akwa Star...\" do ogol de 2011/12 = Akwa "
        "United.",
    ],
    "gha-1": [
        "1958 a 1996/97: só a tabela final (lista de tabelas finais até 1987; página do ano de 1989/90 a 1996/97); "
        "1988/89 só o campeão (\"Final table missing\"); 1989/90 só posição, jogos e pontos. 1997/98 e 2006/07: parte "
        "dos jogos; 2011/12: só a tabela. O ogol só tem jogos de 2008/09 a 2010/11 e de 2015 em diante. Fonte que "
        "resolveria: jornais ganeses (Daily Graphic) ou o arquivo da GFA.",
        "2010/11: os jogos do ogol não fecham com a tabela da RSSSF em sete clubes; nenhum placar mudado.",
        "Rebaixamento marcado onde a tabela ou a nota diz; em vários anos dos 1960 e 1970 a lista não diz.",
        "Autores dos gols quase nenhum; artilheiros e cartões, nenhum.",
        "Identidade a conferir: Ashanti Gold = Goldfields; Ebusua Dwarfs = Mysterious Dwarfs; Swedru All Blacks = "
        "Gamba All Blacks; Wa All Stars = All Stars (2007-2011); Holy Stars de Techiman (1986) x Basake Holy Stars "
        "(2024/25).",
        "Revisão de 24/12: RC5-085 e RC5-121 feitos (datas de 2004/05). Fica: na final de 2004/05 o texto dos gols "
        "traz o começo da escalação, e o gol de Prince Tagoe não entra com autor.",
    ],
    "cmr-1": [
        "1961 a 1998: só o campeão (1961 a 1977/78, 1984/85, 1986/87 e 1992), só os primeiros colocados ou só "
        "posição, jogos e pontos (1978/79 a 1985/86, 1993 e 1996) ou só a tabela final (os outros anos); 1987/88, "
        "1999 e 2000: parte dos jogos. Fonte que resolveria: jornais camaroneses (Cameroon Tribune) ou o arquivo da "
        "FECAFOOT.",
        "2010/11: a RSSSF só traz a tabela; os jogos vêm do ogol, que junta o Union e o Caïman Douala num clube só "
        "(os jogos dos dois ficam de fora).",
        "2001: a classificação é a tabela oficial da FECAFOOT, que não fecha com os jogos (a página traz também a "
        "tabela pelos resultados conhecidos).",
        "Autores dos gols só em 2004 e 2005; artilheiros só desses dois anos; cartões, nenhum. Fonte que resolveria: "
        "o ogol jogo a jogo (2005 em diante, fora 2013 a 2016).",
        "Identidade a conferir: os dois Aigle Royal (\"Aigle\" sozinho até 2004 = o do Moungo, de Nkongsamba; de 2005 a"
        " 2023 = o da Menoua, de Dschang; 2024/25 = o do Moungo); PWD Bamenda x PWD Kumba; Unisport du Haut-Nkam = "
        "Unisport de Bafang. O Botafogo de Buéa (2004) e o de Douala (2015-2016) são dois clubes (D-66 b).",
        "Datas de 2017 (33 jogos) e 2018 (12) diferentes no ogol: fica a RSSSF (CMR1-004, fechado em 25/12). A 3ª "
        "fonte (o Soccerway de 2017 e o Betexplorer de 2018 guardados no Internet Archive) dá a data da RSSSF em 39 "
        "dos 45 (os outros 6 sem fonte) e nenhuma a do ogol, que dá a data-base da rodada, não a do jogo adiado.",
        "Revisão de 24/12: RC5-125 feito (2001: Unisport com -3; os pontos de Coton Sport e Olympic Mvolyé pelos "
        "jogos, com a tabela oficial na observação). O CMR1-004 fechou em 25/12 (3ª fonte).",
    ],
    "tan-1": [
        "1965 a 1998: só o campeão (1966 a 1982 e 1990 a 1995), só os primeiros colocados (1965, 1983, 1995/96) ou só a "
        "tabela (1985 a 1987, 1989, 1996/97, 1998); 1988 e 2000 a 2006: parte dos jogos. Fonte que resolveria: jornais "
        "tanzanianos (Daily News, Mwananchi) ou o arquivo da TFF.",
        "2011/12: os jogos vêm do ogol (a RSSSF só tem a tabela); um gol de diferença em 4 clubes, sem terceira fonte.",
        "Rebaixamento: 2000 (cancelado), 2001, 2002, 2004 e 2007 marcados à mão pelas notas da página; 2004 \"seem to "
        "have been\" (a página não tem certeza); 2006 sem informação.",
        "Autores dos gols só em parte (2004 a 2010/11 e alguns anos depois de 2020); cartões, nenhum. Fonte que resolveria: o ogol jogo a jogo (2007/08 em diante). Artilheiros só de 2005, "
        "2008/09 e 2020/21 a 2023/24 (RSSSF, ou a Wikipédia fr onde a linha cita fonte); as outras linhas da fr não "
        "se conferem. 2001: o grupo de cada jogo sai das tabelas (a página troca o rótulo em 21 jogos; TAN1-002).",
        "Identidade a conferir: Moro United = Kajumulo = Sigara (a RSSSF registra as trocas de nome, mas o clube parece "
        "ter mudado de cidade); JKT Tanzania = JKT Ruvu; Kahama United = KJ82 Rangers; Pamba = Pamba Jiji; Singida "
        "Fountain Gate = Singida Big Stars; o Singida Black Stars ficou separado do Ihefu.",
    ],
    "ang-1": [
        "1981 a 1997: só a tabela final (a RSSSF não tem os jogos); 1998: parte dos jogos. O ogol só tem jogos de 1999 em "
        "diante. Fonte que resolveria: o Jornal de Angola ou o arquivo da FAF.",
        "1980 e 2000: um placar diferente da tabela em dois clubes; a Wikipédia não fecha com nenhum dos dois (o provável "
        "jogo está no relatório).",
        "2009: o desempate do rebaixamento com a 2ª divisão ficou fora da edição; os rebaixados (1º de Maio e Académica "
        "do Lobito) foram marcados à mão.",
        "Autores dos gols só em poucos anos (2001, 2005 e alguns jogos de outros); cartões, nenhum. Fonte que resolveria: "
        "o ogol jogo a jogo (1999 em diante). Artilheiros: a lista da Wikipédia pt (Girabola), conferida com a RSSSF; onde "
        "diferem, vale a RSSSF (wiki_tabelas.ART_RSSSF).",
        "Identidade a conferir: Atlético do Namibe = Desportivo Sonangol do Namibe = Atlético Petróleos do Namibe; Santa "
        "Rita do Namibe = GD Welwitschia; \"Progresso\" sozinho como o do Sambizanga; Bravos do Maqui = Onze Bravos. "
        "Juntados pela D-66 c: ASA = Desportivo da TAAG; Sporting de Luanda = Diabos Verdes = Leões de Luanda; Benfica do "
        "Huambo = Estrela Vermelha = Mambroa.",
    ],
    "cod-1": [
        "1964 a 1997 (a era da copa): só o campeão e o vice em 21 edições (a RSSSF não tem página); nas outras, só os"
        " jogos da fase nacional que a página traz (a final, o mini-grupo, às vezes as rodadas de qualificação). "
        "1990: tabela sem gols. Fonte que resolveria: jornais de Kinshasa (Elima, Salongo) ou o arquivo da "
        "FECOFA/LINAFOOT.",
        "1998 a 2010: a fase nacional da LINAFOOT com parte dos jogos (\"known results\"); 1999 e 2001 marcados como "
        "jogos incompletos; nos outros anos as linhas que não fecham ficam no relatório.",
        "Rebaixamento só onde a tabela marca; a LINAFOOT mudou de formato e de número de clubes quase todo ano.",
        "Autores dos gols em poucos jogos; cartões, nenhum. O ogol só tem jogos de 2017/18 em diante. Artilheiros só "
        "de 2003, 2006/07, 2007/08, 2013 e 2015/16 (a lista da Wikipédia fr onde ela se confirma: a RSSSF dá o mesmo "
        "ou a linha cita fonte); nas outras temporadas a fr não cita fonte ou a RSSSF dá outro (2004, 2005), e o 2000"
        " da fr é o da liga de Kinshasa.",
        "Identidade a conferir: TP Mazembe = TP Englebert; DC Motema Pembe = CS Imana; AS Dragons = AS Bilima; US "
        "Tshinkunku = Union Saint-Gilloise; Tshipepele = FC Renaissance de Kananga; FC Tshisekedi Kasalu = FC "
        "Tshikas; o FC e o OC Renaissance du Congo separados.",
        "Revisão de 24/12: RC5-080, RC5-122, RC5-124 e COD1-009 feitos (saiu o artilheiro de 1988, sem 2ª fonte).",
    ],
    "sdn-1": [
        "2026: título decidido fora de campo. A RSSSF dá o Al-Merreikh (clássico de 10/06 dado 2-0 em 13/07); o comitê de "
        "recursos anulou isso em novembro de 2026 e o pacote dá o Al-Hilal de Omdurman, com o 0-1 de campo. O Al-Merreikh "
        "recorreu ao CAS: quando sair a decisão, conferir e, se mudar, tirar a correção (explicacoes.py). Conferido em "
        "10/12 e 25/12/2026: sem decisão do CAS nem audiência marcada (as notícias param em 11/11/2026; decisão D-28: "
        "fica o Al-Hilal; conferir de tempos em tempos).",
        "1962 a 1998 (a era do \"Shield\", o playoff dos campeões provinciais, e os primeiros anos da liga): só o campeão "
        "e o vice da RSSSF, mais os primeiros colocados de 1992 a 1994 e de 1998; 2001 só com a tabela; 2002 e 2003 com "
        "jogos incompletos. Fonte que resolveria: jornais de Cartum (Al-Ayam, Al-Sahafa) ou o arquivo da federação.",
        "A lista de campeões da Wikipédia diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, "
        "1975 e 1978 cancelados; 1973) e em 1988 (Al-Mawrada); o vice de 1962 a 2006 e o de 2025 só têm a RSSSF.",
        "Autores dos gols só em 21 gols de 2009; artilheiros e cartões, nenhum. O ogol só tem jogos de 2008 a 2010, 2017 e "
        "2018 em diante.",
        "Identidade a conferir: Hay Al-Arab \"(Omdurman)\" nas tabelas de 2008 a 2011 (tratado como o de Port Sudan); "
        "Al-Nil de Hasahisa = Al-Nil de Wad Medani; Al-Khartoum = Khartoum-3; \"Ahli\" sozinho em 2006 = Al-Ahli de Atbara.",
    ],
    "mli-1": [
        "1966 a 1997/98: só o campeão da RSSSF (a lista não dá o vice); de 1980/81 a 1997/98, em seis anos, a ordem dos "
        "primeiros colocados. Os poucos jogos soltos dessas páginas ficaram de fora. Fonte que resolveria: jornais de "
        "Bamako (L'Essor) ou o arquivo da FEMAFOOT.",
        "1998/99 a 2000/01: jogos incompletos (resultados sem placar, \"bt\"/\"lt\"/\"drw\", e rodadas que faltam); a "
        "classificação é a tabela da página. 2010/11 e 2011/12: só a tabela final.",
        "Lista de campeões: 1993/94 entra só com o campeão, o Stade Malien (a RSSSF dá a temporada como não disputada; a FIFA "
        "conta o título de 2024/25 como o 24º do clube, e as Wikipédias en e fr contam 1993/94; decisão D-45). "
        "1990/91 fica sem campeão (anulado pelo golpe de Estado), embora a Wikipédia dê o AS Réal. O título do AS Réal em 1980 é \"não confirmado\" na RSSSF.",
        "2009/10: a tabela conta 2 gols sofridos por clube nas derrotas dadas aos dois da rodada 14 (o pacote não tem esses "
        "gols) e um Police x ASKO que entra como empate sem placar (\"drw\", RC5-084). 2023/24: um placar (AFE x Black Stars) que só a tabela indica.",
        "Autores dos gols só em parte de 2007/08 a 2009/10; cartões, nenhum. O ogol só tem jogos das temporadas mais recentes (conferência). Artilheiros só onde a "
        "página da RSSSF traz (9 temporadas, de 1998/99 a 2021/22).",
    ],
    "civ-1": [
        "1960 a 1996: quase só o campeão da RSSSF (o vice só em 1976); a tabela final de 1981 e 1991, a da fase final"
        " (\"Super Division\") de 1994 e 1995 e a final de 1963/64 e de 1984. 1986/87 só com a última rodada e a tabela"
        " de pontos; 1987/88 só com duas rodadas (a classificação fica só com o campeão). Fonte que resolveria: o "
        "jornal Fraternité Matin (Abidjan) ou o arquivo da FIF.",
        "1997 e 1999: os grupos da 1ª fase só têm pontos e saldo (ou só a ordem): os clubes fora da \"Super Division\" "
        "ficam na ordem dos grupos da página (CIV1-004); os rebaixados vêm da página. 2011 e 2012: os jogos vêm do "
        "Soccerway (105 e 106, incompletos; CIV1-023); a classificação é a das tabelas.",
        "Divergências sem terceira fonte (o placar fica o da página; o jogo provável está no relatório): 1999 "
        "(Korhogo x Bassam), 2000 (Alliance; a própria página duvida do SOA 4-4 Alliance), 2003 (ASEC x SOA), 2005 "
        "(Stade e Stella). 2006: os 5 gols descontados do Africa Sports só estão na tabela.",
        "W.O. com dois placares (1998 a 2016: 2-0 ou 3-0 para o vencedor e 0-5 contra o perdedor): o jogo fica com o "
        "placar do vencedor; os 0-5 estão na observação e na conferência.",
        "Autores dos gols só na fase final de 1999 e em 2008 (parte de 2009); cartões, nenhum. Os nomes dos jogadores"
        " levam o apóstrofo (\"N'Da Kouadio\", CIV1-015). Artilheiros em 15 temporadas (1992 a 2011), onde a lista da "
        "RSSSF ou a página da temporada confere com a Wikipédia; as outras linhas da Wikipédia ficaram de fora. O "
        "ogol e a ESPN não têm a liga.",
        "Identidade a conferir: USC Bassam = Onze Frères (campeão de 1960 e 1961); o \"ASI Abengourou Issia-Wazzi\" de "
        "1991 e 1993 entrou como AS Indenié; \"San Pedro\" até 2014 é o Séwé Sport e depois o FC San-Pédro; \"Bouaké\" "
        "até 2013 é o ASC Bouaké (o Alliance em 1998, pela tabela) e depois o Bouaké FC; AS Dibo e Lazer sem cidade.",
        "Revisão de 24/12 (CIV1-001 a 023): feita. CIV1-013 (datas e mandos diferentes no Soccerway) pela 3ª fonte "
        "em 25/12 (Fraternité Matin, sport-ivoire.ci, Xinhua no Abidjan.net, Le Kpakpato Sportif): a RSSSF certa em 17 "
        "jogos e no mando de Issia x Stella de 2008; corrigidos pelo Soccerway 2019/20 SOL x Tanda (07/02/2020) e os 5 "
        "da 12ª rodada de 2012/13 (27/01/2013); 2017/18 San-Pédro x WAC sem data (entre 17/04 e 30/05); 2024/25 Inova "
        "SCA x SOL FC (18ª) com o mando da imprensa marfinense. Ficam: 2017/18 WAC x Bassam (10/05, sem prova) e 10 "
        "jogos de 1 a 4 dias sem 3ª fonte. Faltam jogos: "
        "1999, 9 da 1ª fase; 2011, 9 da 1ª fase e os 6 do grupo do rebaixamento; 2012, 14 da 1ª fase. 2012, grupo A: "
        "não se sabe que jogos do Africa Sports e do EF Yéo Martial foram dados por 0-5 (ficam com o placar de "
        "campo).",
    ],
    "lby-1": [
        "Edições sem jogos: 1988/89 a 1990/91, 1994/95, 1995/96 e 1997/98 (só o campeão da lista da RSSSF); 1987/88 "
        "só com as 3 primeiras rodadas (a classificação fica só com o campeão); 1993/94 e 1996/97 só com o jogo do "
        "título (a classificação é a das tabelas dos grupos); 1998/99 só com a rodada 10 e 2000 só com parte das "
        "rodadas (as tabelas dão a classificação). Fonte que resolveria: o arquivo da federação líbia (LFF) ou "
        "jornais de Trípoli e Benghazi.",
        "1992/93: os jogos vêm da tabela de confrontos da página (sem datas, 10 células em branco), que não fecha com"
        " a tabela final em nenhum clube; sem outra fonte, fica a tabela de confrontos.",
        "2025/26: os jogos vêm do ogol (a RSSSF só tem as tabelas); 5 jogos sem placar no ogol (\"ANU\", \"DA\") e alguns"
        " placares diferentes da tabela da RSSSF.",
        "Divergências pequenas sem terceira fonte de jogos (a tabela da Wikipédia en confirma a da RSSSF): 1968/69 "
        "(Darnes), 1983/84 (Al-Dhahra e Darnes), 2002/03 (Al-Tersana e Al-Dhahra, um gol), 2003/04 (Al-Akhdar, um "
        "gol). Mando repetido na página em alguns pares (2000, 2003/04, 2008/09, 2017/18, 2021/22): não muda a "
        "tabela.",
        "2005/06: dois clubes da 2ª divisão (Al-Soukour e Al-Harati) jogaram o grupo de acesso e rebaixamento: os "
        "jogos ficam na fase e os dois ficam fora da classificação (LBY1-004). 2007/08: a repescagem com clubes da 2ª"
        " divisão ficou fora. 1978/79: sem campeão (RSSSF); a Wikipédia dá o Darnes por votação da LFF (decisão do "
        "Guilherme, 16/12).",
        "Autores dos gols quase só nos jogos do título (as páginas não trazem); cartões, nenhum; artilheiros só em "
        "2003/04 e 2008/09 (duas fontes, D-75). O ogol só tem jogos de 2009/10 e de 2020/21 em diante (conferência e,"
        " em 2025/26, a base).",
        "Identidade a conferir: \"Al-Ahli\" sozinho é o de Trípoli ou o de Benghazi pela tabela do ano (1998/99: "
        "Benghazi; 2001/02 a 2004/05: Trípoli); Al-Shurta = Ittihad Al-Shurta = Polic; Al-Ittihad Al-Askari = "
        "Military Union (ogol); Al-Bashaer (1982/83) e Al-Bashayer (2023/24) ficaram separados; Al-Wiffak de Benghazi"
        " (1998/99) e Al-Wifaq de Sabratha separados; Al-Tahra (2001/02, \"[Tarhurah?]\") e Al-Thahra (2021/22) "
        "separados.",
        "Revisão de 24/12 (LBY1-001 a 020): feita. Ficam: os artilheiros de 2007/08 e 2009/10 só nas Wikipédias en e "
        "fr (mesma linhagem; a en de 2009/10 se contradiz); 2024/25: pela D-02, o Al-Bashayer (rebaixado no "
        "Relegation Playoff) fica acima do Khaleej Surt; 2025/26: Al-Madina, Al-Khums, Al-Qadisiyah, Al-Ta'awon, "
        "Darnes, Swihli e Ittihad ainda não fecham com a tabela (placares do ogol, sem 3ª fonte); 2009/10: o Al-Ahli "
        "de Trípoli (desclassificado) segue calculado e sem marca. Fonte nova: o Soccerway (2010/11, 104 jogos; "
        "2025/26, 5).",
    ],
    "cgo-1": [
        "Edições sem jogos: 1961 a 1977/78 (fora 1976, só a final) e 1995 a 1997 (só o campeão e o vice da lista; o "
        "3º de 1967 a 1977/78); 1979 a 1991: só a classificação final com os pontos (os jogos de 1982/83, 1988, 1989 "
        "e 1991 em parte). Fonte que resolveria: o blog gabiotahotaho (fonte das páginas da RSSSF dos anos 1980), o "
        "arquivo da FECOFOOT ou o jornal La Semaine Africaine.",
        "Jogos incompletos (a página não traz todos): 2000, 2002, 2003, 2008, 2009 (um jogo), 2011 e 2012 (as poules "
        "com os jogos do Soccerway, incompletos). 1994: abandonado; o torneio de copa da mesma página fica fora.",
        "Cada página traz também a liga de Brazzaville (LIFOBRA), as ligas regionais, a copa e as repescagens: o "
        "trecho do campeonato nacional vai com as linhas de cada página (edicoes._TRECHO); conferir quando a RSSSF "
        "mudar a página.",
        "Autores dos gols em parte dos jogos (sobretudo nas finais); cartões, nenhum; artilheiros em 16 temporadas "
        "(duas fontes, D-75). O ogol não tem a liga; a Wikipédia en só tem a lista de campeões.",
        "Identidade a conferir: AS Kondzo (2006 a 2012) = FC Kondzo (2013 em diante), D-103; Elecsport de Bouansa e "
        "de Nkayi separados; V.Club Mokanda = Victoria Club = Vita Club; CS La Mancha = Manchester; Tongo FC = FC "
        "Jambon; \"Olympic\" sozinho é o de Nkayi (2002, 2003) ou o de Mouyondzi (2008); o \"CARA\" de 2002 é o de "
        "Djambala.",
        "Revisão de 24/12 (CGO1-001 a 027): feita (o CGO1-017 fica como está, pela D-104 b). Ficam: 2011, Pigeon Vert"
        " (o Soccerway tem 2 empates, a RSSSF 1); 2009: autores sem o lado (\"Botalé 26, Mandé 48\", \"Rudy Guelord "
        "Bhebey Ndey 28\") só no texto dos gols; 2004: os 4 clubes de Brazzaville \"assumed\" fora da classificação; as "
        "103 datas e os 13 mandos diferentes do Soccerway ficam como na RSSSF. 2025: aviso \"não reconhecido pela "
        "FECOFOOT, CAF e FIFA\" (D-105). Fontes novas: o Soccerway (2011 e 2012) e 14 artigos da Wikipédia fr.",
    ],
    "zam-1": [
        "1962 a 1998 (fora 1972): poucos jogos (\"Known results\"), só a tabela final (1979, 1984, 1985, 1987, 1991, "
        "1993 a 1995) ou só a ordem dos primeiros; 1992 e 1996 sem página (só o campeão). Fonte que resolveria: o "
        "Times of Zambia e o Zambia Daily Mail, ou o arquivo da FAZ.",
        "1972, 1999, 2000 e 2001: jogos incompletos (1999 com muitos jogos sem resultado; a classificação é a \"Last "
        "Table Known\"). 2006: o Nkwazi não fecha com a tabela por um gol.",
        "Mando repetido na própria página em 1972 e 1999 (a página lista assim; não muda a tabela).",
        "Autores dos gols em boa parte dos jogos de 2000 em diante; cartões, nenhum. A lista da RSSSF não tem vice: "
        "sai da tabela e, nas edições antigas sem tabela, só onde a página dá o 2º (ZAM1-001). O ogol não tem a liga;"
        " a Wikipédia en dá os campeões por clube (65 de 65 iguais).",
        "Identidade a conferir: Nkana = Nkana Red Devils = Rhokana United; Green Buffaloes = Zambia Army; City of "
        "Lusaka e Lusaka City Council separados; o \"Dynamos\" de 1993 é o Power Dynamos (o Lusaka Dynamos subiu para "
        "1994).",
        "Revisão de 24/12 (ZAM1-001 a 028): feita. Ficam: 2000 e 2001 conferidas com a Final Table, com 16 e 15 "
        "linhas divergentes (faltam 2 e 3 jogos na página e há placares que não fecham; a página avisa); 2013 com a "
        "ordem da RSSSF (Red Arrows, 47, acima do Zanaco, 49), com nota.",
    ],
    "gui-1": [
        "1965 a 1996 (fora 1968/69 e 1992): só o campeão (a RSSSF não tem página do ano; 1968/69 só com a final, 1992"
        " só com a tabela final, 1987/88 com uma tabela do meio da temporada). Fonte que resolveria: o arquivo da "
        "FGF, o Horoya (jornal) ou a imprensa de Conakry.",
        "1998 a 2008: jogos incompletos (os do Satellite FC, algumas rodadas) e tabelas só com os pontos; de 1998 a "
        "2003 a classificação é só o campeão; 2004/05, 2007, 2008 e 2008/09 com a classificação incompleta (só a "
        "ordem e os pontos). 2004: sem campeonato, o Fello Star campeão pela federação (decisão do Guilherme, 16/12).",
        "Divergências que ficam (sem terceira fonte): 2008/09 Espoir de Labé (1 gol), 2009/10 AS Baté Nafadji (1 "
        "gol), 2017/18 Hafia FC x Fello Star (a Wikipédia confirma a tabela).",
        "Campeões em que a Wikipédia en diverge (1965, 1970, 1982; e os títulos de 1969 e 1973 a 1977, anos sem "
        "campeonato na RSSSF): vale a RSSSF (decisão do Guilherme, 16/12, como a D-44). Artilheiros só nas 5 "
        "temporadas com duas fontes (COD1-009); autores dos gols quase nenhum; cartões, nenhum. O ogol não tem a "
        "liga.",
        "Identidade a conferir: Conakry II = Hafia FC, Conakry I = AS Kaloum Star (o Conakry 2e arrondissement de "
        "1970 separado); CO Coyah = Académie SOAR; Renaissance FC = FC Renaissance de Conakry; Baraka SSG e AS Baraka"
        " Djoma separados (fusão de 2008); Atlético Coléah e Eléphant Coléah separados. 2008: o AS Kaloum Star "
        "excluído, com os jogos anulados (os 4 \"(?!)\" também).",
        "Revisão de 24/12 (GUI1-001 a 017 e 020): feita (o GUI1-018 é do agente 1; 019, 021 e 022 estavam certos). "
        "Ficam: 2004/05, os eliminados sem pontos pela posição no grupo da rodada 16 (a ordem entre os grupos não tem"
        " fonte); 2008, o CO Kakandé em 13º por inferência e o Kaloum (excluído) em 14º, \"posição desconhecida\"; as "
        "diferenças com o Soccerway (4 placares, 35 mandos, cerca de 100 datas) esperam uma 3ª fonte.",
    ],
    "mtn-1": [
        "1976 a 1999: quase só o campeão (a RSSSF não tem página de 1976 a 1987, 1994 e 1995; 1988 e 1992 só com a "
        "tabela final e os pontos, 1991 e 1993 só com a ordem do topo, 1990, 1998 e 1999 só com os clubes). Fonte que"
        " resolveria: o arquivo da FFRIM ou a imprensa de Nouakchott (Horizons, Chaab).",
        "2000 a 2004: jogos incompletos (2000 só a fase final, 2001 seis rodadas, 2002 algumas rodadas, 2003 e 2004 "
        "muitos jogos sem resultado); 2001 só o campeão; 2000, 2002 e 2004 com a classificação incompleta.",
        "Divergências que ficam (sem terceira fonte; tabelas sem alguns gols, a página avisa): 2005 ASAC Concorde (1 "
        "gol), 2005/06 ASAC Concorde (2 gols).",
        "2024/25: o Al-Hilal de Omdurman e o Al-Merreikh (Sudão) jogaram como convidados, fora da disputa do título; "
        "o Al-Hilal terminou em 1º e o campeão é o FC Nouadhibou, 2º (decisão do Guilherme, 16/12, opção A); os dois "
        "são os clubes da sdn-1. Artilheiros só nas 8 temporadas com duas fontes (COD1-009); autores dos gols quase "
        "nenhum; cartões, nenhum.",
        "Identidade a conferir: ASC SNIM = CF Cansado; FC Tevragh-Zeïne = FC Khaïry; Chemal FC = ASC Tidjikja = El "
        "Ahmedi; Nouakchott King's = ASC Zem-Zem = NASR de Sebkha; FC Ksar = ACS Ksar; ASC Police = ASC Corpus "
        "Police; AS Armée Nationale = AS Forces Armées (ASFA); separados: os cinco Trarza de Rosso (SDPA, FC Trarza, "
        "Legwareb, Nadi Sporting, Médine), Amicale Douanes e AS Douanes, Ittihad Assaba e ASC Itihad de Sélibaby.",
        "Revisão de 24/12 (MTN1-001 a 022): feita. MTN1-011 (diferenças com o Soccerway) pela 3ª fonte em 25/12 "
        "(calendário da FFRIM no Internet Archive e no ffrim.org, FFRIM TV, Essirage, Maurifoot): 2015/16 Police 2-0 "
        "Kédia (a tabela da RSSSF conta 2-1) e 5 mandos pelo Soccerway; a RSSSF certa nos outros 4 placares e em 3 "
        "mandos; sem fonte: 2015/16 Ksar x Police (2-1 no FFRIM TV, 2-0 no Essirage), os outros mandos e as datas. Ficam"
        " com nota: o 1-0 da RSSSF do MTN1-009 (falta outra fonte) e os 2 jogos de 2019/20 do MTN1-010 com o mando "
        "provavelmente invertido. 2024/25: a tabela publicada diverge no AS Pompiers e no FC Nzidane (2-2 de três "
        "fontes contra o 1-1 da RSSSF), explicado no relatório.",
    ],
    "bot-1": [
        "1967 a 1998: quase só o campeão (a RSSSF não tem página de 1967 a 1979, 1982, 1984 a 1987, 1989 e 1995; 1980"
        " e 1981 com o vice; 1983, 1991 e 1996 com uma tabela do meio da temporada; 1990, 1993 e 1994 com o topo da "
        "tabela; 1988, 1992, 1997 e 1998 com a tabela final). Fonte que resolveria: o arquivo da BFA ou o Mmegi e o "
        "Daily News.",
        "Jogos incompletos ou incertos em 1999, 1999/00 (placares [?] e [inferred]), 2003 (a mini liga), 2003/04 (só "
        "uma tabela reportada; campeão e vice pela página) e 2004/05 (221 de 240 jogos). 2011/12: os jogos vêm do "
        "ogol (a RSSSF só traz a tabela); seis clubes não fecham por 1 a 4 gols (sem terceira fonte).",
        "Decisões do Guilherme (16/12, opção A): a mini liga de transição de 1999 entra, com a nota (a RSSSF: this "
        "title may not be official); 1967, 1969 e 1970 entram sem jogos. Desempates do título: 2003 (Fighters x "
        "Police) e 2015/16 (Township Rollers x Centre Chiefs).",
        "A lista de campeões da Wikipédia en copia a da RSSSF (não é fonte independente). Artilheiros só nas 4 "
        "temporadas com duas fontes (COD1-009); autores dos gols em parte dos jogos; cartões, nenhum.",
        "Identidade a conferir: Extension Gunners = LCS Gunners = Lobtrans Gunners; Gilport Lions = BMC; Police XI = "
        "Wonder Sporting; Molepolole City Stars = Sharps Shooting Stars; MR Highlanders = BR Highlanders; Security "
        "Systems = Tsholofelo Rolling Boys; Union Flamengo Santos = Gabane Santos; separados: Orapa Wanderers e Orapa"
        " United (fusão de 2012), Boteti e Mokgosi Young Fighters. Nome com a cidade: Black Lions de Gaborone (o da "
        "Jamaica está na jam-1).",
        "Revisão de 24/12 (BOT1-001 a 017): feita. Ficam: 1990, o Nico United rebaixado só na observação da edição "
        "(sem posição conhecida); os 2 confrontos triplos de 1999/00 (Fighters x Gunners, Satmos x Chiefs), com a "
        "nota, e os jogos que faltam na página de 1999/00.",
    ],
    "sen-1": [
        "1959/60 a 1988: quase só o campeão (a RSSSF não tem página da maioria dos anos; 1981 com a tabela final, "
        "1982 e 1984 com o topo ou os pontos; 1971, 1979 e 1990 com o vice na lista). Fonte que resolveria: o arquivo"
        " da FSF ou a imprensa de Dakar (Le Soleil).",
        "1988/89 a 1998: jogos incompletos (rodadas que faltam, jogos só com o vencedor, tabelas sem alguns gols); "
        "1988/89, 1992/93, 1997 e 1998 com a classificação só com os pontos. 2010/11 e 2011/12: os jogos vêm do ogol "
        "(a RSSSF só traz as tabelas).",
        "Decisões do Guilherme (16/12, opção A nas duas): antes da independência fora; 1965 (not awarded) e 2019/20 "
        "(abandonado) sem campeão. 1966: vale a RSSSF (Saint-Louisienne), a Wikipédia dá o Olympique de Thiès (como a"
        " D-44). A lista de campeões da Wikipédia en copia a da RSSSF.",
        "Divergências que ficam (sem terceira fonte): 1995, 1999, 2000, 2005, 2010/11, 2023/24 e 2025/26 (1 a 2 "
        "gols); 2006/07: os 9 jogos com 0-2 para os dois (a tabela conta os gols). Artilheiros só nas 4 temporadas "
        "com duas fontes (COD1-009); autores dos gols em parte dos jogos; cartões, nenhum.",
        "Identidade a conferir: ASC Jaraaf = Diaraf = Foyer France; Sonacos = Suneor = SEIB Diourbel (D-150 C; o "
        "SONACOS de 1988/89 é o \"Sonacos (1988)\"); Guédiawaye FC = GFC = Grand Yoff FC; US Ouakam = ESO; CSS = Assur;"
        " o ogol chama de Mbour Petite Cote o Touré Kunda de 2010/11 e 2011/12; separados: Espoir de Saint-Louis e "
        "ASC La Linguère, Renaissance de Dakar e RS Yoff, Touré Kunda e Mbour Petite Côte. Nomes com a cidade: AS "
        "Douanes de Dakar e ASC Police de Dakar (os da Mauritânia estão na mtn-1).",
        "Revisão de 24/12 (SEN1-001 a 027): feita, menos o SEN1-017 (rebaixados de 1988/89, CSS e \"Sonacos (1988)\", "
        "só na Wikipédia fr, que copia a RSSSF e se contradiz; a pesquisa de 25/12 não achou 2ª fonte: sem a marca). 2013: com o Touré Kunda juntado ao Mbour Petite Côte, o ogol casa "
        "todos os jogos; o DUC x Mbour PC diverge (RSSSF 1-0, ogol 2-1), fica a RSSSF (a tabela fecha). Identidade "
        "pela D-150 C, D-151 A e D-152 A.",
    ],
    "ken-1": [
        "1963 a 1999: jogos incompletos ou só a tabela (a RSSSF não tem página de 1966, 1969, 1972 e 1988 a 1991); 1965, "
        "1970/71, 1975, 1976, 1978, 1979, 1981 e 1987 com a classificação incompleta; 1968, 1992, 1993 e 1995 só com o "
        "campeão. Fonte que resolveria: o arquivo da FKF ou o East African Standard e o Nation.",
        "Jogos que faltam na página de 1998 a 2005/06 (as tabelas contam mais jogos); 1977 com a tabela que a RSSSF "
        "chama de patently absurd. Divergências pequenas (sem terceira fonte) em 2001, 2006/07, 2014 e 2020/21.",
        "Decisões do Guilherme (16/12, opção A nas duas): 1961, 1971 (abandonados) e 2021/22 (anulada; o Tusker em 1º) "
        "sem campeão; 2003/04 com a liga oficial (KFF/STC) e o torneio de 8 clubes (Ulinzi Stars campeão), sem a liga "
        "rebelde. Pela RSSSF: 1969 (Nakuru All Stars) e 2002/03 (Ulinzi, depois do título cassado do Nzoia).",
        "A lista de campeões da Wikipédia en copia a da RSSSF (diverge em 1969 e 2021/22). Artilheiros só em 2008 (duas "
        "fontes, COD1-009); autores dos gols em parte dos jogos; cartões, nenhum.",
        "Identidades confirmadas pela Wikipédia en (25/12): AFC Leopards = Abaluhya; Tusker FC = Kenya Breweries; "
        "Ushuru = KRA; Karuturi Sports = Sher Agencies = Vegpro; Wazito FC = o Muhoroni Youth de 2023/24 (o de 2012 a "
        "2022 separado); Mount Kenya United = Nakumatt; Nairobi City Stars = World Hope = Kawangware; Eldoret FC = "
        "Rivatex. Re-Union = Luo United, e o Luo Union fica separado, com 1964 e 1975 (decisão do Guilherme, 26/12). "
        "Ainda a conferir: Kisumu Telkom = Kisumu Posta; o Eldorado de agosto de 1987 = Eldoret KCC. Nomes com a cidade"
        " ou o ano: Bandari de Mombasa, Caledonians de Nairobi, Black Stars (1964), Brazil (1965).",
        "Pesquisa de 25/12 aplicada (A1, A3, B1, B2, B5, B8, B9, D1; A2, A4, B3, B4, B6, B7 como nota). Seguem abertos:"
        " 2005/06, onde Sony e Tusker não fecham e não há fonte; jogos que faltam de 1998 a 2000 e em 2002; 2001 com 8 "
        "linhas que não fecham (a tabela \"based on known results\" conta os 2 abandonados, que seguem sem valer). "
        "Dúvidas sem 3ª fonte: Coast Stars x Rivatex de 1999 (abandonado ou 2-1), Re-Union x Coast Stars de 2002 (1-2 "
        "ou 0-2), Mumias x Kangemi três vezes em 2004/05. 2006/07: os jogos de set. a nov. de 2007 saem com o ano de "
        "2006 (corrigido em 26/12: ANO_FIM_DA_LINHA no ler_rsssf.py). 1999: Red Berets e Kisumu All Stars rebaixados pela "
        "página, ainda sem a "
        "situação.",
    ],
    "uga-1": [
        "1968/69 a 1991 pela página \"Various Data 1925-1991\" da RSSSF: quase só a tabela final (1972 e 1973 só com o "
        "topo na interrupção; 1978 com duas linhas que não fecham na página; 1988 só com os dois primeiros; 1990 sem a "
        "linha de um clube) e alguns jogos; 1992 a 1999 quase só as tabelas (1997 com as rodadas até abril). Fonte que "
        "resolveria: o arquivo da FUFA, o New Vision ou o Monitor.",
        "Jogos que faltam na página de 2000 a 2002/03 (as tabelas contam mais jogos; 2000 só com metade); 1 a 3 jogos em "
        "2006, 2006/07 e 2009/10. Divergências pequenas de gols (sem terceira fonte) em 2004, 2014/15, 2017/18, 2019/20, "
        "2021/22, 2022/23 e 2025/26.",
        "Decisões do Guilherme (22/12, opção A nas três): antes de 1968 fora (a liga de Kampala e os títulos não oficiais "
        "de 1966 e 1967); 1972 e 1973 (anulados) sem campeão, com o topo na interrupção; 2012/13 só com a FUFA Super "
        "League (KCCA campeão), sem a liga da Bell. Pela RSSSF: 1991 (KCC) e 2019/20 (Vipers), parados com mais de 75%.",
        "O palmarès da Wikipédia fr bate com a lista da RSSSF nos 57 anos. Artilheiros com duas fontes em 1998, 1999, "
        "2002, 2002/03, 2005 e 2006 (COD1-009; 2001, 2004 e 2007/08 divergem); autores dos gols em parte dos jogos de "
        "2004 em diante; cartões, nenhum.",
        "Identidade a conferir: SC Villa = Nakivubo Villa; KCCA FC = KCC; Vipers SC = Bunamwaya; Simba FC = Army; Maroons "
        "FC = Prisons; Uganda Electricity Board = UCI = Umeme; Mbale Heroes = Dairy Heroes = Kiboga Young; AT Millers = UT "
        "Mills = Uganda Grain Milling; Maji FC = Water; SCOUL = Lugazi United; Proline FC = Nalubaale; UPDF FC = The Saints "
        "(o UPDF de Bombo de 2000 separado); Tooro United = Soana; Busoga United = Kirinya-Jinja SS; Entebbe UPPC = "
        "Gaddafi; Uganda Police FC = Police (Jinja); Kiira Young = Kira Young. Erros de nome do ogol: \"Black Angels\" "
        "(2022/23, o Blacks Power), \"Police Jinja\" (2023/24, o Busoga United), \"Entebbe Young\" (2025/26, o "
        "Entebbe UPPC). Nomes com a cidade: Pamba de Lira (tan-1) e Uganda Police FC (o Police FC da tri-1).",
        "Pendências de fonte (pesquisa de 25/12/2026) aplicadas em 26/12: os 3 últimos jogos de 2006 entram (leitor "
        "consertado), placares dados em 2006/07 e 2009/10, W.O. anulado em 2004 (Moyo), artilheiros de 2001, 2004 e "
        "2007/08 com a 2ª fonte do Kawowo, Kiira Young em Kampala. 2006 e 2006/07 agora fecham com a tabela. Ficam "
        "abertos: 2004, com as linhas de Mityana UTODA, Mbale Heroes, Ruhinda e Old Timers sem fechar (faltam 2 jogos "
        "na página); 2002, com 7 jogos sem placar conhecido; e os jogos que faltam em 2000, 2001, 2002 e 2002/03, sem "
        "outra fonte.",
    ],
    "moz-1": [
        "1976 a 1998/99 pela página de cada temporada da RSSSF: as zonas e a fase final com parte dos jogos; em vários anos "
        "só a tabela final sem os gols (1982, 1997), só o topo (1983, 1984) ou só o campeão (1986); 1993 só com as "
        "tabelas da Zona Norte e da Zona Sul; 1988, 1989 e 1990 com alguns jogos e o pódio da página. Fonte que "
        "resolveria: o arquivo da Federação Moçambicana de Futebol, o Notícias ou o Domingo.",
        "Decisões do Guilherme (22/12, opção A nas três): a era colonial (1955 a 1974) fora; 1998 (a mini-liga não "
        "oficial) e 2020 (cancelado antes da 1ª rodada) fora; de 1976 a 1999 as zonas e a fase final, sem os "
        "campeonatos provinciais. Fora também o torneio de classificação de 1999/00 e o play-off de acesso de 2006.",
        "1992 com divergências pequenas (sem terceira fonte); 2025 parado em 18/12 com 158 dos 182 jogos (UD Songo "
        "campeão pela tabela da página). A lista da Wikipédia pt dá outro campeão em 2004 (Ferroviário de Maputo; a "
        "RSSSF e a Wikipédia en: Ferroviário de Nampula).",
        "Artilheiros com duas fontes em 14 anos (COD1-009; 2012, 2021 e 2022 divergem); autores dos gols só em uns "
        "poucos jogos (1999/00 e alguns outros); cartões, nenhum.",
        "Identidade a conferir: Costa do Sol = Sport Maputo e Benfica; Maxaquene = Sporting de Maputo; Sporting da Beira "
        "= Palmeiras da Beira; Sporting de Nampula = Namutequeliua; Muhaivire = Sport Nampula e Benfica (o Benfica de "
        "Nampula de 2000 separado); Liga Desportiva de Maputo = Liga Muçulmana; UD Songo = HCB Songo; AD Vilankulo = "
        "ENH (o Vilankulo FC de 2010 a 2013 separado); Migração da Beira x Migração da Namaacha; Matchedje de Maputo x "
        "Matchedje de Mocuba. O ogol chama o FC Lichinga de 2002 a 2005 de \"UP de Niassa\" e troca o mando em 28 "
        "jogos de 2010 a 2026.",
        "Pesquisa de pendências de fonte (25/12) aplicada em 26/12: 2025 fechada como temporada encerrada pela LMF (A "
        "Bola); 2004 com o texto corrigido (a Wikipédia pt erra o campeão); 1992 Ferroviário de Maputo x Maxaquene "
        "corrigido para 0-1 pela versão de 2003 da RSSSF; artilheiros de 2009, 2013 e 2021 com 2 fontes; troca de nome "
        "do AD Vilankulo em 2021. Edições incompletas passam a contar as tabelas que fecham com os jogos (1980: 2 "
        "conferidas). Continuam abertos, sem fonte que feche: artilheiro de 2010 e de 2022, rebaixados de 1992 "
        "(Chingale e Conseng), os 2 gols do Desportivo de Maputo e do Conseng em 1992, o clube do artilheiro de 2012 e "
        "o Migração.",
    ],
    "tog-1": [
        "1961 a 2000 sem jogos (só 2 jogos do play-off do rebaixamento de 2000). As tabelas finais estão completas só"
        " em 1980/81, 1995, 1997 e 2011/12; a ordem e os pontos sem os jogos em 1983, 1989, 1990 e 2002. Só o topo e "
        "os outros participantes, sem posição, em 1984, 1988, 1992, 1993, 1994 e 1996. Só o campeão de 1961 a 1978, "
        "1982, 1985, 1986 e 1987; o campeão e o vice em 1979 e 1980; 1999 com as tabelas incompletas dos grupos. "
        "Fonte que resolveria: o arquivo da Fédération Togolaise de Football ou a imprensa de Lomé (Togo-Presse).",
        "Decisões do Guilherme (23/12, opção A em todas): fica fora a era colonial (1934 a 1960); ficam fora 1963 e "
        "os anos sem competição (1977, 1991, 1998, 2008, 2010 e 2015). 2000 entra sem campeão, com as duas poules na "
        "interrupção. O Lomé 1 (fusão de 1974 a 1977) é um clube próprio, com 3 títulos; AS Douane = AS OTR. Rótulos "
        "da RSSSF (1980/81 e 2021); 1979 e 1980 com o campeão e o vice.",
        "Jogos incompletos em 2001 (a 1ª fase sem as rodadas 4, 6 e 7; a classificação dos que não foram à Super "
        "Division sai das tabelas dos grupos, com o saldo no lugar dos gols) e em 2002 (a 16ª rodada sem resultados; "
        "a classificação é a tabela final só com os pontos). 2009: dois jogos dados aos adversários do Maranatha e "
        "revogados pelo CAS (vale o placar de campo). 2019/20: parado pela Covid depois da 20ª rodada, ASKO campeão. "
        "Uma divergência que fica: o OC Agaza na poule A de 2004/05 (erro da tabela). 2 pontos por vitória até 1993 "
        "(1992 e 1993 sem números: a confirmar).",
        "Artilheiros com duas fontes só em 2000 (Mohamed Dini, OC Agaza, 8) e 2013 (Saibou Badarou, AS OTR, 14) "
        "(COD1-009). Os outros anos ficam de fora: 2004/05 e 2006/07 não têm os gols; 2017/18 está só na RSSSF; "
        "2011/12, 2016/17, 2021/22, 2022/23 e 2023/24 estão só na Wikipédia. Autores dos gols em 5 gols; cartões, "
        "nenhum.",
        "Identidade a conferir: AS OTR = AS Douane (nota da RSSSF de 2016/17). AC Barracuda = AS Togo-Port (\"AS "
        "Togo-Port were renamed AC Barracuda\", 2023/24; o título de 2016/17 fica com o AC Barracuda). O Lomé 1 é "
        "separado do Etoile Filante, do Modèle e do Dynamic Togolais. O ASKO Kara e o ASC Kara são separados. Kakadlé"
        " = \"Kakadl FC (Doufelgou)\" e \"Kakadi\" no ogol. Nome com a cidade: Etoile Filante de Lomé (há o de Koutiala "
        "no mli-1). O ogol dá datas erradas: um ano depois em 15 jogos de 2017/18 e semanas antes em 39 de 2023/24. "
        "Ele também dá 0-0 em 13 jogos de 2024/25 que a RSSSF tem com outro placar.",
        "2011/12: jogos do Flashscore (240; decisão do Guilherme, 26/12/2026), classificação pela tabela da RSSSF. 11 "
        "das 16 linhas fecham; AS OTR, Gomido, AC Barracuda, Foadan e Okiti não fecham. Quatro placares (GGGOOKHp, "
        "vDrGH99O, 8juxB4iG, E1idcft0) explicariam as cinco, mas ficam como no Flashscore, com nota no jogo, até "
        "aparecer uma 3ª fonte (súmula ou jornal da época). Sem fonte: artilheiro 2011/12 (Placca Fessou, só nas "
        "Wikipédias), 2001 rodadas 4/6/7, 2002 rodadas 16/20, gols do OC Agaza em 2004/05; tentar o Internet Archive "
        "(estava fora do ar em 25/12). Artilheiros de uma fonte só (2016/17, 2018/19 a 2021, 2024/25, 2025/26, 2004/05,"
        " 2006/07) esperam a 2ª fonte.",
        "2004/05: a classificação pela tabela final da 2ª fase (AS OTR campeão, Dynamic Togolais vice; parecer da "
        "revisão de 26/12, decisão do Guilherme): a regra TABELAS_CLASS apontava a linha do título (169), não a "
        "da tabela (171), e valiam as poules da 1ª fase (vice AC Semassi).",
    ],
    "nig-1": [
        "1966 a 1987 e 1990 só com o campeão (não há página da RSSSF); de 1988 a 2000 só a tabela (1991; 1993, só o "
        "playoff), os pontos (1989, 1992, 1999), a ordem dos primeiros (1994, 1997/98) ou a final (1996); jogos "
        "incompletos em 2001, 2005/06 (só a fase final), 2006/07, 2009, 2010, 2010/11 e 2012/13; 2004/05 sem a fase "
        "final. Fonte que resolveria: o arquivo da FENIFOOT ou o jornal Le Sahel (Niamey).",
        "Decisões do Guilherme (23/12, opção A em todas): a era colonial (1952/53 a 1955/56) fora; 1972, 1979, 1995, "
        "2002 e 2026/27 fora; 2019/20 (abandonada e anulada) sem campeão, com os jogos e a tabela da interrupção; "
        "Secteur 6 e Secteur 7 = Olympic FC e Sahel SC, e AS-FNIS = AS GNN (nome da época no nomes_fonte); o rótulo "
        "de 1988 é \"1988\". Fora também as repescagens com a 2ª divisão.",
        "2006/07 com o Espoir vice pela nota da página (fora do topo da tabela da 28ª rodada); 2010 e 2012/13 com "
        "classificações de antes do fim; 1991 com três pontuações em dúvida na própria página; o sistema de pontos de"
        " 1966 a 1990 (2 por vitória, só 1988 e 1989 confirmam) e de 1994 a 2000 (3-1-0, a página não diz) sem "
        "confirmação.",
        "Artilheiros: nenhum (COD1-009: a RSSSF só dá o artilheiro em 2013/14 e 2016/17, e a Wikipédia en só de "
        "2023/24 a 2025/26; nenhum ano tem as duas); autores dos gols, nenhum; cartões, nenhum.",
        "Pesquisa de pendências de fonte (25/12): FENIFOOT como 2ª fonte de 2025/26 (tabela igual; Sahel x USGN da 4ª "
        "rodada 0-1 na FENIFOOT, fica o 0-2 da RSSSF) e RFI como 2ª fonte do topo de 2010/11 (a 30ª rodada fica sem "
        "data, com o intervalo 23-24/07/2011; Jangorzo x Alkali 5-1 no Soccerway, fica o 1-1). 1993: 2 pontos por "
        "vitória confirmado. 2006/07: as posições da página (a tabela pula posições) e o ASAF com 27 jogos, sem pontos."
        " Identidades confirmadas: Olympic FC = Secteur 6, Sahel SC = Secteur 7, AS GNN = AS-FNIS; seguem: AS FAN = "
        "ASFAN; US Gendarmerie Nationale = USGN; ASN Nigelec = AS NIGELEC; Alkali Nassara = Nassara AC (Zinder); Tagour"
        " Provincial Club = Tagour PC; Soniantcha FC = AS Sonintcha; Niima FC = Niima du Manga; o \"AS Douanes "
        "(Tillabéry)\" de 2004 e 2004/05 = AS Douanes de Niamey; separados o Ader FC (Tahoua) e a JS Ader. Nomes com a "
        "cidade: AS Douanes de Niamey (mtn-1, gab-1) e AS Police de Niamey (mli-1, ben-1). O ogol erra o ano em 2016/17"
        " e 2022/23. Artilheiros: nenhum (2023/24 a 2025/26: as fontes divergem nos gols ou só a Wikipédia; 2013/14 sem"
        " 2ª fonte independente). Sem fonte ainda: jogos de 2001, 2005/06, 2006/07, 2009, 2010, 2010/11 (rodadas 21 a "
        "26), 2012/13 e a fase final de 2004/05; vice de 2012/13.",
    ],
    "swz-1": [
        "1971 a 1996 pela lista de campeões e pelas poucas páginas de temporada da RSSSF: a tabela final em 1971, "
        "1972, 1992 e 1996; só o campeão de 1974 a 1991 (sem página) e, pela decisão do Guilherme, em 1975/76, 1993 "
        "(tabelas do meio da temporada), 1994 e 1995 (só os 3 primeiros). 1997 pela tabela de confrontos (sem datas e"
        " sem o mando: \"whether matches were home or away is not known\"); 1998/99 com a tabela final e um jogo; "
        "2011/12 só com a tabela. Fonte que resolveria: o Times of Swaziland, o Swazi Observer ou o arquivo da "
        "EFA/PLS.",
        "Decisões do Guilherme (23/12, opção A em todas): 1969/70, 1973 e 1978-79 fora (1998 não teve campeonato); "
        "2019/20 (abandonada pela Covid-19) com o Young Buffaloes campeão declarado e a tabela da interrupção; os "
        "rótulos da RSSSF (o ogol rotula até 1996/97 um ano antes); os jogos soltos das notas da lista (1985, 1986, "
        "1990) fora; 1997 pela tabela de confrontos com os resultados dados; o Peacemakers (Mhlume) de 1981 separado "
        "do Mhlume Peacemakers de 2019/20. Fora também as copas, a First Division e os play-offs de acesso (2016/17, "
        "2024/25, 2025/26).",
        "1999/00 (\"does not fit results\") e 2000/01 (\"cannot be reconciled with reported results\"; 8 jogos faltam) "
        "com a tabela final que não fecha com os jogos (sem terceira fonte); 2002/03 com a classificação pela tabela "
        "da RSSSF \"based on known and inferred results\" (a \"Reported Final Table\" tem erros que a página marca) e o "
        "título no play-off.",
        "Artilheiros com duas fontes em 6 anos (COD1-009: 2000/01, 2002/03, 2003/04, 2004/05, 2005/06 e 2013/14; "
        "2011/12, 2012/13 e 2021/22 só na Wikipédia); autores dos gols em quase todos os jogos de 2003/04 a 2010/11 e"
        " em nenhum depois; cartões, nenhum.",
        "Identidade a conferir: Manzini Sundowns = Denver Sundowns; Eleven Men in Flight = XI Men in Flight; Ubombo "
        "Sugar = Illovo (o Ubombo Flyers separado); Sidvwashini United = Seven Dreams; Umbelebele = Umbelebele/Jomo "
        "Cosmos; Mhlume Peacemakers (2019/20) = Matsapha United, separado do Peacemakers (Mhlume) de 1992; Mhlume "
        "United e RSSC United, das fusões, à parte; Midas Mbabane City = Mbabane City de 1971, 1972 e 1992; "
        "Tambankulu Callies = Callies (1996); Young Buffaloes = Buffaloes (1996); Milling Hotspurs de 1971/72 = o de "
        "2019/20 a 2021/22. O ogol chama o Mhlume Peacemakers de \"Mhlume United\", troca o mando em 8 jogos, põe uma "
        "rodada de 2017/18 no ano seguinte e dá 0-0 em 35 jogos de 2024/25. Nomes com a região: Hellenic (Mangwaneni)"
        " (o Hellenic da rsa-1), Rangers (Shiselweni), Manchester United (Essuatíni).",
        "Pendências de fonte (pesquisa de 25/12/2026) aplicadas em 26/12: a 2011/12 com os 132 jogos do Soccerway "
        "(soccerway.py), que fecham com a tabela da RSSSF; 12 jogos de 6 confrontos ficam com mando incerto. "
        "Artilheiros de 2021/22, 2023/24 e 2025/26 com duas fontes (imprensa e Wikipédia). Continuam abertos: os "
        "artilheiros de 2011/12, 2012/13, 2020/21, 2022/23 e 2024/25 (uma fonte só ou duvidosos); 1999/00, 2000/01 e "
        "1971-1996 sem 2ª fonte (o Internet Archive estava fora do ar); e a 2021/22, em que a lista da liga na "
        "Wikipédia dá 23 gols e o artigo da temporada dá 26.",
    ],
    "bfa-1": [
        "1960/61 a 1997 pela lista de campeões e pelas poucas páginas da RSSSF: só o campeão em 28 edições; a tabela "
        "final em 1989/90, 1990/91 e 1992/93; só os pontos em 1984 (o 5º com mais pontos que o campeão), 1988/89 e "
        "1991/92; 1963/64 só com a ida da final. 1997/98 com 20 jogos e o topo da tabela final; 1998/99 e 2000 com "
        "uns 45 jogos sem resultado e a tabela final de 2000 incompleta. Fonte que resolveria: o arquivo da "
        "Fédération Burkinabè de Football, o Sidwaya ou L'Observateur Paalga.",
        "Decisões do Guilherme (23/12, opção A em todas): 1956/57 fora; rótulos pela temporada real da RSSSF; 2019/20"
        " sem campeão, com a tabela da interrupção; os anos só com o campeão sem jogos; 1997/98, 1998/99 e 2000 com o"
        " que a RSSSF tem; 2011/12 com os grupos e a Super Division (os grupos entraram com os jogos das tabelas de "
        "confrontos, que a pesquisa não tinha visto); USFA = ASFAN = USFAN e ASFA-Yennenga = Jeanne d'Arc. Fora os "
        "play-offs com a 2ª divisão e as tabelas por cidade (2007 a 2008/09).",
        "2004/05 com uma linha da tabela que não fecha (ASEC Koudougou, 2 gols contra a mais; a tabela não fecha nos "
        "gols); 2007/08 com as colunas de duas linhas trocadas (os pontos fecham com os jogos, e a classificação usa "
        "os jogos). Os rebaixamentos pela cota de cidade e pelos play-offs estão no SITUACAO_FIXA (o do USFRAN em "
        "2005/06 sai da página de 2007). O ogol de 2025/26 diverge em boa parte do returno; o de 2021/22 e o de "
        "2022/23 trocam o mando ou os clubes em jogos do turno e da última rodada.",
        "Artilheiros com duas fontes em 7 anos (a RSSSF e a caixa do artigo fr; COD1-009; 2003/04 diverge); autores "
        "dos gols só em uns poucos jogos (2007/08 a 2009/10); cartões, nenhum.",
        "Identidade a conferir: ASFA-Yennenga = Jeanne d'Arc; US Forces Armées = ASFAN = USFAN = AS Forces Armées; "
        "Rail Club du Kadiogo = ASRAN (1988/89); Bouloumpoukou FC = BPS; US Comoé = USM Banfora = o \"USC Ouagadougou\""
        " de 1998/99; Bobo Sport = o \"Bongo Sports\" de 1997/98; o JCB de 1997/98 é o JC Boulkiende; AS Koupèla = AS "
        "Kouritenga; Commune FC = CF Ouagadougou; Majestic SC de Pô = Majestic SC de Saponé; Sanmatenga FC = SFC Kaya"
        " (o Espoirs de Sanmatenga separado); Stade Yatenga x US Yatenga (fusão, separados). Nomes com a cidade: AS "
        "Douanes de Ouagadougou e AS Police de Ouagadougou.",
        "Pesquisa de fontes de 25/12/2026 aplicada em 26/12: 2025/26 com o gioscore como 2ª fonte (tabela idêntica, 232"
        " de 235 jogos; o ogol da temporada não é confiável) e a data de US Forces Armées x AS Sonabel (rodada 10) "
        "corrigida para 24/11/2025; artilheiros de 2003/04 (Ouédraogo e Kanté, 13) pela decisão do Guilherme. Pista: o "
        "gioscore tem de 2016/17 a 2024/25 (conferir em outra rodada); os artilheiros da burkftops.html só têm a RSSSF "
        "e não entram (COD1-009). Para a revisão: o \"JC Boulkiende\" de 1997/98 pode ser o Jeunesse Club de "
        "Bobo-Dioulasso; vice de 1997/98 deduzido pela vaga na Copa da CAF. Sem fonte (fica como está): jogos que "
        "faltam de 1997/98 a 2000 (páginas que não fecham), a linha do ASEC Koudougou em 2004/05 e as colunas da tabela"
        " de 2007/08.",
    ],
    "cpv-1": [
        "1976 a 1997 pela fase nacional da página de cada temporada da RSSSF, com parte dos jogos: em vários anos só "
        "a final (1980, 1981, 1990, 1991, 1992), uma semifinal e a final (1987, 1993, 1997) ou poucos jogos (1983, "
        "1985, 1988, 1989); 1977 sem página (só o campeão e o vice da lista); 1995 sem vice (o triangular final só "
        "tem um resultado). Fonte que resolveria: o arquivo da Federação Cabo-Verdiana de Futebol (fcf.cv) ou a "
        "imprensa (Inforpress, A Semana).",
        "Decisões do Guilherme (23/12, opção A em todas): a era colonial (1952/53 a 1973/74) fora; só a fase "
        "nacional, sem os campeonatos das ilhas; ano civil; 1978 (final não jogada) fora; 2020 e 2021 (canceladas) "
        "fora; 1993 com a 2ª mão da final abandonada e a Académica do Sal campeã; quatro clubes distintos (Académica "
        "Operária, Sal-Rei FC, Académica do Sal e Académico do Aeroporto).",
        "2003 com uma divergência pequena (Batuque FC 1-1 Cutelinho FC: a tabela fecha com 0-0; a Wikipédia en copia "
        "os dois; sem terceira fonte); 1976 com o placar da volta da final (0-3) pela lista da RSSSF e pela Wikipédia"
        " en (a página só diz \"lt\"); 1994 com a classificação calculada (as tabelas da página são as da 2ª rodada).",
        "Artilheiros com duas fontes em 10 anos (COD1-009; 2001, 2012, 2015 e 2018 só numa fonte); autores dos gols "
        "só em uns 250 gols (2001, 2005 e finais); cartões, nenhum.",
        "1977 sem página da RSSSF: a final (2-0 e 0-2, 4-3 nos pênaltis para o Mindelense) entrou pela lista de "
        "campeões da RSSSF e pela federação (fcf.cv/1977/: mando e cidade), sem data; a ida da final de 1991 (0-0) "
        "também, e a volta da final de 1976 (0-3) tem a fonte \"lista RSSSF + FCF\". Artilheiros com duas fontes em 14 "
        "anos (2012 e 2015 pela kaapvtops e pela Wikipédia en; 2010 pela kaapvtops e pelo Record; 2018 pela kaapv2018 e"
        " pela kaapvtops); o de 2001 da Wikipédia (Di) é erro e fica fora. Identidades confirmadas (pesquisa de 25/12):"
        " Académica [Santo Antão] 1997 = Académica do Porto Novo; Desportivo da Praia = GDC Praia; Desportivo Ribeira "
        "Brava = CD e GD; Os Sanjoanenses; Juventude do Sal; a \"Académica Boa Vista\" do ogol em 2010 = Académico do "
        "Aeroporto. O ogol troca o mando em 13 jogos (2010 a 2018): em 10 a Wikipédia en confirma a RSSSF; fica a "
        "RSSSF. Ainda sem fonte: 2003 Batuque 1-1 Cutelinho (as tabelas fecham com 0-0), 2018 Sporting x Vulcânico "
        "(28/4, mando), finais de 1981, 1990, 1991, 1993 e 1994 com a FCF divergente, 1994 calculada, 1995 sem vice.",
    ],
    "ben-1": [
        "1969 a 1997 só o campeão, pela lista da RSSSF (beninchamp.html). 1982, 1996 e 1997 têm só a ordem dos "
        "primeiros, sem números; 1998, 2010/11 e 2011/12 só a tabela; há jogos em 1999 e de 2001/02 em diante. A "
        "tabela oficial de 2007 não tem os gols (só o saldo). Fonte que resolveria: o arquivo da Fédération Béninoise"
        " de Football ou a imprensa de Cotonou.",
        "Decisões do Guilherme (23/12, opção A em todas): a era colonial fica fora, e 2000 e 2000/01 também. As "
        "abandonadas entram sem campeão; 1999 (o mini tournoi) é edição normal; a temporada de jan-ago de 2021 é "
        "\"2021\". A Super-Ligue de 2001/02 a 2005/06 entra com a tabela oficial. Os jogos de maio de 2005 e os da "
        "Police em 2018/19 ficam fora; 2007 com a tabela oficial; 2025/26 com o AS Sobemap. Pela mesma regra, os "
        "jogos do Vautours (2005/06) e do JS Ouidah (2024/25) também ficam fora (a confirmar).",
        "Divergências pequenas que ficam (sem terceira fonte): 2001/02 (Soleil e Vautours), 2021 (Réal Sport) e "
        "2024/25 (Coton Sport). As listas de campeões da Wikipédia en e fr batem nos 43 anos; a pt dá o JS Cotonou em"
        " 2012/13 (erro).",
        "Artilheiros: nenhum (a RSSSF não dá; a lista da Wikipédia en, de 2019/20 a 2023/24, fica sem a 2ª fonte, "
        "COD1-009). Autores dos gols em 5 gols; cartões, nenhum.",
        "Identidade a conferir: Adjidja FC = FAD = Entente des Forces Armées; JA Kétou = JS Pobè (2003 a 2008/09) = "
        "JA Plateau = JA Cotonou, com o JS Pobè de 2018/19 em diante separado; AS Sobemap = USS Kraké até 2020, com o"
        " USS Kraké de 2024/25 separado; Loto-Popo = Adjobi = ESAE; Aïnonvi = Eternel = OFMAS-SAD; Aziza = Royal FC ="
        " UPI-ONM; Damissa = AS Tado; AS Takunnin = Entente FC; Coton Sport = Tanéka; Mambas Noirs = Donjo; Avrankou "
        "= ASJA; USC = Cheminots; UAC = UNB. Separados: Cavaliers de Parakou x AS Cavaliers de Nikki; AS Porto-Novo x"
        " AS Oussou Saka (a Wikipédia en liga os dois). O ogol troca o mando em 2 jogos, põe 0-0 nos jogos sem "
        "resultado (uns 70 em 2023/24 e 2024/25) e chama o AS Sobemap de \"USSK\".",
    ],
    "gab-1": [
        "1977/78 a 1983/84 só com a fase final entre os campeões provinciais (sem as ligas provinciais). Só a tabela "
        "final em 1984/85 a 1986/87, 1989/90 e 1990/91 (essas duas sem os gols), 2010/11 (só com o saldo) e 2011/12. "
        "Parte dos jogos de 1987/88 a 2000 e em 2009/10 (26 jogos sem placar). Classificação incompleta da página em "
        "1991/92 (o topo), 1993 a 1995 (só os pontos), 1997 (a ordem dos 3 primeiros), 1998 (o 1º e o 2º) e 2000 (sem"
        " os gols). Fonte que resolveria: o arquivo da FEGAFOOT ou da LINAF, ou o jornal L'Union.",
        "Decisões do Guilherme (23/12, opção A em todas): a era do Championnat de l'Estuaire (1966/67 a 1976/77) fica"
        " fora; 1997 sem campeão (as Wikipédias dão o FC 105); 1999, 2000 e 2004 com o campeão atribuído; 2003 com o "
        "US Bitam (título primeiro negado por corrupção, depois dado sob pressão da CAF); os rótulos são os da RSSSF;"
        " de 1977/78 a 1983/84 só a fase final; os resultados anulados seguem a tabela oficial (1996 com 5 clubes; "
        "2016/17 sem o 2º turno do Port-Gentil FC). 2020 e 2022/23 sem campeão (abandonadas).",
        "Divergências que ficam (sem terceira fonte): 2001 (a tabela do jornal não fecha com os jogos em 10 clubes; a"
        " tabela da RSSSF dos jogos conhecidos e deduzidos não fecha em 4), 2002 (falta o 2º jogo JS Libreville x US "
        "Bitam; gols do AO Evizo e do Aigles de Bélinga) e 2006 (um jogo a mais do Stade Mandji e um a menos do Sogéa"
        " FC). 2008/09 pela tabela da LINAF: as 5 derrotas de 0-3 dadas ao Mangasport, que a FEGAFOOT revogou; a "
        "tabela da FEGAFOOT fica fora.",
        "Artilheiros com duas fontes em 5 anos: 1985/86, 1987/88, 2001, 2007/08 e 2015/16 (COD1-009; 1977/78 "
        "diverge). Autores em 79 gols; cartões, nenhum. A lista de campeões da Wikipédia en bate com a da RSSSF nos "
        "44 anos com campeão (1997 diverge). O ogol casa 765 jogos em 8 edições, sem nenhum com o mando trocado.",
        "Identidade a conferir: FC 105 = ASMO = Football Canon 105; JAC = AS OPRAG (o AS Douanes de 1989/90 e 1990/91"
        " separado); Mbilinga FC = Shellsport FC; O'Mbilia Nzami = USM; Delta Téléstar = Delta Sports FC = AS OPT = "
        "Gabon Télécom FC = En Avant Estuaire FC; JS Libreville = Ndella Energie; Stade Mandji = Royal FC (2005); "
        "Sogéa FC = Faucons FC; AS Pélican = Lambaréné AC; Vautour Club Mangoungou (o de 1977/78 a 1988/89 e o de "
        "2022/23 em diante, ligados só pelo nome); separados o CF Mounana (Libreville) e o ASCM (Moanda), o Stade "
        "Mandji e o Olympique de Mandji, o US Oyem e o Oyem AC (o ogol junta os dois em 2025/26). Nome com o país: AS"
        " Douanes (Gabão), porque o da mtn-1 e o da nig-1 já existem.",
    ],
    "com-1": [
        "1979/80 a 2005 só com o campeão da lista da RSSSF (13 edições). De 1979/80 a 1998/99 a RSSSF não tem página;"
        " de 1999/00 a 2005 as páginas não trazem jogos da fase nacional. 2006 só com a final (o Elan Club, campeão "
        "de Ngazidja, é citado mas não aparece jogando). As 13 temporadas com o campeão \"not known\" ficam de fora. "
        "Fonte que resolveria: o arquivo da Fédération de Football des Comores ou a imprensa (Al-Watwan).",
        "Decisões do Guilherme (23/12, opção A em todas): os anos \"not known\" ficam de fora, inclusive 1997/98 (a "
        "Wikipédia e o ogol dão a US Zilimadjou); 2003/04 com a Belle Lumière; 1992/93 com a nota \"unclear whether "
        "1993 title was official\"; 2005 só com o campeão, sem a Coupe de Champions; só a fase nacional; 1999/00 fora;"
        " 2006 incompleta; 2018 com a dedução e o desempate; rótulos da RSSSF.",
        "Campeões a conferir: em 2003/04 a lista da RSSSF e a Wikipédia fr dão a Belle Lumière, e a página como04 da "
        "própria RSSSF, a Wikipédia en e o ogol dão o Elan Club. Em 1998/99 a Wikipédia fr e a pt não dão campeão. Em"
        " 2005 a página diz \"other sources: Elan Club or Chirazienne\".",
        "2007: a disputa do 3º lugar (Fomboni Club 1-0 Ngazi Sport em campo) foi dada ao Ngazi, sem placar dado, e "
        "entra como W.O. pelo CORRIGE. 2008 não teve disputa do 3º lugar: o 3º e o 4º são calculados. 2018 entra com "
        "a dedução de 3 pontos dos dois primeiros e o desempate dado 0-3 ao Volcan.",
        "Artilheiros: nenhum. Não há lista da fase nacional (a da Wikipédia en, de 2022–23, é da liga de Ngazidja), e"
        " a contagem dos gols com autor só daria empates de 1 gol. Autores dos gols em 55 de 224 gols; cartões, "
        "nenhum. Os estádios vêm no cabeçalho da data e não foram lidos.",
        "Identidade a conferir: o Etoile du Sud de Foumbouni (a Wikipédia en liga o artigo \"Étoile du Sud de "
        "Fomboni\") e o Ngazi Sport de Mirontsy (há um Ngazi de Mvuni em Ngazidja). O ogol bate nos 33 jogos de 2016 a"
        " 2022/23, sem mando trocado e sem placar diferente.",
    ],
    "gam-1": [
        "1965/66 a 1993/94 só com o campeão da lista da RSSSF (as páginas de 1967/68, 1974/75, 1975/76 e 1978/79 só "
        "listam participantes); 1988/89 e 1990/91 sem nenhum dado; 1994/95 e 2012 só com a tabela final; 1995/96 e "
        "1996/97 só com os participantes. De 1997/98 a 2002/03 e em 2006 só parte dos jogos, com a classificação "
        "incompleta; em 1998/99, 1999/00, 2001/02 e 2002/03 parte das posições vem de uma tabela do meio da "
        "temporada. Fonte que resolveria: o arquivo da Gambia Football Federation ou a imprensa de Banjul (The Point,"
        " Foroyaa, Daily Observer).",
        "Decisões do Guilherme (23/12, opção A em todas): a era colonial (1940 a 1964/65) fica fora; 1988/89 e "
        "1990/91 entram sem campeão e sem dados; 1989/90 fica fora; 2019/20 entra sem campeão, com os 98 jogos e a "
        "tabela da interrupção; os rótulos são os da lista (1994/95, 1995/96, 2000/01, 2001/02 e 2010); o play-off de"
        " acesso e rebaixamento (2021/22 a 2025/26) fica fora; o GPA é um clube só.",
        "54 jogos só com o vencedor (\"bt\"/\"lt\") de 1998/99 a 2007; os \"Missing Matches\" de 1999/00 entram com o mando"
        " que a própria página diz não saber; em 2025/26 falta o resultado do play-off do rebaixamento (Today Makes "
        "Tomorrow, 14º). O ogol dá outro placar em 6 jogos e datas um mês antes em 2023 e 2025/26: fica a RSSSF, que "
        "fecha com as tabelas.",
        "Artilheiros: nenhum com duas fontes (COD1-009). A Wikipédia en dá 8 anos; a RSSSF só o nome em 2001/02 (Pa "
        "Amadou Gai, sem os gols). Autores dos gols em parte dos jogos de 2007 a 2023; cartões, nenhum.",
        "Identidade a conferir: Africell = Sait Matty (\"changed name\" em 08/04/2009; o nome de exibição é o último); "
        "GPA como um clube só (o de 1973 e o refeito do Falcons FC em 1996); Real de Banjul = Benson and Hedges; "
        "Adonis = Arrance; Starlight Banjul = Starlight Gunners; Samger = Cherno Samba Academy. Separados: o Mass "
        "Sosseh e o Joggifans (1994/95), e o Falcons de Abuko e o GPA. O ogol chama o Elite United de 2021/22 de "
        "\"Sporting Real FC\".",
    ],
    "eqg-1": [
        "1979 a 1999 pela lista de campeões e pelas poucas páginas da RSSSF (1979, 1987, 1990, 1997 a 1999): só o "
        "campeão, o vice em 1998 e 1999 e a tabela insular de 1990 (só jogos e pontos); de 2000 a 2014 só parte dos "
        "jogos (2000, 2003 a 2005, 2007, 2008, 2010 a 2014), a ordem final da liguilla em 2001, 2002 e 2004 e só o "
        "campeão em 2001, 2006 e 2009; 2017/18 só com as tabelas \"reportadas\" de 05/08; 2018/19 e 2026 só com os "
        "jogos da liguilla. Fonte que resolveria: o arquivo da FEGUIFUT ou a imprensa de Malabo.",
        "Decisões do Guilherme (23/12, opção A em todas): a era colonial (1948/49 a 1978), 1993 a 1995 (campeão "
        "desconhecido) e 2020/21 (não disputada) fora; de 2000 em diante os grupos regionais (Continental e Insular) "
        "e a Liguilla Nacional; 2019/20 sem campeão, com as tabelas da interrupção; 1990 com a tabela insular e 1987 "
        "só com o campeão; 1997 Deportivo Mongomo; os rótulos da RSSSF. Fora também os play-offs de acesso de 2015 e "
        "2015/16.",
        "2016/17 com uma divergência sem terceira fonte (Racing de Micomeseng x Real Bumudi: a tabela fecha com o "
        "placar invertido), seis desclassificados depois da 2ª rodada com os jogos anulados e a liguilla com só 11 "
        "dos 18 jogos (sem vice); 2023 com a liguilla completada por 2 jogos do ogol e a ordem calculada pelos 15 "
        "jogos. A Wikipédia es dá o The Panther campeão de 2025/26, sem fonte (RSSSF e Wikipédia en: 15 de Agosto).",
        "Nenhum artilheiro (o único da RSSSF, Marc Kawale em 2014, não tem segunda fonte; COD1-009); autores dos gols"
        " em 3 gols; cartões, nenhum.",
        "Identidade a conferir: Sony de Elá Nguema = CD Elá Nguema = Deportivo Elá Nguema (1990); Diablo Rojo de "
        "Niefang = UD Estrella Roja (separada da Estrella Roja de 1990); Futuro Kings = Estrellas del Futuro "
        "(separada da Estrella de Futuro de 2023 em diante); Deportivo Mongomo x AD Mongomo; Unión Vesper x Inter "
        "Vesper; o Real Rebola de 1979 e o de 2017/18 em diante como um só. O Akonanguí fica sem cidade (a RSSSF dá "
        "Malabo, Bata e Ebebiyin). O ogol só tem as liguillas de 2018/19, 2021/22 e 2023 (45 jogos casados, sem mando"
        " trocado).",
    ],
    "mad-1": [
        "1960 a 1997 só com o campeão: a RSSSF não tem página da fase nacional desses anos (a madag92 só traz a liga "
        "de Antananarivo). 1998 a 2001 com parte dos jogos: em 1998 e 2000 só a final, em 2001 só as semifinais e a "
        "final, em 1999 o torneio final incompleto. Fonte que resolveria: o arquivo da Fédération Malagasy de "
        "Football ou a imprensa de Antananarivo (Midi Madagasikara, L'Express de Madagascar, Les Nouvelles).",
        "Decisões do Guilherme (23/12, opção A em todas): começa em 1960 (fora 1956 e o regional de Antananarivo de "
        "1935 a 1937); 1964 a 1966 fora (RSSSF: \"not known\"; as Wikipédias dão o COSFAP, sem fonte); 1969 com o US "
        "Fonctionnaires (a Wikipédia fr e a en dão o USCA Foot); 1962 e 1963 com a AS Fortior e a nota de dúvida da "
        "RSSSF; até 2019 só a fase nacional, sem as ligas regionais; em 2019 a Phase 1 e a Division 1, sem a Division"
        " 2; 2019/20 sem campeão; 2024/25 com o grupo nacional único e o playoff, sem as conferências anuladas.",
        "Tabelas que faltam nas páginas: a 1ª fase de 2005, de 2006 em parte e de 2009 não traz tabelas com números "
        "(os clubes que pararam ali ficam com a campanha calculada). 2011 com uma divergência pequena (Académie Ny "
        "Antsika: a tabela dá 2-2 nos gols, os jogos 3-3; a Wikipédia fr copia a RSSSF). Tabelas que a página erra e "
        "ficam como publicadas: 8 pontos do FC Jirama de Antsirabe em 2003 (os jogos dão 7) e 1 ponto do FC JEM em "
        "2007.",
        "Artilheiro com duas fontes só em 2015 (Elvi Brunat Baritoa, FC Prescoi, 11: Wikipédia en e fr; COD1-009); a "
        "RSSSF não dá artilheiro em nenhum ano. Autores dos gols só em 96 dos 6.101 gols (alguns jogos das fases "
        "finais); cartões, nenhum.",
        "Identidade a conferir: AS Fortior = AS Fortior de la Côte Est (Toamasina); Fortior Club de la Côte Ouest = "
        "FCO (Mahajanga); Olympique de Menabe = FC Grand Olympique; AS Andry = RFM Mahasolo = RFM/AS Andry; AS JET "
        "Mada = RTS-Jet Mada; JSA Antalaha = o \"Antalaha\" campeão de 1973; Racing Club de Nosy Be de 1967 = o de "
        "2010; ASJF Capricorne = AS JFC Capricorne; Ajesaia de Analamanga e de Bongolava; COSFAP (1988) e COSFA "
        "separados (o ogol e a Wikipédia fr os juntam). Fusões fazem clube novo: A Dato FC, Mama FCA, AS JET-Kintana "
        "FC, AS Avenir Sainte-Anne, CS-DFC (= Disciples FC). O ogol chama a Disciples FC de \"CNaPS Sport\" de 2021/22 "
        "em diante e troca o mando em 4 jogos.",
    ],
    "gnb-1": [
        "1974/75 a 1997 e 2006/07 a 2010/11 pela página de cada temporada da RSSSF, muitos anos só com parte dos "
        "jogos (20 edições com \"jogos incompletos\"). Classificação incompleta da página em 1990/91, 1991/92, 1993, "
        "1995, 2006/07, 2007/08, 2008/09 e 2010/11. Só o campeão em 1988/89 e 1998; campeão e vice em 1997 e 2009/10."
        " 1996 tem os três grupos e o playoff do título, sem placares. Fonte que resolveria: o arquivo da Federação "
        "de Futebol da Guiné-Bissau (FFGB) ou o jornal Nô Pintcha.",
        "Decisões do Guilherme (23/12, opção A em todas): a era colonial (1960 a 1972) fica fora. 1977/78 fica sem "
        "campeão (anulada) e 1978/79 com o Benfica (a Wikipédia en e a pt trocam os dois anos). 2011/12 entra sem "
        "campeão, com os 5 jogos; 1998 só com o campeão; 1995 com o topo da tabela da interrupção; 1996 numa edição "
        "só. Os jogos dos clubes excluídos (1993/94, 2003/04, 2010/11) saem da tabela. Fora também o play-off de "
        "acesso de 2014.",
        "Jogos sem os gols: 121 só com o vencedor (\"bt\", \"lt\") e 33 empates sem placar (\"drw\"). Por causa deles, as "
        "tabelas de 1977/78 e 1987/88 só fecham em vitórias, empates e derrotas. Em 1979/80 faltam dois jogos que a "
        "página não traz. 1981/82, 1985/86 e 2000 têm diferenças pequenas de gols, sem terceira fonte. As 5 derrotas "
        "dadas aos dois clubes entram sem placar, e as tabelas contam 0-3 para cada um.",
        "O ogol só tem os jogos de 2014/15, de 2016/17 a 2018/19, de 2020/21 a 2022/23 e de 2025/26 (2019/20, 2023/24"
        " e 2024/25 sem jogos). Quase não há autores de gol (51) e não há nenhum cartão. Artilheiros só em 5 anos (os"
        " de duas fontes, RSSSF e Wikipédia en).",
    ],
    "rwa-1": [
        "1969 a 1999 só com o campeão (a RSSSF não tem página desses anos, menos o texto de 1975 e os três primeiros "
        "de 1980); o vice só em 1989/90 e 1993 (a final da lista) e em 1992, 1998 e 1999 (a NB da lista). 2000 e 2001"
        " só com o topo da tabela; 2001 a 2005 com parte dos jogos (2005: 151 de 182 com placar); 2011/12 só com a "
        "tabela final. Fonte que resolveria: o arquivo da FERWAFA ou a imprensa de Kigali (The New Times, Imvaho "
        "Nshya).",
        "Decisões do Guilherme (23/12, opção A em todas): 2025/26 com o Al-Hilal e o Al-Merreikh (convidados do "
        "Sudão) na tabela, o Al-Hilal em 1º sem situação e o APR campeão; 1989/90 (Kiyovu) separado de 1989, sem "
        "jogos; 1968 fora; 2020/21 só com a temporada refeita (sem os 16 jogos de dezembro de 2020); 2019/20 com a "
        "tabela da 23ª rodada; 1969 a 1999 só com o campeão; 2005 com a \"Reported Final Table\".",
        "2 pontos por vitória até 1993 (só a tabela de 1980 confirma) e 3 de 1994/95 em diante. 2005: a soma dos "
        "jogos fecha com a tabela \"based on known results\" menos um gol contra do Kigali City, do Renaissance e do "
        "Mukungwa. A Wikipédia en dá o Al-Hilal campeão em 2025/26 e põe o Kiyovu em 1968, 1970 e 1973; o fr, o pt e "
        "o ogol dão 1989/90 não disputado.",
        "Artilheiros com duas fontes em 6 anos (COD1-009; 2001 e 2008/09 ficam de fora: a RSSSF é a contagem do meio "
        "da temporada); autores dos gols só de 2006/07 a 2010/11 e em algumas rodadas de 2018/19, 2022/23 e 2023/24; "
        "cartões, nenhum.",
        "Identidade a conferir: Gicumbi FC = Zèbres de Byumba; Muhazi United = Rwamagana City; Umurabyo = Nyamata (o "
        "Bugesera de 2006; o Bugesera FC de 2015/16 separado); Gorilla FC = SEC Academy; Mukungwa FC = o \"Muhungwa\" "
        "da lista. Separados: Panthères Noires x APR, Les Citadins x Kigali City FC x AS Kigali, Mukungwa x Musanze, "
        "Flash FC x AS Muhanga. O ogol chama o Muhazi United de \"Rwamagana City FC\" em 2023/24 e 2024/25, tem datas "
        "erradas em 2017/18 e 2018/19 e troca o mando em 1 jogo de 2014/15.",
    ],
    "zim-1": [
        "1962 a 1998/99 pela página de cada temporada da RSSSF: só o campeão em 14 anos (1964, 1965, 1967 a 1970, "
        "1972, 1974, 1975, 1977, 1978, 1981, 1982; 1963 com o vice), só a tabela final em 1971, 1992 e 1993, só o "
        "topo da tabela de 1984 a 1990 e em 1983, a tabela final e poucos jogos em 1976, 1980 e de 1994 a 1998/99; "
        "2000 e 2001 com parte dos jogos (296 de 380 e 180 de 240). Fonte que resolveria: o arquivo da ZIFA ou da "
        "PSL, ou o The Herald e o Chronicle.",
        "Decisões do Guilherme (23/12, opção A em todas): a era da Rodésia (1962 a 1979) entra; 2026 entra; em 1962, "
        "1966, 1973 e 1979 só a final ou o playoff entre os campeões das zonas ou das ligas (1973 também com a tabela"
        " da Castle League; o vice é o Highlanders, finalista); os topos das zonas de 1966 só na observação; o "
        "Chibuku e o Black Aces são o mesmo clube e o State House Tornados é outro; 1966 com o St Pauls (as "
        "Wikipédias fr e pt dão o Dynamos); fora 2020, a liga de 1961, o Madison Trophy 1999 e a Transitional "
        "Competition 1999/2000.",
        "Tabelas conferidas com a soma dos jogos em 23 anos (2002 a 2026), todas fechando; em 2002, o 2-0 dado ao "
        "Sporting Lions entrou pela tabela (o \"abd\" virava derrota para os dois). 2002, 2003 e 2006 a 2008 estão "
        "completos (a pesquisa os dava como parciais).",
        "Artilheiros com duas fontes em 6 anos (1996, 2000, 2003, 2004, 2005 e 2007; COD1-009): a RSSSF não dá o "
        "artilheiro nos outros; a Wikipédia en chama a de 2000 de \"1999–2000\" e dá em \"2000\" o Thomas Makwasha, que "
        "fica de fora. Autores dos gols em 2.890 de 14.560 gols (sobretudo de 2002 a 2010); cartões, nenhum.",
        "Identidade a conferir: Black Aces = Chibuku = Blue Line Aces; Arcadia United = Karls United; Mhangura = "
        "Mangula; Ziscosteel = Risco; Hwange = Wankie (o Wankie United de 1976 separado); Buymore = CAPS FC; Eiffel "
        "Flats = Eiffel Wildcats; Chiredzi FC = Hippo Valley; Gweru United = Gwelo United; Black Rhinos de Mutare e "
        "de Harare juntos; franquias vendidas separadas (Blackpool x Motor Action, Tanganda x Mutare United, Grain "
        "Tigers x Arcadia United, Eastern Lions x Bantu Rovers); State House Tornados x Tornadoes de 1988. O ogol "
        "chama o Eastern Lions de 2008 de \"Bantu Rovers\" e troca o mando em 4 jogos (2009 e 2015).",
    ],
    "nam-1": [
        "1985 a 1996 pela página de cada temporada da RSSSF: só a tabela final em 1986, 1988, 1991, 1992 e 1993 "
        "(1988, 1991 e 1993 com linhas que a própria página marca como inconsistentes); a classificação incompleta em"
        " 1985 (os pontos dos 4 primeiros, com 2 jogos), 1987 (\"Top Final Table\") e 1989 (só a ordem); 1990 só com o "
        "campeão (as tabelas dos grupos são de 11/jul e o playoff do título não tem dados); 1994 com as tabelas dos "
        "grupos e os 4 jogos do playoff; 1995 e 1996 só com o campeão e os participantes, sem posição. Fonte que "
        "resolveria: o arquivo da Namibia Football Association, The Namibian, New Era ou Republikein.",
        "Decisões do Guilherme (23/12, opção A em todas): começa em 1985 com a NNSL; fora as ligas regionais do "
        "Sudoeste Africano e o SWA Championship (1961 a 1980), a Central Football League (1985 a 1989) e a liga de "
        "transição de 2021; a temporada de jul/1997 a jul/1998 é a \"1997/98\" (a lista diz \"1998\"); os anos parciais "
        "entram com o que houver; 2018/19 sem os jogos do Young African (expulso), com a tabela oficial de 15 clubes."
        " Fora também 1997, 2016/17, 2019/20, 2021/22 (não disputados) e os play-offs de acesso e rebaixamento (1990,"
        " 1991, 1992, 2004/05, 2013/14).",
        "1997/98 a 2004/05 com parte dos jogos (de 119 a 232 por temporada; em 2002/03, 2003/04 e 2004/05 muitos só "
        "com o vencedor) e 2001/02 com a classificação do \"Final Ranking\" (o Black Africa sem posição, os 4 "
        "rebaixados empatados em 13º); confrontos com o mesmo mando nos dois turnos, sem 2ª fonte, em 1997/98 (11), "
        "1999 (1), 2001/02 (15), 2002/03 (4), 2003/04 (11), 2004/05 (3) e 2005/06 (1). As 16 tabelas de 2005/06 a "
        "2025/26 fecham com a soma dos jogos (2008/09 com a linha do Chief Santos corrigida pela soma; 2013/14 com o "
        "2-0 anulado; 5 mandos de 2013/14 e 2014/15 trocados pelo ogol).",
        "Artilheiros com duas fontes em 4 anos (2004/05 a 2007/08; COD1-009): 2001/02 e 2003/04 divergem (RSSSF 27 e "
        "29, Wikipédia 29 e 30), a RSSSF não dá artilheiro nos outros anos e os de 2022/23 em diante só estão na "
        "Wikipédia; 1987 (Dawid Snewe, 37) só na RSSSF. Autores dos gols em 543 de 11.204 gols (2003/04, 2007/08, "
        "2009/10 e 2010/11); cartões, nenhum.",
        "Identidade a conferir: United Africa Tigers = Tigers = Mukorob Pelagic Tigers = Pepsi Tigers = MP Tigers = B"
        " & S Tigers; Eleven Arrows = Black Arrows (1993 e 1994) e o \"Explorers Eleven Arrows\" da lista de 1996; FC "
        "Ongos = Tura Magic; Julinho Athletic = Julinho Sporting; Liverpool de Okahandja = \"Liverpool/SKW\" (2003/04; "
        "o SK Windhoek de 2005/06 em diante separado); Bucks Buccaneers separado do Civics (\"Orlando Pirates "
        "purchased the premier league status of Civics\", 2024/25); Ramblers x UNAM (franquia vendida em 2014); Nampol"
        " x Khomas NAMPOL. O ogol chama o Okahandja United de 2018/19 de \"Liverpool Okahandja\", troca o mando em 20 "
        "jogos de 2012/13 a 2015/16 e repete 4 jogos de 2014/15.",
    ],
    "mwi-1": [
        "1983 a 1997/98 pela página de cada temporada da RSSSF. Só o campeão em 1983, 1984, 1987, 1995/96 e 1996/97 "
        "(as páginas trazem os participantes) e de 1988 a 1991 e de 1993 a 1995 (sem página). Só os dois primeiros em"
        " 1985; a tabela do 1º turno, só com os pontos, em 1992; a tabela incompleta (25 a 30 jogos por clube) em "
        "1997/98; a tabela final e um jogo só em 1986. De 1998/99 a 2006, a tabela final e parte dos jogos (2004 só "
        "com o \"Top of Final Table\"). Fonte que resolveria: o arquivo da FAM ou da SULOM, ou o The Nation e o Daily "
        "Times.",
        "Decisões do Guilherme (23/12, opção A em todas): a série começa em 1983, com o National Playoff. Ficam fora "
        "a era colonial (NFA/Royle League de 1948 a 1963/64, Shire Highlands), os regionais de Blantyre (1964/65 a "
        "1966/67 e 1970 a 1982), a National Football League de 1967/68 e 1968/69, a liga de 1961 e a 2026. 1987 entra"
        " com o CIVO United, sem a tabela do Notícias que põe o Wanderers em 1º. As tabelas incompletas entram como "
        "parciais. Os rótulos são os das páginas da RSSSF, e o Berec Power Pack e o MDC United são um clube só. Fora "
        "também os play-offs do rebaixamento contra os clubes das ligas regionais (1999/00, 2000/01 e 2001/02).",
        "Tabelas conferidas com a soma dos jogos em 19 anos (2007 a 2025), todas fechando. Em 2015 entra o play-off "
        "do rebaixamento de março de 2016 (os três últimos pela vaga a mais); em 2014, a tabela já tira 9 pontos do "
        "Silver Strikers e 6 do Mighty Wanderers. O ogol (2017 a 2025, sem 2022) casa 1.677 jogos. Em 2024 o ogol dá "
        "0-0 em 12 jogos em que a RSSSF tem outro placar, dá outra data a 8 jogos adiados, troca o mando de 1 jogo e "
        "o mando e o vencedor de outro. Em 2023 o ogol troca o Mighty Tigers pelo Mighty Wanderers num jogo.",
        "Artilheiros com duas fontes em 5 anos (2001/02, 2002/03, 2004, 2007 e 2008; COD1-009). 2005/06 e 2006 "
        "divergem, e de 2009/10 em diante a RSSSF não dá artilheiro. Autores dos gols em 451 de 11.611 gols "
        "(sobretudo 2005/06 e 2007); cartões, nenhum.",
        "Identidade a conferir. Nyasa Big Bullets = Bata, Total Big, Bakili e Big Bullets. Mighty Wanderers = Limbe "
        "Leaf, Telecom, MTL, Be Forward e Mighty Mukuru Wanderers. MDC United = Berec Power Pack. Sem nota da RSSSF, "
        "pela Wikipédia: Mighty Tigers = ADMARC Tigers = Tigers FC = Azam Tigers; ESCOM United = Super ESCOM; Michiru"
        " Castles = ACT Stars = Hardware Stars. Civil Service United de Lilongwe = EPAC United = Pakeeza, separado do"
        " CIVO United (1986 a 2016). Também: Dwangwa United = DWASCO; Nchalo United = Illovo; Mzuzu University = "
        "Mzuni = Mzuzu Warriors; Mzuzu City Hammers = Ekwendeni Hammers; Mzuzu United = Super Eagles; FISD Wizards = "
        "Surestream Academy; Mlatho Mponela = Mponela United; Creck Sporting = Kawinga FC. O Eagle Strikers de "
        "1997/98 está junto com o de 2007 (ex-Nkhata Bay Police). Nomes com a cidade: Red Lions de Zomba (lbr-1: \"Red"
        " Lions FC\"), Blue Eagles de Lilongwe, Blackpool de Lunzu, University FC de Blantyre, Civil Service United de"
        " Lilongwe.",
    ],
    "sle-1": [
        "1980 a 2010 pela página de cada temporada da RSSSF, com parte dos jogos: só a final em 1980, a final e o 3º "
        "lugar em 1981, cinco jogos e a final em 2005, um jogo em 2005/06, cerca de 100 de 182 em 2007/08 e 112 em "
        "2009/10. De 1983 a 1999 quase só o campeão (1983, 1985 a 1988, 1995, 1997 a 1999) ou o topo da tabela (1984,"
        " 1990, 1991, 1993); só a tabela em 1994, 1995/96 e 2011/12. Fonte que resolveria: o arquivo da Sierra Leone "
        "Football Association ou a imprensa de Freetown.",
        "Decisões do Guilherme (23/12, opção A): começa em 1980 (fora os nacionais não oficiais de 1967/68, 1975 e "
        "1977 e os títulos do Western Area); 1986 com o Old Edwardians e 1995 com o Ports Authority (a Wikipédia dá o"
        " Sierra Fisheries e o Mighty Blackpool); fora a liga rebelde de 2016 e a 2002/03; rótulos da lista da RSSSF."
        " Pelos precedentes, fora os grupos de qualificação de 2000/01 e a Southern Province League de 1981.",
        "2013: a classificação é a tabela de 22/09 (os três jogos de depois, com o do título, não estão nela), sem "
        "vice; 2000: os dois grupos da fase final emendados, sem vice (não se conhece jogo entre os vencedores). "
        "2009/10: quatro jogos repetidos saem; a página põe o mesmo mandante duas vezes em oito pares (e em cinco de "
        "2007/08, um de 2013, um de 2019 e dois de 2021/22), sem outra fonte.",
        "Artilheiros com duas fontes só em 2000/01 (COD1-009; a 2007/08 tem o artilheiro nas duas fontes, mas sem o "
        "clube); autores dos gols quase só em 2011 (137 de 149); cartões, nenhum.",
        "Identidade a conferir: Freetown City = Freetown United (Wikipédia en e ogol; a RSSSF não liga os dois); Bo "
        "Rangers = Kakua Rangers; o Kakua Warriors (Bo District, 1982) separado; \"Kambul Eagles\" (1995/96) = Kamboi "
        "Eagles; Mount Aureol (até 2008/09) separado do Freetonians SLIFA (Mount Aureol SLIFA); \"Maes\" e \"Kono\" "
        "(1981) só com o nome da página. O ogol põe a 2019 um ano depois e o turno da 2021/22 em 2022, e tem 0-0 em "
        "jogos sem resultado (2023/24 e 2024/25).",
    ],
    "bdi-1": [
        "1963 a 1996 sem página de temporada na RSSSF: só o campeão da lista, e o vice (Vital'ô) só nos 7 anos da "
        "nota [*2]. 1997 a 2009 pela página de cada temporada, com parte dos jogos: 1997 (6 jogos), 1998 (2 jogos e o"
        " topo de 3), 1999 (a fase final), 2000 e 2001 (só o topo), 2002 (só o campeão), 2003 (7 jogos, sem campeão),"
        " 2004 (5 jogos e o topo de 4), 2005 a 2007 (a fase nacional), 2008 (76 jogos e o topo de 4) e 2009 (47 jogos"
        " e a tabela da 22ª rodada de 26, sem vice). Fonte que resolveria: o arquivo da Fédération de Football du "
        "Burundi (FFB) ou a imprensa de Bujumbura (Le Renouveau, Iwacu).",
        "Decisões do Guilherme (23/12, opção A em todas): 1973 e 1993 ('no championship') fora; 2003 sem campeão, com"
        " os 7 jogos conhecidos; de 2005 a 2007 só a fase nacional (as ligas de Bujumbura e do Interior na "
        "observação); em 2001 e 2004 a liga de Bujumbura (o Interior de 2001 fora); rótulos das páginas da RSSSF (o "
        "2010 e o 2010/11 são edições distintas); Maniema = Maniema Fantastique, TP Bata = Vital'ô, LLB Académic = "
        "LLB S4A; vice da RSSSF onde houver, com uma fonte só antes de 2017/18. 2 pontos por vitória até 1994, sem "
        "tabela que confirme (as de 2001 em diante fecham com 3).",
        "Divergências explicadas no relatório: 2014/15 (derrota por 0-1 dada aos dois: um gol contra a mais na tabela"
        " para o Inter Star e a Académie Tchité); o mesmo mandante nos dois turnos em 2008 (9 confrontos), 2010 (22),"
        " 2010/11 (6), 2011/12 (1), 2013/14 (6), 2014/15 (1), 2015/16 (2) e 2018/19 (3, como no ogol), sem 2ª fonte "
        "antes de 2017/18. O ogol troca o mando em 8 jogos de 2020/21 a 2023/24, indica o mando trocado na página em "
        "Athlético x Aigle Noir (6/12/2020), dá outra data em 47 jogos de 2018/19 e 2019/20 (a de antes do "
        "adiamento), dá 0-0 em 5 jogos de janeiro de 2025 e repete Muzinga x Aigle Noir em 2025/26. Em 1999 o ogol dá"
        " o placar dos dois 'bt' (Chanic 3-0 Maniema, Vital'ô 1-0 Chanic): ficou a RSSSF, sem placar.",
        "Artilheiros com duas fontes só em 2008 (Eric Gatoto, 18; COD1-009). Em 2007 os 12 gols de Wembo Sutch são do"
        " grupo de Bujumbura, fora da edição; os outros anos da lista do en não têm artilheiro na RSSSF. Autores dos "
        "gols só em 2 jogos; cartões, nenhum.",
        "Identidade a conferir: Athlético Olympique = Athlético Academy = Athlético New Oil (fusão com o New Oil FC "
        "em 2021/22; o ogol usa o mesmo código); LLB S4A = LLB Académic = LLB Amasipiri; Bujumbura City = Les "
        "Guêpiers du Lac ('apparently renamed'); Magara Star = Nyanza United; Ngozi City (Muremera) = Olympic "
        "Muremera, separado do Ngozi City de 2024/25 (ex-Lumière; o ogol usa o mesmo código para os dois); BS Dynamik"
        " = Burundi Sports Dynamic (o campeão de 1972, pela Wikipédia en, sem nota da RSSSF); o Espoir de 1969 "
        "separado do Vital'ô (a nota [*V] diz que o Vital'ô se chamou Espoir em 1971-72, mas a lista conta o título "
        "de 1969 à parte); Les Jeunes Athlétiques separados da Académie Tchité ('possibly a new name'). Nomes com a "
        "cidade nos genéricos (Aigle Noir de Makamba, Royal FC de Muramvya, Santos de Cibitoke, Elite de Bujumbura, "
        "Espoir de Gatumba, FC Touba de Bujumbura).",
    ],
    "lbr-1": [
        "De 1963 a 2000/01, a RSSSF não tem jogos, fora os 2 de 1969 e os 2 de 2000/01: 20 anos só com o campeão; em "
        "1979, 1984, 1986, 1989, 1994, 1996 e 1999, só a ordem, os pontos, o topo ou os participantes; em 1992 e "
        "1993, só as tabelas. De 2002 a 2016, só parte dos jogos (2012 sem nenhum; 2010/11 só com o campeão na "
        "classificação). Fonte que resolveria: o arquivo da Liberia Football Association ou a imprensa de Monrovia "
        "(Daily Observer, The New Dawn).",
        "Decisões do Guilherme (23/12, opção A em todas): 1956-62 fora; 1997 e 1999 com o campeão da lista da RSSSF "
        "(a Wikipédia dá o contrário); os rótulos da lista (\"1999\", \"2000/01\", \"2013\"); 1969 sem campeão, com os 2 "
        "jogos; as edições só com o campeão entram; 2025/26 sem os jogos do Jubilee FC; a RSSSF é a base e o ogol "
        "confere.",
        "2 pontos por vitória até 1989: a soma da tabela de 1989 confirma; antes de 1989 é presumido. 1991 não tem "
        "dados e ficou com 3. Em 2016 vale a tabela publicada (a correção da RSSSF fica fora); em 2016/17, a de 10/9;"
        " em 2021/22, o \"awarded 3-0?\" de Nimba United x LPRC Oilers (a tabela da RSSSF conta o 2-1; fica o 3-0, como"
        " na Wikipédia).",
        "Artilheiros com duas fontes em 2 anos (COD1-009): 2018 e 2020/21. Divergem ou só têm uma fonte: 1993 (RSSSF:"
        " Anthony Papie Sumo, 22; Wikipédia: \"Mariconino\", 23), 2002 (só a RSSSF) e 2011-12, 2012-13 e 2021-22 a "
        "2023-24 (só a Wikipédia). Autores dos gols só em uns poucos jogos (2007, 2008, 2009, 2016, 2018); cartões, "
        "nenhum.",
        "Identidade a conferir: Roots FC = UMC Roots e Jubilee FC = PYC Jubilee (unidos sem nota explícita); o FC "
        "Fassell de hoje (ex-Muscat, ex-FC Kallon-Liberia) separado do FC Fassell de Sanniquellie, de 2012 a 2019 (a "
        "Wikipédia en trata os dois como um só); MC Breweries = Monrovia Breweries International; Monrovia Black Star"
        " = os \"Black Stars\" de 1989 a 1994 e o \"L. Black Star\" de 2010/11. O ogol chama o Nimba FC de 2019 de \"Nimba"
        " Kwadoe\" e troca o mando em 6 jogos (2022/23 e 2023/24).",
    ],
    "eth-1": [
        "1944 a 1997 pela lista de campeões da RSSSF e as poucas páginas de temporada: só o campeão em 43 anos (de "
        "1948 a 1995; as páginas de 1948, 1985, 1988 e 1989 só trazem o campeão); alguns jogos soltos em 1944 (a "
        "final, só o vencedor), 1953 (a final), 1964 (a mini-liga dos 4 campeões regionais), 1996 (a final e o 3º "
        "lugar) e 1997 (semifinais e final); só a tabela em 1984 e a classificação incompleta em 1972 (só o saldo) e "
        "1994 (a ordem e alguns pontos). Da National League: 2000/01 (151 dos 182 jogos), 2005/06 (os resultados "
        "reportados e o topo da tabela) e 2007/08 (18 jogos e a tabela de 25 clubes só com o saldo) incompletas; "
        "2010/11 e 2011/12 só com a tabela. Fonte que resolveria: o arquivo da Ethiopian Football Federation ou a "
        "imprensa de Addis Abeba (Ethiopian Herald, Addis Zemen).",
        "Decisões do Guilherme (23/12, opção A em todas): começa em 1944 (80 edições, 79 campeões); as ligas "
        "regionais italianas (1938/39 e 1939/40) e o campeonato de Shoa fora; os clubes de Asmara e da Eritreia "
        "(Asmara Brewery = Hamassien = GS Asmara, Embassoyra = Akale Guzay, Tele SC e Key Baher) com país ERI: o "
        "futuro eri-1 terá de usar os mesmos nomes de exibição; 2019/20 sem campeão, com a tabela da interrupção; "
        "1991, 1992 e 2006/07 com o campeão dado pela federação (em 2006/07 o Hawassa City em 1º, acima do Saint "
        "George); 2007/08 com a tabela de 25 clubes; 2005/06 com o topo da tabela; o play-off de 2020/21 e os 3 "
        "clubes de Tigré sem jogos fora; St. George = Brewery.",
        "Tabelas conferidas com a soma dos jogos em 24 anos (de 1997/98 a 2025/26), 21 fechando. Ficam sem terceira "
        "fonte 1999/00 (a tabela não fecha consigo mesma: 381 gols pró e 383 contra) e 2001/02 (Muger Cement e "
        "Ethiopia Medhin, 1 gol); em 2006/07 o Air Force 7-0 Metehara Sugar vem depois da tabela da interrupção. Em "
        "2000/01 a linha do Wonji Sugar soma 23 jogos e não 26. 2004/05 está completa (a pesquisa a dava como "
        "incompleta). As tabelas da Wikipédia en de 2010/11 e 2011/12 (os anos só com a tabela) diferem da RSSSF em 6"
        " e 10 linhas; fica a RSSSF.",
        "Artilheiros com duas fontes em 4 anos (2001/02, 2004/05, 2007/08 e 2011/12; COD1-009): a RSSSF dá o "
        "artilheiro em poucos anos; em 2011/12 a Wikipédia en dá 22 gols ao Adane Girma e a RSSSF e a pt, 23. Autores"
        " dos gols em 6 de 11.356 gols; cartões, nenhum.",
        "Identidade a conferir: Saint George = Brewery; Mekelakeya = Army = Mechal = Ground Forces = Defence; Ethio "
        "Electric = Mebrat Hail = EELPA = EEPCO; Ethiopian Coffee = Ethio-Bunna; Ethiopia Medhin = Insurance; "
        "Commercial Bank of Ethiopia = Banks = CBE; Dire Dawa Railway = Medr Babur; Jimma Aba Jifar = Jimma City (o "
        "Jimma Aba Coffee separado); Midre Genet Shire = Suhul Shire; Arba Minch City = Arba Minch Textile (promovido"
        " em 2010/11). Juntados sem nota explícita: o Police de 1984 com o Omedla, o Woldya City com o Woldia SC, o "
        "Banks de 1994 com o CBE; o 3º de 1994 (\"Textiles\") sem identidade, como \"Textiles (Etiópia)\". O ogol chama o"
        " Jimma Aba Coffee de 2016/17 de \"Jimma Aba Jifar\" (o mesmo código 229511: cuidado com o escudo), troca o "
        "mando em 6 jogos (2016/17, 2021/22, 2022/23 e 2025/26) e o clube em 6 jogos de 2022/23 e 2024/25.",
    ],
    "les-1": [
        "1970 a 1987, 1990, 1991 e 1994 a 1997/98 só com o campeão da lista da RSSSF; 1988, 1989, 1992, 1993 e "
        "2011/12 só com a tabela final; de 1999 a 2006/07 só parte dos jogos (de 1 a 66 por temporada), com a "
        "classificação só do campeão (2001/02, 2003/04, 2004/05, 2005/06) ou do topo (1999, 2000, 2000/01, 2002/03). "
        "Fonte que resolveria: o arquivo da Lesotho Football Association (LeFA) ou a imprensa de Maseru (Lesotho "
        "Times, Public Eye).",
        "Decisões do Guilherme (23/12, opção A em todas): 1969 (\"not considered official\") e a era colonial fora; "
        "rótulos como as páginas (1997/98, duas metades de 2000/01 em diante, 2021/22 para dez/2020 a mai/2022); 1999"
        " com o Championship Playoff como fase final; tabelas parciais não viram classificação; 2004/05 com o "
        "Likhopo; 2019/20 com o Bantu campeão declarado; 2017/18 sem o Sundawana; play-offs de acesso e copas fora.",
        "2009/10 com a divergência do Roma Rovers (3 gols tirados pela liga, explicada); 1993 com a linha do Bantu "
        "que não fecha (\"mistake apparently with Bantu\"); 2008/09 com a linha do Joy consertada pelos jogos (12-9-9);"
        " 2025/26 com o 6-1 do Lijabatho (a liga contou 5-1; a tabela da RSSSF conta 6-1).",
        "Artilheiros com duas fontes em 4 anos (COD1-009: 2000/01, 2005/06, 2014/15 e 2021/22; os de 2018/19 e de "
        "2022/23 a 2025/26 só na Wikipédia); autores dos gols só num jogo (1999); cartões, nenhum.",
        "Identidade a conferir: LMPS = RLMP (1988 a 1993); Roma Rovers = NUL Rovers = Maseru Rovers; Mazenod Swallows"
        " = Maseru Swallows; Mphatlalatsane de Maseru e de Leribe; o Police (Maseru), campeão de 1972, separado do "
        "LMPS (a Wikipédia en liga um ao outro); o ACE Maseru, que o ogol chama de \"Arsenal Maseru\" com o código do "
        "Arsenal (2023/24 e 2024/25). O ogol erra o ano de várias datas (2017/18 a 2022/23) e troca o mando em 3 "
        "jogos.",
    ],
    "cta-1": [
        "1968 a 1992 e 1995 a 1998 pela lista da RSSSF: só o campeão, ou o topo da tabela em 1981, 1982 e 1984. De "
        "1999 a 2019/20, parte dos jogos (de 1 a 95 por temporada), com a classificação só do campeão (1993/94, 2001,"
        " 2003, 2009, 2012, 2018/19) ou do topo (2000, 2004, 2006, 2011, 2013/14, 2016, 2016/17). A temporada inteira"
        " só em 1993, 1993/94 (até a 21ª rodada), 2021/22 e 2024/25. Fonte que resolveria: o arquivo da Fédération "
        "Centrafricaine de Football (FCF) ou a imprensa de Bangui (Radio Ndeke Luka, Centrafrique Presse).",
        "Decisões do Guilherme (24/12, opção A em todas): de 2020/21 a 2023/24 a Ligue de Bangui, com o Championnat "
        "National fora; 1998 e 2002 sem campeão; 1969, 1970 e 1972 fora (a Wikipédia fr dá o Anges de Fatima, sem "
        "fonte); a Super Ligue 2025/26 espera a página da RSSSF (cafr2026); rótulos 1993/94, 2018/19 e 2015/16; "
        "2020/21 com o playoff Red Star x DFC8; 2003 e 2001 com o campeão declarado; a era colonial (1958) fora.",
        "Tabelas que não fecham, publicadas como estão: 2015/16 (Olympique Réal \"[10 losses?]\", Sporting Club de "
        "Bangui \"[15 points?]\"), 2017/18 (Anges de Fatima \"[-3?]\") e 2023/24 (os gols). 2020/21: o FC FDS 1-3 JS "
        "Boeing, que a tabela de resultados conhecidos da RSSSF conta como 3-1, sem terceira fonte. 2019/20 "
        "abandonada pela Covid-19, sem campeão, com a tabela de 7 de março.",
        "Artilheiros: nenhum (a RSSSF dá os de 2015/16, 2016/17 e 2017/18, sem segunda fonte: COD1-009); autores dos "
        "gols e cartões, nenhum.",
        "Identidade a conferir: o \"Abeilles du Stade Centrafricain\" de 1999 entrou como o Stade Centrafricain; o FCDN"
        " de 2001 ficou separado do FC FDS (FACA); o SCB, que a copa de 2004 chama de \"Sté C. Brasserie\", entrou como"
        " o Sporting Club de Bangui; ECB = Espoir Club de Bégoua; o FC SOS de Gbangouma e o SOS Pius Njawe ficaram "
        "separados. O ogol só tem os 3 jogos da fase final de 2003, com o Réal Comboni no lugar do Olympique Réal e "
        "outra data no 5-0 do Tempête Mocaf.",
    ],
    "ssd-1": [
        "2013 a 2015 pela página de cada temporada da RSSSF, com só parte dos jogos. 2013: o torneio de novembro com "
        "6 resultados, sem tabela nem final. 2014: 19 placares, 3 jogos só com o vencedor e 4 sem resultado, sem "
        "tabela. 2015: só a final; a chave de 12 clubes vem sem resultados. Em 2013 e 2014 a classificação é "
        "calculada e não há vice (`SEM_VICE`). Sem resultado também Nile City x Al-Gadesia (2018) e Tiger de Kuajok x"
        " Aweil United (2019). Fonte que resolveria: a South Sudan Football Association ou a imprensa de Juba (Juba "
        "Monitor, Eye Radio, Radio Tamazuj).",
        "Decisões do Guilherme (24/12, opção A em todas): o torneio de 2011/12 (\"unofficial\") fica fora; 2020 fica "
        "fora, como 2012, 2016, 2021 e 2022; entra só a fase nacional entre os campeões regionais; 2024 entra com o "
        "El-Merriekh de Bentiu e os 24 jogos; a Premier League de dez/2024 a mai/2025 é a \"2025\"; 2013 a 2015 entram "
        "com os jogos que houver; o jogo extra de 19/10/2018 fica fora; os clubes de Abyei ficam com o país SSD. Pela"
        " mesma regra, ficam fora o \"South Sudan Tournament 2013\" e a National League de 2026 (2ª divisão).",
        "Divergências que ficam (sem terceira fonte): a final de 2015 é 3-1 na RSSSF e 1-0 no ogol e no texto da "
        "Wikipédia fr; os pênaltis da final de 2018 são 5-6 na RSSSF e 6-7 no ogol. A Wikipédia pt diz que não houve "
        "campeonato em 2014; a en não tem a 2024 e dá o Super Star de Bor (campeão da National League, hoje 2ª "
        "divisão) em 2025/26.",
        "Artilheiros: nenhum. A lista \"Top goalscorers\" do artigo en da Premier League (2024-25 e 2025-26) não tem 2ª"
        " fonte (COD1-009). Autores dos gols só nas finais de 2015 e 2017 (7 gols); cartões, nenhum.",
        "Identidade a conferir: Tiger de Kuajok = Tiger United de 2014 (pela lista da MTN Cup de 2015); Al-Salam de "
        "Wau = Salaam FC (Wau) de 2023 (o mesmo código no ogol); Al-Merikh de Renk de 2017 = El-Merriekh (Renk) de "
        "2023; Aweil United = 22 Brothers. Ficam separados, sem nota que os ligue: Olympic de Bentiu e Olympic de "
        "Renk; Al-Malakia de Juba e Al-Malakia de Torit; Imatong de Torit e de Melut; Tahrir de Yambio e de Melut. O "
        "ogol junta o Aweil Star (2017) com o Aweil United (2019) e o Al-Merikh de Abyei (2017) com o Abyei City "
        "(2019); aqui eles ficam separados. Em 2019 o ogol põe 0-0 num jogo sem resultado na RSSSF.",
    ],
    "mri-1": [
        "1935 a 1996/97 pela lista de campeões e pelas poucas páginas de temporada da RSSSF: só o campeão em 46 "
        "edições (1935 a 1981/82, 1983/84, 1984/85, 1986/87, 1987/88, 1989/90 e 1991/92); 1985/86 e 1993/94 com um "
        "jogo só; só a ordem e os pontos em 1982/83; só a tabela final em 1988/89, 1990/91, 1992/93 e de 1994/95 a "
        "1996/97 (e em 2011 e 2011/12); 1997/98 só com as rodadas 1 a 7 da 1ª fase (de 14). Fonte que resolveria: o "
        "arquivo da Mauritius Football Association ou a imprensa de Port Louis (L'Express, Le Mauricien).",
        "Decisões do Guilherme (24/12, opção A em todas): a era colonial entra (desde 1935); 1957 com o FC Dodo e os "
        "Faucons (co_campeao, sem vice); 1970 fica fora (\"other source: FC Dodo\"), como os outros anos sem "
        "competição, 2000 e 2021/22; os rótulos da lista (2001 = nov/2000 a set/2001; 2024); 2019/20 e 2020/21 sem "
        "campeão, com a tabela da interrupção; os clubes refeitos na reorganização de 2000 separados dos de antes; "
        "Maurice Espoir e CTNFB sub-19 como clubes; 2007/08 sem os jogos do Olympique de Moka. Ficam fora também os "
        "play-offs de acesso de 1997/98, 2004/05, 2005/06 e 2014/15.",
        "Tabelas conferidas com a soma dos jogos em 27 tabelas: 22 fecham. Em 2002, 2003, 2005/06 e 2006/07 ficam "
        "divergências pequenas, sem terceira fonte (a tabela da Wikipédia fr é a da RSSSF). Em 2001 a tabela "
        "divulgada, que é a classificação, difere da dos resultados conhecidos em 7 linhas; a página marca com \"?\" os"
        " placares alternativos que explicam quase tudo. 1994/95: os pontos da tabela não fecham com nenhum sistema.",
        "Artilheiros com duas fontes em 10 anos (COD1-009: 1992/93, 1996/97, 2001 a 2004/05 e 2006/07 a 2008/09). "
        "Ficam de fora 2005/06 (a lista da RSSSF é só da fase preliminar) e 2014/15 (RSSSF: Sewram Gobin, 26; "
        "Wikipédia: Ashley Nazira, 18); de 2010 em diante só a Wikipédia tem. Autores dos gols só de 2006/07 a 2010; "
        "cartões, nenhum.",
        "Identidade a conferir: Cadets Club = Hindu Cadets; Scouts Club = Muslim Scouts Club. Os clubes de depois de "
        "2000 ficam separados dos de antes: Olympique de Moka x Sunrise Flacq United; Curepipe Starlight SC x "
        "Curepipe Cosmos e Curepipe SC; Grand Port United x Mahébourg United; AS Port-Louis 2000 x Roche Bois Boy "
        "Scouts e Entente RBBS/St. Martin. Faucon Flacq SC = Faucon Noir (1995/96 e 1996/97; a Wikipédia fr põe esse "
        "nome em 1997/98) = Faucon SC (Curepipe), separado dos Faucons de 1949 a 1958. O La Cure Waves, campeão de "
        "2025/26, fica separado do La Cure Sylvester SC. O ogol troca o mando em 4 jogos (2016/17 e 2024), dá 0-0 em "
        "11 jogos e o placar ao contrário em 5 jogos de 2024/25, e dá as datas marcadas dos jogos adiados de 2017/18 "
        "e 2018/19.",
    ],
    "cha-1": [
        "1961/62 a 2008 só com o campeão (23 edições; a RSSSF não tem página antes de 2002, e as de 2005, 2006 e 2008"
        " só dão o campeão); 2009/10 com 2 jogos, 2013 só com a final e 2014/15 com 14 resultados e a classificação "
        "só com os pontos. A nota da lista da RSSSF diz que vários campeões antigos talvez sejam os da liga de "
        "N'Djaména. Fonte que resolveria: o arquivo da Fédération Tchadienne de Football Association (FTFA) ou a "
        "imprensa de N'Djaména (Tchadinfos, Le Progrès).",
        "Decisões do Guilherme (24/12, opção A em todas): fora 2010, 2011, 2012 e 2014 (só a liga de N'Djaména), os "
        "anos de campeão desconhecido (inclusive 2001/02 e 2002/03) e os não disputados (inclusive 2003/04, 2021, "
        "2024 e 2025); 2016 e 2017 sem campeão, com a Zona de N'Djaména de 2016 e as zonas e a fase final de 2017; "
        "rótulos como a lista; em 2019 as datas da RSSSF; homônimos separados, com a cidade no nome.",
        "2017 com só 6 jogos nas Zonas 2 e 3 e a fase final com a tabela dos resultados conhecidos (o Gazelle, "
        "excluído, depois dos 11 da fase final); 2020 com a tabela do grupo B só da 4ª rodada (fora da conferência; o"
        " grupo B pelos jogos, na ORDEM_FINAL); a tabela da Wikipédia en de 2014/15 não fecha (25 e 27 jogos num "
        "campeonato de 22 rodadas); o play-off do rebaixamento da 2025/26 sem resultado.",
        "Artilheiros: nenhum com duas fontes (COD1-009; em 2019 a RSSSF dá o Brahim Hassan sem os gols e a Wikipédia "
        "en dá o Hassane Brahim na lista e o Goyam César no artigo da temporada); autores dos gols só em 3 finais (7 "
        "gols); cartões, nenhum.",
        "Identidade a conferir: AS CotonTchad de N'Djaména (o Ascot) x AS CotonTchad de Moundou (em 2017 o \"AS "
        "Coton/Tchad\" é o de Moundou); Renaissance de N'Djaména, d'Abéché e de Moussoro; Gazelle de N'Djaména e de "
        "Sarh; Aiglons de N'Djaména e de Hadjer-Lamis; Foullah Edifice de N'Djaména e de Moussoro; Elect-Sport de "
        "N'Djaména e de Bongor; AS Lycod de Doba = Lycot = Aslycod; Eléphant de Zakouma (d'Am-Timan = du Salamat); "
        "Scorpion de Faya (Bourkou = Borkou); AS Commune de Kélo = AS Mairie de Kélo. O ogol erra o mês de 2019 "
        "(outubro no lugar de junho), troca o mando da final de 2020 e chama o Gazelle de Sarh e o Espoir de Guéra de"
        " \"Gazelle FC\" e \"Espoir De Bongor\" em 2022.",
    ],
    "eri-1": [
        "1994/95 a 2014 pela lista de campeões da RSSSF e as poucas páginas de temporada. Há só o campeão em 1994/95,"
        " 2001/02 a 2003/04, 2006, 2010, 2011, 2014 e 2023, e o campeão e os participantes em 1997/98 a 1999/00 e "
        "2013. 2000/01 e 2012 trazem 5 e 1 resultados. 1995/96 e 1996/97 trazem parte das rodadas e a tabela desses "
        "jogos. 2006/07 tem uns 25 jogos e a tabela de 11 de outubro (jogos e pontos); 2008, a tabela final e 9 jogos"
        " do Tesfa; 2009, a tabela só com o saldo e 3 jogos; 2018/19, a tabela só com os pontos e 6 jogos. Só a "
        "2004/05 está completa. Fonte que resolveria: o arquivo da Eritrean National Football Federation (ENFF) ou a "
        "imprensa de Asmara (Eritrea Profile, Haddas Eritrea, Shabait).",
        "Decisões do Guilherme (24/12, opção A em todas). Os rótulos são os das páginas da RSSSF (1994/95, 2001/02, "
        "2002/03 e 2003/04 deduzidos do ano final da lista). 2006 entra com o campeão nacional (Al-Nasr de Keren), "
        "sem o Central Region Championship (Adulis). Ficam fora 1994 e 2020 (campeão \"not known\"). 2024, 2025 e "
        "2025/26 entram só com o Eritrean Club Championship, sem a Maekel League e sem o play-off de qualificação de "
        "2026. O Red Sea é o Key Baher do eth-1 (o mesmo nome de exibição). A era colonial e os títulos \"as part of "
        "Ethiopia\" ficam fora.",
        "Tabelas conferidas com a soma dos jogos: 2004/05 e os dois grupos de 2025/26, os grupos fechando. Em 2004/05"
        " a tabela não fecha consigo mesma (516 gols pró e 515 contra), e 6 linhas diferem só nos gols, sem terceira "
        "fonte. 1995/96 e 1996/97 são tabelas dos jogos conhecidos: a de 1995/96 fecha em 8 das 9 linhas (o Awet tem "
        "2 gols a mais), a de 1996/97 em todas. Em 2008 a linha do Al-Tahrir não soma (22 jogos, 21 resultados), a do"
        " Mdlaw Megbi tem 1 ponto a menos, e o Ghedem e o Hintsa jogam com o Tesfa fora da tabela. Ficam sem vice "
        "1995/96, 1996/97, 2006/07 e 2018/19 (tabelas do meio do campeonato). As Wikipédias fr e pt dão o Adulis em "
        "2006 (a RSSSF e a en: Al-Nasr de Keren).",
        "Artilheiros: nenhum ano (COD1-009: só os de duas fontes; a RSSSF dá o de 2025, sem outra fonte). Autores dos"
        " gols só em 3 jogos de 2025/26; cartões, nenhum. Faltam 2 jogos dos grupos de 2025/26, sem resultado na "
        "página (\"unk\").",
        "Identidade a conferir: Key Baher = Red Sea = Keih Bahri e Asmara Brewery = Brewery = Asmara Bira/Berra/Beer,"
        " os mesmos clubes do eth-1. Pelas notas: Al-Tahrir = Police; Awet = Eritrea Shoe Factories; Food Factory = "
        "F.P.; Kinfi = Air Force = Haile Ayer; Mdlaw Megbi = Megbi; Al-Nasr de Keren = Alneser. Juntados pela grafia:"
        " Edaga Hamus, Geza Banda (com o \"Geza Banda Centro\"), Akria e Akrai, Maitemenai, Adi Kieh, e o \"Anseba\" de "
        "2025 e 2025/26 com o Anseba Sports Club. Separados o Denden (Asmara) e o Denden de Keren, e o \"Asmara\" "
        "(2004/05) e o Asmara Brewery. O \"Debub\" e o \"Gash-Barka\" de 2025 têm nome de região. O ogol não tem a liga.",
    ],
    "stp-1": [
        "1975/76 a 1978/79, 1980/81, 1985/86, 1987/88, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95 e 1996 só com o "
        "campeão (13 edições; o vice da lista em 1978/79 e 1980/81, só com \"bt\"): a RSSSF não tem a final (não há "
        "página, ou a página só traz os campeões das ilhas ou a liga de São Tomé). 1998 só com a final da lista "
        "(2-1), sem data e sem o mando. Fonte que resolveria: o arquivo da Federação Santomense de Futebol ou a "
        "imprensa de São Tomé.",
        "Decisões do Guilherme (24/12, opção A em todas): a era colonial (1935 a 1974) fora; só a fase nacional, sem "
        "as ligas das ilhas; 1975/76 (experimental) dentro, sem jogos; 1997 (\"not awarded\") fora; as 13 edições sem "
        "final só com o campeão; rótulos da RSSSF; 2009/10 com o 3-1 da final abandonada (\"result stood\"); 1998 com a"
        " final da lista, sem data; um clube só para os vários nomes de Sundy, Porto Real, Operários, Andorinha, "
        "Bairros Unidos, 6 de Setembro e Agrosport.",
        "Campeões a conferir: 1975/76 só na RSSSF (as Wikipédias en, fr e pt começam em 1977); a Wikipédia pt põe o "
        "Operários campeão em 1992 (sem disputa para a RSSSF, a en e a fr); a nota da RSSSF diz que algumas fontes "
        "dão o Praia Cruz em 1992 e em 1997.",
        "Datas e mando: 2004 com a final em 16/04/2005; 2024 com a 2ª mão em 23/10 (RSSSF) ou 26/10 (ogol); 1998 sem "
        "data e com o mando desconhecido. O ogol só tem as finais de 2013, 2016, 2018, 2019 e de 2021/22 a 2026 (18 "
        "jogos, todos casados).",
        "Artilheiros pela contagem dos gols com autor (2 gols ou mais, como nas Comores) em 12 anos: são os da final,"
        " não os da temporada. Autores dos gols em 91 dos 129 gols (em 2001, \"Kabagema\" para os dois gols da 1ª mão);"
        " cartões, nenhum.",
    ],
    "dji-1": [
        "1988 e 1994 a 1999/00 só com o campeão da lista da RSSSF (de 1994 a 1999/00 não há página); 1987 só com o "
        "campeão (19 pontos) e três participantes; 1991 só com a tabela final; de 2000/01 a 2007/08 só parte dos "
        "jogos (de 1 a 20 por temporada, muitos listados sem placar), com a classificação só do campeão e dos "
        "participantes (2001/02, 2003/04, 2004/05, 2005/06) ou do topo (2000/01, 2002/03, 2006/07, 2007/08); 2008/09 "
        "e 2009/10 só o topo da tabela; 2010/11 a tabela final e dois jogos. Fonte que resolveria: o arquivo da "
        "Fédération Djiboutienne de Football (FDF) ou o jornal La Nation.",
        "Decisões do Guilherme (24/12, opção A em todas): campeões de 1996/97 (FAD), 1997/98 (CDE) e 1999/00 (AS "
        "Boreh) pela RSSSF e pela Wikipédia en (as fr e pt dão outros); CDE = AS Arta/Solar7; FNS = FNP = Police "
        "Nationale; o FC Arta (de 2024/25) separado; a Super Ligue de 2017 a 2019 fora; o jogo combinado FC Arta x "
        "Garde Côtes (2024/25) como derrota para os dois; rótulos da RSSSF (\"1996\" e depois \"1996/97\"). Fora também "
        "1989, 1990, 1992, 1993 e a 2026/27.",
        "2009/10 com o vice (AS Ali Sabieh) pela \"Top Final (?) Table\" da página, com 17 jogos; 2019/20 parada de "
        "março a julho de 2020 (as rodadas 13 a 18 de 29/07 a 05/09); 2022/23 com 9 clubes (a Police Nationale "
        "desistiu antes de começar); 2025/26 com três 0-3 por não comparecimento e -3 pontos para o AS Arta/Solar7 e "
        "a Garde Républicaine.",
        "Artilheiros com duas fontes em 3 anos (COD1-009: 2008/09, 2009/10 e 2013/14; 1988 pelo ACPM, fora do pacote;"
        " 2002/03 e 2011/12 divergem; os de 2018/19 a 2023/24 só na Wikipédia); autores dos gols, nenhum; cartões, "
        "nenhum.",
        "Identidade a conferir: CDE = AS Arta/Solar7 (decisão A); FC Arta separado; SID = Poste de Djibouti; Garde "
        "Républicaine = Guelleh Batal; Total = Jeunesse Espoir; AS Espérance Sportive Djibouti = Bahache/Université; "
        "ACS Hayableh = Académie CS/CNSS; SDC Group = Hôpital de Balbala; FC Kartileh = Al-Gamil (2003/04, 2004/05) e"
        " o \"Kartileh FC (aka Sheraton Hôtel (?))\" de 2007/08; separados o FC Kartileh e o AS Kartileh/UCIG, o "
        "Fratacci e o AS Barwaqo, o OCDE (1991) e o CDE, o ONED e o ONEAD. O ogol chama o Horizon Djibouti de 2013/14"
        " de \"Onead\", troca o mando em 4 jogos e dá datas e placares (0-0) diferentes, sobretudo em 2023/24.",
    ],
    "som-1": [
        "1967 a 2002, 2007 e 2009/10 só com o campeão da lista da RSSSF: de 1967 a 2001 não há página de temporada; "
        "2002 não teve liga \"própria\" (o Elman é campeão pela vaga na Kagame Cup); 2007 e 2009/10 só têm copas ou os "
        "resultados do Feynuus. 2003 só com a tabela final, sem os gols. Fonte que resolveria: o arquivo da Somali "
        "Football Federation (SFF) ou a imprensa de Mogadíscio (Hiiraan Online, Goobjoog).",
        "Decisões do Guilherme (24/12, opção A em todas): ficam fora a era colonial (1933 a 1946/47) e a tutela da "
        "ONU (1950/51 a 1959/60). 2002 entra só com o campeão. 2004/06 é uma edição só (38 jogos e a tabela final). "
        "2008/09 (\"not known\") fica fora. 2003 entra só com a tabela e 2009/10 só com o campeão. O Mogadishu City "
        "Club inclui o Mogadishu Municipality; o Heegan e o Somali Police ficam separados; o play-off do título de "
        "2021 é W.O. do Horseed.",
        "2022: o Midnimo, o Raadsan e o Jeenyo desistiram (jogos anulados; ficam no fim da classificação). O ogol "
        "diverge da RSSSF em três pontos: 29 placares do returno de 2023/24 (vários impossíveis), a 2024/25 com as "
        "datas um ano antes e o mando trocado em 2 jogos (2024/25 e 2025/26). Fica a RSSSF, que fecha com as tabelas.",
        "Sem artilheiros: a Wikipédia en só tem 2023/24 e 2024/25, sem 2ª fonte (COD1-009). Autores dos gols só em 2 "
        "jogos de 2004/06; nenhum cartão; nenhum vice de 1967 a 2002.",
        "Identidade a conferir: Mogadishu City Club = Conis = Banaadir Telecom = Banaadir SC = Mogadishu "
        "Municipality; Dekedda = Ports Authority = Ports FC (o Marine Club de 1984, \"related to Dekadaha?\", fica "
        "separado); Sahafi Hotel = SITT Daallo = Sahafi FC; LLPP Jeenyo = Lavori Publici = Jeenyo United; Gasko = "
        "GASCO = Kesco; Badbaado = Muqdisho FC; Jazeera SC = Mogadishu United = KIGS SC. Madbacadda = National "
        "Printing Agency vem do nome somali, do ogol e da Wikipédia en (a RSSSF não liga os dois). O Dalsan de 2003 "
        "(\"[Horseed?]\") fica separado do Horseed.",
    ],
    "sey-1": [
        "De 1979 a 1996 não há jogos: de 1979 a 1987, em 1989, 1991, 1992 e 1996 só o campeão. 1988, 1990 e 1995 só "
        "com a classificação incompleta da página: 1988 sem vitórias, empates e derrotas; 1990 sem o 10º, "
        "\"[unknown]\"; 1995 com a linha do St. Louis que não fecha. 1994 só com os 12 primeiros dos 21 da "
        "\"classification league\". De 1997 a 2003 (menos 2000 e 2002) e em 2016, jogos incompletos. Fonte que "
        "resolveria: o arquivo da Seychelles Football Federation ou o Seychelles Nation.",
        "Decisões do Guilherme (24/12, opção A em todas): começa em 1979, com o 1976 fora; a era da regionalização "
        "(1982 a 1992) e a \"classification league\" de 1994 entram; 2019 (transição não oficial) fica fora; 2002 com o"
        " La Passe campeão e o St Michel United co-campeão (coluna co_campeao); de 2020/21 a 2022/23 entram os "
        "grupos, a fase final e os playoffs de baixo; os W.O. de 2019/20 ficam sem data. Fora também o play-off de "
        "acesso de todos os anos.",
        "2000 com uma divergência pequena, sem terceira fonte: Saint Louis e Ascot com um gol a mais de cada lado na "
        "tabela. 2008: o St Michel x Foresters (\"later awarded 2-0?\") fica no 2-1, com que a tabela fecha. 2016: a "
        "tabela é \"based on known results\"; faltam 7 jogos e os 10 W.O. do Plaisance no returno, que vêm sem o mando."
        " 2021/22 e 2022/23: a ordem abaixo da fase final sai da posição no playoff de baixo e dos pontos.",
        "Artilheiros com duas fontes em 2 anos (2006 e 2008; COD1-009); autores dos gols só em 2008, 2009, 2010 e em "
        "uns jogos de 2017; cartões, nenhum.",
        "Identidade a conferir: os times de distrito dos anos 1980 estão juntos aos clubes de mesmo nome (Saint "
        "Louis, Plaisance, Bel Air, Beau Vallon, Rivière Anglaise, Anse Royale); a exceção é o Mont Fleuri, separado "
        "do Foresters e do Mont Fleuri FC. Saint Louis FC, Sunshine SC e Saint Louis Suns United separados. Red Star "
        "de Anse-aux-Pins separado do Red Star Defence Forces (= Defence Forces FC). Super Magic Brothers = SMB; "
        "Saint John Bosco = Bosco FC. O ogol troca o mando em 22 jogos (2012 e 2013), não tem a 3ª rodada de 2012 e "
        "repete a 13ª de 2013.",
    ],
}

# rótulo de cada dicionário de explicacoes.py
DICIONARIOS = {
    "CONSERTA_TEXTO": "Erros de digitação da página da RSSSF corrigidos antes da leitura",
    "CORRIGE": "Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados)",
    "EXTRAS": "Jogos acrescentados à mão (a página traz em texto corrido)",
    "TABELAS_FORA": "Tabelas da página que não são da edição",
    "EXPLICACOES": "Divergências entre fontes já explicadas",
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
        return [x for x in csv.DictReader(f) if x["competicao"] == slug and x["quem_corrige"] == "coleta-africa"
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
           f"Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/{slug}/pacote/`, do "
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
    out += ["", "Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em "
            "lote tem.", ""]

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
            f"- **Décadas sem cartões** (nenhuma fonte da África traz cartões em lote; ZAM1-028): {', '.join(sem_cart) or 'nenhuma'}.",
            "- Árbitro e estatísticas de jogo: nenhuma fonte em lote.", ""]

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
    pastas = ", ".join(f"`{x.name}/`" for x in sorted((RAIZ / "data" / "coleta" / slug).iterdir()) if x.is_dir() and x.name != "pacote")
    out += ["", f"- Fontes baixadas: `data/coleta/{slug}/` (uma pasta por fonte: {pastas})"
            + (f"; cache do ogol em `data/cache/ogol-{slug}/`" if (RAIZ / "data" / "cache" / f"ogol-{slug}").exists() else "") + ".",
            f"- Pacote: `data/coleta/{slug}/pacote/`; relatório: `docs/coleta/{slug}.md`.",
            "- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):", "", "```"]
    out += [f"python coleta/{slug}/{a}" for a in baixar]
    out += [f"python coleta/{slug}/importar.py", f"python coleta/{slug}/conferir.py [-v temporada]   # divergências",
            f"python coleta/comum-africa/testar_carga.py {slug} <scratchpad>", "python coleta/comum-africa/documentar.py",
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
    idx = ["# Coleta África — documentação", "",
           "Gerado por `python coleta/comum-africa/documentar.py`. Uma ficha por competição, com tudo o que o pacote "
           "tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, "
           "o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o "
           "que não deu para coletar e as pendências.", "",
           "Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-africa/COMECE-AQUI.md`. "
           "Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-africa.md`. Achados da revisão: "
           "`docs/revisao/achados.csv` (`quem_corrige` = `coleta-africa`).", "",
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
            "- 2ªs divisões, na ordem do guia geral, só quando o Guilherme pedir. Como fazer: "
            "`COMECE-AQUI.md`, seção 4.", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
