"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/rwa-1/wikipedia/en_<temporada>.txt). A
lista de campeões vem do artigo da liga em francês ("Championnat du Rwanda de football", tabela "Palmarès": o ano é o do
fim da temporada); o 1989/90, que o fr dá como "non disputé", vem da lista "Previous champions" do artigo em inglês
("Rwanda Premier League", o "1990"): 2ª fonte do campeão. Os artilheiros com duas fontes vêm da lista "Top
goalscorers" do artigo em inglês e da página da RSSSF da temporada.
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
    """Tabelas do artigo em inglês da temporada (não há artigos de temporada nas outras línguas)."""
    for lingua in ("en",):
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


# lista de campeões do artigo da liga em francês ("Championnat du Rwanda de football", seção "Palmarès", tabela "Année |
# Champion"): uma linha por temporada ("|[[Championnat du Rwanda de football 1969|1969]]" e "|[[Kiyovu Sports
# Association|Kiyovu Sports]] (1)"); o rótulo é o ano do fim ("1983" é a 1983, "2007" a 2006/07, "1994-1995" a 1994/95);
# "Champion inconnu" e as linhas de "colspan" (anos sem campeão) ficam de fora.


def _por_ano_fim(rot: str) -> str | None:
    from edicoes import EDICOES
    if (m := re.fullmatch(r"(\d{4})[-–](\d{4})", rot)):
        rot = f"{m.group(1)}/{m.group(2)[-2:]}"
        return rot if rot in {e.temporada for e in EDICOES} else None
    if not re.fullmatch(r"\d{4}", rot):
        return None
    return next((e.temporada for e in EDICOES if e.ano_fim == int(rot)), None)


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em francês (temporada -> (campeão, "")); a temporada que ela não tem, pela
    lista do artigo em inglês (só o 1989/90, o "1990" do en). O importar confere com o campeão da RSSSF."""
    from baixar_wikipedia import ROTULO_WIKI
    from edicoes import EDICOES
    saida: dict[str, tuple[str, str]] = {}
    arq = arquivo("liga", "fr")
    if arq.exists():
        t = arq.read_text(encoding="utf-8")
        t = t[t.index("== Palmarès =="):t.index("== Bilan ==")]
        for r in t.split("\n|-")[1:]:
            cel = [_limpa(c) for c in r.split("\n|")[1:]]
            cel = [c for c in cel if c]
            if len(cel) < 2 or re.search(r"(?i)inconnu|non disput", " ".join(cel)):
                continue
            temp = _por_ano_fim(cel[0])
            if temp:
                saida[temp] = (re.sub(r"\s*\(\d+\)\s*$", "", cel[1]).strip(), "")
    arq = arquivo("liga", "en")
    temporadas = {e.temporada for e in EDICOES}
    if arq.exists():
        t = arq.read_text(encoding="utf-8")
        t = t[t.index("==Previous champions=="):t.index("==Performances==")]
        # "*1990 : [[S.C. Kiyovu Sports|Kiyovu Sports]] (Kigali)", "*[[2011–12 Rwanda National Football League|2011–12]] :
        # [[...|APR]] (Kigali)"
        for rot, nome in re.findall(r"^\*\s*(?:\[\[[^\]|]*\|)?(\d{4}(?:[–-]\d{2})?)(?:\]\])?\s*:\s*(.+)$", t, re.M):
            temp = ROTULO_WIKI.get(rot) or (f"{rot[:4]}/{rot[-2:]}" if len(rot) > 4 else rot)
            nome = re.sub(r"\s*\([^)]*\)\s*$", "", _limpa(nome)).strip()
            if temp in temporadas and temp not in saida and not re.search(r"(?i)unknown|no championship", nome):
                saida[temp] = (nome, "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Top Scorers" / "Topscorer(s)" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Ficam de fora
# 2001 (os dois: Luleuti Kyayuna, 9, mas a RSSSF diz "with about 3 matches for APR left") e 2008/09 (os dois: Jean
# Lomami, 12, mas a RSSSF é a contagem de 9 de fevereiro, no meio da temporada); os de 2010/11, 2011/12, 2014/15,
# 2019/20, 2022/23 e 2023/24 só estão na Wikipédia, e os de 2015/16 só na RSSSF. Em 2004 a RSSSF não dá o clube do
# Olivier Karekezi (o APR pela Wikipédia e pela página de 2003); em 2006/07 a RSSSF escreve "Bogota Labama" (a página de
# 2007/08: "Bokota Labama"), a Wikipédia "Labama Bokota"
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2003": ("2003", [("Milly", "APR FC")], 12, "rwan03"),
    "2004": ("2004", [("Abed Mulenda", "Rayon Sports"), ("Olivier Karekezi", "APR FC")], 14, "rwan04"),
    "2005": ("2005", [("Jimmy Gatete", "APR FC")], 13, "rwan05"),
    "2006": ("2006", [("André Lomami", "APR FC")], 13, "rwan06"),
    "2006–07": ("2006/07", [("Labama Bokota", "Rayon Sports")], 14, "rwan07"),
    "2016–17": ("2016/17", [("Dany Usengimana", "Police FC (Ruanda)")], 19, "rwan2017"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==References==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # o ano em negrito numa linha ("|'''2006–07'''", "|rowspan=2|'''2004'''"), e na de baixo "|align=left|
        # {{flagicon|COD}} [[Labama Bokota]] || Rayon Sports || 14" (jogador, clube, gols)
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + re.sub(r"align=left\|", "", bloco).strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:–\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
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
