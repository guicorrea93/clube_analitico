"""PN4: varredura de telas do SITE (https://clubeanalitico.pages.dev) nas 100 competições, pelo Playwright (Chrome sem janela).

Para cada competição: História (Pódio, Corrida, Curiosidades), Por campeonato (Resumo, Classificação, Participantes, Jogos,
Artilharia) de 1 edição antiga e 1 recente (mais as edições especiais de EXTRAS) e Por clube (Resumo) do clube com mais títulos.
Em cada tela: erro de JavaScript, recurso que não carregou (404), imagem quebrada, aba vazia, textos "undefined", "NaN",
"null", "Infinity", "[object" e "?" em "Títulos por estado". Tira um print (jpg) de cada tela.
Confere também se o dados/<slug>.js do site é igual ao local.

Uso, na raiz do projeto: python -I revisao/PN4/varrer_telas.py [slug ...]
Saída: revisao/PN4/telas_saida.csv, revisao/PN4/telas_saida.txt; prints em SCRATCH/PN4/telas/.
"""
import asyncio
import csv
import hashlib
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

from playwright.async_api import async_playwright

sys.path.insert(0, str(Path(__file__).parent))
from carregar import RAIZ, carregar, comps  # noqa: E402

SITE = "https://clubeanalitico.pages.dev/"
SCRATCH = Path(r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/"
               r"a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/PN4")
TELAS = SCRATCH / "telas"
SAI = Path(__file__).parent
ESPERA_LOAD = 2500
ESPERA_HASH = 900
# edições e clubes especiais (mudanças do agente 1 e pendências do avisos-do-painel.md)
EXTRAS = {
    "sur-1": {"eds": ["1929", "1930/31", "2025/26"], "clubes": ["Transvaal de Paramaribo", "Robinhood"]},
    "uae-1": {"eds": ["1982/83", "1985/86", "1989/90"]},
    "ecu-2": {"eds": ["1988"]},
    "pol-1": {"eds": ["1951"]},
    "mex-1": {"eds": ["2025 Clausura", "2025 Apertura", "1921/22 Liga Nacional"]},
    "hai-1": {"eds": ["2020/21 Ouverture", "2020/21 Clôture", "1992/93"]},
    "crc-1": {"eds": ["2025 Clausura", "2025 Apertura", "1998/99"]},
    "slv-1": {"eds": ["2006 Apertura", "2007 Clausura"]},
    "hon-1": {"eds": ["2025 Apertura"]},
    "gua-1": {"eds": ["1998/99"]},
    "pan-1": {"eds": ["2005 Apertura"]},
    "cuw-1": {"eds": ["2023/24", "2018/19"], "clubes": ["Hercules"]},
    "jam-1": {"eds": ["2000/01"]},
    "can-1": {"eds": ["1987", "2020"]},
    "tri-1": {"eds": ["1998", "2025/26"]},
    "cok-1": {"eds": ["2000", "2005"]},
    "van-1": {"eds": ["2015"]},
    "tah-1": {"eds": ["1999/00"]},
    "sam-1": {"eds": ["2024", "2008"]},
    "irn-1": {"eds": ["1971/72"]},
    "bel-1": {"eds": ["2017/18"]},
    "arg-1": {"eds": ["1912 Asociación", "2019/20", "2021"]},
    "par-1": {"clubes": ["Olimpia"]},
    "esp-1": {"clubes": ["Hércules"]},
    "uru-1": {"clubes": ["Independencia"]},
    "ven-1": {"clubes": ["Falcón FC"]},
    "bra-serie-a": {"eds": ["2025"]},
    "bra-serie-b": {"eds": ["2025"]},
    "col-1": {"eds": ["1996/97", "2024 Apertura"]},
    "col-2": {"eds": ["2023"]},
    "uru-2": {"eds": ["2023"]},
    "alg-1": {"eds": ["1979/80"]},
    "aut-1": {"eds": ["1960/61"]},
    "bra-rs-1": {"clubes": ["SÃ\x81O PAULO-RS"]},
}
SUBS_ED = ["resumo", "classificacao", "participantes", "jogos", "artilharia"]
RUIM = re.compile(r"\bundefined\b|\bNaN\b|\bnull|Infinity|\[object")


