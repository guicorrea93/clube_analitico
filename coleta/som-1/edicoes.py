"""Edições do campeonato da Somália (som-1): de 1967 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (First Division, Somali Football League,
Somali Premier League), como a lista da RSSSF (tabless/somachamp.html, "Number of Titles (48 (since 1967); possibly 2
missing)"): 48 edições, todas com campeão. Decisões do Guilherme (24/12, opção A):
- a era colonial italiana (1933 a 1946/47) e a tutela da ONU (1950/51 a 1959/60) ficam de fora: começa em 1967;
- 2002 (sem liga "própria") entra só com o campeão, o Elman (a página deduz o título pela vaga na Kagame Club Cup 2003);
- 2004/06 (a liga começou em setembro de 2004, parou em outubro e só voltou em agosto de 2006) é uma edição só, com os
  jogos da página (incompleta) e a tabela final;
- 2008/09 (campeão "not known" na RSSSF) fica de fora;
- 2003 entra só com a tabela final (os 6 resultados soltos ficam de fora: um deles "must be wrong") e 2009/10 só com o
  campeão (os 14 resultados do Feynuus, com o mando incerto, ficam de fora);
- o play-off do título de 2021 entra como jogo decidido fora de campo, a favor do Horseed (o MCC não entrou em campo).
Ficam de fora também 1961-66 e 1974/75 (campeão desconhecido), 1991-93 e 1996-97 (não jogados), a 2026/27, as copas, a
2ª e a 3ª divisões, o Inter-State Championship, o Regional State Championship 2023/24, a Regional Football League
2016/17, o torneio de Garoowe de 2009/10 e as ligas de Puntland e de Jubbaland.

Temporadas: os rótulos da lista da RSSSF (ano civil de 1967 a 1971; 1971/72 a 1980/81 em duas metades, sem a 1974/75;
ano civil de 1982 a 2003; "2004-06" vira 2004/06; 2007, 2009/10, 2011, 2012, 2013/14 a 2016/17, 2018, 2019, 2019/20,
2021, 2022, 2023/24 a 2025/26).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (soma04, soma2011 ... soma2026; de 1967 a 2001 não há
página). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("First
Division", "Somali Premier League"); linha final None: a copa ou outra competição (FIM_SEMPRE / FIM_PADRAO). O ogol ("Liga
Somália") tem os jogos de 2013/14, 2018, 2019, 2019/20, 2021, 2022 e 2023/24 a 2025/26: 2ª fonte (data e placar), casado
em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "som-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Koob|Koobka|Second Division|Third Division|Division One|"
              r"Tournament|League \d{4})\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1967", "1971/72", "2004/06", "2025/26"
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


_LISTA = ([str(a) for a in range(1967, 1972)] + ["1971/72", "1972/73", "1973/74", "1975/76", "1976/77", "1977/78",
                                                  "1978/79", "1979/80", "1980/81"]
          + [str(a) for a in range(1982, 1991)] + ["1994", "1995"] + [str(a) for a in range(1998, 2004)]
          + ["2004/06", "2007", "2009/10", "2011", "2012", "2013/14", "2014/15", "2015/16", "2016/17", "2018", "2019",
             "2019/20", "2021", "2022", "2023/24", "2024/25", "2025/26"])
# páginas de temporada com a liga (as de 2002, 2007 e 2009/10 não têm os jogos da liga: só o campeão)
_PAG = {"2004/06": "soma04", "2011": "soma2011", "2012": "soma2012", "2013/14": "soma2013", "2014/15": "soma2015",
        "2015/16": "soma2016", "2016/17": "soma2017", "2018": "soma2018", "2019": "soma2019", "2019/20": "soma2020",
        "2021": "soma2021", "2022": "soma2022", "2023/24": "soma2024", "2024/25": "soma2025", "2025/26": "soma2026"}
# rótulo da lista de campeões da RSSSF -> rótulo da edição
ROTULO_LISTA: dict[str, str] = {"2004-06": "2004/06"}


def _nome(t: str) -> str:
    a = int(t[:4])
    return ("Somali Football League" if t in ("2003", "2004/06") else "Somali Premier League" if a >= 2018
            else "First Division")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ edições sem jogos
_SO_CAMPEAO = "a RSSSF só traz o campeão (não há página da temporada)"
for _x in EDICOES:
    if not _x.trechos and int(_x.temporada[:4]) <= 2001:
        _x.obs = _SO_CAMPEAO
_POR["1975/76"].obs = (_SO_CAMPEAO + "; o mesmo título do Mogadishu Municipality é \"1975\" nas Wikipédias en e fr e "
                       "\"1974/75\" no ogol (a RSSSF dá a 1974/75 como \"unknown\")")
_POR["1999"].obs = _SO_CAMPEAO + "; a lista anota \"possibly 1999/00\""
for _t in ("2000", "2001"):
    _POR[_t].obs = (_SO_CAMPEAO + "; a lista avisa que os perfis de jogadores do site do Elman indicam os títulos de 1997, "
                    "1999, 2001 e 2003, e não os de 2000 a 2003")
_POR["2002"].obs = ("não houve liga \"própria\" (\"apparently no 'proper' league was played\"): a RSSSF dá o Elman campeão "
                    "porque ele foi à Kagame Club Cup 2003 (\"apparently won championship\"); os 3 resultados soltos da "
                    "página (abril, maio e julho) ficam de fora")
_POR["2007"].obs = "a RSSSF só traz o campeão (a página da temporada, soma07, só tem a final da copa)"
_POR["2009/10"].obs = ("a página só traz os 14 resultados do Feynuus, com o mando incerto (\"only results Feynuus (in order "
                       "of matches played) known; home/away unclear\"), que ficam de fora, e o campeão (\"Champions: "
                       "Banaadir Telecom\")")

# 2003: só a tabela final, com os pontos e a campanha entre colchetes, sem os gols ("[14 11  3  0 ?]")
_POR["2003"].parcial = ("soma03", 36, 44)
_POR["2003"].obs = ("a RSSSF só traz a tabela final sem os gols (\"[14 11  3  0 ?]\") e 6 resultados soltos, que ficam de "
                    "fora (um deles \"must be wrong\"); a liga voltou \"after 10 years of inactivity\", com 8 clubes")

# 2004/06: começou em setembro de 2004, parou em outubro e voltou em agosto de 2006; a página traz as rodadas 1 a 6 de
# 2004 e 6 a 14 de 2006, com a tabela da interrupção, a da retomada e a final (as linhas 0 a 30 repetem a tabela final;
# o amistoso do Elman de maio de 2006, linhas 102 a 117, fica de fora)
_POR["2004/06"].trechos = [("soma04", 31, 101), ("soma04", 119, 204)]
_POR["2004/06"].obs = ("a liga começou em setembro de 2004, foi interrompida em outubro (\"abandoned after a few weeks\") "
                       "e só voltou em agosto de 2006; o GASCO desistiu antes de jogar (\"withdrew and entered the second "
                       "division 2005\"); a rodada 14 talvez não tenha sido jogada (\"uncertain whether played\") e um "
                       "jogo da rodada 13 (Super Shell x Badbaado) não tem resultado: ficam de fora, e a tabela final "
                       "fecha com os 38 jogos da página; ela não traz os gols de um jogo do Banaadir Telecom e do SITT "
                       "Daallo (\"[*1] missing goals of 1 match\": o \"1-0?\" da rodada 10, que a página só dá como "
                       "vitória do Banaadir Telecom)")

_POR["2011"].obs = ("todos os jogos no estádio da Somali Political Science University, em Mogadíscio; o Super Shell caiu "
                    "no play-off do rebaixamento contra o Dekedda (0-3)")
_POR["2013/14"].obs = ("ninguém caiu: \"eventually no clubs were relegated and the top level extended to 10 clubs\"")
_POR["2014/15"].obs = ("o jogo Gaadiidka x SomaliFruit da 6ª rodada (3-1) foi anulado e não foi refeito (\"both clubs "
                       "fielded ineligible players\"): os dois ficam com 17 jogos; o SomaliFruit caiu no play-off do "
                       "rebaixamento contra o Horseed")
_POR["2015/16"].obs = "o Badbaado jogou como Muqdisho FC (\"Badbaado were renamed Muqdisho FC\")"
_POR["2021"].obs = ("o Horseed e o Mogadishu City Club terminaram empatados em 38 pontos; o título saiu do play-off, dado "
                    "ao Horseed porque o MCC não entrou em campo (\"awarded to Horseed, MCC dns\")")
_POR["2022"].obs = ("o Raadsan e o Jeenyo desistiram antes de jogar e o Midnimo depois de um jogo (anulado): a tabela "
                    "fica com 9 clubes e 72 jogos")

# 2 pontos por vitória até 1994 (convenção das ligas sem tabela; as tabelas da página, de 2003 em diante, fecham com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1994:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# edição do pacote -> id da edição no ogol (o menu da "Liga Somália"; os rótulos do ogol estão deslocados nos anos
# antigos). Só as de 2013/14, 2018, 2019, 2019/20, 2021, 2022 e 2023/24 a 2025/26 têm jogos; as outras de 2011 a 2016/17
# são baixadas para registro (0 jogos, visto em 24/12/2026)
OGOL_ID: dict[str, int] = {"2011": 79581, "2012": 79580, "2013/14": 78516, "2014/15": 87324, "2015/16": 97523,
                           "2016/17": 117321, "2018": 125161, "2019": 141466, "2019/20": 164766, "2021": 164767,
                           "2022": 184200, "2023/24": 187295, "2024/25": 193069, "2025/26": 213376}
for _x in EDICOES:
    _x.ogol_id = OGOL_ID.get(_x.temporada)
