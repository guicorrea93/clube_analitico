"""Edições do campeonato nacional do Togo (tog-1): de 1961 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde a independência (Championnat National de 1ère Division), como a lista da RSSSF (tablest/togochamp.html,
"Championships (55; since independence (April 1960))"): 56 edições, 55 com campeão e 2000 sem campeão ("not finished": a
1ª fase foi jogada, a Super-Division não). Decisões do Guilherme (23/12, opção A):
- a era colonial (1934 a 1960, 17 títulos) fica de fora: começa em 1961;
- 1963 ("not known"; "not held" nas Wikipédias en e fr) fica de fora; os anos sem competição (1977, 1991, 1998, 2008,
  2010 e 2015) também;
- 2000 entra sem campeão, com a classificação parcial das duas poules (o top 4 com pontos; os outros só com o nome);
- o Lomé 1 (o superclube de 1974 a 1977, fusão de Etoile Filante, Modèle e Dynamic Togolais) é um clube próprio, com 3
  títulos; o AS Douane e o AS OTR são o mesmo clube (renomeado por volta de 2016);
- rótulos da RSSSF: "1980/81" (a 1980 do Agaza é outra edição) e "2021" (abril a junho de 2021); o "1999" da lista é a
  página "Togo 1998/99";
- 1979 e 1980 ("presumably knock-out or mini-group format, not as single nationwide league") entram com o campeão e o
  vice, como títulos nacionais.
Ficam de fora as copas (Coupe du Togo, Coupe de l'Indépendance, Royals Cup), as supercopas, a 2ª e a 3ª divisões e os
torneios de pré-temporada.

Temporadas: ano civil de 1961 a 1980; 1980/81; ano civil de 1982 a 2002 (a "1999" é a 1998/99); duas metades de 2003/04
a 2006/07; 2009 (ano civil, a página "togo09"); 2011/12; 2013 e 2014 (ano civil); duas metades de 2016/17 a 2019/20;
2021 (ano civil); duas metades de 2021/22 a 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (togo79 ... togo99, togo00 ... togo09, togo2012 ...
togo2026); de 1961 a 1978, 1982, 1986 e 1987 não há página (só o campeão da lista). trechos: [(página, linha inicial,
linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Première Division", "Championnat National de 1ère
Division"); linha final None: a copa ou outra competição (FIM_PADRAO). Os jogos só começam em 2001; antes, tabelas
(tabelas), classificações incompletas (parcial) ou só o campeão. O ogol ("Campeonato do Togo") tem os jogos de 2017/18
em diante: 2ª fonte (data e placar), casado em outras_fontes. A 2011/12, que a RSSSF só tem com a tabela final, tem os
jogos do Flashscore (flashscore.py; decisão do Guilherme, 26/12/2026): a classificação continua a da tabela da RSSSF.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "tog-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Supercoupe|Second Level|Third Level|Deuxième|"
              r"Troisième|Tournament|Tournoi)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1961", "1980/81", "2025/26"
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
    flashscore: bool = False                                      # jogos do Flashscore (flashscore.py): só a 2011/12

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None and not self.flashscore


_LISTA = ([str(a) for a in range(1961, 1977) if a != 1963] + ["1978", "1979", "1980", "1980/81"]
          + [str(a) for a in range(1982, 1998) if a != 1991]
          + ["1999", "2000", "2001", "2002", "2003/04", "2004/05", "2005/06", "2006/07", "2009", "2011/12", "2013",
             "2014", "2016/17", "2017/18", "2018/19", "2019/20", "2021", "2021/22", "2022/23", "2023/24", "2024/25",
             "2025/26"])
# página da RSSSF de cada edição (as que têm página; a lista de campeões liga todas)
_PAG = {"1979": "togo79", "1980": "togo80", "1980/81": "togo81", "1983": "togo83", "1984": "togo84", "1985": "togo85",
        "1988": "togo88", "1989": "togo89", "1990": "togo90", "1992": "togo92", "1993": "togo93", "1994": "togo94",
        "1995": "togo95", "1996": "togo96", "1997": "togo97", "1999": "togo99", "2000": "togo00", "2001": "togo01",
        "2002": "togo02", "2003/04": "togo03", "2004/05": "togo05", "2005/06": "togo06", "2006/07": "togo07",
        "2009": "togo09", "2011/12": "togo2012", "2013": "togo2013", "2014": "togo2014", "2016/17": "togo2016",
        "2017/18": "togo2018", "2018/19": "togo2019", "2019/20": "togo2020", "2021": "togo2021", "2021/22": "togo2022",
        "2022/23": "togo2023", "2023/24": "togo2024", "2024/25": "togo2025", "2025/26": "togo2026"}
# páginas com os jogos da 1ª divisão (2001 em diante; 2011/12 só tem a tabela final)
_COM_JOGOS = {"2001", "2002", "2003/04", "2004/05", "2005/06", "2006/07", "2009", "2013", "2014", "2016/17", "2017/18",
              "2018/19", "2019/20", "2021", "2021/22", "2022/23", "2023/24", "2024/25", "2025/26"}
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if t in _COM_JOGOS else [], "Championnat National de 1ère Division")


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ----------------------------------------------------------------------------------------- 1961 a 2000: sem jogos
for _t in [str(a) for a in range(1961, 1977) if a != 1963] + ["1978", "1982", "1986", "1987"]:
    _POR[_t].obs = "a RSSSF não tem página da temporada: só o campeão da lista"
_POR["1974"].obs = _POR["1975"].obs = _POR["1976"].obs = (
    "a RSSSF não tem página da temporada: só o campeão da lista. O Lomé 1 é o superclube da reforma de 1974 (fusão de "
    "Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club), desfeito em 1978")
_POR["1982"].obs = ("a RSSSF não tem página da temporada: só o campeão e o vice da lista (\"[runners-up: ASFOSA "
                    "(Lomé)]\")")
_POR["1979"].obs = _POR["1980"].obs = (
    "a página só traz o campeão e o vice (\"Top Final Ranking\"; \"presumably played in knock-out or mini-group format, "
    "not as single nationwide league\")")
_POR["1985"].obs = "a página só traz o campeão (\"Champions: ASFOSA Lomé\")"
# tabelas finais sem jogos
_POR["1980/81"].tabelas = [("togo81", 14, 31)]
_POR["1980/81"].obs = ("primeira liga nacional (\"first ever nationwide league\"); a página só traz a tabela final, sem "
                       "jogos; o Tondja Sport (Lama-Kara) desistiu depois de 7 rodadas (\"withdrew after 7 rounds\") e "
                       "não está na tabela")
_POR["1995"].tabelas = [("togo95", 13, 25)]
_POR["1995"].obs = "a página só traz a tabela final, sem jogos"
_POR["1997"].tabelas = [("togo97", 12, 26)]
_POR["1997"].obs = "a página só traz a tabela final, sem jogos; ninguém caiu (\"No teams relegated\")"
_POR["1999"].tabelas = [("togo99", 13, 40)]
_POR["1999"].obs = ("a página é \"Togo 1998/99\": as tabelas dos dois grupos da 1ª fase com 5 jogos por clube (a "
                    "página não traz a 1ª fase inteira) e o campeão do playoff de 6 (\"Top-3 of each group qualify for "
                    "championship playoff (10 rounds)\"), sem a tabela do playoff; o Dynamic Togolais foi o 5º do "
                    "playoff")
# classificações incompletas (posição e, às vezes, jogos e pontos; os outros participantes só com o nome)
_POR["1983"].parcial = ("togo83", 13, 27)
_POR["1983"].obs = "a página só traz a ordem e os pontos da tabela final, sem os jogos"
_POR["1984"].parcial = ("togo84", 13, 25)
_POR["1984"].obs = ("a página só traz os quatro primeiros com os pontos três rodadas antes do fim (\"Table with 3 rounds "
                    "left to play\") e os outros participantes sem posição (\"9 clubs in total, Agaza won title\")")
_POR["1988"].parcial = ("togo88", 12, 26)
_POR["1988"].obs = ("a página só traz o campeão, o último (Modèle, rebaixado) e os outros participantes sem posição")
_POR["1989"].parcial = ("togo89", 32, 45)
_POR["1989"].obs = ("a página só traz a ordem, os jogos e os pontos da tabela final; o Gomido foi excluído no 2º turno "
                    "(\"had all matches declared losses\"); a tabela de junho (9 rodadas) fica de fora")
_POR["1990"].parcial = ("togo90", 12, 25)
_POR["1990"].obs = "a página só traz a ordem, os jogos e os pontos da tabela final"
_POR["1992"].parcial = ("togo92", 13, 27)
_POR["1992"].obs = ("a página só traz o campeão e os outros participantes sem posição; os dois abaixo da linha (Foadan e "
                    "Sarasport) caíram (a página de 1993 não tem nenhum dos dois)")
_POR["1993"].parcial = ("togo93", 13, 27)
_POR["1993"].obs = "a página só traz o campeão, os outros participantes sem posição e o rebaixado (ASFOSA)"
_POR["1994"].parcial = ("togo94", 13, 26)
_POR["1994"].obs = ("a página só traz os quatro primeiros (o 2º sem os pontos), os outros participantes sem posição e os "
                    "dois rebaixados (Okiti e Foadan)")
_POR["1996"].parcial = ("togo96", 13, 26)
_POR["1996"].obs = ("a página só traz os três primeiros com os pontos (o 2º e o 3º sem o número da posição) e os outros "
                    "participantes sem posição; o Semassi aparece como \"suspended\"")
# 2000: a 1ª fase (2 poules de 8, 14 rodadas) foi jogada; a Super-Division não; entram os 2 jogos do rebaixamento
_POR["2000"].parcial = ("togo00", 35, 59)
_POR["2000"].trechos = [("togo00", 75, 80)]
_POR["2000"].cancelada = ("temporada não terminada: a Super-Division (os 3 primeiros de cada poule) \"was not played due "
                          "to financial reasons\" (RSSSF: \"not finished\")")
_POR["2000"].obs = ("classificação parcial das duas poules depois das 14 rodadas (só os 4 primeiros de cada uma com os "
                    "jogos, os pontos e o saldo; os outros só com o nome), pela posição na poule e pelos pontos; entram "
                    "os dois jogos do play-off do rebaixamento que a página traz; o Dumas e o Entente II caíram mesmo "
                    "assim (\"In spite of these results, Dumas and Entente II were relegated\")")
_POR["2000"].incompleta = "jogos incompletos (só os dois jogos do play-off do rebaixamento)"
# 2001: dois grupos de 8 (as tabelas com o saldo no lugar dos gols) e a Super Division (os 3 primeiros de cada grupo)
_POR["2001"].incompleta = "jogos incompletos (a 1ª fase sem as rodadas 4, 6 e 7; a Super Division inteira)"
_POR["2001"].obs = ("as tabelas dos grupos da 1ª fase trazem o saldo no lugar dos gols (a classificação dos clubes que "
                    "não foram à Super Division sai delas)")
# 2002: a tabela final só tem os pontos (e o saldo dos dois primeiros); a tabela depois da 15ª rodada fica de fora
_POR["2002"].parcial = ("togo02", 388, 408)
_POR["2002"].incompleta = "jogos incompletos (a 16ª rodada e alguns jogos de outras sem resultado)"
_POR["2002"].obs = ("a tabela final da página só traz a ordem e os pontos (e o saldo do AS Douane e do Maranatha, "
                    "empatados com 63); a tabela depois da 15ª rodada fica de fora")
_POR["2005/06"].obs = ("a temporada acabou com jogos não disputados (a tabela tem de 25 a 28 jogos por clube); o Kakadlé "
                       "desistiu no começo (\"Withdrew\") e não está na tabela")
_POR["2019/20"].obs = ("parado pela Covid-19 depois da 20ª rodada (de 26) e encerrado em 26 de maio de 2020: \"standings "
                       "after round 20 considered final\"; a federação declarou o ASKO campeão; ninguém caiu (\"no clubs "
                       "relegated; top level extended to 16 clubs\")")
# 2011/12: a página da RSSSF só traz a tabela final; os 240 jogos vêm do Flashscore (decisão do Guilherme, 26/12/2026:
# importar com a divergência registrada; a classificação é a da tabela da RSSSF)
_POR["2011/12"].tabelas = [("togo2012", 20, 50)]
_POR["2011/12"].flashscore = True
_POR["2011/12"].obs = ("a página da RSSSF só traz a tabela final (a classificação); os 240 jogos são do Flashscore "
                       "(decisão do Guilherme, 26/12/2026). 11 das 16 linhas da tabela fecham com os jogos; não fecham, nos "
                       "resultados e nos gols, AS OTR (então AS Douane), Gomido, AC Barracuda (então AS Togo-Port) e "
                       "Foadan, e, só nos gols, Okiti: quatro placares diferentes explicariam as cinco (nota nos jogos), "
                       "sem 3ª fonte para dizer qual está certo")

# 2 pontos por vitória até 1993 (as tabelas de 1980/81, 1989 e 1990 fecham com 2; a de 1994 já tem 49 pontos em 18
# jogos, e as de 1995 em diante fecham com 3; 1992 e 1993 não têm números)
for _x in EDICOES:
    if _x.ano_fim <= 1993:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula as temporadas de ano civil pelas duas metades ("2020/21" é a 2021); só tem jogos de 2017/18 em diante
_OGOL_ROTULO = {"2021": "2020/21"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