def slug_clube(c):
    import unicodedata
    s = unicodedata.normalize("NFD", c)
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", s))


def rotas(slug):
    D = carregar(slug)
    EDS, ED = D["EDS"], D["ED"]
    antiga = next((e["id"] for e in EDS if e["j"]), EDS[0]["id"])
    recente = EDS[-1]["id"]
    eds = list(dict.fromkeys([antiga, recente] + [x for x in EXTRAS.get(slug, {}).get("eds", []) if any(e["id"] == x for e in EDS)]))
    tit = Counter(c for e in ED for c in [e.get("campeao"), *(e.get("co") or [])] if c)
    clube = tit.most_common(1)[0][0] if tit else next(iter(D["PART"]))
    clubes = [clube] + [c for c in EXTRAS.get(slug, {}).get("clubes", []) if c in D["PART"] or any(r[0] == c for e in EDS for r in e["tab"])]
    rs = ["historia/podio", "historia/corrida", "historia/curiosidades"]
    rs += [f"campeonato/{s}/{ed}" for ed in eds for s in SUBS_ED]
    rs += [f"clube/resumo/{slug_clube(c)}" for c in dict.fromkeys(clubes)]
    return rs


AVALIAR = r"""() => {
  const aba = document.querySelector('.aba:not([hidden])');
  if (!aba) return {erro: 'nenhuma aba na tela'};
  const secs = [...aba.querySelectorAll('section[data-sub]:not([hidden])')];
  const texto = secs.map(s => s.innerText).join('\n');
  const topo = (aba.querySelector('.cartoes-topo') || {}).innerText || '';
  const imgs = [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).map(i => i.getAttribute('src'));
  const uf = [...aba.querySelectorAll('h3, .cu-rot, b')].find(x => /Títulos por estado/.test(x.textContent));
  let ufTxt = '';
  if (uf) { let n = uf.closest('div, section'); ufTxt = n ? n.innerText.slice(0, 2000) : ''; }
  return {texto: texto.slice(0, 20000), topo, tam: texto.length, imgs: [...new Set(imgs)].slice(0, 10), ufTxt,
          titulo: (document.getElementById('cp-titulo') || {}).textContent || '',
          linhas: aba.querySelectorAll('section[data-sub]:not([hidden]) tbody tr').length,
          jogos: aba.querySelectorAll('section[data-sub]:not([hidden]) .cp-jogo').length,
          largura: document.documentElement.scrollWidth};
}"""


