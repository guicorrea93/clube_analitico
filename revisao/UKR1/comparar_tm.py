"""Revisão UKR1/BLR1: pacote x transfermarkt (gesamtspielplan), jogo a jogo. Só leitura.
Uso (raiz): python -I revisao/UKR1/comparar_tm.py ukr-1|blr-1  -> saída em revisao/<GRUPO>/comparar_tm.txt
Casamento dos clubes por temporada: nome parecido (sem acento, sigla e transliteração) e, para confirmar, os jogos
(mesmo placar com o mesmo par). Casamento dos jogos: temporada + mandante + visitante (+ a data mais próxima quando o
par se repete, como nos três turnos da blr-1)."""
import csv, re, sys, unicodedata, difflib
from collections import defaultdict, Counter
from datetime import date
sys.path.insert(0, 'revisao/UKR1')
import tm
hasattr(sys.stdout, 'reconfigure') and sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
G = 'UKR1' if SLUG == 'ukr-1' else 'BLR1'
COD = 'UKR1' if SLUG == 'ukr-1' else 'WER1'
P = f'data/coleta/{SLUG}/pacote/'
pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
eds = [e['temporada'] for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]


def sid(t):
    if SLUG == 'ukr-1':
        return 1991 if t == '1992' else (None if t == '1992/93' else int(t[:4]))   # tm: saison 1992 = a primavera de 1992 de novo
    if t == '1992':
        return 1991
    if '/' in t:
        return None if t == '1994/95' else int(t[:4])
    if t == '1995':
        return 1994
    return int(t) - 1


TROCA = [('kh', 'h'), ('zh', 'z'), ('sh', 's'), ('ch', 'c'), ('ts', 'c'), ('yi', 'i'), ('iy', 'i'), ('y', 'i'), ('j', 'i'),
         ('ii', 'i'), ('g', 'h'), ('w', 'v'), ('ph', 'f'), ('e', 'e')]
SIG = {'fc', 'fk', 'sc', 'pfc', 'mfc', 'nk', 'fsc', 'sk', 'mfk', 'bfc'}
APELIDO = {  # TM -> forma que casa (só os que o nome não resolve)
    'zorya lugansk': 'zorya luhansk', 'dnipro dnipropetrovsk': 'dnipro', 'metalurg zaporizhya': 'metalurh zaporizhzhia',
    'illichivets mariupol': 'mariupol', 'metalurg mariupol': 'mariupol', 'cska kiev': 'arsenal kyiv', 'cska kyiv': 'arsenal kyiv',
    'cska-borysfen kyiv': 'arsenal kyiv', 'zakarpattya uzhgorod': 'hoverla uzhhorod', 'hoverla uzhgorod': 'hoverla uzhhorod',
    'polygraftekhnika oleksandriya': 'oleksandriya', 'stal dniprodzerzhynsk': 'stal kamianske', 'zirka kirovograd': 'zirka kropyvnytskyi',
    'prykarpattya ivano-frankivsk': 'spartak ivano-frankivsk', 'evis mykolaiv': 'mykolaiv', 'ska odessa': 'sc odesa',
    'mtz-ripo minsk': 'partizan minsk', 'mtz-ripa minsk': 'partizan minsk', 'mpkc mozyr': 'slavia mozyr', 'kim vitebsk': 'vitebsk',
    'dvina vitebsk': 'vitebsk', 'lokomotiv-96 vitebsk': 'vitebsk', 'shinnik bobruisk': 'belshina bobruisk',
    'dnepr-transmash mogilev': 'dnepr mogilev', 'energetik-bgu minsk': 'ska-1938 minsk', 'zvezda-bgu minsk': 'ska-1938 minsk',
    'rukh brest': 'football center brest', 'granit mikashevichi': 'mikashevichi', 'lokomotiv minsk': 'skvich minsk',
    'vedrich-97 rechitsa': 'rechitsa', 'vedrich rechitsa': 'rechitsa', 'dinamo brest': 'dynamo brest', 'traktor bobruisk': 'bobruisk',
    'fandok bobruisk': 'bobruisk', 'belarus minsk': 'dinamo-93 minsk', 'ml vitebsk': 'maxline vitebsk',
    'torpedo-ska minsk': 'torpedo minsk', 'torpedo-maz minsk': 'torpedo minsk', 'darida-tdzh-zhdanovichi': 'darida minsk raion',
    'zvezda-va-bgu minsk': 'ska-1938 minsk', 'torpedo zhodino': 'torpedo-belaz zhodino', 'belaz zhodino': 'torpedo-belaz zhodino',
    'shakhter soligorsk': 'shakhtyor soligorsk', 'fk mpkz mozyr': 'slavia mozyr', 'mpkz mozyr': 'slavia mozyr',
    'gomselmash gomel': 'gomel', 'obuvshchik lida': 'lida', 'stroitel stariye dorogi': 'starye dorogi',
    'rukh brest (- 2022)': 'football center brest', 'dnipro dnipropetrovsk (- 2020)': 'dnipro', 'skb vitebsk': 'lokomotiv vitebsk',
    'skb-lokomotiv vitebsk': 'lokomotiv vitebsk', 'goverla-zakarpattya uzhgorod': 'hoverla uzhhorod',
    'poligraftekhnika oleksandriya': 'oleksandriya',
}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r"[’'`\.]", '', s)
    s = APELIDO.get(s.strip(), s)
    toks = [t for t in re.split(r'[\s]+', s) if t and t not in SIG]
    s = ' '.join(toks)
    for a, b in TROCA:
        s = s.replace(a, b)
    return s


