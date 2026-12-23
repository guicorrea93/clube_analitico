"""Baixa o calendário de cada edição do campeonato do Togo no ogol ("Campeonato do Togo") para
data/coleta/tog-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2025/26 (ogol.com.br/edicao/campeonato-do-togo-2025-26/209721), guardada em
data/coleta/tog-1/ogol/competicao.html (o canonical é ogol.com.br/competicao/campeonato-do-togo, id 4898). O menu vai de
1960/61 a 2025/26 (52 edições), com os rótulos deslocados em relação à RSSSF nos anos de ano civil ("2000/01" é a 2001,
"2020/21" a 2021; ver edicoes._OGOL_ROTULO). O ogol só tem os jogos de 2017/18 em diante (visto em 22/12/2026: de 2016/17
para trás, todas as edições com 0 jogos); baixamos de 2016/17 em diante. As páginas de calendário ficam em
data/cache/ogol-tog-1/calendario_<rótulo>_<id>_p<n>.html (o agente 1 tira os caches do git). O ogol às vezes devolve a
página de outra competição: o comum (ogol.calendario) confere o link da edição e tenta de novo, com pausa.

Uso: python coleta/tog-1/baixar_ogol.py [rótulo ...]   (ex.: 2017/18)
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "tog-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-tog-1"
PRIMEIRO = 2016   # 2016/17: a primeira baixada (0 jogos); os jogos começam na 2017/18
ULTIMO = 2025     # 2025/26: a última temporada terminada
URL = "https://www.ogol.com.br/edicao/campeonato-do-togo-2025-26/209721"


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, rótulo no menu, ano de início)] de PRIMEIRO a ULTIMO. A página tem de ser a da competição 4898 (o canonical
    "competicao/campeonato-do-togo"): outra competição é apagada e baixada de novo."""
    arq = PASTA / "competicao.html"
    for tentativa in range(5):
        if not arq.exists():
            pegar(URL, arq, espera=2.5)
        t = arq.read_text(encoding="utf-8", errors="ignore") if arq.exists() else ""
        if 'competicao/campeonato-do-togo"' in t and "209721" in t:
            break
        arq.unlink(missing_ok=True)
        time.sleep(15 * (tentativa + 1))
    else:
        raise SystemExit("o ogol não devolveu a página da edição 2025/26 do Campeonato do Togo")
    sel = re.findall(r"<select\b[^>]*name=\"id\".*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        ano = int(nome[:4])
        if PRIMEIRO <= ano <= ULTIMO:
            saida.append((int(i), nome, ano))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, nome, ano in lista:
        if alvo and nome not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
