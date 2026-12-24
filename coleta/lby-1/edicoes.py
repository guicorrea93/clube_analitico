"""Edições do campeonato nacional da Líbia (lby-1): de 1963/64 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 15/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde 1963/64, como a lista da RSSSF (libchamp.html, "A national league championship exists since
1963"): 51 títulos e 3 edições não terminadas (1978/79, 2010/11 e 2018/19), 54 edições. Os anos sem campeonato
(1979-82, 2011-13, 2014/15, 2016/17 e 2019/20) não são edição. Ficam de fora os campeonatos regionais de antes de 1963
(Tripolitânia, Cirenaica, Fezzan), a copa, a supercopa e as divisões de baixo. 1978/79: a RSSSF dá "not finished" e a
Wikipédia en dá o Darnes campeão "after a vote by the LFF": fica sem campeão, com a nota (decisão do Guilherme, 16/12,
como a D-44).

Temporadas como a lista da RSSSF: duas metades, fora "1966/68" (uma edição de 1966 a 1968), 1987, 2000, 2016 e 2021 (ano
civil; a Wikipédia chama 2016 e 2021 de "2015–16" e "2020–21").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("First
  level", "League Division 1", "Premier League"; as páginas de 2009/10 em diante repetem o título no índice do topo);
  linha final None: a copa ou outra divisão (FIM_PADRAO).
- tabelas: anos em que a página só tem as tabelas.
- matriz: a tabela de confrontos (1992/93).
- ogol: o calendário do ogol (liga-libia), quando a RSSSF não tem os jogos (`ogol` = id da edição no ogol).
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 2-1-0 até 1985/86 e em 1992/93; "3-2-1 point system" em 1987 e
1991/92; 3-1-0 desde 1993/94 ("change to 3 points/win").
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "lby-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: a copa, a supercopa ou outra divisão; a navegação
# do fim ("1964/65", "1966-68", "list of champions")
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Cup|Cups|Second [Ll]evel|Third [Ll]evel|League Division [23]|"
              r"First Division|Second Division|Third Division)\b|Top ?[Ss]corers?\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1963/64", "1966/68", "1987"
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
    ogol: int | None = None
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (2ª fonte: data, rodada, placar)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)   # fase do ogol ("1", "A", "F") -> (fase, grupo)
    # jogos do Soccerway (data/coleta/lby-1/soccerway/<rótulo>.json): (rótulo, ids); ids vazio = todos os do rótulo
    soccerway: tuple[str, frozenset[str]] | None = None

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None and self.soccerway is None


def _duas(a: int) -> str:
    return f"{a}/{(a + 1) % 100:02d}"


# rótulos como a lista da RSSSF (as 3 não terminadas entram: 1978/79, 2010/11, 2018/19)
_LISTA = ([_duas(a) for a in range(1963, 1966)] + ["1966/68"] + [_duas(a) for a in range(1968, 1979)]
          + [_duas(a) for a in range(1982, 1986)] + ["1987"] + [_duas(a) for a in range(1987, 1999)] + ["2000"]
          + [_duas(a) for a in range(2000, 2011)] + ["2013/14", "2016", "2017/18", "2018/19", "2021"]
          + [_duas(a) for a in range(2021, 2026)])
_PAG = {"1966/68": "lib67", "1987": "lib87", "2000": "lib00", "2016": "lib2016", "2021": "lib2021"}
_PAG.update({_duas(a): f"lib{(a + 1) % 100:02d}" for a in list(range(1963, 1966)) + list(range(1968, 1978))
             + list(range(1982, 1986)) + list(range(1987, 1988)) + list(range(1991, 1994)) + list(range(1996, 1999))
             + list(range(2000, 2009))})
_PAG.update({_duas(a): f"lib{a + 1}" for a in (2009, 2010, 2013, 2017, 2018, 2021, 2022, 2023, 2024, 2025)})
_PAG["1977/78"] = "lib78"   # (a página de 1977/78 tem o título "Libya 1976/77" por engano; o campeão e as datas são de 1977/78)
# páginas sem jogos da liga: só as tabelas, ou só o campeão
_SEM_JOGOS = {"1997/98"}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg and t not in _SEM_JOGOS else [], "Libyan Premier League")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# não terminadas
_POR["1978/79"].cancelada = "não terminado, sem campeão"
_POR["1978/79"].obs = ("a RSSSF dá \"not finished\" (sem página do ano); a Wikipédia en dá o Darnes campeão \"after a vote by "
                       "the LFF\": aqui vale a RSSSF, sem campeão (decisão do Guilherme, 16/12/2026)")
_POR["2010/11"].cancelada = "abandonado (guerra civil), sem campeão"
_POR["2010/11"].tabelas, _POR["2010/11"].trechos = [("lib2011", 0, None)], []
_POR["2010/11"].obs = ("a classificação é a tabela no abandono da RSSSF; os jogos são do Soccerway (decisão D-88), de "
                       "24/10/2010 a 04/02/2011")
# (D-88 / LBY1-015: os 104 jogos do Soccerway, conferidos com a tabela no abandono da RSSSF, que fica a classificação)
_POR["2010/11"].soccerway = ("2010-2011", frozenset())
_POR["2010/11"].incompleta = "jogos incompletos: 104 dos 119"
_POR["2018/19"].cancelada = "abandonado, sem campeão"
# só as tabelas dos grupos e o jogo do título
for _t in ("1993/94", "1996/97"):
    _POR[_t].incompleta = "jogos incompletos (só o jogo do título; a classificação é a das tabelas dos grupos)"
# 1992/93: a tabela final, a tabela de confrontos e o desempate do título
_POR["1992/93"].matriz = "lib93"
# 1987/88: só as 3 primeiras rodadas, sem tabela (a classificação fica só com o campeão: importar.SO_CAMPEAO)
_POR["1987/88"].incompleta = "jogos incompletos (só as rodadas 1 a 3, sem tabela)"
# 2007/08: a repescagem (o 13º da 1ª divisão com os três 2ºs colocados da 2ª, "Promotion/Relegation Playoff") não é jogo
# da liga: fica fora, como as barragens das outras ligas (NGA1-002, RC5-086)
_POR["2007/08"].trechos = [("lib08", 0, 496)]
_POR["2007/08"].obs = ("a repescagem de julho/agosto (Al-Tahaddi, 13º, com três clubes da 2ª divisão) fica fora: o Al-Tahaddi "
                       "caiu e o Al-Wifaq de Sabratha subiu")
# as outras repescagens contra a 2ª divisão também ficam fora (plano 2.2; LBY1-006)
_POR["2003/04"].trechos = [("lib04", 0, 336)]   # (antes de "Play Off [May 21]")
_POR["2003/04"].obs = ("o play-off de 21/05 (Al-Charara, 12º, 1-1 Al-Shat, da 2ª divisão, 2-4 nos pênaltis) fica fora: o "
                       "Al-Charara caiu e o Al-Shat subiu (\"Promoted: Al-Uruba, Al-Mustaqbal and Al-Shat\")")
_POR["2009/10"].trechos = [("lib2010", 0, 414)]   # (antes de "Promotion/Relegation Playoff")
_POR["2009/10"].obs = ("a repescagem de junho (Al-Olympique, 11º, 1-0 e 2-1 contra o Al-Wahda de Trípoli, da 2ª divisão) "
                       "fica fora: o Al-Olympique ficou; depois todos os rebaixados foram perdoados e a liga passou a 16 "
                       "clubes, com o Al-Wahda (\"later all relegated teams were reprieved and the top level extended to 16 "
                       "clubs\"; \"later Wahda were also promoted\")")
_POR["2021/22"].trechos = [("lib2022", 0, 542)]   # (antes de "Promotion/Relegation Playoff")
_POR["2021/22"].obs = ("a repescagem de junho/julho (Al-Khums e Shabab Al-Jabal contra Al-Thahra e Al-Wefaq de Ajdabiya, da "
                       "2ª divisão) fica fora: \"all clubs remain at former level\"")
# 2017/18: o "2018 CAF Competitions Playoff" de novembro de 2017 (os 4 líderes dos grupos na metade da 1ª fase, em
# mata-mata, pela vaga nos torneios da CAF) não é jogo do campeonato: fica fora (LBY1-005)
_POR["2017/18"].trechos = [("lib2018", 0, 669), ("lib2018", 681, None)]
_POR["2017/18"].obs = ("fica fora o \"2018 CAF Competitions Playoff\" (16 e 25/11/2017: os líderes dos grupos na metade da 1ª "
                       "fase, em mata-mata, pelas vagas nos torneios da CAF; Al-Tahaddi 2-1 Al-Ittihad de Trípoli na final)")
# 1970/71: a tabela final traz três clubes que desistiram, sem jogos (LBY1-011)
_POR["1970/71"].obs = ("Al-Charara, Al-Swihli e Al-Shabab Al-Arabe desistiram (\"Withdrew\" na tabela final, sem jogos): ficam "
                       "fora da classificação")
# 2024/25: depois dos grupos da fase final ("Final Stage"), o "Championship Playoff" entre os 6 primeiros, em turno único
# (na Itália): outra fase
_POR["2024/25"].fases = [(r"^Championship Playoff\b", "Hexagonal final")]   # (6 clubes, com rodadas)
# 1998/99: só os jogos da rodada 10 da 1ª fase. 2000: só parte das rodadas dos grupos
_POR["1998/99"].incompleta = "jogos incompletos (só a rodada 10 da 1ª fase; a classificação é a das tabelas)"
_POR["2000"].incompleta = "jogos incompletos (só parte das rodadas dos grupos; a classificação é a das tabelas)"
# "Al-Ahli" sozinho nos jogos: o da tabela do ano ("[Tripoli]", "[Benghazi]" ao lado da linha); de 2005/06 em diante os
# jogos dizem qual é ("Al-Ahli Tripoli", "Al-Ahli B.")
_POR["1998/99"].nomes = {"Al-Ahli": "Al-Ahli de Benghazi"}   # grupo A, com o "Al-Ahly (Benghazi)" da tabela
for _t in ("2001/02", "2002/03", "2003/04", "2004/05"):
    _POR[_t].nomes = {"Al-Ahli": "Al-Ahli de Trípoli", "Al Ahli": "Al-Ahli de Trípoli"}

# ---------------------------------------------------------------------------------------------------- sistema de pontos
for _x in EDICOES:
    if _x.ano_inicio < 1993:
        _x.sistema = (2, 1, 0)
for _t in ("1987", "1991/92"):   # "NB: 3-2-1 point system"
    _POR[_t].sistema = (3, 2, 1)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula por duas metades: os anos de um ano só da RSSSF ("1987", "2000", "2016", "2021") são "1986/87",
# "1999/00", "2015/16", "2020/21"; o "1966/68" é o "1967/68"
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        rot = {"1966/68": "1967/68"}.get(e.temporada) or (e.temporada if "/" in e.temporada else
                                                           f"{e.ano_inicio - 1}/{e.ano_inicio % 100:02d}")
        e.ogol_id = por_nome.get(rot)


_liga_ogol()
# 2025/26: a página da RSSSF só traz as tabelas (e a final): os jogos vêm do ogol; as tabelas são a conferência. As fases
# do ogol: "1" a "4" são os grupos da 1ª fase, "A" e "B" os grupos 1 e 2 da fase final, "F" a final
_POR["2025/26"].ogol = _POR["2025/26"].ogol_id
_POR["2025/26"].tabelas, _POR["2025/26"].trechos = _POR["2025/26"].trechos, []
_POR["2025/26"].ogol_fases = {**{g: ("", g) for g in "1234"}, "A": ("Fase final", "1"), "B": ("Fase final", "2"),
                              "F": ("Final", "")}
# (o grupo de cada jogo da 1ª fase sai das tabelas da RSSSF: ler_rsssf.GRUPO_PELA_TABELA, LBY1-009)
# 5 jogos sem placar no ogol ("ANU" nos 4 do Al-Soukour, "DA" no Al-Ittihad de Gharyan x Al-Ittihad de Trípoli): o placar
# vem do Soccerway; com eles os 7 clubes fecham com a tabela da RSSSF (LBY1-008)
_POR["2025/26"].soccerway = ("2025-2026", frozenset({"CYw6BfTO", "OYbNxhqL", "MoMVW1e2", "lhfzeEsh", "hUderybn"}))
