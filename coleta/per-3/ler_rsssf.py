"""Lê os jogos de cada edição da per-3: as páginas da Copa Perú da RSSSF (copaperu06.html a copaperu09.html) e a seção da
Copa Perú / Liga 3 das páginas anuais da per-1 (data/coleta/per-1/rsssf/, só leitura), com o leitor comum (rsssf_sul) e as
regras do leitor da per-2; a Wikipédia em espanhol (wikipedia_jogos.py, wiki_tabelas.py) na edição de 2024.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/per-3/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, PASTA_PER1, Edicao  # noqa: E402

PROMOCAO = wikipedia_jogos.PROMOCAO

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
FASES = [
    # per-3: o mata-mata da Etapa Nacional da Copa Perú ("1/16 Finals", "1/8 Finals", "1/4 Finals", "Repechage")
    (r"^1/16 Finals?\b", "Dezesseis avos de final"), (r"^1/8 Finals?\b", "Oitavas de final"),
    (r"^1/4 Finals?\b", "Quartas de final"), (r"^Repechage\b", "Repescagem"),
    # per-2: a promoção contra o penúltimo da 1ª divisão ("Promotion Playoff", 1998-2001) é a fase "Desempate da promoção"
    (r"^(Promotion(/Relegation)? Play-?off|Liguilla (de )?Promoci[oó]n|Promotion Liguilla|Promotion Final)", PROMOCAO),
    (r"^(Relegation (Group|Round|Liguilla)|Liguilla (de |del |por el )?(No )?Descenso|Final Table \(No descenso\))",
     "Grupo do rebaixamento"),
    (r"^(Second Stage( \(Liguillas?\)| - Liguillas)?|Liguillas)$", "Liguillas"),
    (r"^(Championship (Group|Round|Liguilla)|Liguilla Final(?! Regional)|Final Table \(Liguilla Final\)|Final (Group|Round|Stage)\b|"
     r"Hexagonal|Octogonal|Cuadrangular|Liguilla \[in Lima\]|Liguilla$|"
     r"Descentralised Final)", "Fase final"),   # PE-012: a "Descentralised Final" de 1988 é uma liguilla de 6
    (r"^(First Stage|First Phase|Regular (Season|Stage)|Group Stage)", ""),
    (r"^(Round of 16|Octavos de final)\b", "Oitavas de final"),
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

# per-3 (opção B, aprovada pelo Guilherme em 22/12/2026): da Copa Perú entram só estas fases, as da Etapa Nacional depois
# da primeira fase (a Etapa Regional, as tabelas nacionais de 50 clubes e as fases sem nome ficam de fora); a liguilla da
# promoção contra os clubes da Liga 2 (2018, 2019) também fica de fora
MATA_MATA = {"Repescagem", "Dezesseis avos de final", "Oitavas de final", "Quartas de final", "Pré-semifinal", "Semifinal",
             "Fase final", "Final", "Segunda fase", "Terceira fase", "Liguilla nacional", "Fase preliminar dos playoffs"}

# Apertura e Clausura são edições no Chile: sem torneio do ano dentro da edição
# chi-2: Apertura e Clausura dentro da temporada de um campeão só (2000, 2008, 2009, 2011, 2012, 2013/14, 2015/16) viram
# prefixo da fase ("Apertura", "Apertura: Final"), como na Wikipédia; o "NACIONAL" de 2000 (depois dos grupos do Apertura)
# e a tabela geral voltam ao campeonato. Nas edições que já são um torneio (1997 Apertura e Clausura) o título não conta.
# per-3: a Etapa Regional da Copa Perú (grupos por região, cada um com a sua "Final") é um torneio dentro da edição:
# "Etapa Regional", "Etapa Regional: Final"; a Etapa Nacional (o mata-mata do título) volta ao campeonato
TORNEIOS: list[tuple[str, str]] = [
    (r"^Etapa Regional\b", "Etapa Regional"), (r"^Region(al)?\s+[IVX]+\b", "Etapa Regional"),
    (r"^Phase 1 \(Regional Stage\)", "Etapa Regional"),
]
FECHA = r"^(Etapa Nacional|National Stage|Final Stage|Phase 2)"


# páginas de colunas fixas: (início da coluna do visitante, início da coluna do placar)
COLUNAS: dict[str, tuple[int, int]] = {}


def _arquivo(pagina: str) -> Path:
    proprio = pagina == "perucuphist" or pagina.startswith("copaperu")
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if proprio else PASTA_PER1 / f"{pagina}.html"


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


def _torneios(ls: tuple[str, ...], ini: int, fim: int, extra=()) -> tuple[dict[int, str], dict[int, str]]:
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
        if any(re.search(rx, s, re.I) for rx, _ in [*extra, *FASES]):   # per-3: com as fases da edição (2021)
            ult_fase = i
        if m := re.match(r"^(?:Grupo|Group|Serie)\s+([A-Z])\b(?!\s*\()", s):
            grupo = m.group(1)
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


# per-3 (Copa Perú, páginas copaperu06-09 e as de 2010 em diante): jogo com a data antes e o hífen entre os clubes,
# "Oct 22   Senati F.C. - Mariscal Miller                   1-1"; ida e volta "Nov 04/12  A - B   1-0 / 0-1 (3-1 penalty
# shootout)" (os dois placares do lado do primeiro clube; a volta na casa do segundo, na segunda data)
_MESES = {m: k for k, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
_MESES["set"] = 9
_MES = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Set|Oct|Nov|Dec)"
_DATA_JOGO = re.compile(r"^\s*(" + _MES + r"\s+\d{1,2}(?:\s*/\s*(?:" + _MES + r"\s*)?\d{1,2}){0,2})\s+"
                        r"([^\d\s].*?)\s+-\s+(\S.*?)\s{2,}(\d{1,2})-(\d{1,2})(?:\s*/\s*(\d{1,2})-(\d{1,2}))?\s*(.*)$")
_SEM_JOGO = re.compile(r"^\s*(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Set|Oct|Nov|Dec)\s+\d{1,2}\S*\s+\S.*\s-\s.*\b(not played|postponed)\b",
                       re.I)

# finais de 2006 e 2007: o dia antes do mês e a cidade ("09 Dec  Arequipa   Total Clean - Hijos de Acosvinchos   2-0");
# os pênaltis numa linha à parte, na ordem da linha de cima ("Juan Autich - Sport Aguila   5-4 on penalty-shootout")
_DIA_MES = re.compile(r"^\s*(\d{1,2})\s+(" + _MES + r")\s+(?:[A-Z][^\s-]*(?: [^\s-]+)*\s{2,})?(\S.*?)\s+-\s+(\S.*?)\s{2,}"
                      r"(\d{1,2})-(\d{1,2})\s*(.*)$")
_PEN_LINHA = re.compile(r"^\s+\S.*?\s+-\s+\S.*?\s{2,}(\d{1,2})-(\d{1,2}) on penalt", re.I)
_HIFEN = re.compile(r"^\s*([^\d\s\[(].*?)\s+-\s+(\S.*?)\s{2,}(\d{1,2})-(\d{1,2})\s*(.*)$")


def _datas(txt: str, ano: int) -> list[str]:
    saida, mm, ant = [], None, 0
    for k, parte in enumerate(txt.split("/")):   # "Oct 28/Nov 4", "Nov 04/12"
        m = re.match(r"\s*([A-Za-z]{3})?\s*(\d{1,2})", parte)
        d = int(m.group(2))
        if m.group(1):
            mm = _MESES[m.group(1).lower()]
        elif k and d < ant:   # "Nov 30/04": a volta já no mês seguinte
            mm = mm % 12 + 1
        ant = d
        saida.append(f"{ano:04d}-{mm:02d}-{d:02d}")
    return saida


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        trecho = [""] * ini + list(ls[ini:fim])   # mantém o número da linha da página
        meta = {}
        for k in range(ini, fim):
            # sigla com pontos no começo da linha ('A.D.T. "B"   3-0 Dep. Municipal Pangoa', Liga 3): o leitor comum a toma
            # por título; sai sem os pontos ("ADT")
            # (e depois do placar: 'Deportivo Ucrania   2-1 A.D.T. "B"', que perdia o visitante)
            trecho[k] = re.sub(r"^((?:[A-Z]\.){2,}[A-Z]?\.?)(?=\s)", lambda m: m.group(1).replace(".", ""), trecho[k])
            trecho[k] = re.sub(r"(\d-\d\s+)((?:[A-Z]\.){2,}[A-Z]?\.?)(?=\s)",
                               lambda m: m.group(1) + m.group(2).replace(".", ""), trecho[k])
            if _SEM_JOGO.match(trecho[k]):
                trecho[k] = ""
                continue
            if (pl := _PEN_LINHA.match(trecho[k])) and meta:
                meta[max(meta)]["pen"] = (int(pl.group(1)), int(pl.group(2)))
                meta[max(meta)]["nota"] = (meta[max(meta)]["nota"] + " " + trecho[k].strip()).strip()
                trecho[k] = ""
                continue
            if d := _DIA_MES.match(trecho[k]):
                trecho[k] = f"{d.group(3).strip()}  {d.group(5)}-{d.group(6)}  {d.group(4).strip()}"
                meta[k] = {"data": f"{e.ano_inicio:04d}-{_MESES[d.group(2).lower()]:02d}-{int(d.group(1)):02d}", "wo": False,
                           "nota": d.group(7).strip() if not d.group(7).startswith("[") else "", "volta": None,
                           "pen": None, "awd": None}
                if d.group(7).startswith("["):   # os autores dos gols ficam na linha, para o leitor comum
                    trecho[k] += "  " + d.group(7)
                continue
            if not re.match(r"^\s*(\d|" + _MES + ")", trecho[k]) and (h := _HIFEN.match(trecho[k])):
                trecho[k] = f"{h.group(1)}  {h.group(3)}-{h.group(4)}  {h.group(2)}  {h.group(5)}".rstrip()
                if ls[k][:1].isspace() and meta:   # 2008: o jogo do mesmo dia, sem a data, embaixo do primeiro
                    meta[k] = {**meta[max(meta)], "volta": None, "pen": None, "awd": None, "wo": False, "nota": ""}
                continue
            if m := _DATA_JOGO.match(trecho[k]):
                a_, b_, resto = m.group(2).strip(), m.group(3).strip(), m.group(8) or ""
                datas = _datas(m.group(1), e.ano_inicio)
                pen = (re.search(r"\((\d{1,2})-(\d{1,2}) penalt", resto, re.I)
                       or re.search(r"(?<![\d-])(\d{1,2})-(\d{1,2})p\b", resto))   # 2021: "0-0 2-4p", "[5-3p]"
                awd = re.search(r"\[Awd (\d{1,2})-(\d{1,2})\]", resto)   # 2021: "0-0 5-6p [Awd 3-0]"
                # PER3-002 (parecer de 23/12/2026, parte 2b): a chamada "[n]" cuja nota, logo abaixo, diz "[n] Second leg
                # awarded a-b" (2019, Miguel Grau x FC Carlos Stein): a volta foi dada pela federação, com o placar do lado
                # do primeiro clube, como os placares da linha; a chamada sai da observação (o leitor comum a punha crua)
                awd_v = None
                for cham in re.findall(r"\[(\d)\]", resto):
                    nt = next((mn for q in range(k + 1, min(fim, k + 40))
                               if (mn := re.match(r"^\s*\[" + cham + r"\]\s+Second leg awarded (\d{1,2})-(\d{1,2})", ls[q]))), None)
                    if nt and m.group(6):
                        awd_v = (int(nt.group(1)), int(nt.group(2)))
                        resto = resto.replace(f"[{cham}]", "").strip()
                trecho[k] = f"{a_}  {m.group(4)}-{m.group(5)}  {b_}"
                meta[k] = {"data": datas[0], "wo": bool(re.search(r"walk-?over", resto, re.I)), "nota": re.sub(r"\s{2,}", " ", resto).strip(),
                           "volta": (b_, a_, int(m.group(7)), int(m.group(6)), datas[1] if len(datas) > 1 else None)
                           if m.group(6) else None,
                           "pen": (int(pen.group(1)), int(pen.group(2))) if pen else None,
                           "awd": (int(awd.group(1)), int(awd.group(2))) if awd else None, "awd_v": awd_v}
        j, t = rsssf_sul.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)
        for x in [x for x in j if x.linha in meta]:
            mt = meta[x.linha]
            x.data = mt["data"]
            # ida e volta: a nota do fim da linha (pênaltis, chamadas) é da volta, onde a série se decide
            x.nota = "; ".join(n for n in (x.nota, "" if mt["volta"] else mt["nota"]) if n)
            if mt["wo"] and x.gm is not None:   # "[won by walk-over]": o placar é o dado pela federação
                x.especial, x.gm_of, x.gv_of, x.gm, x.gv = "awd", x.gm, x.gv, None, None
            if mt["awd"]:   # jogado e depois dado pela federação: fica o placar do campo e o oficial
                x.especial, (x.gm_of, x.gv_of) = "awd", mt["awd"]
                x.nota = "; ".join(n for n in (x.nota, "awarded {}-{}".format(*mt["awd"])) if n)
            if mt["volta"]:
                casa, fora, gm, gv, dv = mt["volta"]
                v = rsssf_sul.Jogo(x.linha, casa, fora, gm, gv, None, dv, x.secao, x.fase, x.grupo, "",
                                   "; ".join(n for n in ("ida e volta numa linha só; mando da volta presumido",
                                                         re.sub(r"\[Awd \d+-\d+\]", "", mt["nota"]).strip()) if n),
                                   None, texto=x.texto)
                if mt.get("awd_v"):   # PER3-002: volta dada pela federação (placar do lado do primeiro clube): fica o do campo
                    v.especial, (v.gm_of, v.gv_of) = "awd", (mt["awd_v"][1], mt["awd_v"][0])
                    v.nota = "; ".join(n for n in (v.nota, "volta dada {}-{} pela federação (nota da página)".format(
                        mt["awd_v"][1], mt["awd_v"][0])) if n)
                if mt["pen"]:   # os pênaltis do lado do primeiro clube, depois da volta
                    v.pen_m, v.pen_v = mt["pen"][1], mt["pen"][0]
                j.append(v)
            elif mt["pen"] and mt["awd"]:   # PER3-010 (parte 2b): "0-0 5-6p [Awd 3-0]": vale o placar dado, sem pênaltis
                x.nota = "; ".join(n for n in (x.nota, "pênaltis em campo {}-{}".format(*mt["pen"])) if n)
            elif mt["pen"]:
                x.pen_m, x.pen_v = mt["pen"]
        tor, gru, velha = _torneios(ls, ini, fim, e.fases)
        if re.search(r"(Apertura|Clausura)$", e.temporada):   # a edição já é o torneio: o título não vira fase
            tor = {}
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            _vitoria_dada(x)
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            if not x.grupo and gru.get(x.linha) and x.fase in ("Intermedio", "Clasificatorio", ""):
                x.grupo = gru[x.linha]
        for x in t:
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:   # página que só tem as tabelas
        ls = linhas(pagina)
        tabelas += rsssf_sul.ler([""] * ini + list(ls[ini:fim]), e.ano_inicio, e.ano_fim, fases=e.fases + FASES)[1]
    if e.wiki is not None:   # jogos e tabelas da Wikipédia (mais de 30 linhas não é classificação)
        wj = wikipedia_jogos.jogos(e.wiki)
        wt = [t for t in wiki_tabelas.tabelas(e.wiki) if len(t.linhas) <= 30]
        if e.trechos and e.wiki_fases == "*":   # a Wikipédia é a base; da RSSSF, só as fases que ela não tem
            # (e sem o jogo que a Wikipédia já traz com outro nome de fase: mesmos clubes e mesmo placar, 2015/16)
            from clubes_per3 import clube
            par = lambda x: (clube(x.mandante, e.ano_inicio), clube(x.visitante, e.ano_inicio), x.gm, x.gv)
            fw, ja = {x.fase for x in wj}, {par(x) for x in wj}
            jogos = [x for x in jogos if x.fase not in fw and par(x) not in ja] + wj
            tabelas += wt
        elif e.trechos:   # as fases de wiki_fases vêm só da Wikipédia (as da página saem)
            wf = e.wiki_fases or set()
            jogos = [x for x in jogos if x.fase not in wf] + [x for x in wj if x.fase in wf]
            # per-3 (2026): as tabelas dessas fases também só da Wikipédia (as da RSSSF são da metade da fase)
            tabelas = [t for t in tabelas if t.fase not in wf] + [t for t in wt if t.fase in wf]
        else:
            jogos += wj
            tabelas += wt
    if e.nome_oficial.startswith("Copa Perú"):   # opção B: só o mata-mata da Etapa Nacional (e a fase final)
        jogos = [x for x in jogos if x.fase in MATA_MATA]
        tabelas = [t for t in tabelas if t.fase in MATA_MATA]
    return jogos, tabelas


def ranking(e: Edicao) -> list[tuple[int, str, str]]:
    """(Não usado: a RSSSF não traz "Final Ranking" da 2ª divisão chilena.)"""
    return []


def _lista() -> list[tuple[str, str]]:
    """perucuphist.html, "List of Winners": [(ano, campeão)] de 2006 a 2024, sem a cidade entre parênteses ("2006   Total
    Clean (Arequipa  Arequipa)" -> "Total Clean"); "[Not held]" sai."""
    saida, dentro = [], False
    for l in linhas("perucuphist"):
        if re.match(r"^\s*List of Winners", l):
            dentro = True
            continue
        if dentro and re.match(r"^\s*Notes:", l):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", l) if dentro else None
        if m and 2006 <= int(m.group(1)) <= 2024 and not re.search(r"(?i)not held|no champion", m.group(2)):
            saida.append((m.group(1), re.sub(r"\s*\(.*$", "", m.group(2)).strip()))
    return saida


def campeoes() -> dict[str, str]:
    """Copa Perú (2006-2024): a lista da RSSSF; Liga 3 (2025, 2026): a ficha da Wikipédia em espanhol (campeoes_wiki)."""
    from campeoes_wiki import campeoes as cw
    saida = dict(_lista())
    for t, c in cw().items():
        saida.setdefault(t, c)
    saida.update({e.temporada: e.campeao_rsssf for e in EDICOES if e.campeao_rsssf})
    return saida


def vices() -> dict[str, str]:
    """O vice da ficha da Wikipédia em espanhol (a lista da RSSSF não tem vice)."""
    from campeoes_wiki import vices as vw
    return dict(vw())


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
