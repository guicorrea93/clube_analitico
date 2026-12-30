"""Jogos e tabelas de cada fonte da liga jordaniana, já com o nome de exibição dos clubes (clubes_jor.py). A temporada é
a da lista de campeões da RSSSF ("1980", "1991/92", "2020/21").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a copa, a supercopa, o Shield, a 2ª
  divisão ficam fora; ler_rsssf.py), juntando os das rodadas (com a data) e os da tabela de confrontos (sem a data, 1980
  a 1990): o jogo da tabela de confrontos que tem o mesmo mando e o mesmo placar de um jogo das rodadas é o mesmo jogo;
  os outros entram sem a data. O jogo de desempate do título ("Championship Playoff": 1972, 1977, 1996/97, 2011/12) fica
  na fase "Desempate do título", com os pênaltis. Os abandonados sem placar dado e os anulados ficam de fora;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" tem menos), com as notas entre
  colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (só algumas temporadas; só a liga; sem os sem placar), com a hora passada para a
  de Amã (_hora);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py);
- soccerway(tp): os jogos da página de resultados do Soccerway (soccerway.py; 2010/11 a 2012/13, pendências de fonte de
  25/12/2026).

D-228 (25/12/2026): o jogo sob um cabeçalho com intervalo de datas na RSSSF ("Round 1 [Apr 20-22]", 1998 e 1999) leva
"entre" (os dois dias) e a nota "data entre ..."; a data do 1º dia fica só por dentro (ordem dos jogos e ids).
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
import soccerway as sw  # noqa: E402
import wiki  # noqa: E402
from clubes_jor import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE, SEM_DATA_RODADA  # noqa: E402

sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "jor-1"


def _hora(data: str | None, hora: str | None) -> str | None:
    """Hora do ogol (a de Brasília) na hora da Jordânia (Asia/Amman, UTC+3 desde 2022). Decisão de 24/12/2026: converter.

    Prova: o Soccerway (feed da página de resultados, início em UTC) dá a mesma hora em UTC em 174 de 174 jogos (90 de
    2024/25, de setembro a abril; 84 de 2025/26; Ma'an x Al-Sareeh 26/10/2024: ogol "13:45", 16:45 UTC, 19:45 em Amã). O
    transfermarkt bate em 177 de 260; nos outros, quase todos de março a outubro de 2024/25, fica 1 h antes (o mesmo erro
    nos jogos em que o Soccerway bate com o ogol). As 266 horas convertidas ficam entre 16:00 e 22:00 (antes, entre
    10:00 e 16:00).
    """
    return hora_local(data, hora, "Asia/Amman")
DESEMPATE = re.compile(r"(?i)^championship play-?off")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_jor.REGRAS)")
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
    if tp not in ler_rsssf.ARQUIVO:   # 1945 a 1966, 1992/93, 1994/95: sem página na RSSSF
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
        publico, autores = _publico(j.get("autores", ""))
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        desempate = bool(DESEMPATE.match(j["secao"]) or DESEMPATE.match(j["bloco"]))
        pen = re.search(r"(\d+)-(\d+)\s*pen", j["obs"]) if desempate else None
        # D-228 (25/12/2026): o jogo da rodada com intervalo de datas ("Round 1 [Apr 20-22]") guarda o 1º dia só para a
        # ordem dos jogos; o pacote grava a data vazia, com a nota (importar.py)
        ent = j.get("entre")
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico, entre=ent,
                           obs=[ler_rsssf.entre(*ent)] if ent else [],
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
    eds = [e for e in json.loads((DADOS / "ogol" / "edicoes.json").read_text(encoding="utf-8")) if e["rotulo"] == tp]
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
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=_hora(o["data"], o.get("hora")), rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if FASE_OGOL.match(o.get("fase") or "") and o.get("gols_mandante") is None]


def soccerway(tp: str) -> list[dict]:
    """Os jogos da liga na página de resultados do Soccerway (soccerway.py: 2010/11, 2011/12 e 2012/13, só os ~103
    últimos de cada temporada), sem a "Play Out" (repescagem ou desempate do título), com a data de Amã e a rodada."""
    saida = []
    for o in sw.jogos(tp):
        if "play" in o["fase"].lower() or o["gm"] is None:
            continue
        rod = re.search(r"(\d+)", o["rodada"] or "")
        saida.append(_novo(_c(o["mandante"], tp), _c(o["visitante"], tp), o["gm"], o["gv"], o["data"], "Soccerway",
                           f"soccerway:{o['id']}", rodada=int(rod.group(1)) if rod else None))
    return saida


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)


# artilheiros (D-75; 2º parecer da revisão, 30/12/2026): a lista "Topscorers" da RSSSF e o top_goalscorer da Wikipédia en
TOPO_RSSSF = re.compile(r"(?im)^\s*top ?scorers?\s*:?\s*$")
LINHA_ART = [   # "14 Sahil Ghazawy (Hussein)"; "1. Bassam Al-Khatib (Al-Ahly)   22"; "Jeris Tadros (Al Faysali)   19 goals"
    re.compile(r"^\s*(?P<g>\d+)\s+(?P<n>[A-Za-z][^()]*?)\s*\((?P<c>[^)]+)\)\s*$"),
    re.compile(r"^\s*\d+\.\s+(?P<n>[A-Za-z][^()]*?)\s*\((?P<c>[^)]+)\)\s+(?P<g>\d+)\s*$"),
    re.compile(r"^\s*(?P<n>[A-Za-z][^()]*?)\s*\((?P<c>[^)]+)\)\s+(?P<g>\d+)\s*(goals)?\s*$"),
]


def rsssf_artilheiro(tp: str) -> tuple[str, str, int] | None:
    """O 1º da lista "Topscorers" da página da RSSSF: (jogador, clube como a página escreve, gols); None sem a lista ou com
    o 1º lugar dividido (a linha de baixo sem número, ou com os mesmos gols)."""
    t = ler_rsssf.texto(tp)
    m = TOPO_RSSSF.search(t)
    if not m:
        return None
    linhas = [ln for ln in t[m.end():].lstrip("\n").split("\n\n")[0].splitlines() if ln.strip()]
    lidas = []
    for ln in linhas[:2]:
        x = next((r.match(ln) for r in LINHA_ART if r.match(ln)), None)
        if x is None:   # "   Wqalid al-Shakran (Ramtha)": o mesmo número do de cima
            lidas.append(None)
            continue
        lidas.append((x.group("n").strip(), x.group("c").strip(), int(x.group("g"))))
    if not lidas or lidas[0] is None:
        return None
    if len(lidas) > 1 and (lidas[1] is None or lidas[1][2] == lidas[0][2]):
        return None
    return lidas[0]


def wiki_artilheiro(tp: str) -> tuple[str, str, int] | None:
    """O top_goalscorer do artigo da temporada na Wikipédia en: (jogador, clube de exibição ou "", gols); None sem o campo
    ou com mais de um jogador."""
    t = wiki._texto(tp)
    m = re.search(r"(?ims)^\s*\|\s*top_goalscorer\s*=\s*(.*?)(?=^\s*\||^\s*\}\}|\Z)", t)
    if not m:
        return None
    s = re.split(r"\s\|\s*\w+\s*=", m.group(1).replace("\n", " "))[0]   # o campo seguinte na mesma linha
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|<ref.*$", "", s)
    s = re.sub(r"\{\{flagicon\|[^}]*\}\}|<br\s*/?>|&nbsp;|'''", " ", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>", " ", s)
    g = re.search(r"(\d+)\s*goals", s)
    nome = s.split("(")[0].strip(" ,")
    if not g or not nome or "," in nome:
        return None
    cl = re.search(r"\(([^()]*?)\s*(?:-\s*\d|\)|\d)", s)
    c = clube(cl.group(1).strip(" -"), tp) if cl else None
    return re.sub(r"\s+", " ", nome).strip(), c or "", int(g.group(1))


def _chave_jogador(nome: str) -> str:
    import unicodedata
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"['`´]", "", s)
    partes = [re.sub(r"^(al|el)[\s-]+", "", p) for p in re.split(r"\s+(?=\S)", s.replace("-", " - "))]
    s = re.sub(r"\b(al|el)\s+", "", " ".join(partes))
    return re.sub(r"[^a-z]", "", s)


def mesmo_jogador(a: str, b: str) -> bool:
    """A mesma pessoa em duas grafias da transliteração do árabe ("Khalid Alzaabi" e "Khalid al-Zaaby", "Arif Hussain" e
    "Aref Hussein"): a mesma inicial e 75% de semelhança sem o "Al-", os hífens e os apóstrofos. Só vale junto com os
    mesmos gols (artilheiro do importar.py)."""
    from difflib import SequenceMatcher
    x, y = _chave_jogador(a), _chave_jogador(b)
    if x and y and x.startswith("al") != y.startswith("al"):
        x, y = re.sub(r"^al", "", x), re.sub(r"^al", "", y)
    return bool(x) and bool(y) and x[0] == y[0] and SequenceMatcher(None, x, y).ratio() >= 0.75
