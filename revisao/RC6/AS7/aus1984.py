"""RC6/AS7: aus-1 1984 (ad8f8620b): tabela calculada dos jogos da fase regular x tabela da RSSSF; fase final x base e6a333ca9.
Uso: python revisao/RC6/AS7/aus1984.py (da raiz). Só leitura."""
import csv, io, subprocess, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
def ler(c, a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/aus-1/pacote/{a}"], capture_output=True, check=True).stdout.decode("utf-8"))))
P = [p for p in ler("ad8f8620b", "partidas.csv") if p["temporada"] == "1984"]
P0 = [p for p in ler("e6a333ca9", "partidas.csv") if p["temporada"] == "1984"]
T = [t for t in ler("ad8f8620b", "tabelas_publicadas.csv") if t["temporada"] == "1984"]
G = [g for g in ler("ad8f8620b", "gols.csv") if g["partida_id"].startswith("1984-")]
out = []
liga = [p for p in P if p["fase"] == "Liga"]
out.append(f"jogos 1984: {len(P)}; Liga {len(liga)}; outras fases {Counter(p['fase'] for p in P if p['fase']!='Liga')}")
tab = defaultdict(lambda: [0]*6)
for p in liga:
    m, v, gm, gv = p["mandante"], p["visitante"], int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, a, b in ((m, gm, gv), (v, gv, gm)):
        t = tab[c]; t[0] += 1; t[4] += a; t[5] += b
        if a > b: t[1] += 1
        elif a == b: t[2] += 1
        else: t[3] += 1
ok = 0
conf = {t["clube"]: t["grupo"] for t in T}
for t in T:
    c = tab[t["clube"]]; ref = [int(t[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
    if c == ref: ok += 1
    else: out.append(f"  difere {t['clube']}: jogos {c} x RSSSF {ref}")
out.append(f"tabela calculada = RSSSF em {ok} de {len(T)} clubes")
# jogos entre conferências / duplicados
pares = Counter((p["mandante"], p["visitante"]) for p in liga)
out.append(f"pares mandante-visitante repetidos: {[k for k,v in pares.items() if v>1][:10]}")
inter = sum(1 for p in liga if conf[p["mandante"]] != conf[p["visitante"]])
out.append(f"jogos entre conferências: {inter}")
dia = Counter()
for p in liga:
    if p["data"]:
        dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
out.append(f"sem data: {sum(1 for p in liga if not p['data'])}; clube 2 jogos no dia: {[k for k,v in dia.items() if v>1]}")
out.append(f"datas min/max: {min(p['data'] for p in liga if p['data'])} {max(p['data'] for p in liga if p['data'])}")
out.append(f"por rodada: {sorted(Counter(int(p['rodada'] or 0) for p in liga).items())}")
# gols com autor x placar
gp = defaultdict(Counter)
for g in G: gp[g["partida_id"]][g["clube"]] += 1
bate = dif = 0; difs = []
for p in P:
    if p["id"] not in gp: continue
    s = gp[p["id"]]
    if s[p["mandante"]] == int(p["gols_mandante"]) and s[p["visitante"]] == int(p["gols_visitante"]) and sum(s.values()) == int(p["gols_mandante"]) + int(p["gols_visitante"]):
        bate += 1
    else:
        dif += 1; difs.append((p["id"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], dict(s)))
out.append(f"jogos de 1984 com autores: {len(gp)}; soma bate {bate}; difere {dif} {difs[:10]}")
# fase final: base x commit
f0 = [p for p in P0]; f1 = [p for p in P if p["fase"] != "Liga"]
k = lambda p: (p["fase"], p["data"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"], p["penaltis_mandante"], p["penaltis_visitante"], p["resultado_especial"], p["observacao"])
s0 = sorted(map(k, f0)); s1 = sorted(map(k, f1))
out.append(f"fase final: base {len(f0)} ({f0[0]['id']}..{f0[-1]['id']}), commit {len(f1)} ({f1[0]['id']}..{f1[-1]['id']}); iguais (fase, data, clubes, placar, pênaltis, obs): {s0 == s1}")
for a, b in zip(s0, s1):
    if a != b: out.append(f"  {a} x {b}")
# id antigo -> id novo
m0 = {(p["data"], p["mandante"], p["visitante"]): p["id"] for p in f0}
out.append("ids: " + ", ".join(f"{m0.get((p['data'],p['mandante'],p['visitante']))}->{p['id']}" for p in f1))
open("revisao/RC6/AS7/aus1984.txt", "w", encoding="utf-8").write("\n".join(out)); print("\n".join(out))
