"""Punições e bônus de pontos dos estaduais, lidos das tabelas publicadas (revisão de 23/12/2026, item 3).

Os importadores dos estaduais tinham `ajustes = {}`: o pacote saía com `ajuste_pontos` 0 em todas as linhas, embora as
páginas mostrem pontos perdidos ("6.Tuntum 14 ... 13", MA 2024), bônus ("Avaí ... (+ bp)", SC 2009) e pontos extras de
uma fase para a outra ("o vencedor da 1ª Fase levará 02 pontos extras", CE 2014).

Aqui, para cada fase e grupo, vale a última tabela publicada dela. Uma linha dá ajuste quando:
1. a tabela conta os pontos do ano (a maioria das linhas fecha Pts = pv x V + E com o pv do ano; outro sistema de pontos,
   como os pênaltis valendo ponto, não é punição);
2. J, V, E, D, GP e GC da linha são os dos jogos lidos da fase (e do grupo), ou seja, a tabela e os jogos concordam e só os
   pontos diferem;
3. poucas linhas da tabela diferem (até 2, ou um terço da tabela): muitas é sinal de outra regra de pontos;
4. os pontos da linha ficam na ordem da tabela (não passam o de cima nem ficam abaixo do de baixo): fora dela, é erro de
   digitação da página ("06. Galícia 25" entre 16 e 14, BA 1947).
Quando a linha não fecha com os jogos (os turnos que viram uma fase só, MA 2012), o ajuste vale se a página fala em pontos
descontados (para os negativos) ou em bônus e pontos extras (para os positivos).
A classificação geral (a linha soma mais jogos que os da fase) dá o total do clube na edição: o ajuste dela não se soma
aos das fases; só a diferença entra (SE 2009: o -6 do Olímpico vinha na 1ª fase e de novo na geral).
O ajuste é Pts da tabela - (pv x V + E), por fase: `{(fase, clube): pontos}`.

Uso no importar.py de cada estado: `ajustes_fase = punicoes.das_tabelas(ano, partidas, tabs, pv, campanha, nome, log)`;
`punicoes.total(ajustes_fase)` dá o ajuste da edição por clube (o `ajuste_pontos` do pacote).
"""
from __future__ import annotations

import re
from collections import defaultdict

DESCONTO = re.compile(r"(?i)points?\s+deduct|deduct\w*\s+\d+\s+points?|pontos?\s+descontad|descont\w+\s+\d+\s+pontos?|"
                      r"perde[ur]\s+\d+\s+pontos?|lost\s+\d+\s+points?|punid|punish|puniç")
BONUS = re.compile(r"(?i)\bbonus|bonifica|pontos?\s+extras?|extra\s+points?|\(\+\s*bp\)")


def _texto(ano) -> str:
    """Texto da página da edição (o edicoes.py e o rsssf_<uf>1.py do estado que roda já estão carregados)."""
    import edicoes
    import rsssf
    try:
        t = str(ano)
        pagina = edicoes.pagina_rsssf(t) if hasattr(edicoes, "pagina_rsssf") else None
        return rsssf.texto(edicoes.ano_de(t), pagina)
    except Exception:
        return ""


def _cita(texto: str, r: dict, padrao: re.Pattern) -> bool:
    """O desconto (ou o bônus) escrito na página é deste clube? Uma linha do texto com o padrão e o nome do clube (ou a
    marca da linha da tabela, "*" ou "[1]"). O texto de outro clube não vale (RC5-356: o "*Inter(sm) are punished with 5
    pts reduced" de RS 1989 liberava o -1 do Passo Fundo; RC5-365: o "winner of each stage gets bonus points" de SE 2000)."""
    nome = (r.get("nome") or "").strip()
    nomes = [n.lower() for n in (nome, nome.split()[0] if nome else "") if len(n) >= 4]
    obs = r.get("obs") or ""
    for linha in texto.splitlines():
        if not padrao.search(linha):
            continue
        baixa = linha.lower()
        if any(n in baixa for n in nomes):
            return True
        if any(m in obs and linha.lstrip().startswith(m) for m in ("*", "[", "+")):
            return True
    return False


