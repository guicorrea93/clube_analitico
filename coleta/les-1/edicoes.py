"""Edições do campeonato nacional do Lesoto (les-1): de 1970 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): a liga nacional
(National Premier League, Castle Premier League, Buddie Premier League, Lesotho Premier League) desde 1970, como a lista
da RSSSF (tablesl/lesochamp.html, "Number of Titles (56)"): 56 edições, todas com campeão. Decisões do Guilherme:
- 1969 (Matlama, "not considered official") fica de fora; a era colonial só tem copas;
- rótulos como as páginas da RSSSF: ano civil de 1970 a 1997, "1997/98" (a página leso98 diz "League 1997/98"), ano civil
  em 1999 e 2000, duas metades de 2000/01 a 2019/20, "2021/22" para a temporada de dez/2020 a mai/2022 (a página
  leso2021, "Lesotho 2020-22"; ano_inicio 2020, ano_fim 2022) e duas metades de 2022/23 a 2025/26;
- 1999: a "Independence Cup [Oct 1999] (Championship Playoff)" entra como fase final (decide o título), com os jogos
  parciais da liga;
- tabelas parciais (os grupos de 2000, 2001/02 em 18/03, 2004/05, 2005/06 em 02/05) não viram classificação final:
  entram o campeão e os jogos que houver ("jogos incompletos"), e a tabela vai como tabela publicada;
- 2004/05: o Likhopo (as "other reports" com o LCS seriam o Imperial Top 8, copa);
- 2019/20 (abandonada pela Covid-19): o Bantu, campeão declarado, e os 129 jogos até a parada;
- 2017/18: o Sundawana, expulso depois de 5 jogos com os resultados anulados, fica fora (a página já não os traz);
- play-offs de acesso e rebaixamento e as copas (Top 4, Top 8, Independence Cup, Soccer Spectacular) ficam de fora;
- LPF = RLDF = LDF, LPS = LCS e Maseru United = Maseru Brothers são um clube só em cada caso (clubes_les.py).
A 2026/27 (em andamento) fica de fora.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (leso88 ... leso99, leso00 ... leso09, leso2010 ...
leso2026; leso2022 não existe: a 2021/22 é a leso2021). trechos: [(página, linha inicial, linha final)]; linha inicial
0: logo depois do título da liga ("Lesotho Premier League", o último dos 40 primeiros); linha final None: a copa, a
2ª divisão ou o play-off (FIM_PADRAO e ler_rsssf.FIM_SEMPRE). O ogol ("Campeonato do Lesoto") tem os jogos de 2017/18 em
diante: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "les-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Trophy|Spectacular|Top[- ]?4|Top[- ]?8|Top Four|"
              r"Second Level|A-Division|A Division|B-Division|Promotion|Tournament)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1970", "1997/98", "2021/22"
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


_LISTA = ([str(a) for a in range(1970, 1998)] + ["1997/98", "1999", "2000"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2000, 2020)] + ["2021/22"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2022, 2026)])
# página da RSSSF de cada edição (as que não estão aqui não têm página: só o campeão da lista)
_PAG = {"1988": "leso88", "1989": "leso89", "1992": "leso92", "1993": "leso93", "1994": "leso94", "1997": "leso97",
        "1997/98": "leso98", "1999": "leso99", "2000": "leso00", "2021/22": "leso2021"}
_PAG.update({f"{a - 1}/{a % 100:02d}": (f"leso{a % 100:02d}" if a < 2010 else f"leso{a}") for a in range(2001, 2021)})
_PAG.update({f"{a - 1}/{a % 100:02d}": f"leso{a}" for a in range(2023, 2027)})
# rótulo da lista de campeões da RSSSF (o ano do fim) -> rótulo da edição
ROTULO_LISTA: dict[str, str] = {"1998": "1997/98", "2021-22": "2021/22"}
ROTULO_LISTA.update({str(a): f"{a - 1}/{a % 100:02d}" for a in list(range(2001, 2021)) + list(range(2023, 2027))})


def _nome(t: str) -> str:
    a = int(t[:4])
    return ("National Premier League" if a < 1999 else "Castle Premier League" if a < 2003 else
            "Buddie Premier League" if a < 2009 else "Lesotho Premier League")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    if t == "2021/22":
        a0 = 2020
    return Edicao(t, a0, a1, [(_PAG[t], 0, None)] if t in _PAG else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------- só o campeão (1970 a 1998)
for _t in [str(a) for a in range(1970, 1998)] + ["1997/98"]:
    if _t not in ("1988", "1989", "1992", "1993"):
        _POR[_t].trechos = []
_POR["1994"].obs = "a página da RSSSF (leso94) só traz o campeão (\"Champions: Royal Lesotho Defence Force (Maseru)\")"
_POR["1997"].obs = ("a página da RSSSF (leso97) só traz o play-off de acesso da B Division (Arsenal 5-0 Sea Point "
                    "Killers), que fica de fora; da 1ª divisão, só o campeão da lista")
_POR["1997/98"].obs = ("a página da RSSSF (leso98, \"League 1997/98\"; a lista diz 1998) só traz uma rodada adiada sem "
                       "placares (28/02) e o campeão: \"RLDF (Maseru) won championship (unbeaten, only conceded 2 draws "
                       "against Lioli)\"; rebaixado o Majantja")
# --------------------------------------------------------------------------- só a tabela final (1988, 1989, 1992, 1993)
_POR["1988"].tabelas = [("leso88", 12, 31)]     # (até a 2ª divisão)
_POR["1989"].tabelas = [("leso89", 11, 30)]
_POR["1992"].tabelas = [("leso92", 11, 30)]     # (até a copa, "Cup played on round robin basis")
_POR["1993"].tabelas = [("leso93", 11, 34)]     # (até a 2ª divisão)
for _t in ("1988", "1989", "1992", "1993"):
    _POR[_t].trechos = []
_POR["1989"].obs = "a tabela da página tem jogos a menos (25) do RLDF, do Maseru Utd. Brothers, do Maseru Swallows e do Liphakoe"
_POR["1993"].obs = ("a página diz \"odd number of draws (mistake apparently with Bantu)\": a tabela tem um empate a mais "
                    "(ou a menos) em alguma linha")
_POR["2011/12"].tabelas, _POR["2011/12"].trechos = [("leso2012", 0, None)], []
_POR["2011/12"].obs = "a página da RSSSF (leso2012) só traz a tabela final"

# -------------------------------------------------------------------------- jogos incompletos (1999 a 2006/07)
_TRECHOS = {
    "1999": [("leso99", 12, 171)],      # a liga (parcial) e o "Championship Playoff"; sem o play-off de acesso
    "2000": [("leso00", 12, 63)],       # os grupos (só as tabelas) e a final
    "2000/01": [("leso01", 12, 71)],    # sem o Top-4 Cup
    "2001/02": [("leso02", 12, 96)],    # sem o Top Four
    "2002/03": [("leso03", 12, 57)],    # sem o Top 4 e a Buddie Challenge Cup
    "2003/04": [("leso04", 12, 44)],
    "2004/05": [("leso05", 13, 57)],    # sem o Top Four
    "2005/06": [("leso06", 12, 341)],   # sem o Top-4 e a Independence Cup
    "2006/07": [("leso07", 12, 189)],   # sem as copas
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr
for _t in _TRECHOS:
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2000/01"].parcial = ("leso01", 58, 64)   # "Final Table Regular Season": o 1º e o 2º com os jogos e os pontos
_POR["2002/03"].parcial = ("leso03", 47, 53)   # "Top of Final Table": os 5 primeiros
_POR["1999"].obs = ("a liga (12 clubes, abril a setembro de 1999) só tem parte dos jogos e duas tabelas só com os pontos; "
                    "o título saiu do \"Championship Playoff\" de outubro (a \"Independence Cup\", um grupo dos 4 primeiros, "
                    "decisão do Guilherme: entra como fase final), que o LDF venceu; rebaixado o Lioli. O play-off de "
                    "acesso (NUL Rovers x Balefe) fica de fora")
_POR["2000"].obs = ("dois grupos de 6 e a final (LPS 3-1 LDF, 22/10): a página só traz as tabelas dos grupos (o A em "
                    "10/07, o B em 11/09, incompleto) e a final; as tabelas não viram classificação (decisão do Guilherme)")
_POR["2000/01"].obs = ("a página só traz uns 15 jogos e o topo da tabela final (\"1. Lesotho Defence Force ... 30 ... 75 "
                       "points\", \"2. Lesotho Prisons Service's (LPS) 30 ... 61\", 3. Linare, 4. Matlama); rebaixados o "
                       "Manonyane e o NUL Rovers")
_POR["2001/02"].obs = ("a página só traz a tabela de 18/03 (de 17 a 23 jogos de 30) e uns 11 jogos; campeão o LPS; a "
                       "tabela não vira classificação (decisão do Guilherme)")
_POR["2002/03"].obs = ("a página só traz uns 18 jogos e o topo da tabela final (Matlama, LDF, LPS, Lioli e Linare); "
                       "rebaixados o Bantu e o Maradona Juniors")
_POR["2003/04"].obs = "a página só traz uns 15 jogos e o campeão (\"Lesotho Defence Force apparently won championship\")"
_POR["2004/05"].obs = ("a página só traz 10 jogos e uma tabela parcial só com os pontos (o Matlama em 1º; o Likhopo, "
                       "campeão, em 5º com jogos a menos); \"Champions: Likhopo (other reports list LCS, this may refer "
                       "to the Imperial Top 8)\": fica o Likhopo (decisão do Guilherme); rebaixados o Bantu United e o Qalo")
_POR["2005/06"].obs = ("a página só traz parte dos jogos (muitos sem placar) e a tabela de 02/05 (de 25 a 30 jogos de 30), "
                       "que não vira classificação (decisão do Guilherme); campeão o Likhopo; rebaixados o Lifefo e o "
                       "School Boys")
_POR["2006/07"].obs = "a página traz a tabela final de 16 clubes, mas só uns 44 dos 240 jogos: a tabela é a classificação"

# ------------------------------------------------------------------------------------------------ casos especiais
_POR["2012/13"].obs = ("faltam 3 jogos (\"remaining 3 matches apparently not played due to irrelevance\"): a tabela "
                       "final é a da página")
_POR["2017/18"].obs = ("o Sundawana foi expulso depois de 5 jogos, com os resultados anulados: fica fora (a tabela da "
                       "página e a do ogol já não o contam; decisão do Guilherme)")
_POR["2019/20"].obs = ("temporada parada em 16/03 pela Covid-19 e abandonada em 16/07 (\"Bantu declared champions, no "
                       "clubs relegated\"), com 129 jogos: a tabela da interrupção é a final, com o Bantu campeão "
                       "declarado (decisão do Guilherme)")
_POR["2021/22"].obs = ("uma temporada só, de 12/12/2020 a 08/05/2022, parada de julho a novembro de 2021 pela Covid-19 "
                       "(a página \"Lesotho 2020-22\"; a lista da RSSSF diz 2021-22, a Wikipédia en e o ogol 2020/21)")

# 2 pontos por vitória até 1993 (as tabelas de 1988, 1989, 1992 e 1993 fecham com 2); 3 de 1999 em diante (as tabelas
# fecham com 3); de 1994 a 1997/98 não há tabela: fica o 3
for _x in EDICOES:
    if _x.ano_fim <= 1993:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
def _rotulo_ogol(t: str) -> str:
    """Rótulo do ogol de uma edição: "ano-1/ano" nos anos civis ("1970" -> "1969/70"), o mesmo nas duas metades e
    "2020/21" para a 2021/22."""
    if t == "2021/22":
        return "2020/21"
    if "/" in t:
        return t
    a = int(t)
    return f"{a - 1}/{a % 100:02d}"


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_rotulo_ogol(e.temporada))


_liga_ogol()
