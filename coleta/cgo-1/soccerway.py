"""Soccerway (2ª fonte dos jogos do Congo, 2011 a 2025): o feed de resultados embutido na página
https://www.soccerway.com/republic-of-the-congo/ligue-1-<rótulo>/results/ (formato Flashscore), ~105 jogos por temporada
(o fim de cada uma: a página mostra só os últimos).

- 2011 e 2012: a RSSSF só traz as tabelas das poules; os jogos das poules entram do Soccerway, conferidos com as tabelas
  da RSSSF, com "jogos incompletos" (como a D-78 na civ-1 e a D-88 na lby-1; CGO1-019);
- 2013 a 2025: só conferência; o placar fica o da RSSSF (as tabelas fecham com ele) e a outra versão vai na observação; a
  data vazia no pacote é preenchida pelo Soccerway, com a fonte no jogo (D-61; CGO1-024).

- extrair: grava só o feed (data/coleta/cgo-1/soccerway/sw_<rótulo>.txt) a partir da página baixada pela revisão em
  16/12/2026 (data/cache/revisao/CGO1/sw_<rótulo>.html, revisao/CGO1/baixar_sw.py), sem baixar de novo;
- jogos(temporada): [{"id", "data", "rodada", "fase", "m", "v", "gm", "gv"}] com os nomes de exibição do pacote; o dia é o
  do Congo (UTC+1).

Uso: python coleta/cgo-1/soccerway.py   (extrai os feeds e mostra quantos jogos e os nomes não reconhecidos)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "cgo-1" / "soccerway"
CACHE = RAIZ / "data" / "cache" / "revisao" / "CGO1"
URL = "https://www.soccerway.com/republic-of-the-congo/ligue-1-{rot}/results/"
# rótulo do Soccerway -> temporada do pacote
TEMPORADA = {"2011": "2011", "2012": "2012", "2013": "2013", "2014": "2014", "2015": "2015", "2016": "2016",
             "2017": "2017", "2018": "2018", "2018-2019": "2018/19", "2019-2020": "2019/20", "2020-2021": "2021",
             "2021-2022": "2021/22", "2022-2023": "2022/23", "2023-2024": "2023/24", "2024-2025": "2025"}
# grafia do Soccerway -> nome de exibição do pacote (clubes_cgo)
NOMES = {
    "ACJM": "ACJM de Pointe-Noire", "AS BNG": "Bana Nouvelle Génération", "AS Penarol": "AS Penarol",
    "AS Police": "AS Police de Brazzaville", "ASICO": "ASICO Sport de Dolisie", "Ajax de Ouenze": "Ajax de Ouenzé",
    "Bilombe": "FC Bilombé", "Bougainvillees": "JS Bougainvillées", "CARA Brazzaville": "CARA", "CD Jeunes": "Club des Jeunes",
    "Cheminots": "AS Cheminots de Pointe-Noire", "Cuvette": "FC Cuvette", "Diables Noirs": "Diables Noirs",
    "Etoile du Congo": "Etoile du Congo de Brazzaville", "Inter Club": "Inter Club de Brazzaville",
    "Inter PN": "Inter Club de Pointe-Noire", "JS Talangai": "JS Talangaï", "Jeunes Fauves": "Jeunes Fauves de Dolisie",
    "Juk": "AS Jeunesse Unie de Kintélé", "Kimbonguila Kinkala": "AS Kimbonguéla de Kinkala", "Kondzo": "FC Kondzo",
    "La Mancha": "CS La Mancha", "Leopard": "AC Léopards de Dolisie", "Moranzambe": "Arc-en-Ciel Morandzambé",
    "Muni Sport": "Munisport", "Nathalys": "FC Nathaly's", "Nico-Nicoye": "Nico-Nicoyé", "Olympic de Nkayi": "Olympic de Nkayi",
    "Olympique Vision": "Olympic Vision", "Otoho d'Oyo": "AS Otohô", "Patronage Sainte-Anne": "Patronage Sainte-Anne",
    "Pigeon Vert": "Pigeon Vert", "Pontenegrine": "AS Ponténégrine", "Poto-Poto": "JS Poto-Poto",
    "RCB": "Racing Club de Brazzaville", "RCST": "RCST de Dolisie", "Racine": "FC Racine",
    "Saint Michel de Loukolela": "Saint Michel de Loukoléla", "Saint-Pierre": "US Saint-Pierre",
    "St-Michel Ouenze": "Saint Michel de Ouenzé", "St. Michel de Madingou": "Saint-Michel de Madingou",
    "Tongo FC Jambon": "Tongo FC", "V. Club Mokanda": "V.Club Mokanda", "Vegas": "AS Vegas",
}
# grafia que muda de clube numa temporada (2014: o Soccerway chama o AS Ponténégrine, ASP, de "AS Police"; o AS Police
# de Brazzaville não jogou a 2014)
NOMES_TEMPORADA = {"2014": {"AS Police": "AS Ponténégrine"}}


def extrair(rot: str) -> Path:
    t = (CACHE / f"sw_{rot}.html").read_text(encoding="utf-8", errors="replace")
    # o feed "results" tem a lista inteira que a página mostra; o "summary-results" é só o resumo
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t) or \
        re.search(r"initialFeeds\[['\"]summary-results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    if not m:
        raise RuntimeError(f"{rot}: feed não achado na página")
    PASTA.mkdir(parents=True, exist_ok=True)
    arq = PASTA / f"sw_{rot}.txt"
    arq.write_text(f"# {URL.format(rot=rot)} (baixado pela revisão em 2026-12-16)\n" + m.group(1), encoding="utf-8")
    return arq


def jogos(temporada: str) -> list[dict]:
    rot = next((r for r, t in TEMPORADA.items() if t == temporada), None)
    arq = PASTA / f"sw_{rot}.txt"
    if rot is None or not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8")
    nomes = {**NOMES, **NOMES_TEMPORADA.get(temporada, {})}
    saida, vistos = [], set()
    for bloco in t.split("~AA÷")[1:]:
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:   # o feed repete a última rodada (mesmo id): conta uma vez
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c:
            continue
        ts = int(c.get("AD") or 0)
        dia = dt.datetime.fromtimestamp(ts, dt.timezone(dt.timedelta(hours=1))).date().isoformat() if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        er = c.get("ER", "")
        saida.append({"id": jid, "data": dia, "rodada": int(r.group(1)) if (r := re.fullmatch(r"Round (\d+)", er)) else None,
                      "fase": "" if er.startswith("Round") else er, "m": nomes.get(c["AE"], "?" + c["AE"]),
                      "v": nomes.get(c["AF"], "?" + c["AF"]),
                      "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for rot, temp in TEMPORADA.items():
        if (CACHE / f"sw_{rot}.html").exists():
            extrair(rot)
        js = jogos(temp)
        print(temp, len(js), "jogos", sorted({x for j in js for x in (j["m"], j["v"]) if x.startswith("?")}),
              sorted({j["fase"] for j in js}), flush=True)
