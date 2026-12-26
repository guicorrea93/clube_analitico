"""Monta o pacote do campeonato húngaro (hun-1), 1901 a 2025/26, e o relatório docs/coleta/hun-1.md.

Base dos jogos: de 1901 a 1999/00, a matriz de resultados da Wikipédia (en) de cada temporada, sem data (o ogol só tem os
jogos desde 2000/01; a ESPN e o football-data não têm a liga); desde 2000/01, o calendário do ogol (data, hora e
rodada), o clube pelo código do ogol, conferido com a matriz da Wikipédia.
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (as páginas por década, honghist1900 a honghist1980, e a
de cada temporada desde 1992/93), casadas pelo nome e pelos números.
Campeões: RSSSF (hongchamp.html); artilheiros: RSSSF (hongtops.html). Sem autores dos gols e cartões.

Pontos: 2-1-0, com 3 pontos por vitória em 1988/89 (empate decidido nos pênaltis: 2 ao vencedor e 1 ao perdedor), em
1989/90 e desde 1994/95.

Escopo (Guilherme, 09/12/2026): ver coleta/hun-1/edicoes.py.

Uso: python coleta/hun-1/importar.py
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

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
sys.path.append(str(AQUI.parent / "cze-1"))   # leitor das páginas de temporada da RSSSF (mesmo formato)
import clubes_hun as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import epocas  # noqa: E402
import fuso  # noqa: E402
import intervalos  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_cze as rsssf  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import DADOS, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio, nome_oficial, wiki_titulo  # noqa: E402
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "hun-1.md"
LOCAL = fuso.fuso("hun-1")   # fuso dos jogos (FUSO_LIGA de coleta/comum-europa/fuso.py)
# hora (PE-T1): de onde veio a hora local de cada jogo, a conferência entre as fontes e as horas do ogol que ficam de fora
N_HORA: Counter = Counter()
CONF_HORA: Counter = Counter()
MARCAS: dict = defaultdict(list)   # (temporada, "dia" ou "fora") -> jogos
OGOL_HORA_LOCAL: set = set()   # temporadas em que o ogol já dá a hora local (nenhuma nesta liga)


def hora_ogol(data: str | None, hora: str | None, t: str, jogo: str) -> str | None:
    """Hora local pela hora do ogol, ou None. O ogol dá a hora no horário de Brasília (conferido com a ESPN).
    Fora de 08:00-22:59 locais, ou em outro dia, é a marca de hora desconhecida do ogol (o 00:00 de Lisboa, que ele mostra
    como 19:00 a 22:00 de Brasília, ou o 00:00 das temporadas antigas): fica sem hora, contada em MARCAS."""
    if not data or not hora:
        return None
    if t in OGOL_HORA_LOCAL:
        local = hora[:5]
    elif fuso.mudou_dia(data, hora, "ogol", "hun-1"):
        MARCAS[(t, "dia")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    else:
        local = fuso.hora_local(data, hora, "ogol", "hun-1")
    if not local or not "08:00" <= local < "23:00":
        MARCAS[(t, "fora")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    return local


def contar_hora(hora_e: str | None, hora_o: str | None, hora_f: str | None) -> None:
    N_HORA["espn" if hora_e else "ogol" if hora_o else "football-data" if hora_f else "sem"] += 1
    for (a, ha), (b, hb) in ((("ogol", hora_o), ("ESPN", hora_e)), (("football-data", hora_f), ("ESPN", hora_e)),
                             (("ogol", hora_o), ("football-data", hora_f))):
        if ha and hb:
            CONF_HORA[(a, b, ha == hb)] += 1


def texto_hora() -> str:
    """Parágrafo do relatório sobre a hora."""
    de = [f"{N_HORA[k]} {txt}" for k, txt in (("espn", "pela ESPN (em UTC)"), ("ogol", "pelo ogol (no horário de Brasília)"),
                                             ("football-data", "pelo football-data (no horário do Reino Unido)"))
          if N_HORA[k]]
    conf = []
    for a, b in (("ogol", "ESPN"), ("football-data", "ESPN"), ("ogol", "football-data")):
        n = CONF_HORA[(a, b, True)] + CONF_HORA[(a, b, False)]
        if n:
            conf.append(f"{a} e {b} dão a mesma hora em {CONF_HORA[(a, b, True)]} de {n} jogos")
    dia = sum(len(v) for (t, k), v in MARCAS.items() if k == "dia")
    fora = sum(len(v) for (t, k), v in MARCAS.items() if k == "fora")
    txt = (f"**Hora:** a hora local do jogo, no horário de Budapeste (`{LOCAL.key}`; PE-T1): "
           f"{', '.join(de) or 'nenhuma'}, convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o "
           f"ogol; depois, o football-data.")
    if conf:
        txt += f" Conferência: {'; '.join(conf)}."
    if dia or fora:
        partes = [f"{dia} {'passa' if dia == 1 else 'passam'} da meia-noite no horário local"] if dia else []
        partes += [f"{fora} {'cai' if fora == 1 else 'caem'} antes das 08:00 ou depois das 22:59"] if fora else []
        txt += (f" {dia + fora} horas do ogol ficam de fora ({' e '.join(partes)}): é a marca de hora desconhecida do "
                f"ogol.")
    return txt


DOIS, TRES = (2, 1, 0), (3, 1, 0)
TRES_PONTOS = {"1988/89", "1989/90"}   # e desde 1994/95
PENALTIS: set = {"1988/89"}   # empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Segunda fase": 3, "Grupo do título": 4,
               "Grupo de rebaixamento": 6, "Desempate": 7, "Desempate do título": 8, "Campeonato nacional · Quartas de final": 8,
               "Campeonato nacional · Semifinal": 9, "Final nacional": 10, "Play-off de colocação": 9, "Final": 10,
               "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
# (HUN1-008: datas do ogol erradas, pelo transfermarkt e, onde tem, pela RSSSF; os 4 de 2013/14 com data de julho de 2014,
# depois do fim da temporada)
_TM = "transfermarkt"
CORRIGE_OGOL: dict[str, tuple] = {
    "3301901": ("2014-03-16", 1, 0, f"o ogol dá 2014-07-26, depois do fim da temporada; data do {_TM}"),
    "3301909": ("2014-03-23", 0, 0, f"o ogol dá 2014-07-26, depois do fim da temporada; data do {_TM}"),
    "3301918": ("2014-03-29", 2, 3, f"o ogol dá 2014-07-26, depois do fim da temporada; data do {_TM}"),
    "3301916": ("2014-03-30", 1, 0, f"o ogol dá 2014-07-26, depois do fim da temporada; data do {_TM}"),
    "182764": ("2005-04-20", 2, 3, f"o ogol dá 2005-03-12; data do {_TM} e da RSSSF"),
    "268599": ("2007-07-29", 1, 0, f"o ogol dá 2007-08-29; data do {_TM}"),
    "469693": ("2009-05-13", 3, 3, f"o ogol dá 2009-04-29; data do {_TM}"),
    "4549093": ("2015-10-03", 1, 1, f"o ogol dá 2015-10-27; data do {_TM} e da RSSSF"),
    "4549106": ("2015-10-24", 1, 0, f"o ogol dá 2015-10-28; data do {_TM} e da RSSSF"),
    "4549185": ("2016-03-19", 1, 0, f"o ogol dá 2016-04-12; data do {_TM} e da RSSSF"),
    # RC5-126: 1ª rodada do grupo de rebaixamento de 2001/02 (RSSSF hong02: "Round 34 [May 3] Sopron 2-2 Vasas")
    "12724091": ("2002-05-03", 2, 2, f"o ogol dá 2002-05-13; data da RSSSF (rodada 34, 3 de maio) e do {_TM}"),
}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada (HUN1-007): id -> (mandante, visitante, gols,
# gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {
    "9404435": ("Kisvárda", "Videoton", 1, 2, "o ogol dá Videoton 1-2 Kisvárda; transfermarkt e RSSSF dão Kisvárda 1-2 "
                "Fehérvár, que fecha as tabelas da Wikipédia e da RSSSF (Videoton 54, Kisvárda 31)"),
}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que o transfermarkt confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {
    "7571142": "o transfermarkt confirma o mando do ogol (Videoton 1-1 Puskás Akadémia, 15/12/2020, rodada 15); a matriz da "
               "Wikipédia põe o empate no outro mando",
}
# rodada do ogol trocada (HUN1-022): id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {
    "7571182": (22, "o ogol dá a rodada 33; rodada da RSSSF (a data é a do ogol)"),
    "7571116": (33, "o ogol dá a rodada 22; rodada da RSSSF (a data é a do ogol)"),
    # RC5-127: mais 8 pares com as rodadas dos dois turnos trocadas no ogol (a data é a do ogol), pelo transfermarkt e pela
    # RSSSF; Honvéd 1-2 Újpest de 2015/16 é a 16ª pelo transfermarkt (a RSSSF dá 15, mas Honvéd e Újpest já jogam a 15ª
    # em 1-2/12/2015, e a 16ª de 21/11 só tem 5 jogos sem ele)
    "4291214": (12, f"o ogol dá a rodada 27; rodada do {_TM} e da RSSSF"),
    "3579542": (27, f"o ogol dá a rodada 12; rodada do {_TM} e da RSSSF"),
    "4549123": (5, f"o ogol dá a rodada 16; rodada do {_TM} e da RSSSF"),
    "4549057": (16, f"o ogol dá a rodada 5; rodada do {_TM} (a RSSSF dá 15, mas os dois clubes já jogam a 15ª em "
                    f"1-2/12/2015)"),
    "4549174": (13, f"o ogol dá a rodada 24; rodada do {_TM} e da RSSSF"),
    "4549105": (24, f"o ogol dá a rodada 13; rodada do {_TM} e da RSSSF"),
    "4549181": (19, f"o ogol dá a rodada 26; rodada do {_TM} e da RSSSF"),
    "4549144": (26, f"o ogol dá a rodada 19; rodada do {_TM} e da RSSSF"),
    "7571065": (2, f"o ogol dá a rodada 13; rodada do {_TM} e da RSSSF"),
    "7570999": (13, f"o ogol dá a rodada 2; rodada do {_TM} e da RSSSF"),
    "7571142": (15, f"o ogol dá a rodada 26; rodada do {_TM} e da RSSSF"),
    "7571076": (26, f"o ogol dá a rodada 15; rodada do {_TM} e da RSSSF"),
    "9404496": (8, f"o ogol dá a rodada 19; rodada do {_TM} e da RSSSF"),
    "9404435": (19, f"o ogol dá a rodada 8; rodada do {_TM} e da RSSSF"),
    "11047977": (4, f"o ogol dá a rodada 15; rodada do {_TM}"),
    "11047911": (15, f"o ogol dá a rodada 4; rodada do {_TM}"),
}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos
FASES_OGOL = {"1R", "2R", "QF", "SF", "F"}
ARTILHEIROS_NOME: dict[str, str] = {"József Jeszmaás": "József Jeszmás"}   # erro de digitação da RSSSF (HUN1-018)
# nome da lista de campeões da RSSSF que o cadastro lê como outro clube ("Bástya" de 1951 é o MTK; o de 1926-1931, o
# Szegedi AK)
CAMPEAO_RSSSF = {"Bastya": "MTK"}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; HUN1-004): o motivo, pelas notas das tabelas do
# magyarfutball.hu (que marca em vermelho quem sai da divisão por qualquer motivo), da RSSSF e da Wikipédia
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1902", "Budapesti SC"): "não está em 1903, quando a 1ª divisão passou de 5 para 8 clubes; as fontes (Wikipédia, "
                              "RSSSF, magyarfutball) não dizem por quê (o clube acabou em 1905, pela en.wikipedia)",
    ("1904", "BTC"): "não se inscreveu para 1905, alegando os compromissos internacionais (magyarfutball, 1905)",
    ("1905", "Postás"): "deixou a federação e o campeonato depois que o título de 1905 lhe foi tirado na mesa "
                        "(magyarfutball, 1906/07)",
    ("1925/26", "BEAC"): "amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o magyarfutball "
                         "não o marca como saído)",
    ("1925/26", "Erzsébeti TC"): "amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o "
                                 "magyarfutball não o marca como saído)",
    ("1925/26", "Törekvés"): "amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o "
                             "magyarfutball não o marca como saído)",
    ("1938/39", "Phöbus"): "8º de 14; em 1939 o Phöbus FC virou Phöbus SE e não jogou 1939/40 (en.wikipedia; o magyarfutball "
                           "não o marca como saído)",
    ("1939/40", "MTK"): "o clube (Hungária) foi dissolvido em 1940 pelas leis antijudaicas e voltou em 1945 (o "
                        "magyarfutball não o marca como saído)",
    ("1948/49", "Szentlőrinci AC"): "fundiu-se com o Postás SE (magyarfutball)",
    ("1949/50", "Gamma FC"): "o Teherfuvar MSE fundiu-se com o Előre SE, que por isso ficou na NB I em 1950 (magyarfutball)",
    ("1953", "Szegedi Honvéd"): "extinto em 22/12/1953; a vaga na NB I passou ao Szegedi Haladás (magyarfutball)",
    ("1973/74", "Vörös Meteor"): "começou 1974/75 e fundiu-se com o MTK no meio da temporada (magyarfutball)",
    ("1998/99", "Gázszer"): "jogou 1999/00 até a 17ª rodada e vendeu a vaga ao Pécsi MFC (magyarfutball; D-70)",
    ("2003/04", "Siófok"): "fusão: o Balaton FC (Siófok) fundiu-se com o Diósgyőri VTK, que seguiu em Miskolc como DVTK "
                           "(RSSSF; D-73)",
    # parecer da revisão de 26/12/2026 (item 1, D-18): expulsão e falta de licença fora da zona de queda não são queda
    ("2005/06", "Ferencváros"): "expulso da 1ª divisão: a licença de 2006/07 foi retirada em 25/07/2006, três dias antes do "
                                "início da temporada, por não cumprir as exigências financeiras (RSSSF hong06: \"Expelled\"; "
                                "o Vasas, 15º, ficou com a vaga)",
    ("2014/15", "Győri ETO"): "não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: \"Denied Licence\"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)",
    ("2014/15", "Kecskemét"): "não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: \"Denied Licence\"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)",
    ("2014/15", "Pécsi MFC"): "não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: \"Denied Licence\"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)",
    ("2014/15", "Nyíregyháza"): "não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: \"Denied Licence\"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)",
}
# na zona de queda e na temporada seguinte (D-18 d): sem a marca, com "rebaixado em campo, readmitido: <motivo>"
READMITIDOS: dict[tuple, str] = {
    ("2005/06", "Vasas"): "ficou com a vaga do Ferencváros, expulso sem a licença (RSSSF hong06: \"Reprieved\")",
}
# nomes de época (D-03, item 6 do parecer de 26/12/2026): {chave: {temporada: nome na tabela da Wikipédia}}, para
# epocas.epocas() (módulo comum); vão no nomes_fonte como "epoca:<nome>:<faixa>"
NOME_TABELA: dict[str, dict[str, str]] = defaultdict(dict)
# nomes da tabela que a regra comum toma por época e não são (a conferência à mão): {exibição: [nomes]}; a sigla por
# extenso ("Budapesti AK" é o BAK, "FTC" é o Ferencváros) e o nome de hoje mais longo que o de exibição ("Debreceni VSC")
EPOCAS_IGNORAR: dict[str, list[str]] = {
    "BAK": ["Budapesti AK"], "BTC": ["Budapesti TC"], "MAFC": ["Műegyetemi AFC"], "MÚE": ["Magyar Úszó Egylet"],
    "VAC": ["Vívó és Atlétikai Club"], "Ferencváros": ["FTC"], "Zalaegerszeg": ["ZTE"], "Debrecen": ["Debreceni VSC"],
    "Diósgyőr": ["Diósgyőri VTK"], "Kaposvár": ["Kaposvári Rákóczi"], "Komló": ["Komlói Bányász SK"],
    "PVSK": ["Pécsi Vasutas SK"], "REAC": ["Rákospalota"], "Salgótarján": ["Salgótarjáni BTC"],
    "Szegedi VSE": ["Szegedi Tisza Vasutas SE"], "MÁVAG": ["MÁV Gépgyári SK"], "Békéscsaba": ["Békéscsabai Előre"],
}
# temporada seguinte fora do escopo (1944 e 1956, abandonadas): quem caiu, pela marca do magyarfutball (HUN1-021)
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {
    "1943/44": ({"Vasas", "Szegedi VSE", "Elektromos", "BKV Előre"},
                "caiu (magyarfutball); a NB I de 1944 foi abandonada e não está no pacote"),
    "1955": ({"Győri ETO", "Diósgyőr", "Tungsram", "Szolnoki Légierő"},
             "caiu (magyarfutball); a NB I de 1956 foi abandonada e não está no pacote"),
}
# clube cujos jogos da matriz não fecham e cujos números publicados a Wikipédia e o magyarfutball confirmam (a RSSSF não
# tem a tabela do grupo): fica com os publicados (HUN1-010)
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {
    "1970": ({"Diósgyőr", "Tatabánya"}, "a tabela do grupo A na Wikipédia e no magyarfutball"),
}
# pontos oficiais que a Wikipédia não tem e que a RSSSF e o magyarfutball confirmam (a regra do HUN1-011: punição que falta
# na Wikipédia só entra com a 3ª fonte): (temporada, clube) -> (pontos oficiais, motivo). A posição não muda
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {
    ("1971/72", "Ferencváros"): (36, "a Wikipédia desconta 2 pontos, que a RSSSF e o magyarfutball não descontam (só o MTK e "
                                     "o Vörös Meteor perderam 2)"),
    ("1983/84", "Honvéd"): (39, "5 pontos a menos (punição) e o jogo com o Volán anulado, 0-0 sem pontos (magyarfutball; a "
                                "Wikipédia não tem a punição)"),
    ("1983/84", "Volán"): (24, "o jogo com o Honvéd anulado, 0-0 sem pontos (magyarfutball)"),
    ("1983/84", "Nyíregyháza"): (23, "o jogo com o Diósgyőr anulado, 0-0 sem pontos (magyarfutball, que dá 8-8-14)"),
    ("1983/84", "Diósgyőr"): (12, "o jogo com o Nyíregyháza anulado, 0-0 sem pontos (magyarfutball, que dá 2-9-19)"),
    ("1994/95", "SFAC Sopron"): (25, "3 pontos a menos (punição; RSSSF e magyarfutball, que a Wikipédia não tem)"),
    ("1998/99", "BVSC"): (26, "1 ponto a menos (punição; RSSSF e magyarfutball, que a Wikipédia não tem)"),
    ("1999/00", "Siófok"): (25, "3 pontos a menos (punição; RSSSF e magyarfutball, que a Wikipédia não tem)"),
}
# jogos anulados pela federação e registrados 0-0 sem pontos, que a matriz da Wikipédia deixa vazios ("–") (HUN1-011)
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {
    "1983/84": [("Volán", "Honvéd", "resultado de campo anulado pela federação; registrado 0-0, sem pontos para os dois "
                                    "(magyarfutball; na matriz da Wikipédia, \"–\" com a nota \"declared void, no points "
                                    "for both teams\")"),
                ("Diósgyőr", "Nyíregyháza", "resultado de campo anulado pela federação; registrado 0-0, sem pontos para os "
                                            "dois (magyarfutball; na matriz da Wikipédia, \"–\" com a nota \"declared "
                                            "void\")")],
}
# vencedor dos pênaltis de 1988/89 trocado na matriz: (temporada, mandante, visitante) -> (vencedor, motivo) (HUN1-012)
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {
    ("1988/89", "Békéscsaba", "Ferencváros"): ("Békéscsaba", "a matriz da Wikipédia dá 4-5 para o Ferencváros, mas as "
                                                             "tabelas da Wikipédia e do magyarfutball contam 4 vitórias nos "
                                                             "pênaltis do Ferencváros (59 pontos) e uma a mais do Békéscsaba "
                                                             "(46); o placar dos pênaltis não está nas fontes"),
}
# punição da tabela da Wikipédia que depois foi desfeita: (temporada, clube) -> motivo (HUN1-020)
PUNICAO_DEVOLVIDA: dict[tuple, str] = {
    ("2001/02", "Dunaújváros FC"): "os 6 pontos descontados foram devolvidos (RSSSF: \"Dunaferr apparently had their 6 points "
                                   "reinstated\"); os pontos da tabela já não têm o desconto",
}
# fontes que divergem em um jogo ou um gol, sem 3ª fonte (HUN1-019): temporada -> observação da edição
DIVERGENCIAS: dict[str, str] = {
    "1905": "as fontes divergem: a Wikipédia dá 12 pontos ao 33 FC e o magyarfutball 10 (os dos jogos)",
    "1912/13": "as fontes divergem em um gol: Ferencváros 77-13 e Nemzeti SC 19-68 (Wikipédia e RSSSF); 77-14 e 19-67 "
               "(magyarfutball)",
    "1917/18": "as fontes divergem em um gol: Ferencváros 42-22 e Magyar AC 26-69 (Wikipédia e RSSSF); 41-22 e 26-68 "
               "(magyarfutball)",
    "1918/19": "as fontes divergem: o magyarfutball diz que não se jogaram Ferencváros x MÁVAG, Vasas x MÁVAG, Újpest x "
               "Vasas e Törekvés x BAK (com o Vasas em 5º, 22 pontos); a Wikipédia e a RSSSF contam o Újpest 0-1 Vasas "
               "(Vasas em 4º, 24 pontos)",
    "1922/23": "as fontes divergem em um gol: Zuglói AC 20-32 e MAFC 10-41 (Wikipédia e RSSSF); 20-31 e 10-42 (magyarfutball)",
}
# artilheiro da lista da RSSSF errado, pela Wikipédia (en e hu): temporada -> [(jogador, clube, gols)] (HUN1-017)
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {
    "2007/08": [("Róbert Waltner", "Zalaegerszeg", 18)],
}
# gols do artilheiro diferentes entre a RSSSF e a Wikipédia húngara, sem 3ª fonte (HUN1-018): fica a RSSSF
ARTILHEIRO_DIVERGE: dict[str, str] = {
    "1905": "Károly: 23 gols na RSSSF e 15 na Wikipédia húngara", "1917/18": "Schaffer: 42 na RSSSF e 46 na Wikipédia húngara",
    "1933/34": "Toldi: 24 na RSSSF e 27 na Wikipédia húngara",
}
# posição oficial diferente da ordem da tabela da Wikipédia: temporada -> {clube: (posição, motivo)} (HUN1-014)
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {
    "1925/26": {"VAC": (12, "perdeu os pontos por irregularidades graves, foi posto em último e suspenso por um ano "
                            "(magyarfutball); a Wikipédia o deixa em 10º")},
}
EXPLICACOES: dict[str, list[str]] = {
    "2000/01": ["classificação pela tabela da 2ª fase com o bônus da 1ª (D-74); os eliminados na 1ª fase em 13º a 16º",
                "Újpest e Győri ETO empatados com 40 pontos: a Wikipédia e a RSSSF põem o Újpest em 4º, o magyarfutball o "
                "Győri ETO; fica a ordem das duas",
                "Debrecen (11º) caiu em campo e ficou na NB I com a licença do BKV Előre, que subiu e desistiu (magyarfutball, "
                "RSSSF); o Haladás (7º do grupo A) caiu para a 2ª fase da NB I/B e voltou no mesmo ano, por isso está em "
                "2001/02"],
    "1945/46": ["classificação pelos grupos finais (o do título, 1º a 10º, e o de rebaixamento, 11º a 20º, com os números "
                "publicados: os 8 jogos da 1ª fase entre os clubes do grupo mais os 10 novos), depois os eliminados na 1ª "
                "fase (11º a 14º de cada grupo regional, 21º a 28º) (D-74)"],
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
IGNORA_OGOL: dict[str, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}

COMPETICAO = {
    "slug": "hun-1", "nome": "Campeonato Húngaro", "nome_curto": "Húngaro", "tipo": "liga", "nivel": 1,
    "pais": "HUN", "pais_nome": "Hungria", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Húngaro", "menu_painel": "Hungria · 1ª divisão",
    "do_painel": "do Campeonato Húngaro", "o_painel": "o Campeonato Húngaro",
    "observacao": "Os 124 títulos que a federação (MLSZ) reconhece, desde 1901: o campeonato de Budapeste até 1925/26 "
                  "(com as finais contra os campeões do interior), a liga profissional desde 1926/27 e a Nemzeti Bajnokság "
                  "I desde 1935/36, com os campeonatos da guerra (1916/17 a 1918/19) e os de ano civil (1945, 1950 a 1957, "
                  "1963 a 1970). Não inclui 1914, 1915 (não oficiais), 1944 e 1956 (abandonados).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + ["2026/27"])}  # noqa: E501


def pontos(t: str) -> tuple[int, int, int]:
    return TRES if t in TRES_PONTOS or ano_inicio(t) >= 1994 and "/" in t else DOIS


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
        c = clubes.link(alvo, nome) if alvo else None
        c = LINK_TEMPORADA.get((t, c), c)
        c = c or clubes.link(vis.get((nome or "").strip()), nome) or getattr(clubes, "VISIVEIS", {}).get((nome or "").strip())
        if c is None:   # clube da 2ª divisão sem link, nas tabelas dela no mesmo artigo: só para se cair na 1ª (sem_cadastro)
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            x["ativo"] = x["vitorias"] is not None
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bloco = tm[mm.start():_fecha(tm, mm.start())]
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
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
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            for gm, gv in pl:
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
                    if {j["m"], j["v"]} & {a, b}:
                        # o nome da matriz no lado trocado é o do outro clube: não vai para nomes_fonte (RC5-128)
                        j["sem_nome"] = {k for k in ("m", "v") if j[k] in (a, b)}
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
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start())})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"hun1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        if o["resultado"] in ("ADI", "ANU") or str(o["id"]) in IGNORA_OGOL:
            continue
        m = clubes.ogol(o["mandante_id"], t) or clubes.esd(o["mandante"])
        v = clubes.ogol(o["visitante_id"], t) or clubes.esd(o["visitante"])
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"data corrigida: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (("Play-off europeu" if t >= "2018/19" else "Desempate")
                                  if (o["fase"] or "") in FASES_OGOL else None)})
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
        fora = not (f"{ano_inicio(t)}-06-15" <= j["data"] <= f"{ano_inicio(t) + 1}-07-31")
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
    # D-228 / D-245: rodada de vários dias na RSSSF ("[Nov 15,16]"), sem o dia de cada jogo: fica o dia do ogol, com "data
    # entre ... (a página dá só o intervalo; dia do ogol)" (D-245, módulo comum intervalos.py); se ele cair fora do
    # intervalo, fica o do ogol e a observação diz
    ivs = intervalos_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None:
            continue
        cand = [x for x in ivs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        j["intervalo_rs"] = d1, d2 = cand[0][4]
        if d1 <= j["data"] <= d2:
            ivd = {"tipo": "intervalo", "ini": d1, "fim": d2, "dias": [d1, d2], "incerto": False}
            j["obs"] = "; ".join(x for x in (j["obs"], intervalos.decidir(ivd, dia_fonte=j["data"], fonte="ogol")[1]) if x)
        else:
            j["obs"] = "; ".join(x for x in (j["obs"], f"o ogol dá um dia fora do intervalo da RSSSF "
                                                       f"({data_entre(d1, d2)}); fica a do ogol") if x)
    return res


def football_data() -> dict[str, list[dict]]:
    res = defaultdict(list)
    arq = DADOS / "football-data" / "HUN.csv"   # o football-data não tem a Hungria
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            a_, b_ = x["Season"].split("/")
            res[f"{a_}/{b_[-2:]}"].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"]),
                                     "v": clubes.esd(x["Away"]), "nm": x["Home"], "nv": x["Away"],
                                     "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("hun1_*.json")):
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


def campeoes_rsssf() -> dict[str, str]:
    """hongchamp.html: "1901     BTC", "1908/09  FTC     (11-0 Kassai AC)", "1926/27  Ferencváros (FTC)"; os não oficiais
    ("(unofficial championship)") e 1956 ("abandoned") ficam de fora."""
    t = _texto_html((DADOS / "rsssf" / "hongchamp.html").read_bytes().decode("latin-1"))
    t = t.split("Notes")[0]   # as notas também começam com o ano ("1945 New NB starts.")
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", t, re.M):
        if re.search(r"(?i)unofficial|abandoned", m.group(2)) or m.group(1) not in TEMPORADAS:
            continue
        res[m.group(1)] = re.split(r"\s*\(", m.group(2))[0].strip()
    return res


def ancora_rsssf(t: str) -> str:
    """Âncora da temporada na página da década: os dois últimos dígitos do ano final ("07" = 1906/07, "01" = 1901), com
    "o" nos campeonatos de ano civil que dividem o ano com outra temporada (1945, 1950, 1957, 1963, 1970) e "h" nos da
    guerra (1916/17 a 1918/19)."""
    yy = str(ano_fim(t))[-2:]
    if t in ("1945", "1950", "1957", "1963", "1970"):
        return yy + "o"
    if t in ("1916/17", "1917/18", "1918/19"):
        return yy + "h"
    return yy


def _texto_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\r", "").replace("\x96", "-")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF: a página dela desde 1992/93 (hong93.html ... hong09.html, hong2010.html ...); antes,
    o trecho da página da década entre a âncora da temporada e a seguinte."""
    f = ano_fim(t)
    if f >= 1993:
        nome = f"hong{str(f)[-2:]}" if f <= 2009 else f"hong{f}"
        arq = DADOS / "rsssf" / f"{nome}.html"
        return (_texto_html(arq.read_bytes().decode("latin-1")), f"https://www.rsssf.org/tablesh/{nome}.html")             if arq.exists() else None
    anc = ancora_rsssf(t)
    for arq in sorted((DADOS / "rsssf").glob("honghist*.html")):
        raw = arq.read_bytes().decode("latin-1")
        m = re.search(rf'<a name="?{anc}"?>', raw)
        if not m:
            continue
        prox = re.search(r'<a name="?[^">]+"?>', raw[m.end():])
        trecho = raw[m.start(): m.end() + prox.start()] if prox else raw[m.start():]
        return _texto_html(trecho), f"https://www.rsssf.org/tablesh/{arq.name}#{anc}"
    return None


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {}
FIM_1A_DIVISAO = re.compile(r"^\s*(2\.\s*Division|2\.\s*Liga|Second|Erste Liga|Regional|Landesliga|Tauernliga|Relegation|"
                            r"Promotion|Mittleres|Middle|Nationalliga B|Staatsliga B|Liga B|Topscorers|Cup)", re.I)


MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


def data_entre(d1: str, d2: str) -> str:
    """D-228: "data entre 20 e 21/05", ou "data entre 30/11 e 01/12" quando o intervalo atravessa o mês (e com o ano, se
    atravessar o ano): o texto do módulo comum (intervalos.dias_intervalo; o dia do mesmo mês sem o zero, "9 e 10/08")."""
    return f"data entre {intervalos.dias_intervalo(d1, d2)}"


# D-228: cabeçalho de rodada de vários dias ("[Nov 15,16]", "[Mar 24-25]", "[Oct 31, Nov 1]", "[Aug 30-Sep 1]")
_MES_RS = (r"(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sept?(?:ember)?|Oct(?:ober)?|"
            r"Nov(?:ember)?|Dec(?:ember)?)")   # (o nome do mês inteiro: "[Marek 3, 5]" é autor de gol)
INTERVALO_RS = re.compile(rf"\[{_MES_RS}\.?\s+(\d{{1,2}})\s*(?:-|,|&|and)\s*(?:{_MES_RS}\.?\s+)?(\d{{1,2}})\s*\]")


def _rsssf_datados(t: str) -> list[tuple[set, set, int, int, str | None, tuple[str, str] | None]]:
    """Jogos da 1ª divisão sob um cabeçalho de data na página da temporada da RSSSF: "[Aug 22]" (às vezes a data da
    rodada) e "Mandante  2-5 Visitante". O ano sai da temporada (de julho em diante, o ano de início). Sob um cabeçalho de
    vários dias (D-228) o jogo fica sem o dia e com o intervalo (1º dia, último); antes ficava com o 1º dia."""
    pg = pagina_rsssf(t)
    if not pg:
        return []

    def iso(mes: int, dia: int) -> str | None:
        try:
            return date(ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1, mes, dia).isoformat()
        except ValueError:
            return None
    res, data, intervalo, vistos = [], None, None, 0
    for l in pg[0].split("\n"):
        if FIM_1A_DIVISAO.match(l) and vistos:
            break
        if re.match(r"^\s*\d+\.\s*\S", l):
            vistos += 1
        cab = re.match(r"^\s*(\[|Round)", l)
        iv = INTERVALO_RS.search(l) if cab else None
        if iv:
            d1 = iso(MESES[iv.group(1)[:3]], int(iv.group(2)))
            d2 = iso(MESES[(iv.group(3) or iv.group(1))[:3]], int(iv.group(4)))
            if d1 and d2 and d1 < d2:
                data, intervalo = None, (d1, d2)
                continue
        m = re.search(r"\[([A-Z][a-z]{2}) (\d+)", l) if cab else None
        if m and m.group(1) in MESES:
            mes = MESES[m.group(1)]
            data = f"{ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1}-{mes:02d}-{int(m.group(2)):02d}"
            intervalo = None
            continue
        m = re.match(r"^\s*(\S.*?)\s+(\d+)\s*[-:]\s*(\d+)\s+(\S.*?)(?:\s{2,}|\t|\[|$)", l)
        if m and (data or intervalo):
            res.append((nome_rs(m.group(1)), nome_rs(m.group(4)), int(m.group(2)), int(m.group(3)), data, intervalo,
                        m.group(1).strip(), m.group(4).strip()))   # (os nomes como na página, para a nota da D-228)
    return res


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """Jogos da 1ª divisão com o dia na página da temporada da RSSSF (os de cabeçalho de vários dias ficam de fora,
    D-228)."""
    return [x[:5] for x in _rsssf_datados(t) if x[4]]


