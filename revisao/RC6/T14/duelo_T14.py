"""RC6/T14 (30/12/2026; de RC6/T13/duelo_sem_pontos.py): RC5-426 no ar. Para cada edição com jogos e 2+ clubes na tabela
(as sem pontuação, EDS.pv vazio, todas; as com pontuação, uma amostra), refaz em Python a aba Duelo como ela abre (o par que a aba
abriu, lido do site): placar (vitórias ou pontos contra os adversários comuns), nº N de adversários comuns, "venceu mais contra"
(mA, mB, empates), e cada barra (Entre eles + adversários na ordem da tabela): o número, o total da dica ("x V · y E · z D"
ou "n pontos") e o nº de jogos da dica. Depois abre a aba no site NO AR (Playwright) e compara tudo; acusa também
"null", "NaN", "undefined" e erro de JavaScript. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T14/duelo_T14.py SAIDA REF [N_COM_PONTOS]. Saída: SAIDA/duelo_T14.tsv (uma linha por
edição: slug, id, semP, ok/DIFERE, detalhe) e o resumo na tela."""
import asyncio, json, re, subprocess, sys, os, time, collections, random
from playwright.async_api import async_playwright

S, REF = sys.argv[1:3]
NCP = int(sys.argv[3]) if len(sys.argv) > 3 else 80
idx = subprocess.run(['git', 'show', f'{REF}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
sel = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))


def esperado(e, ia=0, ib=1):
    t = e['tab']; semP = e.get('pv') is None
    def contra(eu):
        pts, js, vd = {}, {}, {}
        for j in e['jogos']:
            g, mi, vi, gm, gv = j[:5]
            if gm is None or (mi != eu and vi != eu): continue
            casa = mi == eu; adv = vi if casa else mi; meus, deles = (gm, gv) if casa else (gv, gm)
            if semP: p = 1 if meus > deles else 0
            else: p = e['pv'] if meus > deles else ((e.get('pe') if e.get('pe') is not None else 1) if meus == deles else (e.get('pd') or 0))
            pts[adv] = pts.get(adv, 0) + p
            x = vd.setdefault(adv, [0, 0, 0]); x[0 if meus > deles else 1 if meus == deles else 2] += 1
            js[adv] = js.get(adv, 0) + 1
        return pts, js, vd
    pa, ja, va = contra(ia); pb, jb, vb = contra(ib)
    advs = [k for k in range(len(t)) if k not in (ia, ib) and (k in ja or k in jb)]
    def tot(p, x): return f'{x[0]} V · {x[1]} E · {x[2]} D' if semP else f'{p} ' + ('ponto' if p == 1 else 'pontos')
    def barra(p, n, x): return (p, tot(p, x), n) if n else ('nj',)
    linhas = []
    if ib in ja or ia in jb:
        linhas.append(('Entre eles', barra(pa.get(ib, 0), ja.get(ib), va.get(ib)), barra(pb.get(ia, 0), jb.get(ia), vb.get(ia))))
    for k in advs:
        linhas.append((t[k][0], barra(pa.get(k, 0), ja.get(k), va.get(k)), barra(pb.get(k, 0), jb.get(k), vb.get(k))))
    com = [k for k in advs if k in ja and k in jb]
    tA = sum(pa.get(k, 0) for k in com); tB = sum(pb.get(k, 0) for k in com)
    mA = sum(1 for k in com if pa.get(k, 0) > pb.get(k, 0)); mB = sum(1 for k in com if pb.get(k, 0) > pa.get(k, 0))
    return {'semP': semP, 'placar': f'{tA} × {tB}', 'N': len(com), 'mA': mA, 'mB': mB, 'emp': len(com) - mA - mB, 'linhas': linhas}


casos = []
random.seed(14)
comP = []
for s in sel:
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8')
    D = json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
    for e in D['EDS']:
        if not e.get('jogos') or len(e.get('tab') or []) < 2: continue
        if e.get('pv') is None: casos.append((s, e['id'], e))
        else: comP.append((s, e['id'], e))
