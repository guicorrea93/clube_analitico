"""BR9: BRAL1-005: jogos do AL 2002-2024 casados com o Bola n@ Área (revisao/BRC/bola_jogos.json) com a mesma data, no
pacote de cbd8bd23 e no atual."""
import csv, io, json, subprocess, sys
sys.path.insert(0, "revisao/RC6/BR9")
from datas_fn import casa
bola = json.load(open("revisao/BRC/bola_jogos.json", encoding="utf-8"))["bra-al-1"]
def iso(d):
    return f"{d[6:10]}-{d[3:5]}-{d[:2]}" if d and len(d) == 10 and d[2] == "/" else ""
for rev in ("cbd8bd23", "HEAD"):
    txt = open("data/coleta/bra-al-1/pacote/partidas.csv", encoding="utf-8").read() if rev == "HEAD" else \
        subprocess.run(["git", "show", f"{rev}:data/coleta/bra-al-1/pacote/partidas.csv"], capture_output=True).stdout.decode()
    cas = igual = 0
    for p in csv.DictReader(io.StringIO(txt)):
        ano = p["temporada"][:4]
        if ano not in bola or not p["gols_mandante"]:
            continue
        for j in bola[ano]["jogos"]:
            pl = j["placar"].replace(" ", "").replace("x", "-")
            if casa(p["mandante"], j["mandante"]) and casa(p["visitante"], j["visitante"]) and pl == f"{p['gols_mandante']}-{p['gols_visitante']}":
                cas += 1
                igual += iso(j["data"]) == p["data"]
                break
    print(rev, "casados", cas, "mesma data", igual, "diferentes", cas - igual)
