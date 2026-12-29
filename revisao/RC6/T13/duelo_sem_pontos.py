"""RC6/T13 (29/12/2026): aba Duelo nas edições sem pontuação (EDS.pv vazio) com jogos e sem mata-mata: o index.html de
REF (linha do duelo: pts[adv] += meus > deles ? e.pv : ...) soma e.pv = null por vitória (vira 0 no JS) e 1 por empate.
(1) Conta, nos dados de REF, as edições e os duelos (1º x 2º da tabela, como a aba abre) em que um dos dois venceu
algum jogo; (2) abre no site NO AR a aba Duelo de N dessas edições e grava o texto das barras e das dicas.
Só leitura. Uso: python -I -X utf8 revisao/RC6/T13/duelo_sem_pontos.py SAIDA REF [N]. Saída: SAIDA/duelo.tsv e a tela."""
import asyncio, json, re, subprocess, sys, os, time, collections
from playwright.async_api import async_playwright

S, REF = sys.argv[1:3]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 12
idx = subprocess.run(['git', 'show', f'{REF}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
sel = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))
eds, conta = [], collections.Counter()
for s in sel:
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8')
    D = json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
    for e in D['EDS']:
        if e.get('pv') is not None or not e.get('jogos') or len(e.get('tab') or []) < 2:
            continue
        conta['edições sem pv com jogos'] += 1
        vit = sum(1 for g in e['jogos'] if g[3] is not None and g[3] != g[4] and (g[1] in (0, 1) or g[2] in (0, 1)))
        if vit:
            conta['com vitória do 1º ou do 2º da tabela'] += 1
            eds.append((s, e['id'], vit))
print(dict(conta), collections.Counter(s for s, _, _ in eds).most_common(30))
V = int(time.time())


async def main():
    out = []
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel="chrome", headless=True)
        pag = await nav.new_page(viewport={"width": 1400, "height": 900})
        vistos = set()
        for s, i, _ in eds:
            if s in vistos or len(out) >= N:
                continue
            vistos.add(s)
            await pag.goto(f"https://clubeanalitico.pages.dev/?c={s}&t13={V}#campeonato/duelo/{i}", wait_until="load", timeout=60000)
            await pag.wait_for_timeout(1800)
            x = await pag.evaluate("""() => { const r = document.getElementById('dl-resumo'); const bs = [...document.querySelectorAll('.dl-barra[data-dica]')].slice(0, 3).map(b => b.dataset.dica.replace(/<[^>]+>/g, ' ').replace(/\\s+/g, ' '));
              return (r ? r.innerText.replace(/\\s+/g, ' ').slice(0, 300) : '') + ' || ' + bs.join(' ¦ '); }""")
            out.append((s, i, x))
        await nav.close()
    with open(os.path.join(S, 'duelo.tsv'), 'w', encoding='utf-8') as o:
        for x in out:
            o.write('\t'.join(x) + '\n')
    for x in out:
        print(*x, sep='\t')


asyncio.run(main())
