# Regressão SA19: 29166d9b6 x d7c683376 (só leitura, git show)
import csv, io, subprocess, sys
from collections import defaultdict, Counter
import os
NOVO, BASE = os.environ.get('NOVO','29166d9b6'), os.environ.get('BASE','d7c683376')
SLUGS = sys.argv[1:] or 'per-1 per-3 bol-2 ven-2 ven-3 ven-copa'.split()
def ler(c, slug, arq):
    try:
        t = subprocess.run(['git','show',f'{c}:data/coleta/{slug}/pacote/{arq}.csv'],capture_output=True,check=True).stdout.decode('utf-8')
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))
for slug in SLUGS:
    print('='*20, slug)
    cn, cb = ler(NOVO,slug,'classificacao_final'), ler(BASE,slug,'classificacao_final')
    pn, pb = ler(NOVO,slug,'partidas'), ler(BASE,slug,'partidas')
    en, eb = ler(NOVO,slug,'edicoes'), ler(BASE,slug,'edicoes')
    # edicoes campeao/vice
    eb_ = {r['temporada']:r for r in eb}
    for r in en:
        o = eb_.get(r['temporada'])
        if not o: print('  edicao nova', r['temporada']); continue
        for k in ('campeao','vice','num_clubes','formato'):
            if r[k]!=o[k]: print(f"  EDICAO {r['temporada']} {k}: {o[k]!r} -> {r[k]!r}")
    for t in set(eb_)-{r['temporada'] for r in en}: print('  edicao sumiu', t)
    # classificacao
    def porT(rows):
        d = defaultdict(dict)
        for r in rows: d[r['temporada']][r['clube']] = r
        return d
    dn, db = porT(cn), porT(cb)
    for t in sorted(set(dn)|set(db)):
        a, b = db.get(t,{}), dn.get(t,{})
        mud = []
        for c in sorted(set(a)|set(b)):
            ra, rb = a.get(c), b.get(c)
            if not ra or not rb:
                mud.append(f"{c}: {'sumiu' if ra else 'novo'} ({(ra or rb)['posicao']})"); continue
            if ra['posicao']!=rb['posicao'] or ra['situacao']!=rb['situacao']:
                s = f"{c}: {ra['posicao']}->{rb['posicao']}"
                if ra['situacao']!=rb['situacao']: s += f" [sit {ra['situacao']!r}->{rb['situacao']!r}]"
                mud.append(s)
            for k in ('jogos','vitorias','empates','derrotas','gols_pro','gols_contra','pontos','ajuste_pontos'):
                if ra[k]!=rb[k]: mud.append(f"{c} {k} {ra[k]}->{rb[k]}")
        if mud:
            # topo
            topo = lambda d: [x['clube'] for x in sorted(d.values(), key=lambda x:int(x['posicao'] or 999))[:3]]
            print(f"  CLASS {t}: {len(mud)} difs; top3 base {topo(a)} novo {topo(b)}")
            for m in mud: print('     ', m)
    # partidas
    key = lambda r: (r['temporada'], r['fase'], r['data'], r['mandante'], r['visitante'])
    kb = Counter(key(r) for r in pb); kn = Counter(key(r) for r in pn)
    ib = {r['id']:r for r in pb}; inn = {r['id']:r for r in pn}
    print(f"  jogos base {len(pb)} novo {len(pn)}")
    for k in (kb-kn): print('   SUMIU', k, kb[k]-kn[k])
    for k in (kn-kb): print('   NOVO ', k, kn[k]-kb[k])
    troc = [i for i in ib if i in inn and (ib[i]['mandante'],ib[i]['visitante'],ib[i]['temporada'])!=(inn[i]['mandante'],inn[i]['visitante'],inn[i]['temporada'])]
    print(f"  partida_id trocados {len(troc)}; ids sumidos {len(set(ib)-set(inn))}; ids novos {len(set(inn)-set(ib))}", sorted(set(inn)-set(ib))[:10], sorted(set(ib)-set(inn))[:10])
    if troc: print('    ex.:', troc[:5], troc[-3:])
    # campos mudados no mesmo id
    cmp = Counter(); ex = defaultdict(list)
    for i in ib:
        if i in inn and i not in troc:
            for k in ib[i]:
                if ib[i][k]!=inn[i].get(k):
                    cmp[k]+=1
                    if len(ex[k])<40: ex[k].append(f"{i}: {ib[i][k]!r} -> {inn[i].get(k)!r}")
    for k,v in cmp.items():
        print(f"   campo {k}: {v}")
        for e in ex[k]: print('       ', e[:300])
    # outros arquivos: contagem de linhas diferentes
    for arq in ('clubes','gols','fases','tabelas_publicadas','artilheiros','conferencia'):
        a, b = ler(BASE,slug,arq), ler(NOVO,slug,arq)
        sa = Counter(tuple(sorted(r.items())) for r in a); sb = Counter(tuple(sorted(r.items())) for r in b)
        if sa!=sb:
            print(f"  ARQ {arq}: {len(a)}->{len(b)} linhas; saíram {sum((sa-sb).values())}, entraram {sum((sb-sa).values())}")
            for x in list((sa-sb))[:12]: print('     -', dict(x))
            for x in list((sb-sa))[:12]: print('     +', dict(x))
