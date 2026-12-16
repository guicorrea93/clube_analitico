"""RC6 AF3: jogos com o ano provavelmente errado no pacote atual (e no de 773deb0b, para comparar).
Critério: na mesma temporada + fase + rodada, o jogo fica a mais de 150 dias da mediana da rodada e trocar o ano em
+-1 o deixa a menos de 150 dias dela; ou o jogo fica antes do 1º dia da rodada 1 da fase. Só leitura.
Uso: python -I revisao/RC6/AF3/ano_suspeito.py [slug ...] -> revisao/RC6/AF3/ano_suspeito.txt"""
import collections, csv, datetime, io, statistics, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
SLUGS = sys.argv[1:] or ["egy-1", "tun-1", "alg-1", "sdn-1", "mar-1", "gha-1", "ang-1", "rsa-1", "tan-1", "cod-1",
                         "nga-1", "cmr-1", "mli-1"]


def ler(slug, rev):
    if rev:
        t = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ,
                           capture_output=True).stdout.decode("utf-8-sig")
    else:
        t = (RAIZ / "data" / "coleta" / slug / "pacote" / "partidas.csv").read_text(encoding="utf-8-sig")
    return list(csv.DictReader(io.StringIO(t)))


def troca(d, k):
    try:
        return d.replace(year=d.year + k)
    except ValueError:
        return d.replace(year=d.year + k, day=28)


def suspeitos(par):
    g = collections.defaultdict(list)
    for p in par:
        if p["data"] and p["rodada"]:
            try:
                d = datetime.date.fromisoformat(p["data"])
            except ValueError:
                continue
            g[(p["temporada"], p["fase"], p["grupo"], p["rodada"])].append((d, p))
    r1 = {}
    for (t, f, gr, r), v in g.items():
        if r == "1":
            r1[(t, f, gr)] = min(d for d, _ in v)
    out = []
    for (t, f, gr, r), v in g.items():
        if len(v) < 3:
            continue
        med = datetime.date.fromordinal(int(statistics.median_low(d.toordinal() for d, _ in v)))
        for d, p in v:
            dist = abs((d - med).days)
            motivo = ""
            if dist > 150 and any(abs((troca(d, k) - med).days) < 150 for k in (-1, 1)):
                motivo = f"longe da mediana da rodada ({med})"
            elif (t, f, gr) in r1 and d < r1[(t, f, gr)] and r != "1" and (r1[(t, f, gr)] - d).days > 20:
                motivo = f"antes da rodada 1 ({r1[(t, f, gr)]})"
            if motivo:
                out.append((t, p["data"], p["mandante"], p["visitante"], f"r{r}", motivo, p["observacao"][:60]))
    return sorted(out)


lin = []
for slug in SLUGS:
    a, b = suspeitos(ler(slug, "773deb0b")), suspeitos(ler(slug, None))
    ka = {(x[0], x[2], x[3], x[4]) for x in a}
    kb = {(x[0], x[2], x[3], x[4]) for x in b}
    lin.append(f"## {slug}: 773deb0b {len(a)} / atual {len(b)} (só no atual: {len(kb - ka)}; saíram: {len(ka - kb)})")
    for x in b:
        marca = "NOVO " if (x[0], x[2], x[3], x[4]) not in ka else ""
        lin.append(f"   {marca}{' | '.join(x)}")
    print(lin[-len(b) - 1])
(Path(__file__).parent / "ano_suspeito.txt").write_text("\n".join(lin), encoding="utf-8")
