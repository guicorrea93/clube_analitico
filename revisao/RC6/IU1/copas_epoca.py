"""IU1: as copas da camada 8 (COPA_EPOCA) e as copas nacionais extintas que ficaram na 13, no 75a286c18.

Só leitura. Uso: python -I copas_epoca.py <saida.txt>
Para cada copa da camada 8: a observação, a fonte e a copa da camada 4 do país. Para a camada 13: as copas com
'antecessora', 'sucessora', 'predecessor', 'substituiu' ou 'copa principal' na observação.
"""
import csv
import io
import re
import subprocess
import sys

REPO = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
B = "75a286c18"


def ler(arq):
    t = subprocess.run(["git", "-C", REPO, "show", f"{B}:{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t), delimiter=";"))


def main():
    comp = {x["id"]: x for x in ler("docs/inventario/competicoes.csv")}
    ordem = ler("docs/inventario/ordem-de-importancia.csv")
    c4 = {}
    for x in ordem:
        if x["camada"] == "4":
            c4.setdefault(x["pais"], []).append(x)
    out = open(sys.argv[1], "w", encoding="utf-8")
    out.write("== camada 8, copas\n")
    for x in ordem:
        if x["camada"] == "8" and x["tipo"] != "liga":
            c = comp[x["id"]]
            q = "; ".join(f"{y['nome']} ({y['inicio']}-{y['fim']})" for y in c4.get(x["pais"], []))
            out.write(f"\n* {x['conf']} {x['pos_conf']} {x['pais']} {x['id']} | {x['nome']} | {x['tipo']} {x['inicio']}-{x['fim']}"
                      f" {x['situacao']}\n  camada 4: {q}\n  obs: {c['observacao']}\n  fonte: {c['fonte']}\n")
    out.write("\n\n== camada 13, copas com palavra de sucessão\n")
    pal = re.compile(r"antecess|sucess|predecess|substitu|copa principal|precursor|unifica", re.I)
    for x in ordem:
        if x["camada"] == "13" and x["tipo"] != "liga":
            c = comp[x["id"]]
            if pal.search(c["observacao"]):
                q = "; ".join(f"{y['nome']} ({y['inicio']}-{y['fim']})" for y in c4.get(x["pais"], []))
                out.write(f"\n* {x['conf']} {x['pos_conf']} {x['pais']} {x['id']} | {x['nome']} | {x['escopo']} {x['tipo']}"
                          f" {x['inicio']}-{x['fim']}\n  camada 4: {q}\n  obs: {c['observacao']}\n")
    out.write("\n\n== camada 13, todas as copas nacionais (lista curta)\n")
    for x in ordem:
        if x["camada"] == "13" and x["tipo"] != "liga" and x["escopo"] == "nacional":
            out.write(f"  {x['conf']} {x['pos_conf']} {x['pais']} {x['id']} | {x['nome']} | {x['inicio']}-{x['fim']}\n")
    out.close()


if __name__ == "__main__":
    main()
