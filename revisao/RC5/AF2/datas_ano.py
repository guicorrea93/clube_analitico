"""RC5 AF2: sinais de ANO errado nas datas, nas 7 ligas do grupo, no pacote atual e no de 03/12 (fd10782e).
(1) jogo com data a mais de 150 dias da mediana da sua rodada (mesma temporada, fase e grupo);
(2) jogo antes da 1ª rodada da fase em mais de 30 dias (como revisao/AFC/datas_antes_r1.py, que não roda nessas ligas).
Uso: python -I revisao/RC5/AF2/datas_ano.py   -> revisao/RC5/AF2/datas_ano.txt
"""
import collections
import csv
import datetime
import io
import statistics
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
SLUGS = ["mar-1", "rsa-1", "nga-1", "tan-1", "mli-1", "cmr-1", "gha-1"]
D = datetime.date.fromisoformat


def ler(slug, rev):
    if rev:
        t = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ,
                           capture_output=True).stdout.decode("utf-8-sig")
    else:
        t = (RAIZ / "data" / "coleta" / slug / "pacote" / "partidas.csv").read_text(encoding="utf-8-sig")
    return list(csv.DictReader(io.StringIO(t)))


def sinais(pa):
    out = []
    rod = collections.defaultdict(list)
    fase = collections.defaultdict(list)
    for p in pa:
        if not p["data"]:
            continue
        try:
            d = D(p["data"])
        except ValueError:
            continue
        p["_d"] = d
        fase[(p["temporada"], p["fase"])].append(p)
        if p["rodada"]:
            rod[(p["temporada"], p["fase"], p["grupo"], p["rodada"])].append(p)
    vistos = set()
    for k, js in rod.items():
        if len(js) < 3:
            continue
        med = statistics.median_low([p["_d"] for p in js])
        for p in js:
            if abs((p["_d"] - med).days) > 150:
                out.append(("rodada", p["temporada"], p["data"], f"r{p['rodada']}", p["mandante"],
                            f"{p['gols_mandante']}-{p['gols_visitante']}", p["visitante"], f"mediana {med}"))
                vistos.add(id(p))
    for k, js in fase.items():
        r1 = [p["_d"] for p in js if p["rodada"] == "1"]
        if not r1:
            continue
        ini = min(r1)
        for p in js:
            if p["_d"] < ini - datetime.timedelta(days=30) and id(p) not in vistos:
                out.append(("antes_r1", p["temporada"], p["data"], f"r{p['rodada']}", p["mandante"],
                            f"{p['gols_mandante']}-{p['gols_visitante']}", p["visitante"], f"r1 {ini}"))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    linhas = []
    for slug in SLUGS:
        for rev, nome in (("fd10782e", "03/12"), (None, "atual")):
            s = sinais(ler(slug, rev))
            por = collections.Counter(x[1] for x in s)
            linhas.append(f"== {slug} ({nome}): {len(s)} jogos; por temporada {dict(sorted(por.items()))}")
            if rev is None:
                for x in s:
                    linhas.append("    " + " | ".join(x))
    txt = "\n".join(linhas)
    (Path(__file__).parent / "datas_ano.txt").write_text(txt, encoding="utf-8")
    print(txt[:8000])


if __name__ == "__main__":
    main()
