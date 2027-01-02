"""Monta o pacote do Campeonato Vietnamita (vie-1) em data/coleta/vie-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1980 a 2025/26, as 43 da lista de campeões da
  RSSSF, a liga nacional unificada; 2026/27, em andamento, fica de fora), em duas partes: a 1 com as 27 de tabela única
  (1997, 1998, 1999/00 a 2025/26 menos 2020 e 2023; 2021, abandonada, entrou na parte 2); a 2 com as em fases: 1980 a
  1985 pela RSSSF (parte2.py, a classificação pela tabela agregada), 1986 a 1996 pela Wikipédia (wiki_fases.py), 2020 e
  2023 pela RSSSF (parte2.edicao_acumulada: a segunda fase com os pontos da primeira). Campeão e vice: a lista da RSSSF
  (campeoes.py; o vice de 1991 pela Wikipédia, explicacoes.VICE). A temporada é a da lista ("2003", "1999/00").
- Jogos: da RSSSF (as rodadas, com a data, de 1999/00 em diante; fontes.rsssf_jogos); o ogol confere (de 2009 em
  diante); sem jogos na RSSSF (2011 e 2012), os do ogol, conferidos com a matriz de resultados da Wikipédia; 1998 sem
  jogos (nenhuma fonte tem); 1997 com o único jogo da RSSSF.
- Classificação: a tabela final da RSSSF; a da Wikipédia (com a fonte VFF) em 1997 e 1998 (TABELA_WIKI: a RSSSF só tem
  a tabela de junho de 1997 e nenhuma de 1998), com o campeão em cima.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol nos
  placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Pendências de fonte (25/12/2026): 1997 e 1998 com todos os jogos pelo PDF da federação (vff.py, VFF_LIGA; a data, a
  hora e o público pela Wikipédia vi); os jogos de 3 grupos de 1987 e 1989 pelo mesmo PDF (wiki_fases.py); os autores
  dos gols pelo transfermarkt (2017 em diante) e pela Wikipédia vi (wiki_vi.py) nos jogos sem autor, só quando somam o
  placar (outras_fontes); o mando de 1 jogo de 1999/00 pela Wikipédia vi (explicacoes.MANDO_CORRIGE). D-228 (jogo com
  intervalo de datas fica sem data): procurada nas páginas da RSSSF da liga, nenhum caso (os cabeçalhos de vários dias
  são da copa, da repescagem e da A2).
- Recado da revisão de 02/01/2027: a ordem dos eliminados na mesma fase pela campanha toda (D-295, RC5-597;
  parte2._ordem_eliminados); o rebaixado no campo que jogou a 1ª divisão seguinte fica com a marca e a nota de como
  ficou (D-269, RC5-598: 2003, 2009, 2011; explicacoes.REBAIXADO_FICOU); o ano dos nomes de fonte é o da temporada, sem
  o ANO_INICIO (RC5-599: os de 2012 voltam a 2012). 2º recado de 02/01/2027: D-319 (o que caiu no campo e ficou pela
  vaga de outro fica com a marca também quando a linha da tabela não a dá: 2012 Hải Phòng, explicacoes.REBAIXADO_FICOU);
  código comum a (o "drw" de 1986, Cảng Sài Gòn x Nam Định, fica "emp" sem gols, com os pênaltis; wiki_fases.JOGOS_RSSSF).
- Recado 3 da revisão (02/01/2027): grafias do mesmo jogador juntas (juntar_grafias, D-313, RC5-644, o modelo do
  jor-1); artilheiro pela D-324 (RC5-647: a soma só com uma lista de outra página, ARTILHEIRO_NOTA ou
  ARTILHEIRO_CONFERIDO, e a temporada com todos os jogos); 1986 pela tabela da segunda fase (parte2, RC5-643).

Uso: python coleta/vie-1/importar.py [temporada ...]   (ex.: 2003 2011)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import parte2  # noqa: E402
import vff  # noqa: E402
import wiki_fases  # noqa: E402
import wiki_vi  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_vie import CLUBES, clube  # noqa: E402
from explicacoes import (AWD, AWD_SEM_GOLS, JOGO_CORRIGE, MANDO_CORRIGE, REBAIXADO_FICOU, REBAIXADO_NOTA,  # noqa: E402
                         TABELA_RSSSF, VFF_CANCELADOS, VFF_CORRIGE, VICE)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "vie-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Desempate do título": 1}
# pontos por vitória quando a tabela não deixa ver
PONTOS_VITORIA: dict[str, int] = {}
# as temporadas em fases pela RSSSF (parte2.py: 1980 a 1985; 2020 e 2023 em parte2.ACUMULADAS) e pela Wikipédia
# (wiki_fases.py: 1986 a 1996)
PARTE_2 = {"1980", "1981/82", "1982/83", "1984", "1985"}
# as que ainda faltam (nenhuma: a parte 2 fecha as 43 edições)
PARTE_2_PENDENTE: set = set()
# tabelas da Wikipédia que não servem
SEM_WIKI: set = set()
# a classificação que a RSSSF dá só com os jogos e os pontos
SO_PONTOS: dict = {}
# os participantes sem números
PARTICIPANTES: dict = {}
# a tabela final pela Wikipédia (com a fonte da federação, VFF: "vff.org.vn/uploads/docs/1997.pdf"): a RSSSF só tem a
# tabela de junho de 1997 ("Table in June 1997", 7 rodadas) e nenhuma de 1998 (só o campeão, o vice e o 3º)
TABELA_WIKI = {"1997", "1998"}
# páginas da RSSSF sem jogos da liga (1998: só os da copa, da Dunhill Cup e das repescagens, sem título que os separe)
SEM_JOGOS_RSSSF = {"1998"}
# os jogos pelo PDF da federação (vff.py; pendências de fonte de 25/12/2026): todos os jogos, com a rodada; a data, a
# hora, o público e os autores pela Wikipédia vi quando ela tem o jogo com o mesmo placar (wiki_vi.py)
VFF_LIGA = {"1997", "1998"}
# o artilheiro pela soma dos gols com autor do transfermarkt e da Wikipédia vi só nas temporadas em que ela dá o mesmo
# nome e os mesmos gols da lista da Wikipédia en (a de 2023 dá Rafaelson com 14, a soma 16; 2000/01 e 2017 e 2018 sem a
# soma inteira): os conferidos em 25/12/2026
ARTILHEIRO_CONFERIDO = {"2019", "2020", "2021", "2022", "2023/24", "2024/25", "2025/26"}
# o artilheiro de uma fonte: temporada -> ([(jogador, clube, gols)], fonte)
ARTILHEIRO_FONTE = {
    "1997": ([("Lê Huỳnh Đức", "Công An TP Hồ Chí Minh (1979)", 16)],
             "PDF da VFF (\"Cầu thủ ghi nhiều bàn thắng nhất: Lê Huỳnh Đức (CA TPHCM) 16 bàn\"; a lista oficial) e "
             "Wikipédias vi e en (\"16 bàn\", \"16 goals\"): o mesmo jogador e os mesmos gols (D-324)"),
    "1998": ([("Nguyễn Văn Dũng", "Nam Định", 17)],
             "PDF da VFF (\"Cầu thủ ghi nhiều bàn thắng nhất: Nguyễn Văn Dũng (Nam Định) 17 bàn\"; a lista oficial) e "
             "Wikipédias vi e en (\"17 bàn\", \"17 goals\"): o mesmo jogador e os mesmos gols (D-324)"),
}
# a data de uma rodada inteira dos jogos da VFF pela RSSSF: temporada -> {rodada: (data, cabeçalho da RSSSF)}
DATA_RODADA_RSSSF = {"1997": {8: ("1997-06-29", "Round 8 [Jun 29, 1997]")}}
# a data de um jogo pela nota do PDF da VFF: (temporada, mandante, visitante) -> (data, motivo)
DATA_VFF = {("1997", "Công An Hà Nội (1956)", "An Giang"): (
    "1997-07-09", "nota do PDF da VFF: \"Trong trận đấu lượt đi, ngày 9-7-1997\" (o gol contra de propósito de Lã Xuân "
                  "Thắng, do Công An Hà Nội, suspenso por tempo indeterminado)")}
# o 1º ano da temporada quando ela começou no fim do ano anterior: temporada -> (ano, nota) (VIE1-007, como a RC5-311
# da chn-1)
ANO_INICIO = {"2012": (2011, "de 31/12/2011 a 19/08/2012 (Wikipédia en, \"started on 31 December 2011\"; vi, \"khởi tranh "
                             "vào ngày 31 tháng 12 năm 2011\")")}
# a nota do artilheiro pela soma quando outra fonte dá outro número (D-253): temporada -> nota (VIE1-010)
# (D-324, 02/01/2027, RC5-647: a soma dos autores da RSSSF só fica com uma lista que não seja a da página dos jogos;
# sem a nota, a soma da RSSSF sozinha não entra)
ARTILHEIRO_NOTA = {"2004": "igual à Wikipédia en (\"top_goalscorer = Amaobi Uzowuru (15 goals)\") e à vi (\"Amaobi Honest "
                           "(Nam Định – 15 bàn)\") (D-324)",
                   "2005": "as Wikipédias en e vi dão 21 (\"top_goalscorer = Huỳnh Kesley Alves (21 goals)\"; \"Kesley Alves "
                           "(Bình Dương – 21 bàn)\"): o mesmo jogador, fica a soma, que cobre 95% (D-324, D-253); a soma tem "
                           "mais 2 gols do Bình Dương com a grafia \"Kesley Alves\", que a D-313 não junta (o prenome x o "
                           "nome inteiro): com eles seriam 21"}
TEXTO_TEMPORADA = {
    "1987": "as tabelas impressas no PDF da VFF dos grupos A e C da primeira fase não fecham por dentro (A: o Quân Đội "
            "com 3-6-2, 11 jogos, e 40 vitórias para 45 derrotas; C: 166 gols pró e 168 contra): ficam as da Wikipédia "
            "(a D-287 vale para a tabela impressa que fecha, a do grupo B)",
    "1997": "a tabela final é a impressa no PDF da federação (D-287); os 132 jogos pelo mesmo PDF (VFF, "
            "vff.org.vn/uploads/docs/1997.pdf), com a rodada; a RSSSF só tem a tabela de junho (7 rodadas, que fecha com "
            "os jogos do PDF) e um jogo da 22ª rodada (Cảng Sài Gòn 0-0 Thể Công)",
    "1998": "a tabela final é a da Wikipédia (fonte: VFF); os jogos pelo PDF da federação (VFF, "
            "vff.org.vn/uploads/docs/1998.pdf), com a rodada, e pela Wikipédia vi (a data, a hora, o público e os autores, "
            "com o relatório da época, vnn.vn), que bate com o PDF em 180 dos 182 jogos (nos 2 outros fica o placar da "
            "Wikipédia vi, que fecha a tabela); resultados cancelados (fora dos jogos, como na tabela): Công An Hà Nội "
            "0-1 Công An Hải Phòng (15ª rodada, 3 pontos a menos ao Công An Hà Nội), Bình Dương 0-0 Nam Định (13ª) e "
            "Bình Dương 4-4 Khánh Hòa (17ª; 2 pontos a menos ao Bình Dương)",
    "1999/00": "o Vĩnh Long desistiu depois de 13 rodadas e os jogos dele foram anulados (RSSSF: \"Vinh Long's matches "
               "annulled\"): fica na tabela sem jogos",
    "2012": "o Khatoco Khánh Hòa foi extinto em dezembro de 2012, depois da temporada",
    "2013": "o Xuân Thành Sài Gòn foi excluído depois de 20 rodadas e os jogos dele, anulados (RSSSF: \"excluded; all "
            "results annulled\"): fica fora da tabela",
    "2014": "o Vissai Ninh Bình desistiu depois de 8 rodadas e os jogos dele foram anulados (RSSSF: \"withdrew; all "
            "results annulled\"): fica fora da tabela",
    "1980": "17 clubes em três grupos (a RSSSF fala em 8 do campeonato do Norte e 10 do Sul); os campeões dos grupos no "
            "triangular final",
    "1985": "semifinais por W.O.: o Thể Công (Câu lạc bộ Quân đội) e o Công An Hà Nội (1956) foram desclassificados por "
            "terem \"arranjado\" o último jogo do grupo (RSSSF); empate decidido nos pênaltis nos grupos da segunda "
            "fase e na repescagem (2 pontos e 1 gol a mais ao vencedor)",
    "2021": "campeonato abandonado depois de 12 rodadas, pela pandemia de covid-19 (RSSSF: \"league abandoned due to "
            "Covid-19 pandemic\"); a tabela do abandono; a segunda fase (grupo do título e do rebaixamento) não foi jogada",
    "2016": "o Hà Nội mudou para a Cidade de Ho Chi Minh em abril, depois de 4 jogos, com o nome Sài "
            "Gòn (RSSSF: \"Hà Nội were relocated to Thành phố Hồ Chí Minh and renamed Sài Gòn\")",
}


def tabela(jogos: list[dict], pv: int, sem_gols_awd: bool = False) -> dict[str, dict]:
    """Tabela dos jogos da fase "Liga"; com sem_gols_awd, os jogos dados contam o resultado sem os gols
    (explicacoes.AWD_SEM_GOLS)."""
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["fase"] != "Liga":
            continue
        if j["gm"] is None and j.get("vencedor"):   # derrota dada sem gols: só o resultado
            for c in (j["mandante"], j["visitante"]):
                x = t[c]
                x["jogos"] += 1
                x["vitorias" if c == j["vencedor"] else "derrotas"] += 1
                x["pontos"] += pv if c == j["vencedor"] else 0
            continue
        if j["gm"] is None:
            continue
        zera = sem_gols_awd and j.get("awd")
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += 0 if zera else gp
            x["gols_contra"] += 0 if zera else gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def vencedor(j: dict) -> str | None:
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
    return None


def confronto_direto(tp: str, ordem: list[dict], liga: list[dict], r: dict) -> list[dict]:
    """VIE1-005 (D-263, 30/12/2026): os empatados em pontos na tabela da RSSSF pelo critério do regulamento (pontos,
    confronto direto, saldo, gols; a Wikipédia vi segue esse critério): pontos, saldo e gols nos jogos entre eles; com o
    confronto empatado, fica a ordem da RSSSF (saldo geral). Só com todos os jogos entre eles (turno e returno)."""
    pv = r.get("pv") or 3
    saida, i = list(ordem), 0
    while i < len(saida):
        k = i
        while k + 1 < len(saida) and saida[k + 1]["pontos"] is not None and saida[k + 1]["pontos"] == saida[i]["pontos"]:
            k += 1
        grupo = saida[i:k + 1]
        if len(grupo) > 1:
            cs = {x["clube"] for x in grupo}
            js = [j for j in liga if j["fase"] == "Liga" and j["gm"] is not None and {j["mandante"], j["visitante"]} <= cs]
            if len(js) == len(cs) * (len(cs) - 1):
                cd = {c: [0, 0, 0] for c in cs}
                for j in js:
                    for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
                        cd[c][0] += pv if gp > gc else 1 if gp == gc else 0
                        cd[c][1] += gp - gc
                        cd[c][2] += gp
                nova = sorted(grupo, key=lambda x: (-cd[x["clube"]][0], -cd[x["clube"]][1], -cd[x["clube"]][2],
                                                    grupo.index(x)))
                if nova != grupo:
                    saida[i:k + 1] = nova
                    r["obs"].append(
                        f"ordem dos empatados com {grupo[0]['pontos']} pontos pelo confronto direto (o critério do "
                        "regulamento depois dos pontos, como na Wikipédia vi; D-263): " +
                        ", ".join(f"{x['clube']} ({cd[x['clube']][0]} pontos, saldo {cd[x['clube']][1]:+d}, "
                                  f"{cd[x['clube']][2]} gols)" for x in nova) +
                        "; a RSSSF dá " + ", ".join(x["clube"] for x in grupo))
        i = k + 1
    return saida


def casar(a: list[dict], b: list[dict]) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par de clubes com a data mais perto; cada jogo de b casa uma vez só."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    pares = sorted(((dist(j, x), k, i, j, x) for k, j in enumerate(a) for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))),
                   key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def tabela_da_wiki(tp: str) -> list[dict]:
    """A tabela da Wikipédia no formato das linhas da RSSSF (1997 e 1998: TABELA_WIKI)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"],
             "obs": "Relegated" if x.get("rebaixado") else "",
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def tabela_da_vff(tp: str) -> list[dict]:
    """D-287 (30/12/2026): a tabela final impressa no PDF da VFF (vff.TABELA_IMPRESSA, 1997), que fecha por dentro (D-74),
    no formato das linhas da RSSSF; os rebaixados, os da tabela da Wikipédia (os mesmos dois)."""
    titulo = next(t for t, f, g in vff.TABELA_IMPRESSA[tp] if f == "Liga")
    caiu = {x["clube"] for x in F.wiki_tabela(tp) if x.get("rebaixado")}
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": x["pontos"], "nota_vff": x["nota"],
             "obs": "Relegated" if x["clube"] in caiu else "", "secao": titulo} for x in vff.tabela_impressa(tp, titulo, 3)]


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    tabs = F.rsssf_tabelas(tp) if tp not in TABELA_WIKI else []
    tab = tabs[0] if tabs else []
    if tp in TABELA_WIKI:
        tab, r["fonte_tabela"] = tabela_da_wiki(tp), "Wikipédia"
    if any(f == "Liga" for _, f, _ in vff.TABELA_IMPRESSA.get(tp, [])):
        tab, r["fonte_tabela"] = tabela_da_vff(tp), "VFF"
        for x in tab:
            if x["nota_vff"]:
                r["obs"].append(f"{x['clube']} na tabela do PDF: {x['nota_vff']}")
    if tp in SO_PONTOS:
        tab = [{"pos": k, "nome": n, "clube": clube(n, tp), "jogos": jg, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": pt, "obs": "", "secao": "Final Table"} for k, (n, jg, pt) in enumerate(SO_PONTOS[tp], 1)]
    if tp in PARTICIPANTES:
        tab = [{"pos": None, "nome": n, "clube": clube(n, tp), "jogos": None, "v": None, "e": None, "d": None, "gp": None,
                "gc": None, "pontos": None, "obs": "", "secao": "Participants"} for n in PARTICIPANTES[tp]]
    if (not tab or all(x.get("v") is None for x in tab)) and tp not in SEM_WIKI and tp not in SO_PONTOS and tp not in PARTICIPANTES:
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    pv = pontos_vitoria(tab) or PONTOS_VITORIA.get(tp)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp) if tp not in SEM_JOGOS_RSSSF else []
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    vj = []
    if tp in VFF_LIGA:   # 1997 e 1998: os jogos do PDF da VFF; o jogo da RSSSF (1997, 22ª rodada) só confere
        vj, rj = jogos_vff(tp, r, rj), []
    og = F.ogol(tp)
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    # a tabela que confere os jogos da fase "Liga"
    tab_liga = tab
    # (a linha com 0 jogos é a do clube com os jogos anulados: 1999/00, o Vĩnh Long)
    if tab_liga and all(x["jogos"] is not None for x in tab_liga) and tp not in SO_PONTOS:
        r["esperados"] = sum(x["jogos"] for x in tab_liga) // 2
    r["esperados_total"] = r["esperados"]
    esperados = r["esperados"]
    # a RSSSF com todos os jogos é a base (de 2018/19 a 2024/25 ela fecha a tabela final sem erro e o ogol não); o ogol
    # fica para conferir e para 2025/26 (a RSSSF ainda sem os jogos)
    og_conf = og
    if og and rj and esperados and len(rj) >= esperados:
        og = []
        r["obs"].append("jogos pela RSSSF (fecha a tabela final); o ogol confere os placares")
    if og and not rj and esperados and len(og) < esperados:   # 2025/26: o que falta no ogol, pela matriz da Wikipédia
        tem = {(j["mandante"], j["visitante"]) for j in og}
        faltam = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp,
                          obs=["o ogol não tem o jogo: da matriz de resultados da Wikipédia (sem a data)"])
                  for (m, v), (gm, gv) in F.wiki_resultados(tp).items() if (m, v) not in tem]
        if len(og) + len(faltam) <= esperados:
            og = og + faltam
            if faltam:
                r["obs"].append(f"{len(faltam)} jogo(s) que o ogol não tem, pela matriz da Wikipédia (sem a data)")
    if og:
        liga, r["fonte_jogos"] = og, "ogol"
        if esperados and len(og) < esperados and rj:   # o jogo que falta (ou está sem placar) no ogol vem da RSSSF
            tem = {id(x) for x in casar(og, rj).values()}
            falta = [j for j in rj if id(j) not in tem]
            if len(og) + len(falta) <= esperados:
                liga = og + falta
                for j in falta:
                    j["obs"].append("o ogol não tem o placar deste jogo: entra pela RSSSF")
                if falta:
                    r["obs"].append(f"{len(falta)} jogo(s) sem placar no ogol entraram pela RSSSF")
    elif vj:
        liga, r["fonte_jogos"] = vj, "VFF"
    elif rj:   # o desempate do título (extra) entra depois, com a liga de qualquer fonte
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
        if any(j.get("cruzada") for j in rj):
            r["obs"].append(f"{sum(1 for j in rj if j.get('cruzada'))} jogo(s) só na tabela de confrontos da RSSSF (sem a data)")
    elif F.wiki_resultados(tp):   # 1979/80, 1989/90, 2011/12: nem a RSSSF nem o ogol têm os jogos
        liga = [F._novo(m, v, gm, gv, None, "Wikipédia", "wikipedia:" + tp, obs=["da matriz de resultados da Wikipédia (sem a data)"])
                for (m, v), (gm, gv) in F.wiki_resultados(tp).items()]
        r["fonte_jogos"] = "Wikipédia"
        r["obs"].append("jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data")
    else:
        liga = []
    for j in liga:   # o mando trocado na RSSSF, com a prova de outra fonte (explicacoes.MANDO_CORRIGE)
        motivo = MANDO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if motivo and j["fonte"] == "RSSSF":
            j.update(mandante=j["visitante"], visitante=j["mandante"], gm=j["gv"], gv=j["gm"])
            j["obs"].append(motivo)
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + motivo)
    for o in F.ogol_sem_placar(tp):   # "DA" (decisão administrativa) com o placar dado conhecido: entra como awd
        d = AWD.get((tp, o["mandante"], o["visitante"]))
        if d and o["resultado"] == "DA" and not any((j["mandante"], j["visitante"]) == (o["mandante"], o["visitante"])
                                                    and j["fonte"] == "RSSSF" for j in liga):
            liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                rodada=o.get("rodada"), awd=True, campo=d.get("campo"), obs=[d["motivo"]]))
            r["obs"].append(f"{o['mandante']} {d['gm']}-{d['gv']} {o['visitante']} ({o['data']}), decidido fora de campo: "
                            + d["motivo"])
    # jogo do ogol com o placar de campo de um jogo decidido fora de campo (explicacoes.AWD)
    for j in liga:
        if j["fonte"] != "ogol":
            continue
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    for x in (x for x in rj if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])), None)
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2011 e 2012 não têm os jogos na RSSSF: a matriz de resultados da Wikipédia é a segunda fonte)
    # (sem a linha de 0 jogos do clube com os jogos anulados: 1999/00)
    tab0 = {x["clube"]: x for x in tab_liga if x.get("v") is not None and x.get("gp") is not None and x["jogos"]}
    wr = F.wiki_resultados(tp)
    # mais de dois jogos por par (1986/87, 1992/93: três e quatro turnos): a matriz da Wikipédia só tem dois; não confere
    n_times = len(tab_liga)
    if esperados and n_times and esperados > n_times * (n_times - 1) / 2 * 2 + 1:
        wr = {}
    # o mando pela matriz da Wikipédia nos pares de dois jogos que a lista da RSSSF dá sem o mando certo (a lista das
    # rodadas não diz o mando: os dois jogos com o mesmo time na frente, 1974/75 e 1975/76, ou os dois virados, 1981/82):
    # se os mandos da lista não batem com a matriz nos dois jogos e outra combinação (um jogo em cada mando) bate, fica ela
    if r["fonte_jogos"] == "RSSSF" and wr:
        por_par = defaultdict(list)
        for j in liga:
            if not j.get("cruzada") and not j.get("awd"):
                por_par[frozenset((j["mandante"], j["visitante"]))].append(j)
        viradas = 0

        def placar(j, a):   # o placar do jogo com o `a` como mandante
            return (j["gm"], j["gv"]) if j["mandante"] == a else (j["gv"], j["gm"])

        for jj in por_par.values():
            if len(jj) != 2:
                continue
            a, b = sorted({jj[0]["mandante"], jj[0]["visitante"]})
            w_ab, w_ba = wr.get((a, b)), wr.get((b, a))
            if w_ab is None or w_ba is None:
                continue
            atual = [(j["mandante"], j["visitante"]) for j in jj]
            if all(wr.get(m_v) == (j["gm"], j["gv"]) for m_v, j in zip(atual, jj)):
                continue
            for casa_a in (jj[0], jj[1]):   # o jogo que fica com o `a` em casa
                fora_a = jj[1] if casa_a is jj[0] else jj[0]
                if placar(casa_a, a) == w_ab and placar(fora_a, b) == w_ba:
                    for jg, mand, vis in ((casa_a, a, b), (fora_a, b, a)):
                        if jg["mandante"] != mand:
                            pm = placar(jg, mand)
                            jg.update(mandante=mand, visitante=vis, gm=pm[0], gv=pm[1])
                            jg["obs"].append("mando pela matriz de resultados da Wikipédia (a lista da RSSSF não diz o mando)")
                            viradas += 1
                    break
        if viradas:
            r["obs"].append(f"{viradas} jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)")
    idx = casar(liga, rj)
    # onde a RSSSF e a matriz da Wikipédia dão o mesmo placar e o ogol outro, fica o das duas
    if r["fonte_jogos"] == "ogol" and rj and wr:
        for j in liga:
            x = idx.get(id(j))
            w = wr.get((j["mandante"], j["visitante"]))
            if (j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido") or not x or x.get("awd") or w is None
                    or (x["gm"], x["gv"]) != w or w == (j["gm"], j["gv"])):
                continue
            antes = (j["gm"], j["gv"])
            j["gm"], j["gv"] = w
            j["corrigido"] = True
            j["obs"].append(f"placar da RSSSF e da Wikipédia ({w[0]}-{w[1]}; o ogol dá {antes[0]}-{antes[1]})")
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): placar da RSSSF e da Wikipédia "
                            f"(o ogol dá {antes[0]}-{antes[1]})")
    if r["fonte_jogos"] == "ogol" and (rj or wr) and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
            return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                       for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))
        base_err = erros()
        trocou = True
        while trocou:   # várias passadas: um placar pode só ajudar depois de outro trocado
            trocou = False
            for j in liga:
                if j["fonte"] != "ogol" or j.get("awd") or j.get("corrigido"):
                    continue
                x = idx.get(id(j))
                cands = ([((x["gm"], x["gv"]), "RSSSF")] if x else []) + \
                    ([(wr[(j["mandante"], j["visitante"])], "Wikipédia")] if (j["mandante"], j["visitante"]) in wr else [])
                for placar, fonte in cands:
                    if placar == (j["gm"], j["gv"]):
                        continue
                    antes = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = placar
                    novo = erros()
                    if novo < base_err:
                        base_err, trocou = novo, True
                        j["obs"].append(f"placar da {fonte} ({placar[0]}-{placar[1]}; o ogol dá {antes[0]}-{antes[1]}): a tabela "
                                        "da RSSSF fecha com ele")
                        r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar da {fonte} (o ogol dá {antes[0]}-{antes[1]})")
                        break
                    j["gm"], j["gv"] = antes
    # data da RSSSF nos jogos do ogol quando difere de 1 dia (o ogol grava o dia seguinte nos jogos da noite; revisão
    # de 03/12/2026, IRN1-002 e UAE1-006) ou quando a do ogol cai fora da temporada
    if r["fonte_jogos"] == "ogol":
        ini, fim = anos(tp)
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"]:
                continue
            fora = not (f"{ini}-01-01" <= j["data"] <= f"{fim + (1 if ini == fim else 0)}-08-31")
            dias = abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
            if dias == 1 or (fora and dias <= 366):
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']})")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)")
        # jogo adiado que o ogol põe na data de outra rodada, com um dos clubes jogando duas vezes no dia (2014): fica a
        # data da RSSSF, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not x or not x["data"] or x["data"] == j["data"]:
                continue
            dobra = any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"]))
            livre = all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"]))
            if dobra and livre:
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data da RSSSF (o ogol dá {j['data']}, quando um dos clubes tem outro jogo)")
                j["data"] = x["data"]
                trocadas += 1
        if trocadas:
            r["obs"].append(f"{trocadas} data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro "
                            "jogo do clube)")
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og_conf and not og:   # a base é a RSSSF: o ogol confere
        outro = casar(liga, og_conf)
        # a data da RSSSF que põe um clube em dois jogos no dia (o jogo sob o cabeçalho de outra data, 2024/25): fica a
        # do ogol, quando com ela o clube não joga duas vezes
        dias_do_clube = Counter((c, j["data"]) for j in liga for c in (j["mandante"], j["visitante"]) if j["data"])
        for j in liga:
            x = outro.get(id(j))
            if not x or not x["data"] or not j["data"] or x["data"] == j["data"]:
                continue
            if any(dias_do_clube[(c, j["data"])] > 1 for c in (j["mandante"], j["visitante"])) and \
                    all(dias_do_clube[(c, x["data"])] == 0 for c in (j["mandante"], j["visitante"])):
                for c in (j["mandante"], j["visitante"]):
                    dias_do_clube[(c, j["data"])] -= 1
                    dias_do_clube[(c, x["data"])] += 1
                j["obs"].append(f"data do ogol (a RSSSF dá {j['data']}, quando um dos clubes tem outro jogo)")
                r["obs"].append(f"{j['mandante']} x {j['visitante']}: data do ogol ({x['data']}; a RSSSF dá {j['data']})")
                j["data"] = x["data"]
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and not j.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, dif)
    if rj and og:
        outro = casar(liga, rj)
        ok = dif = 0
        for j in liga:
            x = outro.get(id(j))
            if x and j is not x and not j.get("awd") and not x.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (RSSSF {x['gm']}-{x['gv']})")
        r["conf"]["RSSSF"] = (ok, dif)
    # placares que ficam x a matriz de resultados da Wikipédia
    if wr and liga and r["fonte_jogos"] != "Wikipédia":
        ok = dif = 0
        for j in liga:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd"):
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    liga += extra
    if extra and r["fonte_jogos"] == "nenhuma":   # só o desempate do título (1972, 1977, 1996/97)
        r["fonte_jogos"] = "RSSSF"
    # autores e público da RSSSF também nos jogos do ogol (o jogo casado, com o mesmo placar)
    idx = casar(liga, rj)
    for j in liga:
        x = idx.get(id(j))
        if j["fonte"] == "ogol" and x and (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            j["autores"] = j["autores"] or x["autores"]
            j["publico"] = j["publico"] or x["publico"]
            j["gols_texto"] = j.get("gols_texto") or x.get("gols_texto", "")
    # autores (RSSSF)
    for j in liga:
        if j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == "Liga")
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv, tp in AWD_SEM_GOLS)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: {r['fonte_tabela']} {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    # tabela da RSSSF x tabela da Wikipédia
    if r["fonte_tabela"] == "RSSSF":
        wt = {x["clube"]: x for x in F.wiki_tabela(tp)}
        for c, x in tab0.items():
            w = wt.get(c)
            if w and (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"] + "; a classificação é a tabela no momento do abandono")
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga))
    r["formato"] = formato(tp, r)
    return r


