"""Revisão MTN1: cabeçalhos de data da RSSSF com texto ("[later]", "[Feb 2 (revised fixture)]", "[Sep 11 or 12]", "[tba]",
"Round 8 [Sep 25]" etc.) e a data que o pacote deu aos jogos logo abaixo (LBY1-017 / BOT1-006 / GUI1-006).
Uso (raiz): python -I revisao/MTN1/datas_cabecalho.py <pasta_txt> > revisao/MTN1/datas_cabecalho.txt"""
import csv, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
TXT = sys.argv[1]
por_fonte = {}
for j in csv.DictReader(open('data/coleta/mtn-1/pacote/partidas.csv', encoding='utf-8')):
    for f in j['fonte_id'].split():
        if f.startswith('rsssf:'):
            por_fonte[f] = j
SIMPLES = re.compile(r'^\s*(?:Round \d+\s*)?\[(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}\]\s*$')
CAB = re.compile(r'^\s*(?:Round \d+\s*)?\[[^\]]*\]\s*$|^\s*Round \d+.*\[.*\]\s*$')
for f in sorted(os.listdir(TXT)):
    pag = f[:-4]
    ls = open(os.path.join(TXT, f), encoding='utf-8').read().split('\n')
    for i, l in enumerate(ls):
        txt = l.split(': ', 1)[1] if ': ' in l else ''
        if CAB.match(txt) and not SIMPLES.match(txt):
            jogos = []
            for k in range(i + 1, min(i + 12, len(ls))):
                j = por_fonte.get(f'rsssf:{pag}:{k}')
                t2 = ls[k].split(': ', 1)[1] if ': ' in ls[k] else ''
                if CAB.match(t2) or (t2.strip() == '' and jogos):
                    break
                if j:
                    jogos.append(f"{j['data'] or 's/d'} {j['mandante']} x {j['visitante']}")
            if jogos:
                print(f'{pag}:{i}\t{txt.strip()}\t' + ' | '.join(jogos))
