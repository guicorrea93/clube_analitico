"""Gols que entraram/saíram (base 6121ddd97 -> fa589a5a9) por jogo (casado por temporada+mandante+visitante+data),
com o placar e o gols_texto do jogo, e se a soma dos gols com autor passa do placar.
Uso: python revisao/RC6/BR19/gols_novos.py <slug>..."""
import csv, io, subprocess, sys, collections
BASE = "6121ddd97"; NOVO = "fa589a5a9"
def ler(rev, slug, arq):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
sys.stdout.reconfigure(encoding="utf-8")
for slug in sys.argv[1:]:
    res = {}
    for rev in (BASE, NOVO):
        ps = {p["id"]: p for p in ler(rev, slug, "partidas.csv")}
        g = collections.defaultdict(list)
        for x in ler(rev, slug, "gols.csv"):
            p = ps[x["partida_id"]]
            g[(p["temporada"], p["data"], p["mandante"], p["visitante"])].append((x["clube"], x["jogador"], x["minuto"], x["tipo"]))
        res[rev] = (g, {(p["temporada"], p["data"], p["mandante"], p["visitante"]): p for p in ps.values()})
    gb, _ = res[BASE]; gn, pn = res[NOVO]
    print(f"#### {slug}")
    for k in sorted(set(gb) | set(gn)):
        if sorted(gb.get(k, [])) != sorted(gn.get(k, [])):
            p = pn.get(k, {})
            n = len(gn.get(k, [])); tot = int(p.get("gols_mandante") or 0) + int(p.get("gols_visitante") or 0)
            print(f"  {k} placar {p.get('gols_mandante')}-{p.get('gols_visitante')} gols {len(gb.get(k, []))}->{n}{' PASSA DO PLACAR' if n > tot else ''}")
            print(f"     texto: {p.get('gols_texto','')[:300]!r}")
            print(f"     novos: {[x[:2] for x in gn.get(k, []) if x not in gb.get(k, [])]}")
