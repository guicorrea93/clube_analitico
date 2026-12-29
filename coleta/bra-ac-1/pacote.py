"""Grava o pacote do Campeonato Acreano (data/coleta/bra-ac-1/pacote/) e o relatório (docs/coleta/bra-ac-1.md),
no formato de docs/agente-coleta-COMECE-AQUI.md, seção 4. Chamado por importar.py.
"""
from __future__ import annotations

import csv
import json
import re
import sqlite3
from collections import Counter, defaultdict

import clubes_ac1
import edicoes as edicoes_fn
from edicoes import NAO_OFICIAIS, NOME_OFICIAL, NOME_PADRAO, PACOTE, PASTA_DADOS, RAIZ, RELATORIO, SLUG
from importar import (CAMPEOES_DIVIDIDOS, OBS_EDICAO, ORDEM, PODIO_SEM_JOGOS, SEM_VICE, VICES_MANUAIS, codigo_podio,
                      fonte_rsssf, nome,
                      pontos_vitoria)
from observacao import obs_pt
from rsssf_ac1 import rsssf


# artilheiro pela contagem dos gols numa edição sem o calendário do ogol: só quando outra fonte o confere (D-75):
# temporada -> fonte
CONTAGEM_CONFERIDA: dict[str, str] = {}
# artilheiro de uma fonte só ou de fontes que se desmentem (D-75; revisão de 23/12): temporada -> motivo; e o
# conferido em duas fontes, dado à mão: temporada -> [(jogador, clube, gols, fonte)]
ARTILHEIRO_FORA: dict[str, str] = {
    # BRAC1-008: a lista da RSSSF contra a do Campeões do Futebol (revista da federação); o Bola n@ Área não dá o ano
    "1989": "a lista da RSSSF (actops.htm) dá Ivo (Juventus), 4 gols; o Campeões do Futebol dá Nilson do Carmo e Carlos César, 4",
    "1990": "a lista da RSSSF (actops.htm) dá Gilmar (Juventus), 4 gols; o Campeões do Futebol dá Artur Duarte, 6",
    "2000": "a lista da RSSSF (actops.htm) dá Marcelo (Rio Branco), 6 gols; o Campeões do Futebol dá Ricardo Tavares, 8",
    "2002": "a lista da RSSSF (actops.htm) dá Tangará (Rio Branco), 7 gols; o Campeões do Futebol dá Palmiro, 8",
}
_DUAS = "Bola n@ Área e Campeões do Futebol (revista da federação)"
ARTILHEIRO_MANUAL: dict[str, list[tuple[str, str, int, str]]] = {
    "2010": [("Juliano César", "Rio Branco-AC", 14, f"{_DUAS}; a RSSSF (actops.htm) dá 12")],
    "2011": [(j, c, 11, f"{_DUAS}; a RSSSF (actops.htm) dá só Nílton Goiano, com 12")
             for j, c in (("Jô", "Juventus-AC"), ("Nílton Goiano", "Plácido de Castro"))],
    "2014": [("Gustavo", "Vasco da Gama-AC", 9, f"{_DUAS}; a RSSSF (actops.htm) dá 10")],
    "2017": [("Marcelo Brás", "Plácido de Castro", 11, f"{_DUAS}; a RSSSF (actops.htm) dá 10")],
    "2020": [("Ciel", "Atlético-AC", 10, "RSSSF (actops.htm) e Bola n@ Área; o Campeões do Futebol dá Ciel e Daniego, 9")],
    "2021": [("Digão", "Atlético-AC", 7, "RSSSF (actops.htm) e Bola n@ Área; o Campeões do Futebol dá Gabriel Moraes e "
              "Rodrigo Silva Lima, 7")],
}

def _ano_fim(ano, ps) -> int:
    """Ano do último jogo da edição, até o ano seguinte (o campeonato que termina em janeiro: Maranhense 1978, com
    jogos até maio de 1979; BRMA1-012); sem jogos com data, o ano da temporada."""
    a0 = int(str(ano)[:4])
    anos = [int(p.data[:4]) for p in ps if (p.data or "")[:4].isdigit()]
    return max([a for a in anos if a0 <= a <= a0 + 1] or [a0])


