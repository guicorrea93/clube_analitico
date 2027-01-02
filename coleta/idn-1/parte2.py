"""Temporadas da liga indonésia em fases, pela página da RSSSF. Cópia adaptada do coleta/vie-1/parte2.py (o mesmo
mecanismo).

As temporadas em fases são as da Galatama de 1983/84 (grupos e "8 Besar" só com os participantes; semifinais, 3º lugar e
final) e de 1993/94 (dois grupos, fase final em turno único e final); as da Liga Indonesia de 1994/95 a 2002 e de 2005 a
2007 (os grupos regionais, "Wilayah Barat" e "Wilayah Timur", às vezes também "Central"; depois o "8 Besar" ou o "Final
12" em grupos; semifinais e final); a ISL de 2014 (dois grupos regionais, dois grupos do "Championship Playoff",
semifinais e final) e a Liga 1 de 2023/24 (a fase regular e a "Championship Playoff": semifinais e 3º lugar em ida e
volta, final em ida e volta). 1997/98 (interrompida) só com as tabelas dos três grupos no momento da parada.

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga", "mata_mata" ou "participantes") e o
trecho da página (da linha que casa com a expressão "ini" até a que casa com "fim", procuradas a partir do começo da fase
anterior e sem contar as linhas de índice com "|"). O trecho é lido com ler_rsssf.pagina(tp, trecho). O grupo de cada
tabela vem do título acima dela (GRUPO: "Wilayah Barat" -> "Grupo Oeste", "Group K (in Gresik)" -> "Grupo K"); o de cada
jogo, dos clubes da tabela. Classificação: final, 3º lugar e semifinais; depois cada fase, da última para a primeira
(regras da D-263 e da D-295, 02/01/2027, RC5-597: entre os eliminados na mesma fase, e entre os semifinalistas sem a
disputa do 3º lugar, pela campanha toda (_campanha: as tabelas das fases de grupos somadas e os jogos do mata-mata; por
jogo quando vêm de grupos de tamanhos diferentes, D-247), o saldo e os gols pró, e a ordem da tabela do grupo só
desempata; com isento (quem não jogou as mesmas fases), pelos pontos da última fase de liga que todos jogaram (D-268); a
fase de liga de tabela única (1993/94, a fase final; 2023/24, a fase regular) fica na ordem da tabela (D-02 A: "a ordem
da última fase de liga"); quem saiu no meio da fase fica abaixo dos que a jogaram toda: _ordem_eliminados; 1997/98,
interrompida e de uma fase só, como antes: ORDEM_ANTIGA); os números somam as tabelas das fases de grupos.

Uso: chamado pelo importar.py (edicao(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from functools import cmp_to_key
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402
import wiki as W  # noqa: E402
from explicacoes import NAO_REBAIXADO, REBAIXADOS, RSSSF_CORRIGE  # noqa: E402

SF, TL, FI = "Semifinais", "Disputa do 3º lugar", "Final"
F1, F2, F3 = "Primeira fase", "Segunda fase", "Fase final"
FINAL = r"(Final|Grand Final|Championship Final)(\s*\[.*)?$"
FASES: dict[str, list[dict]] = {
    "1983/84": [
        {"fase": F1, "tipo": "participantes", "ini": r"Group Stage", "fim": r'Babak "8 Besar"'},
        {"fase": F2, "tipo": "participantes", "ini": r'Babak "8 Besar"', "fim": r"Knock-Out Stage"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": r"Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": r"Third Place Match", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Perserikatan 1983"},
    ],
    "1993/94": [
        {"fase": F1, "tipo": "grupos", "ini": r"Group Stage", "fim": r"Final Stage"},
        {"fase": F3, "tipo": "liga", "ini": r"Final Stage", "fim": r"Grand Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": r"Grand Final", "fim": r"Additional Data"},
    ],
    "1994/95": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilayah Barat$", "fim": r"Babak 8 Besar$"},
        {"fase": F2, "tipo": "grupos", "ini": r"Babak 8 Besar$", "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Referee"},
    ],
    "1995/96": [
        {"fase": F1, "tipo": "grupos", "ini": r"West Division:", "fim": r"FINAL TWELVE"},
        {"fase": F2, "tipo": "grupos", "ini": r"FINAL TWELVE", "fim": r"SEMIFINAL"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"SEMIFINAL", "fim": r"Championship match"},
        {"fase": FI, "tipo": "mata_mata", "ini": r"Championship match", "fim": r"Referee"},
    ],
    "1996/97": [
        {"fase": F1, "tipo": "grupos", "ini": r"West Division:", "fim": r"Final 12"},
        {"fase": F2, "tipo": "grupos", "ini": r"Final 12", "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Ref:"},
    ],
    "1997/98": [
        {"fase": F1, "tipo": "grupos", "ini": r"West Division:", "fim": r"Topscorer overall"},
    ],
    "1998/99": [
        {"fase": F1, "tipo": "grupos", "ini": r"Qualifying Stage", "fim": r"Relegated: Persiba"},
        {"fase": F2, "tipo": "grupos", "ini": r"Playoffs \[", "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Ref:"},
    ],
    "1999/00": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilayah Barat \(West", "fim": r"Final Tournament"},
        {"fase": F2, "tipo": "grupos", "ini": r"Final Tournament", "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Overall Topscorer"},
    ],
    "2001": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilayah Barat \(West", "fim": r"Second Round"},
        {"fase": F2, "tipo": "grupos", "ini": r"Second Round", "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Overall Topscorer"},
    ],
    "2002": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilayah Barat \(West", "fim": r"Second Stage"},
        {"fase": F2, "tipo": "grupos", "ini": r"Second Stage", "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Best Player"},
    ],
    "2005": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilaya Barat \(West", "fim": r"Babak 8 Besar$"},
        {"fase": F2, "tipo": "grupos", "ini": r"Babak 8 Besar$", "fim": r"Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": r"Third Place Match", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Overall|Topscorers"},
    ],
    "2006": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilaya Barat \(West", "fim": r"Superliga$"},
        {"fase": F2, "tipo": "grupos", "ini": r"Superliga$", "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Piala Indonesia$"},
    ],
    "2007": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilaya Barat \(West", "fim": r'Babak "8 Besar"'},
        {"fase": F2, "tipo": "grupos", "ini": r'Babak "8 Besar"', "fim": r"Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Overall|Topscorers"},
    ],
    "2014": [
        {"fase": F1, "tipo": "grupos", "ini": r"Wilayah Barat$", "fim": r"Championship Playoff$"},
        {"fase": F2, "tipo": "grupos", "ini": r"Grup 1$", "fim": r"Knockout Stage"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": FINAL},
        {"fase": FI, "tipo": "mata_mata", "ini": FINAL, "fim": r"Piala Antarpulau"},
    ],
    "2023/24": [
        {"fase": F1, "tipo": "liga", "ini": r"Regular Stage$", "fim": r"Championship Playoff$"},
        {"fase": SF, "tipo": "mata_mata", "ini": r"Semifinals", "fim": r"Third Place Playoff"},
        {"fase": TL, "tipo": "mata_mata", "ini": r"Third Place Playoff", "fim": r"Final$"},
        {"fase": FI, "tipo": "mata_mata", "ini": r"Final$", "fim": r"Liga 2"},
    ],
}
# os rebaixados que a tabela não marca e os anulados: explicacoes.REBAIXADOS e NAO_REBAIXADO (2º parecer da revisão,
# 30/12/2026)
# o título do grupo, na coluna 0: "Wilayah Barat", "Wilaya Timur", "Grup A", "Group K (in Gresik)", "Pool A", "West
# Division:", "Central Region (Wilayah Pusat)", "Wilayah I (Barat) [...]", "Grup Barat (West)"
GRUPO = re.compile(r"^(?:(?:Wilayah?|Grup|Group|Pool)\s+(?!stage\b)(\w+)(?:\s*\((\w+)\))?|(West|East|Central)\s+(?:Division|Region))",
                   re.I)
PT = {"barat": "Oeste", "timur": "Leste", "tengah": "Centro", "pusat": "Centro", "west": "Oeste", "east": "Leste",
      "central": "Centro"}
PEN = re.compile(r"(\d+)-(\d+)\s*(?:on\s+)?pen", re.I)


def _grupo(linha: str) -> str | None:
    if linha[:1].isspace() or "|" in linha:
        return None
    m = GRUPO.match(linha.strip())
    if not m:
        return None
    if m.group(3):
        return f"Grupo {PT[m.group(3).lower()]}"
    nome = m.group(1)
    if nome.upper() in ("I", "II") and m.group(2):   # "Wilayah I (Barat)": o nome da região
        nome = m.group(2)
    return f"Grupo {PT.get(nome.lower(), nome)}"


def _acha(linhas: list[str], rx: str, de: int) -> int:
    return next(k for k in range(de, len(linhas)) if re.match(rx, linhas[k].strip()) and "|" not in linhas[k])


def _trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in FASES[tp]:
        i = _acha(linhas, f["ini"], de)
        j = _acha(linhas, f["fim"], i + 1)
        saida.append((f, linhas[i:j]))
        de = i
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict, tipo: str) -> dict[str, list[dict]]:
    """grupo -> a última tabela do grupo no trecho (a final)."""
    cab = {}
    g = ""
    for k, l in enumerate(trecho, 1):
        x = _grupo(l)
        if x:
            g = x
        cab[k] = g
    blocos: list[tuple[str, list[dict]]] = []
    for x in p["tabelas"]:
        g = cab[x["_linha"]] if tipo == "grupos" else ""
        ant = blocos[-1] if blocos else None
        entre = trecho[ant[1][-1]["_linha"]:x["_linha"] - 1] if ant else []
        cont = ant and ant[0] == g and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and \
            (x["pos"] != 1 or x.get("empatado"))
        if cont:
            ant[1].append(x)
        else:
            blocos.append((g, [x]))
    final = {}
    for g, t in blocos:
        final[g] = F._com_clube(t, tp)
    return final


def _participantes(tp: str, trecho: list[str]) -> dict[str, list[tuple[str, bool]]]:
    """1983/84: os grupos só com a lista dos clubes (" * Yanita Utama (Bogor)", o "*" marca o classificado)."""
    saida, g, lendo = defaultdict(list), "", False
    for l in trecho:
        x = _grupo(l)
        if x:
            g, lendo = x, True
            continue
        if l.strip().startswith("NB"):   # a nota (e as linhas dela, recuadas) não é participante
            lendo = False
            continue
        m = re.match(r"^\s+(\*)?\s*([A-Z][\w'. ]+?)\s*(?:\(([^)]*)\))?\s*$", l)
        if m and g and lendo:
            saida[g].append((F._c(m.group(2), tp), bool(m.group(1))))
    return dict(saida)


def _mata_mata(tp: str, f: dict, p: dict, fid: str) -> list[dict]:
    saida = []
    for x in p["jogos"]:
        txt = f"{x['obs']} {x.get('autores', '')}"
        m, v = F._c(x["mandante"], tp), F._c(x["visitante"], tp)
        perna = 1 if re.match(r"(?i)^first legs?", x["secao"]) else 2 if re.match(r"(?i)^second legs?", x["secao"]) else None
        pen = PEN.search(x["obs"])
        publico, autores = F._publico(x.get("autores", ""))
        j = F._novo(m, v, x["gm"], x["gv"], x["data"], "RSSSF", fid, fase=f["fase"], perna=perna, publico=publico,
                    autores=autores, obs_fonte=x["obs"], secao=x["secao"], awd=x.get("awd", False), campo=x.get("campo"),
                    prorrogacao=bool(re.search(r"(?i)\baet\b|extra time", txt)) or bool(pen))
        if pen and x["gm"] == x["gv"]:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        saida.append(j)
    return saida


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    grupos_fase: list[tuple[dict, dict[str, list[dict]]]] = []
    sem_numeros: dict[str, list[tuple[str, bool]]] = {}
    esperados = n_conf = 0
    for o, (f, trecho) in enumerate(_trechos(tp)):
        p = L.pagina(tp, trecho)
        r["ordem_fase"][f["fase"]] = o
        if f["tipo"] == "mata_mata":
            ms = _mata_mata(tp, f, p, fid)
            _corrige(tp, ms)
            r["jogos"] += ms
            continue
        if f["tipo"] == "participantes":
            parts = _participantes(tp, trecho)
            grupos_fase.append((f, {g: [{"pos": None, "clube": c, "nome": c, "jogos": None, "v": None, "e": None,
                                          "d": None, "gp": None, "gc": None, "pontos": None, "obs": "",
                                          "obs_bruta": "Qualified" if q else "", "qualificado": q} for c, q in cs]
                                     for g, cs in parts.items()}))
            r["obs"].append(f"{f['fase'].lower()}: a RSSSF só tem a lista dos clubes de cada grupo (sem resultados nem "
                            "ordem; o \"*\" marca os classificados)")
            continue
        tabs = _tabelas(tp, trecho, p, f["tipo"])
        jogos = F.rsssf_jogos(tp, p, todos=True)
        _penaltis_grupo(tp, jogos)
        _corrige(tp, jogos)
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        for j in jogos:
            gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
            if len(gs) != 1 or None in gs:
                r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            j.update(fase=f["fase"], grupo=gs.pop())
            r["jogos"].append(j)
        for g, t in tabs.items():
            pv = _pv(t, I, tp)
            esp = sum(x["jogos"] or 0 for x in t) // 2
            js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == g]
            esperados += esp
            n_conf += min(len(js), esp)
            if len(js) > esp:
                r["difs"].append(f"{f['fase']} {g}: {len(js)} jogos para {esp} esperados")
            if pv and js and len(js) >= esp:
                calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
                for x in t:
                    cc = calc.get(x["clube"], {})
                    pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                           "gols_pro": x["gp"], "gols_contra": x["gc"]}
                    if any(cc.get(k) != v for k, v in pub.items()):
                        r["difs"].append(f"tabela, {f['fase']} {g}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
            elif js and len(js) < esp:
                r["obs"].append(f"{f['fase'].lower()}{', ' + g.lower() if g else ''}: {len(js)} dos {esp} jogos na RSSSF")
            elif not js and esp:
                r["obs"].append(f"{f['fase'].lower()}{', ' + g.lower() if g else ''}: só a tabela (a RSSSF não tem os jogos)")
        grupos_fase.append((f, tabs))
    # as tabelas dos grupos da RSSSF x as do artigo da temporada na Wikipédia (a do mesmo conjunto de clubes)
    wts = [w for w in W.tabelas(tp)] if tp in W.ARTIGO else []
    vistos = 0
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            if not t or t[0]["jogos"] is None:
                continue
            w = next((w for w in wts if {x["clube"] for x in w} == {x["clube"] for x in t}), None)
            if w is None:
                continue
            vistos += 1
            wd = {x["clube"]: x for x in w}
            for x in t:
                y = wd[x["clube"]]
                if (y["jogos"], y["v"], y["e"], y["d"], y["gp"], y["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                    r["difs"].append(f"tabela RSSSF x Wikipédia, {f['fase']}{' ' + g if g else ''}, {x['clube']}: "
                                     f"{x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                     f"{y['jogos']} {y['v']}-{y['e']}-{y['d']} {y['gp']}-{y['gc']}")
    if vistos:
        r["conf"]["tabelas da Wikipédia"] = (vistos, sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x Wik")))
    r["esperados"], r["n_conf"] = esperados, n_conf
    r["esperados_total"] = esperados + sum(1 for j in r["jogos"] if j["fase"] in (SF, TL, FI))
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, r, I)
    r["n"] = len(r["clf"])
    # os pontos por vitória da primeira fase com tabela (1993/94: 2 na primeira fase e 3 na fase final)
    r["pv"] = next((_pv(t, I, tp) for _, tabs in grupos_fase for t in tabs.values()
                    if t and t[0]["v"] is not None and _pv(t, I, tp)), None) or I.PONTOS_VITORIA.get(tp)
    r["fases"] = fases(tp, grupos_fase, r["jogos"])
    r["formato"] = formato(tp, r, grupos_fase)
    return r


def _corrige(tp: str, jogos: list[dict]) -> None:
    """explicacoes.RSSSF_CORRIGE: o placar, os pênaltis e a data com prova; a ordem e o id seguem a data de antes
    ("data_ordem"); o jogo que faltava vai para o fim da temporada ("_fim")."""
    for j in jogos:
        c = RSSSF_CORRIGE.get((tp, j["mandante"], j["visitante"], j["data"]))
        if not c:
            continue
        if "data" in c:
            j["data_ordem"], j["data"] = j["data"], c["data"]
        for k in ("gm", "gv", "pm", "pv", "prorrogacao"):
            if k in c:
                j[k] = c[k]
        if c.get("fim"):
            j["_fim"] = 1
        j["obs"].append(("jogo incluído (2º parecer da revisão): " if c.get("fim") else "corrigido: ") + c["motivo"])


def _pv(t: list[dict], I, tp: str) -> int | None:
    """Pontos por vitória da tabela: o valor que fecha todas as linhas (nos grupos de 4, 2V+E pode fechar a maioria das
    linhas de uma tabela de 3 pontos: 2006, Persekabpas 2-1-0 e 7 pontos); senão, o do importar."""
    linhas = [x for x in t if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (3, 2):
        if linhas and any(x["v"] for x in linhas) and all(x["pontos"] == pv * x["v"] + x["e"] for x in linhas):
            return pv
    return I.pontos_vitoria(t) or I.PONTOS_VITORIA.get(tp)


def _penaltis_grupo(tp: str, jogos: list[dict]) -> None:
    """Empate decidido nos pênaltis num jogo de grupo ("[aet, 4-2 pen]"): pm/pv."""
    for j in jogos:
        m = PEN.search(j.get("obs_fonte") or "")
        if m and j["gm"] == j["gv"]:
            j["pm"], j["pv"] = int(m.group(1)), int(m.group(2))


def _vencedor_serie(js: list[dict], I) -> tuple[str, str] | None:
    if not js:
        return None
    a, b = js[0]["mandante"], js[0]["visitante"]
    if len(js) == 1:
        v = I.vencedor(js[0])
        return (v, b if v == a else a) if v else None
    ga = sum(j["gm"] if j["mandante"] == a else j["gv"] for j in js)
    gb = sum(j["gv"] if j["mandante"] == a else j["gm"] for j in js)
    if ga != gb:
        return (a, b) if ga > gb else (b, a)
    ult = js[-1]
    if ult["pm"] is not None:
        v = ult["mandante"] if ult["pm"] > ult["pv"] else ult["visitante"]
        return v, b if v == a else a
    return None


# as temporadas que ficam com a ordem antiga (a posição no grupo antes dos pontos): 1997/98, interrompida (sem campeão,
# uma fase só: as tabelas dos três grupos no momento da parada, com números de jogos diferentes)
ORDEM_ANTIGA: set = {"1997/98"}


def _desistente(x: dict, t: list[dict]) -> bool:
    """Quem saiu no meio da fase: sem posição na tabela ou com menos de 3/4 dos jogos do que mais jogou no grupo."""
    mx = max((y["jogos"] or 0) for y in t)
    return x["pos"] is None or (x["jogos"] is not None and mx > 0 and x["jogos"] < 0.75 * mx)


def _chave(x: dict, por_jogo: bool) -> tuple:
    j = x["jogos"]
    if not por_jogo:
        return x["pontos"], x["gp"] - x["gc"], x["gp"]
    return (x["pontos"] / j, (x["gp"] - x["gc"]) / j, x["gp"] / j) if j else (-1.0, -99.0, -99.0)


def _ordem_eliminados(grupos: list[tuple[list[dict], list[dict]]], antiga: bool = False,
                      campanha: dict | None = None) -> tuple[list[dict], str]:
    """A ordem dos eliminados na mesma fase (D-02, D-247, D-263, D-268, D-295; cópia do coleta/vie-1/parte2.py). grupos:
    (a tabela inteira do grupo, as linhas dos clubes a ordenar). Com "campanha" (clube -> os números de todos os jogos da
    edição, _campanha; sem isento, D-295): pelos pontos da campanha toda (por jogo quando eles têm números de jogos
    diferentes, de grupos de tamanhos diferentes), depois o saldo e os gols pró (por jogo também); a ordem da tabela do
    grupo (a posição, e o grupo de cima) só desempata, e vem antes do saldo no empate de dois clubes do mesmo grupo com os
    mesmos pontos da fase (a tabela traz o critério oficial: 1993/94, Barito Putera 5º e Arema 6º com 27). Sem "campanha" (com isento, D-268, ou a fase de liga de tabela
    única, D-02 A): pelos pontos da fase, o saldo e os gols pró; no mesmo grupo, a ordem da tabela (a posição). Quem saiu
    no meio da fase (_desistente) fica abaixo dos que a jogaram toda. Sem os números (só a ordem), ou em ORDEM_ANTIGA: pela
    posição no grupo, como antes. Devolve as linhas e o critério ("campanha", "campanha por jogo", "pontos", "pontos por
    jogo" ou "posição")."""
    linhas = [x for _, ls in grupos for x in ls]
    if not linhas:
        return [], ""
    if antiga or any(x[k] is None for x in linhas for k in ("pontos", "jogos", "gp", "gc")) or \
            (campanha is not None and any(campanha.get(x["clube"]) is None for x in linhas)):
        return sorted(linhas, key=lambda x: (x["pos"] or 99, -(x["pontos"] or 0), -((x["gp"] or 0) - (x["gc"] or 0)),
                                             -(x["gp"] or 0))), "posição"
    if campanha is not None:   # D-295: a campanha toda; a posição no grupo (e o grupo de cima) só desempata
        # por jogo só quando vêm de grupos de tamanhos diferentes (D-263, RC5-673), não pelo número de jogos
        tam = lambda xs: len({len(grupos[i][0]) for i, _ in xs}) > 1

        def ordenar(xs: list[tuple[int, dict]]) -> list[dict]:
            pj = tam(xs)

            def cmp(a: tuple[int, dict], b: tuple[int, dict]) -> int:
                ka, kb = _chave(campanha[a[1]["clube"]], pj), _chave(campanha[b[1]["clube"]], pj)
                if ka[0] != kb[0]:
                    return -1 if ka[0] > kb[0] else 1
                pa = a[1]["pos"] if a[1]["pos"] is not None else 99
                pb = b[1]["pos"] if b[1]["pos"] is not None else 99
                # D-295 (RC5-674): com os mesmos pontos, o saldo e os gols pró da campanha, também no mesmo grupo; a
                # posição no grupo só quando a campanha empata em tudo
                if ka != kb:
                    return -1 if ka > kb else 1
                return -1 if (pa, a[0]) < (pb, b[0]) else 1 if (pa, a[0]) > (pb, b[0]) else 0
            return [x for _, x in sorted(xs, key=cmp_to_key(cmp))]
        cheios = [(i, x) for i, (t, ls) in enumerate(grupos) for x in ls if not _desistente(x, t)]
        sairam = [(i, x) for i, (t, ls) in enumerate(grupos) for x in ls if _desistente(x, t)]
        pj = tam(cheios)
        return ordenar(cheios) + ordenar(sairam), "campanha por jogo" if pj else "campanha"
    por_jogo = len({len(t) for t, ls in grupos if ls}) > 1

    def juntar(filas: list[list[dict]]) -> list[dict]:
        filas = [list(f) for f in filas if f]
        saida = []
        while filas:   # a cabeça de cada grupo; no empate, o grupo de cima
            k = max(range(len(filas)), key=lambda i: (_chave(filas[i][0], por_jogo), -i))
            saida.append(filas[k].pop(0))
            if not filas[k]:
                filas.pop(k)
        return saida

    na_ordem = [(t, sorted(ls, key=lambda x: x["pos"] if x["pos"] is not None else 99)) for t, ls in grupos]
    cheios = juntar([[x for x in ls if not _desistente(x, t)] for t, ls in na_ordem])
    sairam = juntar([[x for x in ls if _desistente(x, t)] for t, ls in na_ordem])
    return cheios + sairam, "pontos por jogo" if por_jogo else "pontos"


def _campanha(tp: str, grupos_fase: list, jogos: list[dict], I) -> tuple[dict, dict]:
    """D-295 (D-02 A): os números da campanha toda de cada clube (as tabelas das fases de grupos somadas e os jogos do
    mata-mata: a vitória vale os pontos por vitória da edição, o empate 1, a decisão nos pênaltis fica empate) e as fases
    que ele jogou (para ver o isento: quem não jogou as mesmas fases dos outros, D-268). Sem os números de alguma fase, o
    clube fica sem campanha (None)."""
    camp: dict = {}
    fases_de: dict = defaultdict(set)
    nomes_grupos = {f["fase"] for f, _ in grupos_fase}
    pv = next((_pv(t, I, tp) for _, tabs in reversed(grupos_fase) for t in tabs.values()
               if t and t[0]["v"] is not None and _pv(t, I, tp)), None) or I.PONTOS_VITORIA.get(tp) or 3
    for f, tabs in grupos_fase:
        for t in tabs.values():
            for x in t:
                fases_de[x["clube"]].add(f["fase"])
                if any(x[k] is None for k in ("jogos", "pontos", "gp", "gc")) or \
                        (x["clube"] in camp and camp[x["clube"]] is None):
                    camp[x["clube"]] = None
                    continue
                c = camp.setdefault(x["clube"], {"jogos": 0, "pontos": 0, "gp": 0, "gc": 0})
                for k in ("jogos", "pontos", "gp", "gc"):
                    c[k] += x[k]
    for j in jogos:
        if j["fase"] in nomes_grupos or j["gm"] is None or j["gv"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            fases_de[c].add(j["fase"])
            if c in camp and camp[c] is None:
                continue
            x = camp.setdefault(c, {"jogos": 0, "pontos": 0, "gp": 0, "gc": 0})
            x["jogos"] += 1
            x["gp"] += gp
            x["gc"] += gc
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return camp, fases_de


def _sem_isento(clubes: list[str], fases_de: dict) -> bool:
    """D-295: os clubes jogaram as mesmas fases (ninguém isento)."""
    return len({frozenset(fases_de.get(c, ())) for c in clubes}) <= 1


def classificacao(tp: str, of: dict, grupos_fase: list, r: dict, I) -> tuple[list, list]:
    camp = of["campeao"]
    jogos = r["jogos"]
    topo, notas = [], {}

    def series(fase: str) -> list[list[dict]]:
        por = defaultdict(list)
        for j in jogos:
            if j["fase"] == fase:
                por[frozenset((j["mandante"], j["visitante"]))].append(j)
        return list(por.values())

    for fase, nomes in ((FI, ("campeão", "vice")), (TL, ("3º lugar", "4º lugar"))):
        for s in series(fase):
            res = _vencedor_serie(s, I)
            if res:
                for c, nome in zip(res, nomes):
                    if c not in topo:
                        topo.append(c)
                        notas[c] = nome
    perdedores = [res[1] for s in series(SF) for res in [_vencedor_serie(s, I)] if res and res[1] not in topo]
    if camp and topo and topo[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
    pub, linha_de = [], defaultdict(list)
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            for x in t:
                if x["jogos"] is not None:
                    pub.append({"fase": f["fase"], "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"],
                                "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                                "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                                "fonte": f"RSSSF ({L.ARQUIVO[tp][:-5]}: {f['fase']}{', ' + g if g else ''})"})
                linha_de[x["clube"]].append((f, t, x))
    # a campanha toda de cada clube (D-295): sem isento, a ordem dos eliminados na mesma fase; com isento, a última fase
    # de liga que todos jogaram (D-268; no mata-mata, D-292)
    campanha, fases_de = _campanha(tp, grupos_fase, jogos, I)
    com_isento = []
    # os semifinalistas sem a disputa do 3º lugar: pela campanha toda (D-295; com isento, pela última fase de liga que
    # todos jogaram, D-268)
    if len(perdedores) > 1:
        sem = _sem_isento(perdedores, fases_de)
        if not sem:
            com_isento.append("semifinalistas")
        for f, tabs in reversed(grupos_fase):
            de = {x["clube"] for t in tabs.values() for x in t}
            if f["tipo"] != "participantes" and all(c in de for c in perdedores):
                ls, _ = _ordem_eliminados([(t, [x for x in t if x["clube"] in perdedores]) for t in tabs.values()],
                                          antiga=tp in ORDEM_ANTIGA, campanha=campanha if sem else None)
                perdedores = [x["clube"] for x in ls]
                break
    # RC5-645 (02/01/2027): a conta da ordem na linha dos semifinalistas (como a kuw-1): a campanha toda, com a semifinal
    conta = {}
    if len(perdedores) > 1 and _sem_isento(perdedores, fases_de) and all(campanha.get(c) for c in perdedores):
        pj = len({campanha[c]["jogos"] for c in perdedores}) > 1
        for c in perdedores:
            x = campanha[c]
            sf = []
            for j in jogos:
                if j["fase"] == SF and c in (j["mandante"], j["visitante"]) and j["gm"] is not None:
                    a, b = (j["gm"], j["gv"]) if j["mandante"] == c else (j["gv"], j["gm"])
                    pa, pb = (j["pm"], j["pv"]) if j["mandante"] == c else (j["pv"], j["pm"])
                    sf.append(f"{a}-{b}" + (f", {pa}-{pb} nos pênaltis" if pa is not None else ""))
            conta[c] = (f"; na ordem, a campanha: {x['pontos']} pontos em {x['jogos']} jogos" +
                        (f" ({x['pontos'] / x['jogos']:.3f} por jogo)".replace(".", ",") if pj else "") +
                        f", saldo {x['gp'] - x['gc']:+d}" + (f", com a semifinal ({'; '.join(sf)})" if sf else ""))
    for c in perdedores:
        topo.append(c)
        notas[c] = "semifinalista" + conta.get(c, "")
    ordem, pela_posicao, sem_resultados = list(topo), [], []
    for f, tabs in reversed(grupos_fase):
        crit_f = ""
        if f["tipo"] == "participantes":   # sem a ordem: os classificados primeiro, na ordem da lista
            sem_resultados.insert(0, f["fase"].lower())
            resto = [x for t in tabs.values() for x in t if x["clube"] not in ordem]
            resto.sort(key=lambda x: not x.get("qualificado"))
        else:
            # a fase de liga de tabela única fica na ordem da tabela (D-02 A); as fases de grupos, pela campanha toda
            # (D-295), ou pelos pontos da fase quando há isento (D-268)
            fora = [x["clube"] for t in tabs.values() for x in t if x["clube"] not in ordem]
            sem = f["tipo"] != "liga" and _sem_isento(fora, fases_de)
            if f["tipo"] != "liga" and not sem and len(fora) > 1:
                com_isento.append(f["fase"].lower())
            resto, crit_f = _ordem_eliminados([(t, [x for x in t if x["clube"] not in ordem]) for t in tabs.values()],
                                              antiga=tp in ORDEM_ANTIGA, campanha=campanha if sem else None)
            if crit_f == "posição" and tp not in ORDEM_ANTIGA:
                pela_posicao.insert(0, f["fase"].lower())
        for x in resto:
            ordem.append(x["clube"])
            g, t = next(((g, t) for g, t in tabs.items() if x in t), ("", []))
            nota = f"{f['fase'].lower()}" + (f", {g.lower()}" if g and f["tipo"] != "liga" else "") +                 (f", {x['pos']}º" if x["pos"] else "")
            if crit_f in ("pontos", "pontos por jogo", "campanha", "campanha por jogo") and _desistente(x, t):
                nota += (f"; jogou {x['jogos']} dos {max(y['jogos'] or 0 for y in t)} jogos da fase (saiu no meio): abaixo "
                         "dos que jogaram a fase toda")
            notas.setdefault(x["clube"], nota)
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = [(f, t, x) for f, t, x in linha_de.get(c, []) if x["jogos"] is not None]
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls and all(x[k] is not None for _, _, x in ls) else None
        ajuste = 0
        for _, t, x in ls:
            pv = _pv(t, I, tp)
            if pv and x["v"] is not None and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição ou bônus)")
        caiu = (c in REBAIXADOS.get(tp, {}) or any(re.search(r"(?i)relegated|demot", x.get("obs_bruta") or x.get("obs") or "")
                                                   for _, _, x in ls)) and c not in NAO_REBAIXADO.get(tp, {})
        nota_reb = REBAIXADOS.get(tp, {}).get(c) or NAO_REBAIXADO.get(tp, {}).get(c)
        if nota_reb:
            notas[c] = "; ".join(x for x in (notas.get(c, ""), nota_reb) if x)
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (fases de grupos somadas; a ordem pelo mata-mata e pela fase alcançada)",
                    "observacao": notas.get(c, "")})
    fases_mm = {j["fase"] for j in jogos}
    if FI in fases_mm:
        txt = "campeão e vice pela final, " + ("3º e 4º pela disputa do 3º lugar, " if TL in fases_mm else "") + \
              ("os semifinalistas, " if SF in fases_mm and TL not in fases_mm else "") + "depois cada fase"
    else:
        txt = "cada fase"
    crit = ("pela posição no grupo e pelos pontos" if tp in ORDEM_ANTIGA else
            "entre os eliminados na mesma fase" + (" e entre os semifinalistas" if SF in fases_mm and TL not in fases_mm
                                                   else "") +
            ", pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm "
            "de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu "
            "meio da fase fica abaixo dos que a jogaram toda" +
            ("; a fase de liga de tabela única, na ordem da tabela" if any(f["tipo"] == "liga" for f, _ in grupos_fase)
             else "") + ")" +
            (f"; com isento ({', '.join(com_isento)}): pelos pontos da última fase que todos jogaram (D-268)"
             if com_isento else "") +
            (f"; sem os números da fase ({', '.join(pela_posicao)}): pela posição no grupo" if pela_posicao else "") +
            (f"; sem os resultados da fase ({', '.join(sem_resultados)}): os classificados primeiro, na ordem da lista "
             "da página" if sem_resultados else ""))
    r["obs"].append(f"classificação: {txt}, da última para a primeira, {crit}" +
                    ("; os números somam as tabelas das fases de grupos (sem o mata-mata)" if len(grupos_fase) > 1 or FI in fases_mm
                     else ""))
    return clf, pub


def fases(tp: str, grupos_fase: list, jogos: list) -> list[tuple]:
    saida = []
    tabs_de = {f["fase"]: (f, tabs) for f, tabs in grupos_fase}
    for f in FASES[tp]:
        if f["fase"] in tabs_de:
            _, tabs = tabs_de[f["fase"]]
            ng = len(tabs)
            saida.append((f["fase"], "liga" if f["tipo"] == "liga" else "grupos", "pontos_corridos",
                          "" if f["tipo"] == "liga" else ng))
        else:
            js = [j for j in jogos if j["fase"] == f["fase"]]
            if js:
                saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


def formato(tp: str, r: dict, grupos_fase: list) -> str:
    partes = []
    for f in FASES[tp]:
        g = next((t for ff, t in grupos_fase if ff["fase"] == f["fase"]), None)
        if g is not None:
            ng = len(g)
            partes.append(f"{f['fase'].lower()}" + ("" if f["tipo"] == "liga" or ng == 1 else f" ({ng} grupos)"))
        elif any(j["fase"] == f["fase"] for j in r["jogos"]):
            partes.append(f["fase"].lower())
    return ", ".join(partes) + (" (interrompida)" if r["of"].get("sem_campeao") else "")
