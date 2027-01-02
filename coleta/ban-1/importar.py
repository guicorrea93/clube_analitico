"""Monta o pacote do Campeonato Bangladês (ban-1) em data/coleta/ban-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1948 a 2025/26, as 71 edições da contagem oficial
  de 69 títulos da RSSSF e da Wikipédia): a liga de Dhaka de 1948 a 2005 (53 edições, contada como a 1ª divisão do
  país, com os anos do Paquistão Oriental, 1948 a 1970) e a liga nacional de 2007 a 2025/26 (18 edições). 1972 e 2020
  (abandonadas) entram sem campeão; o Campeonato Nacional (2000 a 2005/06, uma copa), a 2026/27 e as divisões de baixo
  ficam de fora. Campeão e vice: a lista da RSSSF (campeoes.py). A temporada é a da lista (campeoes.py explica os
  rótulos de um ano e de dois).
  - só o campeão: 1949 a 1961, 1967, 1968, 1970, 1973 a 1983 (sem tabela em fonte nenhuma); 1948 com os participantes
    (PARTICIPANTES);
  - só a tabela: 1984 a 1986 e 1988/89 (a tabela final em blocos: a primeira fase e os grupos do título e do
    rebaixamento com os pontos acumulados), 1987 (com o jogo extra do título), 1989/90, 1991/92 (com um resultado
    solto) e 1993 a 1996;
  - com todos os jogos: 1962 a 1966 e 1969 (as fichas da Wikipédia, com os autores, tiradas do Pakistan Observer), a
    liga de Dhaka de 1997/98 a 2005 em fases (parte2.py; 2001 pela página "Bangladesh 2001/02" da RSSSF) e a liga
    nacional de 2007 a 2025/26 (2012 pelo calendário do transfermarkt; 2010/11 com o 2º turno do ogol conferido com o
    transfermarkt; 2020 até o abandono).
- Jogos: da RSSSF (as rodadas, com a data); o ogol confere (de 2008/09 em diante) e completa onde a RSSSF não tem; as
  fichas da Wikipédia em 1962 a 1966 e 1969.
- Classificação: a tabela final da RSSSF (ou a da Wikipédia, onde a RSSSF não tem), com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF (ou a da Wikipédia); a tabela da RSSSF contra a da
  Wikipédia; RSSSF x ogol nos placares; os placares que ficam contra a matriz de resultados da Wikipédia.

Copiado do coleta/bhr-1/ (que veio do vie-1, do jor-1 e do irq-1): os exemplos dos comentários das regras genéricas
("Minaa", "Quan khu 3", "Da Nang"...) são das ligas de onde o código veio e ficam como documentação do formato.

Uso: python coleta/ban-1/importar.py [temporada ...]   (ex.: 2008/09 1962)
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
import parte2  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_ban import CLUBES, clube  # noqa: E402
from explicacoes import (ANULADOS_RSSSF, AWD, AWD_SEM_GOLS, CONSERTA_TEXTO, GRAFIA_AUTOR, JOGO_CORRIGE,  # noqa: E402
                         TABELA_RSSSF, VICE, ARTILHEIRO, ARTILHEIRO_CONFERE, GRAFIA_AUTOR_ED, rebaixamento)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "ban-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {"1964": 2, "1965": 2, "1966": 2}
# as temporadas em fases pela RSSSF (parte2.py): a liga de Dhaka de 1997/98 a 2005
PARTE_2 = set(parte2.FASES)
# as que ainda faltam (nenhuma)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos (nenhuma em Bangladesh)
SO_PONTOS: dict = {}
# só a tabela do meio do turno (nenhuma)
MEIO_TURNO: set = set()
# os participantes sem números (1948: "Participants (9)" da RSSSF, com o campeão marcado)
PARTICIPANTES: dict = {"1948": ["Victoria FC", "Dhaka Wanderers Club", "Wari Club", "Mohammedan SC", "Mahuttuli Club",
                                "East Bengal Railway", "New East Bengal", "Tikatuli SC", "Dhaka Electric Supply"]}
# a tabela final pela Wikipédia (a RSSSF não tem a página: 1962 a 1966 e 1969)
TABELA_WIKI: set = {"1962", "1963", "1964", "1965", "1966", "1969"}
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = set()
# a liga de Dhaka em fases só com a tabela final, que soma a primeira fase e os grupos (formato)
FASES_SO_TABELA = {"1984", "1985", "1986", "1988/89"}
TEXTO_TEMPORADA = {
    "1948": "a RSSSF só tem a lista dos 9 participantes; o campeão (Victoria) e o vice (Wari Club) pela lista de campeões",
    "1962": "jogos de 60 minutos (Wikipédia); o East Pakistan Rifles desistiu depois de 8 jogos",
    "1973": "a lista da RSSSF dá três vices empatados (Abahani, Mohammedan e Dhaka Wanderers): o vice fica vazio",
    "1981": "a lista da RSSSF não tem o vice (\"not decided\")",
    "1984": "a 1ª fase em turno único (16 rodadas, 17 clubes) e depois os 8 primeiros num turno único pelo título (\"Super "
            "Eight\") e os 4 últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final, "
            "com as três partes",
    "1985": "a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros num turno único pelo título e os 4 "
            "últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final",
    "1986": "a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros num turno único pelo título e os 4 "
            "últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final",
    "1987": "turno único (15 rodadas, 16 clubes, de 13/05 a 10/09/1987); Abahani e Mohammedan empataram em 27 pontos e "
            "jogaram o desempate do título: " + next(v for k, v in ANULADOS_RSSSF.items() if k[0] == "1987"),
    "1988/89": "a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros no grupo do título, com os pontos "
               "acumulados; os 8 últimos pararam (RSSSF: \"the bottom-8 were finished after the regular season\"; ninguém "
               "caiu); a RSSSF só tem a tabela final",
    "1989/90": "turno único (17 rodadas, 18 clubes), jogado de 26/01 a 19/04/1990 (Wikipédia)",
    "1991/92": "turno único (19 rodadas, 20 clubes); a RSSSF tem a tabela final e só um resultado solto (Abahani 1-1 "
               "Mohammedan, da 18ª rodada)",
    "2001": "a liga de Dhaka de 2001 está no fim da página \"Bangladesh 2001/02\" da RSSSF (bang01), depois do "
            "Campeonato Nacional de 2001/02: os jogos e as tabelas são os dela (as tabelas são as mesmas do artigo da "
            "Wikipédia, que era a fonte até a pendência de 30/12/2026)",
    "2010/11": "a RSSSF só tem os jogos do 1º turno (11 rodadas, 66 dos 132 jogos); o 2º turno vem do ogol, conferido "
               "com o calendário do transfermarkt (os 132 jogos com o mesmo placar e a mesma data)",
    "2012": "a RSSSF e a Wikipédia só têm a tabela final; os jogos são os do transfermarkt",
    "2020": "a temporada parou em 15/03/2020 pela covid-19 e foi anulada em 17/05/2020 (\"null and void\"); a tabela e os "
            "36 jogos são os do momento da parada",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("vencedor"):   # derrota dada sem gols: só o resultado
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                x["vitorias" if c == j["vencedor"] else "derrotas"] += 1
                x["pontos"] += pv if c == j["vencedor"] else 0
            continue
        if j["gm"] is None:
            continue
        zera = sem_gols_awd and j.get("awd")
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += 0 if zera else gp
            x["gols_contra"] += 0 if zera else gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def vencedor(j: dict) -> str | None:
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
    return None


def casar(a: list[dict], b: list[dict]) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes com a data mais perto; cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def tabela_da_wiki(tp: str) -> list[dict]:
    """A tabela da Wikipédia no formato das linhas da RSSSF (1962, 1963 e 1969: TABELA_WIKI)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": x["pontos"],
             "obs": "Relegated" if x.get("rebaixado") else "",
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    r["obs"] += [v for k, v in TABELA_RSSSF.items() if k == tp or k.startswith(tp + "/")]   # "2013/14/ogol"
    tabs = F.rsssf_tabelas(tp) if tp not in TABELA_WIKI else []
    tab = tabs[0] if tabs else []
    if tp in TABELA_WIKI:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": pt, "obs": ob, "secao": "Final Table"}
               for k, (n, jg, pt, ob) in enumerate(SO_PONTOS[tp], 1)]
    if tp in PARTICIPANTES:
        tab = [{"pos": None, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Participants"} for n in PARTICIPANTES[tp]]
    if (not tab or all(x.get("v") is None for x in tab)) and tp not in SEM_WIKI and tp not in SO_PONTOS and tp not in PARTICIPANTES:
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    if not tab and tp in TABELA_WIKI and F.wiki_jogos(tp):   # 1964 a 1966: a tabela calculada dos jogos das fichas
        calc = tabela(_fichas(tp, [], {"obs": []}), PONTOS_VITORIA[tp])
        ordem = sorted(calc.items(), key=lambda kv: (-kv[1]["pontos"], -(kv[1]["gols_pro"] - kv[1]["gols_contra"]),
                                                     -kv[1]["gols_pro"], kv[0]))
        tab = [{"pos": k, "nome": c, "clube": c, "jogos": x["jogos"], "v": x["vitorias"], "e": x["empates"],
                "d": x["derrotas"], "gp": x["gols_pro"], "gc": x["gols_contra"], "pontos": x["pontos"], "obs": "",
                "secao": "tabela calculada"} for k, (c, x) in enumerate(ordem, 1)]
        r["fonte_tabela"] = "jogos"
        r["obs"].append("nem a RSSSF nem a Wikipédia têm a tabela: a classificação é a tabela calculada dos jogos das "
                        "fichas (2 pontos por vitória), com o campeão e o vice da lista em cima")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    if tp in MEIO_TURNO:   # 1988/89: a tabela do meio do turno só em tabelas_publicadas; a classificação, só o campeão
        fid = F.ler_rsssf.ARQUIVO[tp][:-5]
        r["pub"] = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                     "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                     "gols_contra": x["gc"], "pontos": x["pontos"],
                     "fonte": f"RSSSF ({fid}: tabela do meio do turno, {x['jogos']} jogos)"} for x in tab]
        r["clf"] = [{"posicao": 1, "clube": of["campeao"], "jogos": None, "vitorias": None, "empates": None,
                     "derrotas": None, "gols_pro": None, "gols_contra": None, "pontos": None, "ajuste_pontos": "",
                     "situacao": "campeao", "fonte": "RSSSF (lista de campeões; a página só tem a tabela do meio do turno)",
                     "observacao": ""}]
        r["formato"] = formato(tp, r)
        return r
    rj = F.rsssf_jogos(tp) if tp not in SEM_JOGOS_RSSSF else []
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            if "data" in muda and muda["data"] is None:   # sem a data, sem a hora do ogol
                j["hora"] = None
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (a linha com 0 jogos seria a de um clube com os jogos anulados; em Bangladesh, nenhuma)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (ela fecha a tabela final em todas as temporadas completas e o ogol não); o
    # ogol fica para conferir e para 2025/26 (a RSSSF só com a tabela)
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
    if og and not rj and esperados and len(og) < esperados:   # 2025/26: o que falta no ogol, pela matriz da Wikipédia
        tem = {(j["mandante"], j["visitante"]) for j in og}
        faltam = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp,
                          obs=["o ogol não tem o jogo: da matriz de resultados da Wikipédia (sem a data)"])
                  for (m, v), (gm, gv) in F.wiki_resultados(tp).items() if (m, v) not in tem]
        if len(og) + len(faltam) <= esperados:
            og = og + faltam
            if faltam:
                r["obs"].append(f"{len(faltam)} jogo(s) que o ogol não tem, pela matriz da Wikipédia (sem a data)")
    if og:
        liga, r["fonte_jogos"] = og, "ogol"
        if esperados and len(og) < esperados and rj:   # o jogo que falta (ou está sem placar) no ogol vem da RSSSF
            tem = {id(x) for x in casar(og, rj).values()}
            falta = [j for j in rj if id(j) not in tem]
            if len(og) + len(falta) <= esperados:
                liga = og + falta
                for j in falta:
                    j["obs"].append("o ogol não tem o placar deste jogo: entra pela RSSSF")
                if falta:
                    r["obs"].append(f"{len(falta)} jogo(s) sem placar no ogol entraram pela RSSSF")
    elif rj:   # o desempate do título (extra) entra depois, com a liga de qualquer fonte
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
        if any(j.get("cruzada") for j in rj):
            r["obs"].append(f"{sum(1 for j in rj if j.get('cruzada'))} jogo(s) só na tabela de confrontos da RSSSF (sem a data)")
    elif F.wiki_jogos(tp):   # 1962 a 1966 e 1969: as fichas da Wikipédia (do Pakistan Observer), com os autores
        liga = _fichas(tp, tab, r)
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning "
                        "News), com a data e os autores")
    elif F.transfermarkt(tp):   # 2012: nem a RSSSF, nem o ogol, nem a Wikipédia têm os jogos (pendência de 30/12/2026)
        liga = F.transfermarkt(tp)
        for j in liga:
            j["obs"].append("jogo do transfermarkt (a RSSSF, o ogol e a Wikipédia só têm a tabela final)")
        r["fonte_jogos"] = "transfermarkt"
        r["obs"].append("jogos do calendário do transfermarkt (os 110 fecham a tabela final da RSSSF em todas as linhas), "
                        "com a data e a rodada, sem a hora e sem os autores")
    elif F.wiki_resultados(tp):   # nem a RSSSF nem o ogol têm os jogos
        liga = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp, obs=["da matriz de resultados da Wikipédia (sem a data)"])
                for (m, v), (gm, gv) in F.wiki_resultados(tp).items()]
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data")
    else:
        liga = []
    for o in F.ogol_sem_placar(tp):   # "DA" (decisão administrativa) com o placar dado conhecido: entra como awd
        d = AWD.get((tp, o["mandante"], o["visitante"]))
        if d and o["resultado"] == "DA" and not any((j["mandante"], j["visitante"]) == (o["mandante"], o["visitante"])
                                                    and j["fonte"] == "RSSSF" for j in liga):
            liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                rodada=o.get("rodada"), awd=True, campo=d.get("campo"), obs=[d["motivo"]]))
            r["obs"].append(f"{o['mandante']} {d['gm']}-{d['gv']} {o['visitante']} ({o['data']}), decidido fora de campo: "
                            + d["motivo"])
    # jogo do ogol com o placar de campo de um jogo decidido fora de campo (explicacoes.AWD)
    for j in liga:
        if j["fonte"] != "ogol":
            continue
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    for x in (x for x in rj if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])), None)
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2025/26 não tem os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par: a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, ou os dois virados; 2022/23: 9 jogos):
    # se os mandos da lista não batem com a matriz nos dois jogos e outra combinação (um jogo em cada mando) bate, fica ela
    if r["fonte_jogos"] == "RSSSF" and wr:
        por_par = defaultdict(list)
        for j in liga:
            if not j.get("cruzada") and not j.get("awd"):
                por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
        viradas = 0

        def placar(j, a):   # o placar do jogo com o `a` como mandante
            return (j["gm"], j["gv"]) if j["mandante"] == a else (j["gv"], j["gm"])

        for jj in por_par.values():
            if len(jj) != 2:
                continue
            a, b = sorted({jj[0]["mandante"], jj[0]["visitante"]})
            w_ab, w_ba = wr.get((a, b)), wr.get((b, a))
            if w_ab is None or w_ba is None:
                continue
            atual = [(j["mandante"], j["visitante"]) for j in jj]
            if all(wr.get(m_v) == (j["gm"], j["gv"]) for m_v, j in zip(atual, jj)):
                continue
            for casa_a in (jj[0], jj[1]):   # o jogo que fica com o `a` em casa
                fora_a = jj[1] if casa_a is jj[0] else jj[0]
                if placar(casa_a, a) == w_ab and placar(fora_a, b) == w_ba:
                    for jg, mand, vis in ((casa_a, a, b), (fora_a, b, a)):
                        if jg["mandante"] != mand:
                            pm = placar(jg, mand)
                            jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1])
                            jg["obs"].append("mando pela matriz de resultados da Wikipédia (a lista da RSSSF não diz o mando)")
                            viradas += 1
                    break
        if viradas:
            r["obs"].append(f"{viradas} jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)")
    idx = casar(liga, rj)
    # onde a RSSSF e a matriz da Wikipédia dão o mesmo placar e o ogol outro, fica o das duas
    if r["fonte_jogos"] == "ogol" and rj and wr:
        for j in liga:
            x = idx.get(id(j))
            w = wr.get((j["mandante"], j["visitante"]))
            if (j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido") or not x or x.get("awd") or w is None
                    or (x["gm"], x["gv"]) != w or w == (j["gm"], j["gv"])):
                continue
            antes = (j["gm"], j["gv"])
            j["gm"], j["gv"] = w
            j["corrigido"] = True
            j["obs"].append(f"placar da RSSSF e da Wikipédia ({w[0]}-{w[1]}; o ogol dá {antes[0]}-{antes[1]})")
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): placar da RSSSF e da Wikipédia "
                            f"(o ogol dá {antes[0]}-{antes[1]})")
    if r["fonte_jogos"] == "ogol" and (rj or wr) and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
            return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                       for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))
        base_err = erros()
        trocou = True
        while trocou:   # várias passadas: um placar pode só ajudar depois de outro trocado
            trocou = False
            for j in liga:
                if j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido"):
                    continue
                x = idx.get(id(j))
                cands = ([((x["gm"], x["gv"]), "RSSSF")] if x else []) + \
                    ([(wr[(j["mandante"], j["visitante"])], "Wikipédia")] if (j["mandante"], j["visitante"]) in wr else [])
                for placar, fonte in cands:
                    if placar == (j["gm"], j["gv"]):
                        continue
                    antes = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = placar
                    novo = erros()
                    if novo < base_err:
                        base_err, trocou = novo, True
                        j["obs"].append(f"placar da {fonte} ({placar[0]}-{placar[1]}; o ogol dá {antes[0]}-{antes[1]}): a tabela "
                                        "da RSSSF fecha com ele")
                        r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar da {fonte} (o ogol dá {antes[0]}-{antes[1]})")
                        break
                    j["gm"], j["gv"] = antes
    # data da RSSSF nos jogos do ogol quando difere de 1 dia (o ogol grava o dia seguinte nos jogos da noite; revisão
    # de 03/12/2026, IRN1-002 e UAE1-006) ou quando a do ogol cai fora da temporada
    if r["fonte_jogos"] == "ogol":
        ini, fim = anos(tp)
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"]:
                continue
            fora = not (f"{ini}-01-01" <= j["data"] <= f"{fim + (1 if ini == fim else 0)}-08-31")
            dias = abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
            if dias == 1 or (fora and dias <= 366):
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']})")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)")
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia : fica a
        # data da RSSSF, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not x or not x["data"] or x["data"] == j["data"]:
                continue
            dobra = any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"]))
            livre = all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"]))
            if dobra and livre:
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']}, quando um dos clubes tem outro jogo)")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro "
                            "jogo do clube)")
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og_conf and not og:   # a base é a RSSSF: o ogol confere
        outro = casar(liga, og_conf)
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data): fica a
        # do ogol, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        for j in liga:
            x = outro.get(id(j))
            if not x or not x["data"] or not j["data"] or x["data"] == j["data"]:
                continue
            if any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"])) and \
                    all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"])):
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data do ogol (a RSSSF dá {j['data']}, quando um dos clubes tem outro jogo)")
                r["obs"].append(f"{j['mandante']} x {j['visitante']}: data do ogol ({x['data']}; a RSSSF dá {j['data']})")
                j["data"] = x["data"]
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and not j.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif)
    # o transfermarkt como segunda fonte (2010/11: o 2º turno, que só o ogol tinha)
    tm = F.transfermarkt(tp) if r["fonte_jogos"] != "transfermarkt" else []
    if tm and liga:
        outro = casar(liga, tm)
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and not j.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} "
                                     f"(transfermarkt {x['gm']}-{x['gv']})")
        r["conf"]["transfermarkt"] = (ok, dif)
    if rj and og:
        outro = casar(liga, rj)
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and j is not x and not j.get("awd") and not x.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (RSSSF {x['gm']}-{x['gv']})")
        r["conf"]["RSSSF"] = (ok, dif)
    # placares que ficam x a matriz de resultados da Wikipédia
    if wr and liga and r["fonte_jogos"] != "Wikipédia":
        ok = dif = 0
        for j in liga:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd"):
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    liga += extra
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título
        r["fonte_jogos"] = "RSSSF"
    # autores e público da RSSSF também nos jogos do ogol (o jogo casado, com o mesmo placar)
    idx = casar(liga, rj)
    for j in liga:
        x = idx.get(id(j))
        if j["fonte"] == "ogol" and x and (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            j["autores"] = j["autores"] or x["autores"]
            j["publico"] = j["publico"] or x["publico"]
            j["gols_texto"] = j.get("gols_texto") or x.get("gols_texto", "")
    # autores (RSSSF)
    for j in liga:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == "Liga")
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: {r['fonte_tabela']} {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    # tabela da RSSSF x tabela da Wikipédia
    if r["fonte_tabela"] == "RSSSF":
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in tab0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def _fichas(tp: str, tab: list[dict], r: dict) -> list[dict]:
    """As fichas da Wikipédia que contam: sem os jogos do clube que desistiu e não está na tabela (1962: o East
    Pakistan Rifles, depois de 8 jogos; 1963: o Victoria, em 27/07/1963), e sem o jogo abandonado que foi repetido (o
    mesmo par com o mesmo mando mais adiante)."""
    fichas = F.wiki_jogos(tp)
    na_tabela = {x["clube"] for x in tab}
    fora = sorted({c for x in fichas for c in (x["mandante"], x["visitante"])} - na_tabela) if na_tabela else []
    if fora:
        n = sum(1 for x in fichas if {x["mandante"], x["visitante"]} & set(fora))
        r["obs"].append(f"{', '.join(fora)} desistiu no meio da liga e não está na tabela da Wikipédia: os {n} jogos dele "
                        "ficam de fora (anulados)")
    saida, repetidos, sem_res = [], 0, []
    for k, x in enumerate(fichas):
        if {x["mandante"], x["visitante"]} & set(fora):
            continue
        if x["abandonado"] and any((y["mandante"], y["visitante"]) == (x["mandante"], x["visitante"])
                                   for y in fichas[k + 1:]):
            repetidos += 1
            continue
        j = _da_ficha(x, tp)
        if j["gm"] is None and not j.get("vencedor"):   # sem placar e sem vencedor: abandonado sem resultado, W.O. sem
            sem_res.append(f"{x['data'] or '?'} {x['mandante']} x {x['visitante']}"   # o vencedor na ficha
                           + (" (abandonado)" if x["abandonado"] else " (W.O.)" if x["walkover"] else ""))
            continue
        saida.append(j)
    if sem_res:
        r["obs"].append(f"{len(sem_res)} ficha(s) sem placar nem vencedor ficam de fora: " + "; ".join(sem_res))
    if repetidos:
        r["obs"].append(f"{repetidos} jogo(s) abandonado(s) e repetido(s) depois: fica o jogo repetido")
    sem_adv = [x for x in F.wiki.SEM_ADVERSARIO if x[0] == tp]
    for _, d, a, b, pl in sem_adv:
        r["obs"].append(f"a ficha de {d} ({a or '?'} {pl} {b or '?'}) fica de fora: "
                        + ("o jogo beneficente do campeão contra uma seleção dos outros clubes" if b else
                           "a Wikipédia não dá o adversário"))
    return saida


def _da_ficha(x: dict, tp: str) -> dict:
    """A ficha da Wikipédia no formato dos jogos: os autores já lidos (wiki._gols); o W.O. ("Walkover", com o vencedor na
    nota) fica sem placar e com o vencedor; o abandonado fica com o placar e a nota."""
    obs = []
    vence = None
    if x["walkover"]:
        alvo = re.search(r"(?i)awarded to (.*?) as", x["nota"])
        nome = alvo.group(1) if alvo else ""
        vence = next((c for c in (x["mandante"], x["visitante"])
                      if nome and (clube(nome, tp) == c or nome.lower().split()[0] in c.lower())), None)
        obs.append(f"W.O. (Wikipédia: \"{x['nota']}\")")
    if x["abandonado"]:
        obs.append("abandonado (Wikipédia: \"Abandoned\"); fica o placar da ficha")
    data = x["data"]
    if data and data[:4] != tp[:4]:   # "1862-07-17" (1962), "1969-05-16" (1963): o ano da ficha com erro de digitação
        obs.append(f"data da ficha com o ano errado ({data}): fica o ano da temporada")
        data = tp[:4] + data[4:]
    j = F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], data, "Wikipédia", "wikipedia:" + tp, obs=obs,
                publico=x["publico"], awd=bool(vence), vencedor=vence, wo=bool(vence))
    g1, g2 = x["gols"]
    sem_nome = any(n.strip("? ") == "" for lado in (g1 or [], g2 or []) for n, _, _ in lado)   # "? {{goal|30}}"
    if x["gm"] is not None and g1 is not None and g2 is not None and (len(g1), len(g2)) == (x["gm"], x["gv"]) \
            and not sem_nome:
        j["gols"] = [{"clube": c, "jogador": n, "minuto": mi, "acrescimo": None, "tipo": t, "fonte": "Wikipédia"}
                     for c, lado in ((x["mandante"], g1), (x["visitante"], g2)) for n, mi, t in lado]
    elif x["gm"]:
        j["gols_texto"] = "; ".join(", ".join(f"{n} {mi or '?'}" for n, mi, _ in (lado or []))
                                    for lado in (g1, g2)) if (g1 or g2) else ""
    return j


