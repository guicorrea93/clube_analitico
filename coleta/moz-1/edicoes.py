"""Edições do campeonato nacional de Moçambique (moz-1): de 1976 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência (Campeonato Nacional, Liga Moçambicana, Moçambola), como a lista da RSSSF
(tablesm/mozchamp.html, "Championships (49)") e a Wikipédia pt ("49 (1976-2026)"): 49 edições, todas com campeão.
Decisões do Guilherme (22/12, opção A nas três):
- a era colonial (os campeonatos de Lourenço Marques e o "Moçambique Colonial", 1955 a 1974) fica de fora;
- 1998 (a mini-liga ganha pelo Costa do Sol, "not an official championship") e 2020 (cancelado pela Covid-19 antes da 1ª
  rodada) ficam de fora; 1975 não teve campeonato;
- de 1976 a 1999, entram a fase de zonas (Zona Norte, Centro e Sul) e a fase final, como a RSSSF põe o "Campeonato
  Nacional"; os campeonatos provinciais (que só classificavam para as zonas) ficam de fora.
Ficam de fora as copas, a 2ª divisão e os torneios regionais. Em 1999/00, o "Qualifying Tournament" (as séries das zonas
que davam 6 vagas na liga de 12, com os 6 da fase final de 1998/99 já dentro) fica de fora: é a classificação para a
liga, como a 2ª divisão.

Temporadas: ano civil de 1976 a 1997; 1998/99, 1999/00 e 2000/01 em duas metades; ano civil de novo de 2002 em diante.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (moz76 ... moz99, moz00 ... moz09, moz2010 ...
moz2026). trechos: [(página, linha inicial, linha final)], na ordem das fases (a de 1991 e as de 1993 a 1996 trazem a fase
final antes das zonas); linha inicial 0: logo depois do título da 1ª divisão ("Campeonato Nacional da 1ª Divisão",
"Moçambola"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga Moçambicana") tem os jogos de
1999/00 em diante: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "moz-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Ta[çc]a|Supertaça|Second Level|Second level|Liga 2M|"
              r"Provincial|Tournament|Torneio)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1976", "1998/99", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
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
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = ([str(a) for a in range(1976, 1998)] + ["1998/99", "1999/00", "2000/01"]
          + [str(a) for a in range(2002, 2027) if a != 2020])
_PAG = {str(a): f"moz{a % 100:02d}" for a in range(1976, 1998)}
_PAG.update({"1998/99": "moz99", "1999/00": "moz00", "2000/01": "moz01"})
_PAG.update({str(a): f"moz{a % 100:02d}" for a in range(2002, 2010)})
_PAG.update({str(a): f"moz{a}" for a in range(2010, 2027)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(a: int) -> str:
    return ("Campeonato Nacional" if a < 2001 else "Liga Moçambicana de Futebol" if a < 2005 else "Moçambola")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ trechos de 1976 a 2001
# o "Campeonato Nacional" de cada página, sem os campeonatos provinciais, a copa e a 2ª divisão (linhas da página)
_TRECHOS = {
    "1976": [("moz76", 12, 62)],
    "1977": [("moz77", 14, 90)],
    "1978": [("moz78", 207, 269)],
    "1979": [("moz79", 120, None)],
    "1980": [("moz80", 28, 211)],
    "1981": [("moz81", 30, 212)],
    "1982": [("moz82", 12, 131)],
    "1983": [("moz83", 12, 104)],
    "1984": [("moz84", 12, 104)],
    "1985": [("moz85", 12, 96)],
    "1986": [("moz86", 12, 25)],
    "1987": [("moz87", 43, 170)],
    "1988": [("moz88", 12, 73)],
    "1989": [("moz89", 12, 152)],
    "1990": [("moz90", 12, 156)],
    "1991": [("moz91", 62, 159), ("moz91", 12, 61)],
    "1992": [("moz92", 12, 135)],
    "1993": [("moz93", 26, 107), ("moz93", 12, 25)],
    "1994": [("moz94", 78, 283), ("moz94", 12, 77)],
    "1995": [("moz95", 161, 443), ("moz95", 99, 160), ("moz95", 35, 98), ("moz95", 12, 34)],
    "1996": [("moz96", 60, 107), ("moz96", 12, 59)],
    "1997": [("moz97", 13, 35)],
    "1998/99": [("moz99", 56, 147)],
    "1999/00": [("moz00", 162, 420)],
    "2000/01": [("moz01", 12, 282)],
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr
# 1993: a página só traz as tabelas (zona Norte e zona Sul) e o campeão e o vice da fase final, sem jogos
_POR["1993"].tabelas, _POR["1993"].trechos = _POR["1993"].trechos, []
_POR["1993"].obs = ("a RSSSF só traz as tabelas da Zona Norte e da Zona Sul (a Zona Centro: \"No infos\") e o campeão e o "
                    "vice da fase final (Costa do Sol e Ferroviário de Maputo)")

# classificação incompleta da página (só a ordem, às vezes jogos e pontos, sem os gols)
_POR["1982"].parcial = ("moz82", 118, 128)   # "Final table (w/o goals)"
_POR["1983"].parcial = ("moz83", 93, 99)     # "Tio Final Table": os 4 primeiros
_POR["1984"].parcial = ("moz84", 88, 98)     # "Final table (22 rounds)": 1º, 2º e 9º a 12º
_POR["1997"].parcial = ("moz97", 28, 34)     # "Final Table" da fase final, sem os gols
# anos com só parte dos jogos (a página traz uns poucos resultados; algumas zonas sem nenhum)
for _t in ("1976", "1980", "1981", "1982", "1983", "1984", "1985", "1988", "1989", "1990", "1994", "1995", "1996",
           "1997"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1976"].obs = ("três jogos da fase de zonas ficam de fora: a página não dá o nome do adversário (\"Nampula "
                    "champions\", \"Manica e Sofala runners-up\", \"Inhambane champions\")")
_POR["1980"].obs = "a página só traz a ordem da Zona Norte (sem jogos nem números) e os jogos da Zona Sul e da fase final"
_POR["1981"].obs = ("a fase final só tem 5 resultados e a classificação só os três primeiros (Têxtil do Púnguè, Maxaquene e "
                    "Ferroviário de Maputo) e o último (Palmeiras de Quelimane)")
_POR["1982"].obs = "a classificação é a tabela final da página, sem os gols"
_POR["1983"].obs = ("a página só traz os quatro primeiros da tabela final (Desportivo de Maputo, Estrela Vermelha de Maputo, "
                    "Ferroviário de Maputo e Maxaquene) e os rebaixados (Têxtil do Púnguè, AD Pemba e Muhaivire)")
_POR["1984"].obs = ("a página só traz o 1º, o 2º e do 9º ao 12º da tabela final; diz \"relegated\" nos três últimos, mas a "
                    "nota de baixo diz \"no relegations and no promotions\" (a temporada seguinte foi por zonas)")
_POR["1986"].obs = "a página só traz o campeão (Maxaquene): \"Preliminary stage: No data\""
_POR["1988"].obs = ("a página só traz alguns jogos, o campeão (Desportivo de Maputo), o vice (Costa do Sol) e os "
                    "rebaixados (Maragra, Estrela Vermelha de Pemba e Nova Aliança)")
_POR["1989"].obs = ("a página só traz alguns jogos e os três primeiros (\"Ferroviário do Maputo won championship. "
                    "Desportivo do Maputo runners up. Maxaquene third position.\")")
_POR["1990"].obs = ("a página só traz as cinco primeiras rodadas (e a tabela depois delas) de um campeonato de 22, e o "
                    "campeão (Matchedje de Maputo)")
_POR["1996"].obs = ("a fase final só tem as duas primeiras rodadas e um jogo da 5ª; o campeão (Ferroviário de Maputo) e o "
                    "vice (Têxtil do Púnguè) vêm da página; das zonas, só os classificados")
_POR["1997"].obs = "a classificação é a tabela final da fase final, sem os gols; a página não traz as zonas"
_POR["1998/99"].obs = ("a fase de zonas (o \"Zonal Qualification Tournament\") só traz os participantes e os "
                       "classificados, sem jogos")
_POR["1999/00"].obs = ("o \"Qualifying Tournament\" (as séries que davam 6 vagas na liga de 12) fica de fora: é a "
                       "classificação para a liga; os outros 6 vieram da fase final de 1998/99")
# 2006: o "Play-Off" do fim da página (o 11º da 1ª divisão e os vices das zonas da 2ª) é o acesso, como a 2ª divisão:
# fica de fora (a liga acaba na linha 292)
_POR["2006"].trechos = [("moz06", 0, 292)]
_POR["2006"].obs = ("o play-off de acesso (o Estrela Vermelha de Maputo, 11º, e os vices das zonas da 2ª divisão: Atlético "
                    "Muçulmano, Textáfrica e Desportivo de Nacala) fica de fora; o Estrela Vermelha ganhou e ficou na 1ª "
                    "divisão")
_POR["2021"].obs = ("o play-off do rebaixamento (o 12º, o 13º e o 14º) não foi jogado: o Textáfrica e o Desportivo de "
                    "Maputo desistiram e caíram, e a federação manteve o Matchedje de Mocuba")
_POR["2024"].obs = ("ninguém caiu: o Textáfrica, último, ficou na 1ª divisão com a saída do Brera Tchumene (\"Textáfrica were "
                    "initially relegated but later reprieved due to the withdrawal of Brera Tchumene\")")
_POR["2025"].obs = ("temporada encerrada pela LMF em 18 de dezembro, depois da 24ª rodada de 26, por falta de dinheiro "
                    "(\"championship stopped on Dec 18 for financial reasons; remaining matches not played\"; A Bola, "
                    "19/12/2025), com 158 dos 182 jogos; a tabela da página é a final, com o UD Songo campeão e o "
                    "Textáfrica, o Desportivo de Nacala e o Desportivo da Matola rebaixados")

# 2 pontos por vitória até 1994 (as tabelas de 1976 a 1994 fecham com 2; as de 1995 em diante, com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1994:   # (1995 em diante: 3 pontos; as tabelas fecham assim)
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano civil ("2000" ... "2026"); as três temporadas de duas metades pelo ano do fim
_OGOL_ROTULO = {"1998/99": "1999", "1999/00": "2000", "2000/01": "2001"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
