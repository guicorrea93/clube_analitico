"""BR20: pares vizinhos da classificação final (calculada) com os mesmos jogos e pontos em que o de MENOS vitórias fica
na frente (o desempate oficial no Brasil é vitórias): base 6121ddd97 x fa589a5a9. Saída: desempate_vitorias.txt."""
import csv, io, subprocess
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se to".split()
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def pares(rev, slug):
    cf = defaultdict(list)
    for l in show(rev, f"data/coleta/{slug}/pacote/classificacao_final.csv"):
        cf[l["temporada"]].append(l)
    out = []
    for t, ls in cf.items():
        ls.sort(key=lambda l: int(l["posicao"]))
        for a, b in zip(ls, ls[1:]):
            if not a["fonte"].startswith("calculada") or a["situacao"] in ("campeao", "vice"):
                continue
            if a["jogos"] == b["jogos"] and a["pontos"] == b["pontos"] and int(a["vitorias"]) < int(b["vitorias"]):
                out.append(f"{t} {a['posicao']}º {a['clube']} ({a['vitorias']} V) antes de {b['clube']} ({b['vitorias']} V), {a['jogos']} J {a['pontos']} p")
    return out
with open("revisao/RC6/BR20/desempate_vitorias.txt", "w", encoding="utf-8") as f:
    ta = tb = 0
    for uf in UFS:
        s = f"bra-{uf}-1"
        a, b = pares("6121ddd97", s), pares("fa589a5a9", s)
        ta += len(a); tb += len(b)
        f.write(f"{s}: base {len(a)}, novo {len(b)}\n")
        for x in b:
            if x not in a:
                f.write(f"  novo: {x}\n")
    f.write(f"TOTAL: base {ta}, novo {tb}\n")
