"""Campeão e vice de cada edição em 4 fontes: pacote, Wikipédia en (lista), Futebol Nacional (resumo) e Bola n@ Área
(campeões ano a ano, só AL e PA). Marca os anos em que o pacote diverge. Grava revisao/BRC/podio_fontes.json.
Uso: python -I revisao/BRC/podio_fontes.py"""
import json, re, sys, os, glob, html, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote, RAIZ

CACHE = os.path.join(RAIZ, 'data', 'cache', 'revisao', 'BRC')
UF = {'bra-al-1': ('AL', 'Alagoano'), 'bra-pa-1': ('PA', 'Paraense'), 'bra-mt-1': ('MT', 'Mato-Grossense'),
      'bra-am-1': ('AM', 'Amazonense')}
fn = json.load(open(os.path.join(os.path.dirname(__file__), 'fn_resumo.json'), encoding='utf-8'))


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'-(al|pa|mt|am|ms)\b', '', s)
    s = re.sub(r'\(.*?\)|\[.*?\]', '', s)
    s = re.sub(r'[^a-z0-9]', '', s)
    for a, b in [('uniaosportiva', 'uniaoesportiva'), ('tunalusocomercial', 'tunaluso'), ('lusobrasileiro', 'tunaluso'),
                 ('ceovoperario', 'operariovg'), ('operariovarzeagrandense', 'operariovg'), ('palmeiras', 'matogrossoec'),
                 ('atleticomatogrossense', 'atletico'), ('cliper', 'clipper'), ('luzofootballclub', 'luso'),
                 ('paulistanoec', 'paulistano'), ('sportclubdopara', 'sportclubdopara'), ('clubedoremo', 'remo'),
                 ('brazilsport', 'brasil'), ('brasilsport', 'brasil')]:
        s = s.replace(a, b)
    return s


def wiki_en(nome):
    f = glob.glob(os.path.join(CACHE, 'en.wikipedia*Campeonato_' + nome + '_*'))[0]
    t = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    out = {}
    for row in t.split('|-'):
        cel = [c.strip() for c in re.split(r'\n\|', '\n' + row.strip()) if c.strip()]
        if not cel:
            continue
        m = re.match(r"'*(\d{4})", re.sub(r'<ref.*?(</ref>|/>)', '', cel[0]))
        if not m or len(cel) < 2:
            continue
        def txt(c):
            c = re.sub(r'<ref.*?(</ref>|/>)', '', c, flags=re.S)
            c = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c)
            c = re.sub(r'\{\{[^}]*\}\}', '', c)
            return re.sub(r"\(\d+\)|'''?|colspan=\d+ \|", '', c).strip()
        out[m[1]] = (txt(cel[1]), txt(cel[2]) if len(cel) > 2 else '')
    return out


def bola(uf):
    fs = glob.glob(os.path.join(CACHE, '*estaduais_%s_ranking*' % uf.lower()))
    if not fs:
        return {}
    t = open(fs[0], encoding='cp1252', errors='replace').read()
    out = {}
    for tr in re.split(r'<tr', t):
        tds = [html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))).strip() for x in re.split(r'<td', tr)[1:]]
        tds = [re.sub(r'^[^>]*>', '', x).strip() for x in tds]
        tds = [x for x in tds if x]
        if len(tds) >= 3 and re.fullmatch(r'\d{4}', tds[0]):
            out[tds[0]] = (tds[1], tds[2])
    return out


if __name__ == '__main__':
    res = {}
    for slug, (uf, nome) in UF.items():
        ed = {e['temporada']: e for e in pacote(slug, 'edicoes.csv')}
        en = wiki_en(nome)
        f = {r['temporada']: (r['campeao'], r['vice']) for r in fn if r['uf'] == uf and r['competicao'].startswith('Campeonato')}
        bo = bola(uf)
        print('==', slug, 'en', len(en), 'FN', len(f), 'Bola', len(bo))
        linhas = []
        for t, e in ed.items():
            fontes = {'en': en.get(t), 'fn': f.get(t), 'bola': bo.get(t)}
            vs = {k: v[1] for k, v in fontes.items() if v and v[1] and not re.fullmatch(r'[-?\s]*|N.O .*', v[1])}
            cs = {k: v[0] for k, v in fontes.items() if v and v[0] and not re.fullmatch(r'[-?\s]*', v[0])}
            dif_v = [k for k, v in vs.items() if ch(v) != ch(e['vice'])]
            dif_c = [k for k, v in cs.items() if ch(v) != ch(e['campeao']) and ch(v) != ch(e['co_campeao'])]
            if dif_v or dif_c:
                linhas.append((t, e['campeao'], e['vice'], e['co_campeao'], cs, vs, dif_c, dif_v))
                print('  %s pacote %s | %s%s  camp:%s  vice:%s' % (t, e['campeao'], e['vice'], ' co ' + e['co_campeao'] if e['co_campeao'] else '',
                      {k: cs[k] for k in dif_c}, vs))
        res[slug] = linhas
    json.dump(res, open(os.path.join(os.path.dirname(__file__), 'podio_fontes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
