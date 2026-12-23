"""Compara jogos de uma fonte externa (bola_jogos.json ou fn_jogos.json, formato {ano: {url, jogos: [{data dd/mm/aaaa ou
aaaa-mm-dd, mandante, placar, visitante, fase}]}}) com o pacote: casa os nomes (apelidos do clubes.csv + votos pelos jogos
da mesma data) e confere placar e data. Uso: python -I revisao/BRDF1/compara_jogos.py <slug> <arquivo.json> <saida.txt>"""
import csv, json, re, sys, collections, datetime, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
slug, ENTRA, SAI = sys.argv[1:4]
pt = list(csv.DictReader(open(RAIZ / 'data' / 'coleta' / slug / 'pacote' / 'partidas.csv', encoding='utf-8')))
clubes = list(csv.DictReader(open(RAIZ / 'data' / 'coleta' / slug / 'pacote' / 'clubes.csv', encoding='utf-8')))
ext = json.load(open(ENTRA, encoding='utf-8'))


def iso(d):
    if not d:
        return ''
    return '%s-%s-%s' % (d[6:10], d[3:5], d[:2]) if re.match(r'\d\d/\d\d/\d{4}', d) else d[:10]


def placar(s):
    m = re.match(r'(\d+)\s*[x-]\s*(\d+)', s or '')
    return (int(m[1]), int(m[2])) if m else None


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\(.*?\)', '', s)
    return re.sub(r'[^a-z]', '', re.sub(r'-(df|ms|mt|rr|ro|go|mg|am|pr)\b', '', s))


ali = {}
for c in clubes:
    for nf in (c['nomes_fonte'] or '').split('|'):
        p = nf.split(':')
        if len(p) >= 2:
            ali.setdefault(ch(p[1]), set()).add(c['clube'])
    ali.setdefault(ch(c['clube']), set()).add(c['clube'])


MANUAL = {'Operário EC(D)': 'Operário de Dourados', 'Operário AC': 'Operário de Dourados', 'Operário(D)': 'Operário de Dourados'}


def dias(a, b):
    try:
        return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days)
    except ValueError:
        return 9999


linhas, tot = [], collections.Counter()
for ano, d in sorted(ext.items()):
    fj = [j for j in d['jogos'] if placar(j['placar'])]
    pj = [p for p in pt if p['temporada'] == ano]
    if not fj or not pj:
        continue
    nomes_p = {p['mandante'] for p in pj} | {p['visitante'] for p in pj}
    votos = collections.defaultdict(collections.Counter)
    for j in fj:
        for p in pj:
            if p['data'] == iso(j['data']):
                votos[j['mandante']][p['mandante']] += 1
                votos[j['visitante']][p['visitante']] += 1
    mapa = {}
    for n in {j['mandante'] for j in fj} | {j['visitante'] for j in fj}:
        a = [x for x in ali.get(ch(n), set()) if x in nomes_p]
        cand = [x for x in nomes_p if len(ch(n)) > 3 and (ch(n) in ch(x) or ch(x) in ch(n))]
        if MANUAL.get(n) in nomes_p:
            mapa[n] = MANUAL[n]
        elif len(a) == 1:
            mapa[n] = a[0]
        elif len(cand) == 1:
            mapa[n] = cand[0]
        elif votos[n]:
            mapa[n] = votos[n].most_common(1)[0][0]
    usados = set()
    for j in fj:
        m, v, pl, dt = mapa.get(j['mandante']), mapa.get(j['visitante']), placar(j['placar']), iso(j['data'])
        cands = [p for p in pj if {p['mandante'], p['visitante']} == {m, v} and p['id'] not in usados]
        tot['ext'] += 1
        tot['dec', ano[:3]] += 1
        if not cands:
            linhas.append((ano, 'FALTA NO PACOTE', '%s %s %s x %s %s [%s]' % (dt, j['mandante'], pl[0], pl[1], j['visitante'], j.get('fase'))))
            continue

        def gols(p):
            if p['gols_mandante'] == '':
                return None
            g = (int(p['gols_mandante']), int(p['gols_visitante']))
            return g if p['mandante'] == m else g[::-1]
        p = min(cands, key=lambda p: (dias(p['data'], dt), gols(p) != pl))
        usados.add(p['id'])
        g = gols(p)
        tot['casados'] += 1
        ok_p, ok_d = g == pl, p['data'] == dt
        tot['placar_ok'] += ok_p
        tot['data_ok'] += ok_d
        tot['dec_ok', ano[:3]] += ok_p and ok_d
        if not ok_p or not ok_d:
            linhas.append((ano, 'PLACAR' if not ok_p else 'DATA', 'fonte %s %s %s x %s %s [%s] | pacote %s %s %s x %s %s [%s]%s' % (
                dt, j['mandante'], pl[0], pl[1], j['visitante'], j.get('fase'), p['data'], p['mandante'], p['gols_mandante'],
                p['gols_visitante'], p['visitante'], p['fase'], '' if p['mandante'] == m else ' (mando invertido)')))
    sobra = [p for p in pj if p['id'] not in usados and p['gols_mandante'] != '']
    tot['pacote_sem_par'] += len(sobra)
    for p in sobra[:10]:
        linhas.append((ano, 'SÓ NO PACOTE', '%s %s %s x %s %s [%s]' % (p['data'], p['mandante'], p['gols_mandante'], p['gols_visitante'], p['visitante'], p['fase'])))
    if len(sobra) > 10:
        linhas.append((ano, 'SÓ NO PACOTE', '... mais %d' % (len(sobra) - 10)))
    linhas.append((ano, 'RESUMO', 'fonte %d jogos com placar; pacote %d; url %s' % (len(fj), len(pj), d.get('url', ''))))
with open(SAI, 'w', encoding='utf-8') as f:
    for l in linhas:
        f.write('\t'.join(l) + '\n')
    for k, v in sorted(tot.items(), key=str):
        f.write('%s\t%d\n' % (k, v))
print(''.join('%s\t%d\n' % (k, v) for k, v in sorted(tot.items(), key=str)))
