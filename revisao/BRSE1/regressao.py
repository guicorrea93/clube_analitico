"""Revisão BRSE1 (23/12/2026): o pacote do Sergipano depois de e5da83b3 (páginas novas da RSSSF: 1990, 1991 e 1997, antes só
pódio; 2005, 2007, 2010 e 2022, antes do ogol) contra a versão anterior (51da2c55). Jogos casados por temporada + par de
clubes + placar (não pelo id). Só leitura (git show). Uso (raiz): python -I revisao/BRSE1/regressao.py > revisao/BRSE1/regressao.txt"""
import csv, io, subprocess, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
ANTES, DEPOIS = '51da2c55', 'e5da83b3'
ARQS = ['edicoes.csv', 'partidas.csv', 'classificacao_final.csv', 'clubes.csv', 'artilheiros.csv', 'gols.csv', 'fases.csv']


def ler(ver, arq):
    t = subprocess.run(['git', 'show', f'{ver}:data/coleta/bra-se-1/pacote/{arq}'], capture_output=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))


a = {x: ler(ANTES, x) for x in ARQS}
d = {x: ler(DEPOIS, x) for x in ARQS}
print('jogos:', len(a['partidas.csv']), '->', len(d['partidas.csv']))
ca = Counter(p['temporada'] for p in a['partidas.csv'])
cd = Counter(p['temporada'] for p in d['partidas.csv'])
mud = sorted(t for t in set(ca) | set(cd) if ca[t] != cd[t])
print('temporadas com nº de jogos diferente:', [(t, ca[t], cd[t]) for t in mud])

# edições: campeão, vice, num_clubes, formato, observação
ea = {e['temporada']: e for e in a['edicoes.csv']}
for e in d['edicoes.csv']:
    o = ea.get(e['temporada'])
    for k in ('campeao', 'vice', 'co_campeao', 'num_clubes', 'formato', 'fontes', 'observacao'):
        if o is None or o[k] != e[k]:
            print('edição', e['temporada'], k, repr(o[k] if o else None), '->', repr(e[k]))

# jogos de TODAS as temporadas (as que não deviam mudar também)
def chave(p):
    return (p['temporada'], frozenset((p['mandante'], p['visitante'])))


def desc(p):
    return f"{p['data']} {p['fase']}|{p['grupo']} {p['mandante']} {p['gols_mandante']}x{p['gols_visitante']} {p['visitante']} {p['resultado_especial']} [{p['fonte']}]"


por_a, por_d = defaultdict(list), defaultdict(list)
for p in a['partidas.csv']:
    por_a[chave(p)].append(p)
for p in d['partidas.csv']:
    por_d[chave(p)].append(p)
tipos = Counter()
for k in sorted(set(por_a) | set(por_d), key=lambda k: (k[0], sorted(k[1]))):
    la, ld = por_a.get(k, []), por_d.get(k, [])
    usados = set()
    for p in la:
        # mesmo jogo: mesmo mando e placar; senão o mais perto na data
        cand = [q for q in ld if id(q) not in usados]
        if not cand:
            if k[0] not in ('1990', '1991', '1997'):
                print('SUMIU', k[0], desc(p)); tipos['sumiu', k[0]] += 1
            continue
        def dist(q):
            return (q['mandante'] != p['mandante'] or q['gols_mandante'] != p['gols_mandante'] or q['gols_visitante'] != p['gols_visitante'],
                    q['data'] != p['data'], q['fase'] != p['fase'])
        q = min(cand, key=dist)
        usados.add(id(q))
        dif = [c for c in ('data', 'mandante', 'gols_mandante', 'gols_visitante', 'fase', 'grupo', 'resultado_especial', 'penaltis_mandante', 'penaltis_visitante') if p[c] != q[c]]
        if dif:
            tipos['mudou:' + ','.join(dif), k[0]] += 1
            print('MUDOU', k[0], ','.join(dif), '|', desc(p), '->', desc(q))
    for q in ld:
        if id(q) not in usados and k[0] not in ('1990', '1991', '1997'):
            print('NOVO', k[0], desc(q)); tipos['novo', k[0]] += 1

# classificação: posição de cada clube
pa = {(r['temporada'], r['clube']): r for r in a['classificacao_final.csv']}
for r in d['classificacao_final.csv']:
    o = pa.get((r['temporada'], r['clube']))
    if r['temporada'] in ('1990', '1991', '1997'):
        continue
    if o is None:
        print('classificação: clube novo', r['temporada'], r['clube'], r['posicao']); continue
    for c in ('posicao', 'jogos', 'pontos', 'situacao'):
        if o[c] != r[c]:
            print('classificação', r['temporada'], r['clube'], c, o[c], '->', r[c])
# clubes
cla = {c['clube']: c for c in a['clubes.csv']}
cld = {c['clube']: c for c in d['clubes.csv']}
for n in sorted(set(cla) | set(cld)):
    if n not in cld:
        print('clube saiu', n)
    elif n not in cla:
        print('clube novo', n, cld[n])
    elif cla[n]['cidade'] != cld[n]['cidade'] or cla[n]['nomes_fonte'] != cld[n]['nomes_fonte']:
        print('clube mudou', n, cla[n]['cidade'], '->', cld[n]['cidade'], '|', cla[n]['nomes_fonte'], '->', cld[n]['nomes_fonte'])
# artilheiros e gols por temporada
for arq in ('artilheiros.csv',):
    sa = {(r['temporada'], r['jogador'], r['clube'], r['gols']) for r in a[arq]}
    sd = {(r['temporada'], r['jogador'], r['clube'], r['gols']) for r in d[arq]}
    for x in sorted(sa - sd):
        print('artilheiro saiu', x)
    for x in sorted(sd - sa):
        print('artilheiro entrou', x)
ga = Counter(r['partida_id'][:4] for r in a['gols.csv'])
gd = Counter(r['partida_id'][:4] for r in d['gols.csv'])
print('gols com autor por temporada (mudou):', [(t, ga[t], gd[t]) for t in sorted(set(ga) | set(gd)) if ga[t] != gd[t]])
fa = Counter((f['temporada'], f['fase']) for f in a['fases.csv'])
fd = Counter((f['temporada'], f['fase']) for f in d['fases.csv'])
print('fases que mudaram:', sorted(set(fa) ^ set(fd)))
print('RESUMO', sorted(tipos.items()))
