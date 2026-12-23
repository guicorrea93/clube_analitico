"""Baixa do ogol a liga das Ilhas Marianas do Norte para data/coleta/nmi-1/ogol/ (só a pesquisa de escopo, por ora):
- a página do país (pais_marianas-setentrionais.html; o ogol chama o país de "Marianas Setentrionais"), de onde sai o
  link da competição ("/competicao/liga-das-ilhas-marianas-setentrionais/2957", achado em 23/12/2026);
- a página da competição (competicao_<nome>.html), de onde sai o link de uma edição;
- a página dessa edição, que tem o seletor de edições (temporadas_<nome>.html: "<option value="id">2025</option>");
- o índice das edições (edicoes.json: [{id, rotulo}]);
- o calendário das edições pedidas na linha de comando (<id>.json), para amostra. As páginas ficam em
  data/cache/ogol-nmi-1/calendario_<id>_p<n>.html. As 3 amostras (2008, 2019 e 2023) vieram sem jogos: todas as
  edições são "sem tabela, apenas informando o campeão";
- com --campeoes, a página de cada edição (data/cache/ogol-nmi-1/edicao_<id>.html) e o campeão que ela informa
  (campeoes.json: [{id, rotulo, campeao, equipe_id}]), para conferir a lista de campeões da RSSSF.
O ogol corta pedidos rápidos e às vezes devolve outra página: o comum (ogol.calendario) confere e tenta de novo.

Uso: python coleta/nmi-1/baixar_ogol.py [id ...] | --campeoes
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

BASE = "https://www.ogol.com.br"
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "nmi-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-nmi-1"
NOME = "liga-das-ilhas-marianas-setentrionais"


def pagina_certa(url: str, destino: Path, marca: str) -> str:
    """Baixa a página e confere o título (o ogol às vezes devolve outra página); tenta de novo, com espera."""
    for tentativa in range(5):
        t = pegar(url, destino, espera=2.5).decode("utf-8", "ignore")
        tit = re.search(r"<title>([^<]*)", t)
        if tit and marca.lower() in tit.group(1).lower():
            return t
        print("página errada:", tit.group(1) if tit else "?", "; de novo", flush=True)
        destino.unlink(missing_ok=True)
        time.sleep(20 * (tentativa + 1))
    sys.exit(f"o ogol não devolveu {url}")


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], em ordem de id."""
    pais = pagina_certa(BASE + "/pais/marianas-setentrionais", PASTA / "pais_marianas-setentrionais.html", "Marianas")
    comp = re.search(r'href="(/competicao/' + NOME + r'/\d+)"', pais)
    if not comp:
        sys.exit("não achei a competição na página do país")
    t = pagina_certa(BASE + comp.group(1), PASTA / f"competicao_{NOME}.html", "Marianas")
    ed = re.search(r'href="(/edicao/[^"]*marianas[^"]*/\d+)"', t)
    if not ed:
        sys.exit("não achei uma edição na página da competição")
    print("edição do seletor:", ed.group(1), flush=True)
    t = pagina_certa(BASE + ed.group(1), PASTA / f"temporadas_{NOME}.html", "Marianas")
    rot = {int(i): html.unescape(r).strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>([^<]+)<', t)}
    # o seletor também tem as rodadas ("Rodada 1"): ficam só as edições (rótulo com o ano)
    return [(i, r) for i, r in sorted(rot.items()) if i and not r.startswith("Rodada") and re.search(r"\d\d$", r)]


def campeoes(eds: list[tuple[int, str]]) -> list[dict]:
    """O campeão de cada edição (o quadro "Campeão" da página da edição)."""
    saida = []
    for ed, rot in eds:
        t = pagina_certa(f"{BASE}/edicao/-/{ed}", CACHE / f"edicao_{ed}.html", "Marianas")
        m = re.search(r">Campe.o</h2>.*?href=\"/equipe/([^/\"]+)/(\d+)[^\"]*\".*?class=\"first_name\">\s*([^<]+?)\s*<", t, flags=re.S)
        saida.append({"id": ed, "rotulo": rot, "campeao": html.unescape(m.group(3)) if m else None,
                      "equipe_id": int(m.group(2)) if m else None})
        print(ed, rot, saida[-1]["campeao"], flush=True)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:] == ["--campeoes"]:
        eds = [(x["id"], x["rotulo"]) for x in json.loads((PASTA / "edicoes.json").read_text(encoding="utf-8"))]
        (PASTA / "campeoes.json").write_text(json.dumps(campeoes(eds), ensure_ascii=False, indent=0), encoding="utf-8")
        sys.exit()
    eds = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "rotulo": r} for i, r in eds], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    for ed, rot in eds:
        print(ed, rot, flush=True)
    for ed in [int(a) for a in sys.argv[1:]]:
        jogos = calendario(ed, CACHE, "calendario")
        (PASTA / f"{ed}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(ed, len(jogos), "jogos", datas[:1], datas[-1:], flush=True)
