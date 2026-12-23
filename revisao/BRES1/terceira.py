"""Para cada placar ou data que difere entre o pacote e a Bola n@ Área (bola_comparar.txt), procura o mesmo jogo no
Futebol Nacional (fn_jogos.json, quando a edição foi baixada) e diz com quem ele concorda.
Uso (raiz): python -I revisao/BRES1/terceira.py <slug> <bola_comparar.txt>"""
import datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import ch, PREF, RAIZ

SLUG, ARQ = sys.argv[1], sys.argv[2]
fn = json.load(open(os.path.join(RAIZ, 'revisao', PREF[SLUG], 'fn_jogos.json'), encoding='utf-8'))[SLUG]


def iso(d):
    return '%s-%s-%s' % (d[6:10], d[3:5], d[:2]) if d and re.match(r'\d\d/\d\d/\d{4}', d) else d


def perto(a, b, n=3):
    try:
        return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days) <= n
    except (ValueError, TypeError):
        return False


def parecido(a, b):
    a, b = ch(a)[:6], ch(b)[:6]
    return a and b and (a in b or b in a)


for linha in open(ARQ, encoding='utf-8'):
    c = linha.rstrip('\n').split('\t')
    if len(c) < 3 or c[1] not in ('PLACAR', 'DATA'):
        continue
    m = re.search(r'\| pacote (\S+) (.*?) (\d*) x (\d*) (.*?) \[', c[2])
    if not m:
        continue
    d, mand, gm, gv, vis = m.groups()
    ano = c[0]
    achou = []
    for j in fn.get(ano, {}).get('jogos', []):
        if perto(iso(j['data']), d) and ((parecido(j['mandante'], mand) and parecido(j['visitante'], vis)) or
                                         (parecido(j['mandante'], vis) and parecido(j['visitante'], mand))):
            achou.append('%s %s %s %s' % (iso(j['data']), j['mandante'], j['placar'], j['visitante']))
    print('%s\t%s\t%s\tFN: %s' % (ano, c[1], c[2][:200], ' / '.join(achou) if achou else ('(sem a edição)' if ano not in fn else '(não achado)')))
