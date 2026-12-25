"""Gera a documentação completa da coleta Oceania em coleta/comum-oceania/documentacao/.

Uma ficha por competição (<slug>.md) e o índice (README.md). Tudo sai do que existe de fato:
- do pacote (data/coleta/<slug>/pacote/): o que cada campo cobre, década a década; formato do campeonato ao longo do
  tempo; campeões, vices, rebaixados e ajustes de pontos; artilheiros; conferência com as tabelas publicadas;
- do código (coleta/<slug>/): como as edições foram definidas (docstring de edicoes.py), identidade dos clubes (docstring
  de clubes_<pais>.py) e todas as correções e decisões com o motivo (explicacoes.py: EXTRAS, CONSERTA_TEXTO, CORRIGE,
  TABELAS_FORA, EXPLICACOES);
- do relatório da importação (docs/coleta/<slug>.md): fontes, regras e o que ficou de fora;
- dos achados da revisão (docs/revisao/achados.csv, quem_corrige = coleta-oceania) ainda abertos;
- de PENDENCIAS, abaixo: o que falta, mantido à mão.

Rode depois de cada importação ou correção: python coleta/comum-oceania/documentar.py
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
LIGAS: list[str] = ["nzl-1", "tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1", "sam-1", "asa-1", "tga-1", "nzl-copa", "sol-copa", "fij-copa", "ncl-copa", "tah-copa", "cok-copa", "sam-copa", "asa-copa", "tga-copa", "tuv-1", "kir-1", "nzl-2", "fij-2", "ncl-2", "tah-2", "van-2", "sam-2", "asa-2", "tga-2", "tuv-copa"]   # as competições da Oceania, na ordem da coleta (nzl-1, tah-1, ...)
PAIS: dict[str, str] = {"nzl-1": "nzl", "tah-1": "tah", "ncl-1": "ncl", "fij-1": "fij", "png-1": "png", "sol-1": "sol", "van-1": "van", "cok-1": "cok", "sam-1": "sam", "asa-1": "asa", "tga-1": "tga", "nzl-copa": "copa", "sol-copa": "sol", "fij-copa": "fij", "ncl-copa": "copa", "tah-copa": "copa", "cok-copa": "cok", "sam-copa": "sam", "asa-copa": "asa", "tga-copa": "tga", "tuv-1": "tuv", "kir-1": "kir", "nzl-2": "nzl2", "fij-2": "fij", "ncl-2": "ncl2", "tah-2": "tah2", "van-2": "van2", "sam-2": "sam", "asa-2": "asa", "tga-2": "tga", "tuv-copa": "tuv"}   # slug -> sufixo do clubes_<pais>.py

# o que falta em cada competição (manter à mão; os achados abertos da revisão entram sozinhos; a ordem geral está em
# COMECE-AQUI.md)
PENDENCIAS: dict[str, list[str]] = {
    "nzl-1": [
        "Fase nacional de 1994 sem jogos (28): a RSSSF e a Wikipédia só têm a tabela.",
        "Autores dos gols só de 1993-2007/08 (parte); de 2008/09 em diante só a página de cada jogo do ogol tem (não baixada).",
        "Ligas regionais de 2022-2025: as tabelas da RSSSF fecham com os jogos, salvo 2024 (Phoenix Reserves x Waterside "
        "Karori, 2 gols de cada lado) e 2025 (um gol do Wanaka): explicadas na conferência.",
        "Artilheiros: não coletados (a RSSSF lista só em algumas temporadas; a Wikipédia tem nas temporadas recentes).",
        "Datas: sem data em 1970-1995 (matrizes); 2 jogos regionais de 2023 (Auckland City x Eastern Suburbs, Birkenhead x "
        "Takapuna: o soccerassociation.com põe os dois jogos do par na casa do outro clube); o mata-mata de 1994 (semifinais, "
        "final preliminar e final), uma semifinal de 1997/98 e 2 jogos de 1999 (a RSSSF dá só \"[May ?]\" e \"[Aug ?]\") "
        "sem data (nenhuma fonte achada; o Papers Past, com o The Press até 1995, só à mão).",
        "Datas das ligas regionais de 2022-2025: do soccerassociation.com (jogo único com o mesmo mando e placar, ou só com o "
        "mesmo mando, e então o placar dele vai na observação), senão do ogol; quando diferem em um dia, vale o soccerassociation "
        "(na fase nacional de 2025 ele bate com a RSSSF e o ogol não).",
        "Fase nacional de 1994: o ultimatenzsoccer tem os 28 placares numa matriz sem mando de campo e sem data (só Central "
        "1-8 Napier, 24/07/1994): ficam de fora.",
    ],
    "tah-1": [
        "1948-1967 e 1972-1998 só com o campeão (e o vice em 8 anos): nenhuma fonte aberta tem jogos ou tabelas.",
        "1956, 1957 e 1961: a Wikipédia dá outro campeão (copia uma versão antiga da RSSSF); vale a RSSSF (decisão do "
        "Guilherme, 24/11/2026). Uma fonte da época (Journal de Tahiti) resolveria.",
        "1998/99 a 2004/05 com parte dos jogos; 2010/11 (playoff) e 2011/12 só com as tabelas.",
        "Autores dos gols só em poucas temporadas; artilheiros, cartões, estádio e público não coletados.",
    ],
    "ncl-1": [
        "1950-1983 e 1986-1996 só com o campeão (a final em 1964, 1971, 1977 e 1978; vice e 3º em parte dos anos).",
        "1963 e 1964: Club Sportif Militaire pela RSSSF atual; a versão antiga (USC, JS Vallée du Tir), copiada pela Wikipédia "
        "e pelo ogol, fica registrada. Um jornal da época (La France Australe) resolveria de vez.",
        "Identidades com evidência parcial: Entente Gélima, Wé-Luécilla, AS Auteuil x FC Auteuil (separados).",
        "Jogos sem placar (\"bt\", \"drw\", \"lt\") em 2004/05, 2013 e 2015; ligas das províncias e torneio das ilhas fora.",
    ],
    "fij-1": [
        "1977-1982, 1987, 1989-1993, 1995 e 1996 só com o campeão (vice em poucos anos); 1983-1988, 1994 e 1997 só a tabela.",
        "1998-2004 com parte dos jogos (as tabelas da página são as publicadas, algumas \"based on known results\"); 2011 e 2012 "
        "só a tabela na RSSSF.",
        "Tabelas com erro de digitação na própria página (vitórias + empates + derrotas diferente de jogos) entram com nota.",
        "Autores dos gols só em parte de 2001-2010; artilheiros, cartões, estádio e público não coletados.",
    ],
    "png-1": [
        "2011/12 só com a tabela da fase regular e o mata-mata (a RSSSF não tem as rodadas).",
        "Jogos sem placar na página (\"drw\", \"lt\", \"bt\") ficam de fora: 2 em 2023, 1 em 2025, 2 em 2026 e a disputa do 3º "
        "lugar de 2014 (o 3º entra na classificação).",
        "2021 fora (abandonada, sem campeão); o campeonato amador de clubes (1976-2005) e a National Premier League rebelde "
        "(2017-2018) não entram: podem virar competições à parte.",
        "Autores dos gols em poucas temporadas (a RSSSF quase não traz); artilheiros, cartões, estádio e público não coletados.",
        "Cidade desconhecida de alguns clubes regionais de 2019 e 2022 (fica só a província).",
        "2014: o replay de Admiralty Island (então Admiralty Palaiau) x Lae City (1-2) vem da Wikipédia en e do ogol, sem data.",
        "Admiralty Palaiau (2014-2015/16) e Admiralty Island (2024-2026) são um clube só, \"Admiralty Island\" (Guilherme, "
        "10/12/2026; fontes em coleta/png-1/clubes_png.py).",
    ],
    "sol-1": [
        "2000-2002 só com o campeão; 2004 só com a final (W.O.); 2011/12 só a tabela final; 2012/13 não houve.",
        "2026 fora até o título sair (depende de punições pendentes na federação: Green Shield ou Central Coast).",
        "2015/16: campeão Western United pela RSSSF (playoff final); a Wikipédia dá o Solomon Warriors (1º da fase regular).",
        "Jogos sem placar na página (\"drw\", \"bt\", \"lt\", \"unk\") em 2005/06, 2006/07, 2009/10, 2010/11 e 2015/16, "
        "explicados na conferência.",
        "Cidade desconhecida da maioria dos clubes das províncias (fica só a província); a do Kula FC também.",
        "Autores dos gols só em parte de 2005/06-2009/10; artilheiros, cartões, estádio e público não coletados.",
    ],
    "van-1": [
        "2011 e 2012 só com a tabela final; 2019 só com a fase final; 2014 e 2015 com parte dos grupos e das quartas sem "
        "placar na RSSSF.",
        "2016, 2018 e 2019: campeão pela lista da RSSSF e da Wikipédia; a RSSSF chama de \"VFF NSL Grand Final\" a decisão "
        "de 2018 e 2019 com o campeão de Port Vila (Erakor venceu as de 2016 e 2018): a confirmar com o Guilherme qual "
        "conta como título nacional.",
        "A liga de Port Vila (1975-2026) fica para a fase 4 (torneio regional); a Bred Cup e a VFF Cup (2004-2009) fora.",
        "Cidade desconhecida da maioria dos clubes das províncias (fica só a província).",
        "Autores dos gols só em poucas edições; artilheiros, cartões, estádio e público não coletados.",
    ],
    "cok-1": [
        "1950-1997 (menos 1984), 1999 e 2003 só com o campeão; 1951-1970, 1986 e 1988-1990 sem campeão conhecido (não "
        "entram); 1998/99 a 2008 com parte dos jogos.",
        "1950-1991 não oficiais (a federação só reconhece os títulos de 1992 em diante).",
        "1999: Avatiu pela RSSSF, pelo artigo da temporada na Wikipédia e pelo ogol; a lista da federação e a da Wikipédia "
        "dão Tupapa Maraerenga.",
        "Jogos sem placar na página em 2017, 2023 e 2026 (8 em 2026).",
        "Autores dos gols quase nenhum; artilheiros, cartões, estádio e público não coletados.",
    ],
    "sam-1": [
        "1979-1983, 1997, 1998, 2006, 2011/12 e 2013/14 só com o campeão; 1984, 1985 e 2012/13 só a tabela; 1999-2003, "
        "2005, 2007, 2008 e 2014/15-2017 com parte dos jogos; 1986-1996 sem campeão conhecido (não entram).",
        "Campeão por critério que muda: playoff entre campeões (1997-1999), líder da liga (2001), ANZ Cup (2003), final do "
        "playoff (2006, 2007), tabela somada (2024; o Lupe ole Soaga ganhou a final).",
        "2005: o Tuanaimoto Breeze tratado como o Lepea (decisão do Guilherme; a RSSSF de 2005 tem dúvida e o ogol separa).",
        "2026: a Wikipédia em espanhol dá o Lupe ole Soaga; vale a RSSSF (Vaipuna).",
        "Cidade (vila) desconhecida de vários clubes; autores dos gols só em 2004; artilheiros, cartões, estádio e público "
        "não coletados.",
    ],
    "asa-1": [
        "1976, 1981-1983, 1992, 1999, 2001-2003 só com o campeão (2002 com o vice); 1997, 2000 e 2005 com um ou dois jogos; "
        "2008, 2015 e 2017 com parte dos jogos; 2011 só as tabelas dos grupos e o mata-mata; 2025 só a tabela; 1977-80, "
        "1984-91, 1993-96, 1998, 2004 e 2006 sem campeão conhecido (não entram); 2020 não houve.",
        "Campeões duvidosos, com a observação: 1976 Tafuna Jets (a RSSSF dá o clube como fundado em 1987) e 2003 Manumea "
        "(\"assumed\" pela RSSSF, por um anúncio do primeiro-ministro de Samoa).",
        "2000: título dividido entre PanSa e Wild Wild West: sem campeão (como a D-31); o Wild Wild West não está entre os 8 "
        "participantes que a RSSSF lista.",
        "2016: o grupo inferior não terminou (3 jogos sem placar; a ordem final da RSSSF, sem os números).",
        "Cidade (vila) desconhecida de alguns clubes; autores dos gols só no mata-mata de 2018; artilheiros, cartões, estádio e "
        "público não coletados.",
    ],
    "tga-1": [
        "Sem jogos nem tabela em 22 edições (só o campeão; 1975, 1980/81 e 1998 com o vice ou o 3º; 1971/72 sem campeão); "
        "1984 e 1985 só a tabela, sem os gols; 2002 "
        "só os 2 primeiros; parte dos jogos em 1970/71, 1990, 1991, 2003, 2006, 2009, 2010/11, 2013/14, 2015 e 2019; só a "
        "final em 1999 e 2016-2018; jogos completos da liga só em 2013, 2021 e 2022.",
        "Sem campeão: 1971/72 (título dividido entre Kolofo'ou, Veitongo e Ngele'ia) e 1991 (a RSSSF não sabe o campeão); "
        "fora 1972-73, 1976-77, 1979, 1992-93, 1995-97 (sem campeão conhecido), 2010, 2020, 2024 (não houve) e 2026.",
        "2022: o placar da final (9-1) é do Oceania Football Center (a RSSSF só diz que o Veitongo venceu); 2021, 2022 e "
        "2023 com parte do mata-mata sem placar na RSSSF.",
        "Lotoha'apai United (\"Loto Ha'apai FC (Veitongo)\" na lista de campeões) separado do Veitongo FC; a RSSSF de "
        "2010/11 diz que o Veitongo da 1ª divisão talvez seja o próprio Lotoha'apai.",
        "Cidade (vila) desconhecida de vários clubes; autores dos gols só na final de 2010/11; artilheiros, cartões, estádio e "
        "público não coletados.",
    ],
    "nzl-copa": [
        "Completa: 98 edições, de 1923 a 2026 (sem 1937, 1941-1944 e 2020), em três partes.",
        "1923-1964: as eliminatórias regionais quase todas faltam (só as que a Wikipédia traz); finais das ilhas com placar "
        "diferente entre a Wikipédia e o Ultimate NZ Soccer em 8 anos (vale a Wikipédia, que cita os jornais).",
        "1965-2026: todas as fases pelo Ultimate NZ Soccer, conferido com a RSSSF e a Wikipédia; 52 placares divergentes "
        "(regra: duas fontes; sem isso a RSSSF; sem ela a Wikipédia; e o vencedor que joga a fase seguinte); data, estádio e "
        "autores só nos jogos que a Wikipédia tem (quase nunca antes de 2009).",
        "1952 sem campeão (taça dividida, D-31). 435 clubes sem cidade nem região (os automáticos, que só jogam a copa). "
        "Clubes que a Wikipédia liga a um clube atual (fusão ou troca de nome) ficaram separados quando não há prova.",
    ],
    "sol-copa": [
        "Só 2011 e 2012: a única copa nacional de clubes das Ilhas Salomão (fora a Solomon Cup, de seleções provinciais).",
        "Sem autores dos gols, cartões e público; os clubes e a identidade deles são os da sol-1 (coleta/sol-1/clubes_sol.py).",
    ],
    "fij-copa": [
        "A FACT (Fiji FA Cup Tournament), 1991-2026, sem 2021 (covid); fora o IDC, a Battle of the Giants, a supercopa e o "
        "National Club Championship (fase 4).",
        "1991, 1995-1999: só o mata-mata ou só a final na RSSSF; 1992: grupos só pela tabela; 1993 e 1994: só a final, da "
        "lista de campeões (a página de 1993 põe outra final, Ba 1-0 Labasa, que fica de fora).",
        "5 jogos sem resultado na RSSSF (2002, 2011, 2013) ficam de fora; tabelas publicadas que não batem com os jogos em "
        "2000, 2009 e 2012 (erros da página). 1997: título dividido (co-campeões Ba e Labasa).",
        "Autores dos gols só em algumas finais; cartões e público não coletados. Clubes = os da fij-1 (clubes_fij.py).",
    ],
    "ncl-copa": [
        "A Coupe de Calédonie, 1954-2026 (sem 1955 e 2024; 2021 parou nas quartas pela covid: sem campeão, D-31).",
        "1954-1998: só as finais (lista da RSSSF; finais repetidas de 1961, 1967, 1968 e 1976 com os dois jogos); "
        "1999-2026: só a fase nacional (16-avos ou oitavas em diante); as eliminatórias das províncias ficam de fora; 2010 só "
        "com a final.",
        "Jogos só com o vencedor (\"bt\"/\"lt\") como W.O. sem gols (6 em 2011). Clubes da ncl-1 e 57 que só jogam a copa "
        "(clubes_copa.py), vários sem cidade; Croix Bleue: a RSSSF diz Ponérihouen, a ncl-1 Nouméa.",
    ],
    "tah-copa": [
        "A copa da FTF (Coupe de Tahiti / Coupe de Polynésie / Coupe Tahiti Nui), 1938-2026 pela lista principal da RSSSF "
        "(sem 1993; 2020 parou nas quartas: sem campeão, D-31); a Coupe de Tahiti paralela de 2001-2006 fica de fora.",
        "Até 1998: 19 anos só com o campeão, os outros com a final (6 só com o vencedor); 1969/70 e 1970 completos; "
        "1999-2026 o mata-mata da RSSSF, com lacunas em 2000-2002, 2011, 2012 e 2015.",
        "2016/17 a 2024/25 conferidos com o calendário da FTF (placar igual; 6 datas diferentes, vale a RSSSF; estádio e "
        "data completados pela FTF). Clubes da tah-1 e 38 só da copa (clubes_copa.py).",
    ],
    "cok-copa": [
        "A Cook Islands Cup (Knock-Out Tournament de Rarotonga): as 45 edições com campeão conhecido (1950, 1978-1985, "
        "1991-2026); até 1997 só o campeão; 1998-2009 quase só a final; 2010-2026 o mata-mata (5 a 7 jogos por ano).",
        "2025: a Wikipédia dá outra 1ª fase e uma semifinal diferente; vale a RSSSF. Clubes = os da cok-1 (o Arorangi B "
        "de 1998/99 é o Puaikura B).",
    ],
    "sam-copa": [
        "As copas de clubes em mata-mata da federação (Samoa nunca teve uma contínua): Cup 1997-1999, FA Cup 2002, National "
        "Cup 2005 (sem campeão conhecido) e Samoa Cup 2009/10, 2010/11, 2012/13 e 2014; o Champ of Champs (2000-2008) fica "
        "para a fase 4.",
        "Quase só finais (1998, 2002 e 2014 só o campeão); 2005 e 2009/10 com mais jogos (2009/10: grupos, semifinais e "
        "final; a Plate e a Bowl de consolação fora). Clubes da sam-1 e 2 novos (Mynas Aele, EFKS Sinamoga).",
    ],
    "asa-copa": [
        "A FFAS President's Cup: 2010 (completa), 2012 e 2013 (só a final, RSSSF) e 2014 (só a final, pelo site da FFAS; "
        "sem data). Não houve em 2011 nem depois de 2014. Clubes = os da asa-1.",
    ],
    "tga-copa": [
        "A série de copas de clubes de Tonga (Tongatapu) pela lista de copas da RSSSF: Tonga Chronicle Cup (anos 1980), "
        "Coca-Cola Trophy (1994), Knock-Out Competition (2002), TFA Cup (2003, 2009) e Challenge Cup (2011, 2020, 2024/25); "
        "1989 e 1999 pelas páginas do ano (a lista diz \"not known\"); 2009 sem campeão (D-31).",
        "Quase só campeões e finais; 2020 com a 1ª e a 11ª rodadas dos grupos e o mata-mata. Clubes da tga-1 e 11 que só "
        "jogam a copa. A Friendly Islands Biscuit Cup (1971-72) fica para a fase 4.",
    ],
    "tuv-1": [
        "Uma edição por título da lista da RSSSF: 1980-1990 e 2001-2023 e 2026 (35); fora 1991-97 (não houve), 1998-2000 e "
        "2024-25 (campeão desconhecido; a liga de 2024 da Wikipédia foi jogada na Nova Zelândia).",
        "Jogos completos em 2011-2014, 2020 e 2023; parciais em 2005, 2006, 2019, 2021, 2022 e 2026 (2026: tabela só com o "
        "saldo); só o campeão nos outros anos. 2017 (Manu Laeva) e 2018 (a seleção de Tuvalu) pela RSSSF, com a dúvida.",
        "Clubes pela ilha; os segundos times da 1ª divisão (Nauti A2, Tofaga A2, Lakena United A2) à parte; Destroyer = "
        "Niutao; Nui = Vaoloa; 2005-2006 com os nomes dos atóis.",
    ],
    "kir-1": [
        "O Te Runga (campeonato nacional, desde 1984): torneio entre seleções das ilhas e dos conselhos de Tarawa, grupos e "
        "mata-mata; uma edição por título da lista da RSSSF (17); fora 2014 (campeão desconhecido; a Wikipédia dá o Christmas).",
        "Jogos completos em 2004, 2006, 2013, 2017, 2023 e 2025; parciais em 2010 e 2019 (grupos sem placar); só o campeão "
        "(ou a final de 1984) nos outros anos. 2025 jogado por clubes: campeão o DJ Joren Trading (a RSSSF conta como TUC).",
        "Os vices da Wikipédia de 1987-2009 (sem fonte) só na observação. A KIFF Pro League (2026) fica de fora até ter campeão.",
    ],
    "nzl-2": [
        "As 4 partes (1970-2026): as ligas regionais e das federações como grupos de uma edição por ano; campeão só onde "
        "houve playoff nacional com os jogos na fonte (1970-1975, 2000-2002); os outros anos sem campeão (D-31).",
        "Sem os jogos: Central League 1978-1979, Southern League 1970-1979 (salvo o playoff de 1974), a zona Sul de 1984, "
        "Canterbury e Nelson 2023-2025 (só a tabela); fora Canterbury e Nelson de 2022 e 2026 (só o campeão, na "
        "observação); o playoff de acesso de 1983-1985 e 1991 (sem os jogos na fonte).",
        "2000: campeão o Caversham, vencedor da série entre os campeões de zona, que depois perdeu o jogo de acesso para "
        "o Metro (último da liga nacional): confirmado pelo Guilherme em 23/12.",
        "Achados para decidir (não mexidos): a nzl-copa junta FC Nelson e Nelson Suburbs; \"Woolston Working Mens Club\" "
        "(nzl-2) x \"Woolston\" (nzl-1, nzl-copa); Queenstown x Queenstown Rovers, Red Sox x Red Sox Riverside x Red Sox "
        "Manawatu, Tauranga City United x Tauranga City, separados como na nzl-copa.",
    ],
    "fij-2": [
        "26 edições (1985, 1986, 1998, 1999, 2003-2010, 2013-2026): zonas como grupos e a final nacional; a repescagem com o último da 1ª só na observação; fora os 9 anos só com a repescagem.",
        "Cinco jogos viraram \"awd\" com o placar da tabela publicada (2019, 2020, 2025), sem o motivo na fonte: confirmar.",
        "2026: 5 linhas da tabela não fecham com os jogos da plataforma da federação (ficam os placares dos jogos); 2018 só com o campeão (Nasinu, \"Promoted\"); 2021 com campeão sem final.",
        "Os artilheiros das zonas da plataforma (2019-2026) não entraram.",
    ],
    "ncl-2": [
        "Promotion d'Honneur, 2002-2026 (sem 2011, 2012, 2021, 2024, 2025), em duas partes: sem campeão em todas as edições (D-31); 2013 e 2015 só com os promovidos, 2019 e 2023 só com a barragem.",
        "Identidades sem fonte: AS Wet x AS Wetr, ESN, FC/SC Thuahaïck e ES/CS Nengone (o OC Hmeleck de Lifou e o de Nouméa estão separados; conferido em 23/12: a ncl-copa está certa).",
        "Tabelas só com o topo em 2003/04-2007/08; a tabela da PH Sud de 2026 é de 01/12/2026.",
    ],
    "tah-2": [
        "2ª divisão de Tahiti, 1965-2025/26 (31 edições), com os playoffs mistos e as barragens como fase final; o campeão é o 1º mesmo sendo time B sem acesso.",
        "2003/04, 2004/05 e 2011/12 sem campeão (D-31); em 2021/22 e 2022/23 a RSSSF anula um jogo que a FTF conta (vale a FTF).",
        "A fase 2 de 2013/14 só tem a tabela parcial, e a Super Ligue Vini de 2012/13 parou antes do fim; faltam os autores dos gols da FTF.",
    ],
    "van-2": [
        "A 1ª liga de Port Vila (Premia Divisen; Super League desde 2024/25) como 2º nível, 2009/10-2025/26 (17 edições); o Top-4 de 2016-2019/20 como fase à parte; as edições de 1975-2009 ficam para a fase 4.",
        "2009/10 com 27 dos 55 jogos e 2011/12 só com a tabela (limite da RSSSF).",
        "Siaraga Port Vila separado do Siaraga de Luganville (van-1): confirmar; sem segunda fonte do campeão (o ogol 1748 não foi baixado; a Wikipédia tem títulos trocados).",
    ],
    "sam-2": [
        "2º nível de Upolu, 13 edições (1984-2023); jogos completos em 2004, 2010/11 e 2018; 2023 sem campeão (dois grupos sem final, D-31).",
        "Campeão de 2020 só pelo Samoa Observer (a RSSSF não tem o 2º nível de 2020); 2021 pela tabela revisada.",
        "Tabela de 2016 com saldo absurdo do Vaitele-Uta B (17-5) e uma derrota a mais (provável W.O. duplo); a de 2014/15 tem 12 clubes com 10 jogos cada.",
    ],
    "asa-2": [
        "Division 2 da FFAS Senior League, 2012-2015 (4 edições); o playoff de 2013 como fase; o de 2012 sem placar, só na observação (FC SKBC e Taputimu Youth estão na Divisão 1 de 2013).",
        "2014 sem as rodadas 7 a 9 e a tabela final só com os 3 primeiros; 2015 só com as rodadas 1 a 4 e um jogo de 07/11, e a classificação só com os pontos dos 2 primeiros (o Pago Youth com 12 não fecha com os jogos conhecidos).",
    ],
    "tga-2": [
        "2º nível de Tongatapu nos anos com acesso documentado: 2009, 2010/11, 2013/14 (sem campeão, D-31, só as tabelas parciais de 26/10), 2019, 2021 e 2023 (só a final, pela federação).",
        "Identidades a confirmar: \"Warlords\" (2013/14) = Ngele'ia; \"Houmakelikao Steelers\" e \"Houmakelikao Zion\" (2019) separados do Houmakelikao; os \"B\" de 2010/11 (Kolofo'ou, Manuka, Longoteme, Ha'amoko), postos porque o 1º time jogava a Premier.",
        "A tabela de 2019 só traz o saldo e não fecha.",
    ],
    "tuv-copa": [
        "A Independence Cup (só a Divisão A) pela lista de copas da RSSSF: 28 edições. Quase só finais: 1988-2011 e 2015 só com a final da lista, sem data e com mando desconhecido (salvo 2002); 2016, 2017, 2019 e 2024 só com o campeão.",
        "2018 só com a 1ª rodada do lado 'A' de Funafuti (campeão Manu Laeva pela lista); grupos de 2022 e 3º lugar de 2012 sem placar; finais de 2020 e 2023 só com o vencedor ('bt').",
        "Ilha = clube em todos os anos (a lista separa 'Vaitupu', 'Nanumea' e 'Nukulaelae'); o 'Vaitupu' de 2015 contado como Tofaga, com dúvida (NBT Cup de 2015 do 'All White (Vaitupu)').",
        "Sem artilheiros de 2020: a linha 'Topscorers' (5 gols) é fonte única e não bate com os autores dos jogos (Kelesoma 6), D-75.",
    ],
}

# rótulo de cada dicionário de explicacoes.py
DICIONARIOS = {
    "CONSERTA_TEXTO": "Erros de digitação da página da RSSSF corrigidos antes da leitura",
    "CORRIGE": "Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados)",
    "EXTRAS": "Jogos acrescentados à mão (a página traz em texto corrido)",
    "TERCEIROS": "3º lugar de disputa sem placar na página",
    "TABELAS_FORA": "Tabelas da página que não são da edição",
    "EXPLICACOES": "Divergências entre fontes já explicadas",
    "VICES": "Vice dado pela página sem jogos nem tabela",
    "ORDEM_FINAL": "Ordem final de uma fase sem a tabela final",
    "SITUACOES": "Situação do clube que a tabela não diz",
    "OGOL": "Conferência dos jogos com o ogol",
    "OUTRAS_FONTES": "Conferência com outras fontes",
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
    if isinstance(v, tuple) and len(v) == 2 and isinstance(v[0], (str, list)):   # VICES, ORDEM_FINAL, SITUACOES (asa-1)
        return f"{', '.join(v[0]) if isinstance(v[0], list) else v[0]}: {v[1]}"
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
        return [x for x in csv.DictReader(f) if x["competicao"] == slug and x["quem_corrige"] == "coleta-oceania"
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
           f"Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/{slug}/pacote/`, do "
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
    fonte_ed = "edicoes" if docstring(slug, "edicoes") else "importar"   # sem edicoes.py, as regras estão no importar.py
    out += ["## 2. Edições, fontes e regras", "", f"**Como as edições foram definidas** (docstring de `{fonte_ed}.py`):", "",
            "```", docstring(slug, fonte_ed), "```", ""]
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
    out += ["", "Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em "
            "lote tem.", ""]

    # ---- 5. formato
    out += ["## 5. Formato do campeonato ao longo do tempo", "", "**Número de clubes:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: " + (f"{v} clubes" if v else "sem a informação (só o campeão ou só a final)")
            for v, a, b in faixas(ed, lambda e: e["num_clubes"])]
    out += ["", "**Pontos por vitória:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: " + (f"{v}" if v else "não se aplica (mata-mata ou sem tabela)")
            for v, a, b in faixas(ed, lambda e: e["pontos_vitoria"])]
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
    pasta_cl = slug
    if not (RAIZ / "coleta" / slug / f"clubes_{PAIS[slug]}.py").exists() and (RAIZ / "coleta" / f"{slug[:3]}-1" / f"clubes_{PAIS[slug]}.py").exists():
        pasta_cl = f"{slug[:3]}-1"   # a copa usa as regras da 1ª divisão (cok-copa, sam-copa, asa-copa, tga-copa, tuv-copa)
    clu = docstring(pasta_cl, f"clubes_{PAIS[slug]}")
    regra = (f"Regras em `coleta/{pasta_cl}/clubes_{PAIS[slug]}.py` (docstring abaixo" if clu else
             f"Regras no próprio `coleta/{slug}/importar.py` (sem arquivo de clubes à parte")
    out += ["### Identidade dos clubes", "", regra + "; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).", "",
            "```", clu or "(sem docstring)", "```", ""]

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
    out += ["", f"- Fontes baixadas: `data/coleta/{slug}/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); "
            "cache da ESPN em `data/cache/espn-oceania/`" + (f", do ogol em `data/cache/ogol-{slug}/`" if (RAIZ / "data" / "cache" / f"ogol-{slug}").exists() else "") + ".",
            f"- Pacote: `data/coleta/{slug}/pacote/`; relatório: `docs/coleta/{slug}.md`.",
            "- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):", "", "```"]
    out += [f"python coleta/{slug}/{a}" for a in baixar]
    out += [f"python coleta/{slug}/importar.py", f"python coleta/{slug}/conferir.py [-v temporada]   # divergências",
            f"python coleta/comum-oceania/testar_carga.py {slug} <scratchpad>", "python coleta/comum-oceania/documentar.py",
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
    idx = ["# Coleta Oceania — documentação", "",
           "Gerado por `python coleta/comum-oceania/documentar.py`. Uma ficha por competição, com tudo o que o pacote "
           "tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, "
           "o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o "
           "que não deu para coletar e as pendências.", "",
           "Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-oceania/COMECE-AQUI.md`. "
           "Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-oceania.md`. Achados da revisão: "
           "`docs/revisao/achados.csv` (`quem_corrige` = `coleta-oceania`).", "",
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
            "- Ordem do plano único (`docs/coleta/plano-de-coleta.md`): fase 1, a 1ª divisão de todas as federações da OFC "
            "pelo ranking da FIFA (lista em `COMECE-AQUI.md`, seção 3); só depois a fase 2 (copas nacionais), a 3 (2ªs "
            "divisões) e a 4 (o resto). Kiribati e Tuvalu só no fim da fase 1, se houver fonte.",
            "- Escopo de cada competição aprovado pelo Guilherme antes de começar (pesquisa a fundo).", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
