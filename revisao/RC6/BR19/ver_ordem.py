"""Mostra, por edição, a classificação da base e a nova, com as fases que cada clube jogou (pontos por fase).
Uso: python revisao/RC6/BR19/ver_ordem.py <slug> <temporada> [<temporada>...]  (base 6121ddd97, novo fa589a5a9)"""
import csv, io, subprocess, sys, collections, os
BASE = os.environ.get("BASE_RC6", "6121ddd97"); NOVO = "fa589a5a9"
def ler(rev, slug, arq):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
cb = ler(BASE, slug, "classificacao_final.csv"); cn = ler(NOVO, slug, "classificacao_final.csv")
pn = ler(NOVO, slug, "partidas.csv"); ed = {r["temporada"]: r for r in ler(NOVO, slug, "edicoes.csv")}
for t in sys.argv[2:]:
    e = ed.get(t, {})
    print(f"=== {slug} {t} campeão {e.get('campeao')} vice {e.get('vice')} formato {e.get('formato')}")
    fases = []; st = collections.defaultdict(lambda: collections.defaultdict(lambda: [0,0,0,0,0]))
    for p in pn:
        if p["temporada"] != t: continue
        f = p["fase"] + ("/" + p["grupo"] if p.get("grupo") else "")
        if f not in fases: fases.append(f)
        try: gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        except ValueError: gm = gv = None
        for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
            s = st[c][f]; s[0] += 1
            if a is not None: s[2] += a; s[3] += b; s[1] += 3 if a > b else 1 if a == b else 0  # pontos 3-1 (só para leitura)
            elif p.get("resultado_especial"): s[4] += 1
    print("  fases:", fases)
    B = [r for r in cb if r["temporada"] == t]; N = [r for r in cn if r["temporada"] == t]
    B.sort(key=lambda r: int(r["posicao"])); N.sort(key=lambda r: int(r["posicao"]))
    for i in range(max(len(B), len(N))):
        b = B[i] if i < len(B) else {}; n = N[i] if i < len(N) else {}
        c = n.get("clube", "")
        fs = "; ".join(f"{f}:{v[0]}J {v[2]}-{v[3]}" for f, v in st[c].items())
        print(f"  {i+1:2} {b.get('clube',''):22} | {c:22} {n.get('jogos')}J {n.get('vitorias')}-{n.get('empates')}-{n.get('derrotas')} {n.get('gols_pro')}-{n.get('gols_contra')} {n.get('pontos')}p aj{n.get('ajuste_pontos')} {n.get('situacao')} || {fs}")
