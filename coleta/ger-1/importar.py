"""Monta o pacote da 1ª divisão alemã (ger-1), 1902/03 a 2025/26, e o relatório docs/coleta/ger-1.md.

Até 1962/63 (antes da Bundesliga), a fase final do campeonato alemão entre os campeões regionais: ver antigo.py.
Daqui para baixo, a Bundesliga (1963/64 em diante).

Base dos jogos: engsoccerdata. Cada jogo é casado pelo par mandante x visitante, que é único na fase (turno e
returno), com:
  ogol           rodada oficial e conferência de placar (clubes casados pelo código do ogol, por votação); completa as
                 temporadas em que a base vem com jogos faltando ou fora da temporada (ver `reparar`); hora onde faltam
                 a da ESPN e a do football-data (PE-55; em 1986/87, 1989/90 e
                 1991/92, jogo a jogo, onde o transfermarkt dá a mesma: PE-63);
  football-data  1993/94+: conferência de placar; hora (2019/20+), árbitro e estatísticas por time;
  ESPN           2001/02+: hora, estádio, público, gols e cartões com minuto (clubes casados pelo código da ESPN);
  transfermarkt  1963/64 e 1980/81-2000/01: hora do calendário, só para conferir a do ogol onde faltam as outras (PE-55)
                 e confirmá-la jogo a jogo (PE-63);
  RSSSF          tabela final de cada temporada e lista de artilheiros (tablesd/duittops.html);
  Wikipédia      tabela final de cada temporada (ordem oficial, punições) e lista de campeões.

Regras: o placar é o da base; jogo que falta na base entra pelo ogol, com o motivo. Os gols da ESPN só entram quando
a soma bate com o placar.

Uso: python coleta/ger-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
import clubes_ger as clubes  # noqa: E402
from edicoes import CACHE, DADOS, RAIZ, TEMPORADAS, nome_oficial, rsssf_url, temporada, wiki_titulo  # noqa: E402
from fuso import hora_local, mudou_dia  # noqa: E402
from pacote import gravar  # noqa: E402
import notas_wiki  # noqa: E402
import ogol_ficha  # noqa: E402
import rsssf_gols  # noqa: E402
import transfermarkt  # noqa: E402
from wiki_tabela import _fecha, _partes, limpar, tabelas as wiki_tabelas  # noqa: E402

BERLIM = ZoneInfo("Europe/Berlin")   # hora local alemã
DIVISIONE = None   # (só na Itália: temporada com grupos)
PACOTE = DADOS / "pacote"
SO_FD = (2025,)   # temporadas que o engsoccerdata não tem: base pelo football-data
# última temporada (sem a seguinte para comparar): quem perdeu o play-off contra o 3º da 2. Bundesliga
PLAYOFF_PERDIDO = {
    2025: {"VfL Wolfsburg": "16º, perdeu o play-off para o SC Paderborn (0-0 em Wolfsburg, 1-2 em Paderborn; Wikipédia)"},
}
RELATORIO = RAIZ / "docs" / "coleta" / "ger-1.md"

# placar corrigido na base: (ano, mandante, visitante) -> (gols, gols, motivo). Chaves de clubes_ger.
CORRECOES: dict[tuple, tuple] = {}

# resultado dado no tribunal: (ano, mandante, visitante) -> (gols, gols, motivo, placar de campo). Fica `awd` (revisão DE-005:
# a base já traz o placar oficial; o de campo vem da Wikipédia de, notas da Kreuztabelle)
TRIBUNAL: dict[tuple, tuple] = {
    (1970, "Bor. Monchengladbach", "Werder Bremen"): (0, 2, "interrompido aos 88 minutos com a trave quebrada; a DFB deu o "
                                                         "2-0 ao Werder", "1-1"),
    (1976, "1. FC Kaiserslautern", "Fortuna Dusseldorf"): (0, 2, "interrompido aos 76 minutos (garrafa atirada da torcida); "
                                                                 "a DFB deu o 2-0 ao Düsseldorf", "0-1"),
    (1992, "Bayer 05 Uerdingen", "Eintracht Frankfurt"): (2, 0, "o Frankfurt escalou 4 estrangeiros; a DFB deu o 2-0 ao "
                                                                "Uerdingen", "2-5"),
    (1994, "Eintracht Frankfurt", "Bayern Munchen"): (2, 0, "o Bayern escalou 4 amadores; a DFB deu o 2-0 ao Frankfurt", "2-5"),
    (2010, "FC St. Pauli", "FC Schalke 04"): (0, 2, "interrompido aos 88 minutos (copo atirado no assistente); a DFB manteve "
                                                    "o 0-2", "0-2"),
}

# punição que nenhuma tabela publicada usada traz: (ano, clube) -> (pontos, motivo) (revisão DE-001)
PUNICOES: dict[tuple, tuple] = {
    (1971, "Arminia Bielefeld"): (-19, "perdeu todos os pontos (escândalo da Bundesliga de 1971) e foi rebaixado de ofício "
                                       "(Wikipédia de: Abzug 19; RSSSF: stripped of all points)"),
}

# observação da edição sobre rebaixamentos fora de campo (revisão DE-006) e o 3º lugar dividido (DE-013)
FORA_DE_CAMPO: dict[int, str] = {
    1964: "Hertha rebaixado por perda da licença; Karlsruhe e Schalke, 15º e 16º, ficaram com a ampliação para 18 clubes",
    1971: "Arminia Bielefeld rebaixado de ofício e sem pontos (escândalo de 1971)",
    1979: "3º lugar dividido entre Stuttgart e Kaiserslautern (41 pontos e 75-53 de gols; não havia outro critério)",
    1994: "Dynamo Dresden, 18º, também perdeu a licença",
}

# nome do artilheiro no formato da RSSSF -> nome de jogo (revisão DE-008: Liste der Torschützenkönige der Fußball-Bundesliga)
NOMES_ARTILHEIRO = {
    "AÍLTON Gonçalves da Silva": "Aílton", "Márcio AMOROSO dos Santos": "Márcio Amoroso", "Giovane Élber de Souza": "Giovane Élber",
    "Thomas CHRISTIANSEN Tarín": "Thomas Christiansen", "Luca TONI Varchetta": "Luca Toni",
    "GRAFITE Edinaldo Batista Libânio": "Grafite", "Mario GÓMEZ García": "Mario Gómez", "Harry Edward Kane": "Harry Kane",
    "Dirk Jan Klaas Huntelaar": "Klaas-Jan Huntelaar",   # RC4-016
}

# datas corrigidas (revisão DE-003): data/coleta/ger-1/correcoes/datas.csv (transfermarkt e RSSSF concordam). DE-004 (3
# jogos em que só o transfermarkt discorda): o ogol concorda com a base; fica a base (anotado em EXPLICACOES)
CORRECOES_DIR = DADOS / "correcoes"
DATAS: dict[str, list] = {}
RELEGATION: dict[int, str] = {}
# observação da linha da classificação, pelo motivo da queda ou da permanência (D-18; parecer de 26/12/2026, item 1):
# (ano, clube) -> texto. Fonte: a nota da tabela da Wikipédia (1964–65 Bundesliga).
OBS_CLASSIF: dict[tuple, str] = {
    (1964, "Hertha BSC"): "rebaixado pela federação, com a licença cassada por pagamentos irregulares a jogadores "
                          "(terminou em 14º)",
    (1964, "Karlsruher SC"): "rebaixado em campo (15º) e readmitido: a liga passou a 18 clubes depois da cassação do Hertha",
    (1964, "FC Schalke 04"): "rebaixado em campo (16º) e readmitido: a liga passou a 18 clubes depois da cassação do Hertha",
}
# trava "pontos fora de ordem" do testar_carga (ordem.py, parecer de 26/12/2026): casos legítimos. Lido com ast, sem
# executar o importador; tem de ficar um dicionário literal. Eras antigas: os que pararam na fase de grupos seguem pela
# posição no grupo; os pontos da linha somam também a eliminatória antes do grupo.
EXCECOES_ORDEM = {
    ("1954/55", "Kickers Offenbach", "Wormatia Worms"): "à frente no grupo 2 da fase final (4 pontos cada, saldo -1 x -5); "
                                                        "os 7 pontos do Wormatia somam as 2 eliminatórias",
    ("1957/58", "Pirmasens", "Colônia"): "à frente no grupo 1 da fase final (2 x 1 ponto); os 4 pontos do Colônia somam a "
                                         "eliminatória",
    ("1958/59", "Pirmasens", "Werder Bremen"): "à frente no grupo 2 da fase final (4 x 3 pontos); os 5 pontos do Werder "
                                               "somam a eliminatória",
    ("1961/62", "Tasmania Berlin", "Schalke 04"): "à frente no grupo 1 da fase final (3 pontos cada, saldo 0 x -1); os 5 "
                                                  "pontos do Schalke somam a eliminatória",
}
FICHAS = RAIZ / "data" / "cache" / "ogol-ger-1" / "fichas"

# mando trocado na base: (ano, data, mandante da base, visitante da base) -> motivo
INVERTIDOS: dict[tuple, str] = {}

# explicação de cada divergência que sobra entre fontes (vai para o relatório, antes das ocorrências da temporada)
EXPLICACOES: dict[int, list[str]] = {
    1964: ["Dortmund x Duisburg em 19/11/1964 (base e ogol); só o transfermarkt dá 14/11 (revisão DE-004). Fica a "
           "base: duas fontes contra uma"],
    1965: ["Lothar Emmerich (Dortmund) foi o artilheiro com 31 gols (RSSSF); a lista de campeões da Wikipédia traz 26, que são "
           "os gols do 2º colocado"],
    1969: ["Colônia x Werder em 18/03/1970 (base e ogol); só o transfermarkt dá 17/03 (revisão DE-004). Fica a base",
           "a tabela da RSSSF dá ao Bayern uma vitória a mais e ao Rot-Weiß Oberhausen um empate a menos (com 2 gols a menos "
           "para o Oberhausen e 2 gols sofridos a menos para o Bayern); a base, o ogol e a tabela da Wikipédia concordam com os "
           "jogos: erro da RSSSF"],
    1978: ["Colônia x Braunschweig em 09/02/1979 (base e ogol); só o transfermarkt dá 10/02 (revisão DE-004). Fica a base"],
    1979: ["a tabela da Wikipédia troca as linhas de Stuttgart e Kaiserslautern (os dois com 41 pontos e 75-53 de gols); a da "
           "RSSSF fecha com os jogos e dá a ordem"],
    1991: ["a base para em 25/04/1992 (faltam as 4 últimas rodadas da temporada de 20 clubes, depois da reunificação): os 40 "
           "jogos entram pelo ogol, e as tabelas da RSSSF e da Wikipédia fecham com o conjunto"],
    1993: ["Dynamo Dresden: 4 pontos a menos (licença); a Wikipédia desconta, a tabela da RSSSF não"],
}

COMPETICAO = {
    "slug": "ger-1", "nome": "Campeonato Alemão", "nome_curto": "Alemão", "tipo": "liga", "nivel": 1,
    "pais": "GER", "pais_nome": "Alemanha", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Alemão", "menu_painel": "Alemanha · 1ª divisão",
    "do_painel": "do Campeonato Alemão", "o_painel": "o Campeonato Alemão",
    "observacao": "Campeonato alemão desde 1902/03: até 1962/63, ligas regionais e fase final (mata-mata e/ou grupos) entre "
                  "os campeões regionais (no pacote, a fase final e o campeão oficial); desde 1963/64, a Bundesliga. Não "
                  "inclui a Alemanha Oriental (DDR-Oberliga) nem os play-offs de rebaixamento (Relegation) contra clubes "
                  "da 2. Bundesliga.",
}


def ler_csv(arq: Path) -> list[dict]:
    with arq.open(encoding="utf-8-sig", errors="replace") as f:
        return list(csv.DictReader(f))


def data_fd(s: str) -> str:
    d, m, y = s.split("/")
    y = int(y) + (2000 if len(y) == 2 and int(y) < 50 else 1900 if len(y) == 2 else 0)
    return f"{y:04d}-{int(m):02d}-{int(d):02d}"


def minuto(s: str | None) -> tuple[int | None, int | None]:
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def faixa(anos) -> str:
    a = sorted(anos)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else f"{a[0]}"


def chave(nome: str, a: int, fonte: str) -> str:
    c = clubes.esd(nome, a)
    if c is None:
        raise SystemExit(f"{temporada(a)}: nome do {fonte} sem cadastro: {nome}")
    return c


# ------------------------------------------------------------------ fontes
def carregar_base() -> dict[int, list[dict]]:
    base = defaultdict(list)
    for x in ler_csv(DADOS / "engsoccerdata" / "germany_tier1.csv"):
        a = int(x["Season"])
        base[a].append({"data": x["Date"], "m": chave(x["home"], a, "engsoccerdata"), "v": chave(x["visitor"], a, "engsoccerdata"),
                        "nm": x["home"], "gm": int(x["hgoal"]), "gv": int(x["vgoal"]), "fase": "Liga", "grupo": None,
                        "fonte": "engsoccerdata"})
    for a in SO_FD:   # temporadas que o engsoccerdata não tem: base pelo football-data
        for x in ler_csv(DADOS / "football-data" / f"D1_{str(a)[-2:]}{str(a + 1)[-2:]}.csv"):
            if not x.get("HomeTeam"):
                continue
            base[a].append({"data": data_fd(x["Date"]), "m": chave(x["HomeTeam"], a, "football-data"),
                            "v": chave(x["AwayTeam"], a, "football-data"), "nm": x["HomeTeam"], "gm": int(x["FTHG"]),
                            "gv": int(x["FTAG"]), "fase": "Liga", "grupo": None, "fonte": "football-data"})
    for (a, d, m, v), motivo in INVERTIDOS.items():
        j = next(j for j in base[a] if (j["data"], j["m"], j["v"]) == (d, m, v))
        j.update(m=v, v=m, gm=j["gv"], gv=j["gm"], invertido=motivo)
    return base


def carregar_fd() -> dict[int, dict]:
    res = {}
    for a in range(1993, 2026):
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        jogos = {}
        for x in ler_csv(DADOS / "football-data" / f"D1_{cod}.csv"):
            if not x.get("HomeTeam"):
                continue
            jogos[(chave(x["HomeTeam"], a, "football-data"), chave(x["AwayTeam"], a, "football-data"))] = x
        res[a] = jogos
    return res


class Mapa(dict):
    """Código do clube na outra fonte -> chave. `get(cod, ano)` usa o voto da temporada quando há."""
    def __init__(self, geral: dict, por_ano: dict):
        super().__init__(geral)
        self.por_ano = por_ano

    def get(self, cod, ano=None):
        return self.por_ano.get((cod, ano)) or super().get(cod)


def votar(base: dict[int, list[dict]], outra: dict[int, list[dict]], campo_m: str, campo_v: str) -> Mapa:
    """Código do clube na outra fonte -> chave, por votação: jogo de mesma data (±1 dia) e mesmo placar, quando só um
    jogo da base serve."""
    votos: dict[str, Counter] = defaultdict(Counter)
    votos_ano: dict[tuple, Counter] = defaultdict(Counter)
    for a, jogos in outra.items():
        por_dia = defaultdict(list)
        for b in base.get(a, []):
            por_dia[(b["data"], b["gm"], b["gv"])].append(b)
        for j in jogos:
            if j.get("gm") is None:
                continue
            d = date.fromisoformat(j["data"])
            cand = [b for k in (-1, 0, 1) for b in por_dia.get(((d + timedelta(days=k)).isoformat(), j["gm"], j["gv"]), [])]
            if len(cand) == 1:
                for campo, lado in ((campo_m, "m"), (campo_v, "v")):
                    votos[j[campo]][cand[0][lado]] += 1
                    votos_ano[(j[campo], a)][cand[0][lado]] += 1
    return Mapa({k: c.most_common(1)[0][0] for k, c in votos.items()},
                {k: c.most_common(1)[0][0] for k, c in votos_ano.items()})


def carregar_ogol() -> dict[int, list[dict]]:
    res = {}
    for a in TEMPORADAS:
        arq = DADOS / "ogol" / f"ger1_{a}.json"
        if arq.exists():
            res[a] = [dict(j, gm=j["gols_mandante"], gv=j["gols_visitante"]) for j in json.loads(arq.read_text(encoding="utf-8"))]
    return res


def carregar_espn() -> dict[int, list[dict]]:
    res = {}
    for a in range(2001, 2026):
        arq = DADOS / "espn" / f"ger1_{a}.json"
        if not arq.exists():
            continue
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(BERLIM).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
                              gv=int(j["gols_visitante"])))
        res[a] = jogos
    return res


def carregar_wiki() -> dict[int, list[dict]]:
    res = {}
    for a in TEMPORADAS:
        arq = DADOS / "wikipedia" / f"{wiki_titulo(a)}.wiki"
        if not arq.exists():
            continue
        txt = arq.read_text(encoding="utf-8")
        modelo = arq.with_name(f"{wiki_titulo(a)} (tabela).wiki")   # tabela num modelo à parte (temporadas recentes)
        if modelo.exists():
            txt += "\n" + modelo.read_text(encoding="utf-8")
        tabs = wiki_tabelas(txt)
        if tabs:
            res[a] = tabs
    return res


def links(cel: str) -> list[str]:
    """Nomes dos links de uma célula ("[[Inter Milan|Ambrosiana]]" -> "Ambrosiana"), na ordem."""
    return [(y or x).strip() for x, y in re.findall(r"\[\[([^|\]]+)(?:\|([^\]]*))?\]\]", cel)]


def clube_link(cel: str, a: int) -> str | None:
    """Clube de uma célula da Wikipédia: pelos links ou, sem link, pelo texto ("Ambrosiana-Inter (3)")."""
    texto = re.sub(r"<sup>.*?</sup>|<ref.*?(?:/>|</ref>)|\{\{[^{}]*\}\}", "", cel)
    texto = re.sub(r"^\s*(?:bgcolor|style)=[^|]*\|", "", texto)
    for nome in links(cel) + [re.sub(r"\s*\(\d+\)\s*$", "", limpar(texto)).strip()]:
        c = clubes.esd(nome, a)
        if c:
            return c
    return None


def tabela_campeoes() -> dict[int, list[str]]:
    """Linhas da tabela "Bundesliga (since 1963)" da "List of German football champions": temporada -> células
    (campeão, vice, 3º, artilheiro(s), gols)."""
    arq = DADOS / "wikipedia" / "List of German football champions.wiki"
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("===Bundesliga (since 1963)==="):]
    t = t[:t.index("\n==", 5)]
    res = {}
    for linha in t.split("\n|-"):
        m = re.search(r"\[\[(\d{4})[–-]\d{2,4} Bundesliga", linha)
        if m:
            res[int(m.group(1))] = [c.strip() for c in re.findall(r"^\|(?!-)(.*)$", linha, re.M)][1:]
    return res


def campeoes_wiki() -> dict[int, str | None]:
    """Campeão de cada temporada pela "List of German football champions"."""
    return {a: clube_link(cel[0], a) for a, cel in tabela_campeoes().items() if cel and clube_link(cel[0], a)}


# ------------------------------------------------------------------ RSSSF: tabela final, quando legível
LINHA_A = re.compile(r"^\s*(\d+)\s*\.?\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b(.*)$")   # J V E D GP-GC Pts
LINHA_B = re.compile(r"^\s*(\d+)\s*\.?\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\b(.*)$")         # Pts J V E D GP GC


def tabela_rsssf(a: int, clubes_ano: set, pv: int) -> list[dict] | None:
    """Primeiro bloco de linhas de tabela cujos clubes são os da temporada, em um dos dois formatos comuns da RSSSF.
    A linha só vale se J = V + E + D."""
    arq = DADOS / "rsssf" / rsssf_url(a).rsplit("/", 1)[1]
    if not arq.exists():
        return None
    t = __import__("html").unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")
    linhas = t.split("\n")
    for regex, ordem in ((LINHA_A, "jvedgp"), (LINHA_B, "pjvedgg")):
        bloco: list[dict] = []
        for l in linhas + [""]:
            m = regex.match(l)
            x = None
            if m:
                g = [int(v) for v in m.groups()[2:9]]
                if ordem == "jvedgp":
                    j, v, e, d, gp, gc, p = g
                else:
                    p, j, v, e, d, gp, gc = g
                if j == v + e + d and j > 0:
                    x = {"posicao": int(m.group(1)), "nome": re.sub(r"\s*\(\d\)\s*$", "", m.group(2)).strip(), "jogos": j,
                         "vitorias": v, "empates": e, "derrotas": d, "gols_pro": gp, "gols_contra": gc, "pontos": p}
            if x:
                bloco.append(x)
                continue
            if bloco and re.match(r"^\s*([-\s]{5,})?$", l) and len(bloco) < len(clubes_ano):
                continue   # linha de separação dentro da tabela ("-----" ou "- - - -")
            if bloco:
                for b in bloco:
                    b["clube"] = clubes.esd(b["nome"], a) or clubes.esd(re.sub(r"\s*\(.*?\)", "", b["nome"]), a)
                if len(bloco) == len(clubes_ano) and {b["clube"] for b in bloco} == clubes_ano:
                    return bloco
                bloco = []
    return None


def pontos_rsssf(a: int, clubes_ano: set) -> dict[str, int] | None:
    """Páginas antigas: sem tabela final, mas com a "Classifica" depois de cada rodada ("Juventus 54; Fiorentina 45;
    Bologna e Padova 35; ..."). Devolve os pontos da última, se ela tem todos os clubes da temporada."""
    arq = DADOS / "rsssf" / rsssf_url(a).rsplit("/", 1)[1]
    if not arq.exists():
        return None
    t = __import__("html").unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")
    fim = t.find("CLASSIFICA MARCATORI")
    blocos = re.findall(r"Classifica\s*-\s*(.*?)(?:\n\s*\n|\n\S)", t[:fim if fim > 0 else len(t)], re.S)
    if not blocos:
        return None
    res = {}
    for parte in re.sub(r"\s+", " ", blocos[-1]).split(";"):
        m = re.match(r"^\s*(.*?)\s+(-?\d+)\s*\.?\s*$", parte)
        if not m:
            return None
        for nome in re.split(r",\s*|\s+(?:e|and)\s+", m.group(1)):
            c = clubes.esd(nome.strip(), a)
            if c is None:
                return None
            res[c] = int(m.group(2))
    return res if set(res) == clubes_ano else None


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pv: int) -> dict[str, list[int]]:
    t = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])   # J V E D GP GC Pts
    for j in jogos:
        for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1; x[4] += gp; x[5] += gc
            if gp > gc:
                x[1] += 1; x[6] += pv
            elif gp == gc:
                x[2] += 1; x[6] += 1
            else:
                x[3] += 1
    return t


