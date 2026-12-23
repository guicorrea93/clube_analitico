"""Revisão BRPI1/BRAC1 (23/12/2026): campeão e vice do pacote contra fontes que a coleta não usou como base
(Bola na Área, Campeões do Futebol) e contra a Wikipédia pt (que a coleta usou como 3ª lista). Só leitura.
Uso (raiz): python -I revisao/BRPI1/podio_fontes.py bra-pi-1|bra-ac-1"""
import csv, html, json, re, sys, unicodedata
from glob import glob
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
P = 'BRPI1' if SLUG == 'bra-pi-1' else 'BRAC1'
C = f'data/cache/revisao/{P}/'


def k(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\(.*?\)|-pi$|-ac$|\binvicto\b', '', s)
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    s = re.sub(r'\b(ec|sc|fc|ac|aa|ad|se|esporte|clube|club|sport|atletico|athletico|futebol|associacao|desportiva|e)\b', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    AL = {'piaui': 'piaui', 'parnaiba': 'parnahyba', 'cori sabba': 'corisabba', 'quatro de julho': '4 de julho',
          'acreano': 'atletico', '': '', 'senador guiomard': 'adesg', 'galvez': 'galvez', 'humaita': 'humaita',
          'placido de castro': 'placido de castro', 'placido': 'placido de castro', 'vasco gama': 'vasco da gama',
          'vasco': 'vasco da gama', 'gremio sampaio': 'gremio sampaio', 'gremio atl sampaio': 'gremio sampaio',
          'nauas': 'nauas', 'paysandu': 'paysandu', 'teresinense': 'teresinense', 'sao francisco': 'sao francisco'}
    return AL.get(s, s)


def texto(t, enc):
    t = open(t, 'rb').read().decode(enc, errors='replace')
    t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)
    t = re.sub(r'(?i)</t[dh]>', ' | ', t)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return [re.sub(r'\s+', ' ', x).strip() for x in t.split('|')]


def triplas(tok, n, ini=None):
    """procura 'ano | campeão | vice' (n = células por linha a partir do ano)."""
    out = {}
    for i, x in enumerate(tok):
        m = re.fullmatch(r'(\d{4})( \((\d)\))?( \(\*\))?', x)
        if m and i + 2 < len(tok) and 1916 <= int(m[1]) <= 2026:
            y = m[1] + ({'1': ' Territorial', '2': ' Estadual'}.get(m[3], '') if m[3] else '')
            if y not in out:
                out[y] = (tok[i + 1], tok[i + 2])
    return out


def wiki():
    f = glob(C + 'pt.wikipedia.org_*Campeonato_' + ('Piauiense' if P == 'BRPI1' else 'Acriano') + '*')[0]
    w = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    w = re.sub(r'(?s)<ref[^>/]*/>|<ref.*?</ref>', '', w)
    out = {}
    for row in re.split(r'\n\|-[^\n]*', w):
        cel = [c.strip() for c in re.findall(r'(?m)^\|(?!-|\})(.*)$', row)]
        cel = [re.sub(r'^(align|rowspan|colspan|style|bgcolor)[^|]*\|', '', c).strip() for c in cel]
        for i, c in enumerate(cel):
            m = re.fullmatch(r"(?:'''|\[\[[^|\]]*\|)?(\d{4})(?:''')?(?:\]\])?(<br ?/?>(Território|Estado))?", c)
            if m and i + 3 < len(cel):
                def lim(x):
                    x = re.sub(r'\[\[(?:Imagem|Ficheiro|File):[^\]]*\]\]', '', x)
                    x = re.sub(r'\{\{Futebol ([^}|]*)[^}]*\}\}', r'\1', x)
                    x = re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]', r'\1', x)
                    x = re.sub(r'\[\[([^\]]*)\]\]', r'\1', x)
                    x = re.sub(r"<small>.*?</small>|'''|''|\(\d+\)", '', x)
                    x = re.sub(r'<br ?/?>', ' / ', x)
                    return re.sub(r'\s+', ' ', x).strip(' /')
                y = m[1] + {'Território': ' Territorial', 'Estado': ' Estadual'}.get(m[3] or '', '')
                if P == 'BRPI1':
                    out.setdefault(y, (lim(cel[i + 1]), lim(cel[i + 3])))
                else:
                    out.setdefault(y, (lim(cel[i + 1]), lim(cel[i + 3])))
                break
    return out


def main():
    eds = {r['temporada']: r for r in csv.DictReader(open(f'data/coleta/{SLUG}/pacote/edicoes.csv', encoding='utf-8'))}
    if P == 'BRPI1':
        bola = triplas(texto(glob(C + 'www.bolanaarea.com_estaduais_pi_ranking*')[0], 'cp1252'), 2)
        cdf = triplas(texto(glob(C + 'www.campeoesdofutebol.com.br_piaui.html_*')[0], 'utf-8'), 2)
        fontes = {'bola': bola, 'cdf': cdf, 'wiki': wiki()}
    else:
        bola = triplas(texto(glob(C + 'www.bolanaarea.com_estaduais_ac_ranking*')[0], 'cp1252'), 2)
        cdf = triplas(texto(glob(C + 'www.campeoesdofutebol.com.br_acre.html_*')[0], 'utf-8'), 2)
        cdf.update({y: v for y, v in triplas(texto(glob(C + 'www.campeoesdofutebol.com.br_acre_laet*')[0], 'utf-8'), 2).items() if y not in cdf})
        fontes = {'bola': bola, 'cdf': cdf, 'wiki': wiki()}
    n = {f: [0, 0, 0, 0] for f in fontes}   # campeão conferido/igual, vice conferido/igual
    for t, e in eds.items():
        y = t if t in fontes['wiki'] or ' ' not in t or 'Territorial' in t or 'Estadual' in t else None
        linhas = []
        for f, d in fontes.items():
            v = d.get(t) if t in d else (d.get(t.split()[0]) if ' ' not in t else None)
            if not v:
                continue
            c, vi = v
            if c and c not in ('-', '?', 'não houve'):
                n[f][0] += 1
                okc = k(c) == k(e['campeao']) or (e['co_campeao'] and k(e['co_campeao']) in k(c)) or k(e['campeao']) in k(c)
                n[f][1] += okc
                if not okc:
                    linhas.append(f'{f}: campeão {c!r}')
            if vi and vi not in ('-', '--', '?', '.', '..') and not vi.startswith('-'):
                n[f][2] += 1
                okv = k(vi) == k(e['vice'])
                n[f][3] += okv
                if not okv:
                    linhas.append(f'{f}: vice {vi!r}')
        if linhas:
            print(f"{t}\tpacote: {e['campeao']} / {e['vice'] or '-'}{' / co ' + e['co_campeao'] if e['co_campeao'] else ''}\t" + '; '.join(linhas))
    for f, (a, b, c, d) in n.items():
        print(f'# {f}: campeão {b}/{a}, vice {d}/{c}')
    for f, d in fontes.items():
        falta = sorted(set(x for x in d if 1916 <= int(x[:4]) <= 2026) - set(eds) - {t.split()[0] for t in eds})
        if falta:
            print(f'# {f}: anos na fonte e fora do pacote: {falta}')


main()
