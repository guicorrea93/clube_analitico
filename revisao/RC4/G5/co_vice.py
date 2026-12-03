# CO-001: compara vice do pacote e do site com a coluna Runners Up da colchamp (RSSSF)
import re, unicodedata
from base import *
t = open(os.path.join(RAIZ, 'data/coleta/col-1/rsssf/colchamp.html'), encoding='latin-1').read()
t = re.sub(r'<[^>]+>', '', t)
def norm(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    for a, b in [('d. independiente', 'independiente'), ('atletico junior', 'junior de barranquilla'), ('atletico quindio', 'deportes quindio'),
                 ('boca juniors (cali)', 'boca juniors de cali'), ('cd la equidad', 'internacional de bogota')]:
        s = s.replace(a, b)
    return re.sub(r'[^a-z]', '', s)
fonte = {}; ano = None
for l in t.split('\n'):
    if re.match(r'1989\s+championship not awarded', l.strip()): fonte['1989'] = ('', ''); continue
    m = re.match(r'(\d{4}(?:/\d\d)?|\s{5})\s?(Ap|Fi|Cl)?\s+(\S.+?)\s{2,}(\S.+?)\s*$', l)
    if not m: continue
    if m.group(1).strip(): ano = m.group(1)
    if not ano: continue
    k = ano + {'Ap': ' Apertura', 'Fi': ' Finalización', 'Cl': ' Finalización'}.get(m.group(2), '')
    fonte[k] = (m.group(3).strip(), m.group(4).strip())
eds = pac('col-1', 'edicoes'); d = site('col-1')
sv = {str(x['ano']) + (' ' + x['comp'] if x['comp'] else ''): x for x in d['ED']}
ok = 0; bad = []
for e in eds:
    t_ = e['temporada']; f = fonte.get(t_)
    if f is None: bad.append((t_, 'sem linha', e['vice'])); continue
    sv_v = sv.get(t_, {}).get('vice')
    if norm(f[1]) == norm(e['vice'] or '') and (sv_v or '') == (e['vice'] or ''): ok += 1
    else: bad.append((t_, 'fonte', f[1], 'pacote', e['vice'], 'site', sv_v))
print('ok', ok, 'de', len(eds)); [print(' ', b) for b in bad]
