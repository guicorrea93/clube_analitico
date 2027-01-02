"""Parte 2 do irq-1: as temporadas em fases (grupos regionais, fases seguintes e mata-mata), pela página da RSSSF.

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho): as tabelas, as rodadas e as tabelas de confrontos. Nas fases de grupos, o grupo de cada
tabela é o título "Group ..." de cima (fica a última tabela de cada grupo, a final) e o de cada jogo é o dos dois clubes
(as rodadas às vezes misturam os grupos, 2004/05 e 2010/11). Classificação: campeão e vice pela final, 3º e 4º pela
disputa do 3º lugar (ou os semifinalistas), depois cada fase de grupos, da última para a primeira (regra da
D-263 e D-295, 30/12/2026): entre os eliminados na mesma fase (e os perdedores da mesma rodada do mata-mata sem
disputa do 3º lugar), pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm
de grupos de tamanhos diferentes, D-247), o saldo e os gols pró, a posição no grupo só desempata; com isento, pela
última fase de grupos que todos jogaram (D-268); a tabela da última fase, num grupo só, vale (D-74); quem saiu no meio da fase
fica abaixo dos que a jogaram toda (_ordem_eliminados)); os números somam as tabelas das fases de grupos (o mata-mata
fica de fora). Pendências de fonte de 25/12/2026: o mando dos pares com o mesmo clube em casa nos dois jogos pela
matriz do grupo na Wikipédia
(_mando_pela_matriz) e os jogos que faltam na RSSSF de outra fonte (explicacoes.JOGO_A_MAIS).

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
from explicacoes import JOGO_A_MAIS  # noqa: E402

SF, TL, FI = "Semifinais", "Disputa do 3º lugar", "Final"
FASES: dict[str, list[dict]] = {
    "1988/89": [
        {"fase": "Fase regional", "tipo": "grupos", "ini": "Northern Group", "fim": "National Stage"},
        {"fase": "Fase final", "tipo": "grupos", "ini": "National Stage", "fim": "Semifinals [Apr 26]"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals [Apr 26]", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Apr 28]"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Apr 28]", "fim": "Topscorers"},
    ],
    "2003/04": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group 1 (North)", "fim": "The championship was abandoned"},
    ],
    "2004/05": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group 1 (North)", "fim": "Second Phase"},
        {"fase": "Segunda fase", "tipo": "grupos", "ini": "Second Phase", "fim": "Third Phase"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Jul 15"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Jul 15", "fim": "Topscorers"},
    ],
    "2005/06": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group 1 (South)", "fim": "Second Stage"},
        {"fase": "Segunda fase", "tipo": "grupos", "ini": "Second Stage", "fim": "Semifinals"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Jun 24"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Jun 24", "fim": "Topscorers"},
    ],
    "2006/07": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group 1 (South)", "fim": "Elite Stage"},
        {"fase": "Fase de elite", "tipo": "grupos", "ini": "Elite Stage", "fim": "Semifinals [Jul 4"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals [Jul 4", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Jul 6"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Jul 6", "fim": "2005/06"},
    ],
    "2007/08": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group 1 (South)", "fim": "Elite Stage"},
        {"fase": "Fase de elite", "tipo": "grupos", "ini": "Elite Stage", "fim": "Semifinal Qualification Playoff"},
        {"fase": "Repescagem das semifinais", "tipo": "liga", "ini": "Semifinal Qualification Playoff", "fim": "Semifinals",
         "sem_secao": r"(?i)^first place playoff"},
        {"fase": "Desempate da repescagem", "tipo": "mata_mata", "ini": "First Place Playoff", "fim": "Final Table:"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Aug 24"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Aug 24", "fim": "Promoted:"},
    ],
    "2008/09": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "Group 1", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Jul 16"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Jul 16", "fim": "2007/08"},
    ],
    "2009/10": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Elite Stage"},
        {"fase": "Fase de elite", "tipo": "grupos", "ini": "Elite Stage", "fim": "Golden Stage"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Sep 4"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Sep 4", "fim": "Topscorers"},
    ],
    "2010/11": [
        {"fase": "Fase de grupos", "tipo": "grupos", "ini": "Group Stage", "fim": "Playoffs"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final [Aug 15"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [Aug 15", "fim": "Topscorers"},
    ],
    "2014/15": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": "Segunda fase", "tipo": "grupos", "ini": "Second Stage", "fim": "Finals"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Championship Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Championship Final", "fim": "Promoted:"},
    ],
    "2015/16": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Elite League (Dawr Al-Nokhba)"},
        {"fase": "Fase final", "tipo": "liga", "ini": "Elite League (Dawr Al-Nokhba)", "fim": "Iraqi FA Cup"},
    ],
}
# o título do grupo, na coluna 0 ("Group 1 (North)", "Group 3a (Central; ...)", "Northern Group")
GRUPO = re.compile(r"^(?:Group\s+(\w+)(?:\s*\(([^);]*))?|(Northern|Southern|Central|Baghdad|Western|Euphrates)\s+Group)\b")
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


def _trechos(tp: str) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in FASES[tp]:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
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


def _penaltis_cruzada(tp: str, trecho: list[str], jogos: list[dict]) -> None:
    """1988/89, grupo de Bagdá: as disputas de pênaltis no fim da linha da tabela de confrontos ("Jai 7-6", o clube da
    linha em casa) e "*" como prorrogação."""
    cods, nomes, pens = [], [], []
    for l in trecho:
        if re.match(r"^\s{10,}([A-Z][a-z]{2}\s+){4,}", l):
            cods, nomes, pens = re.split(r"\s{2,}(?=[a-z])", l.strip())[0].split(), [], []
            continue
        if not cods or not l[:1].strip() or " xxx" not in l:
            continue
        mand = F._c(l[:25].strip(), tp)
        nomes.append(mand)
        m = re.search(r"\s{2}((?:[A-Z][a-z]{2} \d+-\d+/?)+)\s*$", l)
        pens += [(mand, cod, int(a), int(b)) for cod, a, b in re.findall(r"([A-Z][a-z]{2}) (\d+)-(\d+)", m.group(1))] if m else []
        if len(nomes) == len(cods):
            for mand, cod, a, b in pens:
                vis = nomes[cods.index(cod)]
                for j in jogos:
                    if (j["mandante"], j["visitante"]) == (mand, vis) and j["gm"] == j["gv"]:
                        j["pm"], j["pv"], j["prorrogacao"] = a, b, True   # o empate ia à prorrogação e aos pênaltis
            cods = []
    for j in jogos:   # "*": depois da prorrogação
        if "*" in (j.get("obs_fonte") or ""):
            j["prorrogacao"] = True


def _mando_pela_matriz(tp: str, jogos: list[dict], r: dict) -> None:
    """Os pares com o mesmo clube em casa nos dois jogos (como na RSSSF): o mando pela matriz de resultados do grupo no
    artigo da Wikipédia em inglês (a regra da liga onde a lista da RSSSF não dá o mando certo). Vale quando a matriz tem as
    duas células e elas repetem os dois resultados com um jogo em cada casa; com os dois resultados iguais, o 2º jogo vira
    (o returno). A matriz do grupo é a que tem mais jogos do grupo. Pendência de fonte de 25/12/2026."""
    mats = F.wiki_todas(tp)
    if not mats:
        return
    por_grupo = defaultdict(list)
    for j in jogos:
        if not j.get("cruzada"):   # o jogo dado conta no par (2004/05, 2009/10), mas não vira
            por_grupo[j["grupo"]].append(j)
    n = 0
    for g, js in por_grupo.items():
        m = max(mats, key=lambda x: sum(1 for j in js if (j["mandante"], j["visitante"]) in x))
        por = defaultdict(list)
        for j in js:
            por[(j["mandante"], j["visitante"])].append(j)
        for (a, b), dois in por.items():
            if len(dois) != 2 or (b, a) in por or m.get((a, b)) is None or m.get((b, a)) is None:
                continue
            dois = sorted(dois, key=lambda j: j["data"] or "")
            certos = [k for k in range(2) if (dois[k]["gm"], dois[k]["gv"]) == m[(a, b)]
                      and (dois[1 - k]["gv"], dois[1 - k]["gm"]) == m[(b, a)]]
            if not certos:
                continue
            vira = dois[1 - certos[0]]
            if vira.get("awd"):
                continue
            vira.update(mandante=b, visitante=a, gm=vira["gv"], gv=vira["gm"], inverte_autores=True)
            vira["obs"].append(f"mando pela matriz de resultados da Wikipédia (a RSSSF põe o {a} em casa nos dois jogos)")
            n += 1
    if n:
        r["obs"].append(f"{n} jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa "
                        "nos dois jogos do par)")


def _mata_mata(tp: str, f: dict, p: dict, fid: str) -> list[dict]:
    saida = []
    for x in p["jogos"]:
        txt = f"{x['obs']} {x.get('autores', '')}"
        m, v = F._c(x["mandante"], tp), F._c(x["visitante"], tp)
        perna = 1 if re.match(r"(?i)^first legs?", x["secao"]) else 2 if re.match(r"(?i)^second legs?", x["secao"]) else None
        pen = PEN.search(txt)
        publico, autores = F._publico(x.get("autores", ""))
        j = F._novo(m, v, x["gm"], x["gv"], x["data"], "RSSSF", fid, fase=f["fase"], perna=perna, publico=publico,
                    varios_dias=x.get("varios"),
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
    for o, (f, trecho) in enumerate(_trechos(tp)):
        r["ordem_fase"][f["fase"]] = o
        p = L.pagina(tp, trecho)
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        tabs = _tabelas(tp, trecho, p, f["tipo"])
        if tp == "1988/89" and f["fase"] == "Fase regional":
            for g, nomes in _participantes(tp, trecho).items():
                sem_numeros[g] = nomes
        p["jogos"] = [x for x in p["jogos"] if not (f.get("sem_secao") and re.match(f["sem_secao"], x["secao"]))]
        jogos = F.rsssf_jogos(tp, p, todos=True)
        if tp == "1988/89":
            _penaltis_cruzada(tp, trecho, jogos)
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
        _mando_pela_matriz(tp, [j for j in r["jogos"] if j["fase"] == f["fase"]], r)
        for x in JOGO_A_MAIS.get(tp, []):   # o jogo que falta na RSSSF, de outra fonte (explicacoes.JOGO_A_MAIS)
            if x["fase"] == f["fase"]:
                r["jogos"].append(F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], None, "Wikipédia",
                                          "wikipedia:" + tp, fase=x["fase"], grupo=x["grupo"], obs=[x["motivo"]], no_fim=True))
                r["obs"].append(f"{x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}: {x['motivo']}")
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
    r["esperados_total"] = esperados + sum(1 for j in r["jogos"] if j["fase"] in (SF, TL, FI) or "Desempate" in j["fase"])
    # autores
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"], r["pub"] = classificacao(tp, of, grupos_fase, sem_numeros, r, I)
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


# a disputa do 3º lugar que não foi jogada: (3º, 4º, a nota) pela página (2005/06: "Arbil n/p Quwa Jawiya; NB: cancelled
# due to disqualification Quwa Jawiya")
TL_NAO_JOGADA = {
    "2005/06": ("Erbil", "Al-Quwa Al-Jawiya", "a disputa não foi jogada; a RSSSF: o Al-Quwa Al-Jawiya foi desclassificado"),
}
# as temporadas que ficam com a ordem antiga (a posição no grupo antes dos pontos): 2003/04, uma fase só (os grupos
# regionais), abandonada no meio e sem campeão, com os clubes de 2 a 10 jogos (a D-263 é para as edições em fases)
ORDEM_ANTIGA = {"2003/04"}


def _desistente(x: dict, t: list[dict]) -> bool:
    """Quem saiu no meio da fase: sem posição na tabela ou com menos de 3/4 dos jogos do que mais jogou no grupo."""
    mx = max((y["jogos"] or 0) for y in t)
    return x["pos"] is None or (x["jogos"] is not None and mx > 0 and x["jogos"] < 0.75 * mx)


def _campanha(cs: list[str], linha_de: dict, jogos: list[dict], fases_grupo: set, pv: int) -> tuple[dict, bool, bool]:
    """A campanha dos clubes comparados (D-02 A, D-295, 30/12/2026): a soma das tabelas de todas as fases de grupos da
    edição e dos jogos das fases de mata-mata que todos eles jogaram (o desempate e a repescagem do rebaixamento, que só
    alguns jogam, ficam de fora). Com isento (um deles sem uma fase de grupos que outro jogou, D-268): só a última fase de
    grupos que todos jogaram. Pontos por jogo (e o saldo e os gols pró por jogo) só quando vêm de grupos de tamanhos
    diferentes (D-247, D-263). Devolve {clube: (jogos, pontos, saldo, gols pró)}, por_jogo e isento; None quando falta
    algum número."""
    fases_de = {c: [f["fase"] for f, _, _ in linha_de.get(c, [])] for c in cs}
    if not cs or any(not v for v in fases_de.values()):
        return None, False, False
    comuns = set.intersection(*(set(v) for v in fases_de.values()))
    isento = any(set(v) != comuns for v in fases_de.values())
    usar = set([f for f in fases_de[cs[0]] if f in comuns][-1:]) if isento else comuns
    mm = set()
    if not isento:
        for fase in {j["fase"] for j in jogos} - fases_grupo:
            lados = {c for j in jogos if j["fase"] == fase for c in (j["mandante"], j["visitante"])}
            if all(c in lados for c in cs):
                mm.add(fase)
    camp, sig = {}, set()
    for c in cs:
        ls = [(t, x) for f, t, x in linha_de[c] if f["fase"] in usar]
        if any(x[k] is None for _, x in ls for k in ("jogos", "pontos", "gp", "gc")):
            return None, False, False
        jg, pt, gp, gc = (sum(x[k] for _, x in ls) for k in ("jogos", "pontos", "gp", "gc"))
        for j in jogos:
            if j["fase"] in mm and c in (j["mandante"], j["visitante"]) and j["gm"] is not None:
                a, b = (j["gm"], j["gv"]) if j["mandante"] == c else (j["gv"], j["gm"])
                jg, gp, gc, pt = jg + 1, gp + a, gc + b, pt + (pv if a > b else 1 if a == b else 0)
        camp[c] = (jg, pt, gp - gc, gp)
        sig.add(tuple(len(t) for t, _ in ls))
    return camp, len(sig) > 1, isento


def _chave(v: tuple, por_jogo: bool) -> tuple:
    j, p, s, g = v
    if not por_jogo:
        return p, s, g
    return (p / j, s / j, g / j) if j else (-1.0, -99.0, -99.0)


def _ordem_eliminados(grupos: list[tuple[list[dict], list[dict]]], antiga: bool = False, contexto: tuple | None = None,
                      tabela: bool = False) -> tuple[list[dict], str]:
    """A ordem dos eliminados na mesma fase (D-02, D-247, D-263, D-268, D-295). grupos: (a tabela inteira do grupo, as
    linhas dos clubes a ordenar); contexto: (linha_de, jogos, fases_grupo, pv) para a campanha. Sem isento, pela campanha
    toda (_campanha: pontos, saldo, gols pró; por jogo só entre grupos de tamanhos diferentes); com isento, pela última
    fase de grupos que todos jogaram (D-268); a posição no grupo só desempata; quem saiu no meio da fase (_desistente)
    fica abaixo dos que a jogaram toda. A tabela da última fase da edição, num grupo só, vale como está (tabela=True;
    D-74). Sem os números (só a ordem), ou em ORDEM_ANTIGA: pela posição no grupo, como antes.
    Devolve as linhas e o critério ("campanha", "campanha por jogo", "última fase comum", "tabela" ou "posição")."""
    linhas = [x for _, ls in grupos for x in ls]
    if not linhas:
        return [], ""
    if tabela:
        return sorted(linhas, key=lambda x: x["pos"] if x["pos"] is not None else 99), "tabela"
    pela_pos = sorted(linhas, key=lambda x: (x["pos"] or 99, -(x["pontos"] or 0), -((x["gp"] or 0) - (x["gc"] or 0)),
                                             -(x["gp"] or 0)))
    if antiga or contexto is None or any(x[k] is None for x in linhas for k in ("pontos", "jogos", "gp", "gc")):
        return pela_pos, "posição"
    idx = {id(x): (x["pos"] if x["pos"] is not None else 99, i) for i, (_, ls) in enumerate(grupos) for x in ls}
    saida, crits = [], set()
    for bloco in ([x for t, ls in grupos for x in ls if not _desistente(x, t)],
                  [x for t, ls in grupos for x in ls if _desistente(x, t)]):
        if not bloco:
            continue
        camp, por_jogo, isento = _campanha([x["clube"] for x in bloco], *contexto)
        if camp is None:
            return pela_pos, "posição"
        crits.add("última fase comum" if isento else "campanha por jogo" if por_jogo else "campanha")
        saida += sorted(bloco, key=lambda x: (tuple(-v for v in _chave(camp[x["clube"]], por_jogo)), idx[id(x)]))
    return saida, " e ".join(sorted(crits))


def classificacao(tp: str, of: dict, grupos_fase: list, sem_numeros: dict, r: dict, I) -> tuple[list, list]:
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
    if tp in TL_NAO_JOGADA:
        for c, nome in zip(TL_NAO_JOGADA[tp][:2], ("3º lugar", "4º lugar")):
            if c not in topo:
                topo.append(c)
                notas[c] = f"{nome} ({TL_NAO_JOGADA[tp][2]})"
    perderam = [res[1] for s in series(SF) for res in [_vencedor_serie(s, I)] if res and res[1] not in topo]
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
    # a campanha (D-295): as tabelas das fases de grupos e os jogos dos mata-matas, com os pontos por vitória da edição
    pv = next((I.pontos_vitoria(t) for _, tabs in grupos_fase for t in tabs.values() if I.pontos_vitoria(t)), None) or 2
    contexto = (linha_de, jogos, {f["fase"] for f, _ in grupos_fase}, pv)
    # os semifinalistas sem a disputa do 3º lugar: pela campanha toda, a semifinal incluída (D-295; com isento, D-268)
    if len(perderam) > 1:
        cp, pj, _ = _campanha(perderam, *contexto)
        if cp:
            perderam = sorted(perderam, key=lambda c: tuple(-v for v in _chave(cp[c], pj)))
    for c in perderam:
        topo.append(c)
        notas[c] = "semifinalista"
    ordem, pela_posicao = list(topo), []
    for f, tabs in reversed(grupos_fase):
        resto, crit_f = _ordem_eliminados([(t, [x for x in t if x["clube"] not in ordem]) for t in tabs.values()],
                                     antiga=tp in ORDEM_ANTIGA, contexto=contexto,
                                     tabela=f["fase"] == FASES[tp][-1]["fase"] and len(tabs) == 1)
        if crit_f == "posição" and tp not in ORDEM_ANTIGA:
            pela_posicao.insert(0, f["fase"].lower())
        for x in resto:
            ordem.append(x["clube"])
            nota = f"{f['fase'].lower()}" + (f", {x['pos']}º no grupo" if x["pos"] and f["tipo"] == "grupos" else "")
            t = next(t for t in tabs.values() if x in t)
            if crit_f != "posição" and _desistente(x, t):   # sem os números, não se sabe
                nota += (f"; jogou {x['jogos']} dos {max(y['jogos'] or 0 for y in t)} jogos da fase (saiu no meio): abaixo dos "
                         "que jogaram a fase toda")
            notas.setdefault(x["clube"], nota)
    for g, nomes in sem_numeros.items():
        for c in nomes:
            if c not in ordem:
                ordem.append(c)
                notas[c] = f"fase regional ({g}; a RSSSF não tem os resultados)"
    clf = []
    sem_queda = F.sem_rebaixamento(tp)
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
        caiu = any(re.search(r"(?i)relegat|demot", x.get("obs_bruta") or x.get("obs") or "") for _, _, x in ls)
        if caiu and sem_queda:   # revisão de 30/12/2026, IRQ1-001: "NB: eventually no ... relegated" (2006/07, 2008/09)
            caiu = False
            notas[c] = (notas.get(c, "") + "; " if notas.get(c) else "") + \
                f"a tabela da RSSSF marca \"Relegated\", mas no fim ninguém caiu (RSSSF: \"{sem_queda}\")"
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
            "entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos "
            "jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só "
            "desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo "
            "só, vale como está)" + (f"; sem os números da fase ({', '.join(pela_posicao)}): pela posição no grupo"
                               if pela_posicao else ""))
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
            ng = len(tabs) + (len(_SEM.get(tp, ())) if f["fase"] == "Fase regional" else 0)
            saida.append((f["fase"], "liga" if f["tipo"] == "liga" else "grupos", "pontos_corridos", "" if f["tipo"] == "liga" else ng))
        else:
            js = [j for j in jogos if j["fase"] == f["fase"]]
            if js:
                saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


_SEM = {"1988/89": ("Grupo Norte", "Grupo Centro", "Grupo Sul")}


def formato(tp: str, r: dict, grupos_fase: list) -> str:
    partes = []
    for f in FASES[tp]:
        g = next((t for ff, t in grupos_fase if ff["fase"] == f["fase"]), None)
        if g is not None:
            ng = len(g) + (len(_SEM.get(tp, ())) if f["fase"] == "Fase regional" else 0)
            partes.append(f"{f['fase'].lower()}" + ("" if f["tipo"] == "liga" or ng == 1 else f" ({ng} grupos)"))
        elif any(j["fase"] == f["fase"] for j in r["jogos"]):
            partes.append(f["fase"].lower())
    return ", ".join(partes) + (" (abandonada)" if r["of"].get("sem_campeao") else "")
