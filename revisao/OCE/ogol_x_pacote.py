"""Placar e data: pacote (RSSSF) x ogol (calendários já baixados pela coleta, data/coleta/<slug>/ogol/*.json).
Casa por temporada + mandante + visitante (nomes do ogol pelo nomes_fonte do clubes.csv); compara placar e data.
python -I revisao/OCE/ogol_x_pacote.py [slug...]  -> resumo; detalhes em SCRATCH/OCE/ogol_<slug>.csv"""
import csv, json, os, sys, glob
from collections import defaultdict
from datetime import date

SLUGS = sys.argv[1:] or ['nzl-1', 'tah-1', 'ncl-1', 'fij-1', 'png-1', 'sol-1', 'van-1', 'cok-1', 'sam-1']
SCRATCH = os.environ.get('OCE_SCRATCH', '.')


def lecsv(slug, nome):
    with open(os.path.join('data', 'coleta', slug, 'pacote', nome), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def norm(s):
    return ''.join(ch for ch in s.lower() if ch.isalnum())


for slug in SLUGS:
    mapa = {}
    for c in lecsv(slug, 'clubes.csv'):
        mapa[norm(c['clube'])] = c['clube']
        for nf in (c['nomes_fonte'] or '').split('|'):
            p = nf.split(':')
            if len(p) >= 2 and p[0] == 'ogol':
                mapa[norm(p[1])] = c['clube']
    pac = defaultdict(list)
    for p in lecsv(slug, 'partidas.csv'):
        pac[(p['temporada'], p['mandante'], p['visitante'])].append(p)
    temporadas = {e['temporada'] for e in lecsv(slug, 'edicoes.csv')}
    tot = ok = difp = difd = semcasa = origem_ogol = invertidos = 0
    linhas = []
    for arq in sorted(glob.glob(os.path.join('data', 'coleta', slug, 'ogol', '*.json'))):
        base = os.path.basename(arq)[:-5]
        t = base.replace('-', '/') if base.replace('-', '/') in temporadas else base
        if t not in temporadas:
            continue
        try:
            jogos = json.load(open(arq, encoding='utf-8'))
        except Exception:
            continue
        if isinstance(jogos, dict):
            jogos = jogos.get('jogos', [])
        for x in jogos:
            if x.get('gols_mandante') is None:
                continue
            m = mapa.get(norm(x['mandante'])); v = mapa.get(norm(x['visitante']))
            if not m or not v:
                semcasa += 1
                continue
            cand = pac.get((t, m, v), [])
            if not cand:
                semcasa += 1
                linhas.append((t, x['data'], m, v, f"{x['gols_mandante']}-{x['gols_visitante']}", '', '', 'sem jogo no pacote'))
                continue
            tot += 1
            # o jogo do pacote mais próximo na data
            def dist(p):
                try:
                    return abs((date.fromisoformat(p['data']) - date.fromisoformat(x['data'])).days)
                except Exception:
                    return 999
            iguais = [q for q in cand if (q['gols_mandante'], q['gols_visitante']) == (str(x['gols_mandante']), str(x['gols_visitante']))]
            p = min(iguais or cand, key=dist)
            if not iguais:
                inv = [q for q in pac.get((t, v, m), []) if (q['gols_mandante'], q['gols_visitante']) == (str(x['gols_visitante']), str(x['gols_mandante']))]
                if inv and min(dist(q) for q in inv) <= 1:
                    invertidos += 1
                    continue
            if p['fonte'].lower().startswith('ogol') or 'ogol:' in p['fonte_id'] and not p['fonte_id'].startswith('rsssf'):
                origem_ogol += 1
            placar_ok = (str(x['gols_mandante']), str(x['gols_visitante'])) == (p['gols_mandante'], p['gols_visitante'])
            data_ok = p['data'] == x['data'] or dist(p) <= 1
            if placar_ok and data_ok:
                ok += 1
            else:
                if not placar_ok:
                    difp += 1
                if not data_ok:
                    difd += 1
                linhas.append((t, x['data'], m, v, f"{x['gols_mandante']}-{x['gols_visitante']}", p['data'],
                               f"{p['gols_mandante']}-{p['gols_visitante']}{(' ' + p['resultado_especial']) if p['resultado_especial'] else ''}",
                               ('placar ' if not placar_ok else '') + ('data' if not data_ok else '') + f" | fonte pacote {p['fonte']} {p['fonte_id']}"))
    print(f"{slug}: casados {tot} (dos quais vindos do ogol {origem_ogol}), iguais {ok}, placar diferente {difp}, data diferente (>1 dia) {difd}, sem casar {semcasa}, mando invertido (mesmo jogo) {invertidos}")
    with open(os.path.join(SCRATCH, f'ogol_{slug}.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['temporada', 'data_ogol', 'mandante', 'visitante', 'placar_ogol', 'data_pacote', 'placar_pacote', 'diferenca'])
        w.writerows(linhas)
