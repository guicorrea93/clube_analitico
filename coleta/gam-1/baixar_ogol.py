"""Baixa o calendário de cada edição do campeonato da Gâmbia no ogol ("Campeonato da Gâmbia") para
data/coleta/gam-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2025/26 (ogol.com.br/edicao/campeonato-da-gambia-2025-26/211298), guardada
em data/coleta/gam-1/ogol/competicao.html (o canonical é ogol.com.br/competicao/campeonato-da-gambia). O menu vai de
1965/66 a "2027", todas em duas metades: o ogol chama de "2020/21" a 2021 da RSSSF e de "2022/23" a 2023 (ver
edicoes._OGOL_ROTULO). A pesquisa de 23/12/2026 viu 0 jogos de 2008/09 a 2016/17 (antes, só o campeão); baixamos de
2016/17 a 2025/26: todos os jogos de 2017/18 a 2025/26 (o menu não tem a 2019/20), 0 em 2016/17 (visto em 23/12/2026,
em três rodadas de download: o ogol devolveu a página "Competições" ou outra edição várias vezes). As páginas de calendário ficam em data/cache/ogol-gam-1/calendario_<rótulo>_<id>_p<n>.html (o agente 1
tira os caches do git). O ogol às vezes devolve a página de outra competição: o comum (ogol.calendario) confere o link
da edição e tenta de novo, com pausa; a edição que não vem fica incompleta, com aviso.

Uso: python coleta/gam-1/baixar_ogol.py [rótulo ...]   (ex.: 2025/26)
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
PASTA = RAIZ / "data" / "coleta" / "gam-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-gam-1"
PRIMEIRO = 2016   # 2016/17: a primeira baixada (0 jogos na pesquisa)
ULTIMO = 2025     # 2025/26: a última temporada terminada (a "2027" do menu está em andamento)
URL = "https://www.ogol.com.br/edicao/campeonato-da-gambia-2025-26/211298"


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, rótulo no menu, ano de início)] de PRIMEIRO a ULTIMO. A página tem de ser a do Campeonato da Gâmbia (o
    canonical "competicao/campeonato-da-gambia"): outra competição é apagada e baixada de novo."""
    arq = PASTA / "competicao.html"
    for tentativa in range(8):
        if not arq.exists():
            pegar(URL, arq, espera=2.5)
        t = arq.read_text(encoding="utf-8", errors="ignore") if arq.exists() else ""
        if "competicao/campeonato-da-gambia" in t and "211298" in t and re.search(r"<select\b[^>]*name=\"id\"", t):
            break
        arq.unlink(missing_ok=True)
        time.sleep(15 * (tentativa + 1))
    else:
        raise SystemExit("o ogol não devolveu a página da edição 2025/26 do Campeonato da Gâmbia")
    sel = re.findall(r"<select\b[^>]*name=\"id\".*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if not re.match(r"\d{4}", nome):
            continue
        ano = int(nome[:4])
        if "/" in nome and PRIMEIRO <= ano <= ULTIMO:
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
