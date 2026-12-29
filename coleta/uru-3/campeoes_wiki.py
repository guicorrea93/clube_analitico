"""Segunda fonte do 3º nível uruguaio (uru-3): a tabela "Ediciones disputadas" do artigo "Primera División Amateur de
Uruguay" da Wikipédia em espanhol (1972-2026; data/coleta/uru-3/wikipedia/es_primera_amateur.txt, baixada por
baixar_wikipedia.py em 25/12/2026): campeão, subcampeão e goleador de cada edição. As listas da RSSSF (uru3champ.html e
uruexchamp.html) seguem como a fonte do campeão; esta tabela é a 2ª fonte do artilheiro (D-75, URU3-013, parte 3b do parecer
de 23/12/2026) e o lugar de onde sai o vice que a revisão compara (URU3-015, URU3-016).

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; lista() -> {temporada: (campeão, vice)} (1913-1993);
     tercera_es() -> {ano: {"campeao", "vice", "secao"}} (artigo "Tercera categoría", es_tercera_categoria.txt);
     edicoes_es() -> {temporada: {"campeao", "vice", "goleadores": [nome, ...]}}
"""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

ARQ = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "uru-3" / "wikipedia" / "es_primera_amateur.txt"


def _limpa(cel: str) -> str:
    """Texto visível de uma célula do wikitexto: sem o atributo, as referências, os links de arquivo e a marcação."""
    c = re.sub(r"^\|\s*(?:[a-z]+=\"[^\"]*\"\s*)*\|", "", cel.strip())   # '| align="center" |...'
    c = c[1:] if c.startswith("|") else c
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c)
    c = re.sub(r"\[\[Archivo:[^\]]*\]\]", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"<[^>]+>|'''|''", "", c)
    return re.sub(r"\s+", " ", c).strip()


@lru_cache(maxsize=None)
def edicoes_es() -> dict[str, dict]:
    if not ARQ.exists():
        return {}
    t = ARQ.read_text(encoding="utf-8")
    a = t.index("=== Ediciones disputadas ===")
    b = t.index("\n|}", a)
    saida: dict[str, dict] = {}
    for linha in t[a:b].split("\n|-"):
        cels = [c for c in linha.split("\n") if c.startswith("|")]
        if len(cels) != 9 or not (m := re.search(r"\|(\d{4})(?:-(\d{2}))?\]\]", cels[0])):
            continue
        temporada = f"{m.group(1)}/{m.group(2)}" if m.group(2) else m.group(1)
        gols = [_limpa(x if k == 0 else "|" + x) for k, x in enumerate(re.split(r"<br\s*/?>", cels[8]))]
        gols = [re.sub(r"\s*\([^)]*\)\s*$", "", g).strip() for g in gols]   # "Andrés Bazzano (PLA)": sem o clube
        saida[temporada] = {"campeao": _limpa(cels[2]), "vice": _limpa(cels[5]), "goleadores": [g for g in gols if g]}
    return saida


def campeoes() -> dict[str, str]:
    return {t: x["campeao"] for t, x in edicoes_es().items() if x["campeao"]}


def vices() -> dict[str, str]:
    return {t: x["vice"] for t, x in edicoes_es().items() if x["vice"]}


ARQ_3 = ARQ.parent / "es_tercera_categoria.txt"


@lru_cache(maxsize=None)
def tercera_es() -> dict[str, dict]:
    """A tabela "Títulos por año" do artigo "Tercera categoría de fútbol en Uruguay" (1913 em diante): {ano: {"campeao", "vice",
    "secao"}}; a seção é o torneio ("Tercera Extra", "Divisional Intermedia (Liga Amateur)", "Divisional Intermedia"...)."""
    if not ARQ_3.exists():
        return {}
    t = ARQ_3.read_text(encoding="utf-8")
    a = t.index("=== Títulos por año ===")
    b = t.index("\n|}", a)
    saida: dict[str, dict] = {}
    secao = ""
    for linha in t[a:b].split("\n|-"):
        cels = [c for c in linha.split("\n") if c.startswith("|")]
        if cels and "colspan" in cels[0]:
            secao = _limpa(re.sub(r"^\|\s*align=center colspan=9\s*\|", "|", cels[0]))
            continue
        if len(cels) < 6 or not (m := re.search(r"\|(\d{4})\]\]", cels[0])):
            continue
        saida[m.group(1)] = {"campeao": _limpa(cels[3]), "vice": _limpa(cels[5]), "secao": secao}
    return saida


def lista() -> dict[str, tuple[str, str]]:
    """Vice das edições só com o campeão (1913-1993; as listas da RSSSF não têm vice), para o VICES_ES do importar: a tabela
    "Ediciones disputadas" (Primera División Amateur) de 1972 em diante e a "Títulos por año" (Tercera categoría) antes. Só a
    Wikipédia em espanhol tem esses vices (URU3-015, ok do Guilherme em 26/12/2026: entram com a nota "só a Wikipédia es")."""
    saida = {}
    for ano, x in tercera_es().items():
        if int(ano) < 1972 and x["vice"]:
            saida[ano] = (x["campeao"], x["vice"])
    for ano, x in edicoes_es().items():
        if "/" not in ano and 1972 <= int(ano) <= 1993 and x["vice"]:
            saida[ano] = (x["campeao"], x["vice"])
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for t, x in edicoes_es().items():
        print(t, "|", x["campeao"], "|", x["vice"], "|", x["goleadores"])
