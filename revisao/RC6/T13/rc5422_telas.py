"""RC6/T13 (29/12/2026): RC5-422 no site NO AR (Playwright, Chrome sem janela). Em todas as edições sem pontuação
(EDS.pv vazio) com tabela, das competições do seletor de REF: (1) Classificação: tem a coluna Pts? cabeçalho com dica
(title)? valores da coluna; esperado: coluna só quando a edição não é mata-mata/várias fases e a fonte dá os pontos
oficiais de alguma linha (r[10] e r[9]), sem a dica, com r[9] nas linhas parciais e '—' nas outras; (2) Resumo: sem o
cartão 'Vantagem do campeão'; (3) Campanhas do 1º da tabela: a célula Pts da edição '–' (ou r[9]/'—' na linha parcial).
Também 'null', 'NaN', 'undefined' no texto e nas dicas e erro de JavaScript. Controle: N edições com pontuação (dica
'vitória = pv pontos' e cartão de vantagem quando e.cor). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T13/rc5422_telas.py SAIDA REF [N_CONTROLE]
Saída: SAIDA/rc5422.tsv (uma linha por edição) e o resumo na tela."""
import asyncio, json, re, subprocess, sys, os, time, random, unicodedata, collections
from playwright.async_api import async_playwright

S, REF = sys.argv[1:3]
NC = int(sys.argv[3]) if len(sys.argv) > 3 else 60
idx = subprocess.run(['git', 'show', f'{REF}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
sel = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))


def slugc(c):
    c = unicodedata.normalize('NFD', c).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', c))


casos, controle = {}, []
for s in sel:
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8')
    D = json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
    for e in D['EDS']:
        if not e.get('tab'):
            continue
        sem = bool(e.get('mata') or (len(e.get('disputa') or []) > 1 and not e.get('po')))
        if e.get('pv') is None:
            of = [r for r in e['tab'] if len(r) > 10 and r[10] and r[9] is not None]
            r0 = e['tab'][0]
            c1v = ('—' if r0[9] is None else str(r0[9])) if len(r0) > 10 and r0[10] else '–'
            casos.setdefault(s, []).append(dict(id=e['id'], pv=None, col=not sem and bool(of), cor=e.get('cor'),
                                                ok={str(r[9]) for r in of} | {'—'}, c1=r0[0], c1v=c1v, nof=len(of), sem=sem))
        elif not sem:
            controle.append((s, dict(id=e['id'], pv=e['pv'], col=True, cor=bool(e.get('cor') and not e.get('sc') and not e.get('of')),
                                     c1=e['tab'][0][0], sem=sem, parc=len(e['tab'][0]) > 10 and bool(e['tab'][0][10]))))
random.seed(13)
for s, c in random.sample(controle, NC):
    casos.setdefault(s, []).append(c)
RUIM = re.compile(r"(?<![A-Za-z])(null|NaN|undefined)(?![a-z])")
V = int(time.time())
TAB = r"""() => { const t = document.querySelector('#cp-tabela table'); if (!t) return null; const th = [...t.querySelectorAll('thead th')];
  const k = th.findIndex(x => x.textContent.trim() === 'Pts'); return { k, title: k >= 0 ? th[k].getAttribute('title') : null,
  vals: k >= 0 ? [...t.querySelectorAll('tbody tr')].map(tr => (tr.children[k] || {}).innerText || '').map(x => x.split('(')[0].trim()) : [] }; }"""
TXT = "document.body.innerText + ' ¦ ' + [...document.querySelectorAll('[data-dica], [title]')].map(x => (x.dataset.dica || '') + ' ' + (x.title || '')).join(' ¦ ')"
CAMP = """id => { const tr = [...document.querySelectorAll('#cl-campanhas tr[data-ed]')].find(x => x.dataset.ed === id);
  return tr ? (tr.querySelector('td.pts') || {}).innerText : null; }"""


