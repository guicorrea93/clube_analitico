"""Revisão CHN1: classificação final do pacote (commit eaf5088a) x tabela final do transfermarkt (tabelle; 1994-2001, 2006-2026;
2020 o transfermarkt só tem a 1ª fase, 2021 não confere). Nomes pelo mapa de comparar_tm.py (tm_mapa.json).
Compara posição, J, V, E, D, gols e pontos. Saída: revisao/CHN1/tabela_tm.txt.  Uso (raiz): python -I revisao/CHN1/tabela_tm.py"""
import csv, html, json, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, 'revisao/CHN1'); from pac import PAC
MAPA = json.load(open('revisao/CHN1/tm_mapa.json', encoding='utf-8'))
C = defaultdict(list)
for r in csv.DictReader(open(PAC + 'classificacao_final.csv', encoding='utf-8')):
    C[r['temporada']].append(r)
def ler(s):
    s = open(f'data/cache/revisao/CHN1/tmtab_{s}.html', encoding='utf-8').read()
    i = s.find('icon-einsaetze-table-header'); t = s[i:s.find('</table>', i)]
    out = []
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', t, re.S):
        nome = re.search(r'<a title="([^"]+)"', tr)
        tds = [re.sub(r'<[^>]+>|&nbsp;', ' ', x).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
        if not nome or len(tds) < 9: continue
        pos = int(tds[0].split()[0]); j, v, e, d = map(int, tds[3:7]); gp, gc = map(int, tds[7].split(':')); pts = int(tds[9])
        out.append(dict(pos=pos, nome=html.unescape(nome.group(1)), j=j, v=v, e=e, d=d, gp=gp, gc=gc, pts=pts))
    return out
out = []; n = ok = 0
for s in list(range(1993, 2001)) + list(range(2005, 2026)):
    tp = str(s + 1)
    if tp in ('2020', '2021'): continue
    tm = ler(s); mapa = MAPA.get(tp, {})
    pac = {r['clube']: r for r in C[tp]}
    dif = 0
    for t in tm:
        c = mapa.get(t['nome'], '?' + t['nome']); r = pac.get(c)
        n += 1
        if not r:
            out.append(f'{tp} {t["nome"]} sem par'); dif += 1; continue
        a = (int(r['posicao']), int(r['jogos']), int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra']), int(r['pontos']))
        b = (t['pos'], t['j'], t['v'], t['e'], t['d'], t['gp'], t['gc'], t['pts'])
        if a != b:
            campos = [k for k, x, y in zip(('pos', 'J', 'V', 'E', 'D', 'GP', 'GC', 'Pts'), a, b) if x != y]
            out.append(f'{tp} {c}: pacote {a} | tm {b} | difere {campos} | ajuste pacote {r["ajuste_pontos"]}')
            dif += 1
        else:
            ok += 1
    out.append(f'== {tp}: {len(tm)} linhas, {len(tm) - dif} iguais')
out.append(f'TOTAL {n} linhas, {ok} iguais')
Path('revisao/CHN1/tabela_tm.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
