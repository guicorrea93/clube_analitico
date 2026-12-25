"""RC6/T6: por edição de liga/estadual com nível: clubes que estão nos jogos (fases que a regra nova do movimentos() conta)
e fora da classificação final da edição; com o tamanho da classificação. Só leitura. Uso: python fora_cls.py slug..."""
import sqlite3, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
EXC = ("desempate", "barragem", "playoff", "play-off", "repescagem", "rebaixamento", "acesso", "promo")
for slug in sys.argv[1:]:
    for eid, temp in db.execute("SELECT e.edicao_id, e.temporada FROM edicao e JOIN competicao k USING (competicao_id) WHERE k.slug=? ORDER BY e.ano_inicio, e.temporada", (slug,)):
        c = {r[0] for r in db.execute("SELECT clube_id FROM classificacao_final WHERE edicao_id=?", (eid,))}
        fora = collections.defaultdict(set)
        for fn, nm, cl in db.execute("""SELECT fa.nome, cl.nome, cl.clube_id FROM partida pa JOIN fase fa USING (fase_id)
              JOIN clube cl ON cl.clube_id IN (pa.mandante_id, pa.visitante_id) WHERE pa.edicao_id=?""", (eid,)):
            if any(x in (fn or "").lower() for x in EXC) or cl in c: continue
            fora[fn].add(nm)
        if fora: print(f"{slug}\t{temp}\tcls={len(c)}\t" + " | ".join(f"{k}: {sorted(v)}" for k, v in fora.items()))
