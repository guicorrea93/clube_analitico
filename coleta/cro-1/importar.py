"""Monta o pacote do campeonato croata (cro-1), 1992 a 2025/26, e o relatório docs/coleta/cro-1.md.

Base dos jogos: o calendário do ogol (data, hora e rodada) em todas as temporadas, o clube pelo código do ogol. A fase
regular são os jogos com rodada, separada dos grupos finais pelo primeiro encontro de cada par; os grupos finais
(1995/96: grupo do título da liga A; 1997/98 a 2005/06: grupos do título e de rebaixamento) pelas tabelas da Wikipédia.
A liga B de 1995/96, os grupos de 1995/96 com clubes da liga B e os play-offs de rebaixamento contra a 2ª divisão ficam
de fora.
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada, casada pelo nome e pelos
números). Campeões: RSSSF (kroachamp.html); artilheiros: RSSSF (kroatops.html). Sem autores dos gols e cartões (nem a
ESPN nem o football-data cobrem a liga).

Pontos: 2-1-0 até 1993/94, 3-1-0 depois.

Escopo (Guilherme, 09/12/2026): ver coleta/cro-1/edicoes.py.

Uso: python coleta/cro-1/importar.py
"""
from __future__ import annotations

import csv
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
import clubes_cro as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_cze as rsssf  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import DADOS, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio, nome_oficial, wiki_titulo  # noqa: E402
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "cro-1.md"
LOCAL = fuso.fuso("cro-1")   # fuso dos jogos (FUSO_LIGA de coleta/comum-europa/fuso.py)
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
    elif fuso.mudou_dia(data, hora, "ogol", "cro-1"):
        MARCAS[(t, "dia")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    else:
        local = fuso.hora_local(data, hora, "ogol", "cro-1")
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
    txt = (f"**Hora:** a hora local do jogo, no horário de Zagreb (`{LOCAL.key}`; PE-T1): "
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
PENALTIS: set = set()

ORDEM_FASES = {"Fase regional": 0, "Grupos": 0, "Liga": 0, "Fase regular": 0, "Grupo final": 3, "Grupo dos segundos": 3,
               "Grupo do título": 4, "Grupo intermediário": 5,
               "Grupo de rebaixamento": 6, "Desempate": 7, "Quartas de final": 7, "Semifinal": 8, "Final": 9, "Desempate da final": 10,
               "Play-off europeu": 11, "Play-off de rebaixamento": 12}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo); None = fica o do ogol.
# Fontes da revisão de 24/12/2026 (CRO1-003, CRO1-006, CRO1-007): o arquivo oficial da liga (hnl.hr, "sid" = a página da
# temporada, em data/coleta/cro-1/hnl/), o calendário do transfermarkt (data/coleta/cro-1/transfermarkt/) e a Wikipédia hr
HNL_URL = "https://hnl.hr/povijest/rezultati-i-poretci/?sid="
TM_URL = "https://www.transfermarkt.com/1-hnl/gesamtspielplan/wettbewerb/KR1/saison_id/"
_DATA_TM_HNL = "data do transfermarkt ({tm}) e da hnl.hr ({hnl}), que concordam; o ogol dá {ogol} (CRO1-006)"
CORRIGE_OGOL: dict[str, tuple] = {
    "4504711": ("2016-02-20", 2, 1, "o ogol dá 20/03/2016, dia em que os dois clubes jogaram a 28ª rodada; 20/02/2016 "
                "(23ª rodada) pela RSSSF, kroa2016"),
    # 1992/93: placar da liga (hnl.hr, sid=2), da Wikipédia hr (4. e 19. kolo) e da matriz da Wikipédia en, 3 fontes
    # contra o ogol (CRO1-003)
    "8673388": (None, 2, 2, f"placar da hnl.hr (4. kolo, 13.09.1992: \"Cibalia 2:2 Varteks\"; {HNL_URL}2), da Wikipédia hr "
                "e da matriz da Wikipédia en; o ogol dá 2-1 (CRO1-003)"),
    "8673503": (None, 1, 2, f"placar da hnl.hr (19. kolo, 28.03.1993: \"Varteks 1:2 Cibalia\"; {HNL_URL}2), da Wikipédia "
                "hr e da matriz da Wikipédia en; o ogol dá 2-2 (CRO1-003)"),
    # 1995/96: a 8ª rodada do play-off da liga A ("Liga za \"A\"") em 24/04/1996 pela liga; o ogol e a RSSSF ("8. kolo,
    # 28. 4. 96.") põem a 8ª e a 9ª no mesmo dia (CRO1-007)
    **{i: ("1996-04-24", None, None, f"8ª rodada do play-off da liga A em 24/04/1996 pela hnl.hr ({HNL_URL}5, \"8. kolo\" da "
           "Liga za \"A\"); o ogol e a RSSSF dão 28/04, o dia da 9ª rodada; a Wikipédia hr dá 23/04 (CRO1-007)")
       for i in ("8672786", "8672788", "8672785", "8672787")},
    # datas do ogol com um dia (ou mais) de diferença das duas outras fontes, que concordam entre si (CRO1-006)
    "8665504": ("2006-04-15", None, None, _DATA_TM_HNL.format(tm="2005/06", hnl="sid=15, 27. kolo", ogol="14/04/2006")),
    "8665507": ("2006-04-22", None, None, _DATA_TM_HNL.format(tm="2005/06", hnl="sid=15, 28. kolo", ogol="21/04/2006")),
    "435700": ("2008-11-19", None, None, "data do transfermarkt (2008/09) e da RSSSF (kroa09), que concordam; o ogol dá "
               "26/10/2008, que é a data da 12ª rodada (a hnl.hr, sid=18, dá a data da rodada a todos os jogos dela) "
               "(CRO1-006)"),
    "1722638": ("2011-08-20", None, None, _DATA_TM_HNL.format(tm="2011/12", hnl="sid=21, 5. kolo", ogol="21/08/2011")),
    "1722640": ("2011-08-20", None, None, _DATA_TM_HNL.format(tm="2011/12", hnl="sid=21, 5. kolo", ogol="21/08/2011")),
    "2826417": ("2014-04-15", None, None, _DATA_TM_HNL.format(tm="2013/14", hnl="sid=23, 31. kolo", ogol="16/04/2014")),
    "2826421": ("2014-04-15", None, None, _DATA_TM_HNL.format(tm="2013/14", hnl="sid=23, 31. kolo", ogol="16/04/2014")),
    "5439625": ("2017-11-04", None, None, _DATA_TM_HNL.format(tm="2017/18", hnl="sid=27", ogol="07/11/2017")),
    "5439687": ("2018-03-29", None, None, _DATA_TM_HNL.format(tm="2017/18", hnl="sid=27", ogol="31/03/2018")),
    "5439684": ("2018-03-30", None, None, _DATA_TM_HNL.format(tm="2017/18", hnl="sid=27", ogol="31/03/2018")),
    "5439716": ("2018-05-06", None, None, _DATA_TM_HNL.format(tm="2017/18", hnl="sid=27", ogol="05/05/2018")),
    "5439719": ("2018-05-08", None, None, _DATA_TM_HNL.format(tm="2017/18", hnl="sid=27", ogol="09/05/2018")),
    "6046968": ("2018-08-31", None, None, _DATA_TM_HNL.format(tm="2018/19", hnl="sid=28", ogol="01/09/2018")),
    "6046972": ("2018-09-16", None, None, _DATA_TM_HNL.format(tm="2018/19", hnl="sid=28", ogol="15/09/2018")),
    "6047017": ("2018-11-30", None, None, _DATA_TM_HNL.format(tm="2018/19", hnl="sid=28", ogol="01/12/2018")),
    "6944138": ("2019-09-15", None, None, _DATA_TM_HNL.format(tm="2019/20", hnl="sid=29", ogol="14/09/2019")),
    "11048405": ("2025-08-04", None, None, _DATA_TM_HNL.format(tm="2025/26", hnl="sid=35", ogol="02/08/2025")),
}
# jogo do ogol com mandante e visitante trocados, pelo código: id -> (placar do novo mandante ou None, motivo)
INVERTE_MANDO: dict[str, tuple] = {
    # 1995/96: o mando da liga (hnl.hr), da Wikipédia hr e da matriz da Wikipédia en (D-80, CRO1-004); a data de agosto
    # fica a do ogol (18/08), sem uma 3ª fonte (a hnl.hr e a Wikipédia hr dão 20/08, a data da rodada)
    "8672605": (None, f"mando da liga (hnl.hr, {HNL_URL}5, 2. kolo: \"Croatia 3:0 Cibalia\"), da Wikipédia hr e da matriz "
                "da Wikipédia en (D-80); mando nominal do Cibalia no ogol e na RSSSF (jogo em Zagreb, kroa96: \"[ZG]\"); "
                "a hnl.hr e a Wikipédia hr dão 20/08, a data da rodada (CRO1-004)"),
    "8672672": (None, f"mando da liga (hnl.hr, {HNL_URL}5, 13. kolo: \"Cibalia 2:2 Croatia\"), da Wikipédia hr e da "
                "matriz da Wikipédia en (D-80); mando nominal do Dinamo no ogol e na RSSSF (jogo em Vinkovci, kroa96: "
                "\"[VI]\") (CRO1-004)"),
    # 2009/10: o ogol tem os dois jogos como Varaždin 2-1 Lokomotiva, o de agosto com o mando trocado (CRO1-005)
    "836103": (None, f"mando da hnl.hr ({HNL_URL}19, 3. kolo: \"Varteks 2:1 Lokomotiva\") e do transfermarkt (2009/10); "
               "o ogol dá Lokomotiva 1-2 Varaždin (CRO1-005)"),
    "836223": ((2, 0), f"mando e placar da hnl.hr ({HNL_URL}19, 18. kolo: \"Lokomotiva 2:0 Varteks\", com a data da "
               "rodada, 27/02) e do transfermarkt (25/02/2010, Lokomotiva 2:0); o ogol dá Varaždin 2-1 Lokomotiva, o "
               "placar do jogo de agosto (CRO1-005)"),
}
# rodada do ogol trocada entre os dois jogos do mesmo par (os clubes inverteram o mando do calendário e o ogol guarda a
# rodada do calendário original): id -> (rodada, motivo). Rodada do transfermarkt, na ordem das datas da hnl.hr (CRO1-008)
_RODADA_TM = "rodada do transfermarkt ({a}), na ordem das datas da hnl.hr; o ogol dá a {r}ª (a do calendário original) (CRO1-008)"
CORRIGE_RODADA: dict[str, tuple] = {
    "4977629": (24, _RODADA_TM.format(a="2016/17", r=33)), "4977584": (33, _RODADA_TM.format(a="2016/17", r=24)),
    "9393043": (20, _RODADA_TM.format(a="2023/24", r=29)), "9392998": (29, _RODADA_TM.format(a="2023/24", r=20)),
    "10148973": (4, _RODADA_TM.format(a="2024/25", r=13)), "10148929": (13, _RODADA_TM.format(a="2024/25", r=4)),
    "11048453": (2, _RODADA_TM.format(a="2025/26", r=11)), "11048410": (11, _RODADA_TM.format(a="2025/26", r=2)),
    "11048464": (4, _RODADA_TM.format(a="2025/26", r=13)), "11048417": (13, _RODADA_TM.format(a="2025/26", r=4)),
    "11048537": (19, _RODADA_TM.format(a="2025/26", r=28)), "11048495": (28, _RODADA_TM.format(a="2025/26", r=19)),
}
# empate em pontos que a tabela oficial da liga (hnl.hr) decide pelo confronto direto e a Wikipédia en pelo saldo geral:
# temporada -> [(clube à frente, clube atrás, motivo)] (CRO1-002)
ORDEM_OFICIAL: dict[str, list[tuple]] = {
    "2005/06": [("NK Zagreb", "Cibalia", f"tabela oficial da liga ({HNL_URL}15, Liga za ostanak): 3º NK Zagreb, 4º Cibalia, "
                 "pelo confronto direto (5 a 5 pontos, 3-3 nos gols, 2 gols fora do NK Zagreb a 0; o cálculo do pacote não usa "
                 "os gols fora); a Wikipédia en põe pelo saldo geral")],
    "2009/10": [("Karlovac", "Osijek", f"tabela oficial da liga ({HNL_URL}19): 5º Karlovac, 6º Osijek, pelo confronto direto "
                 "(6 a 0 pontos); a Wikipédia en põe pelo saldo geral")],
    "2010/11": [("NK Zagreb", "Šibenik", f"tabela oficial da liga ({HNL_URL}20): 12º NK Zagreb, 13º Šibenik, pelo confronto "
                 "direto (4 a 1 pontos); a Wikipédia en põe pelo saldo geral")],
    "2011/12": [("NK Zagreb", "Cibalia", f"tabela oficial da liga ({HNL_URL}21): 5º NK Zagreb, 6º Cibalia, pelo confronto "
                 "direto (4 a 1 pontos); a Wikipédia en põe pelo saldo geral")],
}
# observação na linha da classificação final: (temporada, clube) -> texto
OBS_LINHA: dict[tuple, str] = {
    ("2011/12", "Varaždin"): f"tabela oficial da liga ({HNL_URL}21, \"VARAŽDIN (-1) *\"): 24 jogos, 2-3-19, 16-52 gols, 8 "
                             "pontos (os 8 jogos dados 3-0 só contam para os adversários); aqui os 30 jogos, que fecham "
                             "com os jogos do pacote (D-79, CRO1-012)",
}


def ordem_oficial(t: str, lista: list[str]) -> list[str]:
    """A ordem da tabela oficial da liga nos empates que ela decide pelo confronto direto (ORDEM_OFICIAL)."""
    lista = list(lista)
    for frente, atras, _ in ORDEM_OFICIAL.get(t, []):
        if frente in lista and atras in lista and lista.index(atras) < lista.index(frente):
            lista.remove(frente)
            lista.insert(lista.index(atras), frente)
    return lista
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos (desempate)
FASES_OGOL = {"1R", "2R", "QF", "SF", "F"}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("1995/96", "Marsonia", "Istra", "1995-10-22"): (0, 3, "W.O. (RSSSF, kroa96: \"0-3 (awd)\")"),
    ("1995/96", "Marsonia", "Suhopolje", "1996-04-07"): (0, 3, "W.O. (RSSSF, kroa96: \"0-3 awd\")"),
}
NAO_REBAIXADOS: dict[tuple, str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1995/96": ["Dinamo Zagreb x Cibalia: o ogol e a RSSSF dão Cibalia 0-3 Croatia (agosto) e Croatia 2-2 Cibalia "
                "(novembro), o mando nominal (o de agosto foi jogado em Zagreb e o de novembro em Vinkovci; kroa96: \"[ZG]\", "
                "\"[VI]\"). Fica o mando da liga (hnl.hr: \"Croatia 3:0 Cibalia\" no 2. kolo e \"Cibalia 2:2 Croatia\" no 13. "
                "kolo), que é o da Wikipédia hr e o da matriz da Wikipédia en (D-80, CRO1-004); o mando nominal fica na "
                "observação dos jogos",
                "a 8ª rodada do play-off da liga A fica em 24/04/1996, a data da liga (hnl.hr, \"8. kolo\" da Liga za "
                "\"A\"); o ogol e a RSSSF (\"8. kolo, 28. 4. 96.\") a põem no dia da 9ª rodada e a Wikipédia hr dá 23/04 "
                "(CRO1-007)",
                "classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título "
                "e do play-off da liga A (as tabelas oficiais da hnl.hr e da Wikipédia), e os pontos de bônus da fase "
                "regular ficam em ajuste_pontos"],
    "1997/98": ["classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título "
                "e do de rebaixamento (as tabelas oficiais da hnl.hr e da Wikipédia), e a metade dos pontos da fase "
                "regular, levada para os grupos, fica em ajuste_pontos"],
    "1998/99": ["classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título "
                "e do de rebaixamento (as tabelas oficiais da hnl.hr e da Wikipédia), e a metade dos pontos da fase "
                "regular, levada para os grupos, fica em ajuste_pontos"],
    "2006/07": ["a tabela da RSSSF dá 13 pontos ao Kamen Ingrad (3 vitórias e 4 empates); a da Wikipédia dá 11, com a punição "
                "de 2 pontos (\"docked 2 points\"), que a RSSSF não traz: fica a da Wikipédia"],
    "2009/10": ["Inter Zaprešić e NK Zagreb terminaram com 33 pontos; o Inter fica à frente pelo confronto direto (3-0 fora e "
                "1-3 em casa, 4 a 3 no total), como na tabela oficial da liga (hnl.hr)"],
    "2010/11": ["a tabela da RSSSF tem dois erros de digitação (Zadar 30 gols pró e Varaždin 37 contra, a Wikipédia e os jogos "
                "dão 31 e 38): fica a da Wikipédia, que fecha com os jogos"],
    "2011/12": ["o Varaždin não jogou duas partidas e foi excluído (rebaixado à liga do condado); as 8 partidas que faltavam "
                "ficaram 3-0 para os adversários (RSSSF, kroa2012: \"(awarded)\"). A tabela da RSSSF conta os 30 jogos (fecha "
                "com os jogos); a da Wikipédia e a oficial da liga (hnl.hr) dão ao Varaždin só os 24 jogados em campo e às "
                "outras os 3-0. Ficam os 30 jogos, com a tabela oficial na observação da linha (D-79, CRO1-012)"],
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo do ogol que não entra, pelo código: id -> motivo
IGNORA_OGOL: dict[str, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo). Fica 3-0 para o vencedor, com os gols de campo em "campo" (usados no cálculo)
MESA: dict[tuple, tuple] = {}
# clubes da liga B que jogaram a 2ª fase da liga A (1995/96: o Hrvatski Dragovoljac, vencedor da liga B, ganhou do
# Suhopolje a vaga no grupo do título; o Suhopolje foi ao play-off da liga A; RSSSF kroa96): entram só com os jogos dela
LIGA_EXTRA: dict[str, dict[str, str]] = {
    "1995/96": {"Hrvatski Dragovoljac": "vindo da liga B (1. B HNL), que venceu: só os jogos do grupo do título",
                "Suhopolje": "vindo da liga B (1. B HNL), como Mladost 127: só os jogos do play-off da liga A"},
}

