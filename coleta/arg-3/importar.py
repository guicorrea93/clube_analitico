"""Junta as fontes do 3º nível argentino e grava o pacote em data/coleta/arg-3/pacote/ e o relatório em docs/coleta/arg-3.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): base de jogos, fases, grupos, rodadas, datas, local e autores dos gols (arg3-*.html, 1986/87-2009/10;
  a seção da Primera B das páginas anuais de 2010/11 em diante). As tabelas publicadas na página são a conferência; a lista
  de campeões arg3champ.html dá o campeão.
- Wikipédia em espanhol: jogos de 2012/13 e 2026 (a RSSSF não traz) e a ficha (segunda fonte do campeão e do vice).
- A ESPN e o ogol não entram (sem calendário do 3º nível baixado).

Uso: python coleta/arg-3/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
import importlib.util  # noqa: E402

# o separador de autores dos gols é o do arg-1 (mesmas páginas, mesmo autor); carregado pelo caminho, sem pôr a pasta do arg-1
# no caminho de módulos (ela tem edicoes.py, explicacoes.py... com o mesmo nome dos daqui)
_spec = importlib.util.spec_from_file_location("autores_arg1", AQUI.parent / "arg-1" / "autores.py")
autores = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(autores)
import outras_fontes  # noqa: E402
from clubes_arg3 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, preparar, soma  # noqa: E402
import ajustes_sul  # noqa: E402
import ordem_final  # noqa: E402
import rebaixados_sul  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from campeoes_wiki import VICES_ES  # noqa: E402
from ler_rsssf import campeoes, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou)
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 0, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0,
              "Desempate do 2º lugar": 1, "Fase final": 2, "Torneio de promoção": 2, "Oitavas de final": 3, "Quartas de final": 4,
              "Semifinal": 5, "Final": 6, "Desempate do título": 6, "Desempate do 1º turno": 0, "Desempate do grupo": 1,
              "Disputa do 3º lugar": 5,
              # o reducido (playoff pelo 2º acesso) e a promoção contra a 2ª divisão não mudam a ordem da classificação;
              # o Transición de 2020-21 (grupo do 1º acesso) é a fase final daquela temporada
              "Transición: 1º acesso": 2, "Desempate do 3º acesso": 0, "Desempate do 3º acesso (contra o Federal A)": 0,
              "Reducido": 0, "Reducido: 1ª fase": 0, "Reducido: 2ª fase": 0, "Reducido: 3ª fase": 0, "Reducido: oitavas de final": 0,
              "Reducido: quartas de final": 0, "Reducido: semifinal": 0, "Reducido: final": 0, "Desempate da promoção (contra a 2ª divisão)": 0}
# ARG3-003 (23/12/2026): edições em que o Reducido decide o título (Wikipédia es: 1999/00 e 2000/01 "El ganador del reducido
# obtuvo el único ascenso"; 2001/02 idem; 2022 "torneo reducido ... por el título de campeón"): a fase alcançada nele vale
# para a ordem da classificação (D-02), como as fases de mata-mata do título
TITULO_NO_REDUCIDO = {"1999/00", "2000/01", "2001/02", "2022"}
NIVEL_REDUCIDO = {"Reducido": 1, "Reducido: 1ª fase": 1, "Reducido: 2ª fase": 2, "Reducido: 3ª fase": 3,
                  "Reducido: oitavas de final": 3, "Reducido: quartas de final": 4, "Reducido: semifinal": 5, "Reducido: final": 6}


def nivel_fase(e: Edicao) -> dict[str, int]:
    return {**NIVEL_FASE, **NIVEL_REDUCIDO} if e.temporada in TITULO_NO_REDUCIDO else NIVEL_FASE


WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}
# artilheiros corrigidos pela lista da Wikipédia em espanhol ("Anexo:Goleadores de la Primera División de Argentina"), onde a
# argtops erra ou não tem (AR-027 a AR-030): temporada -> [(jogador, clube, gols)]
_ES = ""
ARTILHEIROS_CORRIGE: dict[str, list[tuple[str, str, int]]] = {}
# ARG3-024 (23/12/2026): artilheiro onde a RSSSF (o "Topscorer(s)" da página da temporada) e a ficha da Wikipédia es
# ("goleador") se conferem (D-75). Ficam de fora: 2007/08 (RSSSF 29 gols, es 28), 2006/07 (a RSSSF só por torneio, a es não
# tem), 2004/05 (só a es: Carlos Luna, 24) e 1999/00-2003/04 (a página só tem o link para a lista de artilheiros, não baixada)
ARTILHEIROS_2_FONTES: dict[str, tuple[list[tuple[str, str, int]], str]] = {
    "2005/06": ([("Daniel Vega", "Platense", 22)], "RSSSF (arg3-06) e Wikipédia es"),
    "2008/09": ([("Luciano Lo Bianco", "Sarmiento", 20)], "RSSSF (arg3-09) e Wikipédia es"),
    "2009/10": ([("Luciano Lo Bianco", "Sarmiento", 19)], "RSSSF (arg3-2010) e Wikipédia es"),
}
# ARG3-023: tabela que repete outra da mesma edição: (temporada, página, linha). 2024: a "Final Standing" (Apertura +
# Clausura, linha 3110) repete as duas tabelas dos torneios; fica a do alto da seção (todos os jogos, a classificação)
TABELA_REPETIDA = {("2024", "arg2024", 3110)}
MATA = {"Oitavas de final", "Quartas de final", "Semifinal", "Final", "Desempate do título", "Desempate do 2º lugar", "Desempate do rebaixamento",
        "Desempate do 1º turno", "Desempate do grupo", "Disputa do 3º lugar", "Reducido", "Reducido: 1ª fase", "Reducido: 2ª fase",
        "Reducido: 3ª fase", "Reducido: oitavas de final", "Reducido: quartas de final", "Reducido: semifinal", "Reducido: final",
        "Desempate da promoção (contra a 2ª divisão)"}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases & {"Fase final", "Oitavas de final", "Quartas de final", "Semifinal", "Final"} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p"}.get(esp, "")


# AR-022: o leitor comum erra o ano em ~3.500 jogos de 25 edições (a 1ª data <= junho numa edição que cruza o ano vai para
# ano_fim; o ano escrito numa linha vale para os jogos seguintes; virada dez -> jan com jogos adiados). Regra validada pela
# revisão (revisao/QU/sim_ano.py): âncora = ano_inicio (ano_fim no Clausura/Final/Campeonato de temporada dividida); janela
# = [1º jogo da página - 30 dias, +365 dias] (fim explícito nas temporadas longas); cada jogo recebe o ano que põe dia/mês
# na janela; se couber em dois, o mais perto do jogo anterior na ordem da página.
ACERTA_ANO: set[str] = set()
FIM_TEMPORADA: dict[str, str] = {}
DATA_FIXA: dict[tuple[str, str], str] = {}


# QU-005 (29/12/2026, parte 4): critério único para jogo suspenso e completado em outro dia (arg-1, arg-2, arg-3): vale a
# data em que o jogo COMEÇOU, com a nota "suspenso em DD/MM/AAAA e completado em DD/MM/AAAA". Três formas na página da
# RSSSF: duas linhas (a da suspensão e a da continuação, que o leitor junta: Jogo.data_inicio, ler_rsssf.ler_com_inicio);
# uma linha na data do início com "continued (on) Mar 14" / "remaining 12 on Sep 21" na nota; uma linha na data do fim
# com "abd 2-0 53m Mar 6, rem 37m Mar 7" na nota. Só jogo com placar e sem decisão fora de campo; "not continued" e o
# resto que não foi jogado ("but ... not showed up", "withdrew") ficam como estão.
_MES_EN = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
_CONT = re.compile(r"(?:continued|completed|resumed|remaining\s+\d+\s*'?\s*m?(?:in|inutes)?)\s+(?:on\s+|in\s+)?"
                   r"([A-Z][a-z]{2})[a-z]*\.?\s+(\d{1,2})\b(?:,\s*(\d{4}))?", re.I)
_ABD_REM = re.compile(r"\babd\b[^\]]*?\b([A-Z][a-z]{2})[a-z]*\.?\s+(\d{1,2})\b[^\]]*?\brem\w*\s+\d+\s*'?m?\s+(?:on\s+)?"
                      r"([A-Z][a-z]{2})[a-z]*\.?\s+(\d{1,2})\b", re.I)


def _dia_antes(mo: int, di: int, ref):
    """A data de dia/mês dados que vem antes de ref (ou é ref), no máximo um ano antes."""
    from datetime import date
    try:
        return date(ref.year if (mo, di) <= (ref.month, ref.day) else ref.year - 1, mo, di)
    except ValueError:
        return None


def _dia_depois(mo: int, di: int, ref, ano: int | None = None):
    from datetime import date
    try:
        return date(ano, mo, di) if ano else date(ref.year if (mo, di) >= (ref.month, ref.day) else ref.year + 1, mo, di)
    except ValueError:
        return None


def data_suspenso(x, data: str | None, gm, esp: str) -> tuple[str | None, str]:
    """(data do jogo, nota) pelo critério único do QU-005; nota vazia quando o jogo não é suspenso e completado depois."""
    from datetime import date
    if not x or not data or gm is None or esp:
        return data, ""
    nota = x.nota or ""
    fim = date.fromisoformat(data)
    if getattr(x, "data_inicio", None):   # duas linhas: a da suspensão e a da continuação (a data do jogo)
        ini_pag = date.fromisoformat(x.data_inicio)
        if ini_pag > fim:   # a linha da continuação ficou com o ano errado (1925 Colegiales x Nueva Chicago: "continued
            # on Jun 29, 1926" gravado em 1925): vale o início da página e o fim é o 1º dia/mês depois dele
            fim2 = _dia_depois(fim.month, fim.day, ini_pag)
            if fim2 and fim2 > ini_pag:
                return ini_pag.isoformat(), f"suspenso em {ini_pag:%d/%m/%Y} e completado em {fim2:%d/%m/%Y}"
            return data, ""
        ini = _dia_antes(ini_pag.month, ini_pag.day, fim)
        if ini and ini < fim:
            return ini.isoformat(), f"suspenso em {ini:%d/%m/%Y} e completado em {fim:%d/%m/%Y}"
        return data, ""
    if not re.search(r"suspend|interrupt|abandon|\babd\b", nota, re.I) or re.search(r"not continued|not showed|not show up|"
                                                                                  r"didn.t show|withdrew|annul", nota, re.I):
        return data, ""
    if (m := _ABD_REM.search(nota)) and m.group(1).lower() in _MES_EN and m.group(3).lower() in _MES_EN:
        ini = _dia_antes(_MES_EN[m.group(1).lower()], int(m.group(2)), fim)
        fim_ = _dia_antes(_MES_EN[m.group(3).lower()], int(m.group(4)), fim)
        if ini and fim_ == fim and ini < fim:   # a linha está na data do fim
            return ini.isoformat(), f"suspenso em {ini:%d/%m/%Y} e completado em {fim:%d/%m/%Y}"
        return data, ""
    if (m := _CONT.search(nota)) and m.group(1).lower() in _MES_EN:
        cont = _dia_depois(_MES_EN[m.group(1).lower()], int(m.group(2)), fim, int(m.group(3)) if m.group(3) else None)
        if cont and cont > fim:   # a linha está na data do início
            return data, f"suspenso em {fim:%d/%m/%Y} e completado em {cont:%d/%m/%Y}"
        # a data do jogo é a do fim, que veio de outra fonte (a ESPN: "jogo adiado"); a da página (a da rodada) é o início
        if cont and cont == fim and x.data and x.data < data:
            ini = date.fromisoformat(x.data)
            if (fim - ini).days < 366:
                return x.data, f"suspenso em {ini:%d/%m/%Y} e completado em {fim:%d/%m/%Y}"
    return data, ""


def acerta_ano(e: Edicao, jogos: list[dict]) -> None:
    from datetime import date, timedelta
    for j in jogos:
        if j["j"] and (e.temporada, j["j"].texto) in DATA_FIXA:
            j["j"].data = DATA_FIXA[(e.temporada, j["j"].texto)]
    if e.temporada not in ACERTA_ANO:
        return
    pags: list[str] = []
    da_pagina = [j for j in jogos if j["j"] and j["j"].data and not j["j"].texto.startswith(("espn", "wiki", "ogol"))]
    for j in da_pagina:
        pg = j["j"].texto.split(":")[0]
        if pg not in pags:
            pags.append(pg)
    da_pagina.sort(key=lambda j: (pags.index(j["j"].texto.split(":")[0]), int(j["j"].texto.split(":")[1])))
    if not da_pagina:
        return
    anc = e.ano_fim if ("/" in e.temporada and re.search(r"Clausura|\bFinal$|Campeonato$", e.temporada)) else e.ano_inicio
    d0 = da_pagina[0]["j"].data
    ini = date(anc, int(d0[5:7]), int(d0[8:10])) - timedelta(days=30)
    fim = date.fromisoformat(FIM_TEMPORADA[e.temporada]) if e.temporada in FIM_TEMPORADA else ini + timedelta(days=365)
    prev = None
    for j in da_pagina:
        x = j["j"]
        if (e.temporada, x.texto) in DATA_FIXA:
            x.data = DATA_FIXA[(e.temporada, x.texto)]
            continue
        mo, di = int(x.data[5:7]), int(x.data[8:10])
        cands = []
        for y in range(ini.year, fim.year + 1):
            try:
                w = date(y, mo, di)
            except ValueError:
                continue
            if ini <= w <= fim:
                cands.append(w)
        if not cands:
            continue
        # RC5-150 (24/12/2026): o dia da semana escrito na data da página ("[Jun 10, Sun]", Jogo.dia_semana do leitor
        # comum) decide o ano entre os candidatos
        dw = getattr(x, "dia_semana", None)
        if dw is not None and any(w.weekday() == dw for w in cands):
            cands = [w for w in cands if w.weekday() == dw]
        z = cands[0] if len(cands) == 1 or prev is None else min(cands, key=lambda w: (abs((w - prev).days), w.weekday() < 5))
        prev = z
        x.data = z.isoformat() + x.data[10:]


def montar(e: Edicao, cps: dict[str, list[str]]) -> dict:
    p = preparar(e)
    acerta_ano(e, p["jogos"])
    log: list[str] = list(p["log"])
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": "", "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    difs = conferir_tabelas(p)
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos}
    # campanha de cada clube (resultado oficial; W.O. vale vitória) e fase mais longe
    # clubes da edição: sem os da 2ª divisão que só aparecem na promoção contra ela (e o Madryn, do Federal A, no 3º acesso
    # de 2020-21)
    clubes = sorted({x for j in jogos if not j["fase"].startswith((PROMOCAO, "Desempate do 3º acesso (contra"))
                     for x in (j["m"], j["v"]) if x})
    if e.soma_de:   # tabela anual sem jogos próprios: os clubes são os da tabela
        clubes = sorted({r["clube"] for tb in p["tabelas"] for r in tb["linhas"] if r["clube"]})
    if e.temporada in TABELA_E_JOGOS:   # ARG3-001: os clubes da tabela da temporada (os jogos são só os do Reducido)
        tb = _tabela_base(p)
        clubes = sorted(set(clubes) | {r["clube"] for r in tb["linhas"] if r["clube"]})
    calc = soma(jogos, set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    nf = nivel_fase(e)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], nf.get(j["fase"], 0))
    # campeão pela lista da RSSSF (arg3champ.html); por decisão do Guilherme, o de outra fonte (D-155)
    camp_txt = e.campeao_rsssf or ((cps.get(str(e.ano_inicio)) or [""])[0])
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    if e.campeao_decisao:
        campeao = clube(e.campeao_decisao, e.ano_inicio)
        log.append(f"campeão {campeao} por decisão do Guilherme (D-155); a lista da RSSSF dá {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_punicoes", [])   # parecer de 23/12/2026, item 2 (ajustes_sul)
    podio_oficial(e, final, campeao, log)
    # segunda fonte (Wikipédia em espanhol): campeão e vice
    wc, wv = WIKI.get(e.temporada), VICES_WIKI.get(e.temporada)
    if wc and clube(wc, e.ano_inicio) != campeao:
        log.append(f"campeão na Wikipédia em espanhol: {wc}; fica o da lista da RSSSF ({camp_txt})")
    if e.temporada in SEM_CAMPEAO_WIKI and campeao:
        log.append("a Wikipédia em espanhol não dá campeão nesta temporada")
    if wv and not wv.isdigit() and len(final) > 1 and clube(wv, e.ano_inicio) != final[1]["clube"]:
        log.append(f"vice na Wikipédia em espanhol: {wv}; a classificação do pacote põe {final[1]['clube']} em 2º")
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


# edições em que a classificação é a tabela publicada, mesmo sem fechar com os jogos: 1912 Asociación sem os clubes que foram para a FAF; nas outras, W.O. e jogos anulados que a página conta de outro jeito
# 1989/90 e 1997/98 Apertura: jogos com derrota para os dois clubes e punições de pontos (AR-004, AR-014)
# AR-020: edições em que a fase de grupos vale pela tabela publicada (pontos dados por W.O. que não estão na lista de jogos)
# ARG3-011 (23/12/2026): 2005/06, San Telmo x Talleres "awarded 0-1 against both": a derrota dos dois não cabe na lista de
# jogos (o jogo fica sem placar); os números da fase regular vêm da tabela final publicada (34 jogos), mais os do Reducido
FASE_PELA_TABELA: dict[str, str] = {"2005/06": ""}
FORA_DA_TABELA: set[str] = set()
TABELA_OFICIAL: set[str] = set()
_NOME_LISTA: dict[str, str] = {}
VICES: dict[str, str] = {}
VICES_WIKI: dict[str, str] = {}
PROMOCAO = "Desempate da promoção (contra a 2ª divisão)"
SEM_CAMPEAO_WIKI: dict[str, str] = {}
TERCEIROS: dict[str, str] = {}
# ARG3-003 (23/12/2026): vice = o finalista que perdeu o título (D-02 A, D-54), pela Wikipédia es ("subcampeón"): no Reducido
# de 1999/00 (Estudiantes x Sarmiento), de 2000/01 (Defensores de Belgrano x Temperley) e de 2022 (Defensores Unidos x Villa
# San Carlos) e na Final de 2024 (Colegiales x Los Andes); 2004/05: o Platense, vencedor do Reducido (ARG3-001)
VICES_FINAL = {"1999/00": "Sarmiento", "2000/01": "Temperley", "2022": "Villa San Carlos", "2024": "Los Andes",
               "2004/05": "Platense"}
# D-154 (ARG3-007): o Torneo Transición 2020 não teve vice ("subcampeón: No hubo")
SEM_VICE = {"2020"}
# ARG3-001: edições sem os jogos da fase regular: a classificação é a tabela da temporada (a maior da página) mais os jogos
# que há (D-02: o Reducido soma; a promoção contra a 2ª divisão, não)
TABELA_E_JOGOS = {"2004/05"}
# ARG3-005: campeão das edições sem jogos com nome de época de um clube que tem jogos (Villa Acassuso = Sportivo Acassuso)
NOME_DE_EPOCA = {"1923 Amateurs"}


def _tabela_base(p: dict) -> dict:
    return max(p["tabelas"], key=lambda tb: (len(tb["linhas"]), sum(r["j"] or 0 for r in tb["linhas"])))


# ARG3-002 (23/12/2026): rebaixados por temporada pela ficha ("descendidos") das páginas de temporada da Wikipédia em
# espanhol ("Campeonato de Primera B <temporada> (Argentina)"), conferidos com o clube fora da arg-3 e da arg-2 do ano seguinte
# (revisão ARG3, 16/12/2026). Os da nota "Relegated" das tabelas continuam valendo (1986/87, 1988/89, 1989/90...). Antes a
# função vinha da arg-2 e não fazia nada ("return": a arg-2 não tem lista), e 29 rebaixados ficavam sem marca
REBAIXADOS_ES: dict[str, list[str]] = {
    "1987/88": ["Berazategui"], "1990/91": ["Berazategui"], "1995/96": ["Defensores de Cambaceres"],
    "1998/99": ["Sportivo Dock Sud", "Deportivo Laferrere"], "1999/00": ["Leandro N. Alem", "General Lamadrid"],
    "2000/01": ["Berazategui", "Colegiales"], "2001/02": ["Deportivo Merlo", "Ituzaingó"],
    "2002/03": ["Argentino de Rosario", "San Miguel (Argentina)"], "2003/04": ["Colegiales", "Argentino de Quilmes"],
    "2004/05": ["Argentino de Rosario"], "2005/06": ["Deportivo Laferrere"], "2006/07": ["El Porvenir"],
    "2007/08": ["Defensores de Cambaceres"], "2008/09": ["Talleres de Remedios de Escalada"],
    "2009/10": ["Central Córdoba de Rosario"], "2010/11": ["Deportivo Español"], "2011/12": ["Deportivo Italiano"],
    "2016": ["Deportivo Armenio"], "2016/17": ["Excursionistas"], "2017/18": ["Villa San Carlos"],
    "2018/19": ["Deportivo Español"], "2023": ["Ituzaingó"], "2024": ["Cañuelas"],
}


def rebaixados_por_temporada(eds: list[dict]) -> None:
    """Marca os rebaixados da lista REBAIXADOS_ES (ARG3-002) na edição da temporada; avisa se o clube não está nela."""
    por_temp = {d["e"].temporada: d for d in eds}
    for temp, nomes in REBAIXADOS_ES.items():
        d = por_temp[temp]
        for c in nomes:
            if c in {r["clube"] for r in d["final"]}:
                REBAIXADOS[temp].add(c)
            else:
                print(f"rebaixado fora da classificação: {temp} {c}")


def podio_oficial(e: Edicao, final: list[dict], campeao: str | None, log: list[str]) -> None:
    """Vice e 3º da lista oficial (Wikipédia em espanhol, a mesma do campeão) logo abaixo do campeão (AR-002 a AR-013,
    AR-015): a tabela lida às vezes não fecha (jogo a mais ou a menos, punição, desempate fora da tabela).
    1891 fica como está: a lista dá o título dividido (Saint Andrew's e Old Caledonians) e o clube seguinte como "vice";
    pela D-07 (b) só o Saint Andrew's é campeão, e o Old Caledonians, que perdeu o desempate, é o vice."""
    if e.temporada == "1891":
        return
    for pos, lista in ((2, VICES), (3, TERCEIROS)):
        txt = lista.get(e.temporada)
        if not txt or not campeao or len(final) < pos:
            continue
        c = _NOME_LISTA.get(txt) or clube(txt, e.ano_inicio)
        r = next((r for r in final if r["clube"] == c), None)
        if r is None:
            log.append(f"{'vice' if pos == 2 else '3º'} da lista oficial ({txt}) não está na classificação")
            continue
        if final.index(r) != pos - 1 and final.index(r) >= pos - 1:
            log.append(f"{'vice' if pos == 2 else '3º'} pela lista oficial: {c} (a tabela o punha em {final.index(r) + 1}º)")
            final.remove(r)
            final.insert(pos - 1, r)
    for k, r in enumerate(final, 1):
        r["pos"] = k


def artilheiros_rsssf() -> dict[str, list[tuple[str, str, int]]]:
    """argtops.html: temporada do pacote -> [(jogador, clube como na página, gols)]. O código ao lado do ano diz o torneio
    (AAF Asociación, FAF Federación, AAm Amateurs, LAF Liga, Met/Nac, Ape/Cla, Ini/Fin). 1936 fica de fora: a lista soma
    a Copa de Honor e a Copa Campeonato."""
    from ler_rsssf import linhas
    cod = {"AAF": "Asociación", "FAF": "Federación", "AAm": "Amateurs", "LAF": "Liga", "Met": "Metropolitano", "Nac": "Nacional",
           "Ape": "Apertura", "Cla": "Clausura", "Ini": "Inicial", "Fin": "Final"}
    saida: dict[str, list] = defaultdict(list)
    ano = sig = None
    for l in linhas("argtops"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)?\s+(?:(AAF|FAF|AAm|LAF|Met|Nac|Ape|Cla|Ini|Fin)\s+)?(\S.*?,.*?)\s{2,}(\S.*?)\s+(\d{1,2})\s*$", l)
        if not m:
            if re.match(r"^\d{4}", l):
                ano, sig = None, None
            continue
        if m.group(1):
            ano, sig = m.group(1), None
        if m.group(2):
            sig = m.group(2)
        if not ano or ano.startswith("1936"):
            continue
        sobrenome, _, nome = m.group(3).partition(",")
        temp = ano if not sig else f"{ano} {cod[sig]}"
        saida[temp].append((f"{nome.strip()} {sobrenome.strip()}".strip(), m.group(4).strip(), int(m.group(5))))
    return saida


# observação de um clube na classificação final (decisões do Guilherme). ARG3-016 (23/12/2026): a nota da D-26 de 1970
# (Deportivo Morón, Ferro Carril Oeste, Almirante Brown) é da 2ª divisão (arg-2) e tinha vindo com o código: saiu
OBS_CLASSIF: dict[tuple[str, str], str] = {}
# observação da edição. ARG3-025: placares que as tabelas da RSSSF e da Wikipédia es (iguais entre si) desmentem, sem 3ª
# fonte dos jogos antes de 2010: fica o da RSSSF, com os candidatos que fecham as duas linhas (revisao/ARG3/acha_jogo_saida.txt)
_PLACAR = "a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em "
OBS_EDICAO = {
    "1986/87": _PLACAR + "Nueva Chicago x All Boys (fecham All Boys 0-1 Nueva Chicago em 16/08/1986 ou Nueva Chicago 3-2 All "
                         "Boys em 13/12/1986); fica o placar da RSSSF (sem 3ª fonte)",
    "1993/94": _PLACAR + "Colegiales x Argentino de Rosario (fecham 2-1 em 21/08/1993 ou 0-1 em 18/12/1993); fica o placar da "
                         "RSSSF (sem 3ª fonte)",
    "1999/00": _PLACAR + "Sarmiento x Berazategui (fecham 2-2 em 30/10/1999 ou Berazategui 3-6 Sarmiento em 08/04/2000); fica "
                         "o placar da RSSSF (sem 3ª fonte)",
    "2001/02": _PLACAR + "San Telmo x Argentino de Quilmes (3-2 em 28/07/2001), Defensores de Cambaceres x Flandria (0-2 em "
                         "12/08/2001 ou Flandria 3-1 em 23/02/2002) e San Miguel x Ituzaingó (3-1 em 31/07/2001 ou Ituzaingó "
                         "1-2 em 05/03/2002); fica o placar da RSSSF (sem 3ª fonte)",
    "2003/04": _PLACAR + "Deportivo Español x Talleres (0-2 em 07/12/2003) e Deportivo Laferrere x Tigre (2-0 em 02/12/2003 "
                         "ou Tigre 3-0 em 29/02/2004); fica o placar da RSSSF (sem 3ª fonte)",
}


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv = e.pontos_vitoria
    # D-02 (ARG2-007, 04/12/2026): a tabela publicada só quando tem todos os jogos da edição; a de uma fase ou de um torneio
    # só (grupo final de 1969, Clausura de 2004/05 a 2006/07) não é a classificação
    pub = ordem_final.tabela_da_edicao(p, clubes, calc)
    if e.temporada in TABELA_OFICIAL:   # jogos incompletos ou que não fecham: vale a tabela publicada (AR-006, AR-010, AR-020)
        cands = p["tabelas"]   # (com só parte dos jogos, a tabela completa parece "acumulada" para a conferência)
        pub = max(cands, key=lambda tb: (len(tb["linhas"]), sum(r["j"] or 0 for r in tb["linhas"])), default=pub)
    linhas = []
    if e.temporada in TABELA_E_JOGOS:   # ARG3-001: tabela da temporada (ordem e números dela) mais os jogos do Reducido
        base = _tabela_base(p)
        outros = soma(p["jogos"], set(clubes))
        pub = None
        for r in base["linhas"]:
            x = outros.get(r["clube"], [0] * 6)
            linhas.append({"clube": r["clube"], "j": r["j"] + x[0], "v": r["v"] + x[1], "e": r["e"] + x[2], "d": r["d"] + x[3],
                           "gp": r["gp"] + x[4], "gc": r["gc"] + x[5], "pts": r["pts"] + x[1] * pv + x[2],
                           "ajuste": r["pts"] - (r["v"] * pv + r["e"]), "obs": r.get("obs", ""),
                           "fonte": f"RSSSF ({base['fonte']}, tabela da temporada regular) mais os jogos do Reducido"})
    elif pub:
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pv + r["e"]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc if e.temporada != "1988/89" else 0,
                           "obs": r.get("obs", ""), "fonte": f"RSSSF ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
        for c in sorted(set(clubes) - {r["clube"] for r in linhas} if e.temporada in FORA_DA_TABELA else ()):
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": x[1] * pv + x[2],
                           "ajuste": 0, "obs": "", "fonte": "calculada (fora da tabela publicada: jogos anulados)"})
    else:
        fase_tb = FASE_PELA_TABELA.get(e.temporada)
        if fase_tb is not None:   # AR-020: números da fase pelas tabelas publicadas (com os W.O.) mais os jogos das outras fases
            da_tabela: dict[str, dict] = {}
            for tb in p["tabelas"]:
                if tb["t"].fase == fase_tb:
                    for r in tb["linhas"]:
                        if r["clube"] and (r["clube"] not in da_tabela or (r["j"] or 0) > (da_tabela[r["clube"]]["j"] or 0)):
                            da_tabela[r["clube"]] = r
            outros = soma([j for j in p["jogos"] if j["fase"] != fase_tb], set(clubes))
        notas = ordem_final.notas_rebaixamento(p)
        aj_pub = ajustes_sul.da_edicao(e, p, clube, set(clubes), PASTA_DADOS, linhas_rsssf, fim_padrao)
        for c in clubes:
            x = calc.get(c, [0] * 6)
            pts, fonte = x[1] * pv + x[2], "calculada (todos os jogos; fase alcançada, ordem da fase final, pontos)"
            if fase_tb is not None and c in da_tabela:
                r, o = da_tabela[c], outros.get(c, [0] * 6)
                x = [r["j"] + o[0], r["v"] + o[1], r["e"] + o[2], r["d"] + o[3], r["gp"] + o[4], r["gc"] + o[5]]
                pts = r["pts"] + o[1] * pv + o[2]
                fonte = "calculada: tabelas publicadas da 1ª fase (com os W.O.) mais os jogos das outras fases"
            # parecer de 23/12/2026, item 2: com a tabela da 1ª fase, o ajuste é o dela (pontos - pv*V - E); sem ela, a punição
            # das tabelas publicadas (ajustes_sul)
            aj_c, aj_m = (pts - (x[1] * pv + x[2]), "") if fase_tb is not None and c in da_tabela else aj_pub.get(c, (0, ""))
            if not (fase_tb is not None and c in da_tabela):
                pts += aj_c
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pts,
                           "ajuste": aj_c, "aj_motivo": aj_m, "obs": OBS_CLASSIF.get((e.temporada, c), notas.get(c, "")),
                           "fonte": fonte})
        # ordem: fase alcançada; na fase final de liga (grupo final de 1969 e 1970), a ordem dela; depois os pontos da
        # temporada regular (sem reducido, desempates e promoção)
        reg = soma([j for j in p["jogos"] if j["fase"] in ("", "Apertura", "Clausura")], set(clubes))
        pts_reg = {c: x[1] * pv + x[2] for c, x in reg.items()}
        fases = ordem_final.ordem_fases(p, p["jogos"], nivel_fase(e), lambda f: f in MATA, pv)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, pts_reg.get(r["clube"], 0) + (r["ajuste"] or 0), r["gp"] - r["gc"], r["gp"]))   # + a punicao (parecer de 23/12/2026, item 2)
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    return linhas


