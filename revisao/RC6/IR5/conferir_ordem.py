"""Reconferência IR5 (30/12/2026): a ordem do inventário no commit e7eb66540 contra o fc675a484.

Uso: python -X utf8 revisao/RC6/IR5/conferir_ordem.py <pasta_scratch>
Lê os arquivos pelo git (só leitura) e imprime as conferências usadas na reconferência:
- países sem copa na camada 4 e sem 1ª divisão na camada 3;
- 2ª divisão de subdivisão (camada 5) antes da 1ª da mesma subdivisão (camada 8);
- copas nacionais extintas que a observação chama de "copa principal" e ficaram na camada 12;
- mudanças de camada entre as duas versões e as linhas que saíram ou entraram.
"""
import collections
import csv
import io
import re
import subprocess
import sys

NOVO, VELHO = "e7eb66540", "fc675a484"


def ler(commit: str, arq: str) -> list:
    txt = subprocess.run(["git", "show", f"{commit}:docs/inventario/{arq}"], capture_output=True, check=True).stdout
    return list(csv.DictReader(io.StringIO(txt.decode("utf-8")), delimiter=";"))


def main() -> None:
    o, old = ler(NOVO, "ordem-de-importancia.csv"), ler(VELHO, "ordem-de-importancia.csv")
    comp = {x["id"]: x for x in ler(NOVO, "competicoes.csv")}
    for conf in sorted({x["conf"] for x in o}):
        p3 = {x["pais"] for x in o if x["conf"] == conf and x["camada"] == "3"}
        p4 = {x["pais"] for x in o if x["conf"] == conf and x["camada"] == "4"}
        todos = {x["pais"] for x in o if x["conf"] == conf} - {conf}
        print(conf, "sem copa:", sorted(p3 - p4), "| sem camada 3:", sorted(todos - p3))
    topo = {}
    for x in o:
        if x["tipo"] == "liga" and x["divisao"] == "1" and x["fim"] == "atual" and x["escopo"] != "nacional":
            topo.setdefault((x["pais"], x["uf"]), x)
    for x in o:
        t = topo.get((x["pais"], x["uf"]))
        if x["camada"] == "5" and x["escopo"] != "nacional" and t:
            print("2ª antes da 1ª:", x["conf"], x["pos_conf"], x["nome"], "| 1ª", t["pos_conf"], t["camada"], t["nome"])
    for x in o:
        ob = comp[x["id"]]["observacao"]
        if x["camada"] == "12" and x["tipo"] == "copa" and re.search(r"copa principal|principal copa|a copa nacional", ob, re.I):
            print("copa principal de outra época:", x["conf"], x["pos_conf"], x["pais"], x["nome"], x["inicio"], x["fim"])
    novo = {x["id"]: x for x in o}
    print(collections.Counter((x["camada"], novo[x["id"]]["camada"] if x["id"] in novo else "-") for x in old))
    print("saíram:", sorted({x["id"] for x in old} - set(novo)))
    print("entraram:", sorted(set(novo) - {x["id"] for x in old}))


if __name__ == "__main__":
    main()
