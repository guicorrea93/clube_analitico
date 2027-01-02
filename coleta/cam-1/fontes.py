"""Jogos e tabelas de cada fonte da liga cambojana, já com o nome de exibição dos clubes (clubes_cam.py). A temporada é
a da lista de campeões da RSSSF ("2009", "2023/24").

- rsssf_jogos(tp): jogos da página da RSSSF da temporada que são da 1ª divisão (a Hun Sen Cup, a League Cup, a Super
  Cup, a Second League / League 2 e a repescagem de acesso ficam fora; ler_rsssf.py). Os abandonados sem o resultado
  mantido ficam de fora (o jogo de novo, "[replay]", entra);
- rsssf_tabelas(tp): a tabela final da liga (a de mais jogos da página; a "Halfway Table" tem menos), com as notas entre
  colchetes tiradas da observação;
- ogol(tp): jogos do calendário do ogol (de 2010 em diante; sem os sem placar). O rótulo do ogol não é sempre a
  temporada da RSSSF ("2023" é a 2023/24, "2025" é a 2024/25: OGOL_ROTULO);
- wiki_tabela(tp), wiki_resultados(tp): a tabela e a matriz de resultados do artigo da temporada na Wikipédia (wiki.py).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_cam import clube  # noqa: E402
from explicacoes import OGOL_CORRIGE  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "cam-1"
MATA_MATA = re.compile(r"(?i)^(quarter|semi|final(?! (table|standings))|third place|first round|1/8|championship playoff)")
# o rótulo do seletor do ogol -> a temporada da RSSSF (pelas datas dos jogos: "2023" vai de 05/08/2023 a 12/05/2024)
OGOL_ROTULO = {"2023": "2023/24", "2025": "2024/25"}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_cam.REGRAS)")
    return c


def _publico(autores: str) -> tuple[int | None, str]:
    """"[Khim Borey 21. Att: 5,000]" -> (5000, "[Khim Borey 21]")."""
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
    if tp not in ler_rsssf.ARQUIVO:
        return []
    p = p or ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for j in p["jogos"]:
        if j["fora"] or re.search(r"(?i)annulled", j["obs"] + j.get("autores", "")):
            continue
        if re.search(r"(?i)abandoned", j["obs"]) and not j.get("awd") and not re.search(r"(?i)result stood", j["obs"]):
            continue
        if not todos and (MATA_MATA.match(j["secao"]) or MATA_MATA.match(j["bloco"])):
            continue
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        publico, autores = _publico(j.get("autores", ""))
        nota = ""
        if re.search(r"(?i)\b(during this match|died|hospital)\b", autores):   # a nota no lugar dos autores (2010)
            nota, autores = autores.strip("[] "), ""
        if not publico:   # o público no título da rodada ("Final [Aug 21, National Olympic Stadium, Phnom Penh; att: 10,000]")
            publico = _publico(j["linha"])[0] if "att" in j["linha"].lower() else None
        rod = re.match(r"(?i)round\s+(\d+)", j["secao"])
        saida.append(_novo(m, v, j["gm"], j["gv"], j["data"], "RSSSF", fid, publico=publico,
                           rodada=int(rod.group(1)) if rod else None, autores=autores, obs_fonte=j["obs"],
                           secao=j["secao"], bloco=j["bloco"], awd=j.get("awd", False), campo=j.get("campo"), entre=j.get("entre"),
                           prorrogacao=bool(re.search(r"(?i)\baet\b", j["obs"]))))
        if nota:
            saida[-1]["obs"].append("RSSSF: " + nota)
        if j.get("mando_incerto"):
            saida[-1]["obs"].append("mando incerto (RSSSF: \"home/away unclear\")")
        if re.search(r"\(\d+-\d+\?\)", j["obs"] + j.get("autores", "")):
            saida[-1]["obs"].append("a RSSSF põe o placar em dúvida: " + re.search(r"\(\d+-\d+\?\)", j["obs"] + j.get("autores", "")).group(0))
    return saida


def rsssf_sem_placar(tp: str) -> list[dict]:
    """Os jogos da liga com o resultado sem placar (código comum a, 02/01/2027): "X bt Y" -> vit_m, "X lt Y" -> vit_v,
    "X drw Y" -> emp, gols vazios; a diferença de gols ("[by 2 goals]") vai para a observação. Marcados "novo": o id vai
    para o fim da temporada (os ids de antes não mudam)."""
    if tp not in ler_rsssf.ARQUIVO:
        return []
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    saida = []
    for x in ler_rsssf.pagina(tp)["sem_placar"]:
        if x["fora"] or MATA_MATA.match(x["secao"]) or MATA_MATA.match(x["bloco"]):
            continue
        m, v = _c(x["mandante"], tp), _c(x["visitante"], tp)
        esp = {"bt": "vit_m", "lt": "vit_v", "drw": "emp"}[x["res"]]
        venc = m if esp == "vit_m" else v if esp == "vit_v" else None
        dif = re.search(r"(?i)by (\d+) goals?", x["obs"])
        x = dict(x, linha=re.sub(r"\s+", " ", x["linha"]))
        obs = [f"vitória do {venc} sem placar conhecido (RSSSF: \"{x['linha']}\"; a página diz só quem venceu"
               + (f", por {dif.group(1)} gol(s) de diferença" if dif else "") + ")" if venc else
               f"empate sem placar conhecido (RSSSF: \"{x['linha']}\"; a página diz só que foi empate)"]
        data = x["data"]
        if not data and not x.get("entre") and x.get("incerto"):   # D-246: o dia com "?" fica, com a nota
            data = x["incerto"]
            obs.append(f"data incerta (a página: {data[8:]}/{data[5:7]}?)")
        saida.append(_novo(m, v, None, None, data, "RSSSF", fid, esp=esp, vencedor=venc, novo=True,
                           entre=x.get("entre"), secao=x["secao"], bloco=x["bloco"], obs=obs))
    return saida


def rsssf_dados_desistente(tp: str, liga: list[dict]) -> list[dict]:
    """Os jogos que faltam do clube que desistiu, dados pela nota da página (ler_rsssf.desistentes; 2008, RC5-652): "awd"
    com o placar dado, sem data; o mando é o contrário do jogo do par que a página tem (ela não diz o mando). Marcados
    "novo" e "lote_novo" 2: os ids vão para o fim da temporada, depois dos jogos sem placar (os ids de antes não mudam)."""
    fid = ler_rsssf.ARQUIVO[tp][:-5] if tp in ler_rsssf.ARQUIVO else ""
    saida = []
    for d in ler_rsssf.desistentes(tp):
        c = _c(d["clube"], tp)
        rivais = [_c(x, tp) for x in d["contra"]]
        if len(rivais) != d["n"]:
            raise SystemExit(f"{tp}: a nota do desistente dá {d['n']} jogos e {len(rivais)} adversários: {d['nota']!r}")
        for r_ in rivais:
            tem = [j for j in liga if j["fase"] == "Liga" and {j["mandante"], j["visitante"]} == {c, r_}]
            if len(tem) != 1:
                raise SystemExit(f"{tp}: {c} x {r_}: {len(tem)} jogo(s) na página (esperado 1 antes do jogo dado)")
            m, v = (r_, c) if tem[0]["mandante"] == c else (c, r_)
            gm, gv = (d["contra_gols"], d["pro"]) if m == r_ else (d["pro"], d["contra_gols"])
            saida.append(_novo(m, v, gm, gv, None, "RSSSF", fid, awd=True, novo=True, lote_novo=2,
                               obs_fonte=d["nota"],
                               obs=[f"jogo que a página não lista, dado ao {r_} pela desistência do {c}; sem data; o "
                                    "mando é o contrário do outro jogo do par (a página não diz)"]))
    return saida


def _blocos(tp: str) -> list[list[dict]]:
    brutas = []
    for x in ler_rsssf.pagina(tp)["tabelas"]:
        if x["fora"]:
            continue
        ant = next((y["pos"] for y in reversed(brutas[-1]) if y["pos"] is not None), 0) if brutas else 0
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
    """O id da edição do ogol da temporada, pelo rótulo ("2018"; OGOL_ROTULO para as que o ogol rotula diferente)."""
    arq = DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return None
    eds = [e for e in json.loads(arq.read_text(encoding="utf-8")) if OGOL_ROTULO.get(e["rotulo"], e["rotulo"]) == tp]
    return eds[0]["id"] if eds and eds[0]["jogos"] else None


def _ogol_bruto(tp: str) -> list[dict]:
    ed = edicao_ogol(tp)
    return json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")) if ed else []


def ogol(tp: str, so_liga: bool = True) -> list[dict]:
    """Os jogos com placar; com so_liga, sem os do playoff ("SF", "F", "3/4", "POff")."""
    saida = []
    for o in _ogol_bruto(tp):
        if o.get("gols_mandante") is None or (so_liga and o.get("fase") in ("SF", "F", "3/4", "POff")):
            continue
        m, v = (OGOL_CORRIGE.get((tp, n), {}).get("clube") or _c(n, tp) for n in (o["mandante"], o["visitante"]))
        saida.append(_novo(m, v, o["gols_mandante"], o["gols_visitante"],
                           o["data"], "ogol", f"ogol:{o['id']}", hora=o.get("hora"), rodada=o.get("rodada"),
                           secao=o.get("fase")))
    return saida


def ogol_sem_placar(tp: str) -> list[dict]:
    """Jogos do calendário do ogol sem placar (ADI adiado, DA decisão administrativa, SUSP suspenso, ANU anulado)."""
    return [dict(o, mandante=_c(o["mandante"], tp), visitante=_c(o["visitante"], tp)) for o in _ogol_bruto(tp)
            if o.get("gols_mandante") is None]


def wiki_tabela(tp: str) -> list[dict]:
    return wiki.tabela(tp)


def wiki_resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    return wiki.resultados(tp)
