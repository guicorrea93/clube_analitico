"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/bdi-1/wikipedia/en_<temporada>.txt; sem tabela nele,
o fr_<temporada>.txt, em francês, com a predefinição "Foot classement"). A lista de campeões vem do artigo da liga em
inglês ("Burundi Ligue A", 1963 a 2023-24) e, nos anos que ele não tem (2024/25 e 2025/26), do artigo em francês
("Championnat du Burundi de football"): 2ª fonte do campeão. Nenhuma das listas traz vice. Os artilheiros com duas
fontes vêm da lista "Top goalscorers" do artigo em inglês e da página da RSSSF da temporada.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
    # atributos da célula antes do "|" ('align="left" style="background-color:#FBCEB1"|', "align=center|")
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    c = re.sub(r"^\s*[a-z]+=\"[^\"]*\"\s*\|", "", c)   # atributos da célula (style="..." |)
    return re.sub(r"\s+", " ", c).strip()


def _sports_table(t: str) -> list[list[dict]]:
    saida = []
    for bloco in re.findall(r"\{\{\s*#invoke:\s*Sports table.*?\n\}\}", t, flags=re.S | re.I):
        ordem = re.search(r"\|\s*team_order\s*=\s*([^\n|]+)", bloco)
        if ordem:
            times = [x.strip() for x in ordem.group(1).split(",")]
        else:   # "|team1=VIT|name_VIT=..." (a ordem é a do número)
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
    """Tabela da Wikipédia em francês: "{{Foot classement |1|[[Vital’O Football Club|Vital’O FC]] |56|22|18|2|2|57|16|...}}"
    (posição, clube, pontos, jogos, vitórias, empates, derrotas, gols pró, gols contra)."""
    linhas = []
    for m in re.finditer(r"\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\|\s*(-?\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
                         r"\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", t):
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


def _rotulo(c: str) -> str:
    """Célula de temporada da lista -> temporada do pacote ("1963", "2010", "2010-2011" ou "2023-24" -> "2010/11",
    "2023/24"); no francês, o alvo do link vale mais que o texto (a 2025-26 aparece como "2024-2026")."""
    alvo = re.search(r"\[\[[^\]|]*?(\d{4}(?:-\d{2,4})?)\s*(?:\||\]\])", c)
    r = alvo.group(1) if alvo else _limpa(c)
    m = re.fullmatch(r"(\d{4})[-–](\d{2,4})", r)
    return f"{m.group(1)}/{m.group(2)[-2:]}" if m else r


def _lista(lingua: str) -> dict[str, str]:
    arq = arquivo("liga", lingua)
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    ini = t.index("==Previous champions==" if lingua == "en" else "== Palmarès ==")
    t = t[ini:t.index("|}", ini)]
    saida = {}
    for r in t.split("\n|-")[1:]:
        cel = [c for c in r.split("\n|")[1:] if c.strip()]
        if len(cel) < 2:
            continue
        rot, camp = _rotulo(cel[0]), _limpa(re.sub(r"\(\d+\)\s*$", "", cel[1].strip()))
        if re.fullmatch(r"\d{4}(/\d{2})?", rot) and not re.search(r"(?i)disput|abandonn", camp):
            saida[rot] = camp
    return saida


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em inglês (e, nos anos que faltam nela, a do francês): temporada ->
    (campeão, ""). Os anos sem campeão ("Non disputé", "Championnat abandonné") ficam de fora. O importar confere com o
    campeão da RSSSF."""
    from edicoes import EDICOES
    temporadas = {e.temporada for e in EDICOES}
    en, fr = _lista("en"), _lista("fr")
    saida: dict[str, tuple[str, str]] = {}
    for t in temporadas:
        if t in en:
            saida[t] = (en[t], "")
        elif t in fr:
            saida[t] = (fr[t], "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Só 2008 fecha: em 2007 os 12
# gols de Wembo Sutch (Vital'ô) são do grupo de Bujumbura, que fica de fora da edição (só a fase nacional entra); os
# outros anos da lista (1998, 2013, 2017-18, 2020-21, 2022-23, 2023-24) não têm artilheiro na RSSSF
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2008": ("2008", [("Eric Gatoto", "Vital'ô")], 18, "buru08"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Top goalscorers =="):t.index("===Multiple hat-tricks===")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:[–-]\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
            wiki[cel[0]] = int(cel[3])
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
    if not sys.argv[1:]:
        print(campeoes())
        print(artilheiros())
