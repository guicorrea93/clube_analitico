"""RC6/CC12: compara, por edição, a ordem dos clubes, pontos, situação e observação da classificação (78959d9d x atual)."""
import csv, io, subprocess, sys
REF = "78959d9d"
for s in sys.argv[1:] or ["ber-1", "brb-1"]:
    def L(ref=None):
        t = subprocess.run(["git", "show", f"{ref}:data/coleta/{s}/pacote/classificacao_final.csv"], capture_output=True).stdout.decode("utf-8") if ref else open(f"data/coleta/{s}/pacote/classificacao_final.csv", encoding="utf-8").read()
        d = {}
        for r in csv.DictReader(io.StringIO(t)):
            d.setdefault(r["temporada"], []).append(r)
        return d
    a, r = L(), L(REF)
    for t in sorted(set(a) | set(r)):
        x, y = r.get(t, []), a.get(t, [])
        ox = [(c["posicao"], c["clube"]) for c in x]; oy = [(c["posicao"], c["clube"]) for c in y]
        if ox != oy:
            print(f"{s} {t} ORDEM: {[c for p, c in ox]} -> {[c for p, c in oy]}")
        dx = {c["clube"]: c for c in x}
        for c in y:
            o = dx.get(c["clube"])
            if not o:
                continue
            for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"):
                if o[k] != c[k]:
                    print(f"{s} {t} {c['clube']} {k}: {o[k]!r} -> {c[k]!r}")
