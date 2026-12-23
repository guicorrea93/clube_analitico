"""Edições do campeonato nacional da Guiné-Bissau (gnb-1): de 1974/75 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (Campeonato Nacional da 1ª Divisão, I
Divisão), como a lista da RSSSF (tablesg/gbischamp.html, "Championships (45; since independence)"): 50 edições, 45 com
campeão. Decisões do Guilherme (23/12, opção A):
- a era colonial (1960 a 1972, os campeonatos provinciais dos Balantas) fica de fora;
- 1977/78 entra sem campeão (anulada em 24/07/1978 pelo Conselho Superior dos Desportos), com a tabela completa; 1978/79
  com o Benfica campeão (as páginas da RSSSF e a Wikipédia fr; a en e a pt trocam os dois anos);
- 2011/12 (anulada depois da 1ª rodada) entra sem campeão, com os 5 jogos e a tabela;
- 1998 (abandonada pela guerra civil; a federação deu o título ao Sporting) entra só com o campeão;
- 1995 (cancelada depois de 17 das 26 rodadas) entra sem campeão, com os jogos e o topo da tabela da interrupção;
- os rótulos são os das páginas da RSSSF (mistos: duas metades, e ano civil em 1993, 1995 a 1998, 2000, 2002 e 2013 a
  2016); 2002 e 2002/03 são edições diferentes;
- 1996: uma edição só, com os 3 grupos (as tabelas oficiais da FFGB) e o playoff do título (sem placares; Mansabá);
- jogos de clubes excluídos: segue a tabela final da RSSSF (os jogos anulados saem da tabela e ficam com nota).
Ficam de fora 1999 e 2001 (sem competição), 2026/27 (em andamento), as copas, a 2ª e a 3ª divisões e os torneios.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (gbis75 ... gbis97, gbis00 ... gbis09, gbis2010 ...
gbis2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
("Campeonato Nacional da 1ª Divisão", "Campeonato Nacional", "I Divisão"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga Guiné-Bissau") tem os jogos de 2014/15 em diante (a "2015" da RSSSF): 2ª fonte (data e
placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "gnb-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Ta[çc]a|Supertaça|Second Level|Second level|II Divis[ãa]o|"
              r"Provincial|Tournament|Tournaments|Torneio)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1974/75", "1993", "2025/26"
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


_LISTA = ([f"{a}/{(a + 1) % 100:02d}" for a in range(1974, 1992)] + ["1993", "1993/94", "1995", "1996", "1997", "1998",
          "2000", "2002"] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2002, 2012)] + ["2013", "2014", "2015", "2016"]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2016, 2026)])
_PAG = {f"{a}/{(a + 1) % 100:02d}": f"gbis{(a + 1) % 100:02d}" for a in range(1974, 1992)}
_PAG.update({"1993": "gbis93", "1993/94": "gbis94", "1995": "gbis95", "1996": "gbis96", "1997": "gbis97",
             "2000": "gbis00", "2002": "gbis02"})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": (f"gbis{(a + 1) % 100:02d}" if a < 2009 else f"gbis{a + 1}")
             for a in range(2002, 2012)})
_PAG.update({str(a): f"gbis{a}" for a in range(2013, 2017)})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"gbis{a + 1}" for a in range(2016, 2026)})
# rótulo da lista de campeões da RSSSF (o ano do fim da temporada) -> rótulo da edição
ROTULO_LISTA: dict[str, str] = {str(a + 1): f"{a}/{(a + 1) % 100:02d}" for a in range(1974, 1992)}
ROTULO_LISTA.update({"1994": "1993/94"})
ROTULO_LISTA.update({str(a + 1): f"{a}/{(a + 1) % 100:02d}" for a in range(2002, 2012)})
ROTULO_LISTA.update({str(a + 1): f"{a}/{(a + 1) % 100:02d}" for a in range(2016, 2026)})


def _nome(t: str) -> str:
    return "I Divisão" if t >= "2009" else "Campeonato Nacional da 1ª Divisão"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# 2 pontos por vitória até 1995 (as tabelas de 1974/75 a 1995 fecham com 2; as de 1996 em diante, com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1995:
        _x.sistema = (2, 1, 0)

# ------------------------------------------------------------------------------------------------ edições especiais
_POR["1998"].obs = ("o campeonato foi abandonado pela guerra civil, e a federação deu o título ao Sporting (\"the 1998 "
                    "competition was abandoned due to civil war; the FA awarded the championship to Sporting\"); a RSSSF "
                    "não tem página da temporada")
_POR["1977/78"].cancelada = ("anulada em 24/07/1978 pelo Conselho Superior dos Desportos (a lista da RSSSF: \"not awarded "
                             "due to conflict between Benfica and FFGB\")")
_POR["1995"].cancelada = ("cancelada pela FFGB em 20/05/1995 depois de 17 das 26 rodadas, por falta de dinheiro e pela "
                          "briga entre o Benfica e a federação (\"not awarded\")")
_POR["2011/12"].cancelada = ("anulada depois da 1ª rodada (\"Championship annulled\"; a lista da RSSSF: \"no competition "
                             "due to financial problems\")")
_POR["2016"].cancelada = ("abandonada depois de 7 rodadas: suspensa e cancelada em 06/05/2016 por falta de dinheiro (a "
                          "lista da RSSSF: \"abandoned\")")
_POR["2019/20"].cancelada = ("suspensa em 19/03/2020 depois de 13 das 26 rodadas e abandonada pela Covid-19 (a lista da "
                             "RSSSF: \"abandoned\")")

# sem página da temporada (1998) ou com só o campeão e o vice (2009/10: "Champions: Sport Bissau e Benfica / Runners-up:
# FC Canchungo")
_POR["1998"].trechos = []
_POR["2009/10"].trechos = []
_POR["2009/10"].obs = "a página só traz o campeão (Benfica de Bissau), o vice (FC Canchungo) e os rebaixados"

# anos com só parte dos jogos (a página traz uns poucos resultados, ou rodadas com "-" no lugar do placar)
for _t in ("1974/75", "1976/77", "1978/79", "1980/81", "1983/84", "1984/85", "1986/87", "1988/89", "1989/90", "1990/91",
           "1991/92", "1993", "1993/94", "1995", "1996", "1997", "2006/07", "2007/08", "2008/09", "2010/11"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"

# classificação incompleta da página (só a ordem, às vezes jogos e pontos, sem os gols)
_POR["1990/91"].parcial = ("gbis91", 35, 37)     # "Final table": os dois primeiros, sem os gols ("xx")
_POR["1991/92"].parcial = ("gbis92", 199, 212)   # "Final table": jogos e pontos
_POR["1993"].parcial = ("gbis93", 307, 313)      # a última tabela: os três primeiros, o 16º e o 17º (desclassificado)
_POR["1995"].parcial = ("gbis95", 145, 151)      # "Top table" depois da 17ª rodada: os seis primeiros, só os pontos
_POR["2006/07"].parcial = ("gbis07", 190, 192)   # "Top final table": os dois primeiros, só os pontos
_POR["2007/08"].parcial = ("gbis08", 68, 72)     # "Final top table": os quatro primeiros, só os pontos
_POR["2008/09"].parcial = ("gbis09", 62, 63)     # "Top final table": só o campeão, com jogos e pontos
_POR["2010/11"].parcial = ("gbis2011", 176, 187)   # "Final Table": jogos e pontos (o Canchungo desclassificado)

# 2014: o "Promotion/Relegation Playoff" do fim (o 9º e o 10º contra dois clubes da 2ª divisão) é o acesso, como a 2ª
# divisão: fica de fora (a liga acaba na linha 244)
_POR["2014"].trechos = [("gbis2014", 0, 244)]
_POR["2014"].obs = ("o play-off de acesso (a UDIB e o Mavegro, 9º e 10º, contra o Desportivo de Mansabá e os Tigres de "
                    "Fronteira, da 2ª divisão) fica de fora: a UDIB ficou e o Mavegro caiu (\"Tigres promoted, Mavegro "
                    "relegated\"); cinco jogos não foram disputados (17 jogos por clube)")

_POR["1974/75"].obs ="a página traz 98 dos 156 jogos; a classificação é a tabela final da página"
_POR["1976/77"].obs = "a página traz parte dos jogos (rodadas com \"-\" no lugar do placar); a classificação é a tabela final"
_POR["1977/78"].obs = ("a tabela é a da anulação (\"Superior Sports Council, in the meeting of Jul 24 decided annul the "
                       "championship\"), com o Benfica de Bissau em 1º no desempate com a UDIB")
_POR["1978/79"].obs = "a página traz parte dos jogos; a classificação é a tabela final"
_POR["1980/81"].obs = "a página traz parte dos jogos; a classificação é a tabela final"
_POR["1983/84"].obs = "a página traz parte dos jogos; a classificação é a tabela final"
_POR["1984/85"].obs = "a página traz parte dos jogos; a classificação é a tabela final"
_POR["1986/87"].obs = ("dois grupos de 8 (as tabelas finais dos grupos) e a final entre os vencedores (Sporting de Bafatá "
                       "3-2 Benfica de Bissau, na prorrogação); a página traz parte dos jogos dos grupos")
_POR["1988/89"].obs = ("a página só traz parte dos jogos e o campeão (Benfica de Bissau); a última tabela completa é a da "
                       "20ª rodada (só os pontos); o FC Tombali, o FC Quínara e o Atlético de Bissorã foram desclassificados "
                       "(\"did not accept rules of the Guinea Bissau Federation\") e caíram com o Estrela Negra de Bolama")
_POR["1989/90"].obs = "a página traz parte dos jogos; a classificação é a tabela final"
_POR["1990/91"].obs = ("a página só traz duas rodadas (a 19ª e a 22ª) e os dois primeiros da tabela final (Sporting da "
                       "Guiné-Bissau e Benfica de Bissau), sem os gols")
_POR["1991/92"].obs = "a página traz parte dos jogos; a classificação é a tabela final da página, só com jogos e pontos"
_POR["1993"].obs = ("a página traz parte dos jogos e, da tabela final, só os três primeiros (Portos de Bissau, Sporting "
                    "da Guiné-Bissau e Desportivo de Gabú), o 16º (Atlético de Bissorã) e o FC Tombali, desclassificado "
                    "depois de dois W.O.; o Quínara, promovido, não jogou")
_POR["1993/94"].obs = ("a página traz parte dos jogos; a classificação é a tabela final; o Ajuda Sport Clube foi "
                       "desclassificado em 08/05/1994 (\"did not show for 2 championship games and 1 cup game\")")
_POR["1995"].obs = ("a página traz parte dos jogos de 17 rodadas, a tabela completa depois da 6ª rodada e só os seis "
                    "primeiros depois da 17ª (a classificação da interrupção, decisão do Guilherme)")
_POR["1996"].obs = ("os 24 clubes da federação em três grupos de 8 (as tabelas oficiais da FFGB de 23/05, com alguns jogos "
                    "não disputados) e o playoff do título entre os vencedores, sem placares na página (\"Mansabá won "
                    "championship. Benfica was 2nd and Mavegro was 3rd\")")
_POR["1997"].obs = ("a página só traz as duas primeiras rodadas, a tabela depois delas e o campeão (Sporting da "
                    "Guiné-Bissau) e o vice (Portos de Bissau)")
_POR["2006/07"].obs = "a página traz parte dos jogos e, da tabela final, só os dois primeiros, com os pontos"
_POR["2007/08"].obs = "a página só traz a 1ª rodada e dois jogos da 22ª, e os quatro primeiros da tabela final, com os pontos"
_POR["2008/09"].obs = ("a página só traz dois jogos e o campeão (Os Balantas de Mansôa, 36 pontos em 18 jogos); a última "
                       "tabela completa é a da 14ª rodada")
_POR["2010/11"].obs = ("a página traz poucos placares (a maioria das rodadas com \"-\"); a classificação é a tabela final, só "
                       "com jogos e pontos; o FC Canchungo foi desclassificado (\"Canchungo abd at 72'; Canchungo "
                       "disqualified\") e os jogos dele saíram da tabela")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula tudo em duas metades; a "2015" da RSSSF é o "2014/15" do ogol
_OGOL_ROTULO = {"2015": "2014/15"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
