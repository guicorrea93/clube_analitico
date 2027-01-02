"""Leitor genérico das páginas de campeonato da RSSSF Brasil (copiado de serie_b/rsssf.py, com a pasta e o
nome do arquivo como parâmetro: PASTA e MODELO, que a coleta de cada competição ajusta).

As páginas seguem, com variações, o mesmo desenho: títulos de fase ("First Phase",
"Semifinals"), de grupo ("Group A", "Zona Norte") e de rodada ("Round 3"); linhas de
data ("[Sep 12]"); jogos ("Ferroviário-CE  1-1  Ferroviário-PE  [nota]"); logo abaixo
de cada jogo, os autores dos gols entre colchetes ("[Alízio 79; Fernando 8]"); e as
tabelas de cada grupo (" 1.Ferroviário-CE   6  4  1  1  12- 7   9").

O leitor devolve os jogos com fase, grupo, rodada e data, e as tabelas publicadas,
e `conferir` compara cada tabela com a soma dos jogos lidos do mesmo grupo: é o que
diz se a página foi lida inteira e certa.

Uso: python coleta/comum/rsssf.py <pasta> <modelo> [ano ...]   (ex.: data/coleta/bra-serie-c/rsssfbrasil br{ano}l3.htm)
"""
from __future__ import annotations

import difflib
import html
import re
from datetime import date
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "serie_b" / "rsssfbrasil"   # cada coleta ajusta
MODELO = "br{ano}l2.htm"
MESES = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
MESES.update({"fev": 2, "abr": 4, "mai": 5, "ago": 8, "set": 9, "out": 10, "dez": 12})

# jogo: "Mandante  2-1  Visitante  [nota]"; o placar fica entre espaços (ou tabulação)
# placar "2 x 2" (com espaços) e data na frente do jogo ("26/05/1940 A 2 x 2 B"), como nas páginas do Paulista;
# desligado por padrão (nas outras páginas um "2 x 1" pode estar numa nota de rodapé)
PLACAR_X_ESPACADO = False
# as tags de bloco (<p>, <pre>, <h2>...) quebram a linha; desligado por padrão (ligado no Carioca, cujas páginas põem o
# título de cada liga e o primeiro jogo dentro de <P>/<PRE> sem <br>). Ligar muda a leitura das outras coletas
QUEBRA_BLOCOS = False
JOGO = re.compile(r"^\s*(?P<m>\S.*?)\s+(?P<gm>\d{1,2})(?:\s*-\s*|x)(?P<gv>\d{1,2})\s+(?P<v>\S.*?)\s*(?:\[(?P<nota>.*?)\]?)?\s*$")
# W.O., não jogado, abandonado: "A  awd  B [awarded 1-0]", "A  n/p  B"
ESPECIAL = re.compile(r"^\s*(?P<m>\S.*?)\s+(?P<tipo>awd|dns|w\.o\.|wo-\d|\d-wo|wo|n/p|abd|canc|emp)\s+(?P<v>\S.*?)\s*(?:\[(?P<nota>.*?)\]?)?\s*$", re.I)
SEM_PLACAR = re.compile(r"^\s*(?P<m>[^\[\d].*?)\s{2,}-\s{2,}(?P<v>\S.*?)\s*$")
# "[Sep 12]", "[Sep 12, 1971]", "[Feb 2/72]", e ida e volta "[Feb 2 and 9]" / "[Feb 26 and Mar 2]"
MES_EN = r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
MES_PT = r"(?:jan(?:eiro)?|fev(?:ereiro)?|mar(?:ço|co)?|abr(?:il)?|mai(?:o)?|jun(?:ho)?|jul(?:ho)?|ago(?:sto)?|set(?:embro)?|out(?:ubro)?|nov(?:embro)?|dez(?:embro)?)"
DATA = re.compile(r"^\s*\[(?:(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*,?\s+)?(?P<mes>" + MES_EN + "|" + MES_PT + r")\.?\s*(?P<dia>\d{1,2})(?:[,/ ]\s*(?P<ano>\d{2,4})(?!\d))?"
                  r"(?:\s*(?:and|e|&|,)\s*(?:(?P<mes2>" + MES_EN + "|" + MES_PT + r")\.?\s+)?(?P<dia2>\d{1,2})(?:/(?P<ano2>\d{2,4}))?)?[^\]]*\]\s*$", re.I)
# (o dia pode vir colado ao mês: "[Apr13]", se2006; antes a rodada herdava a data de cima)
# ida e volta numa linha: "A  1-0  0-2  B" = A 1-0 B (mando de A) e B 2-0 A (mando de B)
IDA_VOLTA = re.compile(r"^\s*(?P<m>\S.*?)\s+(?P<a1>\d{1,2})-(?P<b1>\d{1,2})\s+(?P<a2>\d{1,2})-(?P<b2>\d{1,2})\s+(?P<v>[^\d\[].*?)\s*(?:\[(?P<nota>.*?)\]?)?\s*$")
# série de três jogos (1997): "ABC  2-2  0-3  1-3  Gama" = 1º jogo com mando do primeiro, os outros dois fora
TRES_JOGOS = re.compile(r"^\s*(?P<m>\S.*?)\s+(?P<a1>\d{1,2})-(?P<b1>\d{1,2})\s+(?P<a2>\d{1,2})-(?P<b2>\d{1,2})\s+(?P<a3>\d{1,2})-(?P<b3>\d{1,2})\s+(?P<v>[^\d\[].*?)\s*(?:\[(?P<nota>.*?)\]?)?\s*$")
# data com o dia antes do mês, em português: "[09 Outubro]", "[2 de novembro]"
DATA_PT = re.compile(r"^\s*\[(?P<dia>\d{1,2})(?:\s+de)?\s+(?P<mes>" + MES_PT + "|" + MES_EN + r")\.?(?:\s+(?:de\s+)?(?P<ano>\d{4}))?\s*\]\s*$", re.I)
DATA_NUM = re.compile(r"^\s*(?:data:\s*)?(?P<dia>\d{1,2})/(?P<mes>\d{1,2})/(?P<ano>\d{2,4})(?:\s*-\s*[A-Za-zÀ-ú\-]+)?\s*$", re.I)
LINHA_TABELA = re.compile(r"^\s*(?P<pos>\d{1,2})\s*[.\-]\s*(?P<nome>\D+?)\s+(?P<j>\d+)\s+(?P<v>\d+)\s+(?P<e>\d+)\s+(?P<d>\d+)\s+(?P<gp>\d+)\s*-\s*(?P<gc>\d+)\s+(?P<pts>-?\d+)")
# 1988 (empate decidido nos pênaltis): " 1-Náutico  10  6  1/ 1  2  12- 5  21" (empates ganhos / perdidos nos pênaltis)
LINHA_TABELA_PEN = re.compile(r"^\s*(?P<pos>\d{1,2})\s*[.\-]\s*(?P<nome>\D+?)\s+(?P<j>\d+)\s+(?P<v>\d+)\s+(?P<e1>\d+)\s*/\s*(?P<e2>\d+)\s+(?P<d>\d+)\s+(?P<gp>\d+)\s*-\s*(?P<gc>\d+)\s+(?P<pts>-?\d+)")
LINHA_TABELA_PUNICAO = re.compile(r"^\s*(?P<pos>\d{1,2})\s*[.\-]\s*(?P<nome>\D+?)\s+(?P<j>\d+)\s+(?P<aj>-\d+|0)\s+(?P<v>\d+)\s+(?P<e>\d+)\s+(?P<d>\d+)\s+(?P<gp>\d+)\s*-\s*(?P<gc>\d+)\s+(?P<pts>-?\d+)")
# começa com número de posição ("1.", "12-", "3 ") e não com nome de clube que tem número ("4 de Julho")
COMECA_COM_POSICAO = re.compile(r"^\s*\d+(?!\s+de\s)(?:\s*[.\-]|\s)")
RODADA = re.compile(r"^(?:(?:round|rodada|matchday|jornada)\s*(\d+)\b|(\d+)\s*(?:ª|a|º|o|st|nd|rd|th)\s*(?:rodada|round)\b)", re.I)
GRUPO = re.compile(r"^(?:group|grupo|chave|zone|zona|series|série|section|pool|módulo|modulo)\b|\b(?:zone|zona|group|grupo)\s*\(?[A-Z0-9]?\)?$", re.I)
# fase de copa: "First Round", "Second Round" (Copa do Brasil); "Round 3" é rodada (RODADA)
RODADA_COPA = re.compile(r"^(first|second|third|fourth|fifth|1st|2nd|3rd|4th|5th|preliminary)\s+round\b", re.I)
FASE = re.compile(r"(phase|fase|stage|final|semi|quarter|knockout|play-?off|repescagem|turno|returno|eliminat|round of|octav|oitavas|quartas|decis|triangular|quadrangular|hexagonal|torneio)", re.I)
TITULO_COM_DATA = re.compile(r"^(?:(?:first|second|third|1st|2nd|3rd)\s+legs?|leg\s*\d|(?:\d\w*\s+)?(?:jogo|partida|game|match)"
                             r"(?:\s*\d)?)\s*:?\s*"   # não "Desempate [..]": é título de fase (PB 1940)
                             r"(?P<d>\[[^\]]{3,40}\])\s*$", re.I)
IGNORAR_TITULO = re.compile(r"^(table|tabela|participants|participantes|moved match|moved matches|first leg|second leg|third leg|about this|ficha|top ?scorer|artilh|notes?|obs)", re.I)


@dataclass
class Jogo:
    fase: str
    grupo: str
    rodada: int | None
    data: str | None
    mandante: str
    visitante: str
    gm: int | None
    gv: int | None
    nota: str = ""
    gols: str = ""          # texto dos autores dos gols, como está na página
    especial: str = ""      # awd, n/p, abd...
    linha: int = 0
    hora: str = ""          # só nas páginas em planilha
    estadio: str = ""
    publico: int | None = None   # quando a página traz ("att: 18.865", 2005)


_CLASSIFICACAO_FINAL = re.compile(r"(?i)final\s+(?:division\s+)?(?:standings|table|placings|classification)|classifica\S{1,4}o\s+"
                                  r"(?:final|geral)|overall\s+(?:table|standings|classification)")


@dataclass
class Tabela:
    fase: str
    grupo: str
    titulo: str
    linhas: list[dict] = field(default_factory=list)
    linha: int = 0
    # a classificação final que a página publica ("Final standings:" no título ou no lugar da fase, CE 2009): o importador
    # dá a ordem da página (D-263 e D-74; RC5-014); a fase é traduzida depois
    classificacao_final: bool = False
    # a tabela de soma de pontos com média ("Team PTS M W D L GP GA GD AVG", BA 2011, MA 2013): não é a classificação da
    # edição (D-296, RC5-586)
    soma: bool = False

    def __post_init__(self):
        self.classificacao_final = bool(_CLASSIFICACAO_FINAL.search(f"{self.fase or ''} | {self.titulo or ''}"))




CABECA_TABELA = re.compile(r"^\s*(?P<pos>\d{1,2})\s*(?:[.\-*)]\s*|\s+|(?=[^\d\s]))(?P<nome>[^\d\s|][^\d|]*?)\s+(?P<nums>-?\d[\d\s\-|]*)")


def linha_tabela(bruta: str) -> dict | None:
    """Linha de tabela em qualquer das ordens que as páginas usam: J V E D GP-GC Pts (a mais comum) ou
    Pts J V E D GP GC (1981, 1995, 2009, 2016 em diante). Fica a ordem em que J = V + E + D."""
    m = LINHA_TABELA_PEN.match(bruta)
    if m:
        lt = {k: (int(v) if k != "nome" else limpar_nome(v)) for k, v in m.groupdict().items()}
        lt["e"] = lt.pop("e1") + lt.pop("e2")
        return lt
    # coluna de pontos perdidos entre J e V: "6.Tuntum  14  -6  5  4  5  19- 23  13" (ma2024, pi2023, rn2024, ro2022; revisão
    # de 23/12, item 3); vale quando J = V + E + D e Pts = pv x V + E + a punição
    m = LINHA_TABELA_PUNICAO.match(bruta)
    if m:
        lt = {k: (int(v) if k != "nome" else limpar_nome(v)) for k, v in m.groupdict().items()}
        if lt["j"] == lt["v"] + lt["e"] + lt["d"] and any(lt["pts"] == p * lt["v"] + lt["e"] + lt["aj"] for p in (3, 2)):
            lt.pop("aj")
            obs = re.sub(r"\s+", " ", re.sub(r"[\d.,%|]+|(?<![A-Za-z])-|-(?![A-Za-z])", " ", bruta[m.end():])).strip()
            return {**lt, "obs": obs}
    m = CABECA_TABELA.match(bruta)
    if not m:
        return None
    nome = limpar_nome(m["nome"])
    if not nome or len(nome) > 40 or re.search(r"\b(round|rodada|group|grupo)\b", nome, re.I):
        return None
    resto = bruta[m.start("nums"):]
    resto = re.split(r"[|%]|\d+[.,]\d", resto)[0]   # para antes do aproveitamento ("1,500", "58%") e da parte casa/fora
    nums = [int(x) for x in re.findall(r"-?\d+", re.sub(r"(\d)\s*-\s*(\d)", r"\1 \2", resto))]
    nums = [abs(x) if i else x for i, x in enumerate(nums)]
    if len(nums) < 7:
        return None
    opcoes = []
    a = dict(zip("j v e d gp gc pts".split(), nums[:7]))
    b = dict(zip("pts j v e d gp gc".split(), nums[:7]))
    # Série D 2016-2019: "PTS J PE V E D GP GC" (uma coluna a mais entre J e V)
    c = dict(zip("pts j pe v e d gp gc".split(), nums[:8])) if len(nums) >= 8 else None
    if c:
        c.pop("pe")
    for o in (a, b, c):
        if not o:
            continue
        if o["j"] == o["v"] + o["e"] + o["d"] and o["j"] > 0:
            # pontos que fecham com 3 por vitória valem antes dos que fecham com 2 (mata-mata de 2 jogos: "3 2 1 0 1 4 5"
            # é Pts 3, J 2, e não J 3, V 2 com 5 pontos)
            nota = 0 if o["pts"] == 3 * o["v"] + o["e"] else 1 if o["pts"] == 2 * o["v"] + o["e"] else 2
            opcoes.append((nota, o))   # empate: vale a ordem a, b, c (a coluna extra da Série D é a última opção)
    if not opcoes:
        return None
    o = min(opcoes, key=lambda x: x[0])[1]
    obs = re.sub(r"\s+", " ", re.sub(r"[\d.,%|]+|(?<![A-Za-z])-|-(?![A-Za-z])", " ", bruta[m.start("nums"):])).strip()   # "Qualified", "Relegated"
    return {"pos": int(m["pos"]), "nome": nome, **o, "obs": obs}


