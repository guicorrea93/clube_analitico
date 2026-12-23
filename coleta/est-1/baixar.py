"""Baixa as fontes do campeonato estoniano (est-1), 1921 a 2026.

Fontes (cada uma numa pasta de data/coleta/est-1/):
  ogol   ogol (zerozero, "liga-estoniana"): calendário de cada edição desde 1999 (as de antes vêm vazias). Páginas em
         data/cache/ogol-est-1/.
  rsssf  RSSSF (tablese): campeões (estchamp.html), artilheiros (esttops.html), as tabelas finais de 1921 a 1940
         (esthist.html) e a página de cada temporada (est92.html ... est98.html, est98b.html, est99.html ... est09.html,
         est2010.html ... est2026.html). O encoding varia de página para página (ver texto_rsssf no importador).
  wiki   Wikipédia em inglês: o artigo de cada temporada ("1921 Estonian Football Championship", "1937–38 Estonian
         Football Championship", "1992 Meistriliiga", "1992–93 Meistriliiga"), com as fichas, a matriz e a tabela.
  wikiet Wikipédia em estoniano: os artigos de 1921 a 1940 pelo interlink do artigo em inglês ("1924. aasta Eesti
         jalgpalli meistrivõistluste 1. klass"), com a data, o estádio, o público e o árbitro dos jogos do mata-mata.
  redir  Wikipédia em inglês: o destino de cada link de clube (redirecionamentos), para a identidade 1, em
         wikipedia/_redirecionamentos.json; e o artigo em inglês dos links de clube da Wikipédia em estoniano
         (wikiet/_interlinks.json).
A ESPN ("est.1" responde 400) e o football-data não têm a liga estoniana.

Uso: python coleta/est-1/baixar.py rsssf wiki wikiet redir ogol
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

from edicoes import CACHE, DADOS, TEMPORADAS, ano_inicio, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    for n in ("estchamp", "esttops", "esthist"):
        d = pegar(f"https://www.rsssf.org/tablese/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.5)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _api(lingua: str, p: dict) -> dict:
    url = f"https://{lingua}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(p, format="json"))
    for k in range(10):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 9:
                raise
            print(f"api {lingua}: HTTP 429, espero {60 + 30 * k} s", flush=True)
            time.sleep(60 + 30 * k)
    return {}


def _lote(lingua: str, pasta: Path, titulos: list[str]) -> None:
    """Wikitexto de até 20 artigos por pedido, seguindo os redirecionamentos; cada um gravado com o título pedido."""
    pasta.mkdir(parents=True, exist_ok=True)
    falta = [x for x in dict.fromkeys(titulos) if not (pasta / f"{x}.wiki").exists()]
    for i in range(0, len(falta), 20):
        lote = falta[i:i + 20]
        conteudo, cont = {}, {}
        while True:
            d = _api(lingua, {"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                              "redirects": 1, "formatversion": 2, "titles": "|".join(lote), **cont})
            q = d.get("query", {})
            norm = {x["from"]: x["to"] for x in q.get("normalized", [])}
            red = {x["from"]: x["to"] for x in q.get("redirects", [])}
            pags = {p["title"]: p for p in q.get("pages", [])}
            for t in lote:
                p = pags.get(red.get(norm.get(t, t), norm.get(t, t)), {})
                if p.get("revisions"):
                    conteudo[t] = p["revisions"][0]["slots"]["main"]["content"]
            if "continue" not in d:
                break
            cont = {k: v for k, v in d["continue"].items()}
            time.sleep(3)
        for t in lote:
            txt = conteudo.get(t)
            if txt is None:
                print(f"{lingua}: não achei '{t}'", flush=True)
                continue
            (pasta / f"{t}.wiki").write_text(txt, encoding="utf-8")
            print(f"{lingua} {t}: {len(txt)}", flush=True)
        time.sleep(5)


def wiki() -> None:
    _lote("en", DADOS / "wikipedia", ["Meistriliiga"] + [wiki_titulo(t) for t in TEMPORADAS])


def wikiet() -> None:
    """Os artigos em estoniano de 1921 a 1940: o título pelo interlink (langlinks) do artigo em inglês."""
    pasta = DADOS / "wikiet"
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / "_titulos.json"
    feitos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    falta = [wiki_titulo(t) for t in TEMPORADAS if ano_inicio(t) < 1945 and wiki_titulo(t) not in feitos]
    for i in range(0, len(falta), 20):
        lote = falta[i:i + 20]
        d = _api("en", {"action": "query", "redirects": 1, "prop": "langlinks", "lllang": "et", "lllimit": "max",
                        "formatversion": 2, "titles": "|".join(lote)}).get("query", {})
        pags = {p["title"]: p for p in d.get("pages", [])}
        for t in lote:
            feitos[t] = next((x.get("title", "") for x in pags.get(t, {}).get("langlinks", [])), "")
        time.sleep(4)
    arq.write_text(json.dumps(feitos, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
    _lote("et", pasta, sorted(x for x in feitos.values() if x))


# os links que podem ser de clube: os das tabelas, das matrizes e das fichas dos jogos
def _links(pasta: Path) -> set[str]:
    links = set()
    for x in pasta.glob("*.wiki"):
        txt = x.read_text(encoding="utf-8")
        cand = re.findall(r"\|\s*name_[^=|\s]+\s*=\s*\[\[([^\]|#]+)", txt)
        cand += re.findall(r"\|\s*(?:team[12]|meeskond[12])\s*=\s*\[\[([^\]|#]+)", txt)
        for l in txt.split("\n"):   # (as linhas das tabelas de jogos: "| [[Sport]] || 3–1 || [[Kalev]]")
            if re.search(r"\|\|", l):
                cand += re.findall(r"\[\[([^\]|#]+)", l)
        for alvo in cand:
            alvo = alvo.strip().replace("_", " ")
            if alvo and ":" not in alvo and not re.match(r"^\d", alvo):
                links.add(alvo[0].upper() + alvo[1:])
    return links


def redir() -> None:
    """O destino de cada link de clube dos artigos em inglês: {link: destino ou "" (não existe)}; e, dos artigos em
    estoniano, {link: [artigo em estoniano ou "", artigo em inglês pelo interlink ou ""]}."""
    pasta = DADOS / "wikipedia"
    arq = pasta / "_redirecionamentos.json"
    feitos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    pasta_et = DADOS / "wikiet"
    arq_et = pasta_et / "_interlinks.json"
    feitos_et = json.loads(arq_et.read_text(encoding="utf-8")) if arq_et.exists() else {}
    falta_et = sorted(_links(pasta_et) - set(feitos_et)) if pasta_et.exists() else []
    for i in range(0, len(falta_et), 50):
        lote = falta_et[i:i + 50]
        d = _api("et", {"action": "query", "redirects": 1, "prop": "langlinks", "lllang": "en", "lllimit": "max",
                        "titles": "|".join(lote)}).get("query", {})
        norm = {x["from"]: x["to"] for x in d.get("normalized", [])}
        red = {x["from"]: x["to"] for x in d.get("redirects", [])}
        pags = {p["title"]: p for p in d.get("pages", {}).values()}
        for t in lote:
            tt = red.get(norm.get(t, t), norm.get(t, t))
            p = pags.get(tt, {})
            en = next((x.get("*", "") for x in p.get("langlinks", []) if x.get("lang") == "en"), "")
            feitos_et[t] = ["" if "missing" in p else tt, en]
        arq_et.write_text(json.dumps(feitos_et, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        print(f"interlinks et: {i + len(lote)} de {len(falta_et)}", flush=True)
        time.sleep(4)
    falta = sorted((_links(pasta) | {en for _, en in feitos_et.values() if en}) - set(feitos))
    print(f"redir: {len(falta)} links por consultar", flush=True)
    for i in range(0, len(falta), 50):
        lote = falta[i:i + 50]
        d = _api("en", {"action": "query", "redirects": 1, "titles": "|".join(lote)}).get("query", {})
        norm = {x["from"]: x["to"] for x in d.get("normalized", [])}
        red = {x["from"]: x["to"] for x in d.get("redirects", [])}
        pags = {p["title"]: p for p in d.get("pages", {}).values()}
        for t in lote:
            tt = norm.get(t, t)
            tt = red.get(tt, tt)
            feitos[t] = "" if "missing" in pags.get(tt, {}) else tt
        arq.write_text(json.dumps(feitos, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        print(f"redir: {i + len(lote)} de {len(falta)}", flush=True)
        time.sleep(4)


def ogol(faixa: str | None = None) -> None:
    """faixa "1999-2010": só as temporadas desses anos. Só as edições desde 1999 (as de antes vêm vazias)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-est-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {}
    for tentativa in range(4):   # (a página da competição pode vir trocada)
        eds = dict((n, i) for i, n in edicoes("liga-estoniana", cache))
        if all(str(a) in eds for a in range(1999, 2027)):
            break
        (cache / "competicao_liga-estoniana.html").unlink(missing_ok=True)
        print(f"ogol: seletor com {len(eds)} edições (página trocada?): de novo", flush=True)
        time.sleep(30)
    else:
        raise SystemExit("ogol: o seletor da liga-estoniana não trouxe as edições de 1999 a 2026")
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2027"] if "/" not in t and int(ini) <= int(t[:4]) <= int(fim)
                     and int(t) >= 1999), reverse=True):
        arq = pasta / f"est1_{t}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
