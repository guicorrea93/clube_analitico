"""Junta os CSVs brutos das frentes de pesquisa (docs/inventario/brutos/*.csv) em docs/inventario/competicoes.csv.
As relações (repetidas, partes de outra competição, turnos, slugs à mão) ficam em relacoes_inventario.py, por país.
O Brasil (etapa 0) guarda as regras próprias de slug e de id; os outros países usam as gerais:
  - slug: a liga nacional da divisão N vira <pais>-N quando o pacote existe no projeto; o resto, à mão em SLUGS;
  - id: <pais>-<uf ou 3 letras do escopo>-<nome>.
Uso (na raiz do clube_analitico): python -X utf8 futebol/juntar_inventario.py"""
import csv
import json
import re
import sqlite3
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

PASTA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("docs/inventario/brutos")
SAIDA = Path("docs/inventario/competicoes.csv")
CAMPOS = ["pais", "escopo", "uf", "nome", "divisao", "tipo", "inicio", "fim", "situacao", "observacao", "fonte"]
ORDEM_ARQ = ["bra-nacional", "bra-sp", "bra-rj-mg-es", "bra-sul", "bra-nordeste", "bra-norte", "bra-centro-oeste"]
COM_UF = ("estadual", "local")   # escopos em que a subdivisão (uf) faz parte da identidade da linha
RAIZ = Path(__file__).resolve().parents[1]


