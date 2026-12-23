"""Baixa o calendário de cada edição do campeonato nacional de Cabo Verde no ogol ("Liga Cabo Verde") para
data/coleta/cpv-1/ogol/<id>.json.

As edições vêm do seletor da página da competição (ogol.com.br/competicao/liga-cabo-verde/762; o link da edição 2026,
/edicao/campeonato-nacional-cabo-verde-2026/207866, cai nela), guardada em data/coleta/cpv-1/ogol/competicao_lcv.html.
O seletor vai de 1976 a 2026, pelo ano civil, como o pacote; o ogol só tem os jogos de 2009 em diante (de 1976 a 2008 as
edições existem, mas sem nenhum jogo; visto em 22/12/2026). 2020 e 2021 (canceladas) ficam de fora. As páginas de
calendário ficam em data/cache/ogol-cpv-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira os caches do git); o comum
(ogol.calendario) confere que a página devolvida é o calendário da edição pedida (o ogol às vezes devolve outra
competição) e tenta de novo com pausa.

Uso: python coleta/cpv-1/baixar_ogol.py [ano ...]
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
PASTA = RAIZ / "data" / "coleta" / "cpv-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-cpv-1"
ULTIMO = 2026   # a última temporada terminada (2026)
PRIMEIRO = 2009   # a primeira com os jogos
FORA = {2020, 2021}   # canceladas, sem jogos (decisão do Guilherme, 23/12/2026)


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano)] até a última temporada terminada."""
    arq = PASTA / "competicao_lcv.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/competicao/liga-cabo-verde/762", arq)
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
