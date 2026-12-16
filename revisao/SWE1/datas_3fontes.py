"""Revisão SWE1: jogos em que a data do pacote (ogol) e a do transfermarkt diferem em mais de 1 dia (1998-2026), com a
RSSSF (página da temporada; cabeçalho da rodada "[Apr 4,5]"/"[Apr 26-28]" e data própria do jogo adiado "[Jun 12]")
como 3ª opinião. Uso (raiz): python -I revisao/SWE1/datas_3fontes.py  (lê revisao/SWE1/comparar_tm.txt)"""
import re, html, sys, unicodedata
from datetime import date, timedelta
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
MESES = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if not unicodedata.combining(c))


def pag(ano):
    n = f'zwed{str(ano)[2:]}' if ano < 2010 else f'zwed{ano}'
    t = open(f'data/coleta/swe-1/rsssf/{n}.html', encoding='latin-1').read()
    try:
        t = t.encode('latin-1').decode('utf-8')
    except Exception:
        pass
    return html.unescape(re.sub(r'<[^>]+>', '', t)), f'https://www.rsssf.org/tablesz/{n}.html'


def datas(ano, txt):
    """lista de (casa, fora, gm, gv, {datas possíveis})"""
    out, cur = [], set()
    for l in txt.split('\n'):
        mh = re.search(r'\[([A-Z][a-z]{2})\w*\.? (\d+)(?:\s*[,-]\s*(\d+))?(?:\s*[,-]\s*(\d+))?\]', l)
        jogo = re.match(r'^\s*(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*)?$', l)
        if mh and not jogo:
            mes = MESES.get(mh.group(1))
            if mes:
                d1 = int(mh.group(2)); ds = [d1] + [int(x) for x in mh.groups()[2:] if x]
                if '-' in mh.group(0) and len(ds) == 2:
                    ds = list(range(ds[0], ds[1] + 1))
                cur = set()
                for d in ds:
                    try: cur.add(date(ano, mes, d).isoformat())
                    except ValueError: pass
            continue
        if jogo:
            c, gm, gv, f, resto = jogo.groups()
            ds = set(cur)
            if resto:
                mj = re.search(r'\[([A-Z][a-z]{2})\w*\.? (\d+)\]', resto)
                if mj and mj.group(1) in MESES:
                    try: ds = {date(ano, MESES[mj.group(1)], int(mj.group(2))).isoformat()}
                    except ValueError: pass
            out.append((norm(c.strip()), norm(f.strip()), int(gm), int(gv), ds))
    return out


def casa(nome_rs, nome_pk):
    a = norm(nome_pk)
    toks = [t for t in re.split(r'[ .]+', nome_rs) if t and t not in ('if', 'ifk', 'ff', 'bk', 'is', 'ik', 'fk', 'sk')]
    return toks and all(t in a for t in toks)


cache = {}
cnt = Counter()
for l in open('revisao/SWE1/comparar_tm.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 3 or p[1] != 'DATA':
        continue
    t = p[0]
    if '/' in t or int(t) < 1998:
        continue
    m = re.match(r'(\d{4}-\d\d-\d\d) (.+?) (\d+)-(\d+) (.+?) \| tm (\d{4}-\d\d-\d\d) \(([+-]\d+) d\)', p[2])
    if not m:
        continue
    dpk, mand, gm, gv, vis, dtm, dif = m.groups()
    ano = int(t)
    if ano not in cache:
        txt, url = pag(ano)
        cache[ano] = (datas(ano, txt), url)
    js, url = cache[ano]
    c = [x for x in js if (x[2], x[3]) == (int(gm), int(gv)) and casa(x[0], mand) and casa(x[1], vis)]
    if len(c) != 1:
        veredito = f'RSSSF: {len(c)} jogos casados'
    else:
        ds = c[0][4]
        a, b = dpk in ds, dtm in ds
        veredito = ('RSSSF = pacote' if a and not b else 'RSSSF = transfermarkt' if b and not a else
                    'RSSSF dá as duas' if a and b else f'RSSSF dá outra: {sorted(ds)}')
    cnt[veredito.split(':')[0]] += 1
    print(f'{t}\t{dpk} {mand} {gm}-{gv} {vis}\ttm {dtm} ({dif} d)\t{veredito}\t{url}')
print(cnt, file=sys.stderr)