# página em planilha (Série C 2013-2015, 2020, 2023, 2024): "02/jun/13  19:00 Estádio-Cidade-UF   Mandante   5-1 Visitante   autores"
PLANILHA = re.compile(r"^\s*(?P<dia>\d{1,2})/(?P<mes>[a-z]{3})/(?P<ano>\d{2})\s+(?:(?P<hora>\d{1,2}:\d{2})\s+)?(?P<resto>\S.*)$", re.I)

# correções do texto da página antes da leitura, por arquivo: [(padrão, troca, motivo)] (cada coleta preenche)
CORRECOES: dict[str, list[tuple[str, str, str]]] = {}
# jogo cancelado ou anulado na própria linha ("Remo 2-0 Paysandu (cancelled)", "Comercial 4-1 União (jogo válido pelo 1.
# Turno; anulado a pedido do Comercial...)"): sai do campeonato (o nome do clube perdia a nota e o jogo contava; revisão de
# 03/12, BRAL1-003, BRPA1-006, BRMT1-009). O jogo refeito ("(replay)") fica. TIRADOS guarda (ano, linha) para o log.
CANCELADO = re.compile(r"\([^()]*\b(cancell?ed|anulad[oa]|annulled)\b[^()]*\)", re.I)
TIRADOS: list[tuple[int, str]] = []
# os mesmos jogos cancelados lidos como jogo, por ano: a junção com o ogol tira o jogo de mesma data e placar
# (mesmo_jogo_tirado dos importadores; RC5-019 e BRAL1-003: o ogol trazia de volta os jogos do Penedense de 2008)
CANCELADOS: dict[int, list[Jogo]] = {}
JOGO_CANCELADO = re.compile(r"^(?P<m>\S.*?)\s+(?P<gm>\d+)\s*-\s*(?P<gv>\d+)\s+(?P<v>\S.*?)\s*\(")
# linha com cara de jogo (dois nomes em volta de um placar, de um W.O. ou de "won") que o leitor não leu: vai para NAO_LIDOS
# (arquivo, número da linha, texto), e o importador para (revisão de 23/12, item 1: "W0-0", "X WO x 0 Y", "[X won]"
# sumiam sem aviso)
# (também o placar com marca de nota, "2-1*", e a série de dois ou três jogos numa linha, "2-1*  1-0": RN 2002, a semifinal
# Coríntians x São Gonçalo sumia, e o ogol punha dois jogos errados no lugar; GO 1998, três das quartas; revisão de 23/12,
# item 8, BRRN1-001)
CARA_DE_JOGO = re.compile(r"^(?:\[[^\]\n]{3,22}\]\s+)?[^\d\[(\s][^\[(]*?[A-Za-zÀ-ú.)]\s+(?:\d{1,2}\s*[-x]\s*\d{1,2}\*{0,2}"
                          r"(?:\s+\d{1,2}\s*[-x]\s*\d{1,2}\*{0,2}){0,2}|W[O0]\s*[-x]?\s*\d?|\d\s*[-x]\s*W[O0]|"
                          r"won|bt|beat|awd|w\.o\.?)\s+[A-Za-zÀ-ú]", re.I)
NAO_LIDOS: list[tuple[str, int, str]] = []
# intervalo de datas da página ("[Feb 5-7]", "[Mar 31-Apr 2]", "[Feb 3-Mar 10]"): o jogo fica sem data (D-228)
INTERVALO = re.compile(r"^\s*\[\s*(?P<m1>[A-Za-z]{3})[a-z]*\.?\s*(?P<d1>\d{1,2})\s*[-–]\s*(?:(?P<m2>[A-Za-z]{3})[a-z]*\.?\s*)?"
                       r"(?P<d2>\d{1,2})(?:\s*,\s*(?P<ano>\d{4}))?\s*\]\s*$")
# jogo com o resultado e sem o placar, e W.O. em outras grafias (revisão de 23/12, item 1): ligado nos estaduais. A linha vira
# "A  awd  B  [score unknown; victory awarded to X]" (vitória de placar desconhecido, o modelo do Mineiro), "A  awd  B
# [W.O.: victory awarded to X]" (W.O. ou pontos dados no tribunal) ou "A  emp  B  [score unknown; draw]" (empate de placar
# desconhecido, "emp" como nas coletas da África e da CONCACAF, RC5-084)
RESULTADO_SEM_PLACAR = False
_NOME = r"[^\s\[(\d](?:[^\[(\n]|\([A-Za-z]{1,3}\))*?"   # o nome pode ter a cidade abreviada ("Guarany (F)", "Guarany(F)")
_ANTES = r"(?P<pre>[ \t]*(?:\[[^\]\n]*\][ \t]+|\d{1,2}/\d{1,2}[ \t]+|\?\?/\?\?[ \t]+)?)"
_PARENTESE = r"\((?:[^()\n]|\([^()\n]*\))*\)?"   # "(Guarany (F) Venceu)"
SO_NOTA = re.compile(r"^" + _ANTES + r"(?P<m>" + _NOME + r")[ \t]+-[ \t]+(?P<v>" + _NOME + r")[ \t]*"
                     r"(?P<nota>(?:\[[^\]\n]*\]?[ \t]*)+(?:" + _PARENTESE + r")?|" + _PARENTESE + r"|tie|draw)[ \t]*$", re.I)
EMPATOU_SOLTO = re.compile(r"^" + _ANTES + r"(?P<m>" + _NOME + r")[ \t]+drew[ \t]+(?P<v>" + _NOME + r")[ \t]*$", re.I)
BT = re.compile(r"^" + _ANTES + r"(?P<m>" + _NOME + r")[ \t]+bt[ \t]+(?P<v>" + _NOME + r")[ \t]*(?:\[score unknown\])?[ \t]*$", re.I)
VENCEU_SOLTO = re.compile(r"^" + _ANTES + r"(?P<m>" + _NOME + r")[ \t]+won[ \t]+(?P<v>" + _NOME + r")(?P<wo>[ \t]+by[ \t]+W\.?O\.?)?[ \t]*$", re.I)
NAO_CLUBE = re.compile(r"(?i)\b(copa|ta[çc]a|torneio|tournament|stage|turno|phase|fase|title|championship|campeonato|points?|"
                       r"bonus|cup|the|league|first|second|third|fourth|fifth|round|both|all|two|one|state|due|because|and|e|que)\b|^\*")
EMPATE = re.compile(r"(?i)^(?:tie|draw|empate|match was a draw|exact score unknown; match was a draw)\.?$")
VENCEDOR = re.compile(r"(?i)(?:^|[\[(;.]\s*)(?P<x>[^\[\];.(][^\[\];.]*?)\s+(?:probably\s+)?(?:won(?!\s+by\s+(?!W\.?O\b))|venceu|ganhou)\b|"
                      r"\b(?:won by|vit[óo]ria d[oa])\s+(?P<y>[^\[\];,.()]+)|(?P<z>[^\[\];.(][^\[\];.]*?)\s+wins?\s+by\s+W\.?O\b")
PONTOS_NA_NOTA = False   # ligado no Carioca (nota dos pontos dados fora de campo vira W.O., D-15)
PONTOS_DADOS = re.compile(r"(?i)(?:match awarded as (?:a )?win of|points? (?:were )?awarded to|win awarded to)\s+(?P<x>[A-ZÀ-Ý][^\s;,\]()]*(?:\s+[A-ZÀ-Ý][^\s;,\]()]*)*)")
MEXE_NO_RESULTADO = re.compile(r"(?i)pontos|points|anul|annul|cancel|\bW\.?O\.?\b|desist|abandon|perdeu|ganhou|venceu|\bwon\b|"
                               r"\blost\b|award|confirma|originally|suspens|interromp|encerrad|\bpk\b|p\.k\.|pen\b|pen\.|p[eê]naltis|aet|"
                               r"prorroga")
# "X won the points", "X lost the points (to Y)", "X purposedly fielded irregular players and lost the points" na nota de um
# jogo com placar (RN 1943, SE 1949, PB 1965; RC5-286 e RC5-287): os pontos fora de campo, ligados em todos os estados
# (D-15). X abre a frase da nota; "apparently", "probably", "Both teams" e o jogo anulado ficam como estão (a decidir)
_NOME_NOTA = r"[A-ZÀ-Ý][\wÀ-ú/'.-]*(?:\s+(?:(?:e|de|da|do|dos|das)\s+)?[A-ZÀ-Ý][\wÀ-ú/'.-]*){0,3}"
PONTOS_GANHOS = re.compile(r"(?:^|[.;]\s+)(?P<x>" + _NOME_NOTA + r")\s+(?:purposedly\s+fielded\s+[^.;]*?\s+and\s+)?"
                           r"(?P<r>won|lost)\s+(?:all\s+(?:the\s+)?|the\s+)points\b")
PONTOS_EM_DUVIDA = re.compile(r"(?i)apparently|probably|believed|might|\bif\b|annul|anulad|^both\b|[.;]\s*both\b")
WO_NA_NOTA = re.compile(r"(?i)\bW\.?O\.?\b|won the points|ganhou os pontos|gave away|points awarded|cedeu os pontos")


FRASE = re.compile(r"(?i)\b(the|stage|phase|due|because|after|both|champions?|their|were|was|they|would|playoff|title|league|"
                   r"if|as|and are|first|second|third|this|with|which|que|foi|campe[aã]o|bonus|points)\b")


def _k5(n: str) -> str:
    return re.sub(r"[^a-z]", "", chave(n, estado=True))[:5]


def _abre_bloco(s: str) -> bool:
    """A linha abre outro bloco da página (rodada, grupo, título de fase, tabela, data, linha de tabela ou jogo): não é
    continuação dos autores de cima."""
    if re.search(r"\d\s*'|\d+\s*(?:p|pen|og)\b", s):   # minuto de gol: é autor
        return False
    curto = len(s) <= 60 and not s.endswith((".", "]", ";", ",")) and not IGNORAR_TITULO.match(s)
    return bool(RODADA.match(s) or (curto and (GRUPO.search(s) or FASE.search(s)))
                or re.match(r"^(table|tabela|classifica)", s, re.I) or re.match(r"^\[[^\]]{3,30}\]$", s)
                or COMECA_COM_POSICAO.match(s) or CARA_DE_JOGO.match(s) or IDA_VOLTA.match(s))


def repete_lidos(s: str, jogos: list) -> bool:
    """Todo placar da linha é de um jogo já lido (súmula, ficha, campanha do campeão em colunas): o nome logo antes e logo
    depois de cada placar, contra os jogos lidos (5 primeiras letras, com o mando trocado também)."""
    lidos = {(_k5(j.mandante), _k5(j.visitante), j.gm, j.gv) for j in jogos if j.gm is not None}
    lidos |= {(b, a, y, x) for a, b, x, y in lidos}
    achou = 0
    for mm in re.finditer(r"(?<![\d/:])(\d{1,2})\s*[-xX]\s*(\d{1,2})(?![\d/:'])", s):
        antes = re.split(r"\s{2,}|�+|\)\s|\d\s", s[:mm.start()].rstrip())[-1].strip(" -")
        depois = re.split(r"\s{2,}|�+|\s[\[(]|\s\d", s[mm.end():].strip())[0].strip(" -.,")
        if not re.match(r"[A-Za-zÀ-ú]", antes) or not re.match(r"[A-Za-zÀ-ú]", depois):
            return False
        a, b = int(mm[1]), int(mm[2])
        if not any((x, y, a, b) in lidos for x in {_k5(antes), _k5(antes.split()[-1])} for y in {_k5(depois), _k5(depois.split()[0])}):
            return False
        achou += 1
    return achou > 0


def parar_se_perdeu(arquivo: str, jogos: list, nao_e_jogo: dict[str, list[tuple[str, str]]]) -> None:
    """Para a coleta se a página tem linha com cara de jogo que não foi lida (revisão de 23/12, item 1). Não param: a linha
    que repete jogos lidos, a frase do texto e a que a coleta marcou em nao_e_jogo ({arquivo: [(padrão, motivo)]}, o motivo
    de não ser jogo do campeonato)."""
    sobra, fica = [], []
    for arq, n, s in NAO_LIDOS:
        if arq != arquivo:
            fica.append((arq, n, s))
            continue
        if repete_lidos(s, jogos):
            continue
        if FRASE.search(s) and not re.search(r"\s{2,}", s.split("[")[0].strip()) and not SO_NOTA.match(s):
            continue
        if any(re.search(p, s) for p, _motivo in nao_e_jogo.get(arquivo, [])):
            continue
        sobra.append(f"  {arq}:{n}: {s[:140]}")
    NAO_LIDOS[:] = fica
    if sobra:
        raise SystemExit(f"{arquivo}: {len(sobra)} linha(s) com cara de jogo não lida(s) (ler ou marcar em NAO_E_JOGO, com o "
                         f"motivo):\n" + "\n".join(sobra))


