"""Wikipédia do campeonato de Maurício: as tabelas finais dos artigos de temporada (data/coleta/mri-1/wikipedia/
en_<temporada>.txt, em inglês, de 2010, 2011 e de 2015/16 a 2018/19; sem ele, fr_<temporada>.txt, em francês, de
1982/83 a 2025/26), a 3ª fonte da tabela; a lista de campeões do artigo da liga em inglês ("Mauritian Premier League",
tabela "Previous winners"), a 2ª fonte do campeão; e a lista "Top goalscorers" do mesmo artigo, que confere os
artilheiros da RSSSF (só entram os de duas fontes, COD1-009).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada_wiki


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)
    # atributos da célula antes do "|" ('align="left" style="..."|', "align=left|", "rowspan=3|")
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
    """Tabelas "{{Foot classement| 1|[[Sunrise Flacq United]] |54|14|12| 2| 0|38|13|...}}" (posição, clube, pontos,
    jogos, vitórias, empates, derrotas, gols pró, gols contra) dos artigos em francês; as linhas sem os números (a 1ª fase
    de 1997/98 só com os pontos) ficam de fora."""
    saida, atual = [], []
    for l in t.split("\n"):
        if l.startswith("{{Foot classement début"):
            atual = []
            saida.append(atual)
            continue
        m = re.match(r"\{\{Foot classement\|\s*\d+\s*\|(.*)$", l)
        if not m:
            continue
        cel = [x.strip() for x in re.split(r"\|(?![^\[]*\]\])", re.sub(r"\}\}\s*$", "", m.group(1)))]
        nums = [int(x) for x in cel[1:8] if re.fullmatch(r"-?\d+", x)]
        if len(nums) < 7:
            continue
        pts, j, v, e, d, gp, gc = nums[:7]
        if v + e + d != j:
            continue
        nome = re.sub(r"\s*\(.\)\s*", " ", _limpa(re.sub(r"\{\{[^{}]*\}\}", "", cel[0]))).strip()
        atual.append({"nome": nome, "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
    return [x for x in saida if len(x) >= 2]


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _foot_classement(t)):
            return tbs
    return []


def _celulas(bloco: str) -> list[str]:
    return [c for c in (x.strip() for x in re.split(r"\n\||\|\|", "\n" + bloco.strip())) if c]


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous winners" do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). Os anos "Not held"
    e "Not finished due to COVID-19" ficam de fora; a 1957 ("Dodo (9) <br> Faucons (4)") dá o primeiro. O importar
    confere com o campeão da RSSSF."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous winners=="):t.index("==Performance by club==")]
    saida: dict[str, tuple[str, str]] = {}
    for bloco in t.split("\n|-")[1:]:
        cel = _celulas(bloco.split("\n|}")[0])
        if len(cel) < 2:
            continue
        temp = temporada_wiki(_limpa(cel[0]))
        camp = re.split(r"<br\s*/?>", cel[1])[0]
        camp = re.sub(r"\s*\(\d+\)\s*$", "", _limpa(camp)).strip()
        if temp and camp and not re.search(r"(?i)not held|not finished", camp):
            saida[temp] = (camp, "")
    return saida


# artilheiros com duas fontes (COD1-009): o "Topscorer(s)" da página da RSSSF da temporada e a lista "Top goalscorers"
# do artigo en, com o mesmo jogador, clube e gols. Ficam de fora 2005/06 (os 11 gols da RSSSF são os da fase
# preliminar), 2014/15 (RSSSF: Sewram Gobin, 26; a Wikipédia: Ashley Nazira, 18) e os anos que só a Wikipédia tem
# (2010, 2011, 2012, 2015/16 a 2025/26). A RSSSF chama o Praxis Rabemananjara (Pamplemousses) de "Stéphan Praxis" em
# 2003/04 e 2004/05 (mesmo clube e mesmos gols da Wikipédia, que liga os três anos ao mesmo jogador).
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "1992–93": ("1992/93", [("Ashley Mocude", "Sunrise Flacq United")], 28, "mauri93"),
    "1996–97": ("1996/97", [("Ashley Mocude", "Sunrise Flacq United")], 31, "mauri97"),
    "2001": ("2001", [("Jerry Louis", "Olympique de Moka")], 30, "mauri01"),
    "2002": ("2002", [("Karl Léonnie", "Faucon Flacq SC"), ("Kersley Appou", "AS Port-Louis 2000"),
                      ("Tony François", "US Beau-Bassin/Rose Hill")], 18, "mauri02"),
    "2003": ("2003", [("Kersley Appou", "AS Port-Louis 2000"), ("Tony François", "US Beau-Bassin/Rose Hill")], 11,
             "mauri03"),
    "2003–04": ("2003/04", [("Praxis Rabemananjara", "Pamplemousses SC")], 17, "mauri04"),
    "2004–05": ("2004/05", [("Praxis Rabemananjara", "Pamplemousses SC")], 12, "mauri05"),
    "2006–07": ("2006/07", [("Praxis Rabemananjara", "Pamplemousses SC")], 19, "mauri07"),
    "2007–08": ("2007/08", [("Westley Marquette", "Curepipe Starlight SC")], 14, "mauri08"),
    "2008–09": ("2008/09", [("Tony François", "AS Rivière du Rempart")], 17, "mauri09"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==Multiple hat-tricks==")]
    wiki: dict[str, int] = {}
    for bloco in t.split("\n|-")[1:]:
        # "|'''1992–93'''" (ou "|rowspan=3|'''2002'''") e, nas linhas de baixo, jogador, clube e gols ("|rowspan=3|18")
        cel = [_limpa(c) for c in _celulas(bloco.split("\n|}")[0])]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:[–-]\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
            wiki[cel[0].replace("-", "–")] = int(cel[3])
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
