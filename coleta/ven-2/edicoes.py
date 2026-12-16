"""Edições da 2ª divisão venezuelana (ven-2, Segunda División, hoje Liga FUTVE 2): o 2º nível de cada época (escopo A,
aprovado pelo Guilherme em 16/12/2026), 48 edições de 1944 a 2026.

- 1944: a "Segunda División 1944" da era amadora (RSSSF, venez43.html: só o campeão, La Salle);
- 1962: o Unión Deportiva Canarias, campeão pela Wikipédia em espanhol (historial do artigo "Segunda División de
  Venezuela"; sem outra fonte e sem detalhe);
- 1979 a 2024: uma edição por título da lista de campeões da RSSSF (venez2champ.html, que diz que 1979 foi a primeira
  edição profissional); 1983, 1995/96 e 1999/00 sem torneio (a Wikipédia dá o Llaneros de Guanare campeão de 1995/96, mas
  o Llaneros jogou a 1ª divisão de 1995/96: página venez96.html da RSSSF; fica a lista da RSSSF);
- 2025 e 2026: pela Wikipédia em espanhol (a lista da RSSSF vai até 2024; D-30: edição terminada entra).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção "Second Level" / "Segunda División A" das páginas
  anuais da ven-1 (data/coleta/ven-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto): 2000/01 a 2010/11.
  A Segunda División B (o 3º nível de 2006/07 a 2011/12) fica de fora.
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ven-2/wikipedia/es_<chave>.txt): 2011/12 a 2026.
- tabelas: trechos da RSSSF lidos só pelas tabelas (1991/92 a 1993/94, edições sem jogos).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ven-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_VEN1 = RAIZ / "data" / "coleta" / "ven-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Topscorers|Top Scorer|Third Level|Aspirantes|Segunda Divisi[oó]n B|Tercera|list of|About this document)"


@dataclass
class Edicao:
    temporada: str                      # "1944", "1986/87", "2015"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em venez2champ.html ("" = o da lista pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol
    wiki_fases: set[str] | None = None  # com trechos: fases que vêm da Wikipédia (None: nenhuma)
    hist: str = ""                      # (não usado)
    ogol: int | None = None             # (não usado)
    espn: tuple[str, str] | None = None  # (não usado: a ESPN não tem a 2ª divisão venezuelana)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)   # trechos lidos só pelas tabelas
    ranking: tuple[str, int, int] | None = None   # (não usado)
    torneio: str = ""                   # (não usado)

    @property
    def pontos_vitoria(self) -> int:
        """2 por vitória até 1994/95; 3 a partir de 1995/96 (como na 1ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


def _t(a: int) -> str:
    return f"{a}/{(a + 1) % 100:02d}"


_SD = "Segunda División"
_SO_CAMPEAO = "só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes"
# trechos da 2ª divisão nas páginas anuais da RSSSF (2000/01 a 2010/11)
_TRECHOS = {2000: ("venez01", 445, 609), 2001: ("venez02", 380, 727), 2002: ("venez03", 561, 957),
            # 2004/05: o 3º nível ("Aspirantes 2004-05 (Third Level)") começa na linha 1401
            # 2005/06: o "Torneo de Ascenso y Permanencia" (linha 1295 em diante) mistura clubes do 3º nível: fora do escopo
            2003: ("venez04", 558, 1093), 2004: ("venez05", 637, 1401), 2005: ("venez06", 627, 1295),
            2006: ("venez07", 630, 1366), 2007: ("venez08", 1096, 1770), 2008: ("venez09", 1150, 1699),
            2009: ("venez2010", 744, 1373), 2010: ("venez2011", 681, 1034)}
EDICOES: list[Edicao] = [
    _e("1944", 1944, 1944, [], f"{_SD} 1944", campeao_rsssf="La Salle",
       obs="era amadora: a RSSSF (venez43.html) só dá o campeão, La Salle"),
    _e("1962", 1962, 1962, [], f"{_SD} 1962", campeao_rsssf="Unión Deportiva Canarias",
       obs="campeão pela Wikipédia em espanhol (historial do artigo \"Segunda División de Venezuela\"), sem outra fonte; a "
           "lista da RSSSF começa em 1979"),
    _e("1979", 1979, 1979, [], f"{_SD} 1979", obs="primeira edição profissional (RSSSF); " + _SO_CAMPEAO),
    *[_e(str(a), a, a, [], f"{_SD} {a}", obs=_SO_CAMPEAO) for a in (1980, 1981, 1982, 1984, 1985, 1986)],
    *[_e(_t(a), a, a + 1, [], f"{_SD} {_t(a)}", obs=_SO_CAMPEAO) for a in range(1986, 1991)],
    _e("1991/92", 1991, 1992, [], f"{_SD} 1991/92", tabelas=[("venez92", 330, 352)],
       obs="só a tabela da liguilla final e o desempate do 2º lugar (RSSSF)"),
    _e("1992/93", 1992, 1993, [], f"{_SD} A 1992/93", tabelas=[("venez93", 330, 360)],
       obs="só as tabelas da primeira fase e da fase final (RSSSF)"),
    _e("1993/94", 1993, 1994, [], f"{_SD} A 1993/94", tabelas=[("venez94", 408, 470)],
       obs="só as tabelas do Torneo Apertura e do Torneo Oficial (RSSSF)"),
    _e("1994/95", 1994, 1995, [], f"{_SD} 1994/95", obs=_SO_CAMPEAO),
    *[_e(_t(a), a, a + 1, [], f"{_SD} {_t(a)}", obs=_SO_CAMPEAO) for a in range(1996, 1999)],
    *[_e(_t(a), a, a + 1, [_TRECHOS[a]], f"{_SD} {_t(a)}") for a in range(2000, 2010)],
    # 2010/11: a página da RSSSF só tem o Apertura (o Clausura e a final ficam no título); eles vêm da Wikipédia
    _e("2010/11", 2010, 2011, [_TRECHOS[2010]], f"{_SD} 2010/11", wiki="2010-11", wiki_fases={"Clausura", "Fase final"},
       obs="Apertura pela RSSSF; Clausura e quadrangular final (\"Serie Final\") pela Wikipédia em espanhol"),
    *[_e(_t(a), a, a + 1, [], f"{_SD} {_t(a)}", wiki=f"{a}-{(a + 1) % 100:02d}") for a in range(2011, 2015)],
    _e("2015", 2015, 2015, [], f"{_SD} 2015 (Torneo de Adecuación)", wiki="2015",
       obs="Torneo de Adecuación: semestre de transição para o calendário anual"),
    *[_e(str(a), a, a, [], f"{_SD} {a}", wiki=str(a)) for a in range(2016, 2025)],
    _e("2025", 2025, 2025, [], "Liga FUTVE 2 2025", wiki="2025", campeao_rsssf="Trujillanos",
       obs="campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2024)"),
    _e("2026", 2026, 2026, [], "Liga FUTVE 2 2026", wiki="2026", campeao_rsssf="Barquisimeto Sport Club",
       obs="campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2024; D-30: a temporada terminou em 06/12/2026)"),
]
assert len(EDICOES) == 48, len(EDICOES)
# time B escrito sem o "B" numa temporada em que o time principal jogava a 1ª divisão (conferido no pacote da ven-1)
_RESERVAS = {"2005/06": {"Trujillanos FC": "Trujillanos (reservas)"},
             "2012/13": {"Mineros de Guayana": "Mineros de Guayana (reservas)"},
             # 2017: o "Atlético Falcón" dos jogos da Wikipédia é o UA Falcón da tabela (o Atlético Falcón de Coro é outro)
             "2017": {"Zamora FC": "Zamora FC (reservas)", "Atlético Falcón": "Unión Atlético Falcón",
                      "Atlético Falcon": "Unión Atlético Falcón"}}
for _ed in EDICOES:
    _ed.nomes.update(_RESERVAS.get(_ed.temporada, {}))
