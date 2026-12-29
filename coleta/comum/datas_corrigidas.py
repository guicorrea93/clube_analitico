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


_NOTA_INTERVALO = re.compile(r"data entre (\d{2})/(\d{2}) e (\d{2})/(\d{2}) \(a página dá só o intervalo\)")


def nota_do_intervalo(partidas: list) -> None:
    """Jogo do intervalo de datas da página (D-228) que ganhou o dia de outra fonte (o ogol, o Futebol Nacional): fica o
    dia, com a nota "(a página dá só o intervalo; dia do ogol)" (D-245, 26/12); o dia fora do intervalo diz isso (RC5-244:
    Copa de 1994, "[ Jun 5 - Jun 12 ]" e o ogol em 04, 14 e 19/06)."""
    for p in partidas:
        m = _NOTA_INTERVALO.search(getattr(p, "obs", "") or "")
        if not m or not p.data:
            continue
        fonte = "do ogol" if "ogol" in (getattr(p, "fonte_id", "") or "") else "de outra fonte"
        d1, d2, dj = (int(m[2]), int(m[1])), (int(m[4]), int(m[3])), (int(p.data[5:7]), int(p.data[8:10]))
        dentro = d1 <= dj <= d2 if d1 <= d2 else (dj >= d1 or dj <= d2)   # "[Dec 28-Jan 3]": vira o ano
        novo = (f"data entre {m[1]}/{m[2]} e {m[3]}/{m[4]} (a página dá só o intervalo; dia {fonte})" if dentro else
                f"dia {fonte}, fora do intervalo que a página dá ({m[1]}/{m[2]} a {m[3]}/{m[4]})")
        p.obs = p.obs.replace(m[0], novo)


def aplicar(pasta: Path, ano, partidas: list, nome, log: list[str]) -> None:
    nota_do_intervalo(partidas)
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
        # outro jogo do confronto já está na data certa com o mesmo placar: a linha já está resolvida, e aplicá-la traria
        # este jogo para o dia do outro (RJ 2000: a seletiva Madureira 1-1 América voltou a 29/01 pela página, e a linha que
        # a levava para lá pegava o 1-1 do 1º turno, de 12/04, que sumia como repetido; revisão de 23/12, item 6)
        # (só para o jogo com data: a linha do jogo sem data leva a repetição da página para o dia do outro de propósito, e o
        # sem_repetidos a tira; RS 2021, o Gre-Nal repetido no "Final standings")
        if d and any(q is not p and (q.data or "") == r["data_certa"] and nome(q.mandante) == pm and nome(q.visitante) == pv
                     and f"{q.gm}-{q.gv}" == pl for q in partidas):
            log.append(f"{ano}: datas_corrigidas.csv: {pm} {pl} {pv} já está em {r['data_certa']} (outro jogo do confronto): "
                       f"a linha não se aplica ao de {d}")
            continue
        p.data = r["data_certa"]
    faltam = [k for k in por_chave if k not in usados]
    # o jogo que perdeu a data herdada da rodada de cima (revisão de 23/12, item 5: a rodada sem data não herda mais): a
    # linha vale para o único jogo do confronto, com o mesmo placar, que ficou sem data
    # ... e o jogo que ficou com a data da página em vez da do ogol (revisão de 23/12, item 6: a data do ogol não vence a da
    # página sem 3ª fonte; a linha foi feita sobre a data do ogol): o único jogo do confronto com o mesmo placar
    ja = {id(p) for p in partidas if (p.data or "", nome(p.mandante), nome(p.visitante)) in
          {(por_chave[k]["data_certa"], por_chave[k]["mandante"], por_chave[k]["visitante"]) for k in usados}}
    for k in list(faltam):
        r = por_chave[k]
        if not r["data_pacote"]:
            continue
        mesmo = [p for p in partidas if nome(p.mandante) == r["mandante"] and nome(p.visitante) == r["visitante"]
                 and (not r["placar"] or f"{p.gm}-{p.gv}" == r["placar"]) and id(p) not in ja]
        sem_data = [p for p in mesmo if not p.data]
        alvo = sem_data if len(sem_data) == 1 else mesmo if len(mesmo) == 1 else []
        if alvo:
            log.append(f"{ano}: datas_corrigidas.csv: {r['mandante']} x {r['visitante']} achado pelo confronto e o placar "
                       f"(data no pacote {alvo[0].data or 'nenhuma'}, na linha {r['data_pacote']}) -> {r['data_certa']}")
            alvo[0].data = r["data_certa"]
            ja.add(id(alvo[0]))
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
