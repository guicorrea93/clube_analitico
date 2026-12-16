"""Revisão SWE1: classificação, rebaixados (Nedflyttade) e artilheiro (Bästa målgörare) do pacote x Wikipédia sueca
"Fotbollsallsvenskan <temporada>" (a coleta usou a en e a RSSSF). 1991 e 1992: a Mästerskapsserien (6 primeiros) e a
grundserie (7º a 10º). Uso (raiz): python -I revisao/SWE1/comparar_svwiki.py > revisao/SWE1/comparar_svwiki.txt"""
import csv, io, json, os, re, sys, unicodedata
from collections import defaultdict, Counter
import pandas as pd
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/SWE1/'
P = 'data/coleta/swe-1/pacote/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
eds = [e for e in ler('edicoes.csv') if int(e['ano_inicio']) >= 1924 and e['nome_oficial'] != 'Svenska Mästerskapet']
cf = defaultdict(list)
for r in ler('classificacao_final.csv'):
    cf[r['temporada']].append(r)
art = defaultdict(list)
for r in ler('artilheiros.csv'):
    art[r['temporada']].append(r)
clubes = [r['clube'] for r in ler('clubes.csv')]


def norm(s):
    s = unicodedata.normalize('NFKD', str(s).lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', s)


ALIAS = {'gais': 'GAIS', 'halsingborgsif': 'Helsingborgs IF', 'aik': 'AIK', 'hacken': 'BK Häcken', 'bkhacken': 'BK Häcken',
         'ifksundsvall': 'IFK Sundsvall', 'ljungskilesk': 'Ljungskile SK', 'ludvikaffi': 'Ludvika FfI', 'ifbrommapojkarna': 'IF Brommapojkarna'}
NC = {norm(c): c for c in clubes}


def clube(s):
    s = re.sub(r'\s*\((RM|M|U|N|SM|CM|C|UM)\)\s*$', '', str(s)).strip()
    s = re.sub(r'\[.*?\]', '', s).strip()
    n = norm(s)
    return ALIAS.get(n) or NC.get(n) or s


def pagina(t):
    tt = t.replace('/', '-')
    tt = f'{t[:4]}-{int(t[:4]) + 1}' if '/' in t else t
    f = f'{C}svwiki_page_{tt}.html'
    if os.path.exists(f):
        return open(f, encoding='utf-8').read(), f'https://sv.wikipedia.org/wiki/Fotbollsallsvenskan_{tt.replace("-", "/")}'
    f = f'{C}svwiki_html_{tt}.json'
    return json.load(open(f, encoding='utf-8'))['parse']['text']['*'], f'https://sv.wikipedia.org/wiki/Fotbollsallsvenskan_{tt.replace("-", "/")}'


def num(x):
    x = str(x).replace('−', '-').replace('−', '-')
    m = re.match(r'-?\d+', x)
    return int(m.group(0)) if m else None


tot = Counter()
for e in eds:
    t = e['temporada']
    h, url = pagina(t)
    h = re.sub(r'(colspan|rowspan)="(\d+)[^"]*"', r'=""', h)
    ts = pd.read_html(io.StringIO(h))
    tabs = [x for x in ts if {'Lag', 'S', 'V', 'O', 'F', 'P'} <= {str(c) for c in x.columns}]
    if not tabs:
        print(f'{t}\tSEM TABELA\t{url}'); continue
    if t in ('1991', '1992'):
        ms = tabs[1]; gs = tabs[0]
        linhas = [r for _, r in ms.iterrows()] + [r for _, r in gs.iterrows()][6:]
    else:
        linhas = [r for _, r in tabs[0].iterrows()]
    pk = sorted(cf[t], key=lambda r: int(r['posicao']))
    tot['temporadas'] += 1
    difs = []
    for i, r in enumerate(linhas):
        c = clube(r['Lag'])
        sv = [num(r['S']), num(r['V']), num(r['O']), num(r['F']), num(r['GM']), num(r['IM']), num(r['P'])]
        if i >= len(pk):
            difs.append(f'{i+1}º sv {c} fora do pacote'); continue
        p = pk[i]
        pv = [int(p[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]
        if c != p['clube']:
            difs.append(f"{i+1}º sv {c} {sv} x pacote {p['clube']} {pv}")
        elif sv != pv:
            difs.append(f"{i+1}º {c}: sv {sv} x pacote {pv}")
    if len(linhas) != len(pk):
        difs.append(f'clubes: sv {len(linhas)} x pacote {len(pk)}')
    if difs:
        tot['com diferença'] += 1
        ordem = any(' x pacote ' in d and 'sv ' in d.split(':')[0] for d in difs if d.split('º ')[1].startswith('sv'))
        print(f'{t}\tTABELA\t' + ' | '.join(difs) + f'\t{url}')
    else:
        tot['iguais'] += 1
    # rebaixados
    info = ts[0] if ts[0].shape[1] == 2 else None
    ned = None
    for x in ts[:2]:
        if x.shape[1] == 2:
            for _, r in x.iterrows():
                if str(r[0]).strip().lower().startswith('nedflyttade'):
                    ned = str(r[1])
                if str(r[0]).strip().lower().startswith('bästa målgörare') or str(r[0]).strip().lower().startswith('skyttekung'):
                    bm = str(r[1])
                    a = '; '.join(f"{x_['jogador']} {x_['gols']}" for x_ in art[t])
                    gols_sv = re.findall(r'\((\d+) mål', bm)
                    gol_pk = {x_['gols'] for x_ in art[t]}
                    if not art[t] or (gols_sv and gols_sv[0] not in gol_pk):
                        print(f'{t}\tARTILHEIRO\tsv: {bm[:120]} | pacote: {a or "—"}\t{url}')
            break
    reb_pk = {r['clube'] for r in pk if r['situacao'] == 'rebaixado'}
    if ned is not None:
        txt = norm(ned)
        sv_reb = {c for c in clubes if norm(c) in txt} | {ALIAS[a] for a in ALIAS if a in txt}
        # nomes curtos ("Gais", "AIK")
        falta = {c for c in reb_pk if norm(c) not in txt and not (c == 'GAIS' and 'gais' in txt) and not (c == 'Helsingborgs IF' and 'halsingborgsif' in txt)}
        if falta:
            print(f'{t}\tREBAIXADO\tpacote {sorted(reb_pk)} | sv Nedflyttade: {ned[:150]}\t{url}')
        tot['rebaixados conferidos'] += len(reb_pk)
    else:
        if reb_pk:
            print(f'{t}\tREBAIXADO (sv sem Nedflyttade)\tpacote {sorted(reb_pk)}\t{url}')
print(tot, file=sys.stderr)
