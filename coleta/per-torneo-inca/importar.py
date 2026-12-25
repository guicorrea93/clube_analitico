"""Torneo del Inca 2011 (Copa del Inca), 2014 e 2015, a copa da ADFP (per-torneo-inca).

A configuração das quatro copas da liga peruana está em coleta/per-copa-liga/copas_per.py (edições, fontes, clubes,
campeões da Wikipédia); o pacote sai pelo importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py).

Uso: python coleta/per-torneo-inca/importar.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_ARQ = Path(__file__).resolve().parent.parent / "per-copa-liga" / "copas_per.py"
_spec = importlib.util.spec_from_file_location("copas_per", _ARQ)
copas_per = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(copas_per)

# PERTI-001 (parecer de 23/12/2026, item 2): punições da tabela publicada que o importador comum das copas não leva para a
# classificação calculada. 2014: o Cienciano com 7 pontos na tabela do grupo B da RSSSF (peru2014: "7 [-4]", 2+2 pontos
# tirados por dívida com o sindicato dos jogadores, 14/05 e 31/05; Wikipédia en, "2014 Torneo del Inca": startpoints -4)
AJUSTES = {"2014": {"Cienciano": (-4, "pontos tirados (-4): RSSSF peru2014, grupo B «7 [-4]» (dívida com o sindicato dos "
                                      "jogadores); Wikipédia en: startpoints -4")}}


def aplicar_ajustes() -> None:
    """Leva os AJUSTES ao classificacao_final.csv do pacote: pontos, ajuste_pontos e a observação; o clube punido desce
    enquanto o de baixo (da mesma classificação calculada) tiver mais pontos."""
    import csv
    arq = Path(__file__).resolve().parents[2] / "data" / "coleta" / "per-torneo-inca" / "pacote" / "classificacao_final.csv"
    with open(arq, encoding="utf-8", newline="") as f:
        linhas = list(csv.reader(f))
    cab, corpo = linhas[0], linhas[1:]
    ic = {c: k for k, c in enumerate(cab)}
    for temp, ajs in AJUSTES.items():
        ed = [r for r in corpo if r[ic["temporada"]] == temp]
        for clube_, (aj, motivo) in ajs.items():
            r = next(x for x in ed if x[ic["clube"]] == clube_)
            r[ic["pontos"]] = str(int(r[ic["pontos"]]) + aj)
            r[ic["ajuste_pontos"]] = str(aj)
            r[ic["observacao"]] = "; ".join(x for x in (r[ic["observacao"]], motivo) if x)
            k = ed.index(r)
            while k + 1 < len(ed) and not ed[k + 1][ic["situacao"]] and ed[k + 1][ic["fonte"]] == r[ic["fonte"]] and \
                    int(ed[k + 1][ic["pontos"]] or 0) > int(r[ic["pontos"]]):
                ed[k], ed[k + 1] = ed[k + 1], ed[k]
                k += 1
        lugares = [k for k, x in enumerate(corpo) if x[ic["temporada"]] == temp]   # as mesmas linhas do arquivo, na ordem nova
        for pos, (k, x) in enumerate(zip(lugares, ed), 1):
            x[ic["posicao"]] = str(pos)
            corpo[k] = x
    with open(arq, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([cab] + corpo)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    copas_per.rodar("per-torneo-inca")
    aplicar_ajustes()
