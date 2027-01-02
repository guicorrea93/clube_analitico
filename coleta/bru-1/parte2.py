"""As edições em fases da liga do Brunei: 2002 e 2003 (a B-League, com a 1ª fase em dois grupos e a 2ª fase).

2002 (a Proton B-League, a primeira liga nacional; RSSSF brunei02.html):
- "Primeira fase": grupos A e B, 8 clubes cada, turno único (7 rodadas, de 7/07 a 31/08), os 4 primeiros de cada grupo
  para a 2ª fase. A RSSSF só tem parte dos resultados ("Tables (based on known results)"; os jogos com "-" não têm
  resultado conhecido): as tabelas dela vão para tabelas_publicadas e conferem com os jogos conhecidos.
- "Segunda fase": os 8 classificados, turno único (de 6/09 a 1/11), sem os pontos da 1ª fase. A RSSSF tem 19 dos 28
  jogos com placar e a vitória do Army sobre o Kasuka "by at least 4 goals", sem placar (a "Table (based on known
  results)" conta esse jogo sem os gols: "[*] w/o goals Army vs Kasuka"), e o topo da tabela final (DPMM, Army, Wijaya,
  "4?." AH United). A Wikipédia (artigo
  "2002 Brunei Premier League") tem a tabela final inteira, da Pelita Brunei ("Kedudukan Akhir Proton B-League 2002",
  6/11/2002), com a mesma ordem do topo da RSSSF: é a classificação dos 8 primeiros.
- Classificação: os 8 da 2ª fase pela tabela da Pelita Brunei (Wikipédia); depois os eliminados na 1ª fase pelos
  pontos dela (tabelas parciais da RSSSF), saldo e gols pró (D-263).

2003 (a B-League; RSSSF brunei03.html):
- "Primeira fase": grupos A e B, 10 clubes cada, turno único (de 16/05 a 18/07); o Police Forces desistiu antes; Bandaran
  KB x Lun Bawang não foi jogado ("[later] Bandaran - Lun Bawang"). Os 5 primeiros de cada grupo para a 2ª fase. A
  seletiva de abril e maio ("B-League Qualifying Tournament") fica fora.
- "Segunda fase": os 10 classificados, turno único (de 26/07 a 6/10), sem os pontos da 1ª fase; "Kota Ranger bt
  Jerudong" (9ª rodada) sem placar ("[*9] w/o goals rd 9": a tabela conta a vitória sem os gols).
- Classificação: a tabela da 2ª fase (1º a 10º) e depois os eliminados na 1ª fase pelos pontos dela, saldo e gols pró.

Ordem dos eliminados na 1ª fase (D-263, 30/12/2026; antes: a posição no grupo e depois os pontos, a opção C recusada):
os pontos da 1ª fase, crus (os dois grupos têm o mesmo tamanho: 8 em 2002, 10 em 2003; D-247 só para grupos de tamanhos
diferentes), depois o saldo e os gols pró (o critério da liga não é conhecido). Em 2002 as tabelas são as dos resultados
conhecidos (alguns clubes têm menos jogos): a regra fica a mesma.

Os números de cada linha da classificação são os da fase que dá a posição (a 2ª fase para os classificados, a 1ª para
os outros), como diz a observação da linha.

Uso: edicao(of, importar) -> o mesmo dicionário de importar.edicao.
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402
import wiki  # noqa: E402

# a fase da RSSSF -> a do pacote ("" é a 1ª fase de 2003: o título "B-League 2003" abre o trecho da liga)
FASE = {"": "Primeira fase", "First Stage": "Primeira fase", "B-League 2003": "Primeira fase", "Second Stage": "Segunda fase"}
ORDEM_FASE = {"Primeira fase": 0, "Segunda fase": 1}
GRUPO = {"Group A": "Grupo A", "Group B": "Grupo B"}
TEXTO = {
    "2002": "a Proton B-League, a primeira liga nacional: 1ª fase em dois grupos de 8 (turno único; os 4 primeiros para "
            "a 2ª fase) e 2ª fase com os 8 (turno único, sem os pontos da 1ª); a RSSSF só tem parte dos resultados "
            "(\"based on known results\"): faltam 9 dos 56 jogos da 1ª fase e 9 dos 28 da 2ª (um deles, a vitória do "
            "Army sobre o Kasuka, \"by at least 4 goals\", sem placar); a classificação dos 8 primeiros é a tabela final da 2ª "
            "fase da Pelita Brunei (\"Kedudukan Akhir Proton B-League 2002\", 6/11/2002, no artigo da Wikipédia), com a "
            "mesma ordem do topo que a RSSSF dá (DPMM, Army, Wijaya, \"4?.\" AH United); originalmente o Kiudang "
            "Mungkom e o BSRC estavam anunciados, e o Kamudi e o Mengellela entraram no lugar (RSSSF)",
    "2003": "1ª fase em dois grupos de 10 (turno único; os 5 primeiros para a 2ª fase; o Police Forces desistiu antes de "
            "começar; Bandaran KB x Lun Bawang não foi jogado) e 2ª fase com os 10 (turno único, sem os pontos da 1ª); "
            "a seletiva de abril e maio (\"B-League Qualifying Tournament\", 8 clubes) fica fora; na 9ª rodada da 2ª "
            "fase, \"Kota Ranger bt Jerudong\" não tem placar (\"[*9] w/o goals rd 9\": a tabela conta a vitória sem os "
            "gols); Wijaya campeão com 25 pontos, 3 à frente do DPMM",
}


def _linha_clf(i: int, x: dict, sit: str, fonte: str, obs: str) -> dict:
    return {"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
            "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": "",
            "situacao": sit, "fonte": fonte, "observacao": obs}


def edicao(of: dict, imp) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [TEXTO[tp]], "conf": {},
         "fonte_jogos": "RSSSF", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "formato": "", "n": 0,
         "ordem_fase": ORDEM_FASE}
    p = ler_rsssf.pagina(tp)
    fid = ler_rsssf.ARQUIVO[tp][:-5]
    jogos = F.rsssf_jogos(tp, p)
    for j in jogos:
        j["fase"], j["grupo"] = FASE[j["fase_rsssf"]], GRUPO.get(j["grupo_rsssf"], "")
        if j["autores"]:
            j["gols"], j["gols_texto"] = imp.autores(j, tp)
    r["jogos"] = jogos
    if tp in imp.TABELA_RSSSF:
        r["obs"].append(imp.TABELA_RSSSF[tp])
    imp.sem_placar(r, tp)
    # as tabelas da RSSSF: a última de cada grupo da 1ª fase e a última da 2ª (a "top final table" de 2002, só com a
    # ordem, fica fora)
    tabs = {}
    for t in p["tabelas"]:
        if t[0]["titulo"].lower().startswith("top final"):
            continue
        chave = (FASE[t[0]["fase"]], GRUPO.get(t[0]["grupo"], "") if FASE[t[0]["fase"]] == "Primeira fase" else "")
        tabs[chave] = F._com_clube(t, tp)
    # o grupo do jogo sai das tabelas dos grupos (em 2003 as rodadas não separam os grupos, e o "Group B" da tabela de
    # cima ficaria em todos); em 2002 confere com o título do grupo na rodada
    grupo_de = {x["clube"]: g for (f, g), t in tabs.items() if f == "Primeira fase" for x in t}
    for j in jogos:
        if j["fase"] == "Primeira fase":
            assert grupo_de[j["mandante"]] == grupo_de[j["visitante"]], (tp, j["mandante"], j["visitante"])
            assert tp != "2002" or j["grupo"] == grupo_de[j["mandante"]], (tp, j)
            j["grupo"] = grupo_de[j["mandante"]]
    for (fase, grupo), t in tabs.items():
        for x in t:
            r["pub"].append({"fase": fase, "grupo": grupo, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                             "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                             "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                             "fonte": f"RSSSF ({fid}: {x['titulo']}{', ' + x['grupo'] if grupo else ''})"})
        # a tabela calculada dos jogos x a da RSSSF
        calc = imp.tabela([j for j in jogos if j["fase"] == fase and j["grupo"] == grupo], 3)
        for x in t:
            cc = calc.get(x["clube"], {})
            a = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
            b = tuple(cc.get(k, 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra"))
            if a != b:
                r["difs"].append(f"tabela, {fase}{' ' + grupo if grupo else ''}, {x['clube']}: RSSSF {a}, jogos {b}")
    # RSSSF x Wikipédia (as três tabelas do artigo)
    wt = wiki.todas(tp)
    ok = 0
    for (fase, grupo), t in tabs.items():
        clubes = {x["clube"] for x in t}
        w = next((w for w in wt if {y["clube"] for y in w} == clubes), None)
        if not w:
            r["difs"].append(f"sem a tabela da Wikipédia de {fase} {grupo}")
            continue
        wd = {y["clube"]: y for y in w}
        for x in t:
            y = wd[x["clube"]]
            if (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]) != (y["jogos"], y["v"], y["e"], y["d"], y["gp"], y["gc"]):
                r["difs"].append(f"tabela RSSSF x Wikipédia, {fase}{' ' + grupo if grupo else ''}, {x['clube']}: "
                                 f"{(x['jogos'], x['v'], x['e'], x['d'], x['gp'], x['gc'])} x "
                                 f"{(y['jogos'], y['v'], y['e'], y['d'], y['gp'], y['gc'])}")
            else:
                ok += 1
    r["conf"]["Wikipédia"] = ok
    # classificação
    segunda = tabs[("Segunda fase", "")]
    fonte2 = f"RSSSF ({fid}: 2ª fase)"
    if tp == "2002":   # a tabela final da Pelita Brunei, no artigo da Wikipédia
        w = next(w for w in wt if {y["clube"] for y in w} == {x["clube"] for x in segunda})
        segunda = [dict(y, pontos=3 * y["v"] + y["e"]) for y in w]
        fonte2 = "Wikipédia (2002 Brunei Premier League, 2ª fase: a tabela final da Pelita Brunei, 6/11/2002)"
        for y in segunda:
            r["pub"].append({"fase": "Segunda fase", "grupo": "", "posicao": y["pos"], "nome_fonte": y["nome"],
                             "clube": y["clube"], "jogos": y["jogos"], "vitorias": y["v"], "empates": y["e"],
                             "derrotas": y["d"], "gols_pro": y["gp"], "gols_contra": y["gc"], "pontos": y["pontos"],
                             "fonte": "Wikipédia (2002 Brunei Premier League; Pelita Brunei, \"Kedudukan Akhir Proton "
                                      "B-League 2002\")"})
    assert segunda[0]["clube"] == of["campeao"], (tp, segunda[0], of)
    for i, x in enumerate(segunda, 1):
        r["clf"].append(_linha_clf(i, x, "campeao" if i == 1 else "", fonte2, "2ª fase"))
    passaram = {x["clube"] for x in segunda}
    fora = sorted((dict(x, grupo_=g) for (f, g), t in tabs.items() if f == "Primeira fase" for x in t
                   if x["clube"] not in passaram),
                  key=lambda x: (-x["pontos"], -(x["gp"] - x["gc"]), -x["gp"]))
    for i, x in enumerate(fora, len(segunda) + 1):
        r["clf"].append(_linha_clf(i, x, "", f"RSSSF ({fid}: 1ª fase, {x['grupo_']})",
                                   f"1ª fase, {x['pos']}º no {x['grupo_']}"))
    r["obs"].append("classificação: os clubes da 2ª fase pela tabela dela, depois os eliminados na 1ª fase pelos pontos "
                    "dela (grupos do mesmo tamanho), saldo e gols pró; os números de cada linha são os da fase que dá a "
                    "posição")
    r["n"] = len(r["clf"])
    n1 = len(fora) // 2 + len(segunda) // 2
    r["fases"] = [("Primeira fase", "grupos", "pontos_corridos", 2), ("Segunda fase", "liga", "pontos_corridos", "")]
    r["formato"] = (f"primeira fase (2 grupos de {n1}, turno único), segunda fase ({len(segunda)} clubes, turno único)")
    return r
