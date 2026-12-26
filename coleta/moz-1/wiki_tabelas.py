"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/moz-1/wikipedia/en_<temporada>.txt; sem ele, o
pt_<temporada>.txt, em português). A lista de campeões (e vices) vem do artigo da liga em português ("Campeonato
Moçambicano de Futebol", tabela "Edição | Campeão | Vice-campeão"): 2ª fonte do campeão. Os artilheiros com duas
fontes vêm da lista "Top goalscorers" do artigo em inglês ("Moçambola") e da página da RSSSF da temporada (ou da lista
de artilheiros da RSSSF, moztops.html); em 2013 e 2021, com outra 2ª fonte (ARTILHEIROS_OUTRAS).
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


# lista de campeões do artigo da liga em português ("Campeonato Moçambicano de Futebol", seção "Depois da independência",
# tabela "Edição | Campeão | Vice-campeão"): uma linha por temporada ("| [[Campeonato Moçambicano de Futebol de
# 1976|1976]]", "| [[...|Textáfrica do Chimoio]]", "| [[...|Desportivo de Maputo]]"); "não realizado" em 1975 e 2020 e a
# nota da mini-liga não oficial de 1998 ficam de fora. Os rótulos são as temporadas do pacote ("1998-1999" é a 1998/99).


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em português: temporada -> (campeão, vice). Os anos sem campeão (e a mini-liga
    de 1998) ficam de fora. O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", "pt")
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("=== Depois da independência ==="):t.index("== Títulos por clube ==")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(re.sub(r"\{\{nota de rodapé\|.*?\}\}", "", c)) for c in r.split("\n|")[1:]]
        cel = [re.sub(r"^\|", "", c).strip() for c in cel if c.strip()]
        if len(cel) < 2 or re.search(r"(?i)não realizad|cancelad", " ".join(cel[1:])):
            continue
        rot = re.sub(r"^(\d{4})[-–]\d{2}(\d{2})$", r"\1/\2", cel[0])
        if rot in temporadas:
            saida[rot] = (cel[1], cel[2] if len(cel) > 2 else "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" / "Top scorer" da página da RSSSF da temporada (ou a lista de artilheiros da RSSSF, moztops.html),
# com o mesmo jogador, clube e gols. Ficam de fora 2004 (sem os gols nas duas), 2010 (a Wikipédia e a moztops: Jerry
# Sitoe, 16, os números de 2009; confiança baixa na pesquisa de 25/12), 2012 (os mesmos 9 gols, mas o Sonito no
# Ferroviário de Maputo pela RSSSF e na Liga Desportiva pela Wikipédia) e 2022 (RSSSF: Isac de Carvalho, 12; a
# Wikipédia: Lau King e Isac, 9; O País 11, Record 10); os artilheiros de 1982 a 1990 e de 2026 só estão na RSSSF. 2013 e
# 2021 entram com outra 2ª fonte (ARTILHEIROS_OUTRAS)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2002": ("2002", [("Genito", "Maxaquene")], 11, "moz02"),
    "2005": ("2005", [("Maurício Pequenino", "Desportivo de Maputo")], 14, "moz05"),
    "2006": ("2006", [("Maurício Pequenino", "Desportivo de Maputo")], 11, "moz06"),
    "2007": ("2007", [("Tó", "Costa do Sol")], 16, "moz07"),
    "2008": ("2008", [("Luís", "Ferroviário de Maputo")], 15, "moz08"),
    # (a página da temporada não dá artilheiro: a lista de artilheiros da RSSSF, "2009 - Jerry Sitoe  Ferroviário de
    # Maputo  16"; pesquisa de 25/12)
    "2009": ("2009", [("Jerry Sitoe", "Ferroviário de Maputo")], 16, "moztops"),
    "2011": ("2011", [("Betinho", "Maxaquene")], 15, "moz2011"),
    "2014": ("2014", [("Isac de Carvalho", "Maxaquene")], 13, "moz2014"),
    "2016": ("2016", [("Luís Miquissone", "UD Songo")], 15, "moz2016"),
    "2017": ("2017", [("Telinho", "Liga Desportiva de Maputo")], 17, "moz2017"),
    "2018": ("2018", [("Telinho", "Liga Desportiva de Maputo")], 11, "moz2018"),
    "2019": ("2019", [("Bienvenu Eva Nga", "Costa do Sol")], 24, "moz2019"),
    "2023": ("2023", [("Dayo António", "UD Songo")], 12, "moz2023"),
    "2024": ("2024", [("Kadre", "Black Bulls")], 14, "moz2024"),
    "2025": ("2025", [("Luís Miquissone", "UD Songo")], 15, "moz2025"),
}
# artilheiros com duas fontes em que a 2ª não é a lista da Wikipédia en da liga (pesquisa de 25/12): temporada ->
# [(jogador, clube, gols, fonte)]
ARTILHEIROS_OUTRAS: dict[str, list[tuple[str, str, int, str]]] = {
    # moztops: "2013 - Sonito  ex Liga Muçulmana  18"; Jornal Domingo ("Treinadores escolheram Rúben como melhor de 2013"):
    # "Sonito revalidou o título de melhor marcador do Moçambola, desta vez abanando as redes adversárias por 18 vezes
    # em 25 encontros. O dianteiro da Liga Muçulmana..." (a Wikipédia en não tem 2013)
    "2013": [("Sonito", "Liga Desportiva de Maputo", 18, "RSSSF (moztops) e Jornal Domingo")],
    # moz2021: "Topscorer: 17 Ejaita (Black Bulls)"; moztops: "2021 - Ejaita Ifoni  Black Bulls  17"; o artigo do
    # jogador na Wikipédia en: "top scorer in the 2020–21 Moçambola, with seventeen goals in fourteen games" (a lista do
    # artigo da liga dá 15)
    "2021": [("Ejaita Ifoni", "Black Bulls", 17, "RSSSF (moz2021) e Wikipédia (en, artigo do jogador)")],
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Top goalscorers =="):t.index("===Multiple hat-tricks===")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # o ano em negrito numa linha, e na de baixo "|align=left|{{flagicon|MOZ}} [[Eugenio Fernando Bila|Genito]] ||
        # [[...|CD Maxaquene]] || 11" (jogador, clube, gols)
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + re.sub(r"align=left\|", "", bloco).strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:–\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
            wiki[cel[0]] = int(cel[3])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    for temp, lista in ARTILHEIROS_OUTRAS.items():
        assert temp not in saida, temp
        saida[temp] = list(lista)
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
