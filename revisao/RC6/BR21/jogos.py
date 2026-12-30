"""BR21: jogos que entraram/saíram, placares, datas e partida_id que mudaram de jogo (fa589a5a9 x 6121ddd97).
Casa os jogos pelo conteúdo (temporada, clubes, placar), com o mapa de nomes trocados detectado por edição."""
import csv, io, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = ("bra-sc-1 bra-sp-1 bra-pa-1 bra-al-1 bra-am-1 bra-ba-1 bra-go-1 bra-mg-1 bra-pe-1 bra-pr-1 bra-rs-1 bra-rj-1 "
         "bra-ce-1 bra-mt-1 bra-sp-2 bra-serie-c bra-serie-d bra-copa-do-brasil").split()
if len(sys.argv) > 1: LIGAS = sys.argv[1:]
ATUAL = "f0a64d701"
BASES = {"bra-sp-1": "fa589a5a9"}
import os
MODO = os.environ.get("MODO", "site")
BASE = "6121ddd97"
def show(c, slug, arq):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def txt(r): return f"{r['data'] or '----------'} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} {r['resultado_especial']} [{r['fase']}]"
for slug in LIGAS:
    BASE = BASES.get(slug, '6121ddd97') if MODO == 'site' else 'fa589a5a9'
    a, b = show(BASE, slug, "partidas.csv"), show(ATUAL, slug, "partidas.csv")
    print(f"\n######## {slug}: {len(a)} -> {len(b)}")
    ea = defaultdict(list); eb = defaultdict(list)
    for r in a: ea[r["temporada"]].append(r)
    for r in b: eb[r["temporada"]].append(r)
    tot_id = 0; tot_data = 0
    for t in sorted(set(ea) | set(eb)):
        A, B = ea.get(t, []), eb.get(t, [])
        na = {x for r in A for x in (r["mandante"], r["visitante"])}; nb = {x for r in B for x in (r["mandante"], r["visitante"])}
        perd, novo = na - nb, nb - na
        mapa = {}
        if perd and novo:
            ib = {r["id"]: r for r in B}
            voto = Counter()
            for r in A:
                s = ib.get(r["id"])
                if not s: continue
                for l1, l2 in (("mandante", "mandante"), ("visitante", "visitante")):
                    if r[l1] in perd and s[l2] in novo: voto[(r[l1], s[l2])] += 1
            for (x, y), n in voto.most_common():
                if x not in mapa and y not in mapa.values(): mapa[x] = y
            if mapa: print(f"  {t} NOMES: " + "; ".join(f"{x} -> {y}" for x, y in mapa.items()))
            sobra = (perd - set(mapa)) | (novo - set(mapa.values()))
            if sobra: print(f"  {t} clubes sem par: {sorted(sobra)}")
        R = lambda n: mapa.get(n, n)
        def k_full(r, base): m, v = (R(r["mandante"]), R(r["visitante"])) if base else (r["mandante"], r["visitante"]); return (m, v, r["gols_mandante"], r["gols_visitante"], r["resultado_especial"], r["fase"], r["data"])
        def k_jogo(r, base): m, v = (R(r["mandante"]), R(r["visitante"])) if base else (r["mandante"], r["visitante"]); return (m, v, r["gols_mandante"], r["gols_visitante"], r["resultado_especial"])
        def k_par(r, base): m, v = (R(r["mandante"]), R(r["visitante"])) if base else (r["mandante"], r["visitante"]); return (m, v)
        livresA = list(A); livresB = list(B); pares = []
        for kf in (k_full, k_jogo, k_par, lambda r, base: tuple(sorted(k_par(r, base)))):
            idx = defaultdict(list)
            for s in livresB: idx[kf(s, False)].append(s)
            restoA = []
            for r in livresA:
                l = idx.get(kf(r, True))
                if l:
                    # prefere o mesmo id, depois a mesma data
                    l.sort(key=lambda s: (s["id"] != r["id"], s["data"] != r["data"]))
                    s = l.pop(0); pares.append((r, s))
                else: restoA.append(r)
            usados = {id(s) for _, s in pares}
            livresA = restoA; livresB = [s for s in B if id(s) not in usados]
        for r in livresA: print(f"  {t} JOGO SAIU: {r['id']} {txt(r)}")
        for s in livresB: print(f"  {t} JOGO ENTROU: {s['id']} {txt(s)}")
        n_id = sum(1 for r, s in pares if r["id"] != s["id"])
        if n_id: print(f"  {t} partida_id com outro jogo/jogo com outro id: {n_id} de {len(B)}"); tot_id += n_id
        for r, s in pares:
            if k_jogo(r, True) != k_jogo(s, False):
                print(f"  {t} MUDOU: {txt(r)}  =>  {txt(s)}")
            elif r["fase"] != s["fase"] or r["grupo"] != s["grupo"]:
                print(f"  {t} FASE: {txt(r)} grupo {r['grupo']!r} => {s['fase']!r} grupo {s['grupo']!r}")
            if r["data"] != s["data"]:
                tot_data += 1
                print(f"  {t} DATA: {txt(r)}  =>  {s['data'] or 'vazia'}")
    print(f"  TOTAL partida_id mudados: {tot_id}; datas mudadas: {tot_data}")
