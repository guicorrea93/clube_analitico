"""Baixa o calendário de cada edição do campeonato de Maurício no ogol ("Campeonato das Maurícias") para
data/coleta/mri-1/ogol/<id>.json.

As edições vêm do seletor da página da competição (ogol.com.br/competicao/campeonato-das-mauricias), guardada em
data/coleta/mri-1/ogol/competicao.html. O seletor vai de "1934/35" a "2027" (83 edições), com rótulos que não seguem os
da RSSSF: até "2010/11" o ano civil vem como o ano anterior mais o ano ("1934/35" é a 1935, "2009/10" a 2010, "2010/11"
a 2011); no fim, "2023/24" é a 2024, "2025" a 2024/25, "2026" a 2025/26 e "2027" a 2026/27; não há a 2019/20. Só há jogos
de 2016/17 em diante (de "1934/35" a "2015/16" o calendário vem vazio, visto em 24/12/2026): ROTULO liga o id de cada
edição com jogos à temporada do pacote. As páginas de calendário ficam em data/cache/ogol-mri-1/ (o agente 1 tira os
caches do git).

O ogol às vezes devolve a página de outra competição (o canonical aponta para Setúbal, Chinese FA Cup, Eerste Klasse,
Liga Romena...): a página da competição é conferida pelo canonical e o calendário pelo id da edição (ogol.calendario),
com novas tentativas e pausa.

Uso: python coleta/mri-1/baixar_ogol.py [temporada ...]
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
PASTA = RAIZ / "data" / "coleta" / "mri-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-mri-1"
URL = "https://www.ogol.com.br/competicao/campeonato-das-mauricias"
# id da edição do ogol -> temporada do pacote (as edições com jogos; a 2026/27, 227284, está em andamento e fica de fora)
ROTULO = {102482: "2016/17", 125218: "2017/18", 133459: "2018/19", 187174: "2020/21", 186351: "2022/23",
          187173: "2024", 192957: "2024/25", 212794: "2025/26"}


def competicao() -> str:
    """Página da competição (com o seletor de edições), conferida pelo canonical."""
    arq = PASTA / "competicao.html"
    for tentativa in range(5):
        t = (pegar(URL, arq, espera=2.5) or b"").decode("utf-8", "ignore")
        if 'rel="canonical" href="https://www.ogol.com.br/competicao/campeonato-das-mauricias"' in t and "id_edicao" in t:
            return t
        arq.unlink(missing_ok=True)   # página de outra competição ou "Competições" (limite de ritmo): de novo
        time.sleep(20 * (tentativa + 1))
    raise SystemExit("o ogol não devolveu a página da competição")


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, nome no seletor, temporada do pacote)] das edições com jogos."""
    t = competicao()
    sel = next(s for s in re.findall(r"<select\b.*?</select>", t, flags=re.S) if "id_edicao" in s)
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if int(i) in ROTULO:
            saida.append((int(i), nome, ROTULO[int(i)]))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": t, "ano_inicio": int(t[:4])}
                                                    for i, n, t in lista], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, nome, temp in lista:
        if alvo and temp not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{temp.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{temp} {nome} ({i}): {len(js)} jogos", flush=True)
