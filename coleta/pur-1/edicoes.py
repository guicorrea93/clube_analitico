"""Edições da 1ª divisão de Porto Rico (pur-1), uma por título, como na lista de campeões da RSSSF (tablesp/p-ricochamp.html).
Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: a linha oficial, 88 edições; 90 com 1982 e 1990, D-118):

- Torneo Nacional Superior (a liga oficial), 1911 a 2001/02: um campeão por ano (os "not known" sem edição; 1963 com o
  Apertura e o Clausura); até 1997/98 só o campeão (1957 com a tabela da página de 1957/58); de 1998/99 a 2001/02 as páginas.
- Campeonato Nacional (2005 a 2007), da federação, que reunificou o futebol do país.
- Puerto Rico Soccer League (2008 a 2011 e 2016) e Liga Nacional (2012 a 2015): 2010 é a Supercopa DirecTV 2010, a temporada
  da PRSL (Wikipédias en e es; D-117 A, revisão de 16/12, PUR1-001).
- 1982 (Brujos de Guayama) e 1990 (Guayama Cruz Azul), que a lista da RSSSF não tem: só o campeão, pelo futbolboricua e pela
  Wikipédia en (D-118 A, PUR1-002).
- 2024 e 2025 da lista são o Apertura 2024 e o Clausura 2025 da temporada 2024-25 (Wikipédia en, futbolboricua,
  transfermarkt; PUR1-014).
- Liga Puerto Rico (2018/19 ao Apertura 2026), com os títulos da lista (de 2022 em diante Apertura e Clausura e a temporada).
- Fica de fora a Liga Mayor de Fútbol (1997 a 2005), liga dissidente paralela à oficial, e a Copa Excelencia de 2017.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "pur-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(Liga Mayor|Liga Master|Liga Premier|Torneo de Copa|Recopa|Cup Tournaments|Copa |Segunda Divisi|Group 3|Puerto Rico Soccer League 2008 Segunda|Mayor's|II Copa|\d+\w* edition of Liga Mayor|"
              r"list of champions|About this document|\d{4}(/\d{2,4})?( \(.*\))?$)")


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
        """2 por vitória em 1999/00 (Academia Quintana 1999/00: 18 jogos, 29 pontos) e antes; 3 de 2000/01 em diante (Academia
        Quintana 2000/01: 12 V, 2 E, 38 pontos) e em 1998/99 (9 clubes, 16 jogos cada: o Nacional fez 36 pontos, que com 2 por
        vitória passariam do máximo de 32; PUR1-007)."""
        return 3 if self.ano_inicio >= 2000 or self.ano_inicio == 1998 else 2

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


def _da_pagina(t, a0, a1, pagina, ini=0, fim=None, nome="", **kw) -> Edicao:
    fim = fim if fim is not None else _fim(pagina, ini)
    if _tem_jogos(pagina, ini, fim):
        return _e(t, a0, a1, [(pagina, ini, fim)], nome, **kw)
    obs = "só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)"
    return _e(t, a0, a1, [], nome, tabelas=[(pagina, ini, fim)], obs="; ".join(x for x in (kw.pop("obs", ""), obs) if x), **kw)


def _nome(t) -> str:
    return f"Campeonato de Porto Rico {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, p-ricochamp.html): a RSSSF não tem os jogos desta temporada"
_INCERTO = ("só o campeão (lista da RSSSF); a página p-rico-oud.html tem alguns resultados \"status of matches uncertain\", "
            "que não entram")

# ---------------------------------------------------------------------------------------------------- Torneo Nacional Superior
# os anos da lista (os "not known" sem edição); 1963 com dois títulos (Apertura e Clausura)
_ANOS = ([1911, 1914, 1915, 1920, 1921, 1922, 1926, 1927, 1928, 1929, 1930, 1934, 1935, 1936, 1946, 1947, 1948, 1949, 1951,
          1953, 1956, 1957, 1958, 1959, 1960, 1961, 1962] + ["1963 Apertura", "1963 Clausura"] +
         [1964, 1965] + list(range(1967, 1990)) + [1990, 1991, 1992, 1993, 1994])
# 1982 e 1990: a lista da RSSSF não tem ("1982 not known"; 1990 sem linha); o campeão é do futbolboricua (a fonte que a própria
# lista cita, com recortes do El Nuevo Día e do El Vocero) e da Wikipédia en (D-118 A, PUR1-002)
_FORA_DA_LISTA = {
    1982: ("Brujos de Guayama", "só o campeão: a lista da RSSSF diz \"not known\"; o campeão é do futbolboricua (\"1982 – "
                                "Brujos de Guayama\", história do Guayama FC) e da Wikipédia en (\"Guayama FC\"); D-118"),
    1990: ("Guayama Cruz Azul", "só o campeão: a lista da RSSSF não tem o ano; o campeão é do futbolboricua (\"1990 – Guayama "
                                "Cruz Azul\") e das Wikipédias en (\"Cruz Azul (Guayama)\") e es (\"1990-91 Cruz Azul (Guayama)\"); D-118"),
}
for _a in _ANOS:
    _t = str(_a)
    _ano = int(_t[:4])
    if _ano in (1911, 1914, 1915, 1949):
        EDICOES.append(_e(_t, _ano, _ano, [], _nome(_t), obs=_INCERTO))
    elif _ano == 1948:
        EDICOES.append(_e(_t, _ano, _ano, [], _nome(_t),
                          obs="só o campeão (a página p-rico-oud.html só tem os participantes do Campeonato Nacional 1948)"))
    elif _ano in _FORA_DA_LISTA:
        EDICOES.append(_e(_t, _ano, _ano, [], _nome(_t), campeao=_FORA_DA_LISTA[_ano][0], obs=_FORA_DA_LISTA[_ano][1]))
    elif _ano == 1994:
        EDICOES.append(_e(_t, _ano, _ano, [], _nome(_t), obs=_SO_CAMPEAO + "; as Wikipédias en e es dão também um \"Rafael "
                          "Santiago\" campeão de 1994 (es: 1993-94), que o futbolboricua não tem (lá 1994 = Don Bosco)"))
    elif _ano == 1957:   # a tabela da página de 1957/58 só tem jogos e pontos (4 clubes, 6 jogos cada): não entra
        EDICOES.append(_e(_t, _ano, _ano, [], _nome(_t),
                          obs="só o campeão (lista da RSSSF); a tabela da página p-rico58 (1957/58) só tem jogos e pontos"))
    else:
        EDICOES.append(_e(_t, _ano, _ano, [], _nome(_t), obs=_SO_CAMPEAO))
for _t in ("1995/96", "1996/97", "1997/98"):
    _a = int(_t[:4])
    EDICOES.append(_e(_t, _a, _a + 1, [], _nome(_t), obs=_SO_CAMPEAO))

# (temporada, ano de início, ano de fim, página, título do começo, procurar depois da linha)
_PAGINAS = [
    ("1998/99", 1998, 1999, "p-rico99", r"Torneo Nacional Superior 1998/99", 10),
    ("1999/00", 1999, 2000, "p-rico00", r"Liga Nacional de F.tbol Superior 1999/2000", 10),
    ("2000/01", 2000, 2001, "p-rico01", r"Liga Nacional de F.tbol Superior 2000/01.*", 10),
    ("2001/02", 2001, 2002, "p-rico02", r"Liga Nacional de F.tbol Superior 2001/02.*", 10),
    # Campeonato Nacional (a federação reunifica o futebol do país)
    ("2005", 2005, 2005, "p-rico05", r"National League Championship 2005", 100),
    ("2006", 2006, 2006, "p-rico06", r"Liga Mayor de F.tbol Nacional \(LMFN\)", 10),
    ("2007", 2007, 2007, "p-rico07", r"Liga Mayor \(LMFN; First Level\) 2007", 10),
    # Puerto Rico Soccer League e Liga Nacional
    ("2008", 2008, 2008, "p-rico08", r"Puerto Rico Soccer League 2008", 10),
    ("2009", 2009, 2009, "p-rico09", r"Puerto Rico Soccer League 2009", 10),
    ("2010", 2010, 2010, "p-rico2010", r"Supercopa DirecTV", 10),   # D-117: a temporada 2010 da PRSL
    ("2011", 2011, 2011, "p-rico2011", r"Group Stage \| Knockout Stage", 10),
    ("2012", 2012, 2012, "p-rico2012", r"Liga Nacional de F.tbol", 10),
    ("2013", 2013, 2013, "p-rico2013", r"Liga Nacional de F.tbol", 10),
    ("2014", 2014, 2014, "p-rico2014", r"Liga Nacional - Primera Divisi.n", 10),
    ("2015", 2015, 2015, "p-rico2015", r"Liga Nacional - Primera Divisi.n", 10),
    ("2016", 2016, 2016, "p-rico2016", r"Puerto Rico Soccer League", 10),
    # Liga Puerto Rico
    ("2018/19", 2018, 2019, "p-rico2019", r"Liga Puerto Rico", 10),
    ("2021", 2021, 2021, "p-rico2021", r"Liga Puerto Rico", 10),
    ("2022", 2022, 2022, "p-rico2022", r"Liga Puerto Rico", 10),
    ("2022 Apertura", 2022, 2022, "p-rico2023", r"Torneo Apertura 2022", 17),
    ("2023 Clausura", 2023, 2023, "p-rico2023", r"Torneo Clausura 2023", 20),
    ("2023 Apertura", 2023, 2023, "p-rico2023a", r"Torneo Apertura 2023", 17),
    ("2024 Clausura", 2024, 2024, "p-rico2023a", r"Torneo Clausura 2024", 20),
    ("2024 Apertura", 2024, 2024, "p-rico2025", r"Liga Puerto Rico", 10),   # a lista escreve "2024" (PUR1-014)
    ("2025 Clausura", 2025, 2025, "p-rico2025a", r"Liga Puerto Rico Pro", 10),   # a lista escreve "2025" (PUR1-014)
    ("2025 Apertura", 2025, 2025, "p-rico2026", r"Liga Puerto Rico Pro", 10),
    ("2026 Clausura", 2026, 2026, "p-rico2026a", r"Liga Puerto Rico Pro", 10),
    ("2026 Apertura", 2026, 2026, "p-rico2026b", r"Liga Puerto Rico Pro", 10),
]
for _t, _a0, _a1, _pg, _rx, _dep in _PAGINAS:
    _ini = _linha(_pg, _rx, _dep)
    _f = _fim(_pg, _ini)
    if _t in ("2022 Apertura", "2023 Apertura"):   # o Apertura acaba onde começa o Clausura
        _f = _linha(_pg, r"Torneo Clausura 20\d\d", _ini + 1)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), torneios=(_t == "2016")))
# 2010: a Puerto Rico Soccer League 2010 foi a Supercopa DirecTV 2010 (D-117)
_x10 = next(x for x in EDICOES if x.temporada == "2010")
_x10.obs = ("a temporada 2010 da Puerto Rico Soccer League foi a Supercopa DirecTV 2010 (Wikipédia en: \"officially known as the "
            "SúperCopa DirecTV 2010 for sponsorship reasons\"; es diz o mesmo); D-117")
# página que não tem os jogos da fase de liga (menos de 90% dos que a tabela diz): sem nenhum jogo, só a tabela publicada
# (1999/00, 2000/01, 2012); com alguns jogos, a edição fica com eles e a classificação é a tabela ou o campeão e o vice
for _x in EDICOES:
    if not _x.trechos or _tem_jogos(*_x.trechos[0]):
        continue
    _r = _rsssf()
    _ls = [l for p, i, f in _x.trechos for l in _texto(p)[i:f]]
    if not any(_r._jogo(l) for l in _ls):
        _x.tabelas, _x.trechos = _x.trechos, []
        _x.obs = "só a tabela publicada: a página da RSSSF não tem os jogos"
    else:
        _x.incompleta = "a página da RSSSF tem só parte dos jogos (a classificação é a tabela publicada ou o campeão e o vice)"
