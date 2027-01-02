"""Jogos e tabelas de cada fonte da liga de Bangladesh, já com o nome de exibição dos clubes (clubes_ban.py). A
temporada é a da lista de campeões (campeoes.py): um ano quando a liga coube num ano ("1987", "2007", "2016"), dois
quando passou a virada ("1988/89", "2008/09").

Copiado do coleta/bhr-1/ (que veio do vie-1, do jor-1 e do irq-1): os exemplos dos comentários das regras genéricas
("Minaa", "Quan khu 3", "Da Nang"...) são das ligas de onde o código veio e ficam como documentação do formato.

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, a 2ª divisão, as ligas das
  outras cidades e o Campeonato Nacional ficam fora; ler_rsssf.py). Os abandonados sem o resultado mantido ("abd", com o
  jogo repetido depois) ficam de fora, e os anulados também (explicacoes.ANULADOS_RSSSF);
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página), com as notas entre colchetes tiradas da
  observação; na liga de Dhaka de 1984 a 1988/89 a tabela final vem em blocos com a posição seguida ("Super Eight",
  "Single Round League", "Relegation League"), que viram uma tabela só;
- ogol(tp): jogos do calendário do ogol ("liga-bangladexe": de 2008/09 em diante; o rótulo com dois anos vira o da
  lista, OGOL_ROTULO: "2014/15" é a 2015, "2018/19" a 2019...; a edição "2015/16" do ogol repete os jogos da 2017/18 e
  fica de fora; sem os jogos sem placar);
- wiki_tabela(tp), wiki_resultados(tp), wiki_jogos(tp): a tabela, a matriz de resultados e as fichas de jogo do artigo
  da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import datetime
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_ban import clube  # noqa: E402
from explicacoes import ANULADOS_RSSSF, OGOL_CORRIGE, RETOMADA, SEM_DATA_RODADA  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "ban-1"
# Hora: o ogol dá a de Brasília; vai no fuso de Bangladesh (hora_local). Conferida em 24/12/2026. Hora de verdade: a da
# 2015 do ogol bate com as caixas de jogo da Wikipédia (2014-15.txt, hora BDST) em 23 de 25 jogos casados depois da
# conversão (0 antes). A 2010/11 (a única com o ogol no pacote) NÃO tem hora de verdade: os 132 jogos estão às 21:00,
# 20:00 ou 19:00 de Brasília, que são todos meia-noite da Europa Central (mudam com o horário de verão do Brasil, em
# 20/02/2011, e com o da Europa, em 27/03/2011; Bangladesh não tinha horário de verão). É a hora padrão do ogol: cai
# às 04:00 ou 05:00 do dia seguinte em Daca e o hora_local a deixa vazia. Antes ela ia como se fosse a local.
FUSO = "Asia/Dhaka"
# clubes com todos os jogos anulados que a página não marca um a um (nenhum em Bangladesh)
ANULADOS: dict = {}
# o rótulo do ogol -> a temporada (o ogol usa sempre dois anos); None: a edição do ogol fica de fora ("2015/16" tem os
# mesmos 132 jogos da "2017/18", de 28/07/2017 a 11/01/2018; a 2016 não está no ogol)
OGOL_ROTULO = {"2007/08": "2007", "2011/12": "2012", "2014/15": "2015", "2015/16": None, "2018/19": "2019",
               "2019/20": "2020", "2020/21": "2021", "2021/22": "2022"}
DESEMPATE = re.compile(r"(?i)^championship play-?off")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_ban.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Ahmad Radi 3. Att: 5,000]" -> (5000, "[Ahmad Radi 3]")."""
    m = re.search(r"[;,.]?\s*att\s*:\s*([\d,.]+)", autores or "", flags=re.I)
    if not m:
        return None, autores
    n = int(re.sub(r"\D", "", m.group(1)) or 0) or None
    resto = (autores[:m.start()] + autores[m.end():]).strip()
    return n, ("" if re.fullmatch(r"\[\s*\]?", resto) else resto)



_MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}


