# RC6 / OC7: nzl-copa, gols.csv por jogo (chave temporada + 1ª ref do fonte_id, porque os ids mudaram) c8258267a x atual.
# python -I revisao/RC6/OC7/nzlc_gols.py
import sys
from collections import Counter
sys.path.insert(0, "revisao/RC6/OC6")
from lib import ler
def por_jogo(rev):
    ps = ler("nzl-copa", rev=rev)
    ch = {p["id"]: (p["temporada"], p["fonte_id"].split("|")[0]) for p in ps}
    c = Counter()
    for g in ler("nzl-copa", "gols", rev):
        c[ch[g["partida_id"]]] += 1
    return c
a, b = por_jogo("c8258267a"), por_jogo(None)
d = {k: (a[k], b[k]) for k in set(a) | set(b) if a[k] != b[k]}
por_ano = Counter(k[0] for k in d)
L = [f"gols.csv {sum(a.values())} -> {sum(b.values())}; jogos com nº de autores mudado: {len(d)}; por edição {dict(sorted(por_ano.items()))}"]
L += [f"  {k}: {v}" for k, v in sorted(d.items()) if k[0] != "2023"]
L.append(f"2023: +{sum(v[1]-v[0] for k, v in d.items() if k[0]=='2023')} gols em {sum(1 for k in d if k[0]=='2023')} jogos; algum jogo perdeu autores? {[k for k, v in d.items() if v[1] < v[0]]}")
open("revisao/RC6/OC7/nzlc_gols_saida.txt", "w", encoding="utf-8").write("\n".join(L)); print("\n".join(L))
