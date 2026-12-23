"""Pesquisa de escopo no ogol: a liga da Coreia do Norte ("campeonato-da-coreia-do-norte", id 3037).

Salva em data/coleta/prk-1/ogol/:
- competicao_campeonato-da-coreia-do-norte.html (o perfil da competição: campeões por ano);
- temporadas_<nome>.html (a página de uma edição, com o seletor de edições: <option value="id">rótulo</option>);
- edicoes_seletor.json ([{id, rotulo}] do seletor).
Com ids na linha de comando, baixa também o calendário dessas edições (amostra) para ogol/<id>.json; as páginas de
calendário ficam em data/cache/ogol-prk-1/.

Uso: python coleta/prk-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "prk-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-prk-1"
COMPETICAO = PASTA / "competicao_campeonato-da-coreia-do-norte.html"


def seletor() -> list[dict]:
    """[{id, rotulo}] pelo seletor de edições de uma página de edição (a 1ª ligada no perfil da competição)."""
    t = pegar("https://www.ogol.com.br/competicao/campeonato-da-coreia-do-norte/3037", COMPETICAO, espera=2.5)
    t = (t or b"").decode("utf-8", "replace")
    # a edição 2025 (a 2024/25, terminada): a 2026 (a 2025/26) pode vir sem o seletor completo
    edicao = re.search(r'href="(/edicao/(campeonato-da-coreia-do-norte-2025)/(\d+))"', t) or re.search(r'href="(/edicao/([^"/]+)/(\d+))"', t)
    if not edicao:
        print("AVISO: o perfil da competição não tem link de edição", flush=True)
        return []
    arq = PASTA / f"temporadas_{edicao.group(2)}.html"
    p = pegar("https://www.ogol.com.br" + edicao.group(1), arq, espera=2.5)
    p = (p or b"").decode("utf-8", "replace")
    if "<title>Compet" in p:   # o ogol devolveu a página "Competições" (limite de ritmo): apaga para tentar depois
        arq.unlink(missing_ok=True)
        print("AVISO: o ogol não devolveu a página da edição; rode de novo mais tarde", flush=True)
    return [{"id": int(i), "rotulo": r.strip()} for i, r in re.findall(r'<option value="(\d+)"[^>]*>([^<]+)<', p)
            if re.match(r"\s*\d{4}", r)]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    eds = seletor()
    (PASTA / "edicoes_seletor.json").write_text(json.dumps(eds, ensure_ascii=False, indent=0), encoding="utf-8")
    for e in eds:
        print(e["id"], e["rotulo"], flush=True)
    for a in sys.argv[1:]:
        CACHE.mkdir(parents=True, exist_ok=True)
        jogos = calendario(int(a), CACHE, "calendario")
        (PASTA / f"{a}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(a, len(jogos), "jogos", datas[:1], datas[-1:], flush=True)
