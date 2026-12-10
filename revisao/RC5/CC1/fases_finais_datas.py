"""RC5/CC1 - USA1-005 e MEX1-005: os jogos da lista do revisor (data do banco antigo x data da ESPN) no pacote atual. Só leitura."""
import sys, csv, datetime
sys.stdout.reconfigure(encoding="utf-8")
for slug in ("usa-1", "mex-1"):
    pa = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    ok = ruim = sem = 0; ex = []
    for l in open(f"revisao/CCA/{slug}_fases_finais_datas.txt", encoding="utf-8"):
        t, fase, m, v, gm, gv, antes, espn = l.rstrip("\n").split("\t")
        c = [p for p in pa if p["temporada"] == t and p["mandante"] == m and p["visitante"] == v and p["gols_mandante"] == gm and p["gols_visitante"] == gv]
        if not c:
            sem += 1; ex.append(("sem par", t, fase, m, v, gm, gv, espn)); continue
        e = datetime.date.fromisoformat(espn)
        melhor = min(c, key=lambda p: abs((datetime.date.fromisoformat(p["data"]) - e).days) if p["data"] else 999)
        dif = abs((datetime.date.fromisoformat(melhor["data"]) - e).days) if melhor["data"] else 999
        if dif <= 1: ok += 1
        else:
            ruim += 1; ex.append((t, fase, m, v, gm, gv, "pacote", melhor["data"], "espn", espn, "antes", antes))
    print(f"{slug}: lista {ok+ruim+sem}: data certa (±1) {ok}; ainda diferente {ruim}; sem par {sem}")
    for x in ex: print("   ", x)
