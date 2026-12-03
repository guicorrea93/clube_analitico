"""AFC: abre uma tela do site e imprime o texto de um elemento (conferência pontual). Uso: python -I revisao/AFC/olhar_tela.py slug rota seletor [print.jpg]"""
import asyncio, sys
sys.stdout.reconfigure(encoding="utf-8")
from playwright.async_api import async_playwright
SCR = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/AFC"
async def main(slug, rota, sel, foto=None):
    async with async_playwright() as pw:
        ctx = await pw.chromium.launch_persistent_context(SCR + "/chrome-perfil", channel="chrome", headless=True, viewport={"width": 1400, "height": 900})
        p = await ctx.new_page(); erros = []
        p.on("pageerror", lambda e: erros.append(str(e)))
        await p.goto(f"https://clubeanalitico.pages.dev/?c={slug}#{rota}", wait_until="load"); await p.wait_for_timeout(2500)
        el = await p.query_selector(sel)
        print((await el.inner_text())[:3000] if el else "(sem elemento)")
        if foto:
            if el: await el.scroll_into_view_if_needed()
            await p.screenshot(path=SCR + "/" + foto, type="jpeg", quality=60)
        print("erros JS:", erros)
        await ctx.close()
asyncio.run(main(*sys.argv[1:]))
