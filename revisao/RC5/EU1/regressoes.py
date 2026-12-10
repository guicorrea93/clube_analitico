"""RC5 / EU1: compara o pacote de 03/12 (fd10782e) com o atual (arquivos em disco) nas 8 ligas do grupo,
e roda as varreduras simples no pacote atual. Só leitura. Uso: python -I revisao/RC5/EU1/regressoes.py > saida"""
import csv
import io
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
LIGAS = ["tur-1", "gre-1", "cyp-1", "pol-1", "sui-1", "nor-1", "den-1", "bel-1"]
VELHO = "fd10782e"
sys.stdout.reconfigure(encoding="utf-8")


def ler_velho(slug, arq):
    r = subprocess.run(["git", "show", f"{VELHO}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ,
                       capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def ler_novo(slug, arq):
    p = RAIZ / "data" / "coleta" / slug / "pacote" / f"{arq}.csv"
    if not p.exists():
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def janela(ed):
    try:
        a0, a1 = int(ed["ano_inicio"]), int(ed["ano_fim"])
    except (KeyError, ValueError):
        return None
    if a0 == a1:
        return f"{a0}-01-01", f"{a1}-12-31"
    return f"{a0}-06-15", f"{a1}-07-31"


def resumo(ler, slug):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes")}
    part = ler(slug, "partidas")
    cf = ler(slug, "classificacao_final")
    art = ler(slug, "artilheiros")
    r = {}
    for t, e in eds.items():
        r[t] = dict(campeao=e.get("campeao") or "", vice=e.get("vice") or "", terceiro="", jogos=0, gols=0,
                    n_class=0, datas_vazias=0, fora_janela=0, clubes=set(), rebaixados=set(), art=set(), awd=0)
    for p in part:
        t = p["temporada"]
        x = r.setdefault(t, dict(campeao="", vice="", terceiro="", jogos=0, gols=0, n_class=0, datas_vazias=0,
                                 fora_janela=0, clubes=set(), rebaixados=set(), art=set(), awd=0))
        x["jogos"] += 1
        try:
            x["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if p.get("resultado_especial"):
            x["awd"] += 1
        if not p["data"]:
            x["datas_vazias"] += 1
        elif t in eds:
            j = janela(eds[t])
            if j and not (j[0] <= p["data"] <= j[1]):
                x["fora_janela"] += 1
        x["clubes"] |= {p["mandante"], p["visitante"]}
    for c in cf:
        x = r.setdefault(c["temporada"], dict(campeao="", vice="", terceiro="", jogos=0, gols=0, n_class=0,
                                              datas_vazias=0, fora_janela=0, clubes=set(), rebaixados=set(),
                                              art=set(), awd=0))
        x["n_class"] += 1
        x["clubes"].add(c["clube"])
        if c["posicao"] == "3":
            x["terceiro"] = (x["terceiro"] + "/" if x["terceiro"] else "") + c["clube"]
        if c.get("situacao") == "rebaixado":
            x["rebaixados"].add(c["clube"])
    for a in art:
        if a["temporada"] in r:
            r[a["temporada"]]["art"].add(f"{a['jogador']} ({a['clube']}) {a['gols']}")
    return r


def varreduras(slug, ler=None):
    ler_novo_ = ler or ler_novo
    out = []
    eds = {e["temporada"]: e for e in ler_novo_(slug, "edicoes")}
    part = ler_novo_(slug, "partidas")
    vistos = Counter()
    dia_clube = defaultdict(list)
    for p in part:
        t, d, m, v = p["temporada"], p["data"], p["mandante"], p["visitante"]
        if m == v:
            out.append(f"clube contra ele mesmo: {t} {d} {m}")
        if d:
            vistos[(d, frozenset((m, v)), p["gols_mandante"], p["gols_visitante"])] += 1
            dia_clube[(d, m)].append(p)
            dia_clube[(d, v)].append(p)
            if d.startswith("0000"):
                out.append(f"ano 0000: {t} {d} {m} x {v}")
        for n in (m, v):
            if re.fullmatch(r"[\d\s]+", n or "") or "�" in (n or "") or "Ã" in (n or ""):
                out.append(f"nome estranho: {t} {n!r}")
    for k, n in vistos.items():
        if n > 1:
            out.append(f"jogo repetido: {k[0]} {sorted(k[1])} {k[2]}-{k[3]} ({n}x)")
    dois = sorted({(d, c) for (d, c), ps in dia_clube.items() if len(ps) > 1})
    if dois:
        out.append(f"clube com 2 jogos no mesmo dia: {len(dois)} casos; ex.: " +
                   "; ".join(f"{d} {c}" for d, c in dois[:80]))
    for t, e in eds.items():
        if e.get("vice") and not e.get("campeao"):
            out.append(f"vice sem campeão: {t} vice {e['vice']}")
    for arq in ("clubes", "classificacao_final", "artilheiros"):
        for l in ler_novo_(slug, arq):
            for k in ("clube", "jogador"):
                n = l.get(k) or ""
                if n and (re.fullmatch(r"[\d\s]+", n) or "�" in n or "Ã" in n or "Â" in n):
                    out.append(f"nome estranho em {arq}: {l.get('temporada', '')} {n!r}")
    return out


def main():
    for slug in LIGAS:
        a, b = resumo(ler_velho, slug), resumo(ler_novo, slug)
        print(f"\n######## {slug}: edições antes {len(a)}, agora {len(b)}")
        tot = Counter()
        for t in sorted(set(a) | set(b)):
            x, y = a.get(t), b.get(t)
            if x is None or y is None:
                print(f"  {t}: edição {'nova' if x is None else 'sumiu'}")
                continue
            dif = []
            for k in ("campeao", "vice", "terceiro", "jogos", "gols", "n_class", "datas_vazias", "fora_janela", "awd"):
                if x[k] != y[k]:
                    dif.append(f"{k} {x[k]!s} -> {y[k]!s}")
                    tot[k] += 1
            if x["clubes"] != y["clubes"]:
                dif.append(f"clubes +{sorted(y['clubes'] - x['clubes'])} -{sorted(x['clubes'] - y['clubes'])}")
                tot["clubes"] += 1
            if x["rebaixados"] != y["rebaixados"]:
                dif.append(f"rebaixados +{sorted(y['rebaixados'] - x['rebaixados'])} "
                           f"-{sorted(x['rebaixados'] - y['rebaixados'])}")
                tot["rebaixados"] += 1
            if x["art"] != y["art"]:
                dif.append(f"artilheiros {sorted(x['art'])} -> {sorted(y['art'])}")
                tot["art"] += 1
            if dif:
                print(f"  {t}: " + " | ".join(dif))
        print(f"  TOTAL mudanças por campo: {dict(tot)}")
        cl_a = {c["clube"] for c in ler_velho(slug, "clubes")}
        cl_b = {c["clube"] for c in ler_novo(slug, "clubes")}
        print(f"  cadastro clubes.csv: novos {sorted(cl_b - cl_a)}; sumidos {sorted(cl_a - cl_b)}")
        print("  VARREDURAS (pacote atual):")
        for l in varreduras(slug):
            print("   - " + l)
        print("  VARREDURAS (pacote de 03/12, para comparar):")
        for l in varreduras(slug, ler_velho):
            print("   - " + l)


if __name__ == "__main__":
    main()
