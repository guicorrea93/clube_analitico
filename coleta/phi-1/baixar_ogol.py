"""Baixa do ogol a liga das Filipinas ("Philippines League"; a edição 2025/26 é a 220734, achada pela página do país,
/pais/filipinas) para data/coleta/phi-1/ogol/.

Sem argumentos (fase de escopo): só salva a página da edição 2025/26 com o seletor de temporadas
(ogol/temporadas_philippines-league.html: "<option value="220734">2025/26"), a página da competição
(ogol/competicao_<nome>.html) e o índice das edições do seletor (ogol/seletor.json: [{id, rotulo}]).
Com ids: baixa o calendário dessas edições para ogol/<id>.json e escreve o índice ogol/edicoes.json
([{id, rotulo, jogos, primeira, ultima}]). As páginas de calendário ficam em data/cache/ogol-phi-1/calendario_<id>_p<n>.html.

As edições da PFL baixadas: 121459 (2017: o ogol só tem a Final Series), 126453 (2018), 140583 (2019; a primeira vez
veio só a página 1, e a segunda deu os 84 jogos), 150979 (2020), 179386 ("2023" = 2022/23: vazia), 187260 (2024),
190353 (2024/25) e 220734 ("2026" = 2025/26). As de 2010 a 2016 são a UFL (fora do escopo); a 66504 e a 41330 foram as
amostras da fase de escopo. O ogol limita o ritmo: quando uma página falha, rode de novo só aquele id.

Uso: python coleta/phi-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "phi-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-phi-1"
SELETOR = PASTA / "temporadas_philippines-league.html"
EDICAO = "https://www.ogol.com.br/edicao/philippines-league-2025-26/220734"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)] em ordem de temporada; salva também a página da competição."""
    t = pegar(EDICAO, SELETOR).decode("utf-8", "replace")
    m = re.search(r'href="(/competicao/[a-z0-9-]+/\d+)"', t)
    if m:
        pegar("https://www.ogol.com.br" + m.group(1), PASTA / ("competicao_" + m.group(1).split("/")[2] + ".html"))
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}(?:/\d{2})?)<', t)}
    return sorted(rot.items(), key=lambda kv: kv[1])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    lista = edicoes()
    (PASTA / "seletor.json").write_text(json.dumps([{"id": i, "rotulo": r} for i, r in lista], ensure_ascii=False,
                                                   indent=0), encoding="utf-8")
    print(len(lista), "edições no seletor:", ", ".join(f"{r} ({i})" for i, r in lista), flush=True)
    so = {int(a) for a in sys.argv[1:]}
    if so:
        indice_arq = PASTA / "edicoes.json"
        indice = {e["id"]: e for e in json.loads(indice_arq.read_text(encoding="utf-8"))} if indice_arq.exists() else {}
        for ed, rot in lista:
            if ed not in so:
                continue
            jogos = calendario(ed, CACHE, "calendario")
            (PASTA / f"{ed}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
            datas = sorted(j["data"] for j in jogos if j.get("data"))
            indice[ed] = {"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                          "ultima": datas[-1] if datas else None}
            print(ed, rot, len(jogos), "jogos", indice[ed]["primeira"], indice[ed]["ultima"], flush=True)
        indice_arq.write_text(json.dumps(sorted(indice.values(), key=lambda e: e["rotulo"]), ensure_ascii=False,
                                         indent=0), encoding="utf-8")
