"""Monta o pacote do Campeonato Australiano (aus-1) em data/coleta/aus-1/pacote/.

- Edições: as 49 temporadas de 1977 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): National Soccer League
  (1977 a 2003/04) e A-League (2005/06 em diante); 2004/05 sem liga. Campeão: a lista da RSSSF (campeoes.py), o
  vencedor da Grand Final desde 1984 (antes, o primeiro da tabela); o vice é o perdedor da Grand Final; a melhor
  campanha da fase regular (Premier) na observação. A temporada é a escrita ("1977", "1989/90").
- Jogos: da fase regular, do ogol (1977 a 1982 e 2005/06 em diante; a RSSSF completa os jogos que faltam e confere os
  placares), do ozfootball (1984 a 1995/96, só nas temporadas em que a tabela refeita fecha com a da RSSSF; D-124, de
  1984 a 1993/94; 1994/95 e 1995/96 estendida pelo Guilherme em 24/12/2026) e da RSSSF (1987 em parte, 1996/97 a
  2003/04). A fase final vem da RSSSF (1986, 1989/90 e 1990/91: do ozfootball).
- Classificação (D-02, revisão de 16/12/2026, AUS1-001): o campeão e o vice; depois a última fase de liga (2002/03: o
  grupo dos 6, pela tabela publicada dele, D-74); depois os eliminados por fase alcançada e, na mesma fase, pela campanha
  toda (fase regular e fase final; pontos, saldo e gols pró; D-02 A, D-295); só quando um deles foi isento de uma rodada
  (A-League: os 2 primeiros direto na semifinal), pelos pontos da fase regular, que todos jogaram (D-268; tabela única:
  a posição dela desempata); conferências: por jogo só se os tamanhos diferem (D-247); depois os outros pela tabela. Os números somam a fase regular (tabela da RSSSF) e a fase final.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; RSSSF x ogol
  nos placares; os placares que ficam contra a matriz de resultados da Wikipédia.
- Pendências de fonte de 25/12/2026: 1984 entra com os jogos do ozfootball (a página repetia 3 blocos de jogo; sem as
  cópias, a tabela fecha com a da RSSSF; ozfootball.jogos). De 1996/97 a 2003/04, os autores e o público dos jogos da
  RSSSF pelas páginas das rodadas e da fase final do ozfootball (gols_rodadas_oz). Na A-League, o transfermarkt (baixar_tm.py: autores dos gols
  e público; dados_tm) e a ESPN (baixar_espn.py: estádio, cartões, hora e o que o transfermarkt não deu; dados_espn), só
  no jogo com o mesmo placar; o artilheiro da A-League quando a soma dos gols com autor é a do infobox da Wikipédia en
  (artilheiros_aleague, D-75). D-228 (25/12/2026): o jogo da rodada de vários dias sem o dia em nenhuma fonte fica com a
  data vazia e "data entre X e Y" na observação (ozfootball._jogos_9495, rodadas_oz; o 1º dia fica só por dentro).
  D-259 (30/12/2026): o dérbi de Melbourne de 2022/23, suspenso e completado depois, é um jogo só, com a data do início
  e a nota (explicacoes.SUSPENSOS; o id segue a data do complemento).

Uso: python coleta/aus-1/importar.py [temporada ...]   (ex.: 1977 2005/06)
"""
from __future__ import annotations

import csv
import datetime as dt
import html
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ozfootball  # noqa: E402
from campeoes import lista  # noqa: E402
from clubes_aus import CLUBES, clube  # noqa: E402
from explicacoes import (AJUSTE_MOTIVO, ARTILHEIRO_2A_LISTA, ARTILHEIROS, AWD, AWD_FONTE, CARTOES_CORRIGE, DATA_OGOL_FICA, FASE_SEM_TITULO,  # noqa: E402
                         JOGO_CORRIGE,
                         NOTA_DATAS, NOTA_MATRIZ, OZ_GOLS_COPIADOS, REBAIXADOS, RSSSF_CORRIGE, SAIDAS, TABELA_RSSSF,
                         DATA_INCERTA, SUSPENSOS, REBAIXADOS_PROVA)
from ler_rsssf import anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "aus-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Grupo do título": 1, "Semifinal de classificação": 2, "Eliminatória": 3, "Semifinal maior": 4,
              "Semifinal menor": 5, "Semifinais": 6, "Preliminar da Grand Final": 7, "Decisão da conferência": 8, "Final": 9}
# fase alcançada (D-02): maior = mais longe. No sistema de Page, quem perde a semifinal maior vai à preliminar e quem perde
# a menor sai ali; a decisão da conferência (1984, 1985, 1986) vem depois da preliminar
ALCANCE = {"Eliminatória": 1, "Semifinal de classificação": 1, "Semifinal menor": 2, "Semifinal maior": 2, "Semifinais": 3,
           "Preliminar da Grand Final": 3, "Decisão da conferência": 4, "Final": 5}
NOME_FASE = {"Eliminatória": "eliminatória", "Semifinal de classificação": "semifinal de classificação",
             "Semifinal menor": "semifinal menor", "Semifinal maior": "semifinal maior", "Semifinais": "semifinal",
             "Preliminar da Grand Final": "preliminar da Grand Final", "Decisão da conferência": "decisão da conferência"}
TEXTO_TEMPORADA = {
    "1977": "primeira edição da liga nacional; até 1983 o campeão é o primeiro da tabela",
    "1984": "duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta",
    "1985": "duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta",
    "1986": "duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta; a RSSSF não "
            "tem a página da temporada (tabela das tabelas finais, aushist.html)",
    "1989/90": "a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html)",
    "1990/91": "a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html)",
    "1995/96": "fase regular em três turnos: 33 rodadas e cada par se enfrentou 3 vezes, um dos dois com 2 jogos em casa "
               "(33 jogos por clube na tabela da RSSSF; as rodadas do ozfootball)",
    "2002/03": "depois da fase regular, os 6 primeiros jogaram um grupo em turno e returno (\"Championship Playoff\") e "
               "os 2 primeiros dele, a Grand Final",
    "2019/20": "temporada parada pela covid de março a julho de 2020 e terminada em agosto",
}
# pontos por vitória que a contagem não acha sozinha (AUS1-014 e AUS1-002), com a regra
PONTOS_VITORIA = {"1979": 2, "1994/95": 4}
REGRA_PONTOS = {
    "1979": "2 pontos por vitória e 1 por empate, e 1 ponto de bônus por vitória por 4 gols ou mais (ozfootball e Wikipédia "
            "en; o bônus está no ajuste de pontos)",
    "1994/95": "4 pontos por vitória; o empate ia para os pênaltis: 2 pontos para quem vencia e 1 para quem perdia (RSSSF "
               "aushist e aus95, Wikipédia en); os empates da tabela são os jogos decididos nos pênaltis",
}
# ozfootball (D-124): jogos da fase regular de 1984 a 1993/94 (e 1994/95 e 1995/96, pelas páginas de rodada: D-124
# estendida pelo Guilherme em 24/12/2026) e a fase final que a RSSSF não tem
OZ_JOGOS = {"1984", "1985", "1986", "1987", "1988", "1989", "1989/90", "1990/91", "1991/92", "1992/93", "1993/94", "1994/95",
            "1995/96"}
OZ_FINAIS = {"1986", "1989/90", "1990/91"}
# rodadas do ozfootball (datas e mandos dos jogos da RSSSF; AUS1-004, AUS1-031, AUS1-032)
OZ_RODADAS = {"1996/97", "1997/98", "1998/99", "1999/00", "2000/01", "2001/02", "2002/03", "2003/04"}   # 2002/03 e 2003/04: só os autores e o público (25/12/2026)
MANDO_OZ = {"1998/99", "1999/00", "2000/01", "2001/02"}   # temporadas em turno e returno em que o par repetido é erro de mando
AVISO_OZ = ("jogos da fase regular do ozfootball (arquivo de John Punshon e Greg Stock; D-124): a tabela refeita deles fecha "
            "com a da RSSSF")
# hora (AUS1-013): o ogol dá a hora de Brasília (America/Sao_Paulo, com o horário de verão de cada ano; 2.000 dos jogos de
# 2009/10 em diante batem em UTC com o transfermarkt). Vira a hora local da cidade do mandante
FUSO = {"Sydney": "Australia/Sydney", "Gosford": "Australia/Sydney", "Newcastle": "Australia/Sydney",
        "Wollongong": "Australia/Sydney", "Canberra": "Australia/Sydney", "Queanbeyan": "Australia/Sydney",
        "Melbourne": "Australia/Melbourne", "Morwell": "Australia/Melbourne", "Brisbane": "Australia/Brisbane",
        "Gold Coast": "Australia/Brisbane", "Townsville": "Australia/Brisbane", "Adelaide": "Australia/Adelaide",
        "Perth": "Australia/Perth", "Auckland": "Pacific/Auckland", "Wellington": "Pacific/Auckland"}
SP = ZoneInfo("America/Sao_Paulo")


def hora_local(j: dict, tp: str) -> str | None:
    """A hora do ogol na hora local do mandante; None quando não dá para confiar: antes de 2009/10 (o ogol e o transfermarkt
    não batem e o ogol de 2008/09 põe o dia seguinte), nos jogos fora de casa da covid (2020/21 e 2021/22, Wellington e
    Perth; 2019/20 depois de julho de 2020, todos em Sydney) e quando a data local não é a do jogo."""
    if j["fonte"] != "ogol" or not j.get("hora") or not j.get("data_ogol") or not j["data"] or int(tp[:4]) < 2009:
        return None
    cidade = CLUBES[j["mandante"]][0]
    if tp in ("2020/21", "2021/22") and j["mandante"] in ("Wellington Phoenix", "Perth Glory"):
        return None
    zona = "Australia/Sydney" if tp == "2019/20" and j["data"] >= "2020-07-01" else FUSO.get(cidade)
    if not zona:
        return None
    try:
        hh, mm = map(int, j["hora"].split(":"))
        u = dt.datetime.fromisoformat(j["data_ogol"]).replace(hour=hh, minute=mm, tzinfo=SP).astimezone(ZoneInfo(zona))
    except ValueError:
        return None
    return u.strftime("%H:%M") if u.date().isoformat() == j["data"] else None


