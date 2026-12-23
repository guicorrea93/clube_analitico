"""Edições do campeonato nacional da Guiné Equatorial (eqg-1): de 1979 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a Primera División desde 1979 (o primeiro ano em que as ligas de europeus e de
locais foram unidas), como a lista da RSSSF (tablese/eqguineachamp.html) e as Wikipédias en, fr, pt e es: 44 edições,
43 com campeão e a 2019/20 sem (abandonada pela Covid-19, entra com as tabelas e os jogos da interrupção).
Decisões do Guilherme (23/12, opção A em todas):
- de 2000 em diante entram as duas fases como fases da mesma edição: os grupos regionais da 1ª fase (Região Continental
  e Região Insular) e a "Liguilla Nacional" (em 2015/16, também o "Top 4" regional e a semifinal e a final nacionais);
- a era colonial (1948/49 a 1978: ligas separadas de europeus e de locais) fica de fora;
- 1993, 1994 e 1995 (campeão "not known" em todas as fontes, sem nenhum dado) ficam de fora;
- 2019/20 entra sem campeão, com as duas tabelas regionais da interrupção;
- 1990 entra com a tabela da Região Insular como classificação incompleta; 1987 só com o campeão (a tabela continental
  da página vai na observação);
- 1997: o campeão é o Deportivo Mongomo (com a nota da RSSSF sobre as outras fontes);
- os rótulos são os da RSSSF ("2016/17", "2017/18", "2023", "2026").
Fora também: a 2020/21 (não disputada: "Feguifut decided not to play the league this season"), a 2026/27 (em curso;
sem página na RSSSF), as copas, a supercopa, os troféus, a 2ª e a 3ª divisões e os play-offs de acesso entre o último da
1ª divisão e os da 2ª (2015 e 2015/16).

Temporadas: ano civil de 1979 a 2015; duas metades de 2015/16 a 2021/22 (a 2018/19 e a 2019/20 jogadas inteiras no
ano de fim: "only started in Jan 2019"); ano civil em "2023"; duas metades em 2023/24 e 2024/25; ano civil em "2026"
(no papel a 2025/26, começou em 21/02/2026).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (eqguinea79, 87, 90, eqguineacup97, 98, 99, eqguinea00
a 09, eqguinea2010 a eqguinea2026; a de 2015/16 é a eqguinea2016, a de 2016/17 a eqguinea2017 e assim por diante, a de
2021/22 a eqguinea2022). trechos: [(página, linha inicial, linha final)], na ordem das fases; linha inicial 0: logo depois
do título da 1ª divisão; linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga Guiné Equatorial") só
tem os jogos das liguillas de 2018/19, 2021/22 e 2023: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "eqg-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Copa|Supercopa|Trofeo|Second Level|Segunda|Tercera)\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1979", "2015/16", "2026"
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
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = ([str(a) for a in range(1979, 2016) if a not in (1993, 1994, 1995)]
          + ["2015/16", "2016/17", "2017/18", "2018/19", "2019/20", "2021/22", "2023", "2023/24", "2024/25", "2026"])
# páginas de temporada (as de antes de 2000 só existem em 1979, 1987, 1990 e de 1997 a 1999)
_PAG = {"1979": "eqguinea79", "1987": "eqguinea87", "1990": "eqguinea90", "1997": "eqguineacup97",
        "1998": "eqguinea98", "1999": "eqguinea99"}
_PAG.update({str(a): f"eqguinea{a % 100:02d}" for a in range(2000, 2010)})
_PAG.update({str(a): f"eqguinea{a}" for a in range(2010, 2016)})
_PAG.update({"2015/16": "eqguinea2016", "2016/17": "eqguinea2017", "2017/18": "eqguinea2018", "2018/19": "eqguinea2019",
             "2019/20": "eqguinea2020", "2021/22": "eqguinea2022", "2023": "eqguinea2023", "2023/24": "eqguinea2024",
             "2024/25": "eqguinea2025", "2026": "eqguinea2026"})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    return ("Primera División" if a < 2005 else "Primera División de Honor" if a < 2011 else
            "Liga Profesional" if a < 2014 else "Liga Nacional de Fútbol SEGESA" if a < 2024 else
            "Liga de Fútbol de Guinea Ecuatorial (LIFGE)")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    return Edicao(t, a0, a1, [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------- trechos com jogos
# as páginas de 2000 em diante; os anos sem jogos ficam só com o campeão (e o vice, a tabela ou a classificação
# incompleta que a página traz)
_TRECHOS = {
    "2000": [("eqguinea00", 0, 60)],         # a liguilla (os "Known Results" de baixo são de outra competição)
    "2003": [("eqguinea03", 0, 86)],
    "2004": [("eqguinea04", 0, 50)],
    "2005": [("eqguinea05", 0, 64)],
    "2007": [("eqguinea07", 0, 78)],
    "2008": [("eqguinea08", 0, 44)],
    "2010": [("eqguinea2010", 0, None)],
    "2011": [("eqguinea2011", 0, None)],
    "2012": [("eqguinea2012", 0, None)],
    "2013": [("eqguinea2013", 0, None)],
    "2014": [("eqguinea2014", 0, None)],
    "2015": [("eqguinea2015", 0, None)],
    "2015/16": [("eqguinea2016", 0, None)],
    "2016/17": [("eqguinea2017", 0, None)],
    "2018/19": [("eqguinea2019", 0, None)],
    "2019/20": [("eqguinea2020", 0, None)],
    "2021/22": [("eqguinea2022", 0, None)],
    "2023": [("eqguinea2023", 0, None)],
    "2023/24": [("eqguinea2024", 0, None)],
    "2024/25": [("eqguinea2025", 0, None)],
    "2026": [("eqguinea2026", 0, None)],
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr
# os play-offs de acesso entre o 5º de uma região e o 1º da 2ª divisão ficam de fora (como a 2ª divisão): 2015, o
# "Relegation Playoff (Insular)" (Deportivo Ebenezer x The Panther), e 2015/16, o "Promotion/Relegation Playoff" (Real
# Sanidad x Nsok-Nsomo e Deportivo Unidad x The Panther)
_POR["2015"].trechos = [("eqguinea2015", 0, 232), ("eqguinea2015", 241, None)]
_POR["2015/16"].trechos = [("eqguinea2016", 0, 253), ("eqguinea2016", 274, None)]
# 2017/18: só as tabelas "reportadas" (05/08) das duas regiões e o topo da liguilla, sem jogos
_POR["2017/18"].tabelas = [("eqguinea2018", 0, None)]

# classificação incompleta da página (só a ordem, às vezes jogos e pontos)
_POR["1990"].parcial = ("eqguinea90", 13, 25)     # "Final Ranking (Región Insular)": jogos e pontos
_POR["2001"].parcial = ("eqguinea01", 23, 27)     # "Final Ranking" da liguilla: só a ordem
_POR["2002"].parcial = ("eqguinea02", 46, 52)     # "Final Ranking" da liguilla: sem os gols
_POR["2004"].parcial = ("eqguinea04", 46, 49)     # "Top Final Ranking" do play-off nacional: os três primeiros

# anos com só parte dos jogos
for _t in ("2000", "2003", "2004", "2005", "2007", "2008", "2010", "2011", "2012", "2013", "2014"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
for _t in ("2018/19", "2026"):
    _POR[_t].incompleta = ("jogos incompletos (só os da Liguilla Nacional; da 1ª fase, a página só traz as tabelas "
                           "finais das duas regiões)")
_POR["2023"].incompleta = ("jogos incompletos (a 1ª fase da Região Continental tem só parte dos jogos; a Liguilla "
                           "Nacional está completa, com dois jogos do ogol)")
_POR["2019/20"].cancelada = ("temporada abandonada pela Covid-19 (suspensa em 16/03/2020 e abandonada em 08/06/2020) "
                             "depois de 11 rodadas da 1ª fase; a Liguilla Nacional não foi jogada e não houve campeão")

# 2 pontos por vitória em 1990 ("5 more points than warranted by 2-1-0 points system"); de 2000 em diante as tabelas
# fecham com 3; nos outros anos antigos a página não diz
_POR["1990"].sistema = (2, 1, 0)

_POR["1987"].obs = ("a página só traz o campeão (Elá Nguema, pela lista) e o topo de uma tabela que \"provavelmente é só a "
                    "da liga continental\": 1. Unión Vesper, 2. Juvenil Reyes, 3. Dragons Mongomo")
_POR["1990"].obs = ("a classificação é a tabela final da Região Insular, só com os jogos e os pontos (\"5 more points than "
                    "warranted by 2-1-0 points system\"); a página não tem dado da Região Continental")
_POR["1997"].obs = ("a página dá o Deportivo Mongomo campeão, com a nota \"other sources have Elá Nguema with Atlético Malabo "
                    "as runners-up\"; o ogol e as quatro Wikipédias também dão o Deportivo Mongomo")
_POR["2000"].obs = ("a página só traz as duas primeiras rodadas da Liguilla Nacional (8 jogos), os classificados de cada "
                    "região e o campeão; o vice é dado como \"Mangomeyen (Dvo Mongomo?)\", sem certeza, e fica de fora")
_POR["2001"].obs = ("a liguilla teve só 4 clubes (\"Sony (Elá Nguema) however insisted only 4 teams should be admitted\"); o "
                    "Café Bank Sportif desistiu depois de um jogo com o Akonanguí; a classificação é a ordem final da "
                    "página, sem números")
_POR["2002"].obs = ("a classificação é a tabela final da liguilla, sem os gols; as campanhas do Deportivo Mongomo e do "
                    "Racing de Micomeseng são \"inferred from assumed format\" (não confirmadas)")
_POR["2003"].obs = ("a página só traz alguns jogos da 1ª fase, a ordem final de cada região (Insular: Atlético Malabo, Sony "
                    "de Elá Nguema, Renacimiento, Rayo Lasser, Deportivo UNGE; Continental: Deportivo Mongomo, Unión "
                    "Vesper, Estrella de Añisok, Racing de Micomeseng, Real Boncoro de Kogo) e o campeão do play-off "
                    "nacional, sem os jogos dele")
_POR["2004"].obs = ("a classificação é o topo da tabela final do play-off nacional (Renacimiento 15 pontos em 9 jogos, Sony "
                    "de Elá Nguema 11, Akonanguí 10); o Deportivo Mongomo abandonou depois das rodadas de Bata")
_POR["2005"].obs = ("a página só traz alguns jogos da 1ª fase e o jogo da rodada final (Renacimiento 1-0 Akonanguí), sem "
                    "dizer se ela era um jogo só ou a última rodada de um grupo")
_POR["2007"].obs = ("a página só traz alguns jogos, o topo das tabelas das regiões em junho (Continental: Akonanguí e Real "
                    "Sanidad classificados; Insular: Renacimiento e Atlético Malabo) e um jogo da fase final")
_POR["2008"].obs = ("a página só traz um jogo e o topo de uma tabela de novembro (Renacimiento, Akonanguí e Sony de Elá "
                    "Nguema), com a nota \"Akonanguí apparently won championship\"")
_POR["2010"].obs = ("a classificação é a tabela do play-off nacional depois de 2 das 3 rodadas (a 3ª não tem resultado na "
                    "página), com o Deportivo Mongomo campeão; da 1ª fase, só alguns jogos da Região Insular")
_POR["2011"].obs = ("a página só traz uma rodada e o campeão: \"Top Final table: 1.Sony de Ela Nguema 22 11 9 2 42 "
                    "Champions\"")
_POR["2012"].obs = ("liga única de 16 clubes; a página só traz parte dos jogos e o topo de algumas tabelas (no fim: Sony de "
                    "Elá Nguema 72 pontos, campeão; The Panther 3º com 51; Dragón 15º com 14); The Panther e Dragón foram "
                    "excluídos e rebaixados em 02/10")
_POR["2013"].obs = ("a liguilla tem 14 dos 16 jogos (os dois da última rodada que faltam não têm resultado na página); da 1ª "
                    "fase, só as duas primeiras rodadas das duas regiões e os jogos do Leones Vegetarianos na Insular")
_POR["2014"].obs = ("a página só traz parte dos jogos da 1ª fase e as três primeiras rodadas da liguilla e um jogo da 4ª "
                    "(a tabela da liguilla, sem os gols da 2ª rodada e com o Sony de Elá Nguema campeão, para antes do "
                    "fim)")
_POR["2017/18"].obs = ("a página só traz as tabelas \"reportadas\" das duas regiões em 05/08 (não as finais) e os dois "
                       "primeiros da liguilla (Leones Vegetarianos e Deportivo Unidad)")
_POR["2018/19"].obs = "temporada 2018/19 no papel, mas jogada toda em 2019 (\"only started in Jan 2019\")"
_POR["2024/25"].obs = ("o Atlético Semu (Insular) e o Estrella de Futuro (Continental) desistiram (\"apparently withdrew\") "
                       "e não têm jogo nem linha na tabela; o Inter Litoral perdeu 3 pontos e foi expulso depois da "
                       "temporada (\"Expelled\")")
_POR["2026"].obs = ("no papel a 2025/26, mas começou só em 21/02/2026 (\"Nominally the 2025/26 season\"); a Wikipédia em "
                    "espanhol dá o The Panther campeão no quadro do topo, sem fonte (ele foi o vice da copa de 2026)")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula pelo ano civil e as temporadas de duas metades pelo ano do fim ("2016" é a 2015/16, "2019" a 2018/19,
# "2022" a 2021/22); a "2023" é a 2023
_OGOL_ROTULO = {"2015/16": "2016", "2016/17": "2017", "2017/18": "2018", "2018/19": "2019", "2019/20": "2020",
                "2021/22": "2022", "2023/24": "2024", "2024/25": "2025"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
