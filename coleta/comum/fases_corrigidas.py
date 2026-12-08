"""Fases corrigidas por jogo, com a fonte, em data/coleta/<slug>/fases_corrigidas.csv (temporada, data, mandante,
visitante, placar, fase_certa, fonte). Caso típico: a página da RSSSF ou o calendário do ogol juntam numa fase só o turno, o
quadrangular extra, as decisões de turno e o mata-mata do título, e o Futebol Nacional dá a fase de cada jogo (Carioca
2017-2020, achado BRARJ1-004 da revisão de 03/12).

Uso no importador: aplicar(PASTA_DADOS, ano, partidas, nome, log), depois de juntar as fontes e de aplicar as datas
corrigidas. Linha que não acha o jogo faz o importador parar (a lista foi feita sobre o pacote; se o jogo mudou, a linha
precisa ser revista).
"""
from __future__ import annotations

import csv
from pathlib import Path

CAMPOS = ["temporada", "data", "mandante", "visitante", "placar", "fase_certa", "fonte"]


def ler(pasta: Path) -> list[dict]:
    f = pasta / "fases_corrigidas.csv"
    return list(csv.DictReader(open(f, encoding="utf-8"))) if f.exists() else []


def aplicar(pasta: Path, ano, partidas: list, nome, log: list[str]) -> None:
    linhas = [r for r in ler(pasta) if r["temporada"] == str(ano)]
    if not linhas:
        return
    por_chave = {(r["data"], r["mandante"], r["visitante"]): r for r in linhas}
    usados = set()
    for p in partidas:
        k = (p.data, nome(p.mandante), nome(p.visitante))
        r = por_chave.get(k)
        if not r or k in usados:
            continue
        if r["placar"] and r["placar"] != f"{p.gm}-{p.gv}":
            raise ValueError(f"{ano}: fase corrigida com placar diferente no pacote: {k} {p.gm}-{p.gv} x {r['placar']}")
        usados.add(k)
        p.fase = r["fase_certa"]
    faltam = [k for k in por_chave if k not in usados]
    if faltam:
        raise ValueError(f"{ano}: fases_corrigidas.csv sem jogo correspondente no pacote: {faltam[:5]}")
    log.append(f"{ano}: {len(usados)} fases corrigidas (fases_corrigidas.csv, {linhas[0]['fonte']})")
