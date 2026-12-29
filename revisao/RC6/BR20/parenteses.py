"""BR20 (RC5-380): observações de partidas com parêntese aberto, 6121ddd97 x cc0068f54 x fa589a5a9, e as que mudaram na
parte C (cc0068f54 -> fa589a5a9): amostra de 30 lado a lado e conferências (texto perdido, nota cortada). Saída: parenteses.txt."""
import csv, io, random, subprocess
SLUGS = [f"bra-{u}-1" for u in "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()] + \
        ["bra-sp-2", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def aberto(o): return o.count("(") > o.count(")")
def norm(s): return "".join(ch for ch in s if ch.isalnum())
out = open("revisao/RC6/BR20/parenteses.txt", "w", encoding="utf-8")
tot = {"6121ddd97": 0, "cc0068f54": 0, "fa589a5a9": 0}
mud = []
for s in SLUGS:
    obs = {}
    for rev in tot:
        d = {(p["temporada"], p["data"], p["mandante"], p["visitante"], p["id"]): p["observacao"] for p in show(rev, f"data/coleta/{s}/pacote/partidas.csv")}
        obs[rev] = d
        n = sum(aberto(o) for o in d.values())
        tot[rev] += n
        out.write(f"{s} {rev}: {n} com parêntese aberto\n")
    a, b = obs["cc0068f54"], obs["fa589a5a9"]
    for k in b:
        if k in a and a[k] != b[k]:
            mud.append((s, k, a[k], b[k]))
out.write(f"TOTAL com parêntese aberto: {tot}\n")
out.write(f"observações que mudaram na parte C (mesmo jogo): {len(mud)}\n")
# conferências: o texto novo contém todos os caracteres alfanuméricos do antigo (nada perdido)?
perdeu = [m for m in mud if norm(m[2]) not in norm(m[3]) and not set(norm(m[2])) <= set(norm(m[3]))]
perdeu2 = [m for m in mud if len(norm(m[3])) < len(norm(m[2]))]
out.write(f"com menos letras/números que antes: {len(perdeu2)}\n")
for m in perdeu2[:40]:
    out.write(f"  MENOS {m[0]} {m[1][4]}: ANTES {m[2]!r}\n        AGORA {m[3]!r}\n")
abertos_antes = [m for m in mud if aberto(m[2])]
out.write(f"das que mudaram, tinham parêntese aberto: {len(abertos_antes)}; outras mudanças: {len(mud) - len(abertos_antes)}\n")
random.seed(20261229)
for m in random.sample(abertos_antes, min(30, len(abertos_antes))):
    out.write(f"  AMOSTRA {m[0]} {m[1][4]}: ANTES {m[2]!r}\n          AGORA {m[3]!r}\n")
outras = [m for m in mud if not aberto(m[2])]
for m in outras[:30]:
    out.write(f"  OUTRA {m[0]} {m[1][4]}: ANTES {m[2]!r}\n        AGORA {m[3]!r}\n")
out.close()
