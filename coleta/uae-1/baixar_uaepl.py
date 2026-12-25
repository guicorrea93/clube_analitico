"""Baixa do site oficial da liga (uaeproleague.ae, a UAE Pro League) os jogos da 1ª divisão de 2008/09 em diante e
extrai cada temporada para data/coleta/uae-1/uaepl/<fim>.json (fim = ano em que a temporada termina).

- A lista da temporada vem num pedido só ("fixtures/matches" com a rodada em branco): rodada, data, hora, mandante,
  visitante, placar, estádio e o código da página do jogo. Fica em data/cache/uaepl-uae-1/lista_<fim>.json (fora do git).
- Com --jogos, baixa também a página de cada jogo (data/cache/uaepl-uae-1/jogo/<codigo>.html.gz, comprimida) e extrai
  a linha do tempo: gols (o lado pelo ícone: bola azul = mandante, "Group 10417" = visitante; gol contra pelo clube do
  jogador na lista de jogadores da página), cartões (o clube pela lista de jogadores) e o número de substituições.
  A linha do tempo só existe de 2018/19 em diante (antes, as páginas vêm vazias, salvo um ou outro jogo).

O site não tem 2006/07 nem 2007/08 nem o público dos jogos (o widget da Opta esconde). Pesquisa de 25/12/2026 (pendências
de fonte da Ásia).

Uso: python coleta/uae-1/baixar_uaepl.py [--jogos] [--so-baixar] [fim ...]
"""
from __future__ import annotations

import gzip
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "uaepl-uae-1"
SAIDA = RAIZ / "data" / "coleta" / "uae-1" / "uaepl"
BASE = "https://www.uaeproleague.ae/en/"
# id da fase de liga de cada temporada no site (o "var season" da página de jogos; a 1ª opção de cada temporada)
LIGA = {2009: "98a49220-7f1e-11eb-81e1-cfe80e72eb76", 2010: "98a49220-7f1e-11eb-81e1-cfe80e72eb66",
        2011: "0c8d9c50-6a3f-11eb-abea-f59ee726fay9", 2012: "0c8d9c50-6a3f-11eb-abea-f59ee726fax9",
        2013: "0c8d9c50-6a3f-11eb-abea-f59ee726fab9", 2014: "c08fa630-6a38-11eb-8498-4dd725155205",
        2015: "85706d40-6a34-11eb-a1bf-056e272802ea", 2016: "14dac730-6964-11eb-950d-69b91f0a8daa",
        2017: "14dac730-6964-11eb-950d-69b91f0a8dca", 2018: "b5112250-08e2-11eb-a8af-57af9738f15c",
        2019: "33098790-081f-11eb-8917-459cb6e088f4", 2020: "cca1abe0-e5df-11ea-a862-d17b5834b39e",
        2021: "28e61960-e6b0-11ea-9df6-53a3a87a220f", 2022: "1167a750-e7cd-11eb-b02e-03eecfde3025",
        2023: "226f5de0-0273-11ed-962c-fd1e30575aef", 2024: "b657ff00-0f33-11ee-9af7-a3b983d62145",
        2025: "4191a490-3c62-11ef-9586-1d1cfcc58710", 2026: "5c8e6ba0-5728-11f0-9b1f-e3f62e1405e2"}
COM_LINHA_DO_TEMPO = range(2019, 2027)
MES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


def _txt(s: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def _chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", html.unescape(nome)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]+", " ", s).strip()


