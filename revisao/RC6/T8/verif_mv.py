"""RC6/T8: confere no banco (só leitura) cada valor novo de veio/foi de diff_mv.txt (a52259da^ -> a52259da). Para o ano
±1 e para a edição vizinha da própria competição: divisões em que o clube está (classificação, jogos disputados, jogos
n/p, abd, W.O.). Saída: revisao/RC6/T8/verif_mv.txt."""
import json, subprocess, sqlite3, sys, collections, re
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
EXC = ("desempate", "barragem", "playoff", "play-off", "repescagem", "rebaixamento", "acesso", "promo")
info = {s: (p, t, r, n) for s, p, t, r, n in db.execute("SELECT slug, pais_id, tipo, regiao, nivel FROM competicao")}
sis_of = lambda s: (info[s][0], "estadual", info[s][2]) if info[s][1] == "estadual" else (info[s][0], "liga", None)
ev = collections.defaultdict(dict)   # (sis, clube, ano) -> {slug: {cls, disp, np, abd, wo}}
for s, p, t, r, c, ano, n in db.execute("""SELECT k.slug, k.pais_id, k.tipo, k.regiao, cl.nome, e.ano_inicio, k.nivel FROM classificacao_final f
        JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) JOIN clube cl USING (clube_id)
        WHERE k.tipo IN ('liga','estadual') AND k.nivel IS NOT NULL"""):
    ev[((p, t, r if t == "estadual" else None), c, ano)].setdefault(s, collections.Counter())["cls"] += 1
for s, p, t, r, c, ano, n, fn, esp in db.execute("""SELECT k.slug, k.pais_id, k.tipo, k.regiao, cl.nome, e.ano_inicio, k.nivel, fa.nome, pa.resultado_especial
        FROM competicao k JOIN edicao e USING (competicao_id) JOIN partida pa ON pa.edicao_id = e.edicao_id JOIN fase fa ON fa.fase_id = pa.fase_id
        JOIN clube cl ON cl.clube_id IN (pa.mandante_id, pa.visitante_id) WHERE k.tipo IN ('liga','estadual') AND k.nivel IS NOT NULL"""):
    if any(x in (fn or "").lower() for x in EXC): continue
    k = "np" if esp == "n/p" else "abd" if esp == "abd" else "wo" if esp in ("wo", "wo_m", "wo_v", "awd") else "disp"
    ev[((p, t, r if t == "estadual" else None), c, ano)].setdefault(s, collections.Counter())[k] += 1
def fmt(E): return "; ".join(f"{s}(n{info[s][3]}):" + ",".join(f"{k}{v}" for k, v in sorted(c.items())) for s, c in sorted(E.items())) or "nada"
def P(rev, slug):
    s = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
cache = {}; out = open("revisao/RC6/T8/verif_mv.txt", "w", encoding="utf-8")
for ln in open("revisao/RC6/T8/diff_mv.txt", encoding="utf-8"):
    x = ln.rstrip("\n").split("\t")
    if x[2] == "AC": out.write(ln); continue
    slug, ed, campo, clube, pos, velho, _, novo = x[:8]
    if slug not in cache: cache[slug] = P("a52259da", slug)
    D = cache[slug]; e = next(e for e in D["EDS"] if e["id"] == ed); ano = e["ano"]
    proprios = sorted({y["ano"] for y in D["EDS"]}); sis = sis_of(slug)
    a = ano - 1 if campo == "veio" else ano + 1
    viz = (max((y for y in proprios if y < ano), default=None) if campo == "veio" else min((y for y in proprios if y > ano), default=None))
    out.write(f"{slug}\t{ed}\t{campo}\t{clube}\t{pos}\t{velho}->{novo}\tano{a}: {fmt(ev.get((sis, clube, a), {}))}\tviz{viz}: {fmt(ev.get((sis, clube, viz), {})) if viz != a else '='}\n")
