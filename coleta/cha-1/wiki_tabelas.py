"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/cha-1/wikipedia/en_<temporada>.txt; sem ele, o
fr_<temporada>.txt, em francês): 3ª fonte da tabela. As listas de campeões vêm dos artigos da liga: "Chad Premier League"
(en, seção "Previous winners"; 2ª fonte do campeão) e "Championnat du Tchad de football" (fr, seção "Palmarès"; 3ª
fonte). Não há artilheiro com duas fontes (veja ARTILHEIROS_2).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"<!--.*?-->", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
    # atributos da célula antes do "|" ('align="left" style="background-color:#FBCEB1"|', "align=center|")
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "").replace("&nbsp;", " ")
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
    """Tabelas do modelo francês "{{Foot classement|pos|[[Clube]]|pts|J|V|N|D|BP|BC|...}}" (fr 2025-2026). O nome é o
    destino do link quando ele traz a cidade entre parênteses ("Aiglons Football Club (Massakory)"): os dois Aiglons
    aparecem só como "Aiglons FC"."""
    linhas = []
    for m in re.finditer(r"\{\{Foot classement\|(\d+)\|(.*?)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)", t):
        alvo = re.match(r"\s*\[\[([^\]|]*)", m.group(2))
        nome = alvo.group(1) if alvo and "(" in alvo.group(1) else _limpa(m.group(2))
        pts, j, v, e, d, gp, gc = (int(x) for x in m.groups()[2:])
        if v + e + d == j:
            linhas.append({"nome": nome.strip(), "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
    return [linhas] if len(linhas) >= 2 else []


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _wikitable(t) + _foot_classement(t)):
            return tbs
    return []


def _temporada(rot: str) -> str | None:
    """Rótulo da lista -> temporada do pacote: "1961–62" e "1961-1962" -> "1961/62", "1999–2000" -> "1999/00",
    "2009–10" -> "2009/10"; os anos civis ficam ("2005")."""
    rot = _limpa(rot)
    if (m := re.fullmatch(r"(\d{4})\s*[–-]\s*(\d{2}|\d{4})", rot)):
        if len(m.group(2)) == 4 and int(m.group(2)) - int(m.group(1)) > 1:   # "1962–1964": intervalo sem campeão
            return None
        return f"{m.group(1)}/{m.group(2)[-2:]}"
    return rot if re.fullmatch(r"\d{4}", rot) else None


def campeoes(lingua: str = "en") -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga: temporada -> (campeão, ""). en: seção "Previous winners" ("|1961–62 /
    |[[Renaissance FC]] (1)"); fr: seção "Palmarès" ("|1961-1962 / |[[Renaissance Football Club|Renaissance FC]] (1)").
    Os anos sem campeão ("Unknown", "Not held", "Not finished", "Cancelled"; "Inconnu", "Non disputé", "Championnat
    abandonné") ficam de fora. O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", lingua)
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    if lingua == "en":
        t = t[t.index("== Previous winners =="):t.index("=== Performance By Club ===")]
    else:
        t = t[t.index("== Palmarès =="):t.index("== Bilan ==")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in r.split("\n|")[1:]]
        cel = [re.sub(r"^\|", "", c).strip() for c in cel if c.strip() and c.strip() != "}"]
        if len(cel) < 2 or re.search(r"(?i)unknown|not held|not finished|cancelled|inconnu|non disput|abandonn", cel[1]):
            continue
        rot = _temporada(cel[0])
        if rot in temporadas:
            saida[rot] = (re.sub(r"\s*\(\d+\)\s*$", "", cel[1]).strip(), "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes, com o mesmo jogador, clube e gols): nenhum no Chade. A
# RSSSF só dá artilheiro em 2019 ("Topscorer: Brahim Hassan (TP Elect-Sport)", sem os gols); a Wikipédia en dá o Hassane
# Brahim (Elect-Sport) sem os gols na lista "Top goalscorers" e o Goyam César (Avenir de Sarh, 10) no artigo da
# temporada; os de 2015 (Beadoum Monde, 28) e 2018 (Abou Deco, 14) só estão na Wikipédia
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes): temporada -> [(jogador, clube, gols, fonte)]. Vazio no Chade."""
    return {temp: [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
            for _, (temp, jogs, gols, pag) in ARTILHEIROS_2.items()}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
