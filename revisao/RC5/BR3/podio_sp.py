"""RC5 BR3 (SP-003, SP-017): 3º lugar do pacote bra-sp-1 (atual e 03/12) contra a coluna 3º da Wikipédia pt
(revisao/SP/listas_campeoes.json). Usa os nomes de revisao/SP/nomes.py. Só leitura."""
import csv, io, json, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'revisao/SP')
from nomes import chave, norm  # noqa: E402

L = json.load(open('revisao/SP/listas_campeoes.json', encoding='utf-8'))
LIGA = {'LFP': 'LPF'}
PT = defaultdict(list)
for x in L['pt']:
    PT[(x['ano'], LIGA.get(x['liga'], x['liga']))].append(x)


def ler(ref):
    if ref:
        r = subprocess.run(['git', 'show', f'{ref}:data/coleta/bra-sp-1/pacote/classificacao_final.csv'], capture_output=True)
        rows = list(csv.DictReader(io.StringIO(r.stdout.decode('utf-8'))))
    else:
        rows = list(csv.DictReader(open('data/coleta/bra-sp-1/pacote/classificacao_final.csv', encoding='utf-8')))
    d = defaultdict(dict)
    for r in rows:
        d[r['temporada']][int(r['posicao'])] = r['clube']
    return d


A, B = ler(None), ler('fd10782e')
ex = next(iter(L['pt']))
print('campos da lista pt:', list(ex))
ok = tot = 0
for temp in sorted(A):
    partes = temp.split()
    ano, liga = int(partes[0]), (partes[1] if len(partes) > 1 else '')
    doano = [x for (a, l), xs in PT.items() if a == ano for x in xs]
    src = [x for x in doano if LIGA.get(x['liga'], x['liga']) == liga] if liga else doano
    if not src or (not liga and len(src) > 1):
        continue
    terc = [norm(x['terceiro']) for x in src if x.get('terceiro')]
    if not terc:
        continue
    tot += 1
    a3, b3 = A[temp].get(3, ''), B[temp].get(3, '')
    bate = any(chave(a3) == chave(t) or chave(a3).split('-')[0] == chave(t) for t in terc)
    ok += bate
    if not bate:
        print(f'{temp}: pacote 3º {a3} (03/12: {b3}) | pt {terc} | 4º pacote {A[temp].get(4, "")}')
print(f'3º confere: {ok} de {tot}')
