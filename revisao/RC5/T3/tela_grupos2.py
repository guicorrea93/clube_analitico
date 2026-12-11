"""RC5/T3: mesma conferência do tela_grupos.py num Chrome sem cache (contexto novo) e mostra o HTML do título do grupo."""
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel="chrome", headless=True)
        pag = await nav.new_page()
        await pag.goto("https://clubeanalitico.pages.dev/?c=bra-serie-b#campeonato/jogos/1971", wait_until="load"); await pag.wait_for_timeout(1500)
        await pag.evaluate("""() => { const s = document.getElementById('cpj-sel'); s.selectedIndex = 0; s.dispatchEvent(new Event('change', {bubbles: true})); }""")
        await pag.wait_for_timeout(800)
        print(await pag.evaluate("[...document.querySelectorAll('.cp-subgrupo')].slice(0,3).map(h => h.outerHTML)"))
        print(await pag.evaluate("[...document.scripts].some(s => s.textContent.includes(\"/^grupo/i.test(sg)\"))"))
        await nav.close()
asyncio.run(main())
