"""Monta o pacote do Campeonato Butanês (bhu-1) em data/coleta/bhu-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 32 edições): a A-Division de Thimphu de 1986 e de
  1996 a 2011 (a 1ª divisão de fato, que dava o campeão nacional) e a liga nacional de 2012/13 a 2026 (National League
  até 2018, Premier League de 2019 em diante). De 1987 a 1995 não há edição ("not known"). Campeão: a lista da RSSSF
  (campeoes.py). Fora: a fase de Thimphu de 2001, a A-Division de 2012 (eliminatória da National League 2012/13), a
  Thimphu League de 2013 a 2018 e a Super League de 2019 e 2020 (2ª divisão e eliminatória). 2013 tem duas edições:
  "2012/13" (de dezembro de 2012 a fevereiro de 2013) e "2013" (de setembro a novembro).
  - só o campeão (8): 1996 a 2000, 2002 e 2004 (as páginas não têm tabela nem os jogos da liga; 2006 também só tem o
    campeão na classificação, mas tem 6 jogos);
  - só a ordem: 2011 (SO_ORDEM);
  - tabela sem os gols e parte dos jogos: 2003 e 2005; tabela parcial e parte dos jogos: 2007 (a ordem dos 8, os números
    de 3) e 2008 (só os 3 primeiros);
  - em fases: 2001, a Super League (parte2.py);
  - tabela e todos os jogos: 1986 (a tabela de confrontos, sem as datas), 2009, 2010 e de 2012/13 a 2026.
- Jogos: da RSSSF (com a data); o ogol confere (2010, 2012/13, 2013, de 2015 em diante); a tabela da Wikipédia confere
  a da RSSSF.
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Bloco de regras comuns (30/12/2026): D-259 (o jogo interrompido e completado, 2024 e 2025: a data do início, o id na
  ordem de antes por data_ordem); D-246 (o dia com "?", 2003 e 2007). A ordem de 2001 já seguia a D-263 (pontos crus,
  grupos do mesmo tamanho).

Uso: python coleta/bhu-1/importar.py [temporada ...]   (ex.: 1986 2022)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_bhu import CLUBES, clube  # noqa: E402
from explicacoes import REBAIXAMENTO  # noqa: E402
from explicacoes import ARTILHEIRO, ARTILHEIRO_UMA_FONTE, CONSERTA_TEXTO, JOGO_CORRIGE, TABELA_RSSSF  # noqa: E402
from ler_rsssf import ARQUIVO, anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "bhu-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
PARTE_2 = {"2001"}
# sem tabela nem jogos da liga (a lista de campeões dá o campeão)
SO_CAMPEAO = {"1996", "1997", "1998", "1999", "2000", "2002", "2004"}
# a classificação só com o campeão, mas com os jogos conhecidos (2006: a página só dá o 3º e o 4º)
SO_CAMPEAO_COM_JOGOS = {"2006"}
# a tabela só com a ordem (2011: " 1.Yeedzin FC    Champions", sem números)
SO_ORDEM = {"2011"}
# a tabela final que vale, quando não é a "Final Table"
TITULO_TABELA = {"2008": "Top of Final Table"}
# 2 pontos por vitória em 1986 (Royal Bhutan Army 9-0-0, 18 pontos); 3 depois
PONTOS_VITORIA = {"1986": 2}
# o número de clubes quando a classificação não tem todos (2008: só os 3 primeiros; a RSSSF lista os 8 participantes)
N_CLUBES = {"2008": 8}
TEXTO_TEMPORADA = {
    "1986": "turno único com 10 clubes, todos os jogos no Changlimithang, em Thimphu; os 45 jogos vêm da tabela de "
            "confrontos da RSSSF (\"Crosstable\"), sem as datas e sem o mando (a casa de cada par está na linha de quem a "
            "RSSSF pôs primeiro); a Wikipédia diz que foi \"a one-off competition\"",
    "1996": "só o campeão (lista da RSSSF e Wikipédia; decisão do Guilherme de 23/12/2026); a página da RSSSF de 1996 só "
            "tem a final do \"8th Thimphu Championship\" (Bhutan Telecom Company IECH 1-1 Senao, IECH nos pênaltis), de "
            "outro torneio, que não entra como jogo da liga",
    "1997": "só o campeão (a RSSSF não tem a página do ano)",
    "1998": "só o campeão (a RSSSF não tem a página do ano)",
    "1999": "só o campeão (a RSSSF não tem a página do ano)",
    "2000": "só o campeão (lista da RSSSF e Wikipédia; decisão do Guilherme de 23/12/2026); a página da RSSSF de 2000 só "
            "tem a final do \"Inter-club League cum Knockout-tournament\" (Phuentsholing FC 1-0 Police), de outro "
            "torneio, que não entra como jogo da liga",
    "2002": "só o campeão: o Druk Pol ganhou a Super League (\"was to start in September; winners: DrukPol\"), da qual a "
            "RSSSF não tem os jogos nem a tabela; a A-Division de julho e agosto (11 clubes, 4 de Phuentsholing e 7 de "
            "Thimphu) era a fase de classificação para ela e fica fora, como a fase de Thimphu de 2001 (a RSSSF só tem "
            "6 resultados: Paro FC empatou com o Royal Bhutan Army; Thimphu FC 4-1 Transport United; Thimphu FC 5-1 "
            "Druk Pol; Druk Pol 5-0 RSTA; Drukstars 2-0 Paro FC; Drukstars 5-0 RBP)",
    "2003": "a RSSSF tem a tabela final só com os jogos, as vitórias, os empates, as derrotas e os pontos (sem os gols) e "
            "só os jogos do Druk United; ela anota \"[or 2 4 2]\" no Yeedzin e \"[or 2 0 6]\" no Ranjung United (outra "
            "campanha possível, com os mesmos pontos); a data da 1ª rodada é \"[May 17 (May 22?)]\"",
    "2004": "só o campeão: a RSSSF só tem o topo da tabela em 21 de maio (Yeedzin 13, Druk Pol 11, Transport United 10, "
            "Drukstars 10) e diz \"Transport United won championship and represent Bhutan in the AFC President Cup 2005\"",
    "2005": "a RSSSF tem a tabela final sem os gols e 5 jogos; ela anota que a soma não fecha (\"one more win than loss; "
            "odd number of draws; presumably Rigzung should have a 2-0-10 record\"); Druk Pol e Yeedzin empataram no 2º "
            "lugar (28 pontos; a primeira tabela da página dá os dois em 2º, a do fim põe o Yeedzin em 3º; o vice é o Druk "
            "Pol, como a lista da Wikipédia)",
    "2006": "só o campeão e 6 jogos; da tabela a RSSSF só tem o 3º (Royal Bhutan Army) e o 4º (Druk Pol)",
    "2007": "a RSSSF só tem as rodadas 11 a 14 e a tabela final com a ordem dos 8 clubes e os números do Transport United "
            "(14 jogos, 31 pontos), do Royal Bhutan Army (14 jogos, 22 pontos) e do Rigzung (14 jogos, 1-0-13, 3 "
            "pontos); RIHS e Rigzung foram à repescagem",
    "2008": "a RSSSF só tem os 3 primeiros da tabela final (e a tabela inteira depois de 7 rodadas) e 10 jogos com placar",
    "2009": "o Royal Bhutan Army (hoje Tensung) abandonou depois de 6 jogos (\"their matches in the second half of the "
            "season were cancelled\"); o 7º jogo dele, com o Choden, foi dado 0-2; todos os jogos em Thimphu, e a lista "
            "da RSSSF põe o mesmo clube na frente nos dois jogos de 19 pares: o mando não é conhecido",
    "2010": "todos os jogos em Thimphu; a lista da RSSSF (e o ogol) põe o mesmo clube na frente nos dois jogos de 19 "
            "pares: o mando não é conhecido",
    "2011": "turno único (\"played as single round robin due to planned National League which eventually was "
            "cancelled\"); a RSSSF e a Wikipédia só têm a ordem de chegada, sem os números",
    "2012/13": "1ª National League, de dezembro de 2012 a fevereiro de 2013: os 3 primeiros da A-Division de Thimphu de "
               "2012 e 3 clubes dos distritos",
    "2013": "a National League de setembro a novembro de 2013 (a segunda edição do ano, depois da 2012/13)",
    "2016": "o Bhutan Clearing abandonou no meio do turno (\"apparently withdrew at the halfway stage\"): os 5 jogos do "
            "returno foram dados 3-0 aos adversários",
    "2022": "a temporada \"2022/23\" da RSSSF, de agosto de 2022 a 6 de janeiro de 2023 (a \"2022\" da lista de campeões, "
            "da Wikipédia e do ogol); o High Quality United desistiu antes de começar (\"apparently withdrew\")",
}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and (j.get("vencedor") or j.get("empate")):   # vitória ou empate sem placar: só o resultado
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                res = "empates" if j.get("empate") else "vitorias" if c == j["vencedor"] else "derrotas"
                x[res] += 1
                x["pontos"] += 1 if res == "empates" else pv if res == "vitorias" else 0
            continue
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def casar(a: list[dict], b: list[dict], virado: bool = False) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par (com virado, o par invertido) com a data mais perto (até 40 dias);
    cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["visitante"], x["mandante"]) if virado else (x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for d, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados and (d <= 40 or d == 999):
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def conferir_ogol(r: dict, liga: list[dict], og: list[dict]) -> None:
    """Placar e data RSSSF x ogol; o jogo que o ogol dá com o mando trocado conta à parte."""
    idx = casar(liga, og)
    resto = [x for x in og if id(x) not in {id(y) for y in idx.values()}]
    sem = [j for j in liga if id(j) not in idx]
    vir = casar(sem, resto, virado=True)
    ok = dif = datas = trocado = 0
    for j in liga:
        x = idx.get(id(j))
        if x is None and id(j) in vir:
            x = vir[id(j)]
            trocado += 1
            if (x["gv"], x["gm"]) != (j["gm"], j["gv"]) and not j["awd"]:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol, com o mando "
                                 f"trocado: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']})")
            j["obs"].append(f"o ogol dá o mando trocado ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']})")
            continue
        if x is None or j["awd"]:
            continue
        if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']}")
        if x["data"] != j["data"] and x["data"] != j.get("data_ordem"):   # o ogol com o dia do fim do jogo completado (D-259)
            datas += 1
            if j["data"]:
                j["obs"].append(f"o ogol dá a data {x['data']}")
        j["hora"] = j.get("hora") or x.get("hora")
    r["conf"]["ogol"] = {"iguais": ok, "diferentes": dif, "mando_trocado": trocado, "datas_diferentes": datas,
                         "sem_par": len(liga) - len(idx) - len(vir), "jogos_ogol": len(og)}


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": PONTOS_VITORIA.get(tp, 3), "esperados": None,
         "formato": "", "n": 0, "art": []}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in SO_CAMPEAO:
        r["formato"] = "pontos corridos (sem a tabela: só o campeão)"
        return r
    tab = F.rsssf_tabela(tp, TITULO_TABELA.get(tp, "Final Table"))
    if tp in SO_CAMPEAO_COM_JOGOS:
        tab = []
    r["n"] = N_CLUBES.get(tp, len(tab))
    liga = F.rsssf_jogos(tp)
    for j in liga:   # correções com prova (explicacoes.JOGO_CORRIGE)
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("gm", "gv", "data", "data_ordem", "mandante", "visitante")}
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "") + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']}: " + ("corrigido: " if muda else "") + c["motivo"])
    if liga:
        r["fonte_jogos"] = "RSSSF"
    for x in F.rsssf_sem_placar(tp):
        if x["tipo"] in ("bt", "lt", "drw"):
            # regra comum (02/01/2027, RC5-084): "bt"/"lt" é vitória sem placar conhecido (vit_m/vit_v) e "drw" empate
            # sem placar (emp), não W.O.; o jogo entra sem os gols e conta na tabela; o id vai para o fim da temporada
            venc = {"bt": x["mandante"], "lt": x["visitante"]}.get(x["tipo"])
            j = F._novo(x["mandante"], x["visitante"], None, None, x["data"], "RSSSF", F.ler_rsssf.ARQUIVO[tp][:-5],
                        rodada=x["rodada"], secao=x["secao"], obs_fonte=x["obs"], vencedor=venc,
                        empate=x["tipo"] == "drw", data_ordem="9999-12-31")
            j["obs"].append((f"vitória do {venc} sem placar conhecido" if venc else "empate sem placar conhecido")
                            + f" (RSSSF: \"{x['linha']}\")")
            liga.append(j)
            continue
        r["obs"].append(f"sem placar na RSSSF, fora dos jogos: {x['mandante']} \"{x['tipo']}\" {x['visitante']}"
                        + (f" ({x['data']})" if x["data"] else "") + (f" [{x['obs'].strip('[] ')}]" if x["obs"] else ""))
    completa = bool(tab) and all(x["jogos"] is not None and x["v"] is not None for x in tab)
    if completa:
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    # ogol
    datas = sorted(j["data"] for j in liga if j["data"])
    og = F.ogol(tp, {j["mandante"] for j in liga} | {j["visitante"] for j in liga}, (datas[0], datas[-1]) if datas else None)
    if og and liga:
        conferir_ogol(r, liga, og)
    # tabela calculada x RSSSF
    pv = r["pv"]
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None}
    if completa and len(liga) >= r["esperados"]:
        calc = tabela(liga, pv)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c, {})
            if any(cc.get(k) != v for k, v in pub.items() if v is not None):
                r["difs"].append(f"tabela, {c}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
    # RSSSF x Wikipédia
    clubes_tab = {x["clube"] for x in tab}
    wt = {x["clube"]: x for x in F.wiki_tabela(tp, clubes_tab)} if clubes_tab else {}
    if wt:
        ok = 0
        for c, x in tab0.items():
            w = wt.get(c)
            if not w or w["v"] is None:
                continue
            a = (x["jogos"], x["v"], x["e"], x["d"]) + ((x["gp"], x["gc"]) if x["gp"] is not None else ())
            b = (w["jogos"], w["v"], w["e"], w["d"]) + ((w["gp"], w["gc"]) if x["gp"] is not None else ())
            if a != b:
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {a} x {b}")
            else:
                ok += 1
        r["conf"]["Wikipédia"] = ok
    # autores (RSSSF: 2007)
    for j in liga:
        if j["autores"]:
            j["gols"], j["gols_texto"] = autores(j)
    r["jogos"] = liga
    r["clf"], r["pub"] = classificacao(tp, of, tab, r)
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")] if (tab or liga) else []
    r["formato"] = formato(tp, r)
    return r


def autores(j: dict) -> tuple[list[dict], str]:
    """Os autores da linha de baixo do jogo (2001, 2007); sem fechar com o placar, ficam em gols_texto."""
    import ler_rsssf
    lados = ler_rsssf.autores(j["autores"])
    if len(lados) == 1:   # sem ";": todos do lado que fez gol
        lados = [lados[0], []] if j["gm"] and not j["gv"] else [[], lados[0]] if j["gv"] and not j["gm"] else []
    if len(lados) != 2 or (len(lados[0]), len(lados[1])) != (j["gm"], j["gv"]):
        return [], j["autores"].strip("[] ")
    gols = []
    for i, lado in enumerate(lados):
        for nome, mi, tipo in lado:
            clube_gol = (j["mandante"], j["visitante"])[i if tipo != "contra" else i]
            gols.append({"clube": clube_gol, "jogador": nome, "minuto": mi, "acrescimo": None, "tipo": tipo,
                         "fonte": "RSSSF"})
    return gols, ""


def classificacao(tp: str, of: dict, tab: list, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fid = ARQUIVO[tp][:-5]
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: {x['titulo'] or 'Table'})"}
           for x in tab if tp not in SO_ORDEM]
    if tp in SO_CAMPEAO_COM_JOGOS:
        return [{"posicao": 1, "clube": camp, "situacao": "campeao", "fonte": "RSSSF (lista de campeões; a página não "
                 "tem a tabela)", "observacao": ""}], []
    topo = [c for c in (camp, vice) if c]
    ordem = sorted(tab, key=lambda x: (x["pos"] is None, topo.index(x["clube"]) if x["clube"] in topo else len(topo)))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if x.get("v") is not None and x["pontos"] is not None and x["pontos"] != r["pv"] * x["v"] + x["e"]:
            ajuste = x["pontos"] - (r["pv"] * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        nota = x.get("obs") or ""
        caiu = re.search(r"(?i)relegat", nota) and not re.search(r"(?i)playoff", nota)
        obs = ""
        if x["pos"] is None:
            obs = "abandonou a liga (RSSSF: sem posição)"
        elif re.search(r"\[(or [^\]]*)\]", nota):
            obs = "a RSSSF anota \"" + re.search(r"\[(or [^\]]*)\]", nota).group(1) + "\" (outra campanha possível)"
        elif re.search(r"(?i)relegation playoff", nota):
            obs = "foi à repescagem"
        elif re.search(r"(?i)dissolved", nota):
            obs = "dissolvido depois da temporada (RSSSF)"
        sit = "campeao" if x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": sit,
                    "fonte": "RSSSF" + (" (só a ordem)" if tp in SO_ORDEM else " (com o campeão da lista em cima)"),
                    "observacao": obs})
    return clf, pub


def formato(tp: str, r: dict) -> str:
    if tp in SO_CAMPEAO_COM_JOGOS:
        return "pontos corridos (sem a tabela: só o campeão e parte dos jogos)"
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    s = f"pontos corridos, {r['n']} clubes"
    if tp == "1986" or tp == "2011":
        s += ", turno único"
    if tp in SO_ORDEM:
        return s + " (só a ordem de chegada)"
    if tp == "2008":
        return s + " (só os 3 primeiros da tabela e parte dos jogos)"
    if all(x.get("vitorias") is not None and x.get("gols_pro") is None for x in r["clf"]):
        s += " (tabela sem os gols"
        return s + (" e parte dos jogos)" if r["jogos"] else ")")
    if any(x.get("vitorias") is None for x in r["clf"]):
        return s + " (tabela parcial e parte dos jogos)"
    if r["esperados"] and len(r["jogos"]) < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def _tipografia(nome: str) -> str:
    """A grafia sem as diferenças de tipografia: maiúsculas, acentos, hífen ou espaço, apóstrofo, hífen dobrado."""
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'\-]+", " ", n).strip()


def juntar_grafias(res: list[dict]) -> None:
    """O mesmo jogador escrito de jeitos que só diferem na tipografia (maiúsculas, acentos, hífen, apóstrofo), no mesmo
    clube: fica a grafia mais usada na liga (parecer da revisão de 30/12/2026). Grafias com outra letra ou sem o artigo
    não se juntam: sem prova de que é o mesmo jogador."""
    cont = defaultdict(Counter)
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                cont[(g["clube"], _tipografia(g["jogador"]))][g["jogador"]] += 1
    canon = {}
    for k, c in cont.items():
        if len(c) > 1:
            melhor = sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0]
            for nome in c:
                canon[(k[0], nome)] = melhor
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                g["jogador"] = canon.get((g["clube"], g["jogador"]), g["jogador"])


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # os nomes dos artigos da Wikipédia ("1986 A-Division (Bhutan)", "2013 Bhutan National League", "2019 Bhutan
    # Premier League") e da RSSSF (2001: "Super League [Start Aug 12] in Phuentsholing")
    if tp == "2001":
        return "A-Division 2001 (Super League)"
    if tp < "2012":
        return f"A-Division {tp}"
    if tp < "2019":
        return f"Bhutan National League {tp}"
    return f"Bhutan Premier League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in ARTILHEIRO_UMA_FONTE:   # D-75: o artilheiro de uma fonte só fica na observação
            r["obs"].append(ARTILHEIRO_UMA_FONTE[r["tp"]])
    for r in res:   # o rebaixamento que a tabela não marca ou que a página desfaz (explicacoes.REBAIXAMENTO)
        for c, (caiu, nota) in REBAIXAMENTO.get(r["tp"], {}).items():
            linha = next((x for x in r["clf"] if x["clube"] == c), None)
            if linha is None:
                if not caiu:
                    continue
                linha = {"posicao": len(r["clf"]) + 1, "clube": c, "jogos": None, "vitorias": None, "empates": None,
                         "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                         "situacao": "", "fonte": "RSSSF (a nota da página)", "observacao": ""}
                r["clf"].append(linha)
            if linha["situacao"] != "campeao":
                linha["situacao"] = "rebaixado" if caiu else ""
            linha["observacao"] = "; ".join(x for x in (linha["observacao"], nota) if x)
    juntar_grafias(res)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados = set()
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of.get("vice")) if c}
        vice = of["vice"] if not r["clf"] or len(r["clf"]) < 2 else r["clf"][1]["clube"]
        if of["vice"] and len(r["clf"]) >= 2 and r["clf"][1]["clube"] != of["vice"]:
            r["obs"].append(f"o vice da Wikipédia ({of['vice']}) não é o 2º da tabela ({r['clf'][1]['clube']})")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] if (r["clf"] and len(r["clf"]) > 1 or r["jogos"]) else "",
                     "formato": r["formato"], "campeao": of["campeao"] or "", "vice": vice or "", "co_campeao": "",
                     "fontes": "lista de campeões (RSSSF)" + ("; vice: Wikipédia" if of["vice"] and len(r["clf"]) < 2 else "")
                               + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "")
                               + ("; tabela: RSSSF" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # data_ordem: o dia que ordena os ids quando a data do pacote é outra (D-259: o jogo completado fica com o dia do
        # início e o id na ordem do dia do fim, como antes)
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "9999",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j["gm"] is None and j.get("vencedor"):
                esp = "vit_m" if j["vencedor"] == j["mandante"] else "vit_v"
            elif j["gm"] is None and j.get("empate"):
                esp = "emp"
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
        for a in ARTILHEIRO.get(tp, []):
            ar_l.append(dict(a, temporada=tp))
            if a.get("clube"):
                usados.add(a["clube"])
        conferida = bool(r["pub"]) and bool(r["esperados"]) and len(jogos) >= (r["esperados"] or 0)
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # os nomes de cada fonte (RSSSF: os das tabelas e dos jogos; ogol e Wikipédia)
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    import ler_rsssf
    for r in res:
        tp = r["tp"]
        if tp in SO_CAMPEAO:
            continue
        ini = anos(tp)[0]
        p = ler_rsssf.pagina(tp)
        for x in [y for t in p["tabelas"] for y in t] + p["jogos"] + p["cruzada"]:
            for nm in ([x["nome"]] if "nome" in x else [x["mandante"], x["visitante"]]):
                c = clube(nm, tp)
                if c in usados:
                    nomes_fonte[c]["rsssf"].add((nm, ini))
        ed = F.OGOL_EDICAO.get(tp)
        if ed and (DADOS / "ogol" / f"{ed}.json").exists():
            for o in json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")):
                for nm in (o["mandante"], o["visitante"]):
                    c = clube(nm, tp)
                    if c in usados:
                        nomes_fonte[c]["ogol"].add((nm, ini))
        for x in F.wiki_tabela(tp, {y["clube"] for y in r["clf"]}) if r["clf"] else []:
            nomes_fonte[x["clube"]]["wikipedia"].add((x["nome"], ini))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "bhu-1", "nome": "Campeonato Butanês", "nome_curto": "Butanês", "tipo": "liga", "nivel": 1,
        "pais": "BHU", "pais_nome": "Butão", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Butanês",
        "menu_painel": "Butão · 1ª divisão", "do_painel": "do Campeonato Butanês", "o_painel": "o Campeonato Butanês",
        "observacao": "a A-Division de Thimphu (1986 e de 1996 a 2011, a 1ª divisão de fato) e a liga nacional (National "
                      "League de 2012/13 a 2018, Premier League de 2019 em diante); de 1987 a 1995 não há edição; de 1996 "
                      "a 2008 e em 2011 só o campeão ou dados parciais"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "BHU", "nome": "Butão", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
              "| difs", len(r["difs"]), r["difs"][:3])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
