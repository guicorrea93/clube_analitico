"""Baixa as fontes do campeonato gibraltino (gib-1), 1907/08 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/gib-1/):
  ogol   ogol (zerozero, "liga-gibraltina/2631"): calendário de cada edição, desde 2013/14 (as de antes vêm vazias ou pela
         metade), pelo id da edição (OGOL_ID em edicoes.py). Páginas em data/cache/ogol-gib-1/. Inclui 2026/27 (para
         saber quem saiu depois de 2025/26). Sem 2019/20 (anulada, fora do escopo). E a ficha de cada jogo com gols
         desde 2017/18 (fichas), para os autores, em data/cache/ogol-gib-1/fichas/.
  rsssf  RSSSF: campeões (tablesg/gibchamp.html) e a página de cada temporada que tem tabela ou jogos (gib1908, gib51,
         gib52, gib53, gib88, gib94, gib95, gib99, gib00 ... gib09, gib2010 ... gib2026). Não existem gib29, gib30,
         gib85 a gib87, gib89 a gib93 e gib96; gib63, gib97 e gib98 só têm as divisões de baixo.
  wiki   Wikipédia em inglês: artigo de cada temporada desde 2011/12 ("2011–12 Gibraltar Premier Division" ...; não há
         artigo antes), com os modelos de tabela, os artigos da liga ("Gibraltar Premier Division", "Gibraltar Football
         League") e os redirecionamentos dos links de clube (_redirecionamentos.json, para o cadastro).
A ESPN (gib.1: HTTP 400) e o football-data não têm a liga gibraltina.

Uso: python coleta/gib-1/baixar.py rsssf wiki ogol redir fichas
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import (CACHE, DADOS, OGOL_ID, SO_TABELA, TEMPORADAS, WIKI, ano_inicio, rsssf_nome,  # noqa: E402
                     rsssf_url, wiki_titulo)

# as páginas da RSSSF que o importador lê (além das temporadas com jogos, desde 1999/00)
RSSSF_ANTIGAS = ["1907/08", "1952/53", "1987/88"] + SO_TABELA


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesg/gibchamp.html", DADOS / "rsssf" / "gibchamp.html", espera=2.5)
    print(f"rsssf gibchamp: {len(d or b'')} bytes", flush=True)
    for t in RSSSF_ANTIGAS + [t for t in TEMPORADAS if ano_inicio(t) >= 1999] + ["2019/20"]:
        d = pegar(rsssf_url(t), DADOS / "rsssf" / f"{rsssf_nome(t)}.html", espera=2.5)
        print(f"rsssf {rsssf_nome(t)}: {len(d or b'')} bytes", flush=True)


def _wikitexto(titulo: str) -> str | None:
    """A Wikipédia dá 429 com muitos agentes ao mesmo tempo: espera de 60 a 120 s e tenta de novo."""
    from wikipedia import wikitexto
    for tentativa in range(8):
        try:
            return wikitexto("en", titulo, espera=3.0)
        except Exception as e:   # (o 429 que sobra das 6 tentativas do wikitexto)
            print(f"wiki {titulo}: {e}; espera", flush=True)
            time.sleep(60 + 20 * tentativa)
    raise SystemExit(f"wiki: {titulo} sem resposta")


def _modelos(pasta: Path, titulo: str) -> None:
    txt = (pasta / f"{titulo}.wiki").read_text(encoding="utf-8")
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .-]+? (?:table|results))\}\}"
    for i, mod in enumerate(dict.fromkeys(re.findall(padrao, txt)), 1):
        arq = pasta / f"{titulo} (tabela {i}).wiki"
        if arq.exists():
            continue
        x = _wikitexto(f"Template:{mod}")
        if x:
            arq.write_text(x, encoding="utf-8")
            print(f"wiki Template:{mod}: {len(x)}", flush=True)


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for titulo in ("Gibraltar Premier Division", "Gibraltar Football League"):
        lista = pasta / f"{titulo}.wiki"
        if not lista.exists():
            lista.write_text(_wikitexto(titulo) or "", encoding="utf-8")
    for t in WIKI:
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if not arq.exists():
            txt = _wikitexto(titulo)
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
        _modelos(pasta, titulo)


def redir() -> None:
    """O alvo de cada link de clube das tabelas e matrizes dos artigos de temporada, seguindo os redirecionamentos (API
    da Wikipédia, 50 títulos por consulta): data/coleta/gib-1/wikipedia/_redirecionamentos.json ({link: artigo ou null}).
    Com os links dos artigos da liga (as listas de campeões)."""
    pasta = DADOS / "wikipedia"
    links = set()
    for arq in sorted(pasta.glob("*.wiki")):
        txt = arq.read_text(encoding="utf-8")
        links |= {a.strip() for a in re.findall(r"\|\s*name_[^=|\s]+\s*=\s*\[\[([^\]|#]+)", txt)}
        links |= {a.strip() for a in re.findall(r"\|\s*team\d\s*=\s*\[\[([^\]|#]+)", txt)}
        if arq.stem.startswith("Gibraltar "):   # (as listas de campeões e de clubes dos artigos da liga)
            links |= {a.strip() for a in re.findall(r"\[\[([^\]|#]+)", txt)
                      if re.search(r"(?i)\b(F\.?C|United|City|Imps|Lions|Lynx|Europa|Britannia|Glacis|Joseph|Theresa|"
                                   r"Manchester|Prince|Calpe|Magpies|Hound|Olympique|Leo|Phoenix|Scorpions|Pegasus|"
                                   r"Bruno|College|Boca|Mons|Point|Lincoln|Wales)\b", a)}
    arq = pasta / "_redirecionamentos.json"
    res = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    falta = sorted(x for x in links if x not in res)
    for i in range(0, len(falta), 50):
        lote = falta[i:i + 50]
        q = urllib.parse.urlencode({"action": "query", "titles": "|".join(lote), "redirects": 1, "format": "json",
                                    "formatversion": 2})
        for tentativa in range(8):
            try:
                with urllib.request.urlopen(urllib.request.Request(
                        f"https://en.wikipedia.org/w/api.php?{q}",
                        headers={"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}),
                        timeout=40) as r:
                    js = json.loads(r.read())["query"]
                break
            except Exception as e:
                print(f"redir: {e}; espera", flush=True)
                time.sleep(60 + 20 * tentativa)
        else:
            raise SystemExit("redir: sem resposta")
        norm = {x["from"]: x["to"] for x in js.get("normalized", [])}
        red = {x["from"]: x["to"] for x in js.get("redirects", [])}
        existe = {p["title"]: not p.get("missing") for p in js.get("pages", [])}
        for x in lote:
            y = norm.get(x, x)
            y = red.get(y, y)
            res[x] = y if existe.get(y) else None
        time.sleep(3)
    arq.write_text(json.dumps(dict(sorted(res.items())), ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"redir: {len(res)} links ({sum(1 for v in res.values() if v is None)} sem artigo)", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "2013-2020": só as temporadas que começam nesses anos."""
    from ogol import calendario
    cache = CACHE / "ogol-gib-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    # o seletor de edições (da página da competição, já baixada): só para o registro dos ids; o calendário de cada
    # edição confere o id no link canônico (ogol.pagina_valida)
    sel = (cache / "competicao_liga-gibraltina.html")
    if sel.exists():
        t = sel.read_text(encoding="utf-8", errors="ignore")
        for s in re.findall(r"<select\b.*?</select>", t, flags=re.S):
            ops = re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', s)
            if ops and all(re.match(r"^\d{4}(/\d{2})?$", n) for _, n in ops):
                (pasta / "edicoes.json").write_text(json.dumps({"liga-gibraltina/2631": dict((n, i) for i, n in ops)},
                                                               indent=0, ensure_ascii=False), encoding="utf-8")
                break
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in OGOL_ID if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"gib1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        js = calendario(OGOL_ID[t], int(t[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def fichas() -> None:
    """A ficha do ogol de cada jogo com gols desde 2017/18 (os autores dos gols: ogol_ficha.gols), da mais nova para a mais
    antiga, em data/cache/ogol-gib-1/fichas/<id>.html. Uma ficha por temporada, amostrada em 23/12/2026, vem sem os
    autores de 2013/14 a 2016/17 e com eles desde 2017/18. O ogol às vezes devolve outra página: a certa traz o link
    canônico com o id do jogo; senão, apaga e tenta de novo, com mais espera."""
    pasta = CACHE / "ogol-gib-1" / "fichas"
    ids = []
    for arq in sorted((DADOS / "ogol").glob("gib1_*.json"), reverse=True):
        if arq.stem == "gib1_2026-27" or arq.stem < "gib1_2017-18":
            continue
        ids += [str(j["id"]) for j in json.loads(arq.read_text(encoding="utf-8"))
                if j["gols_mandante"] is not None and j["gols_mandante"] + j["gols_visitante"] > 0]
    print(f"fichas: {len(ids)} jogos com gols", flush=True)
    for k, oid in enumerate(ids, 1):
        destino = pasta / f"{oid}.html"
        for tentativa in range(8):
            try:
                t = (pegar(f"https://www.ogol.com.br/jogo.php?id={oid}", destino, espera=2.5) or b"").decode("utf-8",
                                                                                                           "ignore")
            except Exception as e:   # (o ogol dá HTTP 500 de vez em quando: espera e tenta de novo)
                print(f"ficha {oid}: {e}; espera", flush=True)
                time.sleep(30 * (tentativa + 1))
                continue
            m = re.search(r'<link rel="canonical" href="([^"]+)"', t)
            if m and m.group(1).rstrip("/").endswith(f"/{oid}"):
                break
            destino.unlink(missing_ok=True)
            time.sleep(20 * (tentativa + 1))
        else:
            print(f"ficha {oid}: o ogol devolveu outra página 8 vezes", flush=True)
        if k % 100 == 0:
            print(f"fichas: {k} de {len(ids)}", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
