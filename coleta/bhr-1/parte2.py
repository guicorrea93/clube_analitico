"""Temporadas da liga do Bahrein em fases, pela página da RSSSF. Cópia do coleta/vie-1/parte2.py (o mesmo mecanismo,
que veio do coleta/jor-1/parte2.py).

- 1999/00: primeira fase em dois grupos de 6 (ida e volta); os dois primeiros de cada grupo e os 3º e 4º no "Championship
  Playoff" (grupos A e B de 4, ida e volta); semifinais de ida e volta entre os dois primeiros de cada grupo, disputa do
  3º lugar e final; os 5º e 6º no grupo do rebaixamento ("Relegation Playoff", 4 clubes, ida e volta; a RSSSF numera de
  9 a 12).
- 1995/96: a RSSSF só tem o quadrangular final ("Championship Playoff", 4 clubes, turno único); a primeira fase não é
  conhecida.

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho). Classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada
fase, da última para a primeira ("ordem_clf" põe o grupo do rebaixamento entre a segunda fase e a primeira; D-02, D-263):
entre os eliminados na mesma fase, pelos pontos da campanha toda (D-295, RC5-597: todos os jogos da edição; com isento,
a última fase de liga que todos jogaram, D-268), por jogo só quando vêm de grupos de tamanhos diferentes (D-247), depois
o saldo e os gols pró; num grupo só, a ordem da tabela (a posição no grupo antes dos pontos, opção C da D-247, foi
recusada); os números somam as tabelas das fases de grupos (sem o mata-mata).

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

SF, TL, FI = "Semifinais", "Disputa do 3º lugar", "Final"
SF2, RP = "Segunda fase", "Grupo do rebaixamento"
FASES: dict[str, list[dict]] = {
    "1999/00": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Tables:", "fim": "Championship Playoff"},
        {"fase": SF2, "tipo": "grupos", "ini": "Championship Playoff", "fim": "Semifinals"},
        # o grupo do rebaixamento (de fevereiro a maio de 2000) foi jogado junto com a segunda fase e vem antes do
        # mata-mata na ordem das fases; na página, vem depois da final ("do_inicio": o trecho do mata-mata é procurado
        # do começo da página)
        {"fase": RP, "tipo": "liga", "ini": "Relegation Playoff", "fim": "Budaia relegated", "ordem_clf": 1.5},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match", "do_inicio": True},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "West Riffa champions"},
    ],
    "1995/96": [
        {"fase": "Quadrangular final", "tipo": "liga", "ini": "Championship Playoff", "fim": "Amir Cup Final"},
    ],
}
# rebaixados que a tabela não marca (1999/00: "Budaia relegated", depois da tabela do grupo do rebaixamento)
REBAIXADOS: dict = {"1999/00": {"Budaiya"}}
# temporadas com a segunda fase de pontos acumulados (nenhuma no Bahrein)
ACUMULADAS: dict[str, list[dict]] = {}
# o título do grupo, na coluna 0 ("Group 1 (North)", "Group 3a (Central; ...)", "Northern Group")
GRUPO = re.compile(r"^(?:(?:Group|Bang|Nhom)\s+(\w+)(?:\s*\(([^);]*))?|(Northern|Southern|Central|Baghdad|Western|Euphrates)\s+Group)\b")
PT = {"North": "Norte", "South": "Sul", "Central": "Centro", "Northern": "Norte", "Southern": "Sul", "Baghdad": "Bagdá",
      "Western": "Oeste", "Euphrates": "Eufrates"}
# 1988/89, grupo de Bagdá: vitórias e empates divididos ("8/6 3/0": 8 vitórias por 2 gols ou mais, que valiam 3
# pontos, e 6 que valiam 2; 3 empates ganhos nos pênaltis, que valiam 1, e 0 perdidos)
DIVIDIDA = re.compile(r"^(\s*\d+\.\S.*?\s+\d+)\s+(\d+)/(\d+)\s+(\d+)/(\d+)\s+(\d+)(\s+\d+-\s*\d+\s+\d+.*)$")
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def _grupo(linha: str) -> str | None:
    if linha[:1].isspace() or "|" in linha:
        return None
    m = GRUPO.match(linha)
    if not m:
        return None
    if m.group(3):
        return f"Grupo {PT[m.group(3)]}"
    reg = (m.group(2) or "").strip()
    reg = " ".join(PT.get(w, w) for w in reg.split())
    return f"Grupo {m.group(1)}" + (f" ({reg})" if reg else "")


def _trechos(tp: str, fases_: list[dict] | None = None) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in fases_ or FASES[tp]:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(0 if f.get("do_inicio") else de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        trecho = [DIVIDIDA.sub(lambda m: f"{m.group(1)} {int(m.group(2)) + int(m.group(3))} "
                                         f"{int(m.group(4)) + int(m.group(5))} {m.group(6)}{m.group(7)}", l) for l in linhas[i:j]]
        saida.append((f, trecho))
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
        # a mesma tabela: só linhas de separação ("- - -", "-----") entre as duas linhas, e a posição sem voltar a 1 (a
        # ordem às vezes vem trocada: "5., 7., 6., 9., 8.", 2015/16)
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


def _participantes(tp: str, trecho: list[str]) -> dict[str, list[str]]:
    """1988/89: os grupos regionais sem resultados (só a lista "Qualified:" / "Other Participants:")."""
    saida, g, lendo = defaultdict(list), "", False
    for l in trecho:
        x = _grupo(l)
        if x:
            g, lendo = x, False
            continue
        s = l.strip()
        if s in ("Qualified:", "Other Participants:"):
            lendo = True
            continue
        if lendo and l.startswith("  ") and s:
            saida[g].append(F._c(s, tp))
        elif not s:
            continue
        else:
            lendo = False
    return dict(saida)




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
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    grupos_fase: list[tuple[dict, dict[str, list[dict]]]] = []
    sem_numeros: dict[str, list[str]] = {}
    esperados = n_conf = 0
    agregada: list[dict] = []
    for o, (f, trecho) in enumerate(_trechos(tp)):
        p = L.pagina(tp, trecho)
        if f["tipo"] == "agregada":   # a tabela de todas as fases: a classificação final (classificacao_agregada)
            agregada = list(_tabelas(tp, trecho, p, "liga").values())[-1]
            continue
        r["ordem_fase"][f["fase"]] = o
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        tabs = _tabelas(tp, trecho, p, f["tipo"])
        p["jogos"] = [x for x in p["jogos"] if not (f.get("sem_secao") and re.match(f["sem_secao"], x["secao"]))]
        jogos = F.rsssf_jogos(tp, p, todos=True)
        _penaltis_grupo(tp, jogos)
        for j in jogos:   # "Rounds 1 and 6": a ida e a volta na mesma linha
            m = re.match(r"(?i)rounds?\s+(\d+)\s+and\s+(\d+)", j["secao"])
            if m and j.get("perna"):
                j["rodada"] = int(m.group(j["perna"]))
        for c in p["cruzadas"]:   # turno único: a tabela de confrontos só tem a metade de cima e não diz o mando
            pares = {(x["mandante"], x["visitante"]) for x in c}
            if not any((v, m) in pares for m, v in pares):
                for j in jogos:
                    if j.get("cruzada") and j["secao"] == c[0]["titulo"]:
                        j["obs"].append("turno único: o mando não é conhecido (a tabela de confrontos da RSSSF só tem a "
                                        "metade de cima; fica a ordem dela)")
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
            esp = sum(x["jogos"] or 0 for x in t) // 2   # os jogos da tabela (vale com quem desistiu ou entrou no meio)
            js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == g]
            esperados += esp
            n_conf += min(len(js), esp)
            if len(js) > esp:
                r["difs"].append(f"{f['fase']} {g}: {len(js)} jogos para {esp} esperados")
            if pv and js and len(js) >= esp:
                calc = _tabela_pen(js, pv, f["pen"]) if f.get("pen") else I.tabela([dict(j, fase="Liga") for j in js], pv)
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
    r["esperados_total"] = esperados + sum(1 for j in r["jogos"] if j["fase"] in (SF, TL, FI) or "Desempate" in j["fase"])
    # autores
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, sem_numeros, r, I)
    if agregada:
        r["clf"] = classificacao_agregada(tp, of, agregada, grupos_fase, r, I)
    r["n"] = len(r["clf"])
    r["pv"] = next((I.pontos_vitoria(t) for _, tabs in reversed(grupos_fase) for t in tabs.values() if I.pontos_vitoria(t)), None)
    r["fases"] = fases(tp, grupos_fase, r["jogos"])
    r["formato"] = formato(tp, r, grupos_fase)
    return r


def _penaltis_grupo(tp: str, jogos: list[dict]) -> None:
    """Os empates decididos nos pênaltis nos grupos ("[5-4 pen]", "[7-7 pen, CNXD Ha Noi won]", "[So CN TP.HCM won on
    pen]"): pm/pv quando a RSSSF dá o placar; o vencedor em "pen_vencedor"."""
    for j in jogos:
        txt = j.get("obs_fonte") or ""
        if j["gm"] != j["gv"] or not re.search(r"(?i)\bpen\b", txt):
            continue
        m = PEN.search(txt)
        if m:
            j["pm"], j["pv"] = int(m.group(1)), int(m.group(2))
        w = re.search(r"(?i)([^\[,]+?)\s+won\b", txt)
        if w:
            j["pen_vencedor"] = F._c(w.group(1).strip(), tp)
        elif m and j["pm"] != j["pv"]:
            j["pen_vencedor"] = j["mandante"] if j["pm"] > j["pv"] else j["visitante"]


