"""Edições de 1951 a 1993 da liga chinesa (parte 2 do escopo de 16/12/2026), no formato das de 1994 em diante
(importar.edicao), para o importar.py.

- Classificação: as tabelas de colocação de cada ano, na ordem (CLASSIFICACAO: os títulos da RSSSF, pelo começo; o
  grupo final e os grupos de colocação dos torneios de 1960 a 1977, a "Final Placings" de 1956, a classificação agregada
  de 1988); sem configuração, a tabela do campeonato (o ano de tabela única). O time que não concorria à colocação ("-.",
  a seleção em 1958, 1960 e 1973) fica fora da classificação, com a observação. Sem tabela de colocação (1953, 1976,
  1983), a classificação fica só com o campeão, o vice e o 3º da lista de campeões da Wikipédia (1953) ou vazia.
- Jogos: os que a RSSSF tem na seção do campeonato (poucos até 1989: finais, desempates, jogos de colocação; 1993 quase
  todos), na fase "Campeonato" com o grupo do título acima deles (a fase "Liga" nos anos de tabela única). Pendência de
  fonte de 25/12/2026: entram também os jogos dos quadros de resultados do zuqiuziliao.cn (Web Archive;
  ler_zuqiuziliao.py) que fecham time a time com uma tabela da RSSSF (turno único em sede, sem mando nem data); os de
  ida e volta (1978, 1989, 1991, 1992) ficam fora (o quadro não diz o mando).
- D-228: os jogos dos torneios em que a página só dá o intervalo ficam sem data, com a nota "data entre X e Y"
  (INTERVALO; nos do zuqiuziliao, o intervalo do título da página).
- 1963: o 11º e o 12º (Shanghai e Bayi, sem ordem entre os dois) entram sem os números (COLOCADOS).
- Tabelas publicadas: todas as do campeonato (grupos das cidades-sede, grupos finais e de colocação), com o título.
- Pontos: os da tabela (vitória valendo 2 até 1993; de 1981 a 1985 os empates eram decididos na prorrogação ou nos
  pênaltis, sem empate na tabela; bônus por jogador na seleção e, em 1973 e 1985, por gol de cabeça; meio ponto em 1988).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_hist  # noqa: E402
import ler_zuqiuziliao  # noqa: E402
from clubes_chn import clube  # noqa: E402

# ano -> os títulos (pelo começo) das tabelas que formam a classificação final, na ordem
CLASSIFICACAO = {
    "1956": ["Final Placings"],
    "1960": ["Final Group", "Positions 7-15", "Positions 16-23"],
    "1961": ["Final Group"],
    "1962": ["Final Group", "Positions 12-20", "Positions 21-28"],
    "1963": ["Positions 1-4", "Positions 5-10", "Positions 13-21", "Positions 22-25"],
    "1973": ["Final Round", "Positions 9-20", "Positions 21-32", "Positions 33-39"],
    "1974": ["Championship Group", "Positions 11-23", "Positions 25-28", "Positions 29-32", "Positions 33-36",
             "Positions 37-40", "Positions 41-42"],
    "1977": ["Championship Group", "Positions 7-12", "Positions 13-18", "Positions 19-22", "Positions 23-28",
             "Positions 29-32", "Positions 33-40"],
    "1988": ["Final (Aggregate) Ranking", "Places 13-21"],
    "1993": ["Final Table"],
}
SEM_CLASSIFICACAO = {"1953", "1976", "1983"}   # sem tabela de colocação (1953: só o pódio da Wikipédia)
# D-228 (25/12/2026): a página só dá o intervalo do torneio, e os jogos ficam sem data, com a nota. 1953: "Held in
# Shanghai, February 25-March 5" (RSSSF chinahist; zuqiuziliao 1953a: "1953年2月25日-3月5日 上海"); 1955: os desempates
# vieram depois do turno único da segunda fase, "Wuhan (2nd Round, May 20-June 8)" (RSSSF; zuqiuziliao 1955a: "第二阶段
# （1955年5月20日-6月8日 武汉）", "于六月八日闭幕"); 1956: "Held in Xi'an, April 1-15" (RSSSF)
INTERVALO = {"1953": "data entre 25/02 e 05/03", "1955": "data entre 20/05 e 08/06", "1956": "data entre 01 e 15/04"}
# 1963: o 11º e o 12º (revisão de 25/12/2026, pendência de fonte): o Shanghai e o Bayi (August 1st) não jogaram a fase
# de colocação e ficam com o 11º e o 12º, sem ordem entre os dois; vão nessa ordem, a da RSSSF, sem os números
COLOCADOS = {
    "1963": [(11, "Shanghai", "11º ou 12º, sem ordem entre os dois (RSSSF chinahist: \"Shanghai and August 1st considered "
                              "to have finished 11th and 12th\"; zuqiuziliao 1963a: \"上海队、八一队名次均保留在前12名以内\"); "
                              "não jogou a segunda fase (compromisso internacional)"),
             (12, "August 1st", "11º ou 12º, sem ordem entre os dois (RSSSF chinahist: \"Shanghai and August 1st considered "
                                "to have finished 11th and 12th\"; zuqiuziliao 1963a: \"上海队、八一队名次均保留在前12名以内\"); "
                                "jogou a fase final sem concorrer à colocação")],
}
TEXTO = {
    "1951": "times de região e de indústria (Nordeste, Leste, Norte, Centro-Sul, Noroeste, Sudoeste, Exército e "
            "Ferrovias), em Tianjin, num turno só",
    "1953": "dois grupos de 4 em Xangai e a final (Exército 2-0 Nordeste); sem tabela de colocação: o pódio é o da lista "
            "de campeões da Wikipédia",
    "1955": "o Central Sports Institute e o Dalian Shipyards terminaram empatados e decidiram o título em jogo extra "
            "(1-1 e, na repetição, 2-0)",
    "1956": "dois grupos de 5 em Xi'an e jogos de colocação; a classificação é a \"Final Placings\" da RSSSF (só a ordem)",
    "1961": "torneios em Changchun, Changsha e Xangai e o grupo final em Pequim e Tianjin; a classificação é só a do grupo "
            "final (8 times)",
    "1966": "campeonato parado na primeira fase pela Revolução Cultural: a classificação é a tabela no momento da "
            "suspensão",
    "1976": "campeonato não terminado: só a primeira fase (quatro grupos), sem classificação",
    "1983": "sem campeão nacional (Jogos Nacionais): grupo norte (Tianjin) e grupo sul (Guangdong), sem classificação",
    "1987": "a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (o campeão sai dela)",
    "1988": "primeira fase com os 20 times da Jia A e da Jia B de 1987 e a China B; os 12 primeiros em dois grupos de 6; a "
            "classificação é a agregada da RSSSF (12 primeiros) e a ordem do 13º ao 21º",
    "1989": "a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (a China B, a seleção B, campeã)",
    "1993": "campeonato profissional experimental na província de Guangdong (dezembro de 1992 a março de 1993): dois "
            "grupos de 4 e a segunda fase com o grupo do título e o de consolação; o empate era decidido nos pênaltis",
}


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra (1951-1993): {nome!r} ({tp}; acrescente em clubes_chn)")
    return c


def _novo(m, v, gm, gv, data, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Campeonato", "grupo": "", "estadio": None, "publico": None,
         "fonte": "RSSSF", "fonte_id": "", "autores": "", "obs_fonte": "", "perna": None, "gols": [], "cartoes": [],
         "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def _pontos(x: dict) -> tuple[int | None, str]:
    """Os pontos da tabela; com meio ponto (1988: bônus de 0,5 por jogador na seleção) ficam vazios, com o valor na
    observação (o banco só guarda pontos inteiros)."""
    p = x["pontos"]
    if isinstance(p, float) and not p.is_integer():
        return None, f"pontos na tabela: {str(p).replace('.', ',')} (com o bônus de meio ponto)"
    return (int(p) if p is not None else None), ""


def _limpo(titulo: str) -> str:
    return re.sub(r"\s*\(.*$", "", titulo).strip(" :")


def edicao_hist(of: dict) -> dict:
    tp = of["temporada"]
    a = int(tp)
    fonte_id = "chinahist" if a < 1990 else f"china{a % 100:02d}"
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": 2, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "fl": "Campeonato"}
    if tp in TEXTO:
        r["obs"].append(TEXTO[tp])
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"])
    p = ler_hist.secao(tp)
    tabs = [dict(x, clube=_c(x["nome"], tp)) for x in p["tabelas"] if not x.get("nao_jogou") or x.get("desistiu")]
    titulos = list(dict.fromkeys(x["titulo"] for x in tabs))
    unica = len(titulos) == 1 and tp not in CLASSIFICACAO
    fase = "Liga" if unica else "Campeonato"
    r["fl"] = fase
    # classificação
    if tp in SEM_CLASSIFICACAO:
        escolhidas = []
    elif tp in CLASSIFICACAO:
        escolhidas = [x for pref in CLASSIFICACAO[tp] for x in tabs
                      if x["titulo"].startswith(pref) or x["etapa"].startswith(pref)]
        vistos, uniq = set(), []
        for x in escolhidas:   # o mesmo time em dois títulos que começam igual: fica o primeiro
            if x["clube"] not in vistos:
                vistos.add(x["clube"])
                uniq.append(x)
        escolhidas = uniq
    else:
        escolhidas = list(tabs)
    fora = [x for x in escolhidas if x["pos"] is None]
    colocados = {_c(n, tp) for _, n, _ in COLOCADOS.get(tp, [])}
    for x in fora:
        if x["clube"] not in colocados:
            r["obs"].append(f"{x['clube']} (\"{x['nome']}\") jogou sem concorrer à colocação e fica fora da classificação")
    escolhidas = [x for x in escolhidas if x["pos"] is not None]
    camp = of["campeao"]
    for i, x in enumerate(escolhidas, 1):
        caiu = re.search(r"(?i)relegat", x.get("obs") or "")
        pts, nota = _pontos(x)
        r["clf"].append({"posicao": x["pos"], "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"],
                         "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"],
                         "pontos": pts, "ajuste_pontos": "",
                         "situacao": "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": f"RSSSF ({fonte_id}: {_limpo(x['titulo'])[:40]})",
                         "observacao": "; ".join(o for o in (x.get("obs") or "", nota,
                                                            "desistiu" if x.get("desistiu") else "") if o)})
    for pos, nome, nota in COLOCADOS.get(tp, []):   # colocação sem tabela (1963: o 11º e o 12º)
        r["clf"].append({"posicao": pos, "clube": _c(nome, tp), "situacao": "", "ajuste_pontos": "",
                         "fonte": f"RSSSF ({fonte_id}) e zuqiuziliao (Web Archive)", "observacao": nota})
    r["clf"].sort(key=lambda x: x["posicao"])
    if not r["clf"] and tp == "1953":   # o pódio da Wikipédia
        for pos, c in enumerate((of["campeao"], of.get("vice"), of.get("terceiro")), 1):
            if c:
                r["clf"].append({"posicao": pos, "clube": c, "situacao": "campeao" if pos == 1 else "",
                                 "fonte": "Wikipédia (lista de campeões: campeão, vice e 3º)", "observacao": ""})
        r["fonte_tabela"] = "Wikipédia"
    if r["clf"] and camp and r["clf"][0]["clube"] != camp:
        r["obs"].append(f"o 1º da classificação ({r['clf'][0]['clube']}) não é o campeão da lista ({camp})")
    r["n"] = len({x["clube"] for x in tabs}) or len(r["clf"])
    # tabelas publicadas: todas as do campeonato
    r["pub"] = [{"fase": fase, "grupo": "" if unica else _limpo(x["titulo"])[:60], "posicao": x["pos"],
                 "nome_fonte": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"],
                 "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"],
                 "pontos": _pontos(x)[0], "fonte": f"RSSSF ({fonte_id}: {_limpo(x['titulo'])[:40]})"}
                for x in tabs if x["pos"] is not None and x["jogos"] is not None]
    # jogos
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        pen = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", j["obs"])
        r["jogos"].append(_novo(m, v, j["gm"], j["gv"], j["data"], fase=fase, grupo="" if unica else _limpo(j["titulo"])[:60],
                                fonte_id=fonte_id, obs_fonte=j["obs"],
                                pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                                prorrogacao=bool(re.search(r"(?i)\baet\b|extra time", j["obs"]))))
        if tp in INTERVALO and not j["data"]:   # D-228
            r["jogos"][-1]["obs"].append(INTERVALO[tp] + " (a página dá só o intervalo)")
    if r["jogos"]:
        r["fonte_jogos"] = "RSSSF"
    # os jogos dos quadros de resultados do zuqiuziliao que fecham com uma tabela da RSSSF (pendência de fonte de
    # 25/12/2026; ler_zuqiuziliao.py), depois dos da RSSSF (os ids dos jogos que já existiam não mudam)
    if a <= 1992:
        zq = ler_zuqiuziliao.quadros(a, p["tabelas"])
        ja = {(j["grupo"], frozenset((j["mandante"], j["visitante"]))) for j in r["jogos"]}
        novos = 0
        for x in zq["jogos"]:
            m, v = _c(x["mandante"], tp), _c(x["visitante"], tp)
            g = "" if unica else _limpo(x["titulo"])[:60]
            if (g, frozenset((m, v))) in ja:
                continue
            obs = ["quadro de resultados do zuqiuziliao (Web Archive, " + f"{a}a.htm), que fecha com a tabela da RSSSF; "
                   "torneio em sede, sem mando: o primeiro time é o da linha do quadro"]
            if x.get("levado"):   # o par já tinha jogado na fase anterior (quadro que não entrou): o resultado foi levado
                obs.append("resultado da fase anterior, levado para esta tabela (o par não jogou de novo)")
            if zq["intervalo"]:
                obs.append(zq["intervalo"] + " (a página dá só o intervalo)")   # D-228
            r["jogos"].append(_novo(m, v, x["gm"], x["gv"], None, fase=fase, grupo=g, fonte="zuqiuziliao",
                                    fonte_id=f"zuqiuziliao:{a}a", obs=obs))
            novos += 1
        if novos:
            r["fonte_jogos"] = "RSSSF e zuqiuziliao" if r["fonte_jogos"] == "RSSSF" else "zuqiuziliao"
            grupos = sorted({x["titulo"] for x in zq["jogos"]})
            r["obs"].append(f"{novos} jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time "
                            f"com {len(grupos)} tabela(s) da RSSSF; torneio em sede, sem mando nem data")
    tem = bool(r["clf"] or r["jogos"] or r["pub"])
    if tem:
        ng = len({x["grupo"] for x in r["jogos"]} | {x["grupo"] for x in r["pub"]})
        r["fases"] = [(fase, "liga" if unica else "grupos", "pontos_corridos", "" if unica else ng)]
    r["formato"] = (f"pontos corridos, {r['n']} clubes" if unica else
                    f"torneio em fases, {r['n']} clubes") + (" (só a tabela)" if not r["jogos"] else " (jogos em parte)")
    return r
