"""IU1 (3ª reconferência do inventário, 30/12/2026): compara cdedbc9c2 e 75a286c18.

Só leitura (git show). Uso: python -I diff_reconf3.py <saida.txt>
1. competicoes.csv: linhas que entraram, saíram ou mudaram (campo a campo); colunas por linha.
2. ordem-de-importancia.csv: toda troca de camada (e de linha), por par (velha, nova); colunas por linha.
3. parte_de que aponta para id inexistente; slug de pacote sem linha.
"""
import csv
import io
import subprocess
import sys
from collections import Counter, defaultdict

REPO = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
A, B = "cdedbc9c2", "75a286c18"


def txt(commit, arq):
    return subprocess.run(["git", "-C", REPO, "show", f"{commit}:{arq}"], capture_output=True, check=True).stdout.decode("utf-8")


def colunas(t):
    rd = csv.reader(io.StringIO(t), delimiter=";")
    cab = next(rd)
    ruins = [(i + 2, len(r)) for i, r in enumerate(rd) if len(r) != len(cab)]
    return len(cab), ruins


def ler(t):
    return list(csv.DictReader(io.StringIO(t), delimiter=";"))


def main():
    out = open(sys.argv[1], "w", encoding="utf-8")
    for arq in ("docs/inventario/competicoes.csv", "docs/inventario/ordem-de-importancia.csv"):
        for c in (A, B):
            n, ruins = colunas(txt(c, arq))
            out.write(f"{c} {arq}: {n} colunas; linhas com outro número: {ruins[:20]} (total {len(ruins)})\n")
    ca = {x["id"]: x for x in ler(txt(A, "docs/inventario/competicoes.csv"))}
    cb_l = ler(txt(B, "docs/inventario/competicoes.csv"))
    cb = {x["id"]: x for x in cb_l}
    out.write(f"\ncompeticoes: {len(ca)} -> {len(cb)}; ids repetidos em B: "
              f"{[k for k, v in Counter(x['id'] for x in cb_l).items() if v > 1]}\n")
    out.write(f"partes (parte_de preenchido): {sum(1 for x in ca.values() if x['parte_de'])} -> "
              f"{sum(1 for x in cb.values() if x['parte_de'])}\n")
    out.write("\n== saíram\n")
    for i in ca:
        if i not in cb:
            x = ca[i]
            out.write(f"  {i} | {x['nome']} | {x['inicio']}-{x['fim']} slug={x['slug']} parte_de={x['parte_de']}\n")
    out.write("\n== entraram\n")
    for i in cb:
        if i not in ca:
            x = cb[i]
            out.write(f"  {i} | {x['nome']} | {x['inicio']}-{x['fim']} div={x['divisao']} slug={x['slug']} parte_de={x['parte_de']}\n")
    out.write("\n== mudaram\n")
    for i in cb:
        if i in ca and ca[i] != cb[i]:
            out.write(f"  {i}\n")
            for k in cb[i]:
                if ca[i][k] != cb[i][k]:
                    out.write(f"     {k}: {ca[i][k]!r}\n       -> {cb[i][k]!r}\n")
    # pais referenciados
    out.write("\n== parte_de sem pai em B\n")
    for x in cb.values():
        if x["parte_de"] and x["parte_de"] not in cb:
            out.write(f"  {x['id']} -> {x['parte_de']}\n")
    # ids antigos citados em observacao/relacao
    sumidos = [i for i in ca if i not in cb]
    out.write("\n== ids que sumiram citados em algum campo de B\n")
    for x in cb.values():
        s = " ".join(x.values())
        for i in sumidos:
            if i in s:
                out.write(f"  {x['id']} cita {i}\n")
    # ordem
    oa = {x["id"]: x for x in ler(txt(A, "docs/inventario/ordem-de-importancia.csv"))}
    ob = {x["id"]: x for x in ler(txt(B, "docs/inventario/ordem-de-importancia.csv"))}
    out.write(f"\nordem: {len(oa)} -> {len(ob)}\n")
    g = defaultdict(list)
    for i, n in ob.items():
        v = oa.get(i)
        if not v:
            g[("nova", n["camada"])].append(n)
        elif v["camada"] != n["camada"]:
            g[(v["camada"], n["camada"])].append(n)
    for i, v in oa.items():
        if i not in ob:
            g[(v["camada"], "saiu")].append(v)
    for k in sorted(g, key=str):
        out.write(f"== camada {k}: {len(g[k])}\n")
        for x in g[k]:
            out.write(f"  {x['conf']} {x['pos_conf']} {x['pais']} {x['id']} | {x['nome']} | div {x['divisao']} {x['escopo']} "
                      f"{x['tipo']} {x['inicio']}-{x['fim']} {x['situacao']} {x['coleta']} marca={x['marca']}\n")
    # outras colunas da ordem que mudaram, além de pos_conf/camada/nome_camada
    out.write("\n== ordem: outras colunas mudadas (fora pos_conf, camada, nome_camada, pos_pais)\n")
    for i, n in ob.items():
        v = oa.get(i)
        if v:
            d = [k for k in n if k not in ("pos_conf", "camada", "nome_camada", "pos_pais") and n[k] != v[k]]
            if d:
                out.write(f"  {i}: " + "; ".join(f"{k}: {v[k]!r} -> {n[k]!r}" for k in d) + "\n")
    # ids da ordem x competicoes
    lista_b = set(ob)
    out.write(f"\nids da ordem que não estão no competicoes B: {[i for i in lista_b if i not in cb][:20]}\n")
    out.write(f"linhas sem parte_de do competicoes B fora da ordem: "
              f"{[i for i, x in cb.items() if not x['parte_de'] and i not in lista_b][:30]}\n")
    out.write(f"partes na ordem: {[i for i in lista_b if cb.get(i, {}).get('parte_de')][:20]}\n")
    out.close()


if __name__ == "__main__":
    main()
