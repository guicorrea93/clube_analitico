# Varreduras simples nos pacotes do grupo BR5 (atual e 773deb0b, para comparar).
# Uso: python revisao/RC6/BR5/varredura.py -> revisao/RC6/BR5/varredura_saida.txt
import sys, os, collections, re
sys.path.insert(0, os.path.dirname(__file__))
from pacotes import ler, num, SLUGS, BASE, fmt

SAIDA = os.path.join(os.path.dirname(__file__), "varredura_saida.txt")
QUEBRADO = re.compile(r"[�ÃÂ]")


def varre(slug, commit):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", commit)}
    P = ler(slug, "partidas", commit)
    r = collections.defaultdict(list)
    dia = collections.defaultdict(list)
    par = collections.defaultdict(list)
    for p in P:
        if p["mandante"] == p["visitante"]:
            r["clube contra ele mesmo"].append(fmt(p))
        if p["data"]:
            if p["data"].startswith("0000"):
                r["ano 0000"].append(fmt(p))
            k = (p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"])))
            par[k].append(p)
            for c in (p["mandante"], p["visitante"]):
                dia[(p["temporada"], p["data"], c)].append(p)
        for c in (p["mandante"], p["visitante"]):
            if c.strip().isdigit() or QUEBRADO.search(c):
                r["nome quebrado/dígitos"].append(fmt(p))
    for k, v in par.items():
        if len(v) > 1:
            r["jogo repetido (mesmo dia, mesmos clubes)"].append(" || ".join(fmt(x) for x in v))
    for (t, d, c), v in dia.items():
        if len(v) > 1 and len({frozenset((x["mandante"], x["visitante"])) for x in v}) > 1:
            esp = any(x["resultado_especial"] for x in v)
            r["clube com 2 jogos no dia" + (" (com W.O./especial)" if esp else "")].append(
                f"{t} {d} {c}: " + " || ".join(fmt(x) for x in v))
    for t, e in ed.items():
        if e.get("vice") and not e.get("campeao"):
            r["vice sem campeão (D-31)"].append(f"{t} vice {e['vice']}")
        if re.search(r"(^|\D)0000", t):
            r["ano 0000"].append(t)
    for c in ler(slug, "clubes", commit):
        if c["clube"].strip().isdigit() or QUEBRADO.search(c["clube"]) or QUEBRADO.search(c.get("cidade", "")):
            r["clubes.csv nome/cidade quebrado"].append(f"{c['clube']} / {c.get('cidade','')}")
    return r


def main():
    out = []
    for slug in SLUGS:
        a = varre(slug, BASE); b = varre(slug, None)
        out.append(f"===== {slug}")
        for k in sorted(set(a) | set(b)):
            out.append(f"  {k}: 773deb0b {len(a.get(k, []))} -> atual {len(b.get(k, []))}")
            sa = set(a.get(k, []))
            for x in b.get(k, []):
                if x not in sa:
                    out.append(f"     NOVO: {x}")
            if k.startswith("jogo repetido") or k.startswith("clube contra") or k.startswith("nome") or \
                    k.startswith("vice") or k.startswith("ano") or k.startswith("clubes.csv"):
                for x in b.get(k, []):
                    out.append(f"     atual: {x}")
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
