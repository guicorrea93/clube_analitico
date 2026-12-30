"""partida_id que mudam de jogo entre a base no site e f0a64d701 (chave: clubes; e chave: clubes + data), por temporada."""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
BASES = {"bra-ro-1": "dfd9b513", "bra-to-1": "fa589a5a9"}
def ler(rev, s):
    return {p["id"]: p for p in csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{rev}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")))}
for s in ["bra-rr-1", "bra-ro-1", "bra-pi-1", "bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]:
    a, b = ler(BASES.get(s, "6121ddd97"), s), ler("f0a64d701", s)
    c1 = collections.Counter(); c2 = collections.Counter()
    for i in a:
        if i in b:
            if (a[i]["mandante"], a[i]["visitante"]) != (b[i]["mandante"], b[i]["visitante"]): c1[a[i]["temporada"]] += 1
            if (a[i]["mandante"], a[i]["visitante"], a[i]["data"]) != (b[i]["mandante"], b[i]["visitante"], b[i]["data"]): c2[a[i]["temporada"]] += 1
    print(s, "clubes:", dict(c1), "| clubes+data:", dict(c2), "| novos:", sorted(set(b) - set(a)), "sumidos:", sorted(set(a) - set(b)))
