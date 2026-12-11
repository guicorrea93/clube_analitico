"""RC5/T3: abre telas do SITE (clubeanalitico.pages.dev) no Chrome sem janela (Playwright, perfil próprio no SCRATCH)
e grava o texto visível (innerText da aba aberta) e, se pedido, um print.
Uso: python revisao/RC5/T3/tela.py saida.jsonl [--print DIR] [--largura 1400] slug#rota [slug#rota ...]
     ou com --lista arquivo (uma 'slug#rota' por linha)."""
import asyncio, json, sys, os, re
from playwright.async_api import async_playwright
SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5\T3"
SITE = "https://clubeanalitico.pages.dev/"

async def main():
    a = sys.argv[1:]
    saida = a.pop(0)
    pr = None; larg = 1400; n = 6
    if "--print" in a: i = a.index("--print"); pr = a[i + 1]; del a[i:i + 2]
    if "--largura" in a: i = a.index("--largura"); larg = int(a[i + 1]); del a[i:i + 2]
    if "--n" in a: i = a.index("--n"); n = int(a[i + 1]); del a[i:i + 2]
    perfil = "chrome-perfil"
    if "--perfil" in a: i = a.index("--perfil"); perfil = a[i + 1]; del a[i:i + 2]
    if "--lista" in a:
        i = a.index("--lista"); f = a[i + 1]; del a[i:i + 2]
        a += [l.strip() for l in open(f, encoding="utf-8") if l.strip() and not l.startswith("#")]
    fila = asyncio.Queue()
    for x in a: fila.put_nowait(x)
    res = []
    async with async_playwright() as pw:
        ctx = await pw.chromium.launch_persistent_context(os.path.join(SCRATCH, perfil), channel="chrome", headless=True,
                                                          viewport={"width": larg, "height": 1500})
        async def trab():
            pag = await ctx.new_page()
            erros = []
            pag.on("pageerror", lambda e: erros.append(str(e).splitlines()[0]))
            while not fila.empty():
                x = fila.get_nowait(); slug, rota = x.split("#", 1)
                erros.clear()
                url = f"{SITE}?c={slug}#{rota}"
                try:
                    await pag.goto(url, wait_until="load", timeout=60000)
                    await pag.wait_for_timeout(1800)
                    txt = await pag.evaluate("(document.querySelector('.aba:not([hidden])')||document.body).innerText")
                    hashf = await pag.evaluate("location.hash")
                    if pr:
                        nome = re.sub(r"[^A-Za-z0-9_.-]+", "_", f"{slug}_{rota}")[:120] + f"_{larg}.png"
                        await pag.screenshot(path=os.path.join(pr, nome), full_page=False)
                except Exception as e:
                    txt = "ERRO " + str(e).splitlines()[0]; hashf = ""
                res.append({"alvo": x, "url": url, "hash_final": hashf, "erros_js": list(erros), "texto": txt})
            await pag.close()
        await asyncio.gather(*(trab() for _ in range(n)))
        await ctx.close()
    with open(saida, "w", encoding="utf-8") as f:
        for r in sorted(res, key=lambda r: a.index(r["alvo"])):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(len(res), "telas", sum(1 for r in res if r["erros_js"]), "com erro js")

asyncio.run(main())
