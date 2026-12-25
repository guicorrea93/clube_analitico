"""Jogos da Wikipédia em espanhol (data/coleta/chi-1/wikipedia/es_<ano>.txt), para os anos que a RSSSF não tem.

Lê as tabelas da seção "Fixture" (uma por rodada, "Fecha N", ou uma só com todos os jogos, com data e cancha) e, em 1916,
a "Tabla de resultados" (tabela cruzada: linha = mandante, coluna = visitante). Devolve os jogos na mesma estrutura do
leitor da RSSSF (rsssf_sul.Jogo), com texto "wiki-es_<ano>:<linha>".

Seções que entram: o campeonato (fase única), "Grupo A – Ronda de Campeonato" (fase final), "Grupo B – Ronda de Descenso"
(grupo do rebaixamento), o desempate do título e o da permanência. Ficam de fora o repechaje, a liguilla e as rondas de
ascenso, que juntam clubes da 2ª divisão ou não valem para o título.

Desde 24/12/2026 (item 5 do parecer da revisão de 23/12) o leitor é o comum (jogos_fixture em
coleta/comum-sulamerica/wikipedia_jogos_sul.py), o mesmo da chi-1 e da uru-1; aqui fica só a pasta.

Uso: jogos(ano) -> list[Jogo]; python coleta/chi-1/wikipedia_jogos.py <ano> (resumo)
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import wikipedia_jogos_sul as _wjs  # noqa: E402
from rsssf_sul import Jogo  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "chi-1" / "wikipedia"
MESES = _wjs.MESES
_fase = _wjs._fase_fixture
_limpa = _wjs._limpa_fixture
_data = _wjs._data_fixture
_placar = _wjs._placar_fixture


def jogos(ano: int) -> list[Jogo]:
    return _wjs.jogos_fixture(PASTA, ano)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js = jogos(int(a))
        fases = {}
        for j in js:
            fases[j.fase] = fases.get(j.fase, 0) + 1
        print(a, len(js), "jogos", fases, js[:2])
