"""Datas corrigidas por jogo, com a fonte, em data/coleta/<slug>/datas_corrigidas.csv (temporada, data_pacote, mandante,
visitante, placar, data_certa, fonte). Caso típico: o ogol grava o jogo noturno com o dia seguinte, e o Bola n@ Área e o
transfermarkt (linhagens diferentes) dão a mesma data, um dia antes (achados QC-002, QC-003 e QC-004 da revisão).

Uso no importador: aplicar(PASTA_DADOS, ano, partidas, nome, log), depois de juntar as fontes. Linha que não acha o
jogo faz o importador parar (a lista foi feita sobre o pacote; se o jogo mudou, a linha precisa ser revista).
Para refazer os arquivos a partir das listas da revisão: python coleta/comum/datas_corrigidas.py
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

CAMPOS = ["temporada", "data_pacote", "mandante", "visitante", "placar", "data_certa", "fonte"]


def ler(pasta: Path) -> list[dict]:
    f = pasta / "datas_corrigidas.csv"
    return list(csv.DictReader(open(f, encoding="utf-8"))) if f.exists() else []


def aplicar(pasta: Path, ano, partidas: list, nome, log: list[str]) -> None:
    linhas = [r for r in ler(pasta) if r["temporada"] == str(ano)]
    if not linhas:
        return
    # jogo sem data no pacote (data_pacote vazia): a chave leva o placar (o mesmo confronto pode ter mais de um jogo sem data)
    # o mesmo confronto duas vezes no mesmo dia do pacote (Baiano 1943, jogos de dias diferentes com a mesma data): a chave
    # também leva o placar
    pares = [(r["data_pacote"], r["mandante"], r["visitante"]) for r in linhas]
    chave = lambda d, m, v, pl: (d, m, v) if d and pares.count((d, m, v)) == 1 else (d, m, v, pl)
    por_chave = {chave(r["data_pacote"], r["mandante"], r["visitante"], r["placar"]): r for r in linhas}
    if len(por_chave) < len(linhas):
        raise ValueError(f"{ano}: datas_corrigidas.csv com duas linhas para o mesmo jogo")
    usados = set()
    for p in partidas:
        d, pm, pv, pl = p.data or "", nome(p.mandante), nome(p.visitante), f"{p.gm}-{p.gv}"
        k = (d, pm, pv, pl) if (d, pm, pv, pl) in por_chave else chave(d, pm, pv, pl)
        r = por_chave.get(k)
        # a linha com placar só vale para o jogo de mesmo placar (o outro jogo do confronto no mesmo dia fica como está;
        # se nenhum jogo tiver o placar, a linha sobra e a importação para)
        if not r or k in usados or (r["placar"] and r["placar"] != pl):
            continue
        usados.add(k)
        p.data = r["data_certa"]
    faltam = [k for k in por_chave if k not in usados]
    # o jogo que perdeu a data herdada da rodada de cima (revisão de 23/12, item 5: a rodada sem data não herda mais): a
    # linha vale para o único jogo do confronto, com o mesmo placar, que ficou sem data
    for k in list(faltam):
        r = por_chave[k]
        if not r["data_pacote"] or not r["placar"]:
            continue
        sem_data = [p for p in partidas if not p.data and nome(p.mandante) == r["mandante"] and
                    nome(p.visitante) == r["visitante"] and f"{p.gm}-{p.gv}" == r["placar"]]
        if len(sem_data) == 1:
            sem_data[0].data = r["data_certa"]
            usados.add(k)
            faltam.remove(k)
    # a linha que o leitor já resolve (o jogo está com a data certa: "Leg 4 [May 28]" e "[May 07, 14 and 21, 1950]", lidos
    # desde a revisão de 23/12, item 5) não é falta
    feitos = {(p.data, nome(p.mandante), nome(p.visitante), f"{p.gm}-{p.gv}") for p in partidas}
    ja_certas = [k for k in faltam if (por_chave[k]["data_certa"], por_chave[k]["mandante"], por_chave[k]["visitante"],
                                       por_chave[k]["placar"]) in feitos]
    if ja_certas:
        log.append(f"{ano}: {len(ja_certas)} linha(s) do datas_corrigidas.csv já com a data certa pela página (o leitor "
                   f"lê a data): podem sair do arquivo")
        faltam = [k for k in faltam if k not in ja_certas]
    if faltam:
        raise ValueError(f"{ano}: datas_corrigidas.csv sem jogo correspondente no pacote: {faltam[:5]}")
    log.append(f"{ano}: {len(usados)} datas corrigidas (datas_corrigidas.csv; ex.: {linhas[0]['mandante']} x "
               f"{linhas[0]['visitante']} {linhas[0]['data_pacote']} -> {linhas[0]['data_certa']}, {linhas[0]['fonte']})")


# listas da revisão (revisao/QC/, só leitura) e os anos que o plano manda corrigir (docs/revisao/plano-coleta-brasil.md)
PLANO = {"bra-serie-c": {"2010", "2013", "2015", "2019", "2026"}, "bra-serie-d": {"2010", "2021", "2026"},
         "bra-copa-do-brasil": {"2008", "2014", "2015", "2018", "2024"}}
ACHADO = {"bra-serie-c": "QC-002", "bra-serie-d": "QC-003", "bra-copa-do-brasil": "QC-004"}


def gerar(raiz: Path) -> None:
    saida: dict[str, list[list]] = {s: [] for s in PLANO}
    tres = re.compile(r"^(\S+) (\d{4}) \| pacote (\d{4}-\d\d-\d\d) (.+?) (\d+)-(\d+) (.+?) \(fonte [^)]*\) \| bola e tm: (\d{4}-\d\d-\d\d)")
    for l in open(raiz / "revisao" / "QC" / "saida_datas_3fontes.txt", encoding="utf-8"):
        m = tres.match(l)
        if m and m[1] in PLANO and m[2] in PLANO[m[1]]:
            saida[m[1]].append([m[2], m[3], m[4], m[7], f"{m[5]}-{m[6]}", m[8],
                                f"Bola n@ Área e transfermarkt ({ACHADO[m[1]]})"])
    tm = re.compile(r"^(\S+) (2026) \| pacote (\d{4}-\d\d-\d\d) (.+?) (\d+)-(\d+) (.+?)\s+(?:\d\d:\d\d\s+)?\| tm (\d{4}-\d\d-\d\d)")
    for l in open(raiz / "revisao" / "QC" / "saida_tm_2026.txt", encoding="utf-8"):
        m = tm.match(l)
        if m and m[1] in PLANO:
            saida[m[1]].append([m[2], m[3], m[4], m[7], f"{m[5]}-{m[6]}", m[8],
                                f"transfermarkt e Futebol Nacional, jogo noturno ({ACHADO[m[1]]})"])
    # data da página da RSSSF contra o ogol e o Bola n@ Área juntos, todos os anos da lista (achado QC-006)
    ob = re.compile(r"^(\S+) (\d{4}) \| pacote (\d{4}-\d\d-\d\d) (.+?) (\d+)-(\d+) (.+?) \([^)]*\) \| ogol e bola: (\d{4}-\d\d-\d\d)")
    for l in open(raiz / "revisao" / "QC" / "saida_datas_ogol_bola.txt", encoding="utf-8"):
        m = ob.match(l)
        if m and m[1] in PLANO:
            saida[m[1]].append([m[2], m[3], m[4], m[7], f"{m[5]}-{m[6]}", m[8], "ogol e Bola n@ Área contra a RSSSF (QC-006)"])
    for slug, linhas in list(saida.items()):
        juntas: dict[tuple, list] = {}
        for x in linhas:   # o mesmo jogo em duas listas: junta as fontes se a data bate; senão, para
            k = tuple(x[:4])
            if k in juntas and juntas[k][5] != x[5]:
                raise ValueError(f"{slug}: listas com datas diferentes para o mesmo jogo: {k}")
            juntas[k] = juntas[k][:6] + [f"{juntas[k][6]}; {x[6]}"] if k in juntas else x
        saida[slug] = linhas = list(juntas.values())
        f = raiz / "data" / "coleta" / slug / "datas_corrigidas.csv"
        with open(f, "w", encoding="utf-8", newline="") as arq:
            w = csv.writer(arq)
            w.writerow(CAMPOS)
            w.writerows(sorted(linhas))
        print(slug, len(linhas), "datas")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    gerar(Path(__file__).resolve().parents[2])
