"""Edições do 3º nível colombiano (col-3, Categoría Primera C; escopo A, ok do Guilherme em 16/12/2026):

- 1991-2010: uma edição por título da lista da RSSSF (col3champ.html, com o vice), 17 edições; 1992, 2002 e 2005 "not
  played" na RSSSF (a Wikipédia em espanhol dá campeão nos três anos, com o El Tiempo como fonte: não entram, como na per-2;
  ficam na lista de pendências). Até 2002 o campeão subia à Primera B; de 2003 a 2010, sem acesso.
- 2021-2026: a Primera C de volta, nacional e amadora, sem acesso (cerca de 200 clubes por ano): só o campeão e o vice, pela
  ficha da página de cada temporada da Wikipédia em espanhol (D-30 em 2026). De 2027 em diante vira a Primera C1.
Os jogos: só os que a RSSSF traz no 3º nível das páginas anuais da col-1 (data/coleta/col-1/rsssf/, só leitura): 2 jogos e
a tabela de um grupo semifinal de 2000 (o outro não tinha começado), a tabela final de 2003 e 2 jogos com as tabelas de 2007.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "col-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_COL1 = RAIZ / "data" / "coleta" / "col-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Topscorers|Top Scorer|Final Ranking|list of|About this document|\d{4}(/\d{2})?\.$)"


@dataclass
class Edicao:
    temporada: str                      # "1991", "2021"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em col3champ.html ("" = o da lista pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # (não usado: a Wikipédia só dá a ficha, em campeoes_wiki.py)
    wiki_fases: set[str] | None = None  # (não usado)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado)
    espn: tuple[str, str] | None = None  # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado)
    torneio: str = ""                   # (não usado)
    vice: str = ""                      # vice quando não vem da lista da RSSSF (2021-2026: a ficha da Wikipédia)

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_SO = "só o campeão e o vice (lista da RSSSF)"
_PRIMERA_C = "Categoría Primera C"
EDICOES: list[Edicao] = []
for _a in [1991, *range(1993, 2002), 2003, 2004, *range(2006, 2011)]:
    _tr, _tab, _obs = [], [], _SO
    if _a == 2000:   # um grupo semifinal com 2 jogos (o outro não tinha começado) e o campeão em nota
        _tr, _obs = [("col00", 1721, 1758)], "só o começo do grupo A da semifinal (a página foi feita antes do fim do torneio)"
    elif _a == 2003:
        _tab, _obs = [("col03", 1349, 1360)], "só a tabela do torneio final (em Manizales)"
    elif _a == 2007:
        _tr, _obs = [("col07", 1746, 1790)], "as tabelas dos grupos e 2 dos 6 jogos do grupo final (em Barranquilla)"
    EDICOES.append(_e(str(_a), _a, _a, _tr, f"{_PRIMERA_C} {_a}", tabelas=_tab,
                      obs=_obs + ("; sem acesso à Primera B de 2003 em diante" if _a == 2003 else "")))
# os times dos clubes profissionais na Primera C são os de base: nos jogos a página escreve só o nome do clube ("América",
# "Millonarios"), na tabela com o "B"
_NOMES = {
    "2000": {"Millonarios": "Millonarios (reservas)", "América": "América de Cali (reservas)",
             "Cerrito": "Deportivo El Cerrito", "Corsupia": "Corporación Supía", "Corsupía": "Corporación Supía",
             "CD Supía": "Corporación Supía", "Corpach": "Corpach"},
    "2007": {"Once Caldas": "Once Caldas (reservas)", "Santa Fe": "Independiente Santa Fe (reservas)",
             "Boca Juniors": "Boca Juniors de Soledad"},
}
for _x in EDICOES:
    _x.nomes = _NOMES.get(_x.temporada, {})
_WIKI = {2021: ("Filipenses", "Unión Pacífico Sur"), 2022: ("Total Soccer", "Equipo Azul"),
         2023: ("Total Soccer", "Ciamen F. C."), 2024: ("Equipo Azul", 'Tigres "B"'), 2025: ("Equipo Azul", "La Cantera"),
         2026: ("Equipo Azul", "Uniautónoma")}
for _a, (_c, _v) in _WIKI.items():
    EDICOES.append(_e(str(_a), _a, _a, [], f"{_PRIMERA_C} {_a}", campeao_rsssf=_c, vice=_v,
                      obs="torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da "
                          "Wikipédia em espanhol" + ("; D-30: terminou em 2026" if _a == 2026 else "")))
