"""Monta o pacote do Campeonato Laosiano (lao-1) em data/coleta/lao-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 34 edições): a lista de campeões da RSSSF inteira,
  de 1990 a 2025/26 (campeoes.py). Fora 1999 ("not known"), 2009 ("not held": a liga 2008/09 foi cancelada pelos Jogos do
  Sudeste Asiático), a 2026/27 (em andamento), as copas (Prime Minister's Cup, LFF Cup, os Jogos Nacionais, menos o de
  2000, que é o campeão da lista) e a 2ª divisão.
  - só o campeão (SO_CAMPEAO): 1990 a 1998 e 2000 (1991 e 2000 com o vice; 1993, 1995 e 1997 com o co-campeão, D-07);
  - o pódio e a final (PODIO): 2001, a National Club Championship (Banks 3-1 Ministry of the Interior, 22/03/2001);
  - o campeão e parte dos jogos (COM_JOGOS): 2002 (com o vice), 2003, 2005/06, 2006/07 e 2008, com as tabelas parciais
    da página em tabelas_publicadas (2003 depois da 2ª rodada, 2006/07 os dois últimos, 2008 depois da 3ª rodada);
  - a ordem final, os números só do campeão e parte dos jogos: 2010 (ORDEM: o "Final Ranking" da RSSSF; a tabela de 28/05
    em tabelas_publicadas);
  - a tabela final sem os gols e parte dos jogos: 2011; a tabela final inteira e parte dos jogos: 2012;
  - tabela e todos os jogos: 2004, 2005 e de 2013 a 2025/26; 2021 abandonada pela covid, sem campeão, com a tabela do
    abandono e os 6 jogos.
- Jogos: da RSSSF (com a data e a rodada); o ogol confere (2013 a 2015, 2017 a 2020 e de 2023 em diante); a tabela e a
  matriz de resultados da Wikipédia conferem (matriz em 2004, 2019, 2020 e 2025/26).
- Classificação: a tabela final da RSSSF, com o campeão em cima.
- Regras comuns (30/12/2026, fontes.datas_bloco e fontes.suspensos): D-228 (o jogo com só o intervalo, "[Jan 5,6]",
  "[Jun 6-14?]", fica sem data, com "data entre ... (a página dá só o intervalo)"; 2005 e 2008); D-246 (o dia com "?",
  "[Oct 23?]", fica, com "data incerta (a página: 23/10?)"; 2005/06, 2011 e 2014, este com o dia do ogol); D-259 (o jogo
  completado depois do minuto em que parou fica com a data do início e "suspenso em ... e completado em ..."; 2019). A
  ordem dos ids não muda (data_ordem). Sem caso de ordem da classificação (D-263): as edições são de fase única.
- Recado da revisão de 02/01/2027: os resultados sem placar "bt"/"lt" entram como jogo sem gols (vit_m/vit_v), no fim da
  temporada (LAO1-004: 2001 semifinais e disputa do 3º, 2002 e 2006/07); 2012 Eastern Star rebaixado, com a nota (D-319,
  LAO1-001); os rebaixados de 2003 e 2005/06 sem posição (REBAIXADO_FORA, LAO1-002); o placar de 2022 Master 7 x Ezra e
  as datas da 10ª rodada de 2025/26 pelo transfermarkt e o Soccerway, e as notas de mando (LAO1-003); a nota do BIS
  Master (LAO1-005); a cidade de época do SHB (D-29 a).

Uso: python coleta/lao-1/importar.py [temporada ...]   (ex.: 2004 2025/26)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402
from campeoes import lista, wiki_lista  # noqa: E402
from clubes_lao import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, CIDADE_EPOCA, CONSERTA_TEXTO, JOGO_CORRIGE, MANDO_NOTA, REBAIXADO,  # noqa: E402
                         REBAIXADO_FORA, SEM_ARTILHEIRO, SEM_HORA, TABELA_RSSSF)
from ler_rsssf import ARQUIVO, anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "lao-1"
PACOTE = DADOS / "pacote"
# sem tabela nem jogos da liga (a lista de campeões dá o campeão; a página de 1991 dá o vice)
SO_CAMPEAO = {"1990", "1991", "1992", "1993", "1994", "1995", "1996", "1997", "1998", "2000"}
# o pódio da National Club Championship de 2001 (RSSSF laos01: a final e os resultados sem placar das semifinais e
# da disputa do 3º lugar)
PODIO = {"2001": [("Bank of Laos", "campeão: venceu a final (3-1 no Ministry of the Interior, 22/03/2001)"),
                  ("Ministry of the Interior", "vice: perdeu a final"),
                  ("Vientiane Municipality", "3º lugar: venceu a disputa do 3º lugar (\"Champassak Province lt "
                                             "Vientiane Municipality\", sem o placar)"),
                  ("Champasak Province", "4º lugar: perdeu a disputa do 3º lugar")]}
# só o campeão (e o vice da página) na classificação, com os jogos conhecidos
COM_JOGOS = {"2002", "2003", "2005/06", "2006/07", "2008"}
# a tabela final que vale, quando não é a "Final Table"
TITULO_TABELA = {"2012": "Reported Final Table", "2021": "Table at abandonment"}
# só a ordem final ("Final Ranking"), com os números do campeão
ORDEM = {"2010": "Final Ranking"}
# o número de clubes das edições sem a tabela final (a classificação só tem o campeão): 2003 pela tabela da 2ª rodada,
# 2005/06 pela lista dos participantes, 2006/07 e 2008 pelo texto e pela tabela parcial da RSSSF
N_CLUBES = {"2003": 8, "2005/06": 12, "2006/07": 10, "2008": 10}
PONTOS_VITORIA = 3
TEXTO_TEMPORADA = {
    "1990": "só o campeão (a RSSSF não tem a página do ano)",
    "1991": "só o campeão e o vice (RSSSF laos91: \"Champions: Lao Army\", \"Runners-Up: Public Health Ministry (best "
            "ever league finish)\")",
    "1992": "só o campeão (a RSSSF não tem a página do ano)",
    "1993": "só os dois campeões (a RSSSF não tem a página do ano)",
    "1994": "só o campeão (a RSSSF não tem a página do ano)",
    "1995": "só os dois campeões (a RSSSF não tem a página do ano)",
    "1996": "só o campeão (RSSSF laos96: \"Champions: Lao Army\")",
    "1997": "só os dois campeões (a RSSSF não tem a página do ano)",
    "1998": "só o campeão (RSSSF laos98)",
    "2000": "só o campeão e o vice, sem o placar da final",
    "2001": "a National Club Championship de 2001 (o campeão da lista é o Banks, que ganhou a final de 22/03): dois "
            "grupos (Pool 1: Banks, Interior Ministry, Luang Prabang Province, Education Ministry e Army; Pool 2: "
            "Champassak Province, Vientiane Municipality, Industry Ministry, Khammuan Province e Savannakhet Province), "
            "dos quais a RSSSF só tem os dois primeiros de cada, sem números; semifinais \"Banks bt Vientiance "
            "Municipality\" e \"Ministry of the Interior bt Champassak Province\", sem o placar; a \"Championship League "
            "2001\" de outubro a dezembro (grupos de 4, sem resultados; \"National Bank apparently finished second\") "
            "fica fora",
    "2002": "a RSSSF só tem 3 jogos com placar da \"L League (First Division) 2002\", o campeão e o vice; não há tabela",
    "2003": "a RSSSF tem 11 jogos (rodadas 1, 2, 5? e a última, 7?) e a tabela depois da 2ª rodada (em "
            "tabelas_publicadas); a classificação final só tem o campeão; caíram o National Radio (hoje Ministry of "
            "Information and Culture) e o Education Ministry",
    "2004": "11 clubes, dois turnos (o National Radio desistiu antes do começo); o Thongkahnkham South perdeu a repescagem "
            "para o Na Video FC (3-2)",
    "2005": "11 clubes, dois turnos; a RSSSF anota entre colchetes os gols da tabela do site do Kanlagna FC, que dão "
            "\"a total goal difference of +5\" (National Public Security 41-25, Lao-American College 47-18, No. 8 Road "
            "Construction 9-68); 8 resultados (7 de 6 a 14/06 e um sem data) são inferidos pela RSSSF (\"Inferred "
            "Results\"); o Prime Minister's Office ganhou a repescagem do Trio FC (sem placar)",
    "2005/06": "12 clubes (a lista \"(Known) Participants\" da RSSSF: Vientiane FC, MCTPC, Ministry of Public Security, "
               "Lao-American College, Army, Bank, National University, Lao Journalists' Association, Vilakone, Kavin "
               "College, Prime Minister's Office e Vientiane Province); a RSSSF só tem 9 jogos com placar; o Prime "
               "Minister's Office desistiu por volta de 18/05; caiu o Vilakone; a classificação final só tem o campeão",
    "2006/07": "10 clubes no começo; o Kavin College e a Vientiane Province desistiram ou foram excluídos (\"the league is "
               "played with 8 clubs\"); a RSSSF só tem 13 jogos com placar, o topo da tabela depois de 11 e de 12 rodadas "
               "(o Lao-American College campeão, o Vientiane FC em 2º, 7 pontos atrás, com duas rodadas por jogar) e os "
               "dois últimos da tabela final (Ministry of Public Security 7º, à repescagem, e National University 8º, "
               "\"Relegated\", em tabelas_publicadas; \"possibly not held as top level extended to 10 clubs\")",
    "2008": "a \"League 2008\" (página \"Laos 2007/08\" da RSSSF), de janeiro a junho de 2008, com 10 clubes; a RSSSF só "
            "tem 11 jogos com placar (3 deles da 2ª rodada sem o adversário certo, \"MIC/Ezra\", fora) e a tabela depois "
            "da 3ª rodada (em tabelas_publicadas); a classificação final só tem o campeão (\"Army\", o Lao Army, "
            "decisão do Guilherme de 23/12/2026)",
    "2010": "8 clubes, dois turnos (14 rodadas); a RSSSF tem as rodadas 1 a 4, um jogo da 5ª e um da 14ª, a tabela de "
            "28/05 depois de 10 rodadas (\"2 mores losses than wins; total goal difference +10\", em "
            "tabelas_publicadas) e a ordem final (\"Final Ranking\") com os números só do campeão (14 jogos, 9-2-3, "
            "29 pontos, sem os gols); caiu o City Copy Centre",
    "2011": "10 clubes, dois turnos; a RSSSF tem a tabela final sem os gols (só o saldo do Ezra, +55, e do Army, +36, "
            "empatados em pontos) e 11 jogos com placar",
    "2012": "10 clubes, dois turnos; a RSSSF tem a tabela final publicada (\"Reported Final Table\", \"total goal "
            "difference -12\") e só 8 jogos",
    "2017": "nove clubes, entre eles o campeão de 2016, Lanexang United, desistiram antes do começo pelo escândalo de "
            "manipulação de resultados; 8 clubes, dois turnos",
    "2019": "6 clubes, três turnos (15 rodadas)",
    "2021": "abandonada pela covid-19 depois de 3 rodadas, sem campeão; a classificação é a tabela do abandono (\"Table at "
            "abandonment\", 6 jogos; 4 jogos da 3ª rodada não foram jogados)",
    "2022": "7 clubes, três turnos (21 rodadas)",
    "2025/26": "o Master 7 joga como BIS Master (\"Master 7 FC were renamed BIS Master FC\", RSSSF); o transfermarkt dá um "
               "id novo ao BIS Master e a Wikipédia en (\"BIS Football Club\") dá \"founded 2025\", mas também "
               "\"formerly known as Master\": fica o mesmo clube (LAO1-005)",
}
SEM_PLACAR_JOGO = {"bt": "vit_m", "lt": "vit_v", "drw": "emp"}
FASE_SECAO = {"Semifinals": "Semifinais", "Third Place Match": "Disputa do 3º lugar"}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0,
                             "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga" or j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def casar(a: list[dict], b: list[dict], virado: bool = False) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par (com virado, o par invertido) com a data mais perto (até 40 dias);
    cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["visitante"], x["mandante"]) if virado else (x["mandante"], x["visitante"])].append(x)
    pares = sorted(((F.dias(j["data"], x["data"]), k, i, j, x) for k, j in enumerate(a)
                    for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))), key=lambda t: t[:3])
    saida, usados = {}, set()
    for d, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados and (d <= 40 or d == 999):
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def conferir_ogol(r: dict, liga: list[dict], og: list[dict]) -> None:
    """Placar e data RSSSF x ogol; o jogo que o ogol dá com o mando trocado conta à parte."""
    idx = casar(liga, og)
    resto = [x for x in og if id(x) not in {id(y) for y in idx.values()}]
    sem = [j for j in liga if id(j) not in idx]
    vir = casar(sem, resto, virado=True)
    ok = dif = datas = trocado = 0
    for j in liga:
        x = idx.get(id(j))
        if x is None and id(j) in vir:
            x = vir[id(j)]
            j["_ogol_virado"] = x
            trocado += 1
            if (x["gv"], x["gm"]) != (j["gm"], j["gv"]) and not j["awd"]:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol, com o mando "
                                 f"trocado: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']})")
            j["obs"].append(f"o ogol dá o mando trocado ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']})")
            continue
        if x is None or j["awd"]:
            continue
        j["_ogol"] = x   # o dia do ogol para a D-246 (datas_bloco)
        if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']}")
        if x["data"] != j["data"]:
            datas += 1
            if j["data"] and F.dias(x["data"], j["data"]) > 1:
                j["obs"].append(f"o ogol dá a data {x['data']}")
        sh = SEM_HORA.get((r["tp"], j["data"], j["mandante"], j["visitante"]))
        if sh and x.get("hora"):   # a hora que o transfermarkt não confirma (explicacoes.SEM_HORA)
            j["obs"].append(f"sem hora: {sh}")
        else:
            j["hora"] = j.get("hora") or x.get("hora")
    r["conf"]["ogol"] = {"iguais": ok, "diferentes": dif, "mando_trocado": trocado, "datas_diferentes": datas,
                         "sem_par": len(liga) - len(idx) - len(vir), "jogos_ogol": len(og)}


def mando_repetido(r: dict, liga: list[dict]) -> None:
    """Os pares que a lista da RSSSF dá com o mesmo clube na frente nos dois jogos (os turnos de 2004, 2005, 2013 a
    2015; em 2019 e 2022, três turnos, mais de dois jogos por par). O jogo que o ogol dá com o mando trocado e o mesmo
    placar troca de lado (prova: o ogol); nos outros fica a ordem da RSSSF, com a nota (o mando não é conhecido: a
    maior parte dos jogos era no estádio nacional, em Vientiane)."""
    turnos = 3 if r["tp"] in ("2019", "2022") else 2
    por_par = defaultdict(list)
    for j in liga:
        por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
    sem_prova = []
    for js in por_par.values():
        mandos = Counter(j["mandante"] for j in js)
        if len(js) != turnos or max(mandos.values()) <= (turnos + 1) // 2:
            continue
        for j in js:
            x = j.get("_ogol_virado")
            if x and (x["gm"], x["gv"]) == (j["gv"], j["gm"]) and mandos[j["mandante"]] > (turnos + 1) // 2:
                mandos[j["mandante"]] -= 1
                j["mandante"], j["visitante"], j["gm"], j["gv"] = j["visitante"], j["mandante"], j["gv"], j["gm"]
                j["obs"] = [o for o in j["obs"] if not o.startswith("o ogol dá o mando trocado")]
                j["obs"].append(f"mando do ogol ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']}): a "
                                f"lista da RSSSF põe o {j['visitante']} na frente nos dois jogos do par")
                r["obs"].append(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({j['data']}): mando do ogol (a "
                                f"lista da RSSSF põe o mesmo clube na frente nos dois jogos do par)")
        if max(mandos.values()) > (turnos + 1) // 2:
            c = mandos.most_common(1)[0][0]
            sem_prova.append(f"{c} x {next(x for x in mandos if x != c) if len(mandos) > 1 else '?'}")
            for j in js:
                j["obs"].append("a lista da RSSSF põe o mesmo clube na frente nos dois jogos do par: o mando não é "
                                "conhecido")
    if sem_prova:
        r["obs"].append(f"a lista da RSSSF põe o mesmo clube na frente nos jogos de {len(sem_prova)} pares, e nenhuma "
                        f"outra fonte dá o mando ({'; '.join(sorted(sem_prova))}): fica a ordem da RSSSF")


def conferir_matriz(r: dict, liga: list[dict]) -> None:
    """Os placares da RSSSF x a matriz de resultados da Wikipédia, pelo par de clubes (com o mando; em 2019 há três
    matrizes, uma por turno)."""
    wr = F.wiki_resultados(r["tp"])
    if not wr:
        return
    resto = Counter((m, v, gm, gv) for m, v, gm, gv in wr)
    ok = 0
    for j in liga:
        k = (j["mandante"], j["visitante"], j["gm"], j["gv"])
        if resto[k]:
            resto[k] -= 1
            ok += 1
    sobra = [k for k, n in resto.items() for _ in range(n)]
    for m, v, gm, gv in sobra:
        rs = [j for j in liga if (j["mandante"], j["visitante"]) == (m, v)]
        r["difs"].append(f"matriz da Wikipédia {m} {gm}-{gv} {v} sem igual na RSSSF ("
                         + (", ".join(f"{j['gm']}-{j['gv']}" for j in rs) or "par sem jogo") + ")")
    r["conf"]["matriz Wikipédia"] = {"iguais": ok, "casas": len(wr), "sem_igual": len(sobra)}


def autores(j: dict) -> tuple[list[dict], str]:
    """Os autores da linha de baixo do jogo (2003, 2010); sem fechar com o placar, ficam em gols_texto."""
    lados = ler_rsssf.autores(j["autores"])
    if len(lados) == 1:   # sem ";": todos do lado que fez gol
        lados = [lados[0], []] if j["gm"] and not j["gv"] else [[], lados[0]] if j["gv"] and not j["gm"] else []
    if len(lados) != 2 or (len(lados[0]), len(lados[1])) != (j["gm"], j["gv"]):
        return [], j["autores"].strip("[] ")
    gols = []
    for i, lado in enumerate(lados):
        for nome, mi, acr, tipo in lado:
            gols.append({"clube": (j["mandante"], j["visitante"])[i], "jogador": nome, "minuto": mi, "acrescimo": acr,
                         "tipo": tipo, "fonte": "RSSSF"})
    return gols, ""


def linha_clf(pos: int, c: str, x: dict | None, sit: str, fonte: str, obs: str, ajuste="") -> dict:
    x = x or {}
    return {"posicao": pos, "clube": c, "jogos": x.get("jogos"), "vitorias": x.get("v"), "empates": x.get("e"),
            "derrotas": x.get("d"), "gols_pro": x.get("gp"), "gols_contra": x.get("gc"), "pontos": x.get("pontos"),
            "ajuste_pontos": ajuste, "situacao": sit, "fonte": fonte, "observacao": obs}


def pub_linhas(tp: str, tab: list[dict]) -> list[dict]:
    fid = ARQUIVO[tp][:-5]
    return [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
             "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: {x['titulo'] or 'Table'})"}
            for x in tab]


def edicao_so_campeao(of: dict, r: dict) -> dict:
    """1990 a 1998 e 2000: o campeão (o principal e o co-campeão, D-07) e o vice quando a página dá; sem números."""
    tp = of["temporada"]
    fonte = "RSSSF (lista de campeões)" + (f" e {ARQUIVO[tp][:-5]}" if tp in ARQUIVO else "")
    r["clf"].append(linha_clf(1, of["campeao"], None, "campeao", fonte,
                              "campeão do torneio de Vientiane (D-07)" if of["co_campeao"] else ""))
    if of["co_campeao"]:
        r["clf"].append(linha_clf(2, of["co_campeao"], None, "", fonte, "co-campeão: venceu o outro torneio do ano, sem "
                                  "os times de Vientiane (título dividido; D-07)" if tp != "1997" else
                                  "co-campeão: venceu o outro torneio do ano (título dividido; D-07)"))
    elif of["vice"]:
        r["clf"].append(linha_clf(2, of["vice"], None, "", fonte, "vice" + (" (perdeu a final dos Jogos Nacionais, "
                                  "\"Vientiane Municipality bt Champassak Province\", sem o placar)" if tp == "2000" else "")))
    r["formato"] = ("só os dois campeões, de dois torneios no ano" if of["co_campeao"] else
                    "só o campeão" + (" e o vice" if of["vice"] else "")) + " (a RSSSF não tem a tabela)"
    return r


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "pv": PONTOS_VITORIA, "esperados": None, "formato": "", "n": 0,
         "ordem_fase": {"Liga": 0}}
    if of.get("nota"):
        r["obs"].append(of["nota"])
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in SO_CAMPEAO:
        return edicao_so_campeao(of, r)
    liga = F.rsssf_jogos(tp)
    for j in liga:   # correções com prova (explicacoes.JOGO_CORRIGE)
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("gm", "gv", "data", "mandante", "visitante")}
            if "data" in muda:   # a ordem dos ids fica pela data da página
                j["data_ordem"] = j["data"]
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "") + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']}: " + ("corrigido: " if muda else "") + c["motivo"])
    if liga:
        r["fonte_jogos"] = "RSSSF"
    for x in F.rsssf_sem_placar(tp):
        if x["tipo"] in SEM_PLACAR_JOGO and x["mandante"] in CLUBES and x["visitante"] in CLUBES:
            # código comum (a), 02/01/2027 (LAO1-004): "A bt B" = vitória sem placar; entra no fim da temporada
            venc = x["mandante"] if x["tipo"] == "bt" else x["visitante"]
            j = F._novo(x["mandante"], x["visitante"], None, None, x["data"], "RSSSF", ARQUIVO[tp][:-5],
                        rodada=x["rodada"], secao=x["secao"], esp=SEM_PLACAR_JOGO[x["tipo"]], novo=True,
                        fase=FASE_SECAO.get(x["secao"], "Liga") if tp in PODIO else "Liga")
            j["obs"].append(f"vitória do {venc} sem placar conhecido (RSSSF: \"{x['linha'].strip()}\")" if x["tipo"] != "drw"
                            else f"empate sem placar conhecido (RSSSF: \"{x['linha'].strip()}\")")
            if x.get("data_texto"):
                j["obs"].append(f"data incerta na RSSSF: \"{x['data_texto']}\"")
            liga.append(j)
            continue
        r["obs"].append(f"sem placar na RSSSF, fora dos jogos: {x['mandante']} \"{x['tipo']}\" {x['visitante']}"
                        + (f" ({x['data']})" if x["data"] else f" ({x['data_texto']})" if x.get("data_texto") else "")
                        + (f" [{x['obs'].strip('[] ')}]" if x["obs"] else ""))
    for j in liga:
        if j["autores"]:
            j["gols"], j["gols_texto"] = autores(j)
    r["jogos"] = liga
    fid = ARQUIVO[tp][:-5]
    if tp in PODIO:
        for j in liga:
            if not j.get("novo"):
                j["fase"] = "Final"
        r["clf"] = [linha_clf(k, c, None, "campeao" if k == 1 else "", f"RSSSF ({fid}: a final e o pódio)", nota)
                    for k, (c, nota) in enumerate(PODIO[tp], 1)]
        assert r["clf"][0]["clube"] == of["campeao"]
        r["fases"] = [(f, "mata_mata", "jogo_unico", "") for f in ("Semifinais", "Disputa do 3º lugar", "Final")
                      if any(j["fase"] == f for j in liga)]
        r["ordem_fase"] = {"Final": 0, "Semifinais": 1, "Disputa do 3º lugar": 2}   # a final fica com o id de antes
        r["formato"] = "só o pódio, as semifinais, a disputa do 3º e a final (a RSSSF não tem os números dos grupos)"
        return r
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
    if tp in COM_JOGOS:
        for t in F.rsssf_tabelas(tp):
            r["pub"] += pub_linhas(tp, t)
        r["n"] = N_CLUBES.get(tp, 0)
        r["clf"].append(linha_clf(1, of["campeao"], None, "campeao", "RSSSF (lista de campeões)", ""))
        if of["vice"]:
            r["clf"].append(linha_clf(2, of["vice"], None, "", f"RSSSF ({fid}: \"Runners-Up\")", "vice"))
        for c, nota in REBAIXADO_FORA.get(tp, []):   # código comum (e): sem posição e sem números, com a marca
            r["clf"].append(linha_clf(None, c, None, "rebaixado", "RSSSF (rebaixado fora da classificação parcial)", nota))
        conferir_wiki(r, [])
        r["formato"] = "pontos corridos (sem a tabela final: só o campeão" + (" e o vice" if of["vice"] else "") + \
                       " e parte dos jogos)"
        return r
    if tp in ORDEM:
        return edicao_ordem(of, r, liga)
    tab = F.rsssf_tabela(tp, TITULO_TABELA.get(tp, "Final Table"))
    r["n"] = len(tab)
    completa = bool(tab) and all(x["jogos"] is not None and x["v"] is not None for x in tab)
    if completa:
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    # ogol
    og = F.ogol(tp, {x["clube"] for x in tab})
    if og and liga:
        conferir_ogol(r, liga, og)
    if completa:
        mando_repetido(r, liga)
    conferir_matriz(r, liga)
    # tabela calculada x RSSSF
    if completa and len(liga) >= r["esperados"]:
        calc = tabela(liga, r["pv"])
        for x in tab:
            c = x["clube"]
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c, {})
            if any(cc.get(k) != v for k, v in pub.items() if v is not None):
                r["difs"].append(f"tabela, {c}: RSSSF {pub}, jogos { {k: cc.get(k) for k in pub} }")
    conferir_wiki(r, tab)
    r["clf"], r["pub"] = classificacao(tp, of, tab, r)
    r["formato"] = formato(tp, r)
    return r


def conferir_wiki(r: dict, tab: list[dict]) -> None:
    """A tabela da RSSSF x a da Wikipédia (o mesmo conjunto de clubes)."""
    tp = r["tp"]
    clubes_tab = {x["clube"] for x in tab}
    wt = {x["clube"]: x for x in F.wiki_tabela(tp, clubes_tab)} if clubes_tab else {}
    if not wt:
        return
    ok = 0
    for x in tab:
        w = wt.get(x["clube"])
        if not w or w["v"] is None or x["v"] is None:
            continue
        a = (x["jogos"], x["v"], x["e"], x["d"]) + ((x["gp"], x["gc"]) if x["gp"] is not None else ())
        b = (w["jogos"], w["v"], w["e"], w["d"]) + ((w["gp"], w["gc"]) if x["gp"] is not None else ())
        if a != b:
            r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {a} x {b}")
        else:
            ok += 1
    r["conf"]["Wikipédia"] = ok


def edicao_ordem(of: dict, r: dict, liga: list[dict]) -> dict:
    """2010: a ordem do "Final Ranking" da RSSSF, com os números do campeão na linha dele (" 1.Bank of Laos   14   9  2
    3    -    29  Champions"); a tabela de 28/05 (10 rodadas) vai para tabelas_publicadas."""
    tp = of["temporada"]
    fid = ARQUIVO[tp][:-5]
    p = ler_rsssf.pagina(tp)
    rank = next(t for t in p["tabelas"] if t[0]["titulo"] == ORDEM[tp])
    for t in F.rsssf_tabelas(tp):
        if t[0]["titulo"].startswith("Reported Table"):
            r["pub"] += pub_linhas(tp, t)
    for x in rank:
        partes = re.split(r"\s{2,}", x["nome"], maxsplit=1)
        c = F._c(partes[0], tp)
        resto = partes[1] if len(partes) > 1 else ""
        nums = [int(n) for n in re.findall(r"\b\d+\b", resto)]
        num = dict(jogos=nums[0], v=nums[1], e=nums[2], d=nums[3], pontos=nums[4]) if len(nums) == 5 else None
        sit = "campeao" if c == of["campeao"] else "rebaixado" if re.search(r"(?i)relegated", resto) else ""
        r["clf"].append(linha_clf(x["pos"], c, num, sit, f"RSSSF ({fid}: \"Final Ranking\", só a ordem"
                                  + (" e os números do campeão)" if num else ")"), ""))
        if num:
            r["pub"].append({"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": partes[0], "clube": c,
                             "jogos": num["jogos"], "vitorias": num["v"], "empates": num["e"], "derrotas": num["d"],
                             "gols_pro": None, "gols_contra": None, "pontos": num["pontos"],
                             "fonte": f"RSSSF ({fid}: Final Ranking)"})
    assert r["clf"][0]["clube"] == of["campeao"]
    r["n"] = len(r["clf"])
    r["esperados"] = r["n"] * (r["n"] - 1)
    r["formato"] = f"pontos corridos, {r['n']} clubes (só a ordem final, os números do campeão e parte dos jogos)"
    return r


def classificacao(tp: str, of: dict, tab: list, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    pub = pub_linhas(tp, tab)
    topo = [c for c in (camp, vice) if c]
    ordem = sorted(tab, key=lambda x: (x["pos"] is None, topo.index(x["clube"]) if x["clube"] in topo else len(topo)))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if x.get("v") is not None and x["pontos"] is not None and x["pontos"] != r["pv"] * x["v"] + x["e"]:
            ajuste = x["pontos"] - (r["pv"] * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        nota = x.get("obs") or ""
        caiu = re.search(r"(?i)relegated", nota) and not re.search(r"(?i)playoff", nota)
        obs = ""
        if re.search(r"(?i)relegation playoff", nota):
            obs = "foi à repescagem"
        elif re.search(r"\[(\d+-\d+)\?\]", nota):
            obs = "a RSSSF anota os gols " + re.search(r"\[(\d+-\d+)\?\]", nota).group(1) + " (tabela do site do Kanlagna FC)"
        if x.get("saldo") is not None:
            obs = f"saldo de gols {x['saldo']:+d} (a RSSSF não tem os gols)"
        if (tp, x["clube"]) in REBAIXADO:   # conferido com a página e a temporada seguinte (explicacoes.REBAIXADO)
            caiu, nota_r = REBAIXADO[(tp, x["clube"])]
            obs = f"{obs}; {nota_r}" if obs else nota_r
        a = anos(tp)[0]
        for de, ate, cid, prova in CIDADE_EPOCA.get(x["clube"], []):   # D-29 a: a cidade de época
            if de <= a <= ate:
                obs = (f"{obs}; " if obs else "") + f"cidade do clube nesta temporada: {cid} ({prova})"
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append(linha_clf(i, x["clube"], x, sit, "RSSSF" + (" (com o campeão da lista em cima)" if camp else
                                                              " (a tabela do abandono)"), obs, ajuste))
    return clf, pub


def formato(tp: str, r: dict) -> str:
    s = f"pontos corridos, {r['n']} clubes"
    if tp in ("2019", "2022"):
        s += ", três turnos"
    if tp == "2021":
        return s + " (abandonada depois de 3 rodadas)"
    if any(x.get("vitorias") is not None and x.get("gols_pro") is None for x in r["clf"]):
        return s + " (tabela sem os gols e parte dos jogos)"
    if r["esperados"] and len(r["jogos"]) < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # os nomes da RSSSF e dos artigos da Wikipédia ("1990 Lao League", "2015 Lao Premier League", "2020 Lao League 1")
    if tp == "2000":
        return "6th National Games 2000"
    if tp == "2001":
        return "National Club Championship 2001"
    if tp in ("2002", "2003", "2004"):
        return f"L-League {tp}"
    if tp < "2015":
        return f"Lao League {tp}"
    if tp < "2020":
        return f"Lao Premier League {tp}"
    return f"Lao League 1 {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    wl = wiki_lista()
    res = [edicao(o) for o in oficiais if not so or o["temporada"] in so]
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in SEM_ARTILHEIRO:   # D-75: sem duas fontes que se conferem
            r["obs"].append(f"sem artilheiro (não há duas fontes que se conferem, D-75): {SEM_ARTILHEIRO[r['tp']]}")
        of = r["of"]
        w = wl.get(r["tp"])
        if w is not None and sorted(w) != sorted(c for c in (of["campeao"], of["co_campeao"]) if c):
            r["difs"].append(f"lista da Wikipédia: {' / '.join(w)}")
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados = set()
    for r in res:
        of, tp = r["of"], r["tp"]
        F.datas_bloco(r)   # D-246 e a contagem da D-228 (depois da conferência com o ogol; antes da edição)
        ini, fim = anos(tp)
        usados |= {c for c in (of["campeao"], of["vice"], of["co_campeao"]) if c}
        vice = "" if of["co_campeao"] or of["sem_campeao"] else of["vice"] or (
            r["clf"][1]["clube"] if len(r["clf"]) > 1 and r["clf"][1]["posicao"] == 2 else "")
        obs = list(r["obs"])
        tem_numeros = any(x.get("vitorias") is not None for x in r["clf"]) or bool(r["jogos"])
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] if tem_numeros else "",
                     "formato": r["formato"], "campeao": of["campeao"] or "", "vice": vice,
                     "co_campeao": of["co_campeao"] or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "")
                               + ("; tabela: RSSSF" if r["pub"] else ""),
                     "observacao": "; ".join(obs)})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        # a ordem dos ids pela data lida da página (o dia da D-246 e o dia em que o jogo suspenso foi completado, D-259,
        # ficam só por dentro, em data_ordem)
        jogos = sorted(r["jogos"], key=lambda j: (bool(j.get("novo")), r["ordem_fase"][j["fase"]], j["grupo"],
                                                  j.get("data_ordem") or j["data"] or "9999", j.get("rodada") or 0))
        # os novos (resultado sem placar, 02/01/2027) no fim: os ids dos outros não mudam
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs_j = list(j["obs"])
            if j["prorrogacao"]:
                obs_j.append("com prorrogação")
            esp = j.get("esp") or ""
            nota_m = MANDO_NOTA.get((tp, j["data"], j["mandante"], j["visitante"]))
            if nota_m:   # LAO1-003: o mando (ou a data) do transfermarkt e do Soccerway
                obs_j.append(nota_m)
            if j.get("awd"):
                esp = "awd"
                obs_j.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo"
                                                                       if j.get("campo") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j["data"], "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"],
                         "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": j["pm"],
                         "penaltis_visitante": j["pv"], "resultado_especial": esp, "estadio": None, "cidade": "",
                         "publico": j.get("publico"), "fonte": j["fonte"], "fonte_id": j["fonte_id"],
                         "gols_texto": j.get("gols_texto", ""), "observacao": "; ".join(obs_j)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
        for a in ARTILHEIRO.get(tp, []):
            ar_l.append(dict(a, temporada=tp))
            if a.get("clube"):
                usados.add(a["clube"])
        conferida = bool(r["esperados"]) and len(jogos) >= r["esperados"] and tp not in ORDEM
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # os nomes de cada fonte (RSSSF: os das tabelas e dos jogos; ogol e Wikipédia)
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    for r in res:
        tp = r["tp"]
        ini = anos(tp)[0]
        if tp not in SO_CAMPEAO:
            p = ler_rsssf.pagina(tp)
            for x in [y for t in p["tabelas"] for y in t] + p["jogos"]:
                for nm in ([re.split(r"\s{2,}", x["nome"])[0]] if "nome" in x else [x["mandante"], x["visitante"]]):
                    c = clube(nm, tp)
                    if c in usados:
                        nomes_fonte[c]["rsssf"].add((nm, ini))
        ed = F.OGOL_EDICAO.get(tp)
        if ed and (DADOS / "ogol" / f"{ed}.json").exists():
            for o in json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")):
                for nm in (o["mandante"], o["visitante"]):
                    c = clube(nm, tp)
                    if c in usados:
                        nomes_fonte[c]["ogol"].add((nm, ini))
        for x in F.wiki_tabela(tp, {y["clube"] for y in r["clf"]}) if len(r["clf"]) > 2 else []:
            nomes_fonte[x["clube"]]["wikipedia"].add((x["nome"], ini))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "lao-1", "nome": "Campeonato Laosiano", "nome_curto": "Laosiano", "tipo": "liga", "nivel": 1,
        "pais": "LAO", "pais_nome": "Laos", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Laosiano",
        "menu_painel": "Laos · 1ª divisão", "do_painel": "do Campeonato Laosiano", "o_painel": "o Campeonato Laosiano",
        "observacao": "a lista de campeões da RSSSF inteira, de 1990 a 2025/26 (L-League, Lao League, Lao Premier League "
                      "e Lao League 1); de 1990 a 2003 só o campeão ou dados parciais (em 1993, 1995 e 1997 dois "
                      "campeões, D-07); 2021 sem campeão (abandonada); 1999 e 2009 sem edição"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "LAO", "nome": "Laos", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato",
                         "campeao", "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante",
                          "gols_mandante", "gols_visitante", "penaltis_mandante", "penaltis_visitante",
                          "resultado_especial", "estadio", "cidade", "publico", "fonte", "fonte_id", "gols_texto",
                          "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas",
                                     "gols_pro", "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte",
                                     "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
              "| difs", len(r["difs"]), r["difs"][:4])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
