"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra; REF 19c20a345, ANT d312a28a5; saída revisao/RC6/T22/site_hash_<REF>.txt). Antes: RC6/T21 (02/01/2027; de RC6/T20, sem mudança de regra; saídas em revisao/RC6/T22/). Antes: RC6/T20 (02/01/2027; de RC6/T19, sem mudança de regra). Antes: RC6/T19 (30/12/2026; de RC6/T16, sem mudança de regra; REF 8605fe60c, ANT ca38f1781; saídas em revisao/RC6/T20/). Antes: RC6/T16 (30/12/2026; de RC6/T15, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T15 (30/12/2026; de RC6/T14, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T14 (30/12/2026; de RC6/T13, sem mudança de regra; saída revisao/RC6/T22/site_hash_<REF>.txt). Antes: RC6/T13 (29/12/2026; de RC6/T12/site_hash.py, sem mudança de regra). Antes: RC6/T12 (de RC6/T11/site_hash.py; saída revisao/RC6/T20/site_hash_<REF>.txt): site x GitHub (6691e064) para index.html, as dados/<slug>.js da LIBERADAS (gerador) e do
seletor (index.html), as de 5a862453 (para ver se alguma saiu), as bandeiras de painel/bandeiras/ e os escudos de
painel/escudos/ que entraram em 6691e064 (e os 3 tirados: Sportivo Acassuso, Amical Club, AS Taravao AC). Também pede ao
site as competições que estão em data/coleta e fora da LIBERADAS (não podem estar no ar). sha256 sem CRLF. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T11/site_hash.py SAIDA [REF [ANT]]. Saída: revisao/RC6/T11/site_hash.txt e SAIDA/site/<slug>.js"""
import sys, os, re, time, hashlib, urllib.request, urllib.error, subprocess, collections, ast
S = sys.argv[1]; REF = sys.argv[2] if len(sys.argv) > 2 else '6691e064'; ANT = sys.argv[3] if len(sys.argv) > 3 else '5a862453'
out = os.path.join(S, 'site'); os.makedirs(out, exist_ok=True)
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60); return r.status, r.headers.get('content-type', ''), r.read()
    except urllib.error.HTTPError as e: return e.code, '', b''
    except Exception as e: return -1, str(e), b''
def git(rev, p):
    r = subprocess.run(['git', 'show', f'{rev}:{p}'], capture_output=True); return r.stdout if r.returncode == 0 else None
def ls(rev, p): return [x.split('/')[-1] for x in subprocess.run(['git', 'ls-tree', '--name-only', rev, p + '/'], capture_output=True, text=True).stdout.split()]
idx = git(REF, 'painel/index.html').decode('utf-8')
sel = set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx))
ger = git(REF, 'gerar_dashboard_v2.py').decode('utf-8')
lib = ast.literal_eval(re.search(r'^LIBERADAS = (\{.*?\})', ger, re.S | re.M).group(1))
antes = {x[:-3] for x in ls(ANT, 'painel/dados')}
agora = {x[:-3] for x in ls(REF, 'painel/dados')}
h = lambda b: hashlib.sha256(b.replace(b'\r\n', b'\n')).hexdigest()[:16]
def cmp(s, g):
    if g is None: return 'SEM-NO-GIT'
    if s == g: return 'igual'
    if s.replace(b'\r\n', b'\n') == g.replace(b'\r\n', b'\n'): return 'igual-tirando-CRLF'
    return f'DIFERENTE site={len(s)} git={len(g)}'
res = []
t = int(time.time())
st, ct, b = get(f'https://clubeanalitico.pages.dev/?t22={t}'); res.append(('index.html', cmp(b, git(REF, 'painel/index.html')), h(b), ''))
ver = re.search(rb"VERSAO = '([0-9a-f]+)'", b); res.append(('VERSAO', ver.group(1).decode() if ver else '?', '', ''))
for s in sorted(lib | sel | antes | agora):
    st, ct, b = get(f'https://clubeanalitico.pages.dev/dados/{s}.js?t22={t}'); g = git(REF, f'painel/dados/{s}.js')
    js = st == 200 and b.lstrip()[:1] != b'<'
    if js: open(os.path.join(out, s + '.js'), 'wb').write(b)
    res.append((s + '.js', cmp(b, g) if js else f'FORA-DO-SITE http={st}', h(b) if js else '', h(g) if g else '',
                ('LIB' if s in lib else '') + (' SEL' if s in sel else '') + (' ANT' if s in antes else '')))
    time.sleep(0.15)
for f in sorted(ls(REF, 'painel/bandeiras')):
    st, ct, b = get(f'https://clubeanalitico.pages.dev/bandeiras/{f}?t22={t}')
    res.append(('bandeiras/' + f, cmp(b, git(REF, f'painel/bandeiras/{f}')) if st == 200 else f'ERRO http={st}', h(b), ''))
    time.sleep(0.05)
novos = sorted(set(ls(REF, 'painel/escudos')) - set(ls(ANT, 'painel/escudos')))
for f in novos:
    st, ct, b = get(f'https://clubeanalitico.pages.dev/escudos/{f}?t22={t}')
    res.append(('escudos/' + f, cmp(b, git(REF, f'painel/escudos/{f}')) if st == 200 and 'html' not in ct else f'ERRO http={st} {ct}', h(b), ''))
    time.sleep(0.05)
fora = sorted(set(os.listdir('data/coleta')) - lib - {x for x in os.listdir('data/coleta') if x.startswith('comum')})
for s in fora:
    st, ct, b = get(f'https://clubeanalitico.pages.dev/dados/{s}.js?t22={t}')
    js = st == 200 and b.lstrip()[:1] != b'<'
    res.append(('fora-LIB/' + s + '.js', 'NO-AR!' if js else f'fora-do-site http={st}', h(b) if js else '', ''))
    time.sleep(0.05)
open(f'revisao/RC6/T22/site_hash_{REF[:8]}.txt', 'w', encoding='utf-8').write(
    f'ref={REF} LIBERADAS={len(lib)} seletor={len(sel)} so_LIBERADAS={sorted(lib - sel)} so_seletor={sorted(sel - lib)} '
    f'dados_{ANT}={len(antes)} dados_ref={len(agora)} sairam={sorted(antes - agora)} entraram={sorted(agora - antes)} escudos_novos={len(novos)} fora_LIB={len(fora)}\n'
    + '\n'.join('\t'.join(r) for r in res) + '\n')
print(len(lib), len(sel), sorted(lib - sel), sorted(sel - lib), sorted(antes - agora), len(agora - antes), len(novos))
print(collections.Counter(r[1].split()[0] for r in res)); print([r for r in res if not (r[1].startswith('igual') or r[1].startswith('fora-do-site') or r[0]=='VERSAO')][:30])
print([r for r in res if r[0]=='VERSAO'])
