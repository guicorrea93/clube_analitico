"""Jogos e tabelas de cada fonte da liga da Síria, já com o nome de exibição dos clubes (clubes_syr.py). A temporada é
a da lista de campeões ("1966/67", "1999/00"; "2013" e "2014" são de ano civil).

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (as copas, a 2ª divisão, a repescagem e o
  playoff da Copa da AFC ficam fora; ler_rsssf.py). Os anulados ("[annulled]": 2001/02, os do Al-Jihad e do Teshrin,
  excluídos depois da 21ª rodada; 2022/23, os do Al-Jazira, que desistiu) e os abandonados sem o resultado mantido
  ficam de fora; o jogo sem data leva o intervalo dos dias da rodada na observação;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" tem menos), com a cidade entre
  colchetes ("[Aleppo]", de 1997/98 a 2010/11) usada no nome quando ela separa dois clubes (os dois Al-Shourta de
  1998/99 e 2000/01); as linhas sem posição ("-.", quem desistiu ou foi excluído, com os jogos anulados) saem da tabela
  e ficam em EXCLUIDOS;
- ogol(tp): jogos do calendário do ogol (2008/09, 2009/10 e de 2013 em diante; só a liga; sem os sem placar; o rótulo
  "2012/13" do ogol é a 2013 e o "2013/14", a 2014);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_syr import clube  # noqa: E402
from explicacoes import DATA_CORRIGE, NOTA_INTERVALO, OGOL_CORRIGE, RETOMADA, SEM_DATA_RODADA, WIKI_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "syr-1"
# clubes com todos os jogos anulados (2022/23: o Al-Jazira desistiu, "all their results were annulled"; o ogol tem os
# jogos dele)
ANULADOS = {"2022/23": {"Al-Jazira de Hasaka"}}
# o rótulo do ogol de cada temporada, quando é outro
OGOL_ROTULO = {"2013": "2012/13", "2014": "2013/14"}
# as linhas sem posição tiradas da tabela: temporada -> [(nome, observação)]
EXCLUIDOS: dict[str, list] = {}
# a cidade entre colchetes da tabela ("[Aleppo]"), que vai para o nome quando separa dois clubes
CIDADE_TAB = __import__("re").compile(r"\[(Damascus|Aleppo)\]")
DESEMPATE = re.compile(r"(?i)^championship play-?off")
FINAL_AFC = re.compile(r"(?i)^championship final")
QUINTO = re.compile(r"(?i)^fifth place match")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_syr.REGRAS)")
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


def entre_intervalo(intervalo: str, ano: int | None = None) -> str | None:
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
    # o 1º dia que não existe no mês ("Feb 31-Mar 2", 1998/99): o intervalo começa no último dia do mês e a nota diz o
    # que a página escreve
    ult = (31, 29 if ano and ano % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[mes1 - 1]
    escreve = ""
    if dia1 > ult:
        escreve, dia1 = f"; a página escreve {dia1:02d}/{mes1:02d}", ult
    dias = f"{dia1} e {dia2}/{mes2:02d}" if mes1 == mes2 else f"{dia1:02d}/{mes1:02d} e {dia2:02d}/{mes2:02d}"
    return f"data entre {dias} (a página dá só o intervalo{escreve})"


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
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        # só pelo título da seção (2000/01: o "Championship Playoff between Jaish, Karama, Ittihad and Horriya", que foi
        # cancelado, vem antes da 1ª rodada e fica como bloco de todos os jogos)
        desempate = bool(DESEMPATE.match(j["secao"]))
        # 2010/11: a final pela vaga na Copa da AFC ("Championship Final", "First Leg [Sep 24]", "Second Leg [Sep 26]")
        final_afc = bool(FINAL_AFC.match(j["secao"]) or FINAL_AFC.match(j["bloco"]))
        quinto = bool(QUINTO.match(j["secao"]))   # 2008/09: "Fifth Place Match [Jun 12]"
        perna = j.get("perna") or (1 if re.match(r"(?i)^first leg", j["secao"]) else 2 if re.match(r"(?i)^second leg", j["secao"])
                                   else None)
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate else None
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=perna, fase="Desempate do título" if desempate else
                           "Final pela vaga na Copa da AFC" if final_afc else "Desempate do 5º lugar" if quinto else "Liga",
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
        if re.search(r"(?i)abandoned", j["obs"]) and re.search(r"(?i)result (apparently )?stood", j["obs"]):
            saida[-1]["obs"].append(f"abandonado, com o resultado mantido (RSSSF: \"{j['obs'].strip('[] ')}\")")
        marca_datas(saida[-1], j, tp)
        if j.get("intervalo") and not j["data"]:   # só o intervalo dos dias da rodada: sem a data (D-228)
            mes_ = _MESES.get(j["intervalo"].strip()[:3].lower())
            ano_ = ler_rsssf.anos(tp)[1 if mes_ and mes_ <= 6 else 0]
            saida[-1]["obs"].append(NOTA_INTERVALO.get((tp, j["intervalo"].strip())) or entre_intervalo(j["intervalo"], ano_) or
                                    f"sem a data do jogo: a RSSSF dá só os dias da rodada ([{j['intervalo']}])")
    for j in saida:   # o ano errado pela janela da temporada (explicacoes.DATA_CORRIGE)
        c = DATA_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            j["obs"].append(f"data {c[0][8:]}/{c[0][5:7]}/{c[0][:4]}: {c[1]}")
            j["data"] = c[0]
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
            if not (brutas and x["pos"] == ant + 1 and x["bloco"] == brutas[-1][-1]["bloco"]):
                brutas.append([])
        brutas[-1].append(x)
    return brutas


def _com_clube(t: list[dict], tp: str) -> list[dict]:
    def nome(x):
        cid = CIDADE_TAB.search(x["obs"])
        return x["nome"] + (f" ({cid.group(1)})" if cid and "(" not in x["nome"] else "")
    t = [dict(x, clube=_c(nome(x), tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
    clubes = [x["clube"] for x in t]
    assert len(set(clubes)) == len(clubes), (tp, t[0]["secao"], clubes)   # duas grafias no mesmo clube: regra errada
    return t


def rsssf_tabelas(tp: str) -> list[list[dict]]:
    """A tabela final da liga: a de mais jogos (no empate, a primeira)."""
    brutas = _blocos(tp)
    for b in brutas:   # "-.": quem desistiu ou foi excluído (os jogos anulados) sai da tabela
        for x in b:
            if x["pos"] is None and not x.get("empatado"):
                EXCLUIDOS.setdefault(tp, [])
                if (x["nome"], x["obs"]) not in EXCLUIDOS[tp]:
                    EXCLUIDOS[tp].append((x["nome"], x["obs"]))
        b[:] = [x for x in b if x["pos"] is not None or x.get("empatado")]
    brutas = [b for b in brutas if b]
    melhor = max(brutas, key=lambda t: (sum(x["jogos"] or 0 for x in t), len(t), -brutas.index(t))) if brutas else None
    return [_com_clube(melhor, tp)] if melhor else []


def edicao_ogol(tp: str) -> int | None:
    """O id da edição do ogol da temporada, pelo rótulo ("2018/19")."""
    rot = OGOL_ROTULO.get(tp, tp)
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")) if e["rotulo"] == rot]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not FASE_OGOL.match(o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        if {m, v} & ANULADOS.get(tp, set()):
            continue
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=o.get("hora"), rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def soccerway(tp: str) -> list[dict]:
    """Os jogos da página de resultados do Soccerway (o feed que a própria página traz), guardados em
    data/coleta/syr-1/soccerway/<AAAA-AAAA>.json (como o kuw-1): [{"data" (o dia em Damasco, UTC+2), "rodada", "mandante",
    "visitante", "gm", "gv"}]. 2010/11 (pendência de fonte de 30/12/2026: as datas dos jogos que vêm da matriz da
    Wikipédia); 2013 e 2014 (regra (h) de 02/01/2027, só para conferir o mando repetido da lista da RSSSF: os placares
    batem, mas o Soccerway também repete o mando em muitos pares e inverte pares que a RSSSF dá um para cada lado; todos
    os jogos foram em Damasco, o mando é só nominal, e a pendência continua fechada por falta de prova)."""
    ini, fim = ler_rsssf.anos(tp)
    arq = DADOS / "soccerway" / f"{ini}-{fim}.json"
    if not arq.exists():
        return []
    return [{"data": x["data"], "rodada": int(x["rodada"]) if x["rodada"] else None, "mandante": clube(x["mandante"], tp),
             "visitante": clube(x["visitante"], tp), "gm": x["gm"], "gv": x["gv"]}
            for x in json.loads(arq.read_text(encoding="utf-8"))]


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    """A matriz da Wikipédia, com as casas trocadas de clube corrigidas (explicacoes.WIKI_CORRIGE)."""
    r = wiki.resultados(tp)
    for (t, m, v), (m2, v2, _motivo) in WIKI_CORRIGE.items():
        if t == tp and (m, v) in r:
            r[(m2, v2)] = r.pop((m, v))
    return r
