"""Leitor do calendário da FTF (tps.ftf.pf, aberto sem login) da 2ª divisão de Tahiti (tah-2), nas páginas guardadas em
data/coleta/tah-2/ftf/<temporada>_<competição>.html (baixar_ftf.py).

Cada página traz:
- o "Calendrier": um painel por rodada ("J1 PHASE 1", "J3 RETOUR", "Journée 7"), cada jogo com data (dia/mês, sem o ano),
  estádio, mandante, placar (ou a hora, se não houve resultado) e visitante, mais o número do jogo no site (/games/<n>/);
  "(FORF)" ao lado do nome = o clube não compareceu (W.O.);
- o "Classement": a tabela da FTF (Points, MJ, G, N, P, Bp, Bc, +/-, B = bônus, F = forfaits, Pe = pénalités);
- os "Top Buteurs" (não usados: a tah-copa também os deixou para depois).

A célula do placar não fecha (o </td> falta): o leitor lê por padrão, como o ftf() de coleta/tah-copa/ler.py.

Uso como biblioteca: jogos(arq) -> [dict]; classement(arq) -> [dict]
Uso direto: python coleta/tah-2/ftf.py [arquivo ...] (resumo de cada página)
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "tah-2" / "ftf"


def _lim(x: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x)).replace("\xa0", " ")).strip()


def jogos(arq: Path) -> list[dict]:
    """[{rodada, dia, mes, estadio, m, v, forf_m, forf_v, gm, gv, hora, id}] na ordem da página."""
    t = arq.read_text(encoding="utf-8", errors="ignore")
    t = t[t.find("Calendrier"):] if "Calendrier" in t else t
    out, rodada = [], ""
    for bloco in re.split(r'(?=<div class="panel-heading"><b>)', t):
        if (mh := re.match(r'<div class="panel-heading"><b>(.*?)</b>', bloco)):
            rodada = _lim(mh[1])
        for tr in re.findall(r"(?s)<tr>(.*?)</tr>", bloco):
            m = re.search(r"(?s)<td>\s*(\d{2})/(\d{2})\s*</td>\s*<td>(.*?)</td>\s*<th>(.*?)</th>(.*?)<th>(.*?)</th>", tr)
            if not m:
                continue
            nm, nv = _lim(m[4]), _lim(m[6])
            cel = m[5].replace("&nbsp;", " ")
            mp = re.search(r">\s*(\d+)\s*-\s*(\d+)\s*<", cel) or re.search(r"(?<![\dh])(\d+)\s+-\s+(\d+)(?!\d)", _lim(cel))
            hora = re.search(r"\d{1,2}h\d{2}", cel)
            gid = re.search(r"/games/(\d+)/", cel)
            out.append({"rodada": rodada, "dia": int(m[1]), "mes": int(m[2]), "estadio": _lim(m[3]),
                        "m": re.sub(r"\s*\(FORF\)", "", nm), "v": re.sub(r"\s*\(FORF\)", "", nv),
                        "forf_m": "(FORF)" in nm, "forf_v": "(FORF)" in nv,
                        "gm": int(mp[1]) if mp else None, "gv": int(mp[2]) if mp else None,
                        "hora": hora[0] if hora and not mp else "", "id": gid[1] if gid else ""})
    return out


def classement(arq: Path) -> list[dict]:
    """Tabela "Classement" da página: [{pos, nome, pts, j, v, e, d, gp, gc, bonus, forfaits, penalites}]."""
    t = arq.read_text(encoding="utf-8", errors="ignore")
    i = t.find('id="tab_standings"')
    if i < 0:
        return []
    corpo = t[i:t.find("</table>", i)]
    out = []
    for tr in re.findall(r"(?s)<tr>(.*?)</tr>", corpo):
        cel = [_lim(c) for c in re.findall(r"(?s)<t[dh][^>]*>(.*?)</t[dh]>", tr)]
        if len(cel) < 13 or not cel[0].isdigit():
            continue
        n = [int(x) if re.fullmatch(r"-?\d+", x) else None for x in cel]
        out.append({"pos": n[0], "nome": cel[1], "pts": n[2], "j": n[3], "v": n[4], "e": n[5], "d": n[6], "gp": n[7],
                    "gc": n[8], "bonus": n[10], "forfaits": n[11], "penalites": n[12]})
    return out


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    arqs = [Path(a) for a in sys.argv[1:]] or sorted(PASTA.glob("*.html"))
    for a in arqs:
        js = jogos(a)
        cl = classement(a)
        print(a.name, len(js), "jogos,", sum(1 for j in js if j["gm"] is not None), "com placar,",
              sum(1 for j in js if j["forf_m"] or j["forf_v"]), "W.O.;", len(cl), "linhas no classement")
        for j in js:
            if j["gm"] is None:
                print("   sem placar:", j)


if __name__ == "__main__":
    main()
