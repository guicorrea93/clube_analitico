"""RC6/AS4: provas no pacote atual da aus-1 para os ids AUS1-003 a 032 (só leitura). Uso: python -I revisao/RC6/AS4/aus_ids.py"""
import csv, re, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/aus-1/pacote/'
J = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
C = list(csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')))
E = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
CL = {r['clube']: r for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8'))}
out = []
def o(*a): out.append(' '.join(str(x) for x in a))

def jogo(tp, m, v, d=None):
    return [j for j in J if j['temporada'] == tp and j['mandante'] == m and j['visitante'] == v and (d is None or j['data'] == d)]

def show(js):
    return '; '.join(f"{j['data'] or '-'} {j['hora'] or ''} {j['fase']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['resultado_especial']}] {j['observacao'][:120]}" for j in js)

o('== AUS1-003 finais')
for tp in ('1997/98', '1998/99', '2000/01'):
    f = [j for j in J if j['temporada'] == tp and j['fase'] != 'Liga']
    gf = [j for j in f if j['fase'] == 'Final']
    o(tp, len(f), 'jogos da fase final; Final:', show(gf))
    o('   premier:', re.findall(r'Premier\)?: [^;]*', E[tp]['observacao']))
o('== AUS1-004 datas')
sd = Counter(j['temporada'] for j in J if not j['data'])
o('sem data por temporada:', dict(sd))
o('gols_texto com data (dd Mon yy) 1996/97 e 1997/98:', sum(1 for j in J if j['temporada'] in ('1996/97', '1997/98') and re.search(r'\d{1,2} [A-Z][a-z]{2} \d{2}', j['gols_texto'])))
o('1983 St George x APIA:', show(jogo('1983', 'St George', 'APIA Leichhardt')))
for tp in ('1984', '1985', '1992/93', '1987'):
    o(tp, 'fase final sem data:', sum(1 for j in J if j['temporada'] == tp and j['fase'] != 'Liga' and not j['data']), '; 1987 Liga sem data:', sum(1 for j in J if j['temporada'] == tp and not j['data']))
o('== AUS1-008 saídas (trecho da observação da edição)')
for tp, nomes in (('1978', 'Western Suburbs'), ('1986', '11 clubes'), ('1994/95', 'excluídos'), ('1996/97', 'Collingwood'), ('1998/99', 'West Adelaide'), ('1999/00', 'Newcastle Breakers'),
                  ('2000/01', 'Canberra'), ('2002/03', 'Adelaide City'), ('2006/07', 'New Zealand Knights'), ('2010/11', 'Fury'), ('2011/12', 'Gold Coast'), ('2024/25', 'Western United')):
    ob = E[tp]['observacao']
    i = ob.find(nomes.split()[0])
    o(tp, nomes, '->', ob[max(0, i - 60): i + 120] if i >= 0 else 'NÃO ACHEI')
o('== AUS1-009 Carlton 2000/01:', [ (r['posicao'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['observacao'][:100]) for r in C if r['temporada'] == '2000/01' and 'Carlton' in r['clube']])
o('== AUS1-010 ajustes')
for r in C:
    if r['ajuste_pontos'] and (r['temporada'], r['clube']) in (('1992/93', 'Preston Lions'), ('2000/01', 'Eastern Pride'), ('2006/07', 'Sydney FC')):
        o(r['temporada'], r['clube'], r['ajuste_pontos'], '|', r['observacao'][:200])
o('   2000/01 "também saiu":', 'também saiu' in E['2000/01']['observacao'])
for tp in ('1992/93', '2000/01', '2006/07'):
    o('   ', tp, re.findall(r'[^;]*ponto\(s\) na tabela[^;]*', E[tp]['observacao']))
o('== AUS1-011 datas')
for tp, m, v in (('2010/11', 'Gold Coast United', 'Brisbane Roar'), ('2013/14', 'Wellington Phoenix', 'Melbourne Victory'), ('2021/22', 'Newcastle Jets', 'Melbourne City'),
                 ('2021/22', 'Western United de Melbourne', 'Newcastle Jets'), ('2023/24', 'Adelaide United', 'Central Coast Mariners'), ('2023/24', 'Western Sydney Wanderers', 'Wellington Phoenix'),
                 ('2023/24', 'Perth Glory', 'Newcastle Jets'), ('2021/22', 'Melbourne City', 'Western Sydney Wanderers'), ('2018/19', 'Adelaide United', 'Melbourne City')):
    o(tp, show(jogo(tp, m, v)))
o('== AUS1-012 awd')
for tp, m, v in (('1979', 'South Melbourne', 'Sydney Olympic'), ('1979', 'Heidelberg United', 'South Melbourne'), ('1979', 'Newcastle KB United', 'South Melbourne'), ('1987', 'Heidelberg United', 'Footscray JUST')):
    o(tp, show(jogo(tp, m, v)))
o('== AUS1-013 hora')
hs = Counter((j['temporada'] >= '2009/10', bool(j['hora'])) for j in J if j['fonte'].startswith('ogol') or j['temporada'] >= '2005/06')
o('(desde 2009/10, tem hora):', dict(hs))
o(show(jogo('2016/17', 'Brisbane Roar', 'Melbourne Victory', '2016-10-07')))
o('horas mais comuns 2009/10+:', Counter(j['hora'][:2] for j in J if j['temporada'] >= '2009/10' and j['hora']).most_common(8))
o('horas de Perth em casa:', Counter(j['hora'][:2] for j in J if j['temporada'] >= '2009/10' and j['hora'] and j['mandante'] == 'Perth Glory').most_common(4))
o('horas de Wellington em casa:', Counter(j['hora'][:2] for j in J if j['temporada'] >= '2009/10' and j['hora'] and j['mandante'] == 'Wellington Phoenix').most_common(4))
o('== AUS1-014 1979:', E['1979']['pontos_vitoria'], [(r['clube'], r['vitorias'], r['empates'], r['pontos'], r['ajuste_pontos'], r['observacao'][:80]) for r in C if r['temporada'] == '1979' and r['ajuste_pontos']][:4])
o('   ', re.findall(r'[^;]*bônus[^;]*', E['1979']['observacao']))
o('== AUS1-015 premier')
for tp in ('1984', '1985', '1986', '1989/90', '1990/91', '1998/99', '2000/01'):
    o(tp, re.findall(r'Premier\)?: [^;]*', E[tp]['observacao']))
o('== AUS1-016')
for tp in ('1978', '1979', '1980', '1982', '1987'):
    o(tp, E[tp]['formato'], '|', re.findall(r'[^;]*(?:não valia|sem título|fase final depois)[^;]*', E[tp]['observacao']))
o('== AUS1-017 1983:', [(r['clube'], r['gols_pro'], r['gols_contra']) for r in C if r['temporada'] == '1983' and r['clube'] in ('APIA Leichhardt', 'West Adelaide')])
o('== AUS1-019/020 notas')
for tp in ('1977', '1979', '1981', '1982'):
    o(tp, 'notas AUS1-019 nos jogos:', sum(1 for j in J if j['temporada'] == tp and 'ozfootball dá' in j['observacao']), '| edição:', re.findall(r'[^;]*ozfootball dá[^;]*', E[tp]['observacao'])[:1])
for tp, m, v in (('1984', 'Heidelberg United', 'Melbourne Knights'), ('1985', 'Preston Lions', 'Melbourne Knights'), ('1989', 'Sydney Olympic', 'Melbourne Knights'), ('1992/93', 'West Adelaide', 'Adelaide City'), ('1992/93', 'Adelaide City', 'West Adelaide')):
    o(tp, show([j for j in jogo(tp, m, v) if j['fase'] != 'Liga']))
o('== AUS1-021 a 024 clubes:', [c for c in ('Brisbane Lions', 'Brisbane Roar', 'Newcastle Breakers', 'Newcastle Jets', 'Football Kingz', 'New Zealand Knights', 'Eastern Pride', 'Falcons 2000') if c in CL])
o('   Eastern Pride nomes_fonte:', CL.get('Eastern Pride', {}).get('nomes_fonte'))
o('== AUS1-025 1984:', re.findall(r'[^;]*KB United[^;]*', E['1984']['observacao']))
o('== AUS1-029:', show(jogo('2021/22', 'Western United de Melbourne', 'Sydney FC', '2022-02-23')), '||', show(jogo('2021/22', 'Sydney FC', 'Melbourne City', '2022-02-26')))
o('== AUS1-031 mando repetido (mesmo mandante 2x no par, fase Liga, 1998/99, 2000/01, 2001/02)')
for tp in ('1998/99', '2000/01', '2001/02', '1999/00'):
    par = defaultdict(list)
    for j in J:
        if j['temporada'] == tp and j['fase'] == 'Liga':
            par[frozenset((j['mandante'], j['visitante']))].append(j['mandante'])
    rep = [tuple(k) for k, v in par.items() if len(v) == 2 and v[0] == v[1]]
    o(tp, len(rep), rep)
open('revisao/RC6/AS4/aus_ids.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
