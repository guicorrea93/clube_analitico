"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/eth-1/wikipedia/en_<temporada>.txt, de
2008/09 a 2024/25: 3ª fonte da tabela). A lista de campeões vem do artigo da liga em inglês ("Ethiopian Premier League",
seção "Previous winners", de 1944 a 2025/26): 2ª fonte do campeão. Os artilheiros com duas fontes vêm da lista "Top
goalscorer by season" do mesmo artigo (e da tabela "Artilheiros" do artigo em português) e do "Top scorer" da página da
RSSSF da temporada.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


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


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em português."""
    for lingua in ("en", "pt"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _wikitable(t)):
            return tbs
    return []




# lista de campeões do artigo da liga em inglês ("Ethiopian Premier League", seção "Previous winners", tabela "Years |
# Champions"): uma linha por temporada ("|1944", "|[[British Military Mission Etiopia|B.M.M.E.]] (1)"; "1997" é o
# playoff e "1997–98" a 1ª National League); "Not held between 1945 and 1947" e o "Championship canceled" de 2019–20 ficam
# sem campeão
_LISTA = ("liga", r"Previous winners")
# rótulo da Wikipédia -> temporada do pacote, quando as regras de wikipedia.casar_temporadas não bastam
TEMPORADA_WIKI: dict[str, str] = {}


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga na Wikipédia em inglês: temporada do pacote -> (campeão, vice) como na
    Wikipédia ("" quando não houve). O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    from wikipedia import casar_temporadas, lista_campeoes
    arq = arquivo(_LISTA[0])
    if not arq.exists():
        return {}
    return casar_temporadas(lista_campeoes(arq.read_text(encoding="utf-8"), _LISTA[1]), [e.temporada for e in EDICOES],
                            TEMPORADA_WIKI)


# artilheiros com duas fontes (COD1-009: só os de duas fontes): o "Top Scorer"/"Topscorer(s)" da página da RSSSF da
# temporada e a lista "Top goalscorer by season" do artigo da liga na Wikipédia en (ou a tabela "Artilheiros" do artigo
# pt), com o mesmo jogador, clube e gols. Ficam de fora: 1994 (Mulugeta Kebede, 12, só na RSSSF); 2000/01 (Yordanos Abay,
# 24, só na Wikipédia); 2005/06 e 2006/07 (Tafesse Tesfaye, sem os gols nas duas); 2010/11 e de 2014/15 em diante (só na
# Wikipédia; a RSSSF não dá o artilheiro). Em 2011/12 a RSSSF e a Wikipédia pt dão 23 gols ao Adane Girma; a en, 22. O
# nome é o da Wikipédia en ("Saladin Said"; a RSSSF: "Salhadin Seid") ou, sem artigo, o da RSSSF ("Medhne Tadesse"; a en:
# "Medhane Tadesse")
ARTILHEIROS_2: dict[str, tuple[list[tuple[str, str]], int, str, str]] = {
    # temporada: ([(jogador, clube)], gols, página da RSSSF, Wikipédia que confere ("en" ou "pt"))
    "2001/02": ([("Yordanos Abay", "EEPCO")], 20, "ethi02", "en"),
    "2004/05": ([("Medhne Tadesse", "Trans Ethiopia")], 19, "ethi05", "en"),
    "2007/08": ([("Saladin Said", "Saint George")], 21, "ethi08", "en"),
    "2011/12": ([("Adane Girma", "Saint George")], 23, "ethi2012", "pt"),
}


def _gols_wiki(lingua: str) -> dict[str, int]:
    """Lista de artilheiros do artigo da liga: temporada do pacote -> gols (a linha do ano em negrito e, na mesma linha
    ou nas de baixo, jogador, clube e gols: "|'''2001–02'''" e "|{{flagicon|ETH}} ||[[Yordanos Abay]] || [[EEPCO
    F.C.|EEPCO]] ||20")."""
    arq = arquivo("liga", lingua)
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    ini = t.index("=== Top goalscorer by season ===" if lingua == "en" else "==Artilheiros==")
    t = t[ini:t.index("\n|}", ini)]
    saida = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip()) if c.strip()]
        cel = [c for c in cel if c and not re.fullmatch(r"[a-z]+=\S*", c)]   # ("align=center", o atributo da linha no pt)
        m = re.fullmatch(r"(\d{4})\s*[–/-]\s*(\d{2})\*?", cel[0]) if cel else None
        if m and re.fullmatch(r"\d+", cel[-1]):
            saida[f"{m.group(1)}/{m.group(2)}"] = int(cel[-1])
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia (mesma temporada e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]."""
    wiki = {lg: _gols_wiki(lg) for lg in ("en", "pt")}
    saida: dict[str, list] = {}
    for temp, (jogs, gols, pag, lg) in ARTILHEIROS_2.items():
        assert wiki[lg].get(temp) == gols, (temp, lg, wiki[lg].get(temp), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia ({lg})") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
