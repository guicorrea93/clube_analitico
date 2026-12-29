"""Edições com a ordem da classificação mudada (base 6121ddd97 -> fa589a5a9): compara com a tabela publicada
"Fase final" da página (tabelas_publicadas.csv) quando ela tem ao menos 3/4 dos clubes. Conta posições iguais.
Uso: python revisao/RC6/BR19/contra_publicada.py > revisao/RC6/BR19/contra_publicada.txt"""
import csv, io, subprocess, sys, collections, os
BASE = "6121ddd97"; NOVO = "fa589a5a9"
SLUGS = ["bra-rr-1", "bra-ro-1", "bra-pi-1", "bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]
def ler(rev, slug, arq):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
sys.stdout.reconfigure(encoding="utf-8")
tot = collections.Counter()
for slug in SLUGS:
    cb = collections.defaultdict(list); cn = collections.defaultdict(list)
    for r in ler(BASE, slug, "classificacao_final.csv"): cb[r["temporada"]].append(r)
    for r in ler(NOVO, slug, "classificacao_final.csv"): cn[r["temporada"]].append(r)
    tp = collections.defaultdict(list)
    for r in ler(NOVO, slug, "tabelas_publicadas.csv"):
        if r["fase"] == "Fase final" and r["clube"]:
            tp[r["temporada"]].append(r)
    mud = 0; piora = []; melhora = []; sem = []
    for t in sorted(cn):
        a = [r["clube"] for r in sorted(cb[t], key=lambda r: int(r["posicao"]))]
        b = [r["clube"] for r in sorted(cn[t], key=lambda r: int(r["posicao"]))]
        if a == b: continue
        mud += 1
        pub = {r["clube"]: int(r["posicao"]) for r in tp.get(t, []) if r["posicao"].isdigit()}
        if len(pub) < 0.75 * len(b):
            sem.append(t); continue
        ia = sum(pub.get(c) == i + 1 for i, c in enumerate(a)); ib = sum(pub.get(c) == i + 1 for i, c in enumerate(b))
        top3a = [pub.get(c) for c in a[:3]]; top3b = [pub.get(c) for c in b[:3]]
        lin = f"{t}: iguais à publicada {ia} -> {ib} de {len(b)}; pos. publicada dos 3 primeiros {top3a} -> {top3b}"
        (piora if ib < ia else melhora).append(lin)
    print(f"#### {slug}: {mud} edições com a ordem mudada; sem tabela geral publicada: {sem}")
    print("  PIORA (menos posições iguais à publicada):"); [print("   ", x) for x in piora]
    print("  igual ou melhora:"); [print("   ", x) for x in melhora]
