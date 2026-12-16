"""Revisão DOM1: compara o pacote da dom-1 (LDF 2015 a 2025/26) com as páginas de temporada da Wikipédia em espanhol
("Liga Dominicana de Fútbol <ano>", em data/cache/revisao/DOM1/es_<ano>.html): jogos (placar e data) e tabelas (cada
tabela da página contra a soma dos jogos do pacote da fase que mais se parece).
Uso (raiz): python -I revisao/DOM1/comparar_eswiki.py > revisao/DOM1/comparar_eswiki.txt"""
import csv, re, sys, unicodedata
from collections import defaultdict
sys.path.insert(0, 'revisao/DOM1')
import tabelas_wiki as T
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/dom-1/pacote/'
J = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
MES = {m: i for i, m in enumerate('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split(), 1)}
MES['setiembre'] = 9


def sem_acento(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def chave(s):
    s = sem_acento(s)
    s = re.sub(r'\(rep.*?\)', '', s)
    s = re.sub(r'\b(club|futbol|fc|cf|de)\b', ' ', s)
    return re.sub(r'[^a-z&]', '', s)


ALIAS = {'ca pantoja': 'Atlético Pantoja', 'club atletico pantoja': 'Atlético Pantoja', 'pantoja': 'Atlético Pantoja',
         'o&m': 'Universidad O&M', 'o&m fc': 'Universidad O&M', 'uom': 'Universidad O&M', 'universidad o&m fc': 'Universidad O&M',
         'universidad organizacion y metodos': 'Universidad O&M',
         'cba santo domingo': 'Barcelona Atlético', 'inter de bayaguana': 'Inter RD',
         'atl vega real': 'Atlético Vega Real', 'atl san cristobal': 'Atlético San Cristóbal (República Dominicana)',
         'atl pantoja': 'Atlético Pantoja', 'atl san francisco': 'Atlético San Francisco',
         'vega real': 'Atlético Vega Real', 'san cristobal': 'Atlético San Cristóbal (República Dominicana)',
         'delfines': 'Delfines del Este', 'cibao': 'Cibao FC', 'moca': 'Moca FC', 'atlantico': 'Atlántico FC',
         'jarabacoa': 'Jarabacoa FC', 'salcedo': 'Salcedo FC', 'bauger': 'Bauger FC', 'barcelona': 'Barcelona Atlético',
         'san francisco': 'Atlético San Francisco'}


def nome(s, clubes):
    s0 = re.sub(r'\s+', ' ', s.replace('\xa0', ' ')).strip()
    k = chave(s0)
    if not k:
        return None
    for c in clubes:
        if chave(c) == k:
            return c
    low = sem_acento(s0).replace('.', '').strip()
    for a, c in sorted(ALIAS.items(), key=lambda x: -len(x[0])):
        if c in clubes and (low == a or low.endswith(' ' + a) or low.startswith(a + ' ') or ' ' + a + ' ' in ' ' + low + ' '):
            return c
    for c in clubes:
        if len(k) > 3 and (k in chave(c) or chave(c) in k):
            return c
    return None


def ano_de(t, mes):
    if '/' in t:
        a = int(t[:4])
        return a if mes >= 7 else a + 1
    return int(t[:4])


RES = re.compile(r'^\s*(\d+)\s*[-–:]\s*(\d+)\s*(?:\(.*)?$')
DATA = re.compile(r'(\d{1,2})\s+de\s+([a-záéíóú]+)(?:\s+de\s+(\d{4}))?', re.I)


def jogos_wiki(arq, t, clubes):
    p = T.P()
    p.feed(open('data/cache/revisao/DOM1/' + arq, encoding='utf-8').read())
    out = []
    for tab in p.tabs:
        data = None
        for l in tab['linhas']:
            for c in l:
                m = DATA.search(c)
                if m and m.group(2).lower() in MES:
                    mes = MES[m.group(2).lower()]
                    ano = int(m.group(3)) if m.group(3) else ano_de(t, mes)
                    data = f'{ano}-{mes:02d}-{int(m.group(1)):02d}'
            for i in range(1, len(l) - 1):
                m = RES.match(l[i])
                if m:
                    a, b = nome(l[i - 1], clubes), nome(l[i + 1], clubes)
                    if a and b and a != b:
                        out.append((a, b, int(m.group(1)), int(m.group(2)), data, l))
                    break
    return out, p.tabs


def tabelas_wiki(tabs, clubes):
    res = []
    for k, tab in enumerate(tabs):
        ls = tab['linhas']
        if not ls:
            continue
        cab = [x.lower().strip('. ') for x in ls[0]]
        if 'pj' not in cab:
            continue
        ij = cab.index('pj')
        ipts = next((i for i, x in enumerate(cab) if x in ('pts', 'puntos')), None)
        if ipts is None:
            continue
        linhas = []
        for l in ls[1:]:
            off = len(l) - len(cab)   # linhas sem a célula de cor/classificação
            if len(l) < ij + 6:
                continue
            cand = [x for x in l[:ij] if x and not re.fullmatch(r'\d+º?', x)]
            if not cand:
                continue
            c = nome(cand[-1], clubes) or nome(cand[0], clubes)
            try:
                nums = [int(re.sub(r'[^\d]', '', x)) for x in l[ij:ij + 6]]
                pts = int(re.sub(r'[^\d-]', '', l[ipts].replace('−', '-')))
            except (ValueError, IndexError):
                continue
            if ipts > ij:
                pass
            linhas.append((c, cand[-1], nums, pts))
        if linhas:
            res.append((k, linhas))
    return res


def soma(js):
    s = defaultdict(lambda: [0] * 7)
    for j in js:
        if j['gols_mandante'] == '':
            continue
        gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
            x = s[c]
            x[0] += 1; x[1] += a > b; x[2] += a == b; x[3] += a < b; x[4] += a; x[5] += b; x[6] += 3 * (a > b) + (a == b)
    return s


def main():
    TEMPS = ['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025/26']
    tot = defaultdict(int)
    for t in TEMPS:
        js = [j for j in J if j['temporada'] == t]
        clubes = sorted({x for j in js for x in (j['mandante'], j['visitante'])})
        wj, tabs = jogos_wiki(f'es_{t.replace("/", "-")}.html', t, clubes)
        print(f'===== {t}: pacote {len(js)} jogos; Wikipédia es {len(wj)} jogos lidos')
        usados = set()
        for a, b, ga, gb, d, l in wj:
            cand = [j for j in js if {j['mandante'], j['visitante']} == {a, b} and id(j) not in usados]
            if not cand:
                print(f'  SEM PAR NO PACOTE: {d} {a} {ga}-{gb} {b}')
                tot['wiki_sem_par'] += 1
                continue

            def dist(j):
                pl = (j['gols_mandante'], j['gols_visitante']) if j['mandante'] == a else (j['gols_visitante'], j['gols_mandante'])
                dd = abs((int(j['data'][5:7]) * 31 + int(j['data'][8:10])) - (int(d[5:7]) * 31 + int(d[8:10]))) if (d and j['data']) else 99
                return (dd > 3, pl != (str(ga), str(gb)), j['mandante'] != a, dd)
            j = min(cand, key=dist)
            if j['mandante'] != a:
                print(f'  MANDO INVERTIDO: wiki {d} {a} {ga}-{gb} {b} | pacote {j["data"]} {j["mandante"]} {j["gols_mandante"]}-{j["gols_visitante"]} {j["visitante"]} ({j["fase"]})')
                tot['mando'] += 1
                ga, gb, a, b = gb, ga, b, a
            usados.add(id(j))
            tot['casados'] += 1
            pm = (j['gols_mandante'], j['gols_visitante'])
            if pm != (str(ga), str(gb)):
                print(f'  PLACAR: {j["fase"]} {j["data"]} {a} x {b}: pacote {pm[0]}-{pm[1]} ({j["resultado_especial"]} {j["observacao"][:50]}) | wiki {ga}-{gb} (data wiki {d})')
                tot['placar'] += 1
            elif d and j['data'] and d != j['data']:
                print(f'  DATA: {j["fase"]} {a} {ga}-{gb} {b}: pacote {j["data"]} | wiki {d}')
                tot['data'] += 1
            else:
                tot['iguais'] += 1
        falt = [j for j in js if id(j) not in usados]
        print(f'  jogos do pacote sem par na Wikipédia: {len(falt)}')
        for j in falt:
            print(f'     {j["fase"]} {j["data"]} {j["mandante"]} {j["gols_mandante"]}-{j["gols_visitante"]} {j["visitante"]} {j["resultado_especial"]}')
        tot['pacote_sem_par'] += len(falt)
        fases = defaultdict(list)
        for j in js:
            fases[j['fase']].append(j)
        somas = {f: soma(v) for f, v in fases.items()}
        somas['TODOS'] = soma(js)
        if 'Fase final' in fases:
            somas['Primeira fase + Fase final'] = soma(fases['Primeira fase'] + fases['Fase final'])
        for k, linhas in tabelas_wiki(tabs, clubes):
            njog = max(n[0] for _, _, n, _ in linhas)
            melhor = None
            for f, s in somas.items():
                dif = []
                for c, cru, n, pts in linhas:
                    x = s.get(c)
                    if c is None or x is None:
                        dif.append(f'{cru}: sem clube')
                        continue
                    if x[:6] != n or x[6] != pts:
                        dif.append(f'{c}: wiki {n} {pts} pts | pacote {x[:6]} {x[6]} pts')
                if melhor is None or len(dif) < len(melhor[1]):
                    melhor = (f, dif)
            f, dif = melhor
            tot['tabelas'] += 1
            tot['tabelas_ok'] += not dif
            print(f'  TABELA {k} ({len(linhas)} clubes, até {njog} J) ~ pacote "{f}": ' + ('igual' if not dif else f'{len(dif)} diferenças'))
            for x in dif:
                print('     ', x)
    print(dict(tot))


if __name__ == '__main__':
    main()
