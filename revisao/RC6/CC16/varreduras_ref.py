"""RC6 / CC16 (copiado do CC15): varreduras simples, pacote atual x a66277554 (NOVO = não havia em a66277554).

Uso: python -I revisao/RC6/CC16/varreduras_ref.py <slugs>  (da raiz do projeto)
Saída: revisao/RC6/CC16/varreduras_ref_saida.txt
Só leitura: lê o pacote atual do disco e o de a66277554 (reconferência de 25/12) com `git show`.
"""
import csv
import io
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

RAIZ = os.getcwd()
REF = "a66277554"
COMPS = sys.argv[1:] or ["grn-1", "dma-1"]
SAIDA = os.path.join(RAIZ, "revisao", "RC6", "CC16", "varreduras_ref_saida.txt")


def ler_atual(slug, arq):
    p = os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq + ".csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ler_ref(slug, arq):
    r = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/{arq}.csv"],
                       capture_output=True, cwd=RAIZ)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def resumo(slug, ler):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes")}
    part = ler(slug, "partidas")
    cls = ler(slug, "classificacao_final")
    clubes = {c["clube"] for c in ler(slug, "clubes")}
    por = defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora": 0, "clubes": set()})
    for p in part:
        d = por[p["temporada"]]
        d["jogos"] += 1
        try:
            d["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        d["clubes"].update([p["mandante"], p["visitante"]])
        if not p["data"]:
            d["sem_data"] += 1
        else:
            e = ed.get(p["temporada"])
            if e:
                a = int(p["data"][:4])
                if a < int(e["ano_inicio"]) or a > int(e["ano_fim"]):
                    d["fora"] += 1
    pos = defaultdict(dict)
    ncls = Counter()
    rebx = defaultdict(list)
    cset = defaultdict(set)
    for c in cls:
        ncls[c["temporada"]] += 1
        cset[c["temporada"]].add(c["clube"])
        if c["situacao"] == "rebaixado":
            rebx[c["temporada"]].append(c["clube"])
        pos[c["temporada"]].setdefault(c["posicao"], c["clube"])
    out = {}
    for t in set(ed) | set(por) | set(ncls):
        e = ed.get(t, {})
        d = por.get(t, {"jogos": 0, "gols": 0, "sem_data": 0, "fora": 0, "clubes": set()})
        out[t] = {
            "campeao": e.get("campeao", ""), "vice": e.get("vice", ""),
            "p1": pos[t].get("1", ""), "p2": pos[t].get("2", ""), "p3": pos[t].get("3", ""),
            "jogos": d["jogos"], "gols": d["gols"], "ncls": ncls[t],
            "sem_data": d["sem_data"], "fora": d["fora"], "num_clubes": e.get("num_clubes", ""),
            "rebaixados": "|".join(sorted(rebx[t])), "cls_clubes": cset[t],
        }
    return out, clubes


def varreduras(slug, ler=None):
    ler = ler or ler_atual
    part = ler(slug, "partidas")
    ed = {e["temporada"]: e for e in ler(slug, "edicoes")}
    cls = ler(slug, "classificacao_final")
    clubes = ler(slug, "clubes")
    msgs = []
    vistos = Counter()
    dia = defaultdict(list)
    for p in part:
        if p["mandante"] == p["visitante"]:
            msgs.append(f"  clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']} ({p['fonte_id']})")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))
            vistos[k] += 1
            dia[(p["temporada"], p["data"], p["mandante"])].append(p)
            dia[(p["temporada"], p["data"], p["visitante"])].append(p)
            if p["data"].startswith("0000"):
                msgs.append(f"  ano 0000: {p['temporada']} {p['fonte_id']}")
    rep = [k for k, n in vistos.items() if n > 1]
    for t, d, par in sorted(rep, key=lambda x: (x[0], x[1])):
        msgs.append(f"  jogo repetido (mesmo dia, mesmos clubes): {t} {d} {' x '.join(sorted(par))}")
    dois = [(k, v) for k, v in dia.items() if len(v) > 1]
    por_ed = Counter(k[0] for k, v in dois)
    msgs.append(f"  clube com 2+ jogos no mesmo dia: {len(dois)} casos em {len(por_ed)} edições: "
                + ", ".join(f"{t} ({n})" for t, n in sorted(por_ed.items())))
    for t, e in ed.items():
        if e.get("vice") and not e.get("campeao"):
            msgs.append(f"  vice sem campeão (D-31): {t} vice {e['vice']}")
    for c in cls:
        if c["situacao"] == "vice" and not ed.get(c["temporada"], {}).get("campeao"):
            msgs.append(f"  classificação com 'vice' em edição sem campeão: {c['temporada']} {c['clube']}")
    ruins = re.compile(r"[�Ãâ]|^\d+$")
    for c in clubes:
        if ruins.search(c["clube"]):
            msgs.append(f"  nome suspeito: {c['clube']!r}")
    for c in cls:
        if ruins.search(c["clube"]):
            msgs.append(f"  nome suspeito na classificação: {c['temporada']} {c['clube']!r}")
    return msgs


def main():
    linhas = []
    for slug in COMPS:
        a, ca = resumo(slug, ler_atual)
        r, cr = resumo(slug, ler_ref)
        linhas.append(f"===== {slug}: edições {len(r)} -> {len(a)}; clubes {len(cr)} -> {len(ca)}")
        tot = lambda d, k: sum(v[k] for v in d.values())
        for k in ("jogos", "gols", "sem_data", "fora", "ncls"):
            linhas.append(f"  total {k}: {tot(r, k)} -> {tot(a, k)}")
        for c in sorted(cr - ca):
            linhas.append(f"  clube SUMIU: {c}")
        for c in sorted(ca - cr):
            linhas.append(f"  clube NOVO: {c}")
        for t in sorted(set(a) | set(r)):
            x, y = r.get(t), a.get(t)
            if x is None:
                linhas.append(f"  {t}: edição NOVA {y}")
                continue
            if y is None:
                linhas.append(f"  {t}: edição SUMIU")
                continue
            dif = [f"{k}: {x[k]!r} -> {y[k]!r}" for k in x if x[k] != y[k] and k != "cls_clubes"]
            if x["cls_clubes"] != y["cls_clubes"]:
                dif.append(f"classificação: saiu {sorted(x['cls_clubes'] - y['cls_clubes'])} entrou {sorted(y['cls_clubes'] - x['cls_clubes'])}")
            if dif:
                linhas.append(f"  {t}: " + "; ".join(dif))
        va, vr = varreduras(slug), varreduras(slug, ler_ref)
        linhas.append("  -- varreduras no pacote atual (NOVO = não havia em a66277554):")
        linhas.extend((x if x in vr or "2+ jogos" in x else x + "   <== NOVO") for x in va)
        linhas.extend("  [a66277554] " + x.strip() for x in vr if "2+ jogos" in x)
        linhas.extend("  [sumiu desde a66277554] " + x.strip() for x in vr if x not in va and "2+ jogos" not in x)
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print(f"{len(linhas)} linhas em {SAIDA}")


if __name__ == "__main__":
    main()