def _csv(arquivo: str, cabecalho: list[str], linhas: list[list]) -> None:
    PACOTE.mkdir(parents=True, exist_ok=True)
    with open(PACOTE / arquivo, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cabecalho)
        for l in linhas:
            w.writerow(["" if x is None else x for x in l])


def serie_b_por_ano() -> dict[int, set[str]]:
    """Clubes (nome de exibição do futebol.db) que jogaram a Série B em cada ano: marca o acesso da Copa do Brasil."""
    con = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    saida: dict[int, set[str]] = defaultdict(set)
    for ano, n in con.execute("""SELECT e.ano_inicio, c.nome FROM classificacao_final f JOIN edicao e USING (edicao_id)
                                 JOIN competicao k USING (competicao_id) JOIN clube c USING (clube_id) WHERE k.slug = 'bra-serie-b'"""):
        saida[int(ano)].add(n)
    con.close()
    return saida


def infobox(ano: int) -> dict:
    """Campos do infobox da Wikipédia em português: promovidos, rebaixados e artilheiros [(jogador, clube, gols)]."""
    f = PASTA_DADOS / "wikipedia" / f"pt_{ano}.txt"
    t = f.read_text(encoding="utf-8") if f.exists() else ""
    def campo(nome_campo):
        m = re.search(rf"^\s*\|{nome_campo}\s*=(.*?)(?=^\s*\|\w+\s*=)", t, re.M | re.S)
        return m.group(1) if m else ""
    times = lambda s: [x.strip() for x in re.findall(r"\{\{\s*[Ff]utebol\s+([^}|]+)\}\}", s)]
    art = []
    bloco = campo("artilheiro")
    gols = re.search(r"(\d+)\s*gols", bloco)
    for jog, clube in re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]\s*\(\{\{\s*[Ff]utebol\s+([^}|]+)\}\}\)", bloco):
        if gols:
            art.append((jog.strip(), clube.strip(), int(gols.group(1))))
    return {"promovidos": times(campo("promovidos")), "rebaixados": times(campo("rebaixados")), "artilheiros": art}


def tipo_fase(ps: list) -> tuple[str, int | None, str]:
    """(tipo, nº de grupos, formato da série) de uma fase, pelo desenho dos jogos."""
    pares = Counter(frozenset((p.mandante, p.visitante)) for p in ps)
    clubes = Counter(x for par in pares for x in par)
    if pares and all(n == 1 for n in clubes.values()):   # cada clube enfrenta um adversário só: mata-mata
        n = Counter(pares.values()).most_common(1)[0][0]
        return "mata_mata", None, {1: "jogo_unico", 2: "ida_volta", 3: "melhor_de_3"}.get(n, "ida_volta")
    grupos = {p.grupo for p in ps if p.grupo}
    return ("grupos" if len(grupos) >= 2 else "liga"), (len(grupos) or None), "pontos_corridos"


