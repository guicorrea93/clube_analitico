"""Edições do 3º nível colombiano (col-3, Categoría Primera C; escopo A, ok do Guilherme em 16/12/2026):

- 1991-2010: uma edição por título da lista da RSSSF (col3champ.html, com o vice), 17 edições, mais 1992 e 2002, "not
  played" na RSSSF, que entram só com o campeão e o vice da Wikipédia em espanhol (D-204 B, 23/12/2026); 2005 fica fora (a
  Wikipédia dá campeão, com um blog local de fonte). 1991 sem acesso; de 1992 a 2002 o campeão subia à Primera B; de 2003 a
  2010, sem acesso. 2000: campeão El Cerrito, sem vice (D-205 B).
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
_ES = 'Wikipédia em espanhol, artigo "Categoría Primera C" (Historial de campeones; data/coleta/col-3/wikipedia/es_historial.txt)'
# D-204 B (23/12/2026, COL3-001): 1992 e 2002, "not played" na RSSSF, entram só com o campeão e o vice da Wikipédia em
# espanhol (imprensa e federação da época; o clube que subiu está na col-2 do ano seguinte). 2005 fica fora (COL3-002: a
# única fonte é um blog local; a Wikipédia dá La Tebaida FC campeão e Ipiales FC vice)
_NAO_RSSSF = {
    1992: ("Deportes Quindío B", "Ferro Club",
           f"a RSSSF dá como não disputado; campeão e vice pela {_ES}, com o El Tiempo de 05/12/1992 (\"En Pereira se "
           "jugará\") e de 04/03/1993 (\"Es increíble!\"); final em Pereira; D-204 B (23/12/2026). O Deportes Quindío B não "
           "podia subir: a ficha foi vendida à Fiorentina de Florencia (El Tiempo, 21/03/1993), que jogou a Primera B 1993"),
    2002: ("Expreso Rojo", "Once Caldas B",
           f"a RSSSF dá como não disputado; campeão e vice pela {_ES}, com a página da Difútbol \"Definidos los finalistas\" "
           "(cópia de 11/12/2002 no archive.org); final em Cali; D-204 B (23/12/2026). O Expreso Rojo subiu: está na Primera "
           "B 2003; foi o último ano com acesso"),
}
# observações por edição: o acesso (COL3-009, artigo da Wikipédia em espanhol, seção Historia: o torneio de 1991 não deu
# acesso; quando o campeão era um time B, a ficha ia para outro clube) e os vices em que a Wikipédia diverge da RSSSF
# (D-205 B, 23/12/2026, COL3-004: sem 3ª fonte, fica o da RSSSF, com a divergência escrita)
_OBS = {
    1991: "sem acesso: o acesso à Primera B começou em 1992 (Wikipédia em espanhol, Historia). Vice: a RSSSF escreve "
          "\"Deportivo Dinastia (Riosucio)\"; a Wikipédia em espanhol dá o Deportes Dinastía \"B\", o time reserva (o "
          "profissional jogava a Primera B de 1991): entra o Deportes Dinastía (reservas) (COL3-005)",
    1993: "o Unión Magdalena B não podia subir: a ficha foi cedida ao Deportivo Samarios, que jogou a Primera B 1994 "
          "(Wikipédia em espanhol, Historia)",
    1996: "o América B não podia subir: a ficha foi comprada pelo Atlético Buenaventura, que jogou a Primera B 1997 (Wikipédia "
          "em espanhol, Historia). Vice: a RSSSF dá o Milán FC (Bogotá); a Wikipédia em espanhol, o Milán F. C. do Valle del "
          "Cauca; fica o da RSSSF (D-205 B)",
    1998: "o América B não podia subir: a ficha foi vendida ao Palmira F. C. (Expreso Palmira), que jogou a Primera B 1999 "
          "(Wikipédia em espanhol, Historia). Vice: a RSSSF dá o Deportivo Junior (Bogotá); a Wikipédia em espanhol, o Junior "
          "\"B\" (Barranquilla); fica o da RSSSF (D-205 B)",
    2000: "campeão El Cerrito (D-205 B, 23/12/2026, COL3-003): a Wikipédia em espanhol dá o El Cerrito F. C., que jogou a "
          "Primera B 2001 (só o campeão subia; RSSSF col01, \"Club Deportivo El Cerrito\"). A RSSSF dá o \"Chicó FC (Bogotá)\" "
          "numa nota de uma página feita antes do fim do torneio (col00: só a 1ª rodada do grupo A da semifinal, \"Group B did "
          "not start yet\"); o Chicó entrou na Primera B comprando a ficha de um clube dela (El Tiempo, 02/03/2001, \"Unión "
          "Meta, fuera de la Primera B\"). Sem vice: a RSSSF dá o Real San Jorge (o mesmo vice de 2001) e a Wikipédia, o "
          "Atlético Bucaramanga \"B\". Sem classificação: os 2 jogos são só o começo de um grupo semifinal",
    2001: "vice: a RSSSF dá o Real San Jorge (Montelíbano), o mesmo de 2000; a Wikipédia em espanhol, o Deportivo Pereira "
          "\"B\"; fica o da RSSSF (D-205 B)",
    2004: "vice: a RSSSF dá o Compensar (Bogotá); a Wikipédia em espanhol, a Escuela Carlos Sarmiento; fica o da RSSSF (D-205 B)",
    2010: "vice: o Uniautónoma (a RSSSF escreve \"Universidad Autónoma del Caribe (Barranquilla)\"); a Wikipédia em espanhol "
          "conta este vice e o de 2026 para o mesmo artigo (Universidad Autónoma Fútbol Club) (COL3-011)",
}
EDICOES: list[Edicao] = []
for _a in [*range(1991, 2005), *range(2006, 2011)]:
    _tr, _tab, _obs, _kw = [], [], _SO, {}
    if _a in _NAO_RSSSF:
        _kw["campeao_rsssf"], _kw["vice"], _obs = _NAO_RSSSF[_a]
    elif _a == 2000:   # um grupo semifinal com 2 jogos (o outro não tinha começado) e o campeão em nota
        _tr, _obs = [("col00", 1721, 1758)], "só o começo do grupo A da semifinal (a página foi feita antes do fim do torneio)"
        _kw["campeao_rsssf"] = "El Cerrito"
    elif _a == 2003:
        _tab, _obs = [("col03", 1349, 1360)], "só a tabela do torneio final (em Manizales)"
    elif _a == 2007:
        _tr, _obs = [("col07", 1746, 1790)], "as tabelas dos grupos e 2 dos 6 jogos do grupo final (em Barranquilla)"
        _kw["fases"] = [(r"^Championship Playoff\b", "Quadrangular final")]   # COL3-006: o grupo final, sem grupo
    if _a in _OBS:
        _obs += "; " + _OBS[_a]
    EDICOES.append(_e(str(_a), _a, _a, _tr, f"{_PRIMERA_C} {_a}", tabelas=_tab,
                      obs=_obs + ("; sem acesso à Primera B de 2003 em diante" if _a == 2003 else ""), **_kw))
# os times dos clubes profissionais na Primera C são os de base: nos jogos a página escreve só o nome do clube ("América",
# "Millonarios"), na tabela com o "B"
_NOMES = {
    "2000": {"Millonarios": "Millonarios (reservas)", "América": "América de Cali (reservas)",
             "Cerrito": "Deportivo El Cerrito", "Corsupia": "Corporación Supía", "Corsupía": "Corporación Supía",
             "CD Supía": "Corporación Supía", "Corpach": "Corpach"},
    "2007": {"Once Caldas": "Once Caldas (reservas)", "Santa Fe": "Independiente Santa Fe (reservas)",
             "Boca Juniors": "Boca Juniors de Soledad",
             # COL3-006 (tabela do grupo A): o Real Cartagena jogava a 1ª divisão de 2007 (col-1): é o time reserva
             "Real Cartagena": "Real Cartagena (reservas)"},
    # COL3-007 (tabela do torneio final): Once Caldas e Millonarios são os times B (a Wikipédia em espanhol dá o "Once Caldas
    # B" campeão e o "Millonarios B" vice); o Expreso Rojo jogava a Primera B de 2003 (col-2, 27 jogos): é o time reserva,
    # como no ven-3 (edicoes._RESERVAS)
    "2003": {"Once Caldas": "Once Caldas (reservas)", "Millonarios": "Millonarios (reservas)",
             "Expreso Rojo": "Expreso Rojo (reservas)"},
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
