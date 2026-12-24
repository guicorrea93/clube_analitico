"""RC6 T4: nomes da fonte (nomes de época) do pacote x clube_nome do banco, com os anos, nas 31 da Oceania. Só leitura.
Uso: COLETA_T4=<pacotes do HEAD> python revisao/RC6/T4/nomes_epoca.py"""
import csv, os, re, sqlite3, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
COLETA = Path(os.environ["COLETA_T4"])
d = sqlite3.connect(f"file:{R/'db'/'futebol.db'}?mode=ro", uri=True)
def chave(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())
B = {}
for c, n, k, f, a, b, p in d.execute("SELECT c.nome, n.nome, n.nome_chave, n.fonte, n.ano_inicio, n.ano_fim, n.pacote FROM clube_nome n JOIN clube c USING (clube_id)"):
    B.setdefault((c, k, f), []).append((n, a, b, p))
tot = dif = 0
for slug in sorted(os.listdir(COLETA)):
    for r in csv.DictReader(open(COLETA / slug / "pacote" / "clubes.csv", encoding="utf-8")):
        for item in filter(None, (r.get("nomes_fonte") or "").split("|")):
            fonte, resto = item.split(":", 1)
            nf, anos = resto.rsplit(":", 1) if ":" in resto else (resto, "")
            ns = [int(x) for x in re.findall(r"\d{4}", anos)]
            a, b = (ns[0], ns[-1]) if ns else (None, None)
            tot += 1
            linhas = B.get((r["clube"], chave(nf), fonte))
            if not linhas:
                dif += 1; print(slug, "FALTA no banco:", r["clube"], nf, fonte, anos); continue
            mesmo = [x for x in linhas if x[3] == slug]
            if mesmo and not any((x[1], x[2]) == (a, b) for x in mesmo):
                dif += 1; print(slug, "ANOS diferentes:", r["clube"], nf, fonte, (a, b), "banco", mesmo)
print("nomes da fonte:", tot, "diferenças:", dif)
