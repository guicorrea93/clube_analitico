"""Soccerway (3ª fonte da bol-2, achada pela revisão em 16/12/2026; BOL2-008, BOL2-009, BOL2-010): o feed de resultados
embutido na página https://int.soccerway.com/bolivia/<torneio>/results/ (formato Flashscore), Nacional B 2012/13 a 2015/16 e
Copa Simón Bolívar 2016/17 a 2026.

- extrair: grava só o feed (data/coleta/bol-2/soccerway/sw_<temporada>.txt), não a página inteira, das páginas que a revisão
  já baixou em 16/12/2026 (data/cache/revisao/BOL2/sw_*.html, só leitura) ou, com --baixar, da página do site;
- jogos(temporada): [{"data", "rodada", "m", "v", "gm", "gv"}] com os nomes do Soccerway; o dia é o da Bolívia (hora UTC - 4).
  ATENÇÃO: no jogo decidido nos pênaltis, o feed soma 1 gol ao vencedor (BOL2-012): use só a data e o mando;
- mapa(temporada, jogos_pacote): nome do Soccerway -> clube do pacote, pelos jogos com a mesma data (até 1 dia) e o mesmo
  placar (como o revisao/BOL2/sw_x_pacote.py da revisão), mais as grafias conferidas à mão (NOMES).

Uso: python coleta/bol-2/soccerway.py [--baixar] [temporada ...]   (sem temporada: todas)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "bol-2" / "soccerway"
CACHE_REVISAO = RAIZ / "data" / "cache" / "revisao" / "BOL2"
# temporada do pacote -> (página do Soccerway, arquivo da revisão)
PAGINAS = {"2012/13": ("nacional-b-2012-2013", "sw_nacb2013"), "2013/14": ("nacional-b-2013-2014", "sw_nacb2013-2014"),
           "2014/15": ("nacional-b-2014-2015", "sw_nacb2014-2015"), "2015/16": ("nacional-b-2015-2016", "sw_nacb2015-2016"),
           "2016/17": ("copa-simon-bolivar-2016-2017", "sw_csb2016-2017"),
           **{str(a): (f"copa-simon-bolivar-{a}", f"sw_csb{a}") for a in range(2017, 2027)}}
URL = "https://int.soccerway.com/bolivia/{pagina}/results/"
# grafias do Soccerway com poucos jogos para o voto (conferidas à mão pela revisão, revisao/BOL2/sw_x_pacote.py, MANUAL)
NOMES = {'Academia Santa Cruz': 'Academia FC de Santa Cruz', 'Amdecar': 'AMDECAR', 'America de Villazon': 'América de Villazón',
         'Argentinos Juniors': 'Argentinos Juniors de Santa Cruz', 'Atletico Warnes': 'Atlético Warnes',
         'Atletico de Padilla': 'Atlético La U de Padilla', 'Blooming De Guayaramerin': 'Blooming de Guayaramerín',
         'C.A. Chocorosi': 'Chocorosi', 'CD Ingenio': 'Ingenio Fútbol', 'CM Poopo': 'Cooperativa Minera Poopó',
         'Caracollo': '22 de Octubre de Caracollo', 'El Tejar': 'Liga Deportiva El Tejar', 'Ferroviario': 'Ferroviario de Santa Cruz',
         'Millonarios': 'Millonarios de Cochabamba', 'Monteagudo': 'Real Monteagudo', 'Moto Club': 'Moto Club de Cobija',
         'Municipal Achocalla': 'Achocalla', 'Olympic FC': 'Olympic de Cochabamba', 'Pucarani': 'Municipal Pucarani',
         'Real Candua': 'Real Candúa', 'Rio San Juan': 'Río San Juan Humi',
         # 25/12/2026: em 2025 o pacote quase não tem data (a RSSSF não dá) e o voto não acha estes
         'U. Sucre': 'Universitario de Sucre', 'U. Pando': 'Universitario de Pando'}


def _feed(html: str) -> str | None:
    # o feed "results" tem a lista inteira que a página mostra; o "summary-results" é só o resumo (os ~20 últimos jogos)
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", html)
    return m.group(1) if m else None


def _arquivo(temporada: str) -> Path:
    return PASTA / f"sw_{temporada.replace('/', '-')}.txt"


def extrair(temporada: str, baixar: bool = False) -> Path:
    pagina, arq_rev = PAGINAS[temporada]
    url = URL.format(pagina=pagina)
    if baixar:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                                                 "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"})
        html, origem = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", errors="replace"), f"baixado em {dt.date.today()}"
    else:
        f = CACHE_REVISAO / f"{arq_rev}.html"
        html, origem = f.read_text(encoding="utf-8", errors="replace"), f"página baixada pela revisão em 16/12/2026 ({f.name})"
    feed = _feed(html)
    if feed is None:
        raise RuntimeError(f"{temporada}: feed não achado na página")
    PASTA.mkdir(parents=True, exist_ok=True)
    arq = _arquivo(temporada)
    arq.write_text(f"# {url} ({origem})\n" + feed, encoding="utf-8")
    return arq


def jogos(temporada: str) -> list[dict]:
    arq = _arquivo(temporada)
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
        k = (dia, c["AE"], c["AF"])
        if k in vistos:
            continue
        vistos.add(k)
        saida.append({"data": dia, "rodada": c.get("ER", ""), "m": c["AE"], "v": c["AF"],
                      "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None})
    return saida


def mapa(temporada: str, pacote: list[tuple[str, str, int | None, int | None, str | None]], resolve=None) -> dict[str, str]:
    """Nome do Soccerway -> clube do pacote, pelos votos dos jogos da mesma temporada com data (até 1 dia) e placar iguais
    (no mesmo sentido vale 1; ao contrário, 1/2 para cada lado); fica o nome com pelo menos 2 votos. pacote: [(m, v, gm, gv,
    data)]. Sem votos (2025: a RSSSF não dá as datas), resolve(nome) (as regras de clubes da liga), só se der um clube da
    edição."""
    votos: dict[str, Counter] = defaultdict(Counter)
    D = dt.date.fromisoformat
    for j in jogos(temporada):
        if j["gm"] is None or not j["data"]:
            continue
        for m, v, gm, gv, data in pacote:
            if not data or gm is None or abs((D(data) - D(j["data"])).days) > 1:
                continue
            if (gm, gv) == (j["gm"], j["gv"]):
                votos[j["m"]][m] += 1
                votos[j["v"]][v] += 1
            elif (gv, gm) == (j["gm"], j["gv"]):
                votos[j["m"]][v] += 0.5
                votos[j["v"]][m] += 0.5
    saida = {n: c.most_common(1)[0][0] for n, c in votos.items() if c and c.most_common(1)[0][1] >= 2}
    saida.update(NOMES)
    if resolve:
        da_edicao = {c for m, v, *_ in pacote for c in (m, v)}
        for j in jogos(temporada):
            for n in (j["m"], j["v"]):
                if n not in saida and (c := resolve(n)) in da_edicao:
                    saida[n] = c
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    baixar = "--baixar" in args
    for t in [a for a in args if a != "--baixar"] or list(PAGINAS):
        arq = extrair(t, baixar)
        print(t, len(jogos(t)), "jogos ->", arq.name, flush=True)
        if baixar:
            time.sleep(2)
