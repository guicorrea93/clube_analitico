"""Edições do campeonato nacional de Botswana (bot-1): de 1967 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato oficial, que começou em 1966, como a lista da RSSSF (tablesb/botschamp.html): 51 títulos, 51 edições. Os anos
sem campeão conhecido (1966, 1968, 1971 a 1977) e sem campeonato (2020/21, "not held") não são edição. Ficam de fora a
liga da época colonial (Bechuanaland Union African Soccer League, 1949 a 1977), a 2026/27 (em andamento), as copas e as
divisões de baixo. Decisões do Guilherme (16/12, opção A nas duas):
- 1999: a "Mini League" de transição (sem acesso nem rebaixamento; a RSSSF: "this title may not be official") entra, com
  a nota;
- 1967, 1969 e 1970: entram sem jogos, só com o campeão (Gaborone United).

Temporadas como as páginas da RSSSF: ano civil até 1999 e em 2003 (a "Mini-League" depois da briga das duas
federações); duas metades de 1999/2000 em diante. A lista usa o ano do fim: o "2000" é a 1999/00 ... o "2026" a 2025/26
(ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Castle
  Super League", "Mascom Premier League", "Premier League", "FNB Premiership"; as páginas de 2009/10 em diante repetem o
  título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- o ogol (Botswana Premier League) tem os jogos de 2009/10 a 2025/26: a base dos jogos de 2011/12 (a RSSSF só traz a
  tabela final) e a 2ª fonte (data e placar) dos outros anos, casado em outras_fontes.
Pontos: 2-1-0 até 1995 (as tabelas de 1988 e 1992 contam assim; em 1993 o campeão fez 29 pontos em 22 jogos, número de 2
por vitória; 1994 e 1995 sem tabela com os pontos); 3-1-0 desde 1996 (a tabela do meio de 1996: 9 vitórias = 27 pontos; a
de 1997: 12 vitórias e 4 empates = 40).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bot-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, a supercopa ou outra divisão
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Cup|Coupe|First Division|Second Division|Regional Leagues|Top-8|"
              r"Promotion Playoffs? to)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1967", "1999", "1999/00", "2003"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # edição do ogol que é a base dos jogos (2011/12)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (2ª fonte: data e placar)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


def _duas(a: int) -> str:
    return f"{a}/{(a + 1) % 100:02d}"


_LISTA = (["1967", "1969", "1970"] + [str(a) for a in range(1978, 2000)] + ["1999/00", "2000/01", "2001/02", "2003"]
          + [_duas(a) for a in range(2003, 2020)] + [_duas(a) for a in range(2021, 2026)])
_PAG = {"1980": "bots80", "1981": "bots81", "1983": "bots83", "1988": "bots88", "1990": "bots90", "1991": "bots91",
        "1992": "bots92", "1993": "bots93", "1994": "bots94", "1996": "bots96", "1997": "bots97", "1998": "bots98",
        "1999": "bots99", "1999/00": "bots00", "2000/01": "bots01", "2001/02": "bots02", "2003": "bots03"}
_PAG.update({_duas(a - 1): f"bots{a % 100:02d}" for a in range(2004, 2010)})
_PAG.update({_duas(a - 1): f"bots{a}" for a in range(2010, 2027) if a != 2021})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista usa o ano do fim; a página dá as duas metades)
ROTULO_LISTA = {**{str(a): _duas(a - 1) for a in (2000, 2001, 2002)},
                **{str(a): _duas(a - 1) for a in range(2004, 2027) if a != 2021}}


def _nome(a: int) -> str:
    return ("Botswana League" if a < 1988 else "Castle Super League" if a < 2002 else "Premier League" if a < 2025
            else "FNB Premiership")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1980 a 1998: a página só traz o campeão (e o vice), uma tabela do meio da temporada, o topo da tabela ou a tabela final
for _t in ("1980", "1981", "1983", "1990", "1991", "1993", "1994", "1996"):
    _POR[_t].trechos = []
for _t in ("1988", "1992", "1997", "1998"):   # só a tabela final
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
_PARCIAL = {"1990": ("bots90", 19, 21), "1993": ("bots93", 20, 22), "1994": ("bots94", 23, 30),
            "2003": ("bots03", 120, 122)}
for _t, _pc in _PARCIAL.items():
    _POR[_t].parcial = _pc
_POR["1967"].obs = "a RSSSF só traz o campeão (\"Gaberones United\"; Gaborone se chamava Gaberones até 1969)"
_POR["1980"].obs = "a RSSSF só traz o campeão e o vice (o Township Rollers ganhou o título depois de um protesto)"
_POR["1981"].obs = ("a RSSSF só traz o campeão e o vice (o BDF XI ganhou o título com uma vitória dada contra o Police XI, "
                    "que escalou jogador irregular; o Centre Chiefs terminou um ponto atrás)")
_POR["1983"].obs = ("a RSSSF só traz o campeão e uma tabela de novembro, do meio da temporada (o BDF XI na frente); o "
                    "campeão foi o Township Rollers")
_POR["1990"].obs = ("a RSSSF só traz os dois primeiros da tabela final e dois jogos da fase final; rebaixado: Nico United "
                    "(\"NB: Nico United were relegated\"), fora da classificação: a página não diz a posição nem o número "
                    "de clubes da liga")
_POR["1991"].obs = "a RSSSF só traz o campeão e uma tabela de agosto, do meio da temporada"
_POR["1993"].obs = "a RSSSF só traz os dois primeiros da tabela final (empatados em pontos) e um jogo"
_POR["1994"].obs = "a RSSSF só traz os três primeiros e os dois últimos da tabela final, sem números"
_POR["1996"].obs = "a RSSSF só traz o campeão e uma tabela do meio da temporada (o Notwane na frente)"
_POR["1988"].obs = "a RSSSF só traz a tabela final (\"Reported Final Table\")"
_POR["1992"].obs = "a RSSSF só traz a tabela final"
_POR["1997"].obs = "a RSSSF só traz a tabela final"
_POR["1998"].obs = "a RSSSF só traz a tabela final"
# 1999: a "Mini League" de transição (decisão do Guilherme, 16/12/2026, opção A; registrada na revisão como D-141 =
# BOT1-D1, opção A: o título fica, com a nota)
_POR["1999"].obs = ("\"Mini League\" de transição, em turno único, sem acesso nem rebaixamento; a RSSSF avisa que o título "
                    "\"may not be official\" (entra como a lista da RSSSF a conta; decisão do Guilherme, 16/12/2026, D-141)")
_POR["1999"].incompleta = "jogos incompletos (só os resultados que a página traz)"
# 2003: a "Mini-League" (turno único) depois da briga entre a BFA e a BOSA, com desempate do título
_POR["2003"].fases = [(r"^Championship Playoff\b", "Desempate do título")]
_POR["2003"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2003"].obs = ("\"Mini-League\" em turno único, depois da briga entre as duas federações (BFA e BOSA), que adiou a "
                    "2002/03; o Police XI terminou na frente, mas com pontos ganhos num protesto, e o regulamento pedia 4 "
                    "pontos de vantagem: houve um desempate, e o Mogoditshane Fighters ganhou (2-1)")
# 1999/00, 2003/04 e 2004/05: jogos que faltam ou incertos ("[?]", "[inferred]", "also reported", jogos sem resultado);
# a classificação é a tabela da página
for _t in ("1999/00", "2003/04", "2004/05"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1999/00"].obs = ("vários jogos com o placar incerto na página (\"[?]\", \"[inferred]\", \"also reported\") e alguns sem "
                       "resultado; a classificação é a tabela final")
_POR["2003/04"].obs = ("a página só traz uma tabela \"reportada\" (20 a 22 jogos por clube, com os resultados conhecidos "
                       "desde 10 de maio), que não é a final: a classificação é incompleta (D-142): o campeão (BDF XI) e o "
                       "vice (Police XI) que a página dá abaixo dela e, no fim, os dois últimos, que foram à repescagem com "
                       "a 2ª divisão (fora do pacote): o Jwaneng Comets caiu e o Mochudi Centre Chiefs ficou; do 3º ao 10º "
                       "a ordem final não é conhecida (a tabela reportada fica nas tabelas publicadas)")
_POR["2004/05"].obs = "faltam alguns jogos na página (221 de 240); a classificação é a tabela final"
# 2003/04: "Relegation Playoff: Comets, Centre Chiefs" é a observação da tabela (os dois foram à repescagem com a 2ª
# divisão, que fica de fora), não o título de uma fase
_POR["2003/04"].fases = [(r"^Relegation Playoff:", "")]
# 2015/16: desempate do título (a federação: "a championship may not be won solely on the basis of awarded matches")
_POR["2015/16"].fases = [(r"^Championship Playoff\b", "Desempate do título")]
_POR["2015/16"].obs = ("o Centre Chiefs terminou 1 ponto à frente, mas a federação mandou jogar um desempate (o título não "
                       "pode vir só de jogos decididos fora de campo): Township Rollers 5-1 no Centre Chiefs, campeão")
_POR["2019/20"].obs = ("abandonado em 14 de junho de 2020 (covid-19); a tabela do abandono vale como final (Jwaneng Galaxy "
                       "campeão)")

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# 2-1-0 até 1995 (1988: 13 vitórias e 5 empates = 31 pontos; 1992: 13 e 4 = 30; 1993: o campeão com 29 pontos em 22 jogos,
# número de 2 por vitória, BOT1-010); 3-1-0 desde 1996 (1996, tabela do meio da temporada: 9 vitórias = 27; 1997: 12
# vitórias e 4 empates = 40). 1994 e 1995 sem tabela com os pontos: fica o sistema anterior até a 1ª prova de 3 (1996)
for _x in EDICOES:
    if _x.ano_inicio <= 1995:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula por duas metades: os anos de um ano só da RSSSF ("1988", "2003") são "1987/88", "2002/03"
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        rot = e.temporada if "/" in e.temporada else f"{e.ano_inicio - 1}/{e.ano_inicio % 100:02d}"
        e.ogol_id = por_nome.get(rot)


_liga_ogol()
# 2011/12: a página da RSSSF só traz a tabela final: os jogos vêm do ogol; a tabela é a conferência
_POR["2011/12"].ogol = _POR["2011/12"].ogol_id
_POR["2011/12"].tabelas, _POR["2011/12"].trechos = _POR["2011/12"].trechos, []