# AR-021: rebaixados por temporada pela Wikipédia em espanhol (rebaixados_es.py), na última edição da temporada em que o clube
# jogou; a nota "Relegated" da tabela continua valendo nas outras
REBAIXADOS: dict[str, set[str]] = defaultdict(set)
REBAIXADOS_FORA: dict[str, set[str]] = {}   # rebaixados_sul: nas fontes, mas jogam a edição seguinte
_NOME_ES: dict[str, str] = {}   # grafias da es que as REGRAS não pegam (até aqui, nenhuma)


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao and temporada not in SEM_VICE:   # sem campeão, sem vice (ARG2-010, 1948; D-31); 2020 sem vice
        return "vice"
    if r["clube"] in REBAIXADOS_FORA.get(temporada, set()):   # parecer de 23/12/2026, item 1: joga a edição seguinte (rebaixados_sul)
        return ""
    if r["clube"] in REBAIXADOS.get(temporada, ()):
        return "rebaixado"
    # "Relegation Playoff" não é queda (PAR2-003, 11/12/2026): só "Relegated" (o playoff perdido vem numa nota "relegated")
    if re.search(r"\brelegated\b|descend|rebaix", r.get("obs", ""), re.I):
        return "rebaixado"
    return ""


def _csv(arquivo: str, cab: list[str], linhas: list[list]) -> None:
    PACOTE.mkdir(parents=True, exist_ok=True)
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        for l in linhas:
            w.writerow(["" if x is None else x for x in l])


