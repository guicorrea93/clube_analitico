"""RC5/T3: Série B 1971 e 2000, aba Jogos: escolhe a 'Primeira fase' no seletor e lê os títulos dos grupos (confere que não sai 'Grupo Grupo')."""
import asyncio, os
from playwright.async_api import async_playwright
SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5\T3"
async def main():
    async with async_playwright() as pw:
        ctx = await pw.chromium.launch_persistent_context(os.path.join(SCRATCH, "chrome-perfil2"), channel="chrome", headless=True, viewport={"width": 1400, "height": 1500})
        pag = await ctx.new_page()
        for ed in ("1971", "2000"):
            await pag.goto(f"https://clubeanalitico.pages.dev/?c=bra-serie-b#campeonato/jogos/{ed}", wait_until="load"); await pag.wait_for_timeout(1500)
            sels = await pag.evaluate("[...document.querySelectorAll('.aba:not([hidden]) select')].map(s => [s.id, [...s.options].map(o => o.text)])")
            await pag.evaluate("""() => { const s = document.getElementById('cpj-sel'); s.selectedIndex = [...s.options].findIndex(o => o.text === 'Primeira fase'); s.dispatchEvent(new Event('change', {bubbles: true})); }""")
            await pag.wait_for_timeout(800)
            hs = await pag.evaluate("[...document.querySelectorAll('.aba:not([hidden]) h3')].map(h => h.textContent)")
            print(ed, "títulos:", hs[:10])
            await pag.screenshot(path=os.path.join(SCRATCH, "prints", f"serie-b_jogos_{ed}_primeira_fase.png"))
        await ctx.close()
asyncio.run(main())
