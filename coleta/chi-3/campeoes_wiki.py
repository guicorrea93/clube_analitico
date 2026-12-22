"""Segunda fonte do campeão e do vice da chi-3 (Wikipédia em espanhol):
- o "Historial" (campeão e subcampeão de cada temporada) dos artigos "Tercera División A de Chile" (es_tercera.txt; vale até
  2011, quando ela foi o 3º nível) e "Liga de Segunda" (es_segunda.txt; a Segunda División Profesional, 2012 em diante);
- a ficha ("campeón", "subcampeón") da página de cada temporada, quando ela tem.

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; lista() -> {temporada: (campeão, vice)};
python coleta/chi-3/campeoes_wiki.py (lista)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from edicoes import EDICOES, PASTA_DADOS  # noqa: E402


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<ref.*$|\[\[(?:Archivo|File):[^\]]*\]\]|<[^>]+>|\{\{[^}]*\}\}", " ", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"^\s*(align|style|bgcolor)\s*=[^|]*\|", "", c)
    c = re.sub(r"\(\d+\)", " ", c)
    return re.sub(r"\s+", " ", re.sub(r"[\[\]{}'|]", " ", c)).strip()


def _temporada(t: str) -> str:
    """"Apertura 1985" -> "1985 Apertura"; "Transición 2013" -> "2013 Transición"; "2013-14" -> "2013/14"."""
    t = _limpa(t)
    if m := re.fullmatch(r"(Apertura|Clausura|Transici[oó]n)\s+(\d{4})", t, re.I):
        return f"{m.group(2)} {m.group(1).capitalize().replace('Transicion', 'Transición')}"
    if m := re.fullmatch(r"(\d{4})\s*[-/]\s*(\d{2})", t):
        return f"{m.group(1)}/{m.group(2)}"
    return t


def _historial(arquivo: str, ate: int | None = None) -> dict[str, tuple[str, str]]:
    arq = PASTA_DADOS / "wikipedia" / arquivo
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Historial"):]
    t = t[:t.index("|}")]
    saida = {}
    for bloco in re.split(r"\n\|-[^\n]*", t):
        cels = [c for c in re.split(r"\n\|", "\n" + bloco.strip("\n")) if c.strip()]
        k = next((n for n, c in enumerate(cels) if re.search(r"\d{4}", _limpa(c)) and len(_limpa(c)) <= 16), None)
        if k is None or len(cels) < k + 2:
            continue
        temp = _temporada(cels[k])
        if ate is not None and int(temp[:4]) > ate:
            continue
        saida[temp] = (_limpa(cels[k + 1]), _limpa(cels[k + 2]) if len(cels) > k + 2 else "")
    return saida


def lista() -> dict[str, tuple[str, str]]:
    return {**_historial("es_tercera.txt", ate=2011), **_historial("es_segunda.txt")}


def campeoes() -> dict[str, str]:
    li = lista()
    return {e.temporada: li[e.temporada][0] for e in EDICOES if e.temporada in li and li[e.temporada][0]}


def vices() -> dict[str, str]:
    li = lista()
    return {e.temporada: li[e.temporada][1] for e in EDICOES if e.temporada in li and li[e.temporada][1]}


def artilheiros() -> dict[str, tuple[str, list[str], int]]:
    """(Não usado na chi-3: as fichas não dão o artilheiro de forma regular.)"""
    return {}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    li = lista()
    for e in EDICOES:
        print(f"{e.temporada:18s} {li.get(e.temporada)}")
