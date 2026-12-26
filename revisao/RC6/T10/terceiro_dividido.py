"""RC6/T10: nas 178 do 5a862453, edições com título dividido (ED.co) e 3º no Pódio: posição do 3º na tabela da edição
(o 3º deveria ser o 3º colocado; SCO1-006). Só leitura. Uso: python -I -X utf8 revisao/RC6/T10/terceiro_dividido.py"""
import json, subprocess
def P(s):
    t = subprocess.run(["git", "show", f"5a862453:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "5a862453", "painel/dados/"], capture_output=True, text=True).stdout.split()]
n = 0
for s in slugs:
    D = P(s)
    for e, x in zip(D["EDS"], D["ED"]):
        if x.get("co") and x.get("terceiro"):
            pos = {r[0]: r[1] for r in e["tab"]}
            p = pos.get(x["terceiro"])
            n += 1
            if p != 3:
                print(f"{s}\t{e.get('t') or e['ano']}\tcampeões {[x['campeao']] + x['co']}\tvice {x.get('vice')}\t3º {x['terceiro']} (posição {p})\t3º colocado: {[c for c, q in pos.items() if q == 3]}")
print("edições com título dividido e 3º:", n)
