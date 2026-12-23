"""Edições do campeonato nacional da Libéria (lbr-1): de 1963 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional (National Football Championship League, National Premiership
League, First Division), como a lista da RSSSF (tablesl/liberchamp.html, "Number of (Known) Titles (52)"): 55 edições de
1963 a 2025/26, 52 com campeão e 3 sem (1969 "competition apparently annulled", 2003 "abandoned due to civil war" e
2019/20 "abandoned", pela Covid-19). Decisões do Guilherme (23/12, opção A):
- 1956-62 (campeões "not known"; da 1956/57 só um jogo) fica de fora: a liga começa em 1963;
- os anos "no competition" (1968, 1970, 1971, 1975, 1977, 1982, 1990) não são edição; a 2026/27 (em andamento) fica de
  fora;
- 1997 e 1999 com o campeão da lista da RSSSF (LPRC Oilers e Invincible Eleven; a Wikipédia dá o contrário);
- os rótulos da lista da RSSSF: o "1999" é a página 1998/99, o "2000/01" a página 1999/2000; o "2013" é o turno único
  do 1º semestre de 2013, edição separada da 2013/14;
- 1969 entra sem campeão, com os 2 jogos que a página traz;
- as edições só com o campeão (1963 a 1988, 1991, 1995, 1997, 1998) entram, com a tabela ou a classificação incompleta
  da página quando ela existe;
- 2025/26: os jogos do Jubilee FC (incluído pela CAS depois da 9ª rodada e excluído depois da 24ª, com os resultados
  anulados) ficam de fora; vale a tabela final de 14 clubes;
- os jogos: a RSSSF é a base; o ogol confere (data e placar) de 2013/14 em diante e completa os placares que a RSSSF não
  tem (OGOL_COMPLETA).
Ficam de fora as copas (FA Cup, Knockout, Petro Trade Cup, Orange Cup), a supercopa, os torneios (County Meet,
President's Cup) e as divisões de baixo.

Temporadas: ano civil até 2009 (o "1999" e o "2000/01" com os rótulos da lista); 2010/11, 2012, 2013, 2013/14, 2015, 2016,
2016/17, 2018, 2019; duas metades de 2019/20 em diante.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (liber69, liber79 ... liber99, liber00 ... liber09,
liber2010 ... liber2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª
divisão ("National Premiership League", "First Division 2016"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga Libéria") tem os jogos de 2013/14 em diante (sem 2015, 2016, 2019/20 e 2025/26): 2ª fonte,
casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "lbr-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, os torneios ou as divisões de baixo
# (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Knock-?out|Knockout|Second Level|Third Level|"
              r"Second Division|Third Division|Tournament|Tourney|County Meet)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1963", "2000/01", "2025/26"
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


_SEM = {1968, 1970, 1971, 1975, 1977, 1982, 1990}
_LISTA = ([str(a) for a in range(1963, 1999) if a not in _SEM] + ["1999", "2000/01"]
          + [str(a) for a in range(2002, 2010)]
          + ["2010/11", "2012", "2013", "2013/14", "2015", "2016", "2016/17", "2018", "2019"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2019, 2026)])
# páginas de temporada da RSSSF (as que existem: a lista só liga estas)
_PAG = {t: f"liber{int(t[:4]) % 100:02d}" for t in ("1969", "1979", "1984", "1986", "1989", "1992", "1993", "1994",
                                                     "1996")}
_PAG.update({"1999": "liber99", "2000/01": "liber00"})
_PAG.update({str(a): f"liber{a % 100:02d}" for a in range(2002, 2010)})
_PAG.update({"2010/11": "liber2010", "2012": "liber2012", "2013": "liber2013", "2013/14": "liber2014",
             "2015": "liber2015", "2016": "liber2016", "2016/17": "liber2017", "2018": "liber2018",
             "2019": "liber2019"})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"liber{a + 1}" for a in range(2019, 2026)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    return ("National League" if a < 2002 else "National Football Championship League" if a == 2002 else
            "National Premiership League" if a < 2013 else "First Division")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ 1963 a 2000/01
# páginas só com a ordem, a ordem e os pontos, o topo ou os participantes (sem jogos): classificação incompleta
for _t, _par in {"1979": ("liber79", 12, 20), "1984": ("liber84", 12, 24), "1986": ("liber86", 12, 31),
                 "1989": ("liber89", 12, 32), "1994": ("liber94", 12, 31), "1996": ("liber96", 12, 20),
                 "1999": ("liber99", 12, 25)}.items():
    _POR[_t].trechos, _POR[_t].parcial = [], _par
_POR["1979"].obs = "a página só traz os dois primeiros (St Joseph Warriors e Mighty Barrolle), sem números"
_POR["1984"].obs = "a página só traz os 8 participantes e o campeão (Invincible Eleven)"
_POR["1986"].obs = ("a página só traz os 12 participantes, os dois primeiros com jogos e pontos (Mighty Barrolle 22 34, "
                    "Invincible Eleven 22 33) e o último (Roosters, rebaixado)")
_POR["1989"].obs = ("a página só traz a tabela final com os jogos e os pontos (sem vitórias, empates e gols); a nota da "
                    "página: \"2 points less than expected if all teams played 15 matches\"")
_POR["1994"].obs = "a página só traz o campeão (NPA Anchors) e os outros 14 participantes"
_POR["1996"].obs = "a página só traz os três primeiros (Junior Professional, Mighty Barrolle e Invincible Eleven)"
_POR["1999"].obs = ("a página (\"Liberia 1998/99\") só traz os 9 participantes, o campeão (Invincible Eleven) e os dois "
                    "rebaixados (Young Eagles e St Joseph Warriors); a liber00 marca o LPRC Oilers como \"champions "
                    "98/99\", mas a lista e a própria página dão o Invincible Eleven")
# 1992 e 1993: só as tabelas (sem jogos)
for _t in ("1992", "1993"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
_POR["1992"].obs = ("a página só traz as tabelas dos quatro grupos e da fase final (o Young Eagles e o Sparrow desistiram "
                    "na 1ª fase), sem jogos")
_POR["1993"].obs = "a página só traz a tabela final, sem jogos"
# 1969: só dois jogos e a nota da lista ("competition apparently annulled")
_POR["1969"].cancelada = "competição anulada (a lista da RSSSF: \"competition apparently annulled\")"
_POR["1969"].incompleta = "jogos incompletos (só os 2 jogos que a página traz)"
_POR["1969"].obs = ("a página só traz dois jogos entre o Bame e o St Joseph Warriors (a fonte é o antigo site "
                    "liberiansoccer.com), sem tabela")
# 2000/01: a página "Liberia 1999/2000" (a lista chama de 2000/01): as tabelas dos dois grupos e a da fase final
# ("Championship Playoff 2000/01"), com só dois jogos da fase final
_POR["2000/01"].incompleta = "jogos incompletos (só 2 jogos da fase final)"
_POR["2000/01"].obs = ("a página se chama \"Liberia 1999/2000\" e a fase final \"Championship Playoff 2000/01\"; a lista "
                       "da RSSSF chama a edição de 2000/01; só as tabelas dos dois grupos (\"Reported Table\") e a da fase "
                       "final, e dois jogos")

# ------------------------------------------------------------------------------------------------ 2002 a 2013
for _t in ("2002", "2003", "2004", "2005", "2006", "2007", "2008", "2009", "2010/11", "2013", "2015", "2016"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
# a decisão do título entre os campeões dos grupos: em 2015 em ida e volta ("Championship Playoff"), em 2018 em jogo
# único ("Championship Final"); em 2000/01 o "Championship Playoff" é a fase final em liga (o padrão do FASES)
for _t in ("2015", "2018"):
    _POR[_t].fases = [(r"^Championship (Playoff|Final)\b", "Final")]
_POR["2013"].obs = ("turno único de 12 clubes no 1º semestre de 2013 (a Wikipédia chama de 2012–13); a última rodada (a "
                    "11ª) não tem resultados e a tabela da página é a de antes dela")
_POR["2016"].obs = ("o Invincible Eleven e o NPA Anchors ficaram sem licença; o NPA Anchors voltou em fevereiro, com 3 "
                    "pontos a menos (\"NPA Anchors 3 points deducted\"), e o Invincible Eleven não quis jogar")
_POR["2003"].cancelada = "temporada abandonada em setembro de 2003 pela guerra civil (\"league abandoned in September 2003\")"
_POR["2003"].obs = "a página só traz as três primeiras rodadas (e a tabela depois delas)"
# 2012: só a tabela final, sem os gols (classificação incompleta)
_POR["2012"].trechos, _POR["2012"].parcial = [], ("liber2012", 24, 43)
_POR["2012"].obs = "a página só traz a tabela final, sem os gols e sem jogos"
# a classificação que vale é a incompleta da página (a tabela final sem os gols, ou só o topo); os jogos que a página
# traz entram, e os clubes que faltam vêm das tabelas da 1ª fase ou da soma dos jogos (importar.classificacao)
_POR["2002"].parcial = ("liber02", 278, 286)   # "Top Final Table" da fase final (Big 8): os 5 primeiros
_POR["2005"].parcial = ("liber05", 16, 27)     # "Final Table" sem os gols
_POR["2007"].parcial = ("liber07", 366, 373)   # "Top Final Table": os 3 primeiros e o 4º e o 5º com "?"
_POR["2008"].parcial = ("liber08", 133, 137)   # "Top of Table": os 2 primeiros, sem os gols
_POR["2015"].parcial = ("liber2015", 187, 198)   # "Top Final Tables": os 2 primeiros do grupo A e o 1º do B
_POR["2002"].obs = ("a fase final (\"Big 8\") só tem a tabela depois da 5ª rodada (de 7) e o topo da tabela final (LPRC "
                    "Oilers 15 pts, LISCR 14, MC Breweries 12, Mighty Barrolle 9 e o Invincible Eleven em 5º)")
_POR["2005"].obs = "a tabela final da página não tem os gols"
_POR["2007"].obs = ("a página só traz o topo da tabela final (Invincible Eleven 38 pts, Monrovia Black Star 37, LPRC "
                    "Oilers 37 e, com \"?\", MC Breweries e Gedi & Sons); os outros pela tabela da RSSSF com os resultados "
                    "conhecidos e inferidos (12 de setembro)")
_POR["2008"].obs = ("turno único com 16 inscritos, mas só uns 9 jogaram (o resto desistiu ou se recusou a jogar, em "
                    "conflito com a federação); a página só traz o topo da tabela final (Monrovia Black Star 27 pts, "
                    "Invincible Eleven 23)")
_POR["2010/11"].obs = ("turno único com 20 clubes; a página só traz uma tabela de 22 de fevereiro (depois de umas 9 "
                       "rodadas), o topo em 19 de março e o campeão (LISCR)")
_POR["2018"].obs = ("dois grupos de 5 (o FC Fassell de Sanniquellie e o Nimba FC desistiram três dias antes do começo) e a "
                    "final entre os campeões dos grupos (Barrack Young Controllers 2-2 LPRC Oilers, 4-2 nos pênaltis); "
                    "ninguém caiu nem subiu")
_POR["2015"].obs = ("dois grupos de 6 (só parte dos jogos), a final entre os campeões dos grupos (Nimba United x LISCR, "
                    "0-0 e 0-0, 3-2 nos pênaltis) e o play-off do rebaixamento entre os 5ºs (Keitrace 2-0 MC Breweries)")
_POR["2019/20"].cancelada = ("temporada parada pela Covid-19 e abandonada em 4 de maio de 2020 (\"league suspended due to "
                             "Covid-19 pandemic and abandoned on May 4\")")


# 2 pontos por vitória até 1989: a soma dos pontos da tabela de 1989 (238, 16 clubes e 15 rodadas) é a de 120 jogos a 2
# pontos menos 2 ("2 points less than expected if all teams played 15 matches"); antes, presumido (só 1986 tem pontos).
# As tabelas de 1992 em diante fecham com 3 (1991 não tem dados: 3 presumido)
for _x in EDICOES:
    if _x.ano_fim <= 1989:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_temp = {x["temporada"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_temp.get(e.temporada)


_liga_ogol()
