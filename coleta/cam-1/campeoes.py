"""Campeão e vice de cada temporada da liga cambojana pela lista da RSSSF (data/coleta/cam-1/rsssf/cambodchamp.html, a
tabela "Year  Champions  Runners-Up": "2000    Nokorbal Cheat                2-0 Kelia Rith"; o placar entre os dois,
quando o título foi decidido na final do playoff), de 1982 a 2025/26: as 41 edições da contagem de títulos da RSSSF
("Number of Titles (41)"; escopo de 23/12/2026, opção A). Ficam de fora 1965 (a RSSSF põe na lista mas não conta),
"1966-82 not known", os anos sem liga (2001 "not held", 2003 e 2004 "not played"; a Wikipédia dá 2004 ao Naga Corp, mas
a página da RSSSF de 2004 diz que a liga foi cancelada e só houve a CFF Cup) e 2026/27 (em andamento).

Sem o vice na lista: 1982 a 1999 e 2002 (só o campeão: são essas as edições só com o campeão).

Uso como biblioteca: lista() -> [{"temporada": "1982" | "2023/24", "campeao", "co_campeao", "vice": nome de exibição
ou None, "placar": "2-1" ou "", "sem_campeao": "", "nome_campeao", "nome_vice": a grafia da lista}]; para conferir:
python coleta/cam-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_cam import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402

INICIO, FIM = "1982", "2025/26"


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_cam.REGRAS)")
    return c


def _texto() -> str:
    b = (PASTA / "cambodchamp.html").read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:   # latin-1 ("Municipalit\xe9")
        t = b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    t = t[re.search(r"Year\s+Champions\s+Runners-Up", t).start():t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n")[1:]:
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", linha)
        if not m or not (INICIO <= m.group(1) <= FIM) or re.search(r"(?i)not (held|played|known)", m.group(2)):
            continue
        tp, resto = m.group(1), re.sub(r"\s*\[[^\]]*\]\s*$", "", m.group(2))
        # "Nokorbal Cheat                2-0 Kelia Rith", "Phnom Penh Crown          2-0 1-3 Nagaworld",
        # "Naga Corp                         Khemera Keila", "Ministry of Commerce"
        p = re.match(r"^(.*?)(?:\s+((?:\d+-\d+\s*)+)\s*|\s{2,})(\S.*)?$", resto)
        camp, placar, vice = (p.group(1), (p.group(2) or "").strip(), p.group(3)) if p else (resto, "", None)
        saida.append({"temporada": tp, "campeao": _c(camp.strip(), tp), "co_campeao": None,
                      "vice": _c((vice or "").strip(), tp), "placar": placar, "sem_campeao": "",
                      "nome_campeao": camp.strip(), "nome_vice": (vice or "").strip()})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["placar"], "|", x["vice"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