def jogos_vff(tp: str, r: dict, rj: list[dict]) -> list[dict]:
    """Os jogos do PDF da VFF (vff.liga), sem os cancelados (VFF_CANCELADOS), com as correções (VFF_CORRIGE), a data da
    rodada da RSSSF (DATA_RODADA_RSSSF) e a da nota do PDF (DATA_VFF); os jogos da RSSSF (rj) conferem o placar e o mando."""
    saida = []
    for x in vff.liga(tp):
        k = (tp, x["mandante"], x["visitante"])
        if k in VFF_CANCELADOS:
            continue
        j = F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], None, "VFF", f"vff:{vff.ARQUIVO[tp]}", rodada=x["rodada"])
        c = VFF_CORRIGE.get(k)
        if c:
            j["obs"].append(c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['rodada']}ª rodada): {c['gm']}-{c['gv']}, {c['motivo']}")
            j.update(gm=c["gm"], gv=c["gv"], corrigido=True)
        d = DATA_RODADA_RSSSF.get(tp, {}).get(x["rodada"])
        if d:
            j["data"] = d[0]
            j["obs"].append(f"data da rodada na RSSSF (\"{d[1]}\")")
        if k in DATA_VFF:
            j["data"] = DATA_VFF[k][0]
            j["obs"].append("data da " + DATA_VFF[k][1])
        saida.append(j)
    for x in rj:
        alvo = next((j for j in saida if {j["mandante"], j["visitante"]} == {x["mandante"], x["visitante"]}
                     and j["rodada"] == x["rodada"]), None)
        if alvo is None:
            r["difs"].append(f"RSSSF: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']} sem par no PDF da VFF")
            continue
        placar = (x["gm"], x["gv"]) if alvo["mandante"] == x["mandante"] else (x["gv"], x["gm"])
        if placar != (alvo["gm"], alvo["gv"]):
            r["difs"].append(f"{alvo['mandante']} {alvo['gm']}-{alvo['gv']} {alvo['visitante']} (RSSSF {x['gm']}-{x['gv']})")
        if alvo["mandante"] != x["mandante"]:
            alvo["obs"].append(f"a RSSSF dá {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']} ({x['rodada']}ª rodada), com "
                               f"o {x['mandante']} na frente; fica o mando do PDF da VFF (a ida foi no campo do {x['mandante']})")
        if x["data"] and not alvo["data"]:
            alvo["data"] = x["data"]
            alvo["obs"].append("data da RSSSF")
    return saida