def gravar(eds: list[dict]) -> None:
    (PACOTE).mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Terceira Divisão Argentina", "nome_curto": "Argentino 3ª div.", "tipo": "liga", "nivel": 3,
        "pais": "ARG", "pais_nome": "Argentina", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Argentino 3ª divisão",
        "menu_painel": "Argentina · 3ª divisão", "do_painel": "da 3ª divisão argentina", "o_painel": "a 3ª divisão argentina",
        "observacao": "3º nível argentino de 1900 a 2026, com o nome de cada época: Tercera División (1900-1910), Segunda "
                      "División (1911-1926), División Intermedia (1927-1932), Tercera División (1933-1949), Primera División "
                      "Amateur (1950-1961), Segunda División (1962-1973), Primera División C (1974-1985) e Primera B "
                      "Metropolitana (1986/87 em diante, os clubes diretamente filiados à AFA). Uma edição por título (lista de "
                      "campeões da RSSSF): ligas rivais em 1912-1914 e 1919-1926; dois grupos em 2014, sem campeão; 2019/20 "
                      "cancelado, sem campeão, e o Torneo Transición 2020 à parte. Jogos de 1986/87 em "
                      "diante; antes, só o campeão. O 3º nível do interior (Torneo del Interior, Argentino A, Federal A) fica de "
                      "fora."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    so_vice: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        # ordem dos jogos no pacote (e dos ids): a de sempre (nível da fase, linha da página)
        ordem_f = sorted(fases, key=lambda f: (NIVEL_FASE.get(f, 0) if f not in ("Apertura", "Clausura") else (0 if f == "Apertura" else 0.5),
                                               min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]), default=0)))
        for k, f in enumerate(ordem_cronologica(p["jogos"], ordem_f), 1):   # ARG3-021: fases.csv pela 1ª data de cada fase
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            mata = f in MATA
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = outras_fontes.ogol(e, p["jogos"])
        es = outras_fontes.espn(e, p["jogos"])
        d["ogol"], d["espn"] = og, es
        idx = {id(j): k for k, j in enumerate(p["jogos"])}
        for k, g in og["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"ogol:{g[nm]}"].append(e.ano_inicio)
            x = j["j"]
            if (g["gols_mandante"], g["gols_visitante"]) != (x.gm, x.gv) and x.gm is not None and g["gols_mandante"] is not None:
                d["log"].append(f"placar diferente no ogol — {j['m']} x {j['v']} ({x.data}): RSSSF {x.gm}-{x.gv}, ogol "
                                f"{g['gols_mandante']}-{g['gols_visitante']}; fica o da RSSSF")
            dd = outras_fontes._dia(g["data"])
            dr = outras_fontes._dia(x.data)
            if dr and dd and abs(dr - dd) > 3:
                d["log"].append(f"data diferente no ogol — {j['m']} x {j['v']}: RSSSF {x.data}, ogol {g['data']}; fica a da RSSSF")
        for k, g in es["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"espn:{g[nm]}"].append(e.ano_inicio)
        for j in sorted(p["jogos"], key=lambda j: (ordem_f.index(j["fase"]), j["j"].linha if j["j"] else 10 ** 6)):
            n += 1
            pid = f"{eid}-{n:04d}"
            x = j["j"]
            ex = j.get("extra")
            usados |= {j["m"], j["v"]}
            if x:
                # 2012/13 e 2026 pela Wikipédia es: o nome é o da Wikipédia (como na arg-2, ARG2-013; 25/12/2026)
                pf = "wiki-es" if x.texto.startswith("wiki-") else "rsssf"
                nomes_fonte[j["m"]][f"{pf}:{x.mandante}"].append(e.ano_inicio)
                nomes_fonte[j["v"]][f"{pf}:{x.visitante}"].append(e.ano_inicio)
            gm, gv = j["gm"], j["gv"]
            esp = especial(j["esp"])
            obs = []
            if j["esp"] in ("wo_m", "wo_v"):
                venc = j["m"] if j["esp"] == "wo_m" else j["v"]
                if gm is not None:   # jogo disputado, pontos dados pelo tribunal: o placar de campo vai para a observação
                    obs.append(f"pontos para o {venc} (decisão fora de campo); placar em campo {gm}-{gv}")
                    esp = "awd"
                else:
                    obs.append(f"W.O.: vitória do {venc} (a tabela conta a vitória sem gols)")
                gm = gv = None
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of):
                obs.append(f"placar em campo {x.gm}-{x.gv}" if x.gm is not None else "decidido fora de campo")
            if x and getattr(x, "ambos_perdem", False):   # "both awarded 0-3" (PER2-012, PER3-003, 24/12/2026)
                obs.append("derrota dada aos dois clubes, sem vencedor")
            if j["esp"] == "abd":
                obs.append(f"abandonado ou suspenso{f' com {x.gm}-{x.gv}' if x and x.gm is not None else ''}; não vale na tabela")
                gm = gv = None
            if j["esp"] == "anulado":
                obs.append(f"jogo anulado{f' ({x.gm}-{x.gv})' if x and x.gm is not None else ''}")
                gm = gv = None
            nota_pg, est_pg, cid_pg = local_da_nota(x.nota, x.texto.split(":")[0]) if x and x.nota else ("", None, None)
            if nota_pg:
                obs.append(nota_pg)
            if j.get("obs_corrige"):   # explicacoes.CORRIGE (ARG3-011, 012, 025)
                obs.append(j["obs_corrige"])
            if j["grupo"] == "Interzonal":
                obs.append("jogo interzonal")
            texto_autores = x.gols_texto if x else ""
            publico = autores.publico(texto_autores) if texto_autores else None
            sep = None
            if x and gm is not None and esp == "" and autores.eh_autores(texto_autores):
                sep = autores.separar(texto_autores, gm, gv)
            if gm is not None:
                gols_ed += gm + gv
            if sep:
                for lado, gs in ((j["m"], sep[0]), (j["v"], sep[1])):
                    for g in gs:
                        L["gols"].append([pid, lado, g["jogador"], g["minuto"], g["acrescimo"], g["tipo"], "RSSSF"])
                        autor_ed += 1
            if ex:
                for lado, jog, mi, tp in ex.get("gols", []):
                    L["gols"].append([pid, lado, jog, mi, None, tp, "RSSSF"])
                    autor_ed += 1
                if ex.get("obs"):
                    obs.append(ex["obs"])
            local = x.local if x else None
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = (ex or {}).get("estadio") or (f"Estádio do {loc_clube}" if loc_clube else local) or est_pg
            cidade = (ex or {}).get("cidade") or cid_pg
            rodada, data, hora = (x.rodada if x else None), (x.data if x else ex.get("data")), None
            fonte_id = (x.texto if x.texto.startswith("wiki-") else f"rsssf:{x.texto}") if x else ex["fonte_id"]
            k = idx[id(j)]
            go = og["ligado"].get(k)
            if go:
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = data or (go["data"] if go["data"][:4] != "0000" else None)
            ge = es["ligado"].get(k)
            if ge:
                fonte_id += f" espn:{ge['id']}"
                loc = outras_fontes._local(ge)
                hora = loc.strftime("%H:%M") if loc.strftime("%H:%M") != "21:00" or ge["data_hora"][11:16] != "00:00" else None
                if k in es.get("adiado", ()) and data != loc.date().isoformat():   # QU-003: jogo adiado, vale a data da ESPN
                    if (data or "")[5:] != loc.date().isoformat()[5:]:   # só o ano diferente não é adiamento (ARG2-004)
                        obs.append(f"jogo adiado: data da ESPN (a página da RSSSF o põe na rodada original{f', {data}' if data else ''})")
                    data = loc.date().isoformat()
                data = data or loc.date().isoformat()
                estadio = ge.get("estadio") or estadio
                cidade = ge.get("cidade") or cidade
                publico = publico or (ge.get("publico") or None)
                gl, ct = outras_fontes.lances_espn(ge)
                if gm is not None and esp == "" and sum(1 for g in gl if g["lado"] == "home") == gm and                         sum(1 for g in gl if g["lado"] == "away") == gv and all(g["jogador"] for g in gl):
                    if sep:   # a ESPN traz o minuto: troca os gols da RSSSF pelos dela
                        L["gols"] = [r for r in L["gols"] if r[0] != pid]
                        autor_ed -= gm + gv
                    for g in gl:
                        L["gols"].append([pid, j["m"] if g["lado"] == "home" else j["v"], g["jogador"], g["minuto"], g["acrescimo"],
                                          g["tipo"], "ESPN"])
                        autor_ed += 1
                    sep = sep or True
                for c in ct:
                    if c["jogador"]:
                        L["cartoes"].append([pid, j["m"] if c["lado"] == "home" else j["v"], c["jogador"], c["minuto"], c["acrescimo"],
                                             c["cor"], "ESPN"])
            # D-228 (25/12/2026): a página dá só o intervalo; a data que o leitor deu (o 1º dia, para casar com a ESPN e o
            # ogol, como antes) sai: fica a da ESPN ou a do ogol, se o jogo casou; senão, sem data e com o intervalo
            if x and getattr(x, "data_intervalo", False) and getattr(x, "data_entre", None) and data == x.data:
                data = loc.date().isoformat() if ge else (go["data"] if go and go["data"][:4] != "0000" else None)
                if not data:
                    obs.append(nota_intervalo(x.data_entre))
            # QU-005 (29/12/2026, parte 4): jogo suspenso e completado em outro dia: a data em que começou, com a nota
            data, nota_susp = data_suspenso(x, data, gm, esp)
            if nota_susp:
                if x and data == x.data:   # não foi adiado: começou na data da página e terminou na da ESPN
                    obs = [o for o in obs if not o.startswith("jogo adiado: data da ESPN")]
                obs.append(nota_susp)
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, hora, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else None, x.pen_v if x else None, esp, estadio, cidade, publico,
                                  "Wikipédia (es)" if x and x.texto.startswith("wiki-") else "RSSSF", fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else texto_autores,
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             "; ".join(x for x in (((r.get("aj_motivo") or   # ajustes_sul (parecer de 23/12/2026)
                                                                   "punição/bônus de pontos (tabela publicada)") if r["ajuste"] else ""),
                                                                   OBS_CLASSIF.get((e.temporada, r["clube"]), "")) if x)])
        # tabelas publicadas (as que entraram na conferência)
        vistas = set()
        n_tab = 0
        so_tabelas = e.temporada in TABELA_E_JOGOS   # ARG3-001: as tabelas da página são os únicos números da fase regular
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            if ch in vistas or (tb.get("acumulada") and not so_tabelas) or tb.get("parcial") or tb.get("desempate") or \
                    (e.temporada, tb["fonte"], tb["t"].linha) in TABELA_REPETIDA:
                continue
            vistas.add(ch)
            n_tab += not tb.get("acumulada")
            if so_tabelas:
                nome_tb = {"Apertura": "Apertura", "Clausura": "Clausura"}.get(tb["t"].fase, "temporada regular (Apertura + Clausura)")
            elif "hist" in tb["fonte"]:
                nome_tb = "classificação final"
            elif tb["t"].fase == "" and tb.get("variante") == "todos os jogos" and len(fases) > 1:
                nome_tb = "classificação final (todos os jogos)"   # ARG3-023: a de 2024 conta também a Final e o Reducido
            else:
                nome_tb = nome_fase(tb["t"].fase, fases)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    so_tabela[r["clube"]][f"{'wiki-es' if tb['fonte'].startswith('wiki-') else 'rsssf'}:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_tb,
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"],
                                                f"{'Wikipédia es' if tb['fonte'].startswith('wiki-') else 'RSSSF'} ({tb['fonte']}, linha {tb['t'].linha})"])
        # artilheiros: lista da RSSSF; sem ela, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if tops:
            for jog, ctxt, ng in tops:
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng, TOPS_FONTE.get(e.temporada, "RSSSF")])
        # D-75 (16/12/2026; revisão de 23/12, item 8): artilheiro só onde duas fontes se conferem; a contagem dos gols com
        # autor de uma fonte só não entra mais (desligada aqui)
        elif False and gols_ed and autor_ed >= 0.95 * gols_ed:
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            if cont:
                topo = max(cont.values())
                for (jog, c), ng in sorted(cont.items()):
                    if ng == topo:
                        L["artilheiros"].append([e.temporada, jog, c, ng, "contagem dos gols com autor"])
        # edição
        final = d["final"]
        # sem campeão, sem vice (ARG2-010, D-31); 2020 sem vice (D-154)
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] and e.temporada not in SEM_VICE else ""
        obs_vice = ""
        if e.sem_jogos and e.temporada in VICES_ES:   # ARG3-017: vice das edições sem jogos pela lista da Wikipédia es
            nome_es, exib = VICES_ES[e.temporada]
            v = exib or clube(nome_es, e.ano_inicio)
            if v and v in CLUBES:
                vice = v
                so_vice[v][f"wiki-es:{nome_es}"].append(e.ano_inicio)   # entra no clubes.csv como os campeões sem jogos
                obs_vice = f"vice {v} pela lista da Wikipédia es (\"{nome_es}\"; fonte única)"
            else:
                obs_vice = f"a lista da Wikipédia es dá o vice \"{nome_es}\" (clube fora do cadastro: fica sem vice)"
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             ("tabela anual (soma das fases de grupos do Apertura e do Clausura)" if e.soma_de else
                              ("pontos corridos (Apertura e Clausura, só as tabelas) + " if e.temporada in TABELA_E_JOGOS else "") +
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "Wikipédia (es)" if e.wiki is not None else "RSSSF",
                             "; ".join(x for x in (e.obs, OBS_EDICAO.get(e.temporada, ""), obs_vice) if x)])
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes: os campeões das edições sem jogos (só a lista de campeões) também entram
    for d in eds:
        if d["campeao"] and d["campeao"] not in usados and d["campeao"] not in so_tabela:
            nf_camp = f"wiki-es:{d['e'].campeao_decisao}" if d["e"].campeao_decisao else f"rsssf:{d['camp_txt']}"
            so_tabela[d["campeao"]][nf_camp].append(d["e"].ano_inicio)
        elif d["e"].temporada in NOME_DE_EPOCA and d["campeao"] in usados:   # ARG3-005: o nome de época entre os nomes do clube
            nomes_fonte[d["campeao"]][f"rsssf:{d['camp_txt']}"].append(d["e"].ano_inicio)
    for c, nfs in so_vice.items():   # ARG3-017: os vices das edições sem jogos
        for nf, anos in nfs.items():
            so_tabela[c][nf] += anos
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    for c in sorted(usados):
        cid, prov = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov, cid, "ARG", "|".join(partes)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], L["clubes"])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao", "vice",
                         "fontes", "observacao"], L["edicoes"])
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], L["fases"])
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico",
                          "fonte", "fonte_id", "gols_texto", "observacao"], L["partidas"])
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], L["gols"])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], L["cartoes"])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra",
                                     "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], L["classificacao_final"])
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates", "derrotas",
                                    "gols_pro", "gols_contra", "pontos", "fonte"], L["tabelas_publicadas"])
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], L["artilheiros"])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols", "gols_com_autor",
                             "observacao"], L["conferencia"])
    CONF[:] = L["conferencia"]


