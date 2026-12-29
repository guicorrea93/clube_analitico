"""BR17: ordem da classificação final (6121ddd97 x fa589a5a9) contra a tabela geral publicada da página (a última tabela de
tabelas_publicadas.csv com todos os clubes da classificação). Lista as edições em que a ordem nova se afasta da página.
Uso: python revisao/RC6/BR17/ordem_vs_tabela.py <pasta>"""
import csv, sys, collections, os
sys.stdout.reconfigure(encoding="utf-8")
R = sys.argv[1]
def ler(rev, slug, f):
    return list(csv.DictReader(open(os.path.join(R, rev, slug, f), encoding="utf-8")))
for slug in ["bra-rn-1", "bra-pb-1", "bra-ma-1"]:
    tabs = collections.defaultdict(lambda: collections.OrderedDict())
    for r in ler("fa589a5a9", slug, "tabelas_publicadas.csv"):
        tabs[r["temporada"]].setdefault((r["fase"], r["grupo"], r["fonte"]), []).append(r)
    cls = {}
    for rev in ("6121ddd97", "fa589a5a9"):
        d = collections.defaultdict(list)
        for r in ler(rev, slug, "classificacao_final.csv"):
            d[r["temporada"]].append(r)
        cls[rev] = {t: [x["clube"] for x in sorted(v, key=lambda x: int(x["posicao"]))] for t, v in d.items()}
        cls[rev + "f"] = {t: v[0]["fonte"] for t, v in d.items()}
    print("==", slug)
    n = piorou = melhorou = 0
    for t in sorted(cls["fa589a5a9"]):
        novo = cls["fa589a5a9"][t]; velho = cls["6121ddd97"].get(t, [])
        geral = None
        blocos = list(tabs.get(t, {}).values())
        for b in blocos:
            # tabela inteira por (fase,grupo): pode ter várias tabelas iguais em rótulo (RC5-242): quebrar pelo posicao=1
            partes = []; cur = []
            for r in b:
                if r["posicao"] == "1" and cur:
                    partes.append(cur); cur = []
                cur.append(r)
            if cur: partes.append(cur)
            for p in partes:
                if {r["clube"] for r in p} == set(novo):
                    geral = [r["clube"] for r in sorted(p, key=lambda r: int(r["posicao"]))]
        if not geral:
            continue
        n += 1
        def dif(o): return sum(1 for a, b in zip(o, geral) if a != b)
        dv, dn = dif(velho), dif(novo)
        if dn != dv:
            if dn > dv: piorou += 1
            else: melhorou += 1
            top = " PÓDIO" if novo[:3] != geral[:3] or velho[:3] != geral[:3] else ""
            print(f"  {t}{top}: posições fora da página {dv} -> {dn} | página {geral[:5]} | antes {velho[:5]} | agora {novo[:5]} | fonte {cls['fa589a5a9f'][t][:30]}")
    print(f"  edições com tabela geral na página: {n}; afastou da página: {piorou}; aproximou: {melhorou}")
