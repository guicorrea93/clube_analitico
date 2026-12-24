"""Baixa o calendário de cada edição do campeonato de Seicheles no ogol ("Liga Seicheles", competição 1833) para
data/coleta/sey-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2022/23 (ogol.com.br/edicao/seypearl-premier-league-2023/184236), guardada em
data/coleta/sey-1/ogol/competicao.html (só vale a página cujo canonical é a própria edição: o ogol às vezes devolve a
de outra competição). O menu vai de "1978/79" a "2026/27" e, até 2018, rotula o ano civil com um ano a menos ("2009/10"
é a temporada de 2010; o slug é "liga-seicheles-2010"); de 2019/20 em diante os rótulos são os da temporada. Faltam
2023/24, 2024/25 e 2025/26. Há dois "2017/18": o 130832 (barclays-league-division-one-2018, com os jogos de 2018) e o
130527 (liga-seicheles-2018, vazio). O ogol só tem jogos de 2010 a 2013, 2017, 2018, 2019/20, 2021/22 (só o
Championship Playoff) e 2022/23 (só a National Champions League) (visto em 24/12/2026): só as edições de 2010 em diante
são baixadas. As páginas de calendário ficam em data/cache/ogol-sey-1/calendario_<temporada>_<id>_p<n>.html (o agente 1
tira os caches do git).

Uso: python coleta/sey-1/baixar_ogol.py [temporada ...]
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
PASTA = RAIZ / "data" / "coleta" / "sey-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-sey-1"
MENU = "https://www.ogol.com.br/edicao/seypearl-premier-league-2023/184236"
# temporada do pacote -> rótulo do menu do ogol (até 2018 o rótulo é o ano anterior e o ano: "2009/10" = 2010)
ROTULO = {str(a): f"{a - 1}/{a % 100:02d}" for a in range(2010, 2019)}
ROTULO.update({t: t for t in ("2019/20", "2020/21", "2021/22", "2022/23", "2023/24", "2024/25", "2025/26")})
# rótulo repetido no menu: a edição com os jogos
PREFERE = {"2017/18": 130832}


def _menu() -> str:
    arq = PASTA / "competicao.html"
    for tentativa in range(5):
        t = (pegar(MENU, arq, espera=2.5) or b"").decode("utf-8", "ignore")
        if re.search(r'rel="canonical" href="[^"]*/184236"', t):
            return t
        arq.unlink(missing_ok=True)   # página de outra competição: apaga, espera e tenta de novo
        time.sleep(15 * (tentativa + 1))
    raise SystemExit("o ogol não devolveu a página da edição 184236")


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, rótulo do menu, temporada do pacote)] das temporadas de ROTULO que o menu tem."""
    sel = re.findall(r"<select\b.*?</select>", _menu(), flags=re.S)[0]
    por_rotulo: dict[str, list[int]] = {}
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        por_rotulo.setdefault(nome, []).append(int(i))
    saida = []
    for temp, rot in ROTULO.items():
        ids = por_rotulo.get(rot, [])
        if not ids:
            continue
        i = PREFERE.get(rot) if len(ids) > 1 else ids[0]
        assert i in ids, (rot, ids)
        saida.append((i, rot, temp))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": t} for i, n, t in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, nome, temp in lista:
        if alvo and temp not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{temp.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{temp} {nome} ({i}): {len(js)} jogos", flush=True)
