"""Leitor da plataforma de resultados Comet das federações da Oceania hospedada no site da federação de Fiji
(https://www.fijifootball.com.fj/competition-list/<competição>/): a Samoa Americana (FFAS) de 2021 a 2025 e Tonga (TFA) de
2022 a 2026 (revisão de 23/12/2026, ASA1-002 e TGA1-002). A página tem a aba "Fixtures and Results" com cada jogo numa
linha <tr>: "Match N" (às vezes sem o número), a data, os dois times, o placar ("4 : 1"; vazio se não houve) e o link do
jogo, cujo número final identifica o jogo (a página repete os jogos em mais de uma aba). "Match Day N" antes das linhas dá
a rodada.

Uso: jogos(arquivo_html) -> [dict(id, rodada, numero, data, estadio, mandante, visitante, gm, gv, intervalo, nota)]
(nota "WBD" = won by default: vitória por W.O., com o 0 : 0 no placar)
     python coleta/comum-oceania/plataforma_comet.py <arquivo_html>
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

_LINHA = re.compile(r'<span class="match-number">Match\s*(\d*)\s*</span>\s*<span class="date">(\d\d)\.(\d\d)\.(\d{4})\.</span>'
                    r'.*?<span class="stadium">(.*?)</span>.*?<span class="team1">(.*?)</span>.*?<td class="result">(.*?)</td>'
                    r'.*?<span class="team2">(.*?)</span>.*?<a href="([^"]*?-(\d+))"', re.S)
_RODADA = re.compile(r"<th[^>]*>\s*Match Day (\d+)\s*</th>")


def _txt(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def jogos(arq: Path) -> list[dict]:
    t = Path(arq).read_text(encoding="utf-8", errors="replace")
    t = t[:m.start()] if (m := re.search(r'<div id="table-', t)) else t   # só a aba dos jogos (a tabela vem depois)
    rodadas = [(m.start(), int(m.group(1))) for m in _RODADA.finditer(t)]
    out, vistos = [], set()
    for m in _LINHA.finditer(t):
        ident = m.group(10)
        if ident in vistos:
            continue
        vistos.add(ident)
        res = m.group(7)
        nota = _txt(mn.group(1)) if (mn := re.search(r'<span class="score-penalty">(.*?)</span>', res, re.S)) else ""
        mp = re.match(r"\s*(\d+)\s*:\s*(\d+)", _txt(re.sub(r'<span class="score-penalty">.*?</span>', "", res, flags=re.S)))
        gm, gv = (mp.group(1), mp.group(2)) if mp else ("", "")
        rod = next((r for p, r in reversed(rodadas) if p < m.start()), None)
        out.append({"id": ident, "rodada": rod, "numero": int(m.group(1)) if m.group(1) else None,
                    "data": f"{m.group(4)}-{m.group(3)}-{m.group(2)}", "estadio": _txt(m.group(5)),
                    "mandante": _txt(m.group(6)), "visitante": _txt(m.group(8)),
                    "gm": int(gm) if gm else None, "gv": int(gv) if gv else None,
                    # o que vem depois do placar: o intervalo "(3:1)" e um texto ("Score", "WBD GAME" = vitória por W.O.)
                    "intervalo": (mi.group(1) + "-" + mi.group(2)) if (mi := re.match(r"\((\d+):(\d+)\)", nota)) else "",
                    "nota": re.sub(r"^\(\d+:\d+\)\s*", "", nota).strip()})
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    js = jogos(Path(sys.argv[1]))
    for j in js:
        print(j["rodada"], j["numero"], j["data"], j["mandante"], j["gm"], j["gv"], j["visitante"], "|", j["estadio"], j["id"])
    print(len(js), "jogos;", sum(1 for j in js if j["gm"] is not None), "com placar")
