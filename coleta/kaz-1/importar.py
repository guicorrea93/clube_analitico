"""Monta o pacote do campeonato cazaque (kaz-1), 1992 a 2026, e o relatório docs/coleta/kaz-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/kaz-1/edicoes.py. Pelo calendário do ogol (data, hora e
rodada) desde que ele tem os jogos (2007), conferido com a matriz de resultados da Wikipédia (en); antes, a matriz, com a
rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf). As trocas pela matriz só ficam quando melhoram a
conferência da temporada inteira (trava do isr-1). 1992 e 1993: dois grupos e depois o grupo do título e o de
rebaixamento (a base é a matriz). Os jogos de ouro pelo título (1997, 2000 e 2008), na fase "Desempate".
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada), casadas pelo nome e pelos
números. Campeões: RSSSF (kazchamp.html). Sem a ESPN e sem o football-data (não têm a liga cazaque).

Parecer da revisão de 26/12/2026 (KAZ1-001 a 024; D-233, D-239, D-243, D-245 a D-247): a Wikipédia ru (tabela, matriz,
"Изменения", artilheiros) é a 3ª fonte e o transfermarkt dá as datas que faltam (baixar.py ru tm); só a zona de queda é
rebaixamento (ZONA, rebaixados.situacao_queda); nos empates em pontos vale a ordem da RSSSF e da ru quando concordam
(ordem.ordem_oficial); o W.O. pela nota da matriz (fora_de_campo); a data do ogol que o transfermarkt e a RSSSF dão em outro
dia sai (datas.data_por_fontes); o "2 fontes contra 1" troca o mando antes do placar (datas.corrigir_par); os nomes de
época pelo leitor comum (epocas.py); os artilheiros pela ru e pela en (D-75).

O importador veio do da arm-1 (que veio do da srb-1; as funções que só a Sérvia usava ficaram, vazias).

Pontos: 2-1-0 até 1994; 3-1-0 desde 1995 (a Wikipédia e a RSSSF).

Uso: python coleta/kaz-1/importar.py
"""
from __future__ import annotations

import csv
import html
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_kaz as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import datas as datas_comum  # noqa: E402
import epocas as epocas_comum  # noqa: E402
import fora_de_campo  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import ordem as ordem_comum  # noqa: E402
import rebaixados as rebaixados_comum  # noqa: E402
import transfermarkt  # noqa: E402
import wiki_gre  # noqa: E402
import wiki_ru  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     janela, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "kaz-1.md"
SLUG = "kaz-1"
LOCAL = fuso.fuso(SLUG)   # fuso dos jogos (coleta/comum-europa/fuso.py; PE-T1)
MEIA_NOITE_EUROPA = (ZoneInfo("Europe/Paris"), ZoneInfo("Europe/Lisbon"), LOCAL,   # (hora_ogol)
                     ZoneInfo(fuso.FUSO_FONTE["ogol"]))
MEIA_NOITE_OGOL: dict[str, list[str]] = defaultdict(list)   # jogos com a hora que o ogol põe quando não a tem
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2027"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem caiu)
FINAL_GRUPOS: set = set()
# os grupos finais começam com a metade dos pontos da 1ª fase, arredondada para cima: 2011 e 2013 a 2016 (em 2002 e 2010,
# os pontos inteiros)
METADE: set = {"2011", "2013", "2014", "2015", "2016"}
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
# (2012: os dois placares da matriz da Wikipédia que, juntos, fecham as tabelas da Wikipédia e da RSSSF do Kairat, do
# Akzhayik, do Irtysh e do Okzhetpes; cada um sozinho não fecha, e a troca par a par não os acha)
_JUNTOS = ("o ogol dá {o}; a matriz da Wikipédia dá {w}, e com ele (e com o {x}) as tabelas da Wikipédia e da RSSSF "
           "(kaz2012.html) fecham")
CORRIGE_OGOL: dict[str, tuple] = {
    # (2019: o ogol põe em 17/08 dois jogos da 22ª rodada, de 11/08, e o Irtysh e o Tobol, o Taraz e o Kairat ficavam com dois
    # jogos no mesmo dia; a RSSSF dá cada jogo na sua rodada e na sua data)
    "7021120": ("2019-08-11", 0, 2, "o ogol dá 17/08/2019 (e a 23ª rodada) ao Irtysh 0-2 Tobol; a RSSSF (kaz2019.html) dá a 22ª "
                                    "rodada, 11/08; o Irtysh 0-0 Tobol é o de 17/08"),
    "6469841": ("2019-08-11", 0, 1, "o ogol dá 17/08/2019 ao Taraz 0-1 Kairat da 22ª rodada; a RSSSF (kaz2019.html) dá 11/08; o "
                                    "Taraz 0-2 Kairat é o de 17/08 (23ª rodada)"),
    "2236850": ("2012-09-23", 2, 1, _JUNTOS.format(o="Kairat 1-0 Akzhayik", w="2-1", x="Irtysh 3-0 Okzhetpes de 01/07")),
    "2236789": ("2012-07-01", 3, 0, _JUNTOS.format(o="Irtysh 2-0 Okzhetpes", w="3-0", x="Kairat 2-1 Akzhayik de 23/09")),
    # (KAZ1-009, 26/12/2026: a 3ª fonte jogo a jogo que faltava)
    "2237119": ("2011-09-10", 1, 1, "o ogol e a matriz da Wikipédia (en) dão 1-0; a matriz do grupo do título da Wikipédia ru "
                                    "(Чемпионат Казахстана по футболу 2011: \"Актобе ... АСТ 1:1\") dá 1-1, e as tabelas da "
                                    "Wikipédia en, da RSSSF (kaz2011.html) e da ru contam o empate (Aktobe 15-9-8 53-31, Astana "
                                    "16-7-9 50-37)"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados: id -> (mandante, visitante, gols, gols, motivo)
# (2026: o ogol repete no jogo da 25ª rodada, 05/09, o Kairat 2-0 Caspiy da 6ª, e troca as rodadas dos dois)
CORRIGE_MANDO: dict[str, tuple] = {
    "12079842": ("Caspiy", "Kairat", 0, 3, "o ogol repete em 05/09/2026 (25ª rodada) o Kairat 2-0 Caspiy da 6ª rodada; a RSSSF "
                                           "(kaz2026.html, 25ª rodada: \"Kaspi 0-3 Qairat\", com os autores dos gols) e a "
                                           "tabela da Wikipédia dão Caspiy 0-3 Kairat"),
}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {
    "7021120": (22, "o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2019.html) dá a 22ª rodada, 11/08"),
    "6469838": (23, "o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2019.html) dá a 23ª rodada, 17/08"),
    "12079993": (6, "o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2026.html) dá a 6ª rodada, 18/04"),
    "12079842": (25, "o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2026.html) dá a 25ª rodada, 05/09"),
}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte, pênaltis,
# autores dos gols ([(jogador, minuto, acréscimo, tipo)] de cada lado))]
EXTRAS_OGOL: dict[str, list[tuple]] = {
    # 2008: Aktobe e Tobol empataram em pontos e em vitórias no 1º lugar (67) e decidiram o título num jogo de ouro
    # (decisão do Guilherme, 23/12/2026: entra na edição, na fase "Desempate"); o ogol vai até 05/11 e não tem o jogo
    "2008": [("2008-11-20", "Aktobe", "Tobol", 1, 1, "Desempate",
              "jogo de ouro pelo título, no Estádio Central de Almaty (16.000 pessoas); 1-1 na prorrogação e 4-2 nos "
              "pênaltis para o Aktobe (Wikipédia, \"Play-off match\"; RSSSF, kaz08.html: \"Golden Match\")",
              "Wikipédia (ficha)", (4, 2), ([("Smakov", 69, None, "penalti")], [("Golban", 49, None, "normal")]))],
}
# jogos de ouro pelo título nos anos antes do ogol (decisão do Guilherme, 23/12/2026: entram na edição, como fase
# "Desempate", como no rus-1): temporada -> [(data, mandante, visitante, gols, gols, observação, fonte, autores)]
DESEMPATE_MATRIZ: dict[str, list[tuple]] = {
    "1997": [("1997-10-13", "Irtysh Pavlodar", "Taraz", 1, 0,
              "jogo de ouro pelo título (Taraz e Irtysh empatados com 56 pontos), no Estádio Central de Almaty (7.500 "
              "pessoas) (Wikipédia, \"Golden match\"; RSSSF, kaz97.html: \"GOLDEN MATCH (in Almaty)\")",
              "Wikipédia (ficha) + RSSSF", ([("Viktor Antonov", 54, None, "normal")], []))],
    "2000": [("2000-10-29", "Zhenis", "Kyzylzhar", 2, 0,
              "jogo de ouro pelo título (Zhenis e Access GoldenGrain empatados com 74 pontos), no Estádio Central de "
              "Almaty (10.000 pessoas) (Wikipédia, \"Golden match\"; RSSSF, kaz00.html: \"GOLDEN MATCH (Championship "
              "Playoff)\")", "Wikipédia (ficha) + RSSSF",
              ([("Sepashvili", 9, None, "normal"), ("Korniyenko", 86, None, "penalti")], []))],
}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
# nome da lista de campeões da RSSSF -> chave (quando o cadastro não o reconhece sozinho)
CAMPEAO_RSSSF: dict[str, str] = {"FK Astana (1964)": "Zhenis", "FK Astana (2009)": "Astana"}
# clube que desistiu no meio da temporada, com os jogos restantes dados por 3-0 aos adversários ("DA" no ogol, sem placar):
# temporada -> (clube, motivo e fonte)
WO_DA: dict[str, tuple[str, str]] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("2015", "Atyrau", "Zhetysu", "2015-06-24"): (
        3, 0, "W.O. dado ao Atyrau; em campo, 1-2, o placar do ogol (RSSSF, kaz2015.html: \"Atirau awd Jetisu [awarded 3-0, "
              "originally 1-2]\"; a matriz e a tabela da Wikipédia contam o 3-0)"),
    # (KAZ1-016, 26/12/2026: a RSSSF e a Wikipédia ru contam os gols do 3-0; a Wikipédia en, os de campo: 2 contra 1)
    ("2014", "Aktobe", "Kairat", "2014-11-01"): (
        3, 0, "W.O. dado ao Aktobe; em campo, 1-0, o placar do ogol e da matriz da Wikipédia (RSSSF, kaz2014.html, grupo do "
              "título: \"Aqtöbe awd Qayrat [awarded 3-0, originally 1-0]\"); as tabelas da RSSSF e da Wikipédia ru contam os "
              "gols do 3-0 (Aktobe 54-31, Kairat 58-33), a da Wikipédia en os de campo"),
    ("2026", "Altai", "Kyzylzhar", "2026-08-08"): (
        3, 0, "W.O. dado ao Altai; em campo, 2-2, o placar da matriz da Wikipédia (\"DA\" no ogol, sem placar) (RSSSF, "
              "kaz2026.html: \"Altai 3-0 Qyzyljar [Technical result. Original score (2-2) canceled\"; as tabelas da "
              "Wikipédia e da RSSSF contam o 3-0)"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    # (o Okzhetpes de 1992, o Kokshetau, jogou 1993 e desistiu depois da 8ª rodada: KAZ1-020, ANULADOS_CLUBE["1993"])
    ("1992", "Kyzylzhar"): ("19º, fora da zona; saiu por falta de dinheiro (Wikipédia ru 1993, \"Изменения\": \"«Металлист» "
                            "(Петропавловск) — 19-е место (недостаток финансирования)\"; a RSSSF, kaz92.html, só marca "
                            "\"Relegated\" o 22º, o 23º e o 24º)"),
    ("1993", "Okzhetpes"): "desistiu no meio da temporada (D-18: desistência não é queda)",
    # D-243 (Guilherme, 26/12/2026): o 4º, o 9º e o 11º de 1996 saíram da liga, não caíram
    ("1996", "Caspiy"): ("4º; saiu da liga depois da temporada (desistência ou rebaixamento administrativo: RSSSF, kaz96.html, "
                         "\"Kaynar Taldy-Kurgan, Munayshi Aktau, Tobol Kustanay, and SKIF Ordabasy Chimkent either withdrew or "
                         "were relegated\"; Wikipédia ru 1997: \"«Мунайшы» (Актау) — 4-е место\"; D-243)"),
    ("1996", "Zhetysu"): ("9º; saiu da liga depois da temporada (desistência ou rebaixamento administrativo: RSSSF, kaz96.html, "
                          "\"Kaynar Taldy-Kurgan, Munayshi Aktau, Tobol Kustanay, and SKIF Ordabasy Chimkent either withdrew "
                          "or were relegated\"; Wikipédia ru 1997: \"«Кайнар» (Талдыкорган) — 9-е место\"; D-243)"),
    ("1996", "Tobol"): ("11º; saiu da liga depois da temporada (desistência ou rebaixamento administrativo: RSSSF, kaz96.html, "
                        "\"Kaynar Taldy-Kurgan, Munayshi Aktau, Tobol Kustanay, and SKIF Ordabasy Chimkent either withdrew or "
                        "were relegated\"; Wikipédia ru 1997: \"«Тобол» (Костанай) — 11-е место\"; D-243)"),
    ("1996", "Okzhetpes"): ("desistiu depois da 19ª rodada, com os jogos restantes dados por 0-3 (Wikipédia ru 1996: "
                            "\"«Кокше» (Кокшетау) — снялась после 19-го тура\"; Wikipédia en: \"As Kokshe withdrew after 18 "
                            "games, the remaining 16 games were turned into a 0–3 win for the opponents\"; D-239)"),
    ("2003", "Okzhetpes"): ("desistiu em 14/10/2003 por falta de dinheiro, com os jogos restantes dados por 0-3 (RSSSF, "
                            "kaz03.html: \"On October 14, they withdrew due to lack of finances and all remaining matches are "
                            "awarded 0-3 against them\"); jogou 2004: a federação admitiu os 17 clubes de 2003 (Wikipédia ru "
                            "2004: \"были допущены все 17 команд Суперлиги-2003\")"),
    ("2020", "Irtysh Pavlodar"): ("desistiu no meio da temporada (D-18: desistência não é queda; a RSSSF, kaz2020.html, o "
                                  "marca \"Relegated\"; Wikipédia ru 2021: \"«Иртыш» (Павлодар) — снялся с чемпионата\")"),
    ("2022", "Taraz"): ("12º, fora da zona; desistiu de 2023 por motivo financeiro (Wikipédia ru 2023, \"Изменения\": "
                        "\"«Тараз» (Тараз) — отказ от участия по финансовым причинам\"; a RSSSF, kaz2022.html, só marca "
                        "\"Relegated\" o Turan e o Akzhayik; a Wikipédia en marca \"R\" sem nota)"),
    ("1993", "Dostyk (Almaty)"): "desistiu antes de 1994 (RSSSF, kaz94.html: \"Dostyk Alma-Ata withdrew.\")",
    ("1995", "Gornyak"): "desistiu depois da temporada (RSSSF, kaz95.html: \"Apparently Gornyak Khromtau withdrew after this season\")",
    ("1997", "Aktobe"): ("desistiu depois da 22ª rodada (RSSSF, kaz97.html: \"Ulytau Jezkazgan and Aktobemunay Aktyubinsk "
                         "withdrew after Round 14 and Round 22 respectively, and therefore are both relegated\")"),
    ("1997", "Ulytau"): ("desistiu depois da 14ª rodada (RSSSF, kaz97.html: \"Ulytau Jezkazgan and Aktobemunay Aktyubinsk "
                         "withdrew after Round 14 and Round 22 respectively, and therefore are both relegated\")"),
    ("1998", "Nasha Kampaniya"): "dissolvido no fim da temporada (RSSSF, kaz98.html: \"Nasha Kompaniya Akmola disbanded at end of season\")",
    ("1999", "Ekibastuzets"): ("jogou 2000 (o Batyr desistiu depois de 15 jogos e os resultados dele foram anulados: RSSSF, "
                               "kaz00.html, \"Batyr Ekibastuz 15 ... Withdrew and relegated\"; a Wikipédia o deixa fora da "
                               "tabela de 2000)"),
    ("2000", "CSKA Almaty"): ("fundiu-se com o SOPFK Kairat no Kairat Almaty (RSSSF, kaz01.html: \"SOPFK Kairat and CSKA Kairat "
                              "merged into Kairat Almaty\")"),
    ("2000", "Zhiger (Shymkent)"): ("fundiu-se com o Tomiris no meio da temporada, no Dostyk, o Ordabasy de hoje (RSSSF, "
                                    "kaz00.html: \"Zhiger Shymkent ... Ceased to be after 1st leg\"; Wikipédia, artigo FC "
                                    "Ordabasy: \"FC Dostyk was formed as the merger of FC Zhiger and FC Tomiris at the middle "
                                    "of 2000 season\")"),
    ("2004", "Kaisar"): ("expulso depois da 30ª rodada, com os jogos restantes dados por 0-3 (RSSSF, kaz04.html: \"Qaysar were "
                         "expelled from the championship after Round 30\")"),
    ("2004", "Akzhayik"): ("expulso depois da 36ª rodada (RSSSF, kaz04.html: \"Aq Jayiq Oral were expelled after Round 36 for "
                           "repeated violations of the regulations\")"),
    ("2007", "Ekibastuzets"): ("expulso por manipulação de resultados (Wikipédia, 2007: \"Ekibastuzets were expelled from the "
                               "Premier League for Match fixing, and as a result Okzheptes spared relegation\")"),
    ("2008", "Megasport"): ("fundiu-se com o FK Almaty e se mudou para Astana: o Lokomotiv Astana, o FC Astana de hoje (RSSSF, "
                            "kaz08.html: \"MegaSport Almati and FK Almati merged after the season and relocated to Astana, "
                            "entering the Premier League 2009 as Lokomotiv Astana\")"),
    ("2008", "Alma-Ata"): ("fundiu-se com o MegaSport e se mudou para Astana: o Lokomotiv Astana, o FC Astana de hoje (RSSSF, "
                           "kaz08.html: \"MegaSport Almati and FK Almati merged after the season and relocated to Astana\")"),
    ("2008", "Kairat"): ("excluído de 2009 por problemas financeiros (RSSSF, kaz08.html: \"Qayrat Almati and FK Astana excluded for "
                         "the 2009 season for financial reasons and relegated to the second level\")"),
    ("2008", "Zhenis"): ("excluído de 2009 por problemas financeiros (RSSSF, kaz08.html: \"Qayrat Almati and FK Astana excluded for "
                         "the 2009 season for financial reasons and relegated to the second level\")"),
    ("1997", "Kairat"): ("o CSKA Kairat ficou com o lugar dele em 1998 (Wikipédia, 1998: \"Prior to the start of the season, "
                         "Kairat were replaced by CSKA Kairat\"; RSSSF, kaz98.html: \"Kayrat CSKA Almaty\" na tabela)"),
    ("2012", "Kaisar"): "não se inscreveu para 2013 (RSSSF, kaz2012.html: \"Qaysar Qizilorda do not enter 2013\")",
    ("2023", "Maktaaral"): ("ficou sem a licença para 2024 e foi para a 3ª divisão (RSSSF, kaz2024.html: \"Maqtaaral "
                            "(Atakent) failed to obtain the license for 2024 and were relegated. Premier League runs with 13 "
                            "club\")"),
}
# a nota da tabela da Wikipédia en que não vale para o clube, trocada pela explicação: (temporada, chave) -> texto
NOTA_TB_TROCA: dict[tuple, str] = {
    ("1999", "Akmola (Stepnogorsk)"): (
        "a nota da tabela da Wikipédia en (\"Zhetysu and Akmola were initially relegated, but were later re-accepted to the league\") vale para o "
        "Akmola de Kokshetau, que subiu da 1ª liga (o Okzhetpes); este, o de Stepnogorsk, caiu: RSSSF, kaz99.html, "
        "\"Relegated\"; Wikipédia ru 2000: \"Высшую лигу покинули: «Акмола» (Степногорск) — 16-е место\" (D-239)"),
}
# a zona de queda de cada temporada (D-18; parecer de 26/12/2026, item 1): só ela é rebaixamento (rebaixados.situacao_queda).
# As posições da classificação final, pela linha tracejada e pela marca "Relegated" da RSSSF e pela seção "Изменения" da
# Wikipédia ru da temporada seguinte (quem saiu só com o lugar); None = sem rebaixamento (a liga cresceu)
ZONA: dict[str, set | None] = {
    "1992": {22, 23, 24}, "1993": set(range(18, 26)), "1994": {15, 16}, "1995": {15, 16}, "1996": {16, 17, 18},
    # (1997: o Aktobe e o Ulytau desistiram e ficaram com as vagas de queda: RSSSF, "and therefore are both relegated")
    "1997": {12, 14}, "1998": {13, 14}, "1999": {15, 16}, "2000": None, "2001": set(range(13, 18)), "2002": None,
    "2003": {16, 17},
    # (2004: o 18º, o FK Almaty, ganhou o play-off com a 1ª liga; o 16º e o 17º foram expulsos: NAO_REBAIXADOS)
    "2004": {15, 16, 17, 19}, "2005": {15, 16}, "2006": {15, 16}, "2007": {15, 16}, "2008": {13, 14, 15, 16},
    # (2009: o Vostok, 10º, caiu no lugar do Okzhetpes, 11º: RSSSF, kaz09.html; KAZ1-023)
    "2009": {10, 11, 12, 13, 14}, "2010": {11, 12}, "2011": {12}, "2012": {13, 14}, "2013": {11, 12}, "2014": {12},
    "2015": {12}, "2016": {12}, "2017": {11, 12}, "2018": {11, 12}, "2019": {11, 12}, "2020": {11, 12},
    "2021": {13, 14}, "2022": {13, 14}, "2023": {12, 13, 14}, "2024": {13}, "2025": {14}, "2026": {15, 16},
}
# na zona e na temporada seguinte (D-18 d: "rebaixado em campo, readmitido"): o motivo, com a fonte
READMITIDOS: dict[tuple, str] = {
    ("1995", "Shakhter-Bulat"): ("manteve a vaga por decisão da federação (Wikipédia ru 1996: \"По решению федерации футбола "
                                 "место в Высшей лиге сохранили: «Булат» (Темиртау) — 15-е место\")"),
    ("1995", "Caspiy"): ("manteve a vaga por decisão da federação (Wikipédia ru 1996: \"По решению федерации футбола место в "
                         "Высшей лиге сохранили: ... «Мунайшы» (Актау) — 16-е место\")"),
    ("1996", "Shakhter-Bulat"): ("ficou na liga (RSSSF, kaz96.html: \"It would seem that Bulat Temirtau were not relegated "
                                 "after all\")"),
    ("1999", "Zhetysu"): ("manteve a vaga por decisão da federação (Wikipédia ru 2000: \"Решением федерации футбола место в "
                          "Высшей лиге сохранили: «Жетысу» (Талдыкорган) — 15-е место\")"),
    ("2003", "Akzhayik"): ("a federação admitiu em 2004 os 17 clubes de 2003 (Wikipédia ru 2004: \"Решением ФСК для участия в "
                           "Суперлиге-2004 были допущены все 17 команд Суперлиги-2003\")"),
    ("2006", "Kaisar"): ("a federação admitiu em 2007 15 dos 16 clubes de 2006 (Wikipédia ru 2007: \"Решением ФФК для участия "
                         "в Суперлиге-2007 были допущены 15 команд Суперлиги-2006\")"),
    ("2007", "Okzhetpes"): ("ficou com a vaga do Ekibastuzets, expulso (Wikipédia en 2007: \"Ekibastuzets were expelled from "
                            "the Premier League for Match fixing, and as a result Okzheptes spared relegation\")"),
    ("2008", "Kyzylzhar"): ("ficou na liga pelas saídas do Kairat e do FK Astana e pela fusão do MegaSport com o FK Almaty "
                            "(RSSSF, kaz08.html: \"Yesil-Bogatyr, Atirau and Vostok remained in the league because of the "
                            "developments explained in [*1] and [*2]\")"),
    ("2008", "Atyrau"): ("ficou na liga pelas saídas do Kairat e do FK Astana e pela fusão do MegaSport com o FK Almaty (RSSSF, "
                         "kaz08.html: \"Yesil-Bogatyr, Atirau and Vostok remained in the league because of the developments "
                         "explained in [*1] and [*2]\")"),
    ("2008", "Vostok"): ("ficou na liga pelas saídas do Kairat e do FK Astana e pela fusão do MegaSport com o FK Almaty (RSSSF, "
                         "kaz08.html: \"Yesil-Bogatyr, Atirau and Vostok remained in the league because of the developments "
                         "explained in [*1] and [*2]\")"),
    ("2009", "Okzhetpes"): ("o Vostok caiu no lugar dele (RSSSF, kaz09.html: \"Vostok were relegated instead of Oqjetpes\"; a "
                            "Wikipédia ru 2010 diz que o Vostok foi excluído e o Okzhetpes ficou com a vaga)"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# temporadas em que "rebaixado" é a marca da Wikipédia
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {
    # (KAZ1-010, 26/12/2026: as três tabelas de acordo; a matriz da 2ª fase não fecha nesses dois clubes)
    "2002": ({"Kyzylzhar", "Okzhetpes"}, "as tabelas do grupo de rebaixamento da Wikipédia en, da RSSSF (kaz02.html) e da "
                                         "Wikipédia ru de acordo: Kyzylzhar 31-35 e Okzhetpes 25-56"),
}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {
    ("2002", "Aktobe"): (46, "pontos da RSSSF (kaz02.html: \"FK Aqtobe Lento 32 13 7 12 37-40 46\", como os jogos); a tabela "
                             "do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter"),
    ("2002", "Shakhter Karagandy"): (43, "pontos da RSSSF (kaz02.html: \"Shakhtyor Qaraghandy 32 11 10 11 45-39 43\"); a "
                                         "tabela do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter"),
    ("2012", "Akzhayik"): (31, "pontos da RSSSF (kaz2012.html: \"NB: Aqjayiq 3 points deducted\"); a tabela da Wikipédia dá 34, "
                               "sem a punição"),
    ("2013", "Ordabasy"): (26, "pontos da RSSSF (kaz2013.html: 26, a metade de cima dos pontos da 1ª fase, sem punição); a "
                               "Wikipédia dá 23, com os 3 pontos da punição do Irtysh"),
    ("2013", "Irtysh Pavlodar"): (24, "pontos da RSSSF (kaz2013.html: 24, com a punição de 3 pontos de 31/10: \"Yertis 3 points "
                                      "deducted on Oct 31\"); a Wikipédia dá 27, sem ela"),
    # (KAZ1-011 e KAZ1-012, 26/12/2026: 3 fontes contra 1 e 2 contra 1)
    ("2007", "Zhenis"): (41, "41 pontos, sem punição: a RSSSF (kaz07.html), a Wikipédia ru 2007 e o transfermarkt; só a "
                             "Wikipédia en tira 3 (\"adjust_points\")"),
    ("2011", "Vostok"): (14, "14 pontos, com a punição de 3 (Wikipédia ru 2011: \"С «Востока» снято 3 очка по решению "
                             "юридических органов ФФК\"; RSSSF, kaz2011.html: \"Vostok had 3 additional points deducted\"); a "
                             "Wikipédia en dá 17"),
}
# punição que só os pontos oficiais (PONTOS_OFICIAIS) trazem, para a observação da edição ("punições: ...")
PUNICAO_FONTE: dict[tuple, int] = {("2011", "Vostok"): -3}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
# exceções da trava "pontos fora de ordem" do testar_carga (ordem.py; dicionário literal)
EXCECOES_ORDEM = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {
    "2002": {"Aktobe": (5, "5º: a tabela do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter (os números "
                           "de um com o nome do outro); a RSSSF (kaz02.html) dá o Aktobe em 5º com 46 pontos e o Shakhtyor em 6º "
                           "com 43, como os jogos")},
    "2013": {"Irtysh Pavlodar": (6, "6º com 24 pontos: a RSSSF (kaz2013.html) dá a punição de 3 pontos ao Yertis "
                                    "(\"Yertis 3 points deducted on Oct 31\"), atrás do Shakhtyor e do Ordabasi (26); a "
                                    "Wikipédia a dá ao Ordabasy e põe o Irtysh em 4º")},
}
EXPLICACOES: dict[str, list[str]] = {
    "1992": ["grupo B: a tabela da Wikipédia dá ao CSKA Almaty 23 jogos (são 24, como na RSSSF; daí os 155 jogos esperados "
             "pela tabela dela); Ekibastuzets x Shakhter: as duas tabelas dão ao Ekibastuzets 35 gols e ao Shakhter 17 sofridos, "
             "um a mais que as matrizes (a da Wikipédia e a da RSSSF, de acordo nos dois jogos do par)",
             "grupos finais: as matrizes da Wikipédia e da RSSSF só têm os jogos contra o outro grupo, e incompletas (45 dos 48 "
             "do grupo de rebaixamento); a classificação usa as tabelas publicadas (ULTIMA_FASE)"],
    "1996": ["Shakhter Karagandy 4-0 Okzhetpes: o transfermarkt dá 3-0 em 03/11/1996, depois da desistência do Kokshe (um "
             "dos 16 W.O.); as tabelas publicadas da Wikipédia en e da RSSSF contam o 4-0 da matriz (com o 3-0 elas pioram: "
             "KAZ1-007): fica o 4-0, sem a marca de W.O."],
    "1993": ["grupo de rebaixamento: a tabela da Wikipédia dá ao Zhetysu 23 jogos (são 24, como na RSSSF; daí os 155 jogos "
             "esperados pela tabela dela)"],
    "2007": ["Zhenis (o FK Astana de 1964): a Wikipédia en dá a punição de 3 pontos (\"adjust_points\"); a RSSSF "
             "(kaz07.html), a Wikipédia ru e o transfermarkt dão 41, sem ela: ficam os 41 (KAZ1-011)"],
    "2008": ["Vostok, expulso depois da 25ª rodada (os jogos restantes dados por 0-3 contra ele), fica em último na ordem "
             "oficial, abaixo de clubes com menos pontos (Wikipédia: posição \"—\"; RSSSF, kaz08.html: \"-.Vostok Öskemen\")"],
    "2011": ["Aktobe x Astana (10/09/2011, grupo do título): o ogol e a matriz da Wikipédia en dão 1-0; a matriz da Wikipédia "
             "ru dá 1-1, como contam as tabelas da Wikipédia en, da RSSSF e da ru: fica o 1-1 (KAZ1-009)",
             "Vostok: 14 pontos, com a punição de 3 da Wikipédia ru e da RSSSF; a Wikipédia en dá 17 (KAZ1-012)"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {
    "2020": ("interrompido pela covid depois da 2ª rodada (15/03/2020), retomado em 01/07, parado de novo e retomado em "
             "18/08; o Ertis (Irtysh Pavlodar) desistiu e os 2 jogos dele foram anulados; 11 clubes em turno e returno "
             "(20 rodadas)"),
}
# temporada interrompida que teve rebaixamento (2020: a RSSSF, kaz2020.html, dá o Oqjetpes "Relegated")
COM_REBAIXAMENTO: set = {"2020"}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {
    "2020": ("2020 interrompida pela covid e depois retomada em turno e returno com 11 clubes: o Kairat, 1º, é o campeão "
             "reconhecido (RSSSF, kazchamp.html: \"2020 Kairat Almaty\"; Wikipédia: \"Kairat won their third title\")"),
}
# temporada sem campeão: temporada -> o que diz a fonte
SEM_CAMPEAO: dict[str, str] = {}
# título dividido (D-07): temporada -> (co-campeão, o que diz a fonte)
CO_CAMPEAO: dict[str, tuple[str, str]] = {}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
# jogo do ogol que não houve: id -> motivo e fonte
IGNORA_OGOL: dict[str, str] = {}
# temporadas em que os "ANU" do ogol são a tabela cancelada e os jogos anulados (2020: a covid e o Ertis): ficam fora
ANU_FORA: dict[str, str] = {
    "2020": ("a tabela original, cancelada pela covid, e os 2 jogos do Ertis (Irtysh Pavlodar), anulados quando ele desistiu "
             "(RSSSF, kaz2020.html: \"Yertis Pavlodar withdrew; all results annulled\"; Wikipédia, 2020: 11 clubes)"),
    "2024": ("os 26 jogos do FK Aksu, que estava no calendário mas foi excluído antes do começo (RSSSF, kaz2024.html: "
             "\"Maqtaaral (Atakent) and FK Aqsu who were excluded from Premier League\"; \"Premier League runs with 13 "
             "club\")"),
}
# jogo anulado, que as tabelas não contam: (temporada, mandante, visitante, data) -> motivo e fonte
JOGO_ANULADO: dict[tuple, str] = {
    ("2008", "Shakhter Karagandy", "Vostok", "2008-08-31"): (
        "declarado nulo por manipulação de resultado; o Shakhter perdeu 9 pontos e o Vostok foi excluído (RSSSF, kaz08.html: "
        "\"Shakhtyor 2-1 Vostok [match declared void due to evidence of match fixing\"; Wikipédia: \"for playing a fixed match "
        "from 16 September 2008. Shakhter were docked nine points while Vostok were immediately expelled\"; as tabelas dão 29 "
        "jogos aos dois)"),
}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}
# o formato da edição, quando o texto montado pelo importador não basta
_TRES = "pontos corridos em três turnos (33 rodadas), 12 clubes"
FORMATO_TEXTO: dict[str, str] = {
    "1992": ("dois grupos na 1ª fase, A (11 clubes) e B (13), em turno e returno; depois, o grupo do título (os 7 primeiros "
             "de cada grupo) e o de rebaixamento (os outros 10: 4 do grupo A e 6 do B), cada clube contra os do outro grupo "
             "em turno e returno, levando os jogos da 1ª fase contra os do mesmo grupo"),
    "1993": ("dois grupos na 1ª fase, A (13 clubes) e B (12), em turno e returno; depois, o grupo do título (os 6 primeiros "
             "de cada grupo) e o de rebaixamento (os outros 13), em turno e returno, começando do zero"),
    "1997": ("pontos corridos (turno e returno), 14 clubes; o Ulytau e o Aktobemunay desistiram depois das rodadas 14 e 22 "
             "(os jogos restantes dados por 0-3); Irtysh e Taraz empataram em pontos no 1º lugar e decidiram o título num jogo "
             "de ouro em Almaty (Irtysh 1-0, 13/10/1997); sem datas (a matriz e as rodadas da RSSSF)"),
    "2000": ("pontos corridos (turno e returno), 16 clubes; o Batyr desistiu depois de 15 jogos (os resultados dele foram "
             "anulados) e o Zhiger parou depois do 1º turno, fundido com o Tomiris (os jogos restantes dados por 0-3); Zhenis e "
             "Access GoldenGrain empataram em pontos no 1º lugar e decidiram o título num jogo de ouro em Almaty (Zhenis 2-0, "
             "29/10/2000)"),
    "2002": ("1ª fase de 12 clubes em turno e returno (22 rodadas); depois, o grupo do título e o de rebaixamento (6 clubes "
             "cada) em turno e returno, com os pontos da 1ª fase"),
    "2008": ("pontos corridos (turno e returno), 16 clubes; o Vostok foi expulso depois da 25ª rodada (os jogos restantes "
             "dados por 0-3); Aktobe e Tobol empataram em pontos e em vitórias no 1º lugar e decidiram o título num jogo de "
             "ouro em Almaty (1-1 na prorrogação e 4-2 nos pênaltis para o Aktobe, 20/11/2008)"),
    "2017": _TRES, "2018": _TRES, "2019": _TRES,
}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje (montado em epocas(), pelas tabelas)
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}

COMPETICAO = {
    "slug": "kaz-1", "nome": "Campeonato Cazaque", "nome_curto": "Cazaque", "tipo": "liga", "nivel": 1,
    "pais": "KAZ", "pais_nome": "Cazaquistão", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Cazaque", "menu_painel": "Cazaquistão · 1ª divisão",
    "do_painel": "do Campeonato Cazaque", "o_painel": "o Campeonato Cazaque",
    "observacao": "A liga do Cazaquistão independente, desde 1992 (a Super Liga de 2002 a 2007 e a Premier Liga desde "
                  "2008), sempre no ano civil. 1992 e 1993 em dois grupos e depois os grupos do título e do rebaixamento; "
                  "2002, 2010, 2011 e 2013 a 2016 com uma 1ª fase e os grupos finais.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(TEMPORADAS)


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES if ano_inicio(t) >= 1995 else DOIS   # 3 pontos por vitória desde 1995 (winpoints=2 de 1992 a 1994)


def minuto(s: str | None) -> tuple[int | None, int | None]:
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def _normal(s: str) -> str:
    s = s.replace("ø", "o").replace("Ø", "O").replace("æ", "ae").replace("å", "a").replace("Å", "A")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


# ------------------------------------------------------------------ fontes
def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def texto_ru(t: str) -> str:
    """A página da temporada na Wikipédia ru (baixar.py ru)."""
    arq = DADOS / "wikipedia_ru" / f"{t}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos) e o texto; {{nowrap|...}} desembrulhado (2016/17)."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome, t) if alvo else None
        c = LINK_TEMPORADA.get((t, c), c)
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        if c is None:   # clube da 2ª divisão sem link, nas tabelas dela no mesmo artigo: só para se cair na 1ª (sem_cadastro)
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                # campo em branco é zero ("win_ACA= |draw_ACA= |loss_ACA=9": o Clinceni no play-out de 2021/22)
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            # (o clube com os resultados anulados fica fora da tabela, mesmo com a linha zerada: 2013/14)
            # (e a linha sem os gols: o clube retirado com os resultados anulados, como o de 1992 no grupo A)
            # (e a linha zerada: o clube que desistiu antes de começar, como o Kəpəz em 2006/07 e o Araz em 2014/15)
            x["ativo"] = (x["vitorias"] is not None and x["gols_pro"] is not None
                          and (x["vitorias"], x["empates"], x["derrotas"]) != (0, 0, 0)
                          and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0])
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        k_split = next((int(k[5:]) for k, v in tb["params"].items() if re.match(r"^split\d+$", k) and v.strip() == "y"), None)
        if k_split and len(tb["ativos"]) > k_split:
            # 2010 e 2011: a tabela da 2ª fase com os 12 clubes e a linha que separa os grupos ("split6=y"): o grupo do
            # título (os 6 de cima) e o de rebaixamento (os 6 de baixo), cada um com os números somados das duas fases
            for parte, nome_g in ((tb["ativos"][:k_split], "Championship round"), (tb["ativos"][k_split:], "Relegation round")):
                tbs.append(dict(tb, times=parte, ativos=parte, caminho=(tb["caminho"] or []) + [nome_g]))
            continue
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    # matriz com dois jogos por par no mesmo quadro ("match1_MAR_OLI", "match2_MAR_OLI", 2025/26): um quadro para cada
    variantes = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bl = tm[mm.start():_fecha(tm, mm.start())]
        ks = sorted(set(re.findall(r"\|\s*match(\d)_", bl)))
        for k in ks:
            v_ = re.sub(r"\|\s*match(?!" + k + r"_)\d_[^\n]*", "", bl)
            variantes.append((mm, re.sub(r"\|\s*match" + k + "_", "|match_", v_)))
        if not ks:
            variantes.append((mm, bl))
    for mm, bloco in variantes:
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        # W.O. de 2019/20: "{{small|{{small|+/-}}{{efn|name=karpaty}}}}" -> "+:-"
        limpo = re.sub(r"\{\{\s*small\s*\|\s*\{\{\s*small\s*\|\s*([+-])\s*/\s*([+-])\s*\}\}\s*(?:\{\{\s*efn[^{}]*\}\})?\s*\}\}",
                       r"\1:\2", limpo)
        # nota de rodapé dentro do placar, com modelos aninhados ("3–0{{efn|...{{cite web|...}}...}}", 2016/17): sai
        # inteira (o placar ficava com os números do texto dela) e o texto vira a nota do jogo
        notas_efn = {}
        for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", limpo, flags=re.I))):
            fim = _fecha(limpo, me.start())
            dentro = limpo[me.end():fim - 2]
            antes = limpo[:me.start()]
            mm_ = list(re.finditer(r"\|\s*match\d*_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))   # (também "match2_": 2025/26)
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        # W.O. ("+:-" = vitória do mandante, "-:+" = do visitante, sem gols nas tabelas): 3-0 com os gols de campo 0-0
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.split(r"\|\s*[\w ]+=", v)[0].strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            # (placar impossível é texto lido como placar: "1962–2004" do nome de um artigo, 1998/99)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None, "wo": (a, b) in wo})
        for trecho, a, b, motivo in TROCA_MATRIZ.get(t, []):   # dois clubes com os jogos trocados na matriz
            if trecho in " / ".join(caminho(mm.start()) or []):
                sw = {a: b, b: a}
                for j in jogos:
                    # (os jogos entre os dois ficam: em 1989/90 eles batem com o ogol)
                    if {j["m"], j["v"]} & {a, b} and {j["m"], j["v"]} != {a, b}:
                        j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                        j["troca"] = f"a matriz da Wikipédia troca os jogos do {a} e do {b}: {motivo}"
        for j in jogos:   # placar da matriz que uma 3ª fonte corrige (HUN1-009)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_MATRIZ:
                USADOS_MATRIZ.add(k)
                gm2, gv2, fonte = CORRIGE_MATRIZ[k]
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"placar de {fonte}; a matriz da Wikipédia (en) e a "
                                                   f"RSSSF dão {j['gm']}-{j['gv']}, que não fecha com as tabelas") if x)
                j["gm"], j["gv"] = gm2, gv2
        # célula "–" com a nota de resultado dado fora de campo ("The match was rated with 2–0 points", 1993/94): W.O. sem
        # placar e sem o vencedor; o vencedor sai das tabelas publicadas (resolver_wo)
        vazios = []
        for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*[–-]\s*(?=\n|\|)", limpo):
            n = notas.get((a, b), "")
            k = tuple(n.split("_"))
            if len(k) == 2 and k in notas:
                n = notas[k]
            if not n or not FORA_DE_CAMPO.search(n):
                continue
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            vazios.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "nota": limpar(n)})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho, "t": t}


