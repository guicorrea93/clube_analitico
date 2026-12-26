"""Ordem oficial da classificação: a trava "pontos fora de ordem", a escolha entre as tabelas que divergem e a D-247.

Revisão de 26/12/2026 (Europa lote 1: URS1-003, RUS1-001, RUS1-002, KAZ1-001, KAZ1-002, AZE1-002). Os importadores tiravam a
ordem sempre da tabela da Wikipédia en, mesmo quando a RSSSF e a Wikipédia ru davam outra (em 2006 o rus-1 tinha um clube
com 38 pontos à frente de um com 41). Aqui:

1. `fora_de_ordem(...)`: a trava do testar_carga.py. Acusa o clube que está acima de outro com MENOS pontos, quando os dois
   terminaram a temporada na mesma fase e no mesmo grupo de pontos corridos. Não acusa (casos legítimos):
   - fases ou grupos finais diferentes (D-02, ordem pela fase alcançada; D-74, tabela da última fase; grupo do título acima
     do grupo de rebaixamento);
   - a última fase dos dois é mata-mata (a final decide o 1º e o 2º, não os pontos);
   - números de jogos diferentes com a ordem certa nos pontos por jogo (temporada interrompida, D-247) ou o de baixo com a
     observação de excluído / desistente / anulado (vai para o fim da tabela, como o Vostok do kaz-1 de 2008);
   - o de baixo está "rebaixado" e o de cima não (rebaixamento fora de campo: posto no fim pela federação ou pela justiça,
     sem licença; Juventus 2005/06, Iraklis 2010/11) ou tem na observação "posto em último", "declassado"...;
   - observação "sem classificação oficial" (a soma das fases das eras antigas);
   - pontos iguais (o desempate é por confronto, saldo, gols: não é "fora de ordem");
   - as exceções que o importador declara (EXCECOES_ORDEM; abaixo), com o motivo.
   As punições já estão nos pontos (a coluna `pontos` é a final, com o `ajuste_pontos`), então não precisam de exceção.

   EXCECOES_ORDEM: no importar.py da liga, um dicionário LITERAL (o teste o lê sem executar o importador):
       EXCECOES_ORDEM = {("2016", "Dila Gori", "Locomotive Tbilisi"): "posição pelos play-offs de colocação (D-02)"}
   chave (temporada, clube de cima, clube de baixo) e o motivo. Outras chaves:
       ("2001/02", 6): "split da Premiership: ..."      a tabela se divide depois do 6º (os de cima e os de baixo não se
                                                         comparam: o split escocês, o grupo de rebaixamento sem fase própria);
       ("2010/11", "fase:Play-off europeu"): "..."      a ordem dentro da fase sai de outro critério (os pontos do play-off,
                                                         e a coluna pontos é a da temporada toda);
   com "*" no lugar da temporada, vale para todas. Também vale o arquivo opcional
   data/coleta/<slug>/pacote/excecoes_ordem.csv (temporada,clube_acima,clube_abaixo,motivo), gravado por
   `gravar_excecoes(pasta, excecoes)` (o carregador ignora arquivos que não conhece).

2. `ordem_oficial(en, rsssf, ru)`: escolhe a ordem quando as tabelas divergem. Vale a ordem em que duas fontes
   concordam; a Wikipédia en só ganha sozinha quando as outras duas faltam ou discordam entre si (aí `conflito` = True e a
   nota diz). Regra do parecer de 26/12: "quando divergirem, siga a RSSSF + ru".

3. `chave_d247(linha)` e `ordenar_d247(linhas)`: D-247 (26/12) — a D-02 com grupos de tamanhos diferentes compara os que
   pararam na mesma fase pelos pontos por jogo, depois o saldo por jogo e os gols pró por jogo.
"""
from __future__ import annotations

import ast
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
# observação do clube que vai para o fim da tabela por sair da competição (não é "fora de ordem")
SAIU = re.compile(r"(?i)exclu|desist|retirad|expuls|anulad|withdr|expell|dissolv|abandon|não terminou|sem terminar|eliminad")
# o de baixo foi posto no fim da tabela pela federação ou pela justiça (ita-1 1947/48, 1973/74, 2005/06)
POSTO_NO_FIM = re.compile(r"(?i)postos? em últim|declassad|colocad[oa]s? em últim|ao último lugar|em último pela|"
                          r"rebaixad[oa]s? (?:pela|pelo|por decisão|por punição|pelo tribunal)")
