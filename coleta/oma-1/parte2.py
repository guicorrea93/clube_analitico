"""Temporadas da liga omanita em fases, pela página da RSSSF: só 1985/86 (a "Super League" em dois grupos de 5, ida e
volta, e o "Championship Playoff" com os dois primeiros de cada grupo, em turno único; a página só tem as tabelas, sem
os jogos). Cópia simplificada do coleta/jor-1/parte2.py (o mesmo mecanismo; sem o mata-mata, que Omã não teve).

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos" ou "liga") e o trecho da página (do título
"ini" até o título "fim"). O trecho é lido com ler_rsssf.pagina(tp, trecho). Classificação: a última fase pela posição,
depois as outras, da última para a primeira (regra da D-263, de 30/12/2026: entre os eliminados na mesma fase, pelos
pontos dela, por jogo quando vêm de grupos de tamanhos diferentes, D-247, o saldo e os gols pró; no mesmo grupo, a ordem
da tabela: _ordem_eliminados, cópia do coleta/vie-1/parte2.py); os números somam as tabelas das fases. D-295 (RC5-597,
02/01/2027): sem isento vale a campanha toda, que em 1985/86 é a própria primeira fase (os eliminados nela só a jogaram;
ninguém foi isento): a ordem não muda.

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


def _desistente(x: dict, t: list[dict]) -> bool:
    """Quem saiu no meio da fase: sem posição na tabela ou com menos de 3/4 dos jogos do que mais jogou no grupo."""
    mx = max((y["jogos"] or 0) for y in t)
    return x["pos"] is None or (x["jogos"] is not None and mx > 0 and x["jogos"] < 0.75 * mx)


def _chave(x: dict, por_jogo: bool) -> tuple:
    j = x["jogos"]
    if not por_jogo:
        return x["pontos"], x["gp"] - x["gc"], x["gp"]
    return (x["pontos"] / j, (x["gp"] - x["gc"]) / j, x["gp"] / j) if j else (-1.0, -99.0, -99.0)


def _ordem_eliminados(grupos: list[tuple[list[dict], list[dict]]], antiga: bool = False) -> tuple[list[dict], str]:
    """A ordem dos eliminados na mesma fase (D-02, D-247, D-263, D-268; cópia do coleta/vie-1/parte2.py). grupos: (a
    tabela inteira do grupo, as linhas dos clubes a ordenar). Pelos pontos da fase (por jogo quando eles vêm de grupos de
    tamanhos diferentes), depois o saldo e os gols pró (por jogo também); no mesmo grupo, a ordem da tabela (a posição);
    quem saiu no meio da fase (_desistente) fica abaixo dos que a jogaram toda. Sem os números (só a ordem), ou com
    antiga: pela posição no grupo, como antes. Devolve as linhas e o critério ("pontos", "pontos por jogo" ou
    "posição")."""
    linhas = [x for _, ls in grupos for x in ls]
    if not linhas:
        return [], ""
    if antiga or any(x[k] is None for x in linhas for k in ("pontos", "jogos", "gp", "gc")):
        return sorted(linhas, key=lambda x: (x["pos"] or 99, -(x["pontos"] or 0), -((x["gp"] or 0) - (x["gc"] or 0)),
                                             -(x["gp"] or 0))), "posição"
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
        resto, crit_f = _ordem_eliminados([(t, [x for x in t if x["clube"] not in ordem]) for t in tabs.values()])
        for x in resto:
            ordem.append(x["clube"])
            nota = f"{f['fase'].lower()}" + (f", {x['pos']}º no grupo" if x["pos"] and f["tipo"] == "grupos" else "")
            t = next(t for t in tabs.values() if x in t)
            if crit_f != "posição" and _desistente(x, t):
                nota += (f"; jogou {x['jogos']} dos {max(y['jogos'] or 0 for y in t)} jogos da fase (saiu no meio): abaixo dos "
                         "que jogaram a fase toda")
            notas.setdefault(x["clube"], nota)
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
    r["obs"].append("classificação: o grupo do título, depois a primeira fase; entre os eliminados na mesma fase, pelos "
                    "pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo "
                    "grupo, a ordem da tabela); os números somam as tabelas das duas fases")
    return clf, pub
