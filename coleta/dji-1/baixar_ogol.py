"""Baixa o calendário de cada edição do campeonato do Djibuti no ogol ("Liga Jibuti") para data/coleta/dji-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2025/26 (ogol.com.br/edicao/-/215489), guardada em
data/coleta/dji-1/ogol/competicao_lj.html (a competição é ogol.com.br/competicao/liga-jibuti/2870). O menu vai de
1986/87 a 2025/26, todas em duas metades (o "1986/87" do ogol é o "1987" da RSSSF, o "1995/96" o "1996"); tem as
edições dos anos não disputados (1988/89, 1989/90, 1991/92, 1992/93), que ficam de fora. Só 2013/14 e de 2017/18 a
2025/26 têm jogos (visto em 24/12/2026). As páginas de calendário ficam em
data/cache/ogol-dji-1/calendario_<rótulo>_<id>_p<n>.html (o agente 1 tira os caches do git). O ogol às vezes devolve a
página de outra competição: o ogol.calendario confere o título e o id da edição e repete com pausa.

Uso: python coleta/dji-1/baixar_ogol.py [rótulo ...]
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
PASTA = RAIZ / "data" / "coleta" / "dji-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-dji-1"
ULTIMO = "2025/26"   # a última temporada terminada
FORA = {"1988/89", "1989/90", "1991/92", "1992/93"}   # não disputados (1989, 1990, 1992 e 1993 da RSSSF)


def _menu() -> str:
    """A página da edição 2025/26 com o menu das edições (repete se o ogol devolve outra competição)."""
    arq = PASTA / "competicao_lj.html"
    for tentativa in range(5):
        t = (pegar("https://www.ogol.com.br/edicao/-/215489", arq) or b"").decode("utf-8", "ignore")
        if "Liga Jibuti 2025/26" in (re.search(r"<title>(.*?)</title>", t, re.S) or [""])[0] and \
                re.search(r"<select\b", t):
            return t
        arq.unlink(missing_ok=True)
        time.sleep(15 * (tentativa + 1))
    raise SystemExit("o ogol não devolveu a página da edição 2025/26 da Liga Jibuti")


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, rótulo, ano de início)] até a última temporada terminada, sem os anos não disputados."""
    t = _menu()
    sel = next(s for s in re.findall(r"<select\b.*?</select>", t, flags=re.S) if "Liga Jibuti" in s)
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        rot = nome.replace("Liga Jibuti", "").strip()
        if re.fullmatch(r"\d{4}/\d{2}", rot) and rot <= ULTIMO and rot not in FORA:
            saida.append((int(i), rot, int(rot[:4])))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    PASTA.mkdir(parents=True, exist_ok=True)
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    pedidos = set(sys.argv[1:])
    for i, nome, ano in lista:
        if pedidos and nome not in pedidos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
