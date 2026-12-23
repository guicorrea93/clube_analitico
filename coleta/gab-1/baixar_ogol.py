"""Baixa o calendário de cada edição do campeonato do Gabão no ogol ("Liga do Gabão") para data/coleta/gab-1/ogol/<id>.json.

As edições vêm do menu da página da competição (ogol.com.br/competicao/liga-do-gabao), guardada em
data/coleta/gab-1/ogol/competicao.html. O menu vai de 1968/69 a 2026/27, sempre em duas metades, com a 2019/20 duas vezes
(ids 167445, sem jogos, e 150133, a de 2020) e sem 1969/70 e 1972/73. O ogol só tem jogos em 2013/14, 2016/17, 2017/18,
2018/19, 2019/20 (150133), 2021/22, 2024/25 e 2025/26 (visto em 22/12/2026); as outras edições têm o calendário vazio.
Os rótulos de duas metades das temporadas de um ano só vão para a temporada da RSSSF (edicoes._OGOL_ROTULO: "2025/26" é
a 2026, "2021/22" a 2022, "2019/20" a 2020, "2018/19" a 2019, "2017/18" a 2018, "2014/15" a 2015). A 2026/27 (em
andamento) fica de fora. As páginas de calendário ficam em data/cache/ogol-gab-1/calendario_<rótulo>_<id>_p<n>.html (o
agente 1 tira os caches do git).

O ogol às vezes devolve a página de outra competição: o menu é conferido pelo canonical (tenta de novo até 6 vezes) e o
calendário pelo id da edição no link (ogol.calendario).

Uso: python coleta/gab-1/baixar_ogol.py [rótulo ...]   (rótulo do ogol, "2016/17")
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "gab-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-gab-1"
URL = "https://www.ogol.com.br/competicao/liga-do-gabao"
# edições do menu que não entram: a 2019/20 repetida e vazia (167445) e a 2026/27, em andamento
FORA = {167445, 226909}


def _menu() -> str:
    arq = PASTA / "competicao.html"
    for tentativa in range(6):
        t = (pegar(URL, arq, espera=2.5) or b"").decode("utf-8", "ignore")
        if re.search(r'<link rel="canonical" href="[^"]*/(?:competicao/liga-do-gabao|edicao/[^"]*)"', t) and \
                re.search(r"<select\b", t) and "Gab" in t:
            return t
        arq.unlink(missing_ok=True)   # página de outra competição ou "Competições" (limite de ritmo): de novo
        time.sleep(15 * (tentativa + 1))
    raise SystemExit("o ogol não devolveu a página da Liga do Gabão")


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, rótulo do ogol, temporada do pacote)] das edições que correspondem a uma temporada da coleta."""
    from edicoes import EDICOES, _OGOL_ROTULO
    temps = {e.temporada for e in EDICOES}
    sel = next(s for s in re.findall(r"<select\b.*?</select>", _menu(), flags=re.S) if re.search(r">\s*\d{4}/\d{2}\s*<", s))
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        t = _OGOL_ROTULO.get(nome, nome)
        if int(i) not in FORA and t in temps:
            saida.append((int(i), nome, t))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": t} for i, n, t in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    pedidos = set(sys.argv[1:])
    for i, nome, t in lista:
        if pedidos and nome not in pedidos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} = {t} ({i}): {len(js)} jogos", flush=True)
