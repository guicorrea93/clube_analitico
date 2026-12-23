"""Edições do campeonato nacional do Zimbábue (e da Rodésia) (zim-1): de 1962 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde a Rhodesia National Football League de 1962 (Castle League, RNFL, NPSL, Premier Soccer League), como a lista da
RSSSF (tablesz/zimbchamp.html, "Number of Titles (62; 44 since independence, 18 before)") e a Wikipédia en ("List of
Zimbabwean football champions"): 62 edições, todas com campeão. Decisões do Guilherme (23/12, opção A):
- a era da Rodésia (1962 a 1979, 18 edições) entra: a liga de hoje sucede direto a de 1962 e a contagem de títulos a
  inclui (como a Zâmbia com a Rodésia do Norte);
- 2026 entra: é de ano civil e acabou em 25/11/2026 (Hardrock FC campeão);
- as edições da Rodésia decididas em final entre zonas ou ligas (1962, 1966, 1973 e 1979) entram com a fase nacional (a
  final ou o playoff, com os jogos) e, em 1973, também com a tabela da Castle League (uma liga nacional inteira) como 1ª
  fase; os topos parciais das zonas de 1966 vão só na observação;
- vice de 1973: o Highlanders, que perdeu a final dos campeões (como a Wikipédia en e pt);
- identidade Chibuku / Black Aces / State House Tornados pela RSSSF: o Chibuku (1975) e o Black Aces (1992) são o mesmo
  clube ("Black Aces (Harare) [includes Chibuku]"); o State House Tornados (1967) é outro;
- 1966: St Pauls campeão (a RSSSF e a Wikipédia en, com o playoff na página), com nota (as Wikipédias fr e pt dão o
  Dynamos, sem fonte);
- as competições de transição de 1999 (o Madison Trophy 1999 e a "Transitional Competition 1999/2000") ficam de fora.
Ficam de fora também 2020 (não disputado, pela Covid-19), a liga da Rodésia e Niassalândia de 1961 (abortada), as ligas
locais de antes de 1962, a South Zone Soccer League (a liga paralela do Highlanders depois de 1976), as copas e as
divisões de baixo.

Temporadas: ano civil, menos 1998/99 (de agosto de 1998 a meados de 1999) e 2021/22 (de novembro de 2021 a 2022). A
página de 2000 tem o título "1999/2000", mas a lista e a Wikipédia chamam a liga de "2000" (de fevereiro a dezembro).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (zimb62 ... zimb99, zimb00 ... zimb09, zimb2010 ...
zimb2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da liga ("National
Premier Soccer League 2002", "Premier Soccer League 2021/22"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga do Zimbabué") tem os jogos de 2008 a 2019 e de 2023 a 2026: 2ª fonte (data e placar),
casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "zim-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Trophy|Shield|Second Level|Division One|Division Two|"
              r"Tournament)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1962", "1998/99", "2026"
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


_LISTA = ([str(a) for a in range(1962, 1998)] + ["1998/99"] + [str(a) for a in range(2000, 2020)] + ["2021/22"]
          + [str(a) for a in range(2023, 2027)])
# páginas de temporada que existem na RSSSF (os outros anos dão 404: só o campeão, da lista)
_COM_PAGINA = {1962, 1963, 1966, 1971, 1973, 1976, 1979, 1980, 1981, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990,
               1991, 1992, 1993, 1994, 1995, 1996, 1997}
_PAG = {str(a): f"zimb{a % 100:02d}" for a in _COM_PAGINA}
_PAG.update({"1998/99": "zimb99", "2021/22": "zimb2021"})
_PAG.update({str(a): f"zimb{a % 100:02d}" for a in range(2000, 2010)})
_PAG.update({str(a): f"zimb{a}" for a in range(2010, 2027) if a not in (2020, 2021, 2022)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(a: int) -> str:
    return ("Rhodesia National Football League" if a < 1980 else "National Professional Soccer League" if a < 1993
            else "National Premier Soccer League" if a < 2010 else "Premier Soccer League")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg and a0 >= 2000 else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ era da Rodésia
# só a fase nacional (a final ou o playoff) e, em 1973 e 1976, a tabela da liga nacional (linhas da página)
_POR["1962"].trechos = [("zimb62", 18, 21)]   # "Championship Final 1962 [Oct 14]"
_POR["1962"].obs = ("só a final do campeonato (Bulawayo Rovers 1-0 Salisbury City, em 14/10); a página traz também dois "
                    "resultados soltos da National League de março (Salisbury City 4-1 Wankie e Cam and Motor Mine 1-4 "
                    "Salisbury United), que ficam de fora (decisão do Guilherme: só a fase nacional)")
_POR["1963"].obs = "a página só traz o campeão (Dynamos) e o vice (Salisbury Callies)"
_POR["1966"].trechos = [("zimb66", 30, 39)]   # "Championship Playoff", em dois jogos
_POR["1966"].obs = ("só o playoff do título entre os campeões das zonas (St Pauls 5-4 no agregado sobre o Bulawayo "
                    "Rovers); a página só traz o topo das duas zonas, que fica aqui: Northern Zone (9 clubes da região "
                    "de Salisbury) 1.St Pauls 16 jogos 25 pts, 2.Salisbury Callies 21, 3.B.S.A.P. 21, 4.Mangula 21; "
                    "Southern Zone (11 clubes da região de Bulawayo) 1.Bulawayo Rovers 19 jogos 35 pts, 2.Wankie 28, "
                    "3.Bulawayo Postals 26, 4.Bulawayo Mashona 21 (18 jogos)")
_POR["1971"].tabelas = [("zimb71", 12, 29)]   # a tabela final da Castle League, sem jogos
_POR["1971"].obs = ("a página só traz a tabela final da Castle League; os dois resultados da Southern League (outra "
                    "liga) ficam de fora")
_POR["1973"].trechos = [("zimb73", 12, 45)]   # a Castle League (tabela) e a final "Champion of Champions"
_POR["1973"].obs = ("a Castle League (tabela final, sem jogos) e a final \"Champion of Champions\" em ida e volta contra o "
                    "vencedor da Southern League (Metal Box 4-1 e 1-2 Highlanders); o Highlanders, finalista, é o vice "
                    "(decisão do Guilherme); o 2º da Castle League foi o Bulawayo Sables")
_POR["1976"].trechos = [("zimb76", 12, 30)]   # um jogo da 18ª rodada e a tabela final da RNFL
_POR["1976"].obs = ("a página só traz um jogo (18ª rodada) e a tabela final; os jogos que faltavam não foram disputados "
                    "por já não valerem nada (\"remaining matches apparently not played due to irrelevance\"); depois da "
                    "temporada o Highlanders saiu da RNFL e fundou a South Zone Soccer League (fora do escopo)")
_POR["1979"].trechos = [("zimb79", 19, 22)]   # "Championship Final"
_POR["1979"].obs = ("só a final entre os campeões da Northern League (CAPS United) e da Southern League (Zimbabwe Saints): "
                    "CAPS United 2-1")
for _t in ("1964", "1965", "1967", "1968", "1969", "1970", "1972", "1974", "1975", "1977", "1978"):
    _POR[_t].obs = "a RSSSF não tem página da temporada: só o campeão, da lista"
_POR["1968"].obs = "a RSSSF não tem página da liga (o link da lista vai para a copa de 1968): só o campeão, da lista"

# ------------------------------------------------------------------------------------------------ de 1980 a 1999
_TRECHOS = {
    "1980": [("zimb80", 12, 40)],
    "1983": [("zimb83", 13, 25)],
    "1991": [("zimb91", 12, 51)],
    "1994": [("zimb94", 12, 48)],
    "1995": [("zimb95", 12, 52)],
    "1996": [("zimb96", 12, 96)],
    "1997": [("zimb97", 12, 96)],
    "1998/99": [("zimb99", 12, 162)],
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr
_POR["1992"].tabelas = [("zimb92", 12, 34)]
_POR["1993"].tabelas = [("zimb93", 12, 38)]
# classificação incompleta da página (só a ordem, às vezes jogos e pontos, sem os gols)
_POR["1983"].parcial = ("zimb83", 19, 25)    # "Top of Final Table": os 3 primeiros
_POR["1984"].parcial = ("zimb84", 12, 19)    # "Top Final Table": 1º, 2º e 4º
_POR["1985"].parcial = ("zimb85", 12, 18)    # "Top of Final Table": os 3 primeiros
_POR["1986"].parcial = ("zimb86", 13, 19)
_POR["1987"].parcial = ("zimb87", 13, 17)    # só os nomes: 1º e 2º (o 3º e o 4º sem posição)
_POR["1988"].parcial = ("zimb88", 13, 19)
_POR["1989"].parcial = ("zimb89", 33, 39)    # "Top of Final Table" (a tabela de junho fica de fora)
_POR["1990"].parcial = ("zimb90", 13, 19)
# anos com só parte dos jogos (a página traz uns poucos resultados)
# (2002, 2003 e 2006 a 2008 estão completas: a soma dos jogos fecha com a tabela final)
for _t in ("1973", "1976", "1980", "1983", "1991", "1994", "1995", "1996", "1997", "1998/99", "2000", "2001"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1980"].obs = "a página só traz um jogo (Dynamos 2-0 Risco) e a tabela final publicada pelo The Herald (24/11/1980)"
_POR["1981"].obs = ("a página só traz o campeão: \"Dynamos won the championship finishing with an unbeaten run of 20 "
                    "matches; Rio Tinto and CAPS United were far behind\"")
_POR["1982"].obs = "a RSSSF não tem página da temporada: só o campeão, da lista"
_POR["1983"].obs = ("a página só traz um jogo e os três primeiros (Dynamos e Rio Tinto com 36 pontos, o Dynamos pelo "
                    "saldo; Gweru United com 30)")
_POR["1984"].obs = ("a página só traz o 1º (Black Rhinos), o 2º (Karls United, o Arcadia United com o nome do "
                    "patrocinador) e o 4º (Gweru United)")
_POR["1985"].obs = "a página só traz os três primeiros (Dynamos, Highlanders e CAPS United)"
_POR["1986"].obs = "a página só traz os três primeiros (Dynamos, CAPS United e Zimbabwe Saints)"
_POR["1987"].obs = ("a página só traz o 1º (Black Rhinos) e o 2º (Dynamos), depois o Highlanders e o CAPS United sem "
                    "posição, e o rebaixado (Wankie)")
_POR["1988"].obs = "a página só traz os quatro primeiros (Zimbabwe Saints, Dynamos, Black Rhinos e Tornadoes)"
_POR["1989"].obs = ("a página só traz os três primeiros da tabela final (Dynamos, Zimbabwe Saints e Blue Line Aces, o "
                    "Black Aces) e uma tabela de junho, fora da classificação")
_POR["1990"].obs = "a página só traz os três primeiros (Highlanders; CAPS United e Dynamos empatados com 30 pontos)"
_POR["1991"].obs = ("a página só traz dois jogos, uma tabela de setembro (fora da classificação) e o campeão (Dynamos, "
                    "\"2 points ahead of Black Rhinos\"; \"Tanganda were also reported to have finished runners-up\")")
_POR["1992"].obs = ("a página só traz a tabela final; ninguém caiu (a liga passou a 16 clubes com a criação da Premier "
                    "Soccer League)")
_POR["1993"].obs = "a página só traz a tabela final (a do site oficial da PSL)"
_POR["1996"].obs = "a tabela depois da 23ª rodada fica fora da classificação"
_POR["1998/99"].obs = ("de agosto de 1998 a maio de 1999; o Madison Trophy 1999, a competição de transição do 2º semestre "
                       "de 1999, fica de fora")
# 2000: a página "1999/2000" traz antes a "Transitional Competition 1999/2000" (regional, fora do escopo): a liga começa
# no título "National Premier Soccer League 2000"
_POR["2000"].trechos = [("zimb00", 42, 553)]
_POR["2000"].obs = ("a página tem o título \"1999/2000\" (a lista e a Wikipédia: \"2000\"); a \"Transitional Competition "
                    "1999/2000\", regional, fica de fora; 20 clubes e 6 rebaixados")

# 2 pontos por vitória até 1993 (as tabelas de 1962 a 1993 fecham com 2; as de 1994 em diante, com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1993:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano civil; o "2020" do ogol é a temporada de 2019 ("Premier Soccer League 2019"); o "2021" e o
# "2022" não têm jogos
_OGOL_ROTULO = {"2019": "2020", "2021/22": "-"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
