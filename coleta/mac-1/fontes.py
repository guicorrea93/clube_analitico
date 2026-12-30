"""Jogos e tabelas de cada fonte da liga de Macau, já com o nome de exibição dos clubes (clubes_mac.py). A temporada é a
da edição ("2000/01", "2007/08", "2009", "2024").

- trechos(tp): as linhas da página da RSSSF de cada fase da edição (edicoes.FASES);
- rsssf_fase(tp, f, linhas): os jogos e as tabelas do trecho da fase: os jogos com a fase, o grupo, a rodada ("Round
  8"), a data (ou a nota da data vaga, "[Dec 2,3]"), o jogo dado ("awd") e o resultado sem placar ("lt", "bt", "drw":
  o vencedor, ou o empate, sem os gols); as tabelas em blocos, na ordem (a última é a final);
- ogol(tp): os jogos do calendário do ogol (de 2007/08 em diante; o rótulo do ogol é um ano só: "2008" é a 2007/08, os
  outros são o ano da edição); as datas de janeiro a junho de 2007 da edição 2007/08 são de 2008 (o ogol erra o ano de
  4 jogos: os jogos da 5ª rodada, de 05/01/2008, vêm com 2007) e a data "0000-00-00" (2014) fica vazia;
- wiki_tabelas(tp), wiki_resultados(tp), wiki_caixas(tp): as tabelas, as matrizes de resultados e as caixas de jogo do
  artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_mac import clube  # noqa: E402
from datas_rsssf import MES_RX, MESES, mes_dia  # noqa: E402
from edicoes import FASES  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "mac-1"


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_mac.REGRAS)")
    return c


def _novo(m, v, gm, gv, data, fonte, fonte_id, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": fonte,
         "fonte_id": fonte_id, "autores": "", "obs_fonte": "", "secao": "", "gols": [], "cartoes": [], "obs": [],
         "awd": False, "campo": None, "sem_placar": None, "vencedor": None, "data_nota": ""}
    j.update(extra)
    return j


def trechos(tp: str) -> list[tuple[dict, list[str]]]:
    """[(fase, linhas do trecho)] na ordem de edicoes.FASES[tp]; o "ini" é procurado a partir do começo da fase
    anterior e o "fim", depois do "ini"; as linhas com "|" (o índice das fases) não contam."""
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
    """As tabelas do trecho em blocos, na ordem (a última é a final). Linhas seguidas (ou separadas só por linhas
    "- - -") são da mesma tabela; a linha da posição 1 abre outra."""
    blocos: list[list[dict]] = []
    for x in p["tabelas"]:
        ant = blocos[-1] if blocos else None
        entre = trecho[ant[-1]["_linha"]:x["_linha"] - 1] if ant else []
        if ant and all(re.fullmatch(r"[\s-]*", l) for l in entre) and len(entre) <= 2 and x["pos"] != 1:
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
    """{"jogos": [...], "tabelas": [[...]]} do trecho da fase f."""
    p = ler_rsssf.pagina(tp, trecho)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    jogos = []
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        venc = None
        if j["sem_placar"] == "bt":
            venc = m
        elif j["sem_placar"] == "lt":
            venc = v
        jogos.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, rodada=int(rod.group(1)) if rod else None,
                           autores=j.get("autores", ""), obs_fonte=j["obs"], secao=j["secao"], awd=j.get("awd", False),
                           campo=j.get("campo"), fase=f["fase"], grupo=f.get("grupo", ""), linha=j["linha"],
                           sem_placar=j["sem_placar"], vencedor=venc, data_nota=j.get("data_nota") or "",
                           prorrogacao=bool(re.search(r"(?i)\baet\b", j["obs"]))))
    return {"jogos": jogos, "tabelas": _blocos(tp, trecho, p)}


# Regras comuns da Ásia (recado da revisão de 30/12/2026). Os jogos de data vaga já ficavam sem data (e, na ordem dos
# ids, no fim da rodada): a D-228 só padroniza a nota; a D-246 devolve o dia, que fica fora da ordem (data_ordem).
_INTERVALO = re.compile(rf"^\[\s*{MES_RX}(?![a-z])\.?\s+(\d{{1,2}})(?!\d)\s*(?:,|-)\s*(?:{MES_RX}(?![a-z])\.?\s+)?"
                        r"(\d{1,2})(?!\d)\s*\??\s*\]$", re.I)
INCERTO = re.compile(rf"^\[\s*{MES_RX}(?![a-z])\.?\s+\d{{1,2}}\s*\?\s*\]$", re.I)
_ABD = re.compile(rf"^\s*({ler_rsssf.NOME})\s+abd\s+({ler_rsssf.NOME})(?:\s{{2,}}|\s*\[|\s*$)")


def dia(texto: str, tp: str) -> str:
    """O dia de "[Feb 8?]" ou "[Dec 2]" (o ano pela temporada, ler_rsssf.ano_da_data)."""
    mes, d, ano = mes_dia(texto.replace("?", ""))
    return datetime.date(ano or ler_rsssf.ano_da_data(mes, tp), mes, d).isoformat()


def intervalo(texto: str, tp: str) -> tuple[str, str] | None:
    """D-228: o 1º e o último dia de "[Dec 2,3]", "[Mar 3,4?]", "[Jan 27-29]" ou "[Feb 15-18]"; None quando não é um
    intervalo ("[Dec]", "[dates?]": ficam como estão)."""
    m = _INTERVALO.match((texto or "").strip())
    if not m:
        return None
    d1 = dia(f"[{m.group(1)} {m.group(2)}]", tp)
    mes2 = MESES[(m.group(3) or m.group(1)).lower()[:3]]
    try:
        d2 = datetime.date(int(d1[:4]) + (1 if mes2 < int(d1[5:7]) else 0), mes2, int(m.group(4))).isoformat()
    except ValueError:
        return None
    return (d1, d2) if d2 > d1 else None


def entre(d1: str, d2: str) -> str:
    """A nota da D-228: "data entre 2 e 3/12 (a página dá só o intervalo)"; "30/09 e 01/10" se o mês muda."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo)"


