"""Baixa os jogos da Superliga do site da liga (PFL, pfl.uz; API pública api.pfl.uz/v1/web) e grava um resumo por
temporada em data/coleta/uzb-1/pfl/<ano>.json.

Pendência de fonte de 25/12/2026 (autores, cartões, estádio e hora local). O site tem as temporadas 2016 e 2018 a 2026
(a lista vem de game/options). Para cada temporada: game/calendar?tournamentId=1&seasonId=<id> (rodada, data e hora de
início em UTC, estádio, público, mandante, visitante, placar, jogo dado "techDef") e, para cada jogo, game/<id> (os
lances com minuto, acréscimo, tipo e jogador). Tipos dos lances (código do site, entry.js): 1 gol, 2 gol de pênalti,
3 pênalti perdido, 8 gol contra, 4 amarelo, 7 segundo amarelo, 5 vermelho, 6 substituição, 9 e 10 disputa de pênaltis.

As respostas ficam em data/cache/pfl-uzb-1/ (fora do git): cal_<ano>.json e jogo_<id>.json.

Uso: python coleta/uzb-1/baixar_pfl.py [ano ...]   (sem argumento: todas as temporadas do site)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "pfl-uzb-1"
PASTA = RAIZ / "data" / "coleta" / "uzb-1" / "pfl"
API = "https://api.pfl.uz/v1/web/"


def _get(caminho: str, arq: Path):
    b = pegar(API + caminho, arq, espera=1.5)
    return json.loads(b)["data"] if b else None


def _nome(p: dict | None) -> str:
    if not p:
        return ""
    return " ".join(x for x in ((p.get("firstNameEn") or p.get("firstName") or "").strip(),
                                (p.get("lastNameEn") or p.get("lastName") or "").strip()) if x)


def temporada(sid: int, ano: int) -> list[dict]:
    cal = _get(f"game/calendar?tournamentId=1&seasonId={sid}", CACHE / f"cal_{ano}.json")
    saida = []
    for t in cal["table"]:
        for m in t.get("matches") or []:
            if m.get("colspan"):
                continue
            det = _get(f"game/{m['id']}", CACHE / f"jogo_{m['id']}.json") or {}
            casa, fora = m["homeTeam"]["club"]["id"], m["awayTeam"]["club"]["id"]
            lances = [{"lado": "m" if e["clubId"] == casa else "v" if e["clubId"] == fora else None, "tipo": e["type"],
                       "minuto": e.get("time"), "acrescimo": e.get("extraTime"), "jogador": _nome(e.get("primaryPlayer")),
                       "pfl_jogador": e.get("primaryPlayerId")} for e in det.get("events") or []]
            saida.append({"pfl_id": m["id"], "rodada": t.get("title"), "inicio_utc": m.get("startDate"),
                          "estadio": (m.get("stadium") or {}).get("titleEn") or (m.get("stadium") or {}).get("title"),
                          "publico": m.get("fansCount"), "m": m["homeTeam"]["club"]["titleEn"] or m["homeTeam"]["club"]["title"],
                          "v": m["awayTeam"]["club"]["titleEn"] or m["awayTeam"]["club"]["title"],
                          "m_time": m["homeTeam"].get("titleEn") or m["homeTeam"].get("title"),
                          "v_time": m["awayTeam"].get("titleEn") or m["awayTeam"].get("title"),
                          "gm": m.get("homeGoal"), "gv": m.get("awayGoal"), "dado": bool(m.get("techDefId")),
                          "lances": lances})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    op = _get("game/options", CACHE / "options.json")
    quero = {int(a) for a in sys.argv[1:]}
    for s in sorted(op["seasons"], key=lambda s: s["year"]):
        if quero and s["year"] not in quero:
            continue
        jogos = temporada(s["id"], s["year"])
        (PASTA / f"{s['year']}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        gols = sum((j["gm"] or 0) + (j["gv"] or 0) for j in jogos)
        lg = sum(1 for j in jogos for l in j["lances"] if l["tipo"] in (1, 2, 8))
        print(s["year"], len(jogos), "jogos", gols, "gols", lg, "lances de gol", flush=True)
