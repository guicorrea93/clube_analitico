"""Revisão NZLC (23/12/2026): relê, linha a linha, o jogo da RSSSF que cada partida do pacote da nzl-copa cita em fonte_id
("rsssf:nzAA:linha") e compara o placar da linha com o do pacote (ordem dos clubes livre; aceita a RSSSF que soma os
pênaltis). Leitor de texto copiado de coleta/comum-oceania/rsssf_oce.texto (não editado). Só leitura.
Uso (raiz): python -I revisao/NZLC/releitura_rsssf.py"""
import csv, html, re, sys
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')


def texto(caminho):
    b = caminho.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "ignore")
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</?(p|h\d|tr|div)\b[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ").replace("\r", "")
    return [l.expandtabs(8).rstrip() for l in t.split("\n")]


cache = {}
c = Counter(); dif = []
for j in csv.DictReader(open('data/coleta/nzl-copa/pacote/partidas.csv', encoding='utf-8')):
    for ref in j['fonte_id'].split('|'):
        m = re.match(r'rsssf:(nz\w+):(\d+)$', ref)
        if not m:
            continue
        if m.group(1) not in cache:
            cache[m.group(1)] = texto(Path(f'data/coleta/nzl-copa/rsssf/{m.group(1)}.html'))
        L = cache[m.group(1)]
        i = int(m.group(2))
        linha = L[i] if i < len(L) else ''
        s = re.search(r'\s(\d+)-(\d+)\s', ' ' + linha + ' ')
        if not s or j['gols_mandante'] == '':
            c['sem placar na linha ou no pacote'] += 1; continue
        a, b = sorted((int(s.group(1)), int(s.group(2))))
        gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
        pk = (int(j['penaltis_mandante'] or 0), int(j['penaltis_visitante'] or 0))
        if (a, b) == tuple(sorted((gm, gv))) or (a, b) == tuple(sorted((gm + pk[0], gv + pk[1]))) or (a, b) == tuple(sorted(pk)):
            c['igual'] += 1
        elif 'RSSSF' in j['observacao'] or 'da RSSSF' in j['observacao'] or 'a RSSSF dá' in j['observacao']:
            c['diferente, explicado na observação'] += 1
        else:
            c['diferente'] += 1; dif.append((j['id'], j['mandante'], gm, gv, j['visitante'], linha.strip()[:80]))
print(dict(c))
for d in dif:
    print(d)
