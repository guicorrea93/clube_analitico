"""RC6/T20 (02/01/2027): edições com posições (tab) e jogos mudados de 8605fe60c para 04a6f8bf9, e o topo da classificação do pacote para os 5 terceiros. Só leitura. Uso: python -I -X utf8 revisao/RC6/T20/posicoes_mudaram.py SCRATCH_RC6_T20 slug ..."""
import json, subprocess, sys, csv
A_, B_ = '8605fe60c', '04a6f8bf9'
S = sys.argv[1]
def P(rev, s):
    t = subprocess.run(['git', 'show', f'{rev}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
for s in sys.argv[2:]:
    A, B = P(A_, s), P(B_, s)
    ea = {e['id']: e for e in A['EDS']}; eb = {e['id']: e for e in B['EDS']}
    pos_mud = []; jog_mud = []
    for k in eb:
        a, b = ea.get(k), eb[k]
        if a is None: continue
        pa = [(r[0], r[1]) for r in a['tab']]; pb = [(r[0], r[1]) for r in b['tab']]
        if pa != pb: pos_mud.append(k)
        if a['jogos'] != b['jogos'] or a.get('sp') != b.get('sp') or a.get('xj') != b.get('xj'): jog_mud.append(k)
    print(s, 'posições mudaram:', pos_mud, '| jogos mudaram:', len(jog_mud), jog_mud[:15])
cf = {}
for s, t in (('arg-1','1919'),('arg-2','1932'),('arg-2','1959'),('per-1','1931'),('per-1','1933')):
    rows = [r for r in csv.DictReader(open(f'{S}/pacotes/data/coleta/{s}/pacote/classificacao_final.csv', encoding='utf-8')) if r['temporada'] == t]
    rows.sort(key=lambda r: int(r['posicao'] or 99))
    print(s, t, [(r['posicao'], r['clube'], r['pontos']) for r in rows[:5]])
