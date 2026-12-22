"""Edições da 1ª divisão de Montserrat (msr-1), uma por título, como na lista de campeões da RSSSF
(tablesm/montserratchamp.html, 8 títulos conhecidos de 1974 a 2016). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A):

- os 8 títulos e 1996/97 (a Carib Football League, abandonada depois da erupção do vulcão Soufrière Hills, com 2 jogos e sem
  campeão);
- 2000 e 2001 com a tabela final da página; 2002/03 com um jogo e o topo da tabela; os outros só com o campeão; "not known",
  "no championship" e "not contested" (2018) sem edição.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "msr-1"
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
    return f"Campeonato de Montserrat {t}"


_SO_CAMPEAO = "só o campeão (lista da RSSSF, montserratchamp.html): a RSSSF não tem os jogos desta temporada"
EDICOES: list[Edicao] = []
for _t in ["1974", "1975", "1995/96", "1996/97", "2000", "2001", "2002/03", "2004", "2016"]:
    _a0 = int(_t[:4])
    EDICOES.append(_e(_t, _a0, _a0 + 1 if "/" in _t else _a0, [], _nome(_t), obs=_SO_CAMPEAO))


def _troca(temp, **kw):
    i = next(k for k, x in enumerate(EDICOES) if x.temporada == temp)
    x = EDICOES[i]
    EDICOES[i] = _e(x.temporada, x.ano_inicio, x.ano_fim, kw.pop("trechos", []), x.nome_oficial, **kw)


# 1996/97: a Carib Football League (o torneio de 1º de setembro de 1996, no começo da página, é outro)
_troca("1996/97", trechos=[("montserrat97", _linha("montserrat97", r"Carib Football League 1996/97"), 40)],
       incompleta="a página da RSSSF tem só 2 jogos",
       sem_campeao="campeonato abandonado depois da erupção do vulcão Soufrière Hills (lista da RSSSF: \"abandoned\"), sem título")
_troca("2000", tabelas=[("montserrat00", 13, 20)], obs="só a tabela final da página (montserrat00), sem os jogos")
_troca("2001", tabelas=[("montserrat01", 13, 21)], obs="só a tabela final da página (montserrat01), sem os jogos")
_troca("2002/03", trechos=[("montserrat02", _linha("montserrat02", r"Final Round"), 30)],
       incompleta="a página da RSSSF tem só o jogo da fase final e o topo da tabela")
