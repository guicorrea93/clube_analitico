"""As temporadas em fases da liga da Coreia do Norte (chamado pelo importar.py; devolve o mesmo dicionário de
importar.edicao):

- 2007: o "technical innovation contest of the A class teams" de fevereiro a março (RSSSF nkor07 e Wikipédia):
  grupos (sem tabela: só "Group A 2. Pyongyang City", "Group B 1. Amrokgang"), semifinais, 3º lugar e final. Entram os
  três jogos com placar; a semifinal "Amrokgang bt Ministry of Light Industry" (só o vencedor) fica de fora, com a nota.
  Classificação: os quatro do mata-mata, sem números.
- 2011: o quadrangular final dos 4 primeiros, em novembro (RSSSF nkor2011 e Wikipédia, a mesma tabela, sem os jogos).
- 2012: o 12º Festival Esportivo do Povo, em outubro (só a Wikipédia): Primeira fase em dois grupos (tabelas e jogos
  dos resultados conhecidos, sem as datas), semifinais, 3º lugar e final (com os autores dos gols). Classificação: os
  quatro do mata-mata e depois os outros pelos pontos, o saldo e os gols pró por jogo (grupos de 8 e de 9; D-263 e
  D-247, 30/12/2026: a posição no grupo não vem antes dos pontos), com os números das tabelas dos grupos (os jogos do mata-mata não entram nos números, como no kuw-1).
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402

TEMPORADAS = {"2007", "2011", "2012"}
FASES_MM = {"Semifinais": "Semi-finals", "Disputa do 3º lugar": "Third-place match", "Final": "Final"}


def _r(of: dict) -> dict:
    return {"of": of, "tp": of["temporada"], "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [],
            "conf": {}, "fonte_jogos": "nenhuma", "fonte_tabela": "", "pv": None, "esperados": None, "formato": "",
            "n": 0}


def _linha(pos, clube, x=None, sit="", fonte="", obs=""):
    x = x or {}
    pts = 3 * x["v"] + x["e"] if x.get("v") is not None else x.get("pontos")
    return {"posicao": pos, "clube": clube, "jogos": x.get("jogos"), "vitorias": x.get("v"), "empates": x.get("e"),
            "derrotas": x.get("d"), "gols_pro": x.get("gp"), "gols_contra": x.get("gc"), "pontos": pts, "ajuste_pontos": "",
            "situacao": sit, "fonte": fonte, "observacao": obs}


def edicao(of: dict, imp) -> dict:
    tp = of["temporada"]
    r = _r(of)
    r["obs"].append(imp.NOTAS[tp])
    if tp == "2007":
        fid = F.ler_rsssf.ARQUIVO[tp][:-5]
        jogos = [
            F._novo("Pyongyang City", "Kigwancha", 2, 1, None, "RSSSF", fid, fase="Semifinais", nomes=("Pyongyang", "Kigwancha"),
                    obs=["RSSSF: \"Pyongyang 2-1 Kigwancha\"; a Wikipédia também"]),
            F._novo("Kyonggongopsong", "Kigwancha", 3, 1, None, "RSSSF", fid, fase="Disputa do 3º lugar", nomes=("Light Industry", "Kigwancha"),
                    obs=["RSSSF: \"Light Industry 3-1 Kigwancha\"; a Wikipédia também"]),
            F._novo("Pyongyang City", "Amnokgang", 2, 0, None, "RSSSF", fid, fase="Final", nomes=("Pyongyang", "Amrokgang"),
                    obs=["RSSSF: \"Pyongyang 2-0 Amrokgang\"; a Wikipédia também"]),
        ]
        # o texto da RSSSF confirma os três jogos (conferência da leitura)
        txt = F.ler_rsssf.texto(F.ler_rsssf.ARQUIVO[tp])
        for linha in ("Pyongyang        2-1 Kigwancha", "Light Industry   3-1 Kigwancha", "Pyongyang        2-0 Amrokgang",
                      "Amrokgang        bt  Ministry of Light Industry"):
            if linha not in txt:
                raise SystemExit(f"2007: a página da RSSSF mudou (não achei {linha!r})")
        r["obs"].append("a semifinal Amnokgang x Kyonggongopsong (\"Amrokgang bt Ministry of Light Industry\") só tem o "
                        "vencedor, o Amnokgang: fica de fora; dos grupos só se sabe \"Group A 2. Pyongyang City\" e "
                        "\"Group B 1. Amrokgang\"")
        r["jogos"], r["fonte_jogos"] = jogos, "RSSSF"
        r["fases"] = [("Semifinais", "mata_mata", "jogo_unico", ""), ("Disputa do 3º lugar", "mata_mata", "jogo_unico", ""),
                      ("Final", "mata_mata", "jogo_unico", "")]
        fonte = "RSSSF (nkor07: semifinais, 3º lugar e final; a ordem pelo mata-mata)"
        r["clf"] = [_linha(1, "Pyongyang City", sit="campeao", fonte=fonte, obs="campeão"),
                    _linha(2, "Amnokgang", fonte=fonte, obs="vice"),
                    _linha(3, "Kyonggongopsong", fonte=fonte, obs="3º lugar"),
                    _linha(4, "Kigwancha", fonte=fonte, obs="4º lugar")]
        r["fonte_tabela"] = "RSSSF"
        r["n"] = 4
        r["formato"] = ("grupos, semifinais, disputa do 3º lugar e final (só os jogos do mata-mata, menos uma semifinal "
                        "sem placar)")
        return r
    if tp == "2011":
        tab = F.rsssf_tabela(tp, "Final Table")
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for x in tab:
            w = wt.get(x["clube"])
            if not w or (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}")
        r["conf"]["tabela da Wikipédia"] = (len(tab) - len(r["difs"]), len(r["difs"]))
        fid = F.ler_rsssf.ARQUIVO[tp][:-5]
        r["pub"] = [{"fase": "Quadrangular final", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                     "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                     "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: Final Table)"} for x in tab]
        r["clf"] = [_linha(x["pos"], x["clube"], x, sit="campeao" if x["clube"] == of["campeao"] else "",
                           fonte=f"RSSSF ({fid}: quadrangular final de novembro)", obs="quadrangular final") for x in tab]
        r["fases"] = [("Quadrangular final", "liga", "pontos_corridos", "")]
        r["fonte_tabela"], r["pv"], r["n"] = "RSSSF", 3, len(tab)
        r["formato"] = "seis torneios ao longo do ano e quadrangular final dos 4 primeiros (só a tabela do quadrangular)"
        return r
    if tp == "2012":
        tabs = {g: F.wiki_tabela(tp, f"Group {g}") for g in ("A", "B")}
        cx = F.wiki_caixas(tp)
        jogos = []
        secao_fase = {"Group A": ("Primeira fase", "Grupo A"), "Group B": ("Primeira fase", "Grupo B"),
                      "Semi-finals": ("Semifinais", ""), "Third-place match": ("Disputa do 3º lugar", ""), "Final": ("Final", "")}
        for c in cx:
            fase, grupo = secao_fase[c["secao"]]
            j = F._novo(c["mandante"], c["visitante"], c["gm"], c["gv"], c["data"], "Wikipédia", "wikipedia:2012",
                        fase=fase, grupo=grupo,
                        obs=[] if c["data"] else [f"sem o dia (Wikipédia: \"{c['data_texto'] or 'outubro de 2012'}\")"])
            g1, g2 = F.gols_wiki(c["gols1"]), F.gols_wiki(c["gols2"])
            if g1 is not None and g2 is not None and (len(g1), len(g2)) == (c["gm"], c["gv"]):
                j["gols"] = [{"clube": cl, "jogador": n, "minuto": mi, "acrescimo": None, "tipo": ti, "fonte": "Wikipédia"}
                             for cl, gs in ((c["mandante"], g1), (c["visitante"], g2)) for n, mi, ti in gs]
            jogos.append(j)
        # as tabelas dos grupos são a soma dos resultados conhecidos: conferência
        calc = imp.tabela([dict(j, fase="Liga") for j in jogos if j["fase"] == "Primeira fase"], 3)
        ok = dif = 0
        for g, tab in tabs.items():
            for x in tab:
                cc = calc.get(x["clube"])
                if cc and (cc["jogos"], cc["vitorias"], cc["empates"], cc["derrotas"], cc["gols_pro"], cc["gols_contra"]) == \
                        (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"tabela, {x['clube']}: Wikipédia {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']}, "
                                     f"jogos {cc and (cc['jogos'], cc['vitorias'], cc['empates'], cc['derrotas'], cc['gols_pro'], cc['gols_contra'])}")
        r["conf"]["tabelas dos grupos x jogos"] = (ok, dif)
        r["jogos"], r["fonte_jogos"] = jogos, "Wikipédia"
        r["fases"] = [("Primeira fase", "grupos", "pontos_corridos", 2), ("Semifinais", "mata_mata", "jogo_unico", ""),
                      ("Disputa do 3º lugar", "mata_mata", "jogo_unico", ""), ("Final", "mata_mata", "jogo_unico", "")]
        r["pub"] = [{"fase": "Primeira fase", "grupo": f"Grupo {g}", "posicao": x["pos"], "nome_fonte": x["nome"],
                     "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                     "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": 3 * x["v"] + x["e"],
                     "fonte": f"Wikipédia (artigo da temporada: Group {g}, resultados conhecidos)"} for g, tab in tabs.items() for x in tab]
        grupo_de = {x["clube"]: (g, x) for g, tab in tabs.items() for x in tab}
        # os números da classificação são os dos jogos conhecidos da primeira fase (a tabela da Wikipédia dá 5 gols pró
        # a menos ao Maebong e ao Rimyongsu; os jogos fecham os gols contra de todos e os pró dos outros 15)
        num = {c: {"jogos": x["jogos"], "v": x["vitorias"], "e": x["empates"], "d": x["derrotas"], "gp": x["gols_pro"],
                   "gc": x["gols_contra"]} for c, x in calc.items()}
        topo = [(of["campeao"], "campeão"), (of["vice"], "vice"), (of["terceiro"], "3º lugar"),
                ("Maebong", "4º lugar")]
        fonte = ("Wikipédia (os resultados conhecidos da primeira fase; a ordem pelo mata-mata e, entre os eliminados na "
                 "primeira fase, pelos pontos por jogo)")
        clf = [_linha(k, c, num[c], sit="campeao" if k == 1 else "", fonte=fonte, obs=o) for k, (c, o) in enumerate(topo, 1)]
        # D-263/D-247 (30/12/2026): os eliminados na primeira fase pelos pontos, o saldo e os gols pró por jogo (os grupos
        # têm 8 e 9 clubes), sem a posição no grupo antes dos pontos (a opção C, recusada); a posição só no empate
        tam = {len(tab) for tab in tabs.values()}
        pj = (lambda v, c: v / num[c]["jogos"] if num[c]["jogos"] else v) if len(tam) > 1 else (lambda v, c: v)
        resto = sorted((x for x in grupo_de if x not in {c for c, _ in topo}),
                       key=lambda c: (-pj(3 * num[c]["v"] + num[c]["e"], c), -pj(num[c]["gp"] - num[c]["gc"], c),
                                      -pj(num[c]["gp"], c), grupo_de[c][1]["pos"]))
        for c in resto:
            g, x = grupo_de[c]
            clf.append(_linha(len(clf) + 1, c, num[c], fonte=fonte, obs=f"primeira fase, {x['pos']}º no grupo {g}"))
        r["clf"], r["fonte_tabela"], r["pv"], r["n"] = clf, "Wikipédia", 3, len(clf)
        r["formato"] = (f"primeira fase em 2 grupos ({len(tabs['A'])} e {len(tabs['B'])} clubes), semifinais, disputa do 3º "
                        "lugar e final (só os resultados conhecidos da primeira fase)")
        return r
    raise SystemExit(f"parte2: temporada sem regra: {tp}")
