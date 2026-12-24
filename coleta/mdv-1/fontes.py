"""Jogos e tabelas de cada fonte da liga das Maldivas, já com o nome de exibição dos clubes (clubes_mdv.py). A temporada
é a da lista de campeões da RSSSF ("2003", "2019/20").

- trechos(tp): as linhas da página da RSSSF de cada fase da edição (edicoes.FASES);
- rsssf_fase(tp, f, linhas): os jogos e as tabelas do trecho da fase: os jogos com a fase, a rodada ("Round 8") e o
  jogo dado ("awd", com o placar de campo quando a nota dá: "abandoned at 1-0"); as tabelas em blocos, na ordem (a
  última é a final); a tabela de confrontos de 2025/26;
- ogol(tp): os jogos do calendário do ogol (de 2017 em diante; o rótulo do ogol vira a temporada em
  ogol/edicoes.json);
- wiki_tabela(tp, fase), wiki_resultados(tp), wiki_caixas(tp): a tabela, a matriz de resultados e as caixas de jogo do
  artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_mdv import clube  # noqa: E402
from edicoes import FASES  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402
from ogol import hora_local  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "mdv-1"
FASE_OGOL = re.compile(r"^(R\d+|C|1F|2F|G[A-Z]?)$")
# Hora: o ogol dá a de Brasília; vai no fuso das Maldivas (hora_local, +8 h). Conferida em 24/12/2026 com as 105 caixas
# de jogo da Wikipédia de 2025/26 (todos os jogos no Estádio Nacional, às 16:00 ou às 21:00): dos 90 jogos com hora no
# ogol, 71 batem depois da conversão (0 sem ela). Os outros 19 têm hora quebrada no ogol (05:17, 07:50, 13:01, 13:59 e
# um 06:00) e saem: fica só a hora convertida que cai num dos dois horários da liga.
HORAS_MDV = {"16:00", "21:00"}


def _hora(data: str | None, hora: str | None) -> str | None:
    h = hora_local(data, hora, "Indian/Maldives")
    return h if h in HORAS_MDV else None


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_mdv.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "secao": "", "gols": [], "cartoes": [], "obs": [],
         "awd": False, "campo": None}
    j.update(extra)
    return j


def trechos(tp: str) -> list[tuple[dict, list[str]]]:
    """[(fase, linhas do trecho)] na ordem de edicoes.FASES[tp]; o "ini" é procurado a partir do começo da fase
    anterior e o "fim", depois do "ini"; as linhas de índice com "|" não contam."""
    linhas = ler_rsssf.texto(tp).split("\n")
    saida, de = [], 0
    ok = lambda k, rx: re.match(rx, linhas[k].strip()) and "|" not in linhas[k]
    for f in FASES[tp]:
        cands = [k for k in range(de, len(linhas)) if ok(k, f["ini"])]
        i = cands[f.get("n", 1) - 1]
        j = next(k for k in range(i + 1, len(linhas)) if ok(k, f["fim"]))
        saida.append((f, linhas[i:j]))
        de = i
    return saida


def _blocos(tp: str, trecho: list[str], p: dict) -> list[list[dict]]:
    """As tabelas do trecho em blocos, na ordem (a última é a final). Duas linhas seguidas (ou separadas só por linhas
    "- - -") são da mesma tabela."""
    blocos: list[list[dict]] = []
    for x in p["tabelas"]:
        ant = blocos[-1] if blocos else None
        entre = trecho[ant[-1]["_linha"]:x["_linha"] - 1] if ant else []
        if ant and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and (x["pos"] != 1 or x.get("empatado")):
            ant.append(x)
        else:
            blocos.append([x])
    saida = []
    for t in blocos:
        t = [dict(x, clube=_c(x["nome"], tp), obs=re.sub(r"\[[^\]]*\]", "", x["obs"]).strip(), obs_bruta=x["obs"]) for x in t]
        clubes = [x["clube"] for x in t]
        assert len(set(clubes)) == len(clubes), (tp, clubes)   # duas grafias no mesmo clube: regra errada
        saida.append(t)
    return saida


def rsssf_fase(tp: str, f: dict, trecho: list[str]) -> dict:
    """{"jogos": [...], "tabelas": [[...]], "cruzada": [...]} do trecho da fase f."""
    p = ler_rsssf.pagina(tp, trecho)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    jogos = []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        jogos.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                           autores=j.get("autores", ""), obs_fonte=j["obs"], secao=j["secao"], awd=j.get("awd", False),
                           campo=j.get("campo"), fase=f["fase"],
                           prorrogacao=bool(re.search(r"(?i)\baet\b", j["obs"]))))
    cruz = [dict(_novo(_c(x["mandante"], tp), _c(x["visitante"], tp), x["gm"], x["gv"], None, "RSSSF", fid,
                       fase=f["fase"])) for c in p["cruzadas"] for x in c]
    return {"jogos": jogos, "tabelas": _blocos(tp, trecho, p), "cruzada": cruz}


def edicoes_ogol() -> list[dict]:
    arq = DADOS / "ogol" / "edicoes.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


def _ogol_bruto(tp: str) -> list[dict]:
    eds = [e for e in edicoes_ogol() if e["temporada"] == tp and e.get("jogos")]
    return json.loads((DADOS / "ogol" / f"{eds[0]['id']}.json").read_text(encoding="utf-8")) if eds else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if not FASE_OGOL.match(o.get("fase") or "") or o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], o["data"], "ogol", f"ogol:{o['id']}",
                           hora=_hora(o["data"], o.get("hora")), hora_ogol=o.get("hora") or "", rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def wiki_tabela(tp: str, fase: int = 1) -> list[dict]:
    return wiki.tabela(tp, fase)


def wiki_tabelas(tp: str) -> list[list[dict]]:
    return wiki.tabelas(tp)


def wiki_resultados(tp: str) -> list[tuple[str, str, int, int]]:
    return wiki.resultados(tp)


def wiki_caixas(tp: str) -> list[dict]:
    return wiki.caixas(tp)
