"""RC6 / CC4: jogos cuja data mudou entre 773deb0b e o pacote atual: mostra a linha da RSSSF (fonte_id) e o título de data
mais próximo acima dela, e classifica: "?" na data (RC5-059), data depois do lugar (SLV1-005), "Second Leg" sem data
(GUA1-005), outro. Uso: python revisao/RC6/CC4/datas_mudadas.py [slug ...] -> revisao/RC6/CC4/datas_mudadas_saida.txt"""
import csv
import io
import os
import re
import subprocess
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
REF = "773deb0b"
COMPS = sys.argv[1:] or ["mex-1", "usa-1", "can-1", "cuw-1", "crc-1", "hon-1", "gua-1", "slv-1"]
SAIDA = os.path.join("revisao", "RC6", "CC4", "datas_mudadas_saida.txt")
MES = re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*\d|date|\?\]", re.I)


def ler(slug, arq, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8", newline="")))


out = []
for slug in COMPS:
    for m in [m for m, v in list(sys.modules.items()) if "/coleta/" in (getattr(v, "__file__", "") or "").replace("\\", "/")
              and "comum-concacaf" not in (getattr(v, "__file__", "") or "")]:
        sys.modules.pop(m, None)
    sys.path[:0] = [os.path.abspath(f"coleta/{slug}"), os.path.abspath("coleta/comum-concacaf")]
    try:
        import ler_rsssf
    except Exception:  # noqa: BLE001
        ler_rsssf = None
    a = {p["id"]: p for p in ler(slug, "partidas")}
    r = {p["id"]: p for p in ler(slug, "partidas", REF)}
    cache = {}
    tipos = Counter()
    out.append(f"===== {slug}")
    for i in sorted(set(a) & set(r)):
        x, y = r[i], a[i]
        if x["data"] == y["data"]:
            continue
        fid = next((f for f in y["fonte_id"].split() if f.startswith("rsssf:")), "")
        ctx, tipo = "", "outro"
        if fid and ler_rsssf:
            _, pg, ln = fid.split(":")[:3]
            if pg not in cache:
                try:
                    cache[pg] = ler_rsssf.linhas(pg)
                except Exception:  # noqa: BLE001
                    cache[pg] = ()
            ls = cache[pg]
            k = int(ln) - 1
            lin = ls[k] if k < len(ls) else ""
            tit = ""
            for q in range(k, max(k - 40, -1), -1):
                if "[" in ls[q] and MES.search(ls[q]) or re.match(r"^\s*(First|Second|Third)\s+Legs?\b|^\s*Round\b|^\s*Final\b", ls[q]):
                    tit = f"{q + 1}: {ls[q].strip()[:110]}"
                    break
            ctx = f" | linha {ln}: {lin.strip()[:70]} | acima {tit}"
            if "?" in tit or re.search(r"date|unknown", tit, re.I):
                tipo = "data com ? (RC5-059)"
            elif re.search(r"\[[^\]]*,\s*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", tit):
                tipo = "data depois do lugar (SLV1-005)"
            elif re.match(r"^\d+:\s*Second Leg", tit) and not y["data"]:
                tipo = "Second Leg sem data (GUA1-005)"
        tipos[tipo] += 1
        out.append(f"  [{tipo}] {y['temporada']} {y['fase']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} "
                   f"{y['visitante']}: {x['data'] or '(vazia)'} -> {y['data'] or '(vazia)'}{ctx}")
    out.append(f"  resumo: {dict(tipos)}")
open(SAIDA, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(l for l in out if l.startswith("=====") or "resumo" in l))
