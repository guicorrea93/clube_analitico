"""Testa a carga de um pacote numa CÓPIA do banco (o db/futebol.db não é tocado: só leitura).

Copia o banco para a pasta temporária, carrega o pacote com futebol/carregar_pacotes.py e mostra a conferência do
carregador ("por-1: 92 edições, 20978 jogos, 73 clubes novos -> OK"). Antes de carregar, trava o pacote com data
impossível nos jogos (ano 0000, dia que não existe, data fora da temporada), como o teste do Brasil (RC5-046).

Desde 26/12/2026 roda também a trava "pontos fora de ordem" (ordem.fora_de_ordem; URS1-003, RUS1-001, AZE1-002): clube
acima de outro com menos pontos na mesma fase e no mesmo grupo, fora os casos legítimos (D-02, D-74, mata-mata, pontos por
jogo, excluídos, rebaixados fora de campo) e as exceções que o importador declara em EXCECOES_ORDEM (ver ordem.py). É AVISO:
mostra os casos e carrega assim mesmo, porque as ligas já revisadas têm casos legítimos ainda sem declaração (o split
escocês, os play-offs gregos e belgas, as eras antigas). Com --estrito, a trava vira ERRO e o pacote não é carregado: use-o
nas ligas em conserto (as 9 da ex-URSS) depois de declarar as exceções.

Uso (da raiz do clube_analitico): python coleta/comum-europa/testar_carga.py por-1 <pasta temporária, ex. o scratchpad>
[--estrito]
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


def ordem_pontos(slug: str, estrito: bool) -> None:
    """A trava "pontos fora de ordem" (aviso; erro com --estrito)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ordem
    r = ordem.fora_de_ordem(slug)
    for k in r["declaradas_sem_uso"]:
        print(f"{slug}: aviso, exceção de ordem declarada e sem caso: {k}")
    if not r["acusa"]:
        if r["declarados"]:
            print(f"{slug}: pontos fora de ordem só nas {len(r['declarados'])} exceções declaradas (EXCECOES_ORDEM)")
        return
    print(f"{slug}: {'TRAVA' if estrito else 'AVISO'}, {len(r['acusa'])} casos de pontos fora de ordem (clube acima de outro "
          f"com menos pontos, na mesma fase e no mesmo grupo; declare os legítimos em EXCECOES_ORDEM, ver ordem.py)")
    for x in r["acusa"][:30]:
        print("  " + x)
    if len(r["acusa"]) > 30:
        print(f"  ... e mais {len(r['acusa']) - 30}")
    if estrito:
        sys.exit(1)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    slug, pasta = args[0], Path(args[1])
    ordem_pontos(slug, "--estrito" in sys.argv)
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
