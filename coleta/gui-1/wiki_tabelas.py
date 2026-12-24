"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/gui-1/wikipedia/en_<temporada>.txt). A
lista de campeões vem do artigo da liga (2ª fonte do campeão).

É a terceira fonte quando a tabela da RSSSF e a soma dos jogos não fecham: os artigos dos anos antigos tiram a tabela do
site do Dr. Tarek Said (drtareksaid.net), um dos autores das páginas da RSSSF, em versão mais nova. Lê dois formatos:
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
    arq = arquivo(temporada)
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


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


# lista de campeões do artigo da liga ("Guinée Championnat National", seção "Champions"): um item por ano ("* 1965:
# [[AS Kaloum Star]] (1)", "* 1997: ''Not held''"): 2ª fonte do campeão
_LISTA = ("liga", r"Champions")
# rótulo da Wikipédia -> temporada do pacote, quando as regras de wikipedia.casar_temporadas não bastam: a lista põe o
# "1967" e o "1968" nas temporadas 1967/68 e 1968/69 da RSSSF, e chama de "2006–07" e "2007–08" os campeonatos de 2007 e
# 2008 (ano civil). O "1969" e os de 1973 a 1977 da lista não têm edição na RSSSF (ficam de fora; nota na edição)
TEMPORADA_WIKI: dict[str, str] = {"1967": "1967/68", "1968": "1968/69", "2006–07": "2007", "2007–08": "2008"}


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga na Wikipédia em inglês (Guinée Championnat National): temporada -> (campeão,
    "") (a lista não dá o vice). Os anos "Not held" ficam de fora. O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    from wikipedia import casar_temporadas
    arq = arquivo(_LISTA[0])
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Champions=="):]
    t = t[:t.index("\n==", 5)]
    lista = []
    for l in t.splitlines():
        m = re.match(r"^\*\s*(?:\[\[[^\]|]*\|)?(\d{4}(?:–\d{2})?)\]?\]?:\s*(.*)$", l)
        if not m or "Not held" in m.group(2):
            continue
        nome = _limpa(re.sub(r"\s*\(\d+\)\s*(<ref.*)?$", "", m.group(2)))
        lista.append((m.group(1), nome, ""))
    return casar_temporadas(lista, [e.temporada for e in EDICOES], TEMPORADA_WIKI)


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada (o nome e o clube como a RSSSF). Os outros anos da lista da
# Wikipédia (2014/15, 2016/17, 2018/19, 2020/21, 2021/22, 2022/23) não têm artilheiro na página da RSSSF: ficam de fora,
# menos os que a Wikipédia fr confere (ARTILHEIROS_WIKI)
ARTILHEIROS_2: dict[str, tuple[str, str, str, int, str]] = {
    # rótulo da Wikipédia: (temporada, jogador, clube, gols, página da RSSSF)
    "2007": ("2007", 'Abdoul Karim "Domingo" Keita', "AS Kaloum Star", 18, "guinea07"),
    "2010–11": ("2010/11", "Ousmane Barry", "Horoya AC", 17, "guinea2011"),
    "2013–14": ("2013/14", "Oscar Tahi Georges", "Atlético Coléah", 11, "guinea2014"),
    "2015–16": ("2015/16", "Aboubacar Kilé Bangoura", "Horoya AC", 11, "guinea2016"),
    "2017–18": ("2017/18", "Ibrahima Sory Oularé", "Wakriya AC", 13, "guinea2018"),
}
# (GUI1-015, D-75) anos sem artilheiro na RSSSF em que a lista da Wikipédia en e a infobox da fr de cada temporada
# ("meilleur buteur") se conferem (jogador e gols; o clube é o da en); 2018/19 diverge (en Yakhouba Gnagna Barry 17, fr
# Yacouba Barry 16) e fica fora. Ressalva: as duas Wikipédias podem copiar uma da outra
ARTILHEIROS_WIKI: dict[str, tuple[str, str, str, int]] = {
    "2014–15": ("2014/15", "Aboubacar Kilé Bangoura", "Soumba FC", 13),
    "2016–17": ("2016/17", "Momo Yansané", "Hafia FC", 14),
    "2020–21": ("2020/21", "Elhadj Bah", "CI Kamsar", 21),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo(_LISTA[0])
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):]
    t = t[:t.index("\n|}")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [c.strip() for c in bloco.strip().split("\n|") if c.strip()]
        cel = [re.sub(r"^\|", "", c).strip() for c in cel]
        if len(cel) >= 4 and (m := re.search(r"(\d{4}(?:–\d{2})?)", cel[0])):
            wiki[m.group(1)] = int(cel[-1])
    saida: dict[str, list] = {}
    for rot, (temp, jog, clu, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)")]
    for rot, (temp, jog, clu, gols) in ARTILHEIROS_WIKI.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, "Wikipédia (en) e Wikipédia (fr)")]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
