"""Revisão MTN1: linhas de tabela das páginas da RSSSF ("12. Clube   26 5 7 14 18-35 22") que não entraram em
tabelas_publicadas.csv do pacote (linha descartada: V+E+D != J, nome colado no número, sem ponto; ZAM1-002, CGO1-002,
CGO1-005). Uso (raiz): python -I revisao/MTN1/linhas_tabela.py <pasta_txt>"""
import csv, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
TXT = sys.argv[1]
tp = {}
for r in csv.DictReader(open('data/coleta/mtn-1/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    m = re.search(r'\((maur\w+), linha (\d+)\)', r['fonte'])
    if m:
        tp.setdefault(m.group(1), set()).add((r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos']))
LIN = re.compile(r'^\s*(\d+|-)\s*\.?\s*(.+?)\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\b')
for f in sorted(os.listdir(TXT)):
    pag = f[:-4]
    if pag not in tp:
        continue
    for l in open(os.path.join(TXT, f), encoding='utf-8'):
        n, _, txt = l.rstrip('\n').partition(': ')
        m = LIN.match(txt)
        if not m:
            continue
        nums = m.groups()[2:]
        if tuple(nums) not in tp[pag]:
            print(f'{pag}:{n}\t{txt.strip()[:100]}')
