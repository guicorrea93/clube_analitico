"""Pendências de fonte de 25/12/2026: o que entra no pacote das fontes novas (transfermarkt por rodada, Wikipédia em
malaio, Soccerway), sempre conferido com a tabela da RSSSF ou com o placar do pacote.

- jogos_matriz(tp, tab, pv, r): os jogos de 2011 e 2012, que a RSSSF não tem. Placar e mando das matrizes de resultados
  da Wikipédia en e ms; em 2012 também as caixas de jogo da ms (data, hora local, placar) e o calendário do transfermarkt
  (data, placar); em 2011 o Soccerway (data e rodada das rodadas 7 e 11 a 26). Onde as fontes discordam no placar, fica o
  da maioria e, se a tabela da RSSSF não fechar, o que a faz fechar. Só entram se refazem a tabela da RSSSF nos 14 clubes
  (critério da D-98, o mesmo do arquivo dimos); senão a temporada fica sem jogos, com a nota.
- autores(tp, liga, r): autores dos gols pelas páginas de rodada do transfermarkt (2016 a 2025/26; tm_rodadas.py) e,
  onde falta, pelas caixas de jogo da Wikipédia ms (2009, 2012, 2016, 2017, 2024/25 e 2025/26; wiki_ms.py); só no jogo
  com o mesmo placar e com os gols somando o placar, lado a lado, todos com o nome do jogador. O público vem junto
  (só onde o pacote não tem).
- grafias(tp, liga, r): um nome só por jogador no mesmo clube e temporada (parecer da revisão de 26/12/2026, RC5-325).
- conferir_tm(tp, liga, r): o calendário do transfermarkt (gesamtspielplan, saison 2004) contra os jogos de 2005: data,
  mando e placar (a matriz da Wikipédia en não cabe nos 3 turnos de 2005).

Os nomes das fontes novas são ligados aos do pacote por votos (o jogo com o mesmo placar a até 1 dia dá um voto a cada
par de nomes; vale o mais votado, com 3 votos ou mais), como na Tailândia (coleta/tha-1/importar._por_votos).
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
import fontes as F  # noqa: E402
import soccerway  # noqa: E402
import tm_rodadas  # noqa: E402
import wiki_ms  # noqa: E402

CAIXAS_MS = {"2009", "2012", "2016", "2017", "2024/25", "2025/26"}   # artigos ms com as caixas de (quase) todos os jogos


def saison_tm(tp: str) -> int:
    """saison_id do transfermarkt: "2016" -> 2015 (a temporada de um ano é a do ano seguinte), "2024/25" -> 2024."""
    return int(tp[:4]) if "/" in tp else int(tp) - 1


def _dias(a: str | None, b: str | None) -> int:
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days) if a and b else 999


def por_votos(liga: list[dict], outros: list[dict], com_data: bool = True) -> dict[str, str]:
    """Nome da outra fonte -> clube do pacote (votos: mesmo placar, a até 1 dia quando `com_data`)."""
    votos = defaultdict(Counter)
    for o in outros:
        for j in liga:
            if (o["gm"], o["gv"]) == (j["gm"], j["gv"]) and (not com_data or _dias(o["data"], j["data"]) <= 1):
                votos[o["m"]][j["mandante"]] += 1
                votos[o["v"]][j["visitante"]] += 1
    return {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}


def casar_fonte(liga: list[dict], outros: list[dict]) -> dict[int, dict]:
    """id(jogo do pacote) -> o jogo da outra fonte com o mesmo par (nomes por votos) e a data mais perto."""
    from importar import casar
    mapa = por_votos(liga, outros)
    trad = [dict(o, mandante=mapa[o["m"]], visitante=mapa[o["v"]], original=o) for o in outros
            if o["m"] in mapa and o["v"] in mapa]
    return {k: v["original"] for k, v in casar(liga, trad).items()}


def _erros(jogos: list[dict], tab: list[dict], pv: int) -> int:
    from importar import tabela
    calc = tabela(jogos, pv)
    return sum(abs(calc[x["clube"]][k] - x[q]) for x in tab for k, q in (
        ("jogos", "jogos"), ("vitorias", "v"), ("empates", "e"), ("derrotas", "d"), ("gols_pro", "gp"), ("gols_contra", "gc")))


def jogos_matriz(tp: str, tab: list[dict], pv: int | None, r: dict) -> list[dict]:
    en, ms = F.wiki_resultados(tp), wiki_ms.matriz(tp)
    if tp not in ("2011", "2012") or not en or not tab or not pv:
        return []
    base = [{"mandante": m, "visitante": v, "gm": g[0], "gv": g[1], "data": None, "fase": "Liga"} for (m, v), g in en.items()]
    def por_par(lista: list[dict]) -> dict[tuple[str, str], dict]:
        """O jogo de cada par na fonte. As caixas da ms e o feed do Soccerway trazem também jogos das copas com o mesmo
        par (Kedah 1-0 Sabah, 17/07/2012, Malaysia Cup): com mais de um, fica o de placar igual a uma das matrizes; sem
        ele, nenhum."""
        mapa = por_votos(base, lista, com_data=False)
        grupos = defaultdict(list)
        for o in lista:
            if o["m"] in mapa and o["v"] in mapa:
                grupos[(mapa[o["m"]], mapa[o["v"]])].append(o)
        saida = {}
        for par, os_ in grupos.items():
            certos = [o for o in os_ if (o["gm"], o["gv"]) in (en.get(par), ms.get(par))]
            if len(os_) == 1 or len(certos) == 1:
                saida[par] = (certos or os_)[0]
        return saida

    outras = {}   # fonte -> {(mandante, visitante): jogo}
    if tp == "2012":
        outras["transfermarkt"] = por_par(tm_rodadas.calendario(2011))
        outras["Wikipédia ms (caixas)"] = por_par([x for x in wiki_ms.caixas(tp) if x["data"]])
    outras["Soccerway"] = por_par([o for o in soccerway.jogos(int(tp)) if o["rodada"]])   # sem rodada: jogo de copa
    jogos, notas = [], Counter()
    for j in base:
        par = (j["mandante"], j["visitante"])
        j["fontes_placar"] = {"Wikipédia en": en[par], **({"Wikipédia ms (matriz)": ms[par]} if par in ms else {}),
                              **{f: (o[par]["gm"], o[par]["gv"]) for f, o in outras.items() if par in o}}
        votos = Counter(j["fontes_placar"].values())   # a maioria; no empate, a primeira (a en)
        j["cands"] = [g for g, _ in votos.most_common()]
        j["gm"], j["gv"] = j["cands"][0]
        jogos.append(j)
    base_err = _erros(jogos, tab, pv)
    trocou = True
    while trocou and base_err:
        trocou = False
        for j in jogos:
            for g in j["cands"][1:] + j["cands"][:1]:
                if g == (j["gm"], j["gv"]):
                    continue
                antes = (j["gm"], j["gv"])
                j["gm"], j["gv"] = g
                novo = _erros(jogos, tab, pv)
                if novo < base_err:
                    base_err, trocou = novo, True
                    break
                j["gm"], j["gv"] = antes
    if base_err:
        r["obs"].append(f"as matrizes de resultados da Wikipédia (en e ms) e as outras fontes não refazem a tabela da RSSSF "
                        f"({base_err} números diferentes): os jogos ficam de fora (critério da D-98)")
        return []
    saida = []
    for j in jogos:
        par = (j["mandante"], j["visitante"])
        placar = (j["gm"], j["gv"])
        obs = []
        contra = [f"{f} {g[0]}-{g[1]}" for f, g in j["fontes_placar"].items() if g != placar]
        if contra:
            a_favor = [f for f, g in j["fontes_placar"].items() if g == placar]
            obs.append(f"placar de {', '.join(a_favor)} ({placar[0]}-{placar[1]}), com o qual a tabela da RSSSF fecha; "
                       f"{'; '.join(contra)}")
            notas["placar"] += 1
        tm_ = outras.get("transfermarkt", {}).get(par)
        cx_ = outras.get("Wikipédia ms (caixas)", {}).get(par)
        sw_ = outras["Soccerway"].get(par)
        # a data só da fonte que dá o mesmo placar (a de placar diferente pode ser outro jogo)
        datas = [(f, o["data"]) for f, o in (("Wikipédia ms", cx_), ("transfermarkt", tm_), ("Soccerway", sw_))
                 if o and o["data"] and (o["gm"], o["gv"]) == placar]
        dia, hora, rodada = None, None, None
        if datas:
            conta = Counter(d for _, d in datas)
            dia = conta.most_common(1)[0][0]
            if len(conta) > 1:
                obs.append("data de " + ", ".join(f for f, d in datas if d == dia) + "; " +
                           "; ".join(f"{f} {d}" for f, d in datas if d != dia))
                notas["data"] += 1
            notas["com 2 datas iguais" if sum(1 for _, d in datas if d == dia) >= 2 else "com 1 data"] += 1
        else:
            obs.append("sem data: a matriz de resultados não tem a data, e o Soccerway só tem as rodadas 7 e 11 a 26")
            notas["sem data"] += 1
        if cx_ and cx_["data"] == dia:
            hora = cx_["hora"]
        # a rodada da fonte que dá o placar e a data que ficam (o transfermarkt erra o mês em 20 jogos de 2012)
        rodada = next((o["rodada"] for o in (sw_, tm_) if o and o.get("rodada") and o["data"] == dia
                       and (o["gm"], o["gv"]) == placar), None)
        fonte_id = "wiki-ms:" + tp if cx_ else "wiki:" + tp
        novo = F._novo(j["mandante"], j["visitante"], j["gm"], j["gv"], dia, "Wikipédia", fonte_id, hora=hora,
                       rodada=rodada, obs=obs)
        if cx_ and cx_["data"] == dia and (cx_["gm"], cx_["gv"]) == placar:
            novo["caixa_ms"] = cx_
        saida.append(novo)
    fontes_txt = ("as matrizes de resultados da Wikipédia en e ms, as caixas de jogo da ms (data, hora e placar) e o "
                  "calendário do transfermarkt (saison 2011)" if tp == "2012" else
                  "as matrizes de resultados da Wikipédia en e ms e o Soccerway (rodadas 7 e 11 a 26)")
    r["obs"].append(f"jogos de {tp} pelas fontes novas ({fontes_txt}): os {len(saida)} refazem a tabela da RSSSF dos {len(tab)} clubes (critério da "
                    f"D-98; pendência de fonte de 25/12/2026); {notas['placar']} placar(es) com uma fonte contra; "
                    f"{notas['com 2 datas iguais']} datas com duas fontes iguais, {notas['com 1 data']} com uma, "
                    f"{notas['sem data']} sem data" + (f"; {notas['data']} data(s) com uma fonte contra" if notas["data"] else ""))
    return saida


def _gols(j: dict, gs: list[list], fonte: str) -> list[dict] | None:
    # o minuto 0 do transfermarkt é o "sem minuto" da página (5 gols: 2017 Perak x Selangor, 11/07; 2022 Terengganu x
    # JDT, 10/08, e Kedah x Petaling Jaya City, 01/10): fica vazio (parecer da revisão de 26/12/2026, RC5-325)
    if (len(gs) == j["gm"] + j["gv"] and sum(1 for g in gs if g[0] == "m") == j["gm"] and all(g[1] for g in gs)):
        return [{"clube": j["mandante"] if g[0] == "m" else j["visitante"], "jogador": g[1],
                 "minuto": None if fonte == "transfermarkt" and g[2] == 0 else g[2],
                 "acrescimo": g[3], "tipo": g[4], "fonte": fonte} for g in gs]
    return None


# parecer da revisão de 26/12/2026 (RC5-325): o mesmo jogador com outro nome no mesmo clube e temporada, que a chave de
# grafias() não junta; a Wikipédia en (2016 Malaysia Super League, Top scorers) dá "Patrick Cruz" (T-Team) com 10, a
# soma dos 3 nomes do pacote
MESMO_JOGADOR = {
    ("2016", "T-Team", "Patrick Cruz"): "Patrick dos Santos Cruz",
}
# parecer da revisão de 29/12/2026 (RC5-352): os pares em que um nome está dentro do outro (prenome Mohd/Muhammad ou
# sobrenome a mais), no mesmo clube e temporada, juntos só com prova. Provas: (a) os dois nomes levam ao mesmo artigo
# (mesmo pageid) da Wikipédia ms ou en (API com redirects, consultada em 30/12/2026: data/coleta/mas-1/wikipedia/
# jogadores_rc5-352.json); (b) a lista de artilheiros da Wikipédia ms ou en da temporada dá ao jogador os gols que só
# fecham somando os dois nomes; (c) a caixa de jogo da ms dá os dois nomes no mesmo gol ("[[Mohd Riduwan M'aon|Riduwan
# M'aon]]"). Fica o nome da lista de artilheiros ou, sem ela, o do artigo. Os 8 pares sem prova ficam como estão:
# 2002 Selangor Aiman Wong / Aiman Wong Abdullah, 2003 Kelantan Akmal Tabarani / Akmal Ahmad Tabarani, 2004 Kedah
# Akmal Rizal Rakhli / Akmal Rizal Ahmad Rakhli, 2004 Penang Jose Barreto / Jose Marcio Barreto, 2004 Perlis
# Kaironnisam Hussain / Kaironnisam Sahabuddin Hussain, 2004 Sarawak Rodrigo Anderson / Rodrigo Anderson Silva e
# Fernando Manuel / Fernando Manuel Co (2+6 = 8; a RSSSF dá 9 a Fernando Manuel Co e a en, 6), 2009 Johor Darul Ta'zim
# Nurul Azwan Roya / Md Nurul Azwan Roya (4+5 = 9; a lista da ms e da en dá 8 a Mohd Nurul Azwan Roya).
MESMO_JOGADOR.update({
    # 2009: lista "Senarai penjaring" da ms (= en) e/ou o mesmo artigo
    ("2009", "Negeri Sembilan", "Shukor Adan Shukor Adan"): "Shukor Adan",   # lista: Muhammad Shukor Adan 5 = 3+2
    ("2009", "Selangor", "Amri Yahyah"): "Mohd Amri Yahyah",                 # mesmo artigo (ms 138281, en 16872817)
    ("2009", "Terengganu", "Ashaari Shamsuddin"): "Mohd Ashaari Shamsuddin",  # lista: 17 = 16+1; ms 113728, en 44141813
    ("2009", "UPB-MyTeam", "Nazrin Nawi"): "Mohd Nazrin Nawi",               # lista: 2 = 1+1
    ("2009", "UPB-MyTeam", "Fazrul Hazli Kadri"): "Fazrul Hazli",            # lista: 4 = 1+3; en 32149881
    # 2012
    ("2012", "Felda United", "Raimi Mohd Nor"): "Mohd Raimi Mohd Nor",       # mesmo artigo (en 34363836)
    ("2012", "Felda United", "Mohd Farderin Kadir"): "Farderin Kadir",       # mesmo artigo (en 19815740)
    ("2012", "Johor Darul Ta'zim", "Riduwan M'aon"): "Mohd Riduwan M'aon",   # ms: os dois no gol de 19/06 (31')
    ("2012", "Kuala Lumpur City", "Muhammad Afiq Azmi"): "Afiq Azmi",        # ms: os dois no gol de 12/05 (29')
    ("2012", "Terengganu", "Francis Doe"): "Francis Doe Forkey",             # lista da en: 14 = 8+6; en 10484740
    # 2016: lista "Penjaring Terbanyak" da ms e da en e/ou o mesmo artigo
    ("2016", "Felda United", "Forkey Doe"): "Francis Forkey Doe",            # lista: 15 = 14+1
    ("2016", "Felda United", "Muhammad Hadin Azman"): "Hadin Azman",         # mesmo artigo (ms 818331)
    ("2016", "Johor Darul Ta'zim", "Safiq Rahim"): "Mohd Safiq Rahim",       # mesmo artigo (ms 138220, en 21651348)
    ("2016", "Johor Darul Ta'zim", "Amirul Hadi Zainal"): "Mohd Amirul Hadi Zainal",   # ms 116071, en 17069469
    ("2016", "Johor Darul Ta'zim", "Amri Yahyah"): "Mohd Amri Yahyah",       # ms 138281, en 16872817
    ("2016", "Kelantan", "Wan Zack Haikal Wan Noor"): "Wan Zack Haikal",     # lista da ms: 5 = 4+1; ms 290831
    ("2016", "Kelantan", "Mohd Badhri Mohd Radzi"): "Badhri Radzi",          # mesmo artigo (ms 301466, en 22888483)
    ("2016", "Perak", "Mohd Fazrul Hazli Mohd Kadri"): "Fazrul Hazli Kadri",  # lista da en: 7 = 5+2; en 32149881
    ("2016", "T-Team", "Muhammad Safawi Rasid"): "Safawi Rasid",             # mesmo artigo (en 51494487)
})
# parecer da revisão de 02/01/2027 (RC5-612, D-313): os que sobraram, juntos só com prova. 1997 Perak: a RSSSF (malay97)
# escreve "Repasi" (3 gols), "Laszlo Repasi" (1) e "Rapasi" (4) e dá na lista de artilheiros um só, "19 Laszlo Repasi
# (Perak; Hungary)"; a Wikipédia en (László Répási, pageid 12115075; "Laszlo Repasi" redireciona para ele) dá o húngaro
# no Perak em 1997 (26 jogos, 19 gols), artilheiro da liga: fica "Laszlo Repasi". O "G.Rapasi" (2 gols, 06/09/1997)
# fica à parte: a inicial G não é a do László (na dúvida, separados). 2003 Selangor: "Nizaruddin Yusof" (2) e
# "Nizaruddin Yusoff" (2) são o Mohd Nizaruddin Yusof da Wikipédia en (pageid 12161548; Selangor de 2000 a 2003, o único
# com esse nome): fica o nome do artigo. Sem prova, ficam separados: 2002 Melaka United "Armi Sharif" / "Armi Shariff"
# (nenhum artigo nem lista) e 2025/26 DPMM "Jordan" / "Jordan Murray" (o transfermarkt dá dois jogadores: 979727 e 603438)
MESMO_JOGADOR.update({
    ("1997", "Perak", "Repasi"): "Laszlo Repasi",
    ("1997", "Perak", "Rapasi"): "Laszlo Repasi",
    ("2003", "Selangor", "Nizaruddin Yusoff"): "Nizaruddin Yusof",
    # D-313 (entre temporadas seguidas, no mesmo clube): Perak 2004 "K.Nantha Kumar" (2) e 2005 "K.Nanthakumar" (1) ficam
    # com a mais usada no trecho; o "K.Nanthakumar" de 2002 fica (2003 no meio, sem gol dele: não são seguidas)
    ("2005", "Perak", "K.Nanthakumar"): "K.Nantha Kumar",
})


def _chave(nome: str) -> str:
    """Sem acento, sem pontuação, sem maiúscula e sem ordem: "Jorge Pereyra Díaz" = "Jorge Pereyra Diaz", "K.Rajan" =
    "K Rajan", "Md Azamuddin Akil" = "Azamuddin Md Akil"."""
    import re
    import unicodedata
    # RC5-612 (02/01/2027, D-313): o apóstrofo sai sem virar espaço ("Saufi Sa'adi" = "Saufi Saadi")
    n = re.sub(r"['’‘`ʻʼ]", "", nome)
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return " ".join(sorted(re.sub(r"[^a-z]+", " ", n).split()))


def grafias(tp: str, liga: list[dict], r: dict) -> None:
    """Parecer da revisão de 26/12/2026 (RC5-325): na mistura das fontes (RSSSF, transfermarkt e caixas da Wikipédia ms)
    o mesmo jogador vem escrito de 2 ou 3 jeitos no mesmo clube e temporada ("Jorge Pereyra Díaz" e "Jorge Pereyra
    Diaz", "Juan Martín Lucero" e "Juan Martin Lucero", 2016): fica um nome só, o mais usado na temporada (no empate, o
    com acento, depois o mais longo). Os gols não mudam."""
    grupos, juntos, provados = defaultdict(Counter), set(), set()
    for j in liga:
        for g in j["gols"]:
            if (tp, g["clube"], g["jogador"]) in MESMO_JOGADOR:
                g["jogador"] = MESMO_JOGADOR[(tp, g["clube"], g["jogador"])]
                juntos.add((g["clube"], g["jogador"]))
                provados.add((g["clube"], g["jogador"]))
            grupos[(g["clube"], _chave(g["jogador"]))][g["jogador"]] += 1
    troca = {}
    for (c, _), cont in grupos.items():
        if len(cont) > 1:
            fica = max(cont, key=lambda n: (cont[n], sum(1 for ch in n if ord(ch) > 127), len(n), n))
            troca.update({(c, n): fica for n in cont if n != fica})
    for j in liga:
        for g in j["gols"]:
            g["jogador"] = troca.get((g["clube"], g["jogador"]), g["jogador"])
    juntos |= {(c, f) for (c, _), f in troca.items()}
    if juntos:
        # RC5-352: os juntos pela prova (MESMO_JOGADOR) ficam com o nome da prova, não com o mais usado
        r["obs"].append(f"autores: {len(juntos)} jogador(es) com 2 ou 3 grafias no mesmo clube ficam com "
                        "uma só, a mais usada na temporada" +
                        (f" ({len(provados)} com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que "
                         "é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313)" if provados else "") +
                        " (os gols não mudam)")


def autores(tp: str, liga: list[dict], r: dict) -> None:
    jogos = [j for j in liga if j["fase"] == "Liga" and j["gm"] is not None]
    arq = tm_rodadas.SAIDA / f"rodadas_{saison_tm(tp)}.json"
    tm = json.loads(arq.read_text(encoding="utf-8")) if int(tp[:4]) >= 2016 and arq.exists() else []
    partes = []
    if tm:
        idx = casar_fonte(jogos, tm)
        ok = dif = com = sem = pub = 0
        for j in jogos:
            o = idx.get(id(j))
            if not o:
                continue
            if (o["gm"], o["gv"]) != (j["gm"], j["gv"]):
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt "
                                 f"{o['gm']}-{o['gv']})")
                continue
            ok += 1
            if o["publico"] and not j.get("publico"):
                j["publico"], pub = o["publico"], pub + 1
            if j["gols"] or j.get("awd"):
                continue
            gs = _gols(j, o["gols"], "transfermarkt")
            if gs:
                j["gols"], com = gs, com + 1
            elif j["gm"] + j["gv"]:
                sem += 1
        r["conf"]["transfermarkt"] = (ok, dif)
        partes.append(f"autores dos gols de {com} jogos e público de {pub} pelo transfermarkt (páginas de rodada, saison_id "
                      f"{saison_tm(tp)}; {ok} placares iguais, {dif} diferentes)" +
                      (f"; em {sem} os gols da página não somam o placar" if sem else ""))
    if tp in CAIXAS_MS:
        from importar import casar
        cx = wiki_ms.caixas(tp)
        # os nomes pelos votos das caixas com data; a caixa sem data (76 em 2009) casa só pelo par (um jogo por mando)
        mapa = por_votos(jogos, [x for x in cx if x["data"]])
        trad = [dict(o, mandante=mapa[o["m"]], visitante=mapa[o["v"]], original=o) for o in cx if o["m"] in mapa and o["v"] in mapa]
        idx = {k: v["original"] for k, v in casar(jogos, trad).items()}
        ok = dif = com = pub = 0
        for j in jogos:
            o = idx.get(id(j))
            if not o:
                continue
            if (o["gm"], o["gv"]) != (j["gm"], j["gv"]):
                dif += 1
                continue
            ok += 1
            if o["publico"] and not j.get("publico"):
                j["publico"], pub = o["publico"], pub + 1
            if j["gols"] or j.get("awd") or not o["gols"]:
                continue
            gs = _gols(j, o["gols"], "Wikipédia ms")
            if gs:
                j["gols"], com = gs, com + 1
        r["conf"]["Wikipédia ms"] = (ok, dif)
        partes.append(f"autores dos gols de {com} jogos e público de {pub} pelas caixas de jogo da Wikipédia ms (Liga Super "
                      f"Malaysia {tp.replace('/', '-')}; {ok} placares iguais, {dif} diferentes)")
    if partes:
        r["obs"].append("; ".join(partes) + " (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar)")


def conferir_tm(tp: str, liga: list[dict], r: dict) -> None:
    if tp != "2005":
        return
    cal = tm_rodadas.calendario(2004)
    idx = casar_fonte(liga, cal)
    ok = sum(1 for j in liga if (o := idx.get(id(j))) and o["data"] == j["data"] and (o["gm"], o["gv"]) == (j["gm"], j["gv"]))
    r["conf"]["transfermarkt"] = (ok, len(liga) - ok)
    r["obs"].append(f"o calendário do transfermarkt (saison 2004) dá {ok} dos {len(liga)} jogos com a mesma data, o mesmo "
                    "mando e o mesmo placar da RSSSF")
