# Regressão SA21 (02/01/2027, 3ª): ec0e20ca x bcba5894 (ou BASE=29166d9b6), só leitura (git show)
# partida_id: "trocou de jogo" = mudou o par NÃO ordenado ou a temporada; mando invertido é contado à parte.
import csv, io, subprocess, sys, os
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
NOVO, BASE = os.environ.get('NOVO', 'ec0e20ca'), os.environ.get('BASE', 'bcba5894')
SLUGS = sys.argv[1:] or 'arg-1 arg-2 chi-1 chi-2'.split()
def ler(c, slug, arq):
    try:
        t = subprocess.run(['git', 'show', f'{c}:data/coleta/{slug}/pacote/{arq}.csv'], capture_output=True, check=True).stdout.decode('utf-8')
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))
print('NOVO', NOVO, 'BASE', BASE)
for slug in SLUGS:
    print('=' * 20, slug)
    cn, cb = ler(NOVO, slug, 'classificacao_final'), ler(BASE, slug, 'classificacao_final')
    pn, pb = ler(NOVO, slug, 'partidas'), ler(BASE, slug, 'partidas')
    en, eb = ler(NOVO, slug, 'edicoes'), ler(BASE, slug, 'edicoes')
    eb_ = {r['temporada']: r for r in eb}
    for r in en:
        o = eb_.get(r['temporada'])
        if not o: print('  edicao nova', r['temporada']); continue
        for k in r:
            if r[k] != o.get(k): print(f"  EDICAO {r['temporada']} {k}: {o.get(k)!r} -> {r[k]!r}")
    for t in set(eb_) - {r['temporada'] for r in en}: print('  edicao sumiu', t)
    def porT(rows):
        d = defaultdict(dict)
        for r in rows: d[r['temporada']][r['clube']] = r
        return d
    dn, db = porT(cn), porT(cb)
    for t in sorted(set(dn) | set(db)):
        a, b = db.get(t, {}), dn.get(t, {})
        mud = []
        for c in sorted(set(a) | set(b)):
            ra, rb = a.get(c), b.get(c)
            if not ra or not rb:
                mud.append(f"{c}: {'sumiu' if ra else 'novo'} ({(ra or rb)['posicao']})"); continue
            if ra['posicao'] != rb['posicao'] or ra['situacao'] != rb['situacao']:
                s = f"{c}: {ra['posicao']}->{rb['posicao']}"
                if ra['situacao'] != rb['situacao']: s += f" [sit {ra['situacao']!r}->{rb['situacao']!r}]"
                mud.append(s)
            for k in ra:
                if k in ('posicao', 'situacao', 'clube', 'temporada'): continue
                if ra[k] != rb.get(k): mud.append(f"{c} {k} {ra[k]!r}->{rb.get(k)!r}")
        if mud:
            topo = lambda d: [x['clube'] for x in sorted(d.values(), key=lambda x: int(x['posicao'] or 999))[:3]]
            print(f"  CLASS {t}: {len(mud)} difs; top3 base {topo(a)} novo {topo(b)}")
            for m in mud: print('     ', m)
    ib = {r['id']: r for r in pb}; inn = {r['id']: r for r in pn}
    print(f"  jogos base {len(pb)} novo {len(pn)}; ids sumidos {sorted(set(ib)-set(inn))}; ids novos {sorted(set(inn)-set(ib))}")
    for i in sorted(set(inn) - set(ib)): print('    NOVO', {k: v for k, v in inn[i].items() if v})
    troc, inv = [], []
    for i in ib:
        if i not in inn: continue
        a, b = ib[i], inn[i]
        if a['temporada'] != b['temporada'] or {a['mandante'], a['visitante']} != {b['mandante'], b['visitante']}:
            troc.append(i)
        elif (a['mandante'], a['visitante']) != (b['mandante'], b['visitante']):
            inv.append(i)
    print(f"  partida_id com outro par/temporada: {len(troc)}; mando invertido: {len(inv)}")
    for i in troc: print('    TROCOU', i, ib[i]['mandante'], ib[i]['gols_mandante'], ib[i]['gols_visitante'], ib[i]['visitante'], '->', inn[i]['mandante'], inn[i]['gols_mandante'], inn[i]['gols_visitante'], inn[i]['visitante'])
    # inversões: o placar acompanha?
    ruim = []
    for i in inv:
        a, b = ib[i], inn[i]
        if (a['gols_mandante'], a['gols_visitante']) != (b['gols_visitante'], b['gols_mandante']): ruim.append(i)
        for k in ('data', 'hora', 'fase', 'rodada', 'resultado_especial'):
            if k in a and a[k] != b.get(k): ruim.append(f'{i}:{k}')
    print(f"  inversões com placar que não acompanha ou outro campo mudado: {ruim[:30]}")
    porT_inv = Counter((ib[i]['temporada'], ib[i]['fase']) for i in inv)
    for k, v in sorted(porT_inv.items()): print('    inv', k, v)
    cmp = Counter(); ex = defaultdict(list)
    for i in ib:
        if i in inn and i not in troc:
            a, b = ib[i], inn[i]
            swap = i in inv
            for k in a:
                va, vb = a[k], b.get(k)
                if swap and k in ('mandante', 'visitante', 'gols_mandante', 'gols_visitante', 'penaltis_mandante', 'penaltis_visitante'):
                    continue
                if va != vb:
                    cmp[k] += 1
                    if len(ex[k]) < 12 or not swap and len(ex[k]) < 40: ex[k].append(f"{i}{' (inv)' if swap else ''}: {va!r} -> {vb!r}")
    for k, v in cmp.items():
        print(f"   campo {k}: {v}")
        for e in ex[k]: print('       ', e[:300])