def _lado(x: str, m: str, v: str) -> str | None:
    """O vencedor escrito na nota ("Pitaguares", "União Sportiva", "Guarany (F)") é o mandante ou o visitante?"""
    kx, km, kv = chave(x), chave(m), chave(v)
    sm, sv = (max(difflib.SequenceMatcher(None, kx, k).ratio(), 1.0 if k and (kx.startswith(k) or k.startswith(kx)) else 0)
              for k in (km, kv))
    if max(sm, sv) < 0.6 or sm == sv:
        return None
    return m if sm > sv else v


# pênaltis e prorrogação entre parênteses ou soltos depois do jogo (revisão de 23/12, item 4: "(pen. 5-6)", "(pks 6-7)", "(4-2
# pen)", "(aet 1-1, pen. 1-3)", "3-5 pen"): só os entre colchetes eram lidos, e a final decidida nos pênaltis virava empate.
# Viram a nota "[pen 5-6]" / "[aet 1-0]" (na ordem da linha; a prorrogação, os gols dela, que o leitor de cada estado soma)
PEN_AET = [
    (r"\(\s*aet\s*:?\s*(\d+)\s*-\s*(\d+)\s*[,;]\s*(?:pen\w*|pks?)\.?\s*:?\s*(\d+)\s*-\s*(\d+)\s*\)", r"[aet \1-\2; pen \3-\4]"),
    (r"\(\s*prorroga\w*\s*(\d+)\s*-\s*(\d+)\s*,\s*p\w*naltis\s*(\d+)\s*-\s*(\d+)\s*\)", r"[aet \1-\2; pen \3-\4]"),
    (r"\(\s*aet\s*;\s*(\d+)\s*-\s*(\d+)\s+on penalty shoots?\s*\)", r"[pen \1-\2]"),
    (r"\(\s*(\d+)\s*-\s*(\d+)\s+on penalty shoots?\s*\)", r"[pen \1-\2]"),   # "(3-2 on penalty shoots)" (PI 1973)
    (r"\[\s*aet\s*;\s*(\d+)\s*-\s*(\d+)\s*pen\s*\]", r"[pen \1-\2]"),   # "[aet; 4-2 pen]" (PI 1997)
    (r"\(\s*(?:pen(?:alties|s)?|pks?)\s*\.?\s*:?\s*(\d+)\s*-\s*(\d+)\s*\)", r"[pen \1-\2]"),
    (r"\(\s*(\d+)\s*-\s*(\d+)\s*(?:pen(?:alties|s)?|pks?)\.?\s*\)", r"[pen \1-\2]"),
    (r"\(\s*(?:aet|pror)\.?\s*:?\s*(\d+)\s*-\s*(\d+)\s*\)", r"[aet \1-\2]"),
    (r"\(\s*(\d+)\s*-\s*(\d+)\s*aet\s*\)", r"[aet \1-\2]"),
    (r"(?<=\s)(\d+)\s*-\s*(\d+)\s*\(?pen\.?\)?[ \t]*$", r"[pen \1-\2]"),
    (r"\s[–-]\s*prorroga[çc][ãa]o:\s*(\d+)\s*-\s*(\d+)\s*[–-]\s*disputa por p[êe]naltis:\s*(\d+)\s*-\s*(\d+)", r"  [aet \1-\2; pen \3-\4]  "),
    # "P.K.: 2-3", "[p.k.:4-2]", "p.k. 6-5", "[0-0 a.e.t., 4-2 p.k.]" (páginas em planilha): só os pênaltis (o "a.e.t." ali é o
    # placar depois da prorrogação, não os gols dela)
    (r"\[\s*\d+\s*-\s*\d+\s*a\.e\.t\.\s*,\s*(\d+)\s*-\s*(\d+)\s*p\.k\.\s*\]", r"[pen \1-\2]"),
    (r"[\[(]?\s*\bp\.\s?k\.\s*:?\s*(\d+)\s*-\s*(\d+)\s*[\])]?", r"[pen \1-\2]"),
]
_LINHA_COM_PLACAR = re.compile(r"^(?P<ini>[ \t]*(?:\[[^\]\n]*\][ \t]*)?[^\[\s][^\[\n]*?[ \t]\d{1,2}[ \t]*-[ \t]*\d{1,2}[ \t])(?P<resto>.*)$")


def pen_aet(l: str) -> str:
    m = _LINHA_COM_PLACAR.match(l)
    if not m or not re.search(r"(?i)\b(pen|pks?|aet|pror|prorroga|p\.\s?k\.)", m["resto"]):
        return l
    original = m["resto"].lstrip()
    lead = m["resto"][:len(m["resto"]) - len(original)]
    resto, novas = original, []
    for padrao, troca in PEN_AET:
        resto, n = re.subn(padrao, lambda mm, tr=troca: (novas.append(mm.expand(tr).strip()), "  ")[1], resto, flags=re.I)
    if not novas:
        return l   # nada entre parênteses: a linha fica como está (as notas já entre colchetes o leitor lê)
    vistos, saida = set(), []   # "(aet 3-0)(pror. 3-0)": a mesma prorrogação duas vezes
    for x in novas:
        if x not in vistos:
            vistos.add(x); saida.append(x.strip("[]").strip())
    # o resto da linha fica no lugar (o local entre parênteses, "(played in Fortaleza)", o leitor tira do nome); a nota nova
    # vai para o fim
    return m["ini"] + lead + resto.rstrip() + "  [" + "; ".join(saida) + "]"


# resultado fora de campo numa nota entre parênteses no fim do jogo ("Caiçara  5-1  Rio Negro  (points awarded to Rio Negro
# in Sep 13; ...)", "Auto Esporte  3-3  Caiçara  (awd 1-0)", Piauiense 1961-1986; revisão de 23/12, BRPI1-005): o
# limpar_nome tirava a nota do nome do visitante e o placar de campo valia. "(awd 1-0)" vira o resultado do tribunal
# (mandante-visitante) e "(points awarded to X)" / "(awd to X)", a vitória sem gols de X (D-15), com o placar de campo na
# nota; as outras notas que mexem no resultado ("(annulled)", "(Ceará won due to better campaign)", "(awd 1-0, decision
# revoked)") vão para a nota, sem mudar o placar
_JOGO_PARENTESES = re.compile(r"^(?P<ini>[ \t]*(?:\[[^\]\n]*\][ \t]*)?)(?P<m>[^\[\s(][^\[\n(]*?)[ \t]+(?P<gm>\d{1,2})[ \t]*-[ \t]*"
                              r"(?P<gv>\d{1,2})[ \t]+(?P<v>[^\[\s(][^\[\n(]*?)[ \t]+\((?P<n>[^()\n]*)\)[ \t]*$")
_TRIBUNAL_PARENTESES = re.compile(r"(?i)^(?:awd\s+(?P<a>\d+)\s*-\s*(?P<b>\d+)|awd\s+to\s+(?P<x>[^;,]+?)|"
                                  r"points?\s+(?:were\s+)?awarded\s+to\s+(?P<y>[^;,]+?)(?:\s+in\s+[A-Z][a-z]{2}\s+\d{1,2})?)"
                                  r"\s*(?:[;,]\s*(?P<resto>.*))?$")


def tribunal_parenteses(l: str) -> str:
    m = _JOGO_PARENTESES.match(l)
    if not m or not (MEXE_NO_RESULTADO.search(m["n"]) or _TRIBUNAL_PARENTESES.match(m["n"].strip())):
        return l
    mandante, visitante, nota = m["m"].strip(), m["v"].strip(), re.sub(r"\s+", " ", m["n"]).strip()
    if not (nome_valido(limpar_nome(mandante)) and nome_valido(limpar_nome(visitante))):
        return l   # linha de tabela ("2-Goiás  3  1  0  2  5- 5  4  (+2 bonus points)") ou dois jogos lado a lado
    campo = f"{m['gm']}-{m['gv']}"
    mt = _TRIBUNAL_PARENTESES.match(nota)
    if mt and not re.search(r"(?i)revoked|\?", nota):
        resto = f"; {mt['resto'].strip()}" if mt["resto"] else ""
        if mt["a"] is not None:
            return f"{m['ini']}{mandante}  awd  {visitante}  [awarded {mt['a']}-{mt['b']}, originally {campo}{resto}]"
        venc = _lado((mt["x"] or mt["y"]).strip(), limpar_nome(mandante), limpar_nome(visitante))
        if venc:
            return (f"{m['ini']}{mandante}  awd  {visitante}  [W.O.: victory awarded to {venc}; pontos dados fora de campo; "
                    f"placar de campo {campo}; {nota}]")
    if re.fullmatch(r"(?i)W\.?\s?O\.?", nota) and m["gm"] != m["gv"]:
        # "FC Cascavel  3-0  Rio Branco  (WO)" (Paranaense 2022; RC5-358): W.O. sem gols de quem tem o placar (D-59)
        venc = mandante if int(m["gm"]) > int(m["gv"]) else visitante
        return f"{m['ini']}{mandante}  awd  {visitante}  [W.O.: victory awarded to {limpar_nome(venc)}; placar dado {campo}]"
    if re.search(r"(?i)\baet\b|a\.e\.t|extra time|normal time|prorroga", nota):
        return l   # a prorrogação (cada leitor soma a dele; "(normal time 1-1; aet 1-0)" no 2-1 do Goiano 1993 já está no placar)
    return f"{m['ini']}{mandante}  {campo}  {visitante}  [{nota}]"


def resultado_sem_placar(t: str) -> str:
    saida = []
    t = re.sub(r"(?im)^([ \t]*)Tie-?Break(?:ing)? Match[ \t]*:[ \t]*(\S[^\n]*\d[ \t]*-[ \t]*\d[^\n]*)$", r"\1Tie-Breaking Match\n\1\2", t)
    for l in t.split("\n"):   # "Tie-Break Match: CSA 1-0 CRB" (AL 1973, MA 1972-1973, PE 1940): o desempate na linha do título
        l = pen_aet(l)
        # "Flamengo  1-1  Parnaíba [Pro 2-0]" (Piauiense, Acreano, Amazonense): os gols da prorrogação, como o "[aet 2-0]"
        # (BRPI1-003: 3-1, como o Bola n@ Área e o ogol)
        l = re.sub(r"\[Pro\.?[ \t]+(\d+)[ \t]*-[ \t]*(\d+)\]", r"[aet \1-\2]", l)
        l = tribunal_parenteses(l)
        # os pênaltis na linha de baixo do jogo ("FC Cascavel  1-1  Londrina" / "P.K.: 5-6  [autores]", Paranaense 2021): vão
        # para a nota do jogo
        mp = re.match(r"^[ \t]*P\.?\s?K\.?[ \t]*:?[ \t]*(\d+)[ \t]*-[ \t]*(\d+)[ \t]*(.*)$", l, re.I) or \
            re.match(r"^[ \t]*\([ \t]*(\d+)[ \t]*-[ \t]*(\d+)[ \t]+on penalty shoots?[ \t]*\)[ \t]*()$", l, re.I)   # (PI 1973)
        if mp and saida:
            k = len(saida) - 1
            while k >= 0 and not saida[k].strip():
                k -= 1
            if k >= 0 and _LINHA_COM_PLACAR.match(saida[k] + " ") and "[" not in saida[k]:
                saida[k] = saida[k].rstrip() + f"  [pen {mp[1]}-{mp[2]}]"
                l = mp[3]
        l = re.sub(r"(?<=\s)W0-0(?=\s)", "WO-0", l)   # "CRB  W0-0  Flamengo": zero no lugar do O (BA, AL, MT, RO...; RC5-147)
        l = re.sub(r"(?<=\s)0-W0(?=\s)", "0-WO", l)
        # "Cambará  W-0  Santa Mariana" (Paranaense 1963, RC5-144; como o "0-W" do Roraimense): o W é o vencedor
        l = re.sub(r"(?<=\s)W-(\d)(?=\s)", r"WO-\1", l)
        l = re.sub(r"(?<=\s)(\d)-W(?=\s)", r"\1-WO", l)
        l = re.sub(r"(?<=\s)WO\s*x\s*0(?=\s)", "WO-0", l, flags=re.I)   # "JAGUAR WO x 0 HUMAITÁ" (DF, BRDF1-001)
        l = re.sub(r"(?<=\s)0\s*x\s*WO(?=\s)", "0-WO", l, flags=re.I)
        # "ABC WO POTIGUAR", "BARAUNAS WO ABC*", "Galícia WO no Ypiranga" (Potiguar 1950, 1987 e 1990; Baiano 1964): o da
        # esquerda venceu por W.O. ("o ABC não concordou em disputar um jogo extra"); a linha não era lida
        l = re.sub(r"^(?P<a>[ \t]*(?:\[[^\]\n]*\][ \t]+)?[^\s\[(\d][^\[(\n]*?[A-Za-zÀ-ú.)])(?<![ \t]x)[ \t]+(?i:wo)[ \t]+(?:no[ \t]+)?(?P<b>[A-ZÀ-Ý][^\[(\n]*?)\*?[ \t]*(?:\(\s*\d+\s*\))?[ \t]*$",
                   lambda m: f"{m['a']}  awd  {m['b'].strip()}  [W.O.: victory awarded to "
                             f"{re.sub(r'^[ \t]*(?:\[[^\]]*\][ \t]+)?', '', m['a']).strip()}]", l)
        nova = None
        if (m := SO_NOTA.match(l)):
            nota = re.sub(r"\s+", " ", m["nota"]).strip()
            limpa = re.sub(r"^\[\?\]\s*", "", nota).strip("[]() ")
            a, b = m["m"].strip(), m["v"].strip()
            if EMPATE.match(limpa):
                nova = f"{m['pre']}{a}  emp  {b}  [score unknown; draw]"
            elif VENCEDOR.search(limpa) and not re.search(r"(?i)\bor\b", limpa):
                # o 1º nome da nota que é um dos dois clubes ("apparently won by Rio Branco": "apparently" não é)
                venc = next((v for mv in VENCEDOR.finditer(limpa) if (v := _lado((mv["x"] or mv["y"] or mv["z"]).strip(), a, b))), None)
                anulado = re.search(r"(?i)annul|anulad|cancel", limpa)
                pontos = WO_NA_NOTA.search(limpa)
                if venc and anulado and not pontos:
                    TIRADOS.append((0, f"anulado: {l.strip()}"))
                    continue   # "[Botafogo won, but match was annulled and rescheduled to Jul 28]": fora, vale o refeito
                if "[?]" in nota and not pontos:
                    venc = None   # "[?]  (União Sportiva venceu o jogo)": a página duvida (e a tabela dela não conta o jogo)
                if venc:
                    resto = "" if re.fullmatch(r"(?i)[^;.]*\b(won|venceu)( by W\.?O\.?)?\.?", limpa) else f"; {limpa}"
                    tipo = "W.O.: victory awarded to" if pontos else "score unknown; victory awarded to"
                    nova = f"{m['pre']}{a}  awd  {b}  [{tipo} {venc}{resto}]"
        elif (m := EMPATOU_SOLTO.match(l)) and not NAO_CLUBE.search(m["m"] + " " + m["v"]):   # "Americano drew Sampaio Corrêa"
            nova = f"{m['pre']}{m['m'].strip()}  emp  {m['v'].strip()}  [score unknown; draw]"
        elif (m := BT.match(l)):
            nova = f"{m['pre']}{m['m'].strip()}  awd  {m['v'].strip()}  [score unknown; victory awarded to {m['m'].strip()}]"
        elif (m := VENCEU_SOLTO.match(l)) and not NAO_CLUBE.search(m["m"]) and not NAO_CLUBE.search(m["v"]) \
                and len(m["m"].split()) <= 4 and len(m["v"].split()) <= 4:
            tipo = "W.O.: victory awarded to" if m["wo"] else "score unknown; victory awarded to"
            nova = f"{m['pre']}{m['m'].strip()}  awd  {m['v'].strip()}  [{tipo} {m['m'].strip()}]"
        saida.append(nova if nova is not None else l)
    return "\n".join(saida)


