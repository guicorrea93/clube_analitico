"""Chipre: rebaixados do pacote x marcas '[Relegated]' e notas da página de temporada da RSSSF (cópia da coleta, só leitura)."""
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(__file__))
from carregar import pacote, RAIZ
reb = {}
for r in pacote('cyp-1', 'classificacao_final'):
    if r['situacao'] == 'rebaixado':
        reb.setdefault(r['temporada'], []).append(r['clube'])
temps = sorted({r['temporada'] for r in pacote('cyp-1', 'edicoes')})
for t in temps:
    a = int(t[:4]) + 1
    f = os.path.join(RAIZ, 'data', 'coleta', 'cyp-1', 'rsssf', f'cyp{a}.html' if a >= 2010 else f'cyp{str(a)[-2:]}.html')
    if not os.path.exists(f):
        print(t, 'sem página'); continue
    x = re.sub(r'<[^>]+>', '', open(f, 'rb').read().decode('latin-1'))
    i = x.find('First Division', x.find('First Division') + 20)
    j = x.find('Cup', i + 50)
    sec = x[i:j if j > 0 else i + 8000]
    rel = [re.sub(r'\s+\d.*', '', ln.split('.', 1)[1]).strip() for ln in sec.split('\n') if '[Relegated' in ln and '.' in ln]
    notas = [ln.strip() for ln in sec.split('\n') if re.search(r'relegat|withdr|merg|did not|expelled', ln, re.I) and '[Relegated' not in ln]
    print(f"{t}\tpacote={reb.get(t, [])}\trsssf={rel}\t{' | '.join(notas)[:300]}")
