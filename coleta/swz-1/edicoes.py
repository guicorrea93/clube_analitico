"""Edições do campeonato nacional de Essuatíni (swz-1): de 1971 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a 1ª divisão nacional (National Football League em 1971 e 1972, depois Premier
League, MTN Premier League desde 2003/04), como a lista da RSSSF (tabless/swazchamp.html, "Number of Known Titles
(51)"): 51 edições, todas com campeão. Ficam de fora 1969/70 ("no information available"), 1973 e 1978-79 (campeão "not
known"), 1998 (não houve campeonato: a troca de calendário) e 2026/27 (em andamento); as copas, a 2ª divisão (First
Division) e os play-offs de acesso (Promotion/Relegation Playoff de 2016/17, 2024/25 e 2025/26).

Temporadas como a RSSSF: ano civil de 1971 a 1997, menos a 1975/76; duas metades de 1998/99 em diante. O ogol rotula
até 1996/97 um ano antes ("1996/97" é o 1997) e é igual de 1998/99 em diante.

Dados por período (escopo):
- só o campeão: 1974, 1977 e 1980 a 1991; e, pela decisão do Guilherme (opção A), 1975/76 e 1993 (as tabelas da página
  são do meio da temporada) e 1994 e 1995 (a página só tem os 3 primeiros);
- tabela final, sem jogos: 1971, 1972, 1992 e 1996;
- 1997: a tabela de confrontos (240 jogos, com os 3 resultados dados) e a tabela final;
- 1998/99: a tabela final e um jogo só (o da última rodada que a página traz);
- os jogos rodada a rodada de 1999/00 a 2025/26; os da 2011/12 vêm do Soccerway (a página da RSSSF só tem a tabela
  final, que continua a classificação; soccerway.py, pesquisa de pendências de fonte de 25/12/2026); 2019/20
  abandonada (Covid-19) depois de 18 das 26 rodadas, com o Young Buffaloes campeão declarado (decisão do Guilherme,
  opção A).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (swaz71, swaz72, swaz92, swaz96, swaz97, swaz99, swaz00
a swaz09, swaz2010 a swaz2026; a swaz2010 é a 2009/10). trechos: [(página, linha inicial, linha final)]; linha inicial
0: logo depois do título da 1ª divisão ("Premier League", "MTN Premier League"; ler_rsssf.secao); linha final None: a
copa ou outra competição (FIM_PADRAO / FIM_SEMPRE). O ogol ("Campeonato de Essuatini") tem os jogos de 2014/15 e de
2017/18 em diante: 2ª fonte (data e placar), casado em outras_fontes. O Soccerway (soccerway.py) é a base dos jogos da
2011/12 e a 2ª fonte da pesquisa de 25/12 de 2004/05 a 2025/26 (só no relatório, explicacoes.py).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "swz-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Challenge|Second Level|Second level|First Division|"
              r"Super League|Super Leagues|Tournament|Promotion/Relegation)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1971", "1975/76", "2025/26"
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
    soccerway: bool = False                                       # os jogos vêm do Soccerway (soccerway.py; a 2011/12)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None and not self.soccerway


_LISTA = (["1971", "1972", "1974", "1975/76", "1977"] + [str(a) for a in range(1980, 1998)]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(1998, 2026)])
# página da RSSSF de cada temporada (pelo ano do fim: "swaz2010" é a 2009/10)
_PAG = {"1971": "swaz71", "1972": "swaz72", "1975/76": "swaz76", "1992": "swaz92", "1993": "swazcup93",
        "1994": "swaz94", "1995": "swaz95", "1996": "swaz96", "1997": "swaz97", "1998/99": "swaz99"}
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"swaz{(a + 1) % 100:02d}" for a in range(1999, 2009)})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"swaz{a + 1}" for a in range(2009, 2026)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    if a <= 1972:
        return "Swaziland National Football League"
    if t == "1975/76":
        return "National League (Castle Lager)"
    if t == "1993":
        return "Castle League"
    return "Premier League" if a < 2003 else "MTN Premier League"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------- edições sem jogos
# só a tabela final (a classificação, sem conferência com a soma dos jogos)
for _t in ("1971", "1972", "1992", "1996", "2011/12"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
_POR["1971"].tabelas = [("swaz71", 0, 27)]   # (a Division 1; a página só tem ela)
_POR["1972"].tabelas = [("swaz72", 0, 27)]   # (a Division 1; a Division 2 e a liga de Manzini vêm depois)
_POR["1972"].obs = ("a tabela final (\"Times of Swaziland\", 22/12/1972) é a da Division 1, com o Mbabane City em 8 "
                    "jogos (os outros 8 clubes, em 15)")
_POR["1992"].obs = ("a tabela da página tem 13 gols de saldo a mais (\"possibly error Mbabane City?\"); o Mhlume FC e o "
                    "Mhlume Peacemakers se fundiram no Mhlume United depois da temporada")
# só o campeão: as páginas de 1975/76 e 1993 trazem tabelas do meio da temporada, e as de 1994 e 1995 só os 3 primeiros
# (decisão do Guilherme, 23/12, opção A); 1974, 1977 e 1980 a 1991 não têm página
for _t in ("1975/76", "1993", "1994", "1995"):
    _POR[_t].trechos = []
_POR["1975/76"].obs = ("a página só traz a tabela publicada em 10/10/1975, do meio da temporada (\"table columns do not "
                       "add up correctly\"): fica só o campeão (decisão do Guilherme, 23/12)")
_POR["1993"].obs = ("a página (swazcup93) só traz a tabela da Castle League publicada em 01/07/1993, do meio da "
                    "temporada, e a linha \"Champions: Mbabane Swallows\": fica só o campeão (decisão do Guilherme, 23/12)")
_POR["1994"].obs = ("a página só traz os 3 primeiros (XI Men in Flight, Mbabane Swallows e Mbabane Highlanders): fica só "
                    "o campeão (decisão do Guilherme, 23/12)")
_POR["1995"].obs = ("a página só traz os 3 primeiros (Mbabane Highlanders, XI Men in Flight e Manzini Wanderers): fica "
                    "só o campeão (decisão do Guilherme, 23/12)")
for _t in ("1985", "1986", "1990"):
    _POR[_t].obs = ("a lista de campeões cita um jogo solto da temporada, que fica de fora (decisão do Guilherme, 23/12: "
                    "um jogo isolado não descreve a edição)")

# 1997: a tabela de confrontos (ler_rsssf.matriz_1997) e a tabela final; os jogos da última rodada que a página lista à
# parte ("Final Round [Oct 22,23,26]" e o "Replay Final Round Match") são os mesmos da tabela de confrontos
_POR["1997"].trechos, _POR["1997"].matriz, _POR["1997"].tabelas = [], "swaz97", [("swaz97", 50, 69)]
_POR["1997"].obs = ("os jogos são os da tabela de confrontos da página (240), sem data; \"whether matches were home or "
                    "away is not known\": o mandante é o da linha, como a página põe; o título foi decidido no replay do "
                    "Swallows x Highlanders, que acabou 0-0 e foi dado 0-2 ao Highlanders (jogador irregular do "
                    "Swallows)")
# 1998/99: a tabela final e um jogo só ("Final Round": Manzini Wanderers 4-1 Moneni Pirates)
_POR["1998/99"].trechos = [("swaz99", 13, 16)]
_POR["1998/99"].tabelas = [("swaz99", 16, 36)]
_POR["1998/99"].incompleta = "jogos incompletos (só um jogo da última rodada, o que a página traz)"
_POR["1998/99"].obs = ("a temporada começou tarde (troca de calendário: não houve campeonato em 1998); a tabela é a "
                       "final (\"According to Thembi's Sportscheduler\")")
# 2011/12: a página da RSSSF só traz a tabela final (a classificação); os 132 jogos vêm do Soccerway (soccerway.py), com
# data (sem rodada: o feed não a dá), e fecham com ela (pesquisa de pendências de fonte de 25/12/2026); as grafias do Soccerway vão pelo
# soccerway.NOMES ("Tambankulu" é o Tambankulu Callies)
_POR["2011/12"].tabelas = [("swaz2012", 0, None)]
_POR["2011/12"].soccerway = True
_POR["2011/12"].obs = ("a página da RSSSF só traz a tabela final, sem os jogos: os 132 jogos vêm do Soccerway e fecham "
                       "com ela")


def _nomes_soccerway() -> None:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from soccerway import NOMES
    for e in EDICOES:
        if e.soccerway:
            e.nomes.update(NOMES)


_nomes_soccerway()

# 2019/20: abandonada pela Covid-19 depois de 18 das 26 rodadas; a federação declarou o Young Buffaloes campeão (a RSSSF,
# as três Wikipédias e o ogol contam o título; decisão do Guilherme, 23/12, opção A)
_POR["2019/20"].obs = ("temporada abandonada pela Covid-19 depois de 18 das 26 rodadas (\"Table at abandonment\"); a "
                       "federação declarou o Young Buffaloes campeão e ninguém caiu (\"no clubs relegated, top level "
                       "extended to 16 clubs\")")

# 2 pontos por vitória até 1993 (as tabelas de 1971, 1972, 1975/76, 1992 e 1993 fecham com 2); 3 de 1996 em diante (as
# tabelas fecham assim); 1994 e 1995 não têm tabela (fica o 3)
for _x in EDICOES:
    if _x.ano_fim <= 1993:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula de 1998/99 em diante como a RSSSF
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(e.temporada)


_liga_ogol()
