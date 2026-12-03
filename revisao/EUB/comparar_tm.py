"""Compara os jogos do pacote com a temporada do transfermarkt (placar e data).
Uso: python -I -X utf8 revisao/EUB/comparar_tm.py <slug> <ano_inicio> [<ano_inicio>...]"""
import sys, os, glob, difflib, datetime
sys.path.insert(0, os.path.dirname(__file__))
from carregar import pacote, RAIZ
import tm

URL = {'tur-1': 'super-lig_gesamtspielplan_wettbewerb_TR1', 'gre-1': 'super-league-1_gesamtspielplan_wettbewerb_GR1',
       'cyp-1': 'protathlima-cyta_gesamtspielplan_wettbewerb_ZYP1'}
ALIAS = {  # nome do transfermarkt (normalizado) -> nome do pacote
    'fenerbahce': 'Fenerbahçe', 'besiktasjk': 'Beşiktaş', 'galatasaray': 'Galatasaray', 'mkeankaragucu': 'Ankaragücü',
    'ankaragucu': 'Ankaragücü', 'istanbulbasaksehir': 'İstanbul Başakşehir', 'basaksehir': 'İstanbul Başakşehir',
    'olympiacospiraeus': 'Olympiacos', 'olympiakospiraeus': 'Olympiacos', 'aekathens': 'AEK Atenas',
    'paokthessaloniki': 'PAOK', 'aristhessaloniki': 'Aris Salônica', 'panathinaikosathens': 'Panathinaikos',
    'aellimassol': 'AEL Limassol', 'apoelnicosia': 'APOEL', 'omonianicosia': 'Omonia', 'aeklarnaca': 'AEK Larnaca',
    'anorthosisfamagusta': 'Anorthosis', 'osmanlisporfk': 'Ankaraspor', 'osmanlispor': 'Ankaraspor', 'buyuksehirbelediyespor': 'İstanbul Başakşehir', 'istanbulbuyuksehirbelediyespor': 'İstanbul Başakşehir', 'pafosfc': 'Pafos FC', 'apollonlimassol': 'Apollon Limassol',
}


def mapa_nomes(tmj, pj):
    nomes = sorted({x['mandante'] for x in pj} | {x['visitante'] for x in pj})
    nn = {tm.norm(n): n for n in nomes}
    out = {}
    for t in sorted({x['m'] for x in tmj} | {x['v'] for x in tmj}):
        k = tm.norm(t)
        if k in ALIAS and ALIAS[k] in nomes:
            out[t] = ALIAS[k]; continue
        if k in nn:
            out[t] = nn[k]; continue
        best = max(nomes, key=lambda n: difflib.SequenceMatcher(None, k, tm.norm(n)).ratio())
        out[t] = best
    return out


def comparar(slug, ano, verbose=True):
    pat = os.path.join(RAIZ, 'data', 'cache', 'revisao', 'EUB', f'www.transfermarkt.com_{URL[slug]}_saison_id_{ano}_*')
    arqs = glob.glob(pat)
    if not arqs:
        print('sem página', slug, ano); return None
    tmj = tm.jogos(open(arqs[0], encoding='utf-8').read())
    temp = f'{ano}/{str(ano + 1)[-2:]}'
    pj = [x for x in pacote(slug, 'partidas') if x['temporada'] == temp]
    mp = mapa_nomes(tmj, pj)
    por_par = {}
    for x in pj:
        por_par.setdefault((x['mandante'], x['visitante']), []).append(x)
    ok_p = ok_d = n = 0
    difs = []
    usados = set()
    for g in tmj:
        if g['gm'] is None:
            continue
        m, v = mp[g['m']], mp[g['v']]
        cand = [x for x in por_par.get((m, v), []) if x['id'] not in usados]
        if not cand:
            difs.append(('sem jogo no pacote', g['data'], f"{m} x {v}", g['res'])); continue
        if g['data']:
            d0 = datetime.date.fromisoformat(g['data'])
            cand.sort(key=lambda x: abs((datetime.date.fromisoformat(x['data']) - d0).days) if x['data'] else 999)
        x = cand[0]; usados.add(x['id']); n += 1
        if x['gols_mandante'] == str(g['gm']) and x['gols_visitante'] == str(g['gv']):
            ok_p += 1
        else:
            difs.append(('placar', x['data'], f"{m} x {v}", f"pacote {x['gols_mandante']}-{x['gols_visitante']} ({x['resultado_especial']}) / TM {g['res']}"))
        if x['data'] == g['data']:
            ok_d += 1
        else:
            difs.append(('data', x['data'], f"{m} x {v}", f"pacote {x['data']} / TM {g['data']}"))
    if verbose:
        print(f'== {slug} {temp}: TM {len(tmj)} jogos, pacote {len(pj)}; casados {n}; placar igual {ok_p}; data igual {ok_d}')
        mal = {k: v for k, v in mp.items() if tm.norm(k) != tm.norm(v)}
        print('   nomes:', mal)
        for d in difs:
            print('  ', *d)
    return n, ok_p, ok_d, difs


if __name__ == '__main__':
    slug = sys.argv[1]
    for a in sys.argv[2:]:
        comparar(slug, int(a))
