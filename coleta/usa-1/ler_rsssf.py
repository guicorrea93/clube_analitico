"""Lê os jogos de cada edição da 1ª divisão dos EUA nas páginas da RSSSF (data/coleta/usa-1/rsssf/) com o leitor comum
(rsssf_concacaf); as tabelas com o leitor próprio (tabelas_texto), guiado pelo cabeçalho de cada tabela (ASL, NASL e MLS
escrevem cada uma de um jeito). Os jogos que a página não tem vêm da ESPN (espn_jogos).

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() e vices() -> {temporada: nome como na página}.
Uso direto: python coleta/usa-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
sys.path.insert(0, str(AQUI))
import rsssf_concacaf  # noqa: E402
from rsssf_concacaf import chave  # noqa: E402

from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, Edicao  # noqa: E402

PASTA = PASTA_DADOS / "rsssf"

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições
# fim de título de fase: a linha inteira (a nota que quebra a linha não vale)
_FIM = r"\s*:?\s*(\[[^\]]*\])?$"
FASES = [
    (r"^(Conference )?Wild ?Card( Games| Round)?( \[.*\])?" + _FIM, "Repescagem"),
    # 2020: "Preliminary Round [Nov 20]" (o play-in de 18 clubes; USA1-016)
    (r"^Preliminary Round( \[.*\])?" + _FIM, "Repescagem"),
    # 1996: o título com o resumo da série ("Quarterfinals:   DC United defeated MetroStars, ...", "MLS CUP '96:  ..."; USA1-016)
    (r"^Quarterfinals:$", "Quartas de final"),
    (r"^Semifinals:$", "Semifinal de conferência"),
    (r"^MLS CUP '96:$", "Final"),
    # a MLS Cup como "MLS Cup Final" (2001) ou "Final" sozinho (2002, 2010): antes do padrão da final de conferência (USA1-007)
    (r"^(MLS Cup Final|Final)( \[.*\])?" + _FIM, "Final"),
    (r"^(Playoff First Round|Round One|First Round( Series)?|Knockout Round)( \[.*\])?" + _FIM, "Primeira fase dos playoffs"),
    (r"^(Eastern |Western )?(Conference )?Quarter-?finals?( \[.*\])?" + _FIM, "Quartas de final"),
    (r"^(Eastern |Western )?(Conference )?Semi-?finals?( \[.*\])?" + _FIM, "Semifinal de conferência"),
    (r"^(Eastern |Western )?(Conference )?(Finals?|Championships?)( \[.*\])?" + _FIM, "Final de conferência"),
    (r"^MLS Cup( \d{4})?( \[.*)?$", "Final"),
    (r"^(Championship Playoffs?|MLS Cup Playoffs?|Playoffs?|Playoff Stage)" + _FIM, "Playoffs"),
    (r"^(Regular Season|Regular Stage)" + _FIM, ""),
]

# título que abre o campeonato numa página que começa por outra competição (os trechos já dizem onde começa)
INICIO = r"^NUNCA$"

# torneios dentro da edição (não há: cada torneio do ano é uma edição)
TORNEIOS: list[tuple[str, str]] = []
FECHA = r"^NUNCA$"

# grupos marcados por título ("Group A", "Grupo 1")
_GRUPO = r"^(?:Grupo|Group)\s+[“\"]?([A-Z0-9]\w*)\b(?!\s*\()"

# páginas de colunas fixas: (início da coluna do visitante, início da coluna do placar)
COLUNAS: dict[str, tuple[int, int]] = {}


_CP437 = str.maketrans({"‚": "é", "¢": "ó", "¡": "í", "£": "ú", "¤": "ñ", "": "é", "¢": "ó"})


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo)."""
    from explicacoes import CONSERTA_TEXTO
    # travessão no placar ("2–0") em parte das páginas: vira hífen
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_concacaf.texto(PASTA / f"{pagina}.html")]
    # 1996: o título da série com o resumo ao lado ("Quarterfinals:   DC United defeated MetroStars, 2-3 (SO), 1-0, 2-1" e as
    # linhas seguintes do resumo): fica só o título (o resumo era lido como jogo; USA1-016)
    ls = [re.sub(r"^((Quarterfinals|Semifinals|MLS CUP '96):)\s+\S.*\bdefeated\b.*$", r"\1", l) for l in ls]
    ls = ["" if re.match(r"^\s{10,}\S.*\bdefeated\b", l) else l for l in ls]
    # tabelas de 1999 ("32 17  6/ 3  6 65-43 57": V, vitórias/derrotas no shootout, D; as do shootout somam aos empates, como
    # nos outros anos) e de 2002 ("28 12/0  2 13/1  49-49  38": V/V na prorrogação, E, D/D na prorrogação): o formato de
    # sempre, J V E D GP-GC Pts (USA1-008)
    ls = [re.sub(r"^(\s*\d{1,2}\.\s?\S.*?)\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})/\s*(\d{1,2})\s+(\d{1,2})\s+(\d{1,3}-\d{1,3})\s+(\d{1,3})\b",
                 lambda m: f"{m.group(1)}  {m.group(2)}  {m.group(3)}  {int(m.group(4)) + int(m.group(5))}  {m.group(6)}  "
                           f"{m.group(7)}  {m.group(8)}", l) for l in ls]
    ls = [re.sub(r"^(\s*\d{1,2}\.\s?\S.*?)\s+(\d{1,2})\s+(\d{1,2})/(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})/(\d{1,2})\s+(\d{1,3}-\d{1,3})\s+(\d{1,3})\b",
                 lambda m: f"{m.group(1)}  {m.group(2)}  {int(m.group(3)) + int(m.group(4))}  {m.group(5)}  "
                           f"{int(m.group(6)) + int(m.group(7))}  {m.group(8)}  {m.group(9)}", l) for l in ls]
    # páginas com acentos da página de código 437 ("Am‚rica", "Cat¢lica"): voltam ao acento
    ls = [l.translate(_CP437) for l in ls]
    # a página de 2011/12 está em UTF-16: cada letra vem com um caractere nulo
    ls = [l.replace("\x00", "") for l in ls]
    # "San Jose  0-0 Dallas  (27,779) (Dallas wins shootout 2-1)" (MLS 1996-1999): empate decidido nos pênaltis
    def _shootout(m):
        l, quem, a, b = m.string, m.group(1), int(m.group(2)), int(m.group(3))
        mm = re.match(r"^(\S.*?)\s+\d{1,2}-\d{1,2}\s+(\S.*?)\s{2,}", l + "  ")
        casa = mm and chave(quem).split()[0] in chave(mm.group(1))
        return f"[{a}-{b} pen]" if casa else f"[{b}-{a} pen]"
    ls = [re.sub(r"\(([A-Z][\w .'/]*?) wins? (?:the )?shootout,? (\d{1,2})-(\d{1,2})\)", _shootout, l) for l in ls]
    # depois do título dos playoffs, "Round 1" / "Round One" é a 1ª fase dos playoffs (não uma rodada da fase regular)
    po = False
    for k, l in enumerate(ls):
        s = l.strip()
        if re.fullmatch(r"(Championship Playoffs?|MLS Cup Playoffs?|Playoffs?:?)", s):
            po = True
        elif re.fullmatch(r"(Regular Season.*|Final Tables.*)", s):
            po = False
        elif po and re.match(r"^Round (1|One)\b", s):
            ls[k] = "Playoff First Round" + s[len(s.split()[0]) + len(s.split()[1]) + 1:]
    if pagina in COLUNAS:
        a, b = COLUNAS[pagina]
        for k, l in enumerate(ls):
            if len(l) > b and re.search(r"\s\d{1,2}-\d{1,2}\s*$", l) and l[a - 1] == " " and l[a] != " " and not rsssf_concacaf.linha_tabela(l):
                ls[k] = f"{l[:a].rstrip()}  {l[a:b].rstrip()}  {l[b:].strip()}"
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = ls[n].replace(antes, depois)
    return tuple(ls)


