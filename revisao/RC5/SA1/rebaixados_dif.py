"""RC5/SA1: marcas 'rebaixado' que entraram/saíram desde fd10782e (7 ligas)."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
for s in ["arg-1", "uru-1", "par-1", "chi-1", "col-1", "per-1", "ecu-1"]:
    f = f"data/coleta/{s}/pacote/classificacao_final.csv"
    a = {(c["temporada"], c["clube"]) for c in csv.DictReader(open(f, encoding="utf-8")) if c["situacao"] == "rebaixado"}
    r = subprocess.run(["git", "show", f"fd10782e:{f}"], capture_output=True).stdout.decode("utf-8")
    b = {(c["temporada"], c["clube"]) for c in csv.DictReader(io.StringIO(r)) if c["situacao"] == "rebaixado"}
    print(f"== {s}: {len(b)} -> {len(a)}")
    print("  SAIU:", sorted(b - a))
    print("  ENTROU:", sorted(a - b))
