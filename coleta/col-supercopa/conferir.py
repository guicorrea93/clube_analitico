"""Confere os 30 jogos do pacote da Superliga de Colombia (col-supercopa, fonte RSSSF) com as fichas das páginas das edições
na Wikipédia em espanhol (data/coleta/col-supercopa/wikipedia/es_<ano>.txt; baixar.py): data, mandante, visitante, placar
e pênaltis. Mostra também o estádio e o público da ficha (o pacote não os tem: a RSSSF não traz).

Dois formatos de página:
- 2012-2017: tabela própria; cabeçalho "!width=50%|{{bandera|..}}<br />{{tc|Clube|apelido}}<br />2 (4)" (dois por jogo)
  e a data na linha "colspan=3...|22 de enero de 2014, 19:00 ...<br />{{tc|Estadio}}, {{tc|Cidade}}";
- 2018-2026: {{Ficha partido de fútbol}} (NOMBRE LOCAL, RESULTADO LOCAL, RESULTADO PENAL(ES) LOCAL, FECHA, LUGAR,
  ASISTENTES).

Uso: python coleta/col-supercopa/conferir.py   (depois do importar.py)
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "col-1"))
from clubes_col import clube  # noqa: E402

WIKI = RAIZ / "data" / "coleta" / "col-supercopa" / "wikipedia"
PACOTE = RAIZ / "data" / "coleta" / "col-supercopa" / "pacote"
MESES = {m: k for k, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
                                       "octubre", "noviembre", "diciembre"], 1)}


def _limpa(s: str) -> str:
    s = re.sub(r"\{\{tc(?: negro)?\|(?:[^}|]*\|)?([^}|]*)\}\}", r"\1", s)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    return s.strip()


def _data(s: str) -> str | None:
    s = _limpa(s)
    if m := re.search(r"\{\{fecha\|(\d{1,2})\|(\d{1,2})\|(\d{4})", s):
        return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    if m := re.search(r"(\d{1,2}) de ([a-z]+)\s+de\s+(\d{4})", s):
        return f"{m.group(3)}-{MESES[m.group(2)]:02d}-{int(m.group(1)):02d}"
    return None


def _formato_a(t: str) -> list[dict]:
    ls = t.split("\n")
    cab = re.compile(r"^!width=50%\|.*\{\{tc\|([^}|]*)(?:\|[^}]*)?\}\}\s*<br\s*/?>\s*(\d+)(?:\s*\((\d+)\))?")
    out = []
    k = 0
    while k < len(ls):
        m1 = cab.match(ls[k])
        m2 = cab.match(ls[k + 1]) if m1 and k + 1 < len(ls) else None
        if m1 and m2:
            data = lugar = publico = None
            for l in ls[k + 2:k + 6]:
                if "colspan=3" in l and (d := _data(l)):
                    data = d
                    partes = re.split(r"<br\s*/?>", l, maxsplit=1)
                    if len(partes) > 1:
                        resto = _limpa(partes[1])
                        lugar = re.split(r"\s+[-—]\s*", resto)[0].strip(" ,") or None
                        if mp := re.search(r"([\d.]+)\s*espectadores", resto):
                            publico = mp.group(1)
                    break
            out.append({"m": m1.group(1), "v": m2.group(1), "gm": int(m1.group(2)), "gv": int(m2.group(2)),
                        "pm": int(m1.group(3)) if m1.group(3) else None, "pv": int(m2.group(3)) if m2.group(3) else None,
                        "data": data, "lugar": lugar, "publico": publico})
            k += 2
        else:
            k += 1
    return out


def _parametros(bloco: str) -> dict[str, str]:
    """Parâmetros do modelo que começa no bloco (até o "}}" que o fecha), separados pelos "|" de nível 0 (os de dentro de
    {{...}} e [[...]] não separam). Serve para a ficha em várias linhas e para a de 2020, toda numa linha."""
    params, atual, nivel, k = [], [], 0, 0
    while k < len(bloco):
        dois = bloco[k:k + 2]
        if dois in ("{{", "[["):
            nivel += 1
            atual.append(dois)
            k += 2
            continue
        if dois in ("}}", "]]"):
            if nivel == 0:
                break
            nivel -= 1
            atual.append(dois)
            k += 2
            continue
        if bloco[k] == "|" and nivel == 0:
            params.append("".join(atual))
            atual = []
        else:
            atual.append(bloco[k])
        k += 1
    params.append("".join(atual))
    out = {}
    for p in params:
        if "=" in p:
            chave, valor = p.split("=", 1)
            out[chave.strip()] = valor.strip()
    return out


def _formato_b(t: str) -> list[dict]:
    out = []
    for bloco in t.split("Ficha partido de fútbol")[1:]:
        ps = _parametros(bloco)

        def campo(nome: str) -> str:
            return ps.get(nome, "")
        pm, pv = campo("RESULTADO PENAL LOCAL"), campo("RESULTADO PENAL VISITA")
        if not pm:   # sem o placar final dos pênaltis: o último da série ("0-1<br>0-2<br>0-3", mandante-visitante)
            serie = re.findall(r"(\d+)-(\d+)", re.sub(r"<!--.*?-->", "", campo("RESULTADO PENALES LOCAL") + " " +
                                                      campo("RESULTADO PENALES VISITA"), flags=re.S))
            if serie:
                pm, pv = max(serie, key=lambda s: int(s[0]) + int(s[1]))
        out.append({"m": _limpa(campo("NOMBRE LOCAL")), "v": _limpa(campo("NOMBRE VISITA")),
                    "gm": int(campo("RESULTADO LOCAL")), "gv": int(campo("RESULTADO VISITA")),
                    "pm": int(pm) if str(pm).strip().isdigit() else None, "pv": int(pv) if str(pv).strip().isdigit() else None,
                    "data": _data(campo("FECHA")), "lugar": _limpa(campo("LUGAR")) or None,
                    "publico": re.sub(r"<ref.*$", "", campo("ASISTENTES"), flags=re.S).strip() or None})
    return out


def jogos_wiki(ano: int) -> list[dict]:
    t = (WIKI / f"es_{ano}.txt").read_text(encoding="utf-8")
    js = _formato_b(t) if "Ficha partido de fútbol" in t else _formato_a(t)
    for j in js:
        j["m"], j["v"] = clube(j["m"], ano) or j["m"], clube(j["v"], ano) or j["v"]
    return js


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    with open(PACOTE / "partidas.csv", encoding="utf-8") as f:
        pac = list(csv.DictReader(f))
    dif = 0
    for ano in range(2012, 2027):
        wj = jogos_wiki(ano)
        pj = [p for p in pac if p["temporada"] == str(ano)]
        if len(wj) != len(pj):
            print(f"{ano}: {len(pj)} jogos no pacote, {len(wj)} na Wikipédia")
            dif += 1
        for p, w in zip(pj, wj):
            num = lambda x: int(x) if x not in ("", None) else None
            a = (p["data"], p["mandante"], p["visitante"], num(p["gols_mandante"]), num(p["gols_visitante"]),
                 num(p["penaltis_mandante"]), num(p["penaltis_visitante"]))
            b = (w["data"], w["m"], w["v"], w["gm"], w["gv"], w["pm"], w["pv"])
            marca = "ok" if a == b else "DIFERE"
            dif += a != b
            print(f"{p['id']} {marca}: pacote {a[0]} {a[1]} {a[3]}-{a[4]} {a[2]}"
                  + (f" ({a[5]}-{a[6]} pen)" if a[5] is not None else "")
                  + ("" if a == b else f" | Wikipédia {b[0]} {b[1]} {b[3]}-{b[4]} {b[2]}"
                     + (f" ({b[5]}-{b[6]} pen)" if b[5] is not None else ""))
                  + f" | {w['lugar'] or '—'}; público {w['publico'] or '—'}")
    print(f"{'tudo confere' if not dif else f'{dif} diferenças'} (30 jogos)")
