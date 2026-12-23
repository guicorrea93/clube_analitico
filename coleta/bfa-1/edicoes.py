"""Edições do campeonato nacional de Burkina Faso (bfa-1): de 1960/61 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde a independência (Alto Volta até agosto de 1984; Championnat National de 1ère Division, Première Division, Ligue 1),
como a lista da RSSSF (tablesb/burkfchamp.html, "Number of Championships (63)") e as Wikipédias en ("Ligue 1 (Burkina
Faso)") e fr ("Championnat du Burkina Faso de football"): 64 edições, 63 com campeão e a 2019/20 sem campeão.
Decisões do Guilherme (23/12, opção A em todas):
- começa em 1960/61, a primeira edição da lista; a 1956/57 (torneios regionais de Ouagadougou e de Bobo-Dioulasso, da
  era colonial) fica de fora; 1981 e 1982 não tiveram campeonato; a 2026/27, em andamento, fica de fora;
- rótulos pela temporada real das páginas da RSSSF (como no Senegal), misturando ano civil e duas metades;
- a 2019/20 (abandonada pela Covid-19 em 4 de maio de 2020, depois de 24 de 30 rodadas) entra sem campeão, com os jogos e
  a tabela da interrupção;
- os anos só com campeão (1962 a 1988 e 1994 a 1997) entram sem jogos; 1963/64 com a ida da final; 1984, 1988/89 e
  1991/92 com a classificação incompleta da página; 1989/90, 1990/91 e 1992/93 com a tabela final;
- 1997/98, 1998/99 e 2000 com o que a RSSSF tem (jogos com placar, os só com o vencedor, e a tabela);
- 2011/12 em duas fases: os dois grupos regionais e a "Super Division" (fase final de 8);
- USFA = ASFAN = USFAN e ASFA-Yennenga = Jeanne d'Arc (um clube só, como a RSSSF e as Wikipédias);
- a RSSSF é a fonte dos jogos; o ogol confere de 2014/15 a 2025/26 (menos a 2019/20, sem jogos no ogol).
Ficam de fora a Coupe du Faso, a Supercoupe, a Coupe des Leaders, a 2ª e a 3ª divisões e os play-offs de acesso.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (burkf61, burkf64, burkf84, burkf89 ... burkf99,
burkf00 ... burkf09, burkf2010 ... burkf2026; a de 1995 é burkfcup95). trechos: [(página, linha inicial, linha final)];
linha inicial 0: logo depois do título da 1ª divisão ("Championnat National de 1ère Division", "Championnat National
Première Division", "Ligue 1"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga da Burkina
Faso") tem os jogos de 2014/15 em diante (menos a 2019/20): 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bfa-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Supercoupe|Super Coupe|Tournoi|Deuxième|Troisième|"
              r"Division 2|Division 3|Super Division 2)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1960/61", "1962", "2025/26"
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


_LISTA = (["1960/61", "1962", "1963", "1963/64"] + [str(a) for a in range(1965, 1981)]
          + [str(a) for a in range(1983, 1989)] + ["1988/89", "1989/90", "1990/91", "1991/92", "1992/93"]
          + [str(a) for a in range(1994, 1998)] + ["1997/98", "1998/99", "2000", "2001", "2002"]
          + ["2002/03", "2003/04", "2004/05", "2005/06", "2007", "2007/08", "2008/09", "2009/10", "2010/11", "2011/12",
             "2013"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2013, 2026)])
# páginas de temporada (os anos de 1962 a 1983 e de 1985 a 1988 não têm página: só o campeão da lista)
_PAG = {"1960/61": "burkf61", "1963/64": "burkf64", "1984": "burkf84", "1988/89": "burkf89", "1989/90": "burkf90",
        "1990/91": "burkf91", "1991/92": "burkf92", "1992/93": "burkf93", "1994": "burkf94", "1995": "burkfcup95",
        "1996": "burkf96", "1997": "burkf97", "1997/98": "burkf98", "1998/99": "burkf99", "2000": "burkf00",
        "2001": "burkf01", "2002": "burkf02", "2002/03": "burkf03", "2003/04": "burkf04", "2004/05": "burkf05",
        "2005/06": "burkf06", "2007": "burkf07", "2007/08": "burkf08", "2008/09": "burkf09", "2009/10": "burkf2010",
        "2010/11": "burkf2011", "2011/12": "burkf2012", "2013": "burkf2013"}
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"burkf{a + 1}" for a in range(2013, 2026)})
# rótulo da lista de campeões da RSSSF (o ano do fim da temporada) -> rótulo da edição
ROTULO_LISTA: dict[str, str] = {}


def _nome(a: int) -> str:
    return ("Championnat National" if a < 2000 else "Championnat National de 1ère Division" if a < 2009
            else "Championnat National Première Division" if a < 2023 else "Ligue 1")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
ROTULO_LISTA.update({str(e.ano_fim): e.temporada for e in EDICOES})

# ----------------------------------------------------------------------------------------- anos sem jogos (1960/61 a 1997)
# 1960/61: só o campeão (ASFB) e os 6 participantes de Bobo-Dioulasso
_POR["1960/61"].trechos = []
_POR["1960/61"].obs = ("a RSSSF só traz o campeão (ASF Bobo-Dioulasso) e seis participantes de Bobo-Dioulasso (ASFB, Bobo "
                       "Sport, USFRAN, Jeunesse Club, Modèle e RCB); a Wikipédia en chama a edição de \"1961\"")
for _t in ["1962", "1963"] + [str(a) for a in range(1965, 1981)] + ["1983", "1985", "1986", "1987", "1988"]:
    _POR[_t].obs = "a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)"
_POR["1975"].obs = ("a RSSSF só traz o campeão, com o placar \"2-1 RC Kadiogo\" ao lado (a lista não diz que jogo é esse: "
                    "fica de fora)")
# 1963/64: a ida da final (USFRAN 2-0 Etoile Filante, 26/7); a volta: "Result not known"
_POR["1963/64"].incompleta = "jogos incompletos (só a ida da final; a volta: \"Result not known\")"
_POR["1963/64"].obs = "a RSSSF só traz a ida da final (a volta: \"Result not known\") e o campeão (USFRAN)"
# 1984: "Top Final Table" só com os pontos dos cinco primeiros (o 5º com 28, mais que o 1º)
_POR["1984"].trechos, _POR["1984"].parcial = [], ("burkf84", 14, 21)
_POR["1984"].obs = ("a RSSSF só traz os pontos dos cinco primeiros (\"Top Final Table\"), e o 5º (Bobo Sport) aparece com 28, "
                    "mais que o campeão (ASFAN, 24): a ordem é a da página; em agosto de 1984 o Alto Volta passou a "
                    "chamar-se Burkina Faso")
# 1988/89 e 1991/92: tabela só com os jogos e os pontos
_POR["1988/89"].trechos, _POR["1988/89"].parcial = [], ("burkf89", 12, 29)
_POR["1988/89"].obs = "a RSSSF só traz os jogos e os pontos de cada clube (sem vitórias, empates, derrotas e gols)"
_POR["1991/92"].trechos, _POR["1991/92"].parcial = [], ("burkf92", 12, 26)
_POR["1991/92"].obs = ("a RSSSF só traz os jogos e os pontos de cada clube (e o saldo dos dois primeiros, empatados com 53: "
                       "Etoile Filante +26, ASFA-Yennenga +22)")
# 1989/90, 1990/91 e 1992/93: a tabela final, sem jogos
for _t in ("1989/90", "1990/91", "1992/93"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
    _POR[_t].obs = "a RSSSF só traz a tabela final, sem os jogos"
_POR["1990/91"].obs += ("; o ASF Bobo-Dioulasso, último, ficou na 1ª divisão (\"Apparently, ASFB were allowed to remain in "
                        "the first division\")")
# 1994 a 1997: só os 12 participantes, com o campeão e os rebaixados
for _t, _obs in (("1994", "rebaixados: USFRAN, Espérance de Ouagadougou e Bobo Sport"),
                 ("1995", "rebaixados: Jeunesse Club de Bobo-Dioulasso e FC Boulgou"),
                 ("1996", "o RC Kadiogo em 5º; rebaixados: Stade Yatenga e USFRAN"),
                 ("1997", "o RC Kadiogo em 5º; os rebaixados não são conhecidos (\"may have included AS Maya\")")):
    _POR[_t].trechos = []
    _POR[_t].obs = f"a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; {_obs}"

# ------------------------------------------------------------------------------------- anos com jogos incompletos
# 1997/98: a "Superdivision" em duas poules de 8 (só a 9ª rodada e a tabela depois dela, só com os pontos) e o torneio
# final de 6 (as rodadas 3, 6, 7 e 8, a tabela depois da 8ª e o topo da tabela final: USFA e Etoile Filante)
_POR["1997/98"].trechos = [("burkf98", 13, 91)]
_POR["1997/98"].parcial = ("burkf98", 86, 90)
_POR["1997/98"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1997/98"].obs = ("a RSSSF só traz a 9ª rodada das duas poules (de 14) e as rodadas 3, 6, 7 e 8 do torneio final de 6 (de "
                       "10), as tabelas depois delas, só com os pontos, e o topo da tabela final (1. USFA, 2. Etoile "
                       "Filante); a lista e a Wikipédia en chamam o campeão de USFAN")
# 1998/99: 22 rodadas, com resultados sem placar ("---", "ppd") e alguns só com o vencedor ("bt", "lt")
_POR["1998/99"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1998/99"].obs = ("a página tem as 22 rodadas, mas uns 20 jogos sem resultado (\"---\", adiados) e uns poucos só com o "
                       "vencedor; a classificação é a tabela final da página")
# 2000: 22 rodadas, com resultados sem placar; a tabela final da página está incompleta (só o topo e os números de
# alguns clubes); a tabela depois da 19ª rodada é completa
_POR["2000"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2000"].parcial = ("burkf00", 205, 221)
_POR["2000"].obs = ("a página tem as 22 rodadas, mas uns 25 jogos sem resultado (\"-\") ou só com o vencedor; a tabela "
                    "final da página está incompleta (sem os números do 5º ao 7º e do 12º), e a classificação é ela; a "
                    "tabela depois da 19ª rodada é completa")
# 2010/11: só a tabela final, sem os jogos
_POR["2010/11"].tabelas, _POR["2010/11"].trechos = _POR["2010/11"].trechos, []
_POR["2010/11"].obs = ("a RSSSF só traz a tabela final, sem os jogos; ninguém caiu (\"no relegation as championship is "
                       "extended to 20 clubs (in 2 groups of 10)\")")
# 2019/20: abandonada pela Covid-19 depois de 24 de 30 rodadas (decisão do Guilherme, 23/12: entra sem campeão)
_POR["2019/20"].cancelada = ("temporada abandonada pela Covid-19 depois de 24 de 30 rodadas, sem campeão nem rebaixados "
                             "(\"league abandoned on 4 May; no champions declared and no clubs relegated\"; a federação "
                             "anulou o campeonato em 5/5/2020, pela Wikipédia fr); a classificação é a tabela da "
                             "interrupção")
# 2011/12: os grupos A e B da "First Stage" (tabela e tabela de confrontos de cada grupo, sem datas) e a "Super Division"
# de 8 (as rodadas, com os jogos; a tabela de confrontos dela repete os jogos)
_POR["2011/12"].matriz = "burkf2012"
_POR["2011/12"].obs = ("os grupos A (com os clubes de Ouagadougou) e B (com os de Bobo-Dioulasso) da primeira fase só "
                       "com a tabela de confrontos (sem datas nem rodadas); a fase final (\"Super Division\") com os 4 "
                       "primeiros de cada grupo, em turno e returno")
# 2001: rodadas 7 e 8 sem os gols ("[*7] w/o goals rd 7")
_POR["2001"].obs = "a temporada foi de dezembro de 2000 a junho de 2001 (a RSSSF a chama de 2001)"

# ------------------------------------------------------------------------------------------------ sistema de pontos
# 3 pontos por vitória, 2 por empate e 1 por derrota de 1988/89 a 1992/93 ("[win 3pts, draw 2, loss 1]"; as tabelas
# fecham assim); 3-1-0 de 1997/98 em diante (as tabelas fecham assim); de 1960/61 a 1988 a RSSSF não tem tabela (fica o
# 2-1-0 da época, como nas outras ligas da África Ocidental); de 1994 a 1997 também não (fica o 3-1-0)
for _x in EDICOES:
    if _x.ano_fim <= 1988:
        _x.sistema = (2, 1, 0)
    elif _x.ano_fim <= 1993:
        _x.sistema = (3, 2, 1)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula tudo em duas metades ("1960/61" ... "2025/26"): o 2000 da RSSSF é o "1999/00", o 2001 o "2000/01", o 2002
# o "2001/02", o 2007 o "2006/07" e o 2013 o "2012/13"
_OGOL_ROTULO = {"2000": "1999/00", "2001": "2000/01", "2002": "2001/02", "2007": "2006/07", "2013": "2012/13"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
