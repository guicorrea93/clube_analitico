"""Baixa o calendário de cada edição do campeonato do Zimbábue no ogol ("Liga do Zimbabué") para
data/coleta/zim-1/ogol/<id>.json.

As edições vêm do menu da 1ª página do calendário da edição 2026 (ogol.com.br/edicao/-/212795/calendario), guardada em
data/coleta/zim-1/ogol/competicao_zim.html (a competição é ogol.com.br/competicao/liga-do-zimbabue/714; a página da
edição devolveu outra competição em 23/12/2026, e a da competição não tem o menu). O menu vai de
1962 a 2026 com buracos (2019 não existe: o "2020" do ogol, id 141469, é a temporada de 2019, "Premier Soccer League
2019", jogos de 29/03 a 13/12/2019); o ogol só tem os jogos de 2008 a 2019 e de 2023 a 2026 (o "2021" e o "2022" existem
sem nenhum jogo; 2007 e antes também sem jogos; visto em 23/12/2026). As páginas de calendário ficam em
data/cache/ogol-zim-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/zim-1/baixar_ogol.py [ano ...]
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
PASTA = RAIZ / "data" / "coleta" / "zim-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-zim-1"
ULTIMO = 2026   # a última temporada terminada (2026, de ano civil, acabou em 25/11/2026)
PRIMEIRO = 2008   # a primeira com os jogos no ogol


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano)] de PRIMEIRO até a última temporada terminada."""
    arq = PASTA / "competicao_zim.html"
    # o ogol às vezes responde com a página "Competições" (limite de ritmo) ou com outra competição: só vale o calendário
    # com o id da edição no canonical; senão apaga, espera e tenta de novo
    for tentativa in range(6):
        t = (pegar("https://www.ogol.com.br/edicao/-/212795/calendario?page=1", arq) or b"").decode("utf-8", "ignore")
        if "<title>Calend" in t and re.search(r'rel="canonical"[^>]*/212795/', t):
            break
        arq.unlink(missing_ok=True)
        time.sleep(20 * (tentativa + 1))
    else:
        raise SystemExit("o ogol não devolveu a página da edição 2026 (212795)")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*<', sel):
        if not re.fullmatch(r"\d{4}", nome):
            continue
        ano = int(nome)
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
