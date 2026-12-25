"""Lê os jogos de cada edição da ven-3: trechos da seção do 3º nível ("Third Level", "Aspirantes", "Segunda División B",
"Tercera División") das páginas anuais da RSSSF (data/coleta/ven-1/rsssf/, só leitura) com o leitor comum (rsssf_sul) e as
regras do leitor da ven-2 (as mesmas páginas: ida e volta numa linha só, tabelas de confrontos, Apertura e Clausura); a
Wikipédia em espanhol (wikipedia_jogos.py, wiki_tabelas.py) nas edições de 2009/10 em diante.

Os torneios do ano (Apertura, Clausura) viram prefixo da fase ("Apertura", "Apertura: Final"); a final do ano e a promoção
ficam sem prefixo.

Uso como biblioteca: ler(edicao) -> (jogos, tabelas); campeoes() -> {temporada: campeão como na lista}; vices().
Uso direto: python coleta/ven-3/ler_rsssf.py [temporada ...]   (resumo de jogos e tabelas por edição)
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
from edicoes import EDICOES, FIM_PADRAO, PASTA_DADOS, PASTA_VEN1, Edicao  # noqa: E402

# fases reconhecidas pelo título (a primeira que casa vale); vale para todas as edições
# fim de título de fase de liga: a linha inteira (a nota que quebra a linha, "...qualified for" / "Octogonal Final.", não vale)
_FIM = r"\s*:?\s*(\[[^\]]*\])?$"
PROMOCAO = wikipedia_jogos.PROMOCAO
FASES = [
    # ven-2: o playoff do 2º colocado contra um clube da 1ª divisão ("Promotion/Relegation Playoff", 2001/02-2004/05)
    (r"^Promotion/Relegation Playoff" + _FIM, PROMOCAO),
    # ven-2: a final do ano ("Final 2003-04") e as finais dos torneios ("Final Apertura 2002", "Final Clausura")
    (r"^Final \d{4}-\d{2}" + _FIM, "Final"),
    (r"^Final (Apertura|Clausura)( \d{4})?" + _FIM, "Final"),
    (r"^(Relegation (Group|Round|Liguilla|Table)|Liguilla (de |del |por el )?(No )?Descenso|Hexagonal (por|para) el no descenso"
     r"( de categor[ií]a)?|Cuadrangular del No-Descenso|Liguilla No Descenso)" + _FIM, "Grupo do rebaixamento"),
    (r"^(Liguillas|Liguilla Pre Libertadores|Cuadrangular (Libertadores|Pre-Conmebol)|Hexagonal para Copa Libertadores( de America)?|"
     r"Liguilla [ABC] \(.*\))" + _FIM, "Liguillas"),
    (r"^Hexagonal 2" + _FIM, "Hexagonal 2"),
    (r"^Hexagonal B" + _FIM, "Hexagonal B"),   # 2021: 7º a 11º, depois da "Championship Final" (VEN1-001)
    (r"^(Championship (Group|Round|Liguilla)|Liguilla Final|Final Liguilla|Final (Group|Round|Stage|Phase)|Hexagonal Final|"
     r"Hexagonal Clausura|Hexagonal 1|Cuadrangular [Ff]inal|Octogonal Final|Liguilla|Playoff Stage)" + _FIM,
     "Fase final"),   # Playoff Stage (1963): grupo antes da final
    # grupos antes da final ("Grupo A", "Group A" logo depois: o leitor comum volta à fase de grupos depois de "Fase final")
    (r"^(Liguilla \(Cuadrangulares\)|Semifinal Stage)" + _FIM, "Liguillas"),   # 2021-2025; 1981
    (r"^Playoff \(in [A-Z]\w+\)" + _FIM, "Desempate da segunda fase"),   # 1977: desempate do grupo da 2ª fase
    (r"^(First Stage|First Phase|Phase 1|Regular (Season|Stage)|Primera Etapa)( \((First Stage|Torneo Apertura|Apertura)\))?" + _FIM, ""),
    (r"^(Second (Stage|Phase)|Segunda Etapa|Octogonal)( \(Second Stage\))?" + _FIM, "Segunda fase"),
    (r"^((Third|Thirth) (Stage|Phase)|Tercera Etapa)( \(Third Stage\))?" + _FIM, "Terceira fase"),
    (r"^(Round of 16|Octavos de final|1/8 Finals)\b", "Oitavas de final"),
    (r"^(Quarter[- ]?finals?|Cuartos de final)\b", "Quartas de final"),
    (r"^(Semi[- ]?finals?)\b", "Semifinal"),
    (r"^(Final(?!\s*(Table|Tournament|Group|Standing|phase|stage|Aggregate|Tables|Round|Liguilla))|Champions?hip (Final|Match)|"
     r"Finals$)", "Final"),
    (r"^Definition of (the )?champions?" + _FIM, "Final"),   # 1980: melhor de três pelo título, com "Round 1/2/3"
    (r"^Extra match for definition of runners-up", "Desempate do 2º lugar"),
    (r"^Extra seri(e|es) for relegation", "Desempate do rebaixamento"),
    # "Championship Playoff" (2020-2024): a final entre os vencedores das duas etapas, como o "Championship Final" de 2014
    (r"^((Apertura|Clausura) )?Champions?hip [Pp]layoffs?( \((between|Final Absoluta).*)?" + _FIM, "Final"),
    (r"^(Extra )?Title Playoff" + _FIM, "Final"),   # 1974, 1977: a final depois do grupo final
    (r"^Sixth Place Playoff" + _FIM, "Desempate do 6º lugar"),   # 1977: a vaga no grupo final
    (r"^(Apertura|Clausura) (Final|Playoff)" + _FIM, "Final"),   # "Apertura Playoff" (1996/97): a final do Apertura
    (r"^(Playoff|Decisive Match)" + _FIM, "Desempate do título"),   # 3º jogo da final (2004 Clausura, 2018 Apertura)
    (r"^(First place playoff|Extra match|Desempate)", "Desempate do título"),
    (r"^Ronda Final" + _FIM, "Fase final"),
    (r"^Definition of (runners?[- ]up|third place)" + _FIM, "Desempate do 2º lugar"),
    (r"^(Playoff (for|to decide) [Ss]econd [Pp]lace|Second [Pp]lace (Playoffs?|Matches)|Third Place (Playoffs?|Matches)|"
     r"Fourth Place (Playoffs?|Matches))", "Desempate do 2º lugar"),
    (r"^(Playoff Descenso|Relegation [Pp]lay-?offs?)", "Desempate do rebaixamento"),
]

# torneios dentro da edição anual: a fase dos jogos vira o torneio ("Apertura"; "Final do Apertura")
TORNEIOS: list[tuple[str, str]] = [
    # ("Torneo Apertura 2007 (Torneo Alberto L...)", "Torneo Clausura 2024": o ano e o apelido do torneio podem vir depois)
    # ("Torneo Apertura 2008 "Copa CANTV"": apelido entre aspas)
    (r"^(Torneo |First Stage \(Torneo |First Stage \()?Apertura( \d{4})?( \(.*| [\"“].*)?\)?$", "Apertura"),
    (r"^(Torneo |Second Stage \(Torneo |Second Stage \()?Clausura( \d{4})?( \(.*| [\"“].*)?\)?$", "Clausura"),
]
# título que volta ao campeonato (fim do torneio em vigor)
# (vale a linha inteira: ler_rsssf._torneios junta _FIM)
FECHA = (r"^(Torneo Nacional( \d{4})?|Torneo Iniciaci[oó]n|Aggregate( Table)?|Agreggate( Table)?|Combined Table|Overall Table|Tabla Anual|Playoffs?|Champions?hip (Playoff|Final|Match)|"
         r"Finals?|Liguilla Final|Final Liguilla|Hexagonal Final|Cuadrangular final|Second Stage|Playoff Stage|"
         r"Relegation Group|Relegation Table|Hexagonal (por|para) .*|Liguilla de no descenso|"
         r"Promotion/Relegation Playoff|Final \d{4}-\d{2})")   # ven-2: a promoção e a final do ano voltam ao campeonato

# grupos marcados por título ("Liguilla B (5,7,9,11 of first stage)", "Group A")
_GRUPO = r"^(?:Grupo|Group|Liguilla)\s+[“\"]?([A-Z])\b(?!\s*\()"

_CP437 = str.maketrans({"‚": "é", "¢": "ó", "¡": "í", "£": "ú", "¤": "ñ", "": "é", "¢": "ó"})


def _arquivo(pagina: str) -> Path:
    return PASTA_DADOS / "rsssf" / f"{pagina}.html" if pagina == "venez3champ" else PASTA_VEN1 / f"{pagina}.html"


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com os erros de digitação corrigidos (explicacoes.CONSERTA_TEXTO, cada um com o motivo). As
    trocas gerais são as do leitor da ven-1; as de páginas específicas dele (venez01, venez94...) mexem na 1ª divisão e
    ficam de fora."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_sul.texto(_arquivo(pagina))]
    ls = [l.translate(_CP437) for l in ls]
    ls = [l.replace("\x00", "") for l in ls]
    # ven-3: o time B escrito "Ureña SC 'B'" (2016-2018): com as aspas o leitor comum não vê o jogo quando ele é o mandante
    ls = [re.sub(r"(?<=\S) '(B)'(?=\s|$)", r" \1  ", l) for l in ls]
    # "Loyola   lt  Deportivo Venezuela" / "Maracaibo   bt  San Cristobal   [1-0 or 2-1]": venceu ou perdeu sem o placar
    # conhecido; viram "w-l" / "l-w" (vitória sem gols, como a tabela conta). "drw" (empate sem placar) fica de fora.
    ls = [re.sub(r"(?<=[a-zà-ÿ.)])(\s+)(bt|lt)(\s+)(?=[A-Z])", lambda m: f"{m.group(1)}{'w-l' if m.group(2) == 'bt' else 'l-w'}{m.group(3)}", l)
          for l in ls]
    # "Championship Playoff" seguido de "Final Table:" (1968-1984, 1999/00, 2022, 2023) é o grupo final; sem tabela, é a final
    for k, l in enumerate(ls):
        if re.fullmatch(r"Champions?hip Playoff\s*", l.strip()) and any(x.strip().startswith("Final Table") for x in ls[k + 1:k + 6]):
            ls[k] = "Championship Group"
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
            viu_jogo = bool(rsssf_sul._jogo(ls[i])) or bool(_CELULAS.search(ls[i]))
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


# VEN1-004 (04/12/2026): de 2016 em diante cada torneio tem o seu "Playoff Stage" e a sua "Final"; só a final do ano
# ("Final 2016", "Championship Playoff") e a tabela anual fecham o torneio
FECHA_2016 = r"^(Final \d{4}|Champions?hip (Playoff|Final|Match)( \(.*\))?|Tabla Anual)"   # "(Final Absoluta)", 2025
# RC5-030 (2020): o Apertura foi anulado (Covid) e a temporada recomeçou com o "Group Stage" (dois grupos) e a "Final" do
# ano; o "Group Stage" fecha o Apertura (sem isso, grupos e final viravam "Apertura" e "Final do Apertura")
FECHA_ANO = {"2020": r"^(Group Stage)"}
# VEN1-001 (11/12/2026): grupos com título só do nome (2021: "Central", "Occidental", "Oriental" na 1ª fase)
GRUPOS_ANO = {"2021": r"^(Central|Occidental|Oriental)$"}


def _torneios(ls: tuple[str, ...], ini: int, fim: int, fases: list[tuple[str, str]], fecha: str = FECHA,
              grupo_extra: str | None = None) -> tuple[dict[int, str], dict[int, str], dict[int, bool], dict[int, str]]:
    """Por linha: o torneio em vigor ("" = campeonato), o grupo marcado em título, se a fase de mata-mata lida antes ficou
    velha (título de fase anterior ao começo do torneio em vigor) e a fase do último título."""
    torneio, grupo, fase = "", "", ""
    ini_t, ult_fase = -1, -1
    por_linha, grupos, velha, ult = {}, {}, {}, {}
    for i in range(ini, fim):
        s = ls[i].strip()
        if re.match(fecha + _FIM, s, re.I):   # a linha inteira (não a nota "...qualify for / Hexagonal Final.")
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
        elif grupo_extra and (m := re.match(grupo_extra, s)):
            grupo = m.group(1)
        por_linha[i], grupos[i], velha[i], ult[i] = torneio, grupo, ult_fase < ini_t, fase
    return por_linha, grupos, velha, ult


# VEN3-011 (24/12/2026): grupos com nome ("Grupo Centro Oriental", "Occidente I Group", "Group 1 (Centro Occidental
# Group)", "Central" sozinho em 2009/10) e os grupos numerados dentro de cada zona de 2004/05 ("Central Zone" + "Group 1" =
# "Central 1"; a "Eastern Zone" não tem subgrupos: "Oriental"). O _GRUPO só aceita uma letra, e o leitor comum juntava os
# "Group 1" das três zonas num grupo só
_NOME_G = r"(?:Centro[- ])?(?:Orient(?:e|al)|Occident(?:e|al))(?: I{1,2})?|Central(?: I{1,2})?|Andino"
_GRUPO_NOME = [re.compile(rf"^(?:Grupo|Group)\s+({_NOME_G})\s*:?$"), re.compile(rf"^({_NOME_G})\s+Group\s*:?$"),
               re.compile(r"^Group\s+\d\s+\((.+?)\s+Group\)\s*:?$"), re.compile(r"^(Central|Occidental|Oriental)$"),
               re.compile(r"^Cuadrangular\s+([A-Z])\s*:?$")]   # 2016, 2017: os quadrangulares finais
_ZONA = {"Central": "Central", "Western": "Occidental", "Eastern": "Oriental"}


def _grupos_nomeados(ls: tuple[str, ...], ini: int, fim: int, fases: list[tuple[str, str]]) -> dict[int, str]:
    """{linha: grupo} pelos títulos com nome de grupo e pelas zonas; título de fase ou de torneio zera o grupo (a fase nova
    sem zona volta à primeira zona da página: a "Final Phase" de 2004/05 recomeça pelo Group 1 da Central Zone)."""
    saida: dict[int, str] = {}
    grupo, zona, zona1 = "", "", ""
    viu_tabela = False
    for i in range(ini, fim):
        s = ls[i].strip()
        m = None
        if m := re.match(r"^(Central|Western|Eastern) Zone\s*$", s):
            zona = _ZONA[m.group(1)]
            zona1 = zona1 or zona
            grupo = zona
        elif zona and (m := re.match(r"^Group\s+(\d)\s*$", s)):
            grupo = f"{zona} {m.group(1)}"
        elif m := next((rx.match(s) for rx in _GRUPO_NOME if rx.match(s)), None):
            grupo = m.group(1).replace("-", " ")
        elif any(re.search(rx, s, re.I) for rx, _ in fases) or any(re.match(rx, s, re.I) for rx, _ in TORNEIOS):
            grupo, zona = "", zona1
        elif re.match(r"^\d{1,2}\.\s*\S", s):
            viu_tabela = True
        elif viu_tabela and re.match(r"^Round\b", s):   # rodadas depois das tabelas (2006/07 em diante): sem grupo no título
            grupo = ""
        if m or re.match(r"^((Central|Western|Eastern) Zone|Group\s+\d)\s*$", s):
            viu_tabela = False
        saida[i] = grupo
    return saida


def _vitoria_dada(x: rsssf_sul.Jogo) -> None:
    """"[awarded 3-0 win to Barcelona because ...]": pontos para um lado. Vira W.O. (wo_m/wo_v) com o placar de campo, como a
    tabela conta."""
    # RC5-034: "1-0 ... (Forfeit)" (1966-1985) é W.O. com o placar dado, como os "awarded 1-0" de 1967
    if not x.especial and x.gm is not None and re.fullmatch(r"\(?\s*forfeit\s*\)?", x.nota.strip(), re.I):
        x.especial, x.gm_of, x.gv_of = "awd", x.gm, x.gv
        x.nota = f"W.O. (\"Forfeit\" na RSSSF): placar dado {x.gm}-{x.gv}"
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
    quem = [w for w in rsssf_sul.chave(m.group(3)).split() if len(w) > 3]   # "Santa Cruz" x "Real Sta Cruz"; "Gaubira"
    parece = lambda nome: any(SequenceMatcher(None, a, b).ratio() >= 0.75 for a in quem
                              for b in rsssf_sul.chave(nome).split() if len(b) > 3)
    casa, fora = parece(x.mandante), parece(x.visitante)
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


# fases em que o título "Grupo A" / "Group A" marca o grupo dos jogos e das tabelas que vêm depois
COM_GRUPO = ("", "Apertura", "Clausura", "Liguillas", "Fase final", "Segunda fase", "Terceira fase", "Grupo do rebaixamento")


def ler(e: Edicao) -> tuple[list[rsssf_sul.Jogo], list[rsssf_sul.Tabela]]:
    jogos, tabelas = [], []
    for pagina, ini, fim in e.trechos:
        ls = linhas(pagina)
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
        j, t = rsssf_sul.ler(trecho, e.ano_inicio, e.ano_fim, fases=e.fases + FASES)
        for x in [x for x in j if x.linha in voltas]:
            casa, fora, gm, gv = voltas[x.linha]
            j.append(rsssf_sul.Jogo(x.linha, casa, fora, gm, gv, None, None, x.secao, x.fase, x.grupo, "",
                                    "ida e volta numa linha só; mando da volta presumido", None, texto=x.texto))
            x.nota = (x.nota + "; ida e volta numa linha só").strip("; ")
        for linha, casa, fora, gm, gv, dado in cruz:   # fase e grupo: os da tabela que vem logo depois da tabela de confrontos
            tab = next((x for x in t if x.linha > linha), None)
            x = rsssf_sul.Jogo(linha, casa, fora, gm, gv, None, None, "", tab.fase if tab else "", tab.grupo if tab else "",
                               "", "", None, texto=ls[linha].strip())
            if dado:   # placar dado fora de campo; o de campo, quando a nota da página diz, entra em explicacoes.CORRIGE
                x.gm = x.gv = None
                x.gm_of, x.gv_of, x.especial = gm, gv, "awd"
            j.append(x)
        j.sort(key=lambda x: x.linha)
        fecha = FECHA_2016 if e.ano_inicio >= 2016 else FECHA
        if e.temporada in FECHA_ANO:
            fecha = f"(?:{fecha}|{FECHA_ANO[e.temporada]})"
        tor, gru, velha, ult = _torneios(ls, ini, fim, e.fases + FASES, fecha, GRUPOS_ANO.get(e.temporada))
        if re.search(r"(Apertura|Clausura|Adecuación)$", e.temporada):   # a edição já é o torneio: o título não vira fase
            tor = {}
        for x in j:
            x.texto = f"{pagina}:{x.linha}"
            _vitoria_dada(x)
            if not x.fase and ult.get(x.linha, "").startswith("Desempate"):
                x.fase = ult[x.linha]   # desempate com "Round 1", "Round 2": o leitor comum volta à fase de liga a cada rodada
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            if not x.grupo and gru.get(x.linha) and (x.fase in COM_GRUPO or e.temporada in GRUPOS_ANO):
                x.grupo = gru[x.linha]
        for x in t:
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            x.grupo = x.grupo or (gru.get(x.linha, "") if x.fase in COM_GRUPO else "")
        # VEN3-001: fase dada por faixa de linhas (o "Torneo de Ascenso y Permanencia" de 2006 é a "Fase final" de 2005/06)
        for pg, a, b, fase_ in e.fase_linhas:
            if pg == pagina:
                for x in [*j, *t]:
                    if a <= x.linha <= b:
                        x.fase = fase_
        # VEN3-011: grupo com nome e grupo dentro da zona (vale sobre o "1"/"2" do leitor comum)
        nom = _grupos_nomeados(ls, ini, fim, e.fases + FASES)
        for x in [*j, *t]:
            if nom.get(x.linha) and x.grupo != "Interzonal" and (x.fase.split(": ")[0] in COM_GRUPO or
                                                                x.fase.split(": ")[-1].startswith("Quadrangula")):
                x.grupo = nom[x.linha]
        jogos += j
        tabelas += t
    for pagina, ini, fim in e.tabelas:   # página que só tem a tabela final
        ls = linhas(pagina)
        t = rsssf_sul.ler([""] * ini + list(ls[ini:fim]), e.ano_inicio, e.ano_fim, fases=e.fases + FASES)[1]
        tor, gru, velha, _ = _torneios(ls, ini, fim, e.fases + FASES)
        for x in t:
            x.fase = _fase("" if velha.get(x.linha) else x.fase, tor.get(x.linha, ""))
            x.grupo = x.grupo or (gru.get(x.linha, "") if x.fase in COM_GRUPO else "")
        tabelas += t
    if e.wiki is not None:   # 2011/12 em diante: jogos e tabelas da Wikipédia (mais de 30 linhas não é classificação)
        wj, wt = wikipedia_jogos.jogos(e.wiki), [t for t in wiki_tabelas.tabelas(e.wiki) if len(t.linhas) <= 30]
        if e.trechos:   # com trechos (2010/11), as fases de wiki_fases vêm só da Wikipédia (as da página saem)
            wf = e.wiki_fases or set()
            jogos = [x for x in jogos if x.fase not in wf] + [x for x in wj if x.fase in wf]
            tabelas += [t for t in wt if t.fase in wf]
        elif e.wiki_fases:   # VEN3-002 (2018, só a Wikipédia): só as fases de wiki_fases (a "Clasificación" do começo da
            # página é uma foto do início da temporada)
            jogos += [x for x in wj if x.fase in e.wiki_fases]
            tabelas += [t for t in wt if t.fase in e.wiki_fases]
        else:
            jogos += wj
            tabelas += wt
    return jogos, tabelas


def ranking(e: Edicao) -> list[tuple[int, str, str]]:
    """(Não usado: a RSSSF não traz "Final Ranking" da 2ª divisão venezuelana.)"""
    return []


def _lista() -> list[tuple[str, str, str]]:
    """venez3champ.html: [(temporada, campeão, vice)] do 3º nível: a parte "Third Level" inteira (Aspirantes até 2005/06,
    Segunda División B até 2011/12) e, da parte "Fourth Level", a Tercera División de 2012/13 em diante (a RSSSF segue
    chamando-a de 4º nível). As linhas sem campeão ("no champions crowned", "final stage in 5 groups", "cancelled") saem.
    Na Tercera, o placar da final fica entre os dois ("2016    Yaracuy               2-0 0-1 Ureña SC B")."""
    saida, parte = [], ""
    for l in linhas("venez3champ"):
        if re.match(r"^\s*(Third|Fourth) Level\s*$", l):
            parte = l.strip().split()[0]
            continue
        m = re.match(r"^(\d{4}(?:/\d{2}|-\d{2})?)\s+(\S.*?)\s*$", l)
        if not m or re.search(r"no champions|final stage|cancelled", m.group(2), re.I):
            continue
        ano = int(m.group(1)[:4])
        if parte == "Fourth" and ano < 2013 and not re.fullmatch(r"\d{4}", m.group(1)):
            continue
        if parte == "Fourth" and ano < 2012:
            continue
        resto = m.group(2)
        if mp := re.match(r"^(\S.*?)\s+\d{1,2}-\d{1,2}(?:\s+\d{1,2}-\d{1,2})?\s+(\S.*?)$", resto):
            camp, vice = mp.group(1), mp.group(2)
        else:
            mp = re.match(r"^(\S.*?)(?:\s{2,}(\S.*?))?$", resto)
            camp, vice = mp.group(1), mp.group(2) or ""
        saida.append((m.group(1), camp.strip(), vice.strip()))
    return saida


def campeoes() -> dict[str, str]:
    saida = {t: c for t, c, _ in _lista()}
    saida.update({e.temporada: e.campeao_rsssf for e in EDICOES if e.campeao_rsssf})
    return saida


def vices() -> dict[str, str]:
    saida = {t: v for t, _, v in _lista() if v}
    saida.update({e.temporada: e.vice for e in EDICOES if e.vice})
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