def ler_planilha(bruta: str) -> dict | None:
    """Linha de jogo da página em planilha: data, hora, estádio (quando há), mandante, placar, visitante e autores."""
    m = PLANILHA.match(bruta)
    if not m or m["mes"].lower() not in MESES:
        return None
    resto = m["resto"]
    ms = re.search(r"(?<=\s)(\d{1,2})-(\d{1,2})(?=\s|$)", resto)
    if not ms:
        return None
    cols = [c for c in re.split(r"\s{2,}", resto[:ms.start()].strip()) if c]
    dm = re.match(r"\s*(\S.*?)(?:\s{2,}(.*))?\s*$", resto[ms.end():])
    if not cols or not dm:
        return None
    uf = lambda n: re.sub(r"\s+-\s+([A-Z]{2})$", r"-\1", n.strip())   # "Paysandu - PA" -> "Paysandu-PA"
    a = int(m["ano"])
    return {"data": f"{2000 + a if a < 50 else 1900 + a:04d}-{MESES[m['mes'].lower()]:02d}-{int(m['dia']):02d}", "hora": m["hora"] or "",
            "estadio": "  ".join(cols[:-1]), "mandante": uf(cols[-1]), "visitante": uf(dm[1]), "gm": int(ms[1]), "gv": int(ms[2]),
            "gols": (dm[2] or "").strip()}


# nota que continua numa coluna à direita dos jogos de baixo (Carioca: "São Cristóvão 2-2 Madureira   [points awarded to São
# Cristóvão - O São Cristóvão" / "22/Jul  Madureira 0-4 Flamengo   ganhou os pontos porque o Madureira colocou em" ...): o
# leitor juntava as linhas para fechar o colchete e os jogos de baixo sumiam dentro da nota (revisão de 23/12, item 1). O
# texto da coluna da direita volta para a linha que abriu a nota, e cada jogo fica na sua linha. Ligado no Carioca
NOTA_EM_COLUNA = False
_JOGO_E_COLUNA = re.compile(r"^(?P<esq>[ \t]*\S.*?\s\d{1,2}\s*[-x]\s*\d{1,2}\s+\S.*?)[ \t]{3,}(?P<dir>[^\s\[].*?)[ \t]*$")


def nota_em_coluna(t: str) -> str:
    saida: list[str] = []
    aberta = None   # índice (em saida) da linha de jogo com a nota aberta
    for l in t.split("\n"):
        if aberta is not None:
            # (ou a data do bloco de baixo à esquerda: "[Mar 5]      all players from Olaria were sent off, victory awarded",
            # RJ 2003, MT 1977, PR 2000; RC5-631)
            # (ou nada à esquerda, só o recuo: "                  originally 2-0, União used an", MT 1977)
            m = (_JOGO_E_COLUNA.match(l) or re.match(r"^(?P<esq>[ \t]*\[[^\]\n]{3,20}\])[ \t]{3,}(?P<dir>[^\s\[].*?)[ \t]*$", l)
                 or re.match(r"^(?P<esq>)[ \t]{12,}(?P<dir>[^\s\[].*?)[ \t]*$", l))
            if m and not re.match(r"\S.*?\s\d{1,2}\s*[-x]\s*\d{1,2}\s", m["dir"]):
                saida[aberta] += " " + m["dir"]
                if m["esq"]:
                    saida.append(m["esq"])
                if saida[aberta].count("[") <= saida[aberta].count("]") and saida[aberta].count("(") <= saida[aberta].count(")"):
                    aberta = None
                continue
            aberta = None
        saida.append(l)
        # (também a linha de W.O., sem placar: "Auto Esporte  awd  Santos  [points awarded to Santos, ..."; PB 1974, RC5-432)
        if re.search(r"\s\d{1,2}\s*[-x]\s*\d{1,2}\s|\s(?:awd|wo|dns)\s", l, re.I) and \
                (l.count("[") > l.count("]") or l.count("(") > l.count(")")):
            aberta = len(saida) - 1
    return "\n".join(saida)


def texto(ano: int, arquivo: str | None = None) -> str:
    """Texto puro da página (tira as tags e as entidades; tabulação vira espaços)."""
    arquivo = arquivo or MODELO.format(ano=ano)
    bruto = (PASTA / arquivo).read_bytes()
    try:
        t = bruto.decode("utf-8")
    except UnicodeDecodeError:
        t = bruto.decode("latin-1")
    t = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", t)
    t = re.sub(r"(?i)<br\b[^>]*>", "\n", t)   # também "<br\r\n style=...>" (A2 2021)
    t = re.sub(r"(?i)</t[dh]>", "  ", t)   # tabela HTML (2016 em diante): a célula vira espaço e a linha vira quebra
    t = re.sub(r"(?i)</tr>", "\n", t)
    if QUEBRA_BLOCOS:
        t = re.sub(r"(?i)</?(?:p|pre|h[1-6]|div|center)\b[^>]*>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ").replace("\r", "").replace("﻿", "")
    t = t.expandtabs(8)
    if NOTA_EM_COLUNA:
        t = nota_em_coluna(t)
    for padrao, troca, _motivo in CORRECOES.get(arquivo, []):
        t = padrao(t) if callable(padrao) else re.sub(padrao, troca, t, flags=re.M)   # função: reescreve a página inteira
    t = costurar(t)
    return resultado_sem_placar(t) if RESULTADO_SEM_PLACAR else t


def costurar(t: str) -> str:
    """Junta linhas que a página quebrou no meio (1988): colchete ou parêntese aberto, jogo sem o
    visitante ("Treze   1-1" / "Fluminense [pen 3-2]") e linha de tabela sem os números do fim."""
    for _ in range(3):
        t = re.sub(r"\[([^\]\n]*)\n\s*(?!\[)", r"[\1 ", t)   # sem engolir a próxima linha que já abre colchete (a data)
        t = re.sub(r"\(([^)\n]*)\n\s*", r"(\1 ", t)
    linhas, saida, i = t.split("\n"), [], 0
    while i < len(linhas):
        l = linhas[i]
        jogo_sem_visitante = re.match(r"^\s*[^\d\s\[].*?\s\d{1,2}-\d{1,2}\s*$", l)
        # linha de tabela sem os números do fim (não a lista de participantes, que tem "(Cidade-UF)")
        tabela_cortada = re.match(r"^\s*\d{1,2}-[^\d\s]", l) and "(" not in l and not re.search(r"\d+-\s*\d+\s+\d+", l)
        if (jogo_sem_visitante or tabela_cortada) and i + 1 < len(linhas):
            j = i + 1
            while j < len(linhas) and not linhas[j].strip():
                j += 1
            if tabela_cortada and not jogo_sem_visitante and (j >= len(linhas) or not re.match(r"^\s*\d", linhas[j])):
                j = len(linhas)   # a próxima não continua a tabela: não junta
            if j < len(linhas):
                linhas[j] = l.rstrip() + "  " + linhas[j].strip()
                i = j
                continue
        saida.append(l)
        i += 1
    return "\n".join(saida)


def limpar_nome(nome: str) -> str:
    if "Ã" in nome:   # acento quebrado (texto em UTF-8 lido como Latin-1): "CriciÃºma"
        try:
            nome = nome.encode("latin-1").decode("utf-8")
        except UnicodeError:
            pass
    nome = re.sub(r"\s*\((?![A-Z]{2}\))[^)]*\)\s*$", "", nome)   # "(Fortaleza campeão)", "(Encerrado aos 82min)"; fica "(SP)"
    nome = re.sub(r"(?<=[A-Za-zÀ-ÿ])\d+$", "", nome)   # "Bragantino0" (erro de digitação da fonte)
    return re.sub(r"\s{2,}", " ", nome).strip(" .:*")


def nome_valido(nome: str) -> bool:
    """Descarta o que só tem cara de jogo: médias de tabela ("0,593 0,111"), linha de tabela colada
    ("10Avaí/SC 37 27"), notas de rodapé com placar no meio do texto."""
    if not 2 <= len(nome) <= 32 or "," in nome or nome[0] in "[(":
        return False
    if re.search(r"\d", nome) and not re.match(r"^\d+ de ", nome):
        return False
    return not re.search(r"\b(the|due|partida|between|match|originally|awarded|abandoned|result)\b", nome, re.I)


def inverter_pen(nota: str) -> str:
    """A nota de pênaltis da linha "A  0-0  0-0  B  [pen 2-3]" segue a ordem da linha (A-B); no jogo de volta, com B
    mandante, ela vira "pen 3-2" (mandante-visitante)."""
    return re.sub(r"(pen\w*\s*)(\d+)\s*-\s*(\d+)", lambda m: f"{m[1]}{m[3]}-{m[2]}", nota or "", flags=re.I)


def aplicar_tribunal(jogo: "Jogo") -> None:
    """Resultado dado no tribunal (awd / W.O.): "awarded 2-0 to Sta.Cruz" (placar do vencedor),
    "awarded 0-1" (mandante-visitante) ou "victory awarded to Uberaba" (sem placar)."""
    m = re.search(r"awarded\s+(\d+)-(\d+)(?:\s+to\s+([^;,\]]+))?", jogo.nota, re.I)
    if m:
        a, b, quem = int(m[1]), int(m[2]), (m[3] or "").strip()
        # o vencedor é o nome logo depois do "to" ("awarded 1-0 to Palmeiras because Felipeia fielded irregular players", PB
        # 1944: o resto da frase tem o outro clube e trocava o vencedor; RC5-362)
        quem = re.split(r"(?i)\s+(?:because|due|for|as|after|por|porque|pois)\b", quem)[0].strip()
        if quem:   # placar visto pelo vencedor
            vis = chave(quem)[:4] in chave(jogo.visitante) or chave(jogo.visitante)[:4] in chave(quem)
            jogo.gm, jogo.gv = (min(a, b), max(a, b)) if vis else (max(a, b), min(a, b))
        else:
            jogo.gm, jogo.gv = a, b


def ano_escrito(a: int, ano: int, corrente: int) -> int:
    """Ano escrito na data da página. Com 2 dígitos, o século mais perto da temporada ("14" na página de 1914 é 1914, não
    2014; "28" na de 1928 não é 2028: BRABA1-002, BRACE1-004). Longe da temporada (mais de um ano antes ou depois) é erro de
    digitação ("0978" em 1978, "3003" em 2003, "1987" no campeonato de 1984: BRAPR1-004): fica o ano corrente da página."""
    if a < 100:
        a = min((1800 + a, 1900 + a, 2000 + a), key=lambda x: abs(x - ano)) if ano > 31 else a + (1900 if a > 30 else 2000)
    if ano > 31 and not ano - 1 <= a <= ano + 1:
        return corrente
    return a


def ano_inicial(linhas: list[str], ano: int) -> int:
    """Ano das primeiras datas da página. A página que abre em out-dez sem o ano escrito, vira para jan-mar e segue de abril
    em diante é de uma temporada que começou no ano anterior (Paraense 2006: a 1ª fase em nov-dez de 2005; BRPA1-002); a
    que só vai de out-dez a jan-mar fica com o ano da temporada."""
    meses = []
    for bruta in linhas:
        m = DATA.match(bruta.strip()) or DATA_PT.match(bruta.strip())
        if not m:
            continue
        if m.groupdict().get("ano") and int(m["ano"]) > 31:
            break   # o ano escrito manda daqui em diante
        mes = MESES.get(m["mes"].lower()[:3])
        if mes:
            meses.append(mes)
    if not meses or meses[0] < 10:
        return ano
    virada = next((i for i in range(1, len(meses)) if meses[i] <= 3 and meses[i - 1] >= 10), None)
    return ano - 1 if virada is not None and any(4 <= x <= 9 for x in meses[virada:]) else ano


