"""Edições do campeonato nacional da Mauritânia (mtn-1): de 1976 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde 1976, o primeiro com liga nacional, como a lista da RSSSF (tablesm/maurchamp.html; a
"maurichamp" é a de Maurício): 47 títulos, 47 edições. Os anos sem campeonato (1980, 1989, 1996, 1997) não são edição.
Ficam de fora a fase por regiões de 1973/74 a 1975 (campeão desconhecido; talvez seleções regionais, maur74), a 2026/27
(em andamento), a copa, a supercopa e as divisões de baixo. Decisão do Guilherme (16/12, opção A): em 2024/25 o
Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como convidados ("hors concours", por causa da guerra no Sudão):
os jogos deles entram e a tabela fica como a página (o Al-Hilal em 1º, "champion d'honneur"); o campeão é o FC
Nouadhibou, 2º, como a RSSSF e as Wikipédias.

Temporadas como as páginas da RSSSF: ano civil até 2005; duas metades de 2005/06 em diante, fora 2009 e 2010 (ano
civil). A lista usa o ano do fim: o "2006" é a 2005/06, o "2011" a 2010/11 ... o "2026" a 2025/26 (ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
  ("Championnat national de 1ère division", "Championnat National de Première Division"; as páginas de 2010 em diante
  repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- o ogol (Super D1) tem os jogos de 2017/18 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
Pontos: 2-1-0 até 1993 (as somas das tabelas de 1988 e 1992 fecham com 2 pontos por vitória); 3-1-0 desde 2000.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "mtn-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, a supercopa ou outra divisão
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Coupe|Cup|Supercoupe|Super D2|Second Division|Deuxi[èe]me Division|"
              r"Troisi[èe]me Division|2[èe]me Division|2e Division|League Cup|Other Tournaments)\b|"
              r"list of champions|About this document)")
# (sem o "Top scorer": em 2003 ele vem no meio da página, entre a 1ª fase e a fase final)


@dataclass
class Edicao:
    temporada: str                      # "1976", "2005/06", "2009"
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


_LISTA = ([str(a) for a in range(1976, 1980)] + [str(a) for a in range(1981, 1989)]
          + [str(a) for a in range(1990, 1996)] + [str(a) for a in range(1998, 2006)]
          + ["2005/06", "2006/07", "2007/08", "2009", "2010"] + [_duas(a) for a in range(2010, 2026)])
_PAG = {"1988": "maur89", "1990": "maur90", "1991": "maur91", "1992": "maur92", "1993": "maur93", "1998": "maurcup98",
        "1999": "maur99", "2000": "maur00", "2001": "maur01", "2002": "maur02", "2003": "maur03", "2004": "maur04",
        "2005": "maur05", "2005/06": "maur06", "2006/07": "maur07", "2007/08": "maur08", "2009": "maur09",
        "2010": "maur2010"}
_PAG.update({_duas(a - 1): f"maur{a}" for a in range(2011, 2027)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista usa o ano do fim; a página dá as duas metades)
ROTULO_LISTA = {"2006": "2005/06", "2007": "2006/07", "2008": "2007/08",
                **{str(a): _duas(a - 1) for a in range(2011, 2027)}}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [],
                  "Championnat National de Première Division" if a0 < 2014 else "Ligue 1 (Super D1)")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1988 a 1999: a página só traz o campeão, os outros clubes, a ordem do topo da tabela ou os pontos
for _t in ("1988", "1990", "1991", "1992", "1993", "1998", "1999"):
    _POR[_t].trechos = []
_PARCIAL = {"1988": ("maur89", 15, 27), "1991": ("maur91", 15, 20), "1992": ("maur92", 13, 23),
            "1993": ("maur93", 15, 21), "2000": ("maur00", 21, 23), "2002": ("maur02", 91, 93),
            "2004": ("maur04", 18, 33)}
for _t, _pc in _PARCIAL.items():
    _POR[_t].parcial = _pc
_POR["1988"].obs = ("a RSSSF só traz a tabela final, com os pontos (\"Final(?) Table\", a página: \"1988 (1988/89?)\"); "
                    "12 clubes em turno único (a soma dos pontos, 132, é a de 66 jogos com 2 pontos)")
_POR["1990"].obs = "a RSSSF só traz o campeão e os outros clubes da 1ª divisão"
_POR["1991"].obs = "a RSSSF só traz os cinco primeiros da tabela final, sem números"
_POR["1992"].obs = "a RSSSF só traz a tabela final com os jogos e os pontos (10 clubes, turno e returno)"
_POR["1993"].obs = "a RSSSF só traz os seis primeiros da tabela final, sem números"
_POR["1998"].obs = "a RSSSF só traz o campeão e os outros clubes da 1ª divisão"
_POR["1999"].obs = "a RSSSF só traz o campeão e os outros clubes da 1ª divisão"
# 2000: só a fase final ("Championship Playoff", 4 clubes; um deles a página não sabe qual); 2001 e 2002: só algumas
# rodadas
_POR["2000"].fases = [(r"^Championship Playoff\b", "Fase final")]
_POR["2000"].obs = ("a RSSSF só traz a fase final (\"Championship Playoff\", quatro clubes, um deles sem nome na página): "
                    "a classificação são os dois primeiros")
for _t in ("2000", "2001", "2002", "2003", "2004"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
# 2003: muitos jogos da 1ª fase sem resultado ("---"); as tabelas dos grupos são de antes do fim da 1ª fase. 2004: muitos
# jogos sem resultado; a classificação é a tabela oficial ("Table (on Oct 5)": jogos, saldo e pontos), sem o ASC Gendrim e
# o Terrouzi FC, que desistiram (rebaixados)
_POR["2004"].obs = ("a classificação é a tabela da página \"on Oct 5\" (só os jogos, o saldo e os pontos); o ASC Gendrim e "
                    "o Terrouzi FC desistiram (problemas financeiros; só os jogos do 1º turno contam) e foram rebaixados: "
                    "estão no fim, em 13º e 14º, sem números (a página os lista sem posição, \"[forfeit] Relegated\")")
_POR["2001"].obs = ("a RSSSF só traz as seis primeiras rodadas e o campeão (FC Nouadhibou); o SMCP e o ASC SNIM foram "
                    "rebaixados, segundo a página (\"SMCP (Nouadhibou) and ASC SNIM (Nouadhibou) were apparently "
                    "relegated\")")
_POR["2002"].obs = ("a RSSSF só traz algumas rodadas (o campeonato teve 36, quatro turnos) e os dois primeiros da "
                    "tabela final")
# 2005/06: 1ª fase em dois grupos; os dois primeiros de cada vão ao "Play-Off" (o título) e os dois últimos ao "Play-down"
_POR["2005/06"].fases = [(r"^Play-?down\b", "Grupo do rebaixamento")]
# notas do número de clubes (MTN1-017) e do "Play-down" que não terminou (MTN1-002)
_POR["2005/06"].obs = ("o ASC Air Mauritanie e o FC Nouadhibou desistiram (\"NB: ASC Air Mauritanie (Nouakchott) and FC "
                       "Nouadhibou withdrew\"): 12 clubes; o \"Play-down\" parou na 2ª rodada (a 3ª ficou sem resultado) e "
                       "a página não diz quem caiu: o ACAS Teyarett e o ASC Oasis d'Atar não jogam a 2006/07 (sem a marca "
                       "de rebaixado)")
_POR["2010/11"].obs = ("o ASC Nasr (Nouakchott King's), o ASC Mauritel e o ACAS Teyarett foram excluídos por não cumprirem o "
                       "regulamento (\"excluded for failing to comply with regulations\"): 9 clubes")
_POR["2015/16"].obs = "o ASC Guemeul desistiu (\"FC Guemeul de Satara (Rosso) withdrew\"): 13 clubes"
_POR["2024/25"].obs = ("o Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como convidados, por causa da guerra no "
                       "Sudão, sem poder ganhar o título (\"hors concours\"): o Al-Hilal terminou em 1º (\"champion "
                       "d'honneur\") e o campeão é o FC Nouadhibou, 2º (decisão do Guilherme, 16/12/2026, D-147 A: os jogos e "
                       "a tabela como a página); em 2025/26 os dois foram jogar a liga de Ruanda")

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# 2-1-0 até 1993 (1988: 12 clubes em turno único, 66 jogos, 132 pontos; 1992: 10 clubes em turno e returno, 90 jogos,
# 180 pontos); 3-1-0 desde 2000 (a tabela da fase final: 1 vitória e 2 empates = 5 pontos). 1994 a 1999: sem tabela
for _x in EDICOES:
    if _x.ano_inicio <= 1993:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula por duas metades: os anos de um ano só da RSSSF ("1988", "2009") são "1987/88", "2008/09"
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