def hora_ogol(t: str, o: dict, m: str, v: str) -> str | None:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, coleta/comum-europa/fuso.py). Quando não tem
    a hora, o ogol põe a meia-noite da Europa (a da Europa Central, a de Lisboa ou a do país), vista de Brasília (na hora
    local, 23:00, 00:00, 01:00 ou 02:00), ou a meia-noite de Brasília. Essa hora, e a que passa da meia-noite na hora
    local, fica sem hora (como no rus-1); a lista vai às ocorrências da temporada."""
    h, d = o.get("hora"), o.get("data")
    if not (h and d):
        return None
    inst = datetime.fromisoformat(f"{d}T{h[:5]}").replace(tzinfo=ZoneInfo(fuso.FUSO_FONTE["ogol"]))
    if fuso.mudou_dia(d, h, "ogol", SLUG) or any(inst.astimezone(z).strftime("%H:%M") == "00:00" for z in MEIA_NOITE_EUROPA):
        MEIA_NOITE_OGOL[t].append(f"{m} x {v} ({d}, {h} no ogol)")
        return None
    return fuso.hora_local(d, h, "ogol", SLUG)


def carregar_ogol(t: str) -> list[dict]:
    res = []
    n_anu_fora = [0]
    for o in json.loads((DADOS / "ogol" / f"kaz1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        # ("DA" no ogol: o W.O. do clube que desistiu no meio da temporada, como o FC Yerevan em 2019/20: como o "ANU")
        anu_jogo = o["resultado"] in ("ANU", "DA") and t not in ANU_FORA
        if o["resultado"] == "ANU" and t in ANU_FORA:   # (2020: a tabela cancelada pela covid e os jogos anulados do Ertis)
            n_anu_fora[0] += 1
            continue
        try:   # (o ogol dá "0000-00-00" aos jogos sem data: 1995/96)
            date.fromisoformat(o["data"] or "")
        except ValueError:
            o = dict(o, data=None, hora=None)
        if (o["resultado"] in ("ADI", "ANU") and not anu_jogo) or str(o["id"]) in IGNORA_OGOL:
            if str(o["id"]) in IGNORA_OGOL:
                OGOL_AVISOS[t].append(f"jogo do ogol fora do pacote: {IGNORA_OGOL[str(o['id'])]}")
            elif o["resultado"] in ("ADI", "ANU"):
                SEM_PLACAR_OGOL[t].append({"m": clubes.ogol(o["mandante_id"], t), "v": clubes.ogol(o["visitante_id"], t),
                                           "data": o["data"], "rodada": o.get("rodada"), "id": o["id"],
                                           "resultado": o["resultado"]})
            continue
        m = (OGOL_CLUBE_ERRADO.get((t, o["mandante_id"]), ("",))[0] or clubes.ogol(o["mandante_id"], t)
             or clubes.esd(o["mandante"], t))
        v = (OGOL_CLUBE_ERRADO.get((t, o["visitante_id"]), ("",))[0] or clubes.ogol(o["visitante_id"], t)
             or clubes.esd(o["visitante"], t))
        if str(o["id"]) in CLUBE_OGOL_JOGO:
            lado, certo, motivo = CLUBE_OGOL_JOGO[str(o["id"])]
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): fica {certo} no lugar do {v if lado == 'v' else m} ({motivo})")
            m, v = (m, certo) if lado == "v" else (certo, v)
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o_q = "data" if (corr[1], corr[2]) == (o["gols_mandante"], o["gols_visitante"]) else "placar"
            OGOL_AVISOS[t].append(f"{m} x {v}: {o_q} corrigid{'a' if o_q == 'data' else 'o'} para "
                                  f"{corr[0] if o_q == 'data' else f'{corr[1]}-{corr[2]}'} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            OGOL_AVISOS[t].append(f"{m} {o['gols_mandante']}-{o['gols_visitante']} {v} ({o['data']}): fica {mando[0]} "
                                  f"{mando[2]}-{mando[3]} {mando[1]} ({mando[4]})")
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if rod:
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): rodada {rod[0]}, não {o['fase']} ({rod[1]})")
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": hora_ogol(t, o, m, v), "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (DESEMPATE_OGOL.get((t, o["fase"])) or
                                  ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                   if (o["fase"] or "") in FASES_OGOL else None))})
    if n_anu_fora[0]:
        OGOL_AVISOS[t].append(f"{n_anu_fora[0]} jogos \"ANU\" do ogol fora do pacote: {ANU_FORA[t]}")
    # data do ogol fora da temporada (1946/47: 1944-04-26; 1999/00: 2009-10-26): o mesmo dia e mês no ano da temporada,
    # quando cai perto dos outros jogos da mesma rodada (até 7 dias)
    def na_temporada(d: str) -> bool:
        return janela(t)[0] <= d <= janela(t)[1]   # (2012/13: de março de 2012 a maio de 2013)
    for j in res:
        if not j["data"] or na_temporada(j["data"]):
            continue
        rod = sorted(k["data"] for k in res if k["rodada"] == j["rodada"] and k is not j and k["data"]
                     and na_temporada(k["data"]))
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            d = f"{a}{j['data'][4:]}"
            if na_temporada(d) and rod and min(abs((date.fromisoformat(d) - date.fromisoformat(r)).days) for r in rod) <= 7:
                quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                j["obs"] = "; ".join(x for x in (j["obs"], f"data do ogol com o ano errado ({j['data']}): o mesmo dia e mês "
                                                 f"no ano da temporada, perto dos outros jogos {quais}") if x)
                j["data_ano"], j["data"] = j["data"], d
                break
    # datas do ogol x RSSSF (mesmo par e mesmo placar): com o mesmo dia e mês e outro ano, o ano do ogol está errado
    # (1926/27, 1943/44); as outras diferenças (muitas são a data da rodada na RSSSF) ficam, contadas no relatório
    rs = datas_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None or str(j["ogol"]["id"]) in CORRIGE_OGOL:
            continue
        cand = [x for x in rs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        # data do ogol fora da temporada, com o mesmo dia e mês da RSSSF: o ano do ogol está errado
        fora = not na_temporada(j["data"])
        if fora and cand[0][4][5:] == j["data"][5:]:
            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data da RSSSF; o ogol dá {j['data']} (ano errado)"
            j["data_ogol"], j["data"] = j["data"], cand[0][4]
            continue
        # senão, o ano da data da RSSSF é o mais perto da data do ogol (2019/20 foi até julho de 2020)
        validas = []
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            try:
                validas.append((abs((date.fromisoformat(f"{a}{cand[0][4][4:]}") - date.fromisoformat(j["data"])).days),
                                f"{a}{cand[0][4][4:]}"))
            except ValueError:   # 29/02 fora de ano bissexto
                pass
        d_rs = min(validas)[1] if validas else j["data"]
        if d_rs != j["data"]:
            j["data_rs"] = d_rs
    return res


def football_data() -> dict[str, list[dict]]:
    """(Sem uso no kaz-1: o football-data não tem a liga cazaque.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "SRB.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            t = f"{x['Season'][:4]}/{x['Season'][-2:]}"
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            res[t].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"], t),
                           "v": clubes.esd(x["Away"], t), "nm": x["Home"], "nv": x["Away"],
                           "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("kaz1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(LOCAL).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
                              gv=int(j["gols_visitante"])))
        if jogos:
            res[arq.stem[5:].replace("-", "/")] = jogos
    return res


def votar_espn(ogol: dict[str, list[dict]], espn: dict[str, list[dict]]) -> dict[str, str]:
    """Código do clube na ESPN -> chave, pelos jogos de mesma data (±1 dia) e mesmo placar no ogol."""
    votos: dict[str, Counter] = defaultdict(Counter)
    for t, jogos in espn.items():
        por_dia = defaultdict(list)
        for b in ogol.get(t, []):
            if b["data"] and b["gm"] is not None:
                por_dia[(b["data"], b["gm"], b["gv"])].append(b)
        for j in jogos:
            d = date.fromisoformat(j["data"])
            cand = [b for k in (-1, 0, 1) for b in por_dia.get(((d + timedelta(days=k)).isoformat(), j["gm"], j["gv"]), [])]
            if len(cand) == 1:
                votos[j["mandante_id"]][cand[0]["m"]] += 1
                votos[j["visitante_id"]][cand[0]["v"]] += 1
    return {k: c.most_common(1)[0][0] for k, c in votos.items()}


def _texto_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\r", "").replace("\x96", "-")


def sem_pontos(s: str) -> str:
    """"C.F.R. Cluj" -> "CFR Cluj", "F.C.S.B." -> "FCSB" (as siglas da RSSSF com pontos)."""
    return re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: m.group(1).replace(".", ""), s).strip()


def campeoes_rsssf() -> dict[str, str]:
    """kazchamp.html, a parte "as independent championship": "1992    Kairat Almaty", "2006    FK Astana (1964)" (os dois
    FK Astana com o ano de fundação: CAMPEAO_RSSSF)."""
    t = texto_rsssf(DADOS / "rsssf" / "kazchamp.html")
    t = t[t.find("as independent championship"):]
    t = t[:t.find("Number of Championships")]
    res = {}
    for m in re.finditer(r"^(\d{4})\s+(\S.*?)\s*$", t, re.M):
        if m.group(1) in TEMPORADAS_ORDEM:
            res[m.group(1)] = m.group(2).strip()
    return res


def texto_rsssf(arq: Path) -> str:
    """(Umas páginas vêm em UTF-16, com o BOM; as outras em cp1252.)"""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("cp1252", "replace")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\x96", "-")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e as divisões
    de baixo)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


RSSSF_APELIDOS: dict[str, str] = {}
# nome curto das rodadas da RSSSF que só vale numa temporada: (temporada, nome em minúsculas) -> chave
RSSSF_APELIDOS_T: dict[tuple, str] = {
    # (1998: o "Kayrat" das rodadas é o Kayrat CSKA da tabela, que a Wikipédia liga ao FC CSKA Almaty; o Kairat não jogou)
    ("1998", "kayrat"): "CSKA Almaty",
}


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    s_ = s.strip().lower()
    return RSSSF_APELIDOS_T.get((t, s_)) or RSSSF_APELIDOS.get(s_) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


# nota da RSSSF de resultado dado fora de campo: "[awarded 0-3, originally 1-1]", "[Technical result. Original score
# (2-2) canceled]" (o rus-1)
AWD_RS = re.compile(r"(?i)\bawd\b|award|technical (?:result|loss|defeat)")
CAMPO_RS = re.compile(r"(?i)(?:original(?:ly)?|actual)(?: score)?(?: was)?(?: canceled)?[:\s]*\(?\s*(\d+)\s*[-–]\s*(\d+)"
                      r"|(?:score was|stopped at \d+'? at|abandoned at)\s*(\d+)\s*[-–:]\s*(\d+)")
# nota de resultado dado fora de campo que a RSSSF diz que foi revogado, numa nota que continua nas linhas de baixo (o
# leitor só lê a 1ª): (temporada, mandante, visitante) -> o que diz a fonte. Fica o placar de campo
AWD_REVOGADO: dict[tuple, str] = {
    ("2008", "Megasport", "Zhetysu"): ("o 0-3 dado ao Zhetysu, por dois jogadores do MegaSport supostamente irregulares "
                                       "(Muminov e Kalmuratov), foi revogado e fica o 2-1 de campo (RSSSF, kaz08.html: "
                                       "\"[award of 0-3 due to MegaSport fielding 2 supposedly ineligible players "
                                       "(Muminov and Kalmuratov) revoked]\"; as tabelas da Wikipédia e da RSSSF contam o "
                                       "2-1)"),
    ("2008", "Megasport", "Zhenis"): ("o 0-3 dado ao Astana foi revogado, como o de Megasport x Zhetysu, e fica o 0-0 de campo "
                                      "(RSSSF, kaz08.html: \"MegaSport 0-0 Astana [awarded 0-3 due to MegaSport ... "
                                      "revoked]\"; as tabelas da Wikipédia e da RSSSF contam o 0-0)"),
}


def awd_rsssf(t: str) -> list[dict]:
    """Os jogos das rodadas da RSSSF com a nota de resultado dado fora de campo: o placar que vale (o da linha) e, quando
    a nota traz, o de campo (como no rus-1)."""
    res = []
    for r in rodadas_rsssf(t):
        if r["nota"] and AWD_RS.search(r["nota"]):
            m = CAMPO_RS.search(r["nota"])
            campo = tuple(int(x) for x in (m.groups()[:2] if m.group(1) else m.groups()[2:])) if m else None
            res.append(dict(r, campo=campo))
    return res


