"""Baixa os artigos das temporadas na Wikipédia em vietnamita (action=raw), para data/coleta/vie-1/wikipedia/vi/
(<temporada com hífen>.txt: "1998.txt", "1999-00.txt"). O título vi sai do link de idioma do artigo en (API langlinks,
com os redirecionamentos), guardado em TITULOS (consulta de 25/12/2026). Pendências de fonte de 25/12/2026: os artigos
vi trazem os jogos com a data, os autores dos gols e o público de várias temporadas (wiki_vi.py).

Uso: python coleta/vie-1/baixar_wikipedia_vi.py [temporada ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
from baixar import pegar  # noqa: E402
from wiki_vi import arquivo  # noqa: E402

# temporada -> título do artigo vi (langlinks do artigo en "<ano> V-League" / "<ano> V.League 1")
TITULOS = {
    "1997": "Giải bóng đá Hạng Nhất Quốc gia 1997",
    "1998": "Giải bóng đá Hạng Nhất Quốc gia 1998",
    "1999/00": "Giải bóng đá Hạng Nhất Quốc gia 1999–2000",
    "2000/01": "Giải bóng đá Vô địch Quốc gia chuyên nghiệp 2000–01",
    "2001/02": "Giải bóng đá Vô địch Quốc gia chuyên nghiệp 2001–02",
    "2003": "Giải bóng đá chuyên nghiệp Vô địch Quốc gia 2003",
    **{str(a): f"Giải bóng đá Vô địch Quốc gia {a}" for a in range(2004, 2024)},
    "2023/24": "Giải bóng đá Vô địch Quốc gia 2023–24",
    "2024/25": "Giải bóng đá Vô địch Quốc gia 2024–25",
    "2025/26": "Giải bóng đá Vô địch Quốc gia 2025–26",
}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    so = set(sys.argv[1:])
    for tp, titulo in TITULOS.items():
        if so and tp not in so:
            continue
        url = "https://vi.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
        b = pegar(url, arquivo(tp), espera=1.0)
        print(tp, titulo, None if b is None else len(b))
