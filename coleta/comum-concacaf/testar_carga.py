"""Testa a carga de um pacote numa CÓPIA do banco (o db/futebol.db não é tocado: só leitura).

Copia o banco para a pasta temporária, carrega o pacote com futebol/carregar_pacotes.py e mostra a conferência do
carregador ("mex-1: N edições, N jogos, ... -> OK"). Depois roda a conferência do pacote (conferir_pacote.py): sai com
código 1 se algum clube jogou na fase de liga e não está na classificação.

Uso (da raiz do clube_analitico): python coleta/comum-concacaf/testar_carga.py mex-1 <pasta temporária, ex. o scratchpad>
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(RAIZ / "futebol"))
sys.path.insert(0, str(Path(__file__).resolve().parent))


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
    # conferência do pacote (revisão de 03/12): clube que jogou na fase de liga e não está na classificação
    import conferir_pacote
    fora = conferir_pacote.clubes_fora(slug)
    soltas = conferir_pacote.linhas_soltas(slug)
    print(f"conferência: {len(fora)} clube(s) fora da classificação, {len(soltas)} linha(s) de tabela não lidas"
          f" (detalhe: python coleta/comum-concacaf/conferir_pacote.py {slug})")
    for t, c, n in fora:
        print(f"   FORA DA CLASSIFICAÇÃO  {t}: {c} ({n} jogos)")
    if fora:
        sys.exit(1)


if __name__ == "__main__":
    main()
