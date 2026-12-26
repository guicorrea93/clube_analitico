"""Soccerway e transfermarkt da liga omanita (pendências de fonte, 26/12/2026).

- Soccerway: o feed embutido na página de resultados (formato Flashscore: ~AA÷id ¬AD÷hora unix ¬ER÷rodada
  ¬AE÷mandante ¬AF÷visitante ¬AG÷gols do mandante ¬AH÷gols do visitante; leitor copiado de coleta/mas-1/soccerway.py).
  As páginas ficam em data/cache/sw-oma-1/<ano>.html (fora do git):
  https://www.soccerway.com/oman/professional-league-<ano>/results/. O feed só traz as últimas rodadas (2010-2011: 104
  de 132 jogos, rodadas 7 a 22 e 8 das 6 primeiras; 2011-2012: 103 de 132, rodadas 6 a 22 e 1 da 4ª, mais a repescagem
  Al-Seeb x Salalah, que fica fora; 2025-2026: 106 de 182, rodadas 13 a 26). A data é a do dia em Omã (UTC+4).
- transfermarkt (OM1L, gesamtspielplan): data/cache/tm-oma-1/2025.html, os 182 jogos de 2025/26 (leitor comum,
  coleta/comum-asia/transfermarkt.ler). O transfermarkt não tem a liga antes de 2022/23 (o saison_id 2008 a 2012 abre a
  temporada atual).

`python coleta/oma-1/outras_fontes.py` extrai as páginas para data/coleta/oma-1/soccerway/<temporada>.json e
data/coleta/oma-1/transfermarkt/<temporada>.json (vão para o git). jogos(fonte, tp) -> [{"data", "rodada", "m", "v",
"gm", "gv"}] com o nome de exibição dos clubes (NOMES).
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "oma-1"
UTC4 = dt.timezone(dt.timedelta(hours=4))
# página do Soccerway -> temporada
SOCCERWAY = {"2010-2011": "2010/11", "2011-2012": "2011/12", "2025-2026": "2025/26"}
TRANSFERMARKT = {"2025": "2025/26"}
# nomes do Soccerway e do transfermarkt -> nome de exibição (clubes_oma.py); conferidos pelos placares iguais aos do
# pacote (98 de 104 em 2010/11, 103 de 103 em 2011/12, 172 de 182 no transfermarkt de 2025/26)
NOMES = {
    "Al Ahli/Sedab": "Ahli Sidab", "Al Nahda": "Al-Nahda de Buraimi", "Al Orouba": "Al-Oruba de Sur",
    "Al Nasr": "Al-Nasr de Salalah", "Al Suwaiq": "Al-Suwaiq", "Al Shabab": "Al-Shabab de Barka", "Muscat": "Muscat",
    "Al Talia": "Al-Tali'aa", "Salalah SC": "Salalah", "Saham": "Saham", "Oman Club": "Oman Club", "Dhofar": "Dhofar",
    "Fanja SC": "Fanja", "Al Msnaa": "Al-Musannah", "Sur Club": "Sur", "Al Seeb": "Al-Seeb", "Al Rustaq": "Al-Rustaq",
    "Al Samail": "Samail", "Bahla": "Bahla", "Ibri": "Ibri", "Al Khaboora": "Al-Khaburah", "Sohar": "Sohar",
    # transfermarkt
    "Al-Nahda Club": "Al-Nahda de Buraimi", "Samail SC": "Samail", "Al-Shabab SC (Oman)": "Al-Shabab de Barka",
    "Ibri Club": "Ibri", "Sur SC": "Sur", "Al-Nasr Club": "Al-Nasr de Salalah", "Dhofar Club": "Dhofar",
    "Saham Club": "Saham", "Bahla Club": "Bahla", "Al-Rustaq Club": "Al-Rustaq", "Sohar SC": "Sohar",
    "Al-Seeb Club": "Al-Seeb", "Al-Khaboura SC": "Al-Khaburah",
}


def _soccerway(arq: Path) -> list[dict]:
    t = arq.read_text(encoding="utf-8", errors="replace")
    saida, vistos = [], set()
    for bloco in t.split("~AA÷")[1:]:
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:   # o feed repete a última rodada (mesmo id): conta uma vez
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c or not (c.get("AG", "").isdigit() and c.get("AH", "").isdigit()):
            continue
        ts = int(c.get("AD", "0") or 0)
        quando = dt.datetime.fromtimestamp(ts, UTC4) if ts else None
        rod = c.get("ER", "")
        saida.append({"id": jid, "data": quando.date().isoformat() if quando else None,
                      "rodada": int(rod.split()[-1]) if rod.startswith("Round ") and rod.split()[-1].isdigit() else None,
                      "fase": "Liga" if rod.startswith("Round ") else rod,
                      "m": c["AE"], "v": c["AF"], "gm": int(c["AG"]), "gv": int(c["AH"])})
    return sorted(saida, key=lambda x: (x["data"] or "", x["m"]))


def jogos(fonte: str, tp: str) -> list[dict]:
    """Os jogos da liga (fase "Liga") da fonte ("soccerway" ou "transfermarkt") na temporada, com o nome de exibição."""
    arq = DADOS / fonte / (tp.replace("/", "-") + ".json")
    if not arq.exists():
        return []
    return [dict(x, m=NOMES[x["m"]], v=NOMES[x["v"]]) for x in json.loads(arq.read_text(encoding="utf-8"))
            if x.get("fase", "Liga") == "Liga"]


def main() -> None:
    import transfermarkt as T   # leitor comum (coleta/comum-asia/transfermarkt.py)
    for pagina, tp in SOCCERWAY.items():
        arq = RAIZ / "data" / "cache" / "sw-oma-1" / f"{pagina}.html"
        js = _soccerway(arq)
        (DADOS / "soccerway").mkdir(parents=True, exist_ok=True)
        (DADOS / "soccerway" / (tp.replace("/", "-") + ".json")).write_text(json.dumps(js, ensure_ascii=False, indent=0),
                                                                            encoding="utf-8")
        print("soccerway", tp, len(js), "jogos")
    for pagina, tp in TRANSFERMARKT.items():
        js = T.ler(RAIZ / "data" / "cache" / "tm-oma-1" / f"{pagina}.html")
        (DADOS / "transfermarkt").mkdir(parents=True, exist_ok=True)
        (DADOS / "transfermarkt" / (tp.replace("/", "-") + ".json")).write_text(
            json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print("transfermarkt", tp, len(js), "jogos")


if __name__ == "__main__":
    main()
