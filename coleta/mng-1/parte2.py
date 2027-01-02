"""Temporadas da liga da Mongólia em fases, pela página da RSSSF (cópia adaptada do coleta/kuw-1/parte2.py, o mesmo
mecanismo, que veio do coleta/vie-1/parte2.py):
- FASES (edicao): fase de liga ou de grupos e mata-mata. 1997 (dois turnos em tabela de confrontos, a tabela geral e o
  mata-mata com o HET, que não jogou a liga), 2003, 2007, 2008, 2011 e 2014 (fase regular, semifinais, 3º lugar e
  final), 2004 e 2005 (só o mata-mata; os eliminados antes ficam em ELIMINADOS), 2006 (duas fases de grupos de 4, 3º
  lugar e final), 2009 e 2010 (fase regular, segunda fase em dois grupos de 3, semifinais, 5º lugar em 2009, 3º lugar e
  final), 2013 (fase regular, a disputa da 4ª vaga entre o 4º e o 5º, semifinais, 3º lugar e final);
- ACUMULADAS (edicao_acumulada): a fase regular e depois o grupo do título e o de baixo com os pontos levados (2019 e
  2025/26).

Cada temporada tem em FASES as suas fases, na ordem: o nome, o tipo ("grupos", "liga" ou "mata_mata") e o trecho da
página (do título "ini" até o título "fim", sem contar as linhas de índice com "|"). O trecho é lido com
ler_rsssf.pagina(tp, trecho). Classificação: o mata-mata (final, 3º lugar, semifinais, 5º lugar), depois cada fase, da
última para a primeira (D-02); na mesma fase, pelos pontos dela, o saldo e os gols pró (por jogo só com grupos de tamanhos
diferentes, D-247), sem a posição no grupo antes dos pontos (D-263, D-268, 30/12/2026; a fase de tabela única fica na
ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).

Uso: chamado pelo importar.py (edicao(of, I) e edicao_acumulada(of, I), com I o módulo do importar).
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

SF, TL, FI, Q5, Q4 = "Semifinais", "Disputa do 3º lugar", "Final", "Disputa do 5º lugar", "Disputa da 4ª vaga"
SF2, GT, GR = "Segunda fase", "Grupo do título", "Grupo do rebaixamento"
P1 = "Primeira fase"
_MM_FIM = [
    {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
    {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
]
FASES: dict[str, list[dict]] = {
    # os dois turnos ("First Round" e "Second Round", tabelas de confrontos sem o mando e sem data) e a tabela geral
    # ("Overall Table"); o HET entrou só nas semifinais (a Wikipédia: "It is not clear how they became involved")
    "1997": [
        {"fase": P1, "tipo": "liga", "ini": "First Round", "fim": "Playoffs", "cruzada": True},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final", "fim": "Final Ranking"},
    ],
    "2003": [{"fase": P1, "tipo": "liga", "ini": "Regular Stage", "fim": "Semifinals"}] + _MM_FIM +
            [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Topscorers"}],
    "2004": _MM_FIM + [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "NB:"}],
    "2005": _MM_FIM + [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "NB:"}],
    "2006": [
        {"fase": P1, "tipo": "grupos", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": SF2, "tipo": "grupos", "ini": "Second Stage", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final"},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final", "fim": "2005"},
    ],
    "2007": [{"fase": P1, "tipo": "liga", "ini": "Regular Stage", "fim": "Championship Playoffs"}] + _MM_FIM +
            [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Topscorers"}],
    "2008": [{"fase": P1, "tipo": "liga", "ini": "Regular Stage", "fim": "Semifinals"}] + _MM_FIM +
            [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Topscorer"}],
    "2009": [
        {"fase": P1, "tipo": "liga", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": SF2, "tipo": "grupos", "ini": "Second Stage", "fim": "Third Stage"},
        {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Fifth Place Match"},
        {"fase": Q5, "tipo": "mata_mata", "ini": "Fifth Place Match", "fim": "Third Place Match"},
        {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
        {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Awards"},
    ],
    "2010": [
        {"fase": P1, "tipo": "liga", "ini": "First Stage", "fim": "Second Stage"},
        {"fase": SF2, "tipo": "grupos", "ini": "Second Stage", "fim": "Third Stage"},
    ] + _MM_FIM + [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Tiger Football League"}],
    "2011": [{"fase": P1, "tipo": "liga", "ini": "First Stage", "fim": "Championship Playoff"}] + _MM_FIM +
            [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Champions:"}],
    # a disputa da 4ª vaga do mata-mata entre o 4º e o 5º da fase regular ("Fourth Place Match"; "Ulaanbaatar IS
    # qualified for playoff stage")
    "2013": [
        {"fase": P1, "tipo": "liga", "ini": "Group Stage", "fim": "Fourth Place Match"},
        {"fase": Q4, "tipo": "mata_mata", "ini": "Fourth Place Match", "fim": "Playoff Stage"},
    ] + _MM_FIM + [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "2012"}],
    "2014": [{"fase": P1, "tipo": "liga", "ini": "Group Stage", "fim": "Playoff Stage"}] + _MM_FIM +
            [{"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "National Cup"}],
}
# os eliminados antes do mata-mata sem jogos nem tabela na RSSSF (2004: "Erchim and Mazaalai eliminted in regular
# stage"; 2005: "first round matches eliminated Kharaatsai"): temporada -> ([nomes], nota)
ELIMINADOS: dict = {
    "2004": (["Erchim", "Mazaalai"], "eliminado na fase regular (a RSSSF não tem os jogos nem a tabela; a ordem entre os "
                                     "dois não é conhecida)"),
    "2005": (["Kharaatsai"], "eliminado na primeira fase (a RSSSF não tem os jogos)"),
}
# rebaixados que a tabela não marca: temporada -> {clube: motivo}
REBAIXADOS: dict = {
    "2025/26": {"Khoromkhon": "perdeu a repescagem contra o Erchim (0-1 e 3-4; RSSSF: \"Erchim promoted, Khoromkhon "
                              "relegated\"), que fica fora do pacote"},
}
# a fase regular e o grupo do título e o de baixo com os pontos levados (2019: 10 clubes em turno e returno, depois os 5
# primeiros e os 5 últimos em turno único; 2025/26: 9 clubes, depois os 4 primeiros em turno e returno e os 5 últimos em
# turno único; a tabela final de cada grupo da RSSSF soma as duas fases): edicao_acumulada
ACUMULADAS: dict[str, list[dict]] = {
    "2019": [{"fase": P1, "grupo": "", "ini": "Regular Stage", "fim": "Playoff Stage"},
             {"fase": SF2, "grupo": GT, "ini": "Championship Playoff", "fim": "Relegation Playoff"},
             {"fase": SF2, "grupo": GR, "ini": "Relegation Playoff", "fim": "MFF Tsom"}],
    "2025/26": [{"fase": P1, "grupo": "", "ini": "Regular Stage", "fim": "Championship Playoff (Deed Lig)"},
                {"fase": SF2, "grupo": GT, "ini": "Championship Playoff (Deed Lig)", "fim": "Lower Playoff"},
                {"fase": SF2, "grupo": "Grupo de baixo", "ini": "Lower Playoff", "fim": "Promotion/Relegation Playoff"}],
}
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
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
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


def cruzada_1997(tp: str, trecho: list[str], fid: str) -> list[dict]:
    """1997: as tabelas de confrontos dos dois turnos ("First Round" e "Second Round"; "Clubs  1  2 ...", depois
    "Erchim   -   2:2   4:1 ..."): a linha é o clube, as colunas são os clubes na mesma ordem, e cada casa traz o placar
    do jogo visto pelo clube da linha (a casa simétrica traz o mesmo jogo ao contrário). Um jogo por par em cada turno, sem
    o mando e sem a data: o mandante fica o de cima na tabela de confrontos (a ordem da RSSSF), com a nota."""
    saida, turno = [], None
    i = 0
    while i < len(trecho):
        s = trecho[i].strip()
        if s in ("First Round", "Second Round"):
            turno = s
        if s.startswith("Clubs") and turno:
            linhas = []
            k = i + 1
            while k < len(trecho) and trecho[k].strip():
                m = re.match(r"^(.+?)\s{2,}(-|\d+:\d+)\s+(.*)$", trecho[k].rstrip())
                if not m:
                    break
                cel = [m.group(2)] + m.group(3).split()
                linhas.append((m.group(1).strip(), cel))
                k += 1
            nomes = [F._c(n, tp) for n, _ in linhas]
            for a, (_, cel) in enumerate(linhas):
                for b in range(a + 1, len(linhas)):
                    gm, gv = (int(x) for x in cel[b].split(":"))
                    volta = linhas[b][1][a]
                    j = F._novo(nomes[a], nomes[b], gm, gv, None, "RSSSF", fid, fase=P1, secao=turno,
                                obs_fonte=f"tabela de confrontos ({turno}): {cel[b]}",
                                rodada=None)
                    j["obs"].append(f"{'1º' if turno == 'First Round' else '2º'} turno; sem o mando nem a data (a tabela de "
                                    "confrontos da RSSSF dá os dois lados do placar; o mandante é o de cima nela)")
                    if volta != f"{gv}:{gm}":
                        j["obs"].append(f"a casa simétrica da tabela de confrontos dá {volta}")
                    saida.append(j)
            i = k
            continue
        i += 1
    return saida


def _mata_mata(tp: str, f: dict, p: dict, fid: str) -> list[dict]:
    saida = []
    for x in p["jogos"]:
        txt = f"{x['obs']} {x.get('autores', '')}"
        m, v = F._c(x["mandante"], tp), F._c(x["visitante"], tp)
        perna = x.get("perna") or (1 if re.match(r"(?i)^first legs?", x["secao"]) else
                                   2 if re.match(r"(?i)^second legs?", x["secao"]) else None)
        pen = PEN.search(txt)
        publico, autores = F._publico(x.get("autores", ""))
        j = F._novo(m, v, x["gm"], x["gv"], x["data"], "RSSSF", fid, fase=f["fase"], perna=perna, publico=publico,
                    autores=autores, obs_fonte=x["obs"], secao=x["secao"], awd=x.get("awd", False), campo=x.get("campo"),
                    prorrogacao=bool(re.search(r"(?i)\baet\b|\basdet\b|extra time", txt)) or bool(pen))
        if pen:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        if re.search(r"(?i)\basdet\b", txt):
            j["obs"].append("decidido na prorrogação com gol de ouro (RSSSF: \"asdet\", \"golden goal\")")
        if x.get("incerta") and x["data"]:   # "Third Place Match [Aug 18?]" (2003; D-246, 30/12/2026)
            j["obs"].append(f"data incerta (a página: {x['incerta']})")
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
    esperados = n_conf = 0
    for f, trecho in _trechos(tp):
        p = L.pagina(tp, trecho)
        r["ordem_fase"].setdefault(f["fase"], len(r["ordem_fase"]))
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        tabs = _tabelas(tp, trecho, p, f["tipo"])
        jogos = cruzada_1997(tp, trecho, fid) if f.get("cruzada") else F.rsssf_jogos(tp, p, todos=True)
        grupo_de = {x["clube"]: g for g, t in tabs.items() for x in t}
        novos = []
        for j in jogos:
            gs = {grupo_de.get(j["mandante"]), grupo_de.get(j["visitante"])}
            if len(gs) != 1 or None in gs:
                r["difs"].append(f"{f['fase']}: jogo sem grupo {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            j.update(fase=f["fase"], grupo=gs.pop())
            novos.append(j)
        r["jogos"] += novos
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
            elif not js:
                r["obs"].append(f"{f['fase']}{' ' + g if g else ''}: só a tabela (a RSSSF não tem os {esp} jogos)")
        if grupos_fase and grupos_fase[-1][0]["fase"] == f["fase"]:
            grupos_fase[-1][1].update(tabs)
        else:
            grupos_fase.append((f, tabs))
    r["esperados"], r["n_conf"] = esperados, n_conf
    og = _ogol_lista(tp)   # o ogol tem os jogos de 2013 e 2014
    # 1997: os dois jogos do par ficam com o mesmo mandante (o de cima na tabela de confrontos); a matriz da Wikipédia,
    # que dá um jogo para cada lado, decide qual dos dois fica com o outro mando (o mando de verdade não é conhecido)
    I.mando_repetido(r["jogos"], og, F.wiki_resultados(tp), r)
    _conf_ogol(r, og, I)
    r["esperados_total"] = esperados + sum(1 for j in r["jogos"] if j["fase"] not in {f["fase"] for f, _ in grupos_fase})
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
    """(vencedor, perdedor) do confronto: no jogo único, pelo placar ou pelos pênaltis; na ida e volta, pelo agregado,
    pelos gols fora de casa e pelos pênaltis da volta."""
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
    fa = sum(j["gv"] for j in js if j["visitante"] == a)
    fb = sum(j["gv"] for j in js if j["visitante"] == b)
    if fa != fb:
        return (a, b) if fa > fb else (b, a)
    ult = js[-1]
    if ult["pm"] is not None:
        v = ult["mandante"] if ult["pm"] > ult["pv"] else ult["visitante"]
        return v, b if v == a else a
    return None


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
    for s in series(SF):
        res = _vencedor_serie(s, I)
        if res and res[1] not in topo:
            topo.append(res[1])
            notas[res[1]] = "semifinalista"
    for s in series(Q5):
        res = _vencedor_serie(s, I)
        if res:
            for c, nome in zip(res, ("5º lugar", "6º lugar")):
                if c not in topo:
                    topo.append(c)
                    notas[c] = nome
    if topo and topo[0] != camp:
        if camp:
            r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
        else:   # 2006: sem campeão (a MFF não conta o título); a final fica com a nota
            notas[topo[0]] = "vencedor da final (sem título: a MFF não conta a temporada)"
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
    fases_grupo = {f["fase"] for f, _ in grupos_fase}
    pv_camp = next((I.pontos_vitoria(t) for _, tabs in grupos_fase for t in tabs.values() if I.pontos_vitoria(t)), None) or 3

    def campanha(xs: list[dict], fase_atual: str) -> tuple[dict, bool] | None:
        """D-295 (RC5-597, 02/01/2027): sem isento, a campanha toda dos clubes comparados (as tabelas de todas as fases de
        liga e de grupos que jogaram e os jogos dos mata-matas que todos eles jogaram); com isento (um deles sem uma fase
        que outro jogou), só a fase em que saíram (D-268). Por jogo só com grupos de tamanhos diferentes (D-247). None
        quando falta algum número."""
        cs = [x["clube"] for x in xs]
        fases_de = {c: [f["fase"] for f, _, _ in linha_de.get(c, [])] for c in cs}
        isento = len({tuple(v) for v in fases_de.values()}) > 1
        mm = set()
        if not isento:
            for fase in {j["fase"] for j in jogos} - fases_grupo:
                lados = {c for j in jogos if j["fase"] == fase for c in (j["mandante"], j["visitante"])}
                if all(c in lados for c in cs):
                    mm.add(fase)
        camp_, sig = {}, set()
        for c in cs:
            ls = [(t, x) for f, t, x in linha_de.get(c, []) if not isento or f["fase"] == fase_atual]
            if not ls or any(x[k] is None for _, x in ls for k in ("jogos", "pontos", "gp", "gc")):
                return None
            jg, pt, gp, gc = (sum(x[k] for _, x in ls) for k in ("jogos", "pontos", "gp", "gc"))
            for j in jogos:
                if j["fase"] in mm and c in (j["mandante"], j["visitante"]) and j["gm"] is not None:
                    a, b = (j["gm"], j["gv"]) if j["mandante"] == c else (j["gv"], j["gm"])
                    jg, gp, gc, pt = jg + 1, gp + a, gc + b, pt + (pv_camp if a > b else 1 if a == b else 0)
            camp_[c] = (jg, pt, gp - gc, gp)
            sig.add(tuple(len(t) for t, _ in ls))
        return camp_, len(sig) > 1

    # os eliminados em cada fase, da última para a primeira (D-02: a fase alcançada primeiro). D-263/D-295 (02/01/2027):
    # entre os eliminados na mesma fase, sem isento, a campanha toda (todas as fases de liga e de grupos e os mata-matas
    # que todos jogaram), depois o saldo e os gols pró; com isento, a fase em que saíram (D-268); por jogo só quando vêm
    # de grupos de tamanhos diferentes (D-247); a posição no grupo só desempata. A fase de tabela única fica na ordem da
    # tabela da RSSSF (o desempate oficial; D-74).
    for f, tabs in reversed(grupos_fase):
        resto = [x for t in tabs.values() for x in t if x["clube"] not in ordem]
        if len(tabs) == 1:
            resto.sort(key=lambda x: x["pos"] or 99)
        else:
            cp = campanha(resto, f["fase"]) if resto else None
            if cp:
                v_, por_jogo = cp
                q = (lambda c, i: v_[c][i] / v_[c][0] if v_[c][0] else -99) if por_jogo else (lambda c, i: v_[c][i])
                resto.sort(key=lambda x: (-q(x["clube"], 1), -q(x["clube"], 2), -q(x["clube"], 3), x["pos"] or 99))
            else:
                tam = {len(t) for t in tabs.values() if any(x in resto for x in t)}
                q = (lambda v, x: v / x["jogos"] if x["jogos"] else v) if len(tam) > 1 else (lambda v, x: v)
                resto.sort(key=lambda x: (-q(x["pontos"] or 0, x), -q((x["gp"] or 0) - (x["gc"] or 0), x),
                                          -q(x["gp"] or 0, x), x["pos"] or 99))
        for x in resto:
            ordem.append(x["clube"])
            g = next((g for g, t in tabs.items() if x in t), "")
            notas.setdefault(x["clube"], f"{f['fase'].lower()}" + (f", {g.lower()}, {x['pos']}º" if g and x["pos"] else
                                                                   f", {x['pos']}º" if x["pos"] else ""))
    nomes_el, nota_el = ELIMINADOS.get(tp, ([], ""))
    for n in nomes_el:
        c = F._c(n, tp)
        if c not in ordem:
            ordem.append(c)
            notas[c] = nota_el
    pv_ed = next((I.pontos_vitoria(t) for _, tabs in grupos_fase for t in tabs.values() if I.pontos_vitoria(t)), None)
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        soma = lambda k: sum(x[k] for _, _, x in ls) if ls and all(x[k] is not None for _, _, x in ls) else None
        ajuste = 0
        for _, t, x in ls:
            pv = I.pontos_vitoria(t) or pv_ed
            if pv and x["v"] is not None and x["pontos"] is not None:
                ajuste += x["pontos"] - (pv * x["v"] + x["e"])
        if ajuste:
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) nas tabelas da RSSSF (punição ou bônus)")
        caiu = c in REBAIXADOS.get(tp, ()) or any(re.search(r"(?i)^relegated|demot", x.get("obs") or "") for _, _, x in ls)
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": ajuste or "", "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (fases de liga e de grupos somadas; a ordem pelo mata-mata e pela fase alcançada)",
                    "observacao": notas.get(c, "")})
    fases_mm = {j["fase"] for j in jogos}
    if FI in fases_mm:
        txt = "1º e 2º pela final, " + ("3º e 4º pela disputa do 3º lugar, " if TL in fases_mm else "") + \
              ("os semifinalistas, " if SF in fases_mm and TL not in fases_mm else "") + \
              ("5º e 6º pela disputa do 5º lugar, " if Q5 in fases_mm else "") + "depois cada fase"
    else:
        txt = "cada fase"
    varios = any(len(t) > 1 for _, t in grupos_fase)
    r["obs"].append(f"classificação: {txt}, da última para a primeira (a fase alcançada), e na mesma fase " +
                    ("de grupos pela campanha toda (D-295), pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da "
                     "tabela)" if varios else "pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem "
                     "da tabela)") +
                    ("; os números somam as tabelas das fases de liga e de grupos (sem o mata-mata)" if grupos_fase else ""))
    return clf, pub


def fases(tp: str, grupos_fase: list, jogos: list) -> list[tuple]:
    saida, vistas = [], set()
    tabs_de = {f["fase"]: (f, tabs) for f, tabs in grupos_fase}
    for f in FASES[tp]:
        if f["fase"] in vistas:
            continue
        vistas.add(f["fase"])
        if f["fase"] in tabs_de:
            ff, tabs = tabs_de[f["fase"]]
            unico = ff["tipo"] == "liga" and len(tabs) == 1
            saida.append((f["fase"], "liga" if unico else "grupos", "pontos_corridos", "" if unico else len(tabs)))
        else:
            js = [j for j in jogos if j["fase"] == f["fase"]]
            if js:
                saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


def formato(tp: str, r: dict, grupos_fase: list) -> str:
    partes, vistas = [], set()
    if tp in ELIMINADOS:
        n = len(ELIMINADOS[tp][0]) + len({c for j in r["jogos"] for c in (j["mandante"], j["visitante"])})
        partes.append(f"{n} clubes; fase regular sem os jogos")
    for f in FASES[tp]:
        if f["fase"] in vistas:
            continue
        vistas.add(f["fase"])
        g = next((t for ff, t in grupos_fase if ff["fase"] == f["fase"]), None)
        if g is not None:
            n = sum(len(t) for t in g.values())
            partes.append(f"{f['fase'].lower()}" + (f" ({n} clubes)" if len(g) == 1 else f" ({len(g)} grupos: " +
                          ", ".join(f"{k.lower()}, {len(t)}" for k, t in g.items()) + ")"))
        elif any(j["fase"] == f["fase"] for j in r["jogos"]):
            partes.append(f["fase"].lower())
    return ", ".join(partes)


def _ogol_lista(tp: str) -> list[dict]:
    """Os jogos com placar do calendário do ogol da temporada (todas as fases), para conferir."""
    saida = []
    for o in F._ogol_bruto(tp):
        if o.get("gols_mandante") is None:
            continue
        m, v = F._c(o["mandante"], tp), F._c(o["visitante"], tp)
        if {m, v} & F.ANULADOS.get(tp, set()):
            continue
        saida.append(F._novo(m, v, o["gols_mandante"], o["gols_visitante"],
                             None if (o["data"] or "").startswith("0000") else o["data"], "ogol", f"ogol:{o['id']}"))
    return saida


def _conf_ogol(r: dict, og: list[dict], I) -> None:
    """Placares RSSSF x ogol (o jogo casado pelo par de clubes e pela data mais perto)."""
    if not og:
        return
    outro = I.casar(r["jogos"], og)
    ok = dif = 0
    for j in r["jogos"]:
        x = outro.get(id(j))
        if x and not j.get("awd") and j["gm"] is not None:
            if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
    r["conf"]["ogol"] = (ok, dif)


def edicao_acumulada(of: dict, I) -> dict:
    """2019 e 2025/26 (ACUMULADAS): a fase regular e a segunda fase em dois grupos com os pontos levados.
    Classificação: a tabela final do grupo do título e a do grupo de baixo, com os números das duas fases (os da RSSSF).
    Conferência: a tabela de cada grupo contra os jogos das duas fases dos clubes dele."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {P1: 0, SF2: 1}}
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
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == P1 or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == P1]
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
    og = _ogol_lista(tp)
    wr = F.wiki_resultados(tp)
    I.mando_repetido(r["jogos"], og, wr, r)
    _conf_ogol(r, og, I)
    if wr:
        ok = dif = 0
        for j in r["jogos"]:
            if j["fase"] != P1 or j.get("awd"):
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
        caiu = re.search(r"(?i)relegat", x.get("obs_bruta") or "") and not re.search(r"(?i)playoff", x.get("obs_bruta") or "")
        nota = REBAIXADOS.get(tp, {}).get(x["clube"])
        caiu = caiu or bool(nota)
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)",
                         "observacao": f["grupo"].lower() + (f"; {nota}" if nota else "")})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    n1, n2 = len(finais[1][1]), len(finais[2][1])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º) e o de baixo ({n1 + 1}º ao {n1 + n2}º), pelas "
                    "tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo")
    r["n"] = len(r["clf"])
    r["fases"] = [(P1, "liga", "pontos_corridos", ""), (SF2, "grupos", "pontos_corridos", 2)]

    def turno(tab, n):
        return "turno e returno" if (tab[0]["jogos"] - regular.get(tab[0]["clube"], 0)) == 2 * (n - 1) else "turno único"
    r["formato"] = (f"primeira fase em turno e returno ({len(finais[0][1])} clubes), segunda fase em dois grupos (título, "
                    f"{n1} clubes, em {turno(finais[1][1], n1)}; de baixo, {n2}, em {turno(finais[2][1], n2)}), com os "
                    "pontos da primeira")
    return r
