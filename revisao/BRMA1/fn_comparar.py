"""Revisão BRMA1/BRSE1 (copiado de revisao/BRC/fn_comparar.py em 23/12/2026): compara os jogos do Futebol Nacional ou da
Bola n@ Área com o PACOTE: casa os nomes por edição (votos pelos jogos da mesma data) e confere placar e data.
Uso (raiz): python -I revisao/BRMA1/fn_comparar.py <PREFIXO> fn_jogos.json|bola_jogos.json <saida.txt>
(arquivos em revisao/<PREFIXO>/)"""
import json, re, sys, os, collections, datetime, unicodedata
import csv
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
AQUI = os.path.join(RAIZ, 'revisao', sys.argv[1])
ENTRA = sys.argv[2]
SAI = sys.argv[3]


def pacote(slug, arq):
    with open(os.path.join(RAIZ, 'data', 'coleta', slug, 'pacote', arq), encoding='utf-8') as f:
        return list(csv.DictReader(f))

fnj = json.load(open(os.path.join(AQUI, ENTRA), encoding='utf-8'))


def iso(d):
    return '%s-%s-%s' % (d[6:10], d[3:5], d[:2]) if d else ''


def placar(s):
    m = re.match(r'(\d+)\s*[x-]\s*(\d+)', s or '')
    return (int(m[1]), int(m[2])) if m else None


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z]', '', re.sub(r'-(ma|se)\b|\((sao luis|estancia|maruim|carmopolis)\)', '', s))


def dias(a, b):
    try:
        return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days)
    except ValueError:
        return 9999


ALIAS = {('bra-ma-1', 'SA Imperatriz'): 'Imperatriz', ('bra-ma-1', 'MAC'): 'Maranhão',
         ('bra-ma-1', 'Santa Quitéria'): 'Luminense', ('bra-ma-1', 'Boa Vontade'): 'Lago Verde',
         ('bra-se-1', 'Olímpico'): 'Pirambu', ('bra-se-1', 'Lagarto'): 'Lagarto EC', ('bra-se-1', 'Santa Cruz'): 'Santa Cruz (Estância)',
         ('bra-se-1', 'Ipiranga'): 'Ipiranga (Maruim)', ('bra-se-1', 'Itabaiana Coritiba'): 'Coritiba-SE'}
linhas = []
tot = collections.Counter()
for slug, eds in fnj.items():
    pt = pacote(slug, 'partidas.csv')
    for ano, d in eds.items():
        fj = [j for j in d['jogos'] if placar(j['placar'])]
        if not fj:
            continue
        pj = [p for p in pt if p['temporada'] == ano]
        # mapa de nomes: votos por jogos na mesma data com o mesmo placar
        votos = collections.defaultdict(collections.Counter)
        for j in fj:
            for p in pj:
                if p['data'] == iso(j['data']):
                    votos[j['mandante']][p['mandante']] += 2 if placar(j['placar']) == (int(p['gols_mandante'] or -1), int(p['gols_visitante'] or -1)) else 1
                    votos[j['visitante']][p['visitante']] += 2 if placar(j['placar']) == (int(p['gols_mandante'] or -1), int(p['gols_visitante'] or -1)) else 1
        nomes_p = {p['mandante'] for p in pj} | {p['visitante'] for p in pj}
        mapa = {}
        for n in {j['mandante'] for j in fj} | {j['visitante'] for j in fj}:
            exato = [x for x in nomes_p if ch(x) == ch(n)]
            cand = [x for x in nomes_p if len(ch(n)) > 3 and (ch(n) in ch(x) or ch(x) in ch(n))]
            if ALIAS.get((slug, n)) in nomes_p:
                mapa[n] = ALIAS[(slug, n)]
            elif len(exato) == 1:
                mapa[n] = exato[0]
            elif len(cand) == 1:
                mapa[n] = cand[0]
            elif votos[n]:
                mapa[n] = votos[n].most_common(1)[0][0]
        usados = set()
        for j in fj:
            m, v, pl, dt = mapa.get(j['mandante']), mapa.get(j['visitante']), placar(j['placar']), iso(j['data'])
            cands = [p for p in pj if {p['mandante'], p['visitante']} == {m, v} and p['id'] not in usados]
            tot[slug, 'fn'] += 1
            if not cands:
                linhas.append((slug, ano, 'FALTA NO PACOTE', '%s %s %s x %s %s [%s]' % (dt, j['mandante'], pl[0], pl[1], j['visitante'], j['fase'])))
                continue
            def chave(p):
                mesmo = p['mandante'] == m
                g = (int(p['gols_mandante']), int(p['gols_visitante'])) if p['gols_mandante'] != '' else None
                if g and not mesmo:
                    g = g[::-1]
                return (dias(p['data'], dt), g != pl)
            p = min(cands, key=chave)
            usados.add(p['id'])
            mesmo = p['mandante'] == m
            g = (int(p['gols_mandante']), int(p['gols_visitante'])) if p['gols_mandante'] != '' else None
            if g and not mesmo:
                g = g[::-1]
            tot[slug, 'casados'] += 1
            ok_p, ok_d = g == pl, p['data'] == dt
            tot[slug, 'placar_ok'] += ok_p
            tot[slug, 'data_ok'] += ok_d
            if not ok_p or not ok_d:
                linhas.append((slug, ano, 'PLACAR' if not ok_p else 'DATA', 'FN %s %s %s x %s %s [%s] | pacote %s %s %s x %s %s [%s]%s' % (
                    dt, j['mandante'], pl[0], pl[1], j['visitante'], j['fase'], p['data'], p['mandante'], p['gols_mandante'],
                    p['gols_visitante'], p['visitante'], p['fase'], '' if mesmo else ' (mando invertido)')))
        sobra = [p for p in pj if p['id'] not in usados and p['gols_mandante'] != '']
        tot[slug, 'pacote_sem_par'] += len(sobra)
        if len(sobra) and len(sobra) <= 12:
            for p in sobra:
                linhas.append((slug, ano, 'SÓ NO PACOTE', '%s %s %s x %s %s [%s]' % (p['data'], p['mandante'], p['gols_mandante'], p['gols_visitante'], p['visitante'], p['fase'])))
        elif sobra:
            linhas.append((slug, ano, 'SÓ NO PACOTE', '%d jogos' % len(sobra)))
        linhas.append((slug, ano, 'RESUMO', 'FN %d jogos com placar; pacote %d' % (len(fj), len(pj))))
with open(os.path.join(AQUI, SAI), 'w', encoding='utf-8') as f:
    for l in linhas:
        f.write('\t'.join(l) + '\n')
    for k, v in sorted(tot.items()):
        f.write('%s\t%s\t%d\n' % (k[0], k[1], v))
print(open(os.path.join(AQUI, SAI), encoding='utf-8').read()[-3000:])
