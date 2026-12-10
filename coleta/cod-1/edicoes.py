"""Edições do campeonato nacional da RD Congo (cod-1): de 1964 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 02/12/2026, aprovada pelo Guilherme; registrada em coleta/comum-africa/COMECE-AQUI.md): o campeonato
nacional desde a independência, nos dois formatos que a RSSSF, o ogol e os clubes contam juntos (o TP Mazembe soma os
títulos de 1966 e 1967 aos da LINAFOOT):
- 1964 a 1989 e 1992 a 1997: a "Coupe du Congo/Zaïre" entre os campeões das ligas regionais (mata-mata ou mini-grupos);
- 1990, 1991 e 1998 em diante: a liga nacional (LINAFOOT, "Division Une" em 2012 e 2013).
1969 e 1970 (torneios não terminados) e 2022/23 (abandonado) ficam sem campeão. Ficam de fora as ligas da era colonial,
o torneio da ARSC (1958), a copa nacional atual (a Coupe du Congo de hoje), as ligas regionais e provinciais (que entram
nas páginas como classificação) e as divisões de baixo.

Temporadas como na lista da RSSSF: ano civil até 2005 (com 1967/68 e 1972/73), duas metades de 2005/06 a 2008/09, ano
civil de 2010 a 2013 e duas metades de 2013/14 em diante (a lista chama 2013/14 de "2014").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] com a parte da página que é o campeonato nacional (as páginas
  trazem também as ligas regionais, as copas e as divisões de baixo); linha final None: FIM_PADRAO.
- tabelas, parcial: anos em que a página só tem a tabela ou os primeiros colocados.
- ogol: o calendário do ogol (campeonato-da-rep-dem-congo), quando a RSSSF não tem os jogos.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cod-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho do campeonato nacional numa página de temporada: a copa, as ligas regionais e provinciais
# ou outra divisão (os nomes não ignoram maiúsculas: notas corridas os citam)
FIM_PADRAO = (r"^(?![\d\s])(?:[^\[(]*\b(?-i:Coupe du (Congo|Za[iï]re)|Super ?Coupe|Ligue 2|Division 2|Tournois? "
              r"Qualificatifs|Tournoi de la Mont[ée]e|National Cup|Independence Cup|Super Cup)\b|(?-i:EPF-?KIN|Kinshasa "
              r"(league|League|20\d\d)|KINSHASA LEAGUE|Regional and|regional and|Cup Tournaments|Cup Semifinals|Jeux "
              r"(Congolais|Za[iï]rois)|Congolese Games)|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1964", "1967/68", "2025/26"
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
    hist: str = ""                                                # (não usado na RD Congo)
    ogol: int | None = None
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (conferência)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = (["1964", "1965", "1966", "1967/68", "1968", "1969", "1970", "1971", "1972/73"]
          + [str(a) for a in range(1973, 2006)] + ["2005/06", "2006/07", "2007/08", "2008/09"]
          + [str(a) for a in range(2010, 2014)] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2013, 2026)])

# trecho do campeonato nacional em cada página: (página, linha inicial, linha final ou None = FIM_PADRAO)
_TRECHO: dict[str, list[tuple[str, int, int | None]]] = {
    "1964": [("zaire64", 12, 24)], "1966": [("zaire66", 12, 46)], "1967/68": [("zaire67", 12, 53)],
    "1968": [("zaire68", 12, 68)], "1969": [("zaire69", 12, 28)], "1970": [("zaire70", 12, 37)],
    "1971": [("zaire71", 12, 24)], "1972/73": [("zaire72", 12, 25)], "1974": [("zaire74", 12, 25)],
    "1984": [("zaire84", 12, 30)], "1988": [("zaire88", 12, 20)], "1994": [("zaire94", 12, 32)],
    "1997": [("zaire97", 14, 25)], "1998": [("zaire98", 12, 121)], "1999": [("zaire99", 12, 35), ("zaire99", 48, 58)],
    "2000": [("zaire00", 110, 223)], "2001": [("zaire01", 12, 186)], "2002": [("zaire02", 12, 144)],
    "2003": [("zaire03", 12, 191)], "2004": [("zaire04", 12, 248)], "2005": [("zaire05", 45, 290)],
    # 2005/06: até a tabela final do torneio (depois vêm o jogo da Uniffac e a liga de Kinshasa)
    "2005/06": [("zaire06", 41, 311)], "2006/07": [("zaire07", 58, None)], "2007/08": [("zaire08", 56, None)],
    "2008/09": [("zaire09", 47, None)], "2010": [("zaire2010", 23, None)], "2011": [("zaire2011", 19, 263)],
    "2012": [("zaire2012", 21, 408)], "2013": [("zaire2013", 19, 266)], "2013/14": [("zaire2014", 21, 421)],
}
# 2014/15 em diante: a seção "Linafoot AAAA/AA" depois do índice do topo da página
for _a, _ini in zip(range(2015, 2027), (21, 22, 22, 20, 22, 20, 22, 20, 21, 21, 19, 19)):
    _TRECHO[f"{_a - 1}/{_a % 100:02d}"] = [(f"zaire{_a}", _ini, None)]


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[5:]) if "/" in t else a0
    return Edicao(t, a0, a1, list(_TRECHO.get(t, [])), "Championnat national (LINAFOOT)" if a0 >= 1998 or a0 in
                  (1990, 1991) else "Championnat national (Coupe du Congo/Zaïre)")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1965: só a classificação da fase final (três clubes, sem números); 1990: a tabela sem gols (jogos, V, E, D, pontos)
_POR["1965"].parcial, _POR["1965"].obs = ("zaire65", 16, 21), "a RSSSF só traz a ordem da fase final"
_POR["1990"].parcial, _POR["1990"].obs = ("zaire90", 15, 33), "a RSSSF só traz a tabela sem os gols"
# 1969, 1970 e 2022/23 sem campeão
_POR["1969"].cancelada = ("não terminado: a volta da final (TP Englebert x CS Imana) foi cancelada pelo Conselho "
                          "Executivo Nacional e o título não foi dado")
_POR["1970"].cancelada = ("não terminado: o torneio final, anulado e jogado de novo em Kisangani, não acabou e o título "
                          "não foi dado")
_POR["2022/23"].cancelada = "abandonado, sem campeão"

# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol só tem jogos de 1964 (a final) e de 2017/18 a 2025/26 (sem 2024/25); ligado pelo id da edição (conferência)
_OGOL = {"1964": 90404, "2017/18": 125366, "2018/19": 135654, "2019/20": 159105, "2020/21": 159621, "2021/22": 159626,
         "2022/23": 179118, "2023/24": 179114, "2025/26": 216418}
for _t, _i in _OGOL.items():
    _POR[_t].ogol_id = _i

# ---------------------------------------------------------------------------------------------------- sistema de pontos
# 2 pontos por vitória até 1994 (a tabela de 1990 conta 2); 3 desde 1995 (como a CAF)
for _x in EDICOES:
    if _x.ano_inicio <= 1994:
        _x.sistema = (2, 1, 0)

# ------------------------------------------------------------------------------------------------------------- fases
# anos da copa (até 1997): rodadas de qualificação em mata-mata, quartas, semifinais e o mini-grupo ou a final
_FASES_COPA = [(r"^(Qualifying Tournament|Round \d|Preliminary Round)", "Eliminatórias"),
               (r"^Quarter-?finals?", "Quartas de final"), (r"^Semi-?finals?", "Semifinal"),
               (r"^(Final (phase|Ranking|Tournament|Round)|Phase finale)", "Fase final")]
for _x in EDICOES:
    if _x.ano_inicio <= 1997:
        _x.fases = _FASES_COPA + _x.fases

# 2019/20: depois da tabela final, a página repete os jogos de 9 a 15 de março e dá duas tabelas que não valem
_POR["2019/20"].trechos = [("zaire2020", 20, 578)]
_POR["2019/20"].obs = ("abandonado em 13/05/2020 (Covid-19); a tabela de 16/03 é a final e o TP Mazembe foi declarado "
                       "campeão")
# 2003: 1ª fase em três poules regionais; a 2ª fase (turno e returno) dá o campeão
_POR["2003"].fases = [(r"^Second Stage", "Fase final")] + _POR["2003"].fases

# LINAFOOT (1998 em diante): fase preliminar em mata-mata, 1ª fase em grupos, 2ª fase e fase final (ou "Super 8",
# "Championship Playoff"); os títulos mudam de ano para ano
_FASES_LINAFOOT = [
    (r"^((LINAFOOT )?Final Stage|Final Phase|Second Group Phase|National Champions Playoff|Playoff Stage|Super ?(8|Eight|Ligue)|"
     r"LINAFOOT Final Tournament)",
     "Fase final"),
    (r"^(Second Stage|Second Phase|Phase Qualificative|Qualificative Phase)", "Segunda fase"),
    (r"^(Preliminary Round|First Stage \(preliminary|Phase Eliminatoire|First Stage \(Phase Eliminatoire)", "Eliminatórias"),
    (r"^(First (Group )?Phase|Intra-?Pools|Qualifying Phase|Qualifications)", ""),
    (r"^Semi-?finals?", "Semifinal"),
]
for _x in EDICOES:
    if _x.ano_inicio >= 1998:
        _x.fases = _FASES_LINAFOOT + _x.fases
# 2010: três fases (índice da página: "Qualifying Phase | Second Group Phase | Final Phase"): a 1ª em 6 grupos regionais
# ("Kinshasa Group"...), a 2ª em grupos A e B e a fase final (COD1-004)
# 2007/08: o jogo de classificação de Katanga (2/12) é da eliminatória; a "Qualifying Round (Second Stage)" (6 mini-grupos)
# é a 2ª fase (o título começa com "Qualifying" e não era reconhecido)
_POR["2007/08"].fases = [(r"^Qualifying Match Katanga", "Eliminatórias"),
                         (r"^Qualifying Round \(Second Stage\)", "Segunda fase")] + _POR["2007/08"].fases
# 1998: o torneio regional de classificação ("Final Regional Qualification Tournament") é a eliminatória, não a final
# (COD1-002); o padrão "^Final" das fases pegava o título
_POR["1998"].fases = [(r"^Final Regional Qualification", "Eliminatórias")] + _POR["1998"].fases
_POR["2010"].fases = [(r"^Qualifying Phase", ""), (r"^Second Group Phase", "Segunda fase"),
                      (r"^Final Phase", "Fase final")]

# 2001: a 1ª fase ("Intra-Pools") só com os resultados conhecidos
_POR["2001"].incompleta = "jogos incompletos (a 1ª fase só com os resultados conhecidos)"
# 1999: só parte da qualificação e o playoff final (a página não tem os outros jogos)
_POR["1999"].incompleta = "jogos incompletos (parte da qualificação e o playoff final)"
