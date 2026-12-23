"""A edição em fases da liga do Butão: 2001, a Super League nacional jogada em Phuentsholing (12 a 19/08/2001).

Decisão do Guilherme de 23/12/2026 (3): a Super League é a edição, em fases; a fase de Thimphu ("Thimphu National
League", 9 clubes, da qual a RSSSF só tem o resultado "Paro FC bt Druk Star") fica fora. Na Super League, o Phuentsholing
FC e o Chhukha FC desistiram e o Drukstars entrou no lugar ("Replacement for withdrawn teams: Drukstars FC").

Fases (RSSSF, bhutan01.html):
- "Primeira fase": grupos A (Thimphu FC, Druk Pol, Paro FC) e B (Drukstars, Samtse, Gomtu), turno único, com as tabelas;
- "Semifinais", "Disputa do 3º lugar" e "Final" (no Changlimithang, em Thimphu, 19/08), com os autores dos gols.
Classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois os 3ºs dos grupos pelos pontos e pelo
saldo (Gomtu 5º, Paro FC 6º, como a Wikipédia conta); os números somam só os grupos.

Uso: edicao(of, importar) -> o mesmo dicionário de importar.edicao.
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402

FASE = {"Group A": ("Primeira fase", "Grupo A"), "Group B": ("Primeira fase", "Grupo B"),
        "Semifinals": ("Semifinais", ""), "Third Place Match": ("Disputa do 3º lugar", ""), "Final": ("Final", "")}
ORDEM_FASE = {"Primeira fase": 0, "Semifinais": 1, "Disputa do 3º lugar": 2, "Final": 3}


def edicao(of: dict, imp) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": 3, "esperados": 10, "formato": "", "n": 6,
         "ordem_fase": ORDEM_FASE}
    r["obs"].append("a Super League nacional, em Phuentsholing (12 a 19/08/2001): dois grupos de 3 e mata-mata; a fase "
                    "de Thimphu (\"Thimphu National League\", 9 clubes) fica fora, decisão do Guilherme de 23/12/2026; o "
                    "Phuentsholing FC e o Chhukha FC desistiram e o Drukstars entrou no lugar")
    p = ler_rsssf.pagina(tp)
    jogos = F.rsssf_jogos(tp, p)
    for j in jogos:
        j["fase"], j["grupo"] = FASE[j["secao"]]
        if j["autores"]:
            j["gols"], j["gols_texto"] = imp.autores(j)
    r["jogos"] = jogos
    # as tabelas dos grupos (na ordem da página: A, depois B)
    grupos = []
    for nome_g, t in zip(("Grupo A", "Grupo B"), p["tabelas"]):
        t = F._com_clube(t, tp)
        grupos.append(t)
        for x in t:
            r["pub"].append({"fase": "Primeira fase", "grupo": nome_g, "posicao": x["pos"], "nome_fonte": x["nome"],
                             "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                             "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF (bhutan01: Super League, {nome_g})"})
    # a tabela calculada dos grupos x a da RSSSF
    calc = imp.tabela([dict(j, fase="Liga") for j in jogos if j["fase"] == "Primeira fase"], 3)
    linha = {x["clube"]: x for t in grupos for x in t}
    for c, x in linha.items():
        cc = calc[c]
        if (cc["jogos"], cc["vitorias"], cc["empates"], cc["derrotas"], cc["gols_pro"], cc["gols_contra"]) != \
                (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
            r["difs"].append(f"tabela, {c}: RSSSF {x}, jogos {dict(cc)}")
    final = next(j for j in jogos if j["fase"] == "Final")
    terceiro = next(j for j in jogos if j["fase"] == "Disputa do 3º lugar")
    venc = lambda j: j["mandante"] if j["gm"] > j["gv"] else j["visitante"]
    perd = lambda j: j["visitante"] if j["gm"] > j["gv"] else j["mandante"]
    terceiros = sorted((t[2] for t in grupos), key=lambda x: (-x["pontos"], -(x["gp"] - x["gc"]), -x["gp"]))
    ordem = [(venc(final), "campeão"), (perd(final), "vice"), (venc(terceiro), "3º lugar"), (perd(terceiro), "4º lugar")] + \
            [(x["clube"], "primeira fase, 3º no grupo") for x in terceiros]
    assert ordem[0][0] == of["campeao"], (ordem, of)
    for i, (c, nota) in enumerate(ordem, 1):
        x = linha[c]
        r["clf"].append({"posicao": i, "clube": c, "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": "", "situacao": "campeao" if i == 1 else "",
                         "fonte": "RSSSF (fase de grupos; a ordem pelo mata-mata e pela fase alcançada)",
                         "observacao": nota})
    r["obs"].append("classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois os 3ºs dos grupos "
                    "pelos pontos e pelo saldo; os números são os da fase de grupos (sem o mata-mata)")
    r["fases"] = [("Primeira fase", "grupos", "pontos_corridos", 2), ("Semifinais", "mata_mata", "jogo_unico", ""),
                  ("Disputa do 3º lugar", "mata_mata", "jogo_unico", ""), ("Final", "mata_mata", "jogo_unico", "")]
    r["formato"] = "primeira fase (2 grupos de 3), semifinais, disputa do 3º lugar, final"
    return r
