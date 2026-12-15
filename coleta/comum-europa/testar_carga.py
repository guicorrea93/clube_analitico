"""Testa a carga de um pacote numa CÓPIA do banco (o db/futebol.db não é tocado: só leitura).

Copia o banco para a pasta temporária, carrega o pacote com futebol/carregar_pacotes.py e mostra a conferência do
carregador ("por-1: 92 edições, 20978 jogos, 73 clubes novos -> OK"). Antes de carregar, trava o pacote com data
impossível nos jogos (ano 0000, dia que não existe, data fora da temporada), como o teste do Brasil (RC5-046).

Uso (da raiz do clube_analitico): python coleta/comum-europa/testar_carga.py por-1 <pasta temporária, ex. o scratchpad>
"""
from __future__ import annotations

import csv
import sqlite3
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(RAIZ / "futebol"))


def datas_impossiveis(slug: str) -> list[str]:
    """Jogos com data de ano 0000, que não existe ou fora da temporada (um ano de folga para cada lado)."""
    pac = RAIZ / "data" / "coleta" / slug / "pacote"
    anos = {}
    with open(pac / "edicoes.csv", encoding="utf-8") as f:
        for e in csv.DictReader(f):
            try:
                anos[e["temporada"]] = (int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"]))
            except (ValueError, KeyError):
                pass
    res = []
    with open(pac / "partidas.csv", encoding="utf-8") as f:
        for p in csv.DictReader(f):
            t, d = p["temporada"], (p.get("data") or "").strip()
            if not d:
                continue
            jogo = f"{t} {d} {p['mandante']} x {p['visitante']}"
            if d.startswith("0000"):
                res.append(f"data com ano 0000: {jogo}")
                continue
            try:
                dia = date.fromisoformat(d)
            except ValueError:
                res.append(f"data que não existe: {jogo}")
                continue
            ini, fim = anos.get(t, (dia.year, dia.year))
            if not ini - 1 <= dia.year <= fim + 1:
                res.append(f"data fora da temporada ({ini}-{fim}): {jogo}")
    return res


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    slug, pasta = sys.argv[1], Path(sys.argv[2])
    trava = datas_impossiveis(slug)
    if trava:
        print(f"{slug}: TRAVA, {len(trava)} jogos com data impossível (o pacote não foi carregado)")
        for x in trava[:30]:
            print("  " + x)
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