# ------------------------------------------------------------------ rodadas da RSSSF (1996/97 a 2006)
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# títulos de seção da página da temporada: as fases da liga ("First Stage", "Championship group", "CHAMPIONSHIP
# PLAY-OFF" em 1998, "Relegation Group") e o fim da liga (a copa, a 2ª divisão, os artilheiros: o leitor para neles)
SECAO_LIGA = re.compile(r"(?i)^\s*(first stage|second stage|championship (group|play-?off|round)|relegation (group|round|"
                        r"play-?off))\b")
# (a barragem com a 1ª Liga, "Promotion/Relegation Play-off", e os jogos de ouro, "GOLDEN MATCH": fora da liga)
SECAO_FORA = re.compile(r"(?i)^\s*(promotion|golden match|play-?off|matches moved|top ?scorers|other goalscorers|stadia)")
# (a copa, "Kubok", a 2ª e a 3ª divisões, "Pervaia Liga", "First League", "Bırınşı Liga", e os artilheiros)
SECAO_FIM = re.compile(r"(?i)^\s*(kubok|cup\b|kazakhstan cup|super cup|first (division|league)|pervaia|pervaya|vtoraia|"
                       r"b[iı]r[iı]n|ek[iı]n|list of champions|winter cup|"
                       r"liga kubog|olimpbet kubog|second level)")
# nota entre colchetes depois do placar que não é a lista dos autores dos gols
NOTA_RS = re.compile(r"(?i)award|annul|correct|abandon|dns|ineligib|forfeit|not played|replay|expel|withdr|void|technical")


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" -> "1997-08-22": no ano civil, o ano da temporada; em 1995/96 e 1996/97, de julho em diante o ano de
    início. "Aug 9,10" e as datas com "?" ficam sem data (a RSSSF dá os dias da rodada, não o do jogo)."""
    # (2005 a 2007: "[May 21. Total Att: 48,300; Average: 6,038]", o dia da rodada e o público)
    m = re.match(r"^\s*([A-Z][a-z]{2}) (\d{1,2})\s*(?:\.\s.*)?$", txt or "")
    if not m or m.group(1) not in MESES:
        return None
    mes = MESES[m.group(1)]
    ano = (ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1) if "/" in t else ano_inicio(t)
    try:
        return date(ano, mes, int(m.group(2))).isoformat()
    except ValueError:
        return None


def autores_rsssf(txt: str | None, gm: int, gv: int) -> tuple[list, list] | None:
    """Os autores dos gols de um jogo das rodadas da RSSSF, de 2000 em diante: "[Sepashvili 8, Mazbayev 70 - Zarutskiy
    74]" (até 2007, vírgula entre os jogadores e entre os minutos do mesmo jogador: "Zhumaskaliyev 2, 71, 90") e "[Edmilson
    Santos 55; Jorginho Monteiro 82 - Oljas Baibek 4. Att: 14,275]" (desde 2022, ponto e vírgula entre os jogadores); " - "
    separa os do mandante dos do visitante; "pen" é pênalti e "og" gol contra (no jogador do outro time, "(Kas) 15 og").
    O público, a temperatura e os pênaltis perdidos saem. None quando a conta não fecha com o placar (1997 a 1999 têm outro
    formato, "Antonov'54": ficam de fora)."""
    corpo = re.sub(r"\s+", " ", (txt or "")).strip()
    corpo = re.sub(r"^\[|\]$", "", corpo).strip()
    corpo = re.split(r"\.\s*(?:Att|Missed PK|Missed penalt|Abandoned|Played at|Total)\b|\.\s*[A-ZÀ-Ž][a-zà-ž]+\.?\s*Att\b", corpo)[0]
    corpo = re.sub(r"\.\s*[A-ZÀ-Ža-zà-ž' ]+$", "", corpo) if re.search(r"\d\.\s*[A-Za-zÀ-ž' ]+$", corpo) else corpo
    if not corpo or "[" in corpo or "]" in corpo:
        return None if (gm or gv) else ([], [])
    lados = [x.strip() for x in re.split(r"\s+-\s+", corpo)]
    if len(lados) == 1:
        if gm and gv:
            return None
        lados = [lados[0], ""] if gm else ["", lados[0]]
    if len(lados) != 2:
        return None
    res = []
    for k, lado in enumerate(lados):
        gols, nome = [], None
        for tok in [x.strip() for x in re.split(r"[;,]", lado) if x.strip()]:
            m = re.match(r"^(.*?)\s*(?:\(([^)]*)\))?\s*(\d+)(?:\+(\d+))?\s*'?\s*(pen|og)?\.?$", tok, re.I)
            if not m:
                return None
            if m.group(1):
                nome = m.group(1).strip()
            if not nome or re.search(r"\d", nome):
                return None
            tipo = {"pen": "penalti", "og": "contra"}.get((m.group(5) or "").lower(), "normal")
            gols.append((nome, int(m.group(3)), int(m.group(4)) if m.group(4) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF: "Round 3 [Mar 17]" ou "Round 1" seguido de
    "[Aug 7]", e "Tsement   1-1 Yerevan   [Sh.Sarikyan 39 - V.Avetisyan 30]" (os autores dos gols, entre colchetes, ficam
    de fora; os da linha de baixo, recuados, também); "Dvin awd Zvartnots [awarded 0-3]"; "(annulled)" no fim da linha é
    nota. A seção ("First Stage", "Championship group", "Relegation Group") separa as fases."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, secao, na_liga, rodada, data = [], "", True, None, None
    linhas_pg = pg[0].split("\n")
    for i_l, l in enumerate(linhas_pg):
        st = l.strip()
        if not st:
            continue
        if not l[0].isspace() and not re.search(r"\d\s*-\s*\d", l) and not re.match(r"^(\[|NB\b|\*|\()", st) \
                and len(st) <= 70:
            if SECAO_FIM.match(l) and res:   # (o índice do topo, "Premier League / Cup / First League", desde 2019/20)
                break
            if SECAO_LIGA.match(l):
                secao, na_liga, rodada = st, True, None
                continue
            if SECAO_FORA.match(l):
                na_liga = False
                continue
        m = re.match(r"^Round (\d+)\s*(?:\[(.*?)\])?", st)
        if m and not l[0].isspace():
            rodada, data = int(m.group(1)), _data_rs(m.group(2), t)
            na_liga = True
            continue
        m = re.match(r"^\[([A-Z][a-z]{2} \d{1,2})\]", st)
        if m and not l[0].isspace():   # "[Aug 7]": a data dos jogos de baixo
            data = _data_rs(m.group(1), t)
            continue
        if l[0].isspace() and res and i_l == res[-1]["_linha"] + 1 and st.startswith("["):
            prox = " ".join(x.strip() for x in linhas_pg[i_l:i_l + 3] if x.startswith(" "))
            n_ = re.match(r"^\[([^\]]*)\]?", prox)
            if n_ and re.search(r"(?i)technical|award|annul|void", n_.group(1)):
                res[-1]["nota"] = "; ".join(x for x in (res[-1]["nota"], n_.group(1).strip()) if x)
            continue
        if l[0].isspace() or not na_liga or rodada is None:
            continue
        if re.match(r"^\d+\.", st):   # (linha de tabela: " 1.Shirak   32 23 ...")
            continue
        notas_par = re.findall(r"\(([^()]*)\)\s*$", l)
        l = re.sub(r"\s*\([^()]*\)\s*$", "", l)
        # W.O.: "Dvin      awd Zvartnots [awarded 0-3]"
        w_, aw_ = re.match(r"^(\S.*?)\s+awd\s+(.*)$", l), re.search(r"award\w*\s+(\d+)-(\d+)", l)
        if w_ and not aw_:   # (2004: a nota na linha de baixo, recuada: "Yesil Bogatyr awd Qaysar" / "  [awarded 3-0; ...")
            prox = " ".join(x.strip() for x in linhas_pg[i_l + 1:i_l + 3])
            aw_ = re.search(r"award\w*\s+(\d+)-(\d+)", prox)
            n_ = re.match(r"^\[([^\]]*)\]?", prox)
            if aw_ and n_:
                l = f"{l} [{n_.group(1)}]"
        if w_ and aw_:
            l = f"{w_.group(1)}  {aw_.group(1)}-{aw_.group(2)} {re.sub(r'^.*?awd\s+', '', l)}"
        m = re.match(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+([^\[]*?)\s*(\[.*)?$", l)
        # (1997 a 1999: "Kayrat Almaty  - Avtomobilist Shortandy  3:0", o placar depois dos dois clubes)
        # (e os autores dos gols depois, sem colchetes: "Vostok  - Kayrat 2-0 Sveshnikov(15), Duzmambetov")
        m2 = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)[-:](\d+)\b\s*(\[.*|\S.*)?$", l)
        if m2 and (not m or re.search(r"\s-\s", m.group(1))):
            a_, gm_, gv_, b_, resto = m2.group(1), m2.group(3), m2.group(4), m2.group(2), m2.group(5)
        elif m:
            a_, gm_, gv_, b_, resto = m.groups()
        else:
            continue
        # (2008: as notas da tabela na coluna da direita, na mesma linha do jogo: "Tobil   fielding 2 supposedly")
        b_ = re.split(r"\s{2,}", b_.strip())[0]
        notas = re.findall(r"\[([^\]]*)\]?", resto or "")
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        incerta = any("?" in n and _data_rs(n.replace("?", ""), t) for n in notas)
        texto_n = [n.strip() for n in notas if not _data_rs(n, t) and NOTA_RS.search(n)] + notas_par
        # os autores dos gols: entre colchetes na mesma linha (até 2007) ou na de baixo, recuada (desde 2004), às vezes em
        # mais de uma linha
        txt_au = None
        if ano_inicio(t) >= 2000:
            j_ = i_l
            pedaco = (resto or "").strip()
            if not pedaco.startswith("["):
                pedaco = linhas_pg[i_l + 1].strip() if i_l + 1 < len(linhas_pg) and linhas_pg[i_l + 1][:1].isspace() else ""
                j_ = i_l + 1
            if pedaco.startswith("[") and not NOTA_RS.search(pedaco.split("]")[0]):
                while "]" not in pedaco and j_ + 1 < len(linhas_pg) and linhas_pg[j_ + 1][:1].isspace():
                    j_ += 1
                    pedaco += " " + linhas_pg[j_].strip()
                txt_au = pedaco.split("]")[0] + "]"
        res.append({"_linha": i_l, "secao": secao, "rodada": rodada, "data": d_jogo or (None if incerta else data), "a": a_.strip(),
                    "b": b_.strip(), "gm": int(gm_), "gv": int(gv_), "nota": "; ".join(texto_n) or None,
                    "autores": autores_rsssf(txt_au, int(gm_), int(gv_)) if txt_au or ano_inicio(t) >= 2000 else None})
    return res


def anulados_rsssf(t: str, clube: str, cs: set) -> dict[tuple, tuple]:
    """Os jogos do clube com os resultados anulados que a RSSSF dá com o placar de campo e a nota "annulled":
    {(mandante, visitante): (gols, gols)}."""
    res = {}
    for r in rodadas_rsssf(t):
        if not re.search(r"(?i)annul", r["nota"] or ""):
            continue
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) == 1 and len(b) == 1 and clube in a | b:
            res[(a.pop(), b.pop())] = (r["gm"], r["gv"], r["rodada"], r["data"], r["a"], r["b"])
    return res


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no kaz-1: as datas do ogol ficam; as da RSSSF só entram nos jogos da matriz, em casar_rsssf.)"""
    return []


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    n = clubes._normal(nome).split()
    if c in cs:   # (o do cadastro, quando é da temporada: "Ararat" é o Ararat Yerevan, "Ararat-Arm" o Ararat-Armenia)
        return {c}
    res = set()
    for c in cs:
        alvo = clubes._normal(f"{c} {clubes.CLUBES[c][0]}").split()
        k = 0
        for w in alvo:
            if k < len(n) and w.startswith(n[k]):
                k += 1
        if n and k == len(n) and alvo[0].startswith(n[0]):
            res.add(c)
    return res


def casar_rsssf(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> None:
    """Rodada e data da RSSSF nos jogos da matriz da Wikipédia (o mesmo par, e o mesmo placar quando o par tem mais de um
    jogo na fase); com o placar diferente, fica o da RSSSF só quando ele fecha melhor com as tabelas publicadas (a da
    Wikipédia e a da RSSSF) — a RSSSF é a 3ª fonte. Jogo da matriz a mais (a fase com a RSSSF inteira e um jogo da matriz
    sem par nela, que, tirado, fecha as tabelas: a matriz repetida, 1996/97): sai."""
    rs = rodadas_rsssf(t)
    if not rs:
        return
    cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)

    def fase_da(r):
        s_ = r["secao"].lower()
        return ("Grupo do título" if "championship" in s_ else "Grupo de rebaixamento" if "relegation" in s_ else
                "Fase regular" if "first stage" in s_ else None)

    def liga_da(r):
        return None

    def cand(r, mesmo_placar):
        res = []
        for e in etapas:
            if fase_da(r) and e["fase"] != fase_da(r) or liga_da(r) and e["grupo"] and e["grupo"] != liga_da(r):
                continue
            for j in e["jogos"]:
                if j.get("_rs") or j["gm"] is None or j["m"] not in r["A"] or j["v"] not in r["B"]:
                    continue
                if mesmo_placar and (j["gm"], j["gv"]) != (r["gm"], r["gv"]):
                    continue
                res.append((e, j))
        return res

    def dist(e, par):
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
        c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
        return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in par if c in p_ for q in range(6))

    def marca(j, r):
        j["_rs"] = r
        r["_j"] = j
        if r.get("autores") and (j["gm"], j["gv"]) == (r["gm"], r["gv"]) and not (r["nota"] and AWD_RS.search(r["nota"])):
            j["autores_rs"] = r["autores"]
        j["rodada"] = r["rodada"]
        j["data"] = j["data"] or r["data"]
        j["fonte"] = "Wikipédia (matriz) + RSSSF" + (" + ogol" if j.get("data_ogol_m") else "")
        if r["nota"] and re.search(r"(?i)award", r["nota"]):
            j["especial"] = "awd"
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        c_ = cand(r, True)
        if c_:
            marca(c_[0][1], r)
    trocas = []
    for r in rs:   # depois, o mesmo par com outro placar: um jogo só do par sem a RSSSF
        if r.get("_j"):
            continue
        c_ = cand(r, False)
        if len(c_) != 1:
            continue
        e, j = c_[0]
        antes = dist(e, (j["m"], j["v"]))
        velho = (j["gm"], j["gv"])
        j["gm"], j["gv"] = r["gm"], r["gv"]
        if dist(e, (j["m"], j["v"])) < antes:
            j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {r['rodada']}), que fecha com as tabelas; a "
                                             f"matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
            j["trocado"] = True
            trocas.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): fica {r['gm']}-{r['gv']} pela RSSSF, que fecha com as "
                          f"tabelas; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
        else:
            j["gm"], j["gv"] = velho
            ocorr.append(f"placar diferente na RSSSF — {j['m']} x {j['v']} (rodada {r['rodada']}): matriz {velho[0]}-{velho[1]}, "
                         f"RSSSF {r['gm']}-{r['gv']} (fica a matriz, que fecha melhor com as tabelas)")
        marca(j, r)
    ocorr.extend(trocas)
    # data da RSSSF que dá a um clube dois jogos no mesmo dia (2016: a 10ª rodada com "[May 1]", o dia da 8ª): sai a do jogo
    # cuja data vem antes de todos os jogos da rodada anterior (fora de ordem)
    por_dia = defaultdict(list)
    for e in etapas:
        for j in e["jogos"]:
            if j.get("_rs") and j["data"]:
                por_dia[(j["m"], j["data"])].append(j)
                por_dia[(j["v"], j["data"])].append(j)
    rods_data = defaultdict(Counter)
    for e in etapas:
        for j in e["jogos"]:
            if j.get("_rs") and j["data"] and j["rodada"]:
                rods_data[j["rodada"]][j["data"]] += 1
    tirados = []
    for (c, d), js in por_dia.items():
        if len(js) < 2:
            continue
        for j in js:
            # (a data antes da rodada anterior inteira está fora de ordem)
            ant = [x for x in rods_data.get((j["rodada"] or 0) - 1, {}) if x]
            if j["data"] and ant and d < min(ant):
                j["obs"] = "; ".join(x for x in (j["obs"], f"sem data: a RSSSF dá {d}, o mesmo dia de outro jogo do {c} (de "
                                                 f"outra rodada)") if x)
                j["data"] = None
                tirados.append(j)
    if tirados:
        ocorr.append(f"{len(tirados)} datas da RSSSF que davam a um clube dois jogos no mesmo dia ficam de fora (ex.: "
                     f"{tirados[0]['m']} x {tirados[0]['v']}, rodada {tirados[0]['rodada']})")
    for e in etapas:
        n_esp = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"]) // 2
        sobra = [j for j in e["jogos"] if not j.get("_rs")]
        if not sobra or sum(1 for j in e["jogos"] if j.get("_rs")) != n_esp:
            continue
        for j in sobra:
            antes = dist(e, (j["m"], j["v"]))
            e["jogos"].remove(j)
            if dist(e, (j["m"], j["v"])) < antes:
                if jogos is not e["jogos"]:
                    jogos.remove(j)
                ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: jogo a mais na matriz da Wikipédia (a RSSSF tem os "
                             f"{n_esp} jogos da {(e['grupo'] or e['fase'])}, sem este; sem ele, as tabelas fecham): fora do "
                             f"pacote")
            else:
                e["jogos"].append(j)
    total = sum(len(e["jogos"]) for e in etapas)
    casados = sum(1 for e in etapas for j in e["jogos"] if j.get("_rs"))
    sem = [r for r in rs if not r.get("_j")]
    ocorr.append(f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                 f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)"
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


# ------------------------------------------------------------------ matrizes da RSSSF (1992 a 1994)
# seção da matriz ("Crosstable") na página da temporada da RSSSF -> (fase, grupo): os grupos da 1ª fase e os grupos
# finais de 1992 e 1993 e a liga de 1994
SECAO_CRUZADA = [(r"(?i)^group a\b(?!\()", ("Primeira fase", "A")), (r"(?i)^group b\b", ("Primeira fase", "B")),
                 (r"(?i)^championship playoff", ("Grupo do título", None)),
                 (r"(?i)^relegation playoff", ("Grupo de rebaixamento", None)),
                 (r"(?i)^group a\(1-14\)", ("Grupo do título", None))]


