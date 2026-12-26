"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/tog-1/wikipedia/en_<temporada>.txt: só
2016/17, 2017/18, 2018/19 e 2022/23 têm artigo). A lista de campeões vem do artigo da liga em inglês ("Togolese
Championnat National", seção "Previous winners", que cita a RSSSF): 2ª fonte do campeão. Os artilheiros com duas fontes
vêm da lista "Top goalscorers" do mesmo artigo e da página da RSSSF da temporada, ou de uma delas e do togofoot ou do
Flashscore (pesquisa de pendências de fonte de 25/12/2026: ARTILHEIROS_OUTRAS).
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
        else:   # "|team1=TM1|name_TM1=..." (a ordem é a do número)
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


def tabelas(temporada_: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada."""
    arq = arquivo(temporada_, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous winners" do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). Uma linha por
    temporada ("|1961" e, na de baixo, "|[[Étoile Filante de Lomé]] (1)", com a contagem de títulos, que sai); "Not
    held", "No held" e "Not finished" ficam de fora. Os rótulos vão para as temporadas do pacote ("1981" é a 1980/81,
    "2020–21" a 2021: baixar_wikipedia.temporada). O importar confere com o campeão da RSSSF."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous winners=="):t.index("==Performance by club==")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in r.split("\n|")[1:]]
        cel = [c for c in cel if c and c != "}"]
        if len(cel) < 2 or re.search(r"(?i)not held|no held|not finished", cel[1]):
            continue
        tp = temporada(cel[0])
        if tp:
            saida[tp] = (re.sub(r"\s*\(\d+\)\s*$", "", cel[1]).strip(), "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer" da página da RSSSF da temporada, com o mesmo jogador, clube e gols (ARTILHEIROS_2), ou uma delas e
# outra fonte (ARTILHEIROS_OUTRAS, pesquisa de pendências de fonte de 25/12/2026). Ficam de fora 2004/05 e 2006/07 (sem
# os gols nas duas), 2001 (só a RSSSF, até 8 de agosto) e 2011/12 e 2016/17 (só a Wikipédia)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2000": ("2000", [("Mohamed Dini", "OC Agaza")], 8, "togo00"),
    "2012–13": ("2013", [("Saibou Badarou", "AS OTR")], 14, "togo2013"),
}
# artilheiros com duas fontes, uma delas fora da RSSSF e da Wikipédia (togofoot, Flashscore): temporada -> (jogador,
# clube, gols, fonte, rótulo da Wikipédia en para conferir, gols que a Wikipédia en dá). 2023/24: a Wikipédia en dá 15
# (Bruno Avotor, OTR); o togofoot (J30) e o Flashscore dão 18, que fica, com a nota na fonte. 2017/18: a Wikipédia en não
# tem a temporada; a 2ª fonte do "Topscorer" da RSSSF é o togofoot (outro artigo dele dá 13)
ARTILHEIROS_OUTRAS: dict[str, tuple[str, str, int, str, str | None, int | None]] = {
    "2017/18": ("Koudagba Kossi", "ASC Kara", 18,
                "RSSSF (togo2018) e togofoot (d1-asck-un-parcours-de-champion; outro artigo do togofoot dá 13)", None, None),
    "2021/22": ("Abdoul Razak Coulibaly", "ASC Kara", 14, "Wikipédia (en) e togofoot (08/11/2022)", "2021–22", 14),
    "2022/23": ("Justin Yéré Barowheou", "ASKO Kara", 17, "Wikipédia (en) e togofoot (05/06/2023)", "2022–23", 17),
    "2023/24": ("Bruno Kokou Avotor", "AS OTR", 18,
                "togofoot (J30, 08/07/2024) e Flashscore; a Wikipédia (en) dá 15", "2023–24", 15),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 e de ARTILHEIROS_OUTRAS (duas fontes), conferidos com a lista da Wikipédia en (mesmo
    rótulo e os gols anotados): temporada -> [(jogador, clube, gols, fonte)]."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==Multiple hat-tricks==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # o ano em negrito numa linha, e na de baixo "|align=left|{{flagicon|TOG}} [[Mohamed Dini]] || Agaza ||8"
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + re.sub(r"align=left\|", "", bloco).strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:–\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
            wiki[cel[0]] = int(cel[3])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    for temp, (jog, clu, gols, fonte, rot, gols_w) in ARTILHEIROS_OUTRAS.items():
        if rot:
            assert wiki.get(rot) == gols_w, (rot, wiki.get(rot), gols_w)
        saida[temp] = [(jog, clu, gols, fonte)]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
