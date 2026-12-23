"""Baixa da Wikipédia em espanhol as páginas usadas pelas duas copas da liga boliviana (fase 4 do plano único, letra b):

- bol-copa-liga (data/coleta/bol-copa-liga/wikipedia/): a edição de 2026 (jogos: a página da RSSSF ainda não a tem
  completa), as de 2023 e 2025 (2ª fonte) e o palmarés ("Copa de la División Profesional" e "Copa Bolivia de Fútbol");
- bol-torneo-play-off (data/coleta/bol-torneo-play-off/wikipedia/): "Torneos cortos de la Primera División de Bolivia"
  (palmarés do Torneo Play Off) e "Torneo de Invierno 2010 (Bolivia)" (2ª fonte de 2010).

Texto-fonte (action=raw), com o redirecionamento seguido; 1 s entre pedidos. Não baixa de novo o que já existe.

Uso: python coleta/bol-copa-liga/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

RAW = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
PAGINAS = {
    "bol-copa-liga": {
        "2026": "Copa de la División Profesional 2026",
        "2025": "Copa Bolivia 2025",
        "2023": "Copa de la División Profesional 2023",
        "palmares": "Copa de la División Profesional",
        "copa_bolivia": "Copa Bolivia de Fútbol",
    },
    "bol-torneo-play-off": {
        "torneos_cortos": "Torneos cortos de la Primera División de Bolivia",
        "2010": "Torneo de Invierno 2010 (Bolivia)",
    },
}


def baixar(slug: str, chave: str, titulo: str) -> int:
    destino = RAIZ / "data" / "coleta" / slug / "wikipedia" / f"es_{chave}.txt"
    if destino.exists():
        return len(destino.read_text(encoding="utf-8"))
    s = (pegar(RAW.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), espera=1.0) or b"").decode("utf-8", "ignore")
    if s.upper().startswith("#RED"):   # segue o redirecionamento
        alvo = s.split("[[", 1)[1].split("]]", 1)[0]
        s = (pegar(RAW.format(t=urllib.parse.quote(alvo.replace(" ", "_"))), espera=1.0) or b"").decode("utf-8", "ignore")
    if len(s) < 300:
        return 0
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(s, encoding="utf-8")
    return len(s)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for slug, pags in PAGINAS.items():
        for chave, titulo in pags.items():
            print(slug, chave, titulo, baixar(slug, chave, titulo), flush=True)
