"""Baixa as fontes do campeonato samarinês (smr-1), 1985/86 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/smr-1/):
  rsssf  RSSSF: campeões (tabless/sanmchamp.html) e a página de cada temporada (tabless/sanm86.html ... sanm09.html, com
         sanm00 = 1999/2000, e sanm2010.html ... sanm2026.html).
  wiki   Wikipédia em inglês: o artigo de cada temporada ("1985–86 Campionato Sammarinese di Calcio" ... "2025–26 ...", com
         "1999–2000"), com os modelos de tabela que ele chamar, e o artigo da liga. Em lotes de 40 títulos por chamada da
         API, com espera longa no 429 (muitos agentes ao mesmo tempo).
  links  os redirecionamentos dos links de clube das tabelas e matrizes (para a identidade 1).
  ogol   ogol (zerozero, "liga-sao-marino"): calendário das edições desde 2008/09 (as de antes vêm vazias), pelo id da
         edição (OGOL_ID em edicoes.py). Páginas em data/cache/ogol-smr-1/.
  artilheiros  (ajuste de 25/12/2026) as fontes dos artilheiros: os artigos de cada temporada na Wikipédia em italiano
         ("Campionato sammarinese di calcio 1985-1986" a "... 2011-2012" e "Campionato Sammarinese 2012-2013" em diante;
         a ficha e a "Classifica marcatori"), em wikipedia-it/; as estatísticas de
         cada edição do ogol (ogol/artilheiros/) e a lista do transfermarkt (SMR1, em transfermarkt/), lidas por
         coleta/and-1/artilheiros_fontes.py. A lista "Top scorers" do artigo da liga em inglês já vem com o wiki.
A ESPN ("smr.1" responde 400) e o football-data não têm a liga samarinesa.

Uso: python coleta/smr-1/baixar.py rsssf wiki links ogol artilheiros
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, OGOL_ID, TEMPORADAS, rsssf_nome, rsssf_url, wiki_titulo  # noqa: E402

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tabless/sanmchamp.html", DADOS / "rsssf" / "sanmchamp.html", espera=2.5)
    print(f"rsssf sanmchamp: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        d = pegar(rsssf_url(t), DADOS / "rsssf" / f"{rsssf_nome(t)}.html", espera=2.5)
        print(f"rsssf {rsssf_nome(t)}: {len(d or b'')} bytes", flush=True)


def _api(params: dict) -> dict:
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(params, format="json", formatversion=2))
    for tentativa in range(12):   # 429: espera 90 s e tenta de novo (nunca desiste no primeiro erro)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                res = json.loads(r.read())
            time.sleep(3)
            return res
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 11:
                raise
            print(f"   429, espera {90 + 30 * tentativa} s", flush=True)
            time.sleep(90 + 30 * tentativa)
    raise RuntimeError("API")


def _lote(titulos: list[str]) -> dict[str, str | None]:
    """Wikitexto de até 40 títulos numa chamada: título pedido -> texto (None se não existe)."""
    res: dict[str, str | None] = {}
    for i in range(0, len(titulos), 40):
        parte = titulos[i:i + 40]
        d = _api({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main", "redirects": 1,
                  "titles": "|".join(parte)})["query"]
        para = {x["from"]: x["to"] for x in d.get("normalized", []) + d.get("redirects", [])}
        pags = {p["title"]: p for p in d["pages"]}
        for t in parte:
            alvo = t
            while alvo in para:
                alvo = para[alvo]
            p = pags.get(alvo)
            res[t] = None if p is None or p.get("missing") else p["revisions"][0]["slots"]["main"]["content"]
    return res


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = ["Campionato Sammarinese di Calcio"] + [wiki_titulo(t) for t in TEMPORADAS]
    falta = [t for t in titulos if not (pasta / f"{t}.wiki").exists()]
    for t, txt in _lote(falta).items():
        if txt is None:
            print(f"wiki: não achei '{t}'", flush=True)
            continue
        (pasta / f"{t}.wiki").write_text(txt, encoding="utf-8")
        print(f"wiki {t}: {len(txt)}", flush=True)
    # os modelos de tabela e de resultados que os artigos chamam ("{{2005–06 Campionato Sammarinese di Calcio table}}")
    pedidos: dict[str, tuple[str, int]] = {}
    padrao = r"\{\{\s*((?:Template:)?\d{4}(?:[–-]\d{2,4})? [^{}|]+? (?:table|results|group [A-Z] table|Group [A-Z]))\s*\}\}"
    for t in titulos[1:]:
        arq = pasta / f"{t}.wiki"
        if not arq.exists():
            continue
        for i, mod in enumerate(dict.fromkeys(re.findall(padrao, arq.read_text(encoding="utf-8"))), 1):
            if not (pasta / f"{t} (modelo {i}).wiki").exists():
                pedidos[f"Template:{mod.replace('Template:', '')}"] = (t, i)
    for mod, txt in _lote(list(pedidos)).items():
        t, i = pedidos[mod]
        if txt:
            (pasta / f"{t} (modelo {i}).wiki").write_text(f"<!-- {mod} -->\n{txt}", encoding="utf-8")
            print(f"wiki {mod}: {len(txt)}", flush=True)


def links() -> None:
    """Os redirecionamentos dos alvos dos links de clube (name_XXX=[[alvo|...]] das tabelas e matrizes)."""
    pasta = DADOS / "wikipedia"
    alvos = set()
    for arq in pasta.glob("*.wiki"):
        for a in re.findall(r"name_\w+\s*=\s*\[\[([^|\]#]+)", arq.read_text(encoding="utf-8")):
            alvos.add(a.strip().replace("_", " "))
    destino = pasta / "_redirecionamentos.json"
    res = json.loads(destino.read_text(encoding="utf-8")) if destino.exists() else {}
    falta = sorted(a for a in alvos if a not in res)
    for i in range(0, len(falta), 40):
        parte = falta[i:i + 40]
        d = _api({"action": "query", "redirects": 1, "titles": "|".join(parte)})["query"]
        para = {x["from"]: x["to"] for x in d.get("normalized", []) + d.get("redirects", [])}
        existe = {p["title"]: not p.get("missing") for p in d["pages"]}
        for a in parte:
            alvo = a
            while alvo in para:
                alvo = para[alvo]
            res[a] = alvo if existe.get(alvo) else None
    destino.write_text(json.dumps(dict(sorted(res.items())), ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"links: {len(res)} alvos ({sum(v is None for v in res.values())} vermelhos)", flush=True)


def ogol() -> None:
    from ogol import calendario
    cache = CACHE / "ogol-smr-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "edicoes.json").write_text(json.dumps(OGOL_ID, indent=0, ensure_ascii=False), encoding="utf-8")
    for t in sorted(OGOL_ID, reverse=True):
        arq = pasta / f"smr1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        js = calendario(OGOL_ID[t], int(t[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def it_titulo(t: str) -> str:
    """O artigo da temporada na Wikipédia em italiano: "Campionato sammarinese di calcio 1985-1986" até 2011/12 e
    "Campionato Sammarinese 2012-2013" desde 2012/13."""
    a = int(t[:4])
    return f"Campionato sammarinese di calcio {a}-{a + 1}" if a < 2012 else f"Campionato Sammarinese {a}-{a + 1}"


def artilheiros() -> None:
    """Ajuste de 25/12/2026: as fontes dos artilheiros (ver o cabeçalho)."""
    from wikipedia import wikitexto
    sys.path.append(str(AQUI.parent / "and-1"))
    from artilheiros_fontes import baixar_ogol, baixar_tm
    pasta = DADOS / "wikipedia-it"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in TEMPORADAS:
        arq = pasta / f"{it_titulo(t)}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("it", it_titulo(t), espera=3.0)
        if txt is None:
            print(f"wiki it: não achei '{it_titulo(t)}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki it {it_titulo(t)}: {len(txt)}", flush=True)
    baixar_ogol(pegar, dict(OGOL_ID), DADOS / "ogol" / "artilheiros")
    baixar_tm(pegar, "SMR1", {t: int(t[:4]) for t in TEMPORADAS}, DADOS / "transfermarkt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        globals()[nome]()
