"""RC6/T16 (30/12/2026; de RC6/T15, com os pedidos da T16; saídas em revisao/RC6/T16/). Antes: RC6/T15 (30/12/2026; de RC6/T14, com os pedidos da T15). Antes: RC6/T14 (30/12/2026; de RC6/T13, com os pedidos da T14). Antes: RC6/T13 (29/12/2026; de RC6/T12, com os pedidos da T13). Antes: RC6/T12: arquivos de rotas para telas_site.py. (1) SAIDA/rotas_51.txt: as competições que mudaram de ANT para REF (todas
as abas); (2) SAIDA/rotas_outras.txt: duas telas de cada uma das outras do seletor; (3) SAIDA/rotas_ids.txt: as edições dos
itens conferidos (pódios que mudaram, RC5-376 a 382), resumo com '!' e a aba pedida. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T13/gerar_rotas.py SAIDA REF ANT"""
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
pedidos = {  # (slug, ano, t ou None): abas (RC6/T16: vices, rebaixados e 3º que mudaram em ca38f178; clubes renomeados)
    ('bra-pr-1', 1926, None): ['classificacao', 'jogos'], ('bra-mt-1', 1942, None): ['classificacao', 'jogos', 'participantes'],
    ('bra-df-1', 1999, None): ['classificacao'], ('bra-df-1', 2008, None): ['classificacao'], ('bra-df-1', 2009, None): ['classificacao'],
    ('bra-df-1', 2010, None): ['classificacao'], ('bra-al-1', 2025, None): ['classificacao', 'participantes'],
    ('bra-pe-1', 2020, None): ['classificacao', 'participantes'], ('bra-ce-1', 2011, None): ['classificacao'], ('bra-pb-1', 1997, None): ['classificacao'],
    ('bra-ro-1', 2003, None): ['classificacao', 'jogos'], ('bra-serie-c', 1995, None): ['classificacao', 'participantes'],
    ('bra-serie-c', 2001, None): ['classificacao', 'jogos'], ('bra-pi-1', 1975, None): ['artilharia'],
}
out = ['bra-df-1#historia/podio!', 'bra-mt-1#historia/podio!', 'bra-pr-1#historia/podio!', 'bra-df-1#historia/curiosidades!']
for s_, c_ in (('bra-df-1', 'real-brasilia'), ('bra-serie-c', 'real-brasilia'), ('bra-serie-d', 'real-brasilia'), ('bra-copa-do-brasil', 'real-brasilia'),
               ('bra-mt-1', '3-distrito'), ('bra-mg-1', '13-de-maio'), ('bra-mg-1', 'atletico-tres-coracoes'), ('bra-mg-1', 'nacional-de-muriae'),
               ('bra-serie-c', 'atletico-tres-coracoes'), ('bra-serie-c', 'intercap'), ('bra-to-1', 'paraiso')):
    out += [f'{s_}#clube/{x}/{c_}!' for x in ('resumo', 'campanhas', 'jogos')]
for (s, a, t), abas in pedidos.items():
    for i in ids(s, a, t):
        out.append(f'{s}#campeonato/resumo/{i}!'); out += [f'{s}#campeonato/{x}/{i}!' for x in abas]
open(os.path.join(S, 'rotas_ids.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(mud), len([s for s in sel if s not in mud]), len(out))
