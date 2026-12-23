"""Tabelas dos artigos de temporada da Wikipédia em inglês (data/coleta/cpv-1/wikipedia/en_<temporada>.txt: "1999 Cape
Verdean Football Championships" ... "2023 ..."; não há artigo de 2022, 2024, 2025 e 2026). A lista de campeões (e
finalistas) vem do artigo da liga em inglês ("Cape Verdean Football Championship", seção "Since independence"): 2ª fonte
do campeão. Os artilheiros com duas fontes vêm da "List of Cape Verdean league top scorers" (en) e da linha "Top scorer"
da página da RSSSF da temporada.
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
            nome = re.sub(r"(\s*\([A-Z]{1,3}\))+\s*$", "", cel[k]).strip()   # "(C)", "(R)", "(Q)"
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
    """Tabelas do artigo em inglês da temporada."""
    arq = arquivo(temporada, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


# lista de campeões do artigo da liga em inglês ("Cape Verdean Football Championship", seção "Since independence"): uma
# linha por ano ("*[[1999 Cape Verdean Football Championships|1999]] : '''[[GD Amarantes]]''' (Mindelo) 2–0, 1–1
# [[Vulcânicos]] (São Filipe)": o campeão em negrito e o finalista depois dos placares). A linha de 2026 vem com o rótulo
# "2025" (erro de digitação): vale o ano do link. Os anos sem campeão ("No competition held", "Cancelled") ficam de fora.


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em inglês: temporada -> (campeão, finalista). O importar confere o campeão
    com o da RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("\n==Since independence==\n"):]   # (não o "===Since independence===" do histórico)
    t = t[:t.index("===Performance by club===")]
    saida: dict[str, tuple[str, str]] = {}
    for l in t.splitlines():
        m = re.match(r"^\*\s*(?:\[\[(\d{4}) Cape Verdean[^|\]]*\|\d{4}\]\]|(\d{4}))\s*:\s*(.*)$", l)
        if not m:
            continue
        ano = m.group(1) or m.group(2)
        resto = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", m.group(3))
        # (vale o título do artigo do link, sem o "(Cape Verde)": o rótulo é às vezes só "Académica")
        mc = re.match(r"^'''\[\[([^\]|]*)(?:\|[^\]]+)?\]\]'''", resto)
        if not mc or ano not in temporadas:
            continue
        mv = re.search(r"\[\[([^\]|]*)(?:\|[^\]]+)?\]\]", resto[mc.end():])
        alvo = lambda x: re.sub(r"\s*\(Cape Verde\)$", "", x.strip())
        saida[ano] = (alvo(mc.group(1)), alvo(mv.group(1)) if mv else "")
    return saida


# artilheiros com duas fontes (só os de duas fontes, como no moz-1): a lista "By season" da "List of Cape Verdean league
# top scorers" (en) e o "Top scorer" / "Topscorers" da página da RSSSF da temporada (dentro da fase nacional), com o
# mesmo jogador, clube e gols. Ficam de fora 2001 (a Wikipédia dá Di, 9 gols, os mesmos de 2002; a RSSSF de 2001 não tem
# artilheiro da fase nacional), 2012 (a Wikipédia: Gerson, 13; a RSSSF não tem), 2015 (a Wikipédia: Matxona, 6; a
# RSSSF não tem) e 2018 (a RSSSF: Cholote, 7; a Wikipédia não tem)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2002": ("2002", [("Di", "Sporting da Praia")], 9, "kaapv02"),
    "2004": ("2004", [("Ravs", "Sal-Rei FC")], 11, "kaapv04"),
    "2005": ("2005", [("Zé di Tchétcha", "Sporting da Praia")], 14, "kaapv05"),
    "2006": ("2006", [("Mendes", "Académico do Aeroporto")], 7, "kaapv06"),
    "2007": ("2007", [("Kadú", "Académica do Mindelo")], 9, "kaapv07"),
    "2008": ("2008", [("Fufuco", "AD Bairro")], 7, "kaapv08"),
    "2009": ("2009", [("Kadú", "CS Mindelense")], 7, "kaapv09"),
    "2011": ("2011", [("Fufura", "CS Mindelense")], 5, "kaapv2011"),
    "2013": ("2013", [("Dukinha", "CS Mindelense")], 6, "kaapv2013"),
    "2014": ("2014", [("Sy", "Académica do Fogo")], 5, "kaapv2014"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo ano e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("artilheiros")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("===By season==="):]
    t = t[:t.index("\n|}")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}", cel[0]) and re.fullmatch(r"\d+", cel[2]):
            wiki[cel[0]] = int(cel[2])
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
