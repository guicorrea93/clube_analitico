"""RC5/BR1: varreduras (mesmas de regressao.py) no pacote de 03/12 e no atual, contagem por tipo e ano."""
import sys
from collections import Counter
sys.path.insert(0, __import__("os").path.dirname(__file__))
import regressao as R
for s in R.SLUGS if len(sys.argv) < 2 else sys.argv[1:]:
    for nome, ler in (("03/12", R.ler_git), ("hoje", R.ler_atual)):
        _, cl, part, cf, eds = R.resumo(ler, s)
        v = R.varrer(s, part, cf, eds, cl)
        c = Counter(x.split(":")[0] for x in v)
        anos = Counter((x.split(":")[0][:12], x.split(":")[1].split()[0]) for x in v if not x.startswith("nome"))
        print(s, nome, dict(c))
        print("   ", sorted(((a, b), n) for (a, b), n in anos.items() if a.startswith("clube 2") or a.startswith("jogo repe"))[:80])
