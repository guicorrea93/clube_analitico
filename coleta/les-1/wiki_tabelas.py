"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/les-1/wikipedia/en_<temporada>.txt, 2015/16 em
diante, com o "Sports table"; sem ele, o fr_<temporada>.txt, 2006/07 em diante, com o "Foot classement"). A lista de
campeões vem do artigo da liga em inglês ("Lesotho Premier League", tabela "Years | Champions"): 2ª fonte do campeão.
Os artilheiros com duas fontes vêm da lista "Top goalscorers" do mesmo artigo e da página da RSSSF da temporada.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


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
        else:   # "|team1=AHL|name_AHL=..." (a ordem é a do número)
            times = [x for _, x in sorted((int(n), x) for n, x in re.findall(r"\|\s*team(\d+)\s*=\s*(\w+)", bloco))]
        val = lambda campo, x: int(m.group(1)) if (m := re.search(rf"\|\s*{campo}_{re.escape(x)}\s*=\s*(-?\d+)", bloco)) else 0
        linhas = []
        for x in times:
            nm = re.search(rf"\|\s*name_{re.escape(x)}\s*=\s*(\[\[[^\]]*\]\]|[^|\n]*)", bloco)
            nome = _limpa(nm.group(1)) if nm else x
            v, e, d, gp, gc = val("win", x), val("draw", x), val("loss", x), val("gf", x), val("ga", x)
            linhas.append({"nome": nome, "j": v + e + d, "v": v, "e": e, "d": d, "gp": gp, "gc": gc,
                           "pts": v * 3 + e + val("adjust_points", x)})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def _foot_classement(t: str) -> list[list[dict]]:
    """"{{Foot classement |1|[[Lesotho Correctional Services]] |70|30|22|4|4|68|21|...}}": posição, clube, pontos,
    jogos, vitórias, empates, derrotas, gols pró e contra."""
    linhas = []
    for m in re.finditer(r"\{\{Foot classement \|\s*(\d+)\s*\|(.*?)\|\s*(-?\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
                         r"\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)", t):
        pts, j, v, e, d, gp, gc = (int(x) for x in m.groups()[2:])
        linhas.append({"nome": _limpa(m.group(2)), "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
    return [linhas] if len(linhas) >= 2 else []


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _foot_classement(t)):
            return tbs
    return []


def _temporada(rot: str) -> str | None:
    """Rótulo da lista de campeões da Wikipédia en -> temporada do pacote: o ano do fim como a lista da RSSSF ("2007" é a
    2006/07, ROTULO_LISTA), "2022–23" -> "2022/23" e "2020–21" -> "2021/22"."""
    from edicoes import EDICOES, ROTULO_LISTA
    temps = {e.temporada for e in EDICOES}
    if (m := re.fullmatch(r"(\d{4})[–-](\d{2})", rot)):
        t = "2021/22" if rot[:4] == "2020" else f"{m.group(1)}/{m.group(2)}"
    else:
        t = ROTULO_LISTA.get(rot, rot)
    return t if t in temps else None


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em inglês (seção "Champions", "| 1970 | Maseru United (1)"): temporada ->
    (campeão, ""). O importar confere com o campeão da RSSSF."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Champions=="):t.index("==Performance by club==")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in r.split("\n|")[1:]]
        cel = [c.strip() for c in cel if c.strip() and c.strip() != "}"]
        if len(cel) < 2:
            continue
        rot = _temporada(cel[0])
        if rot:
            saida[rot] = (re.sub(r"\s*\(\d+\)\s*$", "", cel[1]).strip(), "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Os de 2018/19, 2022/23,
# 2023/24, 2024/25 e 2025/26 só estão na Wikipédia (a RSSSF não dá artilheiro nesses anos): ficam de fora
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2000–01": ("2000/01", [("Lire Phiri", "Lesotho Defence Force")], 30, "leso01"),
    "2005–06": ("2005/06", [("Masupha Majara", "Lesotho Defence Force")], 9, "leso06"),
    "2014–15": ("2014/15", [("Litsepe Marabe", "Bantu de Mafeteng")], 22, "leso2015"),
    "2021–22": ("2021/22", [("Katleho Makateng", "Lesotho Defence Force")], 20, "leso2021"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==References==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # o ano em negrito, a bandeira, o jogador, o clube e os gols ("|'''2000–01'''\n|{{flagicon|LES}}|| [[Lire Phiri]]
        # ||[[...|Lesotho Defence Force]] || 30"), às vezes um por linha
        cel = [_limpa(re.sub(r"^rowspan=\d+\|", "", c.strip())) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip())]
        cel = [c for c in cel if c and c != "}"]
        if cel and re.fullmatch(r"\d{4}[–-]\d{2}", cel[0]) and re.fullmatch(r"\d+", cel[-1]):
            wiki[cel[0].replace("-", "–")] = int(cel[-1])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
