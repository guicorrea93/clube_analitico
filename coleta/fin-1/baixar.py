"""Baixa as fontes do campeonato finlandês (fin-1), 1908 a 2026.

Fontes (cada uma numa pasta de data/coleta/fin-1/):
  ogol   ogol (zerozero, "liga-finlandesa"): calendário de cada edição (só 1991, 1992, 2000, 2001 e desde 2003 têm os
         jogos; as outras vêm vazias). Páginas em data/cache/ogol-fin-1/. A edição "2026/27" (a temporada de 2027) fica fora.
  rsssf  RSSSF (tablesf, em ISO-8859-1): campeões (finchamp.html), tabelas finais de 1930 a 2019 (finhist.html) e a página
         de cada temporada de 1993 a 2025 (fin93.html ... fin09.html, fin2010.html ... fin2025.html).
  wiki   Wikipédia em inglês: o artigo de cada temporada desde 1930 ("1930 Mestaruussarja", "1990 Futisliiga", "1992
         Veikkausliiga"), com a tabela e a matriz (#invoke); e em finlandês (wikifi) os artigos da era de copa
         ("Jalkapallon suomenmestaruuskilpailut 1908"), da copa de 1940 e das ligas internas da SPL de 1945 a 1947.
  redir  Wikipédia: o destino dos links de clube (en: redirecionamentos; fi: o artigo em inglês pelo interlink), para a
         identidade 1, em wikipedia/_redirecionamentos.json e wikifi/_interlinks.json.
  fd     football-data (FIN.csv, desde 2012): a 3ª fonte das datas e dos placares.
  artilheiros  (ajustes de 25/12/2026) a lista de artilheiros da RSSSF vem com o rsssf (fintops.html); aqui, as listas
         "Top scorers" dos artigos "Mestaruussarja" (en, em wikipedia/) e a "Maalikuninkaat" do "Veikkausliiga" (fi, em
         wikifi/), as estatísticas de cada edição do ogol (ogol/artilheiros/) e a lista do transfermarkt (FI1, em
         transfermarkt/), lidas por coleta/and-1/artilheiros_fontes.py.
A ESPN tem a liga ("fin.1"), mas sem nenhum jogo (pesquisa de escopo): fica fora.

Uso: python coleta/fin-1/baixar.py rsssf wiki wikifi ogol fd redir interlinks artilheiros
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

from edicoes import CACHE, DADOS, OGOL_COM_JOGOS, OGOL_COMPETICAO, TEMPORADAS, WIKI_FI, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    for n in ("finchamp", "finhist", "fintops"):   # (fintops: a lista de artilheiros, ajustes de 25/12/2026)
        d = pegar(f"https://www.rsssf.org/tablesf/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.5)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        url = rsssf_url(t)
        if not url:
            continue
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _wikitexto(lingua: str, titulo: str) -> str | None:
    """Wikitexto pela API, seguindo o redirecionamento; no HTTP 429, espera 60 a 180 s e tenta de novo."""
    from wikipedia import wikitexto
    for k in range(6):
        try:
            return wikitexto(lingua, titulo, espera=3.0)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            print(f"wiki: HTTP 429, espero {60 + 30 * k} s", flush=True)
            time.sleep(60 + 30 * k)
    return None


def _lote(lingua: str, pasta: Path, titulos: list[str]) -> None:
    """Wikitexto de até 20 artigos por pedido (a API aceita vários títulos com o conteúdo; com muitos agentes, um pedido
    por artigo leva ao HTTP 429), seguindo os redirecionamentos; cada um gravado com o título pedido."""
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
                elif p.get("missing") is not None or "missing" in p:
                    conteudo.setdefault(t, None)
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
    _lote("en", DADOS / "wikipedia", ["Veikkausliiga"] + [wiki_titulo(t) for t in TEMPORADAS if wiki_titulo(t)])


def wikifi() -> None:
    _lote("fi", DADOS / "wikifi", [x for t in TEMPORADAS for x in WIKI_FI.get(t, [])])


def ogol(faixa: str | None = None) -> None:
    """faixa "2003-2010": só as temporadas desses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-fin-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes(OGOL_COMPETICAO, cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS if t in OGOL_COM_JOGOS and int(ini) <= int(t) <= int(fim)), reverse=True):
        arq = pasta / f"fin1_{t}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def artilheiros() -> None:
    """Etapa 4 (25/12/2026): as fontes dos artilheiros além da RSSSF (ver o cabeçalho)."""
    sys.path.append(str(AQUI.parent / "and-1"))
    from artilheiros_fontes import baixar_ogol, baixar_tm
    _lote("en", DADOS / "wikipedia", ["Mestaruussarja"])
    _lote("fi", DADOS / "wikifi", ["Veikkausliiga"])
    eds = json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8"))
    baixar_ogol(pegar, {t: eds[ogol_rotulo(t)] for t in TEMPORADAS if t in OGOL_COM_JOGOS and ogol_rotulo(t) in eds},
                DADOS / "ogol" / "artilheiros")
    # (o transfermarkt guarda a temporada de ano civil pelo ano anterior: a de 2025 é a saison_id 2024)
    baixar_tm(pegar, "FI1", {t: int(t) - 1 for t in TEMPORADAS if t.isdigit() and int(t) >= 1990}, DADOS / "transfermarkt")


def fd() -> None:
    d = pegar("https://www.football-data.co.uk/new/FIN.csv", DADOS / "football-data" / "FIN.csv", espera=2.0)
    print(f"football-data FIN.csv: {len(d or b'')} bytes", flush=True)


