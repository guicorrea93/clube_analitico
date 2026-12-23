"""Compara jogos de uma fonte (bola_jogos.json ou fn_jogos.json em revisao/<PREFIXO>/) com o pacote: casa os nomes por
edição (apelidos abaixo, nome sem acento, votos pelos jogos da mesma data) e confere placar e data (copiado de
revisao/BRC/fn_comparar.py). Uso (raiz): python -I revisao/BRES1/comparar.py <slug> <arquivo.json> > SCRATCH/RC6/<PREFIXO>/x.txt"""
import collections, datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote, ch, PREF, RAIZ

SLUG, ENTRA = sys.argv[1], sys.argv[2]
fnj = json.load(open(os.path.join(RAIZ, 'revisao', PREF[SLUG], ENTRA), encoding='utf-8'))[SLUG]
ALIAS = {
    'bra-es-1': {'Rio Branco VN': 'Rio Branco de Venda Nova', 'Rio Branco (VN)': 'Rio Branco de Venda Nova', 'Rio Branco(VN)': 'Rio Branco de Venda Nova',
                 'Rio Branco-VN': 'Rio Branco de Venda Nova', 'Rio Branco-VNI': 'Rio Branco de Venda Nova', 'Rio Branco-VIT': 'Rio Branco-ES', 'Rio Branco/VN': 'Rio Branco de Venda Nova',
                 'Linhares': None, 'Espírito Santo': 'Espírito Santo FC', 'Desportiva Capixaba': 'Desportiva-ES',
                 'Atlético Itapemirim': 'At. Itapemirim', 'Nova Venécia': None, 'CTE': 'CTE Colatina'},
    'bra-to-1': {'União': 'União Atlético', 'União Araguainense': 'União Atlético', 'Tocantins de Palmas': 'Tocantins-TO',
                 'Tocantins de Miracema': 'Tocantins Miracema', 'Tocantins(M)': 'Tocantins Miracema', 'Clube dos Trinta': 'Clube dos XXX', 'Capital': 'Capital FC'},
    'bra-ap-1': {'Guarani': 'Guarany-AP'},
}[SLUG]


def iso(d):
    return '%s-%s-%s' % (d[6:10], d[3:5], d[:2]) if d and re.match(r'\d\d/\d\d/\d{4}', d) else (d or '')


def placar(s):
    m = re.match(r'(\d+)\s*[x-]\s*(\d+)', s or '')
    return (int(m[1]), int(m[2])) if m else None


def dias(a, b):
    try:
        return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days)
    except ValueError:
        return 9999


pt = pacote(SLUG, 'partidas.csv')
linhas, tot = [], collections.Counter()
for ano, d in sorted(fnj.items()):
    fj = [j for j in d['jogos'] if placar(j['placar'])]
    pj = [p for p in pt if p['temporada'] == ano]
    if not fj or not pj:
        continue
    def g(p):
        return (int(p['gols_mandante']), int(p['gols_visitante'])) if p['gols_mandante'] != '' else None
    votos = collections.defaultdict(collections.Counter)
    for j in fj:
        for p in pj:
            if p['data'] == iso(j['data']):
                w = 2 if placar(j['placar']) == g(p) else 1
                votos[j['mandante']][p['mandante']] += w
                votos[j['visitante']][p['visitante']] += w
    nomes_p = {p['mandante'] for p in pj} | {p['visitante'] for p in pj}
    if SLUG == 'bra-to-1':  # "Tocantins": o de Miracema, menos em 2008-2013 (o de Palmas); "Atlético" (2002-2005) é o de Palmas
        ALIAS['Tocantins'] = 'Tocantins-TO' if 2006 <= int(ano) <= 2013 else 'Tocantins Miracema'
        ALIAS['Intercap'] = 'Paraíso' if int(ano) >= 2007 else 'Intercap'
    mapa = {}
    for n in {j['mandante'] for j in fj} | {j['visitante'] for j in fj}:
        exato = [x for x in nomes_p if ch(x) == ch(n)]
        cand = [x for x in nomes_p if len(ch(n)) > 3 and (ch(n) in ch(x) or ch(x) in ch(n))]
        if ALIAS.get(n) in nomes_p:
            mapa[n] = ALIAS[n]
        elif len(exato) == 1:
            mapa[n] = exato[0]
        elif votos[n] and (n in ALIAS or len(cand) != 1):
            mapa[n] = votos[n].most_common(1)[0][0]
        elif len(cand) == 1:
            mapa[n] = cand[0]
        elif votos[n]:
            mapa[n] = votos[n].most_common(1)[0][0]
    usados = set()
    for j in fj:
        m, v, pl, dt = mapa.get(j['mandante']), mapa.get(j['visitante']), placar(j['placar']), iso(j['data'])
        cands = [p for p in pj if {p['mandante'], p['visitante']} == {m, v} and p['id'] not in usados]
        tot['fonte'] += 1
        if not cands:
            linhas.append((ano, 'FALTA NO PACOTE', '%s %s %s x %s %s [%s]' % (dt, j['mandante'], pl[0], pl[1], j['visitante'], j['fase'])))
            continue
        def gg(p):
            x = g(p)
            return x if (x is None or p['mandante'] == m) else x[::-1]
        p = min(cands, key=lambda p: (dias(p['data'], dt), gg(p) != pl))
        usados.add(p['id'])
        tot['casados'] += 1
        ok_p, ok_d = gg(p) == pl, p['data'] == dt
        if p['resultado_especial'] == 'awd' and pl in ((3, 0), (0, 3), (1, 0), (0, 1), (2, 0), (0, 2)):
            ok_p = True  # W.O. sem gols no pacote (D-59), placar simbólico na fonte
            tot['awd'] += 1
        tot['placar_ok'] += ok_p
        tot['data_ok'] += ok_d
        dec = ano[:3] + '0s'
        tot[dec + ' casados'] += 1
        tot[dec + ' placar_ok'] += ok_p
        tot[dec + ' data_ok'] += ok_d
        if not ok_p or not ok_d:
            linhas.append((ano, 'PLACAR' if not ok_p else 'DATA', 'fonte %s %s %s x %s %s [%s] | pacote %s %s %s x %s %s [%s] %s%s' % (
                dt, j['mandante'], pl[0], pl[1], j['visitante'], j['fase'], p['data'], p['mandante'], p['gols_mandante'],
                p['gols_visitante'], p['visitante'], p['fase'], p['resultado_especial'], '' if p['mandante'] == m else ' (mando invertido)')))
    sobra = [p for p in pj if p['id'] not in usados and p['gols_mandante'] != '']
    tot['pacote_sem_par'] += len(sobra)
    for p in sobra[:15]:
        linhas.append((ano, 'SÓ NO PACOTE', '%s %s %s x %s %s [%s]' % (p['data'], p['mandante'], p['gols_mandante'], p['gols_visitante'], p['visitante'], p['fase'])))
    if len(sobra) > 15:
        linhas.append((ano, 'SÓ NO PACOTE', '... mais %d' % (len(sobra) - 15)))
    linhas.append((ano, 'RESUMO', 'fonte %d jogos com placar; pacote %d; mapa %s' % (len(fj), len(pj), {k: v for k, v in mapa.items() if ch(k) != ch(v)})))
for l in linhas:
    print('\t'.join(l))
for k, v in sorted(tot.items()):
    print('TOTAL\t%s\t%d' % (k, v))
