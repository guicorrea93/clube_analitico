"""Casa as linhas de uma tabela publicada (RSSSF) com as linhas de outra (a da Wikipédia, que já tem o clube).

Revisão de 03/12/2026 (POL1-002, CYP1-001, CL4-037): nunca pela posição. Primeiro pelo nome (o cadastro reconhece o nome
da RSSSF como o clube da linha); depois, para o que sobrar, pelos números (V, E, D, GP, GC) quando só uma linha de cada
lado os tem; uma linha só sobrando de cada lado casa por eliminação; linhas com os números idênticos dos dois lados casam
entre si (a conferência dá o mesmo). Se ainda sobrar linha sem par, devolve None: a tabela não é conferida (melhor que
conferir com a errada), e os nomes que sobraram vão para `faltam`.

"casado_por" diz como cada linha casou. Só "nome", "numeros" e "eliminacao" podem virar apelido do clube (nomes_fonte):
"numeros_iguais" e "numeros_outro" (o cadastro lê o nome como outro clube: pol-1 1948, "Górnik Radlin") não.
"""
from __future__ import annotations

from typing import Callable

APELIDO_OK = {"nome", "numeros", "eliminacao"}


def casar(rs: list[dict], ativos: list[dict], clubes_do_nome: Callable[[str], set],
          num_rs: Callable[[dict], list], num_wiki: Callable[[dict], list],
          faltam: list | None = None) -> list[dict] | None:
    """rs: linhas da RSSSF (com "nome"); ativos: linhas da Wikipédia (com "clube"). clubes_do_nome(nome) -> as chaves que o
    nome pode ser (o clube e a família dele)."""
    if not rs or len(rs) != len(ativos):
        return None
    par: dict[int, tuple[dict, str]] = {}
    livres = list(ativos)
    for i, x in enumerate(rs):
        possiveis = clubes_do_nome(x["nome"]) or set()
        cand = [y for y in livres if y["clube"] in possiveis]
        if len(cand) == 1:
            par[i] = (cand[0], "nome")
            livres.remove(cand[0])
    # nome que o cadastro reconhece como outro clube (fora da tabela): só pelos números, e sem virar apelido
    outro = {i for i in range(len(rs)) if i not in par and clubes_do_nome(rs[i]["nome"])}
    sobra = [i for i in range(len(rs)) if i not in par]
    for i in sobra:
        n = num_rs(rs[i])
        cand = [y for y in livres if num_wiki(y) == n]
        if len(cand) == 1 and sum(num_rs(rs[k]) == n for k in sobra) == 1:
            par[i] = (cand[0], "numeros_outro" if i in outro else "numeros")
            livres.remove(cand[0])
    sobra = [i for i in range(len(rs)) if i not in par]
    if len(sobra) == 1 and len(livres) == 1 and sobra[0] not in outro:
        par[sobra[0]] = (livres[0], "eliminacao")
        sobra = []
    if sobra and not (set(sobra) & outro) and \
            len({tuple(num_rs(rs[i])) for i in sobra} | {tuple(num_wiki(y)) for y in livres}) == 1:
        for i, y in zip(sobra, list(livres)):
            par[i] = (y, "numeros_iguais")
        sobra = []
    if sobra:
        if faltam is not None:
            faltam.extend(rs[i]["nome"] for i in sobra)
        return None
    return [dict(x, clube=par[i][0]["clube"], casado_por=par[i][1]) for i, x in enumerate(rs)]