def cruzadas_rsssf(t: str) -> list[dict]:
    """Os jogos das matrizes ("Crosstable") da página da RSSSF: a linha de cada clube, " 1. Kairat Alma-Ata  XXX  0-2  5-1 ...",
    com "XXX" na diagonal e "+:-"/"-:+" no W.O.; só as matrizes completas (a linha com um placar para cada adversário: as
    dos grupos finais de 1992 têm só os jogos contra o outro grupo e ficam de fora). 1992: a 2ª fase recomeça em "Final
    stage" (o "Group B" dela é o de rebaixamento)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, secao, linhas, final = [], None, [], False

    def fecha():
        n = len(linhas)
        if secao and n and all(len(c) == n and c[i] == "XXX" for i, (_, c) in enumerate(linhas)):
            for i, (a, cel) in enumerate(linhas):
                for k, x in enumerate(cel):
                    if x == "XXX":
                        continue
                    wo = x in ("+:-", "-:+")
                    gm, gv = (3, 0) if x == "+:-" else (0, 3) if x == "-:+" else map(int, x.split("-"))
                    res.append({"fase": secao[0], "grupo": secao[1], "a": a, "b": linhas[k][0], "gm": gm, "gv": gv,
                                "wo": wo})
        linhas.clear()
    for l in pg[0].split("\n"):
        st = l.strip()
        if re.match(r"(?i)^(final stage|cup \d{4})", st):
            fecha()
            final = st.lower().startswith("final stage")
            if st.lower().startswith("cup"):
                break
            continue
        for pad, fg in SECAO_CRUZADA:
            if re.match(pad, st):
                fecha()
                secao = ("Grupo de rebaixamento", None) if final and fg == ("Primeira fase", "B") else fg
                break
        else:
            if secao is None and re.match(r"^\s+(?:[A-Z]{3}\s+){5,}", l):   # (1994: a matriz da liga, sem título)
                secao = ("Liga", None)
            m = re.match(r"^\s*\d+\.\s*(.*?)\s*((?:(?:XXX|\d+-\d+|[+-]:[+-])\s*){3,})$", l.replace("\t", " "))
            if m and secao:
                linhas.append((m.group(1).strip(), re.findall(r"XXX|\d+-\d+|[+-]:[+-]", m.group(2))))
            elif linhas and not m:
                fecha()
    fecha()
    return res


def casar_cruzada(t: str, etapas: list[dict], pts, ocorr: list[str]) -> None:
    """A matriz da RSSSF como 3ª fonte nos anos sem rodadas (1992 a 1994): o placar dela fica no lugar do da matriz da
    Wikipédia só quando fecha melhor com as duas tabelas publicadas (a da Wikipédia e a da RSSSF); o jogo que só ela tem
    (a matriz da Wikipédia sem o placar) entra quando fecha melhor."""
    rs = cruzadas_rsssf(t)
    if not rs:
        return
    trocas, novos, iguais, sem = [], [], 0, 0
    for r in rs:
        e = next((e for e in etapas if (e["fase"], e["grupo"]) == (r["fase"], r["grupo"]) or
                  (r["fase"] == "Liga" and e["fase"] == "Liga")), None)
        if e is None or e["sem_jogos"]:
            continue
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) != 1 or len(b) != 1:
            sem += 1
            continue
        a, b = a.pop(), b.pop()
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

        def dist():
            c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
            return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in (a, b) if c in p_ for q in range(6))
        par = [j for j in e["jogos"] if (j["m"], j["v"]) == (a, b)]
        if not par:
            j = {"m": a, "v": b, "nm": r["a"], "nv": r["b"], "gm": r["gm"], "gv": r["gv"], "fase": e["fase"],
                 "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "RSSSF (matriz)", "fonte_id": None,
                 "especial": "awd" if r["wo"] else None, "pen": None, "campo": (0, 0) if r["wo"] else None,
                 "obs": "jogo que a matriz da Wikipédia não tem: placar da matriz da RSSSF"
                        + ("; W.O. (\"+:-\" na RSSSF; o 3-0 é o placar do pacote)" if r["wo"] else "")}
            antes = dist()
            e["jogos"].append(j)
            if dist() < antes:
                novos.append(f"{a} x {b}: a matriz da Wikipédia não tem o jogo; entra {r['gm']}-{r['gv']} pela matriz da RSSSF")
            else:
                e["jogos"].remove(j)
            continue
        if len(par) != 1:
            continue
        j = par[0]
        if (j["gm"], j["gv"]) == (r["gm"], r["gv"]) and bool(j.get("especial") == "awd") == r["wo"]:
            iguais += 1
            j["fonte"] = "Wikipédia (matriz) + RSSSF"
            continue
        antes = dist()
        velho = {k: j.get(k) for k in ("gm", "gv", "especial", "campo", "obs")}
        j["gm"], j["gv"] = r["gm"], r["gv"]
        j["especial"], j["campo"] = ("awd", (0, 0)) if r["wo"] else (None, None)
        if dist() < antes:
            txt = f"{velho['gm']}-{velho['gv']}" if velho["gm"] is not None else "sem placar"
            j["obs"] = "; ".join(x for x in (velho["obs"], f"placar da matriz da RSSSF ({r['gm']}-{r['gv']}"
                                             + (", W.O." if r["wo"] else "") + f"), que fecha com as tabelas; a matriz da "
                                             f"Wikipédia dá {txt}") if x)
            j["fonte"], j["trocado"] = "Wikipédia (matriz) + RSSSF", True
            trocas.append(f"{a} x {b}: fica {r['gm']}-{r['gv']}{' (W.O.)' if r['wo'] else ''} pela matriz da RSSSF, que fecha "
                          f"com as tabelas; a matriz da Wikipédia dá {txt}")
        else:
            j.update(velho)
    ocorr.extend(trocas + novos)
    ocorr.append(f"matriz da RSSSF como 3ª fonte: {len(rs)} jogos, {iguais} iguais aos da Wikipédia, {len(trocas)} placares "
                 f"trocados, {len(novos)} jogos que só ela tem" + (f", {sem} sem casar o nome" if sem else ""))


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # resultado de mesa: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += 0 if len(pts) > 3 and gp == gc == 0 else pts[k - 1]   # o 0-0 sem ponto (SEM_PONTO_0A0)
        if j["gm"] == j["gv"] and j["fase"] == "Liga" and (j.get("pen") or j.get("pen_venc")):
            t[j.get("pen_venc") or (j["m"] if j["pen"][0] > j["pen"][1] else j["v"])][7] += 1
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":   # 1992 a 1993/94, 2002/03 e 2008/09: o número de vitórias antes do saldo
            return (-v, -(gp - gc), -gp)
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(sorted(t), key=lambda c: (-p(c), *geral(c)))
    grupos = defaultdict(list)
    for c in sorted(t):
        grupos[p(c)].append(c)
    res = []
    for pt in sorted(grupos, reverse=True):
        g = grupos[pt]
        if len(g) > 1:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pts)
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    if len(pts) > 3:   # os 0-0 que a tabela da Wikipédia não conta (SEM_PONTO_0A0): empates sem ponto
        e += pts[3] - (v + e + d)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF: " 1.Maribor   36  22  8  6  70-35  74" (o leitor veio do ukr-1 e do isr-1: aceita o grupo na
# frente e a coluna do saldo antes dos pontos)
# (o grupo na frente da 1ª linha; "_7": o empate decidido no confronto direto)
LINHA_TAB = re.compile(r"^\s*(?:([A-Z]):\s+)?_?(?:(\d+)(?:\.\s*|\s+))?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*"
                       r"[:-]\s*(\d+)\s+(?:(?:[+-]\s*\d+|0)\s+(?=-?\d+\b))?(-?\d+)(?:\s.*)?$")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        # (1992, a 2ª fase: "26 16  5  5  48-22   26  37", o saldo sem sinal antes dos pontos)
        l = re.sub(r"(\d+)-(\d+)\s+(\d+)\s+(-?\d+)(\s.*)?$",
                   lambda x: (f"{x.group(1)}-{x.group(2)}  {x.group(4)}{x.group(5) or ''}"
                              if int(x.group(3)) == int(x.group(1)) - int(x.group(2)) else x.group(0)), l)
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            grupo, pos, nome, j, v, e, d, gp, gc, p = m.groups()
            if grupo and linhas:   # 1992: o grupo B começa logo depois do A
                res.append(linhas)
                linhas = []
            linhas.append({"posicao": int(pos) if pos else len(linhas) + 1, "nome": nome.strip(" ."), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p)})
        elif linhas and l.strip() and not re.match(r"^[-_=\s]+$", l):   # (" - - - -": a zona do play-off)
            res.append(linhas)
            linhas = []
    if linhas:
        res.append(linhas)
    return res


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da liga ou a da fase regular)."""
    tbs = tabelas_rsssf(t)
    return (tbs[0], pagina_rsssf(t)[1]) if tbs else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First Division, Birinci Divizion) e as barragens de
    acesso e rebaixamento ("relegation play-offs", "promotion")."""
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    # (o clube com os resultados anulados, fora da tabela: os jogos dele ficam na matriz, sem placar)
    cs = {x["clube"] for x in tb["ativos"]} | ({ANULADOS_CLUBE[t][0]} if t in ANULADOS_CLUBE else set())
    js = []
    for b in W["blocos"]:
        if not b["clubes"] <= cs:
            ocorr.append(f"matriz da Wikipédia com outros clubes, fora do pacote: {sorted(b['clubes'] - cs)}")
            continue
        for j in b["jogos"]:
            nota = j["nota"]
            obs = f"nota da matriz da Wikipédia: {nota}" if nota else None
            if j["wo"]:
                venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                obs = "; ".join(x for x in (f"W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+:-\" na matriz da "
                                            f"Wikipédia; o 3-0 é o placar do pacote para o W.O.)", obs) if x)
            if j.get("troca"):
                obs = "; ".join(x for x in (obs, j["troca"]) if x)
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                       "campo": (0, 0) if j["wo"] else None, "obs": obs, "nota_w": nota})
    for (t_, m, v), (venc, motivo) in PENALTI_VENCEDOR.items():   # vencedor dos pênaltis trocado na matriz (HUN1-012)
        cand = [j for j in js if t_ == t and (j["m"], j["v"]) == (m, v) and j["gm"] == j["gv"]]
        if t_ == t and len(cand) != 1:
            raise SystemExit(f"{t}: pênaltis sem o jogo: {m} x {v}")
        for j in cand:
            j["pen"], j["pen_venc"] = None, venc
            j["obs"] = "; ".join(x for x in (j["obs"], f"empate; {venc} venceu nos pênaltis: {motivo}") if x)
            ocorr.append(f"{m} x {v}: {venc} venceu nos pênaltis ({motivo})")
    for m, v, motivo in JOGOS_SEM_PONTOS.get(t, []):   # anulados e registrados 0-0 sem pontos, fora da matriz (HUN1-011)
        if any((j["m"], j["v"]) == (m, v) for j in js):
            raise SystemExit(f"{t}: o jogo anulado {m} x {v} já está na matriz")
        js.append({"m": m, "v": v, "nm": m, "nv": v, "gm": 0, "gv": 0, "fase": "Liga", "grupo": None, "rodada": None,
                   "data": None, "hora": None, "fonte": "magyarfutball", "fonte_id": None, "especial": "awd", "pen": None,
                   "campo": None, "obs": motivo})
        ocorr.append(f"{m} x {v}: a matriz da Wikipédia não tem o jogo; entra 0-0 decidido fora de campo, sem pontos ({motivo})")
    if t in VAGA_VENDIDA:   # os jogos do clube que vendeu a vaga, na matriz com o nome do comprador (D-70)
        comprador, vendedor, lista, motivo = VAGA_VENDIDA[t]
        for m, v, gm, gv, data, rodada in lista:
            alvo = (comprador if m == vendedor else m, comprador if v == vendedor else v, gm, gv)
            cand = [j for j in js if (j["m"], j["v"], j["gm"], j["gv"]) == alvo]
            if len(cand) != 1:
                raise SystemExit(f"{t}: jogo do {vendedor} sem um jogo só na matriz: {m} x {v} {gm}-{gv}")
            j = cand[0]
            j["m"], j["v"], j["data"], j["rodada"] = m, v, data, rodada
            j["fonte"] = "Wikipédia (matriz) + transfermarkt"
            j["obs"] = "; ".join(x for x in (j["obs"], motivo) if x)
        ocorr.append(f"os {len(lista)} jogos do {vendedor} (rodadas 1 a 17) estão na matriz com o nome do {comprador}: voltam ao "
                     f"{vendedor} (transfermarkt; D-70); a classificação fica com a linha oficial do {comprador}")
    if t in ANULADOS_CLUBE:   # resultados apagados: o jogo fica, sem placar (n/p), com o placar de campo na observação
        c, motivo = ANULADOS_CLUBE[t]
        anul = [j for j in js if c in (j["m"], j["v"])]
        for j in anul:
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}", j["obs"]) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        if not anul:   # (a matriz da Wikipédia não tem os jogos dele: os da RSSSF com o placar de campo e "annulled")
            for (m, v), (gm, gv, rod, data, nm, nv) in sorted(anulados_rsssf(t, c, cs).items()):
                j = {"m": m, "v": v, "nm": nm, "nv": nv, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                     "rodada": rod, "data": data, "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": "n/p",
                     "pen": None, "campo": None, "obs": f"jogo anulado ({gm}-{gv} em campo, pela RSSSF): {motivo}"}
                js.append(j)
                anul.append(j)
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992 e 1993: os
# grupos A e B da 1ª fase ("First round / Group A") e, depois, o grupo do título ("Championship round") e o de
# rebaixamento ("Relegation round"); 2002, 2010, 2011 e 2013 a 2016: a 1ª fase ("First round", "First stage", "Regular
# season") e os dois grupos finais
FASES_WIKI = [("group a", ("Primeira fase", "A")), ("group b", ("Primeira fase", "B")),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {
    # KAZ1-007 (26/12/2026): o transfermarkt (jogo a jogo, com a data) corrige 11 placares da matriz; com eles as tabelas
    # publicadas de 1996, 1999 e 2006 fecham (a matriz de 2006 troca as linhas de dois adversários do Okzhetpes e do Ordabasy)
    ("1996", "Zhiger (Shymkent)", "Zhetysu", 0, 0): (1, 1, "transfermarkt (28/06/1996)"),
    ("1996", "Okzhetpes", "Aktobe", 0, 3): (2, 2, "transfermarkt (18/07/1996)"),
    ("1996", "Zhiger (Shymkent)", "Kaisar", 0, 0): (1, 2, "transfermarkt (26/07/1996)"),
    ("1996", "Taraz", "Kaisar", 0, 1): (2, 0, "transfermarkt (31/08/1996)"),
    ("1996", "Okzhetpes", "Zhenis", 1, 2): (0, 3, "transfermarkt (24/09/1996, depois da desistência do Kokshe)"),
    ("1999", "Kairat", "Ordabasy", 2, 0): (3, 0, "transfermarkt (26/09/1999)"),
    ("1999", "Taraz", "Zhiger (Shymkent)", 5, 1): (1, 0, "transfermarkt (21/10/1999)"),
    ("2006", "Okzhetpes", "Kaisar", 1, 4): (2, 1, "transfermarkt (30/04/2006)"),
    ("2006", "Ordabasy", "Ekibastuz", 0, 0): (5, 1, "transfermarkt (14/05/2006) e RSSSF (kaz06.html)"),
    ("2006", "Ordabasy", "Shakhter Karagandy", 5, 1): (0, 0, "transfermarkt (13/10/2006)"),
    ("2006", "Okzhetpes", "Kairat", 2, 1): (1, 4, "transfermarkt (04/11/2006)"),
}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
# clube com os resultados anulados, nos anos da matriz (antes do ogol): temporada -> (clube, motivo e fonte)
ANULADOS_CLUBE: dict[str, tuple] = {
    # (KAZ1-020, 26/12/2026: a Wikipédia en não tem o Kokshetau, a ru tem os 26 participantes)
    "1993": ("Okzhetpes", "o Kokshetau desistiu depois da 8ª rodada e os resultados dele foram anulados (Wikipédia ru 1993: "
                          "\"Участниками чемпионата Казахстана 1993 года стали 26 клубов\"; \"«Кокшетау» (Кокшетау) — снялся "
                          "после 8-го тура, результаты проведённых им матчей были аннулированы\"; a Wikipédia en e a RSSSF o "
                          "deixam fora das tabelas)"),
    "2000": ("Ekibastuzets", "o Batyr desistiu depois de 15 jogos e os resultados dele foram anulados: os outros clubes têm 28 "
                             "jogos (RSSSF, kaz00.html: \"Batyr Ekibastuz 15 3 1 11 5-26 4 [#] Withdrew and relegated\"; a "
                             "Wikipédia o deixa fora da tabela e da matriz)"),
}
VAGA_VENDIDA: dict[str, tuple] = {}
# clube que desistiu no meio da temporada nos anos da matriz, com os jogos restantes dados por 0-3: temporada -> (clube, 1º
# dia sem jogo, motivo e fonte). Os 3-0 e 0-3 dele a partir desse dia (pela data do transfermarkt) ficam "awd"
WO_DESISTENTE: dict[str, tuple[str, str, str]] = {
    "1996": ("Okzhetpes", "1996-09-01", "o Kokshe desistiu depois da 19ª rodada e os 16 jogos restantes foram dados por 0-3 "
                                        "aos adversários (Wikipédia en, nota da matriz: \"As Kokshe withdrew after 18 games, "
                                        "the remaining 16 games were turned into a 0–3 win for the opponents\"; Wikipédia ru "
                                        "1996: \"снялась после 19-го тура\")"),
}
# temporadas com fases que só a matriz da Wikipédia separa (1992 e 1993, antes do ogol): a base é a matriz
# (2016: o calendário do ogol troca jogos entre a 1ª fase e os grupos finais, um Atyrau x Tobol e um Taraz x Aktobe, e a
# separação das fases não fecha com as tabelas: a base é a matriz, que fecha, com a data e a hora do ogol pelo par e
# pelo placar e a rodada da RSSSF)
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS) | {"2016"}
# (1992: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo final: RSSSF, kaz92.html, a tabela
# final do grupo A com 26 jogos = 12 do grupo da 1ª fase + 14 contra os do outro grupo)
LEVA_SO_DO_GRUPO: set = {"1992"}
# a classificação final com os números das tabelas publicadas da última fase (D-74): 1992, em que os grupos finais levam
# só os jogos da 1ª fase entre os clubes do grupo; 1993, em que os grupos finais recomeçam do zero (a RSSSF e a Wikipédia
# dão só os 22 e os 24 jogos deles)
ULTIMA_FASE: dict[str, tuple] = {"1992": ("Grupo do título", "Grupo de rebaixamento"),
                                 "1993": ("Grupo do título", "Grupo de rebaixamento")}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}
# tabela de uma fase que é a de partida, não a final: (temporada, trecho do título da seção)
TABELAS_FORA: set = set()


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not any(t_ == W["t"] and k in " / ".join(tb["caminho"] or []) for t_, k in TABELAS_FORA)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings|starting table", " / ".join(tb["caminho"] or []))]


def mata_mata_wiki(W: dict) -> list[tuple]:
    """Tabela de confrontos de colocação ("|1st place || Time 1 || 4–3 || Time 2 || 3–2 || 1–1"): [(posição, mandante
    do 1º jogo, visitante, gols, gols, gols, gols)]."""
    res = []
    for m in re.finditer(r"^\|\s*(\d+)(?:st|nd|rd|th) place\s*\|\|(.*)$", W["texto"], re.M):
        cel = [c.strip() for c in m.group(2).split("||")]
        alvos = [re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", c) for c in cel]
        pl = [re.match(r"^\s*(\d+)\s*[–-]\s*(\d+)", limpar(c)) for c in cel]
        if len(cel) < 5 or not alvos[0] or not alvos[2] or not pl[3] or not pl[4]:
            continue
        a = W["ident"](alvos[0].group(1), alvos[0].group(2) or alvos[0].group(1))
        b = W["ident"](alvos[2].group(1), alvos[2].group(2) or alvos[2].group(1))
        res.append((int(m.group(1)), a, b, int(pl[3].group(1)), int(pl[3].group(2)), int(pl[4].group(1)), int(pl[4].group(2))))
    return res


def liga_wiki_fases(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Temporada com grupos e fase final (1945/46: grupos Leste e Oeste, depois o grupo do título e o de rebaixamento;
    1970: grupos A e B e os confrontos de colocação entre as mesmas posições). Cada tabela, com a sua matriz, é uma fase."""
    etapas, jogos = [], []
    for tb in tabelas_liga(W):
        cam = " / ".join(tb["caminho"] or []).lower()
        fase, grupo = next((fg for k, fg in FASES_WIKI if k in cam), ("Liga", None))
        cs = {x["clube"] for x in tb["ativos"]}
        js = []
        for b in blocos_da(W, cs):
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None, "nota_w": j["nota"],
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
        for b in blocos_da(W, cs):
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if t in RETIRADO_WO and not fase.startswith("Grupo d"):
            # o clube retirado com os resultados anulados (linha sem os números): os adversários ganham por W.O. os jogos
            # que a matriz não tem (o vencedor pelas tabelas, em resolver_wo)
            tem_ = {(j["m"], j["v"]) for j in js}
            for x in tb["times"]:
                if x["clube"] in cs or x["clube"].startswith("?"):
                    continue
                for c in sorted(cs):
                    for m_, v_ in ((c, x["clube"]), (x["clube"], c)):
                        if (m_, v_) not in tem_:
                            js.append(wo_pendente({"m": m_, "v": v_, "nm": m_, "nv": v_, "nota": RETIRADO_WO[t]}, fase, grupo))
        if not js:   # (2005, grupo de rebaixamento: os jogos em "{{OneLegResult|time||placar|time}}", sem a matriz)
            txt_ = W["texto"]
            fim_ = re.search(r"\n==[^=]", txt_[tb["inicio"]:])
            trecho_ = txt_[tb["inicio"]:tb["inicio"] + fim_.start()] if fim_ else ""
            for a_, gm_, gv_, b_ in re.findall(r"\{\{\s*OneLegResult\s*\|\s*\[\[([^\]]+)\]\][^|]*\|\|\s*(\d+)\s*[–-]\s*(\d+)\s*"
                                               r"\|\s*\[\[([^\]]+)\]\]", trecho_, flags=re.I):
                (am, nm_), (av, nv_) = (a_.split("|") + [a_])[:2], (b_.split("|") + [b_])[:2]
                js.append({"m": W["ident"](am, nm_), "v": W["ident"](av, nv_), "nm": nm_, "nv": nv_, "gm": int(gm_),
                           "gv": int(gv_), "fase": fase, "grupo": grupo, "rodada": None, "data": None, "hora": None,
                           "fonte": "Wikipédia (resultados)", "fonte_id": None, "especial": None, "pen": None,
                           "campo": None, "obs": None})
            if js:
                ocorr.append(f"{len(js)} jogos da fase {fase} pelos resultados da Wikipédia (\"OneLegResult\"), sem a matriz")
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] in ("Primeira fase", "Fase regular") and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO or (t, fase) in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith(("Grupo d", "Grupo i")) else []
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": not js})
        jogos += js
    # os dois placares da tabela de confrontos estão do ponto de vista do time 1 (MTK 2-6 Honvéd = 1-3 e 1-3): o 2º jogo, no
    # campo do time 2, é h2-h1 (HUN1-016); as datas da final, pelas fichas do artigo
    for pos, a, b, g1, g2, h1, h2 in mata_mata_wiki(W):
        fase = "Final" if pos == 1 else "Play-off de colocação"
        for m, v, gm, gv, k in ((a, b, g1, g2, 1), (b, a, h2, h1, 2)):
            jogos.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase,
                          "grupo": None if pos == 1 else f"{pos}º lugar", "rodada": None,
                          "data": DATAS_FINAL.get(t, ("", ""))[k - 1] or None if pos == 1 else None, "hora": None,
                          "fonte": "Wikipédia (confrontos)", "fonte_id": None, "especial": None, "pen": None,
                          "obs": f"{'final' if pos == 1 else f'disputa do {pos}º lugar'}, {k}º jogo"})
    if t in FINAL_GRUPOS:
        # 1993: semifinais (1º de um grupo x 2º do outro) e final em jogo único, pelas fichas da Wikipédia (seção
        # "Championship play-offs"); empate, pênaltis. Data e hora do ogol depois, pelo par e pelo placar
        txt = W["texto"]
        i = txt.find("==Championship play-offs==")
        sec = txt[i:txt.find("\n==Season statistics", i)] if i >= 0 else ""
        decisoes = {"Semifinal": [], "Final": []}
        for sub in re.split(r"\n===\s*", sec)[1:]:
            fase = "Final" if sub.lower().startswith("final") else "Semifinal"
            for fb in re.findall(r"\{\{\s*football box(.*?)\n\}\}", sub, flags=re.S | re.I):
                campo = dict((k.strip(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([a-z0-9_]+)\s*=([^\n]*)", fb))
                a_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team1", ""))
                b_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team2", ""))
                pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
                if not (a_ and b_ and pl):
                    raise SystemExit(f"{t}: ficha da fase final sem times ou placar: {campo}")
                a, b = W["ident"](a_.group(1), a_.group(2) or a_.group(1)), W["ident"](b_.group(1), b_.group(2) or b_.group(1))
                gm, gv = int(pl.group(1)), int(pl.group(2))
                pk = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("penaltyscore", ""))
                pen = (int(pk.group(1)), int(pk.group(2))) if pk else None
                if gm == gv and not pen:
                    raise SystemExit(f"{t}: jogo da fase final empatado sem pênaltis: {a} x {b}")
                venc = (a if gm > gv else b) if gm != gv else (a if pen[0] > pen[1] else b)
                data = None
                try:
                    data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
                except ValueError:
                    pass
                obs = "jogo único" + ("; prorrogação" if campo.get("aet", "").lower() == "yes" else "")
                jogos.append({"m": a, "v": b, "nm": a_.group(2) or a_.group(1), "nv": b_.group(2) or b_.group(1), "gm": gm, "gv": gv,
                              "fase": fase, "grupo": None, "rodada": None, "data": data, "hora": None,
                              "fonte": "Wikipédia (fichas)", "fonte_id": None, "especial": None, "pen": pen,
                              "pen_venc": venc if pen else None, "obs": obs})
                decisoes[fase].append((venc, b if venc == a else a))
        if len(decisoes["Final"]) != 1 or len(decisoes["Semifinal"]) != 2:
            raise SystemExit(f"{t}: fase final sem as duas semifinais e a final: {decisoes}")
        campeao, vice = decisoes["Final"][0]
        semi = [p for _, p in decisoes["Semifinal"]]
        pos_tb = {x_["clube"]: x_ for e in etapas for x_ in e["tb"]["ativos"]}

        def chave(c):
            x_ = pos_tb[c]
            return (x_["posicao"], -pub_wiki(x_, pts)[6], -(pub_wiki(x_, pts)[4] - pub_wiki(x_, pts)[5]))
        topo = [campeao, vice] + sorted(semi, key=chave)
        ordem = topo + sorted((c for c in pos_tb if c not in topo), key=chave)
        fonte_ordem = ("Wikipédia (o campeão e o vice pela final, os eliminados nas semifinais em 3º e 4º; os outros pela "
                       "posição no grupo, depois pontos e saldo)")
        formato = (f"dois grupos (turno e returno); semifinais entre os dois primeiros de cada grupo e final, em jogo único "
                   "(empate, pênaltis); os números da classificação são os dos grupos")
        return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
                "numeros": None, "ogol": False}
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo intermediário", "Grupo de rebaixamento")
                 for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem = list(dict.fromkeys(ordem + [x["clube"] for e in etapas for x in e["tb"]["ativos"]]))
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    formato = "fase regular; depois, o grupo do título e o de rebaixamento em turno e returno"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# 1993/94 a 1995/96: a 1ª divisão em duas ligas de 10 (IA e IB), cada uma em turno e returno no outono e de novo na
# primavera; os 4 últimos da IA e os 4 primeiros da IB trocam de liga no inverno, e a primavera começa com pontos de bônus
# pelo outono. 1996/97 e 1997/98: IA e IB de 12, em três turnos. As duas ligas são a 1ª divisão (a IB abaixo da IA)
IA_IB: set = set()   # (sem uso no kaz-1: o formato IA/IB da srb-1)
# (1993/94: as tabelas da primavera da Wikipédia vêm sem o bônus; a "Final table" dela e a RSSSF o trazem)
BONUS_DA_FINAL: set = set()


def liga_ia_ib(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Uma etapa por tabela da IA e da IB: outono (Primeira fase) e primavera (Segunda fase) até 1995/96; depois, a liga
    (Liga) com as duas. Os jogos de cada etapa: as matrizes da mesma seção. A classificação: a IA e depois a IB da última
    fase; os pontos oficiais são os da tabela da primavera (com o bônus do outono)."""
    final = next((tb for tb in W["tbs"] if "Final table" in (tb["caminho"] or [])), None)
    bonus_f = {x["clube"]: x["ajuste"] or 0 for x in final["ativos"]} if final and t in BONUS_DA_FINAL else {}
    etapas, jogos = [], []
    for tb in W["tbs"]:
        cam = tb["caminho"] or []
        liga = next((g for g in ("IA", "IB") if f"{g} league" in cam), None)
        if not liga or not tb["ativos"]:
            continue
        fase = "Primeira fase" if "Autumn" in cam else "Segunda fase" if "Spring" in cam else "Liga"
        grupo = f"Liga {liga}"
        if fase == "Segunda fase" and bonus_f:
            # (e na ordem dos pontos da primavera, sem o bônus: a ordem oficial é a da "Final table", como a da RSSSF)
            for x in tb["ativos"]:
                x["ajuste"] = bonus_f.get(x["clube"], 0)
            ordem_f = [x["clube"] for x in final["ativos"]]
            tb["ativos"].sort(key=lambda x: ordem_f.index(x["clube"]))
            for k, x in enumerate(tb["ativos"], 1):
                x["posicao"] = k
        prefixo = cam[:-1]   # ["Autumn", "IA league"]: as matrizes da mesma seção
        js = []
        for b in W["blocos"]:
            if (b["caminho"] or [])[:len(prefixo)] != prefixo:
                continue
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if not js:
            ocorr.append(f"tabela da {grupo} ({fase.lower()}) sem a matriz da Wikipédia")
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": not js,
                       "oficial": fase != "Primeira fase"})
        jogos += js
    ultima = "Segunda fase" if any(e["fase"] == "Segunda fase" for e in etapas) else "Liga"
    if bonus_f:
        ocorr.append("as tabelas da primavera da Wikipédia vêm sem os pontos de bônus do outono e na ordem dos pontos da "
                     "primavera; o bônus e a ordem oficial são os da \"Final table\" do artigo, como na RSSSF (\"Bonus "
                     "Points from fall\")")
    ordem = [x["clube"] for g in ("Liga IA", "Liga IB") for e in etapas if (e["fase"], e["grupo"]) == (ultima, g)
             for x in e["tb"]["ativos"]]
    if ultima == "Segunda fase":
        formato = ("a 1ª divisão em duas ligas de 10 (IA e IB): no outono, turno e returno em cada uma; no inverno, os 4 "
                   "últimos da IA descem para a IB e os 4 primeiros da IB sobem; na primavera, turno e returno de novo, com "
                   "pontos de bônus pelo outono; o campeão é o 1º da IA da primavera")
        fonte_ordem = ("Wikipédia (a IA da primavera e depois a IB; os números somam o outono e a primavera, os pontos são "
                       "os oficiais da primavera, com o bônus)")
    else:
        formato = ("a 1ª divisão em duas ligas de 12 (IA e IB), em três turnos (33 jogos); o campeão é o 1º da IA; os "
                   "últimos da IA e os primeiros da IB trocam de liga para a temporada seguinte")
        fonte_ordem = "Wikipédia (a IA e depois a IB)"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas; o ogol não tem os jogos):
# temporada -> (clube, motivo e fonte)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {
    "2020": ("Irtysh Pavlodar", "o Ertis desistiu depois de 2 jogos (1 empate e 1 derrota) e os resultados dele foram anulados "
                                "(RSSSF, kaz2020.html: \"Yertis Pavlodar withdrew; all results annulled\"; os 2 jogos, "
                                "Qaysar 1-0 Yertis e Yertis 1-1 Qiziljar, ficam fora do pacote)"),
}
# clube excluído no meio da temporada, com os jogos depois de uma rodada anulados: temporada -> (clube, última rodada que
# vale, motivo e fonte). Os jogos dele depois dela ficam sem placar (n/p) e os que só a matriz tem não entram
EXCLUIDO_APOS: dict[str, tuple[str, int, str]] = {}
RETIRADO_WO: dict[str, str] = {}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|declared invalid|official (?:home|away) win|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused")


def wo_pendente(v: dict, fase: str, grupo) -> dict:
    """Jogo da matriz com a célula "–" e a nota de resultado dado fora de campo: sem placar até resolver_wo."""
    return {"m": v["m"], "v": v["v"], "nm": v["nm"], "nv": v["nv"], "gm": None, "gv": None, "fase": fase, "grupo": grupo,
            "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": "awd",
            "pen": None, "campo": None, "obs": f"nota da matriz da Wikipédia: {v['nota']}", "wo_incerto": True}


def resolver_wo(e: dict, pts, ocorr: list[str]) -> None:
    """O vencedor dos W.O. sem placar da matriz, pelas tabelas publicadas (a da Wikipédia e a da RSSSF, quando casou):
    o clube que ainda precisa de uma vitória contra o que ainda precisa de uma derrota. Fica o 3-0 (ou 0-3) sem os gols,
    como os outros W.O.; os que não dá para decidir ficam sem placar (n/p)."""
    pend = [j for j in e["jogos"] if j.get("wo_incerto")]
    if not pend:
        return
    pub = {x["clube"]: pub_wiki(x, pts) for x in e["tb"]["ativos"]}
    base = e["base"] if e.get("base") else []
    mudou = True
    while mudou and pend:
        mudou = False
        calc = calcular([j for j in base + e["jogos"] if not j.get("wo_incerto")], pts)
        falta_v = {c: pub[c][1] - calc[c][1] for c in pub}
        # (o clube retirado, fora da tabela, perde todos)
        falta_d = defaultdict(lambda: 99, {c: pub[c][3] - calc[c][3] for c in pub})
        for j in list(pend):
            a, b = j["m"], j["v"]
            ga = falta_v.get(a, 0) > 0 and falta_d[b] > 0
            gb = falta_v.get(b, 0) > 0 and falta_d[a] > 0
            dois = not ga and not gb and a in pub and b in pub and falta_d[a] > 0 and falta_d[b] > 0
            if ga == gb and not dois:
                continue
            if dois:
                j.update(gm=None, gv=None, dois=True)
                j["obs"] += "; derrota para os dois (pelas tabelas da Wikipédia e da RSSSF)"
            else:
                venc = a if ga else b
                j["gm"], j["gv"] = (3, 0) if ga else (0, 3)
                j["campo"] = (0, 0)
                j["obs"] += (f"; W.O.: vitória dada ao {venc}, pelas tabelas da Wikipédia e da RSSSF (sem os gols; o 3-0 é o "
                             f"placar do pacote para o W.O.)")
            j.pop("wo_incerto")
            pend.remove(j)
            mudou = True
            break
    for j in pend:
        j.pop("wo_incerto")
        j["especial"] = "n/p"
        j["obs"] += "; o vencedor não sai das tabelas: fica sem placar"
    n_ok = sum(1 for j in e["jogos"] if j["fonte"] == "Wikipédia (matriz)" and "W.O.: vitória dada" in (j["obs"] or ""))
    ocorr.append(f"{n_ok + len(pend)} W.O. sem placar na matriz da Wikipédia (\"–\", com a nota de resultado dado fora "
                 f"de campo): {n_ok} com o vencedor pelas tabelas" + (f", {len(pend)} sem decidir (n/p)" if pend else ""))


def wo_nota_matriz(etapas: list[dict], pts, ocorr: list[str]) -> None:
    """W.O. pela nota da matriz da Wikipédia nos anos antes do ogol (parecer de 26/12/2026, item 4; fora_de_campo.ler):
    "Match awarded.", "... turned into a 0–3 win for the opponents" ficavam só na observação. Com o 3-0 (ou 0-3) na célula:
    "awd", com o placar da célula (as tabelas contam esses gols). Com o placar de campo na célula ("declared as a
    regulation win for X, but no goals", 1992): o vencedor e os gols pelas tabelas publicadas (o 3-0 ou o 0-3 sem gols nas
    tabelas), só quando fecha melhor com elas; senão fica o jogo, com a ocorrência."""
    n_ok, n_campo = 0, []
    for e in etapas:
        if e["sem_jogos"]:
            continue
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e.get("rs"):
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

        def dist(cs_):
            c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
            return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
        for j in e["jogos"]:
            r = fora_de_campo.ler(j.get("nota_w"))
            if not r or r["tipo"] != "awd" or j["especial"] or j["gm"] is None:
                continue
            if (j["gm"], j["gv"]) in ((3, 0), (0, 3)):
                venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                j["especial"] = "awd"
                j["obs"] = "; ".join(x for x in (j["obs"], fora_de_campo.observacao(r, vencedor=venc)) if x)
                n_ok += 1
                continue
            antes, velho = dist((j["m"], j["v"])), (j["gm"], j["gv"])
            melhor = None
            for gm, gv in ((3, 0), (0, 3)):
                j["gm"], j["gv"], j["campo"] = gm, gv, (0, 0)
                d = dist((j["m"], j["v"]))
                if d < antes and (melhor is None or d < melhor[0]):
                    melhor = (d, gm, gv)
            if melhor:
                j["gm"], j["gv"], j["especial"] = melhor[1], melhor[2], "awd"
                venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                r_ = dict(r, placar_campo=r["placar_campo"] or velho)
                j["obs"] = "; ".join(x for x in (j["obs"], fora_de_campo.observacao(r_, vencedor=venc)
                                                 + ", sem gols nas tabelas (o vencedor pelas tabelas publicadas)") if x)
                n_campo.append(f"{j['m']} x {j['v']}: fica {j['gm']}-{j['gv']} (W.O. pela nota da matriz, sem gols nas "
                               f"tabelas); em campo {velho[0]}-{velho[1]}")
            else:
                j["gm"], j["gv"], j["campo"] = velho[0], velho[1], None
                n_campo.append(f"{j['m']} {velho[0]}-{velho[1]} {j['v']}: a nota da matriz diz W.O., mas as tabelas contam o "
                               f"placar de campo: fica o jogo")
    if n_ok or n_campo:
        ocorr.append(f"W.O. pela nota da matriz da Wikipédia (\"Match awarded.\" e outras; fora_de_campo): {n_ok} jogos com o "
                     f"3-0 da célula" + (f"; {'; '.join(n_campo)}" if n_campo else ""))


def wo_desistente(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Os jogos dados por 0-3 do clube que desistiu no meio da temporada (WO_DESISTENTE), pela data (do transfermarkt)."""
    if t not in WO_DESISTENTE:
        return
    c, dia, motivo = WO_DESISTENTE[t]
    n, fica = 0, []
    for j in jogos:
        d = j.get("data_tm_x") or j["data"]
        if c not in (j["m"], j["v"]) or not d or d < dia or j["gm"] is None:
            continue
        venc = j["v"] if j["m"] == c else j["m"]
        oficial = (0, 3) if j["m"] == c else (3, 0)
        if (j["gm"], j["gv"]) != oficial:
            fica.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']} ({d})")
            continue
        # (não houve jogo: a data do transfermarkt é a marcada, e vários caem no mesmo dia; fica na observação)
        obs_ = [y for y in (j["obs"] or "").split("; ")
                if y and y not in ("data do transfermarkt (as outras fontes não dão o dia)",
                                   "sem data: a do transfermarkt dá a um clube dois jogos no mesmo dia")]
        if j["especial"] != "awd":
            obs_.append(f"W.O.: vitória dada ao {venc}: {motivo}")
            n += 1
        obs_.append(f"não houve jogo: o transfermarkt o põe em {date.fromisoformat(d):%d/%m/%Y} (a data marcada)")
        j["especial"], j["obs"], j["data"], j["data_tm"] = "awd", "; ".join(obs_), None, False
        j["fonte"] = j["fonte"].replace(" + transfermarkt", "")
    ocorr.append(f"{n} jogos do {c} depois da desistência marcados como W.O. (awd; sem data, a do transfermarkt na "
                 f"observação): {motivo}"
                 + (f"; fica com o placar da matriz, que as tabelas contam: {', '.join(fica)}" if fica else ""))


def marca_matriz(j: dict, w: dict) -> None:
    """Jogo que entra pela matriz da Wikipédia: a nota dela na observação; W.O. ("+:-", sem os gols nas tabelas) e
    resultado dado fora de campo (pela nota) com a marca "awd"."""
    if w.get("nota"):
        j["obs"] = "; ".join(x for x in (j["obs"], f"nota da matriz da Wikipédia: {w['nota']}") if x)
    if w.get("wo"):
        j["especial"], j["campo"] = "awd", (0, 0)
        venc = j["m"] if j["gm"] > j["gv"] else j["v"]
        j["obs"] += f"; W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+/-\" na matriz; o 3-0 é o placar do pacote)"
    elif w.get("nota") and FORA_DE_CAMPO.search(w["nota"]):
        j["especial"] = "awd"


def caiu_marca(x: dict) -> bool:
    """A marca de rebaixado na tabela da Wikipédia: "R", "REL" ou junto com outra ("R,X" = caiu e desistiu: 2017/18)."""
    return bool({s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"}) or x["resultado"] in ("R", "REL")


def blocos_da(W: dict, cs: set) -> list[dict]:
    """Blocos da matriz de uma fase: todos com os clubes dela (a liga de 10 tem dois, rodadas 1-18 e 19-36); aceita um clube
    a menos (clube excluído no meio da temporada só está no primeiro)."""
    return [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]


def separar(jogos: list[dict], so: set) -> tuple[list[dict], list[dict]]:
    """Fase regular (o primeiro jogo de cada par mandante x visitante, pela data, entre os clubes de `so`) e o resto."""
    vistos, regular, resto = set(), [], []
    for j in sorted(jogos, key=lambda j: (j["data"] or "9999", j["rodada"] or 0)):
        if (j["m"], j["v"]) in vistos or not {j["m"], j["v"]} <= so:
            resto.append(j)
        else:
            vistos.add((j["m"], j["v"]))
            regular.append(j)
    return regular, resto


def liga_ogol(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> dict:
    tbs = [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)]
    sem_cadastro(t, tbs)
    cs_reg = {c for j in jogos if j["regular"] for c in (j["m"], j["v"])}
    maior = max(tbs, key=lambda tb: (len({x["clube"] for x in tb["ativos"]} & cs_reg), len(tb["ativos"])))
    liga = {x["clube"] for x in maior["ativos"]}
    if t in EXCLUIDO_APOS:
        ex_c, ex_r, ex_m = EXCLUIDO_APOS[t]
        ex_js = [j for j in jogos if ex_c in (j["m"], j["v"]) and (j["rodada"] or 99) > ex_r and j["gm"] is not None]
        for j in ex_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {ex_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        ocorr.append(f"{len(ex_js)} jogos do {ex_c} depois da {ex_r}ª rodada anulados (n/p, sem placar; o de campo na "
                     f"observação): {ex_m}")
    if t in ANULADOS_OGOL:
        an_c, an_m = ANULADOS_OGOL[t]
        an_js = [j for j in jogos if an_c in (j["m"], j["v"]) and {j["m"], j["v"]} - {an_c} <= liga]
        # (no ogol, os jogos dele vêm todos como "ANU", sem placar, até os que não houve depois da exclusão: ficam os que a
        # RSSSF dá com o placar de campo "[annulled]", com esse placar na observação; os outros saem)
        rs_an = anulados_rsssf(t, an_c, liga | {an_c})
        for j in list(an_js):
            if j["gm"] is None:
                fs = rs_an.pop((j["m"], j["v"]), None)
                if fs is None:
                    an_js.remove(j)
                    jogos.remove(j)
                    ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): \"{j['ogol']['resultado']}\" no ogol, sem o jogo "
                                 f"anulado na RSSSF (não houve: depois da saída do {an_c}): fora do pacote")
                    continue
                j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({fs[0]}-{fs[1]} em campo, pela RSSSF; no ogol, "
                                                 f"\"{j['ogol']['resultado']}\" sem placar): {an_m}") if x)
            else:
                j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        if rs_an and t not in ANU_FORA:
            ocorr.append(f"jogos anulados do {an_c} na RSSSF sem o jogo no ogol: {sorted(rs_an)}")
        liga = liga | {an_c}
        ocorr.append(f"{len(an_js)} jogos do {an_c} anulados (n/p, sem placar; o de campo na observação): {an_m}" if an_js else
                     f"{an_c}: {an_m}; o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números")
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    if fixos and t in PLAYOFF_EUROPA:   # o play-off pela vaga na Liga Europa (2019/20): fora do campeonato
        ocorr.append(f"{len(fixos)} jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora "
                     f"do pacote: " + "; ".join(f"{j['m']} x {j['v']} ({j['data']})" for j in fixos))
        jogos = [j for j in jogos if j not in fixos]
        fixos = []
    for j in fixos:
        j["fase"] = j["fase_fixa"]
    base_js = [j for j in jogos if not j.get("fase_fixa")]
    grupos_tb = [tb for tb in tbs if tb is not maior and {x["clube"] for x in tb["ativos"]} < liga]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": base_js, "base": [], "sem_jogos": False}
        formato = "pontos corridos (turno e returno)"
        if fixos:
            formato += "; desempate em jogo extra"
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": formato,
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": True}
    regular, resto = separar([j for j in base_js if j["regular"]], liga)
    resto += [j for j in base_js if not j["regular"]]
    for j in regular:
        j["fase"] = "Fase regular"
    etapas = [{"fase": "Fase regular", "grupo": None, "tb": maior, "rs": None, "jogos": regular, "base": [],
               "sem_jogos": False}]
    ordem_reg = [x["clube"] for x in maior["ativos"]]
    if t in TRIANGULAR:
        nomes = ["Desempate da final"]
    else:
        nomes = ["Grupo do título", "Grupo de rebaixamento"]
    grupos_tb.sort(key=lambda tb: min(ordem_reg.index(x["clube"]) for x in tb["ativos"]))
    sobra = list(resto)
    for tb, fase in zip(grupos_tb, nomes):
        cs = {x["clube"] for x in tb["ativos"]}
        cand = [j for j in sobra if {j["m"], j["v"]} <= cs]
        js, _ = separar(cand, cs)
        sobra = [j for j in sobra if j not in js]
        for j in js:
            j["fase"] = fase
        # (2009/10: os grupos finais levam só os jogos da fase regular entre os clubes do mesmo grupo)
        base = [j for j in regular if ({j["m"], j["v"]} <= cs if t in LEVA_SO_DO_GRUPO or (t, fase) in LEVA_SO_DO_GRUPO else (j["m"] in cs or j["v"] in cs))]
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    if sobra:   # jogos entre clubes da 1ª no grupo de acesso e rebaixamento com a 2ª divisão (fora do escopo)
        ocorr.append(f"{len(sobra)} jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de "
                     f"acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: {sobra[0]['m']} x {sobra[0]['v']} "
                     f"({sobra[0]['data']})")
        jogos = [j for j in jogos if j not in sobra]
    ordem = [x["clube"] for nome in nomes for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
    ordem += [c for c in ordem_reg if c not in ordem]
    if t in TRIANGULAR:
        formato = "pontos corridos (turno e returno); três clubes empatados no 1º lugar decidiram o título num triangular"
    elif len(grupos_tb) == 2:   # 2006/07 e desde 2015/16: o grupo do título e o de rebaixamento
        turno = "turno e returno" if len(grupos_tb[0]["ativos"]) <= 6 else "turno único"
        formato = (f"fase regular em turno e returno; depois, o grupo do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"de rebaixamento ({len(grupos_tb[1]['ativos'])} clubes) em {turno}, "
                   + ("com a metade dos pontos da fase regular (arredondada para cima)" if t in METADE else
                      "com os pontos da fase regular"))
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ datas pelo transfermarkt (itens 5 e 8 do parecer)
def tm_calendario(t: str) -> list[dict]:
    """O calendário da temporada no transfermarkt (baixar.py tm): [{id, data, gm, gv, m, v, rodada}]."""
    arq = DADOS / "transfermarkt" / f"kaz1_{t}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


def datas_rsssf_par(t: str, cs: set) -> dict[tuple, str]:
    """A data própria de cada jogo nas rodadas da RSSSF (o colchete do jogo, ou o da rodada quando é um dia só), pelo par e
    pelo placar: {(mandante, visitante, gols, gols): data}, só os pares com um jogo de cada placar."""
    res = defaultdict(list)
    for r in rodadas_rsssf(t):
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) == 1 and len(b) == 1 and r["data"]:
            res[(a.pop(), b.pop(), r["gm"], r["gv"])].append(r["data"])
    return {k: v[0] for k, v in res.items() if len(v) == 1}


def datas_fontes(t: str, jogos: list[dict], etapas: list[dict], nomes, ocorr: list[str]) -> None:
    """O transfermarkt (KAZ1-017, KAZ1-014; parecer de 26/12/2026, itens 5 e 8), casado jogo a jogo pelo par e pelo placar
    (transfermarkt.casar; os nomes pelo cadastro e, no que sobrar, pelos jogos: votar_nomes):
    - no jogo sem data (antes do ogol: a matriz da Wikipédia sem a rodada da RSSSF), a data do transfermarkt;
    - no jogo com a data do ogol, a data das duas outras fontes quando o transfermarkt e a RSSSF concordam num dia diferente
      (datas.data_por_fontes: o ogol dá a data da rodada nos jogos adiados ou antecipados); a hora do ogol sai;
    - nos jogos com a data da RSSSF (antes do ogol), a do transfermarkt diferente só vai para a contagem.
    O mando invertido do transfermarkt não muda nada (fica o da matriz e da RSSSF) e não dá a data."""
    cal = tm_calendario(t)
    if not cal:
        return
    liga = [j for j in jogos if j["gm"] is not None and j["fase"] not in ("Desempate", "Desempate da final")]
    cs = {c for j in liga for c in (j["m"], j["v"])}
    votos = transfermarkt.votar_nomes(cal, liga)
    mapa, conflito = {}, []
    for n in sorted({x["m"] for x in cal} | {x["v"] for x in cal}):
        c, v_ = clubes.esd(n, t), votos.get(n, (None,))[0]
        if c in cs and v_ in cs and v_ != c:
            conflito.append(f"{n} (cadastro {c}, jogos {v_})")
        mapa[n] = c if c in cs else v_ if v_ in cs else None
    dup = Counter(c for c in mapa.values() if c)
    for n, c in list(mapa.items()):
        if c and dup[c] > 1:   # (dois nomes do transfermarkt no mesmo clube: nenhum vale)
            mapa[n] = None
    sem = sorted(n for n, c in mapa.items() if c is None)
    rs_par = datas_rsssf_par(t, cs) if pagina_rsssf(t) else {}
    como = Counter()
    novas, trocadas, difs = [], [], []
    for j, x, k in transfermarkt.casar(cal, liga, mapa.get):
        como[k] += 1
        if k != "par e placar" or not x["data"]:
            continue
        j["data_tm_x"] = x["data"]
        nomes[j["m"]][f"transfermarkt:{x['m']}"].add(t)
        nomes[j["v"]][f"transfermarkt:{x['v']}"].add(t)
        if not j["data"]:
            j["data"], j["data_tm"] = x["data"], True
            j["fonte"] = f"{j['fonte']} + transfermarkt"
            j["obs"] = "; ".join(y for y in (j["obs"], "data do transfermarkt (as outras fontes não dão o dia)") if y)
            novas.append(j)
        elif "ogol" in (j["fonte"] or "") or j.get("data_ogol_m"):
            d, f, nota = datas_comum.data_por_fontes({"ogol": j["data"], "tm": x["data"],
                                                      "rsssf": rs_par.get((j["m"], j["v"], j["gm"], j["gv"]))})
            if d != j["data"]:
                trocadas.append(f"{j['m']} x {j['v']}: {j['data']} -> {d}")
                j["data"], j["hora"] = d, None
                j["fonte"] = f"{j['fonte']} + transfermarkt"
                j["obs"] = "; ".join(y for y in (j["obs"], f"{nota}; sem a hora do ogol") if y)
        elif x["data"] != j["data"]:
            difs.append(f"{j['m']} x {j['v']} (RSSSF {j['data']}, transfermarkt {x['data']})")
    # a data do transfermarkt que dá a um clube dois jogos no mesmo dia sai
    dia = defaultdict(list)
    for j in jogos:
        if j["data"]:
            for c in (j["m"], j["v"]):
                dia[(c, j["data"])].append(j)
    tiradas = []
    for js in dia.values():
        for j in js:
            if len(js) > 1 and j.get("data_tm") and j in novas:
                tiradas.append(f"{j['m']} x {j['v']} ({j['data']})")
                novas.remove(j)
                j["data"], j["data_tm"] = None, False
                j["fonte"] = j["fonte"].replace(" + transfermarkt", "")
                j["obs"] = "; ".join(y for y in (j["obs"].replace("data do transfermarkt (as outras fontes não dão o dia)",
                                                                  "").strip("; "),
                                                 "sem data: a do transfermarkt dá a um clube dois jogos no mesmo dia") if y)
    ocorr.append(f"transfermarkt (calendário, {len(cal)} jogos): " + ", ".join(f"{v} {k}" for k, v in como.most_common())
                 + f"; {len(novas)} datas novas nos jogos sem data" + (f"; {len(trocadas)} datas do ogol trocadas pela do "
                                                                     f"transfermarkt e da RSSSF, de acordo: "
                                                                     f"{'; '.join(trocadas)}" if trocadas else "")
                 + (f"; {len(difs)} datas da RSSSF diferentes da do transfermarkt (fica a da RSSSF; ex.: {difs[0]})"
                    if difs else "")
                 + (f"; {len(tiradas)} datas do transfermarkt fora (dois jogos no mesmo dia): {', '.join(tiradas)}"
                    if tiradas else "")
                 + (f"; nomes sem clube: {', '.join(sem)}" if sem else "")
                 + (f"; nomes com o cadastro e os jogos em desacordo: {', '.join(conflito)}" if conflito else ""))


# ------------------------------------------------------------------ ordem oficial nos empates (item 2 do parecer)
def ordem_oficial_empates(t: str, ordem: list[str], etapas: list[dict], jogos: list[dict], pts, ru_t: list,
                          ocorr: list[str]) -> dict[str, str]:
    """A ordem dos clubes empatados em pontos (na mesma fase final) pela RSSSF e pela Wikipédia ru quando as duas concordam
    e a Wikipédia en dá outra (ordem.ordem_oficial; URS1-003, KAZ1-001, KAZ1-002). A trava "pontos fora de ordem" do
    testar_carga não vê o empate; aqui, só os empates. Os clubes de um jogo de desempate (o jogo de ouro) ficam pela ordem
    do jogo. Muda `ordem` no lugar e devolve a observação de cada clube que mudou de lugar."""
    nota = {}
    desempate = {c for j in jogos if j["fase"].startswith("Desempate") for c in (j["m"], j["v"])}
    linhas = []
    for e in etapas:
        for x in e["tb"]["ativos"]:
            q = pub_wiki(x, pts)
            linhas.append({"temporada": t, "clube": x["clube"], "vitorias": q[1], "empates": q[2], "derrotas": q[3],
                           "gols_pro": q[4], "gols_contra": q[5]})
    mapa = wiki_ru.casar_por_numeros({t: ru_t}, linhas) if ru_t else {}
    finais = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
    for e in finais:
        cs = [x["clube"] for x in e["tb"]["ativos"]]
        if len(cs) < 2:
            continue
        pt = {x["clube"]: PONTOS_OFICIAIS.get((t, x["clube"]), (pub_wiki(x, pts)[6],))[0] for x in e["tb"]["ativos"]}
        sub = [c for c in ordem if c in pt]
        rs_o = [x["clube"] for x in e["rs"]] if e.get("rs") else None
        ru_o = None
        for tb in ru_t:
            ks = [mapa.get(r["alvo"]) for r in tb]
            if len(ks) == len(cs) and set(ks) == set(cs):
                ru_o = ks
                break
        grupos, g = [], []
        for c in sub:
            if g and pt[c] != pt[g[-1]]:
                grupos.append(g)
                g = []
            g.append(c)
        grupos.append(g)
        for g in grupos:
            if len(g) < 2 or set(g) & desempate:
                continue
            rs_g = [c for c in rs_o if c in g] if rs_o and set(g) <= set(rs_o) else None
            ru_g = [c for c in ru_o if c in g] if ru_o and set(g) <= set(ru_o) else None
            if not rs_g and not ru_g:
                continue
            r = ordem_comum.ordem_oficial(g, rs_g, ru_g)
            if r["conflito"]:
                ocorr.append(f"empate em {pt[g[0]]} pontos ({', '.join(g)}): {r['nota']}; fica a ordem da Wikipédia en")
                continue
            if r["ordem"] == g:
                continue
            antes = {c: ordem.index(c) + 1 for c in g}
            for i_, c in zip(sorted(ordem.index(c) for c in g), r["ordem"]):
                ordem[i_] = c
            fontes = " e da ".join(r["fonte"].split(" + "))
            txt_en = ", ".join(f"o {c} em {antes[c]}º" for c in g)
            for c in g:
                if ordem.index(c) + 1 != antes[c]:
                    nota[c] = (f"{ordem.index(c) + 1}º pela ordem da {fontes} (empate em {pt[c]} pontos); a Wikipédia en dá "
                               f"{txt_en}")
            ocorr.append(f"empate em {pt[g[0]]} pontos: a ordem da {fontes} ({', '.join(r['ordem'])}); a Wikipédia en dá "
                         f"{txt_en}")
    return nota


# ------------------------------------------------------------------ artilheiros
_CIR = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
                ["a", "b", "v", "g", "d", "e", "e", "zh", "z", "i", "y", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u",
                 "f", "kh", "ts", "ch", "sh", "shch", "", "y", "", "e", "yu", "ya"]))


