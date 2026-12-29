"""Edições do 3º nível chileno (chi-3): o 3º nível de cada época (escopo A, aprovado pelo Guilherme em 22/12/2026), 48 edições
de 1981 a 2026.

- Tercera División (1981-2011; Tercera A de 2009 em diante): uma edição por título da lista da RSSSF (chile3champ.html);
  1985 teve dois torneios com campeão (Apertura e Clausura). A "Tercera" de 2012 da lista (Trasandino) já era o 4º nível
  (a Segunda División Profesional foi criada em fevereiro de 2012) e fica de fora;
- Segunda División Profesional (2012 em diante; "Liga de Segunda" em 2026): uma edição por título do historial do artigo
  "Liga de Segunda" da Wikipédia em espanhol, com os torneios de Transición de 2013 e 2017 à parte.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da chi-1
  (data/coleta/chi-1/rsssf/, só leitura): 1981, 1982, 1994-2011;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/chi-3/wikipedia/es_<chave>.txt): a base de 1983-1993 (quase
  só as tabelas) e de 2012 em diante; com trechos, wiki_fases=set(): da Wikipédia só a ficha (campeão, vice).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "chi-3"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_CHI1 = RAIZ / "data" / "coleta" / "chi-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Fourth (Level|Division)|Chile Fourth|Tercera Divisi[oó]n B|Cuarta|list of|About this document)"


@dataclass
class Edicao:
    temporada: str                      # "1981", "1985 Apertura", "2013 Transición", "2013/14"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está na lista ("" = o da lista da RSSSF pela temporada)
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)   # (regex do título, nome da fase), além do padrão
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, quando a regra geral erra nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado; mantido para o código comum)
    wiki: str | None = None             # chave da página da Wikipédia em espanhol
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
        """2 pontos até 1994; 3 a partir de 1995 (como na 1ª e na 2ª divisão)."""
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ini, fim, trechos, nome, **kw):
    return Edicao(temporada, ini, fim, trechos, nome, **kw)


_TD, _SDP = "Tercera División", "Segunda División Profesional"
# seção do 3º nível nas páginas anuais da RSSSF (1981, 1982, 1994-2011); 1996-1998: para antes de "Chile Fourth Level"
_TRECHOS = {
    1981: ("chile81", 1536, 2025), 1982: ("chile82", 1571, 2098), 1994: ("chile94", 756, 864), 1995: ("chile95", 415, 526),
    1996: ("chile96", 1177, 1297), 1997: ("chile97", 926, 1082), 1998: ("chile98", 1002, 1069), 1999: ("chile99", 1373, 2145),
    2000: ("chile00", 1321, 1820), 2001: ("chile01", 1208, 1682), 2002: ("chile02", 2204, 2995), 2003: ("chile03", 2141, 3208),
    2004: ("chile04", 2372, 3531), 2005: ("chile05", 2262, 3232), 2006: ("chile06", 2073, 3678), 2007: ("chile07", 2218, 3318),
    2008: ("chile08", 2334, 3613), 2009: ("chile09", 2443, 2985), 2010: ("chile2010", 2217, 2755), 2011: ("chile2011", 1514, 1771),
}


def _td(a: int) -> Edicao:
    nome = f"{_TD} A {a}" if a >= 2009 else f"{_TD} {a}"
    if a in _TRECHOS:
        return _e(str(a), a, a, [_TRECHOS[a]], nome, wiki=str(a), wiki_fases=set())
    return _e(str(a), a, a, [], nome, wiki=str(a), obs="sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)")


EDICOES: list[Edicao] = [
    *[_td(a) for a in range(1981, 1985)],
    _e("1985 Apertura", 1985, 1985, [], f"{_TD} 1985 (Torneo Apertura)", wiki="1985-A"),
    _e("1985 Clausura", 1985, 1985, [], f"{_TD} 1985 (Torneo Clausura)", wiki="1985-C"),
    *[_td(a) for a in range(1986, 2012)],
    _e("2012", 2012, 2012, [], f"{_SDP} 2012", wiki="2012"),
    _e("2013 Transición", 2013, 2013, [], f"{_SDP} 2013 (Torneo de Transición)", wiki="2013-T"),
    *[_e(f"{a}/{(a + 1) % 100:02d}", a, a + 1, [], f"{_SDP} {a}/{(a + 1) % 100:02d}", wiki=f"{a}-{(a + 1) % 100:02d}")
      for a in range(2013, 2017)],
    _e("2017 Transición", 2017, 2017, [], f"{_SDP} 2017 (Torneo de Transición)", wiki="2017-T"),
    *[_e(str(a), a, a, [], f"{_SDP} {a}", wiki=str(a)) for a in range(2018, 2026)],
    _e("2026", 2026, 2026, [], "Liga de Segunda 2026", wiki="2026",
       obs="a temporada terminou (campeão Trasandino, vice Colchagua; historial e ficha da Wikipédia em espanhol)"),
]
assert len(EDICOES) == 48, len(EDICOES)
_POR = {e.temporada: e for e in EDICOES}
# 2009 e 2010: o "Playoff Tercera A" do começo (clubes da Tercera B pela vaga que sobrou) não é da edição: desempate da vaga,
# fora da campanha; a fase regular volta no "Regular Phase" (2009) e nos grupos (2010); o playoff contra a Tercera B do fim
# de 2009 é o desempate do rebaixamento
_VAGA = [(r"^Playoff Tercera A", "Desempate da vaga"), (r"^Final$", "Desempate da vaga"), (r"^Regular Phase$", ""),
         (r"^(North|South) Group$", ""), (r"^Promotion/Relegation Playoff 3rd/4th", "Desempate do rebaixamento")]
_POR["2009"].fases = [x for x in _VAGA if "North" not in x[0]]   # 2009: "North/South Group" também nos grupos do rebaixamento
# CHI3-017 (25/12/2026): o "Promotion/Relegation Playoff" do fim de 2010 é o Deportes Quilicura (Tercera A) contra o
# Deportes Rengo (Tercera B; "both clubs remain at former level"): não é a promoção contra a 1ª divisão
_POR["2010"].fases = [(r"^Promotion/Relegation Playoff$", "Desempate do acesso e rebaixamento (contra a Tercera B)")] + _VAGA
# 2008: o "Repechaje Phase" (os não classificados à liguilla do título jogam para não cair à Tercera B)
_POR["2008"].fases = [(r"(?i)repechaje", "Grupo do rebaixamento")]
# CHI3-014 (25/12/2026): em 2001 só o Ferroviarios de Victoria joga (grupo Sul; "Ferroviarios (V)" e "Ferroviarios")
_POR["2001"].nomes = {"Ferroviarios": "Ferroviarios de Victoria"}
# CHI3-005 (parte 3b, 25/12/2026): 1997, as "First Phase Finals" (Unión La Calera x Lo Barnechea e U. de Concepción x
# Colchagua, ida e volta; "Semifinales" na Wikipédia es_1997) são mata-mata, não a primeira fase
_POR["1997"].fases = [(r"^First Phase Finals", "Semifinal")]
# CHI3-008: o título de 2024
_POR["2024"].obs = ("o Deportes Melipilla ganhou o desempate do título (0-0, 4-2 nos pênaltis, 31/10/2024), mas foi desafiliado "
                    "em 23/01/2025 pelo Tribunal da ANFP (perdeu o título e 3 pontos): campeão Deportes Concepción "
                    "(Wikipédia em espanhol)")