async def comp(nav, slug, saida, hashes):
    ctx = nav
    pag = await ctx.new_page()
    erros, falhas = [], []
    pag.on("pageerror", lambda e: erros.append(str(e).splitlines()[0][:200]))
    pag.on("console", lambda m: erros.append("console: " + m.text[:200]) if m.type == "error" else None)

    async def resp(r):
        if r.status >= 400:
            falhas.append(f"{r.status} {r.url[-80:]}")
        if f"/dados/{slug}.js" in r.url and r.status == 200:
            try:
                hashes[slug] = hashlib.sha256(await r.body()).hexdigest()
            except Exception as e:  # noqa: BLE001
                hashes[slug] = "erro " + str(e)[:50]
    pag.on("response", lambda r: asyncio.ensure_future(resp(r)))
    rs = rotas(slug)
    primeira = True
    for rota in rs:
        erros.clear(); falhas.clear()
        try:
            if primeira:
                await pag.goto(f"{SITE}?c={slug}#{rota}", wait_until="load", timeout=90000)
                await pag.wait_for_timeout(ESPERA_LOAD)
                primeira = False
            else:
                await pag.evaluate("h => { location.hash = h; }", rota)
                await pag.wait_for_timeout(ESPERA_HASH)
            r = await pag.evaluate(AVALIAR)
            nome = re.sub(r"[^a-zA-Z0-9]+", "_", f"{slug}__{rota}")[:150]
            await pag.screenshot(path=str(TELAS / f"{nome}.jpg"), type="jpeg", quality=55)
        except Exception as e:  # noqa: BLE001
            r = {"erro": type(e).__name__ + ": " + str(e).splitlines()[0][:200]}
            nome = ""
        ruins = sorted(set(m.group(0) for m in RUIM.finditer(r.get("texto", "") + "\n" + r.get("topo", ""))))
        ctxs = []
        for m in RUIM.finditer(r.get("texto", "")):
            ctxs.append(r["texto"][max(0, m.start() - 60):m.end() + 40].replace("\n", " | "))
        uf_q = "?" in r.get("ufTxt", "")
        saida.append({"slug": slug, "rota": rota, "js": " || ".join(dict.fromkeys(erros))[:400], "http": " || ".join(dict.fromkeys(falhas))[:300],
                      "erro": r.get("erro", ""), "vazio": int(r.get("tam", 0) < 40), "tam": r.get("tam", 0),
                      "ruins": " ".join(ruins), "contexto": " ## ".join(ctxs[:3])[:500], "imgs_quebradas": " ".join(r.get("imgs", [])),
                      "uf_interrogacao": int(uf_q), "uf": r.get("ufTxt", "")[:300].replace("\n", " | ") if "curiosidades" in rota else "",
                      "titulo": r.get("titulo", ""), "linhas": r.get("linhas", 0), "jogos": r.get("jogos", 0), "largura": r.get("largura", 0),
                      "print": nome + ".jpg" if nome else ""})
    await pag.close()


async def main(slugs, n=6):
    TELAS.mkdir(parents=True, exist_ok=True)
    saida, hashes = [], {}
    fila = asyncio.Queue()
    for s in slugs:
        fila.put_nowait(s)
    t0 = time.time()
    async with async_playwright() as pw:
        ctx = await pw.chromium.launch_persistent_context(str(SCRATCH / "chrome-perfil"), channel="chrome", headless=True,
                                                          viewport={"width": 1400, "height": 900})

        async def trab():
            while not fila.empty():
                s = fila.get_nowait()
                try:
                    await comp(ctx, s, saida, hashes)
                except Exception as e:  # noqa: BLE001
                    saida.append({"slug": s, "rota": "*", "erro": "falhou: " + str(e)[:200]})
                print(f"{s} ok ({time.time() - t0:.0f} s)", flush=True)
        await asyncio.gather(*(trab() for _ in range(n)))
        await ctx.close()
    campos = ["slug", "rota", "js", "http", "erro", "vazio", "tam", "ruins", "contexto", "imgs_quebradas", "uf_interrogacao", "uf",
              "titulo", "linhas", "jogos", "largura", "print"]
    arq = SAI / ("telas_saida.csv" if len(slugs) > 10 else "telas_saida_parcial.csv")
    with open(arq, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, campos, restval="")
        w.writeheader()
        w.writerows(sorted(saida, key=lambda x: (x["slug"], x["rota"])))
    # site x local
    dif = []
    for s, h in hashes.items():
        loc = hashlib.sha256((RAIZ / "painel" / "dados" / f"{s}.js").read_bytes()).hexdigest()
        if loc != h:
            dif.append(s)
    (SAI / "telas_site_x_local.json").write_text(json.dumps({"comparados": len(hashes), "diferentes": dif}, ensure_ascii=False), encoding="utf-8")
    print(f"{len(saida)} telas em {time.time() - t0:.0f} s; dados site x local diferentes: {dif}")


if __name__ == "__main__":
    args = sys.argv[1:]
    todas = [c["s"] for c in comps()]
    asyncio.run(main(args or todas))
