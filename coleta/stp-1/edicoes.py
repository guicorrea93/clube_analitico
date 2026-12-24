"""Edições do campeonato nacional de São Tomé e Príncipe (stp-1): de 1975/76 a 2026, como a lista de campeões da RSSSF
depois da independência (tabless/saotomechamp.html, "since independence", "Number of Titles (40)").

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12/2026, opção A em todas as decisões): 40 edições, todas
com campeão.
- A era colonial (Associação de Futebol de São Tomé, 1935 a 1974: 15 títulos conhecidos, só o campeão) fica de fora, como
  em Angola, Moçambique e Cabo Verde.
- Só a fase nacional (a final entre o campeão da ilha de São Tomé e o de Príncipe), como em Cabo Verde e nas Comores. As
  ligas das ilhas, a Taça Nacional, a Supertaça e os torneios ficam de fora.
- 1975/76 ("Championship Experimental Édition", "experimental competition") entra, com o Vitória Riboque campeão e sem
  jogos: a lista da RSSSF a conta entre os 40 títulos ("includes 1975/76"); as Wikipédias en, fr e pt começam em 1977.
- Rótulos como a lista da RSSSF: duas metades de 1975/76 a 1994/95 e em 2002/03, 2006/07, 2009/10 e 2021/22; ano civil no
  resto (1996, 1998 a 2001, 2004, 2011 a 2019, 2023 a 2026). As datas das páginas confirmam as temporadas divididas.
- Ficam de fora: 1982/83, 1986/87, 1991/92, 2002, 2005, 2006, 2008 e 2020 (sem disputa, "no competition"); 1997 ("not
  awarded": o Praia Cruz ganhou a liga de São Tomé, houve recurso do Vitória e não houve fase nacional nem título).
- 13 edições só com o campeão (e o vice, quando a lista o dá: FC Sundy em 1978/79, FC Porto Real em 1980/81): 1975/76,
  1976/77, 1977/78, 1978/79, 1980/81, 1985/86, 1987/88, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95 e 1996.
- 1998: a final (Sport Operário e Benfica 2-1 Vitória Riboque) só está na lista, sem página nem data: entra à mão
  (explicacoes.EXTRAS), sem data e com o mando desconhecido.
- 2009/10: a final foi abandonada aos 56' a 3-1, quando o Vitória saiu de campo, e o resultado valeu ("result stood"):
  entra com o 3-1 e a nota do abandono.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (saotome80 ... saotome99, saotome00 ... saotome09,
saotome2011 ... saotome2026), recortada no bloco da fase nacional (ler_rsssf.secao: do título "Campeonato Nacional" ou "21st
National Championship", ou da "Final [...]" do topo da página, até o começo da liga de São Tomé, da Taça ou de outro
torneio). O ogol ("Liga São Tomé e Príncipe") tem os jogos da final de 2013 em diante (menos 2014, 2015 e 2017): 2ª fonte
(data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "stp-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da fase nacional numa página de temporada (depois da primeira tabela ou jogo): a copa, a
# liga de uma ilha ou outro torneio (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Ta[çc]a|Supertaça|Super Ta[çc]a|Torneio|Tournament)\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1975/76", "1996", "2026"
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
    parcial: tuple[str, int, int] | None = None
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
        # (1998: sem página, mas com a final da lista em explicacoes.EXTRAS)
        from explicacoes import EXTRAS
        return not self.trechos and self.ogol is None and self.matriz is None and not EXTRAS.get(self.temporada)


# rótulos da lista de campeões da RSSSF (as edições do escopo, na ordem)
_LISTA = ["1975/76", "1976/77", "1977/78", "1978/79", "1979/80", "1980/81", "1981/82", "1983/84", "1984/85", "1985/86",
          "1987/88", "1988/89", "1989/90", "1990/91", "1992/93", "1993/94", "1994/95", "1996", "1998", "1999", "2000",
          "2001", "2002/03", "2004", "2006/07", "2009/10"] + [str(a) for a in range(2011, 2020)] + \
         ["2021/22", "2023", "2024", "2025", "2026"]
# página da temporada com jogos da fase nacional (as outras edições ficam só com o campeão: a página não existe, ou só
# traz os campeões das ilhas, ou só a liga de São Tomé)
_PAG = {"1979/80": "saotome80", "1981/82": "saotome82", "1983/84": "saotome84", "1984/85": "saotome85",
        "1988/89": "saotome89", "1999": "saotome99", "2000": "saotome00", "2001": "saotome01", "2002/03": "saotome03",
        "2004": "saotome04", "2006/07": "saotome06", "2009/10": "saotome09", "2021/22": "saotome2022"}
_PAG.update({str(a): f"saotome{a}" for a in list(range(2011, 2020)) + [2023, 2024, 2025, 2026]})


def _anos(t: str) -> tuple[int, int]:
    if "/" in t:
        a0 = int(t[:4])
        return a0, a0 + 1
    return int(t), int(t)


def _edicao(t: str) -> Edicao:
    a0, a1 = _anos(t)
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], "Campeonato Nacional")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------- edições só com o campeão
_POR["1975/76"].obs = ("edição experimental (\"Championship Experimental Édition\", \"Campeonato Nacional Popular de "
                       "Futebol\"; \"experimental competition\" na lista), contada pela RSSSF entre os 40 títulos "
                       "(\"includes 1975/76\"); a página (saotome76) só traz um jogo da liga de São Tomé e o campeão "
                       "(\"Winners: Vitória Futebol Club de Riboque\"): sem jogos")
for _t in ("1976/77", "1977/78", "1990/91", "1992/93", "1996"):
    _POR[_t].obs = "a RSSSF não tem a página da temporada: só o campeão da lista"
_POR["1978/79"].obs = ("a página (saotome79) só traz os campeões das ilhas (Vitória Riboque, de São Tomé, e FC Sundy, de "
                       "Príncipe) e o campeão nacional; a lista dá só que o Vitória venceu o Sundy (\"bt\"), sem placar "
                       "nem data: só o campeão e o vice")
_POR["1980/81"].obs = ("a página (saotome81) só traz os campeões das ilhas (CD Guadalupe e FC Porto Real) e o campeão "
                       "nacional; a lista dá só que o Guadalupe venceu o Porto Real (\"bt\"), sem placar nem data: só o "
                       "campeão e o vice")
_POR["1985/86"].obs = ("a página (saotome86) só traz o campeão de São Tomé, que é o campeão (\"Champions Príncipe:\" em "
                       "branco): sem final conhecida")
_POR["1987/88"].obs = ("a página (saotome88) só traz o campeão de São Tomé, que é o campeão (\"Champions Príncipe:\" em "
                       "branco): sem final conhecida")
_POR["1989/90"].obs = ("a página (saotome90) só traz a liga de São Tomé e a nota \"Operários of Príncipe won the national "
                       "championship\": sem final conhecida")
_POR["1993/94"].obs = ("a página (saotome94) só traz a liga de São Tomé (vencida pelo Praia Cruz): sem final nacional "
                       "conhecida")
_POR["1994/95"].obs = ("a página (saotome95) só traz parte da liga de São Tomé (o Guadalupe a abandonou): sem final "
                       "nacional conhecida")
_POR["1998"].obs = ("a RSSSF não tem a página da temporada: a final (2-1) vem da lista de campeões, sem data e sem o mando "
                    "(a lista põe o campeão primeiro)")
_POR["2002/03"].obs = "a final foi em jogo único (\"This season only one leg\"); o campeonato de 2002 foi cancelado"
_POR["2004"].obs = "a final foi em jogo único (\"This season only one leg\"), em 16/04/2005"
_POR["2006/07"].obs = "a final foi em jogo único (\"This season only one leg\")"
_POR["2009/10"].obs = ("a final foi abandonada aos 56', com 3-1, quando o Vitória saiu de campo; o resultado valeu (\"result "
                       "stood\")")
_POR["2014"].obs = "o UDRA foi campeão pelo gol fora de casa (2-2 no agregado)"
_POR["2023"].obs = "o Desportivo 6 de Setembro foi campeão nos pênaltis (6-5), depois de dois empates de 1-1"

# 2 pontos por vitória até 1994/95 (as tabelas das ligas das ilhas nas páginas: 1980/81, 1988/89 e 1994/95); 3 de 1999 em
# diante (2000 e 2001); 1996 e 1998 não têm tabela nenhuma (ficam com 3). Na fase nacional (uma final) os pontos só
# entram na classificação calculada.
for _x in EDICOES:
    if _x.ano_fim <= 1995:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano civil: o "2009" é a 2009/10 e o "2022" a 2021/22 (os outros anos com jogos são de ano civil)
_OGOL_ROTULO: dict[str, str] = {"2009/10": "2009", "2021/22": "2022"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
