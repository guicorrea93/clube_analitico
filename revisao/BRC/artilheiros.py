"""Artilheiro de cada edição: pacote x Futebol Nacional (resumo). Uso: python -I revisao/BRC/artilheiros.py"""
import sys, os, json, re, unicodedata, collections
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote, SLUGS
from podio_fontes import UF
sys.stdout.reconfigure(encoding='utf-8')
fn = json.load(open(os.path.join(os.path.dirname(__file__), 'fn_resumo.json'), encoding='utf-8'))
def ch(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower())
tot = collections.Counter()
for s in SLUGS:
    uf = UF[s][0]
    f = {r['temporada']: r['artilheiro'] for r in fn if r['uf'] == uf and r['competicao'].startswith('Campeonato')}
    art = collections.defaultdict(list)
    for a in pacote(s, 'artilheiros.csv'):
        art[a['temporada']].append(a)
    for t, lst in sorted(art.items()):
        if t not in f or not f[t] or f[t] == '-':
            continue
        m = re.search(r'(\d+) gols?', f[t])
        gols_fn = int(m[1]) if m else None
        top = max(int(a['gols']) for a in lst)
        nomes_fn = ch(f[t])
        bate_nome = any(ch(a['jogador']) and ch(a['jogador']) in nomes_fn for a in lst if int(a['gols']) == top)
        tot[s, 'n'] += 1
        if bate_nome and gols_fn == top:
            tot[s, 'ok'] += 1
        else:
            print(s, t, 'pacote:', '; '.join('%s (%s) %s' % (a['jogador'], a['clube'], a['gols']) for a in lst if int(a['gols']) == top), '| FN:', f[t])
print(dict(tot))
