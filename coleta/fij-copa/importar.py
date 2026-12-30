"""FACT, Fiji FA Cup Tournament (fij-copa): a copa nacional de Fiji, desde 1991, entre os distritos da 1ª divisão (os
mesmos times da fij-1), num torneio de poucos dias numa sede só: dois grupos (de 5 até 2013, de 4 desde então),
semifinais e final (às vezes 3º lugar). Grava o pacote em data/coleta/fij-copa/pacote/ e o relatório em
docs/coleta/fij-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: a FACT de 1991 a 2026 (35 edições; não houve
em 2021, pela covid). Ficam para a fase 4 (outros torneios nacionais) o Inter-District Championship (IDC, desde 1938), a
Battle of the Giants (desde 1978), a Champions versus Champions (supercopa) e o National Club Championship. 1997: título
dividido entre Ba e Labasa (0-0 na final): co-campeões, sem vice (plano de coleta, "Título dividido"). Clubes com os
nomes da fij-1 (coleta/fij-1/clubes_fij.py).

Fontes: RSSSF (páginas de temporada fiji91 a fiji2026: os jogos; fijicuphist: a lista de finais) e Wikipédia ("Fiji FA
Cup Tournament": as finais, para conferir). Classificação calculada (fase alcançada; depois pontos, 3 por vitória, saldo
e gols pró), como nas outras copas.

Uso: python coleta/fij-copa/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.append(str(AQUI.parent / "comum-oceania"))   # rsssf_oce.formato_incompleto
import rsssf_oce  # noqa: E402
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
import ler as L  # noqa: E402

SLUG = "fij-copa"
PACOTE = RAIZ / "data" / "coleta" / SLUG / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
GR, SF, T3, FI = L.GR, L.SF, L.T3, L.FI
ANOS = [a for a in range(1991, 2027) if a != 2021]
SO_LISTA = {1993, 1994}   # sem seção da FACT que valha: a final vem da lista de campeões
CO_CAMPEAO = {1997: ("Ba FC", "Labasa")}

# (ano, mandante, resultado, visitante) como a RSSSF escreve -> mudanças no jogo
FIJI_FA_2004 = (" (web.archive.org/web/20041029/http://www.fijifootball.com/show/FijiFACT/2004/Fact2004.html, cópia de "
                "29/10/2004)")   # a fonte da nota dos 3 jogos de 2004 (RC5-473)
CORRIGE: dict[tuple, dict] = {
    (1999, "Labasa", "abd", "Lautoka"): {"especial": "awd", "gm": 2, "gv": 1, "aet": True, "vencedor": "Labasa",
                                         "obs": "abandonado na prorrogação com 2-1 para o Labasa: o Lautoka saiu de campo; a "
                                                "taça foi dada ao Labasa (a lista da RSSSF e a Wikipédia dão 2-1)"},
    (1999, "Labasa", "bt", "Nadi?"): {"especial": "emp", "pen_m": 10, "pen_v": 9, "vencedor": "Labasa",
                                      "obs": "empate sem placar conhecido; o Labasa venceu nos pênaltis (10-9); a RSSSF põe o "
                                             "adversário com dúvida (\"Nadi?\")"},
    (2005, "Nadi", "awd", "Nasinu"): {"gm": 1, "gv": 0, "vencedor": "Nadi",
                                      "obs": "vitória dada ao Nadi: o jogo foi abandonado com 1-0, depois de uma briga e da saída "
                                             "do Nasinu; vale o 1-0 (é o que a tabela da RSSSF conta)"},
    # 2001 (revisão de 30/12/2026, RC5-472): a Fiji Times de 29/05/2001 ("Published in The Fiji Times on Tuesday, May 29,
    # 2001": "Nadroga sent defending champions Lautoka out of the Fiji Bitter FACT tournament at Lawaqa Park yesterday ...
    # just a game away") dá a semifinal em 28/05 (D-245) e a final depois dela
    (2001, "Lautoka", "0-1", "Nadroga"): {"data": "2001-05-28",
                                          "nota_data": "data entre 24 e 28/05 (a página dá só o intervalo; dia da Fiji Times)"},
    (2001, "Nadroga", "1-1", "Labasa"): {"nota_data": "data depois de 28/05 (a página dá \"May 24-28\"; a semifinal Nadroga "
                                                      "1-0 Lautoka foi em 28/05, e no dia seguinte a Fiji Times diz que o Nadroga "
                                                      "estava \"just a game away\")"},
    # 2004 (RC5-473): o placar da RSSSF fica; o do site da Fiji FA (fijifootball.com/show/FijiFACT/2004/Fact2004.html, no
    # Internet Archive) vai para a nota (D-42, D-55, D-205)
    (2004, "Navua", "2-0", "Labasa"): {"obs": "o site da Fiji FA dá Navua 0-2 Labasa" + FIJI_FA_2004},
    (2004, "Lautoka", "2-2", "Rewa"): {"obs": "o site da Fiji FA dá Lautoka 1-1 Rewa" + FIJI_FA_2004},
    (2004, "Nadi", "1-1", "Nasinu"): {"obs": "o site da Fiji FA dá Nadi 2-2 Nasinu" + FIJI_FA_2004},
    # a semifinal que a RSSSF dá só "bt": 1-0 pela Fiji Village (archive.fijivillage.com/article.php?id=171102, 13/06/2011:
    # "Labasa defeated host Lautoka 1-0 a few minutes ago in the second semifinal"; busca de 30/12/2026, FIJC-002)
    (2011, "Labasa", "bt", "Lautoka"): {"especial": "", "gm": 1, "gv": 0,
                                        "obs": "1-0 pela Fiji Village (13/06/2011, gol de Maciu Dunadamu); a RSSSF diz só que o "
                                               "Labasa venceu"},
    (2011, "Navua", "lt", "Labasa"): {"obs": "vitória do Labasa sem placar conhecido (a tabela da RSSSF conta a vitória sem gols)"},
    (2020, "Rewa", "abd", "Nadi"): {"fora": True},   # o mesmo jogo, terminado em 05/12 (a linha de baixo)
    # completado do intervalo, não rejogado: a data do início e a nota (D-259; D-261 do Guilherme, 29/12/2026)
    (2020, "Rewa", "1-2", "Nadi"): {"data": "2020-11-28",
                                    "obs": "suspenso em 28/11/2020 (no intervalo, com 0-1, pelo gramado impraticável) e "
                                           "completado em 05/12/2020"},
}
DATA_CORRIGE = {(2007, "2007-04-06"): ("2007-05-06", "a RSSSF põe 6 de abril; o torneio foi de 3 a 6 de maio")}
TRADUZ = {   # notas da RSSSF (sem o "aet" e os pênaltis) -> observação
    "?? - probably Nadroga win": "a RSSSF marca o placar com dúvida (\"provavelmente vitória do Nadroga\")",
    "also reported 3-1": "também publicado como 3-1", "also reported 4-0": "também publicado como 4-0",
    "inferred": "placar deduzido pela RSSSF a partir da tabela", "full time": "", "second half": "",
    "title and prize were shared": "título e prêmio divididos",
}
OBS = {
    1991: "primeira edição, em Ba; a RSSSF só tem as semifinais e a final",
    1992: "em Labasa, de 16 a 20 de abril; a RSSSF tem as tabelas dos grupos, sem os jogos",
    1993: "a RSSSF (lista de campeões) e a Wikipédia dão a final Nadroga 2-0 Tavua; a página da RSSSF de 1993 põe \"Ba 1-0 "
          "Labasa\" como final da FACT, jogo que deve ser de outro torneio (fica de fora)",
    1994: "a final vem da lista de campeões da RSSSF (a Wikipédia confirma)",
    1997: "título dividido entre Ba e Labasa (0-0 na final): co-campeões",
    1999: "final abandonada na prorrogação (o Lautoka saiu de campo com 2-1 para o Labasa); a taça foi dada ao Labasa",
    2000: "a RSSSF diz que os jogos tiveram um tempo só, salvo a final; as tabelas publicadas têm dúvidas nos pontos",
    2009: "jogos de 2 tempos de 30 minutos, prorrogação de 2x10 (RSSSF)",
    2010: "a 1ª rodada (22 e 23 de maio) foi jogada antes do torneio na sede (Churchill Park, Lautoka)",
    2011: "a RSSSF não tem o resultado de 3 jogos do grupo 2; as tabelas são \"based on known results\"",
    2013: "a RSSSF não tem o resultado de Nadroga x Labasa; a final foi em 11 de julho, semanas depois das semifinais",
    2020: "em Suva e Labasa, em novembro e dezembro (a temporada atrasou pela covid); sem disputa de 3º lugar",
}

TABELAS_ERRADAS = {   # tabela da RSSSF que não bate com os jogos da mesma página (os jogos ficam como estão)
    2000: "as tabelas da página têm dúvidas marcadas pela própria RSSSF (\"[7?]\", \"[9?]\", \"[0?]\") e o placar Ba 1-0 "
          "Nadroga vem com \"?? - probably Nadroga win\"; Suva, Rewa, Nadroga e Ba não batem",
    2009: "o Lautoka aparece com 10 pontos, mas 2 vitórias e 2 empates dão 8 (erro de conta da tabela)",
    2012: "grupo 1: a tabela conta Labasa x Tavua como vitória do Labasa (os jogos dão 0-0) e um gol a mais pró e contra para "
          "o Nadroga; grupo 2: a tabela conta Nadi 4-0 Savusavu (o placar \"also reported\") mas o Suva com 1 gol contra, "
          "e com 4-0 o Nadi não fecha; os jogos ficam como a página dá",
}


def sede(ano: int, fase: str, data: str | None) -> tuple[str, str]:
    fixa = {1992: ("", "Labasa"), 1996: ("Prince Charles Park", "Nadi"), 2002: ("Lawaqa Park", "Sigatoka"),
            2003: ("Ratu Cakobau Park", "Nausori"), 2005: ("", "Nadi"), 2006: ("", "Suva"), 2007: ("Govind Park", "Ba"),
            2008: ("", "Nadi"), 2009: ("", "Suva"), 2014: ("", "Nausori"), 2019: ("Churchill Park", "Lautoka"),
            2023: ("HFC Bank Stadium", "Suva"), 2024: ("Subrail Park", "Labasa"), 2025: ("HFC Bank Stadium", "Suva"),
            2026: ("Subrail Park", "Labasa")}
    if ano in fixa:
        return fixa[ano]
    d = data or ""
    rcp, cp, sp = ("Ratu Cakobau Park", "Nausori"), ("Churchill Park", "Lautoka"), ("Subrail Park", "Labasa")
    regras = {1998: rcp if fase == FI else None, 2010: cp if d >= "2010-05-27" else None,
              2015: ("Prince Charles Park", "Nadi") if d >= "2015-05-07" else None, 2016: sp if fase == GR else rcp,
              2018: cp if fase == SF else rcp, 2020: ("ANZ Stadium", "Suva") if d and d <= "2020-11-22" else sp,
              2022: ("Lawaqa Park", "Sigatoka") if fase != GR else None}
    return regras.get(ano) or ("", "")


def resolver(j: L.Jogo) -> bool:
    """Preenche clubes, placar, pênaltis, especial, vencedor e observação. False: o jogo sai."""
    c = CORRIGE.get((j.ano, j.nome_m, j.res, j.nome_v), {})
    if c.get("fora"):
        return False
    j.mandante, j.visitante = L.clube(j.nome_m, j.ano), L.clube(j.nome_v, j.ano)
    nota = j.nota.strip("[]() ")
    j.aet = bool(re.search(r"\baet\b", nota))
    if (mp := re.search(r"(\d+)-(\d+)\s*(?:on\s+)?pen(?:alties)?", nota)):
        j.pen_m, j.pen_v = int(mp[1]), int(mp[2])
    resto = re.sub(r"aet,?|\d+-\d+\s*(?:on\s+)?pen(?:alties)?|\[|\]", "", nota).strip(" ,;")
    if (mr := re.match(r"^(\d+)-(\d+)$", j.res)):
        j.gm, j.gv = int(mr[1]), int(mr[2])
    elif j.res in ("bt", "lt"):
        # vitória sem placar conhecido: jogo disputado, não W.O. (revisão de 23/12: código próprio, com o vencedor)
        j.especial = "vit_m" if j.res == "bt" else "vit_v"
        j.vencedor = j.mandante if j.res == "bt" else j.visitante
        j.obs.append(f"vitória do {j.vencedor} sem placar conhecido (a RSSSF diz só quem venceu)")
    elif j.res == "drw":
        j.especial = "emp"
        j.obs.append("empate sem placar conhecido (a RSSSF diz só que foi empate)")
    elif j.res == "awd":
        j.especial = "awd"
    if c:
        resto = ""
        for k in ("especial", "gm", "gv", "pen_m", "pen_v", "aet", "data"):
            if k in c:
                setattr(j, k, c[k])
        if "vencedor" in c:
            j.vencedor = L.clube(c["vencedor"], j.ano)
        if c.get("nota_data"):   # a nota da data no lugar da do intervalo (D-245; RC5-472)
            j.obs = [c["nota_data"] if o.startswith("data entre") else o for o in j.obs]
        if c.get("obs"):
            j.obs = [c["obs"]] if j.especial in ("emp", "awd") or j.res in ("lt", "bt") else j.obs + [c["obs"]]
    elif resto:
        assert resto in TRADUZ, (j.ano, j.nome_m, j.nome_v, resto)
        if TRADUZ[resto]:
            j.obs.append(TRADUZ[resto])
    if j.vencedor is None and j.gm is not None:
        if j.gm != j.gv:
            j.vencedor = j.mandante if j.gm > j.gv else j.visitante
        elif j.pen_m is not None and j.pen_m != j.pen_v:
            j.vencedor = j.mandante if j.pen_m > j.pen_v else j.visitante
    if j.vencedor is None and j.especial == "emp" and j.pen_m is not None:
        j.vencedor = j.mandante if j.pen_m > j.pen_v else j.visitante
    if j.data and (j.ano, j.data) in DATA_CORRIGE:
        j.data, txt = DATA_CORRIGE[(j.ano, j.data)]
        j.obs.append(txt)
    if j.data_aprox:
        j.obs.append(rsssf_oce.nota_incerta(j.data))   # D-246
    if j.aet and not any("prorrogação" in o for o in j.obs):
        j.obs.insert(0, "depois da prorrogação")
    return True


def tabelas_do_ano(tabs: list[L.Tabela], ano: int) -> dict[str, list[dict]]:
    """Grupo -> linhas (nomes já resolvidos), sem as tabelas repetidas; rótulo repetido com outros times (2003: "Pool A"
    duas vezes) vira a letra seguinte."""
    out: dict[str, list[dict]] = {}
    for t in tabs:
        for r in t.linhas:
            r["clube"] = L.clube(r["nome"], ano)
        times = {r["clube"] for r in t.linhas}
        g = t.grupo or "?"
        if g in out and {r["clube"] for r in out[g]} == times:
            continue
        while g in out:
            g = chr(ord(g) + 1)
        out[g] = t.linhas
    return out


def placar_de(j: L.Jogo) -> str:
    if j.gm is None:
        return {"vit_m": f"vitória do {j.vencedor} (sem placar)", "vit_v": f"vitória do {j.vencedor} (sem placar)",
                "wo": f"vitória do {j.vencedor} (W.O.)", "emp": "empate (sem placar)", "awd": f"vitória dada ao {j.vencedor}"}[j.especial]
    s = f"{j.gm}-{j.gv}" + (" (prorrogação)" if j.aet else "")
    return s + (f", {j.pen_m}-{j.pen_v} nos pênaltis" if j.pen_m is not None else "")


def estatisticas(jogos: list[L.Jogo], tabs: dict[str, list[dict]], com_tabela: bool) -> dict[str, dict]:
    nivel = {GR: 0, SF: 1, T3: 1, FI: 2}
    s: dict[str, dict] = defaultdict(lambda: {"j": 0, "v": 0, "e": 0, "d": 0, "gp": 0, "gc": 0, "fase": 0})
    if com_tabela:   # 1992: grupos só pela tabela publicada
        for linhas in tabs.values():
            for r in linhas:
                x = s[r["clube"]]
                for k in ("j", "v", "e", "d", "gp", "gc"):
                    x[k] += r[k]
    for j in jogos:
        for c, a, b in ((j.mandante, j.gm, j.gv), (j.visitante, j.gv, j.gm)):
            x = s[c]
            x["fase"] = max(x["fase"], nivel[j.fase])
            x["j"] += 1
            if j.especial == "emp" or (a is not None and a == b):
                x["e"] += 1
            elif (a is not None and a > b) or (a is None and j.vencedor == c):
                x["v"] += 1
            else:
                x["d"] += 1
            x["gp"] += a or 0
            x["gc"] += b or 0
    return s


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    lista, wiki = L.lista_campeoes(), L.wikipedia_finais()
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, resumo, sem_res_todos, difs = [], [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in ANOS:
        if ano in SO_LISTA:
            f = lista[ano]
            jogos = [L.Jogo(ano, 0, FI, None, None, f["m"], f["v"], f"{f['gm']}-{f['gv']}", "")]
            tabs_brutas, sem_res, ref_pag = [], [], "fijicuphist"
        else:
            jogos, tabs_brutas, sem_res = L.ler(ano)
            ref_pag = L.pagina(ano)
        jogos = [j for j in jogos if resolver(j)]
        tabs = tabelas_do_ano(tabs_brutas, ano)
        sem_res_todos += sem_res
        for j in jogos:
            if j.fase == GR:
                g = [k for k, ls in tabs.items() if {j.mandante, j.visitante} <= {r["clube"] for r in ls}]
                assert len(g) == 1, (ano, j.mandante, j.visitante, g)
                j.grupo = g[0]
        fases = [f for f in L.FASES if any(j.fase == f for j in jogos) or (f == GR and tabs)]
        fin = [j for j in jogos if j.fase == FI]
        assert len(fin) == 1, (ano, len(fin))
        fin = fin[0]
        # a final contra a lista da RSSSF e a Wikipédia
        f = lista[ano]
        if {L.clube(f["m"], ano), L.clube(f["v"], ano)} != {fin.mandante, fin.visitante}:
            difs.append(f"{ano}: final da página {fin.mandante} x {fin.visitante}; lista {f['m']} x {f['v']}")
        w = wiki.get(ano)
        if ano in CO_CAMPEAO:
            camp, co = CO_CAMPEAO[ano]
            vice = ""
        else:
            camp, co = fin.vencedor, ""
            vice = fin.visitante if camp == fin.mandante else fin.mandante
            if L.clube(f["m"], ano) != camp:
                difs.append(f"{ano}: campeão {camp}; lista da RSSSF {f['m']}")
            if w and L.clube(w["campeao"], ano) != camp:
                difs.append(f"{ano}: campeão {camp}; Wikipédia {w['campeao']}")
        terc = next((j.vencedor for j in jogos if j.fase == T3), None)
        gols = 0
        for n, j in enumerate(sorted(jogos, key=lambda x: (L.FASES.index(x.fase), x.data or "", x.linha)), 1):
            nomes[j.mandante][f"rsssf:{L.ERROS.get(j.nome_m, j.nome_m)}"].append(ano)
            nomes[j.visitante][f"rsssf:{L.ERROS.get(j.nome_v, j.nome_v)}"].append(ano)
            gols += (j.gm or 0) + (j.gv or 0)
            est, cid = sede(ano, j.fase, j.data)
            pa_l.append([f"{ano}-{n:04d}", ano, j.fase, j.grupo, j.rodada or "", j.data or "", "", j.mandante, j.visitante,
                         "" if j.gm is None else j.gm, "" if j.gv is None else j.gv, "" if j.pen_m is None else j.pen_m,
                         "" if j.pen_v is None else j.pen_v, j.especial, est, cid, "",
                         "RSSSF (lista de campeões)" if ano in SO_LISTA else "RSSSF", f"rsssf:{ref_pag}:{j.linha}",
                         j.gols_texto, "; ".join(o for o in j.obs if o)])
        com_tabela = ano == 1992
        s = estatisticas(jogos, tabs, com_tabela)
        for g, ls in tabs.items():
            for r in ls:
                tp_l.append([ano, GR, g, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"],
                             f"RSSSF ({ref_pag})"])
        # conferência das tabelas: calculada só com os jogos dos grupos
        conf, div, div_txt = 0, 0, []
        if not com_tabela:
            sg = estatisticas([j for j in jogos if j.fase == GR], {}, False)
            for g, ls in tabs.items():
                erradas = [r["nome"] for r in ls if [sg[r["clube"]][k] for k in ("j", "v", "e", "d", "gp", "gc")] + [3 * sg[r["clube"]]["v"] + sg[r["clube"]]["e"]]
                           != [r[k] for k in ("j", "v", "e", "d", "gp", "gc", "pts")]]
                if erradas:
                    div += 1
                    div_txt.append(f"grupo {g}: {', '.join(erradas)}")
                else:
                    conf += 1
        primeiros = [c for c in (camp, co, vice, terc) if c]
        ordem = sorted(s, key=lambda c: (primeiros.index(c) if c in primeiros else 9, -s[c]["fase"], -(3 * s[c]["v"] + s[c]["e"]),
                                         -(s[c]["gp"] - s[c]["gc"]), -s[c]["gp"], c))
        nomes_fase = {0: GR, 1: SF, 2: FI}
        for k, c in enumerate(ordem, 1):
            x = s[c]
            cl_l.append([ano, k, c, x["j"], x["v"], x["e"], x["d"], x["gp"], x["gc"], 3 * x["v"] + x["e"], "",
                         "campeao" if c in (camp, co) else "vice" if c == vice else "",
                         "calculada (fase alcançada, pontos, saldo, gols pró)" + ("; grupos pela tabela publicada" if com_tabela else ""),
                         f"alcançou: {nomes_fase[x['fase']].lower()}"])
        # formato da edição
        ng = len(tabs)
        tam = sorted({len(ls) for ls in tabs.values()})
        ko = "semifinais, 3º lugar e final" if T3 in fases else "semifinais e final" if SF in fases else "final"
        if tabs:
            formato = f"{'dois' if ng == 2 else ng} grupos de {'/'.join(map(str, tam))}, {ko}"
            if com_tabela:
                formato += " (jogos incompletos: só as tabelas dos grupos)"
            elif sem_res:
                formato += f" (jogos incompletos: {len(sem_res)} sem resultado na RSSSF)"
        elif ano in SO_LISTA:
            formato = "só a final (da lista de campeões da RSSSF)"
        else:
            formato = f"{'só as semifinais e a final' if SF in fases else 'só a final'} (jogos incompletos)"
        n_clubes = sum(len(ls) for ls in tabs.values()) or ""
        for k, fz in enumerate(fases, 1):
            fa_l.append([ano, k, fz, "grupos" if fz == GR else "mata_mata", ng if fz == GR else "",
                         "pontos_corridos" if fz == GR else "jogo_unico",
                         "turno único; 3 pontos por vitória" if fz == GR else "jogo único; empate: prorrogação e pênaltis"])
        fontes = "RSSSF (lista de campeões) + Wikipédia" if ano in SO_LISTA else "RSSSF + Wikipédia (final)"
        ed_l.append([ano, ano, ano, f"Fiji FA Cup Tournament {ano}", n_clubes, 3 if tabs else "", rsssf_oce.formato_incompleto(formato), camp, vice, co, fontes,
                     OBS.get(ano, ""), ""])
        esperados = sum(len(ls) * (len(ls) - 1) // 2 for ls in tabs.values()) + (2 if SF in fases else 0) + (1 if T3 in fases else 0) + 1
        co_l.append([ano, len(jogos), esperados if tabs else "", conf, div, gols, 0,
                     "; ".join([f"final: {placar_de(fin)}", *div_txt])])
        resumo.append((ano, len(jogos), esperados if tabs else "-", gols, camp + (f" e {co}" if co else ""), vice, terc or "", formato, conf, div))
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], [])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes):
        cidade, regiao = L.CLUBES.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "FIJ", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    # edições só com o campeão ou só com a final: a regra única das copas (revisão de 23/12)
    print("classificação mínima:", rsssf_oce.classificacao_minima(PACOTE), "linhas acrescentadas")
    comp = {"slug": SLUG, "nome": "Fiji FA Cup Tournament", "nome_curto": "FACT", "tipo": "copa", "nivel": None, "pais": "FIJ",
            "pais_nome": "Fiji", "regiao": None, "confederacao": "OFC", "rotulo_painel": "FACT (Copa de Fiji)",
            "menu_painel": "Fiji · FACT (copa)", "do_painel": "da FACT", "o_painel": "a FACT",
            "observacao": "A copa nacional de Fiji (Fiji FA Cup Tournament, ou FF Cup), desde 1991, entre os distritos da 1ª "
                          "divisão: um torneio de poucos dias numa sede só, com dois grupos, semifinais e final. Não houve em "
                          "2021 (covid); em 1997 o título foi dividido entre Ba e Labasa."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    relatorio(resumo, sem_res_todos, difs)
    for r in resumo:
        print(f"{r[0]}: {r[1]}/{r[2]} jogos, {r[3]} gols, campeão {r[4]}, vice {r[5] or '-'}, tabelas {r[8]} ok {r[9]} div; {r[7]}")
    print("sem resultado:", len(sem_res_todos), "| diferenças:", difs or "nenhuma")


def relatorio(resumo: list, sem_res: list[str], difs: list[str]) -> None:
    jogos, gols = sum(r[1] for r in resumo), sum(r[3] for r in resumo)
    out = ["# Coleta: FACT, Fiji FA Cup Tournament (`fij-copa`)", "",
           "Gerado por `python coleta/fij-copa/importar.py`. Pacote em `data/coleta/fij-copa/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (1991 a 2026; não houve em 2021, pela covid), {jogos} jogos, {gols} gols.",
           "- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/fij-copa/importar.py`): a FACT, copa nacional "
           "de Fiji, entre os distritos da 1ª divisão (os times da `fij-1`). Ficam para a fase 4 o Inter-District Championship "
           "(IDC), a Battle of the Giants, a Champions versus Champions (supercopa) e o National Club Championship.",
           "- 1997: título dividido entre Ba e Labasa (0-0 na final): co-campeões, sem vice.", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/fij-copa/rsssf/`, `baixar_rsssf.py`): páginas de temporada fiji91 a fiji2026 (seção da "
           "FACT: jogos, tabelas dos grupos e mata-mata) e fijicuphist (lista de finais). fiji91, fiji95 e fiji96 foram "
           "baixadas agora; as outras vêm de `data/coleta/fij-1/rsssf/`.",
           "- **Wikipédia** (\"Fiji FA Cup Tournament\", `baixar_wikipedia.py`): a tabela de finais, para conferir o campeão. "
           "As sedes dela às vezes diferem das da RSSSF (2008: Suva x Nadi); vale a RSSSF.",
           "- A FBC News publica contagens de títulos por distrito que não batem com as finais; não foi usada.", "",
           "## Edição a edição", "",
           "| Ano | Jogos | Esperados | Gols | Campeão | Vice | 3º | Tabelas ok/div | Formato |", "|---|---|---|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {e} | {g} | {c} | {v or '-'} | {t or '-'} | {ok}/{dv} | {fm} |" for a, n, e, g, c, v, t, fm, ok, dv in resumo]
    out += ["", "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            "- Jogos em que a RSSSF diz só quem venceu (\"bt\", \"lt\") entram como vitória sem placar (`vit_m`/`vit_v`), com a observação; o "
            "empate sem placar (\"drw\") entra como \"emp\".",
            "- Grafias erradas da RSSSF: " + ", ".join(f"\"{a}\" = {b}" for a, b in L.ERROS.items()) + ".",
            "- 2003: as duas tabelas da página se chamam \"Pool A\"; a segunda vira grupo B.", "",
            "## Tabelas publicadas que não batem com os jogos", "", *[f"- {a}: {t}." for a, t in TABELAS_ERRADAS.items()], "",
            "## Jogos sem resultado na RSSSF (ficam de fora)", "", *([f"- {x}" for x in sem_res] or ["- nenhum"]), "",
            "## Conferência das finais (lista da RSSSF e Wikipédia)", "", *([f"- {x}" for x in difs] or
              ["- As 35 finais batem com a lista de campeões da RSSSF e as 34 com campeão único batem com a Wikipédia."]), "",
            "## O que não deu para coletar", "",
            "- Os grupos de 1991, 1993 a 1999 (a RSSSF tem só o mata-mata, ou só a final) e os jogos dos grupos de 1992 (só as "
            "tabelas).", "- Autores dos gols só em algumas finais (no `gols_texto`), sem minutos na maioria; cartões e público.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
