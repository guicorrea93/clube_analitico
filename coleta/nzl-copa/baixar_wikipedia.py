"""Baixa o wikitexto das páginas da Wikipédia em inglês da Chatham Cup para data/coleta/nzl-copa/wikipedia/: a página geral
("Chatham Cup", lista de finais) e uma por edição ("1923 Chatham Cup" ... "2026 Chatham Cup"). As páginas por edição
trazem os jogos em {{football box}} (data, estádio, cidade, autores dos gols nos anos recentes), por fase.

Uso: python coleta/nzl-copa/baixar_wikipedia.py [ano_inicial ano_final]
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from wikipedia import wikitexto  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "nzl-copa" / "wikipedia"
SEM_EDICAO = {1937, 1941, 1942, 1943, 1944, 2020}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    DEST.mkdir(parents=True, exist_ok=True)
    a0, a1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1923, 2026)
    titulos = {"chatham": "Chatham Cup"} | {str(a): f"{a} Chatham Cup" for a in range(a0, a1 + 1) if a not in SEM_EDICAO}
    for chave, titulo in titulos.items():
        arq = DEST / f"{chave}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("en", titulo)
        print(chave, titulo, "-" if txt is None else len(txt), flush=True)
        if txt:
            arq.write_text(txt, encoding="utf-8")
    # a final em artigo próprio, puxado na página da edição ("{{:2026 Chatham Cup final}}": 2024 em diante)
    for arq in sorted(DEST.glob("[0-9][0-9][0-9][0-9].wiki")):
        a = arq.stem
        final = DEST / f"{a}-final.wiki"
        if f"{{{{:{a} Chatham Cup final}}}}" in arq.read_text(encoding="utf-8") and not final.exists():
            txt = wikitexto("en", f"{a} Chatham Cup final")
            print(final.name, "-" if txt is None else len(txt), flush=True)
            if txt:
                final.write_text(txt, encoding="utf-8")


if __name__ == "__main__":
    main()
