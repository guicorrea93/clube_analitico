"""Testa a carga de um pacote numa CÓPIA do banco (o db/futebol.db não é tocado: só leitura).

Antes, as travas do pacote (revisão de 03/12): nome de clube só com dígitos ou com caractere quebrado ("16927",
"SÃO PAULO", "Am�rica"), data com ano "0000", data que não existe (29/02 de ano não bissexto), data fora da temporada
(mais de um ano antes do início ou depois do fim) e jogo em dobro (o mesmo confronto na mesma data, com o mesmo placar e os
mesmos pênaltis). Com trava, a carga não é feita e o teste termina com "-> TRAVADO" (código de saída 1). Clube sem cidade é só
aviso.

Depois copia o banco para a pasta temporária, carrega o pacote com futebol/carregar_pacotes.py e mostra a conferência do
carregador ("bra-sp-2: 63 edições, ... -> OK").

Uso (da raiz do clube_analitico): python coleta/comum/testar_carga.py bra-sp-2 <pasta temporária, ex. o scratchpad>
"""
from __future__ import annotations

import csv
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(RAIZ / "futebol"))
QUEBRADO = re.compile(r"�|Ã[\u0080-¿]|Â[\u0080-¿]|\?")


def _ler(arq: Path) -> list[dict]:
    return list(csv.DictReader(arq.open(encoding="utf-8"))) if arq.exists() else []


def travas(slug: str) -> tuple[list[str], list[str]]:
    """(travas, avisos) do pacote data/coleta/<slug>/pacote/."""
    pac = RAIZ / "data" / "coleta" / slug / "pacote"
    trava, aviso = [], []
    for c in _ler(pac / "clubes.csv"):
        n = c["clube"]
        if re.fullmatch(r"[\d\s\-./]+", n):
            trava.append(f"clube com nome só de dígitos: {n!r}")
        elif QUEBRADO.search(n):
            trava.append(f"clube com caractere quebrado: {n!r}")
        if not (c.get("cidade") or "").strip():
            aviso.append(n)
    anos = {}
    for e in _ler(pac / "edicoes.csv"):
        try:
            anos[e["temporada"]] = (int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"]))
        except (ValueError, KeyError):
            pass
    por_par: dict[tuple, list[tuple]] = defaultdict(list)
    for p in _ler(pac / "partidas.csv"):
        t, d = p["temporada"], (p.get("data") or "").strip()
        jogo = f"{t} {d or 'sem data'} {p['mandante']} x {p['visitante']}"
        if d:
            if d.startswith("0000"):
                trava.append(f"data com ano 0000: {jogo}")
                continue
            try:
                dia = date.fromisoformat(d)
            except ValueError:
                trava.append(f"data que não existe: {jogo}")
                continue
            ini, fim = anos.get(t, (dia.year, dia.year))
            if not ini - 1 <= dia.year <= fim + 1:
                trava.append(f"data fora da temporada ({ini}-{fim}): {jogo}")
            par = (t, frozenset((p["mandante"], p["visitante"])))
            # os pênaltis entram no placar: o desempate 0-0 (3-4 nos pênaltis) dois dias depois do 0-0 é outro jogo
            placar_m = (p["gols_mandante"], p.get("penaltis_mandante") or "")
            placar_v = (p["gols_visitante"], p.get("penaltis_visitante") or "")
            por_par[par].append((dia, placar_m, placar_v, p["mandante"], jogo))
    mesmo_dia = 0
    for jogos in por_par.values():
        jogos.sort()
        for (d1, m1, v1, a1, j1), (d2, m2, v2, a2, j2) in zip(jogos, jogos[1:]):
            # dobro: o mesmo confronto na mesma data com o mesmo placar e os mesmos pênaltis (o mando trocado com o placar
            # espelhado também); jogo sem placar (W.O., pontos dados fora de campo) não conta
            if not m1[0] or not m2[0] or d1 != d2:
                continue
            if (a1 == a2 and (m1, v1) == (m2, v2)) or (a1 != a2 and (m1, v1) == (v2, m2)):
                trava.append(f"jogo em dobro: {j1} | {j2}")
            elif d1 == d2:
                mesmo_dia += 1   # placares diferentes no mesmo dia: data herdada do jogo de cima (aviso)
    if mesmo_dia:
        aviso.append(f"{mesmo_dia} confrontos com dois jogos no mesmo dia e placares diferentes (data a conferir)")
    return trava, aviso


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    slug, pasta = sys.argv[1], Path(sys.argv[2])
    trava, aviso = travas(slug)
    sem_cidade = [a for a in aviso if "confrontos" not in a]
    if sem_cidade:
        print(f"   {slug}: aviso: {len(sem_cidade)} clubes sem cidade")
    for a in aviso:
        if "confrontos" in a:
            print(f"   {slug}: aviso: {a}")
    if trava:
        for t in trava[:60]:
            print("   trava:", t)
        if len(trava) > 60:
            print(f"   (+{len(trava) - 60} travas)")
        print(f"{slug}: {len(trava)} travas -> TRAVADO")
        sys.exit(1)
    pasta.mkdir(parents=True, exist_ok=True)
    origem = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    copia = sqlite3.connect(pasta / f"teste_{slug}.db")
    origem.backup(copia)
    origem.close()
    import carregar_pacotes
    carregar_pacotes.carregar(copia, slug)
    copia.commit()
    copia.close()


if __name__ == "__main__":
    main()
