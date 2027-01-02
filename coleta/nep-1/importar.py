"""Monta o pacote do Campeonato Nepalês (nep-1) em data/coleta/nep-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 45 edições): a Martyr's Memorial A-Division League,
  a liga de Kathmandu (a 1ª divisão de fato, como em Bangladesh e no Butão), de 1954/55 a 2023, as 45 edições da lista
  de campeões da RSSSF (campeoes.py). Os anos "not held" não têm edição. Fora: a National League (2011/12, 2015 e 2026),
  a Nepal Super League (franquias), as copas, a B e a C Division e a 2026/27 (em andamento).
  - só o campeão (29): de 1954/55 a 1980, 1982 a 1984, 1986 a 1995 e 1998 (a RSSSF não tem a tabela; a página de 1984
    e a de 1998 só dão o campeão);
  - só o campeão e o vice, com os pontos: 1981/82; só a ordem dos 4 primeiros: 1985;
  - só a tabela: 1997 (12 clubes) e 2011 (18 clubes);
  - tabela e todos os jogos: 2000, 2003, 2005/06, 2006/07, 2010, 2018/19, 2019/20, 2021/22 e 2023;
  - em fases (parte2.py): 2004, 2012/13 e 2013/14 (a primeira fase e a Super League com os pontos levados).
- Jogos: da RSSSF (com a data; em 2000 só o intervalo de cada rodada); o ogol confere de 2018/19 em diante (antes não
  tem jogos); a tabela da Wikipédia confere a da RSSSF (2005/06, 2010 a 2013/14 e de 2018/19 em diante).
- Classificação: a tabela final da RSSSF, com o campeão em cima. Em 2023 a tabela do campo (11/06/2023), decisão do
  Guilherme (explicacoes.CAMPO).

- Regras comuns (30/12/2026): D-228 (2000: a nota padrão "data entre 3 e 5/05 (a página dá só o intervalo)", fontes.entre);
  D-259 (o jogo completado depois do minuto em que parou fica com a data do início e "suspenso em ... e completado em
  ..."; 2010 por explicacoes.JOGO_CORRIGE, 2023 por fontes.suspensos; a ordem dos ids não muda; nos 2 de 2023 a hora
  do ogol, que é a do complemento, sai, com nota, como mas-1 e qat-1). A ordem da
  classificação das edições em fases (parte2.py: a Super League e depois os outros pela tabela da primeira fase, de
  grupo único) já é a da D-263. Sem caso de D-246 e D-258 no trecho da liga.
- 30/12/2026 (pendências de fonte, antes da 1ª revisão): a hora do ogol (de Brasília) vai no fuso do Nepal
  (fontes.FUSO, conferida com o comunicado da ANFA de 30/04/2023); artilheiros só com duas fontes (D-75:
  explicacoes.ARTILHEIRO e SEM_ARTILHEIRO); rebaixados conferidos com a página e a temporada seguinte (nenhum muda).
- Recado da revisão de 02/01/2027: a nota da saída sem marca do Bansbari em 2000 (explicacoes.NOTA_LINHA, NEP1-001); os
  dois artilheiros empatados de 2021/22 (NEP1-002); as grafias do mesmo autor no mesmo clube e temporada juntas
  (explicacoes.NOME_JOGADOR, código comum (d)).

Uso: python coleta/nep-1/importar.py [temporada ...]   (ex.: 2000 2023)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402
import parte2  # noqa: E402
from campeoes import lista, wiki_lista  # noqa: E402
from clubes_nep import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, CONSERTA_TEXTO, JOGO_CORRIGE, JOGO_FORA, NOME_JOGADOR, NOTA_LINHA,  # noqa: E402
                         SEM_ARTILHEIRO, TABELA_RSSSF)
from ler_rsssf import ARQUIVO, anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "nep-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
PARTE_2 = set(parte2.PRIMEIRA)
# as temporadas com página da RSSSF que só dá o campeão (1984: "Winners: Rani Pokhari Corner Team"; 1998: "winners:
# Three Star Club")
SO_CAMPEAO_PAGINA = {"1984", "1998"}
# a tabela só com a ordem (1985: "Final Top Placings", os 4 primeiros, sem números)
SO_ORDEM = {"1985"}
# o título da tabela final que vale, quando não é "Final Table"
TITULO_TABELA = {"2023": "Final Table (Jun 11, 2023)"}
TEXTO_TEMPORADA = {
    "1954/55": "a primeira edição (2011 BS), continuação do Ram Janaki Football Tournament, cujo troféu a Nepal Police "
               "Force entregou à ANFA (RSSSF)",
    "1955/56": "o campeão é a \"Police Force\" da lista da RSSSF, o time da polícia (hoje Nepal Police Club; a RSSSF conta "
               "os títulos à parte, a Wikipédia junta; clubes_nep.py)",
    "1956/57": "o campeão é a \"Police Force\" da lista da RSSSF, o time da polícia (hoje Nepal Police Club; clubes_nep.py)",
    "1957/58": "o campeão é o \"Army XI\" da lista da RSSSF, o time do exército (hoje Tribhuvan Army Club, \"founded as Army "
               "XI Club\" na lista de fundação da RSSSF; clubes_nep.py)",
    "1974": "o campeão é o New Road Team, como a lista da RSSSF (2031 BS), decisão do Guilherme de 23/12/2026; a Wikipédia "
            "não tem 1974 e dá o título de \"1973–74\" (2030 BS) ao Ranipokhari Corner Team, sem fonte (por isso conta 6 "
            "títulos ao Ranipokhari e 4 ao New Road Team; a RSSSF, 5 e 5)",
    "1981/82": "a RSSSF (página \"Nepal 1982\", \"Martyr's Memorial Cup 1981/82\") só dá o campeão e o vice da \"Division "
               "A\", com os pontos: Rani Pokhari Corner 19 e New Road Team 16",
    "1982": "a edição de 2039 BS, a seguinte à 1981/82 (2038 BS), as duas na lista da RSSSF e na da Wikipédia",
    "1984": "só o campeão (RSSSF, página \"Nepal 1984\": \"Kathmandu Martyr's Memorial League 1984. Winners: Rani Pokhari "
            "Corner Team\")",
    "1985": "a RSSSF (página \"Nepal 1985\") só dá os 4 primeiros (\"Final Top Placings\": SBSC Sankata, New Road Team, "
            "Annapurna, Boys Sports Club), que foram à National League Cup",
    "1986": "a edição de 2042/43 BS; o Manang Marshyangdi, fundado em 1982, ganhou a 3ª, a 2ª e a 1ª divisão em anos "
            "seguidos (RSSSF, página de 2023)",
    "1995": "a edição de 2052 BS; a página da RSSSF de 1996/97 diz \"1996 winners: New Road Team\" (o ano de 2052 BS vai de "
            "abril de 1995 a abril de 1996); a lista dá 1996 como não disputado",
    "1997": "só a tabela final (RSSSF, página \"Nepal 1996/97\", \"Kathmandu Martyr's Memorial League\", 2054 BS); Three "
            "Star e New Road Team empatados em 24 pontos, o Three Star campeão (sem derrota)",
    "1998": "só o campeão (RSSSF, página \"Nepal 1997/98\": \"Martyr's Memorial League (the Kathmandu league championship) "
            "1998: winners: Three Star Club. Qualified for 1998/99 Asian Champions' Cup\")",
    "2000": "a RSSSF dá a data de cada rodada só como intervalo (\"Round 1 [May 3-5]\"): os jogos ficam sem a data",
    "2003": "a página da RSSSF se chama \"Nepal 2003/04\" e a Wikipédia diz \"2003–04\", mas a liga (\"Martyr's Memorial San "
            "Miguel League 2003\", 2060 BS) foi de 3 de junho a 12 de agosto de 2003; a lista de campeões dá \"2003\"",
    "2005/06": "15 clubes em turno e returno; o jogo Ranipokhari 8-9 Machhindra (13/02/2006) ficou \"under investigation\" "
               "(RSSSF \"[sic!]\"; o Rishi Rai fez os 8 do Ranipokhari, e a ANFA tirou o prêmio de artilheiro); o placar "
               "fica, como a tabela da RSSSF",
    "2006/07": "14 clubes de Kathmandu em turno e returno, todos os jogos no Dasharath; depois a liga parou até 2010 (o "
               "conflito entre a ANFA e os clubes; 2007/08 e 2008/09 não disputados)",
    "2010": "12 clubes em turno e returno (2066/67 BS), a primeira liga desde 2006/07; a liga parou por muito tempo depois "
            "da rodada 18 (greve, a AFC President's Cup do Nepal Police e \"technical reasons\")",
    "2011": "só a tabela final (RSSSF e Wikipédia, 18 clubes em turno único); Nepal Police e Manang Marshyangdi empataram "
            "em 44 pontos, e o título foi pelo saldo (47 x 35); os 8 primeiros foram à National League 2011/12",
    "2018/19": "anunciada com 16 clubes em turno e returno, foi jogada em turno único com os 14 de Kathmandu: os 4 dos "
               "distritos (Jhapa XI, Far Western FC, Jagadamba Lumbini FC e Morang FC) foram excluídos sem jogar; ninguém "
               "caiu (o último e o 13º perderam 2 e 1 pontos na temporada seguinte)",
    "2019/20": "14 clubes em turno único; o Machhindra perdeu 1 ponto e o New Road Team 2 (13º e 14º de 2018/19); os 6 "
               "primeiros foram à National League",
    "2021/22": "14 clubes em turno único, todos no Dasharath; o Nepal Army Club voltou ao nome Tribhuvan Army Club",
    "2023": "14 clubes em turno e returno (2079/80 BS), de 3 de março a 10 de junho de 2023; a tabela é a do campo (11/06/2023), "
            "decisão do Guilherme de 23/12/2026: a RSSSF dá também a tabela de 18/06/2025, com o 3-0 dado ao Jawalakhel "
            "(o Jawalakhel 40 pontos, o Three Star rebaixado no lugar do APF), que a Wikipédia segue; a decisão foi revogada "
            "pelo Tribunal Superior de Patan em 25/02/2026, que mandou julgar de novo; o campeão (Church Boys United) não "
            "muda",
}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga" or j["gm"] is None:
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
    """Placar e data RSSSF x ogol; o jogo que o ogol dá com o mando trocado conta à parte. O ogol dá a hora."""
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
            j["hora"] = j.get("hora") or x.get("hora")
            continue
        if x is None or j["awd"]:
            continue
        if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']}")
        if j.get("suspenso_de"):
            # D-259: o ogol dá o dia e a hora do complemento (a data do fim, data_ordem): o jogo fica sem a hora
            if x["data"] != j["data_ordem"]:
                datas += 1
                j["obs"].append(f"o ogol dá a data {x['data']}")
            if x.get("hora"):
                j["obs"].append(f"sem hora: a do ogol ({x['hora']}, {x['data'][8:]}/{x['data'][5:7]}) é a do complemento "
                               "(comunicado da ANFA no Kathmandu Post de 30/04/2023)")
            continue
        if x["data"] != j["data"]:
            datas += 1
            if j["data"]:
                j["obs"].append(f"o ogol dá a data {x['data']}")
        j["hora"] = j.get("hora") or x.get("hora")
    r["conf"]["ogol"] = {"iguais": ok, "diferentes": dif, "mando_trocado": trocado, "datas_diferentes": datas,
                         "sem_par": len(liga) - len(idx) - len(vir), "jogos_ogol": len(og)}


def conferir_matriz(r: dict, liga: list[dict]) -> None:
    """Placares x a matriz de resultados da Wikipédia (2021/22 e 2023), pelo par de clubes: a matriz não diz o mando
    (todos os jogos no Dasharath; em 2023 uma matriz por turno). Cada jogo da matriz casa com um jogo do par com o mesmo
    placar do ponto de vista do mesmo clube."""
    wr = F.wiki.resultados(r["tp"])
    if not wr:
        return
    livres = defaultdict(list)
    for j in liga:
        livres[frozenset((j["mandante"], j["visitante"]))].append(j)
    ok = dif = 0
    for a, b, x, y in wr:
        js = livres.get(frozenset((a, b)), [])
        par = next((j for j in js if (j["gm"], j["gv"]) == ((x, y) if j["mandante"] == a else (y, x))), None)
        if par is not None:
            ok += 1
            js.remove(par)
        else:
            dif += 1
            r["difs"].append(f"matriz da Wikipédia {a} {x}-{y} {b}, sem jogo do par com esse placar na RSSSF (jogos: "
                             + ", ".join(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}" for j in js) + ")")
    r["conf"]["matriz da Wikipédia"] = {"iguais": ok, "diferentes": dif,
                                        "casas que não batem": len(F.wiki.CONFLITOS.get(r["tp"], []))}
    for c in F.wiki.CONFLITOS.get(r["tp"], []):
        r["difs"].append(f"matriz da Wikipédia com as duas casas diferentes: {c}")


def notas(r: dict) -> None:
    tp = r["tp"]
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    for x in F.rsssf_sem_placar(tp) if tp in ARQUIVO and tp not in SO_CAMPEAO_PAGINA else []:
        r["obs"].append(f"jogo sem placar na RSSSF, fora dos jogos: {x['mandante']} \"{x['tipo']}\" {x['visitante']}"
                        + (f" ({x['data']})" if x["data"] else "") + (f" [{x['obs'].strip('[] ')}]" if x["obs"] else "")
                        + (" (abandonado e jogado de novo)" if x["tipo"] == "abd" else ""))
    for (t, d, m, v), motivo in JOGO_FORA.items():
        if t == tp:
            r["obs"].append(f"{m} x {v} ({d}): {motivo}")


def corrigir(r: dict, liga: list[dict]) -> None:
    """As correções com prova (explicacoes.JOGO_CORRIGE)."""
    for j in liga:
        c = JOGO_CORRIGE.get((r["tp"], j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("gm", "gv", "data", "mandante", "visitante")}
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "") + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']}: " + ("corrigido: " if muda else "") + c["motivo"])


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "formato": "", "n": 0, "art": []}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp not in ARQUIVO or tp in SO_CAMPEAO_PAGINA:
        r["obs"].append(f"só o campeão (lista de campeões da RSSSF, {of['bs']} BS" +
                        (", e a da Wikipédia" if tp in WIKI and clube(WIKI[tp], tp) == of["campeao"] else "") + ")")
        r["formato"] = "pontos corridos (sem a tabela: só o campeão)"
        r["fonte_tabela"] = ""
        return r
    if tp == "1981/82":
        r["clf"] = [{"posicao": 1, "clube": of["campeao"], "pontos": 19, "situacao": "campeao",
                     "fonte": "RSSSF (nepal82: \"Division A winners Rani Pokhari Corner 19 points\")", "observacao": ""},
                    {"posicao": 2, "clube": of["vice"], "pontos": 16, "situacao": "",
                     "fonte": "RSSSF (nepal82: \"runners-up New Road Team 16 points\")", "observacao": ""}]
        r["pub"] = [{"fase": "Liga", "grupo": "", "posicao": 1, "nome_fonte": "Rani Pokhari Corner", "clube": of["campeao"],
                     "pontos": 19, "fonte": "RSSSF (nepal82: Division A)"},
                    {"fase": "Liga", "grupo": "", "posicao": 2, "nome_fonte": "New Road Team", "clube": of["vice"],
                     "pontos": 16, "fonte": "RSSSF (nepal82: Division A)"}]
        r["pv"] = None
        r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
        r["formato"] = "pontos corridos (só o campeão e o vice, com os pontos)"
        return r
    notas(r)
    tab = F.rsssf_tabela(tp, TITULO_TABELA.get(tp, "Final Table"))
    r["n"] = len(tab) if tp not in SO_ORDEM else 0
    liga = F.rsssf_jogos(tp)
    corrigir(r, liga)
    if liga:
        r["fonte_jogos"] = "RSSSF"
    completa = bool(tab) and all(x["jogos"] is not None and x["v"] is not None for x in tab)
    if completa:
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
        if liga and len(liga) != r["esperados"]:
            r["difs"].append(f"{len(liga)} jogos para {r['esperados']} esperados")
    # ogol
    datas = sorted(j["data"] for j in liga if j["data"])
    og = F.ogol(tp, {j["mandante"] for j in liga} | {j["visitante"] for j in liga}, (datas[0], datas[-1]) if datas else None)
    if og and liga:
        conferir_ogol(r, liga, og)
    # tabela calculada x RSSSF
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None}
    if completa and liga:
        calc = tabela(liga, r["pv"])
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c, {})
            if any(cc.get(k) != v for k, v in pub.items() if v is not None):
                r["difs"].append(f"tabela, {c}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
    # RSSSF x Wikipédia
    wt = {x["clube"]: x for x in F.wiki_tabela(tp, {x["clube"] for x in tab})} if tab else {}
    if wt:
        ok = 0
        for c, x in tab0.items():
            w = wt.get(c)
            if not w or w["v"] is None:
                continue
            a = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
            b = (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"])
            if a != b:
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {a} x {b}")
            else:
                ok += 1
        r["conf"]["Wikipédia"] = ok
    conferir_matriz(r, liga)
    # o mando: todos os jogos no Dasharath, em Kathmandu (RSSSF 2004, 2006/07, 2021/22); a lista da RSSSF às vezes põe o
    # mesmo clube na frente nos dois jogos do par (é só a designação)
    vezes = defaultdict(int)
    for j in liga:
        vezes[(j["mandante"], j["visitante"])] += 1
    repetidos = sum(1 for n in vezes.values() if n > 1)
    if repetidos:
        r["obs"].append(f"a lista da RSSSF põe o mesmo clube na frente nos dois jogos de {repetidos} pares: o mandante é só "
                        "a designação da RSSSF (a liga é jogada no Dasharath, em Kathmandu: \"all matches at Dasrath "
                        "stadium\", RSSSF 2004 e 2006/07)")
    for j in liga:
        if j["autores"]:
            j["gols"], j["gols_texto"] = autores(j)
    r["jogos"] = liga
    r["clf"], r["pub"] = classificacao(tp, of, tab, r)
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
    r["formato"] = formato(tp, r)
    return r


def autores(j: dict) -> tuple[list[dict], str]:
    """Os autores da linha de baixo do jogo; sem fechar com o placar (ou com autor desconhecido), ficam em gols_texto."""
    a = ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], re.sub(r"\s+", " ", j["autores"].strip("[] "))
    lados = (j["mandante"], j["visitante"])
    return [{"clube": lados[i], "jogador": nome, "minuto": mi, "acrescimo": None, "tipo": tipo, "fonte": "RSSSF"}
            for i, lado in enumerate(a) for nome, mi, tipo in lado], ""


def classificacao(tp: str, of: dict, tab: list, r: dict) -> tuple[list, list]:
    camp = of["campeao"]
    fid = ARQUIVO[tp][:-5]
    titulo = TITULO_TABELA.get(tp, "Final Table")
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: {x['titulo'] or 'tabela'})"}
           for x in tab if tp not in SO_ORDEM]
    ordem = sorted(tab, key=lambda x: (x["pos"] is None, x["clube"] != camp))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if x.get("v") is not None and x["pontos"] is not None and x["pontos"] != r["pv"] * x["v"] + x["e"]:
            ajuste = x["pontos"] - (r["pv"] * x["v"] + x["e"])
            if tp != "1997":   # 1997: explicado em explicacoes.TABELA_RSSSF
                r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF")
        caiu = re.search(r"(?i)relegat", x.get("obs") or "")
        sit = "campeao" if x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": sit,
                    "fonte": "RSSSF" + (" (só a ordem dos 4 primeiros)" if tp in SO_ORDEM else
                                        f" ({titulo})" if tp in TITULO_TABELA else ""),
                    "observacao": NOTA_LINHA.get((tp, x["clube"]), "")})
    assert clf[0]["clube"] == camp, (tp, clf[0]["clube"], camp)
    return clf, pub


def formato(tp: str, r: dict) -> str:
    if tp in SO_ORDEM:
        return "pontos corridos (só a ordem dos 4 primeiros)"
    jg = r["clf"][0]["jogos"] if r["clf"] else None
    turnos = "turno único" if jg == r["n"] - 1 else "turno e returno" if jg == 2 * (r["n"] - 1) else ""
    s = f"pontos corridos, {r['n']} clubes" + (f", {turnos}" if turnos else "")
    if not r["jogos"]:
        return s + " (só a tabela)"
    if r["esperados"] and len(r["jogos"]) < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # o nome da RSSSF e da Wikipédia ("Martyr's Memorial A-Division League"; antes de 2000, "Martyr's Memorial League")
    return f"Martyr's Memorial A-Division League {tp}" if tp >= "2000" else f"Martyr's Memorial League {tp}"


WIKI = {("2003" if k == "2003/04" else k): v for k, v in wiki_lista().items()}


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
        if r["tp"] in SEM_ARTILHEIRO:   # D-75: sem duas fontes que se conferem
            r["obs"].append(f"sem artilheiro (não há duas fontes que se conferem, D-75): {SEM_ARTILHEIRO[r['tp']]}")
        w = WIKI.get(r["tp"])
        if w and clube(w, r["tp"]) != r["of"]["campeao"]:
            r["difs"].append(f"campeão RSSSF x Wikipédia: {r['of']['campeao']} x {w}")
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados = set()
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados.add(of["campeao"])
        vice = r["clf"][1]["clube"] if len(r["clf"]) >= 2 else ""
        fontes_ed = "lista de campeões (RSSSF)"
        if r["pub"]:
            fontes_ed += "; tabela: RSSSF"
        if r["jogos"]:
            fontes_ed += f"; jogos: {r['fonte_jogos']}"
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] if (r["jogos"] or r["n"]) else "",
                     "formato": r["formato"], "campeao": of["campeao"], "vice": vice, "co_campeao": "",
                     "fontes": fontes_ed, "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró"})
        gols_ed = autores_ed = 0
        juntados: set = set()
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # a ordem dos ids pela data lida da página (D-259: o dia em que o jogo suspenso foi completado fica só por dentro)
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j.get("data_ordem") or j["data"] or "9999",
                                                  j.get("rodada") or 0))
        if tp == "2000":   # sem as datas: pela rodada
            jogos = sorted(r["jogos"], key=lambda j: j.get("rodada") or 0)
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            esp = ""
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
                nome = NOME_JOGADOR.get((tp, g["clube"], g["jogador"]))   # código comum (d): a grafia única
                if nome:
                    juntados.add(f"{g['jogador']} = {nome} ({g['clube']})")
                go_l.append(dict(g, partida_id=pid, jogador=nome or g["jogador"]))
                autores_ed += 1
        if juntados:
            ed_l[-1]["observacao"] += ("; " if ed_l[-1]["observacao"] else "") + \
                "grafias do mesmo autor juntadas (mesmo clube e temporada): " + "; ".join(sorted(juntados))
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
    # os nomes de cada fonte (RSSSF: os das tabelas e dos jogos e o da lista de campeões; ogol e Wikipédia)
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    for o in oficiais:
        nomes_fonte[o["campeao"]]["rsssf"].add((o["nome_lista"], anos(o["temporada"])[0]))
    for r in res:
        tp = r["tp"]
        if tp not in ARQUIVO or tp in SO_CAMPEAO_PAGINA or tp == "1981/82":
            continue
        ini = anos(tp)[0]
        p = ler_rsssf.pagina(tp)
        for x in [y for t in p["tabelas"] for y in t] + p["jogos"]:
            for nm in ([x["nome"]] if "nome" in x else [x["mandante"], x["visitante"]]):
                c = clube(nm, tp)
                if c in usados:
                    nomes_fonte[c]["rsssf"].add((nm, ini))
        ed = F.OGOL_EDICAO.get(tp)
        if ed and (DADOS / "ogol" / f"{ed}.json").exists():
            for o in json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")):
                for nm, cod in ((o["mandante"], o.get("mandante_id")), (o["visitante"], o.get("visitante_id"))):
                    c = F.OGOL_CODIGO.get((tp, cod)) or clube(nm, tp)
                    if c in usados:
                        nomes_fonte[c]["ogol"].add((nm, ini))
        for t in F.wiki.tabelas(tp):
            for x in t:
                if x["clube"] in usados:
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
        "slug": "nep-1", "nome": "Campeonato Nepalês", "nome_curto": "Nepalês", "tipo": "liga", "nivel": 1,
        "pais": "NEP", "pais_nome": "Nepal", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Nepalês",
        "menu_painel": "Nepal · 1ª divisão", "do_painel": "do Campeonato Nepalês", "o_painel": "o Campeonato Nepalês",
        "observacao": "a Martyr's Memorial A-Division League, a liga de Kathmandu (a 1ª divisão de fato), de 1954/55 a "
                      "2023: as 45 edições da lista de campeões da RSSSF; de 1954/55 a 1998 quase só o campeão; a "
                      "National League e a Nepal Super League ficam fora"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "NEP", "nome": "Nepal", "confederacao": "AFC"}])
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
        if r["jogos"] or r["difs"] or r["pub"]:
            print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
                  "| difs", len(r["difs"]), r["difs"][:4])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
