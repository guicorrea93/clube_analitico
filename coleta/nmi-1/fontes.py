"""Jogos e tabelas de cada fonte da liga das Ilhas Marianas do Norte, já com o nome de exibição dos clubes (clubes_nmi.py).

- rsssf_jogos(tp, clubes): os jogos do trecho da edição na página da RSSSF (ler_rsssf.py), com a data, a rodada, a fase,
  o estádio e os autores. Os resultados sem placar viram jogo com o código de resultado_especial (a regra da Oceania de
  23/12/2026): "bt" = "vit_m" (vitória do mandante sem placar conhecido), "lt" = "vit_v", "drw" = "emp" (empate sem
  placar); W.O. sem o placar dado ("w/o", "[awarded to Kanoa, Hana forfeited]") = "wo_m"/"wo_v"; com o placar dado
  ("[awarded 3-0]", "o/w [awarded 0-3]") = "awd" com o placar. A "skunk rule" (de 2021 em diante a vitória conta por no
  máximo 5 gols: "[awarded 0-5; actually 0-6]", "[counted as 5-0]") fica com o placar que conta, e o de campo vai na
  observação. Os jogos com clube de fora da divisão (`clubes`: os da tabela; 2013/14, os "Inter-Division Matches" com a
  divisão 2) ficam de fora;
- os "-" e "n/p" (não jogado ou sem resultado) não entram: vão para a observação da edição;
- ogol_campeoes(): o campeão de cada edição anual do ogol (só o campeão: as edições do ogol não têm jogos).
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_rsssf  # noqa: E402
from clubes_nmi import FORA, clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "nmi-1"


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra: {nome!r} ({tp}; acrescente em clubes_nmi.REGRAS)")
    return c


def _lado(nome_nota: str, m: str, v: str, tp: str) -> str | None:
    """"m"/"v": o lado do clube citado na nota ("awarded to Kanoa")."""
    c = clube(nome_nota.strip(" .,;"), tp)
    return "m" if c == m else "v" if c == v else None


def rsssf_jogos(tp: str, clubes: set[str] | None = None) -> tuple[list[dict], list[dict], list[dict]]:
    """(jogos, sem resultado, fora da divisão)."""
    p = ler_rsssf.pagina(tp)
    fid = ler_rsssf.TRECHO[tp][0][:-5]
    jogos, sem, fora = [], [], []
    ultima = None   # para ordenar os jogos sem data: a data do jogo de cima na página
    for j in p["jogos"]:
        ultima = j["data"] or ultima
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        x = {"mandante": m, "visitante": v, "gm": j["gm"], "gv": j["gv"], "pm": None, "pv": None, "prorrogacao": False,
             "data": j["data"], "rodada": j["rodada"], "fase": j["fase"], "grupo": "", "estadio": j["estadio"],
             "cidade": j["cidade"], "fonte": "RSSSF", "fonte_id": fid, "autores": j["autores"], "nota": j["nota"],
             "esp": "", "campo": None, "obs": [], "gols": [], "gols_texto": "", "linha": j["linha"],
             "ordem": (ultima or "", len(jogos) + len(sem) + len(fora))}
        if m in FORA or v in FORA or (clubes and (m not in clubes or v not in clubes)):
            fora.append(x)
            continue
        res, nota = j["res"], j["nota"].strip("[] ")
        if res in ("-", "n/p"):
            sem.append(x)
            continue
        if res in ("bt", "lt", "drw"):
            x["esp"] = {"bt": "vit_m", "lt": "vit_v", "drw": "emp"}[res]
            x["obs"].append(f"empate sem placar conhecido (a RSSSF diz só \"drw\")" if res == "drw" else
                            f"vitória do {m if res == 'bt' else v} sem placar conhecido (a RSSSF diz só \"{res}\")")
        elif res in ("w/o", "o/w", "awd"):
            dado = re.search(r"(?i)awarded (\d+)-(\d+)", nota)
            para = re.search(r"(?i)awarded to ([^;,\]]+)", nota)
            if dado:
                x["gm"], x["gv"], x["esp"] = int(dado.group(1)), int(dado.group(2)), "awd"
                campo = re.search(r"(?i)(?:walked off|abandoned) at (\d+)-(\d+)", nota)
                if campo:
                    x["campo"] = (int(campo.group(1)), int(campo.group(2)))
            else:
                lado = (_lado(para.group(1), m, v, tp) if para else None) or ("v" if res == "o/w" else "m")
                x["esp"] = "wo_m" if lado == "m" else "wo_v"
            wo = res != "awd" or re.search(r"(?i)forfeit|could not field|dns", nota)
            x["obs"].append(("W.O." if wo else "jogo dado") + (f" (RSSSF: \"{nota}\")" if nota else f" (RSSSF: \"{res}\")"))
        else:   # placar
            real = re.search(r"(?i)actually (\d+)-(\d+)", nota)
            contou = re.search(r"(?i)counted as (\d+)-(\d+)", nota)
            dado_a = re.search(r"(?i)later awarded as a win to ([^\]]+)", nota)
            if real:
                x["obs"].append(f"placar de campo {real.group(1)}-{real.group(2)}; vale o {x['gm']}-{x['gv']} pela \"skunk rule\" "
                                f"(a vitória conta por no máximo 5 gols; RSSSF: \"{nota}\")")
            elif contou:
                x["campo"] = (x["gm"], x["gv"])
                x["gm"], x["gv"] = int(contou.group(1)), int(contou.group(2))
                x["obs"].append(f"placar de campo {x['campo'][0]}-{x['campo'][1]}; vale o {x['gm']}-{x['gv']} pela \"skunk "
                                f"rule\" (RSSSF: \"{nota}\")")
            elif dado_a:
                lado = _lado(re.sub(r"(?i)^the\s+", "", dado_a.group(1)), m, v, tp)
                x["campo"] = (x["gm"], x["gv"])
                x["gm"] = x["gv"] = None
                x["esp"] = "wo_m" if lado == "m" else "wo_v"
                x["obs"].append(f"{x['campo'][0]}-{x['campo'][1]} em campo; vitória dada depois ao "
                                f"{m if lado == 'm' else v} (RSSSF: \"{nota}\"), sem o placar dado")
            if re.search(r"(?i)\baet\b", nota):
                x["prorrogacao"] = True
            pen = re.search(r"(\d+)-(\d+) pen", nota)
            if pen:
                x["pm"], x["pv"] = int(pen.group(1)), int(pen.group(2))
            if re.search(r"(?i)abandoned at", nota):
                x["obs"].append(f"RSSSF: \"{nota}\" (o placar do abandono ficou)")
            elif re.search(r"(?i)inferred", nota):
                x["obs"].append("resultado deduzido pela RSSSF (\"inferred\")")
            elif nota and not (real or contou or dado_a or re.fullmatch(r"(?i)(aet,?\s*)?(\d+-\d+ pen)?", nota)):
                x["obs"].append(f"RSSSF: \"{nota}\"")
        if j["nota_data"] and j["data"] and re.fullmatch(r"\[\s*[A-Za-z]{3,9}\.?\s+\d{1,2}\s*\?\s*\]", j["nota_data"]):
            x["incerto"] = j["data"]   # D-246: o dia com "?" ("[Sep 9?]"), mais abaixo
        elif j["nota_data"]:
            x["obs"].append(f"data incerta na RSSSF: \"{j['nota_data']}\"" if j["data"]
                            else f"sem data na RSSSF (\"{j['nota_data']}\")")
        jogos.append(x)
    # D-246 (regra comum, 30/12/2026): o dia marcado com "?" na página ("[Sep 9?]") fica, com "data incerta (a página:
    # 09/09?)"; sem data se o clube jogaria duas vezes no mesmo dia (o dia fica por dentro, em data_ordem: a ordem dos
    # jogos e os ids não mudam). Nenhuma outra fonte dá o dia (o ogol só tem o campeão)
    dia = Counter((c, x["data"]) for x in jogos if x["data"] for c in (x["mandante"], x["visitante"]))
    for x in jogos:
        d = x.pop("incerto", None)
        if not d:
            continue
        if any(dia[(c, d)] > 1 for c in (x["mandante"], x["visitante"])):
            x["data_ordem"], x["data"] = d, None
            x["obs"].append(f"sem data: o dia incerto da página ({d[8:]}/{d[5:7]}?) daria dois jogos no mesmo dia")
        else:
            x["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?)")
    return jogos, sem, fora


def ogol_campeoes() -> list[dict]:
    arq = DADOS / "ogol" / "campeoes.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