def outras_fontes(r: dict) -> None:
    """Os autores dos gols (e, nos jogos da VFF sem data, a data, a hora e o público) pela Wikipédia vi (wiki_vi.py) e
    pelo transfermarkt (baixar_tm_gols.py), nos jogos sem autor: o jogo do mesmo par, com o mesmo placar e a data perto
    (até 3 dias; na VFF sem data, a mesma rodada), e só quando os gols com autor somam o placar, lado a lado. As
    diferenças de placar ficam na conferência (o placar do pacote não muda). Pendências de fonte de 25/12/2026."""
    tp = r["tp"]
    liga = [j for j in r["jogos"] if j["gm"] is not None and not j.get("awd")]
    # primeiro o transfermarkt (o nome inteiro do jogador, o mesmo em todos os jogos); a Wikipédia vi nos que faltam
    tm = F.tm_gols(tp)
    if tm:
        autores_tm(tm, liga, r)
    vi = wiki_vi.jogos(tp)
    if vi:
        ok = dif = com = 0
        for j in liga:
            w = _par_proximo(j, [w for w in vi if (w["mandante"], w["visitante"]) == (j["mandante"], j["visitante"])])
            if w is None:
                continue
            if (w["gm"], w["gv"]) != (j["gm"], j["gv"]):
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia vi {w['gm']}-{w['gv']})")
                continue
            ok += 1
            if j["fonte"] == "VFF":
                if not j["data"] and w["data"]:
                    j["data"] = w["data"]
                    j["obs"].append("data da Wikipédia vi")
                j["hora"] = j.get("hora") or w["hora"]
                j["publico"] = j.get("publico") or w["publico"]
            if not j["gols"] and w["gols1"] is not None and w["gols2"] is not None and \
                    (len(w["gols1"]), len(w["gols2"])) == (j["gm"], j["gv"]) and j["gm"] + j["gv"]:
                j["gols"] = [{"clube": c, "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia vi"}
                             for c, gs in ((j["mandante"], w["gols1"]), (j["visitante"], w["gols2"]))
                             for nome, mi, ac, tipo in gs]
                j["gols_texto"] = ""
                com += 1
        r["conf"]["Wikipédia vi"] = (ok, dif)
        r["vi"] = com


