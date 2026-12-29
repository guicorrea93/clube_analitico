"""Tabelas de classificação das páginas da Wikipédia em espanhol da ven-2 (data/coleta/ven-2/wikipedia/es_<chave>.txt), para
conferir os jogos dos anos que só a Wikipédia tem. Dois formatos:
- módulo "{{#invoke:Football table|main ...}}": nombre_X, ganados_X, empates_X, perdidos_X, gf_X, gc_X, ajustar_puntos_X e
  orden_equipo (a ordem final);
- tabela wiki com cabeçalho PJ / PG / PE / PP / GF / GC / Pts (o título da coluna às vezes vem num <span title=...>).
A fase sai dos títulos de seção como nos jogos (wikipedia_jogos): "Apertura", "Apertura: Quadrangulares semifinais"; o grupo,
de "Grupo A". Ficam de fora as tabelas de reclassificação, de descenso/promédio, de evolução e de artilheiros.

Uso: tabelas(chave) -> list[rsssf_sul.Tabela] (com .fonte = "wiki-es_<chave>"); python coleta/ven-2/wiki_tabelas.py <chave> ...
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

_FORA = r"(?i)reclasificaci|descenso|promedio|evoluci|goleador|asistencia|p[uú]blico|estad[ií]stica|tabla acumulada|general"
_COL = {"jj": "j", "jg": "v", "je": "e", "jp": "d", "pj": "j", "partidos jugados": "j", "pg": "v", "partidos ganados": "v", "g": "v", "pe": "e", "partidos empatados": "e",
        "e": "e", "pp": "d", "p": "d", "partidos perdidos": "d", "gf": "gp", "goles a favor": "gp", "gc": "gc", "goles en contra": "gc",
        "pts": "pts", "pts.": "pts", "puntos": "pts", "equipo": "nome", "club": "nome", "equipos": "nome",
        "equipos de fútbol": "nome"}   # VEN2-021 (parte 3b): a tabela da "Serie de Ascenso 2015"
# VEN2-005 (parte 3b): páginas em que a "Tabla acumulada" por grupo é a 1ª fase inteira (2016: Apertura + Clausura, 28 jogos,
# 3 grupos de 8; a tabela geral de 24 clubes sai): {chave: título da seção}
ACUMULADA_POR_GRUPO = {"2016": "Tabla acumulada 2016"}


def _fase(tit: dict[int, str]) -> tuple[str, str]:
    return wj.fase_de(tit), wj.grupo_de(tit)


def _int(x: str) -> int | None:
    m = re.search(r"-?\d+", wj._limpa(x).replace("−", "-"))
    return int(m.group(0)) if m else None


def tabelas(chave: str) -> list[Tabela]:
    arq = wj.PASTA / f"es_{chave}.txt"
    ls = arq.read_text(encoding="utf-8").splitlines()
    ano = int(chave[:4])
    pv = 3 if ano >= 1995 else 2
    saida: list[Tabela] = []
    tit: dict[int, str] = {}
    i = 0
    while i < len(ls):
        s = ls[i].strip()
        if m := re.match(r"^(=+)\s*(.*?)\s*=+\s*(<!--.*)?$", s):
            n = len(m.group(1))
            tit = {k: v for k, v in tit.items() if k < n}
            tit[n] = wj._limpa(m.group(2))
            i += 1
            continue
        secao = " / ".join(tit[k] for k in sorted(tit))
        if re.match(r"^\{\{#invoke:\s*Football table", s, re.I):
            ini = i
            campos: dict[str, str] = {}
            prof = s.count("{{") - s.count("}}")
            corpo = [s]
            while prof > 0 and i + 1 < len(ls):
                i += 1
                corpo.append(ls[i])
                prof += ls[i].count("{{") - ls[i].count("}}")
            texto = re.sub(r"<!--.*?-->", "", "\n".join(corpo), flags=re.S)
            for k, v in re.findall(r"\|\s*([\w]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", texto):
                campos[k.strip()] = v.strip()
            ordem = [x.strip() for x in campos.get("orden_equipo", "").split(",") if x.strip()]
            if ordem and not re.search(_FORA, secao):
                fase, grupo = _fase(tit)
                t = Tabela(linha=ini, secao=secao, fase=fase, grupo=grupo)
                for pos, sg in enumerate(ordem, 1):
                    v, e_, d = (_int(campos.get(f"{c}_{sg}", "0")) or 0 for c in ("ganados", "empates", "perdidos"))
                    nome = wj._limpa(campos.get(f"nombre_{sg}", sg))
                    aj = _int(campos.get(f"ajustar_puntos_{sg}", "0")) or 0
                    t.linhas.append({"pos": pos, "nome": nome, "cidade": None, "j": v + e_ + d, "v": v, "e": e_, "d": d,
                                     "gp": _int(campos.get(f"gf_{sg}", "0")) or 0, "gc": _int(campos.get(f"gc_{sg}", "0")) or 0,
                                     "pts": v * pv + e_ + aj, "obs": "", "aj_fonte": aj})   # aj_fonte: o ajustar_puntos (ajustes_sul.py)
                t.fonte = f"wiki-es_{chave}"
                saida.append(t)
            i += 1
            continue
        if s.startswith("{|"):
            ini = i
            prof = 1
            corpo = [ls[i]]
            while prof > 0 and i + 1 < len(ls):
                # ven-2: tabela de layout sem o "|}" (2024: "Ascensos y descensos"): para no próximo título de seção
                if re.match(r"^=+[^=].*=+\s*$", ls[i + 1].strip()):
                    break
                i += 1
                corpo.append(ls[i])
                if ls[i].strip().startswith("{|"):
                    prof += 1
                elif ls[i].strip().startswith("|}"):
                    prof -= 1
            acum = (chave in ACUMULADA_POR_GRUPO and tit.get(2) == ACUMULADA_POR_GRUPO[chave] and
                    re.match(r"Grupo ", tit.get(3, "")) and 4 not in tit)
            if acum:   # VEN2-005: a tabela acumulada de cada grupo é a 1ª fase (fase "", o grupo do título)
                for ini_f, corpo_f in _folhas(corpo, ini):
                    t = _wikitable(corpo_f, ini_f, tit, secao, chave)
                    if t:
                        t.fase, t.grupo = "", wj.grupo_de(tit)
                        saida.append(t)
            elif not re.search(_FORA, secao) and wj.fase_de(tit) != wj.FORA_ESCOPO:
                # ven-2: tabela de layout com a classificação e a matriz de confrontos lado a lado ("{| width=100%"): cada
                # tabela de dentro é lida sozinha (juntas, as linhas da matriz entravam na classificação)
                for ini_f, corpo_f in _folhas(corpo, ini):
                    t = _wikitable(corpo_f, ini_f, tit, secao, chave)
                    if t:
                        saida.append(t)
            i += 1
            continue
        i += 1
    return saida


def _folhas(corpo: list[str], ini: int) -> list[tuple[int, list[str]]]:
    """As tabelas sem outra tabela dentro: [(linha inicial, linhas)]; tabela sem nada dentro é ela mesma."""
    pilha: list[tuple[int, list[str], list[bool]]] = []
    saida = []
    for k, l in enumerate(corpo):
        s = l.strip()
        if s.startswith("{|"):
            if pilha:
                pilha[-1][2][0] = True   # a de fora tem tabela dentro
            pilha.append((ini + k, [l], [False]))
            continue
        if pilha:
            pilha[-1][1].append(l)
        if s.startswith("|}") and pilha:
            i0, ls_, filhos = pilha.pop()
            if not filhos[0]:
                saida.append((i0, ls_))
    return saida


def _wikitable(corpo: list[str], ini: int, tit: dict[int, str], secao: str, chave: str) -> Tabela | None:
    linhas: list[list[str]] = []
    atual: list[str] = []
    for l in corpo[1:]:
        s = l.strip()
        if s.startswith("|-") or s.startswith("|}") or s.startswith("{|"):
            if atual:
                linhas.append(atual)
            atual = []
            continue
        if s.startswith(("|", "!")):
            atual += wj._celulas(s)
    if atual:
        linhas.append(atual)
    cab = None
    for k, cel in enumerate(linhas):
        nomes = []
        for c in cel:
            t_ = re.search(r'title="([^"]+)"', c)
            txt = (t_.group(1) if t_ else wj._limpa(c)).strip().lower()
            if "|" in txt:
                txt = txt.split("|")[-1].strip()
            nomes.append(_COL.get(txt, _COL.get(re.sub(r"[^a-záéíóú. ]", "", txt).strip(), "")))
        if {"j", "pts", "nome"} <= set(nomes) and ("v" in nomes or "gp" in nomes):
            cab = (k, nomes)
            break
    if not cab:
        return None
    fase, grupo = _fase(tit)
    t = Tabela(linha=ini, secao=secao, fase=fase, grupo=grupo)
    for cel in linhas[cab[0] + 1:]:
        if len(cel) < len(cab[1]) - 1:
            continue
        off = len(cel) - len(cab[1])   # célula de posição sem cabeçalho próprio, ou a mais
        r = {}
        for n, campo in enumerate(cab[1]):
            if campo and 0 <= n + max(off, 0) < len(cel):
                r[campo] = cel[n + max(off, 0)]
        if "nome" not in r:
            continue
        nome = wj._limpa(r["nome"])
        vals = {c: _int(r.get(c, "")) for c in ("j", "v", "e", "d", "gp", "gc", "pts")}
        if not nome or vals["j"] is None or vals["pts"] is None:
            continue
        t.linhas.append({"pos": len(t.linhas) + 1, "nome": nome, "cidade": None, **{c: (x or 0) for c, x in vals.items()},
                         "obs": ""})
    t.fonte = f"wiki-es_{chave}"
    return t if len(t.linhas) >= 3 else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for k in sys.argv[1:]:
        for t in tabelas(k):
            print(k, t.linha, repr(t.fase), t.grupo, len(t.linhas), t.linhas[0]["nome"], t.linhas[0]["j"], t.linhas[0]["pts"],
                  "|", t.secao[-60:])
