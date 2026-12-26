"""RC6/AS7: D-228/D-245/D-246 nos pacotes (aus-1 ad8f8620b, uzb-1 75e72a94e): sem data com/sem nota; nota com dia fora do intervalo;
'data incerta' sem data; clube com 2 jogos no dia. Uso: python revisao/RC6/AS7/d228.py (da raiz)."""
import csv, io, re, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
for slug, com in (("aus-1", "ad8f8620b"), ("uzb-1", "75e72a94e")):
    P = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{com}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True, check=True).stdout.decode("utf-8"))))
    c = Counter(); prob = []
    for p in P:
        o = p["observacao"]; d = p["data"]
        m = re.search(r"data entre (\d{1,2})(?:/(\d\d))? e (\d{1,2})/(\d\d)", o)
        if not d:
            if m: c["sem data, com 'data entre'"] += 1
            elif "data incerta" in o: c["sem data, 'data incerta'"] += 1
            else: c["sem data, outro motivo"] += 1; prob.append(("sem data sem 'data entre'", p["id"], p["fase"], p["mandante"], p["visitante"], o[:90]))
        else:
            if m:
                c["com data e 'data entre'"] += 1
                if not re.search(r"dia (do|da|pelo)", o): prob.append(("data com 'data entre' sem dizer de onde vem o dia", p["id"], d, o[:120]))
                d1, m1, d2, m2 = int(m.group(1)), int(m.group(2) or m.group(4)), int(m.group(3)), int(m.group(4))
                dd, mm = int(d[8:]), int(d[5:7])
                if not ((mm, dd) >= (m1, d1) and (mm, dd) <= (m2, d2)) and not (m1 > m2):
                    prob.append(("dia fora do intervalo", p["id"], d, o[:120]))
            if "data incerta" in o: c["com data e 'data incerta'"] += 1
    dia = Counter()
    for p in P:
        if p["data"]:
            dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
    print(f"== {slug}: {dict(c)}; clube com 2 jogos no dia: {[k for k, v in dia.items() if v > 1]}")
    for x in prob[:30]: print("  ", x)
    print("   total problemas:", len(prob))