def fim_padrao(ls: tuple[str, ...], ini: int) -> int:
    """Primeira linha, depois do primeiro jogo do trecho, que abre outra competição."""
    viu_jogo = False
    for i in range(ini, len(ls)):
        s = ls[i].strip()
        if not viu_jogo:
            viu_jogo = bool(rsssf_concacaf._jogo(ls[i])) or bool(_CELULAS.search(ls[i]))
            continue
        if re.match(FIM_PADRAO, s, re.I):
            return i
    return len(ls)


_CELULA = r"(?:[xX]{3}|\d{1,2}[-*]\d{1,2}|---)"
_CELULAS = re.compile(rf"^(?P<nome>\S.*?|)\s+(?P<cel>{_CELULA}(?:\s+{_CELULA}){{1,}})\s*$")


_IDA_VOLTA = re.compile(r"^(\S.*?)\s+(\d{1,2})-(\d{1,2})\s+(\d{1,2})-(\d{1,2})\s+([^\d\s\[].*?)(\s+\[.*)?\s*\.?\s*$")


def confrontos(ls: list[str], ini: int, fim: int) -> tuple[list[tuple[int, str, str, int, int, bool]], set[int]]:
    """Tabelas de confrontos do trecho: [(linha, mandante, visitante, gm, gv, dado)] e as linhas que fazem parte delas.
    Cabeçalho "Cross-Table", linha de siglas e uma linha por clube (mandante) com uma célula por adversário, na ordem das
    linhas (a diagonal é "xxx"). Linha sem nome: segundo turno do clube de cima, em casa de novo. "0*2": placar dado fora
    de campo (dado=True)."""
    jogos, usadas = [], set()
    i = ini
    while i < fim:
        if not re.match(r"^\s*Cross-?Table", ls[i], re.I):
            i += 1
            continue
        usadas.add(i)
        if len(ls[i].split()) > 1:   # "Crosstable        Bol Des Wil Ori SJo": as siglas na mesma linha do título
            k = i + 1
        else:
            k = i + 1
            while k < fim and not ls[k].strip():
                k += 1
            usadas.add(k)   # linha das siglas
            k += 1
        linhas_m: list[tuple[int, str, list[str]]] = []
        while k < fim and (m := _CELULAS.match(ls[k].replace("\t", "    "))):
            nome = m.group("nome").strip() or (linhas_m[-1][1] if linhas_m else "")
            linhas_m.append((k, nome, m.group("cel").split()))
            usadas.add(k)
            k += 1
        clubes = list(dict.fromkeys(n for _, n, _ in linhas_m))
        for linha, casa, cels in linhas_m:
            assert len(cels) == len(clubes), f"tabela de confrontos com {len(cels)} colunas e {len(clubes)} clubes: linha {linha}"
            for fora, c in zip(clubes, cels):
                if (mm := re.fullmatch(r"(\d{1,2})([-*])(\d{1,2})", c)) and fora != casa:
                    jogos.append((linha, casa, fora, int(mm.group(1)), int(mm.group(3)), mm.group(2) == "*"))
        i = k
    return jogos, usadas


