"""AS31: lista as trocas de nome de autor (gols) entre dois commits, com temporada e clube, e marca as que não são
só de grafia leve (chave sem acento, caixa, apóstrofo, hífen, 'Al-', espaço e ponto diferentes).
Uso: python revisao/RC6/AS31/trocas_nome.py <slug> <base> <novo>"""
import csv, io, subprocess, sys, unicodedata, re
from collections import Counter
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def ler(c, s, a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/{a}.csv"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
def k(n):
    n = unicodedata.normalize("NFKD", n); n = "".join(c for c in n if not unicodedata.combining(c)).lower()
    n = re.sub(r"\b(al|el)[\s\-]", "", n)
    return re.sub(r"[\s'’´`\-\.\*]", "", n)
s, cb, cn = sys.argv[1:4]
P = {p["id"]: p["temporada"] for p in ler(cn, s, "partidas")}
B = ler(cb, s, "gols"); N = ler(cn, s, "gols")
c = Counter()
for a, b in zip(B, N):
    if a["partida_id"] != b["partida_id"] or a["minuto"] != b["minuto"]:
        print("DESALINHADO", a, b); break
    if a["jogador"] != b["jogador"]:
        c[(P[a["partida_id"]], a["clube"], a["jogador"], b["jogador"])] += 1
leves = sum(1 for x in c if k(x[2]) == k(x[3]))
print(f"{s}: {len(c)} trocas (temporada, clube, de, para); {leves} leves; as outras:")
for x, n in sorted(c.items()):
    if k(x[2]) != k(x[3]):
        print("  ", x, n)