def _latino(s: str) -> str:
    return "".join(_CIR.get(ch, ch) for ch in s.lower())


def _parecido(a: str, b: str) -> bool:
    """O sobrenome do artilheiro na Wikipédia en e na ru (transliterada): o mesmo esqueleto ou 60% parecido."""
    from difflib import SequenceMatcher
    a_ = [w for w in re.findall(r"[a-z]{3,}", _normal(a))]
    b_ = [w for w in re.findall(r"[a-z]{3,}", _normal(_latino(b)))]
    return any(epocas_comum._mesma(x, y, 0.6) or SequenceMatcher(None, x, y).ratio() >= 0.6 for x in a_ for y in b_)


def artilheiros_ru() -> dict[str, list[tuple[str, str, int]]]:
    """A tabela "Призёры по годам" da página da liga na Wikipédia ru: {temporada: [(jogador, artigo do clube, gols)]}."""
    w = (DADOS / "wikipedia_ru" / "campeonato.txt").read_text(encoding="utf-8")
    i = w.find("Призёры по годам")
    corpo = w[i:w.find("\n|}", i)]
    res = {}
    for lin in corpo.split("\n|-")[1:]:
        a = re.search(r"по футболу (\d{4})\|", lin)
        if not a:
            continue
        arts = list(re.finditer(r"(?:\[\[([^|\]]+)\|([^\]]+)\]\]|([^\[\]|{}()<>]+?))\s*\(\[\[([^|\]]+)(?:\|([^\]]+))?\]\]\)", lin))
        if not arts:   # (2013: o artilheiro por dois clubes, "([[Шахтёр...]] / [[Акжайык...]])")
            res[a.group(1)] = None
            continue
        resto = re.sub(r"<ref.*?(?:</ref>|/>)", "", lin[arts[-1].end():], flags=re.S)
        gols = [int(g) for g in re.findall(r"(?:^|\||>)\s*(\d{1,2})(?:\s*\(\d+\))?\s*(?=<|$|\n)", resto)]
        if not gols:
            continue
        res[a.group(1)] = [((m.group(2) or m.group(3) or "").strip(), m.group(4).strip(), gols[min(k, len(gols) - 1)])
                           for k, m in enumerate(arts)]
    return res


def artilheiros_en(t: str) -> list[tuple[str, str | None, int]] | None:
    """Os artilheiros (o 1º lugar, com os empatados) da seção "Top scorers" / "Top goalscorers" da página da temporada na
    Wikipédia en: [(jogador, chave do clube, gols)]."""
    txt = texto_wiki(t)
    m = re.search(r"(?im)^=+\s*top (?:goal)?scorers\s*=+\s*$", txt)
    if not m:
        return None
    tb = txt[m.end():]
    tb = tb[tb.find("{|"):tb.find("\n|}")]
    res, rank, gols_rs = [], None, None
    for lin in tb.split("\n|-")[1:]:
        cel = [re.sub(r"^\s*(?:(?:rowspan|align|style)\s*=\s*\"?[^|\"]*\"?\s*)+\|", "", c).strip()
               for c in re.split(r"\n[|!]", "\n" + lin.strip())[1:]]   # (2010: o lugar em "!1")
        if not cel:
            continue
        if re.fullmatch(r"\d+\.?", cel[0]):
            rank, cel = int(cel[0].rstrip(".")), cel[1:]
            gols_rs = None
        if rank != 1 or len(cel) < 2:
            if rank and rank > 1:
                break
            continue
        jog = re.sub(r"\{\{[^{}]*\}\}", "", cel[0])   # ("{{flagicon|KAZ}}", "{{#invoke:flag|icon|KAZ}}")
        jog = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", jog).strip()
        cl = cel[1]
        lk = re.search(r"\[\[([^|\]]+)(?:\|([^\]]*))?\]\]", cl)
        c = clubes.link(lk.group(1), lk.group(2) or lk.group(1), t) if lk and "/" not in cl else \
            (clubes.esd(cl, t) if "/" not in cl else None)
        g = re.match(r"\s*(\d+)", cel[2]) if len(cel) > 2 else None
        if g:
            gols_rs = int(g.group(1))
        if gols_rs is None:
            continue
        res.append((jog, c, gols_rs))
    return res or None


def artilheiros_en_liga() -> dict[str, list[tuple[str, str | None, int]]]:
    """A coluna "Top Scorer(s) – Goals" da tabela "Kazakhstan League Seasons" do artigo da liga na Wikipédia en:
    {temporada: [(jogador, chave do clube, gols)]} (o nome pelo artigo do jogador, sem o desempate entre parênteses)."""
    txt = (DADOS / "wikipedia" / "Kazakhstan Premier League.wiki").read_text(encoding="utf-8")
    i = txt.find("==Kazakhstan League Seasons==")
    res = {}
    for lin in txt[i:txt.find("\n|}", i)].split("\n|-")[1:]:
        a = re.search(r"\[\[(\d{4}) Kazakhstan Premier League\|", lin)
        cel = lin.split("||")
        if not a or len(cel) < 5:
            continue
        t = a.group(1)
        g = re.search(r"[–-]\s*(\d+)\s*$", cel[4].strip())
        if not g:
            continue
        lista = []
        for m in re.finditer(r"\[\[([^|\]]+)(?:\|[^\]]*)?\]\]\s*\(\[\[([^|\]]+)\|([^\]]*)\]\]\)", cel[4]):
            alvo = m.group(2)
            c = clubes.link(alvo, m.group(3), t) or clubes.esd(re.sub(r"^FC ", "", alvo), t)
            lista.append((re.sub(r"\s*\([^)]*\)", "", m.group(1)).strip(), c, int(g.group(1))))
        if lista:
            res[t] = lista
    return res


