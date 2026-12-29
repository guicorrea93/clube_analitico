"""BR20: os 3º lugares que mudaram na parte C (cc0068f54 -> fa589a5a9), com o motivo provável:
V = mesmos jogos e pontos, desempate por vitórias trocado pelo saldo; PJ = jogos diferentes (pontos por jogo, D-247);
F = outro (fase final / pontos da última fase, RC5-014). Saída: terceiros.txt."""
import csv, io, subprocess
from collections import defaultdict, Counter
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def cf(rev, s):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv"):
        d[l["temporada"]].append(l)
    for k in d: d[k].sort(key=lambda l: int(l["posicao"]))
    return d
cont = Counter()
with open("revisao/RC6/BR20/terceiros.txt", "w", encoding="utf-8") as f:
    for uf in UFS:
        s = f"bra-{uf}-1"
        a, b = cf("cc0068f54", s), cf("fa589a5a9", s)
        for t in sorted(b):
            if len(b[t]) < 3 or t not in a or len(a[t]) < 3: continue
            o, n = a[t][2], b[t][2]
            if o["clube"] == n["clube"]: continue
            novo_o = next((l for l in b[t] if l["clube"] == o["clube"]), None)
            if o["clube"] == "Dom Pedro": cont["nome"] += 1; continue
            if o["jogos"] == n["jogos"] and o["pontos"] == n["pontos"]: m = "V"
            elif o["jogos"] != n["jogos"]: m = "PJ"
            else: m = "F"
            cont[m] += 1
            f.write(f"{s} {t} [{m}] antes {o['clube']} ({o['jogos']} J {o['pontos']} p {o['vitorias']} V {int(o['gols_pro'])-int(o['gols_contra']):+d}) -> agora "
                    f"{n['clube']} ({n['jogos']} J {n['pontos']} p {n['vitorias']} V {int(n['gols_pro'])-int(n['gols_contra']):+d}); {o['clube']} agora {novo_o['posicao'] if novo_o else '-'}º\n")
    f.write(f"TOTAL {sum(cont.values())}: {dict(cont)}\n")
