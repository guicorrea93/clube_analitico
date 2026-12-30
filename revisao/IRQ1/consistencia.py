"""Revisão IRQ1/JOR1 (30/12/2026): conferências internas do pacote extraído do commit (pasta dada): tabela dos jogos x
classificação final (só edições de fase única), situação (campeão/rebaixado/acesso) x presença na edição seguinte,
resultado_especial, gols com autor x placar, autores com lixo, observações de várias linhas. Uso:
python -I revisao/IRQ1/consistencia.py <pasta>"""
import csv, re, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
eds = ler('edicoes.csv'); fases = defaultdict(list); jogos = defaultdict(list); cf = defaultdict(list)
for f in ler('fases.csv'): fases[f['temporada']].append(f)
for j in ler('partidas.csv'): jogos[j['temporada']].append(j)
for r in ler('classificacao_final.csv'): cf[r['temporada']].append(r)
ordem = [e['temporada'] for e in eds]
print('== tabela dos jogos x classificação final (edições com 1 fase)')
for e in eds:
    t = e['temporada']
    if len(fases[t]) != 1 or not jogos[t]: continue
    pv = int(e['pontos_vitoria'] or 2)
    tb = defaultdict(lambda: [0] * 7)
    for j in jogos[t]:
        if j['gols_mandante'] == '': continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, p, q in ((j['mandante'], a, b), (j['visitante'], b, a)):
            r = tb[c]; r[0] += 1; r[4] += p; r[5] += q
            r[1 if p > q else 2 if p == q else 3] += 1
    dif = []
    for r in cf[t]:
        if r['jogos'] == '': continue
        nos = [int(r[k] or 0) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
        if tb[r['clube']][:6] != nos:
            dif.append(f"{r['clube']} tabela {nos} x jogos {tb[r['clube']][:6]}")
    if dif: print(f'  {t} ({len(jogos[t])} jogos): ' + ' | '.join(dif[:6]) + (f' (+{len(dif)-6})' if len(dif) > 6 else ''))
print('== situação x edição seguinte')
for i, t in enumerate(ordem[:-1]):
    prox = {r['clube'] for r in cf[ordem[i + 1]]}
    agora = {r['clube'] for r in cf[t]}
    reb = {r['clube'] for r in cf[t] if 'rebaix' in r['situacao']}
    ficou = sorted(c for c in reb if c in prox)
    saiu = sorted(c for c in agora - prox - reb)
    entrou = sorted(prox - agora)
    print(f"  {t} -> {ordem[i+1]}: rebaixados {sorted(reb)}; rebaixado e na seguinte {ficou}; saiu sem marca {saiu}; entrou {entrou}")
print('== situacao (valores)', Counter(r['situacao'] for v in cf.values() for r in v))
print('== resultado_especial', Counter(j['resultado_especial'] for v in jogos.values() for j in v))
for v in jogos.values():
    for j in v:
        if j['resultado_especial']: print('  ', j['temporada'], j['data'], j['mandante'], j['gols_mandante'], 'x', j['gols_visitante'], j['visitante'], j['resultado_especial'], j['observacao'][:120])
        if j['penaltis_mandante']: print('   pen', j['temporada'], j['fase'], j['mandante'], j['gols_mandante'], j['gols_visitante'], j['visitante'], j['penaltis_mandante'], j['penaltis_visitante'])
gols = defaultdict(list)
for g in ler('gols.csv'): gols[g['partida_id']].append(g)
pid = {j['id']: j for v in jogos.values() for j in v}
print('== gols com autor: ids que não existem', [k for k in gols if k not in pid][:10])
mais = []
for k, gs in gols.items():
    j = pid.get(k)
    if not j: continue
    c = Counter(g['clube'] for g in gs)
    if c[j['mandante']] > int(j['gols_mandante']) or c[j['visitante']] > int(j['gols_visitante']) or set(c) - {j['mandante'], j['visitante']}:
        mais.append(f"{j['temporada']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}: {dict(c)}")
print('== gols com autor a mais que o placar ou clube estranho:', len(mais)); [print('  ', m) for m in mais[:15]]
lixo = Counter(g['jogador'] for v in gols.values() for g in v if re.search(r'[\x80-\x9f\ufffd]|Ã|Â|\?|\d', g['jogador']))
print('== autores com lixo:', lixo.most_common(15))
curto = Counter(g['jogador'] for v in gols.values() for g in v if len(g['jogador']) <= 3)
print('== autores curtos:', curto.most_common(15))
print('== tipos de gol', Counter(g['tipo'] for v in gols.values() for g in v))
print('== minuto > 130 ou vazio', sum(1 for v in gols.values() for g in v if g['minuto'] and int(g['minuto']) > 130), sum(1 for v in gols.values() for g in v if not g['minuto']))
print('== edições: campeão fora do 1º / vice fora do 2º')
for e in eds:
    t = e['temporada']; tab = {int(r['posicao']): r['clube'] for r in cf[t]}
    if e['campeao'] and tab.get(1) != e['campeao']: print('  ', t, 'campeão', e['campeao'], '1º', tab.get(1))
    if e['vice'] and tab.get(2) != e['vice']: print('  ', t, 'vice', e['vice'], '2º', tab.get(2))
    pos = Counter(r['posicao'] for r in cf[t])
    if any(v > 1 for v in pos.values()): print('  ', t, 'posição repetida', [k for k, v in pos.items() if v > 1])
