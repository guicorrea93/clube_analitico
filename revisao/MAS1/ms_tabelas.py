"""Revisão MAS1: tira a tabela de classificação dos artigos da Wikipédia em malaio (cache ms_Liga_Super_Malaysia_*.json)
em linhas de texto (posição, clube, números, cor/legenda) e as notas (diturunkan = rebaixado, potongan mata = pontos
tirados). Formatos: wikitable (2004-2019, 2021-2024/25), {{Fb cl ...}} e Module:Sports table (2020, 2025/26).
Uso (raiz): python -I revisao/MAS1/ms_tabelas.py > revisao/MAS1/ms_tabelas.txt"""
import glob, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')


def limpa(s):
    s = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', s, flags=re.S)
    s = re.sub(r'\{\{(?:flagicon|flag icon|fb|bendera)[^{}]*\}\}', '', s, flags=re.I)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r"'''?|<[^>]+>|&nbsp;", '', s)
    return s.strip()


def modulo(w):
    out = []
    times = dict(re.findall(r'\|name_(\w+)\s*=\s*([^\n|]*(?:\[\[[^\]]*\]\][^\n|]*)?)', w))
    ordem = re.findall(r'\|team\d+\s*=\s*(\w+)', w)
    for t in ordem:
        g = {k: re.search(rf'\|{k}_{t}\s*=\s*(-?\d+)', w) for k in ('win', 'draw', 'loss', 'gf', 'ga', 'adjust_points')}
        n = {k: int(v.group(1)) if v else 0 for k, v in g.items()}
        res = re.search(rf'\|result\d+\s*=\s*\w+', w)
        out.append(f"{limpa(times.get(t, t)):28} {n['win']+n['draw']+n['loss']:3} {n['win']:3} {n['draw']:3} {n['loss']:3} {n['gf']:3}-{n['ga']:<3} pts {3*n['win']+n['draw']+n['adjust_points']:3} ajuste {n['adjust_points']}")
    notas = re.findall(r'\|note_\w+\s*=\s*([^\n]*)', w) + re.findall(r'\|result(\d+)\s*=\s*(\w+)', w).__repr__().split('\n')
    return out, [limpa(x) for x in notas]


def wikitable(w):
    i = w.find('Kedudukan')
    if i < 0:
        i = w.find('Carta')
    sec = w[i:]
    m = re.search(r'\{\|(.*?)\n\|\}', sec, re.S)
    if not m:
        return [], []
    tab = m.group(1)
    linhas = []
    for bloco in re.split(r'\n\|-', tab)[1:]:
        cor = re.match(r'[^\n]*', bloco).group(0)
        cel = []
        for l in bloco.split('\n')[1:]:
            l = l.strip()
            if not l or l.startswith('!'):
                continue
            for c in re.split(r'\|\|', l.lstrip('|')):
                c = c.split('|', 1)[-1] if re.match(r'\s*(style|align|bgcolor)\s*=', c) else c
                cel.append(limpa(c))
        if cel:
            linhas.append(' | '.join(cel) + (f'   [{cor.strip()}]' if cor.strip() else ''))
    leg = re.findall(r'(?i)(diturunkan[^\n|]*|potong[^\n|]*|tolak[^\n|]*|mata ditolak[^\n|]*)', sec[:20000])
    return linhas, [limpa(x) for x in leg][:12]


for f in sorted(glob.glob('data/cache/revisao/MAS1/ms_Liga_Super_Malaysia_*.json')):
    j = json.load(open(f, encoding='utf-8'))
    if 'parse' not in j:
        continue
    w = j['parse']['wikitext']['*']
    print('=====', j['parse']['title'])
    if re.search(r'(?i)#invoke:\s*sports table', w):
        ls, ns = modulo(w)
    else:
        ls, ns = wikitable(w)
    for l in ls:
        print('  ', l)
    for n in ns:
        print('   nota:', n)