def _par_proximo(j: dict, ws: list[dict]) -> dict | None:
    """O jogo de ws (o mesmo par) com a data mais perto (até 3 dias) ou, sem a data, o da mesma rodada ou o único."""
    if j["data"]:
        com = [(abs((date.fromisoformat(w["data"]) - date.fromisoformat(j["data"])).days), k, w) for k, w in enumerate(ws) if w["data"]]
        com = [c for c in com if c[0] <= 3]
        return min(com)[2] if com else None
    mesma = [w for w in ws if j.get("rodada") and w.get("rodada") == j["rodada"]]
    return mesma[0] if len(mesma) == 1 else ws[0] if len(ws) == 1 and not j.get("rodada") else None


TM_TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Penalty": "penalti", "Own-goal": "contra", "Own goal": "contra"}


def autores_tm(tm: list[dict], liga: list[dict], r: dict) -> None:
    """Autores dos gols das rodadas do transfermarkt (cópia do coleta/ksa-1/importar.autores_tm): os nomes do
    transfermarkt vão para os do pacote por votos (mesmo placar com até 1 dia de diferença; vale com 3 votos ou mais). O
    jogo só recebe os autores quando o placar do transfermarkt é o do pacote e os gols com autor contam o placar passo a
    passo ("1:0", "1:1"...: o lado do gol vem do placar, também no gol contra) até o placar final."""
    votos = defaultdict(Counter)
    for t in tm:
        for j in liga:
            if (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and t["data"] and j["data"] and \
                    abs((date.fromisoformat(t["data"]) - date.fromisoformat(j["data"])).days) <= 1:
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"{r['tp']}: dois nomes do transfermarkt para o mesmo clube: {mapa}")
    por_par = defaultdict(list)
    for t in tm:
        por_par[(mapa.get(t["m"]), mapa.get(t["v"]))].append(t)
    ok = dif = com = 0
    for j in liga:
        ts = [t for t in por_par.get((j["mandante"], j["visitante"]), []) if t["data"] and j["data"] and
              abs((date.fromisoformat(t["data"]) - date.fromisoformat(j["data"])).days) <= 3]
        if len(ts) != 1:
            continue
        t = ts[0]
        if (t["gm"], t["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt {t['gm']}-{t['gv']})")
            continue
        ok += 1
        if j["gols"] or not j["gm"] + j["gv"]:
            continue
        gols, antes = [], (0, 0)
        for l in (l for l in t["lances"] if l["placar"]):
            agora = tuple(l["placar"])
            lado = 0 if agora == (antes[0] + 1, antes[1]) else 1 if agora == (antes[0], antes[1] + 1) else None
            if lado is None or not l["jogador"] or l["tipo"] not in TM_TIPO:
                gols = None
                break
            mi, ac = l["minuto"] or None, l["acrescimo"]   # "0'" = minuto desconhecido
            if mi and mi > 90 and ac is None:
                mi, ac = 90, mi - 90
            gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": re.sub(r"\s+", " ", l["jogador"]).strip(" .,'"),
                         "minuto": mi, "acrescimo": ac, "tipo": TM_TIPO[l["tipo"]], "fonte": "transfermarkt"})
            antes = agora
        if gols is not None and antes == (j["gm"], j["gv"]):
            j["gols"] = gols
            j["gols_texto"] = ""
            com += 1
    r["conf"]["transfermarkt"] = (ok, dif)
    r["tm"] = com


