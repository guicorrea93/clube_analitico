"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/dji-1/wikipedia/en_<temporada>.txt; de
2015/16 a 2022/23): 3ª fonte da tabela. A lista de campeões vem do artigo da liga em inglês ("Djibouti Premier League",
seção "Wins by year": "* 1987: [[AS Etablissements Merill]]"): 2ª fonte do campeão. Os artilheiros com duas fontes vêm
da lista "Top goalscorers" do artigo em inglês e do "Topscorer(s)" da página da RSSSF da temporada.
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


def _temporada(rot: str) -> str | None:
    m = re.search(r"(\d{4})[–-](\d{2,4})", rot)
    return f"{m.group(1)}/{m.group(2)[-2:]}" if m else None


def _linhas(nome: str) -> list[list[str]]:
    """Linhas (células) das tabelas de um artigo de lista, as que começam por uma temporada."""
    t = arquivo(nome).read_text(encoding="utf-8")
    saida = []
    for r in t.split("\n|-"):
        r = r.split("\n|}")[0]   # a última linha de cada tabela leva junto o cabeçalho da seguinte
        cel = [c for c in re.split(r"\n\||\|\|", r) if c.strip()]
        # (célula curta: a data de acesso das referências, "2025-05-18", não é temporada)
        k = next((i for i, c in enumerate(cel[:3]) if _temporada(c) and len(_limpa(c)) <= 12), None)
        if k is not None:
            saida.append(cel[k:])
    return saida


# lista de campeões do artigo da liga em inglês ("Djibouti Premier League", seção "===Wins by year==="): uma linha por
# temporada ("* 1987: [[AS Etablissements Merill]]", "* [[2015–16 Djibouti Premier League|2015–16]]: [[...|ASAS Djibouti
# Télécom]]", "* 2024-25: ..."); "not played" (1989, 1990, 1992 e 1993) fica de fora. Os rótulos viram as temporadas do
# pacote ("1999–2000" é a 1999/00, "2015–16" a 2015/16). A lista ainda não tem a 2025/26 (visto em 24/12/2026).


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). O importar confere com o campeão da
    RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("===Wins by year==="):t.index("===Wins by club===")]
    saida: dict[str, tuple[str, str]] = {}
    for l in t.split("\n"):
        m = re.match(r"^\*\s*(.+?):\s*(.+?)\s*$", l)
        if not m or re.search(r"(?i)not played", m.group(2)):
            continue
        rot = _limpa(m.group(1)).replace("–", "-")
        rot = re.sub(r"^(\d{4})-(?:\d{2})?(\d{2})$", r"\1/\2", rot)
        nome = re.sub(r"\s*\(S\.I\.D\)\s*$", "", _limpa(m.group(2)))
        if rot in temporadas:
            saida[rot] = (nome, "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Ficam de fora 1988 (Iftim,
# 12, nas duas, mas pelo ACPM, que não está no pacote: 1988 só tem o campeão), 2002/03 (RSSSF e Wikipédia pt: Saïd
# Hassan, Gendarmerie, 13; a Wikipédia en: Hussein Abdulghani, Total, 34), 2003/04 (a RSSSF só dá os de 31/03) e 2011/12
# (RSSSF: Ramzi Galal, 12; a Wikipédia: Magdi Galal, 20); os de 2018/19 a 2023/24 só estão na Wikipédia
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2008–09": ("2008/09", [("Liban Mohamed", "Guelleh Batal")], 22, "dji09"),
    "2009–10": ("2009/10", [("Aden Charmakeh", "AS Port")], 19, "dji2010"),
    "2013–14": ("2013/14", [("Liban Mohamed", "Guelleh Batal/Garde Républicaine")], 20, "dji2014"),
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
        # "|'''2008–09'''" numa linha e, embaixo, "|{{flagicon|DJI}} ||[[Liban Mohamed]] || [[Guelleh Batal]] || 22"
        # (jogador, clube, gols; de 2018-19 em diante uma célula por linha)
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:[–-]\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[-1]):
            wiki[cel[0]] = int(cel[-1])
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
