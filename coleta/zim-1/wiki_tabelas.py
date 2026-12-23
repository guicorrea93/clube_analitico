"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/zim-1/wikipedia/en_<temporada>.txt; de
2012 a 2026, menos 2014 e 2020): 3ª fonte da tabela. A lista de campeões e vices vem do artigo "List of Zimbabwean
football champions" (en_lista.txt): 2ª fonte do campeão. Os artilheiros com duas fontes vêm da lista "Top
goalscorers" do artigo da liga em inglês ("Zimbabwe Premier Soccer League") e do "Topscorer(s)" da página da RSSSF da
temporada.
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




# lista de campeões ("List of Zimbabwean football champions", seções "Rhodesia National Football League (1962–79)" e
# "Zimbabwe Premier Soccer League (1980–present)", tabela "Season | League champions | League runners-up | Cup
# winners"): uma linha por temporada ("|align=center|1962", "|[[Dynamos F.C.|Dynamos]] (6)", "|Black Aces"); "2020"
# (cancelado) fica de fora. Os rótulos "1998–99" e "2021–22" são as temporadas 1998/99 e 2021/22.


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões da Wikipédia em inglês: temporada -> (campeão, vice). O importar confere com o campeão da
    RSSSF."""
    from baixar_wikipedia import temporada
    arq = arquivo("lista")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Champions=="):t.index("==Total titles won==")]
    saida: dict[str, tuple[str, str]] = {}
    for tab in re.findall(r"\{\|.*?\n\|\}", t, flags=re.S):
        for r in tab.split("\n|-")[1:]:
            # ("<sup>{{dagger}}</sup>": a dobradinha; "{{sort|Dynamos (01)|[[Dynamos F.C.|Dynamos]] (1)}}": a chave de
            # ordenação e o nome)
            r = re.sub(r"<sup>.*?</sup>|\{\{dagger\}\}|\{\{ref label[^{}]*\}\}", "", r)
            r = re.sub(r"\{\{sort\|[^|{}]*\|(.*?)\}\}", r"\1", r)
            cel = [_limpa(c) for c in r.split("\n|")[1:]]
            if len(cel) < 2 or re.search(r"(?i)cancel", " ".join(cel)):
                continue
            rot = temporada(cel[0])
            if not rot:
                continue
            nome = lambda c: re.sub(r"\s*\(\d+\)\s*$", "", c).strip()
            saida[rot] = (nome(cel[1]), nome(cel[2]) if len(cel) > 2 else "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. A RSSSF só dá o artilheiro
# em 1996, 2000, 2003 a 2005 e 2007 (em 2006, só até 22 de agosto). A Wikipédia chama a de 2000 de "1999–2000" (o
# título da página da RSSSF) e dá em "2000" o Thomas Makwasha (Shabanie, 16), que a RSSSF não tem: fica de fora; os de
# 2001, 2002, 2006 e de 2008 em diante só estão na Wikipédia
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "1996": ("1996", [("Alois Bunjira", "CAPS United")], 23, "zimb96"),
    "1999–2000": ("2000", [("Chewe Mulenga", "Railstars")], 24, "zimb00"),
    "2003": ("2003", [("Sageby Sandaka", "AmaZulu")], 17, "zimb03"),
    "2004": ("2004", [("Leonard Tsipa", "CAPS United")], 18, "zimb04"),
    "2005": ("2005", [("Edmore Mufema", "Motor Action")], 17, "zimb05"),
    "2007": ("2007", [("Cuthbert Malajila", "Chapungu")], 15, "zimb07"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("===Top goalscorers==="):t.index("==Sponsorship==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # "|'''1996'''" numa linha e, na de baixo, "| style=..." | {{flagicon|Zimbabwe}} [[Alois Bunjira]] || [[CAPS
        # United F.C.|CAPS United]] || 23" (jogador, clube, gols)
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + re.sub(r"(?:align=left|style=\"[^\"]*\")\s*\|", "",
                                                                      bloco).strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:–\d{2,4})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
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
