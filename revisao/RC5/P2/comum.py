"""Funções comuns da reconferência P2 (só leitura)."""
import json, re, sqlite3, sys, os

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
sys.stdout.reconfigure(encoding='utf-8')


def banco():
    return sqlite3.connect('file:' + os.path.join(RAIZ, 'db', 'futebol.db').replace('\\', '/') + '?mode=ro', uri=True)


_cache = {}


def dados(slug):
    if slug not in _cache:
        s = open(os.path.join(RAIZ, 'painel', 'dados', slug + '.js'), encoding='utf-8').read()
        i = s.index('=')
        _cache[slug] = json.loads(s[i + 1:].strip().rstrip(';'))
    return _cache[slug]


_esc = None


def escudos():
    global _esc
    if _esc is None:
        h = open(os.path.join(RAIZ, 'painel', 'index.html'), encoding='utf-8').read()
        m = re.search(r'const ESCUDOS = (\{.*?\});\n', h)
        _esc = json.loads(m.group(1))
    return _esc


def clubes_painel(slug):
    d = dados(slug)
    return sorted(d['PART'].keys())


def sem_escudo(slug):
    E = escudos()
    cl = clubes_painel(slug)
    return cl, [c for c in cl if c not in E]


def eds(slug, ano=None, t=None):
    d = dados(slug)
    out = []
    for e in d['EDS']:
        if ano is not None and e.get('ano') != ano:
            continue
        if t is not None and e.get('t') != t and e.get('id') != t:
            continue
        out.append(e)
    return out


def ed(slug):
    return dados(slug)['ED']
