"""Temporadas da liga do Líbano em fases, pela página da RSSSF. Cópia adaptada do coleta/bhr-1/parte2.py (o mecanismo
das FASES, que veio do coleta/vie-1/parte2.py) e do coleta/kuw-1/parte2.py (edicao_acumulada), com uma função nova
para a segunda fase com metade dos pontos da primeira (edicao_metade).

- 1991/92 (FASES, edicao): dois grupos de 10 em turno e returno; os 1º de cada grupo na final ("Championship Playoff",
  ida e volta), os 2º na disputa do 3º lugar (ida e volta), os 8º na repescagem do rebaixamento (ida e volta: o
  Shabiba Mazraa caiu); os 9º e 10º caíram direto. Classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º
  lugar, depois os eliminados nos grupos, pelos pontos, pelo saldo e pelos gols pró (D-263; a posição no grupo antes dos
  pontos, a opção C da D-247, foi recusada; a repescagem do rebaixamento não conta como fase); os números somam as
  tabelas dos grupos.
- 2002/03, 2020/21 e 2021/22 (ACUMULADAS, edicao_acumulada): fase regular (22 rodadas em 2002/03; 11 em 2020/21 e
  2021/22) e a segunda fase em dois grupos, o do título ("Championship Playoff") e o do rebaixamento ("Relegation
  Playoff"), com os pontos inteiros da primeira; a tabela final de cada grupo da RSSSF soma as duas fases. 2021/22: o
  Shabab Al-Bourj foi desclassificado na fase do título e os jogos dele nela foram anulados ("Excluded"; a tabela fica
  com os 11 jogos da fase regular); o Nejmeh perdeu 6 pontos.
- 2022/23 a 2025/26 (METADE, edicao_metade): fase regular em turno único (11 rodadas, 12 clubes; em 2025/26 em turno e
  returno, 22 rodadas) e a segunda fase em dois grupos com a metade dos pontos da primeira, arredondada para cima
  ("bonus points regular stage (halved, rounded upwards)"). 2022/23 e 2023/24: a tabela do grupo da RSSSF só tem os
  jogos do grupo, com o bônus nos pontos; 2024/25 e 2025/26 (TOTAIS): a tabela do grupo soma as duas fases, com os
  pontos "perdidos" na passagem ("[-26]"). Em 2025/26 só os 4 primeiros (grupo do título) e os 9º a 12º (grupo do
  rebaixamento) jogaram a segunda fase; os 5º a 8º pararam na fase regular; o Al-Bourj desistiu depois da 11ª rodada
  (os jogos que faltavam foram cancelados) e caiu. A RSSSF só tem as tabelas de 2025/26: os jogos da fase regular vêm
  do ogol, e a segunda fase fica sem os jogos.
  Classificação: o grupo do título, depois (2025/26) os do meio pela fase regular, depois o grupo do rebaixamento; os
  números são os da temporada inteira (fase regular + grupo) e os pontos são os oficiais (os da tabela final do grupo):
  a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos (a metade dos pontos da primeira fase que não
  passou, e as punições).

Cada temporada tem as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") ou o grupo, e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho).

Uso: chamado pelo importar.py (edicao, edicao_acumulada e edicao_metade, com I o módulo do importar).
"""
from __future__ import annotations

import math
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf as L  # noqa: E402
from explicacoes import JOGO_CORRIGE, JOGOS_EXTRA  # noqa: E402

SF, TL, FI = "Semifinais", "Disputa do 3º lugar", "Final"
RR = "Repescagem do rebaixamento"
SF2, GT, GR = "Segunda fase", "Grupo do título", "Grupo do rebaixamento"
FASES: dict[str, list[dict]] = {
    # na ordem das datas (a disputa do 3º lugar e a repescagem em 11 e 18/04, a final em 12 e 19/04); na página a final
    # vem antes ("do_inicio": o trecho é procurado do começo da página)
    "1991/92": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Final Tables:", "fim": "Championship Playoff"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Playoff", "fim": "Relegation Playoff"},
        {"fase": RR, "tipo": "mata_mata", "ini": "Relegation Playoff", "fim": "Promoted:"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Championship Playoff", "fim": "Third Place Playoff", "do_inicio": True},
    ],
}
# rebaixados que a tabela não marca (1991/92: "NB: Al-Shabibet Mazraa relegated", depois da repescagem; 2021/22: o
# Shabab Al-Bourj, desclassificado e mandado para a 2ª divisão)
REBAIXADOS: dict = {"1991/92": {"Shabiba Mazraa"}, "2021/22": {"Shabab Al-Bourj"}}
# os desclassificados no meio da segunda fase (a tabela do grupo fica só com os jogos da fase regular)
EXCLUIDOS: dict = {"2021/22": {"Shabab Al-Bourj": "desclassificado na fase do título, com os jogos dela anulados (RSSSF: "
                                                  "\"Shabab Bourj were disqualified and all their results in the playoff "
                                                  "annulled\"); rebaixado para a 2ª divisão"}}


