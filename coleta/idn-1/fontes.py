"""Jogos e tabelas de cada fonte da liga indonésia, já com o nome de exibição dos clubes (clubes_idn.py). A temporada é
a da lista de campeões da RSSSF ("1979/80", "1990/92", "2007", "2023/24"). Cópia adaptada do coleta/vie-1/fontes.py.

- rsssf_jogos(tp): jogos do trecho da liga na página da RSSSF (ler_rsssf.py; a Perserikatan, a Piala Liga, as copas e as
  divisões de baixo ficam fora pelo trecho). Os anulados ("[annulled due to crowd trouble and replayed Apr 27]", 1979/80)
  e os abandonados sem o resultado mantido ficam de fora (o "abd" sem placar não é lido; o "[remaining 35']" que completa
  o jogo entra com o placar final); ANULADOS: os clubes com os jogos anulados que a página não marca um a um;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos do trecho; a "Halfway Table" tem menos), com as notas entre
  colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (2008/09, 2009/10 e de 2017 em diante; só a liga; sem os sem placar, como os
  "ANU" anulados de 2020); a edição do ogol pelo rótulo do seletor, com OGOL_ROTULO onde o rótulo não é a temporada;
  a hora vai para a da cidade do mandante (hora_ogol), menos em SEM_HORA_OGOL;
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py);
  wiki_resultados_id(tp): a matriz do artigo em indonésio (2010/11);
- site_liga(tp), tm_calendario(tp): os jogos do site da PT Liga Indonesia (data, placar, número do jogo) e o calendário do
  transfermarkt (data, rodada), gravados pelo site_liga.py (2010/11 e 2011/12; o transfermarkt só 2011/12).
"""
from __future__ import annotations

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
from clubes_idn import CLUBES, clube  # noqa: E402
from explicacoes import OGOL_CORRIGE, SEM_DATA_RODADA  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "idn-1"
# Hora: o ogol dá a de Brasília (com o horário de verão de antes de 2019); vai no fuso da cidade do mandante
# (clubes_idn.CLUBES; hora_ogol). Só 2009/10 e 2019 têm hora do ogol no pacote. Conferida em 24/12/2026:
# - 2019: com o transfermarkt (data/cache/tm-idn-1/2018.html, hora da Europa Central), 274 dos 299 jogos casados com
#   hora nas duas fontes (92%) dão a mesma hora em UTC; os outros diferem quase sempre em 1 h ou 3 h. Ex.: PSS Sleman x
#   Arema (15/05/2019), ogol 10:30, transfermarkt 3:30 PM, 20:30 em Sleman (WIB);
# - 2009/10 (SEM_HORA_OGOL): não bate. Com as súmulas do site da liga (liga-indonesia.co.id no Internet Archive,
#   data/cache/arquivo-idn-1/, "KICK OFF TIME") ficam iguais em UTC só 11 de 28 (10 lendo a súmula na hora da
#   cidade); com o calendário oficial (a mesma cópia, coluna JAM), 76 de 180. As diferenças vão de 30 min a 3h30, sem
#   regra. Ex.: Persela Lamongan x Pelita Jaya (11/10/2009), ogol 07:00 (16:00 em Lamongan), súmula 19:00. A hora
#   desta temporada fica vazia, como na uzb-1 (UZB1-020).
SEM_HORA_OGOL = {"2009/10"}
# fuso pela província (CLUBES): WITA (UTC+8) em Bali, Sulawesi, Kalimantan Oriental e do Sul e Nusa Tenggara; WIT
# (UTC+9) em Papua e nas Molucas; WIB (UTC+7) no resto (Sumatra, Java, Kalimantan Ocidental e Central)
_WITA = ("Bali", "Sulawesi", "Kalimantan Oriental", "Kalimantan do Sul", "Kalimantan do Norte", "Nusa Tenggara")
_WIT = ("Papua", "Molucas")
# clubes com todos os jogos anulados que a página não marca um a um
ANULADOS: dict[str, set] = {}
# onde a lista das rodadas e a tabela de confrontos dão placares diferentes para o mesmo jogo, fica o da tabela de
# confrontos (1998/99: Medan Jaya x Persiraja e PSIM x Persikota; com ela, as tabelas dos grupos fecham)
CRUZADA_PRIMEIRO = {"1998/99"}
# "Round 1" e "Round 2" são os turnos, não as rodadas (1990/92): a rodada fica vazia
TURNOS = {"1990/92"}
# o rótulo do seletor do ogol que não é a temporada ("2019/20" é a Liga 1 de 2020)
OGOL_ROTULO = {"2020": "2019/20"}
DESEMPATE = re.compile(r"(?i)^championship play-?off")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_idn.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Ahmad Radi 3. Att: 5,000]" -> (5000, "[Ahmad Radi 3]")."""
    m = re.search(r"[;,.]?\s*att\s*:\s*([\d,.]+)", autores or "", flags=re.I)
    if not m:
        return None, autores
    n = int(re.sub(r"\D", "", m.group(1)) or 0) or None
    resto = (autores[:m.start()] + autores[m.end():]).strip()
    return n, ("" if re.fullmatch(r"\[\s*\]?", resto) else resto)


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "perna": None, "secao": "", "bloco": "",
         "gols": [], "cartoes": [], "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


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
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"]) if tp not in TURNOS else None
        desempate = bool(DESEMPATE.match(j["secao"]) or DESEMPATE.match(j["bloco"]))
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate else None
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"),
                           perna=j.get("perna"), fase="Desempate do título" if desempate else "Liga",
                           pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                           prorrogacao=bool(pen) or bool(re.search(r"(?i)\baet\b", j["obs"]))))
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
        if tp in CRUZADA_PRIMEIRO and mesmo and not j.get("awd"):   # fica o placar da tabela de confrontos
            j["obs"].append(f"placar da tabela de confrontos da RSSSF, que fecha a tabela do grupo (a lista da rodada dá "
                            f"{j['gm']}-{j['gv']})")
            j.update(gm=placar[0], gv=placar[1])
            continue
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
        # (a posição que volta um só, "6., 5.", 2017: a ordem do desempate, a mesma tabela)
        volta = (x["pos"] or 0) < ant and not ((x["pos"] or 0) == ant - 1 and x["pos"] != 1)
        if not brutas or volta or x["secao"] != brutas[-1][-1]["secao"]:
            if not (brutas and x["pos"] == ant + 1 and x["bloco"] == brutas[-1][-1]["bloco"]):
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
    rot = OGOL_ROTULO.get(tp, tp)
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")) if e["rotulo"] == rot]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def fuso(clube_: str) -> str:
    """O fuso da cidade do clube (a província em clubes_idn.CLUBES)."""
    prov = CLUBES[clube_][1]
    if prov.startswith(_WIT):
        return "Asia/Jayapura"
    return "Asia/Makassar" if prov.startswith(_WITA) else "Asia/Jakarta"


