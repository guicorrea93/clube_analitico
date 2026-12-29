"""Lê os jogos de cada edição da chi-3: trechos da seção do 3º nível ("Third Division", "Third Level", "Tercera División A")
das páginas anuais da RSSSF (data/coleta/chi-1/rsssf/, só leitura) com o leitor comum (rsssf_sul) e as regras do leitor da
chi-2 (as mesmas páginas: coluna de bônus, vitória dada); a Wikipédia em espanhol (wikipedia_jogos.py, wiki_tabelas.py) nas
edições sem a RSSSF (1983-1993, quase só as tabelas; a Segunda División Profesional, de 2012 em diante).

Com trechos e Wikipédia na mesma edição: wiki_fases = conjunto de fases que vêm só da Wikipédia; "*" = a Wikipédia é a base
e da página da RSSSF ficam só as fases que a Wikipédia não tem.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/chi-3/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, PASTA_CHI1, Edicao  # noqa: E402

PROMOCAO = wikipedia_jogos.PROMOCAO

# fases reconhecidas pelo título (a primeira é a fase de partida); vale para todas as edições
FASES = [
    # chi-2: a promoção contra clubes da 1ª divisão ("Promotion/Relegation Playoff", "Promotion Playoff", "Liguilla de
    # Promoción") é a fase "Desempate da promoção"
    (r"^(Promotion(/Relegation)? Play-?off|Liguilla (de )?Promoci[oó]n|Promotion Liguilla|Promotion Final)", PROMOCAO),
    # chi-2: o grupo do acesso depois da primeira fase (1968) e as etapas de 2009 a 2011 (zonas, depois a etapa nacional)
    (r"^Promotion Group", "Fase final"), (r"^Regional Stage$", ""), (r"^National Stage", "Segunda fase"),
    # campeonatos em duas fases: grupo do título e grupo do rebaixamento depois da fase de todos contra todos
    (r"^(Relegation (Group|Round|Liguilla)|Liguilla (de |del |por el )?Descenso|Grupo de Descenso)", "Grupo do rebaixamento"),
    (r"^(Second Stage|Second Phase)\b", "Segunda fase"),
    (r"^(Third Stage|Third Phase)\b", "Terceira fase"),
    (r"^(Championship (Group|Round|Liguilla)|Liguilla (Final|del Campe[oó]n|de Campeonato|por el T[ií]tulo)|"
     r"Final (Group|Round|Stage|Phase)|Hexagonal|Octagonal|Cuadrangular)", "Fase final"),
    (r"^(First Stage|First Phase|Regular (Season|Stage))", ""),
    (r"^(Tabla Anual Playoff|Annual Table Playoff)", "Desempate da tabela anual"),
    (r"^(Round of 16|Octavos de final)\b", "Oitavas de final"),
    (r"^(Quarter[- ]?finals?|Cuartos de final)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?|Championship Semifinals?)\b", "Semifinal"),
    (r"^(Final(?!\s*(Table|Tournament|Group|Standing|phase|stage|de la Liga))|Championship Final|Final de la Liga|Third and Final Match)",
     "Final"),
    # CH-009 e CH-016: desempate do título (1997 Ap, 2013/14 Ap) e do rebaixamento (1971, 1977)
    (r"^(Playoff for (Apertura |Clausura )?Championship|(Apertura|Clausura) Championship Playoff)", "Desempate do título"),
    (r"^Playoff against (direct )?relegation", "Desempate do rebaixamento"),
    (r"^((Apertura|Intermedio|Clausura) Playoff|Championship Playoff|Playoff:?\s*$|Playoff \[|First Playoff|Desempate)",
     "Desempate do título"),
    (r"^(Second place playoffs?|Second Place Playoff)", "Desempate do 2º lugar"),
    (r"^(Relegation playoff|Relegation Play-?off)", "Desempate do rebaixamento"),
    (r"^(Final Tournament|Championship Round)", "Fase final"),
    (r"^Repechaje", "Repechaje"),
]

# Apertura e Clausura são edições no Chile: sem torneio do ano dentro da edição
# chi-2: Apertura e Clausura dentro da temporada de um campeão só (2000, 2008, 2009, 2011, 2012, 2013/14, 2015/16) viram
# prefixo da fase ("Apertura", "Apertura: Final"), como na Wikipédia; o "NACIONAL" de 2000 (depois dos grupos do Apertura)
# e a tabela geral voltam ao campeonato. Nas edições que já são um torneio (1997 Apertura e Clausura) o título não conta.
TORNEIOS: list[tuple[str, str]] = [
    (r"^(Torneo )?Apertura( \d{4})?$", "Apertura"), (r"^(Torneo )?Clausura( \d{4})?$", "Clausura"),
    # chi-3 (2004-2006): 'Torneo Apertura "José Quezada Valdivia"', com o apelido do torneio depois
    (r"^Torneo Apertura\b", "Apertura"),
    (r"^Torneo Clausura\b", "Clausura"),
]
# chi-3: o "Torneo Oficial" (2004-2006), depois do Apertura, é o campeonato da edição
FECHA = r"^(NACIONAL|Torneo Nacional|Torneo Oficial|Overall Table|Tabla (General|Anual)|Promotion|Liguilla (de )?Promoci)"


# páginas de colunas fixas: (início da coluna do visitante, início da coluna do placar)
COLUNAS: dict[str, tuple[int, int]] = {}


def _arquivo(pagina: str) -> Path:
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if pagina == "chile3champ" else PASTA_CHI1 / f"{pagina}.html"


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
COM_BONUS = {"chile79", "chile80", "chile81", "chile82", "chile83", "chile88", "chile89"}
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


# chi-3 (1996-1998): série de ida e volta numa linha só, "Unión La Calera - Lo Barnechea (2-0  3-2)", "U. de Concepción -
# Dep. Colchagua (1-0  0-1  4-2 pen.)": os dois placares (e os pênaltis) do lado do primeiro clube; a ida é na casa dele
# chi-3 (1996-1998): jogo com o hífen entre os clubes, "Lo Barnechea - Dep. Colchagua       1-1"
_HIFEN = re.compile(r"^\s*([^\d\s].*?)\s+-\s+(\S.*?)\s{2,}(\d{1,2})-(\d{1,2})\s*$")
# chi-3 (2001, 2003...): ida e volta com os dois placares entre os clubes, "San Luis           2-1 1-4   Copiapo S.A."
_DOIS = re.compile(r"^\s*([^\d\s].*?)\s{2,}(\d{1,2})-(\d{1,2})\s+(\d{1,2})-(\d{1,2})\s+([^\d\s\[].*?)(\s+\[.*)?\s*$")
_SERIE = re.compile(r"^\s*(\S.*?)\s+-\s+(\S.*?)\s+\((\d{1,2})-(\d{1,2})\s+(\d{1,2})-(\d{1,2})(?:\s+(\d{1,2})-(\d{1,2})\s*pen\.?)?\)\s*$")
# CHI3-005/006 (parte 3b, 25/12/2026): a mesma série sem os parênteses, "Barnechea - Deportes Colchagua   1-1  0-2" (final de
# 1998, chile98:1057): a ida na casa do primeiro clube, a volta com o placar do lado dele (a Wikipédia es_1998 confirma:
# Barnechea 1:1 Colchagua e Colchagua 2:0 Barnechea). Antes o _HIFEN lia só "0-2" e perdia a ida
_SERIE2 = re.compile(r"^\s*([^\d\s].*?)\s+-\s+(\S.*?)\s{2,}(\d{1,2})-(\d{1,2})\s{2,}(\d{1,2})-(\d{1,2})\s*$")

# CHI3-011 (parte 3b, 25/12/2026): fase e grupo das tabelas de 1994 a 1996 pela seção da página (o leitor comum dava
# "Desempate da promoção" aos "Promotion play-off" da segunda fase, que são as liguillas do acesso, "Desempate do
# rebaixamento" às liguillas do descenso e juntava tudo numa "Segunda fase" sem grupo). (página, linha da tabela) ->
# (fase, grupo); "" = primeira fase
_CN, _SC = "Centro-Norte", "Sul-Colchagua"
TABELAS_FASE: dict[tuple[str, int], tuple[str, str]] = {
    # chile94: "PLAY-OFF FOR PROMOTION/RELEGATION "CENTRAL NORTH"/"SOUTH COLCHAGUA"" e "FINAL PLAY-OFF FOR PROMOTION"
    ("chile94", 808): ("Segunda fase", _CN), ("chile94", 820): ("Segunda fase", _SC),
    ("chile94", 834): ("Grupo do rebaixamento", _CN), ("chile94", 842): ("Grupo do rebaixamento", _SC),
    ("chile94", 850): ("Fase final", ""),
    # chile95: "PROMOTION/RELEGATION PLAY-OFF ...", "FINAL PROMOTION PLAY-OFF" e "FINAL RELAGATION PLAY-OFF"
    ("chile95", 464): ("Segunda fase", _CN), ("chile95", 473): ("Segunda fase", _SC),
    ("chile95", 485): ("Grupo do rebaixamento", _CN), ("chile95", 493): ("Grupo do rebaixamento", _SC),
    ("chile95", 506): ("Fase final", ""), ("chile95", 514): ("Liguilla final do rebaixamento", ""),
    # chile96: as zonas da primeira fase, "PLAY-OFF PROMOTION NORTH/SOUTH", os "P.O. RELEGATION" e o "FINAL PLAY-OFF"
    ("chile96", 1184): ("", "Norte"), ("chile96", 1200): ("", "Centro"), ("chile96", 1215): ("", "Sul"),
    ("chile96", 1234): ("Segunda fase", "Norte"), ("chile96", 1244): ("Segunda fase", "Sul"),
    ("chile96", 1255): ("Grupo do rebaixamento", "Norte"), ("chile96", 1263): ("Grupo do rebaixamento", "Centro"),
    ("chile96", 1273): ("Grupo do rebaixamento", "Sul A"), ("chile96", 1279): ("Grupo do rebaixamento", "Sul B"),
    ("chile96", 1286): ("Fase final", ""),
}


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        trecho = [""] * ini + list(ls[ini:fim])   # mantém o número da linha da página
        voltas = {}
        for k in range(ini, fim):
            if m := _SERIE2.match(trecho[k]):
                a_, b_ = m.group(1).strip(), m.group(2).strip()
                trecho[k] = f"{a_}  {m.group(3)}-{m.group(4)}  {b_}"
                voltas[k] = (b_, a_, int(m.group(6)), int(m.group(5)), None)
                continue
            if m := _HIFEN.match(trecho[k]):
                trecho[k] = f"{m.group(1).strip()}  {m.group(3)}-{m.group(4)}  {m.group(2).strip()}"
                continue
            if not _SERIE.match(trecho[k]) and (m := _DOIS.match(trecho[k])):
                a_, b_ = m.group(1).strip(), m.group(6).strip()
                trecho[k] = f"{a_}  {m.group(2)}-{m.group(3)}  {b_}{m.group(7) or ''}"
                voltas[k] = (b_, a_, int(m.group(5)), int(m.group(4)), None)
                continue
            if m := _SERIE.match(trecho[k]):
                a_, b_ = m.group(1).strip(), m.group(2).strip()
                trecho[k] = f"{a_}  {m.group(3)}-{m.group(4)}  {b_}"
                voltas[k] = (b_, a_, int(m.group(6)), int(m.group(5)),
                             (int(m.group(8)), int(m.group(7))) if m.group(7) else None)
        j, t = rsssf_sul.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)
        for x in [x for x in j if x.linha in voltas]:
            casa, fora, gm, gv, pen = voltas[x.linha]
            v = rsssf_sul.Jogo(x.linha, casa, fora, gm, gv, None, None, x.secao, x.fase, x.grupo, "",
                               "ida e volta numa linha só; mando da volta presumido", None, texto=x.texto)
            if pen:
                v.pen_m, v.pen_v = pen
            j.append(v)
            x.nota = (x.nota + "; ida e volta numa linha só").strip("; ")
        tor, gru, velha = _torneios(ls, ini, fim)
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
            if (pagina, x.linha) in TABELAS_FASE:   # CHI3-011 (parte 3b)
                x.fase, x.grupo = TABELAS_FASE[(pagina, x.linha)]
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:   # página que só tem as tabelas
        ls = linhas(pagina)
        tabelas += rsssf_sul.ler([""] * ini + list(ls[ini:fim]), e.ano_inicio, e.ano_fim, fases=e.fases + FASES)[1]
    if e.wiki is not None:   # jogos e tabelas da Wikipédia (mais de 30 linhas não é classificação)
        wj = wikipedia_jogos.jogos(e.wiki)
        wt = [t for t in wiki_tabelas.tabelas(e.wiki) if len(t.linhas) <= 30]
        # CHI3-011 (25/12/2026): em 1990 e 1991 o "=== Liguillas de descenso ===" e os "=== Grupo ... ===" têm o mesmo nível,
        # abaixo do "== Campeón ==": as tabelas dos grupos saíam como primeira fase; são as liguillas do descenso
        for t in wt:
            if re.match(r"(?i)campe[oó]n / grupo", t.secao.strip()):
                t.fase = "Grupo do rebaixamento"
        if e.trechos and e.wiki_fases == "*":   # a Wikipédia é a base; da RSSSF, só as fases que ela não tem
            # (e sem o jogo que a Wikipédia já traz com outro nome de fase: mesmos clubes e mesmo placar, 2015/16)
            from clubes_chi3 import clube
            par = lambda x: (clube(x.mandante, e.ano_inicio), clube(x.visitante, e.ano_inicio), x.gm, x.gv)
            fw, ja = {x.fase for x in wj}, {par(x) for x in wj}
            jogos = [x for x in jogos if x.fase not in fw and par(x) not in ja] + wj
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


def _lista() -> list[tuple[str, str]]:
    """chile3champ.html (1981-2012): [(temporada, campeão)]; 1985 em dois torneios ("[Autumn Tournament]" = Apertura,
    "[Fall Tournament]" = Clausura, a ordem da página); 2012 sai (a Tercera já era o 4º nível)."""
    saida, vistos = [], set()
    for l in linhas("chile3champ"):
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*(?:\[(.*?)\])?\s*$", l)
        if not m or m.group(1) == "2012":
            continue
        t = m.group(1)
        if t == "1985":
            t = "1985 Apertura" if t + " Apertura" not in vistos else "1985 Clausura"
        vistos.add(t)
        saida.append((t, m.group(2).replace("&Ntilde;", "Ñ").strip()))
    return saida


def campeoes() -> dict[str, str]:
    """Tercera (1981-2011): a lista da RSSSF; Segunda División Profesional (2012 em diante): o historial do artigo "Liga de
    Segunda" da Wikipédia em espanhol (campeoes_wiki)."""
    from campeoes_wiki import lista
    saida = dict(_lista())
    for t, (c, _v) in lista().items():
        if not t[:4].isdigit() or int(t[:4]) >= 2012:
            saida.setdefault(t, c)
    saida.update({e.temporada: e.campeao_rsssf for e in EDICOES if e.campeao_rsssf})
    return saida


def vices() -> dict[str, str]:
    """O vice do historial da Wikipédia em espanhol (a lista da RSSSF não tem vice)."""
    from campeoes_wiki import lista
    return {t: v for t, (_c, v) in lista().items() if v}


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