TM = DADOS / "transfermarkt"
TM_TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Penalty": "penalti", "Own-goal": "contra", "Own goal": "contra"}


def dados_tm(tp: str, liga: list[dict], r: dict) -> None:
    """Autores dos gols e público das rodadas e da fase final do transfermarkt (baixar_tm.py; pendências de fonte de
    25/12/2026), de 2005/06 em diante. Os nomes do transfermarkt vão para os do pacote por votos (mesmo placar com até 1
    dia de diferença; vale com 3 votos ou mais). Cada jogo do pacote casa com o do transfermarkt do mesmo mandante e
    visitante com a data mais perto (até 1 dia). Os autores só entram quando o placar é o do pacote e os gols contam o
    placar passo a passo ("1:0", "1:1"...: o lado do gol vem do placar, também no gol contra) até o placar final; o
    público, quando o pacote não tem. A data, o mando e o placar do pacote não mudam: o transfermarkt só confere."""
    arq = TM / f"rodadas_{tp[:4]}.json"
    if "/" not in tp or not arq.exists():
        return
    tm = json.loads(arq.read_text(encoding="utf-8"))
    perto = lambda a, b: bool(a and b) and abs((date.fromisoformat(a) - date.fromisoformat(b)).days) <= 1
    votos = defaultdict(Counter)
    for t in tm:
        for j in liga:
            if (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and perto(t["data"], j["data"]):
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"{tp}: dois nomes do transfermarkt para o mesmo clube: {mapa}")
    pares = sorted(((abs((date.fromisoformat(t["data"]) - date.fromisoformat(j["data"])).days), a, b, j, t)
                    for a, j in enumerate(liga) for b, t in enumerate(tm)
                    if (mapa.get(t["m"]), mapa.get(t["v"])) == (j["mandante"], j["visitante"]) and perto(t["data"], j["data"])),
                   key=lambda x: x[:3])
    casado, usados = {}, set()
    for _, a, b, j, t in pares:
        if a not in casado and b not in usados:
            casado[a] = t
            usados.add(b)
    ok = dif = com = pub = 0
    hora_conf = Counter()
    for a, j in enumerate(liga):
        t = casado.get(a)
        if t is None or j.get("awd") or j.get("esp"):
            continue
        if (t["gm"], t["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt {t['gm']}-{t['gv']})")
            continue
        ok += 1
        zona = _zona(j, tp, j["data"])
        if zona and t.get("hora_de") and t["hora_de"] != "00:00":   # "00:00" = sem a hora (2005/06 a 2008/09)
            hh, mm = map(int, t["hora_de"].split(":"))
            loc = dt.datetime.fromisoformat(t["data"]).replace(hour=hh, minute=mm, tzinfo=DE).astimezone(ZoneInfo(zona))
            if loc.date().isoformat() == j["data"]:
                j["hora_tm"] = loc.strftime("%H:%M")   # só para conferir com a ESPN (dados_espn)
                if j.get("hora"):
                    hora_conf[_perto_h(j["hora"], j["hora_tm"])] += 1
        if j.get("publico") is None and t.get("publico"):
            j["publico"] = t["publico"]
            j["publico_tm"] = True
            pub += 1
        if j["gols"]:
            continue
        gols, antes = [], (0, 0)
        for l in (l for l in t["lances"] if l["placar"]):
            agora = tuple(l["placar"])
            lado = 0 if agora == (antes[0] + 1, antes[1]) else 1 if agora == (antes[0], antes[1] + 1) else None
            if lado is None or not l["jogador"] or l["tipo"] not in TM_TIPO:
                gols = None
                break
            mi, ac = l["minuto"] or None, l["acrescimo"]   # "0'" = minuto desconhecido
            if mi and mi > 90 and ac is None and j["fase"] == "Liga":
                mi, ac = 90, mi - 90
            gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": re.sub(r"\s+", " ", l["jogador"]).strip(" .,'"),
                         "minuto": mi, "acrescimo": ac, "tipo": TM_TIPO[l["tipo"]], "fonte": "transfermarkt"})
            antes = agora
        if gols is not None and antes == (j["gm"], j["gv"]) and gols:
            j["gols"] = gols
            j["gols_texto"] = ""   # o texto da RSSSF que não fechava com o placar sai: os autores agora estão nos gols
            com += 1
    r["conf"]["transfermarkt"] = (ok, dif)
    r["tm"] = (com, pub)
    if com or pub:
        r["obs"].append(f"transfermarkt (rodadas e fase final): autores dos gols em {com} jogo(s) e público em {pub} (só onde o "
                        "placar é o do pacote e os gols somam o placar, lado a lado)")
    if hora_conf:
        r["obs"].append(f"hora do ogol x transfermarkt: {hora_conf[True]} iguais (até 5 minutos), {hora_conf[False]} diferentes")


ESPN = DADOS / "espn"
UTC = ZoneInfo("UTC")
DE = ZoneInfo("Europe/Berlin")   # a hora do transfermarkt


def _zona(j: dict, tp: str, quando: str) -> str | None:
    """O fuso da cidade do mandante; None nos jogos fora de casa da covid (como hora_local)."""
    if tp in ("2020/21", "2021/22") and j["mandante"] in ("Wellington Phoenix", "Perth Glory"):
        return None
    if tp == "2019/20" and quando >= "2020-07-01":
        return "Australia/Sydney"
    return FUSO.get(CLUBES[j["mandante"]][0])


