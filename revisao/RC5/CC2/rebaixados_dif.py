"""RC5/CC2: rebaixados que sumiram desde 03/12 (fd10782e) e se o clube jogou a edição seguinte (próxima temporada longa
ou o próximo Apertura). Uso: python -I revisao/RC5/CC2/rebaixados_dif.py  -> revisao/RC5/CC2/rebaixados_dif_saida.txt"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
out = []
def ler(slug, arq, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8", newline="")))
for slug in ["crc-1", "hon-1", "gua-1", "slv-1"]:
    out.append(f"===== {slug}")
    ed = ler(slug, "edicoes"); ordem = [e["temporada"] for e in ed]
    cls = ler(slug, "classificacao_final"); old = ler(slug, "classificacao_final", "fd10782e")
    clubes_ed = {}
    for c in cls: clubes_ed.setdefault(c["temporada"], set()).add(c["clube"])
    part = ler(slug, "partidas")
    for p in part: clubes_ed.setdefault(p["temporada"], set()).update([p["mandante"], p["visitante"]])
    novo = {(c["temporada"], c["clube"]) for c in cls if c["situacao"] == "rebaixado"}
    velho = {(c["temporada"], c["clube"]) for c in old if c["situacao"] == "rebaixado"}
    def seguinte(t, cl):
        i = ordem.index(t)
        prox = ordem[i + 1:i + 3]
        return [(x, cl in clubes_ed.get(x, set())) for x in prox]
    for t, cl in sorted(velho - novo):
        out.append(f"  SAIU rebaixado: {t} {cl}; edições seguintes (jogou?): {seguinte(t, cl)}")
    for t, cl in sorted(novo - velho):
        out.append(f"  ENTROU rebaixado: {t} {cl}; edições seguintes (jogou?): {seguinte(t, cl)}")
    # clube da classificação que some nas 2 edições seguintes e não está marcado (temporadas longas e Clausura)
    for t in ordem[:-2]:
        for cl in sorted(clubes_ed.get(t, set()) & {c["clube"] for c in cls if c["temporada"] == t}):
            if (t, cl) in novo: continue
            s = seguinte(t, cl)
            if not any(j for _, j in s) and ("Apertura" not in t):
                out.append(f"  some depois e não está rebaixado: {t} {cl} -> {s}")
open("revisao/RC5/CC2/rebaixados_dif_saida.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
