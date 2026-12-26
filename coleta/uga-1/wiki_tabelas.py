"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/uga-1/wikipedia/en_<temporada>.txt; sem ele, o
fr_<temporada>.txt, em francês). A lista de campeões vem do palmarès do artigo da liga em francês ("Championnat
d'Ouganda de football", uma linha por temporada; o artigo em inglês só dá os títulos por clube): 2ª fonte do campeão.

É a terceira fonte quando a tabela da RSSSF e a soma dos jogos não fecham. Lê dois formatos:
- wikitable com uma célula por linha ("|{{center|22}}"), dos anos antigos;
- o modelo "Sports table" (win_XXX=, draw_XXX=, ...), dos anos recentes.

Uso como biblioteca: tabelas(temporada) -> [[{nome, j, v, e, d, gp, gc, pts}]] (uma lista por tabela do artigo)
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
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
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


# lista de campeões do artigo da liga em francês ("Championnat d'Ouganda de football", seção "Palmarès", tabela "Année |
# Champion"): uma linha por temporada, nas duas linhas da tabela ("|[[Championnat d'Ouganda de football 1968-1969|1968-1969]]"
# e "|[[Maroons Football Club|Prisons FC]] (1)"); "''Championnat non disputé''" em 1972 e 1973. Os rótulos são as
# temporadas do pacote ("1968-1969" é a 1968/69, "2002-2003" a 2002/03).


def campeoes() -> dict[str, tuple[str, str]]:
    """Palmarès do artigo da liga na Wikipédia em francês: temporada -> (campeão, "") (a lista não dá o vice). Os anos
    sem campeão ficam de fora. O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", "fr")
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Palmarès =="):]
    t = t[:t.index("\n|}")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in r.strip().split("\n|") if c.strip()]
        cel = [re.sub(r"^\|", "", c).strip() for c in cel]
        if len(cel) < 2 or re.search(r"(?i)non disputé|annulé", cel[1]):
            continue
        rot = re.sub(r"^(\d{4})-\d{2}(\d{2})$", r"\1/\2", cel[0])
        if rot in temporadas:
            saida[rot] = (re.sub(r"\s*\(\d+\)\s*$", "", cel[1]), "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top scorers" do artigo da liga na Wikipédia en
# e o "Topscorer(s)" / "Leading scorer" da página da RSSSF da temporada, com os mesmos gols. A Wikipédia não confirma
# 2001 (RSSSF: Hassan Mubiru 27; a Wikipédia: 24), 2004 (RSSSF, de 11 de outubro: David Kiwanuka e Robert Ssentongo, 10;
# a Wikipédia: Osborn Mundia, 13) e 2007/08 (os mesmos 15 gols, mas o Bruno Olobo no Simba pela RSSSF e no Police pela
# Wikipédia): esses três entram com a 2ª fonte do Kawowo (ARTILHEIROS_KAWOWO, abaixo); os outros anos da Wikipédia não têm artilheiro na página da RSSSF (e os de 1968/69 a 1997 não têm página de temporada)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "1998": ("1998", [("Charles Kayemba", "SC Villa")], 18, "oeg98"),
    "1999": ("1999", [("Andrew Mukasa", "SC Villa")], 45, "oeg99"),
    "2002": ("2002", [("Hassan Mubiru", "Express")], 22, "oeg02"),
    "2002–03": ("2002/03", [("Hassan Mubiru", "Express")], 16, "oeg03"),
    "2005": ("2005", [("Martin Muwanga", "Police"), ("Geoffrey Sserunkuma", "KCC")], 8, "oeg05"),
    "2006": ("2006", [("Dan Walusimbi", "Police")], 15, "oeg06"),
}
# os três anos que a Wikipédia não confirma (acima), com a 2ª fonte na lista de artilheiros da liga do Kawowo ("The legends:
# Uganda Super League top scorers since league inception", 16/04/2012; cópia do Internet Archive:
# https://web.archive.org/web/20131202235558/http://www.kawowo.com/index.php/football/item/13388-the-legends-uganda-super-
# league-top-scorers-since-league-inception.html), com os mesmos jogadores, clubes e gols da página da RSSSF
ARTILHEIROS_KAWOWO: dict[str, tuple[list[tuple[str, str]], int, str]] = {
    # temporada: ([(jogador, clube)], gols, página da RSSSF)
    "2001": ([("Hassan Mubiru", "Express")], 27, "oeg01"),
    "2004": ([("David Kiwanuka", "URA"), ("Robert Ssentongo", "Simba")], 10, "oeg04"),
    "2007/08": ([("Bruno Olobo", "Simba"), ("Brian Omwony", "KCC")], 15, "oeg08"),
}
FONTE_KAWOWO = "Kawowo, 16/04/2012, cópia do Internet Archive"


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols), e
    os de ARTILHEIROS_KAWOWO (RSSSF e Kawowo): temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o
    artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top scorers=="):t.index("==Multiple hat-tricks==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # "|[[1969 Uganda National First Division League|1969]]\n| [[Ali Kitonsa]]<ref>...</ref> || [[Express FC|Express]]
        # || 36" (ano em negrito, jogadores, clubes, gols; os empatados na mesma célula, com "<br>")
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + re.sub(r"^\s*align=left", "", bloco).strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:–\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
            wiki[cel[0]] = int(cel[3])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    for temp, (jogs, gols, pag) in ARTILHEIROS_KAWOWO.items():
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e {FONTE_KAWOWO}") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
