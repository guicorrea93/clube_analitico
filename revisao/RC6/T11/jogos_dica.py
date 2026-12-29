r"""RC6/T11: D-255 (e01a5777) no site no ar: na aba Jogos das edições pedidas, percorre todos os grupos/rodadas (cpj-sel) e
lista os jogos com dica (data-dica) e o texto; acusa 'null', 'NaN', 'undefined' e erro de JavaScript. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T11/jogos_dica.py slug#campeonato/jogos/<id> ... [--filtro texto]"""
import asyncio, sys, re
from playwright.async_api import async_playwright
FILTRO = sys.argv[sys.argv.index("--filtro") + 1] if "--filtro" in sys.argv else None
args = [a for a in sys.argv[1:] if "#" in a]
async def m():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(channel="chrome", headless=True); p = await b.new_page(viewport={"width": 1400, "height": 900})
        errs = []; p.on("pageerror", lambda e: errs.append(str(e).splitlines()[0]))
        for a in args:
            s, r = a.split("#", 1); errs.clear()
            await p.goto(f"https://clubeanalitico.pages.dev/?c={s}#{r}", wait_until="load"); await p.wait_for_timeout(2500)
            n = await p.evaluate("(document.getElementById('cpj-sel')||{options:[]}).options.length")
            achou, ruim, ngrp = [], [], max(n, 1)
            for g in range(ngrp):
                if n:
                    await p.evaluate(f"(() => {{ const s = document.getElementById('cpj-sel'); s.value = '{g}'; s.dispatchEvent(new Event('change')); }})()")
                    await p.wait_for_timeout(250)
                achou += await p.evaluate(r"[...document.querySelectorAll('#cpj-lista [data-dica]')].map(e => e.innerText.replace(/\s+/g, ' ') + ' || ' + e.getAttribute('data-dica'))")
                t = await p.evaluate("document.getElementById('cpj-lista').innerText")
                ruim += re.findall(r".{0,30}\b(?:null|NaN|undefined)\b.{0,20}", t)
            novos = [x for x in achou if "Sem data" in x]
            print(f"{s} {r}: grupos {n}, jogos com dica {len(achou)} (Sem data: {len(novos)}, ⓘ no placar: {sum('ⓘ' in x for x in novos)}), null/NaN/undefined {ruim[:3]}, erros JS {errs[:2]}")
            for x in (novos[:3] + [x for x in achou if "Sem data" not in x][:2]): print("    ", x[:260])
            if FILTRO: [print("   *", x[:260]) for x in achou if FILTRO in x]
        await b.close()
asyncio.run(m())
