"""Wikipédia do campeonato do Benin: as tabelas dos artigos de temporada (data/coleta/ben-1/wikipedia/en_<temporada>.txt;
sem tabela nele, o fr_<temporada>.txt, em francês, com a predefinição "Foot classement"): 3ª fonte da tabela. As listas de
campeões vêm do artigo da liga em inglês ("Benin Premier League", seção "Previous champions": 2ª fonte do campeão) e em
francês ("Championnat du Bénin de football", seção "Palmarès"). A lista "Top goalscorers" do artigo em inglês (2019/20 a
2023/24) não tem a segunda fonte (a RSSSF não dá artilheiros nessas temporadas): fica de fora (COD1-009).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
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
        else:   # "|team1=BUF |win_BUF=9 ..." (a ordem é a do número)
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
    """Tabelas da predefinição francesa: "{{Foot classement début}}", uma linha por clube ("{{Foot classement
    |1|[[...|Soleil FC]] |32|16|10|2|4|25|12|bgcolor=...}}": posição, clube, pontos, J, V, N, D, gols pró e contra), até
    a primeira linha que não é de clube (os artigos do Benin não têm o "{{Foot classement fin}}")."""
    saida = []
    for bloco in re.split(r"\{\{Foot classement d[ée]but\}\}", t)[1:]:
        bloco = "\n".join(re.match(r"^((?:\{\{Foot classement\s*\|.*\n?)*)", bloco.lstrip("\n")).group(1).splitlines())
        linhas = []
        for r in re.findall(r"\{\{Foot classement\s*\|(.*)\}\}\s*$", bloco, flags=re.M):
            r = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", r)
            r = re.sub(r"\{\{[^{}]*\}\}", "", r)
            cel = [c.strip() for c in r.split("|")]
            if len(cel) < 9 or not all(re.fullmatch(r"-?\d+", c) for c in cel[2:9]):
                continue
            pts, j, v, e, d, gp, gc = (int(c) for c in cel[2:9])
            if v + e + d != j:
                continue
            linhas.append({"nome": _limpa(cel[1]), "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def tabelas(temp: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
        arq = arquivo(temp, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _foot_classement(t)):
            return tbs
    return []


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous champions" do artigo da liga em inglês ("*1969: [[FAD Cotonou]]", "*[[2022–23 Benin Premier
    League|2022–23]]: [[Coton FC|Coton]]"): temporada -> (campeão, ""). As linhas em itálico ("''no championship''",
    "''abandoned''") ficam de fora. O "2020–21" é a 2021 da RSSSF."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8").replace("&ndash;", "–")
    t = t[t.index("== Previous champions =="):t.index("== Performance by club ==")]
    saida: dict[str, tuple[str, str]] = {}
    for l in t.split("\n"):
        m = re.match(r"^\*\s*(\[\[[^\]]*\]\]|\d{4}(?:[–-]\d{2,4})?)\s*:\s*(.*)$", l)
        if not m or m.group(2).strip().startswith("''"):
            continue
        rot = _limpa(m.group(1))
        temp = temporada(rot)
        nome = _limpa(re.sub(r"<ref[^>]*>.*?</ref>|<ref[^>]*/>", "", m.group(2)))
        if temp and nome:
            saida[temp] = (nome, "")
    return saida


def campeoes_fr() -> dict[str, str]:
    """Tabela "Palmarès" do artigo da liga em francês ("|-", "|1969", "|[[FAD Cotonou]] (1)"): temporada -> campeão. As
    linhas sem campeão ("Championnat non disputé", "Championnat abandonné") ficam de fora."""
    arq = arquivo("liga", "fr")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Palmarès =="):t.index("== Bilan ==")]
    saida: dict[str, str] = {}
    for r in t.split("\n|-")[1:]:
        cel = [c.strip() for c in r.split("\n|")[1:] if c.strip()]
        if len(cel) < 2:
            continue
        temp = temporada(_limpa(cel[0]))
        nome = re.sub(r"\s*\(\d+\)\s*$", "", _limpa(cel[1]))
        if temp and nome and not re.search(r"(?i)non disput|abandonn|annul|invalid", nome):
            saida[temp] = nome
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros com duas fontes (COD1-009): nenhum no Benin (a RSSSF não dá o artilheiro das temporadas; a lista da
    Wikipédia en, de 2019/20 a 2023/24, fica sem a segunda fonte)."""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
    if not sys.argv[1:]:
        print(campeoes())
        print(campeoes_fr())
