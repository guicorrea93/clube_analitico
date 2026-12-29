"""RC6 BR15 (cópia do BR8): jogos do pacote atual em que o Futebol Nacional e a Bola n@ Área concordam entre si e diferem do pacote
(data ou placar). Usa os json da 1ª revisão (revisao/BRES1, BRTO1, BRAP1). Só leitura.
Uso (raiz): python -I revisao/RC6/BR15/fn_bola.py bra-es-1 [anos...]"""
import datetime, json, os, re, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'revisao', 'BRES1'))
from comum import ch, PREF, pacote  # noqa: E402

slug = sys.argv[1]
anos = set(sys.argv[2:])
pref = PREF[slug]
bola = json.load(open(os.path.join(RAIZ, 'revisao', pref, 'bola_jogos.json'), encoding='utf-8'))[slug]
fn = json.load(open(os.path.join(RAIZ, 'revisao', pref, 'fn_jogos.json'), encoding='utf-8'))[slug]


def iso(d):
    return '%s-%s-%s' % (d[6:10], d[3:5], d[:2]) if d and re.match(r'\d\d/\d\d/\d{4}', d) else d


def dias(a, b):
    try:
        return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days)
    except (ValueError, TypeError):
        return 999


def par(a, b):
    a, b = ch(a)[:6], ch(b)[:6]
    return bool(a and b and (a in b or b in a))


def placar(s):
    m = re.match(r'\s*(\d+)\s*[x-]\s*(\d+)', s or '')
    return (m.group(1), m.group(2)) if m else None


def acha(lista, p, n=4):
    out = []
    for j in lista:
        if dias(iso(j['data']), p['data']) <= n:
            if par(j['mandante'], p['mandante']) and par(j['visitante'], p['visitante']):
                out.append((j, False))
            elif par(j['mandante'], p['visitante']) and par(j['visitante'], p['mandante']):
                out.append((j, True))
    return out


for p in pacote(slug, 'partidas.csv'):
    t = p['temporada']
    if anos and t not in anos:
        continue
    if not p['data']:
        continue
    b = acha(bola.get(t, {}).get('jogos', []), p)
    f = acha(fn.get(t, {}).get('jogos', []), p)
    if not b or not f:
        continue
    (jb, ib), (jf, if_) = b[0], f[0]
    db, df = iso(jb['data']), iso(jf['data'])
    pb, pf = placar(jb['placar']), placar(jf['placar'])
    if pb and ib: pb = pb[::-1]
    if pf and if_: pf = pf[::-1]
    pp = (p['gols_mandante'], p['gols_visitante'])
    if db == df and db != p['data']:
        print(f"DATA\t{t}\t{p['data']} {p['mandante']} {pp[0]}-{pp[1]} {p['visitante']} [{p['fase']}]\tFN=Bola {db}")
    if pb and pf and pb == pf and pb != pp:
        print(f"PLACAR\t{t}\t{p['data']} {p['mandante']} {pp[0]}-{pp[1]} {p['visitante']} [{p['fase']}]\tFN=Bola {pb[0]}-{pb[1]}")