# ARG3-022 (23/12/2026): nas páginas anuais de 2014 em diante (arg2015 = 2014, arg2015a = 2015, arg2016...) a coluna depois do
# visitante é o local do jogo, que o leitor guarda na nota: 2014 só o estádio ("Fragata Presidente Sarmiento"); 2015 "[estádio,
# cidade]"; 2016 em diante "estádio, cidade, letra da província" ("Ciudad de Vicente López, Florida, B"), às vezes depois de
# uma nota ("abandoned at 78m, score stood on Feb 16, ..."). O estádio e a cidade vão para as colunas deles; a nota fica
_KW_NOTA = re.compile(r"(?i)\babd\b|abandon|award|suspend|remain|\bpso\b|closed doors|postpon|played|replay|annul|stood|"
                      r"originally|\baet\b|progressed|deducted|points|walk ?over|forfeit|interrupt|continued")
_PAG_LOCAL = re.compile(r"^arg20(1[5-9]|2\d)a?$")


def local_da_nota(nota: str, pagina: str) -> tuple[str, str | None, str | None]:
    """(nota sem o local, estádio, cidade) da nota de um jogo das páginas anuais de 2014 em diante."""
    if not _PAG_LOCAL.match(pagina):
        return nota, None, None
    segs = nota.split("; ")   # o que o leitor e a coleta acrescentaram vem depois de "; "
    s = segs[0].strip()
    if s.startswith("[") and s.endswith("]"):
        s = s[1:-1].strip()
    partes = [x.strip() for x in s.split(",")]
    estadio = cidade = None
    notas = partes
    if pagina == "arg2015":   # 2014: o estádio no fim
        if partes[-1] and not _KW_NOTA.search(partes[-1]):
            estadio, notas = partes[-1], partes[:-1]
    elif pagina == "arg2015a":   # 2015: estádio e cidade
        if len(partes) == 2 and not _KW_NOTA.search(s):
            estadio, cidade, notas = partes[0], partes[1], []
    elif len(partes) >= 3 and re.fullmatch(r"[A-Z]", partes[-1]) and not _KW_NOTA.search(partes[-3] + " " + partes[-2]):
        estadio, cidade, notas = partes[-3], partes[-2], partes[:-3]
    if estadio is None:
        return nota, None, None
    return "; ".join(t for t in (", ".join(notas), *segs[1:]) if t), estadio, cidade