def _acumulada(ini_rp: str, fim: str, ini: str = "Regular Stage") -> list[dict]:
    return [{"fase": "Primeira fase", "grupo": "", "ini": ini, "fim": "Championship"},
            {"fase": SF2, "grupo": GT, "ini": "Championship", "fim": ini_rp},
            {"fase": SF2, "grupo": GR, "ini": ini_rp, "fim": fim}]


ACUMULADAS: dict[str, list[dict]] = {
    "2002/03": _acumulada("Relegation Playoff", "Promoted:", ini="Table:"),
    "2020/21": _acumulada("Relegation Playoff", "Cup Tournaments"),
    "2021/22": _acumulada("Relegation Playoff", "Cup Tournaments"),
}
METADE: dict[str, list[dict]] = {
    "2022/23": _acumulada("Relegation Group", "Cup Tournaments"),
    "2023/24": _acumulada("Relegation Group", "Cup Tournaments"),
    "2024/25": _acumulada("Relegation Group", "About this document"),
    "2025/26": _acumulada("Relegation Group", "National Solidarity Tournament"),
}
# a tabela final do grupo soma as duas fases (nas outras, só os jogos do grupo)
TOTAIS = {"2024/25", "2025/26"}
# a temporada sem os jogos na RSSSF (só as tabelas): os jogos da fase regular vêm do ogol
SEM_JOGOS_RSSSF = {"2025/26"}
GRUPO = re.compile(r"^(?:Group\s+(\w+))\b")
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def _grupo(linha: str) -> str | None:
    if linha[:1].isspace() or "|" in linha:
        return None
    m = GRUPO.match(linha)
    return f"Grupo {m.group(1)}" if m else None


