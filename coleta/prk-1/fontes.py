"""Jogos, tabelas e campeões de cada fonte da liga da Coreia do Norte, já com o nome de exibição do clube
(clubes_prk.clube; nome sem regra para o programa).

- rsssf_jogos(tp): os jogos com placar da página da RSSSF (ler_rsssf.jogos) no formato comum do pacote (_novo);
- rsssf_sem_placar(tp): os jogos da página sem placar ("-", "bt"), para a observação;
- rsssf_tabela(tp, titulo): a tabela da página com esse título ("Final Table", "Table at abandonment"...), com o clube;
- wiki_tabela(tp, secao), wiki_resultados(tp), wiki_caixas(tp): os da Wikipédia (wiki.py);
- gols_wiki(texto): os autores de um lado da caixa de jogo da Wikipédia ("*[[Myong Song-chol]] {{goal|6}}") ->
  [(jogador, minuto, tipo)], ou None quando falta algum nome ("?", "#15", "Unknown") ou algum minuto é o placar parcial
  ("{{goal|1–0}}");
- ogol_campeoes(): {temporada: campeão} do perfil da competição no ogol ("Edições e Vencedores"; o rótulo é o ano em
  que a temporada termina: "2018" é a 2017/18; "2013/14" é a liga de 2014, a do Hwaebul; "2017" é a Highest Class
  League de 2017; "2020" está como "Não Disputada").

Uso: python coleta/prk-1/fontes.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402
from clubes_prk import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "prk-1"


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_prk.REGRAS)")
    return c


def _novo(m: str, v: str, gm: int | None, gv: int | None, data: str | None, fonte: str, fonte_id: str, *, rodada=None,
          fase: str = "Liga", grupo: str = "", obs: list | None = None, nomes: tuple = ()) -> dict:
    return {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "data": data, "fonte": fonte, "fonte_id": fonte_id,
            "rodada": rodada, "fase": fase, "grupo": grupo, "obs": list(obs or []), "pm": None, "pv": None,
            "prorrogacao": False, "awd": False, "gols": [], "gols_texto": "", "nomes": nomes}


def rsssf_jogos(tp: str) -> list[dict]:
    fid = ler_rsssf.ARQUIVO.get(tp, "")[:-5]
    saida = []
    for j in ler_rsssf.jogos(tp):
        obs = [j["obs_data"]] if j["obs_data"] else []
        nota = j["nota"].strip("[] ")
        if nota:
            obs.append(f"RSSSF: \"{nota}\"")
        x = _novo(_c(j["mandante"], tp), _c(j["visitante"], tp), j["gm"], j["gv"], j["data"], "RSSSF", fid,
                  rodada=j["rodada"], obs=obs, nomes=(j["mandante"], j["visitante"]))
        x["nota"] = nota
        x["linha"] = j["linha"]
        saida.append(x)
    # D-246 (30/12/2026): o dia com "?" que põe um clube com 2 jogos no mesmo dia fica sem a data, com a nota
    dias: dict = {}
    for x in saida:
        if x["data"]:
            for c in (x["mandante"], x["visitante"]):
                dias.setdefault((x["data"], c), []).append(x)
    for x in saida:
        if x["data"] and any(o.startswith("data incerta") for o in x["obs"]):
            dobra = [c for c in (x["mandante"], x["visitante"]) if len(dias[(x["data"], c)]) > 1]
            if dobra:
                x["obs"].append(f"sem a data: o dia da página põe o {dobra[0]} com 2 jogos no mesmo dia")
                x["data"] = None
    return saida


def rsssf_sem_placar(tp: str) -> list[dict]:
    return [dict(j, m=_c(j["mandante"], tp), v=_c(j["visitante"], tp)) for j in ler_rsssf.sem_placar(tp)]


def rsssf_tabela(tp: str, titulo: str) -> list[dict]:
    for tit, linhas in ler_rsssf.tabelas(tp):
        if tit == titulo:
            return [dict(x, clube=_c(x["nome"], tp), secao=tit) for x in linhas]
    return []


def wiki_tabela(tp: str, secao: str | None = None) -> list[dict]:
    return wiki.tabela(tp, secao)


def wiki_resultados(tp: str) -> dict:
    return wiki.resultados(tp)


def wiki_caixas(tp: str) -> list[dict]:
    return wiki.caixas(tp)


def gols_wiki(texto: str) -> list[tuple[str, int | None, str]] | None:
    s = (texto or "").strip()
    if not s or s.lower() in ("none", "—", "-"):
        return []
    if s.lower() == "unknown":
        return None
    saida = []
    for item in (x.strip() for x in re.split(r"\*", s) if x.strip()):
        nome = wiki._limpa(re.sub(r"\{\{goal\|[^}]*\}\}.*", "", item, flags=re.S)).strip(" ,")
        minutos = re.findall(r"\{\{goal\|([^}]*)\}\}", item)
        if not minutos or not nome or re.search(r"^[?#]|unknown", nome, re.I):
            return None
        for mi in minutos:
            partes = [p for p in mi.split("|") if p.strip()]
            if not partes or not re.fullmatch(r"\d+", partes[0].strip()):
                return None
            tipo = "penalti" if any(re.fullmatch(r"(p|pen\.?)", p.strip(), re.I) for p in partes[1:]) else \
                "contra" if any(re.fullmatch(r"o\.?g\.?", p.strip(), re.I) for p in partes[1:]) else "normal"
            saida.append((nome, int(partes[0]), tipo))
    return saida


def ogol_rotulo(rotulo: str) -> str:
    """O rótulo da edição no ogol -> a temporada do pacote."""
    if rotulo == "2013/14":
        return "2014"
    a = int(rotulo[:4])
    return f"{a - 1}/{a % 100:02d}" if a >= 2018 else str(a)


def ogol_campeoes(bruto: bool = False) -> dict[str, str | None]:
    """{temporada: campeão}; com bruto, o nome como o ogol escreve ("Pyongyang CSG", "Chandongcha")."""
    t = (DADOS / "ogol" / "competicao_campeonato-da-coreia-do-norte.html").read_text(encoding="utf-8", errors="replace")
    t = t[t.find("Edições e Vencedores"):]
    t = t[:t.find("</table>")]
    saida = {}
    for bloco in t.split("<a href=\"/edicao/")[1:]:
        rot = re.search(r'color:#314469;">([^<]+)</div>', bloco)
        alt = re.search(r'alt="([^"]*)"', bloco)
        if not rot:
            continue
        nome = alt.group(1) if alt else None
        saida[ogol_rotulo(rot.group(1).strip())] = (nome if bruto else _c(nome, rot.group(1))) if nome else None
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for k, v in ogol_campeoes().items():
        print(k, v)
