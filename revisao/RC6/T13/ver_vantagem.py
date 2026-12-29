"""RC6/T13 (29/12/2026): reabre no site NO AR, com goto e espera longa, o Resumo das edições pedidas e diz se o cartão
'Vantagem do campeão' está em #cp-destaques (e o texto dele). Para tirar a dúvida do controle de rc5422_telas.py (troca de
hash com 450 ms). Só leitura. Uso: python -I -X utf8 revisao/RC6/T13/ver_vantagem.py slug#id ..."""
import asyncio, sys, time
from playwright.async_api import async_playwright
V = int(time.time())


async def main():
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel="chrome", headless=True)
        pag = await nav.new_page(viewport={"width": 1400, "height": 900})
        for x in sys.argv[1:]:
            s, i = x.split('#', 1)
            await pag.goto(f"https://clubeanalitico.pages.dev/?c={s}&t13={V}#campeonato/resumo/{i}", wait_until="load", timeout=60000)
            await pag.wait_for_timeout(2500)
            t = await pag.evaluate("(document.getElementById('cp-destaques') || {}).innerText || ''")
            k = t.lower().find('vantagem do campeão')   # innerText em maiúsculas (text-transform)
            print(s, i, 'TEM' if k >= 0 else 'NÃO TEM', t[k:k + 90].replace('\n', ' ') if k >= 0 else t[:120].replace('\n', ' '))
        await nav.close()


asyncio.run(main())
