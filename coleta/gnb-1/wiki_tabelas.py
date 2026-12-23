"""Wikipédia do campeonato da Guiné-Bissau (data/coleta/gnb-1/wikipedia/): a lista de campeões do artigo da liga em
inglês ("Campeonato Nacional da Guiné-Bissau", seção "Previous champions"; 2ª fonte do campeão), as tabelas finais dos
artigos de temporada em inglês (2003/04, 2004/05, 2005/06, 2017/18 e 2018/19; 3ª fonte da tabela) e os artilheiros com
duas fontes (a lista "Top goalscorers" do artigo em inglês e a página da RSSSF da temporada).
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
    """Tabelas do artigo em inglês da temporada (2003/04, 2004/05, 2005/06, 2017/18 e 2018/19)."""
    arq = arquivo(temporada, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous champions" do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). Uma linha por
    temporada ("*1975 : [[CF Os Balantas]] (Mansôa)", "*[[2003–04 First Division (Guinea-Bissau)|2003–04]] : [[Sporting
    Clube de Bissau]] (Bissau)"); "title not given", "no championship", "no competition" e "abandoned" ficam de fora. Os
    rótulos vão para as temporadas do pacote (baixar_wikipedia.temporada: "1975" é a 1974/75). A lista troca 1978 e 1979
    em relação à RSSSF (dá o "1978" ao Benfica e o "1979" como "title not given"). O importar confere com o campeão da
    RSSSF."""
    from baixar_wikipedia import temporada
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous champions=="):t.index("==Performance By Club==")]
    saida: dict[str, tuple[str, str]] = {}
    for l in t.split("\n"):
        m = re.match(r"^\*\s*(.*?)\s+:\s+(.*)$", l)
        if not m:
            continue
        rot, camp = _limpa(m.group(1)), _limpa(re.sub(r"<ref.*", "", m.group(2)))
        if not camp or re.search(r"(?i)not given|no championship|no competition|abandoned", camp):
            continue
        tp = temporada(rot)
        if tp:
            saida[tp] = (re.sub(r"\s*\([^)]*\)\s*$", "", camp).strip(), "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer" / "Top scorers" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Ficam de fora
# 2002 (os 9 gols do Amadú e do Apatchi, mas a RSSSF os dá em 12/05, antes da última rodada), 2004/05 (só a
# Wikipédia), 2006/07 (os 9 gols do Mamadi Danfa Baba, mas a RSSSF os dá depois da 17ª rodada, de
# 22), 2009/10 (sem os gols), 2018/19 (a Wikipédia dá o Madjer, 14, e também o Toni da Silva e o Ibraima Conte, 11; a
# RSSSF não dá artilheiro), 2020/21 (o Dinis Djadjo, 15, no Sporting pela RSSSF e no Benfica pela Wikipédia) e 2023/24 a
# 2025/26 (só a RSSSF)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2002–03": ("2002/03", [("Amadú Baldé", "Sporting da Guiné-Bissau")], 25, "gbis03"),
    "2007–08": ("2007/08", [("Alberto Có \"Stromberg\"", "Benfica de Bissau")], 22, "gbis08"),
    "2015": ("2015", [("Sumaila Djassi", "Benfica de Bissau")], 27, "gbis2015"),
    "2021–22": ("2021/22", [("John Charles Mendy", "Sporting da Guiné-Bissau")], 18, "gbis2022"),
    "2022–23": ("2022/23", [("Albino Sinho da Silva", "FC Cuntum")], 20, "gbis2023"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==See also==")]
    wiki: dict[str, int] = {}
    for bloco in t.split("\n|-")[1:]:
        # "|'''2002–03'''" e, na mesma linha ou nas de baixo, a bandeira, o jogador, o clube e os gols
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + bloco.strip())]
        cel = [re.sub(r"^rowspan=\d+\|", "", c).strip() for c in cel if c]
        rot = next((c for c in cel if re.fullmatch(r"\d{4}(?:–\d{2})?", c)), None)
        gols = [c for c in cel if re.fullmatch(r"\d{1,2}", c)]
        if rot and gols and rot not in wiki:
            wiki[rot] = int(gols[-1])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    print(campeoes())
    print(artilheiros())
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])


