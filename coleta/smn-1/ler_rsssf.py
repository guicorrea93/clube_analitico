"""Lê os jogos de cada edição da 1ª divisão de Saint-Martin nas páginas da RSSSF (data/coleta/smn-1/rsssf/) com o leitor
comum (rsssf_concacaf); as tabelas com o leitor próprio (tabelas_texto). (Copiado de coleta/aia-1/ em 23/12/2026; a ESPN não
cobre a liga.)

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() e vices() -> {temporada: nome como na página}.
Uso direto: python coleta/smn-1/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
    # Saint-Martin: o "SMFA Playoff" de 2015/16 (grupos, semifinais, 3º lugar e final, depois da fase regular) é a fase final
    # que decidiu o título; "Regular Season" (2014/15, 2015/16) e "Regular Stage" (2020/21) são a fase de liga
    (r"^SMFA Playoff" + _FIM, "Fase final"),
    # Anguila: a final única de 2004 ("Season Final"), a final mata-mata que decidiu o título de 2005/06 ("Knock-Out Final (for
    # championship)") e a disputa do 5º lugar do playoff de 2022 ("Fifth Place Math", sic)
    (r"^Season Final( \[.*\])?" + _FIM, "Final"),
    (r"^Knock-Out Final \(for championship\)( \[.*\])?" + _FIM, "Final"),
    (r"^Fifth Place Mat(c)?h( \[.*\])?" + _FIM, "Disputa do 5º lugar"),
    # Belize: o "Championship Playoff" é o quadrangular de pontos corridos antes da final ("Championship Final", "Championship
    # Decider", "Regent's Cup Championship Series"); "Playoff"/"Playoffs" sozinho também (1999/00, 2004, 2006; nos anos em que é
    # mata-mata vêm logo os títulos "Quarterfinals"/"Semifinals"); "Semifinal Playoff" (1991)
    (r"^Championship Playoff:?( \(.*\))?" + _FIM, "Fase final"),
    (r"^(Playoffs?|Post-Season Playoffs|Playoff \(played as double round robin\))" + _FIM, "Fase final"),
    (r"^(Championship Decider|Regent.s Cup Championship Series)" + _FIM, "Final"),
    (r"^Semifinal Playoff( \[.*\])?" + _FIM, "Semifinal"),
    # Cuba: a fase de grupos ("Elimination Phase") e a 2ª fase ("Second Phase (Quintos de Final)"); 2013: a fase
    # classificatória ("Qualifying Stage (Apertura)") antes da fase de liga ("Regular Stage (Clausura)")
    (r"^Elimination Phase" + _FIM, ""),
    (r"^Octogonal( \(.*\))?" + _FIM, "Segunda fase"),   # 1999/00: "Octogonal (Cuartos de Finales)"
    (r"^Second (Phase|Stage) \(.*\)" + _FIM, "Segunda fase"),
    (r"^Qualifying Stage( \(.*\))?" + _FIM, "Fase classificatória"),
    (r"^Regular Stage \(.*\)" + _FIM, ""),
    # São Cristóvão e Névis: a fase final ("Super Four", "Final Four", "Super Six", "Final Stage") e a fase de liga ("Regular
    # Phase")
    (r"^(Super (Four|Six|Seven)( Playoffs?| Series)?|Final Four|Final Stage)( \[.*\])?" + _FIM, "Fase final"),
    (r"^Regular Phase" + _FIM, ""),
    (r"^Championship Final \(.*\)" + _FIM, "Final"),
    # República Dominicana: a liguilha de 2018 ("Championship Playoff (Liguilla)", com "Group Stage" e "Knockout Stage")
    (r"^Championship Playoff \(Liguilla\)" + _FIM, "Fase final"),
    # Nicarágua: "Apertura Final" (2006/07), "Overall Championship Final" (2005/06)
    (r"^(Apertura|Clausura) Final( \[.*\])?" + _FIM, "Final"),
    (r"^Overall Championship Final( \[.*\])?" + _FIM, "Final"),
    (r"^Third Place (Match|Playoff)( \[.*\])?" + _FIM, "Disputa do 3º lugar"),
    # 2005 Clausura: "Fase Hexagonal"; 2000/01: "Pentagonal A (Championship)" e "Pentagonal B (Relegation)"
    (r"^Fase (Hexagonal|Pentagonal|Final)( \[.*\])?" + _FIM, "Fase final"),
    (r"^Pentagonal A \(Championship\)" + _FIM, "Fase final"),
    (r"^Pentagonal B \(Relegation\)" + _FIM, "Grupo do rebaixamento"),
    # 1989 e 1990: "Hexagonal (played as single round robin)"; 1995/96: "Semifinals (Sep 22)"
    (r"^Hexagonal \(played as single round robin\)" + _FIM, "Fase final"),
    (r"^Semi-?finals? \((\w{3} \d{1,2})\)" + _FIM, "Semifinal"),
    # Honduras: a final entre os vencedores dos grupos (2020/21), a "Finalísima" que decide o título, a repescagem dos playoffs
    (r"^Final de Grupos( \[.*\])?" + _FIM, "Final dos grupos"),
    (r"^Final[íi]sima( \[.*\])?" + _FIM, "Finalíssima"),
    (r"^Repechaje( \[.*\])?" + _FIM, "Repescagem"),
    (r"^Triangulares( \[.*\])?" + _FIM, "Triangulares"),   # (nome próprio: depois de "Fase final", "Grupo A" voltaria à fase regular)
    (r"^(Second Stage Liguilla|Liguilla)( \[.*\])?" + _FIM, "Fase final"),
    (r"^(First Round|Playoffs( \[.*\])?)" + _FIM, "Quartas de final"),
    (r"^(Repechaje|Reclasificaci[oó]n|Play-?off for .*|Extra match.*|Desempate.*|Playoff)( \[.*\])?" + _FIM, "Desempate do título"),
    (r"^(Quarter-?finals?|Cuartos de final)( \[.*\])?" + _FIM, "Quartas de final"),
    (r"^(Semi-?finals?|Semifinales)( \[.*\])?" + _FIM, "Semifinal"),
    (r"^(Grand Final|Gran Final|Final|Finals|Final \(.*\)|Championship Final|National Final|Championship Playoff)( \[.*\])?" + _FIM,
     "Final"),
    (r"^(Cuadrangular(es)? (Permanencia|por el descenso|de descenso).*|Relegation (Group|Round|Playoff).*)" + _FIM, "Grupo do rebaixamento"),
    (r"^(Semifinal Stage|Cuadrangulares por el T[ií]tulo|Cuadrangulares)( \[.*\])?" + _FIM, "Fase final"),
    (r"^(Second Phase)( \[.*\])?" + _FIM, "Segunda fase"),
    (r"^(Pentagonal( Final)?|Cuadrangular( Final)?|Hexagonal( Final)?|Triangular( Final)?|Final Round|Final Stage|Liguilla|"
     r"Championship (Round|Group)|Second Stage|Segunda Fase|Playoff Stage)( \[.*\])?" + _FIM, "Fase final"),
    (r"^(First Stage|Regular Stage|Primera Fase|Regular Season)( \[.*\])?" + _FIM, ""),
]

# título que abre o campeonato numa página que começa por outra competição (os trechos já dizem onde começa)
INICIO = r"^NUNCA$"

# torneios dentro da edição (2005/06 a 2016/17: Apertura e Clausura são fases da temporada; nas outras, cada torneio do ano é
# uma edição e o título não vira fase)
TORNEIOS: list[tuple[str, str]] = [(r"^(Torneo (de )?)?Apertura( \d{4})?( \(.*\))?:?$", "Apertura"),
                                   (r"^(Torneo (de )?)?Clausura( \d{4})?( \(.*\))?:?$", "Clausura"),
                                   # Guiana 2015/16: os dois torneios da Elite League
                                   (r"^League Genesis$", "Genesis"), (r"^League Finale$", "Finale")]
FECHA = (r"^(Championship Final|Aggregate Table|Overall Table|Tabla Acumulada|National Final|Grand Final|Gran Final|Final \(.*\)|Championship Playoff|"
         r"Overall Championship Final|Second Phase|Cuadrangular.*)")

# grupos marcados por título ("Group A", "Grupo 1")
# Santa Lúcia 2005/06: as zonas ("Northern Zone", "Southern Zone") são os grupos; Antígua 1999/00: "inter-group" (o jogo
# entre clubes dos dois grupos)
_GRUPO = r"^(?:(?:Grupo|Group)\s+[“\"]?([A-Z0-9]\w*)\b(?!\s*\()|((?:North|South|East|West)\w* Zone)$|(inter-group)$|Zone ([A-Z0-9]{1,2})$)"

# página em que a rodada só vale para os primeiros jogos: página -> linha a partir da qual os jogos ficam sem rodada (2008/09:
# "Round 1" e depois só datas, até a última rodada)
SEM_RODADA: dict[str, int] = {"anguilla09": 18,
                               # Saint-Martin 2015/16: os jogos do SMFA Playoff herdavam a 10ª rodada da fase regular
                               "frant2016": 1135}

# páginas de colunas fixas: (início da coluna do visitante, início da coluna do placar)
COLUNAS: dict[str, tuple[int, int]] = {}

# tabela de confrontos simétrica (turno único: cada célula é o placar do jogo do ponto de vista do clube da linha, e a mesma
# partida aparece duas vezes, uma de cada lado): só vale a metade de cima da diagonal, sem mando conhecido. Saint-Martin
# 1999/00, quadrangular final ("Cross-Table Playoff": Junior Stars x Sporting Club 2-1 e Sporting Club x Junior Stars 1-2)
CRUZ_SIMETRICA: set[str] = {"stmartin00"}

# Saint-Martin: data que não é data de um dia só (herdada pelos jogos de baixo quando o leitor não a lê): "[tba]", "[Mar ?]",
# "Round 6 [May ?]:", "Round 8 [Mar 25?]", dois dias ("[Jan 29,30]", "[Feb 2,3?]") e "[dates?; originally fixtured Jan
# 24-26]" viram "[date unknown]" (o leitor comum não herda essa data)
_SEM_DATA = re.compile(r"^(\s*(?:Round \d+\s*)?)\[(?:tba|[A-Z][a-z]{2} ?\?|[A-Z][a-z]{2} \d{1,2}\?|[A-Z][a-z]{2} \d{1,2} ?, ?\d{1,2}\??|"
                       r"dates?\s*\?[^\]]*)\]:?\s*$")


_CP437 = str.maketrans({"‚": "é", "¢": "ó", "¡": "í", "£": "ú", "¤": "ñ", "": "é", "¢": "ó"})


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo)."""
    from explicacoes import CONSERTA_TEXTO
    # travessão no placar ("2–0") em parte das páginas: vira hífen
    # "O&M" (Universidad Organización y Métodos): o "&" não é letra e o leitor não pega o jogo; vira "OyM"
    ls = [l.replace("–", "-").replace("—", "-").replace("O&M", "OyM") for l in rsssf_concacaf.texto(PASTA / f"{pagina}.html")]
    # páginas com acentos da página de código 437 ("Am‚rica", "Cat¢lica"): voltam ao acento
    ls = [l.translate(_CP437) for l in ls]
    # São Vicente: o "3" de "System 3" era lido como o número de jogos na tabela ("5.System 3   7  4  0  3 ..."): vira
    # "System Three" (o mesmo clube, clubes_smn.py)
    if pagina.startswith("stvin"):
        ls = [re.sub(r"\bSystem 3\b", "System Three", l) for l in ls]
    # Belize 2007 e 2007/08: o leitor comum descarta o jogo cujo mandante termina em "'s" (o minuto do gol, "58'"): "Santel's" e
    # "Costa Del Sol Nairi's" perdem o apóstrofo (o mesmo clube, clubes_smn.py)
    if pagina in ("belize07a", "belize08"):
        ls = [l.replace("Santel's", "Santels").replace("Nairi's", "Nairis") for l in ls]
    # Anguila 2018 a 2026: o leitor comum descarta o jogo cujo mandante tem o apóstrofo no fim ("ALHCS Spartan Int'l", lido
    # como o minuto de um gol): "Int'l" perde o apóstrofo (o mesmo clube, clubes_smn.py)
    if pagina.startswith("anguilla"):
        ls = [l.replace("Int'l", "Intl") for l in ls]
    # Bermudas 1995/96: os jogos vêm como "Southampton-Vasco 1-3" (os dois nomes ligados por hífen): vira "Southampton  1-3  Vasco"
    if pagina == "berm96":
        ls = [re.sub(r"^([A-Za-z][A-Za-z .']*?)-([A-Za-z][A-Za-z .']*?)\s+(\d{1,2})-(\d{1,2})\s*$", r"\1  \3-\4  \2", l) for l in ls]
    # "América  bt  Diriangén" (1988), "Jalapa  bt  Matagalpa  [score unknown]" (1998/99): só quem venceu, sem placar
    # (como no sur-1): vira "w-l"/"l-w" com a nota "[bt]"/"[lt]". Com a nota de W.O. ("[forfeit]", "[Estelí dns]",
    # "[forfeit; Matagalpa did not show]") fica a nota: é W.O. Os empates sem placar ("drw") ficam de fora
    def _so_vencedor(l):
        m = re.match(r"^([A-Za-zÀ-ÿ][^\[]*?\S)\s+(bt|lt)\s+(\S[^\[]*?\S)\s*(\[.*)?$", l)
        if not m:
            return l
        wl = "w-l" if m.group(2) == "bt" else "l-w"
        nota = m.group(4) or ""
        if re.search(r"forfeit|dns|did not show|w/o", nota, re.I):
            return f"{m.group(1)}  {wl}  {m.group(3)}  {nota}"
        return rsssf_concacaf.linha_so_vencedor(m.group(1), m.group(2), m.group(3), nota)   # a nota da página vai junto (RC5-227)
    ls = [_so_vencedor(l) for l in ls]
    # Cuba 1999/00 a 2002/03: empates decididos nos pênaltis, a tabela dá "vencidos/perdidos" nos pênaltis ("11  1/ 1  1"): a
    # coluna de empates vira a soma (a pontuação vai em edicoes.pontos_fora)
    # Santa Lúcia 2000, 2003/04 e 2005/06: o empate com gols vale 2 pontos e o 0-0 vale 1, e a tabela dá "empates com gols/0-0"
    # ("10  6  0/2  2"): a coluna de empates vira a soma, do mesmo jeito
    if pagina in ("cuba00", "cuba01", "cuba02", "cuba03", "stlucia00", "stlucia03", "stlucia05"):
        ls = [re.sub(r"^(\s*\d+\.\D+?\s+\d+\s+\d+\s+)(\d+)/\s?(\d+)(?=\s)",
                     lambda m: f"{m.group(1)}{int(m.group(2)) + int(m.group(3))}  ", l) for l in ls]
    # Cuba 1966 e 1967: a data vem no começo do jogo ("20-Nov-66 Matanzas  6-3 Vegueros"): vai para a nota do jogo, que o
    # leitor comum lê como a data dele ("[Nov 20, 1966]")
    def _data_na_frente(l: str) -> str:
        m = re.match(r"^\s*(\d{1,2})-([A-Z][a-z]{2})-(\d\d)\s+(\S.*)$", l)
        if not m:
            return l
        data = f"{m.group(2)} {int(m.group(1))}, 19{m.group(3)}"
        resto = m.group(4).rstrip()
        return resto.replace("[", f"[{data}; ", 1) if "[" in resto else f"{resto}  [{data}]"
    ls = [_data_na_frente(l) for l in ls]
    # São Cristóvão e Névis: "St Paul's U.", "St Peter's" no começo da linha: o leitor não pega o jogo com o apóstrofo (o
    # nome fica "St Pauls", "St Peters", que a regra do clube aceita); "U." no fim do nome vira "United"
    ls = [re.sub(r"^(St\.? [A-Z][a-z]+)'s( U\.(?=\s))?", lambda m: m.group(1) + "s" + (" United" if m.group(2) else ""), l)
          for l in ls]
    # São Cristóvão e Névis: o 3º jogo da final que não precisou ser jogado ("Third Leg [Aug 1, if necessary]", "[...; cancelled
    # as Newtown already won]", "(not played due to irrelevance)") sai, com o "n/p" que a página põe nele
    for k in range(1, len(ls)):
        if re.search(r"Third Leg.*(if necessary|cancelled|not played)", ls[k - 1]) and re.search(r"\sn/p\s|\s-\s", ls[k]):
            ls[k] = ""
    # Guiana: data só com o mês e "?" ("[Oct ?]", "[Jul/Aug?]", "[date ?]"): a data não é conhecida, e os jogos de baixo não
    # herdam a de cima
    ls = [re.sub(r"^\s*\[(?:[A-Z][a-z]{2}(?:/[A-Z][a-z]{2})?|dates?) ?\?\]\s*$", "[date unknown]", l) for l in ls]
    # Saint-Martin: "[tba]", "Round 8 [Mar 25?]", "[Jan 29,30]", "[dates?; originally ...]" (ver _SEM_DATA)
    if pagina.startswith(("stmartin", "frant")):
        ls = [_SEM_DATA.sub(r"\1[date unknown]", l) for l in ls]
    # Saint-Martin 2011/12: a tabela vem sem os gols ("12  9  3  0    -    42"): o traço sai e a linha fica com J V E D e os
    # pontos (o leitor de tabelas aceita a linha sem gols)
    if pagina == "frant2012":
        ls = [re.sub(r"^(\s*\d{1,2}\.\D+?(?:\s+\d+){4})\s+-\s+(\d+)", r"\1  \2", l) for l in ls]
    # Guiana 2013/14: empates decididos nos pênaltis, a tabela dá "vencidos/perdidos" nos pênaltis ("10  1/2  2"): a coluna
    # de empates vira a soma (a pontuação vai em edicoes.pontos_fora)
    if pagina == "guyana2013":
        ls = [re.sub(r"^(\s*\d+\.\D+?\s+\d+\s+\d+\s+)(\d+)/(\d+)(?=\s)",
                     lambda m: f"{m.group(1)}{int(m.group(2)) + int(m.group(3))}  ", l) for l in ls]
    # a página de 2011/12 está em UTF-16: cada letra vem com um caractere nulo
    ls = [l.replace("\x00", "") for l in ls]
    # nome colado no placar ("Walter Ferretti1-0 Masachapa", nica03): separa (não em linha de tabela, que começa pela posição)
    ls = [re.sub(r"^([A-Za-zÀ-ÿ][^\d\[]*?[A-Za-zÀ-ÿ.])(\d{1,2}-\d{1,2}\s+[A-Za-zÀ-ÿ])", r"\1 \2", l) for l in ls]
    # "San Jose  0-0 Dallas  (27,779) (Dallas wins shootout 2-1)" (MLS 1996-1999): empate decidido nos pênaltis
    def _shootout(m):
        l, quem, a, b = m.string, m.group(1), int(m.group(2)), int(m.group(3))
        mm = re.match(r"^(\S.*?)\s+\d{1,2}-\d{1,2}\s+(\S.*?)\s{2,}", l + "  ")
        casa = mm and chave(quem).split()[0] in chave(mm.group(1))
        return f"[{a}-{b} pen]" if casa else f"[{b}-{a} pen]"
    ls = [re.sub(r"\(([A-Z][\w .'/]*?) wins? (?:the )?shootout,? (\d{1,2})-(\d{1,2})\)", _shootout, l) for l in ls]
    # "Belen  1-1 Saprissa (Saprissa 4-2 pen)" (1996/97: empate decidido nos pênaltis): vira a nota "[x-y pen]" na ordem do jogo
    def _pen_nome(m):
        casa, gm, gv, fora, quem, a, b = m.groups()
        if a is None:
            return f"{casa}  {gm}-{gv}  {fora}  [won on penalties by {quem}]"
        venceu_casa = chave(quem).split()[0] in chave(casa)
        pm, pv = (a, b) if venceu_casa else (b, a)
        return f"{casa}  {gm}-{gv}  {fora}  [{pm}-{pv} pen]"
    ls = [re.sub(r"^(\S.*?)\s+(\d{1,2})-(\d{1,2})\s+(\S.*?)\s*\(([^()]*?)\s+(?:(\d{1,2})-(\d{1,2})\s+)?(?:on\s+)?pen\)\s*$",
                 _pen_nome, l) for l in ls]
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


