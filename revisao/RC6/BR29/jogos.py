"""BR26: jogos que entraram/saíram, placares, fases e datas mudados (8e11eb4a8 x base), casando pelo conteúdo
(temporada, clubes, placar), com o mapa de nomes trocados por edição. Uso: python jogos.py site|f0 [slugs...]"""
import sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR29")
from comum import *
MODO = sys.argv[1]; L = sys.argv[2:] or LIGAS
def txt(r): return f"{r['id']} {r['data'] or '----------'} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} {r['resultado_especial']} [{r['fase']}|{r['grupo']}]"
for slug in L:
    BASE = SITE[slug] if MODO == "site" else PREV
    a, b = show(BASE, slug, "partidas.csv"), show(ATUAL, slug, "partidas.csv")
    print(f"\n######## {slug} ({BASE}): {len(a)} -> {len(b)}")
    ea = defaultdict(list); eb = defaultdict(list)
    for r in a: ea[r["temporada"]].append(r)
    for r in b: eb[r["temporada"]].append(r)
    tot = Counter()
    for t in sorted(set(ea) | set(eb)):
        A, B = ea.get(t, []), eb.get(t, [])
        na = {x for r in A for x in (r["mandante"], r["visitante"])}; nb = {x for r in B for x in (r["mandante"], r["visitante"])}
        perd, novo = na - nb, nb - na; mapa = {}
        if perd and novo:
            ib = {r["id"]: r for r in B}; voto = Counter()
            for r in A:
                s = ib.get(r["id"])
                if not s: continue
                for l in ("mandante", "visitante"):
                    if r[l] in perd and s[l] in novo: voto[(r[l], s[l])] += 1
            for (x, y), n in voto.most_common():
                if x not in mapa and y not in mapa.values(): mapa[x] = y
            if mapa: print(f"  {t} NOMES: " + "; ".join(f"{x} -> {y}" for x, y in mapa.items()))
            sobra = (perd - set(mapa)) | (novo - set(mapa.values()))
            if sobra: print(f"  {t} clubes sem par: {sorted(sobra)}")
        elif perd or novo: print(f"  {t} clubes saíram {sorted(perd)} entraram {sorted(novo)}")
        Rm = lambda n: mapa.get(n, n)
        def mk(r, base): return (Rm(r["mandante"]), Rm(r["visitante"])) if base else (r["mandante"], r["visitante"])
        kf = [lambda r, bs: mk(r, bs) + (r["gols_mandante"], r["gols_visitante"], r["resultado_especial"], r["fase"], r["data"]),
              lambda r, bs: mk(r, bs) + (r["gols_mandante"], r["gols_visitante"], r["resultado_especial"], r["data"]),
              lambda r, bs: mk(r, bs) + (r["gols_mandante"], r["gols_visitante"], r["resultado_especial"]),
              lambda r, bs: mk(r, bs), lambda r, bs: tuple(sorted(mk(r, bs)))]
        livA = list(A); livB = list(B); pares = []
        for f in kf:
            idx = defaultdict(list)
            for s in livB: idx[f(s, False)].append(s)
            resto = []
            for r in livA:
                l = idx.get(f(r, True))
                if l:
                    l.sort(key=lambda s: (s["id"] != r["id"], s["data"] != r["data"])); pares.append((r, l.pop(0)))
                else: resto.append(r)
            us = {id(s) for _, s in pares}; livA = resto; livB = [s for s in B if id(s) not in us]
        for r in livA: print(f"  {t} JOGO SAIU: {txt(r)}"); tot["saiu"] += 1
        for s in livB: print(f"  {t} JOGO ENTROU: {txt(s)}"); tot["entrou"] += 1
        for r, s in pares:
            if mk(r, True) + (r["gols_mandante"], r["gols_visitante"], r["resultado_especial"]) != mk(s, False) + (s["gols_mandante"], s["gols_visitante"], s["resultado_especial"]):
                print(f"  {t} MUDOU: {txt(r)}  =>  {txt(s)}"); tot["mudou"] += 1
            if r["data"] != s["data"]:
                print(f"  {t} DATA: {txt(r)}  =>  {s['data'] or 'vazia'}"); tot["data"] += 1
            if (r["fase"], r["grupo"]) != (s["fase"], s["grupo"]): tot["fase"] += 1; tot[f"fase {t}"] += 1
            for c in ("gols_texto", "observacao"):
                if c in r and r.get(c) != s.get(c): tot[c] += 1; tot[f"{c} {t}"] += 1
    print(f"  TOTAL {dict(tot)}")
