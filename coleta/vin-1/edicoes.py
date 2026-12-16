"""Edições da 1ª divisão de São Vicente e Granadinas (vin-1), uma por título do campeonato nacional de clubes, como na lista
da RSSSF (tabless/stvinchamp.html, "National Club Championship", 17 títulos de 1961 a 2026). Escopo aprovado pelo Guilherme
em 16/12/2026 (opção A):

- os 17 títulos e os dois campeonatos abandonados (2007/08 e 2020/21), com os jogos da página e sem campeão;
- 1961, 2012 e 2014/15 só com o campeão (sem página, ou a página só diz o campeão); "not known" e "not held" sem edição;
- de cada página só o campeonato nacional (Premier Division; 1998/99 o "Hairoun Club Championship"; 2003/04 a "System 3
  National League", que a lista dá ao Hope International); os campeonatos regionais, a 1ª e a 2ª divisões e as copas ficam
  de fora.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "vin-1"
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
        """3 por vitória."""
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
    return tuple(l.replace("–", "-").replace("O&M", "OyM") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _tem_jogos(pagina: str, ini: int, fim: int) -> bool:
    """A página traz pelo menos 90% dos jogos que a 1ª tabela do trecho diz (soma dos jogos / 2)?"""
    r = _rsssf()
    ls = _texto(pagina)[ini:fim]
    jogos = sum(1 for l in ls if r._jogo(l))
    tab, esperado = False, 0
    for l in ls:
        t = r.linha_tabela(l)
        if t:
            esperado += t["j"]
            tab = True
        elif tab and l.strip() and not re.match(r"^[-=\s]+$", l.strip()):
            break
    if esperado == 0:
        return jogos >= 60
    return jogos >= 0.9 * esperado / 2





def _nome(t) -> str:
    return f"Campeonato de São Vicente e Granadinas {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada"

# temporada -> (página, título do começo, procurar depois da linha, título do fim)
_PAGINAS = {
    "1998/99": ("stvin98", r'"Hairoun Club Championship" \(National Club Championship\)', 8, r'"Coca-Cola Kingstown Soccer League"'),
    "2003/04": ("stvin03", r"Reported Results System 3 National League 2003/04", 8, r"JU-C Arnos Vale FL \(at Layou\)"),
    "2004/05": ("stvin04", r"National Club Championship 2004/05.*", 8, r"First Division"),
    # 2005/06: a grade do 1º turno (Cross-Table) entra pelos EXTRAS de explicacoes.py; o trecho começa nas tabelas
    "2005/06": ("stvin06", r"Table \(after first half season\):", 8, r"First Division \(Second Level\)"),
    "2007/08": ("stvin08", r"Premier Division", 8, r"Prleiminary Matches.*"),
    "2009/10": ("stvin2010", r"Premier Division 2009/10", 20, r"First Division 2009/10"),
    "2010/11": ("stvin2011", r"Premier Division 2010/11", 20, r"First Division 2010/11"),
    "2013/14": ("stvin2014", r"Premier Division 2013/14", 20, r"Regional Competitions 2014"),
    "2016": ("stvin2016", r"Premier Division 2016", 20, r"First Division 2016"),
    "2017": ("stvin2017", r"Premier Division 2017", 20, r"First Division 2017"),
    "2018/19": ("stvin2018", r"Premier Division 2018/19", 22, r"First Division 2018"),
    "2019/20": ("stvin2020", r"Premier Division 2019/20", 18, r"First Division 2019/20"),
    "2020/21": ("stvin2021", r"Premier Division 2020/21", 18, r"First Division 2020/21"),
    "2022/23": ("stvin2023", r"Premier Division 2022/23", 20, r"First Division 2022/23"),
    "2024/25": ("stvin2025", r"Premier Division 2024/25", 18, r"Tier II 2024/25"),
    "2026": ("stvin2026", r"Vincy Soccer Premier League 2025/26", 15, r"Tier II 2025/26"),
}
_TEMPORADAS = ["1961", "1998/99", "2003/04", "2004/05", "2005/06", "2007/08", "2009/10", "2010/11", "2012", "2013/14", "2014/15",
               "2016", "2017", "2018/19", "2019/20", "2020/21", "2022/23", "2024/25", "2026"]
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_CAMPEAO))
        continue
    _pg, _rx, _dep, _rx_fim = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini, rf"^({_rx_fim})$"))], _nome(_t)))

# 2013/14: a fase de zonas (Zone A e B) e o Super 8 (os 4 primeiros de cada zona)
next(x for x in EDICOES if x.temporada == "2013/14").fases = [(r"^Zonal Stage$", ""), (r"^Super 8$", "Fase final")]

# campeonatos abandonados, sem campeão (lista da RSSSF: "apparently abandoned", "abandoned")
next(x for x in EDICOES if x.temporada == "2007/08").sem_campeao = (
    "campeonato abandonado (lista da RSSSF: \"apparently abandoned\"), sem título; a classificação é a tabela da página")
next(x for x in EDICOES if x.temporada == "2020/21").sem_campeao = (
    "campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título; a classificação é a tabela da página no momento da parada")

# só parte dos jogos na página: 1998/99 (as semifinais e a final), 2003/04 (só os do System 3), 2004/05 (um jogo), 2005/06 (o
# 1º turno, pela grade), 2009/10, 2010/11, 2013/14 (parte da fase de zonas), 2016 e 2018/19 (127 dos 132)
for _x in EDICOES:
    if _x.temporada in ("1998/99", "2003/04", "2004/05", "2005/06", "2009/10", "2010/11", "2013/14", "2016", "2018/19"):
        _x.incompleta = "a página da RSSSF tem só parte dos jogos"
