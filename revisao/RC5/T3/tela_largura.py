"""RC5/T3: no celular (420 px), mede se a página rola de lado (scrollWidth > largura) e lista os elementos que passam da
borda direita, e textos cortados com reticências em nomes de clube. Uso: python revisao/RC5/T3/tela_largura.py lista.txt saida.txt"""
import asyncio, os, sys
from playwright.async_api import async_playwright
SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5\T3"
JS = """() => { const W = document.documentElement.clientWidth; const fora = [];
  for (const el of document.querySelectorAll('.aba:not([hidden]) *')) { const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > W + 1 && !el.closest('[class*=rolar],[class*=scroll],.tabela-rola,table,svg,.subnav-lat')) {
      let p = el.parentElement, rola = false; while (p) { const s = getComputedStyle(p); if (/(auto|scroll)/.test(s.overflowX)) { rola = true; break; } p = p.parentElement; }
      if (!rola) fora.push((el.className || el.tagName) + ':' + (el.textContent || '').trim().slice(0, 40) + ':' + Math.round(r.right)); } }
  return { sw: document.documentElement.scrollWidth, W, fora: fora.slice(0, 5) }; }"""
async def main():
    alvos = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    out = []
    async with async_playwright() as pw:
        ctx = await pw.chromium.launch_persistent_context(os.path.join(SCRATCH, "chrome-perfil2"), channel="chrome", headless=True, viewport={"width": 420, "height": 900})
        pag = await ctx.new_page()
        for x in alvos:
            slug, rota = x.split("#", 1)
            await pag.goto(f"https://clubeanalitico.pages.dev/?c={slug}#{rota}", wait_until="load", timeout=60000)
            await pag.wait_for_timeout(1500)
            r = await pag.evaluate(JS)
            out.append(f"{x}\tscrollWidth {r['sw']} / {r['W']}\t{'ROLA DE LADO' if r['sw'] > r['W'] + 1 else 'ok'}\t{' | '.join(r['fora'])}")
        await ctx.close()
    open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out) + "\n")
asyncio.run(main())
