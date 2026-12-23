"""Edições da 1ª divisão de São Vicente e Granadinas (vin-1), uma por título do campeonato nacional de clubes, como na lista
da RSSSF (tabless/stvinchamp.html, "National Club Championship", 17 títulos de 1961 a 2026). Escopo aprovado pelo Guilherme
em 16/12/2026 (opção A):

- os títulos e os dois campeonatos abandonados (2007/08 e 2020/21), com os jogos da página e sem campeão;
- 1961 e 2012 só com o campeão (sem página, ou a página só diz o campeão); "not known" e "not held" sem edição;
- de cada página só o campeonato nacional (Premier Division; 1998/99 o "Hairoun Club Championship"); os campeonatos
  regionais, a 1ª e a 2ª divisões e as copas ficam de fora.

Decisões do Guilherme de 16/12/2026 (revisão de 16/12, docs/revisao/vin-1.md):
- D-143 A (VIN1-001): a lista da RSSSF dá 2003/04 ao Hope, 2004/05 ao Samba e 2005/06 ao Hope, mas pela imprensa da época
  (Searchlight) são dois campeonatos: 2003/04 = a "2004 Guinness National Club Championship" (fev. a abr. de 2004), campeão
  Samba, vice Hope, com a final de 30/04/2004; 2004/05 = a 1ª National League (nov/2004 a fev/2005), campeão Hope, vice
  System 3, com a tabela final e a grade do 1º turno da stvin06 e os jogos do System 3 da stvin03 (a "System 3 National
  League 2003/04" da página, que é esta liga, com as datas um ano antes). A 2005/06 sai (16 títulos);
- D-144 A (VIN1-005): 2014/15 com os 77 jogos do ogol (cache da coleta, data/cache/ogol-vin-1/78880.json).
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
    extras: bool = False   # jogos só de outra fonte (explicacoes.EXTRAS), sem página da RSSSF: não é edição "sem jogos"
    fontes_extra: str = ""   # fontes além da RSSSF (coluna fontes de edicoes.csv)

    @property
    def pontos_vitoria(self) -> int:
        """3 por vitória."""
        return 3

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None and self.espn is None and not self.extras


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
    # 2004/05 (D-143): a grade do 1º turno (Cross-Table da stvin06) entra pelos EXTRAS de explicacoes.py; o trecho começa nas
    # tabelas da stvin06; os jogos do System 3 da stvin03 são o 2º trecho (abaixo)
    "2004/05": ("stvin06", r"Table \(after first half season\):", 8, r"First Division \(Second Level\)"),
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
_TEMPORADAS = ["1961", "1998/99", "2003/04", "2004/05", "2007/08", "2009/10", "2010/11", "2012", "2013/14", "2014/15",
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

_ed = lambda t: next(x for x in EDICOES if x.temporada == t)  # noqa: E731

# 1998/99: "Semifinals (?):" (a página não tem certeza do nome da fase): mata-mata de jogo único, como a final (VIN1-012)
_ed("1998/99").fases = [(r"^Semifinals \(\?\):?$", "Semifinal")]

# 2003/04 (D-143): a "2004 Guinness National Club Championship", só com a final (explicacoes.EXTRAS, do Searchlight)
_x = _ed("2003/04")
_x.extras, _x.fontes_extra, _x.campeao_rsssf = True, "Searchlight", "Samba"
_x.nome_oficial = "Guinness National Club Championship 2004"
_x.obs = ("a \"2004 Guinness National Club Championship\" (fev. a abr. de 2004, 28 clubes), ganha pelo Samba (Universal Mufflers "
          "Frenches/Samba) na final de 30/04/2004 contra o Hope International (Searchlight de 30/04 e 07/05/2004; a Wikipédia en "
          "também dá Samba em 2003-04); a lista da RSSSF dá este título ao Hope International, por causa da \"System 3 National "
          "League 2003/04\" da stvin03, que é a National League de 2004/05 (D-143, VIN1-001); a stvin03 tem outros jogos do "
          "torneio, sem dizer quais são de clubes, de masters ou de sub-20: ficam de fora")

# 2004/05 (D-143): a 1ª National League; a tabela final e a grade da stvin06, e os jogos do System 3 da stvin03
_x = _ed("2004/05")
_x.campeao_rsssf = "Hope International"
_ini3 = _linha("stvin03", r"Reported Results System 3 National League 2003/04", 8)
_x.trechos.append(("stvin03", _ini3, _fim("stvin03", _ini3, r"^(Total Record)$")))
_x.obs = ("a 1ª National League (Premiership, de 06/11/2004 a fev/2005), ganha pelo Hope International com o System 3 em 2º "
          "(Searchlight de 05/11/2004 e 25/02/2005); a lista da RSSSF põe esta liga em 2005/06 (a stvin06) e em 2003/04 (a "
          "\"System 3 National League 2003/04\" da stvin03, com as datas um ano antes) e dá 2004/05 ao Samba, campeão de 2004, "
          "que é a edição 2003/04 (D-143, VIN1-001)")

# 2012: só o campeão na lista; o vice e o 3º do Searchlight (VIN1-006)
_ed("2012").obs = ("só o campeão na lista da RSSSF (stvinchamp.html), sem página da temporada; o vice (BESCO Pastures, 16 pts; "
                   "o Avenues United ficou com o título pelo saldo) e o 3º (Layou FC, 15 pts em 8 jogos) são do Searchlight de "
                   "21/12/2012; rebaixado: Carib Warriors, pela stvin2014 (\"Relegated last season\"), uma fonte só: fica só "
                   "nesta nota")
_ed("2010/11").obs = ("a página tem 10 dos 66 jogos; o Searchlight de 12/04/2011 dá a tabela de 12 clubes com o Avenues United "
                      "campeão (29 pts em 11 jogos), o System 3 em 4º (20 pts), o Jebelle em 5º e o BESCO Pastures em 8º (12 pts); "
                      "o 2º e o 3º (Hope International e Prospect United) ainda se decidiam")

# 2014/15 (D-144): sem página da RSSSF; os 77 jogos do ogol (as zonas e o Super 8)
_x = _ed("2014/15")
_x.extras, _x.fontes_extra = True, "ogol"
_x.obs = ("sem página da RSSSF (a lista dá o campeão, Hope International); os jogos são do ogol (data/cache/ogol-vin-1/78880.json, "
          "D-144): a fase de zonas (Grupos A e B, 7 rodadas) e o Super 8 (os 4 primeiros de cada zona, 7 rodadas); o Searchlight "
          "de 12/09/2014 dá 16 clubes em 2 grupos de 8, o Super 8 e 4 rebaixados (sem dizer quais); o ogol não tem os 7 jogos do "
          "K&R Strikers (grupo A), que fica fora da classificação; as datas do ogol são as da rodada")

# 2013/14: a fase de zonas (Zone A e B) e o Super 8 (os 4 primeiros de cada zona)
next(x for x in EDICOES if x.temporada == "2013/14").fases = [(r"^Zonal Stage$", ""), (r"^Super 8$", "Fase final")]

# campeonatos abandonados, sem campeão (lista da RSSSF: "apparently abandoned", "abandoned")
next(x for x in EDICOES if x.temporada == "2007/08").sem_campeao = (
    "campeonato abandonado (lista da RSSSF: \"apparently abandoned\"), sem título; a classificação é a tabela da página")
next(x for x in EDICOES if x.temporada == "2020/21").sem_campeao = (
    "campeonato abandonado (lista da RSSSF: \"abandoned\"), sem título; a classificação é a tabela da página no momento da parada")

# só parte dos jogos na página: 1998/99 (as semifinais e a final), 2004/05 (o 1º turno, pela grade, e os jogos do System 3 no
# 2º), 2009/10, 2010/11, 2013/14 (parte da fase de zonas), 2016 e 2018/19 (128 dos 132)
for _x in EDICOES:
    if _x.temporada in ("1998/99", "2004/05", "2009/10", "2010/11", "2013/14", "2016", "2018/19"):
        _x.incompleta = "a página da RSSSF tem só parte dos jogos"
_ed("2003/04").incompleta = "só a final (Searchlight): a RSSSF não tem os jogos do torneio"
_ed("2014/15").incompleta = "faltam os 7 jogos do K&R Strikers na fase de zonas (o ogol não os tem)"
