"""Edições do 3º nível venezuelano (ven-3): o 3º nível de cada época (escopo A, ok do Guilherme em 22/12/2026), 24 edições
de 1999/00 a 2026:
- Torneo Aspirantes (1999/00 a 2005/06): campeão e vice da lista da RSSSF (venez3champ.html, "Third Level"); jogos só de
  2004/05 e 2005/06 (RSSSF). 2004/05 sem campeão único (cinco campeões de grupo subiram);
- Segunda División B (2006/07 a 2011/12): lista da RSSSF; jogos da RSSSF até 2010/11 e da Wikipédia em espanhol em 2011/12;
- Tercera División (2012/13 em diante; até 2011/12 ela foi o 4º nível, e o "Torneo de Nivelación" do 1º semestre de 2012
  correu junto com a última Segunda B): 2012/13 a 2015 sem campeão (sobe o 1º de cada grupo), jogos da Wikipédia; 2016 a
  2024 com final (lista da RSSSF, "Fourth Level", que segue chamando a Tercera de 4º nível); jogos da Wikipédia (2016-2018)
  e da fase final da RSSSF. 2019, 2023 e 2024: a 1ª fase é de ligas estaduais (amadoras) e fica de fora; entra a fase
  nacional. 2020 a 2022: sem torneio (pandemia). 2025: fora (a lista da Wikipédia repete o campeão e o vice de 2024, sem
  página da temporada). 2026: só o campeão e o vice (lista da Wikipédia).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da ven-1
  (data/coleta/ven-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto);
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ven-3/wikipedia/es_<chave>.txt); nas edições com trechos, só
  as fases de wiki_fases (e as tabelas delas).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ven-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_VEN1 = RAIZ / "data" / "coleta" / "ven-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Fourth Level|Tercera Divisi[oó]n \d{4}/\d{2}|list of|About this document)"


@dataclass
class Edicao:
    temporada: str                      # "1999/00", "2016"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está na lista ("" = o da lista pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol
    wiki_fases: set[str] | None = None  # com trechos: fases que vêm da Wikipédia (None: nenhuma)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado)
    espn: tuple[str, str] | None = None  # (não usado: a ESPN não tem o 3º nível venezuelano)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado)
    torneio: str = ""                   # (não usado)
    sem_campeao: bool = False           # edição sem campeão único (2004/05; Tercera 2012/13 a 2015)
    vice: str = ""                      # vice fora da lista da RSSSF (2026: Wikipédia)
    # (página, linha inicial, linha final, fase): fase dos jogos e tabelas dessas linhas, quando o título não basta (2005/06)
    fase_linhas: list[tuple[str, int, int, str]] = field(default_factory=list)

    @property
    def pontos_vitoria(self) -> int:
        return 3

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


def _t(a: int) -> str:
    return f"{a}/{(a + 1) % 100:02d}"


def _w(a: int) -> str:
    return f"{a}-{(a + 1) % 100:02d}"


_SO_CAMPEAO = "só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes"
_SEM_CAMPEAO = "sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)"
_TRECHOS = {2004: ("venez05", 1401, 1901), 2005: ("venez06", 1516, 1950), 2006: ("venez07", 1366, 1771),
            2007: ("venez08", 1770, 2212), 2008: ("venez09", 1699, 2220), 2009: ("venez2010", 1373, 1844),
            2010: ("venez2011", 1034, 1290)}
_FINAIS = {2016: ("venez2016", 1337, 1395), 2017: ("venez2017", 803, 860), 2018: ("venez2018", 871, 912),
           2019: ("venez2019", 903, 944), 2023: ("venez2023", 534, 580), 2024: ("venez2024", 671, 722)}
EDICOES: list[Edicao] = [
    *[_e(_t(a), a, a + 1, [], f"Torneo Aspirantes {_t(a)}", obs=_SO_CAMPEAO) for a in range(1999, 2004)],
    _e("2004/05", 2004, 2005, [_TRECHOS[2004]], "Torneo Aspirantes 2004/05", sem_campeao=True, obs=_SEM_CAMPEAO),
    # VEN3-001, D-196 A (24/12/2026): o "Torneo de Ascenso y Permanencia" de 2006 (venez06 1295-1511: dois grupos de 6, com
    # os vencedores dos grupos do Aspirantes e os 6 piores do Apertura da 2ª divisão, e a final Zulia FC x Iberoamericano)
    # é a fase final da edição: é ela que dá o título da lista
    _e("2005/06", 2005, 2006, [("venez06", 1295, 1512), _TRECHOS[2005]], "Torneo Aspirantes 2005/06",
       fase_linhas=[("venez06", 1295, 1501, "Fase final")]),
    *[_e(_t(a), a, a + 1, [_TRECHOS[a]], f"Segunda División B {_t(a)}", wiki=_w(a), wiki_fases=set()) for a in range(2006, 2011)],
    _e("2011/12", 2011, 2012, [], "Segunda División B 2011/12", wiki="2011-12"),
    *[_e(_t(a), a, a + 1, [], f"Tercera División {_t(a)}", wiki=_w(a), sem_campeao=True, obs=_SEM_CAMPEAO)
      for a in range(2012, 2015)],
    _e("2015", 2015, 2015, [], "Tercera División 2015 (Torneo de Adecuación)", wiki="2015", sem_campeao=True,
       obs="Torneo de Adecuación: semestre de transição para o calendário anual; " + _SEM_CAMPEAO),
    *[_e(str(a), a, a, [_FINAIS[a]], f"Tercera División {a}", wiki=str(a), wiki_fases=set()) for a in (2016, 2017)],
    # VEN3-002 (24/12/2026): a venez2018 repete a final de 2017 (Madeira Club Lara x Atlético Furrial, 03/12 e 13/12): a de
    # 2018 vem da Wikipédia em espanhol (Alianza Monay 2-1 e 2-1 Ciudad Vinotinto, 25/11 e 02/12/2018, os placares da lista
    # da RSSSF); a edição fica só com a Wikipédia
    _e("2018", 2018, 2018, [], "Tercera División 2018", wiki="2018"),
    *[_e(str(a), a, a, [_FINAIS[a]], f"Tercera División {a}") for a in (2019, 2023, 2024)],
    _e("2026", 2026, 2026, [], "Tercera División 2026", campeao_rsssf="César Maita", vice="HG Sport",
       obs="só o campeão e o vice (lista do artigo \"Tercera División de Venezuela\" da Wikipédia em espanhol; a lista da "
           "RSSSF vai até 2024 e não há página da temporada)"),
]
assert len(EDICOES) == 24, len(EDICOES)
_POR = {e.temporada: e for e in EDICOES}
# 2004/05: a "Final Phase" (grupos por zona, os cinco vencedores sobem) é a segunda fase, depois dos grupos da primeira
_POR["2004/05"].fases = [(r"^Final Phase$", "Segunda fase")]
# 2010/11: a RSSSF só tem o Apertura (com a "Serie Final"); o Clausura e a Serie Final dele vêm da Wikipédia
_POR["2010/11"].wiki_fases = {"Clausura", "Clausura: Fase final"}
# 2016-2018: a fase de grupos (Apertura, Clausura) e os quadrangulares pela Wikipédia; a final pela RSSSF
for _a in ("2016", "2017", "2018"):
    _POR[_a].wiki_fases = {"Apertura", "Clausura", "Quadrangulares finais"} | (set() if _POR[_a].trechos else {"Final"})
    _POR[_a].fases = [(r"^Liguilla$", "Quadrangulares finais")]
# time principal escrito sem o "B" numa temporada em que ele jogava a 1ª ou a 2ª divisão (conferido nos pacotes da ven-1 e da
# ven-2): é o time B
_R = lambda x: f"{x} (reservas)"
_RESERVAS = {
    "2005/06": {"Trujillanos FC": _R("Trujillanos")},
    "2013/14": {"UCV FC": _R("Universidad Central")},
    "2016": {"Monagas SC": _R("Monagas SC")},
    "2017": {"Zulia FC": _R("Zulia FC"), "Yaracuy FC": _R("Yaracuy FC"), "Monagas SC": _R("Monagas SC"),
             "Deportivo La Guaira": _R("Deportivo La Guaira"), "Metropolitanos FC": _R("Metropolitanos"),
             "Carabobo FC": _R("Carabobo FC"), "Deportivo Anzoátegui": _R("Deportivo Anzoátegui")},
    "2018": {"Zulia FC": _R("Zulia FC"), "Deportivo La Guaira": _R("Deportivo La Guaira"), "Caracas FC": _R("Caracas FC")},
}
for _ed in EDICOES:
    _ed.nomes.update(_RESERVAS.get(_ed.temporada, {}))
