"""Abre rotas do site e guarda print + texto do conteúdo visível. Uso: python -I revisao/CCB/telas.py lista.txt
lista: linhas 'slug|rota|arquivo' (rota sem #)."""
import asyncio, sys, urllib.parse
from playwright.async_api import async_playwright
SCR = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/CCB"
async def main(lista):
    async with async_playwright() as pw:
        ctx = await pw.chromium.launch_persistent_context(SCR + "/chrome-perfil", channel="chrome", headless=True, viewport={"width": 1400, "height": 900})
        p = await ctx.new_page(); erros = []
        p.on("pageerror", lambda e: erros.append(str(e)))
        for l in open(lista, encoding="utf-8"):
            if not l.strip(): continue
            slug, rota, arq = l.strip().split("|")
            erros.clear()
            await p.goto(f"https://clubeanalitico.pages.dev/?c={slug}#{urllib.parse.quote(rota, safe='/')}", wait_until="load")
            await p.wait_for_timeout(2500)
            txt = await p.evaluate("() => { const s=[...document.querySelectorAll('section, main, .painel, .conteudo')].filter(e=>e.offsetParent!==null); return (s.length? s.map(e=>e.innerText).join(String.fromCharCode(10)) : document.body.innerText); }")
            open(SCR + "/" + arq + ".txt", "w", encoding="utf-8").write(txt)
            await p.screenshot(path=SCR + "/" + arq + ".jpg", type="jpeg", quality=55, full_page=False)
            print(slug, rota, "->", arq, "| erros JS:", erros[:2], "| chars", len(txt))
        await ctx.close()
asyncio.run(main(sys.argv[1]))
