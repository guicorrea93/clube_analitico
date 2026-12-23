"""Baixa a liga de Macau no ogol ("liga-de-elite-macau", id 940; as edições com o nome "liga-de-elite-de-macau-AAAA" ou
"-AAAA-AA") para data/coleta/mac-1/ogol/: a página da competição, o seletor de edições (a página de uma edição,
temporadas_liga-de-elite-de-macau.html) e o índice das edições (edicoes.json: [{id, rotulo}]).

Depois baixa o calendário das edições pedidas na linha de comando para data/coleta/mac-1/ogol/<id>.json
([{data, mandante, visitante, placar, ...}]); as páginas ficam em data/cache/ogol-mac-1/calendario_<id>_p<n>.html.
Sem nenhuma edição pedida, só o índice. O ogol corta os pedidos rápidos e responde com a página "Competições": essa
resposta não é guardada (espera e tenta de novo).

O seletor (23/12) tem as edições de 1973, 1984 e 1986 a 2026, com o rótulo de um ano só ("2021"); o nome da página às
vezes é de dois anos ("liga-de-elite-de-macau-2022-23" é a "2023"): a edição sai do ano dos jogos.

Uso: python coleta/mac-1/baixar_ogol.py [id ...]
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mac-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-mac-1"
COMPETICAO = PASTA / "competicao_liga-de-elite-macau.html"
SELETOR = PASTA / "temporadas_liga-de-elite-de-macau.html"
URL_COMPETICAO = "https://www.ogol.com.br/competicao/liga-de-elite-macau/940"
URL_SELETOR = "https://www.ogol.com.br/edicao/liga-de-elite-de-macau-2021/156846/calendario?page=1"


def pagina_boa(url: str, destino: Path, tentativas: int = 6) -> bool:
    """Baixa a página e só guarda se o título for o da liga de Macau: no corte de ritmo o ogol responde com a página
    "Competições" ou com a de outra liga (23/12: o calendário da Eredivisie 1984/85 no lugar do seletor)."""
    if destino.exists():
        return True
    for t in range(tentativas):
        try:
            b = pegar(url, None, espera=5.0)
        except Exception as e:  # 500 do ogol: espera e tenta de novo
            print(f"ogol: {e}", flush=True)
            b = None
        tit = re.search(rb"<title>([^<]*)", b or b"")
        if tit and b"Liga de Elite" in tit.group(1) and b"Macau" in tit.group(1):
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(b)
            return True
        print(f"ogol cortou ({url}); espera {60 * (t + 1)} s", flush=True)
        time.sleep(60 * (t + 1))
    return False


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], em ordem de id (só as edições: rótulo com o ano)."""
    pagina_boa(URL_COMPETICAO, COMPETICAO)
    if not pagina_boa(URL_SELETOR, SELETOR):
        return []
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): html.unescape(r).strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>([^<]+)<', t)}
    return [(i, r) for i, r in sorted(rot.items()) if i and not r.startswith("Rodada") and re.fullmatch(r"\d{4}(?:/\d{2})?", r)]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    eds = edicoes()
    if eds:
        (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "rotulo": r} for i, r in eds], ensure_ascii=False,
                                                       indent=0), encoding="utf-8")
    for ed, rot in eds:
        print(ed, rot, flush=True)
    for ed in [int(a) for a in sys.argv[1:]]:
        try:
            jogos = calendario(ed, CACHE, "calendario")
        except Exception as e:  # 500 do ogol numa edição: segue para a próxima
            print(ed, "erro", e, flush=True)
            continue
        (PASTA / f"{ed}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(ed, len(jogos), "jogos", datas[:1], datas[-1:], flush=True)
