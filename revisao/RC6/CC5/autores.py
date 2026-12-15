# RC6/CC5: RC5-070, autores com lixo (placar, minuto, data, nota) no gols.csv e no artilheiros.csv (773deb0b x atual)
import csv, io, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
RX = re.compile(r"\d|\[|\]|;|\?|NB|~|\+|:|dates?|pen|inferred|red card|(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\.? *\d|\(|\)", re.I)
def ler(slug, arq, rev=None):
    p = f"data/coleta/{slug}/pacote/{arq}.csv"
    t = subprocess.run(["git", "show", f"{rev}:{p}"], capture_output=True).stdout.decode() if rev else open(p, encoding="utf-8").read()
    return list(csv.DictReader(io.StringIO(t)))
for slug in ["pan-1", "jam-1", "tri-1", "sur-1", "hai-1"]:
    for rev in ("773deb0b", None):
        g = ler(slug, "gols", rev)
        ruins = [x["jogador"] for x in g if x["jogador"] and RX.search(x["jogador"])]
        a = ler(slug, "artilheiros", rev)
        ra = [x["jogador"] for x in a if RX.search(x["jogador"])]
        print(slug, rev or "atual", "gols", len(g), "com lixo", len(ruins), "| artilheiros com lixo", len(ra))
        if rev is None:
            for x in sorted(set(ruins))[:25]:
                print("    ", repr(x))
