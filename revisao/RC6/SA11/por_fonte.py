"""SA11: compara jogos pelo fonte_id (linha da fonte), não pelo partida_id.
Uso: python -I por_fonte.py <dir_velho> <dir_novo> slug [slug...]
"""
import csv, sys, os
from collections import Counter, defaultdict

def jogos(d, s):
    with open(os.path.join(d, s, "partidas.csv"), encoding="utf-8") as fh:
        pt = list(csv.DictReader(fh))
    occ = Counter(); out = {}
    for p in pt:
        k = (p["temporada"], p["fonte_id"]); occ[k] += 1
        out[k + (occ[k],)] = p
    return out

def main():
    dv, dn = sys.argv[1], sys.argv[2]
    for s in sys.argv[3:]:
        print("=" * 30, s)
        a, b = jogos(dv, s), jogos(dn, s)
        so_v = sorted(set(a) - set(b)); so_n = sorted(set(b) - set(a))
        print("só no velho:", len(so_v))
        for k in so_v[:30]:
            p = a[k]; print("   ", p["id"], p["temporada"], p["fase"], p["data"], p["mandante"], p["gols_mandante"], "-", p["gols_visitante"], p["visitante"], p["fonte_id"])
        print("só no novo:", len(so_n))
        for k in so_n[:40]:
            p = b[k]; print("   ", p["id"], p["temporada"], p["fase"], p["data"], p["mandante"], p["gols_mandante"], "-", p["gols_visitante"], p["visitante"], p["fonte_id"], p["resultado_especial"], p["observacao"][:80])
        clube = Counter(); placar = []; datap = []; datat = []; mando = []; idm = 0; fase = Counter()
        for k in sorted(set(a) & set(b)):
            x, y = a[k], b[k]
            if x["id"] != y["id"]:
                idm += 1
            if (x["mandante"], x["visitante"]) == (y["visitante"], y["mandante"]) and x["mandante"] != x["visitante"]:
                mando.append((y["id"], x["data"], y["data"], x["mandante"], x["visitante"]))
            else:
                for c1, c2 in ((x["mandante"], y["mandante"]), (x["visitante"], y["visitante"])):
                    if c1 != c2:
                        clube[(x["temporada"], c1, c2)] += 1
            if (x["gols_mandante"], x["gols_visitante"], x["resultado_especial"]) != (y["gols_mandante"], y["gols_visitante"], y["resultado_especial"]):
                placar.append((y["id"], y["data"], x["mandante"], x["gols_mandante"] + "-" + x["gols_visitante"] + x["resultado_especial"], y["gols_mandante"] + "-" + y["gols_visitante"] + y["resultado_especial"], y["visitante"]))
            if x["data"] and not y["data"]:
                datap.append((y["id"], x["data"], y["mandante"], y["visitante"], y["observacao"]))
            elif x["data"] and y["data"] and x["data"] != y["data"]:
                datat.append((y["id"], x["data"], y["data"], y["mandante"], y["visitante"], y["observacao"][:80]))
            if (x["fase"], x["grupo"]) != (y["fase"], y["grupo"]):
                fase[(x["temporada"], x["fase"], x["grupo"], y["fase"], y["grupo"])] += 1
        print("pares casados:", len(set(a) & set(b)), " com partida_id diferente:", idm)
        print("clube trocado (temporada, antes, depois: n):")
        for k, n in sorted(clube.items()):
            print("   ", k, n)
        print("mando invertido:", len(mando))
        for m in mando[:30]:
            print("   ", m)
        print("placar/especial mudado:", len(placar))
        for m in placar[:30]:
            print("   ", m)
        print("fase/grupo mudado:")
        for k, n in sorted(fase.items()):
            print("   ", k, n)
        print("datas perdidas:", len(datap), dict(sorted(Counter(m[0][:4] for m in datap).items())))
        sem = [m for m in datap if "data entre" not in m[4]]
        print("   sem a nota 'data entre':", len(sem))
        for m in sem[:20]:
            print("     ", m[:4], m[4][:80])
        print("datas trocadas:", len(datat), dict(sorted(Counter(m[0][:4] for m in datat).items())))
        for m in datat[:60]:
            print("   ", m)

main()