def ordenar(t: dict[str, list[int]], ajuste: dict[str, int], criterio: str, jogos: list[dict] | None = None, pv: int = 2) -> list[str]:
    """criterio: "media" (pontos, média de gols), "saldo" (pontos, saldo, gols pró) ou "confronto" (pontos; entre os
    empatados, pontos e saldo nos jogos entre eles; depois saldo e gols pró)."""
    def pts(c):
        return t[c][6] + ajuste.get(c, 0)

    def geral(c):
        j, v, e, d, gp, gc, p = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(t, key=lambda c: (-pts(c), *geral(c)))
    grupos = defaultdict(list)
    for c in t:
        grupos[pts(c)].append(c)
    res = []
    for p in sorted(grupos, reverse=True):
        g = grupos[p]
        if len(g) > 1 and jogos is not None:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pv)
            g.sort(key=lambda c: (-mini[c][6], -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def reparar(a: int, base: dict[int, list[dict]], ogol: list[dict], mapa_ogol: Mapa, ocorr, inicio_prox: str) -> list[dict]:
    """Temporada em que a base não fecha (pares repetidos ou faltando): o calendário do ogol diz quais jogos são da
    temporada. Para cada jogo do ogol, fica o jogo da base com o mesmo par e o mesmo placar: desta temporada ou, se a
    base o pôs na seguinte com data de antes do início dela (`inicio_prox`), da seguinte. Sem jogo na base, entra o do
    ogol."""
    pool = base.get(a, []) + [j for j in base.get(a + 1, []) if j["data"] < inicio_prox]
    usados, res, do_ogol, data_trocada = set(), [], [], []
    for o in ogol:
        m, v = mapa_ogol.get(o["mandante_id"], a), mapa_ogol.get(o["visitante_id"], a)
        cand = [j for j in pool if id(j) not in usados and (j["m"], j["v"]) == (m, v)
                and (o["gm"] is None or (j["gm"], j["gv"]) == (o["gm"], o["gv"]))]   # "DA" no ogol: sem placar
        if cand:
            j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(o["data"])).days))
            usados.add(id(j))
            if abs((date.fromisoformat(j["data"]) - date.fromisoformat(o["data"])).days) > 20:
                data_trocada.append(f"{j['m']} x {j['v']} ({j['data']} -> {o['data']})")
                j = dict(j, data=o["data"])
            res.append(j)
        elif o["gm"] is None:
            ocorr[a].append(f"jogo do ogol sem placar (DA) e sem par na base: {o['mandante']} x {o['visitante']} ({o['data']})")
        else:
            res.append({"data": o["data"], "m": m, "v": v, "nm": o["mandante"], "gm": o["gm"], "gv": o["gv"], "fase": "Liga",
                        "grupo": None, "fonte": "ogol"})
            do_ogol.append(f"{m} {o['gm']}-{o['gv']} {v} ({o['data']})")
    sobra = [j for j in base.get(a, []) if id(j) not in usados]
    ocorr[a].append(f"a base não fecha nesta temporada ({len(base.get(a, []))} jogos): montada pelo calendário do ogol "
                    f"({len(ogol)} jogos), com {len(res) - len(do_ogol)} jogos da base")
    if do_ogol:
        ocorr[a].append(f"{len(do_ogol)} jogos só no ogol, que entram com o placar do ogol: {'; '.join(do_ogol[:6])}"
                        + (" ..." if len(do_ogol) > 6 else ""))
    if data_trocada:
        ocorr[a].append(f"{len(data_trocada)} jogos com data errada na base, trocada pela do ogol: {'; '.join(data_trocada[:4])}"
                        + (" ..." if len(data_trocada) > 4 else ""))
    if sobra:
        ocorr[a].append(f"{len(sobra)} jogos da base fora do calendário do ogol, descartados: "
                        f"{'; '.join(f'{j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data']})' for j in sobra[:6])}")
    # o que foi usado da temporada seguinte sai de lá
    if a + 1 in base:
        base[a + 1] = [j for j in base[a + 1] if id(j) not in usados]
    return res


