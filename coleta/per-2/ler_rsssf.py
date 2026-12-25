"""Lê os jogos de cada edição da per-2: trechos da seção da 2ª divisão ("Segunda División", "Second Level") das páginas
anuais da RSSSF (data/coleta/per-1/rsssf/, só leitura) com o leitor comum (rsssf_sul), as fases do leitor da per-1 (as
mesmas páginas) e o mecanismo do leitor da chi-2 (torneios do ano como prefixo; Wikipédia como base com wiki_fases "*").

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/per-2/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
    # PER2-015 (24/12/2026): "Second Place definition" (o vencedor do 3º lugar contra o vice da final: 2025, 2026) é o
    # desempate do 2º lugar; "Third Place" (os perdedores das semifinais: 2018, 2025, 2026) é a disputa do 3º lugar
    (r"^(Second [Pp]lace [Pp]layoffs?|National Second Place Playoffs|Second Place definition)", "Desempate do 2º lugar"),
    (r"^Third Place", "Disputa do 3º lugar"),
    (r"^(Relegation [Pp]lay-?offs?)", "Desempate do rebaixamento"),
    (r"^(Repechaje|Repesca|Qualification Playoffs)", "Repechaje"),
]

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
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if pagina == "peru2champ" else PASTA_PER1 / f"{pagina}.html"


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
            from clubes_per2 import clube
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


# peru2champ.html -> temporada do pacote: os anos com dois campeões (1949, 1986, 1987) viram duas edições ("1949 I" e
# "1949 II", na ordem da lista); a Intermedia de 1984 e 1985 (na lista da Región IX) vira "1984 Intermedia" e
# "1985 Intermedia"; a Región IX de 1973 a 1983 (fase regional da Copa Perú) fica de fora
def _lista() -> list[tuple[str, str, str]]:
    """peru2champ.html: [(temporada, campeão, vice)]; "no tournament" e "no champion crowned" saem."""
    saida = []
    bloco = ""
    for l in linhas("peru2champ"):
        s = l.strip()
        if re.match(r"^(Regional Champions|Segunda Divisi|Divisi[oó]n Intermedia|Primera Divisi[oó]n B|Segunda Profesional)", s):
            bloco = "regiao" if "Región IX" in s else bloco if s.startswith("Regional Champions Lima") else "liga"
            if s.startswith("Regional Champions Lima"):
                bloco = "liga"
            continue
        m = re.match(r"^(\d{4})\s+(\S.*?)(?:\s{2,}(\S.*?))?\s*$", s)
        if not m or re.search(r"no tournament|no champion", s):
            continue
        ano, camp, resto = m.group(1), m.group(2).strip(), (m.group(3) or "").strip()
        if bloco == "regiao":
            if "Intermedia" in resto:
                saida.append((f"{ano} Intermedia", camp, ""))
            continue
        camp = re.sub(r"\s*\[.*\]$", "", camp)
        if " and " in camp:   # dois campeões: uma edição por campeão (decisão do Guilherme, 16/12/2026)
            for k, c in enumerate(camp.split(" and "), 1):
                saida.append((f"{ano} {'I' * k}", c.strip(), ""))
            continue
        vice = re.sub(r"\s*\[.*\]$", "", resto)
        saida.append((ano, camp, vice))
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
