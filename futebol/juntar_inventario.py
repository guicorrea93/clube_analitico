"""Junta os CSVs brutos das frentes de pesquisa (docs/inventario/brutos/*.csv) em docs/inventario/competicoes.csv.
As relações (repetidas, partes de outra competição, turnos) ficam em relacoes_inventario.py.
Uso (na raiz do clube_analitico): python -X utf8 futebol/juntar_inventario.py"""
import csv
import re
import sys
import unicodedata
from pathlib import Path

PASTA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("docs/inventario/brutos")
SAIDA = Path("docs/inventario/competicoes.csv")
CAMPOS = ["pais", "escopo", "uf", "nome", "divisao", "tipo", "inicio", "fim", "situacao", "observacao", "fonte"]
ORDEM_ARQ = ["bra-nacional", "bra-sp", "bra-rj-mg-es", "bra-sul", "bra-nordeste", "bra-norte", "bra-centro-oeste"]
# o que o projeto já tem (pais, escopo, uf, divisão, tipo) -> slug
SLUGS = {("nacional", "", "1", "liga"): "bra-serie-a", ("nacional", "", "2", "liga"): "bra-serie-b",
         ("nacional", "", "3", "liga"): "bra-serie-c", ("nacional", "", "4", "liga"): "bra-serie-d"}
POR_NOME = {"copa do brasil": "bra-copa-do-brasil"}


def chave(nome: str) -> str:
    n = unicodedata.normalize("NFD", nome.lower())
    n = "".join(c for c in n if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", n).strip()


def ler(f: Path) -> list[dict]:
    linhas = []
    for i, bruta in enumerate(f.read_text(encoding="utf-8-sig").splitlines()):
        if not bruta.strip() or bruta.startswith("pais;") or bruta.startswith("```"):
            continue
        p = bruta.split(";")
        if len(p) < 11:
            print(f"  {f.name}:{i + 1}: {len(p)} campos, pulada: {bruta[:80]}")
            continue
        # observação com ";" dentro: os 9 primeiros campos, a fonte no fim e o resto é a observação
        x = dict(zip(CAMPOS[:9], (c.strip() for c in p[:9])))
        x["observacao"] = " / ".join(c.strip() for c in p[9:-1])
        x["fonte"] = p[-1].strip()
        linhas.append(x)
    return linhas


def main() -> None:
    todas, vistos = [], {}
    arqs = sorted(PASTA.glob("*.csv"), key=lambda f: ORDEM_ARQ.index(f.stem) if f.stem in ORDEM_ARQ else 99)
    # estaduais primeiro na deduplicação: um amistoso que a frente nacional também listou fica no estado dele
    for f in sorted(arqs, key=lambda f: f.stem == "bra-nacional"):
        ls = ler(f)
        print(f"{f.name}: {len(ls)}")
        for x in ls:
            k = (x["pais"], chave(x["nome"]), x["uf"] if x["escopo"] == "estadual" else "")
            k_solto = (x["pais"], chave(x["nome"]))
            if k in vistos or (x["escopo"] != "estadual" and x["tipo"] == "amistoso" and k_solto in vistos):
                continue
            vistos[k] = vistos[k_solto] = True
            todas.append(x)
    for x in todas:
        uf = x["uf"] if x["escopo"] == "estadual" else ""
        slug = SLUGS.get((x["escopo"], uf, x["divisao"], x["tipo"])) or POR_NOME.get(chave(x["nome"]), "")
        if x["escopo"] == "estadual" and x["divisao"] in ("1", "2") and x["tipo"] == "liga" and uf:
            slug = slug or f"bra-{uf.lower()}-{x['divisao']}"
        x["slug"] = slug
    # uma linha de divisão 1/2 por UF fica com o slug; as paralelas (dissidências) não
    usados = set()
    for x in todas:
        if x["slug"] in usados or (x["slug"].startswith("bra-") and x["escopo"] == "estadual" and
                                   any(w in chave(x["nome"]) for w in ("dissid", " da ", "paralel", "lpf", "laf", "apea", "amea", "lmdt", "lcf", "afrj", "amet", "ameg", "acd", "amsa", "cbd", "liga atletica", "fase estadual", "amador", "profissionais", "citadino"))):
            x["slug"] = ""
        if x["slug"]:
            usados.add(x["slug"])
    sys.path.insert(0, str(Path(__file__).parent))
    from relacoes_inventario import REPETIDAS, PARTES, PAI_DO_TURNO
    # repetidas: sai a cópia, a nota vai para a que fica
    def achar(uf: str, nome: str) -> dict:
        ach = [x for x in todas if x["nome"] == nome and (x["uf"] == uf or (not uf and x["escopo"] != "estadual"))]
        assert len(ach) == 1, (uf, nome, len(ach))
        return ach[0]
    for (esc_, nome), (uf, fica, nota) in REPETIDAS.items():
        sai = [x for x in todas if x["escopo"] == esc_ and x["nome"] == nome]
        assert len(sai) == 1, nome
        todas.remove(sai[0])
        if nota:
            alvo = achar(uf, fica)
            alvo["observacao"] = " / ".join(filter(None, (alvo["observacao"], nota)))
    for x in todas:
        x["id"] = (x["uf"] or x["escopo"][:3]).lower() + "-" + chave(x["nome"]).replace(" ", "-")
        x["parte_de"] = x["relacao"] = ""
    assert len({x["id"] for x in todas}) == len(todas), "id repetido"
    for uf, filho, pai, rel, coberto in PARTES:
        f, p = achar(uf, filho), achar(uf, pai)
        f["parte_de"], f["relacao"] = p["id"], rel
        f["slug"] = p["slug"] if coberto else ""
    principal = {x["uf"]: x for x in todas if x["escopo"] == "estadual" and x["slug"] == f"bra-{x['uf'].lower()}-1"}
    for x in todas:   # turno: título dentro do campeonato, não campeonato à parte
        if x["tipo"] == "turno" and not x["parte_de"] and x["escopo"] == "estadual":
            pai = achar(x["uf"], PAI_DO_TURNO[(x["uf"], x["nome"])]) if (x["uf"], x["nome"]) in PAI_DO_TURNO else principal[x["uf"]]
            x["parte_de"] = pai["id"]
            x["relacao"] = f"Turno ou título interno do {pai['nome']}; não é campeonato à parte."
    # fora do inventário (decisão do Guilherme, 23/12/2026): amistosos e torneios de convite, e campeonatos amadores.
    # Fica a amadora que é parte de outra (o amador da FPFA homologado como A2); sai junto o que era parte de uma que saiu
    fora = {x["id"] for x in todas if x["tipo"] in ("amistoso", "amador") and not x["parte_de"]}
    while True:
        filhos = {x["id"] for x in todas if x["parte_de"] in fora} - fora
        if not filhos:
            break
        fora |= filhos
    print(f"fora (amistosos, amadores e partes deles): {len(fora)}")
    todas = [x for x in todas if x["id"] not in fora]
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with open(SAIDA, "w", encoding="utf-8", newline="") as s:
        w = csv.DictWriter(s, fieldnames=["id"] + CAMPOS + ["slug", "parte_de", "relacao"], delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(todas)
    print(f"{SAIDA}: {len(todas)} competições; com slug: {sorted(usados)}")


if __name__ == "__main__":
    main()
