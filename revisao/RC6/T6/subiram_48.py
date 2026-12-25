"""RC6/T5: as 48 edições em que "ac" mudou (eec35fa2^ -> e733b0dc) em bra-serie-c e bra-sp-2: a edição usada como
"ano seguinte" (próxima edição da própria competição, PN4-004) e, no banco, quem da edição jogou a divisão de cima
no ano+1 e no ano da próxima edição. Só leitura."""
import json, subprocess, sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def P(rev, slug):
    s = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
CIMA = {"bra-serie-c": ["bra-serie-a", "bra-serie-b"], "bra-sp-2": ["bra-sp-1"]}
def jogou(slugs, ano):
    r = {}
    for s in slugs:
        for c, t in db.execute("""SELECT cl.nome, e.temporada FROM classificacao_final f JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id)
                                  JOIN clube cl USING (clube_id) WHERE k.slug = ? AND e.ano_inicio = ?""", (s, ano)):
            r.setdefault(c, f"{s} {t}")
    return r
for slug in CIMA:
    A, B = P("eec35fa2^", slug), P("e733b0dc", slug)
    ea = {e["id"]: e for e in A["EDS"]}; anos = sorted({e["ano"] for e in B["EDS"]}); N = B["CONF"]["nivel"]
    for e in B["EDS"]:
        if ea[e["id"]].get("ac") == e.get("ac"): continue
        seg = min((a for a in anos if a > e["ano"]), default=None)
        clubes = [r[0] for r in e["tab"]]
        novo = [(r[0], r[1]) for r, m in zip(e["tab"], e["mv"]) if m[1] and m[1] < N]
        j1 = jogou(CIMA[slug], e["ano"] + 1)
        em1 = [(c, j1[c]) for c in clubes if c in j1]
        print(f"{slug}\t{e['id']}\tcampeão(ac antes)={ea[e['id']]['ac']}\tpróxima edição={seg}{'' if seg == e['ano'] + 1 else ' (PULA ANO)'}"
              f"\tlista nova={novo}\tna divisão de cima em {e['ano'] + 1} (banco)={em1 if j1 else 'banco sem o ano'}")
