"""RC6/T16 (30/12/2026): em painel/dados/<slug>.js, A com os nomes trocados (antigo=novo, também nos arquivos de escudo) é igual
a B? Compara como JSON (dicionários sem ordem); se não, mostra os caminhos que sobram (ex.: listas reordenadas pelo nome).
Só leitura. Uso: python -I -X utf8 revisao/RC6/T16/so_nomes.py A B slug 'antigo=novo;...' ['escudo_antigo=escudo_novo;...']"""
import json, subprocess, sys
A_, B_, s, M = sys.argv[1:5]; E = sys.argv[5] if len(sys.argv) > 5 else ''
def T(rev):
    t = subprocess.run(['git', 'show', f'{rev}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return t[t.index('=') + 1:].strip().rstrip(';')
a, b = T(A_), T(B_)
for x in filter(None, M.split(';')):
    o, n = x.split('='); a = a.replace(json.dumps(o, ensure_ascii=False), json.dumps(n, ensure_ascii=False))
for x in filter(None, E.split(';')):
    o, n = x.split('='); a = a.replace(o, n)
A, B = json.loads(a), json.loads(b)
print(s, 'igual com os nomes trocados:', A == B, '| ED igual (sem troca):', json.loads(T(A_))['ED'] == json.loads(T(B_))['ED'])
def dif(x, y, p, out):
    if x == y: return
    if isinstance(x, dict) and isinstance(y, dict):
        for k in set(x) | set(y): dif(x.get(k), y.get(k), p + [k], out)
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        if sorted(map(json.dumps, x)) == sorted(map(json.dumps, y)): out.append(('/'.join(map(str, p)), 'mesma lista, outra ordem')); return
        for i, (u, v) in enumerate(zip(x, y)): dif(u, v, p + [i], out)
    else: out.append(('/'.join(map(str, p)), f'{json.dumps(x, ensure_ascii=False)[:200]} -> {json.dumps(y, ensure_ascii=False)[:200]}'))
o = []; dif(A, B, [], o)
print(len(o), 'diferenças depois da troca'); [print('  ', *x) for x in o[:40]]
