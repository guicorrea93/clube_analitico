"""RC6/T5: ligas do site (fora a Oceania) em que a próxima edição da própria competição pula um ano (movimentos() usa
essa edição como "ano seguinte") e o banco tem outra divisão do mesmo sistema no ano+1. Só leitura."""
import sqlite3, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T5"
slugs = [x.strip() for x in open(S + "/slugs.txt", encoding="utf-8") if x.strip()] + ["bra-serie-a", "bra-serie-b"]
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
info = {s: (p, t, r, n) for s, p, t, r, n in db.execute("SELECT slug, pais_id, tipo, regiao, nivel FROM competicao")}
anos = collections.defaultdict(set)
for s, a in db.execute("SELECT k.slug, e.ano_inicio FROM edicao e JOIN competicao k USING (competicao_id) JOIN classificacao_final f USING (edicao_id) GROUP BY k.slug, e.ano_inicio"):
    anos[s].add(a)
sis = lambda s: (info[s][0], info[s][1], info[s][2] if info[s][1] == "estadual" else None)
for s in slugs:
    p, t, r, n = info[s]
    if n is None or t not in ("liga", "estadual"): continue
    outros = [o for o in info if o != s and info[o][3] is not None and info[o][1] in ("liga", "estadual") and sis(o) == sis(s)]
    xs = sorted(anos[s]); pul = []
    for a, b in zip(xs, xs[1:]):
        if b > a + 1 and any(a + 1 in anos[o] for o in outros):
            pul.append(f"{a}->{b}")
    if pul: print(s, len(pul), pul[:12])
