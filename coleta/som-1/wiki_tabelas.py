"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/som-1/wikipedia/en_<temporada>.txt; sem tabela
nele, o fr_<temporada>.txt, em francês, com o modelo "Foot classement"). A lista de campeões vem do artigo da liga em
inglês ("Somali First Division", tabela "Previous winners", que cita a RSSSF): 2ª fonte do campeão. A lista "Top
goalscorers" do artigo em inglês só tem 2023/24 e 2024/25, e as páginas da RSSSF não dão o artilheiro final de nenhuma
edição: sem duas fontes (COD1-009), o pacote não tem artilheiros.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _foot_classement(t: str) -> list[list[dict]]:
    """Modelo francês: "{{Foot classement| 1|[[Elman Football Club]] |31|14|10|1|3|33|10|...}}" (posição, clube, pontos,
    jogos, vitórias, empates, derrotas, gols pró, gols contra); um bloco por "Foot classement début"."""
    saida = []
    for bloco in re.split(r"\{\{Foot classement début", t)[1:]:
        linhas = []
        for m in re.finditer(r"\{\{Foot classement\|\s*\d+\s*\|(.*?)\|\s*(-?\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
                             r"\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)", bloco.split("{{Foot classement fin")[0]):
            nome = _limpa(re.sub(r"\{\{[^{}]*\}\}", "", m.group(1)))
            pts, j, v, e, d, gp, gc = (int(x) for x in m.groups()[1:])
            if v + e + d == j:
                linhas.append({"nome": nome, "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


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
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês ("Foot classement")."""
    for lingua in ("en", "fr"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _wikitable(t) + _foot_classement(t)):
            return tbs
    return []


# lista de campeões do artigo da liga em inglês ("Somali First Division", seção "Previous winners", tabela "Year |
# Champion", que cita a RSSSF): uma linha por temporada ("|1971–72" e, na de baixo, "|[[Horseed Football Club|Horseed]]
# (1)"); "Not held" (1991-93, 1996-97, 2008) fica de fora. Rótulos: "1975" é a 1975/76 (ROTULO_WIKI); a "2008–09" (o
# Banaadir campeão, sem fonte) não é edição do pacote (decisão 4 do escopo: a RSSSF dá "not known").


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). O importar confere com o campeão da
    RSSSF."""
    from baixar_wikipedia import _temporada
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous winners=="):]
    t = t[:t.index("\n|}")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in r.split("\n|")[1:]]
        cel = [c for c in cel if c]
        if len(cel) < 2 or re.search(r"(?i)not held", " ".join(cel)):
            continue
        rot = _temporada(cel[0].replace("&ndash;", "–"), "en")
        if rot:
            saida[rot] = (re.sub(r"\s*\(\d+\)\s*$", "", cel[1]).strip(), "")
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Sem artilheiros: a lista "Top goalscorers" do artigo em inglês só tem 2023/24 (Adepoju Oluwaseun, Gaadiidka, 22) e
    2024/25 (Abdulqadir Eenow, Mogadishu City Club, 23), e nenhuma página da RSSSF dá o artilheiro final (a de 2004/06 dá
    os artilheiros de 29 de outubro, antes do fim): nenhum ano tem duas fontes (COD1-009)."""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
