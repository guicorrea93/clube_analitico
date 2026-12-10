# RC4-015 (RC5): mesmo jogador no mesmo clube com duas grafias (igual sem acento/hífen/maiúscula), no pacote gols.csv
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, collections, unicodedata, re
def chave(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", n)
for slug in sys.argv[1:]:
    c = collections.Counter()
    for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/gols.csv", encoding="utf-8")):
        if r["jogador"]:
            c[(r["clube"], r["jogador"])] += 1
    g = collections.defaultdict(list)
    for (cl, j), n in c.items():
        g[(cl, chave(j))].append((j, n))
    pares = [(k, v) for k, v in g.items() if len(v) > 1]
    print(f"### {slug}: {len(pares)} pares")
    for k, v in sorted(pares):
        print("  ", k[0], "|", v)
