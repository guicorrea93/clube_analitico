"""Revisão ASA1/TGA1 (23/12/2026): lê as tabelas ({{#invoke:sports table}}) e o campeão (infobox) dos artigos de temporada
da Wikipédia en (cache em data/cache/revisao/<P>/en_<ano>.json) e compara com o pacote (tabelas_publicadas.csv e
classificacao_final.csv), clube por clube (V, E, D, GP, GC). Só leitura.
Uso (raiz): python -I revisao/ASA1/wiki_tabelas.py <slug> <PREFIXO>"""
import csv, glob, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S, PR = sys.argv[1], sys.argv[2]
P = f'data/coleta/{S}/pacote/'
def k(n):
    n = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', n)
    n = re.sub(r'\(.*?\)', '', n)
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    n = n.replace(' and ', ' & ').replace('fc', '').replace('soccer club', '').replace('sc', '')
    return re.sub(r'[^a-z0-9&]', '', n)
APELIDO = {'pagoyoutha': 'pagoyouth', 'lionhearta': 'lionheart', 'tafunajetsa': 'tafunajets', 'pagopagoyouth': 'pagoyouth',
           'ilaoa&toomata': 'ilaoa&toomata', 'pansaeast': 'pansa', 'konica': 'konica', 'atuubroncosa': 'atuubroncos',
           'vaialatongana': 'vaialatongan', 'pansamens': 'pansa', 'fagatogo': 'fagatogoblue', 'lionhearts': 'lionheart'}
def kk(n):
    x = k(n); return APELIDO.get(x, x)
tp = defaultdict(dict)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tp[r['temporada']][(r['fase'], kk(r['clube']))] = r
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][kk(r['clube'])] = r
ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
por_fim = {r['ano_fim']: t for t, r in ed.items()}
tot = ok = 0
for f in sorted(glob.glob(f'data/cache/revisao/{PR}/en_[12]*.json')):
    ano = re.search(r'en_(\d{4})', f).group(1)
    d = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    t = ano if ano in ed else por_fim.get(ano)
    m = re.search(r'\|\s*champions\s*=\s*(.*)', d)
    camp = m.group(1).strip() if m else ''
    pc = ed[t]['campeao'] if t else '(edição não está no pacote)'
    print(f'== {ano} (pacote {t}): campeão wiki "{re.sub(chr(91)*2+"|"+chr(93)*2, "", camp)}" | pacote "{pc}"',
          'OK' if t and kk(camp) == kk(pc) else 'DIFERENTE')
    for bloco in re.findall(r'\{\{#invoke:[Ss]ports table\|main(.*?)\n\}\}', d, re.S):
        sec = re.search(r'\|section=([^|\n]*)', bloco)
        nomes = dict(re.findall(r'\|name_([^=|]+)=([^\n|]*(?:\|[^\n|=]*\]\])?)', bloco))
        for cod in re.findall(r'\|win_([^=|]+)=', bloco):
            g = lambda c: (re.search(r'\|' + c + '_' + re.escape(cod) + r'\s*=\s*(-?\d+)', bloco) or [None, ''])[1]
            w, dr, l, gf, ga = g('win'), g('draw'), g('loss'), g('gf'), g('ga')
            nome = nomes.get(cod, cod)
            kn = kk(nome)
            cands = [r for (fa, c), r in tp.get(t, {}).items() if c == kn] if t else []
            if not cands and t and kn in cf[t]:
                cands = [cf[t][kn]]
            tot += 1
            igual = [r for r in cands if (r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']) == (w, dr, l, gf, ga)]
            if igual:
                ok += 1
            else:
                print(f'   {sec.group(1).strip() if sec else ""} | {nome.strip()}: wiki {w}-{dr}-{l} {gf}-{ga} | pacote',
                      [(r.get('fase', 'final'), r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']) for r in cands] or 'sem linha')
print(f'linhas da Wikipédia: {tot}; iguais a uma linha do pacote: {ok}')
