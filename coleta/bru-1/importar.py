"""Monta o pacote do Campeonato Bruneano (bru-1) em data/coleta/bru-1/pacote/.

- Edições: o escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 24 edições): a lista de campeões da RSSSF inteira,
  de 1984 a 2025/26 (campeoes.py):
  - só o campeão (6): o playoff entre os campeões dos 4 distritos, 1984, 1985/86, 1987, 1988, 1989 e 1993 (SO_CAMPEAO);
  - em fases (2): 2002 e 2003, a B-League com a 1ª fase em dois grupos e a 2ª fase (parte2.py);
  - tabela e jogos (16): a B-League e a Premier League (2004, 2005/06, 2007/08, 2009/10 e 2011, abandonada) e a Super
    League (2012/13 a 2025/26; 2020 e 2021 abandonadas). As abandonadas entram sem campeão, com a tabela do abandono
    (decisão (3)).
  Fora: 1990 a 1992, 1994 a 2001, 2006/07, 2008/09 e 2022 (não houve), a seletiva de 2011/12 (decisão (2)), a 2026/27
  (em andamento), a seletiva de 2003, as repescagens, a 2ª divisão e as copas.
- Jogos: da RSSSF (com a data; o ano pela temporada, ler_rsssf.JANELA). Os anulados de quem desistiu ficam fora (2005/06
  o DPMM, 2007/08 o Kasuka, 2014 o Majra). O ogol confere (2014, 2017/18, 2018/19, 2020, 2021, 2023, 2024/25 e
  2025/26); a tabela da Wikipédia confere a da RSSSF.
- Classificação: a tabela final da RSSSF (ou a do abandono), com o campeão em cima.
- Regras comuns (30/12/2026): D-228 (o jogo com só o intervalo de datas na RSSSF, "[Jun 21,22]", "[Jan 19 or 20]", fica
  sem data, com "data entre ... (a página dá só o intervalo)"; 2003, 2004 e 2005/06; nenhuma outra fonte tem esses anos);
  D-246 (o dia com "?", "[Jul 30?]", fica, com "data incerta (a página: 30/07?)"; 2002, 2003 e 2004); D-259 (o jogo
  completado depois do minuto em que parou, "[remaining 33']", fica com a data do início e "suspenso em ... e completado
  em ..."; 2018/19, 2023 e 2024/25); D-263 (a ordem dos eliminados na 1ª fase de 2002 e 2003, parte2.py). As datas
  lidas da página continuam por dentro (a ordem dos ids não muda).
- Conferência de 30/12/2026: a hora do ogol no fuso do Brunei (fontes.py; estava na de Brasília); a hora dos jogos D-259
  de 2023 e 2024/25, que no ogol é a do complemento, sai, com a nota; o rebaixamento pela repescagem e pelas notas da
  página (explicacoes.REBAIXADO); artilheiro só com duas fontes (D-75; explicacoes.ARTILHEIRO_FORA).
- Revisão de 02/01/2027: os autores dos gols e os cartões de 2025/26 pelas súmulas do transfermarkt (transfermarkt.py,
  BRU1-003); o artilheiro de 2025/26 com o transfermarkt como 2ª fonte (BRU1-001); os resultados sem placar ("bt")
  como jogo sem os gols, vitória do mandante, com o id no fim da temporada (fontes.SEM_PLACAR_JOGO, BRU1-002, regra
  comum (a)); as grafias do mesmo jogador juntadas (explicacoes.GRAFIA_AUTOR, regra comum (d)); o nome do transfermarkt
  trocado pelo do pacote quando o perfil dele confirma ("Pedrinho" = "Pedro Alves", Kasuka 2025/26; explicacoes.NOME_TM,
  RC5-677).

Uso: python coleta/bru-1/importar.py [temporada ...]   (ex.: 2004 2023)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
import ler_rsssf  # noqa: E402
import parte2  # noqa: E402
import transfermarkt as TM  # noqa: E402
from campeoes import lista, podio_wiki  # noqa: E402
from clubes_bru import CLUBES, clube  # noqa: E402
from explicacoes import (ARTILHEIRO, ARTILHEIRO_FORA, AUTORES_FORA, CONSERTA_TEXTO, GRAFIA_AUTOR, JOGO_CORRIGE, NOME_TM,  # noqa: E402
                         REBAIXADO, TABELA_RSSSF)
from ler_rsssf import ARQUIVO, anos  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "bru-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0}
PARTE_2 = {"2002", "2003"}
# o playoff dos campeões distritais: a RSSSF e a Wikipédia só dão o campeão
SO_CAMPEAO = {"1984", "1985/86", "1987", "1988", "1989", "1993"}
TEXTO_TEMPORADA = {
    "1984": "só o campeão (lista da RSSSF): o playoff entre os campeões dos 4 distritos (Brunei-Muara, Belait, Tutong e "
            "Temburong), disputado até 1993; a Wikipédia (\"Brunei Premier League\") rotula este título 1985 "
            "(\"Angkatan Bersenjata\"), e o rótulo é o da RSSSF (decisão do Guilherme de 23/12/2026); a RSSSF anota "
            "\"ABDB defeated Belait District 1-0 in the President's Cup final on 2-Sep-84\": o título saiu dessa final, "
            "que não entra como jogo (a Wikipédia não tem o ano)",
    "1985/86": "só o campeão (lista da RSSSF); a Wikipédia rotula este título 1986 (\"Daerah Brunei\"), e o rótulo é o da "
               "RSSSF (decisão do Guilherme de 23/12/2026); o Brunei Muara é o representante do distrito de "
               "Brunei-Muara, um clube à parte (decisão do Guilherme)",
    "1987": "só o campeão (lista da RSSSF e Wikipédia): o Kota Ranger, o antigo Perkota",
    "1988": "só o campeão (lista da RSSSF e Wikipédia): o \"Kuala Belait\", o representante do distrito de Belait; a "
            "Wikipédia o liga ao Kuala Belait FC, fundado em 2019: fica um clube à parte, \"Kuala Belait (1988)\" "
            "(decisão do Guilherme de 23/12/2026)",
    "1989": "só o campeão (lista da RSSSF e Wikipédia)",
    "1993": "só o campeão (lista da RSSSF e Wikipédia); o playoff não foi disputado de 1990 a 1992 nem de 1994 a 2001",
    "2004": "a Premier One, com 10 clubes, turno e returno; a RSSSF anota \"[56-17?]\" nos gols do AH United e "
            "\"[35-47?]\" nos do Kasuka; o Indera foi à repescagem com o IBM Bukok em abril de 2005 e ficou (fora do "
            "pacote)",
    "2005/06": "a Premier One de maio de 2005 a fevereiro de 2006; o DPMM desistiu depois de 12 jogos para entrar na liga "
               "da Malásia (\"withdrew due to entering the Malaysian Premier League\") e os resultados dele foram "
               "anulados (campanha na desistência: 12 jogos, 11-0-1, 56-4, 33 pontos, contando o jogo dado DPMM x Wijaya, "
               "\"awarded 3-0, later annulled\"): os 12 jogos ficam fora da tabela e dos jogos, como no sgp-1 em 2009 e 2020; "
               "os outros 6 dele (\"n/p\") não foram jogados; o Indera ficou na 1ª divisão sem a repescagem (a liga "
               "passou a 12 clubes)",
    "2007/08": "a Premier League de novembro de 2007 a agosto de 2008; o Kasuka desistiu (aceito em 2/07/2008) e os 18 "
               "jogos dele foram anulados (campanha: 18 jogos, 1-2-15, 15-64, 5 pontos): ficam fora da tabela e dos "
               "jogos; a repescagem March United x LLRC foi cancelada (a liga passou a 10 clubes)",
    "2009/10": "a Premier League de maio de 2009 a fevereiro de 2010, da FFBD, com o Brunei suspenso pela FIFA (desde "
               "30/09/2009): conta normalmente, com o QAF campeão (decisão do Guilherme de 23/12/2026); o NBT perdeu a "
               "repescagem para o Penjara (fora do pacote)",
    "2011": "abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a NFABD, aceita como membro da FIFA, pediu à "
            "FFBD (a federação não reconhecida) que terminasse a liga até 27/07/2011, \"a logistically impossible "
            "date\" (RSSSF); a tabela é a do abandono, depois de 9 rodadas do turno único (9 clubes, um de folga por "
            "rodada); Wijaya x Indera, adiado, não foi jogado",
    "2012/13": "a 1ª Super League, da NFABD, de dezembro de 2012 a março de 2013, em turno único; a temporada 2011/12 foi só "
               "a seletiva da nova federação (\"DST National Football League 2011/12\": 32 clubes em 4 grupos, só com as "
               "tabelas na RSSSF) e fica fora (decisão do Guilherme de 23/12/2026)",
    "2014": "o Majra desistiu no fim de maio, depois do incidente de 13/05 (o jogo com o MS ABDB, abandonado com 1-3 aos "
            "59' quando um jogador do Majra agrediu o árbitro), e os 8 jogos dele foram anulados (campanha: 8 jogos, "
            "1-2-5, 8-15, 5 pontos): ficam fora da tabela e dos jogos",
    "2015": "o Tabuan Muda é a seleção sub-23 do Brunei (\"Brunei U-23\"); \"unclear why LLRC FT and QAF FC did not "
            "enter\" (RSSSF)",
    "2016": "o returno foi cancelado (\"second half of season cancelled due to time constraints\"; a NFABD decidiu em "
            "setembro): vale a tabela do turno, de 9 jogos; ninguém caiu; o Tabuan Muda é a seleção sub-21",
    "2017/18": "a Super League de abril de 2017 a fevereiro de 2018; o Tabuan Muda é a seleção sub-18; o Bakes jogou "
               "como \"Najip\" (comprou o clube antes da temporada)",
    "2018/19": "a Super League de outubro de 2018 a abril de 2019; o Kota Ranger x MS ABDB de 30/04/2019 foi abandonado "
               "com 1-0 no intervalo, por causa dos raios, e não foi completado nem remarcado (\"match not completed nor "
               "refixtured\"): os dois ficam com 17 jogos; o Bakes jogou como \"Najip-Bakes\"",
    "2020": "abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a liga parou depois de 2 rodadas pela pandemia de "
            "covid-19 e foi cancelada em 19/09/2020; a tabela é a do abandono; o Lun Bawang não se inscreveu; o DPMM II "
            "é o segundo time do DPMM (\"DPMM FC B\")",
    "2021": "abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a liga parou em 7/08/2021 pela pandemia de "
            "covid-19, depois de 7 rodadas do turno único (15 clubes, um de folga por rodada), e foi abandonada; a "
            "tabela é a do abandono",
    "2023": "a federação previa turno e returno com 16 clubes, mas suspendeu a liga em 14/09/2023 por falta de dinheiro "
            "(\"lack of funds\"), depois de 16 rodadas, e na volta, em 4/11, só completou os jogos adiados: vale a "
            "tabela de 16 jogos (turno único); a 17ª rodada foi cancelada; o Kasuka foi campeão invicto; o DPMM voltou "
            "à liga de Singapura; a RSSSF numera Wijaya \"9.\" e IKLS-MB5 \"8.\" (21 pontos; o saldo do Wijaya, -8, é "
            "melhor que o do IKLS-MB5, -11): a classificação fica na ordem das linhas",
    "2024/25": "a Super League de agosto de 2024 a fevereiro de 2025, em turno único com 14 clubes; o Bakes e o IKLS-MB5 "
               "desistiram antes, e o Setia Perdana também (\"withdrew or were excluded\"); o DPMM II é o segundo time "
               "do DPMM, que joga a liga de Singapura",
    "2025/26": "a Super League de setembro de 2025 a abril de 2026, em turno único com 12 clubes; o AKSE Bersatu, o DPMM "
               "II e o Panchor Murai não se inscreveram",
}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["gm"] is None:
            esp = j.get("especial")
            if esp:   # regra comum (a): o resultado sem placar conta, sem os gols
                for c, s in ((j["mandante"], 1), (j["visitante"], -1)):
                    x = t[c]
                    x["jogos"] += 1
                    res = {"vit_m": 1, "vit_v": -1, "emp": 0}[esp] * s
                    x["vitorias" if res > 0 else "derrotas" if res < 0 else "empates"] += 1
                    x["pontos"] += pv if res > 0 else 1 if res == 0 else 0
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def casar(a: list[dict], b: list[dict], virado: bool = False, estrita: bool = False) -> dict[int, dict]:
    """id(jogo de a) -> o jogo de b do mesmo par (com virado, o par invertido) com a data mais perto (até 200 dias: o
    ogol guarda a data marcada dos jogos adiados, às vezes meses antes); cada jogo de b casa uma vez só. Com estrita, só
    casa na mesma rodada (RODADA_ESTRITA)."""
    por_par = defaultdict(list)
    for x in b:
        por_par[(x["visitante"], x["mandante"]) if virado else (x["mandante"], x["visitante"])].append(x)
    dist = lambda j, x: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) if j["data"] and x["data"] else 999
    # a mesma rodada vem antes da data mais perto (o ogol de 2014 tem os jogos do par com o mando trocado)
    outra = lambda j, x: 1 if j.get("rodada") and x.get("rodada") and j["rodada"] != x["rodada"] else 0
    pares = sorted(((outra(j, x), dist(j, x), k, i, j, x) for k, j in enumerate(a)
                    for i, x in enumerate(por_par.get((j["mandante"], j["visitante"]), []))), key=lambda t: t[:4])
    saida, usados = {}, set()
    for fora_da_rodada, d, _k, _i, j, x in pares:
        if id(j) not in saida and id(x) not in usados and (d <= 200 or d == 999) and not (estrita and fora_da_rodada):
            saida[id(j)] = x
            usados.add(id(x))
    return saida


def conferir_ogol(r: dict, liga: list[dict], og: list[dict]) -> None:
    """Placar e data RSSSF x ogol; o jogo que o ogol dá com o mando trocado conta à parte."""
    estrita = r["tp"] in RODADA_ESTRITA
    idx = casar(liga, og, estrita=estrita)
    resto = [x for x in og if id(x) not in {id(y) for y in idx.values()}]
    sem = [j for j in liga if id(j) not in idx]
    vir = casar(sem, resto, virado=True, estrita=estrita)
    ok = dif = datas = trocado = 0
    for j in liga:
        x = idx.get(id(j))
        if x is None and id(j) in vir:
            x = vir[id(j)]
            trocado += 1
            if (x["gv"], x["gm"]) != (j["gm"], j["gv"]) and not j["awd"]:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol, com o mando "
                                 f"trocado: {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']})")
            j["obs"].append(f"o ogol dá o mando trocado ({x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}, {x['data']})")
            continue
        if x is None or j["awd"]:
            continue
        if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
            ok += 1
        else:
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
            j["obs"].append(f"o ogol dá {x['gm']}-{x['gv']}")
        if x["data"] != j["data"]:
            datas += 1
            if j["data"]:
                j["obs"].append(f"o ogol dá a data {x['data']}")
        j["hora"] = j.get("hora") or x.get("hora")
        if j.get("suspenso_de") and j["hora"]:   # D-259 (30/12/2026): o ogol tem o jogo no dia do complemento
            fim = j.get("data_ordem") or ""
            j["obs"].append(f"a hora do ogol ({j['hora']}) é a do complemento, em {fim[8:]}/{fim[5:7]}/{fim[:4]}: "
                            "sai (D-259)")
            j["hora"] = None
    usados = {id(y) for y in idx.values()} | {id(y) for y in vir.values()}
    so_ogol = [x for x in og if id(x) not in usados]
    for x in so_ogol:
        r["difs"].append(f"só no ogol: {x['data']} {x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}")
    r["conf"]["ogol"] = {"iguais": ok, "diferentes": dif, "mando_trocado": trocado, "datas_diferentes": datas,
                         "sem_par": len(liga) - len(idx) - len(vir), "jogos_ogol": len(og), "so_ogol": len(so_ogol)}


# o ogol de 2014 tem, em alguns pares, os dois jogos com o mando trocado: casa só na mesma rodada
RODADA_ESTRITA = {"2014"}
TIPO_SEM_PLACAR = {"-": "sem resultado", "n/p": "não jogado", "abd": "abandonado", "bt": "venceu, sem o placar",
                   "lt": "perdeu, sem o placar", "drw": "empatou, sem o placar", "ppd": "adiado"}


def sem_placar(r: dict, tp: str) -> None:
    """Os resultados sem placar da RSSSF vão para a observação da edição (não entram como jogos)."""
    por = defaultdict(list)
    for x in F.rsssf_sem_placar(tp):
        txt = f"{x['mandante']} x {x['visitante']}" + (f" ({x['data']})" if x["data"] else "")
        if x["obs"]:
            txt += f" [{x['obs'].strip('[] ')}]"
        por[x["tipo"]].append(txt)
    for tipo, xs in por.items():
        r["obs"].append(f"sem placar na RSSSF, fora dos jogos ({TIPO_SEM_PLACAR[tipo]}, \"{tipo}\"): " + "; ".join(xs))


def anulados(r: dict, tp: str) -> None:
    xs = F.rsssf_anulados(tp)
    if xs:
        r["obs"].append(f"{len(xs)} jogos anulados na RSSSF, fora da tabela e dos jogos: "
                        + "; ".join(f"{x['mandante']} {x['gm']}-{x['gv']} {x['visitante']}" + (f" ({x['data']})" if x["data"] else "")
                                    for x in xs))


def edicao(of: dict) -> dict:
    tp = of["temporada"]
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": 3, "esperados": None, "formato": "", "n": 0}
    if tp in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[tp])
    if tp in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[tp])
    if tp in SO_CAMPEAO:
        r["formato"] = "playoff dos campeões distritais (sem a tabela: só o campeão)"
        r["fonte_tabela"] = ""
        return r
    tab = F.rsssf_tabela(tp)
    r["n"] = len(tab)
    liga = F.rsssf_jogos(tp)
    for j in liga:   # correções com prova (explicacoes.JOGO_CORRIGE)
        c = JOGO_CORRIGE.get((tp, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("gm", "gv", "data", "mandante", "visitante")}
            j.update(muda)
            j["obs"].append(("corrigido: " if muda else "") + c["motivo"])
            r["obs"].append(f"{j['mandante']} x {j['visitante']}: " + ("corrigido: " if muda else "") + c["motivo"])
    if liga:
        r["fonte_jogos"] = "RSSSF"
    sem_placar(r, tp)
    anulados(r, tp)
    repetidos = [f"{m} x {v}" for (m, v), n in Counter((j["mandante"], j["visitante"]) for j in liga).items() if n > 1]
    if repetidos:
        r["obs"].append(f"a lista da RSSSF põe o mesmo clube na frente nos dois jogos de {len(repetidos)} par(es) "
                        f"({'; '.join(repetidos)}): o mando desses jogos não é conhecido (a liga joga em poucos estádios)")
    r["esperados"] = sum(x["jogos"] for x in tab) // 2
    # ogol
    og = F.ogol(tp, {j["mandante"] for j in liga} | {j["visitante"] for j in liga})
    if og and liga:
        conferir_ogol(r, liga, og)
    # tabela calculada x RSSSF
    calc = tabela(liga, r["pv"])
    for x in tab:
        pub = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
        cc = calc.get(x["clube"], {})
        jg = tuple(cc.get(k, 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra"))
        if pub != jg:
            r["difs"].append(f"tabela, {x['clube']}: RSSSF {pub}, jogos {jg}")
    # RSSSF x Wikipédia
    # a tabela do artigo com mais clubes em comum; os clubes que só uma das duas tem vão para as diferenças (a Wikipédia
    # põe o DPMM em 2005/06 e o Kasuka em 2007/08, que desistiram)
    import wiki
    nossos = {x["clube"] for x in tab}
    w_tab = max(wiki.todas(tp), key=lambda t: len({y["clube"] for y in t} & nossos), default=[])
    wt = {x["clube"]: x for x in w_tab if x["clube"]}
    if wt:
        for c in sorted(set(wt) - nossos):
            r["difs"].append(f"tabela da Wikipédia com {c}" + (f" ({wt[c]['jogos']} jogos)" if wt[c]["jogos"] is not None
                                                                else " (sem os números)") + ", fora da tabela da RSSSF")
        for c in sorted(nossos - set(wt)):
            r["difs"].append(f"tabela da Wikipédia sem {c}")
        ok = 0
        for x in tab:
            w = wt.get(x["clube"])
            if not w or w["v"] is None:
                continue
            a, b = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]), (w["jogos"], w["v"], w["e"], w["d"], w["gp"], w["gc"])
            if a != b:
                r["difs"].append(f"tabela RSSSF x Wikipédia, {x['clube']}: {a} x {b}")
            else:
                ok += 1
        r["conf"]["Wikipédia"] = ok
    else:
        r["difs"].append("sem a tabela da Wikipédia")
    # RSSSF x a matriz de resultados da Wikipédia (só 2025/26)
    mz = wiki.matriz(tp)
    if mz:
        iguais = 0
        for j in liga:
            w = mz.get((j["mandante"], j["visitante"]))
            if w is None:
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} fora da matriz da Wikipédia")
            elif w != (j["gm"], j["gv"]):
                r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (matriz da Wikipédia "
                                 f"{w[0]}-{w[1]})")
            else:
                iguais += 1
        r["conf"]["matriz da Wikipédia"] = iguais
    for j in liga:
        if j["autores"]:
            j["gols"], j["gols_texto"] = autores(j, tp)
    sumulas_tm(liga, tp, r)
    r["jogos"] = liga
    r["clf"], r["pub"] = classificacao(tp, of, tab, r)
    r["fases"] = [("Liga", "liga", "pontos_corridos", "")]
    r["formato"] = formato(tp, r)
    return r


def autores(j: dict, tp: str = "") -> tuple[list[dict], str]:
    """Os autores da linha de baixo do jogo; sem fechar com o placar, ficam em gols_texto."""
    if any(a in j["autores"] for a in AUTORES_FORA):
        return [], j["autores"].strip("[] ")
    lados = ler_rsssf.autores(j["autores"])
    if len(lados) == 1:   # sem ";": todos do lado que fez gol
        lados = [lados[0], []] if j["gm"] and not j["gv"] else [[], lados[0]] if j["gv"] and not j["gm"] else []
    if len(lados) != 2 or (len(lados[0]), len(lados[1])) != (j["gm"], j["gv"]):
        return [], j["autores"].strip("[] ")
    gols = []
    for i, lado in enumerate(lados):
        for nome, mi, ac, tipo in lado:
            # o gol contra fica do lado de quem ganhou o gol (a RSSSF já o põe desse lado)
            clube_ = (j["mandante"], j["visitante"])[i]
            # a outra grafia do mesmo jogador (explicacoes.GRAFIA_AUTOR, regra comum (d))
            nome = GRAFIA_AUTOR.get((tp, clube_, nome), nome)
            gols.append({"clube": clube_, "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
    return gols, ""


def _nome_tm(tp: str, clube_: str, nome: str) -> str:
    """O nome do transfermarkt -> o do pacote (explicacoes.NOME_TM, RC5-677: "Pedrinho" = "Pedro Alves", o artilheiro)."""
    return NOME_TM.get((tp, clube_, nome), nome)


def sumulas_tm(liga: list[dict], tp: str, r: dict) -> None:
    """Os autores dos gols e os cartões das súmulas do transfermarkt (BRU1-003, 02/01/2027; transfermarkt.py): o jogo do
    calendário do mesmo par, com o mesmo mando, na data mais perto, e com o mesmo placar; os gols só entram quando a
    súmula tem o autor de todos."""
    cal, sm = TM.calendario(tp), TM.sumulas(tp)
    if not cal:
        return
    livres = list(cal)
    n_j = n_g = n_c = dif = 0
    for j in liga:
        if j["gm"] is None or j["awd"]:
            continue
        cands = [x for x in livres if (x["mandante"], x["visitante"]) == (j["mandante"], j["visitante"])]
        if not cands:
            continue
        x = min(cands, key=lambda x: abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
                if x["data"] and j["data"] else 999)
        livres.remove(x)
        s = sm.get(x["id"])
        if (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt "
                             f"{x['gm']}-{x['gv']})")
            continue
        if not s or s.get("erro"):
            continue
        lado = {"m": j["mandante"], "v": j["visitante"]}
        if not j["gols"] and len(s["gols"]) == j["gm"] + j["gv"] and \
                sum(g["lado"] == "m" for g in s["gols"]) == j["gm"]:
            j["gols"] = [{"clube": lado[g["lado"]], "jogador": _nome_tm(tp, lado[g["lado"]], g["jogador"]), "minuto": g["minuto"], "acrescimo": g["acrescimo"],
                          "tipo": g["tipo"], "fonte": "transfermarkt"} for g in s["gols"]]
            j.pop("gols_texto", None)
            n_j += 1
            n_g += len(j["gols"])
        j["cartoes"] = [{"clube": lado[c["lado"]], "jogador": _nome_tm(tp, lado[c["lado"]], c["jogador"]), "minuto": c["minuto"], "acrescimo": c["acrescimo"],
                         "cor": c["cor"], "fonte": "transfermarkt"} for c in s["cartoes"]]
        n_c += len(j["cartoes"])
    r["conf"]["transfermarkt"] = {"jogos": len(cal), "iguais": len(cal) - len(livres) - dif, "diferentes": dif,
                                  "sem_par": len(livres)}
    if n_g:
        r["obs"].append(f"autores dos gols de {n_j} jogo(s) ({n_g} gols) e {n_c} cartões pelas súmulas do transfermarkt "
                        f"(BSL1 {TM.SAISON[tp]}/{str(TM.SAISON[tp] + 1)[2:]}; o calendário dele casa com os "
                        f"{len(cal) - len(livres)} jogos da RSSSF, {dif} com outro placar)")


def classificacao(tp: str, of: dict, tab: list, r: dict) -> tuple[list, list]:
    camp = of["campeao"]
    fid = ARQUIVO[tp][:-5]
    pub = [{"fase": "Liga", "grupo": "", "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
            "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
            "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF ({fid}: {x['titulo'] or 'Table'})"}
           for x in tab]
    ordem = sorted(tab, key=lambda x: x["clube"] != camp)   # estável: o campeão em cima, os outros na ordem das linhas
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if x["pontos"] != r["pv"] * x["v"] + x["e"]:
            ajuste = x["pontos"] - (r["pv"] * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        nota = x.get("obs") or ""
        caiu = re.search(r"(?i)\brelegated\b", nota)
        obs = "foi à repescagem" if re.search(r"(?i)relegation playoff", nota) else ""
        sit = "campeao" if x["clube"] == camp else "rebaixado" if caiu else ""
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                    "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                    "ajuste_pontos": ajuste, "situacao": sit,
                    "fonte": "RSSSF" + (" (tabela do abandono, sem campeão)" if not camp else ""), "observacao": obs})
    return clf, pub


def formato(tp: str, r: dict) -> str:
    n = r["n"]
    jogos_clube = max((x["jogos"] for x in r["clf"]), default=0)
    turnos = "turno e returno" if jogos_clube >= 2 * (n - 1) else "turno único"
    s = f"pontos corridos, {n} clubes, {turnos}"
    if not r["of"]["campeao"]:
        s += " (abandonada: a tabela do abandono)"
    elif tp == "2023":
        s += " (o returno não foi jogado)"
    elif tp == "2016":
        s += " (o returno foi cancelado)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(tp: str) -> str:
    # os nomes da RSSSF sem o patrocinador ("Proton B-League", "Shell Helix B-League 2004 Premier One", "DST Group
    # Brunei Premier League", "Brunei Super League", "Liga Super Brunei")
    if tp in SO_CAMPEAO:
        return f"Championship Playoff {tp}"
    if tp <= "2005/06":
        return f"B-League {tp}"
    if tp <= "2011":
        return f"Brunei Premier League {tp}"
    return f"Brunei Super League {tp}"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:])
    oficiais = lista()
    res = [edicao(o) if o["temporada"] not in PARTE_2 else parte2.edicao(o, sys.modules[__name__])
           for o in oficiais if not so or o["temporada"] in so]
    podio = podio_wiki()
    for r in res:
        r["obs"] += [f"correção na página da RSSSF: {motivo}" for (t, _), (_, _, motivo) in CONSERTA_TEXTO.items()
                     if t == r["tp"]]
        if r["tp"] in ARTILHEIRO_FORA:   # D-75 (conferência de 30/12/2026)
            r["obs"].append(ARTILHEIRO_FORA[r["tp"]])
        # o pódio da tabela da RSSSF x a lista de campeões do artigo "Brunei Super League" da Wikipédia
        w = podio.get(r["tp"])
        nosso = tuple(x["clube"] for x in r["clf"][:3])
        if w and w != nosso:
            r["difs"].append(f"pódio da lista da Wikipédia {' / '.join(w)} x tabela {' / '.join(nosso)}")
            r["obs"].append(f"a lista de campeões do artigo \"Brunei Super League\" da Wikipédia dá {w[1]} em 2º e {w[2]} "
                            f"em 3º; a tabela da RSSSF (e a do artigo da temporada) dá {nosso[1]} e {nosso[2]}: fica a tabela")
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l, ca_l = [], [], [], [], [], [], [], [], []
    usados = set()
    for r in res:
        of, tp = r["of"], r["tp"]
        F.datas_bloco(r)   # D-246 e a contagem da D-228 (antes da edição: a contagem vai na observação)
        ini, fim = anos(tp)
        if of["campeao"]:
            usados.add(of["campeao"])
        vice = r["clf"][1]["clube"] if of["campeao"] and len(r["clf"]) >= 2 else None
        ed_l.append({"temporada": tp, "ano_inicio": ini, "ano_fim": fim, "nome_oficial": nome_oficial(tp),
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] if r["clf"] else "",
                     "formato": r["formato"], "campeao": of["campeao"] or "", "vice": vice or "", "co_campeao": "",
                     "fontes": "lista de campeões (RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "")
                               + ("; tabela: RSSSF" if r["pub"] else "")
                               + ("; ogol (conferência)" if "ogol" in r["conf"] else "")
                               + ("; Wikipédia (conferência)" if r["conf"].get("Wikipédia") else "")
                               + ("; autores e cartões: transfermarkt" if any(g["fonte"] == "transfermarkt" for j in r["jogos"]
                                                                            for g in j["gols"]) else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró"})
        gols_ed = autores_ed = 0
        ordem_fase = r.get("ordem_fase") or ORDEM_FASE
        # a ordem dos ids pela data lida da página: o 1º dia do intervalo (D-228), o dia incerto (D-246) e o dia em que o
        # jogo suspenso foi completado (D-259, data_ordem) ficam só por dentro
        jogos = sorted(r["jogos"], key=lambda j: (bool(j.get("novo")), ordem_fase[j["fase"]], j["grupo"],
                                                  j.get("data_ordem") or j["data"] or "9999", j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{tp.replace('/', '')}-{k:04d}"
            obs = list(j["obs"])
            esp = j.get("especial") or ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else ""))
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": None if j.get("entre") or j.get("sem_data") else j["data"],
                         "hora": j.get("hora"), "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
            for c in j.get("cartoes") or []:
                ca_l.append(dict(c, partida_id=pid))
        for c in r["clf"]:
            nota = REBAIXADO.get((tp, c["clube"])) or REBAIXADO.get((tp, int(c["posicao"])))
            if nota and c["situacao"] != "campeao":   # a queda que a tabela não marca (conferência de 30/12/2026)
                c["situacao"] = "rebaixado"
                c["observacao"] = "; ".join(o for o in (c["observacao"], nota) if o)
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
        for a in ([] if tp in ARTILHEIRO_FORA else ARTILHEIRO.get(tp, [])):
            ar_l.append(dict(a, temporada=tp))
            if a.get("clube"):
                usados.add(a["clube"])
        tem_dif = any(d.startswith("tabela,") for d in r["difs"])
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": r["esperados"] or "",
                     "tabelas_conferidas": 1 if r["pub"] else 0, "tabelas_divergentes": 1 if tem_dif else 0,
                     "gols": gols_ed, "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    # os nomes de cada fonte (RSSSF: os das tabelas e dos jogos; ogol e Wikipédia)
    nomes_fonte = defaultdict(lambda: defaultdict(set))
    for r in res:
        tp = r["tp"]
        ini = anos(tp)[0]
        if r["of"]["campeao"]:
            nomes_fonte[r["of"]["campeao"]]["rsssf"].add((re.sub(r"\s*\(.*", "", campeao_lista(tp)), ini))
        if tp in SO_CAMPEAO:
            continue
        p = ler_rsssf.pagina(tp)
        for x in [y for t in p["tabelas"] for y in t] + p["jogos"]:
            for nm in ([x["nome"]] if "nome" in x else [x["mandante"], x["visitante"]]):
                c = clube(nm, tp)
                if c in usados:
                    nomes_fonte[c]["rsssf"].add((nm, ini))
        ed = F.OGOL_EDICAO.get(tp)
        if ed and (DADOS / "ogol" / f"{ed}.json").exists():
            for o in json.loads((DADOS / "ogol" / f"{ed}.json").read_text(encoding="utf-8")):
                for nm in (o["mandante"], o["visitante"]):
                    c = clube(nm, tp)
                    if c in usados:
                        nomes_fonte[c]["ogol"].add((nm, ini))
        import wiki
        for t in wiki.todas(tp):
            for x in t:
                if x["clube"] in usados:
                    nomes_fonte[x["clube"]]["wikipedia"].add((x["nome"], ini))
    cl_l = []
    for c in sorted(usados):
        cidade, regiao, pais = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos_ in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):
                partes.append(f"{fonte}:{nm}:{min(anos_) if min(anos_) == max(anos_) else f'{min(anos_)}-{max(anos_)}'}")
        cl_l.append({"clube": c, "regiao": regiao, "cidade": cidade, "pais": pais, "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "bru-1", "nome": "Campeonato Bruneano", "nome_curto": "Bruneano", "tipo": "liga", "nivel": 1,
        "pais": "BRU", "pais_nome": "Brunei", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Bruneano",
        "menu_painel": "Brunei · 1ª divisão", "do_painel": "do Campeonato Bruneano", "o_painel": "o Campeonato Bruneano",
        "observacao": "o playoff entre os campeões dos 4 distritos (1984 a 1993, só o campeão), a B-League e a Premier "
                      "League (2002 a 2011) e a Brunei Super League (2012/13 em diante); 2011, 2020 e 2021 abandonadas, "
                      "sem campeão"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "BRU", "nome": "Brunei", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "co_campeao", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], ca_l)
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(cl_l)} clubes")
    for r in res:
        print(r["tp"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| conf", r["conf"],
              "| difs", len(r["difs"]), r["difs"][:4])
    json.dump([{"temporada": r["tp"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"]} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def campeao_lista(tp: str) -> str:
    """O nome do campeão como a lista de campeões da RSSSF escreve (para o nomes_fonte)."""
    import html
    t = html.unescape(re.sub(r"<[^>]+>", "", (DADOS / "rsssf" / "bruneichamp.html").read_bytes().decode("latin-1")))
    m = re.search(rf"(?m)^{re.escape(tp)}\s+(.+?)\s*(?:\[\*\])?\s*$", t)
    return m.group(1) if m else ""


if __name__ == "__main__":
    main()
