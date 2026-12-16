"""uru-3 2024: jogos das páginas da Wikipédia es "Torneo Apertura/Clausura de la Primera División Amateur 2024" (texto em
revisao/URU3/es_*2024.txt, de texto.py) x partidas.csv do pacote: placar e data. Uso: python -I revisao/URU3/wiki2024_x_pacote.py"""
import csv, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
MES = {m: k for k, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(), 1)}
n = lambda s: unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
APELIDO = {"huracan fc": "huracan de paso", "deportivo italiano": "deportivo italiano", "artigas": "artigas", "colonia": "deportivo colonia",
           "frontera rivera renegades": "frontera rivera", "salus fc": "salus", "canadian sc": "canadian", "oriental": "oriental"}
def chave(s):
    s = n(s).strip()
    for a, b in APELIDO.items():
        if s == a: return b
    return s.replace(" fc", "").replace(" sc", "").strip()
def le(arq):
    toks = [t.strip(" |") for t in open(arq, encoding="utf-8").read().split("\n")]
    toks = [t for t in toks if t]
    jogos = []; data = None
    idx = [k for k, t in enumerate(toks) if re.fullmatch(r"\d{1,2}\s*:\s*\d(\s*\(.*\))?", t)]
    for a, k in enumerate(idx):
        fim = idx[a + 1] - 1 if a + 1 < len(idx) else len(toks)
        for t in toks[k + 2:fim]:
            m = re.fullmatch(r"(\d{1,2}) de (\w+)", t)
            if m and m.group(2) in MES: data = f"2024-{MES[m.group(2)]:02d}-{int(m.group(1)):02d}"; break
        gm, gv = map(int, re.findall(r"\d+", toks[k])[:2])
        jogos.append((toks[k - 1], toks[k + 1], gm, gv, data))
    return jogos
wiki = le("revisao/URU3/es_apertura2024.txt") + le("revisao/URU3/es_clausura2024.txt")
pac = [r for r in csv.DictReader(open("data/coleta/uru-3/pacote/partidas.csv", encoding="utf-8")) if r["temporada"] == "2024"]
# nome da Wikipédia -> clube do pacote: a palavra mais rara em comum
import collections
clubes = sorted({x for r in pac for x in (r["mandante"], r["visitante"])})
PAL = {"spo": "", "dep": "deportivo", "sad": "", "fc": "", "sc": "", "vila": "villa", "basanez": "basanez", "peru": "peru"}
def mapa(nome):
    w = [PAL.get(x, x) for x in re.findall(r"[a-z]+", n(nome))]
    w = [x for x in w if x]
    if "colonia" in w: return "Deportivo Colonia"
    if "italiano" in w: return "Deportivo Italiano de Montevideo"
    if w[:1] == ["huracan"]: return "Huracán Buceo" if "buceo" in w else "Huracán de Paso de la Arena"
    if w[:1] == ["bella"]: return "Bella Italia" if "italia" in w else "Bella Vista"
    if w[:1] == ["villa"]: return "Villa Española" if "espanola" in w else "Villa Teresa"
    cand = [c for c in clubes if all(x in n(c) for x in w[:1])]
    return cand[0] if len(cand) == 1 else None
W = collections.defaultdict(list); Pc = collections.defaultdict(list)
for m, v, gm, gv, d in wiki:
    a, b = mapa(m), mapa(v)
    if not a or not b: print("sem mapa:", m, v); continue
    W[(a, b)].append((gm, gv))
for r in pac:
    if r["gols_mandante"] != "": Pc[(r["mandante"], r["visitante"])].append((int(r["gols_mandante"]), int(r["gols_visitante"])))
    else:
        c = re.search(r"placar em campo (\d+)-(\d+)", r["observacao"])
        Pc[(r["mandante"], r["visitante"])].append((int(c.group(1)), int(c.group(2))) if c else None)
ig = dif = 0
for k, ws in W.items():
    ps = list(Pc.get(k, []))
    for w in ws:
        if w in ps: ig += 1; ps.remove(w)
        else: dif += 1; print(f"wiki {k[0]} {w[0]}-{w[1]} {k[1]} | pacote nesse par: {Pc.get(k)}")
print(f"jogos da wiki: {len(wiki)}; casados iguais {ig}; sem igual no pacote {dif}")
