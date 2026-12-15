"""Campeão de cada temporada da liga do Catar pela lista da RSSSF (data/coleta/qat-1/rsssf/qatchamp.html), conferido
com a tabela de títulos por clube da Wikipédia em inglês ("Qatar Stars League", seção "Champions", en_qsl.txt).

A RSSSF separa "unofficial championship" (1963/64 a 1971/72) de "official championship" (1972/73 em diante) e marca
1974/75 "no champions" (sem campeonato: sem edição). A Wikipédia não tem vice; o vice vem da tabela final da página da
temporada na RSSSF (importar.py).

Uso como biblioteca: lista() -> [{"temporada": "1963/64", "fim": 1964, "campeao": nome de exibição, "oficial": bool}];
wiki() -> {fim: clube}; para conferir: python coleta/qat-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_qat import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "qat-1"


def _c(txt: str) -> str:
    c = clube(txt)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} (acrescente em clubes_qat.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "qatchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("unofficial championship"):t.find("Number of Titles")]
    saida, oficial = [], False
    for linha in t.split("\n"):
        if linha.strip() == "official championship":
            oficial = True
        m = re.match(r"^(\d{4})/(\d{2})\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)no champions", m.group(3)):
            continue
        ini = int(m.group(1))
        saida.append({"temporada": f"{ini}/{m.group(2)}", "fim": ini + 1, "campeao": _c(m.group(3)), "oficial": oficial})
    return saida


def wiki() -> dict[int, str]:
    t = (DADOS / "wikipedia" / "en_qsl.txt").read_text(encoding="utf-8")
    t = t[t.find("=== Champions ==="):t.find("=== Total titles")]
    saida = {}
    for bloco in re.split(r"\n\|-", t)[1:]:
        linhas = [l for l in bloco.split("\n") if l.startswith("|")]
        if len(linhas) < 3:
            continue
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", linhas[0][1:]).strip()
        for ini in re.findall(r"\|(\d{4})[–-]\d{2,4}\]\]", linhas[2]):
            saida[int(ini) + 1] = _c(nome.replace("Maaref", "Maref"))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    w = wiki()
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", "oficial" if x["oficial"] else "não oficial",
              "" if w.get(x["fim"]) == x["campeao"] else f"<< Wikipédia: {w.get(x['fim'])}")