def entre_intervalo(intervalo: str) -> str | None:
    """D-228 (recado da revisão de 30/12/2026): a nota do jogo da rodada de vários dias, pelo intervalo da página
    ("Feb 13,14", "Aug 4-7", "Sep 30, Oct 1", "Dec 31-Jan 4"): "data entre 13 e 14/02 (a página dá só o intervalo)";
    "30/09 e 01/10" quando o mês muda (o formato do coleta/kuw-1). None quando o intervalo não se lê."""
    m = re.match(r"\s*([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})((?:\s*[,-]\s*(?:[A-Za-z]{3}[a-z]*\.?\s+)?\d{1,2})+)\s*$", intervalo or "")
    if not m or m.group(1).lower() not in _MESES:
        return None
    mes1, dia1 = _MESES[m.group(1).lower()], int(m.group(2))
    mes2, dia2 = mes1, dia1
    for o in re.finditer(r"[,-]\s*(?:([A-Za-z]{3})[a-z]*\.?\s+)?(\d{1,2})", m.group(3)):
        if o.group(1):
            if o.group(1).lower() not in _MESES:
                return None
            mes2 = _MESES[o.group(1).lower()]
        dia2 = int(o.group(2))
    dias = f"{dia1} e {dia2}/{mes2:02d}" if mes1 == mes2 else f"{dia1:02d}/{mes1:02d} e {dia2:02d}/{mes2:02d}"
    return f"data entre {dias} (a página dá só o intervalo)"


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


# D-259 (recado da revisão de 30/12/2026): o resto do jogo abandonado, jogado depois do minuto em que parou
# ("[remaining 83']", "[second half]", "[remaining injury time first half and second half]")
RESTO_DO_JOGO = re.compile(r"(?i)\[\s*(?:remaining\b(?![^\]]*\bor replay)|second half\s*\])")   # "[remaining time or replay]": não
# D-246: o cabeçalho de data com "?" ("[Nov 24?]")
DATA_INCERTA = re.compile(r"^\[\s*[A-Za-z]{3,9}\.?\s+\d{1,2}\s*\?\s*\]$")
_ABANDONADOS: dict = {}
_INCERTAS: dict = {}


def _br(d: str) -> str:
    return f"{d[8:]}/{d[5:7]}/{d[:4]}"


def abandonados(tp: str) -> dict[tuple[str, str], list[str]]:
    """D-259: os jogos abandonados da página ("Musfat B.  abd Umayya  [abandoned at 0-0 in 80']"), pelos nomes da
    página -> as datas (a do cabeçalho de data de cima)."""
    if tp not in _ABANDONADOS:
        saida, data = defaultdict(list), None
        for linha in ler_rsssf.texto(tp).split("\n"):
            ab = re.match(r"^\s*(\S.*?)\s+abd\s+(\S.*?)(?:\s{2,}|\s*\[|\s*$)", linha)
            if ab:
                saida[(ab.group(1).strip(), ab.group(2).strip())].append(data)
                continue
            if linha.strip().startswith("[") or not re.search(r"\d+\s*-\s*\d+|\b(awd|bye|n/p|ppd)\b",
                                                               re.sub(r"\[[^\]]*\]?", "", linha)):
                d = ler_rsssf._data(linha.strip(), tp)
                data = d or data
        _ABANDONADOS[tp] = saida
    return _ABANDONADOS[tp]


def incertas(tp: str) -> dict[tuple[str, str], str]:
    """D-246: os jogos logo abaixo de um cabeçalho de data com "?" ("[Nov 24?]"): (a linha do jogo, a data) -> "24/11?"."""
    if tp not in _INCERTAS:
        saida, atual = {}, None
        for linha in ler_rsssf.texto(tp).split("\n"):
            s = linha.strip()
            if DATA_INCERTA.match(s):
                d = ler_rsssf._data(s, tp)
                atual = (d, f"{d[8:]}/{d[5:7]}?") if d else None
                continue
            if not s or s.startswith("[") or not linha[:1].isspace() and not re.search(r"\d+\s*-\s*\d+|\s-\s|\bdrw\b", s):
                atual = None
                continue
            if atual:
                saida[(s, atual[0])] = atual[1]
        _INCERTAS[tp] = saida
    return _INCERTAS[tp]


def marca_datas(x: dict, j: dict, tp: str) -> None:
    """D-259 e D-246 no jogo novo x (j: o da página): só marca; datas_finais aplica no fim, depois das conferências."""
    if RESTO_DO_JOGO.search(j.get("obs") or "") and j.get("data"):
        ini = max((d for d in abandonados(tp).get((j["mandante"], j["visitante"]), []) if d and d < j["data"]),
                  default=None)
        if ini:
            x["suspenso_em"] = ini
    inc = incertas(tp).get(((j.get("linha") or "").strip(), j.get("data")))
    if inc:
        x["incerta"] = inc


