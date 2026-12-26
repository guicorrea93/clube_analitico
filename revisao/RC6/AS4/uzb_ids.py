"""RC6/AS4: provas no pacote atual da uzb-1 para os ids UZB1-001 a 025 (só leitura). Uso: python -I revisao/RC6/AS4/uzb_ids.py"""
import csv, re, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/uzb-1/pacote/'
J = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
C = list(csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')))
E = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
A = list(csv.DictReader(open(P + 'artilheiros.csv', encoding='utf-8')))
CL = {r['clube']: r for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8'))}
out = []
def o(*a): out.append(' '.join(str(x) for x in a))
def jogos(tp, a, b=None, d=None):
    return [j for j in J if j['temporada'] == tp and a in (j['mandante'], j['visitante']) and (b is None or b in (j['mandante'], j['visitante'])) and (d is None or j['data'] == d)]
def show(js):
    return ' ; '.join(f"r{j['rodada']} {j['data'] or '-'} {j['hora']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['resultado_especial']}] {j['fonte']} {j['observacao'][:100]}" for j in js)
def linha(tp, c):
    return [(r['posicao'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos'], r['situacao'], r['observacao'][:160]) for r in C if r['temporada'] == tp and r['clube'] == c]

def fecha(tp):
    t = defaultdict(lambda: [0] * 6)
    for j in J:
        if j['temporada'] != tp or j['fase'] != 'Liga' or j['gols_mandante'] == '':
            continue
        gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
            x = t[c]; x[0] += 1; x[1 + (0 if a > b else 1 if a == b else 2)] += 1; x[4] += a; x[5] += b
    dif = []
    for r in C:
        if r['temporada'] == tp:
            p = [int(r[k] or 0) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
            if t.get(r['clube']) != p:
                dif.append(f"{r['clube']} clas {p} jogos {t.get(r['clube'])}")
    return dif

o('== UZB1-001 2005:', linha('2005', 'Shurtan Guzar'), linha('2005', 'Sogdiana Jizzakh'))
for tp in ('1996', '1997', '1999', '2000', '2001'):
    d = fecha(tp)
    o(f'== UZB1-002/014 {tp}: jogos {sum(1 for j in J if j["temporada"] == tp)}, matriz ru {sum(1 for j in J if j["temporada"] == tp and "Wikip" in j["fonte"])}; clubes que não fecham: {len(d)}', d)
o('   2001 rodada 2:', show([j for j in J if j['temporada'] == '2001' and j['rodada'] == '2' and 'Navbahor Namangan' in (j['mandante'], j['visitante'])]))
o('   2001 rodada 10/34/26/6:', show([j for j in J if j['temporada'] == '2001' and ((j['rodada'] == '10' and 'Navbahor Namangan' in (j['mandante'], j['visitante'])) or (j['rodada'] == '34' and 'Dustlik' in (j['mandante'], j['visitante'])) or (j['rodada'] == '26' and 'Dustlik' in (j['mandante'], j['visitante'])) or (j['rodada'] in ('26', '6') and 'Zarafshon Navoiy' in (j['mandante'], j['visitante'])))]))
o('== UZB1-003 2000 r26:', show([j for j in J if j['temporada'] == '2000' and j['rodada'] == '26' and 'Sogdiana Jizzakh' in (j['mandante'], j['visitante'])]))
o('   2000 Sogdiana x Bukhara:', show(jogos('2000', 'Sogdiana Jizzakh', 'Bukhara')))
o('== UZB1-004:', show(jogos('2002', 'Pakhtakor', 'Zarafshon Navoiy')), '||', show(jogos('2002', 'Qizilqum', 'Kokand')), '||', show(jogos('2005', "Mash'al Mubarek", 'Metallurg Bekabad')))
o('== UZB1-005:', show(jogos('2011', 'Qizilqum', 'Bunyodkor')), '||', show(jogos('2012', 'Bukhara', 'Andijon')))
o('   fecha 2011:', fecha('2011'), '2012:', fecha('2012'))
o('== UZB1-006 2025-12-30:', show([j for j in J if j['data'] == '2025-12-30']), '| 2020 r1:', Counter(j['data'] for j in J if j['temporada'] == '2020' and j['rodada'] == '1'))
o('== UZB1-007 2015 15-16/08:', show([j for j in J if j['temporada'] == '2015' and j['data'] in ('2015-08-15', '2015-08-16')]))
o('== UZB1-008:', show(jogos('2011', 'Bunyodkor', 'Metallurg Bekabad')), '||', show(jogos('2019', 'Nasaf', 'Kokand 1912')))
o('== UZB1-009 1997 r27:', Counter(j['data'] for j in J if j['temporada'] == '1997' and j['rodada'] == '27'), [j['observacao'] for j in J if j['temporada'] == '1997' and j['rodada'] == '27'][:1])
o('== UZB1-010:', {c: CL[c]['nomes_fonte'] for c in ('Chirchiq', 'Kimyogar Chirchiq') if c in CL}, Counter(r['temporada'] for r in C if r['clube'] == 'Chirchiq'), Counter(r['temporada'] for r in C if r['clube'] == 'Kimyogar Chirchiq'))
o('== UZB1-011:', linha('2001', 'Surkhon Termez'), linha('2004', 'Dinamo Samarqand'))
o('== UZB1-012:', linha('2004', 'Surkhon Termez'), linha('2017', "Mash'al Mubarek"), linha('2021', "Mash'al Mubarek"), linha('2022', 'Lokomotiv Tashkent'), linha('2024', 'Olympic Tashkent'), linha('2024', 'Metallurg Bekabad'))
o('== UZB1-013/021 artilheiros:', [(a['temporada'], a['jogador'], a['clube'], a['gols'], a['fonte']) for a in A])
o('== UZB1-015 1997:', linha('1997', 'Atlaschi'), linha('1997', 'Khorazm'))
o('== UZB1-016:', show(jogos('1994', 'Pakhtakor', 'Neftchi Fergana', '1994-10-29')), '||', show(jogos('2002', "Mash'al Mubarek", 'Zarafshon Navoiy', '2002-04-06')), '||', show(jogos('2002', 'Nasaf', 'Traktor Tashkent', '2002-04-27')))
o('== UZB1-018 notas')
for tp, c in (('1996', "Mash'al Mubarek"), ('2001', 'Akademiya Tashkent'), ('2003', 'Kokand'), ('2003', 'Dustlik'), ('2007', 'Traktor Tashkent'), ("2007", "To'palang"), ('2017', 'Obod'), ('2007', 'Metallurg Bekabad'), ('2008', 'Bukhara'), ('2011', 'Qizilqum')):
    o('  ', tp, c, linha(tp, c))
o('   1999/2014 edição:', re.findall(r'[^;]*rebaix[^;]*', E['1999']['observacao']), re.findall(r'[^;]*rebaix[^;]*', E['2014']['observacao']))
o('== UZB1-019:', linha('2004', 'Surkhon Termez')[0][-3:] if linha('2004', 'Surkhon Termez') else '', linha('2004', 'Bukhara'), linha('2016', 'Shurtan Guzar'))
o('== UZB1-020 hora 2009+:', Counter(bool(j['hora']) for j in J if j['temporada'] >= '2009'))
o('== UZB1-022:', show([j for j in J if j['temporada'] == '1995' and 'Neftchi Fergana' in (j['mandante'], j['visitante']) and 'Bukhara' in (j['mandante'], j['visitante'])]))
o('== UZB1-024/025:', {c: CL[c] for c in ('Kokand', 'Kokand 1912', 'Guliston') if c in CL})
for tp, c in (('2000', 'Guliston'), ('2003', 'Kokand'), ('2015', 'Kokand 1912')):
    o('  ', tp, c, linha(tp, c))
o('   edições 2000/2015:', re.findall(r'[^;]*(?:Yangi|Kokand|Qo.qon)[^;]*', E['2000']['observacao'] + ';' + E['2015']['observacao']))
open('revisao/RC6/AS4/uzb_ids.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
