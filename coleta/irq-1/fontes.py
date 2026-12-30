"""Jogos e tabelas de cada fonte da liga iraquiana, já com o nome de exibição dos clubes (clubes_irq.py). A temporada é a
escrita ("1974/75"; "2020" é a temporada curta de janeiro a junho de 2020).

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a copa, a supercopa, os torneios, a 2ª
  divisão, as ligas do Curdistão e a repescagem ficam fora; ler_rsssf.py), juntando os das rodadas (com a data) e os da
  tabela de confrontos (sem a data): o jogo da tabela de confrontos que tem o mesmo mando e o mesmo placar de um jogo
  das rodadas é o mesmo jogo; os outros entram sem a data. Os abandonados sem placar dado e os anulados ficam de fora;
  1993/94: os jogos da linha "Babil/Iraq U-19" marcados com "*" são da seleção sub-19;
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" e a "Table after round 46"
  têm menos), com as notas entre colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (2018/19 em diante; só a liga: R1, R2... ou a fase única "C"; sem os sem placar),
  com a hora passada para a de Bagdá (_hora);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py);
  wiki_todas(tp): as matrizes de todos os grupos (parte 2);
- tm_gols(tp): as rodadas do transfermarkt com os autores dos gols (baixar_tm_gols.py; pendência de fonte de 25/12/2026).
Nos jogos da RSSSF, "varios_dias" leva os dias do cabeçalho de vários dias (D-228) e "mando_nb", o mando dito pela página
(1979/80 e 1989/90).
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
from clubes_irq import clube  # noqa: E402
from explicacoes import NO_FIM, OBS_RSSSF, OGOL_CORRIGE  # noqa: E402

sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "irq-1"


def _hora(data: str | None, hora: str | None) -> str | None:
    """Hora do ogol (a de Brasília) na hora do Iraque (Asia/Baghdad, UTC+3). Decisão de 24/12/2026: converter.

    Prova: o Soccerway (feed da página de resultados, início em UTC) dá a mesma hora em UTC em 88 de 89 jogos de
    2025/26 (abril e maio de 2026; Newroz x Al-Minaa 13/04/2026: ogol "11:00", 14:00 UTC, 17:00 em Bagdá). O
    transfermarkt bate em 234 de 367; nos outros, quase todos de março a outubro, fica 1 h antes (o mesmo erro nos jogos
    em que o Soccerway bate com o ogol). As 371 horas convertidas ficam entre 15:00 e 23:15 (antes, entre 09:00 e 17:15).
    """
    return hora_local(data, hora, "Asia/Baghdad")
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8)")
FASE_OGOL = re.compile(r"^(R\d+|C|1F)$")


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_irq.REGRAS)")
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
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=j.get("rodada") or (int(rod.group(1)) if rod else None), autores=autores,
                           obs_fonte=j["obs"], secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False),
                           campo=j.get("campo"), perna=j.get("perna"), varios_dias=j.get("varios"),
                           mando_nb=j.get("mando_nb", False), obs=list(j.get("notas", []))))
        saida[-1]["no_fim"] = (tp, m, v, j["data"]) in NO_FIM
        nota = OBS_RSSSF.get((tp, m, v, j["data"]))
        if nota:
            saida[-1]["obs"].append(nota)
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
            if x.get("sub19"):   # 1993/94: o jogo da seleção sub-19, que ocupava a vaga do Babil
                m, v = ("Iraq U-19" if m == "Babil" else m), ("Iraq U-19" if v == "Babil" else v)
            cruz.append(dict(x, m=m, v=v, triangular=triangular, usado=False))
    livres = list(saida)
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
                               awd=x.get("awd", False), cruzada=True, no_fim=(tp, x["m"], x["v"], None) in NO_FIM))
    for j in saida:   # a data de antes da janela nova (ler_rsssf.JANELA_ANTES): só para a ordem e os ids
        if j["data"] and (tp, j["data"]) in ler_rsssf.ORDEM:
            j["data_ordem"] = ler_rsssf.ORDEM[(tp, j["data"])]
    return saida


# "NB: eventually no teams were relegated" (2006/07), "NB: eventually no relegation took place" (2008/09): a tabela marca
# "Relegated", mas ninguém caiu (revisão de 30/12/2026, IRQ1-001)
SEM_QUEDA = re.compile(r"(?i)^NB:.*\b(eventually no (teams were |clubs were )?relegat\w*|no relegation took place)")


def sem_rebaixamento(tp: str) -> str | None:
    """O "NB" da página da RSSSF que diz que no fim ninguém caiu (o texto), ou None."""
    for l in ler_rsssf.texto(tp).split("\n"):
        m = SEM_QUEDA.match(l.strip())
        if m:
            return l.strip()[4:].strip()
    return None


def rebaixados_repescagem(tp: str) -> dict[str, str]:
    """Quem perdeu a repescagem (Promotion/Relegation Playoff) e caiu, pelo "NB: X promoted, Y relegated" logo depois dos
    jogos dela (2020/21, 2024/25, 2025/26; o "elegated" de 2020/21 é erro de digitação da página): clube -> o trecho da
    página. Revisão de 30/12/2026, IRQ1-002 (antes, a linha "Relegation Playoff" da tabela não era lida)."""
    saida, na_rep = {}, False
    for l in ler_rsssf.texto(tp).split("\n"):
        s = l.strip()
        if re.match(r"(?i)^(promotion/)?relegation play-?off\s*$", s):
            na_rep = True
            continue
        if na_rep and s.startswith("NB:"):
            for parte in s[3:].split(","):
                m = re.match(r"^\s*(.+?)\s+r?elegated\s*$", parte)
                if m:
                    nome = re.sub(r"\s*\([^)]*\)", "", m.group(1)).strip()
                    c = clube(nome, tp)
                    if c is None:
                        raise SystemExit(f"{tp}: rebaixado da repescagem sem clube: {nome!r}")
                    saida[c] = re.sub(r"\s+", " ", parte.strip())
            na_rep = False
        elif na_rep and s and not s.startswith("[") and not re.match(r"(?i)^(first|second) leg", s) and \
                not re.search(r"\d\s*-\s*\d", s) and s[:1].isupper() and not s.startswith("NB"):
            na_rep = False   # outra seção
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


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)


def wiki_todas(tp: str) -> list[dict[tuple[str, str], tuple[int, int]]]:
    """As matrizes de todos os grupos do artigo da temporada (parte 2: pares com o mesmo mando nos dois jogos)."""
    return wiki.todas(tp)


def tm_gols(tp: str) -> list[dict]:
    """Jogos das rodadas do transfermarkt ({rodada, data, m, v, gm, gv, tm_id, lances}; baixar_tm_gols.py), com o nome do
    transfermarkt. O saison_id é o ano em que a temporada começa (2024 = 2024/25)."""
    if "/" not in tp:
        return []
    arq = DADOS / "transfermarkt" / f"gols_{tp[:4]}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
