"""Baixa as fontes da 2ª divisão de Fiji (fij-2) que não estão na pasta da fij-1:

- plataforma de resultados da federação (fijifootball.com.fj) e da OFC (oceaniafootball.com, a mesma plataforma): as zonas
  de 2019 (só Vanua Levu: a de Viti Levu não foi achada), 2020, 2024, 2025 e 2026 e os playoffs (as finais servem só para
  conferir as da RSSSF), para data/coleta/fij-2/plataforma/<id>.html;
- Wikipédia em inglês: "Fiji Senior League" (vencedores das zonas desde 2014) e a página da temporada de 2019 (matriz de
  resultados de Viti Levu), para data/coleta/fij-2/wikipedia/.

As páginas da RSSSF são as da fij-1 (data/coleta/fij-1/rsssf/), só lidas.

Uso: python coleta/fij-2/baixar.py [--de-novo]
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402
from wikipedia import wikitexto  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "fij-2"
FFA = "https://www.fijifootball.com.fj/competition-list/"
OFC = "https://www.oceaniafootball.com/competition-list/"
# id do arquivo -> URL
PLATAFORMA = {
    "2019-vanua-levu": OFC + "vodafone-senior-league-2019-vanua-levu-zone-9464014/",
    "2020-viti-levu": FFA + "vodafone-senior-league-2020-viti-levu-zone-608144559",
    "2020-vanua-levu": FFA + "vodafone-senior-league-2020-vanua-levu-zone-608162657",
    "2020-final": FFA + "vodafone-senior-league-2020-playoff-763848894",
    "2024-viti-levu": FFA + "digicel-fiji-senior-league-2024-viti-levu-zone-2701628017",
    "2024-vanua-levu": FFA + "digicel-fiji-senior-league-2024-vanua-levu-zone--2700731171",
    "2024-final": FFA + "digicel-fiji-senior-league-2024-playoff--2700731517",
    "2025-viti-levu": FFA + "men-senior-league-2025-viti-levu-2714915957",
    "2025-vanua-levu": FFA + "men-senior-league-2025-vanua-levu-zone-2714914657",
    "2025-final": FFA + "extra-senior-league-2025-2726938597",
    "2026-viti-levu": FFA + "extra-senior-league-2026-viti-levu-zone-2729717217",
    "2026-vanua-levu": FFA + "extra-senior-league-2026-vanua-levu--2729716897",
    "2026-final": FFA + "extra-senior-league-2026-playoff-2732140389",
}
WIKI = {"senior": "Fiji Senior League", "sl2019": "2019 Fiji Senior League",
        # a 2ª fonte dos artilheiros (D-75), com a lista da plataforma (revisão de 24/12/2026, FIJ2-011)
        "sl2024": "2024 Fiji Senior League", "sl2026": "2026 Fiji Senior League"}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    de_novo = "--de-novo" in sys.argv
    (DADOS / "plataforma").mkdir(parents=True, exist_ok=True)
    (DADOS / "wikipedia").mkdir(parents=True, exist_ok=True)
    for k, url in PLATAFORMA.items():
        b = pegar(url, DADOS / "plataforma" / f"{k}.html", de_novo=de_novo)
        print(k, len(b or b""))
    for k, titulo in WIKI.items():
        arq = DADOS / "wikipedia" / f"{k}.wiki"
        if de_novo or not arq.exists():
            txt = wikitexto("en", titulo)
            if txt:
                arq.write_text(txt, encoding="utf-8")
        print(k, arq.exists())


if __name__ == "__main__":
    main()