def ler(ano: int, arquivo: str | None = None) -> tuple[list[Jogo], list[Tabela]]:
    t = texto(ano, arquivo)
    linhas = t.splitlines()
    # começa depois da lista de participantes (o primeiro título de fase/grupo/rodada com jogo logo depois)
    fase, grupo, rodada, data, data2 = "Fase única", "", None, None, None
    ano_data, mes_ant, virou = ano_inicial(linhas, ano), 0, False
    voltou = False   # o ano voltou ao da temporada depois de uma data com o seguinte escrito (RC5-283)
    jogos: list[Jogo] = []
    tabelas: list[Tabela] = []
    tab: Tabela | None = None
    tab_fechada: Tabela | None = None   # a última tabela que acabou, e quantos jogos havia então (RC5-518)
    jogos_no_fim = 0
    ultimo: Jogo | None = None
    iniciou = False
    ficha = False   # dentro da ficha técnica de um jogo ("First leg (Dec 16, 1989):"): o placar ali repete o jogo
    CANCELADOS[ano] = []

    intervalo = None   # "data entre ..." do intervalo de datas da página (D-228), para os jogos de baixo sem data
    intervalo_da_linha: dict[int, str] = {}
    incerta = None   # "data incerta (a página: ...)" do dia marcado com "?" ou "or" (D-246), para os jogos de baixo
    incerta_da_linha: dict[int, str] = {}

    def ler_data(txt: str) -> bool:
        """Aplica a data de "[Sep 12]", "[Nov 04, 12]" (ida e volta), "[09 Outubro]", "[16 Oct]" ou "[xx Oct]"."""
        nonlocal data, data2, ano_data, mes_ant, iniciou, virou, intervalo, voltou, incerta
        # "[1934, Jan 21]" (o ano antes do mês, Mineiro 1933; RC5-280): vira "[Jan 21, 1934]"
        if (ma_ := re.match(r"^\s*\[\s*(\d{4})\s*,\s*([A-Za-z]{3}[a-z]*\.?\s*\d{1,2})\s*\]\s*$", txt)):
            txt = f"[{ma_[2]}, {ma_[1]}]"
        # intervalo de datas ("[Feb 5-7]", "[Mar 31-Apr 2]"): o jogo fica sem data, com "data entre ..." (D-228, 25/12: a
        # regra de todas as coletas; antes, "[Mar 31-Apr 2]" e "[Feb 3-Mar 10]" davam o 1º dia)
        if (mi := INTERVALO.match(txt)) and MESES.get(mi["m1"].lower()):
            m1 = MESES[mi["m1"].lower()]
            m2 = MESES.get((mi["m2"] or mi["m1"]).lower(), m1)
            if mi["ano"]:
                ano_data, virou = ano_escrito(int(mi["ano"]), ano, ano_data), False
            elif mes_ant >= 10 and m1 <= 3 and not virou:
                ano_data, virou = ano_data + 1, True
            mes_ant, iniciou, data, data2, incerta = m2, True, None, None, None
            intervalo = (f"data entre {int(mi['d1']):02d}/{m1:02d} e {int(mi['d2']):02d}/{m2:02d} (a página dá só o "
                         f"intervalo)")
            return True
        explicito = False   # a data traz o ano: vale ele, e a virada recomeça dali
        m = DATA.match(txt)
        if m:
            mes, dia, mes2_txt, dia2 = MESES.get(m["mes"].lower()[:3]), m["dia"], m["mes2"], m["dia2"]
            if m["ano"] and int(m["ano"]) > 31:   # "[Sep 12, 1971]" / "[Feb 2/72]" (e não o 2º dia "[Nov 04, 12]")
                ano_data, explicito = ano_escrito(int(m["ano"]), ano, ano_data), True
            elif m["ano"]:
                dia2, mes2_txt = m["ano"], None
            # o ano no fim de várias datas vale para todas: "[Mar 04 and 11, 1951]", "[Apr 12, 19 and 26, 1953]" (antes o
            # ano se perdia, e as finais de 1950 e 1952 do Sergipano ficavam um ano antes; revisão de 23/12, BRSE1-005)
            if not explicito and (ma := re.search(r"(?:and|e|&|,)\s*\d{1,2}\s*,\s*(\d{4})\s*\]\s*$", txt)):
                ano_data, explicito = ano_escrito(int(ma[1]), ano, ano_data), True
        elif (mn := DATA_NUM.match(txt)):
            d_, m_, a_ = int(mn["dia"]), int(mn["mes"]), int(mn["ano"])
            if not (1 <= d_ <= 31 and 1 <= m_ <= 12):
                return False
            ano_data = ano_escrito(a_, ano, ano_data)
            mes_ant, iniciou, data2, virou, intervalo, incerta = m_, True, None, False, None, None
            data = f"{ano_data:04d}-{m_:02d}-{d_:02d}"
            return True
        else:
            m = DATA_PT.match(txt) or re.match(r"^\s*\[(?P<dia>\d{1,2}|xx)\s+(?P<mes>" + MES_EN + r")\]\s*$", txt, re.I)
            if not m:
                return False
            mes, dia, mes2_txt, dia2 = MESES.get(m["mes"].lower()[:3]), m["dia"], None, None
            if m.groupdict().get("ano"):
                ano_data, explicito = ano_escrito(int(m["ano"]), ano, ano_data), True
        if not mes:
            return False
        # virou o ano (temporada que entra em janeiro): de out-dez para jan-mar, uma vez desde o último ano escrito na
        # página (antes só quando o ano corrente era o da temporada: a página do Paraense de 2010, que abre em
        # "[Nov 21 2009]", ficava com 2009 até o fim; BRPA1-002)
        if explicito:
            virou = voltou = False
        elif voltou and mes <= 6 and mes_ant >= 7:
            # ... e a página volta aos primeiros meses: o ano seguinte de novo (o "[sep 14]" no meio do 3º turno do
            # Paranaense de 1954, jogado em jan-mar/1955: sem isto, fevereiro e março ficavam em 1954)
            ano_data, virou, voltou = ano_data + 1, True, False
        elif mes_ant >= 10 and mes <= 3 and not virou:
            ano_data, virou = ano_data + 1, True
        elif virou and mes >= 10 and 1 <= mes_ant <= 6:
            # a página volta ao fim do ano anterior (o grupo seguinte recomeça em "[Nov 27]" depois de fevereiro: Paraense
            # 2006, cuja 1ª fase foi em nov-dez de 2005; BRPA1-002): o ano volta também
            ano_data, virou = ano_data - 1, False
        elif not virou and ano_data == ano + 1 and mes >= 7 and 1 <= mes_ant <= 6:
            # o mesmo depois de uma data com o ano seguinte escrito ("Leg 1 [Jan 24, 1954]" na final da capital): a seção
            # seguinte (as zonas do interior, set-nov) é do ano da temporada; antes ficava no seguinte, conferir_data a
            # trazia de volta e a final do interior (jan-fev) pulava dois anos e voltava ao da temporada (SE 1953 e 1954,
            # RC5-283)
            ano_data, voltou = ano_data - 1, True
        mes_ant, iniciou, intervalo = mes, True, None
        data = f"{ano_data:04d}-{mes:02d}-{int(dia):02d}" if dia.isdigit() and 1 <= int(dia) <= 31 else None   # "[Mar 77]": não é dia
        data2, incerta = None, None
        # dia marcado como incerto ("[Oct 28?]", "[Jun 23 or 25?]", Maranhense 1981): fica o 1º dia, com a nota (D-246)
        if data and re.search(r"\?|\s(?:or|ou)\s", txt):
            incerta = f"data incerta (a página: {txt.strip().strip('[]').strip()})"
        if dia2 and 1 <= int(dia2) <= 31:
            mes2 = MESES.get((mes2_txt or m["mes"]).lower()[:3], mes)
            data2 = f"{ano_data + (1 if mes2 < mes - 4 else 0):04d}-{mes2:02d}-{int(dia2):02d}"
        return True

    linha_de_cima = ""   # a última linha com texto antes desta ("Overall Table", sozinha antes da tabela: CE 1994 e 2004)
    for n, bruta in enumerate(linhas):
        s = bruta.strip()
        if not s:
            continue
        linha_de_cima, acima = s, linha_de_cima
        if intervalo:
            intervalo_da_linha[n] = intervalo
        if incerta:
            incerta_da_linha[n] = incerta
        if re.match(r"^(first|second|third)\s+leg\s*\(|^jogo\s+(de\s+)?(ida|volta)\b|^(1st|2nd)\s+leg\s*\(", s, re.I):
            ficha = True   # ficha técnica: os placares abaixo repetem o confronto já lido
            continue
        if tab is not None and (re.match(r"^[-=_\s]+$", s) or re.match(r"^(qualified|relegated|promoted|classificad|rebaixad|eliminad)\w*\.?$", s, re.I)):
            continue   # separador ou marca dentro da tabela: a tabela continua
        if tab is not None and tab.linhas and not linha_tabela(bruta):
            tab_fechada, jogos_no_fim = tab, len(jogos)   # (pode continuar logo abaixo: RC5-518)
            tab = None   # acabou a tabela
        if s.lower().startswith("about this document"):
            break
        # data desconhecida (também "[unknown dates]", que virava autor do jogo de cima: "Toinho;unknown dates", RR 1986, BRRR1-005)
        if re.match(r"^\s*\[(unknown(?: dates?)?|\?+|dates? unknow(?:n|ed)|data desconhecida|datas desconhecidas)\]\s*$", s, re.I):
            data, data2, ultimo, ficha, intervalo = None, None, None, False, None
            continue
        if ler_data(bruta):   # linha só com a data
            ultimo, ficha = None, False
            continue
        if CANCELADO.search(s) and not re.search(r"replay|refeito|remarcad", s, re.I) and re.search(r"\d\s*-\s*\d|\bawd\b", s):
            TIRADOS.append((ano, s))   # jogo cancelado ou anulado: fora
            if mc := JOGO_CANCELADO.match(s):
                CANCELADOS[ano].append(Jogo(fase, grupo, rodada, data, limpar_nome(mc["m"]), limpar_nome(mc["v"]),
                                            int(mc["gm"]), int(mc["gv"]), s, linha=n))
            ultimo = None
            continue
        # data na mesma linha do jogo: "[16 Oct] Moto Club  2-2  Santa Cruz" (1994), "[Nov 04, 12]  A  1-1  1-1  B" (1989)
        # (também o W.O. e o resultado sem placar: "[Mar 27] Gama  awd  Planaltina", Brasiliense 1988; o jogo sumia; e o não
        # disputado, "[Nov 13] Flamengo n/p Parnaíba  [The bus ...]", Piauiense 1988, que virava nota do jogo de cima: BRPI1-013)
        md = re.match(r"^\s*(?P<d>\[[^\]]{3,22}\])\s+(?P<resto>\S.*(?:\d\s*-\s*\d|\s(?:awd|emp|dns|wo|wo-\d|\d-wo|n/p|abd)\s).*)$", bruta, re.I) \
            if RESULTADO_SEM_PLACAR else re.match(r"^\s*(?P<d>\[[^\]]{3,22}\])\s+(?P<resto>\S.*\d\s*-\s*\d.*)$", bruta)
        if md and ler_data(md["d"]):
            bruta, ficha = " " + md["resto"], False
            s = bruta.strip()
        if PLACAR_X_ESPACADO:   # Paulista: "26/05/1940 Palestra Itália 2 x 2 Comercial (SP)"
            mn = re.match(r"^\s*(?P<d>\d{1,2}/\d{1,2}/\d{2,4})\s+(?P<resto>\S.*\d\s*[x-]\s*\d.*)$", bruta)
            if mn and ler_data(mn["d"]):
                bruta, ficha = " " + mn["resto"], False
                s = bruta.strip()
            bruta = re.sub(r"(?<=\s)(\d{1,2}) x (\d{1,2})(?=\s)", r"\1-\2", bruta)
        # nota da página sobre a edição, não autores ("[missing dates and results]", AP 1975; "[other dates and results
        # unknown] [demais datas e resultados desconhecidos]", AC 1957; RC5-486)
        if s.startswith("[") and re.search(r"(?i)dates and results|datas e resultados", s):
            ultimo = None
            continue
        if s.startswith("[") and ultimo is not None:   # autores dos gols (podem ocupar mais de uma linha)
            ultimo.gols = (ultimo.gols + " " + s).strip()
            continue
        # (só com o colchete aberto de fato, e não na linha que abre outro bloco: antes, todo texto que não terminava em "]"
        # puxava as linhas de baixo, "[*] 1st match abandoned ..." e "[Cristóvão 56'p] - 2nd leg" também, e o leitor engolia
        # títulos, rodadas, tabelas e jogos: a "SEMIFINAL" do Goiano 1998, a "Championship Finals" do Piauiense e do
        # Maranhense 2006, jogos do Paranaense 1941 e 2005; revisão de 23/12, item 8)
        if ultimo is not None and ultimo.gols.startswith("[") and ultimo.gols.count("[") > ultimo.gols.count("]") \
                and not JOGO.match(bruta) and not _abre_bloco(s):
            ultimo.gols += " " + s   # continuação do colchete
            continue
        if re.match(r"^(moved|postponed|rescheduled) match", s, re.I) or re.match(r"^jogos? adiados?", s, re.I):
            rodada, ultimo = None, None   # jogos adiados: são de rodadas anteriores (o importador descobre qual)
            # a data no título ("Postponed Match Round 2 [Jul 1]", "Moved Matches [May 30]") vale para os jogos de baixo; antes
            # eles ficavam com a data da rodada de cima (Potiguar 1997, BRRN1-008). Sem data no título, ficam sem data (o
            # "Vasco n/p Itabaiana" do Sergipano de 1997 ficava com o dia do jogo de cima; BRSE1-007)
            data, data2, intervalo = None, None, None
            if (dr := re.search(r"\[[^\]]+\]", s)) and (INTERVALO.match(dr[0]) or not re.search(r"\d-\d", dr[0])):
                ler_data(dr[0])
            continue
        r = RODADA.match(s)
        if r and len(s) <= 60:   # "Round 3 [Aug 12-17]": o período tem cara de placar
            # a rodada sem data não herda a da rodada de cima (revisão de 23/12, item 5: DF, MS e SE 1997, RO 1999, RR
            # 2023); nenhuma página põe a data antes da linha da rodada
            rodada, ultimo, iniciou, data, data2, intervalo = int(r.group(1) or r.group(2)), None, True, None, None, None
            if (dr := re.search(r"\[[^\]]+\]", s)) and (INTERVALO.match(dr[0]) or not re.search(r"\d-\d", dr[0])):
                ler_data(dr[0])   # "Round 1 [set 18]": a data vem junto ("Round 2 [Jan 20-22]": o intervalo, D-228)
            continue
        # data na linha do título dos jogos de ida e volta ("First Leg [Jul 13]", "Leg 1 [Jan 24, 1954]"; revisão de 23/12,
        # item 5: BRSE1-006, BRDF1-010, BRMS1-005): a data vale para os jogos de baixo
        if (mt := TITULO_COM_DATA.match(s)) and not re.search(r"\d\s*-\s*\d", mt["d"]) and ler_data(mt["d"]):
            ultimo, ficha = None, False
            continue
        lt = linha_tabela(bruta) if COMECA_COM_POSICAO.match(bruta) or re.match(r"^\s*\d{1,2}[^\d\s]", bruta) else None
        if lt:   # linha de tabela começa com a posição ("1." / "12-"): vale antes de jogo
            # a tabela que a linha de traços, um nome com número ("9.7 de Setembro") ou uma linha solta partiu: a numeração
            # segue e nenhum jogo entrou no meio, então é a mesma tabela (GO 2004, MG 1984, RJ 2007; RC5-518)
            if tab is None and tab_fechada is not None and tab_fechada.linhas and jogos_no_fim == len(jogos) and \
                    (tab_fechada.fase, tab_fechada.grupo) == (fase, grupo) and lt["pos"] == tab_fechada.linhas[-1]["pos"] + 1:
                tab = tab_fechada
            if tab is None:
                tab = Tabela(fase, grupo, "Table", linha=n)
                # (a linha de cima "Overall Table" / "Final standings" não vira título de fase: marca a tabela; RC5-490)
                tab.classificacao_final = tab.classificacao_final or bool(_CLASSIFICACAO_FINAL.search(acima))
                tab.soma = bool(re.search(r"(?i)\bPTS\b.*\bAVG\b", acima))
                tabelas.append(tab)
            tab.linhas.append(lt)
            ultimo = None
            continue
        pub = None   # público no fim da linha do jogo (2005): "att: 18.865", "att: 16.194 (L1)" (L1 = jogo de ida)
        ma = re.search(r"\s+att:\s*([\d.,]+)\s*(?:\((L\d)\))?\s*$", bruta)
        if ma:
            pub = (int(re.sub(r"\D", "", ma[1])), ma[2])
            bruta = bruta[:ma.start()]
            s = bruta.strip()
        if ficha and (JOGO.match(bruta) or IDA_VOLTA.match(bruta)):
            continue   # placar repetido na ficha técnica
        me = ESPECIAL.match(bruta)   # antes do placar: a nota do tribunal ("awarded 2-0") tem cara de placar
        vis_e, nota_e = (limpar_nome(me["v"]), (me["nota"] or "").strip()) if me else ("", "")
        if me and RESULTADO_SEM_PLACAR and not nome_valido(vis_e):
            # W.O. com a explicação depois do visitante ("Fênix FC   (O Vasco cedeu os pontos ...)"): o resto vai para a nota
            pedacos = re.split(r"\s{2,}", me["v"].strip(), maxsplit=1)
            if len(pedacos) > 1 and nome_valido(limpar_nome(pedacos[0])):
                vis_e = limpar_nome(pedacos[0])
                nota_e = "; ".join(x for x in (nota_e, pedacos[1].strip(" ()")) if x)
        if me and iniciou and nome_valido(limpar_nome(me["m"])) and nome_valido(vis_e):
            ultimo = Jogo(fase, grupo, rodada, data, limpar_nome(me["m"]), vis_e, None, None,
                          nota_e, especial=me["tipo"].lower(), linha=n)
            aplicar_tribunal(ultimo)
            if ultimo.especial == "abd" and ultimo.gm is not None and re.search(r"(?i)awarded\s+\d+-\d+", ultimo.nota):
                ultimo.especial = "awd"   # "River  abd  Paysandu  [abandoned at 3-3, awarded 1-0]": vale o do tribunal (BRPI1-005)
            if ultimo.especial == "n/p" and (mp := PONTOS_DADOS.search(ultimo.nota)) and \
                    (venc := _lado(mp["x"].strip(), ultimo.mandante, ultimo.visitante)):
                # "[Nov 3] Paysandu n/p Remo  [points awarded to Remo]" (Paraense 1988, o boicote da fase final): os pontos
                # foram dados, é W.O. (D-15)
                ultimo.especial = "awd"
                ultimo.nota = f"W.O.: victory awarded to {venc}; {ultimo.nota}"
            if ultimo.gm is None and re.fullmatch(r"\d-wo|wo-\d", ultimo.especial):   # "0-WO": W.O. a favor do visitante
                # vitória sem gols, com o vencedor na nota (D-15 e D-59; antes, o placar de 3-0 da tabela publicada). O
                # algarismo é o placar do lado dele: "0-WO" e "WO-0" dão a vitória ao lado do WO, mas "1-WO" e "WO-1" ao do
                # 1 (o WO marca quem faltou, como no Mineiro; revisão de 23/12, BRPB1-011: 11 W.O. de 1936-1937 trocados)
                d, algarismo_antes = int(re.search(r"\d", ultimo.especial)[0]), ultimo.especial[0].isdigit()
                lado_do_numero = ultimo.mandante if algarismo_antes else ultimo.visitante
                lado_do_wo = ultimo.visitante if algarismo_antes else ultimo.mandante
                venc = lado_do_numero if d > 0 else lado_do_wo
                ultimo.especial = "awd"
                ultimo.nota = f"W.O.: victory awarded to {venc}" + ("; " + ultimo.nota if ultimo.nota else "")
            jogos.append(ultimo)
            continue
        m3 = TRES_JOGOS.match(bruta)
        if m3 and iniciou and not COMECA_COM_POSICAO.match(bruta):
            a, b, nota = limpar_nome(m3["m"]), limpar_nome(m3["v"]), (m3["nota"] or "").strip()
            if nome_valido(a) and nome_valido(b):
                jogos.append(Jogo(fase, grupo, rodada, data, a, b, int(m3["a1"]), int(m3["b1"]), "", linha=n))
                jogos.append(Jogo(fase, grupo, rodada, None, b, a, int(m3["b2"]), int(m3["a2"]), "", linha=n))
                ultimo = Jogo(fase, grupo, rodada, None, b, a, int(m3["b3"]), int(m3["a3"]), inverter_pen(nota), linha=n)
                jogos.append(ultimo)
                continue
        mi = IDA_VOLTA.match(bruta)
        if mi and iniciou and not COMECA_COM_POSICAO.match(bruta):
            a, b, nota = limpar_nome(mi["m"]), limpar_nome(mi["v"]), (mi["nota"] or "").strip()
            if nome_valido(a) and nome_valido(b):
                jogos.append(Jogo(fase, grupo, rodada, data, a, b, int(mi["a1"]), int(mi["b1"]), "", linha=n))
                ultimo = Jogo(fase, grupo, rodada, data2, b, a, int(mi["b2"]), int(mi["a2"]), inverter_pen(nota), linha=n)
                jogos.append(ultimo)
                if pub:
                    jogos[-2 if pub[1] != "L2" else -1].publico = pub[0]
                continue
        pl = ler_planilha(bruta)
        if pl:
            ultimo = Jogo(fase, grupo, rodada, pl["data"], limpar_nome(pl["mandante"]), limpar_nome(pl["visitante"]), pl["gm"], pl["gv"],
                          gols=pl["gols"], linha=n, hora=pl["hora"], estadio=pl["estadio"])
            jogos.append(ultimo)
            iniciou = True
            continue
        mj = JOGO.match(bruta)
        if mj and iniciou and not COMECA_COM_POSICAO.match(bruta):
            a, b = limpar_nome(mj["m"]), limpar_nome(mj["v"])
            nota_extra = ""
            if RESULTADO_SEM_PLACAR and nome_valido(a) and not nome_valido(b):
                # texto depois do visitante ("Potiguar/P   Att: preliminary match of ABC", "Quatro de Julho   Lindolfo
                # Monteiro", "Penarol   played in Stadium..."): o visitante é o pedaço antes, o resto vai para a nota. Não vale
                # quando o texto mexe no resultado (pontos, anulação, W.O.): a linha fica para a coleta decidir
                # (também a cidade depois de " - " ou " / ": "Vitoriense - Santa Vitória do Palmar", Gaúcho 1931)
                pedacos = re.split(r"\s{2,}|\s+[–-]\s+(?=played)|\s+(?=(?:att[:;]|played in|preliminary)\b)|"
                                   r"\s+[-/–]\s+(?=[A-ZÀ-Ý][^\d\[\]]*$)", mj["v"].strip(), maxsplit=1, flags=re.I)
                resto = pedacos[1] if len(pedacos) > 1 else ""
                outro_jogo = re.search(r"[A-Za-zÀ-ú.)]\s+\d{1,2}\s*[-x]\s*\d{1,2}\s+[A-Za-zÀ-ú]", resto)   # dois jogos lado a lado
                if resto and not outro_jogo and not MEXE_NO_RESULTADO.search(resto) \
                        and nome_valido(limpar_nome(pedacos[0])):
                    b, nota_extra = limpar_nome(pedacos[0]), resto.strip(" ()")
            if nome_valido(a) and nome_valido(b):
                nota = "; ".join(x for x in ((mj["nota"] or "").strip(), nota_extra) if x)
                ultimo = Jogo(fase, grupo, rodada, data, a, b, int(mj["gm"]), int(mj["gv"]), nota, linha=n)
                if PONTOS_NA_NOTA and (mp := PONTOS_DADOS.search(nota)) and \
                        (venc := _lado(mp["x"].strip(), a, b)) and not re.search(r"(?i)\bnot\b|não foi confirmado", nota):
                    # pontos dados fora de campo ("match awarded as win of América due to ...", "points awarded to Carioca"):
                    # vitória sem gols de quem ganhou os pontos, com o placar de campo na nota (D-15; revisão de 23/12)
                    ultimo.nota = f"W.O.: victory awarded to {venc}; pontos dados fora de campo; placar de campo {ultimo.gm}-{ultimo.gv}; {nota}"
                    ultimo.gm = ultimo.gv = None
                    ultimo.especial = "awd"
                elif (mg := PONTOS_GANHOS.search(nota)) and not PONTOS_EM_DUVIDA.search(nota) and \
                        (lado := _lado(mg["x"].strip(), a, b)):
                    venc = lado if mg["r"] == "won" else (b if lado == a else a)
                    ultimo.nota = f"W.O.: victory awarded to {venc}; pontos dados fora de campo; placar de campo {ultimo.gm}-{ultimo.gv}; {nota}"
                    ultimo.gm = ultimo.gv = None
                    ultimo.especial = "awd"
                ultimo.publico = pub[0] if pub else None
                jogos.append(ultimo)
                continue
        if SEM_PLACAR.match(bruta) and iniciou:
            ultimo = None   # jogo ainda sem resultado na página
            if re.search(r"\b(won|tie|draw|w\.?o\.?|awarded|venceu|empate)\b", s, re.I):   # ... ou com o resultado sem placar
                NAO_LIDOS.append((arquivo or MODELO.format(ano=ano), n + 1, s))
            continue
        ultimo = None
        if iniciou and CARA_DE_JOGO.match(s):
            NAO_LIDOS.append((arquivo or MODELO.format(ano=ano), n + 1, s))
        # título? (curto, sem cara de frase)
        if len(s) <= 60 and not s.endswith(".") and not s.startswith(("[", "(")) and not IGNORAR_TITULO.match(s):
            r = RODADA.match(s)
            if r:
                rodada, data, data2 = int(r.group(1) or r.group(2)), None, None; iniciou = True   # sem herdar a data
                continue
            if GRUPO.search(s):
                # "Table:" seguido do título do grupo: a tabela aberta (ainda vazia ou do grupo anterior) fecha aqui
                grupo, rodada, data, tab = s, None, None, None; iniciou = True
                continue
            if (FASE.search(s) or RODADA_COPA.search(s)) and not re.search(r"\(.*-[A-Z]{2}\)", s):
                fase, grupo, rodada, ficha, data, intervalo = s, "", None, False, None, None; iniciou = True
                if (dt := re.search(r"\[\s*([^\]]+?)\s*\]", s)):   # "First Round [ Jul 19 and Jul 22 ]": a data vem junto
                    ler_data(f"[{dt.group(1)}]")
                    fase = s[:dt.start()].strip() or s
                continue
        if re.match(r"^(table|tabela|classifica)", s, re.I):
            tab = Tabela(fase, grupo, s, linha=n)
            tabelas.append(tab)
    # ida e volta numa linha ("Botafogo 2-1 3-3 Ponte Preta") com um colchete de autores para cada jogo embaixo: os dois
    # iam para a volta e nenhum gol era lido (Paulista 2001-2004, RC5-146): o 1º vai para a ida
    # (também com o público no meio, "[Chiquinho (2), ...] att: 10,534 [Helinho 81'] att: 14,045", que sai do texto; e a
    # nota da ida, "1st match in Barras", vai para a ida: RN 2004, PI 2004, RC5-731)
    for k in range(1, len(jogos)):
        ida, volta = jogos[k - 1], jogos[k]
        sem_publico = re.sub(r"(?i)\s*att[:;]?\s*[\d.,]+", " ", volta.gols or "")
        if ida.linha == volta.linha and not ida.gols and \
                (mg := re.fullmatch(r"\s*(\[[^\[\]]*\])\s*(\[[^\[\]]*\])\s*", sem_publico)):
            if (mn := re.match(r"(?i)\s*(1st (?:match|leg)[^;]*)(?:;\s*)?", volta.nota or "")) and not ida.nota:
                ida.nota, volta.nota = mn[1].strip(), volta.nota[mn.end():].strip()
            # (o 2º colchete vem na ordem da linha, o mandante da ida primeiro: na volta os lados trocam)
            lados = mg[2][1:-1].split(";")
            ida.gols, volta.gols = mg[1], (f"[{lados[1].strip()}; {lados[0].strip()}]" if len(lados) == 2 else mg[2])
    for j in jogos:
        conferir_data(j, ano)
        # W.O. com o placar dado ("A  awd  B  [awarded 1-0 ...]", "(awd 1-0)"): sem gols nos estaduais, vitória de quem
        # ganhou, com o placar dado na nota (D-59 A, D-15; RC5-358 e RC5-361: PB, RN e PR ficavam com o 1-0 no placar)
        if RESULTADO_SEM_PLACAR and j.especial == "awd" and j.gm is not None and j.gv is not None and j.gm != j.gv:
            venc = j.mandante if j.gm > j.gv else j.visitante
            dado = "" if re.search(r"(?i)awarded\s+\d+-\d+", j.nota or "") else f"; placar dado {j.gm}-{j.gv}"
            j.nota = f"W.O.: victory awarded to {venc}{dado}" + ("; " + j.nota if j.nota else "")
            j.gm = j.gv = None
        # (não quando a linha do jogo traz o dia dele, "CSA(AL) 0-4 São Paulo(SP) [Feb 18]": o leitor da Copa o lê da nota;
        # RC5-243, Copa de 1999)
        if j.data is None and (iv := intervalo_da_linha.get(j.linha)) and \
                not re.search(r"\d\s+\S.*\[\s*(?:" + MES_EN + r")\s+\d{1,2}\b", linhas[j.linha] if j.linha < len(linhas) else "", re.I):
            j.nota = "; ".join(x for x in (j.nota, iv) if x)
        if j.data and (inc := incerta_da_linha.get(j.linha)):
            j.nota = "; ".join(x for x in (j.nota, inc) if x)
        # "Corinthians 0-0 Santos  [postponed to Mar 15]" (Paulista 1995): o jogo, com o placar, é o do dia do adiamento; antes
        # ficava com a data da rodada (RC5-275; o Futebol Nacional dá o dia do adiamento)
        if j.data and (mp := re.search(r"(?i)\bpostponed\s+to\s+(" + MES_EN + r")[a-z]*\.?\s+(\d{1,2})\b", j.nota or "")):
            mes_a, dia_a = MESES.get(mp[1].lower()[:3]), int(mp[2])
            if mes_a and 1 <= dia_a <= 31:
                a_ = int(j.data[:4]) + (1 if mes_a < int(j.data[5:7]) - 6 else 0)
                j.data = f"{a_:04d}-{mes_a:02d}-{dia_a:02d}"
    # a mesma tabela duas vezes na fase (a página a repete antes e depois dos jogos, Sul-Mato-Grossense 1980-1988 e 2011):
    # fica a primeira (revisão de 23/12, item 9: tabelas_publicadas.csv repetia tabelas em 6 a 20 temporadas por estadual)
    # ... e a tabela cujas linhas já estão todas noutra tabela da fase (a página corta a tabela e depois a repete inteira:
    # Paranaense 1923, o 2º turno com os 4 primeiros duas vezes)
    linhas_de = [{repr(r) for r in tb.linhas} for tb in tabelas]
    unicas = []
    for i, tb in enumerate(tabelas):
        dentro = [j for j, outra in enumerate(tabelas) if j != i and outra.fase == tb.fase and tb.linhas
                  and linhas_de[i] <= linhas_de[j] and (linhas_de[i] < linhas_de[j] or j < i)]
        if not dentro:
            unicas.append(tb)
    # a nota de rodapé ("[2] Juventude qualify on away goals") lida como autores do jogo de cima vai para o jogo marcado com
    # o mesmo sinal logo acima ("Grêmio 2-3 Juventude  [2]", RS 2008; RC5-572); sem jogo marcado, fica onde está
    for k, j in enumerate(jogos):
        m = re.match(r"\[(\*?\d+|\*+)\]\s*(?=\S)", j.gols or "")
        if not m:
            # (ou lida como a nota do jogo: "* points awarded to Central ...", PE 1979)
            mn = re.match(r"(\*+|\*?\d+)\s+(?=[A-Za-z])", j.nota or "")
            alvo = mn and next((x for x in reversed(jogos[max(0, k - 30):k]) if (x.nota or "").strip() == mn[1]), None)
            if alvo:
                alvo.nota, j.nota = j.nota[mn.end():].strip(), ""
            continue
        # (o sinal do jogo marcado fica no texto dos autores, "[2]", ou na nota dele, "2")
        alvo = next((x for x in reversed(jogos[max(0, k - 30):k])
                     if (x.gols or "").strip() == m[0].strip() or (x.nota or "").strip() == m[1]), None)
        if alvo is not None:
            if (alvo.nota or "").strip() == m[1]:
                alvo.nota = ""
            alvo.gols, j.gols = j.gols, ""
    # os autores do jogo de baixo que a página colava no de cima ("... Ceará 4-2 Boa Viagem [Mota, ...]") vão para o jogo
    # deles, quando ele está na página sem autores (o mesmo placar, o mando como na página ou trocado; RC5-632)
    chave_nome = lambda n: re.sub(r"\W+", "", limpar_nome(n).casefold())
    for j in jogos:
        i = _corte_outro_jogo(j.gols.strip()) if j.gols else None
        if i is None:
            continue
        for mo in re.finditer(r"([A-Za-zÀ-ÿ][^\[\]\d]*?)\s+(\d{1,2})\s*-\s*(\d{1,2})\s+([^\[\]\d]+?)\s*(\[[^\[\]]*\])",
                              j.gols.strip()[i:]):
            m, gm, gv, v, aut = mo[1], int(mo[2]), int(mo[3]), mo[4], mo[5]
            m = re.sub(r"^.*?\d{4}\s+", "", m)   # ("24.10.1953 BOTAFOGO 6-0 BANGU": a data na frente)
            for x in jogos:
                if x is j or x.gols:
                    continue
                if ((chave_nome(x.mandante), chave_nome(x.visitante), x.gm, x.gv) == (chave_nome(m), chave_nome(v), gm, gv) or
                        (chave_nome(x.mandante), chave_nome(x.visitante), x.gm, x.gv) == (chave_nome(v), chave_nome(m), gv, gm)):
                    if chave_nome(x.mandante) != chave_nome(m):   # mando trocado: os lados dos autores também
                        aut = "[" + "; ".join(reversed(aut.strip("[]").split(";"))).strip() + "]" if ";" in aut else aut
                    x.gols = aut
                    break
    for j in jogos:   # no texto dos autores, só os autores (RC5-509)
        if j.gols:
            j.gols, notas = separar_notas_dos_autores(j.gols)
            if notas:
                j.nota = "; ".join(x for x in (j.nota, notas) if x)
    return sem_repetidos(jogos, ano), unicas


