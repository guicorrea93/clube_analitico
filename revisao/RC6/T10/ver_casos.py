"""RC6/T10: mostra, para (slug, temporada), a edição no painel 5a862453 (ED: campeão, vice, co, 3º, nota; EDS: tab 1-5, ac)
e no pacote (edicoes.csv: campeão, vice, co; classificacao_final.csv 1-5 com situação). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T10/ver_casos.py PACOTES slug:temporada ..."""
import sys, json, csv, subprocess, os
C = sys.argv[1]
def P(s):
    t = subprocess.run(["git", "show", f"5a862453:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
cache = {}
for a in sys.argv[2:]:
    s, t = a.split(":", 1)
    D = cache.setdefault(s, P(s))
    for i, e in enumerate(D["EDS"]):
        if str(e.get("t") or e["ano"]) == t or str(e["ano"]) == t:
            ed = D["ED"][i]
            print(f"== {s} {t} ED:", {k: ed.get(k) for k in ("campeao", "vice", "co", "terceiro", "nof")}, "nota:", (e.get("nota") or "")[:200])
            print("   tab:", [x[:2] for x in e["tab"][:6]], "ac:", e.get("ac"), "rb:", e.get("rb"))
    for r in csv.DictReader(open(os.path.join(C, s, "pacote", "edicoes.csv"), encoding="utf-8")):
        if r["temporada"] == t:
            print("   pac ed:", {k: r.get(k) for k in ("campeao", "vice", "co_campeao", "oficial")}, (r.get("observacao") or "")[:200])
    cf = [r for r in csv.DictReader(open(os.path.join(C, s, "pacote", "classificacao_final.csv"), encoding="utf-8")) if r["temporada"] == t]
    print("   pac cf:", [(r["posicao"], r["clube"], r.get("situacao")) for r in cf[:8]], len(cf))
