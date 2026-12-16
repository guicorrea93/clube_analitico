"""Revisão CGO1 (adaptado de revisao/LBY1/comparar_frwiki.py): artigos de temporada da Wikipédia fr ("Championnat du
Congo de football <temporada>", cache data/cache/revisao/CGO1/fr_*.json) x pacote cgo-1: campeão (infobox), barème de
pontos, classificação ({{Foot classement}}: posição, clube, pontos, J V E D GP GC), rebaixados (relégué1..n do Tableau
d'honneur) e promovidos. Só leitura. Uso (raiz): python -I revisao/CGO1/comparar_frwiki.py > revisao/CGO1/comparar_frwiki.txt"""
import csv, glob, json, os, re, sys
from collections import defaultdict, Counter
P = 'data/coleta/cgo-1/pacote/'
NOME_FR = {
    'AC Léopards': 'AC Léopards de Dolisie', 'AS Cheminots': 'AS Cheminots de Pointe-Noire', 'AS Cheminots Dolisie': 'AS Cheminots de Dolisie',
    'AS Cheminots Pointe-Noire': 'AS Cheminots de Pointe-Noire', 'AS Kimbonguila': 'AS Kimbonguéla de Kinkala', 'AS Nabemba': 'AS Nabemba de Ouesso',
    'AS Police Brazzaville': 'AS Police de Brazzaville', 'ASICO Sport': 'ASICO Sport de Dolisie', 'Abeilles Lékana': '?Abeilles Lékana',
    'Arc-en-ciel Morandzambé': 'Arc-en-Ciel Morandzambé', 'CARA Brazzaville': 'CARA', 'CARA Djambala': 'CARA de Djambala', 'CARA Lékana': 'CARA de Djambala',
    'Club sportif La Mancha': 'CS La Mancha', 'Comirail Makabana': 'US Comirail', 'Diables noirs de Brazzaville': 'Diables Noirs',
    'EPB Pointe-Noire': 'EPB', 'Elecsport Bouansa': 'Elecsport de Bouansa', 'FC Abeilles': 'Abeilles', 'Inter Club': 'Inter Club de Brazzaville',
    'Inter Club Dolisie': 'Inter Club de Dolisie', 'Inter Club Nkayi': 'Inter Club de Nkayi', 'Inter Club Ouesso': 'Inter Club de Ouesso',
    'Inter Club Owendo': "Inter Club d'Owando", 'Inter Club Pointe-Noire': 'Inter Club de Pointe-Noire', 'JS Bougainvillée': 'JS Bougainvillées',
    'Kahounga FC': 'CS Kahounga', 'Kronembourg FC': 'AS Kronembourg', 'Munisport Pointe-Noire': 'Munisport', 'Olympic Nkayi': 'Olympic de Nkayi',
    'Olympique Nkayi': 'Olympic de Nkayi', 'Olympique de Pokala': 'Olympic de Pokola', 'Petrosport Pointe-Noire': 'Petrosport',
    'Régie financière de Sibiti': 'Régie Financière de Sibiti', 'Saint-Michel de Loukoléla': 'Saint Michel de Loukoléla',
    'Saint-Michel de Ouenzé': 'Saint Michel de Ouenzé', 'Socobois Dolisie': 'Socobois', 'Socobois de Dolisie': 'Socobois',
    'Sucosport Nkayi': 'SUCO Nkayi', 'Telesport Brazzaville': 'Telesport', 'Tongo FC Jambon': 'Tongo FC', 'Tongo FC Jambom': 'Tongo FC',
    'Tout-Puissant Zala': 'Tout Puissant Zala', 'US Bantous': 'US Bantou de Dolisie', 'Unisport Kimpwanza': 'Unisport',
    'Vita Club Mokanda': 'V.Club Mokanda', 'Étoile du Congo': 'Etoile du Congo de Brazzaville', 'Diables Noirs': 'Diables Noirs',
    'Pigeon Vert FC': 'Pigeon Vert', 'AS Otôho': 'AS Otohô', "AS Otôho d'Oyo": 'AS Otohô',
    'Association sportive des cheminots': 'AS Cheminots de Pointe-Noire',
}
CLUBES = {r['clube'] for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8'))}


def nome(x):
    x = x.strip()
    mm = re.search(r'\[\[([^\]]+)\]\]', x)
    if mm:
        x = mm.group(1).split('|')[-1]
    x = re.sub(r"\{\{.*|''", '', x).strip()
    if x in NOME_FR:
        return NOME_FR[x]
    return x if x in CLUBES else '?' + x


def temp(t):
    m = re.search(r'(\d{4})(?:-(\d{4}))?$', t)
    a, b = m.group(1), m.group(2)
    return a if not b else f'{a}/{b[2:]}'


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
    cf = defaultdict(dict)
    for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
        cf[r['temporada']][r['clube']] = r
    tp = defaultdict(list)
    for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
        tp[r['temporada']].append(r)
    tot = Counter()
    K = ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')
    num = lambda s: int(s) if str(s).strip() else -1
    for f in sorted(glob.glob('data/cache/revisao/CGO1/fr_Championnat_du_Congo_de_football_*.json')):
        t = temp(os.path.basename(f)[:-5].replace('_', ' '))
        w = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
        if t not in ed:
            print(f'== {t}: não é edição do pacote'); continue
        e = ed[t]
        m = re.search(r'vainqueur\s*=\s*([^\n]*)', w)
        camp = nome(m.group(1)) if m and m.group(1).strip() else '-'
        m = re.search(r'Victoire\s*:\s*(\d)', w)
        pv = m.group(1) if m else '-'
        rel = sorted(nome(x) for x in re.findall(r'relégué\d+\s*=\s*([^\n]+)', w) if x.strip())
        pro = sorted(nome(x) for x in re.findall(r'promu\d+\s*=\s*([^\n]+)', w) if x.strip())
        okc = camp == (e['campeao'] or '-')
        print(f'== {t}: campeão fr {camp} | pacote {e["campeao"] or "-"} {"OK" if okc else "DIFERE"}; vitória fr {pv} pacote {e["pontos_vitoria"]}'
              f'{"" if pv in ("-", e["pontos_vitoria"]) else " DIFERE"}')
        tot['campeao_ok' if okc else 'campeao_dif'] += 1
        reb = sorted(c for c, r in cf[t].items() if r['situacao'] == 'rebaixado')
        if rel or reb:
            print(f'   rebaixados fr {rel} | pacote {reb} {"OK" if rel == reb else "DIFERE"}')
            tot['rel_ok' if rel == reb else 'rel_dif'] += 1
        if pro:
            print(f'   promovidos fr para a seguinte: {pro}')
        linhas = re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|([^\n]*?)\|\s*(-?\d+)\s*\|\s*(\d*)\s*\|\s*(\d*)\s*\|\s*(\d*)\s*\|\s*(\d*)\s*\|\s*(\d*)\s*\|\s*(\d*)', w)
        pubs = defaultdict(list)
        for r in tp[t]:
            pubs[r['clube']].append(r)
        n_pac = len(cf[t])
        for pos, cl, pts, jj, v, n, dd, bp, bc in linhas:
            c = nome(cl)
            nums = tuple(map(num, (jj, v, n, dd, bp, bc, pts)))
            cands = [tuple(num(x[k] or '') for k in K) for x in pubs.get(c, [])]
            r = cf[t].get(c)
            if r:
                cands.append(tuple(num(r[k] or '') for k in K))
            tot['linhas'] += 1
            if nums[1] == -1:
                ok = any(cd[6] == nums[6] for cd in cands)
            else:
                ok = nums in cands
            tot['linha_ok' if ok else 'linha_dif'] += 1
            if not ok:
                print(f'   linha fr {pos}. {c} {nums} | pacote/tabelas {cands[:3]}')
            elif r and r['posicao'] != pos and len(linhas) == n_pac:
                print(f'   posição fr {pos}. {c} | pacote {r["posicao"]}º')
                tot['pos_dif'] += 1
    print(dict(tot))


if __name__ == '__main__':
    main()