async def main():
    fila = asyncio.Queue()
    for x in casos.items():
        fila.put_nowait(x)
    linhas = []
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel="chrome", headless=True)

        async def trab():
            pag = await nav.new_page(viewport={"width": 1400, "height": 900})
            erros = []
            pag.on("pageerror", lambda e: erros.append(str(e).splitlines()[0]))
            while not fila.empty():
                s, eds = fila.get_nowait()
                primeira = True
                for c in eds:
                    erros.clear()
                    res, pts_txt = [], ''
                    try:
                        for aba in ('classificacao', 'resumo', 'campanhas'):
                            rota = f"campeonato/{aba}/{c['id']}" if aba != 'campanhas' else f"clube/campanhas/{slugc(c['c1'])}"
                            if primeira:
                                await pag.goto(f"https://clubeanalitico.pages.dev/?c={s}&t13={V}#{rota}", wait_until="load", timeout=60000)
                                await pag.wait_for_timeout(1500)
                                primeira = False
                            else:
                                await pag.evaluate(f"location.hash = {json.dumps(rota)}")
                                await pag.wait_for_timeout(450)
                            txt = await pag.evaluate(TXT)
                            for m in RUIM.finditer(txt):
                                erros.append(f"{aba}: '{m.group(0)}' ...{txt[max(0, m.start() - 50):m.end() + 30]!r}")
                            if aba == 'classificacao':
                                tb = await pag.evaluate(TAB)
                                if tb is None:
                                    res.append('SEM TABELA')
                                    continue
                                tem = tb['k'] >= 0
                                pts_txt = ','.join(tb['vals'][:4])
                                if tem != c['col']:
                                    res.append(f"coluna Pts {'tem' if tem else 'não tem'} (esperado {'tem' if c['col'] else 'não'})")
                                if tem and c['pv'] is None and tb['title']:
                                    res.append(f"dica {tb['title']!r}")
                                if tem and c['pv'] is not None and tb['title'] != f"vitória = {c['pv']} pontos":
                                    res.append(f"dica {tb['title']!r} (esperado vitória = {c['pv']} pontos)")
                                if tem and c['pv'] is None:
                                    fora = sorted({v for v in tb['vals'] if v not in c['ok']})
                                    if fora:
                                        res.append(f"valores fora {fora[:5]}")
                            elif aba == 'resumo':
                                vant = 'vantagem do campeão' in txt.lower()   # innerText traz o título em maiúsculas (text-transform)
                                if c['pv'] is None and vant:
                                    res.append('cartão Vantagem do campeão')
                                if c['pv'] is not None and c.get('cor') and not vant:
                                    res.append('controle sem Vantagem do campeão')
                            else:
                                v = await pag.evaluate(CAMP, c['id'])
                                if v is None:
                                    res.append('campanhas sem a linha')
                                elif c['pv'] is None and v.strip() != c['c1v']:
                                    res.append(f"campanhas Pts {v!r} (esperado {c['c1v']!r})")
                                elif c['pv'] is not None and not v.strip().lstrip('-').isdigit() and not (c.get('parc') and v.strip() == '—'):
                                    res.append(f"controle campanhas Pts {v!r}")
                    except Exception as ex:
                        erros.append(type(ex).__name__ + ': ' + str(ex).splitlines()[0])
                    tipo = 'controle' if c['pv'] is not None else ('com Pts oficiais' if c['col'] else ('mata/fases' if c['sem'] else 'sem Pts'))
                    linhas.append((s, c['id'], tipo, pts_txt, '; '.join(res) or 'ok', ' | '.join(erros[:2])))
            await pag.close()

        await asyncio.gather(*(trab() for _ in range(8)))
        await nav.close()
    with open(os.path.join(S, 'rc5422.tsv'), 'w', encoding='utf-8') as o:
        for x in linhas:
            o.write('\t'.join(map(str, x)) + '\n')
    print(len(linhas), 'edições', collections.Counter(x[2] for x in linhas))
    ruins = [x for x in linhas if x[4] != 'ok' or x[5]]
    print(len(ruins), 'com problema', collections.Counter(x[4].split(' (')[0][:40] for x in ruins))
    for x in ruins[:40]:
        print(*x, sep='\t')


asyncio.run(main())