def ordem_cronologica(jogos: list[dict], ordem_f: list[str]) -> list[str]:
    """ARG3-021 (23/12/2026): as fases pela 1ª data dos seus jogos (o Reducido jogado depois do Clausura vem depois dele); a
    fase sem nenhum jogo com data fica logo depois da fase anterior na ordem de sempre."""
    ini: dict[str, str] = {}
    linha: dict[str, int] = {}
    ultima = ""
    for f in ordem_f:
        datas = [j["j"].data if j["j"] else (j.get("extra") or {}).get("data") for j in jogos if j["fase"] == f]
        datas = [x for x in datas if x]
        ini[f] = min(datas) if datas else ultima
        ultima = max(ultima, ini[f])
        linha[f] = min((j["j"].linha for j in jogos if j["fase"] == f and j["j"]), default=10 ** 6)
    # no mesmo dia, a ordem da página (2020: o grupo do 1º acesso e os do Reducido começam em 04/12)
    return sorted(ordem_f, key=lambda f: (ini[f], linha[f], ordem_f.index(f)))


def esperados(d: dict) -> int:
    """Jogos esperados: pela tabela publicada completa (soma dos jogos / 2) mais os jogos das outras fases; sem ela, os lidos."""
    p = d["p"]
    if d["e"].soma_de:
        return 0
    for tb in p["tabelas"]:
        if tb.get("ok") is not None and not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate")) and                 {r["clube"] for r in tb["linhas"]} == set(d["clubes"]):
            clubes_tb = {r["clube"] for r in tb["linhas"]}
            # ARG3-023: a tabela que conta todos os jogos da edição (2024) ou a temporada regular inteira não soma de novo
            # os jogos das outras fases (antes: 476 jogos e 952 esperados)
            if tb.get("variante") in ("todos os jogos", "campanha completa"):
                dentro = sum(1 for j in p["jogos"] if {j["m"], j["v"]} <= clubes_tb)
                um = sum(1 for j in p["jogos"] if len({j["m"], j["v"]} & clubes_tb) == 1)
                if tb["variante"] == "todos os jogos":   # a tabela conta só os jogos entre os clubes dela
                    return sum(r["j"] for r in tb["linhas"]) // 2 + len(p["jogos"]) - dentro
                # a tabela conta também os jogos contra clubes de fora (2023: o 3º acesso contra o Douglas Haig)
                return (sum(r["j"] for r in tb["linhas"]) - um) // 2 + len(p["jogos"]) - dentro
            elif tb.get("variante") == "temporada regular":
                fora = [j for j in p["jogos"] if j["fase"] not in ("", "Apertura", "Clausura")]
            else:
                fase = tb["t"].fase if "hist" not in tb["fonte"] else ""
                fora = [j for j in p["jogos"] if j["fase"] != fase]
            return sum(r["j"] for r in tb["linhas"]) // 2 + len(fora)
    return len(p["jogos"])


