# RC5/EU2: jogos cujo placar ou resultado_especial mudou entre o pacote de 03/12 (fd10782e) e o atual.
# Casamento por temporada + mandante + visitante + data (e, se a data mudou, pela ordem do par na temporada).
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, collections
def ler(slug, old):
    if old:
        t = subprocess.run(["git", "show", f"fd10782e:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")
    else:
        t = open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8").read()
    return list(csv.DictReader(io.StringIO(t)))
for slug in sys.argv[1:]:
    o, n = ler(slug, True), ler(slug, False)
    def chave(rs):
        d = collections.defaultdict(list)
        for r in rs:
            d[(r["temporada"], r["fase"], r["mandante"], r["visitante"])].append(r)
        return d
    do, dn = chave(o), chave(n)
    muda = collections.Counter(); ex = collections.defaultdict(list)
    for k in set(do) & set(dn):
        a = sorted(do[k], key=lambda r: r["data"]); b = sorted(dn[k], key=lambda r: r["data"])
        if len(a) != len(b):
            continue
        for x, y in zip(a, b):
            if (x["gols_mandante"], x["gols_visitante"], x["resultado_especial"]) != (y["gols_mandante"], y["gols_visitante"], y["resultado_especial"]):
                muda[k[0]] += 1
                ex[k[0]].append(f"{k[2]} x {k[3]} {x['data']}->{y['data']}: {x['gols_mandante']}-{x['gols_visitante']}{x['resultado_especial'] and ' '+x['resultado_especial']} -> {y['gols_mandante']}-{y['gols_visitante']}{y['resultado_especial'] and ' '+y['resultado_especial']}")
    print(f"#### {slug}: {sum(muda.values())} jogos com placar/resultado especial mudado; pares só antes: {len(set(do)-set(dn))}, só agora: {len(set(dn)-set(do))}")
    for t in sorted(muda):
        print(f"  {t}: {muda[t]}  ex.: {ex[t][:3]}")