def _torneios(ls: tuple[str, ...], ini: int, fim: int, fases: list[tuple[str, str]]
              ) -> tuple[dict[int, str], dict[int, str], dict[int, bool], dict[int, str]]:
    """Por linha: o torneio em vigor ("" = campeonato), o grupo marcado em título, se a fase de mata-mata lida antes ficou
    velha (título de fase anterior ao começo do torneio em vigor) e a fase do último título."""
    torneio, grupo, fase = "", "", ""
    ini_t, ult_fase = -1, -1
    por_linha, grupos, velha, ult = {}, {}, {}, {}
    for i in range(ini, fim):
        s = ls[i].strip()
        if re.match(FECHA + _FIM, s, re.I):   # a linha inteira (não a nota "...qualify for / Hexagonal Final.")
            torneio, grupo, ini_t = "", "", i
        else:
            for rx, nome in TORNEIOS:
                if re.match(rx, s, re.I):
                    torneio, grupo, ini_t = nome, "", i
                    break
        if (f := next((nome for rx, nome in fases if re.search(rx, s, re.I)), None)) is not None:
            ult_fase, grupo, fase = i, "", f   # fase nova: o grupo da fase anterior não vale mais
        if m := re.match(_GRUPO, s):
            grupo = m.group(1)
        por_linha[i], grupos[i], velha[i], ult[i] = torneio, grupo, ult_fase < ini_t, fase
    return por_linha, grupos, velha, ult


