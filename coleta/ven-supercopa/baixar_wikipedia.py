"""Baixa as páginas da Wikipédia usadas na Supercopa de Venezuela (ven-supercopa) para data/coleta/ven-supercopa/wikipedia/.

- es_lista.txt: "Supercopa de Venezuela" (espanhol; Historial/palmarés: 2025 La Guaira, 2026 Universidad Central sem final);
- es_2025.txt: "Supercopa de Venezuela 2025" (espanhol; ficha {{Partidos}} do jogo de 22/03/2025);
- en_2025.txt: "2025 Supercopa de Venezuela" (inglês; 2ª fonte do jogo);
- en_lista.txt: "Supercopa de Venezuela" (inglês; "Match cancelled" em 2026 e o Background de 1965).

Uso: python coleta/ven-supercopa/baixar_wikipedia.py   (1 s entre os pedidos; action=raw com User-Agent)
"""
from __future__ import annotations

import time
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINO = RAIZ / "data" / "coleta" / "ven-supercopa" / "wikipedia"
UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}
PAGINAS = {
    "es_lista": ("es", "Supercopa de Venezuela"),
    "es_2025": ("es", "Supercopa de Venezuela 2025"),
    "en_2025": ("en", "2025 Supercopa de Venezuela"),
    "en_lista": ("en", "Supercopa de Venezuela"),
}


def baixar(lingua: str, titulo: str) -> str:
    url = (f"https://{lingua}.wikipedia.org/w/index.php?title={urllib.parse.quote(titulo.replace(' ', '_'))}"
           "&action=raw")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return r.read().decode("utf-8")


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    for chave, (lingua, titulo) in PAGINAS.items():
        t = baixar(lingua, titulo)
        (DESTINO / f"{chave}.txt").write_text(t, encoding="utf-8")
        print(f"{chave}: {titulo} ({lingua}), {len(t)} caracteres")
        time.sleep(1)
