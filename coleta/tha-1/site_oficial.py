"""Estádio e público pelo site oficial da Thai League (thaileague.co.th), 2019 a 2025/26 (pendências de fonte, 25/12/2026).

O site é um aplicativo que lê a API pública competition.tl.prod.c0d1um.io/thaileague/api/ (o endereço está no
main-es2017.js do site): "season-dropdown-public/" dá as temporadas (a mais antiga com a T1 é a 2019),
"tournament-dropdown-public/?season=<id>" os torneios de cada uma (a 1ª liga da lista é a T1) e
"match-day-match-public/?tournament=<id>&limit=40&page=<n>" os jogos, 40 por página, com data, hora, placar, estádio
("stadium_name_en") e público ("attendance_number"; 0 nos jogos de portões fechados da covid). Não tem os autores dos gols
nem os cartões. Cache (fora do git) em data/cache/thaileague-tha-1/ (tournaments_s<id>.json, jogos_t<id>_p<n>.json).

`python coleta/tha-1/site_oficial.py` grava data/coleta/tha-1/thaileague/<temporada>.json (vai para o git):
[{"id", "data", "hora", "m", "v", "gm", "gv", "estadio", "publico"}].
"""
from __future__ import annotations

import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "thaileague-tha-1"
SAIDA = RAIZ / "data" / "coleta" / "tha-1" / "thaileague"
# temporada do pacote -> id do torneio (a T1) na API
TORNEIO = {"2019": 33, "2020/21": 106, "2021/22": 131, "2022/23": 145, "2023/24": 175, "2024/25": 195, "2025/26": 207}


def _estadio(nome: str | None) -> str | None:
    """"RATCHABURI STADIUM" -> "Ratchaburi Stadium" (a API mistura maiúsculas e minúsculas)."""
    if not nome or not nome.strip():
        return None
    nome = re.sub(r"\s+", " ", nome).strip()
    return nome.title() if nome.isupper() else nome


def jogos(tp: str) -> list[dict]:
    arq = SAIDA / f"{tp.replace('/', '-')}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    for tp, t in TORNEIO.items():
        rs = []
        for arq in sorted(CACHE.glob(f"jogos_t{t}_p*.json"), key=lambda a: int(a.stem.rsplit("_p", 1)[1])):
            rs += json.loads(arq.read_text(encoding="utf-8"))["results"]
        saida = [{"id": r["id"], "data": r["start_date"], "hora": r["start_time"], "m": r["home_team_name_en"].strip(),
                  "v": r["away_team_name_en"].strip(), "gm": r["home_goal_count"], "gv": r["away_goal_count"],
                  "estadio": _estadio(r["stadium_name_en"]), "publico": r["attendance_number"] or None}
                 for r in rs if r["match_status"] == 2 and not r["is_cancel"]]
        (SAIDA / f"{tp.replace('/', '-')}.json").write_text(json.dumps(saida, ensure_ascii=False, separators=(",", ":")),
                                                            encoding="utf-8")
        print(tp, len(saida), "jogos;", sum(1 for x in saida if x["publico"]), "com público")


if __name__ == "__main__":
    main()