def _vitoria_dada(x: rsssf_concacaf.Jogo) -> None:
    """"[awarded 3-0 win to Barcelona because ...]": pontos para um lado. Vira W.O. (wo_m/wo_v) com o placar de campo, como a
    tabela conta."""
    if rsssf_concacaf._DESFEITA.search(x.nota or ""):   # decisão desfeita depois ("...; annulled"): não vale (RC5-208)
        return
    if x.gm_of is None and x.especial == "awd" and (m := re.match(r"^\s*(\d{1,2})\s*-\s*(\d{1,2}) to \w", x.nota)):
        x.gm_of, x.gv_of = int(m.group(1)), int(m.group(2))
        return
    if x.gm_of is None and x.especial == "awd" and (m := re.match(r"^\s*(?:\(\*+\))?\s*\[?\s*(\d{1,2})\s*-\s*(\d{1,2})\s*\]", x.nota)):
        x.gm_of, x.gv_of = int(m.group(1)), int(m.group(2))
        return
    if re.search(r"award(ed)? of (a )?win to .{2,40}? annulled", x.nota, re.I):   # a decisão caiu: vale o placar de campo
        x.especial = "" if x.gm is not None else x.especial
        return
    # "[awarded to Santa Cruz (originally 0-0) as ...]" (1999): pontos para um lado, gols do campo
    m = re.search(r"(?:awarded (?:(\d{1,2})\s*-\s*(\d{1,2}) )?(?:a )?win to|win awarded to|(?<!points )awarded to(?= [^(]{2,30}\(originally))\s+(.+?)"
                  r"(?:\s+(?:as|because|since|for|after|due|with)\b|\s*\(|[;,.\]]|$)", x.nota, re.I)
    if not m:
        return
    from difflib import SequenceMatcher
    quem = [w for w in rsssf_concacaf.chave(m.group(3)).split() if len(w) > 3]   # "Santa Cruz" x "Real Sta Cruz"; "Gaubira"
    parece = lambda nome: any(SequenceMatcher(None, a, b).ratio() >= 0.75 for a in quem
                              for b in rsssf_concacaf.chave(nome).split() if len(b) > 3)
    casa, fora = parece(x.mandante), parece(x.visitante)
    if casa == fora:
        return
    if m.group(1):
        x.gm, x.gv = int(m.group(1)), int(m.group(2))
    elif x.gm is None and (mo := re.search(r"originally (\d{1,2})\s*-\s*(\d{1,2})", x.nota, re.I)):
        x.gm, x.gv = int(mo.group(1)), int(mo.group(2))
    x.gm_of = x.gv_of = None
    x.especial = "wo_m" if casa else "wo_v"


def _dado_a(x: rsssf_concacaf.Jogo) -> None:
    """"[postponed and then awarded to San Pedro]", "[match awarded to Reforma]", "[awarded match to San Sebastián 0-1]": jogo
    decidido fora de campo a favor de um lado. Com placar na nota, o leitor comum já pôs o placar oficial; sem placar, vira
    W.O. (vitória sem gols, como a tabela conta)."""
    if x.especial not in ("awd", "") or x.gm_of is not None or x.gm is not None:
        return
    m = re.search(r"awarded (?:the )?(?:match |game |points )?to ([^\]\d;,(]+)", x.nota, re.I)
    if not m:
        return
    quem = [w for w in chave(m.group(1)).split() if len(w) > 2 and w not in ("club", "the")]
    casa = any(w in chave(x.mandante).split() for w in quem)
    fora = any(w in chave(x.visitante).split() for w in quem)
    if casa != fora:
        x.especial = "wo_m" if casa else "wo_v"


