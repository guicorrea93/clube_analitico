"""Abre telas do site (Chrome sem janela, perfil próprio do AFA), guarda o texto visível, os erros de JavaScript e um print.
Uso: python -I revisao/AFA/telas.py   (lista de telas em TELAS)"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
sys.stdout.reconfigure(encoding="utf-8")
SCR = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/AFA"

TELAS = [
    ("egy-1", "historia/podio"), ("egy-1", "campeonato/resumo/2011/12"), ("egy-1", "campeonato/classificacao/2011/12"),
    ("egy-1", "campeonato/classificacao/1974/75"), ("egy-1", "campeonato/jogos/2015/16"), ("egy-1", "campeonato/resumo/2024/25"),
    ("egy-1", "clube/resumo/Al-Ahly"),
    ("mar-1", "historia/podio"), ("mar-1", "campeonato/classificacao/1972/73"), ("mar-1", "campeonato/resumo/1972/73"),
    ("mar-1", "campeonato/classificacao/1949/50"), ("mar-1", "campeonato/jogos/2013/14"), ("mar-1", "campeonato/resumo/1993/94"),
    ("mar-1", "clube/resumo/Wydad Casablanca"),
    ("alg-1", "historia/podio"), ("alg-1", "campeonato/classificacao/2019/20"), ("alg-1", "campeonato/resumo/1999/00"),
    ("alg-1", "campeonato/jogos/1974/75"), ("alg-1", "campeonato/classificacao/1962/63"), ("alg-1", "clube/resumo/JS Kabylie"),
    ("tun-1", "historia/podio"), ("tun-1", "campeonato/resumo/1951/52"), ("tun-1", "campeonato/classificacao/2021/22"),
    ("tun-1", "campeonato/jogos/2010/11"), ("tun-1", "campeonato/classificacao/1907"), ("tun-1", "clube/resumo/Espérance de Tunis"),
]


async def main():
    os.makedirs(SCR + "/telas", exist_ok=True)
    out = []
    async with async_playwright() as pw:
        ctx = await pw.chromium.launch_persistent_context(SCR + "/chrome-perfil", channel="chrome", headless=True,
                                                          viewport={"width": 1400, "height": 900})
        for k, (slug, rota) in enumerate(TELAS):
            p = await ctx.new_page()
            erros = []
            p.on("pageerror", lambda e: erros.append(str(e)))
            await p.goto(f"https://clubeanalitico.pages.dev/?c={slug}#{rota}", wait_until="load")
            await p.wait_for_timeout(3000)
            txt = await p.inner_text("body")
            foto = f"{SCR}/telas/{k:02d}_{slug}_{rota.replace('/', '_').replace(' ', '_')}.jpg"
            await p.screenshot(path=foto, type="jpeg", quality=55, full_page=False)
            out.append({"slug": slug, "rota": rota, "erros": erros, "texto": txt[:6000], "foto": foto})
            print(slug, rota, "erros JS:", erros[:2])
            await p.close()
        await ctx.close()
    json.dump(out, open(SCR + "/telas/telas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


asyncio.run(main())
