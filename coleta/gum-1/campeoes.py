"""Campeão de cada edição da liga de Guam (Guam Soccer League, hoje G-League Håya Division).

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 35 edições): de 1990 a 2026, a lista oficial inteira da RSSSF
(data/coleta/gum-1/rsssf/guamchamp.html, "Number of (Overall) Championships (34; since 1990)", atualizada em 09/11/2026),
a mesma da Wikipédia: 34 edições com campeão e 2019/20 sem campeão ("abandoned", a covid), uma edição por ano. Ficam de
fora 2020/21 e 2021/22 ("not held") e a 2026/27 (em andamento).

De 1998 a 2006 houve a Spring League e a Fall League; quando os campeões eram diferentes, uma final decidia o título do
ano (1998, 1999 e 2000). A lista dá os dois entre parênteses ("(Spring: Andersen Soccer Club, Fall: Island Cargo)") ou
"won both spring and fall season": guardados em "spring" e "fall". O vice de 1998 e de 1999 é o outro finalista do ano
(VICE): a RSSSF não tem a página e não dá o placar.

Uso: lista() -> [{"temporada", "campeao", "vice", "co_campeao", "sem_campeao", "spring", "fall", "nome_lista",
"nomes_torneios" (as grafias dos campeões da Spring e da Fall)}];
wiki_lista() -> {temporada: campeão} do artigo da liga; python coleta/gum-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_gum import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "gum-1"
# o vice dos anos com a final geral e sem página: o campeão do outro torneio do ano (a lista: "1998 Anderson Soccer
# Club (Spring: Andersen Soccer Club, Fall: Island Cargo)"; "1999 Coors Light Silver Bullets (Spring: Carpet One, ...)")
VICE = {"1998": "Island Cargo", "1999": "Carpet One"}


def _c(txt: str, tp: str) -> str:
    c = clube(re.sub(r"\s*\([^)]*\)\s*$", "", txt.strip()), tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_gum.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "guamchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    bloco = t[t.find("1990 "):t.find("NB: Coors Light")]
    saida = []
    for linha in bloco.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*?)\s*$", linha)
        if not m:
            continue
        tp, resto = m.groups()
        if not resto or re.search(r"(?i)not held", resto):
            continue   # 2020/21 e 2021/22 (não houve); 2026/27 (em andamento, sem campeão na lista)
        sem = bool(re.search(r"(?i)abandoned", resto))
        nome = re.split(r"\s{2,}\(", resto)[0].strip()
        spring = fall = None
        p = re.search(r"\(Spring: ([^,]+), Fall: ([^)]+)\)", resto)
        nomes = []
        if p:
            spring, fall = _c(p.group(1), tp), _c(p.group(2), tp)
            nomes = [(p.group(1).strip(), spring), (p.group(2).strip(), fall)]
        elif "won both" in resto:
            spring = fall = _c(nome.split("/")[0], tp)
        saida.append({"temporada": tp, "campeao": None if sem else _c(nome.split("/")[0], tp), "co_campeao": None,
                      "vice": VICE.get(tp), "sem_campeao": "abandonada" if sem else "", "spring": spring, "fall": fall,
                      "nome_lista": "" if sem else nome, "nomes_torneios": nomes})
    assert len(saida) == 35, len(saida)
    return saida


def wiki_lista() -> dict[str, str]:
    """{temporada: campeão} da lista "Previous champions" do artigo da liga na Wikipédia (en_guam_soccer_league.txt):
    "* 1998 Overall: [[Wild Bill's II|Anderson]]", "* 2007–08: [[Quality Distributors]]"; o "2007 Spring" é a 2007."""
    t = (DADOS / "wikipedia" / "en_guam_soccer_league.txt").read_text(encoding="utf-8")
    t = t[t.find("==Previous champions=="):t.find("==Total championships==")]
    saida = {}
    for m in re.finditer(r"^\* (\d{4}(?:–\d{2})?)(?: Overall| Spring)?:\s*(.+)$", t, flags=re.M):
        tp = m.group(1).replace("–", "/")
        v = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", m.group(2))
        v = re.sub(r"\s*\(.*\)\s*$", "", v).strip()
        if "cancelled" in v or "No season" in v:
            continue
        saida[tp] = v
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    w = wiki_lista()
    for x in xs:
        wc = clube(w[x["temporada"]], x["temporada"]) if x["temporada"] in w else None
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "| spring", x["spring"], "| fall", x["fall"],
              "| Wikipédia:", w.get(x["temporada"]), "" if wc == x["campeao"] else "  <-- DIFERENTE")
    print(len(xs), Counter(x["campeao"] for x in xs if x["campeao"]).most_common())