# a tabela não tem ordem oficial (soma das fases das eras antigas): nada a comparar
SEM_ORDEM_OFICIAL = re.compile(r"(?i)sem classificação oficial|sem ordem oficial")


# ------------------------------------------------------------------ 3. D-247
def _f(x, k) -> float:
    try:
        return float(x.get(k) or 0)
    except (TypeError, ValueError):
        return 0.0


def chave_d247(linha: dict, pontos: str = "pontos", jogos: str = "jogos", gp: str = "gols_pro", gc: str = "gols_contra") -> tuple:
    """Chave de ordenação da D-247 (do melhor para o pior com sorted): pontos por jogo, saldo por jogo, gols pró por jogo.
    Funciona com as linhas do classificacao_final.csv (texto) ou com dicts do importador (números); outros nomes de coluna
    pelos parâmetros. Sem jogos, tudo zero (fica no fim)."""
    j = _f(linha, jogos)
    if j <= 0:
        return (0.0, 0.0, 0.0)
    return (-_f(linha, pontos) / j, -(_f(linha, gp) - _f(linha, gc)) / j, -_f(linha, gp) / j)


def ordenar_d247(linhas: list[dict], **colunas) -> list[dict]:
    """As linhas dos clubes que pararam na MESMA fase (de grupos de tamanhos diferentes), na ordem da D-247. A ordem entre
    as fases (D-02: quem foi mais longe fica acima) continua com o importador: ordene cada fase com esta função e junte."""
    return sorted(linhas, key=lambda x: chave_d247(x, **colunas))


# ------------------------------------------------------------------ 2. ordem oficial
def ordem_oficial(en: list | None, rsssf: list | None = None, ru: list | None = None) -> dict:
    """Escolhe a ordem de uma tabela entre a da Wikipédia en, a da RSSSF e a da Wikipédia ru (listas de chaves de clube, do
    1º ao último, já casadas pelo cadastro; None = a fonte não tem a tabela). Só compara listas com os mesmos clubes.

    Devolve {"ordem": [...], "fonte": "RSSSF + Wikipédia ru" | ..., "conflito": bool, "nota": str | None,
    "diferentes": [(posição, en, escolhida), ...]}:
    - as três iguais (ou só uma fonte): essa ordem, sem nota;
    - duas iguais: a delas; a nota diz o que a terceira dava ("a Wikipédia en dá ...");
    - RSSSF e ru divergem e nenhuma bate com a en: fica a en, com conflito = True (decidir à mão: EXPLICACOES/POSICAO_OFICIAL).
    """
    fontes = [(n, list(o)) for n, o in (("Wikipédia en", en), ("RSSSF", rsssf), ("Wikipédia ru", ru)) if o]
    if not fontes:
        raise ValueError("ordem_oficial: nenhuma tabela")
    base = set(fontes[0][1])
    fora = [n for n, o in fontes if set(o) != base or len(o) != len(base)]
    if fora:
        return {"ordem": fontes[0][1], "fonte": fontes[0][0], "conflito": True, "diferentes": [],
                "nota": f"as tabelas não têm os mesmos clubes ({', '.join(fora)}): fica a {fontes[0][0]}"}
    grupos = defaultdict(list)
    for n, o in fontes:
        grupos[tuple(o)].append(n)
    if len(grupos) == 1:
        return {"ordem": fontes[0][1], "fonte": " + ".join(n for n, _ in fontes), "conflito": False, "nota": None,
                "diferentes": []}
    ordem, nomes = max(grupos.items(), key=lambda kv: (len(kv[1]), "RSSSF" in kv[1] and "Wikipédia ru" in kv[1],
                                                        "Wikipédia en" in kv[1]))
    if len(nomes) < 2:   # as três diferentes, ou só duas e diferentes: fica a en (ou a 1ª que houver), para decidir à mão
        o_base = list(en or fontes[0][1])
        return {"ordem": o_base, "fonte": "Wikipédia en" if en else fontes[0][0], "conflito": True, "diferentes": [],
                "nota": "as fontes divergem na ordem (" + ", ".join(n for n, _ in fontes) + ") e nenhuma dupla concorda"}
    ordem = list(ordem)
    resto = [(n, o) for n, o in fontes if tuple(o) != tuple(ordem)]
    dif = []
    partes = []
    for n, o in resto:
        pos = [i for i, (a, b) in enumerate(zip(o, ordem)) if a != b]
        dif += [(i + 1, o[i], ordem[i]) for i in pos]
        trecho = ", ".join(f"{i + 1}º {o[i]}" for i in pos)
        partes.append(f"a {n} dá {trecho}")
    return {"ordem": ordem, "fonte": " + ".join(nomes), "conflito": False, "diferentes": dif,
            "nota": f"ordem da {' e da '.join(nomes)}; " + "; ".join(partes)}


