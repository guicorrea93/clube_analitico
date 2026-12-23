"""Revisão BRRN1/BRPB1 (23/12/2026): W.O. com o vencedor trocado. Nas páginas da RSSSF Brasil "X  WO-1  Y" e "X  1-WO  Y"
marcam com "WO" quem ENTREGOU os pontos ("[X gave away the points to Y]"), ao contrário de "WO-0"/"0-WO", e o leitor comum
(coleta/comum/rsssf.py, ESPECIAL: venc = visitante se termina em "wo") lê os dois do mesmo jeito. Procura, em todos os
pacotes bra-*, os W.O. cuja observação diz "vitória do X" e "X gave away"/"X did not show up"/"X did not attend".
Uso (raiz): python -I revisao/BRRN1/wo_invertido.py"""
import csv, glob, re, sys
sys.stdout.reconfigure(encoding='utf-8')
n = 0
for f in sorted(glob.glob('data/coleta/bra-*/pacote/partidas.csv')):
    slug = f.replace(chr(92), '/').split('/')[2]
    for p in csv.DictReader(open(f, encoding='utf-8')):
        o = p['observacao']
        m = re.search(r'W\.O\.: vitória do (.+?)(;|$)', o)
        if not m:
            continue
        venc = m[1].strip()
        perdeu = re.search(r"([A-Z][\w .'/-]*?) (gave away the points|did not show up|did not attend|did not agree|withdr)", o)
        if perdeu:
            q = perdeu[1].split()[-1]
            if q.lower() in venc.lower() or venc.lower().startswith(q.lower()):
                n += 1
                print(slug, p['temporada'], p['data'], p['mandante'], 'x', p['visitante'], '|', o[:140])
print('W.O. com o vencedor trocado:', n, file=sys.stderr)
