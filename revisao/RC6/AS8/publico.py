# -*- coding: utf-8 -*-
"""RC6/AS8: público do pacote x tabela "Attendances" (fb a2 team) da Wikipédia en: maior, menor e total por mandante.
Uso: python -I publico.py <slug> <commit> <temporada>=<wikitext> ...  Só leitura."""
import csv, io, json, re, subprocess, sys, unicodedata
from collections import defaultdict

slug, commit = sys.argv[1:3]
r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
P = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def norm(s):
    s = unicodedata.normalize("NFKD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return set(w for w in re.sub(r"[^a-z ]", " ", s).split() if w not in ("fc", "f", "c", "united", "city", "the", "s"))


res = {"h": [0, 0], "l": [0, 0], "s": [0, 0]}
for arg in sys.argv[3:]:
    t, arq = arg.split("=", 1)
    s = open(arq, encoding="utf-8").read()
    if arq.endswith(".json"):
        s = json.loads(s)["parse"]["wikitext"]["*"]
    pac = defaultdict(list)
    for p in P:
        if p["temporada"] == t and p["publico"].isdigit():
            pac[p["mandante"]].append(int(p["publico"]))
    print(f"== {t}: {sum(len(v) for v in pac.values())} jogos com público no pacote")
    for m in re.finditer(r"\{\{fb a2 team\s*\|(.*?)\}\}", s):
        campos = dict(re.findall(r"(\w+)\s*=\s*([^|]*)", m.group(1)))
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", campos.get("t", "")).strip()
        tk = norm(nome)
        cand = sorted(pac, key=lambda c: -len(tk & norm(c)))
        if not cand or not (tk & norm(cand[0])):
            print("   sem par:", nome); continue
        v = pac[cand[0]]
        val = {"h": max(v), "l": min(v), "s": sum(v)}
        lin = []
        for k in ("h", "l", "s"):
            w = int(re.sub(r"\D", "", campos.get(k, "0")) or 0)
            ok = (w == val[k]); res[k][0] += ok; res[k][1] += 1
            if not ok: lin.append(f"{k}: wiki {w} pacote {val[k]}")
        if lin:
            print(f"   {nome} -> {cand[0]} ({len(v)} jogos): " + "; ".join(lin))
print("batem (maior, menor, total):", {k: f"{a} de {b}" for k, (a, b) in res.items()})