def datas_finais(jogos: list[dict]) -> None:
    """D-259: o jogo suspenso e completado depois fica com a data do início e a nota "suspenso em ... e completado em
    ..."; D-246: o dia com "?" da página fica, com a nota "data incerta (a página: 24/11?)", ou sem data quando daria a
    um clube dois jogos no mesmo dia. A data de antes fica só por dentro (data_ordem: a ordem e os ids não mudam)."""
    for j in jogos:
        if j.get("suspenso_em") and j["data"]:
            j["data_ordem"], j["data"] = j["data"], j["suspenso_em"]
            j["obs"].append(f"suspenso em {_br(j['data'])} e completado em {_br(j['data_ordem'])}")
    for j in jogos:
        if not (j.get("incerta") and j["data"]):
            continue
        nota = f"data incerta (a página: {j['incerta']})"
        dois = [c for c in (j["mandante"], j["visitante"]) if any(
            k is not j and k["data"] == j["data"] and c in (k["mandante"], k["visitante"]) for k in jogos)]
        if dois:
            j["data_ordem"], j["data"] = j.get("data_ordem") or j["data"], None
            nota += f"; fica sem data: o {' e o '.join(dois)} teria dois jogos nesse dia"
        j["obs"].append(nota)


def rsssf_jogos(tp: str, p: dict | None = None, todos: bool = False) -> list[dict]:
    """Com p (um trecho já lido, parte2.py) e todos, sem o corte dos jogos de mata-mata."""
    p = p or ler_rsssf.pagina(tp)
    if tp not in ler_rsssf.ARQUIVO:
        return []
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        # o abandonado fica fora, menos o de resultado mantido ("abandoned at 3-0; result stood", 2008/09)
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd") and not re.search(r"(?i)result stood", j["obs"]):
            continue
        if not todos and (MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"])):
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        if {m, v} & ANULADOS.get(tp, set()):
            continue
        if (tp, m, v, j["data"]) in ANULADOS_RSSSF:
            continue
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        desempate = bool(DESEMPATE.match(j["secao"]) or DESEMPATE.match(j["bloco"]))
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate else None
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=j.get("perna"), fase="Desempate do título" if desempate else "Liga",
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
        if j.get("vencedor"):   # "bt": a vitória sem o placar (o W.O. que a tabela conta sem gols)
            saida[-1]["vencedor"] = _c(j["vencedor"], tp)
            saida[-1]["obs_fonte"] = "bt"
            saida[-1]["so_resultado"] = True   # vitória sem placar, não W.O. (regra comum (a) de 02/01/2027: vit_m/vit_v)
        if re.search(r"(?i)abandoned", j["obs"]) and re.search(r"(?i)result (apparently )?stood", j["obs"]):
            saida[-1]["obs"].append(f"abandonado, com o resultado mantido (RSSSF: \"{j['obs'].strip('[] ')}\")")
        marca_datas(saida[-1], j, tp)
        if j.get("intervalo") and not j["data"]:   # só o intervalo dos dias da rodada: sem a data (D-228)
            saida[-1]["obs"].append(entre_intervalo(j["intervalo"]) or
                                    f"sem a data do jogo: a RSSSF dá só os dias da rodada ([{j['intervalo']}])")
    if tp in RETOMADA:   # a retomada no ano seguinte (2019/20, covid-19): de julho a dezembro, o ano final
        rod0 = RETOMADA[tp][0]
        for j in saida:
            if j["data"] and (j["rodada"] or 0) >= rod0 and int(j["data"][5:7]) >= 7:
                j["data"] = f"{int(j['data'][:4]) + 1}{j['data'][4:]}"
    for j in saida:   # a rodada com a data repetida de outra (explicacoes.SEM_DATA_RODADA): sem a data
        motivo = SEM_DATA_RODADA.get(tp, {}).get(j["rodada"])
        if motivo and j["data"]:
            j["obs"].append(f"sem a data ({motivo})")
            j["data"] = None
    # a tabela de confrontos completa as rodadas: (1) o mesmo mando e o mesmo placar é o mesmo jogo; (2) o jogo das
    # rodadas sem par na tabela que tem lá o mando e o placar invertidos é o mesmo jogo com o mando trocado na lista das
    # rodadas (1999/00): fica o mando da tabela; (3) o mesmo mando com outro placar é o mesmo jogo, fica o placar das
    # rodadas e a divergência na observação; (4) o que sobra da tabela de confrontos entra sem a data
    cruz = []
    for tab in p["cruzadas"]:
        pares = {(x["mandante"], x["visitante"]) for x in tab}
        # tabela de turno único (só a metade de cima): a ordem da linha não diz o mando; vale o das rodadas
        triangular = not any((v, m) in pares for m, v in pares)
        for x in tab:
            m, v = _c(x["mandante"], tp), _c(x["visitante"], tp)
            cruz.append(dict(x, m=m, v=v, triangular=triangular, usado=False))
    livres = [j for j in saida if j["fase"] == "Liga"]   # o desempate do título não está na tabela de confrontos
    usados = set()

    def casa(cond):
        for x in cruz:
            if x["usado"]:
                continue
            for j in livres:
                if id(j) not in usados and cond(j, x):
                    usados.add(id(j))
                    x["usado"] = True
                    yield j, x
                    break

    for j, x in casa(lambda j, x: (j["mandante"], j["visitante"], j["gm"], j["gv"]) == (x["m"], x["v"], x["gm"], x["gv"])):
        j["na_cruzada"] = True
    for j, x in casa(lambda j, x: (j["visitante"], j["mandante"], j["gv"], j["gm"]) == (x["m"], x["v"], x["gm"], x["gv"])):
        j["na_cruzada"] = True
        if not x["triangular"]:
            j["obs"].append(f"mando da tabela de confrontos da RSSSF ({x['m']} {x['gm']}-{x['gv']} {x['v']}; a lista da "
                            f"rodada dá {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']})")
            j.update(mandante=x["m"], visitante=x["v"], gm=x["gm"], gv=x["gv"])
    for j, x in casa(lambda j, x: (j["mandante"], j["visitante"]) == (x["m"], x["v"]) or
                     (x["triangular"] and (j["visitante"], j["mandante"]) == (x["m"], x["v"]))):
        j["na_cruzada"] = True
        mesmo = (j["mandante"], j["visitante"]) == (x["m"], x["v"])
        placar = (x["gm"], x["gv"]) if mesmo else (x["gv"], x["gm"])
        j["obs"].append(f"a tabela de confrontos da RSSSF dá {placar[0]}-{placar[1]}")
    # (3b) o par repetido com o mesmo mando nas rodadas (1999/00: "Round 28") e o jogo do outro mando na tabela de
    # confrontos, com outro placar: o mesmo jogo, com o mando e o placar da tabela (a que fecha a tabela final)
    for j, x in casa(lambda j, x: not j.get("na_cruzada") and (j["visitante"], j["mandante"]) == (x["m"], x["v"])
                     and not x["triangular"]):
        j["na_cruzada"] = True
        j["obs"].append(f"mando e placar da tabela de confrontos da RSSSF ({x['m']} {x['gm']}-{x['gv']} {x['v']}; a lista "
                        f"da rodada dá {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']})")
        j.update(mandante=x["m"], visitante=x["v"], gm=x["gm"], gv=x["gv"])
    for x in cruz:
        if not x["usado"]:
            saida.append(_novo(x["m"], x["v"], x["gm"], x["gv"], None, "RSSSF", fid,
                               obs_fonte=f"tabela de confrontos: {x['marca']}", secao=x["titulo"],
                               awd=x.get("awd", False), cruzada=True))
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        # tabela nova quando a posição volta (o empatado sem número repete a posição do de cima: a mesma tabela)
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
        if x["pos"] is None and brutas and x["secao"] == brutas[-1][-1]["secao"]:   # o "-." fica na tabela de cima
            brutas[-1].append(x)
            continue
        if not brutas or (x["pos"] or 0) < ant or x["secao"] != brutas[-1][-1]["secao"]:
            # a posição seguida logo abaixo (até 8 linhas, com o título do bloco ou uma nota no meio) é a mesma tabela:
            # a liga de Dhaka de 1984 a 1988/89 ("Super Eight", "Single Round League", "Relegation League")
            perto = brutas and x["_linha"] - brutas[-1][-1]["_linha"] <= 8
            if not (brutas and x["pos"] == ant + 1 and (x["bloco"] == brutas[-1][-1]["bloco"] or perto)):
                brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a primeira)."""
    brutas = _blocos(tp)
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelo rótulo ("2018/19")."""
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8"))
           if OGOL_ROTULO.get(e["rotulo"], e["rotulo"]) == tp]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def _mohammedan(tp: str, o: dict, rj: list[dict], meio: int) -> tuple[str, str] | None:
    """O ogol junta o Mohammedan de Dhaka e o de Chittagong num clube só ("Mohammedan SC", id 28384) de 2008/09 a
    2010/11, quando os dois jogaram a liga. Qual é qual: (1) o jogo da RSSSF com o mesmo mando, o mesmo adversário, o
    mesmo placar e a data até 2 dias de diferença; (2) no 2º turno sem a RSSSF (2010/11), o jogo do 1º turno da RSSSF na
    rodada espelho (a rodada menos o número de rodadas do turno) com o mesmo adversário e o mando trocado."""
    nomes = (o["mandante"], o["visitante"])
    moh = [k for k, n in enumerate(nomes) if re.fullmatch(r"(?i)mohammedan sc", n.strip())]
    outro = {k: _c(n, tp) for k, n in enumerate(nomes) if k not in moh}
    MOH = ("Mohammedan de Dhaka", "Mohammedan de Chittagong")

    def casa(j: dict) -> bool:
        lados = (j["mandante"], j["visitante"])
        return all(lados[k] in MOH for k in moh) and all(lados[k] == c for k, c in outro.items())

    for j in rj:   # (1)
        if casa(j) and (j["gm"], j["gv"]) == (o["gols_mandante"], o["gols_visitante"]) and j["data"] and o["data"] and \
                abs((datetime.date.fromisoformat(j["data"]) - datetime.date.fromisoformat(o["data"])).days) <= 2:
            return j["mandante"], j["visitante"]
    r0 = (o.get("rodada") or 0) - meio   # (2)
    for j in rj:
        lados = (j["visitante"], j["mandante"])   # o mando trocado
        if j["rodada"] == r0 and all(lados[k] in MOH for k in moh) and all(lados[k] == c for k, c in outro.items()):
            return lados
    return None


