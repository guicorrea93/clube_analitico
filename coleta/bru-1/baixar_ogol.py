"""Pesquisa de escopo no ogol, para data/coleta/bru-1/ogol/:
- a página do DPMM (equipe 13959, já no banco pela liga de Singapura), para achar o país;
- a página do país (pais_brunei.html) e a da competição da 1ª divisão;
- a página de uma edição com o seletor de edições (edicoes_seletor.json: [{id, rotulo}]);
- o calendário de duas edições de amostra (<id>.json; páginas em data/cache/ogol-bru-1/).

Na montagem do pacote, o passo "amostra" baixou o calendário de todas as edições do seletor de 2002 a 2025/26 (as que têm
jogos estão em fontes.OGOL_EDICAO: 78517, 125418, 140555, 150100, 159662, 174008, 189436 e 206434; as outras vêm
vazias).

Uso: python coleta/bru-1/baixar_ogol.py [passo]
  passo "pais" (padrão): equipe e país; "competicao <url relativa>": competição e seletor;
  "amostra <id> ...": calendários.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "bru-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-bru-1"
BASE = "https://www.ogol.com.br"


def links(arq: Path, padrao: str) -> list[str]:
    t = arq.read_text(encoding="utf-8", errors="replace")
    return sorted(set(re.findall(padrao, t)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    passo = sys.argv[1] if len(sys.argv) > 1 else "pais"
    if passo == "pais":
        eq = PASTA / "equipe_dpmm_13959.html"
        pegar(BASE + "/equipe/dpmm-fc/13959", eq, espera=2.5)
        paises = [p for p in links(eq, r'href="(/pais/[a-z-]*brunei[a-z-]*/\d+)') ]
        print("país:", paises)
        if paises:
            pa = PASTA / "pais_brunei.html"
            pegar(BASE + paises[0], pa, espera=2.5)
            for l in links(pa, r'href="(/(?:competicao|edicao)/[^"]+)"'):
                print(l)
    elif passo == "competicao":
        url = sys.argv[2]
        nome = re.sub(r"[^\w-]+", "_", url.strip("/"))
        arq = PASTA / f"{nome}.html"
        pegar(BASE + url, arq, espera=2.5)
        t = arq.read_text(encoding="utf-8", errors="replace")
        print("título:", re.search(r"<title>([^<]*)", t).group(1) if "<title>" in t else "?")
        # só as edições (rótulo "Liga Brunei 2016", "Super League 18/19"); o seletor de rodadas fica de fora
        eds = [{"id": int(i), "rotulo": r.strip()}
               for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*((?:Liga Brunei|Brunei Super League|Super League)'
                                      r' \d{2,4}(?:/\d{2,4})?)\s*<', t)]
        if eds:
            (PASTA / "edicoes_seletor.json").write_text(json.dumps(eds, ensure_ascii=False, indent=0), encoding="utf-8")
        print(len(eds), "edições:", eds)
        for l in links(arq, r'href="(/edicao/[^"]+/\d+)"')[:40]:
            print(l)
    elif passo == "amostra":
        for ed in map(int, sys.argv[2:]):
            jogos = calendario(ed, CACHE, "calendario")
            (PASTA / f"{ed}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
            datas = sorted(j["data"] for j in jogos if j.get("data"))
            print(ed, len(jogos), "jogos", datas[:1], datas[-1:], flush=True)
