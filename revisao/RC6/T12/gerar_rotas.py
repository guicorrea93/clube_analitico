"""RC6/T12: arquivos de rotas para telas_site.py. (1) SAIDA/rotas_51.txt: as competições que mudaram de ANT para REF (todas
as abas); (2) SAIDA/rotas_outras.txt: duas telas de cada uma das outras do seletor; (3) SAIDA/rotas_ids.txt: as edições dos
itens conferidos (pódios que mudaram, RC5-376 a 382), resumo com '!' e a aba pedida. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T12/gerar_rotas.py SAIDA REF ANT"""
import json, subprocess, sys, re, os
S, REF, ANT = sys.argv[1:4]
idx = subprocess.run(['git', 'show', f'{REF}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
sel = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))
mud = sorted(f.split('/')[-1][:-3] for f in subprocess.run(['git', 'diff', '--name-only', ANT, REF, '--', 'painel/dados/'], capture_output=True, text=True).stdout.split())
open(os.path.join(S, 'rotas_51.txt'), 'w', encoding='utf-8').write('\n'.join(mud) + '\n')
open(os.path.join(S, 'rotas_outras.txt'), 'w', encoding='utf-8').write(''.join(f'{s}#historia/corrida\n{s}#campeonato/resumo\n' for s in sel if s not in mud))
def D(s):
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
cache = {}
def ids(s, ano, t=None):
    d = cache.setdefault(s, D(s)); r = [e['id'] for e in d['EDS'] if e['ano'] == ano and (t is None or e.get('t') == t or (e.get('t') or '').endswith(t))]
    if not r: print('SEM EDIÇÃO', s, ano, t)
    return r
pedidos = {  # (slug, ano, t ou None): abas
    **{('bra-sc-1', 1931, None): [], ('bra-pa-1', 2012, None): [], ('bra-sp-1', 2008, None): [], ('bra-ac-1', 2024, None): []},
    **{('bra-pb-1', a, None): [] for a in (1976, 1989, 2001)}, **{('bra-pi-1', a, None): [] for a in (1969, 1984, 1995)},
    **{('bra-se-1', a, None): [] for a in (1947, 1949, 1962, 1963, 1964, 1965, 1966, 1967, 1983)},
    **{('bra-ap-1', a, None): [] for a in (1945, 1952, 1960, 1964, 1965, 1969, 1974, 1979, 1981, 1982, 1989)},
    **{('bra-ma-1', a, None): [] for a in (1941, 1944, 1946, 1955)},
    ('bra-rj-1', 1925, None): ['jogos'], ('irn-1', 2025, None): ['jogos'], ('tga-2', 2013, None): ['jogos'],
    **{('bra-ac-1', a, None): [] for a in (1919, 1920, 1928, 1930) + tuple(range(1935, 1946))},
    ('ven-1', 2015, None): [], ('tch-1', 1948, None): [], ('bra-sp-1', 1973, None): [], ('bra-ba-1', 1999, None): [],
    ('brb-1', 2004, None): ['jogos'], ('bon-1', 1977, None): ['jogos'], ('cok-1', 1984, None): [], ('cok-1', 2010, None): [],
    ('bra-rs-1', 1919, None): [], ('bra-serie-c', 1987, None): [], ('jpn-1', 2026, None): [], ('aus-1', 1999, None): [], ('aus-1', 2005, None): [],
}
out = []
for (s, a, t), abas in pedidos.items():
    for i in ids(s, a, t):
        out.append(f'{s}#campeonato/resumo/{i}!'); out += [f'{s}#campeonato/{x}/{i}!' for x in abas]
open(os.path.join(S, 'rotas_ids.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(mud), len([s for s in sel if s not in mud]), len(out))