def gravar(edicoes: dict, log: list[str], rs_c: dict, wk_c: dict) -> None:
    ex = clubes_ac1.exibicao()
    serie_b = serie_b_por_ano()
    # ------------------------------------------------------------------ competicao.json
    PACOTE.mkdir(parents=True, exist_ok=True)
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": SLUG, "nome": "Campeonato Acreano", "nome_curto": "Acreano", "tipo": "estadual", "nivel": 1, "pais": "BRA",
        "regiao": "AC", "confederacao": "CONMEBOL",
        "observacao": "1ª divisão do Acre, de 1919 a 2026. 1919-1988: era amadora (1919 e 1920, o Campeonato "
                      "Riobranquense; a Liga Acriana de Esportes Terrestres até 1946 e a Federação Acriana de Desportos "
                      "depois); profissional desde 1989. Em 1962, duas edições: o último campeonato do Território e o "
                      "primeiro do Estado. Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram "
                      "só com campeão e vice.",
        "rotulo_painel": "Acreano", "menu_painel": "Acreano", "do_painel": "do Acreano", "o_painel": "o Acreano"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    # ------------------------------------------------------------------ partidas, gols, fases, edições
    linhas_p, linhas_g, linhas_f, linhas_e, linhas_cf, linhas_tp, linhas_conf, linhas_art = [], [], [], [], [], [], [], []
    linhas_rod: list[list] = []
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    usados: set[str] = set()
    artilheiros_rsssf = artilheiros()
    # rebaixados pela marca "Relegated", pela regra e pelos nomes escritos no texto da página, e o rebaixamento
    # cancelado (revisão de 23/12, item 2; coleta/comum/rebaixamento.py)
    import rebaixamento
    import rsssf_ac1
    from edicoes import ano_de as _ano_de, pagina_rsssf as _pagina
    _txt = lambda t: rsssf.texto(_ano_de(t), _pagina(t)) if rsssf_ac1.tem_pagina(t) else ""
    # 2018 e 2019: os últimos caem pela regra da página, embora joguem o ano seguinte (BRAC1-004, revisão de 23/12)
    rebaixamento.calcular(edicoes, _txt, rebaixados_rsssf, nome, log, mesmo_jogando=frozenset({"2018", "2019"}))
    for ano, e in edicoes.items():
        ps = e["partidas"]
        pref = "fn" if str(ano) in edicoes_fn.FUTEBOL_NACIONAL else "rsssf"   # D-60: nomes do Futebol Nacional
        for n, cid in e["mapa"].items():
            nomes_fonte[cid][f"{pref}:{n[0] if isinstance(n, tuple) else n}"].append(ano)
        for o in e["og"]:
            for lado in ("mandante", "visitante"):
                if o.get(f"{lado}_id"):
                    nomes_fonte[o[f"{lado}_id"]][f"ogol:{o[lado]}"].append(ano)
        # fases na ordem da competição
        por_fase = defaultdict(list)
        for p in ps:
            por_fase[p.fase].append(p)
        fases = sorted(por_fase, key=lambda f: (ORDEM.get(f, 0) if f != "Fase única" else 1, min(p.data or "9999" for p in por_fase[f])))
        desenho = []
        for i, f in enumerate(fases, 1):
            tipo, ng, serie = tipo_fase(por_fase[f])
            if tipo == "mata_mata":
                for p in por_fase[f]:
                    p.grupo = ""
            linhas_f.append([str(ano), i, f, tipo, ng, serie, ""])
            if tipo == "liga" and serie == "pontos_corridos":
                todos = {x for q in ps for x in (q.mandante, q.visitante)}
                linhas_rod += classificacao_rodada(str(ano), f, por_fase[f], e, ultima=(i == len(fases)), todos=todos)
            desenho.append({"grupos": f"{ng} grupos", "liga": "pontos corridos", "mata_mata": "mata-mata"}[tipo])
        ordem_jogo = sorted(ps, key=lambda p: (fases.index(p.fase), p.grupo, p.data or "9999", p.hora or "", p.linha))
        for k, p in enumerate(ordem_jogo, 1):
            pid = f"{ano}-{k:04d}"
            usados |= {p.mandante, p.visitante}
            linhas_p.append([pid, str(ano), p.fase, p.grupo, p.rodada, p.data, p.hora, nome(p.mandante), nome(p.visitante), p.gm, p.gv,
                             p.pen_m, p.pen_v, normalizar_especial(p.especial), p.estadio, p.cidade, p.publico, fonte_curta(p.fonte),
                             p.fonte_id, p.gols_texto.strip() if p.gols_texto and not p.gols else "", obs_pt(p.obs.strip("; "))])
            for g in p.gols:
                linhas_g.append([pid, nome(p.mandante if g["lado"] == "mandante" else p.visitante), g["jogador"], g["minuto"],
                                 g["acrescimo"], g["tipo"], g["fonte"]])
        # classificação final
        final = e["final"]
        campeao = e["campeao"]
        rebaixados = rebaixados_rsssf(e)   # marcas "Relegated" das tabelas da RSSSF
        ib = infobox(ano)
        subiram: set = set()   # 1ª divisão: acesso é de quem vem da A2 (fica para o pacote bra-sp-2)
        # co-campeões (D-07) também "campeao"; "vice" só para o vice (o 1º depois do campeão e dos co-campeões na
        # classificacao do importar, que já põe o de VICES_MANUAIS ali), não para quem está em 2º (BRASC1-001, BRACE1-007)
        divididos = set(CAMPEOES_DIVIDIDOS.get(str(ano), []))
        vice_id = next((f["clube"] for f in final if f["clube"] != campeao and nome(f["clube"]) not in divididos), None)
        manual = VICES_MANUAIS.get(str(ano))
        if manual:   # o vice dado à mão (a classificacao do importar já o pôs ali); fora dos jogos, ninguém
            vice_id = next((f["clube"] for f in final if nome(f["clube"]) == manual[0]), None)
        if not campeao or str(ano) in SEM_VICE:
            vice_id = None
        if str(ano) in CAMPEOES_DIVIDIDOS and not manual:   # título dividido: ninguém "vice" (D-07; RC5-005/006, BRSE1-003)
            vice_id = None
        for f in final:
            c = f["clube"]
            sit = ("campeao" if c == campeao or (campeao and nome(c) in divididos) else "acesso" if nome(c) in subiram
                   else "rebaixado" if c in rebaixados else "")
            if c == vice_id and sit == "":
                sit = "vice"
            linhas_cf.append([str(ano), f["pos"], nome(c), f["j"], f["v"], f["e"], f["d"], f["gp"], f["gc"], f["pts"], f["ajuste"] or 0, sit,
                              f["fonte"], (("bônus de %d ponto%s" if f["ajuste"] > 0 else "desconto de %d ponto%s") % (abs(f["ajuste"]), "s" if abs(f["ajuste"]) > 1 else "")
                                           + " (tabela ou nota da página)") if f["ajuste"] else ""])
        # tabelas publicadas
        for tb, linhas, nome_id in e["tabs"]:
            for r in tb.linhas:
                c = nome_id.get(r["nome"], "")
                linhas_tp.append([str(ano), tb.fase, tb.grupo, r["pos"], r["nome"], nome(c) if c else "", r["j"], r["v"], r["e"], r["d"],
                                  r["gp"], r["gc"], r["pts"], fonte_rsssf(ano)])
        # artilheiros
        lista = artilheiros_rsssf.get(ano)
        if str(ano) in ARTILHEIRO_FORA:
            nota = f"sem artilheiro: {ARTILHEIRO_FORA[str(ano)]} (D-75)"
            if nota not in OBS_EDICAO.get(str(ano), []):
                OBS_EDICAO.setdefault(str(ano), []).append(nota)
        elif str(ano) in ARTILHEIRO_MANUAL:
            for jog, clube_art, n, fonte_art in ARTILHEIRO_MANUAL[str(ano)]:
                linhas_art.append([str(ano), jog, clube_art, n, fonte_art])
        elif lista:
            for jog, clube_txt, n in lista:
                linhas_art.append([str(ano), jog, casar_clube_texto(clube_txt, ps, e["mapa"]), n, "RSSSF (actops.htm)"])
        elif ib["artilheiros"]:
            for jog, clube_txt, n in ib["artilheiros"]:
                linhas_art.append([str(ano), jog, casar_clube_texto(clube_txt, ps, e["mapa"]), n, "Wikipédia (infobox da edição)"])
        else:
            # (o autor desconhecido, "?", não conta; e a contagem só vale com o calendário inteiro do ogol, a 2ª fonte dos
            # jogos, ou com outra fonte que a confere: D-75; revisão de 23/12, item 9: RR 1970 e 1977, com só a final na
            # página, davam artilheiros de 1 gol)
            cont = Counter((g["jogador"], p.mandante if g["lado"] == "mandante" else p.visitante) for p in ps for g in p.gols
                           if g["tipo"] != "contra" and g["jogador"])
            total = sum((p.gm or 0) + (p.gv or 0) for p in ps)
            if cont and sum(len(p.gols) for p in ps) >= 0.95 * total and (bool(e["og"]) or str(ano) in CONTAGEM_CONFERIDA):
                topo = max(cont.values())
                for (jog, c), n in cont.items():
                    if n == topo:
                        linhas_art.append([str(ano), jog, nome(c), n, "contagem dos gols com autor"])
        # artilheiro diferente no Futebol Nacional: fica a RSSSF, que a lista da Wikipédia confirma (BRABA1-005)
        NOTA_ARTILHEIRO: dict[str, str] = {}
        for r in linhas_art:
            if r[0] == str(ano) and str(ano) in NOTA_ARTILHEIRO and NOTA_ARTILHEIRO[str(ano)] not in r[4]:
                r[4] += "; " + NOTA_ARTILHEIRO[str(ano)]
        # edição
        num_clubes = len({x for p in ps for x in (p.mandante, p.visitante)})
        vice = next((nome(f["clube"]) for f in final if f["pos"] == 2), "") if campeao else ""
        if str(ano) in CAMPEOES_DIVIDIDOS:   # título dividido: sem vice (D-07; RC5-005/006 no RJ e no MG, BRSE1-003 no SE 1982)
            vice = ""
        if str(ano) in VICES_MANUAIS:
            vice = VICES_MANUAIS[str(ano)][0]
        if str(ano) in SEM_VICE:
            vice = ""
        fontes = " + ".join(x for x, ok in (("Futebol Nacional" if pref == "fn" else "RSSSF Brasil", bool(e["rs"])), ("ogol", bool(e["og"])),
                                               ("ESPN", any("espn:" in p.fonte_id for p in ps)), ("Wikipédia", bool(e.get("ajustes_wiki")))) if ok)
        obs = list(OBS_EDICAO.get(str(ano), []))
        if str(ano) in NAO_OFICIAIS:   # edição não oficial (D-178, como a D-10): o aviso na observação
            obs.insert(0, f"edição não oficial, sem título: {NAO_OFICIAIS[str(ano)]}")
        nome_campeao = nome(campeao) if campeao else ""
        if not ps and str(ano) in PODIO_SEM_JOGOS:   # edição sem jogos em nenhuma fonte: campeão e vice das listas
            cods = [codigo_podio(c) for c in PODIO_SEM_JOGOS[str(ano)] if c]
            for c, bruto in zip(cods, PODIO_SEM_JOGOS[str(ano)]):   # o clube do pódio entra no clubes.csv mesmo sem jogo
                usados.add(c)                                         # (o Orion de 1930)
                if bruto.startswith("rs:") and not any(not k.startswith("rsssf:" + bruto[3:] + "|") for k in nomes_fonte[c]):
                    nomes_fonte[c][f"rsssf:{bruto[3:]}"].append(ano)
            nome_campeao, vice = nome(cods[0]), (nome(cods[1]) if len(cods) > 1 else "")
            if vice in CAMPEOES_DIVIDIDOS.get(str(ano), []):   # o co-campeão não é vice (D-07; RN 1926: o ABC
                vice = ""                                     # era co-campeão e vice; BA 1938 fica com o Galícia)
            fontes, num_clubes = "RSSSF Brasil (lista de campeões) + Wikipédia + Futebol Nacional (resumo da competição)", ""
            obs.insert(0, "edição sem jogos em nenhuma fonte; campeão pelas três listas (RSSSF, Wikipédia e Futebol Nacional); "
                          + ("vice pela Wikipédia e pelo Futebol Nacional" if vice else "vice indefinido (a Wikipédia e o "
                                                                                      "Futebol Nacional não o dão)"))
        # título dividido (D-07): o outro campeão na coluna co_campeao (formato do agente 1, 23/11); depois do pódio das
        # edições sem jogos (1938)
        co_campeao = " / ".join(n for n in CAMPEOES_DIVIDIDOS.get(str(ano), []) if n != nome_campeao)
        linhas_e.append([str(ano), int(str(ano)[:4]), _ano_fim(ano, ps), NOME_OFICIAL.get(ano, NOME_PADRAO), num_clubes, pontos_vitoria(ano),
                         formato(desenho) if ps else "", nome_campeao, vice, co_campeao, fontes, "; ".join(obs),
                         "não" if str(ano) in NAO_OFICIAIS else ""])
        ng = sum((p.gm or 0) + (p.gv or 0) for p in ps)
        conf = e["conf"]
        linhas_conf.append([str(ano), len(ps), len(e["og"]) or "", conf["ok"], conf["dif"], ng, sum(len(p.gols) for p in ps),
                            obs_conferencia(ano, e, rs_c, wk_c)])
    # ------------------------------------------------------------------ clubes
    # uma linha por nome de exibição (o "Novorizontino" do banco junta dois códigos do ogol; veja docs/coleta/pedidos.md)
    por_nome: dict[str, list[str]] = defaultdict(list)
    for cid in usados:
        por_nome[nome(cid)].append(cid)
    linhas_c = []
    for n in sorted(por_nome):
        cids = sorted(por_nome[n], key=lambda c: min(a for anos in nomes_fonte[c].values() for a in anos))
        c = clubes_ac1.exibicao().get(cids[-1], {})   # de novo: o pódio das edições sem jogos pode ter criado clube
        juntos: dict[str, list[int]] = defaultdict(list)
        for cid in cids:
            for nf, anos in nomes_fonte[cid].items():
                juntos[nf] += anos
        partes = []
        for nf, anos in sorted(juntos.items()):
            a = sorted(set(anos))
            partes.append(f"{nf}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        linhas_c.append([n, c.get("uf"), c.get("cidade"), "BRA", "|".join(partes)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], linhas_c)
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao", "vice",
                         "co_campeao", "fontes", "observacao", "oficial"], linhas_e)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], linhas_f)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico",
                          "fonte", "fonte_id", "gols_texto", "observacao"], linhas_p)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], linhas_g)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    # "vice" na classificação só para o vice de edicoes.csv: no título dividido sem vice, o 3º não leva (D-07; RC5-005 e
    # RC5-006: o Paysandu do Carioca de 1907 e o Democrata do Mineiro de 1956)
    vice_ed = {r[0]: r[8] for r in linhas_e}
    for r in linhas_cf:
        if r[11] == "vice" and r[2] != vice_ed.get(r[0]):
            r[11] = ""
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra",
                                     "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], linhas_cf)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates", "derrotas",
                                    "gols_pro", "gols_contra", "pontos", "fonte"], linhas_tp)
    # artilheiro de edição sem jogos ("Zezé (Orion)", 1930): o clube do pacote com o mesmo nome sem a UF
    nomes_cl = {r[0] for r in linhas_c}
    # clube do artilheiro escrito de outro jeito na lista: (temporada, texto) -> nome de exibição
    ARTILHEIRO_CLUBE: dict[tuple[str, str], str] = {}
    for r in linhas_art:
        r[2] = ARTILHEIRO_CLUBE.get((r[0], r[2]), r[2])
        if r[2] not in nomes_cl:
            cands = [n for n in nomes_cl if clubes_ac1.separar_uf(n)[0] == r[2]]
            if len(cands) == 1:
                r[2] = cands[0]
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], linhas_art)
    _csv("classificacao_rodada.csv", ["temporada", "fase", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates", "derrotas",
                                      "gols_pro", "gols_contra", "zona"], linhas_rod)
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols", "gols_com_autor",
                             "observacao"], linhas_conf)
    import registro   # cadastro comum de clubes (o mesmo nome em todos os pacotes)
    ex = clubes_ac1.exibicao()
    registro.acrescentar({cid: ex[cid] for cid in usados if cid in ex}, SLUG)
    relatorio(edicoes, log, rs_c, wk_c)


