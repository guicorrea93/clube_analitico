# datas inválidas (dia/mês impossível) no pacote atual, com a data do pacote de 03/12 ao lado
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, sys, datetime
for slug in sys.argv[1:]:
    old = {}
    t = subprocess.run(["git", "show", f"fd10782e:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")
    for r in csv.DictReader(io.StringIO(t)):
        old[(r["temporada"], r["mandante"], r["visitante"], r["fase"], r["rodada"])] = r["data"]
    n = 0
    for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        d = r["data"]
        if not d:
            continue
        try:
            datetime.date.fromisoformat(d)
        except ValueError:
            n += 1
            print(slug, r["temporada"], "R" + r["rodada"], d, r["mandante"], "x", r["visitante"], r["gols_mandante"] + "-" + r["gols_visitante"],
                  "| antes:", old.get((r["temporada"], r["mandante"], r["visitante"], r["fase"], r["rodada"]), "?"), "| fonte:", r["fonte"])
    print(slug, "datas inválidas:", n)
