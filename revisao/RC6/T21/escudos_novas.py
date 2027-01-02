"""RC6/T21 (02/01/2027; novo): escudos das competições novas em REF. Para cada nome do ESC: o arquivo, a origem (ogol_auto,
espn_auto, paginas_auto de data/escudos em REF) e a semelhança entre o nome do clube e o nome do arquivo do logo na origem;
os nomes de clube diferentes que usam a mesma URL de origem (o caso do RC5-617: o ogol junta a linhagem) ou o mesmo .webp
(sha256), em todo o site; os que têm semelhança baixa vão para conferir à mão. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T21/escudos_novas.py REF slug ..."""
import sys, json, subprocess, hashlib, re, difflib, unicodedata, collections
REF = sys.argv[1]; SL = sys.argv[2:]
def git(p): return subprocess.run(['git', 'show', f'{REF}:{p}'], capture_output=True).stdout
def P(s): t = git(f'painel/dados/{s}.js').decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
ch = lambda s: ' '.join(re.findall(r'[a-z0-9]+', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()))
org = {}
for f in ('ogol_auto', 'espn_auto', 'paginas_auto'):
    try: d = json.loads(git(f'data/escudos/{f}.json') or b'{}')
    except Exception: d = {}
    for k, v in d.items(): org.setdefault(k, (f, v if isinstance(v, str) else json.dumps(v)))
por_url = collections.defaultdict(set)
for k, (f, u) in org.items(): por_url[u].add(k)
todos = [x.split('/')[-1][:-3] for x in subprocess.run(['git', 'ls-tree', '--name-only', REF, 'painel/dados/'], capture_output=True, text=True).stdout.split()]
sha = {}; uso = collections.defaultdict(set)
for s in todos:
    for n, p in P(s)['ESC'].items():
        arq = p.split('?')[0]; uso[arq].add(n)
baixo = []; n_esc = 0
for s in SL:
    d = P(s); part = d['PART']
    for n, p in sorted(d['ESC'].items()):
        n_esc += 1; arq = p.split('?')[0]
        if arq not in sha: sha[arq] = hashlib.sha256(git('painel/' + arq)).hexdigest()[:16]
        f, u = org.get(n, ('?', ''))
        logo = ch(re.sub(r'^\d+_(logo_)?|_imgbank.*|\.\w+$', '', u.rsplit('/', 1)[-1]))
        r = max(difflib.SequenceMatcher(None, ch(n), logo).ratio(), max((difflib.SequenceMatcher(None, w, logo).ratio() for w in ch(n).split() if len(w) > 3), default=0))
        outros = sorted(por_url.get(u, set()) - {n}) if u else []
        if r < 0.6 or outros or len(uso[arq]) > 1: baixo.append((s, n, f, u.rsplit('/', 1)[-1] if u else '', round(r, 2), 'mesma URL: ' + ', '.join(outros) if outros else '', 'mesmo arquivo: ' + ', '.join(sorted(uso[arq] - {n})) if len(uso[arq]) > 1 else ''))
    print(s, 'clubes', len(part), 'com escudo', len(d['ESC']))
dup = collections.defaultdict(set)
for a, h in sha.items(): dup[h].add(a)
print('escudos nas novas:', n_esc, '| .webp iguais byte a byte entre arquivos diferentes:', [sorted(v) for v in dup.values() if len(v) > 1])
print('para conferir:', len(baixo)); [print(*x, sep='\t') for x in baixo]