def artilheiros(ocorr) -> list[dict]:
    """Os artilheiros de cada temporada (KAZ1-018): só com 2 fontes que se conferem (D-75): a tabela "Призёры по годам" da
    Wikipédia ru e a seção "Top scorers" da página da temporada na Wikipédia en, com o mesmo clube e os mesmos gols para
    cada artilheiro (e o sobrenome parecido, pela transliteração); quando a página da temporada não confere (a lista
    parada antes do fim: 2009 "Updated to games on 25 October"), a tabela "Kazakhstan League Seasons" do artigo da liga
    na en, com a ru. As duas páginas da en nunca contam como duas fontes. O nome do jogador é o da Wikipédia en. O clube da ru
    pelo artigo, casado com a chave pelos números das tabelas (wiki_ru.casar_por_numeros). A RSSSF não tem a lista da liga
    cazaque (só os artilheiros de algumas temporadas na página de cada uma)."""
    ru = artilheiros_ru()
    liga_en = artilheiros_en_liga()
    linhas = [dict(x, clube=CHAVE_EXIBICAO.get(x["clube"], x["clube"])) for x in CLASSIF_FINAL]
    mapa = wiki_ru.casar_por_numeros({t: wiki_ru.tabelas(texto_ru(t)) for t in LIGA}, linhas)
    res = []

    def conferem(en, ru_c):
        return (en and len(en) == len(ru_c) and None not in [c for _, c, _ in en] + [c for _, c, _ in ru_c]
                and Counter((c, g) for _, c, g in en) == Counter((c, g) for _, c, g in ru_c)
                and all(any(_parecido(je, jr) for jr, cr, gr in ru_c if (cr, gr) == (ce, ge)) for je, ce, ge in en))
    for t in LIGA:
        en, r_, lg = artilheiros_en(t), ru.get(t), liga_en.get(t)
        fmt = lambda l: ", ".join(f"{j} ({c}) {g}" for j, c, g in l) if l else "—"
        if not r_:
            por_que = ("a linha da Wikipédia ru (Призёры по годам) dá o artilheiro por dois clubes" if t in ru else
                       "sem a Wikipédia ru (Призёры по годам)")
            ARTILHEIRO_DIVERGE[t] = f"{por_que}; Wikipédia en: temporada {fmt(en)}, artigo da liga {fmt(lg)}"
            continue
        ru_c = [(j, mapa.get(a), g) for j, a, g in r_]
        if conferem(en, ru_c):
            escolha, fonte = en, "Wikipédia ru (Призёры по годам) + Wikipédia en (Top scorers)"
        elif conferem(lg, ru_c):
            escolha, fonte = lg, "Wikipédia ru (Призёры по годам) + Wikipédia en (Kazakhstan League Seasons)"
        else:
            ARTILHEIRO_DIVERGE[t] = (f"Wikipédia ru {', '.join(f'{j} ({c or a}) {g}' for (j, c, g), (_, a, _) in zip(ru_c, r_))}; "
                                     f"Wikipédia en: temporada {fmt(en)}, artigo da liga {fmt(lg)}")
            continue
        if en and escolha is lg:
            ARTILHEIRO_DIVERGE[t] = (f"fica a Wikipédia ru com o artigo da liga da en ({fmt(lg)}); a página da temporada da "
                                     f"en dá {fmt(en)}")
        for j, c, g in escolha:
            res.append({"temporada": t, "jogador": j, "clube": clubes.exibicao(c), "gols": g, "fonte": fonte})
    ocorr["artilheiros"] = [f"{t}: {m}" for t, m in sorted(ARTILHEIRO_DIVERGE.items())]
    return res


# a classificação final de todas as temporadas (para casar os clubes da Wikipédia ru) e o nome de exibição -> chave
CLASSIF_FINAL: list[dict] = []
CHAVE_EXIBICAO: dict[str, str] = {v: k for k, v in clubes.EXIBICAO.items()}


