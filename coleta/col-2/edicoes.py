"""Edições da 2ª divisão colombiana (col-2, Categoría Primera B): uma por título da lista da RSSSF (col2champ.html), 37 de
1991 a 2025 (escopo aprovado pelo Guilherme em 02/12/2026). Antes de 1991 não houve 2ª divisão nacional.

1995 foi o torneio de transição; 1995/96 e 1996/97 seguiram o calendário europeu e o Torneo Adecuación de 1997 é edição à
parte; 2021 teve dois torneios (2021-I e 2021-II). Os torneios dentro do ano (Copa Concasa I e II, Torneo I e II, Apertura e
Finalización) são fases da edição anual. A final extra de 2021 (Huila, campeão de 2020, x Quindío, campeão de 2021-I) é fase de
desempate da 2021-I, sem título à parte.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção "Second Level" das páginas anuais da col-1
  (data/coleta/col-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto).
- wiki: chave da página da Wikipédia em espanhol (data/coleta/col-2/wikipedia/es_<chave>.txt, "Primera B <ano> (Colombia)").
  Numa edição com trechos e wiki, a Wikipédia só entra nas fases de `wiki_fases` (as que a página da RSSSF não tem).
- tabelas: trechos da RSSSF lidos só pelas tabelas (conferência e classificação das edições da Wikipédia e das sem jogos).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "col-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_COL1 = RAIZ / "data" / "coleta" / "col-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Topscorers|Top Scorer|Third Level|Third Division|Final Ranking|list of|About this document|\d{4}(/\d{2})?\.$)"


@dataclass
class Edicao:
    temporada: str                      # "1991", "1995/96", "1997", "2021-I"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em col2champ.html ("" = o da lista pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol
    wiki_fases: set[str] | None = None  # com trechos: fases que vêm da Wikipédia (None: nenhuma)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado: o ogol não tem a Primera B)
    espn: tuple[str, str] | None = None  # (não usado: a ESPN não tem a Primera B)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # "Final Ranking" da RSSSF (1991-1998): a ordem oficial da classificação
    torneio: str = ""                   # torneio do ano que é edição à parte (2025-I: "Apertura"): só as fases dele, sem o prefixo
    fases_do_ano: tuple[str, ...] = ()   # com torneio: fases da página sem o prefixo de torneio que entram nesta edição (RC5-136)

    @property
    def pontos_vitoria(self) -> int:
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_CC = "Copa Concasa"
_PROMO = "Desempate da promoção (contra a 1ª divisão)"
EDICOES: list[Edicao] = [
    _e("1991", 1991, 1991, [], f"Primera B 1991 ({_CC})", wiki="1991", tabelas=[("col91", 113, None)]),
    _e("1992", 1992, 1992, [], f"Primera B 1992 ({_CC})", wiki="1992", tabelas=[("col92", 137, None)]),
    _e("1993", 1993, 1993, [], f"Primera B 1993 ({_CC})", tabelas=[("col93", 142, None)]),
    _e("1994", 1994, 1994, [], f"Primera B 1994 ({_CC})", tabelas=[("col94", 148, None)]),
    _e("1995", 1995, 1995, [], f"Primera B 1995 ({_CC})", wiki="1995", tabelas=[("col95", 35, None)],
       fases=[(r"^Promotion Round", "Hexagonal final")],
       obs="torneio de transição para o calendário europeu"),
    _e("1995/96", 1995, 1996, [("col96", 974, 1504)], f"Primera B 1995/96 ({_CC})"),
    _e("1996/97", 1996, 1997, [("col97", 1187, 1517)], f"Primera B 1996/97 ({_CC})"),
    _e("1997", 1997, 1997, [], f"Primera B 1997 – Torneo Adecuación ({_CC})", wiki="1997", tabelas=[("col97", 1537, 1606)],
       obs="Torneo Adecuación: torneio à parte, de transição de volta ao calendário anual"),
    _e("1998", 1998, 1998, [], "Primera B 1998 (Copa Águila)", wiki="1998", tabelas=[("col98", 917, 1004)]),
    _e("1999", 1999, 1999, [], "Primera B 1999", wiki="1999"),
    _e("2000", 2000, 2000, [("col00", 1112, 1703)], "Primera B 2000"),
    _e("2001", 2001, 2001, [("col01", 1108, 1580)], "Primera B 2001"),
    # 2002: "Final Reserves" (América B x Tolima B, a final do torneio de reservas) e "Playoff Promotion" (Alianza Petrolera x
    # Centauros, os melhores clubes da Primera B) são as semifinais; "Final Second Level", a final (Tolima B x Centauros)
    _e("2002", 2002, 2002, [("col02", 1286, 1540)], "Primera B 2002",
       fases=[(r"^Final Reserves", "Semifinal"), (r"^Playoff Promotion", "Semifinal")],
       obs="jogada junto com o Torneo Nacional de Reservas: os times B dos clubes da 1ª entram como reservas; vice o Alianza "
           "Petrolera, finalista da Primera B pela Dimayor (a RSSSF dá o Deportes Tolima B, D-57)"),
    _e("2003", 2003, 2003, [("col03", 1129, 1345)], "Primera B 2003", wiki="2003", wiki_fases={""},
       obs="fase regular pela Wikipédia em espanhol (a página da RSSSF só traz as últimas rodadas)"),
    _e("2004", 2004, 2004, [("col04", 1155, 1304)], "Primera B 2004"),
    _e("2005", 2005, 2005, [("col05", 1150, 1751)], "Primera B 2005"),
    _e("2006", 2006, 2006, [("col06", 861, 1552)], "Primera B 2006"),
    _e("2007", 2007, 2007, [("col07", 979, 1746)], "Primera B 2007 (Copa Premier)"),
    _e("2008", 2008, 2008, [("col08", 1151, 1943)], "Primera B 2008 (Copa Premier)"),
    _e("2009", 2009, 2009, [("col09", 1155, 1952)], "Primera B 2009 (Copa Premier)"),
    _e("2010", 2010, 2010, [("col2010", 1143, 1762)], "Primera B 2010 (Torneo Postobón)", wiki="2010", wiki_fases={_PROMO}),
    _e("2011", 2011, 2011, [("col2011", 222, 398)], "Primera B 2011 (Torneo Postobón)", wiki="2011",
       wiki_fases={"Apertura", "Finalización", _PROMO},
       obs="fase regular e promoção pela Wikipédia em espanhol; o mata-mata de cada torneio e a final do ano pela RSSSF"),
    _e("2012", 2012, 2012, [], "Primera B 2012 (Torneo Postobón)", wiki="2012", tabelas=[("col2012", 194, 357)]),
    *[_e(str(a), a, a, [], f"Primera B {a}", wiki=str(a)) for a in range(2013, 2018)],
    _e("2018", 2018, 2018, [], "Primera B 2018 (Torneo Águila)", wiki="2018", tabelas=[("col2018", 959, 1041)]),
    _e("2019", 2019, 2019, [], "Primera B 2019", wiki="2019"),
    _e("2020", 2020, 2020, [], "Primera B 2020", wiki="2020",
       obs="sem acesso nem rebaixamento pela pandemia; o campeão jogou a final extra com o da 2021-I"),
    _e("2021-I", 2021, 2021, [], "Primera B 2021-I", wiki="2021-I",
       obs="a final extra (Huila, campeão de 2020, x Quindío, campeão da 2021-I) entra como fase de desempate"),
    _e("2021-II", 2021, 2021, [], "Primera B 2021-II", wiki="2021-II"),
    *[_e(str(a), a, a, [], f"Primera B {a}", wiki=str(a)) for a in range(2022, 2025)],
    # D-48 A (04/12/2026, COL2-001): 2025 teve dois campeões (Dimayor e Wikipédia es), como 2021; a grande final não foi jogada
    # porque os dois subiram pela reclassificação. A RSSSF (col2champ) dá só o Jaguares, com o Cúcuta de vice
    _e("2025-I", 2025, 2025, [], "Primera B 2025-I (Torneo Apertura)", wiki="2025", torneio="Apertura",
       campeao_rsssf="Jaguares de Córdoba",
       obs="Torneo Apertura (D-48): campeão Jaguares, vice Patriotas Boyacá; a grande final do ano não foi jogada porque os "
           "dois campeões subiram pela reclassificação"),
    _e("2025-II", 2025, 2025, [], "Primera B 2025-II (Torneo Finalización)", wiki="2025", torneio="Finalización",
       campeao_rsssf="Cúcuta Deportivo",
       obs="Torneo Finalización (D-48): campeão Cúcuta Deportivo, vice Real Cundinamarca; a grande final do ano não foi "
           "jogada porque os dois campeões subiram pela reclassificação"),
    # COL2-003 (D-30): 2026 terminou (08/12/2026); como 2025, um campeão por torneio (Wikipédia es; a RSSSF vai até 2025)
    _e("2026-I", 2026, 2026, [], "Primera B 2026-I (Torneo Apertura)", wiki="2026", torneio="Apertura",
       campeao_rsssf="Envigado",
       obs="Torneo Apertura: campeão Envigado, vice Real Cartagena (Wikipédia em espanhol; a lista da RSSSF vai até 2025)"),
    # RC5-136 (25/12/2026): o repechaje do 2º acesso (Envigado, campeão do Apertura, x Real Cartagena, 2º da reclassificação;
    # es_2026.txt, "Repechaje por el segundo ascenso": 1-0 em 04/12 e 2-0 em 08/12/2026) foi jogado depois do Finalización
    # e vai nesta edição, na fase "Desempate do acesso" (como em 2022)
    _e("2026-II", 2026, 2026, [], "Primera B 2026-II (Torneo Finalización)", wiki="2026", torneio="Finalización",
       fases_do_ano=("Desempate do acesso",), campeao_rsssf="Deportes Quindío",
       obs="Torneo Finalización: campeão Deportes Quindío, vice Boca Juniors de Cali (Wikipédia em espanhol); subiram o "
           "Quindío (1º da reclassificação) e o Real Cartagena (repescagem contra o Envigado, 1-0 e 2-0 para o Real "
           "Cartagena, na fase \"Desempate do acesso\")"),
]
assert len(EDICOES) == 40, len(EDICOES)
_RANKING = {"1991": ("col91", 115, 125), "1992": ("col92", 139, 151), "1993": ("col93", 144, 158), "1994": ("col94", 150, 164),
            "1995": ("col95", 77, 91), "1995/96": ("col96", 1506, 1520), "1996/97": ("col97", 1519, 1535),
            "1997": ("col97", 1608, 1624), "1998": ("col98", 1006, 1022)}
for _ed in EDICOES:
    _ed.ranking = _RANKING.get(_ed.temporada)
