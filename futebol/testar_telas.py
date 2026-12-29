"""Abre o painel no Chrome (um só, várias abas ao mesmo tempo, pelo Playwright) e acusa erro de JavaScript.

Uso: python futebol/testar_telas.py slug1 slug2 ... [slug:edicao ...] [--leve] [--n 8]
  slug          todas as abas da competição (as do lote)
  slug:edicao   as abas da edição (resumo, classificação, jogos, duelo)
  slug#rota     uma tela só (ex.: usa-1#clube/resumo/fall-river-marksmen)
  --leve        mais duas telas de cada uma das OUTRAS competições do painel (pega erro geral no index.html)
  --n N         abas ao mesmo tempo (padrão 8)
Sem slug nenhum, testa todas as abas de todas as competições."""
import asyncio
import re
import sys
import time
from pathlib import Path

from playwright.async_api import async_playwright

PAINEL = Path(__file__).resolve().parent.parent / "painel"
ROTAS = ["historia/" + s for s in ("corrida", "podio", "participacoes", "jogos", "gols", "pontos", "curiosidades")]
ROTAS += ["campeonato/" + s for s in ("resumo", "classificacao", "participantes", "jogos", "duelo", "corrida", "artilharia")]
ROTAS += ["clube/" + s for s in ("resumo", "campanhas", "confrontos", "jogos", "artilharia")]
LEVES = ["historia/corrida", "campeonato/resumo"]
TEXTO_RUIM = r"""() => { const a = document.querySelector('.aba:not([hidden])'); if (!a) return '';
  const t = a.innerText + ' ' + [...a.querySelectorAll('[data-dica], [title]')].map(x => (x.dataset.dica || '') + ' ' + (x.title || '')).join(' ');
  const m = t.match(/.{0,40}(\bNaN\b|\bundefined\b|nullº|\bnull\b colocado).{0,20}/); return m ? m[0] : ''; }"""
ESPERA = 1500   # ms depois do load: deixa os gráficos e as corridas desenharem


async def testar(casos: list[tuple[str, str]], n: int) -> list[str]:
    url0 = (PAINEL / "index.html").as_uri()
    falhas: list[str] = []
    fila: asyncio.Queue = asyncio.Queue()
    for c in casos:
        fila.put_nowait(c)
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel="chrome", headless=True)

        async def trabalhador() -> None:
            pag = await nav.new_page()
            erros: list[str] = []
            pag.on("pageerror", lambda e: erros.append(str(e).splitlines()[0]))
            while not fila.empty():
                slug, rota = fila.get_nowait()
                erros.clear()
                try:
                    await pag.goto(f"{url0}?c={slug}#{rota}", wait_until="load", timeout=60000)
                    await pag.wait_for_timeout(ESPERA)
                    if not await pag.evaluate("document.querySelector('.aba:not([hidden])') !== null"):
                        erros.append("nenhuma aba na tela")
                    # texto quebrado na tela ou nas dicas: "NaN%", "undefined", "nullº" (RC5-215, RC5-376)
                    ruim = await pag.evaluate(TEXTO_RUIM)
                    if ruim:
                        erros.append("texto quebrado: " + ruim)
                except Exception as e:   # tempo esgotado, página que não abriu
                    erros.append(type(e).__name__ + ": " + str(e).splitlines()[0])
                if erros:
                    falhas.append(f"{slug} {rota}: {erros[0]}")
                    print("FALHOU", slug, rota, erros[0], flush=True)
            await pag.close()

        await asyncio.gather(*(trabalhador() for _ in range(n)))
        await nav.close()
    return falhas


def main() -> None:
    argv = sys.argv[1:]
    n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 8
    args = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--n")]
    todas = re.findall(r'\{"s": "([^"]+)"', (PAINEL / "index.html").read_text(encoding="utf-8"))   # COMPS: o seletor
    slugs = [a for a in args if ":" not in a and "#" not in a] or ([] if args else todas)
    eds = [a.split(":", 1) for a in args if ":" in a and "#" not in a]
    casos = [(s, r) for s in slugs for r in ROTAS] + [tuple(a.split("#", 1)) for a in args if "#" in a]
    casos += [(s, f"campeonato/{sub}/{e}") for s, e in eds for sub in ("resumo", "classificacao", "jogos", "duelo")]
    if "--leve" in argv:
        casos += [(s, r) for s in todas if s not in slugs for r in LEVES]
    t0 = time.time()
    falhas = asyncio.run(testar(casos, n))
    print(f"{len(casos)} telas, {len(falhas)} com erro ({time.time() - t0:.0f} s, {n} abas ao mesmo tempo)")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