def casar(tmc, pkc):
    m = {}
    pares = sorted(((difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
                     + (0.5 if norm(a).split()[0] == norm(b).split()[0] else 0), a, b) for a in tmc for b in pkc), reverse=True)
    usa, usb = set(), set()
    for sc, a, b in pares:
        if a in usa or b in usb:
            continue
        m[a] = (b, sc)
        usa.add(a); usb.add(b)
    return m


def d(s):
    return date.fromisoformat(s) if s else None


out = []
tot = Counter()
difs_placar, difs_data, difs_mando, so_tm, so_pk, difs_data1 = [], [], [], [], [], []
for t in eds:
    s = sid(t)
    if s is None:
        out.append(f'{t}: sem página no transfermarkt'); continue
    try:
        tj = tm.ler(f'data/cache/revisao/{G}/tm_{COD}_{s}.html')
    except FileNotFoundError:
        out.append(f'{t}: sem cache'); continue
    pk = [j for j in pj if j['temporada'] == t]
    tmc = {x for j in tj for x in (j['m'], j['v'])}
    pkc = {x for j in pk for x in (j['mandante'], j['visitante'])}
    mp = casar(tmc, pkc)
    fracos = [(a, b, round(sc, 2)) for a, (b, sc) in mp.items() if sc < 1.0]
    if fracos:
        out.append(f'{t}: casamentos fracos {fracos}')
    porpar = defaultdict(list)
    for j in pk:
        porpar[(j['mandante'], j['visitante'])].append(j)
    usados = set()
    inv = defaultdict(list)
    for j in pk:
        inv[frozenset((j['mandante'], j['visitante']))].append(j)
    # casamento por par de clubes: se todos os jogos do par têm data nas duas fontes, pela ordem das datas (assim o
    # mando trocado nos dois jogos do par aparece); senão, pelo mando, e o que sobrar pela data
    tpar = defaultdict(list)
    for x in tj:
        if x['m'] in mp and x['v'] in mp:
            tpar[frozenset((mp[x['m']][0], mp[x['v']][0]))].append(x)
    pares_casados = []
    for par, xs in tpar.items():
        js = list(inv[par])
        if len(xs) == len(js) and all(x['data'] for x in xs) and all(j['data'] for j in js):
            pares_casados += list(zip(sorted(xs, key=lambda x: x['data']), sorted(js, key=lambda j: j['data'])))
            continue
        livres = js[:]
        resto = []
        for x in xs:
            m = mp[x['m']][0]
            c = [j for j in livres if j['mandante'] == m]
            if c:
                c.sort(key=lambda j: abs((d(j['data']) - d(x['data'])).days) if j['data'] and x['data'] else 9999)
                pares_casados.append((x, c[0])); livres.remove(c[0])
            else:
                resto.append(x)
        for x in resto:
            if livres:
                pares_casados.append((x, livres.pop(0)))
            else:
                so_tm.append((t, x))
    for x, j in pares_casados:
        m = mp[x['m']][0]
        mando = j['mandante'] != m
        usados.add(j['id'])
        tot['casados'] += 1
        gm, gv = (j['gols_mandante'], j['gols_visitante'])
        if mando:
            gm, gv = gv, gm
            difs_mando.append((t, j, x))
        pk_res = f'{gm}-{gv}' if gm != '' else (j['resultado_especial'] or 'sem placar')
        tm_res = f"{x['gm']}-{x['gv']}" if x['gm'] is not None else x['res']
        if pk_res != tm_res:
            difs_placar.append((t, j, x, pk_res, tm_res))
        else:
            tot['placar igual'] += 1
        if j['data'] and x['data']:
            dd = abs((d(j['data']) - d(x['data'])).days)
            tot[f'data dif {min(dd, 2)}'] += 1
            if dd > 1:
                difs_data.append((t, j, x, dd))
            elif dd == 1:
                difs_data1.append((t, j, x, dd))
        elif x['data']:
            tot['data só no tm'] += 1
    for j in pk:
        if j['id'] not in usados:
            so_pk.append((t, j))
print('resumo', dict(tot))
print('placar diferente', len(difs_placar), '| mando invertido', len(difs_mando), '| data com 2+ dias', len(difs_data),
      '| só no tm', len(so_tm), '| só no pacote', len(so_pk))
for l in out:
    print(l)
print('\n== placar diferente (pacote | tm)')
for t, j, x, a, b in difs_placar:
    print(t, j['data'], j['mandante'], 'x', j['visitante'], '| pacote', a, j['resultado_especial'], '| tm', b, x['data'], '| obs:', (j['observacao'] or '')[:120])
print('\n== mando invertido (pacote | tm)')
for t, j, x in difs_mando:
    print(t, j['data'], j['mandante'], j['gols_mandante'], '-', j['gols_visitante'], j['visitante'], '| tm', x['data'], x['m'], x['res'], x['v'])
print('\n== data diferente em 2 dias ou mais')
for t, j, x, dd in difs_data:
    print(t, j['mandante'], 'x', j['visitante'], '| pacote', j['data'], '| tm', x['data'], f'({dd} dias)', '| fonte', j['fonte'])
print('\n== só no tm')
for t, x in so_tm:
    print(t, x)
print('\n== só no pacote')
for t, j in so_pk:
    print(t, j['data'], j['mandante'], j['gols_mandante'], '-', j['gols_visitante'], j['visitante'], j['fase'], j['resultado_especial'])
