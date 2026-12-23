"""Revisão BRRN1/BRPB1 (23/12/2026): campeão, co-campeão e vice de cada edição do pacote contra 3 listas que a coleta
não usou: Bola n@ Área (almanaque), campeoesdofutebol.com.br e Wikipédia en (lista de campeões, com os títulos
divididos). Também o banco local (db/futebol.db, só leitura). Grava revisao/<P>/podio.txt.
Uso (raiz): python -I revisao/BRRN1/podio.py <slug> <P>"""
import csv, glob, json, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
slug, P = sys.argv[1], sys.argv[2]


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = s.replace('�', '')
    s = re.sub(r'\((natal|joao pessoa|cg|campina grande)\)', '', s)
    s = re.sub(r'-(rn|pb)\b', '', s)
    return re.sub(r'[^a-z]', '', s)


ALIAS = {  # nome do pacote -> chaves aceitas nas listas
    'Atlético Potiguar': ['centroesportivonatalense', 'centroesportivo', 'centronatalense', 'centroespnatalense', 'centro'],
    'Santa Cruz Esporte e Cultura': ['santacruz', 'santacruzfc', 'santacruznatal'],
    'Santa Cruz de Natal': ['santacruznatal', 'santacruz'],
    'Coríntians-RN': ['corintians', 'accorinthianscaico', 'accorintianscaico', 'corinthians', 'corintianscaico'],
    'Potiguar': ['potiguarmossoro', 'potiguar'],
    'Potyguar Seridoense': ['potyguarcurraisnovos', 'potyguar', 'potyguarseridoense'],
    'Globo FC': ['globofc', 'globofcceara mirim'.replace(' ', ''), 'globofccearamirim', 'globo'],
    'Globo SC': ['globoec', 'globosc', 'globo'],
    'Santa Cruz-RN': ['santacruzsantacruz', 'santacruz'],
    'Desportiva Vale do Açu': ['desportivaacu', 'desportiva'],
    'Sport Club Natal': ['sport', 'sportclubnatal', 'sportclubdenatal'],
    'Riachuelo-RN': ['riachuelo'],
    'São Gonçalo-RN': ['saogoncalo'],
    'ASSU': ['assu', 'acu'],
    'Botafogo-PB': ['botafogo'], 'Auto Esporte-PB': ['autoesporte', 'auto'], 'Nacional de Patos': ['nacional', 'nacionalpatos', 'nacionaldepatos'],
    'Campinense': ['campinense'], 'Treze': ['treze'], 'Sousa': ['sousa', 'souza'], 'Atlético Cajazeirense': ['atletico', 'atleticocajazeiras', 'atleticocajazeirense'],
    'CSP': ['csp', 'centrosportivoparaibano'], 'Esporte de Patos': ['esporte', 'esportepatos', 'esportedepatos'],
}


def chaves(n):
    return {ch(n)} | set(ALIAS.get(n, []))


def bate(pac, txt):
    """o nome do pacote 'pac' aparece no texto 'txt' da lista?"""
    t = ch(txt)
    return any(k and (k == t or (len(k) > 4 and k in t)) for k in chaves(pac))


ed = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8')))
bola = {r['ano']: r for r in json.load(open(f'revisao/{P}/bola_ranking.json', encoding='utf-8'))}
cdf = {}
for r in json.load(open(f'revisao/{P}/cdf_ranking.json', encoding='utf-8')):
    cdf.setdefault(r['ano'], r)
# Wikipédia en: por ano, campeões (com "(n)") e vices
w = json.load(open(glob.glob(f'data/cache/revisao/{P}/en.wikipedia*')[0], encoding='utf-8'))['parse']['wikitext']['*']
wiki = {}
ano = None
for linha in w.split('\n'):
    m = re.match(r'\|\s*(?:rowspan="?\d"?\s*\|)?\s*(\d{4})\s*$', linha)
    if m:
        ano = m[1]; wiki.setdefault(ano, {'c': [], 'v': [], 'txt': []}); continue
    if ano and linha.startswith('|') and not linha.startswith('|-') and not linha.startswith('|}'):
        cel = re.sub(r'^\|\s*(rowspan="?\d"?\s*\|)?', '', linha)
        nomes = [x.split('|')[-1] for x in re.findall(r'\[\[([^\]]+)\]\]', cel)]
        wiki[ano]['txt'].append(cel)
        if re.search(r'\(\d+\)', cel):
            wiki[ano]['c'] += nomes
        else:
            wiki[ano]['v'] += nomes
    if linha.startswith('|}'):
        ano = None
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = {r[0]: r[1:] for r in con.execute('''select e.temporada, c1.nome, c2.nome, c3.nome from edicao e join competicao k
  on k.competicao_id=e.competicao_id left join clube c1 on c1.clube_id=e.campeao_id left join clube c2 on c2.clube_id=e.vice_id
  left join clube c3 on c3.clube_id=e.co_campeao_id where k.slug=?''', (slug,))}
out = []
n_c = n_v = 0
ok_c = ok_v = 0
for e in ed:
    a = e['temporada']
    camp = [e['campeao']] + ([x.strip() for x in e['co_campeao'].split('/')] if e['co_campeao'] else [])
    b, c, wk = bola.get(a), cdf.get(a), wiki.get(a)
    linha = [a, 'pacote: ' + ' / '.join(camp) + ' | vice ' + (e['vice'] or '-')]
    prob = []
    bb = banco.get(a)
    if not bb or bb[0] != e['campeao'] or (bb[1] or '') != e['vice'] or (bb[2] or '') != (e['co_campeao'] or ''):
        prob.append('BANCO DIFERENTE %s' % (bb,))
    fontes_c = []
    if b: fontes_c.append(('bola', b['campeao'], b['vice']))
    if c: fontes_c.append(('cdf', c['campeao'], c['vice']))
    if wk: fontes_c.append(('wiki_en', ' e '.join(wk['c']), ' e '.join(wk['v'])))
    for nome, fc, fv in fontes_c:
        n_c += 1
        # campeão: todos os do pacote estão na lista e a lista não tem outro
        todos = all(bate(x, fc) for x in camp)
        partes = [p for p in re.split(r'\s+e\s+|/|,', fc) if p.strip()]
        extra = [p for p in partes if not any(bate(x, p) for x in camp)]
        if todos and not extra:
            ok_c += 1
        else:
            prob.append(f'{nome} campeão "{fc}"')
        if e['vice'] or (fv and fv not in ('-', '--', '')):
            n_v += 1
            if e['vice'] and fv and bate(e['vice'], fv):
                ok_v += 1
            elif not e['vice'] and (not fv or re.search(r'(?i)tie|sem registro|^-+$', fv)):
                ok_v += 1
            else:
                prob.append(f'{nome} vice "{fv}"')
    if not fontes_c:
        prob.append('sem lista')
    out.append('\t'.join(linha + [' ; '.join(prob) or 'ok']))
open(f'revisao/{P}/podio.txt', 'w', encoding='utf-8').write('\n'.join(out) + f'\ncampeão: {ok_c}/{n_c} comparações batem; vice: {ok_v}/{n_v}\n')
print('\n'.join(x for x in out if not x.endswith('ok')))
print(f'campeão: {ok_c}/{n_c} comparações batem; vice: {ok_v}/{n_v}')