def divisione(jogos: list[dict]) -> None:
    """1945/46: marca a fase e o grupo de cada jogo. Grupo final: os 8 clubes que jogam contra clubes do outro grupo;
    os jogos entre eles a partir do primeiro desses cruzamentos são da fase final."""
    adj = defaultdict(set)
    for j in jogos:
        adj[j["m"]].add(j["v"]); adj[j["v"]].add(j["m"])
    norte = {"AC Milan", "Inter", "Juventus", "Torino FC"}   # semente: grandes do Norte
    for _ in range(3):
        norte |= {c for c in adj if len(adj[c] & norte) >= 4 and c not in {"SSC Napoli", "AS Bari", "AS Roma", "AS Livorno"}}
    finalistas = {"AC Milan", "Inter", "Juventus", "Torino FC", "SSC Napoli", "AS Bari", "AS Roma", "AS Livorno"}
    corte = min(j["data"] for j in jogos if (j["m"] in norte) != (j["v"] in norte))
    for j in jogos:
        if j["m"] in finalistas and j["v"] in finalistas and j["data"] >= corte:
            j["fase"], j["grupo"] = "Fase final", "Final"
        else:
            j["fase"], j["grupo"] = "Grupos", ("Norte" if j["m"] in norte else "Centro-Sul")


def relegation_de() -> dict[int, str]:
    """Nota da Relegation (16º da Bundesliga x 3º da 2. Bundesliga) pela seção "Relegation" da Wikipédia de de cada temporada
    (revisão DE-012, decisão D-04 a: só a nota na edição). Modelo {{TwoLegResult|...|time 1||agregado|time 2||ida|volta}},
    com o vencedor em negrito."""
    res = {}
    for a in TEMPORADAS:
        arq = DADOS / "wikipedia-de" / f"Fußball-Bundesliga {a}-{str(a + 1)[-2:] if (a + 1) % 100 else a + 1}.wiki"
        if not arq.exists():
            continue
        txt = arq.read_text(encoding="utf-8")
        m = re.search(r"^==+\s*Relegation\s*==+\s*$(.*?)(?=^==[^=])", txt, re.M | re.S)
        if not m:
            continue
        sec = m.group(1)

        def placar(s: str) -> str:
            s = re.sub(r"\s*\(.*?\)", "", limpar(s).replace("&nbsp;", " ")).replace(":", "-").strip()
            return re.sub(r"\s*n\.\s*V\.", " (prorrogação)", s)
        k = sec.find("{{TwoLegResult")
        if k >= 0:   # até 1990/91: uma linha com os dois jogos
            corpo = sec[k + 2:_fecha(sec, k) - 2]
            pos = [x for x in _partes(corpo)[1:] if not re.match(r"^\s*[\w ]+=", x)]
            if len(pos) < 7:
                continue
            t1, agg, t2, ida, volta = pos[0], pos[2], pos[3], pos[5], pos[6]
            venc = limpar(t1) if "'''" in t1 else limpar(t2)
            jogos_txt = f"{limpar(t1)} x {limpar(t2)}, {placar(ida)} e {placar(volta)} (total {placar(agg)})"
        else:   # um jogo por linha ({{OneLegResult|6=data|mandante|4=visitante|3=placar}} ou posicional) e a do total
            linhas_j, venc = [], None
            for mm in re.finditer(r"\{\{OneLegResult", sec):
                partes = _partes(sec[mm.start() + 2:_fecha(sec, mm.start()) - 2])[1:]
                nomeados = {x.split("=", 1)[0].strip(): x.split("=", 1)[1] for x in partes if re.match(r"^\s*[\w ]+=", x)}
                pos = [x for x in partes if not re.match(r"^\s*[\w ]+=", x)]
                if not pos:
                    continue
                casa = pos[0]
                fora = nomeados.get("4") or (pos[3] if len(pos) > 3 else "")
                res_ = nomeados.get("3") or (pos[2] if len(pos) > 2 else "")
                if "'''" in casa or "'''" in fora:
                    venc = limpar(casa) if "'''" in casa else limpar(fora)
                if limpar(nomeados.get("6", "")).lower().startswith("gesamt"):
                    continue
                p_ = placar(res_)
                extra = " (prorrogação)" if p_.endswith(" (prorrogação)") else ""
                linhas_j.append(f"{limpar(casa)} {p_.replace(' (prorrogação)', '')} {limpar(fora)}{extra}")
            if not linhas_j or not venc:
                continue
            jogos_txt = "; ".join(linhas_j)
        res[a] = f"Relegation (16º da Bundesliga x 3º da 2. Bundesliga): {jogos_txt}; ficou com a vaga: {venc} (Wikipédia de)"
    return res


