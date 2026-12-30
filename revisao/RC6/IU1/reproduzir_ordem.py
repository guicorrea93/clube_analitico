"""IU1 (3ª reconferência, 30/12/2026; cópia do IT2/reproduzir_ordem.py): refaz a ordem com o código do commit (75a286c18) numa pasta de rascunho e compara.

Só leitura no repositório (git show). Copia montar_inventario.py e relacoes_inventario.py do commit para <rascunho>/futebol/,
aponta PASTA para <rascunho>, usa o competicoes.csv do commit e a coluna coleta da ordem do commit como "sit" (os pacotes do
disco podem ter mudado depois). Escreve <rascunho>/ordem-de-importancia.csv e diz quantas linhas diferem da do commit.
Uso: python -I reproduzir_ordem.py <rascunho> [commit]
"""
import csv
import importlib.util
import io
import subprocess
import sys
from pathlib import Path

REPO = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
C = sys.argv[2] if len(sys.argv) > 2 else "75a286c18"


def show(arq: str) -> str:
    return subprocess.run(["git", "-C", REPO, "show", f"{C}:{arq}"], capture_output=True, check=True).stdout.decode("utf-8")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    rasc = Path(sys.argv[1])
    (rasc / "futebol").mkdir(parents=True, exist_ok=True)
    for a in ("montar_inventario.py", "relacoes_inventario.py"):
        (rasc / "futebol" / a).write_text(show(f"futebol/{a}"), encoding="utf-8")
    spec = importlib.util.spec_from_file_location("mi", rasc / "futebol" / "montar_inventario.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.ROOT, m.PASTA = rasc, rasc
    oficial = list(csv.DictReader(io.StringIO(show("docs/inventario/ordem-de-importancia.csv")), delimiter=";"))
    coleta = {x["id"]: x["coleta"] for x in oficial}
    linhas = list(csv.DictReader(io.StringIO(show("docs/inventario/competicoes.csv")), delimiter=";"))
    for x in linhas:
        x["sit"] = "temos" if coleta.get(x["id"]) == "temos" else "falta"
        x["conf"] = m.CONFEDERACAO.get(x["pais"], x["pais"])
    m.escrever_ordem(linhas)
    novo = list(csv.DictReader(open(rasc / "ordem-de-importancia.csv", encoding="utf-8"), delimiter=";"))
    campos = ["conf", "pos_conf", "camada", "nome_camada", "marca", "id"]
    dif = [(a, b) for a, b in zip(oficial, novo) if any(a[k] != b[k] for k in campos)]
    print(f"linhas: commit {len(oficial)}, refeita {len(novo)}, diferentes {len(dif)}")
    for a, b in dif[:20]:
        print(" ", {k: (a[k], b[k]) for k in campos if a[k] != b[k]})


if __name__ == "__main__":
    main()
