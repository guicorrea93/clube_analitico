"""Baixa o calendário de cada edição do campeonato do Chade no ogol ("Campeonato do Chade", competição 2991) para
data/coleta/cha-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2023 (ogol.com.br/edicao/-/184133), guardada em
data/coleta/cha-1/ogol/competicao.html (o canonical dela é ogol.com.br/competicao/campeonato-do-chade; a página da
competição pelo id às vezes devolve outra competição, como a AF Setúbal ou o futsal). O menu tem 33 edições, de 1962 a
2023, pelo ano do fim ("1962" é a 1961/62); não tem a 2014/15 nem a 2025/26. Só têm jogos (visto em 24/12/2026) a 2013 (1,
a final), a 2018 (34), a 2019 (31, com o mês errado: outubro no lugar de junho), a 2020 (31), a 2022 (31) e a 2023 (31);
a 2021 é "Não Disputada". Baixamos as edições de 2013 em diante que são do pacote (a 2016 vem vazia). As páginas de
calendário ficam em data/cache/ogol-cha-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/cha-1/baixar_ogol.py [ano ...]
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
PASTA = RAIZ / "data" / "coleta" / "cha-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-cha-1"
PRIMEIRO = 2013   # a primeira edição do ogol com jogos (a final de 2013)
DO_PACOTE = {2013, 2016, 2018, 2019, 2020, 2022, 2023}   # (2021 não foi disputada: fora, decisão do Guilherme)


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano)] das edições do pacote."""
    arq = PASTA / "competicao.html"
    for _ in range(4):
        if not arq.exists():
            pegar("https://www.ogol.com.br/edicao/-/184133", arq, espera=3)
        t = arq.read_text(encoding="utf-8", errors="ignore")
        if "campeonato-do-chade" in t and re.search(r"<title>Campeonato do Chade", t):
            break
        arq.unlink(missing_ok=True)   # veio outra competição: tenta de novo
    else:
        raise SystemExit("o ogol não devolveu a página da edição 2023 do Campeonato do Chade")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        ano = int(nome)
        if ano >= PRIMEIRO and ano in DO_PACOTE:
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
