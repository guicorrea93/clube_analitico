"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/gam-1/wikipedia/en_<temporada>.txt: 2003/04,
2005 a 2009, com a tabela copiada da RSSSF; os de 2015/16 a 2018/19 não têm tabela) e a lista de campeões do artigo da
liga ("GFF League First Division", seção "Previous champions", tabela "Years | Champions"): 2ª fonte do campeão.

Artilheiros: nenhum com duas fontes (COD1-009). A lista "Top goalscorers" do artigo em inglês dá 2001/02 (Pa Amadou Gai,
sem os gols), 2003/04 (Demba Savage, 12), "2008–09" (Pa Amadou Gai, 9), 2012 (Modou Njie-Sarr, 15), 2016/17 (Mustapha
Drammeh, 15), "2020–21" (Saikou Ceesay, 13), 2021/22 (Osman Ceesay, 11) e "2022–23" (Mustapha Drammeh, 20); as páginas da
RSSSF só dão o artilheiro de 2001/02 ("Topscorer: Pa Amadou Gai", sem os gols).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Ficheiro):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
    # atributos da célula antes do "|" ('style="text-align: left;"|', "align=center|")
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
            nome = re.sub(r"(\s*\([A-Z]{1,3}\))+\s*$", "", cel[k]).strip()   # "(C)", "(R)"
            linhas.append({"nome": nome, "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def tabelas(temporada_: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada."""
    arq = arquivo(temporada_, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _wikitable(t)


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous champions" do artigo da liga em inglês: temporada -> (campeão, ""). As linhas sem campeão ("Not
    finished", "Not held", "Canceled due to COVID-19") ficam de fora; os rótulos passam pelo baixar_wikipedia.temporada
    ("1999–2000" -> 1999/00, "2020–21" -> 2021, "2022–23" -> 2023)."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous champions=="):t.index("==Performance by club==")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in re.split(r"\n\|\|?", r)[1:]]
        cel = [re.sub(r"\s*\(\d+\)\s*$", "", c).strip() for c in cel if c.strip() and c.strip() != "}"]
        if len(cel) < 2 or re.search(r"(?i)not (held|finished)|cancel", cel[1]):
            continue
        rot = cel[0].replace("|}", "").strip()
        if (tp := temporada(rot)):
            saida[tp] = (cel[1], "")
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros com duas fontes: nenhum (ver o docstring do módulo)."""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
    if not sys.argv[1:]:
        print(campeoes())
