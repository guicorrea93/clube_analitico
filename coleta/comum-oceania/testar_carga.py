"""Testa a carga de um pacote numa CÓPIA do banco (o db/futebol.db não é tocado: só leitura).

Copia o banco para a pasta temporária, carrega o pacote com futebol/carregar_pacotes.py e mostra a conferência do
carregador ("nzl-1: N edições, N jogos, ... -> OK").

Uso (da raiz do clube_analitico): python coleta/comum-oceania/testar_carga.py nzl-1 <pasta temporária, ex. o scratchpad>
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(RAIZ / "futebol"))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    slug, pasta = sys.argv[1], Path(sys.argv[2])
    pasta.mkdir(parents=True, exist_ok=True)
    origem = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    copia = sqlite3.connect(pasta / f"teste_{slug}.db")
    origem.backup(copia)
    origem.close()
    import carregar_pacotes
    carregar_pacotes.carregar(copia, slug)
    copia.commit()
    copia.close()
    # o carregador não confere: jogo de um clube contra ele mesmo (dois clubes juntados por engano, nzl-copa 23/12/2026)
    import csv
    with open(RAIZ / "data" / "coleta" / slug / "pacote" / "partidas.csv", encoding="utf-8") as f:
        iguais = [r["id"] for r in csv.DictReader(f) if r["mandante"] and r["mandante"] == r["visitante"]]
    if iguais:
        print(f"   AVISO: {len(iguais)} jogos com o mandante igual ao visitante: {', '.join(iguais[:20])}")
    if slug.endswith("-copa"):   # nas ligas, o playoff dá segunda chance ao perdedor da semifinal (nzl-1 1996, ncl-1 2002)
        for aviso in mata_mata(RAIZ / "data" / "coleta" / slug / "pacote"):
            print("   AVISO:", aviso)


def mata_mata(pacote: Path) -> list[str]:
    """Confere o mata-mata de cada edição (revisão de 23/12, NZLC-005 e TAHC-002: dois clubes juntados por engano ou o nome
    errado de um lado): clube em dois confrontos da mesma fase, eliminado que volta numa fase seguinte e vencedor que some da
    fase seguinte (só quando ela tem jogos). Desempates e a disputa do 3º lugar ficam de fora."""
    import csv
    from collections import defaultdict

    with open(pacote / "fases.csv", encoding="utf-8") as f:
        fases = [r for r in csv.DictReader(f) if r["tipo"] == "mata_mata" and not r["fase"].startswith(("Desempate", "3º", "Disputa"))
                 and "regional" not in r["fase"].lower()]   # a fase regional da nzl-copa junta várias rodadas
    with open(pacote / "partidas.csv", encoding="utf-8") as f:
        jogos = [r for r in csv.DictReader(f) if r["resultado_especial"] not in ("abd", "n/p")]
    with open(pacote / "edicoes.csv", encoding="utf-8") as f:
        incompletas = {r["temporada"] for r in csv.DictReader(f) if r["formato"].startswith("jogos incompletos")}
    por = defaultdict(list)
    for j in jogos:
        por[(j["temporada"], j["fase"])].append(j)
    ordem = defaultdict(list)
    for r in sorted(fases, key=lambda r: int(r["ordem"])):
        ordem[r["temporada"]].append((r["fase"], r["formato_serie"]))
    n = lambda x: int(x) if x not in ("", None) else None
    avisos = []
    for t, fs in ordem.items():
        eliminados: dict[str, str] = {}
        vencedores_antes: set[str] = set()
        for k, (fase, serie) in enumerate(fs):
            confrontos = defaultdict(list)
            for j in por.get((t, fase), []):
                confrontos[frozenset((j["mandante"], j["visitante"]))].append(j)
            if not confrontos:
                vencedores_antes = set()
                continue
            em = defaultdict(int)
            for par in confrontos:
                for c in par:
                    em[c] += 1
            for c, q in em.items():
                if q > 1:
                    avisos.append(f"{t} {fase}: {c} em {q} confrontos")
                if c in eliminados:
                    avisos.append(f"{t} {fase}: {c} eliminado em {eliminados[c]} e de volta")
            presentes = set(em)
            if t not in incompletas:
                for c in sorted(vencedores_antes - presentes):
                    avisos.append(f"{t} {fase}: {c} venceu a fase anterior e não aparece")
            vencedores_antes = set()
            for par, js in confrontos.items():
                venc = None
                ult = js[-1]
                esp = ult["resultado_especial"]
                if esp in ("wo_m", "vit_m", "wo_v", "vit_v"):
                    venc = ult["mandante"] if esp.endswith("m") else ult["visitante"]
                else:
                    gols = defaultdict(int)
                    usa = js if serie == "ida_volta" else [ult]
                    if any(n(j["gols_mandante"]) is None for j in usa):
                        continue
                    for j in usa:
                        gols[j["mandante"]] += n(j["gols_mandante"])
                        gols[j["visitante"]] += n(j["gols_visitante"])
                    a, b = ult["mandante"], ult["visitante"]
                    if gols[a] != gols[b]:
                        venc = a if gols[a] > gols[b] else b
                    elif n(ult["penaltis_mandante"]) is not None:
                        venc = a if n(ult["penaltis_mandante"]) > n(ult["penaltis_visitante"]) else b
                if venc is None or len(par) != 2:
                    continue
                vencedores_antes.add(venc)
                eliminados[next(c for c in par if c != venc)] = fase
    return avisos


if __name__ == "__main__":
    main()
