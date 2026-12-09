"""Conferência do pacote de uma liga (revisão de 03/12/2026, item 4 de "Antes da próxima coleta").

1. Clube que jogou na fase de liga e não está na classificação final da edição (o que escondeu o W Connection, o S.U.B.T.,
   o Vancouver 86ers e outros: linha de tabela descartada pelo leitor).
2. Linha de tabela da página ("N.Nome  J V E D GP-GC P") que nenhuma tabela lida aproveitou: o nome não aparece entre os
   nomes lidos daquela página (tabelas_publicadas.csv). Pode ser tabela de outra divisão, que a coleta deixa de fora de
   propósito; a lista é para olhar, não é erro por si.

Edição com "jogos incompletos" ou "só a tabela" em edicoes.csv (formato/observação) não entra no item 1: a classificação é a
da página e pode não ter todos os clubes dos jogos conhecidos.

Uso (da raiz do clube_analitico): python coleta/comum-concacaf/conferir_pacote.py jam-1 [--todas]
Sai com código 1 se o item 1 achar algum clube (para o importar.py ou o testar_carga.py pararem).
"""
from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rsssf_concacaf  # noqa: E402

_TAB_SOLTA = re.compile(r"^\s*\d{1,2}\s*[.)]?\s*(?P<nome>[A-Za-zÀ-ÿ0-9'’&.()\-?, ]+?)\s+\d{1,3}\s+\d{1,3}\s+\d{1,3}\s+\d{1,3}\s+\d{1,3}\s*[-:]\s*\d{1,3}")


def _ler(p: Path) -> list[dict]:
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def clubes_fora(slug: str) -> list[tuple[str, str, int]]:
    """[(temporada, clube, jogos na fase de liga)] de quem jogou e não está na classificação."""
    pac = RAIZ / "data" / "coleta" / slug / "pacote"
    eds = {e["temporada"]: e for e in _ler(pac / "edicoes.csv")}
    liga = defaultdict(set)
    for f in _ler(pac / "fases.csv"):
        if f["tipo"] == "liga":
            liga[f["temporada"]].add(f["fase"])
    classif = defaultdict(set)
    for c in _ler(pac / "classificacao_final.csv"):
        classif[c["temporada"]].add(c["clube"])
    jogos = defaultdict(lambda: defaultdict(int))
    for p in _ler(pac / "partidas.csv"):
        if p["fase"] in liga[p["temporada"]] and p["resultado_especial"] not in ("n/p", "anulado"):
            for c in (p["mandante"], p["visitante"]):
                jogos[p["temporada"]][c] += 1
    saida = []
    for t, js in jogos.items():
        e = eds.get(t, {})
        if not classif[t] or re.search(r"incomplet|só a tabela|parte dos jogos", (e.get("formato", "") + " " + e.get("observacao", "")), re.I):
            continue
        for c, n in sorted(js.items()):
            if c not in classif[t]:
                saida.append((t, c, n))
    return saida


def linhas_soltas(slug: str) -> list[tuple[str, int, str]]:
    """[(página, linha, texto)] das linhas com cara de tabela cujo nome não foi lido em nenhuma tabela daquela página."""
    pac = RAIZ / "data" / "coleta" / slug / "pacote"
    nomes = defaultdict(set)
    for r in _ler(pac / "tabelas_publicadas.csv"):
        m = re.search(r"\(([\w-]+)", r["fonte"])
        if m:
            nomes[m.group(1)].add(rsssf_concacaf.chave(r["nome_fonte"]))
    saida = []
    for pag, ns in sorted(nomes.items()):
        arq = RAIZ / "data" / "coleta" / slug / "rsssf" / f"{pag}.html"
        if not arq.exists():
            continue
        # blocos de linhas de tabela seguidas (traços no meio não cortam); só conta o bloco de que alguma linha foi lida
        # (tabela de outra divisão, inteira fora, é escolha da coleta)
        bloco: list[tuple[int, str, bool]] = []
        for i, l in enumerate(rsssf_concacaf.texto(arq) + [""]):
            m = _TAB_SOLTA.match(l)
            if m:
                k = rsssf_concacaf.chave(re.sub(r"\([^)]*\)?", "", m.group("nome")))
                p1 = next((w for w in k.split() if len(w) >= 4 and not w.isdigit()), "")   # "Royal'95" x "Royal Ninety-Five"
                lida = bool(k) and any(k in n or n in k or (p1 and p1 in n.split()) for n in ns if n)
                bloco.append((i, l.strip(), lida))
                continue
            if re.match(r"^\s*[-=_ ]+$", l) and l.strip() and bloco:
                continue
            if sum(x[2] for x in bloco) * 2 > len(bloco):   # a maior parte da tabela foi lida
                saida += [(pag, x[0], x[1]) for x in bloco if not x[2]]
            bloco = []
    return saida


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    slug = sys.argv[1]
    fora = clubes_fora(slug)
    soltas = linhas_soltas(slug)
    print(f"{slug}: {len(fora)} clube(s) jogaram na fase de liga e não estão na classificação; "
          f"{len(soltas)} linha(s) de tabela da página não lidas")
    for t, c, n in fora:
        print(f"   FORA DA CLASSIFICAÇÃO  {t}: {c} ({n} jogos)")
    for pag, i, l in soltas[: None if "--todas" in sys.argv else 15]:
        print(f"   linha não lida  {pag}:{i}  {l[:90]}")
    if len(soltas) > 15 and "--todas" not in sys.argv:
        print(f"   ... (+{len(soltas) - 15}; --todas para ver)")
    sys.exit(1 if fora else 0)


if __name__ == "__main__":
    main()
