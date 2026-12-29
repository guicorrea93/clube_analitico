"""Placares corrigidos por jogo, com a fonte, em data/coleta/<slug>/placares_corrigidos.csv (temporada, data, mandante,
visitante, placar_pacote, placar_certo, fonte). Caso típico: a lista de jogos da página da RSSSF não fecha a tabela da
própria página, e os placares do Futebol Nacional fecham (Paranaense 1966, achado BRAPR1-007 da revisão de 03/12).

Uso no importador: aplicar(PASTA_DADOS, ano, partidas, nome, log), depois das datas corrigidas. Linha que não acha o jogo
faz o importador parar (a lista foi feita sobre o pacote; se o jogo mudou, a linha precisa ser revista).
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

CAMPOS = ["temporada", "data", "mandante", "visitante", "placar_pacote", "placar_certo", "fonte", "gols_trocam_de_lado",
          "nao_houve_jogo"]


def ler(pasta: Path) -> list[dict]:
    f = pasta / "placares_corrigidos.csv"
    return list(csv.DictReader(open(f, encoding="utf-8"))) if f.exists() else []


def aplicar(pasta: Path, ano, partidas: list, nome, log: list[str]) -> None:
    linhas = [r for r in ler(pasta) if r["temporada"] == str(ano)]
    if not linhas:
        return
    por_chave = {(r["data"], r["mandante"], r["visitante"], r["placar_pacote"]): r for r in linhas}
    if len(por_chave) < len(linhas):
        raise ValueError(f"{ano}: placares_corrigidos.csv com duas linhas para o mesmo jogo")
    usados = set()
    for p in partidas:
        k = (p.data or "", nome(p.mandante), nome(p.visitante), f"{p.gm}-{p.gv}")
        r = por_chave.get(k)
        if not r or k in usados:
            continue
        # "wo-m" / "wo-v": pontos dados fora de campo (recurso), vitória sem gols como o W.O. (plano de coleta, "Decidido fora
        # de campo"; o mesmo do futebol_nacional.py); o placar de campo vai para a nota (Catarinense 1976, BRASC1-004)
        if r["placar_certo"] in ("wo-m", "wo-v"):
            usados.add(k)
            nota = f"[placar de campo {p.gm}-{p.gv}] pontos dados fora de campo; {r['fonte']}"
            # coluna opcional nao_houve_jogo = "sim": W.O. de verdade, o outro clube não compareceu (D-15, D-59 A); o "1-0"
            # da página não é placar de campo (Carioca 1907-1999, BRARJ1-010)
            if (r.get("nao_houve_jogo") or "") == "sim":
                venc = nome(p.mandante if r["placar_certo"] == "wo-m" else p.visitante)
                nota = f"W.O.: vitória do {venc} (a página dá {p.gm}-{p.gv}); {r['fonte']}"
            p.especial, p.gm, p.gv = r["placar_certo"], None, None
            if getattr(p, "gols", None):
                p.gols = []
            p.obs = f"{p.obs}; {nota}" if p.obs else nota
            continue
        m = re.fullmatch(r"(\d+)-(\d+)", r["placar_certo"])
        gols = getattr(p, "gols", None) or []
        # coluna opcional gols_trocam_de_lado = "sim": a página deu os autores ao outro time (Cearense 2022, os cinco
        # gols de jogadores do Fortaleza no 5-0 do Pacajus); os gols trocam de lado junto com o placar
        if (r.get("gols_trocam_de_lado") or "") == "sim":
            for g in gols:
                g["lado"] = {"mandante": "visitante", "visitante": "mandante"}.get(g.get("lado"), g.get("lado"))
        # gols de autor só ficam se já batem com o placar certo (os autores vieram da fonte que tem o placar certo)
        if gols and [sum(g.get("lado") == l for g in gols) for l in ("mandante", "visitante")] != [int(m[1]), int(m[2])]:
            raise ValueError(f"{ano}: placar corrigido num jogo com gols de autor que não batem com {r['placar_certo']}: {k}")
        usados.add(k)
        p.gm, p.gv = int(m[1]), int(m[2])
        # a nota da prorrogação ("90 minutos: 1-2; prorrogação: 0-1") refeita com o placar certo (RC5-369, PI 2009: o 2-2 é
        # 2-1 nos 90 minutos e 0-1 na prorrogação)
        if (mp := re.search(r"90 minutos: (\d+)-(\d+); prorrogação: (\d+)-(\d+)", p.obs or "")):
            a90, b90 = p.gm - int(mp[3]), p.gv - int(mp[4])
            if a90 >= 0 and b90 >= 0 and (a90, b90) != (int(mp[1]), int(mp[2])):
                p.obs = p.obs.replace(mp[0], f"90 minutos: {a90}-{b90} (a página dá {mp[1]}-{mp[2]}); prorrogação: {mp[3]}-{mp[4]}")
        nota = f"placar corrigido: {r['placar_pacote']} na página da RSSSF; {r['fonte']}"
        p.obs = f"{p.obs}; {nota}" if p.obs else nota
    faltam = [k for k in por_chave if k not in usados]
    if faltam:
        raise ValueError(f"{ano}: placares_corrigidos.csv sem jogo correspondente no pacote: {faltam[:5]}")
    log.append(f"{ano}: {len(usados)} placares corrigidos (placares_corrigidos.csv, {linhas[0]['fonte']})")