def _tabela_pen(js: list[dict], pv: int, modo: str) -> dict[str, dict]:
    """A tabela dos jogos com o empate decidido nos pênaltis contando como vitória e derrota (os pontos da vitória); com
    modo "com_gol", um gol a mais para o vencedor e um a menos (contra) para o perdedor (1985)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in js:
        venc = j.get("pen_vencedor")
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            if venc and modo == "com_gol":
                gp, gc = (gp + 1, gc) if c == venc else (gp, gc + 1)
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            ganhou = gp > gc if not venc else c == venc
            perdeu = gp < gc if not venc else c != venc
            x["vitorias" if ganhou else "derrotas" if perdeu else "empates"] += 1
            x["pontos"] += pv if ganhou else 0 if perdeu else 1
    return t


def classificacao_agregada(tp: str, of: dict, agregada: list[dict], grupos_fase: list, r: dict, I) -> list[dict]:
    """A classificação final pela tabela agregada da RSSSF (todas as fases, o empate nos pênaltis como empate), conferida
    com os jogos de todas as fases."""
    camp = of["campeao"]
    pv = I.pontos_vitoria(agregada) or 2
    calc = I.tabela([dict(j, fase="Liga") for j in r["jogos"]], pv)
    for x in agregada:
        cc = calc.get(x["clube"], {})
        pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
               "gols_contra": x["gc"]}
        if any(cc.get(k) != v for k, v in pub.items()):
            r["difs"].append(f"tabela agregada, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
    ultima = {}
    for f, tabs in grupos_fase:
        for g, t in tabs.items():
            for x in t:
                ultima[x["clube"]] = f"{f['fase'].lower()}{', ' + g if g else ''}" + (f", {x['pos']}º" if x["pos"] else "")
    for j in r["jogos"]:
        if j["fase"] in (SF, TL, FI):
            for c in (j["mandante"], j["visitante"]):
                ultima[c] = j["fase"].lower()
    clf = []
    for i, x in enumerate(agregada, 1):
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "")
        ajuste = x["pontos"] - (pv * x["v"] + x["e"])
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste or "",
                    "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (a tabela agregada de todas as fases, \"Aggregate Table\")",
                    "observacao": ultima.get(x["clube"], "")})
    if camp and clf[0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º da tabela agregada ({clf[0]['clube']})")
    r["obs"] = [o for o in r["obs"] if not o.startswith("classificação:")]
    r["obs"].append("classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como "
                    "empate, a ordem pela fase alcançada)" + ("; os pontos dos grupos com pênaltis seguem as notas da RSSSF"
                                                              if any(f.get("pen") for f in FASES[tp]) else ""))
    return clf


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


def _ordem_eliminados(tp: str, clubes: list[str], grupos_fase: list, campanha: dict | None = None) -> list[str]:
    """Os eliminados na mesma fase (D-02, D-263, D-295): os grupos em sequência (FASES com "grupo"; nenhum no Bahrein: o
    grupo do rebaixamento de 1999/00 é uma fase à parte, "ordem_clf") contam como fases; num grupo só, a ordem da tabela
    (a do grupo do rebaixamento de 1999/00 é a que a RSSSF numera de 9 a 12, D-74); entre grupos em paralelo, os pontos
    (por jogo, com o saldo e os gols pró por jogo, só quando os grupos têm tamanhos diferentes, D-263), depois o saldo e os
    gols pró (no mesmo grupo e com os mesmos pontos, a ordem da tabela). Os números: com "campanha" (sem isento, D-295;
    clube -> os números de todos os jogos da edição, _campanha), os da campanha toda, pontos, saldo e gols pró, também
    no mesmo grupo (a ordem da tabela só desempata, RC5-674); sem ela (com isento, D-268), os da
    última fase de liga que todos jogaram. A posição no grupo antes dos pontos (opção C da D-247) foi recusada."""
    seq = {f["grupo"]: k for k, f in enumerate(FASES.get(tp, [])) if f.get("grupo")}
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
        camp_ = campanha if campanha is not None and all(campanha.get(c) for c in cs) else None
        # por jogo só quando os grupos têm tamanhos diferentes (D-263, RC5-673), também com a campanha
        por_jogo = len({linha[c][2] for c in cs}) > 1

        def val(c, k):
            x = camp_[c] if camp_ else linha[c][1]
            v = (x["pontos"] or 0) if k == "p" else ((x["gp"] or 0) - (x["gc"] or 0)) if k == "s" else (x["gp"] or 0)
            return v / (x["jogos"] or 1) if por_jogo else v

        def cmp(a, b):
            if camp_ and len(grupos) > 1:   # D-295 (RC5-674): a campanha toda (pontos, saldo, gols pró), também no mesmo
                # grupo; a ordem da tabela só desempata (num grupo só, a tabela dele, D-02 A e D-74)
                for k in ("p", "s", "g"):
                    if val(a, k) != val(b, k):
                        return -1 if val(a, k) > val(b, k) else 1
                return (linha[a][1]["pos"] or 99) - (linha[b][1]["pos"] or 99)
            if len(grupos) > 1 and val(a, "p") != val(b, "p"):
                return -1 if val(a, "p") > val(b, "p") else 1
            if len(grupos) > 1 and linha[a][0] != linha[b][0]:
                for k in ("s", "g"):
                    if val(a, k) != val(b, k):
                        return -1 if val(a, k) > val(b, k) else 1
            return (linha[a][1]["pos"] or 99) - (linha[b][1]["pos"] or 99)

        saida += sorted(cs, key=cmp_to_key(cmp))
    return saida


def _campanha(grupos_fase: list, jogos: list[dict], pv: int) -> tuple[dict, dict]:
    """D-295 (D-02 A): os números da campanha toda de cada clube (as tabelas das fases de grupos somadas e os jogos do
    mata-mata: a vitória vale pv, o empate 1, a decisão nos pênaltis fica empate) e as fases que ele jogou (para ver o
    isento, D-268). Sem os números de alguma fase, o clube fica sem campanha (None)."""
    camp: dict = {}
    fases_de: dict = defaultdict(set)
    nomes_grupos = {f["fase"] for f, _ in grupos_fase}
    for f, tabs in grupos_fase:
        for t in tabs.values():
            for x in t:
                fases_de[x["clube"]].add(f["fase"])
                if any(x[k] is None for k in ("jogos", "pontos", "gp", "gc")) or x["clube"] in camp and camp[x["clube"]] is None:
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


def classificacao(tp: str, of: dict, grupos_fase: list, sem_numeros: dict, r: dict, I) -> tuple[list, list]:
    camp = of["campeao"]
    jogos = r["jogos"]
    topo, notas = [], {}
    # a campanha toda (D-295): sem isento (os clubes comparados jogaram as mesmas fases), os números dela; com isento, os
    # da última fase de liga que todos jogaram (D-268)
    pv_c = next((I.pontos_vitoria(t) for _, tabs in reversed(grupos_fase) for t in tabs.values() if I.pontos_vitoria(t)),
                None) or 2
    campanha, fases_de = _campanha(grupos_fase, jogos, pv_c)
    sem_isento = lambda cs: campanha if len({frozenset(fases_de.get(c, ())) for c in cs}) <= 1 else None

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
    for fase, nome in ((SF, "semifinalista"), ("Quartas de final", "quartas de final")):   # as quartas: wiki_fases
        # os perdedores (sem a disputa do 3º lugar), pela campanha toda (D-295; com isento, D-268)
        fora_ = [res[1] for s in series(fase) if (res := _vencedor_serie(s, I)) and res[1] not in topo]
        for c in _ordem_eliminados(tp, fora_, grupos_fase, sem_isento(fora_)):
            topo.append(c)
            notas[c] = nome
    if camp and topo and topo[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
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
    ordem_fases = list(enumerate(reversed(grupos_fase)))   # "ordem_clf": a posição entre as fases (o padrão é a da página, da última para a primeira)
    for f, tabs in [ft for _, ft in sorted(ordem_fases, key=lambda kft: kft[1][0].get("ordem_clf", kft[0]))]:
        resto = [x for t in tabs.values() for x in t if x["clube"] not in ordem]
        lin = {x["clube"]: x for x in resto}
        for x in [lin[c] for c in _ordem_eliminados(tp, list(lin), [(f, tabs)], sem_isento(list(lin)))]:
            ordem.append(x["clube"])
            notas.setdefault(x["clube"], f"{f['fase'].lower()}" + (f", {x['pos']}º no grupo" if x["pos"] and f["tipo"] == "grupos" else ""))
    for g, nomes in sem_numeros.items():
        for c in nomes:
            if c not in ordem:
                ordem.append(c)
                notas[c] = f"fase regional ({g}; a RSSSF não tem os resultados)"
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls and all(x[k] is not None for _, _, x in ls) else None
        ajuste = 0
        for _, t, x in ls:
            if "ajuste" in x:   # o ajuste dado pela fonte (wiki_fases: "adjust_points")
                ajuste += x["ajuste"]
                continue
            pv = I.pontos_vitoria(t)
            if pv and x["v"] is not None and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição ou bônus)")
        caiu = c in REBAIXADOS.get(tp, ()) or any(re.search(r"(?i)^relegated|demot", x.get("obs_bruta") or x.get("obs") or "")
                                                  for _, _, x in ls)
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
    r["obs"].append(f"classificação: {txt}, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da "
                    "campanha toda (D-295: todos os jogos da edição; por jogo só quando vêm de grupos de tamanhos "
                    "diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela)" +
                    ("; os números somam as tabelas das fases de grupos (sem o mata-mata)" if len(grupos_fase) > 1 or FI in fases_mm
                     else ""))
    return clf, pub


def fases(tp: str, grupos_fase: list, jogos: list) -> list[tuple]:
    saida = []
    tabs_de = {f["fase"]: (f, tabs) for f, tabs in grupos_fase}
    for f in FASES[tp]:
        if f["fase"] in tabs_de:
            _, tabs = tabs_de[f["fase"]]
            ng = len(tabs) + (len(_SEM.get(tp, ())) if f["fase"] == "Fase regional" else 0)
            saida.append((f["fase"], "liga" if f["tipo"] == "liga" else "grupos", "pontos_corridos", "" if f["tipo"] == "liga" else ng))
        else:
            js = [j for j in jogos if j["fase"] == f["fase"]]
            if js:
                saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


_SEM: dict = {}


def formato(tp: str, r: dict, grupos_fase: list) -> str:
    if tp == "1995/96":
        return "quadrangular final, 4 clubes em turno único (só a fase final, sem os jogos; a primeira fase não é conhecida)"
    partes = []
    for f in FASES[tp]:
        g = next((t for ff, t in grupos_fase if ff["fase"] == f["fase"]), None)
        if g is not None:
            ng = len(g) + (len(_SEM.get(tp, ())) if f["fase"] == "Fase regional" else 0)
            partes.append(f"{f['fase'].lower()}" + ("" if f["tipo"] == "liga" or ng == 1 else f" ({ng} grupos)"))
        elif any(j["fase"] == f["fase"] for j in r["jogos"]):
            partes.append(f["fase"].lower())
    return ", ".join(partes) + (" (abandonada)" if r["of"].get("sem_campeao") else "")
