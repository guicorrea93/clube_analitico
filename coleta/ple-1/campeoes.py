"""Campeão de cada temporada da liga da Cisjordânia pela lista da RSSSF (data/coleta/ple-1/rsssf/paleschamp.html, de Hans
Schöggl e Karel Stokkermans, atualizada em 12/10/2024), seção "West Bank League": de 1976/77 a 2023/24, as 26 temporadas
do escopo aprovado pelo Guilherme em 23/12/2026 (opção A), 23 com campeão.

- Rótulos: os das páginas das temporadas da RSSSF (decisão do Guilherme: "1984", "1985/86", e não os do ogol, que dá
  "1983/84" e "1984/85" para os mesmos títulos). A lista escreve "2006" e "2007" para as temporadas que as páginas
  chamam de "2005/06" e "2006/07" (RÓTULO): ficam os das páginas.
- Sem campeão (SEM_CAMPEAO): 1986/87 ("abandoned", a Intifada), 2005/06 ("not known (possibly abandoned)") e 2023/24
  ("abandoned", a guerra de outubro de 2023). Decisões do Guilherme: 2005/06 sem campeão, como a RSSSF, com o Markaz
  Tulkarm (que o ogol e a Wikipédia dão como campeão) na observação; 1986/87 e 2023/24 com a tabela do abandono.
- Divergências da Wikipédia (artigo "West Bank Premier League", lista de campeões): ela não tem 1979 nem 1980, conta 1985
  e 1986 como dois títulos do Shabab Al-Khalil e acrescenta 1999 (Shabab Al-Khalil), 2000 (Wadi Al-Nes) e 2006 (Markaz
  Tulkarem), sem fonte. Vale a RSSSF em tudo (decisão do Guilherme): 1979 e 1980 entram, o segundo título de 1986 não
  entra (a RSSSF dá 1986/87 abandonada, com o Markaz Tulkarm na frente) e 1999 e 2000 não entram (o "Palestine
  Championship" desses anos, sem campeão conhecido, fica fora do escopo).
- O vice: a lista não dá; sai da classificação (o 2º da tabela, quando há).

Uso como biblioteca: lista() -> [{"temporada": "1976/77", "campeao", "co_campeao", "vice", "sem_campeao"}]; para
conferir: python coleta/ple-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_ple import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "ple-1"
# o rótulo da lista -> o da página da temporada
ROTULO = {"2006": "2005/06", "2007": "2006/07"}
# as temporadas sem campeão (decisões do Guilherme de 23/12/2026)
SEM_CAMPEAO = {
    "1986/87": "a temporada parou no começo da Intifada; a RSSSF dá \"abandoned\" e os três primeiros no "
               "momento da parada (\"Top Standings (at breakout of Intifada)\"), com o Markaz Tulkarm na frente; a "
               "Wikipédia conta um título de 1986 do Shabab Al-Khalil, que a RSSSF não tem (vale a RSSSF)",
    "2005/06": "a RSSSF dá \"not known (possibly abandoned)\": a página tem 7 rodadas, com jogos de setembro de 2005 a março "
               "de 2006, e a tabela parcial, com o Thaqafi Tulkarm em 1º; o ogol e a Wikipédia dão o Markaz Tulkarm como "
               "campeão, sem fonte (decisão do Guilherme: sem campeão, como a RSSSF)",
    "2023/24": "a liga parou depois de 4 rodadas por causa da guerra de outubro de 2023 (RSSSF: \"league abandoned due to "
               "Israeli invasion and destruction of Gaza Strip\"); o ogol põe um campeão, que não houve",
}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_ple.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "paleschamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("utf-8", errors="replace"))).replace("\r", "")
    i = t.find("West Bank League\n")
    t = t[i:t.find("PFA Cup", i)]
    saida = []
    for linha in t.split("\n")[1:]:
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m:
            continue
        tp = ROTULO.get(m.group(1), m.group(1))
        if tp in SEM_CAMPEAO:
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None,
                          "sem_campeao": SEM_CAMPEAO[tp]})
            continue
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "co_campeao": None, "vice": None,
                      "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["sem_campeao"][:40])
    print(len(xs), Counter(x["campeao"] for x in xs if x["campeao"]).most_common())
