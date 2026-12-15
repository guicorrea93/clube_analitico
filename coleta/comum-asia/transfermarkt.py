"""Datas dos jogos pela página "gesamtspielplan" do transfermarkt, comum às ligas da Ásia (revisão de 03/12/2026:
IRN1-002, UAE1-006, KSA1-005; o ogol grava o dia seguinte nos jogos da noite).

As páginas ficam em data/cache/tm-<slug>/<saison_id>.html (saison_id = ano em que a temporada começa; vieram do cache
da revisão, data/cache/revisao/ASI/, e não vão para o git); `python coleta/comum-asia/transfermarkt.py <slug>` extrai os
jogos para data/coleta/<slug>/transfermarkt/<saison_id>.json, que vai. O leitor é o da revisão (revisao/ASI/tm.py).

Os nomes do transfermarkt são ligados aos do pacote por votos: jogo do transfermarkt com a mesma data (ou 1 dia de
diferença) e o mesmo placar de um jogo do pacote dá um voto a cada par de nomes; vale o mais votado.

Uso: datas(slug, fim, jogos) -> {(mandante, visitante): data do transfermarkt} para os jogos do pacote (dicts com
"mandante", "visitante", "gm", "gv", "data") cujo par aparece uma vez só na página; jogos(slug, fim, jogos) -> o mesmo,
com o jogo inteiro do transfermarkt ({"data", "gm", "gv", ...}), para conferir o placar antes de trocar a data.
"""
from __future__ import annotations

import collections
import datetime
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent


def ler(caminho: Path) -> list[dict]:
    """[{data, m, v, gm, gv, rodada}] da página gesamtspielplan (o leitor da revisão, revisao/ASI/tm.py)."""
    s = caminho.read_text(encoding="utf-8", errors="replace")
    out = []
    for bloco in re.split(r'<div class="content-box-headline">', s)[1:]:
        m = re.match(r"\s*([^<]+)</div>", bloco)
        rot = m.group(1).strip() if m else ""
        mr = re.match(r"(\d+)\.Matchday", rot)
        rodada = int(mr.group(1)) if mr else None
        data = None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r"datum/(\d{4}-\d{2}-\d{2})", tr)
            if md:
                data = md.group(1)
            casa = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'class="ergebnis-link"[^>]*>([^<]+)</a>', tr)
            if casa and fora and res:
                mm = re.match(r"(\d+):(\d+)", res.group(1).strip())
                out.append({"data": data, "m": html.unescape(casa[0]), "v": html.unescape(fora[0]), "rodada": rodada,
                            "gm": int(mm.group(1)) if mm else None, "gv": int(mm.group(2)) if mm else None})
    return out


def _perto(a: str | None, b: str | None, dias: int) -> bool:
    return bool(a and b) and abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days) <= dias


def datas(slug: str, fim: int, jogos_: list[dict]) -> dict[tuple[str, str], str]:
    return {par: t["data"] for par, t in jogos(slug, fim, jogos_).items()}


def jogos(slug: str, fim: int, jogos: list[dict]) -> dict[tuple[str, str], dict]:
    arq = RAIZ / "data" / "coleta" / slug / "transfermarkt" / f"{fim - 1}.json"
    if not arq.exists():
        return {}
    tm = [t for t in json.loads(arq.read_text(encoding="utf-8")) if t["data"]]
    votos = collections.defaultdict(collections.Counter)
    for t in tm:
        for j in jogos:
            if (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and _perto(t["data"], j["data"], 1):
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}
    por_par = collections.defaultdict(list)
    for t in tm:
        por_par[(mapa.get(t["m"]), mapa.get(t["v"]))].append(t)
    return {par: ts[0] for par, ts in por_par.items() if None not in par and len(ts) == 1}


if __name__ == "__main__":
    for slug in sys.argv[1:]:
        saida = RAIZ / "data" / "coleta" / slug / "transfermarkt"
        saida.mkdir(parents=True, exist_ok=True)
        for arq in sorted((RAIZ / "data" / "cache" / f"tm-{slug}").glob("*.html")):
            jogos = ler(arq)
            (saida / f"{arq.stem}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
            print(slug, arq.stem, len(jogos), "jogos")
