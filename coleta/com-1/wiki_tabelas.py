"""Tabelas dos artigos de temporada da Wikipédia em inglês (data/coleta/com-1/wikipedia/en_<temporada>.txt: "2016 Comoros
Premier League" ... "2019 Comoros Premier League"; não há artigo de 2019/20, 2020/21, 2021/22 e 2025/26, que a lista liga,
nem dos outros anos). Os artigos de 2018 e 2019 trazem também as ligas das três ilhas: vale só a seção "National
championship". A lista de campeões vem do artigo da liga em inglês ("Comoros Premier League", seção "Previous winners":
2ª fonte do campeão) e a do artigo em francês ("Championnat des Comores de football", seção "Palmarès", com o vice: 3ª
fonte).

Sem lista de artilheiros da fase nacional: a tabela "Top goalscorers" do artigo em inglês (2022–23: Affane Djambae, 15
gols, Djabal) é da liga de Ngazidja (a fase nacional de 2022/23 teve 2 jogos do Djabal).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, rotulo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", c).strip()


def _sports_table(t: str) -> list[list[dict]]:
    saida = []
    for bloco in re.findall(r"\{\{\s*#invoke:\s*Sports table.*?\n\}\}", t, flags=re.S | re.I):
        ordem = re.search(r"\|\s*team_order\s*=\s*([^\n|]+)", bloco)
        if ordem:
            times = [x.strip() for x in ordem.group(1).split(",")]
        else:   # "|team1=NGA|name_NGA=..." (a ordem é a do número)
            times = [x for _, x in sorted((int(n), x) for n, x in re.findall(r"\|\s*team(\d+)\s*=\s*(\w+)", bloco))]
        val = lambda campo, x: int(m.group(1)) if (m := re.search(rf"\|\s*{campo}_{re.escape(x)}\s*=\s*(-?\d+)", bloco)) else 0
        linhas = []
        for x in times:
            nm = re.search(rf"\|\s*name_{re.escape(x)}\s*=\s*(\[\[[^\]]*\]\][^|\n]*|[^|\n]*)", bloco)
            nome = _limpa(nm.group(1)) if nm else x
            v, e, d, gp, gc = val("win", x), val("draw", x), val("loss", x), val("gf", x), val("ga", x)
            linhas.append({"nome": nome, "j": v + e + d, "v": v, "e": e, "d": d, "gp": gp, "gc": gc,
                           "pts": v * 3 + e + val("adjust_points", x)})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas da fase nacional do artigo em inglês da temporada."""
    arq = arquivo(temporada, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    if "==National championship==" in t:   # (2018 e 2019: as ligas das ilhas vêm antes)
        t = t[t.index("==National championship=="):]
    return _sports_table(t)


# lista de campeões do artigo da liga em inglês ("Previous winners"): uma linha por temporada ("*1979–80 : [[Coin Nord de
# Mitsamiouli|Coin Nord]] (Mitsamiouli)", "*[[2016 Comoros Premier League|2016]] : [[Ngaya Club de Mdé|Ngaya Club]] (Mdé)");
# vale o título do artigo do link ("Coin Nord de Mitsamiouli"). Os anos sem campeão ("not known") ficam de fora.


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). O importar confere o campeão com o da
    RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous winners=="):]
    t = t[:t.index("==Performance By Club==")]
    saida: dict[str, tuple[str, str]] = {}
    for l in t.splitlines():
        m = re.match(r"^\*\s*(?:\[\[[^|\]]*\|([^\]]+)\]\]|(\d{4}(?:[–-]\d{2})?))\s*:\s*(.*)$", l)
        if not m:
            continue
        temp = rotulo(m.group(1) or m.group(2))
        mc = re.match(r"^\[\[([^\]|]*)(?:\|[^\]]+)?\]\]", m.group(3).strip())
        if mc and temp in temporadas:
            saida[temp] = (mc.group(1).strip(), "")
    return saida


def campeoes_fr() -> dict[str, tuple[str, str]]:
    """Palmarès do artigo em francês: temporada -> (campeão, vice) nacionais (as duas primeiras colunas; as outras são os
    campeões e vices das ilhas). Rótulo "1979-1980", "2009", "2020" (a 2019/20), "2020-2021"; não tem a 2025/26."""
    from edicoes import EDICOES
    arq = arquivo("liga", "fr")
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Palmarès =="):]
    t = t[:t.index("\n|}")]
    saida: dict[str, tuple[str, str]] = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [c for c in bloco.split("\n|")[1:]]
        if not cel or "colspan" in cel[0]:
            continue
        r = _limpa(cel[0])   # ("[[Championnat des Comores de football 2009|2009]]" -> "2009")
        temp = rotulo(r) if "-" in r else (f"{int(r) - 1}/{r[-2:]}" if r.isdigit() and int(r) >= 2020 else r)
        if temp not in temporadas or len(cel) < 2 or "colspan" in cel[1]:
            continue
        mc = re.search(r"\[\[([^\]|]*)(?:\|[^\]]+)?\]\]", cel[1])
        mv = re.search(r"\[\[([^\]|]*)(?:\|[^\]]+)?\]\]", cel[2]) if len(cel) > 2 else None
        if mc:
            saida[temp] = (mc.group(1).strip(), mv.group(1).strip() if mv else "")
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Sem lista de artilheiros da fase nacional (ver o topo): o artilheiro sai da contagem dos gols com autor."""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
    print(campeoes())
    print(campeoes_fr())
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb])