def confrontos(ls: list[str], ini: int, fim: int, simetrica: bool = False
               ) -> tuple[list[tuple[int, str, str, int, int, bool]], set[int]]:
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
        # (a tabela simétrica de 1999/00 tem um espaço antes do nome do clube; ela não tem linha sem nome)
        while k < fim and (m := _CELULAS.match(ls[k].replace("\t", "    ").lstrip() if simetrica else ls[k].replace("\t", "    "))):
            nome = m.group("nome").strip() or (linhas_m[-1][1] if linhas_m else "")
            linhas_m.append((k, nome, m.group("cel").split()))
            usadas.add(k)
            k += 1
        clubes = list(dict.fromkeys(n for _, n, _ in linhas_m))
        for linha, casa, cels in linhas_m:
            assert len(cels) == len(clubes), f"tabela de confrontos com {len(cels)} colunas e {len(clubes)} clubes: linha {linha}"
            for q, (fora, c) in enumerate(zip(clubes, cels)):
                if simetrica and q <= clubes.index(casa):   # (só a metade de cima da diagonal: cada jogo uma vez)
                    continue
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
            grupo = m.group(1) or m.group(2) or ("Interzonal" if m.group(3) else "") or m.group(4)   # São Vicente: "Zone A"
        por_linha[i], grupos[i], velha[i], ult[i] = torneio, grupo, ult_fase < ini_t, fase
    return por_linha, grupos, velha, ult