def _fase(base: str, torneio: str) -> str:
    if not torneio:
        return base
    if base == "":
        return torneio
    if base in ("Final", "Desempate do título"):
        return f"Final do {torneio}"
    if base in ("Semifinal", "Quartas de final", "Oitavas de final", "Fase final", "Segunda fase", "Liguillas",
                "Grupo do rebaixamento"):   # 1995-2002: fases do Apertura e do Clausura do ano
        return f"{base} do {torneio}"
    return base


# fases em que o título "Liguilla B" / "Group A" marca o grupo dos jogos e das tabelas que vêm depois
COM_GRUPO = ("", "Apertura", "Clausura", "Finalización", "Liguillas", "Fase final", "Segunda fase", "Terceira fase",
             "Grupo do rebaixamento")


_COLUNA = {"g": "j", "gp": "j", "m": "j", "pld": "j", "w": "v", "t": "e", "d": "e", "l": "d", "ws": "ws", "sw": "ws", "sow": "ws",
           "ls": "ls", "sl": "ls", "sol": "ls", "gf": "gp", "ga": "gc", "pts": "pts", "points": "pts", "bp": "bp"}


def _cabecalho(s: str) -> list[str] | None:
    """Colunas numéricas de um cabeçalho de tabela ("GP  W  WS  LS  L  GF  GA  Pts", "G W T L GF GA PTS % Att.")."""
    toks = [x.lower().strip(".:") for x in s.split()]
    cols = [_COLUNA[x] for x in toks if x in _COLUNA]
    return cols if {"j", "v", "d"} <= set(cols) and ("pts" in cols or "gp" in cols) else None


_PADRAO = ["j", "v", "e", "d", "gp", "gc", "pts"]


def tabelas_texto(pagina: str, ini: int, fim: int) -> list[rsssf_concacaf.Tabela]:
    """Tabelas do trecho, pelo cabeçalho de cada uma; sem cabeçalho, J V E D GP GC P (com "57-35"). O empate inclui as vitórias e
    as derrotas nos pênaltis (WS, LS: o jogo foi empate). Nome colado no número ("Philadelphia Field Club24") e linha sem gols
    (ASL 1932: "6  3  2  1   8") também valem. O subtítulo logo acima ("Eastern Division") vira o grupo."""
    ls = linhas(pagina)
    saida, tab, cols, grupo = [], None, _PADRAO, ""
    for i in range(ini, min(fim, len(ls))):
        s = ls[i].rstrip()
        if not s.strip():
            tab = None
            continue
        c = _cabecalho(s)
        if c:
            cols, tab = c, None
            continue
        st = s.strip()
        corpo = re.sub(r"^\s*\d{1,2}\s*\.\s*", "", s).strip()
        corpo = re.split(r"\s\.\d{3}\b|\s\d\.\d{2}\b", corpo)[0]          # aproveitamento e público
        corpo = re.sub(r"(\d{1,3})\s*-\s*(\d{1,3})", r"\1 \2", corpo)   # "57-35"
        m = rsssf_concacaf.nome_e_numeros(corpo, cols, s)   # nome com número, posição sem ponto, soma errada (revisão de 03/12)
        if not m or re.match(r"^(Round|Bye|Playoff|CHAMPION|Semi|Final|Div|Conf|Soccer Bowl)", st, re.I):
            if not re.match(r"^[-=_\s]+$", st):
                tab = None
                if len(st) < 45 and not re.search(r"\d", st):
                    grupo = re.sub(r"\s*:$", "", st)
            continue
        nums = [int(x) for x in m.group(2).split()]
        cs = cols
        if len(nums) == len(cs) - 2 and "gp" in cs and "gc" in cs:   # sem gols
            cs = [x for x in cs if x not in ("gp", "gc")]
        elif len(nums) > len(cs):
            nums = nums[:len(cs)]
        if len(nums) != len(cs):
            continue
        r = dict(zip(cs, nums))
        e_ = r.get("e", 0) + r.get("ws", 0) + r.get("ls", 0)
        # soma errada da página (V+E+D diferente de J): dentro de tabela com cabeçalho (ASL: "GP W D L GF GA PTS PCT") a
        # linha fica, como publicada (USA1-002: Harrison 1921/22, Bethlehem 1925/26, Newark 1926/27...)
        if r["v"] + e_ + r["d"] != r["j"] and not (m.soma_aceita or cols is not _PADRAO):
            continue
        nome = re.sub(r"\s+", " ", m.group(1)).strip(" .")
        if re.match(r"^(no|team|pos|gp|g)$", nome, re.I) or len(nome) < 2:
            continue
        mc = re.search(r"\[([^\]]+)\]", m.group(3) or "")
        linha = {"pos": int(mp_.group(1)) if (mp_ := re.match(r"^\s*(\d{1,3})\s*[.)]", s)) else None,   # posição da página (SUR1-001)
                 "nome": nome, "cidade": mc.group(1) if mc else None, "j": r["j"], "v": r["v"], "e": e_, "d": r["d"],
                 "gp": r.get("gp"), "gc": r.get("gc"), "pts": r.get("pts"), "obs": (m.group(3) or "").strip()}
        if re.search(r"head-to-head", grupo, re.I):   # confronto entre os canadenses (2020): não é classificação
            continue
        if tab is None:
            tab = rsssf_concacaf.Tabela(i, grupo, "", grupo=grupo)
            saida.append(tab)
        tab.linhas.append(linha)
    return saida


