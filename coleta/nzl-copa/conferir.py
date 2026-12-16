"""Confere a final e as semifinais (as finais das ilhas, até 1969) de cada edição com as outras fontes:
- Ultimate NZ Soccer: todas as finais (com os jogos repetidos) e as finais das ilhas Norte e Sul;
- RSSSF: a lista de finais (nzcuphist.html).
Compara os clubes e o placar (do vencedor primeiro). Devolve as divergências, para explicacoes.py.

Uso como biblioteca: conferir(ano, jogos) -> [texto]; uso direto: python coleta/nzl-copa/conferir.py [ano_inicial ano_final]
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402
import unzs  # noqa: E402
from clubes_copa import clube  # noqa: E402

RSSSF = AQUI.parent.parent / "data" / "coleta" / "nzl-copa" / "rsssf"


@lru_cache(maxsize=None)
def finais_rsssf() -> dict[int, list[tuple[str, str, int, int, str]]]:
    """{ano: [(clube 1, clube 2, gols 1, gols 2, nota)]} da lista de finais (os jogos repetidos e as idas e voltas na linha
    de baixo, sem o ano)."""
    out: dict[int, list] = {}
    ano = None
    for l in rsssf_oce.texto(RSSSF / "nzcuphist.html"):
        m = re.match(r"^(\d{4}|replay|2nd replay|\s{6,})\s+(\S.*?)?\s{2,}(\d+)-(\d+)\s{2,}(\S.*?)?(?:\s{2,}(.*))?$", l)
        if not m:
            continue
        if m.group(1).isdigit():
            ano = int(m.group(1))
        if ano is None:
            continue
        a, b = (m.group(2) or "").strip(), (m.group(5) or "").strip()
        if not a and out.get(ano):   # "replay   1-1": os mesmos clubes da final
            a, b = out[ano][0][0], out[ano][0][1]
        out.setdefault(ano, []).append((a, b, int(m.group(3)), int(m.group(4)), (m.group(6) or "").strip()))
    return out


def _par(a: str, b: str, ano: int) -> tuple[str | None, str | None]:
    return clube(a, ano, auto=True), clube(b, ano, auto=True)


def _tem(jogos, x, y, gx, gy) -> bool:
    """Há jogo entre x e y com o placar gx-gy (x com gx gols), em qualquer mando."""
    for j in jogos:
        if (j.mandante, j.visitante, j.gm, j.gv) == (x, y, gx, gy) or (j.mandante, j.visitante, j.gm, j.gv) == (y, x, gy, gx):
            return True
    return False


def conferir(ano: int, jogos) -> list[str]:
    difs = []
    fin = [j for j in jogos if j.fase == "Final"]
    sf = [j for j in jogos if j.fase == "Semifinal"]
    for f in unzs.finais().get(ano, []):
        if re.search(r"[@#]", f["placar"]):
            continue   # o agregado da final de ida e volta (1986-1988): os dois jogos vêm da RSSSF e da Wikipédia
        # com a província ("Thistle (Auckland)", "Technical (Waikato)"): desfaz os nomes genéricos
        v = clube(f"{f['vencedor']} ({f['prov_v']})", ano) or clube(f["vencedor"], ano, auto=True)
        vi = clube(f"{f['vice']} ({f['prov_vice']})", ano) or clube(f["vice"], ano, auto=True)
        if None in (v, vi):
            difs.append(f"UNZS final: nome sem clube ({f['vencedor']} / {f['vice']})")
        elif f["gm"] is not None and not _tem(fin, v, vi, f["gm"], f["gv"]):
            difs.append(f"UNZS final {f['rotulo']}: {v} {f['placar']} {vi}; nossa final: "
                        + "; ".join(f"{j.mandante} {j.gm}-{j.gv} {j.visitante}" for j in fin))
    for a, b, ga, gb, nota in finais_rsssf().get(ano, []):
        x, y = _par(a, b, ano)
        if None in (x, y):
            difs.append(f"RSSSF final: nome sem clube ({a} / {b})")
        elif not _tem(fin, x, y, ga, gb):
            difs.append(f"RSSSF final: {x} {ga}-{gb} {y}; nossa final: "
                        + "; ".join(f"{j.mandante} {j.gm}-{j.gv} {j.visitante}" for j in fin))
    for ilha, x in unzs.finais_ilhas().get(ano, {}).items():
        if x["placar"].lower() == "bye":
            v = clube(x["vencedor"], ano)
            if any(v in (j.mandante, j.visitante) for j in sf):
                difs.append(f"UNZS final da ilha {ilha}: {v} sem jogo (bye), mas nós temos semifinal dele")
            continue
        v, p = _par(x["vencedor"], x["perdedor"], ano)
        if None in (v, p):
            difs.append(f"UNZS final da ilha {ilha}: nome sem clube ({x['vencedor']} / {x['perdedor']})")
            continue
        por_wo = "*" in x["placar"] and "corner" not in x["nota"].lower() or "default" in x["nota"].lower()
        if not _tem(sf, v, p, x["gm"], x["gv"]) and not (por_wo and any({v, p} == {j.mandante, j.visitante} and j.especial
                                                                        for j in sf)):
            difs.append(f"UNZS final da ilha {ilha}: {v} {x['placar']} {p} ({x['nota']}); nossa semifinal: "
                        + "; ".join(f"{j.mandante} {j.gm}-{j.gv} {j.visitante}" for j in sf))
    return difs


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    from ler import ler
    a0, a1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1923, 1964)
    from edicoes import SEM_EDICAO
    for a in (x for x in range(a0, a1 + 1) if x not in SEM_EDICAO):
        js, falta = ler(a)
        if not js:
            continue
        difs = conferir(a, js)
        if difs or falta:
            print(a, *difs, *(["SEM CLUBE " + str(falta)] if falta else []), sep="\n   ")


if __name__ == "__main__":
    main()
