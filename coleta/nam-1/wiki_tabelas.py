"""Wikipédia do campeonato da Namíbia (data/coleta/nam-1/wikipedia/):
- tabelas finais dos artigos de temporada (en_<temporada>.txt; sem tabela nele, o fr_<temporada>.txt, com a predefinição
  "Foot classement"): 3ª fonte da tabela;
- a lista de campeões: a "Previous champions" do artigo en "Namibia Premier League" (1990 a 2018–19) e a tabela
  "Champions" do artigo en "Namibia Premiership" (2022–23 em diante, com o vice): 2ª fonte do campeão; e a "Palmarès"
  do artigo fr "Championnat de Namibie de football" (1991 a 2025/26), conferida à parte (campeoes_fr);
- os artilheiros com duas fontes: a lista "Top goalscorers" do artigo en "Namibia Premier League" e o "Topscorer" da
  página da RSSSF da temporada (ARTILHEIROS_2).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{lien\|([^{}|]*)[^{}]*\}\}", r"\1", c)   # "{{lien|Liverpool Okahandja}}" (fr)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    c = re.sub(r"^\s*[a-z]+=\"[^\"]*\"\s*\|", "", c)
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
    """Tabelas dos artigos fr: "{{Foot classement |1|[[Civics Football Club|Civics FC]]{{tenant du titre}} |53|22|16|5|1|
    55|19|bgcolor=...}}" (posição, clube, pontos, jogos, vitórias, empates, derrotas, gols pró, gols contra)."""
    saida = []
    for bloco in re.split(r"\{\{Foot classement début", t)[1:]:
        linhas = []
        for m in re.finditer(r"\{\{Foot classement\s*\|\s*\d+\s*\|(.*?)\|\s*(-?\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
                             r"\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", bloco.split("{{Classement fin")[0]):
            nome = _limpa(re.sub(r"\{\{[^{}]*\}\}", "", m.group(1)))
            pts, j, v, e, d, gp, gc = (int(x) for x in m.groups()[1:])
            if v + e + d == j:
                linhas.append({"nome": nome, "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _foot_classement(t)):
            return tbs
    return []


def _rotulo(rot: str) -> str | None:
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    m = re.fullmatch(r"(\d{4})\s*[–/-]\s*(\d{2,4})", rot.strip())
    t = f"{m.group(1)}/{m.group(2)[-2:]}" if m else rot.strip()
    return {"1998": "1997/98"}.get(t, t) if {"1998": "1997/98"}.get(t, t) in temps else None


def campeoes() -> dict[str, tuple[str, str]]:
    """Listas do en: temporada -> (campeão, vice). "Previous champions" do "Namibia Premier League" ("*1990 : [[Orlando
    Pirates S.C.|Orlando Pirates]] ([[Windhoek]])", "*[[2014-15 Namibia Premier League|2014-15]]: [[...|African Stars]]";
    "1998" é a 1997/98; "not contested" e "Not played" ficam de fora; sem vice) e a tabela "Champions" do "Namibia
    Premiership" (temporada, campeão, vice, artilheiro, clube, gols)."""
    saida: dict[str, tuple[str, str]] = {}
    arq = arquivo("liga")
    if arq.exists():
        t = arq.read_text(encoding="utf-8")
        t = t[t.index("==Previous champions=="):t.index("==Most titles==")]
        for l in t.split("\n"):
            m = re.match(r"^\*\s*(.+?)\s*:\s*(.+)$", l)
            if not m:
                continue
            rot, camp = _limpa(m.group(1)), _limpa(m.group(2))
            camp = re.sub(r"\s*\([^)]*\)\s*$", "", camp)
            if (tt := _rotulo(rot)) and not re.search(r"(?i)not (contested|played)", camp):
                saida[tt] = (camp, "")
    arq = arquivo("premiership")
    if arq.exists():
        t = arq.read_text(encoding="utf-8")
        t = t[t.index("==Champions=="):t.index("==International competition==")]
        for r in t.split("\n|-")[1:]:
            cel = [_limpa(c) for c in re.split(r"\n\|", "\n" + r.strip()) if c.strip()]
            if len(cel) >= 3 and (tt := _rotulo(cel[0])):
                saida[tt] = (cel[1], cel[2])
    return saida


def campeoes_fr() -> dict[str, str]:
    """Lista "Palmarès" do artigo fr: temporada -> campeão ("|1991" / "|[[...|Eleven Arrows FC]] (1)"); "Non disputé" e
    "Abandonné" ficam de fora."""
    arq = arquivo("liga_fr")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Palmarès =="):t.index("== Bilan ==")]
    saida = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in r.split("\n|")[1:] if c.strip()]
        if len(cel) >= 2 and (tt := _rotulo(cel[0])) and not re.search(r"(?i)non disput|abandonn", cel[1]):
            saida[tt] = re.sub(r"\s*\(\d+\)\s*$", "", cel[1])
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo en "Namibia Premier
# League" e o "Topscorer" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Ficam de fora 2001/02
# (RSSSF: William Shilufya, 27; a Wikipédia: Chilufya, 29), 2003/04 (RSSSF: Costa Khaiseb, 29; a Wikipédia: 30), os outros
# anos da Wikipédia de 2002/03 a 2018/19 (a RSSSF não dá artilheiro) e os de 2022/23 em diante (só a tabela "Champions" do
# "Namibia Premiership"); 1987 (Dawid Snewe, 37) só está na RSSSF
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2004–05": ("2004/05", [("Armando Pedro", "Blue Waters")], 23, "nami05"),
    "2005–06": ("2005/06", [("Heinrich Isaacs", "Civics")], 20, "nami06"),
    "2006–07": ("2006/07", [("William Chilufya", "Civics")], 17, "nami07"),
    "2007–08": ("2007/08", [("Pineas Jacob", "Ramblers de Windhoek")], 12, "nami08"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==Multiple hat-tricks==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 3 and re.fullmatch(r"\d{4}–\d{2}", cel[0]) and re.fullmatch(r"\d+", cel[-1]):
            wiki[cel[0]] = int(cel[-1])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["campeoes"]:
        fr = campeoes_fr()
        for k, v in sorted(campeoes().items()):
            print(k, v, "| fr:", fr.get(k))
        print("só no fr:", sorted(set(fr) - set(campeoes())))
        print(artilheiros())
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
