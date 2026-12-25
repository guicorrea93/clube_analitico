"""RC6/T6: confere, no banco (só leitura), cada valor novo de veio/foi (diff_mv.txt: 4f43dbc1^ -> 4f43dbc1): em que
ano o clube foi achado (ano-1/ano+1 ou a edição vizinha da própria competição), em que divisão, e se a prova é a
classificação final, jogos disputados ou SÓ jogos não disputados (n/p). Saídas: verif_mv.txt (detalhe) e resumo na tela."""
import json, subprocess, sqlite3, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
EXC = ("desempate", "barragem", "playoff", "play-off", "repescagem", "rebaixamento", "acesso", "promo")
info = {s: (p, t, r, n) for s, p, t, r, n in db.execute("SELECT slug, pais_id, tipo, regiao, nivel FROM competicao")}
sis_of = lambda s: (info[s][0], "estadual", info[s][2]) if info[s][1] == "estadual" else (info[s][0], "liga", None)
ev = collections.defaultdict(list)   # (sis, clube, ano) -> [(nivel, slug, fonte)]
for s, p, t, r, c, ano, n in db.execute("""SELECT k.slug, k.pais_id, k.tipo, k.regiao, cl.nome, e.ano_inicio, k.nivel FROM classificacao_final f
        JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) JOIN clube cl USING (clube_id)
        WHERE k.tipo IN ('liga','estadual') AND k.nivel IS NOT NULL"""):
    ev[((p, t, r if t == "estadual" else None), c, ano)].append((n, s, "cls"))
jog = collections.defaultdict(lambda: [0, 0, set()])   # (sis, clube, ano, nivel, slug) -> [disputados, n/p, fases]
for s, p, t, r, c, ano, n, fn, esp in db.execute("""SELECT k.slug, k.pais_id, k.tipo, k.regiao, cl.nome, e.ano_inicio, k.nivel, fa.nome, pa.resultado_especial
        FROM competicao k JOIN edicao e USING (competicao_id) JOIN partida pa ON pa.edicao_id = e.edicao_id JOIN fase fa ON fa.fase_id = pa.fase_id
        JOIN clube cl ON cl.clube_id IN (pa.mandante_id, pa.visitante_id) WHERE k.tipo IN ('liga','estadual') AND k.nivel IS NOT NULL"""):
    if any(x in (fn or "").lower() for x in EXC): continue
    j = jog[((p, t, r if t == "estadual" else None), c, ano, n, s)]
    j[1 if esp == "n/p" else 0] += 1; j[2].add(fn)
for (sis, c, ano, n, s), (d, np_, fs) in jog.items():
    if not any(x[1] == s for x in ev[(sis, c, ano)]):
        ev[(sis, c, ano)].append((n, s, f"jogos({d} disputados, {np_} n/p; {'/'.join(sorted(f or '' for f in fs))[:60]})" if d else f"SO-NP({np_} n/p)"))
def P(rev, slug):
    s = subprocess.run(["git", "show", f"{rev}:painel/dados/{slug}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
cache = {}
out = open("revisao/RC6/T6/verif_mv.txt", "w", encoding="utf-8")
res = collections.defaultdict(collections.Counter); exemplos = collections.defaultdict(list)
for ln in open("revisao/RC6/T6/diff_mv.txt", encoding="utf-8"):
    x = ln.rstrip("\n").split("\t")
    if x[2] == "AC": continue
    slug, ed, campo, clube, _pos, velho, _, novo = x
    if slug not in cache: cache[slug] = P("4f43dbc1", slug)
    D = cache[slug]; N = info[slug][3]; e = next(e for e in D["EDS"] if e["id"] == ed); ano = e["ano"]
    proprios = sorted({y["ano"] for y in D["EDS"]}); sis = sis_of(slug)
    if N is None:   # copa: divisão no próprio ano
        a = ano; viz = ano
    else:
        a = ano - 1 if campo == "veio" else ano + 1
        viz = (max((y for y in proprios if y < ano), default=None) if campo == "veio" else min((y for y in proprios if y > ano), default=None))
    E = ev.get((sis, clube, a), [])
    usado = a if E else viz
    if not E and viz is not None: E = ev.get((sis, clube, viz), [])
    novo_v = None if novo == "None" else int(novo)
    if novo_v in (None, 0):
        cat = "virou-vazio" if novo_v is None else "virou-0"
    elif not E: cat = "SEM-PROVA"
    else:
        m = min(z[0] for z in E); prova = [z for z in E if z[0] == m]
        if m != novo_v: cat = f"DIFERE(min={m})"
        elif any(z[2] == "cls" for z in prova): cat = "cls"
        elif any(z[2].startswith("jogos") for z in prova): cat = "jogos"
        else: cat = "SO-NP"
    # o que a tela mostra no foi (regra do e.ac)
    forc = campo == "foi" and N and e.get("ac") and novo_v and novo_v < N and clube not in e["ac"]
    res[slug][cat] += 1
    if cat not in ("cls",) and len(exemplos[(slug, cat)]) < 4: exemplos[(slug, cat)].append(f"{ed} {clube} {campo} {velho}->{novo}")
    out.write(f"{slug}\t{ed}\t{campo}\t{clube}\t{velho}->{novo}\tano_olhado={usado}{' (pulo)' if usado != viz else ''}\t{cat}\t{'TELA-FORCA-FICOU' if forc else ''}\t{E}\n")
for s in sorted(res):
    print(s, dict(res[s]), " | ".join(f"{k[1]}: {v}" for k, v in exemplos.items() if k[0] == s))
