"""Temporadas da liga cambojana em fases, pela página da RSSSF. Cópia adaptada do coleta/vie-1/parte2.py (o mesmo
mecanismo: o trecho de cada fase, do título "ini" até o título "fim", lido com ler_rsssf.pagina(tp, trecho)).

Dois tipos:
- FASES (edicao): a fase de classificação ("Primeira fase", em turno e returno) e o playoff dos 4 primeiros
  (semifinais, disputa do 3º lugar e final; 2015 em ida e volta; 2017 em escada: 1ª rodada 3º x 4º, semifinal com o 2º,
  final com o 1º). O campeão é o da final. Classificação: final, 3º lugar, semifinalistas (pela posição na primeira
  fase) e depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff). Casos: 2000 sem os
  jogos da primeira fase (só a tabela); 2005 só com o topo da tabela (MANUAL) e parte dos jogos; 2006 com a tabela da
  4ª rodada (a única com números; a liga teve 9 rodadas) e a ordem dos 4 primeiros (ORDEM; os números da classificação
  ficam vazios, SO_ORDEM); 2007 sem playoff, a tabela final só com os jogos, o saldo e os pontos (MANUAL); 2012 com os
  jogos da primeira fase do ogol (a RSSSF só tem a tabela);
- ACUMULADAS (edicao_acumulada): a fase regular e depois um grupo do título (2020, 2021, 2024/25, 2025/26: e um do
  rebaixamento; 2022 e 2023/24: só o Top-4) com os pontos da fase regular. Classificação: a tabela final do grupo do
  título, a do rebaixamento e, quando não há grupo do rebaixamento, o resto da tabela da fase regular, pela posição.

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

PF, SF, TL, FI = "Primeira fase", "Semifinais", "Disputa do 3º lugar", "Final"
R1, SF1 = "Primeira rodada do mata-mata", "Semifinal"
FIM = "list of champions"   # a navegação do fim da página


def _playoff(fim_final: str, sf: str = "Semifinals", final: str = "Final [") -> list[dict]:
    return [{"fase": SF, "tipo": "mata_mata", "ini": sf, "fim": "Third Place Match"},
            {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": final},
            {"fase": FI, "tipo": "mata_mata", "ini": final, "fim": fim_final}]


FASES: dict[str, list[dict]] = {
    "2000": [{"fase": PF, "tipo": "liga", "ini": "CELL Card Premier League", "fim": "Championship Playoff"}]
    + _playoff(FIM),
    "2005": [{"fase": PF, "tipo": "liga", "ini": "Cambodia National Football League", "fim": "Championship Playoff"},
             {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Third Place Match"},
             {"fase": TL, "tipo": "mata_mata", "ini": "Third Place Match", "fim": "Final ["},
             {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Topscorer"}],
    "2006": [{"fase": PF, "tipo": "liga", "ini": "Regular Season", "fim": "Top Final Table"},
             {"fase": SF, "tipo": "mata_mata", "ini": "Semifinals", "fim": "Final ["},
             {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": FIM}],
    "2007": [{"fase": "Liga", "tipo": "liga", "ini": "Premiere League", "fim": "Second League"}],
    "2009": [{"fase": PF, "tipo": "liga", "ini": "Cambodian Premier League 2009", "fim": "Championship Playoff"}]
    + _playoff("Hun Sen Cup 2009", sf="Semifinals ["),
    "2010": [{"fase": PF, "tipo": "liga", "ini": "Metfone C-League 2010", "fim": "Semifinals"}]
    + _playoff("Hun Sen Cup 2010"),
    "2012": [{"fase": PF, "tipo": "liga", "ini": "Regular Stage", "fim": "Championship Playoff", "ogol": True}]
    + _playoff("Hun Sen Cup 2012", sf="Semifinals ["),
    "2013": [{"fase": PF, "tipo": "liga", "ini": "Regular Stage", "fim": "Championship Playoff"}]
    + _playoff("Hun Sen Cup 2012/13", sf="Semifinals ["),
    "2015": [{"fase": PF, "tipo": "liga", "ini": "Regular Stage", "fim": "Championship Playoff"}]
    + _playoff("Hun Sen Cup 2015", final="Final"),
    "2017": [{"fase": PF, "tipo": "liga", "ini": "Regular Stage", "fim": "Promoted:"},
             {"fase": R1, "tipo": "mata_mata", "ini": "Round 1 [", "fim": "Semifinal ["},
             {"fase": SF1, "tipo": "mata_mata", "ini": "Semifinal [", "fim": "Final ["},
             {"fase": FI, "tipo": "mata_mata", "ini": "Final [", "fim": "Hun Sen Cup 2017"}],
}
# a tabela da fase quando a RSSSF não a dá com os números todos: (nome na RSSSF, jogos, v, e, d, gp, gc, pontos, nota)
MANUAL: dict[str, list[tuple]] = {
    # 2005: "Top of Table" depois da 17ª rodada (a última da página; "top-4 enter after 18 rounds championship
    # play-off"); do 6º ao 10º, sem números: o 9º e o 10º pela tabela da 14ª rodada (Kandal 5 pontos, Siem Reap 4;
    # "Relegated: Siem Reap and Kandal"); a ordem do 6º ao 8º não é conhecida (fica a alfabética)
    "2005": [("Khemera", 17, 12, 4, 1, None, None, 40, ""), ("Hello United", 17, 12, 3, 2, None, None, 39, ""),
             ("Military Police", 17, None, None, None, None, None, 33, ""),
             ("Nagacorp FC", 17, None, None, None, None, None, 31, ""),
             ("RCAF", 17, None, None, None, None, None, 25, ""),
             ("General Logistics", None, None, None, None, None, None, None, "ordem do 6º ao 8º desconhecida"),
             ("Koh Kong", None, None, None, None, None, None, None, "ordem do 6º ao 8º desconhecida"),
             ("Royal Navy", None, None, None, None, None, None, None, "ordem do 6º ao 8º desconhecida"),
             ("Kandal", None, None, None, None, None, None, None, "Relegated"),
             ("Siem Reap", None, None, None, None, None, None, None, "Relegated")],
    # 2007: "Final Table" com os jogos, o saldo e os pontos (as vitórias, os empates e as derrotas só do campeão)
    "2007": [("Naga Corp FC", 14, 12, 2, 0, None, None, 38, "saldo +69"), ("Khemara Keyla", 14, None, None, None, None, None, 30, "saldo +37"),
             ("Phnom Penh Empire", 14, None, None, None, None, None, 29, "saldo +41"),
             ("Royal Cambodian Armed Forces FC", 14, None, None, None, None, None, 17, "saldo +12"),
             ("Build Bright University", 14, None, None, None, None, None, 16, "saldo -6"),
             ("Red Eagle FC", 14, None, None, None, None, None, 16, "saldo -11"),
             ("Lion Squad", 14, None, None, None, None, None, 14, "saldo -19"),
             ("Baksey Chamkrong FC", 14, None, None, None, None, None, 3, "saldo -120; Relegated")],
}
# a ordem do topo da tabela final da primeira fase quando a tabela com números não é a final (2006: "Top Final Table")
ORDEM: dict[str, list[str]] = {"2006": ["Phnom Penh United", "Khemera", "Nagacorp FC", "Keila Rith"]}
# a classificação sem os números (a tabela da RSSSF é a da 4ª rodada, de 9)
SO_ORDEM = {"2006"}
# rebaixados que a tabela não marca
REBAIXADOS: dict = {}
# as temporadas com a segunda fase de pontos acumulados
_TR = {"fase": "Segunda fase", "grupo": "Grupo do rebaixamento", "ini": "Relegation Playoff"}
ACUMULADAS: dict[str, list[dict]] = {
    **{tp: [{"fase": PF, "grupo": "", "ini": "Regular Stage", "fim": "Championship Playoff"},
            {"fase": "Segunda fase", "grupo": "Grupo do título", "ini": "Championship Playoff", "fim": "Relegation Playoff"},
            dict(_TR, fim=f"Hun Sen Cup {tp}")]
       for tp in ("2020", "2021", "2024/25", "2025/26")},
    **{tp: [{"fase": PF, "grupo": "", "ini": "Regular Stage", "fim": "Top-4 Playoff"},
            {"fase": "Segunda fase", "grupo": "Grupo do título", "ini": "Top-4 Playoff", "fim": f"Hun Sen Cup {tp}"}]
       for tp in ("2022", "2023/24")},
}
PEN = re.compile(r"(\d+)-(\d+)\s*pen", re.I)


def _trechos(tp: str, fases_: list[dict]) -> list[tuple[dict, list[str]]]:
    linhas = L.texto(tp).split("\n")
    saida, de = [], 0
    for f in fases_:
        ok = lambda k, t: linhas[k].strip().startswith(t) and "|" not in linhas[k]
        i = next(k for k in range(de, len(linhas)) if ok(k, f["ini"]))
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = j
    return saida


def _tabelas(tp: str, trecho: list[str], p: dict) -> list[dict]:
    """A última tabela do trecho (a final)."""
    blocos: list[list[dict]] = []
    for x in p["tabelas"]:
        ant = blocos[-1] if blocos else None
        entre = trecho[ant[-1]["_linha"]:x["_linha"] - 1] if ant else []
        cont = ant and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and \
            (x["pos"] != 1 or x.get("empatado"))
        if cont:
            ant.append(x)
        else:
            blocos.append([x])
    return F._com_clube(blocos[-1], tp) if blocos else []


def _manual(tp: str) -> list[dict]:
    saida = []
    for k, (n, jg, v, e, d, gp, gc, pt, nota) in enumerate(MANUAL[tp], 1):
        saida.append({"pos": k, "nome": n, "clube": F._c(n, tp), "jogos": jg, "v": v, "e": e, "d": d, "gp": gp, "gc": gc,
                      "pontos": pt, "obs": nota, "obs_bruta": nota, "secao": "Top of Table" if tp == "2005" else "Final Table"})
    return saida


def _mata_mata(tp: str, f: dict, p: dict, fid: str) -> list[dict]:
    saida = []
    for x in p["jogos"]:
        txt = f"{x['obs']} {x.get('autores', '')}"
        m, v = F._c(x["mandante"], tp), F._c(x["visitante"], tp)
        perna = 1 if re.match(r"(?i)^first legs?", x["secao"]) else 2 if re.match(r"(?i)^second legs?", x["secao"]) else None
        pen = PEN.search(txt)
        publico, autores = F._publico(x.get("autores", ""))
        if not publico and "att" in x["secao"].lower() + x["linha"].lower():
            publico = F._publico(x["linha"])[0]
        j = F._novo(m, v, x["gm"], x["gv"], x["data"], "RSSSF", fid, fase=f["fase"], perna=perna, publico=publico,
                    autores=autores, obs_fonte=x["obs"], secao=x["secao"], awd=x.get("awd", False), campo=x.get("campo"),
                    entre=x.get("entre"),
                    prorrogacao=bool(re.search(r"(?i)\baet\b|extra time", txt)))   # "[5-3 pen]" sem "aet": direto aos pênaltis
        if pen:
            j["pm"], j["pv"] = int(pen.group(1)), int(pen.group(2))
        saida.append(j)
    return saida


def _conf_ogol(r: dict, I, tp: str) -> None:
    """Placares da RSSSF x ogol (todos os jogos do calendário do ogol)."""
    og = F.ogol(tp, so_liga=False)
    if not og:
        return
    I.conferir([j for j in r["jogos"] if j["fonte"] == "RSSSF"], og, "ogol", r)


def _conf_wiki(r: dict, js: list[dict], tp: str) -> None:
    """Os placares da primeira fase contra a matriz de resultados da Wikipédia (2016 em diante)."""
    wr = F.wiki_resultados(tp)
    if not wr or not js:
        return
    ok = dif = 0
    for j in js:
        w = wr.get((j["mandante"], j["visitante"]))
        if w is None or j.get("awd"):
            continue
        if w == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
    r["conf"]["Wikipédia"] = (ok, dif)


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    liga_f, tab = None, []
    esperados = n_conf = 0
    for o, (f, trecho) in enumerate(_trechos(tp, FASES[tp])):
        p = L.pagina(tp, trecho)
        r["ordem_fase"][f["fase"]] = o
        if f["tipo"] == "mata_mata":
            r["jogos"] += _mata_mata(tp, f, p, fid)
            continue
        liga_f = f
        tab = _manual(tp) if tp in MANUAL else _tabelas(tp, trecho, p)
        if f.get("ogol"):   # 2012: a RSSSF não tem os jogos da primeira fase
            jogos = F.ogol(tp)
            r["fonte_jogos"] = "ogol (primeira fase) e RSSSF (playoff)"
            r["obs"].append("jogos da primeira fase pelo ogol (a RSSSF só tem a tabela); o playoff pela RSSSF")
        else:
            jogos = F.rsssf_jogos(tp, p, todos=True)
        clubes = {x["clube"] for x in tab}
        for j in jogos:
            if not {j["mandante"], j["visitante"]} <= clubes:
                r["difs"].append(f"{f['fase']}: jogo de clube fora da tabela {j['mandante']} x {j['visitante']} ({j['data']})")
                continue
            j.update(fase=f["fase"], grupo="")
            r["jogos"].append(j)
        # conferência: a tabela calculada dos jogos x a da RSSSF
        pv = I.pontos_vitoria(tab) or 3
        r["pv"] = pv
        if all(x["jogos"] is not None for x in tab):
            esp = sum(x["jogos"] for x in tab) // 2
        else:
            esp = None
        js = [j for j in r["jogos"] if j["fase"] == f["fase"]]
        if esp:
            esperados += esp
            n_conf += min(len(js), esp)
            if len(js) > esp:
                r["difs"].append(f"{f['fase']}: {len(js)} jogos para {esp} esperados")
        completa = all(x["v"] is not None and x["gp"] is not None for x in tab)
        if completa and js and esp and len(js) >= esp:
            calc = I.tabela([dict(j, fase="Liga") for j in js], pv)
            for x in tab:
                cc = calc.get(x["clube"], {})
                pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                       "gols_pro": x["gp"], "gols_contra": x["gc"]}
                if any(cc.get(k) != v for k, v in pub.items()):
                    r["difs"].append(f"tabela, {f['fase']}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
        elif js and (not esp or len(js) < esp):
            r["obs"].append(f"{f['fase'].lower()}: {len(js)} jogos na RSSSF" + (f", de {esp}" if esp else "") +
                            " (a página não tem os outros)")
        elif not js:
            r["obs"].append(f"{f['fase'].lower()}: sem os jogos (a RSSSF só tem a tabela)")
    r["esperados"], r["n_conf"] = esperados or None, n_conf
    r["esperados_total"] = (esperados + sum(1 for j in r["jogos"] if j["fase"] != liga_f["fase"])) if esperados else None
    _conf_ogol(r, I, tp)
    _conf_wiki(r, [j for j in r["jogos"] if j["fase"] == liga_f["fase"]], tp)
    # tabela da RSSSF x tabela da Wikipédia
    wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
    for x in tab:
        w = wt.get(x["clube"])
        if w and x["v"] is not None and x["gp"] is not None and \
                (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                             f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    r["clf"], r["pub"] = classificacao(tp, of, liga_f, tab, r, I)
    r["nomes_extra"] = [(x["nome"], x["clube"]) for x in tab] if tp in MANUAL else []
    r["n"] = len(r["clf"])
    r["fases"] = fases(tp, r["jogos"])
    r["formato"] = formato(tp, r, tab)
    return r


def _vencedor_serie(js: list[dict], I) -> tuple[str, str] | None:
    """(vencedor, perdedor) do confronto: no jogo único, pelo placar ou pelos pênaltis; na ida e volta, pelo agregado e
    pelos pênaltis da volta."""
    if not js:
        return None
    js = sorted(js, key=lambda j: (j.get("perna") or 0, j["data"] or ""))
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


def classificacao(tp: str, of: dict, liga_f: dict, tab: list[dict], r: dict, I) -> tuple[list, list]:
    camp = of["campeao"]
    jogos = r["jogos"]
    topo, notas = [], {}
    pos_liga = {x["clube"]: k for k, x in enumerate(tab)}
    for k, n in enumerate(ORDEM.get(tp, [])):   # a ordem do topo da tabela final (2006)
        pos_liga[F._c(n, tp)] = k - 100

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
    for fase, nome in ((SF, "semifinalista"), (SF1, "semifinal"), (R1, "primeira rodada do mata-mata")):
        perdedores = [res[1] for s in series(fase) if (res := _vencedor_serie(s, I)) and res[1] not in topo]
        for c in sorted(perdedores, key=lambda c: pos_liga.get(c, 99)):   # pela posição na primeira fase
            topo.append(c)
            notas[c] = nome
    if camp and topo and topo[0] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({topo[0]})")
    so_ordem = tp in SO_ORDEM
    fonte_pub = f"RSSSF ({L.ARQUIVO[tp][:-5]}: {liga_f['fase']}" + (", tabela depois da 4ª rodada" if so_ordem else "") + ")"
    pub = [{"fase": liga_f["fase"], "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub} for x in tab
           if tp not in MANUAL or x["pontos"] is not None]
    ordem = list(topo) + [x["clube"] for x in sorted(tab, key=lambda x: pos_liga[x["clube"]]) if x["clube"] not in topo]
    linha = {x["clube"]: x for x in tab}
    clf = []
    for i, c in enumerate(ordem, 1):
        x = linha.get(c)
        if x is None:
            r["difs"].append(f"{c} no playoff e fora da tabela da primeira fase")
            continue
        num = (lambda k: None) if so_ordem else (lambda k: x[k])
        ajuste = ""
        pv = r["pv"]
        if not so_ordem and pv and x["v"] is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{c}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = c in REBAIXADOS.get(tp, ()) or bool(re.search(r"(?i)relegated|demot", nota))
        obs = [notas[c]] if c in notas else []
        if so_ordem:   # 2006: o topo pela "Top Final Table"; o resto pela tabela da 4ª rodada
            nomes_topo = [F._c(n, tp) for n in ORDEM[tp]]
            obs.append(f"{nomes_topo.index(c) + 1}º na primeira fase (\"Top Final Table\")" if c in nomes_topo else
                       f"{x['pos']}º na tabela da 4ª rodada (a ordem final da primeira fase não é conhecida)")
        elif liga_f["fase"] != "Liga":
            obs.append(f"{x['pos']}º na primeira fase" if not (tp in MANUAL and x["pontos"] is None) else "primeira fase")
        if tp in MANUAL and re.search(r"saldo|ordem", nota):
            obs.append(re.sub(r";?\s*Relegated", "", nota))
        if (tp, c) in I.REBAIXADO_NOTA:   # o rebaixado que a linha não marca; quem caiu e ficou (CAM1-003)
            caiu = caiu or I.REBAIXADO_NOTA[(tp, c)][0]
            obs.append(I.REBAIXADO_NOTA[(tp, c)][1])
        clf.append({"posicao": i, "clube": c, "jogos": num("jogos"), "vitorias": num("v"), "empates": num("e"),
                    "derrotas": num("d"), "gols_pro": num("gp"), "gols_contra": num("gc"), "pontos": num("pontos"),
                    "ajuste_pontos": ajuste, "situacao": "campeao" if camp and c == camp else "rebaixado" if caiu else "",
                    "fonte": "RSSSF (a ordem pelo playoff e pela primeira fase; os números da primeira fase)"
                    if liga_f["fase"] != "Liga" else "RSSSF (a tabela final)",
                    "observacao": "; ".join(o for o in obs if o)})
    fases_mm = {j["fase"] for j in jogos}
    if FI in fases_mm:
        txt = "campeão e vice pela final, " + ("3º e 4º pela disputa do 3º lugar, " if TL in fases_mm else "") + \
              ("os eliminados do playoff pela posição na primeira fase, " if TL not in fases_mm else "") + \
              "depois a primeira fase, pela posição"
        r["obs"].append(f"classificação: {txt}; os números são os da primeira fase (sem o playoff)" +
                        ("; sem os números (a tabela da RSSSF é a da 4ª rodada; a ordem do topo pela \"Top Final "
                         "Table\" e a do resto pela tabela da 4ª rodada)" if so_ordem else ""))
    return clf, pub


def fases(tp: str, jogos: list) -> list[tuple]:
    saida = []
    for f in FASES[tp]:
        js = [j for j in jogos if j["fase"] == f["fase"]]
        if f["tipo"] == "liga":
            saida.append((f["fase"], "liga", "pontos_corridos", ""))
        elif js:
            saida.append((f["fase"], "mata_mata", "ida_volta" if any(j["perna"] for j in js) else "jogo_unico", ""))
    return saida


def formato(tp: str, r: dict, tab: list) -> str:
    n_pf = sum(1 for j in r["jogos"] if j["fase"] in (PF, "Liga"))
    if FASES[tp][0]["fase"] == "Liga":
        s = f"pontos corridos, {len(tab)} clubes"
    else:
        s = f"primeira fase em pontos corridos ({len(tab)} clubes) e playoff dos 4 primeiros"
        if any(j["fase"] == R1 for j in r["jogos"]):
            s += " em escada (1ª rodada 3º x 4º, semifinal com o 2º, final com o 1º)"
        elif any(j["perna"] for j in r["jogos"] if j["fase"] != PF):
            s += " em ida e volta"
    if not n_pf:
        s += " (a primeira fase sem jogos: só a tabela)"
    elif r["esperados"] and r["n_conf"] < r["esperados"] or tp in MANUAL or tp in SO_ORDEM:
        s += " (jogos incompletos)"
    return s


def edicao_acumulada(of: dict, I) -> dict:
    """ACUMULADAS: a fase regular e a segunda fase em grupos com os pontos acumulados. Classificação: a tabela final do
    grupo do título, a do grupo do rebaixamento (quando há) e o resto da fase regular, pela posição, com os números das
    tabelas da RSSSF (as dos grupos somam as duas fases). Conferência: a tabela de cada grupo contra os jogos das duas
    fases dos clubes dele."""
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "ordem_fase": {PF: 0, "Segunda fase": 1}}
    if tp in I.TEXTO_TEMPORADA:
        r["obs"].append(I.TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fid = L.ARQUIVO[tp][:-5]
    finais: list[tuple[dict, list[dict]]] = []
    for f, trecho in _trechos(tp, ACUMULADAS[tp]):
        p = L.pagina(tp, trecho)
        tab = _tabelas(tp, trecho, p)
        finais.append((f, tab))
        for j in F.rsssf_jogos(tp, p, todos=True):
            j.update(fase=f["fase"], grupo=f["grupo"])
            r["jogos"].append(j)
    pv = I.pontos_vitoria(finais[0][1])
    r["pv"] = pv
    esperados = n_conf = 0
    regular = {x["clube"]: x["jogos"] for x in finais[0][1]}
    for f, tab in finais:
        js = [j for j in r["jogos"] if j["fase"] == PF or j["grupo"] == f["grupo"]] if f["grupo"] else \
            [j for j in r["jogos"] if j["fase"] == PF]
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
    _conf_ogol(r, I, tp)
    # a tabela da Wikipédia (a primeira do artigo: a da fase regular, ou a final dos grupos) x a tabela da RSSSF com o
    # mesmo número de jogos do clube (a da fase regular ou a final do grupo dele)
    linhas_de = defaultdict(list)
    for f, tab in finais:
        for x in tab:
            linhas_de[x["clube"]].append((f, x))
    n_wiki = 0
    for w in F.wiki_tabela(tp):
        par = next(((f, x) for f, x in linhas_de.get(w["clube"], []) if x["jogos"] == w["jogos"]), None)
        if not par:
            continue
        f, x = par
        n_wiki += 1
        if (w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            r["difs"].append(f"tabela RSSSF x Wikipédia ({f['grupo'].lower() or 'fase regular'}), {x['clube']}: {x['jogos']} "
                             f"{x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x {w['jogos']} {w['v']}-{w['e']}-{w['d']} "
                             f"{w['gp']}-{w['gc']}")
    if n_wiki:
        r["conf"]["tabela da Wikipédia"] = (n_wiki, sum(1 for d in r["difs"] if d.startswith("tabela RSSSF x Wikipédia")))
    for j in r["jogos"]:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = I.autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    camp = of["campeao"]
    linhas = [(f, x) for f, tab in finais[1:] for x in sorted(tab, key=lambda y: y["pos"] or 99)]
    nos_grupos = {x["clube"] for _, x in linhas}
    linhas += [(finais[0][0], x) for x in sorted(finais[0][1], key=lambda y: y["pos"] or 99) if x["clube"] not in nos_grupos]
    for i, (f, x) in enumerate(linhas, 1):
        ajuste = x["pontos"] - (pv * x["v"] + x["e"]) if pv else 0
        if ajuste:
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        caiu = re.search(r"(?i)relegat(?!ion playoff)", x.get("obs_bruta") or "")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste or "", "situacao": "campeao" if x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": "RSSSF (a tabela final do grupo, com os pontos das duas fases)" if f["grupo"] else
                         "RSSSF (a tabela da fase regular)",
                         "observacao": f["grupo"].lower() if f["grupo"] else f"fase regular, {x['pos']}º"})
    if camp and r["clf"] and r["clf"][0]["clube"] != camp:
        r["difs"].append(f"o campeão da lista ({camp}) não é o 1º do grupo do título ({r['clf'][0]['clube']})")
    ng = len(finais) - 1
    n1 = len(finais[1][1])
    r["obs"].append(f"classificação: o grupo do título (1º ao {n1}º)" +
                    (f" e o do rebaixamento ({n1 + 1}º ao {len(r['clf'])}º), pelas tabelas finais da RSSSF, que somam "
                     "os jogos da fase regular e os do grupo" if ng == 2 else
                     f", pela tabela final da RSSSF (soma a fase regular e o Top-4), e o resto pela fase regular"))
    r["n"] = len(r["clf"])
    r["fases"] = [(PF, "liga", "pontos_corridos", ""), ("Segunda fase", "grupos", "pontos_corridos", ng)]
    r["formato"] = (f"primeira fase em pontos corridos ({len(finais[0][1])} clubes), segunda fase " +
                    (f"em dois grupos (título, {n1} clubes; rebaixamento, {len(finais[2][1])}) com os pontos da primeira"
                     if ng == 2 else f"com os {n1} primeiros (Top-4) e os pontos da primeira"))
    return r
