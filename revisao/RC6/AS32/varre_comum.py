"""AS32 (02/01/2027): varredura do código comum (a), (c), (e) no pacote de um commit (só leitura).
Uso: python revisao/RC6/AS32/varre_comum.py <slug> <commit>"""
import csv, io, re, subprocess, sys
from collections import Counter
slug, c = sys.argv[1:3]
R = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def ler(a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"],
                                                          capture_output=True, cwd=R).stdout.decode())))
P, E, C = ler("partidas"), ler("edicoes"), ler("classificacao_final")
print(f"### {slug} {c}")
vaz = [p["id"] for p in P if p["gols_mandante"] == "" and not p["resultado_especial"]]
print("  (a) jogos sem gols e sem código:", len(vaz), vaz[:10])
awdv = [(p["id"], p["observacao"][:120]) for p in P if p["resultado_especial"] == "awd" and p["gols_mandante"] == ""]
print("  (a) awd sem gols:", len(awdv))
for x in awdv[:6]:
    print("     ", x)
cod = Counter(p["resultado_especial"] for p in P if p["resultado_especial"])
print("  códigos:", dict(cod))
# edições com "bt"/"lt"/"drw" citados como fora dos jogos
for e in E:
    o = e.get("observacao", "")
    for m in re.finditer(r"[^;]*(?:\bbt\b|\blt\b|\bdrw\b|w/o goals|sem placar)[^;]*", o):
        s = m.group(0)
        if "fora" in s or "ficam" in s:
            print(f"  (a?) {e['temporada']}: {s.strip()[:220]}")
# (e) rebaixados: posição e números
for r in C:
    if "rebaix" in r["situacao"] and r["jogos"] == "":
        print(f"  (e) {r['temporada']} pos={r['posicao']!r} {r['clube']} sem números")
# classificação sem posição não rebaixada
for r in C:
    if r["posicao"] == "" and "rebaix" not in r["situacao"]:
        print(f"  (e?) {r['temporada']} sem posição e sem marca: {r['clube']}")
# D-319: observações com readmitido / spared / reprieved
for r in C:
    o = r["observacao"].lower()
    if any(w in o for w in ("readmit", "spared", "reprieve", "escaped", "not relegated", "no relegation", "d-319", "d-269", "d-18")):
        print(f"  (b) {r['temporada']} {r['clube']} [{r['situacao']}] {r['observacao'][:230]}")
