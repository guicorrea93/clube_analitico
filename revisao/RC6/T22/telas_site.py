"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra; rotas em revisao/RC6/T22/rotas_T22.txt, 267 + 2 telas). Antes: RC6/T21 (02/01/2027; de RC6/T20; com "!", grava também os escudos (img src) da aba aberta). Antes: RC6/T20 (02/01/2027; de RC6/T19, sem mudança de regra). Antes: RC6/T19 (30/12/2026; de RC6/T16, sem mudança de regra). Antes: RC6/T16 (30/12/2026; de RC6/T15, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T15 (30/12/2026; de RC6/T14, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: RC6/T14 (30/12/2026; de RC6/T13, sem mudança de regra). Antes: RC6/T13 (29/12/2026; de RC6/T12, sem mudança de regra). Antes: RC6/T12 (de RC6/T11/telas_site.py: também as abas de clube; acusa "nullº", "null colocado", "NaN%" sem  no fim, e o texto das dicas [data-dica] e [title] da página toda): telas do site NO AR (Playwright, Chrome sem janela): (1) as abas de história e de campeonato (edição aberta) de
cada competição pedida; (2) rotas avulsas (slug#rota) dos itens conferidos. Acusa erro de JavaScript e as palavras
'null', 'NaN', 'undefined' no texto visível; grava o texto de #cp-podio, #cp-destaques e #cp-nota (e o da aba aberta, se
pedido com '!') em SAIDA/telas_txt.tsv. Só leitura. Uso: python -I -X utf8 revisao/RC6/T11/telas_site.py SAIDA arq_rotas
(arq_rotas: uma linha por slug, ou slug#rota, ou slug#rota! para guardar o texto todo)"""
import asyncio, sys, os, re, time
from playwright.async_api import async_playwright
S, ARQ = sys.argv[1], sys.argv[2]
ROTAS = ["historia/" + s for s in ("corrida", "podio", "participacoes", "jogos", "gols", "pontos", "curiosidades")]
ROTAS += ["campeonato/" + s for s in ("resumo", "classificacao", "participantes", "jogos", "duelo", "corrida", "artilharia")]
ROTAS += ["clube/" + s for s in ("resumo", "campanhas", "confrontos", "jogos", "artilharia")]
casos = []
for l in open(ARQ, encoding="utf-8"):
    l = l.strip()
    if not l: continue
    if "#" in l: s, r = l.split("#", 1); casos.append((s, r))
    else: casos += [(l, r) for r in ROTAS]
RUIM = re.compile(r"(?<![A-Za-z])(null|NaN|undefined)(?![a-z])")
V = int(time.time())
async def main():
    fila = asyncio.Queue(); [fila.put_nowait(c) for c in casos]
    falhas, textos = [], []
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel="chrome", headless=True)
        async def trab():
            pag = await nav.new_page(viewport={"width": 1400, "height": 900}); erros = []
            pag.on("pageerror", lambda e: erros.append(str(e).splitlines()[0]))
            while not fila.empty():
                s, r = fila.get_nowait(); erros.clear(); todo = r.endswith("!"); r = r.rstrip("!")
                try:
                    await pag.goto(f"https://clubeanalitico.pages.dev/?c={s}&t22={V}#{r}", wait_until="load", timeout=60000)
                    await pag.wait_for_timeout(1800)
                    t = await pag.evaluate("document.body.innerText + ' ¦DICAS¦ ' + [...document.querySelectorAll('[data-dica], [title]')].map(x => (x.dataset.dica || '') + ' ' + (x.title || '')).join(' ¦ ')")
                    for m in RUIM.finditer(t): erros.append(f"palavra '{m.group(0)}': ...{t[max(0, m.start() - 60):m.end() + 40]!r}")
                    if todo or r.startswith("campeonato/resumo/"):
                        x = await pag.evaluate(r"""() => ['cp-podio','cp-destaques','cp-nota'].map(i => { const e = document.getElementById(i); return e ? e.innerText.replace(/\s+/g,' ') : ''; }).join(' || ')""")
                        if todo: x += " || ABA: " + (await pag.evaluate("(document.querySelector('.aba:not([hidden])')||document.body).innerText")).replace("\n", " ¶ ")[:6000]
                        if todo: x += " || ESCUDOS: " + " ".join(sorted(set(await pag.evaluate("[...(document.querySelector('.aba:not([hidden])')||document.body).querySelectorAll('img')].map(i => (i.getAttribute('src')||'').split('?')[0]).filter(s => s.includes('escudos/'))"))))
                        textos.append((s, r, x))
                except Exception as e: erros.append(type(e).__name__ + ": " + str(e).splitlines()[0])
                if erros: falhas.append((s, r, erros[0]))
            await pag.close()
        await asyncio.gather(*(trab() for _ in range(8)))
        await nav.close()
    with open(os.path.join(S, "telas_txt.tsv"), "a", encoding="utf-8") as o:
        for x in textos: o.write("\t".join(x) + "\n")
    with open(os.path.join(S, "telas_falhas.tsv"), "a", encoding="utf-8") as o:
        for x in falhas: o.write("\t".join(x) + "\n")
    print(len(casos), "telas;", len(falhas), "falhas"); [print(*x, sep="\t") for x in falhas[:40]]
asyncio.run(main())
