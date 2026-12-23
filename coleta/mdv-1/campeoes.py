"""Campeão de cada edição da liga das Maldivas pela lista da RSSSF (data/coleta/mdv-1/rsssf/maledchamp.html, seção
"Dhivehi (Premier) League Championship"), de 2000 a 2025/26: a Dhivehi League (2000 a 2014) e a Dhivehi Premier League
(2015 em diante), 24 títulos (escopo de 23/12/2026, opção A). "2024-25  not held" (sem campeonato, a briga entre a FAM
e os clubes) e a 2026/27 (em andamento, sem campeão) ficam de fora. A Wikipédia em inglês (artigo "Dhivehi Premier
League") dá a mesma lista, com a RSSSF como fonte.

De 2000 a 2008 a liga era a fase classificatória do playoff nacional ("National Championship", depois President's Cup),
e o campeão nacional desses anos é outro torneio: decisão do Guilherme de 23/12/2026, o campeão da edição é o da liga, e
o vencedor do playoff nacional (a lista "National Championship" da mesma página: "2001    Victory  2-1 Valencia") vai
na observação (nacional(tp)). O playoff entra depois, com a President's Cup, na fase das copas.

Uso como biblioteca: lista() -> [{"temporada": "2000" | "2019/20", "campeao", "co_campeao", "vice", "nome_lista",
"campeao_motivo"}]; nacional(tp) -> (vencedor, placar, vice) do playoff nacional; para conferir:
python coleta/mdv-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mdv import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_mdv.REGRAS)")
    return c


def _texto() -> str:
    t = (PASTA / "maledchamp.html").read_bytes().decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    t = t[t.find("Dhivehi (Premier) League Championship"):]
    t = t[t.find("\nDhivehi League\n"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+([A-Za-z].*?)\s*$", linha)
        if not m or re.search(r"(?i)not held", m.group(2)):
            continue
        tp = m.group(1)
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "nome_lista": m.group(2), "co_campeao": None,
                      "vice": None, "campeao_motivo": ""})
    return saida


def nacional(tp: str) -> tuple[str, str, str] | None:
    """O vencedor do campeonato nacional (playoff) do ano, o placar da final e o vice, pela lista "National
    Championship" da mesma página (1983 a 2005 "Maldives First Division", 2006 em diante "Presidents Cup")."""
    t = _texto()
    t = t[t.find("National Championship"):t.find("Number of Known Titles")]
    for linha in t.split("\n"):
        m = re.match(rf"^{re.escape(tp)}\s+(.+?)(?:\s{{2,}}(bt|drw|[\d-]+(?: [\d-]+)?)\s+(.+?))?\s*(\[.*)?$", linha)
        if m:
            return _c(m.group(1).strip(), tp), (m.group(2) or "") + (" " + m.group(4) if m.group(4) else ""), \
                (_c(m.group(3).strip(), tp) if m.group(3) else "")
    return None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["nome_lista"], "|", nacional(x["temporada"]))
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
