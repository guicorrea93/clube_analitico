"""Tabelas de classificação da página da Wikipédia em espanhol de uma temporada da arg-2 que a RSSSF ainda não traz
(data/coleta/arg-2/wikipedia/es_<chave>.txt; ARG2-013, 2026), para conferir os jogos lidos da mesma página.

Formato: o molde "{{Tabla de posiciones equipo|pos=1|g=19|e=9|p=8|gf=53|gc=33|eq=[[...|Godoy Cruz]]}}" (g/e/p = vitórias,
empates, derrotas; "ajuste"/"pts" quando a página corrige os pontos), sob "== Zona A ==" / "== Zona B ==" (o grupo). Só as
tabelas de zona entram (as "Tablas de ordenamiento" do reducido não são classificação).

Uso: tabelas(chave) -> list[rsssf_sul.Tabela]; python coleta/arg-2/wiki_tabelas.py <chave> ...
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
from rsssf_sul import Tabela  # noqa: E402
import wikipedia_jogos as wj  # noqa: E402

_MOLDE = re.compile(r"^\{\{\s*Tabla de posiciones equipo\s*\|(.*)\}\}\s*$", re.I)


def _campos(txt: str) -> dict[str, str]:
    """Campos do molde, sem quebrar nos "|" de dentro dos links ("eq=[[Club ...|Godoy Cruz]]")."""
    partes, nivel, atual = [], 0, ""
    for ch in txt:
        if ch == "[":
            nivel += 1
        elif ch == "]":
            nivel -= 1
        if ch == "|" and nivel == 0:
            partes.append(atual)
            atual = ""
        else:
            atual += ch
    partes.append(atual)
    return {k.strip().lower(): v.strip() for k, _, v in (p.partition("=") for p in partes) if k.strip()}


def tabelas(chave: str) -> list[Tabela]:
    ls = (wj.PASTA / f"es_{chave}.txt").read_text(encoding="utf-8").splitlines()
    saida: list[Tabela] = []
    grupo, atual = "", None
    cores: dict[int, str] = {}   # linha da tabela -> cor da célula ("#fcc")
    legenda = False
    for i, l in enumerate(ls):
        s = l.strip()
        if m := re.match(r"^==\s*([^=].*?)\s*==\s*$", s):   # título de nível 2: a zona (ou outra seção, que fecha a zona)
            mz = re.fullmatch(r"Zona\s+([A-Z])", m.group(1).strip(), re.I)
            grupo = mz.group(1).upper() if mz else ""
            atual, legenda = None, False
            continue
        # legenda das cores no fim da tabela ("|color3=#fcc|texto3=Descendieron a la ..."): quem caiu ganha a nota "descendió"
        if atual is not None and re.match(r"^\{\{\s*Tabla de posiciones fin", s, re.I):
            legenda = True
        if legenda and atual is not None:
            for cor, txt in re.findall(r"\|\s*color\d+\s*=\s*([^|]+?)\s*\|\s*texto\d+\s*=\s*([^\n]*)", s):
                if re.search(r"descend", txt, re.I):
                    for k, r in enumerate(atual.linhas):
                        if cores.get(k, "").lower() == cor.lower():
                            r["obs"] = f"descendió ({wj._limpa(txt)})"
            if s.startswith("}}") or s.endswith("}}"):
                atual, legenda, cores = None, False, {}
            continue
        mt = _MOLDE.match(s)
        if not mt or not grupo:
            continue
        c = _campos(mt.group(1))
        if atual is None:
            atual = Tabela(linha=i, secao=f"Zona {grupo}", fase="", grupo=grupo)
            saida.append(atual)
            cores = {}
        v, e, d = (int(c.get(k) or 0) for k in ("g", "e", "p"))
        pts = int(c["pts"]) if (c.get("pts") or "").lstrip("-").isdigit() else 3 * v + e + int(c.get("ajuste") or 0)
        if c.get("color"):
            cores[len(atual.linhas)] = c["color"]
        atual.linhas.append({"pos": int(c["pos"]) if c.get("pos", "").isdigit() else None, "nome": wj._limpa(c.get("eq", "")),
                             "cidade": None, "j": v + e + d, "v": v, "e": e, "d": d, "gp": int(c.get("gf") or 0),
                             "gc": int(c.get("gc") or 0), "pts": pts, "obs": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        for t in tabelas(a):
            print(a, t.secao, len(t.linhas), "clubes;", t.linhas[0])