def _min_espn(s: str) -> tuple[int | None, int | None]:
    m = re.match(r"(\d+)'?(?:\+(\d+))?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def cartoes_sem_repeticao(cart: list[dict]) -> tuple[list[dict], int]:
    """RC5-313 (revisão de 26/12/2026): o feed da ESPN repete às vezes o mesmo lance 2 ou 3 vezes, às vezes com 1 minuto de
    diferença. Do mesmo jogador e cor, o cartão a até 1 minuto do que ficou antes é cópia; e no máximo 1 vermelho por jogador
    (fica o primeiro). O 2º amarelo do mesmo lance continua: quando o jogador fica com 1 amarelo e 1 vermelho a até 1 minuto
    um do outro e o feed tinha 2 amarelos nesse lance, os 2 amarelos ficam (é como a ESPN dá o 2º amarelo: amarelo e
    vermelho no mesmo minuto; o 1º amarelo no mesmo minuto também). Devolve (cartões, quantos saíram), na ordem do feed."""
    total = lambda c: (c["minuto"] or 0) + (c["acrescimo"] or 0)
    por = defaultdict(list)
    for i, c in enumerate(cart):
        por[(c["clube"], c["jogador"])].append(i)
    fica = set()
    for ixs in por.values():
        mantidos, copias = {}, defaultdict(list)   # cor -> [índices que ficam]; índice que ficou -> cópias dele
        for i in sorted(ixs, key=lambda i: (total(cart[i]), i)):
            cor = cart[i]["cor"]
            ult = mantidos.get(cor, [])
            if ult and (cor == "vermelho" or abs(total(cart[i]) - total(cart[ult[-1]])) <= 1):
                copias[ult[-1]].append(i)
                continue
            mantidos.setdefault(cor, []).append(i)
        am, ve = mantidos.get("amarelo", []), mantidos.get("vermelho", [])
        if len(am) == 1 and len(ve) == 1 and copias[am[0]] and abs(total(cart[am[0]]) - total(cart[ve[0]])) <= 1:
            am = am + copias[am[0]][:1]
        fica |= set(am) | set(ve)
    return [c for i, c in enumerate(cart) if i in fica], len(cart) - len(fica)


CARTOES_USADOS: set = set()


def cartoes_corrige(j: dict, cart: list[dict]) -> list[dict]:
    """RC5-346: os cartões da ESPN conferidos numa 2ª fonte (explicacoes.CARTOES_CORRIGE); a nota vai na observação."""
    for k, ((acao, mi, ac), motivo) in CARTOES_CORRIGE.items():
        if k[:3] != (j["data"], j["mandante"], j["visitante"]):
            continue
        dele = [c for c in cart if c["jogador"] == k[3]]
        if not dele:
            raise SystemExit(f"{k}: nenhum cartão do jogador na ESPN (CARTOES_CORRIGE)")
        if acao == "tira":
            fora = [c for c in dele if c["cor"] == "amarelo" and c["minuto"] == mi]
            if len(fora) != 1:
                raise SystemExit(f"{k}: o amarelo aos {mi} não está na ESPN (CARTOES_CORRIGE)")
            cart = [c for c in cart if c is not fora[0]]
        elif acao == "vermelho":
            if any(c["cor"] == "vermelho" for c in dele):
                raise SystemExit(f"{k}: a ESPN já dá o vermelho (CARTOES_CORRIGE)")
            cart.insert(cart.index(dele[-1]) + 1, dict(dele[-1], minuto=mi, acrescimo=ac, cor="vermelho",
                                                       fonte="transfermarkt"))
        else:
            cart.insert(cart.index(dele[0]), dict(dele[0], minuto=None, acrescimo=None, cor="amarelo",
                                                  fonte="sfcstatistics.com"))
        nota = f"cartões: {motivo}"
        if nota not in j["obs"]:
            j["obs"].append(nota)
        CARTOES_USADOS.add(k)
    return cart


def dados_espn(tp: str, liga: list[dict], r: dict) -> None:
    """Estádio, cartões, público e hora da ESPN (baixar_espn.py; pendências de fonte de 25/12/2026), de 2005/06 em
    diante. Os nomes da ESPN vão para os do pacote por votos (mesmo placar, a data local do jogo a até 1 dia da do
    pacote; vale com 3 votos ou mais); cada jogo casa com o do mesmo mandante e visitante com a data mais perto. Só no
    jogo com o placar do pacote: o estádio e os cartões (amarelos e vermelhos, com minuto e jogador); o público, quando o
    transfermarkt não deu; os autores, quando o transfermarkt não deu e os gols da ESPN somam o placar lado a lado (o gol
    contra já vem do lado de quem ganhou o gol). Hora: quando o pacote não tem hora (2005/06 a 2008/09, em que o ogol sozinho
    não basta, AUS1-013; a fase final; os jogos em que a data local do ogol não é a do jogo), a da ESPN (UTC, na hora local
    do mandante) tem de bater, a até 5 minutos, com a do ogol (de Brasília, na local) ou, sem ela, com a do transfermarkt (da
    Alemanha, na local); fica a hora marcada da outra fonte (a ESPN às vezes dá 19:32 para 19:30). A hora que já existe
    (do ogol) só é conferida. Os autores do transfermarkt também são conferidos
    com os da ESPN (gols de cada lado)."""
    arq = ESPN / f"aus1_{tp[:4]}.json"
    if "/" not in tp or not arq.exists():
        return
    es = []
    for e in json.loads(arq.read_text(encoding="utf-8")):
        if e["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL_AET", "STATUS_FINAL_PEN", "STATUS_FINAL") or \
                e["gols_mandante"] in (None, "") or e["gols_visitante"] in (None, ""):
            continue
        es.append(dict(e, gm=int(e["gols_mandante"]), gv=int(e["gols_visitante"]),
                       utc=dt.datetime.fromisoformat(e["data_hora"].replace("Z", "+00:00"))))
    perto = lambda e, j: bool(j["data"]) and abs((e["utc"].date() - date.fromisoformat(j["data"])).days) <= 1
    votos = defaultdict(Counter)
    for e in es:
        for j in liga:
            if (e["gm"], e["gv"]) == (j["gm"], j["gv"]) and perto(e, j):
                votos[e["mandante"]][j["mandante"]] += 1
                votos[e["visitante"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"{tp}: dois nomes da ESPN para o mesmo clube: {mapa}")
    pares = sorted(((abs((e["utc"].date() - date.fromisoformat(j["data"])).days), a, b, j, e)
                    for a, j in enumerate(liga) for b, e in enumerate(es)
                    if (mapa.get(e["mandante"]), mapa.get(e["visitante"])) == (j["mandante"], j["visitante"]) and perto(e, j)),
                   key=lambda x: x[:3])
    casado, usados = {}, set()
    for _, a, b, j, e in pares:
        if a not in casado and b not in usados:
            casado[a] = e
            usados.add(b)
    n = Counter()
    for a, j in enumerate(liga):
        e = casado.get(a)
        if e is None:
            continue
        if (e["gm"], e["gv"]) != (j["gm"], j["gv"]):
            n["dif"] += 1
            if not j.get("awd"):
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ESPN {e['gm']}-{e['gv']})")
            continue
        n["ok"] += 1
        lados = {"home": j["mandante"], "away": j["visitante"]}
        gols, cart = [], []
        for l in e["lances"]:
            if not l["jogadores"] or l["lado"] not in lados or not l["jogadores"][0]:
                continue
            mi, ac = _min_espn(l["minuto"])
            # RC5-314: a entidade HTML do feed ("D&apos;Apuzzo") e o traço no início ("- Fabio")
            nome = re.sub(r"^-\s*", "", re.sub(r"\s+", " ", html.unescape(l["jogadores"][0])).strip(" .,")).strip(" .,'")
            if l["gol"]:
                gols.append({"clube": lados[l["lado"]], "jogador": nome, "minuto": mi, "acrescimo": ac, "fonte": "ESPN",
                             "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal"})
            elif l["amarelo"] or l["vermelho"]:
                cart.append({"clube": lados[l["lado"]], "jogador": nome, "minuto": mi, "acrescimo": ac,
                             "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
        gm_e = sum(1 for g in gols if g["clube"] == j["mandante"])
        fecha = (gm_e, len(gols) - gm_e) == (j["gm"], j["gv"])
        if j["gols"] and fecha and any(g["fonte"] == "transfermarkt" for g in j["gols"]):
            n["autores_iguais" if sorted((g["clube"], g["tipo"] == "contra") for g in j["gols"])
              == sorted((g["clube"], g["tipo"] == "contra") for g in gols) else "autores_dif"] += 1
        if not j["gols"] and fecha and gols:
            j["gols"] = gols
            j["gols_texto"] = ""
            n["gols"] += 1
        cart, tirados = cartoes_sem_repeticao(cart)
        cart = cartoes_corrige(j, cart)
        if tirados:
            n["cartoes_repetidos"] += tirados
            n["jogos_repetidos"] += 1
        if cart:
            j["cartoes"] = cart
            n["cartoes"] += len(cart)
            n["jogos_cartoes"] += 1
        if e.get("estadio") and e["estadio"].strip().upper() in ("TBC", "TBA", "TBD"):   # RC5-314: "a definir"
            n["estadio_tbc"] += 1
        elif e.get("estadio"):
            j["estadio"] = e["estadio"]
            n["estadio"] += 1
        if j.get("publico") is None and e.get("publico"):
            j["publico"] = e["publico"]
            n["publico"] += 1
        zona = _zona(j, tp, j["data"])
        if zona:
            loc = e["utc"].astimezone(ZoneInfo(zona))
            h = loc.strftime("%H:%M") if loc.date().isoformat() == j["data"] and (loc.hour, loc.minute) != (0, 0) else None
            if h and j.get("hora"):
                n["hora_igual" if _perto_h(h, j["hora"]) else "hora_dif"] += 1
            elif h and not j.get("hora"):
                # a ESPN dá às vezes a hora em que o jogo começou de fato (19:32 para 19:30): vale a até 5 minutos, e fica a
                # hora marcada da outra fonte (o ogol; sem ele, o transfermarkt)
                og, tm = hora_ogol(j, zona), j.get("hora_tm")
                par = og if og and _perto_h(og, h) else tm if tm and _perto_h(tm, h) else None
                if par:
                    j["hora"] = par
                    n["hora_nova"] += 1
                else:
                    n["hora_sem_par"] += 1
    r["conf"]["ESPN"] = (n["ok"], n["dif"])
    r["espn"] = dict(n)
    partes = [f"estádio em {n['estadio']} jogo(s)" if n["estadio"] else "",
              f"{n['cartoes']} cartões em {n['jogos_cartoes']} jogo(s)" if n["cartoes"] else "",
              f"sem {n['cartoes_repetidos']} cartão(ões) repetido(s) do feed em {n['jogos_repetidos']} jogo(s) (o mesmo "
              "jogador, cor e minuto a até 1; RC5-313)" if n["cartoes_repetidos"] else "",
              f"estádio \"TBC\" (a definir) da ESPN deixado de lado em {n['estadio_tbc']} jogo(s)" if n["estadio_tbc"] else "",
              f"público em mais {n['publico']}" if n["publico"] else "", f"autores em mais {n['gols']}" if n["gols"] else "",
              f"hora em {n['hora_nova']} jogo(s) que não tinham" if n["hora_nova"] else ""]
    if any(partes):
        r["obs"].append("ESPN (só no jogo com o mesmo placar): " + ", ".join(p for p in partes if p))
    if n["hora_igual"] or n["hora_dif"]:
        r["obs"].append(f"hora do ogol x ESPN: {n['hora_igual']} iguais (até 5 minutos), {n['hora_dif']} diferentes (fica a do "
                        "ogol)")
    if n["autores_iguais"] or n["autores_dif"]:
        r["obs"].append(f"autores do transfermarkt x ESPN (gols de cada lado): {n['autores_iguais']} jogos iguais, "
                        f"{n['autores_dif']} diferentes")


def _perto_h(a: str, b: str) -> bool:
    """Duas horas "HH:MM" a até 5 minutos uma da outra."""
    ma, mb = (int(x[:2]) * 60 + int(x[3:]) for x in (a, b))
    return abs(ma - mb) <= 5


def hora_ogol(j: dict, zona: str) -> str | None:
    """A hora do ogol (de Brasília) na hora local, sem a trava de 2009/10 do hora_local (só para conferir com a ESPN)."""
    if j["fonte"] != "ogol" or not j.get("hora_ogol") or not j.get("data_ogol"):
        return None
    try:
        hh, mm = map(int, j["hora_ogol"].split(":"))
        u = dt.datetime.fromisoformat(j["data_ogol"]).replace(hour=hh, minute=mm, tzinfo=SP).astimezone(ZoneInfo(zona))
    except ValueError:
        return None
    return u.strftime("%H:%M") if u.date().isoformat() == j["data"] else None


def resultado(j: dict) -> tuple[int, int] | None:
    """(gols do mandante, do visitante) para a conta; o W.O. sem gols (wo_m/wo_v, D-15) conta 0-0 com a vitória."""
    if j.get("esp") in ("wo_m", "wo_v"):
        return (0, 0)
    return None if j["gm"] is None else (j["gm"], j["gv"])


def tabela(jogos: list[dict], pv: int, fases: tuple = ("Liga",)) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        r = resultado(j)
        if r is None or j["fase"] not in fases:
            continue
        esp = j.get("esp")
        for c, gp, gc, lado in ((j["mandante"], r[0], r[1], "m"), (j["visitante"], r[1], r[0], "v")):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            if esp in ("wo_m", "wo_v"):
                ganhou = esp == f"wo_{lado}"
                x["vitorias" if ganhou else "derrotas"] += 1
                x["pontos"] += pv if ganhou else 0
                continue
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None and x.get("pontos") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def pontos_esperados(x: dict, pv: int) -> int:
    """Os pontos da linha pela regra (1994/95: 2 e 1 nos empates decididos nos pênaltis)."""
    if x.get("empates_pen"):
        vp, dp = x["empates_pen"]
        return pv * x["v"] + 2 * vp + dp
    return pv * x["v"] + x["e"]


def vencedor(j: dict) -> str | None:
    if j.get("esp") in ("wo_m", "wo_v"):
        return j["mandante"] if j["esp"] == "wo_m" else j["visitante"]
    if j["gm"] != j["gv"]:
        return j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    if j["pm"] is not None and j["pm"] != j["pv"]:
        return j["mandante"] if j["pm"] > j["pv"] else j["visitante"]
    return None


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


def sem_dia(o: str) -> bool:
    """A nota da D-228 sem o dia (o jogo fica sem data); com "; dia do ..." / "; dia pelo ..." o dia de outra fonte fica
    (D-245, 26/12/2026)."""
    return o.startswith("data entre ") and "; dia " not in o


def casar_oz(a: list[dict], b: list[dict]) -> dict[int, tuple[dict, bool]]:
    """id(jogo de a) -> (jogo de b, invertido): o jogo do ozfootball do mesmo par (em qualquer mando) e com o mesmo placar
    (o invertido com o placar invertido), com a data mais perto; o do mesmo mando primeiro."""
    por_par = defaultdict(list)
    for x in b:
        por_par[frozenset((x["mandante"], x["visitante"]))].append(x)

    def dist(j, x):
        return abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 500

    pares = []
    for k, j in enumerate(a):
        if j["gm"] is None:
            continue
        for i, x in enumerate(por_par.get(frozenset((j["mandante"], j["visitante"])), [])):
            mesmo = (x["mandante"], x["gm"], x["gv"]) == (j["mandante"], j["gm"], j["gv"])
            inv = (x["mandante"], x["gm"], x["gv"]) == (j["visitante"], j["gv"], j["gm"])
            if mesmo or inv:
                pares.append((dist(j, x) + (0 if mesmo else 1000), k, i, j, x, inv and not mesmo))
    pares.sort(key=lambda t: t[:3])
    saida, usados = {}, set()
    for _, _, _, j, x, inv in pares:
        if id(j) not in saida and id(x) not in usados:
            saida[id(j)] = (x, inv)
            usados.add(id(x))
    return saida


def tabela_da_wiki(tp: str) -> list[dict]:
    """A tabela da Wikipédia no formato das linhas da RSSSF (1997, quando a RSSSF não tem a página)."""
    return [{"pos": x["pos"], "nome": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "v": x["v"], "e": x["e"],
             "d": x["d"], "gp": x["gp"], "gc": x["gc"], "pontos": 3 * x["v"] + x["e"] + x["ajuste"], "obs": "",
             "secao": "tabela da Wikipédia"} for x in F.wiki_tabela(tp)]


def gols_oz(j: dict) -> list[dict]:
    """Os autores do jogo do ozfootball, quando a lista da página fecha com o placar."""
    a, b = ozfootball.gols(j.get("gols_m") or ""), ozfootball.gols(j.get("gols_v") or "")
    if a is None or b is None or j["gm"] is None or (len(a), len(b)) != (j["gm"], j["gv"]) or not (a or b):
        return []
    # RC5-312: a linha de gols repetida do adversário (o mesmo jogador e minuto nos dois lados); o lado copiado fica sem
    # autor e sem minuto (explicacoes.OZ_GOLS_COPIADOS diz qual é, pela escalação da página)
    dois = {(n, mi) for n, mi, _ in a} & {(n, mi) for n, mi, _ in b}
    copiado = None
    if dois:
        c = next((v for k, v in OZ_GOLS_COPIADOS.items() if k[1:] == (j.get("data"), j["mandante"], j["visitante"])), None)
        if c is None:
            raise SystemExit(f"{j.get('data')} {j['mandante']} x {j['visitante']}: o mesmo autor e minuto nos dois lados no "
                             f"ozfootball ({sorted(dois)}); diga em explicacoes.OZ_GOLS_COPIADOS qual lado é a cópia")
        copiado = c[0]
        nota = (f"o ozfootball repete a linha de gols do adversário no {copiado} ("
                + ", ".join(f"{n} {mi}" for n, mi in sorted(dois, key=lambda x: x[1] or 0))
                + f"): no {copiado} fica(m) sem autor e sem minuto ({c[1]})")
        if nota not in j["obs"]:
            j["obs"].append(nota)
    gols = []
    for clube_, lista_ in ((j["mandante"], a), (j["visitante"], b)):
        for nome, mi, tipo in lista_:
            if clube_ == copiado and (nome, mi) in dois:
                gols.append({"clube": clube_, "jogador": "", "minuto": None, "acrescimo": None, "tipo": "normal",
                             "fonte": "ozfootball"})
                continue
            if mi == 0:   # RC5-314: "McFadden 0" (199394, Wollongong 3-1 Heidelberg): o minuto 0 não existe; fica vazio
                nota = f"o ozfootball dá o minuto 0 no gol de {nome}: fica sem minuto"
                if nota not in j["obs"]:
                    j["obs"].append(nota)
                mi = None
            gols.append({"clube": clube_, "jogador": nome, "minuto": min(mi, 90) if mi is not None and j["fase"] == "Liga"
                         else (mi if mi is None or mi <= 120 else 120), "acrescimo": (mi - 90) if mi and mi > 90 and j["fase"] == "Liga"
                         else None, "tipo": tipo, "fonte": "ozfootball"})
    return gols


def fecha_oz(js: list[dict], tab0: dict, pv: int, r: dict) -> list[str]:
    """Confere os jogos da fase regular do ozfootball com a tabela da RSSSF. Onde a lista de gols da própria página dá outro
    placar e, com ele, a tabela fica mais perto da RSSSF, fica o placar da lista (várias passadas). Devolve as linhas que
    não fecham (vazio = fecha)."""
    def erros() -> int:
        calc = tabela(js, pv)
        return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                   for k, q in (("jogos", "jogos"), ("vitorias", "v"), ("empates", "e"), ("derrotas", "d"), ("gols_pro", "gp"),
                                ("gols_contra", "gc")))
    base = erros()
    trocou = True
    while trocou and base:
        trocou = False
        for j in js:
            if j.get("awd") or j.get("esp"):
                continue
            a, b = ozfootball.gols(j.get("gols_m") or ""), ozfootball.gols(j.get("gols_v") or "")
            if a is None or b is None or (len(a), len(b)) == (j["gm"], j["gv"]):
                continue
            antes = (j["gm"], j["gv"])
            j["gm"], j["gv"] = len(a), len(b)
            novo = erros()
            if novo < base:
                base, trocou = novo, True
                j["obs"].append(f"placar da lista de gols da página do ozfootball ({j['gm']}-{j['gv']}; o placar escrito é "
                                f"{antes[0]}-{antes[1]}): com ele a tabela da RSSSF fecha")
                r["obs_oz"].append(f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({j['data']}): placar da lista de gols "
                                   f"da página (o ozfootball escreve {antes[0]}-{antes[1]})")
            else:
                j["gm"], j["gv"] = antes
    calc = tabela(js, pv)
    resto = []
    for c, x in tab0.items():
        cc = calc.get(c, {})
        pub = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
        cal = tuple(cc.get(k, 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra"))
        if pub != cal:
            resto.append(f"{c} {pub[0]} {pub[1]}-{pub[2]}-{pub[3]} {pub[4]}-{pub[5]} na RSSSF, {cal[0]} {cal[1]}-{cal[2]}-{cal[3]} "
                         f"{cal[4]}-{cal[5]} nos jogos")
    # 1994/95: os empates decididos nos pênaltis (vitórias e derrotas) também têm de fechar com os da RSSSF
    pen = defaultdict(lambda: [0, 0])
    for j in js:
        if j["pm"] is not None and j["pm"] != j["pv"]:
            pen[j["mandante"] if j["pm"] > j["pv"] else j["visitante"]][0] += 1
            pen[j["visitante"] if j["pm"] > j["pv"] else j["mandante"]][1] += 1
    for c, x in tab0.items():
        if x.get("empates_pen") and tuple(x["empates_pen"]) != tuple(pen[c]):
            resto.append(f"{c} {x['empates_pen'][0]}-{x['empates_pen'][1]} nos pênaltis na RSSSF, {pen[c][0]}-{pen[c][1]} nos jogos")
    return resto


def rodadas_oz(tp: str, jogos: list[dict], r: dict) -> None:
    """Datas e mandos dos jogos da RSSSF pelas rodadas do ozfootball (D-124): a data onde a RSSSF não tem (AUS1-004); o dia
    do jogo no cabeçalho de vários dias ("[Oct 14,15]", AUS1-032); o mando invertido do par que a RSSSF dá com o mesmo
    mandante nos dois turnos (AUS1-031)."""
    oz = []
    for o in ozfootball.rodadas(tp):
        oz.append(dict(o, mandante=F._c(o["mandante"], tp), visitante=F._c(o["visitante"], tp)))
    rs = [j for j in jogos if j["fonte"] == "RSSSF"]
    idx = casar_oz(rs, oz)
    datas = dias = sem_casar = 0
    for j in rs:
        x, inv = idx.get(id(j), (None, False))
        if j.get("dias"):
            d1, d2 = j["dias"][0], j["dias"][-1]
            if x and x["data"] in j["dias"]:
                # D-245 (26/12/2026): o dia do ozfootball dentro do intervalo fica, com a nota do intervalo. Os casos novos
                # do parecer de 26/12 (o jogo dado e o cabeçalho que atravessa o mês) ficam na ordem do 1º dia, para os
                # ids de 25/12 não mudarem
                if j.get("awd") or d1[5:7] != d2[5:7]:
                    j["data_ordem"] = j["data"]
                j["obs"].append(f"data entre {ozfootball.entre(d1, d2)} (a página dá só o intervalo; dia do ozfootball)")
                j["data"] = x["data"]
                dias += 1
            else:   # D-228 (25/12/2026): sem data no pacote; o 1º dia fica só por dentro (ordem e casamentos)
                j["obs"].append(f"data entre {ozfootball.entre(d1, d2)} (a página dá só o intervalo"
                                + (f"; o ozfootball dá {x['data'][8:]}/{x['data'][5:7]}/{x['data'][:4]}, fora desses dias" if x else "")
                                + ")")
                sem_casar += 1
        elif not j["data"] and x:
            j["data"] = x["data"]
            j["obs"].append("data do ozfootball (a RSSSF não tem)")
            datas += 1
    if datas:
        r["obs"].append(f"{datas} data(s) do ozfootball, que a RSSSF não tem (D-124)")
    if dias:
        r["obs"].append(f"{dias} jogo(s) com o dia do ozfootball dentro da rodada de vários dias da RSSSF")
    if sem_casar:
        r["obs"].append(f"{sem_casar} jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na "
                        "observação (sem o dia no ozfootball; D-228)")
    if tp not in MANDO_OZ:
        return
    inv_n = 0
    for j in rs:
        x, inv = idx.get(id(j), (None, False))
        if not inv or j["fase"] != "Liga" or j.get("awd"):
            continue
        n_ida = sum(1 for y in rs if y["fase"] == "Liga" and (y["mandante"], y["visitante"]) == (j["mandante"], j["visitante"]))
        n_volta = sum(1 for y in rs if y["fase"] == "Liga" and (y["mandante"], y["visitante"]) == (j["visitante"], j["mandante"]))
        if n_ida > n_volta + 1:   # o par com o mesmo mandante nos dois turnos (ou 3 de 4): o ozfootball dá o outro mando
            j["obs"].append(f"mando do ozfootball ({j['visitante']} {j['gv']}-{j['gm']} {j['mandante']}): a RSSSF dá o mesmo "
                            "mandante nos dois jogos do par")
            j.update(mandante=j["visitante"], visitante=j["mandante"], gm=j["gv"], gv=j["gm"], corrigido=True)
            inv_n += 1
        else:
            j["obs"].append(f"divergência: o ozfootball dá o outro mando ({j['visitante']} {j['gv']}-{j['gm']} {j['mandante']})")
    if inv_n:
        r["obs"].append(f"{inv_n} mando(s) invertido(s) pelo ozfootball (o par tinha o mesmo mandante nos dois turnos)")


def gols_rodadas_oz(tp: str, jogos: list[dict], r: dict) -> None:
    """Autores dos jogos da RSSSF pelas rodadas e pela fase final do ozfootball (1996/97 a 2003/04; pendências de fonte de
    25/12/2026): o jogo do ozfootball do mesmo par e placar (casar_oz, depois dos mandos corrigidos), quando a lista de
    gols de cada lado soma o placar. A linha de autores da RSSSF, quando fecha, fica na frente (o laço dos autores, em
    edicao)."""
    oz = [dict(o, mandante=F._c(o["mandante"], tp), visitante=F._c(o["visitante"], tp)) for o in ozfootball.rodadas(tp)]
    rs = [j for j in jogos if j["fonte"] == "RSSSF" and not j.get("awd")]
    n = pub = 0
    idx = casar_oz(rs, oz)
    for j in rs:
        x, _ = idx.get(id(j), (None, False))
        if x and j.get("publico") is None and x.get("publico"):   # o público ("Crowd") da mesma página
            j["publico"] = x["publico"]
            pub += 1
        if not x or j["gols"] or not (x["gols_m"] or x["gols_v"]):
            continue
        mesmo = x["mandante"] == j["mandante"]
        g = gols_oz(dict(j, gols_m=x["gols_m"] if mesmo else x["gols_v"], gols_v=x["gols_v"] if mesmo else x["gols_m"]))
        if g:
            j["gols"] = g
            n += 1
    if n:
        r["obs"].append(f"autores do ozfootball (páginas das rodadas e da fase final) em {n} jogo(s), onde a lista de gols de "
                        "cada lado soma o placar")
    if pub:
        r["obs"].append(f"público do ozfootball (páginas das rodadas) em {pub} jogo(s) que a RSSSF não tem")


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": None, "esperados": None, "formato": "", "n": 0,
         "obs_oz": []}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in REGRA_PONTOS:
        r["obs"].append(REGRA_PONTOS[tp])
    if tp in FASE_SEM_TITULO:
        r["obs"].append(FASE_SEM_TITULO[tp])
    if tp in NOTA_DATAS:
        r["obs"].append(NOTA_DATAS[tp])
    if tp in NOTA_MATRIZ:
        r["obs"].append(NOTA_MATRIZ[tp])
    tabs = F.rsssf_tabelas(tp)
    tab = [x for t in tabs for x in t] if tp in F.CONFERENCIAS else (tabs[0] if tabs else [])
    if not tab or all(x.get("v") is None for x in tab):
        w = tabela_da_wiki(tp)
        if w and len(w) >= len(tab):
            tab, r["fonte_tabela"] = w, "Wikipédia"
            r["obs"].append("tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)")
    r["n"] = len(tab)
    pv = PONTOS_VITORIA.get(tp) or pontos_vitoria(tab)
    r["pv"] = pv
    rj = F.rsssf_jogos(tp)
    for j in rj:   # correções com prova nos jogos da RSSSF (explicacoes.RSSSF_CORRIGE)
        c = RSSSF_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            if "data" in c:   # a ordem (e o id) segue a da RSSSF (AUS1-004: o jogo sem data vinha antes)
                j["data_ordem"] = j["data"] or ""
            j.update({k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}, corrigido=True)
            j["obs"].append("corrigido: " + c["motivo"])
        if (tp, j["data"], j["mandante"], j["visitante"]) in DATA_INCERTA:   # D-246: o dia com "?" na página
            dz = DATA_INCERTA[(tp, j["data"], j["mandante"], j["visitante"])]
            nota = f"data incerta (a página: {j['data'][8:]}/{j['data'][5:7]}?"
            if dz and dz != j["data"]:
                nota += f"; dia do ozfootball, {dz[8:]}/{dz[5:7]}/{dz[:4]})"
                j.update(data_ordem=j["data"], data=dz)
            else:
                nota += "; o ozfootball confirma o dia)" if dz else ")"
            j["obs"].append(nota)
    pt = [j for j in rj if j["fase"] == "Grupo do título"]
    if 0 < len(pt) <= 2:   # 1984 e 1985: o "Championship Playoff" é a final nacional, em ida e volta
        for j in pt:
            j["fase"] = "Final"
    extra = [j for j in rj if j["fase"] != "Liga"]
    rj = [j for j in rj if j["fase"] == "Liga"]
    og = F.ogol(tp)
    for j in og:
        j["data_ogol"] = j["data"]
    # correções com prova (explicacoes.py), antes de casar o ogol com a RSSSF (o mando trocado não casaria)
    for j in og:
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            r["obs"].append(f"{j['mandante']} x {j['visitante']} ({j['data']}): " + ("corrigido: " if muda else "divergência: ")
                            + c["motivo"])
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
    if tab and all(x["jogos"] for x in tab):
        r["esperados"] = sum(x["jogos"] for x in tab) // 2
    esperados = r["esperados"]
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
    elif rj or extra:
        liga, r["fonte_jogos"] = list(rj), "RSSSF"
    else:
        liga = []
    for o in F.ogol_sem_placar(tp):   # "DA" (decisão administrativa) com o placar dado conhecido: entra como awd
        d = AWD.get((tp, o["mandante"], o["visitante"]))
        if d and o["resultado"] == "DA" and not any((j["mandante"], j["visitante"]) == (o["mandante"], o["visitante"])
                                                    and j["fonte"] == "RSSSF" for j in liga):
            liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                rodada=o.get("rodada"), awd=True, campo=d.get("campo"), obs=[d["motivo"]]))
            r["obs"].append(f"{o['mandante']} {d['gm']}-{d['gv']} {o['visitante']} ({o['data']}), decidido fora de campo: "
                            + d["motivo"])
    # jogo do ogol (ou da RSSSF, sem a nota) com o placar de campo de um jogo decidido fora de campo (explicacoes.AWD)
    for j in liga:
        if j["fonte"] not in ("ogol", "RSSSF"):
            continue
        d = AWD.get((tp, j["mandante"], j["visitante"]))
        if d and not j["awd"] and not d.get("esp"):
            if (j["gm"], j["gv"]) != (d["gm"], d["gv"]) and not d.get("campo"):
                d = dict(d, campo=(j["gm"], j["gv"]))
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
            r["obs"].append(f"{j['mandante']} {d['gm']}-{d['gv']} {j['visitante']}, decidido fora de campo: {d['motivo']}")
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    for x in (x for x in rj if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])), None)
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    for j in liga:   # a prova de fora da RSSSF do jogo dado (AUS1-029)
        if j.get("awd") and (tp, j["mandante"], j["visitante"]) in AWD_FONTE:
            j["obs"].append("confirmado: " + AWD_FONTE[(tp, j["mandante"], j["visitante"])])
    tab0 = {x["clube"]: x for x in tab if x.get("v") is not None and x.get("gp") is not None}
    # ozfootball (D-124): a fase regular de 1984 a 1993/94 (e 1994/95 e 1995/96, estendida pelo Guilherme em 24/12/2026),
    # só se a tabela refeita fecha com a da RSSSF
    oz_final = []
    if tp in OZ_JOGOS:
        oz = F.oz_jogos(tp)
        for j in oz:
            d = AWD.get((tp, j["mandante"], j["visitante"]))
            if d and j["fase"] == "Liga":
                if d.get("esp"):
                    j.update(esp=d["esp"], gm=None, gv=None, campo=d.get("campo"))
                else:
                    j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"))
                j["obs"].append(d["motivo"])
        oz_liga = [j for j in oz if j["fase"] == "Liga"]
        oz_final = [j for j in oz if j["fase"] not in ("Liga", "?")]
        resto = fecha_oz(oz_liga, tab0, pv, r) if tab0 and pv and len(tab0) == len(tab) else ["sem a tabela completa da RSSSF"]
        if not resto:
            rs = [j for j in liga if j["fonte"] == "RSSSF" and j["fase"] == "Liga"]
            if rs:   # 1987: os 30 jogos da RSSSF conferem os do ozfootball
                ix = casar(rs, oz_liga)
                ok = sum(1 for j in rs if ix.get(id(j)) and resultado(ix[id(j)]) == resultado(j))
                r["conf"]["RSSSF"] = (ok, len(rs) - ok)
                for j in rs:
                    x = ix.get(id(j))
                    if x and resultado(x) != resultado(j):
                        r["difs"].append(f"{x['data']} {x['mandante']} x {x['visitante']}: ozfootball {x['gm']}-{x['gv']}, "
                                         f"RSSSF {j['gm']}-{j['gv']}")
            liga, r["fonte_jogos"] = oz_liga, "ozfootball"
            r["obs"].append(AVISO_OZ + (f"; {len(r['obs_oz'])} placar(es) pela lista de gols da página: "
                                        + "; ".join(r["obs_oz"]) if r["obs_oz"] else ""))
            for j in liga:
                j["gols"] = gols_oz(j)
            n1 = sum(1 for j in liga if any(sem_dia(o) for o in j["obs"]))
            if n1:   # 1994/95: a página da rodada só dá os dias da rodada
                r["obs"].append(f"{n1} jogo(s) da rodada de vários dias do ozfootball ficam sem data, com o intervalo na "
                                "observação (a página não dá o dia do jogo; D-228)")
            if tp in OZ_FINAIS and not extra:
                for j in oz_final:
                    j["gols"] = gols_oz(j)
                extra = oz_final
                r["obs"].append("fase final do ozfootball (a RSSSF não tem os jogos)")
        else:
            r["obs"].append(f"o ozfootball tem os {len(oz_liga)} jogos da fase regular, mas a tabela refeita deles não fecha com a "
                            f"da RSSSF ({'; '.join(resto[:4])}{'...' if len(resto) > 4 else ''}): ficam de fora (D-124)")
            r["oz_fora"] = resto
        # datas e mandos da fase final da RSSSF pelo ozfootball (AUS1-004 e AUS1-020)
        if extra and oz_final and extra is not oz_final:
            ix = casar_oz(extra, oz_final)
            for j in extra:
                x, inv = ix.get(id(j), (None, False))
                if not x:
                    continue
                if not j["data"]:
                    j["data"] = x["data"]
                    j["obs"].append("data do ozfootball (a RSSSF não tem)")
                if inv:
                    j["obs"].append(f"divergência: o ozfootball dá o outro mando ({x['mandante']} {x['gm']}-{x['gv']} "
                                    f"{x['visitante']}, {x['data']}); fica o da RSSSF, sem 3ª fonte")
        if r["fonte_jogos"] == "RSSSF":   # 1987, sem o ozfootball: as datas dos 30 jogos da RSSSF
            ix = casar_oz([j for j in liga if not j["data"]], oz_liga)
            for j in liga:
                x, _ = ix.get(id(j), (None, False))
                if x and not j["data"]:
                    j["data"] = x["data"]
                    j["obs"].append("data do ozfootball (a RSSSF não tem)")
    if tp in OZ_RODADAS:
        rodadas_oz(tp, liga + extra, r)
        gols_rodadas_oz(tp, liga + extra, r)
    # onde o ogol discorda da RSSSF ou da matriz de resultados da Wikipédia, fica o placar que fecha a tabela da RSSSF
    # (2011 e 2012 não têm os jogos na RSSSF: a Wikipédia é a segunda fonte)
    idx = casar(liga, rj)
    wr = F.wiki_resultados(tp)
    if r["fonte_jogos"] == "ogol" and (rj or wr) and tab0 and pv:
        def erros() -> int:
            calc = tabela(liga, pv)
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
    # de 03/12/2026, IRN1-002 e UAE1-006) ou quando a do ogol cai fora da temporada. Não troca: a data corrigida com prova,
    # a que o transfermarkt confirma (DATA_OGOL_FICA, AUS1-011) e a da rodada de vários dias da RSSSF (AUS1-032)
    if r["fonte_jogos"] == "ogol":
        ini, fim = anos(tp)
        trocadas = 0
        for j in liga:
            x = idx.get(id(j))
            if j["fonte"] != "ogol" or not j["data"] or not x or not x["data"] or j.get("corrigido") or len(x.get("dias") or []) > 1:
                continue
            fica = DATA_OGOL_FICA.get((tp, j["data"], j["mandante"], j["visitante"]))
            if fica:
                if x["data"] != j["data"]:
                    j["obs"].append(f"data do ogol, que o transfermarkt confirma ({fica})")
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
            if j["fonte"] != "ogol" or not x or not x["data"] or x["data"] == j["data"] or j.get("corrigido"):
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
    if wr and liga:
        ok = dif = 0
        for j in liga:
            w = wr.get((j["mandante"], j["visitante"]))
            if w is None or j.get("awd") or j.get("esp"):
                continue
            if w == (j["gm"], j["gv"]):
                ok += 1
            else:
                dif += 1
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (Wikipédia {w[0]}-{w[1]})")
        r["conf"]["Wikipédia"] = (ok, dif)
    # hora local (AUS1-013)
    n_hora = 0
    for j in liga:
        if j["fonte"] == "ogol" and j.get("hora"):
            j["hora_ogol"] = j["hora"]   # a de Brasília, para conferir com a ESPN (dados_espn)
            h = hora_local(j, tp)
            j["hora"] = h
            n_hora += 1 if h else 0
    if any(j["fonte"] == "ogol" for j in liga) and int(tp[:4]) >= 2005:
        r["obs"].append("hora: a local da cidade do mandante (o ogol dá a de Brasília); a do ogol sozinha não vale antes de 2009/10, "
                        "nos jogos fora de casa da covid e quando a data local não é a do jogo" +
                        (f" ({n_hora} jogos com a hora do ogol)" if n_hora else "") + "; a ESPN completa onde pode (dados_espn)")
    liga += extra
    # autores (RSSSF)
    for j in liga:
        if j["fonte"] == "RSSSF" and j["autores"] and j["gm"] is not None:
            gols_r, txt = autores(j)
            if gols_r:   # a linha da RSSSF que fecha fica na frente dos autores do ozfootball (gols_rodadas_oz)
                j["gols"] = gols_r
            elif txt and not j["gols"]:
                j["gols_texto"] = txt
    # autores e público do transfermarkt (2005/06 em diante; pendências de fonte de 25/12/2026)
    dados_tm(tp, liga, r)
    dados_espn(tp, liga, r)
    # conferência da tabela (com os jogos todos)
    n_liga = sum(1 for j in liga if j["fase"] == "Liga")
    if tab0 and pv and esperados and n_liga >= esperados:
        calc = tabela(liga, pv)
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
            if w and w["jogos"] == x["jogos"] and (w["v"], w["e"], w["d"], w["gp"], w["gc"]) != (x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {c}: {x['jogos']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']} x "
                                 f"{w['jogos']} {w['v']}-{w['e']}-{w['d']} {w['gp']}-{w['gc']}")
    if tp in SAIDAS:
        r["obs"].append(SAIDAS[tp])
    r["clf"], r["pub"] = classificacao(tp, of, tab, liga, pv, r)
    r["n"] = max(r["n"], len(r["clf"]))   # 2000/01: o Carlton, fora da tabela publicada, também jogou (AUS1-009)
    r["jogos"] = liga
    r["fases"] = fases(liga, bool(tab or liga), tp)
    r["formato"] = formato(tp, r)
    return r


def autores(j: dict) -> tuple[list[dict], str]:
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


def grupo_titulo(tp: str) -> list[dict]:
    """2002/03: a tabela publicada do "Championship Playoff" (RSSSF aus03, com o bônus da fase regular entre colchetes)."""
    vistos, saida = set(), []
    for x in F.ler_rsssf.pagina(tp)["tabelas"]:
        if not x["fora"] and re.match(r"(?i)^championship playoff", x["bloco"]) and x["pos"] not in vistos:
            vistos.add(x["pos"])
            saida.append(dict(x, clube=F._c(x["nome"], tp)))
    return saida


def classificacao(tp: str, of: dict, tab: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    fonte_pub = (lambda x: f"RSSSF ({F.ler_rsssf.ARQUIVO.get(tp, 'aushist.html')[:-5]}: {x['secao'][:40]})") if r["fonte_tabela"] == "RSSSF" \
        else (lambda x: "Wikipédia (artigo da temporada)")
    pub = [{"fase": "Liga", "grupo": x.get("conferencia", ""), "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": fonte_pub(x)} for x in tab]
    gt = grupo_titulo(tp) if tp == "2002/03" else []
    pub += [{"fase": "Grupo do título", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
             "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": "RSSSF (aus03: Championship Playoff, com o bônus da fase "
                                                                      "regular)"} for x in gt]
    obs_linha = defaultdict(list)
    finais = [j for j in liga if j["fase"] not in ("Liga", "Grupo do título")]
    final = next((j for j in liga if j["fase"] == "Final"), None)
    if not vice and final:   # a NSL não tem o vice na lista: o perdedor da Grand Final (a ida e a volta em 1984 e 1985)
        cl = {c for j in liga if j["fase"] == "Final" for c in (j["mandante"], j["visitante"])}
        vice = next((c for c in cl if c != camp), None)
    # a melhor campanha da fase regular (Premier): o 1º da tabela (de cada conferência), também sem os jogos da final
    # (AUS1-015)
    if int(tp[:4]) >= 1984 and tp != "1987" and tab:
        if tp in F.CONFERENCIAS:
            prem = [(x.get("conferencia", ""), x["clube"]) for x in tab if x["pos"] == 1]
            if any(c != camp for _, c in prem):
                r["obs"].append("melhor campanha da fase regular (Premier): " + " e ".join(
                    f"{c} ({g.replace('Conferência ', 'conferência ').lower()})" for g, c in prem) + "; o campeão é o vencedor da "
                    "Grand Final")
        else:
            premier = min(tab, key=lambda x: x["pos"])["clube"]
            if premier != camp:
                r["obs"].append(f"melhor campanha da fase regular (Premier): {premier}; o campeão é o vencedor da Grand Final")
    if not vice and not final and int(tp[:4]) <= 1983 and len(tab) > 1:   # até 1983, sem fase final: o 2º da tabela
        vice = next((x["clube"] for x in sorted(tab, key=lambda x: x["pos"]) if x["clube"] != camp), None)
    r["vice"] = vice
    # números (D-02): a linha da tabela da fase regular + os jogos da fase final (e do grupo do título)
    extra = tabela(liga, pv or 3, fases=tuple(f for f in ORDEM_FASE if f != "Liga"))
    alc = defaultdict(int)
    elim = {}
    for j in finais:
        for c in (j["mandante"], j["visitante"]):
            a = ALCANCE.get(j["fase"], 1)
            if a >= alc[c]:
                alc[c], elim[c] = a, j["fase"]
    linhas = []
    for x in tab:
        e = extra.get(x["clube"], {})
        n = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
             "gols_contra": x["gc"], "pontos": x["pontos"]}
        if e:
            for k in n:
                if n[k] is not None:
                    n[k] += e[k]
            if n["pontos"] is not None and x["pontos"] is not None:
                n["pontos"] = x["pontos"] + e["pontos"]
        linhas.append((x, n))
    # quem jogou e não está na tabela publicada (2000/01: o Carlton): no fim, pelos jogos (regra comum do RSA1-006; AUS1-009)
    na_tab = {x["clube"] for x in tab}
    fora_tab = sorted({c for j in liga if j["fase"] == "Liga" for c in (j["mandante"], j["visitante"])} - na_tab)
    calc = tabela(liga, pv or 3)
    ordem_gt = {x["clube"]: x["pos"] for x in gt}
    if camp or vice or finais or gt:
        tam = Counter(x.get("conferencia", "") for x in tab)
        ppj = len(set(tam.values())) > 1   # conferências de tamanhos diferentes (D-247)
        # quantas rodadas da fase final cada clube jogou: na mesma rodada, quem foi dispensado de uma (o isento, A-League:
        # os 2 primeiros direto na semifinal) jogou menos rodadas que os outros (D-268, D-295). A semifinal maior e a
        # menor do sistema de Page são a mesma rodada (os 2 ramos da chave): não é isenção
        fases_de = defaultdict(set)
        for j in finais:
            for c in (j["mandante"], j["visitante"]):
                fases_de[c].add(j["fase"])
        isento = {a for a in set(alc.values())
                  if len({len(fases_de[c]) for c in alc if alc[c] == a and c not in (camp, vice)}) > 1}

        def chave(t):
            x, n = t
            c = x["clube"]
            if not alc.get(c) and tp not in F.CONFERENCIAS:   # fora da fase final: a ordem da tabela publicada
                return (c != camp, c != vice, ordem_gt.get(c, 99), 0, 0, 0, 0, x["pos"])
            if alc.get(c) in isento:
                # com isento na rodada (D-268, D-295): os pontos da fase regular, que todos jogaram; tabela única: o
                # desempate oficial é a posição dela
                pts, jg = x["pontos"] or 0, x["jogos"] or 1
                sg, gp = (x["gp"] or 0) - (x["gc"] or 0), x["gp"] or 0
                if tp not in F.CONFERENCIAS:
                    sg = gp = 0
            else:
                # sem isento (D-02 A, D-295): a campanha toda (fase regular e jogos da fase final), depois saldo e gols pró
                pts, jg = n["pontos"] or 0, n["jogos"] or 1
                sg, gp = (n["gols_pro"] or 0) - (n["gols_contra"] or 0), n["gols_pro"] or 0
            if tp in F.CONFERENCIAS and ppj:   # conferências de tamanhos diferentes: por jogo (D-247, D-263)
                pts, sg, gp = pts / jg, sg / jg, gp / jg
            return (c != camp, c != vice, ordem_gt.get(c, 99), -alc.get(c, 0), -pts, -sg, -gp, x["pos"])
        linhas.sort(key=chave)
    clf = []
    for x, n in linhas:
        c = x["clube"]
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            if x.get("empates_pen") and x["pontos"] == pontos_esperados(x, pv):   # 1994/95: o ponto a mais da vitória nos pênaltis
                obs_linha[c].append(f"{ajuste:+d} ponto(s): {x['empates_pen'][0]} vitória(s) nos pênaltis (2 pontos; o empate "
                                    f"perdido nos pênaltis vale 1)")
            else:
                motivo = AJUSTE_MOTIVO.get((tp, c))
                r["obs"].append(f"{c}: {ajuste:+d} ponto(s) na tabela ({r['fonte_tabela']}; " + (motivo or "punição ou bônus") + ")")
                if motivo:
                    obs_linha[c].append(f"{ajuste:+d} ponto(s): {motivo}")
        caiu = (re.search(r"(?i)relegat", x.get("obs") or "") and not re.search(r"(?i)playoff", x.get("obs") or "")) \
            or c in REBAIXADOS.get(tp, [])
        if c in REBAIXADOS.get(tp, []) and not re.search(r"(?i)relegat", x.get("obs") or ""):
            obs_linha[c].append(REBAIXADOS_PROVA.get(tp, "rebaixado (RSSSF aushist e ozfootball)"))
        if final and c == camp:
            obs_linha[c].insert(0, "campeão (venceu a Grand Final)")
        elif final and c == vice:
            obs_linha[c].insert(0, "vice (perdeu a Grand Final)")
        elif c in ordem_gt:
            obs_linha[c].insert(0, f"{ordem_gt[c]}º do grupo do título (tabela publicada, D-74)")
        elif c in elim and finais:
            obs_linha[c].insert(0, f"eliminado na {NOME_FASE.get(elim[c], elim[c].lower())}")
        sit = "campeao" if camp and c == camp else "rebaixado" if caiu else ""
        fonte = r["fonte_tabela"] + (" (fase regular) + jogos da fase final (D-02)" if c in extra else "")
        clf.append({"posicao": len(clf) + 1, "clube": c, "ajuste_pontos": ajuste, "situacao": sit, "fonte": fonte,
                    "observacao": "; ".join(obs_linha[c]), **n})
    for c in fora_tab:
        n = calc[c]
        clf.append({"posicao": len(clf) + 1, "clube": c, "ajuste_pontos": "", "situacao": "", **n,
                    "fonte": "jogos (fora da tabela publicada)",
                    "observacao": "fora da tabela publicada: " + ("desistiu depois da rodada 8 e todos os jogos foram dados 3-0 aos "
                                                                   "adversários, também os 8 jogados (RSSSF aus01: 8 jogos, "
                                                                   "3-4-1, 13-9)" if tp == "2000/01" else "jogou e não está na "
                                                                   "tabela da RSSSF")})
    return clf, pub


def fases(jogos: list, tem: bool, tp: str = "") -> list[tuple]:
    if not tem:
        return []
    saida = [("Liga", "grupos", "pontos_corridos", 2) if tp in F.CONFERENCIAS else ("Liga", "liga", "pontos_corridos", "")]
    # a ordem da fase final muda com a época (a semifinal maior antes ou depois da menor): pela data do primeiro jogo
    inicio = {f: min((j["data"] for j in jogos if j["fase"] == f and j["data"]), default="9999") for f in {j["fase"] for j in jogos}}
    for f in sorted({j["fase"] for j in jogos} - {"Liga"}, key=lambda f: (inicio[f], ORDEM_FASE[f])):
        if f == "Grupo do título":
            saida.append((f, "liga", "pontos_corridos", ""))
            continue
        par = Counter(frozenset((j["mandante"], j["visitante"])) for j in jogos if j["fase"] == f)
        saida.append((f, "mata_mata", "ida_volta" if par and max(par.values()) > 1 else "jogo_unico", ""))
    return saida


def formato(tp: str, r: dict) -> str:
    s = f"pontos corridos, {r['n']} clubes"
    if int(tp[:4]) >= 1984 and tp != "1987":   # 1987 sem fase final pelo título (AUS1-016)
        s += ", e fase final (Grand Final)" if tp != "2002/03" else ", grupo dos 6 primeiros e Grand Final"
    if int(tp[:4]) in (1984, 1985, 1986):
        s = s.replace("pontos corridos,", "duas conferências (norte e sul),")
    n_liga = sum(1 for j in r["jogos"] if j["fase"] == "Liga")
    if not n_liga:
        s += " (sem os jogos da fase regular)"
    elif r["esperados"] and n_liga < r["esperados"]:
        s += " (jogos incompletos)"
    if r["fonte_jogos"] == "ozfootball":
        s += " (jogos do ozfootball, conferidos com a tabela da RSSSF)"
    return s


def _chave_nome(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z ]", "", s).strip()


def _chave_grafia(nome: str) -> str:
    """Sem acento, maiúscula, apóstrofo, hífen, ponto e espaço: "De Jesus" = "deJesus", "Carlos Hernández" = "Carlos
    Hernandez", "Nikolai Topor-Stanley" = "Nikolai ToporStanley"."""
    s = unicodedata.normalize("NFKD", nome)
    return re.sub(r"[^a-z0-9]", "", "".join(ch for ch in s if not unicodedata.combining(ch)).lower())


def juntar_grafias(itens: list[tuple[str, dict]], ordem: list[str]) -> tuple[dict, Counter]:
    """Parecer da revisão de 02/01/2027 (RC5-659, D-313): o mesmo jogador com 2 ou mais grafias no mesmo clube (gols e
    cartões juntos), na mesma temporada ou em temporadas seguidas, fica com um nome só, o mais usado no trecho (no
    empate, o com acento, depois o mais longo). itens: [(temporada, gol ou cartão)], mudados no lugar. Devolve
    {(temporada, clube, chave): nome que fica} e {temporada: jogadores juntados}. Os gols e cartões não mudam."""
    idx = {t: i for i, t in enumerate(ordem)}
    grupos: dict = defaultdict(lambda: defaultdict(Counter))
    for tp, d in itens:
        k = _chave_grafia(d.get("jogador") or "")
        if k:
            grupos[(d["clube"], k)][tp][d["jogador"]] += 1
    troca, juntados = {}, Counter()
    for (cl, _), por in grupos.items():
        tps = sorted(por, key=lambda t: idx[t])
        trechos = [[tps[0]]]
        for t in tps[1:]:
            (trechos[-1].append(t) if idx[t] == idx[trechos[-1][-1]] + 1 else trechos.append([t]))
        for tr in trechos:
            tot = Counter()
            for t in tr:
                tot.update(por[t])
            if len(tot) < 2:
                continue
            fica = max(tot, key=lambda n: (tot[n], sum(1 for ch in n if ord(ch) > 127), len(n), n))
            for t in tr:
                if set(por[t]) != {fica}:
                    juntados[t] += 1
                for n in por[t]:
                    if n != fica:
                        troca[(t, cl, n)] = fica
    for tp, d in itens:
        if d.get("jogador"):
            d["jogador"] = troca.get((tp, d["clube"], d["jogador"]), d["jogador"])
    final = {(tp, d["clube"], _chave_grafia(d["jogador"])): d["jogador"] for tp, d in itens if d.get("jogador")}
    return final, juntados


def artilheiros_aleague(r: dict) -> list[dict]:
    """O artilheiro da fase regular da A-League (D-75): os jogadores com mais gols na soma dos gols com autor do pacote
    (sem os gols contra) têm de ser os do infobox da Wikipédia en, com o mesmo número de gols."""
    tp = r["tp"]
    if int(tp[:4]) < 2005:
        return []
    nomes_w, gols_w = F.wiki.artilheiros(tp)
    if not nomes_w or not gols_w:
        return []
    soma, clubes_ = Counter(), defaultdict(Counter)
    gols_l = com_autor = 0
    for j in r["jogos"]:
        if j["fase"] != "Liga":
            continue
        if not j.get("awd"):
            gols_l += (j["gm"] or 0) + (j["gv"] or 0)
            com_autor += sum(1 for g in j["gols"] if g.get("jogador"))
        for g in j["gols"]:
            if g["tipo"] != "contra" and g.get("jogador"):
                soma[g["jogador"]] += 1
                clubes_[g["jogador"]][g["clube"]] += 1
    if not soma:
        return []
    topo = max(soma.values())
    lideres = sorted(n for n, k in soma.items() if k == topo)
    if topo != gols_w or sorted(map(_chave_nome, lideres)) != sorted(map(_chave_nome, nomes_w)):
        r["obs"].append(f"artilheiro: a soma dos gols com autor dá {', '.join(lideres)} ({topo}) e a Wikipédia en, "
                        f"{', '.join(nomes_w)} ({gols_w}); sem as duas fontes iguais, fica de fora (D-75)")
        return []
    cobre = f"{com_autor} de {gols_l} gols da fase regular com autor"
    if com_autor < 0.95 * gols_l:
        # D-324: a soma só vale como fonte com 95% ou mais dos gols com autor; sem ela, a 2ª lista (ARTILHEIRO_2A_LISTA)
        lista2 = ARTILHEIRO_2A_LISTA.get(tp)
        if not lista2 or sorted(map(_chave_nome, lista2[0])) != sorted(map(_chave_nome, nomes_w)) or lista2[1] != gols_w:
            r["obs"].append(f"artilheiro: a soma dos gols com autor ({cobre}, menos de 95%) e a Wikipédia en dão "
                            f"{', '.join(nomes_w)} ({gols_w}), mas sem a soma conferida fica uma fonte só: fica de fora "
                            "(D-324)")
            return []
        return [{"temporada": tp, "jogador": n, "clube": clubes_[n].most_common(1)[0][0], "gols": topo,
                 "fonte": f"Wikipédia en (infobox) e {lista2[2]} (fase regular; D-75, D-324); a soma dos gols com autor do "
                          f"pacote (transfermarkt e ESPN; {cobre}, menos de 95%) dá o mesmo"}
                for n in lideres]
    return [{"temporada": tp, "jogador": n, "clube": clubes_[n].most_common(1)[0][0], "gols": topo,
             "fonte": f"soma dos gols com autor do pacote (transfermarkt e ESPN; {cobre}) e Wikipédia en (infobox) "
                      "(fase regular; D-75, D-324)"}
            for n in lideres]


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str, titulos: dict[str, str]) -> str:
    return f"{'National Soccer League' if int(tp[:4]) <= 2003 else 'A-League'} {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    titulos: dict[str, str] = {}
    res = [edicao(o) for o in lista() if not so or o["temporada"] in so]
    if not so and set(CARTOES_CORRIGE) - CARTOES_USADOS:
        raise SystemExit(f"CARTOES_CORRIGE sem jogo: {sorted(set(CARTOES_CORRIGE) - CARTOES_USADOS)}")
    # RC5-659 (D-313): um nome por jogador no clube (gols e cartões), antes da soma dos artilheiros
    nome_final, juntados = juntar_grafias([(r["tp"], x) for r in res for j in r["jogos"]
                                           for x in [*j["gols"], *(j.get("cartoes") or [])]], [r["tp"] for r in res])
    for r in res:
        if juntados[r["tp"]]:
            r["obs"].append(f"autores e cartões: {juntados[r['tp']]} jogador(es) com 2 ou mais grafias no mesmo clube "
                            "ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, "
                            "os gols e cartões não mudam)")
    art_al = [linha for r in res for linha in artilheiros_aleague(r)]   # antes das edições: a nota vai na observação
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l, ca_l = [], [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, tp = r["of"], r["tp"]
        ini, fim = anos(tp)
        fontes_txt = "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") + \
            (f"; tabela: {r['fonte_tabela']}" if r["pub"] else "")
        if r["fonte_jogos"] != "ozfootball" and any(j["fonte"] == "ozfootball" for j in r["jogos"]):
            fontes_txt += "; fase final: ozfootball"
        if any(r.get("tm") or ()):
            fontes_txt += "; autores e público: transfermarkt"
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp, titulos),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": r.get("vice") or of["vice"] or "",
                     "fontes": fontes_txt, "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        jogos = sorted(r["jogos"], key=lambda j: (j["fase"] != "Liga", (j["data_ordem"] if "data_ordem" in j else j["data"]) or "", ORDEM_FASE[j["fase"]],
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = j.get("esp") or ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") and j["fonte"] == "RSSSF" else ""))
            elif esp:
                obs.append("decidido fora de campo, sem gols (D-15)" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo"
                                                                        if j.get("campo") else ""))
            # D-228: o jogo da rodada de vários dias fica sem data (o 1º dia só serviu à ordem e aos casamentos)
            data = "" if any(sem_dia(o) for o in obs) else j["data"]
            d_susp = SUSPENSOS.get((tp, j["data"], j["mandante"], j["visitante"]))
            if d_susp:   # D-259: a data do início (o id fica o da ordem pela data do complemento)
                fim_d = j["data"]
                data = d_susp
                obs.append(f"suspenso em {d_susp[8:]}/{d_susp[5:7]}/{d_susp[:4]} e completado em {fim_d[8:]}/{fim_d[5:7]}/{fim_d[:4]}"
                           f" (hora e público do complemento)")
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": data,
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": j.get("estadio"), "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                if g.get("jogador"):   # RC5-345: o gol sem autor (o lado copiado do RC5-312) não conta como gol com autor
                    autores_ed += 1
            for c in j.get("cartoes") or []:   # ESPN (dados_espn)
                ca_l.append(dict(c, partida_id=pid))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf" if r["fonte_tabela"] == "RSSSF" else "wikipedia"].add((p["nome_fonte"], ini))
        n_liga = sum(1 for j in jogos if j["fase"] == "Liga")
        conferida = bool(r["pub"]) and bool(r["esperados"]) and n_liga >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados"] or "") if n_liga else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela,") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # artilheiros (AUS1-005): só os da lista com duas fontes que conferem (D-75); a soma dos gols com autor não entra
    # (as 6 linhas de antes eram só da fase final)
    for tp, jogador, cl, n, fonte in ARTILHEIROS:
        if not so or tp in so:
            jogador = nome_final.get((tp, cl, _chave_grafia(jogador)), jogador)   # o nome dos gols (D-313)
            ar_l.append({"temporada": tp, "jogador": jogador, "clube": cl, "gols": n, "fonte": f"{fonte} (fase regular; D-75)"})
            usados.add(cl)
    # A-League (pendências de fonte de 25/12/2026): a soma dos gols com autor da fase regular (transfermarkt e ESPN) contra
    # o artilheiro do infobox da temporada na Wikipédia en; entra quando os nomes e o número de gols são os mesmos (D-75)
    for linha in art_al:
        ar_l.append(linha)
        usados.add(linha["clube"])
    for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")):
        if not e["primeira"]:
            continue
        tp = next((x["temporada"] for x in lista() if int(x["temporada"][:4]) == int(e["primeira"][:4])), None)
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
        "slug": "aus-1", "nome": "Campeonato Australiano", "nome_curto": "Australiano", "tipo": "liga", "nivel": 1,
        "pais": "AUS", "pais_nome": "Austrália", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Australiano",
        "menu_painel": "Austrália · 1ª divisão", "do_painel": "do Campeonato Australiano", "o_painel": "o Campeonato Australiano",
        "observacao": "National Soccer League (1977-2003/04) e A-League (2005/06 em diante; A-League Men desde 2021/22); "
                      "campeão = vencedor da Grand Final desde 1984"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "AUS", "nome": "Austrália", "confederacao": "AFC"},
                                                           {"codigo": "NZL", "nome": "Nova Zelândia", "confederacao": "OFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], ca_l)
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
