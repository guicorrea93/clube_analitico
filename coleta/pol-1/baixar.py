"""Baixa as fontes do campeonato polonês (pol-1), 1921 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/pol-1/):
  ogol   ogol (zerozero): calendário de cada edição desde 1962/63 (antes o ogol só tem o campeão), base dos jogos.
         Páginas em data/cache/ogol-pol-1/.
  fd     football-data.co.uk, POL.csv ("new"), desde 2012/13: placar e hora.
  rsssf  RSSSF: tabelas finais e torneios de 1920 a 2000/01 (polhist.html), página de cada temporada depois, lista de
         campeões (polchamp.html) e de artilheiros (poltops.html).
  wiki   Wikipédia em inglês: artigo de cada temporada (matriz, tabela final, punições, fichas), com os modelos.
  minut  90minut.pl: página da liga de cada temporada (data, hora local, público e, desde 1988/89, autores dos gols),
         em data/coleta/pol-1/90minut/; páginas em data/cache/90minut-pol-1/.
Sem ESPN para a Polônia (a API da ESPN não tem a "pol.1").

Uso: python coleta/pol-1/baixar.py ogol fd rsssf wiki minut
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, OGOL_DESDE, TEMPORADAS, rsssf_urls, wiki_titulo  # noqa: E402


def fd() -> None:
    d = pegar("https://www.football-data.co.uk/new/POL.csv", DADOS / "football-data" / "POL.csv", espera=1.5)
    print(f"football-data POL: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    for n in ("polchamp", "polhist", "poltops"):
        d = pegar(f"https://www.rsssf.org/tablesp/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.0)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        for url in rsssf_urls(t):
            d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.0)
            print(f"rsssf {t}: {len(d or b'')} bytes" if d else f"rsssf {t}: nenhuma página", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in [wiki_titulo(x) for x in TEMPORADAS] + ["List of Polish football champions"]:
        arq = pasta / (t.replace("/", "_") + ".wiki")
        if arq.exists():
            continue
        txt = wikitexto("en", t, espera=3.0)
        if txt is None:
            print(f"wiki: não achei '{t}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki {t}: {len(txt)}", flush=True)
    for x in TEMPORADAS:
        t = wiki_titulo(x)
        if not (pasta / f"{t}.wiki").exists():
            continue
        modelos = re.findall(r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' -]+? (?:table|results))\}\}",
                             (pasta / f"{t}.wiki").read_text(encoding="utf-8"))
        for i, mod in enumerate(dict.fromkeys(modelos), 1):
            arq = pasta / (f"{t} (tabela).wiki" if i == 1 else f"{t} (tabela {i}).wiki")
            if arq.exists():
                continue
            txt = wikitexto("en", f"Template:{mod}", espera=3.0)
            if txt:
                arq.write_text(txt, encoding="utf-8")
                print(f"wiki Template:{mod}: {len(txt)}", flush=True)


MESES_PL = {"stycznia": 1, "lutego": 2, "marca": 3, "kwietnia": 4, "maja": 5, "czerwca": 6, "lipca": 7, "sierpnia": 8,
            "września": 9, "października": 10, "listopada": 11, "grudnia": 12}


def _linhas_90(td: str) -> list[str]:
    """Texto da linha que vem logo abaixo do jogo na página da liga (autores dos gols, "Robert Warzycha 30 - Ryszard
    Tarasiewicz 87", e notas em itálico), um item por trecho separado por <br>, sem as marcas do HTML."""
    res = []
    for p in re.split(r"<br\s*/?>", td):
        txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p))).strip()
        if txt:
            res.append(txt)
    return res


