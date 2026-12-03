"""Artilheiros: pacote x Futebol Nacional (resumo). Uso: python -I revisao/BRB/artilheiros.py"""
import json, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum
AQUI = Path(__file__).resolve().parent
fn = json.loads((AQUI / "fn_resumo.json").read_text(encoding="utf-8"))
out = []
tot = defaultdict(lambda: [0, 0, 0, 0])  # conferidos, nome ok, gols ok, sem fn
for slug, uf in comum.SLUGS.items():
    fa = {}
    for r in fn[uf]["linhas"]:
        fa.setdefault(r["temporada"][:4], r["artilheiro"])
    pa = defaultdict(list)
    for r in comum.pacote(slug, "artilheiros"):
        pa[r["temporada"]].append(r)
    out.append("== " + slug)
    for t, lst in sorted(pa.items()):
        f = fa.get(t[:4]) or "-"
        if f == "-":
            tot[slug][3] += 1
            continue
        tot[slug][0] += 1
        fk = comum.chave(f)
        mg = re.search(r"(\d+)\s*gol", f)
        gf = int(mg[1]) if mg else None
        nome_ok = any(comum.chave(x["jogador"]).split(" ")[0] in fk for x in lst)
        gols_ok = gf is not None and any(int(x["gols"] or 0) == gf for x in lst)
        tot[slug][1] += nome_ok; tot[slug][2] += gols_ok
        if not (nome_ok and gols_ok):
            out.append("  %s pac: %s | FN: %s%s%s" % (t, "; ".join("%s (%s) %s" % (x["jogador"], x["clube"], x["gols"]) for x in lst), f,
                       "" if nome_ok else " [NOME]", "" if gols_ok else " [GOLS]"))
for s, v in tot.items():
    out.insert(0, "%s: conferidos %d, nome igual %d, gols iguais %d, sem artilheiro no FN %d" % (s, *v))
(AQUI / "saida_artilheiros.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out[:5]))
