"""RC6 AF4: mostra os jogos de um par (ou de um clube) numa edição, no pacote de 773deb0b e no atual. Só leitura.
Uso: python -I revisao/RC6/AF4/par.py <slug> <temporada> <clube1> [clube2]
"""
import csv
import io
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
CAMPOS = ["temporada", "fase", "rodada", "data", "mandante", "gols_mandante", "gols_visitante", "visitante",
          "resultado_especial", "fonte_id", "observacao"]


def ler(slug, rev=None):
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
    return list(csv.DictReader(open(RAIZ / f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8-sig")))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slug, temp, c1 = sys.argv[1:4]
    c2 = sys.argv[4] if len(sys.argv) > 4 else None
    for rev, nome in (("773deb0b", "773deb0b"), (None, "atual")):
        print(f"--- {nome}")
        for p in ler(slug, rev):
            if p["temporada"] != temp:
                continue
            cl = {p["mandante"], p["visitante"]}
            if c1 in cl and (c2 is None or c2 in cl):
                print("  " + " | ".join(p[c] for c in CAMPOS))


if __name__ == "__main__":
    main()