fixos = [c for c in comP if (c[0], str(c[2]['ano'])) in {('bra-sp-1', '2024'), ('bra-sp-1', '2022'), ('bra-to-1', '2026'), ('jpn-1', '1994'), ('eng-1', '2020')}]
amostra = fixos + random.sample([c for c in comP if c not in fixos], max(0, NCP - len(fixos)))
casos += amostra
print('edições sem pontuação com jogos:', sum(1 for c in casos if c[2].get('pv') is None), '| com pontuação (amostra):', sum(1 for c in casos if c[2].get('pv') is not None))
RUIM = re.compile(r"(?<![A-Za-z])(null|NaN|undefined)(?![a-z])")
V = int(time.time())
JS = r"""() => {
  const r = document.getElementById('dl-resumo'); const num = r ? (r.querySelector('.dl-num') || {}).innerText : null;
  const nota = r ? (r.querySelector('.cp-nota') || {}).innerText : null;
  const ls = [...document.querySelectorAll('#dl-grafico .dl-linha:not(.dl-cab)')].map(l => {
    const bs = [...l.querySelectorAll('.dl-barra')].map(b => {
      if (b.classList.contains('vazio')) return ['nj'];
      const d = b.dataset.dica || ''; const tots = [...d.matchAll(/<b>([^<]*)<\/b>/g)].map(m => m[1]);
      const nj = d.split('<br>').length - 2;
      return [+(b.querySelector(':scope > b') || {}).innerText, tots[tots.length - 1], nj];
    });
    return [(l.querySelector('.dl-adv b') || {}).innerText || '', bs[0], bs[1]];
  });
  return {ia: +document.getElementById('dl-a').value, ib: +document.getElementById('dl-b').value, num, nota, ls, txt: (document.getElementById('cp-duelo') || document.body).innerText};
}"""


def compara(x, ex):
    d = []
    if x['num'] != ex['placar']: d.append(f"placar site={x['num']!r} esperado={ex['placar']!r}")
    n = x['nota'] or ''
    q = lambda k: f"{k} adversário" + ('' if k == 1 else 's')
    if ex['semP']:
        if not n.startswith(f"Vitórias contra os {q(ex['N'])} que os dois enfrentaram (a fonte não dá a pontuação). "): d.append(f'nota {n[:160]!r} N={ex["N"]}')
        if f" venceu mais contra {q(ex['mA'])}," not in n or f" contra {q(ex['mB'])}" not in n: d.append(f'venceu mais {n[-120:]!r} mA={ex["mA"]} mB={ex["mB"]}')
    else:
        if not n.startswith(f"Pontos contra os {q(ex['N'])} que os dois enfrentaram. ") or 'fonte não dá' in n: d.append(f'nota {n[:160]!r} N={ex["N"]}')
        if f" fez mais pontos contra {q(ex['mA'])}," not in n: d.append(f'fez mais pontos {n[-120:]!r} mA={ex["mA"]}')
    if ex['emp'] and f", e empataram em {ex['emp']}." not in n: d.append(f'empataram {n[-80:]!r} emp={ex["emp"]}')
    if not ex['emp'] and 'empataram' in n: d.append('empataram sobrando')
    if len(x['ls']) != len(ex['linhas']): d.append(f"linhas site={len(x['ls'])} esperado={len(ex['linhas'])}")
    for a, b in zip(x['ls'], ex['linhas']):
        for lado in (1, 2):
            sa, eb = a[lado], b[lado]
            if list(sa) != list(eb): d.append(f"barra {lado} ({b[0]}) site={sa} esperado={list(eb)}"); break
    return d


async def main():
    fila = asyncio.Queue(); [fila.put_nowait(c) for c in casos]
    out = []
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel="chrome", headless=True)
        async def trab():
            pag = await nav.new_page(viewport={"width": 1400, "height": 900}); erros = []
            pag.on("pageerror", lambda e: erros.append(str(e).splitlines()[0]))
            while not fila.empty():
                s, i, e = fila.get_nowait(); erros.clear(); ex = esperado(e)
                try:
                    await pag.goto(f"https://clubeanalitico.pages.dev/?c={s}&t14={V}#campeonato/duelo/{i}", wait_until="load", timeout=60000)
                    await pag.wait_for_timeout(1500)
                    x = await pag.evaluate(JS)
                    ex = esperado(e, x['ia'], x['ib'])   # o par que a aba abriu (o site guarda o par da edição aberta antes)
                    d = compara(x, ex)
                    for m in RUIM.finditer(x['txt']): d.append(f"palavra {m.group(0)!r}")
                    d += [f'JS: {e}' for e in erros]
                    ex1 = x['ls'][0] if x['ls'] else ''
                    out.append((s, str(i), 'semP' if ex['semP'] else 'comP', 'ok' if not d else 'DIFERE', ' | '.join(d)[:900],
                                f"par {x['ia']}x{x['ib']} {e['tab'][x['ia']][0]} x {e['tab'][x['ib']][0]} || {x['num']} || {(x['nota'] or '')[:220]} || 1ª linha {ex1}"))
                except Exception as e:
                    out.append((s, str(i), 'semP' if ex['semP'] else 'comP', 'ERRO', type(e).__name__ + ': ' + str(e).splitlines()[0], ''))
            await pag.close()
        await asyncio.gather(*(trab() for _ in range(8)))
        await nav.close()
    out.sort()
    with open(os.path.join(S, 'duelo_T14.tsv'), 'w', encoding='utf-8') as o:
        for x in out: o.write('\t'.join(x) + '\n')
    print(collections.Counter((x[2], x[3]) for x in out))
    for x in out:
        if x[3] != 'ok': print(*x[:5], sep='\t')


asyncio.run(main())
