"""Segunda fonte do campeão e do vice da par-3 (Wikipédia em espanhol):
- a ficha ("campeón", "subcampeón") da página de cada temporada (data/coleta/par-3/wikipedia/es_<ano>.txt), 2005-2026;
- as tabelas da "Lista de campeones" do artigo "Primera División B Metropolitana (Paraguay)" (es_geral.txt), 1939-2026:
  campeão de todas as edições e o vice de parte delas (a única fonte do vice antes de 2005).

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; lista() -> {ano: (campeão, vice)};
python coleta/par-3/campeoes_wiki.py (lista)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from edicoes import EDICOES, PASTA_DADOS  # noqa: E402


def _ficha(chave: str, campo: str) -> str:
    arq = PASTA_DADOS / "wikipedia" / f"es_{chave}.txt"
    if not arq.exists():
        return ""
    t = arq.read_text(encoding="utf-8")
    m = re.search(rf"^\|\s*{campo}\s*=\s*(.*)$", t, re.M | re.I)
    if not m:
        return ""
    v = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", " ", m.group(1))
    v = re.sub(r"\{\{bandera\|[^}]*\}\}|<ref.*?(</ref>|/>)|<[^>]+>|\(.*?\)", " ", v, flags=re.I)
    links = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", v)
    return (links[0] if links else re.sub(r"[\[\]{}'|]", " ", v)).strip()


def _celula(c: str) -> str:
    """Texto da célula da lista, sem setas, notas e a cidade solta depois do link: "[[Club Olimpia (Itá)|Olimpia]] de
    [[Itá]]" -> "Olimpia de Itá"."""
    c = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<ref.*$|\[\[(?:Archivo|File):[^\]]*\]\]|<[^>]+>|\{\{[^}]*\}\}", " ", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"\s*(align|style|bgcolor)\s*=\s*\"?[^|\"]*\"?\s*\|", " ", c)
    return re.sub(r"\s+", " ", re.sub(r"[\[\]{}'|]", " ", c)).strip().rstrip(".").strip()


def lista() -> dict[str, tuple[str, str]]:
    """{ano: (campeão, vice)} das tabelas da "Lista de campeones" do artigo geral; ano sem torneio ("No se disputó", "No
    finalizó", "Cancelado") fica de fora."""
    arq = PASTA_DADOS / "wikipedia" / "es_geral.txt"
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Lista de campeones =="):t.index("== Campeonatos por equipo ==")]
    saida: dict[str, tuple[str, str]] = {}
    for bloco in re.split(r"\n\|-[^\n]*|\n\|\}", t):
        cels = [c for c in re.split(r"\|\||\n\|", "\n" + bloco.strip("\n")) if c.strip()]
        cels = [re.sub(r"^\s*(align|style)\s*=\s*\"?\w*\"?\s*\|", "", c) for c in cels]
        k = next((n for n, c in enumerate(cels) if re.match(r"^\s*(?:'''\s*)?(?:\[\[[^|\]]*\|)?(?:''')?(\d{4})\b", c)), None)
        if k is None or len(cels) < k + 2:
            continue
        ano = re.search(r"(\d{4})", cels[k]).group(1)
        camp = _celula(cels[k + 1])
        if not camp or re.search(r"no se (jug|disput)|no finaliz|cancelad", camp + cels[k + 1], re.I):
            continue
        saida[ano] = (camp, _celula(cels[k + 2]) if len(cels) > k + 2 else "")
    return saida


def campeoes() -> dict[str, str]:
    li = lista()
    return {e.temporada: c for e in EDICOES
            if (c := _ficha(e.temporada, "campeón") or li.get(e.temporada, ("", ""))[0])}


def vices() -> dict[str, str]:
    li = lista()
    return {e.temporada: v for e in EDICOES
            if (v := _ficha(e.temporada, "subcampeón") or li.get(e.temporada, ("", ""))[1])}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    c, v, li = campeoes(), vices(), lista()
    for e in EDICOES:
        print(f"{e.temporada:6s} {c.get(e.temporada, '-'):32s} {v.get(e.temporada, '-'):32s} lista: {li.get(e.temporada)}")