def classificacao_rodada(temporada: str, fase: str, ps: list, e: dict, ultima: bool, todos: set) -> list[list]:
    """Pontos corridos: a classificação de uma fase depois de cada rodada (pontos, vitórias, saldo, gols pró), com a fase
    numa coluna própria (pedido do agente 1: em 1979, 1996 e 1997 há mais de uma fase de pontos corridos). Só sai quando
    todos os jogos da fase têm a rodada e nenhum clube joga duas vezes na mesma rodada (rodada do ogol fora de ordem nos
    anos antigos). Zona: "titulo" para o 1º só na última fase; "rebaixamento" para as últimas posições, tantas quantos
    foram os rebaixados, só na fase que reúne todos os clubes da edição; "meio" para o resto."""
    if not ps or any(not p.rodada or p.gm is None for p in ps):
        return []
    por_rodada = Counter((p.rodada, x) for p in ps for x in (p.mandante, p.visitante))
    if any(n > 1 for n in por_rodada.values()):
        return []
    pv = pontos_vitoria(temporada)
    clubes = sorted({x for p in ps for x in (p.mandante, p.visitante)})
    caidos = len(rebaixados_rsssf(e) & set(clubes)) if set(clubes) >= todos else 0
    saida = []
    for r in range(1, max(p.rodada for p in ps) + 1):
        camp = {c: [0] * 6 for c in clubes}
        for p in ps:
            if p.rodada <= r:
                for eu, a, b in ((p.mandante, p.gm, p.gv), (p.visitante, p.gv, p.gm)):
                    x = camp[eu]
                    x[0] += 1; x[4] += a; x[5] += b
                    x[1 if a > b else 2 if a == b else 3] += 1
        pts = {c: pv * x[1] + x[2] for c, x in camp.items()}
        ordem = sorted(clubes, key=lambda c: (-pts[c], -camp[c][1], -(camp[c][4] - camp[c][5]), -camp[c][4], nome(c)))
        for pos, c in enumerate(ordem, 1):
            zona = "titulo" if pos == 1 and ultima else "rebaixamento" if caidos and pos > len(ordem) - caidos else "meio"
            saida.append([temporada, fase, r, nome(c), pos, pts[c], *camp[c], zona])
    return saida


