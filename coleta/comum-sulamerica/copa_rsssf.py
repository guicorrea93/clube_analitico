"""Importador comum das copas nacionais da América do Sul (decisão do Guilherme, 24/11/2026: as sete copas, contagem da
Wikipédia, das menores às maiores; pesquisa em copas-nacionais.md). Cada copa (coleta/<pais>-copa/) só configura:

- as edições (EdicaoCopa: página da RSSSF e trecho, nomes de fase, títulos de região/grupo);
- os clubes (função clube(nome, ano) -> nome de exibição, e CLUBES com a cidade), em geral os da liga do país mais os
  amadores e do interior que só jogam a copa;
- o separador de autores dos gols (o autores.py da liga do país).

Daqui sai o pacote no formato das ligas (data/coleta/<slug>/pacote/): competicao.json, edicoes, fases, partidas, gols,
cartoes (vazio: a RSSSF não traz), classificacao_final, clubes, artilheiros, conferencia e tabelas_publicadas (as das fases
de grupos, quando há).

Regras (as mesmas da Copa do Brasil, coleta/bra-copa-do-brasil):
- fase de mata-mata: jogo único ou ida e volta (pelo par de clubes); fase com tabela ou grupo: grupos/liga;
- W.O. ("X awd Y [awarded 3-0, Y forfeited]"): resultado "wo", placar dado, observação com quem não compareceu;
- pênaltis ("[4-2 pen]") nos campos de pênaltis; o jogo fica empatado;
- campeão: vencedor da final (placar agregado, depois pênaltis); conferido com a lista da Wikipédia;
- classificação: calculada (fase alcançada, pontos, vitórias, saldo, gols pró), campeão em 1º e vice em 2º.
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

import ordem_final
import rsssf_sul

RAIZ = Path(__file__).resolve().parent.parent.parent

COLUNAS_PARTIDAS = ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                    "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                    "publico", "fonte", "fonte_id", "gols_texto", "observacao"]


@dataclass
class EdicaoCopa:
    temporada: str                       # "2024"
    ano_inicio: int
    ano_fim: int
    nome_oficial: str
    trechos: list[tuple[str, int, int | None]]   # (página da RSSSF sem .html, linha inicial, linha final ou None)
    regioes: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, grupo): "Regional Norte" -> "Norte"
    fim_regiao: str = r"^NUNCA$"         # título que encerra as regiões (volta ao grupo vazio)
    obs: str = ""
    fase_padrao: str = ""                # fase dos jogos sem título de fase (vazio: a 1ª da lista da copa)
    pontos: bool = False                 # edição de pontos corridos (Copa Ecuador 1970): campeão e vice pela classificação
    datas: bool = True                   # False: a página só dá o mês ("Jan 1970"), a data lida não vale
    fases: list | None = None            # (regex, fase) desta edição, quando os títulos mudam de sentido (Copa Colombia: "Round 1")
    extras: object = None                # função() -> [Jogo] de outra fonte (Wikipédia), com texto "wiki-..."; somam-se à RSSSF
    trocas: list = field(default_factory=list)   # (regex, troca ou função) só desta edição, depois das da copa
    grupos_clubes: dict = field(default_factory=dict)   # {fase: {clube: grupo}} quando os jogos vêm sem o título do grupo
    # (Copa Chile 1991-1995: só traços entre os grupos; o grupo sai das tabelas finais da página)
    campeao_fonte: str = ""              # campeão quando os jogos não o decidem: final empatada sem o placar dos pênaltis
    # ("(Colo Colo on pen)", Copa Chile 1958), edição sem final ou sem jogos (Copa Venezuela); nome da fonte, passa pelo clube()
    vice_fonte: str = ""                 # vice nesses casos (sem ele, o outro finalista)
    fonte_titulo: str = ""               # edição sem jogo: de onde vem o título ("Wikipédia (es)"); vale para a fonte da
    # edição, da classificação e da conferência (sem ele, como antes: "RSSSF")
    final_desempate: bool = False        # final com jogos de desempate ("Replay", Copa Venezuela 1966 e 1968): decide o
    # último jogo, não o placar somado
    campeao_tabela: bool = False         # a última fase é de pontos (quadrangular final, Copa Chile 1982): campeão e vice
    # pela classificação, sem tornar as outras fases de pontos (o que `pontos` faz)
    anos_leitura: tuple[int, int] | None = None   # (ano_ini, ano_fim) para datar os jogos, quando diferem da edição
    datas_wiki: str = ""                 # título da página da Wikipédia es da edição: data dos jogos que a RSSSF e a ESPN
    # deixam sem data, pelo mesmo mandante, visitante e placar (datas_wiki_copas; CHICOPA-002, VENCOPA-001)
    ordem_fases: list = field(default_factory=list)   # fases desta edição na ordem em que foram jogadas, quando diferem da
    # ordem de importância da copa (Copa Chile 2012/13: a 1ª fase, em junho, antes da fase de grupos; CHICOPA-005)
    # (Copa Argentina 2019/20: começa em fev/2020 e vira para 2021 pelo "Dec -> Jan"; com ano_fim 2021 o fev iria para 2021)
    corrige: list = field(default_factory=list)   # correções de um jogo sem trocar a linha da página (parte 3a do parecer
    # de 23/12/2026): {"jogo": regex sobre a linha original da página (casa um jogo só da edição), "pagina": opcional, e o
    # que muda: "data" (AAAA-MM-DD), "nota" (texto que fica no lugar da nota da página, ou (regex, troca) sobre ela),
    # "pen" ((pênaltis do mandante, do visitante), como a página escreve o jogo), "obs" (texto da observação do jogo, com a
    # fonte da correção)}
    autores_fonte: object = None         # função() -> [{"m", "v", "gm", "gv", "gols", "fonte"}]: os autores dos gols de uma
    # 2ª fonte (PERCL-002), no formato da RSSSF ("Fulano 12, Beltrano 30; Sicrano 80"), para os jogos que a RSSSF traz sem
    # autor: casa pelo mandante, visitante e placar (um jogo só) e só fica se o separador fecha com o placar


@dataclass
class Copa:
    slug: str
    competicao: dict                     # competicao.json
    edicoes: list[EdicaoCopa]
    fases: list[tuple[str, str]]         # (regex do título, nome da fase), na ordem de importância crescente
    linhas: object                       # função(pagina) -> tuple[str, ...] (o linhas() do ler_rsssf da liga)
    clube: object                        # função(nome, ano) -> nome de exibição ou None
    clubes: dict[str, tuple[str, str]]   # nome de exibição -> (cidade, região)
    autores: object                      # módulo autores da liga (eh_autores, separar, publico)
    campeoes_wiki: dict[str, str]        # temporada -> campeão pela Wikipédia (conferência)
    fonte_pagina: str = "https://www.rsssf.org/tablesu/{pagina}.html"
    ignorar: list[str] = field(default_factory=list)   # regex de linhas que não são jogo
    fases_pontos: list[str] = field(default_factory=list)   # fases sempre de pontos, mesmo sem tabela legível na página
    trocas: list[tuple[str, str]] = field(default_factory=list)   # (regex, troca) nas linhas antes de ler: "[Mar 18 We]" -> "[Mar 18]"
    espn: object = None                  # função(edição) -> jogos da ESPN (espn.resumir) da edição: data, hora, estádio,
    # cidade e público dos jogos que casam (mesmos clubes, mando e placar; com data na fonte, até 1 dia de diferença)
    fuso: object = None                  # função(datetime UTC) -> datetime local (horário do país)
    espn_corrige: bool = False           # True: nos jogos ligados, o mando e a data da ESPN valem mais que os da fonte
    # (Copa Chile e Colômbia, onde o estádio da ESPN confirma; não na Argentina, com muitos jogos em campo neutro)
    artilheiros_fontes: dict = field(default_factory=dict)   # temporada -> artilheiro pelas fontes (D-75, 16/12/2026:
    # artilheiro só onde duas fontes se conferem; sem isso, nenhum). Um jeito só para os dois casos (parte 3a do parecer de
    # 23/12/2026; antes artilheiros_2a_fonte e, na per-copa-bicentenario, ARTILHEIROS_FONTES depois do importador):
    # - texto: a 2ª fonte que confere a contagem dos gols com autor (com 95% dos gols com autor);
    # - lista [(jogador, clube, gols, fonte)]: o artilheiro que as fontes dão (a contagem não vale ou não fecha)
    linhas_nao_lidas: dict = field(default_factory=dict)   # linha da página com placar que o leitor não lê -> motivo
    # (revisão de 23/12/2026, item 7: o importador para em toda linha com placar não lida que não está aqui)


_FIM_ESPN = ("STATUS_FULL_TIME", "STATUS_FINAL", "STATUS_FINAL_AET", "STATUS_FINAL_PEN")


def espn_arquivos(slug: str, liga: str):
    """Para Copa.espn: os jogos da ESPN dos anos da edição, de data/coleta/<slug>/espn/<liga>_<ano>.json
    (coleta/comum-sulamerica/baixar_espn_copa.py)."""
    lidos: dict[int, list[dict]] = {}

    def jogos(ed: EdicaoCopa) -> list[dict]:
        a0, a1 = ed.anos_leitura or (ed.ano_inicio, ed.ano_fim)
        out = []
        for a in range(min(a0, ed.ano_inicio), max(a1, ed.ano_fim) + 1):
            if a not in lidos:
                p = RAIZ / "data" / "coleta" / slug / "espn" / f"{liga}_{a}.json"
                lidos[a] = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
            out += lidos[a]
        return out
    return jogos


def _d(x: rsssf_sul.Jogo) -> str | None:
    """Data do jogo para casar com a ESPN e ordenar: a da fonte ou, no jogo sem data pela D-228, o 1º dia do intervalo
    (como antes da D-228: a ligação com a ESPN e a ordem dos jogos, e com ela os ids, não mudam)."""
    return x.data or x.data_aprox


def _casar_espn(copa: Copa, ed: EdicaoCopa, jogos: list[dict], sem_nome_espn: Counter, pontos: set[str],
                placar_dif: list[str] | None = None) -> int:
    """Liga cada jogo a um jogo da ESPN (j["espn"] = (data local, hora, estádio, cidade, público, id)); cada jogo da ESPN
    serve a um só e só casa com um único candidato. 1ª passada: mesmos clubes, mando e placar (com data na fonte, até 1
    dia de diferença). 2ª passada, só com data na fonte: mando invertido (campo neutro) ou um só clube reconhecido pela
    ESPN (nome que as regras não pegam), sempre com o placar e a data até 1 dia."""
    es = []
    todos = copa.espn(ed)
    # a ESPN diz de que temporada é cada jogo; os anos da edição podem trazer duas (Copa Chile 2013/14 e 2014/15 em 2014;
    # a Copa Argentina "2015/16" é a temporada 2016 da ESPN): fica a que tem mais jogos iguais aos da fonte, com ao menos
    # 10% dos jogos da edição (mínimo 3); sem isso, nenhuma (a 2013/14 do Chile só acha jogos da temporada seguinte)
    temporadas = {g.get("temporada") for g in todos}
    if todos:
        chaves = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)

        def iguais(t) -> int:
            return sum(1 for g in todos if g.get("temporada") == t and g["gols_mandante"] not in (None, "") and chaves[(
                copa.clube(g["mandante"], ed.ano_inicio), copa.clube(g["visitante"], ed.ano_inicio),
                int(g["gols_mandante"]), int(g["gols_visitante"]))])
        conta = {t: iguais(t) for t in temporadas}
        melhor = max(conta, key=conta.get)
        todos = [g for g in todos if g.get("temporada") == melhor] if conta[melhor] >= max(3, 0.1 * len(jogos)) else []
    # com datas na fonte, só os jogos da ESPN no período da edição (30 dias de folga): o mesmo ano pode ter duas edições
    # (só com datas em 80% dos jogos: com poucas, as da final, o período cortaria o resto)
    datas = sorted(date.fromisoformat(_d(j["x"])) for j in jogos if _d(j["x"]))
    if len(datas) < 0.8 * len(jogos):
        datas = []
    for g in todos:
        dia = date.fromisoformat(g["data_hora"][:10])
        if datas and not (datas[0] - timedelta(days=30) <= dia <= datas[-1] + timedelta(days=30)):
            continue
        if g["situacao"] not in _FIM_ESPN or g["gols_mandante"] in (None, ""):
            continue
        m, v = copa.clube(g["mandante"], ed.ano_inicio), copa.clube(g["visitante"], ed.ano_inicio)
        for nome, c in ((g["mandante"], m), (g["visitante"], v)):
            if not c:
                sem_nome_espn[nome] += 1
        loc = copa.fuso(datetime.fromisoformat(g["data_hora"].replace("Z", "+00:00")))
        hora = loc.strftime("%H:%M") if g["data_hora"][11:16] != "00:00" else None   # 00:00 UTC = hora desconhecida
        estadio = g.get("estadio") if g.get("estadio") not in ("Sin confirmar", "A confirmar", "TBD") else None
        es.append({"m": m, "v": v, "gm": int(g["gols_mandante"]), "gv": int(g["gols_visitante"]), "dia": loc.date(),
                   "info": (loc.date(), hora, estadio or None, g.get("cidade") or None, g.get("publico") or None, g["id"])})

    def bate(g: dict, j: dict, passo: int) -> bool:
        if passo == 1:
            return (g["m"], g["v"], g["gm"], g["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
        if passo == 3:   # os dois clubes reconhecidos, os gols de cada um iguais; mando invertido só no mata-mata (num
            # turno e returno, o jogo da volta com o placar espelhado pegaria o lugar do da ida)
            return ((g["m"], g["v"], g["gm"], g["gv"]) == (j["m"], j["v"], j["gm"], j["gv"]) or j["fase"] not in pontos and
                    (g["v"], g["m"], g["gv"], g["gm"]) == (j["m"], j["v"], j["gm"], j["gv"]))
        return any(a in (None, j["m"]) and b in (None, j["v"]) and (a or b) and (ga, gb) == (j["gm"], j["gv"])
                   for a, b, ga, gb in ((g["m"], g["v"], g["gm"], g["gv"]), (g["v"], g["m"], g["gv"], g["gm"])))

    # 3ª passada: mesmo par de clubes e mesmos gols de cada um, com a data da fonte até 15 dias (a fonte dá a data do
    # começo da rodada) ou sem data (ida e volta com o mando trocado na fonte: Copa Chile 2016-2018)
    usados, n = set(), 0
    for passo, folga in ((1, 1), (2, 1), (3, 15)):
        for j in jogos:
            if j.get("espn") or j["gm"] is None or j["esp"] or (passo == 2 and not _d(j["x"])):
                continue
            d = date.fromisoformat(_d(j["x"])) if _d(j["x"]) else None
            cs = [g for g in es if g["info"][5] not in usados and (d is None or abs((g["dia"] - d).days) <= folga) and bate(g, j, passo)]
            if len(cs) == 1:
                j["espn"] = cs[0]["info"]
                j["espn_invertido"] = cs[0]["m"] is not None and cs[0]["m"] != j["m"] or cs[0]["v"] is not None and cs[0]["v"] != j["v"]
                usados.add(cs[0]["info"][5])
                n += 1
    # ARGCOPA-003 (04/12/2026): jogo que não casou e tem, na ESPN, o mesmo par de clubes a até 1 dia com outro placar: vai
    # para o relatório (a 3ª fonte decide; parte é ruído da ESPN, pênaltis somados ao placar)
    if placar_dif is not None:
        for j in jogos:
            if j.get("espn") or j["gm"] is None or j["esp"] or not _d(j["x"]):
                continue
            d = date.fromisoformat(_d(j["x"]))
            for g in es:
                if g["info"][5] in usados or {g["m"], g["v"]} != {j["m"], j["v"]} or abs((g["dia"] - d).days) > 1:
                    continue
                placar_dif.append(f"{ed.temporada} {_d(j['x'])} {j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['x'].texto}); "
                                  f"ESPN {g['m']} {g['gm']}-{g['gv']} {g['v']} ({g['info'][5]})")
    return n


def _sem_acento(t: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")


def _wo(x: rsssf_sul.Jogo) -> tuple[int | None, int | None, str] | None:
    """W.O. "[awarded 3-0, Peñarol forfeited]": (gols do mandante, do visitante, observação). O placar dado é o que o leitor
    comum achou (gm_of: "awarded 3-0", "awd [0-3]", "not played, awarded": ARGCL-002, 24/12/2026) ou o da nota."""
    if x.especial not in ("awd", "wo"):
        return None
    m = re.search(r"award(?:ed)?\s+(\d{1,2})\s*-\s*(\d{1,2})", x.nota, re.I)
    quem = re.search(r"(?:^|[,;]\s*)([^,;\[]+?)\s+(?:forfeited|withdrew|did not (?:show|appear|turn up))", x.nota, re.I)
    if x.gm_of is not None:
        gm, gv = x.gm_of, x.gv_of
    elif m:
        gm, gv = int(m.group(1)), int(m.group(2))
    else:
        # RC5-407 (30/12/2026; plano de coleta e D-229): sem placar dado, mas com vencedor ("A  o/w  B": B passou, o A não
        # jogou; "[A forfeited]"), é "wo" sem gols, não "awd" (que sem gols é a derrota para os dois). Copa Chile 2010
        # (3 jogos), 2016 e 2019/20. A observação leva {m} e {v} (os nomes do pacote), que quem chama preenche
        perdeu = None
        if quem:
            q = _sem_acento(quem.group(1).strip().lower())
            for lado, nome in (("m", x.mandante), ("v", x.visitante)):
                n = _sem_acento((nome or "").lower())
                if n and (q.startswith(n[:6]) or n.startswith(q[:6])):
                    perdeu = lado
        elif getattr(x, "o_w", False):
            perdeu = "m"
        if perdeu is None:
            return None
        venc, perd = ("{v}", "{m}") if perdeu == "m" else ("{m}", "{v}")
        return None, None, f"W.O.: vitória do {venc} (o {perd} não jogou" + (
            f"; nota da fonte: {x.nota})" if x.nota else "; a página dá \"o/w\")")
    if quem:
        obs = f"W.O.: {quem.group(1).strip()} não compareceu"
    elif re.search(r"not played", x.nota, re.I):
        quando = re.search(r"awarded on (\d{4}) (\w{3}) (\d{1,2})", x.nota)
        mes = rsssf_sul.MESES.get(quando.group(2).lower()[:3]) if quando else None
        # (RC5-421, 29/12/2026: a data em português, "em 06/10/2021"; antes "(6 Oct 2021)")
        obs = "W.O.: jogo não disputado, resultado dado fora de campo" + (
            f" (em {int(quando.group(3)):02d}/{mes:02d}/{quando.group(1)})" if mes else
            f" ({quando.group(3)} {quando.group(2)} {quando.group(1)})" if quando else "")
    else:
        obs = f"W.O. (nota da fonte: {x.nota})"
    return gm, gv, obs


# local do jogo nas notas da RSSSF (ARGCL-005, ARGSC-002, ARGSI-001, ARGTC-003, 24/12/2026): "Gigante de Arroyito, Rosario,
# S" (estádio, cidade e a letra da província), "Hazza bin Zayed, Al Ain, UAE" (país), "(Mario Alberto Kempes, Córdoba, X)",
# "at Provincial Juan Gilberto Funes", "Único Ciudad de La Plata" (só o estádio), "in Zipaquira" (só a cidade); "aet" e
# "pso" saem da nota (a prorrogação vai para a observação em português; os pênaltis já estão nas colunas)
_KW_NOTA = re.compile(r"(?i)\babd\b|abandon|award|suspend|remain|closed doors|postpon|played|replay|annul|stood|originally|"
                      r"progressed|deducted|points|walk ?over|forfeit|interrupt|continued|\bpen\b|\dpen|\bleg\b|\bor\b|"
                      r"\bwinners?\b|\bon\b|\?")
_ESTADIO = re.compile(r"(?i)\b(Estadio|Stadium|Bicentenario|Provincial|Municipal|Monumental|Arena|Coliseo|Centenario|Único|"
                      r"Unico|Polideportivo)\b")
# estádio com data no nome ("15 de Abril", "12 de Octubre"): o número não é minuto nem placar (parte 3a, 25/12/2026)
_ESTADIO_DATA = re.compile(r"\b\d{1,2} de [A-ZÀ-Ý][a-zà-ÿ]+\b")
# cidade "in X" ("in Zipaquira", "Played in Chongoyape", "at Naval, in Talcahuano")
_EM_CIDADE = re.compile(r"\(?(?i:played\s+)?in ([A-ZÀ-Ý][^,;()\d]+?)\)?")
# pênaltis na nota ("4-5pen", "3-4 pen", "(Colo Colo on pen)"): já estão nas colunas ou na observação do vencedor; o resto da
# nota fica (BOLPO-001, parte 3a: antes a nota inteira saía quando falava em pênaltis)
_PEN_NOTA = re.compile(r"\b\d{1,2}\s*-\s*\d{1,2}\s*(?:pen(?:alties|s)?|p)\b\.?|\bpen(?:alties|s)?\.?\s*\d{1,2}\s*-\s*\d{1,2}\b|"
                       r"[A-Za-zÀ-ÿ.'’ -]*?[A-Za-zÀ-ÿ.]\s+(?:on\s+)?pen(?:alties)?\b\s*\??")


def _sem_penaltis(nota: str) -> str:
    """A nota sem o trecho dos pênaltis; vazia se só falava deles. Dois colchetes seguidos ("aet]  [in Catia La Mar", o
    leitor comum junta as notas da linha assim) viram uma nota só, separada por vírgula, para o local ser lido."""
    nota = re.sub(r"\s*\]\s*\[\s*", ", ", nota or "")
    if not nota or not re.search(r"\bpen|\dpen|\dp\b", nota):
        return nota
    s = _PEN_NOTA.sub("", nota)
    s = re.sub(r"\(\s*\)|\[\s*\]", "", s)
    s = re.sub(r"\s*([,;])(\s*[,;])+", r"\1", s)
    return s.strip(" ,;[]")


def _sem_numero(x: str, estadio: bool = False) -> bool:
    """Parte do local sem número; no estádio, o número de uma data no nome vale ("15 de Abril")."""
    return not re.search(r"\d", _ESTADIO_DATA.sub("", x) if estadio else x)


def _local(nota: str) -> tuple[str, str | None, str | None, bool, bool]:
    """(nota sem o local, sem "aet" e sem "pso"; estádio; cidade; prorrogação; pso) da nota de um jogo da RSSSF."""
    s = (nota or "").strip()
    if s.startswith("(") and s.endswith(")"):
        s = s[1:-1].strip()
    partes = [x.strip() for x in s.split(",")] if s else []
    aet = pso = False
    resto = []
    for x in partes:
        xl = x.lower().strip(" .")
        if xl in ("aet", "a.e.t", "et", "pror", "after extra time"):
            aet = True
        elif xl in ("pso", "on pen", "pen"):
            pso = True
        else:
            resto.append(x)
    estadio = cidade = None
    # "Julio César Villagra, Córdoba X": a letra da província colada na cidade, sem a vírgula (resto do ARGCL-005)
    cand = resto
    if len(resto) >= 2 and (mx := re.fullmatch(r"(.*[a-zà-ÿ])\s+([A-Z])", resto[-1])) and _sem_numero(resto[-1]) \
            and not _KW_NOTA.search(resto[-2] + " " + resto[-1]):
        cand = resto[:-1] + [mx.group(1), mx.group(2)]
    if len(cand) >= 3 and re.fullmatch(r"[A-Z]|[A-Z]{3}", cand[-1]) and not _KW_NOTA.search(cand[-3] + " " + cand[-2]) \
            and _sem_numero(cand[-3], estadio=True) and _sem_numero(cand[-2]):
        estadio, cidade, resto = cand[-3], cand[-2], cand[:-3]
    elif len(resto) >= 2 and _ESTADIO.search(resto[-2]) and not _KW_NOTA.search(resto[-2] + " " + resto[-1]) \
            and _sem_numero(resto[-2], estadio=True) and _sem_numero(resto[-1]) and re.match(r"[A-ZÀ-Ý]", resto[-1]) \
            and not _ESTADIO.search(resto[-1]):
        estadio, cidade, resto = resto[-2], resto[-1], resto[:-2]   # "(Estadio Liga Riojana, La Rioja)"
    elif resto and (mi := _EM_CIDADE.fullmatch(resto[-1])):
        cidade, resto = mi.group(1).strip(), resto[:-1]
        if len(resto) == 1 and (ma := re.fullmatch(r"(?:played )?at (.+)", resto[0])) and _ESTADIO.search(ma.group(1)) \
                and not _KW_NOTA.search(ma.group(1)):
            estadio, resto = ma.group(1).strip(), []
    elif len(resto) == 1 and (ma := re.fullmatch(r"(?:played )?at (.+)", resto[0])) and _ESTADIO.search(ma.group(1)) \
            and not _KW_NOTA.search(ma.group(1)):
        estadio, resto = ma.group(1).strip(), []
    elif len(resto) == 1 and _ESTADIO.search(resto[0]) and not _KW_NOTA.search(resto[0]) and not re.search(r"\d", resto[0]):
        estadio, resto = resto[0], []
    if estadio is None and cidade is None and not aet and not pso:
        return nota or "", None, None, False, False
    return ", ".join(resto), estadio, cidade, aet, pso


def _prorrogacao(x: rsssf_sul.Jogo, aet: bool, sep, gm, gv) -> str:
    """Observação da prorrogação (PERTI-002, URUSC-001, 24/12/2026): "com prorrogação", com o placar do tempo normal quando
    a página o dá ("[0-3 et]", já na nota) ou quando todos os gols têm minuto (gols até o 90)."""
    if not (x.prorrogacao or aet) or x.placar_90:
        return ""
    if sep and gm is not None and len(sep[0]) == gm and len(sep[1]) == gv and \
            all(str(g.get("minuto") or "").isdigit() for g in sep[0] + sep[1]) and \
            not any(91 <= int(g["minuto"]) <= 99 for g in sep[0] + sep[1]):   # "91": acréscimo ou prorrogação? não se sabe
        a, b = (sum(1 for g in lado if int(g["minuto"]) <= 90) for lado in sep)
        if (a, b) != (gm, gv):
            return f"com prorrogação ({a}-{b} no tempo normal)"
    return "com prorrogação"


def _autores_inteiros(ls: list[str], linha: int) -> str:
    """Autores dos gols quando o colchete continua nas linhas seguintes ("[Gabriel Ifrán 9og, Esteban Rodríguez 68;" e
    "   Oscar Cruz 87]"): o leitor comum só pega a 1ª linha. Junta até o "]" e devolve o texto, ou "" se não há bloco."""
    k = linha + 1
    while k < len(ls) and k <= linha + 2 and not ls[k].strip().startswith("["):
        # (RC5-459, parte 3 do parecer de 30/12/2026: a linha de jogo também com a sigla que só as trocas da edição resolvem,
        # "UE-FV   5-0 [Santa Laura ...]" da Copa Chile 1990: sem isso, o 0-0 de cima levava os autores do jogo de baixo)
        if ls[k].strip() and (rsssf_sul._jogo(ls[k]) or re.match(r"^\S.*?\s\d{1,2}-\d{1,2}(?:\*|\s|$)", ls[k])):
            return ""
        k += 1
    if k >= len(ls) or not ls[k].strip().startswith("["):
        return ""
    partes = [ls[k].strip()]
    while "]" not in partes[-1] and k + 1 < len(ls) and ls[k + 1].startswith(" ") and ls[k + 1].strip():
        k += 1
        partes.append(ls[k].strip())
    bloco = " ".join(partes)
    a = rsssf_sul._autores(bloco) if "]" in bloco else ""
    return a or ""


def _fonte(texto: str) -> tuple[str, str]:
    """(fonte, fonte_id) do jogo: RSSSF ("col2020:551") ou Wikipédia em espanhol ("wiki-es_2013:420")."""
    if texto.startswith("wiki"):
        return "Wikipédia (es)", "wikipedia:" + texto.split("-", 1)[1]
    return "RSSSF", f"rsssf:{texto}"


def _ida_e_volta(x: rsssf_sul.Jogo) -> list[rsssf_sul.Jogo]:
    """Ida e volta na mesma linha ("Huila  0-2 4-0 Llaneros FC  [4-1 pen]", Copa Colombia 2020-2023): o leitor comum põe o
    2º placar no nome do visitante. Vira dois jogos: a ida (A x B) e a volta (B x A); o 2º placar e os pênaltis vêm do
    ponto de vista de A ("Huila 0-2 4-0 Llaneros" = 4-2 no agregado para o Huila)."""
    m = re.match(r"^(\d{1,2})-(\d{1,2})\s+(\S.*)$", x.visitante or "")
    if not m or x.gm is None:
        return [x]
    a, b = x.mandante, m.group(3).strip()
    # D-228 (25/12/2026): o colchete do intervalo sozinho acima da linha ("[May 20-27]") dá o dia de cada jogo (a ida no 1º,
    # a volta no último): ficam as duas datas; sem ele (intervalo da rodada ou da fase), os dois jogos ficam sem data
    if x.data_volta and x.data_entre:
        x.data, x.data_entre = x.data_entre[0], None
    volta = rsssf_sul.Jogo(linha=x.linha, mandante=b, visitante=a, gm=int(m.group(2)), gv=int(m.group(1)), rodada=x.rodada,
                           secao=x.secao, fase=x.fase, grupo=x.grupo, nota=x.nota,
                           pen_m=x.pen_v, pen_v=x.pen_m, texto=x.texto, data=x.data_volta,   # "[May 20-27]": a volta no dia 27
                           data_intervalo=bool(x.data_volta) or x.data_intervalo,
                           data_entre=None if x.data_volta else x.data_entre)
    x.visitante, x.pen_m, x.pen_v, x.nota = b, None, None, ""
    volta.volta = True   # a linha é a da ida: os autores ficam na ida (o _autores_da_perna os passa à volta quando são dela)
    if getattr(x, "d257", None):   # D-257: a ida no 1º dia do intervalo do título, a volta no último (só na gravação)
        x.d257_data, volta.d257_data = x.d257
    return [x, volta]


def _autores_da_perna(copa: Copa, j: list[rsssf_sul.Jogo]) -> None:
    """RC5-459 (revisão de 30/12/2026; era o contorno local _ler_edicao_rc5_459 da ven-copa): na ida e volta numa linha a
    página traz um colchete só de autores, e o _ida_e_volta o deixava sempre na ida. Os autores vão para o jogo cujo placar
    eles fecham: com a ida 0-0 e gol na volta, são da volta ("Aragua FC  0-0 1-1 Centro Ítalo FC", venez08:1052); e, em
    geral, quando a conta dos gols não fecha com a ida e fecha com a volta (o texto da volta segue o mando da volta: o
    mandante da volta primeiro, como na página). Fechando com as duas, ou com nenhuma, ficam na ida, como antes."""
    for ida, volta in zip(j, j[1:]):
        if not (getattr(volta, "volta", False) and not getattr(ida, "volta", False) and ida.linha == volta.linha and
                ida.gols_texto and not volta.gols_texto and not ida.especial and not volta.especial and
                None not in (ida.gm, ida.gv, volta.gm, volta.gv) and volta.gm + volta.gv > 0):
            continue
        t = ida.gols_texto
        if not copa.autores.eh_autores(t):
            continue
        # (a conta dos gols tem de fechar com a volta também na ida 0-0: o "[May ?]" da Copa Chile 2024, chile2024:526, é a
        # data, não autor, e fica onde estava)
        da_volta = (((ida.gm, ida.gv) == (0, 0) or copa.autores.separar(t, ida.gm, ida.gv) is None) and
                    copa.autores.separar(t, volta.gm, volta.gv) is not None)
        if da_volta:
            volta.gols_texto, ida.gols_texto = t, ""


_DIAS_IDA_VOLTA = 14   # D-257: até duas semanas entre o 1º e o último dia do intervalo ("Quarterfinals [Sep 27-Oct 11]")


def _intervalo_ida_volta(j: list[rsssf_sul.Jogo]) -> None:
    """D-257 (Guilherme, 29/12/2026; RC5-399): o intervalo no título de uma fase (ou da rodada) só de ida e volta numa
    linha ("Quarterfinals [Oct 10-14]" e as linhas "A  1-2 3-2  B", venez08) dá as duas datas, a ida no 1º dia e a volta no
    último, como o colchete sozinho acima do confronto (o data_volta do leitor comum). Só quando todos os jogos do
    intervalo são de ida e volta numa linha e cada clube aparece numa linha só (um confronto por clube: mata-mata); o
    intervalo longo, de mais de duas semanas ("Second Stage [Sep 3-18]" de 2019, a fase de grupos), ou com o mesmo clube
    em mais de uma linha (grupo) continua sem data (D-228). Marca x.d257 = (1º dia, último dia); o _ida_e_volta passa a
    data de cada perna para x.d257_data, que só vale na gravação, quando nenhuma outra fonte (ESPN, Wikipédia) deu a data:
    a ligação com as outras fontes e a ordem dos jogos (e com ela os ids) seguem as de antes."""
    blocos: dict[tuple, list[rsssf_sul.Jogo]] = defaultdict(list)
    for x in j:
        if x.data_entre and not x.data_volta and not x.data:
            blocos[(x.fase, x.grupo, x.data_entre)].append(x)
    for (_f, _g, (ini, fim)), xs in blocos.items():
        dias = (date.fromisoformat(fim) - date.fromisoformat(ini)).days
        if not 0 < dias <= _DIAS_IDA_VOLTA:
            continue
        mv = [re.match(r"^(\d{1,2})-(\d{1,2})\s+(\S.*)$", x.visitante or "") for x in xs]
        if not all(mv) or any(x.gm is None for x in xs):
            continue
        clubes = [x.mandante for x in xs] + [m.group(3).strip() for m in mv]
        if len(set(clubes)) != len(clubes):
            continue
        for x in xs:
            x.d257 = (ini, fim)


def _corrige(ed: EdicaoCopa, achados: dict, pagina: str, ls: list[str], j: list) -> None:
    """Aplica as correções da edição (EdicaoCopa.corrige) aos jogos de um trecho; `achados` conta quantos jogos cada uma pegou."""
    for k, c in enumerate(ed.corrige):
        if c.get("pagina") not in (None, pagina):
            continue
        for x in j:
            if getattr(x, "volta", False) or not re.search(c["jogo"], ls[x.linha]):
                continue
            achados[k] = achados.get(k, 0) + 1
            if "data" in c:
                x.data, x.data_intervalo, x.data_entre, x.dia_semana = c["data"], False, None, None
            if "nota" in c:
                x.nota = re.sub(c["nota"][0], c["nota"][1], x.nota) if isinstance(c["nota"], tuple) else c["nota"]
            if "pen" in c:
                x.pen_m, x.pen_v = c["pen"]
            if c.get("obs"):
                x.obs_corrige = c["obs"]


def ler_edicao(copa: Copa, ed: EdicaoCopa) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    achados: dict[int, int] = {}
    for tr in ed.trechos:
        pagina, ini, fim = tr[:3]
        fases = tr[3] if len(tr) > 3 else (ed.fases or copa.fases)   # fases do trecho (títulos repetidos na página)
        ls = list(copa.linhas(pagina))
        fim = len(ls) if fim is None else fim
        # "Cúcuta  o/w Tolima  [awarded 0-3]" (Copa Colombia 2020): o leitor comum só conhece "w/o"; vira "awd"
        ow = {ini + k for k, l in enumerate(ls[ini:fim]) if re.search(r"(?<=\S)\s+o/w\s+(?=\S)", l)}   # RC5-407 (_wo)
        trecho = [re.sub(r"(?<=\S)\s+o/w\s+(?=\S)", "  awd ", l) for l in ls[ini:fim]]
        # ida e volta numa linha com dois espaços antes do visitante ("El Vigía   4-0 2-2  Deportivo JBL", Copa Venezuela
        # 2019): um espaço só, como o _ida_e_volta espera (antes a linha não era lida)
        trecho = [re.sub(r"(\s\d{1,2}-\d{1,2} \d{1,2}-\d{1,2})\s{2,}(?=[A-ZÀ-Ý])", r"\1 ", l) for l in trecho]
        for rx, troca in copa.trocas + ed.trocas:
            trecho = [re.sub(rx, troca, l) for l in trecho]
        a0, a1 = ed.anos_leitura or (ed.ano_inicio, ed.ano_fim)
        j, t = rsssf_sul.ler([""] * ini + trecho, a0, a1, fases=fases, ignorar=copa.ignorar, por_mes=False, sem_data_intervalo=True,
                              data_por_fase=True)
        regiao, por_linha = "", {}
        for i in range(ini, fim):
            s = ls[i].strip()
            if re.match(ed.fim_regiao, s):
                regiao = ""
            for rx, g in ed.regioes:
                if re.match(rx, s):
                    regiao = g
            por_linha[i] = regiao
        _intervalo_ida_volta(j)   # D-257
        j = [y for x in j for y in _ida_e_volta(x)]
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            if x.linha in ow:
                x.o_w = True
            if por_linha.get(x.linha):
                x.grupo = por_linha[x.linha]
            if not getattr(x, "volta", False):
                x.gols_texto = _autores_inteiros(ls, x.linha) or x.gols_texto
        _autores_da_perna(copa, j)   # RC5-459
        for x in t:
            x.fonte = pagina
            if por_linha.get(x.linha):
                x.grupo = x.grupo or por_linha[x.linha]
        _corrige(ed, achados, pagina, ls, j)
        jogos += j
        tabelas += t
    for k, c in enumerate(ed.corrige):   # cada correção pega um jogo só da edição
        assert achados.get(k) == 1, (ed.temporada, c["jogo"], achados.get(k, 0))
    if ed.extras:
        jogos += ed.extras()
    return jogos, tabelas


def _vencedor(js: list[dict]) -> tuple[str | None, str | None]:
    """(vencedor, perdedor) de um confronto de 1 ou 2 jogos: placar agregado, depois pênaltis do último jogo e, sem eles,
    o gol fora (Copa Ecuador 2018/19: "LDU de Quito winners on away goals rule")."""
    if not js:
        return None, None
    a, b = js[0]["m"], js[0]["v"]
    ga = sum((j["gm"] if j["m"] == a else j["gv"]) or 0 for j in js)
    gb = sum((j["gv"] if j["m"] == a else j["gm"]) or 0 for j in js)
    if ga != gb:
        return (a, b) if ga > gb else (b, a)
    ult = js[-1]
    if ult["pm"] is not None and ult["pv"] is not None and ult["pm"] != ult["pv"]:
        venc = ult["m"] if ult["pm"] > ult["pv"] else ult["v"]
        return venc, (b if venc == a else a)
    if len(js) == 2:   # gol fora
        fora_a = sum((j["gv"] or 0) for j in js if j["v"] == a)
        fora_b = sum((j["gv"] or 0) for j in js if j["v"] == b)
        if fora_a != fora_b:
            return (a, b) if fora_a > fora_b else (b, a)
    return None, None


def importar(copa: Copa, relatorio: Path) -> None:
    pacote = RAIZ / "data" / "coleta" / copa.slug / "pacote"
    pacote.mkdir(parents=True, exist_ok=True)
    (pacote / "competicao.json").write_text(json.dumps(copa.competicao, ensure_ascii=False, indent=1), encoding="utf-8")
    ordem_fase = {nome: k for k, (_, nome) in enumerate(copa.fases)}
    L: dict[str, list] = defaultdict(list)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    sem_nome: list[str] = []
    sem_nome_espn: Counter = Counter()   # nomes da ESPN sem clube (o jogo não casa)
    casados_espn: list[str] = []
    placar_dif: list[str] = []   # mesmos clubes e data na ESPN, outro placar (ARGCOPA-003)
    datas_espn = datas_corrigidas = mandos_corrigidos = 0
    datas_wiki_n = [0]   # jogos sem data que ganharam a da Wikipédia em espanhol (datas_wiki da edição)
    datas_wiki_fora = [0]   # datas da Wikipédia descartadas: fora dos anos da edição ou fora da ordem das fases (RC5-031)
    rel = [f"# {copa.competicao['nome']} ({copa.slug})", "",
           "Gerado por coleta/comum-sulamerica/copa_rsssf.py (configuração em coleta/" + copa.slug + "/importar.py).", "",
           "| Temporada | Jogos | Fases | Campeão | Vice | Wikipédia | Gols com autor |", "|---|---|---|---|---|---|---|"]
    autores_2a: list[str] = []   # edições com autores de uma 2ª fonte (EdicaoCopa.autores_fonte)
    artilheiros_dados: list[str] = []   # artilheiros dados pelas fontes (Copa.artilheiros_fontes com lista)
    for ed in copa.edicoes:
        xs, tabs = ler_edicao(copa, ed)
        # PERCL-002 (parte 3a): autores de uma 2ª fonte, para os jogos sem autor na RSSSF (mandante, visitante, placar)
        aut_2a: dict[tuple, list[dict]] = defaultdict(list)
        for a_ in (ed.autores_fonte() if ed.autores_fonte else []):
            aut_2a[(copa.clube(a_["m"], ed.ano_inicio), copa.clube(a_["v"], ed.ano_inicio), a_["gm"], a_["gv"])].append(a_)
        n_aut_2a = 0
        padrao = ed.fase_padrao or copa.fases[0][1]   # fase dos jogos e tabelas sem título de fase
        jogos = []
        for x in xs:
            m, v = copa.clube(x.mandante, ed.ano_inicio), copa.clube(x.visitante, ed.ano_inicio)
            if not m or not v:
                sem_nome.append(f"{ed.temporada} {x.texto}: {x.mandante!r} x {x.visitante!r}")
                continue
            pre = "wikipedia" if x.texto.startswith("wiki") else "rsssf"   # (jogo do extras: o nome é o da Wikipédia)
            nomes_fonte[m][f"{pre}:{x.mandante}"].append(ed.ano_inicio)
            nomes_fonte[v][f"{pre}:{x.visitante}"].append(ed.ano_inicio)
            wo = _wo(x)
            if wo and wo[0] is None:   # W.O. sem placar (RC5-407): os nomes do pacote na observação
                wo = (None, None, wo[2].replace("{m}", m).replace("{v}", v))
            gm, gv = (wo[0], wo[1]) if wo else (x.gm, x.gv)
            pm_, pv_ = x.pen_m, x.pen_v
            if pm_ is None and (mp := re.search(r"(\d{1,2})\s*-\s*(\d{1,2})\s*pen", x.nota or "")):   # "closed doors, 4-5pen"
                pm_, pv_ = int(mp.group(1)), int(mp.group(2))
            jogos.append({"x": x, "m": m, "v": v, "gm": gm, "gv": gv, "pm": pm_, "pv": pv_,
                          "esp": "wo" if wo else ("" if x.gm is not None else (x.especial or "n/p")),
                          "obs": wo[2] if wo else "", "fase": x.fase or padrao, "grupo": x.grupo or ""})
            if not ed.datas:
                x.data = x.data_entre = None
            gc = ed.grupos_clubes.get(jogos[-1]["fase"], {})
            if gc.get(m) and gc.get(m) == gc.get(v):   # vale mais que o grupo herdado de um título anterior
                jogos[-1]["grupo"] = gc[m]
        if copa.espn:
            # fases de pontos (as mesmas da classificação abaixo): nelas o mando da fonte não é trocado
            pontos_ed = {j["fase"] for j in jogos} if ed.pontos else {t.fase or padrao for t in tabs} | set(copa.fases_pontos)
            n_espn = _casar_espn(copa, ed, jogos, sem_nome_espn, pontos_ed, placar_dif)
            if n_espn:
                casados_espn.append(f"{ed.temporada}: {n_espn} de {len(jogos)}")
            for j in jogos:
                if not j.get("espn"):
                    continue
                if not j["x"].data:
                    j["x"].data = j["espn"][0].isoformat()
                    datas_espn += 1
                    if j["x"].data_aprox:   # D-228: a ESPN dá a data; a ordem (e o id) segue a de antes
                        e0 = j["x"].data_aprox
                        j["x"].data_ordem = (j["x"].data if copa.espn_corrige and
                                             abs((j["espn"][0] - date.fromisoformat(e0)).days) > 1 else e0)
                elif copa.espn_corrige and abs((j["espn"][0] - date.fromisoformat(j["x"].data)).days) > 1:
                    j.setdefault("obs_espn", []).append(f"data pela ESPN (a fonte dá {j['x'].data})")
                    j["x"].data = j["espn"][0].isoformat()
                    datas_corrigidas += 1
                # o mando só muda com o estádio da ESPN para confirmar (jogo único em campo neutro vem sem estádio)
                if copa.espn_corrige and j.get("espn_invertido") and j["fase"] not in pontos_ed and j["espn"][2]:
                    j["m"], j["v"], j["gm"], j["gv"], j["pm"], j["pv"] = j["v"], j["m"], j["gv"], j["gm"], j["pv"], j["pm"]
                    j.setdefault("obs_espn", []).append("mando pela ESPN (a fonte dá o jogo invertido)")
                    j["trocado"] = True
                    mandos_corrigidos += 1
        aprox = lambda x: not x.data or x.data_intervalo   # sem data, ou só com a de um intervalo ("[Jun 23-27]")
        if ed.datas_wiki and any(aprox(j["x"]) for j in jogos):
            import datas_wiki_copas
            a0_, a1_ = ed.anos_leitura or (ed.ano_inicio, ed.ano_fim)
            mapa_w: dict[tuple, set[str]] = {}
            for (cm, cv, gm_, gv_), d_ in datas_wiki_copas.datas(copa.slug, ed.temporada.replace("/", "-"), ed.datas_wiki,
                                                                (a0_, a1_)).items():
                mapa_w.setdefault((copa.clube(cm, ed.ano_inicio), copa.clube(cv, ed.ano_inicio), gm_, gv_), set()).add(d_)
            # RC5-031 (11/12/2026): a Wikipédia tem ano errado em algumas datas (final da Copa Venezuela 2009 "de 2008"; um jogo
            # de 2017 "de 2015"): só vale a data dentro dos anos da edição e entre as fases vizinhas (não antes da última data
            # das fases jogadas antes, nem depois da primeira das fases jogadas depois)
            # (ordem das fases: a da edição, senão a da copa; a ordem da página não serve: a RSSSF põe a final no topo)
            ordem_e_ = {f: k for k, f in enumerate(ed.ordem_fases)}
            ordem_f = {f: (ordem_e_.get(f, len(ordem_e_)), ordem_fase.get(f, 0)) for f in {j["fase"] for j in jogos}}
            com_data = [(ordem_f[j["fase"]], j["x"].data) for j in jogos if j["x"].data and not j["x"].data_intervalo]
            for j in jogos:
                ds_ = mapa_w.get((j["m"], j["v"], j["gm"], j["gv"]), set())
                # (no jogo sem data pela D-228, compara com a data de antes: a do intervalo ou a que a ESPN corrigiu)
                if aprox(j["x"]) and len(ds_) == 1 and ds_ != {getattr(j["x"], "data_ordem", None) or j["x"].data}:
                    d_ = next(iter(ds_))
                    k_ = ordem_f[j["fase"]]
                    antes_ = max((d for k, d in com_data if k < k_), default="")
                    depois_ = min((d for k, d in com_data if k > k_), default="9999")
                    if not (ed.ano_inicio <= int(d_[:4]) <= ed.ano_fim and antes_ <= d_ <= depois_):
                        datas_wiki_fora[0] += 1
                        continue
                    j["x"].data, j["x"].data_intervalo, j["x"].data_ordem = d_, False, d_
                    j.setdefault("obs_espn", []).append("data pela Wikipédia em espanhol")
                    datas_wiki_n[0] += 1
        fase_tab = {t.fase or padrao for t in tabs}
        fases_pontos: set[str] = set()   # a rodada só vale nelas (no mata-mata, o "Round 3" herdado não é rodada)
        # fases dos jogos e das tabelas (a 1ª fase de 2022 da Copa Paraguay só tem as tabelas das zonas)
        ordem_ed = {f: k for k, f in enumerate(ed.ordem_fases)}
        fases = sorted({j["fase"] for j in jogos} | fase_tab, key=lambda f: (ordem_ed.get(f, len(ordem_ed)), ordem_fase.get(f, 0), min(
            [j["x"].linha for j in jogos if j["fase"] == f] + [t.linha for t in tabs if (t.fase or padrao) == f])))
        for k, f in enumerate(fases, 1):
            js = [j for j in jogos if j["fase"] == f]
            grupos = sorted({j["grupo"] for j in js if j["grupo"]} | {t.grupo for t in tabs if (t.fase or padrao) == f and t.grupo})
            pares = Counter(frozenset((j["m"], j["v"])) for j in js) or Counter({frozenset(): 1})
            # fase com tabela publicada é de pontos (grupos); sem tabela, mata-mata, salvo as declaradas na copa
            # ECU3-001 (24/12/2026): também a fase que é de pontos corridos pelos jogos (grupo de 3 ou mais, todos contra
            # todos), mesmo sem tabela legível nem declaração na copa
            liga = f in fase_tab or ed.pontos or f in copa.fases_pontos or ordem_final.de_pontos_corridos(js)
            tipo = ("grupos" if len(grupos) >= 2 else "liga") if liga else "mata_mata"
            serie = "pontos_corridos" if liga else ("ida_volta" if max(pares.values()) > 1 else "jogo_unico")
            L["fases"].append([ed.temporada, k, f, tipo, len(grupos) if tipo == "grupos" else None, serie, ""])
            if liga:
                fases_pontos.add(f)
        # campeão e vice: a final
        final = [j for j in jogos if j["fase"] == "Final"]
        campeao, vice = _vencedor(final[-1:] if ed.final_desempate else final) if final else (None, None)
        if campeao is None and ed.campeao_fonte:   # os jogos não decidem (sem placar dos pênaltis, sem final, sem jogos)
            campeao = copa.clube(ed.campeao_fonte, ed.ano_inicio)
            vice = (copa.clube(ed.vice_fonte, ed.ano_inicio) if ed.vice_fonte else
                    next((c for c in (final[0]["m"], final[0]["v"]) if c != campeao), None) if final else None)
        # partidas e gols
        gols_ed = autor_ed = 0
        eid = re.sub(r"[^0-9a-z]+", "-", rsssf_sul.chave(ed.temporada))
        # (o jogo sem data pela D-228 fica na ordem do 1º dia do intervalo, como antes: os ids não mudam)
        for n, j in enumerate(sorted(jogos, key=lambda j: (fases.index(j["fase"]), getattr(j["x"], "data_ordem", None) or
                                                           _d(j["x"]) or "9999", j["x"].linha)), 1):
            x = j["x"]
            pid = f"{eid}-{n:04d}"
            sep = None
            if j["esp"] == "" and j["gm"] is not None:
                gols_ed += j["gm"] + j["gv"]
                if x.gols_texto and copa.autores.eh_autores(x.gols_texto):
                    if j.get("trocado"):   # o texto dos autores segue o mando da fonte
                        sep = copa.autores.separar(x.gols_texto, j["gv"], j["gm"])
                        sep = (sep[1], sep[0]) if sep else None
                    else:
                        sep = copa.autores.separar(x.gols_texto, j["gm"], j["gv"])
            fonte_gols = _fonte(x.texto)[0]
            if not sep and j["esp"] == "" and j["gm"] is not None and j["gm"] + j["gv"] > 0 and \
                    len(aut_2a.get((j["m"], j["v"], j["gm"], j["gv"]), [])) == 1:
                a_ = aut_2a[(j["m"], j["v"], j["gm"], j["gv"])][0]
                sep = copa.autores.separar(a_["gols"], j["gm"], j["gv"]) if copa.autores.eh_autores(a_["gols"]) else None
                if sep:
                    fonte_gols = a_["fonte"]
                    n_aut_2a += 1
            if sep:
                for lado, gs in ((j["m"], sep[0]), (j["v"], sep[1])):
                    for g in gs:
                        L["gols"].append([pid, lado, g["jogador"], g["minuto"], g["acrescimo"], g["tipo"], fonte_gols])
                        autor_ed += 1
            nota, est_n, cid_n, aet_n, pso_n = _local(_sem_penaltis(x.nota)) if not x.texto.startswith("wiki") else (
                x.nota, None, None, False, False)
            obs = [j["obs"]] + ([nota] if nota and not j["obs"] else []) + [getattr(x, "obs_corrige", "")] + \
                [_prorrogacao(x, aet_n, sep, j["gm"], j["gv"])] + \
                (["decidido nos pênaltis (a fonte não dá o placar)"] if pso_n and j["pm"] is None and
                 not re.search(r"\bpen", x.nota or "") else []) + j.get("obs_espn", [])
            # vencedor nos pênaltis sem o placar ("(Colo Colo on pen)", "[U.E. on pen ?]", "(Everton pen)"; CHICOPA-003)
            if j["pm"] is None and (mv := re.search(r"([A-Za-zÀ-ÿ.'’ -]*?[A-Za-zÀ-ÿ.])\s+(?:on\s+)?pen(?:alties)?\b\s*(\?)?",
                                                   x.nota or "")):
                w_ = mv.group(1).strip()
                w_ = c_ if (c_ := copa.clube(w_, ed.ano_inicio)) in (j["m"], j["v"]) else w_   # nome do cadastro ("Green Cross" = Temuco)
                obs.append(f"vencedor nos pênaltis: {w_}{' (com dúvida na fonte)' if mv.group(2) else ''}; "
                           f"a fonte não dá o placar")
            fonte, fonte_id = _fonte(x.texto)
            hora = publico = None
            # CHISC-002 (parte 3a): o jogo do extras pode trazer o estádio e a cidade (a sede, fora da nota)
            estadio, cidade = getattr(x, "estadio", None) or est_n, getattr(x, "cidade", None) or cid_n
            if x.texto.startswith("wiki"):   # jogo do extras: o que o leitor da Wikipédia trouxe (atributos opcionais do Jogo)
                hora, estadio, cidade, publico = (getattr(x, "hora", None), getattr(x, "estadio", None),
                                                  getattr(x, "cidade", None), getattr(x, "publico", None))
                if not estadio and x.local:   # "Estadio Mario Alberto Kempes, Córdoba"
                    estadio, _, cid = x.local.rpartition(", ") if ", " in x.local else (x.local, "", "")
                    cidade = cidade or cid or None
            if j.get("espn"):
                _, hora, est_e, cid_e, publico, eid_espn = j["espn"]
                if est_e or not estadio:   # o estádio da ESPN vale; sem ele, fica o da RSSSF
                    estadio, cidade = est_e, cid_e or (cidade if not est_e else None)
                fonte_id += f" espn:{eid_espn}"
            # D-257 (29/12/2026): a data da perna pelo intervalo do título da fase, se nenhuma outra fonte deu a data
            data_j = x.data or getattr(x, "d257_data", None)
            if x.data_entre and not data_j:   # D-228: sem data, com o intervalo da página (nenhuma outra fonte deu a data)
                obs.append(rsssf_sul.nota_intervalo(x.data_entre))
            # D-259 (29/12/2026): jogo suspenso e completado em outro dia: a data em que começou, com a nota em português no
            # lugar do texto da página (RC5-421)
            data_j, obs = rsssf_sul.suspenso(x, data_j, j["gm"], j["esp"], obs, cru=nota)
            L["partidas"].append([pid, ed.temporada, j["fase"], j["grupo"], x.rodada if j["fase"] in fases_pontos else None, data_j, hora, j["m"], j["v"], j["gm"],
                                  j["gv"], j["pm"], j["pv"], j["esp"], estadio, cidade, publico, fonte, fonte_id,
                                  "" if sep or not x.gols_texto else x.gols_texto, "; ".join(o for o in obs if o)])
        # classificação: fase alcançada, pontos, vitórias, saldo, gols pró
        camp: dict[str, list[int]] = defaultdict(lambda: [0] * 7)   # j v e d gp gc pts
        alcance: dict[str, int] = defaultdict(int)
        for j in jogos:
            for c in (j["m"], j["v"]):
                alcance[c] = max(alcance[c], fases.index(j["fase"]))
            if j["gm"] is None:
                continue
            for c, a, b in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                r = camp[c]
                r[0] += 1
                r[4] += a
                r[5] += b
                k = 1 if a > b else 2 if a == b else 3
                r[k] += 1
                r[6] += 3 if a > b else 1 if a == b else 0
        clubes = sorted(alcance)
        # D-02 (CHICOPA-001, 04/12/2026): quem parou numa fase de pontos (liguilla ou quadrangular final) vai pela tabela
        # dela (pontos, saldo, gols pró na fase); depois a campanha toda
        fase_pts: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
        for j in jogos:
            if j["gm"] is None or j["fase"] not in fases_pontos:
                continue
            for c, a_, b_ in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
                if fases.index(j["fase"]) == alcance[c]:
                    fase_pts[c][0] += 3 if a_ > b_ else 1 if a_ == b_ else 0
                    fase_pts[c][1] += a_ - b_
                    fase_pts[c][2] += a_
        linhas = sorted(clubes, key=lambda c: (-alcance[c], *(-x for x in fase_pts[c]), -camp[c][6], -camp[c][1],
                                               -(camp[c][4] - camp[c][5]), -camp[c][4], c))
        # VENCOPA-003 (08/12/2026): edição só com tabelas (nenhum jogo com placar na fonte): a classificação é a das tabelas
        # publicadas; ordem: fase mais alta primeiro e, nos grupos da mesma fase, os 1ºs, depois os 2ºs...; números: a soma
        # das tabelas de cada fase (D-02), cada tabela uma vez (a página pode repetir a mesma)
        da_tabela: dict[str, dict] = {}
        if tabs and not any(j["gm"] is not None for j in jogos):
            nivel_t = lambda t: fases.index(t.fase or padrao) if (t.fase or padrao) in fases else 0
            cand = []
            for t in tabs:
                for k, r in enumerate(t.linhas):
                    c = copa.clube(r["nome"], ed.ano_inicio) if r.get("nome") else None
                    if c:
                        cand.append(((-nivel_t(t), r.get("pos") or k + 1, -(r.get("pts") or 0)), c, r, (t.fase or padrao, t.grupo)))
            somadas: set = set()
            for _, c, r, tb_ in sorted(cand, key=lambda x: x[0]):
                if (c, tb_) in somadas:
                    continue
                somadas.add((c, tb_))
                soma_ = da_tabela.setdefault(c, {x: 0 for x in ("j", "v", "e", "d", "gp", "gc", "pts")})
                for x in soma_:
                    soma_[x] = None if soma_[x] is None or r.get(x) is None else soma_[x] + r[x]
            linhas = list(da_tabela)
        if campeao is None and (ed.pontos or ed.campeao_tabela) and not final:   # pontos corridos ou quadrangular final
            campeao, vice = (linhas + [None, None])[:2]
        for c, nome in ((vice, ed.vice_fonte), (campeao, ed.campeao_fonte)):
            if not c:
                continue
            if c in linhas:
                linhas.remove(c)
            linhas.insert(0, c)   # campeão e vice da lista (Wikipédia) entram mesmo sem jogo na fonte
            if c not in nomes_fonte or not any(ed.ano_inicio in a for a in nomes_fonte[c].values()):
                nomes_fonte[c][f"wikipedia:{nome or c}"].append(ed.ano_inicio)
        # PARCOPA-001 (04/12/2026): o vencedor da disputa do 3º lugar em 3º, o perdedor em 4º
        terc, quarto = _vencedor([j for j in jogos if j["fase"] == "Disputa do 3º lugar" and j["gm"] is not None])
        if terc and quarto and campeao and vice and {terc, quarto} <= set(linhas):
            for pos, c in ((2, terc), (3, quarto)):
                linhas.remove(c)
                linhas.insert(pos, c)
        for k, c in enumerate(linhas, 1):
            r = camp[c]
            fonte_cl = "calculada (fase alcançada, pontos, vitórias, saldo, gols pró)"
            if not jogos and ed.fonte_titulo:
                fonte_cl = f"{ed.fonte_titulo}: título sem jogo"
            if c in da_tabela:
                r = [da_tabela[c].get(x) for x in ("j", "v", "e", "d", "gp", "gc", "pts")]
                fonte_cl = "RSSSF (tabelas publicadas; a fonte não traz os jogos)"
            L["classificacao_final"].append([ed.temporada, k, c, r[0], r[1], r[2], r[3], r[4], r[5], r[6], 0,
                                             "campeao" if c == campeao else "vice" if c == vice else "", fonte_cl, ""])
        # tabelas publicadas (fases de grupos)
        for t in tabs:
            for r in t.linhas:
                c = copa.clube(r["nome"], ed.ano_inicio) if r.get("nome") else None
                if c:   # clube só da tabela (sem jogo na fonte, Copa Venezuela antiga) também vai para o clubes.csv
                    nomes_fonte[c][f"rsssf:{r['nome']}"].append(ed.ano_inicio)
                L["tabelas_publicadas"].append([ed.temporada, t.fase or padrao, t.grupo, r.get("pos"), r.get("nome"), c,
                                                r.get("j"), r.get("v"), r.get("e"), r.get("d"), r.get("gp"), r.get("gc"), r.get("pts"),
                                                f"RSSSF ({t.fonte}, linha {t.linha})"])
        # artilheiros (D-75, 16/12/2026; CHISC-001, BOLPO-002, ARGSC-003, ARGTC-005: sem 2ª fonte, nenhum), por
        # Copa.artilheiros_fontes: a lista dada pelas fontes (PERCB-001) ou a contagem dos gols com autor (quando quase todos
        # os gols têm autor) conferida com a 2ª fonte
        art_f = copa.artilheiros_fontes.get(ed.temporada)
        if isinstance(art_f, (list, tuple)):
            for jog, c, ng, fonte_a in art_f:
                L["artilheiros"].append([ed.temporada, jog, c, ng, fonte_a])
                artilheiros_dados.append(f"{ed.temporada}: {jog} ({c}), {ng} gols — {fonte_a}")
        elif art_f and gols_ed and autor_ed >= 0.95 * gols_ed:
            cont = Counter((g[2], g[1]) for g in L["gols"] if g[0].startswith(eid + "-") and g[5] != "contra")
            topo = max(cont.values(), default=0)
            for (jog, c), ng in sorted(cont.items()):
                if ng == topo:
                    fontes_g = " + ".join(dict.fromkeys(g[6] for g in L["gols"] if g[0].startswith(eid + "-"))) or "RSSSF"
                    L["artilheiros"].append([ed.temporada, jog, c, ng, f"contagem dos gols com autor ({fontes_g}), "
                                             f"conferida com {art_f}"])
        if n_aut_2a:
            autores_2a.append(f"{ed.temporada}: {n_aut_2a} jogos")
        wiki = copa.campeoes_wiki.get(ed.temporada)
        wiki_c = copa.clube(wiki, ed.ano_inicio) if wiki else None
        finais = [_fonte(j["x"].texto)[0] for j in jogos if j["fase"] == "Final"]
        de_onde = (f"{' + '.join(dict.fromkeys(finais))}: final" if finais and finais != ["RSSSF"] else
                   f"{ed.fonte_titulo}: título sem jogo" if not jogos and ed.fonte_titulo else "RSSSF: final")
        obs_conf = f"campeão {campeao} ({de_onde}; Wikipédia: {wiki or '—'})" + ("" if not wiki or wiki_c == campeao else
                                                                                   " — DIVERGE")
        L["conferencia"].append([ed.temporada, len(jogos), len(jogos), 0, 0, gols_ed, autor_ed, obs_conf])
        L["edicoes"].append([ed.temporada, ed.ano_inicio, ed.ano_fim, ed.nome_oficial, len(linhas), 3,
                             "só o campeão (título sem jogo)" if not jogos and ed.fonte_titulo else
                             "mata-mata" if all(r[3] == "mata_mata" for r in L["fases"] if r[0] == ed.temporada) else
                             "fase de grupos e mata-mata", campeao or "", vice or "", " + ".join(dict.fromkeys(_fonte(j["x"].texto)[0] for j in jogos)) or ed.fonte_titulo or "RSSSF", ed.obs])
        rel.append(f"| {ed.temporada} | {len(jogos)} | {', '.join(fases)} | {campeao or '—'} | {vice or '—'} | "
                   f"{wiki or '—'}{'' if not wiki or wiki_c == campeao else ' (DIVERGE)'} | {autor_ed} de {gols_ed} |")
    # clubes
    for c in sorted(nomes_fonte):
        cidade, regiao = copa.clubes.get(c, ("", ""))
        nf = "|".join(f"{k}:{min(a)}-{max(a)}" if min(a) != max(a) else f"{k}:{min(a)}"
                      for k, a in sorted(nomes_fonte[c].items()))
        L["clubes"].append([c, regiao, cidade, copa.competicao["pais"], nf])
    cab = {
        "edicoes.csv": ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                        "vice", "fontes", "observacao"],
        "fases.csv": ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"],
        "partidas.csv": COLUNAS_PARTIDAS,
        "gols.csv": ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"],
        "cartoes.csv": ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"],
        "classificacao_final.csv": ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                    "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"],
        "clubes.csv": ["clube", "regiao", "cidade", "pais", "nomes_fonte"],
        "artilheiros.csv": ["temporada", "jogador", "clube", "gols", "fonte"],
        "conferencia.csv": ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                            "gols_com_autor", "observacao"],
        "tabelas_publicadas.csv": ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                   "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"],
    }
    for arq, colunas in cab.items():
        with open(pacote / arq, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(colunas)
            for l in L[arq[:-4]]:
                w.writerow(["" if x is None else x for x in l])
    rel += ["", f"**Sobre a competição:** {copa.competicao.get('observacao', '')}", "", "**Observações por edição:**", ""]
    rel += [f"- {ed.temporada}: {ed.obs}" for ed in copa.edicoes if ed.obs]
    rel += ["", "**Regras do pacote:** W.O. com o placar dado e `resultado_especial` \"wo\"; pênaltis nos campos de pênaltis "
            "(o jogo fica empatado); campeão = vencedor da final (agregado, depois pênaltis), conferido com a Wikipédia; "
            "classificação calculada (fase alcançada, pontos, vitórias, saldo, gols pró); artilheiros pela contagem dos "
            "gols com autor quando ao menos 95% dos gols têm autor e uma 2ª fonte confere (D-75). Sem cartões; público só "
            "nos jogos ligados à ESPN; estádio e cidade da ESPN ou, sem ela, do local que a RSSSF escreve ao lado do jogo; "
            "prorrogação na observação (\"com prorrogação\")."]
    if casados_espn:
        rel += ["", f"**ESPN:** jogos ligados a um jogo da ESPN (mesmos clubes, mando e placar; data até 1 dia), de onde vêm "
                f"hora, estádio, cidade e público; {datas_espn} jogos sem data na RSSSF ou na Wikipédia ganharam a da ESPN"
                + (f"; {datas_corrigidas} datas e {mandos_corrigidos} mandos trocados pelos da ESPN (o estádio confirma; "
                   "nota na observação)" if copa.espn_corrige else "") + ". "
                "Por edição: " + "; ".join(casados_espn) + "."]
    if autores_2a:
        rel += ["", "**Autores dos gols de uma 2ª fonte** (jogos sem autor na RSSSF; mesmo mandante, visitante e placar, e a "
                "conta dos gols fecha): " + "; ".join(autores_2a) + "."]
    if artilheiros_dados:
        rel += ["", "**Artilheiros das fontes (D-75):** " + "; ".join(artilheiros_dados) + "."]
    if datas_wiki_n[0]:
        rel += ["", f"**Datas da Wikipédia em espanhol:** {datas_wiki_n[0]} jogos que a RSSSF e a ESPN deixam sem data ganharam a "
                "da página da edição na Wikipédia (mesmo mandante, visitante e placar; nota na observação)." +
                (f" {datas_wiki_fora[0]} datas da página ficaram de fora: ano fora da edição ou data fora da ordem das fases "
                 "(erro de digitação da Wikipédia; RC5-031)." if datas_wiki_fora[0] else "")]
    if placar_dif:
        rel += ["", f"**Placar diferente da ESPN ({len(placar_dif)} jogos; mesmos clubes, data até 1 dia; decidir com a "
                "Wikipédia em espanhol como 3ª fonte):**", ""] + [f"- {x}" for x in placar_dif]
    if sem_nome_espn:
        rel += ["", "**Nomes da ESPN sem clube (esses jogos não casam):** " +
                ", ".join(f"{n} ({k})" for n, k in sorted(sem_nome_espn.items()))]
    if sem_nome:
        rel += ["", "**Linhas sem clube reconhecido (fora do pacote):**", ""] + [f"- {s}" for s in sem_nome]
    relatorio.write_text("\n".join(rel) + "\n", encoding="utf-8")
    velhas = rsssf_sul.conferir_nao_lidas(copa.linhas_nao_lidas)
    if velhas:
        print(f"  linhas_nao_lidas que não aparecem mais (tirar da lista): {velhas}")
    print(f"{copa.slug}: {len(copa.edicoes)} edições, {len(L['partidas'])} jogos, {len(L['clubes'])} clubes; "
          f"{len(sem_nome)} linhas sem clube")
    for s in sem_nome[:40]:
        print("  sem clube:", s)
    if copa.espn:
        print(f"  ESPN: {sum(int(c.split(': ')[1].split(' ')[0]) for c in casados_espn)} jogos casados, {datas_espn} datas novas, "
              f"{datas_corrigidas} datas e {mandos_corrigidos} mandos trocados; "
              f"{len(sem_nome_espn)} nomes da ESPN sem clube")