# as temporadas em que o ogol junta os dois Mohammedan (_mohammedan)
MOHAMMEDAN_OGOL = {"2008/09", "2009/10", "2010/11"}


def ogol(tp: str) -> list[dict]:
    saida = []
    rj = rsssf_jogos(tp) if tp in MOHAMMEDAN_OGOL else []
    meio = len(rsssf_tabelas(tp)[0]) - 1 if tp in MOHAMMEDAN_OGOL else 0
    for o in _ogol_bruto(tp):
        if not FASE_OGOL.match(o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        obs = []
        if tp in MOHAMMEDAN_OGOL and "mohammedan sc" in (o["mandante"] + "|" + o["visitante"]).lower():
            lados = _mohammedan(tp, o, rj, meio)
            if lados is None:
                raise SystemExit(f"ogol {tp}: não deu para saber qual Mohammedan joga {o['mandante']} x {o['visitante']} "
                                 f"({o['data']}, rodada {o.get('rodada')})")
            m, v = lados
            obs.append("o ogol chama os dois Mohammedan de \"Mohammedan SC\": qual é qual pela RSSSF (o mesmo jogo ou o do "
                       "1º turno com o mando trocado)")
        else:
            m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=hora_local(o["data"], o.get("hora"), FUSO),
                           rodada=o.get("rodada"), secao=o.get("fase"), obs=obs))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