def normalizar_especial(e: str) -> str:
    e = (e or "").lower()
    if e == "emp":   # empate de placar desconhecido (revisão de 23/12, item 1; "emp" como na África, RC5-084)
        return "emp"
    return "awd" if e in ("awd", "dns") or e.startswith("w") or "wo" in e else "n/p" if e in ("n/p", "canc") else "abd" if e == "abd" else ""


def fonte_curta(f: str) -> str:
    return "RSSSF Brasil" if "rsssf" in (f or "") else "Futebol Nacional" if "futebolnacional" in (f or "") else f


def formato(desenho: list[str]) -> str:
    saida = []
    for d in desenho:
        if not saida or saida[-1] != d:
            saida.append(d)
    if all(d == "mata-mata" for d in saida):
        return "mata-mata"
    return " + ".join(saida)


def rebaixados_rsssf(e: dict) -> set[str]:
    if "_rebaixados" in e:   # marcas, regra e nomes do texto da página (rebaixamento.calcular)
        return e["_rebaixados"]
    saida = set()
    for tb, linhas, nome_id in e["tabs"]:
        for r in tb.linhas:
            if re.search(r"relegated|rebaixad", r.get("obs", ""), re.I):   # não "Relegation Stage" (BRACE1-002)
                if r["nome"] in nome_id:
                    saida.add(nome_id[r["nome"]])
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int]]]:
    """actops.htm: temporada -> [(jogador, clube como está na página, gols)]. Linhas "1920    Humberto Ribeiro (Fortaleza)
    11"; o empate vem nas linhas de baixo, recuadas, e só a última traz os gols. Sem gols (1914-1919): fica de fora."""
    t = rsssf.texto(0, "actops.htm")
    saida: dict[str, list] = {}
    ano, pendentes = None, []
    for l in t.splitlines():
        m = re.match(r"^\s?(\d{4})\s*[–-]?\s+(\S.*)$", l)
        if m:
            ano, resto, pendentes = m.group(1), m.group(2), []
        elif ano and re.match(r"^(\s{4,}|\t)\S", l):
            resto = l.strip()
        else:
            continue
        mj = re.match(r"^(.+?)\s*\(([^)]+)\)\s*(\d+)?\s*$", resto)
        if not mj:
            pendentes = []
            continue
        pendentes.append((mj.group(1).strip(), mj.group(2).strip()))
        if mj.group(3):
            for j, c in pendentes:   # a lista aparece duas vezes no texto da página
                if (j, c, int(mj.group(3))) not in saida.get(ano, []):
                    saida.setdefault(ano, []).append((j, c, int(mj.group(3))))
            pendentes = []
    return saida


