"""Edições do campeonato nacional do Benin (ben-1): de 1969 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde 1969 (o Daomé até 1975; Championnat National, Première Division, Ligue 1, Ligue de Football Pro), como a lista da
RSSSF (tablesb/beninchamp.html, "Number of Championships (43)"): 49 edições, 43 com campeão e 6 sem campeão.
Decisões do Guilherme (23/12, opção A em todas):
- começa em 1969, o 1º campeão da lista; a era colonial (as ligas do Daomé de 1949/50 e 1958, os clubes que iam à Coupe
  d'AOF) fica de fora;
- 2000 (o nacional marcado e adiado duas vezes, sem nenhum jogo) e 2000/01 (só o "Championnat Test" regional de
  Porto-Novo) ficam de fora: "no official championship"; 1975, 1976, 1977 e 1988: "no competition"; a 2026/27 (em
  andamento) também;
- as temporadas abandonadas ou invalidadas (2004, 2008/09, 2010/11, 2014/15, 2016, 2019/20) entram sem campeão, com a
  classificação da interrupção (ou da 1ª fase);
- 1999 (o "mini tournoi" de transição) é edição normal, com o Dragons de l'Ouémé campeão;
- a temporada de janeiro a agosto de 2021 é "2021" (a RSSSF; a Wikipédia e o ogol dizem "2020/21");
- 2001/02, 2003 e 2005/06: a 1ª fase (2 grupos) e a "Super-Ligue" como fase final, com a tabela oficial (a tabela somada
  da RSSSF, com os confrontos da 1ª fase, não é oficial);
- os 2 jogos de maio de 2005 (anulados; a temporada recomeçou em novembro como 2005/06) e os resultados anulados da
  Police em 2018/19 ficam de fora (vale a tabela oficial);
- 2007: a tabela oficial (Tonnerre 71 pontos), não a calculada pelos jogos reportados;
- 2025/26: "AS Sobemap" (a RSSSF; a Wikipédia fr: "SBMP Sports").
Ficam de fora as copas, a 2ª e a 3ª divisões, os torneios regionais e os play-offs de acesso (o "Barrage" de 2005/06, só
com clubes da 1ª divisão, entra como o grupo do rebaixamento). Os clubes excluídos com todos os resultados anulados e fora
da tabela oficial ficam de fora (a Police em 2018/19, decisão do Guilherme; pela mesma regra o Vautours em 2005/06 e o
JS Ouidah em 2024/25: explicacoes.DESCARTA_CLUBE).

Temporadas: ano civil de 1969 a 1999, em 2003, 2004, 2007, 2016, 2017 e 2021; duas metades em 2001/02, 2005/06, 2008/09,
de 2009/10 a 2014/15, em 2018/19, 2019/20 e de 2021/22 a 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (benin82, benin96 ... benin99, benin02 ... benin08,
benin2010 ... benin2026). De 1969 a 1997 só o campeão (1982, 1996 e 1997 com a ordem dos primeiros); 1998 só a tabela;
2010/11 e 2011/12 só a tabela. trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da
1ª divisão (ler_rsssf.secao); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga Benin") tem os
jogos de 2009/10, 2014/15 e de 2018/19 em diante: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ben-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Supercoupe|Second Level|Third Level|Ligue 2|Ligue 3|"
              r"Ligue Amateur|Deuxi[èe]me Division|2[èe]me Division|Tournoi|Troisi[èe]me Division)\b|list of champions|"
              r"About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1969", "2001/02", "2025/26"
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


_LISTA = ([str(a) for a in range(1969, 1975)] + [str(a) for a in range(1978, 2000) if a != 1988]
          + ["2001/02", "2003", "2004", "2005/06", "2007", "2008/09", "2009/10", "2010/11", "2011/12", "2012/13",
             "2013/14", "2014/15", "2016", "2017", "2018/19", "2019/20", "2021", "2021/22", "2022/23", "2023/24",
             "2024/25", "2025/26"])
_PAG = {"1982": "benin82", "1996": "benin96", "1997": "benin97", "1998": "benin98", "1999": "benin99",
        "2001/02": "benin02", "2003": "benin03", "2004": "benin04", "2005/06": "benin05", "2007": "benin07",
        "2008/09": "benin08", "2016": "benin2016", "2017": "benin2017", "2021": "benin2021"}
for _a in range(2010, 2027):
    _t = f"{_a - 1}/{_a % 100:02d}"
    if _t in _LISTA:
        _PAG[_t] = f"benin{_a}"
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    if a < 1976:
        return "Championnat National du Dahomey"
    if a < 2009:
        return "Championnat National du Bénin"
    if a < 2012:
        return "Première Division"
    if a < 2018:
        return "Ligue 1"
    if a < 2020:
        return "Ligue 1 (Vitalor Ligue 1)"
    return "Ligue de Football Pro du Bénin"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ edições sem jogos
# 1982, 1996 e 1997: só a ordem dos primeiros (a página não traz números nem jogos)
_POR["1982"].trechos, _POR["1982"].parcial = [], ("benin82", 12, 20)    # "Top Final Table": os 5 primeiros
_POR["1996"].trechos, _POR["1996"].parcial = [], ("benin96", 34, 41)    # "Championship Playoff": a ordem dos 6
_POR["1997"].trechos, _POR["1997"].parcial = [], ("benin97", 12, 17)    # "Top Final Table": os 3 primeiros
_POR["1982"].obs = "a página só traz os cinco primeiros da tabela final, sem os números"
_POR["1996"].obs = ("a página só traz os dois grupos da 1ª fase (sem números; os três primeiros de cada um se "
                    "classificaram) e a ordem do \"Championship Playoff\" (o Toffa desclassificado), sem jogos")
_POR["1997"].obs = ("a página só traz os três primeiros da tabela final (Mogas 90, Dragons de l'Ouémé e ASACO), sem os "
                    "números, os outros participantes e os rebaixados (Olympic de Porto-Novo e Entente Forces Armées)")
# 1998, 2010/11 e 2011/12: só a tabela (sem jogos)
for _t in ("1998", "2010/11", "2011/12"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
_POR["1998"].obs = "a RSSSF só traz a tabela (\"Source: Africa Soccer\"), sem jogos; os clubes não jogaram o mesmo número de jogos"

# ------------------------------------------------------------------------------------------------ edições sem campeão
_POR["2004"].cancelada = ("a \"Super-Ligue\" (a fase final) foi cancelada pela federação e o título não foi dado: fica a "
                          "1ª fase completa")
_POR["2008/09"].cancelada = ("o campeonato de transição foi declarado inválido em 2/7/2009 (\"transitional championship, "
                             "declared invalid\")")
_POR["2010/11"].cancelada = ("abandonado em abril de 2011 pelos conflitos entre clubes e a federação; a RSSSF só traz a "
                             "tabela da interrupção, sem jogos")
_POR["2014/15"].cancelada = "abandonado depois da 10ª rodada (\"season abandoned\"); fica a tabela da interrupção"
_POR["2016"].cancelada = "abandonado antes da fase final (\"abandoned\"); fica a 1ª fase completa"
_POR["2019/20"].cancelada = ("suspenso pela Covid-19 e anulado em 29/6/2020: sem campeão, sem acesso e sem rebaixamento; "
                             "fica a tabela da interrupção")

# 2005/06: a rodada de maio de 2005 ("Round 1 - as originally announced", 2 jogos) foi anulada e a temporada recomeçou
# em novembro ("Matches annulled and season restarted in November"): o trecho começa depois dela (decisão do Guilherme,
# 23/12; as tabelas do topo da página se repetem depois das rodadas)
_POR["2005/06"].trechos = [("benin05", 73, None)]
_POR["2005/06"].obs = ("os 2 jogos de maio de 2005 (Dynamo 0-0 Energie e JAM 0-1 Postel, a 1ª rodada \"as originally "
                       "announced\") foram anulados e ficam de fora: a temporada recomeçou em novembro")

# 2007: a classificação é a "Official Final Table" (sem os gols, só o saldo; decisão do Guilherme, 23/12); a "Final Table
# (based on reported results)" é a conferência dos jogos
_POR["2007"].parcial = ("benin07", 503, 523)
_POR["2007"].obs = ("a classificação é a tabela oficial da página (\"Official Final Table\", sem os gols: só o saldo), "
                    "com resultados dados fora de campo que faltam na lista de jogos (\"presumably 3 matches were awarded "
                    "0-0 losses against both teams\"); os jogos são conferidos com a tabela calculada pela RSSSF (\"based on "
                    "reported results\"). Espoir e JAM caíram, mas \"eventually no clubs were relegated\"")

# 2021 a 2023/24: 4 zonas, depois a "Super Ligue Pro" (o título) e a "Super Ligue Suite" / "Ligue Pro Suite" (o
# rebaixamento, em 2 grupos); em 2021 e 2021/22 a final entre os primeiros dos dois grupos de baixo não é a do título
_POR["2021"].fases = [(r"^Final \[Jun 26", "Final da Super Ligue Suite")]
_POR["2021/22"].fases = [(r"^Ligue Pro Suite Final", "Final da Ligue Pro Suite")]
_POR["2021"].obs = ("34 clubes (os da 1ª e da 2ª divisões de 2019/20) em 4 zonas; os 3 primeiros de cada zona jogam a "
                    "\"Super Ligue Pro\" (o título) e os outros a \"Super Ligue Suite\" (2 grupos e a final entre os "
                    "primeiros); \"all clubs remain at the top level for 2021/22\"")
# 2024/25: 2 zonas de 18 e a final entre os primeiros ("Championship Playoff", um jogo)
_POR["2024/25"].fases = [(r"^Championship Playoff\s*$", "Final")]
# clubes excluídos com todos os resultados anulados: os jogos deles ficam de fora (explicacoes.DESCARTA_CLUBE)
_POR["2018/19"].obs = ("os jogos da AS Police, desclassificada depois de dois W.O. com todos os resultados anulados, ficam "
                       "de fora (decisão do Guilherme, 23/12); vale a tabela oficial, de 18 clubes")
_POR["2024/25"].obs = ("2 zonas de 18 (a Zona B com 17 depois da exclusão do JS Ouidah, rebaixado à 3ª divisão no meio da "
                       "temporada com todos os resultados anulados: os jogos dele ficam de fora, como os da Police em "
                       "2018/19) e a final entre os primeiros, decidida nos pênaltis")
_POR["2005/06"].obs += ("; os jogos do Vautours d'Hillacondji, que desistiu na 1ª fase com os resultados anulados, também "
                        "ficam de fora")

# 1999: o "Mini Tournoi" de transição (4 grupos de 3, semifinais e final); a disputa do 5º lugar não tem placar
_POR["1999"].obs = ("\"Mini Tournoi de Football\", \"to bridge a transition period until the resurrection of the league\": "
                    "4 grupos de 3, semifinais e final; a disputa do 5º lugar (Variétés x UNB e Buffles x Postel) não tem "
                    "placar na página e fica de fora")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano final, deslocado em relação à RSSSF ("2010" é a 2009/10, "2020/21" é a 2021, "2024/25" é a
# liga-benin-2025): o rótulo do seletor -> temporada do pacote; só as edições com jogos no ogol
OGOL_ROTULO = {"2009/10": "2009/10", "2014/15": "2014/15", "2018/19": "2018/19", "2019/20": "2019/20", "2021": "2020/21",
               "2021/22": "2021/22", "2022/23": "2022/23", "2023/24": "2023/24", "2024/25": "2024/25",
               "2025/26": "2025/26"}
# id da edição do ogol, quando o seletor dá outro rótulo (visto em 22/12/2026)
OGOL_ID = {"2009/10": 11040, "2014/15": 80272, "2018/19": 135652, "2019/20": 150098, "2021": 159964, "2021/22": 161580,
           "2022/23": 169987, "2023/24": 179548, "2024/25": 195241, "2025/26": 207030}


def _liga_ogol() -> None:
    for e in EDICOES:
        e.ogol_id = OGOL_ID.get(e.temporada)


_liga_ogol()
