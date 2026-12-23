"""Leitores das fontes da fij-2 que não são a RSSSF:

- plataforma de resultados da federação de Fiji e da OFC (data/coleta/fij-2/plataforma/<id>.html, baixadas por baixar.py):
  cada jogo é um bloco "Match N", data, data e hora (ou só a hora, na OFC), estádio, mandante, gols, ":", gols, nota
  (o placar do intervalo "(1:0)." e às vezes um texto: "(2:2)Forfeit", "(0:1)Dreketi FC had filled in a ineligible
  player..."), visitante; "Match Day N" antes dos blocos dá a rodada; jogo sem placar tem só o ":";
- matriz de resultados da Wikipédia ({{#invoke:sports results}}: "match_NAV_LAM = 2-1", nomes em "name_NAV").

Uso como biblioteca: jogos(id) -> [dict]; matriz(arquivo_wiki, n) -> [dict] (n = a n-ésima matriz da página).
Uso direto: python coleta/fij-2/plataforma.py <id>
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

DADOS = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "fij-2"


def _linhas(arq: Path) -> list[str]:
    raw = arq.read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", raw, flags=re.S)
    return [l.strip() for l in html.unescape(re.sub(r"<[^>]+>", "\n", t)).split("\n") if l.strip()]


_TIME = re.compile(r"^[A-Z][A-Za-z' ]+ FC$")


def jogos(ident: str) -> list[dict]:
    ls = _linhas(DADOS / "plataforma" / f"{ident}.html")
    idx = [i for i, l in enumerate(ls) if re.fullmatch(r"Match \d+", l)]
    out, rodada = [], None
    for n, i in enumerate(idx):
        # rodada: o último "Match Day N" antes do bloco
        for k in range(i - 1, (idx[n - 1] if n else 0) - 1, -1):
            if (m := re.fullmatch(r"Match Day (\d+)", ls[k])):
                rodada = int(m[1])
                break
        bloco = ls[i + 1:(idx[n + 1] if n + 1 < len(idx) else i + 16)]
        corte = next((k for k, x in enumerate(bloco) if re.fullmatch(r"Match Day \d+|Report|#", x)), len(bloco))
        bloco = bloco[:corte]
        data = re.fullmatch(r"(\d\d)\.(\d\d)\.(\d{4})\.", bloco[0])
        k = 1
        hora = None
        if (mh := re.fullmatch(r"(?:\d\d\.\d\d\.\d{4}\.\s+)?(\d\d:\d\d)", bloco[1])):
            hora, k = mh[1], 2
        estadio, mandante = bloco[k], bloco[k + 1]
        resto = bloco[k + 2:]
        dois = resto.index(":")
        gm = int(resto[dois - 1]) if dois and resto[dois - 1].isdigit() else None
        gv = int(resto[dois + 1]) if dois + 1 < len(resto) and resto[dois + 1].isdigit() else None
        depois = resto[dois + (2 if gv is not None else 1):]
        vis = next(x for x in depois if _TIME.match(x))
        notas = [x for x in depois[:depois.index(vis)]]
        nota = " ".join(notas)
        ht = re.match(r"^\((\d+):(\d+)\)[.,]?\s*", nota)
        texto = nota[ht.end():].strip() if ht else nota.strip()
        out.append({"id": f"{ident}:{ls[i]}", "rodada": rodada, "data": f"{data[3]}-{data[2]}-{data[1]}" if data else None,
                    "hora": hora, "estadio": estadio, "mandante": mandante, "visitante": vis, "gm": gm, "gv": gv,
                    "intervalo": f"{ht[1]}-{ht[2]}" if ht else "", "nota": texto})
    return out


def matriz(arq: str, n: int) -> list[dict]:
    """A n-ésima matriz ({{#invoke:sports results}}, contando de 0) do wikitexto data/coleta/fij-2/wikipedia/<arq>.wiki."""
    t = (DADOS / "wikipedia" / f"{arq}.wiki").read_text(encoding="utf-8")
    blocos = re.split(r"\{\{#invoke:sports results", t, flags=re.I)[1:]
    b = blocos[n].split("\n}}")[0]
    nomes = {m[1]: m[2] for m in re.finditer(r"\|\s*name_(\w+)\s*=\s*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", b)}
    out = []
    for m in re.finditer(r"\|\s*match_(\w+?)_(\w+)\s*=\s*(\d+)\s*[-–]\s*(\d+)\s*(\(WO\))?", b):
        out.append({"id": f"{arq}:{m[1]}-{m[2]}", "mandante": nomes[m[1]], "visitante": nomes[m[2]], "gm": int(m[3]),
                    "gv": int(m[4]), "wo": bool(m[5])})
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in jogos(sys.argv[1]):
        print(x)
