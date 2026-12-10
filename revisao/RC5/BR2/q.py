"""RC5 BR2: consulta rápida ao pacote (atual ou de 03/12). Só leitura.
Uso: python -I revisao/RC5/BR2/q.py <slug> <arquivo> [ref|atual] [filtro coluna=valor ...] [~texto]"""
import csv, io, os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))


def ler(slug, arq, ref="atual"):
    if ref == "atual":
        with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq), encoding="utf-8") as h:
            return list(csv.DictReader(h))
    p = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(p.stdout.decode("utf-8"))))


if __name__ == "__main__":
    slug, arq = sys.argv[1], sys.argv[2]
    ref = "atual"
    filt = sys.argv[3:]
    if filt and "=" not in filt[0] and not filt[0].startswith("~"):
        ref, filt = filt[0], filt[1:]
    rows = ler(slug, arq, ref)
    for r in rows:
        ok = True
        for f in filt:
            if f.startswith("~"):
                ok &= f[1:].lower() in "|".join(r.values()).lower()
            else:
                k, v = f.split("=", 1)
                ok &= r.get(k, "") == v
        if ok:
            print("|".join(r.values()))