def formato(ordem_f: list[str], linhas_fases: list[list], temporada: str) -> str:
    desc = []
    for r in linhas_fases:
        if r[0] != temporada:
            continue
        t = {"liga": "pontos corridos", "grupos": f"{r[4]} grupos", "mata_mata": "mata-mata"}[r[3]]
        if r[2].startswith("Desempate"):
            t = "desempate"
        if not desc or desc[-1] != t:
            desc.append(t)
    if not desc:   # ARG3-023: edição sem jogos (só o campeão): formato desconhecido (antes saía "mata-mata")
        return ""
    return "mata-mata" if all(x == "mata-mata" for x in desc) else " + ".join(desc)


def diagnostico(d: dict) -> list[str]:
    """Uma linha por clube que não fecha com a tabela publicada, com o motivo quando as fontes deixam ver."""
    p = d["p"]
    saida = []
    ok_por_clube = defaultdict(list)   # tabelas que fecham, por clube
    for tb in p["tabelas"]:
        if tb.get("ok"):
            for r in tb["linhas"]:
                ok_por_clube[r["clube"]].append(tb["fonte"])
    og = d.get("ogol", {}).get("ligado", {})
    ligados = {id(p["jogos"][k]) for k in og}
    for fonte_l, clube_, pub, calc in d["difs"]:
        jogos_c = [j for j in p["jogos"] if clube_ in (j["m"], j["v"]) and j["j"]]
        txt = f"tabela publicada x jogos — {fonte_l}: {clube_} tabela {pub} jogos {calc}"
        if ok_por_clube.get(clube_):
            txt += f" — a outra tabela publicada ({ok_por_clube[clube_][0]}) fecha com os jogos: o erro é desta tabela"
        elif jogos_c and all(id(j) in ligados and (og_g := next(g for k, g in og.items() if p["jogos"][k] is j)) and
                             (og_g["gols_mandante"], og_g["gols_visitante"]) == (j["j"].gm, j["j"].gv) for j in jogos_c):
            txt += " — o ogol traz os mesmos placares para todos os jogos do clube: o erro é da tabela publicada"
        elif (dec := [j for j in jogos_c if j["esp"] in ("awd", "wo_m", "wo_v", "abd", "anulado") and
                      ({j["m"], j["v"]} - {clube_}) & {x[1] for x in d["difs"] if x[0] == fonte_l}]):
            j = dec[0]
            txt += (f" — a diferença vem de {j['m']} x {j['v']} ({j['j'].data or 's/d'}), decidido fora de campo ou abandonado: a "
                    f"tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)")
        elif pub[0] != calc[0]:
            txt += f" — {'faltam' if calc[0] < pub[0] else 'sobram'} {abs(pub[0] - calc[0])} jogo(s) do clube na página"
        else:
            txt += " — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)"
        saida.append(txt)
    return saida


