"""Baixa o calendário de cada edição da 1ª divisão de Uganda no ogol ("Uganda Premier League") para
data/coleta/uga-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2026/27 (ogol.com.br/edicao/uganda-premier-league-2026-27/224023), guardada
em data/coleta/uga-1/ogol/competicao_upl.html. O ogol só tem os jogos de 2016/17 em diante (antes, só o campeão; e os
rótulos de antes de 2006/07 não batem com as temporadas de ano civil da RSSSF). As páginas de calendário ficam em data/cache/ogol-uga-1/calendario_<ano_inicio>_<id>_p<n>.html (o agente 1 tira os
escudos delas).

Uso: python coleta/uga-1/baixar_ogol.py [ano_inicio ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "uga-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-uga-1"
ULTIMO = 2025   # ano (de início, ou o único) da última temporada terminada (2025/26)
PRIMEIRO = 2016   # 2016/17, a primeira com os jogos


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano_inicio)] até a última temporada terminada."""
    t = (PASTA / "competicao_upl.html").read_text(encoding="utf-8", errors="ignore")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        # "Campeonato da Rep. Dem. Congo 2016/17", "Linafoot 23/24", "National Championship 1964", "... 2026"
        m = re.search(r"(\d{4}|\d{2})(?:/(\d{2}))?\s*$", nome)
        ano = int(m.group(1)) if len(m.group(1)) == 4 else 2000 + int(m.group(1))
        if PRIMEIRO <= ano <= ULTIMO:
            saida.append((int(i), nome, ano))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    anos = {int(a) for a in sys.argv[1:]}
    for i, nome, ano in lista:
        if anos and ano not in anos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{ano}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{ano} {nome} ({i}): {len(js)} jogos", flush=True)
