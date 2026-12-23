"""Baixa o calendário de cada edição do campeonato da Namíbia no ogol ("Liga Namibiana", id 2090) para
data/coleta/nam-1/ogol/<id>.json.

As edições vêm do seletor da página da competição (ogol.com.br/competicao/liga-namibiana), guardada em
data/coleta/nam-1/ogol/competicao.html. O seletor vai de 1986/87 a 2024/25, sempre com rótulo de duas metades; não tem
2016/17, 2023/24 nem 2025/26 (visto em 23/12/2026). Os slugs das edições mudam ("namibia-premier-league-2019" é a
2018/19); o calendário vai pelo id. Só entram as edições cujo rótulo é uma temporada do pacote (as de ano civil, 1985 a
2000, não têm par no ogol, que rotula tudo em duas metades e só tem jogos de 2012/13 em diante). As páginas de
calendário ficam em data/cache/ogol-nam-1/calendario_<temporada>_<id>_p<n>.html (o agente 1 tira os caches do git).
O ogol limita o ritmo e às vezes devolve outra competição: o comum (ogol.calendario) confere o id e tenta de novo, e
este script espera mais entre as edições.

Uso: python coleta/nam-1/baixar_ogol.py [temporada ...]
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
PASTA = RAIZ / "data" / "coleta" / "nam-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-nam-1"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo no seletor)] das edições que são temporadas do pacote."""
    from edicoes import EDICOES
    temporadas = {e.temporada for e in EDICOES}
    arq = PASTA / "competicao.html"
    for tentativa in range(5):
        if not arq.exists():
            pegar("https://www.ogol.com.br/competicao/liga-namibiana", arq)
        t = arq.read_text(encoding="utf-8", errors="ignore")
        # (o ogol às vezes devolve outra competição, visto em 23/12/2026: o Campeonato Gaúcho 1980; vale o canonical)
        can = re.search(r'rel="canonical" href="([^"]+)"', t)
        if can and re.search(r"/(competicao/liga-namibiana|edicao/[^/]*namib[^/]*/\d+)", can.group(1)):
            break
        arq.unlink()
        time.sleep(60 * (tentativa + 1))
    else:
        raise SystemExit("o ogol não devolveu a página da Liga Namibiana")
    sel = re.findall(r'<select name="id".*?</select>', t, flags=re.S)[0]
    return [(int(i), nome) for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel)
            if nome in temporadas]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": int(n[:4])} for i, n in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, nome in lista:
        if alvo and nome not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
        time.sleep(10)