# frase da página dentro do colchete dos autores ("[America walked over due to a friendly match ...]", "[Match suspended
# after 77' ...]", "[Equador was excluded ...]")
_FRASE_NOTA = re.compile(r"(?i)\b(?:match(?:es)?|walked over|was|were|excluded|deducted|suspended|originally|scheduled|"
                         r"interrupted|abandoned|quit|league|points?|forfeit\w*|replayed|did not|awarded|because|due to|"
                         r"played in|stopped|valid|postponed|"
                         # (em português: "[Esse jogo foi encerrado aos 10 minutos ... A FMF decidir dar vitória ao Bacabal
                         # por 1-0.]", MA 2007; RC5-573)
                         r"jogo|partida|encerrad[oa]|interrompid[oa]|adiad[oa]|declarad[oa]|decidiu|decidir)\b")
# texto de outro jogo colado no colchete (a linha da página que não fechou o colchete engole as de baixo): a rodada, a
# data de outro jogo ("[28-03]", "[Jul 14]", "[Fev 27", "24.10.1953") ou o placar entre dois nomes ("Ceará 4-2 Boa
# Viagem", "BOTAFOGO 6-0 BANGU"). O nome antes do placar começa com maiúscula: "0-1 and 4-2 Ezio" (o placar parcial dos
# autores, RJ 1991) não é outro jogo (RC5-571)
_RODADA = re.compile(r"\b(?i:rodada|round)\s+\d+\b")
_DATA_OUTRO = re.compile(r"\[\s*\d{2}[-/.]\d{2}(?:[-/.]\d{2,4})?\s*\]|\b\d{1,2}\.\d{1,2}\.\d{4}\b|"
                         # (o mês inteiro ou abreviado: "[Junior 18'" e "[Marcelinho 40'" são autores)
                         r"(?i:\[\s*(?:jan(?:uary|eiro)?|feb(?:ruary)?|fev(?:ereiro)?|mar(?:ch|ço|co)?|apr(?:il)?|abr(?:il)?|"
                         r"may|mai(?:o)?|jun(?:e|ho)?|jul(?:y|ho)?|aug(?:ust)?|ago(?:sto)?|sep(?:t(?:ember)?)?|set(?:embro)?|"
                         # (e o dia desconhecido: "[Nov ??]", CE 1923; RC5-634)
                         r"oct(?:ober)?|out(?:ubro)?|nov(?:ember|embro)?|dec(?:ember)?|dez(?:embro)?)\.?\s+(?:\d{1,2}\b|\?+))")