# páginas que escrevem o visitante primeiro (USA1-004: usa96, "DC United 0-1 San Jose (31,683)" foi no Spartan Stadium, a
# estreia do San Jose; o transfermarkt dá os 160 jogos da fase regular com o mando ao contrário)
VISITANTE_PRIMEIRO = {"usa96"}
_PUBLICO = re.compile(r"\s*\((\d{1,3}(?:,\d{3})+)\)")


def _visitante_primeiro(x: rsssf_concacaf.Jogo) -> None:
    """Troca mandante e visitante (gols, pênaltis e os lados dos autores) e tira o público e o "(aet)" grudados no nome do
    visitante ou na nota ("Los Angeles 1-1 Kansas City (11,041) [3-1 pen]"). A final (MLS Cup, campo neutro) fica como está."""
    pub = _PUBLICO.search(f"{x.visitante} {x.nota}")
    if pub:
        x.publico = int(pub.group(1).replace(",", ""))
    if re.search(r"\(aet\)", x.visitante):
        x.prorrogacao = True
    x.visitante = re.sub(r"\s*\((aet|\d{1,3}(?:,\d{3})+)\)", "", x.visitante).strip()
    x.nota = _PUBLICO.sub("", x.nota).strip()
    if x.fase == "Final":
        return
    x.mandante, x.visitante = x.visitante, x.mandante
    x.gm, x.gv, x.pen_m, x.pen_v, x.gm_of, x.gv_of = x.gv, x.gm, x.pen_v, x.pen_m, x.gv_of, x.gm_of
    if ";" in x.gols_texto:
        a, b = x.gols_texto.split(";", 1)
        x.gols_texto = f"{b.strip()}; {a.strip()}"