def relatorio(eds: list[dict]) -> None:
    linhas = ["# 3º nível argentino (Primera B Metropolitana e antecessores) — coleta de dados", "",
              "Gerado por `python coleta/arg-3/importar.py`. Pacote em `data/coleta/arg-3/pacote/`.", "",
              "**Escopo (A, ok do Guilherme, 16/12/2026):** o 3º nível de cada época, de 1900 a 2026, com o nome que ele teve: "
              "Tercera División (1900-1910), Segunda División (1911-1926), División Intermedia (1927-1932), Tercera División "
              "(1933-1949), Primera División Amateur (1950-1961), Segunda División (1962-1973), Primera División C (1974-1985) e "
              "Primera B Metropolitana (1986/87 em diante, os clubes diretamente filiados à AFA).", "",
              f"**Edições:** {len(eds)}, uma por título da lista de campeões do terceiro nível da RSSSF (`arg3champ.html`): ligas "
              "rivais em 1912-1914 (Asociación x Federación) e 1919-1926 (Asociación x Amateurs); dois grupos em 2014, sem "
              "campeão (D-153, como a D-49 da arg-2). 2019/20 cancelado pela pandemia, sem campeão, e o Torneo Transición 2020 "
              "como edição própria, com o Almirante Brown campeão e sem vice (D-154). 1920 da Asociación: campeão o Dock Sud "
              "(D-155; a RSSSF dá o Sportivo Avellaneda II). 1967 sem campeão (\"not awarded\"). 2025 e 2026: campeão pela "
              "página da temporada (a lista vai até 2024). Sem jogos de 1900 a 1985 (só o campeão e, onde a lista da "
              "Wikipédia es tem, o vice; a RSSSF tem as tabelas de 1937-1969, sem jogos, ainda não lidas). 2004/05 sem os "
              "jogos da fase regular (só as tabelas).", "",
              "**Reservas:** times reservas e terceiros times campeões entram como clube à parte: \"<clube> (reservas)\" (II), "
              "\"<clube> (terceiro time)\" (III) e \"<clube> (time A)\" (\"A\", \"B\", \"C\": vários times do clube no "
              "mesmo nível).", "",
              "**Fora do pacote:** o 3º nível do interior (Torneo del Interior, Argentino A, Federal A: competição paralela), os "
              "Torneos Zonales Noroeste e Sureste de 1986/87 a 1992/93 (acesso à Nacional B com os clubes do interior), os "
              "Relegation Tournaments e os playoffs contra a 4ª divisão (vão com a 4ª), o Torneo Apertura de 1986 da Primera C "
              "(transição), os torneios de reclassificação de 1995/96 e o Torneo Complemento de 2021 (vaga na Copa Argentina).", "",
              "**Fontes:** RSSSF (uma página por temporada, `data/coleta/arg-3/rsssf/arg3-*.html`, 1986/87-2009/10; de 2010/11 em "
              "diante, a seção da Primera B das páginas anuais em `data/coleta/arg-1/rsssf/`): base de jogos, fases, grupos, "
              "rodadas, datas e autores dos gols; as tabelas da página são a conferência. Wikipédia em espanhol: os jogos de "
              "2012/13 (a página anual da RSSSF não traz o 3º nível) e de 2026, e a ficha como segunda fonte do campeão.", "",
              "**Regras:** o placar é o da RSSSF. O reducido (playoff pelo 2º acesso) é fase própria (\"Reducido: ...\"). "
              "A promoção contra a 2ª divisão (\"Desempate da promoção (contra a 2ª divisão)\") e os desempates começam por "
              "\"Desempate\" e não contam na tabela; os clubes da 2ª divisão que só jogam a promoção ficam fora da "
              "classificação. A classificação é a tabela publicada quando ela fecha com todos os clubes; sem isso, calculada pela "
              "fase alcançada e pelos pontos; o campeão da lista fica em 1º. Pontos por vitória: 2 até 1994/95 e 3 a partir de "
              "1995/96.", "",
              "| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |",
              "|---|---|---|---|---|---|---|---|"]
    conf = {r[0]: r for r in CONF}
    for d in eds:
        e = d["e"]
        c = conf[e.temporada]
        linhas.append(f"| {e.temporada} | {len(d['clubes'])} | {c[1]} ({c[2]}) | {c[5]} | {c[6]} | {c[3]} / {c[4]} | {d['campeao']} | "
                      f"{d['final'][0]['fonte'] if d['final'] else '-'} |")
    linhas += ["", "## Conferência e correções, edição a edição", ""]
    for d in eds:
        e = d["e"]
        especiais = []
        for j in d["p"]["jogos"]:
            x = j["j"]
            if x and j["esp"] in ("wo_m", "wo_v", "awd", "abd", "anulado", "n/p"):
                rot = {"wo_m": "W.O./pontos para o mandante", "wo_v": "W.O./pontos para o visitante", "awd": "decidido fora de campo",
                       "abd": "abandonado/suspenso, sem valer", "anulado": "anulado", "n/p": "não jogado"}[j["esp"]]
                placar = f" {x.gm}-{x.gv}" if x.gm is not None else ""
                especiais.append(f"{rot} — {j['m']}{placar} {j['v']} ({x.data or 's/d'}){': ' + x.nota if x.nota else ''}")
        og = d.get("ogol") or {}
        fontes = [f"ogol: {len(og.get('ligado', {}))} jogos casados (edição {og['edicao']} do ogol, {og.get('n', 0)} jogos)"]             if og.get("ligado") else []
        es = d.get("espn") or {}
        if es.get("ligado"):
            fontes.append(f"ESPN: {len(es['ligado'])} jogos casados")
        itens = EXPLICACOES.get(e.temporada, []) + ([e.obs] if e.obs else []) + \
            ([OBS_EDICAO[e.temporada]] if e.temporada in OBS_EDICAO else []) + fontes + diagnostico(d) + d["log"] + especiais
        linhas.append(f"### {e.temporada}")
        linhas.append("")
        linhas += [f"- {x}" for x in itens] or ["- sem ocorrências"]
        linhas.append("")
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(linhas) + "\n", encoding="utf-8")


