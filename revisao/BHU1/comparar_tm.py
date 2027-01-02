"""Revisão BHU1 (02/01/2027): compara os jogos de páginas "gesamtspielplan" do transfermarkt (leitor copiado de
coleta/comum-asia/transfermarkt.py, que é o da revisão, revisao/ASI/tm.py) com os jogos do pacote de uma temporada.
Nomes casados por votos (mesmo dia ±1 e mesmo placar). Só leitura.
Uso (raiz): python -I revisao/BHU1/comparar_tm.py <partidas.csv> <temporada> <html> [<html> ...]"""
import csv, datetime, html, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')


def ler(caminho):
    s = open(caminho, encoding='utf-8', errors='replace').read()
    out = []
    for bloco in re.split(r'<div class="content-box-headline">', s)[1:]:
        data = None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r"datum/(\d{4}-\d{2}-\d{2})", tr)
            if md:
                data = md.group(1)
            casa = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'class="ergebnis-link"[^>]*>([^<]+)</a>', tr)
            if casa and fora and res and data:
                mm = re.match(r"(\d+):(\d+)", res.group(1).strip())
                if mm:
                    out.append((data, html.unescape(casa[0]), html.unescape(fora[0]), int(mm.group(1)), int(mm.group(2))))
    return out


part, temp, htmls = sys.argv[1], sys.argv[2], sys.argv[3:]
tm = [j for h in htmls for j in ler(h)]
pk = [r for r in csv.DictReader(open(part, encoding='utf-8')) if r['temporada'] == temp]
D = lambda s: datetime.date.fromisoformat(s) if s else None
voto = defaultdict(Counter)
for d, a, b, ga, gb in tm:
    for r in pk:
        dr = D(r['data'])
        if dr and abs((dr - D(d)).days) <= 1:
            if (r['gols_mandante'], r['gols_visitante']) == (str(ga), str(gb)):
                voto[a][r['mandante']] += 1; voto[b][r['visitante']] += 1
            elif (r['gols_mandante'], r['gols_visitante']) == (str(gb), str(ga)):
                voto[a][r['visitante']] += 1; voto[b][r['mandante']] += 1
nome = {k: v.most_common(1)[0][0] for k, v in voto.items()}
print('temporada', temp, '| jogos transfermarkt', len(tm), '| jogos pacote', len(pk))
print('nomes:', '; '.join(f'{k}={v}' for k, v in sorted(nome.items())))
ig = dif = 0; usados = set()
for d, a, b, ga, gb in sorted(tm):
    A, B = nome.get(a, a), nome.get(b, b)
    c = [r for r in pk if {r['mandante'], r['visitante']} == {A, B} and r['id'] not in usados]
    c.sort(key=lambda r: abs((D(r['data']) - D(d)).days) if r['data'] else 999)
    if not c:
        print('  SÓ NO TM', d, A, ga, '-', gb, B); dif += 1; continue
    r = c[0]; usados.add(r['id'])
    pm = (r['gols_mandante'], r['gols_visitante']) if r['mandante'] == A else (r['gols_visitante'], r['gols_mandante'])
    p = []
    if pm != (str(ga), str(gb)): p.append(f"placar pacote {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']}")
    if r['mandante'] != A: p.append('mando invertido')
    if r['data'] != d: p.append(f"data pacote {r['data']}")
    if p:
        dif += 1; print('  DIF', d, A, ga, '-', gb, B, '|', r['id'], '; '.join(p), '|', r['resultado_especial'], r['observacao'][:150])
    else:
        ig += 1
sobra = [r for r in pk if r['id'] not in usados]
print('iguais', ig, '| diferentes', dif, '| só no pacote', len(sobra))
for r in sobra[:15]:
    print('  SÓ NO PACOTE', r['id'], r['data'], r['mandante'], r['gols_mandante'], '-', r['gols_visitante'], r['visitante'], r['resultado_especial'])