def autores(j: dict) -> tuple[list[dict], str]:
    if not j["gm"] and not j["gv"]:   # 0-0: o colchete só tem a temperatura ou o pênalti perdido
        return [], ""
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO[tp][:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: f"PDF da VFF (vff.org.vn/uploads/docs/{vff.ARQUIVO[tp]}.pdf, \"{x['secao']}\")") \
        if r["fonte_tabela"] == "VFF" else (lambda x: "Wikipédia (artigo da temporada)")
    publicadas = [(("Liga", ""), x) for x in tab]
    pub = [{"fase": f, "grupo": g, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for (f, g), x in publicadas]
    obs_linha = {}
    if of.get("co_campeao"):
        obs_linha[of["co_campeao"]] = "co-campeão (título dividido; D-07)"
    ordem = list(tab)
    if r["fonte_tabela"] == "RSSSF":
        ordem = confronto_direto(tp, ordem, liga, r)
    topo = [c for c in (camp, of.get("co_campeao") or vice) if c]
    if topo:
        ordem = sorted(ordem, key=lambda x: topo.index(x["clube"]) if x["clube"] in topo else len(topo))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; punição ou bônus)")
        nota = x.get("obs_bruta") or x.get("obs") or ""
        caiu = re.search(r"(?i)relegat|demot", nota) and not re.search(r"(?i)playoff", nota)
        if tp in PARTICIPANTES:
            obs_linha[x["clube"]] = "participante (a RSSSF só tem a lista dos clubes)"
        elif x.get("pos") is None and r["fonte_tabela"] == "RSSSF":   # "-.": excluído no meio da temporada
            obs_linha[x["clube"]] = "excluído no meio da temporada (RSSSF: sem posição)"
        if (tp, x["clube"]) in REBAIXADO_NOTA:   # o rebaixado que a linha da tabela não marca (VIE1-004)
            caiu = True
            obs_linha[x["clube"]] = "; ".join(o for o in (obs_linha.get(x["clube"]), REBAIXADO_NOTA[(tp, x["clube"])]) if o)
        if (tp, x["clube"]) in REBAIXADO_FICOU:   # D-319: caiu no campo (a linha de corte) e ficou pela vaga de outro
            caiu = True
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else ""
        if sit == "rebaixado" and (tp, x["clube"]) in REBAIXADO_FICOU:   # D-269: caiu no campo e ficou (RC5-598)
            obs_linha[x["clube"]] = "; ".join(o for o in (obs_linha.get(x["clube"]), REBAIXADO_FICOU[(tp, x["clube"])]) if o)
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": r["fonte_tabela"] + (" (com o campeão da lista em cima)" if camp else ""),
                    "observacao": obs_linha.get(x["clube"], "")})
    return clf, pub


