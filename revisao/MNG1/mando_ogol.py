"""Revisão MNG1 (02/01/2027): compara o mando e o placar dos jogos do pacote com os JSON do ogol guardados pela coleta
(data/coleta/<slug>/ogol/<id>.json: lista de jogos com data, mandante, visitante, gols). Nomes casados pelos jogos do
mesmo dia (±1) e mesmo placar. Só leitura. Uso (raiz): python -I revisao/MNG1/mando_ogol.py <partidas.csv> <pasta ogol>"""
import csv, datetime, json, os, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
part, pasta = sys.argv[1], sys.argv[2]
og = []
for f in os.listdir(pasta):
    if f.endswith('.json') and f[:-5].isdigit():
        d = json.load(open(os.path.join(pasta, f), encoding='utf-8'))
        if isinstance(d, list):
            og += [j for j in d if j.get('data', '')[:2] in ('19', '20') and j.get('gols_mandante') is not None]
pk = [r for r in csv.DictReader(open(part, encoding='utf-8')) if r['data'] and r['gols_mandante'] != '']
D = datetime.date.fromisoformat
porDia = defaultdict(list)
for r in pk:
    porDia[r['data']].append(r)
voto = defaultdict(Counter)
for j in og:
    d = D(j['data'][:10])
    for k in (-1, 0, 1):
        for r in porDia.get((d + datetime.timedelta(k)).isoformat(), []):
            if (r['gols_mandante'], r['gols_visitante']) == (str(j['gols_mandante']), str(j['gols_visitante'])):
                voto[j['mandante']][r['mandante']] += 1; voto[j['visitante']][r['visitante']] += 1
            if (r['gols_mandante'], r['gols_visitante']) == (str(j['gols_visitante']), str(j['gols_mandante'])):
                voto[j['mandante']][r['visitante']] += 1; voto[j['visitante']][r['mandante']] += 1
nome = {k: v.most_common(1)[0][0] for k, v in voto.items()}
ig = inv = plac = semp = 0
linhas = []
for j in og:
    A, B = nome.get(j['mandante']), nome.get(j['visitante'])
    d = D(j['data'][:10])
    c = [r for k in (-1, 0, 1) for r in porDia.get((d + datetime.timedelta(k)).isoformat(), []) if {r['mandante'], r['visitante']} == {A, B}]
    if not c:
        semp += 1; continue
    r = c[0]
    gm = (str(j['gols_mandante']), str(j['gols_visitante']))
    if r['mandante'] == A:
        if (r['gols_mandante'], r['gols_visitante']) == gm: ig += 1
        else: plac += 1; linhas.append(f"PLACAR {r['id']} {r['data']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} | ogol {j['mandante']} {gm[0]}-{gm[1]} {j['visitante']}")
    else:
        inv += 1
        ok = (r['gols_visitante'], r['gols_mandante']) == gm
        linhas.append(f"MANDO {r['id']} {r['data']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} | ogol {j['mandante']} {gm[0]}-{gm[1]} {j['visitante']}{'' if ok else ' (placar também)'} | obs: {r['observacao'][:80]}")
print(f'ogol {len(og)} jogos; casados iguais {ig}; mando invertido {inv}; placar diferente {plac}; sem par no pacote {semp}')
for l in sorted(linhas): print(' ', l)
