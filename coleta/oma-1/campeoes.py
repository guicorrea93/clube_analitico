"""Campeão de cada temporada da liga omanita pela lista da RSSSF (data/coleta/oma-1/rsssf/omanchamp.html: "1975/76
Fanja  [+]", "1977/78  Rowi (Muscat)", "1999/00  Al-Oruba (Sur)"), de 1975/76 a 2025/26 (escopo aprovado pelo Guilherme
em 23/12/2026, opção A: as 51 temporadas da lista; 2026/27, em andamento, fica de fora).

- Sem campeão: 2020/21 (a lista: "abandoned"; a página da temporada: "league abandoned on Apr 1 due to Covid-19
  pandemic; season declared void").
- Vice: a nota da lista dá o Al-Nasr como vice em 1982/83, 1984/85 e 1989/90 ("[*] in these three seasons ..., Al-Nasr
  were runners-up"); nos outros anos o vice sai da tabela (importar.py).
- 1975/76: a lista dá o título ao Fanja ("[+] Fanja defeated Rowi 4-0 to claim the title"); a Wikipédia e o ogol
  começam a contar em 1976/77 (a liga foi fundada em 1976) e dão ao Fanja um título a menos (DIFERENCA).

Uso como biblioteca: lista() -> [{"temporada": "1975/76", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": motivo ou "", "nota": a diferença com outras listas ou ""}]; para conferir: python coleta/oma-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_oma import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "oma-1"
MOTIVO = {"2020/21": "campeonato abandonado em 01/04/2021 pela pandemia de covid-19 e anulado (RSSSF: \"abandoned\"; "
                     "\"season declared void\")"}
# o vice que a lista da RSSSF dá na nota "[*]"
VICE_NOTA = {"1982/83", "1984/85", "1989/90"}
DIFERENCA = {
    "1975/76": "a lista da RSSSF dá este título ao Fanja (\"Fanja defeated Rowi 4-0 to claim the title\"); a Wikipédia e o "
               "ogol não têm esta edição (começam em 1976/77, o ano de fundação da liga) e contam um título a menos para o "
               "Fanja (9 na Wikipédia, 10 na RSSSF)",
    "2020/21": "a lista da Wikipédia põe \"2020–21 Dhofar (12)\", mas o artigo da temporada diz \"No Champion\", e a RSSSF e o "
               "ogol dão sem campeão",
}


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_oma.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "omanchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[:t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}/\d{2})\s+(.+?)\s*$", linha)
        if not m:
            continue
        tp, resto = m.group(1), re.sub(r"\s*\[[^\]]*\]\s*$", "", m.group(2)).strip()
        if re.search(r"(?i)abandoned", resto):
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None, "sem_campeao": MOTIVO[tp],
                          "nota": DIFERENCA.get(tp, "")})
            continue
        saida.append({"temporada": tp, "campeao": _c(resto, tp), "co_campeao": None,
                      "vice": _c("Al-Nasr", tp) if tp in VICE_NOTA else None, "sem_campeao": "",
                      "nota": DIFERENCA.get(tp, "")})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["sem_campeao"][:40])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