def fases(jogos: list, tem: bool) -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "liga", "pontos_corridos", "")]
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: ORDEM_FASE[f]):
        saida.append((f, "mata_mata", "jogo_unico", ""))   # o desempate do título
    return saida


def formato(tp: str, r: dict) -> str:
    if not r["n"]:
        return "pontos corridos (sem a tabela: só o campeão)"
    if tp in PARTICIPANTES:
        return f"pontos corridos, {r['n']} clubes (só a lista dos clubes e o campeão)"
    if tp in SO_PONTOS:
        return "pontos corridos (só os dois primeiros, com os jogos e os pontos)"
    s = f"pontos corridos, {r['n']} clubes"
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem jogos: só a tabela final)"
    elif r["of"].get("sem_campeao"):
        s += " (abandonada)"
    if any(j["fase"] == "Desempate do título" for j in r["jogos"]):
        s += ", com desempate do título"
    if n_liga and r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    # os nomes da RSSSF e da Wikipédia: "National A1 Football Cup" (1980 a 1989), campeonato nacional (1990 a 1999/00),
    # "V-League" (o profissional, de 2000/01 a 2012) e "V.League 1" (de 2013 em diante)
    nome = "V.League 1" if tp >= "2013" else "V-League" if tp >= "2000/01" else \
        "Giải vô địch quốc gia (Campeonato Nacional)" if tp >= "1990" else "Giải bóng đá A1 toàn quốc (National A1 Football Cup)"
    return f"{nome} {tp}"


