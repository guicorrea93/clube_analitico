"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/lbr-1/wikipedia/en_<temporada>.txt: os
de 2013/14, 2016, 2021/22, 2022/23 e 2023/24 trazem a tabela; os anteriores são esboços de uma linha). A lista de
campeões vem do artigo da liga em inglês ("LFA First Division", seção "Previous champions", tabela "Years |
Champions"): 2ª fonte do campeão. Os artilheiros com duas fontes vêm da lista "Top goalscorers" do mesmo artigo e da
página da RSSSF da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from baixar_wikipedia import ROTULO_WIKI, arquivo  # noqa: E402
from wikipedia import casar_temporadas, lista_campeoes  # noqa: E402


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
    """Tabelas do artigo em inglês da temporada."""
    arq = arquivo(temporada, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous champions" do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). O "2012–13" é a
    "2013" da RSSSF (ROTULO_WIKI); os anos sem campeão ("Not held", "Not finished") ficam de fora."""
    from edicoes import EDICOES
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    lista = [(ROTULO_WIKI.get(rot, rot), camp, vice) for rot, camp, vice in
             lista_campeoes(arq.read_text(encoding="utf-8"), "Previous champions") if camp]
    fixo = {"2013": "2013"}
    return casar_temporadas(lista, [e.temporada for e in EDICOES], fixo)


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Ficam de fora 1993 (RSSSF:
# Anthony Papie Sumo, Invincible Eleven, 22; a Wikipédia: "Mariconino", LISCR, 23), 2002 (só a RSSSF: Hoff Fannoh, LISCR,
# 15) e os que só a Wikipédia tem (2011–12, 2012–13, 2021–22, 2022–23 e 2023–24)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2018": ("2018", [("Trokon Myers", "Barrack Young Controllers")], 9, "liber2018"),
    "2020–21": ("2020/21", [("Augustine Otu", "Watanga FC")], 22, "liber2021"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==See also==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # "|'''2018'''" numa linha e, nas de baixo, "|{{flagicon|LBR}} ||Trokon Myers", "|BYC", "|9" (ou tudo numa linha só
        # separado por "||")
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:–\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[-1]):
            wiki[cel[0]] = int(cel[-1])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(campeoes())
    print(artilheiros())
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
