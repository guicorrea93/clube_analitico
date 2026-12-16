"""Revisão BOT1: lê as tabelas finais dos artigos de temporada da Wikipédia en (módulo Sports table) e fr
(Foot classement) do cache data/cache/revisao/BOT1/wiki_temporadas.json. tabelas() -> {(lingua, temporada): [linhas]}.
Uso (raiz): python -I revisao/BOT1/wiki_ler.py"""
import json, re

TPL = re.compile(r'\{\{[^{}]*\}\}')
LNK = re.compile(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]')


def sem_tpl(x):
    while TPL.search(x):
        x = TPL.sub('', x)
    return x


def limpa(s):
    s = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', s, flags=re.S)
    s = sem_tpl(s)
    s = LNK.sub(r'\1', s)
    return re.sub(r"'{2,3}|\(.*?\)", '', s).strip()


def sports(t):
    i = t.lower().find('sports table')
    if i < 0:
        return None
    b = t[i:]
    k = b.find('\n}}')
    if k > 0:
        b = b[:k]
    ordem = re.search(r'\|\s*team_order\s*=\s*([^|}\n]+)', b)
    if ordem:
        codes = [c.strip() for c in ordem.group(1).split(',') if c.strip()]
    else:
        codes = [c for _, c in sorted((int(n), c) for n, c in re.findall(r'\|\s*team(\d+)\s*=\s*([A-Za-z0-9_]+)', b))]
    out = []
    for p, c in enumerate(codes, 1):
        def g(k):
            m = re.search(r'\|\s*' + k + '_' + c + r'\s*=\s*(-?\d+)', b)
            return int(m.group(1)) if m else 0
        nm = re.search(r'\|\s*name_' + c + r'\s*=\s*(\[\[[^\]]+\]\]|[^|\n]+)', b)
        nome = limpa(nm.group(1)) if nm else c
        w, d, l, gf, ga = g('win'), g('draw'), g('loss'), g('gf'), g('ga')
        aj = g('adjust_points') + g('startpts')
        st = re.search(r'\|\s*status_' + c + r'\s*=\s*([A-Z,]*)', b)
        out.append(dict(pos=p, nome=nome, j=w + d + l, v=w, e=d, d=l, gp=gf, gc=ga, pts=3 * w + d + aj, aj=aj,
                        status=st.group(1) if st else ''))
    return out or None


def foot(t):
    """Só a 1ª tabela (o artigo pode ter outras: grupos da D2, repescagem)."""
    out = []
    dentro = False
    for l in t.split('\n'):
        l = l.strip()
        if l.startswith('{{Foot classement début') or l.startswith('{{Foot classement debut'):
            if out:
                break
            dentro = True
            continue
        if l.startswith('{{Foot classement fin'):
            if out:
                break
        if not re.match(r'\{\{Foot classement\s*\|', l):
            continue
        x = l[l.find('|') + 1:]
        x = x[:x.rfind('}}')]
        x = sem_tpl(x)
        x = re.sub(r'<sup>.*?</sup>|<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', x)
        x = LNK.sub(r'\1', x)
        p = [c.strip() for c in x.split('|')]
        p = [c for c in p if c != '']
        try:
            pos = int(p[0])
            nome = p[1]
            pts, j, v, e, d, gp, gc = map(int, p[2:9])
        except (ValueError, IndexError):
            print('linha fr não lida:', l[:120])
            continue
        nome = re.sub(r"'{2,3}|\(.*?\)", '', nome).strip()
        out.append(dict(pos=pos, nome=nome, j=j, v=v, e=e, d=d, gp=gp, gc=gc, pts=pts, aj=pts - 3 * v - e, status=''))
    return out or None


def temporada(titulo):
    m = re.search(r'(\d{4})[–-](\d{2,4})', titulo)
    if m:
        return f'{m.group(1)}/{m.group(2)[-2:]}'
    return re.search(r'(\d{4})', titulo).group(1)


def tabelas():
    P = json.load(open('data/cache/revisao/BOT1/wiki_temporadas.json', encoding='utf-8'))
    out = {}
    for tit, t in P.items():
        lingua = 'fr' if tit.startswith('Championnat') else 'en'
        tab = sports(t) if lingua == 'en' else foot(t)
        if tab:
            out[(lingua, temporada(tit))] = tab
    return out


if __name__ == '__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    for k, v in sorted(tabelas().items(), key=lambda x: (x[0][1], x[0][0])):
        print(k, len(v), v[0]['nome'], v[0]['pts'], '|', v[1]['nome'], v[1]['pts'], '| último', v[-1]['nome'])
