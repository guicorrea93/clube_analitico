# RC6 / OC4 - diferenças jogo a jogo (80eeaa61 x atual), casando por temporada + mandante + visitante + ordem.
# Uso: python revisao/RC6/OC4/diff_jogos.py <slug> [campos...]
import csv, io, subprocess, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
REN = {"asa-1": {"1997": "1996/97", "2000": "1999/2000", "2005": "2004/05"}}.get(slug, {})
txt = subprocess.run(["git", "show", f"80eeaa61:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True,
                     check=True).stdout.decode("utf-8")
velho = list(csv.DictReader(io.StringIO(txt)))
novo = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
CAMPOS = ["fase", "grupo", "rodada", "data", "gols_mandante", "gols_visitante", "resultado_especial", "gols_texto",
          "observacao", "penaltis_mandante", "penaltis_visitante"]


def chave(p, ren=False):
    t = REN.get(p["temporada"], p["temporada"]) if ren else p["temporada"]
    return (t, p["mandante"], p["visitante"])


gv, gn = defaultdict(list), defaultdict(list)
for p in velho:
    gv[chave(p, True)].append(p)
for p in novo:
    gn[chave(p)].append(p)
cont = Counter()
linhas = []
for k in sorted(set(gv) | set(gn)):
    a, b = gv.get(k, []), gn.get(k, [])
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x is None:
            cont["novo"] += 1
            linhas.append(f"NOVO {k} {y['fase']} {y['data']} {y['gols_mandante']}-{y['gols_visitante']} {y['resultado_especial']} | {y['observacao'][:120]}")
            continue
        if y is None:
            cont["sumiu"] += 1
            linhas.append(f"SUMIU {k} {x['fase']} {x['data']} {x['gols_mandante']}-{x['gols_visitante']} {x['resultado_especial']}")
            continue
        for c in CAMPOS:
            if x.get(c, "") != y.get(c, ""):
                cont[c] += 1
                if c not in ("observacao", "gols_texto") or len(sys.argv) > 2:
                    linhas.append(f"{c}: {k} {x['data']} | {x.get(c,'')[:90]!r} -> {y.get(c,'')[:140]!r}")
print(f"{slug}: {len(velho)} -> {len(novo)} jogos; mudanças por campo: {dict(cont)}")
for l in linhas:
    print(" ", l)