def _api(lingua: str, p: dict) -> dict:
    url = f"https://{lingua}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(p, format="json"))
    for k in range(8):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 7:
                raise
            print(f"api: HTTP 429, espero {60 + 30 * k} s", flush=True)
            time.sleep(60 + 30 * k)
    return {}


# os links que podem ser de clube: os das tabelas e das matrizes, e os que têm a sigla ou uma palavra de clube
CLUBE = re.compile(r"\b(FC|FF|IF|IFK|IK|BK|AC|JK|PS|PK|SC|HJK|HIFK|TPS|VPS|KuPS|HPS|KTP|KPV|RoPS|MyPa|SJK|VIFK|KIF|Sudet|"
                   r"Ilves|Haka|Reipas|Kuusysi|Honka|Jaro|Jazz|Inter|Jokerit|Kiffen|Unitas|Toverit|Palloseura|Pallo|"
                   r"Palloilijat|Pallokerho|Urheilijat|Urheiluseura|Kisa|Veikot|Jalkapalloklubi|Jalkapallo|Idrottsförening|"
                   r"Bollklubb|Drott|Mariehamn|Kotka|Lahti|Turku|Turun|Tampere|Tampereen|Helsingin|Vaasan|Oulun|Kuopion|"
                   r"Kokkolan|Porin|Rauman|Viipurin|Jyväskylän|Lahden|Kotkan|Mikkelin|Seinäjoen|Rovaniemen|Myllykosken)\b",
                   re.I)


def _links(pasta: Path) -> set[str]:
    links = set()
    for x in pasta.glob("*.wiki"):
        txt = x.read_text(encoding="utf-8")
        cand = re.findall(r"\|\s*name_[^=|\s]+\s*=\s*\[\[([^\]|#]+)", txt)
        cand += [a for a in re.findall(r"\[\[([^\]|#]+)", txt) if CLUBE.search(a)]
        # (na Wikipédia em finlandês, todos os links das linhas de jogo, das chaves, das tabelas e das matrizes)
        for l in txt.split("\n"):
            if re.search(r"(?i)align\s*=|RD\d-team|joukkue|fb r|sarjataulukko|^\|\|", l):
                cand += re.findall(r"\[\[([^\]|#]+)", l)
        for alvo in cand:
            alvo = alvo.strip().replace("_", " ")
            if alvo and ":" not in alvo and not re.match(r"^\d", alvo):
                links.add(alvo[0].upper() + alvo[1:])
    return links


def redir() -> None:
    """O destino de cada link de clube dos artigos em inglês: {link: destino ou "" (não existe)}."""
    pasta = DADOS / "wikipedia"
    arq = pasta / "_redirecionamentos.json"
    feitos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    falta = sorted(_links(pasta) - set(feitos))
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


def interlinks() -> None:
    """Os links de clube dos artigos em finlandês: {link: [artigo em finlandês (seguindo o redirecionamento) ou "" (não
    existe), artigo em inglês pelo interlink ou ""]}. O artigo em inglês segue depois o redirecionamento da Wikipédia em
    inglês (redir)."""
    pasta = DADOS / "wikifi"
    arq = pasta / "_interlinks.json"
    feitos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    falta = sorted(_links(pasta) - set(feitos))
    print(f"interlinks: {len(falta)} links por consultar", flush=True)
    for i in range(0, len(falta), 50):
        lote = falta[i:i + 50]
        d = _api("fi", {"action": "query", "redirects": 1, "prop": "langlinks", "lllang": "en", "lllimit": "max",
                        "titles": "|".join(lote)}).get("query", {})
        norm = {x["from"]: x["to"] for x in d.get("normalized", [])}
        red = {x["from"]: x["to"] for x in d.get("redirects", [])}
        pags = {p["title"]: p for p in d.get("pages", {}).values()}
        for t in lote:
            tt = norm.get(t, t)
            tt = red.get(tt, tt)
            p = pags.get(tt, {})
            en = next((x.get("*", "") for x in p.get("langlinks", []) if x.get("lang") == "en"), "")
            feitos[t] = ["" if "missing" in p else tt, en]
        arq.write_text(json.dumps(feitos, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        print(f"interlinks: {i + len(lote)} de {len(falta)}", flush=True)
        time.sleep(4)
    # o artigo em inglês de cada interlink, seguindo o redirecionamento (no mesmo arquivo da Wikipédia em inglês)
    arq_en = DADOS / "wikipedia" / "_redirecionamentos.json"
    red_en = json.loads(arq_en.read_text(encoding="utf-8")) if arq_en.exists() else {}
    falta = sorted({en for _, en in feitos.values() if en} - set(red_en))
    for i in range(0, len(falta), 50):
        lote = falta[i:i + 50]
        d = _api("en", {"action": "query", "redirects": 1, "titles": "|".join(lote)}).get("query", {})
        norm = {x["from"]: x["to"] for x in d.get("normalized", [])}
        red = {x["from"]: x["to"] for x in d.get("redirects", [])}
        pags = {p["title"]: p for p in d.get("pages", {}).values()}
        for t in lote:
            tt = norm.get(t, t)
            tt = red.get(tt, tt)
            red_en[t] = "" if "missing" in pags.get(tt, {}) else tt
        arq_en.write_text(json.dumps(red_en, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        print(f"interlinks (en): {i + len(lote)} de {len(falta)}", flush=True)
        time.sleep(4)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
