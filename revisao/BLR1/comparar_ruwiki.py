"""Revisão BLR1 (cópia adaptada de revisao/UKR1/comparar_ukwiki.py): pacote x Wikipédia russa (fonte que a coleta não usou), temporada a temporada.
- tabelas de classificação (cabeçalho com І/В/Н/П/О): cada linha da ru casada com a do pacote pelos números (J V E D GP GC);
  diz as posições e os pontos diferentes e as linhas sem par;
- campeão e vice: o 1º e o 2º da última tabela da ru (nas temporadas com fases, a do grupo do título) x o pacote;
- "Вибули" (rebaixados) do quadro da página x a situação "rebaixado" do pacote (pelo nome, com o mapa uk -> chave que
  sai do casamento das linhas).
Uso (raiz): python -I revisao/BLR1/comparar_ruwiki.py > revisao/BLR1/comparar_ruwiki.txt"""
import csv, html, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/blr-1/pacote/'
eds = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
tp = defaultdict(list)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tp[r['temporada']].append(r)


def limpa(x):
    x = re.sub(r'<sup.*?</sup>', '', x, flags=re.S)
    x = re.sub(r'<style.*?</style>', '', x, flags=re.S)
    x = re.sub(r'<[^>]+>', ' ', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).strip()


def tabelas(h):
    out = []
    for t in re.findall(r'<table.*?</table>', h, re.S):
        linhas = re.findall(r'<tr.*?</tr>', t, re.S)
        if not linhas:
            continue
        cab = [limpa(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', linhas[0], re.S)]
        if not ('Команда' in cab and 'О' in cab and 'В' in cab and ('И' in cab or 'М' in cab)):
            continue
        rows = []
        for l in linhas[1:]:
            cs = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', l, re.S)
            vals = [limpa(c) for c in cs]
            link = re.search(r'title="([^"]+)"', l)
            nums = [v for v in vals if re.fullmatch(r'[+\-−–]?\d+', v)]
            gols = [v for v in vals if re.fullmatch(r'\d+\s*[−\-–:]\s*\d+', v)]
            if not gols and len(nums) >= 9 and re.fullmatch(r'\d+', vals[0] or 'x'):   # МЗ e МП em colunas (2020+)
                gols = [f'{nums[5]}-{nums[6]}']
                nums = nums[:5] + nums[7:9]
            if len(nums) >= 5 and gols:
                gp, gc = re.split(r'\s*[−\-–:]\s*', gols[0])
                # ordem: [pos] J V E D (dif) Pts
                ns = [int(v.replace('−', '-').replace('–', '-')) for v in nums]
                nome = next((v for v in vals if re.search(r'[А-Яа-яІіЇїЄєҐґ]', v)), '')
                pos = ns[0] if len(ns) >= 7 or (len(ns) == 6 and vals and re.fullmatch(r'\d+', vals[0])) else None
                rest = ns[1:] if pos is not None else ns
                j, v, e, d = rest[:4]
                pts = rest[-1]
                rows.append(dict(pos=pos, nome=nome, link=link.group(1) if link else '', j=j, v=v, e=e, d=d, gp=int(gp), gc=int(gc), pts=pts))
        if rows:
            out.append(rows)
    return out


def infobox(h):
    t = re.search(r'<table class="infobox.*?</table>', h, re.S)
    if not t:
        return {}
    d = {}
    for l in re.findall(r'<tr.*?</tr>', t.group(0), re.S):
        cs = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', l, re.S)
        if len(cs) >= 2:
            d[limpa(cs[0])] = (limpa(cs[1]), re.findall(r'title="([^"]+)"', cs[1]))
    return d


mapa = {}
print('== tabelas (uk x pacote, casadas pelos números J V E D GP GC)')
res = defaultdict(int)
camp_vice = []
rebx = []
for e in eds:
    t = e['temporada']
    try:
        h = json.load(open(f"data/cache/revisao/BLR1/ruwiki_{t.replace('/', '-')[:7] if '/' not in t else t[:4] + '-' + t[-2:]}.json", encoding='utf-8'))['parse']['text']['*']
    except Exception as ex:
        print(t, 'sem página', ex); continue
    tabs = tabelas(h)
    final = sorted(cf[t], key=lambda r: int(r['posicao']))
    chave = {(int(r['jogos']), int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra'])): r for r in final}
    # tabelas publicadas do pacote, por fase, para as temporadas com fases
    pub = defaultdict(dict)
    for r in tp[t]:
        pub[(r['fase'], r['grupo'])][(int(r['jogos']), int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra']))] = r
    nt = 0
    for rows in tabs:
        ks = [(r['j'], r['v'], r['e'], r['d'], r['gp'], r['gc']) for r in rows]
        hit = sum(1 for k in ks if k in chave)
        if hit >= max(3, len(rows) // 2):
            nt += 1
            res['tabelas'] += 1
            ok = True
            for i, (r, k) in enumerate(zip(rows, ks)):
                pr = chave.get(k)
                if not pr:
                    print(t, 'linha da ru sem par no pacote:', r); ok = False; continue
                mapa.setdefault(r['link'] or r['nome'], set()).add(pr['clube'])
                posu = r['pos'] or i + 1
                if int(pr['posicao']) != posu or int(pr['pontos']) != r['pts']:
                    print(t, f"{pr['clube']}: pacote {pr['posicao']}º {pr['pontos']} pts | ru {posu}º {r['pts']} pts ({r['nome']})"); ok = False
            if len(rows) != len(final):
                print(t, f'ru {len(rows)} linhas x pacote {len(final)}'); ok = ok and len(rows) == len(final)
            res['iguais' if ok else 'diferentes'] += 1
        else:
            for (f, g), ch in pub.items():
                hit2 = sum(1 for k in ks if k in ch)
                if hit2 >= max(3, len(rows) // 2):
                    for r, k in zip(rows, ks):
                        if k in ch:
                            mapa.setdefault(r['link'] or r['nome'], set()).add(ch[k]['clube'])
    if nt == 0:
        print(t, 'nenhuma tabela da ru casou com a classificação final', [len(x) for x in tabs])
    ib = infobox(h)
    for k, (txt, links) in ib.items():
        if k.startswith('Вибул'):
            rebx.append((t, txt, links))
    camp_vice.append((t, e['campeao'], e['vice'], ib.get('Победитель', ('', []))[0] + ' / ' + ib.get('Второе место', ('', []))[0] + ' / 3º ' + ib.get('Третье место', ('', []))[0]))
print('resumo', dict(res))
print('\n== campeões (infobox ru x pacote)')
for t, c, v, uk in camp_vice:
    print(t, '| pacote:', c, '/', v, '| uk:', uk)
print('\n== rebaixados (infobox "Вибули" x pacote)')
for t, txt, links in rebx:
    pk = sorted(r['clube'] for r in cf[t] if r['situacao'] == 'rebaixado')
    uk = sorted({c for l in links for c in mapa.get(l, set())})
    marca = 'IGUAL' if pk == uk else 'DIFERENTE'
    print(t, marca, '| pacote:', pk, '| uk:', uk, '|', txt[:160])
print('\n== mapa uk -> chave (links com mais de uma chave)')
for k, v in sorted(mapa.items()):
    if len(v) > 1:
        print(k, sorted(v))
print('\n== chave -> links da ru (clubes com mais de um artigo na uk)')
inv = {}
for k, v in mapa.items():
    for c in v:
        inv.setdefault(c, set()).add(k)
for c, ls in sorted(inv.items()):
    if len(ls) > 1:
        print(c, sorted(ls))
