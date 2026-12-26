"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/bfa-1/wikipedia/en_<temporada>.txt; sem tabela nele,
o fr_<temporada>.txt, em francês, com o modelo "Foot classement"). A lista de campeões vem do artigo da liga em inglês
("Ligue 1 (Burkina Faso)", seção "Previous winners": 2ª fonte do campeão) e o palmarès do artigo em francês
("Championnat du Burkina Faso de football", tabela "Année | Champion": 3ª fonte). Os artilheiros com duas fontes vêm do
"Topscorer(s)" da página da RSSSF da temporada e do "meilleur buteur" da caixa do artigo fr da temporada (e, na 2003/04,
da decisão do Guilherme de 26/12/2026, com o national-football-teams).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada_wiki


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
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


def _foot_classement(t: str) -> list[list[dict]]:
    """Modelo francês: "{{Foot classement |1|[[Étoile Filante de Ouagadougou]] |64|30|19|7|4|35|12|...}}" (posição, clube,
    pontos, jogos, vitórias, empates, derrotas, gols pró, gols contra), um bloco por "Foot classement début"."""
    saida = []
    for bloco in re.split(r"\{\{\s*Foot classement début", t)[1:]:
        linhas = []
        for m in re.finditer(r"\{\{\s*Foot classement\s*\|\s*\d+\s*\|(.*?)\|\s*(-?\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)"
                             r"\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", bloco):
            pts, j, v, e, d, gp, gc = (int(x) for x in m.groups()[1:])
            if v + e + d != j:
                continue
            linhas.append({"nome": _limpa(m.group(1)), "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _wikitable(t) + _foot_classement(t)):
            return tbs
    return []


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous winners" do artigo da liga na Wikipédia en ("*[[1961 Burkinabé Premier League|1961]]: [[ASF Bobo
    Dioulasso|ASF Bobo]]"): temporada -> (campeão, ""). O "1981–82: No competition" e o "Cancelled" da 2019/20 ficam de
    fora. O importar confere com o campeão da RSSSF."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8").replace("&ndash;", "–")
    t = t[t.index("==Previous winners=="):t.index("{{div col end}}")]
    saida: dict[str, tuple[str, str]] = {}
    for l in t.split("\n"):
        m = re.match(r"^\*\s*\[\[[^\]|]*\|([^\]]+)\]\]\s*:\s*(.*)$", l)
        if not m or re.search(r"(?i)cancel|no competition", m.group(2)):
            continue
        rot = temporada_wiki(m.group(1), "en")
        if rot:
            saida[rot] = (_limpa(re.sub(r"\s*\(.*$", "", m.group(2))), "")
    return saida


def campeoes_fr() -> dict[str, str]:
    """Palmarès do artigo da liga na Wikipédia fr ("|1961" / "|[[...|ASF Bobo]] (1)", pelo ano do fim): temporada ->
    campeão. "Championnat non disputé" (1981, 1982) e "Championnat annulé" (2020) ficam de fora."""
    arq = arquivo("liga", "fr")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Palmarès =="):t.index("== Bilan par club ==")]
    saida: dict[str, str] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in r.split("\n|")[1:]]
        cel = [c for c in cel if c]
        if len(cel) < 2 or re.search(r"(?i)non disput|annul", cel[1]):
            continue
        rot = temporada_wiki(cel[0], "fr")
        if rot:
            saida[rot] = re.sub(r"\s*\(\d+\)\s*$", "", cel[1]).strip()
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): o "Topscorer(s)" da página da RSSSF da temporada e o
# "meilleur buteur" da caixa do artigo fr da temporada, com o mesmo jogador e os mesmos gols (o clube é o da RSSSF; a
# grafia do nome, a da RSSSF). Ficam de fora 2002 (sem os gols nas duas) e os anos com uma fonte só (1991/92, 1998/99,
# 2013/14, 2014/15, 2020/21 e 2021/22; os artigos en da temporada citam a própria RSSSF). A 2003/04 vem de
# ARTILHEIROS_DECIDIDOS. Pista (pesquisa de fontes de 25/12/2026): a lista burkftops.html da RSSSF traz os artilheiros
# de 13 anos que o pacote não tem, mas só ela (uma fonte): não entram (COD1-009)
ARTILHEIROS_2: dict[str, tuple[list[tuple[str, str]], int, str, str]] = {
    # temporada: ([(jogador, clube)], gols, página da RSSSF, nome na Wikipédia fr)
    "2002/03": ([("Dominique Nayaga", "US Ouagadougou")], 19, "burkf03", "Dominique Nayaga"),
    "2004/05": ([("Wilfried Dah", "US Forces Armées")], 13, "burkf05", "Hugues-Wilfried Dah"),
    "2005/06": ([("Moctar Ouédraogo", "US Forces Armées")], 15, "burkf06", "Moctar Ouédraogo"),
    "2007/08": ([("Abdramane Diarra", "Étoile Filante de Ouagadougou")], 16, "burkf08", "Abderrahmane Diarra"),
    "2008/09": ([("Ocansey Mandela", "ASFA-Yennenga"), ("Eric Soulama", "Étoile Filante de Ouagadougou")], 13, "burkf09",
                "Ocansey Mandela"),
    "2016/17": ([("Salam Kagambeha", "US Forces Armées")], 12, "burkf2017", "Salam Kagambeha"),
    "2017/18": ([("Cheick Djibril Ouattara", "ASF Bobo-Dioulasso")], 15, "burkf2018", "Cheikh Djibril Ouattara"),
}
# 2003/04 (decisão do Guilherme, 26/12/2026): os dois artilheiros da RSSSF (burkf04 e burkftops:"Hyacinthe
# Hermann P. Ouédraogo (USO) and Mamadou Kanté (ASFA-Y) 13 goals"). A 2ª fonte (national-football-teams, pesquisa de
# fontes de 25/12/2026) confirma o Ouédraogo, do US Ouagadougou, e os 13 gols; o Kanté, com 13, está também na caixa do
# artigo fr da temporada (que dá o Jonathan Pitroipa no lugar do Ouédraogo)
ARTILHEIROS_DECIDIDOS: dict[str, list[tuple[str, str, int, str]]] = {
    # temporada: [(jogador, clube, gols, fonte)]
    "2003/04": [("Hyacinthe Hermann P. Ouédraogo", "US Ouagadougou", 13, "RSSSF (burkf04) e national-football-teams"),
                ("Mamadou Kanté", "ASFA-Yennenga", 13, "RSSSF (burkf04) e Wikipédia (fr)")],
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a caixa do artigo fr da temporada (mesmo nome e mesmos
    gols), e os de ARTILHEIROS_DECIDIDOS: temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, nenhum (os gols
    com autor são poucos)."""
    saida: dict[str, list] = {}
    for temp, (jogs, gols, pag, nome_fr) in ARTILHEIROS_2.items():
        arq = arquivo(temp, "fr")
        caixa = re.search(r"\|\s*meilleur buteur\s*=(.*)", arq.read_text(encoding="utf-8")) if arq.exists() else None
        txt = _limpa(caixa.group(1)) if caixa else ""
        assert nome_fr in txt and f"({gols})" in txt, (temp, txt)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (fr)") for jog, clu in jogs]
    for temp, jogs in ARTILHEIROS_DECIDIDOS.items():
        assert temp not in saida, temp
        saida[temp] = list(jogs)
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
