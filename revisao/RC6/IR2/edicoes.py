"""IR2: lista temporada e nome_oficial das edições de um pacote (data/coleta/<slug>/pacote/edicoes.csv)."""
import csv, sys
REPO = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
for s in sys.argv[1:]:
    with open(fr"{REPO}\data\coleta\{s}\pacote\edicoes.csv", encoding="utf-8") as f:
        rs = list(csv.DictReader(f))
    print(f"== {s} ({len(rs)})")
    print("  " + " | ".join(f'{r["temporada"]}:{r["nome_oficial"][:40]}' for r in rs))
