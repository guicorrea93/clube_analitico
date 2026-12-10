"""RC5/CC2: jogos (por temporada+fonte_id+clubes) cuja data mudou ou sumiu entre fd10782e e o pacote atual.
Uso: python -I revisao/RC5/CC2/datas_mudadas.py slug [temporada]"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]; temp = sys.argv[2] if len(sys.argv) > 2 else None
def ler(ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8", newline="")))
def k(p): return (p["temporada"], p["fonte_id"].split()[0], p["mandante"], p["visitante"])
A = {k(p): p for p in ler()}; R = {k(p): p for p in ler("fd10782e")}
sumiu = [x for x in R if x in A and R[x]["data"] and not A[x]["data"]]
print(f"{slug}: data que existia e sumiu: {len(sumiu)}")
for x in sumiu:
    if not temp or x[0] == temp: print("  SUMIU", x, R[x]["data"], R[x]["fase"], "->", A[x]["fase"])
ganhou = [x for x in R if x in A and not R[x]["data"] and A[x]["data"]]
print(f"{slug}: jogos que ganharam data: {len(ganhou)}")
mud = [x for x in R if x in A and R[x]["data"] and A[x]["data"] and R[x]["data"] != A[x]["data"]]
print(f"{slug}: datas mudadas: {len(mud)}")
so_r = [x for x in R if x not in A]; so_a = [x for x in A if x not in R]
print(f"{slug}: jogos só em 03/12: {len(so_r)} {so_r[:6]}; só no atual: {len(so_a)} {so_a[:6]}")
