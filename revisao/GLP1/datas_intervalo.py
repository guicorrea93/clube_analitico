"""Revisão MTQ1/GLP1 (24/12/2026): conta, nas páginas da RSSSF da coleta (na seção do território nas frantAAAA), as linhas de
data com intervalo ou dois dias ("[Jan 25,26]", "[Oct 4-6]", "[Feb 21 or 22]", "[Dec/Jan]"), que pela decisão do Guilherme de
23/12 deixam o jogo sem data e com "data entre ... (a página dá só o intervalo)" na observação. Só leitura.
Uso (raiz): python -I revisao/MTQ1/datas_intervalo.py <slug>"""
import glob, html, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
pat = re.compile(r'\[(?:[A-Z][a-z]{2}\.? ?\d{1,2} ?[-,.] ?\d{1,2}|[A-Z][a-z]{2} \d{1,2} or \d{1,2}|[A-Z][a-z]{2} \d{1,2} ?- ?[A-Z][a-z]{2} \d{1,2}|[A-Z][a-z]{2}/[A-Z][a-z]{2})\]')
n, ex = 0, []
for f in sorted(glob.glob(f'data/coleta/{S}/rsssf/*.html')):
    nome = os.path.basename(f)
    if 'champ' in nome or (S == 'mtq-1' and 'guad' in nome and 'martin' not in nome):
        continue
    t = html.unescape(re.sub(r'<[^>]+>', '', open(f, encoding='latin-1').read()))
    if nome.startswith('frant'):
        key = 'Martinique' if S == 'mtq-1' else 'Guadeloupe'
        i = t.find('\n' + key + '\n')
        j = t.find('Cup Tournaments', i)
        t = t[i:j] if i >= 0 else ''
    for m in pat.finditer(t):
        n += 1
        if len(ex) < 10:
            ex.append((nome, m.group(0)))
print(S, 'linhas de data com intervalo ou dois dias (aproximado):', n)
for x in ex:
    print('  ', *x)
