"""arg-copa-liga 2023: as tabelas dos grupos da RSSSF (arg2023, com colunas de desempate; o leitor da coleta não as lê) contra
os jogos do pacote. Uso: python -I revisao/ARGCL/tabelas_2023.py"""
import csv, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "coleta/comum-sulamerica")); sys.path.insert(0, str(RAIZ / "coleta/arg-1"))
import ler_rsssf
from clubes_arg import clube
sys.stdout.reconfigure(encoding="utf-8")
ls = ler_rsssf.linhas("arg2023")
tab, grupo = {}, None
for i in range(900, 1030):
    s = ls[i].strip()
    if m := re.match(r"^Table\s*-?\s*Group ([AB])", s): grupo = m.group(1); continue
    m = re.match(r"^(\d+)\.\s*(.+?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)", s)
    if m and grupo:
        c = clube(m.group(2), 2023); tab[c] = (grupo, int(m.group(1)), *map(int, m.groups()[2:]))
calc = {}
for p in csv.DictReader(open(RAIZ / "data/coleta/arg-copa-liga/pacote/partidas.csv", encoding="utf-8")):
    if p["temporada"] != "2023" or p["fase"] != "Primeira fase": continue
    gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
        r = calc.setdefault(c, [0, 0, 0, 0, 0, 0, 0, set()])
        r[0] += 1; r[1] += a > b; r[2] += a == b; r[3] += a < b; r[4] += a; r[5] += b; r[6] += 3 * (a > b) + (a == b); r[7].add(p["grupo"])
dif = 0
for c, t in sorted(tab.items(), key=lambda x: (x[1][0], x[1][1])):
    r = calc.get(c)
    ok = r and tuple(r[:7]) == t[2:9]
    dif += not ok
    print(t[0], t[1], c, "RSSSF", t[2:9], "pacote", tuple(r[:7]) if r else None, "grupos", sorted(r[7]) if r else None, "" if ok else "<<< DIFERENTE")
print(len(tab), "clubes nas tabelas;", dif, "diferentes")
