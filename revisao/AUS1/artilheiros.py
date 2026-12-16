"""Revisão AUS1: artilheiro de cada temporada da NSL (1977 a 2003/04) no ozfootball (páginas Goalscorers / TopScore) x o
infobox "top_scorer" / "top_goalscorer" da Wikipédia en (artigos que a coleta baixou, data/coleta/aus-1/wikipedia/temporadas/)
x o artilheiros.csv do pacote (D-75: só com duas fontes que se conferem). Saída: revisao/AUS1/artilheiros.txt
Uso (raiz): python -I revisao/AUS1/artilheiros.py"""
import csv, os, re, sys
sys.path.insert(0, 'revisao/AUS1')
import oz

ARQ = {'1977': '1977_1977', '1978': '1978_1978', '1979': '1979_1979', '1980': '1980_1980', '1981': '1981_1981',
       '1982': '1982_1982', '1983': '1983_1983', '1984': '1984_1984', '1985': '1985_1985', '1986': '1986_1986',
       '1987': '1987_1987', '1988': '1988_1988', '1989': '1989_1989', '1989/90': '8990_198990', '1990/91': '9091_199091',
       '1991/92': '9192_199192', '1992/93': '9293_199293', '1993/94': '9394_199394'}
TOP = {'1994/95': '9495', '1995/96': '9596', '1996/97': '9697', '1997/98': '9798', '1998/99': '9899', '1999/00': '19992000',
       '2000/01': '20002001', '2001/02': '20012002', '2002/03': '20022003', '2003/04': '20032004'}


def oz_top(tp):
    if tp in ARQ:
        L = oz.texto(f'ark_NSL_{ARQ[tp]}NSLGoalscorers.html')
        i = L.index('Goals') + 1 if 'Goals' in L else 0
        out = []
        while i + 3 < len(L) and re.fullmatch(r'\d+', L[i]):
            out.append((L[i + 1], L[i + 2], int(L[i + 3])))
            i += 4
        best = max((g for _, _, g in out), default=None)
        return [x for x in out if x[2] == best]
    L = oz.texto(f'ark_NSL_{TOP[tp]}_TopScore.html')
    out = []
    for x in L:
        m = re.match(r'^(\d+)\s*-\s*(.+?)[.\t ]{2,}\((.+?)\)', x)
        if m:
            if out:
                break
            out.append((m.group(2).strip(), m.group(3), int(m.group(1))))
        elif out and re.match(r'^-?\s*[A-Z]', x):   # empatado com o de cima ("- Kris Trajanovski (UTS Olympic)")
            m = re.match(r'^-?\s*(.+?)[.\t ]{2,}\((.+?)\)', x)
            if m:
                out.append((m.group(1).strip(), m.group(2), out[0][2]))
    return [] if any('Someone' in n for n, _, _ in out) else out


def wiki_top(tp):
    f = f'data/coleta/aus-1/wikipedia/temporadas/{tp.replace("/", "-")}.txt'
    if not os.path.exists(f):
        return ''
    t = open(f, encoding='utf-8').read()
    m = re.search(r'\|\s*top_(?:goal_?)?scorer\s*=\s*(.*?)\n\|', t, re.S)
    if not m:
        return ''
    s = re.sub(r'<ref.*?</ref>|<ref[^>]*/>', '', m.group(1), flags=re.S)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    return re.sub(r'<br\s*/?>|\{\{[^}]*\}\}|\s+', ' ', s).strip()


pac = {}
for r in csv.DictReader(open('data/coleta/aus-1/pacote/artilheiros.csv', encoding='utf-8')):
    pac.setdefault(r['temporada'], []).append(f"{r['jogador']} ({r['clube']}) {r['gols']}")
out = []
for tp in list(ARQ) + list(TOP):
    o = oz_top(tp)
    w = wiki_top(tp)
    so = '; '.join(f'{n} ({c}) {g}' for n, c, g in o)
    sobren = bool(o) and all(re.sub(r'\s*\(\d+\)', '', n).split()[-1].lower() in w.lower() for n, _, _ in o)
    numero = bool(o) and all(str(g) in w for _, _, g in o)
    conf = 'CONFERE' if sobren and numero else 'só o nome confere' if sobren else 'NÃO CONFERE'
    out.append(f"{tp}: oz {so or '-'} | wiki {w[:110] or '-'} | {conf} | pacote: {', '.join(pac.get(tp, [])) or '-'}")
open('revisao/AUS1/artilheiros.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
