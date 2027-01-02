"""PARTE 2 da coleta: o National Football Championship (1948 a 2003) nas edições em fases, com grupos e mata-mata.

O campeonato era um torneio em sede única, de duas a quatro semanas. O formato mudava quase todo ano: rodadas
eliminatórias com jogo de desempate ("replay") quando empatava (1957, 1960, 1961/62), grupos e mata-mata (1983 a 1985,
1991), oito grupos de três e mata-mata de 16 (1999 a 2003), liga e final (1994).

Duas fontes de estrutura:
- WIKI: as fichas de jogo ("Football box") e as tabelas dos artigos da Wikipédia em inglês (wiki.secoes), em 1957, 1960,
  1961/62, 1981, 1983, 1984, 1985, 1991, 1999, 2000, 2001 e 2003. Os artigos de 1957 a 1961/62 vêm dos jornais da época
  (The Pakistan Observer, Dawn), com data e autores; os de 1983 a 2003 copiam em boa parte a RSSSF. A fase sai do título da
  seção ("== First round ==", "=== Group A ===", "=== Semi-finals ===", "=== Replay ==="). Quando a RSSSF tem a página
  (1984, 1985, 1999 a 2003), ela confere os placares e as tabelas dos grupos, completa a data e os autores que a
  Wikipédia não tem e entra com os jogos que faltam na Wikipédia (JOGOS_SO_RSSSF).
- FASES: a página da RSSSF só (1975-2, 1994, 1997-1 e 1997-2), com a fase pelo título da seção.

Classificação: o campeão e o vice da lista (a final), depois as fases da última para a primeira (D-02, D-263): no
mata-mata, os eliminados (o vencedor do confronto é o do último jogo do par: o jogo de desempate vale); nos grupos, os
que não passaram; a disputa do 3º lugar decide o 3º. Entre os eliminados na mesma fase (D-295, 02/01/2027, PAK1-003):
sem isento, a campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles, o jogo de desempate
incluído; por jogo só com grupos de tamanhos diferentes, D-263), depois o saldo e os gols pró (a ordem da tabela do grupo só
quando a campanha empata em tudo, RC5-674);
com isento (1957 a 1961/62, os que "received bye"), a última fase de grupos que todos jogaram (D-268) ou, sem ela, só os
jogos das fases de mata-mata que todos jogaram (D-292), e o empate nos pontos por vitórias e saldo nessas fases (D-321). Sem os números, a ordem de antes (_ordem_antiga). Os números
somam as tabelas dos grupos (sem o mata-mata).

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
import wiki as W  # noqa: E402
from explicacoes import WIKI_CORRIGE, WIKI_FORA  # noqa: E402

FI, TL, SF, QF, R16 = "Final", "Disputa do 3º lugar", "Semifinais", "Quartas de final", "Oitavas de final"
GRUPOS = "Fase de grupos"
# o título da seção da Wikipédia (nível 2 ou 3) -> a fase
FASE_WIKI = {
    "first round": "Primeira fase", "second round": "Segunda fase", "elimination round": "Fase eliminatória",
    "preliminary round": "Fase preliminar", "qualifying round": "Fase classificatória", "group stage": GRUPOS,
    "final round": "Fase final", "main round": GRUPOS, "round of 16": R16, "quarter-finals": QF, "semi-finals": SF,
    "semi finals": SF, "third place match": TL, "third-place match": TL, "final": FI,
}
WIKI = {"1957", "1960", "1961/62", "1981", "1983", "1984", "1985", "1991", "1999", "2000", "2001", "2003"}
# a fase de cada seção da RSSSF (as edições só com a RSSSF e os jogos que só a RSSSF tem)
FASE_RSSSF = [(r"(?i)^final\b", FI), (r"(?i)^(semi|semifinal)", SF), (r"(?i)^quarter", QF), (r"(?i)^1/8", R16),
              (r"(?i)^third place", TL), (r"(?i)^(known result|group|pool)", GRUPOS),
              (r"(?i)^(championship final)", FI), (r"(?i)^(table|league phase)", "Fase de liga")]
FASES = {"1975-2", "1994", "1997-1", "1997-2"}
TEXTO = {
    "1957": "12 clubes, em mata-mata com jogo de desempate no empate; o Pakistan Railways, o Punjab, o Sindh e o Balochistan "
            "entraram direto na segunda fase (\"received bye\"); o NWFP x Bahawalpur Division da primeira fase tem três "
            "jogos na Wikipédia (1-0 em 27/10, 1-1 em 29/10 e 3-0 em 31/10, os dois últimos como \"Replay\" e \"Second "
            "replay\"), e a semifinal East Pakistan x Balochistan, dois (2-3 em 3/11, o jogo da briga da torcida com o "
            "árbitro, e 2-1 no desempate de 5/11): vale o último jogo de cada par, como na Wikipédia",
    "1960": "a fase eliminatória com jogo de desempate no empate, dois grupos de 4 e o mata-mata (com desempate na "
            "semifinal); depois do título o campeão jogou uma partida de exibição que não entra",
    "1961/62": "a primeira edição com as seleções de divisão no lugar das de província; mata-mata com jogo de desempate no "
               "empate; a Wikipédia põe parte dos jogos da segunda fase sob o título \"Second replay\"",
    "1981": "a Wikipédia e a RSSSF só têm as semifinais e a final; a fase de grupos (dois grupos) fica sem os jogos",
    "1983": "um jogo de cada grupo sem placar na Wikipédia (\"N/A\"); a classificação dos grupos é a da tabela da Wikipédia",
    "1984": "a fase classificatória em quatro centros (Sahiwal, Karachi, Peshawar e Quetta), com a final de cada um, e a "
            "fase final com dois grupos de 4 e o mata-mata, em Karachi",
    "1985": "dois grupos de 4 e o mata-mata, em Quetta; a Wikipédia e a RSSSF só têm a tabela dos grupos, sem os jogos",
    "1991": "a Wikipédia só tem as semifinais, a disputa do 3º lugar (sem placar) e a final",
    "1994": "a fase de liga (8 clubes em turno único, em Peshawar) e a final entre os dois primeiros (em Faisalabad, "
            "15/5/1994)",
    "1997-1": "24 clubes em 8 grupos de 3 e o mata-mata, em Sahiwal; da fase de grupos a RSSSF só tem um resultado "
              "(\"Known data of league stage: 24 matches, 3 drawn, 92 goals scored\")",
    "1997-2": "24 clubes em 8 grupos de 3 e o mata-mata, em Faisalabad (a página paki98 da RSSSF); da fase de grupos não há "
              "os jogos; a final foi decidida nos pênaltis sem prorrogação (\"no extra time\")",
    "1999": "24 clubes em 8 grupos de 3, depois o mata-mata de 16; nenhum jogo tem a data (nem a RSSSF nem a Wikipédia "
            "a dão)",
    "2000": "24 clubes (16 de departamento e 8 seleções de província) em 8 grupos de 3, depois o mata-mata de 16",
    "2001": "24 clubes em 8 grupos de 3 (o KMC desistiu: o grupo F ficou com 2), depois o mata-mata de 16; os jogos de "
            "exibição antes da fase de grupos (\"demonstration matches?\") não entram",
    "2003": "25 clubes em 8 grupos (o grupo E com 4: Army, Punjab Red, FATA e CDGK; os outros com 3), depois o "
            "mata-mata de 16, em Bannu; o CDGK (o antigo KMC) anunciou a desistência "
            "mas jogou",
}
# a data que a Wikipédia repete nas fichas sem o dia certo (2001: 17 fichas com o dia da abertura, 29/7, inclusive jogos da
# fase de grupos que a RSSSF põe em 5 e 6/8): fica sem a data, ou com a da RSSSF quando ela tem
DATA_DE_ENFEITE = {"2001": "2001-07-29"}
# jogos que só a RSSSF tem e entram (o par e a fase); os outros sem par ficam na lista de diferenças
JOGOS_SO_RSSSF: dict = {
    # 2000, semifinal: abandonado com 0-0 aos 53 minutos, quando o Navy não quis continuar depois de uma expulsão, e dado
    # ao HBL (RSSSF: "awarded to HBL"); a Wikipédia não tem a ficha
    "2000": {("Pakistan Navy", "Habib Bank"): SF},
}


def _fase_wiki(s: dict) -> tuple[str, str, str]:
    """(fase, grupo, nota) da seção."""
    h2, h3, h4 = s["h2"].lower(), s["h3"], s["h4"]
    if h2 == "knockout stage":
        return FASE_WIKI.get(h3.lower(), h3), "", ""
    fase = FASE_WIKI.get(h2, s["h2"])
    g = re.match(r"(?i)^(group|pool)\s+(\w+)$", h3)
    if g:
        return fase, f"Grupo {g.group(2)}", ""
    if h2 == "qualifying round" and h3:
        return fase, "", f"final do centro de {h3.replace(' Centre', '')}"
    if h3.lower() in FASE_WIKI and fase in (GRUPOS, "Fase final"):   # "== Final round ==" / "=== Semi-finals ==="
        return FASE_WIKI[h3.lower()], "", ""
    return fase, "", ""


def _fases_wiki(tp: str, r: dict) -> list[dict]:
    saida: list[dict] = []
    por_nome: dict[str, dict] = {}
    ordem = 0
    for s in W.secoes(tp):
        fase, grupo, nota = _fase_wiki(s)
        f = por_nome.get(fase)
        if f is None:
            f = por_nome[fase] = {"fase": fase, "tabs": {}, "jogos": []}
            saida.append(f)
        for t in s["tabelas"]:
            sem_jogo = [x["clube"] for x in t if not x["jogos"]]
            if sem_jogo:   # 2001: o KMC, que desistiu ("KMC (withdrew)"), com a linha zerada
                r["obs"].append(f"{fase.lower()}{', ' + grupo.lower() if grupo else ''}: " + ", ".join(sem_jogo) +
                                " desistiu e não jogou (a linha zerada da tabela fica fora)")
            t = [x for x in t if x["jogos"]]
            f["tabs"][grupo] = [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"],
                                 "e": x["e"], "d": x["d"], "gp": x["gp"], "gc": x["gc"],
                                 "pontos": x["pv"] * x["v"] + x["e"] + x["ajuste"], "pv": x["pv"]} for x in t]
        for x in s["fichas"]:
            ordem += 1
            fora = WIKI_FORA.get((tp, grupo, x["mandante"], x["visitante"]))
            if fora:
                r["obs"].append(f"{fase.lower()}{', ' + grupo.lower() if grupo else ''}: {x['mandante']} x {x['visitante']} "
                                f"fora: {fora}")
                continue
            if x["gm"] is None:
                r["obs"].append(f"{fase.lower()}{', ' + grupo if grupo else ''}: {x['mandante']} x {x['visitante']} sem "
                                f"placar na Wikipédia (\"{x['placar_texto'] or 'vazio'}\"): não entra")
                continue
            if x["data"] and x["data"] == DATA_DE_ENFEITE.get(tp):
                x["data"] = None
                x["data_texto"] = ""
            j = F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], x["data"], "Wikipédia", f"wikipedia:{tp}",
                        fase=fase, grupo=grupo, pm=x["pm"], pv=x["pv"], prorrogacao=x["aet"] or x["pm"] is not None,
                        nome_m=x["nome_m"], nome_v=x["nome_v"], _ordem=ordem, gols_wiki=x["gols"])
            corr = WIKI_CORRIGE.get((tp, x["mandante"], x["visitante"]))
            if corr:
                j.update(gm=corr[0], gv=corr[1], gols_wiki=None)
                j["obs"].append("corrigido: " + corr[2])
                r["obs"].append(f"{fase.lower()}, {x['mandante']} x {x['visitante']}: {corr[2]}")
            if nota:
                j["obs"].append(nota)
            if x["nota"]:
                j["obs"].append(f"Wikipédia: \"{x['nota']}\"")
            if not x["data"] and x["data_texto"]:
                j["obs"].append(f"sem o dia (a Wikipédia: \"{x['data_texto']}\")")
            f["jogos"].append(j)
    return [f for f in saida if f["tabs"] or f["jogos"]]


def _fase_de(secao: str, bloco: str) -> str | None:
    for rx, nome in FASE_RSSSF:
        if re.match(rx, secao) or re.match(rx, bloco):
            return nome
    return None


def _fases_rsssf(tp: str, r: dict) -> list[dict]:
    p = L.pagina(tp)
    saida: list[dict] = []
    por: dict[str, dict] = {}
    for k, j in enumerate(F.rsssf_jogos(tp, p)):
        fase = _fase_de(j["secao"], j["bloco"]) or GRUPOS
        f = por.get(fase)
        if f is None:
            f = por[fase] = {"fase": fase, "tabs": {}, "jogos": []}
            saida.append(f)
        j.update(fase=fase, _ordem=k)
        f["jogos"].append(j)
    for t in F._blocos(tp, p):
        tab = F._com_clube(t, tp)
        fase = _fase_de(t[0]["secao"], t[0]["bloco"]) or GRUPOS
        f = por.get(fase)
        if f is None:
            f = por[fase] = {"fase": fase, "tabs": {}, "jogos": []}
            saida.insert(0, f)
        f["tabs"][""] = tab
    return saida


def _ordem_mm(fs: list[dict]) -> list[dict]:
    """As fases na ordem do artigo (ou da página), com as do fim do mata-mata na ordem do torneio: oitavas, quartas,
    semifinais, 3º lugar e final (na RSSSF de 1985 o 3º lugar vem antes da final; em algumas páginas a final vem antes)."""
    peso = {R16: 1, QF: 2, SF: 3, TL: 4, FI: 5}
    pos = [k for k, f in enumerate(fs) if f["fase"] in peso]
    fim = sorted((fs[k] for k in pos), key=lambda f: peso[f["fase"]])
    saida = list(fs)
    for k, f in zip(pos, fim):
        saida[k] = f
    return saida


# as edições com jogo de desempate ("replay") no empate do mata-mata
REPLAY = {"1957", "1960", "1961/62"}


def _series(jogos: list[dict]) -> list[list[dict]]:
    por = defaultdict(list)
    for j in jogos:
        por[frozenset((j["mandante"], j["visitante"]))].append(j)
    return list(por.values())


def _conf_rsssf(tp: str, r: dict, fs: list[dict], I) -> None:
    """A RSSSF confere os placares e as tabelas dos grupos da Wikipédia e completa a data e os autores."""
    if tp not in L.TRECHO:
        return
    p = L.pagina(tp)
    rj = F.rsssf_jogos(tp, p)
    for j in rj:
        j["fase_rsssf"] = _fase_de(j["secao"], j["bloco"]) or GRUPOS
    todos = [j for f in fs for j in f["jogos"]]
    usados = set()
    ok = dif = 0
    for j in todos:
        cands = [x for x in rj if id(x) not in usados and {x["mandante"], x["visitante"]} == {j["mandante"], j["visitante"]}]
        if not cands:
            continue
        # o do mesmo placar; senão o da mesma fase; senão o primeiro
        def placar(x):
            return (x["gm"], x["gv"]) if x["mandante"] == j["mandante"] else (x["gv"], x["gm"])
        x = next((x for x in cands if placar(x) == (j["gm"], j["gv"])), None) or \
            next((x for x in cands if x["fase_rsssf"] == j["fase"]), cands[0])
        usados.add(id(x))
        if placar(x) == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['fase']}: Wikipédia {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}, RSSSF "
                             f"{x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}")
        if x["data"] and x["data"] != j["data"]:
            if j["data"]:
                j["obs"].append(f"data da RSSSF (a Wikipédia dá {j['data']})")
            else:
                j["obs"].append("data da RSSSF")
            j["data"] = x["data"]
        j["_rsssf"] = x
    r["conf"]["RSSSF"] = (ok, dif)
    sobra = [x for x in rj if id(x) not in usados]
    for x in sobra:
        chave = (x["mandante"], x["visitante"])
        if chave in JOGOS_SO_RSSSF.get(tp, {}):
            fase = JOGOS_SO_RSSSF[tp][chave]
            f = next(f for f in fs if f["fase"] == fase)
            x.update(fase=fase, grupo="")
            x["obs"].append("só na RSSSF (a Wikipédia não tem o jogo)")
            f["jogos"].append(x)
        else:
            r["difs"].append(f"só na RSSSF ({x['fase_rsssf']}): {x['data']} {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}")
    # tabelas dos grupos: a da RSSSF com os mesmos clubes
    for bloco in F._blocos(tp, p):
        t = F._com_clube(bloco, tp)
        clubes = {x["clube"] for x in t}
        for f in fs:
            for g, wt in f["tabs"].items():
                if {x["clube"] for x in wt} != clubes:
                    continue
                por = {x["clube"]: x for x in t}
                ordem_r = [x["clube"] for x in t]
                if [x["clube"] for x in wt] != ordem_r:   # 2001, grupo C: a RSSSF põe o Navy em 3º ("Qualified": Punjab
                    # Red e NBP), a Wikipédia em 1º; vale a ordem da RSSSF, que é a de quem passou de fase
                    r["obs"].append(f"{f['fase'].lower()}, {g.lower()}: a ordem do grupo é a da RSSSF (" + ", ".join(ordem_r) +
                                    "); a tabela da Wikipédia dá " + ", ".join(x["clube"] for x in wt))
                    wt.sort(key=lambda x: ordem_r.index(x["clube"]))
                    for k, x in enumerate(wt, 1):
                        x["pos"] = k
                for x in wt:
                    y = por[x["clube"]]
                    if (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]) != (y["jogos"], y["v"], y["e"], y["d"], y["gp"], y["gc"]):
                        r["difs"].append(f"tabela Wikipédia x RSSSF, {f['fase']} {g}, {x['clube']}: {x['jogos']} "
                                         f"{x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x {y['jogos']} {y['v']}-{y['e']}-"
                                         f"{y['d']} {y['gp']}-{y['gc']}")


def _gols(j: dict, I) -> None:
    """Os autores: os da ficha da Wikipédia quando fecham com o placar; senão os da RSSSF."""
    gw = j.get("gols_wiki")
    lados = (j["mandante"], j["visitante"])
    if gw and gw[0] is not None and gw[1] is not None and len(gw[0]) == j["gm"] and len(gw[1]) == j["gv"] and j["gm"] + j["gv"]:
        j["gols"] = []
        for i, lado in enumerate(gw):
            for nome, mi, tipo in lado:
                # na ficha, o gol contra fica do lado de quem ganhou o gol, com o nome de quem o fez
                g = {"clube": lados[i], "jogador": nome, "minuto": mi, "acrescimo": None, "tipo": tipo, "fonte": "Wikipédia"}
                if mi is not None and mi > 90:
                    g["minuto"], g["acrescimo"] = 90, mi - 90
                j["gols"].append(g)
        return
    x = j.get("_rsssf")
    if x is not None and x.get("autores") and (x["gm"], x["gv"]) in ((j["gm"], j["gv"]), (j["gv"], j["gm"])):
        tmp = dict(j, autores=x["autores"], lados_trocados=x["mandante"] != j["mandante"])
        j["gols"], txt = I.autores(tmp)
        if txt and not j["gols"]:
            j["gols_texto"] = txt
    elif j.get("autores"):
        j["gols"], txt = I.autores(j)
        if txt and not j["gols"]:
            j["gols_texto"] = txt


def edicao(of: dict, I) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "Wikipédia" if tp in WIKI else "RSSSF", "fonte_tabela": "Wikipédia" if tp in WIKI else "RSSSF",
         "pv": None, "esperados": None, "esperados_total": None, "formato": "", "n": 0, "ordem_fase": {}}
    if tp in TEXTO:
        r["obs"].append(TEXTO[tp])
    r["obs"] += [v for k, v in I.TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]
    fs = _fases_wiki(tp, r) if tp in WIKI else _fases_rsssf(tp, r)
    fs = _ordem_mm(fs)
    if tp in WIKI:
        _conf_rsssf(tp, r, fs, I)
        if any(j["fonte"] == "RSSSF" for f in fs for j in f["jogos"]):
            r["fonte_jogos"] = "Wikipédia e RSSSF"
    r["ordem_fase"] = {f["fase"]: k for k, f in enumerate(fs)}
    esperados = n_conf = 0
    for f in fs:
        for j in f["jogos"]:
            _gols(j, I)
            r["jogos"].append(j)
        for g, t in f["tabs"].items():
            pv = I.pontos_vitoria(t) or t[0].get("pv")
            esp = sum(x["jogos"] or 0 for x in t) // 2
            js = [j for j in f["jogos"] if j["grupo"] == g]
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
                        r["difs"].append(f"tabela, {f['fase']} {g}, {x['clube']}: {r['fonte_tabela']} {pub}, jogos "
                                         f"{ {k: cc.get(k) for k in pub} }")
            elif js and len(js) < esp:
                r["obs"].append(f"{f['fase'].lower()}{', ' + g.lower() if g else ''}: {len(js)} dos {esp} jogos")
            elif not js and esp:
                r["obs"].append(f"{f['fase'].lower()}{', ' + g.lower() if g else ''}: só a tabela (sem os {esp} jogos)")
    # a data herdada do cabeçalho de cima que põe o clube em dois jogos no mesmo dia (RSSSF de 2001: "[Aug 6]" vale para
    # o jogo de baixo e, na lista, também para o seguinte): o segundo jogo fica sem a data
    dias = set()
    for j in sorted(r["jogos"], key=lambda j: j.get("_ordem", 0)):
        if not j["data"]:
            continue
        if any((c, j["data"]) in dias for c in (j["mandante"], j["visitante"])):
            j["obs"].append(f"sem a data (a fonte dá {j['data']}, o dia de outro jogo de um dos clubes: a data é a do "
                            "cabeçalho de cima, que não vale para este jogo)")
            j["data"] = None
            continue
        dias |= {(j["mandante"], j["data"]), (j["visitante"], j["data"])}
    r["esperados"], r["n_conf"] = esperados or None, n_conf
    r["esperados_total"] = (esperados + sum(len(f["jogos"]) for f in fs if not f["tabs"])) if esperados else None
    if not r["jogos"]:
        r["fonte_jogos"] = "nenhuma"
    r["clf"], r["pub"] = classificacao(tp, of, fs, r, I)
    r["n"] = len(r["clf"])
    r["pv"] = next((I.pontos_vitoria(t) or t[0].get("pv") for f in fs for t in f["tabs"].values()), None)
    r["fases"] = []
    for f in fs:
        if f["tabs"]:
            unico = len(f["tabs"]) == 1 and "" in f["tabs"]
            r["fases"].append((f["fase"], "liga" if unico else "grupos", "pontos_corridos", "" if unico else len(f["tabs"])))
        elif f["jogos"]:
            r["fases"].append((f["fase"], "mata_mata", "jogo_unico", ""))
    r["formato"] = formato(fs, r)
    return r


def _vencedor(js: list[dict], I) -> tuple[str, str] | None:
    """(vencedor, perdedor) do confronto: o do último jogo do par (o jogo de desempate vale)."""
    ult = js[-1]
    v = I.vencedor(ult)
    if not v:
        return None
    return v, ult["visitante"] if v == ult["mandante"] else ult["mandante"]


def _ordem_antiga(clubes: list[str], fases_liga: list[dict]) -> list[str]:
    """A ordem de antes da D-295 (só quando falta número para a campanha): pela última fase de grupos que todos eles
    jogaram; num grupo só, a ordem da tabela; entre grupos, os pontos (por jogo, só quando os grupos têm tamanhos
    diferentes, D-247), depois o saldo e os gols pró. Sem essa fase, a ordem que veio (a dos jogos)."""
    for f in reversed(fases_liga):
        linha = {x["clube"]: (g, x, len(t)) for g, t in f["tabs"].items() for x in t}
        if clubes and all(c in linha for c in clubes):
            break
    else:
        return list(clubes)
    grupos = {linha[c][0] for c in clubes}
    por_jogo = len({linha[c][2] for c in clubes}) > 1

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

    return sorted(clubes, key=cmp_to_key(cmp))


def _jogou(c: str, f: dict) -> bool:
    if f["tabs"]:
        return any(x["clube"] == c for t in f["tabs"].values() for x in t)
    return any(c in (j["mandante"], j["visitante"]) for j in f["jogos"])


def _campanha(clubes: list[str], fs: list[dict], pv: int, I) -> tuple[dict | None, bool, str]:
    """A campanha dos clubes comparados (D-02 A, D-295, 30/12/2026): sem isento, todas as fases da edição até a deles
    (as tabelas dos grupos e os jogos do mata-mata, o jogo de desempate incluído; a disputa do 3º lugar fica de fora, ela
    decide antes); com isento (um deles sem uma fase que outro jogou, D-268), só a última fase de grupos que todos
    jogaram (sem ela, os jogos das fases de mata-mata que todos jogaram, D-292). Devolve {clube: (jogos, pontos, saldo,
    gols pró, vitórias)} (None quando falta número), por_jogo (D-263, RC5-673: só quando os clubes vêm de grupos de
    tamanhos diferentes numa fase de grupos usada; não pelo número de jogos) e o critério."""
    fases_de = {c: [f["fase"] for f in fs if f["fase"] != TL and _jogou(c, f)] for c in clubes}
    if not clubes or any(not v for v in fases_de.values()):
        return None, False, ""
    comuns = set.intersection(*(set(v) for v in fases_de.values()))
    isento = any(set(v) != comuns for v in fases_de.values())
    usar, crit = comuns, "campanha"
    if isento:
        grupos_comuns = [f["fase"] for f in fs if f["fase"] in comuns and f["tabs"]]
        usar = set(grupos_comuns[-1:]) or comuns
        crit = "última fase de grupos comum (isento, D-268)" if grupos_comuns else "fases comuns (isento, D-292)"
    camp, tam = {}, {}
    for f in fs:
        if f["fase"] in usar and f["tabs"]:
            for t in f["tabs"].values():
                for x in t:
                    if x["clube"] in clubes:
                        tam.setdefault(f["fase"], {})[x["clube"]] = len(t)
    por_jogo = any(len(set(v.values())) > 1 for v in tam.values())
    for c in clubes:
        jg = pt = gp = gc = vi = 0
        for f in fs:
            if f["fase"] not in usar:
                continue
            if f["tabs"]:
                ls = [x for t in f["tabs"].values() for x in t if x["clube"] == c]
                if any(x[k] is None for x in ls for k in ("jogos", "pontos", "gp", "gc")):
                    return None, False, ""
                vi += sum(x.get("v") or 0 for x in ls)
                jg += sum(x["jogos"] for x in ls)
                pt += sum(x["pontos"] for x in ls)
                gp += sum(x["gp"] for x in ls)
                gc += sum(x["gc"] for x in ls)
                continue
            # o jogo do par que teve vencedor e foi jogado de novo não vale (1957: East Pakistan 2-3 Balochistan,
            # repetido depois da briga da torcida); o empate antes do desempate ("replay") conta
            anulados = {id(j) for s in _series(f["jogos"]) for j in s[:-1] if I.vencedor(j) is not None}
            for j in f["jogos"]:
                if c not in (j["mandante"], j["visitante"]) or id(j) in anulados:
                    continue
                if j["gm"] is None:   # sem placar: o resultado (vencedor) conta sem os gols
                    v = I.vencedor(j)
                    if v is None:
                        continue
                    jg, pt, vi = jg + 1, pt + (pv if v == c else 0), vi + (v == c)
                    continue
                a, b = (j["gm"], j["gv"]) if j["mandante"] == c else (j["gv"], j["gm"])
                jg, gp, gc = jg + 1, gp + a, gc + b
                pt += pv if a > b else 1 if a == b else 0
                vi += a > b
        camp[c] = (jg, pt, gp - gc, gp, vi)
    return camp, por_jogo, crit


def _ordem_eliminados(clubes: list[str], fs: list[dict], pv: int, I, crits: set | None = None) -> list[str]:
    """Os eliminados na mesma fase (D-02, D-263, D-295): pela campanha (_campanha: pontos, saldo, gols pró; com isento,
    pontos, vitórias e saldo, D-321; por jogo só com grupos de tamanhos diferentes, D-263); a posição no grupo da fase deles (ou a ordem que veio) só desempata. Sem os
    números, a ordem de antes (_ordem_antiga)."""
    if len(clubes) < 2:
        return list(clubes)
    camp, por_jogo, crit = _campanha(clubes, fs, pv, I)
    if camp is None:
        if crits is not None:
            crits.add("posição (faltam números)")
        return _ordem_antiga(clubes, [f for f in fs if f["tabs"]])
    if crits is not None:
        crits.add(crit + (" por jogo" if por_jogo else ""))
    pos, grupo = {}, {}
    for f in reversed(fs):
        for g, t in f["tabs"].items():
            for x in t:
                if x["clube"] not in pos:
                    pos[x["clube"]], grupo[x["clube"]] = x["pos"] or 99, (f["fase"], g)
    idx = {c: i for i, c in enumerate(clubes)}

    isento = "isento" in crit

    def val(c):
        j, p, s, g, v = camp[c]
        # D-321 (02/01/2027): com isento, o empate nos pontos das fases que todos jogaram vai às vitórias e ao saldo
        # nessas fases; sem isento, D-295: saldo e gols pró da campanha
        t = (p, v, s) if isento else (p, s, g)
        if not por_jogo:
            return t
        return tuple(x / j for x in t) if j else (-1.0, -99.0, -99.0)

    def cmp(a, b):
        va, vb = val(a), val(b)
        if va[0] != vb[0]:
            return -1 if va[0] > vb[0] else 1
        # D-295 (RC5-674): com os mesmos pontos, o saldo e os gols pró da campanha (com isento, vitórias e saldo, D-321);
        # a ordem da tabela do grupo (ou a ordem que veio) só quando empata em tudo
        if va[1:] != vb[1:]:
            return -1 if va[1:] > vb[1:] else 1
        return (pos.get(a, 99), idx[a]) < (pos.get(b, 99), idx[b]) and -1 or 1

    return sorted(clubes, key=cmp_to_key(cmp))


def classificacao(tp: str, of: dict, fs: list[dict], r: dict, I) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    ordem, notas, eliminados = [], {}, {}
    # os pontos por vitória da edição (das tabelas dos grupos; sem tabela, 2, a regra da época)
    pv = next((I.pontos_vitoria(t) or t[0].get("pv") for f in fs for t in f["tabs"].values()
               if I.pontos_vitoria(t) or t[0].get("pv")), None) or 2
    crits: set = set()
    for k_f in range(len(fs) - 1, -1, -1):
        f = fs[k_f]
        if f["tabs"]:
            lin = {x["clube"]: (g, x) for g, t in f["tabs"].items() for x in t if x["clube"] not in ordem}
            linhas = [lin[c] for c in _ordem_eliminados(list(lin), fs[:k_f + 1], pv, I, crits)]
            for g, x in linhas:
                ordem.append(x["clube"])
                notas[x["clube"]] = f"{f['fase'].lower()}" + (f", {g.lower()}, {x['pos']}º" if g else f", {x['pos']}º")
            continue
        series = _series(f["jogos"])
        for s in sorted(series, key=lambda s: min(j.get("_ordem", 0) for j in s)):
            if len(s) > 1:
                for j in s[:-1]:
                    j["obs"].append("o par jogou de novo (jogo de desempate, \"replay\"); vale o último jogo")
                s[-1]["obs"].append(f"jogo de desempate (\"replay\"; o {len(s)}º jogo do par)")
            res = _vencedor(s, I)
            if not res:
                continue
            if f["fase"] in (FI, TL):
                for c, nome in zip(res, ("campeão", "vice") if f["fase"] == FI else ("3º lugar", "4º lugar")):
                    if c not in ordem:
                        ordem.append(c)
                        notas[c] = nome
            elif res[1] not in ordem:
                ordem.append(res[1])
                notas[res[1]] = f"eliminado: {f['fase'].lower()}"
                eliminados.setdefault(f["fase"], []).append(res[1])
        # os eliminados na mesma rodada, pela última fase de grupos que todos jogaram (D-268; antes, a soma dos grupos)
        mesmos = eliminados.get(f["fase"], [])
        if len(mesmos) > 1:
            k0 = ordem.index(mesmos[0])
            assert ordem[k0:k0 + len(mesmos)] == mesmos, (tp, f["fase"])
            ordem[k0:k0 + len(mesmos)] = _ordem_eliminados(mesmos, fs[:k_f + 1], pv, I, crits)
    # quem jogou e não foi posto (o confronto sem vencedor conhecido)
    for f in fs:
        for j in f["jogos"]:
            for c in (j["mandante"], j["visitante"]):
                if c not in ordem:
                    ordem.append(c)
                    notas[c] = f"{f['fase'].lower()} (sem o resultado do confronto)"
    fin = [j for f in fs if f["fase"] == FI for j in f["jogos"]]
    if fin:
        v = _vencedor(fin, I)
        if v and camp and v[0] != camp:
            r["difs"].append(f"o campeão da lista ({camp}) não é o vencedor da final ({v[0]})")
        if v and vice and v[1] != vice:
            r["difs"].append(f"o vice da lista ({vice}) não é o perdedor da final ({v[1]})")
    for c in (vice, camp):   # o campeão e o vice da lista em cima
        if c:
            if c in ordem:
                ordem.remove(c)
            ordem.insert(0, c)
            notas[c] = "campeão" if c == camp else "vice"
    pub, linha_de = [], defaultdict(list)
    for f in fs:
        for g, t in f["tabs"].items():
            for x in t:
                pub.append({"fase": f["fase"], "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                            "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                            "fonte": (f"Wikipédia (artigo da temporada: {f['fase']}" if tp in WIKI else
                                      f"RSSSF ({L.ARQUIVO[tp][:-5]}: {f['fase']}") + (f", {g})" if g else ")")})
                linha_de[x["clube"]].append((t, x))
    clf = []
    for i, c in enumerate(ordem, 1):
        ls = linha_de.get(c, [])
        soma = lambda k: sum(x[k] for _, x in ls) if ls and all(x[k] is not None for _, x in ls) else None
        clf.append({"posicao": i, "clube": c, "jogos": soma("jogos"), "vitorias": soma("v"), "empates": soma("e"),
                    "derrotas": soma("d"), "gols_pro": soma("gp"), "gols_contra": soma("gc"), "pontos": soma("pontos"),
                    "ajuste_pontos": "", "situacao": "campeao" if camp and c == camp else "",
                    "fonte": ("Wikipédia" if tp in WIKI else "RSSSF") + " (o campeão e o vice da lista; depois a fase "
                             "alcançada)", "observacao": notas.get(c, "")})
    r["obs"].append("classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, "
                    "os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os "
                    "eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a "
                    "fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a "
                    "ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que "
                    "todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321)" +
                    (f" [critério usado: {', '.join(sorted(crits))}]" if crits else "") +
                    ("; os números somam as tabelas dos grupos (sem o mata-mata)" if pub else ""))
    return clf, pub


def formato(fs: list[dict], r: dict) -> str:
    partes = []
    n = len(r["clf"])
    partes.append(f"{n} clubes conhecidos")
    for f in fs:
        if f["tabs"]:
            if len(f["tabs"]) == 1 and "" in f["tabs"]:
                partes.append(f"{f['fase'].lower()} ({len(f['tabs'][''])} clubes, turno único)")
            else:
                partes.append(f"{f['fase'].lower()} ({len(f['tabs'])} grupos)")
        elif f["jogos"]:
            partes.append(f["fase"].lower())
    return ", ".join(partes)
