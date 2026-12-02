"""Edições da 1ª divisão das Ilhas Cook (cok-1): a Round Cup, a liga de clubes de Rarotonga (a ilha principal), uma edição
por título, como na lista de campeões da RSSSF (cookchamp.html, "Rarotonga club championship"). Escopo aprovado pelo
Guilherme em 02/12/2026, depois de pesquisa a fundo:
- é a única liga masculina que a federação (CIFA) reconhece; as ligas das outras ilhas, o campeonato de distritos e ilhas de
  2018 (seleções), a 2ª divisão, a liga feminina e os torneios de pré-temporada ficam de fora; a copa fica para a fase 2;
- 1950 a 2026, com 1950-1991 marcados como não oficiais (a CIFA e a Wikipédia só reconhecem os títulos de 1992 em diante);
  anos sem campeão conhecido (1951-1970, 1986, 1988-1990) não entram;
- jogos completos de 2009 a 2026; de 1998/99 a 2008 só parte dos jogos; 1984 com a tabela e o mata-mata; o resto só o
  campeão;
- 1999 = Avatiu (RSSSF, artigo da temporada na Wikipédia e ogol; a lista da CIFA e a da Wikipédia dão Tupapa).

Os arquivos da RSSSF de 1999 a 2006 têm o nome do ano seguinte (cook00 = 1999, cook01 = 2000 ... cook06 = 2005, cook06a =
2006); cook09 = 2009; de 2010 em diante, cookAAAA. Pontuação 3-1-0 (1984: 2-1-0, pela tabela).

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto puro (rsssf_oce.texto).
"""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(RAIZ / "coleta" / "comum-oceania"))
import rsssf_oce  # noqa: E402

SLUG = "cok-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

UNICA = "Fase única"
LIGA = "Fase regular"
REGIONAL = "Fase regional"
GRUPOS = "Fase de grupos"
TITULO = "Grupo do título"
REBAIX = "Grupo do rebaixamento"
PLAYOFF_CONF = "Playoff da conferência"
QUARTAS = "Quartas de final"
SEMI = "Semifinal"
TERCEIRO = "Disputa do 3º lugar"
FINAL = "Final"
DESEMPATE = "Desempate do título"


@dataclass
class Edicao:
    temporada: str
    ano_inicio: int
    ano_fim: int
    nome_oficial: str
    trechos: list[tuple[str, int, int, str, str]]
    pontos: tuple[int, int, int] | None
    obs: str = ""
    incompleta: str = ""
    acumula: bool = False
    oficial: bool = True


def _trecho(a: int) -> tuple[str, int, int]:
    """Da 2ª ocorrência de "Round Cup AAAA" (a 1ª é o índice do topo) até "Knock-Out Tournament AAAA"."""
    pg = f"cook{a % 100:02d}" if a < 2010 else f"cook{a}"
    ls = [l.strip() for l in rsssf_oce.texto(PASTA_DADOS / "rsssf" / f"{pg}.html")]
    ini = [i for i, l in enumerate(ls) if l.startswith("Round Cup") and l.endswith(str(a))][-1]   # 2015: com o patrocínio
    fim = next(i for i, l in enumerate(ls) if i > ini and l.startswith("Knock-Out Tournament"))
    return pg, ini, fim


PARTE = "a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)"
# temporada -> (ano inicial, ano final, trechos, observação, incompleta)
_ANTIGAS: dict[str, tuple] = {
    "1984": (1984, 1984, [("cook84", 14, 28, LIGA, ""), ("cook84", 28, 32, SEMI, ""), ("cook84", 32, 35, FINAL, "")],
             "liga dos 7 clubes e mata-mata dos 4 primeiros; o campeão saiu da final", "a RSSSF só tem a tabela da liga e o "
             "mata-mata"),
    "1998/99": (1998, 1999, [("cook99", 14, 39, UNICA, "")], "5 clubes, turno único (jogos em janeiro de 1999)", PARTE),
    "1999": (1999, 1999, [], "vice Nikao Sokattak", ""),
    "2000": (2000, 2000, [("cook01", 13, 36, UNICA, "")], "jogaram também os times B de Nikao, Avatiu e Arorangi", PARTE),
    "2001": (2001, 2001, [("cook02", 36, 78, UNICA, "")], "", PARTE),
    "2002": (2002, 2002, [("cook03", 47, 67, UNICA, "")], "\"Edgewater Resort Cup\" (patrocínio)", PARTE),
    "2004": (2004, 2004, [("cook05", 16, 106, UNICA, "")], "", PARTE),
    "2005": (2005, 2005, [("cook06", 16, 47, UNICA, "")], "", PARTE),
    "2006": (2006, 2006, [("cook06a", 14, 81, UNICA, "")], "", PARTE),
    "2007": (2007, 2007, [("cook07", 14, 59, UNICA, "")], "", PARTE),
    "2008": (2008, 2008, [("cook08", 14, 60, UNICA, "")], "", PARTE),
}
# só o campeão (lista da RSSSF)
_SO_CAMPEAO = [str(a) for a in (1950, *range(1971, 1984), 1985, 1987, *range(1991, 1998), 2003)]

EDICOES: list[Edicao] = []
for _t in sorted(_SO_CAMPEAO + list(_ANTIGAS) + [str(a) for a in range(2009, 2027)], key=lambda x: (int(x[:4]), x)):
    _a = int(_t[:4])
    _of = _a >= 1992
    _nome = f"Round Cup {_t}"
    if _t in _ANTIGAS:
        _i, _f, _tr, _o, _inc = _ANTIGAS[_t]
        EDICOES.append(Edicao(_t, _i, _f, _nome, _tr, (2, 1, 0) if _a < 1990 else (3, 1, 0) if _tr else None, obs=_o,
                              incompleta=_inc, oficial=_of))
    elif _t in _SO_CAMPEAO:
        EDICOES.append(Edicao(_t, _a, _a, _nome, [], None, obs="só o campeão na RSSSF", oficial=_of))
    else:
        _pg, _ini, _fim = _trecho(_a)
        EDICOES.append(Edicao(_t, _a, _a, _nome, [(_pg, _ini, _fim, UNICA, "")], (3, 1, 0),
                              obs="turno único (temporada começou tarde)" if _a == 2009 else "", oficial=_of))
