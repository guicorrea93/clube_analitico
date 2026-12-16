"""RC6 AF4: diferença jogo a jogo entre o pacote de 773deb0b e o atual, pela chave (temporada, fonte_id). Só leitura.
Uso: python -I revisao/RC6/AF4/diff_jogos.py <slug> [campo ...]  -> revisao/RC6/AF4/diff_jogos_<slug>.txt
Campos comparados por padrão: data, mandante, visitante, gols, resultado_especial, rodada, fase, observacao.
"""
import collections
import csv
import io
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).parent
PADRAO = ["data", "mandante", "visitante", "gols_mandante", "gols_visitante", "resultado_especial", "rodada", "fase",
          "observacao"]


def ler(slug, rev=None):
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
    return list(csv.DictReader(open(RAIZ / f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8-sig")))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slug = sys.argv[1]
    campos = sys.argv[2:] or PADRAO
    a = {(p["temporada"], p["fonte_id"]): p for p in ler(slug, "773deb0b")}
    b = {(p["temporada"], p["fonte_id"]): p for p in ler(slug)}
    out = []
    cont = collections.Counter()
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k), b.get(k)
        if x is None:
            out.append(f"NOVO {k[0]} {y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']} "
                       f"[{y['resultado_especial']}] {k[1]} | {y['observacao'][:100]}")
            cont["novo"] += 1
            continue
        if y is None:
            out.append(f"SUMIU {k[0]} {x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']} "
                       f"[{x['resultado_especial']}] {k[1]} | {x['observacao'][:100]}")
            cont["sumiu"] += 1
            continue
        mud = [c for c in campos if x[c] != y[c]]
        if mud:
            for c in mud:
                cont[c] += 1
            out.append(f"MUDOU {k[0]} {y['mandante']} x {y['visitante']} {k[1]}: " +
                       "; ".join(f"{c}: {x[c][:70]!r} -> {y[c][:70]!r}" for c in mud))
    txt = f"== {slug}: {dict(cont)}\n" + "\n".join(out)
    (AQUI / f"diff_jogos_{slug}.txt").write_text(txt, encoding="utf-8")
    print(txt.split("\n")[0])


if __name__ == "__main__":
    main()