def lista(fim: int) -> list[dict]:
    b = pegar(f"{BASE}fixtures/matches?seasonCompetitionId={LIGA[fim]}&weekNumber=&teamId=", CACHE / f"lista_{fim}.json",
              espera=2.0)
    h = json.loads(b)["html"]
    saida = []
    for bloco in re.split(r'<div class="upcomingMatches__box" id="matchList_', h)[1:]:
        bloco = re.sub(r"<!--.*?-->", "", bloco, flags=re.S)
        nomes = [_txt(x) for x in re.findall(r'<span class="upcomingMatches__club-name[^"]*">(.*?)</span>', bloco, re.S)]
        placar = re.search(r'upcomingMatches__score">\s*(\d+)\s*:\s*(\d+)', bloco)
        datas = [_txt(x) for x in re.findall(r'upcomingMatches__time-info-date">(.*?)</span>', bloco, re.S)]
        hora = re.search(r'upcomingMatches__time-info-num">\s*(\d\d:\d\d)', bloco)
        rod = re.match(r"GW\s*(\d+)", datas[0]) if datas else None
        md = re.search(r"(\d{1,2})\s+([A-Z][a-z]{2})\s+(\d{4})", datas[-1]) if datas else None
        est = re.search(r'upcomingMatches__stadium-name">(.*?)</span>', bloco, re.S)
        cod = re.search(r'/en/fixtures/([0-9a-z-]{30,})"', bloco)
        estado = re.search(r'upcomingMatches__time-top">(.*?)</span>', bloco, re.S)
        saida.append({"id": re.match(r"[0-9a-z]+", bloco).group(), "codigo": cod.group(1) if cod else None,
                      "rodada": int(rod.group(1)) if rod else None,
                      "data": f"{md.group(3)}-{MES[md.group(2)]:02d}-{int(md.group(1)):02d}" if md else None,
                      "hora": hora.group(1) if hora else None, "mandante": nomes[0], "visitante": nomes[1],
                      "gm": int(placar.group(1)) if placar else None, "gv": int(placar.group(2)) if placar else None,
                      "estado": _txt(estado.group(1)) if estado else "", "estadio": _txt(est.group(1)) if est else None})
    return saida


def pagina(codigo: str) -> str | None:
    destino = CACHE / "jogo" / f"{codigo}.html.gz"
    if destino.exists():
        return gzip.decompress(destino.read_bytes()).decode("utf-8", "replace")
    b = pegar(f"{BASE}fixtures/{codigo}", None, espera=2.0)
    if b is None:
        return None
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(gzip.compress(b))
    return b.decode("utf-8", "replace")


