"""SA18: jogos com a nota 'jogo repetido' no pacote: mostra a linha da página (fonte_id rsssf:<pag>:<linha>) e as 2 seguintes,
para ver se há mesmo um jogo repetido. Uso: python -I -X utf8 repetido.py <dir_pacotes> slug..."""
import csv, sys, os, re
D = sys.argv[1]
for s in sys.argv[2:]:
    n = 0
    for r in csv.DictReader(open(os.path.join(D, s, 'partidas.csv'), encoding='utf-8')):
        if 'jogo repetido' not in r['observacao']: continue
        m = re.search(r'rsssf:([^:\s]+):(\d+)', r['fonte_id'])
        txt = ''
        if m:
            p = f"data/coleta/{s}/rsssf/{m.group(1)}.html"
            if os.path.exists(p):
                L = open(p, encoding='latin-1').read().split('\n'); i = int(m.group(2)) - 1
                txt = ' || '.join(x.strip() for x in L[i:i+2])
        n += 1
        print(s, r['id'], r['resultado_especial'], '|', r['observacao'][:90], '|', txt[:160])
    print(s, 'total', n)
