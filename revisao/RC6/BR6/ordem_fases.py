# Final (fase "Final"/"Finais"/"Fase final") antes de jogos de outras fases da mesma temporada; e jogos antes do 1º jogo da 1ª fase.
import csv, sys, collections, subprocess, io
sys.stdout.reconfigure(encoding="utf-8")
rev = sys.argv[1] if len(sys.argv) > 1 else None
for uf in ["rn", "pb", "ma", "se"]:
    c = f"data/coleta/bra-{uf}-1/pacote/partidas.csv"
    txt = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True).stdout.decode() if rev else open(c, encoding="utf-8").read()
    por = collections.defaultdict(list)
    for p in csv.DictReader(io.StringIO(txt)):
        if p["data"]:
            por[p["temporada"]].append(p)
    for t, ps in sorted(por.items()):
        fin = [p for p in ps if p["fase"] in ("Final", "Finais")]
        out = [p for p in ps if p["fase"] not in ("Final", "Finais") and "Desempate" not in p["fase"]]
        if fin and out:
            mf = min(p["data"] for p in fin); mo = max(p["data"] for p in out)
            if mf < mo:
                q = [p for p in out if p["data"] > mf]
                print(uf, t, "Final em", mf, "antes de", len(q), "jogos de outras fases (até", mo, ")", q[-1]["fase"])
