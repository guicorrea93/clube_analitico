"""Edições da 1ª divisão de Bermudas (ber-1), uma por título da liga unificada (Bermuda Football Union, depois Premier
Division), como na lista de campeões da RSSSF (tablesb/bermchamp.html, 62 títulos de 1963/64 a 2025/26, com o vice).
Escopo aprovado pelo Guilherme em 16/12/2026 (opção A; coleta em 22/12):

- os 62 títulos e 2020/21 (abandonado, sem campeão), com os jogos das páginas que existem (1963/64 a 1976/77 em parte, 1995/96
  em diante); 1977/78 a 1994/95 só o campeão e o vice da lista;
- de cada página só a 1ª divisão; as copas, as divisões de baixo, a liga profissional (ISL League) e as repescagens ficam
  de fora; as ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias; 2026/27,
  em andamento, também.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ber-1"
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
        return 3 if self.ano_inicio >= 1990 else 2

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
    return f"Campeonato de Bermudas {t}"


EDICOES: list[Edicao] = []
_SO_PODIO = "só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada"

# fim da 1ª divisão na página: o título da competição seguinte
_FIM_PREMIER = (r"^(Promotion/Relegation Playoff.*|Relegation Playoff|Promotion Playoff|Second Division.*|Division Two|"
                r"First Division.*|Second Level.*|BFA .*Cup.*|Bermuda Cups? .*|FA Cup.*|Cups? \d{4}.*|Cup Tournaments.*|"
                r"Professional League.*|ISL League|Corona League|Dudley Eve .*|About this document|list of champions|\d{4}(/\d{2,4})?)$")
# temporada -> (página, título do começo, procurar depois da linha); nas páginas de 2009/10 em diante o título vem duas vezes
_PAGINAS = {
    "1963/64": ("berm64", r"Bermuda Football Union", 8), "1964/65": ("berm65", r"Bermuda Football Union", 8),
    "1965/66": ("berm66", r"Bermuda Football Union", 8), "1966/67": ("berm67", r"Bermuda Football Union", 8),
    "1967/68": ("berm68", r"Bermuda Football Union", 8), "1970/71": ("berm71", r"Bermuda Football Union", 8),
    "1972/73": ("berm73", r"Bermuda Football Union", 8), "1973/74": ("berm74", r"Bermuda Football Union", 8),
    "1974/75": ("berm75", r"Bermuda Football Union", 8), "1976/77": ("berm77", r"Final Table:", 8),
    "1995/96": ("berm96", r"Final Table:", 8), "1996/97": ("berm97", r"Final Table:", 8), "1997/98": ("berm98", r"Table:", 8),
    "1998/99": ("berm99", r"Table:", 8), "1999/00": ("berm00", r"Premier Division", 8),
    "2000/01": ("berm01", r"'Super Eight' Premier Division", 8), "2001/02": ("berm02", r"'Super Eight' Premier Division", 8),
}
for _a in range(2002, 2009):
    _PAGINAS[f"{_a}/{(_a + 1) % 100:02d}"] = (f"berm{(_a + 1) % 100:02d}", r"Premier Division", 8)
for _a in range(2009, 2026):
    if _a != 2026:
        _PAGINAS[f"{_a}/{(_a + 1) % 100:02d}"] = (f"berm{_a + 1}", r"Premier Division", 17)

_TEMPORADAS = [f"{a}/{(a + 1) % 100:02d}" for a in range(1963, 2026)]
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_SO_PODIO))
        continue
    _pg, _rx, _dep = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    # 1963/64 a 1974/75: "First Division" é o subtítulo da 1ª divisão dentro da B.F.U.; o fim é a 2ª divisão
    _rx_fim = r"^(Second Division|Division Two)$" if _a0 < 1976 else _FIM_PREMIER
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _fim(_pg, _ini, _rx_fim))], _nome(_t)))

next(x for x in EDICOES if x.temporada == "2020/21").sem_campeao = (
    "campeonato abandonado (pandemia de covid-19; lista da RSSSF: \"abandoned\"), sem título; a classificação é a tabela da "
    "página no momento da parada")

# só parte dos jogos na página (as tabelas são a classificação): 1963/64 a 1976/77 (as páginas têm a tabela final e poucos
# jogos), 1997/98 (até a 9ª rodada), 1998/99 (a tabela e 4 jogos; a grade dos "known scores", sem mando, fica de fora),
# 1999/00 (2010/11 saiu da lista: a página tem os 90 jogos, os 9 do "Saint David's" em casa entram desde 24/12; BER1-005)
for _x in EDICOES:
    if _x.ano_inicio < 1977 or _x.temporada in ("1997/98", "1998/99", "1999/00"):
        if _x.trechos:
            _x.incompleta = "a página da RSSSF tem só parte dos jogos"
_x = next(x for x in EDICOES if x.temporada == "1998/99")
_x.trechos = [(_x.trechos[0][0], _x.trechos[0][1], _linha("berm99", r"Cross-Table of known scores.*", 8))]
_x.obs = ("a tabela é parcial (16 e 17 jogos): a ordem final do 8º ao 10º não é conhecida; rebaixados Devonshire Cougars "
          "(na 2ª divisão em 1999/00) e Hamilton Parish (BER1-002)")
next(x for x in EDICOES if x.temporada == "1990/91").obs = (
    "só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada; vice duvidoso na lista "
    "da RSSSF (\"Hamilton International (?)\") (BER1-020)")
