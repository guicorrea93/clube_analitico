"""Temporadas da liga do Quirguistão em fases, pela página da RSSSF (o mesmo mecanismo do coleta/tkm-1/parte2.py, com os
grupos de cada fase e os pontos acumulados de 2013 e 2014):
- 1995: a primeira fase em duas zonas de 8 (A e B, cada uma com a tabela de confrontos) e a segunda fase, com os 8
  classificados (tabela de confrontos, sem os pontos da primeira);
- 1998: a primeira fase em duas zonas (A, o Norte, com 8 clubes e o Dordoy-Zhashtyk-SKIF, que desistiu e teve os jogos
  anulados; B, o Sul, com 12) e a fase final dos 4 primeiros de cada zona, sem os pontos da primeira;
- 2003: a primeira fase em duas zonas (Norte, 11 clubes; Sul, 7, sem o Doma Ata, que desistiu na 3ª rodada) e o grupo
  final ("Final Group (SuperLeague)") dos 4 primeiros de cada zona, sem os pontos da primeira;
- 2006: a primeira fase em dois grupos (A, 5 clubes em 4 turnos; B, 6 em 2) e a fase final dos 3 primeiros de cada
  grupo (o Shakhtyor desistiu antes dela), com o jogo de ouro do título (Dordoy-Dinamo 1-0 Abdish-Ata);
- 2009: a fase regular (9 clubes) e o grupo do título dos 4 primeiros ("Championship Playoff", sem os pontos), com o
  jogo de ouro (Dordoy-Dinamo x Abdish-Ata);
- 2013 e 2014: a primeira fase (8 clubes) e os grupos do título ("Super League") e do rebaixamento ("Relegation
  Playoff"), com os números da primeira fase somados nas tabelas ("teams retain record first stage").
A classificação: a última fase primeiro, pela posição no grupo, e depois os eliminados nas fases de antes; os números
somam as tabelas das fases (em 2013 e 2014, a tabela final do grupo, que já soma).

Cada temporada tem em FASES as suas fases, na ordem: o nome, os grupos (nome, título do começo e título do fim, os dois
pela linha inteira) e "acumulada" (a tabela do grupo soma a fase de antes). O trecho é lido com ler_rsssf.pagina(tp,
trecho).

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
from explicacoes import notas_clube  # noqa: E402

_FIM = r"(?i)^(topscorers:?|top scorers:?|cup( final:?)?|kyrgyzstan cup \d{4}|cup \d{4}|after the season.*|promotion.*)$"
FASES: dict[str, list[dict]] = {
    "1995": [
        {"fase": "Primeira fase", "grupos": [("Zona A", r"Zone A", r"Zone B"),
                                             ("Zona B", r"Zone B", r"Second Stage Final Standings")]},
        {"fase": "Segunda fase", "grupos": [("", r"Second Stage Final Standings", _FIM)]},
    ],
    "1998": [
        {"fase": "Primeira fase", "grupos": [("Zona Norte", r"Zone A \(North\)", r"Zone B \(South\)"),
                                             ("Zona Sul", r"Zone B \(South\)", r"Final Stage")]},
        {"fase": "Fase final", "grupos": [("", r"Final Stage", _FIM)]},
    ],
    "2003": [
        {"fase": "Primeira fase", "grupos": [("Zona Norte", r"NB: Top 4 teams from each Zone.*", r"Zone South"),
                                             ("Zona Sul", r"Zone South", r"Final Group \(SuperLeague\)")]},
        {"fase": "Fase final", "grupos": [("", r"Final Group \(SuperLeague\)", _FIM)]},
    ],
    "2006": [
        {"fase": "Primeira fase", "grupos": [("Grupo A", r"Group A", r"Group B"), ("Grupo B", r"Group B", r"Final Stage")]},
        {"fase": "Fase final", "grupos": [("", r"Final Stage", r"(?i)kyrgyzstan cup \d{4}")]},
    ],
    "2009": [
        {"fase": "Fase regular", "grupos": [("", r"Regular Season", r"Championship Playoff")]},
        {"fase": "Grupo do título", "grupos": [("", r"Championship Playoff", r"Cup 2009")]},
    ],
    "2013": [
        {"fase": "Primeira fase", "grupos": [("", r"First Stage", r"Super League")]},
        {"fase": "Segunda fase", "acumulada": True,
         "grupos": [("Grupo do título", r"Super League", r"Relegation Playoff"),
                    ("Grupo do rebaixamento", r"Relegation Playoff", r"Cup")]},
    ],
    "2014": [
        {"fase": "Primeira fase", "grupos": [("", r"First Stage", r"Super League")]},
        {"fase": "Segunda fase", "acumulada": True,
         "grupos": [("Grupo do título", r"Super League", r"Relegation Playoff"),
                    ("Grupo do rebaixamento", r"Relegation Playoff", r"Cup")]},
    ],
}
GOLDEN = re.compile(r"(?i)golden (game|match)")


def _trechos(tp: str) -> list[tuple[dict, str, list[str]]]:
    """[(fase, grupo, linhas)] na ordem da página."""
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in FASES[tp]:
        for g, ini, fim in f["grupos"]:
            i = next(k for k in range(de, len(linhas)) if re.fullmatch(ini, linhas[k].strip()))
            j = next(k for k in range(i + 1, len(linhas)) if re.fullmatch(fim, linhas[k].strip()))
            saida.append((f, g, linhas[i:j]))
            de = i + 1
    return saida


def _tabela(tp: str, p: dict) -> list[dict]:
    """A tabela do trecho: a de mais jogos (a última no empate: as páginas repetem a tabela no começo e no fim), sem
    linhas repetidas."""
    blocos: list[list[dict]] = []
    for x in p["tabelas"]:
        if not blocos or (x["pos"] or 0) <= (blocos[-1][-1]["pos"] or 0) and not x.get("empatado") and x["pos"] is not None:
            blocos.append([])
        blocos[-1].append(x)
    if not blocos:
        return []
    melhor = max(blocos, key=lambda t: (sum(x["jogos"] for x in t), blocos.index(t)))
    return F._com_clube(melhor, tp)


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    tabs: list[tuple[dict, str, list[dict]]] = []
    esperados = n_conf = 0
    for o, (f, g, trecho) in enumerate(_trechos(tp)):
        p = L.pagina(tp, trecho)
        r["ordem_fase"].setdefault(f["fase"], len(r["ordem_fase"]))
        tab = _tabela(tp, p)
        tabs.append((f, g, tab))
        for j in F.rsssf_jogos(tp, p, todos=True):
            if j["fase"] == "Desempate do título" and not (GOLDEN.search(j["secao"]) or GOLDEN.search(j["bloco"])):
                j["fase"] = "Liga"
            if j["fase"] == "Desempate do título":
                r["ordem_fase"].setdefault("Desempate do título", 99)
            else:
                j.update(fase=f["fase"], grupo=g)
            r["jogos"].append(j)
    pv = next((I.pontos_vitoria(t) for _, _, t in tabs if I.pontos_vitoria(t)), None)
    r["pv"] = pv
    primeira = {}   # clube -> a linha da fase de antes (para a fase acumulada)
    for f, g, tab in tabs:
        js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == g]
        clubes = {x["clube"] for x in tab}
        if f.get("acumulada"):
            esp = sum(x["jogos"] - primeira[x["clube"]]["jogos"] for x in tab) // 2
            # a tabela do grupo soma todos os jogos da primeira fase dos clubes dele (também contra os do outro grupo)
            base = [j for j in r["jogos"] if j["fase"] == FASES[tp][0]["fase"] and (j["mandante"] in clubes or j["visitante"] in clubes)]
            conf = base + js
        else:
            esp = sum(x["jogos"] for x in tab) // 2
            conf = js
        esperados += esp
        n_conf += min(len(js), esp)
        rot = f"{f['fase']}{' (' + g + ')' if g else ''}"
        if len(js) != esp:
            r["obs"].append(f"{rot}: {len(js)} dos {esp} jogos na RSSSF")
        if pv and js and len(js) >= esp:
            calc = I.tabela([dict(j, fase="Liga") for j in conf], pv)
            for x in tab:
                cc = calc.get(x["clube"], {})
                pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                       "gols_pro": x["gp"], "gols_contra": x["gc"]}
                if any(cc.get(k) != v for k, v in pub.items()):
                    r["difs"].append(f"tabela, {rot}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
        for x in tab:
            r["pub"].append({"fase": f["fase"], "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({L.ARQUIVO[tp][:-5]}: {f['fase']}{', ' + g if g else ''})"})
            if not f.get("acumulada"):
                primeira.setdefault(x["clube"], x)
    r["esperados"], r["n_conf"] = esperados, n_conf
    r["esperados_total"] = esperados
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"] = classificacao(tp, of, tabs, r, I)
    r["n"] = len(r["clf"])
    fases_ = []
    for f in FASES[tp]:
        ng = len(f["grupos"])
        fases_.append((f["fase"], "grupos" if ng > 1 else "liga", "pontos_corridos", ng if ng > 1 else ""))
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        fases_.append(("Desempate do título", "mata_mata", "jogo_unico", ""))
    r["fases"] = fases_
    r["formato"] = ", ".join(f["fase"].lower() + (f" ({len(f['grupos'])} grupos)" if len(f["grupos"]) > 1 else "")
                             + (" com os pontos da primeira" if f.get("acumulada") else "") for f in FASES[tp]) + \
        (", com desempate do título" if any(j["fase"] == "Desempate do título" for j in r["jogos"]) else "") + \
        (" (jogos incompletos)" if n_conf < esperados else "")
    return r


def classificacao(tp: str, of: dict, tabs: list, r: dict, I) -> list[dict]:
    """A última fase primeiro, pela posição no grupo (os grupos da mesma fase intercalados pela posição e pelos pontos);
    os números somam as tabelas das fases (a fase acumulada já soma a de antes: fica só ela)."""
    camp = of["campeao"]
    linha_de = defaultdict(list)
    for f, g, tab in tabs:
        for x in tab:
            if f.get("acumulada"):
                linha_de[x["clube"]] = [(f, tab, x)]
            elif not any(ff.get("acumulada") for ff, _, _ in linha_de[x["clube"]]):
                linha_de[x["clube"]].append((f, tab, x))
    ordem, notas = [], {}
    for f in reversed(FASES[tp]):
        resto = [(g, x) for ff, g, tab in tabs if ff is f for x in tab if x["clube"] not in ordem]
        resto.sort(key=lambda gx: (gx[1]["pos"] or 99, -(gx[1]["pontos"] or 0)))
        for g, x in resto:
            ordem.append(x["clube"])
            notas[x["clube"]] = f"{f['fase'].lower()}{', ' + g.lower() if g else ''}"
    if camp and ordem and ordem[0] != camp:
        if camp in ordem[:2] and any(j["fase"] == "Desempate do título" for j in r["jogos"]):
            pass   # o campeão pelo desempate: vai para cima abaixo
        else:
            r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da classificação ({ordem[0]})")
        ordem.remove(camp)
        ordem.insert(0, camp)
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls else None
        ajuste = 0
        for _, t, x in ls:
            pv = I.pontos_vitoria(t)
            if pv and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição ou bônus)")
        caiu = any(re.search(r"(?i)relegat|demot", x.get("obs_bruta") or x.get("obs") or "") and
                   not re.search(r"(?i)playoff", x.get("obs_bruta") or "") for _, _, x in ls)
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (" + ("a tabela final do grupo, que soma as duas fases" if any(f.get("acumulada") for f in FASES[tp])
                                          else "as fases somadas") + "; a ordem pela fase alcançada)",
                    "observacao": "; ".join(n for n in (notas.get(c, ""), *notas_clube(tp, c)) if n)})
    r["obs"].append("classificação: a última fase primeiro (pela posição no grupo), depois os eliminados nas fases de antes; "
                    + ("os números são os da tabela final do grupo (com a primeira fase)" if any(f.get("acumulada") for f in FASES[tp])
                       else "os números somam as fases"))
    return clf
