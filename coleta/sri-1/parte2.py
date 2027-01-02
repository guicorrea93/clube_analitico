"""Temporadas da liga do Sri Lanka em fases, pela página da RSSSF.

- 1988: dois grupos da Division 1 da Colombo Football League e a final (04/03/1989: Old Bens 2-0 Saunders). As
  semifinais não são conhecidas ("other sources report York SC as champions but they must have lost to Saunders in the
  semifinals").
- 1989 (página "1988/89"): Super League com dois grupos ("Pool A" e "Pool B") em tabela de confrontos de turno único
  (um jogo por par, sem data e sem mando; parte2.cruzada), semifinais e final (21/05/1989, Saunders 3-2 Renown). A
  semifinal Saunders 3-3 Ratnam foi dada ao Saunders ("Ratnam refused to (continue?) play").
- 1997/98: a primeira fase em dois grupos (o grupo A completo, sem os gols; do B só os dois primeiros) e o quadrangular
  final ("Championship Playoff of Final Four": semifinais e final, Ratnams campeão nos pênaltis).
- 1998/99: a fase de liga de 20 clubes em turno único (a tabela e uns 30 jogos), semifinais dos 4 primeiros e final.
- 2007 e 2008: o Segment A em dois grupos de 6 em turno e returno ("Segment A One/Two", "Segment A-I/A-II"), semifinais
  e final.
- 2009: dois grupos de 6 (turno e returno), semifinais e final (o 1º jogo abandonado pela chuva; a final repetida em
  27/11, 2-2 e 3-1 nos pênaltis).
- 2013: dois grupos de 10 (turno e returno, com jogos não disputados no fim), quartas, semifinais e final.
- 2015 e 2016/17: dois grupos (turno único) e o Super 8 (turno único). Em 2015 o Super 8 começa com os pontos de bônus da
  primeira fase ("[3]", pela posição no grupo; ajuste_pontos).
Classificação: o campeão e o vice pela final; depois a fase alcançada (D-02, D-263): os perdedores de cada mata-mata
(da semifinal para trás); nas temporadas com o Super 8, a tabela do Super 8; depois os outros da primeira fase. Entre os
eliminados na mesma fase, sem isento (D-295, 02/01/2027, SRI1-003), pela campanha toda (_campanha: a tabela da primeira
fase e os jogos do mata-mata; a decisão nos pênaltis conta como empate; o jogo dado sem placar, como vitória sem gols),
por jogo só quando os grupos têm tamanhos diferentes (D-263, RC5-673), depois o saldo e os gols pró (RC5-674; a ordem
da tabela do grupo só quando a campanha empata em tudo); com isento (quem não jogou as mesmas fases), pelos pontos da primeira fase (a última fase de liga que todos
jogaram, D-268). A posição no grupo antes dos pontos (opção C da D-247) foi recusada. Mudam 2007 (Negombo Youth 3º, New
Young's 4º: os dois com 23 pontos em 11 jogos, +13 e +10). Em 2013 os dois grupos têm 10 clubes: pontos crus (D-263,
RC5-673), Upcountry Lions 11º (22 pontos em 18 jogos) e Saunders 12º (21 em 16; os jogos que faltavam no grupo A não
foram disputados). Os números somam as tabelas das fases de liga e de grupos (sem
o mata-mata).

Uso: trechos(tp) -> [(fase, linhas)]; edicao(of, I) -> o mesmo dicionário de importar.edicao (I é o importar).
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

PF, QF, SF, FI, S8 = "Primeira fase", "Quartas de final", "Semifinais", "Final", "Super 8"
FASES: dict[str, list[dict]] = {
    "1988": [{"fase": PF, "tipo": "grupos", "ini": r"^Division 1$", "fim": r"^Final Division 1"},
             {"fase": FI, "tipo": "mata_mata", "ini": r"^Final Division 1", "fim": r"^Old Bens SC champions 1988"}],
    "1989": [{"fase": PF, "tipo": "grupos", "ini": r"^Super League 1989", "fim": r"^Semifinals$"},
             {"fase": SF, "tipo": "mata_mata", "ini": r"^Semifinals$", "fim": r"^Final \["},
             {"fase": FI, "tipo": "mata_mata", "ini": r"^Final \[", "fim": r"^Bristol FA Cup Final"}],
    "1997/98": [{"fase": PF, "tipo": "grupos", "ini": r'^"Bristol League"$', "fim": r"^Championship Playoff of Final Four"},
                {"fase": SF, "tipo": "mata_mata", "ini": r"^Semifinals \[", "fim": r"^Final \["},
                {"fase": FI, "tipo": "mata_mata", "ini": r"^Final \[", "fim": r"^Bristol Cup 1997/98"}],
    "1998/99": [{"fase": PF, "tipo": "liga", "ini": r'^"Bristol League"$', "fim": r"^Semifinals \["},
                {"fase": SF, "tipo": "mata_mata", "ini": r"^Semifinals \[", "fim": r"^Final \["},
                {"fase": FI, "tipo": "mata_mata", "ini": r"^Final \[", "fim": r"^Sri Lanka Cup 1998/99"}],
    "2007": [{"fase": PF, "tipo": "grupos", "ini": r"^Segment A$", "fim": r"^Semifinals \["},
             {"fase": SF, "tipo": "mata_mata", "ini": r"^Semifinals \[", "fim": r"^Final \["},
             {"fase": FI, "tipo": "mata_mata", "ini": r"^Final \[", "fim": r"^Topscorer:"}],
    "2008": [{"fase": PF, "tipo": "grupos", "ini": r"^Segment A$", "fim": r"^Semifinals$"},
             {"fase": SF, "tipo": "mata_mata", "ini": r"^Semifinals$", "fim": r"^Final \["},
             {"fase": FI, "tipo": "mata_mata", "ini": r"^Final \[", "fim": r"^Topscorers:"}],
    "2009": [{"fase": PF, "tipo": "grupos", "ini": (r"^Dialog Champions League 2009$", 2), "fim": r"^Semifinals$"},
             {"fase": SF, "tipo": "mata_mata", "ini": r"^Semifinals$", "fim": r"^Final$"},
             {"fase": FI, "tipo": "mata_mata", "ini": r"^Final$", "fim": r"^Topscorer:"}],
    "2013": [{"fase": PF, "tipo": "grupos", "ini": r"^Group Stage$", "fim": r"^Knockout Stage$"},
             {"fase": QF, "tipo": "mata_mata", "ini": r"^Quarterfinals$", "fim": r"^Semifinals$"},
             {"fase": SF, "tipo": "mata_mata", "ini": r"^Semifinals$", "fim": r"^Final \["},
             {"fase": FI, "tipo": "mata_mata", "ini": r"^Final \[", "fim": r"^FA Cup 2013/14$"}],
    "2015": [{"fase": PF, "tipo": "grupos", "ini": r"^Group Stage$", "fim": (r"^Championship Playoff \(Super 8\)$", 1)},
             {"fase": S8, "tipo": "liga", "ini": r"^Championship Playoff \(Super 8\)$", "fim": r"^FA Cup 2015/16$"}],
    "2016/17": [{"fase": PF, "tipo": "grupos", "ini": r"^Group Stage$", "fim": (r"^Championship Playoff \(Super 8\)$", 1)},
                {"fase": S8, "tipo": "liga", "ini": r"^Championship Playoff \(Super 8\)$", "fim": r"^FA Cup 2016/17$"}],
}
ORDEM_FASE = {PF: 0, QF: 1, SF: 2, FI: 3, S8: 1}
TEXTO = {
    "1988": "a Division 1 da Colombo Football League em dois grupos (A com 7 clubes, B com 6, turno único) e a final, "
            "jogada em 04/03/1989 (\"season is 1988 but finished late\"); as semifinais não são conhecidas; a RSSSF dá "
            "o título ao Old Bens (\"Old Bens SC champions 1988. NB: other sources report York SC as champions but they "
            "must have lost to Saunders in the semifinals\"), decisão do Guilherme de 23/12/2026; a classificação "
            "depois dos dois finalistas segue a posição no grupo e os pontos",
    "1989": "a Super League de 1989, organizada pela Colombo Football League (a página da RSSSF se chama \"1988/89\"): "
            "dois grupos (\"Pool A\" com 5 clubes e \"Pool B\" com 4, turno único, em tabela de confrontos: sem data e "
            "sem o mando, o mandante é só o clube da linha), semifinais e final (21/05/1989, Sugathadasa Stadium); na "
            "semifinal Saunders 3-3 Ratnam o jogo foi dado ao Saunders (\"Ratnam refused to (continue?) play\")",
    "1997/98": "a Bristol League em dois grupos (A com 9 clubes, turno único; do grupo B a RSSSF só dá os dois "
               "primeiros, Renown e Air Force) e o quadrangular final (\"Championship Playoff of Final Four\"): "
               "semifinais em 01/08/1998 e final em 09/08/1998 (Ratnams 0-0 Saunders, 3-0 nos pênaltis); a RSSSF põe "
               "\"Renown SC (Kandy)\" na semifinal, mas o Renown é de Colombo (a lista de campeões: \"Renown SC "
               "(Colombo)\")",
    "1998/99": "a Bristol League em turno único com 20 clubes (o norte, sob controle dos separatistas tâmeis, não jogou), "
               "semifinais dos 4 primeiros (07/12/1999, Sugathadasa Stadium) e final (11/12/1999); a RSSSF tem uns 30 "
               "jogos da fase de liga (\"[others unknown]\"; \"[some results have been appealed against]\")",
    "2007": "o \"Kit Premier League\" 2007 (a página da RSSSF se chama \"2007/08\"; a lista de campeões, \"2007/08\"; "
            "rótulo \"2007\", o ano civil da liga, decisão do Guilherme de 23/12/2026): o Segment A em dois grupos de 6 "
            "(turno e returno), semifinais dos dois primeiros de cada grupo e final (07/11/2007)",
    "2008": "o \"Dialog Premier League\" 2008 (a página da RSSSF se chama \"2008/09\"; rótulo \"2008\", decisão do "
            "Guilherme de 23/12/2026): o Segment A em dois grupos de 6 (turno e returno; o Pelicans no lugar do Navy, "
            "que desistiu pela situação de segurança do país), semifinais e final (16/12/2008)",
    "2009": "a Dialog Champions League 2009 (a página da RSSSF e a lista de campeões dizem \"2009/10\"; rótulo \"2009\", "
            "decisão do Guilherme de 23/12/2026): dois grupos de 6 (turno e returno), semifinais e final; a final de "
            "22/11 foi abandonada aos 73' com 1-0 para o Renown, pela chuva, e repetida em 27/11 (2-2, 3-1 nos pênaltis, "
            "sem prorrogação)",
    "2013": "a Dialog Champions League 2013 (a página da RSSSF se chama \"2012/13\"; a Wikipédia, \"2013–14\"; rótulo "
            "\"2013\", o da lista): a FFSL não fez a liga de 2012/13 e aumentou a 1ª divisão para 20 clubes em dois grupos "
            "de 10 (turno e returno); os 4 primeiros de cada grupo nas quartas de final; no grupo A os jogos que "
            "faltavam não foram jogados (\"remaining (abandoned) matches apparently not played due to irrelevance\")",
    "2015": "a Dialog Champions League 2015 (a página da RSSSF se chama \"2015/16\"; a Wikipédia, \"2015–16\"; rótulo "
            "\"2015\", o da lista): dois grupos (A com 11 clubes, B com 10 depois da exclusão do Don Bosco, turno único) e "
            "o Super 8 dos 4 primeiros de cada grupo (turno único), com os pontos de bônus da primeira fase pela "
            "posição no grupo (\"[3]\" na tabela; ajuste_pontos); o Don Bosco foi desclassificado por escalar jogadores "
            "irregulares (\"record at exclusion: 4 2 0 2 3-4 6\"), e os jogos dele ficam de fora",
    "2016/17": "a Dialog Champions League 2016/17: dois grupos de 9 (turno único) e o Super 8 dos 4 primeiros de cada "
               "grupo (turno único, sem bônus; \"competition interrupted for four months\" depois da 1ª rodada); depois "
               "da temporada a federação rebaixou só dois clubes, e não quatro",
}
# do grupo B de 1997/98 a RSSSF só dá os dois primeiros, sem os números ("Top of final table Group B: 1. Renown SC
# 2. Air Force")
GRUPO_PARCIAL = {"1997/98": {"Grupo B": ["Renown SC", "Air Force"]}}
# os clubes excluídos com os jogos anulados (fontes.ANULADOS) não entram na tabela nem na classificação


def trechos(tp: str) -> list[tuple[dict, list[str]]]:
    saida, de = [], 0
    for f in FASES[tp]:
        linhas, a = L.corte(tp, f["ini"], f["fim"], de, incl=f["tipo"] == "mata_mata")
        saida.append((f, linhas))
        de = a
    return saida


def cruzada(tp: str, linhas: list[str]) -> tuple[dict, list[dict]]:
    """1989: as tabelas de confrontos ("Pool A": " 1.Ratnam        xxx 3-2 1-1 4-0 6-1   4  3  1  0  14- 4  10"). Cada
    linha tem o placar do clube da linha contra os clubes das colunas à direita da diagonal (turno único): um jogo por par,
    com o clube da linha como mandante só por designação. Devolve as tabelas por grupo e os jogos."""
    tabs, jogos, grupo = defaultdict(list), [], ""
    for k, l in enumerate(linhas):
        g = L.GRUPO.match(l.strip()) if not l[:1].isspace() else None
        if g:
            grupo = f"Grupo {g.group(1)}"
            continue
        m = re.match(r"^\s*(\d+)\.(\S.*?)\s{2,}((?:xxx|\d+-\d+|\s)+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*$", l)
        if not m:
            continue
        placares = re.findall(r"xxx|\d+-\d+", m.group(3))
        tabs[grupo].append({"pos": int(m.group(1)), "nome": m.group(2).strip(), "jogos": int(m.group(4)),
                            "v": int(m.group(5)), "e": int(m.group(6)), "d": int(m.group(7)), "gp": int(m.group(8)),
                            "gc": int(m.group(9)), "pontos": int(m.group(10)), "obs": "", "grupo": grupo,
                            "titulo": "", "placares": placares, "linha": k})
    for g, t in tabs.items():
        for i, x in enumerate(t):
            assert x["placares"][0] == "xxx", (tp, x["nome"])
            for j, p in enumerate(x["placares"][1:], i + 1):
                a, b = map(int, p.split("-"))
                jogos.append({"data": None, "data_txt": "", "rodada": None, "grupo": g, "obs": "", "autores": "",
                              "linha": l, "n": x["linha"], "mandante": x["nome"], "visitante": t[j]["nome"], "gm": a,
                              "gv": b, "awd": False, "campo": None, "vencedor": None, "cruzada": True})
    return dict(tabs), jogos


def _campanha(linha_de: dict[str, dict], jogos: list[dict], pv: int) -> dict[str, dict | None]:
    """D-295 (D-02 A): os números da campanha toda de cada clube: a linha da primeira fase e os jogos do mata-mata (a
    vitória vale pv, o empate 1; a decisão nos pênaltis fica empate; o jogo dado sem o placar, vitória sem gols). Sem os
    números da primeira fase, None (fica a ordem de antes)."""
    camp: dict = {}
    for c, x in linha_de.items():
        if any(x.get(k) is None for k in ("pontos", "jogos", "gp", "gc")):
            camp[c] = None
            continue
        camp[c] = {"pontos": x["pontos"], "jogos": x["jogos"], "gp": x["gp"], "gc": x["gc"], "fases": {PF}}
    for j in jogos:
        if j["fase"] == PF:
            continue
        for c, o in ((j["mandante"], j["visitante"]), (j["visitante"], j["mandante"])):
            x = camp.get(c)
            if x is None:
                continue
            x["fases"].add(j["fase"])
            if j["gm"] is None:
                if not j.get("vencedor_clube"):
                    continue
                x["jogos"] += 1
                x["pontos"] += pv if j["vencedor_clube"] == c else 0
                continue
            gp, gc = (j["gm"], j["gv"]) if c == j["mandante"] else (j["gv"], j["gm"])
            x["jogos"] += 1
            x["gp"] += gp
            x["gc"] += gc
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return camp


def _ordem_eliminados(clubes: list[str], linha_de: dict[str, dict], tam: dict[str, int],
                      camp: dict | None = None) -> list[str]:
    """Os eliminados na mesma fase (D-02, D-263). Sem isento (todos jogaram as mesmas fases) e com os números, pela
    campanha toda (D-295: camp, _campanha): os pontos (por jogo só quando os grupos têm tamanhos diferentes, D-263;
    RC5-673), depois o saldo e os gols pró (RC5-674); a ordem da tabela do grupo só quando a campanha empata em tudo.
    Com isento ou sem os números, pela primeira fase (a última fase de liga
    que todos jogaram, D-268): num grupo só, a ordem da tabela; entre grupos, os pontos (por jogo, com o saldo e os gols
    pró por jogo, só quando os grupos têm tamanhos diferentes, D-247), depois o saldo e os gols pró (no mesmo grupo e com
    os mesmos pontos, a ordem da tabela). A posição no grupo antes dos pontos (opção C da D-247) foi recusada."""
    grupos = {linha_de[c]["grupo"] for c in clubes}
    if camp is not None and clubes and all(camp.get(c) for c in clubes) and \
            len({frozenset(camp[c]["fases"]) for c in clubes}) == 1:
        pj = len({tam[linha_de[c]["grupo"]] for c in clubes}) > 1   # D-263: só com grupos de tamanhos diferentes

        def cv(c, k):
            x = camp[c]
            v = x["pontos"] if k == "p" else x["gp"] - x["gc"] if k == "s" else x["gp"]
            return v / x["jogos"] if pj else v

        def cmp_c(a, b):
            for k in ("p", "s", "g"):   # D-295: o saldo e os gols pró da campanha antes da ordem do grupo
                if cv(a, k) != cv(b, k):
                    return -1 if cv(a, k) > cv(b, k) else 1
            return (linha_de[a]["pos"] or 99) - (linha_de[b]["pos"] or 99)

        return sorted(clubes, key=cmp_to_key(cmp_c))
    por_jogo = len({tam[g] for g in grupos}) > 1

    def val(c, k):
        x = linha_de[c]
        v = (x["pontos"] or 0) if k == "p" else ((x["gp"] or 0) - (x["gc"] or 0)) if k == "s" else (x["gp"] or 0)
        return v / (x["jogos"] or 1) if por_jogo else v

    def cmp(a, b):
        sem = linha_de[a]["pontos"] is None or linha_de[b]["pontos"] is None   # 1997/98, grupo B: só a ordem
        if len(grupos) > 1 and not sem and val(a, "p") != val(b, "p"):
            return -1 if val(a, "p") > val(b, "p") else 1
        if len(grupos) > 1 and not sem and linha_de[a]["grupo"] != linha_de[b]["grupo"]:
            for k in ("s", "g"):
                if val(a, k) != val(b, k):
                    return -1 if val(a, k) > val(b, k) else 1
        return (linha_de[a]["pos"] or 99) - (linha_de[b]["pos"] or 99)

    return sorted(clubes, key=cmp_to_key(cmp))


def edicao(of: dict, imp) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "formato": "", "n": 0,
         "ordem_fase": ORDEM_FASE, "art": []}
    r["obs"].append(TEXTO[tp])
    fid = L.ARQUIVO[tp][:-5]
    tabelas: dict[str, dict[str, list[dict]]] = {}   # fase -> grupo -> tabela
    perdedores: dict[str, list[str]] = {}
    final = None
    esperados = 0
    for f, linhas in trechos(tp):
        if tp == "1989" and f["fase"] == PF:
            tabs, brutos = cruzada(tp, linhas)
            p = {"tabelas": list(tabs.values()), "jogos": brutos, "sem_placar": [], "sobras": []}
        else:
            p = L.ler(tp, linhas)
        jogos = F.rsssf_jogos(tp, p)
        imp.notas(r, p)
        for j in jogos:
            j["fase"] = f["fase"]
            j["grupo"] = j["grupo"] if f["tipo"] == "grupos" else ""
            if j.get("cruzada"):
                j["obs"].append("tabela de confrontos da RSSSF: sem data e sem o mando (o mandante é só o clube da linha)")
            if j["autores"]:
                j["gols"], j["gols_texto"] = imp.autores(j)
        imp.corrigir(r, jogos)
        if f["tipo"] == "grupos":   # o grupo de cada jogo é o dos dois clubes nas tabelas: em 2007 e 2008 as rodadas
            # dos dois grupos vêm juntas, depois das tabelas; em 1997/98 o jogo vem antes do título do grupo
            membros = {t[0]["grupo"]: {F._c(x["nome"], tp) for x in t} for t in p["tabelas"] if t[0]["grupo"]}
            for g, nomes in GRUPO_PARCIAL.get(tp, {}).items():
                membros[g] = {F._c(n, tp) for n in nomes}
            for j in jogos:
                j["grupo"] = next((g for g, cs in membros.items() if {j["mandante"], j["visitante"]} <= cs), j["grupo"])
        r["jogos"] += jogos
        if f["tipo"] == "mata_mata":
            perd = []
            for j in jogos:
                if j["gm"] is None and j.get("vencedor_clube"):
                    venc = j["vencedor_clube"]
                elif j["gm"] is None:
                    continue
                elif j["gm"] != j["gv"]:
                    venc = j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
                elif j["pm"] is not None:
                    venc = j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
                else:
                    continue   # o jogo abandonado ou empatado e repetido: decide o outro
                perd.append(j["visitante"] if venc == j["mandante"] else j["mandante"])
                if f["fase"] == FI:
                    final = (venc, perd[-1])
            perdedores[f["fase"]] = perd
            continue
        tabs = defaultdict(list)
        for t in p["tabelas"]:
            g = t[0]["grupo"] if f["tipo"] == "grupos" else ""
            tabs[g] = t   # a última tabela de cada grupo (a final)
        tabelas[f["fase"]] = {g: F._com_clube(t, tp) for g, t in tabs.items()}
        for g, nomes in GRUPO_PARCIAL.get(tp, {}).items():
            tabelas[f["fase"]][g] = [{"pos": k, "nome": n, "clube": F._c(n, tp), "jogos": None, "v": None, "e": None,
                                       "d": None, "gp": None, "gc": None, "pontos": None, "obs": "", "grupo": g}
                                      for k, n in enumerate(nomes, 1)]
        for g, t in tabelas[f["fase"]].items():
            if all(x["jogos"] is not None for x in t):
                esperados += sum(x["jogos"] for x in t) // 2
    for nome, js in perdedores.items():
        esperados += len([j for j in r["jogos"] if j["fase"] == nome])
    r["esperados"] = esperados if tp not in ("1997/98", "1998/99", "1988") else None
    # a tabela calculada x a publicada, fase a fase
    for fase, grupos in tabelas.items():
        js = [j for j in r["jogos"] if j["fase"] == fase]
        for g, t in grupos.items():
            if any(x["jogos"] is None for x in t):
                continue
            calc = imp.tabela([dict(j, fase="Liga") for j in js if j["grupo"] == g or not g], 3)
            completa = sum(x["jogos"] for x in t) // 2 == len([j for j in js if (j["grupo"] == g or not g) and j["gm"] is not None])
            for x in t if completa else []:
                pub = imp.pub_numeros(x)
                cc = calc.get(x["clube"], {})
                if any(cc.get(k) != v for k, v in pub.items() if v is not None):
                    r["difs"].append(f"tabela, {fase} {g}, {x['clube']}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
            if not completa:
                r["obs"].append(f"{fase}{', ' + g if g else ''}: a RSSSF não tem todos os jogos; a tabela é a publicada")
            for x in t:
                r["pub"].append({"fase": fase, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                                 "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                                 "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                                 "fonte": f"RSSSF ({fid}: {fase}{', ' + g if g else ''})"})
        for g, t in grupos.items():
            if any(x["jogos"] is None for x in t):
                for x in t:
                    r["pub"].append({"fase": fase, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"],
                                     "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                                     "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"],
                                     "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: {fase}, {g}, só a ordem)"})
    imp.conferir_wiki_fases(r, tabelas)
    imp.conferir_wiki_jogos(r, [j for j in r["jogos"] if j["gm"] is not None])
    # a classificação
    ordem: list[str] = []
    linha_de: dict[str, dict] = {}
    tam: dict[str, int] = {}
    for fase in (PF,):
        for g, t in tabelas.get(fase, {}).items():
            tam[g] = len(t)
            for x in t:
                linha_de[x["clube"]] = dict(x, grupo=g)
    camp = _campanha(linha_de, r["jogos"], r["pv"]) if S8 not in tabelas else None   # D-295
    if final:
        ordem += list(final)
    for fase in (SF, QF):
        ordem += _ordem_eliminados([c for c in perdedores.get(fase, []) if c not in ordem], linha_de, tam, camp)
    if S8 in tabelas:
        ordem += [x["clube"] for x in tabelas[S8][""] if x["clube"] not in ordem]
    ordem += _ordem_eliminados([x["clube"] for g, t in tabelas.get(PF, {}).items() for x in t if x["clube"] not in ordem],
                               linha_de, tam, camp)
    assert ordem[0] == of["campeao"], (tp, ordem[:3], of["campeao"])
    soma = defaultdict(lambda: defaultdict(int))
    tem = defaultdict(bool)
    ajuste = defaultdict(int)
    for fase, grupos in tabelas.items():
        for g, t in grupos.items():
            for x in t:
                if x["jogos"] is None:
                    continue
                tem[x["clube"]] = True
                for k in ("jogos", "v", "e", "d", "gp", "gc", "pontos"):
                    if x[k] is None:
                        soma[x["clube"]][k + "_falta"] = 1
                    soma[x["clube"]][k] += x[k] or 0
                ajuste[x["clube"]] += x["pontos"] - (3 * x["v"] + x["e"]) if tp != "1985" else 0
    em_s8 = {x["clube"] for x in tabelas.get(S8, {}).get("", [])}
    for i, c in enumerate(ordem, 1):
        s = soma[c]
        num = {k: (s[k] if tem[c] and not s.get(k + "_falta") else None) for k in ("jogos", "v", "e", "d", "gp", "gc", "pontos")}
        aj = ajuste[c] if tem[c] and ajuste[c] else ""
        if aj and tp == "2015" and c in em_s8:
            pass   # o bônus do Super 8 (explicado no TEXTO)
        elif aj:
            r["obs"].append(f"{c}: {aj:+d} ponto(s) na tabela da RSSSF")
        onde = ("final" if final and c in final else "semifinal" if c in perdedores.get(SF, []) else
                "quartas de final" if c in perdedores.get(QF, []) else "Super 8" if c in em_s8 else "primeira fase")
        g = next((g for g, t in tabelas.get(PF, {}).items() for x in t if x["clube"] == c), "")
        r["clf"].append({"posicao": i, "clube": c, "jogos": num["jogos"], "vitorias": num["v"], "empates": num["e"],
                         "derrotas": num["d"], "gols_pro": num["gp"], "gols_contra": num["gc"], "pontos": num["pontos"],
                         "ajuste_pontos": aj, "situacao": "campeao" if i == 1 else "rebaixado" if
                         re.search(r"(?i)relegat", linha_de.get(c, {}).get("obs") or "") else "",
                         "fonte": f"RSSSF ({fid}: os números somam as fases de liga e de grupos)",
                         "observacao": {"final": "", "semifinal": "eliminado na semifinal",
                                        "quartas de final": "eliminado nas quartas de final", "Super 8": "",
                                        "primeira fase": "não passou da primeira fase"}[onde]
                         + (f" ({g}{', ' + str(linha_de[c]['pos']) + 'º' if linha_de.get(c, {}).get('pos') else ''})"
                            if g and onde not in ("final", "Super 8") else "")
                         + (f"no Super 8 ({g}, {linha_de[c]['pos']}º na primeira fase)" if onde == "Super 8" else "")})
    r["n"] = len(ordem)
    r["fases"] = [(f["fase"], "grupos" if f["tipo"] == "grupos" else "liga" if f["tipo"] == "liga" else "mata_mata",
                   "jogo_unico" if f["tipo"] == "mata_mata" else "pontos_corridos",
                   len(tabelas.get(f["fase"], {})) if f["tipo"] == "grupos" else "") for f in FASES[tp]]
    partes = []
    for f in FASES[tp]:
        if f["tipo"] == "mata_mata":
            partes.append(f["fase"].lower())
        else:
            gs = tabelas.get(f["fase"], {})
            tam = "/".join(str(len(t)) for t in gs.values())
            partes.append(f"{f['fase'].lower()} ({len(gs)} grupos de {tam} clubes)" if f["tipo"] == "grupos"
                          else f"{f['fase']} ({tam} clubes)")
    r["formato"] = "; ".join(partes)
    return r
