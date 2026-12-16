"""Revisão SWE1: a copa Svenska Mästerskapet (1896-1925) no pacote: W.O. (o vencedor joga a fase seguinte?), final x
campeão/vice, clube que some sem perder, classificação x fase alcançada. Uso (raiz): python -I revisao/SWE1/copa.py"""
import csv, re, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/swe-1/pacote/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
pj = ler('partidas.csv'); cf = ler('classificacao_final.csv'); ed = {e['temporada']: e for e in ler('edicoes.csv')}
fs = defaultdict(list)
for f in ler('fases.csv'):
    fs[f['temporada']].append(f)
esp = Counter(j['resultado_especial'] for j in pj if j['resultado_especial'])
print('resultado_especial:', esp)
for t in [str(a) for a in range(1896, 1926)]:
    ordem = [f['fase'] for f in sorted(fs[t], key=lambda f: int(f['ordem']))]
    js = [j for j in pj if j['temporada'] == t]
    por = defaultdict(list)
    for j in js:
        por[j['fase']].append(j)
    clubes_fase = {f: {x for j in por[f] for x in (j['mandante'], j['visitante'])} for f in ordem}
    def venc(j):
        if j['resultado_especial'] == 'n/p':
            return None
        gm, gv = j['gols_mandante'], j['gols_visitante']
        if gm == '' or gv == '':
            m = re.search(r'vitória d[eoa]s? (.+?) sem jogo', j['observacao'])
            return m.group(1) if m else '?'
        gm, gv = int(gm), int(gv)
        if gm > gv: return j['mandante']
        if gv > gm: return j['visitante']
        if j['penaltis_mandante']:
            return j['mandante'] if int(j['penaltis_mandante']) > int(j['penaltis_visitante']) else j['visitante']
        return 'empate'
    for i, f in enumerate(ordem):
        seguinte = set().union(*[clubes_fase[g] for g in ordem[i + 1:]]) if i + 1 < len(ordem) else set()
        pares = defaultdict(list)
        for j in por[f]:
            pares[frozenset((j['mandante'], j['visitante']))].append(j)
        for par, jj in pares.items():
            jj.sort(key=lambda j: j['data'])
            u = jj[-1]
            v = venc(u)
            if f == ordem[-1]:
                if v != ed[t]['campeao'] or (set(par) - {v}) != {ed[t]['vice']}:
                    print(f"{t} FINAL x PÓDIO: {u['mandante']} {u['gols_mandante']}-{u['gols_visitante']} {u['visitante']} esp={u['resultado_especial']} | campeão {ed[t]['campeao']} vice {ed[t]['vice']}")
                continue
            if v in ('empate', '?'):
                print(f"{t} {f}: último jogo do par sem vencedor: {u['data']} {u['mandante']} {u['gols_mandante']}-{u['gols_visitante']} {u['visitante']} esp={u['resultado_especial']} obs={u['observacao'][:80]}")
                continue
            if v is None:
                if par & seguinte:
                    print(f"{t} {f}: n/p mas alguém segue: {sorted(par & seguinte)}")
                continue
            perd = (set(par) - {v})
            if v not in seguinte:
                print(f"{t} {f}: vencedor {v} NÃO aparece depois ({u['mandante']} {u['gols_mandante']}-{u['gols_visitante']} {u['visitante']} esp={u['resultado_especial']})")
            if perd & seguinte:
                print(f"{t} {f}: perdedor {perd} aparece depois ({u['mandante']} {u['gols_mandante']}-{u['gols_visitante']} {u['visitante']} esp={u['resultado_especial']} obs={u['observacao'][:60]})")
    # especiais
    for j in js:
        if j['resultado_especial']:
            print(f"   esp {t} {j['fase']}: {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['resultado_especial']}] {j['observacao'][:110]}")
