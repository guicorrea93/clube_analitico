"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/swz-1/wikipedia/en_<temporada>.txt, "Sports table";
sem ele, o fr_<temporada>.txt, "Foot classement"): 3ª fonte da tabela. A lista de campeões vem do artigo da liga em
inglês ("Premier League of Eswatini", seção "Previous winners", "*1971 : [[Milling Hotspurs]]"): 2ª fonte do campeão;
as listas em francês e em português (campeoes_fr, campeoes_pt) só entram na conferência do relatório. Os artilheiros com
duas fontes vêm da lista "Top goalscorers" do artigo em inglês e da página da RSSSF da temporada (ARTILHEIROS_2) ou da
Wikipédia en e da imprensa de Essuatíni (ARTILHEIROS_IMPRENSA, pesquisa de pendências de fonte de 25/12/2026).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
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
    """"{{Foot classement |1|[[Royal Leopards Football Club|Royal Leopards FC]] |43|22|13|4|5|39|19|...}}" (posição,
    clube, pontos, J, V, N, D, GP, GC), uma tabela por bloco "Foot classement début"."""
    saida = []
    for bloco in re.split(r"\{\{Foot classement début", t)[1:]:
        linhas = []
        for m in re.finditer(r"\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\}\}\s*\n", bloco):
            cels = [c.strip() for c in re.split(r"\|(?![^\[]*\]\])", m.group(2))]
            nums = [int(c) for c in cels[1:9] if re.fullmatch(r"-?\d+", c)]
            if len(nums) < 7:
                continue
            pts, j, v, e, d, gp, gc = nums[:7]
            linhas.append({"nome": _limpa(cels[0]), "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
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


# rótulo das listas da Wikipédia -> temporada do pacote, quando não é o mesmo (en e pt: "1976" é a 1975/76)
ROTULO_LISTA = {"1976": "1975/76", "1975-76": "1975/76"}


def _lista(lingua: str, rx_linha: str) -> dict[str, str]:
    from edicoes import EDICOES
    temporadas = {e.temporada for e in EDICOES}
    arq = arquivo("liga", lingua)
    if not arq.exists():
        return {}
    saida = {}
    for rot, nome in re.findall(rx_linha, arq.read_text(encoding="utf-8").replace("&ndash;", "–"), flags=re.M):
        rot = ROTULO_LISTA.get(rot.strip(), rot.strip())
        if (m := re.fullmatch(r"(\d{4})[–-](\d{2,4})", rot)):
            rot = f"{m.group(1)}/{m.group(2)[-2:]}"
        nome = _limpa(re.sub(r"\(\w+\)\s*$", "", _limpa(nome)))
        if rot in temporadas and nome and not re.search(r"(?i)not known|inconnu|no championship|não houve", nome):
            saida[rot] = nome
    return saida


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous winners" do artigo da liga na Wikipédia em inglês ("*1971 : [[Milling Hotspurs]]", "*1998–99 :
    [[Manzini Wanderers F.C.|Manzini Wanderers]]", "*[[2011–12 Swazi Premier League|2011–12]] : [[...]]"): temporada ->
    (campeão, ""). "not known" (1973) e "no championship" (1998) ficam de fora. O importar confere com a RSSSF."""
    return {t: (c, "") for t, c in _lista("en", r"^\*\s*(?:\[\[[^\]|]*\|)?([\d–-]{4,7})(?:\]\])?\s*:\s*(.+?)\s*$").items()}


def campeoes_fr() -> dict[str, str]:
    """Lista do artigo da liga na Wikipédia em francês ("* 1975-76 : [[Mbabane Highlanders]]"): temporada -> campeão."""
    return _lista("fr", r"^\*\s*(?:\[\[[^\]|]*\|)?([\d–-]{4,7})(?:\]\])?\s*:\s*(.+?)\s*$")


def campeoes_pt() -> dict[str, str]:
    """Tabela do artigo da liga na Wikipédia em português (uma linha por temporada: "|[[1971]]" e, embaixo,
    "|[[Milling Hotspurs]]"; "1976" é a 1975/76): temporada -> campeão. "desconhecido" e "não houve" ficam de fora."""
    from edicoes import EDICOES
    temporadas = {e.temporada for e in EDICOES}
    arq = arquivo("liga", "pt")
    if not arq.exists():
        return {}
    saida = {}
    for r in arq.read_text(encoding="utf-8").replace("&ndash;", "–").split("\n|-"):
        cel = [_limpa(c) for c in r.split("\n|")[1:]]
        cel = [c for c in cel if c]
        if len(cel) < 2 or not re.fullmatch(r"\d{4}(?:[–/-]\d{2,4})?", cel[0]):
            continue
        rot = ROTULO_LISTA.get(cel[0], cel[0])
        if (m := re.fullmatch(r"(\d{4})[–/-](\d{2,4})", rot)):
            rot = f"{m.group(1)}/{m.group(2)[-2:]}"
        if rot in temporadas and not re.search(r"(?i)desconhecido|não houve", cel[1]):
            saida[rot] = cel[1]
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada, com o mesmo jogador, clube e gols (as listas "Topscorer(s)" das
# páginas de 2003/04, 2004/05, 2005/06, 2006/07 e 2017/18 que vêm depois da liga são das divisões de baixo); e os de
# ARTILHEIROS_IMPRENSA. Ficam de fora, com uma fonte só ou duvidosos (pesquisa de 25/12/2026): 2011/12 e 2012/13
# (Nhlanhla Kunene, 17 e 14, só a Wikipédia), 2020/21 (Phiwayinkosi Dlamini, 23), 2022/23 (Felix Badenhorst, 20: só
# resumos do PressReader e a Wikipédia) e 2024/25 (Sabelo Ndzinisa, 18)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2000–01": ("2000/01", [("Fritz Junior Seilbea", "Mbabane Swallows")], 13, "swaz01"),
    "2002–03": ("2002/03", [("Nkola Mkhwanazi", "Manzini Wanderers")], 13, "swaz03"),
    "2003–04": ("2003/04", [("Salebona Jele", "Young Buffaloes")], 11, "swaz04"),
    "2004–05": ("2004/05", [("Mzwandile Mamba", "Mbabane Swallows")], 12, "swaz05"),
    "2005–06": ("2005/06", [("Mzwandile Mamba", "Royal Leopards"), ("Mduduzi Mdluli", "Mbabane Highlanders")], 11,
                "swaz06"),
    "2013–14": ("2013/14", [("Sandile Hlatshwako", "Malanti Chiefs")], 14, "swaz2014"),
}


# artilheiros com duas fontes de fora da RSSSF (pesquisa de pendências de fonte de 25/12/2026): a Wikipédia en (a lista da
# liga ou o artigo da temporada, onde) e a imprensa de Essuatíni, com o mesmo jogador, clube e gols. 2021/22: o artigo da
# temporada e a Africa Press dão 26 ("'Saviola' top scorer, E12 000 richer"); a lista da liga dá 23, sem fonte
ARTILHEIROS_IMPRENSA: dict[str, tuple[list[tuple[str, str]], int, str, str]] = {
    # temporada: ([(jogador, clube)], gols, onde na Wikipédia en ("liga" ou "temporada"), fonte da imprensa)
    "2021/22": ([("Sandile Gamedze", "Young Buffaloes")], 26, "temporada",
                "Africa Press, 14/06/2022 (africa-press.net/eswatini/all-news/saviola-top-scorer-e12-000-richer)"),
    "2023/24": ([("Sabelo Ndzinisa", "Green Mamba")], 20, "liga",
                "Africa Press, 22/05/2024 (africa-press.net/eswatini/all-news/sikhali-guaranteed-e12-000-top-goal-scorer-"
                "prize-money)"),
    "2025/26": ([("Hleliso Gamedze", "Royal Leopards")], 18, "liga",
                "Times of Eswatini (times.co.sz/33592/sports/hleliso-top-goalscorer-earns-e14-000/)"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols), e
    os de ARTILHEIROS_IMPRENSA, conferidos com a lista ou com o artigo da temporada (os gols no texto):
    temporada -> [(jogador, clube, gols, fonte)]."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==Sponsorship")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # "|'''2000–01''' \n|[[Fritz Junior Seilbea]] ||[[Mbabane Swallows F.C.|Mbabane Swallows]] || 13" (temporada,
        # jogador, clube, gols); a linha de 2021-22 põe os gols com "bgcolor=mistyrose|"; a última (2025-26) termina com
        # o "|}" do fim da tabela
        m = re.match(r"\s*\|'''(\d{4}[–-]\d{2})'''", bloco)
        g = re.findall(r"\|\|?\s*(?:bgcolor=\w+\|)?\s*(\d+)\s*$", bloco.strip().removesuffix("|}").strip())
        if m and g:
            wiki[m.group(1).replace("-", "–")] = int(g[-1])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    for temp, (jogs, gols, onde, imprensa) in ARTILHEIROS_IMPRENSA.items():
        if onde == "liga":
            assert wiki.get(f"{temp[:4]}–{temp[-2:]}") == gols, (temp, wiki.get(f"{temp[:4]}–{temp[-2:]}"), gols)
        else:
            art = arquivo(temp)
            txt = art.read_text(encoding="utf-8") if art.exists() else ""
            assert re.search(rf"\({gols} goals\)|scored {gols} goals", txt), (temp, gols)
        saida[temp] = [(jog, clu, gols, f"{imprensa} e Wikipédia (en, {'lista da liga' if onde == 'liga' else 'artigo da temporada'})")
                       for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
