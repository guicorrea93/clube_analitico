"""Monta o pacote do Campeonato Iraniano (irn-1) em data/coleta/irn-1/pacote/.

- Edições: as 44 temporadas de 1970/71 a 2025/26 (escopo aprovado pelo Guilherme em 02/12/2026), campeão e vice da lista
  da Wikipédia conferidos com a da RSSSF (campeoes_wiki.py): Local League (1970/71, 1971/72), Takht Jamshid (1973/74 a
  1978/79), Qods League (1989/90), Azadegan League (1991/92 a 2000/01) e Pro League (2001/02 em diante); 1978/79
  (revolução) e 2025/26 (guerra) sem campeão, com a tabela e os jogos até a parada.
- Jogos: da RSSSF até 2005/06 (fase de liga de 1998/99 em diante; mata-mata dos anos de grupos) e do ogol de 2006/07 em
  diante (a RSSSF completa os jogos que faltam no ogol, vale no "awd" e confere os placares). 1973/74-1997/98: só a tabela.
- Anos de grupos e mata-mata (FASES_ESPECIAIS): 1970/71 e 1971/72 (fase regional em 4 regiões e fase final), 1989/90,
  1992/93 e 1994/95 (dois grupos, semifinais e final). A classificação começa pelo campeão e pelo vice; os números são os
  da fase de grupos. Depois, pela fase alcançada e, na mesma fase, pela campanha toda (fase de grupos e mata-mata; D-295,
  sem isento; por jogo só com grupos de tamanhos diferentes, D-247: a fase regional de 1970/71 e 1971/72).
- D-259 (30/12/2026): jogo suspenso e completado depois (explicacoes.SUSPENSO: 2020/21) fica com a data do início e a
  nota; a data do fim só ordena os jogos.
- Classificação: a tabela da RSSSF, com o campeão e o vice da lista oficial em cima. Os números são os da tabela.
- Conferência: a tabela calculada dos jogos contra a da RSSSF; RSSSF x ogol nos placares.
- Artilheiro (D-324, 02/01/2027; a função artilheiro): a soma dos gols com autor conferida (95%+ dos gols com autor e a
  temporada com todos os jogos) e a Wikipédia en (artigo da temporada; sem ele, a lista de campeões); uma fonte só sai.
- Sem a marca de rebaixado, com a nota (explicacoes.NOTA_SEM_MARCA): os 6 só das Wikipédias en e fa (D-325) e os que
  saíram da liga por venda de vaga, mudança, falência ou exclusão (RC5-666).
- Pendências de fonte (25/12/2026): autores dos gols de 2006/07 em diante pelas fichas dos jogos (autores_fichas.py:
  transfermarkt até 2011/12, ogol depois; só a ficha que soma o placar); pelas Wikipédias en e fa (explicacoes.py), o mando
  de 7 jogos que a RSSSF repete (MANDO_RSSSF), a semifinal Pas Tehran x Tractor e os pênaltis da final de 1992/93
  (JOGOS_EXTRA, PENALTIS), os autores do mata-mata de 1989/90 e da final de 1992/93 (GOLS_EXTRA) e a data da final de
  1989/90 (DATA_EXTRA).

Uso: python coleta/irn-1/importar.py [fim ...]   (fim = ano em que a temporada termina)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import autores_fichas as AF  # noqa: E402
import fontes as F  # noqa: E402
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
import transfermarkt as TM  # noqa: E402
from campeoes_wiki import lista  # noqa: E402
from clubes_irn import CIDADE_POR_ANO, CLUBES, clube  # noqa: E402
from explicacoes import (AWD, DATA_EXTRA, DATA_RSSSF, GOLS_EXTRA, JOGO_CORRIGE, JOGOS_EXTRA, MANDO_RSSSF, PENALTIS,  # noqa: E402
                         SUSPENSO, TABELA_RSSSF, ARTILHEIRO_EN, GRAFIA_RSSSF, REBAIXADOS, NOTA_SEM_MARCA)

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "irn-1"
PACOTE = DADOS / "pacote"
ORDEM_FASE = {"Liga": 0, "Fase regional": 0, "Fase regional - Semifinais": 1, "Fase regional - Disputa do 3º lugar": 2,
              "Fase regional - Final": 3, "Primeira fase": 4, "Fase final": 4, "Semifinais": 5, "Disputa do 3º lugar": 6,
              "Final": 7}
TEXTO_TEMPORADA = {
    1971: "Local League: fase regional em 4 regiões (Kerman, Rezaeieh, Rasht e Isfahan; nas duas últimas, 2 grupos e "
          "mata-mata) e fase final em Tehran com os 2 primeiros de cada região (2 grupos de 4, semifinais e final); o "
          "Persepolis entrou na fase final no lugar do Paykan (1967), que se desfez. Semifinal Taj x Persepolis "
          "abandonada em 1-1 aos 80' (o Persepolis saiu de campo): 3-0 para o Taj; o Persepolis não jogou a disputa do 3º "
          "lugar (W.O. para o Taj Abadan). Pênaltis: a RSSSF dá 4-3 (semifinal Arya x Giv) e 3-2 (final da região C), a "
          "Wikipédia 5-4 e 4-3; ficam os da RSSSF",
    1972: "Local League: fase regional em 4 regiões, cada uma com 2 grupos, semifinais, 3º lugar e final; os 2 finalistas "
          "de cada região foram à fase final de 8 em turno e returno (só a tabela)",
    1979: "temporada abandonada pela revolução (lista oficial: não concluída); tabela na parada, sem os gols, e sem campeão",
    1990: "Qods League: 2 grupos de 11 em turno e returno, semifinais de ida e volta e final em jogo único",
    1993: "2 grupos de 8, semifinais e final; semifinal Persepolis x Keshavarz em jogo único e Pas Tehran x Tractor em ida "
          "e volta (a RSSSF não tem os placares: 1-0 e 1-1 pelas Wikipédias en e fa); final 1-1 com o Pas nos pênaltis "
          "(5-3 pelas Wikipédias en e fa)",
    1994: "a RSSSF chama a temporada de \"Azadegan League 1993\"",
    1995: "2 grupos de 12, semifinais de ida e volta e final; a semifinal Persepolis x Esteghlal (ida) foi abandonada em 2-2 "
          "aos 80' por invasão de campo e dada ao Esteghlal por 3-0; na tabela da RSSSF o Zob Ahan e o Nassaji não têm "
          "vitórias, empates e derrotas (as Wikipédias en e fa dão 6-11-5 ao Zob Ahan, que soma 23 pontos e não os 24 da "
          "RSSSF, e discordam no Nassaji: 5-6-11 na en, 3-9-10 na fa; ficam em branco)",
    1999: "a RSSSF traz a tabela oficial e outra calculada dos resultados conhecidos (5 clubes marcados com diferença); "
          "fica a oficial",
    2026: "temporada abandonada pela guerra de 2026 (ataques americanos e israelenses; lista oficial: não concluída); jogos "
          "e tabela até a parada, sem campeão",
}
NOMES_FASE = {"semifinals": "Semifinais", "third place match": "Disputa do 3º lugar", "final": "Final"}


def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            x["vitorias" if gp > gc else "derrotas" if gp < gc else "empates"] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None]
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.6 * len(linhas):
            return pv
    return None


def regiao(etapa: str) -> str:
    m = re.match(r"(?i)region ([a-d])\s*(\((.*)\))?", etapa)
    return f"Região {m.group(1).upper()}" + (f" ({m.group(3)})" if m.group(3) else "") if m else ""


def fase_do_jogo(fim: int, j: dict) -> tuple[str, str]:
    """(fase, grupo) do jogo dos anos de mata-mata."""
    nome = next((v for k, v in NOMES_FASE.items() if j["bloco"].lower().startswith(k)), None)
    if nome is None:
        raise SystemExit(f"{fim}: bloco sem fase: {j['bloco']!r}")
    if j["etapa"].lower().startswith("region"):
        return f"Fase regional - {nome}", regiao(j["etapa"])
    return nome, ""


def fase_da_tabela(fim: int, t: list[dict]) -> tuple[str, str]:
    x = t[0]
    grupo = re.sub(r"(?i)^group\s+", "Grupo ", x["secao"]).strip(" :") if re.match(r"(?i)group", x["secao"]) else ""
    if x["etapa"].lower().startswith("region"):
        reg = regiao(x["etapa"])
        return "Fase regional", f"{reg} - {grupo}" if grupo else reg
    if fim in (1971, 1972):
        return "Fase final", grupo
    if fim in (1990, 1993, 1995):
        return "Primeira fase", grupo
    return "Liga", ""


def edicao(of: dict) -> dict:
    fim = of["fim"]
    r = {"of": of, "fim": fim, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "pv": None, "esperados": None, "formato": "", "n": 0}
    if fim in TEXTO_TEMPORADA:
        r["obs"].append(TEXTO_TEMPORADA[fim])
    if fim in TABELA_RSSSF:
        r["obs"].append(TABELA_RSSSF[fim])
    tabs = F.rsssf_tabelas(fim)
    ordem_final = [t for t in tabs if t[0]["v"] is None and t[0]["pontos"] is None and t[0]["jogos"] is None]   # 1970/71
    tabs = [t for t in tabs if t not in ordem_final]
    r["n"] = len({x["clube"] for t in tabs for x in t})
    base = [x for t in tabs for x in t]
    pv = pontos_vitoria(base)
    r["pv"] = pv
    rj = F.rsssf_jogos(fim)
    og = F.ogol(fim)
    if fim in F.MATA_MATA:
        for j in rj:
            j["fase"], j["grupo"] = fase_do_jogo(fim, j)
            p = PENALTIS.get((fim, j["mandante"], j["visitante"], j["fase"]))
            if p and j["pm"] is None:
                j["pm"], j["pv"] = p["pm"], p["pv"]
                j["obs"].append(p["motivo"])
        extra = [F._novo(x["mandante"], x["visitante"], x["gm"], x["gv"], None, "Wikipédia", x["fonte_id"], fase=x["fase"],
                         perna=x["perna"], obs=[x["motivo"]]) for x in JOGOS_EXTRA.get(fim, [])]
        liga, r["fonte_jogos"] = rj + extra, "RSSSF" + (" e Wikipédia (en e fa)" if extra else "")
    else:
        n = len(tabs[0]) if tabs else 0
        esperados = None if fim == 2026 else n * (n - 1)
        r["esperados"] = esperados
        if fim >= 2007 and og:
            liga, r["fonte_jogos"] = og, "ogol"
            if esperados and len(og) < esperados and rj:   # o jogo que falta (ou está sem placar) no ogol vem da RSSSF
                tem = {(j["mandante"], j["visitante"]) for j in og}
                falta = [j for j in rj if (j["mandante"], j["visitante"]) not in tem]
                if len(og) + len(falta) <= esperados:
                    liga = og + falta
                    for j in falta:
                        j["obs"].append("o ogol não tem o placar deste jogo: entra pela RSSSF")
                    r["obs"].append(f"{len(falta)} jogo(s) sem placar no ogol entraram pela RSSSF")
        elif rj:
            liga, r["fonte_jogos"] = rj, "RSSSF"
        else:
            liga = []
        for o in F.ogol_sem_placar(fim):   # "DA" (decisão administrativa) com o placar dado conhecido: entra como awd
            d = AWD.get((fim, o["mandante"], o["visitante"]))
            if d and o["resultado"] == "DA":
                liga.append(F._novo(o["mandante"], o["visitante"], d["gm"], d["gv"], o["data"], "ogol", f"ogol:{o['id']}",
                                    rodada=o.get("rodada"), awd=True, obs=[d["motivo"]]))
        if fim == 2026:
            n_adi = sum(1 for o in F.ogol_sem_placar(fim) if o["resultado"] == "ADI")
            r["obs"].append(f"{n_adi} jogos marcados para depois da parada (adiados no ogol) não foram jogados")
    # correções com prova (explicacoes.py): jogo do ogol com placar, mando ou data errados e jogo decidido fora de campo
    # que o ogol dá com o placar de campo
    for j in liga:
        m_r = MANDO_RSSSF.get((fim, j["data"], j["mandante"], j["visitante"])) if j["fonte"] == "RSSSF" else None
        if m_r:   # mando trocado na RSSSF (pendência de fonte 2): os autores trocam de lado junto
            j.update(mandante=j["visitante"], visitante=j["mandante"], gm=j["gv"], gv=j["gm"], lados_trocados=True)
            j["obs"].append("corrigido: " + m_r)
        d_r = DATA_RSSSF.get((fim, j["data"], j["mandante"], j["visitante"])) if j["fonte"] == "RSSSF" else None
        if d_r:   # data herdada de outro cabeçalho (RC5-213); a ordem do id fica a de antes
            j.update(data_ordem=j["data"], data=d_r[0], corrigido=True)
            j["obs"].append("corrigido: " + d_r[1])
        if j["fonte"] != "ogol":
            continue
        c = JOGO_CORRIGE.get((fim, j["data"], j["mandante"], j["visitante"]))
        if c:
            muda = {k: v for k, v in c.items() if k in ("mandante", "visitante", "gm", "gv", "data")}
            j.update(muda, corrigido=bool(muda))
            j["obs"].append(("corrigido: " if muda else "divergência: ") + c["motivo"])
        d = AWD.get((fim, j["mandante"], j["visitante"]))
        if d and not j["awd"]:
            j.update(gm=d["gm"], gv=d["gv"], awd=True, campo=d.get("campo"), corrigido=True)
            j["obs"].append(d["motivo"])
    # jogo decidido fora de campo na RSSSF ("awd"): vale o placar dado, também sobre o ogol
    for x in (x for x in rj if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])
                     and j.get("fase") == x.get("fase")), None)
        if alvo is not None and alvo is not x:
            if (alvo["gm"], alvo["gv"]) != (x["gm"], x["gv"]):
                alvo["obs"].append(f"o ogol dá {alvo['gm']}-{alvo['gv']} (placar de campo)")
            alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"] or (alvo["gm"], alvo["gv"]), obs_fonte=x["obs_fonte"])
    # onde o ogol e a RSSSF discordam, fica o placar que fecha a tabela da RSSSF
    tab0 = {x["clube"]: x for x in (tabs[0] if tabs else []) if x.get("v") is not None and x.get("gp") is not None}
    idx = {(x["mandante"], x["visitante"]): x for x in rj}
    if r["fonte_jogos"] == "ogol" and rj and tab0 and pv:
        def erros() -> int:   # o tamanho da diferença (um clube pode errar por mais de um jogo)
            calc = tabela(liga, pv)
            return sum(abs(calc[c][k] - x[q]) for c, x in tab0.items()
                       for k, q in (("gols_pro", "gp"), ("gols_contra", "gc"), ("vitorias", "v"), ("empates", "e")))
        base_err = erros()
        trocou = True
        while trocou:   # várias passadas: um placar pode só ajudar depois de outro trocado (o erro de um clube se compensa)
            trocou = False
            for j in liga:
                x = idx.get((j["mandante"], j["visitante"]))
                if x and j["fonte"] == "ogol" and not j.get("awd") and not j.get("corrigido") and (x["gm"], x["gv"]) != (j["gm"], j["gv"]):
                    antes = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    novo = erros()
                    if novo < base_err:
                        base_err, trocou = novo, True
                        j["obs"].append(f"placar da RSSSF ({x['gm']}-{x['gv']}; o ogol dá {antes[0]}-{antes[1]}): a tabela da RSSSF fecha com ele")
                        r["obs"].append(f"{j['mandante']} x {j['visitante']}: placar da RSSSF (o ogol dá {antes[0]}-{antes[1]})")
                    else:
                        j["gm"], j["gv"] = antes
    # data do transfermarkt nos jogos do ogol (o ogol grava o dia seguinte nos jogos da noite; revisão de 03/12/2026,
    # IRN1-002 e UAE1-006): vale quando o par aparece uma vez na página e a data fica a até 3 dias da do ogol ou o placar é o mesmo
    # (reconferência de 10/12: rodadas inteiras com a data da seguinte no ogol, Irã 2018/19), ou a do
    # ogol cai fora da temporada, como em 2006/07, com o ano errado); sem o
    # transfermarkt, a da RSSSF quando difere de 1 dia (onde ela tem data por jogo, bate com o transfermarkt)
    if r["fonte_jogos"] == "ogol":
        tm = TM.jogos("irn-1", fim, liga)
        por_par = por_rsssf = {(x["mandante"], x["visitante"]): x for x in rj}
        trocadas = Counter()
        for j in liga:
            if j["fonte"] != "ogol" or not j["data"]:
                continue
            fora = not (f"{fim - 1}-07-01" <= j["data"] <= f"{fim}-08-31")
            t_tm = tm.get((j["mandante"], j["visitante"]))
            nova, fonte = (t_tm["data"] if t_tm else None), "transfermarkt"
            x_r = por_rsssf.get((j["mandante"], j["visitante"]))
            if nova and not (f"{fim - 1}-07-01" <= nova <= f"{fim}-08-31"):
                nova = None   # o transfermarkt também erra o ano (Emirados 2013/14 e 2020/21): fica a do ogol
            elif nova and not fora and abs((date.fromisoformat(nova) - date.fromisoformat(j["data"])).days) > 3:
                if (t_tm["gm"], t_tm["gv"]) != (j["gm"], j["gv"]):
                    nova = None   # longe e com outro placar: outro jogo do mesmo par (mando trocado); fica a do ogol
                elif x_r and x_r["data"] == j["data"]:
                    nova = None   # a RSSSF tem a data do jogo e é a do ogol
            x = por_par.get((j["mandante"], j["visitante"]))
            if nova is None and x and x["data"]:
                dias = abs((date.fromisoformat(x["data"]) - date.fromisoformat(j["data"])).days)
                if dias == 1 or (fora and dias <= 366):
                    nova, fonte = x["data"], "RSSSF"
            if nova and nova != j["data"]:
                j["obs"].append(f"data do {fonte} (o ogol dá {j['data']})")
                j["data"] = nova
                trocadas[fonte] += 1
        for fonte, n in trocadas.items():
            r["obs"].append(f"{n} data(s) do {fonte} no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da "
                            "rodada seguinte)")
    # placares RSSSF x ogol (nas temporadas em que as duas têm os jogos)
    if rj and og and fim not in F.MATA_MATA:
        outro = {(x["mandante"], x["visitante"]): x for x in (rj if r["fonte_jogos"] == "ogol" else og)}
        nome = "RSSSF" if r["fonte_jogos"] == "ogol" else "ogol"
        ok = dif = 0
        for j in liga:
            x = outro.get((j["mandante"], j["visitante"]))
            if x and j is not x and not j.get("awd") and not x.get("awd"):
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} ({nome} {x['gm']}-{x['gv']})")
        r["conf"][nome] = (ok, dif)
    # autores (RSSSF)
    for j in liga:
        if j["fonte"] == "RSSSF" and j["autores"] and j["gm"] is not None:
            j["gols"], txt = autores(j, fim)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    # autores e data do mata-mata pelas Wikipédias (pendência de fonte 1): só a lista que soma o placar
    for j in liga:
        chave = (fim, j["mandante"], j["visitante"], j["fase"])
        g = GOLS_EXTRA.get(chave)
        if g and not j["gols"]:
            lst = [{"clube": j["mandante"] if lado == "m" else j["visitante"], "jogador": nome, "minuto": mi, "acrescimo": None,
                    "tipo": tipo, "fonte": g["fonte"]} for lado, nome, mi, tipo in g["gols"]]
            if len(lst) == j["gm"] + j["gv"] and sum(1 for x in lst if x["clube"] == j["mandante"]) == j["gm"]:
                j["gols"] = lst
                j["obs"].append("autores dos gols: " + g["motivo"])
        d = DATA_EXTRA.get(chave)
        if d and not j["data"]:
            j["data"] = d["data"]
            j["obs"].append(d["motivo"])
    # autores das fichas dos jogos (transfermarkt até 2011/12, ogol depois): só a ficha que soma o placar
    r["autores"] = ""
    if r["fonte_jogos"] == "ogol" and fim in AF.FONTE:
        por_jogo = AF.gols(fim, liga)
        for j in liga:
            if id(j) in por_jogo and not j["gols"]:
                j["gols"] = por_jogo[id(j)]
        com_gol = [j for j in liga if j["gm"] is not None and j["gm"] + j["gv"]]
        r["autores"] = (f"fichas do {AF.FONTE[fim]}, {sum(1 for j in com_gol if j['gols'])} de {len(com_gol)} jogos com gol "
                        "(as outras fichas não têm os gols ou não somam o placar)")
    # conferência da tabela (temporadas de pontos corridos com os jogos todos)
    if tab0 and liga and pv and fim not in F.MATA_MATA and r["esperados"] and len(liga) >= r["esperados"]:
        calc = tabela(liga, pv)
        for c, x in tab0.items():
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"]}
            cc = calc.get(c)
            if not cc or any(cc[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {c}: RSSSF {pub}, jogos { {k: (cc or {}).get(k) for k in pub} }")
    if fim == 2026 and tab0 and liga:   # tabela na parada
        calc = tabela(liga, pv or 3)
        for c, x in tab0.items():
            cc = calc.get(c, {})
            if (cc.get("jogos"), cc.get("gols_pro"), cc.get("gols_contra")) != (x["jogos"], x["gp"], x["gc"]):
                r["difs"].append(f"tabela na parada, {c}: RSSSF {x['jogos']} jogos {x['gp']}-{x['gc']}, jogos do ogol "
                                 f"{cc.get('jogos')} jogos {cc.get('gols_pro')}-{cc.get('gols_contra')}")
    for j in liga:   # D-259: suspenso e completado depois (explicacoes.SUSPENSO); a data do fim só ordena (o id não muda)
        s_ = SUSPENSO.get((fim, j["data"], j["mandante"], j["visitante"]))
        if s_:
            j.update(data_ordem=j.get("data_ordem") or j["data"], data=s_[0])
            j["obs"].append(s_[1])
    r["clf"], r["pub"] = classificacao(fim, of, tabs, ordem_final, liga, pv, r)
    r["fases"] = fases(fim, tabs, liga)
    r["jogos"] = liga
    r["formato"] = formato(fim, r)
    return r


def autores(j: dict, fim: int) -> tuple[list[dict], str]:
    a = F.ler_rsssf.autores(j["autores"], j["gm"], j["gv"])
    if not a:
        return [], j["autores"].strip("[] ")
    lados = (j["visitante"], j["mandante"]) if j.get("lados_trocados") else (j["mandante"], j["visitante"])
    gols = [{"clube": lados[i], "jogador": re.sub(r"\s+", " ", nome).strip(" .,'"), "minuto": mi, "acrescimo": None,
             "tipo": tipo, "fonte": "RSSSF"} for i, lado in enumerate(a) for nome, mi, tipo in lado]
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        gr = GRAFIA_RSSSF.get((fim, g["clube"], g["jogador"]), g["jogador"])   # RC5-351, RC5-610 (explicacoes.py)
        if isinstance(gr, tuple):   # RC5-607: a grafia e a nota no jogo
            gr, nota = gr
            if nota not in j["obs"]:
                j["obs"].append(nota)
        g["jogador"] = gr
        if g["minuto"] is not None and g["minuto"] > 90:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def vencedor(jogos: list[dict], a: str, b: str) -> str | None:
    tot, pen = Counter(), Counter()
    for j in jogos:
        if j["wo"]:
            return j["mandante"]
        tot[j["mandante"]] += j["gm"]
        tot[j["visitante"]] += j["gv"]
        if j["pm"] is not None:
            pen[j["mandante"]] += j["pm"]
            pen[j["visitante"]] += j["pv"]
    if tot[a] != tot[b]:
        return a if tot[a] > tot[b] else b
    if pen[a] != pen[b]:
        return a if pen[a] > pen[b] else b
    return None


def regionais(fim: int, tabs: list, liga: list, na_final: set, obs_linha: dict, pv: int = 2) -> list[dict]:
    """1970/71 e 1971/72: os clubes da fase regional que não chegaram à fase final, pela fase alcançada (revisão de
    03/12/2026, IRN1-006): classificado que não jogou a fase final, vice da região, 3º e 4º da região (pelo jogo do 3º
    lugar), eliminados nos grupos. Na mesma fase, pela campanha toda na fase regional (grupo e mata-mata da região; D-02
    A, D-295: ninguém foi isento): por jogo quando os clubes vêm de grupos de tamanhos diferentes (D-247), crus quando do
    mesmo tamanho (ordem_na_fase). Os números são os da fase de grupos regional."""
    linha, regiao_de, tam = {}, {}, {}
    for t in tabs:
        fase, grupo = fase_da_tabela(fim, t)
        if fase == "Fase regional":
            for x in t:
                linha.setdefault(x["clube"], x)
                regiao_de.setdefault(x["clube"], grupo.split(" - ")[0])
                tam.setdefault(x["clube"], len(t))
    jogos = {f: [j for j in liga if j["fase"] == f"Fase regional - {f}"] for f in ("Final", "Disputa do 3º lugar", "Semifinais")}
    nivel = {}
    for f, venc_nivel, perd_nivel in (("Final", None, 1), ("Disputa do 3º lugar", 2, 3), ("Semifinais", None, 3)):
        for a, b in dict.fromkeys(tuple(sorted((j["mandante"], j["visitante"]))) for j in jogos[f]):
            v = vencedor([j for j in jogos[f] if {j["mandante"], j["visitante"]} == {a, b}], a, b)
            if v:
                for c, n in ((v, venc_nivel), (b if v == a else a, perd_nivel)):
                    if n is not None and c not in nivel:
                        nivel[c] = n
    rotulo = {0: "classificado na fase regional, mas não jogou a fase final", 1: "vice da região", 2: "3º da região",
              3: "4º da região", 4: "eliminado nos grupos"}
    por_nivel = defaultdict(list)
    for c, x in linha.items():
        if c in na_final:
            continue
        n = 0 if re.search(r"(?i)qualified", x.get("obs") or "") else nivel.get(c, 4)
        obs_linha[c] = f"fase regional, {regiao_de[c]}: {rotulo[n]}; números da fase de grupos regional"
        por_nivel[n].append(x)
    mata = tabela([j for j in liga if j["fase"].startswith("Fase regional - ")], pv)
    return [x for n in sorted(por_nivel) for x in ordem_na_fase(por_nivel[n], tam, mata)]


def ordem_na_fase(xs: list[dict], tam: dict[str, int], mata: dict | None = None) -> list[dict]:
    """Os eliminados na mesma fase (D-02 A, D-263, D-295; 02/01/2027): pela campanha toda (a fase de grupos mais os jogos
    de mata-mata que cada um jogou, `mata`: nenhum clube do Irã foi isento de uma fase, e a D-268 não entra); por jogo
    (pontos, saldo e gols pró por jogo) só quando vêm de grupos de tamanhos diferentes (D-247), crus quando do mesmo
    tamanho; desempate pelo saldo e pelos gols pró (o critério oficial da época não é conhecido). A posição no grupo não
    vem antes dos pontos (opção C, recusada); ela só desempata o empate completo."""
    por_jogo = len({tam.get(x["clube"]) for x in xs}) > 1
    mata = mata or {}

    def chave(x: dict) -> tuple:
        m = mata.get(x["clube"], {})
        pts = (x["pontos"] or 0) + m.get("pontos", 0)
        sg = (x["gp"] or 0) - (x["gc"] or 0) + m.get("gols_pro", 0) - m.get("gols_contra", 0)
        gp = (x["gp"] or 0) + m.get("gols_pro", 0)
        d = ((x["jogos"] or 0) + m.get("jogos", 0) or 1) if por_jogo else 1
        return (-pts / d, -sg / d, -gp / d, x["pos"])
    return sorted(xs, key=chave)


def cidade_da_epoca(c: str, fim: int) -> str:
    """Cidade do clube que mudou de cidade, na temporada (clubes_irn.CIDADE_POR_ANO; regra D-29 a)."""
    return next((f"jogava em {cid}" for a, b, cid in CIDADE_POR_ANO.get(c, []) if a <= fim <= b), "")


def classificacao(fim: int, of: dict, tabs: list, ordem_final: list, liga: list, pv: int | None, r: dict) -> tuple[list, list]:
    camp, vice = of["campeao"], of["vice"]
    pub = []
    for t in tabs:
        fase, grupo = fase_da_tabela(fim, t)
        for x in t:
            pub.append({"fase": fase, "grupo": grupo, "posicao": x["pos"], "nome_fonte": x["nome"], "clube": x["clube"],
                        "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                        "gols_contra": x["gc"], "pontos": x["pontos"],
                        "fonte": f"RSSSF (iran{fim}: {(x['etapa'] + ' ' if x['etapa'] else '')}{x['secao'][:40]})".strip()})
    obs_linha = {}
    if fim in (1971, 1990, 1993, 1995):
        # pela fase alcançada (D-02, D-263): campeão e vice (das fontes, D-262), os semifinalistas e os eliminados nos
        # grupos, na mesma fase pelos pontos da fase de grupos (ordem_na_fase); 1970/71: o 3º e o 4º da "Final Ranking"
        # da página (D-74)
        grupos = [t for t in tabs if fase_da_tabela(fim, t)[0] in ("Fase final", "Primeira fase")]
        linha = {x["clube"]: x for t in grupos for x in t}
        tam = {x["clube"]: len(t) for t in grupos for x in t}
        topo = [x["clube"] for x in ordem_final[0]] if ordem_final else [camp, vice]
        semis = [j for j in liga if j["fase"] == "Semifinais"]
        perdedores = []
        for a, b in dict.fromkeys(tuple(sorted((j["mandante"], j["visitante"]))) for j in semis):
            v = vencedor([j for j in semis if {j["mandante"], j["visitante"]} == {a, b}], a, b)
            if v:
                perdedores.append(b if v == a else a)
        if fim == 1993:   # o Tractor perdeu a semifinal para o Pas Tehran (JOGOS_EXTRA; já vem dos jogos)
            perdedores += ["Tractor"]
        perdedores = [linha[c] for c in dict.fromkeys(perdedores) if c not in topo and c in linha]
        # a campanha toda (D-295): os semifinalistas com os jogos da semifinal (sem disputa do 3º lugar nesses anos)
        mata = tabela([j for j in liga if j["fase"] in ("Semifinais", "Disputa do 3º lugar", "Final")], pv or 2)
        topo += [x["clube"] for x in ordem_na_fase(perdedores, tam, mata)]
        resto = ordem_na_fase([x for x in linha.values() if x["clube"] not in topo], tam)
        ordem = [linha[c] for c in topo if c in linha] + resto
        for i, c in enumerate(topo):
            obs_linha[c] = ("campeão" if i == 0 else "vice" if i == 1 else "3º lugar" if i == 2 and ordem_final else
                            "4º lugar" if i == 3 and ordem_final else "semifinalista")
        r["obs"].append("classificação pela fase alcançada (D-263): campeão e vice das fontes" +
                        (", 3º e 4º pela \"Final Ranking\" da página (D-74); os eliminados nos grupos da fase final"
                         " pelos pontos da fase de grupos (grupos do mesmo tamanho)"
                         if fim == 1971 else "; os semifinalistas e os eliminados nos grupos pela campanha toda (a fase de "
                         "grupos e, dos semifinalistas, a semifinal; D-295; grupos do mesmo tamanho)") +
                        ", depois saldo e gols pró; os números são os da fase de grupos" +
                        ("; abaixo dos 8 da fase final, os da fase regional pela fase alcançada (na mesma fase, pela "
                         "campanha toda na região, grupo e mata-mata, D-295; por jogo quando os grupos têm tamanhos "
                         "diferentes, D-247)" if fim == 1971 else ""))
    elif fim == 1972:
        ordem = next(t for t in tabs if fase_da_tabela(fim, t)[0] == "Fase final")
        r["obs"].append("classificação: a fase final; abaixo dos 8, os da fase regional pela fase alcançada (na mesma fase, "
                        "pela campanha toda na região, grupo e mata-mata, D-295; por jogo quando os grupos têm tamanhos "
                        "diferentes, D-247 e D-263)")
    else:
        ordem = tabs[0]
    if fim in (1971, 1972):
        ordem = list(ordem) + regionais(fim, tabs, liga, {x["clube"] for x in ordem}, obs_linha, pv or 2)
    if camp:
        ordem = sorted(ordem, key=lambda x: (x["clube"] != camp, x["clube"] != vice))
    clf = []
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        reb = REBAIXADOS.get(fim, {}).get(x["clube"])   # RC5-603 (explicacoes.py): a prova fica na observação
        sem_marca = NOTA_SEM_MARCA.get(fim, {}).get(x["clube"], "")   # D-325 e RC5-666: só a nota, sem a marca
        sit = ("campeao" if camp and x["clube"] == camp else
               "rebaixado" if reb or (not sem_marca and re.search(r"(?i)relegat", x.get("obs") or "") and
                                      not re.search(r"(?i)playoff", x.get("obs") or "")) else "")
        clf.append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                    "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "ajuste_pontos": ajuste,
                    "situacao": sit, "fonte": "RSSSF" + (" (com o campeão e o vice oficiais em cima)" if camp else ""),
                    "observacao": "; ".join(o for o in (obs_linha.get(x["clube"], ""), reb or "", sem_marca,
                                                                 cidade_da_epoca(x["clube"], fim))
                                            if o)})
    return clf, pub


def fases(fim: int, tabs: list, jogos: list) -> list[tuple]:
    if fim not in F.MATA_MATA:
        return [("Liga", "liga", "pontos_corridos", "")]
    saida = []
    for t in tabs:
        f, _ = fase_da_tabela(fim, t)
        if f not in [x[0] for x in saida]:
            ng = len({fase_da_tabela(fim, u)[1] for u in tabs if fase_da_tabela(fim, u)[0] == f})
            tipo = "liga" if f == "Fase final" and fim == 1972 else "grupos"
            saida.append((f, tipo, "pontos_corridos", "" if tipo == "liga" else ng))
    for f in sorted({j["fase"] for j in jogos}, key=lambda f: ORDEM_FASE[f]):
        js = [j for j in jogos if j["fase"] == f]
        serie = "ida_volta" if any(j.get("perna") for j in js) else "jogo_unico"
        saida.append((f, "mata_mata", serie, ""))
    return sorted(saida, key=lambda x: ORDEM_FASE[x[0]])


def formato(fim: int, r: dict) -> str:
    if fim == 1971:
        return "fase regional (4 regiões) e fase final (2 grupos de 4, semifinais e final)"
    if fim == 1972:
        return "fase regional (4 regiões com grupos e mata-mata) e fase final de 8 em pontos corridos"
    if fim in (1990, 1993, 1995):
        return "dois grupos, semifinais e final"
    s = f"pontos corridos, {r['n']} clubes"
    if not r["jogos"]:
        s += " (sem jogos: só a tabela final)" if fim != 1979 else " (sem jogos: só a tabela na parada)"
    elif fim == 2026:
        s += " (jogos até a parada)"
    elif r["esperados"] and len(r["jogos"]) < r["esperados"]:
        s += " (jogos incompletos)"
    return s


def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def nome_oficial(fim: int) -> str:
    return ("Local League" if fim <= 1972 else "Takht Jamshid Cup" if fim <= 1979 else "Qods League" if fim == 1990 else
            "Azadegan League" if fim <= 2001 else "Iran Pro League")


# ----------------------------------------------------------------------------------------------------- artilheiro
def _tokens(s: str) -> list[str]:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return [t for t in re.split(r"[^a-z]+", s) if len(t) >= 3]


def mesmo_jogador(a: str, b: str) -> bool:
    """O mesmo jogador em duas grafias: o sobrenome igual ou quase igual ("Diabaté"/"Diabate", "Mensah"/"Mensha"); o
    1º nome só conta quando um dos dois é um nome só ("Kiros", "Edinho")."""
    ta, tb = _tokens(a), _tokens(b)
    for i, x in enumerate(ta):
        for k, y in enumerate(tb):
            if i == 0 and k == 0 and len(ta) > 1 and len(tb) > 1:
                continue
            if x == y or (len(x) >= 5 and SequenceMatcher(None, x, y).ratio() >= 0.8):
                return True
    return False


def en_lista_artilheiros() -> dict[int, tuple[int, list[str]]]:
    """O artilheiro da lista de campeões da Wikipédia en (wikipedia/en_campeoes.txt, coluna "Top scorer (club) (goals)"):
    fim -> (gols, [jogadores])."""
    t = (DADOS / "wikipedia" / "en_campeoes.txt").read_text(encoding="utf-8")
    saida = {}
    for bloco in t.split("\n|-"):
        m = re.search(r"\[\[[^|\]]*\|(\d{4})[–-](\d{2,4})\]\]", bloco)
        g = re.search(r"\((\d+)\)\s*$", bloco.strip())
        if not m or not g or "flagicon" not in bloco:
            continue
        ult = bloco[bloco.rindex("|", 0, bloco.index("flagicon")):]
        nomes = [n for n in re.findall(r"\}\}\s*'*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", ult)]
        saida[int(m.group(1)) + 1] = (int(g.group(1)), nomes)
    return saida


EN_LISTA = en_lista_artilheiros()


def artilheiro(r: dict, jogos: list[dict], gols_ed: int, autores_ed: int) -> tuple[list[dict], str]:
    """D-324 (02/01/2027, a D-253 para todas as ligas): a soma dos gols com autor do pacote, conferida (95% ou mais dos
    gols com autor e a temporada com todos os jogos), e a Wikipédia en (o artigo da temporada, explicacoes.ARTILHEIRO_EN;
    sem ele, a lista de campeões, en_campeoes.txt). Fica o jogador que as duas dão com o mesmo número; o mesmo jogador
    com números diferentes fica com o número da soma (D-253); uma fonte só (sem a en; ou jogadores diferentes) sai, com
    a nota na edição. Devolve as linhas do artilheiros.csv e a nota ("" quando não há)."""
    fim, tp = r["fim"], r["of"]["temporada"]
    if not (gols_ed and autores_ed >= 0.95 * gols_ed and fim not in F.MATA_MATA):   # (só o mata-mata tem jogos nesses anos)
        return [], ""
    por = defaultdict(Counter)
    for j in jogos:
        for g in j["gols"]:
            if g["tipo"] != "contra":
                por[g["jogador"]][g["clube"]] += 1
    if not por:
        return [], ""
    tot = {p_: sum(c.values()) for p_, c in por.items()}
    topo = max(tot.values())
    lideres = [p_ for p_ in por if tot[p_] == topo]
    soma = f"soma dos gols com autor ({autores_ed} de {gols_ed})"
    completa = bool(r["esperados"]) and len(r["jogos"]) >= r["esperados"]
    if not completa:
        return [], (f"sem artilheiro: a soma dos autores dá {', '.join(lideres)} com {topo}, mas a temporada não tem todos "
                    f"os jogos (D-324)")
    en, rot_en = ARTILHEIRO_EN.get(fim), "a Wikipédia en"
    if en is None and fim in EN_LISTA:
        en, rot_en = EN_LISTA[fim], "a Wikipédia en (lista de campeões)"
    if en is None:
        return [], f"sem artilheiro: só a soma dos autores, {', '.join(lideres)} com {topo} (D-324: uma fonte só)"
    n_en, nomes_en = en
    lista = EN_LISTA.get(fim)
    nota_lista = (f"; a lista de campeões da Wikipédia en dá {lista[0]}" if lista and rot_en == "a Wikipédia en" and
                  lista[0] != n_en and all(any(mesmo_jogador(a, b) for b in lista[1]) for a in nomes_en) else "")
    par = {}   # nome da en -> jogador da soma (o de mais gols entre os que casam)
    for ne in nomes_en:
        cands = [p_ for p_ in por if mesmo_jogador(p_, ne)]
        if cands:
            par[ne] = max(cands, key=lambda p_: tot[p_])
    ordem = list(por)
    confirmados = sorted((ne for ne in nomes_en if ne in par and tot[par[ne]] == n_en == topo), key=lambda ne: ordem.index(par[ne]))
    if confirmados:
        fora = [ne for ne in nomes_en if ne not in confirmados]
        extra = "".join(f"; {rot_en} dá também {ne} com {n_en}" + (f", a soma dá {tot[par[ne]]}" if ne in par else "")
                        for ne in fora)
        extra += "".join(f"; a soma dá também {p_} com {topo}, que {rot_en} não tem"
                         for p_ in lideres if p_ not in {par[ne] for ne in confirmados})
        return [{"temporada": tp, "jogador": par[ne], "clube": por[par[ne]].most_common(1)[0][0], "gols": topo,
                 "fonte": f"{soma}; confere com {rot_en}" + extra + nota_lista} for ne in confirmados], ""
    mesmos = [ne for ne in nomes_en if ne in par and par[ne] in lideres]
    if mesmos:   # D-253: o mesmo jogador, o número da soma
        return [{"temporada": tp, "jogador": par[ne], "clube": por[par[ne]].most_common(1)[0][0], "gols": topo,
                 "fonte": f"{soma}; {rot_en} dá o mesmo jogador com {n_en} (D-253){nota_lista}"} for ne in mesmos], ""
    return [], (f"sem artilheiro: a soma dos autores dá {', '.join(lideres)} com {topo} e {rot_en} dá "
                f"{' e '.join(nomes_en)} com {n_en} (D-324: jogadores diferentes)")

def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    res = [edicao(o) for o in lista() if not so or o["fim"] in so]
    ed_l, fa_l, pa_l, go_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    for r in res:
        of, fim, tp = r["of"], r["fim"], r["of"]["temporada"]
        ed_l.append({"temporada": tp, "ano_inicio": fim - 1, "ano_fim": fim, "nome_oficial": f"{nome_oficial(fim)} {tp}",
                     "num_clubes": r["n"] or "", "pontos_vitoria": r["pv"] or "", "formato": r["formato"],
                     "campeao": of["campeao"] or "", "vice": of["vice"] or "",
                     "fontes": "lista de campeões (Wikipédia e RSSSF)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               ("; tabela: RSSSF" if r["pub"] else "") +
                               (f"; autores dos gols: fichas do {AF.FONTE[fim]}" if r.get("autores") else ""),
                     "observacao": "; ".join(([f"temporada {of['situacao']} (sem campeão)"] if of["situacao"] else []) + r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                                     "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores_ed = 0
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j["grupo"], j.get("data_ordem") or j["data"] or "",
                                                  j.get("rodada") or 0))
        for k, j in enumerate(jogos, 1):
            pid = f"{fim}-{k:04d}"
            obs = list(j["obs"])
            if j.get("perna"):
                obs.append("jogo de ida" if j["perna"] == 1 else "jogo de volta")
            if j["prorrogacao"]:
                obs.append("com prorrogação")
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            esp = ""
            if j.get("awd"):
                esp = "awd"
                obs.append("decidido fora de campo: placar dado" + (f"; {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "")
                           + (f" (RSSSF: {j['obs_fonte']})" if j.get("obs_fonte") else ""))
            if j.get("wo"):
                esp = "wo"
                obs.append(f"W.O.: vitória do {j['mandante']} ({j['obs_fonte']})")
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                         "hora": None, "mandante": j["mandante"], "visitante": j["visitante"], "gols_mandante": j["gm"],
                         "gols_visitante": j["gv"], "penaltis_mandante": j["pm"], "penaltis_visitante": j["pv"],
                         "resultado_especial": esp, "estadio": None, "cidade": "", "publico": j.get("publico"),
                         "fonte": j["fonte"], "fonte_id": j["fonte_id"], "gols_texto": j.get("gols_texto", ""),
                         "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += (j["gm"] or 0) + (j["gv"] or 0)
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores_ed += 1
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            usados.add(p["clube"])
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], fim))
        art_l, nota = artilheiro(r, jogos, gols_ed, autores_ed)   # D-324, RC5-657
        ar_l += art_l
        if nota:
            r["obs"].append(nota)
            ed_l[-1]["observacao"] = "; ".join(o for o in (ed_l[-1]["observacao"], nota) if o)
        conferida = bool(r["pub"]) and bool(r["jogos"]) and fim not in F.MATA_MATA and bool(r["esperados"]) \
            and len(r["jogos"]) >= r["esperados"]
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados"] or "") if r["jogos"] else "",
                     "tabelas_conferidas": 1 if conferida else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores_ed, "observacao": "; ".join(r["difs"][:3])})
    for arq in sorted((DADOS / "ogol").glob("[0-9]*.json")):
        fim = int(arq.stem)
        for o in json.loads(arq.read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if clube(nm, fim):
                    nomes_fonte[clube(nm, fim)]["ogol"].add((nm, fim))
    cl_l = []
    for c in sorted(usados):
        cidade, provincia = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos in sorted(por.items(), key=lambda x: (min(x[1]), x[0])):   # o nome desempata
                partes.append(f"{fonte}:{nm}:{min(anos) if min(anos) == max(anos) else f'{min(anos)}-{max(anos)}'}")
        cl_l.append({"clube": c, "regiao": provincia, "cidade": cidade, "pais": "IRN", "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "irn-1", "nome": "Campeonato Iraniano", "nome_curto": "Iraniano", "tipo": "liga", "nivel": 1,
        "pais": "IRN", "pais_nome": "Irã", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Iraniano",
        "menu_painel": "Irã · 1ª divisão", "do_painel": "do Campeonato Iraniano", "o_painel": "o Campeonato Iraniano",
        "observacao": "Local League (1970/71-1971/72), Takht Jamshid Cup (1973/74-1978/79), Qods League (1989/90), Azadegan "
                      "League (1991/92-2000/01) e Iran Pro League (Persian Gulf Pro League; 2001/02 em diante)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "IRN", "nome": "Irã", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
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
    for k in AF.mj_sem_gol():
        print("AVISO: autores_fichas._MJ sem gol:", k)
    for r in res:
        print(r["of"]["temporada"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:90])
    json.dump([{"temporada": r["of"]["temporada"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"], "autores": r.get("autores", "")} for r in res],
              open(DADOS / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
