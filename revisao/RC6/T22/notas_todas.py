"""RC6/T22 (02/01/2027; novo): em todos os painel/dados/*.js de A e de B: notas (ED/*/nota, EDS/*/nota) e observações dos
jogos sem placar (EDS/*/sp/*/4) que começam em minúscula, que casam com ID_DA_REVISAO do gerador de B (id da revisão ou
"decisão do Guilherme"), e com ") (" (dois parênteses seguidos). Só leitura. Uso: python -I -X utf8 revisao/RC6/T22/notas_todas.py GER A B"""
import sys, json, subprocess, collections
sys.path.insert(0, sys.argv[1]); import gerar_dashboard_v2 as G
def P(rev, s):
    t = subprocess.run(['git', 'show', f'{rev}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
for rev in sys.argv[2:]:
    slugs = sorted(f.split('/')[-1][:-3] for f in subprocess.run(['git', 'ls-tree', '--name-only', rev, 'painel/dados/'], capture_output=True, text=True).stdout.split())
    c = collections.Counter(); ex = collections.defaultdict(list)
    for s in slugs:
        d = P(rev, s)
        for cam in ('ED', 'EDS'):
            for e in d.get(cam, []):
                n = e.get('nota') or ''
                if not n: continue
                c[cam + ' notas'] += 1
                if n[0].islower(): c[cam + ' minúscula'] += 1; ex[cam + ' minúscula'].append((s, e.get('ano', e.get('id')), n[:90]))
                if G.ID_DA_REVISAO.search(n): c[cam + ' id'] += 1; ex[cam + ' id'].append((s, e.get('ano', e.get('id')), G.ID_DA_REVISAO.search(n).group(0), n[:120]))
                if ') (' in n: c[cam + ' ) ('] += 1; ex[cam + ' ) ('].append((s, e.get('ano', e.get('id')), n[max(0, n.index(') (') - 80):n.index(') (') + 80]))
        for e in d.get('EDS', []):
            for r in e.get('sp') or []:
                o = r[4] if len(r) > 4 else ''
                if o and G.ID_DA_REVISAO.search(o): c['sp id'] += 1; ex['sp id'].append((s, e['id'], o[:120]))
    print(rev, len(slugs), dict(c))
    for k, v in ex.items(): print('  ', k, len(v), v[:6])
