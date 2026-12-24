"""Baixa o calendário de cada edição do campeonato de São Tomé e Príncipe no ogol ("Liga São Tomé e Príncipe") para
data/coleta/stp-1/ogol/<id>.json.

As edições vêm do seletor da página da edição 2026 (ogol.com.br/edicao/campeonato-santomense-2026/207868, cujo canonical é
a competição /competicao/liga-sao-tome-e-principe), guardada em data/coleta/stp-1/ogol/edicao_2026.html. O seletor vai
de 1977 a 2019 e de 2022 a 2026, pelo ano civil (inclui anos sem campeonato; faltam 2020 e 2021): o "2009" é a 2009/10 e
o "2022" é a 2021/22 (edicoes._OGOL_ROTULO). O ogol só tem jogos da fase nacional de 2013 em diante (de 1977 a 2012 as
edições existem, mas sem jogos; visto em 24/12/2026): baixa de 2009 em diante. As edições de 2024 a 2026 trazem também as
ligas das ilhas (cerca de 190 jogos cada): só a final casa com a RSSSF. As páginas de calendário ficam em
data/cache/ogol-stp-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira os caches do git); o comum (ogol.calendario)
confere que a página devolvida é o calendário da edição pedida (o ogol às vezes devolve outra competição) e tenta de novo
com pausa.

Uso: python coleta/stp-1/baixar_ogol.py [ano ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "stp-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-stp-1"
ULTIMO = 2026   # a última temporada terminada (2026)
PRIMEIRO = 2009   # o "2009" do ogol é a 2009/10; os jogos só começam em 2013
FORA = {2010}   # o "2010" do ogol: não houve campeonato (a 2009/10 é o "2009")


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano)] até a última temporada terminada."""
    arq = PASTA / "edicao_2026.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/edicao/campeonato-santomense-2026/207868", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        ano = int(nome)
        if PRIMEIRO <= ano <= ULTIMO and ano not in FORA:
            saida.append((int(i), nome, ano))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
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
