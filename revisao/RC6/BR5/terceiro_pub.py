# RC5-014: 3º (e 4º) da classificação final do pacote x a "classificação final" publicada pela RSSSF (tabelas_publicadas.csv:
# a tabela da edição com todos os clubes, pontos iguais aos da campanha toda em 80% das linhas, e o maior número de jogos). Só edições que têm essa tabela.
# Uso: python revisao/RC6/BR5/terceiro_pub.py -> revisao/RC6/BR5/terceiro_pub_saida.txt
import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from pacotes import ler, num, BASE

SLUGS = ["bra-al-1", "bra-am-1", "bra-ba-1", "bra-ce-1", "bra-mt-1", "bra-pa-1", "bra-pe-1"]
SAIDA = os.path.join(os.path.dirname(__file__), "terceiro_pub_saida.txt")


def compara(slug, commit):
    cl = collections.defaultdict(dict)
    n = collections.Counter()
    ptsc = collections.defaultdict(dict)
    for c in ler(slug, "classificacao_final", commit):
        n[c["temporada"]] += 1
        ptsc[c["temporada"]][c["clube"]] = num(c["pontos"])
        p = num(c["posicao"])
        if p in (3, 4) and p not in cl[c["temporada"]]:
            cl[c["temporada"]][p] = c["clube"]
    tabs = collections.defaultdict(list)
    for x in ler(slug, "tabelas_publicadas", commit):
        tabs[(x["temporada"], x["fase"], x["grupo"])].append(x)
    melhor = {}
    for (t, f, g), linhas in tabs.items():
        if len(linhas) < max(4, n[t] - 1):
            continue
        iguais = sum(1 for x in linhas if x["clube"] and ptsc[t].get(x["clube"]) == num(x["pontos"]))
        if iguais < 0.8 * len(linhas):   # só a tabela da campanha toda (pontos = os da classificação do pacote)
            continue
        j = sum(num(x["jogos"]) or 0 for x in linhas)
        if t not in melhor or j > melhor[t][0]:
            melhor[t] = (j, f, linhas)
    res = []; tot = 0; ok = 0
    for t, (j, f, linhas) in sorted(melhor.items()):
        pub = {num(x["posicao"]): x["clube"] for x in linhas}
        if not pub.get(3) or not cl[t].get(3):
            continue
        tot += 1
        if pub.get(3) == cl[t].get(3):
            ok += 1
        else:
            res.append(f"{slug} {t}: pacote 3º {cl[t].get(3)}, 4º {cl[t].get(4)} | publicada ({f}) 3º {pub.get(3)}, 4º {pub.get(4)}")
    return tot, ok, res


def main():
    out = []
    for s in SLUGS:
        ta, oa, ra = compara(s, BASE)
        tb, ob, rb = compara(s, None)
        out.append(f"===== {s}: 3º igual ao da tabela final publicada: 773deb0b {oa}/{ta} -> atual {ob}/{tb}")
        out += ["  " + x for x in rb]
    open(SAIDA, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(x for x in out if x.startswith("=====")))


if __name__ == "__main__":
    main()
