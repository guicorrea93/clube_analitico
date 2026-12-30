"""BR25: a classificação (posições de..até) de edições pedidas, no site, no fa589a5a9 e no f0a64d701.
Uso: python ver_edicoes.py uf:ano[:ate] ... Saída na tela."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
BASE = {"sp": "fa589a5a9", "to": "fa589a5a9", "rn": "dfd9b513", "ro": "dfd9b513"}
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
for arg in sys.argv[1:]:
    uf, ano, *ate = arg.split(":")
    ate = int(ate[0]) if ate else 6
    print(f"## {uf.upper()} {ano}")
    for rev in (BASE.get(uf, "6121ddd97"), "fa589a5a9", "f0a64d701"):
        ls = [l for l in show(rev, f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv") if l["temporada"] == ano]
        ls.sort(key=lambda l: int(l["posicao"]))
        print(f"   {rev[:9]}: " + "; ".join(f"{l['posicao']} {l['clube']} {l['jogos']}J {l['pontos']}p {l['vitorias']}V" for l in ls[:ate])
              + (f" | {ls[0]['fonte'][:12]}" if ls else ""))