def _trechos(tp: str, fases_: list[dict] | None = None) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in fases_ or FASES[tp]:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(0 if f.get("do_inicio") else de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i + 1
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
        # a mesma tabela: só linhas de separação ("- - -", "-----") entre as duas linhas, e a posição sem voltar a 1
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


def _mata_mata(tp: str, f: dict, p: dict, fid: str) -> list[dict]:
    saida = []
    for x in p["jogos"]:
        txt = f"{x['obs']} {x.get('autores', '')}"
        m, v = F._c(x["mandante"], tp), F._c(x["visitante"], tp)
        perna = 1 if re.match(r"(?i)^first legs?", x["secao"]) else 2 if re.match(r"(?i)^second legs?", x["secao"]) else None
        pen = PEN.search(txt)
        publico, autores = F._publico(x.get("autores", ""))
        j = F._novo(m, v, x["gm"], x["gv"], x["data"], "RSSSF", fid, fase=f["fase"], perna=perna, publico=publico,
                    autores=autores, obs_fonte=x["obs"], secao=x["secao"], awd=x.get("awd", False), campo=x.get("campo"),
                    prorrogacao=bool(re.search(r"(?i)\baet\b|extra time", txt)) or bool(pen))
        if pen:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        saida.append(j)
    return saida


def edicao(of: dict, I) -> dict:
    """1991/92 (FASES): grupos e mata-mata."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    grupos_fase: list[tuple[dict, dict[str, list[dict]]]] = []
    esperados = n_conf = 0
    for o, (f, trecho) in enumerate(_trechos(tp)):
        p = L.pagina(tp, trecho)
        r["ordem_fase"][f["fase"]] = o
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        tabs = _tabelas(tp, trecho, p, f["tipo"])
        jogos = F.rsssf_jogos(tp, p, todos=True)
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        for j in jogos:
            gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
            if len(gs) != 1 or None in gs:
                r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            j.update(fase=f["fase"], grupo=gs.pop())
            r["jogos"].append(j)
        # conferência de cada grupo: a tabela calculada dos jogos x a da RSSSF
        for g, t in tabs.items():
            pv = I.pontos_vitoria(t)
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
                r["obs"].append(f"{f['fase']}{' ' + g if g else ''}: {len(js)} dos {esp} jogos na RSSSF")
        grupos_fase.append((f, tabs))
    r["esperados"], r["n_conf"] = esperados, n_conf
    r["esperados_total"] = esperados + sum(1 for j in r["jogos"] if j["fase"] in (SF, TL, FI, RR))
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, r, I)
    r["n"] = len(r["clf"])
    r["pv"] = next((I.pontos_vitoria(t) for _, tabs in reversed(grupos_fase) for t in tabs.values() if I.pontos_vitoria(t)), None)
    r["fases"] = fases(tp, grupos_fase, r["jogos"])
    r["formato"] = formato(tp, r, grupos_fase)
    return r


def _vencedor_serie(js: list[dict], I) -> tuple[str, str] | None:
    """(vencedor, perdedor) do confronto: no jogo único, pelo placar ou pelos pênaltis; na ida e volta, pelo agregado e
    pelos pênaltis da volta."""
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


def _ordem_eliminados(bloco: list[tuple[dict, str, int]]) -> list[dict]:
    """Os eliminados na mesma fase (D-02, D-263): num grupo só, a ordem da tabela; entre grupos em paralelo, pelos pontos
    da fase (por jogo, com o saldo e os gols pró por jogo, só quando os grupos têm tamanhos diferentes, D-247), depois o
    saldo e os gols pró; no mesmo grupo e com os mesmos números, a ordem da tabela. A posição no grupo antes dos pontos
    (opção C da D-247) foi recusada. A repescagem do rebaixamento não conta como fase (só dá a nota)."""
    if len({g for _, g, _ in bloco}) <= 1:
        return [x for x, _, _ in sorted(bloco, key=lambda b: b[0]["pos"] or 99)]
    por_jogo = len({n for _, _, n in bloco}) > 1
    val = lambda x, v: v / (x["jogos"] or 1) if por_jogo else v
    chave = lambda x: (-val(x, x["pontos"] or 0), -val(x, (x["gp"] or 0) - (x["gc"] or 0)), -val(x, x["gp"] or 0),
                       x["pos"] or 99)
    return [x for x, _, _ in sorted(bloco, key=lambda b: chave(b[0]))]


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
    if camp and topo and topo[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
    for s in series(RR):   # a repescagem do rebaixamento: o perdedor cai
        res = _vencedor_serie(s, I)
        if res:
            notas[res[0]] = "ficou na 1ª divisão pela repescagem do rebaixamento"
            notas[res[1]] = "rebaixado pela repescagem do rebaixamento"
    pub, linha_de = [], defaultdict(list)
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            for x in t:
                pub.append({"fase": f["fase"], "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                            "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                            "fonte": f"RSSSF ({L.ARQUIVO[tp][:-5]}: {f['fase']}{', ' + g if g else ''})"})
                linha_de[x["clube"]].append((f, t, x))
    ordem = list(topo)
    for f, tabs in reversed(grupos_fase):
        resto = [(x, g, len(t)) for g, t in tabs.items() for x in t if x["clube"] not in ordem]
        for x in _ordem_eliminados(resto):
            ordem.append(x["clube"])
            notas.setdefault(x["clube"], f"{f['fase'].lower()}" + (f", {x['pos']}º no grupo" if x["pos"] and f["tipo"] == "grupos" else ""))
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
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição)")
        caiu = c in REBAIXADOS.get(tp, ()) or any(re.search(r"(?i)\brelegated\b|demot", x.get("obs_bruta") or x.get("obs") or "")
                                                  for _, _, x in ls)
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (os grupos somados; a ordem pelo mata-mata e pelos pontos nos grupos)",
                    "observacao": notas.get(c, "")})
    r["obs"].append("classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois os eliminados nos "
                    "grupos, pelos pontos (por jogo só entre grupos de tamanhos diferentes), pelo saldo e pelos gols pró "
                    "(D-263); os números são os dos grupos (sem o mata-mata)")
    return clf, pub


def fases(tp: str, grupos_fase: list, jogos: list) -> list[tuple]:
    saida = []
    tabs_de = {f["fase"]: (f, tabs) for f, tabs in grupos_fase}
    for f in FASES[tp]:
        if f["fase"] in tabs_de:
            _, tabs = tabs_de[f["fase"]]
            saida.append((f["fase"], "liga" if f["tipo"] == "liga" else "grupos", "pontos_corridos",
                          "" if f["tipo"] == "liga" else len(tabs)))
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
            partes.append(f"{f['fase'].lower()}" + ("" if f["tipo"] == "liga" or len(g) == 1 else f" ({len(g)} grupos)"))
        elif any(j["fase"] == f["fase"] for j in r["jogos"]):
            partes.append(f["fase"].lower() + (" em ida e volta" if any(j["perna"] for j in r["jogos"] if j["fase"] == f["fase"]) else ""))
    return ", ".join(partes)


# --- segunda fase com os pontos da primeira ---------------------------------------------------------------------------

def _ogol_regular(tp: str, r: dict) -> list[dict]:
    """2025/26: os jogos com placar da fase regular no calendário do ogol (as rodadas R1 a R22), com as correções de
    explicacoes.JOGO_CORRIGE (mando, placar ou data, com a prova). A hora do ogol vai para a de Beirute (fontes._hora)."""
    saida = []
    for o in F._ogol_bruto(tp):
        if o.get("gols_mandante") is None or not o.get("rodada"):
            continue
        j = F._novo(F._c(o["mandante"], tp), F._c(o["visitante"], tp), o["gols_mandante"], o["gols_visitante"],
                    o["data"], "ogol", f"ogol:{o['id']}", hora=F._hora(o["data"], o.get("hora")), rodada=o.get("rodada"),
                    fase="Primeira fase", grupo="")
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            antes = f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({j['data']})"
            j.update(muda, corrigido=True)
            if "data" in muda and muda["data"] is None:
                j["hora"] = None
            j["obs"].append(f"corrigido (o ogol dá {antes}): {c['motivo']}")
            r["obs"].append(f"{antes}, no ogol: corrigido: {c['motivo']}")
        saida.append(j)
    for rod, data, m, v, gm, gv, fonte, prova in JOGOS_EXTRA.get(tp, []):   # os que o ogol não tem (30/12/2026)
        j = F._novo(m, v, gm, gv, data, fonte, "", rodada=rod, fase="Primeira fase", grupo="", data_ordem="9999-12-31")
        j["obs"].append(f"jogo adiado da {rod}ª rodada, que o ogol não tem: {prova}; fecha a tabela da RSSSF")
        saida.append(j)
    return saida


def _ogol_lista(tp: str) -> list[dict]:
    """Os jogos com placar do calendário do ogol da temporada (todas as fases), para conferir."""
    return [F._novo(F._c(o["mandante"], tp), F._c(o["visitante"], tp), o["gols_mandante"], o["gols_visitante"], o["data"],
                    "ogol", f"ogol:{o['id']}") for o in F._ogol_bruto(tp) if o.get("gols_mandante") is not None]


def _conf_ogol(r: dict, og: list[dict], I) -> None:
    """Placares RSSSF x ogol (o jogo casado pelo par de clubes e pela data mais perto)."""
    if not og:
        return
    outro = I.casar(r["jogos"], og)
    ok = dif = 0
    for j in r["jogos"]:
        x = outro.get(id(j))
        if x and not j.get("awd"):
            if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
    r["conf"]["ogol"] = (ok, dif)


def _conf_wiki(r: dict, tp: str) -> None:
    wr = F.wiki_resultados(tp)
    if not wr:
        return
    ok = dif = 0
    for j in r["jogos"]:
        if j["fase"] != "Primeira fase" or j.get("awd"):
            continue
        w = wr.get((j["mandante"], j["visitante"]))
        if w is None:
            continue
        if w == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
    r["conf"]["Wikipédia"] = (ok, dif)


def _confere(r: dict, rotulo: str, js: list[dict], tab: list[dict], pv: int, I, menos: dict | None = None) -> None:
    """A tabela calculada dos jogos `js` x a tabela `tab` da RSSSF (com `menos`, os números da fase regular tirados)."""
    calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
    for x in tab:
        cc = calc.get(x["clube"], {})
        m = (menos or {}).get(x["clube"], {})
        pub = {"jogos": x["jogos"] - m.get("jogos", 0), "vitorias": x["v"] - m.get("v", 0), "empates": x["e"] - m.get("e", 0),
               "derrotas": x["d"] - m.get("d", 0), "gols_pro": x["gp"] - m.get("gp", 0), "gols_contra": x["gc"] - m.get("gc", 0)}
        if any(cc.get(k, 0) != v for k, v in pub.items()):
            r["difs"].append(f"tabela, {rotulo}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")


def _base(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {"Primeira fase": 0, SF2: 1}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    return r


def _finais(tp: str, fases_: list[dict], r: dict) -> list[tuple[dict, list[dict]]]:
    finais = []
    for f, trecho in _trechos(tp, fases_):
        p = L.pagina(tp, trecho)
        tab = list(_tabelas(tp, trecho, p, "liga").values())[-1]   # a última do trecho: a final
        finais.append((f, tab))
        if tp not in SEM_JOGOS_RSSSF:
            for j in F.rsssf_jogos(tp, p, todos=True):
                j.update(fase=f["fase"], grupo=f["grupo"])
                r["jogos"].append(j)
    return finais


def _pub(r: dict, finais: list, fid: str) -> None:
    for f, tab in finais:
        for x in tab:
            r["pub"].append({"fase": f["fase"], "grupo": f["grupo"], "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {f['fase']}{', ' + f['grupo'] if f['grupo'] else ''})"})


def _autores(r: dict, I) -> None:
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt


def edicao_acumulada(of: dict, I) -> dict:
    """2002/03, 2020/21 e 2021/22 (ACUMULADAS): a fase regular e a segunda fase em dois grupos com os pontos inteiros
    da primeira. Classificação: a tabela final do grupo do título e a do grupo do rebaixamento, com os números das duas
    fases (os da RSSSF). Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele."""
    tp = of["temporada"]
    r = _base(of, I)
    fid = L.ARQUIVO[tp][:-5]
    finais = _finais(tp, ACUMULADAS[tp], r)
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == "Primeira fase" or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == "Primeira fase"]
        esp = sum(x["jogos"] - (regular.get(x["clube"], 0) if f["grupo"] else 0) for x in tab) // 2
        nf = sum(1 for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"])
        esperados += esp
        n_conf += min(nf, esp)
        if nf != esp:
            r["difs"].append(f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}: {nf} jogos para {esp} esperados")
        _confere(r, f"{f['fase']} {f['grupo']}".strip(), js, tab, pv, I)
    _pub(r, finais, fid)
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    _conf_ogol(r, _ogol_lista(tp), I)
    _conf_wiki(r, tp)
    _autores(r, I)
    camp = of["campeao"]
    # 2002/03: os 5º a 8º da fase regular não jogaram a segunda fase; ficam entre os dois grupos
    nos_grupos = {x["clube"] for _, tab in finais[1:] for x in tab}
    meio = [({"grupo": ""}, x) for x in finais[0][1] if x["clube"] not in nos_grupos]
    linhas = [(finais[1][0], x) for x in sorted(finais[1][1], key=lambda y: y["pos"] or 99)] + meio + \
        [(finais[2][0], x) for x in sorted(finais[2][1], key=lambda y: y["pos"] or 99)]
    for i, (f, x) in enumerate(linhas, 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição)")
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "") or x["clube"] in REBAIXADOS.get(tp, ())
        nota = f["grupo"].lower() or "só a fase regular (não jogou a segunda fase)"
        if x["clube"] in EXCLUIDOS.get(tp, {}):
            nota += "; " + EXCLUIDOS[tp][x["clube"]]
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (" + ("a tabela final do grupo, com os pontos das duas fases" if f["grupo"] else
                                               "a tabela da fase regular") + ")", "observacao": nota})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][1]), len(finais[2][1])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º), " +
                    (f"os da fase regular que não jogaram a segunda fase ({n1 + 1}º ao {n1 + len(meio)}º), " if meio else "") +
                    f"o grupo do rebaixamento ({n1 + len(meio) + 1}º ao {n1 + len(meio) + n2}º), pelas tabelas finais da "
                    "RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [("Primeira fase", "liga", "pontos_corridos", ""), (SF2, "grupos", "pontos_corridos", 2)]
    n0 = len(finais[0][1])
    turno0 = "turno e returno" if finais[0][1][0]["jogos"] == 2 * (n0 - 1) else "turno único"
    turno = "turno e returno" if (finais[1][1][0]["jogos"] - finais[0][1][0]["jogos"]) == 2 * (n1 - 1) else "turno único"
    r["formato"] = (f"primeira fase em {turno0} ({n0} clubes), segunda fase em dois grupos (título, {n1} clubes; "
                    f"rebaixamento, {n2}) em {turno}, com os pontos da primeira")
    return r


def edicao_metade(of: dict, I) -> dict:
    """2022/23 a 2025/26 (METADE): a fase regular e a segunda fase em dois grupos com a metade dos pontos da primeira
    (arredondada para cima). Ver a docstring do módulo."""
    tp = of["temporada"]
    r = _base(of, I)
    fid = L.ARQUIVO[tp][:-5]
    finais = _finais(tp, METADE[tp], r)
    if tp in SEM_JOGOS_RSSSF:
        r["jogos"] = _ogol_regular(tp, r)
        r["fonte_jogos"] = "ogol"
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    reg = {x["clube"]: x for x in finais[0][1]}
    # a linha "-.Al-Bourj  11 ... Withdrew" (2025/26) está na fase regular; quem desistiu não joga a segunda fase
    esperados = n_conf = 0
    reg_js = [j for j in r["jogos"] if j["fase"] == "Primeira fase"]
    esp0 = sum(x["jogos"] for x in finais[0][1]) // 2
    esperados += esp0
    n_conf += min(len(reg_js), esp0)
    if len(reg_js) != esp0:
        r["difs"].append(f"Primeira fase: {len(reg_js)} jogos para {esp0} esperados")
    if len(reg_js) >= esp0:
        _confere(r, "Primeira fase", reg_js, finais[0][1], pv, I)
    elif reg_js:   # faltam jogos (2025/26): confere os clubes que têm todos os jogos
        calc = I.tabela([dict(j, fase="Liga") for j in reg_js], pv)
        completos = [x for x in finais[0][1] if calc.get(x["clube"], {}).get("jogos") == x["jogos"]]
        _confere(r, "Primeira fase", reg_js, completos, pv, I)
        r["obs"].append(f"fase regular: {len(reg_js)} dos {esp0} jogos; a tabela da RSSSF confere com os jogos nos "
                        f"{len(completos)} clubes que têm todos ({', '.join(x['clube'] for x in completos)})")
    for f, tab in finais[1:]:
        js = [j for j in r["jogos"] if j["fase"] == SF2 and j["grupo"] == f["grupo"]]
        menos = {c: reg[c] for c in (x["clube"] for x in tab)} if tp in TOTAIS else None
        esp = sum(x["jogos"] - (reg[x["clube"]]["jogos"] if tp in TOTAIS else 0) for x in tab) // 2
        esperados += esp
        n_conf += min(len(js), esp)
        if js and len(js) != esp:
            r["difs"].append(f"{SF2} {f['grupo']}: {len(js)} jogos para {esp} esperados")
        if js and len(js) >= esp:
            _confere(r, f"{SF2} {f['grupo']}", js, tab, pv, I, menos)
        # os pontos: os do grupo + a metade (para cima) dos da fase regular, + as punições ("[-3]")
        for x in tab:
            bonus = math.ceil(reg[x["clube"]]["pontos"] / 2)
            if tp in TOTAIS:
                v, e = x["v"] - reg[x["clube"]]["v"], x["e"] - reg[x["clube"]]["e"]
            else:
                v, e = x["v"], x["e"]
            pun = sum(int(p) for p in re.findall(r"\[-\s*(\d+)\]", x.get("obs_bruta") or "")) if tp not in TOTAIS else 0
            if x["pontos"] != pv * v + e + bonus - pun:
                r["difs"].append(f"pontos, {f['grupo']}, {x['clube']}: RSSSF {x['pontos']}, grupo {pv * v + e} + metade da "
                                 f"fase regular {bonus}" + (f" - {pun}" if pun else ""))
    if not any(j["fase"] == SF2 for j in r["jogos"]):
        r["obs"].append("a segunda fase fica sem os jogos (a RSSSF, a Wikipédia e o ogol só têm as tabelas finais dos "
                        "grupos)")
    _pub(r, finais, fid)
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    if tp not in SEM_JOGOS_RSSSF:
        _conf_ogol(r, _ogol_lista(tp), I)
    _conf_wiki(r, tp)
    _autores(r, I)
    # classificação: grupo do título, os do meio (2025/26) pela fase regular, grupo do rebaixamento, quem desistiu
    camp = of["campeao"]
    nos_grupos = {x["clube"] for _, tab in finais[1:] for x in tab}
    meio = [x for x in finais[0][1] if x["clube"] not in nos_grupos and x["pos"] is not None]
    fora = [x for x in finais[0][1] if x["clube"] not in nos_grupos and x["pos"] is None]
    linhas = [(GT, x) for x in sorted(finais[1][1], key=lambda y: y["pos"] or 99)] + [("", x) for x in meio] + \
        [(GR, x) for x in sorted(finais[2][1], key=lambda y: y["pos"] or 99)] + [("", x) for x in fora]
    for i, (g, x) in enumerate(linhas, 1):
        if g and tp not in TOTAIS:   # os números da temporada: fase regular + grupo
            rg = reg[x["clube"]]
            nums = {k: rg[k] + x[k] for k in ("jogos", "v", "e", "d", "gp", "gc")}
        else:
            nums = {k: x[k] for k in ("jogos", "v", "e", "d", "gp", "gc")}
        ajuste = x["pontos"] - (pv * nums["v"] + nums["e"])
        caiu = re.search(r"(?i)relegat|withdrew", x.get("obs_bruta") or "") or x["clube"] in REBAIXADOS.get(tp, ())
        if g:
            nota = g.lower() + "; pontos da tabela final do grupo (a metade dos da fase regular, arredondada para cima, " \
                               "mais os do grupo" + (", menos a punição" if "[-" in (x.get("obs_bruta") or "") and tp not in TOTAIS else "") + ")"
        elif x["pos"] is None:
            nota = "desistiu na fase regular (RSSSF: \"Withdrew\"; os jogos que faltavam foram cancelados) e foi rebaixado"
            caiu = True
        else:
            nota = "só a fase regular (não jogou a segunda fase)"
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": nums["jogos"], "vitorias": nums["v"],
                         "empates": nums["e"], "derrotas": nums["d"], "gols_pro": nums["gp"], "gols_contra": nums["gc"],
                         "pontos": x["pontos"], "ajuste_pontos": ajuste or "",
                         "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (" + ("a tabela final do grupo; os números da temporada inteira" if g else
                                               "a tabela da fase regular") + ")", "observacao": nota})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][1]), len(finais[2][1])
    r["obs"].append("classificação: o grupo do título, " + ("os da fase regular que não jogaram a segunda fase, " if meio else "")
                    + "o grupo do rebaixamento" + (" e quem desistiu" if fora else "") + "; os números são os da "
                    "temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a "
                    "metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por "
                    "empate fica em ajuste_pontos")
    r["n"] = len(r["clf"])
    r["fases"] = [("Primeira fase", "liga", "pontos_corridos", "")] + \
        ([(SF2, "grupos", "pontos_corridos", 2)] if any(j["fase"] == SF2 for j in r["jogos"]) else [])
    n0 = len(finais[0][1])
    turno0 = "turno e returno" if max(x["jogos"] for x in finais[0][1]) >= 2 * (n0 - 1) - 1 else "turno único"
    g1 = finais[1][1][0]["jogos"] - (reg[finais[1][1][0]["clube"]]["jogos"] if tp in TOTAIS else 0)
    voltas = {n1 - 1: "turno único", 2 * (n1 - 1): "turno e returno", 3 * (n1 - 1): "três turnos"}.get(g1, f"{g1} jogos")
    r["formato"] = (f"primeira fase em {turno0} ({n0} clubes), segunda fase em dois grupos (título, {n1} clubes; "
                    f"rebaixamento, {n2}) em {voltas}, com a metade dos pontos da primeira (arredondada para cima)")
    return r
