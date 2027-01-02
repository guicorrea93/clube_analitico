"""Temporadas de 1986 a 1996 pela Wikipédia em inglês (a RSSSF só tem o campeão, a final e pouco mais): as fases do
artigo da temporada (data/coleta/vie-1/wikipedia/temporadas/<ano>.txt), quase sempre com a fonte da federação (VFF,
"vff.org.vn/uploads/docs/<ano>.pdf"). PARTE 2 da coleta.

O artigo vem em seções: "==First phase==", "==Second phase==", "==Final round==", "==Standings==" (o nível 2 é a fase)
e "===Group A===", "===Quarter-finals===", "===Semi-finals===", "===Third place match===", "===Final===" (o nível 3 é o
grupo ou a rodada do mata-mata). Em cada seção:
- tabela "{{#invoke:sports table" (estilos "WDL": vitórias, empates e derrotas; "WL": sem empates; "WL PK": o empate
  decidido nos pênaltis, "PKwin"/"PKloss", com a vitória nos pênaltis como vitória e a derrota nos pênaltis como empate,
  pelos pontos que o artigo dá, 2 e 1);
- tabela comum só com as posições ("| 1 || [[...|Quân Đội]] || ...", 1990) ou lista ("#[[...]]", em ordem: 1995;
  "*An Giang", "*Hai Quan (Q)", sem a ordem: 1993/94);
- jogos "{{footballbox" (a data, os clubes, o placar, os pênaltis; "(a.e.t.)" é prorrogação).
Os jogos dos grupos que a Wikipédia não tem vêm do PDF da federação (vff.py, pendências de fonte de 25/12/2026), só nos
grupos em que fecham a tabela clube a clube (vff.grupos): 1987 (grupo B da primeira fase, grupo 3 da segunda) e 1989
(grupo B da primeira fase).

Uso como biblioteca: secoes(tp) -> [{"fase", "grupo", "tabela": [...], "posicoes": [...], "ordenada", "jogos": [...]}];
edicao(of, I): a edição no formato do importar.py (com parte2.classificacao); para ver: python coleta/vie-1/wiki_fases.py 1989
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import parte2 as P  # noqa: E402
import vff  # noqa: E402
import wiki as W  # noqa: E402

QF = "Quartas de final"
# os títulos de nível 3 que são rodadas do mata-mata
MATA = {"quarter-finals": QF, "semi-finals": P.SF, "third place match": P.TL, "final": P.FI}
FASE = {"first phase": "Primeira fase", "second phase": P.SF2, "final round": "Fase final", "standings": "Classificação",
        "relegation play-offs": P.RP}
# temporadas desta parte (a RSSSF quase sem dados)
TEMPORADAS = {"1986", "1987", "1989", "1990", "1991", "1992", "1993/94", "1995", "1996"}
# jogos da RSSSF que a Wikipédia não tem: (temporada) -> [(fase, grupo, mandante, visitante, gm, gv, pm, pv, obs)]; o
# empate sem placar ("drw", código comum a, 02/01/2027) vem com gm e gv None e fica "emp" (RESULTADO_SEM_PLACAR)
JOGOS_RSSSF: dict = {
    # 1986: a RSSSF tem os 5 jogos do Cảng Sài Gòn na segunda fase ("Results Saigon Port", fonte: o próprio clube); a
    # tabela da Wikipédia (VFF) fecha com eles no Cảng Sài Gòn
    # (os nomes em inglês da página, já com o clube: Saigon Port, Army Club, Ha Nam Ninh Industry, HCM City Industrial
    # Department, HCM City Custom, HCM City Police)
    "1986": [(P.SF2, "", "Thành phố Hồ Chí Minh", "Thể Công-Viettel", 2, 0, None, None, ""),
             (P.SF2, "", "Thành phố Hồ Chí Minh", "Nam Định", None, None, 4, 1,
              "empate sem placar conhecido (RSSSF: \"Saigon Port drw Ha Nam Ninh Industry [4-1 pen]\"; a página diz só "
              "que foi empate), decidido nos pênaltis (4-1)"),
             (P.SF2, "", "Thành phố Hồ Chí Minh", "Sở Công nghiệp TP Hồ Chí Minh", 2, 1, None, None, ""),
             (P.SF2, "", "Thành phố Hồ Chí Minh", "Hải Quan", 4, 1, None, None, ""),
             (P.SF2, "", "Thành phố Hồ Chí Minh", "Công An TP Hồ Chí Minh (1979)", 1, 0, None, None, "")],
}


def _limpo(v: str) -> str:
    v = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    v = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|<[^>]+>|\{\{[^}]*\}\}|'''?", "", v)
    return v.strip()


def _c(nome: str, tp: str) -> str:
    return F._c(_limpo(nome).strip(" *#"), tp)


def _tabela(b: str, tp: str) -> list[dict]:
    """A tabela do bloco "sports table" (o mesmo de wiki._tabela, com os estilos "WL" e "WL PK")."""
    nomes = W._nomes(b, tp)
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else \
        [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]
    estilo = (re.search(r"\|\s*style\s*=\s*([^\n|]*)", b) or [None, "WDL"])[1].strip()
    # sem "winpoints" na tabela, o do resto do artigo (1989, segunda fase: 2, como na primeira) ou os 3 do módulo
    wp = re.search(r"\|\s*winpoints\s*=\s*(\d+)", b) or re.search(r"\|\s*winpoints\s*=\s*(\d+)", W._texto(tp))
    wp = int(wp.group(1)) if wp else 3

    def num(campo: str, cod: str) -> int:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else 0

    saida = []
    for i, cod in enumerate(ordem, 1):
        if cod not in nomes:
            return []
        v, d = num("win", cod), num("loss", cod)
        # "WL PK" (1989, segunda fase: "the winning team receiving 2 points, while the losing team gets 1 point"): a
        # vitória nos pênaltis conta como vitória e a derrota nos pênaltis como empate (os pontos fecham: 2V + E)
        e = num("PKloss", cod) if "PK" in estilo else num("draw", cod)
        v += num("PKwin", cod) if "PK" in estilo else 0
        aj = num("adjust_points", cod)
        rs = re.search(rf"\|\s*result{i}\s*=\s*([A-Za-z0-9]+)", b)
        st = re.search(rf"\|\s*status_{re.escape(cod)}\s*=\s*([A-Z]+)", b)
        caiu = bool(st and "R" in st.group(1)) or bool(rs and re.match(r"(?i)rel|a2", rs.group(1)))
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "jogos": v + e + d, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod),
                      "pontos": wp * v + (e if "WDL" in estilo or "PK" in estilo else 0) + aj,
                      "ajuste": aj, "obs": "Relegated" if caiu else "", "obs_bruta": "Relegated" if caiu else ""})
    return saida


def _comum(txt: str, tp: str) -> list[tuple[int | None, str]]:
    """As posições da tabela comum ("| 1 || [[...|Quân Đội]] || ...") ou da lista ("#[[...]]", "*Hai Quan (Q)")."""
    saida = []
    for linha in txt.split("\n"):
        m = re.match(r"^\|\s*(\d+)\s*\|\|\s*(.+?)\s*(?:\|\||$)", linha)
        if m:
            saida.append((int(m.group(1)), _c(m.group(2), tp)))
            continue
        m = re.match(r"^([#*])\s*(.+?)\s*(\(Q\))?\s*$", linha)
        if m and not linha.startswith(("*Nguy", "* Nguy")) and "{{goal" not in linha:
            saida.append((len(saida) + 1 if m.group(1) == "#" else None, _c(m.group(2), tp)))
    return saida


def _jogos(txt: str, tp: str, fase: str, grupo: str) -> list[dict]:
    saida = []
    for b in re.findall(r"\{\{\s*footballbox(.*?)\n\}\}", txt, flags=re.S | re.I):
        campo = lambda k: (re.search(rf"\|\s*{k}\s*=\s*([^\n]*)", b) or [None, ""])[1].strip()
        sc = re.search(r"(\d+)\s*[–-]\s*(\d+)", campo("score"))
        if not sc:
            continue
        pen = re.search(r"(\d+)\s*[–-]\s*(\d+)", campo("penaltyscore"))
        data = None
        d = re.search(r"(\d{1,2}) (\w+) (\d{4})", campo("date"))
        if d:
            import datetime
            data = datetime.datetime.strptime(" ".join(d.groups()), "%d %B %Y").date().isoformat()
        aet = bool(re.search(r"(?i)a\.?e\.?t", campo("score")))
        j = F._novo(_c(campo("team1"), tp), _c(campo("team2"), tp), int(sc.group(1)), int(sc.group(2)), data,
                    "Wikipédia", "wikipedia:" + tp, fase=fase, grupo=grupo, prorrogacao=aet or bool(pen),
                    pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None)
        saida.append(j)
    # ida e volta: o mesmo par duas vezes na rodada
    pares = {}
    for j in saida:
        k = frozenset((j["mandante"], j["visitante"]))
        pares.setdefault(k, []).append(j)
    for js in pares.values():
        if len(js) == 2:
            js[0]["perna"], js[1]["perna"] = 1, 2
    return saida


def secoes(tp: str) -> list[dict]:
    t = W._texto(tp)
    t = t[:t.find("== References") if "== References" in t else t.find("==References")]
    partes = re.split(r"(?m)^(=+)\s*([^=\n]+?)\s*\1\s*$", t)
    saida, h2 = [], ""
    for k in range(1, len(partes), 3):
        nivel, titulo, txt = len(partes[k]), partes[k + 1].strip(), partes[k + 2]
        if nivel == 2:
            h2, h3 = titulo, ""
        else:
            h3 = titulo
        fase = MATA.get(h3.lower()) or FASE.get(h2.lower(), h2)
        if fase == "Fase final" and not h3:
            continue
        grupo = re.sub(r"^Group\s+", "Grupo ", h3) if h3 and h3.lower() not in MATA else ""
        tabela = []
        for b in re.findall(r"\{\{#invoke:sports table.*?\n\}\}", txt, flags=re.S | re.I):
            tabela += _tabela(b, tp)
        txt_sem = re.sub(r"\{\{#invoke:sports table.*?\n\}\}|\{\{\s*footballbox.*?\n\}\}", "", txt, flags=re.S | re.I)
        posicoes = [] if tabela else _comum(txt_sem, tp)
        if fase == "Classificação" and tabela:   # 1996: "Standings" com a tabela é a primeira fase (a liga)
            fase = "Primeira fase"
        saida.append({"fase": fase, "grupo": grupo, "tabela": tabela, "posicoes": posicoes,
                      "ordenada": all(p is not None for p, _ in posicoes), "jogos": _jogos(txt, tp, fase, grupo)})
    return saida


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "Wikipédia", "fonte_tabela": "Wikipédia", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    ss = secoes(tp)
    ordem = []
    for s in ss:
        if s["fase"] not in ordem and (s["tabela"] or s["posicoes"] or s["jogos"]):
            ordem.append(s["fase"])
    r["ordem_fase"] = {f: i for i, f in enumerate(ordem)}
    grupos_fase = []
    for f in ordem:
        tabs = {}
        for s in ss:
            if s["fase"] != f:
                continue
            r["jogos"] += s["jogos"]
            linhas = s["tabela"] or [{"pos": p, "clube": c, "nome": c, "jogos": None, "v": None, "e": None, "d": None,
                                      "gp": None, "gc": None, "pontos": None, "obs": "", "obs_bruta": ""}
                                     for p, c in s["posicoes"]]
            if linhas:
                tabs[s["grupo"]] = linhas
                if s["posicoes"] and not s["ordenada"]:
                    r["obs"].append(f"{f.lower()}{', ' + s['grupo'] if s['grupo'] else ''}: a Wikipédia só lista os clubes, "
                                    "sem a ordem")
        if tabs:
            tipo = "grupos" if len(tabs) > 1 or any(tabs) else "liga"
            grupos_fase.append(({"fase": f, "tipo": tipo}, tabs))
    # os jogos dos grupos pelo PDF da federação, quando fecham a tabela do grupo (vff.grupos; pendências de fonte de
    # 25/12/2026): 1987, grupo B da primeira fase e grupo 3 da segunda; 1989, grupo B da primeira fase
    impressas = {(f, g): t for t, f, g in vff.TABELA_IMPRESSA.get(tp, [])}
    for fase, grupo, js in vff.grupos(tp, ss):
        for x in js:
            r["jogos"].append(F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], None, "VFF", f"vff:{vff.ARQUIVO[tp]}",
                                      fase=fase, grupo=grupo, pm=x["pm"], pv=x["pv"], prorrogacao=x["pm"] is not None))
        r["fonte_jogos"] = "Wikipédia e VFF"
        r["obs"].append(f"{fase.lower()}{', ' + grupo if grupo else ''}: os jogos pelo PDF da federação (VFF), que fecham a "
                        "tabela do grupo da Wikipédia" + (" (não a impressa no próprio PDF, que é a que fica: D-287)"
                                                         if (fase, grupo) in impressas else ""))
    # D-287 (30/12/2026): a tabela impressa no PDF da VFF, que fecha por dentro, no lugar da da Wikipédia (D-74)
    fonte_impressa = {}
    for f, tabs in grupos_fase:
        for g in list(tabs):
            titulo = impressas.get((f["fase"], g))
            if not titulo:
                continue
            wp = {x["clube"]: x for x in tabs[g]}
            pv = I.pontos_vitoria(tabs[g]) or 2
            novas = []
            for x in vff.tabela_impressa(tp, titulo, pv):
                assert x["clube"] in wp, (tp, g, x["clube"])
                obs = wp[x["clube"]].get("obs", "")
                novas.append({"pos": x["pos"], "clube": x["clube"], "nome": x["nome"], "jogos": x["jogos"], "v": x["v"],
                              "e": x["e"], "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": x["pontos"],
                              "ajuste": x["ajuste"], "obs": obs, "obs_bruta": obs})
                if x["nota"]:
                    r["obs"].append(f"{f['fase'].lower()}, {g}, {x['clube']}: {x['nota']}")
            muda = [f"{x['clube']} {x['pos']}º (Wikipédia {wp[x['clube']]['pos']}º)" for x in novas
                    if x["pos"] != wp[x["clube"]]["pos"]]
            r["obs"].append(f"{f['fase'].lower()}, {g}: a tabela impressa no PDF da VFF (\"{titulo}\"), que fecha por "
                            f"dentro (D-287, D-74), no lugar da da Wikipédia; a ordem muda: {', '.join(muda) or 'nenhum'}")
            tabs[g] = novas
            r["fonte_tabela"] = "Wikipédia e VFF"
            fonte_impressa[(f["fase"], g)] = f"PDF da VFF (vff.org.vn/uploads/docs/{vff.ARQUIVO[tp]}.pdf, \"{titulo}\")"
    for fase, grupo, m, v, gm, gv, pm, pv, obs in JOGOS_RSSSF.get(tp, []):
        j = F._novo(m, v, gm, gv, None, "RSSSF", F.ler_rsssf.ARQUIVO[tp][:-5], fase=fase, grupo=grupo,
                    pm=pm, pv=pv, prorrogacao=pm is not None, obs=[obs] if obs else [])
        if gm is None:   # "drw": empate sem placar (código comum a)
            j["esp"] = "emp"
        r["jogos"].append(j)
        r["fonte_jogos"] = "Wikipédia e RSSSF"
    if not r["jogos"]:
        r["fonte_jogos"] = "nenhuma"
    # a "Classificação" (1995: a lista em ordem) é a classificação final; senão, a de parte2.classificacao
    final = next((t for f, tabs in grupos_fase if f["fase"] == "Classificação" for t in tabs.values()), None)
    gf = [(f, tabs) for f, tabs in grupos_fase if f["fase"] != "Classificação"]
    tipo_de = {f["fase"]: f["tipo"] for f, _ in grupos_fase}
    P.FASES[tp] = [{"fase": x, "tipo": tipo_de.get(x, "mata_mata")} for x in ordem]   # para parte2.fases e formato
    clf, pub = P.classificacao(tp, of, gf, {}, r, I)
    if final is not None:
        camp = of["campeao"]
        clf = [{"posicao": x["pos"] or i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": "",
                "situacao": "campeao" if x["clube"] == camp else "", "fonte": "Wikipédia (a classificação do artigo)",
                "observacao": ""} for i, x in enumerate(final, 1)]
        r["obs"] = [o for o in r["obs"] if not o.startswith("classificação:")]
        r["obs"].append("classificação: a da Wikipédia (\"Standings\", só a ordem)")
    for f, tabs in gf:
        for g, t in tabs.items():
            if t and t[0]["jogos"] is not None:
                esp = sum(x["jogos"] for x in t) // 2
                js = [j for j in r["jogos"] if j["fase"] == f["fase"] and j["grupo"] == g]
                r["obs"].append(f"{f['fase'].lower()}{', ' + g if g else ''}: {len(js)} dos {esp} jogos")
    r["clf"], r["pub"] = clf, [p for p in pub if p["jogos"] is not None]
    for p in r["pub"]:
        p["fonte"] = fonte_impressa.get((p["fase"], p["grupo"])) or \
            f"Wikipédia (artigo da temporada: {p['fase']}{', ' + p['grupo'] if p['grupo'] else ''})"
    r["n"] = len(clf)
    r["pv"] = next((I.pontos_vitoria(t) for _, tabs in reversed(gf) for t in tabs.values()
                    if t and t[0]["v"] is not None and I.pontos_vitoria(t)), None)
    r["fases"] = P.fases(tp, grupos_fase, r["jogos"])
    r["fases"] = [x for x in r["fases"] if x[0] != "Classificação"]
    r["formato"] = P.formato(tp, r, gf)
    return r


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for s in secoes(sys.argv[1]):
        print(s["fase"], "|", s["grupo"], "| tabela", len(s["tabela"]), "| posicoes", len(s["posicoes"]), s["ordenada"],
              "| jogos", len(s["jogos"]))
        for j in s["jogos"]:
            print("   ", j["data"], j["mandante"], j["gm"], j["gv"], j["visitante"], j["pm"], j["pv"], j["perna"])
