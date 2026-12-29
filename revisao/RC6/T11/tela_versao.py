"""RC6/T11: abre uma tela do site no ar trocando o index.html e o dados/<slug>.js pelos de um commit (Playwright route), para
saber se um erro já existia antes. Só leitura. Uso: python -I -X utf8 revisao/RC6/T11/tela_versao.py COMMIT slug '#rota'"""
import asyncio, sys, subprocess
from playwright.async_api import async_playwright
REV, SLUG, ROTA = sys.argv[1], sys.argv[2], sys.argv[3]
idx = subprocess.run(["git", "show", f"{REV}:painel/index.html"], capture_output=True).stdout
dad = subprocess.run(["git", "show", f"{REV}:painel/dados/{SLUG}.js"], capture_output=True).stdout
async def m():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(channel="chrome", headless=True); p = await b.new_page()
        errs = []; p.on("pageerror", lambda e: errs.append(str(e).splitlines()[0]))
        async def troca(route):
            u = route.request.url
            if u.split("?")[0].rstrip("/") == "https://clubeanalitico.pages.dev" or u.split("?")[0].endswith("/index.html"):
                await route.fulfill(body=idx, content_type="text/html; charset=utf-8")
            elif f"/dados/{SLUG}.js" in u: await route.fulfill(body=dad, content_type="application/javascript")
            else: await route.continue_()
        await p.route("**/*", troca)
        await p.goto(f"https://clubeanalitico.pages.dev/?c={SLUG}{ROTA}", wait_until="load"); await p.wait_for_timeout(2500)
        v = await p.evaluate("typeof VERSAO !== 'undefined' ? VERSAO : '?'")
        print(REV, SLUG, ROTA, "VERSAO", v, "erros", errs)
        await b.close()
asyncio.run(m())
