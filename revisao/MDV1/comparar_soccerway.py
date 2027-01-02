"""Revisão MDV1 (02/01/2027; cópia de revisao/MNG1/comparar_soccerway.py, hora +5 das Maldivas): compara os jogos de uma página de resultados do Soccerway (formato flashscore embutido:
registros "~AA÷", AD = hora unix, AE/AF = mandante/visitante, AG/AH = gols) com os jogos do pacote de uma temporada.
Os nomes são casados automaticamente pelos jogos de mesmo dia (±1) e mesmo placar. Só leitura.
Uso (raiz): python -I revisao/MDV1/comparar_soccerway.py <pacote/partidas.csv> <temporada> <html> [<html> ...]"""
import csv, datetime, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
part, temp, htmls = sys.argv[1], sys.argv[2], sys.argv[3:]
sw = {}
for h in htmls:
    t = open(h, encoding='utf-8', errors='replace').read()
    for rec in t.split('~AA÷')[1:]:
        d = dict(x.split('÷', 1) for x in rec.split('¬') if '÷' in x)
        if 'AE' in d and 'AF' in d and 'AD' in d and d.get('AG', '') != '':
            dt = datetime.datetime.fromtimestamp(int(d["AD"]), datetime.UTC).replace(tzinfo=None) + datetime.timedelta(hours=5)
            sw[(dt.date(), d['AE'], d['AF'])] = (int(d['AG']), int(d['AH']), d.get('ER', ''))
pk = [r for r in csv.DictReader(open(part, encoding='utf-8')) if r['temporada'] == temp]
def dia(s):
    return datetime.date.fromisoformat(s) if s else None
# casar nomes
voto = defaultdict(Counter)
for (d, a, b), (ga, gb, _) in sw.items():
    for r in pk:
        dr = dia(r['data'])
        if dr and abs((dr - d).days) <= 1 and r['gols_mandante'] == str(ga) and r['gols_visitante'] == str(gb):
            voto[a][r['mandante']] += 1; voto[b][r['visitante']] += 1
        if dr and abs((dr - d).days) <= 1 and r['gols_mandante'] == str(gb) and r['gols_visitante'] == str(ga):
            voto[a][r['visitante']] += 1; voto[b][r['mandante']] += 1
nome = {k: v.most_common(1)[0][0] for k, v in voto.items()}
print('temporada', temp, '| jogos soccerway', len(sw), '| jogos pacote', len(pk))
print('nomes:', '; '.join(f'{k}={v}' for k, v in sorted(nome.items())))
iguais = dif = 0
usados = set()
for (d, a, b), (ga, gb, rd) in sorted(sw.items()):
    A, B = nome.get(a, a), nome.get(b, b)
    cand = [r for r in pk if {r['mandante'], r['visitante']} == {A, B} and r['id'] not in usados and r['data'] and abs((dia(r['data']) - d).days) <= 3]
    if not cand:
        cand = [r for r in pk if {r['mandante'], r['visitante']} == {A, B} and r['id'] not in usados]
        cand.sort(key=lambda r: abs((dia(r['data']) - d).days) if r['data'] else 999)
    if not cand:
        print('  SÓ NO SOCCERWAY', d, A, ga, '-', gb, B, rd); dif += 1; continue
    r = cand[0]; usados.add(r['id'])
    pm = (r['gols_mandante'], r['gols_visitante']) if r['mandante'] == A else (r['gols_visitante'], r['gols_mandante'])
    prob = []
    if pm != (str(ga), str(gb)): prob.append(f"placar pacote {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']}")
    if r['mandante'] != A: prob.append('mando invertido')
    if r['data'] != d.isoformat(): prob.append(f"data pacote {r['data']}")
    if prob:
        dif += 1; print('  DIF', d, A, ga, '-', gb, B, '|', r['id'], '; '.join(prob), '|', r['resultado_especial'], r['observacao'][:120])
    else:
        iguais += 1
sobra = [r for r in pk if r['id'] not in usados]
print('iguais', iguais, '| diferentes', dif, '| só no pacote', len(sobra))
for r in sobra[:40]:
    print('  SÓ NO PACOTE', r['id'], r['data'], r['mandante'], r['gols_mandante'], '-', r['gols_visitante'], r['visitante'], r['resultado_especial'])
