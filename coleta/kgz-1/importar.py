"""Monta o pacote do Campeonato Quirguiz (kgz-1: Top Liga / Premier League / Jogorku Liga) em data/coleta/kgz-1/pacote/.
Cópia adaptada do coleta/tkm-1/importar.py.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da liga desde a
  independência, da lista de campeões da RSSSF; o campeonato da RSS Quirguiz, de 1934 a 1991, a copa, a supercopa, a 2ª
  divisão e a repescagem ficam de fora). As temporadas em fases (1995, 1998, 2003, 2006, 2009, 2013 e 2014) pelo
  parte2.py; as outras como tabela única, com o desempate do título numa fase própria (1996, 2005 e 2008). Campeão: a
  lista da RSSSF (campeoes.py); o vice, da tabela.
- Jogos: da RSSSF (a tabela de confrontos, sem a data, de 1992 a 1996; as rodadas de 1997 em diante, com a data de 1998
  em diante, quase sempre); o ogol confere (de 2010 a 2013 e de 2016 em diante) e completa o jogo que falta na RSSSF
  (2018 e 2026), com o mando dele onde a lista da RSSSF repete o mando do par.
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.

Uso: python coleta/kgz-1/importar.py [temporada ...]   (ex.: 2003 2011)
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
from clubes_kgz import CLUBES, clube  # noqa: E402
from explicacoes import ARTILHEIRO, AWD, AWD_SEM_GOLS, JOGO_CORRIGE, TABELA_RSSSF, VICE, notas_clube  # noqa: E402
from explicacoes import MANDO_OGOL, NAO_REBAIXADO, REBAIXADO  # noqa: E402
from explicacoes import ARTILHEIRO_CONFERE, DATA_JOGO, GRAFIA_UMA_LETRA  # noqa: E402
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "kgz-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {}
# as temporadas em fases pela RSSSF (parte2.py)
PARTE_2 = {"1995", "1998", "2003", "2006", "2009", "2013", "2014"}
# as que ainda faltam (nenhuma)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos
SO_PONTOS: dict = {}
# os participantes sem números
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia (nenhuma: a RSSSF tem a tabela de todas as temporadas)
TABELA_WIKI: set = set()
# páginas da RSSSF sem jogos da liga
SEM_JOGOS_RSSSF: set = set()
TEXTO_TEMPORADA: dict = {
    "1992": "os jogos são os da tabela de confrontos da RSSSF (sem a data); os W.O. (\"+:-\") entram como 3-0, como a "
            "tabela final conta; o Semetei x Alai Osh (1-1) foi anulado (RSSSF: \"Annuled results\") e o W.O. ficou no "
            "lugar",
    "1993": "o Alga se dividiu em Alga e Alga-RIIF durante a temporada (RSSSF: \"Alga Bishkek split in Alga and "
            "Alga-RIIF, only to be rejoint again in 1994\"): os dois jogaram a liga; o Alga-RIIF, o time principal, foi o "
            "campeão e fica no Alga Bishkek, e o outro é o Alga (1993), 5º (decisão do Guilherme de 24/12/2026)",
    "1994": "muitos jogos dados, sobretudo contra o Kokart e o Uchkun (RSSSF); a tabela final conta 3-0 nos W.O. (a "
            "RSSSF dá à parte os \"real goals\", sem eles, que são os da tabela da Wikipédia); o SKA Dostuk, o Ysyk-Kol e o "
            "Maksat desistiram antes do campeonato",
    "1995": "na primeira fase, as tabelas das zonas não contam os gols dos W.O. (\"+:-\"): esses jogos ficam sem placar, com "
            "o vencedor; na segunda fase contam 3-0; a segunda fase não leva os pontos da primeira",
    "1996": "o título foi decidido no jogo de ouro (Metallurg 1-0 AiK), depois do empate em 56 pontos; o Metallurg "
            "Kadamjay era um clube novo, com 90% dos jogadores do Semetey (RSSSF); os W.O. entram como 3-0",
    "1997": "os jogos sem a data; os autores só da 10ª rodada em diante",
    "1998": "o Dordoy-Zhashtyk-SKIF desistiu na Zona Norte depois de 5 jogos, e os jogos dele foram anulados (RSSSF: "
            "\"withdrew; all results annulled\")",
    "1999": "a RSSSF só tem parte dos jogos (92 dos 132); o Energetik desistiu depois do 1º turno e perdeu por 0-3 os "
            "jogos restantes, e o Dinamo Jalal-Abad foi expulso (\"awarded a 0-3 loss in their remaining matches\"); o "
            "3º lugar foi dividido entre o Zhashtyk e o Polyot (\"sharing the 3rd place officially\")",
    "2000": "a RSSSF só tem parte dos jogos (70 dos 132), sem a data na maioria; o Polyot acabou depois da temporada",
    "2001": "liga de 4 turnos; a RSSSF só tem parte dos jogos (65 dos 112); o Semetey desistiu depois do 1º jogo, e o "
            "registro dele foi anulado (fica fora da tabela)",
    "2002": "o Dinamo KPK Jalal-Abad desistiu antes do campeonato e voltou depois de 2 rodadas como FK Jalal-Abad; o "
            "Druzhba passou a se chamar Ak Bula Aravan durante a temporada",
    "2003": "o Doma Ata Jalal-Abad desistiu na 3ª rodada da Zona Sul e fica fora da tabela",
    "2004": "o Shoro desistiu depois de 2 turnos e o Neftchi depois de 3; os jogos restantes deles foram dados 0-3, e o "
            "Neftchi x Shoro do 3º turno, como derrota dos dois (\"Awarded 0-3 both\")",
    "2005": "o Al Fagir desistiu depois de 4 jogos e o Guardia RUOR depois de 13; o título foi decidido no play-off (Dordoy-"
            "Dinamo 1-1 Shoro-SKA, 4-2 nos pênaltis), depois do empate em 60 pontos",
    "2006": "o Shakhtyor Kyzyl-Kiya desistiu antes da fase final; o título foi decidido no jogo de ouro (Dordoy-Dinamo 1-0 "
            "Abdish-Ata), depois do empate em 24 pontos",
    "2007": "o Aviator-AAL desistiu em agosto, e os jogos dele foram anulados (\"having played fewer than half\"); o Neftchi "
            "desistiu ou foi excluído em outubro, e os 5 jogos restantes dele foram dados como derrota sem gols (\"awarded "
            "a 0-0 loss\"): ficam sem placar, com o vencedor",
    "2008": "o título foi decidido no jogo de ouro (Dordoy-Dinamo 1-0 Abdish-Ata), depois do empate em 39 pontos",
    "2009": "o título foi decidido no jogo de ouro entre o Dordoy-Dinamo e o Abdish-Ata, empatados em 11 pontos no grupo do "
            "título",
    "2010": "o Alay desistiu (fica fora da tabela), e o 3º turno previsto foi cancelado (RSSSF)",
    "2011": "o Isik-Köl desistiu depois do 1º turno, e os jogos dele continuaram valendo (\"their record remained valid\")",
    "2012": "o FC-95 era a seleção sub-17 (jogadores nascidos em 1995 ou depois)",
    "2013": "o FC-95 e o FC-96, seleções de base, passaram a se chamar Issyk-Kol e Manas em 13 de maio",
    "2018": "seis jogos do Alay tiveram a vitória dada ao adversário e depois revogada (RSSSF: \"award of 0-0 win to ... "
            "revoked\"): fica o placar de campo",
    "2020": "o Lider-Chempion desistiu em 22 de junho, depois de 1 jogo (fica fora da tabela, e o jogo foi anulado); depois "
            "da pausa, todos os jogos foram em Kant",
    "2025": "a liga cresceu para 14 clubes, com 4 clubes novos (Bars, AsiaGoal, Bishkek City e FC Uzgen)",
    "2026": "a liga passou a se chamar Jogorku Liga (Higher League); 16 clubes",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("derrota_dupla"):   # a derrota dada aos dois: a RSSSF conta 0-3 para cada um
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["derrotas"] += 1
                t[c]["gols_contra"] += 3
            continue
        if j["gm"] is None and j.get("emp"):   # "A drw B": o empate sem o placar
            for c in (j["mandante"], j["visitante"]):
                t[c]["jogos"] += 1
                t[c]["empates"] += 1
                t[c]["pontos"] += 1
            continue
        if j["gm"] is None and j.get("vencedor"):   # o W.O. e o "bt"/"lt": só o resultado, sem os gols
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
    """A tabela da Wikipédia no formato das linhas da RSSSF (1997 e 1998: TABELA_WIKI)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"],
             "obs": "Relegated" if x.get("rebaixado") else "",
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    tabs = F.rsssf_tabelas(tp) if tp not in TABELA_WIKI else []
    tab = tabs[0] if tabs else []
    if tp in TABELA_WIKI:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": pt, "obs": "", "secao": "Final Table"} for k, (n, jg, pt) in enumerate(SO_PONTOS[tp], 1)]
    if tp in PARTICIPANTES:
        tab = [{"pos": None, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Participants"} for n in PARTICIPANTES[tp]]
    if (not tab or all(x.get("v") is None for x in tab)) and tp not in SEM_WIKI and tp not in SO_PONTOS and tp not in PARTICIPANTES:
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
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
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (a linha com 0 jogos seria a de um clube com os jogos anulados)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (fecha a tabela final; o ogol tem placares errados, como os 0-0 de 2024); o
    # ogol fica para conferir e é a base quando a RSSSF não tem todos (não ocorre: o que falta vem do ogol, acima)
    og_conf = og
    # a RSSSF e o ogol casados pelo par de clubes (sem o mando) e pela data mais perto: o mando do ogol onde a lista da
    # RSSSF repete o mando do par (2012, 2024, 2026); e, com a RSSSF sem poucos jogos e o ogol completo (2018), o que falta vem do ogol
    if og and rj and esperados and esperados - 3 <= len(rj) <= esperados <= len(og):
        livres = list(og)
        mandos = Counter((j["mandante"], j["visitante"]) for j in rj)
        mandos_og = Counter((j["mandante"], j["visitante"]) for j in og)
        for j in sorted(rj, key=lambda x: x["data"] or ""):
            cands = [x for x in livres if {x["mandante"], x["visitante"]} == {j["mandante"], j["visitante"]}]
            if not cands:
                continue
            x = min(cands, key=lambda x: abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
                    if x["data"] and j["data"] else 999)
            livres.remove(x)
            # o par com o mesmo mando nos dois jogos na lista da RSSSF: fica o mando do ogol (o mesmo resultado)
            if x["mandante"] != j["mandante"] and \
                    mandos[(j["mandante"], j["visitante"])] > mandos_og[(j["mandante"], j["visitante"])] and \
                    (x["gv"], x["gm"]) == (j["gm"], j["gv"]):
                mandos[(j["mandante"], j["visitante"])] -= 1
                j["obs"].append(f"mando do ogol ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}): a lista da RSSSF "
                                f"dá {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} e o mesmo mando no outro jogo do par")
                r["obs"].append(f"{x['mandante']} x {x['visitante']} ({j['data']}): mando do ogol (a RSSSF repete o mando "
                                "do outro jogo do par)")
                j.update(mandante=x["mandante"], visitante=x["visitante"], gm=x["gm"], gv=x["gv"])
        falta = livres
        if falta and len(rj) + len(falta) == esperados:
            for j in falta:
                j["obs"].append("a RSSSF não tem este jogo: entra pelo ogol")
            r["obs"].append(f"{len(falta)} jogo(s) que a RSSSF não tem, pelo ogol: "
                            + "; ".join(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({j['data']})" for j in falta))
            rj = rj + falta
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
    if og and not rj and esperados and len(og) < esperados:   # o que falta no ogol, pela matriz da Wikipédia (não ocorre)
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
    elif F.wiki_jogos(tp):   # 2011: nem a RSSSF nem o ogol têm os jogos
        liga = F.wiki_jogos(tp)
        r["fonte_jogos"] = "Wikipédia"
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
    # (só sobre o jogo do ogol casado com ele pela data: nas ligas de 4 turnos o mesmo mando se repete)
    par_ogol = casar([x for x in rj if x["awd"]], [j for j in liga if j["fonte"] == "ogol"]) if r["fonte_jogos"] == "ogol" else {}
    for x in (x for x in rj if x["awd"]):
        alvo = par_ogol.get(id(x))
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']}" + (" (placar de campo)" if x["gm"] is not None else ""))
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"],
                        vencedor=x.get("vencedor"))
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2011 e 2012 não têm os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    # (sem a linha de 0 jogos de um clube com os jogos anulados)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (1986/87, 1992/93: três e quatro turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, 1974/75 e 1975/76, ou os dois virados, 1981/82):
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
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia (2014): fica a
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
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data, 2024/25): fica a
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
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título (1972, 1977, 1996/97)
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


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
    publicadas = [(("Liga", ""), x) for x in tab]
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
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": "; ".join(n for n in (obs_linha.get(x["clube"], ""), *notas_clube(tp, x["clube"])) if n)})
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
        return "pontos corridos (só os dois primeiros, com os jogos e os pontos)"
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
    """O nome da liga no índice da página da RSSSF (de 2010 em diante: "Premier League", "Top Liga", "Jogorku Lıga") e, de
    1992 a 2009, o dos artigos da Wikipédia ("Kyrgyzstan League 1992")."""
    a = int(tp)
    nome = "Kyrgyzstan League" if a <= 2009 else "Premier League" if a <= 2013 else "Top Liga" if a <= 2024 else "Jogorku Liga"
    return f"{nome} {tp}"


def _dm(d: str) -> str:
    return f"{d[8:]}/{d[5:7]}"


def regras_datas(tp: str, r: dict) -> None:
    """As datas da RSSSF pelas regras comuns (30/12/2026); o dia que estava fica só por dentro ("data_ordem": a ordem dos
    jogos e os ids não mudam):
    - D-228: o jogo da rodada de vários dias ("Round 7 [Jun 5,6]", 2010; "[Sep 16-20]", 2009) fica sem data, com "data
      entre 5 e 6/06 (a página dá só o intervalo)"; D-245: com o mesmo jogo (par, mando e placar) no ogol num dia do
      intervalo, fica o dia do ogol, com "...; dia do ogol)";
    - D-246: o dia com "?" ("[Sep 5?]", 2009, 2012, 2014) fica, com "data incerta (a página: 05/09?)"; com o mesmo jogo
      no ogol em outro dia, fica o dia do ogol, com a nota; sem data se o dia daria dois jogos no mesmo dia a um clube."""
    og = [x for x in F.ogol(tp) if x["data"]]
    mesmo = lambda j: [x for x in og if (x["mandante"], x["visitante"], x["gm"], x["gv"]) ==
                       (j["mandante"], j["visitante"], j["gm"], j["gv"])]
    n228 = n245 = n246 = 0
    for j in r["jogos"]:
        mk = j.get("marca_data") or {}
        if j["fonte"] != "RSSSF" or "entre" not in mk:
            continue
        d1, d2 = mk["entre"]
        j["data_ordem"] = j["data"]
        dias = {x["data"] for x in mesmo(j) if d1 <= x["data"] <= d2}
        nota = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{_dm(d1)} e {_dm(d2)}"
        if len(dias) == 1:
            j["data"] = dias.pop()
            j["obs"].append(f"data entre {nota} (a página dá só o intervalo; dia do ogol)")
            n245 += 1
        else:
            j["data"] = None
            j["obs"].append(f"data entre {nota} (a página dá só o intervalo)")
        n228 += 1
    dia = Counter((c, j["data"]) for j in r["jogos"] if j["data"] for c in (j["mandante"], j["visitante"]))
    for j in r["jogos"]:
        mk = j.get("marca_data") or {}
        if j["fonte"] != "RSSSF" or "incerto" not in mk or j["data"] != mk["incerto"]:
            continue
        d = j["data"]
        j["data_ordem"] = d
        cand = {x["data"] for x in mesmo(j) if abs((date.fromisoformat(x["data"]) - date.fromisoformat(d)).days) <= 15}
        novo = cand.pop() if len(cand) == 1 else None
        n246 += 1
        if novo and novo != d and not any(dia[(c, novo)] for c in (j["mandante"], j["visitante"])):
            for c in (j["mandante"], j["visitante"]):
                dia[(c, d)] -= 1
                dia[(c, novo)] += 1
            j["data"] = novo
            j["obs"].append(f"data incerta na página ({_dm(d)}?): fica o dia do ogol, {_dm(novo)}")
        elif any(dia[(c, d)] > 1 for c in (j["mandante"], j["visitante"])):
            j["data"] = None
            j["obs"].append(f"sem data: o dia incerto da página ({_dm(d)}?) daria dois jogos no mesmo dia")
        else:
            j["obs"].append(f"data incerta (a página: {_dm(d)}?)")
    if n228:
        r["obs"].append(f"{n228} jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): "
                        + ", ".join(t for t in (f"{n228 - n245} sem data" if n228 > n245 else "",
                                                f"{n245} com o dia do ogol, dentro do intervalo (D-245)" if n245 else "") if t))
    if n246:
        r["obs"].append(f"{n246} jogo(s) com o dia marcado como incerto na RSSSF (\"?\"; D-246): fica o dia, com a nota")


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


def data_jogo(tp: str, r: dict) -> None:
    """A data corrigida ou só com a nota (explicacoes.DATA_JOGO); a data de antes fica em "data_ordem" (ids iguais)."""
    for j in r["jogos"]:
        d = DATA_JOGO.get((tp, j["data"], j["mandante"], j["visitante"]))
        if d:
            j.setdefault("data_ordem", j["data"])
            j["data"] = d[0]
            j["obs"].append(d[1])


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
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        regras_datas(tp, r)
        data_jogo(tp, r)
        n1, n2 = grafias(r["jogos"], curtos=True)   # KGZ1-006: o sobrenome sozinho, com o nome do único no clube
        for j in r["jogos"]:   # RC5-671: as grafias a uma letra do mesmo jogador (explicacoes.GRAFIA_UMA_LETRA)
            for g in j.get("gols") or []:
                g["jogador"] = GRAFIA_UMA_LETRA.get((tp, g["clube"], g.get("jogador")), g.get("jogador"))
        n_d1 = sum(1 for (t, _, _) in GRAFIA_UMA_LETRA if t == tp)
        if n1 or n2 or n_d1:
            r["obs"].append("autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): " + "; ".join(
                t for t in (f"{n1} que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)" if n1 else "",
                            f"{n2} com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube" if n2
                            else "",
                            f"{n_d1} a uma letra, a letra trocada (fica a mais usada)" if n_d1 else "") if t))
        ini, fim = anos(tp)
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") or tp in PARTICIPANTES else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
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
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j.get("data_ordem", j["data"]) or "",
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
            if j.get("emp"):
                esp = "emp"
                obs.append(f"empate sem o placar (RSSSF: \"{j['mandante']} drw {j['visitante']}\")")
            elif j["gm"] is None and j.get("vencedor") and not j.get("awd"):
                # vitória sem placar, não W.O. (RC5-084; recado da revisão de 02/01/2027, regra comum a)
                esp = "vit_m" if j["vencedor"] == j["mandante"] else "vit_v"
                obs.append(f"vitória do {j['vencedor']} sem o placar (RSSSF: \"{j.get('marca') or 'bt'}\"); a tabela da RSSSF "
                           "conta o resultado e não os gols")
            if j.get("awd"):
                esp = "awd"
                if j["gm"] is None and j.get("vencedor"):
                    # W.O. ou vitória dada sem gols, com vencedor ("+:-", "w/o", "awarded 0-0 win to X"): wo_m/wo_v, não
                    # "awd" (só a derrota dada aos dois fica "awd" sem placar; regra comum a, D-229; RC5-668)
                    esp = "wo_m" if j["vencedor"] == j["mandante"] else "wo_v"
                if j.get("vencedor") and j.get("cruzada"):
                    obs.append(f"W.O. para o {j['vencedor']} (tabela de confrontos da RSSSF: \"{j['obs_fonte'].split(': ')[-1]}\"), "
                               "sem placar: a tabela final conta a vitória e não conta gols")
                elif j.get("vencedor") and j.get("wo"):
                    obs.append(f"W.O. para o {j['vencedor']} (RSSSF: \"{j.get('marca')}\", \"awarded a 0-0 loss\"): a vitória "
                               "sem gols; fica sem placar")
                elif j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if j.get("derrota_dupla"):
                    obs.append(f"derrota dada aos dois, sem placar (RSSSF: \"{j['obs_fonte']}\")")
                if j.get("wo") and j["gm"] is not None:
                    obs.append(f"W.O. (tabela de confrontos da RSSSF: \"{j.get('marca')}\"): 3-0 para quem compareceu, como a "
                               "tabela final conta")
                if not j.get("vencedor") and not j.get("derrota_dupla") and not j.get("wo"):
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
        # (só com os jogos todos: em 1999 a 2001 a RSSSF tem parte dos jogos, e a soma não é o artilheiro)
        completa = not r["esperados"] or r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga")) >= r["esperados"]
        # (e só com a 2ª fonte que confere, D-75: explicacoes.ARTILHEIRO_CONFERE)
        if gols_ed and autores_ed >= 0.95 * gols_ed and completa and tp in ARTILHEIRO_CONFERE:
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
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = e["temporada"] if any(x["temporada"] == e["temporada"] for x in oficiais) else None
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if tp and clube(nm, tp):
                    nomes_fonte[clube(nm, tp)]["ogol"].add((nm, int(tp[:4])))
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
        "slug": "kgz-1", "nome": "Campeonato Quirguiz", "nome_curto": "Quirguiz", "tipo": "liga", "nivel": 1,
        "pais": "KGZ", "pais_nome": "Quirguistão", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Quirguiz",
        "menu_painel": "Quirguistão · 1ª divisão", "do_painel": "do Campeonato Quirguiz", "o_painel": "o Campeonato Quirguiz",
        "observacao": "Top Liga / Premier League / Jogorku Liga, a liga nacional desde a independência, em 1992; o "
                      "campeonato da RSS Quirguiz (1934 a 1991), um torneio regional sem os clubes das divisões soviéticas, "
                      "não entra"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "KGZ", "nome": "Quirguistão", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    rebaixamento(cf_l)
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    # o artilheiro pela lista da página, onde a soma dos gols com autor fica abaixo (explicacoes.ARTILHEIRO)
    for tp_a, (jog, clu, n_a, fonte_a) in ARTILHEIRO.items():
        ar_l = [a for a in ar_l if a["temporada"] != tp_a] + [{"temporada": tp_a, "jogador": jog, "clube": clu, "gols": n_a,
                                                                "fonte": fonte_a}]
    ar_l.sort(key=lambda a: a["temporada"])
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