COMPETICAO = {
    "slug": "cro-1", "nome": "Campeonato Croata", "nome_curto": "Croata", "tipo": "liga", "nivel": 1,
    "pais": "CRO", "pais_nome": "Croácia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Croata", "menu_painel": "Croácia · 1ª divisão",
    "do_painel": "do Campeonato Croata", "o_painel": "o Campeonato Croata",
    "observacao": "Os 35 títulos da 1ª divisão croata (Prva HNL; desde 2022/23 SuperSport HNL) desde a independência, de "
                  "1992 a 2025/26. Não inclui os campeonatos da guerra (1940/41 a 1943/44) nem as ligas regionais da "
                  "Croácia dentro da Iugoslávia.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + ["2026/27"])}  # noqa: E501


# temporadas em três turnos (12 clubes, 33 rodadas); a liga de 10 (desde 2013/14) tem quatro
TRES_TURNOS = {"1999/00", "2006/07", "2007/08", "2008/09", "2012/13"}
TURNOS_TXT = {2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}
# como os pontos da fase regular entram nos grupos finais
PONTOS_GRUPOS: dict[str, str] = {
    "1995/96": "com pontos de bônus pela posição na fase regular (5, 4, 3, 2 e 1 no grupo do título; 7 a 1 no play-off da "
               "liga A; 1 aos dois clubes da liga B)",
    "1997/98": "com a metade dos pontos da fase regular, arredondada para cima",
    "1998/99": "com a metade dos pontos da fase regular, arredondada para cima",
    **{t: "somando os pontos da fase regular" for t in ("2000/01", "2002/03", "2003/04", "2004/05", "2005/06")},
}
METADE = {"1995/96", "1997/98", "1998/99"}   # grupos que não somam os pontos da fase regular (bônus ou metade)
FORMATO = {
    "1995/96": "liga A com 12 clubes em turno e returno; na 2ª fase, grupo do título (os 5 primeiros e o Hrvatski "
               "Dragovoljac, vencedor da liga B) e play-off da liga A (os outros 7 e o Suhopolje, da liga B; aqui \"Grupo de "
               "rebaixamento\"), em turno e returno, com pontos de bônus pela posição na fase regular; ninguém caiu (a "
               "federação ampliou a 1ª divisão para 16 clubes)",
}


def turnos(t: str, n: int) -> int:
    return 4 if n == 10 else 3 if t in TRES_TURNOS else 2


def pontos(t: str) -> tuple[int, int, int]:
    return DOIS if ano_inicio(t) < 1994 else TRES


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
        rr = wiki_resultados(limpo, pernas=True)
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
                              "pen": pens.get((a, b)), "nota": limpar(n) or None})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start())})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"cro1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        if o["resultado"] in ("ADI", "ANU") or str(o["id"]) in IGNORA_OGOL:
            continue
        m = clubes.ogol(o["mandante_id"], t) or clubes.esd(o["mandante"])
        v = clubes.ogol(o["visitante_id"], t) or clubes.esd(o["visitante"])
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        obs = []
        if corr:
            novo = dict(o, data=corr[0] or o["data"], gols_mandante=o["gols_mandante"] if corr[1] is None else corr[1],
                        gols_visitante=o["gols_visitante"] if corr[2] is None else corr[2])
            muda_d = novo["data"] != o["data"]
            muda_p = (novo["gols_mandante"], novo["gols_visitante"]) != (o["gols_mandante"], o["gols_visitante"])
            obs.append(f"{'data e placar corrigidos' if muda_d and muda_p else 'data corrigida' if muda_d else 'placar corrigido'}"
                       f": {corr[3]}")
            o = novo
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rodada = int(r.group(1)) if r else None
        if str(o["id"]) in CORRIGE_RODADA:
            rodada, motivo = CORRIGE_RODADA[str(o["id"])]
            obs.append(f"rodada corrigida: {motivo}")
        j = {"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
             "gm": o["gols_mandante"], "gv": o["gols_visitante"], "rodada": rodada,
             "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
             "especial": None, "obs": None, "pen": None,
             "regular": bool(r) or not (o["fase"] or ""),
             "fase_fixa": "Desempate" if (o["fase"] or "") in FASES_OGOL else None}
        if str(o["id"]) in INVERTE_MANDO:   # o placar e os nomes acompanham o mando
            placar, motivo = INVERTE_MANDO[str(o["id"])]
            j["m"], j["v"], j["nm"], j["nv"], j["gm"], j["gv"] = j["v"], j["m"], j["nv"], j["nm"], j["gv"], j["gm"]
            if placar:
                j["gm"], j["gv"] = placar
            j["trocado"] = True
            obs.append(f"{'mando e placar corrigidos' if placar else 'mando corrigido'}: {motivo}")
        j["obs"] = "; ".join(obs) or None
        res.append(j)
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
        ini, fim = ("01-01", "12-31") if "/" not in t else ("06-15", "07-31")   # 1992: ano civil
        fora = not (f"{ano_inicio(t)}-{ini}" <= j["data"] <= f"{ano_fim(t)}-{fim}")
        if fora and cand[0][4][5:] == j["data"][5:]:
            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data da RSSSF; o ogol dá {j['data']} (ano errado)"
            j["data_ogol"], j["data"] = j["data"], cand[0][4]
            continue
        # senão, o ano da data da RSSSF é o mais perto da data do ogol (2019/20 foi até julho de 2020)
        validas = []
        for a in sorted({ano_inicio(t), ano_fim(t)}):
            try:
                validas.append((abs((date.fromisoformat(f"{a}{cand[0][4][4:]}") - date.fromisoformat(j["data"])).days),
                                f"{a}{cand[0][4][4:]}"))
            except ValueError:   # 29/02 fora de ano bissexto
                pass
        d_rs = min(validas)[1] if validas else j["data"]
        if d_rs != j["data"]:
            j["data_rs"] = d_rs
    # D-228: rodada de vários dias na RSSSF ("[Nov 15,16]"), sem o dia de cada jogo: fica o dia do ogol; se ele cair fora
    # do intervalo, a observação diz
    ivs = intervalos_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None:
            continue
        cand = [x for x in ivs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        j["intervalo_rs"] = d1, d2 = cand[0][4]
        if not d1 <= j["data"] <= d2:
            j["obs"] = "; ".join(x for x in (j["obs"], f"o ogol dá um dia fora do intervalo da RSSSF "
                                                       f"({data_entre(d1, d2)}); fica a do ogol") if x)
    return res


def football_data() -> dict[str, list[dict]]:
    """O football-data não tem a liga croata."""
    return defaultdict(list)


def carregar_espn() -> dict[str, list[dict]]:
    """A ESPN não tem a liga croata (a liga "cro.1" responde 400)."""
    return {}


def votar_espn(ogol: dict[str, list[dict]], espn: dict[str, list[dict]]) -> dict[str, str]:
    return {}


def texto_rs(arq: Path) -> str:
    """Página da RSSSF em texto: as páginas desde 2009/10 vêm em UTF-16 (com BOM), as outras em latin-1 ou UTF-8."""
    b = arq.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        import html
        return html.unescape(re.sub(r"<[^>]+>", "", b.decode("utf-16"))).replace("\r", "")
    return rsssf.texto(arq)


def campeoes_rsssf() -> dict[str, str]:
    """kroachamp.html, a parte "Since Independence": "1992    Hajduk Split"; o "1991 ... [unofficial championship]" fica
    de fora."""
    t = texto_rs(DADOS / "rsssf" / "kroachamp.html")
    t = t[t.find("Since Independence"):]
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+([^\s\d\[].*?)\s*$", t, re.M):
        if m.group(1) in TEMPORADAS:
            res[m.group(1)] = re.split(r"\s{2,}|\[", m.group(2))[0].strip()
    return res


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    from edicoes import rsssf_urls
    for url in rsssf_urls(t):
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists():
            return texto_rs(arq), url
    return None


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {}   # os nomes curtos ficam nos PADROES de clubes_cro.py
FIM_1A_DIVISAO = re.compile(r"^(Croatia 1B|Croatia 2nd|Second|2\.\s*HNL|Druga|Promotion|Goal ?scorers|Topscorers|Cup\b|"
                            r"Croatia Cup|Hrvatski Kup|Kup HNS)", re.I)


MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# D-228: cabeçalho de rodada de vários dias ("[Nov 15,16]", "[Mar 24-25]", "[Oct 31, Nov 1]", "[Aug 30-Sep 1]")
_MES_RS = (r"(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sept?(?:ember)?|Oct(?:ober)?|"
            r"Nov(?:ember)?|Dec(?:ember)?)")   # (o nome do mês inteiro: "[Marek 3, 5]" é autor de gol)
INTERVALO_RS = re.compile(rf"\[{_MES_RS}\.?\s+(\d{{1,2}})\s*(?:-|,|&|and)\s*(?:{_MES_RS}\.?\s+)?(\d{{1,2}})\s*\]")
ROMANOS = {r: i for i, r in enumerate("I II III IV V VI VII VIII IX X XI XII".split(), 1)}
LINHA_TABELA = re.compile(r"^\s*\d+\.?\s*[^\s\d].*?\s\d+\s+\d+\s+\d+\s+\d+\s+\d+\s*[-:\s]\s*\d+")
_CLUBES_1A: dict[str, set] = {}


def clubes_1a(t: str) -> set:
    """Clubes das tabelas da 1ª divisão da temporada na Wikipédia (com as famílias), para filtrar a página da RSSSF, que
    traz também as outras divisões e a copa."""
    if t not in _CLUBES_1A:
        W = ler_wiki(t)
        _CLUBES_1A[t] = {c for tb in W["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]
                         for c in clubes.familia(x["clube"])}
    return _CLUBES_1A[t]


def jogos_rsssf(t: str) -> list[dict]:
    """Jogos da 1ª divisão na página da temporada da RSSSF, nos formatos de data dela:
      "[Aug 22]" (às vezes a data da rodada), depois "Mandante   2-5 Visitante" ou "Mandante   awd Visitante [awarded 3-0]";
      "Mandante - Visitante   2:0 (24. VII. 2011.)" (2010/11 a 2011/12), com "(awarded)" no lugar da data.
    A seção da 1ª divisão começa na primeira linha de tabela e acaba no primeiro título de outra competição. O ano das
    datas "[Aug 22]" sai da temporada (de julho em diante, o ano de início). As páginas de 1992 a 1996/97 (em colunas,
    sem datas) ficam de fora."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, data, intervalo, dentro = [], None, None, False

    def iso(mes: int, dia: int) -> str | None:
        try:
            return date(ano_inicio(t) if mes >= 7 else ano_fim(t), mes, dia).isoformat()
        except ValueError:
            return None
    linhas = pg[0].split("\n")
    for i, l in enumerate(linhas):
        if not dentro:
            dentro = bool(LINHA_TABELA.match(l))
            continue
        if FIM_1A_DIVISAO.match(l):
            break
        cab = re.match(r"^\s*(\[|Round)", l)
        # D-228: cabeçalho de vários dias ("[Nov 15,16]", "[Oct 31, Nov 1]"): os jogos ficam sem o dia, com o intervalo
        # (antes ficavam com o 1º dia)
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
            data = f"{ano_inicio(t) if mes >= 7 else ano_fim(t)}-{mes:02d}-{int(m.group(2)):02d}"
            intervalo = None
            continue
        # 2025/26: "  1    1.8.2025.  Lokomotiva Zagreb  Vukovar 1991       1  0" (rodada, data, mandante, visitante, gols)
        m = re.match(r"^\s*\d+\s+(\d+)\.(\d+)\.(\d{4})\.\s+(\S.*?)\s{2,}(\S.*?)\s+(\d+)\s+(\d+)\s*$", l)
        if m:
            res.append({"m": nome_rs(m.group(4)), "v": nome_rs(m.group(5)), "gm": int(m.group(6)), "gv": int(m.group(7)),
                        "data": f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}", "awd": False, "nota": ""})
            continue
        m = re.match(r"^\s*(\S.*?)\s+-\s+(\S.*?)\s{2,}(\d+):(\d+)\s*(?:\((\d+)\.\s*([IVX]+)\.\s*(\d{4})\.?\)|\((awarded)\))?\s*$",
                     l)
        if m:
            d = f"{m.group(7)}-{ROMANOS[m.group(6)]:02d}-{int(m.group(5)):02d}" if m.group(7) else None
            res.append({"m": nome_rs(m.group(1)), "v": nome_rs(m.group(2)), "gm": int(m.group(3)), "gv": int(m.group(4)),
                        "data": d, "awd": bool(m.group(8)), "nota": "awarded" if m.group(8) else ""})
            continue
        m = re.match(r"^\s*(\S.*?)\s+awd\s+(\S.*?)(?:\s{2,}|\t|\[|$)(.*)", l)
        if m:
            nota, k = m.group(3).strip(), i + 1
            while nota and "]" not in nota and k < len(linhas) and k < i + 4:   # a nota continua nas linhas de baixo
                nota += " " + linhas[k].strip()
                k += 1
            nota = re.sub(r"\s+", " ", nota).strip().strip("[]")
            aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
            res.append({"m": nome_rs(m.group(1)), "v": nome_rs(m.group(2)), "gm": int(aw.group(1)) if aw else None,
                        "gv": int(aw.group(2)) if aw else None, "data": data, "awd": True, "nota": nota})
            if intervalo:
                res[-1]["intervalo"] = intervalo
            continue
        m = re.match(r"^\s*(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)(?:\s{2,}|\t|\[|$)", l)
        if m and (data or intervalo):
            res.append({"m": nome_rs(m.group(1)), "v": nome_rs(m.group(4)), "gm": int(m.group(2)), "gv": int(m.group(3)),
                        "data": data, "awd": False, "nota": ""})
            if intervalo:
                res[-1]["intervalo"] = intervalo
    cs = clubes_1a(t)
    return [x for x in res if x["m"] & cs and x["v"] & cs and not x["m"] & x["v"]]


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    return [(x["m"], x["v"], x["gm"], x["gv"], x["data"]) for x in jogos_rsssf(t)
            if x["data"] and x["gm"] is not None and not x["awd"]]


def intervalos_rsssf(t: str) -> list[tuple[set, set, int, int, tuple[str, str]]]:
    """Jogos sob um cabeçalho de vários dias na página da temporada da RSSSF (D-228), com o intervalo (1º dia, último)."""
    return [(x["m"], x["v"], x["gm"], x["gv"], x["intervalo"]) for x in jogos_rsssf(t)
            if x.get("intervalo") and x["gm"] is not None and not x["awd"]]


def data_entre(d1: str, d2: str) -> str:
    """D-228: "data entre 20 e 21/05", ou "data entre 30/11 e 01/12" quando o intervalo atravessa o mês (e com o ano, se
    atravessar o ano)."""
    a, b = date.fromisoformat(d1), date.fromisoformat(d2)
    if a.year != b.year:
        return f"data entre {a:%d/%m/%Y} e {b:%d/%m/%Y}"
    return f"data entre {a:%d} e {b:%d/%m}" if a.month == b.month else f"data entre {a:%d/%m} e {b:%d/%m}"


def nome_rs_1(s: str) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)


def nome_rs(s: str) -> set:
    c = RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[dict]:
    """Jogos decididos fora de campo na página da temporada da RSSSF ("awd", "(awarded)")."""
    return [x for x in jogos_rsssf(t) if x["awd"]]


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
LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(-?\d+)(?:\s+(-?\d+))?(?:\s.*)?$")


LINHA_TAB_SEM_PONTO = re.compile(r"^\s*(\d+)\s+(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(-?\d+)()(?:\s.*)?$")


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da página da temporada: o formato do tcheco ("1.Pafos FC 26 20 2 4 50-12 62") ou o antigo, em
    colunas ("1. APOEL Nicosia  14 12 0 2 52 15 [GD] 24")."""
    pg = pagina_rsssf(t)
    if not pg:
        return None
    tbs = rsssf.tabelas(pg[0])
    if tbs:
        return tbs[0], pg[1]
    texto = pg[0][max(pg[0].find("Final Table"), 0):]
    cab = next((l for l in texto.split("\n") if "Played" in l), "")
    gd_antes = re.search(r"\bGD\b.*Points", cab) is not None
    linhas = []
    for l in texto.split("\n"):
        # também "  16  Varaždin   30   2   3  25  16  70    8 [-1]" (2010/11 e 2011/12: posição sem ponto)
        m = LINHA_TAB.match(l.replace("\t", " ")) or LINHA_TAB_SEM_PONTO.match(l.replace("\t", " "))
        if m:
            pos, nome, j, v, e, d, gp, gc, a, b = m.groups()
            pts = int(b) if (b and gd_antes) else int(a)
            linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": pts})
        elif linhas and l.strip() and not l.startswith(("-", " ")) and not re.match(r"^\s*\d+\.", l):
            break
    return (linhas, pg[1]) if linhas else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a liga B de 1995/96 e 1996/97 (Prva B HNL, a 2ª divisão de fato), a
    2ª divisão e os play-offs de acesso e rebaixamento."""
    return bool(re.search(r"(?i)prva b|second league|second division|2\. hnl|druga|promotion|relegation play",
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
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": None, "pen": None,
                       "obs": (f"nota da matriz da Wikipédia: {nota}" if nota else None)})
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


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
    liga = {x["clube"] for x in maior["ativos"]} | set(LIGA_EXTRA.get(t, {}))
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
        formato = f"pontos corridos ({TURNOS_TXT[turnos(t, len(maior['ativos']))]})"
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
    grupos_tb.sort(key=lambda tb: min(ordem_reg.index(x["clube"]) for x in tb["ativos"] if x["clube"] in ordem_reg))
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
    elif len(grupos_tb) == 2:
        formato = (f"fase regular em turno e returno ({len(maior['ativos'])} clubes); grupos do título e de rebaixamento "
                   f"({len(grupos_tb[0]['ativos'])} clubes cada) em turno e returno, {PONTOS_GRUPOS.get(t, '')}")
    else:   # 1995/96: só o grupo do título é da liga A; o play-off da liga A tem clubes da liga B
        formato = (f"fase regular da liga A em turno e returno ({len(maior['ativos'])} clubes); grupo do título "
                   f"({len(grupos_tb[0]['ativos'])} clubes) em turno e returno, {PONTOS_GRUPOS.get(t, '')}; os outros vão "
                   "ao play-off da liga A com os primeiros da liga B (fora do pacote)")
    if fixos:
        formato += "; play-off europeu" if any(j["fase"] == "Play-off europeu" for j in fixos) else "; desempate em jogo extra"
    formato = FORMATO.get(t, formato)
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """kroatops.html: " 1992      Ardian Kozniku       Hajduk       12"; empate nas linhas seguintes, sem a temporada
    ("           Mirko Maric          Osijek       20"). Nome completo, sem os acentos; o clube abreviado ("I. Zapresic")."""
    res, t = [], None
    for l in texto_rs(DADOS / "rsssf" / "kroatops.html").split("\n"):
        if l.strip().startswith("Title of topscorers"):
            break
        m = re.match(r"^\s{0,3}(\d{4}(?:/\d{2})?)?\s+(\S.*?)\s{2,}(\S.*?)\s{2,}(\d+)\s*$", l.replace("\t", "  "))
        if not m:
            if not l.strip():
                continue
            t = None
            continue
        if m.group(1):
            t = m.group(1)
        if t not in TEMPORADAS:
            continue
        nome_c = ARTILHEIRO_CLUBE_RS.get(m.group(3).strip(), m.group(3).strip())
        c = clubes.esd(nome_c)
        if c is None:
            ocorr[t].append(f"artilheiro sem um clube só na lista da RSSSF: {m.group(2)} ({m.group(3)})")
        nome_rs, gols, fonte = m.group(2).strip(), int(m.group(4)), "RSSSF (tablesk/kroatops.html)"
        if (t, nome_rs) in CORRIGE_ARTILHEIRO:
            gols, motivo = CORRIGE_ARTILHEIRO[(t, nome_rs)]
            if hns_gols(nome_rs, t) != gols:
                raise SystemExit(f"{t}: a lista da HNS não confirma {gols} gols de {nome_rs}")
            fonte += f"; gols: {motivo}"
            ocorr[t].append(f"artilheiro {nome_rs}: {gols} gols ({motivo})")
        nome = grafia(t, nome_rs)
        if nome != nome_rs:
            fonte += "; grafia da Wikipédia en (caixa \"league topscorer\")"
        res.append({"temporada": t, "jogador": nome, "clube": clubes.exibicao(c) if c else None,
                    "gols": gols, "fonte": fonte})
    # conferência com a lista oficial da federação (HNS, gols de cada jogador por temporada, até 2024/25)
    iguais, difs, sem = 0, [], []
    for a in res:
        g = hns_gols(a["jogador"], a["temporada"])
        if g is None:
            sem.append(a["temporada"])
        elif g == a["gols"]:
            iguais += 1
        else:
            difs.append(f"{a['temporada']} {a['jogador']}: {a['gols']}, HNS {g}")
    ocorr["_hns"] = [f"{iguais} de {len(res)} artilheiros com os mesmos gols na lista oficial da HNS"
                     + (f"; diferentes: {', '.join(difs)}" if difs else "")
                     + (f"; sem a temporada na lista, que vai até 2024/25: {', '.join(sem)}" if sem else "")]
    return res


# clube abreviado na lista de artilheiros da RSSSF
ARTILHEIRO_CLUBE_RS = {"I. Zapresic": "Inter Zaprešić", "Croatia": "Dinamo Zagreb", "Zagreb": "NK Zagreb"}
# gols do artilheiro na RSSSF que as outras fontes corrigem: (temporada, nome na RSSSF) -> (gols, motivo). A lista oficial
# da federação (HNS, "Strijelci SuperSport HNL - bez AG", gols de cada jogador por temporada; data/coleta/cro-1/hns/) é a
# 3ª fonte
CORRIGE_ARTILHEIRO: dict[tuple, tuple] = {
    ("2012/13", "Leon Benko"): (18, "18 pela lista oficial da HNS, pela Wikipédia en (\"18 goals\") e hr (\"18 golova\") e "
                                   "pelo transfermarkt (18 gols em 30 jogos); a RSSSF dá 19 (CRO1-009)"),
    ("1997/98", "Mate Baturina"): (19, "19 pela lista oficial da HNS (1997/98: 19), pela Wikipédia en (\"Mate Baturina (19)\") "
                                       "e pela lista de artilheiros da Wikipédia hr; a RSSSF dá 18 (CRO1-010)"),
}
_HNS: dict | None = None
HNS_NOME = {"Fatos Bećiraj": "BEQIRAJ FATOS"}   # grafia albanesa na lista da HNS


def _dobra(s: str) -> list[str]:
    return re.sub(r"[^a-z ]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).split()


def hns_gols(jogador: str, t: str) -> int | None:
    """Gols do jogador na temporada pela lista oficial da HNS ("SOBRENOME NOME"): o sobrenome (última palavra) e mais uma
    palavra do nome iguais, sem acento; None se a lista não tem a temporada ou o jogador."""
    global _HNS
    if _HNS is None:
        _HNS = json.loads((DADOS / "hns" / "strijelci.json").read_text(encoding="utf-8"))["jogadores"]
    if jogador in HNS_NOME:
        return _HNS.get(HNS_NOME[jogador], {}).get(t)
    f = _dobra(jogador)
    cand = []
    for n in _HNS:
        h = _dobra(n)
        # o sobrenome (1 ou 2 palavras: "DA SILVA EDUARDO") no fim do nome e mais uma palavra do prenome
        if t in _HNS[n] and any(h[:k] == f[-k:] and set(h[k:]) & set(f[:-k]) for k in (1, 2) if len(f) > k):
            cand.append(n)
    return _HNS[cand[0]][t] if len(cand) == 1 else None


def grafia(t: str, nome: str) -> str:
    """O nome do artilheiro com os acentos da Wikipédia en (caixa "league topscorer" do artigo da temporada, CRO1-011): o
    nome todo, quando é o mesmo sem acento, hífen e maiúscula ("Antonio Mirko Colak" -> "Antonio-Mirko Čolak"); senão,
    palavra por palavra ("Tomo Sokota" -> "Tomo Šokota", com o prenome da RSSSF e da HNS)."""
    m = re.search(r"league topscorer\s*=([^\n]*)", texto_wiki(t))
    if not m:
        return nome
    wiki = [limpar(x.split("|")[-1]).strip() for x in re.findall(r"\[\[([^\]]+)\]\]", m.group(1))]
    for w in wiki:
        if _dobra(w) == _dobra(nome):
            return w
    pal = {p for w in wiki for p in re.split(r"[\s-]+", w)}
    return " ".join(next((p for p in pal if _dobra(p) == _dobra(x)), x) for x in nome.split())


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
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte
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
        if t in ogol:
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
            est = liga_wiki(t, W, pts, ocorr[t])
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        trs = tabela_rsssf(t) if t >= OGOL_DESDE else None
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
                if j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl and len(pl) == 1 \
                        and (j["gm"], j["gv"]) not in pl:
                    difs[frozenset((j["m"], j["v"]))].append(j)
            for par, js in difs.items():
                for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                    if any(j.get("trocado") for j in grupo_js):
                        continue
                    antes = distancia(tuple(par))
                    antes_res = distancia(tuple(par), (1, 2, 3))
                    velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                    for j in grupo_js:
                        j["gm"], j["gv"] = mz_reg[(j["m"], j["v"])][0]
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
                                j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"placar do ogol, que fecha com as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (ogol), que fecha com "
                                                f"as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}")
                            continue
                        for j, vp, campo in zip(grupo_js, velhos, campos):
                            j["campo"] = campo
                            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + (f"resultado decidido fora de campo ({vp[0]}-{vp[1]} no ogol); placar de campo "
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
                            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                            f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                            + (", que fecha pior com as tabelas" if d < antes else ""))
                    else:
                        for j, vp in zip(grupo_js, velhos):
                            j["gm"], j["gv"] = vp
            # ---- ogol x página da RSSSF (jogos com data): placar ou mando diferentes, quando a matriz da Wikipédia concorda
            # com a RSSSF; o placar só muda se não fechar pior com as tabelas (o mando não muda as tabelas)
            for x in jogos_rsssf(t):
                if x["awd"] or not (x["data"] or x.get("intervalo")) or x["gm"] is None:
                    continue
                d_x = date.fromisoformat(x["data"] or x["intervalo"][0])   # (D-228: o 1º dia do intervalo, só para casar)

                def perto(j):
                    return j["data"] and abs((date.fromisoformat(j["data"]) - d_x).days) <= 3 and j["fonte"] == "ogol" \
                        and not j["especial"] and not j.get("trocado")
                cand = [j for j in jogos if j["m"] in x["m"] and j["v"] in x["v"] and perto(j)]
                inv = [j for j in jogos if j["m"] in x["v"] and j["v"] in x["m"] and perto(j)]
                if len(cand) == 1 and (cand[0]["gm"], cand[0]["gv"]) != (x["gm"], x["gv"]):
                    j = cand[0]
                    pl_mz = Counter(mz_w.get((j["m"], j["v"]), []))
                    pl_og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"]))
                    if pl_mz[(x["gm"], x["gv"])] <= pl_og[(x["gm"], x["gv"])]:
                        continue   # a matriz não confirma a RSSSF
                    antes, velho = distancia((j["m"], j["v"])), (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    if distancia((j["m"], j["v"])) > antes:
                        j["gm"], j["gv"] = velho
                        continue
                    j["trocado"] = True
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"placar da RSSSF e da matriz da Wikipédia; o ogol dá {velho[0]}-{velho[1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']} pela RSSSF e pela matriz da "
                                    f"Wikipédia; o ogol dá {velho[0]}-{velho[1]}")
                elif not cand and len(inv) == 1 and (inv[0]["gm"], inv[0]["gv"]) == (x["gv"], x["gm"]):
                    j = inv[0]
                    pl_mz = Counter(mz_w.get((j["v"], j["m"]), []))
                    pl_og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["v"], j["m"]))
                    if pl_mz[(x["gm"], x["gv"])] <= pl_og[(x["gm"], x["gv"])]:
                        continue
                    j["m"], j["v"], j["nm"], j["nv"] = j["v"], j["m"], j["nv"], j["nm"]
                    j["gm"], j["gv"] = j["gv"], j["gm"]
                    j["trocado"] = True
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + "mando pela RSSSF e pela matriz da Wikipédia (o ogol troca mandante e visitante)"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): mando pela RSSSF e pela matriz da Wikipédia; o ogol "
                                    f"dá {j['v']} x {j['m']}")
            # W.O. pelas notas da RSSSF: o jogo ganha a marca, a nota e o placar dado pela federação (o placar de campo fica
            # na observação)
            for x in awd_rsssf(t):
                cand = [j for j in jogos if j["m"] in x["m"] and j["v"] in x["v"] and j["fonte"] == "ogol"]
                if len(cand) > 1 and (x["data"] or x.get("intervalo")):
                    d_x = date.fromisoformat(x["data"] or x["intervalo"][0])   # (D-228: o 1º dia do intervalo, só para casar)
                    cand = [j for j in cand if j["data"] and abs((date.fromisoformat(j["data"]) - d_x).days) <= 3]
                if len(cand) > 1 and x["gm"] is not None:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (x["gm"], x["gv"])] or cand
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(x['m'])} x {sorted(x['v'])} "
                                    f"[{x['nota']}]")
                    continue
                j = cand[0]
                if j["especial"]:
                    continue
                j["especial"] = "awd"
                txt = f"resultado decidido fora de campo (RSSSF: \"{x['nota']}\")"
                if x["gm"] is not None and (j["gm"], j["gv"]) != (x["gm"], x["gv"]):
                    txt += f"; o ogol dá o placar de campo, {j['gm']}-{j['gv']}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']}, decidido fora de campo "
                                    f"(RSSSF: \"{x['nota']}\"); o ogol dá {j['gm']}-{j['gv']}")
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                j["obs"] = (j["obs"] + "; " if j["obs"] else "") + txt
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
                                f"jogo: fica o dia do ogol (D-228); {fora_iv} fora do intervalo")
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

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        punicao: dict[str, int] = {}   # só a da fase regular; nos grupos finais o ajuste é a divisão dos pontos ao meio
        publicados: dict[str, list[int]] = {}
        publicados_liga: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                if x["ajuste"]:
                    ajuste[x["clube"]] = x["ajuste"]
                    if not e["fase"].startswith("Grupo"):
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
            ordem_tb = ordem_oficial(t, [x["clube"] for x in tb["ativos"]])   # CRO1-002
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
            # a tabela oficial da liga decide o empate pelo confronto direto (CRO1-002; em 2005/06 com os gols fora, que o
            # cálculo não usa): o critério da fase é o confronto direto
            if ordem_tb != [x["clube"] for x in tb["ativos"]]:
                cr = "confronto"
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = len(tb["ativos"]) * (len(tb["ativos"]) - 1) * (turnos(t, len(tb["ativos"])) if unica else 2) // 2
            if len(e["jogos"]) != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        ordem = ordem_oficial(t, ordem)   # empates decididos pelo confronto direto na tabela oficial (CRO1-002)
        for frente, atras, motivo in ORDEM_OFICIAL.get(t, []):
            ocorr[t].append(f"{frente} à frente de {atras} (mesmos pontos): {motivo}")
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        fin_ = sorted((j for j in jogos if j["fase"] == "Desempate da final" and j["gm"] is not None and j["gm"] != j["gv"]),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc, perd = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
            if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
                i, k = ordem.index(perd), ordem.index(venc)
                ordem[i], ordem[k] = venc, perd
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off"))]
        if est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # grupos finais que não somam os pontos da fase regular (bônus ou metade): a classificação final é a tabela
        # publicada da última fase (D-74, CRO1-001), com os números só dos jogos do grupo e os pontos levados da fase
        # regular em ajuste_pontos (positivo)
        fase_final: dict[str, str] = {}
        if t in METADE:
            grupos_ = [e for e in etapas if e["fase"].startswith("Grupo")]
            so_g = calcular([j for e in grupos_ for j in e["jogos"]], pts)
            for e in grupos_:
                for x in e["tb"]["ativos"]:
                    numeros[x["clube"]] = list(so_g[x["clube"]])
                    fase_final[x["clube"]] = e["fase"]
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas if e["fase"].startswith("Grupo d") for x in e["tb"]["ativos"]}
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else "2026/27"
        if prox != "2026/27" and ano_inicio(prox) - ano_inicio(t) > 1:   # a temporada seguinte não teve campeão
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
        else:
            rebaixados = set()
            for c in ordem:
                if c not in clubes_de[prox]:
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
        if nome_rs and clubes.esd(nome_rs) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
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
            if c in publicados_liga:
                obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if c in LIGA_EXTRA.get(t, {}):
                obs.append(LIGA_EXTRA[t][c])
            if (t, c) in NAO_REBAIXADOS:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if c in fase_final:
                nome_f = {"Grupo do título": "grupo do título", "Grupo de rebaixamento": "grupo de rebaixamento"}[fase_final[c]]
                if t == "1995/96" and fase_final[c] == "Grupo de rebaixamento":
                    nome_f = "play-off da liga A"
                levado = ("bônus de 1 ponto dos clubes vindos da liga B" if c in LIGA_EXTRA.get(t, {}) else
                          "bônus pela posição na fase regular" if t == "1995/96" else
                          "metade dos pontos da fase regular, arredondada para cima")
                obs.append(f"números só dos jogos do {nome_f} (tabela da última fase, D-74); {aj:+d} em ajuste_pontos: "
                           f"pontos levados ({levado})")
            if (t, c) in OBS_LINHA:
                obs.append(OBS_LINHA[(t, c)])
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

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
                hora_f = fuso.hora_local(x["data"], x["hora"], "football-data", "cro-1")
                if fuso.mudou_dia(x["data"], x["hora"], "football-data", "cro-1"):
                    ocorr[t].append(f"hora do football-data que passa da meia-noite no horário de Zagreb: "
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
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"classificação final pela tabela da última fase (D-74): os números são só os dos grupos finais, "
            f"{PONTOS_GRUPOS[t]} (os pontos levados da fase regular ficam em ajuste_pontos)"
            if t in METADE else "",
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
            ida_volta = f.startswith("Play-off")
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        for tipo, txt in (("dia", "passa da meia-noite no horário de Zagreb"),
                          ("fora", "cai antes das 08:00 ou depois das 22:59 no horário local")):
            js_m = MARCAS.get((t, tipo), [])
            if js_m:
                ocorr[t].append(f"hora do ogol que {txt} (a marca de hora desconhecida do ogol), fica sem hora: "
                                + (f"{len(js_m)} jogos" if len(js_m) > 5 else "; ".join(js_m)))
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao),
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {clubes.exibicao(campeao)}", flush=True)

    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    tab["paises"] = [{"codigo": "CRO", "nome": "Croácia", "confederacao": "UEFA"}]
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
    n_datas = sum(1 for t, *_ in linhas for o in ocorr.get(t, []) if "datas do ogol diferentes da RSSSF" in o)
    out = [
        "# Campeonato Croata (1ª divisão) — coleta de dados", "",
        "Gerado por `python coleta/cro-1/importar.py`. Pacote em `data/coleta/cro-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1992 a 2025/26: os 35 títulos da 1ª divisão croata desde a independência (lista "
        "da RSSSF).", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['clubes'])} clubes. Sem autores dos gols e cartões (nem a ESPN "
        "nem o football-data cobrem a liga).", "",
        texto_hora(), "",
        "**Fontes:**",
        "- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em "
        "`data/cache/ogol-cro-1/`;",
        "- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);",
        "- RSSSF: página de cada temporada (tabela e, desde 1997/98, os jogos com data, para conferir placar, mando e W.O.), "
        "lista de campeões e de artilheiros;",
        "- revisão de 24/12/2026 (achados CRO1-001 a CRO1-012): o arquivo oficial da liga (hnl.hr, jogos e tabelas oficiais "
        "de 17 temporadas, em `data/coleta/cro-1/hnl/`), o calendário do transfermarkt (rodada e data, 12 temporadas, em "
        "`data/coleta/cro-1/transfermarkt/`), a lista oficial de artilheiros da federação (HNS, gols de cada jogador por "
        "temporada até 2024/25, em `data/coleta/cro-1/hns/`) e a Wikipédia hr (1995/96 e 2012/13, em "
        "`data/coleta/cro-1/wikipedia-hr/`); cada correção está no importador com a fonte.", "",
        f"**Artilheiros:** {' '.join(ocorr.get('_hns', []))}. Nomes com os acentos da Wikipédia en (caixa \"league "
        "topscorer\").", "",
        "**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a "
        "oficial (com grupos finais, o grupo do título, depois o de rebaixamento). Pontos 2-1-0 até 1993/94 e 3-1-0 depois. "
        "Rebaixado = clube que não está na 1ª divisão na temporada seguinte. Placar ou mando do ogol diferente da RSSSF: "
        "fica o da RSSSF quando a matriz da Wikipédia concorda com ela e as tabelas não fecham pior. A liga B de 1995/96 e "
        "1996/97 (Prva B HNL) e os play-offs de rebaixamento contra a 2ª divisão ficam de fora.", "",
        "**Formatos:** 1992 em ano civil (fevereiro a junho), sem rebaixamento; turno e returno com 16 a 18 clubes até "
        "1996/97, em 2001/02 e de 2009/10 a 2011/12; 1995/96 em liga A e liga B, com 2ª fase (grupo do título e play-off da "
        "liga A, cada um com um clube da liga B); grupos do título e de rebaixamento depois da fase regular em 1997/98, "
        "1998/99 e de 2000/01 a 2005/06; três turnos com 12 clubes em 1999/00, de 2006/07 a 2008/09 e em 2012/13; quatro "
        "turnos com 10 clubes desde 2013/14.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, média de gols em {cr['media']}).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_cro.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os "
        "redirecionamentos): HAŠK Građanski, Croatia Zagreb e Dinamo Zagreb são o mesmo clube; Varteks e Varaždin (o de "
        "1931, extinto em 2015) também; Inker e Inter Zaprešić; Mladost 127 e Suhopolje; Zadarkomerc e Zadar; NK Pula, "
        "Pula 1856 e Istra 1961. Separados, como na Wikipédia: Varaždin (1931-2015) e Varaždin (2012); Istra (o antigo) e "
        "Istra 1961; Vukovar '91 e Vukovar 1991; Radnik Velika Gorica e Gorica (2009).",
        "- Clubes que o ogol junta num código e a Wikipédia separa (os dois Varaždin, Istra e Istra 1961, os dois Vukovar): "
        "fica o membro da família que está nas tabelas da temporada. O código 12437 do ogol (\"NK Pomorac Kostrena\") é o "
        "Primorac Stobreč em 1993/94 e 1994/95 (tabelas e matrizes da RSSSF e da Wikipédia).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Autores dos gols e cartões:** nem a ESPN nem o football-data cobrem a liga croata, e as páginas da RSSSF não "
        "trazem os autores.",
        "- **A liga B de 1995/96 e 1996/97** (a 2ª divisão de fato) e os play-offs de rebaixamento: fora do escopo.",
        f"- **Datas conferidas:** em {n_datas} temporadas há datas do ogol diferentes da RSSSF em dias (a RSSSF às vezes "
        "dá a data da rodada); ficam as do ogol (contadas temporada a temporada acima).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
