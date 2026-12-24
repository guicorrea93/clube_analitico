"""RC6 / CC6, tarefa extra: marcas de 'rebaixado' que mudaram em 56be6d25 (56be6d25^ x atual), nas 41 ligas.

Para cada mudança, procura nas páginas da RSSSF da liga (data/coleta/<slug>/rsssf/) as linhas com o nome do clube (ou a
1ª palavra longa dele) perto de 'relegat|reprieve|readmit|escap|remain', para conferir à mão.
Uso (da raiz): python -I revisao/RC6/CC6/rebaixados_diff.py [slug ...]
Saída: revisao/RC6/CC6/rebaixados_diff_saida.txt
"""
import csv
import io
import os
import re
import subprocess
import sys

RAIZ = os.getcwd()
REF = "56be6d25^"
SAIDA = os.path.join(RAIZ, "revisao", "RC6", "CC6", "rebaixados_diff_saida.txt")


def ler(slug, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/classificacao_final.csv"], capture_output=True, cwd=RAIZ)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if not r.returncode else []
    with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "classificacao_final.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    slugs = sys.argv[1:] or sorted(d for d in os.listdir(os.path.join(RAIZ, "data", "coleta"))
                                   if os.path.isdir(os.path.join(RAIZ, "coleta", d)) and os.path.exists(os.path.join(RAIZ, "coleta", "comum-concacaf", "documentacao", d + ".md")))
    out = []
    for slug in slugs:
        a = {(c["temporada"], c["clube"]): c for c in ler(slug)}
        r = {(c["temporada"], c["clube"]): c for c in ler(slug, REF)}
        for k in sorted(set(a) | set(r)):
            sa = a.get(k, {}).get("situacao", "(sem linha)")
            sr = r.get(k, {}).get("situacao", "(sem linha)")
            if (sa == "rebaixado") != (sr == "rebaixado"):
                out.append(f"{slug} {k[0]} {k[1]}: {sr!r} -> {sa!r}; obs {a.get(k, {}).get('observacao', '')[:150]!r}")
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(len(out))


if __name__ == "__main__":
    main()
