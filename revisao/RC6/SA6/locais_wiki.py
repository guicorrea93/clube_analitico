"""RC6/SA6: estádio e cidade dos jogos da Wikipédia nas copas (b3df63f7: o local quebrado na última vírgula).
Lista os pares (estádio, cidade) distintos dos jogos com fonte Wikipédia e sem ESPN, por copa, e o que mudou desde 8c2778dd.
Uso: PYTHONIOENCODING=utf-8 python -I revisao/RC6/SA6/locais_wiki.py"""
import csv, io, subprocess, os
from collections import Counter
COPAS = [d for d in sorted(os.listdir("data/coleta")) if any(x in d for x in ("copa", "trofeo", "torneo"))
         and d[:3] in ("arg", "bol", "chi", "col", "ecu", "par", "per", "uru", "ven")]
for s in COPAS:
    p = f"data/coleta/{s}/pacote/partidas.csv"
    if not os.path.exists(p):
        continue
    ps = list(csv.DictReader(open(p, encoding="utf-8")))
    w = [x for x in ps if x["fonte"].startswith("Wiki") and "espn:" not in x["fonte_id"]]
    loc = Counter((x["estadio"], x["cidade"]) for x in w if x["estadio"] or x["cidade"])
    r = subprocess.run(["git", "show", f"8c2778dd:{p}"], capture_output=True)
    antes = Counter()
    if not r.returncode:
        antes = Counter((x["estadio"], x["cidade"]) for x in csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))
                        if x["fonte"].startswith("Wiki") and "espn:" not in x["fonte_id"] and (x["estadio"] or x["cidade"]))
    hora = sum(1 for x in w if x["hora"]); pub = sum(1 for x in w if x["publico"])
    print(f"== {s}: jogos Wikipédia sem ESPN {len(w)}; com estádio {sum(1 for x in w if x['estadio'])}, com cidade "
          f"{sum(1 for x in w if x['cidade'])}, hora {hora}, público {pub}; locais distintos {len(loc)} (em 8c2778dd {len(antes)})")
    for (e, c), n in sorted(loc.items()):
        marca = "" if (e, c) in antes else "  [novo]"
        print(f"   {n:3d}  estadio={e!r} cidade={c!r}{marca}")
