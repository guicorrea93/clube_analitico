"""Outras fontes dos jogos do campeonato da Eritreia (além da RSSSF).

O ogol não tem a 1ª divisão da Eritreia: a página do país (ogol.com.br/pais/eritreia) só liga a "Taça da Eritrea", e os
nomes de competição de liga voltam para /competicoes (visto em 24/12/2026; ver baixar_ogol.py). Não há jogo para casar:
ogol() devolve sempre nenhuma ligação, e o importar segue o mesmo caminho das outras ligas da África.
"""
from __future__ import annotations

import json
from datetime import date

from edicoes import PASTA_DADOS, Edicao


def _dia(s: str | None) -> int | None:
    try:
        return date.fromisoformat(s[:10]).toordinal() if s and s[:4] != "0000" else None
    except ValueError:
        return None


def ogol_edicoes() -> list[dict]:
    """Edições de liga do ogol (data/coleta/eri-1/ogol/edicoes.json; vazia: o ogol não tem a liga)."""
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


def ogol(e: Edicao, jogos: list[dict]) -> dict:
    """Ligações dos jogos da RSSSF com o ogol: nenhuma (o ogol não tem a liga)."""
    assert not ogol_edicoes(), "o ogol passou a ter a liga da Eritreia: casar os jogos (modelo: coleta/moz-1/outras_fontes.py)"
    return {"ligado": {}, "codigo": {}, "n": 0}
