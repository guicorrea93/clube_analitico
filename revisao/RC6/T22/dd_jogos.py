"""RC6/T22 (02/01/2027; novo): RC5-629. Todos os jogos sem placar de painel/dados/*.js de REF com o código "dd" (derrota dos
dois) e a observação de cada um; e os "awd" que ficaram "awd" mas cuja observação fala de "both"/"dois"/"ambos" (para ver se
algum escapou). Junta com o banco (só leitura) para o resultado_especial e a observação inteira. Saída em SAIDA/dd.tsv.
Só leitura. Uso: python -I -X utf8 revisao/RC6/T22/dd_jogos.py SAIDA REF"""
import sys, json, subprocess, re, os, collections
S, REF = sys.argv[1:3]
def P(s):
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); return json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
slugs = sorted(f.split('/')[-1][:-3] for f in subprocess.run(['git', 'ls-tree', '--name-only', REF, 'painel/dados/'], capture_output=True, text=True).stdout.split())
o = open(os.path.join(S, 'dd.tsv'), 'w', encoding='utf-8'); n = collections.Counter(); susp = []
for s in slugs:
    d = P(s)
    for e in d['EDS']:
        for r in e.get('sp') or []:
            esp, obs = r[3], (r[4] if len(r) > 4 else '') or ''
            if esp == 'dd': n[s] += 1; o.write(f"{s}\t{e['id']}\t{r[1]}\t{r[2]}\t{obs}\n")
            elif esp == 'awd' and re.search(r'(?i)\bboth\b|\bdois\b|\bduas\b|\bambos\b|\bambas\b|\bdouble\b', obs): susp.append((s, e['id'], r[1], r[2], obs[:230]))
print('dd:', sum(n.values()), dict(n)); print('awd com both/dois/ambos que ficaram awd:', len(susp)); [print('  ', *x, sep=' | ') for x in susp]
