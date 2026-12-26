"""RC6/T8: a dica de "Chegou"/"No ano seguinte" (title, a52259da) põe o ano como "aaaa/aa" quando a edição OLHADA (e.t) cruza o
ano (rotA do index.html), mesmo que a edição do ano olhado seja de ano civil (hai-1 2024 Spécial). Conta, nas 131, as
linhas com dica ("—" de 0 ou -1, e o sem acesso) em que o ano mostrado não é o rótulo de nenhuma edição da própria
competição naquele ano. Só leitura. Saída: revisao/RC6/T8/dica_ano.txt"""
import json, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
def P(s):
    t = subprocess.run(["git", "show", f"a52259da:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "a52259da", "painel/dados/"], capture_output=True, text=True).stdout.split()]
out = open("revisao/RC6/T8/dica_ano.txt", "w", encoding="utf-8"); tot = collections.Counter()
for s in slugs:
    D = P(s); N = D["CONF"].get("nivel")
    if not N: continue
    rot_ano = collections.defaultdict(set)
    for e in D["EDS"]: rot_ano[e["ano"]].add(str(e.get("t") or e["ano"]).split(" ")[0])
    for e in D["EDS"]:
        cruz = "/" in (e.get("t") or "")
        for r, m in zip(e["tab"], e.get("mv") or []):
            for k, de in ((0, True), (1, False)):
                v = m[k]
                sem = (not de) and e.get("ac") is not None and v and v > 0 and v < N and r[0] not in e["ac"]
                if not (v in (0, -1) or sem): continue
                if v == 0 and N == 1 and (de or r[0] in (e.get("rb") or [])): continue   # seta "subiu"/"caiu", sem dica de ano
                a = (m[2] if de else m[3]) if len(m) > 2 and (m[2] if de else m[3]) else (e["ano"] - 1 if de else e["ano"] + 1)
                mostra = f"{a}/{str(a + 1)[2:]}" if cruz else str(a)
                if rot_ano.get(a) and mostra not in rot_ano[a]:
                    tot[s] += 1
                    out.write(f"{s}\t{e['id']}\t{'veio' if de else 'foi'}\t{r[0]}\tv={v}\tdica '{mostra}'\tedições de {a} na competição: {sorted(rot_ano[a])}\n")
out.write(f"\ntotal {sum(tot.values())}: {dict(tot)}\n"); print(sum(tot.values()), dict(tot))
