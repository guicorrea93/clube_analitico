"""Datas da Wikipédia em espanhol para os jogos das copas que a RSSSF traz sem data (CHICOPA-002, VENCOPA-001, 09/12/2026).

A página de cada edição ("Copa Chile 2012-13", "Copa Venezuela 2017") fica em data/coleta/<slug>/wikipedia/es_<chave>.txt;
se não estiver lá, é baixada uma vez. Dela saem os jogos com data dos modelos {{Partido}} e das tabelas de uma célula por
linha (wiki_copas). Só a data é usada, e só num jogo da RSSSF sem data com o mesmo mandante, visitante e placar (um só
jogo assim na página); placar, mando e fase continuam os da RSSSF.

Uso: datas(slug, chave, titulo, anos) -> {(mandante, visitante, gm, gv): data} (nomes como na página).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import wiki_copas  # noqa: E402
from wikipedia import wikitexto  # noqa: E402

RAIZ = AQUI.parent.parent


def pagina(slug: str, chave: str, titulo: str) -> Path | None:
    """Arquivo da página; baixa se ainda não existe (None: a Wikipédia não tem a página)."""
    arq = RAIZ / "data" / "coleta" / slug / "wikipedia" / f"es_{chave}.txt"
    if not arq.exists():
        texto = wikitexto("es", titulo)
        if texto is None:
            return None
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text(texto, encoding="utf-8")
    return arq


def datas(slug: str, chave: str, titulo: str, anos: tuple[int, int]) -> dict[tuple[str, str, int, int], str]:
    """{(mandante, visitante, gm, gv): data ISO} dos jogos com data da página; jogo repetido (mesmo mando e placar) sai."""
    arq = pagina(slug, chave, titulo)
    if arq is None:
        return {}
    arqs = [arq]
    # as fases iniciais ficam em anexos ligados à página ("Anexo:Primera fase de la Copa Chile 2009"): entram também
    texto = arq.read_text(encoding="utf-8")
    ano_t = re.search(r"\d{4}(?:-\d{2,4})?", titulo).group(0)
    anexos = sorted({m.group(1).strip() for m in re.finditer(r"\[\[(Anexo:[^\]|#]+)", texto) if ano_t in m.group(1)})
    for k, a in enumerate(anexos, 1):
        if (x := pagina(slug, f"{chave}_anexo{k}", a)) is not None:
            arqs.append(x)
    jogos = []
    for n, x in enumerate(arqs):
        ch = chave if n == 0 else f"{chave}_anexo{n}"
        jogos += wiki_copas.partidos(x, ch, "") + wiki_copas.tabela_jogos(x, ch, r".", r"^$", "", anos, grupos=False)
    por_jogo: dict[tuple[str, str, int, int], set[str]] = {}
    for j in jogos:
        if j.data:
            por_jogo.setdefault((j.mandante, j.visitante, j.gm, j.gv), set()).add(j.data)
    return {k: next(iter(ds)) for k, ds in por_jogo.items() if len(ds) == 1}