CONF: list = []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cps = campeoes()
    from campeoes_wiki import campeoes as campeoes_wiki, sem_campeao, vices as vices_wiki
    WIKI.update(campeoes_wiki())
    VICES_WIKI.update(vices_wiki())
    VICES.update({t: v for t, v in VICES_WIKI.items() if not v.isdigit()})   # o vice da 2ª fonte vai para o 2º lugar (podio_oficial)
    VICES.update(VICES_FINAL)   # ARG3-003 e ARG3-001: o finalista que perdeu o título
    SEM_CAMPEAO_WIKI.update(sem_campeao())
    for t_, v_ in ARTILHEIROS_CORRIGE.items():
        TOPS[t_], TOPS_FONTE[t_] = v_, _ES
    for t_, (v_, f_) in ARTILHEIROS_2_FONTES.items():
        TOPS[t_], TOPS_FONTE[t_] = v_, f_
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    rebaixados_por_temporada(eds)
    # parecer de 23/12/2026, item 1: rebaixados pela Wikipédia (ficha "descendidos") e pela RSSSF ("Relegated:", linhas "-.",
    # regra no texto, nota da tabela), conferidos entre si e com a edição seguinte (rebaixados_sul.py); as divergências vão
    # para o log de cada edição no relatório
    _reb = rebaixados_sul.calcular(eds, clube, PASTA_DADOS, linhas_rsssf, fim_padrao, listas={_t: set(_c) for _t, _c in REBAIXADOS.items()})
    for _t, _cs in _reb.marcar.items():
        REBAIXADOS.setdefault(_t, set()).update(_cs)
    REBAIXADOS_FORA.update(_reb.fora)
    # revisão de 23/12/2026, item 7: linha com placar (ou de tabela) que o leitor comum não leu para o importador antes de
    # gravar, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS
    import explicacoes as _expl
    import rsssf_sul as _rsssf
    _rsssf.conferir_nao_lidas(getattr(_expl, "LINHAS_NAO_LIDAS", {}))
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