def chave(nome: str) -> str:
    n = unicodedata.normalize("NFD", nome.lower())
    n = "".join(c for c in n if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", n).strip()


def slugs_do_projeto() -> set[str]:
    """Slugs que já existem: pacotes de coleta (data/coleta/*/pacote) e competições do banco (só leitura)."""
    s = {json.loads(f.read_text(encoding="utf-8"))["slug"] for f in (RAIZ / "data" / "coleta").glob("*/pacote/competicao.json")}
    db = RAIZ / "db" / "futebol.db"
    if db.exists():
        s |= {x for (x,) in sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True).execute("SELECT slug FROM competicao")}
    return s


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
    sys.path.insert(0, str(Path(__file__).parent))
    from relacoes_inventario import REPETIDAS, PARTES, PAI_DO_TURNO, SLUGS
    todas, vistos = [], {}
    arqs = sorted(PASTA.glob("*.csv"), key=lambda f: (ORDEM_ARQ.index(f.stem) if f.stem in ORDEM_ARQ else 99, f.stem))
    # país por país (o Brasil primeiro); subdivisões antes da frente nacional na deduplicação: um amistoso que a
    # frente nacional também listou fica no estado dele
    pais_arq = lambda f: f.stem.split("-")[0]
    for f in sorted(arqs, key=lambda f: (pais_arq(f) != "bra", pais_arq(f), f.stem.endswith("-nacional"))):
        ls = ler(f)
        print(f"{f.name}: {len(ls)}")
        for x in ls:
            k = (x["pais"], chave(x["nome"]), x["uf"] if x["escopo"] in COM_UF else "")
            k_solto = (x["pais"], chave(x["nome"]))
            if k in vistos or (x["escopo"] != "estadual" and x["tipo"] == "amistoso" and k_solto in vistos):
                if x["pais"] != "BRA":   # nos países novos, avisa: pode ser uma competição diferente com o mesmo nome
                    print(f"  repetida tirada (mesmo nome): {f.name} {x['pais']} {x['escopo']} {x['uf']} {x['nome']}")
                continue
            vistos[k] = vistos[k_solto] = True
            todas.append(x)
    existe = slugs_do_projeto()
    a_mao = set()   # id() das linhas com slug dado à mão
    filhos = {(pais, uf, f) for pais, ps in PARTES.items() for uf, f, *_ in ps}
    for x in todas:
        uf = x["uf"] if x["escopo"] in COM_UF else ""
        mao = SLUGS.get(x["pais"], {})
        if (uf, x["nome"]) in mao:
            slug = mao[(uf, x["nome"])]
            a_mao.add(id(x))
        elif x["pais"] == "BRA":   # regra da etapa 0: a 1ª e a 2ª divisão de cada estado, mesmo sem pacote ainda
            slug = f"bra-{uf.lower()}-{x['divisao']}" if (x["escopo"] == "estadual" and x["divisao"] in ("1", "2")
                                                         and x["tipo"] == "liga" and uf) else ""
        else:   # a liga nacional da divisão N é <pais>-N, se o pacote existe e a linha não é parte de outra
            slug = f"{x['pais'].lower()}-{x['divisao']}" if (x["escopo"] == "nacional" and x["tipo"] == "liga" and
                                                             x["divisao"].isdigit() and (x["pais"], uf, x["nome"]) not in filhos) else ""
            slug = slug if slug in existe else ""
        x["slug"] = slug
    # países novos: se várias linhas pedem o mesmo slug, fica a dada à mão, depois a ativa, depois a mais antiga
    # (e não a primeira lida: o Campeonato Nacional de 1918 não pode tirar o col-1 da Primera A)
    grupos = defaultdict(list)
    for x in todas:
        if x["pais"] != "BRA" and x["slug"]:
            grupos[x["slug"]].append(x)
    for xs in grupos.values():
        fica = min(xs, key=lambda x: (id(x) not in a_mao, x["fim"] != "atual", int(x["inicio"]) if x["inicio"].isdigit() else 9999))
        for x in xs:
            if x is not fica:
                x["slug"] = ""
    # uma linha de divisão 1/2 por UF fica com o slug; as paralelas (dissidências) não
    usados = set()
    for x in todas:
        if x["slug"] in usados or (x["slug"].startswith("bra-") and x["escopo"] == "estadual" and
                                   any(w in chave(x["nome"]) for w in ("dissid", " da ", "paralel", "lpf", "laf", "apea", "amea", "lmdt", "lcf", "afrj", "amet", "ameg", "acd", "amsa", "cbd", "liga atletica", "fase estadual", "amador", "profissionais", "citadino"))):
            x["slug"] = ""
        if x["slug"]:
            usados.add(x["slug"])
    # repetidas: sai a cópia, a nota vai para a que fica
    def achar(pais: str, uf: str, nome: str) -> dict:
        ach = [x for x in todas if x["pais"] == pais and x["nome"] == nome
               and (x["uf"] == uf or (not uf and x["escopo"] not in COM_UF))]
        assert len(ach) == 1, (pais, uf, nome, len(ach))
        return ach[0]
    for pais, reps in REPETIDAS.items():
        for (esc_, nome), (uf, fica, nota) in reps.items():
            sai = [x for x in todas if x["pais"] == pais and x["escopo"] == esc_ and x["nome"] == nome]
            assert len(sai) == 1, (pais, nome, len(sai))
            todas.remove(sai[0])
            if nota:
                alvo = achar(pais, uf, fica)
                alvo["observacao"] = " / ".join(filter(None, (alvo["observacao"], nota)))
    for x in todas:
        base = (x["uf"] or x["escopo"][:3]).lower() + "-" + chave(x["nome"]).replace(" ", "-")
        x["id"] = base if x["pais"] == "BRA" else f"{x['pais'].lower()}-{base}"
        x["parte_de"] = x["relacao"] = ""
    ids = defaultdict(list)
    for x in todas:
        ids[x["id"]].append(x["nome"])
    assert len(ids) == len(todas), "id repetido: " + str({k: v for k, v in ids.items() if len(v) > 1})
    for pais, ps in PARTES.items():
        for uf, filho, pai, rel, coberto, *uf_pai in ps:   # 6º campo opcional: a uf do pai, se for outra ("" = nacional)
            f, p = achar(pais, uf, filho), achar(pais, uf_pai[0] if uf_pai else uf, pai)
            f["parte_de"], f["relacao"] = p["id"], rel
            f["slug"] = p["slug"] if coberto else ""
    # pai padrão do turno: a 1ª divisão da subdivisão (ou a nacional), de preferência a do slug <pais>-<uf>-1 ou <pais>-1;
    # nos países novos, o turno com divisão vai para a liga dessa divisão (o Torneo I da Primera B colombiana, na 2ª)
    def principal_de(pais: str, escopo: str, uf: str, div: str = "1"):
        cands = [x for x in todas if x["pais"] == pais and x["tipo"] == "liga" and x["divisao"] == div and not x["parte_de"]
                 and (x["uf"] == uf and x["escopo"] in COM_UF if uf else x["escopo"] == escopo)]
        alvo = f"{pais}-{uf}-{div}".lower() if uf else f"{pais}-{div}".lower()
        return next((x for x in cands if x["slug"] == alvo), None) if pais == "BRA" else \
            next((x for x in cands if x["slug"] == alvo), cands[0] if cands else None)
    for x in todas:   # turno: título dentro do campeonato, não campeonato à parte
        if x["tipo"] == "turno" and not x["parte_de"] and x["escopo"] in COM_UF + ("nacional",):
            uf = x["uf"] if x["escopo"] in COM_UF else ""
            mao = PAI_DO_TURNO.get(x["pais"], {})
            pai = achar(x["pais"], uf, mao[(uf, x["nome"])]) if (uf, x["nome"]) in mao else principal_de(
                x["pais"], x["escopo"], uf, x["divisao"] if x["pais"] != "BRA" and x["divisao"].isdigit() else "1")
            assert pai, f"turno sem pai: {x['pais']} {uf} {x['nome']} (ponha em PAI_DO_TURNO)"
            x["parte_de"] = pai["id"]
            x["relacao"] = (f"Turno ou título interno do {pai['nome']}; não é campeonato à parte." if x["pais"] == "BRA" else
                            f"Turno ou título interno ({pai['nome']}); não é campeonato à parte.")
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
    # para conferir à mão: o slug dos países novos contra o nome do pacote, e o mesmo nome em escopos ou subdivisões diferentes
    for x in todas:
        if x["pais"] != "BRA" and x["slug"] and not x["parte_de"]:
            j = RAIZ / "data" / "coleta" / x["slug"] / "pacote" / "competicao.json"
            nome = json.loads(j.read_text(encoding="utf-8")).get("nome", "?") if j.exists() else "(só no banco)"
            print(f"  slug {x['slug']}: {x['nome']} = pacote {nome}")
    iguais = defaultdict(list)
    for x in todas:
        if x["pais"] != "BRA":
            iguais[(x["pais"], chave(x["nome"]))].append(f"{x['escopo']} {x['uf']}".strip())
    for (pais, nome), onde in iguais.items():
        if len(onde) > 1:
            print(f"  conferir se é repetida: {pais} {nome}: {onde}")


if __name__ == "__main__":
    main()
