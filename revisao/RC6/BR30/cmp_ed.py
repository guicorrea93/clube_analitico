"""BR30: compara a ordem de uma edição: site x 8e11eb4a8 x 596e7d9d7 (só as posições que mudam). Uso: cmp_ed.py uf:ano ..."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
for arg in sys.argv[1:]:
    uf, ano = arg.split(":")
    SITE = "6121ddd97" if uf in "am ba ma mg pa rs sc se".split() else ("dfd9b513" if uf == "rn" else "f0a64d701")
    s = f"bra-{uf}-1"
    o = {}
    for k, rev in (("site", SITE), ("8e11", "8e11eb4a8"), ("596", "596e7d9d7")):
        o[k] = [l["clube"] + ("(R)" if l["situacao"] == "rebaixado" else "") for l in sorted(
            (l for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv") if l["temporada"] == ano), key=lambda l: int(l["posicao"]))]
    dif = [i for i in range(max(map(len, o.values()))) if len({tuple(v[i:i+1]) for v in o.values()}) > 1]
    print(f"{uf.upper()} {ano}: " + ("igual nos 3" if not dif else "; ".join(
        f"{i+1}: {o['site'][i] if i < len(o['site']) else '-'} | {o['8e11'][i] if i < len(o['8e11']) else '-'} | {o['596'][i] if i < len(o['596']) else '-'}" for i in dif)))