# clube da lista de artilheiros que o cadastro não reconhece sozinho: (temporada, nome) -> chave
CLUBE_ARTILHEIRO: dict[tuple, str] = {}


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    fd = football_data()
    espn = carregar_espn()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}

    wikis = {t: ler_wiki(t) for t in LIGA}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    for d_ in (ANULADOS_CLUBE, ANULADOS_OGOL):   # (o clube dos resultados anulados jogou a temporada: KAZ1-020)
        for t, (c, _) in d_.items():
            clubes_de.setdefault(t, set()).add(c)
    # a Wikipédia ru (3ª fonte da ex-URSS; parecer de 26/12/2026, item 8): as tabelas de cada temporada
    ru_tbs = {t: wiki_ru.tabelas(texto_ru(t)) for t in LIGA}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"kaz1_{t.replace('/', '-')}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}   # (as edições vazias do ogol: 2000/01 a 2002/03)
    # clube que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt): o membro da família que está nas
    # tabelas da temporada
    for t, js in ogol.items():
        cs = clubes_de.get(t, set())
        for j in js:
            for k in ("m", "v"):
                if cs and j[k] not in cs:
                    alt = [c for c in clubes.familia(j[k]) if c in cs]
                    if len(alt) == 1:
                        j[k] = alt[0]
    if PROXIMA in ogol:
        clubes_de[PROXIMA] = {c for j in ogol[PROXIMA] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte, pen, autores in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": pen, "regular": False,
                            "pen_venc": (m if pen[0] > pen[1] else v) if pen else None, "fase_fixa": fase,
                            "autores_rs": autores, "autores_fonte": "Wikipédia"})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        if MEIA_NOITE_OGOL.get(t):   # (PE-T1: hora_ogol)
            js_ = MEIA_NOITE_OGOL[t]
            ocorr[t].append(f"{len(js_)} jogo{'s' if len(js_) > 1 else ''} do ogol com a hora que ele põe quando não a tem "
                            f"(a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), "
                            f"sem hora: " + "; ".join(js_[:5]) + (f"; e mais {len(js_) - 5}" if len(js_) > 5 else ""))
        W = wikis[t]
        pts = pontos(t)
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
                cand = [o for o in ogol.get(t, []) if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                        and id(o) not in usados_og]
                if len(cand) == 1:
                    usados_og.add(id(cand[0]))
                    j["data"], j["hora"] = cand[0]["data"], cand[0]["hora"]
                    j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", cand[0]["fonte_id"]
                    j["data_ogol_m"] = True   # (a data é a do ogol: datas_fontes a confere com o transfermarkt e a RSSSF)
            sem_d = [j for j in est["jogos"] if not j["data"]]
            if sem_d:
                ocorr[t].append(f"{len(sem_d)} jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data "
                                f"(ex.: {sem_d[0]['m']} x {sem_d[0]['v']} {sem_d[0]['gm']}-{sem_d[0]['gv']})")
        elif t in ogol:
            # jogos que o ogol não tem e o football-data tem (grupos de classificação de 2016/17): entram pelo football-data
            for x in fd.get(t, []) if t in COMPLETA_FD else []:
                if x["m"] is None or x["v"] is None:
                    continue
                d = date.fromisoformat(x["data"])
                if any((j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] and
                       abs((date.fromisoformat(j["data"]) - d).days) <= 2 for j in ogol[t]):
                    continue
                ogol[t].append({"data": x["data"], "hora": None, "m": x["m"], "v": x["v"], "nm": x["nm"], "nv": x["nv"],
                                "gm": x["gm"], "gv": x["gv"], "rodada": None, "fonte": "football-data", "fonte_id": None,
                                "ogol": {"fase": "", "resultado": "", "id": None}, "fase": "Liga", "grupo": None,
                                "especial": None, "obs": "jogo que o ogol não tem: placar e data do football-data", "pen": None})
                ocorr[t].append(f"{x['m']} x {x['v']} ({x['data']}): o ogol não tem o jogo; entra {x['gm']}-{x['gv']} pelo "
                                f"football-data")
            for j in ogol[t]:
                for lado in ("m", "v"):
                    nomes[j[lado]][f"ogol:{j['n' + lado]}"].add(t)
            est = liga_ogol(t, W, ogol[t], ocorr[t])
        else:
            est = (liga_ia_ib if t in IA_IB else liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(
                t, W, pts, ocorr[t])
        if t in FASE_NACIONAL:   # depois da liga de Budapeste: os jogos da fase nacional, fora da tabela
            est["jogos"] = list(est["jogos"])   # a lista da liga (a da conferência) fica sem eles
            for fase, m, v, gm, gv, obs in FASE_NACIONAL[t]:
                est["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": None,
                                     "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                     "especial": None, "pen": None,
                                     "obs": "; ".join(x for x in (obs, "sem data; mando não informado (a ordem é a da "
                                                                       "RSSSF)") if x)})
            # a classificação é só a da liga de Budapeste: os clubes do interior jogaram só a fase nacional, uma fase à parte
            # (D-72, HUN1-013)
            est["formato"] += ("; depois, a fase nacional contra os campeões do interior (RSSSF), uma fase à parte, fora "
                               "dos números da liga")
            est["fonte_ordem"] = "Wikipédia (ordem oficial da liga de Budapeste)"
        if t in DESEMPATE_MATRIZ:   # o jogo de ouro pelo título (antes do ogol): fora da tabela da liga
            est["jogos"] = list(est["jogos"])   # (a lista da liga, a da conferência, fica sem ele)
            for d, m, v, gm, gv, obs, fonte, autores in DESEMPATE_MATRIZ[t]:
                est["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Desempate", "grupo": None,
                                     "rodada": None, "data": d, "hora": None, "fonte": fonte, "fonte_id": None,
                                     "especial": None, "pen": None, "obs": obs, "autores_rs": autores,
                                     "autores_fonte": "Wikipédia"})
                ocorr[t].append(f"jogo de ouro pelo título: {m} {gm}-{gv} {v} ({d}; {fonte}), na fase \"Desempate\"")
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (roemhist e as páginas de temporada)
        url_rs = (pagina_rsssf(t) or ("", ""))[1]
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        for e_ in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
            if e_["rs"] or e_["sem_jogos"]:
                continue
            faltam = []
            # (as tabelas que casam pelo nome: a de números mais iguais aos da Wikipédia. Nos anos da IA e da IB, o outono e
            # a primavera têm quase os mesmos clubes)
            casadas = []
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    pw_ = {y["clube"]: pub_wiki(y, pts)[1:6] for y in e_["tb"]["ativos"]}
                    casadas.append((-sum(pub_rs(x)[1:6] == pw_.get(x["clube"]) for x in ok), k_, ok))
                faltam = faltam or f_
            if casadas:
                _, k_, ok = min(casadas, key=lambda c_: c_[:2])
                e_["rs"], e_["fonte_rs"] = ok, url_rs
                livres.pop(k_)
            if not e_["rs"] and e_ is e0_:
                ocorr[t].append("tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)"
                                + (f": {', '.join(faltam)}" if faltam else ""))
        mz_w = defaultdict(list)
        pen_w = {}
        for b in W["blocos"]:
            for w in b["jogos"]:
                mz_w[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                if w["pen"]:
                    pen_w[(w["m"], w["v"])] = w["pen"]

        if era_ogol:
            e0 = etapas[0]
            for j in jogos:   # jogo anulado: fica sem placar (n/p), com o de campo na observação
                k_an = (t, j["m"], j["v"], j["data"])
                if k_an in JOGO_ANULADO:
                    j["obs"] = f"jogo anulado ({j['gm']}-{j['gv']} em campo): {JOGO_ANULADO[k_an]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['obs']}")
                    j["gm"] = j["gv"] = None
                    j["especial"] = "n/p"
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            nao_jogados = []
            for j in jogos:
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA or j.get("especial") == "n/p":
                    continue   # (os anulados ficam sem placar)
                if (t, j["m"], j["v"]) in DECIDIDOS:
                    j["gm"], j["gv"], motivo = DECIDIDOS[(t, j["m"], j["v"])]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    continue
                # a matriz da fase do jogo (todos os blocos dela: 1-18 e 19-36 na liga de 10), sem o placar dos outros
                # jogos do mesmo par nessa fase
                e_j = next((e for e in etapas if j in e["jogos"]), etapas[0])
                cs_e = {x["clube"] for x in e_j["tb"]["ativos"]}
                cand = [(w["gm"], w["gv"]) for b in blocos_da(W, cs_e) for w in b["jogos"]
                        if (w["m"], w["v"]) == (j["m"], j["v"])] or list(mz_w.get((j["m"], j["v"]), []))
                for k in e_j["jogos"]:
                    if k is not j and (k["m"], k["v"]) == (j["m"], j["v"]) and k["gm"] is not None and (k["gm"], k["gv"]) in cand:
                        cand.remove((k["gm"], k["gv"]))
                if not cand and j["ogol"]["resultado"] == "ANU":   # não jogado e fora das tabelas (2014/15)
                    nao_jogados.append(j)
                    continue
                if not cand and t in WO_DA and WO_DA[t][0] in (j["m"], j["v"]) and j["ogol"]["resultado"] == "DA":
                    # o clube que desistiu no meio da temporada: o jogo dado por 3-0 ao adversário (a matriz tem o par com o
                    # mando invertido, ou não tem o jogo)
                    j["gm"], j["gv"] = (0, 3) if j["m"] == WO_DA[t][0] else (3, 0)
                    j["especial"] = "awd"
                    j["obs"] = f"W.O. (no ogol, \"DA\", sem placar): {WO_DA[t][1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): \"DA\" no ogol; fica {j['gm']}-{j['gv']} (W.O.: "
                                    f"{WO_DA[t][1]})")
                    continue
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                if j["ogol"]["resultado"] in ("ANU", "DA", "WO"):
                    j["especial"] = "awd"
                    j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); "
                                f"placar oficial pela matriz da Wikipédia")
                else:   # ("SUSP": o jogo interrompido e terminado depois, 2023; a RSSSF dá o placar, com os autores dos gols)
                    j["obs"] = (f"no ogol, \"{j['ogol']['resultado']}\", sem placar: placar da matriz da Wikipédia"
                                + (" (igual à RSSSF)" if (j["gm"], j["gv"]) in [(x["gm"], x["gv"]) for x in rodadas_rsssf(t)
                                                                               if nome_rs_curto(x["a"], {j["m"], j["v"]}, t) ==
                                                                               {j["m"]} and nome_rs_curto(x["b"], {j["m"], j["v"]}, t) ==
                                                                               {j["v"]}] else ""))
                w_ = next((w for b in blocos_da(W, cs_e) for w in b["jogos"]
                           if (w["m"], w["v"], w["gm"], w["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])), None)
                if w_:   # a nota da matriz e o W.O. sem gols ("+/-")
                    marca_matriz(j, w_)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
            # "DA" no ogol: o W.O. do clube que desistiu ou foi excluído; o jogo não houve, e a data do ogol é a marcada
            # (fica na observação; sem ela, o adversário ficava com dois jogos no mesmo dia: Shirak em 23/04/2021)
            # (só os do clube que saiu: em 2024/25 a RSSSF dá alguns "Technical result" com o placar de campo anulado)
            sem_data_da = [j for j in jogos if j.get("ogol") and j["ogol"].get("resultado") == "DA" and j["data"]
                           and t in WO_DA and WO_DA[t][0] in (j["m"], j["v"])]
            for j in sem_data_da:
                j["obs"] = "; ".join(x for x in (j["obs"], f"não houve jogo: {j['data']} é a data marcada no ogol") if x)
                j["data"] = j["hora"] = None
            if sem_data_da:
                ocorr[t].append(f"{len(sem_data_da)} W.O. (\"DA\" no ogol) sem data: não houve jogo, e a data do ogol (a "
                                f"marcada) fica na observação")
            for j in nao_jogados:   # "ANU" sem o jogo na matriz nem nas tabelas: não houve
                jogos.remove(j)
                for e in etapas:
                    if j in e["jogos"]:
                        e["jogos"].remove(j)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): \"ANU\" no ogol, sem o jogo na matriz "
                                f"da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote")
            for j in jogos:
                mesa = MESA.get((t, j["m"], j["v"], j["data"]))
                if mesa:
                    venc, cm, cv, motivo = mesa
                    j["campo"] = (cm, cv)
                    j["gm"], j["gv"] = (3, 0) if venc == j["m"] else (0, 3)
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
            if t in PENALTIS:
                for j in jogos:
                    if j["gm"] == j["gv"] and (j["m"], j["v"]) in pen_w:
                        j["pen"] = pen_w[(j["m"], j["v"])]
                sem = [j for j in jogos if j["gm"] == j["gv"] and not j["pen"]]
                pk = {x["clube"]: x["pk"][0] or 0 for x in e0["tb"]["ativos"] if x["pk"]}
                feitas = Counter(j["m"] if j["pen"][0] > j["pen"][1] else j["v"] for j in jogos if j["pen"])
                for j in sem:   # o vencedor pela contagem de vitórias nos pênaltis da tabela
                    falta_m, falta_v = pk.get(j["m"], 0) - feitas[j["m"]], pk.get(j["v"], 0) - feitas[j["v"]]
                    if (falta_m, falta_v) in ((1, 0), (0, 1)) and sum(1 for k in sem if j["m"] in (k["m"], k["v"])) == 1:
                        j["pen_venc"] = j["m"] if falta_m else j["v"]
                        j["obs"] = (f"empate; {j['pen_venc']} venceu nos pênaltis (pela contagem da tabela da Wikipédia; o "
                                    f"placar dos pênaltis não está nas fontes)")
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia; "
                                        f"{j['pen_venc']} venceu, pela contagem da tabela")
                    else:
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia")
            for m, v, fase, motivo in DERROTA_DOIS.get(t, []):
                e_ = next(e for e in etapas if e["fase"] == fase)
                j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": fase, "grupo": None, "rodada": None,
                     "data": None, "hora": None, "fonte": "Wikipédia (tabela)", "fonte_id": None, "especial": "awd", "pen": None,
                     "obs": f"derrota para os dois: {motivo}", "dois": True}
                e_["jogos"].append(j)
                jogos.append(j)
                ocorr[t].append(f"{m} x {v}: derrota para os dois ({motivo})")
            mz_reg = defaultdict(list)
            for e in etapas:
                blocos_e = blocos_da(W, {x["clube"] for x in e["tb"]["ativos"]})
                for w in (w for b in blocos_e for w in b["jogos"]):
                    if e is e0:
                        mz_reg[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])) or \
                            (t, w["m"], w["v"]) in AWD_REVOGADO:
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] and (j["gm"], j["gv"]) == (w["gm"], w["gv"]) for j in par):
                        continue   # já resolvido (jogo sem placar no ogol)
                    cand = [j for j in par if not j["especial"]]
                    orig = re.search(r"(?i)original (?:result|score)(?: was)?:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
                    if len(cand) > 1 and orig:   # o jogo do par com o placar de campo da nota
                        cand = [j for j in cand if (j["gm"], j["gv"]) == (int(orig.group(1)), int(orig.group(2)))]
                    if len(cand) != 1:
                        continue
                    j = cand[0]
                    if (j["gm"], j["gv"]) != (w["gm"], w["gv"]):
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']}, decidido fora de campo "
                                        f"(nota da matriz da Wikipédia); o ogol dá {j['gm']}-{j['gv']}")
                    campo_ = (j["gm"], j["gv"]) if (j["gm"], j["gv"]) != (w["gm"], w["gv"]) else \
                        (fora_de_campo.ler(w["nota"]) or {}).get("placar_campo")
                    j["gm"], j["gv"], j["especial"] = w["gm"], w["gv"], "awd"
                    j["obs"] = (f"resultado decidido fora de campo pela federação (nota da matriz da Wikipédia: {w['nota']})"
                                + (f"; em campo {campo_[0]}-{campo_[1]}" if campo_ else ""))
            if not mz_reg:
                mz_reg = mz_w
            # trava (do isr-1): as trocas pela matriz (mando, placar, W.O.) só ficam se melhoram a conferência da temporada
            # inteira com a tabela da Wikipédia (a matriz de três e quatro turnos confunde o casamento jogo a jogo)
            CAMPOS_ = ("m", "v", "nm", "nv", "gm", "gv", "especial", "obs", "campo", "trocado")
            foto_ = [(j, {k: j.get(k) for k in CAMPOS_}) for j in jogos]
            n_oc_ = len(ocorr[t])
            pub_e0_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}

            def dist_total_():
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - v[q]) for c, v in pub_e0_.items() for q in range(6))
            d_ogol_ = dist_total_()
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            for par in sorted({frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"}, key=sorted):   # (ordem fixa)
                js_par = [j for j in jogos if j["fonte"] == "ogol" and j["fase"] in ("Liga", "Fase regular") and not j["especial"]
                          and frozenset((j["m"], j["v"])) == par and j["gm"] is not None and not j.get("mando_certo")]
                if len(par) != 2 or not js_par:
                    continue
                a_, b_ = sorted(par)
                mz_p = Counter((m, v, gm, gv) for m, v in ((a_, b_), (b_, a_)) for gm, gv in mz_reg.get((m, v), []))
                og_p = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in js_par)
                if og_p == mz_p or sum(og_p.values()) != sum(mz_p.values()):
                    continue
                for j in js_par:
                    sobra_og, falta_og = og_p - mz_p, mz_p - og_p
                    k = (j["m"], j["v"], j["gm"], j["gv"])
                    if not sobra_og[k]:
                        continue
                    for novo, como in (((j["v"], j["m"], j["gv"], j["gm"]), "mando"),
                                       ((j["v"], j["m"], j["gm"], j["gv"]), "mando e placar")):
                        if falta_og[novo]:
                            og_p[k] -= 1
                            og_p[novo] += 1
                            j["obs"] = "; ".join(x for x in (j["obs"], f"{como} da matriz da Wikipédia (o par invertido, com o "
                                                             f"mesmo placar); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}") if x)
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {novo[0]} {novo[2]}-{novo[3]} {novo[1]} "
                                            f"({como} da matriz da Wikipédia); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}")
                            j["m"], j["v"], j["gm"], j["gv"] = novo
                            j["nm"], j["nv"] = j["nv"], j["nm"]
                            j["trocado"] = True
                            break
            # ---- RSSSF: tabela e jogos da página da temporada (desde 1998)
            # (os nomes curtos da RSSSF, entre os clubes da temporada: nome_rs_curto; só os de um clube só)
            cs_rs = {x["clube"] for e_ in etapas for x in e_["tb"]["ativos"]}
            rs_jogos = []
            for r in rodadas_rsssf(t):
                a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                if len(a_) == 1 and len(b_) == 1:
                    rs_jogos.append({"cm": a_.pop(), "cv": b_.pop(), "gm": r["gm"], "gv": r["gv"], "m": r["a"], "v": r["b"]})
            if rs_jogos:
                pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                iguais = sum(1 for x in rs_jogos if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                if iguais < 0.9 * len(rs_jogos):
                    ocorr[t].append(f"jogos da página da RSSSF fora da conferência: só {iguais} de {len(rs_jogos)} batem com o "
                                    f"ogol (a página mistura outras competições ou a leitura falhou)")
                    rs_jogos = []
            # ---- ogol x matriz da Wikipédia: placar diferente; fica a matriz quando fecha melhor com as tabelas ou, empatada,
            # quando o football-data ou a RSSSF concordam com ela
            fd_idx = defaultdict(list)
            for x in fd.get(t, []):
                fd_idx[(x["m"], x["v"])].append((x["gm"], x["gv"]))
            rs_idx = defaultdict(list)
            for x in rs_jogos:
                rs_idx[(x["cm"], x["cv"])].append((x["gm"], x["gv"]))
            pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}]
            if e0["rs"]:
                pubs.append({x["clube"]: pub_rs(x)[:6] for x in e0["rs"]})

            def distancia(cs, qs=range(6)):
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs if c in p_ for q in qs)
            difs = defaultdict(list)
            mudados = []
            for j in jogos:
                pl = mz_reg.get((j["m"], j["v"]))
                if not (j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl
                        and (j["gm"], j["gv"]) not in pl):
                    continue
                if len(pl) == 1:
                    j["_mz"] = pl[0]
                else:   # liga de três turnos (2 jogos do par na matriz): só quando sobra um placar de cada lado
                    og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"])
                                 and k["fase"] == j["fase"])
                    falta, sobra = Counter(pl) - og, og - Counter(pl)
                    if sum(falta.values()) != 1 or sum(sobra.values()) != 1:
                        continue
                    j["_mz"] = next(iter(falta))
                difs[frozenset((j["m"], j["v"]))].append(j)
            # (duas passadas: a troca de um par pode depender da de outro, como o Partizan com o OFK e com o Radnički Niš
            # em 1999/00)
            for _passada in range(2):
                for par, js in difs.items():
                    for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                        if any(j.get("trocado") for j in grupo_js):
                            continue
                        antes = distancia(tuple(par))
                        antes_res = distancia(tuple(par), (1, 2, 3))
                        velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                        for j in grupo_js:
                            j["gm"], j["gv"] = j["_mz"]
                        d = distancia(tuple(par))
                        # W.O. dos primeiros anos: o ogol dá 3-0 e a matriz o placar de campo; as tabelas contam os gols de campo
                        # e a vitória dada pela federação. Fica o 3-0 (o resultado que vale), com o placar de campo na observação
                        if all(vp in ((3, 0), (0, 3)) for vp in velhos) and antes_res < distancia(tuple(par), (1, 2, 3)):
                            campos = [(j["gm"], j["gv"]) for j in grupo_js]
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["gm"], j["gv"], j["especial"], j["trocado"], j["campo"] = vp[0], vp[1], "awd", True, campo
                            # os gols das tabelas: os de campo (W.O. dos primeiros anos) ou os do 3-0 (placar de campo)
                            com_campo = distancia(tuple(par), (4, 5))
                            for j in grupo_js:
                                j["campo"] = None
                            usa_campo = com_campo < distancia(tuple(par), (4, 5))
                            if not usa_campo:
                                # as tabelas contam os gols do 3-0: é o placar de campo, e a matriz está errada (1960/61
                                # Schwechat 3-0 LASK, 1924/25 Hakoah 3-0 Amateure, pela RSSSF); W.O. assim vai em DECIDIDOS
                                for j, vp, campo in zip(grupo_js, velhos, campos):
                                    j["especial"] = None
                                    j["obs"] = f"placar do ogol, que fecha com as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}"
                                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (ogol), que fecha com "
                                                    f"as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}")
                                continue
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["campo"] = campo
                                j["obs"] = (f"resultado decidido fora de campo ({vp[0]}-{vp[1]} no ogol); placar de campo "
                                            f"{campo[0]}-{campo[1]} pela matriz da Wikipédia, cujos gols as tabelas contam")
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (W.O., ogol), que fecha "
                                                f"os resultados com as tabelas; placar de campo {campo[0]}-{campo[1]} pela matriz; "
                                                f"as tabelas contam os gols de campo")
                            continue
                        vts = [[f for f, ok in (("football-data", (j["gm"], j["gv"]) in fd_idx.get((j["m"], j["v"]), [])),
                                                ("RSSSF", (j["gm"], j["gv"]) in rs_idx.get((j["m"], j["v"]), []))) if ok]
                               for j in grupo_js]
                        if d < antes or (d == antes and all(vts)):
                            for j, vp, vt in zip(grupo_js, velhos, vts):
                                j["trocado"] = True
                                art_ = {"football-data": "ao football-data", "RSSSF": "à RSSSF"}
                                txt = f" (igual {' e '.join(art_[f] for f in vt)})" if vt else ""
                                j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                                f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                                + (", que fecha pior com as tabelas" if d < antes else ""))
                                mudados.append((j, vp, ocorr[t][-1], bool(vt)))
                        else:
                            for j, vp in zip(grupo_js, velhos):
                                j["gm"], j["gv"] = vp
            # a troca vista par a par depende da ordem (2006/07: o Pandurii 2-0 Gloria Bistrița da matriz só parecia melhor
            # antes de os jogos do Gloria com o Argeș mudarem): volta ao ogol a troca que, com todas feitas, fecha pior
            for j, vp, txt_oc, com_voto in mudados:
                if com_voto:
                    continue
                antes = distancia((j["m"], j["v"]))
                mz_ = (j["gm"], j["gv"])
                j["gm"], j["gv"] = vp
                if distancia((j["m"], j["v"])) < antes:
                    j["trocado"], j["obs"] = False, None
                    ocorr[t].remove(txt_oc)
                else:
                    j["gm"], j["gv"] = mz_
            # ---- W.O. sem os gols (até 2004/05): as tabelas contam a vitória dada pela federação, mas não os gols do 3-0. O
            # ogol dá o placar de campo (0-0, 2-1) ou o 3-0; a matriz da Wikipédia, o 3-0. Fica o 3-0, sem os gols nas
            # tabelas, quando os dois clubes passam a fechar melhor com elas
            for j in jogos:
                if j["fase"] not in ("Liga", "Fase regular") or j.get("campo"):
                    continue
                pl = mz_reg.get((j["m"], j["v"]), [])
                wo = [x for x in pl if x in ((3, 0), (0, 3))]
                if not ((j["especial"] == "awd" and (j["gm"], j["gv"]) in ((3, 0), (0, 3))) or
                        (not j["especial"] and wo and (j["gm"], j["gv"]) not in pl) or
                        (j.get("trocado") and (j["gm"], j["gv"]) in wo)):   # (já com o placar da matriz: 1993/94)
                    continue
                antes = distancia((j["m"], j["v"]))
                velho = (j["gm"], j["gv"], j["especial"], j["obs"])
                if not j["especial"]:
                    j["gm"], j["gv"] = wo[0]
                j["campo"] = (0, 0)
                if distancia((j["m"], j["v"])) < antes:
                    venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                    era = f"; o ogol dá {velho[0]}-{velho[1]}" if not velho[2] else ""
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = (f"W.O.: vitória dada ao {venc} ({j['gm']}-{j['gv']} na matriz da Wikipédia), sem os gols nas "
                                f"tabelas da Wikipédia e da RSSSF{era}")
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): W.O., fica {j['gm']}-{j['gv']} sem os gols nas tabelas"
                                    + era)
                else:
                    j["gm"], j["gv"], j["especial"], j["obs"] = velho
                    j["campo"] = None
            if dist_total_() >= d_ogol_ and len(ocorr[t]) > n_oc_:
                for j, f_ in foto_:
                    j.update(f_)
                del ocorr[t][n_oc_:]
                ocorr[t].append("as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela "
                                "dela: ficam os placares do ogol")
            # ---- 2 fontes contra 1: o placar ou o mando que a matriz da Wikipédia e a RSSSF dão juntas no lugar do do ogol,
            # quando não piora a conferência (a troca de mando, ou a dos placares de dois jogos do mesmo par, não muda as
            # tabelas, e a trava acima não a deixa passar sozinha: 2009, com a RSSSF rodada a rodada)
            if rs_idx:
                antes_21 = dist_total_()
                foto_21 = [(j, {k_: j.get(k_) for k_ in CAMPOS_}) for j in jogos]
                txt_21 = []
                # (26/12/2026, KAZ1-013, como o CRO1-005: o par inteiro contra a referência das duas fontes que concordam,
                # pelo datas.corrigir_par: primeiro o que bate, depois a troca de MANDO (o mesmo jogo visto do outro lado; a
                # data fica), só então a troca de placar. O código antigo trocava o placar entre as datas do ogol)
                pares_21 = sorted({frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"}, key=sorted)
                for par in pares_21:
                    if len(par) != 2:
                        continue
                    js_p = [j for j in jogos if frozenset((j["m"], j["v"])) == par and j["fonte"] == "ogol"
                            and not j["especial"] and not j.get("trocado") and j["gm"] is not None
                            and j["fase"] in ("Liga", "Fase regular")]
                    if not js_p:
                        continue
                    a_, b_ = sorted(par)
                    mz_p = Counter((m, v, gm, gv) for m, v in ((a_, b_), (b_, a_)) for gm, gv in mz_reg.get((m, v), []))
                    rs_p = Counter((m, v, gm, gv) for m, v in ((a_, b_), (b_, a_)) for gm, gv in rs_idx.get((m, v), []))
                    ref = list((mz_p & rs_p).elements())
                    og_p = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in js_p)
                    if len(ref) != len(js_p) or og_p == Counter(ref):
                        continue
                    acoes = datas_comum.corrigir_par(js_p, ref)
                    if any(a == "conflito" for _, a in acoes):
                        continue
                    sobra = Counter(ref)
                    for j, a in acoes:
                        if a == "ok":
                            sobra[(j["m"], j["v"], j["gm"], j["gv"])] -= 1
                        elif a == "trocar_mando":
                            sobra[(j["v"], j["m"], j["gv"], j["gm"])] -= 1
                    for j, a in acoes:
                        if a == "trocar_mando":
                            velho = (j["m"], j["gm"], j["gv"], j["v"])
                            j["m"], j["v"], j["nm"], j["nv"] = j["v"], j["m"], j["nv"], j["nm"]
                            j["gm"], j["gv"] = j["gv"], j["gm"]
                            j["obs"] = "; ".join(x for x in (j["obs"], f"mando da matriz da Wikipédia e da RSSSF (as duas de "
                                                             f"acordo: o mesmo jogo visto do outro lado); o ogol dá "
                                                             f"{velho[0]} {velho[1]}-{velho[2]} {velho[3]}") if x)
                            j["trocado"] = True
                            txt_21.append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['m']} {j['gm']}-{j['gv']} {j['v']} "
                                          f"(mando da matriz da Wikipédia e da RSSSF, de acordo); o ogol dá {velho[0]} "
                                          f"{velho[1]}-{velho[2]} {velho[3]}")
                        elif a == "trocar_placar":
                            novo = next(r for r, n in sobra.items() if n > 0 and r[:2] == (j["m"], j["v"]))
                            sobra[novo] -= 1
                            velho = (j["gm"], j["gv"])
                            j["gm"], j["gv"] = novo[2], novo[3]
                            j["obs"] = "; ".join(x for x in (j["obs"], f"placar da matriz da Wikipédia e da RSSSF (as duas de "
                                                             f"acordo); o ogol dá {velho[0]}-{velho[1]}") if x)
                            j["trocado"] = True
                            txt_21.append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                          f"Wikipédia e pela RSSSF (as duas de acordo); o ogol dá {velho[0]}-{velho[1]}")
                if txt_21 and dist_total_() > antes_21:
                    for j, f_ in foto_21:
                        j.update(f_)
                    ocorr[t].append(f"{len(txt_21)} placares ou mandos da matriz da Wikipédia e da RSSSF (de acordo) no lugar dos "
                                    f"do ogol pioram a conferência com a tabela: ficam os do ogol")
                else:
                    ocorr[t].extend(txt_21)
            # resultado dado fora de campo pelas notas da RSSSF (o rus-1): fica o placar técnico da linha da RSSSF (o que
            # vale), com o de campo na observação; as tabelas contam os gols do placar técnico, ou os de campo quando
            # fecham melhor
            for r in awd_rsssf(t):
                a = nome_rs_curto(r["a"], cs_rs, t)
                b = nome_rs_curto(r["b"], cs_rs, t)
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["data"]]
                if len(cand) > 1 and r["data"]:
                    cand = [min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(r["data"])).days))]
                if len(cand) != 1:
                    ocorr[t].append(f"nota de resultado dado fora de campo da RSSSF sem um jogo do ogol: {r['a']} x {r['b']} "
                                    f"(rodada {r['rodada']}) [{r['nota']}]")
                    continue
                j = cand[0]
                if (t, j["m"], j["v"]) in AWD_REVOGADO:
                    j["obs"] = "; ".join(x for x in (j["obs"], AWD_REVOGADO[(t, j["m"], j["v"])]) if x)
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']}, o de campo "
                                    f"({AWD_REVOGADO[(t, j['m'], j['v'])]})")
                    continue
                if j.get("especial") == "awd" and (j["gm"], j["gv"]) == (r["gm"], r["gv"]):
                    continue   # (já decidido: DECIDIDOS, MESA ou a nota da matriz)
                velho = (j["gm"], j["gv"])
                nota_ = re.sub(r"\s+", " ", r["nota"])[:300]
                j["gm"], j["gv"], j["especial"] = r["gm"], r["gv"], "awd"
                campo_ = r["campo"] or (velho if velho != (r["gm"], r["gv"]) and velho[0] is not None else None)
                if campo_:
                    antes = distancia((j["m"], j["v"]))
                    j["campo"] = campo_
                    if distancia((j["m"], j["v"])) >= antes:
                        j["campo"] = None
                txt_ = (f"resultado dado fora de campo: {r['gm']}-{r['gv']} (RSSSF, rodada {r['rodada']}: \"{nota_}\")"
                        + (f"; em campo {campo_[0]}-{campo_[1]}" if campo_ else "")
                        + ("; as tabelas contam os gols de campo" if j.get("campo") else ""))
                if velho != (r["gm"], r["gv"]):
                    txt_ += f"; o ogol dá {'sem placar' if velho[0] is None else f'{velho[0]}-{velho[1]}'}"
                j["obs"] = "; ".join(x for x in ((j["obs"] if "decidido fora de campo" not in (j["obs"] or "") else None),
                                                 txt_) if x)
                j["trocado"] = True
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {txt_}")
            # ---- autores dos gols pelas rodadas da RSSSF (desde 2000): o mesmo par e o mesmo placar, um jogo só de cada lado
            por_par_rs = defaultdict(list)
            for r in rodadas_rsssf(t):
                if r.get("autores") is None:
                    continue
                a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                if len(a_) == 1 and len(b_) == 1:
                    por_par_rs[(a_.pop(), b_.pop(), r["gm"], r["gv"])].append(r)
            n_au = 0
            por_par_og = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos if j["gm"] is not None)
            for j in jogos:
                k_ = (j["m"], j["v"], j["gm"], j["gv"])
                if j["gm"] is None or not j["gm"] + j["gv"] or j.get("especial") or j.get("autores_rs") or \
                        len(por_par_rs.get(k_, [])) != 1 \
                        or por_par_og[k_] != 1:
                    continue
                j["autores_rs"] = por_par_rs[k_][0]["autores"]
                n_au += 1
            if n_au:
                ocorr[t].append(f"autores dos gols pela RSSSF (rodada a rodada) em {n_au} jogos")
            for j in jogos:
                if j.get("data_ano"):
                    quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                    ocorr[t].append(f"{j['m']} x {j['v']}: o ogol dá {j['data_ano']} (fora da temporada); fica {j['data']}, o "
                                    f"mesmo dia e mês no ano da temporada (perto dos outros jogos {quais})")
            ano_rs = [j for j in jogos if j.get("data_ogol")]
            if ano_rs:
                ocorr[t].append(f"{len(ano_rs)} datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: "
                                f"{ano_rs[0]['m']} x {ano_rs[0]['v']}, {ano_rs[0]['data_ogol']} -> {ano_rs[0]['data']})")
            outra = [j for j in jogos if j.get("data_rs")]
            if outra:
                ocorr[t].append(f"{len(outra)} datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data "
                                f"da rodada; ex.: {outra[0]['m']} x {outra[0]['v']}, ogol {outra[0]['data']}, RSSSF "
                                f"{outra[0]['data_rs']})")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]
                        and j["fonte"] == "ogol" and not j["especial"] and (j["gm"], j["gv"]) != (x["gm"], x["gv"])]
                if len(cand) != 1:
                    continue
                j = cand[0]
                # o par com os mesmos placares nas duas fontes, só em outra data (o ogol trocou as datas): fica o ogol
                par_og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"]) and k["fase"] == j["fase"])
                par_fd = Counter((y["gm"], y["gv"]) for y in fd.get(t, []) if (y["m"], y["v"]) == (j["m"], j["v"]))
                if par_og == par_fd:
                    continue
                vt = [f for f, ok in (("RSSSF", (x["gm"], x["gv"]) in rs_idx.get((j["m"], j["v"]), [])),
                                      ("matriz da Wikipédia", (x["gm"], x["gv"]) in mz_w.get((j["m"], j["v"]), []))) if ok]
                if vt:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    j["obs"] = f"placar do football-data (igual à {' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']} pelo football-data (igual à "
                                    f"{' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}")
            novos = []   # (jogo, fase) que entram pela matriz: depois, o teste do W.O. sem os gols
            for e in etapas[1:]:
                cs = {x["clube"] for x in e["tb"]["ativos"]}
                bloco = next((b for b in W["blocos"] if b["clubes"] == cs), None)
                if bloco is None:
                    continue
                tem_e = Counter((j["m"], j["v"]) for j in e["jogos"])
                # turno único (o play-out desde 2020/21: 9 jogos de cada um entre 10): a matriz mostra o jogo nas duas
                # casas; basta o jogo num sentido
                unico = all(pub_wiki(x, pts)[0] == len(cs) - 1 for x in e["tb"]["ativos"])
                tem_par_e = Counter(frozenset((j["m"], j["v"])) for j in e["jogos"])
                for w in bloco["jogos"]:
                    if tem_e[(w["m"], w["v"])]:
                        tem_e[(w["m"], w["v"])] -= 1
                        continue
                    if unico and tem_par_e[frozenset((w["m"], w["v"]))]:
                        continue
                    j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                         "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                         "fonte_id": None, "especial": None, "pen": None,
                         "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    marca_matriz(j, w)
                    e["jogos"].append(j)
                    jogos.append(j)
                    novos.append((j, e))
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            anulados_t = []
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            # (o ogol já tem todos os jogos que a tabela publicada conta: a matriz não acrescenta nada, 2001/02)
            n_tab_ = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2
            completo_ = unica and sum(1 for j in e0["jogos"] if j["especial"] != "n/p") >= n_tab_
            for (m, v), pl in ([] if completo_ else mz_w.items()):
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]} | {ANULADOS_OGOL.get(t, ("",))[0]}:
                    continue
                if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] in (m, v):
                    continue
                falta = min(len(pl) - tem[(m, v)], len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                # a matriz com o mesmo jogo duas vezes (2000/01: Dinamo București 4-5 Foresta Fălticeni em duas linhas):
                # cada par se enfrenta tantas vezes quantas a tabela publicada dá
                n_e0 = len(e0["tb"]["ativos"])
                por_par_esp = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2 / (n_e0 * (n_e0 - 1)) if n_e0 > 1 else 1
                if falta > 0 and len(pl) > por_par_esp and tem[(m, v)] >= por_par_esp:
                    ocorr[t].append(f"{m} x {v}: a matriz da Wikipédia tem o jogo repetido ({', '.join(f'{a}-{b}' for a, b in pl)}); "
                                    f"fica o do ogol")
                    continue
                for gm, gv in (pl[len(pl) - falta:] if falta > 0 else []):
                    w = next((w for b in W["blocos"] for w in b["jogos"]
                              if (w["m"], w["v"], w["gm"], w["gv"]) == (m, v, gm, gv)), None)
                    if t in EXCLUIDO_APOS and EXCLUIDO_APOS[t][0] in (m, v):
                        continue   # (os jogos anulados do excluído que o ogol não tem: fora)
                    if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] in (m, v):
                        # resultados anulados (o clube desistiu no meio da temporada): o jogo fica sem placar (n/p), com o
                        # de campo na observação, fora das tabelas
                        j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                             "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None,
                             "especial": "n/p", "pen": None,
                             "obs": f"jogo anulado ({gm}-{gv} em campo, pela matriz da Wikipédia; sem data): {ANULADOS_OGOL[t][1]}"}
                        jogos.append(j)
                        if e0["jogos"] is not jogos:
                            e0["jogos"].append(j)
                        anulados_t.append(j)
                        continue
                    # o jogo que o ogol tem sem placar ("ANU", "ADI"): a data e a rodada dele
                    anu = next((o for o in SEM_PLACAR_OGOL.get(t, []) if (o["m"], o["v"]) == (m, v)), None)
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None,
                         "rodada": anu["rodada"] if anu else None, "data": anu["data"] if anu else None, "hora": None,
                         "fonte": "Wikipédia (matriz)" + (" + ogol" if anu else ""),
                         "fonte_id": f"ogol:{anu['id']}" if anu else None, "especial": None, "pen": pen_w.get((m, v)),
                         "obs": (f"no ogol, \"{anu['resultado']}\" sem placar: placar da matriz da Wikipédia (que as tabelas "
                                 f"contam), data e rodada do ogol" if anu else
                                 "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data")}
                    if anu:
                        SEM_PLACAR_OGOL[t].remove(anu)
                        j["especial"] = "awd"   # (sem placar no ogol: o resultado foi dado pela federação)
                    if w:
                        marca_matriz(j, w)
                    jogos.append(j)
                    if e0["jogos"] is not jogos:   # (a lista da fase, que a conferência usa)
                        e0["jogos"].append(j)
                    novos.append((j, e0))
                    ocorr[t].append(f"{m} x {v}: " + (f"no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                                      f"{gm}-{gv} pela matriz da Wikipédia" if anu else
                                                      f"o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, "
                                                      f"sem data"))
            if anulados_t:
                ocorr[t].append(f"{len(anulados_t)} jogos do {ANULADOS_OGOL[t][0]} anulados (n/p, sem placar; o de campo na "
                                f"observação; o ogol não os tem): {ANULADOS_OGOL[t][1]}")

            def dist_fase(e_, cs_):
                c_ = calcular(e_["base"] + e_["jogos"], pts)
                c_so = calcular(e_["jogos"], pts)
                pub_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e_["tb"]["ativos"]}
                return min(sum(abs(cc[c][q] - pub_[c][q]) for c in cs_ if c in pub_ for q in range(6)) for cc in (c_, c_so))
            # W.O. que entrou pela matriz com o 3-0 (ou sem placar no ogol): sem os gols, quando fecha melhor com a tabela
            for j, e_ in novos:
                if j["especial"] != "awd" or (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j.get("campo"):
                    continue
                antes = dist_fase(e_, (j["m"], j["v"]))
                j["campo"] = (0, 0)
                if dist_fase(e_, (j["m"], j["v"])) < antes:
                    j["obs"] += "; sem os gols nas tabelas da Wikipédia e da RSSSF"
                    ocorr[t].append(f"{j['m']} x {j['v']}: W.O., {j['gm']}-{j['gv']} sem os gols nas tabelas")
                else:
                    j["campo"] = None
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                # (o play-off do título não está na matriz da liga; os anulados ficam sem placar)
                if not j["fase"].startswith("Play-off") and j["especial"] != "n/p":
                    por_par[(j["m"], j["v"])].append((j["gm"], j["gv"]))
            dif = [f"{m} x {v}: ogol {', '.join(f'{a}-{b}' for a, b in sorted(por_par[(m, v)]))}; Wikipédia "
                   f"{', '.join(f'{a}-{b}' for a, b in pl)}" for (m, v), pl in mz_w.items()
                   if por_par.get((m, v)) and (sorted(pl) != sorted(por_par[(m, v)]) if unica else
                                               any(x not in por_par[(m, v)] for x in pl))]
            ocorr[t] += [f"placar diferente na matriz da Wikipédia — {d}" for d in dif[:15]]
            if len(dif) > 15:
                ocorr[t].append(f"... e mais {len(dif) - 15} pares com placar diferente na matriz da Wikipédia")
            for fonte, lista in (("football-data", [(x["m"], x["v"], x["data"], x["gm"], x["gv"], x["nm"], x["nv"]) for x in fd.get(t, [])]),
                                 ("RSSSF", [(x["cm"], x["cv"], None, x["gm"], x["gv"], x["m"], x["v"]) for x in rs_jogos])):
                if not lista:
                    continue
                difs_f = []
                for m, v, data, gm, gv, nm, nv in lista:
                    if m is None or v is None:
                        ocorr[t].append(f"nome do {fonte} sem cadastro: {nm} x {nv}")
                        continue
                    if (gm, gv) not in por_par.get((m, v), []) and por_par.get((m, v)):
                        difs_f.append(f"{m} x {v}{(' (' + data + ')') if data else ''}: ogol "
                                      f"{', '.join(f'{a}-{b}' for a, b in por_par[(m, v)])}, {fonte} {gm}-{gv}")
                ocorr[t] += [f"{fonte} — {d}" for d in difs_f[:10]]
                if len(difs_f) > 10:
                    ocorr[t].append(f"... e mais {len(difs_f) - 10} diferenças com o {fonte}")
            # ---- ESPN (gols e cartões) e football-data (hora), casados pelo par e pela data
            usados = set()
            for x in espn.get(t, []):
                m, v = mapa_espn.get(x["mandante_id"]), mapa_espn.get(x["visitante_id"])
                cand = [j for j in jogos if (j["m"], j["v"]) == (m, v) and id(j) not in usados and j["data"]]
                if not cand:
                    continue
                j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days))
                if abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3:
                    continue
                usados.add(id(j))
                j["espn"] = x
                nomes[m][f"espn:{x['mandante']}"].add(t)
                if (x["gm"], x["gv"]) != (j["gm"], j["gv"]) and not j["especial"]:
                    ocorr[t].append(f"placar diferente na ESPN — {m} x {v} ({j['data']}): {j['gm']}-{j['gv']}, ESPN "
                                    f"{x['gm']}-{x['gv']}")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]]
                if cand:
                    cand[0]["fd"] = x
                    nomes[x["m"]][f"football-data:{x['nm']}"].add(t)

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (1995/96 a 2002/03)
            casar_cruzada(t, etapas, pts, ocorr[t])   # o 3º placar pelas matrizes da RSSSF (1992 a 1994)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
            wo_nota_matriz(etapas, pts, ocorr[t])   # (item 4: "Match awarded." e as outras notas de W.O.)
        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")):
                        continue
                    if j["gm"] is None and k_ not in MATRIZ_DOIS:   # (sem placar: só o da lista, como o abandonado de 1998/99)
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    campo = f" (em campo {j['gm']}-{j['gv']})" if j["gm"] is not None else ""
                    j["obs"] = f"derrota para os dois{campo}: {motivo}"
                    j["gm"] = j["gv"] = None
                    j.update(dois=True, especial="awd", campo=None)
                    ocorr[t].append(f"{j['m']} x {j['v']}: derrota para os dois ({motivo})")
            # W.O. sem os gols: o 3-0 da matriz que as duas tabelas publicadas contam como vitória sem gols (os dois clubes
            # passam a fechar exatamente com elas quando o jogo fica sem os gols)
            for e in etapas:
                if e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
                if e["rs"]:
                    pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

                def dist_wo(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j["especial"] or not dist_wo((j["m"], j["v"])):
                        continue
                    j["campo"] = (0, 0)
                    if dist_wo((j["m"], j["v"])) == 0:
                        venc = j["m"] if j["gm"] else j["v"]
                        j["especial"] = "awd"
                        j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {venc}, sem gols nas tabelas da "
                                                         f"Wikipédia{' e da RSSSF' if e['rs'] else ''} (o 3-0 é o placar "
                                                         f"do pacote para o W.O.)") if x)
                        ocorr[t].append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: W.O. (as tabelas contam a vitória sem os "
                                        f"gols)")
                    else:
                        j["campo"] = None
            for e in etapas:
                if not e["rs"] or e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]},
                        {x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]

                def dist_inv(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if j["gm"] == j["gv"] or j["especial"] or not dist_inv((j["m"], j["v"])):
                        continue
                    j["gm"], j["gv"] = j["gv"], j["gm"]
                    if dist_inv((j["m"], j["v"])) == 0:
                        j["obs"] = "; ".join(x for x in (j["obs"], f"placar invertido: a matriz da Wikipédia dá {j['gv']}-{j['gm']}, "
                                                         f"que não fecha com as tabelas da Wikipédia e da RSSSF") if x)
                        ocorr[t].append(f"{j['m']} x {j['v']}: fica {j['gm']}-{j['gv']}; a matriz da Wikipédia dá "
                                        f"{j['gv']}-{j['gm']} (invertido), que não fecha com as tabelas")
                    else:
                        j["gm"], j["gv"] = j["gv"], j["gm"]

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        punicao: dict[str, int] = {}   # só a da fase regular; nos grupos finais o ajuste é a divisão dos pontos ao meio
        bonus: dict[str, int] = {}     # pontos levados da 1ª fase para a 2ª (2000/01)
        publicados: dict[str, list[int]] = {}
        publicados_liga: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                NOME_TABELA[x["clube"]].setdefault(t, x["nome"])
                if x["ajuste"] and EXCLUIDO.get(t, ("",))[0] != x["clube"]:   # (o excluído com os jogos anulados: sem ajuste)
                    ajuste[x["clube"]] = x["ajuste"]
                    if (t, x["clube"]) in PONTOS_OFICIAIS and len(etapas) == 1:
                        # (a punição da Wikipédia en que as outras fontes não têm: 2007, KAZ1-011; os pontos oficiais
                        # valem também na classificação por rodada)
                        ajuste[x["clube"]] = PONTOS_OFICIAIS[(t, x["clube"])][0] - pub_wiki(dict(x, ajuste=0), pts)[6]
                    if t in BONUS and x["ajuste"] > 0:
                        bonus[x["clube"]] = x["ajuste"]
                    # (nos grupos finais, a tabela leva os pontos da fase regular: a punição dela é a total, 2016/17)
                    elif ((not e["fase"].startswith("Grupo") or t not in METADE) and (t, x["clube"]) not in PONTOS_OFICIAIS
                          and (t, x["clube"]) not in PUNICAO_DEVOLVIDA):
                        punicao[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" (grupo {e['grupo']})" if e["grupo"] else ""
            if e["sem_jogos"] or est["numeros"] == "publicados":
                for x in tb["ativos"]:
                    publicados[x["clube"]] = pub_wiki(x, pts)[:6]
            if e["sem_jogos"]:
                for x in tb["ativos"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                                         "gols_contra", "pontos"), pub_wiki(x, pts))),
                        "fonte": e.get("fonte_tb") or url_wiki(t)})
                continue
            so = calcular(e["jogos"], pts)
            if e["base"]:
                com = calcular(e["base"] + e["jogos"], pts)

                def dist(c_):
                    return sum(abs(c_[x["clube"]][q] - pub_wiki(x, pts)[q]) for x in tb["ativos"] for q in range(1, 6))
                e["acumula"] = dist(com) <= dist(so)
                calc = com if e["acumula"] else so
            else:
                calc = so
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            erros = {}
            for fonte, url, linhas, f_pub in (("Wikipédia", url_wiki(t), tb["ativos"], lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", e.get("fonte_rs") or (pagina_rsssf(t) or ("", ""))[1], e["rs"] or [],
                                               pub_rs)):
                if not linhas:
                    continue
                erro = []
                for x in linhas:
                    c = calc.get(x["clube"])
                    pub = f_pub(x)
                    meu = (c[:6] + [c[6] + c[7] + aj_tb.get(x["clube"], 0)]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                        "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
                erros[fonte] = erro
                if erro:
                    divergentes += 1
                else:
                    conferidas += 1
            for fonte, erro in erros.items():
                outra = [f_ for f_ in erros if f_ != fonte]
                for c, pub, meu in erro[:8]:
                    fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                    ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                    + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS or all(e_["fase"] == "Liga" for e_ in etapas)):
                for x in tb["ativos"]:
                    y = next((y for y in e["rs"] or [] if y["clube"] == x["clube"]), None)
                    pub = pub_wiki(x, pts)[:6]
                    c_ = calc.get(x["clube"])
                    if (y is None or pub_rs(y)[:6] == pub) and (c_ is None or pub != c_[:6]):
                        publicados_liga[x["clube"]] = pub
                if publicados_liga:
                    ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas em {len(publicados_liga)} clubes: a "
                                    f"classificação final fica com os números publicados (observação na linha)")
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            crits = ("saldo", "confronto", "vitorias")
            so_tb = {c: calc[c] for c in ordem_tb}
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            tent = {cr: ordenar(so_tb, aj_tb, cr, (e["base"] + e["jogos"]) if e.get("acumula") else e["jogos"], pts)
                    for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = None if e.get("acumula") else sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2   # pela tabela publicada
            n_jogos = sum(1 for j in e["jogos"] if j["especial"] != "n/p")   # (sem os anulados)
            if n_esp is not None and n_jogos != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- datas: o transfermarkt nos jogos sem data e as duas fontes contra o ogol (itens 5 e 8)
        datas_fontes(t, jogos, etapas, nomes, ocorr[t])
        if not era_ogol:
            wo_desistente(t, jogos, ocorr[t])

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        # (2008: o jogo de ouro empatado, decidido nos pênaltis)
        fin_ = sorted((j for j in jogos if j["fase"] in ("Desempate", "Desempate da final") and j["gm"] is not None
                       and (j["gm"] != j["gv"] or j.get("pen_venc"))),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc_ = u.get("pen_venc") if u["gm"] == u["gv"] else (u["m"] if u["gm"] > u["gv"] else u["v"])
            venc, perd = venc_, (u["v"] if venc_ == u["m"] else u["m"])
            if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
                i, k = ordem.index(perd), ordem.index(venc)
                ordem[i], ordem[k] = venc, perd
        # play-off do título (1982-1990): o campeão (o da lista da RSSSF, conferido com a final) e o vice (o outro finalista)
        # em 1º e 2º; os outros pela ordem da liga
        if t in PLAYOFF:
            finais_p = [j for j in jogos if j["fase"] == "Play-off · Final"]
            camp_p = clubes.esd(camp_rs.get(t, "")) if camp_rs.get(t) else None
            par = {c for j in finais_p for c in (j["m"], j["v"])}
            if camp_p not in par or len(par) != 2:
                raise SystemExit(f"{t}: campeão da RSSSF ({camp_p}) fora da final do play-off ({sorted(par)})")
            vice_p = next(iter(par - {camp_p}))
            ordem = [camp_p, vice_p] + [c for c in ordem if c not in par]
            ocorr[t].append(f"play-off do título: {camp_p} campeão e {vice_p} vice (a liga: {etapas[0]['tb']['ativos'][0]['clube']} "
                            f"em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga")
        # (os jogos do play-off ficam fora dos números da classificação: são os da liga)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
            ocorr[t].append(f"a classificação final traz os números das tabelas publicadas ({', '.join(ULTIMA_FASE[t]).lower()}), "
                            f"não a soma dos jogos")
        elif est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if e["fase"].startswith(("Grupo d", "Grupo i")) or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
        if t in ANULADOS_CLUBE and ANULADOS_CLUBE[t][0] not in ordem:   # (a matriz, antes do ogol: no fim, sem números)
            ordem.append(ANULADOS_CLUBE[t][0])
        if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] not in ordem:   # o clube dos jogos anulados, no fim, sem números
            ordem.append(ANULADOS_OGOL[t][0])
        retirados = []
        if t in RETIRADO_WO:   # o clube retirado (só com as derrotas por W.O.), no fim, sem números
            retirados = sorted({c for j in jogos for c in (j["m"], j["v"])} - set(ordem))
            ordem += retirados
        nota_ordem = ordem_oficial_empates(t, ordem, etapas, jogos, pts, ru_tbs.get(t, []), ocorr[t])
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        # (26/12/2026, parecer item 1 e D-18: só a zona de queda é rebaixamento; quem saiu da liga fora dela por
        # falência, expulsão, licença ou desistência não caiu. A zona de cada temporada em ZONA, pela RSSSF e pela
        # Wikipédia ru; o motivo das saídas em NAO_REBAIXADOS; os readmitidos da zona em READMITIDOS)
        presentes = clubes_de[prox] if prox in clubes_de else None
        zona_t = {ordem[p_ - 1] for p_ in (ZONA.get(t) or ()) if p_ <= len(ordem)}
        if t not in ZONA:
            raise SystemExit(f"{t}: sem a zona de queda (ZONA)")
        if presentes is None:   # a temporada seguinte ainda não tem jogos: a marca da Wikipédia é a zona
            zona_t |= {x["clube"] for e in etapas for x in e["tb"]["ativos"] if caiu_marca(x)}
        queda = rebaixados_comum.situacao_queda(
            ordem, zona_t, presentes, nao_rebaixados={c: m for (t_, c), m in NAO_REBAIXADOS.items() if t_ == t},
            readmitidos={c: m for (t_, c), m in READMITIDOS.items() if t_ == t})
        rebaixados = {c for c, r in queda.items() if r["rebaixado"]}
        nota_queda = {c: r["nota"] for c, r in queda.items() if r["nota"]}
        ocorr[t] += [r["ocorrencia"] for r in queda.values() if r["ocorrencia"]]
        if presentes is not None:
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
            saiu = sorted(c for c in ordem if c not in presentes and c in da_liga_t and c not in rebaixados)
            if saiu:
                ocorr[t].append(f"não estão na temporada seguinte e não caíram (fora da zona ou com o motivo em "
                                f"NAO_REBAIXADOS): {', '.join(saiu)}")
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if caiu_marca(x)}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        if t in INTERROMPIDA and t not in COM_REBAIXAMENTO:   # sem rebaixamento (o campeão foi declarado)
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if (t in INTERROMPIDA and t not in CAMPEAO_DECLARADO) or t in SEM_CAMPEAO else ordem[0]
        co_c = CO_CAMPEAO.get(t, (None, ""))[0]
        if t in SEM_CAMPEAO:
            ocorr[t].append(f"sem campeão: {SEM_CAMPEAO[t]}")
        if co_c:
            if co_c not in ordem[:2]:
                raise SystemExit(f"{t}: co-campeão {co_c} fora dos dois primeiros: {ordem[:3]}")
            ocorr[t].append(f"título dividido entre {ordem[0]} e {co_c} (D-07): {CO_CAMPEAO[t][1]}")
        nome_rs = camp_rs.get(t)
        if (nome_rs or campeao) and CAMPEAO_RSSSF.get(nome_rs, nome_rs_1(nome_rs or "", t)) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
        bonus_pk = {x["clube"]: x.get("bonus", 0) for e in etapas for x in e["tb"]["ativos"]}
        notas_tb = {c: m for (t_, c), m in NOTA_TB_TROCA.items() if t_ == t}
        for e in etapas:
            for x in e["tb"]["ativos"]:
                if x["nota"] or x["hth"]:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(x["nota"] or x["hth"]))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados_liga and (t, c) not in PONTOS_OFICIAIS:
                obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                # (o ponto a mais das vitórias nos pênaltis de 1988/89 é o da tabela: HUN1-012)
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, bonus_pk.get(c, 0)
            if c in PUBLICADOS_CONFIRMADOS.get(t, (set(), ""))[0]:   # (HUN1-010)
                x_ = next(x for e in reversed(etapas) for x in e["tb"]["ativos"] if x["clube"] == c)
                obs.append(f"números da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); os jogos da matriz somam {j_} "
                           f"jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = pub_wiki(x_, pts)[:6]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if nota_queda.get(c):   # saiu da liga sem cair, ou caiu em campo e foi readmitido (D-18)
                obs.append(nota_queda[c])
            if nota_ordem.get(c):   # a ordem da RSSSF e da Wikipédia ru no empate (item 2)
                obs.append(nota_ordem[c])
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_OGOL and c == ANULADOS_OGOL[t][0]:
                obs.append(f"sem números (resultados anulados): {ANULADOS_OGOL[t][1]}")
            if c in retirados:
                obs.append(f"sem números (fora da tabela): {RETIRADO_WO[t]}")
                j_ = v_ = e_ = d_ = gp = gc = p = b = 0
            if t in ANULADOS_CLUBE and c == ANULADOS_CLUBE[t][0]:
                obs.append(f"sem números: {ANULADOS_CLUBE[t][1]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if (t, c) in PONTOS_OFICIAIS:   # (HUN1-011)
                aj = PONTOS_OFICIAIS[(t, c)][0] - p
                obs.append(PONTOS_OFICIAIS[(t, c)][1])
            if (t, c) in PUNICAO_DEVOLVIDA:
                obs.append(PUNICAO_DEVOLVIDA[(t, c)])
            if c == co_c:
                obs.insert(0, "co-campeão (título dividido; D-07)")
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 99, j["data"] or "",
                                      j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            hora = j["hora"]
            if not hora and x and x.get("hora"):
                hora = fuso.hora_local(x["data"], x["hora"], "football-data", SLUG)
            elif not hora and e:
                local = e["utc"].astimezone(LOCAL)
                if local.date().isoformat() == j["data"]:
                    hora = local.strftime("%H:%M")
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis"
                                                   + (" (o vencedor ganhou 2 pontos e o perdedor 1)" if t in PENALTIS else
                                                      f" ({j.get('pen_venc')} campeão)")) if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio"), "cidade": (e or {}).get("cidade"),
                "publico": (e or {}).get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": bool(j.get("dois"))})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            lado_de = {"home": j["m"], "away": j["v"]}
            if e and e["lances"] and not j["especial"]:
                vistos = set()
                lances = [l for l in e["lances"] if not ((k_ := (l["tipo"], l["minuto"], l["lado"], tuple(l["jogadores"] or ()),
                                                                 l["gol"], l["amarelo"], l["vermelho"])) in vistos or vistos.add(k_))]
                gl = [l for l in lances if l["gol"]]
                if all(l["lado"] in lado_de for l in gl) and \
                        (sum(l["lado"] == "home" for l in gl), sum(l["lado"] == "away" for l in gl)) == (j["gm"], j["gv"]):
                    for l in gl:
                        mi, ac = minuto(l["minuto"])
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                            "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                            "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal",
                                            "fonte": "ESPN"})
                    autor_ano += len(gl)
                for l in lances:
                    if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado_de:
                        mi, ac = minuto(l["minuto"])
                        tab["cartoes"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                               "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                               "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
            elif j.get("autores_rs"):
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("autores_fonte", "RSSSF")})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if reg and all(j["rodada"] for j in reg) and len({j["grupo"] for j in reg}) == 1:   # (e os anos com a RSSSF)
            jogos_r, jogos = jogos, reg
            e0 = etapas[0]
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, ajuste, e0["criterio"], ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + ajuste.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
            jogos = jogos_r

        # ---- edição, fases, conferência
        for (t_, c), v in PUNICAO_FONTE.items():
            if t_ == t:
                punicao[c] = punicao.get(c, 0) + v
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        metade = t in METADE
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de "
            "rebaixamento (a diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": FORMATO_TEXTO.get(t, est["formato"]) + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao and not co_c else None,
            "co_campeao": clubes.exibicao(co_c) if co_c else None,
            "fontes": ((("Wikipédia + ogol + RSSSF" if t in ogol else "Wikipédia + RSSSF") if t in MATRIZ_COM_DATAS_OGOL else
                        "RSSSF + Wikipédia" if etapas else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else ""))
                      + (" + transfermarkt" if any("transfermarkt" in (j.get("fonte") or "") for j in jogos) else ""),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols",
                    "vitorias": "pontos, número de vitórias, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] not in fases_ed:
                n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
                liga_ = e["fase"] in ("Liga", "Fase regular")
                fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                                       "num_grupos": None if liga_ else n_g, "formato_serie": "pontos_corridos",
                                       "criterio": crit_txt[e.get("criterio", "saldo")] +
                                       ("; pontos acumulados com a fase regular" if e.get("acumula") else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f in fases_ed:
                continue
            if f.startswith(("Grupo", "Fase regional")):   # grupo sem tabela publicada
                grupo_ = f.startswith("Grupo")
                fases_ed[f] = {"temporada": t, "fase": f, "tipo": "grupos" if grupo_ else "mata_mata",
                               "num_grupos": 1 if grupo_ else None,
                               "formato_serie": "pontos_corridos" if grupo_ else "jogo_unico",
                               "criterio": "pontos, saldo de gols" if grupo_ else "jogo único; empate, jogo extra"}
                continue
            ida_volta = f.startswith("Play-off")
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        # jogos esperados pela tabela publicada (só nas temporadas de uma fase sem a fase nacional e sem desempates): a ficha
        # lista as temporadas com jogos a menos ou a mais (HUN1-020)
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and t not in FASE_NACIONAL and not any(j["fase"] != etapas[0]["fase"] for j in jogos)
                     else None)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": (f"campeão {clubes.exibicao(campeao)}" if campeao else
                                                  "sem campeão") + (f" e {clubes.exibicao(co_c)} (título dividido)" if co_c else "")
                                   + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           (clubes.exibicao(campeao) + (f" e {clubes.exibicao(co_c)}" if co_c else "")) if campeao else
                           "— (sem campeão)",
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao or '—'}", flush=True)

    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    for (t, c), n in NOME_SEM_TABELA.items():   # (os clubes sem linha na tabela da Wikipédia: Batyr 2000, Ertis 2020)
        NOME_TABELA[c].setdefault(t, n)
    EPOCAS.update(epocas_comum.epocas(NOME_TABELA, exibicao=clubes.exibicao, cidades=lambda c: [clubes.cidade(c)],
                                      ordem=TEMPORADAS_ORDEM.get, ignorar=EPOCA_IGNORAR))
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "KAZ", "nome": "Cazaquistão", "confederacao": "UEFA"}]
    CLASSIF_FINAL.extend(tab["classificacao_final"])
    tab["artilheiros"] = artilheiros(ocorr)
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(x["clube"])
    for a in tab["artilheiros"]:   # "Tirol", "Innsbruck", "Linz": o membro da família que está na classificação da temporada
        cs = da_liga.get(a["temporada"], set())
        if a["clube"] and cs and a["clube"] not in cs:
            alt = [c for c in clubes.familia(a["clube"]) if c in cs]
            if len(alt) == 1:
                a["clube"] = clubes.exibicao(alt[0])
    gravar(PACOTE, COMPETICAO, tab)
    obs_clubes()
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


