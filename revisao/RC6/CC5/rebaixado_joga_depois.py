# RC6/CC5: clube marcado rebaixado na edição N que joga a edição seguinte (pacote atual e 773deb0b)
import csv, io, subprocess, sys
LIGAS = ["pan-1", "jam-1", "tri-1", "sur-1", "hai-1"]
def ler(slug, arq, rev=None):
    p = f"data/coleta/{slug}/pacote/{arq}.csv"
    t = subprocess.run(["git", "show", f"{rev}:{p}"], capture_output=True).stdout.decode() if rev else open(p, encoding="utf-8").read()
    return list(csv.DictReader(io.StringIO(t)))
for slug in LIGAS:
    for rev in ("773deb0b", None):
        ed = sorted(ler(slug, "edicoes", rev), key=lambda e: (int(e["ano_inicio"]), int(e["ano_fim"]), e["temporada"]))
        ordem = [e["temporada"] for e in ed]
        jog = {}
        for p in ler(slug, "partidas", rev):
            jog.setdefault(p["temporada"], set()).update((p["mandante"], p["visitante"]))
        for c in ler(slug, "classificacao_final", rev):
            jog.setdefault(c["temporada"], set()).add(c["clube"])
        for c in ler(slug, "classificacao_final", rev):
            if "rebaix" in c["situacao"] or "rebaix" in (c["observacao"] or "").lower():
                i = ordem.index(c["temporada"])
                prox = ordem[i + 1:i + 3]
                em = [t for t in prox if c["clube"] in jog.get(t, set())]
                # apertura/clausura: a seguinte da mesma temporada não conta
                if em:
                    print(slug, rev or "atual", c["temporada"], c["clube"], "pos", c["posicao"], "-> joga", em)
