"""Baixa as fontes da Supercopa de Ecuador (ecu-supercopa) para data/coleta/ecu-supercopa/.

- wikipedia/es_geral.txt: "Supercopa de Ecuador" (espanhol; cuadro de honor: campeões, 2022 e 2024 "Torneo no disputado");
- wikipedia/es_<ano>.txt: "Supercopa de Ecuador <ano>" (espanhol; fichas {{Partidos}}), 2020, 2021, 2023, 2025 e 2026;
- wikipedia/en_geral.txt e en_<ano>.txt: "Supercopa Ecuador" e "<ano> Supercopa Ecuador" (inglês; 2ª fonte: data, placar,
  pênaltis e estádio de cada jogo);
- espn/ecu.supercopa_<ano>.json: placar diário da ESPN (liga ecu.supercopa), só nas janelas em que a Supercopa foi ou ia
  ser jogada (a API responde um dia por pedido e não aceita intervalo): de 15/1 ao fim de fevereiro de cada ano de 2020 a
  2026, mais junho de 2021 (o torneio adiado) e maio de 2026 (a edição jogada em 13/5). Sem cache em data/cache: os dias
  sem jogo não são guardados.

Uso: python coleta/ecu-supercopa/baixar.py [wiki|espn]   (1 s entre os pedidos da Wikipédia; action=raw com User-Agent)
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from espn import URL, resumir  # noqa: E402

DESTINO = RAIZ / "data" / "coleta" / "ecu-supercopa"
UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}
ANOS = (2020, 2021, 2023, 2025, 2026)
PAGINAS = {"es_geral": ("es", "Supercopa de Ecuador"), "en_geral": ("en", "Supercopa Ecuador"),
           **{f"es_{a}": ("es", f"Supercopa de Ecuador {a}") for a in ANOS},
           **{f"en_{a}": ("en", f"{a} Supercopa Ecuador") for a in ANOS}}
LIGA = "ecu.supercopa"


def _abrir(url: str) -> bytes | None:
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return None
            time.sleep(5 * (t + 1))
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(5 * (t + 1))
    raise RuntimeError(url)


def wiki() -> None:
    pasta = DESTINO / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for chave, (lingua, titulo) in PAGINAS.items():
        url = (f"https://{lingua}.wikipedia.org/w/index.php?title={urllib.parse.quote(titulo.replace(' ', '_'))}"
               "&action=raw")
        t = (_abrir(url) or b"").decode("utf-8")
        (pasta / f"{chave}.txt").write_text(t, encoding="utf-8", newline="\n")
        print(f"{chave}: {titulo} ({lingua}), {len(t)} caracteres")
        time.sleep(1)


def _janelas(ano: int) -> list[tuple[date, date]]:
    js = [(date(ano, 1, 15), date(ano, 3, 1) - timedelta(days=1))]
    if ano == 2021:
        js.append((date(2021, 6, 1), date(2021, 6, 30)))
    if ano == 2026:
        js.append((date(2026, 5, 1), date(2026, 5, 31)))
    return js


def espn() -> None:
    pasta = DESTINO / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for ano in range(2020, 2027):
        jogos, vistos = [], set()
        for ini, fim in _janelas(ano):
            dia = ini
            while dia <= fim:
                bruto = _abrir(URL.format(liga=LIGA, dia=dia.strftime("%Y%m%d")))
                for ev in json.loads(bruto or b"{}").get("events", []):
                    if ev["id"] not in vistos:
                        vistos.add(ev["id"])
                        jogos.append({**resumir(ev), "temporada": ev.get("season", {}).get("year")})
                dia += timedelta(days=1)
                time.sleep(0.3)
        jogos.sort(key=lambda j: j["data_hora"])
        (pasta / f"{LIGA}_{ano}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        print(ano, len(jogos), "jogos", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    qual = sys.argv[1:] or ["wiki", "espn"]
    if "wiki" in qual:
        wiki()
    if "espn" in qual:
        espn()