_RODAPE_LETRA = re.compile(r"\[[a-z]\]\s*\S")
_PLACAR_OUTRO = re.compile(r"\b[A-ZÀ-Ý][\wÀ-ú.'-]*\s+\d{1,2}\s*-\s*\d{1,2}\s+[A-ZÀ-Ý]")
_OUTRO_JOGO = re.compile(f"{_RODADA.pattern}|{_DATA_OUTRO.pattern}|{_PLACAR_OUTRO.pattern}")


def _corte_outro_jogo(t: str) -> int | None:
    """Onde começa o texto de outro jogo colado no texto dos autores (None: não há). No placar, o corte vai ao começo do
    nome do mandante ("Rio Branco 0-2 Paraná", não "Branco")."""
    achados = []
    # (as notas de rodapé da rodada por letra, "[a] 1st leg played in Maceió ... [b] ...", vêm depois dos autores do último
    # jogo e são dos confrontos marcados: Copa do Brasil, RC5-572)
    for rx in (_RODADA, _DATA_OUTRO, _RODAPE_LETRA):
        if (m := rx.search(t)):
            achados.append(m.start())
    if (m := _PLACAR_OUTRO.search(t)):
        i = m.start()
        mm = re.search(r"(?:\b(?:[A-ZÀ-Ý][\wÀ-ú.'-]*|d[aeo]s?)\s+)+$", t[:i])
        achados.append(mm.start() if mm else i)
    return min(achados) if achados else None


def _fechar_colchete(t: str) -> str:
    """O colchete dos autores que a página não fechou ("[Cafu, Pael, Ronis;") ou fechou com ")" ("[...; Wilsinho)")."""
    if t.count("[") > t.count("]"):
        if t.endswith(")") and t.count(")") > t.count("("):
            return t[:-1] + "]"
        return t.rstrip(" ,|") + "]"
    return t


def notas_d307(jogos: list, regras: list[tuple[str, str]]) -> None:
    """D-307: a nota com "cancelled" / "annulled" que ficou no texto dos autores (separar_notas_dos_autores não a tira),
    caso a caso. regras: [(padrão da nota, destino)]; "anulado": a nota vai para a nota do jogo, e a regra dos anulados
    de cada estado o tira da conta (os anulados de fato); "fora": a nota sai do texto dos autores e o jogo fica e conta
    (a palavra é de outra linha da página)."""
    for j in jogos:
        for padrao, destino in regras:
            m = re.search(padrao, j.gols or "")
            if not m:
                continue
            j.gols = re.sub(r"\s+", " ", j.gols[:m.start()] + " " + j.gols[m.end():]).strip()
            # ("obs": a nota vai para a do jogo, que fica e conta; chamar depois da regra dos anulados, MG 1958, RC5-631)
            if destino in ("anulado", "obs"):
                j.nota = "; ".join(x for x in (j.nota, m[0].strip("[] ")) if x)


