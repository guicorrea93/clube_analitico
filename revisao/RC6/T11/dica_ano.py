"""RC6/T11 (de RC6/T10/dica_ano.py): RC5-300 no 6691e064. Refaz, nas 178, o ano que a dica de "Chegou" / "No ano seguinte"
mostra com a regra nova do index.html (rotAno: rótulo único do ano; com 2+ rótulos diferentes no ano, só o ano; sem edição
naquele ano, aaaa/aa se a edição aberta cruza o ano). Conta (a) dicas cujo texto não é rótulo de edição daquele ano nem o
ano simples de um ano com 2+ rótulos (deve dar 0); (b) as dicas em anos com 2+ rótulos (devem mostrar o ano simples), com
os exemplos swe-1 1923 e col-2 2020. Só leitura. Saída: revisao/RC6/T11/dica_ano.txt"""
import json, subprocess, sys, collections
REV = "6691e064"
def P(s):
    t = subprocess.run(["git", "show", f"{REV}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", REV, "painel/dados/"], capture_output=True, text=True).stdout.split()]
out = open("revisao/RC6/T11/dica_ano.txt", "w", encoding="utf-8"); err = collections.Counter(); amb = collections.Counter(); ndica = 0
anoT = lambda x: x.get("t") or x["ano"]
for s in slugs:
    D = P(s); N = D["CONF"].get("nivel")
    if not N: continue
    rot_ano = collections.defaultdict(set); rotAno = {}
    for e in D["EDS"]:
        r = str(anoT(e)).split(" ")[0]; rot_ano[e["ano"]].add(r)
        rotAno[e["ano"]] = r if (e["ano"] not in rotAno or rotAno[e["ano"]] == r) else str(e["ano"])
    for e in D["EDS"]:
        cruz = "/" in (e.get("t") or "")
        for r, m in zip(e["tab"], e.get("mv") or []):
            for k, de in ((0, True), (1, False)):
                v = m[k]
                sem = (not de) and e.get("ac") is not None and v and v > 0 and v < N and r[0] not in e["ac"]
                if not (v in (0, -1) or sem): continue
                if v == 0 and N == 1 and (de or r[0] in (e.get("rb") or [])): continue
                a = (m[2] if de else m[3]) if len(m) > 2 and (m[2] if de else m[3]) else (e["ano"] - 1 if de else e["ano"] + 1)
                mostra = rotAno.get(a) or (f"{a}/{str(a + 1)[2:]}" if cruz else str(a))
                ndica += 1
                if rot_ano.get(a) and len(rot_ano[a]) > 1:
                    amb[s] += 1
                    out.write(f"2ROT\t{s}\t{e['id']}\t{'veio' if de else 'foi'}\t{r[0]}\tdica '{mostra}'\trótulos de {a}: {sorted(rot_ano[a])}\t{'ok' if mostra == str(a) else 'ERRADO'}\n")
                    if mostra != str(a): err[s] += 1
                elif rot_ano.get(a) and mostra not in rot_ano[a]:
                    err[s] += 1; out.write(f"ERRADO\t{s}\t{e['id']}\t{r[0]}\tdica '{mostra}'\t{sorted(rot_ano[a])}\n")
out.write(f"\ndicas: {ndica}; erradas: {sum(err.values())} {dict(err)}; em anos com 2+ rótulos: {sum(amb.values())} em {len(amb)} competições {dict(amb)}\n")
print(ndica, sum(err.values()), sum(amb.values()), len(amb))
