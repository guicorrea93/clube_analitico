"""Testa a carga de um pacote numa CÓPIA do banco (o db/futebol.db não é tocado: só leitura).

Antes, a trava da data depois do fim da edição (revisão de 23/12/2026, item 6: ARGCL-001, 47 jogos da Copa Maradona
2020/21 em 2021 e 2022, e RC5-150 passaram porque o teste aceitava até um ano depois do fim):
- edição de dois anos (ano_fim > ano_inicio, "2020/21"): nenhuma data depois de 31/12 do ano_fim;
- edição de um ano: a temporada pode acabar no verão seguinte (o Chileno de 1983 acabou em janeiro de 1984): nenhuma data
  depois de 30/06 do ano seguinte;
- antes do começo: nenhuma data antes de 01/07 do ano anterior ao ano_inicio (a fase regional da Copa Argentina 1969
  começou em dezembro de 1968).
As exceções conferidas ficam em EXCECOES, com o motivo. Com trava, a carga não é feita e o teste termina com "-> TRAVADO"
(código de saída 1).

Depois copia o banco para a pasta temporária, carrega o pacote com futebol/carregar_pacotes.py e mostra a conferência do
carregador ("ecu-1: 68 edições, 14195 jogos, ... -> OK").

Uso (da raiz do clube_analitico): python coleta/comum-sulamerica/testar_carga.py ecu-1 <pasta temporária, ex. o scratchpad>
"""
from __future__ import annotations

import csv
import sqlite3
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(RAIZ / "futebol"))

# (slug, temporada, data, mandante, visitante) -> motivo: datas fora da edição conferidas numa fonte
EXCECOES: dict[tuple[str, str, str, str, str], str] = {
    ("arg-1", "1937", "1939-02-11", "River Plate", "Boca Juniors"):
        "desempate do 1º turno jogado em 11/02/1939 (historiadeboca; revisão de 16/12/2026, QU-002)",
    ("arg-1", "1939", "1941-11-09", "River Plate", "Huracán"):
        "jogo de 1939 completado em 09/11/1941 (arg39; revisão de 16/12/2026)",
}


# (slug, temporada) -> (fim real da edição, motivo): edições que acabaram depois do limite, com o ano escrito na página
EXCECOES_EDICAO: dict[tuple[str, str], tuple[str, str]] = {
    ("arg-1", "1922 Amateurs"): ("1923-12-31", "rodadas finais de 1922 jogadas em 1923, com o ano na página (\"[Jul 15, 1923 Sun]\", arg22)"),
    ("arg-1", "1928"): ("1929-07-31", "a temporada de 1928 acabou em julho de 1929 (historiadeboca; FIM_TEMPORADA da arg-1; "
                                      "\"[Jul 7, 1929, Sun]\" na arg28)"),
    ("arg-2", "1928"): ("1929-07-31", "a temporada de 1928 acabou em julho de 1929, como a da 1ª divisão (arg2-28)"),
    ("uru-1", "1933"): ("1934-12-31", "desempates do título de 1933 jogados em 1934 (\"Second Playoff [Sep 2, 1934, ...]\", uru33)"),
    ("per-1", "1934"): ("1935-12-31", "Championship playoff de 1934 jogado em 1935 (\"[Jul 7, 1935]\", peru34)"),
}


def _ler(arq: Path) -> list[dict]:
    return list(csv.DictReader(arq.open(encoding="utf-8"))) if arq.exists() else []


def travas(slug: str) -> list[str]:
    """Datas depois do fim (ou antes do começo) da edição, fora das EXCECOES."""
    pac = RAIZ / "data" / "coleta" / slug / "pacote"
    anos = {}
    for e in _ler(pac / "edicoes.csv"):
        try:
            anos[e["temporada"]] = (int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"]))
        except (ValueError, KeyError):
            pass
    saida = []
    for p in _ler(pac / "partidas.csv"):
        d = (p.get("data") or "").strip()
        if not d or p["temporada"] not in anos:
            continue
        try:
            dia = date.fromisoformat(d)
        except ValueError:
            continue   # (data que não existe: trava do teste comum)
        ini, fim = anos[p["temporada"]]
        limite = date(fim, 12, 31) if fim > ini else date(fim + 1, 6, 30)
        if (slug, p["temporada"]) in EXCECOES_EDICAO:
            limite = date.fromisoformat(EXCECOES_EDICAO[(slug, p["temporada"])][0])
        if dia > limite or dia < date(ini - 1, 7, 1):
            chave = (slug, p["temporada"], d, p["mandante"], p["visitante"])
            if chave not in EXCECOES:
                saida.append(f"data {'depois do fim' if dia > limite else 'antes do começo'} da edição ({ini}-{fim}, "
                             f"limite {limite.isoformat()}): {p['temporada']} {d} {p['mandante']} x {p['visitante']} "
                             f"({p.get('fonte_id', '')})")
    return saida


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    slug, pasta = sys.argv[1], Path(sys.argv[2])
    tr = travas(slug)
    if tr:
        for t in tr[:60]:
            print("  TRAVA:", t)
        if len(tr) > 60:
            print(f"  ... e mais {len(tr) - 60}")
        print(f"{slug}: {len(tr)} travas -> TRAVADO")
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