def intervalos_rsssf(t: str) -> list[tuple[set, set, int, int, tuple[str, str]]]:
    """Jogos da 1ª divisão sob um cabeçalho de vários dias na página da temporada da RSSSF (D-228), com o intervalo."""
    return [x[:4] + (x[5],) for x in _rsssf_datados(t) if x[5]]


# D-228: nomes curtos da página da RSSSF que o cadastro não lê, só para a nota dos jogos sem data (o "PMFC" de 1998/99 a
# 2000/01 é o Pécsi MFC, o único clube de Pécs na liga)
D228_NOMES = {"PMFC": "Pécsi MFC"}
N_D228: Counter = Counter()


def nota_d228(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """D-228 (decisão do Guilherme, 25/12/2026): o jogo sem data no pacote (da matriz da Wikipédia, até 1999/00) que a
    página da temporada na RSSSF põe sob um cabeçalho de vários dias ("[Sep 26,27]") leva "data entre 26 e 27/09 (a página
    dá só o intervalo)" na observação. Casa pelo par e pelo placar; o nome que o cadastro não lê sai de D228_NOMES."""
    usados = set()
    for x in _rsssf_datados(t):
        if not x[5]:
            continue
        lados = [x[i] or (set(clubes.familia(D228_NOMES[x[i + 6]])) if x[i + 6] in D228_NOMES else set()) for i in (0, 1)]
        if not lados[0] or not lados[1]:
            N_D228["sem nome no cadastro"] += 1
            ocorr.append(f"D-228: nome da RSSSF que o cadastro não lê: {x[6]} {x[2]}-{x[3]} {x[7]}")
            continue
        cand = [j for j in jogos if not j["data"] and j["m"] in lados[0] and j["v"] in lados[1]
                and (j["gm"], j["gv"]) == (x[2], x[3]) and id(j) not in usados]
        if len(cand) != 1:
            N_D228["sem par no pacote"] += 1
            ocorr.append(f"D-228: jogo sob intervalo na RSSSF sem par {'único ' if cand else ''}no pacote: "
                         f"{x[6]} {x[2]}-{x[3]} {x[7]}")
            continue
        j = cand[0]
        usados.add(id(j))
        j["obs"] = "; ".join(y for y in (j["obs"], f"{data_entre(*x[5])} (a página dá só o intervalo)") if y)
        N_D228["com a nota"] += 1
    if usados:
        ocorr.append(f"D-228: {len(usados)} jogos sem data sob um intervalo de datas na página da RSSSF (\"[Sep 26,27]\"): "
                     f"\"data entre ... (a página dá só o intervalo)\" na observação")


def rodadas_grupos_rsssf(t: str) -> list[tuple[set, set, int, int, int]]:
    """Jogos dos grupos finais na página da temporada da RSSSF, com a rodada: da seção "Championship Playoff" até a dos
    play-offs com a 2ª divisão ("Round 23 [Apr 10]", "Ferencváros  3-0 Sopron"). [(mandante, visitante, gols, gols,
    rodada)] (RC5-126)"""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, dentro, rod = [], False, None
    for l in pg[0].split("\n"):
        if re.match(r"^\s*Championship Playoff", l):
            dentro = True
            continue
        if dentro and re.match(r"^\s*(Promotion|Cup|Topscorers|Second Level|2nd Level)", l):
            break
        m = re.match(r"^\s*Round (\d+)", l)
        if dentro and m:
            rod = int(m.group(1))
            continue
        m = re.match(r"^\s*(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)(?:\s{2,}|\t|\[|$)", l)
        if dentro and rod and m and not re.match(r"^\s*\d+\.", l):
            res.append(tuple(nome_rs(GRUPOS_APELIDOS.get(n.strip(), n)) for n in (m.group(1), m.group(4)))
                       + (int(m.group(2)), int(m.group(3)), rod))
    return res


# nome curto dos grupos finais da RSSSF que o cadastro não lê: "Balaton" é o Siófok renomeado em 2003/04 (hong04: "Siófok FC
# were renamed Balaton FC")
GRUPOS_APELIDOS = {"Balaton": "Siófok"}


def nome_rs_1(s: str) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)


