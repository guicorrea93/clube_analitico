"""Edições do campeonato nacional de Serra Leoa (sle-1): de 1980 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): a liga nacional desde
1980 (National League, Premier League, Salone Premier League, Leone Rock Premier League), como a lista da RSSSF
(tabless/sierchamp.html, "Championships (37; since 1980)"): 38 edições, 37 com campeão e a 2020 (2019/20, abandonada
pela Covid-19) sem campeão. Decisões do Guilherme (23/12, opção A):
- começa em 1980: os nacionais não oficiais de 1967/68 (Blackpool) e 1975 (Mammy Yoko), o de 1977 (cancelado) e os
  títulos regionais do Western Area (1923 a 1980, a era colonial inclusive) ficam de fora;
- 1986 com o Old Edwardians e 1995 com o Ports Authority, como a lista da RSSSF (a Wikipédia diverge: relatório);
- a liga rebelde de 2016 (Breakaway League, sem a SLFA) e a 2002/03 (um só jogo antes do boicote; "not played" na
  lista) ficam de fora;
- os rótulos são os da lista da RSSSF (ano civil até 2020, duas metades de 2021/22 em diante); as páginas com título de
  duas metades ganham o período real na observação (1995/96 = "1996", 1999/2000 = "2000", 2000/01 = "2001", 2005/06 =
  "2006", 2007/08 = "2008", 2008/09 = "2009", 2009/10 = "2010", 2011/12 = "2012", 2019/20 = "2020").
Entram com o campeão declarado (precedente do Essuatíni): 1991 e 1996 (abandonadas, Blackpool), 2013 (boicote, Diamond
Stars) e 2014 (abandonada pelo ebola, East End Lions). Ficam de fora 2002 a 2004, 2007, 2015 a 2018 (não disputadas), a
2026/27 (em andamento), as copas, a 2ª divisão e os torneios regionais. Pelas regras dos precedentes: os grupos de
qualificação de 2000/01 e o play-off deles ficam de fora (a classificação para a Premier League, como o "Qualifying
Tournament" da moz-1 1999/00); a Southern Province League de 1981 (qualificação provincial) também.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (sier80 ... sier99, sier00 ... sier09, sier2010 ...
sier2026). trechos: [(página, linha inicial, linha final)], linhas do texto da página (rsssf_africa.texto); de 2019 em
diante, linha inicial 0: logo depois do título da 1ª divisão (o último "Premier League" dos 40 primeiros: as páginas
repetem o título no índice do topo); linha final None: a outra competição (FIM_PADRAO). O ogol ("Liga da Serra Leoa")
tem os jogos de 2019 e de 2021/22 em diante: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "sle-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, a 2ª divisão, os torneios e as ligas
# regionais (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Trophy|Shield|Division|Gala|Tournament|League|Leagues|"
              r"Playoffs?)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1980", "2021/22"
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


# (rótulo, ano de início, ano de fim): o período real dos jogos (as páginas de duas metades com rótulo de ano civil)
_LISTA: list[tuple[str, int, int]] = (
    [(str(a), a, a) for a in range(1980, 1996)] + [("1996", 1995, 1996), ("1997", 1997, 1997), ("1998", 1998, 1998),
                                                   ("1999", 1999, 1999), ("2000", 1999, 2000), ("2001", 2000, 2001),
                                                   ("2005", 2005, 2005), ("2006", 2005, 2006), ("2008", 2007, 2008),
                                                   ("2009", 2009, 2009), ("2010", 2009, 2010), ("2011", 2011, 2011),
                                                   ("2012", 2011, 2012), ("2013", 2013, 2013), ("2014", 2014, 2014),
                                                   ("2019", 2019, 2019), ("2020", 2019, 2020)]
    + [(f"{a}/{(a + 1) % 100:02d}", a, a + 1) for a in range(2021, 2026)])
# página da RSSSF de cada temporada com jogos (a 2021/22 é a sier2021; a 2022/23 a sier2023; ...; não há sier2022)
_PAG = {"2019": "sier2019", "2020": "sier2020", "2021/22": "sier2021", "2022/23": "sier2023", "2023/24": "sier2024",
        "2024/25": "sier2025", "2025/26": "sier2026"}
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(a: int) -> str:
    return "National League" if a < 2001 else "Premier League"


def _edicao(t: str, a0: int, a1: int) -> Edicao:
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a1))


EDICOES: list[Edicao] = [_edicao(*x) for x in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ trechos de 1980 a 2014
# a liga de cada página, sem as copas, a 2ª divisão, os torneios regionais e a qualificação (linhas da página)
_TRECHOS = {
    "1980": [("sier80", 12, 19)],
    "1981": [("sier81", 12, 20)],     # (a Southern Province League de baixo é a qualificação provincial: fora)
    "1982": [("sier82", 13, 31)],
    "1992": [("sier92", 13, 58)],
    "2000": [("sier00", 12, 85)],
    "2001": [("sier01", 113, 262)],   # só a National Premier League (os grupos de qualificação de cima ficam de fora)
    "2005": [("sier05", 11, 14), ("sier05", 21, 35)],   # (o "Top of Table" do meio, só com o líder, fica de fora)
    "2006": [("sier06", 11, 14)],
    "2008": [("sier07", 12, 345)],
    "2009": [("sier09", 11, 259)],
    "2010": [("sier2010", 21, 396)],
    "2011": [("sier2011", 17, 283)],
    "2013": [("sier2013", 19, 134)],
    "2014": [("sier2014", 17, 192)],
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr
# só a tabela (sem jogos)
_POR["1994"].tabelas = [("sier94", 12, 25)]
_POR["1996"].tabelas = [("sier95", 12, 32)]
_POR["2012"].tabelas = [("sier2012", 17, 37)]

# classificação incompleta da página (só a ordem, às vezes jogos e pontos)
_POR["1984"].parcial = ("sier84", 14, 17)     # os três primeiros
_POR["1990"].parcial = ("sier90", 15, 30)     # a tabela final só com os pontos
_POR["1991"].parcial = ("sier91", 14, 17)     # os três primeiros, decididos pelo comitê interino
_POR["1993"].parcial = ("sier93", 13, 15)     # os dois primeiros, com os pontos
_POR["2006"].parcial = ("sier06", 17, 19)     # o 1º (com jogos e pontos) e o 2º
_POR["2008"].parcial = ("sier07", 325, 340)   # a tabela final só com jogos e pontos
_POR["2010"].parcial = ("sier2010", 391, 394)  # os três primeiros, com jogos e pontos

# anos com só parte dos jogos (a página traz uns poucos resultados)
for _t in ("1980", "1981", "2000", "2001", "2005", "2006", "2008", "2010"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"

_POR["1980"].obs = ("a página só traz a final (\"East End Lions bt Real Republicans\", sem placar), a decisão do primeiro "
                    "campeonato nacional")
_POR["1981"].obs = ("a página só traz a final e a disputa do 3º lugar; a Southern Province League (a qualificação "
                    "provincial) fica de fora")
_POR["1982"].obs = ("mata-mata de seis clubes (as seleções distritais de Port Loko, Bo e Kenema e três clubes do Western "
                    "Area); três jogos só com o vencedor (\"bt\")")
_POR["1983"].obs = "a RSSSF não tem a página da temporada: só o campeão da lista"
_POR["1984"].obs = ("a página só traz os três primeiros; o Mighty Blackpool foi suspenso por um ano depois de uma agressão "
                    "ao árbitro no último jogo da temporada")
_POR["1985"].obs = "a página só traz o campeão"
for _t in ("1986", "1987", "1988", "1995", "1997"):
    _POR[_t].obs = "a RSSSF não tem a página da temporada: só o campeão da lista"
_POR["1989"].obs = ("a página só traz o campeão e o vice (Real Republicans); o Mighty Blackpool abandonou a liga e a copa "
                    "(\"unsatisfactory performance of the SLAFA\")")
_POR["1990"].obs = "a página só traz a tabela final com os pontos (sem jogos nem gols)"
_POR["1991"].obs = ("temporada abandonada pela guerra civil; a ordem dos três primeiros foi decidida pelo comitê interino da "
                    "SLFA em novembro de 1991 (o comitê anterior tinha declarado campeão o Kamboi Eagles)")
_POR["1992"].obs = ("a 1ª rodada (as classificações provinciais) não tem jogos; a 2ª rodada em dois grupos (Makeni e Bo) "
                    "com os jogos; a fase final (27 a 29 de novembro, em Freetown) só com a ordem dos quatro")
_POR["1993"].obs = "a página só traz os dois primeiros, com os pontos"
_POR["1994"].obs = ("competição restrita (\"restricted competition due to qualifying for African Nations Cup; format not "
                    "clear\"): só a tabela de quatro clubes, sem jogos")
_POR["1996"].obs = ("temporada 1995/96 (página sier95); liga abandonada na metade (14 jogos de cada clube) e o Mighty "
                    "Blackpool declarado campeão; a tabela tem 5 gols marcados a mais que sofridos (nota da página)")
_POR["1998"].obs = ("a RSSSF não tem a temporada: só o campeão da lista (Mighty Blackpool); a página sier98 diz \"Champions: "
                    "East End Lions (?)\"")
_POR["1999"].obs = "a página só traz o campeão (\"Champions: East End Lions (?)\", como a lista)"
_POR["2000"].obs = ("temporada 1999/2000 (página sier00): os dois grupos de Freetown (só as tabelas), a 2ª fase entre os "
                    "quatro primeiros de cada grupo e a fase final em dois grupos com os dois clubes do interior (o torneio "
                    "provincial de Bo não tem dados); não se conhece jogo entre os vencedores dos grupos: o campeão vem da "
                    "lista (\"given as league champions by African Soccer\")")
_POR["2001"].obs = ("temporada 2000/01 (página sier01): só a National Premier League (turno único de março a agosto de "
                    "2001); os grupos de qualificação (outubro a dezembro de 2000) e o play-off ficam de fora; a tabela "
                    "final da página tem 2 vitórias a mais que derrotas e 4 gols a mais (\"presumably 2 losses by "
                    "Wellington and Republicans not added to table\")")
_POR["2005"].obs = ("a página só traz cinco jogos e a final (0-0, 6-5 nos pênaltis); a fase de grupos (\"Group 2\": East "
                    "End Lions, Kallon FC e Mighty Blackpool) não tem a tabela")
_POR["2006"].obs = "temporada 2005/06 (página sier06): só um jogo, o campeão (Kallon FC) e o vice (East End Lions)"
_POR["2008"].obs = ("temporada 2007/08 (página sier07, de março de 2007 a abril de 2008): a tabela final só com jogos e "
                    "pontos (o Old Edwardians, 9º, com 42 pontos: \"[?!]\")")
_POR["2009"].obs = ("página sier09 (título 2008/09); turno único de março a julho de 2009; a tabela da página não conta os "
                    "gols dos jogos que só têm o vencedor (\"[*i] missing goals i matches\")")
_POR["2010"].obs = ("temporada 2009/10 (página sier2010, de outubro de 2009 a julho de 2010): só os três primeiros da tabela "
                    "final; rebaixados o Golden Dragons e o Gem Stars")
_POR["2012"].obs = "temporada 2011/12 (página sier2012): só a tabela final, sem jogos"
_POR["2013"].obs = ("liga parada pelo boicote de 10 dos 14 clubes (protesto contra a exclusão de cinco candidatos às "
                    "eleições da SLFA); retomada em 14 de setembro com a maior parte dos jogos cancelada; o Diamond Stars "
                    "campeão (\"title decided in final league match (possibly a playoff)\", 2-1 no RSLAF em 20 de "
                    "outubro); sem rebaixamento")
_POR["2014"].obs = "liga suspensa pelo surto de ebola depois do turno e abandonada; o East End Lions declarado campeão"
_POR["2019"].obs = ("a primeira competição oficial depois de mais de quatro anos; o FC Johansen não se inscreveu; o Mighty "
                    "Blackpool x RSLAF não foi jogado; ninguém caiu nem subiu")
_POR["2020"].cancelada = ("temporada 2019/20 (página sier2020) suspensa em 18 de março de 2020 pela Covid-19 e abandonada em "
                          "15 de julho: sem campeão, sem rebaixamento")

# 2 pontos por vitória até 1994 (as tabelas de 1992 e 1994 fecham com 2; a de 1995/96, com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1994:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula a 2019 pelo ano ("2019") e as de duas metades como a RSSSF ("2021/22")
_OGOL_ROTULO: dict[str, str] = {}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
