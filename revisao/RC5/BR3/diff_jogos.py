"""RC5 BR3: diferença jogo a jogo entre o pacote de 03/12 (fd10782e) e o atual.
Casa os jogos por temporada + clubes (+ data quando há mais de um). Mostra: jogos novos, sumidos e campos que mudaram.
Uso: python revisao/RC5/BR3/diff_jogos.py <slug> [campos]  (só leitura)"""
import csv, io, subprocess, sys, collections
REF = 'fd10782e'
slug = sys.argv[1]
CAMPOS = ['fase', 'grupo', 'data', 'gols_mandante', 'gols_visitante', 'penaltis_mandante', 'penaltis_visitante',
          'resultado_especial', 'observacao', 'gols_texto']


def ref(arq):
    r = subprocess.run(['git', 'show', f'{REF}:data/coleta/{slug}/pacote/{arq}'], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode('utf-8'))))


def atual(arq):
    with open(f'data/coleta/{slug}/pacote/{arq}', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def grupo(rows):
    g = collections.defaultdict(list)
    for p in rows:
        g[(p['temporada'], p['mandante'], p['visitante'])].append(p)
    return g


A, B = grupo(atual('partidas.csv')), grupo(ref('partidas.csv'))
out = []
for k in sorted(set(A) | set(B)):
    a, b = A.get(k, []), B.get(k, [])
    # casa por data, depois pela ordem
    a_rest, b_rest = list(a), list(b)
    pares = []
    for x in list(a_rest):
        for y in b_rest:
            if y['data'] == x['data'] and y['gols_mandante'] == x['gols_mandante'] and y['gols_visitante'] == x['gols_visitante']:
                pares.append((x, y)); a_rest.remove(x); b_rest.remove(y); break
    for x in list(a_rest):
        for y in b_rest:
            if y['data'] == x['data'] or (y['gols_mandante'], y['gols_visitante']) == (x['gols_mandante'], x['gols_visitante']):
                pares.append((x, y)); a_rest.remove(x); b_rest.remove(y); break
    while a_rest and b_rest:
        pares.append((a_rest.pop(0), b_rest.pop(0)))
    for x, y in pares:
        d = [f"{c}: {y[c]!r}->{x[c]!r}" for c in CAMPOS if x.get(c, '') != y.get(c, '')]
        if d:
            out.append(f"MUDOU {k[0]} {x['data']} {k[1]} x {k[2]} :: " + ' | '.join(d))
    for x in a_rest:
        out.append(f"NOVO {k[0]} {x['data']} {k[1]} {x['gols_mandante']}-{x['gols_visitante']} {k[2]} [{x['fase']}] {x['resultado_especial']} {x['observacao'][:80]}")
    for y in b_rest:
        out.append(f"SUMIU {k[0]} {y['data']} {k[1]} {y['gols_mandante']}-{y['gols_visitante']} {k[2]} [{y['fase']}] {y['observacao'][:80]}")
s = '\n'.join(out)
with open(f'revisao/RC5/BR3/diff_jogos_{slug}.txt', 'w', encoding='utf-8') as f:
    f.write(s)
print(len(out), 'linhas')