def gols_rsssf(a: int, jogos: list[dict]) -> dict[tuple, list]:
    """Autores dos gols pela página da RSSSF da temporada (revisão DE-011): os nomes abreviados da RSSSF ("B'schweig") viram
    clubes por votação (mesma rodada e mesmo placar, quando só um jogo serve). Só os jogos em que a soma fecha."""
    arq = DADOS / "rsssf" / rsssf_url(a).rsplit("/", 1)[1]
    if not arq.exists():
        return {}
    rs = rsssf_gols.jogos(arq)
    votos = defaultdict(Counter)
    for r in rs:
        cand = [j for j in jogos if j.get("rodada") == r["rodada"] and (j["gm"], j["gv"]) == (r["gm"], r["gv"])]
        if len(cand) == 1:
            votos[r["nm"]][cand[0]["m"]] += 1
            votos[r["nv"]][cand[0]["v"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items()}
    res = {}
    for r in rs:
        m, v = mapa.get(r["nm"]), mapa.get(r["nv"])
        if m and v and r["gols"]:
            res[(m, v)] = (r["gm"], r["gv"], r["gols"])
    return res


# ---- hora (PE-57 e PE-55, decisões do Guilherme de 25/12/2026)
# PE-57: a hora de cada jogo segue uma ordem só: duas fontes que concordam valem contra uma; sem isso, a da ESPN, depois a
# do football-data, depois a do ogol.
# PE-55: a hora do ogol (no horário de Brasília, convertida) só entra num jogo sem a hora da ESPN e do football-data nas
# temporadas em que ela bate com outra fonte de hora local em 95% ou mais dos jogos conferidos, com 20 jogos conferidos no
# mínimo. A outra fonte é a hora da ESPN ou do football-data dos outros jogos e, sem elas, a do calendário do transfermarkt
# (Europe/Berlin; data/coleta/ger-1/transfermarkt/horas_<ano>.json, `baixar.py tm_horas`). A hora desconhecida (00:00,
# ou a que cai noutro dia ou fora das 08:00-22:59 locais) não conta e não entra. Num jogo em que o transfermarkt dá outra
# hora, o jogo fica sem hora, com o aviso no relatório.
# PE-63 (decisão do Guilherme de 26/12/2026): nas temporadas abaixo dos 95% listadas em PE63_TEMPORADAS, o jogo sem a hora
# da ESPN e do football-data ganha a do ogol, jogo a jogo, só quando o transfermarkt dá exatamente a mesma hora local (PE-T2:
# duas fontes que concordam valem). Nunca a hora desconhecida do ogol (19:00-22:00 de Brasília ou 00:00 cru, ou a que muda
# o dia) nem hora local antes das 08:00.
PE55_MINIMO, PE55_ACORDO = 20, 0.95
PE63_TEMPORADAS = {"1986/87", "1989/90", "1991/92"}
PE55: list[tuple] = []   # (temporada, sem hora com a do ogol, conferidos, iguais, fonte, aprovada, ganharam, recusados,
#                           ganharam pela PE-63 ou None fora dela)


def hora_real(data: str | None, hora: str | None, fonte: str) -> str | None:
    """A hora da fonte na hora local da liga, quando é a de um jogo do dia; None no 00:00 (hora desconhecida), quando cai
    noutro dia ou fora das 08:00-22:59."""
    if not data or not hora or hora[:5] == "00:00":
        return None
    loc = hora_local(data, hora, fonte, "ger-1")
    if not loc or mudou_dia(data, hora, fonte, "ger-1") or not "08:00" <= loc <= "22:59":
        return None
    return loc


def ogol_desconhecida(j: dict) -> bool:
    """A hora crua do ogol é a desconhecida (00:00, ou 19:00-22:00 de Brasília, a meia-noite da Europa)? (PE-63)"""
    h = ((j.get("ogol") or {}).get("hora") or "")[:5]
    return h == "00:00" or "19:00" <= h <= "22:00"


def carregar_tm_horas() -> dict[int, list[dict]]:
    """Calendário do transfermarkt com a hora de cada jogo (só as temporadas baixadas para a PE-55)."""
    return {int(arq.stem.split("_")[1]): json.loads(arq.read_text(encoding="utf-8"))
            for arq in sorted((DADOS / "transfermarkt").glob("horas_*.json"))}


def pct(k: int, n: int) -> str:
    return f"{100 * k / n:.1f}%".replace(".", ",") if n else "—"


def horas_temporada(T: str, jogos: list[dict], fontes: dict[int, tuple], tm_cal: list[dict] | None,
                    ocorr_a: list) -> dict[int, str | None]:
    """A hora de cada jogo da temporada (id(j) -> hora local ou None), pela PE-57 e pela PE-55. fontes[id(j)] = (ESPN,
    football-data, ogol), cada uma na hora local ou None."""
    tm = {}
    if tm_cal:
        por_id = {x["id"]: x for x in tm_cal}
        for j in jogos:
            tid = transfermarkt.achar(tm_cal, j["data"], j["gm"], j["gv"], j["m"], j["v"]) if j["data"] else None
            if tid and por_id[tid]["data"] == j["data"]:
                tm[id(j)] = hora_real(j["data"], por_id[tid]["hora"], "transfermarkt")
    n = iguais = 0
    fontes_conf = set()
    for j in jogos:
        es, fd, og = fontes[id(j)]
        outra = es or fd or tm.get(id(j))
        if og and outra:
            n += 1
            iguais += og == outra
            fontes_conf.add("ESPN/football-data" if es or fd else "transfermarkt")
    aprovada = n >= PE55_MINIMO and iguais >= PE55_ACORDO * n
    res, cand, ganharam, recusados = {}, 0, 0, []
    pe63 = T in PE63_TEMPORADAS and not aprovada
    pe63_ganharam, pe63_outra, pe63_sem_tm, pe63_desc = 0, 0, 0, 0
    for j in jogos:
        es, fd, og = fontes[id(j)]
        votos = [h for h in (es, fd, og) if h]
        hora = next((h for h in votos if votos.count(h) >= 2), None) or es or fd
        if es and fd and es != fd:
            ocorr_a.append(f"hora diferente na ESPN ({es}) e no football-data ({fd}): {j['m']} x {j['v']} ({j['data']}); "
                           f"fica {hora}" + (" (o ogol dá a mesma)" if og == hora else " (a da ESPN, PE-57)"))
        if hora is None and og:
            cand += 1
            if aprovada and tm.get(id(j)) in (None, og):
                hora = og
                ganharam += 1
            elif aprovada:
                recusados.append(f"{j['m']} x {j['v']} ({j['data']}: ogol {og}, transfermarkt {tm[id(j)]})")
            elif pe63:
                if tm.get(id(j)) is None:
                    pe63_sem_tm += 1
                elif tm[id(j)] != og:
                    pe63_outra += 1
                elif ogol_desconhecida(j):
                    pe63_desc += 1
                else:
                    hora = og
                    pe63_ganharam += 1
        res[id(j)] = hora
    if cand:
        fonte = " e ".join(sorted(fontes_conf)) or "—"
        PE55.append((T, cand, n, iguais, fonte, aprovada, ganharam, len(recusados), pe63_ganharam if pe63 else None))
        txt = (f"hora do ogol onde faltam a da ESPN e a do football-data (PE-55): {cand} jogo{'s' if cand > 1 else ''}; ")
        if not n:
            txt += "não há outra fonte de hora local para conferir o ogol nesta temporada: fica sem hora"
        else:
            txt += f"o ogol bate com a outra fonte ({fonte}) em {iguais} de {n} jogos conferidos ({pct(iguais, n)}): "
            if aprovada:
                txt += f"entra a hora do ogol em {ganharam}"
                if recusados:
                    txt += (f"; {len(recusados)} fica{'m' if len(recusados) > 1 else ''} sem hora, porque o transfermarkt dá "
                            "outra: " + "; ".join(recusados[:8]) + ("..." if len(recusados) > 8 else ""))
            elif pe63:
                txt += (f"abaixo dos 95%; pela PE-63 entra a hora do ogol só nos jogos em que o transfermarkt dá a "
                        f"mesma: {pe63_ganharam}; ficam sem hora {cand - pe63_ganharam} ({pe63_outra} com outra hora no "
                        f"transfermarkt, {pe63_sem_tm} sem a hora do transfermarkt"
                        + (f", {pe63_desc} com a hora desconhecida do ogol" if pe63_desc else "") + ")")
            else:
                txt += "fica sem hora (precisa de 95% ou mais em 20 jogos conferidos ou mais)"
        ocorr_a.append(txt)
    return res


def secao_pe55() -> list[str]:
    """A tabela da PE-55 no relatório."""
    if not PE55:
        return []
    out = ["## Hora do ogol onde faltava (PE-55)", "",
           "Decisão do Guilherme (25/12/2026): a hora do ogol (no horário de Brasília, convertida para a hora local) entra "
           "nos jogos sem a hora da ESPN e do football-data só nas temporadas em que ela bate com outra fonte de hora local "
           "em 95% ou mais dos jogos conferidos, com 20 jogos conferidos no mínimo. A outra fonte é a hora da ESPN ou do "
           "football-data dos outros jogos da temporada e, sem elas, a do calendário do transfermarkt (no horário da Europa "
           "Central, convertida). A hora desconhecida (00:00, ou a que cai noutro dia ou fora das 08:00-22:59) não conta e "
           "não entra. Num jogo em que o transfermarkt dá outra hora, o jogo fica sem hora.", "",
           "PE-63 (decisão do Guilherme de 26/12/2026): nas temporadas abaixo dos 95% em que o ogol e o transfermarkt "
           "concordam na maior parte dos jogos (" + ", ".join(sorted(PE63_TEMPORADAS)) + "), o jogo sem hora ganha a do "
           "ogol, jogo a jogo, só quando o transfermarkt dá exatamente a mesma hora local (duas fontes que concordam, "
           "PE-T2); nunca a hora desconhecida do ogol nem hora local antes das 08:00. Coluna \"Ganharam pela PE-63\".", "",
           "| Temporada | Jogos sem hora com a do ogol | Conferidos | Iguais | Acordo | Conferido com | Ganharam a hora | "
           "Sem hora (o transfermarkt dá outra) | Ganharam pela PE-63 |",
           "|---|---|---|---|---|---|---|---|---|"]
    for T, cand, n, iguais, fonte, aprovada, ganharam, rec, p63 in PE55:
        out.append(f"| {T} | {cand} | {n} | {iguais} | {pct(iguais, n)} | {fonte} | {ganharam} | {rec if aprovada else '—'} "
                   f"| {'—' if p63 is None else p63} |")
    g55, g63 = sum(x[6] for x in PE55), sum(x[8] or 0 for x in PE55)
    out += ["", f"Total: {g55 + g63} jogos ganharam a hora do ogol ({g55} pela PE-55 e {g63} pela PE-63); "
                f"{sum(x[1] for x in PE55) - g55 - g63} ficaram sem hora.", ""]
    return out



def fontes_hora(j: dict, ocorr_a: list) -> tuple:
    """(ESPN, football-data, ogol): a hora local de Berlim que cada fonte dá ao jogo, ou None (PE-T1). O football-data vem
    no horário do Reino Unido; a ESPN, em UTC, só vale quando a data local é a do jogo; o ogol, no horário de Brasília, só
    com a mesma data e uma hora de jogo (hora_real)."""
    o, e, x = j.get("ogol"), j.get("espn"), j.get("fd")
    fd_h = None
    if x and x.get("Time"):
        fd_h = hora_local(data_fd(x["Date"]), x["Time"], "football-data", "ger-1")
        if mudou_dia(data_fd(x["Date"]), x["Time"], "football-data", "ger-1"):
            ocorr_a.append(f"hora do football-data que passa da meia-noite em Berlim: {j['m']} x {j['v']} "
                           f"({j['data']} {fd_h})")
    es_h = hora_local(e["data_hora"][:10], e["data_hora"][11:16], "espn", "ger-1") if e and e["data"] == j["data"] else None
    og_h = hora_real(o["data"], o.get("hora"), "ogol") if o and o.get("data") == j["data"] else None
    return es_h, fd_h, og_h


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    base = carregar_base()
    fd = carregar_fd()
    ogol = carregar_ogol()
    espn = carregar_espn()
    tm_horas = carregar_tm_horas()
    wiki = carregar_wiki()
    camp_wiki = campeoes_wiki()
    global DATAS, RELEGATION
    DATAS = defaultdict(list)
    for x in ler_csv(CORRECOES_DIR / "datas.csv"):
        DATAS[x["temporada"]].append(x)
    RELEGATION = relegation_de()
    pendentes = set()   # jogos com gols e sem autor: a ficha do ogol entra na próxima importação (baixar.py fichas)
    tm_pendentes: list[dict] = []   # e, sem ela, a ficha do transfermarkt (baixar.py tm; DE-010)
    mapa_ogol = votar(base, ogol, "mandante_id", "visitante_id")
    mapa_espn = votar(base, espn, "mandante_id", "visitante_id")

    nomes = defaultdict(lambda: defaultdict(set))   # chave -> "fonte:nome" -> anos
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel = []
    criterios = {}

    for a in TEMPORADAS:
        T = temporada(a)
        ocorr[a].extend(EXPLICACOES.get(a, []))
        jogos = base[a]
        if a == DIVISIONE:
            divisione(jogos)
        pares = Counter((j["fase"], j["m"], j["v"]) for j in jogos)
        clubes_ano = sorted({j["m"] for j in jogos} | {j["v"] for j in jogos})
        n = len(clubes_ano)
        if a != DIVISIONE and (any(k > 1 for k in pares.values()) or len(jogos) != n * (n - 1)):
            inicio_prox = min((o["data"] for o in ogol.get(a + 1, [])), default="9999")
            jogos = base[a] = reparar(a, base, ogol.get(a, []), mapa_ogol, ocorr, inicio_prox)
            clubes_ano = sorted({j["m"] for j in jogos} | {j["v"] for j in jogos})
            n = len(clubes_ano)
        pares = Counter((j["fase"], j["m"], j["v"]) for j in jogos)
        assert all(k == 1 for k in pares.values()), (a, [p for p, k in pares.items() if k > 1])
        if a != DIVISIONE:
            assert len(jogos) == n * (n - 1), (a, len(jogos), n)
        por_par = {(j["fase"], j["m"], j["v"]): j for j in jogos}
        for j in jogos:
            nomes[j["m"] if not j.get("invertido") else j["v"]][f"{j['fonte']}:{j['nm']}"].add(a)
            if j.get("invertido"):
                ocorr[a].append(f"mando corrigido: {j['m']} {j['gm']}-{j['gv']} {j['v']} ({j['data']}); a base e o ogol trazem o "
                                f"mando trocado — {j['invertido']}")
            if (a, j["m"], j["v"]) in CORRECOES:
                gm, gv, motivo = CORRECOES[(a, j["m"], j["v"])]
                ocorr[a].append(f"placar corrigido: {j['m']} x {j['v']} de {j['gm']}-{j['gv']} para {gm}-{gv} — {motivo}")
                j["gm"], j["gv"] = gm, gv
            if (a, j["m"], j["v"]) in TRIBUNAL:
                gm, gv, motivo, campo = TRIBUNAL[(a, j["m"], j["v"])]
                ocorr[a].append(f"resultado do tribunal: {j['m']} x {j['v']} fica {gm}-{gv} (em campo, {campo}) — {motivo}")
                j.update(gm=gm, gv=gv, especial="awd", campo=campo)
        chave_j = {(clubes.exibicao(j["m"]), clubes.exibicao(j["v"]), j["data"]): j for j in jogos}
        n_datas = 0
        for x in DATAS.get(T, []):
            j = chave_j.get((x["mandante"], x["visitante"], x["data_errada"]))
            if j is None:
                raise SystemExit(f"{T}: jogo da correção de data não encontrado: {x}")
            j["data"], j["data_errada"] = x["data_certa"], x["data_errada"]
            n_datas += 1
        if n_datas:
            ocorr[a].append(f"{n_datas} datas corrigidas: o transfermarkt e a RSSSF concordam contra a base (lista em "
                            f"data/coleta/ger-1/correcoes/datas.csv)")
        pv = 2 if a <= 1994 else 3

        # ---- ogol: rodada e conferência
        og_ok = 0
        for o in ogol.get(a, []):
            m, v = mapa_ogol.get(o["mandante_id"], a), mapa_ogol.get(o["visitante_id"], a)
            if m and v:
                nomes[m][f"ogol:{o['mandante']}"].add(a)
                nomes[v][f"ogol:{o['visitante']}"].add(a)
            # o mesmo par pode ter mais de um candidato (1945/46: grupo e fase final; mando corrigido em INVERTIDOS, em
            # que o ogol traz o par trocado): fica o de data mais próxima
            cands = [j for (f, jm, jv), j in por_par.items() if "ogol" not in j and
                     ((jm, jv) == (m, v) or ((jm, jv) == (v, m) and j.get("invertido")))]
            cands.sort(key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(o["data"])).days))
            b = cands[0] if cands else None
            if b is None:
                ocorr[a].append(f"jogo do ogol sem par na base: {o['mandante']} {o['resultado']} {o['visitante']} ({o['data']}, "
                                f"{o['fase']})")
                continue
            b["ogol"] = o
            og_ok += 1
            placar_o = (o["gm"], o["gv"]) if (b["m"], b["v"]) == (m, v) else (o["gv"], o["gm"])   # mando trocado (INVERTIDOS)
            if o["gm"] is not None and placar_o != (b["gm"], b["gv"]):
                ocorr[a].append(f"placar diferente no ogol — {b['m']} x {b['v']} ({b['data']}): base {b['gm']}-{b['gv']}, "
                                f"ogol {o['gm']}-{o['gv']}")
        for j in jogos:
            j["rodada"] = (j.get("ogol") or {}).get("rodada")
        # jogo sem rodada no ogol (1966/67: os do Meidericher SV no 1º turno vêm marcados "C"): fica a rodada dos outros
        # jogos do mesmo dia, se é uma só e os dois clubes ainda não jogaram nela
        por_dia = defaultdict(Counter)
        ocupados = defaultdict(set)
        for j in jogos:
            if j["rodada"]:
                por_dia[j["data"]][j["rodada"]] += 1
                ocupados[j["rodada"]] |= {j["m"], j["v"]}
        inferidas = 0
        for j in jogos:
            if not j["rodada"] and len(por_dia[j["data"]]) == 1:
                r = next(iter(por_dia[j["data"]]))
                if not {j["m"], j["v"]} & ocupados[r]:
                    j["rodada"] = r
                    ocupados[r] |= {j["m"], j["v"]}
                    inferidas += 1
        if inferidas:
            ocorr[a].append(f"{inferidas} jogos sem rodada no ogol ficam com a rodada dos outros jogos do mesmo dia")
        sem_rodada = [j for j in jogos if not j["rodada"]]
        if sem_rodada:
            ocorr[a].append(f"{len(sem_rodada)} jogos sem rodada do ogol (ex.: {sem_rodada[0]['m']} x {sem_rodada[0]['v']})")
        datas_dif = [j for j in jogos if j.get("ogol") and j["ogol"]["data"] != j["data"]]
        if datas_dif:
            x = datas_dif[0]
            ocorr[a].append(f"data diferente no ogol em {len(datas_dif)} jogos (ex.: {x['m']} x {x['v']}: base {x['data']}, "
                            f"ogol {x['ogol']['data']}); fica a da base")

        # ---- football-data
        if a in fd:
            for (m, v), x in fd[a].items():
                nomes[m][f"football-data:{x['HomeTeam']}"].add(a)
                b = por_par.get(("Liga", m, v))
                if b is None:
                    ocorr[a].append(f"jogo do football-data sem par na base: {m} x {v}")
                    continue
                b["fd"] = x
                if (int(x["FTHG"]), int(x["FTAG"])) != (b["gm"], b["gv"]):
                    ocorr[a].append(f"placar diferente no football-data — {m} x {v}: base {b['gm']}-{b['gv']}, "
                                    f"football-data {x['FTHG']}-{x['FTAG']}")
            if len(fd[a]) != len(jogos):
                ocorr[a].append(f"football-data com {len(fd[a])} jogos (base {len(jogos)})")

        # ---- ESPN (entre eventos do mesmo par fica o de placar igual ao da base e com os gols fechando)
        es_ok = 0
        cand = defaultdict(list)
        for e in espn.get(a, []):
            m, v = mapa_espn.get(e["mandante_id"], a), mapa_espn.get(e["visitante_id"], a)
            if ("Liga", m, v) not in por_par:
                ocorr[a].append(f"jogo da ESPN sem par na base: {e['mandante']} {e['gm']}-{e['gv']} {e['visitante']} ({e['data']})")
                continue
            cand[(m, v)].append(e)
        descartados = 0
        for (m, v), es in cand.items():
            b = por_par[("Liga", m, v)]
            iguais = [e for e in es if (e["gm"], e["gv"]) == (b["gm"], b["gv"])]

            def fecha(e):
                g = [l for l in e["lances"] if l["gol"]]
                return all(l["lado"] in ("home", "away") for l in g) and \
                    (sum(l["lado"] == "home" for l in g), sum(l["lado"] == "away" for l in g)) == (b["gm"], b["gv"])
            e = sorted(iguais or es, key=lambda e: (not fecha(e), int(e["id"])))[0]
            descartados += len(es) - 1
            nomes[m][f"espn:{e['mandante']}"].add(a)
            b["espn"] = e
            es_ok += 1
            if not iguais:
                ocorr[a].append(f"placar diferente na ESPN — {m} x {v} ({b['data']}): base {b['gm']}-{b['gv']}, ESPN {e['gm']}-{e['gv']}")
        if descartados:
            ocorr[a].append(f"{descartados} eventos repetidos da ESPN descartados (fica o evento com o placar da base)")
        if a in espn and es_ok != len(jogos):
            falta = [j for j in jogos if "espn" not in j]
            ocorr[a].append(f"ESPN com {es_ok} de {len(jogos)} jogos (ex. sem ESPN: {falta[0]['m']} x {falta[0]['v']}, {falta[0]['data']})")

        # ---- tabelas publicadas e conferência
        if a == DIVISIONE:
            ref = calcular([j for j in jogos if j["fase"] == "Fase final"], pv)
            tab_jogos = [j for j in jogos if j["fase"] == "Fase final"]
        else:
            ref = calcular(jogos, pv)
            tab_jogos = jogos
        clubes_tab = sorted(ref)
        ajuste: dict[str, int] = {}

        def sobrepoe(tb):
            return len({clubes.esd(x["nome"], a) for x in tb["times"]} & set(clubes_tab))
        w = max(wiki.get(a, []), key=lambda tb: (sobrepoe(tb) - abs(len(tb["times"]) - len(clubes_tab)),), default=None)
        if w and sobrepoe(w) < len(clubes_tab) // 2:
            w = None
        if w:
            for x in w["times"]:
                c = clubes.esd(x["nome"], a)
                if c is None:
                    raise SystemExit(f"{T}: nome da Wikipédia sem cadastro: {x['nome']}")
                x["clube"] = c
                if x["ajuste"]:
                    ajuste[c] = x["ajuste"]
            if w["pontos_vitoria"] != pv:
                ocorr[a].append(f"Wikipédia com {w['pontos_vitoria']} pontos por vitória (aqui {pv})")
        for (ano, c), (v_pun, motivo) in PUNICOES.items():
            if ano == a:
                ajuste[c] = v_pun
                ocorr[a].append(f"punição: {clubes.exibicao(c)} {v_pun:+d} pontos — {motivo}")
        rs = tabela_rsssf(a, set(clubes_tab), pv)
        if rs:
            for x in rs:   # punição que só a RSSSF traz
                c = ref.get(x["clube"])
                if c and [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"]] == c[:6] \
                        and x["pontos"] != c[6] and x["clube"] not in ajuste:
                    ajuste[x["clube"]] = x["pontos"] - c[6]
                    ocorr[a].append(f"punição tirada da tabela da RSSSF: {clubes.exibicao(x['clube'])} {x['pontos'] - c[6]:+d} pontos")
        conferidas, divergentes, confere = 0, 0, {}
        publicadas = []
        if rs:
            publicadas.append(("RSSSF", rsssf_url(a), rs))
        if w:
            publicadas.append(("Wikipédia", f"https://en.wikipedia.org/wiki/{wiki_titulo(a).replace(' ', '_')}",
                               [dict(x, jogos=sum(x[k] or 0 for k in ("vitorias", "empates", "derrotas")),
                                     pontos=pv * (x["vitorias"] or 0) + (x["empates"] or 0) + x["ajuste"]) for x in w["times"]]))
        pts_rs = pontos_rsssf(a, set(clubes_tab)) if not rs and a != DIVISIONE else None
        if pts_rs:   # só os pontos (última "Classifica" da RSSSF)
            dif = [f"{c} RSSSF {p} jogos {ref[c][6] + ajuste.get(c, 0)}" for c, p in sorted(pts_rs.items())
                   if p != ref[c][6] + ajuste.get(c, 0)]
            if len(dif) > len(pts_rs) // 3:   # a última "Classifica" da página não é a da rodada final
                ocorr[a].append(f"a última classificação da página da RSSSF não é a final ({len(dif)} clubes com outros pontos): "
                                f"não serve para conferir")
                pts_rs, dif = None, []
        if pts_rs:
            confere["RSSSF (pontos)"] = not dif
            if dif:
                divergentes += 1
                ocorr[a].append(f"pontos da última classificação da RSSSF x jogos — {'; '.join(dif)}")
            else:
                conferidas += 1
        if not publicadas and not pts_rs:
            ocorr[a].append("sem tabela publicada legível (RSSSF e Wikipédia)")
        for fonte, url, linhas in publicadas:
            erro = []
            if sorted(x["clube"] for x in linhas) != clubes_tab:
                erro.append(f"clubes diferentes: {sorted(set(x['clube'] for x in linhas) ^ set(clubes_tab))}")
            for x in linhas:
                c = ref.get(x["clube"])
                if c is None:
                    continue
                pub = [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]
                meu = c[:6] + [c[6] + ajuste.get(x["clube"], 0)]
                if pub != meu:
                    erro.append(f"{x['clube']} tabela {pub} jogos {meu}")
                tab["tabelas_publicadas"].append({
                    "temporada": T, "fase": "Fase final" if a == DIVISIONE else "Liga", "grupo": None, "posicao": x["posicao"],
                    "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]), "jogos": x["jogos"], "vitorias": x["vitorias"],
                    "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"], "gols_contra": x["gols_contra"],
                    "pontos": x["pontos"], "fonte": url})
            confere[fonte] = not erro
            if erro:
                divergentes += 1
                for e in erro:
                    ocorr[a].append(f"tabela publicada x jogos ({fonte}) — {e}")
            else:
                conferidas += 1

        # ordem oficial: Wikipédia; se ela não fecha e a RSSSF fecha, a da RSSSF; sem nenhuma, calculada
        if w and (confere.get("Wikipédia") or not confere.get("RSSSF")):
            ordem = [x["clube"] for x in w["times"]]
            fonte_ordem = "Wikipédia (ordem oficial)"
        elif rs:
            ordem = [x["clube"] for x in rs]
            fonte_ordem = "RSSSF (ordem oficial)"
            if w:
                ocorr[a].append("a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF")
        else:
            ordem = ordenar(ref, ajuste, "saldo", tab_jogos, pv)
            fonte_ordem = "calculada"
        if rs and w and fonte_ordem.startswith("Wikipédia") and [x["clube"] for x in rs] != ordem:
            dif = [(r["clube"], c) for r, c in zip(rs, ordem) if r["clube"] != c]
            ocorr[a].append(f"ordem diferente entre RSSSF e Wikipédia em {len(dif)} posições (ex.: RSSSF {dif[0][0]}, Wikipédia "
                            f"{dif[0][1]}); fica a da Wikipédia")
        # critério do regulamento (revisão DE-002): até 1968/69 pontos e quociente de gols; desde 1969/70 pontos, saldo e
        # gols marcados (o confronto direto só depois, como em 1999/00)
        criterio = "media" if a <= 1968 else "saldo"
        calc_ordem = ordenar(ref, ajuste, criterio, tab_jogos, pv)
        ok = calc_ordem == ordem
        if not ok:
            dif = [c for c, d in zip(ordem, calc_ordem) if c != d]
            ocorr[a].append(f"o critério do regulamento ({criterio}) não reproduz a ordem oficial em {len(dif)} posições "
                            f"(ex.: {dif[:2]}): desempate final pelo confronto direto")
        criterios[a] = (criterio, bool(ok))

        # 1945/46: a classificação final é a do grupo final; os outros clubes seguem pela campanha nos grupos
        if a == DIVISIONE:
            grupos_calc = calcular([j for j in jogos if j["fase"] == "Grupos"], pv)
            resto = ordenar({c: grupos_calc[c] for c in grupos_calc if c not in ordem}, {}, "saldo")
            ordem_final = ordem + resto
            calc_final = calcular(jogos, pv)
        else:
            ordem_final, calc_final = ordem, ref

        # rebaixados: quem não está na 1ª divisão no ano seguinte (última temporada: marca da Wikipédia)
        prox = next((b for b in TEMPORADAS if b > a), None)
        if prox is not None:
            prox_clubes = {j["m"] for j in base[prox]} | {j["v"] for j in base[prox]}
            rebaixados = {c for c in clubes_ano if c not in prox_clubes}
        else:
            textos = {k[5:]: limpar(v) for k, v in w["params"].items() if k.startswith("text_")}
            rebaixados = {x["clube"] for x in w["times"] if "relegat" in textos.get(x["resultado"], "").lower()
                          and "play-off" not in textos.get(x["resultado"], "").lower()}
            for c, motivo in PLAYOFF_PERDIDO.get(a, {}).items():
                rebaixados.add(c)
                ocorr[a].append(f"{c} rebaixado: {motivo}")
        campeao, vice = ordem_final[0], ordem_final[1]
        sem_titulo = a in camp_wiki and camp_wiki[a] is None
        if sem_titulo:
            ocorr[a].append(f"título não atribuído (lista de campeões da Wikipédia); {clubes.exibicao(campeao)} terminou em 1º")
        elif camp_wiki.get(a) and camp_wiki[a] != campeao:
            ocorr[a].append(f"campeão diferente na lista de campeões da Wikipédia: {camp_wiki[a]} (tabela: {campeao})")
        for pos, c in enumerate(ordem_final, 1):
            j_, v_, e_, d_, gp, gc, p = calc_final[c]
            tab["classificacao_final"].append({
                "temporada": T, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + ajuste.get(c, 0), "ajuste_pontos": ajuste.get(c, 0),
                "situacao": "campeao" if pos == 1 and not sem_titulo else "rebaixado" if c in rebaixados else None,
                "fonte": fonte_ordem if c in ordem else "calculada (campanha nos grupos)",
                "observacao": OBS_CLASSIF.get((a, c)) or
                ((w and next((notas_wiki.traduzir(x["hth"] or x["nota"]) for x in w["times"] if x["clube"] == c), None)) or None)
                if c in ordem else "não foi ao grupo final"})

        # ---- partidas, gols, cartões, estatísticas
        rs_gols = gols_rsssf(a, jogos) if a <= 1998 else {}
        jogos.sort(key=lambda j: (j["data"], j["rodada"] or 0, j["m"]))
        # hora local de Berlim (PE-T1), na ordem da PE-57, e a do ogol onde falta (PE-55)
        horas = horas_temporada(T, jogos, {id(j): fontes_hora(j, ocorr[a]) for j in jogos}, tm_horas.get(a), ocorr[a])
        gols_ano = autor_ano = 0
        for i, j in enumerate(jogos, 1):
            pid = f"{a}-{i:04d}"
            o, e, x = j.get("ogol"), j.get("espn"), j.get("fd")
            hora = horas[id(j)]
            ids = [f"ogol:{o['id']}"] if o else []
            if e:
                ids.append(f"espn:{e['id']}")
            fontes = [j["fonte"]] + (["ogol"] if o and j["fonte"] != "ogol" else []) + (["football-data"] if x else []) \
                + (["ESPN"] if e else [])
            tab["partidas"].append({
                "id": pid, "temporada": T, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": "awd" if j.get("especial") or (o and o["resultado"] == "DA") else None,
                "estadio": (e or {}).get("estadio"), "cidade": (e or {}).get("cidade"),
                "publico": (e or {}).get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids),
                "gols_texto": None,
                "observacao": f"resultado dado no tribunal; em campo, {j['campo']}" if j.get("campo") else
                "resultado decidido pela federação (no ogol: \"DA\", decisão administrativa)"
                if o and o["resultado"] == "DA" else
                "mando corrigido (a base e o ogol trazem o mando trocado)" if j.get("invertido") else None,
                "arbitro": (x or {}).get("Referee") or None})
            gols_ano += j["gm"] + j["gv"]
            com_autor = False
            if e and e["lances"]:
                gl = [l for l in e["lances"] if l["gol"]]
                lado = {"home": j["m"], "away": j["v"]}
                if all(l["lado"] in lado for l in gl) and \
                        (sum(l["lado"] == "home" for l in gl), sum(l["lado"] == "away" for l in gl)) == (j["gm"], j["gv"]):
                    com_autor = bool(gl)
                    for l in gl:
                        mi, ac = minuto(l["minuto"])
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(lado[l["lado"]]),
                                            "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                            "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else
                                            "falta" if "free-kick" in (l["tipo"] or "").lower() else "normal", "fonte": "ESPN"})
                    autor_ano += len(gl)
                elif gl:
                    ocorr[a].append(f"gols da ESPN não batem com o placar — {j['m']} {j['gm']}-{j['gv']} {j['v']}: "
                                    f"ESPN {sum(l['lado'] == 'home' for l in gl)}-{sum(l['lado'] == 'away' for l in gl)}"
                                    f"{' e gol sem clube' if not all(l['lado'] in lado for l in gl) else ''} (descartados)")
                for l in e["lances"]:
                    if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado:
                        mi, ac = minuto(l["minuto"])
                        tab["cartoes"].append({"partida_id": pid, "clube": clubes.exibicao(lado[l["lado"]]),
                                               "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                               "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
            if not com_autor and j["gm"] + j["gv"] > 0 and not j.get("especial"):
                # sem os gols da ESPN: a RSSSF (1963/64-1998/99, revisão DE-011) ou a ficha do ogol (DE-010)
                lista, fonte_g = None, None
                r_ = rs_gols.get((j["m"], j["v"]))
                if r_ and (r_[0], r_[1]) == (j["gm"], j["gv"]):
                    lista, fonte_g = [(l_, n_, mi_, None, t_) for l_, n_, mi_, t_ in r_[2]], "RSSSF"
                elif o:
                    arq_f = FICHAS / f"{o['id']}.html"
                    if arq_f.exists():
                        g_ = ogol_ficha.gols(arq_f.read_text(encoding="utf-8", errors="replace"))
                        if (sum(l_[0] == "m" for l_ in g_), sum(l_[0] == "v" for l_ in g_)) == (j["gm"], j["gv"]):
                            lista, fonte_g = g_, f"ogol (ficha {o['id']})"
                    elif a >= 1999:
                        pendentes.add(o["id"])
                if not lista and a >= 1999:   # DE-010: a ficha do transfermarkt (a do ogol vem incompleta)
                    t_ = transfermarkt.ficha(CACHE / "tm-ger-1", a, j["data"], j["gm"], j["gv"], tm_pendentes,
                                             clubes.exibicao(j["m"]), clubes.exibicao(j["v"]))
                    if t_:
                        lista, fonte_g = t_[1], f"transfermarkt (ficha {t_[0]})"
                if lista:
                    for l_, n_, mi_, ac_, t_ in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(j[l_]), "jogador": n_, "minuto": mi_,
                                            "acrescimo": ac_, "tipo": t_, "fonte": fonte_g})
                    autor_ano += len(lista)
            if x and x.get("HS"):
                def num(k):
                    v_ = x.get(k)
                    return int(float(v_)) if v_ not in (None, "") else None
                for c, s in ((j["m"], "H"), (j["v"], "A")):
                    tab["estatisticas"].append({"partida_id": pid, "clube": clubes.exibicao(c), "chutes": num(f"{s}S"),
                                                "chutes_alvo": num(f"{s}ST"), "faltas": num(f"{s}F"), "escanteios": num(f"{s}C"),
                                                "amarelos": num(f"{s}Y"), "vermelhos": num(f"{s}R"), "fonte": "football-data.co.uk"})

        # ---- classificação rodada a rodada (não em 1945/46, que teve grupos)
        if not sem_rodada and a != DIVISIONE:
            pos_reb = {p for p, c in enumerate(ordem_final, 1) if c in rebaixados}   # faixa: as posições finais de quem caiu
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pv)
                for pos, c in enumerate(ordenar(parcial, ajuste, criterio, ate, pv), 1):
                    jj, v_, e_, d_, gp, gc, p = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": T, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos, "pontos": p + ajuste.get(c, 0),
                        "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})

        fontes_ed = ["engsoccerdata", "ogol"] + (["football-data"] if a in fd else []) + (["ESPN"] if a in espn else []) \
            + (["RSSSF"] if rs else []) + (["Wikipédia"] if w else [])
        pun = "; ".join(f"{clubes.exibicao(c)} {v:+d} pontos" for c, v in ajuste.items())
        tab["edicoes"].append({"temporada": T, "ano_inicio": a, "ano_fim": a + 1, "nome_oficial": nome_oficial(a), "num_clubes": n,
                               "pontos_vitoria": pv,
                               "formato": "pontos corridos (turno e returno)" if a != DIVISIONE else
                               "grupos Norte (14) e Centro-Sul (11), em turno e returno; grupo final com os 4 primeiros de cada",
                               "campeao": None if sem_titulo else clubes.exibicao(campeao), "vice": clubes.exibicao(vice),
                               "fontes": " + ".join(fontes_ed),
                               "observacao": "; ".join(x for x in (f"punições: {pun}" if pun else "",
                                                                    "título não atribuído" if sem_titulo else "",
                                                                    FORA_DE_CAMPO.get(a, ""), RELEGATION.get(a, "")) if x) or None})
        crit_txt = {"confronto": "pontos, confronto direto, saldo de gols, gols pró", "saldo": "pontos, saldo de gols, gols pró",
                    "media": "pontos, média de gols (goal average)"}[criterio]
        if a == DIVISIONE:
            tab["fases"].append({"temporada": T, "ordem": 1, "fase": "Grupos", "tipo": "grupos", "num_grupos": 2,
                                 "formato_serie": "pontos_corridos", "criterio": "pontos"})
            tab["fases"].append({"temporada": T, "ordem": 2, "fase": "Fase final", "tipo": "grupos", "num_grupos": 1,
                                 "formato_serie": "pontos_corridos", "criterio": "pontos"})
        else:
            tab["fases"].append({"temporada": T, "ordem": 1, "fase": "Liga", "tipo": "liga", "num_grupos": None,
                                 "formato_serie": "pontos_corridos", "criterio": crit_txt})
        obs = [f"campeão {'não atribuído' if sem_titulo else clubes.exibicao(campeao)} (Wikipédia, lista de campeões: "
               f"{('não atribuído' if camp_wiki[a] is None else clubes.exibicao(camp_wiki[a])) if a in camp_wiki else '—'})"]
        if divergentes:
            obs.append("divergências explicadas no relatório")
        tab["conferencia"].append({"temporada": T, "jogos": len(jogos), "jogos_esperados": n * (n - 1) if a != DIVISIONE else 348,
                                   "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols_ano,
                                   "gols_com_autor": autor_ano, "observacao": "; ".join(obs)})
        linhas_rel.append((T, " + ".join(fontes_ed), n, len(jogos), og_ok, gols_ano, autor_ano, conferidas, divergentes,
                           "—" if sem_titulo else clubes.exibicao(campeao), pun))
        print(f"{T}: {len(jogos)} jogos, ogol {og_ok}, tabelas {conferidas} ok / {divergentes} div, gols {gols_ano} "
              f"({autor_ano} c/ autor), critério {criterio}{'' if criterios[a][1] else ' (aprox.)'}, campeão "
              f"{'—' if sem_titulo else clubes.exibicao(campeao)}", flush=True)

    # era antiga (1902/03-1962/63): fase final e campeão oficial (coleta/ger-1/antigo.py)
    import antigo
    linhas_rel = antigo.montar(tab, nomes, ocorr) + linhas_rel

    (DADOS / "fichas_pendentes.json").write_text(json.dumps(sorted(pendentes)), encoding="utf-8")
    if pendentes:
        print(f"{len(pendentes)} fichas do ogol a baixar: python coleta/ger-1/baixar.py fichas", flush=True)
    (DADOS / "tm_pendentes.json").write_text(json.dumps(tm_pendentes, ensure_ascii=False), encoding="utf-8")
    if tm_pendentes:
        print(f"{len(tm_pendentes)} fichas do transfermarkt a baixar: python coleta/ger-1/baixar.py tm", flush=True)

    # ---- clubes
    for c, (exib, cidade, pais) in sorted(clubes.CLUBES.items()):
        if c not in nomes:
            continue
        nf = "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))
        tab["clubes"].append({"clube": exib, "regiao": None, "cidade": cidade, "pais": pais, "nomes_fonte": nf})
    tab["paises"] = []
    tab["artilheiros"] = artilheiros(ocorr)
    for t in ("gols", "cartoes"):
        for l in tab[t]:
            l["jogador"] = NOMES_TM.get(l["jogador"], l["jogador"])
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, mapa_ogol, mapa_espn, criterios)


