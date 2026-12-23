"""Conferência das duas copas da liga boliviana (bol-copa-liga e bol-torneo-play-off) contra a 2ª fonte; o importador
comum das copas não confere as tabelas publicadas nem compara fontes.

1. tabelas finais dos grupos (tabelas_publicadas.csv, RSSSF) e as da Wikipédia em espanhol ({{#invoke:Football table}})
   x os jogos da fase de grupos do pacote (todos os jogos de cada clube na fase, os do grupo e os contra clubes de outros
   grupos): J V E D GP GC P;
2. bol-copa-liga 2023 e 2025: os jogos do pacote (RSSSF) x os da Wikipédia em espanhol (wiki_copa.py): placar, mando, data e
   pênaltis, pelo par de clubes na mesma fase;
3. bol-copa-liga 2026: os jogos do pacote (Wikipédia) x os que a página atual da RSSSF tem (10 de grupo e os 14 do
   mata-mata) e a coluna "Serie" da Wikipédia x o grupo do pacote;
4. bol-torneo-play-off 2010: os jogos do pacote (RSSSF) x os da Wikipédia ("Torneo de Invierno 2010 (Bolivia)": os
   {{Partidos}} e o cabeçalho dos 3 jogos da final).

Uso: python coleta/bol-copa-liga/conferir.py   (só lê; não grava nada)
"""
from __future__ import annotations

import csv
import importlib.util
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
_spec = importlib.util.spec_from_file_location("copas_bol", AQUI / "copas_bol.py")
cb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cb)
import rsssf_sul  # noqa: E402  (o caminho vem do copas_bol)
import wiki_copa  # noqa: E402


