"""Edições da 2ª divisão boliviana (bol-2): o 2º nível nacional (escopo A, aprovado pelo Guilherme em 16/12/2026), 38 edições
de 1989 a 2026, uma por título da lista da RSSSF (bolcuphist.html, na pasta da bol-1):

- Copa Simón Bolívar como torneio de acesso (1989-2010 e 2016/17 a 2026; o campeão sobe à 1ª divisão);
- Nacional B (2011/12 a 2015/16), quando a Simón Bolívar não foi disputada.
Antes de 1989 não houve 2º nível nacional (as ligas departamentais eram a base da 1ª; a Copa Simón Bolívar de 1960-1976 foi
o campeonato nacional e está na bol-1). Ficam de fora a Copa Bolivia de 2012-2016 (acesso à Nacional B, o 3º nível) e as
ligas departamentais que as páginas da RSSSF trazem antes da etapa nacional (Primera A, liga de La Paz). 2026 pela
Wikipédia em espanhol (a lista da RSSSF vai até 2025; D-30: a temporada terminou em 05/12/2026).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na etapa nacional das páginas anuais da bol-1
  (data/coleta/bol-1/rsssf/, só leitura);
- wiki: chave da página da Wikipédia em espanhol (data/coleta/bol-2/wikipedia/es_<chave>.txt); wiki_fases "*": a Wikipédia
  é a base e da RSSSF ficam só as fases que ela não tem.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bol-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_BOL1 = RAIZ / "data" / "coleta" / "bol-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Copa Bolivia|Third Level|Tercera Divisi|Primera A|list of|About this document)"


@dataclass
class Edicao:
    temporada: str                      # "1989", "2011/12", "2016/17", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em bolcuphist.html ("" = o da lista pela temporada)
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
    chave_wiki: str = ""                # página da Wikipédia da ficha (campeão, vice, artilheiro)

    @property
    def pontos_vitoria(self) -> int:
        return 3

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


_CSB, _NB = "Copa Simón Bolívar", "Nacional B"
# etapa nacional (Copa Simón Bolívar) nas páginas anuais da RSSSF; as ligas departamentais de antes (2001) e de depois
# (2004, 2006-2009: "Third and Lower Levels", "Regional League of ...") ficam fora do trecho
_TRECHOS = {
    "1998": ("bol98", 761, 823), "1999": ("bol99", 870, 943), "2000": ("bol00", 868, 996), "2001": ("bol01", 892, 999),
    "2002": ("bol02", 890, 988), "2003": ("bol03", 988, 1194), "2004": ("bol04", 1666, 1862), "2005": ("bol05", 961, 1206),
    "2006": ("bol06", 902, 1213), "2007": ("bol07", 927, 1150), "2008": ("bol08", 878, 1068), "2009": ("bol09", 958, 1257),
    "2010": ("bol2010", 1123, 1426),
    "2012/13": ("bol2013", 882, 1056), "2013/14": ("bol2014", 870, 919), "2014/15": ("bol2015", 868, 916),
    "2015/16": ("bol2016", 891, 970),
    "2016/17": ("bol2017", 1350, 1427), "2017": ("bol2017", 1427, 1500), "2018": ("bol2018", 1114, 1204),
    "2019": ("bol2019", 1218, 1309), "2020": ("bol2020", 576, 736), "2021": ("bol2021", 809, 991),
    "2022": ("bol2022", 1100, 1307), "2023": ("bol2023", 1284, 1495),
    "2024": [("bol2024", 1117, 1353), ("bol2024", 1353, 1491)],   # a 1ª etapa (departamental) à parte: FASES_TRECHO
    "2025": ("bol2025", 1310, 1437),
}
# páginas da Wikipédia em espanhol com jogos (2009 em diante)
_WIKI = {"2009": "2009", "2010": "2010", "2011/12": "2011-12", "2012/13": "2012-13", "2013/14": "2013-14",
         "2014/15": "2014-15", "2015/16": "2015-16", "2016/17": "2016-17",
         **{str(a): str(a) for a in range(2017, 2027)}}


def _ed(temporada: str, ini: int, fim: int, nome: str, **kw) -> Edicao:
    v = _TRECHOS.get(temporada)
    trechos = v if isinstance(v, list) else [v] if v else []
    wiki = _WIKI.get(temporada)
    kw.setdefault("obs", "" if trechos or wiki else "só o campeão e o vice (lista da RSSSF)")
    return Edicao(temporada, ini, fim, trechos, nome, wiki=wiki, wiki_fases="*" if trechos and wiki else None,
                  chave_wiki=wiki or "", **kw)


EDICOES: list[Edicao] = [
    *[_ed(str(a), a, a, f"{_CSB} {a}") for a in range(1989, 2011)],
    *[_ed(f"{a}/{(a + 1) % 100:02d}", a, a + 1, f"{_NB} {a}/{(a + 1) % 100:02d}") for a in range(2011, 2016)],
    _ed("2016/17", 2016, 2017, f"{_CSB} 2016/17"),
    _ed("2017", 2017, 2017, f"{_CSB} 2017", obs="torneio curto para o acesso de mais um clube (a 1ª divisão passou a 14 clubes)"),
    *[_ed(str(a), a, a, f"{_CSB} {a}") for a in range(2018, 2026)],
    _ed("2026", 2026, 2026, f"{_CSB} 2026", campeao_rsssf="San Juan",
        obs="campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025; D-30: a temporada terminou em 05/12/2026)"),
]
assert len(EDICOES) == 38, len(EDICOES)
# BOL2-020 (25/12/2026): de 1989 a 1992 o campeão não subiu (Wikipédia es, "Copa Simón Bolívar (ascenso)", lista de
# campeões: "Renunció al ascenso"; o 1º acesso foi o do Real Santa Cruz em 1993, "Primer equipo que ascendió"). Os placares
# das finais que a lista dá (sem data e sem mando) não entram como jogos
for _e in EDICOES:
    if _e.temporada in ("1989", "1990", "1991", "1992"):
        _e.obs += "; o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)"
