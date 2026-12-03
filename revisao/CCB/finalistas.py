"""Campeão e vice x finalistas: em cada edição com fase 'Final' (ou 'Final ...') de 2 clubes, compara com campeao/vice do edicoes.csv.
Uso: python -I revisao/CCB/finalistas.py slug"""
import csv, sys, re
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
E = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/edicoes.csv", encoding="utf-8")))
P = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
C = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/classificacao_final.csv", encoding="utf-8")))
pos = {(r["temporada"], r["clube"]): r["posicao"] for r in C}
fases = {}
for p in P: fases.setdefault(p["temporada"], {}).setdefault(p["fase"], set()).update([p["mandante"], p["visitante"]])
ok = 0; ruins = []
for e in E:
    f = fases.get(e["temporada"], {})
    fin = [n for n in f if re.fullmatch(r"(Grande )?Final|Final do (ano|campeonato)|Finalíssima|Final da temporada", n)]
    if not fin: continue
    n = fin[-1]; cl = f[n]
    if len(cl) != 2: ruins.append((e["temporada"], n, sorted(cl), e["campeao"], e["vice"], "final com mais de 2 clubes")); continue
    if {e["campeao"], e["vice"]} == cl: ok += 1
    else:
        outro = (cl - {e["campeao"]})
        ruins.append((e["temporada"], n, sorted(cl), e["campeao"], e["vice"], f"vice no pacote em {pos.get((e['temporada'], e['vice']))}º; finalista {', '.join(f'{x} ({pos.get((e[chr(116)+chr(101)+chr(109)+chr(112)+chr(111)+chr(114)+chr(97)+chr(100)+chr(97)], x))}º)' for x in outro)}"))
print(slug, "edições com final:", ok + len(ruins), "| campeão e vice = finalistas:", ok, "| diferentes:", len(ruins))
for r in ruins: print("  ", *r, sep=" | ")
