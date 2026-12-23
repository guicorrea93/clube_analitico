"""Campeão e vice de cada edição: pacote x Futebol Nacional (resumo; 3ª lista da coleta) x Bola n@ Área (almanaque) x
Campeões do Futebol (lista do estado). As duas últimas a coleta não usou. Imprime as edições em que alguma fonte diverge.
Uso: python -I revisao/BRDF1/compara_podio.py <slug>   (grava revisao/<PREFIXO>/compara_podio.txt)"""
import csv, json, re, sys, unicodedata
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import PREFIXO  # noqa: E402
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pref = PREFIXO[slug]
PAC = RAIZ / 'data' / 'coleta' / slug / 'pacote'
TIRA = r'\b(esporte|sport|clube|club|futebol|esportivo|esportiva|atletico|associacao|sociedade|ec|fc|ac|se|ad|ae|ce|cr|sc|ge|ca|sa|aa|de|do|da|dos|e)\b'


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = s.replace('�', '')
    s = re.sub(r'\(.*?\)|\[.*?\]|\*', ' ', s)
    s = re.sub(r'-(df|ms|mt|rr|ro|go|mg|am|ac|pr|sp|rj)\b', ' ', s)
    s = re.sub(TIRA, ' ', s)
    return re.sub(r'[^a-z0-9]', '', s)


clubes = list(csv.DictReader(open(PAC / 'clubes.csv', encoding='utf-8')))
alias = {}
for c in clubes:
    a = {ch(c['clube'])}
    for nf in (c['nomes_fonte'] or '').split('|'):
        p = nf.split(':')
        if len(p) >= 2:
            a.add(ch(p[1]))
    alias[c['clube']] = {x for x in a if x}


def bate(fonte, clube):
    f = ch(fonte)
    if not f or not clube:
        return None
    for x in alias.get(clube, {ch(clube)}):
        if f == x or (len(f) > 3 and len(x) > 3 and (f in x or x in f)):
            return True
    return False


fn = {r['temporada'].replace(' (Amador)', ' Amador'): r for r in json.load(open(RAIZ / 'revisao' / pref / 'fn_resumo.json', encoding='utf-8'))}
li = json.load(open(RAIZ / 'revisao' / pref / 'listas.json', encoding='utf-8'))


def da_lista(lst, t):
    ano = t[:4]
    linhas = [x for k, v in lst.items() if k.strip()[:4] == ano for x in v]
    if not linhas:
        return None
    if len(linhas) > 1 or 'Amador' in t:
        am = [l for l in linhas if re.search(r'\(A\)|amador', ' '.join(l), re.I)]
        pr = [l for l in linhas if l not in am]
        linhas = am if 'Amador' in t else (pr or linhas)
    if not linhas:
        return None
    l = linhas[0]
    return (l[0] if l else '', l[1] if len(l) > 1 else '')


saida = []
n = ok_c = ok_v = 0
for e in csv.DictReader(open(PAC / 'edicoes.csv', encoding='utf-8')):
    t = e['temporada']
    fontes = {'FN': (fn[t]['campeao'], fn[t]['vice']) if t in fn else None,
              'Bola': da_lista(li['bola'], t), 'CdF': da_lista(li['cdf'], t)}
    n += 1
    dc = {k: v[0] for k, v in fontes.items() if v and bate(v[0], e['campeao']) is False and not bate(v[0], e['co_campeao'])}
    dv = {k: v[1] for k, v in fontes.items() if v and v[1].strip(' -') and bate(v[1], e['vice']) is not True}
    if not dc:
        ok_c += 1
    if not dv:
        ok_v += 1
    if dc or dv:
        saida.append('%s | pacote: %s / %s%s | campeão diverge: %s | vice: %s' % (
            t, e['campeao'], e['vice'] or '-', (' co ' + e['co_campeao']) if e['co_campeao'] else '', dc,
            {k: (v[1] if v else None) for k, v in fontes.items()}) if dv else '%s | pacote: %s / %s | campeão diverge: %s' % (t, e['campeao'], e['vice'] or '-', dc))
saida.append('edições %d; campeão sem divergência %d; vice sem divergência %d' % (n, ok_c, ok_v))
(RAIZ / 'revisao' / pref / 'compara_podio.txt').write_text('\n'.join(saida) + '\n', encoding='utf-8')
print('\n'.join(saida))