# o nome do clube na 1ª tabela da Wikipédia de cada temporada: chave -> {temporada: nome}
NOME_TABELA: dict[str, dict[str, str]] = defaultdict(dict)


# o nome dos clubes que ficam fora da tabela da Wikipédia (os resultados anulados), pela RSSSF e pela Wikipédia ru:
# (temporada, chave) -> nome da época (KAZ1-019)
NOME_SEM_TABELA: dict[tuple, str] = {
    ("1993", "Okzhetpes"): "Kokshetau",          # (Wikipédia ru 1993: "«Кокшетау» (Кокшетау)")
    ("2000", "Ekibastuzets"): "Batyr",           # (RSSSF, kaz00.html: "Batyr Ekibastuz"; Wikipédia ru 2000: "«Батыр»")
    ("2020", "Irtysh Pavlodar"): "Ertis",        # (RSSSF, kaz2020.html: "Yertis Pavlodar"; o nome cazaque do Irtysh)
}
# nomes da tabela que não são de época (epocas.epocas, ignorar): {nome de exibição: [nomes]}
EPOCA_IGNORAR: dict[str, list[str]] = {}


def obs_clubes() -> None:
    """A coluna `observacao` do clubes.csv (o carregador a lê; o pacote.py comum não a grava): o Zhiger (Shymkent) e o
    Dostyk (Almaty), as chaves fora dos artigos da Wikipédia (clubes_kaz.OBSERVACAO)."""
    arq = PACOTE / "clubes.csv"
    with open(arq, encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    with open(arq, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]) + ["observacao"])
        w.writeheader()
        for x in linhas:
            w.writerow(dict(x, observacao=clubes.OBSERVACAO.get(x["clube"], "")))


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Cazaque — coleta de dados", "",
        "Gerado por `python coleta/kaz-1/importar.py`. Pacote em `data/coleta/kaz-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1992 a 2026: a liga do Cazaquistão independente, os 35 títulos da RSSSF (\"as "
        "independent championship\", kazchamp.html), um por ano civil, com todas as fases de cada edição e os jogos de ouro "
        "pelo título de 1997, 2000 e 2008 (fase \"Desempate\"). 2020 foi interrompida pela covid e retomada, com o Kairat "
        "campeão reconhecido. Ficam de fora a liga da RSS Cazaque (1936 a 1991), as barragens com a 1ª Liga e 2027 (escopo A, "
        "Guilherme, 23/12/2026).", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols, {len(tab['clubes'])} clubes, "
        f"{len(tab['artilheiros'])} artilheiros ({len({a['temporada'] for a in tab['artilheiros']})} temporadas). "
        "Sem a ESPN e sem o football-data (não têm a liga cazaque): sem cartões; os autores dos gols pelas rodadas da RSSSF "
        "(2000 a 2007, 2022 a 2026) e pelas fichas dos 3 jogos de ouro.", "",
        "**Fontes:**",
        "- ogol (zerozero, \"liga-cazaque\"): base dos jogos desde 2007, com data, hora (convertida do horário de "
        "Brasília para a hora local) e rodada (as edições de 1992 a 2006 vêm vazias); calendários em `data/cache/ogol-kaz-1/`. 2020: os jogos "
        "\"ANU\" (a tabela cancelada pela covid e os 2 do Ertis) ficam fora; 2024: os 26 \"ANU\" do FK Aksu, que não jogou, "
        "também (`ANU_FORA`);",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a "
        "jogo) e as tabelas (ordem oficial, punições, notas); as fichas dos jogos de ouro; em 2010 e 2011, a tabela da 2ª "
        "fase vem inteira, com a linha que separa os grupos (\"split6\"), e o importador a divide nos dois grupos;",
        "- RSSSF: a página de cada temporada (tablesk/kaz92.html a kaz09.html, kaz2010.html a kaz2026.html, umas em UTF-16): "
        "as tabelas; de 1992 a 1994, as matrizes (\"Crosstable\"), como 3ª fonte dos placares da matriz da Wikipédia "
        "(`casar_cruzada`); de 1997 a 2006, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar "
        "quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, o voto na conferência do ogol e os resultados "
        "dados fora de campo (\"awd\", \"Technical result\"), e a data de cada jogo, para conferir a do ogol; a lista de "
        "campeões (kazchamp.html). Não há lista de artilheiros da liga;",
        "- Wikipédia ru (3ª fonte da ex-URSS, parecer de 26/12/2026; `data/coleta/kaz-1/wikipedia_ru/`, as páginas que a "
        "revisão baixou): a tabela de cada temporada (a ordem nos empates em pontos, com a RSSSF: `ordem_oficial_empates`), "
        "a matriz (2011: Aktobe 1-1 Astana), a seção \"Изменения\" (quem saiu da liga e por quê: `NAO_REBAIXADOS`, "
        "`READMITIDOS`) e a tabela \"Призёры по годам\" (os artilheiros);",
        "- transfermarkt (KAS1, saison_id = ano - 1; `data/coleta/kaz-1/transfermarkt/`, o calendário de cada temporada): a "
        "data dos jogos sem data (de 1992 a 2006, casados pelo par e pelo placar; o mando invertido do transfermarkt não dá "
        "a data) e o voto contra a data do ogol, com a RSSSF (`datas_fontes`); 11 placares de 1996, 1999 e 2006 "
        "(`CORRIGE_MATRIZ`, KAZ1-007).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1); quando a matriz e a RSSSF concordam contra o ogol num "
        "par, o par inteiro é conferido pelo `datas.corrigir_par`: primeiro a troca de mando (o mesmo jogo visto do outro "
        "lado), só depois a de placar (2009, KAZ1-013). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só "
        "quando fecha melhor com as tabelas. W.O. pela nota da matriz (\"Match awarded.\", \"turned into a 0–3 win\"): "
        "\"awd\" (`fora_de_campo`). Data do ogol: quando o transfermarkt e a RSSSF dão o mesmo dia, outro, fica o delas "
        "(o ogol dá a data da rodada nos jogos adiados), sem a hora do ogol. Rebaixado = só a zona de queda (D-18; `ZONA`, "
        "pela RSSSF e pela Wikipédia ru): quem saiu da liga fora dela (falência, desistência, fusão, expulsão, licença) não "
        "caiu (`NAO_REBAIXADOS`); quem estava na zona e ficou é \"rebaixado em campo, readmitido\" (`READMITIDOS`, D-18 d). "
        "Ordem: a da Wikipédia en, menos nos empates em pontos em que a RSSSF e a Wikipédia ru concordam noutra "
        "(`ordem_oficial_empates`; a trava \"pontos fora de ordem\" do testar_carga, com --estrito, não acusa nada). Clube "
        "com os resultados anulados (o Kokshetau em 1993, o Batyr em 2000, o Ertis em 2020): os jogos ficam fora e ele no "
        "fim da classificação, sem números. Artilheiros: só com a Wikipédia ru e a en de acordo (D-75). D-228, D-245 e D-246 "
        "(intervalo de datas e dia incerto da RSSSF): as rodadas da liga cazaque na RSSSF não têm intervalo nem dia com "
        "\"?\" (os colchetes de duas datas são da copa, em ida e volta). Pontos: 2 por vitória de 1992 a 1994, 3 desde "
        "1995.", "",
        "**Formatos:** pontos corridos na maior parte das edições. 1992: grupos A (11) e B (13) e depois o grupo do título "
        "(1º a 14º) e o de rebaixamento (15º a 24º), cada clube contra os do outro grupo, levando os jogos da 1ª fase contra "
        "os do mesmo grupo. 1993: grupos A (13) e B (12) e depois o grupo do título (12) e o de rebaixamento (13), que "
        "recomeçam do zero (a classificação final usa as tabelas publicadas dos grupos finais: `ULTIMA_FASE`). 2002, 2010, "
        "2011 e 2013 a 2016: 1ª fase de 12 (22 rodadas) e os grupos do título e de rebaixamento (6 cada, mais 10 rodadas); em "
        "2002 e 2010 os pontos inteiros, em 2011 e 2013 a 2016 a metade (arredondada para cima). 2017 a 2019: três turnos "
        "(33 rodadas). Jogos de ouro: 1997 (Irtysh 1-0 Taraz), 2000 (Zhenis 2-0 Access GoldenGrain) e 2008 (Aktobe 1-1 Tobol, "
        "4-2 nos pênaltis).", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += ["## Artilheiros", "",
            f"{len(tab['artilheiros'])} artilheiros em {len({a['temporada'] for a in tab['artilheiros']})} temporadas, pela "
            "tabela \"Призёры по годам\" da Wikipédia ru e pela seção \"Top scorers\" da página de cada temporada na "
            "Wikipédia en (ou, quando ela não confere, pela tabela \"Kazakhstan League Seasons\" do artigo da liga), com o "
            "mesmo clube e os mesmos gols (D-75). Sem artilheiro, ou com a escolha explicada:", ""]
    out += [f"- {o}" for o in ocorr.get("artilheiros", [])] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_kaz.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026: o FC Astana-1964 e o FC Astana-64 com o FC "
        "Zhenis (o \"FK Astana (1964)\" da RSSSF, campeão em 2000, 2001 e 2006, e o Zhenis/Jenis de 2024 a 2026); o FC "
        "Astana de 2009 (o Lokomotiv Astana) à parte; o Spartak Semey e o Elimai com o Yelimay; o Bolat com o Shakhter-Bulat; "
        "o Esil Bogatyr com o Kyzylzhar; o Energetik-2 com o Ekibastuz (o Ekibastuzets é outro artigo); o FC Almaty com o "
        "Alma-Ata; o Yassi com o Turkestan. O CSKA Kairat de 1998 a 2000 liga ao FC CSKA Almaty, à parte do Kairat.",
        "- Exceção aprovada (Guilherme, 23/12/2026): o artigo FC Ordabasy cobre o Zhiger e a linha SKIF-Ordabasy/Tomiris, "
        "que jogaram juntos de 1992 a 2000 e se fundiram no Dostyk em 2000: o Ordabasy fica com a linha do SKIF e o Zhiger "
        "ganha a chave \"Zhiger (Shymkent)\" (com a observação no clubes.csv). O \"FC Dostyk\" de 1993 (link para a lista "
        "de finais da copa) é o \"Dostyk (Almaty)\"; o \"FC Nasha Kampaniya\" (1998) é link vermelho.",
        "- Refundações e times juntos no artigo da Wikipédia en (Guilherme, 26/12/2026; D-230: refundação = outro clube): o "
        "time de Shortandy/Stepnogorsk de 1997 a 1999 (Avtomobilist, Khimik, Akmola) é o \"Akmola (Stepnogorsk)\", à parte "
        "do Okzhetpes de Kokshetau, e caiu em 1999 (D-239, KAZ1-005); o Elimai de 2024 a 2026 (clube de 2022) é o "
        "\"Elimai\", à parte do Yelimay/Spartak Semey (D-233, KAZ1-021). O Altai de Oskemen aparece como \"Altai (Oskemen)\" "
        "(D-35: o banco tem o \"Al-Tai\" da ksa-1; KAZ1-015).",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`, com as grafias "
        "da RSSSF: \"Qayrat\", \"Tobil\", \"Yertis\", \"Oqjetpes\" e, desde 2022, \"Qızıljar\", \"Şaxtyor\"); os nomes "
        "curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`); o \"Kayrat\" das rodadas de 1998 é o "
        "CSKA Kairat (`RSSSF_APELIDOS_T`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv` (também os do transfermarkt); "
        "os nomes de época (D-03), pelas tabelas da Wikipédia e pelo leitor comum `epocas.py` (o nome que traz palavra nova "
        "ou não tem a palavra principal da chave: Aktobe-Lento, Bolat, Batyr), também (\"epoca:\").", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1992 a 1996:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF não dá o dia; "
        "o transfermarkt dá a data de quase todos (casados pelo par e pelo placar), menos os que ele tem com o mando "
        "invertido (1992 a 1996), os da 2ª fase de 1992 e 1993 que ele mistura com a 1ª, e os que dariam a um clube dois "
        "jogos no mesmo dia (ocorrências de cada temporada).",
        "- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores de 1997 a 2007 e "
        "de 2022 a 2026 (fonte possível para depois).",
        "- **Matrizes que não fecham com as tabelas (1992 a 1995, 2002):** sem rodadas da RSSSF (ou com poucas), a "
        "classificação final fica com os números publicados nos clubes em que a soma dos jogos não fecha (observação na "
        "linha). 1996, 1999 e 2006 fecham com os 11 placares do transfermarkt (KAZ1-007); em 2006 sobra o Ekibastuz na "
        "tabela da RSSSF (\"6-10-16\", erro de digitação: as outras dão 6-8-16).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
