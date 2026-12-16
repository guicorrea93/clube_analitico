"""Revisão LBY1: artigos de temporada da Wikipédia fr ("Championnat de Libye de football <temporada>", cache
data/cache/revisao/LBY1/fr_*.json) x pacote lby-1: campeão (infobox "vainqueur"), classificação ({{Foot classement}}:
posição, clube, J V E D GP GC pontos), rebaixados ("relégué1..n" do Tableau d'honneur), artilheiro ("meilleur buteur") e
tabela de confrontos ({{Foot résultat}}). Só leitura. Uso (raiz): python -I revisao/LBY1/comparar_frwiki.py > revisao/LBY1/comparar_frwiki.txt"""
import csv, glob, json, os, re, sys
from collections import defaultdict, Counter
P = 'data/coleta/lby-1/pacote/'
NOME_FR = {
    'Al Africy': 'Al-Afriqi', 'Al Ahli Sebha': 'Ahli Sabha', 'Al Ahly Sabha': 'Ahli Sabha', 'Al Ahly Benghazi': 'Al-Ahli de Benghazi',
    'Alahly Benghazi SC': 'Al-Ahli de Benghazi', 'Al Ahly Benghazi SC': 'Al-Ahli de Benghazi', 'Al Ahly Tripoli': 'Al-Ahli de Trípoli',
    'Al-Ahly SC (Tripoli)': 'Al-Ahli de Trípoli', 'Al Bashaer': 'Al-Bashaer', 'Al Charara': 'Al-Charara',
    'Al Dhahra Tripoli': 'Al-Dhahra', 'Al Dhahra': 'Al-Dhahra', 'Al Harati': 'Al-Harati', 'Al Hilal Benghazi': 'Al-Hilal de Benghazi',
    'Al Hilal Benghazi S.C.': 'Al-Hilal de Benghazi', 'Al Hilal Sebha': 'Hilal Sabha', 'Al Intilaaq': 'Al-Intilaq',
    'Al Ittihad Gheryan': 'Al-Ittihad de Gharyan', 'Al Ittihad Tripoli': 'Al-Ittihad de Trípoli', 'Al-Ittihad Tripoli': 'Al-Ittihad de Trípoli',
    'Al Jazira Zwarah': 'Al-Jazeera', 'Al Kudos': 'Al-Kudos', 'Al Qudos': 'Al-Kudos', 'Al Madina': 'Al-Madina de Trípoli',
    'Al Madina Tripoli': 'Al-Madina de Trípoli', 'Al Medina Tripoli': 'Al-Madina de Trípoli', 'Al Mahalah Tripoli': 'Al-Mahalla',
    'Al Majd Tripoli': 'Al-Majd de Trípoli', 'Al Murooj': 'Al-Murooj', 'Al Murooj SC': 'Al-Murooj', 'Al Marj Tripoli': 'Al-Murooj',
    'Al Mustaqbal': 'Al-Mustaqbal', 'Al Nahtha Tripoli': 'Al-Nahda', 'Al Nasr Benghazi': 'Al-Nasr de Benghazi',
    'Al Nejma Benghazi': 'Al-Najma', 'Al Olympic Zaouia': 'Al-Olympique', 'Al Qurthabia Sabha': 'Al-Qurthabia',
    'Al Qurthabia Sebha': 'Al-Qurthabia', 'Al Saddaqa': 'Al-Sadaqa', "Al Sawa'ed": 'Al-Sawaed', 'Al Shabab Al Arabe': 'Al-Shabab Al-Arabe',
    'Al Shabab Al-Arabe': 'Al-Shabab Al-Arabe', 'Al Shabab al Arabe': 'Al-Shabab Al-Arabe', 'Al Shat Tripoli': 'Al-Shat',
    'Al Shorta Tripoli': 'Al-Shurta', 'Ittihad Al Shorta': 'Al-Shurta', 'Ittihad Al-Shourta': 'Al-Shurta', 'Al Soahel': 'Al-Soahel',
    'Al Soukour Tobrouk': 'Al-Soukour', "Al Ta'awon": "Al-Ta'awon", 'Al Tahaddy Benghazi': 'Al-Tahaddi', 'Al Tahaddy': 'Al-Tahaddi',
    'Al Tayaran': 'Al-Tayaran', 'Al Tersana Tripoli': 'Al-Tersana', 'Al Uroba Tripoli': 'Al-Uruba', 'Al Wahda Tripoli': 'Al-Wahda de Trípoli',
    'Al Yarmouk Tripoli': 'Al-Yarmouk', 'Alakhdhar S.C.': 'Al-Akhdar', 'Asswehly Sports Club': 'Al-Swihli', 'Darnes Darnah': 'Darnes',
    'Khaleej Syrte': 'Khaleej Surt', 'Ngom Ajdabya': 'Ngom Ajdabiya', 'Rafik Sorman': 'Rafik de Sorman', 'That Al-Remaal': 'Al-Remal',
    'That Al-Remal': 'Al-Remal', 'Wefaq Sabratha': 'Al-Wifaq de Sabratha', 'Al Ittihad Taajoura': '?Al Ittihad Taajoura',
    'Al Hilal Benghazi SC': 'Al-Hilal de Benghazi', 'Al Akhdar': 'Al-Akhdar', 'Al Sadaqa': 'Al-Sadaqa'}