def _vitoria_dada(x: rsssf_concacaf.Jogo) -> None:
    """"[awarded 3-0 win to Barcelona because ...]": pontos para um lado. Vira W.O. (wo_m/wo_v) com o placar de campo, como a
    tabela conta."""
    if rsssf_concacaf._DESFEITA.search(x.nota or ""):   # decisão desfeita depois ("...; annulled"): não vale (RC5-208)
        return
    # "[awd 3-0, Diriangén dns]" (nica00)
    if x.gm_of is None and x.especial == "awd" and (m := re.match(r"^\s*(?:awd|awarded)\s+(\d{1,2})\s*-\s*(\d{1,2})\b", x.nota)):
        x.gm_of, x.gv_of = int(m.group(1)), int(m.group(2))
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
                "Grupo do rebaixamento", "Disputa do 3º lugar"):   # 1995-2002: fases do Apertura e do Clausura do ano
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
                    # "Final Table:", "Halfway Table:", "First Round Table:" não são nome de grupo (os jogos herdavam o
                    # "grupo" Final Table quando a fase tem duas tabelas; vinha do hon-1); nem nota ("[date?]", "for the ...")
                    if re.search(r"\bTables?\b", grupo, re.I) or re.match(r"^[\[a-z]", grupo) or grupo.endswith(".") or re.search(r"[\],;]|\s(bt|lt|drw|-|n/p|w-l|l-w)\s", grupo):
                        grupo = ""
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
        if r["v"] + e_ + r["d"] != r["j"] and not m.soma_aceita:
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


