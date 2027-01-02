"""Temporadas da liga vietnamita em fases (1980 a 1996: grupos, 2ª fase e mata-mata; 2020, 2021 e 2023: o grupo do título
e o do rebaixamento), pela página da RSSSF. Cópia do coleta/jor-1/parte2.py (o mesmo mecanismo). PARTE 2 da coleta:
as fases de cada temporada entram em FASES quando ela for feita (a parte 1 só tem as de tabela única).

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho). Classificação: cada fase, da última para a primeira (regra da
D-263 e D-295 (02/01/2027, RC5-597): entre os eliminados na mesma fase (e os perdedores da mesma rodada do mata-mata
sem disputa do 3º lugar), pela campanha toda (_campanha: todos os jogos da edição, com os do mata-mata; por jogo quando
vêm de grupos de tamanhos diferentes, D-247), o saldo e os gols pró, e a ordem da tabela do grupo só desempata; com
isento (quem não jogou as mesmas fases), pelos pontos da última fase de liga que todos jogaram (D-268); quem saiu no meio
da fase fica abaixo dos que a jogaram toda (_ordem_eliminados); a tabela da última fase, num grupo só, vale como está
(D-02 A, D-74; RC5-643, como no irq-1)); os números somam as tabelas das fases.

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
SF2, RP = "Segunda fase", "Repescagem do rebaixamento"
# 1980 a 1985: as fases da página da RSSSF. "pen": os empates dos grupos decididos nos pênaltis (o vencedor leva os
# pontos da vitória: "sem_gol" em 1984; "com_gol" em 1985, com um gol a mais para o vencedor e um a menos para o
# perdedor, como dizem as notas da RSSSF), para conferir a tabela; "agregada": a "Aggregate Table (all stages)" da
# RSSSF (que conta o empate como empate), que é a classificação final
FASES: dict[str, list[dict]] = {
    "1980": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Championship Playoff"},
        {"fase": "Fase final", "tipo": "liga", "ini": "Championship Playoff", "fim": "Aggregate Table"},
        {"fase": "agregada", "tipo": "agregada", "ini": "Aggregate Table", "fim": "Promoted"},
    ],
    "1981/82": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": SF2, "tipo": "liga", "ini": "Second Stage", "fim": "Aggregate Table"},
        {"fase": "agregada", "tipo": "agregada", "ini": "Aggregate Table", "fim": "A2 Promotion Playoff"},
    ],
    "1982/83": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": SF2, "tipo": "grupos", "ini": "Second Stage", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final", "fim": "Relegation Playoff"},
        {"fase": RP, "tipo": "mata_mata", "ini": "Relegation Playoff", "fim": "Aggregate Table"},
        {"fase": "agregada", "tipo": "agregada", "ini": "Aggregate Table", "fim": "Promoted"},
    ],
    "1984": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": SF2, "tipo": "grupos", "ini": "Second Stage", "fim": "Semifinals", "pen": "sem_gol"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final", "fim": "Relegation Playoff"},
        {"fase": RP, "tipo": "liga", "ini": "Relegation Playoff", "fim": "Aggregate Table", "pen": "sem_gol"},
        {"fase": "agregada", "tipo": "agregada", "ini": "Aggregate Table", "fim": "Promoted"},
    ],
    "1985": [
        {"fase": "Primeira fase", "tipo": "grupos", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": SF2, "tipo": "grupos", "ini": "Second Stage", "fim": "Semifinals", "pen": "com_gol"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Final:"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final:", "fim": "Relegation Playoff"},
        {"fase": RP, "tipo": "liga", "ini": "Relegation Playoff", "fim": "Aggregate Table", "pen": "com_gol"},
        {"fase": "agregada", "tipo": "agregada", "ini": "Aggregate Table", "fim": "National Day"},
    ],
}
# rebaixados que a tabela não marca
REBAIXADOS: dict = {}
# as temporadas com a segunda fase de pontos acumulados (2020 e 2023: a fase regular em turno único, 13 rodadas; depois
# os 8 primeiros no grupo do título e os 6 últimos no do rebaixamento, cada um em turno único, com os pontos da fase
# regular; a tabela final de cada grupo da RSSSF soma as duas fases): edicao_acumulada
ACUMULADAS: dict[str, list[dict]] = {
    tp: [{"fase": "Primeira fase", "grupo": "", "ini": "Regular Stage", "fim": "Championship Playoff"},
         {"fase": "Segunda fase", "grupo": "Grupo do título", "ini": "Championship Playoff", "fim": "Relegation Playoff"},
         {"fase": "Segunda fase", "grupo": "Grupo do rebaixamento", "ini": "Relegation Playoff", "fim": "Cúp QG"}]
    for tp in ("2020", "2023")
}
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
        if tp == "1988/89" and f["fase"] == "Fase regional":
            for g, nomes in _participantes(tp, trecho).items():
                sem_numeros[g] = nomes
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


# a disputa do 3º lugar que não foi jogada: (3º, 4º, a nota) pela página
TL_NAO_JOGADA: dict = {}
# as temporadas que ficam com a ordem antiga (a posição no grupo antes dos pontos)
ORDEM_ANTIGA: set = set()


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
                      campanha: dict | None = None, tabela: bool = False) -> tuple[list[dict], str]:
    """A ordem dos eliminados na mesma fase (D-02, D-247, D-263, D-268, D-295). grupos: (a tabela inteira do grupo, as
    linhas dos clubes a ordenar). Com "campanha" (clube -> os números de todos os jogos da edição, _campanha; sem isento,
    D-295): pelos pontos da campanha toda (por jogo quando eles vêm de grupos de tamanhos diferentes), depois o saldo e os
    gols pró (por jogo também); a ordem da tabela do grupo só desempata. Sem "campanha" (com isento: D-268): pelos pontos
    da fase, o saldo e os gols pró; no mesmo grupo, a ordem da tabela (a posição). Quem saiu no meio da fase (_desistente)
    fica abaixo dos que a jogaram toda. A tabela da última fase da edição, num grupo só, vale como está (tabela=True;
    D-02 A, D-74; RC5-643, 02/01/2027: 1986, a segunda fase que decide o título; a mesma regra do irq-1/parte2.py).
    Sem os números (só a ordem), ou em ORDEM_ANTIGA: pela posição no grupo, como antes. Devolve as linhas e o critério
    ("campanha", "campanha por jogo", "pontos", "pontos por jogo", "tabela" ou "posição")."""
    linhas = [x for _, ls in grupos for x in ls]
    if not linhas:
        return [], ""
    if tabela:
        return sorted(linhas, key=lambda x: x["pos"] if x["pos"] is not None else 99), "tabela"
    if antiga or any(x[k] is None for x in linhas for k in ("pontos", "jogos", "gp", "gc")) or             (campanha is not None and any(campanha.get(x["clube"]) is None for x in linhas)):
        return sorted(linhas, key=lambda x: (x["pos"] or 99, -(x["pontos"] or 0), -((x["gp"] or 0) - (x["gc"] or 0)),
                                             -(x["gp"] or 0))), "posição"
    na_ordem = [(t, sorted(ls, key=lambda x: x["pos"] if x["pos"] is not None else 99)) for t, ls in grupos]
    if campanha is not None:   # D-295: a campanha toda; a ordem da tabela do grupo só desempata
        # por jogo só quando vêm de grupos de tamanhos diferentes (D-263, RC5-673), não pelo número de jogos
        tam = lambda xs: len({len(na_ordem[i][0]) for i, _ in xs}) > 1

        def ordenar(xs: list[tuple[int, dict]]) -> list[dict]:
            pj = tam(xs)
            ch = lambda ix: _chave(campanha[ix[1]["clube"]], pj)

            def cmp(a, b):
                if ch(a)[0] != ch(b)[0]:   # os pontos (por jogo, com grupos de tamanhos diferentes)
                    return -1 if ch(a)[0] > ch(b)[0] else 1
                if ch(a)[1:] != ch(b)[1:]:   # D-295 (RC5-674): o saldo e os gols pró, também no mesmo grupo
                    return -1 if ch(a)[1:] > ch(b)[1:] else 1
                if a[0] == b[0]:   # no mesmo grupo, a ordem da tabela só quando a campanha empata em tudo
                    return (a[1]["pos"] if a[1]["pos"] is not None else 99) - (b[1]["pos"] if b[1]["pos"] is not None else 99)
                return a[0] - b[0]   # o grupo de cima
            return [x for _, x in sorted(xs, key=cmp_to_key(cmp))]
        cheios = [(i, x) for i, (t, ls) in enumerate(na_ordem) for x in ls if not _desistente(x, t)]
        sairam = [(i, x) for i, (t, ls) in enumerate(na_ordem) for x in ls if _desistente(x, t)]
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

    cheios = juntar([[x for x in ls if not _desistente(x, t)] for t, ls in na_ordem])
    sairam = juntar([[x for x in ls if _desistente(x, t)] for t, ls in na_ordem])
    return cheios + sairam, "pontos por jogo" if por_jogo else "pontos"


def _campanha(grupos_fase: list, jogos: list[dict], pv: int) -> tuple[dict, dict]:
    """D-295 (D-02 A): os números da campanha toda de cada clube (as tabelas das fases de grupos somadas e os jogos do
    mata-mata: a vitória vale pv, o empate 1, a decisão nos pênaltis fica empate) e as fases que ele jogou (para ver o
    isento: quem não jogou as mesmas fases dos outros, D-268). Sem os números de alguma fase, o clube fica sem campanha
    (None)."""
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
            if camp.get(c) is None and c in camp:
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
    rodadas = ((SF, "semifinalista"), ("Quartas de final", "quartas de final"))   # as quartas: wiki_fases
    perdedores: dict[str, list[str]] = {}
    for fase, _ in rodadas:
        perdedores[fase] = [res[1] for s in series(fase) for res in [_vencedor_serie(s, I)]
                            if res and res[1] not in topo and all(res[1] not in v for v in perdedores.values())]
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
    # a campanha toda de cada clube (D-295): sem isento, a ordem dos eliminados na mesma fase; com isento, a última fase
    # de liga que todos jogaram (D-268; no mata-mata, D-292)
    pv_c = next((I.pontos_vitoria(t) for _, tabs in reversed(grupos_fase) for t in tabs.values()
                 if t and t[0]["v"] is not None and I.pontos_vitoria(t)), None) or 2
    campanha, fases_de = _campanha(grupos_fase, jogos, pv_c)
    com_isento = []
    # os eliminados na mesma rodada do mata-mata (os semifinalistas sem a disputa do 3º lugar, os das quartas)
    for fase, nome in rodadas:
        perderam = perdedores[fase]
        if len(perderam) > 1:
            sem = _sem_isento(perderam, fases_de)
            if not sem:
                com_isento.append(nome)
            for f, tabs in reversed(grupos_fase):
                de = {x["clube"]: g for g, t in tabs.items() for x in t}
                if all(c in de for c in perderam):
                    ls, _ = _ordem_eliminados([(t, [x for x in t if x["clube"] in perderam]) for t in tabs.values()],
                                              campanha=campanha if sem else None)
                    perderam = [x["clube"] for x in ls]
                    break
        for c in perderam:
            topo.append(c)
            notas[c] = nome
    ordem, pela_posicao = list(topo), []
    for f, tabs in reversed(grupos_fase):
        fora = [x["clube"] for t in tabs.values() for x in t if x["clube"] not in ordem]
        sem = _sem_isento(fora, fases_de)
        if not sem and len(fora) > 1:
            com_isento.append(f["fase"].lower())
        resto, crit_f = _ordem_eliminados([(t, [x for x in t if x["clube"] not in ordem]) for t in tabs.values()],
                                     antiga=tp in ORDEM_ANTIGA, campanha=campanha if sem else None,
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
    crit = ("pela posição no grupo e pelos pontos" if tp in ORDEM_ANTIGA else
            "entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do "
            "mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do "
            "grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, "
            "num grupo só, vale como está)" +
            (f"; com isento ({', '.join(com_isento)}): pelos pontos da última fase que todos jogaram (D-268)"
             if com_isento else "") +
            (f"; sem os números da fase ({', '.join(pela_posicao)}): pela posição no grupo" if pela_posicao else ""))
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


_SEM: dict = {}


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


def edicao_acumulada(of: dict, I) -> dict:
    """2020 e 2023 (ACUMULADAS): a fase regular e a segunda fase em dois grupos com os pontos acumulados. Classificação: a
    tabela final do grupo do título (1º ao 8º) e a do grupo do rebaixamento (9º ao 14º), com os números das duas fases
    (os da RSSSF). Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {"Primeira fase": 0, "Segunda fase": 1}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    finais: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, ACUMULADAS[tp]):
        p = L.pagina(tp, trecho)
        tab = list(_tabelas(tp, trecho, p, "liga").values())[-1]   # a última do trecho: a final
        finais.append((f, tab))
        for j in F.rsssf_jogos(tp, p, todos=True):
            j.update(fase=f["fase"], grupo=f["grupo"])
            r["jogos"].append(j)
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    # conferência: cada tabela final contra os jogos dos clubes dela (a regular: os da 1ª fase; os grupos: as duas fases)
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        clubes = {x["clube"] for x in tab}
        js = [j for j in r["jogos"] if j["fase"] == "Primeira fase" or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == "Primeira fase"]
        esp = sum(x["jogos"] - (regular.get(x["clube"], 0) if f["grupo"] else 0) for x in tab) // 2
        nf = sum(1 for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == f["grupo"])
        esperados += esp
        n_conf += min(nf, esp)
        if nf != esp:
            r["difs"].append(f"{f['fase']}{' ' + f['grupo'] if f['grupo'] else ''}: {nf} jogos para {esp} esperados")
        calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
        for x in tab:
            cc = calc.get(x["clube"], {})
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            if any(cc.get(k) != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {f['fase']} {f['grupo']}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
        for x in tab:
            r["pub"].append({"fase": f["fase"], "grupo": f["grupo"], "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {f['fase']}{', ' + f['grupo'] if f['grupo'] else ''})"})
    r["esperados"], r["n_conf"], r["esperados_total"] = esperados, n_conf, esperados
    # placares RSSSF x ogol (todas as fases do calendário do ogol)
    og = [F._novo(F._c(o["mandante"], tp), F._c(o["visitante"], tp), o["gols_mandante"], o["gols_visitante"], o["data"],
                  "ogol", f"ogol:{o['id']}") for o in F._ogol_bruto(tp) if o.get("gols_mandante") is not None]
    if og:
        outro = I.casar(r["jogos"], og)
        ok = dif = 0
        for j in r["jogos"]:
            x = outro.get(id(j))
            if x:
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif)
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    camp = of["campeao"]
    for i, (f, x) in enumerate([(f, x) for f, tab in finais[1:] for x in sorted(tab, key=lambda y: y["pos"] or 99)], 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)",
                         "observacao": f["grupo"].lower()})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    r["obs"].append("classificação: o grupo do título (1º ao 8º) e o do rebaixamento (9º ao 14º), pelas tabelas finais da "
                    "RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [("Primeira fase", "liga", "pontos_corridos", ""), ("Segunda fase", "grupos", "pontos_corridos", 2)]
    r["formato"] = (f"primeira fase em turno único ({len(finais[0][1])} clubes), segunda fase em dois grupos (título, "
                    f"{len(finais[1][1])} clubes; rebaixamento, {len(finais[2][1])}) com os pontos da primeira")
    return r