def _nome(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def linha_do_tempo(s: str, mandante: str, visitante: str) -> dict:
    """Eventos da página do jogo, sem resolver o clube: {"gols": [{lado (pelo ícone; None no gol contra), jogador, minuto,
    tipo}], "cartoes": [{jogador, minuto, cor}], "subs": [{clube, sai, entra}], "jogadores": {chave do nome: clube},
    "outros": [texto]}. A lista de jogadores da página (de 2019/20 em diante) e as substituições dão o clube de cada nome."""
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    jogadores = {}
    for nome, clube in re.findall(r'plChkName">([^<]*)</span>\s*<span class="calender-parent__player-club">([^<]*)</span>', s):
        jogadores.setdefault(_chave(nome), set()).add(_txt(clube))
    gols, cartoes, subs, outros = [], [], [], []
    for b in re.split(r'<div class="match-summerySec">', s)[1:]:
        b = b[:3000]
        mi = re.search(r"<strong>\s*(\d+)'\s*</strong>", b)
        icone = (re.findall(r'web/images/([^"]+)"', b) or [""])[0]
        m_tx = re.search(r'final-score-text--1">(.*?)</div>', b, re.S)
        tx = _txt(m_tx.group(1)) if m_tx else ""
        minuto = int(mi.group(1)) if mi else None
        m = re.match(r"(Goal|Own goal|Penalty goal|Penalty) - Goal by (.+?)(?: Assist By - .*)?$", tx)
        if m:
            contra = m.group(1) == "Own goal"
            lado = None if contra else "m" if icone == "footballBluematch.svg" else "v" if icone == "Group 10417.png" else None
            gols.append({"lado": lado, "jogador": _nome(m.group(2)), "minuto": minuto,
                         "tipo": "contra" if contra else "penalti" if m.group(1).startswith("Penalty") else "normal"})
            continue
        m = re.match(r"(Yellow|Red) Card - (.+)$", tx)
        if m:
            cartoes.append({"jogador": _nome(m.group(2)), "minuto": minuto, "icone": icone,
                            "cor": "amarelo" if m.group(1) == "Yellow" else "vermelho"})
            continue
        m = re.match(r"Substitute - (.+?) replaced (.+?) to (.+)$", tx)
        if m:
            subs.append({"clube": m.group(1).strip(), "sai": _nome(m.group(2)), "entra": _nome(m.group(3))})
            continue
        if tx:
            outros.append(tx)
    return {"gols": gols, "cartoes": cartoes, "subs": subs, "outros": outros,
            "jogadores": {k: sorted(v) for k, v in jogadores.items()}}


def resolver(js: list[dict]) -> None:
    """Dá o lado ("m"/"v") aos cartões e aos gols contra de cada jogo da temporada: o clube do jogador vem da lista de
    jogadores da página, das substituições e dos gols com ícone, no jogo e, se não houver, na temporada (só quando o
    nome tem um clube só, e ele é um dos dois do jogo). O que não se resolve vai para "sem_lado"."""
    temporada = {}
    for j in js:
        tl = j.get("tl")
        if not tl:
            continue
        lado = {"m": j["mandante"], "v": j["visitante"]}
        pares = [(k, c) for k, cs in tl["jogadores"].items() for c in cs]
        pares += [(_chave(x[p]), x["clube"]) for x in tl["subs"] for p in ("sai", "entra")]
        pares += [(_chave(g["jogador"]), lado[g["lado"]]) for g in tl["gols"] if g["lado"]]
        j["_clubes"] = {}
        for k, c in pares:
            j["_clubes"].setdefault(k, set()).add(c)
            temporada.setdefault(k, set()).add(c)
    for j in js:
        tl = j.get("tl")
        if not tl:
            continue
        lado_de = {j["mandante"]: "m", j["visitante"]: "v"}

        def lado(nome: str) -> str | None:
            k = _chave(nome)
            for fonte in (j["_clubes"], temporada):
                cs = fonte.get(k, set())
                if cs:
                    return lado_de.get(next(iter(cs))) if len(cs) == 1 else None
            return None
        gols, cartoes, sem_lado = [], [], []
        for g in tl["gols"]:
            if g["tipo"] == "contra":
                dono = lado(g["jogador"])
                g = dict(g, lado={"m": "v", "v": "m"}.get(dono))
            (gols if g["lado"] else sem_lado).append(g)
        if [g for g in sem_lado if g["tipo"] == "contra"] and len(sem_lado) == sum(1 for g in sem_lado if g["tipo"] == "contra"):
            falta = (j["gm"] - sum(1 for g in gols if g["lado"] == "m"), j["gv"] - sum(1 for g in gols if g["lado"] == "v"))
            if sorted(falta) == [0, len(sem_lado)]:   # todos os gols contra só podem ser de um lado
                for g in sem_lado:
                    gols.append(dict(g, lado="m" if falta[0] else "v"))
                sem_lado = []
        for c in tl["cartoes"]:
            c = dict(c, lado=lado(c["jogador"]))
            (cartoes if c["lado"] else sem_lado).append(c)
        j["eventos"] = {"gols": gols, "cartoes": cartoes, "subs": len(tl["subs"]), "sem_lado": sem_lado + [
            {"texto": t} for t in tl["outros"]]}
        del j["tl"], j["_clubes"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    com_jogos = "--jogos" in args
    so_baixar = "--so-baixar" in args
    anos = [int(a) for a in args if a.isdigit()] or sorted(LIGA)
    SAIDA.mkdir(parents=True, exist_ok=True)
    for fim in anos:
        js = lista(fim)
        if com_jogos and fim in COM_LINHA_DO_TEMPO:
            for k, j in enumerate(js, 1):
                if j["codigo"] and j["gm"] is not None:
                    s = pagina(j["codigo"])
                    if s is not None and not so_baixar:
                        j["tl"] = linha_do_tempo(s, j["mandante"], j["visitante"])
                if k % 50 == 0:
                    print(fim, k, flush=True)
            resolver(js)
        if not so_baixar:
            (SAIDA / f"{fim}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(fim, len(js), "jogos", sum(1 for j in js if j["gm"] is not None), "com placar", flush=True)
