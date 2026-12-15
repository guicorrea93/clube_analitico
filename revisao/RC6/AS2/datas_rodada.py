"""RC6 (AS2): confere a regra nova do ano (RC5-051 a 053) nas 5 ligas: jogo com data longe (> 120 dias) da mediana da
sua rodada (sinal de ano trocado), em 03/12, 10/12 e no atual; e se os casos de clube com 2 jogos no mesmo dia do atual
já existiam em 03/12. Só leitura. Uso: python -I revisao/RC6/AS2/datas_rodada.py
Saída: revisao/RC6/AS2/datas_rodada.txt
"""
from __future__ import annotations

import collections
import datetime
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from regressao import REVS, SLUGS, ler, mesmo_dia  # noqa: E402


def longe(par):
    rod = collections.defaultdict(list)
    for p in par:
        if p["data"] and p["rodada"]:
            rod[(p["temporada"], p["fase"], p["grupo"], p["rodada"])].append(p)
    res = set()
    for k, ps in rod.items():
        ok = []
        for p in ps:
            try:
                ok.append((p, datetime.date.fromisoformat(p["data"]).toordinal()))
            except ValueError:
                res.add((p["temporada"], p["fase"], p["rodada"], p["mandante"], p["visitante"], p["data"], "data inválida"))
        if not ok:
            continue
        ps, ords = [x[0] for x in ok], [x[1] for x in ok]
        med = statistics.median(ords)
        for p, o in zip(ps, ords):
            if abs(o - med) > 120:
                res.add((p["temporada"], p["fase"], p["rodada"], p["mandante"], p["visitante"], p["data"],
                         datetime.date.fromordinal(int(med)).isoformat()))

    return res


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    out = []
    for slug in SLUGS:
        P = {n: ler(slug, "partidas", r) for n, r in REVS}
        L = {n: longe(P[n]) for n in P}
        out.append(f"######## {slug}: jogos longe (>120 dias) da mediana da rodada: 03/12 {len(L['0312'])}, "
                   f"10/12 {len(L['1012'])}, atual {len(L['atual'])}")
        for x in sorted(L["atual"]):
            ja = "já em 03/12" if any(y[:5] == x[:5] for y in L["0312"]) else "NOVO desde 03/12"
            out.append(f"    {x[0]} {x[1]} R{x[2]} {x[3]} x {x[4]} {x[5]} (mediana da rodada {x[6]}) [{ja}]")
        md0 = mesmo_dia(P["0312"])
        for (d, c), ps in sorted(mesmo_dia(P["atual"]).items()):
            out.append(f"    2 jogos no mesmo dia {d} {c}: {'já em 03/12' if (d, c) in md0 else 'NOVO desde 03/12'}")
    txt = "\n".join(out)
    (Path(__file__).parent / "datas_rodada.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
