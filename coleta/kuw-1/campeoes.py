"""Campeão de cada temporada da liga do Kuwait pela lista da RSSSF (data/coleta/kuw-1/rsssf/kuwchamp.html, de Atsushi
Fujioka, atualizada em 10/07/2026: "1961/62 Al-Arabi", "1999/00 Al-Salmiya"), de 1961/62 a 2025/26 (escopo aprovado
pelo Guilherme em 23/12/2026, opção A: as 64 edições da lista; 2026/27, em andamento, fica de fora). A lista não tem o
vice (vem da tabela ou do mata-mata; importar.py). A lista é igual à da seção "By season" do artigo "Kuwait Premier
League" da Wikipédia em inglês (que cita a RSSSF) e à contagem "Most titles": Al-Kuwait 21, Al-Arabi 17, Al-Qadsia 17,
Kazma 4, Al-Salmiya 4, Al-Jahra 1.

Sem edição: 1990/91 ("no championship due to Gulf War": não houve liga; o ogol tem uma edição vazia). Fica de fora a
liga não oficial de 1953 a 1961, citada na Wikipédia.

Uso como biblioteca: lista() -> [{"temporada": "1961/62", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": motivo ou ""}]; para conferir: python coleta/kuw-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_kuw import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "kuw-1"


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_kuw.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "kuwchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[:t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}/\d{2})\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)no championship", m.group(2)):
            continue
        tp = m.group(1)
        saida.append({"temporada": tp, "campeao": _c(m.group(2).strip(), tp), "co_campeao": None, "vice": None,
                      "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
