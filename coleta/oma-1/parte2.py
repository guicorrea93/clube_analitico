"""Temporadas da liga omanita em fases, pela página da RSSSF: só 1985/86 (a "Super League" em dois grupos de 5, ida e
volta, e o "Championship Playoff" com os dois primeiros de cada grupo, em turno único; a página só tem as tabelas, sem
os jogos). Cópia simplificada do coleta/jor-1/parte2.py (o mesmo mecanismo; sem o mata-mata, que Omã não teve).

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos" ou "liga") e o trecho da página (do título
"ini" até o título "fim"). O trecho é lido com ler_rsssf.pagina(tp, trecho). Classificação: a última fase pela posição,
depois as outras, da última para a primeira, pela posição no grupo e pelos pontos; os números somam as tabelas das
fases.

Uso: chamado pelo importar.py (edicao(of, I), com I o módulo do importar).
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402

FASES: dict[str, list[dict]] = {
    "1985/86": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group A", "fim": "Championship Playoff"},
        {"fase": "Grupo do título", "tipo": "liga", "ini": "Championship Playoff", "fim": "Division One Championship Playoff"},
    ],
}
# o título do grupo, na coluna 0 ("Group A")
GRUPO = re.compile(r"^Group\s+(\w+)\b")


def _grupo(linha: str) -> str | None:
    if linha[:1].isspace():
        return None
    m = GRUPO.match(linha)
    return f"Grupo {m.group(1)}" if m else None


def _trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in FASES[tp]:
        i = next(k for k in range(de, len(linhas)) if linhas[k].strip().startswith(f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if linhas[k].strip().startswith(f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict, tipo: str) -> dict[str, list[dict]]:
    """grupo -> a tabela do grupo no trecho."""
    cab, g = {}, ""
    for k, l in enumerate(trecho, 1):
        x = _grupo(l)
        if x:
            g = x
        cab[k] = g
    blocos: dict[str, list[dict]] = defaultdict(list)
    for x in p["tabelas"]:
        blocos[cab[x["_linha"]] if tipo == "grupos" else ""].append(x)
    return {g: F._com_clube(t, tp) for g, t in blocos.items()}


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    grupos_fase: list[tuple[dict, dict[str, list[dict]]]] = []
    for o, (f, trecho) in enumerate(_trechos(tp)):
        r["ordem_fase"][f["fase"]] = o
        p = L.pagina(tp, trecho)
        grupos_fase.append((f, _tabelas(tp, trecho, p, f["tipo"])))
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, r, I)
    r["n"] = len(r["clf"])
    r["pv"] = next((I.pontos_vitoria(t) for _, tabs in reversed(grupos_fase) for t in tabs.values() if I.pontos_vitoria(t)), None)
    r["fases"] = [(f["fase"], "liga" if f["tipo"] == "liga" else "grupos", "pontos_corridos",
                   "" if f["tipo"] == "liga" else len(tabs)) for f, tabs in grupos_fase]
    r["formato"] = ", ".join(f["fase"].lower() + ("" if f["tipo"] == "liga" else f" ({len(tabs)} grupos)")
                             for f, tabs in grupos_fase) + " (sem jogos: só as tabelas)"
    return r


def classificacao(tp: str, of: dict, grupos_fase: list, r: dict, I) -> tuple[list, list]:
    camp = of["campeao"]
    pub, linha_de = [], defaultdict(list)
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            for x in t:
                pub.append({"fase": f["fase"], "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                            "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                            "fonte": f"RSSSF ({L.ARQUIVO[tp][:-5]}: {f['fase']}{', ' + g if g else ''})"})
                linha_de[x["clube"]].append((f, t, x))
    ordem, notas = [], {}
    for f, tabs in reversed(grupos_fase):
        resto = [x for t in tabs.values() for x in t if x["clube"] not in ordem]
        resto.sort(key=lambda x: (x["pos"] or 99, -(x["pontos"] or 0), -((x["gp"] or 0) - (x["gc"] or 0)), -(x["gp"] or 0)))
        for x in resto:
            ordem.append(x["clube"])
            notas.setdefault(x["clube"], f"{f['fase'].lower()}" + (f", {x['pos']}º no grupo" if x["pos"] and f["tipo"] == "grupos" else ""))
    if camp and ordem and ordem[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({ordem[0]})")
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls and all(x[k] is not None for _, _, x in ls) else None
        ajuste = 0
        for _, t, x in ls:
            pv = I.pontos_vitoria(t)
            if pv and x["v"] is not None and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição ou bônus)")
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "",
                    "fonte": "RSSSF (as fases somadas; a ordem pelo grupo do título e pela fase alcançada)",
                    "observacao": notas.get(c, "")})
    r["obs"].append("classificação: o grupo do título, depois a primeira fase, pela posição no grupo e pelos pontos; os "
                    "números somam as tabelas das duas fases")
    return clf, pub
