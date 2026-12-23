"""Campeão de cada edição da liga do Nepal (a Martyr's Memorial A-Division League, a liga de Kathmandu).

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 45 edições): a A-Division de 1954/55 a 2023, as 45 edições da
lista de campeões da RSSSF (data/coleta/nep-1/rsssf/nepalchamp.html, bloco "Martyr's Memorial League Tournament
(Kathmandu)", "Number of Titles (45)", atualizada em 04/07/2026). Os anos "not held" não têm edição. Fora: os
torneios de antes (1934, 1947 e o Ram Janaki de 1951), a National League (2011/12, 2015 e 2026), a Nepal Super League
(franquias), as copas e a 2026/27 (em andamento).

Decisão do Guilherme (1): 1974 com o New Road Team campeão, como a RSSSF; a Wikipédia dá "1973–74" ao Ranipokhari
Corner Team, sem fonte (vai na observação da edição, importar.TEXTO_TEMPORADA).

O ano entre colchetes da lista é o do calendário nepalês (Bikram Sambat, "BS"), guardado em "bs".

Uso: lista() -> [{"temporada", "campeao", "vice", "co_campeao", "sem_campeao", "bs", "nome_lista"}];
python coleta/nep-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_nep import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "nep-1"
# o vice que só a página da temporada dá (sem tabela): 1981/82, "runners-up New Road Team 16 points" (nepal82.html)
VICE = {"1981/82": "New Road Team"}


def _c(txt: str, tp: str) -> str:
    c = clube(re.sub(r"\s*\([^)]*\)\s*$", "", txt.strip()), tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_nep.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "nepalchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    a = t.find("Martyr's Memorial League Tournament (Kathmandu)")
    bloco = t[a:t.find("Number of Titles (45)")]
    saida = []
    for linha in bloco.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*\[([\d/]+) BS\]\s*$", linha)
        if not m or re.search(r"(?i)not held", m.group(2)):
            continue
        tp = m.group(1)
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "co_campeao": None,
                      "vice": VICE.get(tp), "sem_campeao": "", "bs": m.group(3),
                      "nome_lista": re.sub(r"\s*\([^)]*\)\s*$", "", m.group(2).strip())})
    assert len(saida) == 45, len(saida)
    return saida


def wiki_lista() -> dict[str, str]:
    """{temporada: campeão} da lista do artigo da liga na Wikipédia (en_a_division.txt), para conferir; "1973–74" fica
    "1973/74" (a RSSSF dá 1974 ao New Road Team)."""
    t = (DADOS / "wikipedia" / "en_a_division.txt").read_text(encoding="utf-8")
    t = t[t.find("== Champions =="):]
    t = t[:t.find("|}")]
    saida = {}
    for linha in t.split("\n|-")[1:]:
        if "not held" in linha or "held instead" in linha:
            continue
        # a linha: "'''N'''|| temporada || ano BS ||[[clube]]" (ou uma célula por linha, de 2018/19 em diante)
        celulas = [c.strip() for c in re.split(r"\|\||\n\|", linha) if c.strip()]
        if len(celulas) < 4:
            continue
        tp = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", celulas[1])
        tp = re.sub(r"\{\{nobr\|([^}]*)\}\}", r"\1", tp).strip().replace("–", "/").replace("-", "/")
        venc = re.search(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", celulas[3])
        if re.fullmatch(r"\d{4}(?:/\d{2})?", tp) and venc:
            saida[tp] = venc.group(1).strip()
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    w = wiki_lista()
    for x in xs:
        print(x["temporada"], x["bs"], "|", x["campeao"], "|", x["vice"], "| Wikipédia:", w.get(x["temporada"]))
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
    print("só na Wikipédia:", {k: v for k, v in w.items() if k not in {x["temporada"] for x in xs}})