def _chave_grafia(nome: str) -> str:
    """A chave da grafia: sem acento, apóstrofo, hífen, espaço e ponto, em minúsculas (como no jor-1; "Đại Ninh" =
    "Ðại Ninh", com a letra Ð islandesa)."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[\s'`´\-.]", "", s)


def juntar_grafias(res: list[dict]) -> None:
    """D-313 (02/01/2027; RC5-644, o modelo do jor-1/importar.py): tira os caracteres de controle do nome ("Hilton
    \x93Mauro Moreira") e junta as grafias do mesmo jogador (a mesma _chave_grafia) no mesmo clube, na mesma temporada e
    nas temporadas seguidas da lista em que ele marcou pelo clube (uma cadeia); a que fica é a mais usada no clube (no
    empate, a mais usada na cadeia, depois a ordem alfabética). Temporadas não seguidas ficam separadas (D-313)."""
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["jogador"] and re.search(r"[\x00-\x1f\x7f-\x9f]", g["jogador"]):
                    g["jogador"] = re.sub(r"\s+", " ", re.sub(r"[\x00-\x1f\x7f-\x9f]", "", g["jogador"])).strip()
                    r["obs"].append(f"o nome \"{g['jogador']}\" vinha com um caractere de controle da página (tirado)")
    pos = {r["tp"]: i for i, r in enumerate(res)}
    uso = defaultdict(lambda: defaultdict(Counter))   # (clube, chave) -> temporada -> grafia -> gols
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                if g["jogador"]:
                    uso[(g["clube"], _chave_grafia(g["jogador"]))][r["tp"]][g["jogador"]] += 1
    troca_: dict[tuple, str] = {}   # (temporada, clube, grafia) -> a grafia que fica
    for (cl, _), por in uso.items():
        if len({n for c in por.values() for n in c}) < 2:
            continue
        no_clube = sum(por.values(), Counter())
        tps = sorted(por, key=pos.get)
        cadeias = [[tps[0]]]
        for t in tps[1:]:
            if pos[t] == pos[cadeias[-1][-1]] + 1:
                cadeias[-1].append(t)
            else:
                cadeias.append([t])
        for cad in cadeias:
            cnt = sum((por[t] for t in cad), Counter())
            if len(cnt) < 2:
                continue
            fica = min(cnt, key=lambda n: (-no_clube[n], -cnt[n], n))
            for t in cad:
                for n in por[t]:
                    if n != fica:
                        troca_[(t, cl, n)] = fica
    for r in res:
        n = 0
        for j in r["jogos"]:
            for g in j["gols"]:
                novo = troca_.get((r["tp"], g["clube"], g["jogador"]))
                if novo:
                    g["jogador"] = novo
                    n += 1
        if n:
            ex = sorted({f"{a} -> {b}" for (t, _, a), b in troca_.items() if t == r["tp"]})
            r["obs"].append(f"{n} gol(s) com a grafia do jogador unificada no clube (D-313: {'; '.join(ex)})")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    oficiais = lista()
    for o in oficiais:   # o vice da lista trocado por outra fonte (explicacoes.VICE)
        if o["temporada"] in VICE:
            o["vice"], o["vice_motivo"] = VICE[o["temporada"]]
    res = [wiki_fases.edicao(o, sys.modules[__name__]) if o["temporada"] in wiki_fases.TEMPORADAS else
           parte2.edicao_acumulada(o, sys.modules[__name__]) if o["temporada"] in parte2.ACUMULADAS else
           edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if (not so or o["temporada"] in so) and o["temporada"] not in PARTE_2_PENDENTE]
    for r in res:
        if r["of"].get("vice_motivo"):
            r["obs"].append("vice: " + r["of"]["vice_motivo"])
        outras_fontes(r)
    juntar_grafias(res)   # D-313 (RC5-644)
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        ano_nome = ini   # o ano dos nomes de fonte: o da temporada, sem o ANO_INICIO (RC5-599: 2012 não vira 2011)
        if tp in ANO_INICIO:   # a temporada que começou no fim do ano anterior (VIE1-007)
            ini = ANO_INICIO[tp][0]
            r["obs"].append(ANO_INICIO[tp][1])
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "",
                     "vice": "" if of.get("co_campeao") or of.get("sem_campeao") or tp in PARTICIPANTES else of["vice"] or (r["clf"][1]["clube"] if len(r["clf"]) > 1 else ""),
                     "co_campeao": of.get("co_campeao") or "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               (f"; tabela: {r['fonte_tabela']}" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                         "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        jogos = sorted(r["jogos"], key=lambda j: (ordem_fase[j["fase"]], j["grupo"], j["data"] or "", j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                if j.get("vencedor"):
                    obs.append(f"vitória dada ao {j['vencedor']} sem gols (RSSSF: \"{j['obs_fonte']}\"); fica sem placar")
                if j.get("sem_placar"):
                    obs.append("a RSSSF dá só o vencedor (\"+:-\"), sem placar: fica 3-0, o placar dos jogos dados da época")
                if not j.get("vencedor"):
                    obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                               + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            if j.get("esp"):   # resultado sem placar: "bt"/"lt" -> vit_m/vit_v, "drw" -> emp (código comum a, 02/01/2027)
                esp = j["esp"]
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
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
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "vff" if p["fonte"].startswith("PDF da VFF")
                                    else "wikipedia"].add((p["nome_fonte"], ano_nome))
        so_rsssf = all(g["fonte"] == "RSSSF" for j in jogos for g in j["gols"])
        if tp in ARTILHEIRO_FONTE:
            for jogador, clube_, gols_ in ARTILHEIRO_FONTE[tp][0]:
                ar_l.append({"temporada": tp, "jogador": jogador, "clube": clube_, "gols": gols_, "fonte": ARTILHEIRO_FONTE[tp][1]})
        elif gols_ed and autores_ed >= 0.95 * gols_ed and (tp in ARTILHEIRO_NOTA or tp in ARTILHEIRO_CONFERIDO) and                 r["esperados_total"] and len(jogos) >= r["esperados_total"]:   # D-324: a soma conferida e uma lista
            por = defaultdict(Counter)
            for j in jogos:
                for g in j["gols"]:
                    if g["tipo"] != "contra":
                        por[g["jogador"]][g["clube"]] += 1
            if por:
                topo = max(sum(c.values()) for c in por.values())
                for p_, c in por.items():
                    if sum(c.values()) == topo:
                        ar_l.append({"temporada": tp, "jogador": p_, "clube": c.most_common(1)[0][0], "gols": topo,
                                     "fonte": f"soma dos gols com autor ({autores_ed} de {gols_ed})" +
                                              ("" if so_rsssf else "; igual à lista da Wikipédia en (D-324)") +
                                              (f"; {ARTILHEIRO_NOTA[tp]}" if tp in ARTILHEIRO_NOTA else "")})
        n_liga = r.get("n_conf", sum(1 for j in jogos if j["fase"] == "Liga"))
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados_total"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = e["rotulo"] if any(x["temporada"] == e["rotulo"] for x in lista()) else None   # o rótulo é a temporada
        for o in json.loads((DADOS / "ogol" / f"{e['id']}.json").read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if tp and clube(nm, tp):
                    nomes_fonte[clube(nm, tp)]["ogol"].add((nm, int(tp[:4])))
    cl_l = []
    for c in sorted(usados):
        cidade, provincia, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": provincia, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "vie-1", "nome": "Campeonato Vietnamita", "nome_curto": "Vietnamita", "tipo": "liga", "nivel": 1,
        "pais": "VIE", "pais_nome": "Vietnã", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Vietnamita",
        "menu_painel": "Vietnã · 1ª divisão", "do_painel": "do Campeonato Vietnamita", "o_painel": "o Campeonato Vietnamita",
        "observacao": "liga nacional unificada desde 1980 (National A1 Football Cup, campeonato nacional, V-League e, desde "
                      "2013, V.League 1); as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979 não entram"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "VIE", "nome": "Vietnã", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
