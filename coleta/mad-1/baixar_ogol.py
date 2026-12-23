"""Baixa o calendário de cada edição do campeonato de Madagascar no ogol ("Campeonato do Madagáscar",
ogol.com.br/competicao/campeonato-do-madagascar/3257) para data/coleta/mad-1/ogol/<id>.json.

O seletor de edições vai de "2026" (id 214646) a "1961/62" (id 91427); até 2008/09 o rótulo é de duas metades ("1961/62"
é a de 1962) e as edições de 1961/62 a 2013 só têm o campeão ("Edição sem tabela"). Só as edições com jogos entram, pelo
id (edicoes.OGOL_ID): de 2014 a 2019 poucos jogos (de 6 a 37 por ano; o "2019" só tem a Division 1); o "2020/21" (id
154232) é a Pro League 2021, apesar do link "thb-champions-league-2021"; o "2021/22" e o "2022/23" só têm o playoff; o
"2023/24" é a 2024; o "2026" é a 2025/26. O ogol não tem a 2019/20 (visto em 23/12/2026). O ogol às vezes devolve a
página de outra competição: o comum (ogol.calendario) confere o id da edição no link do calendário e repete com pausa.
As páginas ficam em data/cache/ogol-mad-1/calendario_<temporada>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/mad-1/baixar_ogol.py [temporada ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from edicoes import OGOL_ID  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mad-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-mad-1"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": t, "ano_inicio": int(t[:4])}
                                                    for t, i in OGOL_ID.items()], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    alvo = set(sys.argv[1:])
    for t, i in OGOL_ID.items():
        if alvo and t not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{t.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{t} ({i}): {len(js)} jogos", flush=True)
