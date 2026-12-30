"""IT2 (2ª reconferência do inventário, 30/12/2026): compara a camada de cada linha da ordem no e7eb66540 e no cdedbc9c2.

Só leitura (git show). Uso: python -I comparar_camadas.py <saida.txt>
Mapa esperado das camadas velhas para as novas: 1-7 iguais, 8->9, 9->10, 10->11, 11->12, 12->13 (ou 8 pela D-298),
13->14, 14->15, 15->16. Lista toda linha que fugiu do mapa, agrupada pelo par (velha, nova).
"""
import csv
import io
import subprocess
import sys
from collections import Counter, defaultdict

REPO = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
MAPA = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 9, 9: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15, 15: 16}


def ler(commit: str, arq: str = "docs/inventario/ordem-de-importancia.csv"):
    txt = subprocess.run(["git", "-C", REPO, "show", f"{commit}:{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(txt), delimiter=";"))


def main() -> None:
    velho = {x["id"]: x for x in ler("e7eb66540")}
    novo = {x["id"]: x for x in ler("cdedbc9c2")}
    out = open(sys.argv[1], "w", encoding="utf-8")
    grupos = defaultdict(list)
    for i, n in novo.items():
        v = velho.get(i)
        if not v:
            grupos[("nova", n["camada"])].append(n)
            continue
        cv, cn = int(v["camada"]), int(n["camada"])
        if MAPA[cv] != cn:
            grupos[(cv, cn)].append(n)
    for i, v in velho.items():
        if i not in novo:
            grupos[(v["camada"], "saiu")].append(v)
    for k in sorted(grupos, key=str):
        xs = grupos[k]
        out.write(f"== {k}: {len(xs)}\n")
        for x in xs:
            out.write(f"  {x['conf']} {x['pos_conf']} {x['id']} | {x['nome']} | div {x['divisao']} {x['escopo']} {x['tipo']} "
                      f"{x['inicio']}-{x['fim']} {x['situacao']} {x['coleta']} marca={x['marca']}\n")
    # contagem por camada e confederação
    c = Counter((x["conf"], x["camada"]) for x in novo.values())
    out.write("\n== contagem nova por conf/camada\n")
    for conf in sorted({k[0] for k in c}):
        out.write(conf + ": " + ", ".join(f"{cam}:{c[(conf, cam)]}" for cam in sorted({k[1] for k in c if k[0] == conf}, key=int)) + "\n")
    out.close()


if __name__ == "__main__":
    main()
