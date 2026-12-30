"""Lê os jogos de cada edição da bol-2: trechos da etapa nacional da 2ª divisão ("Copa Simón Bolívar", "Nacional B") das
páginas anuais da RSSSF (data/coleta/bol-1/rsssf/, só leitura) com o leitor comum (rsssf_sul) e o mecanismo do leitor da
per-2 (torneios do ano como prefixo; Wikipédia como base com wiki_fases "*").

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/bol-2/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(AQUI))
import rsssf_sul  # noqa: E402
import wiki_tabelas  # noqa: E402
import wikipedia_jogos  # noqa: E402
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, PASTA_BOL1, Edicao  # noqa: E402

PROMOCAO = wikipedia_jogos.PROMOCAO

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
FASES = [
    # per-2: a promoção contra o penúltimo da 1ª divisão ("Promotion Playoff", 1998-2001) é a fase "Desempate da promoção"
    (r"^(Promotion(/Relegation)? Play-?off|Liguilla (de )?Promoci[oó]n|Promotion Liguilla|Promotion Final)", PROMOCAO),
    (r"^(Relegation (Group|Round|Liguilla)|Liguilla (de |del |por el )?(No )?Descenso|Final Table \(No descenso\))",
     "Grupo do rebaixamento"),
    (r"^(Second Stage( \(Liguillas?\)| - Liguillas)?|Liguillas)$", "Liguillas"),
    (r"^(Championship (Group|Round|Liguilla)|Liguilla Final(?! Regional)|Final Table \(Liguilla Final\)|Final (Group|Round|Stage)\b|"
     r"Hexagonal|Octogonal|Cuadrangular|Liguilla \[in Lima\]|Liguilla$|"
     r"Descentralised Final)", "Fase final"),   # PE-012: a "Descentralised Final" de 1988 é uma liguilla de 6
    # bol-2: as rodadas eliminatórias de 1998-2000 ("First/Second/Third Round", com os melhores perdedores) e a "Second
    # Phase" de 2009 (antes das semifinais)
    # 2020-2025: "Segunda Fase" (mata-mata em 2020 e 2021, grupos depois) e "Tercera Fase" (o mata-mata final)
    (r"^(Second (Round|Phase)|Segunda Fase)\b", "Segunda fase"),
    (r"^(Third Round|Tercera Fase)\b", "Terceira fase"),
    (r"^(First Stage|First Phase|First Round|Regular (Season|Stage)|Group Stage)", ""),
    (r"^(Round of 16|Octavos de final|1/8 Finals?)(?=\s|$)", "Oitavas de final"),
    (r"^(Quarter[- ]?finals?|Cuartos de final)\b", "Quartas de final"),
    (r"^(Regional Tournament\s*[-–]\s*)?(Semi[- ]?finals?|Championship Semifinals?)\b", "Semifinal"),
    (r"^Playoffs?$", "Semifinal"),   # "Playoffs" abre as semifinais (2015 em diante)
    (r"^(Regional Tournament\s*[-–]\s*Final|Final(?!\s*(Table|Tournament|Group|Standing|phase|stage|Aggregate|Tables))|"
     r"Championship (Final|Match)|National (Final|Championship Playoff)|Finals$)", "Final"),
    (r"^((Apertura|Clausura) Playoff|Championship [Pp]layoffs?|Definition Playoff|First place playoff|"
     r"Regional Championship (playoff|Match)|Playoff Regional Final|Extra match|Desempate|"
     r"(Apertura|Clausura) (Championship Playoff|Final)|Phase \d Final)", "Desempate do título"),
    (r"^(Second [Pp]lace [Pp]layoffs?|National Second Place Playoffs|Third Place)", "Desempate do 2º lugar"),
    (r"^(Relegation [Pp]lay-?offs?)", "Desempate do rebaixamento"),
    (r"^(Repechaje|Repesca|Qualification Playoffs)", "Repechaje"),
]

# fases de um trecho só (página, linha inicial): 2024, os mata-matas dentro das ligas departamentais da 1ª etapa
# ("Semifinals", "Third Place Match", "Final" de Cochabamba, La Paz, Potosí e Tarija) não são os da etapa nacional.
# BOL2-002 (25/12/2026): "Mata-mata departamental" (era "Desempate departamental"): é fase da 1ª etapa, que conta na
# campanha de todos os clubes dela (como a "Quadrangular departamental" de 2026), e não desempate
FASES_TRECHO: dict[tuple[str, int], list[tuple[str, str]]] = {
    ("bol2024", 1117): [(r"^(Semifinals|Final(\s*\[[^\]]*\])?$|Third Place)", "Mata-mata departamental"),
                        (r"^Grupo \d", "")],   # o grupo do departamento seguinte volta à 1ª etapa
}

# Apertura e Clausura são edições no Chile: sem torneio do ano dentro da edição
# chi-2: Apertura e Clausura dentro da temporada de um campeão só (2000, 2008, 2009, 2011, 2012, 2013/14, 2015/16) viram
# prefixo da fase ("Apertura", "Apertura: Final"), como na Wikipédia; o "NACIONAL" de 2000 (depois dos grupos do Apertura)
# e a tabela geral voltam ao campeonato. Nas edições que já são um torneio (1997 Apertura e Clausura) o título não conta.
TORNEIOS: list[tuple[str, str]] = [
    (r"^(Regional (Tournament|\d{4})|Regional I( Tournament.*)?|Liguilla Final Regional I)$", "Regional"),
    (r"^(Regional II|Liguilla Final Regional II)$", "Regional II"),
    (r"^(Torneo |First Stage \()?Apertura( Tournament| \d{4})?\)?$", "Apertura"),
    (r"^(Torneo |Second Stage \()?Clausura( Tournament| \d{4})?\)?$", "Clausura"),
    (r"^Torneo de Verano$", "Torneo de Verano"),
    (r"^Phase 1$", "Fase 1"),
    (r"^Phase 2$", "Fase 2"),
]
# título que volta ao campeonato (fim do torneio em vigor)
FECHA = (r"^(Decentrali[sz]ed Tournament|Descentrali[sz]ed Tournament|Descentralizado Tournament|Campeonato Descentralizado|"
         r"Aggregate|Agreggate|Combined Table|Overall Table|Tabla Anual|Playoffs$|Championship (Playoff|Final|Match)|"
         r"National (Final|Championship)|Finals$|Final$|Descentralised Final|Liguillas$|Second Stage)")


# páginas de colunas fixas: (início da coluna do visitante, início da coluna do placar)
COLUNAS: dict[str, tuple[int, int]] = {}


def _arquivo(pagina: str) -> Path:
    return PASTA_BOL1 / f"{pagina}.html"   # (a lista de campeões, bolcuphist.html, também está na pasta da bol-1)


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo)."""
    from explicacoes import CONSERTA_TEXTO
    # travessão no placar ("2–0") em parte das páginas: vira hífen
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_sul.texto(_arquivo(pagina))]
    if pagina in COLUNAS:   # colunas fixas com um espaço só entre os times ("Defensor Sporting Wanderers   1-1")
        a, b = COLUNAS[pagina]
        for k, l in enumerate(ls):
            if len(l) > b and re.search(r"\s\d{1,2}-\d{1,2}\s*$", l) and l[a - 1] == " " and l[a] != " " and not rsssf_sul.linha_tabela(l):
                ls[k] = f"{l[:a].rstrip()}  {l[a:b].rstrip()}  {l[b:].strip()}"
    if pagina in COM_BONUS:
        ls = [_bonus(l) for l in ls]
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = ls[n].replace(antes, depois)
    return tuple(ls)


