# RC6 / EU4: gols.csv x placar, por jogo e lado: autores a mais que o placar, ou faltando (só nos jogos com algum autor).
# Compara o atual com 773deb0b (quantos jogos não fecham antes e agora). Uso: python -I revisao/RC6/EU4/gols_fecham.py slug...
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, collections

BASE = "773deb0b"


def ler(slug, arq, old):
    if old:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"], capture_output=True).stdout.decode("utf-8")
        return list(csv.DictReader(io.StringIO(t)))
    with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def checar(slug, old):
    pa = {p["id"]: p for p in ler(slug, "partidas.csv", old)}
    g = collections.Counter()
    for x in ler(slug, "gols.csv", old):
        g[(x["partida_id"], x["clube"])] += 1
    mais, menos = [], []
    jogos_com = {k[0] for k in g}
    for pid in jogos_com:
        p = pa.get(pid)
        if not p:
            mais.append(f"gol de jogo que não existe {pid}"); continue
        for lado, gl in ((p["mandante"], p["gols_mandante"]), (p["visitante"], p["gols_visitante"])):
            n = g.get((pid, lado), 0); gl = int(gl or 0)
            if n > gl:
                mais.append(f"{p['temporada']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: {lado} {n} autores")
            elif n < gl:
                menos.append(f"{p['temporada']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: {lado} {n} de {gl}")
    clubes_g = {k[1] for k in g}
    return mais, menos


for slug in sys.argv[1:]:
    mo, me_o = checar(slug, True)
    mn, me_n = checar(slug, False)
    print(f"## {slug}: autores a mais que o placar {len(mo)} -> {len(mn)}; lado com autor faltando {len(me_o)} -> {len(me_n)}")
    for x in sorted(set(mn) - set(mo))[:15]:
        print("   novo (a mais):", x)
    for x in sorted(set(me_n) - set(me_o))[:15]:
        print("   novo (faltando):", x)
