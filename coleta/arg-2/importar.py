"""Junta as fontes da 2ª divisão argentina e grava o pacote em data/coleta/arg-2/pacote/ e o relatório em docs/coleta/arg-2.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): base de jogos, fases, grupos, rodadas, datas, local e autores dos gols (arg2-*.html, 1903-2009/10;
  a seção da 2ª divisão das páginas anuais de 2010/11 em diante). As tabelas publicadas na página e no índice arg2hist.html
  são a conferência; a lista de campeões arg2champ.html dá o campeão.
- ESPN (liga arg.2, 2007 em diante): hora, estádio, público, gols com minuto e cartões.

Uso: python coleta/arg-2/importar.py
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
from clubes_arg2 import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, preparar, soma  # noqa: E402
import ajustes_sul  # noqa: E402
import ordem_final  # noqa: E402
import rebaixados_sul  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao, PASTA_DADOS  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS, OBS_JOGO, SEM_HORA  # noqa: E402
from ler_rsssf import campeoes, fim_padrao, linhas as linhas_rsssf  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou)
NIVEL_FASE = {"": 0, "Apertura": 0, "Clausura": 0, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0,
              "Desempate do 2º lugar": 1, "Fase final": 2, "Torneio de promoção": 2, "Oitavas de final": 3, "Quartas de final": 4,
              "Semifinal": 5, "Final": 6, "Desempate do título": 6, "Desempate do 1º turno": 0, "Desempate do grupo": 1,
              "Disputa do 3º lugar": 5,
              # o reducido (playoff pelo 2º acesso) e a promoção contra a 1ª divisão não mudam a ordem da classificação
              "Reducido": 0, "Reducido: 1ª fase": 0, "Reducido: 2ª fase": 0, "Reducido: 3ª fase": 0, "Reducido: oitavas de final": 0,
              "Reducido: quartas de final": 0, "Reducido: semifinal": 0, "Reducido: final": 0, "Desempate da promoção (contra a 1ª divisão)": 0}
WIKI: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}
# artilheiros corrigidos pela lista da Wikipédia em espanhol ("Anexo:Goleadores de la Primera División de Argentina"), onde a
# argtops erra ou não tem (AR-027 a AR-030): temporada -> [(jogador, clube, gols)]
_ES = ""
ARTILHEIROS_CORRIGE: dict[str, list[tuple[str, str, int]]] = {}
MATA = {"Oitavas de final", "Quartas de final", "Semifinal", "Final", "Desempate do título", "Desempate do 2º lugar", "Desempate do rebaixamento",
        "Desempate do 1º turno", "Desempate do grupo", "Disputa do 3º lugar", "Reducido", "Reducido: 1ª fase", "Reducido: 2ª fase",
        "Reducido: 3ª fase", "Reducido: oitavas de final", "Reducido: quartas de final", "Reducido: semifinal", "Reducido: final",
        "Desempate da promoção (contra a 1ª divisão)"}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases & {"Fase final", "Oitavas de final", "Quartas de final", "Semifinal", "Final"} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def _rotulo(fonte: str) -> str:
    """Nome da fonte de uma tabela ("arg2-55", "arg2025" ou, ARG2-013, "wiki-es_2026")."""
    return "Wikipédia es" if fonte.startswith("wiki-") else "RSSSF"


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


# QU-005 (29/12/2026, parte 4): critério único para jogo suspenso e completado em outro dia: vale a data em que o jogo
# COMEÇOU, com a nota "suspenso em DD/MM/AAAA e completado em DD/MM/AAAA". Desde 29/12/2026 é a regra comum D-259, no
# rsssf_sul.py (data_suspenso, suspenso; o Jogo.data_inicio vem do próprio leitor comum): a cópia que ficava aqui (e na
# arg-1 e na arg-3) saiu.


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
    # clubes da edição: sem os da 1ª divisão que só aparecem na promoção contra ela
    clubes = sorted({x for j in jogos if j["fase"] != PROMOCAO for x in (j["m"], j["v"]) if x})
    if e.soma_de:   # tabela anual sem jogos próprios: os clubes são os da tabela
        clubes = sorted({r["clube"] for tb in p["tabelas"] for r in tb["linhas"] if r["clube"]})
    # RC5-137 (26/12/2026): os jogos das fases "Desempate ..." ficam fora dos números da campanha (plano de coleta,
    # "Desempate fora da tabela"; como a par-2, PAR2-006); a ordem entre os empatados continua decidida por eles
    # (ordena_desempates)
    calc = soma([j for j in jogos if not ordem_final.eh_desempate(j["fase"])], set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], NIVEL_FASE.get(j["fase"], 0))
    # campeão pela lista da RSSSF (arg2champ.html)
    camp_txt = e.campeao_rsssf or ((cps.get(str(e.ano_inicio)) or [""])[0])
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    log += p.pop("log_punicoes", [])   # parecer de 23/12/2026, item 2 (ajustes_sul)
    log += p.pop("log_ordem", [])   # RC5-475: a ordem da tabela da página (ordem_da_pagina)
    podio_oficial(e, final, campeao, log)
    # segunda fonte (Wikipédia em inglês): campeão e vice
    wc, wv = WIKI.get(e.temporada), VICES_WIKI.get(e.temporada)
    if wc and clube(wc, e.ano_inicio) != campeao:
        log.append(f"campeão na Wikipédia em inglês: {wc}; fica o da lista da RSSSF ({camp_txt})")
    if e.temporada in SEM_CAMPEAO_WIKI and campeao:
        log.append("a Wikipédia em inglês não dá campeão nesta temporada")
    if wv and not wv.isdigit() and len(final) > 1 and clube(wv, e.ano_inicio) != final[1]["clube"]:
        log.append(f"vice na Wikipédia em inglês: {wv}; a classificação do pacote põe {final[1]['clube']} em 2º")
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


# edições em que a classificação é a tabela publicada, mesmo sem fechar com os jogos: 1912 Asociación sem os clubes que foram para a FAF; nas outras, W.O. e jogos anulados que a página conta de outro jeito
# 1989/90 e 1997/98 Apertura: jogos com derrota para os dois clubes e punições de pontos (AR-004, AR-014)
# AR-020: edições em que a fase de grupos vale pela tabela publicada (pontos dados por W.O. que não estão na lista de jogos)
FASE_PELA_TABELA: dict[str, str] = {}
FORA_DA_TABELA: set[str] = set()
TABELA_OFICIAL: set[str] = set()
# RC5-498 (30/12/2026): edições em que a tabela da página da temporada desempata os clubes com os mesmos pontos e jogos
# pela média de gols (goal average, gols pró / gols contra), em todos os pares em que média e saldo dão ordens diferentes
# (conferido nas tabelas de todas as páginas arg2-*: nas de 1930, 1935, 1936, 1937, 1947 e 1965 há pares pelo saldo, e
# elas ficam com o saldo). Na classificação calculada, a chave() desempata pela média (ordem_final, fases.desempate)
MEDIA_DE_GOLS: dict[str, str] = {
    "1931": "arg2-31:36 (Boca Alumni 31:17 acima do Progresista 40:22, 28 pts)",
    "1933": "arg2-33:310 (Estrella Blanca 11:10 acima do Lomas 16:15, 11 pts)",
    "1939": "arg2-39:74 (Barracas Central 32:28 acima do Sportivo Dock Sud 34:30, 21 pts)",
    "1940": "arg2-40:30 (Unión 71:64 acima do Talleres 80:73, 34 pts)",
    "1944": "arg2-44:192 (Estudiantes 70:126 acima do Defensores de Belgrano 50:100, 26 pts)",
    "1949": "arg2-49:26 (Sportivo Dock Sud 77:76 acima do Talleres 88:87, 44 pts)",
    "1959": "arg2-59:26 (Unión 63:48 acima do All Boys 69:54, 40 pts)",
    "1960": "arg2-60:35 (Central Córdoba 49:72 acima do El Porvenir 45:67, 28 pts)",
    "1964": "arg2-64:25 (Central Córdoba 28:16 acima do Lanús 35:21, 28 pts)",
}
# RC5-475 (30/12/2026; D-74 e D-263, item 4): a tabela da página com todos os clubes e os mesmos jogos, vitórias, empates
# e derrotas dos jogos do pacote, mas com gols diferentes em alguns clubes (1959: Unión 63:48 na página, 63:50 nos jogos):
# dentro da fase alcançada, a ordem dela (fases.ordem_pagina); os números continuam os dos jogos
# RC5-477 (30/12/2026; D-74 e D-263): 1971, a Table da página (arg2-71, linha 25) põe o Almirante Brown (27 pts, 32:35) em 7º e
# o Deportivo Morón (27, 26:27) em 8º, sem dizer o critério (nem saldo nem média de gols dão essa ordem): a ordem da página
# RC5-498 (02/01/2027; D-74 e D-263, item 4): o mesmo nas edições em que a Table da página tem os mesmos J, V, E, D e pontos
# do pacote em todos os clubes (só os gols diferem) e ordena empatados em pontos de outro jeito, sem dizer o critério:
# 1941 (arg2-41:32-34, 13. Talleres, 14. Argentinos Juniors 66:79, 15. Quilmes 51:58, 29 pts), 1955 (arg2-55:23-26, 8. Quilmes,
# 9. Nueva Chicago, 10. Temperley, 11. Sarmiento 56:49, 33 pts), 1960 (arg2-60:19-20, 4. Deportivo Morón 61:57, 5. Quilmes
# 62:51, 40 pts: a média de gols dava o contrário; e arg2-60:29-31, 14. Central Córdoba, 15. El Porvenir, 16. Sarmiento 67:80,
# 28 pts), 1962 (arg2-62:31-32, 12. All Boys 58:79, 13. Lanús 49:56, 32 pts). Fora: 1965 (arg2-65:32 e 35, o Deportivo
# Italiano 12-9-23 33 pts e o Central Córdoba 13-8-23 24 na página, 11-10-23 32 e 13-9-22 25 no pacote; a ordem da página só entre os empatados: EMPATES_DA_PAGINA)
ORDEM_DA_PAGINA: dict[str, str] = {"1941": "arg2-41", "1955": "arg2-55", "1959": "arg2-59", "1960": "arg2-60", "1962": "arg2-62",
                                   "1971": "arg2-71"}


def ordem_da_pagina(e: Edicao, p: dict, clubes: list[str], calc: dict) -> dict | None:
    """A ordem da tabela da página ORDEM_DA_PAGINA (ordem_final.ordem_publicada: todos os clubes, os mesmos jogos)."""
    pg = ORDEM_DA_PAGINA[e.temporada]
    ts = [tb["t"] for tb in p["tabelas"] if tb.get("fonte") == pg and "t" in tb and not tb["t"].fase]
    ordem, prova = ordem_final.ordem_publicada(ts, lambda n: clube(n, e.ano_inicio), clubes, {c: x[0] for c, x in calc.items()})
    p.setdefault("log_ordem", []).append(f"RC5-475/D-74: ordem dentro da fase alcançada pela tabela da página ({pg}{prova})"
                                         if ordem else f"RC5-475/D-74: tabela da página não usada ({pg}{prova})")
    return ordem


# RC5-498 (02/01/2027, opção A da revisão; D-74 e D-263, item 4; como o empates_da_pagina da chi-2 1967, RC5-590): onde a
# Table da página não serve inteira (1965: o Deportivo Italiano e o Central Córdoba não fecham com os jogos da própria
# página, arg2-65:32 e 35), a ordem dela só entre os clubes seguidos da classificação com os mesmos J e pontos, e com esses
# mesmos J e pontos na página. 1965: Defensores de Belgrano acima do Sarmiento (43 pts, arg2-65:28-29) e El Porvenir acima
# do Sportivo Dock Sud (33 pts, arg2-65:33-34)
EMPATES_DA_PAGINA: dict[str, str] = {"1965": "arg2-65"}


def empates_da_pagina(e: Edicao, p: dict, linhas: list[dict]) -> None:
    """RC5-498 (opção A): entre os clubes seguidos da classificação com os mesmos jogos e pontos, e com esses mesmos jogos
    e pontos na tabela da página EMPATES_DA_PAGINA (a última que traz todos eles), a ordem da página, nas mesmas
    posições. Os outros clubes não mudam."""
    pg = EMPATES_DA_PAGINA[e.temporada]
    ts = [tb["t"] for tb in p["tabelas"] if tb.get("fonte") == pg and "t" in tb and not tb["t"].fase]
    for t in reversed(ts):
        pos = {}
        for r in t.linhas:
            c = clube(r["nome"], e.ano_inicio)
            if c:
                pos[c] = r
        k = 0
        feito = []
        while k < len(linhas):
            fim = k + 1
            while fim < len(linhas) and (linhas[fim]["j"], linhas[fim]["pts"]) == (linhas[k]["j"], linhas[k]["pts"]):
                fim += 1
            grupo = linhas[k:fim]
            if len(grupo) > 1 and all(r["clube"] in pos and (pos[r["clube"]]["j"], pos[r["clube"]]["pts"]) == (r["j"], r["pts"])
                                      for r in grupo):
                novo = sorted(grupo, key=lambda r: int(pos[r["clube"]]["pos"]))
                if novo != grupo:
                    linhas[k:fim] = novo
                    feito.append(f"{k + 1}º-{fim}º: {', '.join(r['clube'] for r in novo)}")
            k = fim
        p.setdefault("log_ordem", []).append(f"RC5-498/D-74: empatados nos jogos e pontos na ordem da tabela da página "
                                             f"({pg}:{t.linha}): {'; '.join(feito) if feito else 'nenhum mudou'}")
        return
    p.setdefault("log_ordem", []).append(f"RC5-498/D-74: tabela da página não achada ({pg})")
_NOME_LISTA: dict[str, str] = {}
VICES: dict[str, str] = {}
VICES_WIKI: dict[str, str] = {}
PROMOCAO = "Desempate da promoção (contra a 1ª divisão)"
SEM_CAMPEAO_WIKI: dict[str, str] = {}
TERCEIROS: dict[str, str] = {}


def rebaixados_por_temporada(eds: list[dict]) -> None:
    """AR-021: cada rebaixado da Wikipédia em espanhol vai para a última edição da temporada em que jogou ("2010-11": o
    Clausura; "M 1970": o Metropolitano). A temporada ainda em andamento (só o Apertura de 2026) fica de fora."""
    return   # arg-2: sem lista de rebaixados (a nota "Relegated" da tabela vale)
    from rebaixados_es import rebaixados
    jogou = {d["e"].temporada: set(d["clubes"]) | {r["clube"] for r in d["final"]} for d in eds}
    for (temp, metro), nomes in rebaixados().items():
        if temp == "2026":
            continue
        if "-" in temp:
            eds_t = [d["e"] for d in eds if d["e"].temporada.startswith(temp.replace("-", "/"))]
        elif metro:
            eds_t = [d["e"] for d in eds if d["e"].temporada == f"{temp} Metropolitano"]
        else:
            eds_t = [d["e"] for d in eds if d["e"].ano_inicio == int(temp) and "/" not in d["e"].temporada]
        for nome, alvo in nomes:
            ano = eds_t[0].ano_inicio if eds_t else int(temp[:4])
            c = _NOME_ES.get(nome) or clube(nome, ano) or clube(alvo, ano)
            ed = next((x for x in reversed(eds_t) if c in jogou[x.temporada]), None)
            if ed:
                REBAIXADOS[ed.temporada].add(c)
            else:
                print(f"rebaixado sem edição: {temp} {nome} ({c})")


def podio_oficial(e: Edicao, final: list[dict], campeao: str | None, log: list[str]) -> None:
    """Vice e 3º da lista oficial (Wikipédia em inglês, a mesma do campeão) logo abaixo do campeão (AR-002 a AR-013,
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


# observação de um clube na classificação final (decisões do Guilherme)
OBS_CLASSIF = {("1970", "Deportivo Morón"): "1º da fase regular (30 rodadas); o título foi decidido no grupo final (D-26)",
               ("1963", "Sarmiento"): "vice pela tabela do desempate do acesso da RSSSF (D-74 A): Sarmiento, Unión e San Telmo terminaram com 2 pontos; a página não diz o critério; pelo saldo do desempate seria o Unión (RC5-418)"}
# ARG2-001 (11/12/2026): a nota da D-26 também na edição (antes só no código: a coluna saía vazia)
OBS_EDICAO = {"1970": "Deportivo Morón foi o 1º da fase regular (30 rodadas); o título foi decidido no grupo final, "
                      "com Ferro Carril Oeste campeão e Almirante Brown vice (D-26)",
              # RC5-418 (29/12/2026): a ordem do 2º ao 4º é a da tabela do desempate (D-74 A)
              "1963": "Ferro Carril Oeste, Sarmiento, Unión e San Telmo empataram com 42 pontos e jogaram o desempate do "
                      "acesso; ordem do 2º ao 4º pela tabela do desempate da RSSSF (2 Sarmiento, 3 Unión, 4 San Telmo, os três "
                      "com 2 pontos; D-74 A); a página não diz o critério; pelo saldo do desempate seria o Unión"}


# RC5-137 (26/12/2026): os desempates fora da campanha, com a ordem entre os empatados decidida por eles; a cópia local
# (que estava aqui e na bol-1, ven-1, arg-2, col-2 e uru-2) foi para o código comum em 29/12/2026
ordena_desempates = ordem_final.ordena_desempates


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
    if pub:
        for k, r in enumerate(pub["linhas"], 1):
            pts_calc = r["v"] * pv + r["e"]
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": r["pts"], "ajuste": r["pts"] - pts_calc if e.temporada != "1988/89" else 0,
                           "obs": r.get("obs", ""), "fonte": f"{_rotulo(pub['fonte'])} ({pub['fonte']})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
        # RC5-137: entre os empatados na tabela publicada, a ordem do desempate (1953 da uru-2: Progreso vice pelo
        # triangular; 2013/14 da arg-2: Independiente acima do Huracán)
        ordena_desempates(linhas, p["jogos"], nivel, lambda r: r["pts"], pv, tabelas=p["tabelas"])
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
        fases = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, lambda f: f in MATA, pv)
        if e.temporada in MEDIA_DE_GOLS:   # RC5-498: o desempate da página é a média de gols
            fases.desempate = "media"
        if e.temporada in ORDEM_DA_PAGINA:   # RC5-475 (D-74; D-263, item 4): a ordem da tabela da página
            fases.ordem_pagina = ordem_da_pagina(e, p, clubes, calc)
        linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases, pts_reg.get(r["clube"], 0) + (r["ajuste"] or 0), r["gp"] - r["gc"], r["gp"],
                                                    j=reg.get(r["clube"], [0])[0]))   # D-247: os jogos dos mesmos pontos   # + a punicao (parecer de 23/12/2026, item 2)
        if e.temporada in EMPATES_DA_PAGINA:   # RC5-498, opção A: a ordem da página só entre os empatados que batem
            empates_da_pagina(e, p, linhas)
        ordena_desempates(linhas, p["jogos"], nivel, lambda r: pts_reg.get(r["clube"], 0) + (r["ajuste"] or 0), pv, fases,
                          tabelas=p["tabelas"])   # RC5-137; RC5-418
        # parte 3b do parecer de 23/12/2026 (ordem_final.ordem_rebaixamento, comum desde a parte 3a): quem jogou o grupo do
        # rebaixamento fica abaixo de quem não o jogou e, entre eles, na ordem da tabela publicada do grupo (antes, pelos
        # pontos da campanha: o Tigre, rebaixado, em 13º de 16 em 1970; o Sarmiento e o Dock Sud, rebaixados, acima de três
        # clubes do grupo em 1976). Só nas edições conferidas com a tabela da página (arg2-48:744, arg2-70:677, arg2-76:958); em
        # 1996/97 e 1997/98 as zonas Interior e Metropolitana caem por promédio, e a ordem das duas tabelas juntas não diz a queda
        if e.temporada in ("1948", "1970", "1976 2º"):
            ordem_final.ordem_rebaixamento(p, linhas, nivel, NIVEL_FASE, lambda f: f in MATA, pv, com_jogos=True)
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
    if k == 2 and campeao:   # sem campeão, sem vice (ARG2-010, 1948; D-31)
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
        "slug": SLUG, "nome": "Segunda Divisão Argentina", "nome_curto": "Argentino 2ª div.", "tipo": "liga", "nivel": 2,
        "pais": "ARG", "pais_nome": "Argentina", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Argentino 2ª divisão",
        "menu_painel": "Argentina · 2ª divisão", "do_painel": "da 2ª divisão argentina", "o_painel": "a 2ª divisão argentina",
        "observacao": "2ª divisão argentina de 1899 a 2026 (2026 pela Wikipédia em espanhol, D-30), com o nome de cada época: Segunda División (1899-1910), Intermedia "
                      "(1911-1926), Primera División B (1927-1932), Segunda División (1933-1948), Primera B (1949-1985), Nacional B "
                      "(1986/87-1995/96), Primera B Nacional (1996/97-2018/19) e Primera Nacional (2019/20 em diante). Uma edição por "
                      "título (lista de campeões da RSSSF): ligas rivais em 1912-1914, 1919-1926 e 1934; dois campeonatos em 1976; "
                      "duas zonas em 2014. Times reservas campeões ou participantes entram como clube à parte (\"<clube> "
                      "(reservas)\"). A AFA conta a história da Primera Nacional desde 1986/87; a Primera B antiga seguiu como "
                      "Primera B Metropolitana (hoje a 3ª divisão)."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        ordem_f = sorted(fases, key=lambda f: (NIVEL_FASE.get(f, 0) if f not in ("Apertura", "Clausura") else (0 if f == "Apertura" else 0.5),
                                               min((j["j"].linha for j in p["jogos"] if j["fase"] == f and j["j"]), default=0)))
        for k, f in enumerate(ordem_f, 1):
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
                pf = "wiki-es" if x.texto.startswith("wiki-") else "rsssf"   # ARG2-013: 2026 pela Wikipédia es
                nomes_fonte[j["m"]][f"{pf}:{x.mandante}"].append(e.ano_inicio)
                nomes_fonte[j["v"]][f"{pf}:{x.visitante}"].append(e.ano_inicio)
            gm, gv = j["gm"], j["gv"]
            esp = especial(j["esp"])
            obs = []
            if j["esp"] in ("wo_m", "wo_v"):
                venc = j["m"] if j["esp"] == "wo_m" else j["v"]
                if gm is not None:   # jogo disputado, pontos dados pelo tribunal: o placar de campo vai para a observação
                    obs.append(f"pontos para o {venc} (decisão fora de campo); placar em campo {gm}-{gv}")
                    # RC5-407 (29/12/2026; plano de coleta e D-229): com vencedor e sem placar oficial é "wo" ("awd"
                    # sem gols é a derrota para os dois)
                    esp = "wo"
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
            if x and x.nota:
                obs.append(x.nota)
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
            # RC5-149 (29/12/2026): observação e autores escritos à mão no explicacoes.CORRIGE (chaves "obs" e "gols"); os
            # gols só entram se a soma de cada lado bate com o placar
            if j.get("obs"):
                obs.append(j["obs"])
            if x and (o_ := OBS_JOGO.get((e.temporada, x.texto))):   # ARG2-012 (29/12/2026): nota sem mudar o jogo
                obs.append(o_)
            if j.get("gols") and not sep and gm is not None:
                gs_ = j["gols"]
                if sum(1 for g in gs_ if g[0] == "m") == gm and sum(1 for g in gs_ if g[0] == "v") == gv:
                    for lado, jog, mi, tp, fonte_g in gs_:
                        L["gols"].append([pid, j["m"] if lado == "m" else j["v"], jog, mi, None, tp, fonte_g])
                        autor_ed += 1
                    sep = True
            local = x.local if x else None
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = (ex or {}).get("estadio") or (f"Estádio do {loc_clube}" if loc_clube else local)
            cidade = (ex or {}).get("cidade")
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
            # QU-005 (29/12/2026, parte 4) e D-259 (regra comum desde 29/12/2026, rsssf_sul.suspenso): jogo suspenso e
            # completado em outro dia: a data em que começou, com a nota em português no lugar do texto da página
            # (RC5-421); sem o "jogo adiado: data da ESPN" quando o jogo começou na data da página
            data, obs = suspenso(x, data, gm, esp, obs)
            if x and (sh := SEM_HORA.get((e.temporada, x.texto))):   # RC5-589: a hora da ESPN é a do jogo em outro dia
                hora = None
                obs.append(sh)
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
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            if ch in vistas or tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    so_tabela[r["clube"]][f"{'wiki-es' if tb['fonte'].startswith('wiki-') else 'rsssf'}:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if "hist" not in tb["fonte"] else
                                                "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], f"{_rotulo(tb['fonte'])} ({tb['fonte']}, linha {tb['t'].linha})"])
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
        vice = final[1]["clube"] if len(final) > 1 and d["campeao"] else ""   # sem campeão, sem vice (ARG2-010, D-31)
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, len(d["clubes"]), e.pontos_vitoria,
                             ("tabela anual (soma das fases de grupos do Apertura e do Clausura)" if e.soma_de else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "Wikipédia (es); ESPN" if e.wiki else "RSSSF",
                             "; ".join(x for x in (e.obs, OBS_EDICAO.get(e.temporada, "")) if x)])
        n_tab = len(vistas)
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 (f"campeão {d['campeao']} (Wikipédia es: {d['camp_txt']}; a RSSSF ainda não tem a temporada)"
                                  if e.wiki else
                                  f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})") +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes: os campeões das edições sem jogos (só a lista de campeões) também entram
    for d in eds:
        if d["campeao"] and d["campeao"] not in usados and d["campeao"] not in so_tabela:
            so_tabela[d["campeao"]][f"rsssf:{d['camp_txt']}"].append(d["e"].ano_inicio)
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


