"""Leitura das páginas do Campeonato Carioca da RSSSF Brasil (data/coleta/bra-rj-1/rsssfbrasil/rj{ano}.htm).

Usa o leitor comum (coleta/comum/rsssf.py), com o placar "2 x 2" ligado (PLACAR_X_ESPACADO). Antes da leitura, corrige
o texto das páginas que fogem desse desenho (CORRECOES, com o motivo). Nos anos de duas ligas a página traz os dois
torneios; `ler(temporada)` lê só o trecho da liga pedida. 1979 Especial fica em rj1979s.htm.

Uso: python coleta/bra-rj-1/rsssf_rj1.py [temporada ...]     (sem temporada: todas; com uma, lista as divergências)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum"))
sys.path.insert(0, str(AQUI))
import rsssf  # noqa: E402
from edicoes import LIGAS, PASTA_DADOS, TEMPORADAS, ano_de, liga_de, pagina_rsssf  # noqa: E402

rsssf.PASTA = PASTA_DADOS / "rsssfbrasil"
rsssf.MODELO = "rj{ano}.htm"
rsssf.NOTA_EM_COLUNA = True   # a nota que continua à direita dos jogos de baixo (revisão de 23/12, item 1)
rsssf.PONTOS_NA_NOTA = True   # "match awarded as win of X", "points awarded to X": vitória sem gols de X (D-15)
rsssf.PLACAR_X_ESPACADO = True
rsssf.QUEBRA_BLOCOS = True   # <P>/<PRE>/<H2> sem <br>: o título de cada liga ficava colado no jogo

LIGA_ATUAL = {"liga": ""}   # liga pedida em ler(); a correção _liga usa
SIGLAS_LIGAS = "AFRJ|LMSA|LMDT|AMEA|LCF|FMD"
# temporada sem sigla que divide a página com outra liga: o trecho dela é o desta sigla (1937: a LFRJ, e a FMD na "1937 FMD")
LIGA_DA_PAGINA = {"1937": "LFRJ"}


def _liga(t: str) -> str:
    """Anos de duas ligas: fica só o trecho da liga pedida (do título dela até o título da outra)."""
    liga = LIGA_ATUAL["liga"]
    if not liga:
        return t
    titulos = [(m.start(), m.group(1)) for m in re.finditer(rf"^[ \t]*(?:[^\n]*?\b)?({SIGLAS_LIGAS}|LFRJ)\b[^\n]*$", t, re.M)
               if len(m.group(0).strip()) < 80]
    for k, (pos, nome) in enumerate(titulos):
        if nome == liga:
            fim = next((p for p, n in titulos[k + 1:] if n != liga), len(t))
            return t[pos:fim]
    return t


def _data_mes(t: str) -> str:
    """"13/Aug      Bangu 5-0 Canto do Rio": a data com o mês por extenso na frente do jogo vai para o formato "[Aug 13]" que
    o leitor comum entende (igual ao Paulista, coleta/bra-sp-1/rsssf_sp1.py)."""
    # também com o ano ("02/Jan/1955  Madureira 1-8 Fluminense"): "[Jan 02, 1955]"
    return re.sub(r"^([ \t]*)(\d{1,2})/([A-Za-z]{3})(?:/(\d{4}))?\b\.?[ \t]+",
                  lambda m: f"{m[1]}[{m[3].capitalize()} {m[2]}{', ' + m[4] if m[4] else ''}] ", t, flags=re.M)


_MESES_ABREV = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def _linha_de_jogo(t: str) -> str:
    """Jogos com a data na frente e o local no fim (1911-1922, 1934, 1944, 1980): "16/05 – Bangu 0 x 5 América (Rua Ferrer).",
    "[May 03] - Paysandu 5-4 Fluminense (Rua Guanabara).", "01/07 - Vasco 3 x 3 Fluminense". A data "dd/mm" vira "[May 16]",
    o traço depois da data sai, o local do jogo vira nota ("[Rua Ferrer]", antes ele entrava no nome do visitante), o
    traço solto antes do placar ("América - 3 x 1") sai e o W.O. ("WO - 0") fica como o leitor comum entende ("wo-0")."""
    def troca(l: str) -> str:
        # também com o ano em dois dígitos ("02/04/11 - Paysandu 5 x 2 Mangueira - (Laranjeiras).", 1911)
        m = re.match(r"^([ \t]*)(\d{1,2})/(\d{1,2})(?:/\d{2,4})?[ \t]*[–-][ \t]*(?=\S)", l)
        if m and 1 <= int(m[3]) <= 12:
            l = f"{m[1]}[{_MESES_ABREV[int(m[3]) - 1]} {int(m[2]):02d}] " + l[m.end():]
        m = re.match(r"^([ \t]*\[[A-Z][a-z]{2} \d{1,2}(?:, \d{4})?\])[ \t]*[–-][ \t]*", l)
        if m:
            l = m[1] + " " + l[m.end():]
        if re.match(r"^[ \t]*\[[A-Z][a-z]{2} \d", l):
            l = re.sub(r"[ \t][–-][ \t]*(\d+[ \t]*(?:x|-)[ \t]*\d)", r" \1", l)
            l = re.sub(r"(?i)\bWO[ \t]*-[ \t]*(\d)\b", r"wo-\1", l)
            l = re.sub(r"(?i)\b(\d)[ \t]*-[ \t]*WO\b", r"\1-wo", l)
            l = re.sub(r"[ \t]*(?:[–-][ \t]*)?\(([^()]*)\)\.?[ \t]*$", r"  [\1]", l)
        return l
    return "\n".join(troca(l) for l in t.split("\n"))


def _homonimos(t: str) -> str:
    """"Fluminense (Nova Friburgo)" (1979): o leitor comum tira a cidade entre parênteses e o clube virava o Fluminense do
    Rio; fica "Fluminense-NF", como a própria página escreve nas tabelas."""
    return re.sub(r"Fluminense \(Nova Friburgo\)", "Fluminense-NF", t)


rsssf.CORRECOES.update({f"rj{a}.htm": [(_liga, None, "ano de duas ligas: lê só o trecho da liga da temporada")]
                        for a, ls in LIGAS.items() if any(x and x != "Especial" for x in ls)})


def _fmd_1937(t: str) -> str:
    """1937, torneio da FMD: "02 / 05 – Andarahy 0-2 Bangu (Barão de São Francisco Filho)." e os outros jogos do dia nas
    linhas de baixo, sem data. A data vira uma linha "[May 02]" (o leitor comum leva a data para os jogos seguintes) e o
    local do jogo vira nota ("[Rua Ferrer]"; o "*" do jogo suspenso sai, a observação dele está no rodapé)."""
    def troca(l: str) -> str:
        m = re.match(r"^[ \t]*(\d{1,2})[ \t]*/[ \t]*(\d{1,2})[ \t]*[–-][ \t]*", l)
        if m and 1 <= int(m[2]) <= 12:
            l = f"[{_MESES_ABREV[int(m[2]) - 1]} {int(m[1]):02d}]\n" + l[m.end():]
        if re.search(r"\S[ \t]+\d+-\d+[ \t]+\S", l):
            l = re.sub(r"[ \t]*\(([^()]*)\)\*?\.?[ \t]*$", r"  [\1]", l)
        return l
    return "\n".join(troca(l) for l in t.split("\n"))


for _arq in [f"rj{a}.htm" for a in range(1906, 2027)] + ["rj1979s.htm"]:
    rsssf.CORRECOES.setdefault(_arq, []).append((_data_mes, None, "data com o mês por extenso na frente do jogo"))
    rsssf.CORRECOES.setdefault(_arq, []).append((_homonimos, None, "Fluminense de Nova Friburgo separado do Fluminense do Rio"))
    if int(_arq[2:6]) <= 1990:   # em 1993 e 1995 piora a leitura
        rsssf.CORRECOES.setdefault(_arq, []).append((_linha_de_jogo, None, "data dd/mm na frente e o local do jogo no fim"))
rsssf.CORRECOES["rj1937.htm"].append((_fmd_1937, None, "1937 FMD: data \"dd / mm –\" e os jogos do dia nas linhas de baixo"))
# 2015: o título "Desempate - Descenso" (Nova Iguaçu x Boavista) não era lido, e os dois jogos ficavam na semifinal: a fase
# alcançada punha os dois em 5º e 6º, à frente do Madureira (RC5-282); o desempate do rebaixamento não conta como avanço
rsssf.CORRECOES.setdefault("rj2015.htm", []).append(
    (r"(?m)^[ \t]*Desempate - Descenso[ \t]*$", "Relegation Playoff", "o desempate do rebaixamento é uma fase à parte"))
rsssf.CORRECOES.setdefault("rj1921.htm", []).append(
    (r"(?m)^(\[Sep 04, 1921\] Flamengo) 1-1 (América)[ \t]*\n[ \t]*Extra-Time: Flamengo 1-0 América.*$",
     r"\1 2-1 \2  [after extra time; 1-1 after 90 minutes; Flamengo champions]",
     "1921: o desempate Flamengo x América foi 1-1 no tempo normal e 1-0 na prorrogação (a prorrogação vinha numa linha à "
     "parte e virava um jogo de um clube \"Extra-Time: Flamengo\")"))
rsssf.CORRECOES["rjcamp.htm"] = [
    (r"\(que(\s+)corresponde ao interior", r"que\1corresponde ao interior",
     "parêntese aberto na nota em português: o leitor emendava a linha de 1906 nela"),
    (r"Botafogo Football Club \(Rio de Janeiro(?=\s+\[AFRJ\])", "Botafogo Football Club (Rio de Janeiro)",
     "parêntese sem fechar no Botafogo de 1912 (AFRJ): o leitor emendava a linha de 1913 nela"),
]


def _taca_a_parte(t: str) -> str:
    """2009-2012: torneios de consolação entre os turnos, para os clubes fora das semifinais da Taça (Taça Moisés Mathias de
    Andrade, Taça João Ellis Filho, Torneio Washington Rodrigues, Torneio Carlos Alberto Torres, Torneio Edílson Silva,
    Torneio Luiz Penido): não são jogos do campeonato e saem, do título até a linha "X wins ...". O importador tira os
    mesmos jogos do ogol (ANOS_A_PARTE)."""
    titulo = re.compile(r"^[ \t]*(?:Torneio|Taça|TORNEIO|TAÇA) (?!Guanabara|Rio\b|GUANABARA|RIO\b)[^\n]*:[ \t]*$", re.M)
    def fim_de(m) -> int:
        """Fim do torneio: a linha do vencedor ("* América wins ...", "* X are ... champions"), inclusive; ou o começo do
        turno seguinte, do torneio de rebaixamento ou da fase final do campeonato, exclusive."""
        venc = re.compile(r"(?im)^.*\b(?:wins?|champions)\b.*$").search(t, m.end())
        # (a "SEMIFINALS:" em maiúsculas pode ser do próprio torneio: não serve de fim)
        prox = re.compile(r"(?m)^[ \t]*(?:(?:FIRST|SECOND|THIRD) STAGE\b|Relegation|Final standings)").search(t, m.end())
        if venc and (not prox or venc.start() < prox.start()):
            return venc.end()
        return prox.start() if prox else len(t)
    if SO_A_PARTE["sim"]:   # trofeu(): só os trechos tirados
        return "\n".join(t[m.start():fim_de(m)] for m in titulo.finditer(t))
    while (m := titulo.search(t)):
        t = t[:m.start()] + t[fim_de(m):]
    return t


SO_A_PARTE = {"sim": False}
_ESTAGIO = re.compile(r"^[ \t]*(FIRST|SECOND|THIRD) STAGE\b.*$", re.I)
_TITULO_FASE = re.compile(r"^[ \t]*(First Phase|Second Phase|Stage Semifinals?|Stage Finals?|Semifinals?|Finals?|"
                          r"Quarterfinals?)[ \t]*:?[ \t]*$", re.I)


def _num_estagio(l: str) -> str | None:
    """Turno que a linha de título abre: "FIRST STAGE (...)", "Second Round (Taça Rio de Janeiro)" pela ordem; "Taça
    Guanabara" (1º turno) e "Taça Rio" (2º turno) pelo nome da taça. Não é título: linha de grupo ("Group D - Taça Rio"),
    de vencedor ("Vasco win Taça Guanabara") ou longa."""
    s = l.strip()
    if not s or len(s) > 90 or re.match(r"^[*\d\[(]", s) or re.match(r"(?i)(group|grupo)\b", s):
        return None
    if (m := re.match(r"(?i)(first|second|third)[ \t]+(?:stage|round)\b", s)):
        return m.group(1).capitalize()
    if re.search(r"(?i)\b(wins?|won|are|is|qualif\w*|champions?|semi-?finals?|finals?|winners)\b", s):
        return None
    if re.search(r"(?i)\bta[çc]a guanabara\b", s):
        return "First"
    if re.search(r"(?i)\bta[çc]a rio\b", s):
        return "Second"
    return None


def _estagios(t: str) -> str:
    """O campeonato em dois turnos (1977-2024, com formatos que mudam): "FIRST STAGE (XLVI Taça Guanabara ...)", "First Round
    (Taça Guanabara)", "Taça Guanabara" sozinha, "SECOND STAGE - XXXVI Taça Rio"... O título do turno vira "First Stage -
    First Phase" e os títulos das fases dentro dele ganham o turno na frente ("First Stage - Semifinals"), que o importador
    traduz para "1º Turno", "1º Turno - Semifinal"... A fase do campeonato depois dos turnos ("Final Phase", "SEMIFINALS:",
    "FINALS:", "LEAGUE ...", o torneio de rebaixamento e a classificação final) fica sem turno."""
    saida, estagio = [], None
    for l in t.split("\n"):
        if (n := _num_estagio(l)):
            estagio = n
            saida.append(f"{estagio} Stage - First Phase")
            continue
        if estagio and re.match(r"^[ \t]*(?:Relegation|Final standings|Final Phase|SEMIFINALS|FINALS?\b|FINAL\b|LEAGUE\b|"
                                r"Championship (?:Final|Playoff))", l):
            estagio = None
        if estagio and (mt := _TITULO_FASE.match(l)):
            nome = re.sub(r"(?i)^stage\s+", "", mt.group(1)).capitalize()
            l = f"{estagio} Stage - {nome}"
        saida.append(l)
    return "\n".join(saida)


# letras que a própria página da RSSSF já traz trocadas por "�" (2001-2006): a grafia certa
LETRAS = {"Ta�a": "Taça", "S�o": "São", "Crist�v�o": "Cristóvão", "Am�rica": "América", "Mac�": "Macaé",
          "Maca�": "Macaé", "Volta Redonda": "Volta Redonda", "Friburguense": "Friburguense", "Gon�alo": "Gonçalo",
          "Niter�i": "Niterói", "Cabofriense": "Cabofriense", "Bonsucesso": "Bonsucesso", "Tr�s": "Três",
          "Itaperuna": "Itaperuna", "Petr�polis": "Petrópolis", "Serrano": "Serrano", "Ol�ria": "Olaria"}


def _letras(t: str) -> str:
    for errado, certo in LETRAS.items():
        t = t.replace(errado, certo)
    return t


for _a in range(1906, 2027):   # antes das outras correções
    rsssf.CORRECOES.setdefault(f"rj{_a}.htm", []).insert(0, (_letras, None, "letras trocadas por \"�\" na página"))
ANOS_A_PARTE = {2009, 2010, 2011, 2012}
# anos em que os turnos (Taça Guanabara, Taça Rio) organizam a página
TURNOS = set(range(1977, 2025)) - {1998, 2014, 2015, 2016, 2017}   # nesses a correção piora a leitura (2016: _2016)
rsssf.CORRECOES.setdefault("rj2016.htm", []).extend([
    (r"(?m)^[ \t]*FIRST STAGE:[ \t]*$", "First Phase", "2016: a 1ª fase (grupos A e B)"),
    (r"(?m)^[ \t]*Group D - Taça Rio[ \t]*$", "Second Phase\nGroup D",
     "2016: a 2ª fase tem o grupo C (Taça Guanabara, os 8 de cima) e o grupo D (Taça Rio, os 8 de baixo)"),
    (r"(?m)^[ \t]*Taça Guanabara/Group C[ \t]*$", "Group C", "2016: grupo C da 2ª fase"),
    (r"(?m)^[ \t]*Taça Rio semifinals:[ \t]*$", "Taça Rio - Semifinals", "2016: semifinal da Taça Rio (vaga na Série D)"),
    (r"(?m)^[ \t]*Finals:[ \t]*$", "Taça Rio - Finals", "2016: final da Taça Rio"),
])
for _a in range(2007, 2014):
    rsssf.CORRECOES.setdefault(f"rj{_a}.htm", []).append((_taca_a_parte, None, "torneios de consolação entre os turnos ficam de fora"))
for _a in TURNOS:
    rsssf.CORRECOES.setdefault(f"rj{_a}.htm", []).append((_estagios, None, "turnos (Taça Guanabara e Taça Rio) nos títulos das fases"))


def trofeu(temporada: str) -> list:
    """Os jogos dos torneios de consolação da página (ANOS_A_PARTE), para o importador tirar os mesmos do ogol."""
    if ano_de(temporada) not in ANOS_A_PARTE:
        return []
    SO_A_PARTE["sim"] = True
    try:
        return rsssf.ler(ano_de(temporada), pagina_rsssf(temporada))[0]
    finally:
        SO_A_PARTE["sim"] = False


def tem_pagina(temporada: str) -> bool:
    return (rsssf.PASTA / pagina_rsssf(temporada)).exists()


def _grupo_limpo(g: str) -> str:
    """"Group D   M  W  D  L  GF-GA  Pts": o cabeçalho das colunas sai do nome do grupo."""
    return re.split(r"\s{2,}|Pos(?=Team)", g)[0].strip(" :")


def _casar_tabela(nomes_tab: list[str], nomes_jogos: set[str]) -> dict[str, str]:
    """Nome da tabela -> nome nos jogos: igual; senão o de prefixo comum mais longo, quando um começa com o outro
    ("Portuguesa Sant" -> "Portuguesa Sa", e não "Portuguesa"); o resto pelo casamento comum."""
    saida = {nt: nt for nt in nomes_tab if nt in nomes_jogos}
    for nt in nomes_tab:
        if nt in saida:
            continue
        k = rsssf.chave(nt)
        cands = [(len(rsssf.chave(nj)), nj) for nj in nomes_jogos - set(saida.values())
                 if k.startswith(rsssf.chave(nj)) or rsssf.chave(nj).startswith(k)]
        if cands:
            cands.sort(reverse=True)
            if len(cands) == 1 or cands[0][0] != cands[1][0]:
                saida[nt] = cands[0][1]
    resto = [nt for nt in nomes_tab if nt not in saida]
    if resto:
        saida.update(rsssf.casar(resto, nomes_jogos - set(saida.values())))
    return saida


def _grupos_pelas_tabelas(jogos: list, tabelas: list) -> None:
    """Desde 2016 a página traz as tabelas dos grupos antes dos jogos, e os jogos vêm por rodada, com os grupos misturados
    (e no formato de 2017 em diante os clubes só enfrentam os de outros grupos). O grupo de cada jogo sai das tabelas da
    fase: os dois clubes no mesmo grupo -> esse grupo; em grupos diferentes -> sem grupo."""
    for fase in {j.fase for j in jogos}:
        tabs = [tb for tb in tabelas if tb.fase == fase and re.match(r"(group|grupo|s[ée]rie)\b", tb.grupo, re.I)]
        if len({tb.grupo for tb in tabs}) < 2:
            continue
        nos_jogos = {x for j in jogos if j.fase == fase for x in (j.mandante, j.visitante)}
        grupo_de = {}
        # a tabela geral da fase (16 clubes) vem com o título do último grupo: as tabelas menores valem por cima dela
        for tb in sorted(tabs, key=lambda tb: -len(tb.linhas)):
            for nt, nj in _casar_tabela([r["nome"] for r in tb.linhas], nos_jogos).items():
                grupo_de[nj] = tb.grupo
        menor = min(len(tb.linhas) for tb in tabs if tb.linhas) if any(tb.linhas for tb in tabs) else 0
        for tb in tabs:
            if menor and len(tb.linhas) >= 2 * menor:   # a tabela geral
                tb.grupo = ""
        for j in jogos:
            if j.fase == fase:
                gm, gv = grupo_de.get(j.mandante), grupo_de.get(j.visitante)
                if gm and gv:   # um nome que não casou com a tabela: fica o grupo da página
                    j.grupo = gm if gm == gv else ""
    # mata-mata: cada confronto vem com uma tabelinha de "grupo" ("Group E" nas quartas); grupo de dois clubes não é grupo
    clubes: dict[tuple, set] = {}
    for j in jogos:
        clubes.setdefault((j.fase, j.grupo), set()).update((j.mandante, j.visitante))
    for x in [*jogos, *tabelas]:
        if x.grupo and len(clubes.get((x.fase, x.grupo), ())) <= 2 and (not hasattr(x, "linhas") or len(x.linhas) <= 2):
            x.grupo = ""


def _caixa_alta(n: str) -> bool:
    return bool(re.search(r"[A-ZÀ-Ý]{4,}", n)) and n == n.upper()


def sem_sumulas(jogos: list) -> list:
    """A página traz, depois dos jogos decisivos, a súmula do jogo com os nomes em caixa alta ("BOTAFOGO 4 x 2 FLUMINENSE",
    "Data - ...", "Local - ...", "Árbitro - ..."). É o mesmo jogo da lista: sai a súmula quando há um jogo em letra normal
    com os mesmos clubes e o mesmo placar (1952 e 1953, com a página inteira em caixa alta, ficam como estão). Os nomes se
    comparam pelas consoantes: a súmula de 2006 traz "AM�RICA", com a letra acentuada estragada na página."""
    chave = lambda s: re.sub(r"[^b-df-hj-np-tv-z]", "", rsssf.chave(s).lower())[:5]
    normais = [j for j in jogos if not (_caixa_alta(j.mandante) and _caixa_alta(j.visitante))]
    saida = []
    for j in jogos:
        if _caixa_alta(j.mandante) and _caixa_alta(j.visitante) and any(
                {chave(k.mandante), chave(k.visitante)} == {chave(j.mandante), chave(j.visitante)}
                and (k.gm, k.gv) in ((j.gm, j.gv), (j.gv, j.gm)) for k in normais):
            continue
        saida.append(j)
    return saida


_SP_RIO_1924 = "São Paulo-Rio used an ineligible player Ângelo Danzalotti"


def _sp_rio_1924(t: str) -> str:
    """1924 (LMDT, Série B): os 3 jogos marcados "[*]" ("match awarded as win of Americano FC, Metropolitano e Confiança
    due to São Paulo-Rio used an ineligible player Ângelo Danzalotti") são vitórias dadas fora de campo aos adversários,
    sem gols (D-15, D-59), com o placar de campo na nota; a tabela da Série B da página conta assim (RC5-633, RC5-636)."""
    t = re.sub(r"(?m)^[ \t]*\[\*\][ \t]+match awarded as win of Americano FC, Metropolitano e Confiança due to[ \t]*\n"
               r"[ \t]*São Paulo-Rio used an ineligible player Ângelo Danzalotti[ \t]*$", "", t)
    for data, m, placar, v, venc in (("May 25", "Americano FC", "1-2", "São Paulo-Rio", "Americano FC"),
                                     ("Jun 01", "Metropolitano", "0-0", "São Paulo-Rio", "Metropolitano"),
                                     ("Jun 08", "São Paulo-Rio", "2-2", "Confiança", "Confiança")):
        t = re.sub(rf"(?m)^[ \t]*\[{data}\][ \t]+{m} {placar} {v}[ \t]+\[\*\][ \t]*$",
                   f"[{data}]\n{m}  awd  {v}  [W.O.: victory awarded to {venc}; em campo {placar}; {_SP_RIO_1924}]", t)
    return t


# correções de cada página da revisão de 23/12 (item 1), com o motivo
_POR_PAGINA: list[tuple[str, list]] = [
    # 1925: a data da ficha do Engenho de Dentro 5-0 Americano ("08 / 11 / 1925 (Rua João Pinheiro)") não era lida; o jogo
    # herdava o 20/12 de uma linha engolida pelos autores de cima e, sem ela (revisão de 23/12, item 8), ficava sem data
    ("rj1925.htm", [(r"(?m)^08 / 11 / 1925 \(Rua João Pinheiro\)[ \t]*$", "[Nov 8, 1925]", "data da ficha do jogo")]),
    # 1909 e 1910: quatro W.O. com a data na frente ("[Oct 03] América 0-wo Mangueira") que não eram lidos e faltavam no
    # pacote (os outros W.O. dessas páginas vêm do ogol e do Futebol Nacional); o "WO" marca quem faltou (revisão de 23/12)
    ("rj1909.htm", [(r"(?m)^[ \t]*(\[Oct 03\]|\[Oct 10\])[ \t]+(América|Fluminense) 0-wo Mangueira[ \t]*$",
                     r"\1\n\2  awd  Mangueira  [W.O.: victory awarded to \2]", "W.O. com a data na frente")]),
    ("rj1910.htm", [(r"(?m)^[ \t]*(\[Jul 24\])[ \t]+Riachuelo 0-wo Rio Cricket[ \t]+\[([^\]\n]*)\][ \t]*$",
                     r"\1\nRiachuelo  awd  Rio Cricket  [W.O.: victory awarded to Riachuelo; \2]", "W.O. com a data na frente"),
                    (r"(?m)^[ \t]*(\[Oct 30\])[ \t]+Rio Cricket 0-wo Riachuelo[ \t]+\[([^\]\n]*)\][ \t]*$",
                     r"\1\nRio Cricket  awd  Riachuelo  [W.O.: victory awarded to Rio Cricket; \2]", "W.O. com a data na frente")]),
    # 1924 (LMDT): três W.O. da 1ª divisão com a data na frente, que o ogol não tem e não entravam no pacote ("[Oct 26]
    # Confiança 0-wo Americano FC" ficava no texto dos autores do jogo de cima; RC5-577). O "wo" marca quem faltou
    # 1953: "[Pinga-3, Vavá-2 e Alvinho; Haroldo-contra" sem o "]": o Botafogo 6-0 Bangu de baixo entrava nos autores do
    # Vasco 6-1 Canto do Rio e não era lido (RC5-632)
    ("rj1953.htm", [(r"(?m)(Alvinho; Haroldo-contra)[ \t]*$", r"\1]", "colchete dos autores sem o \"]\"")]),
    ("rj1924.htm", [(_sp_rio_1924, None, "os 3 jogos da Série B dados aos adversários do São Paulo-Rio (jogador irregular)"),
                    (r"(?m)^[ \t]*(\[Oct 26\])[ \t]+Confiança 0-wo Americano FC[ \t]*$",
                     r"\1\nConfiança  awd  Americano FC  [W.O.: victory awarded to Confiança]", "W.O. com a data na frente"),
                    (r"(?m)^[ \t]*(\[Nov 02\])[ \t]+Carioca 0-wo Villa Isabel[ \t]*$",
                     r"\1\nCarioca  awd  Villa Isabel  [W.O.: victory awarded to Carioca]", "W.O. com a data na frente"),
                    (r"(?m)^[ \t]*(\[Nov 02\])[ \t]+Progresso wo-0 São Paulo-Rio[ \t]*$",
                     r"\1\nProgresso  awd  São Paulo-Rio  [W.O.: victory awarded to São Paulo-Rio]", "W.O. com a data na frente")]),
    # revisão de 23/12, item 1: jogos que não eram lidos e faltavam. 1923: o local e o começo da observação ("Obs: ...")
    # depois do jogo; 1928: a explicação dos pontos entre parênteses, com outro parêntese dentro; 1936: o desempate na linha do
    # título
    # (a observação diz que os pontos do Vasco x Andarahy e do Andarahy x São Cristóvão foram dados ao Vasco e ao São Cristóvão,
    # e o recurso do Andarahy negado: vitória sem gols, D-15; no Andarahy x América o recurso foi aceito e o empate vale)
    ("rj1923.htm", [(r"^([ \t]*\[Apr 15\][ \t]+)Vasco 1-1 Andarahy \((Rua General Severiano)\)\.",
                     r"\1Vasco  awd  Andarahy  [W.O.: victory awarded to Vasco; pontos dados fora de campo (o Andarahy usou jogador "
                     r"irregular); placar de campo 1-1; \2]" "\n", "pontos dados fora de campo"),
                    (r"^([ \t]*\[Apr 22\][ \t]+)Andarahy 0-0 São Cristóvão \((Rua Prefeito Serzedello Corrêa)\)\.",
                     r"\1Andarahy  awd  São Cristóvão  [W.O.: victory awarded to São Cristóvão; pontos dados fora de campo (o Andarahy "
                     r"usou jogador irregular); placar de campo 0-0; \2]" "\n", "pontos dados fora de campo"),
                    (r"^([ \t]*\[[A-Z][a-z]{2} \d{1,2}\][ \t]+[^\n(]*?\d-\d[^\n(]*?)[ \t]*\(([^()\n]*)\)\.[ \t]*(Obs:[^\n]*)$",
                     r"\1  [\2]\n\3", "o local e a observação depois do jogo")]),
    ("rj1928.htm", [(r"\((match awarded as win of América due to the fielding of an ineligible player by Botafogo) \(\*\)\)",
                     r"[\1 (*)]", "explicação dos pontos entre parênteses")]),
    ("rj1936.htm", [(r"^[ \t]*Tie-Break: 13/Sep (Vasco 2-0 São Cristóvão) \(Vasco classified\)[ \t]*$",
                     r"Tie-Breaking Match\n[Sep 13] \1  [Vasco classified]", "o desempate na linha do título")]),
]
for _arq, _lista in _POR_PAGINA:
    rsssf.CORRECOES.setdefault(_arq, []).extend(_lista)


# linhas com cara de jogo que não são jogo do campeonato: a coleta para em toda linha com placar que não lê (revisão de
# 23/12, item 1); página -> [(padrão, motivo)]
NAO_E_JOGO: dict[str, list[tuple[str, str]]] = {
    "rj1908.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? (?:0-wo|wo-0) ", "W.O. (o WO marca quem faltou): o jogo vem do ogol ou do Futebol Nacional, com o vencedor pela tabela publicada (D-59 A; conferido no pacote em 23/12/2026)")],
    "rj1909.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? (?:0-wo|wo-0) ", "W.O. (o WO marca quem faltou): o jogo vem do ogol ou do Futebol Nacional, com o vencedor pela tabela publicada (D-59 A; conferido no pacote em 23/12/2026)"),
                   (r"^Obs\.: Caso a goleada", "observação")],
    "rj1910.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? (?:0-wo|wo-0) ", "W.O. (o WO marca quem faltou): o jogo vem do ogol ou do Futebol Nacional, com o vencedor pela tabela publicada (D-59 A; conferido no pacote em 23/12/2026)"),
                   (r"^Rio Cricket 2-1 Haddock Lobo \(Rua", "o jogo vem do ogol (linha sem data, com o local entre parênteses; conferido no pacote em 23/12/2026)")],
    "rj1915.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? (?:0-wo|wo-0) ", "W.O. (o WO marca quem faltou): o jogo vem do ogol ou do Futebol Nacional, com o vencedor pela tabela publicada (D-59 A; conferido no pacote em 23/12/2026)")],
    "rj1918.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? \d+ x \d+ ", "os jogos desta página com o placar \" x \" vêm do "
                    "ogol (conferidos no pacote em 23/12/2026; os que faltavam, em _X_FALTANDO)")],
    "rj1944.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? \d+ x \d+ ", "os jogos desta página com o placar \" x \" vêm do "
                    "ogol (conferidos no pacote em 23/12/2026; os que faltavam, em _X_FALTANDO)")],
    "rj1911.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? \d+ x \d+ ", "Torneio Seletivo (fora) e jogos do Botafogo, que abandonou o "
                    "campeonato (a página não os conta); os do campeonato vêm do ogol (conferidos em 23/12/2026)")],
    "rj1913.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? (?:0-wo|wo-0) ", "W.O. (o WO marca quem faltou): o jogo vem do ogol ou do Futebol Nacional, com o vencedor pela tabela publicada (D-59 A; conferido no pacote em 23/12/2026)"),
                   (r"^Rio Cricket 2-3 São Cristóvão \(Rua", "o jogo vem do ogol (linha sem data, com o local entre parênteses; conferido no pacote em 23/12/2026)")],
    "rj1914.htm": [(r"^\[[A-Z][a-z]{2} \d{1,2}\] \S.*? (?:0-wo|wo-0) ", "W.O. (o WO marca quem faltou): o jogo vem do ogol ou do Futebol Nacional, com o vencedor pela tabela publicada (D-59 A; conferido no pacote em 23/12/2026)"),
                   (r"^Rio Cricket 1-2 São Cristóvão \(Rua", "o jogo vem do ogol (linha sem data, com o local entre parênteses; conferido no pacote em 23/12/2026)")],
    "rj1912.htm": [(r"^São Cristóvão (?:1-1 América|0-1 Fluminense|3-0 Mangueira|0-3 Flamengo)\b", "o jogo vem do ogol (linha sem data, com o local entre parênteses; conferido no pacote em 23/12/2026)")],
    "rj1916.htm": [(r"^(?:Andarahy 0-4 Flamengo|São Cristóvão 1-2 Fluminense) \(Rua", "o jogo vem do ogol (linha sem data, com o local entre parênteses; conferido no pacote em 23/12/2026)")],
    "rj1942.htm": [(r"^segundo julgamento, quando o rubro-negro", "observação")],
    "rj1959.htm": [(r"^apenas seis gols em 21 jogos", "observação")],
    "rj1962.htm": [(r"^Fonte: Jornal dos Sports", "fonte")],
    "rj1973.htm": [(r"^Tie-break match: 25/Jul[ \t]+Fluminense 1-0 Vasco", "o desempate do turno vem do ogol (conferido no pacote em 23/12/2026)")],
}


def ler(temporada: str):
    LIGA_ATUAL["liga"] = LIGA_DA_PAGINA.get(temporada) or (liga_de(temporada) if liga_de(temporada) != "Especial" else "")
    try:
        jogos, tabelas = rsssf.ler(ano_de(temporada), pagina_rsssf(temporada))
        import edicoes
        if temporada not in getattr(edicoes, "FUTEBOL_NACIONAL", {}):   # nos anos do Futebol Nacional (D-60) os jogos não vêm da página
            rsssf.parar_se_perdeu(pagina_rsssf(temporada), jogos, NAO_E_JOGO)
    finally:
        LIGA_ATUAL["liga"] = ""
    for x in [*jogos, *tabelas]:
        x.grupo = _grupo_limpo(x.grupo)
    for j in jogos:   # "- Mangueira": traço que sobra da data em algumas linhas
        j.mandante, j.visitante = j.mandante.lstrip("-– ").strip(), j.visitante.lstrip("-– ").strip()
    # 1997 e 1998: a data entre colchetes no fim da linha ("Vasco 1-0 Bangu  [Jan 18]", sob "Round 6 [Apr 1]") é o dia do
    # jogo, fora da rodada (o Futebol Nacional dá 18/01/1998; RC5-276): vale ela, e sai da nota
    if ano_de(temporada) in (1997, 1998):
        for j in jogos:
            if j.data and (md := re.fullmatch(r"\s*(" + rsssf.MES_EN + r")[a-z]*\.?\s+(\d{1,2})\s*", j.nota or "", re.I)):
                mes, dia = rsssf.MESES.get(md[1].lower()[:3]), int(md[2])
                if mes and 1 <= dia <= 31:
                    j.data = f"{int(j.data[:4]) + (1 if mes < int(j.data[5:7]) - 6 else -1 if mes > int(j.data[5:7]) + 6 else 0):04d}-{mes:02d}-{dia:02d}"
                    j.nota = ""
    jogos = sem_sumulas(jogos)
    _grupos_pelas_tabelas(jogos, tabelas)
    return jogos, tabelas


def conferir(temporada: str):
    jogos, tabelas = ler(temporada)
    return jogos, tabelas, rsssf.conferir(jogos, tabelas)


def _wo_1906(t: str) -> str:
    """1906: "17/Jun - Rio Cricket 0-WO Paysandu (Rua ...). " = o visitante não compareceu ("O Bangu não compareceu"): W.O.
    a favor do mandante, sem gols (D-15; o ogol grava 1-0; BRARJ1-010)."""
    def troca(m):
        return f"[{m[2]} {int(m[1])}]\n{m[3]}  awd  {m[4]}  [W.O.: victory awarded to {m[3]}]"
    return re.sub(r"(?m)^[ \t]*(\d{1,2})/([A-Z][a-z]{2})[ \t]*-[ \t]*(.+?)[ \t]+0-WO[ \t]+(.+?)[ \t]*\(.*$", troca, t)


rsssf.CORRECOES.setdefault("rj1906.htm", []).insert(0, (_wo_1906, None, "W.O. \"0-WO\": o visitante não compareceu"))


def _wo_quem_faltou(t: str) -> str:
    """W.O. com quem faltou escrito na linha de baixo ou na nota ("Flamengo  0-WO Bangu  - (Laranjeiras)." / "O Bangu não
    compareceu."; "Botafogo 0-WO A. A. Internacional (A. A. Internacional did not appear)."): nessas páginas o "WO" marca quem
    faltou, ao contrário do leitor comum ("0-WO": vitória do visitante), e o pacote dava a vitória a quem faltou (1912:
    Flamengo x Bangu, Rio Cricket x Mangueira; revisão de 23/12, item 1). Vira "A  awd  B  [W.O.: victory awarded to X]", com
    o vencedor pelo nome de quem faltou."""
    linhas = t.split("\n")
    for i, l in enumerate(linhas):
        m = re.match(r"^(?P<ini>[ \t]*(?:\[[^\]\n]*\][ \t]*|\d{1,2}/[A-Z][a-z]{2}[ \t]*[–-][ \t]*)?)(?P<a>[^\d\s].*?)[ \t]+"
                     r"(?P<wo>0[ \t]*-[ \t]*WO|WO[ \t]*-[ \t]*0)[ \t]+(?P<b>[^()\n]+?)"
                     r"(?:[ \t]*[–-])?[ \t]*(?:\((?P<nota>[^()\n]*)\)?)?\.?[ \t]*$", l, re.I)
        if not m:
            continue
        b = re.sub(r"[ \t]*[–-][ \t]*$", "", m["b"]).strip()
        seguinte = next((x for x in linhas[i + 1:i + 3] if x.strip()), "")
        # (1907: "A.A. Internacional was suspended by LMSA for not showing up agains Botafogo": o Fluminense venceu; a tabela
        # da página dá ao Internacional 5 derrotas em 6 jogos)
        falta = re.search(r"(?i)(?:^|\b)O (.+?) não compareceu|(.+?) did not appear|(.+?) was suspended [^)]*not showing up",
                          f"{m['nota'] or ''} {seguinte.strip()}")
        if not falta:
            continue
        quem = rsssf.chave((falta[1] or falta[2] or falta[3]).strip())
        if quem and (quem in rsssf.chave(m["a"]) or rsssf.chave(m["a"]) in quem):
            venc = b
        elif quem and (quem in rsssf.chave(b) or rsssf.chave(b) in quem):
            venc = m["a"].strip()
        else:
            continue
        ini = m["ini"].strip()   # a data fica numa linha só dela (o leitor não separa a data de um W.O. sem placar)
        linhas[i] = (f"{ini}\n" if ini else "") + f"{m['a'].strip()}  awd  {b}  [W.O.: victory awarded to {venc}]"
    return "\n".join(linhas)


def _wo_carioca_1935(t: str) -> str:
    """1935 (FMD): o Carioca abandonou o campeonato e os jogos que faltavam foram dados aos adversários ("Carioca abandoned
    the championship; later matches awarded as lost"): "29/Dec  Madureira 0-WO Carioca", "12/Jan/1936 Olaria 0-WO Carioca",
    "23/Jan/1936 Vasco 0-WO Carioca", "26/Jan/1936 São Cristóvão 0-WO Carioca" (o "WO" marca quem faltou). O leitor juntava
    essas linhas à nota do jogo de cima, e o Vasco x Carioca faltava (revisão de 23/12, item 1)."""
    def troca(m):
        mes = {"Dec": "Dec", "Jan": "Jan"}[m[2]]
        ano = f", {m[3]}" if m[3] else ""
        return f"[{mes} {int(m[1])}{ano}]\n{m[4]}  awd  Carioca  [W.O.: victory awarded to {m[4]}]" + (f"\n{' ' * 37}{m[5]}" if m[5] else "")
    return re.sub(r"(?m)^(\d{2})/(Dec|Jan)(?:/(\d{4}))?[ \t]+(Madureira|Olaria|Vasco|S\S{1,3}o Crist\S{1,3}v\S{1,3}o)[ \t]+0-WO[ \t]+Carioca[ \t]*(\S[^\n]*)?$",
                  troca, t)


rsssf.CORRECOES.setdefault("rj1935.htm", []).insert(0, (_wo_carioca_1935, None, "W.O. dos jogos do Carioca depois do abandono"))
# 1931: "[Nov 29] São Cristóvão WOx0 América", "[Dec 27] SC Brasil WOx0 Flamengo" (o WO marca quem faltou: a tabela publicada
# dá a vitória ao América, como o pacote; o SC Brasil x Flamengo de 27/12, o jogo refeito, faltava; revisão de 23/12, item 1)
rsssf.CORRECOES.setdefault("rj1931.htm", []).append(
    (r"(?m)^[ \t]*(\[[A-Z][a-z]{2} \d{1,2}\])[ \t]+(\S.*?)[ \t]+WOx0[ \t]+(\S.*?)[ \t]*$", r"\1\n\2  awd  \3  [W.O.: victory awarded to \3]",
     "W.O. \"WOx0\" (o WO marca quem faltou)"))


# jogos com o placar " x " e a data na frente que faltavam no pacote (o leitor comum só lê "5x2" ou "5-2"; os outros jogos dessas
# páginas vêm do ogol): a prova eliminatória de 1906 e de 1917 e dois jogos de 1915 (revisão de 23/12, item 1)
_X_FALTANDO = {   # página -> [(mandante, placar, visitante)], como estão na página depois da data
    "rj1906.htm": [("Football & Athletic", "5 x 2", "Riachuelo")],
    "rj1917.htm": [("Villa Isabel", "5 x 0", "Cattete")],
}
def _x_espacado(t: str) -> str:
    """"[May 02] Flamengo 2 x 2 Rio Cricket  [General Severiano]": o placar " x " com espaços (o leitor comum só lê "2x2" ou
    "2-2"). 1915: a página inteira, com os turnos da RSSSF (faltavam 2 jogos; ler só esses misturava as fases com as do ogol)."""
    return re.sub(r"(?m)^([ \t]*\[[A-Z][a-z]{2} \d{1,2}\][ \t]+\S[^\n]*?[A-Za-zÀ-ú.)])[ \t]+(\d{1,2}) x (\d{1,2})[ \t]+(?=\S)",
                  r"\1  \2-\3  ", t)


rsssf.CORRECOES.setdefault("rj1915.htm", []).append((_x_espacado, None, "placar \" x \" com espaços"))
for _arq, _jogos in _X_FALTANDO.items():
    for _m, _p, _v in _jogos:
        rsssf.CORRECOES.setdefault(_arq, []).append(
            (r"(?m)^([ \t]*\[[A-Z][a-z]{2} \d{1,2}\][ \t]+" + re.escape(_m) + r")[ \t]+" + re.escape(_p) + r"[ \t]+(" + re.escape(_v) + r")\b",
             r"\1  " + _p.replace(" x ", "-") + r"  \2", "placar \" x \" de um jogo que faltava"))


for _a in (1907, 1912):   # (1906: _wo_1906; nos outros anos os W.O. já saem certos, pelo Futebol Nacional e a D-59 A)
    rsssf.CORRECOES.setdefault(f"rj{_a}.htm", []).insert(0, (_wo_quem_faltou, None, "W.O. com quem faltou escrito na linha de baixo"))


def _sem_cidade_maravilhosa(t: str) -> str:
    """1996: a página abre com a Taça Cidade Maravilhosa (o campeonato municipal, outro torneio): sai até o 1º turno
    (28 jogos que o Futebol Nacional não tem; BRARJ1-008)."""
    i = t.find("Taça Cidade Maravilhosa 1996")
    j = t.find("Carioca League 1996", i)
    return t[:i] + t[j:] if 0 <= i < j else t


rsssf.CORRECOES.setdefault("rj1996.htm", []).insert(0, (_sem_cidade_maravilhosa, None, "a Taça Cidade Maravilhosa sai"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = sys.argv[1:] or [t for t in TEMPORADAS if tem_pagina(t)]
    for t in alvo:
        jogos, tabelas, erros = conferir(t)
        print(f"{t}: {len(jogos)} jogos, {len(tabelas)} tabelas ({sum(len(x.linhas) for x in tabelas)} linhas), {len(erros)} divergências")
        if len(alvo) == 1:
            for e in erros[:60]:
                print("   !", e)