def casar_clube_texto(txt: str, ps: list, mapa: dict | None = None) -> str:
    """Clube da edição escrito como a fonte escreve ("Santo Amaro/PE", "Etti Jundiaí/SP") -> nome de exibição.
    Compara com o nome de exibição, os nomes do ogol (calendário e ficha) e os nomes da RSSSF ligados ao clube."""
    from importar import _sim
    ids = {x for p in ps for x in (p.mandante, p.visitante)}
    fs = clubes_ac1.fichas()
    outros: dict[str, set] = {i: set() for i in ids}
    for n, i in (mapa or {}).items():
        if i in outros:
            outros[i].add(n[0] if isinstance(n, tuple) else n)
    base, uf = clubes_ac1.separar_uf(txt.replace("/", "-"))
    def nota(i):
        nomes = {nome(i), *fs.get(i, {}).get("nomes_ogol", []), fs.get(i, {}).get("nome_completo") or "", *outros[i]}
        s = max(_sim(base, x) for x in nomes if x)
        return s + (0.2 if uf and clubes_ac1.exibicao().get(i, {}).get("uf") == uf else 0)
    cands = sorted(((nota(i), i) for i in ids), reverse=True)
    return nome(cands[0][1]) if cands and cands[0][0] >= 0.8 else txt