# DE-010: grafia do transfermarkt que, pela regra de uma grafia por jogador no clube (a de mais acentos, RC4-015), passaria
# para as linhas da ESPN e do ogol do mesmo jogador: nome -> grafia certa (en.wikipedia "Robson Ponte"; ogol e ESPN)
NOMES_TM = {"Robson Ponté": "Robson Ponte"}


def artilheiros(ocorr) -> list[dict]:
    """Artilheiro(s) de cada temporada pela lista da RSSSF (tablesd/duittops.html: temporada, nome, clube, gols; empate
    na linha seguinte, sem a temporada), conferidos com os gols da "List of German football champions" (Wikipédia)."""
    t = __import__("html").unescape(re.sub(r"<[^>]+>", "", (DADOS / "rsssf" / "duittops.html").read_bytes().decode("latin-1")))
    t = t[t.index("Season   Name"):t.index("All-Time Topscorers", t.index("Season   Name"))]
    cab = t.split("\n")[0]
    c_nome, c_clube, c_gols = cab.index("Name"), cab.index("Club"), cab.index("Goals")
    res, ano = [], None
    for l in t.split("\n")[1:]:
        if not l.strip():
            continue
        m = re.match(r"^(\d{4})/\d{2}", l)
        if m:
            ano = int(m.group(1))
        if ano not in TEMPORADAS:
            continue
        nome, clube_txt, gols = l[c_nome:c_clube].strip(), l[c_clube:c_gols].strip(), int(l[c_gols:].split()[0])
        nome = NOMES_ARTILHEIRO.get(nome, nome)
        c = clubes.esd(clube_txt, ano)
        res.append({"temporada": temporada(ano), "jogador": nome, "clube": clubes.exibicao(c) if c else None, "gols": gols,
                    "fonte": "RSSSF (tablesd/duittops.html)"})
        if c is None:
            ocorr[ano].append(f"artilheiro com clube sem cadastro: {nome} ({clube_txt})")
    wiki = tabela_campeoes()
    for a in TEMPORADAS:
        meus = [x for x in res if x["temporada"] == temporada(a)]
        cel = wiki.get(a, [])
        if not meus:
            ocorr[a].append("artilheiro: a lista da RSSSF não traz esta temporada")
        elif len(cel) >= 5 and int(re.search(r"\d+", cel[4].split("|")[-1]).group()) != meus[0]["gols"]:
            ocorr[a].append(f"artilheiro: a RSSSF dá {meus[0]['jogador']} com {meus[0]['gols']} gols; a lista de campeões da "
                            f"Wikipédia dá {cel[4].split('|')[-1].strip()} gols. Fica a RSSSF")
    return res