def esperados(d: dict) -> int:
    """Jogos esperados: pela tabela publicada completa (soma dos jogos / 2) mais os jogos das outras fases; sem ela, os lidos."""
    p = d["p"]
    if d["e"].soma_de:
        return 0
    for tb in p["tabelas"]:
        if tb.get("ok") is not None and not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate")) and                 {r["clube"] for r in tb["linhas"]} == set(d["clubes"]):
            fase = tb["t"].fase if "hist" not in tb["fonte"] else ""
            return sum(r["j"] for r in tb["linhas"]) // 2 + sum(1 for j in p["jogos"] if j["fase"] != fase)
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
    linhas = ["# 2ª divisão argentina — coleta de dados", "",
              "Gerado por `python coleta/arg-2/importar.py`. Pacote em `data/coleta/arg-2/pacote/`.", "",
              "**Escopo (ok do Guilherme, 25/11/2026):** a 2ª divisão de cada época, de 1899 a 2025, com o nome que a AFA deu em "
              "cada era: Segunda División (1899-1910), Intermedia (1911-1926), Primera División B (1927-1932), Segunda División "
              "(1933-1948), Primera B (1949-1985), Nacional B (1986/87-1995/96), Primera B Nacional (1996/97-2018/19) e Primera "
              "Nacional (2019/20 em diante). A AFA conta a história da Primera Nacional desde 1986/87; a Primera B antiga seguiu "
              "como Primera B Metropolitana (hoje a 3ª divisão).", "",
              "**Edições:** 143, uma por título da lista de campeões do segundo nível da RSSSF (`arg2champ.html`): ligas rivais "
              "em 1912-1914 (Asociación x Federación), 1919-1926 (Asociación x Amateurs) e 1934 (Asociación x Liga); dois "
              "campeonatos em 1976; duas zonas em 2014, sem campeão (D-49: subiram os 5 primeiros de cada zona). 1948 e 2019/20 "
              "foram abandonados, sem campeão. 2025: campeão pela página "
              "da temporada (a lista vai até 2024). 2026 (ARG2-013, D-30): jogos e tabelas da Wikipédia em espanhol, conferidos "
              "com a ESPN (a RSSSF ainda não tem a temporada). 28 edições sem jogos: 25 só com o campeão (sem página da RSSSF: 1899-1902, "
              "1906-1916, a Asociación de 1921-1926 e a Amateurs de 1919) e 3 com a tabela final (Amateurs de 1920 a 1922).", "",
              "**Reservas:** times reservas que jogaram (e às vezes ganharam) a 2ª divisão entram como clube à parte, "
              "\"<clube> (reservas)\" (1902-1906, 1922-1923, 1934 Liga, 1935, 1936, 1939); em 1905, o segundo time de um clube "
              "vira \"<clube> (time B)\".", "",
              "**Fora do pacote:** Torneo Preparación de 1937 e 1944, Copa de Honor de 1964, o torneio de 1933 por duas vagas na "
              "1ª divisão (página de 1932), o Torneo Apertura de 1986 e o playoff por uma vaga na Primera A de 1986/87 (transição), "
              "os torneios de reclassificação da Primera A (1967-1970) e os playoffs contra a 3ª divisão (\"Playoff to confirm "
              "participation in Nacional B\" de 1987/88 a 1991/92, o torneio de reclassificação de 1995/96 e os \"Promotion/"
              "Relegation Playoff\" de 2ª x 3ª de 1997/98 a 2007/08 e de 2011/12).", "",
              "**Fontes:** RSSSF (uma página por temporada, `data/coleta/arg-2/rsssf/arg2-*.html`, 1903-2009/10; de 2010/11 em "
              "diante, a seção da 2ª divisão das páginas anuais em `data/coleta/arg-1/rsssf/`): base de jogos, fases, grupos, "
              "rodadas, datas e autores dos gols; as tabelas da página e o índice `arg2hist.html` são a conferência. ESPN (liga "
              "`arg.2`, de 2008 em diante; em 2007 ela só tem os jogos agendados, sem resultado): hora, estádio, público, gols com "
              "minuto e cartões. Wikipédia em inglês (Intermedia 1911-1926, Primera B Metropolitana 1899-1910 e 1927-1985, "
              "Primera Nacional 1986/87 em diante): segunda fonte do campeão e do vice. Wikipédia em espanhol: os jogos e as tabelas "
              "de 2026 (a RSSSF ainda não tem; `data/coleta/arg-2/wikipedia/es_2026.txt`).", "",
              "**Regras:** o placar é o da RSSSF. O reducido (playoff pelo 2º acesso) é fase própria (\"Reducido: ...\"). "
              "A promoção contra a 1ª divisão (\"Desempate da promoção (contra a 1ª divisão)\") e os desempates de acesso, de vaga "
              "e de rebaixamento começam por \"Desempate\" e não contam na tabela; os clubes da 1ª divisão que só jogam a promoção "
              "ficam fora da classificação. Jogo suspenso que não foi repetido fica com o "
              "placar (as tabelas o contam); clube que abandonou o campeonato tem os jogos anulados (1931). A classificação é a "
              "tabela publicada quando ela fecha com todos os clubes; sem isso, calculada pela fase alcançada e pelos pontos da "
              "temporada regular; o campeão da lista fica em 1º e o vice da Wikipédia em 2º. Pontos por vitória: 2 até 1994/95 e "
              "3 a partir de 1995/96. Divergências entre jogos e tabelas que ficam (quase todas de 1 gol ou de um jogo que falta "
              "na página) estão explicadas edição a edição.", "",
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
        itens = EXPLICACOES.get(e.temporada, []) + ([e.obs] if e.obs else []) + fontes + diagnostico(d) + d["log"] + especiais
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
    SEM_CAMPEAO_WIKI.update(sem_campeao())
    for t_, v_ in ARTILHEIROS_CORRIGE.items():
        TOPS[t_], TOPS_FONTE[t_] = v_, _ES
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    rebaixados_por_temporada(eds)
    # parecer de 23/12/2026, item 1: rebaixados pela Wikipédia (ficha "descendidos") e pela RSSSF ("Relegated:", linhas "-.",
    # regra no texto, nota da tabela), conferidos entre si e com a edição seguinte (rebaixados_sul.py); as divergências vão
    # para o log de cada edição no relatório
    _reb = rebaixados_sul.calcular(eds, clube, PASTA_DADOS, linhas_rsssf, fim_padrao, listas={_t: set(_c) for _t, _c in REBAIXADOS.items()},
                                  mata=lambda f: f in MATA)   # RC5-417: só a fase regular da edição seguinte conta (comum)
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