def _csv(slug: str, nome: str) -> list[dict]:
    with open(RAIZ / "data" / "coleta" / slug / "pacote" / nome, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def tabelas(slug: str) -> int:
    P, T = _csv(slug, "partidas.csv"), _csv(slug, "tabelas_publicadas.csv")
    dif = 0
    for temp in sorted({t["temporada"] for t in T}):
        conta: dict[str, list[int]] = defaultdict(lambda: [0] * 7)
        for p in P:
            if p["temporada"] != temp or p["fase"] != cb.GRU:
                continue
            gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
            for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
                r = conta[c]
                r[0] += 1
                r[1 + (0 if a > b else 1 if a == b else 2)] += 1
                r[4] += a
                r[5] += b
                r[6] += 3 if a > b else 1 if a == b else 0
        linhas = [t for t in T if t["temporada"] == temp]
        for t in linhas:
            pub = [int(t[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")]
            if pub != conta[t["clube"]]:
                dif += 1
                print(f"  {slug} {temp} grupo {t['grupo']} {t['clube']}: tabela {pub}, jogos {conta[t['clube']]}")
        fora = set(conta) - {t["clube"] for t in linhas}
        print(f"  {slug} {temp}: {len(linhas)} linhas de tabela conferidas, {dif} divergentes"
              + (f"; clubes sem linha na tabela: {sorted(fora)}" if fora else ""))
    return dif


def _chave(fase: str, m: str, v: str) -> tuple:
    return fase, m, v


def compara(rotulo: str, a: list[dict], b: list[dict], nome_a: str, nome_b: str, parcial: bool = False) -> None:
    """a, b: [{fase, m, v, gm, gv, data, pm, pv, id}]; casa pela fase e pelo par mandante x visitante (o mesmo par pode
    jogar duas vezes na fase: casa na ordem das datas). parcial: `b` só tem parte dos jogos (não lista os de `a` sem par)."""
    ia: dict[tuple, list] = defaultdict(list)
    for x in sorted(a, key=lambda x: x["data"] or ""):
        ia[_chave(x["fase"], x["m"], x["v"])].append(x)
    sem, difs = [], []
    for y in sorted(b, key=lambda x: x["data"] or ""):
        k = _chave(y["fase"], y["m"], y["v"])
        if not ia.get(k):
            inv = ia.get(_chave(y["fase"], y["v"], y["m"]))
            sem.append(f"{y['id']} {y['fase']} {y['m']} {y['gm']}-{y['gv']} {y['v']} {y['data']}"
                       + (" (mando invertido no outro)" if inv else ""))
            continue
        x = ia[k].pop(0)
        for campo in ("gm", "gv", "data", "pm", "pv"):
            if x[campo] != y[campo]:
                difs.append(f"{x['id']} x {y['id']} {x['fase']} {x['m']} x {x['v']}: {campo} {nome_a} {x[campo]} / "
                            f"{nome_b} {y[campo]}")
    resto = [x for xs in ia.values() for x in xs]
    print(f"  {rotulo}: {len(a)} jogos ({nome_a}) x {len(b)} ({nome_b}); {len(b) - len(sem)} casados, "
          f"{len(difs)} diferenças, {len(sem)} do {nome_b} sem par, {len(resto)} do {nome_a} sem par")
    for s in difs + [f"sem par no {nome_a}: {s}" for s in sem] + \
            [f"sem par no {nome_b}: {x['id']} {x['fase']} {x['m']} {x['gm']}-{x['gv']} {x['v']} {x['data']}"
             for x in ([] if parcial else resto)]:
        print("    -", s)


def _do_pacote(slug: str, temp: str) -> list[dict]:
    i = lambda s: int(s) if s not in ("", None) else None
    return [{"fase": p["fase"], "m": p["mandante"], "v": p["visitante"], "gm": i(p["gols_mandante"]), "gv": i(p["gols_visitante"]),
             "data": p["data"] or None, "pm": i(p["penaltis_mandante"]), "pv": i(p["penaltis_visitante"]), "id": p["id"],
             "grupo": p["grupo"]}
            for p in _csv(slug, "partidas.csv") if p["temporada"] == temp]


def _de_jogos(js: list, ano: int) -> list[dict]:
    return [{"fase": j.fase, "m": cb.clube(j.mandante, ano), "v": cb.clube(j.visitante, ano), "gm": j.gm, "gv": j.gv,
             "data": j.data, "pm": j.pen_m, "pv": j.pen_v, "id": j.texto, "serie": getattr(j, "serie_wiki", None)}
            for j in js]


def copa_wiki(ano: int) -> None:
    w = _de_jogos(wiki_copa.jogos(ano), ano)
    assert all(x["m"] and x["v"] for x in w), [x for x in w if not (x["m"] and x["v"])]
    compara(f"bol-copa-liga {ano}", _do_pacote("bol-copa-liga", str(ano)), w, "pacote (RSSSF)", "Wikipédia")


def copa_2026_rsssf() -> None:
    ls = list(cb.linhas("bol2026"))
    ini = cb._linha("bol2026", "Group Stage", depois=cb._linha("bol2026", "Copa Paceña", depois=300))
    fim = len(ls)
    js, _ = rsssf_sul.ler([""] * ini + ls[ini:fim], 2026, 2026, fases=cb._F_COPA, por_mes=False, data_por_fase=True)
    for j in js:
        j.fase = j.fase or cb.GRU
        j.texto = f"rsssf:bol2026:{j.linha}"
    r = _de_jogos(js, 2026)
    pac = _do_pacote("bol-copa-liga", "2026")
    compara("bol-copa-liga 2026", pac, r, "pacote (Wikipédia)", "RSSSF atual", parcial=True)
    # coluna Serie da Wikipédia x grupo do pacote (pelo id da linha)
    w = {x["id"].replace("wiki-", "wikipedia:"): x for x in _de_jogos(wiki_copa.jogos(2026), 2026)}
    fonte = {p["id"]: p["fonte_id"] for p in _csv("bol-copa-liga", "partidas.csv") if p["temporada"] == "2026"}
    ruins = [(p["id"], p["m"], p["v"], p["grupo"], w[fonte[p["id"]]]["serie"]) for p in pac
             if p["fase"] == cb.GRU and w[fonte[p["id"]]]["serie"] and w[fonte[p["id"]]]["serie"] != (p["grupo"] or None)]
    n = sum(1 for p in pac if p["fase"] == cb.GRU and w[fonte[p["id"]]]["serie"])
    print(f"  bol-copa-liga 2026: coluna Serie da Wikipédia em {n} jogos; {len(ruins)} com grupo diferente do pacote")
    for x in ruins:
        print("    -", x)


def tabelas_wiki(ano: int) -> None:
    """Tabelas dos grupos da Wikipédia ({{#invoke:Football table}}: ganados_X, empates_X, perdidos_X, gf_X, gc_X) x os
    jogos da fase de grupos do pacote."""
    t = (wiki_copa.PASTA / f"es_{ano}.txt").read_text(encoding="utf-8")
    ini = t.index("== Series ==")
    t = t[ini:t.index("\n== ", ini + 5)]
    nomes = {k: cb.clube(wiki_copa._limpa(v), ano) for k, v in re.findall(r"\|\s*nombre_(\w+)\s*=\s*(.+)", t)}
    conta: dict[str, list[int]] = defaultdict(lambda: [0] * 5)
    for p in _do_pacote("bol-copa-liga", str(ano)):
        if p["fase"] != cb.GRU:
            continue
        for c, a, b in ((p["m"], p["gm"], p["gv"]), (p["v"], p["gv"], p["gm"])):
            conta[c][0 if a > b else 1 if a == b else 2] += 1
            conta[c][3] += a
            conta[c][4] += b
    difs = []
    for k, c in nomes.items():
        w = [int(re.search(rf"\|\s*{campo}_{k}\s*=\s*(\d+)", t).group(1)) for campo in ("ganados", "empates", "perdidos", "gf", "gc")]
        if w != conta[c]:
            difs.append(f"{c}: Wikipédia {w}, jogos {conta[c]}")
    print(f"  bol-copa-liga {ano}: {len(nomes)} linhas das tabelas da Wikipédia (V E D GP GC) conferidas, {len(difs)} divergentes")
    for d in difs:
        print("    -", d)


_MESES = wiki_copa.MESES


def po_2010_wiki() -> None:
    t = (RAIZ / "data" / "coleta" / "bol-torneo-play-off" / "wikipedia" / "es_2010.txt").read_text(encoding="utf-8")
    fase_de = {"Llave": cb.PRI, "Cuartos de final": cb.QUA_P, "Semifinales": cb.SEM, "Final": cb.FIN}
    w, fase = [], None
    # os 3 jogos da final: o cabeçalho com os dois clubes e o placar ("1 (6)": com os pênaltis) e a linha da data
    for m in re.finditer(r"^== ?([^=].*?) ?==\s*$|\{\{Partidos\s*\n(.*?)\}\}|^!width=50%\|.*?\{\{tc\|[^|}]*\|([^}]*)\}\}<br />(\d+)"
                         r"(?: \((?P<pm>\d+)\))?\s*\n!width=50%\|.*?\{\{tc\|[^|}]*\|([^}]*)\}\}<br />(\d+)(?: \((?P<pv>\d+)\))?\s*\n"
                         r".*?\n\|colspan=2\|(\d{1,2}) de (\w+) de 2010", t, re.M | re.S):
        if m.group(1) is not None:
            fase = next((f for k, f in fase_de.items() if m.group(1).startswith(k)), None)
            continue
        if fase is None:
            continue
        if m.group(2) is not None:
            b = m.group(2)
            campo = lambda c: (re.search(rf"^\|{c}\s*=\s*(.*)$", b, re.M) or [None, ""])[1]
            res = re.match(r"\s*(\d+):(\d+)", wiki_copa._limpa(campo("resultado")))
            d = re.search(r"(\d{1,2}) de (\w+) de 2010", campo("fecha"))
            w.append({"fase": fase, "m": cb.clube(wiki_copa._limpa(campo("local")), 2010),
                      "v": cb.clube(wiki_copa._limpa(campo("visita")), 2010), "gm": int(res.group(1)), "gv": int(res.group(2)),
                      "data": f"2010-{_MESES[d.group(2).lower()]:02d}-{int(d.group(1)):02d}" if d else None,
                      "pm": None, "pv": None, "id": f"wiki-es_2010:{t[:m.start()].count(chr(10)) + 1}"})
        else:
            w.append({"fase": fase, "m": cb.clube(m.group(3), 2010), "v": cb.clube(m.group(6), 2010), "gm": int(m.group(4)),
                      "gv": int(m.group(7)), "data": f"2010-{_MESES[m.group(10).lower()]:02d}-{int(m.group(9)):02d}",
                      "pm": int(m.group("pm")) if m.group("pm") else None, "pv": int(m.group("pv")) if m.group("pv") else None,
                      "id": f"wiki-es_2010:{t[:m.start()].count(chr(10)) + 1}"})
    assert all(x["m"] and x["v"] for x in w), [x for x in w if not (x["m"] and x["v"])]
    # os {{Partidos}} não trazem os pênaltis (só o "suceso" em texto): pênaltis conferidos só nos jogos da final
    pac = [dict(p, pm=None, pv=None) if p["fase"] != cb.FIN else p for p in _do_pacote("bol-torneo-play-off", "2010")]
    compara("bol-torneo-play-off 2010", pac, w, "pacote (RSSSF)", "Wikipédia")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("1. tabelas publicadas (RSSSF) e tabelas da Wikipédia x jogos")
    tabelas("bol-copa-liga")
    for a in (2023, 2025, 2026):
        tabelas_wiki(a)
    print("2. RSSSF x Wikipédia (2023, 2025)")
    copa_wiki(2023)
    copa_wiki(2025)
    print("3. 2026: Wikipédia x RSSSF atual")
    copa_2026_rsssf()
    print("4. Torneo de Invierno 2010: RSSSF x Wikipédia")
    po_2010_wiki()
