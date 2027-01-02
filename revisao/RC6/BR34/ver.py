"""BR34: a classificação de uma edição no site (base), no 596e7d9d7 e no 518a58421, lado a lado, com J V E D GP GC Pts,
situação, fonte e observação. Uso: python -B ver.py uf ano [uf ano ...]"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
BASE = {uf: "f0a64d701" for uf in "ac al ap ce df es go ms mt pb pe pi pr rj ro rr sp to".split()}
BASE.update({uf: "6121ddd97" for uf in "am ba ma mg pa rs sc se".split()}); BASE["rn"] = "dfd9b513"


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


a = sys.argv[1:]
for uf, t in zip(a[::2], a[1::2]):
    c = f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"
    cols = {}
    for rev in (BASE[uf], "596e7d9d7", "518a58421"):
        cols[rev] = sorted([l for l in show(rev, c) if l["temporada"] == t], key=lambda l: int(l["posicao"]))
    n = cols["518a58421"]
    print(f"== {uf.upper()} {t}: fonte site {cols[BASE[uf]][0]['fonte'] if cols[BASE[uf]] else '-'} | 596e {cols['596e7d9d7'][0]['fonte'] if cols['596e7d9d7'] else '-'} | 518a {n[0]['fonte'] if n else '-'}")
    for i in range(max(len(x) for x in cols.values())):
        cel = []
        for rev in (BASE[uf], "596e7d9d7"):
            x = cols[rev]
            cel.append(x[i]["clube"][:22] if i < len(x) else "")
        y = n[i] if i < len(n) else None
        num = " ".join(y[k] for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")) if y else ""
        print(f"{i+1:>2} site {cel[0]:<22} 596e {cel[1]:<22} 518a {(y['clube'] if y else '')[:24]:<24} {num:<22} {y['situacao'] if y else ''} {(y.get('observacao') or '')[:150] if y else ''}")
