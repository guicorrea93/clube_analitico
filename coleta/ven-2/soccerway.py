"""Soccerway (fonte da ven-2 achada pela revisão de 16/12/2026: VEN2-002, VEN2-003, VEN2-006, VEN2-019): o feed de
resultados embutido na página https://int.soccerway.com/venezuela/liga-futve-2-<ano>/results/ (formato Flashscore), como na
par-2 (coleta/par-2/soccerway.py). A página só traz a parte final de cada temporada (cerca de 105 jogos).

As páginas foram baixadas pela revisão em 16/12/2026 (data/cache/revisao/VEN2/sw_<ano>_res.html, só leitura); guardar()
copia delas só o feed para data/coleta/ven-2/soccerway/sw_<ano>.txt (não baixa nada).

Cuidado (revisão): no jogo decidido nos pênaltis o placar do Soccerway soma 1 gol ao vencedor (código de situação 11):
desse jogo vale só a data. Código 54 é jogo dado ("Awarded", W.O.).

Uso: jogos(ano) -> [{"id", "data", "rodada", "m", "v", "gm", "gv", "situacao"}] com os nomes já na grafia que
clubes_ven2.clube() reconhece; o dia é o da Venezuela (hora UTC - 4). python coleta/ven-2/soccerway.py [--guardar] [ano ...]
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ven-2" / "soccerway"
CACHE_REVISAO = RAIZ / "data" / "cache" / "revisao" / "VEN2"
URL = "https://int.soccerway.com/venezuela/liga-futve-2-{ano}/results/"
ANOS = range(2019, 2027)
# grafias do Soccerway -> grafia que clubes_ven2.clube() reconhece (a lista da revisão, revisao/VEN2/sw_x_pacote2.py)
NOMES = {"Frontera": "Real Frontera", "Miranda": "Deportivo Miranda", "Llaneros": "Llaneros de Guanare",
         "El Vigia": "Atlético El Vigía", "Barquisimeto": "Barquisimeto SC", "Bolivar": "Bolívar SC", "Libertador": "Libertador FC",
         "Titanes": "Titanes FC", "Inter de Barinas": "Hermanos Colmenárez", "Lala": "LALA FC", "Gran Valencia": "GV Maracay",
         "Urena": "Ureña SC", "Anzoategui FC": "Anzoátegui FC", "Maritimo": "CS Marítimo", "Monagas B": "Monagas SC B",
         "Puerto Cabello B": "Academia Puerto Cabello B", "UCV": "Universidad Central", "Lara": "Deportivo Lara",
         "Mineros": "Mineros de Guayana", "Aragua": "Aragua FC", "Angostura": "Angostura FC", "Heroes de Falcon": "Héroes de Falcón",
         "Fundacion AIFI": "Fundación AIFI", "Nueva Esparta": "Nueva Esparta FC", "Atletico Barinas": "Atlético Barinas",
         "Avila": "Atlético Ávila", "Zamora 2": "Zamora FC B", "Chico de Guayana": "Chicó de Guayana", "Furrial": "Atlético Furrial",
         "JBL Zulia": "Deportivo JBL Zulia", "Petroleros de Anzoategui": "Petroleros de Anzoátegui", "Vinotinto": "Ciudad Vinotinto",
         "Yaracuy": "Yaracuy FC", "Atletico La Cruz": "Atlético La Cruz", "Minerven": "Minervén", "Rayo Zuliano": "Deportivo Rayo Zuliano",
         "Ucv": "Universidad Central", "Local Andina": "Universidad de Los Andes"}
SITUACAO = {"3": "", "10": "prorrogação", "11": "pênaltis", "54": "dado"}


def guardar() -> None:
    PASTA.mkdir(parents=True, exist_ok=True)
    for ano in ANOS:
        t = (CACHE_REVISAO / f"sw_{ano}_res.html").read_text(encoding="utf-8", errors="replace")
        m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
        if not m:
            raise RuntimeError(f"{ano}: feed não achado")
        (PASTA / f"sw_{ano}.txt").write_text(f"# {URL.format(ano=ano)} (página baixada pela revisão em 16/12/2026: "
                                             f"data/cache/revisao/VEN2/sw_{ano}_res.html)\n" + m.group(1), encoding="utf-8")


def jogos(ano: int | str) -> list[dict]:
    arq = PASTA / f"sw_{ano}.txt"
    if not arq.exists():
        return []
    saida, vistos = [], set()
    for bloco in arq.read_text(encoding="utf-8").split("~AA÷")[1:]:
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c:
            continue
        ts = int(c.get("AD") or 0)
        dia = (dt.datetime.fromtimestamp(ts, dt.timezone.utc) - dt.timedelta(hours=4)).date().isoformat() if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        idj = bloco.split("¬", 1)[0]
        if (dia, c["AE"], c["AF"]) in vistos:   # o feed repete alguns jogos
            continue
        vistos.add((dia, c["AE"], c["AF"]))
        saida.append({"id": idj, "data": dia, "rodada": c.get("ER", ""), "m": NOMES.get(c["AE"], c["AE"]),
                      "v": NOMES.get(c["AF"], c["AF"]), "gm": int(gm) if gm.isdigit() else None,
                      "gv": int(gv) if gv.isdigit() else None, "situacao": SITUACAO.get(c.get("AC", ""), c.get("AC", ""))})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--guardar" in sys.argv:
        guardar()
    for a in [int(x) for x in sys.argv[1:] if x.isdigit()] or ANOS:
        js = jogos(a)
        print(a, len(js), "jogos", sorted({x for j in js for x in (j["m"], j["v"])}))
