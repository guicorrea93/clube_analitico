"""Lê os jogos de cada edição da chi-2: trechos da seção da 2ª divisão ("Second Division", "Second Level (Primera B)",
"Primera B") das páginas anuais da RSSSF (data/coleta/chi-1/rsssf/, só leitura) com o leitor comum (rsssf_sul) e as regras
do leitor da chi-1 (as mesmas páginas: coluna de bônus da Copa Polla, vitória dada); a Wikipédia em espanhol
(wikipedia_jogos.py, wiki_tabelas.py) nas edições de 2012 em diante, em que a RSSSF só resume a Primera B.

Com trechos e Wikipédia na mesma edição: wiki_fases = conjunto de fases que vêm só da Wikipédia; "*" = a Wikipédia é a base
e da página da RSSSF ficam só as fases que a Wikipédia não tem (as tabelas da RSSSF entram sempre, na conferência).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/chi-2/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
    # CHI2-005 (24/12/2026): também a "Promotion/Relegation Liguilla" (1976-1982: 2 clubes da 1ª e 2 da 2ª), que caía na
    # "Fase única" e punha os clubes da 1ª na classificação da 2ª
    (r"^(Promotion(/Relegation)? (Play-?off|Liguilla)|Liguilla (de )?Promoci[oó]n|Promotion Liguilla|Promotion Final)", PROMOCAO),
    # chi-2: o grupo do acesso depois da primeira fase (1968) e as etapas de 2009 a 2011 (zonas, depois a etapa nacional)
    (r"^Promotion Group", "Fase final"), (r"^Regional Stage$", ""), (r"^National Stage", "Segunda fase"),
    # campeonatos em duas fases: grupo do título e grupo do rebaixamento depois da fase de todos contra todos
    # CHI2-005: 1976, "First Stage" (2 grupos), depois "Promotion Stage" (o grupo do título e do acesso) e "Relegation Stage"
    (r"^(Relegation (Group|Round|Liguilla|Stage)|Liguilla (de |del |por el )?Descenso|Grupo de Descenso)", "Grupo do rebaixamento"),
    (r"^Promotion Stage", "Fase final"),
    # CHI2-003: 1984-1990, as liguillas do acesso de cada zona ("Liguilla Ascenso Norte/Sur") e a final do rebaixamento
    # (1985: Super Lo Miranda x Deportes Victoria)
    (r"^Liguilla (Final )?Ascenso", "Fase final"), (r"^Relegation Final", "Desempate do rebaixamento"),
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
]
FECHA = r"^(NACIONAL|Torneo Nacional|Overall Table|Tabla (General|Anual)|Promotion|Liguilla (de )?Promoci)"


# páginas de colunas fixas: (início da coluna do visitante, início da coluna do placar)
COLUNAS: dict[str, tuple[int, int]] = {}


def _arquivo(pagina: str) -> Path:
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if pagina == "chile2champ" else PASTA_CHI1 / f"{pagina}.html"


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


# RC5-392 (29/12/2026): 1976, a "First Stage" em dois grupos de 8 (turno triplo): a página põe "Northern Group" e "Southern
# Group" em cada rodada (chile76:479-745), títulos que o leitor não lê como grupo; vale até a "Relegation Stage" e a
# "Promotion Stage". (1974 e 1983 têm o mesmo formato na 1ª fase; ficam como estão, sem pedido da revisão)
GRUPOS_REGIONAIS: dict[str, dict[str, str]] = {"1976": {"Northern Group": "Norte", "Southern Group": "Sul"}}


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        trecho = [""] * ini + list(ls[ini:fim])   # mantém o número da linha da página
        j, t = rsssf_sul.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)
        tor, gru, velha = _torneios(ls, ini, fim)
        if re.search(r"(Apertura|Clausura)$", e.temporada):   # a edição já é o torneio: o título não vira fase
            tor = {}
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            _vitoria_dada(x)
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            if not x.grupo and gru.get(x.linha) and x.fase in ("Intermedio", "Clasificatorio", ""):
                x.grupo = gru[x.linha]
        if reg := GRUPOS_REGIONAIS.get(e.temporada):   # RC5-392
            g, por_linha = "", {}
            for i in range(ini, fim):
                s = ls[i].strip()
                g = reg.get(s, "" if re.match(r"^(Relegation|Promotion) Stage", s) else g)
                por_linha[i] = g
            for x in j:
                if not x.grupo and x.fase == "" and por_linha.get(x.linha):
                    x.grupo = por_linha[x.linha]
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
            from clubes_chi2 import clube
            from datetime import date
            par = lambda x: (clube(x.mandante, e.ano_inicio), clube(x.visitante, e.ano_inicio), x.gm, x.gv)
            fw, ja = {x.fase for x in wj}, {}
            for x in wj:
                ja.setdefault(par(x), []).append(x.data)
            # 25/12/2026: o mesmo jogo é o mesmo par, o mesmo placar e a mesma data (até 3 dias; sem data, vale o par). Sem a
            # data, a 1ª final da liguilla de 2020 (Melipilla 0-1 San Felipe, 03/02/2021) saía pelo jogo da 6ª rodada
            def _dia(d):
                try:
                    return date.fromisoformat(d) if d else None
                except ValueError:
                    return None
            def _mesmo(x):
                if par(x) not in ja:
                    return False
                dx = _dia(x.data)
                return any(dx is None or _dia(d) is None or abs((dx - _dia(d)).days) <= 3 for d in ja[par(x)])
            jogos = [x for x in jogos if x.fase not in fw and not _mesmo(x)] + wj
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


# chile2champ.html -> temporada do pacote: "2013" é o Transición de 2013; "2014" a "2016", as temporadas 2013/14 a 2015/16;
# as duas linhas "2017" são o 2016/17 e o Transición de 2017; "1997 (Apertura)" e "(Clausura)", os torneios de 1997
_ANO = {"2013": "2013 Transición", "2014": "2013/14", "2015": "2014/15", "2016": "2015/16"}


def _lista() -> list[tuple[str, str, str]]:
    """chile2champ.html: [(temporada, campeão, vice)]; "not held" sai; vice só onde a lista dá ("[runners-up: X]")."""
    saida = []
    ano = ""
    for l in linhas("chile2champ"):
        m = re.match(r"^(\d{4})?\s+(?:\((Apertura|Clausura)\)\s+)?(\S.*?)\s*(?:\[(.*?)\])?\s*$", l)
        if not m or not (m.group(1) or m.group(2)) or re.search(r"not held", l):
            continue
        ano = m.group(1) or ano
        nota = m.group(4) or ""
        if m.group(2):
            t = f"{ano} {m.group(2)}"
        elif ano == "2017":
            t = "2016/17" if "2016/17" in nota else "2017 Transición"
        else:
            t = _ANO.get(ano, ano)
        vice = re.sub(r"^runners-up:\s*", "", nota) if nota.startswith("runners-up") else ""
        if m.group(3).strip():
            saida.append((t, m.group(3).strip(), vice))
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