def inicio_suspenso(tp: str, j: dict) -> str | None:
    """D-259: o dia do "abd" do mesmo par, antes do jogo completado ("[remaining 53']"), no trecho da fase do jogo; o
    leitor (ler_rsssf.pagina) deixa o "abd" fora dos jogos."""
    achado = None
    for f, linhas in trechos(tp):
        if (f["fase"], f.get("grupo", "")) != (j["fase"], j["grupo"]):
            continue
        data = None
        for l in linhas:
            s = l.strip()
            if s.startswith("[") or re.match(r"(?i)^round", s):
                d = ler_rsssf._data(s, tp)
                if d or ler_rsssf._vaga(s):
                    data = d
                continue
            m = _ABD.match(l)
            if m and data and j["data"] and data < j["data"] and \
                    (clube(m.group(1).strip(), tp), clube(m.group(2).strip(), tp)) == (j["mandante"], j["visitante"]):
                achado = data
    return achado


def edicoes_ogol() -> list[dict]:
    """[{"id", "rotulo", "temporada"}] do índice do ogol; a temporada sai do rótulo ("2008" é a 2007/08)."""
    arq = DADOS / "ogol" / "edicoes.json"
    eds = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
    for e in eds:
        e["temporada"] = "2007/08" if e["rotulo"] == "2008" else e["rotulo"]
        e["jogos"] = (DADOS / "ogol" / f"{e['id']}.json").exists()
    return eds


def _ogol_bruto(tp: str) -> list[dict]:
    eds = [e for e in edicoes_ogol() if e["temporada"] == tp and e["jogos"]]
    return json.loads((DADOS / "ogol" / f"{eds[0]['id']}.json").read_text(encoding="utf-8")) if eds else []


def ogol(tp: str) -> list[dict]:
    saida = []
    for o in _ogol_bruto(tp):
        if o.get("gols_mandante") is None:
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        data = o["data"] if o.get("data") and not o["data"].startswith("0000") else None
        obs = []
        if tp == "2007/08" and data and data < "2007-07-01":   # o ano errado do ogol na 5ª rodada
            data = str(int(data[:4]) + 1) + data[4:]
            obs.append(f"data do ogol corrigida de {o['data']} para {data} (o ano errado)")
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"], data, "ogol", f"ogol:{o['id']}",
                           hora=o.get("hora"), rodada=o.get("rodada"), secao=o.get("fase"), obs=obs))
    return saida


def wiki_tabelas(tp: str) -> list[list[dict]]:
    return wiki.tabelas(tp)


def wiki_resultados(tp: str) -> list[tuple[str, str, int, int]]:
    return wiki.resultados(tp)


def wiki_caixas(tp: str) -> list[dict]:
    return wiki.caixas(tp)
