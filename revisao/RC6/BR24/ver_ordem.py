"""Mostra a classificação de uma edição: base x f0a64d701, com a fonte da linha e os pontos por fase (jogos do pacote novo).
Uso: BASE_RC6=<rev> python revisao/RC6/BR24/ver_ordem.py <slug> <temporada>..."""
import csv, io, subprocess, sys, collections, os
BASE = os.environ.get("BASE_RC6", "6121ddd97"); NOVO = os.environ.get("NOVO_RC6", "f0a64d701")
def ler(rev, slug, arq):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
cb = ler(BASE, slug, "classificacao_final.csv"); cn = ler(NOVO, slug, "classificacao_final.csv")
pn = ler(NOVO, slug, "partidas.csv"); ed = {r["temporada"]: r for r in ler(NOVO, slug, "edicoes.csv")}
for t in sys.argv[2:]:
    e = ed.get(t, {})
    N = sorted([r for r in cn if r["temporada"] == t], key=lambda r: int(r["posicao"]))
    print(f"=== {slug} {t} campeão {e.get('campeao')} vice {e.get('vice')} | fonte: {N[0]['fonte'] if N else ''}")
    fases = []; st = collections.defaultdict(lambda: collections.defaultdict(lambda: [0,0,0,0]))
    for p in pn:
        if p["temporada"] != t: continue
        f = p["fase"] + ("/" + p["grupo"] if p.get("grupo") else "")
        if f not in fases: fases.append(f)
        try: gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        except ValueError: gm = gv = None
        for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
            s = st[c][f]; s[0] += 1
            if a is not None: s[2] += a; s[3] += b; s[1] += 2 if a > b else 1 if a == b else 0
    B = sorted([r for r in cb if r["temporada"] == t], key=lambda r: int(r["posicao"]))
    for i in range(max(len(B), len(N))):
        b = B[i] if i < len(B) else {}; n = N[i] if i < len(N) else {}
        c = n.get("clube", "")
        fs = "; ".join(f"{f}:{v[0]}J {v[2]}-{v[3]}" for f, v in st[c].items())
        m = "*" if b.get("clube") != c else " "
        print(f" {m}{i+1:2} {b.get('clube',''):24}| {c:24} {n.get('jogos')}J {n.get('vitorias')}-{n.get('empates')}-{n.get('derrotas')} {n.get('gols_pro')}-{n.get('gols_contra')} {n.get('pontos')}p aj{n.get('ajuste_pontos')} {n.get('situacao')} || {fs}")
