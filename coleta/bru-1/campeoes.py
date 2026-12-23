"""Campeão de cada edição da liga do Brunei.

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 24 edições): a lista de campeões da RSSSF inteira
(data/coleta/bru-1/rsssf/bruneichamp.html, atualizada em 1/10/2026), de 1984 a 2025/26:
- "Championship Playoff" (1984 a 1993, entre os campeões dos 4 distritos): 1984, 1985/86, 1987, 1988, 1989 e 1993, só
  com o campeão. Rótulos da RSSSF; a Wikipédia ("Brunei Premier League", "National Championship play-off winners") diz
  1985 e 1986 o que a RSSSF chama de 1984 e 1985/86 (decisão (1): o rótulo da RSSSF, o da Wikipédia na observação);
- "B-League" (2002 a 2011): 2002, 2003, 2004, 2005/06, 2007/08, 2009/10 e 2011 (abandonada, sem campeão; decisão (3)).
  A "2011/12 only qualifying competition after formation new FA" fica fora (decisão (2), citada na observação da
  2012/13);
- "Brunei Super League" (2012/13 a 2025/26): 2020 e 2021 abandonadas, sem campeão (decisão (3)); "2022 not held" sem
  edição; a 2026/27, em andamento, fica fora.
Os campeões de 1985/86 ("Brunei Muara") e de 1988 ("Kuala Belait") são clubes próprios (decisão (4); clubes_bru.py).
Vice: o 2º da tabela da RSSSF (importar.py); dos anos do playoff não há vice conhecido.

Uso: lista() -> [{"temporada", "campeao", "vice", "co_campeao", "sem_campeao"}]; python coleta/bru-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_bru import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "bru-1"
# as temporadas sem campeão que entram (a lista diz "abandoned")
ABANDONADAS = {"2011", "2020", "2021"}


def _c(txt: str, tp: str) -> str:
    c = clube(txt.strip(), tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_bru.REGRAS)")
    return c


def podio_wiki() -> dict[str, tuple[str, str, str]]:
    """{temporada: (campeão, vice, 3º)} da tabela "Championship" do artigo "Brunei Super League" da Wikipédia (2012/13
    em diante; as abandonadas, com "colspan", ficam de fora): só para conferir o pódio da tabela da RSSSF."""
    t = (DADOS / "wikipedia" / "en_brunei_super_league.txt").read_text(encoding="utf-8")
    t = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    saida = {}
    for ano, resto in re.findall(r"(?m)^\|\[\[\d{4}(?:–\d{2})? Brunei Super League\|(\d{4}(?:–\d{2})?)\]\]\|\|(.*)$", t):
        cel = [re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c) for c in resto.split("||")]
        cel = [re.sub(r"\s*\(\d+\)\s*$", "", c).strip() for c in cel]
        tp = ano.replace("–", "/")
        if len(cel) == 3 and "colspan" not in resto:
            saida[tp] = tuple(_c(c, tp) for c in cel)
    return saida


def lista() -> list[dict]:
    t = html.unescape(re.sub(r"<[^>]+>", "", (DADOS / "rsssf" / "bruneichamp.html").read_bytes().decode("latin-1")))
    t = t[t.find("Championship Playoff"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*?)\s*(?:\[\*\])?\s*$", linha)
        if not m:
            continue
        tp, txt = m.group(1), m.group(2)
        if tp in ABANDONADAS and txt == "abandoned":
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None,
                          "sem_campeao": "abandonada"})
            continue
        if not txt or re.search(r"(?i)not (played|held)|abandoned|qualifying", txt):
            continue   # "1990-92 not played", "2011/12 only qualifying ...", "2022 not held", "2026/27" (vazia)
        saida.append({"temporada": tp, "campeao": _c(txt, tp), "co_campeao": None, "vice": None, "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["sem_campeao"])
    print(len(xs), Counter(x["campeao"] for x in xs if x["campeao"]).most_common())