def ler(e: Edicao) -> tuple[list[rsssf_concacaf.Jogo], list[rsssf_concacaf.Tabela]]:
    jogos, tabelas = [], []
    externos = espn_jogos(*e.espn) if e.espn is not None else []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        if ini == 0:   # a página abre com outra competição: o campeonato começa no título dele
            ini = next((i for i, l in enumerate(ls) if re.match(INICIO, l.strip())), 0)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        cruz, usadas = confrontos(list(ls), ini, fim)
        # ida e volta numa linha só ("Oriente Petrolero  1-0 0-4 Bolívar"): os gols do primeiro clube vêm primeiro nos dois
        # placares; a volta é na casa do segundo (presumido). A linha vira a ida, e a volta entra como jogo à parte
        voltas = {}
        trecho = [""] * ini
        for i, l in enumerate(ls[ini:fim], ini):
            if i in usadas:
                trecho.append("")
            elif m := _IDA_VOLTA.match(l):
                trecho.append(f"{m.group(1)}  {m.group(2)}-{m.group(3)}  {m.group(6)}{m.group(7) or ''}")
                voltas[i] = (m.group(6), m.group(1), int(m.group(5)), int(m.group(4)))
            else:
                trecho.append(l)
        j, t = rsssf_concacaf.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)
        for x in [x for x in j if x.linha in voltas]:
            casa, fora, gm, gv = voltas[x.linha]
            j.append(rsssf_concacaf.Jogo(x.linha, casa, fora, gm, gv, None, None, x.secao, x.fase, x.grupo, "",
                                    "ida e volta numa linha só; mando da volta presumido", None, texto=x.texto))
            x.nota = (x.nota + "; ida e volta numa linha só").strip("; ")
        for linha, casa, fora, gm, gv, dado in cruz:   # fase e grupo: os da tabela que vem logo depois da tabela de confrontos
            tab = next((x for x in t if x.linha > linha), None)
            x = rsssf_concacaf.Jogo(linha, casa, fora, gm, gv, None, None, "", tab.fase if tab else "", tab.grupo if tab else "",
                               "", "", None, texto=ls[linha].strip())
            if dado:   # placar dado fora de campo; o de campo, quando a nota da página diz, entra em explicacoes.CORRIGE
                x.gm = x.gv = None
                x.gm_of, x.gv_of, x.especial = gm, gv, "awd"
            j.append(x)
        j.sort(key=lambda x: x.linha)
        tor, gru, velha, ult = _torneios(ls, ini, fim, e.fases + FASES)
        if re.search(r"(Apertura|Clausura|Adecuación)$", e.temporada):   # a edição já é o torneio: o título não vira fase
            tor = {}
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            _vitoria_dada(x)
            _dado_a(x)
            if not x.fase and ult.get(x.linha, "").startswith("Desempate"):
                x.fase = ult[x.linha]   # desempate com "Round 1", "Round 2": o leitor comum volta à fase de liga a cada rodada
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            if not x.grupo and gru.get(x.linha) and x.fase in COM_GRUPO:
                x.grupo = gru[x.linha]
        for x in t:
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            x.grupo = x.grupo or (gru.get(x.linha, "") if x.fase in COM_GRUPO else "")
        if pagina in VISITANTE_PRIMEIRO:
            for x in j:
                _visitante_primeiro(x)
        jogos += j
        tabelas += tabelas_texto(pagina, ini, fim)
    for pagina, ini, fim in e.tabelas:   # página que só tem a tabela final
        tabelas += tabelas_texto(pagina, ini, fim)
    if e.wiki is not None:
        import wikipedia_jogos
        jogos += wikipedia_jogos.jogos(e.wiki)
    if externos:   # a ESPN também traz jogos que a página tem: dela, só os que a página não tem (mesmo par até 3 dias antes ou depois)
        from clubes_usa import clube
        par = lambda x: frozenset((clube(x.mandante, e.ano_inicio), clube(x.visitante, e.ano_inicio)))
        dia = lambda d: datetime.strptime(d[:10], "%Y-%m-%d")
        na_pagina = [(par(x), dia(x.data)) for x in jogos if x.data]
        externos = [x for x in externos if not any(p == par(x) and abs((d - dia(x.data)).days) <= 3 for p, d in na_pagina)]
        for x in externos:
            for d0, f in e.espn_fases:
                if x.data >= d0 and f != "*":
                    x.fase = f
                elif x.data >= d0:   # a fase da tabela da página que tem os dois clubes (Hexagonal 1 e 2, rebaixamento)
                    dupla = {clube(x.mandante, e.ano_inicio), clube(x.visitante, e.ano_inicio)}
                    t = next((t for t in tabelas if t.fase and dupla <= {clube(r["nome"], e.ano_inicio) for r in t.linhas}), None)
                    x.fase = t.fase if t else x.fase
        jogos = externos + jogos
    return jogos, tabelas


