"""Temporadas da liga do Turcomenistão em fases, pela página da RSSSF (o mesmo mecanismo do coleta/vie-1/parte2.py, com
só o que estas temporadas usam):
- 1993: a primeira fase (10 clubes, "Preliminary Round", de 27/3 a 3/10, com a tabela de confrontos) e a segunda, em dois
  grupos de 5 sem os pontos da primeira ("Championship Playoff", o grupo do título, e "Relegation Playoff", o do
  rebaixamento, de 3/11 a 4/12, cada um com a sua tabela de confrontos); a classificação: o grupo do título (1º a 5º) e o
  do rebaixamento (6º a 10º, como a RSSSF numera), com os números das duas fases somados;
- 1997/98: a fase preliminar ("Prelimary Phase [Top 6 to qualify for Championship]", 10 clubes em 18 rodadas, só com os
  pontos e os 5 jogos da 15ª rodada; o Köpetdag, campeão, e o Nisa entraram direto no campeonato, mas o Nisa aparece
  também na preliminar, "got a wildcard") e o campeonato de outono e primavera ("Fall/Spring championship", 8 clubes em 4
  turnos; a tabela é a de 20 rodadas, a última que a RSSSF tem: "Final table unavailable"); a classificação: os 8 do
  campeonato pela tabela dele e depois os 3 eliminados na preliminar, sem números.

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos" ou "liga") e o trecho da página (do título
"ini" até o título "fim"). O trecho é lido com ler_rsssf.pagina(tp, trecho).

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
from explicacoes import TABELA_FINAL, notas_clube  # noqa: E402

FASES: dict[str, list[dict]] = {
    "1993": [
        {"fase": "Primeira fase", "tipo": "liga", "ini": "Preliminary Round", "fim": "Championship Playoff"},
        {"fase": "Segunda fase", "tipo": "grupos", "ini": "Championship Playoff", "fim": "Top scorers"},
    ],
    "1997/98": [
        {"fase": "Fase preliminar", "tipo": "liga", "ini": "Prelimary Phase", "fim": "Fall/Spring championship",
         "so_pontos": True},
        {"fase": "Campeonato", "tipo": "liga", "ini": "Fall/Spring championship", "fim": "Top Scorers"},
    ],
}
# o título de cada grupo da segunda fase, na coluna 0
GRUPOS = {"Championship Playoff": "Grupo do título", "Relegation Playoff": "Grupo do rebaixamento"}
# a tabela só com os pontos (" 1.Dagdam                  40")
SO_PONTOS = re.compile(rf"^\s*(\d+)\.\s*({L.NOME_T})\s+(\d+)\s*(\[.*)?$")


def _trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in FASES[tp]:
        i = next(k for k in range(de, len(linhas)) if linhas[k].strip().startswith(f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if linhas[k].strip().startswith(f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i + 1
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict, f: dict) -> dict[str, list[dict]]:
    """grupo -> a tabela do grupo no trecho (a primeira: a de 1997/98 vem repetida no fim, igual)."""
    if f.get("so_pontos"):
        t = []
        for l in trecho:
            m = SO_PONTOS.match(l)
            if m:
                t.append({"pos": int(m.group(1)), "nome": m.group(2).strip(), "jogos": None, "v": None, "e": None,
                          "d": None, "gp": None, "gc": None, "pontos": int(m.group(3)), "obs": (m.group(4) or "").strip(" []"),
                          "secao": f["fase"]})
        return {"": [dict(x, clube=F._c(x["nome"], tp), obs_bruta=x["obs"]) for x in t]}
    cab, g = {}, ""
    for k, l in enumerate(trecho, 1):
        if l.strip() in GRUPOS and not l[:1].isspace():
            g = GRUPOS[l.strip()]
        cab[k] = g
    saida: dict[str, list[dict]] = {}
    for x in p["tabelas"]:
        gr = cab[x["_linha"]] if f["tipo"] == "grupos" else ""
        t = saida.setdefault(gr, [])
        if any(y["nome"] == x["nome"] for y in t):   # a tabela repetida no fim
            continue
        t.append(x)
    return {gr: F._com_clube(t, tp) for gr, t in saida.items()}


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    grupos_fase: list[tuple[dict, dict[str, list[dict]]]] = []
    esperados = n_conf = 0
    for o, (f, trecho) in enumerate(_trechos(tp)):
        p = L.pagina(tp, trecho)
        r["ordem_fase"][f["fase"]] = o
        tabs = _tabelas(tp, trecho, p, f)
        jogos = F.rsssf_jogos(tp, p, todos=True)
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        for j in jogos:
            gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
            if len(gs) != 1 or None in gs:
                r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            j.update(fase=f["fase"], grupo=gs.pop())
            r["jogos"].append(j)
        for g, t in tabs.items():   # conferência de cada grupo: a tabela calculada dos jogos x a da RSSSF
            js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == g]
            if f.get("so_pontos"):
                r["obs"].append(f"{f['fase']}: a RSSSF só tem os pontos (18 rodadas) e {len(js)} jogos (a 15ª rodada)")
                continue
            pv = I.pontos_vitoria(t)
            esp = sum(x["jogos"] or 0 for x in t) // 2
            fin = TABELA_FINAL.get(tp)
            if fin and fin["fase"] == f["fase"]:   # os jogos da tabela final (1997/98: 28 rodadas, D-285)
                esp = sum(l[2] for l in fin["linhas"]) // 2
            esperados += esp
            n_conf += min(len(js), esp)
            if pv and js and len(js) >= esp:
                calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
                for x in t:
                    cc = calc.get(x["clube"], {})
                    pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                           "gols_pro": x["gp"], "gols_contra": x["gc"]}
                    if any(cc.get(k) != v for k, v in pub.items()):
                        r["difs"].append(f"tabela, {f['fase']}{' ' + g if g else ''}, {x['clube']}: RSSSF {pub}, "
                                         f"jogos { {k: cc.get(k) for k in pub} }")
            elif js and len(js) < esp:
                r["obs"].append(f"{f['fase']}{' (' + g + ')' if g else ''}: {len(js)} dos {esp} jogos na RSSSF")
        grupos_fase.append((f, tabs))
    r["esperados"], r["n_conf"] = esperados, n_conf
    r["esperados_total"] = esperados
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
        elif (j.get("obs_fonte") or "").startswith("("):   # 1997/98: os autores entre parênteses ficam no texto
            j["gols_texto"] = j["obs_fonte"].strip("() ")
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, r, I)
    if tp in TABELA_FINAL:   # 1997/98: a tabela final do campeonato é a do Sport-Express (D-285)
        r["fonte_tabela"] = "RSSSF e Sport-Express (a tabela final do campeonato)"
    r["n"] = len(r["clf"])
    r["pv"] = next((I.pontos_vitoria(t) for _, tabs in reversed(grupos_fase) for t in tabs.values() if I.pontos_vitoria(t)), None)
    r["fases"] = [(f["fase"], "liga" if f["tipo"] == "liga" else "grupos", "pontos_corridos",
                   "" if f["tipo"] == "liga" else len(tabs)) for f, tabs in grupos_fase]
    r["formato"] = ", ".join(f["fase"].lower() + (f" ({len(tabs)} grupos)" if f["tipo"] == "grupos" else "")
                             for f, tabs in grupos_fase) + (" (jogos incompletos)" if n_conf < esperados else "")
    return r


def _ordem_eliminados(tp: str, clubes: list[str], grupos_fase: list) -> list[str]:
    """Os eliminados na mesma fase (D-02, D-263), pela última fase de liga que todos eles jogaram (D-268): os grupos em
    sequência (GRUPOS: o do título, depois o do rebaixamento, 1993) contam como fases; num grupo só,
    a ordem da tabela; entre grupos em paralelo, os pontos (por jogo, com o saldo e os gols pró por jogo, só quando os
    grupos têm tamanhos diferentes, D-247), depois o saldo e os gols pró (no mesmo grupo e com os mesmos pontos, a ordem
    da tabela). A posição no grupo antes dos pontos (opção C da D-247) foi recusada. D-295 (RC5-597, 02/01/2027): aqui
    nunca há eliminados de grupos em paralelo (1993: o grupo do título, 1º a 5º, e o do rebaixamento, 6º a 10º, como a
    RSSSF numera, D-74; 1997/98: uma tabela por fase), e num grupo só fica a ordem da tabela: a ordem não muda."""
    seq = {g: k for k, g in enumerate(GRUPOS.values())}
    for _, tabs in reversed(grupos_fase):
        linha = {x["clube"]: (g, x, len(t)) for g, t in tabs.items() for x in t}
        if clubes and all(c in linha for c in clubes):
            break
    else:
        return list(clubes)
    nivel = lambda c: seq.get(linha[c][0], -1)
    saida = []
    for nv in sorted({nivel(c) for c in clubes}):
        cs = [c for c in clubes if nivel(c) == nv]
        grupos = {linha[c][0] for c in cs}
        por_jogo = len({linha[c][2] for c in cs}) > 1

        def val(c, k):
            x = linha[c][1]
            v = (x["pontos"] or 0) if k == "p" else ((x["gp"] or 0) - (x["gc"] or 0)) if k == "s" else (x["gp"] or 0)
            return v / (x["jogos"] or 1) if por_jogo else v

        def cmp(a, b):
            if len(grupos) > 1 and val(a, "p") != val(b, "p"):
                return -1 if val(a, "p") > val(b, "p") else 1
            if len(grupos) > 1 and linha[a][0] != linha[b][0]:
                for k in ("s", "g"):
                    if val(a, k) != val(b, k):
                        return -1 if val(a, k) > val(b, k) else 1
            return (linha[a][1]["pos"] or 99) - (linha[b][1]["pos"] or 99)

        saida += sorted(cs, key=cmp_to_key(cmp))
    return saida


def classificacao(tp: str, of: dict, grupos_fase: list, r: dict, I) -> tuple[list, list]:
    """Cada fase, da última para a primeira (D-02, D-263): o grupo do título acima do do rebaixamento e, num grupo só, a
    ordem da tabela (_ordem_eliminados; a posição no grupo antes dos pontos entre grupos em paralelo, opção C da D-247,
    foi recusada); os números somam as tabelas das fases que os têm."""
    camp = of["campeao"]
    pub, linha_de = [], defaultdict(list)
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            for x in t:
                pub.append({"fase": f["fase"], "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                            "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                            "fonte": f"RSSSF ({L.ARQUIVO[tp][:-5]}: {f['fase']}{', ' + g if g else ''})"})
    # a tabela final de outra fonte no lugar da parcial da RSSSF (explicacoes.TABELA_FINAL; 1997/98: a do Sport-Express,
    # D-285): entra em tabelas_publicadas como a fonte publica, e na classificação com a correção de digitação
    fin, notas_fin = TABELA_FINAL.get(tp), {}
    grupos_cls = grupos_fase
    if fin:
        fin_t = []
        for k, (nome, c, jg, v, e, d, gp, gc, pts) in enumerate(fin["linhas"], 1):
            pub.append({"fase": fin["fase"], "grupo": "", "posicao": k, "nome_fonte": nome, "clube": c, "jogos": jg,
                        "vitorias": v, "empates": e, "derrotas": d, "gols_pro": gp, "gols_contra": gc, "pontos": pts,
                        "fonte": fin["fonte"]})
            x = {"pos": k, "nome": nome, "clube": c, "jogos": jg, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pontos": pts,
                 "obs": "", "obs_bruta": ""}
            if c in fin["corrige"]:
                campo, valor, motivo = fin["corrige"][c]
                x[{"jogos": "jogos", "vitorias": "v", "empates": "e", "derrotas": "d"}[campo]] = valor
                notas_fin[c] = motivo
            fin_t.append(x)
        grupos_cls = [(f, {"": fin_t}) if f["fase"] == fin["fase"] else (f, tabs) for f, tabs in grupos_fase]
    for f, tabs in grupos_cls:
        for g, t in tabs.items():
            for x in t:
                if x["v"] is not None:
                    linha_de[x["clube"]].append((f, t, x))
    ordem, notas = [], {}
    for f, tabs in reversed(grupos_cls):
        resto = [(g, x) for g, t in tabs.items() for x in t if x["clube"] not in ordem]
        lin = {x["clube"]: (g, x) for g, x in resto}
        for g, x in [lin[c] for c in _ordem_eliminados(tp, list(lin), [(f, tabs)])]:
            ordem.append(x["clube"])
            if f.get("so_pontos"):
                notas[x["clube"]] = f"eliminado na {f['fase'].lower()} ({x['pos']}º, {x['pontos']} pontos; a RSSSF só tem os pontos)"
            elif g:
                notas[x["clube"]] = f"{f['fase'].lower()}, {g.lower()}"
    if camp and ordem and ordem[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da classificação ({ordem[0]})")
        ordem.remove(camp)
        ordem.insert(0, camp)
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        if tp == "1997/98":   # o campeonato: os números só dele (a preliminar não tem)
            ls = [y for y in ls if y[0]["fase"] == "Campeonato"]
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls else None
        ajuste = 0
        for _, t, x in ls:
            pv = I.pontos_vitoria(t)
            if pv and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição ou bônus)")
        # o "Relegated: X" de depois da tabela e o rebaixado provado por outra fonte também contam (importar.classificacao)
        caiu = any(re.search(r"(?i)^relegated|demot", x.get("obs_bruta") or x.get("obs") or "") for _, _, x in ls) \
            or c in I.rebaixados_pagina(tp) or (tp, c) in I.REBAIXADO
        fonte = ("Sport-Express de 20/08/1998 (a tabela final do campeonato, 28 rodadas; D-285)"
                 if fin and any(l[1] == c for l in fin["linhas"]) else
                 "RSSSF (a fase preliminar, só os pontos)" if fin else
                 "RSSSF (" + ("a tabela do campeonato" if tp == "1997/98" else "as duas fases somadas") + ")")
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": fonte[:-1] + "; a ordem pela fase alcançada)",
                    "observacao": "; ".join(n for n in (notas.get(c, ""), notas_fin.get(c, ""), *notas_clube(tp, c)) if n)})
    r["obs"].append("classificação: " + ("os 8 do campeonato pela tabela final dele (28 rodadas, do Sport-Express: " +
                                         fin["motivo"] + "), depois os eliminados na fase preliminar" if fin else
                                         "os 8 do campeonato pela tabela dele (20 das 28 rodadas), depois os eliminados "
                                         "na fase preliminar" if tp == "1997/98" else
                                         "o grupo do título (1º a 5º) e o do rebaixamento (6º a 10º), com os números das "
                                         "duas fases somados"))
    return clf, pub
