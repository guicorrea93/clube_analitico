"""RC6 AF8: jogos com "data entre" cuja própria linha (nota à direita do placar) dá um dia só. Só leitura."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import datas_pagina as D
from regressao8 import SLUGS, ler
sys.stdout.reconfigure(encoding="utf-8")
for slug in sys.argv[1:] or SLUGS:
    pags = {}
    n = 0
    for p in ler(slug, "partidas"):
        if not D.ENTRE.search(p["observacao"]):
            continue
        m = re.match(r"rsssf:([^:\s]+):(\d+)", p["fonte_id"])
        if not m:
            continue
        if m[1] not in pags:
            c = list((D.RAIZ / "data" / "coleta" / slug / "rsssf").glob(m[1] + ".*"))
            pags[m[1]] = D.R.texto(c[0]) if c else []
        t = pags[m[1]]
        l = t[int(m[2])] if int(m[2]) < len(t) else ""
        mp = D.PLACAR.search(" " + l + " ")
        dir_ = l[mp.end():] if mp else ""
        if re.search(D.MRX + r"\s*\d", dir_, re.I) or re.search(r"\d+\s*" + D.MRX, dir_, re.I):
            n += 1
            print(f"{slug} {p['temporada']} {p['mandante']} x {p['visitante']} data={p['data']!r} | linha {l.strip()[:100]!r} | {p['observacao'][:90]!r}")
    print(f"## {slug}: {n}")
