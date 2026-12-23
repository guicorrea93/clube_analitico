"""Confere a soma dos jogos de cada fase (e grupo) com as tabelas publicadas pela RSSSF no mesmo trecho.

Compara jogos, vitórias, empates, derrotas, gols pró e contra (os pontos variam: bônus de 1996-2000, punições). Tabela cujos
clubes não estão todos nos jogos da fase (playoff de acesso no topo das páginas de 1970-1976) fica de fora.

Na edição pela Wikipédia (2026), --fontes confere jogo a jogo com o soccerassociation.com, o ogol e o Ultimate NZ Soccer
(placar e data) e as tabelas com as do Ultimate NZ Soccer.

Uso: python coleta/nzl-1/conferir.py [-v] [temporada ...]   ou   python coleta/nzl-1/conferir.py --fontes [2026]
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_nzl import clube  # noqa: E402
from edicoes import EDICOES, Edicao  # noqa: E402
from ler import J, T, ler  # noqa: E402

CONTA = ("j", "v", "e", "d", "gp", "gc")
TODAS: dict[str, list[T]] = {}


def placar(j: J) -> tuple[int | None, int | None]:
    """Placar que conta na tabela: o oficial (tribunal) quando há."""
    if j.gm_of is not None:
        return j.gm_of, j.gv_of
    return j.gm, j.gv


def soma(jogos: list[J]) -> dict[str, dict[str, int]]:
    s: dict[str, dict[str, int]] = defaultdict(lambda: dict.fromkeys(CONTA, 0))
    for j in jogos:
        gm, gv = placar(j)
        if j.especial in ("wo_m", "wo_v"):
            gm, gv = (1, 0) if j.especial == "wo_m" else (0, 1)
            sem_gols = True
        else:
            sem_gols = False
        if gm is None:
            continue
        for c, a, b in ((j.mandante, gm, gv), (j.visitante, gv, gm)):
            r = s[c]
            r["j"] += 1
            r["v" if a > b else "e" if a == b else "d"] += 1
            if not sem_gols:
                r["gp"] += a
                r["gc"] += b
    return s


def nomes(e: Edicao, jogos: list[J], tabelas: list[T]) -> tuple[list[J], list[T], set[str]]:
    """Troca os nomes da página pelos de exibição; devolve também os que não resolveram."""
    falta = set()
    for j in jogos:
        j.nome_m, j.nome_v = j.mandante, j.visitante
        for campo in ("mandante", "visitante"):
            n = clube(getattr(j, campo), e.ano_inicio)
            if n is None:
                falta.add(getattr(j, campo))
            else:
                setattr(j, campo, n)
    for t in tabelas:
        for r in t.linhas:
            r["clube"] = clube(r["nome"], e.ano_inicio)
            if r["clube"] is None:
                falta.add(r["nome"])
    return jogos, tabelas, falta


def conferir(e: Edicao, verbose: bool = False) -> tuple[list[J], list[T], list[tuple], set[str]]:
    """(jogos, tabelas conferidas, divergências [(tabela, clube, campo, tabela, jogos)], nomes sem clube). Todas as tabelas
    ficam em conferir.TODAS[temporada], com t.usada (conferida) e t.sem_jogos (fase sem nenhum jogo, ex.: 1994)."""
    jogos, tabelas, falta = nomes(e, *ler(e))
    TODAS[e.temporada] = tabelas
    usadas, difs = [], []
    for t in tabelas:
        t.usada = False
        t.sem_jogos = not any(j.fase == t.fase and j.grupo == t.grupo for j in jogos)
        js = [j for j in jogos if j.fase == t.fase and j.grupo == t.grupo]
        clubes_jogos = {j.mandante for j in js} | {j.visitante for j in js}
        if not js or any(r["clube"] not in clubes_jogos for r in t.linhas):
            if verbose:
                print(f"  tabela fora da conferência ({t.pagina}:{t.linha}, {t.fase} {t.grupo}): {len(js)} jogos")
            continue
        usadas.append(t)
        t.usada = True
        s = soma(js)
        for r in t.linhas:
            for c in CONTA:
                if r[c] != s[r["clube"]][c]:
                    difs.append((t, r["clube"], c, r[c], s[r["clube"]][c]))
    return jogos, usadas, difs, falta


def _unzs():
    """O leitor do Ultimate NZ Soccer da nzl-2 (coleta/nzl-2/unzs.py), carregado pelo caminho (só leitura)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("unzs_nzl2", AQUI.parent / "nzl-2" / "unzs.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["unzs_nzl2"] = mod   # a dataclass procura o módulo em sys.modules
    spec.loader.exec_module(mod)
    return mod


def _unzs_nacional(unzs, arq: Path, ano: int) -> tuple[list[tuple], list[dict]]:
    """Página da fase nacional do Ultimate NZ Soccer (data/coleta/nzl-1/unzs/): a tabela "FINAL STANDINGS" e a matriz
    (linha de siglas e uma linha por time, colunas na ordem das linhas; o leitor da nzl-2 não serve: a final e o playoff
    vêm logo abaixo, sem linha vazia)."""
    unzs.PASTA = arq.parent
    ls = unzs.linhas(arq.name)
    tab = [{"nome": c[0], "j": int(c[1]), "v": int(c[2]), "e": int(c[3]), "d": int(c[4]), "gp": int(c[5]), "gc": int(c[6])}
           for c in ls[1:] if len(c) == 9 and all(re.fullmatch(r"-?\d+", x) for x in c[1:])][:11]
    k = next(i for i, c in enumerate(ls) if c and not c[0] and len(c) > 3 and all(re.fullmatch(r"[A-Z]{2,4}", x) for x in c[1:]))
    n = len(ls[k]) - 1
    rows = ls[k + 1:k + 1 + n]
    jogos = []
    for c in rows:
        for b, cel in zip(rows, c[1:n + 1]):
            if (m := re.fullmatch(r"(\d+)-(\d+)", cel)):
                jogos.append((clube(c[0], ano), clube(b[0], ano), int(m[1]), int(m[2])))
    return jogos, tab


def fontes(e: Edicao) -> None:
    """Edição pela Wikipédia (2026): cada jogo das ligas regionais e da fase nacional contra o soccerassociation.com, o ogol
    e o Ultimate NZ Soccer (placar e data), e as tabelas da Wikipédia contra as do Ultimate NZ Soccer."""
    import json
    from explicacoes import OGOL_NOMES
    from ler import PASTA_DADOS
    jogos, _usadas, _difs, _ = conferir(e)
    tabelas = TODAS[e.temporada]
    ano = e.ano_inicio
    grupo_de = {r["clube"]: t.grupo for t in tabelas if t.fase == "Fase regional" for r in t.linhas}
    nac = {r["clube"] for t in tabelas if t.fase == "Fase nacional" for r in t.linhas}

    def fase_de(m: str, v: str, data: str, ini_nac: str) -> tuple[str, str] | None:
        if data >= ini_nac and m in nac and v in nac:
            return ("Fase nacional", "")
        if grupo_de.get(m) and grupo_de.get(m) == grupo_de.get(v):
            return ("Fase regional", grupo_de[m])
        return None
    ini_nac = min(j.data for j in jogos if j.fase == "Fase nacional" and j.data)
    por_fonte: dict[str, dict[tuple, list[tuple]]] = {}
    sa = json.loads((PASTA_DADOS / "soccerassociation" / f"{e.temporada}.json").read_text(encoding="utf-8"))
    og = json.loads((PASTA_DADOS / "ogol" / f"{e.temporada}.json").read_text(encoding="utf-8"))
    for nome, js, cl in (("soccerassociation", sa, lambda n: clube(n, ano)),
                         ("ogol", [x for x in og if x["gols_mandante"] is not None],
                          lambda n: clube(OGOL_NOMES.get((e.temporada, n), (n, ""))[0], ano))):
        d: dict[tuple, list[tuple]] = defaultdict(list)
        for x in js:
            m, v = cl(x["mandante"]), cl(x["visitante"])
            f = fase_de(m, v, x["data"], ini_nac)
            if f:
                d[(*f, m, v)].append((x["gols_mandante"], x["gols_visitante"], x["data"]))
        por_fonte[nome] = d
    unzs = _unzs()
    d = defaultdict(list)
    tab_unzs = {}
    for reg, grupo in (("Northern", "Norte"), ("Central", "Centro"), ("Southern", "Sul")):
        unzs.PASTA = AQUI.parent.parent / "data" / "coleta" / "nzl-2" / "unzs"
        clubes_g = {c for c, g in grupo_de.items() if g == grupo}
        # o bloco da 1ª divisão da região: o que tem os clubes da tabela da Wikipédia
        b = max(unzs.blocos(reg, ano), key=lambda b: len({clube(r["nome"], ano) for r in b.tabela} & clubes_g))
        tab_unzs[("Fase regional", grupo)] = b.tabela
        for x in b.jogos():
            if x.gm is not None:
                d[("Fase regional", grupo, clube(x.mandante, ano), clube(x.visitante, ano))].append((x.gm, x.gv, None))
    jn, tn = _unzs_nacional(unzs, AQUI.parent.parent / "data" / "coleta" / "nzl-1" / "unzs" / f"national_league_{ano}.htm", ano)
    for m, v, gm, gv in jn:
        d[("Fase nacional", "", m, v)].append((gm, gv, None))
    tab_unzs[("Fase nacional", "")] = tn
    por_fonte["Ultimate NZ Soccer"] = d
    # jogos
    nossos = {(j.fase, j.grupo, j.mandante, j.visitante): j for j in jogos if j.fase != "Final"}
    print(f"{e.temporada}: {len(nossos)} jogos da Wikipédia (sem a final)")
    for nome, dd in por_fonte.items():
        falta = [k for k in nossos if k not in dd]
        sobra = [k for k in dd if k not in nossos]
        placar = [(k, (nossos[k].gm, nossos[k].gv), v) for k, v in dd.items() if k in nossos
                  and any((a, b) != (nossos[k].gm, nossos[k].gv) for a, b, _ in v)]
        datas = [(k, nossos[k].data, v) for k, v in dd.items() if k in nossos and nossos[k].data
                 and any(c and c != nossos[k].data for _, _, c in v)]
        dup = [(k, v) for k, v in dd.items() if len(v) > 1]
        print(f"  {nome}: {sum(len(v) for v in dd.values())} jogos; faltam {len(falta)}, a mais {len(sobra)}, placar diferente "
              f"{len(placar)}, data diferente {len(datas)}, repetidos {len(dup)}")
        for k in falta:
            print(f"     falta: {k} (Wikipédia {nossos[k].gm}-{nossos[k].gv}, {nossos[k].data})")
        for k in sobra:
            print(f"     a mais: {k} {dd[k]}")
        for k, w, v in placar:
            print(f"     placar: {k} Wikipédia {w[0]}-{w[1]} x {nome} {v}")
        for k, w, v in datas:
            print(f"     data: {k} pacote {w} x {nome} {v}")
        for k, v in dup:
            print(f"     repetido: {k} {v}")
    # tabelas
    for t in tabelas:
        u = {clube(r["nome"], ano): r for r in tab_unzs.get((t.fase, t.grupo), [])}
        difs = [(r["clube"], c, r[c], u[r["clube"]][c]) for r in t.linhas if r["clube"] in u for c in CONTA if r[c] != u[r["clube"]][c]]
        sem = [r["clube"] for r in t.linhas if r["clube"] not in u]
        print(f"  tabela {t.fase} {t.grupo}: Wikipédia x Ultimate NZ Soccer: {len(difs)} diferenças" + (f", sem o clube {sem}" if sem else ""))
        for x in difs:
            print(f"     {x[0]}: {x[1]} Wikipédia {x[2]} x Ultimate NZ Soccer {x[3]}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    verbose = "-v" in sys.argv
    if "--fontes" in sys.argv:
        for e in EDICOES:
            if e.wiki and (e.temporada in sys.argv[1:] or len(sys.argv) == 2):
                fontes(e)
        return
    pedidas = {a for a in sys.argv[1:] if a != "-v"}
    for e in EDICOES:
        if pedidas and e.temporada not in pedidas:
            continue
        jogos, usadas, difs, falta = conferir(e, verbose)
        sem = [t for t in {(j.fase, j.grupo) for j in jogos} if t not in {(u.fase, u.grupo) for u in usadas}]
        print(f"{e.temporada}: {len(jogos)} jogos, {len(usadas)} tabelas conferidas, {len(difs)} divergências"
              + (f", sem tabela: {sorted(sem)}" if sem and verbose else "") + (f", SEM NOME: {sorted(falta)}" if falta else ""))
        if difs and (verbose or pedidas):
            for t, c, campo, vt, vj in difs:
                print(f"   {t.pagina}:{t.linha} {t.fase} {t.grupo} {c}: {campo} tabela {vt} x jogos {vj}")


if __name__ == "__main__":
    main()
