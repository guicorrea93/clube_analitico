"""Edições da 2ª divisão equatoriana (ecu-2): o 2º nível de cada época, 1967-2025 (escopo A, ok do Guilherme em 02/12/2026),
uma edição por título da lista da RSSSF (ecua2champ.html, até 2024; 2025 pela Wikipédia em espanhol):
- Segunda División: 1967 (Sierra e Costa, dois campeões), 1968-1970 (só torneios provinciais para definir o acesso), 1973
  e 1983-1988 (anos em que a Serie B foi unificada com a Segunda);
- Serie B: 1971-1972, 1974-1982 e 1989-2025. Quando o ano teve duas etapas com título (1972, 1974, 1976-1982, 1989-1992,
  2005 Apertura e Clausura, 2006), cada etapa é uma edição (Edicao.etapa filtra os jogos e as tabelas dela); de 2007 em
  diante as etapas são fases da edição anual.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção "Serie B"/"Second Level" das páginas anuais da ecu-1
  (data/coleta/ecu-1/rsssf/, só leitura): 2000, 2002-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ecu-2/wikipedia/es_<chave>.txt): jogos de 1971, 1972, 1982
  (parcial), 2012-2025; tabelas (conferência) e, sem jogos, a tabela como classificação (2001, 2011, Segunda 1983-1988);
- tabelas: trechos da RSSSF lidos só pelas tabelas (2011, 2012, 2018).
As páginas da Wikipédia de 1973-2008 têm os moldes de resultados e de tabela vazios: essas edições entram só com o campeão.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ecu-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_ECU1 = RAIZ / "data" / "coleta" / "ecu-1" / "rsssf"
PASTA_URU1 = PASTA_ECU1   # (nome usado pelo leitor copiado da uru-2)
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Segunda Categor[ií]a|Regional Stage|Zonal de Ascenso|Third Level|Tercera|About this document|list of|"
              r"\d{4}\.$)")


@dataclass
class Edicao:
    temporada: str                      # "1967 Sierra", "1972 1ª etapa", "2005 Apertura", "2013"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # campeão como na lista ("" = o da RSSSF pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)
    wiki: str | None = None
    wiki_fases: set[str] | None = None
    hist: str = ""
    ogol: int | None = None
    espn: tuple[str, str] | None = None
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    ranking: tuple[str, int, int] | None = None
    vice: str = ""                      # vice da lista da RSSSF
    so_campeao: bool = False            # sem jogos nem tabela: só o campeão (e o vice)
    so_tabelas: bool = False            # só as tabelas (Wikipédia ou RSSSF): edição sem jogos
    etapa: str | None = None            # etapa com título ("Primera etapa", "Apertura"): só os jogos e tabelas dela

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return self.so_tabelas or self.so_campeao or (not self.trechos and self.wiki is None)


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_SO = "só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios"
_SEG = "Segunda División (2º nível neste ano)"
EDICOES: list[Edicao] = [
    _e("1967 Sierra", 1967, 1967, [], "Segunda División 1967 – Sierra", campeao_rsssf="Deportivo Quito", vice="Politécnico",
       so_campeao=True, obs=f"{_SEG}; zona Sierra; só o campeão e o vice (lista da RSSSF)"),
    _e("1967 Costa", 1967, 1967, [], "Segunda División 1967 – Costa", campeao_rsssf="Everest", vice="Estibadores Navales",
       so_campeao=True, obs=f"{_SEG}; zona Costa; só o campeão e o vice (lista da RSSSF)"),
    *[_e(str(a), a, a, [], f"Segunda División {a}", campeao_rsssf=c, vice=v, so_campeao=True,
         obs=f"{_SEG}; de 1968 a 1974 só torneios provinciais para definir o acesso (RSSSF); só o campeão e o vice")
      for a, c, v in [(1968, "Inecel", "Estibadores Navales"), (1969, "9 de Octubre", "Macará"), (1970, "Brasil", "Olmedo")]],
    _e("1971", 1971, 1971, [], "Serie B 1971", wiki="1971"),
    _e("1972 1ª etapa", 1972, 1972, [], "Serie B 1972 – Primera Etapa", wiki="1972", etapa="Primera etapa"),
    _e("1972 2ª etapa", 1972, 1972, [], "Serie B 1972 – Segunda Etapa", wiki="1972", etapa="Segunda etapa"),
    _e("1973", 1973, 1973, [], "Segunda División 1973", campeao_rsssf="LDU de Quito", vice="Aucas", so_campeao=True,
       obs=f"{_SEG}: a Serie B foi unificada com a Segunda; só o campeão e o vice (lista da RSSSF)"),
]
for _a in (1974, *range(1976, 1983)):
    for _k, _n in ((1, "Primera"), (2, "Segunda")):
        _jogos = _a == 1982
        EDICOES.append(_e(f"{_a} {_k}ª etapa", _a, _a, [], f"Serie B {_a} – {_n} Etapa", wiki=str(_a) if _jogos else None,
                          etapa=f"{_n} etapa" if _jogos else None, so_campeao=not _jogos, obs="" if _jogos else _SO))
    if _a == 1974:
        EDICOES.append(_e("1975", 1975, 1975, [], "Serie B 1975", so_campeao=True, obs=_SO))
EDICOES.sort(key=lambda e: (e.ano_inicio, e.temporada))
for _a, _c, _v in [(1983, "Filanbanco", "Esmeraldas Petrolero"), (1984, "Esmeraldas Petrolero", "Everest"),
                   (1985, "Macará", "Deportivo Cotopaxi"), (1986, "Aucas", "Centro Juvenil"), (1987, "Juventus", "Calvi F.C."),
                   (1988, "Delfín Sporting Club", "LDU de Cuenca")]:
    EDICOES.append(_e(str(_a), _a, _a, [], f"Segunda División {_a}", campeao_rsssf=_c, vice=_v, wiki=f"{_a}-seg", so_tabelas=True,
                      obs=f"{_SEG}: a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final "
                          "(Wikipédia em espanhol, \"Segunda Categoría de Ecuador\"), sem jogos"))
for _a in range(1989, 1993):
    for _k, _n in ((1, "Primera"), (2, "Segunda")):
        EDICOES.append(_e(f"{_a} {_k}ª etapa", _a, _a, [], f"Serie B {_a} – {_n} Etapa", so_campeao=True, obs=_SO))
for _a in range(1993, 2000):
    EDICOES.append(_e(str(_a), _a, _a, [], f"Serie B {_a}", so_campeao=True, obs=_SO))
EDICOES += [
    _e("2000", 2000, 2000, [("ecua00", 493, 826)], "Serie B 2000", wiki="2000", wiki_fases=set()),
    _e("2001", 2001, 2001, [], "Serie B 2001", wiki="2001", so_tabelas=True,
       obs="só a tabela (Wikipédia em espanhol): nenhuma fonte tem os jogos"),
    _e("2002", 2002, 2002, [("ecua02", 490, 864)], "Serie B 2002", wiki="2002", wiki_fases=set()),
    _e("2003", 2003, 2003, [("ecua03", 750, 1141)], "Serie B 2003", wiki="2003", wiki_fases=set()),
    _e("2004", 2004, 2004, [("ecua04", 738, 1213)], "Serie B 2004", wiki="2004", wiki_fases=set()),
    _e("2005 Apertura", 2005, 2005, [("ecua05", 862, 1395)], "Serie B 2005 – Torneo Apertura", etapa="Apertura"),
    _e("2005 Clausura", 2005, 2005, [("ecua05", 862, 1395)], "Serie B 2005 – Torneo Clausura", etapa="Clausura"),
    _e("2006 1ª etapa", 2006, 2006, [("ecua06", 817, 1224)], "Serie B 2006 – Primera Etapa", etapa="Apertura"),
    _e("2006 2ª etapa", 2006, 2006, [("ecua06", 817, 1224)], "Serie B 2006 – Segunda Etapa", etapa="Clausura"),
    _e("2007", 2007, 2007, [("ecua07", 747, 1235)], "Serie B 2007", wiki="2007", wiki_fases=set()),
    _e("2008", 2008, 2008, [("ecua08", 732, 1189)], "Serie B 2008", wiki="2008", wiki_fases=set()),
    _e("2009", 2009, 2009, [("ecua09", 872, 1262)], "Serie B 2009", wiki="2009", wiki_fases=set()),
    _e("2010", 2010, 2010, [("ecua2010", 808, 1289)], "Serie B 2010", wiki="2010", wiki_fases=set()),
    _e("2011", 2011, 2011, [], "Serie B 2011", wiki="2011", so_tabelas=True, tabelas=[("ecua2011", 97, 129)],
       obs="só as tabelas (RSSSF e Wikipédia em espanhol): nenhuma fonte tem os jogos"),
    _e("2012", 2012, 2012, [], "Serie B 2012", wiki="2012", tabelas=[("ecua2012", 100, 152)]),
    *[_e(str(a), a, a, [], f"Serie B {a}", wiki=str(a), tabelas=[("ecua2018", 638, 668)] if a == 2018 else [])
      for a in range(2013, 2027)],   # 2026: ECU2-007 (D-01/D-30: já terminou, em 28/10/2026)
]
assert len(EDICOES) == 76, len(EDICOES)