def hora_ogol(tp: str, data: str | None, hora: str | None, mandante: str) -> str | None:
    """A hora do ogol na hora da cidade do mandante (hora_local); vazia nas temporadas de SEM_HORA_OGOL."""
    return None if tp in SEM_HORA_OGOL else hora_local(data, hora, fuso(mandante))


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not FASE_OGOL.match(o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=hora_ogol(tp, o["data"], o.get("hora"), m),
                           rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)


def wiki_resultados_id(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados_id(tp)


def site_liga(tp: str) -> dict[tuple[str, str], dict]:
    """(mandante, visitante) -> {"np", "data", "gm", "gv"} do site da PT Liga Indonesia (site_liga.py; 2010/11 e
    2011/12)."""
    arq = DADOS / "site_liga" / f"{tp.replace('/', '-')}.json"
    if not arq.exists():
        return {}
    saida = {}
    for x in json.loads(arq.read_text(encoding="utf-8")):
        k = (_c(x["m"], tp), _c(x["v"], tp))
        assert k not in saida, (tp, k)
        saida[k] = x
    return saida


def tm_calendario(tp: str) -> dict[tuple[str, str], dict]:
    """(mandante, visitante) -> {"data", "gm", "gv", "rodada"} do calendário do transfermarkt (site_liga.py; 2011/12)."""
    s = {"2011/12": 2011}.get(tp)
    arq = DADOS / "transfermarkt" / f"calendario_{s}.json"
    if not s or not arq.exists():
        return {}
    return {(_c(x["m"], tp), _c(x["v"], tp)): x for x in json.loads(arq.read_text(encoding="utf-8"))}
