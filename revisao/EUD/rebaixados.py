import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import SLUGS, pacote
sys.stdout.reconfigure(encoding="utf-8")
for s in sys.argv[1:] or SLUGS:
    ed, porj, porc = pacote(s)
    ts = [e["temporada"] for e in ed]
    print("==", s)
    n = 0
    for i, t in enumerate(ts[:-1]):
        prox = {x["clube"] for x in porc[ts[i + 1]]}
        for x in porc[t]:
            saiu = x["clube"] not in prox
            reb = x["situacao"] == "rebaixado"
            if saiu != reb:
                n += 1
                print(f"  {t} -> {ts[i+1]}: {x['clube']} pos {x['posicao']} situacao '{x['situacao']}' {'saiu' if saiu else 'ficou'}; obs {x['observacao'][:80]}")
    print("  divergências:", n)
