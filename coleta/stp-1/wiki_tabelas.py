"""Wikipédia do campeonato de São Tomé e Príncipe: a lista de campeões do artigo da liga em inglês ("São Tomé and Príncipe
Championship", seção "Since independence", de 1977 a 2025) e, para os anos que ela não tem (2026), o palmarès do artigo
em francês ("Championnat de Sao Tomé-et-Principe de football"): 2ª fonte do campeão.

Não há tabelas de temporada (a fase nacional é só a final; os artigos de temporada tratam das ligas das ilhas) nem lista
de artilheiros: tabelas() e artilheiros() ficam vazias e o artilheiro sai da contagem dos gols com autor (importar).
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def tabelas(temporada: str) -> list[list[dict]]:
    """(Sem artigos de temporada: a fase nacional é a final, sem tabela.)"""
    return []


def _temporada(rotulo: str, temporadas: set[str]) -> str | None:
    """Rótulo da Wikipédia (o ano do fim: "1977", "1995"; ou "2009–10", "2021-2022") -> temporada do pacote."""
    m = re.fullmatch(r"(\d{4})\s*[–-]\s*(?:\d{2}|\d{4})", rotulo)
    if m:
        a = int(m.group(1))
        t = f"{a}/{(a + 1) % 100:02d}"
        return t if t in temporadas else None
    if not re.fullmatch(r"\d{4}", rotulo):
        return None
    a = int(rotulo)
    for t in (rotulo, f"{a - 1}/{a % 100:02d}"):   # ano civil ou o ano do fim de uma temporada de duas metades
        if t in temporadas:
            return t
    return None


def _alvo(c: str) -> str:
    """Nome do clube na célula: o título do artigo do link ("[[Vitória FC (Riboque)|Vitória FC]]" -> "Vitória FC
    (Riboque)"; "{{Lien|langue=en|trad=GD Sundy|fr=Grupo Desportivo Sundy|...}}" -> "Grupo Desportivo Sundy"), sem o
    "(football club)"."""
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    m = re.search(r"\[\[([^\]|]*)(?:\|[^\]]+)?\]\]", c)
    if m:
        nome = m.group(1)
    else:
        m = re.search(r"\{\{Lien\|([^{}]*)\}\}", c)
        if not m:
            return ""
        campos = dict(x.split("=", 1) for x in m.group(1).split("|") if "=" in x)
        livres = [x for x in m.group(1).split("|") if "=" not in x]
        nome = campos.get("fr") or (livres[0] if livres else campos.get("trad", ""))
    return re.sub(r"\s*\(football club\)$", "", nome.strip())


def campeoes() -> dict[str, tuple[str, str]]:
    """temporada -> (campeão, ""): a lista do artigo em inglês e, nos anos que ela não tem, o palmarès do francês. O
    importar confere o campeão com o da RSSSF."""
    from edicoes import EDICOES
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    arq = arquivo("liga", "en")
    if arq.exists():
        t = arq.read_text(encoding="utf-8")
        t = t[t.index("===Since independence==="):]
        t = t[:t.index("{{div col end}}")]
        for l in t.splitlines():
            m = re.match(r"^\*\s*(?:\[\[[^|\]]*\|([^\]]+)\]\]|([\d–-]+))\s*:\s*(.*)$", l)
            if not m:
                continue
            tt = _temporada((m.group(1) or m.group(2)).strip(), temporadas)
            c = _alvo(m.group(3))
            if tt and c:
                saida[tt] = (c, "")
    arq = arquivo("liga", "fr")
    if arq.exists():
        t = arq.read_text(encoding="utf-8")
        t = t[t.index("== Palmarès =="):]
        t = t[:t.index("=== Bilan ===")]
        for l in t.splitlines():
            m = re.match(r"^\*\s*(?:\[\[[^|\]]*\|([^\]]+)\]\]|([\d–-]+))\s*:\s*(.*)$", l)
            if not m:
                continue
            tt = _temporada((m.group(1) or m.group(2)).strip(), temporadas)
            c = _alvo(m.group(3))
            if tt and c and tt not in saida:
                saida[tt] = (c, "")
    return saida


FONTE_FR = {"2026"}   # (anos em que a 2ª fonte é o artigo em francês: a lista em inglês para em 2025)


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """(Sem lista de artilheiros na Wikipédia: o artilheiro sai da contagem dos gols com autor.)"""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for t, (c, v) in sorted(campeoes().items()):
        print(t, c)
