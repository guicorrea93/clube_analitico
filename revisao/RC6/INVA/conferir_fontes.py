"""INVA (revisão RC6, 30/12/2026): baixa a fonte de cada linha AFC (camadas 1-4 e uma amostra do resto)
do ordem-de-importancia.csv e tira da infobox da Wikipédia os campos founded/folded/levels/teams, para comparar
com inicio/fim/divisao do inventário. Uso: python conferir_fontes.py <ordem.csv> <comp.csv> <saida.csv> [camada_max] [ids_extra...]
Cache: data/cache/revisao/RC6/INVA/."""
import csv, sys, os, re, hashlib, urllib.request, urllib.parse, time
sys.stdout.reconfigure(encoding='utf-8')
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CACHE = os.path.join(P, 'data', 'cache', 'revisao', 'RC6', 'INVA')
os.makedirs(CACHE, exist_ok=True)
UA = 'ClubeAnaliticoRevisao/1.0 (revisao inventario)'

def baixar(url):
    m = re.match(r'https?://([a-z\-]+)\.wikipedia\.org/wiki/(.+)$', url)
    if m:
        t = urllib.parse.unquote(m.group(2)).split('#')[0]
        url2 = f'https://{m.group(1)}.wikipedia.org/w/index.php?title={urllib.parse.quote(t)}&action=raw'
    else:
        url2 = url
    f = os.path.join(CACHE, hashlib.md5(url2.encode()).hexdigest() + '.txt')
    if os.path.exists(f):
        return open(f, encoding='utf-8', errors='replace').read(), bool(m)
    try:
        req = urllib.request.Request(url2, headers={'User-Agent': UA})
        raw = urllib.request.urlopen(req, timeout=30).read()
        txt = raw.decode('utf-8', errors='replace')
        if not m and 'charset=windows-1252' in txt.lower() or (not m and '\ufffd' in txt):
            txt = raw.decode('latin-1', errors='replace')
    except Exception as e:
        txt = f'ERRO {e}'
    open(f, 'w', encoding='utf-8').write(txt)
    time.sleep(0.3)
    return txt, bool(m)

def campo(txt, nome):
    m = re.search(r'\|\s*' + nome + r'\s*=\s*([^\n]*)', txt)
    if not m: return ''
    v = m.group(1)
    v = re.sub(r'<ref[^>]*/>|<ref.*?</ref>', '', v)
    v = re.sub(r'\{\{[^{}]*?\|(\d{4})[^{}]*\}\}', r'\1', v)
    v = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', v)
    return v.strip()[:80]

ordem, comp, saida = sys.argv[1], sys.argv[2], sys.argv[3]
cmax = int(sys.argv[4]) if len(sys.argv) > 4 else 4
extra = set(sys.argv[5:])
C = {x['id']: x for x in csv.DictReader(open(comp, encoding='utf-8'), delimiter=';')}
out = []
for o in csv.DictReader(open(ordem, encoding='utf-8'), delimiter=';'):
    if o['conf'] != 'AFC': continue
    if int(o['camada']) > cmax and o['id'] not in extra: continue
    x = C[o['id']]
    txt, wiki = baixar(x['fonte'])
    r = {'pos': o['pos_conf'], 'camada': o['camada'], 'id': x['id'], 'inicio': x['inicio'], 'fim': x['fim'],
         'divisao': x['divisao'], 'situacao': x['situacao'], 'fonte': x['fonte']}
    if txt.startswith('ERRO'):
        r['estado'] = txt[:80]
    elif wiki:
        if txt.lstrip().upper().startswith('#REDIRECT'):
            r['estado'] = 'redirect ' + txt[:80].strip()
        else:
            r['estado'] = 'ok'
        r['founded'] = campo(txt, 'founded'); r['folded'] = campo(txt, 'folded')
        r['levels'] = campo(txt, 'levels') or campo(txt, 'level'); r['teams'] = campo(txt, 'teams')
    else:
        tt = re.search(r'<title>(.*?)</title>', txt, re.S | re.I)
        r['estado'] = 'ok html: ' + (tt.group(1).strip()[:60] if tt else '')
        anos = re.findall(r'\b(1[89]\d\d|20[0-2]\d)\b', re.sub('<[^>]+>', ' ', txt))
        r['founded'] = (min(anos) + '..' + max(anos)) if anos else ''
    out.append(r)
cols = ['pos', 'camada', 'id', 'inicio', 'fim', 'divisao', 'situacao', 'estado', 'founded', 'folded', 'levels', 'teams', 'fonte']
w = csv.DictWriter(open(saida, 'w', encoding='utf-8', newline=''), cols, delimiter=';', extrasaction='ignore')
w.writeheader(); w.writerows(out)
print(len(out), 'linhas')