def nome_rs(s: str) -> set:
    c = RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """Notas "X awd Y [nota]" da 1ª divisão na página da temporada da RSSSF: jogos decididos fora de campo."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    linhas, res, vistos = pg[0].split("\n"), [], 0
    for i, l in enumerate(linhas):
        if FIM_1A_DIVISAO.match(l) and vistos:
            break
        if re.match(r"^\s*\d+\.\s*\S", l):
            vistos += 1
        m = re.match(r"^\s*(\S.*?)\s+awd\s+(\S.*?)(?:\s{2,}|\t|\[|$)(.*)", l)
        if not m:
            continue
        nota, k = m.group(3).strip(), i + 1
        while "]" not in nota and k < len(linhas) and k < i + 4:   # a nota continua nas linhas de baixo
            nota += " " + linhas[k].strip()
            k += 1
        res.append((nome_rs(m.group(1)), nome_rs(m.group(2)), re.sub(r"\s+", " ", nota).strip()))
    return res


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
            x[6] += pts[k - 1]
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
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"],
            pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF da Hungria: " 1.Újpest       22  18  1  3  125:27  37", com o nome às vezes grudado no número de
# jogos ("9.Zuglói MADISZ22") e os gols com dois-pontos ou hífen
LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*(\S.*?\D)\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*[:-]\s*(\d+)\s+(-?\d+)(?:\s.*)?$")


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da 1ª divisão; as da 2ª e dos campeonatos regionais vêm depois)."""
    pg = pagina_rsssf(t)
    if not pg:
        return None
    linhas = []
    for l in pg[0].split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            pos, nome, j, v, e, d, gp, gc, p = m.groups()
            if linhas and int(pos) != linhas[-1]["posicao"] + 1 and int(pos) != linhas[-1]["posicao"]:
                break
            linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(p)})
        elif linhas and l.strip() and not re.match(r"^\s*[-_]+\s*$", l) and not re.match(r"^\s*\d+\.", l):
            break
    return (linhas, pg[1]) if linhas else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First League, 2. Liga), a 3ª (Regionalliga, Landesliga),
    o grupo intermediário com a 2ª divisão e os play-offs de acesso. O "Relegation playoff" de 2001/02 a 2003/04 é só de
    clubes da NB I (o grupo de rebaixamento da liga) e fica (HUN1-003)."""
    return bool(re.search(r"(?i)second league|first league|2\. liga|erste liga|regionalliga|regional league|middle play|mittleres|"
                          r"promotion|landesliga|tauernliga|staatsliga b|\bliga b\b",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb["ativos"]}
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
                       "campo": (0, 0) if j["wo"] else None, "obs": obs, "sem_nome": j.get("sem_nome")})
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
            j["sem_nome"] = {k for k in ("m", "v") if j[k] == comprador}   # o nome da matriz é o do comprador (RC5-128)
            j["m"], j["v"], j["data"], j["rodada"] = m, v, data, rodada
            j["fonte"] = "Wikipédia (matriz) + transfermarkt"
            j["obs"] = "; ".join(x for x in (j["obs"], motivo) if x)
        ocorr.append(f"os {len(lista)} jogos do {vendedor} (rodadas 1 a 17) estão na matriz com o nome do {comprador}: voltam ao "
                     f"{vendedor} (transfermarkt; D-70); a classificação fica com a linha oficial do {comprador}")
    if t in ANULADOS_CLUBE:   # resultados apagados: o jogo fica, sem placar (n/p), com o placar de campo na observação
        c, motivo = ANULADOS_CLUBE[t]
        anul = [j for j in js if c in (j["m"], j["v"])]
        for j in anul:
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}",
                                             (j["obs"] or "").replace("nota da matriz da Wikipédia: Due to the exclusion of "
                                                                      "Szeged LC, the results against him did not count "
                                                                      "towards the final table of the championship.", "")) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos (antes do ogol), pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo)
FASES_WIKI = [("eastern group", ("Primeira fase", "Grupo Leste")), ("western group", ("Primeira fase", "Grupo Oeste")),
              ("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("relegation round", ("Grupo de rebaixamento", None)), ("relegation playoff", ("Grupo de rebaixamento", None)),
              ("championship playoff", ("Grupo do título", None)), ("play-off", ("Grupo do título", None)),
              ("second stage", ("Segunda fase", None)), ("first stage", ("Primeira fase", None))]
# fase nacional da era amadora (RSSSF, honghist1900 e honghist1920: "Hungarian Final: FTC-KAC: 11-0"): o campeão de
# Budapeste contra o do interior (1908/09, 1922/23, 1923/24) e, em 1924/25 e 1925/26, o torneio com os campeões regionais;
# sem data e sem o mando (a ordem é a da RSSSF). temporada -> [(fase, clube, clube, gols, gols, observação)]
FASE_NACIONAL = {
    "1908/09": [("Final nacional", "Ferencváros", "VSS Košice", 11, 0, "final contra o campeão do interior (Kassai AC)")],
    "1922/23": [("Final nacional", "MTK", "Szombathelyi AK", 2, 0, "final contra o campeão do interior")],
    "1923/24": [("Final nacional", "MTK", "Szombathelyi AK", 1, 1, "final contra o campeão do interior"),
                ("Final nacional", "MTK", "Szombathelyi AK", 3, 0, "final contra o campeão do interior, jogo-desempate")],
    "1924/25": [("Campeonato nacional · Quartas de final", "Ferencváros", "Diósgyőr", 2, 2, ""),
                ("Campeonato nacional · Quartas de final", "Ferencváros", "Diósgyőr", 2, 1, "jogo-desempate"),
                ("Campeonato nacional · Quartas de final", "Debrecen", "Soroksár", 2, 1, ""),
                ("Campeonato nacional · Quartas de final", "MTK", "Pécsi BTC", 5, 0, ""),
                ("Campeonato nacional · Quartas de final", "Szombathelyi AK", "Szegedi AK", 4, 0, ""),
                ("Campeonato nacional · Semifinal", "Ferencváros", "Szombathelyi AK", 1, 0, ""),
                ("Campeonato nacional · Semifinal", "MTK", "Debrecen", 2, 1, ""),
                ("Final nacional", "MTK", "Ferencváros", 0, 0, ""), ("Final nacional", "MTK", "Ferencváros", 4, 1, "jogo-desempate")],
    "1925/26": [("Campeonato nacional · Quartas de final", "Szegedi AK", "Szombathelyi AK", 2, 1, ""),
                ("Campeonato nacional · Quartas de final", "Nagykanizsai TE", "Debrecen", 5, 3, ""),
                ("Campeonato nacional · Quartas de final", "Miskolci VSC", "Szolnoki MÁV", 6, 2, ""),
                ("Campeonato nacional · Semifinal", "Ferencváros", "Szegedi AK", 3, 0, ""),
                ("Campeonato nacional · Semifinal", "Miskolci VSC", "Nagykanizsai TE", 6, 2, ""),
                ("Final nacional", "Ferencváros", "Miskolci VSC", 4, 0, "")],
}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa. O "Zuglói
# MADISZ" da 1ª fase de 1945/46 é o Zuglói SE do grupo de rebaixamento, como em 1945 (D-71 b, HUN1-005)
LINK_TEMPORADA = {("1945/46", "Zuglói AC"): "Zuglói SE"}
# clubes com os jogos trocados na matriz da Wikipédia (a tabela calculada de um é a publicada do outro): temporada ->
# [(trecho do título da seção da matriz, clube, clube, prova)] (HUN1-006)
TROCA_MATRIZ: dict[str, list[tuple]] = {
    "1910/11": [("", "33 FC", "Újpest", "trocados, os dois fecham com as tabelas da Wikipédia, da RSSSF e do magyarfutball "
                 "(33 FC 4-5-9 18-37, Újpest 2-4-12 23-51)")],
    "1916/17": [("", "BAK", "Magyar AC", "trocados, os dois fecham com as tabelas da Wikipédia, da RSSSF e do magyarfutball "
                 "(BAK 8-2-12 31-52, MAC 7-4-11 47-53)")],
    "2001/02": [("Relegation playoff", "Sopron", "Debrecen", "trocados no grupo de rebaixamento; os dois fecham com as "
                 "tabelas da Wikipédia e da RSSSF e os 10 jogos batem com o ogol (Debrecen 6-3 Vasas, Sopron 1-3 Haladás...)")],
}
# placar da matriz (a Wikipédia en, igual à RSSSF) que não fecha com as tabelas e que uma 3ª fonte resolve (HUN1-009):
# (temporada, mandante, visitante, gols, gols) -> (gols, gols, fonte); com ele os dois clubes fecham com as tabelas
_HUWIKI = "a matriz da Wikipédia húngara (kereszttáblázat)"
CORRIGE_MATRIZ: dict[tuple, tuple] = {
    ("1936/37", "MTK", "Soroksár", 0, 0): (10, 0, _HUWIKI),
    ("1947/48", "Elektromos", "Debrecen", 2, 1): (2, 2, _HUWIKI),
    ("1952", "Szegedi Honvéd", "Vasas", 2, 4): (3, 4, _HUWIKI),
    ("1967", "Diósgyőr", "Salgótarján", 1, 1): (1, 0, _HUWIKI),
    ("1991/92", "BVSC", "Honvéd", 1, 0): (1, 4, "o transfermarkt (17/05/1992)"),
    ("1992/93", "BVSC", "Békéscsaba", 1, 1): (1, 3, "o transfermarkt (01/05/1993)"),
    ("1993/94", "SFAC Sopron", "Pécsi MFC", 2, 0): (2, 1, "o transfermarkt (13/11/1993)"),
    ("1996/97", "Békéscsaba", "Győri ETO", 5, 0): (4, 0, "o transfermarkt (17/08/1996)"),
}
USADOS_MATRIZ: set = set()
# datas dos dois jogos da final de 1970 (fichas do artigo da Wikipédia: Újpest 3-2 Ferencváros e Ferencváros 1-1 Újpest)
DATAS_FINAL = {"1970": ("1970-06-06", "1970-06-27")}
# 1999/00 (HUN1-015, D-70): o Szeged LC desistiu depois da 17ª rodada e os resultados dele foram apagados; o Gázszer vendeu a
# vaga ao Pécsi MFC depois da 17ª rodada. Na matriz da Wikipédia os 17 jogos do Gázszer estão com o nome do Pécsi MFC: voltam
# ao Gázszer (pelo transfermarkt, com a data e a rodada); a classificação fica com a linha oficial do Pécsi MFC (32 jogos)
ANULADOS_CLUBE = {"1999/00": ("Szeged LC", "o Szeged LC desistiu depois da 17ª rodada e os resultados dele foram apagados "
                                           "(magyarfutball; nota da matriz da Wikipédia)")}
VAGA_VENDIDA = {"1999/00": ("Pécsi MFC", "Gázszer", [
    ("Siófok", "Gázszer", 0, 1, "1999-08-07", 1), ("Gázszer", "Ferencváros", 3, 2, "1999-08-15", 2),
    ("Honvéd", "Gázszer", 0, 0, "1999-08-20", 3), ("Gázszer", "Szeged LC", 4, 1, "1999-08-28", 4),
    ("Haladás", "Gázszer", 1, 3, "1999-09-11", 5), ("Gázszer", "Vasas", 3, 2, "1999-09-18", 6),
    ("Győri ETO", "Gázszer", 0, 1, "1999-09-24", 7), ("Zalaegerszeg", "Gázszer", 5, 0, "1999-10-02", 8),
    ("Gázszer", "Vác", 0, 0, "1999-10-16", 9), ("MTK", "Gázszer", 1, 1, "1999-10-25", 10),
    ("Gázszer", "Dunaújváros FC", 1, 2, "1999-10-30", 11), ("Nyíregyháza", "Gázszer", 1, 1, "1999-11-06", 12),
    ("Gázszer", "Diósgyőr", 2, 2, "1999-11-15", 13), ("Debrecen", "Gázszer", 1, 1, "1999-12-01", 14),
    ("Gázszer", "Újpest", 1, 4, "1999-12-16", 15), ("Tatabánya", "Gázszer", 0, 0, "1999-12-04", 16),
    ("Gázszer", "Nagykanizsa", 1, 0, "1999-12-13", 17)],
    "jogo do Gázszer, que vendeu a vaga ao Pécsi MFC depois da 17ª rodada (magyarfutball); na matriz da Wikipédia, com o "
    "nome do Pécsi MFC; clube, data e rodada pelo transfermarkt (D-70)")}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL = {"2000/01", "2001/02"}
# jogo da matriz decidido fora de campo (a nota explica, sem o "+:-"): (temporada, mandante, visitante) -> (gols, gols,
# motivo) (RC5-126). As tabelas contam os gols do 3-0
AWD_MATRIZ: dict[tuple, tuple] = {
    ("2001/02", "Haladás", "Győri ETO"): (0, 3, "0-3 dado pela federação; em campo, 0-0 (o Haladás escalou seis "
                                                "estrangeiros, e só cinco eram permitidos; RSSSF: \"Haladás awd Györ "
                                                "[awarded 0-3; originally 0-0]\", e nota da matriz da Wikipédia)"),
}
# grupos finais sem número de rodada no ogol ("POff"/"POut"): rodada da RSSSF, contada dentro da fase (temporada -> rodadas
# da fase anterior). 2003/04: "Round 23" a "Round 32" nos dois grupos (hong04) = rodadas 1 a 10 (RC5-126)
RODADA_GRUPOS_RSSSF: dict[str, int] = {"2003/04": 22}
# grupos finais que levam só os resultados da 1ª fase entre os clubes do mesmo grupo (não todos os jogos da 1ª fase)
LEVA_SO_DO_GRUPO = {"1945/46"}
# temporada com fases cuja classificação final é a tabela publicada da última fase (D-74, HUN1-001 e HUN1-002): os clubes
# dela com os números dessa tabela (e o bônus da 1ª fase em ajuste_pontos); os eliminados antes, com os da 1ª fase
ULTIMA_FASE = {"1945/46": ("Grupo do título", "Grupo de rebaixamento"), "2000/01": ("Segunda fase",)}
# ajuste positivo da tabela que é bônus, não punição (HUN1-020): temporada -> o que é
BONUS = {"1970/71": "pelo campeonato de primavera de 1970 (8 ao vencedor de cada grupo, de 7 a 1 aos outros, pela posição; "
                    "Wikipédia)",
         "2000/01": "levados da 1ª fase para a 2ª"}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))]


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
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None, "sem_nome": j.get("sem_nome")})
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] == "Primeira fase" and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith("Grupo d") else []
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
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo de rebaixamento") for e in etapas
                 if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem += [x["clube"] for e in etapas for x in e["tb"]["ativos"] if x["clube"] not in ordem]
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    if t == "2000/01":
        formato = ("primeira fase em dois grupos de 8 (turno e returno); segunda fase com 12 clubes (turno e returno), que dá "
                   "a classificação final; os outros ficam pela posição nos grupos")
    elif t == "2001/02":
        formato = ("primeira fase com 12 clubes (três turnos); depois, o grupo do título e o de rebaixamento (turno único), "
                   "somando os pontos da primeira fase")
    elif t == "1970":
        formato = ("dois grupos de 8 (turno e returno); depois, confrontos de ida e volta entre os clubes da mesma posição "
                   "nos dois grupos (os primeiros na final); campeonato de primavera, na passagem para o calendário de "
                   "outono-primavera; os números da classificação são os da fase de grupos")
    else:
        formato = ("dois grupos regionais (Leste e Oeste) em turno e returno; depois, o grupo do título e o de rebaixamento "
                   "em turno e returno")
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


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
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    for j in fixos:
        j["fase"] = j["fase_fixa"]
    base_js = [j for j in jogos if not j.get("fase_fixa")]
    grupos_tb = [tb for tb in tbs if tb is not maior and {x["clube"] for x in tb["ativos"]} < liga]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": base_js, "base": [], "sem_jogos": False}
        formato = "pontos corridos (turno e returno)"
        if len(maior["ativos"]) == 10 and ano_inicio(t) >= 1974:
            formato = "pontos corridos (quatro turnos)"
        if fixos:
            formato += "; play-off europeu" if any(j["fase"] == "Play-off europeu" for j in fixos) else "; desempate em jogo extra"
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
        base = [j for j in regular if j["m"] in cs or j["v"] in cs]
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
    elif len(grupos_tb) == 2:   # 2002/03 e 2003/04: os grupos somam os pontos da fase regular (sem dividir ao meio)
        formato = ("fase regular em turno e returno; grupos do título e de rebaixamento (6 clubes cada) em turno e "
                   "returno, somando os pontos da fase regular")
    else:   # a divisão dos pontos ao meio começa em 1988/89; até 1987/88 eles se somam (RSSSF oost86; AUT1-006)
        formato = (f"fase regular em turno e returno; grupo do título ({len(grupos_tb[0]['ativos'])} clubes) em turno e "
                   "returno, " + ("com a metade dos pontos da fase regular" if ano_inicio(t) >= 1988 else
                                  "somando os pontos da fase regular")
                   + "; os outros vão ao grupo intermediário com a 2ª divisão (fora do pacote)")
    if fixos:
        formato += "; play-off europeu" if any(j["fase"] == "Play-off europeu" for j in fixos) else "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """hongtops.html: "1901          MANNO Miltiades           -  Budapesti FC                 17" (sobrenome em
    maiúsculas antes do nome; "1906-07" para as temporadas de dois anos); empate na linha seguinte, sem a temporada."""
    res, t = [], None
    texto = _texto_html((DADOS / "rsssf" / "hongtops.html").read_bytes().decode("latin-1"))
    for l in texto.split("\n"):
        m = re.match(r"^(\d{4}(?:-\d{2})?)?\s+(\S.*?)\s+-\s+(\S.*?)\s+(\d+)\s*$", l)
        if not m:
            if l.strip():
                t = None
            continue
        if m.group(1):
            t = m.group(1).replace("-", "/")
        if t not in TEMPORADAS or t in ARTILHEIRO_CERTO:
            continue
        # o rótulo do turno grudado no nome ("fall TICHY Lajos", 1963) e a vírgula sobram; o número romano ("TAKÁCS II
        # József") fica em maiúsculas, depois do sobrenome (HUN1-018)
        partes = re.sub(r"^(fall|spring|autumn)\s+", "", m.group(2).strip(), flags=re.I).replace(",", " ").split()
        romano = [p for p in partes if re.fullmatch(r"I{1,3}|IV|V", p)]
        sobre = [p for p in partes if p.isupper() and len(p) > 1 and p not in romano]
        resto = [p for p in partes if p not in sobre and p not in romano]
        nome = " ".join(resto + [p.title() for p in sobre] + romano) if sobre else " ".join(partes)
        c = clubes.esd(m.group(3))
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {nome} ({m.group(3)})")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(nome, nome), "clube": clubes.exibicao(c) if c else None,
                    "gols": int(m.group(4)), "fonte": "RSSSF (tablesh/hongtops.html)"})
        if t in ARTILHEIRO_DIVERGE and m.group(1):
            ocorr[t].append(f"artilheiro: as fontes divergem nos gols, sem 3ª fonte; fica a RSSSF ({ARTILHEIRO_DIVERGE[t]})")
    for t, lista in ARTILHEIRO_CERTO.items():   # a lista da RSSSF erra (HUN1-017)
        for jogador, clube, gols in lista:
            res.append({"temporada": t, "jogador": jogador, "clube": clube, "gols": gols,
                        "fonte": "Wikipédia (en e hu; a lista da RSSSF dá outro artilheiro)"})
        ocorr[t].append(f"artilheiro pela Wikipédia (en e hu): {', '.join(f'{a} ({b}), {g}' for a, b, g in lista)}; a lista "
                        f"da RSSSF erra (\"Gábor Urbán,\", MTK, 11)")
    return res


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

    wikis = {t: ler_wiki(t) for t in TEMPORADAS}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in TEMPORADAS + ["2026/27"] if t >= OGOL_DESDE}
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
    clubes_de["2026/27"] = {c for j in ogol["2026/27"] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)

    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            # o mesmo par com o mesmo placar duas vezes (na 1ª fase de três turnos, ou na 1ª fase e no grupo final): os
            # jogos da matriz, pela ordem das fases, recebem os do ogol pela ordem da data (RC5-126: Vasas 1-1 Győri ETO e
            # Vasas 2-1 Haladás de 2001/02 ficavam sem data). A rodada é a do ogol, contada dentro da fase (a RSSSF numera
            # os grupos finais de 2001/02 de 34 a 38: rodada 1 = 34)
            por_chave = defaultdict(list)
            for j in est["jogos"]:
                por_chave[(j["m"], j["v"], j["gm"], j["gv"])].append(j)
            og_chave = defaultdict(list)
            for o in ogol[t]:
                og_chave[(o["m"], o["v"], o["gm"], o["gv"])].append(o)
            for k, js_k in por_chave.items():
                os_k = sorted(og_chave.get(k, []), key=lambda o: (o["data"] or "9999", o["rodada"] or 0))
                if len(js_k) != len(os_k):
                    if len(os_k) != 1:
                        continue
                    js_k = js_k[:1]   # um só jogo do ogol: vai para o primeiro da matriz (como antes)
                for j, o in zip(sorted(js_k, key=lambda j: ORDEM_FASES.get(j["fase"], 50)), os_k):
                    j["data"], j["hora"], j["rodada"] = o["data"], o["hora"], o["rodada"]
                    j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", o["fonte_id"]
                    if o["obs"]:   # data corrigida do ogol (CORRIGE_OGOL)
                        j["obs"] = "; ".join(x for x in (j["obs"], o["obs"]) if x)
            for (t_, m, v), (gm, gv, motivo) in AWD_MATRIZ.items():   # W.O. que a nota da matriz explica (RC5-126)
                cand = [j for j in est["jogos"] if t_ == t and (j["m"], j["v"], j["gm"], j["gv"]) == (m, v, gm, gv)]
                if t_ == t and len(cand) != 1:
                    raise SystemExit(f"{t}: W.O. sem o jogo na matriz: {m} x {v} {gm}-{gv}")
                for j in cand:
                    j["especial"] = "awd"
                    j["obs"] = "; ".join(x for x in (f"resultado decidido fora de campo: {motivo}", j["obs"]) if x)
                    ocorr[t].append(f"{m} x {v}: {gm}-{gv} decidido fora de campo ({motivo})")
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
            if t in RODADA_GRUPOS_RSSSF:   # grupos finais sem rodada no ogol: a da RSSSF, dentro da fase (RC5-126)
                rs_rod, antes, n_rod = rodadas_grupos_rsssf(t), RODADA_GRUPOS_RSSSF[t], 0
                for j in est["jogos"]:
                    if not j["fase"].startswith("Grupo d") or j["rodada"]:
                        continue
                    cand = [x for x in rs_rod if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
                    if len(cand) != 1:
                        raise SystemExit(f"{t}: jogo do grupo final sem uma rodada na RSSSF: {j['m']} x {j['v']} ({j['data']})")
                    j["rodada"] = cand[0][4] - antes
                    n_rod += 1
                ult = max(x[4] for x in rs_rod)
                ocorr[t].append(f"{n_rod} jogos dos grupos finais sem rodada no ogol: rodada da RSSSF (Round {antes + 1} a "
                                f"{ult}), contada dentro da fase (1 a {ult - antes})")
        else:
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(t, W, pts, ocorr[t])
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
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        trs = tabela_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (páginas da década e da temporada)
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        if trs and e0_ and not e0_["rs"]:
            faltam = []
            ok = casar_tabela.casar(trs[0], e0_["tb"]["ativos"],
                                    lambda n: set(clubes.familia(nome_rs_1(n))) if nome_rs_1(n) else set(),
                                    lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], faltam)
            if ok:
                e0_["rs"], e0_["fonte_rs"] = ok, trs[1]
            elif faltam:
                ocorr[t].append(f"tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida): "
                                f"{', '.join(faltam)}")
        mz_w = defaultdict(list)
        pen_w = {}
        for b in W["blocos"]:
            for w in b["jogos"]:
                mz_w[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                if w["pen"]:
                    pen_w[(w["m"], w["v"])] = w["pen"]

        if era_ogol:
            e0 = etapas[0]
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            for j in jogos:
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA:
                    continue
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
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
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
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])):
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] and (j["gm"], j["gv"]) == (w["gm"], w["gv"]) for j in par):
                        continue   # já resolvido (jogo sem placar no ogol)
                    cand = [j for j in par if not j["especial"]]
                    orig = re.search(r"(?i)original result:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
                    if len(cand) > 1 and orig:   # o jogo do par com o placar de campo da nota
                        cand = [j for j in cand if (j["gm"], j["gv"]) == (int(orig.group(1)), int(orig.group(2)))]
                    if len(cand) != 1:
                        continue
                    j = cand[0]
                    if (j["gm"], j["gv"]) != (w["gm"], w["gv"]):
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']}, decidido fora de campo "
                                        f"(nota da matriz da Wikipédia); o ogol dá {j['gm']}-{j['gv']}")
                    j["gm"], j["gv"], j["especial"] = w["gm"], w["gv"], "awd"
                    j["obs"] = "resultado decidido fora de campo pela federação (nota da matriz da Wikipédia)"
            if not mz_reg:
                mz_reg = mz_w
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            # (pela ordem do 1º jogo de cada par: um conjunto daria a ordem do hash, e o relatório mudava de uma execução
            # para outra)
            for par in dict.fromkeys(frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"):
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
            pg = pagina_rsssf(t)
            rs_jogos = []
            if pg:
                tbs_rs = rsssf.tabelas(pg[0])
                if False:
                    linhas = tbs_rs[0]
                    ok = [dict(x, clube=clubes.esd(x["nome"])) for x in linhas]
                    if {x["clube"] for x in ok} == {x["clube"] for x in e0["tb"]["ativos"]}:
                        e0["rs"] = ok
                    else:
                        ocorr[t].append(f"tabela da RSSSF com outros clubes: {sorted(str(x['clube']) for x in ok)}")
                for x in []:
                    m, v = clubes.esd(x["m"]), clubes.esd(x["v"])
                    if m and v and {m, v} <= {y["clube"] for y in e0["tb"]["ativos"]}:
                        rs_jogos.append(dict(x, cm=m, cv=v))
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
                            txt = f" (igual ao {' e à '.join(vt)})" if vt else ""
                            j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                            f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                            + (", que fecha pior com as tabelas" if d < antes else ""))
                    else:
                        for j, vp in zip(grupo_js, velhos):
                            j["gm"], j["gv"] = vp
            # W.O. pelas notas da RSSSF: o ogol já traz o placar dado pela federação; aqui o jogo ganha a marca e a nota
            for a, b, nota in awd_rsssf(t):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol"]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(a)} x {sorted(b)} [{nota}]")
                    continue
                j = cand[0]
                if not j["especial"]:
                    j["especial"] = "awd"
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"resultado decidido fora de campo (RSSSF: \"{nota}\")"
            ano_rs = [j for j in jogos if j.get("data_ogol")]
            if ano_rs:
                ocorr[t].append(f"{len(ano_rs)} datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: "
                                f"{ano_rs[0]['m']} x {ano_rs[0]['v']}, {ano_rs[0]['data_ogol']} -> {ano_rs[0]['data']})")
            outra = [j for j in jogos if j.get("data_rs")]
            if outra:
                ocorr[t].append(f"{len(outra)} datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data "
                                f"da rodada; ex.: {outra[0]['m']} x {outra[0]['v']}, ogol {outra[0]['data']}, RSSSF "
                                f"{outra[0]['data_rs']})")
            iv = [j for j in jogos if j.get("intervalo_rs")]
            if iv:
                fora_iv = sum(1 for j in iv if not j["intervalo_rs"][0] <= j["data"] <= j["intervalo_rs"][1])
                ocorr[t].append(f"{len(iv)} jogos de rodadas de vários dias na RSSSF (\"[Nov 15,16]\"), sem o dia de cada "
                                f"jogo: fica o dia do ogol, com \"data entre ... (a página dá só o intervalo; dia do ogol)\" "
                                f"(D-245); {fora_iv} fora do intervalo")
                N_D228["dia do ogol"] += len(iv) - fora_iv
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
            for e in etapas[1:]:
                cs = {x["clube"] for x in e["tb"]["ativos"]}
                bloco = next((b for b in W["blocos"] if b["clubes"] == cs), None)
                if bloco is None:
                    continue
                tem_e = Counter((j["m"], j["v"]) for j in e["jogos"])
                for w in bloco["jogos"]:
                    if tem_e[(w["m"], w["v"])]:
                        tem_e[(w["m"], w["v"])] -= 1
                        continue
                    j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                         "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                         "fonte_id": None, "especial": None, "pen": None,
                         "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    e["jogos"].append(j)
                    jogos.append(j)
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            for (m, v), pl in mz_w.items():
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]}:
                    continue
                if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] in (m, v):
                    continue
                falta = min(len(pl) - tem[(m, v)], len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                for gm, gv in (pl[len(pl) - falta:] if falta > 0 else []):
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None, "rodada": None,
                         "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": None,
                         "pen": pen_w.get((m, v)), "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    jogos.append(j)
                    ocorr[t].append(f"{m} x {v}: o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, sem data")
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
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
            for x in rs_jogos:   # autores dos gols da RSSSF (quando a conta fecha), para os jogos sem a ESPN
                if not x.get("gols_txt"):
                    continue
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])]
                if len(cand) == 1 and not cand[0].get("espn"):
                    au = rsssf.autores(x["gols_txt"], x["gm"], x["gv"])
                    if au:
                        cand[0]["autores_rs"] = au

        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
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
                if x["ajuste"]:
                    ajuste[x["clube"]] = x["ajuste"]
                    if t in BONUS and x["ajuste"] > 0:
                        bonus[x["clube"]] = x["ajuste"]
                    elif not e["fase"].startswith("Grupo") and (t, x["clube"]) not in PONTOS_OFICIAIS                             and (t, x["clube"]) not in PUNICAO_DEVOLVIDA:
                        punicao[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" ({e['grupo']})" if e["grupo"] else ""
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
            if not era_ogol and len(etapas) == 1:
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
            crits = ("media", "saldo", "confronto") if ano_inicio(t) < 1962 else ("saldo", "confronto", "media")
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
            if n_esp is not None and len(e["jogos"]) != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        fin_ = sorted((j for j in jogos if j["fase"] == "Desempate da final" and j["gm"] is not None and j["gm"] != j["gv"]),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc, perd = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
            if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
                i, k = ordem.index(perd), ordem.index(venc)
                ordem[i], ordem[k] = venc, perd
        # (a fase nacional da era amadora é uma fase à parte, fora dos números da liga: D-72, HUN1-013; os confrontos de
        # colocação e a final de 1970 também ficam fora, para todos do mesmo jeito: HUN1-016)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Campeonato nacional"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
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
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas if e["fase"].startswith("Grupo d") for x in e["tb"]["ativos"]}
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else "2026/27"
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox != "2026/27" and ano_inicio(prox) - ano_inicio(t) > 1:   # a temporada seguinte não teve campeão
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
        else:
            rebaixados = set()
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
            for c in ordem:
                if c not in clubes_de[prox] and c in da_liga_t:   # os clubes da fase nacional não eram da liga
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        campeao = ordem[0]
        nome_rs = camp_rs.get(t)
        if nome_rs and CAMPEAO_RSSSF.get(nome_rs, clubes.esd(nome_rs)) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
        bonus_pk = {x["clube"]: x.get("bonus", 0) for e in etapas for x in e["tb"]["ativos"]}
        notas_tb = {}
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
                x_ = next(x for e in etapas for x in e["tb"]["ativos"] if x["clube"] == c)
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
            if (t, c) in NAO_REBAIXADOS:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if (t, c) in READMITIDOS:   # (D-18 d)
                obs.append(f"rebaixado em campo, readmitido: {READMITIDOS[(t, c)]}")
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_CLUBE and c == ANULADOS_CLUBE[t][0]:
                obs.append(f"sem números: {ANULADOS_CLUBE[t][1]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if (t, c) in PONTOS_OFICIAIS:   # (HUN1-011)
                aj = PONTOS_OFICIAIS[(t, c)][0] - p
                obs.append(PONTOS_OFICIAIS[(t, c)][1])
            if (t, c) in PUNICAO_DEVOLVIDA:
                obs.append(PUNICAO_DEVOLVIDA[(t, c)])
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        if not era_ogol:   # D-228: nota de intervalo de datas nos jogos sem data
            nota_d228(t, jogos, ocorr[t])
        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    if lado in (j.get("sem_nome") or ()):   # nome da matriz trocada: é o do outro clube (RC5-128)
                        continue
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            # hora local (PE-T1, coleta/comum-europa/fuso.py): a da ESPN (UTC) quando casa no mesmo dia; senão, a do ogol
            # (hora_ogol); senão, a do football-data (horário do Reino Unido)
            hora_e = hora_o = hora_f = None
            if e:
                local = e["utc"].astimezone(LOCAL)
                if local.date().isoformat() == j["data"]:
                    hora_e = local.strftime("%H:%M")
            if j["hora"]:
                hora_o = hora_ogol(j["data"], j["hora"], t, f"{j['m']} x {j['v']}")
            if x and x.get("hora") and x.get("data"):
                hora_f = fuso.hora_local(x["data"], x["hora"], "football-data", "hun-1")
                if fuso.mudou_dia(x["data"], x["hora"], "football-data", "hun-1"):
                    ocorr[t].append(f"hora do football-data que passa da meia-noite no horário de Budapeste: "
                                    f"{j['m']} x {j['v']} ({x['data']} {x['hora']} no Reino Unido)")
            hora = hora_e or hora_o or hora_f
            contar_hora(hora_e, hora_o, hora_f)
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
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
                                            "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if era_ogol and reg and all(j["rodada"] for j in reg):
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
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        # (na Hungria os grupos finais somam os pontos da 1ª fase: nenhuma temporada divide ao meio; HUN1-020)
        metade = False
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF e do magyarfutball: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": est["formato"], "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]),
            "co_campeao": None,
            "fontes": (("RSSSF + Wikipédia" if etapas else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols"}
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
            ida_volta = f.startswith("Play-off") or f == "Final"
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        # jogos esperados pela tabela publicada (só nas temporadas de uma fase sem a fase nacional e sem desempates): a ficha
        # lista as temporadas com jogos a menos ou a mais (HUN1-020). O esperado é o do calendário completo: n clubes, cada
        # par k vezes, com k pelo número de jogos mais comum na tabela (antes era a soma dos jogos da tabela, que esconde o
        # jogo não disputado de 1905 e os 3 de 1918/19)
        esperados = None
        if len(etapas) == 1 and t not in FASE_NACIONAL and not any(j["fase"] != etapas[0]["fase"] for j in jogos):
            n_cl = len(etapas[0]["tb"]["ativos"])
            moda = Counter(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]).most_common(1)[0][0]
            esperados = n_cl * (n_cl - 1) * max(1, round(moda / (n_cl - 1))) // 2 if n_cl > 1 else None
        for tipo, txt in (("dia", "passa da meia-noite no horário de Budapeste"),
                          ("fora", "cai antes das 08:00 ou depois das 22:59 no horário local")):
            js_m = MARCAS.get((t, tipo), [])
            if js_m:
                ocorr[t].append(f"hora do ogol que {txt} (a marca de hora desconhecida do ogol), fica sem hora: "
                                + (f"{len(js_m)} jogos" if len(js_m) > 5 else "; ".join(js_m)))
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao),
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {clubes.exibicao(campeao)}", flush=True)

    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    EPOCAS = epocas.epocas(NOME_TABELA, exibicao=clubes.exibicao,
                           cidades=lambda c: [clubes.CLUBES[c][0]] if c in clubes.CLUBES else [],
                           ordem=TEMPORADAS_ORDEM.get, ignorar=EPOCAS_IGNORAR)
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + epocas.nomes_fonte(EPOCAS.get(clubes.exibicao(c), [])))})
    tab["paises"] = [{"codigo": "HUN", "nome": "Hungria", "confederacao": "UEFA"},
                     {"codigo": "ROU", "nome": "Romênia", "confederacao": "UEFA"},
                     {"codigo": "SRB", "nome": "Sérvia", "confederacao": "UEFA"},
                     {"codigo": "SVK", "nome": "Eslováquia", "confederacao": "UEFA"}]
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
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Húngaro (1ª divisão) — coleta de dados", "",
        "Gerado por `python coleta/hun-1/importar.py`. Pacote em `data/coleta/hun-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1901 a 2025/26: os 124 títulos que a federação (MLSZ) reconhece, como a lista da "
        "RSSSF (com os campeonatos da guerra de 1916/17 a 1918/19 e os de ano civil de 1945, 1950 a 1957 e 1963 a 1970). "
        "Ficam de fora 1914 e 1915 (não oficiais), 1944 e 1956 (abandonados) e 2026/27 (em andamento).", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['clubes'])} clubes. Sem autores dos gols e cartões (a ESPN e o "
        "football-data não têm a liga). Sem datas antes de 2000/01 (o ogol só tem os jogos desde então).", "",
        texto_hora(), "",
        f"**Datas (D-228):** {N_D228['com a nota']} jogos sem data (da matriz da Wikipédia) estão sob um intervalo de datas "
        f"na página da temporada na RSSSF (\"[Sep 26,27]\") e levam \"data entre ... (a página dá só o intervalo)\" na "
        f"observação; {N_D228['sem par no pacote'] + N_D228['sem nome no cadastro']} não casam. Nos jogos com data (do ogol), "
        f"fica o dia do ogol (D-245, 26/12/2026): {N_D228['dia do ogol']} dentro do intervalo, com \"data entre ... (a página "
        f"dá só o intervalo; dia do ogol)\" na observação, e os de fora do intervalo com aviso.", "",
        "**Fontes:**",
        "- Wikipédia (en): matriz de resultados de cada temporada (base dos jogos até 1999/00 e em 2000/01 e 2001/02, cujas "
        "fases o ogol não separa), tabelas (ordem oficial, punições) e confrontos de colocação de 1970;",
        "- ogol (zerozero): base dos jogos desde 2002/03, com data, hora e rodada; datas de 2000/01 e 2001/02; "
        "calendários em `data/cache/ogol-hun-1/`;",
        "- RSSSF: tabelas de todas as temporadas (páginas por década, honghist1900 a honghist1980, e a de cada temporada "
        "desde 1992/93), a fase nacional da era amadora, lista de campeões e de artilheiros;",
        "- 3ª fonte nos casos que a revisão de 10/12 apontou (HUN1): magyarfutball.hu (tabelas finais oficiais e as notas "
        "de cada temporada: punições, fusões, desistências), transfermarkt (datas, mandos e os jogos do Gázszer em 1999/00) "
        "e a Wikipédia húngara (placares da matriz); cada correção fica no código com a fonte.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Quando os jogos da matriz não fecham e as duas tabelas concordam entre si, a classificação "
        "final fica com os números publicados (observação na linha); um placar invertido na matriz só é corrigido quando, "
        "com isso, os dois clubes fecham com as duas tabelas. W.O. (\"+:-\" na matriz): 3-0 para o vencedor, sem gols nas "
        "tabelas (`awd`). Pontos 2-1-0; 3-1-0 em 1988/89 (com o empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao "
        "perdedor), em 1989/90 e desde 1994/95. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois "
        "de buscar o motivo: fusão, extinção, desistência ou vaga vendida viram \"não caiu\" com o motivo (NAO_REBAIXADOS, "
        "pelas notas do magyarfutball); em 1943/44 e 1955 (a temporada seguinte foi abandonada), quem o magyarfutball dá "
        "como caído. Punição que a Wikipédia não tem só entra com a 3ª fonte (RSSSF e magyarfutball). Mando invertido no "
        "ogol: quando a matriz da Wikipédia tem o par ao contrário com o mesmo placar, vale a matriz (o transfermarkt "
        "desempata quando é preciso). Era amadora (1901 a 1925/26): a liga de Budapeste; a fase nacional contra os "
        "campeões do interior (1908/09, 1922/23 a 1925/26, pela RSSSF, sem data e sem mando) é uma fase à parte, fora dos "
        "números da liga (D-72). Temporadas com fases (1945/46 e 2000/01): a classificação é a tabela publicada da última "
        "fase (D-74); de 2001/02 a 2003/04, os grupos do título e de rebaixamento somam os pontos da fase regular.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em {cr['media']} tabelas, saldo em "
        f"{cr['saldo']}, confronto direto em {cr['confronto']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in linhas:
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in linhas:
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_hun.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os "
        "redirecionamentos): Kispest e Honvéd; MTK, Hungária, Bástya e Vörös Lobogó; Ferencváros e Kinizsi (1950-1956); "
        "Újpest e Dózsa; Videoton, Fehérvár e Vidi; Dunaferr e o Dunaújváros FC de 1952 são o mesmo clube. Exceções aos "
        "links: o artigo do Dunaújváros PASE (1998) aparece em 1969, 1977/78 e de 1998/99 a 2002/03 para o clube de 1952 "
        "(o PASE só jogou a 1ª divisão em 2014/15); o \"MOGÜRT\" de 1947/48 está ligado ao artigo da fábrica Ikarus na "
        "matriz e ao FőTAXI na tabela (fica o FőTAXI); \"FC Nagykanizsa\" e \"Nagykanizsai Olajbányász\" são o mesmo time "
        "em 1994/95 (um cadastro só, \"Nagykanizsa\"). Zugló (D-71): o VII. Kerületi SC (1920/21 e 1921/22, o artigo "
        "\"Turul FC\") e o Zuglói AC são dois cadastros; o Zuglói MADISZ de 1945 e 1945/46 é o Zuglói SE. O SZEOL (Szegedi "
        "EOL, 1975/76-1976/77) é o Szegedi EAC. Em 1999/00 os jogos do Gázszer (rodadas 1 a 17) ficam com ele, e a "
        "classificação com a linha oficial do Pécsi MFC, que comprou a vaga (D-70).",
        "- Os clubes das regiões anexadas na guerra (1938-1944) têm o país de hoje: Nagyváradi AC (Oradea) e Kolozsvári AC "
        "(Cluj-Napoca), Romênia; Újvidéki AC (Novi Sad), Sérvia; VSS Košice (o Kassai AC, também na fase nacional de "
        "1908/09), Eslováquia, o mesmo clube do tch-1.",
        "- Nas fontes sem link (ogol, RSSSF), o nome pelos padrões do cadastro (`PADROES`), com os nomes de época da RSSSF "
        "(\"Bp.Kinizsi\" = Ferencváros, \"Bp.Dózsa\" = Újpest, \"KAC\" = Kispest = Honvéd, \"Bástya\" = Szegedi AK até 1931 "
        "e \"Bp.Bástya\" = MTK em 1951-1952).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.",
        "- Nomes de época (D-03, item 6 do parecer de 26/12/2026): o nome da tabela da Wikipédia em cada temporada vira `epoca:<nome>:<faixa>` no `nomes_fonte` quando traz palavra nova ou não tem a palavra principal do nome de hoje (regra comum, `coleta/comum-europa/epocas.py`); a sigla por extenso (\"Budapesti AK\" do BAK, \"FTC\") e o nome de hoje mais longo que o de exibição ficam de fora (EPOCAS_IGNORAR).", "",
        "## O que não deu para coletar", "",
        "- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; só a ficha de cada jogo no ogol.",
        "- **Datas antes de 2000/01:** o ogol não tem os jogos (a página da edição vem vazia); a RSSSF e a Wikipédia só têm "
        "a matriz. Fonte possível: magyarfutball.hu (jogo a jogo).",
        "- **Diferenças de um gol entre a matriz e as tabelas** em algumas temporadas antigas: as duas matrizes (Wikipédia e "
        "RSSSF) dão o mesmo placar e as duas tabelas outro; fica a matriz nos jogos e os números publicados na "
        "classificação (temporada a temporada acima).",
        "- **Matrizes que não fecham por um gol ou um jogo** em temporadas antigas (1905, 1910/11, 1932/33, 1938/39, "
        "1942/43, 1943/44, 1945/46, 1972/73, 1985/86, 1999/00): sem 3ª fonte jogo a jogo, a classificação fica com os "
        "números publicados; a Wikipédia húngara (uma página por temporada) pode resolver.",
        "- **1902 Budapesti SC:** não está em 1903 e nenhuma fonte diz por quê (fica \"não caiu\", com a observação).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
