"""AS30 (02/01/2027, 2ª): rebaixado que joga a temporada seguinte e clube que some da seguinte sem a marca (só leitura, git show)."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = [("aus-1", "54455f888"), ("irn-1", "072e8456b"), ("jpn-1", "bed3578d0"), ("kor-1", "e3706d735"), ("ksa-1", "fdd6edc9b"),
         ("mas-1", "52999cf74"), ("qat-1", "2e07122af"), ("tha-1", "70a046d1f"), ("uae-1", "9b8f6fc46"), ("uzb-1", "9dc0a77cf"),
         ("chn-1", "0014fdbae")]
for s, c in LIGAS:
    rows = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/classificacao_final.csv"],
                                                         capture_output=True).stdout.decode("utf-8"))))
    por = {}
    for r in rows:
        por.setdefault(r["temporada"], []).append(r)
    ts = sorted(por, key=lambda t: (t[:4], t))
    a_mais, a_menos = [], []
    for i, t in enumerate(ts[:-1]):
        prox = {r["clube"] for r in por[ts[i + 1]]}
        for r in por[t]:
            if r["situacao"] == "rebaixado" and r["clube"] in prox:
                a_mais.append(f"{t} {r['posicao']}º {r['clube']}")
            if r["situacao"] != "rebaixado" and r["clube"] not in prox:
                a_menos.append(f"{t} {r['posicao']}º/{len(por[t])} {r['clube']} [{(r['observacao'] or '')[:110]}]")
    print(f"== {s} {c}: rebaixado na temporada seguinte {len(a_mais)}; fora da seguinte sem a marca {len(a_menos)}")
    for x in a_mais:
        print("   + " + x)
    for x in a_menos:
        print("   - " + x)
