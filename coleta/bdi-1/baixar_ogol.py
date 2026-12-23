"""Baixa o calendário de cada edição do campeonato do Burundi no ogol ("Liga do Burundi", "Ligue A") para
data/coleta/bdi-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2026/27 (ogol.com.br/edicao/burundi-ligue-a-2026-27/222090), guardada em
data/coleta/bdi-1/ogol/competicao_bl.html (o ogol responde com o canonical da competição,
ogol.com.br/competicao/liga-do-burundi; a página é conferida por ele, porque o ogol às vezes devolve outra competição). O
menu vai de 1962/63 a 2026/27, sempre em duas metades; o rótulo do ogol fica um ano atrás do ano civil da RSSSF: o
"1998/99" é o 1999 da RSSSF e o "2009/10" o 2010; de 2010/11 em diante os rótulos são os da RSSSF (temporada()). O ogol
só tem jogos do "1998/99" (5) e de 2017/18 em diante (visto em 23/12/2026). A 2026/27 (em andamento) fica de fora. As
páginas de calendário ficam em data/cache/ogol-bdi-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira os caches do
git).

Uso: python coleta/bdi-1/baixar_ogol.py [temporada ...]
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
PASTA = RAIZ / "data" / "coleta" / "bdi-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-bdi-1"
ULTIMO = "2025/26"   # a última temporada terminada
URL = "https://www.ogol.com.br/edicao/burundi-ligue-a-2026-27/222090"
CANONICO = "competicao/liga-do-burundi"


def temporada(rotulo: str) -> str:
    """Rótulo do ogol ("1998/99", "2009/10", "2010/11") -> temporada do pacote ("1999", "2010", "2010/11")."""
    a0 = int(rotulo[:4])
    return str(a0 + 1) if a0 < 2010 else rotulo


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, rótulo no menu, temporada do pacote)] até a última temporada terminada."""
    arq = PASTA / "competicao_bl.html"
    for tentativa in range(5):
        t = (pegar(URL, arq, espera=3) or b"").decode("utf-8", "ignore")
        if CANONICO in (re.search(r'<link rel="canonical"[^>]*>', t) or [""])[0] and "<select" in t:
            break
        arq.unlink(missing_ok=True)   # outra competição: apaga, espera e tenta de novo
        time.sleep(20 * (tentativa + 1))
    else:
        raise SystemExit("o ogol não devolveu a página da Liga do Burundi")
    sel = next(s for s in re.findall(r"<select\b.*?</select>", t, flags=re.S) if "2026/27" in s)
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if re.fullmatch(r"\d{4}/\d{2}", nome) and nome <= ULTIMO:
            saida.append((int(i), nome, temporada(nome)))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": t, "ano_inicio": int(t[:4])}
                                                    for i, n, t in lista], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    pedidas = set(sys.argv[1:])
    for i, nome, temp in lista:
        if pedidas and temp not in pedidas:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{temp[:4]}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{temp} ({nome}, {i}): {len(js)} jogos", flush=True)
