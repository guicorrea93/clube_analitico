"""Monta o pacote da 1ª divisão da Índia (ind-1) em data/coleta/ind-1/pacote/. Escrito a partir do coleta/idn-1/importar.py
(o formato do pacote, a tabela calculada, o casamento dos jogos entre fontes e a escrita dos CSVs), com as fases de cada
edição em edicoes.py.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 38 edições): a NFL de 1996/97 a 2006/07 (11), a
  I-League de 2007/08 a 2021/22 (15) e a ISL de 2014 a 2025/26 (12; 2014, 2015 e 2016 não oficiais). De 2017/18 a
  2021/22 as duas ligas valem como 1ª divisão: cada uma é uma edição própria da temporada ("2017/18 I-League" e "2017/18
  ISL"). Fora: antes de 1996/97 (não havia liga nacional), a I-League de 2022/23 em diante (2ª divisão), as copas
  (Federation Cup, Super Cup, Durand, IFA Shield), o Santosh Trophy, as ligas estaduais e 2026/27 (em andamento).
- Campeão: campeoes.py (a lista da RSSSF, com a regra da ISL de cada época e o 2023/24 do Shield). Vice: o derrotado da
  final nas edições de playoff (ISL de 2014 a 2022/23); nas outras, o 2º da classificação.
- Jogos: os da RSSSF, fase a fase (fontes.rsssf_fase); 2010/11 e 2011/12 (a RSSSF só tem a tabela) e a ISL de 2025/26
  (a RSSSF só tem a tabela) pelo ogol, com o jogo que falta no ogol pela matriz da Wikipédia (sem a data). O ogol confere
  os placares nas outras; a matriz de resultados da Wikipédia também.
- Classificação: a tabela final da RSSSF (nas edições de playoff, a da fase de liga com o campeão e o vice em cima; nas
  em fases, parte2.classificacao_fases).
- Conferência: a tabela calculada dos jogos contra a da RSSSF (fase a fase, grupo a grupo); a tabela da RSSSF contra a
  da Wikipédia; RSSSF x ogol nos placares; os placares que ficam contra a matriz da Wikipédia.

Uso: python coleta/ind-1/importar.py [temporada ...]   (ex.: 1996/97 "2017/18 ISL")
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402
import parte2  # noqa: E402
from campeoes import NAO_OFICIAL, lista  # noqa: E402
from clubes_ind import CLUBES  # noqa: E402
from edicoes import EDICOES, anos  # noqa: E402
from explicacoes import ARTILHEIRO_RSSSF, ANULADOS, DERROTA_DUPLA, JOGO_CORRIGE, PONTO_DADO, TABELA_RSSSF  # noqa: E402
from explicacoes import NAO_REBAIXADO, REBAIXADO  # noqa: E402
from explicacoes import ARTILHEIRO_CONFERE, CIDADE_EPOCA, GRAFIA_UMA_LETRA, OBS_LINHA  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "ind-1"
PACOTE = DADOS / "pacote"
PV = 3
TEXTO_TEMPORADA = {
    "1996/97": "primeira liga nacional (\"Philips National League\"): dois grupos de 6 em turno único (de dezembro de "
               "1996 a janeiro de 1997; a RSSSF dá só os dias de cada rodada) e a segunda fase com os 4 primeiros de "
               "cada grupo, em turno e returno, sem os pontos da primeira",
    "1998/99": "dois grupos de 6 em turno e returno e a \"Super League\" com os 3 primeiros de cada, em turno e returno "
               "(o primeiro turno em Margao e o segundo em Calcutá), sem os pontos da primeira fase",
    "2005/06": "o Fransa-Pax abandonou o campeonato depois do primeiro turno (o dono acusou a federação de querer "
               "rebaixar o clube; o artigo do clube dá 30/01/2006): o jogo com o Air-India de 03/02/2006 foi dado 0-3 (\"Fransa "
               "dns\") e os 9 do returno não foram disputados (RSSSF: \"n/p\"); o Fransa-Pax fica na tabela com os 9 jogos",
    "2006/07": "a última NFL (a RSSSF já conta como I-League, a Wikipédia ainda como NFL)",
    "2007/08": "primeira I-League (a RSSSF chama de \"12th National Football League\")",
    "2012/13": "o Mohun Bagan perdeu 12 pontos pelo jogo contra o East Bengal (9 de dezembro de 2012), abandonado com 1-0 "
               "para o East Bengal no intervalo, quando um jogador do Mohun Bagan foi atingido por um objeto atirado pela "
               "própria torcida e o time não voltou: o jogo foi dado ao East Bengal por 3-0 (o Mohun Bagan foi excluído e "
               "readmitido em 15/01/2013, com a perda dos pontos)",
    "2014": "primeira ISL (Indian Super League), liga de franquias de outubro a dezembro, organizada pela IMG-Reliance e "
            "não reconhecida pela AFC como 1ª divisão; a I-League seguia como a 1ª divisão oficial",
    "2017/18 I-League": "de 2017/18 a 2021/22 a ISL e a I-League dividiram o 1º nível (a AFC reconheceu as duas, e a "
                        "lista de campeões da Wikipédia conta as duas como \"joint top-tier\")",
    "2017/18 ISL": "a ISL passa a ser reconhecida pela AFC como 1ª divisão, ao lado da I-League (de 2017/18 a 2021/22); "
                   "primeira ISL em temporada de inverno (de novembro a março)",
    "2019/20 I-League": "parada pela pandemia de covid-19 em março de 2020, com o Mohun Bagan já campeão matemático; a "
                        "AIFF encerrou a temporada e declarou o Mohun Bagan campeão (a tabela e os jogos são os da parada)",
    "2020/21 I-League": "por causa da pandemia, jogada toda em Calcutá: a primeira fase em turno único e a segunda em dois "
                        "grupos (o do título, com os 6 primeiros, e o do rebaixamento, com os outros 5) em turno único, "
                        "com os pontos da primeira fase",
    "2021/22 I-League": "jogada toda em Calcutá: a primeira fase em turno único e a segunda em dois grupos (o do título, "
                        "com os 7 primeiros, e o do rebaixamento, com os outros 6) em turno único, com os pontos da "
                        "primeira fase; a última I-League como 1ª divisão (é a 2ª desde 2022/23)",
    "2022/23": "a ISL passa a ser a única 1ª divisão, com acesso da I-League; playoff de 6 (a eliminatória do 3º ao 6º, "
               "as semifinais em ida e volta e a final); o campeão é o ATK Mohun Bagan, vencedor do playoff, como a RSSSF, "
               "a ESPN e o anúncio da AIFF (\"2022/23 é a última temporada em que o vencedor do playoff é o campeão\"; "
               "decisão do Guilherme de 23/12/2026); a lista de campeões da Wikipédia dá o título ao Mumbai City, do Shield",
    "2025/26": "turno único de 13 rodadas, de fevereiro a maio de 2026, sem playoff (a temporada atrasou: o contrato "
               "comercial da liga, o \"Master Rights Agreement\" da FSDL com a AIFF, venceu em dezembro de 2025 e a "
               "concorrência de outubro de 2025 não teve propostas); o Hyderabad FC mudou para Nova Délhi como Sporting "
               "Club Delhi",
}


def tabela(jogos: list[dict]) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "pontos": 0})
    for j in jogos:
        if j.get("derrota_dupla"):
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["d"] += 1
            continue
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gp"] += gp
            x["gc"] += gc
            x["v" if gp > gc else "d" if gp < gc else "e"] += 1
            x["pontos"] += PV if gp > gc else 1 if gp == gc else 0
    return t


def casar(a: list[dict], b: list[dict]) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes (o mesmo mando) com a data mais perto; cada um casa uma vez."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) \
        if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a)
                    for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))), key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def vencedor(j: dict) -> str | None:
    if j["gm"] is None:
        return None
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
    return None


def autores(j: dict) -> tuple[list[dict], str]:
    if j["autores"] and j.get("awd"):   # no jogo dado, o colchete de baixo é a nota do jogo (2012/13)
        j["obs"].append("RSSSF: \"" + re.sub(r"\s+", " ", j["autores"]).strip("[] ") + "\"")
        return [], ""
    if not j["autores"] or j["gm"] is None or not (j["gm"] or j["gv"]):
        return [], ""
    a = ler_rsssf.autores(j["autores"], j["gm"], j["gv"], j["nome_m"], j["nome_v"])
    bruto = re.sub(r"\s+", " ", j["autores"]).strip("[] ")
    if not a:
        return [], bruto
    gols = []
    for lado, clube in zip(a, (j["mandante"], j["visitante"])):
        for nome, mi, ac, tipo in lado:
            if mi is not None and mi > 90 and ac is None and not j["prorrogacao"]:
                mi, ac = 90, mi - 90
            gols.append({"clube": clube, "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
    return gols, ""


def _diferencas(r: dict, rot: str, pub: list[dict], calc: dict[str, dict]) -> int:
    n = 0
    for x in pub:
        c = calc.get(x["clube"], {})
        a = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
        b = tuple(c.get(k, 0) for k in ("jogos", "v", "e", "d", "gp", "gc"))
        if a != b:
            n += 1
            r["difs"].append(f"tabela, {rot}, {x['clube']}: RSSSF {a[0]} {a[1]}-{a[2]}-{a[3]} {a[4]}-{a[5]}, jogos "
                             f"{b[0]} {b[1]}-{b[2]}-{b[3]} {b[4]}-{b[5]}")
    return n


def edicao(e: dict, of: dict) -> dict:
    tp = e["tp"]
    r = {"e": e, "of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "esperados": 0, "formato": "", "n": 0, "tab_conf": [0, 0]}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    partes = [(f, F.rsssf_fase(tp, f)) for f in e["fases"]]
    # o jogo abandonado: a derrota dada aos dois (DERROTA_DUPLA) ou fora (sem resultado mantido)
    for f, d in partes:
        fica = []
        for j in d["jogos"]:
            if j.get("especial") == "abd":
                motivo = DERROTA_DUPLA.get((tp, j["mandante"], j["visitante"]))
                if not motivo:
                    r["obs"].append(f"{j['mandante']} x {j['visitante']}: abandonado e fora do pacote ({j['nota']})")
                    continue
                j.update(derrota_dupla=True, awd=True)
                j["obs"].append("derrota dada aos dois, sem placar: " + motivo)
            elif j.get("especial"):
                continue
            if (tp, j["mandante"]) in ANULADOS or (tp, j["visitante"]) in ANULADOS:
                quem = j["mandante"] if (tp, j["mandante"]) in ANULADOS else j["visitante"]
                j["anulado"] = ANULADOS[(tp, quem)]
            fica.append(j)
        d["jogos"] = fica
    og = F.ogol(tp)
    liga = partes[0]
    # a fase de liga sem jogos na RSSSF (2010/11, 2011/12, 2025/26): os do ogol (só as rodadas), e o que falta pela
    # matriz da Wikipédia
    if not liga[1]["jogos"] and og:
        jj = [dict(j, fase=liga[0]["nome"]) for j in og if re.match(r"^R\d+$", j["fase_ogol"])]
        tab0 = next(iter(liga[1]["tabelas"].values()), [])
        esperados = sum(x["jogos"] for x in tab0) // 2
        if len(jj) < esperados:
            # no turno único (2025/26) o par joga uma vez só: o mando pode divergir entre as fontes
            unico = esperados == len(tab0) * (len(tab0) - 1) // 2
            par = (lambda m, v: frozenset((m, v))) if unico else (lambda m, v: (m, v))
            tem = {par(j["mandante"], j["visitante"]) for j in jj}
            faltam = [F.novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + e["wiki"], fase=liga[0]["nome"],
                             obs=["o ogol não tem o jogo: da matriz de resultados da Wikipédia (sem a data)"],
                             nome_m=m, nome_v=v)
                      for (m, v), (gm, gv) in F.wiki_resultados(tp).items() if par(m, v) not in tem]
            if len(jj) + len(faltam) <= esperados:
                jj += faltam
                if faltam:
                    r["obs"].append(f"{len(faltam)} jogo(s) que o ogol não tem, pela matriz de resultados da Wikipédia "
                                    "(sem a data)")
        liga[1]["jogos"] = jj
        r["fonte_jogos"] = "ogol"
        r["obs"].append("jogos pelo ogol (a RSSSF só tem a tabela final)")
    jogos = [j for _, d in partes for j in d["jogos"]]
    # correções com prova (explicacoes.JOGO_CORRIGE)
    for j in jogos:
        c = JOGO_CORRIGE.get((tp, j["mandante"], j["visitante"], j["data"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data", "data_ordem", "pm", "pv")}
            if muda.get("mandante") == j["visitante"] and muda.get("visitante") == j["mandante"]:   # o mando trocado
                j["nome_m"], j["nome_v"] = j["nome_v"], j["nome_m"]
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
    # RSSSF x ogol (os placares), quando a base é a RSSSF
    if r["fonte_jogos"] == "RSSSF" and og:
        idx = casar(jogos, og)
        ok = dif = 0
        for j in jogos:
            x = idx.get(id(j))
            if not x or j.get("awd"):
                continue
            if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif, len(og))
        # o jogo da RSSSF sem par no ogol com o mesmo mando: o ogol tem o par com o mando trocado?
        usados_og = {id(x) for x in idx.values()}
        for j in jogos:
            if id(j) in idx or j.get("awd"):
                continue
            x = next((x for x in og if id(x) not in usados_og and (x["mandante"], x["visitante"]) == (j["visitante"], j["mandante"])
                      and x["data"] and j["data"] and abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days) <= 3), None)
            if x:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (o ogol dá o mando "
                                 f"trocado: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']})")
    # os placares x a matriz de resultados da Wikipédia (fase de liga de turno e returno)
    wr = F.wiki_resultados(tp)
    if wr and not any(f.get("acumulada") for f in e["fases"]):   # (nas acumuladas a 1ª matriz pode ser de outra fase)
        ok = dif = 0
        for j in liga[1]["jogos"]:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd") or j["fonte"] == "Wikipédia":
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    # o mesmo clube na frente nos dois jogos do par (a lista da RSSSF não diz o mando, ou os jogos foram em campo neutro)
    for f, d in partes:
        if f["tipo"] == "mata_mata":
            continue
        rep = [k for k, n in Counter((j["grupo"], j["mandante"], j["visitante"]) for j in d["jogos"]).items() if n > 1]
        if rep:
            n_og = Counter((j["mandante"], j["visitante"]) for j in og)
            igual_og = sum(1 for _, m, v in rep if n_og[(m, v)] > 1)
            r["obs"].append(f"{f['nome']}: em {len(rep)} par(es) a RSSSF põe o mesmo clube na frente nos dois jogos "
                            f"({', '.join(f'{m} x {v}' for _, m, v in rep[:4])}{'...' if len(rep) > 4 else ''}); "
                            + (f"o ogol também ({igual_og} deles); " if igual_og else "") +
                            "sem outra fonte do mando, fica a ordem da RSSSF")
    # autores (RSSSF)
    for j in jogos:
        j["gols"], txt = autores(j)
        if txt:
            j["gols_texto"] = txt
    # tabela calculada x tabela da RSSSF, fase a fase e grupo a grupo; jogos esperados
    esperados = 0
    primeira = tabela([j for j in partes[0][1]["jogos"] if not j.get("anulado")])
    wts = F.wiki_tabelas(tp)
    for f, d in partes:
        if f["tipo"] == "mata_mata":
            esperados += len(d["jogos"])
            continue
        for g, pub in d["tabelas"].items():
            rot = f["nome"] + (f", {g}" if g else "")
            if f.get("acumulada"):
                calc_g = tabela([j for j in d["jogos"]])
                calc = {c: {k: primeira[c][k] + calc_g[c][k] for k in primeira[c]} for c in (y["clube"] for y in pub)}
                esp = (sum(x["jogos"] for x in pub) - sum(primeira[x["clube"]]["jogos"] for x in pub)) // 2
            else:
                calc = tabela([j for j in d["jogos"] if j["grupo"] == g and not j.get("anulado")])
                esp = sum(x["jogos"] for x in pub) // 2
            esperados += esp
            n_g = sum(1 for j in d["jogos"] if j["grupo"] == g)
            if n_g >= esp:
                difs = _diferencas(r, rot, pub, calc)
                r["tab_conf"][0 if not difs else 1] += 1
            else:
                r["obs"].append(f"{rot}: {n_g} de {esp} jogos (a tabela não fecha com os jogos)")
            for x in pub:
                aj = x["pontos"] - (PV * x["v"] + x["e"])
                if aj:
                    x["ajuste"] = aj
            # a tabela da RSSSF x a da Wikipédia (a do mesmo conjunto de clubes)
            alvo = {x["clube"] for x in pub}
            w = next((t for t in wts if {y["clube"] for y in t} == alvo), None)
            if w:
                wd = {y["clube"]: y for y in w}
                n_dif = 0
                for x in pub:
                    y = wd[x["clube"]]
                    if (y["jogos"], y["v"], y["e"], y["d"], y["gp"], y["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                        n_dif += 1
                        r["difs"].append(f"tabela RSSSF x Wikipédia, {rot}, {x['clube']}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} "
                                         f"{x['gp']}-{x['gc']} x {y['jogos']} {y['v']}-{y['e']}-{y['d']} {y['gp']}-{y['gc']}")
                r["conf"].setdefault("tabelas da Wikipédia", [0, 0])
                r["conf"]["tabelas da Wikipédia"][0] += 1
                r["conf"]["tabelas da Wikipédia"][1] += n_dif
    r["esperados"] = esperados
    # campeão, vice e classificação
    camp = of["campeao"]
    final = [j for f, d in partes if f["nome"] == "Final" for j in d["jogos"]]
    vice = None
    if final:
        vf = vencedor(final[-1])
        perdeu = final[-1]["visitante"] if vf == final[-1]["mandante"] else final[-1]["mandante"]
        if int(tp[:4]) <= 2022:
            if vf != camp:
                raise SystemExit(f"{tp}: a final dá {vf}, a lista dá {camp}")
            vice = perdeu
        else:
            r["obs"].append(f"playoff: {vf} venceu a final contra o {perdeu} (o campeão é o do Shield, {camp})")
    if len(partes) > 1 and partes[1][0]["tipo"] != "mata_mata":
        linhas = parte2.classificacao_fases(partes)
    else:
        linhas = list(next(iter(liga[1]["tabelas"].values()), []))
    if final and vice:
        topo = [camp, vice]
        linhas = sorted(linhas, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else 2)
        shield = next(iter(liga[1]["tabelas"].values()))[0]["clube"]
        if int(tp[:4]) >= 2019 and shield != camp:
            r["obs"].append(f"o 1º da fase de liga (League Winners Shield) foi o {shield}")
    # os pontos dados por jogo não disputado (explicacoes.PONTO_DADO): a classificação fica na ordem da tabela oficial
    dados = {c: v for (t_, c), v in PONTO_DADO.items() if t_ == tp}
    if dados:
        linhas = [dict(x, pontos=x["pontos"] + dados[x["clube"]][0]) if x["clube"] in dados else x for x in linhas]
        linhas.sort(key=lambda x: -x["pontos"])
        for c, (n_, motivo) in dados.items():
            r["obs"].append(f"{c}: {n_:+d} ponto(s) fora de campo: {motivo}")
    if vice is None and len(linhas) > 1:
        vice = linhas[1]["clube"] if linhas[0]["clube"] == camp else linhas[0]["clube"]
    if linhas and linhas[0]["clube"] != camp:
        raise SystemExit(f"{tp}: o 1º da classificação é {linhas[0]['clube']}, o campeão é {camp}")
    r["vice"] = vice
    for i, x in enumerate(linhas, 1):
        nota = x.get("resto", "")
        obs_l = ""
        if final and x["clube"] == camp and vice:
            obs_l = "campeão (venceu a final do playoff)"
        elif final and x["clube"] == vice and int(tp[:4]) <= 2022:
            obs_l = "vice (perdeu a final do playoff)"
        if re.search(r"(?i)excluded", nota):
            obs_l = "excluído depois da temporada (RSSSF: \"Excluded\"; sem licença para a seguinte)"
        aj = x["pontos"] - (PV * x["v"] + x["e"])
        if aj and not x.get("ajuste"):
            x["ajuste"] = aj
        if aj and x["clube"] not in dados:
            r["obs"].append(f"{x['clube']}: {aj:+d} ponto(s) na tabela (RSSSF; punição)")
        if x["clube"] in dados:
            obs_l = "ponto dado fora de campo (jogo não disputado)"
        sit = "campeao" if x["clube"] == camp else "rebaixado" if re.search(r"(?i)\brelegated\b", nota) else ""
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": aj or "", "situacao": sit,
                         "fonte": "RSSSF" + (" (com o campeão e o vice em cima)" if final and int(tp[:4]) <= 2022 else ""),
                         "observacao": obs_l})
    # as tabelas publicadas (todas as fases e grupos)
    fid = e["arq"][:-5]
    for f, d in partes:
        for g, pub in d["tabelas"].items():
            for x in pub:
                r["pub"].append({"fase": f["nome"], "grupo": g if f["tipo"] == "grupos" else "", "posicao": x["pos"],
                                 "nome_fonte": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"],
                                 "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"],
                                 "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: {f['nome']}{', ' + g if g else ''})"})
    if of["regra"] and e["liga"] == "ISL" and not of.get("divergencia"):
        r["obs"].append("campeão: " + of["regra"])
    if of.get("divergencia"):
        r["obs"].append("campeão: " + of["divergencia"])
    # as fases do pacote (as duas âncoras da segunda fase de 2020/21 e 2021/22 são os grupos da mesma fase)
    vistas = []
    for f, d in partes:
        if f["nome"] in [x[0] for x in vistas]:
            continue
        grupos = {j["grupo"] for ff, dd in partes if ff["nome"] == f["nome"] for j in dd["jogos"] if j["grupo"]}
        vistas.append((f["nome"], "grupos" if f["tipo"] == "grupos" else f["tipo"], f["serie"],
                       len(grupos) if f["tipo"] == "grupos" else ""))
    r["fases"] = vistas
    r["ordem_fase"] = {nome: k for k, (nome, *_r) in enumerate(vistas)}
    r["jogos"] = jogos
    r["n"] = len(r["clf"])
    r["formato"] = formato(tp, r, partes)
    return r


def formato(tp: str, r: dict, partes: list) -> str:
    n = r["n"]
    e = r["e"]
    if tp == "1996/97":
        return "duas fases: 2 grupos de 6 em turno único e a segunda fase com 8 em turno e returno"
    if tp == "1998/99":
        return "duas fases: 2 grupos de 6 em turno e returno e a Super League com 6 em turno e returno"
    if tp in ("2020/21 I-League", "2021/22 I-League"):
        g = [len(d["tabelas"][f["grupo"]]) for f, d in partes if f.get("grupo")]
        return (f"duas fases: turno único com {n} clubes e os grupos do título ({g[0]}) e do rebaixamento ({g[1]}) em "
                "turno único, com os pontos acumulados")
    s = f"pontos corridos, {n} clubes"
    if tp == "2025/26":
        s = f"turno único, {n} clubes"
    if not r["jogos"]:
        s += " (sem jogos: só a tabela final)"
    if any(f["nome"] == "Final" for f in e["fases"]):
        s += ", e playoff (" + ("eliminatória, " if any(f["nome"] == "Eliminatória" for f in e["fases"]) else "") + \
             "semifinais em ida e volta e final)"
    if tp == "2019/20 I-League":
        s += " (interrompida)"
    return s


def nome_oficial(tp: str, e: dict) -> str:
    rot = tp.replace(" I-League", "").replace(" ISL", "")
    if e["liga"] == "NFL":
        return f"National Football League {rot}"
    if e["liga"] == "I-League":
        return f"I-League {rot}"
    return f"Indian Super League {rot}"


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def rebaixamento(cf_l: list[dict]) -> None:
    """Revisão de 30/12/2026: os rebaixados que a página prova e os readmitidos (explicacoes.REBAIXADO e NAO_REBAIXADO)."""
    achou = set()
    for c in cf_l:
        t, cl = c["temporada"], c["clube"]
        for tab, sit in ((REBAIXADO, "rebaixado"), (NAO_REBAIXADO, "")):
            nota = tab.get(t, {}).get(cl)
            if nota and c["situacao"] != "campeao":
                c["situacao"] = sit
                c["observacao"] = "; ".join(x for x in (c.get("observacao") or "", nota) if x)
                achou.add((t, cl))
    falta = [(t, cl) for tab in (REBAIXADO, NAO_REBAIXADO) for t, d in tab.items() for cl in d if (t, cl) not in achou]
    if falta:
        raise SystemExit(f"rebaixamento: clube fora da classificação: {falta}")


def _chave_nome(nome: str) -> str:
    """O nome sem acento, caixa, apóstrofo e hífen (a junção de grafias do mesmo jogador)."""
    import unicodedata
    n = re.sub(r"['’‘`´ʻʼ]", "", nome.replace("ı", "i"))
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z]+", " ", n).split())


def _maiusculas(nome: str) -> bool:
    """O primeiro e o último nome com a maiúscula ("Mohammad Kassas", não "Mohammad kassas" nem "wAlid Al-Miri")."""
    p = [w for w in re.split(r"[\s.]+", nome.strip(" *}")) if w and w[0].isalpha()]
    return bool(p) and p[0][0].isupper() and p[-1][0].isupper() and not (len(p[0]) > 1 and p[0][1].isupper() and
                                                                           p[0][0].islower())


def grafias(jogos: list[dict], curtos: bool = False) -> tuple[int, int]:
    """Recado da revisão de 02/01/2027 (regra comum d): as grafias do mesmo autor no mesmo clube e temporada ficam com
    uma só, a mais usada: (1) as que só mudam por acento, caixa, espaço, apóstrofo ou hífen; (2) o nome curto, só o
    sobrenome, com o nome com inicial ou prenome, quando ele é o único com aquele sobrenome no clube e na temporada (a prova do
    nome curto; com dois ou mais, como "S.Kutsov" e "V.Kutsov", ficam separados), só com curtos (a kgz-1, KGZ1-006; nas
    outras ligas o nome curto só junta com prova). Fica a grafia sem sobra da página ("*", "}"), com a maiúscula no
    primeiro e no último nome e, entre essas, a mais usada. Devolve (pares, curtos)."""
    por = defaultdict(Counter)
    for j in jogos:
        for g in j.get("gols") or []:
            if g.get("jogador"):
                por[g["clube"]][g["jogador"]] += 1
    troca, n1, n2 = {}, 0, 0
    for c, cont in por.items():
        grupos = defaultdict(list)
        for nm in cont:
            grupos[_chave_nome(nm).replace(" ", "")].append(nm)   # (o espaço também: "P J Jose" = "PJ Jose")
        final = {}
        for k, nms in grupos.items():
            alvo = max(nms, key=lambda x: (not re.search(r"[*{}\[\]´`]", x), _maiusculas(x), cont[x], len(x), x))
            for nm in nms:
                if nm != alvo:
                    troca[(c, nm)] = alvo
                    n1 += 1
            final[k] = sum(cont[x] for x in nms), alvo
        longos = defaultdict(list)   # sobrenome -> os nomes com mais de uma parte
        for k, (_, alvo) in final.items():
            partes = _chave_nome(alvo).split()
            if len(partes) > 1:
                longos[partes[-1]].append(alvo)
        for k, (_, alvo) in final.items():
            t = _chave_nome(alvo).split()
            if curtos and len(t) == 1 and len(longos.get(t[0], [])) == 1:
                for nm in grupos[k]:
                    troca[(c, nm)] = longos[t[0]][0]
                n2 += 1
    for j in jogos:
        for g in j.get("gols") or []:
            novo = troca.get((g["clube"], g.get("jogador")))
            if novo:
                g["jogador"] = novo
    return n1, n2


def notas_linha(cf_l: list[dict]) -> None:
    """A nota da linha (explicacoes.OBS_LINHA) e o nome e a cidade de época (CIDADE_EPOCA; D-29 a 1), na observação."""
    for c in cf_l:
        a = int(c["temporada"][:4])
        notas = [OBS_LINHA.get((c["temporada"], c["clube"]))] + \
            [t for de, ate, t in CIDADE_EPOCA.get(c["clube"], []) if de <= a <= ate]
        c["observacao"] = "; ".join(x for x in (c.get("observacao") or "", *notas) if x)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    of = {o["temporada"]: o for o in lista()}
    res = [edicao(e, of[e["tp"]]) for e in EDICOES if not so or e["tp"] in so]
    for r in res:
        if r["of"].get("oficial") == "não":
            r["obs"].insert(0, "edição não oficial: " + NAO_OFICIAL[r["tp"]])
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        tp, e = r["tp"], r["e"]
        ini, fim = anos(tp)
        fontes_txt = "lista de campeões (RSSSF)" + f"; jogos: {r['fonte_jogos']}" + ("; tabela: RSSSF" if r["pub"] else "")
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, e),
                     "num_clubes": r["n"] or "", "pontos_vitoria": PV, "formato": r["formato"],
                     "campeao": r["of"]["campeao"], "vice": r["vice"] or "", "co_campeao": "", "fontes": fontes_txt,
                     "observacao": "; ".join(r["obs"]), "oficial": r["of"].get("oficial") or ""})
        for o, (fn, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": fn, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, prorrogação e pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        n1, _ = grafias(r["jogos"])
        for j in r["jogos"]:   # RC5-670: as grafias a uma letra do mesmo jogador (explicacoes.GRAFIA_UMA_LETRA)
            for g in j.get("gols") or []:
                g["jogador"] = GRAFIA_UMA_LETRA.get((tp, g["clube"], g.get("jogador")), g.get("jogador"))
        n_d1 = sum(1 for (t, _, _) in GRAFIA_UMA_LETRA if t == tp)
        if n1 or n_d1:
            r["obs"].append("autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): " + "; ".join(
                t for t in (f"{n1} que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)" if n1
                            else "", f"{n_d1} a uma letra, a letra trocada (fica a mais usada)" if n_d1 else "") if t))
            ed_l[-1]["observacao"] = "; ".join(r["obs"])
        jogos = sorted(r["jogos"], key=lambda j: (r["ordem_fase"][j["fase"]], j["grupo"],
                                                  (j["data_ordem"] if "data_ordem" in j else j["data"]) or "9999",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '').replace(' ', '-')}-{k:04d}"
            obs = list(j["obs"])
            if j.get("nota") and not j.get("awd") and not re.fullmatch(
                    r"(?i)[a-z]{3}\w* \d{1,2}|aet|aet, \d+-\d+ pen|\d+-\d+ pen", j["nota"].strip()):
                obs.append(f"RSSSF: \"{j['nota'].strip()}\"")
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            if j.get("anulado"):
                obs.append(j["anulado"])
            esp = ""
            if j.get("awd"):
                esp = "awd"
                if not j.get("derrota_dupla"):
                    obs.append("decidido fora de campo: placar dado" +
                               (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "") +
                               (f" (RSSSF: \"{j['nota']}\")" if j.get("nota") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j["data"], "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"],
                         "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": j["pm"],
                         "penaltis_visitante": j["pv"], "resultado_especial": esp, "estadio": None,
                         "cidade": j.get("cidade") or "", "publico": j.get("publico"), "fonte": j["fonte"],
                         "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""), "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            nomes_fonte[j["mandante"]][j["fonte"].lower()].add((j["nome_m"], ini))
            nomes_fonte[j["visitante"]][j["fonte"].lower()].add((j["nome_v"], ini))
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], ini))
        # só com a 2ª fonte que confere (D-75: explicacoes.ARTILHEIRO_CONFERE)
        if tp in ARTILHEIRO_RSSSF and tp in ARTILHEIRO_CONFERE:   # o artilheiro que a RSSSF publica, no lugar da soma
            rot_a, linhas_a = ARTILHEIRO_RSSSF[tp]
            for jogador, clube_a, n_a in linhas_a:
                ar_l.append({"temporada": tp, "jogador": jogador, "clube": clube_a, "gols": n_a,
                             "fonte": (f"RSSSF ({rot_a})" if rot_a.startswith("lista") else
                                       f"RSSSF ({e['arq'][:-5]}: {rot_a})") + "; " + ARTILHEIRO_CONFERE[tp]})
        elif gols_ed and autores_ed >= 0.95 * gols_ed and tp in ARTILHEIRO_CONFERE:
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) == topo:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}); "
                                              + ARTILHEIRO_CONFERE[tp]})
        n_jogos = len(jogos)
        co_l.append({"temporada": tp, "jogos": n_jogos, "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": r["tab_conf"][0] + r["tab_conf"][1],
                     "tabelas_divergentes": r["tab_conf"][1], "gols": gols_ed, "gols_com_autor": autores_ed,
                     "observacao": "; ".join(r["difs"][:3])})
    cl_l = []
    for c in sorted(usados):
        cidade, estado, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": estado, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "ind-1", "nome": "Campeonato Indiano", "nome_curto": "Indiano", "tipo": "liga", "nivel": 1,
        "pais": "IND", "pais_nome": "Índia", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Indiano",
        "menu_painel": "Índia · 1ª divisão", "do_painel": "do Campeonato Indiano", "o_painel": "o Campeonato Indiano",
        "observacao": "a liga nacional desde 1996/97: a National Football League (1996/97 a 2006/07), a I-League (2007/08 "
                      "a 2021/22) e a Indian Super League (desde 2014; não oficial de 2014 a 2016); de 2017/18 a 2021/22 "
                      "as duas ligas dividiram o 1º nível e cada uma é uma edição da temporada (\"2017/18 I-League\" e "
                      "\"2017/18 ISL\"); desde 2022/23 a ISL é a única 1ª divisão"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "IND", "nome": "Índia", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante",
                          "gols_mandante", "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial",
                          "estadio", "cidade", "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    rebaixamento(cf_l)
    notas_linha(cf_l)
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| tab", r["tab_conf"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
