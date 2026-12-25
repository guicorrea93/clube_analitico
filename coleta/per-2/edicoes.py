"""Edições da 2ª divisão peruana (per-2): o 2º nível de cada época (escopo A, aprovado pelo Guilherme em 16/12/2026), 103
edições de 1912 a 2026, uma por título da lista de campeões da RSSSF (peru2champ.html):

- Segunda División (1912-1925; sem torneio em 1921), División Intermedia (1926-1934; 1927 sem campeão), Primera División B
  (1936, 1939, 1940) e Segunda División de Lima (1943-1972): ligas de Lima (e Callao), como a lista da RSSSF;
- Segunda División de 1983 a 1987 (1983 "experimental") e a Intermedia de 1984 e 1985 (na lista da Región IX da RSSSF; a
  Wikipédia em espanhol conta esses campeões como da 2ª divisão);
- Segunda Profesional (1988-2018) e Liga2 (2019 em diante), aberta aos clubes de fora de Lima a partir de 2006.
Anos com dois campeões na lista (1949, 1986, 1987): uma edição por campeão ("1949 I" e "1949 II"), como a col-2 fez em
2025 (decisão do Guilherme, 16/12/2026). Ficam de fora a Copa Perú (torneio amador nacional, à parte) e a Región IX de
1973 a 1983 (fase regional da Copa Perú). Sem torneio: 1921, 1927, 1937-1938, 1941-1942 e 1973-1982 (RSSSF; a
Wikipédia dá campeões em 1937, 1938, 1941, 1942 e 1973: ficam anotados).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da per-1
  (data/coleta/per-1/rsssf/, só leitura): 1998 a 2026;
- tabelas: trechos da RSSSF lidos só pelas tabelas (1983, 1993-1997, as Intermedias de 1930 e 1933).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "per-2"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PASTA_PER1 = RAIZ / "data" / "coleta" / "per-1" / "rsssf"
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho numa página (quando a edição não diz a linha final)
FIM_PADRAO = r"^(Copa Per[uú]|Liga ?3|Tercera|list of|About this document)"


@dataclass
class Edicao:
    temporada: str                      # "1912", "1949 I", "1984 Intermedia", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""             # como está em peru2champ.html ("" = o da lista pela temporada)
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
        """2 pontos até 1994; 3 a partir de 1995 (parecer de 23/12/2026, item 8: as tabelas da RSSSF de 1993 e 1994 fecham com
        2 por vitória; a de 1995 com 3). 1933: 3 por vitória, com 2 pelo empate e 1 pela derrota (pontos_jogo; PER2-002)."""
        if self.ano_inicio == 1933:
            return 3
        return 3 if self.ano_inicio >= 1995 else 2

    @property
    def pontos_jogo(self) -> tuple[int, int, int]:
        """Pontos por vitória, empate e derrota: 3-2-1 na Intermedia de 1933 (peru33, PER2-002); senão pv-1-0."""
        return (3, 2, 1) if self.ano_inicio == 1933 else (self.pontos_vitoria, 1, 0)

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None


def _e(temporada, ano, trechos, nome, **kw):
    kw.setdefault("chave_wiki", str(ano))
    return Edicao(temporada, ano, ano, trechos, nome, **kw)


_SD, _SP = "Segunda División", "Segunda Profesional"
_SO = "só o campeão e o vice (lista da RSSSF)"
_SO_C = "só o campeão (lista da RSSSF)"
# (2006, 2009 e 2020: o trecho para antes das ligas regionais da página, a base da Copa Perú: "Liga Distrital de
# Arequipa", "Liga Superior del Departamento de Arequipa")
_TRECHOS = {
    1998: ("peru98", 777, 926), 1999: ("peru99", 1069, 1320), 2000: ("peru00", 1067, 1441), 2001: ("peru01", 913, 1545),
    2002: ("peru02", 879, 1524), 2003: ("peru03", 801, 1276), 2004: ("peru04", 1100, 1491), 2005: ("peru05", 1056, 1454),
    2006: ("peru06", 891, 1298), 2007: ("peru07", 725, 1125), 2008: ("peru08", 1123, 1422), 2009: ("peru09", 1146, 1421),
    2010: ("peru2010", 1080, 1276), 2011: ("peru2011", 701, 932), 2012: ("peru2012", 1175, 1377),
    2013: ("peru2013", 1208, 1547), 2014: ("peru2014", 1284, 1717), 2015: ("peru2015", 1324, 1591),
    2016: ("peru2016", 1238, 1678), 2017: ("peru2017", 1241, 1701), 2018: ("peru2018", 1259, 1712),
    2019: ("peru2019", 1336, 1655), 2020: ("peru2020", 1000, 1137), 2021: ("peru2021", 962, 1331),
    2022: ("peru2022", 1125, 1525), 2023: ("peru2023", 1118, 1549), 2024: ("peru2024", 961, 1583),
    2025: ("peru2025", 1122, 1608), 2026: ("peru2026", 1202, 1752),
}
# PER2-015 (24/12/2026): em 2025 a "Second Stage" tem dois grupos do título ("Championship Group A/B") e o do
# rebaixamento; os jogos dos três vêm juntos depois da tabela do "Relegation Group" (importar.fase_pela_tabela)
_FASES_ED = {"2025": [(r"^Championship Group", "Segunda fase")]}
_TABELAS = {1930: ("peru30", 146, 186), 1933: ("peru33", 154, 192), 1983: ("peru83", 492, 521), 1993: ("peru93", 544, 580),
            1994: ("peru94", 522, 555), 1995: ("peru95", 534, 572), 1996: ("peru96", 386, 414), 1997: ("peru97", 399, 425)}


def _ed(ano: int, nome: str, **kw) -> Edicao:
    tabs = [_TABELAS[ano]] if ano in _TABELAS else []
    trechos = [_TRECHOS[ano]] if ano in _TRECHOS else []
    obs = kw.pop("obs", "" if trechos else ("só as tabelas (RSSSF)" if tabs else _SO))
    return _e(str(ano), ano, trechos, nome, tabelas=tabs, obs=obs, **kw)


EDICOES: list[Edicao] = [
    *[_ed(a, f"{_SD} {a}") for a in range(1912, 1926) if a != 1921],
    *[_ed(a, f"División Intermedia {a}") for a in range(1926, 1935) if a != 1927],
    *[_ed(a, f"Primera División B {a}", obs=_SO_C) for a in (1936, 1939, 1940)],
    *[_ed(a, f"{_SD} {a}", obs=_SO_C) for a in range(1943, 1949)],
    _e("1949 I", 1949, [], f"{_SD} 1949", chave_wiki="-", obs="dois campeões na lista da RSSSF (Ciclista Lima e Jorge Chávez): uma edição "
                                                "por campeão; a Wikipédia em espanhol dá só o Jorge Chávez"),
    _e("1949 II", 1949, [], f"{_SD} 1949", chave_wiki="-", obs="dois campeões na lista da RSSSF (Ciclista Lima e Jorge Chávez): uma edição "
                                                 "por campeão; a Wikipédia em espanhol dá só o Jorge Chávez"),
    *[_ed(a, f"{_SD} {a}", obs=_SO_C) for a in range(1950, 1973)],
    _ed(1983, f"{_SD} 1983 (experimental)"),
    _ed(1984, f"{_SD} 1984", obs=_SO_C),
    _e("1984 Intermedia", 1984, [], "Intermedia 1984 (Intermedia A Metropolitano)", chave_wiki="",
       obs="a Intermedia de 1984, na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão como da 2ª divisão"),
    _ed(1985, f"{_SD} 1985", obs=_SO_C),
    _e("1985 Intermedia", 1985, [], "Intermedia 1985", chave_wiki="",
       obs="a Intermedia de 1985, na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão como da 2ª divisão"),
    *[_e(f"{a} {r}", a, [], f"{_SD} {a}", chave_wiki="-", obs=f"dois campeões na lista da RSSSF: uma edição por campeão")
      for a in (1986, 1987) for r in ("I", "II")],
    *[_ed(a, f"{_SP} {a}") for a in range(1988, 2019)],
    *[_ed(a, f"Liga2 {a}") for a in range(2019, 2027)],
]
assert len(EDICOES) == 103, len(EDICOES)
for _x in EDICOES:
    _x.fases = _FASES_ED.get(_x.temporada, _x.fases)
# (chave_wiki "-": os anos com dois campeões não usam a ficha da Wikipédia, que dá um campeão só e o outro de vice)