# o calendário do transfermarkt (baixar_transfermarkt.py): temporada -> saison_id
TRANSFERMARKT = {"2010/11": 2010, "2012": 2011}


def transfermarkt(tp: str) -> list[dict]:
    """Jogos do calendário do transfermarkt ("gesamtspielplan" da BGD1): a rodada ("N.Matchday"), a data, os dois clubes
    e o placar ("1:3"); sem a hora (o transfermarkt põe 12:00 AM em todos) e sem os autores."""
    if tp not in TRANSFERMARKT:
        return []
    arq = DADOS / "transfermarkt" / f"{TRANSFERMARKT[tp]}.html"
    if not arq.exists():
        return []
    s = arq.read_text(encoding="utf-8", errors="replace")
    saida, rodada, data = [], None, None
    for m in re.finditer(r'content-box-headline">\s*(\d+)\.Matchday|datum/(\d{4}-\d{2}-\d{2})"|<tr>(.*?)</tr>', s, re.S):
        if m.group(1):
            rodada = int(m.group(1))
            continue
        if m.group(2):
            data = m.group(2)
            continue
        linha = m.group(3)
        res = re.search(r'spielbericht/(\d+)">\s*(\d+):(\d+)\s*</a>', linha)
        if not res:
            continue
        times = [html.unescape(t) for t in re.findall(r'<a title="([^"]+)" href="/[^"]+/spielplan/verein/\d+', linha)]
        times = [t for k, t in enumerate(times) if k == 0 or t != times[k - 1]]
        if len(times) != 2:
            raise SystemExit(f"transfermarkt {tp}: linha sem os dois clubes ({times})")
        saida.append(_novo(_c(times[0], tp), _c(times[1], tp), int(res.group(2)), int(res.group(3)), data, "transfermarkt",
                           f"transfermarkt:{res.group(1)}", rodada=rodada))
    return saida


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)


def wiki_jogos(tp: str) -> list[dict]:
    return wiki.jogos(tp)