def separar_notas_dos_autores(texto: str) -> tuple[str, str]:
    """O texto dos autores sem as notas da página (RC5-509): (autores, notas). A nota numerada ("[2] Match interrupted ...
    Felipeia won.", PB 1935) e a frase da página entre colchetes vão para as notas do jogo. O texto de outro jogo colado
    (BA 2009, CE 2002, MG 1957, RJ 1953) sai com tudo o que vem depois dele, que é dos jogos de baixo (os autores e as
    notas deles não ficam neste jogo: RC5-571, RC5-572); o colchete que a página deixou aberto fecha. Os autores ficam
    como estão. Fora isso, só mexe quando os colchetes estão bem formados (um nível, todos fechados): o colchete aninhado
    ("[Fulano [og] 30']") ou sem o "]" fica como veio (RC5-570: 79 gols sumiam); e, sem nota a tirar, o texto volta
    intacto."""
    t = texto.strip()
    # o rótulo do jogo ou do bloco de baixo, sozinho na linha ("[not played]", PB 1949; "[date non available]", SC 1955):
    # não é autor nem nota deste jogo (RC5-509)
    if re.fullmatch(r"(?i)\[\s*(?:not played|date non available|date unknown|unknown date)\s*\]", t):
        return "", ""
    cortou = False
    # a nota com o colchete sem fechar ("[Varzeano abandoned the championship", PE 1921): fecha (RC5-509)
    if t.startswith("[") and t.count("[") == 1 and "]" not in t and _FRASE_NOTA.search(t):
        t, cortou = t + "]", True
    if (i := _corte_outro_jogo(t)) is not None:
        t, cortou = _fechar_colchete(t[:i].rstrip()), True
    # o colchete dos autores aberto com a nota dentro ("[Mário de Castro (4), Orlando Vaz;  [This match has been started
    # ...]."): fecha antes da nota (MG 1928; RC5-577)
    if t.count("[") == t.count("]") + 1:
        t2 = re.sub(r"^\[([^\[\]]*?)\s+\[([^\[\]]*)\]\s*\.?\s*$", r"[\1] [\2]", t)
        if t2 != t:
            t, cortou = t2, True
    # (a nota com "cancelled" / "annulled" fica onde está: na nota do jogo, a regra dos anulados tiraria o jogo; D-307)
    if re.search(r"(?i)cancel|annul|anulad", t):
        return (t, "") if cortou else (texto, "")
    nivel, maior = 0, 0
    for ch in t:
        nivel += 1 if ch == "[" else -1 if ch == "]" else 0
        maior = max(maior, nivel)
        if nivel < 0:
            break
    if nivel != 0 or maior > 1:
        return (t, "") if cortou else (texto, "")
    if re.match(r"^\[(?:\*?\d+|\*+)\]", t):   # nota numerada ou com asterisco ("[2]", "[*]", "[*1]"): o texto todo é nota
        return "", re.sub(r"\s*\[(?:\*?\d+|\*+)\]\s*", " ", t).strip()
    autores, notas, tirou = [], [], cortou
    for parte in re.findall(r"\[[^\[\]]*\]|[^\[\]]+", t):
        miolo = parte.strip().strip("[]").strip()
        if not miolo:
            continue
        if re.match(r"^\*?\d+\]?$", miolo):   # o "[3]" (ou "[*1]") de uma nota numerada no meio
            tirou = True
            continue
        if _FRASE_NOTA.search(miolo):
            notas.append(miolo)
            tirou = True
            continue
        autores.append(parte.strip())
    if not tirou:
        return texto, ""
    return " ".join(autores), "; ".join(notas)


def sem_repetidos(jogos: list["Jogo"], ano: int, entre_fases: bool = False) -> list["Jogo"]:
    """O mesmo jogo lido duas vezes da página (a página do Paranaense de 1920 repete a 1ª rodada; revisão de 03/12), ou da
    RSSSF e do ogol depois de juntar as duas (os importadores chamam de novo no fim de cada edição): o mesmo confronto na
    mesma data, com o mesmo placar e os mesmos pênaltis (o mando trocado com o placar espelhado também). Dias diferentes são
    jogos diferentes (as finais do Paulista de 1980: São Paulo 1-0 Santos em 16/11 e em 19/11). Fica o 1º; o outro vai para
    TIRADOS. Da mesma fonte, o mando trocado com o placar espelhado não é o mesmo jogo: ida e volta com a mesma data (errada
    ou herdada da rodada) são dois (RC5-003 e 004: o Gre-Nal de 23/11/1980 tinha sumido); o mando trocado só vale entre a
    RSSSF e o ogol. Fase diferente, da mesma fonte: na leitura da página, dois jogos (a seletiva e o 1º turno do Carioca de
    2000, com a data errada: RC5-002; as datas_corrigidas vêm depois); no fim do importador (entre_fases), depois das datas
    corrigidas, o mesmo jogo (a página do Paraense de 2004 repete a última partida do 2º turno como "Final Match")."""
    def pens(j):
        if getattr(j, "pen_m", None) is not None:
            return (j.pen_m, j.pen_v)
        m = re.search(r"pen\w*\s*(\d+)\s*-\s*(\d+)", getattr(j, "nota", "") or "", re.I)
        return (int(m[1]), int(m[2])) if m else (None, None)

    def de_ogol(j):
        return getattr(j, "fonte", "") == "ogol"
    saida: list[Jogo] = []
    vistos: dict[tuple, list] = defaultdict(list)   # confronto -> [(do ogol, fase)]
    for j in jogos:
        if j.data and j.gm is not None:
            pm, pv = pens(j)
            chave, espelho = (j.data, j.mandante, j.visitante, j.gm, j.gv, pm, pv), (j.data, j.visitante, j.mandante, j.gv, j.gm, pv, pm)
            iguais = [(og, fase, False) for og, fase in vistos.get(chave, ())] + \
                     [(og, fase, True) for og, fase in vistos.get(espelho, ())]
            if any(og != de_ogol(j) or ((entre_fases or fase == j.fase) and not espelhado) for og, fase, espelhado in iguais):
                TIRADOS.append((ano, f"repetido: {j.data} {j.mandante} {j.gm}-{j.gv} {j.visitante}"))
                continue
            vistos[chave].append((de_ogol(j), j.fase))
        saida.append(j)
    return saida


def conferir_data(j: "Jogo", ano: int) -> None:
    """Última conferência da data de cada jogo (os conversores de cada estado erram: "[Mar 16 and 20]" virou 3003, "05/06/33"
    virou 2033; revisão de 03/12): data que não existe (29/02 de ano comum, 31/11) fica vazia; ano a mais de um ano da
    temporada, ou do ano seguinte de julho em diante, ou do anterior até junho, vira o da temporada. A data da página fica
    na nota."""
    if not j.data or ano <= 31:
        return
    try:
        dia = date.fromisoformat(j.data)
    except ValueError:
        j.nota = (j.nota + "; " if j.nota else "") + f"data da página inválida ({j.data})"
        j.data = None
        return
    # a temporada só entra no ano seguinte nos primeiros meses e no anterior nos últimos: o ano seguinte de julho em diante e
    # o anterior até junho são do ano da temporada (a página do Paranaense de 1960 lista um grupo de maio depois de
    # janeiro de 1961; BRAPR1-004)
    fora = (dia.year == ano + 1 and dia.month >= 7) or (dia.year == ano - 1 and dia.month <= 6)
    if fora or not ano - 1 <= dia.year <= ano + 1:
        certo = f"{ano:04d}{j.data[4:]}"
        try:
            date.fromisoformat(certo)
        except ValueError:
            certo = None
        j.nota = (j.nota + "; " if j.nota else "") + f"ano da data da página trocado ({j.data})"
        j.data = certo


def somar(jogos: list[Jogo]) -> dict[str, list[int]]:
    """Campanha de cada clube nos jogos, [J, V, E, D, GP, GC], com as grafias do mesmo clube juntas
    ("Moto Club" e "Moto Clube" na mesma página): a chave é o nome mais usado."""
    usos: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for j in jogos:
        for nome in (j.mandante, j.visitante):
            usos[chave(nome, estado=True)][nome] += 1
    # o mesmo clube com e sem o estado na mesma página ("Juventus-SP" no grupo, "Juventus" no mata-mata):
    # junta quando, sem o estado, só há um estado para aquele nome
    por_base: dict[str, set[str]] = defaultdict(set)
    for k in usos:
        por_base[chave(k)].add(k)
    apelido = {k: k for k in usos}
    for a in list(usos):   # "União Bandeirante" no mata-mata e "U. Bandeirante" nos grupos
        par = [b for b in usos if b != a and abreviado(chave(a, estado=True), chave(b, estado=True))]
        if len(par) == 1 and len(a) < len(par[0]) and apelido[par[0]] == par[0]:
            apelido[a] = par[0]
            for nome, n in usos[a].items():
                usos[par[0]][nome] += n
    for base, ks in por_base.items():
        com_uf = [k for k in ks if k != base]
        if base in ks and len(com_uf) == 1:
            apelido[base] = com_uf[0]
            for nome, n in usos[base].items():
                usos[com_uf[0]][nome] += n
    nome_de = {k: max(usos[apelido[k]], key=usos[apelido[k]].get) for k in apelido}
    c: dict[str, list[int]] = defaultdict(lambda: [0] * 6)
    for j in jogos:
        if j.gm is None:
            continue
        for eu, a, b in ((j.mandante, j.gm, j.gv), (j.visitante, j.gv, j.gm)):
            x = c[nome_de[chave(eu, estado=True)]]
            x[0] += 1; x[4] += a; x[5] += b
            x[1 if a > b else 2 if a == b else 3] += 1
    return c


def chave(nome: str, estado: bool = False) -> str:
    """'Atlético-GO' -> 'atletico' ('atletico go' com estado=True); 'Moto Clube' -> 'moto'
    (para casar grafias do mesmo clube na mesma página)."""
    import unicodedata
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    if not estado:
        n = re.sub(r"(?:[-/ ]+|\s*\()(?:[a-z]{2})\)?$", "", n)   # sufixo do estado ("-GO", "/GO", " GO", "(GO)")
    n = re.sub(r"[^a-z0-9]+", " ", n).strip()
    n = re.sub(r"^(?:aa|ec|sc|ac|ad|cs|ca|se|ge|fc|cr|ae|aec)\s+(?=\w{3})", "", n)   # "AA Cabofriense" -> "cabofriense"
    return re.sub(r"\s+(?:clube|club|fc|ec|sc|ac|futebol clube|esporte clube)$", "", n)


def abreviado(a: str, b: str) -> bool:
    """'u araguainense' x 'uniao araguainense', 'atl sorocaba' x 'atletico sorocaba': palavra a palavra, uma começa a outra."""
    pa, pb = a.split(), b.split()
    return len(pa) == len(pb) > 1 and pa != pb and all(x.startswith(y) or y.startswith(x) for x, y in zip(pa, pb))


def casar(nomes_tabela: list[str], nomes_jogos: set[str]) -> dict[str, str]:
    """Nome da tabela -> nome usado nos jogos, quando só um combina (igual, sem o estado, ou um começa com o outro)."""
    saida, livres = {}, set(nomes_jogos)
    for nt in nomes_tabela:
        if nt in nomes_jogos:
            saida[nt] = nt; livres.discard(nt)
    for nt in nomes_tabela:
        if nt in saida:
            continue
        k = chave(nt)
        cands = [nj for nj in livres if chave(nj) == k] or \
                [nj for nj in livres if chave(nj).startswith(k) or k.startswith(chave(nj)) or k.split()[0] == chave(nj).split()[0]] or \
                [nj for nj in livres if abreviado(k, chave(nj))] or                 [nj for nj in livres if difflib.SequenceMatcher(None, k, chave(nj)).ratio() >= 0.85]
        if len(cands) > 1:   # duas grafias nos jogos ("Vitória do Mar" e "Vitoria do Mar"): vale a igual, fora a maiúscula
            cands = [nj for nj in cands if nj.casefold() == nt.casefold()] or cands   # ("Vitória Do Mar", MA 1986; RC5-588)
        if len(cands) == 1:
            saida[nt] = cands[0]; livres.discard(cands[0])
    return saida


def conferir(jogos: list[Jogo], tabelas: list[Tabela]) -> list[str]:
    """Compara cada tabela publicada com os jogos lidos do mesmo grupo (ou da fase, se a tabela não tem grupo)."""
    erros = []
    for tb in tabelas:
        if not tb.linhas:
            continue
        bloco = [j for j in jogos if j.fase == tb.fase and (j.grupo == tb.grupo or not tb.grupo)]
        # tabela parcial (no meio da página) soma só os jogos de antes dela; a final pode vir antes dos jogos
        # ... e a classificação final geral soma a edição inteira
        candidatas = [somar([j for j in bloco if j.linha < tb.linha]), somar(bloco), somar(jogos)]
        melhor = None
        for soma in candidatas:
            e = []
            alias = casar([r["nome"] for r in tb.linhas], set(soma))
            for r in tb.linhas:
                x = soma.get(alias.get(r["nome"], r["nome"]))
                esperado = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"]]
                if x != esperado:
                    e.append(f"{tb.fase} / {tb.grupo or '-'}: {r['nome']} tabela {esperado} jogos {x}")
            if melhor is None or len(e) < len(melhor):
                melhor = e
        gp, gc = sum(r["gp"] for r in tb.linhas), sum(r["gc"] for r in tb.linhas)
        jv = (sum(r["v"] for r in tb.linhas), sum(r["d"] for r in tb.linhas))
        if melhor and (gp != gc or jv[0] != jv[1]):   # a própria tabela não fecha (gols pró x contra, vitórias x derrotas)
            melhor = [f"{x} (a tabela não fecha: GP {gp} x GC {gc}, V {jv[0]} x D {jv[1]})" for x in melhor]
        erros += melhor
    return erros


def resumo(ano: int) -> tuple[int, int, int, list[str]]:
    jogos, tabelas = ler(ano)
    erros = conferir(jogos, tabelas)
    return len(jogos), len(tabelas), sum(len(t.linhas) for t in tabelas), erros


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA, MODELO = Path(sys.argv[1]), sys.argv[2]
    anos = [int(a) for a in sys.argv[3:]] or sorted(int(re.search(r"\d{4}", p.name)[0]) for p in PASTA.glob(MODELO.replace("{ano}", "*")))
    for a in anos:
        nj, nt, nl, erros = resumo(a)
        print(f"{a}: {nj} jogos, {nt} tabelas ({nl} linhas), {len(erros)} divergências")
        if len(anos) == 1:
            for e in erros[:80]:
                print("   ", e)
