"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/gab-1/wikipedia/en_<temporada>.txt), a
lista de campeões do artigo da liga em inglês ("National Foot 1", seção "Previous winners": 2ª fonte do campeão) e os
artilheiros com duas fontes (a lista "Top goalscorers" do mesmo artigo e a página da RSSSF da temporada).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Ficheiro):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
    # atributos da célula antes do "|" ('align="left" style="background-color:#FBCEB1"|', "align=center|")
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    c = re.sub(r"^\s*[a-z]+=\"[^\"]*\"\s*\|", "", c)   # atributos da célula (style="..." |)
    return re.sub(r"\s+", " ", c).strip()


def _wikitable(t: str) -> list[list[dict]]:
    saida = []
    for tab in re.findall(r"\{\|.*?\n\|\}", t, flags=re.S):
        linhas = []
        for r in tab.split("\n|-")[1:]:
            cel = [_limpa(c) for c in re.split(r"\n\||\|\|", r)[1:]]
            cel = [c for c in cel if c != ""]
            k = next((i for i, c in enumerate(cel) if re.search(r"[A-Za-z]{2}", c) and not re.fullmatch(r"\d+", c)), None)
            if k is None:
                continue
            nums = []
            for c in cel[k + 1:]:
                m = re.fullmatch(r"[+−-]?\d+", c.replace("−", "-"))
                if m:
                    nums.append(int(c.replace("−", "-")))
            if len(nums) < 7:
                continue
            j, v, e, d, gp, gc = nums[:6]
            pts = nums[7] if len(nums) >= 8 and nums[6] == gp - gc else nums[6]
            if v + e + d != j:
                continue
            nome = re.sub(r"(\s*\([A-Z]{1,3}\))+\s*$", "", cel[k]).strip()   # "(C)", "(R)", "(QR)"
            linhas.append({"nome": nome, "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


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


def tabelas(temp: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada (só há artigos de 2011/12, 2012/13, 2015/16, 2016/17, 2018 e 2019)."""
    arq = arquivo(temp, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


# lista de campeões do artigo da liga em inglês ("National Foot 1", seção "Previous winners"): uma linha por temporada
# ("*1979: [[Anges ABC|Anges]] (Libreville)", "*[[2013–14 Gabon Championnat National D1|2013–14]]: [[AS
# Mangasport|Mangasport]]"); os rótulos vão para as temporadas do pacote pelo baixar_wikipedia.temporada (até 1983 a lista
# desloca um ano: "1978–79" é a 1977/78 da RSSSF). Os campeões da era do Estuaire (1968 a "1977–78", o Vantour
# Mangoungou de 1976/77) não têm temporada no pacote; "Abandoned" (2019–20) fica de fora.


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). O importar confere com o campeão da
    RSSSF."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous winners=="):t.index("==Performance By Club==")]
    saida: dict[str, tuple[str, str]] = {}
    for rot, resto in re.findall(r"^\*\s*(\[\[[^\]]*\]\]|\d{4}(?:[–-]\d{2})?)\s*:\s*(.*)$", t, flags=re.M):
        rot = _limpa(rot)
        camp = re.sub(r"\s*\([^)]*\)\s*$", "", _limpa(resto)).strip()
        if not camp or re.search(r"(?i)abandon|not held|cancel", camp):
            continue
        if (temp := temporada(rot)):
            saida[temp] = (camp, "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorers" / "Top Scorers" da página da RSSSF da temporada, com o mesmo jogador e os mesmos gols. Ficam de
# fora 1977/78 (a RSSSF: Tapoyo, do FC 105, e Endeng, do Sogara, com 5; a Wikipédia junta os dois num jogador só,
# "Tapoyo Endeng") e os que só estão na Wikipédia ("1993–94" Godfrey Chitalu, "2007" Evrard-Yannick Lary, "2013-14"
# Ablaye Mbengue, "2015" Casimir Ninga, "2016-17" Hassane Brahim, "2022-23" Cédric Mandjel)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "1986": ("1985/86", [("Seydouba Bangoura", "FC 105"), ("Macaty Camara", "O'Mbilia Nzami")], 14, "gab86"),
    "1988": ("1987/88", [("Abdul Aziz", "JAC")], 17, "gab88"),
    "2001": ("2001", [("Yannick Lary", "FC 105")], 25, "gab01"),
    "2007–08": ("2007/08", [("Vianney Mabidé", "Mangasport")], 11, "gab08"),
    "2015-16": ("2015/16", [("Allen Dorian Nono", "AS Pélican")], 19, "gab2016"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==Hat-tricks==")]
    wiki: dict[str, int] = {}
    rot = None
    for bloco in t.split("\n|-")[1:]:
        # o ano em negrito na 1ª célula ("|'''2001'''", "|rowspan=2|'''1986'''"), depois a bandeira, o jogador, o clube e
        # os gols; a 2ª linha de um ano com dois jogadores vem sem o ano (e os gols no rowspan da de cima)
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip()) if c.strip()]
        if cel and re.fullmatch(r"\d{4}(?:[–-]\d{2})?", cel[0]):
            rot = cel[0]
            gols = next((int(c) for c in reversed(cel) if re.fullmatch(r"\d{1,2}", c)), None)
            if gols is not None:
                wiki[rot] = gols
    saida: dict[str, list] = {}
    for rot_, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot_) == gols, (rot_, wiki.get(rot_), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
