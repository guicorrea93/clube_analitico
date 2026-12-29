"""ano_fim das edições (af0111b3c): é o ano do último jogo? por liga, no commit atual; e as mudanças contra dfd9b513."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = ("bra-sc-1 bra-sp-1 bra-pa-1 bra-al-1 bra-am-1 bra-ba-1 bra-go-1 bra-mg-1 bra-pe-1 bra-pr-1 bra-rs-1 bra-rj-1 "
         "bra-ce-1 bra-mt-1 bra-sp-2 bra-serie-c bra-serie-d bra-copa-do-brasil").split()
def show(c, slug, arq):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
tot = 0
for slug in LIGAS:
    ed = {r["temporada"]: r for r in show("origin/main", slug, "edicoes.csv")}
    ed0 = {r["temporada"]: r for r in show("dfd9b513", slug, "edicoes.csv")}
    anos = defaultdict(list)
    for p in show("origin/main", slug, "partidas.csv"):
        if p["data"]: anos[p["temporada"]].append(p["data"])
    mud = [t for t in ed if ed0.get(t, {}).get("ano_fim") != ed[t]["ano_fim"]]
    ruins = []
    for t, r in ed.items():
        ds = sorted(anos.get(t, []))
        ult = int(ds[-1][:4]) if ds else None
        prim = int(ds[0][:4]) if ds else None
        af, ai = int(r["ano_fim"]), int(r["ano_inicio"])
        if ult is not None and af != ult:
            ruins.append(f"{t}: ano_inicio {ai} ano_fim {af}, jogos {ds[0]}..{ds[-1]}")
        elif ult is None and af != ai:
            ruins.append(f"{t}: sem datas, ano_fim {af} != ano_inicio {ai}")
        if prim is not None and prim != ai:
            ruins.append(f"{t}: 1º jogo em {ds[0]}, ano_inicio {ai}")
    print(f"{slug}: {len(mud)} ano_fim mudaram ({', '.join(f'{t}:{ed0.get(t,{}).get(chr(97)+"no_fim") if False else ed0.get(t,{}).get("ano_fim")}->{ed[t]["ano_fim"]}' for t in mud[:40])}{' ...' if len(mud)>40 else ''})")
    for x in ruins: print("   ATENÇÃO", x)
