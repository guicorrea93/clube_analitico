"""BR20: a ordem 'ppj' esperada (revisao/RC6/BR7/d247_saida.txt) contra a classificação do fa589a5a9."""
import ast, csv, io, re, subprocess
from collections import defaultdict
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
cache = {}
linhas = open("revisao/RC6/BR7/d247_saida.txt", encoding="utf-8").read().splitlines()
ok = ruim = 0
saida = []
cab = None
for l in linhas:
    m = re.match(r"(bra-\S+) (\S+) (.+?) \{", l)
    if m: cab = m.groups(); continue
    if l.strip().startswith("ppj:") and cab:
        esp = ast.literal_eval(l.split(":", 1)[1].strip())
        s, t, f = cab
        if s not in cache:
            d = defaultdict(dict)
            for x in show("fa589a5a9", f"data/coleta/{s}/pacote/classificacao_final.csv"):
                d[x["temporada"]][x["clube"]] = int(x["posicao"])
            cache[s] = d
        pos = cache[s].get(t, {})
        tem = [c for c in esp if c in pos]
        real = sorted(tem, key=lambda c: pos[c])
        if real == tem: ok += 1
        else:
            ruim += 1; saida.append(f"{s} {t} {f}: esperado {tem} | pacote {real}")
print(f"casos: {ok + ruim}; na ordem por pontos por jogo: {ok}; fora: {ruim}")
print("\n".join(saida))