def _sem_minuto(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """2003/04: os autores sem o minuto ("[Hamad Abdulla, Da'aej Nasser, Ali Amer]", "[Salim Khalifa (2); Muhannad
    Zaidan]", "Yousif Zowaid (pen)"), com o minuto em parte ("Salim Khalifa 13, Hamad Al-Khozami"). Autor desconhecido
    ("?") ou um lado sem nome: None (o texto fica em gols_texto)."""
    s = (txt or "").strip().lstrip("[").rsplit("]", 1)[0]
    if not s or "?" in s:
        return None
    lados = s.split(";") if gm and gv else ([s, ""] if gm else ["", s])
    if len(lados) != 2:
        return None
    saida = []
    for lado in lados:
        gols = []
        for item in (x.strip() for x in lado.split(",") if x.strip()):
            m = re.fullmatch(r"([A-Za-z'][A-Za-z'. -]*?)(?:\s+(\d+)(?:\+(\d+))?\s*(pen|og)?)?\s*(?:\((\d+)\))?\s*(?:\((pen|og)\))?",
                             item)
            if not m:
                return None
            tipo = m.group(4) or m.group(6)
            tipo = "contra" if tipo == "og" else "penalti" if tipo == "pen" else "normal"
            minuto = int(m.group(2)) + int(m.group(3) or 0) if m.group(2) else None
            gols += [(m.group(1).strip(), minuto, tipo)] * int(m.group(5) or 1)
        saida.append(gols)
    if (len(saida[0]), len(saida[1])) != (gm, gv):
        return None
    return saida[0], saida[1]


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    lados = (j["mandante"], j["visitante"])
    if not a or sum(len(x) for x in a) != j["gm"] + j["gv"]:
        a = _sem_minuto(j["autores"], j["gm"], j["gv"]) or a
    if not a:
        return [], j["autores"].strip("[] ")
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
        g["jogador"] = GRAFIA_AUTOR.get(g["jogador"], g["jogador"])   # a grafia mais usada do mesmo jogador
    return gols, ""


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
    if r["fonte_tabela"] == "jogos":   # a tabela calculada não é publicada
        tab_pub = []
    else:
        tab_pub = tab
    publicadas = [(("Liga", ""), x) for x in tab_pub]
    pub = [{"fase": f, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for (f, g), x in publicadas]
    obs_linha = {}
    if of.get("co_campeao"):
        obs_linha[of["co_campeao"]] = "co-campeão (título dividido; D-07)"
    ordem = list(tab)
    topo = [c for c in (camp, of.get("co_campeao") or vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        caiu, nota_reb = rebaixamento(tp, x["clube"], bool(caiu))
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": "; ".join(n for n in (obs_linha.get(x["clube"], ""), *nota_reb) if n)})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))   # o desempate do título
    return saida


def formato(tp: str, r: dict) -> str:
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    if tp in PARTICIPANTES:
        return f"pontos corridos, {r['n']} clubes (só a lista dos clubes e o campeão)"
    if tp in SO_PONTOS:
        return f"pontos corridos, {r['n']} clubes (só os jogos e os pontos da tabela final)"
    if tp in MEIO_TURNO:
        return f"pontos corridos, {r['n']} clubes (só a tabela do meio do turno e o campeão)"
    if tp in FASES_SO_TABELA:   # 1984 a 1986 e 1988/89: a tabela final soma a primeira fase e os grupos
        return (f"primeira fase em turno único ({r['n']} clubes) e depois grupos do título e do rebaixamento com os pontos "
                "acumulados (sem jogos: só a tabela final, que soma as fases)")
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["of"].get("sem_campeao"):
        s += " (abandonada)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    """O nome da liga em cada época (a lista de campeões da RSSSF e os artigos da Wikipédia): Dhaka First Division League
    (1948 a 1991/92), Dhaka Premier Division League (1993 a 2005), B.League (2007 e 2008/09), Bangladesh League
    (2009/10 e 2010/11), Bangladesh Premier League (2012 a 2024/25) e Bangladesh Football League (2025/26)."""
    ini = int(tp[:4])
    if ini <= 1992:
        nome = "Dhaka First Division League"
    elif ini <= 2005:
        nome = "Dhaka Premier Division League"
    elif ini <= 2008:
        nome = "B.League"
    elif ini <= 2010:
        nome = "Bangladesh League"
    elif tp != "2025/26":
        nome = "Bangladesh Premier League"
    else:
        nome = "Bangladesh Football League"
    return f"{nome} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        if r["of"].get("nota_vice") and r["tp"] not in TEXTO_TEMPORADA:
            r["obs"].append("vice: " + r["of"]["nota_vice"])
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of.get("co_campeao")) if c}   # o campeão das edições só com o campeão
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") or of.get("nota_vice") else
                     of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 and tp not in PARTICIPANTES else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        F.datas_finais(r["jogos"])   # D-259 e D-246 (a data de antes fica em data_ordem: os ids não mudam)
        # os jogos acrescentados em 02/01/2027 ficam no fim da temporada (os ids dos outros não mudam)
        jogos = sorted(r["jogos"], key=lambda j: (bool(j.get("acrescentado")), ordem_fase[j["fase"]], j["grupo"],
                                                  j.get("data_ordem") or j["data"] or "", j.get("rodada") or 0))
        for j in jogos:   # as grafias do mesmo jogador num nome só, por temporada e clube (explicacoes.GRAFIA_AUTOR_ED)
            for g in j["gols"]:
                g["jogador"] = GRAFIA_AUTOR_ED.get((tp, g["clube"], g["jogador"]), g["jogador"])
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            lado = "m" if j.get("vencedor") == j["mandante"] else "v"
            if j["gm"] is None and j.get("empate"):   # "drw": empate sem placar (regra comum (a) de 02/01/2027)
                esp = "emp"
                if j.get("acrescentado"):
                    obs.append("acrescentado em 02/01/2027: o id fica depois dos outros da temporada")
            elif j.get("awd") and j["gm"] is None and j.get("vencedor") and j.get("so_resultado"):
                esp = f"vit_{lado}"   # "bt": a vitória sem placar conhecido, não W.O. (regra comum (a))
                obs.append(f"vitória do {j['vencedor']} sem placar conhecido (RSSSF: \"bt\"; a página diz só quem venceu); a "
                           "tabela conta a vitória sem os gols")
            elif j.get("awd") and j["gm"] is None and j.get("vencedor") and j.get("wo"):
                esp = f"wo_{lado}"   # W.O.: o adversário não compareceu (BAN1-003)
                obs.append(f"vitória do {j['vencedor']} sem gols (o adversário não compareceu); a tabela conta a vitória")
            elif j.get("awd"):
                esp = "awd"
                if j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if j.get("sem_placar"):
                    obs.append("a RSSSF dá só o vencedor (\"+:-\"), sem placar: fica 3-0, o placar dos jogos dados da época")
                if j.get("derrota_dupla"):
                    obs.append(f"derrota dada aos dois, sem placar ({j['fonte']}: \"{j['obs_fonte']}\")")
                elif not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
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
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        # o artilheiro só com todos os jogos da liga (1987: só o jogo extra do título tem autores)
        n_todos = sum(1 for j in jogos if j["fase"] != "Desempate do título")
        # (D-75: só com a segunda fonte que confere, explicacoes.ARTILHEIRO_CONFERE)
        if gols_ed and autores_ed >= 0.95 * gols_ed and r["esperados"] and n_todos >= r["esperados"] and                 tp in ARTILHEIRO_CONFERE:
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
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed}); {ARTILHEIRO_CONFERE[tp]}"})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        rot = F.OGOL_ROTULO.get(e["rotulo"], e["rotulo"])
        tp = rot if rot and any(x["temporada"] == rot for x in lista()) else None   # o rótulo vira a temporada
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if tp and clube(nm, tp):
                    nomes_fonte[clube(nm, tp)]["ogol"].add((nm, int(e["rotulo"][:4]) + (1 if "/" not in tp else 0)))
    cl_l = []
    for c in sorted(usados):
        cidade, provincia, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": provincia, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "ban-1", "nome": "Campeonato Bangladês", "nome_curto": "Bangladês", "tipo": "liga", "nivel": 1,
        "pais": "BAN", "pais_nome": "Bangladesh", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Bangladês",
        "menu_painel": "Bangladesh · 1ª divisão", "do_painel": "do Campeonato Bangladês", "o_painel": "o Campeonato Bangladês",
        "observacao": "a liga de Dhaka de 1948 a 2005 (Dhaka First Division League até 1991/92, Dhaka Premier Division "
                      "League de 1993 em diante; a 1ª divisão do país, com os anos do Paquistão Oriental) e a liga "
                      "nacional desde 2007 (B.League, Bangladesh League, Bangladesh Premier League, Bangladesh Football "
                      "League): a contagem oficial de 69 títulos; de 1949 a 1983 quase só os campeões"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "BAN", "nome": "Bangladesh", "confederacao": "AFC"}])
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
    # o artilheiro pela lista, onde a RSSSF e a Wikipédia se conferem (explicacoes.ARTILHEIRO; BAN1-004)
    for tp_a, v in ARTILHEIRO.items():
        if so and tp_a not in so:
            continue
        ar_l = [a for a in ar_l if a["temporada"] != tp_a] + [
            {"temporada": tp_a, "jogador": jog, "clube": clu, "gols": n_a, "fonte": fonte_a}
            for jog, clu, n_a, fonte_a in (v if isinstance(v, list) else [v])]
    ordem_tp = {x["tp"]: i for i, x in enumerate(res)}
    ar_l.sort(key=lambda a: ordem_tp.get(a["temporada"], 0))
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
