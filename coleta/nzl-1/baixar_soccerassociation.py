"""Baixa do soccerassociation.com os resultados da liga neozelandesa de 2022 a 2026 (ligas regionais e fase nacional), com a
data de cada jogo, para dar data aos jogos das matrizes da Wikipédia (revisão de 03/12, NZL1-003).

Cada temporada tem um índice (https://soccerassociation.com/65/<pasta>/index0.htm) com as páginas por janela de datas
(A<aaaammdd>.htm); cada página traz os jogos sob o cabeçalho da data ("Saturday, 12 July 2025"), com a rodada e os autores.
As janelas se sobrepõem: o mesmo jogo (data, mandante, placar, visitante) entra uma vez só.

Arquivos: data/cache/soccerassociation-nzl-1/<pasta>/*.htm (cache) e data/coleta/nzl-1/soccerassociation/<temporada>.json
(lista de {data, rodada, mandante, visitante, gols_mandante, gols_visitante, pagina}).

Uso: python coleta/nzl-1/baixar_soccerassociation.py [temporada ...]
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
CACHE = RAIZ / "data" / "cache" / "soccerassociation-nzl-1"
DEST = RAIZ / "data" / "coleta" / "nzl-1" / "soccerassociation"
BASE = "https://soccerassociation.com/65"
PASTAS = {"2022": "2122", "2023": "2223", "2024": "2324", "2025": "2425", "2026": "2526"}   # temporada -> pasta do site

_JOGO = re.compile(r'class="taC bcF now">([A-Za-z]+day, \d+ \w+ \d{4})|<td class="bgF00 bcF p6h">([^<]*)</td>'
                   r'<td class="taC now" colspan=2><a [^>]*>([^<]+)</a></td><td class="taC now">(\d+)-(\d+)</td>'
                   r'<td colspan=2 class="taC now"><a [^>]*>([^<]+)</a>')


def _baixa(url: str, arq: Path) -> str:
    if not arq.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        arq.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        time.sleep(1)
    return arq.read_text(encoding="utf-8", errors="replace")


def jogos(pasta: str) -> list[dict]:
    dir_ = CACHE / pasta
    dir_.mkdir(parents=True, exist_ok=True)
    indice = _baixa(f"{BASE}/{pasta}/index0.htm", dir_ / "index0.htm")
    out: dict[tuple, dict] = {}
    for pag in sorted(set(re.findall(r'href="(A\d{8}\.htm)"', indice))):
        s = _baixa(f"{BASE}/{pasta}/{pag}", dir_ / pag)
        data = None
        for m in _JOGO.finditer(s):
            if m.group(1):
                data = datetime.strptime(m.group(1).split(", ", 1)[1], "%d %B %Y").strftime("%Y-%m-%d")
                continue
            j = {"data": data, "rodada": m.group(2).strip(), "mandante": html.unescape(m.group(3)).strip(),
                 "visitante": html.unescape(m.group(6)).strip(), "gols_mandante": int(m.group(4)),
                 "gols_visitante": int(m.group(5)), "pagina": pag}
            out.setdefault((j["data"], j["mandante"], j["gols_mandante"], j["gols_visitante"], j["visitante"]), j)
    return sorted(out.values(), key=lambda j: (j["data"], j["mandante"]))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    DEST.mkdir(parents=True, exist_ok=True)
    for t, pasta in PASTAS.items():
        if sys.argv[1:] and t not in sys.argv[1:]:
            continue
        js = jogos(pasta)
        (DEST / f"{t}.json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
        print(t, pasta, len(js), "jogos", flush=True)


if __name__ == "__main__":
    main()
