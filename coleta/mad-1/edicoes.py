"""Edições do campeonato nacional de Madagascar (mad-1): de 1960 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12/2026, opção A em todas as decisões): o campeonato
nacional desde a independência (26/06/1960), como a lista da RSSSF (tablesm/madagchamp.html, "National Championship"):
62 edições, 61 com campeão e a 2019/20 sem campeão (Pro League abandonada pela Covid-19).
- Ficam de fora: o campeonato regional de Antananarivo de 1935 a 1937 e o nacional de 1956 (era colonial); 1957 a 1959
  e 1964 a 1966 (campeão "not known" na RSSSF; as Wikipédias dão o COSFAP em 1964-66, sem fonte); 1976 e 1984 ("no
  competition"); a Division 2 de 2019 e a Ligue des Champions de 2020 em diante (o 2º nível); a 2026/27.
- 1962 e 1963: a AS Fortior campeã, com a nota da RSSSF ("[*] on occasion of AS Fortior's title 2000 it was reported
  that they also won titles in 1962 and 1963, 27 (?!) years before"). 1969: US Fonctionnaires (RSSSF, Wikipédia pt e
  ogol; as Wikipédias en e fr dão o USCA Foot).
- Até 2019 o campeonato nacional é a fase nacional entre os campeões regionais (Ligue des Champions, THB Champions
  League): entra só ela, com todas as fases e sedes; as ligas regionais (a de Antananarivo, a ALFA de Analamanga, a de
  Vakinankaratra...) ficam de fora. Em 2019, a Phase 1 e a Division 1 (a Division 2, dos 3º a 5º da Phase 1, fica de
  fora). De 2019/20 em diante, a liga nacional (Pro League, Pureplay Football League): conferências e playoffs.
- 2024/25: como a RSSSF, o grupo nacional único (com a 1ª rodada transportada das conferências) e o playoff; as três
  conferências do começo (anuladas) viram nota.

Temporadas: ano civil até 2019 (1999 e 2000 separados: a página madag00 se chama "1999/2000", mas o rótulo da lista é
"2000"); depois, 2019/20, 2021, 2021/22, 2022/23, 2024 (a página se chama "2023/24", mas a liga foi de fevereiro a
julho de 2024), 2024/25 e 2025/26, como a lista da RSSSF.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (madag98, madag99, madag00 ... madag09, madag2010 ...
madag2026). De 1960 a 1997 não há página com a fase nacional (a madag92 só traz a liga de Antananarivo): só o campeão
da lista. trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da fase nacional
(ler_rsssf.secao); linha final None: a copa, as ligas regionais ou outra competição (ler_rsssf.FIM_SEMPRE). O ogol
("Campeonato do Madagáscar") tem os jogos de 2014 em diante (poucos até 2019): 2ª fonte (data e placar), casado em
outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "mad-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da fase nacional numa página de temporada (depois da primeira tabela ou jogo): a copa, as
# ligas regionais ou outra competição (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Provincial|ALFA)\b|Regional (?-i:Champ|League)|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1960", "2019/20", "2024"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, só nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None                                     # (não usado)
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


_FORA = {1964, 1965, 1966, 1976, 1984}
_LISTA = ([str(a) for a in range(1960, 2020) if a not in _FORA]
          + ["2019/20", "2021", "2021/22", "2022/23", "2024", "2024/25", "2025/26"])
# página da temporada (só de 1998 em diante: as de antes não existem ou não têm a fase nacional)
_PAG = {str(a): f"madag{a % 100:02d}" for a in range(1998, 2010)}
_PAG.update({str(a): f"madag{a}" for a in range(2010, 2020)})
_PAG.update({"2019/20": "madag2020", "2021": "madag2021", "2021/22": "madag2022", "2022/23": "madag2023",
             "2024": "madag2024", "2024/25": "madag2025", "2025/26": "madag2026"})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    if a < 2002:
        return "Championnat National"
    if a < 2008:
        return "Ligue des Champions"
    if a < 2019 or t == "2019":
        return "THB Champions League"
    if t in ("2024", "2024/25"):
        return "Pureplay Football League"
    return "Pro League"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ trechos de 1998 a 2002
# a fase nacional de cada página, sem a liga de Antananarivo e as copas (linhas da página)
_TRECHOS = {
    "1998": [("madag98", 12, 16)],     # "Championship Final"
    "1999": [("madag99", 13, 69)],     # "Final Tournament 1999"
    "2000": [("madag00", 157, 166)],   # "Ligue de Champions (national championship playoff)": só a final
    "2001": [("madag01", 106, 130)],   # "Ligue des Champions 2001"
    "2002": [("madag02", 13, 148)],    # "Ligue des Champions"
    # 2024/25: o "Regular Stage" (o grupo nacional único) e o playoff; o "Regional Stage" (as três conferências do começo,
    # anuladas na reorganização) fica de fora
    "2024/25": [("madag2025", 129, None)],
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr

# anos com só parte dos jogos
_INC = "jogos incompletos (só os resultados que a página traz)"
for _t in ("1998", "1999", "2000", "2001"):
    _POR[_t].incompleta = _INC
_POR["1998"].obs = "a página só traz a final da fase nacional (DSA 3-1 AS FTM)"
_POR["1999"].obs = ("a página traz o torneio final incompleto: o grupo A com 3 jogos (o COJI Saifi não compareceu), o "
                    "grupo B com 3 jogos (um abandonado) e 2 sem resultado, e a final (AS Fortior 0-0 DSA, 4-3 nos "
                    "pênaltis)")
_POR["2000"].obs = ("a página só traz a final da fase nacional (\"Ligue de Champions\": AS Fortior 3-2 Club S Namakia, na "
                    "prorrogação) e os eliminados (DSA e SOE); o resto da página é a liga de Antananarivo, abandonada")
_POR["2001"].obs = ("a página só traz o 1º e o 2º de cada grupo (Pool A: AS Adema e AS Jirama de Fianarantsoa; Pool B: SOE "
                    "e AS Fortior), as semifinais e a final (SOE 1-0 AS Adema)")
_POR["1962"].obs = _POR["1963"].obs = (
    "título que a RSSSF marca com dúvida: \"on occasion of AS Fortior's title 2000 it was reported that they also won "
    "titles in 1962 and 1963, 27 (?!) years before\" (as Wikipédias en, fr e pt e o ogol dão o mesmo campeão)")
_POR["1969"].obs = ("campeão US Fonctionnaires, como a RSSSF, a Wikipédia pt e o ogol; as Wikipédias en e fr dão o USCA "
                    "Foot")
_POR["1960"].obs = _POR["1961"].obs = ("campeão só na RSSSF (fonte: o livro \"Football...quand tu nous tiens\", de Bertin "
                                       "Andriamiharinosy e Marius Rasoanaivo, 1989); as Wikipédias e o ogol começam em "
                                       "1962")
_POR["1967"].obs = ("campeão da RSSSF (fonte: o livro de Andriamiharinosy e Rasoanaivo, 1989) e das Wikipédias; o ogol não "
                    "tem a edição")
# 2010: dois empates triplos decididos num "Playoff" de três clubes em turno único (Vondrona F da Phase 1 e Vondrona 2 da
# Phase 2), com tabela própria: é um grupo (o leitor comum voltava à fase de liga na rodada seguinte a um desempate)
_POR["2010"].fases = [(r"^Playoff(\s*\[at [^\]]*\])?\s*$", "Grupo de desempate"),
                      (r"^Group [34]\b", "Segunda fase")]   # (os grupos 3 e 4 da Phase 2, depois do desempate do 2)
_POR["2019"].obs = ("entram a Phase 1 e a Division 1 (a fase final, em turno único); a Division 2 (os 3º a 5º da Phase "
                    "1, o 2º nível) fica de fora")
_POR["2021"].obs = ("os jogos que faltavam nas conferências não foram disputados e ninguém caiu (\"the remaining matches "
                    "were not played and no clubs were relegated\"); o Championship Playoff foi um quadrangular")
_POR["2024/25"].obs = ("as três conferências do começo foram anuladas na reorganização (quatro clubes se recusaram a jogar "
                       "e foram excluídos: 3FB Toliara, ASA Diana, FC Théo e Zanak'Ala FC); entram o grupo nacional único, "
                       "com o 1º jogo de cada clube transportado, e o playoff")
_POR["2025/26"].obs = "o AS Fanalamanga desistiu antes de jogar (\"withdrew\"): a Conferência Norte ficou com 7 clubes"
_POR["2019/20"].cancelada = ("Pro League suspensa em 20/03/2020 (Covid-19) e abandonada em 15/08/2020, sem campeão "
                             "declarado (RSSSF: \"abandoned\"; Wikipédia en: \"Not finished\")")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula as edições até 2008/09 pelas duas metades ("1961/62" é a de 1962); de 2010 em diante pelo ano civil, e
# depois pelos rótulos abaixo (o "2020/21" é a Pro League 2021; o "2026" é a 2025/26). Só as edições com jogos entram.
OGOL_ID: dict[str, int] = {"2014": 88908, "2015": 92614, "2016": 102749, "2017": 120646, "2018": 128869,
                           "2019": 135666, "2021": 154232, "2021/22": 165951, "2022/23": 184217, "2024": 187289,
                           "2024/25": 195587, "2025/26": 214646}


def _liga_ogol() -> None:
    for e in EDICOES:
        e.ogol_id = OGOL_ID.get(e.temporada)


_liga_ogol()