def nome(x):
    x = x.split('|')[0].strip()
    return NOME_FR.get(x, '?' + x)


def temp(t):
    m = re.search(r'(\d{4})(?:-(\d{4}))?$', t)
    a, b = m.group(1), m.group(2)
    if not b:
        return a
    t = f'{a}/{b[2:]}'
    return {'1966/67': '1966/68'}.get(t, t)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
    cf = defaultdict(dict)
    for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
        cf[r['temporada']][r['clube']] = r
    tp = defaultdict(list)
    for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
        tp[r['temporada']].append(r)
    jogos = defaultdict(lambda: defaultdict(list))
    for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
        jogos[j['temporada']][(j['mandante'], j['visitante'])].append(j)

    tot = Counter()
    for f in sorted(glob.glob('data/cache/revisao/LBY1/fr_Championnat_*.json')):
        d = json.load(open(f, encoding='utf-8'))
        if 'parse' not in d:
            continue
        t = temp(os.path.basename(f)[:-5].replace('_', ' '))
        w = d['parse']['wikitext']
        if t not in ed:
            print(f'== {t}: não é edição do pacote'); continue
        e = ed[t]
        m = re.search(r'vainqueur\s*=\s*\[\[([^\]]+)\]\]', w)
        camp = nome(m.group(1)) if m else '-'
        m = re.search(r'meilleur buteur\s*=\s*([^\n]*)', w)
        art = re.sub(r'\{\{[^}]*\}\}|\[\[([^\]|]*\|)?|\]\]', '', m.group(1)).strip() if m else ''
        rel = [nome(x) for x in re.findall(r'relégué\d+\s*=\s*\[\[([^\]]+)\]\]', w)]
        print(f'== {t}: campeão fr {camp} | pacote {e["campeao"] or "-"} {"OK" if camp == e["campeao"] else "DIFERE"}; artilheiro fr: {art}')
        tot['campeao_ok' if camp == e['campeao'] else 'campeao_dif'] += 1
        reb = sorted(c for c, r in cf[t].items() if r['situacao'] == 'rebaixado')
        if rel or reb:
            print(f'   rebaixados fr {sorted(rel)} | pacote {reb} {"OK" if sorted(rel) == reb else "DIFERE"}')
            tot['rel_ok' if sorted(rel) == reb else 'rel_dif'] += 1
        # classificação(ões)
        linhas = re.findall(r'\{\{Foot classement\s*\|\s*(\d+)\s*\|\s*\[\[([^\]]+)\]\]([^}]*(?:\}\}[^|}]*)*?)\|\s*(-?\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)', w)
        pubs = defaultdict(list)
        for r in tp[t]:
            pubs[r['clube']].append(r)
        for pos, cl, _, pts, jj, v, n, dd, bp, bc in linhas:
            c = nome(cl)
            nums = tuple(map(int, (jj, v, n, dd, bp, bc, pts)))
            cands = [tuple(int(x[k]) if x[k] not in ('', None) else -1 for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')) for x in pubs.get(c, [])]
            r = cf[t].get(c)
            if r:
                cands.append(tuple(int(r[k]) if r[k] != '' else -1 for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')))
            tot['linhas'] += 1
            if nums in cands:
                tot['linha_ok'] += 1
            else:
                tot['linha_dif'] += 1
                print(f'   linha fr {pos}. {c} {nums} | pacote/tabelas {cands[:3]}')
        # tabela de confrontos
        for bl in re.finditer(r'\{\{Foot résultat début\|([^}]*)\}\}(.*?)\|\}', w, re.S):
            sig = [s.strip() for s in bl.group(1).split('|') if s.strip()]
            rows = re.findall(r'\{\{Foot résultat\s*\|\s*\[\[([^\]]+)\]\]\s*\|([^}]*)\}\}', bl.group(2))
            rn = [nome(r[0]) for r in rows]
            for i, (cl, cel) in enumerate(rows):
                cel = [x.strip() for x in cel.split('|')]
                for k, x in enumerate(cel[:len(rn)]):
                    mm = re.fullmatch(r'(\d+)\s*[-–]\s*(\d+)', x)
                    if not mm or k == i:
                        continue
                    tot['celulas'] += 1
                    par = (rn[i], rn[k])
                    ps = [(g['gols_mandante'], g['gols_visitante']) for g in jogos[t].get(par, [])]
                    if (mm.group(1), mm.group(2)) in ps:
                        tot['cel_ok'] += 1
                    elif (mm.group(2), mm.group(1)) in [(g['gols_mandante'], g['gols_visitante']) for g in jogos[t].get(par[::-1], [])]:
                        tot['cel_mando_inv'] += 1
                        print(f'   confronto fr {par[0]} {x} {par[1]} | pacote só com o mando invertido')
                    else:
                        tot['cel_dif'] += 1
                        print(f'   confronto fr {par[0]} {x} {par[1]} | pacote {[(g["data"], g["gols_mandante"], g["gols_visitante"], g["resultado_especial"]) for g in jogos[t].get(par, [])]}')
    print(dict(tot))


if __name__ == '__main__':
    main()