def obs_conferencia(ano: int, e: dict, rs_c: dict, wk_c: dict) -> str:
    partes = []
    c = nome(e["campeao"]) if e["campeao"] else "?"
    partes.append(f"campeão {c} (RSSSF: {rs_c.get(ano, '-')}; Wikipédia: {wk_c.get(ano, '-')})")
    if e["conf"]["dif"]:
        partes.append("divergências explicadas no relatório")
    return "; ".join(partes)


def relatorio(edicoes: dict, log: list[str], rs_c: dict, wk_c: dict) -> None:
    from explicacoes import EXPLICACOES, FIM, INTRO
    linhas = ["# Campeonato Acreano (1ª divisão) — coleta de dados", "", *INTRO, "",
              "| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |",
              "|---|---|---|---|---|---|---|---|---|"]
    for ano, e in edicoes.items():
        ps = e["partidas"]
        ng = sum((p.gm or 0) + (p.gv or 0) for p in ps)
        f = e["final"]
        fontes = "RSSSF" if e["rs"] else ""
        fontes += (" + ogol" if e["og"] else "") + (" + ESPN" if any("espn:" in p.fonte_id for p in ps) else "")
        linhas.append(f"| {ano} | {fontes.strip(' +')} | {len(f)} | {len(ps)} ({len(e['og'])}) | {ng} | {sum(len(p.gols) for p in ps)} | "
                      f"{e['conf']['ok']} / {e['conf']['dif']} | {nome(e['campeao']) if e['campeao'] else '?'} | {f[0]['fonte'] if f else '-'} |")
    linhas += ["", "## Conferência e correções, ano a ano", ""]
    por_ano = defaultdict(list)
    for l in log:
        m = re.match(r"^(\d{4}(?: [A-Z][A-Za-z]*)?): ", l)   # "1962 Territorial"
        por_ano[m.group(1) if m else l[:4]].append(l[len(m.group(0)) if m else 6:])
    for ano, e in edicoes.items():
        linhas.append(f"### {ano}")
        linhas.append("")
        for x in EXPLICACOES.get(str(ano), []):
            linhas.append(f"- {x}")
        for l in e["conf"]["linhas"]:
            linhas.append(f"- tabela publicada x jogos — {l}")
        for l in por_ano.get(ano, []):
            linhas.append(f"- {l}")
        if not (EXPLICACOES.get(str(ano)) or e["conf"]["linhas"] or por_ano.get(ano)):
            linhas.append("- sem ocorrências")
        linhas.append("")
    linhas += FIM
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(linhas) + "\n", encoding="utf-8")