def ler(e: Edicao) -> tuple[list[rsssf_concacaf.Jogo], list[rsssf_concacaf.Tabela]]:
    jogos, tabelas = [], []
    externos = espn_jogos(*e.espn) if e.espn is not None else []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
        if ini == 0:   # a página abre com outra competição: o campeonato começa no título dele
            ini = next((i for i, l in enumerate(ls) if re.match(INICIO, l.strip())), 0)
        fim = fim if fim is not None else fim_padrao(ls, ini)
        cruz, usadas = confrontos(list(ls), ini, fim, pagina in CRUZ_SIMETRICA)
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
            if pagina in CRUZ_SIMETRICA:   # (1999/00: a tabela de confrontos vem logo depois da tabela da fase)
                tab = next((x for x in reversed(t) if x.linha < linha), tab)
            x = rsssf_concacaf.Jogo(linha, casa, fora, gm, gv, None, None, "", tab.fase if tab else "", tab.grupo if tab else "",
                               "", "mando não conhecido (tabela de confrontos simétrica)" if pagina in CRUZ_SIMETRICA else "",
                               None, texto=ls[linha].strip())
            if dado:   # placar dado fora de campo; o de campo, quando a nota da página diz, entra em explicacoes.CORRIGE
                x.gm = x.gv = None
                x.gm_of, x.gv_of, x.especial = gm, gv, "awd"
            j.append(x)
        j.sort(key=lambda x: x.linha)
        # jogo abandonado e completado depois ("abd" e, dias depois, o mesmo jogo com "[remaining 50']"): fica só a continuação
        for x in [x for x in j if x.especial == "abd"]:
            if any(y.mandante == x.mandante and y.visitante == x.visitante and re.search(r"remaining|second half", y.nota, re.I) and y.linha > x.linha
                   for y in j):
                j.remove(x)
        tor, gru, velha, ult = _torneios(ls, ini, fim, e.fases + FASES)
        if not e.torneios:   # a edição já é o torneio (ou não tem torneios): o título não vira fase
            tor = {}
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            if pagina in SEM_RODADA and x.linha >= SEM_RODADA[pagina]:
                x.rodada = None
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
        jogos += j
        for x in tabelas_texto(pagina, ini, fim):   # a tabela fica no torneio do ano em que está (Apertura, Clausura)
            x.fase = _fase("", tor.get(x.linha, ""))
            x.grupo = x.grupo or gru.get(x.linha, "")   # Santa Lúcia 2005/06: a zona (Northern Zone, Southern Zone)
            tabelas.append(x)
    for pagina, ini, fim in e.tabelas:   # página que só tem a tabela final
        tabelas += tabelas_texto(pagina, ini, fim)
    if e.wiki is not None:
        import wikipedia_jogos
        jogos += wikipedia_jogos.jogos(e.wiki)
    if externos:   # a ESPN também traz jogos que a página tem: dela, só os que a página não tem (mesmo par até 3 dias antes ou depois)
        from clubes_smn import clube
        par = lambda x: frozenset((clube(x.mandante, e.ano_inicio), clube(x.visitante, e.ano_inicio)))
        dia = lambda d: datetime.strptime(d[:10], "%Y-%m-%d")
        na_pagina = [(par(x), dia(x.data)) for x in jogos if x.data]
        corte = min((x.data for x in jogos if x.data and x.fase), default=None)   # a fase final é a da página
        if corte:
            externos = [x for x in externos if x.data < corte]
        else:   # a fase final da página sem data: saem da ESPN os últimos jogos que são confrontos dela
            pares_po = {par(x) for x in jogos if x.fase}
            externos.sort(key=lambda x: x.data)
            while externos and pares_po and par(externos[-1]) in pares_po:
                externos.pop()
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
    """stmartinchamp.html, seção "Saint-Martin": [(temporada, campeão, vice)] de 1970/71 a 2024/25 (a lista não dá o vice).
    "not known" (1970), "not held due to cyclones" (2017/18), "abandoned" (2018/19) e "not held" (2019/20) não entram; a
    nota entre colchetes ("[other sources: Junior Stars]", 2005/06) sai do nome; a contagem de títulos e a seção de
    Saint-Barthélemy também não entram."""
    saida = []
    dentro = False
    for l in linhas("stmartinchamp"):
        s = l.strip()
        if s == "Saint-Martin":
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*)$", s)
        if not m or re.match(r"^(not known|not held|abandoned)\b", m.group(2).strip()):
            continue
        saida.append((m.group(1), re.sub(r"\s*\[.*$", "", m.group(2)).strip(), ""))
    return saida