def _jogos_90(t: str, temporada: str) -> list[dict]:
    """Jogos de uma página de liga do 90minut: mandante, placar, visitante e "2 sierpnia, 19:00 (16 000)". Desde 1988/89
    (menos 1990/91 a 1993/94) o jogo tem ficha (id_mecz) e a linha de baixo traz os autores dos gols (`linhas`)."""
    a1 = int(temporada[:4])
    res = []
    ultimo = None
    for linha in re.findall(r"<tr align=\"left\">(.*?)</tr>", t, flags=re.S):
        if 'colspan="4"' in linha:   # linha de baixo do jogo: autores dos gols e notas
            td = re.search(r'<td colspan="4">(.*?)</td>', linha, flags=re.S)
            if ultimo is not None and td and _linhas_90(td.group(1)):
                ultimo.setdefault("linhas", []).extend(_linhas_90(td.group(1)))
            continue
        ultimo = None
        cels = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)).strip()
                for c in re.findall(r"<td[^>]*>(.*?)</td>", linha, flags=re.S)]
        if len(cels) < 4:
            continue
        p = re.match(r"^(\d+)-(\d+)", cels[1])
        if not p:
            continue
        mecz = re.search(r"id_mecz=(\d+)", linha)
        d = re.match(r"^(\d{1,2}) (\w+)(?: (\d{4}))?", cels[3])
        data = None
        if d and d.group(2) in MESES_PL:
            mes = MESES_PL[d.group(2)]
            ano = int(d.group(3)) if d.group(3) else (a1 if "/" not in temporada or mes >= 7 else a1 + 1)
            data = f"{ano}-{mes:02d}-{int(d.group(1)):02d}"
        h = re.search(r"(\d{1,2}:\d{2})", cels[3])
        pub = re.search(r"\(\s*([\d ]+)\s*\)", cels[3])
        res.append({"m": cels[0], "v": cels[2], "gm": int(p.group(1)), "gv": int(p.group(2)), "data": data,
                    "hora": h.group(1) if h else None,
                    "publico": int(pub.group(1).replace(" ", "")) if pub and pub.group(1).strip() else None,
                    "resto": cels[3], **({"id_mecz": mecz.group(1)} if mecz else {})})
        ultimo = res[-1]
    return res


def minut(refazer: str | None = None) -> None:
    """90minut.pl: data, hora, público e autores dos gols de cada jogo da 1ª divisão (POL1-003, POL1-004; autores na etapa
    4 das pendências, 25/12/2026). O arquivo de temporadas (archsezon.php) leva às páginas da liga ("Liga 1928", "I liga
    1975/1976", "I liga 1952, grupa: I", "Ekstraklasa"). `minut=refazer` grava de novo os JSON das temporadas já baixadas,
    lendo as páginas guardadas em data/cache/90minut-pol-1/ (não baixa nada que já esteja lá)."""
    base = "http://www.90minut.pl"
    pasta, cache = DADOS / "90minut", CACHE / "90minut-pol-1"
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pegar(f"{base}/strona.php?id=archiwum_sezony", cache / "archiwum.html", espera=2).decode("iso-8859-2", "replace")
    sezony = {}
    for sid, rot in re.findall(r'href="/archsezon\.php\?id_sezon=(-?\d+)"[^>]*>([^<]+)<', arq):
        a, _, b = rot.partition(" / ") if " / " in rot else rot.partition("/")
        t = f"{a.strip()}/{b.strip()[-2:]}" if b else a.strip()
        sezony.setdefault(t, sid)
    for t in TEMPORADAS:
        destino = pasta / f"pol1_{t.replace('/', '-')}.json"
        if (destino.exists() and not refazer) or t not in sezony:
            continue
        pg = pegar(f"{base}/archsezon.php?id_sezon={sezony[t]}", cache / f"archsezon_{sezony[t]}.html", espera=2)
        pg = pg.decode("iso-8859-2", "replace")
        ligas = [(u, r) for u, r in re.findall(r'href="(/liga/\d+/liga\d+\.html)"[^>]*>([^<]+)<', pg)
                 if re.match(r"(?i)^(liga|i liga|.*ekstraklasa)\b", r.strip()) and not re.match(r"(?i)^ii", r.strip())
                 and not re.search(r"(?i)kobiet|futsal|młod|junior", r)]   # sem a liga feminina, o futsal e as reservas
        if any("ekstraklasa" in r.lower() for _, r in ligas):   # desde 2008/09 a "I liga" é a 2ª divisão
            ligas = [(u, r) for u, r in ligas if "ekstraklasa" in r.lower()]
        jogos = []
        for u, rot in ligas:
            pagina = pegar(base + u, cache / u.rsplit("/", 1)[1], espera=2).decode("iso-8859-2", "replace")
            for j in _jogos_90(pagina, t):
                jogos.append(dict(j, pagina=rot.strip(), url=base + u))
        destino.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"90minut {t}: {len(jogos)} jogos em {len(ligas)} páginas", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "1962-1990": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-pol-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes("liga-polaca", cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    alvo = [t for t in TEMPORADAS if "/" in t and t >= OGOL_DESDE] + ["2026/27"]
    for t in sorted((t for t in alvo if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"pol1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        js = calendario(eds[t], int(t[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
