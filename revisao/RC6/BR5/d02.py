# RC5-014 / D-02: dentro da mesma fase alcançada (última fase jogada, pela ordem do fases.csv), a ordem da classificação
# final deve seguir os pontos da campanha toda. Lista os pares vizinhos (posição >= 3) em que um clube com MAIS pontos
# fica atrás de outro da mesma fase alcançada, e marca se a última fase é de liga (onde a coleta usa os pontos dela).
# Uso: python revisao/RC6/BR5/d02.py -> revisao/RC6/BR5/d02_saida.txt
import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from pacotes import ler, num, BASE

SLUGS = ["bra-al-1", "bra-am-1", "bra-ba-1", "bra-ce-1", "bra-mt-1", "bra-pa-1", "bra-pe-1"]
SAIDA = os.path.join(os.path.dirname(__file__), "d02_saida.txt")


def casos(slug, commit):
    fases = collections.defaultdict(dict)
    tipo = {}
    for f in ler(slug, "fases", commit):
        fases[f["temporada"]][f["fase"]] = num(f["ordem"]) or 0
        tipo[(f["temporada"], f["fase"])] = f["tipo"]
    alc = collections.defaultdict(dict)
    for p in ler(slug, "partidas", commit):
        o = fases[p["temporada"]].get(p["fase"])
        if o is None or p["fase"].lower().startswith(("torneio", "desempate", "repescagem")):
            continue
        for c in (p["mandante"], p["visitante"]):
            if o > alc[p["temporada"]].get(c, (-1, ""))[0]:
                alc[p["temporada"]][c] = (o, p["fase"])
    cl = collections.defaultdict(list)
    for c in ler(slug, "classificacao_final", commit):
        cl[c["temporada"]].append(c)
    out = []
    for t, linhas in cl.items():
        linhas.sort(key=lambda c: num(c["posicao"]) or 999)
        for a, b in zip(linhas, linhas[1:]):
            if (num(a["posicao"]) or 0) < 3:
                continue
            fa, fb = alc[t].get(a["clube"]), alc[t].get(b["clube"])
            if not fa or fa != fb:
                continue
            pa, pb = num(a["pontos"]), num(b["pontos"])
            if pa is not None and pb is not None and pb > pa:
                out.append(f"{slug} {t}: {a['posicao']}º {a['clube']} {pa} pts < {b['posicao']}º {b['clube']} {pb} pts "
                           f"(fase alcançada {fa[1]}, {tipo.get((t, fa[1]), '?')})")
    return out


def main():
    res = []
    for s in SLUGS:
        a, b = casos(s, BASE), casos(s, None)
        res.append(f"===== {s}: 773deb0b {len(a)} -> atual {len(b)}")
        res += ["  " + x for x in sorted(b)]
    open(SAIDA, "w", encoding="utf-8").write("\n".join(res) + "\n")
    print("\n".join(x for x in res if x.startswith("=====")))


if __name__ == "__main__":
    main()
