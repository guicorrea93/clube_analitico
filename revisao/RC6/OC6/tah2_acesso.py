# RC6/OC6: TAH2-001. Os 17 promovidos da lista da revisão (revisao/TAH2/acesso_sem_marca.txt) e todo clube da tah-2
# que está na tah-1 do ano seguinte e não estava na deste: situação no pacote atual x 80eeaa61. Só leitura.
import sys, re, collections
sys.path.insert(0, "revisao/RC6/OC6"); sys.stdout.reconfigure(encoding="utf-8")
from lib import ler, REV
L17 = [l for l in open("revisao/TAH2/acesso_sem_marca.txt", encoding="utf-8") if re.match(r"^\d\S*: .+? \(", l)]
for rev in (REV, None):
    C = ler("tah-2", "classificacao_final", rev)
    T1 = collections.defaultdict(set)
    for c in ler("tah-1", "classificacao_final", rev): T1[c["temporada"]].add(c["clube"])
    for p in ler("tah-1", rev=rev): T1[p["temporada"]] |= {p["mandante"], p["visitante"]}
    temps1 = sorted(T1)
    print("==", rev or "atual", collections.Counter(c["situacao"] for c in C))
    ok = 0
    for l in L17:
        t, cl = re.match(r"^(\S+): (.+?) \(", l).groups()
        s = [c["situacao"] for c in C if c["temporada"] == t and c["clube"] == cl]
        ok += s == ["acesso"]
        print(f"  {t} {cl}: {s}")
    print("  marcados 'acesso' dos 17:", ok)
    # todo promovido sem a marca
    for t in sorted({c["temporada"] for c in C}):
        prox = [x for x in temps1 if x > t][:1]
        if not prox: continue
        for c in C:
            if c["temporada"] == t and c["clube"] in T1[prox[0]] and c["clube"] not in T1.get(t, set()) and c["situacao"] not in ("acesso", "campeao"):
                print(f"  SEM MARCA {t} {c['posicao']} {c['clube']} {c['situacao']!r} -> tah-1 {prox[0]}")
    print("  acesso:", [(c["temporada"], c["posicao"], c["clube"]) for c in C if c["situacao"] == "acesso"])