def _lista() -> list[tuple[str, str, str]]:
    """usachamp.html: [(temporada, campeão, vice)] nos nomes das edições. ASL I: "1921-22  Philadelphia Football Club" (a
    "1930-31" da lista é a temporada "1931"); NASL: "1967  Los Angeles Wolves  [USA]" ("1967 USA" e "1967 NPSL"); MLS:
    "1996  DC United  3-2 Los Angeles Galaxy  [aet]" (campeão e vice da MLS Cup). O vice da ASL e da NASL vem da página da
    liga (vices_texto)."""
    saida, secao = [], ""
    for l in linhas("usachamp"):
        s = l.strip()
        if re.match(r"^(American Soccer League I|North American Soccer League|Major League Soccer)$", s):
            secao = s
            continue
        if re.match(r"^(International Soccer League|Women|National Women|Womens|Number of|About)", s):
            secao = "" if not s.startswith("Number of") else secao
            continue
        m = re.match(r"^(\d{4})(?:-(\d{2}))?\s+(\S.*?)\s*$", s)
        if not m or not secao:
            continue
        a, b, resto = m.group(1), m.group(2), m.group(3)
        if secao.startswith("American"):
            t_ = {"1930-31": "1931"}.get(f"{a}-{b}", f"{a}/{b}" if b else a)
            saida.append((t_, resto, ""))
        elif secao.startswith("North"):
            liga = re.search(r"\[(USA|NPSL)\]", resto)
            saida.append((f"1967 {liga.group(1)}" if liga else a, re.sub(r"\s*\[.*$", "", resto), ""))
        else:
            mm = re.match(r"^(.+?)\s+\d{1,2}-\d{1,2}\s+(.+?)(?:\s+\[.*)?$", resto)
            if mm:
                saida.append((a, mm.group(1).strip(), mm.group(2).strip()))
    return saida


def vices_texto(e: Edicao) -> str:
    """Vice da ASL e da NASL: o perdedor da final, na página da liga ("CHAMPIONSHIP: Atlanta defeated San Diego 0-0, 3-0",
    "SOCCER BOWL-77: New York defeated Seattle 2-1")."""
    for pagina, ini, fim in e.tabelas:
        for l in linhas(pagina)[ini:fim]:
            m = re.match(r"^\s*(CHAMPIONS?HIP(?: SERIES-?\S*)?|SOCCER BOWL-\S*)\s*:?\s+(.+?) defeated (.+?)(?:\s+(?:on|in)\b|\s+\d|,|\.?\s*$)", l)
            if m:
                return m.group(3).strip()
    return ""


def campeoes() -> dict[str, str]:
    return {t: c for t, c, _ in _lista()}


def vices() -> dict[str, str]:
    return {t: v for t, _, v in _lista() if v}


def secao_do_ano(ano: int) -> tuple[str, int, int] | None:
    """(Não usado: todas as edições têm página própria.)"""
    return None


def tabela_parcial(ano: int) -> rsssf_concacaf.Tabela | None:
    """(Não usado.)"""
    return None


def _fuso(utc: datetime) -> timedelta:
    """Horário de Nova York (a ESPN não diz o fuso do estádio; a data do jogo é a do leste dos EUA)."""
    from zoneinfo import ZoneInfo
    return -utc.astimezone(ZoneInfo("America/New_York")).utcoffset()


def espn_jogos(ini: str, fim: str) -> list[rsssf_concacaf.Jogo]:
    """Jogos encerrados da ESPN (liga usa.1) entre as datas, no horário de Nova York (texto "espn:<id>")."""
    saida = []
    for a in range(int(ini[:4]), int(fim[:4]) + 1):
        f = PASTA_DADOS / "espn" / f"usa1_{a}.json"
        for g in json.loads(f.read_text(encoding="utf-8")) if f.exists() else []:
            utc = datetime.fromisoformat(g["data_hora"].replace("Z", "+00:00"))
            d = (utc - _fuso(utc)).date().isoformat()
            if not ini <= d <= fim or g["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL") or g["gols_mandante"] in (None, ""):
                continue
            saida.append(rsssf_concacaf.Jogo(linha=len(saida), mandante=g["mandante"], visitante=g["visitante"],
                                        gm=int(g["gols_mandante"]), gv=int(g["gols_visitante"]), data=d, texto=f"espn:{g['id']}"))
    return saida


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
        print(f"{e.temporada:14s} {len(js):4d} jogos  {len(ts):2d} tabelas  fases {fases}")
