"""INVF (30/12/2026): baixa a fonte de cada linha escolhida do inventário da CAF e guarda só o texto (cache em data/cache/revisao/RC6/INVF)."""
import csv, sys, os, re, hashlib, html, time, urllib.request, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
C = r'C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\cache\revisao\RC6\INVF'
ordem, lista = sys.argv[1], sys.argv[2]   # lista: arquivo com ids
ids = [l.strip() for l in open(lista, encoding='utf-8') if l.strip()]
rows = {x['id']: x for x in csv.DictReader(open(ordem, encoding='utf-8'), delimiter=';')}
def texto(b):
    for enc in ('utf-8', 'cp1252', 'latin-1'):
        try: t = b.decode(enc); break
        except: pass
    t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    t = html.unescape(t)
    return re.sub(r'[ \t\r\f\v]+', ' ', re.sub(r'\n\s*\n+', '\n', t))
for i in ids:
    u = rows[i]['fonte']
    if not u: print(i, 'SEM FONTE'); continue
    f = os.path.join(C, hashlib.md5(u.encode()).hexdigest()[:12] + '.txt')
    if os.path.exists(f): continue
    try:
        req = urllib.request.Request(u if u.startswith('http') else 'https://' + u, headers={'User-Agent': 'Mozilla/5.0'})
        b = urllib.request.urlopen(req, timeout=40).read()
        open(f, 'w', encoding='utf-8').write(u + '\n' + texto(b))
        time.sleep(0.5)
    except Exception as e:
        print(i, u, 'ERRO', e)
