"""Edições do 3º nível peruano (per-3): o 3º nível de cada época (escopo A, aprovado pelo Guilherme em 22/12/2026), 20
edições de 2006 a 2026:
- Copa Perú (2006-2024; 2020 sem torneio): o 3º nível desde que a Segunda División virou nacional (2006); o campeão sobe à
  1ª divisão e o vice, à 2ª. Só as etapas nacionais organizadas pela federação (Etapa Regional e Etapa Nacional); as etapas
  distrital, provincial e departamental (centenas de clubes amadores por ano) ficam de fora. Uma edição por título da lista
  da RSSSF (perucuphist.html);
- Liga 3 (2025 em diante): o 3º nível oficial (a Copa Perú vira o 4º).
A Copa Perú de 1967 a 2005 (rota de acesso paralela à Segunda de Lima) e de 2025 em diante (4º nível) fica para uma
competição à parte.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]: as páginas da Copa Perú de 2006 a 2009 (copaperu06.html a
  copaperu09.html, em data/coleta/per-3/rsssf/) e a seção da Copa Perú / Liga 3 das páginas anuais da per-1
  (data/coleta/per-1/rsssf/, só leitura) de 2010 em diante;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/per-3/wikipedia/es_<chave>.txt): a ficha (campeão, vice) e,
  em 2024, os jogos da Etapa Nacional (a RSSSF dá a primeira fase só com a tabela e o mata-mata numa forma que o leitor não
  lê).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "per-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_PER1 = RAIZ / "data" / "coleta" / "per-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Liga (Distrital|de )|Torneo Promoci|Copa del Inca|list of|About this document)"


@dataclass
class Edicao:
    temporada: str                      # "2006", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em perucuphist.html ("" = o da lista pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol (jogos)
    wiki_fases: set[str] | str | None = None   # com trechos: fases que vêm da Wikipédia ("*": todas as que ela tem)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado)
    espn: tuple[str, str] | None = None  # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado)
    torneio: str = ""                   # (não usado)
    chave_wiki: str = ""                # página da Wikipédia da ficha (campeão, vice, artilheiro), quando não é a temporada

    @property
    def pontos_vitoria(self) -> int:
        return 3

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


# seção da Copa Perú nas páginas anuais da per-1 (2010 em diante; para antes das ligas de Arequipa e do torneio de reservas)
_TRECHOS = {2010: ("peru2010", 1276, 1341), 2011: ("peru2011", 932, 1357), 2012: ("peru2012", 1377, 1427),
            2013: ("peru2013", 1547, 1586), 2014: ("peru2014", 1717, 1763), 2015: ("peru2015", 1591, 1706),
            2016: ("peru2016", 1678, 1813), 2017: ("peru2017", 1701, 1841), 2018: ("peru2018", 1712, 1871),
            2019: ("peru2019", 1655, 1826), 2021: ("peru2021", 1331, 1568), 2022: ("peru2022", 1525, 1675),
            2023: ("peru2023", 1549, 1665)}
# títulos de fase próprios de uma edição
_FASES = {
    2008: [(r"^Final \(played in Lima\)", "Fase final")],   # a "Final" de 2008 é um quadrangular
    2012: [(r"^Pre-Semifinal", "Pré-semifinal")],   # o jogo extra U.T.C. x Alfred Nobel (nota 2 da página)
    2016: [(r"^Final \(National Stadium", "Fase final")],   # a "Final" de 2016 é um quadrangular
    2018: [(r"^Liguilla of Promotion", "Liguilla da promoção")],   # contra clubes da Liga 2: fica de fora
    2019: [(r"^Liguilla of Promotion", "Liguilla da promoção")],
    2021: [(r"^Phase 2\b", "Segunda fase"), (r"^Phase 3\b", "Terceira fase"), (r"^Phase 4\b", "Liguilla nacional"),
           (r"^Preliminary$", "Fase preliminar dos playoffs"), (r"^FINAL$", "Final")],
}
EDICOES: list[Edicao] = [
    *[_e(str(a), a, a, [(f"copaperu{a % 100:02d}", 0, None)], f"Copa Perú {a}", chave_wiki=str(a), fases=_FASES.get(a, []))
      for a in range(2006, 2010)],
    *[_e(str(a), a, a, [_TRECHOS[a]], f"Copa Perú {a}", chave_wiki=str(a), fases=_FASES.get(a, []))
      for a in [*range(2010, 2020), 2021, 2022]],
    # 2023 e 2024: a Wikipédia (a RSSSF de 2023 não tem um jogo dos dezesseis avos; a de 2024 não tem a Copa Perú)
    # (em 2024 há dois "Deportivo Municipal" na página, o de Vice e o de Pangoa: explicacoes.CORRIGE, pelo link de cada jogo)
    *[_e(str(a), a, a, [], f"Copa Perú {a}", wiki=str(a)) for a in (2023, 2024)],
    # 2025: a "Requalification" (o vice da Liga 3 contra o vice da Copa Perú, pela vaga na Liga 2) fica como desempate
    _e("2025", 2025, 2025, [("peru2025", 1608, 2376)], "Liga 3 2025", chave_wiki="2025",
       fases=[(r"^Requalification", "Desempate do acesso")]),
    # 2026: a página da RSSSF ainda não tem os play-offs ("?  -  ?") e tem 44 dos jogos da segunda fase (a Wikipédia, 47): a
    # segunda fase, as quartas, as semifinais e a final vêm da Wikipédia
    # (a "Tradición Copera 2026", da linha 2541 em diante, é outro torneio, da LINFA: fica de fora)
    _e("2026", 2026, 2026, [("peru2026", 1752, 2541)], "Liga 3 2026", chave_wiki="2026", wiki="2026",
       wiki_fases={"Liguillas", "Quartas de final", "Semifinal", "Final"}),
]
assert len(EDICOES) == 20, len(EDICOES)