def relatorio(linhas, ocorr, tab, mapa_ogol, mapa_espn, criterios) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Alemão (Bundesliga) — coleta de dados", "",
        "Gerado por `python coleta/ger-1/importar.py`. Pacote em `data/coleta/ger-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1902/03 a 2025/26. Até 1962/63, o campeonato tinha ligas regionais e uma fase final "
        "entre os campeões regionais (e, de 1947/48 em diante, também os vices): entram a fase final (jogos da RSSSF, com data e "
        "cidade; estádio, público, árbitro e gols das partidas com ficha na Wikipédia, quase sempre a final), as tabelas dos "
        "grupos e o campeão oficial (lista da RSSSF). A classificação final é o campeão em 1º e depois a fase alcançada. Sem "
        "campeonato em 1914/15-1918/19 e 1944/45-1946/47; sem campeão em 1903/04 e 1921/22. Desde 1963/64, a Bundesliga "
        "completa.", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['gols'])} gols com autor (ESPN), {len(tab['cartoes'])} cartões, "
        f"{len(tab['clubes'])} clubes.", "",
        "**Fontes:**",
        "- engsoccerdata (GitHub jalapic/engsoccerdata, licença GPL >= 2): base dos jogos, 1963/64-2024/25;",
        "- football-data.co.uk: de 1993/94 em diante confere o placar; hora (2019/20+), árbitro e estatísticas por time;",
        "- ogol: rodada oficial de cada jogo e conferência de placar; completa as temporadas em que a base falha; calendários "
        "guardados em `data/cache/ogol-ger-1/` para os escudos; hora onde faltam a da ESPN e a do football-data (PE-55);",
        "- ESPN (liga `ger.1`, 2001/02+): hora, estádio, público, gols e cartões com minuto e jogador;",
        "- transfermarkt: autores dos gols que faltam (DE-010) e, em 1963/64 e de 1980/81 a 2000/01, a hora do calendário, só "
        "para conferir a do ogol (PE-55) e confirmá-la jogo a jogo em 1986/87, 1989/90 e 1991/92 (PE-63); em "
        "`data/coleta/ger-1/transfermarkt/`;",
        "- RSSSF: tabela final de cada temporada e lista de artilheiros de cada temporada (com o clube); até 1962/63, os jogos "
        "da fase final (tablesd/duit1903.html ... duit1944.html e duithist4763.html) e a lista de campeões (duitchamp.html);",
        "- Wikipédia (en): tabela final de cada temporada (ordem oficial e punições) e lista de campeões (com os gols do artilheiro); "
        "até 1962/63, a ficha das partidas com \"football box\" (estádio, público, árbitro, gols com minuto).", "",
        "**Regras:** o placar é o da base; cada tabela publicada é comparada com a tabela calculada dos jogos (jogos, V, E, D, gols "
        "pró e contra, pontos com a punição). A ordem da classificação final é a oficial (Wikipédia). Gols da ESPN só entram quando "
        "a soma bate com o placar. Hora local (Berlim): duas fontes que concordam valem contra uma; sem isso, a da ESPN, "
        "depois a do football-data (PE-57); a do ogol só onde as duas faltam, nas temporadas em que ela bate com outra fonte "
        "(PE-55, seção abaixo) e, em 1986/87, 1989/90 e 1991/92 (abaixo dos 95%), jogo a jogo onde o transfermarkt dá "
        "a mesma hora (PE-63, decisão do Guilherme de 26/12/2026). Rebaixado = clube que não está na 1ª divisão na temporada seguinte. "
        "2 pontos por vitória até 1994/95, 3 a partir de 1995/96. Placar diferente no ogol, no football-data ou na ESPN numa "
        "temporada em que as tabelas publicadas fecham com a base é erro da outra fonte e fica só anotado; quando a outra "
        "fonte e a tabela publicada concordam contra a base, o placar é corrigido (CORRECOES, TRIBUNAL e INVERTIDOS em "
        "`importar.py`, com o motivo).", "",
        f"**Desempate:** para cada temporada, o critério calculado que reproduz a ordem oficial (confronto direto em "
        f"{cr['confronto']}, saldo de gols em {cr['saldo']}, média de gols em {cr['media']}); é ele que ordena a classificação "
        "rodada a rodada.", "",
        "| Temporada | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for T, f, n, j, og, g, au, ok, dv, camp, pun in linhas:
        out.append(f"| {T} | {f} | {n} | {j} ({og}) | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += [""] + secao_pe55()
    out += ["## Conferência e ocorrências, temporada a temporada", ""]
    for T, *_ in linhas:
        a = int(T[:4])
        out.append(f"### {T}")
        out.append("")
        for o in ocorr.get(a, []) or ["sem ocorrências"]:
            out.append(f"- {o}")
        out.append("")
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_ger.py` (serve para todas as divisões alemãs): nome de exibição como o "
        "clube é conhecido no Brasil (\"Bayern de Munique\", \"Colônia\", \"Hamburgo\", \"1860 Munique\"), cidade e país. As "
        "grafias de época do engsoccerdata viram um clube só (Meidericher SV e Duisburg; Frankfurter SG Eintracht e Eintracht "
        "Frankfurt; SV Bayer 04 e Bayer Leverkusen).",
        f"- ogol e ESPN são casados pelo código do clube, por votação jogo a jogo (mesma data e placar): {len(mapa_ogol)} códigos do "
        f"ogol e {len(mapa_espn)} da ESPN.",
        "- Os nomes de cada fonte, com os anos, estão em `nomes_fonte` do `clubes.csv`.",
        "",
        "## O que não deu para coletar", "",
        "- **Autores dos gols e cartões antes de 2001/02:** nenhuma fonte em lote traz.",
        "- **Público e estádio antes de 2001/02:** nenhuma fonte em lote.",
        "- **Play-offs de rebaixamento (Relegation) contra clubes da 2. Bundesliga:** ficam de fora (entram com a 2ª divisão).",
        "- **Ligas regionais de 1902/03 a 1962/63** (só a fase final entra) e a **DDR-Oberliga**: ficam para depois.",
        "- **Era antiga, além da fase final:** artilheiros, e gols com autor fora das partidas com ficha na Wikipédia.",
        "- **Zonas europeias:** a classificação rodada a rodada marca só título e rebaixamento.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
