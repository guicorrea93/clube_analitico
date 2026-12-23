"""Edições do campeonato nacional de Comores (com-1): de 1979/80 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12/2026, opção A em todas as decisões): os 34 títulos
conhecidos da lista da RSSSF (tablesc/comochamp.html, "Number of Known Titles (34)"), todas as edições com campeão.
- Só a fase nacional (o torneio entre os campeões das três ilhas: Ngazidja, Ndzuani e Mwali), como em Cabo Verde. As
  ligas das ilhas, a Coupe des Comores e os torneios ficam de fora.
- Os anos com o campeão "not known" na lista (1980/81 a 1984/85, 1986/87 a 1988/89, 1993/94, 1996/97, 1997/98, 1999/00
  e 2002/03) ficam de fora, como em Essuatíni, Togo e Botsuana. 1997/98 fica de fora mesmo com a US Zilimadjou na
  Wikipédia (en, fr, pt) e no ogol (pode ser o título de Ngazidja de 1998); a tabela "Championnat des Comores 1999/00"
  (3 clubes de Ngazidja, "not final") também. A 2026/27 (em andamento) fica de fora.
- 1992/93: a US Zilimadjou campeã, com a nota da RSSSF ("unclear whether 1993 title was official").
- 2003/04: Belle Lumière (Djaezi), como a lista da RSSSF e a Wikipédia fr, com nota (a página como04 da própria RSSSF, a
  Wikipédia en e o ogol dão o Elan Club).
- 2005: só o campeão (Coin Nord), sem os jogos da "Coupe de Champions 2005" da página (vencida pela Chirazienne).
- 2006: só a final (AJSM 2-1 Fomboni Club), marcada como incompleta (o Elan Club, campeão de Ngazidja, não aparece
  jogando).
- 2018: a dedução de 3 pontos do Fomboni e do Volcan (tabela publicada) e o desempate dado 0-3 ao Volcan.
- Rótulos como a lista da RSSSF: duas metades até 2003/04, ano civil de 2005 a 2019 e duas metades de 2019/20 em diante
  (as páginas de 2020 a 2026 dizem "Championnat des Comores 2020" ... "2026", que a lista rotula 2019/20 ... 2025/26).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (como01 ... como09, como2010 ... como2026), recortada na
seção da fase nacional (ler_rsssf.secao e FIM_SEMPRE). De 1979/80 a 1998/99 não há página: só o campeão da lista; de
2000/01 a 2005 as páginas não trazem jogos da fase nacional. O ogol ("Campeonato das Ilhas Comores") tem os jogos de 2016
a 2022/23: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "com-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da fase nacional numa página de temporada (depois da primeira tabela ou jogo): a copa, as
# ligas das ilhas ou outro torneio (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Tournament|Tournoi)\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1979/80", "2005", "2025/26"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)          # grafia -> clube, só nesta edição
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None                                     # (não usado)
    parcial: tuple[str, int, int] | None = None                   # (não usado)
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (2ª fonte: data e placar)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = (["1979/80", "1985/86", "1989/90", "1990/91", "1991/92", "1992/93", "1994/95", "1995/96", "1998/99", "2000/01",
           "2001/02", "2003/04"] + [str(a) for a in range(2005, 2020)] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2019, 2026)])
# página da temporada com os jogos da fase nacional (de 2006 em diante; as de 2000/01 a 2005 só dão o campeão)
_PAG = {str(a): f"como{a % 100:02d}" for a in range(2006, 2010)}
_PAG.update({str(a): f"como{a}" for a in range(2010, 2020)})
_PAG.update({f"{a - 1}/{a % 100:02d}": f"como{a}" for a in range(2020, 2027)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(a: int) -> str:
    return "Championnat des Comores"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ edições só com o campeão
for _t in ("1979/80", "1985/86", "1989/90", "1990/91", "1991/92", "1992/93", "1994/95", "1995/96", "1998/99"):
    _POR[_t].obs = "a RSSSF não tem a página da temporada: só o campeão da lista"
_POR["1992/93"].obs = ("a RSSSF não tem a página da temporada: só o campeão (US Zilimadjou) e o vice (Faigaffe Club) da lista; "
                       "a RSSSF diz \"unclear whether 1993 title was official\" e \"US Zilimadjou reportedly won the national "
                       "title for the first time in 2020\"")
_POR["2000/01"].obs = ("a página só dá o campeão (\"Champions 2000/01: Coin Nord\"), sem jogos da fase nacional (as copas e os "
                       "torneios da página ficam de fora)")
_POR["2001/02"].obs = ("a página só dá os participantes da fase nacional (Fomboni Club, Volcan Club e Citadelle FC) e o "
                       "campeão (\"Winners: Fomboni Club\"), sem jogos")
_POR["2003/04"].obs = ("os três campeões das ilhas (Elan Club, Belle Lumière e Etoile d'Or) jogaram em Moroni no fim de julho "
                       "de 2004, sem jogos na página; campeão: Belle Lumière, como a lista da RSSSF")
_POR["2005"].obs = ("a página só dá o campeão (\"Winners: Coin Nord [other sources: Elan Club or Chirazienne]\"); a \"Coupe de "
                    "Champions 2005\" da página (Djoiezi, dezembro de 2005, vencida pela Chirazienne) fica de fora")
_POR["2006"].incompleta = "só a final (a página não traz outros jogos da fase nacional)"
_POR["2006"].obs = ("a página só traz a final (AJSM 2-1 Fomboni Club, 11/11/2006); o Elan Club, campeão de Ngazidja, é citado "
                    "como participante mas não aparece jogando")
_POR["2008"].obs = "o Mwali, como sede, teve dois clubes: o Fomboni Club (campeão da ilha) e o Ouragan de Bangoma (vice)"
_POR["2013"].obs = ("a liga do Mwali foi abandonada depois de duas rodadas e a ilha não teve representante: a fase nacional "
                    "foi só a ida e a volta entre AS Komorozine e Enfants des Comores")
_POR["2013"].fases = [(r"^First Leg\b", "Final")]
_POR["2016"].obs = "o jogo Fomboni Club x Steal Nouvel (13/11) não foi jogado (\"n/p\"); a tabela da página conta 5 jogos"
_POR["2017"].obs = "o Ngaya Club entrou como campeão de Ngazidja de 2016 (o título de 2017 da ilha não foi dado)"
_POR["2018"].obs = ("o Fomboni FC e o Volcan Club perderam 3 pontos cada por feitiçaria (\"witchcraft practices\") e "
                    "empataram no 1º lugar; o desempate (17/10) foi dado 0-3 ao Volcan (o Fomboni não apareceu)")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano do fim de 2019/20 em diante ("2020" é a 2019/20); a 2ª "2020" do seletor é a Somália (fora)
_OGOL_ROTULO = {f"{a - 1}/{a % 100:02d}": str(a) for a in range(2020, 2027)}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
