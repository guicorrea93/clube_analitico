"""RC6/T6: a regra nova do movimentos() (4f43dbc1) conta quem está nos JOGOS de uma divisão (fora as fases com
desempate/barragem/playoff/repescagem/rebaixamento/acesso/promo no nome). Aqui: clubes nos jogos (fases que entram)
de uma liga/estadual com nível e fora da classificação final dela, que no MESMO ano estão na classificação final de
OUTRA divisão do mesmo sistema (sinal de fase que mistura divisões e escapou do filtro). Só leitura."""
import sqlite3, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
EXC = ("desempate", "barragem", "playoff", "play-off", "repescagem", "rebaixamento", "acesso", "promo")
cls = collections.defaultdict(set)   # (sis, ano) -> {(clube, nivel, slug)}
emcls = set()
for slug, p, t, r, c, ano, n, eid in db.execute("""SELECT k.slug, k.pais_id, k.tipo, k.regiao, f.clube_id, e.ano_inicio, k.nivel, e.edicao_id
        FROM classificacao_final f JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id)
        WHERE k.tipo IN ('liga','estadual') AND k.nivel IS NOT NULL"""):
    sis = (p, t, r if t == "estadual" else None); cls[(sis, ano)].add((c, n, slug)); emcls.add((eid, c))
nomes = dict(db.execute("SELECT clube_id, nome FROM clube"))
res = collections.defaultdict(list)
for slug, p, t, r, ano, n, eid, temp, fn, c in db.execute("""SELECT k.slug, k.pais_id, k.tipo, k.regiao, e.ano_inicio, k.nivel, e.edicao_id, e.temporada, fa.nome, cl
        FROM competicao k JOIN edicao e USING (competicao_id) JOIN partida pa ON pa.edicao_id = e.edicao_id JOIN fase fa ON fa.fase_id = pa.fase_id
        JOIN (SELECT partida_id, mandante_id AS cl FROM partida UNION SELECT partida_id, visitante_id FROM partida) u ON u.partida_id = pa.partida_id
        WHERE k.tipo IN ('liga','estadual') AND k.nivel IS NOT NULL GROUP BY e.edicao_id, fa.nome, cl"""):
    if any(x in (fn or "").lower() for x in EXC): continue
    if (eid, c) in emcls: continue
    sis = (p, t, r if t == "estadual" else None)
    outros = [(n2, s2) for c2, n2, s2 in cls[(sis, ano)] if c2 == c and s2 != slug]
    if outros:
        res[(slug, temp)].append((nomes[c], fn, outros))
for (slug, temp), xs in sorted(res.items()):
    menor = [x for x in xs if min(o[0] for o in x[2]) > db.execute("SELECT nivel FROM competicao WHERE slug=?", (slug,)).fetchone()[0]]
    print(f"{slug}\t{temp}\t{len(xs)} clubes nos jogos e na classificação de outra divisão no ano ({len(menor)} de divisão MAIS BAIXA)\t" +
          "; ".join(f"{a} [fase '{b}'] em {o}" for a, b, o in xs[:6]))
