"""Edições da 1ª divisão de Turks e Caicos (tca-1), uma por título, como na lista de campeões da RSSSF
(tablest/turkscaicoschamp.html). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 27 títulos da lista, de 1999 a
2025/26, cada um uma edição:

- 1999 a National Western Union Football League (a primeira liga); 2000 a liga de 4 clubes; 2001 a Micro Soccer League (jogos
  de menos de 30 minutos, fase de liga e mata-mata); 2002 o Men's Summer Tournament (2 grupos e mata-mata); 2002/03 a Western
  Union FL; 2003/04 a 2008/09 a liga (MFL League em 2004/05 e 2005/06); 2009/10 e 2010/11 a MFL Super4s; 2012 a 2014/15 a
  WIV Provo Premier League; 2016 em diante a Provo Premier League;
- 2014 e 2014/15, 2019 e 2019/20 são temporadas diferentes no mesmo ano civil (os rótulos da lista já as separam);
- de 2019/20 em diante Apertura, Clausura e a final da PPL (um campeão por temporada: os torneios são fases da edição);
  2019/20: o Clausura foi abandonado (covid-19) e o SWA Sharks declarado campeão como vencedor do Apertura;
- 2020/21 não teve campeonato; ficam de fora as copas (President's/Turks Head/PPL Cup, CMBS, Fidelity, FA Cup), o KPMG Provo
  7 Championship de 2001 e o 2026/27, em andamento.

A página de cada temporada traz o ano no título: o número no nome do arquivo não segue um padrão (turkscaicos2015 é 2014/15,
turkscaicos2021 é 2021/22, turkscaicos2023 é 2022/23).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "tca-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(list of champions|list of cup winners|About this document|\d{4}(/\d{2,4})?( \(.*\))?$)")


@dataclass
class Edicao:
    temporada: str
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)
    wiki: str | None = None
    hist: str = ""
    ogol: int | None = None
    espn: tuple[str, str] | None = None
    espn_fases: list[tuple[str, str]] = field(default_factory=list)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    parcial: tuple[str, int, int] | None = None
    incompleta: str = ""
    sem_campeao: str = ""
    liga: str = ""
    pontos_fora: str = ""
    torneios: bool = False

    @property
    def pontos_vitoria(self) -> int:
        """3 por vitória (as tabelas da RSSSF desde 1999)."""
        return 3

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None and self.espn is None


def _e(temporada, ini, fim, trechos, nome, campeao="", obs="", **kw):
    return Edicao(temporada, ini, fim, trechos, nome, campeao, obs, **kw)


def _rsssf():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
    import rsssf_concacaf
    return rsssf_concacaf


@lru_cache(maxsize=None)
def _texto(pagina: str) -> tuple[str, ...]:
    return tuple(l.replace("–", "-") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _nome(t) -> str:
    return f"Campeonato Turco-Caicense {t}"


EDICOES: list[Edicao] = []
_SO_TABELA = "só a tabela final (a página da RSSSF não tem os jogos desta temporada)"

# fim da 1ª divisão na página: o título da competição seguinte (as copas) ou o rodapé
FIM_TCA = (r"^(Cup\s+\d{4}|Turks and Caicos Islands Cup.*|Fidelity Cup.*|FA Cup.*|League Cup|President'?s (\(League\) )?Cup.*|"
           r"Presidents Cup.*|CMBS Cup.*|Turks Head Cup.*|PPL Cup.*|list of champions|list of cup winners|About this document|"
           r"\d{4}(/\d{2,4})?)\s*$")

# temporada -> (página, título do começo, procurar depois da linha)
_PAGINAS: dict[str, tuple[str, str, int]] = {
    "1999": ("turkscaicos99", r"First ever league.*", 8),
    "2000": ("turkscaicos00", r"Turks and Caicos Islands 2000", 6),
    "2001": ("turkscaicos01", r"Micro Soccer League 2001.*", 8),
    "2002": ("turkscaicos02", r"Men's Summer Tournament 2002", 8),
    "2002/03": ("turkscaicos03", r"Western Union Football League 2002/03", 8),
    "2003/04": ("turkscaicos04", r"Turks and Caicos Islands 2003/04", 6),
    "2004/05": ("turkscaicos05", r"MFL League", 8),
    "2005/06": ("turkscaicos06", r"MFL League", 8),
    "2006/07": ("turkscaicos07", r"Turks and Caicos Islands 2006/07", 6),
    "2007/08": ("turkscaicos08", r"Turks and Caicos Islands 2007/08", 6),
    "2008/09": ("turkscaicos09", r"Turks and Caicos Islands 2008/09", 6),
    "2009/10": ("turkscaicos2010", r"MFL Super4s", 15),
    "2010/11": ("turkscaicos2011", r"MFL Super4s", 15),
    "2012": ("turkscaicos2012", r"WIV Provo Premier League 2012", 15),
    "2013": ("turkscaicos2013", r"WIV Provo Premier League 2013", 15),
    "2014": ("turkscaicos2014", r"WIV Provo Premier League 2014", 15),
    "2014/15": ("turkscaicos2015", r"WIV Provo Premier League 2014/15", 15),
    "2016": ("turkscaicos2016", r"Provo Premier League 2016", 15),
    "2017": ("turkscaicos2017", r"Provo Premier League 2017", 15),
    "2018": ("turkscaicos2018", r"Provo Premier League 2018", 13),
    "2019": ("turkscaicos2019", r"Provo Premier League 2019", 15),
    "2019/20": ("turkscaicos2020", r"Provo Premier League 2019/20", 13),
    "2021/22": ("turkscaicos2021", r"Provo Premier League 2021/22", 15),
    "2022/23": ("turkscaicos2023", r"Provo Premier League 2022/23", 15),
    "2023/24": ("turkscaicos2024", r"Provo Premier League 2023/24", 15),
    "2024/25": ("turkscaicos2025", r"Provo Premier League 2024/25", 15),
    "2025/26": ("turkscaicos2026", r"Provo Premier League 2025/26", 15),
}

_NOMES = {"1999": "National Western Union Football League 1999", "2001": "Micro Soccer League 2001",
          "2002": "Men's Summer Tournament 2002", "2002/03": "Western Union Football League 2002/03",
          "2004/05": "MFL League 2004/05", "2005/06": "MFL League 2005/06", "2009/10": "MFL Super4s 2009/10",
          "2010/11": "MFL Super4s 2010/11"}
for _t in ("2012", "2013", "2014", "2014/15"):
    _NOMES[_t] = f"WIV Provo Premier League {_t}"
for _t in ("2016", "2017", "2018", "2019", "2019/20", "2021/22", "2022/23", "2023/24", "2024/25", "2025/26"):
    _NOMES[_t] = f"Provo Premier League {_t}"

for _t, (_pg, _rx, _dep) in _PAGINAS.items():
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    _ini = _linha(_pg, _rx, _dep)
    _f = _fim(_pg, _ini, FIM_TCA)
    _x = _e(_t, _a0, _a1, [(_pg, _ini, _f)], _NOMES.get(_t, _nome(_t)))
    if _t == "2007/08":   # só a tabela final
        _x.trechos, _x.tabelas, _x.obs = [], [(_pg, _ini, _f)], _SO_TABELA
    if _a0 >= 2019 and "/" in _t:   # Apertura e Clausura são fases da temporada
        _x.torneios = True
    EDICOES.append(_x)

next(x for x in EDICOES if x.temporada == "2000").incompleta = (
    "a página tem 9 dos 12 jogos (os outros 3 só com um placar provável entre colchetes) e avisa que a tabela final não fecha "
    "com os resultados conhecidos")
next(x for x in EDICOES if x.temporada == "2005/06").incompleta = (
    "a página tem os jogos e a tabela até a 9ª rodada; os resultados das últimas rodadas não são conhecidos")