# ------------------------------------------------------------------ 1. trava "pontos fora de ordem"
def _ler(arq: Path) -> list[dict]:
    if not arq.exists():
        return []
    with open(arq, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def excecoes_declaradas(slug: str) -> dict[tuple, str]:
    """EXCECOES_ORDEM do coleta/<slug>/importar.py (dicionário literal, lido sem executar o importador) mais o arquivo
    opcional data/coleta/<slug>/pacote/excecoes_ordem.csv."""
    res: dict[tuple, str] = {}
    imp = RAIZ / "coleta" / slug / "importar.py"
    if imp.exists():
        arvore = ast.parse(imp.read_text(encoding="utf-8"))
        for no in arvore.body:
            alvo = no.targets[0] if isinstance(no, ast.Assign) and len(no.targets) == 1 else \
                no.target if isinstance(no, ast.AnnAssign) else None
            if isinstance(alvo, ast.Name) and alvo.id == "EXCECOES_ORDEM" and no.value is not None:
                try:
                    res.update(ast.literal_eval(no.value))
                except ValueError as e:
                    raise SystemExit(f"{slug}: EXCECOES_ORDEM tem de ser um dicionário literal ({e})")
    for r in _ler(RAIZ / "data" / "coleta" / slug / "pacote" / "excecoes_ordem.csv"):
        res[(r["temporada"], r["clube_acima"], r["clube_abaixo"])] = r.get("motivo") or ""
    return res


def gravar_excecoes(pasta: Path, excecoes: dict[tuple, str]) -> None:
    """Grava as exceções (temporada, clube de cima, clube de baixo) -> motivo em <pacote>/excecoes_ordem.csv."""
    with open(Path(pasta) / "excecoes_ordem.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["temporada", "clube_acima", "clube_abaixo", "motivo"])
        for (t, a, b), m in sorted(excecoes.items()):
            w.writerow([t, a, b, m])


def _assinaturas(partidas: list[dict], fases: list[dict]) -> dict[tuple, tuple]:
    """(temporada, clube) -> (ordem da última fase, nome da fase, grupo, pontos corridos?) pelos jogos do clube."""
    ordem_f, pc = {}, {}
    for f in fases:
        try:
            ordem_f[(f["temporada"], f["fase"])] = int(f["ordem"] or 0)
        except ValueError:
            ordem_f[(f["temporada"], f["fase"])] = 0
        pc[(f["temporada"], f["fase"])] = f.get("formato_serie") == "pontos_corridos" and f.get("tipo") != "mata_mata"
    primeiro = {}
    for i, p in enumerate(partidas):
        primeiro.setdefault((p["temporada"], p["fase"]), i)
    res = {}
    for p in partidas:
        t, fa = p["temporada"], p["fase"]
        k = (ordem_f.get((t, fa), 0), primeiro[(t, fa)])
        for c in (p["mandante"], p["visitante"]):
            atual = res.get((t, c))
            if atual is None or k > atual[0]:
                res[(t, c)] = (k, fa, p.get("grupo") or "", pc.get((t, fa), True))
    return {k: (v[1], v[2], v[3]) for k, v in res.items()}


def fora_de_ordem(slug: str, pasta: Path | None = None, excecoes: dict | None = None) -> dict:
    """A trava "pontos fora de ordem" num pacote (data/coleta/<slug>/pacote ou `pasta`). Devolve {"acusa": [texto, ...],
    "legitimos": Counter(motivo -> n), "declarados": [texto, ...], "declaradas_sem_uso": [chave, ...]}. Compara cada clube
    com todos os de baixo na mesma fase final e no mesmo grupo (não só o vizinho: com um grupo de baixo no meio, o vizinho
    é de outra fase)."""
    pac = Path(pasta) if pasta else RAIZ / "data" / "coleta" / slug / "pacote"
    classif = _ler(pac / "classificacao_final.csv")
    sig = _assinaturas(_ler(pac / "partidas.csv"), _ler(pac / "fases.csv"))
    exc = excecoes if excecoes is not None else excecoes_declaradas(slug) if pasta is None else {}
    usadas = set()
    acusa, declarados, legit = [], [], Counter()
    cortes, cortes_chave = defaultdict(set), {}
    temporadas = {r["temporada"] for r in classif}
    for k in exc:
        if len(k) == 2 and isinstance(k[1], int):
            for t_ in (temporadas if k[0] == "*" else (k[0],)):
                cortes[t_].add(k[1])
                cortes_chave[(t_, k[1])] = k
    por_t = defaultdict(list)
    for r in classif:
        try:
            r["_pos"], r["_pts"], r["_j"] = int(r["posicao"]), int(r["pontos"]), int(r["jogos"] or 0)
        except (ValueError, TypeError):
            continue   # (linha sem posição ou sem pontos: tabela parcial das eras antigas)
        por_t[r["temporada"]].append(r)
    for t, linhas in por_t.items():
        linhas.sort(key=lambda r: r["_pos"])
        for i, a in enumerate(linhas):
            for b in linhas[i + 1:]:
                if b["_pts"] <= a["_pts"] or b["_pos"] == a["_pos"]:
                    continue
                sa, sb = sig.get((t, a["clube"])), sig.get((t, b["clube"]))
                if sa is None or sb is None:
                    legit["clube sem jogos no pacote (na classificação sem jogar)"] += 1
                    continue
                if sa[:2] != sb[:2]:
                    legit["fases ou grupos finais diferentes (D-02 / D-74)"] += 1
                    continue
                if not sa[2]:
                    legit["última fase em mata-mata (a final decide)"] += 1
                    continue
                if a["_j"] != b["_j"] and a["_j"] and b["_j"]:
                    if a["_pts"] / a["_j"] >= b["_pts"] / b["_j"]:
                        legit["jogos diferentes, ordem pelos pontos por jogo"] += 1
                        continue
                if SAIU.search(b.get("observacao") or "") or SAIU.search(b.get("situacao") or ""):
                    legit["o de baixo saiu da competição (excluído, desistente, anulado)"] += 1
                    continue
                if (b.get("situacao") == "rebaixado" and a.get("situacao") != "rebaixado") or                         POSTO_NO_FIM.search(b.get("observacao") or ""):
                    legit["o de baixo foi posto no fim pela federação ou pela justiça"] += 1
                    continue
                if SEM_ORDEM_OFICIAL.search(a.get("observacao") or "") or SEM_ORDEM_OFICIAL.search(b.get("observacao") or ""):
                    legit["tabela sem ordem oficial (soma das fases)"] += 1
                    continue
                corte = next((n for n in cortes.get(t, ()) if a["_pos"] <= n < b["_pos"]), None)
                if corte is not None:
                    legit[f"tabela dividida depois do {corte}º (declarado no importador)"] += 1
                    usadas.add(cortes_chave[(t, corte)])
                    continue
                k_fase = next((k for k in ((t, "fase:" + sa[0]), ("*", "fase:" + sa[0])) if k in exc), None)
                if k_fase:
                    legit[f"fase com ordem por outro critério (declarada: {sa[0]})"] += 1
                    usadas.add(k_fase)
                    continue
                txt = (f"{t}: {a['_pos']}º {a['clube']} ({a['_pts']} pts, {a['_j']} j) acima de {b['_pos']}º {b['clube']} "
                       f"({b['_pts']} pts, {b['_j']} j), na mesma fase ({sa[0]}{' ' + sa[1] if sa[1] else ''})")
                k = (t, a["clube"], b["clube"])
                k = k if k in exc else ("*", a["clube"], b["clube"])
                if k in exc:
                    usadas.add(k)
                    declarados.append(f"{txt}: {exc[k]}")
                else:
                    acusa.append(txt)
    return {"acusa": acusa, "legitimos": legit, "declarados": declarados,
            "declaradas_sem_uso": sorted(set(exc) - usadas)}
