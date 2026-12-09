"""Temporadas do campeonato húngaro (hun-1), de 1901 a 2025/26.

Escopo (Guilherme, 09/12/2026): os 124 títulos da lista da RSSSF (tablesh/hongchamp.html), com os campeonatos da guerra
de 1916/17 a 1918/19, que a federação reconhece. Ficam de fora 1914 e 1915 (não oficiais), 1944 e 1956 (abandonados) e
2026/27 (em andamento). Era amadora (1901 a 1925/26): a liga de Budapeste é a base; as finais nacionais contra os
campeões do interior (as disputadas: 1908/09, 1922/23 a 1925/26) entram como fase extra; os campeonatos regionais
ficam de fora.

A chave de cada temporada é o rótulo da RSSSF: "1901" (ano civil) ou "1906/07". Temporadas de ano civil: 1901 a 1905,
1945, 1950 a 1957 e 1963 a 1970 (1949/50 e 1950 são dois títulos; 1970 e 1970/71 também).
"""
from __future__ import annotations

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "hun-1"
CACHE = RAIZ / "data" / "cache"

ANO_CIVIL = list(range(1901, 1906)) + [1945] + list(range(1950, 1956)) + [1957] + list(range(1963, 1971))


def _temporadas() -> list[str]:
    res = [str(a) for a in range(1901, 1906)]
    res += [f"{a}/{str(a + 1)[-2:]}" for a in range(1906, 1914)]          # 1906/07 a 1913/14
    res += [f"{a}/{str(a + 1)[-2:]}" for a in range(1916, 1944)]          # 1916/17 a 1943/44 (1914 e 1915 fora)
    res += ["1945"] + [f"{a}/{str(a + 1)[-2:]}" for a in range(1945, 1950)]   # 1944 fora; 1945 (ano civil); 1945/46 a 1949/50
    res += [str(a) for a in range(1950, 1956)] + ["1957"]                  # 1956 fora
    res += [f"{a}/{str(a + 1)[-2:]}" for a in range(1957, 1963)]          # 1957/58 a 1962/63
    res += [str(a) for a in range(1963, 1971)]
    res += [f"{a}/{str(a + 1)[-2:]}" for a in range(1970, 2026)]          # 1970/71 a 2025/26
    return res


TEMPORADAS = _temporadas()


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


_WIKI = Path(__file__).resolve().parent / "wiki_titulos.json"   # título do artigo da Wikipédia (en) de cada temporada


def wiki_titulo(t: str) -> str:
    return json.loads(_WIKI.read_text(encoding="utf-8"))[t]


OGOL_DESDE = "2000/01"   # antes, a página da edição no ogol vem sem jogos: base pela matriz da Wikipédia
OGOL_ROTULO = {t: t for t in TEMPORADAS if t >= OGOL_DESDE and "/" in t}


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if a <= 1925:
        return "I. osztály (campeonato de Budapeste)"
    if a <= 1934:
        return "I. osztály (liga profissional)"
    return "Nemzeti Bajnokság I"
