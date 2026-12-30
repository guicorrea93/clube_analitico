"""RC6/T15 (30/12/2026; de RC6/T14, com os pedidos da T15). Antes: RC6/T14 (30/12/2026; de RC6/T13, com os pedidos da T14). Antes: RC6/T13 (29/12/2026; de RC6/T12, com os pedidos da T13). Antes: RC6/T12: arquivos de rotas para telas_site.py. (1) SAIDA/rotas_51.txt: as competições que mudaram de ANT para REF (todas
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
pedidos = {  # (slug, ano, t ou None): abas (RC6/T15: os pódios e edições que mudaram em abd276ea e 9f10f112)
    ('arg-1', 1976, None): ['classificacao', 'jogos'], ('arg-2', 1931, None): ['classificacao', 'jogos'],
    ('arg-2', 1971, None): ['classificacao'], ('arg-2', 1932, None): ['classificacao'], ('bol-3', 2015, None): ['classificacao', 'participantes'],
    ('per-1', 1984, None): ['classificacao', 'jogos'], ('per-1', 1985, None): ['classificacao'], ('per-1', 1986, None): ['classificacao', 'jogos'],
    ('uru-3', 2026, None): ['classificacao', 'participantes', 'jogos'], ('ven-2', 2026, None): ['classificacao', 'participantes'],
    ('ven-1', 1981, None): ['participantes'], ('ven-1', 2015, None): ['participantes'],
    ('nzl-copa', 1999, None): ['jogos', 'artilharia'], ('nzl-copa', 2000, None): ['jogos'], ('fij-copa', 2001, None): ['jogos', 'duelo'], ('fij-copa', 2004, None): ['jogos'],
}
out = ['nzl-copa#historia/gols!', 'nzl-copa#historia/curiosidades!', 'uru-3#historia/podio!', 'ven-2#historia/podio!']
for (s, a, t), abas in pedidos.items():
    for i in ids(s, a, t):
        out.append(f'{s}#campeonato/resumo/{i}!'); out += [f'{s}#campeonato/{x}/{i}!' for x in abas]
open(os.path.join(S, 'rotas_ids.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(mud), len([s for s in sel if s not in mud]), len(out))
