"""Edições do campeonato nacional de Uganda (uga-1): de 1968/69 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional (National League, Super League, Premier League), como as "official championships" da lista da
RSSSF (tableso/oegchamp.html): 57 títulos, de 1968 a 2025/26. Decisões do Guilherme (22/12, opção A nas três):
- antes de 1968 (a Kampala and District Football League, 1949 a 1964, e os títulos não oficiais de 1966 e 1967) fica de
  fora;
- 1972 e 1973 ("both the 1972 and 1973 league championships were annulled"; algumas fontes dão o Simba) entram sem
  campeão, com a classificação na interrupção ("Standings at abandonment", só o topo): 59 edições;
- 2012/13: só a liga oficial (FUFA Super League, ganha pelo KCCA); a liga rebelde dos patrocinadores (Bell Uganda Super
  League, ganha pelo Maroons) fica de fora.
1991 e 2019/20 pararam com mais de 75% dos jogos e o líder foi declarado campeão (a RSSSF conta). Ficam de fora a 2026/27
(em andamento), as copas e as divisões de baixo.

Temporadas como as páginas da RSSSF: o "1968" da lista é a 1968/69 (começou em novembro de 1968; a 1969 é outra
edição), o "2003" a 2002/03, o "2007" a 2006/07 ... o "2026" a 2025/26 (ROTULO_LISTA). 2002 e 2002/03, 2006 e 2006/07 são
edições diferentes (a federação mudou o calendário duas vezes).

Fontes dos jogos por edição:
- de 1968/69 a 1991, a página "Various Data 1925-1991" (oeghist): a tabela final de quase todos os anos e alguns jogos;
  1972, 1973 e 1988 só com o topo da classificação (parcial).
- de 1992 em diante, a página de cada temporada (oeg92 ... oeg99, oeg00 ... oeg09, oeg2010 ... oeg2026). trechos: [(página,
  linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Super League", "FUFA Super
  League", "StarTimes Uganda Premier League") ou do cabeçalho ("Uganda 2000"); linha final None: a copa ou outra divisão
  (FIM_PADRAO).
- o ogol (Uganda Premier League) tem os jogos de 2016/17 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "uga-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra divisão (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Shield|Division One|Division Two|Second Level|"
              r"Second Division|Big League|Serie B|Regional|Mini League|Tournament)\b|list of champions|"
              r"About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1968/69", "1969", "2002/03", "2025/26"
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
    hist: str = ""                                                # página da tabela final pela seção da temporada (oeghist)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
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


_LISTA = (["1968/69"] + [str(a) for a in range(1969, 2003)] + ["2002/03", "2004", "2005", "2006"]
          + [_duas(a) for a in range(2006, 2026)])
_PAG = {str(a): f"oeg{a % 100:02d}" for a in range(1992, 2003)}
_PAG.update({"2002/03": "oeg03", "2004": "oeg04", "2005": "oeg05", "2006": "oeg06", "2006/07": "oeg07", "2007/08": "oeg08",
             "2008/09": "oeg09"})
_PAG.update({_duas(a - 1): f"oeg{a}" for a in range(2010, 2027)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista usa o ano do fim; a página dá as duas metades)
ROTULO_LISTA = {"1968": "1968/69", "2003": "2002/03", **{str(a): _duas(a - 1) for a in range(2007, 2027)}}


def _nome(a: int) -> str:
    return ("Uganda National League" if a < 1982 else "Uganda Super League" if a < 2016 else "Uganda Premier League")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ decisões e notas
_ANULADO = ("campeonato anulado (\"both the 1972 and 1973 league championships were annulled\"; algumas fontes dão o "
            "Simba como campeão, talvez por ter jogado a Copa dos Campeões da África com o título de 1971), sem campeão; "
            "a classificação é a da interrupção (\"Standings at abandonment\", só o topo; decisão do Guilherme, "
            "22/12/2026)")
_POR["1972"].cancelada = _ANULADO
_POR["1973"].cancelada = _ANULADO
_POR["1968/69"].obs = ("a 1ª liga nacional, de novembro de 1968 a 1969 (a lista da RSSSF a dá como \"1968\"; a 1969 é "
                       "outra edição)")
_POR["1991"].obs = ("temporada não terminada: com mais de 75% dos jogos, a classificação na interrupção valeu como final "
                    "e o líder, o KCC, foi declarado campeão")
_POR["2019/20"].obs = ("temporada não terminada (pandemia): com mais de 75% dos jogos, o líder, o Vipers, foi declarado "
                       "campeão")
_POR["2012/13"].obs = ("duas ligas em paralelo: a oficial (FUFA Super League, da federação e da FIFA, ganha pelo KCCA) e a "
                       "dos patrocinadores (Bell Uganda Super League, ganha pelo Maroons, fora do pacote; decisão do "
                       "Guilherme, 22/12/2026)")

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1968/69 a 1991: a página "Various Data 1925-1991" (oeghist); a seção de cada ano tem a tabela final e, às vezes,
# alguns jogos (até a copa ou a 2ª divisão)
_HIST_JOGOS = {"1968/69": (300, 331), "1969": (344, 371), "1980": (648, 679), "1983": (793, 820), "1984": (836, 865),
               "1986": (925, 963), "1989": (1049, 1075)}
for _t, (_a, _b) in _HIST_JOGOS.items():
    _POR[_t].trechos = [("oeghist", _a, _b)]
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
for _a in range(1970, 1992):
    _t = str(_a)
    if _t not in _HIST_JOGOS and _t not in ("1972", "1973", "1988"):
        _POR[_t].hist = "oeghist"
        _POR[_t].obs = _POR[_t].obs or "a RSSSF só traz a tabela final"
# só o topo da classificação
_POR["1972"].parcial = ("oeghist", 444, 447)
# 1978: duas linhas da tabela não fecham na própria página (Nytil FC 13+6+8 e Black Rhino 2+2+22 em 28 jogos): a tabela
# vai como classificação incompleta (a ordem da página; nessas duas linhas, só os jogos e os pontos)
_POR["1978"].hist = ""
_POR["1978"].parcial = ("oeghist", 578, 593)
_POR["1978"].obs = ("a RSSSF só traz a tabela final; nas linhas do Nytil FC e do Black Rhino as vitórias, empates e "
                    "derrotas não somam os 28 jogos (ficam só os jogos e os pontos)")
_POR["1973"].parcial = ("oeghist", 457, 459)
_POR["1988"].parcial = ("oeghist", 1028, 1031)
_POR["1988"].obs = ("a RSSSF só traz os dois primeiros (SC Villa e Express) e alguns dos outros participantes (Kampala "
                    "City Council, Nsambya Old Timers, Coffee SC, Airlines, Nile Breweries, Tobacco, State House, UCI), "
                    "sem ordem; o site da FUFA dá a mesma tabela em 1988 e 1989")
_POR["1982"].obs = "a RSSSF só traz a tabela final (\"Super Ten\"; falta um jogo, aparentemente não jogado)"
_POR["1977"].obs = ("a RSSSF só traz a tabela final; o Express Red Eagles foi excluído (\"banned for allegedly being "
                    "involving in anti-government activities\", só voltou em 1979), sem a campanha na tabela")
_POR["1990"].obs = "a RSSSF só traz a tabela final, sem a linha de um clube (o 8º, segundo a página)"
# 1992 a 1999: a página de cada ano, quase sempre só a tabela final (e alguns jogos)
for _t in ("1992", "1994", "1995", "2011/12"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
    _POR[_t].obs = "a RSSSF só traz a tabela final"
_POR["1994"].obs = "a RSSSF só traz a tabela final \"as reported by FUFA\" (sem a linha de um clube)"
for _t in ("1993", "1996", "1997", "1998", "1999"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
# 2000 a 2002/03: faltam jogos na página (as tabelas contam mais jogos que os da página): a classificação é a tabela
for _t in ("2000", "2001", "2002", "2002/03"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1999"].obs = ("o Umeme e o Idudi FC foram desclassificados durante a temporada, com os resultados anulados (não "
                    "estão na tabela)")
_POR["2011/12"].obs = ("a RSSSF só traz a tabela final; o Fire Masters foi expulso por não ir a três jogos, com os "
                       "resultados anulados (não está na tabela)")
_POR["1993"].obs = "a classificação é a tabela final \"as reported by FUFA\"; a página traz uma tabela de agosto"
_POR["1997"].obs = ("a classificação é a tabela final (da revista African Soccer: \"3 more wins than losses\"); a "
                    "página traz as rodadas até abril e a tabela depois de 12 rodadas")
# 2 pontos por vitória até 1993 (1993: Express 20-7-1, 47 pontos; 1994: SC Villa 20-7-1, 67)
for _x in EDICOES:
    if _x.ano_fim <= 1993:
        _x.sistema = (2, 1, 0)
# 2012/13 (decisão do Guilherme, 22/12/2026, opção A): só a FUFA Super League (até a linha 455; depois vem a liga da Bell)
_POR["2012/13"].trechos = [("oeg2013", 0, 455)]


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula por duas metades ("2016/17" ... "2025/26")
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(e.temporada)


_liga_ogol()