# CH-001: tabelas com a coluna de bônus (Copa Polla Gol, pênaltis) antes dos pontos ("63-22  2  48") ou antes dos gols
# ("6  3  1  2  1  12- 6  9"): o leitor comum tomava o bônus por pontos ou por gols. O bônus vai para uma nota no fim
# da linha ("[bônus 2]"); os pontos da tabela já o incluem (e a classificação leva a diferença como ajuste)
COM_BONUS: set[str] = set()   # (chi-1: tabelas com a coluna de bônus da Copa Polla; o Peru não tem)
_COL_A = re.compile(r"^(\s*\d+\..*?\s)(\d+)(\s+)(\d+)(\s+)(\d+)(\s+)(\d+)(\s+)(\d+-\s*\d+)\s+(\d{1,2})\s+(\d{1,3})(?=\s|$)(.*)$")
_COL_B = re.compile(r"^(\s*\d+\..*?\s)(\d+)(\s+)(\d+)(\s+)(\d+)(\s+)(\d+)\s+(\d{1,2})\s+(\d+-\s*\d+)\s+(\d{1,3})(?=\s|$)(.*)$")


def _bonus(l: str) -> str:
    for rx in (_COL_A, _COL_B):
        if (m := rx.match(l)) and int(m.group(4)) + int(m.group(6)) + int(m.group(8)) == int(m.group(2)):
            g = m.groups()
            gols, bonus, pts = (g[9], g[10], g[11]) if rx is _COL_A else (g[9], g[8], g[10])
            if int(pts) >= int(bonus):
                return f"{''.join(g[:8])}  {gols}  {pts}{g[-1]} [bônus {bonus}]"
    return l


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do primeiro jogo do trecho, que abre outra competição."""
    viu_jogo = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if not viu_jogo:
            viu_jogo = bool(rsssf_sul._jogo(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


# ida e volta numa linha só ("Atlético Pompeya (Beni)   3-1 3-0 Vaca Diez (Pando)   [3-2 pen]", 1998 e 1999): os gols do
# primeiro clube vêm primeiro nos dois placares e nos pênaltis; a volta é na casa do segundo. "17-1 w/o": a volta não houve
_IDA_VOLTA = re.compile(r"^(\S.*?)\s+(\d{1,2})-(\d{1,2})\s+(?:(\d{1,2})-(\d{1,2})|(w/o))\s+([^\d\s\[].*?)(\s+\[.*)?\s*\.?\s*$")
# datas das duas pernas: no título da fase ("First Round [Oct 10 and 17]") ou no colchete da linha ("[1st leg Oct 4]",
# "[2nd leg Oct 10]", "[Oct 31 and Nov 7]")
_DUAS_DATAS = re.compile(r"\b([A-Z][a-z]{2})\s+(\d{1,2})\s+and\s+(?:([A-Z][a-z]{2})\s+)?(\d{1,2})\b")
# linha de nota que o leitor tomava por jogo ("Iberoamericana win 7-3 on aggregate and remain at 1st level")
_NOTA_AGREGADO = re.compile(r"\b(win|wins|won|promoted)\b.*\baggregate\b", re.I)


def _data(e: Edicao, mes: str, dia: str) -> str | None:
    md = rsssf_sul.achar_data(f"{mes} {dia}")
    return f"{e.ano_inicio}-{md[0]:02d}-{md[1]:02d}" if md else None


def _datas_pernas(e: Edicao, s: str) -> tuple[str | None, str | None]:
    if m := _DUAS_DATAS.search(s):
        return _data(e, m.group(1), m.group(2)), _data(e, m.group(3) or m.group(1), m.group(4))
    return None, None


def _ida_volta(e: Edicao, ls: tuple[str, ...], ini: int, fim: int) -> tuple[list[str], dict[int, tuple]]:
    """Trecho com cada linha de ida e volta reduzida à ida, e {linha: (volta, data da ida, nota)}."""
    trecho, voltas = [""] * ini, {}
    titulo = (None, None)
    for i in range(ini, fim):
        l = ls[i]
        if _NOTA_AGREGADO.search(l):
            trecho.append("")
            continue
        m = _IDA_VOLTA.match(l)
        if not m:
            if l.strip() and not rsssf_sul._jogo(l):
                titulo = _datas_pernas(e, l) if _DUAS_DATAS.search(l) else (titulo if l.strip().startswith(("[", "(")) else (None, None))
            trecho.append(l)
            continue
        # 1999: "Municipal (Potosi, PO)": a sigla da província sai (com a vírgula, o leitor comum não lê o jogo)
        a, b = (re.sub(r"\(([^,()]+),\s*[A-Z]{2}\)", r"(\1)", x.strip()) for x in (m.group(1), m.group(7)))
        nota = (m.group(8) or "").strip().strip("[]")
        trecho.append(f"{a}  {m.group(2)}-{m.group(3)}  {b}")
        d_ida, d_volta = titulo
        if (n1 := re.search(r"1st leg ([A-Z][a-z]{2}) (\d{1,2})", nota)):
            d_ida = _data(e, n1.group(1), n1.group(2))
        if (n2 := re.search(r"2nd leg ([A-Z][a-z]{2}) (\d{1,2})", nota)):
            d_volta = _data(e, n2.group(1), n2.group(2))
        if _DUAS_DATAS.search(nota):
            d_ida, d_volta = _datas_pernas(e, nota)
        if m.group(6):   # "w/o" na volta: o segundo clube não se apresentou; a volta não entra como jogo
            voltas[i] = (None, d_ida, f"volta: W.O. a favor de {a} (não entra como jogo)")
            continue
        pen = re.search(r"(\d{1,2})-(\d{1,2}) pen", nota)
        volta = rsssf_sul.Jogo(i, b, a, int(m.group(5)), int(m.group(4)), None, d_volta, "", "", "", "",
                               "ida e volta numa linha só; mando da volta presumido", None,
                               pen_m=int(pen.group(2)) if pen else None, pen_v=int(pen.group(1)) if pen else None,
                               texto=l.strip())
        voltas[i] = (volta, d_ida, "ida e volta numa linha só")
    return trecho, voltas


def _torneios(ls: tuple[str, ...], ini: int, fim: int) -> tuple[dict[int, str], dict[int, str]]:
    """Por linha: o torneio em vigor ("" = campeonato) e o grupo marcado em "Grupo A [May 27]"."""
    """Por linha: o torneio em vigor ("" = campeonato), o grupo marcado em "Grupo A [May 27]" e se a fase de mata-mata
    lida antes (uma "Final" do Intermedio) ficou velha: título de fase anterior ao começo do torneio em vigor."""
    torneio, grupo = "", ""
    ini_t, ult_fase = -1, -1
    por_linha, grupos, velha = {}, {}, {}
    for i in range(ini, fim):
        s = ls[i].strip()
        if re.match(FECHA, s, re.I):
            torneio, grupo, ini_t = "", "", i
        else:
            for rx, nome in TORNEIOS:
                if re.match(rx, s, re.I):
                    torneio, grupo, ini_t = nome, "", i
                    break
        if any(re.search(rx, s, re.I) for rx, _ in FASES):
            ult_fase = i
        # bol-2: "Group A (all matches in La Paz ...)", "Group 1 (in Trinidad, Beni)", "Serie A" também
        if m := re.match(r"^(?:Grupo|Group|Serie)\s+([A-Z1-9][A-Z1-9]?)\b", s):   # ("Grupo 2A", "Grupo A1" também)
            grupo = m.group(1)
        elif re.match(r"^(Quarter|Semi|Final$|Second (Round|Phase|Stage)|Third Round|Promotion|Segunda Fase|Tercera Fase|1/8)",
                      s, re.I):
            grupo = ""
        por_linha[i], grupos[i], velha[i] = torneio, grupo, ult_fase < ini_t
    return por_linha, grupos, velha


def _vitoria_dada(x: rsssf_sul.Jogo) -> None:
    """"[awarded 1-1 win to Progreso because ...; goals stood]": pontos para um lado, os gols do campo contam na tabela.
    Vira W.O. (wo_m/wo_v) com o placar de campo, como a tabela conta."""
    if x.gm_of is None and x.especial == "awd" and (m := re.match(r"^\s*(\d{1,2})\s*-\s*(\d{1,2}) to \w", x.nota)):
        x.gm_of, x.gv_of = int(m.group(1)), int(m.group(2))   # "Sud América Awd Wanderers [0-2 to Wanderers]"
        return
    if re.search(r"award(ed)? of (a )?win to .{2,40}? annulled", x.nota, re.I):   # a decisão caiu: vale o placar de campo
        x.especial = "" if x.gm is not None else x.especial
        return
    m = re.search(r"(?:awarded (?:(\d{1,2})\s*-\s*(\d{1,2}) )?(?:a )?win to|win awarded to)\s+(.+?)"
                  r"(?:\s+(?:as|because|since|for|after|due|with)\b|\s*\(|[;,.\]]|$)", x.nota, re.I)
    if not m:
        return
    quem = rsssf_sul.chave(m.group(3)).split()
    casa = bool(quem) and quem[0] in rsssf_sul.chave(x.mandante).split()
    fora = bool(quem) and quem[0] in rsssf_sul.chave(x.visitante).split()
    if casa == fora:
        return
    if m.group(1):
        x.gm, x.gv = int(m.group(1)), int(m.group(2))
    elif x.gm is None and (mo := re.search(r"originally (\d{1,2})\s*-\s*(\d{1,2})", x.nota, re.I)):
        x.gm, x.gv = int(mo.group(1)), int(mo.group(2))
    x.gm_of = x.gv_of = None
    x.especial = "wo_m" if casa else "wo_v"


def _fase(base: str, torneio: str) -> str:
    """Fase dentro do torneio do ano, como nas edições da Wikipédia: "Apertura", "Apertura: Final"."""
    if not torneio:
        return base
    return torneio if base == "" else f"{torneio}: {base}"


# nome genérico (vários clubes com ele) que a tabela da RSSSF escreve com o departamento na nota ("Universitario ... [Tarija]",
# "Municipal ... (Potosí)"): o departamento vai para o nome
_GENERICO = re.compile(r"(Universitario|Municipal|Independiente|Nacional|Universidad|Libertad|Stormers)")
_NOTA_DEPTO = re.compile(r"[\[(]([A-ZÁÉÍÓÚ][^\])\d]*)[\])]")


def _contexto(e: Edicao, jogos: list[rsssf_sul.Jogo], tabelas: list[rsssf_sul.Tabela]) -> None:
    """Nomes genéricos com o departamento: pelo grupo ou pela fase (clubes_bol2.CONTEXTO) e pela nota da tabela."""
    from clubes_bol2 import contexto
    for x in jogos:
        x.mandante = contexto(e.temporada, x.grupo or x.fase, x.mandante)
        x.visitante = contexto(e.temporada, x.grupo or x.fase, x.visitante)
    for t in tabelas:
        for r in t.linhas:
            n = contexto(e.temporada, t.grupo or t.fase, r["nome"])
            if _GENERICO.fullmatch(n) and (m := _NOTA_DEPTO.search(r.get("obs") or "") or
                                           _NOTA_DEPTO.search(f"({r['cidade']})" if r.get("cidade") else "")):
                n = f"{n} ({m.group(1).strip()})"
            r["nome"] = n


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        trecho, voltas = _ida_volta(e, ls, ini, fim)   # mantém o número da linha da página
        j, t = rsssf_sul.ler(trecho, e.ano_inicio, e.ano_fim, fases=FASES_TRECHO.get((pagina, ini), []) + e.fases + FASES)
        for x in [x for x in j if x.linha in voltas]:
            volta, d_ida, nota = voltas[x.linha]
            x.data, x.data_intervalo, x.data_volta = d_ida, False, None
            x.nota = (x.nota + "; " + nota).strip("; ")
            if volta is not None:
                volta.secao, volta.fase, volta.grupo, volta.rodada = x.secao, x.fase, x.grupo, x.rodada
                j.append(volta)
        j.sort(key=lambda x: x.linha)
        tor, gru, velha = _torneios(ls, ini, fim)
        if re.search(r"(Apertura|Clausura)$", e.temporada):   # a edição já é o torneio: o título não vira fase
            tor = {}
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            _vitoria_dada(x)
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            if gru.get(x.linha) and x.fase == "":   # bol-2: o grupo do título vale (o leitor comum herdava o de cima)
                x.grupo = gru[x.linha]
        for x in t:
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            if gru.get(x.linha) and x.fase in ("", "Segunda fase"):   # bol-2: o grupo do título vale também nas tabelas
                x.grupo = gru[x.linha]
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:   # página que só tem as tabelas
        ls = linhas(pagina)
        tabelas += rsssf_sul.ler([""] * ini + list(ls[ini:fim]), e.ano_inicio, e.ano_fim, fases=e.fases + FASES)[1]
    _contexto(e, jogos, tabelas)
    if e.wiki is not None:   # jogos e tabelas da Wikipédia (mais de 30 linhas não é classificação)
        wj = wikipedia_jogos.jogos(e.wiki)
        wt = [t for t in wiki_tabelas.tabelas(e.wiki) if len(t.linhas) <= 30]
        _contexto(e, wj, wt)
        if e.trechos and e.wiki_fases == "*":   # a Wikipédia é a base; da RSSSF, só as fases que ela não tem
            # (e sem o jogo que a Wikipédia já traz com outro nome de fase: mesmos clubes e mesmo placar, 2015/16)
            from clubes_bol2 import clube
            par = lambda x: (clube(x.mandante, e.ano_inicio), clube(x.visitante, e.ano_inicio), x.gm, x.gv)
            # bol-2: em cada fase fica a fonte com mais jogos (2020-2025: a RSSSF tem os grupos e a Wikipédia, o mata-mata)
            from collections import Counter
            cw, cr = Counter(x.fase for x in wj), Counter(x.fase for x in jogos)
            fw = {f for f in cw if cw[f] >= cr.get(f, 0)}
            wj = [x for x in wj if x.fase in fw]
            # RC5-464 (30/12/2026): com as duas datas, o mesmo jogo é o de data igual; 2020: a ida da Segunda Fase
            # "Fancesa 3-1 Real Tomayapo" de 25/11 (bol2020:653) saía por ter os mesmos clubes e o mesmo placar da ida da
            # semifinal da Wikipédia (16/12)
            ja = {(par(x), x.data) for x in wj}
            ja_sem_data = {par(x) for x in wj}
            jogos = [x for x in jogos if x.fase not in fw and
                     ((par(x), x.data) not in ja if x.data and all(y.data for y in wj if par(y) == par(x))
                      else par(x) not in ja_sem_data)] + wj
            tabelas += wt
        elif e.trechos:   # as fases de wiki_fases vêm só da Wikipédia (as da página saem)
            wf = e.wiki_fases or set()
            jogos = [x for x in jogos if x.fase not in wf] + [x for x in wj if x.fase in wf]
            tabelas += [t for t in wt if t.fase in wf]
        else:
            jogos += wj
            tabelas += wt
    return jogos, tabelas


def ranking(e: Edicao) -> list[tuple[int, str, str]]:
    """(Não usado: a RSSSF não traz "Final Ranking" da 2ª divisão chilena.)"""
    return []


def _lista() -> list[tuple[str, str, str]]:
    """bolcuphist.html: [(temporada, campeão, vice)] da "second division championship" da Copa Simón Bolívar (1989-2010,
    2016/17 a 2025) e da "Nacional B 2011-16"; os placares das finais entre o campeão e o vice saem."""
    saida = []
    bloco = ""
    for l in linhas("bolcuphist"):
        s = l.strip()
        if re.match(r"^second division championship", s):
            bloco = "csb"
            continue
        if re.match(r"^Nacional B 2011", s):
            bloco = "nb"
            continue
        if re.match(r"^(Copa Bolivia|Copa Aerosur|NB:)", s):
            bloco = "" if not s.startswith("NB:") else bloco
            continue
        if not bloco:
            continue
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*)$", s)
        if not m or re.search(r"not held", s):
            continue
        resto = re.sub(r"\s*\[[^\]]*\]\s*$", "", m.group(2))
        resto = re.sub(r"(?<=\s)(?:\d{1,2}-\d{1,2}|w/o)(?=\s|$)", " ", resto)   # os placares das finais saem
        partes = [x for x in re.split(r"\s{2,}", resto) if x.strip()]
        if partes:
            saida.append((m.group(1), partes[0].strip(), partes[1].strip() if len(partes) > 1 else ""))
    return saida


def campeoes() -> dict[str, str]:
    return {t: c for t, c, _ in _lista()}


def vices() -> dict[str, str]:
    return {t: v for t, _, v in _lista() if v}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for e in EDICOES:
        if alvo and e.temporada not in alvo:
            continue
        js, ts = ler(e)
        fases = {}
        for j in js:
            fases[j.fase] = fases.get(j.fase, 0) + 1
        print(f"{e.temporada:16s} {len(js):4d} jogos  {len(ts):2d} tabelas  fases {fases}")
