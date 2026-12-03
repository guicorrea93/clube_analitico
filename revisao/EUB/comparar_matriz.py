"""Compara os placares do pacote com a matriz de um artigo da Wikipédia (tr/el), casando os clubes pelos números.
Uso: python -I -X utf8 revisao/EUB/comparar_matriz.py <slug> <temporada> <lang> <titulo> [marca]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from carregar import pacote
from baixar import wiki
import matriz_wiki as mw
from collections import defaultdict


def vetor(jogos):
    v = defaultdict(lambda: [0, 0, 0, 0, 0])
    for m, a, gm, gv in jogos:
        for t, gp, gc in ((m, gm, gv), (a, gv, gm)):
            x = v[t]
            x[0 if gp > gc else 1 if gp == gc else 2] += 1
            x[3] += gp; x[4] += gc
    return v


def comparar(slug, temp, lang, titulo, marca=None, fases=None, verbose=True):
    w = wiki(lang, titulo)
    if not w:
        print('sem artigo', titulo); return None
    jw = mw.modulo(w)
    if not jw:
        jw, _ = mw.tabela(w, marca)
    pj = [x for x in pacote(slug, 'partidas') if x['temporada'] == temp and not x['fase'].startswith('Desempate')
          and (fases is None or x['fase'] in fases) and x['gols_mandante'] != '']
    jp = [(x['mandante'], x['visitante'], int(x['gols_mandante']), int(x['gols_visitante'])) for x in pj]
    vw, vp = vetor(jw), vetor(jp)
    pares = sorted((sum(abs(a - b) for a, b in zip(vw[t], vp[u])), t, u) for t in vw for u in vp)
    mp, usados = {}, set()
    for d, t, u in pares:
        if t not in mp and u not in usados:
            mp[t] = u; usados.add(u)
    pk = defaultdict(list)
    for x in pj:
        pk[(x['mandante'], x['visitante'])].append(x)
    ok, difs, n = 0, [], 0
    for m, a, gm, gv in jw:
        if m not in mp or a not in mp:
            continue
        c = pk.get((mp[m], mp[a]))
        if not c:
            difs.append(f'sem jogo no pacote: {mp[m]} x {mp[a]} {gm}-{gv}'); continue
        n += 1
        if any(x['gols_mandante'] == str(gm) and x['gols_visitante'] == str(gv) for x in c):
            ok += 1
        else:
            difs.append(f"{mp[m]} x {mp[a]}: pacote {[x['gols_mandante']+'-'+x['gols_visitante']+(' '+x['resultado_especial'] if x['resultado_especial'] else '') for x in c]} / wiki {gm}-{gv}")
    if verbose:
        print(f'== {slug} {temp} ({lang}: {titulo}): wiki {len(jw)} jogos, pacote {len(jp)}; casados {n}; placar igual {ok}')
        print('   mapa:', {k: v for k, v in mp.items()})
        for d in difs:
            print('  ', d)
    return n, ok, difs


if __name__ == '__main__':
    a = sys.argv[1:]
    comparar(a[0], a[1], a[2], a[3], a[4] if len(a) > 4 else None)
