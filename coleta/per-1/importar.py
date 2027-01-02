"""Junta as fontes da 1ª divisão peruana e grava o pacote em data/coleta/per-1/pacote/ e o relatório em docs/coleta/per-1.md.

Fontes, na ordem em que entram:
- RSSSF (ler_rsssf.py): base de jogos, fases, grupos, rodadas, datas e autores dos gols (1930-1942, 1968, 1969, 1975, 1978,
  1980, 1981, 1983, 1984 e 1986 em diante). As tabelas das páginas e as tabelas finais de peruhist.html são a conferência;
  nos anos sem jogos, a tabela final de peruhist.html é a classificação, e sem ela entram o campeão e o vice da Wikipédia.
- Wikipédia em espanhol (wikipedia_jogos.py): jogos de 1926-1929, 1943-1967, 1982 e 1985.
- ESPN (liga per.1, 2005 em diante): hora, estádio, público, gols com minuto e cartões.

Uso: python coleta/per-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
import autores  # noqa: E402
import outras_fontes  # noqa: E402
from clubes_per import CLUBES, clube  # noqa: E402
from conferir import conferir_tabelas, eh_mata, preparar, soma  # noqa: E402
from edicoes import EDICOES, PACOTE, RELATORIO, SLUG, Edicao  # noqa: E402
from explicacoes import CORRIGE, EXPLICACOES, EXTRAS  # noqa: E402
from ler_rsssf import campeoes  # noqa: E402
from rsssf_sul import chave, nota_intervalo, suspenso  # noqa: E402
import ordem_final  # noqa: E402

# ordem das fases (quanto maior, mais longe o clube chegou); os torneios do ano (Apertura, Intermedio, Clausura) e as finais
# de cada um ficam no nível 0: decidem vaga nas finais do campeonato, não o título
NIVEL_FASE = {"": 0, "Grupo do rebaixamento": 0, "Desempate do rebaixamento": 0, "Desempate do 2º lugar": 1, "Segunda fase": 1,
              "Quadrangulares semifinais": 4, "Pentagonais": 3, "Triangulares": 4, "Hexagonal final": 5, "Octogonal final": 5,
              "Quadrangular final": 6, "Finalísima": 6,
              "Terceira fase": 1, "Nacional": 2, "Oitavas de final": 3, "Quartas de final": 4,
              "Desempate da tabela anual": 1, "Fase final": 2, "Semifinal": 5, "Final": 6, "Desempate do título": 6,
              "Liguillas": 1}
WIKI: dict[str, str] = {}
VICES: dict[str, str] = {}
TOPS: dict[str, list] = {}
TOPS_FONTE: dict[str, str] = {}
# PE-015: artilheiros em que a perutops perde para três fontes: temporada -> [(jogador, clube, gols)]
ARTILHEIROS_CORRIGE: dict[str, list[tuple[str, str, int]]] = {
    "1996": [("Waldir Sáenz", "Alianza Lima", 20), ("Adrián Czornomaz", "Universitario", 20)],   # a perutops dá Sáenz 19
}


def nome_fase(f: str, fases: set[str]) -> str:
    if f:
        return f
    return "Primeira fase" if fases - {""} else "Fase única"


def id_edicao(e: Edicao) -> str:
    return re.sub(r"[^0-9a-z]+", "-", chave(e.temporada))


def especial(esp: str) -> str:
    return {"wo_m": "wo", "wo_v": "wo", "awd": "awd", "abd": "abd", "anulado": "n/p", "n/p": "n/p"}.get(esp, "")


def virada_do_ano(e: Edicao, jogos: list[dict]) -> None:
    """PE-010: em 1990 os jogos de janeiro e fevereiro (liguilla final do Regional II e final nacional) são de 1991; a 1ª
    fase começa em abril de 1990."""
    if e.temporada != "1990":
        return
    for j in jogos:
        if j["j"] and j["j"].data and j["j"].data[:7] in ("1990-01", "1990-02"):
            j["j"].data = "1991" + j["j"].data[4:]


def montar(e: Edicao, cps: dict[str, str]) -> dict:
    p = preparar(e)
    virada_do_ano(e, p["jogos"])
    log: list[str] = list(p["log"])
    for x in EXTRAS.get(e.temporada, []):
        p["jogos"].append({"m": x["mandante"], "v": x["visitante"], "gm": x["gm"], "gv": x["gv"], "fase": x.get("fase", ""),
                           "grupo": "", "esp": x.get("esp", ""), "extra": x, "j": None})
    for j in [j for j in p["jogos"] if not j["m"] or not j["v"]]:
        log.append(f"linha lida como jogo e descartada (clube não reconhecido): {j['j'].texto} «{j['j'].mandante} x {j['j'].visitante}»")
        p["jogos"].remove(j)
    difs = conferir_tabelas(p)
    jogos = p["jogos"]
    fases = {j["fase"] for j in jogos}
    # campanha de cada clube (resultado oficial; W.O. vale vitória) e fase mais longe
    clubes = sorted({x for j in jogos for x in (j["m"], j["v"]) if x})
    # RC5-469 (30/12/2026; como na arg-1 e na uru-1): sem os clubes que só jogam os desempates (1991: o Unión Minas e o FBC
    # Aurora, só no "Relagation Playoff"; 1980: o Unión Gonzales Prada, da 2ª divisão, só no desempate do rebaixamento)
    clubes = sorted({x for j in jogos if not ordem_final.eh_desempate(j["fase"]) for x in (j["m"], j["v"]) if x}) or clubes
    if e.sem_jogos:   # edição sem jogos: os clubes são os da tabela final
        clubes = sorted({r["clube"] for tb in p["tabelas"] for r in tb["linhas"] if r["clube"]})
    # RC5-469 (30/12/2026; o RC5-137 das outras ligas): os jogos das fases "Desempate ..." ficam fora dos números da campanha
    # (plano de coleta, "Desempate fora da tabela"); a ordem entre os empatados continua decidida por eles
    # (ordem_final.ordena_desempates, em classificacao)
    calc = soma([j for j in jogos if not ordem_final.eh_desempate(j["fase"])], set(clubes))
    nivel: dict[str, int] = defaultdict(int)
    for j in jogos:
        for x in (j["m"], j["v"]):
            nivel[x] = max(nivel[x], NIVEL_FASE.get(j["fase"], 0))
    # campeão pela lista da RSSSF (peruchamp.html); 1912-1921 (fora da lista principal da RSSSF), pela Wikipédia
    camp_txt = e.campeao_rsssf or cps.get(e.temporada, "") or WIKI.get(e.temporada, "")
    campeao = clube(camp_txt, e.ano_inicio) if camp_txt else None
    if not campeao and camp_txt:
        log.append(f"campeão da lista da RSSSF não reconhecido: {camp_txt}")
    final = classificacao(e, p, calc, nivel, campeao, clubes)
    return {"e": e, "p": p, "difs": difs, "log": log, "clubes": clubes, "campeao": campeao, "camp_txt": camp_txt,
            "final": final, "fases": fases}


def artilheiros_rsssf() -> dict[str, list[tuple[str, str, int]]]:
    """perutops.html: temporada -> [(jogador, clube como na página, gols)], de 1928 a 2025; empate na artilharia vem em
    linhas seguidas sem o ano. "[Uruguay]" depois do nome é a nacionalidade; "[*]" no fim marca o artilheiro do campeão."""
    from ler_rsssf import linhas
    saida: dict[str, list] = defaultdict(list)
    ano = None
    for l in linhas("perutops"):
        # " 1928   Alejandro VILLANUEVA                    Alianza Lima             3  [*]"; "        Felipe RODRIGUEZ [Uruguay] ..."
        m = re.match(r"^\s*(\d{4})?\s+(\S.*?)(?:\s*\[[A-Za-z ]+\])?\s{2,}(\S.*?)\s+(\d{1,2})\s*(?:\[\*\])?\s*$", l)
        if not m or re.search(r"\d", m.group(3)) or re.search(r"No tournament", l):
            continue
        if m.group(1):
            ano = m.group(1)
        if not ano:
            continue
        cap = lambda p: (p[0] + p[1:].capitalize()) if p[0] in "\"'(" else p.capitalize()   # "LOLO" entre aspas
        jog = " ".join(cap(p) if p.isupper() and len(p) > 1 else p for p in m.group(2).split())
        saida[ano].append((jog, m.group(3).strip(), int(m.group(4))))
    return saida


def classificacao(e: Edicao, p: dict, calc: dict, nivel: dict, campeao: str | None, clubes: list[str]) -> list[dict]:
    """Classificação final: a tabela publicada que traz todos os clubes e fecha com os jogos (ordem oficial, pontos com
    punições); sem ela, calculada (fase alcançada, pontos, saldo, gols pró). O campeão da lista oficial fica em 1º."""
    pv = e.pontos_vitoria
    pontos = (lambda v, e_, d: 3 * v + 2 * e_ + d) if 1931 <= e.ano_inicio <= 1942 else (lambda v, e_, d: pv * v + e_)
    # entre as tabelas que fecham com os jogos e trazem todos os clubes, a de mais jogos (a acumulada do ano, quando há)
    ts = [tb for tb in p["tabelas"] if not tb.get("acumulada") and tb.get("ok")]
    # tabela cortada em duas pela linha de rebaixamento ("- - - -"): as duas partes seguidas da mesma página viram uma
    ts += [{**a, "linhas": a["linhas"] + b["linhas"]} for a, b in zip(ts, ts[1:])
           if a["fonte"] == b["fonte"] and not {r["clube"] for r in a["linhas"]} & {r["clube"] for r in b["linhas"]} and
           b["linhas"][0]["pos"] == len(a["linhas"]) + 1]
    # D-02 (11/12/2026): em 1981 e 1983 a tabela com todos os clubes é a da fase regular (30 e 32 J; a liguilla vem depois):
    # só vale a que tem todos os jogos de cada clube. (Nas outras edições com playoff, 2002-2023, a tabela anual continua:
    # a ordem calculada daqui põe na frente quem jogou um desempate; fica para a próxima rodada, com a ordem do ordem_final)
    # RC5-395 (29/12/2026): em 1984 os clubes que só jogaram o repechaje do Regional (Atlético Chalaco e Deportivo Municipal,
    # eliminados) não estão na tabela do Descentralizado, que continua a classificação; eles vêm depois, calculados
    so_rep = {c for c in clubes if all(j["fase"] == "Repechaje do Regional" for j in p["jogos"] if c in (j["m"], j["v"]))} \
        if e.temporada in TABELA_SEM_REPECHAJE else set()
    # RC5-469 (30/12/2026): a tabela candidata continua tendo de trazer também quem só jogou o desempate (que agora fica fora
    # da classificação): sem isso, a tabela de uma fase só passava a valer pela edição toda (1980: a 1ª fase, 30 J, sem a
    # liguilla, ao sair o Unión Gonzales Prada; 1999: o Apertura, 22 J, ao sair o América Cochahuayco)
    com_desempate = set(clubes) | {x for j in p["jogos"] for x in (j["m"], j["v"]) if x and not e.sem_jogos}
    cands = [tb for tb in ts if {r["clube"] for r in tb["linhas"]} == com_desempate - so_rep
             and (e.temporada not in D02_TABELA_DA_FASE or all(r["j"] == calc.get(r["clube"], [0])[0] for r in tb["linhas"]))]
    pub = max(cands, key=lambda tb: sum(r["j"] or 0 for r in tb["linhas"]), default=None)
    if e.sem_jogos:   # sem jogos: a tabela final da RSSSF é a classificação
        pub = next((tb for tb in p["tabelas"] if tb.get("sem_conferencia")), None)
    if e.temporada in TABELAS_CLASS:   # tabela(s) do ano inteiro, emendadas (PE-002, PE-004, PE-006, PE-008)
        por_id = {f"{tb['fonte']}:{tb['t'].linha}": tb for tb in p["tabelas"]}
        partes = [por_id[k] for k in TABELAS_CLASS[e.temporada] if k in por_id]
        vistos: set = set()
        rows = [r for x in partes for r in x["linhas"] if not (r["clube"] in vistos or vistos.add(r["clube"]))]
        if e.temporada in POR_PONTOS:   # 2009 e 2012: as duas liguillas (44 jogos cada clube) por pontos
            rows.sort(key=lambda r: (-(r["pts"] or 0), -((r["gp"] or 0) - (r["gc"] or 0))))
        pub = {**partes[0], "fonte": "+".join(f"{x['fonte']}:{x['t'].linha}" for x in partes), "linhas": rows} if partes else pub
    elif e.temporada in SOMA_ANO:   # 2001, 2004, 2005: sem tabela acumulada na página; a soma do Apertura e do Clausura (PE-008)
        pub = None
    linhas = []
    if pub:
        parcial = any(r["v"] is None for r in pub["linhas"])
        for k, r in enumerate(pub["linhas"], 1):
            pts, nota = PONTOS_ES.get((e.temporada, r["clube"]), (r["pts"], ""))
            ajuste = None if None in (r["v"], r["e"], r["d"], pts) else pts - pontos(r["v"], r["e"], r["d"])
            linhas.append({"clube": r["clube"], "j": r["j"], "v": r["v"], "e": r["e"], "d": r["d"], "gp": r["gp"], "gc": r["gc"],
                           "pts": pts, "ajuste": ajuste, "obs": r.get("obs", ""), "nota_ajuste": nota,
                           "fonte": f"RSSSF ({pub['fonte']}{', tabela parcial' if parcial else ''})"})
        # a ordem publicada vale; empates sem número herdam a posição de cima
        # RC5-469 (30/12/2026): entre os empatados na tabela publicada, a ordem do desempate
        if not parcial:
            ordem_final.ordena_desempates(linhas, p["jogos"], nivel, lambda r: r["pts"], pv)
    elif e.sem_jogos and 1912 <= e.ano_inicio <= 1921:   # Liga Peruana (D-06 A, PE-019): a ordem e os participantes da página
        from ler_rsssf import ranking_liga
        for pos, nome, nums in ranking_liga(e.ano_inicio):
            c = clube(nome, e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                # PE-019: os números que a página dá (1912: os pontos; 1919: a linha do campeão)
                n_ = [int(x) for x in re.findall(r"\d+", nums)]
                j_, v_, e_, d_, gp_, gc_, pts_ = n_ if len(n_) == 7 else [None] * 6 + [n_[0] if len(n_) == 1 else None]
                linhas.append({"clube": c, "j": j_, "v": v_, "e": e_, "d": d_, "gp": gp_, "gc": gc_, "pts": pts_,
                               "ajuste": None, "obs": "" if pos else "participante (a página não dá a posição)",
                               "fonte": f"RSSSF (peru{e.ano_inicio}: ordem{'' if pos else ' e participantes'})"})
    elif e.sem_jogos:   # sem jogos e sem tabela: só o campeão e o vice da Wikipédia
        vice = VICES.get(e.temporada, "")
        for nome in [campeao or ""] + re.split(r"\s+and\s+|,\s*", vice):
            c = nome if nome == campeao else clube(nome.strip(), e.ano_inicio)
            if c and all(r["clube"] != c for r in linhas):
                linhas.append({"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                               "ajuste": None, "obs": "", "fonte": "lista de campeões da Wikipédia em inglês (campeão e vice)"})
    else:
        aj: dict[str, int] = {}
        if e.temporada in D02_TABELA_DA_FASE:   # a punição ou o bônus da tabela da fase regular continua (CH-015)
            sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
            aj = ordem_final.ajustes_publicados(p, clubes, pv)
        for c in clubes:
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                           "pts": pontos(x[1], x[2], x[3]) + aj.get(c, 0), "ajuste": aj.get(c, 0), "obs": "",
                           "fonte": "calculada (fase alcançada, pontos, saldo, gols pró)"})
        for r in linhas:   # RC5-476 e RC5-501: os pontos da tabela oficial que os jogos não dão
            if (aj_ := AJUSTE_PONTOS.get((e.temporada, r["clube"]))):
                r.update(pts=r["pts"] + aj_[0], ajuste=r["ajuste"] + aj_[0], nota_ajuste=aj_[1])
        linhas.sort(key=lambda r: (-nivel[r["clube"]], -r["pts"], -(r["gp"] - r["gc"]), -r["gp"], r["clube"]))
        if e.temporada in ORDEM_DA_PAGINA:   # D-263, item 4, e D-74: dentro da fase alcançada, a ordem da tabela da página
            por_id = {f"{tb['fonte']}:{tb['t'].linha}": tb for tb in p["tabelas"] if "t" in tb}
            tb_ = por_id.get(ORDEM_DA_PAGINA[e.temporada])
            if tb_:
                pos_ = {r["clube"]: k for k, r in enumerate(tb_["linhas"])}
                linhas.sort(key=lambda r: (-nivel[r["clube"]], pos_.get(r["clube"], 999)))
                for r in linhas:
                    r["fonte"] = (f"calculada (números dos jogos; ordem da tabela oficial da RSSSF, {ORDEM_DA_PAGINA[e.temporada]}, "
                                  "com o bônus da liga de reservas)" if e.temporada in BONUS_RESERVAS else
                                  f"calculada (números dos jogos; ordem da tabela da RSSSF, {ORDEM_DA_PAGINA[e.temporada]})")
                # RC5-592 (02/01/2027; D-74 e D-229): também J, V, E, D e gols são os da tabela oficial; onde diferem dos
                # jogos, a nota diz o motivo (NUMEROS_DA_PAGINA). Pontos = PT da tabela (sem o bônus), ajuste = PT - conta
                tab_ = {t["clube"]: t for t in tb_["linhas"]}
                for r in linhas:
                    t = tab_.get(r["clube"])
                    if not t or None in (t["j"], t["v"], t["e"], t["d"], t["gp"], t["gc"], t["pts"]):
                        continue
                    r["fonte"] = (f"RSSSF (tabela oficial, {ORDEM_DA_PAGINA[e.temporada]}: ordem e números; a ordem com o "
                                  "bônus da liga de reservas)")
                    antes = (r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"])
                    depois = (t["j"], t["v"], t["e"], t["d"], t["gp"], t["gc"])
                    aj_t = t["pts"] - pontos(t["v"], t["e"], t["d"])
                    if antes == depois and aj_t == r["ajuste"] and t["pts"] == r["pts"]:
                        continue
                    motivo = NUMEROS_DA_PAGINA.get((e.temporada, r["clube"]), "diferença de 1 gol sem explicação na página")
                    nota = (f"números da tabela oficial ({ORDEM_DA_PAGINA[e.temporada].split(':')[0]}): {t['j']} J, "
                            f"{t['v']}-{t['e']}-{t['d']}, {t['gp']}-{t['gc']}; pelos jogos do pacote {antes[0]} J, "
                            f"{antes[1]}-{antes[2]}-{antes[3]}, {antes[4]}-{antes[5]} ({motivo})")
                    r.update(j=t["j"], v=t["v"], e=t["e"], d=t["d"], gp=t["gp"], gc=t["gc"], pts=t["pts"], ajuste=aj_t)
                    r["nota_ajuste"] = f"{r['nota_ajuste']}; {nota}" if r.get("nota_ajuste") else nota
        if e.temporada in D02_FASE_FINAL:   # na fase alcançada, a ordem da tabela publicada da fase final (D-02)
            sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
            fases_o = ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv)
            linhas.sort(key=lambda r: ordem_final.chave(r["clube"], nivel, fases_o, r["pts"], r["gp"] - r["gc"], r["gp"], j=r["j"]))
        # parte 3b do parecer de 23/12/2026: quem jogou o "Grupo do rebaixamento" fica, entre eles, na ordem da tabela
        # publicada do grupo e abaixo de quem não o jogou (D-02; ordem_final.ordem_rebaixamento, comum). Só muda onde a
        # fonte tem a tabela do grupo e a classificação é calculada: 1930 e 1980 (RSSSF), 1982 (Wikipédia em espanhol,
        # "Liguilla por la permanencia": Sport Boys 2º, Atlético Chalaco 3º). Quem só jogou o desempate do rebaixamento
        # (1980: o Unión Gonzales Prada, da 2ª divisão, contra o Coronel Bolognesi) ficava no fim; desde o RC5-469
        # (30/12/2026) fica fora da classificação (montar)
        sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
        if any("t" in tb and tb["t"].fase == "Grupo do rebaixamento" for tb in p["tabelas"]):
            ordem_final.ordem_rebaixamento(p, linhas, nivel, NIVEL_FASE, eh_mata, pv)
            so_desempate = {c for c in clubes
                            if all(ordem_final.eh_desempate(j["fase"]) for j in p["jogos"] if c in (j["m"], j["v"]))}
            linhas.sort(key=lambda r: r["clube"] in so_desempate)   # (ordenação estável: o resto fica como está)
        # RC5-469 (30/12/2026): fora da campanha, os desempates decidem a ordem entre os empatados
        ordem_final.ordena_desempates(linhas, p["jogos"], nivel, lambda r: r["pts"], pv,
                                      ordem_final.ordem_fases(p, p["jogos"], NIVEL_FASE, eh_mata, pv))
    if pub and not e.sem_jogos:   # clubes com jogos que a tabela usada não tem vêm depois, calculados
        # (vitórias, depois pontos, saldo, gols pró e o nome: só as vitórias deixava o empate na ordem do set, que muda de
        # uma execução para outra; 1984: Deportivo Municipal e Atlético Chalaco, 0 vitórias)
        _x = lambda c: calc.get(c, [0] * 6)
        for c in sorted(set(clubes) - {r["clube"] for r in linhas},
                        key=lambda c: (-_x(c)[1], -pontos(_x(c)[1], _x(c)[2], _x(c)[3]), -(_x(c)[4] - _x(c)[5]), -_x(c)[4], c)):
            x = calc.get(c, [0] * 6)
            linhas.append({"clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5],
                           "pts": pontos(x[1], x[2], x[3]), "ajuste": 0, "obs": "", "fonte": "calculada (fora da tabela usada)"})
    if not e.sem_jogos:   # clube sem jogo válido na edição (2021, Carlos Stein: só um jogo anulado) fica de fora (PE-006)
        linhas = [r for r in linhas if r["j"] or r["clube"] == campeao]
    if e.temporada == "2021":
        # PE-006 e PE-007: a tabela anual da RSSSF é de antes do TAS (21/01/2022), que anulou o 3-0 dado ao Cusco sobre o
        # Cienciano (vale o 2-2 de campo): Cusco 23 pontos, Cienciano 39; rebaixados Cusco FC e Alianza Universidad
        for r in linhas:
            if r["clube"] == "Cusco FC":
                r.update(v=r["v"] - 1, e=r["e"] + 1, pts=r["pts"] - 2, gp=r["gp"] - 1, gc=r["gc"] + 2, obs="Relegated (TAS)")
            elif r["clube"] == "Cienciano":
                r.update(d=r["d"] - 1, e=r["e"] + 1, pts=r["pts"] + 1, gp=r["gp"] + 2, gc=r["gc"] - 1)
            elif r["clube"] == "Universidad San Martín":
                r["obs"] = "salvo da queda pela decisão do TAS"
        linhas.sort(key=lambda r: -(r["pts"] or 0))
    if campeao and linhas and linhas[0]["clube"] != campeao and any(r["clube"] == campeao for r in linhas):
        c = next(r for r in linhas if r["clube"] == campeao)
        linhas.remove(c)
        linhas.insert(0, c)
    # vice da lista da Wikipédia (o finalista, nos anos com final) logo abaixo do campeão
    vice = clube(VICES.get(e.temporada, ""), e.ano_inicio) if VICES.get(e.temporada) else None
    if vice and vice != campeao and len(linhas) > 2 and linhas[1]["clube"] != vice and any(r["clube"] == vice for r in linhas):
        v = next(r for r in linhas if r["clube"] == vice)
        linhas.remove(v)
        linhas.insert(1, v)
    for k, r in enumerate(linhas, 1):
        r["pos"] = k
    if e.temporada in BONUS_RESERVAS:   # D-267: o bônus da liga de reservas na observação (fracionário; ver ORDEM_DA_PAGINA)
        bonus = bonus_reservas(BONUS_RESERVAS[e.temporada])
        for r in linhas:
            if r["clube"] in bonus:
                b_, t_ = (x.replace(".", ",") for x in bonus[r["clube"]])
                nota = (f"bônus da liga de reservas +{b_} (um quarto dos pontos do time de reservas): {t_} pontos na tabela "
                        f"oficial ({BONUS_RESERVAS[e.temporada]}), que dá a ordem (D-267); o bônus não entra em pontos nem em "
                        "ajuste_pontos (fracionário)")
                r["nota_ajuste"] = f"{r['nota_ajuste']}; {nota}" if r.get("nota_ajuste") else nota
    return linhas


TABELAS_CLASS = {
    "1970": ["peruhist:978", "peruhist:988"], "1972": ["peruhist:1078", "peruhist:1059"], "1973": ["peruhist:1120", "peruhist:1099"],
    "1974": ["peruhist:1166", "peruhist:1141"], "1977": ["peruhist:1297", "peruhist:1278"],
    "1979": ["peruhist:1404", "peruhist:1415", "peruhist:1385"],
    "1998": ["peru98:718", "peru98:722"], "2000": ["peru00:784", "peru00:795"], "2009": ["peru09:714", "peru09:909"],
    "2012": ["peru2012:734", "peru2012:751"], "2020": ["peru2020:919"], "2021": ["peru2021:783"],
}
POR_PONTOS = {"2009", "2012"}
# D-263, item 4, e D-74 (30/12/2026; RC5-407): a tabela da página dá a ordem dentro da fase alcançada quando os pontos dela
# têm o bônus que os jogos não dão. 1934: a "Final Table" (peru34:18) soma os pontos de bônus da liga de reservas (o Sucre
# 3º com 19 + 3,75, o Sport Boys 4º com 19 + 3); com o W.O. do Sport Boys sobre o Circolo (RC5-407) os dois ficam com 19
# e, pelo saldo, o Sport Boys subia a 3º. A tabela não fecha com os jogos (o Circolo, que desistiu, tem 0 ponto nos W.O.;
# o Sporting Tabaco 13-14 na página, 11-12 nos jogos), por isso os números eram os dos jogos (desde o RC5-592, 02/01/2027,
# são os da tabela: NUMEROS_DA_PAGINA).
# D-267 (Guilherme, 30/12/2026; RC5-476): vale a tabela oficial publicada (D-74) também em 1931 e 1933, com o bônus da liga
# de reservas: 1931 3º Alianza Frigorífico (25 + 6,75 = 31,75; o Atlético Chalaco, 25 + 3, cai a 5º), 1933 3º Ciclista
# Lima (17 + 5,50 = 22,50; Sucre 22,25, Sport Boys 22). As duas tabelas não fecham com os jogos (1931: gols do Chalaco e
# de outros três; 1933: Sport Progreso e Circolo com 9 J, 8 no pacote), por isso também os números eram os dos jogos (desde
# o RC5-592, os da tabela).
# Em 1932 a tabela publicada já é a classificação, e a ordem com o bônus é a mesma; em 1934 a ordem já era a da página.
# O bônus é fracionário (um quarto dos pontos da liga de reservas: 6,75) e o banco guarda pontos e ajuste_pontos inteiros
# (carregar_pacotes.num faz int()): ele vai na observação de cada clube (BONUS_RESERVAS), não no ajuste_pontos
ORDEM_DA_PAGINA = {"1931": "peru31:18", "1933": "peru33:22", "1934": "peru34:18"}
BONUS_RESERVAS = {"1931": "peru31", "1932": "peru32", "1933": "peru33", "1934": "peru34"}
# RC5-592 (revisão de 02/01/2027; D-74 e D-229): nas edições de ORDEM_DA_PAGINA, J, V, E, D e gols da classificação são os
# da tabela oficial (a ordem já era a dela). Nos jogos, o W.O. fica sem gols (D-229); a página conta os gols de campo e,
# em 1933, o W.O. como derrota dos dois ("walkover -1 pt"). Sem motivo aqui: "diferença de 1 gol sem explicação na página"
# (1931: Atlético Chalaco, Sportivo Tarapacá, Unión Buenos Aires e Sportivo Unión; nenhum W.O. nem nota da página explica)
_WO33 = ("a página conta o Circolo x Sport Progreso, \"originally 1-1, considered W.O. per both\" (peru33), como derrota "
         "dos dois, com os gols de campo, e -1 ponto pelo W.O. (\"walkover -1 pt\"): ajuste -1; nos jogos ele é \"awd\" sem "
         "gols e sem vencedor (D-229)")
NUMEROS_DA_PAGINA: dict[tuple[str, str], str] = {
    ("1933", "Sport Progreso"): _WO33,
    ("1933", "Circolo Sportivo Italiano"): _WO33,
    ("1934", "Universitario"): "a página conta os gols de campo dos W.O. Sporting Tabaco x Universitario (\"finished 2-2\") "
                               "e Universitario x Ciclista Lima (\"finished 1-1\"); nos jogos os W.O. ficam sem gols (D-229)",
    ("1934", "Sporting Tabaco"): "a página conta os gols de campo do W.O. Sporting Tabaco x Universitario (\"The match "
                                 "finished 2-2\"); nos jogos o W.O. fica sem gols (D-229)",
    ("1934", "Ciclista Lima"): "a página conta os gols de campo do W.O. Universitario x Ciclista Lima (\"The match finished "
                               "1-1\"); nos jogos o W.O. fica sem gols (D-229)",
}
# (temporada, clube) -> (ajuste inteiro, motivo): os pontos da tabela oficial que os jogos não dão (3-2-1)
AJUSTE_PONTOS: dict[tuple[str, str], tuple[int, str]] = {
    # RC5-476 e D-267: nota 2 da página ("Federación Universitaria and Ciclista Lima were both deducted 1 point because of
    # walk-over defeats"): na tabela, 21 e 15 (os jogos dão 22 e 16)
    ("1931", "Universitario"): (-1, "-1 ponto pela derrota por W.O. (nota 2 da peru31: \"deducted 1 point because of "
                                    "walk-over defeats\"); 21 na tabela oficial"),
    ("1931", "Ciclista Lima"): (-1, "-1 ponto pela derrota por W.O. (nota 2 da peru31: \"deducted 1 point because of "
                                    "walk-over defeats\"); 15 na tabela oficial"),
    # RC5-501: o Circolo desistiu depois de 3 jogos; "their 5 remaining matches were awarded to their opponents, Circolo
    # gaining 0 pts" (peru34): 4 pontos na tabela (0-1-7), não 9 (as 5 derrotas por W.O. com 1 ponto cada)
    ("1934", "Circolo Sportivo Italiano"): (-5, "-5 pontos: as 5 derrotas por W.O. depois da desistência valem 0 ponto "
                                                "(peru34: \"their 5 remaining matches were awarded to their opponents, "
                                                "Circolo gaining 0 pts\"); 4 na tabela oficial"),
}


def bonus_reservas(pagina: str) -> dict[str, tuple[str, str]]:
    """D-267: {clube: (bônus, total)} da "Final Table" da 1ª divisão (a primeira da página, colunas "PT - bonus - PTS"),
    com os números como a página os escreve ("6.75", "31.75"). O ler_rsssf.linhas tira as duas colunas (a tabela é lida
    como as outras); aqui vem o texto cru."""
    import rsssf_sul
    from ler_rsssf import PASTA
    saida: dict[str, tuple[str, str]] = {}
    dentro = False
    for l in rsssf_sul.texto(PASTA / f"{pagina}.html"):
        l = l.replace("–", "-").replace("—", "-")   # (travessão no cabeçalho: "GA – PT – bonus - PTS")
        if re.search(r"\bPT\s*-?\s*bonus\b", l):
            dentro = True
            continue
        if dentro and re.match(r"\s*NB:", l):
            break
        m = re.match(r"^\s*\d+\.\s+(\S.*?)\s{2,}(?:\d+\s*-\s*){6}\d+\s*(?:-\s*)?(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)", l) \
            if dentro else None
        if m and (c := clube(re.sub(r"\s*\(Callao\)$", "", m.group(1)), int("19" + pagina[-2:]))):
            saida[c] = (m.group(2), m.group(3))
    return saida
TABELA_SEM_REPECHAJE = {"1984"}   # RC5-395: a tabela do Descentralizado sem os eliminados no repechaje do Regional
# PE-018 (plano da revisão de 03/12): pontos da tabela acumulada da Wikipédia em espanhol, no lugar dos da RSSSF (Alianza Lima
# 77, Ayacucho 27 e César Vallejo 61, sem origem conhecida para os ajustes): (temporada, clube) -> (pontos, motivo do ajuste)
PONTOS_ES: dict[tuple[str, str], tuple[int, str]] = {
    ("2022", "Alianza Lima"): (75, ""), ("2022", "Ayacucho"): (26, ""),
    ("2022", "César Vallejo"): (60, "-3 pontos (Resolución N° 046-CCL-FPF-2022), pela Wikipédia em espanhol"),
}
SOMA_ANO = {"2001", "2004", "2005"}
# ECU3-001 (24/12/2026; lista revisao/ECU3/fase_final_banco_saida.txt): em 1985 a ordem da Liguilla Final é a da tabela
# publicada dela (peruhist: Universitario 11, UTC 8, Los Espartanos 5, Alianza 3, Mannucci 3, Municipal 3, com o bônus); nos
# anos de pontos levados (1959, 1969: "accumulated points") a ordem é a dos pontos do ano, como já estava
D02_FASE_FINAL = {"1985"}
D02_TABELA_DA_FASE = {"1981", "1983", "1995"}   # a tabela com todos os clubes é só da fase regular (D-02, 11/12/2026)
# 1995 (24/12/2026): a tabela da 1ª fase (30 J, peru95 linha 16) passou a ser lida inteira pelo leitor comum (saldo "+49"
# antes dos pontos); sem a trava ela virava a classificação no lugar da calculada (a Liguilla Final soma 44 J)


# PE-014: rebaixados pela Wikipédia em espanhol (rebaixados_es.py), só os que jogaram a edição; de 1984 a 1991 (Regionais),
# também só os que não jogam a edição seguinte
REBAIXADOS: dict[str, set[str]] = {}
# PE-003 (11/12/2026): anos que a lista da Wikipédia em espanhol não traz; vale a RSSSF (1979: o León de Huánuco perdeu o
# "Relegation Playoff", peruhist:1428 "[Relegated]"; a linha usada na classificação é a do grupo, "[To Relegation Playoff]")
REBAIXADOS_RSSSF: dict[str, set[str]] = {"1979": {"León de Huánuco"}}
_NOME_ES = {"Sportivo Jorge Chávez": "Jorge Chávez", "Jorge Washingthon": "Jorge Washington", "Lawn Tennis": "Lawn Tennis de la Exposición",
            "FBC Piérola": "Piérola", "La Joya-Iqueño": "Juventud La Joya", "Deportivo Pacífico": "Sport Pacífico",
            "Deportivo Binacional": "Binacional"}   # grafias da es que as REGRAS não pegam


def situacao(r: dict, campeao: str | None, k: int, temporada: str = "") -> str:
    if r["clube"] == campeao:
        return "campeao"
    if k == 2 and campeao:
        return "vice"
    if r["clube"] in REBAIXADOS.get(temporada, ()) or r["clube"] in REBAIXADOS_RSSSF.get(temporada, ()):
        return "rebaixado"
    # PE-003: só "Relegated" explícito; "to Relegation Group/Playoff" não é queda
    if re.search(r"(?<!to )\brelegated\b|descend|rebaix", r.get("obs", ""), re.I):
        return "rebaixado"
    return ""


def _csv(arquivo: str, cab: list[str], linhas: list[list]) -> None:
    PACOTE.mkdir(parents=True, exist_ok=True)
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        for l in linhas:
            w.writerow(["" if x is None else x for x in l])


# Revisão de 30/12/2026 (parecer, parte 3, item 4): a nota da página em inglês sobre pênaltis e prorrogação ("4-2 pen", "aet",
# "a.e.t.", "penalties") entrava crua na observação. Traduzida no padrão das outras ligas (per-2 nota_pt, RC5-398; uru-3):
# "pênaltis 4-2" (os gols do mandante primeiro, como a página) e "com prorrogação"; o resto do texto fica como a página
# escreve. Sem os pênaltis nas colunas, os da nota vão para elas
_NOTA_PT = [
    (r"\(?\b(\d{1,2})-(\d{1,2}) on penalty shootout\)?", r"pênaltis \1-\2"),
    (r"\baet, (\d{1,2})-(\d{1,2}) pen\b", r"com prorrogação; pênaltis \1-\2"),
    (r"\b(\d{1,2})-(\d{1,2}) pen \(no extra time(?: played)?\)", r"pênaltis \1-\2 (sem prorrogação)"),
    (r"^(\S.*?) win (\d{1,2})-(\d{1,2}) on pen\b\.?", r"pênaltis \2-\3, vitória do \1"),
    (r"\b(\d{1,2})-(\d{1,2}) (?:on )?(?:pen|pens|penalties)\b\.?", r"pênaltis \1-\2"),
    (r"^(\S.*?) on pen\b\.?$", r"vitória do \1 nos pênaltis"),
    (r"\s*\(a\.e\.t\.\)", r"; com prorrogação"),
    (r"\ba\.e\.t\.|\baet\b", r"com prorrogação"),
    (r"(pênaltis \d{1,2}-\d{1,2})\]\s*\[", r"\1; "),   # ("2-3 pen]   [Monumental “U” Stadium, Lima", per-1 2020)
    (r"(pênaltis \d{1,2}-\d{1,2}) (?=[A-Z])", r"\1; "),
    (r"^(.+?) to Copa Libertadores$", r"\1 classificado para a Copa Libertadores"),
]


def nota_pt(x) -> None:
    """Traduz a nota da página do jogo x (pênaltis e prorrogação) e põe nas colunas os pênaltis que só a nota traz."""
    if not x or not x.nota:
        return
    n = x.nota
    for a, b in _NOTA_PT:
        n = re.sub(a, b, n)
    pens = re.findall(r"pênaltis (\d{1,2})-(\d{1,2})", n)
    if x.pen_m is None and x.pen_v is None and len(pens) == 1:
        x.pen_m, x.pen_v = int(pens[0][0]), int(pens[0][1])
    x.nota = n


def gravar(eds: list[dict]) -> None:
    (PACOTE).mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Campeonato Peruano", "nome_curto": "Peruano", "tipo": "liga", "nivel": 1, "pais": "PER",
        "pais_nome": "Peru", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Peruano",
        "menu_painel": "Peru · 1ª divisão", "do_painel": "do Campeonato Peruano", "o_painel": "o Campeonato Peruano",
        "observacao": "1ª divisão peruana de 1912 a 2025, um campeão por ano (sem campeonato em 1922-1925 e 1936). 1912-1921: "
                      "Liga Peruana de Football, só com campeão e vice. Sem jogos em 1970-1974, 1976, 1977 e 1979 (só a tabela "
                      "final); jogos incompletos em 1926, 1982, 1984, 1986, 1988-1991 e 2003."},
        ensure_ascii=False, indent=1), encoding="utf-8")
    L = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    so_tabela: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for d in eds:
        e, p = d["e"], d["p"]
        eid = id_edicao(e)
        fases = d["fases"]
        # (o nome no fim desempata: 1991, as quartas do Regional e do Regional II empatam e a ordem dependia do set)
        # (jogo dos EXTRAS: a linha da página no fonte_id, "rsssf:peru89:383"; antes contava 0 e a fase só de EXTRAS ia
        # para o começo, com a final antes das quartas: parte 3b do parecer de 23/12/2026)
        def _linha(j: dict) -> int | None:
            if j["j"]:
                return j["j"].linha
            m_ = re.match(r"rsssf:[^:]+:(\d+)$", j["extra"].get("fonte_id", ""))
            return int(m_.group(1)) if m_ else None
        ordem_f = sorted(fases, key=lambda f: (NIVEL_FASE.get(f, 0),
                                               min((x for j in p["jogos"] if j["fase"] == f and (x := _linha(j)) is not None),
                                                   default=0), f))
        for k, f in enumerate(ordem_f, 1):
            js = [j for j in p["jogos"] if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"] and j["grupo"] != "Interzonal"})
            mata = eh_mata(f) and f != "Repechaje"
            pares = Counter(frozenset((j["m"], j["v"])) for j in js)
            serie = ("jogo_unico" if max(pares.values(), default=1) == 1 else "ida_volta") if mata else "pontos_corridos"
            tipo = "mata_mata" if mata else ("grupos" if len(grupos) >= 2 else "liga")
            L["fases"].append([e.temporada, k, nome_fase(f, fases), tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
        n = 0
        gols_ed = autor_ed = 0
        og = outras_fontes.ogol(e, p["jogos"])
        es = outras_fontes.espn(e, p["jogos"])
        d["ogol"], d["espn"] = og, es
        idx = {id(j): k for k, j in enumerate(p["jogos"])}
        for k, g in og["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"ogol:{g[nm]}"].append(e.ano_inicio)
            x = j["j"]
            if (g["gols_mandante"], g["gols_visitante"]) != (x.gm, x.gv) and x.gm is not None and g["gols_mandante"] is not None:
                d["log"].append(f"placar diferente no ogol — {j['m']} x {j['v']} ({x.data}): RSSSF {x.gm}-{x.gv}, ogol "
                                f"{g['gols_mandante']}-{g['gols_visitante']}; fica o da RSSSF")
            dd = outras_fontes._dia(g["data"])
            dr = outras_fontes._dia(x.data)
            if dr and dd and abs(dr - dd) > 3:
                d["log"].append(f"data diferente no ogol — {j['m']} x {j['v']}: RSSSF {x.data}, ogol {g['data']}; fica a da RSSSF")
        for k, g in es["ligado"].items():
            j = p["jogos"][k]
            for lado, nm in (("m", "mandante"), ("v", "visitante")):
                nomes_fonte[j[lado]][f"espn:{g[nm]}"].append(e.ano_inicio)
        for j in sorted(p["jogos"], key=lambda j: (ordem_f.index(j["fase"]), j["j"].linha if j["j"] else 10 ** 6)):
            n += 1
            pid = f"{eid}-{n:04d}"
            x = j["j"]
            ex = j.get("extra")
            usados |= {j["m"], j["v"]}
            if x:
                pref = "wikipedia" if x.texto.startswith("wiki") else "rsssf"
                nomes_fonte[j["m"]][f"{pref}:{x.mandante}"].append(e.ano_inicio)
                nomes_fonte[j["v"]][f"{pref}:{x.visitante}"].append(e.ano_inicio)
            gm, gv = j["gm"], j["gv"]
            esp = especial(j["esp"])
            obs = []
            if j["esp"] in ("wo_m", "wo_v"):
                venc = j["m"] if j["esp"] == "wo_m" else j["v"]
                if gm is not None:   # jogo disputado, pontos dados pelo tribunal: o placar de campo vai para a observação
                    obs.append(f"pontos para o {venc} (decisão fora de campo); placar em campo {gm}-{gv}")
                    # RC5-407 (29/12/2026; plano de coleta e D-229): com vencedor e sem placar oficial é "wo" ("awd"
                    # sem gols é a derrota para os dois)
                    esp = "wo"
                else:
                    obs.append(f"W.O.: vitória do {venc} (a tabela conta a vitória sem gols)")
                gm = gv = None
            if x and x.gm_of is not None and (x.gm, x.gv) != (x.gm_of, x.gv_of):
                obs.append(f"placar em campo {x.gm}-{x.gv}" if x.gm is not None else "decidido fora de campo")
            if x and getattr(x, "ambos_perdem", False):   # "both awarded 0-3" (PER2-012, PER3-003, 24/12/2026)
                obs.append("derrota dada aos dois clubes, sem vencedor")
            if j["esp"] == "abd":
                obs.append(f"abandonado ou suspenso{f' com {x.gm}-{x.gv}' if x and x.gm is not None else ''}; não vale na tabela")
                gm = gv = None
            if j["esp"] == "anulado":
                obs.append(f"jogo anulado{f' ({x.gm}-{x.gv})' if x and x.gm is not None else ''}")
                gm = gv = None
            nota_pt(x)   # (pênaltis e prorrogação em português: revisão de 30/12/2026)
            if x and x.nota:
                obs.append(x.nota)
            if j["grupo"] == "Interzonal":
                obs.append("jogo interzonal")
            texto_autores = x.gols_texto if x else ""
            publico = autores.publico(texto_autores) if texto_autores else None
            sep = None
            if x and gm is not None and esp == "" and autores.eh_autores(texto_autores):
                sep = autores.separar(texto_autores, gm, gv)
            if gm is not None:
                gols_ed += gm + gv
            if sep:
                for lado, gs in ((j["m"], sep[0]), (j["v"], sep[1])):
                    for g in gs:
                        L["gols"].append([pid, lado, g["jogador"], g["minuto"], g["acrescimo"], g["tipo"], "RSSSF"])
                        autor_ed += 1
            # gols de outra fonte escritos à mão (explicacoes.CORRIGE, "gols_wiki": 1991, o "Play-off Revalidación" pela
            # Wikipédia em espanhol, decisão do Guilherme de 30/12/2026)
            for lado, jog, mi, tp in j.get("gols_wiki", []):
                L["gols"].append([pid, lado, jog, mi, None, tp, "Wikipédia (es)"])
                autor_ed += 1
            if ex:
                for lado, jog, mi, tp in ex.get("gols", []):
                    L["gols"].append([pid, lado, jog, mi, None, tp, "RSSSF"])
                    autor_ed += 1
                if ex.get("obs"):
                    obs.append(ex["obs"])
            local = x.local if x else None
            loc_clube = clube(local, e.ano_inicio) if local else None
            estadio = (ex or {}).get("estadio") or j.get("estadio") or (f"Estádio do {loc_clube}" if loc_clube else local)
            cidade = (ex or {}).get("cidade") or j.get("cidade")
            rodada, data, hora = (x.rodada if x else ex.get("rodada")), (x.data if x else ex.get("data")), j.get("hora")
            publico = publico or j.get("publico")   # (explicacoes.CORRIGE: 1991, pela Wikipédia em espanhol)
            base = (("wikipedia" if x.texto.startswith("wiki") else "rsssf") if x else
                    ("wikipedia" if ex["fonte_id"].startswith("wikipedia:") else "rsssf"))
            fonte_id = ((f"wikipedia:{x.texto[5:]}" if base == "wikipedia" else f"rsssf:{x.texto}") if x else ex["fonte_id"])
            k = idx[id(j)]
            go = og["ligado"].get(k)
            if go:
                fonte_id += f" ogol:{go['id']}"
                rodada = rodada or go.get("rodada")
                data = data or (go["data"] if go["data"][:4] != "0000" else None)
            ge = es["ligado"].get(k)
            if ge:
                fonte_id += f" espn:{ge['id']}"
                loc = outras_fontes._local(ge)
                hora = loc.strftime("%H:%M") if loc.strftime("%H:%M") != "21:00" or ge["data_hora"][11:16] != "00:00" else None
                data = data or loc.date().isoformat()
                estadio = ge.get("estadio") or estadio
                cidade = ge.get("cidade") or cidade
                publico = publico or (ge.get("publico") or None)
                gl, ct = outras_fontes.lances_espn(ge)
                if gm is not None and esp == "" and sum(1 for g in gl if g["lado"] == "home") == gm and                         sum(1 for g in gl if g["lado"] == "away") == gv and all(g["jogador"] for g in gl):
                    if sep:   # a ESPN traz o minuto: troca os gols da RSSSF pelos dela
                        L["gols"] = [r for r in L["gols"] if r[0] != pid]
                        autor_ed -= gm + gv
                    for g in gl:
                        L["gols"].append([pid, j["m"] if g["lado"] == "home" else j["v"], g["jogador"], g["minuto"], g["acrescimo"],
                                          g["tipo"], "ESPN"])
                        autor_ed += 1
                    sep = sep or True
                for c in ct:
                    if c["jogador"]:
                        L["cartoes"].append([pid, j["m"] if c["lado"] == "home" else j["v"], c["jogador"], c["minuto"], c["acrescimo"],
                                             c["cor"], "ESPN"])
            # D-228 (25/12/2026): a página dá só o intervalo; a data que o leitor deu (o 1º dia, para casar com a ESPN e o
            # ogol, como antes) sai: fica a da ESPN ou a do ogol, se o jogo casou; senão, sem data e com o intervalo
            if x and getattr(x, "data_intervalo", False) and getattr(x, "data_entre", None) and data == x.data:
                data = loc.date().isoformat() if ge else (go["data"] if go and go["data"][:4] != "0000" else None)
                if not data:
                    obs.append(nota_intervalo(x.data_entre))
            # D-259 (29/12/2026; o QU-005 como regra comum, rsssf_sul.suspenso): jogo suspenso e completado em outro dia: a
            # data em que começou, com a nota "suspenso em ... e completado em ..." no lugar do texto da página (RC5-421)
            data, obs = suspenso(x, data, gm, esp, obs)
            L["partidas"].append([pid, e.temporada, nome_fase(j["fase"], fases), j["grupo"] if j["grupo"] != "Interzonal" else "",
                                  rodada, data, hora, j["m"], j["v"], gm, gv,
                                  x.pen_m if x else ex.get("pen_m"), x.pen_v if x else ex.get("pen_v"), esp, estadio, cidade, publico,
                                  {"wikipedia": "Wikipédia (es)"}.get(base, "RSSSF"), fonte_id,
                                  "" if sep or not texto_autores or not autores.eh_autores(texto_autores) else texto_autores,
                                  "; ".join(o for o in obs if o)])
        # classificação final
        for r in d["final"]:
            L["classificacao_final"].append([e.temporada, r["pos"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"],
                                             r["pts"], r["ajuste"], situacao(r, d["campeao"], r["pos"], e.temporada), r["fonte"],
                                             r.get("nota_ajuste") or ("punição/bônus de pontos (tabela publicada)" if r["ajuste"] else "")])
            if r["clube"] in CLUBES and r["fonte"].startswith("lista de campeões"):   # clube só da lista de campeões (1912-1921)
                so_tabela[r["clube"]][f"wikipedia:{r['clube']}"].append(e.ano_inicio)
            elif r["clube"] in CLUBES and r["fonte"].startswith(f"RSSSF (peru{e.ano_inicio}:"):   # ordem da Liga Peruana
                so_tabela[r["clube"]][f"rsssf:{r['clube']}"].append(e.ano_inicio)
        # tabelas publicadas (as que entraram na conferência)
        vistas = set()
        for tb in p["tabelas"]:
            ch = tuple((r["clube"], r["j"], r["pts"]) for r in tb["linhas"])
            if ch in vistas or tb.get("acumulada") or tb.get("parcial") or tb.get("desempate"):
                continue
            vistas.add(ch)
            for r in tb["linhas"]:
                # clube só da tabela (ex.: Hurlingham 1891, que abandonou sem jogar) também entra no clubes.csv
                if r["clube"] in CLUBES:
                    so_tabela[r["clube"]][f"rsssf:{r['nome']}"].append(e.ano_inicio)
                L["tabelas_publicadas"].append([e.temporada, nome_fase(tb["t"].fase, fases) if (tb["fonte"].startswith("peru") and tb["fonte"] != "peruhist") else "classificação final",
                                                tb["t"].grupo, r["pos"], r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"], r["gp"],
                                                r["gc"], r["pts"], f"RSSSF ({tb['fonte']}, linha {tb['t'].linha})"])
        # artilheiros: lista da RSSSF; sem ela, a contagem dos gols com autor (quando quase todos os gols têm autor)
        tops = TOPS.get(e.temporada)
        if tops:
            for jog, ctxt, ng in tops:
                L["artilheiros"].append([e.temporada, jog, clube(ctxt, e.ano_inicio) or ctxt, ng, TOPS_FONTE.get(e.temporada, "RSSSF (perutops.html)")])
                if (ca := clube(ctxt, e.ano_inicio)) in CLUBES:   # clube só da lista de artilheiros também entra no clubes.csv
                    so_tabela[ca][f"rsssf:{ctxt}"].append(e.ano_inicio)
        # D-75 (16/12/2026; revisão de 23/12, item 8): artilheiro só onde duas fontes se conferem; a contagem dos gols com
        # autor de uma fonte só não entra mais (desligada aqui)
        elif False and gols_ed and autor_ed >= 0.95 * gols_ed:
            cont = Counter((r[2], r[1]) for r in L["gols"] if r[0].startswith(eid + "-") and r[5] != "contra")
            if cont:
                topo = max(cont.values())
                for (jog, c), ng in sorted(cont.items()):
                    if ng == topo:
                        L["artilheiros"].append([e.temporada, jog, c, ng, "contagem dos gols com autor"])
        # edição
        final = d["final"]
        vice = final[1]["clube"] if len(final) > 1 else ""
        # RC5-026: sem jogos (1912-1921), os clubes são os da classificação final (a tabela publicada)
        n_clubes = len(d["clubes"]) or len({r["clube"] for r in d["final"]})
        L["edicoes"].append([e.temporada, e.ano_inicio, e.ano_fim, e.nome_oficial, n_clubes, e.pontos_vitoria,
                             ("sem jogos (só a tabela final)" if e.sem_jogos else
                              formato(ordem_f, L["fases"], e.temporada)), d["campeao"] or "", vice,
                             "; ".join((["RSSSF"] if e.trechos or e.tabelas else []) + (["Wikipédia (es)"] if e.wiki else []) +
                                       (["ogol"] if og["ligado"] else []) + (["ESPN"] if es["ligado"] else [])), e.obs])
        n_tab = 0 if e.sem_jogos else len(vistas)   # sem jogos: a tabela não tem com o que ser conferida
        n_div = len({x[0] for x in d["difs"]})
        L["conferencia"].append([e.temporada, n, esperados(d), n_tab - n_div, n_div, gols_ed, autor_ed,
                                 f"campeão {d['campeao']} (RSSSF: {d['camp_txt']}; Wikipédia: {WIKI.get(e.temporada, '-')})" +
                                 ("; divergências explicadas no relatório" if n_div else "")])
    # clubes
    for c in set(so_tabela) - usados:
        usados.add(c)
        nomes_fonte[c] = so_tabela[c]
    # clube com jogos em outras edições e, numa edição, só na tabela: o nome da tabela dessa edição também fica (parte 3b
    # do parecer de 23/12/2026: o Hijos de Yurimaguas de 1991, só na tabela do Regional, perdeu o nome quando a D-207 o
    # juntou ao Deportivo Yurimaguas de 1992)
    for c in set(so_tabela) & usados:
        com_jogo = {a for anos in nomes_fonte[c].values() for a in anos}
        for k, anos in so_tabela[c].items():
            for a in anos:
                if a not in com_jogo and a not in nomes_fonte[c][k]:
                    nomes_fonte[c][k].append(a)
    for c in sorted(usados):
        cid, prov = CLUBES[c]
        partes = []
        for nf, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        L["clubes"].append([c, prov or None, cid or None, "PER", "|".join(partes)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], L["clubes"])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao", "vice",
                         "fontes", "observacao"], L["edicoes"])
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], L["fases"])
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico",
                          "fonte", "fonte_id", "gols_texto", "observacao"], L["partidas"])
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], L["gols"])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], L["cartoes"])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra",
                                     "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], L["classificacao_final"])
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates", "derrotas",
                                    "gols_pro", "gols_contra", "pontos", "fonte"], L["tabelas_publicadas"])
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], L["artilheiros"])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols", "gols_com_autor",
                             "observacao"], L["conferencia"])
    CONF[:] = L["conferencia"]


def esperados(d: dict) -> int:
    """Jogos esperados: pela tabela publicada completa (soma dos jogos / 2) mais os jogos das outras fases; sem ela, os lidos."""
    p = d["p"]
    if d["e"].sem_jogos:
        return 0
    for tb in p["tabelas"]:
        if tb.get("ok") is not None and not (tb.get("acumulada") or tb.get("parcial") or tb.get("desempate")) and                 {r["clube"] for r in tb["linhas"]} == set(d["clubes"]):
            fase = tb["t"].fase if (tb["fonte"].startswith("peru") and tb["fonte"] != "peruhist") else ""
            return sum(r["j"] for r in tb["linhas"]) // 2 + sum(1 for j in p["jogos"] if j["fase"] != fase)
    return len(p["jogos"])


def formato(ordem_f: list[str], linhas_fases: list[list], temporada: str) -> str:
    desc = []
    for r in linhas_fases:
        if r[0] != temporada:
            continue
        t = {"liga": "pontos corridos", "grupos": f"{r[4]} grupos", "mata_mata": "mata-mata"}[r[3]]
        if r[2].startswith("Desempate"):
            t = "desempate"
        if not desc or desc[-1] != t:
            desc.append(t)
    return "mata-mata" if all(x == "mata-mata" for x in desc) else " + ".join(desc)


def diagnostico(d: dict) -> list[str]:
    """Uma linha por clube que não fecha com a tabela publicada, com o motivo quando as fontes deixam ver."""
    p = d["p"]
    saida = []
    ok_por_clube = defaultdict(list)   # tabelas que fecham, por clube
    for tb in p["tabelas"]:
        if tb.get("ok"):
            for r in tb["linhas"]:
                ok_por_clube[r["clube"]].append(tb["fonte"])
    og = d.get("ogol", {}).get("ligado", {})
    ligados = {id(p["jogos"][k]) for k in og}
    for fonte_l, clube_, pub, calc in d["difs"]:
        jogos_c = [j for j in p["jogos"] if clube_ in (j["m"], j["v"]) and j["j"]]
        txt = f"tabela publicada x jogos — {fonte_l}: {clube_} tabela {pub} jogos {calc}"
        if ok_por_clube.get(clube_):
            txt += f" — a outra tabela publicada ({ok_por_clube[clube_][0]}) fecha com os jogos: o erro é desta tabela"
        elif jogos_c and all(id(j) in ligados and (og_g := next(g for k, g in og.items() if p["jogos"][k] is j)) and
                             (og_g["gols_mandante"], og_g["gols_visitante"]) == (j["j"].gm, j["j"].gv) for j in jogos_c):
            txt += " — o ogol traz os mesmos placares para todos os jogos do clube: o erro é da tabela publicada"
        elif (dec := [j for j in jogos_c if j["esp"] in ("awd", "wo_m", "wo_v", "abd", "anulado") and
                      ({j["m"], j["v"]} - {clube_}) & {x[1] for x in d["difs"] if x[0] == fonte_l}]):
            j = dec[0]
            txt += (f" — a diferença vem de {j['m']} x {j['v']} ({j['j'].data or 's/d'}), decidido fora de campo ou abandonado: a "
                    f"tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)")
        elif pub[0] != calc[0]:
            txt += f" — {'faltam' if calc[0] < pub[0] else 'sobram'} {abs(pub[0] - calc[0])} jogo(s) do clube na página"
        else:
            txt += " — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)"
        saida.append(txt)
    return saida


def relatorio(eds: list[dict]) -> None:
    n_ed, n_sem = len(eds), sum(1 for d in eds if d["e"].sem_jogos)
    linhas = ["# Campeonato Peruano (1ª divisão) — coleta de dados", "",
              "Gerado por `python coleta/per-1/importar.py`. Pacote em `data/coleta/per-1/pacote/`.", "",
              f"**Edições:** {n_ed}, uma por título de campeão peruano, de 1912 a 2025, como na lista de campeões da RSSSF "
              "(`peruchamp.html`) e na Wikipédia em inglês (\"List of Peruvian football champions\"). Um campeão por ano; sem "
              "campeonato de 1922 a 1925 e em 1936 (sem torneio oficial, ano dos Jogos Olímpicos). Apertura, Clausura, Torneo de "
              "Verano, Regional, liguillas e finais são fases da edição anual.", "",
              "**1912-1921 (Liga Peruana de Football):** a liga anterior à Federação Peruana de Futebol (1922). A RSSSF lista "
              "esses campeões à parte e não os soma aos títulos nacionais; a Wikipédia em inglês os conta (numera os títulos a "
              "partir de 1912). Entram sem jogos (a RSSSF tem 8 jogos soltos de 1912, que não entram), com a ordem e os "
              "participantes das páginas peru1912-1921 da RSSSF (D-06 A); pontos só em 1912 (\"Reported Final Standings\") e a "
              "linha do campeão de 1919. Se o agente 1 preferir a contagem da RSSSF, basta tirar essas 10 edições.", "",
              f"**Edições sem jogos ({n_sem}):** 1912-1921, 1970-1974, 1976, 1977 e 1979. Pesquisamos RSSSF, ogol (sem jogos "
              "peruanos), Wikipédias em espanhol e inglês (as tabelas de confrontos em inglês desses anos estão incompletas) e "
              "ESPN (só de 2005 em diante): nenhuma fonte pública traz os jogos. De 1970 em diante entram com a tabela final de "
              "`peruhist.html`.", "",
              "**Edições com jogos incompletos:** 1926 (torneio suspenso; a Wikipédia tem parte dos jogos), 1982, 1984, 1986, "
              "1988-1991 (anos de Torneo Regional + Descentralizado: a RSSSF tem só as tabelas de parte das fases) e 2003 (as "
              "rodadas 16 e 17 do Clausura, jogadas com sub-20 durante a greve, foram anuladas). O que falta está na observação "
              "da edição.", "",
              "**Fora do pacote:** a Copa Perú, a Segunda División e a Intermedia, as ligas de reservas (que davam pontos de "
              "bônus de 1931 a 1934; os jogos delas ficam fora, o bônus entra na ordem: D-267), o Torneo del Inca, a Copa Bicentenario, a Supercopa, as liguillas pré-Libertadores e "
              "pré-Sudamericana e os jogos de promoção contra clubes de baixo.", "",
              "**Fontes:** RSSSF (uma página por temporada e a lista de tabelas finais `peruhist.html`, em "
              "`data/coleta/per-1/rsssf/`: base de jogos de 1930-1942, 1968, 1969, 1975, 1978, 1980, 1981, 1983, 1984 e 1986 "
              "em diante, com fases, grupos, rodadas, datas e autores dos gols); Wikipédia em espanhol (jogos de 1926-1929, "
              "1943-1967, 1982 e 1985, quase sempre em tabela de confrontos, sem rodada nem data; em `data/coleta/per-1/wikipedia/`); "
              "ESPN (liga `per.1`, 2005 em diante: hora, estádio, público, gols com minuto e cartões); Wikipédia em inglês "
              "(lista de campeões, segunda fonte do campeão e vice de 1912-1921). O ogol não tem jogos peruanos.", "",
              "**Clubes:** nome pelo qual o clube é conhecido no Brasil (Universitario, Melgar, César Vallejo, Binacional, UTC, "
              "CNI, ADT). Homônimos de outros países levam a cidade: Libertad de Trujillo, Internazionale de San Borja. O mesmo "
              "clube com outro nome fica com o atual: Federación Universitaria (até 1930) = Universitario; Sport Alianza = Alianza "
              "Lima; Sucre FBC = Mariscal Sucre; Inti Gas = Ayacucho; Total Clean = Total Chalaco; Real Garcilaso = Cusco FC; "
              "Colegio San Agustín = Deportivo "
              "San Agustín; Grau-Estudiantes (2004) = Estudiantes de Medicina. Aurich-Cañaña (fusão de 1994 a 1996) é clube à "
              "parte do Juan Aurich.", "",
              "**Regras:** o placar é o da fonte de base (RSSSF ou Wikipédia). Jogo decidido no tribunal leva o placar dado "
              "(`awd`), com o de campo na observação. Autores dos gols só entram quando a soma bate com o placar (senão ficam em "
              "`gols_texto`). Com a ESPN, os gols levam o minuto. Pontos: 2 por vitória até 1994 e 3 a partir de 1995; de 1931 "
              "a 1942 a vitória valia 3, o empate 2 e a derrota 1 (o `ajuste_pontos` desses anos parte dessa conta; de 1931 a "
              "1934 a tabela soma ainda os pontos de bônus da liga de reservas, um quarto dos pontos do time de reservas: pela "
              "D-267, a ordem de 1931 a 1934 é a da tabela oficial, com o bônus, e o bônus, fracionário, vai na observação de "
              "cada clube, fora de `pontos` e `ajuste_pontos`, que são inteiros).", "",
              "| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |",
              "|---|---|---|---|---|---|---|---|"]
    conf = {r[0]: r for r in CONF}
    for d in eds:
        e = d["e"]
        c = conf[e.temporada]
        linhas.append(f"| {e.temporada} | {len(d['clubes'])} | {c[1]} ({c[2]}) | {c[5]} | {c[6]} | {c[3]} / {c[4]} | {d['campeao']} | "
                      f"{d['final'][0]['fonte'] if d['final'] else '-'} |")
    linhas += ["", "## Conferência e correções, edição a edição", ""]
    for d in eds:
        e = d["e"]
        especiais = []
        for j in d["p"]["jogos"]:
            x = j["j"]
            if x and j["esp"] in ("wo_m", "wo_v", "awd", "abd", "anulado", "n/p"):
                rot = {"wo_m": "W.O./pontos para o mandante", "wo_v": "W.O./pontos para o visitante", "awd": "decidido fora de campo",
                       "abd": "abandonado/suspenso, sem valer", "anulado": "anulado", "n/p": "não jogado"}[j["esp"]]
                placar = f" {x.gm}-{x.gv}" if x.gm is not None else ""
                especiais.append(f"{rot} — {j['m']}{placar} {j['v']} ({x.data or 's/d'}){': ' + x.nota if x.nota else ''}")
        og = d.get("ogol") or {}
        fontes = [f"ogol: {len(og.get('ligado', {}))} jogos casados (edição {og['edicao']} do ogol, {og.get('n', 0)} jogos)"]             if og.get("ligado") else []
        es = d.get("espn") or {}
        if es.get("ligado"):
            fontes.append(f"ESPN: {len(es['ligado'])} jogos casados")
        itens = EXPLICACOES.get(e.temporada, []) + ([e.obs] if e.obs else []) + fontes + diagnostico(d) + d["log"] + especiais
        linhas.append(f"### {e.temporada}")
        linhas.append("")
        linhas += [f"- {x}" for x in itens] or ["- sem ocorrências"]
        linhas.append("")
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(linhas) + "\n", encoding="utf-8")


CONF: list = []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cps = campeoes()
    from campeoes_wiki import campeoes as campeoes_wiki, vices
    VICES.update(vices())
    WIKI.update(campeoes_wiki())
    TOPS.update(artilheiros_rsssf())
    for t_, v_ in ARTILHEIROS_CORRIGE.items():
        TOPS[t_], TOPS_FONTE[t_] = v_, "Wikipédia em espanhol e em inglês, igual ao national-football-teams.com"
    eds = []
    for e in EDICOES:
        d = montar(e, cps)
        eds.append(d)
        print(f"{e.temporada:20s} {len(d['p']['jogos']):4d} jogos  campeão {d['campeao']}  divergências {len(d['difs'])}", flush=True)
    from rebaixados_es import rebaixados
    jogou = {d["e"].temporada: set(d["clubes"]) | {r["clube"] for r in d["final"]} for d in eds}
    seguinte = {d["e"].temporada: (jogou[eds[i + 1]["e"].temporada] if i + 1 < len(eds) else None) for i, d in enumerate(eds)}
    for t_, ns in rebaixados().items():
        if t_ in jogou and seguinte[t_] is not None:
            REBAIXADOS[t_] = {c for n in ns if (c := _NOME_ES.get(n) or clube(n, int(t_))) and c in jogou[t_]
                           and (c not in seguinte[t_] or not 1984 <= int(t_) <= 1991)}
    # revisão de 23/12/2026, item 7: linha com placar (ou de tabela) que o leitor comum não leu para o importador antes de
    # gravar, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS
    import explicacoes as _expl
    import rsssf_sul as _rsssf
    _rsssf.conferir_nao_lidas(getattr(_expl, "LINHAS_NAO_LIDAS", {}))
    gravar(eds)
    relatorio(eds)
    print("pacote gravado em", PACOTE, "e relatório em", RELATORIO)