def das_tabelas(ano, partidas: list, tabs: list[tuple], pv: int, campanha, nome, log: list[str]) -> dict[tuple, int]:
    texto = None
    ultima: dict[tuple, tuple] = {}
    for tb, linhas, nome_id in tabs:   # a última tabela de cada fase e grupo (as de cima são parciais)
        if tb.linhas and linhas:   # os mesmos clubes: grupos sem rótulo na página são tabelas diferentes (SE 2012)
            ultima[(tb.fase, tb.grupo or "", frozenset(linhas))] = (tb, linhas, nome_id)
    saida: dict[tuple, int] = defaultdict(int)
    geral: dict[str, tuple] = {}
    geral_fecha: dict[str, dict] = {}   # clube cuja linha da classificação geral fecha sem ajuste (RC5-363)
    camp_tudo = campanha(partidas)
    for (fase, grupo, _clubes), (tb, linhas, nome_id) in ultima.items():
        fecha = {p: sum(r["pts"] == p * r["v"] + r["e"] for r in tb.linhas) for p in (2, 3)}
        if fecha[pv] < max(fecha.values()) or fecha[pv] * 2 < len(tb.linhas):
            continue   # outro sistema de pontos na tabela
        bloco = [p for p in partidas if p.fase == fase and (not grupo or p.grupo == grupo)] or \
            [p for p in partidas if p.fase == fase]   # o grupo único da fase vira sem grupo nos jogos (BRARJ1-019)
        camp = campanha(bloco)
        dif = []
        for i, r in enumerate(tb.linhas):
            c = nome_id.get(r["nome"])
            d = r["pts"] - (pv * r["v"] + r["e"])
            if d and c:
                # pontos fora da ordem da própria tabela: erro de digitação da página, não punição ("06. Galícia 25"
                # entre 16 e 14, BA 1947)
                acima = tb.linhas[i - 1]["pts"] if i else None
                abaixo = tb.linhas[i + 1]["pts"] if i + 1 < len(tb.linhas) else None
                if (acima is not None and r["pts"] > acima) or (abaixo is not None and r["pts"] < abaixo):
                    log.append(f"{ano}: {fase}{' / ' + grupo if grupo else ''}: {nome(c)} com {r['pts']} pontos na "
                               f"tabela ({d:+d}), fora da ordem da tabela (erro da página?): sem ajuste")
                    continue
                dif.append((c, d, r))
            elif c and not d and linhas.get(c) and linhas[c] == camp_tudo.get(c) and                     linhas[c][0] > (camp.get(c) or [0])[0]:
                geral_fecha[c] = r
        if not dif:
            continue
        if len(dif) > max(2, len(tb.linhas) // 3):
            # muitas linhas diferentes é outra regra de pontos, a não ser que todas percam pontos e a página fale em
            # pontos perdidos (SE 2010: quatro clubes com -3)
            if texto is None:
                texto = _texto(ano)
            if not (all(d < 0 for _c, d, _r in dif) and DESCONTO.search(texto)):
                continue
        for c, d, r in dif:
            j_fase = (camp.get(c) or [0])[0]
            if linhas.get(c) and linhas[c][0] > j_fase:
                # classificação geral (a linha soma mais jogos que os da fase): o ajuste dela é o total do clube na edição,
                # não mais um ajuste (SE 2009: o -6 do Olímpico vinha na 1ª fase e de novo na geral)
                if texto is None:
                    texto = _texto(ano)
                # só com o desconto ou o bônus escrito na página (RC5-270, revisão de 26/12: a "Final standings" de SP 2008
                # repetia para o São Paulo os pontos da 1ª fase e somava os jogos da semifinal, e o -3 era falso; RS 2008,
                # MG 2021 e GO 1971 iguais); sem o texto, ficam os ajustes das tabelas das fases
                if (_cita(texto, r, DESCONTO) if d < 0 else BONUS.search(texto)):   # o desconto, só o escrito para o clube
                    geral[c] = (d, fase, r)
                elif linhas[c] == camp_tudo.get(c):
                    log.append(f"{ano}: {fase}{' / ' + grupo if grupo else ''}: {nome(c)} com {r['pts']} pontos na "
                               f"classificação geral ({d:+d}), sem desconto nem bônus escrito na página: sem ajuste")
                else:
                    log.append(f"{ano}: {fase}{' / ' + grupo if grupo else ''}: {nome(c)} com {r['pts']} pontos na "
                               f"classificação geral ({d:+d}), mas a linha não fecha com os jogos lidos: sem ajuste")
                continue
            if camp.get(c) != linhas.get(c):
                # a linha não fecha com os jogos da fase (os turnos que viram uma fase só, MA 2012), mas a página explica
                # os pontos ("* 6 points deducted"): vale a página
                if texto is None:
                    texto = _texto(ano)
                if (_cita(texto, r, DESCONTO) if d < 0 else BONUS.search(texto)):   # o desconto, só o escrito para o clube
                    saida[(fase, c)] += d
                    log.append(f"{ano}: {fase}{' / ' + grupo if grupo else ''}: {nome(c)} {d:+d} ponto(s) (tabela da "
                               f"página: {r['pts']} pontos com {r['v']} V e {r['e']} E; a página fala em pontos "
                               f"{'descontados' if d < 0 else 'de bônus'})")
                    continue
                log.append(f"{ano}: {fase}{' / ' + grupo if grupo else ''}: {nome(c)} com {r['pts']} pontos na tabela "
                           f"({d:+d}), mas a linha não fecha com os jogos lidos: sem ajuste")
                continue
            saida[(fase, c)] += d
            log.append(f"{ano}: {fase}{' / ' + grupo if grupo else ''}: {nome(c)} {d:+d} ponto(s) (tabela da página: "
                       f"{r['pts']} pontos com {r['v']} V e {r['e']} E; punição ou bônus)")
    for c, (d, fase, r) in geral.items():   # o total da classificação geral vale; a diferença fica na fase dela
        nas_fases = sum(x for (_f, k), x in saida.items() if k == c)
        if nas_fases != d:
            saida[(fase, c)] += d - nas_fases
            log.append(f"{ano}: classificação geral da página: {nome(c)} {d:+d} ponto(s) no total ({r['pts']} pontos com "
                       f"{r['v']} V e {r['e']} E){f'; nas fases, {nas_fases:+d}' if nas_fases else ''}")
    # a classificação geral da página fecha sem ajuste (Pts = pv x V + E, com os jogos lidos): o ajuste de uma fase que a
    # página não explica é erro de conta da tabela da fase (RC5-363: MA 2008 Sampaio Corrêa, PB 2016 Santa Cruz)
    for c, r in geral_fecha.items():
        for k in [k for k, v in saida.items() if k[1] == c and v < 0]:   # só os descontos: o bônus da fase decisiva (o
            # campeão de turno) a geral muitas vezes não soma
            if texto is None:
                texto = _texto(ano)
            if not _cita(texto, r, DESCONTO):
                log.append(f"{ano}: {k[0]}: {nome(c)} sem o ajuste de {saida[k]:+d} (a classificação geral da página fecha "
                           f"sem ajuste e a página não o explica)")
                saida[k] = 0
    return {k: v for k, v in saida.items() if v}


def total(ajustes_fase: dict[tuple, int]) -> dict[str, int]:
    saida: dict[str, int] = defaultdict(int)
    for (_f, c), d in ajustes_fase.items():
        saida[c] += d
    return {c: d for c, d in saida.items() if d}