def vices_texto(e: Edicao) -> str:
    """(Não usado: a lista de campeões traz o vice.)"""
    return ""


def campeoes() -> dict[str, str]:
    return {t: c for t, c, _ in _lista()}


# vice que a lista não dá e a página da temporada dá (edição com parte dos jogos, sem tabela)
VICES_PAGINA: dict[str, str] = {}


def vices() -> dict[str, str]:
    return {t: v for t, _, v in _lista() if v} | VICES_PAGINA


def secao_do_ano(ano: int) -> tuple[str, int, int] | None:
    """(Não usado: todas as edições têm página própria.)"""
    return None


def tabela_parcial(ano: int) -> rsssf_concacaf.Tabela | None:
    """(Não usado.)"""
    return None


def _fuso(utc: datetime) -> timedelta:
    """(Não usado: a ESPN não cobre a liga.) Horário de Honduras (UTC-6)."""
    from zoneinfo import ZoneInfo
    return -utc.astimezone(ZoneInfo("America/Tegucigalpa")).utcoffset()


def espn_jogos(ini: str, fim: str) -> list[rsssf_concacaf.Jogo]:
    """Jogos encerrados da ESPN (liga hon.1) entre as datas, no horário de Honduras (texto "espn:<id>")."""
    saida = []
    for a in range(int(ini[:4]), int(fim[:4]) + 1):
        f = PASTA_DADOS / "espn" / f"hon1_{a}.json"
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
