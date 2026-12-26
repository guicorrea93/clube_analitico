"""Edições do campeonato nacional do Níger (nig-1): de 1966 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (Championnat National, Ligue 1,
Superligue), como a lista da RSSSF (tablesn/nigerchamp.html, "Championships (55; since independence)"): 56 edições, 55
com campeão e 2019/20 sem campeão ("abandoned and annulled on May 5; no champions declared").
Decisões do Guilherme (23/12, opção A em todas):
- a era colonial (1952/53 a 1955/56, Renaissance Elmina; fonte: um fórum) fica de fora; de 1960 a 1965 nada se sabe;
- 1972, 1979, 1995 ("no competition") e 2002 (cancelado em março por falta de dinheiro) ficam de fora; 2026/27 (em
  andamento) também;
- 2019/20 (abandonada e anulada pela Covid-19) entra sem campeão, com os jogos e a tabela da interrupção;
- o Secteur 6 e o Secteur 7 (1966 a 1973) são o Olympic FC e o Sahel SC, com o nome da época; o AS-FNIS é o AS GNN
  (troca de nome em 2010);
- o rótulo de 1988 é "1988", como a lista (a página niger88 diz "Niger 1987/88");
- os anos com dados parciais entram com o que a página tem (jogos, tabelas e o campeão).
Ficam de fora as copas, a 2ª divisão (Deuxième Division, Ligue Nationale), as ligas regionais e a repescagem com a 2ª
divisão ("Promotion/Relegation Playoff").

Temporadas (como a lista da RSSSF): ano civil de 1966 a 1996; 1997/98; ano civil de 1999 a 2004 (a "2004" começou em
27/12/2003); 2004/05, 2005/06 e 2006/07 em duas metades; ano civil em 2008, 2009 e 2010; duas metades de 2010/11 em
diante. Há duas sobreposições de rótulo, ambas reais: "2004" e "2004/05"; "2010" e "2010/11".

Fontes dos jogos por edição: a página de cada temporada da RSSSF (niger88 ... niger99, niger00 ... niger09, niger2010 ...
niger2026; de 1966 a 1987 e em 1990 não há página: só o campeão da lista). trechos: [(página, linha inicial, linha
final)]; linha inicial 0: logo depois do título da 1ª divisão ("Championnat national de première division", "Ligue 1",
"Superligue"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Campeonato do Níger") só tem os jogos
de 2016/17 a 2022/23 (menos 2019/20): 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "nig-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Supercoupe|Deuxième|Division 2|Ligue Nationale|"
              r"Ligues Régionales|Tournament|Tournoi)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1966", "1997/98", "2025/26"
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
    # classificação incompleta da página: (página, linha inicial, linha final) ou uma lista delas (a primeira dá as
    # primeiras posições; os clubes que faltam vêm das outras, pela posição e pelos pontos)
    parcial: tuple[str, int, int] | list[tuple[str, int, int]] | None = None
    cancelada: str = ""
    incompleta: str = ""
    # fases completas de uma edição com jogos incompletos: as tabelas delas são conferidas com a soma dos jogos
    confere: set[str] = field(default_factory=set)
    sistema: tuple[int, int, int] = (3, 1, 0)
    # pontos de uma fase que não segue o sistema da edição (2003: 3-2-1 nos grupos e 3-1-0 na fase final)
    sistema_fase: dict[str, tuple[int, int, int]] = field(default_factory=dict)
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


_FORA = {1972, 1979, 1995}   # "no competition" na lista da RSSSF
_LISTA = ([str(a) for a in range(1966, 1997) if a not in _FORA] + ["1997/98", "1999", "2000", "2001", "2003", "2004",
          "2004/05", "2005/06", "2006/07", "2008", "2009", "2010"] + [f"{a}/{(a + 1) % 100:02d}" for a in range(2010, 2026)])
# página de cada temporada (de 1966 a 1987 e em 1990 não há página; a niger00 só tem texto)
_PAG = {"1988": "niger88", "1989": "niger89", "1991": "niger91", "1992": "niger92", "1993": "niger93",
        "1994": "niger94", "1996": "niger96", "1997/98": "niger98", "1999": "niger99", "2001": "niger01",
        "2003": "niger03", "2004": "niger04", "2004/05": "niger05", "2005/06": "niger06", "2006/07": "niger07",
        "2008": "niger08", "2009": "niger09", "2010": "niger2010"}
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"niger{a + 1}" for a in range(2010, 2026)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(t: str) -> str:
    a = int(t[:4])
    return "Championnat National" if a <= 2009 or t == "2010" else "Ligue 1" if a <= 2017 else "Superligue"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

for _t in [x for x in _LISTA if int(x[:4]) <= 1987 or x == "1990"]:
    _POR[_t].obs = "a RSSSF só traz o campeão (não há página da temporada)"
_POR["2000"].trechos = []   # a página só descreve as fases, sem jogos nem tabelas
_POR["2000"].obs = ("a página só traz o campeão e a descrição das fases (1ª fase em dois grupos até 24/07; a Super "
                    "Division de seis clubes em turno único a partir de 15/09: Olympic, Sahel, Urana, JS Ténéré, AS FAN e "
                    "US Gendarmerie), sem jogos nem tabelas; rebaixados: Zumunta e Aigle d'Agadez")

# ------------------------------------------------------------------------------------------------ 1988 a 2001
# 1988: a página ("Niger 1987/88") só traz a tabela depois da 10ª rodada (14 clubes, só jogos e pontos: não é a final) e
# os jogos da 11ª rodada; a classificação fica só com o campeão da lista (importar.SO_CAMPEAO)
_POR["1988"].trechos = [("niger88", 29, 35)]
_POR["1988"].incompleta = "jogos incompletos (só a 11ª rodada)"
_POR["1988"].obs = ("a página só traz a tabela depois da 10ª rodada (só jogos e pontos: Abzin 16, Zumunta e Espoir 15, "
                    "Nassara e Olympic 14, Sahel 12, Rahama 11, Fadelco 9, Akokana 8, Liberté 7, Niya e Lada 6, Ader 5, "
                    "Yadio 2) e os jogos da 11ª rodada; o jogo Rahama x Niya fica de fora (o placar da página, \"2-ß\", "
                    "não se lê); campeão: Zumunta (a lista e a página)")
# 1989: só a tabela do playoff final (jogos e pontos; "NB: one point too many")
_POR["1989"].parcial = ("niger89", 16, 20)
_POR["1989"].obs = ("a página só traz a tabela do playoff final (4 clubes, só jogos e pontos) e a nota \"one point too "
                    "many; possibly one club received a bonus point for its performance in the regular season\"")
# 1991: a tabela final, com três pontuações em dúvida na própria página ("47 (46?)") e o Alkali Nassara desclassificado
_POR["1991"].parcial = ("niger91", 14, 24)
_POR["1991"].obs = ("a página só traz a tabela final; ela mesma põe em dúvida três pontuações (Sahel \"47 (46?)\", "
                    "Zumunta \"44 (45?)\", Espoir \"30 (31?)\"; as contas 3-2-1 dão os números entre parênteses); o "
                    "Alkali Nassara foi desclassificado (\"disqualified\", sem números)")
# 1992: só jogos e pontos
_POR["1992"].parcial = ("niger92", 14, 24)
_POR["1992"].obs = "a página só traz a tabela final com os jogos e os pontos"
# 1993: a 1ª fase (três grupos) só com os participantes; a tabela do playoff final é a classificação
_POR["1993"].tabelas = [("niger93", 33, 46)]
_POR["1993"].trechos = []
_POR["1993"].obs = ("a página só traz a tabela do playoff final (6 clubes) e os participantes da 1ª fase, sem jogos nem "
                    "números (Jangorzo, Liberté, Dan Baskoré, Espoir, Akokana e Baguezam ficaram nos grupos); no "
                    "playoff, o Ader perdeu um jogo e o Aigle dois por W.O. (\"counted as (goalless) wins for their "
                    "opponents\")")
# 1994: só os três primeiros da final ("Championship Final: 1.Sahel 2.Olympic 3.Zumunta")
_POR["1994"].parcial = ("niger94", 14, 17)
_POR["1994"].trechos = []
_POR["1994"].obs = "a página só traz os três primeiros da fase final (Sahel, Olympic e Zumunta), sem números"
# 1996: só a final
_POR["1996"].trechos = [("niger96", 12, 16)]
_POR["1996"].incompleta = "jogos incompletos (só a final)"
_POR["1996"].obs = "a página só traz a final (Sahel SC 3-2 JS Ténéré)"
# 1997/98: os dois jogos da rodada final do playoff e a ordem dos quatro primeiros
_POR["1997/98"].trechos = [("niger98", 14, 19)]
_POR["1997/98"].parcial = ("niger98", 22, 26)
_POR["1997/98"].incompleta = "jogos incompletos (só a rodada final do playoff)"
_POR["1997/98"].obs = ("a página só traz os dois jogos da rodada final do playoff (29/09, em Niamey) e a ordem dos "
                       "quatro primeiros (Olympique, JS Ténéré, Sahel e ASFAN), sem números")
# 1999: só os pontos da Super Division
_POR["1999"].parcial = ("niger99", 16, 22)
_POR["1999"].trechos = []
_POR["1999"].obs = "a página só traz a tabela da Super Division (6 clubes) com os pontos"
# 2001: 1ª fase em dois grupos de seis (muitos jogos sem resultado, "---"; os clubes da liga de Niamey boicotaram até
# 24/03) e a Super League de seis clubes em Zinder; as tabelas dos grupos só têm jogos e pontos
for _t in ("1989", "1991", "1992"):   # (páginas sem jogos)
    _POR[_t].trechos = []
_POR["2001"].trechos = [("niger01", 26, 227)]
_POR["2001"].parcial = [("niger01", 185, 191), ("niger01", 156, 162), ("niger01", 164, 170)]
_POR["2001"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2001"].obs = ("os cinco clubes da liga de Niamey (Olympique, Sahel, AS FAN, AS FNIS e Liberté) boicotaram o "
                    "campeonato em protesto contra o rebaixamento do Zumunta; só o Liberté voltou, e a 1ª fase ficou com "
                    "12 clubes; a US Gendarmerie abandonou em 07/05 (W.O. nos jogos seguintes); as tabelas dos grupos só "
                    "têm jogos e pontos (\"group B is 5 points short, due to forfaits Gendarmerie\"); a Super League "
                    "(Zinder, 18 a 28/08) é a fase final")

# ------------------------------------------------------------------------------------------------ 2003 a 2012/13
_POR["2003"].obs = ("1ª fase em dois grupos de dez (os três primeiros de cada para a fase final, a \"Super Division\", em "
                    "Niamey; os dois últimos rebaixados; os 8ºs para uma repescagem que a página não traz); as tabelas "
                    "não contam os gols de alguns jogos (\"w/o goals of various matches\"); 3-2-1 na 1ª fase e 3-1-0 na "
                    "fase final; vários clubes perderam 1 ponto por W.O. ou jogador irregular (o [-1] das tabelas)")
_POR["2004"].obs = ("1ª fase em dois grupos de oito; no grupo A, o Olympic, a JS Ténéré e o Entente foram desclassificados "
                    "(\"forfeiting more than three times\"; os jogos deles foram anulados) e o Alkali Nassara ficou em "
                    "último no grupo B pelo regulamento (art. 66); a Super Division em dois grupos de cinco, semifinais, "
                    "3º lugar (Urana 1-0 Akokana) e final (Sahel SC 4-0 AS-FNIS)")
_POR["2004/05"].obs = ("a fase final (\"Superdivision\", os três primeiros de cada grupo) não tem jogos nem tabela na "
                       "página: só o campeão (AS-FNIS); a classificação dos outros clubes é a da 1ª fase")
# 2005/06: a 1ª fase sem jogos nem tabelas (só o texto: JS Ténéré e Alkali Nassara rebaixados, com protesto); o "Play
# Off" de 06/09 (Entente x AS Madaoua) é a repescagem com a 2ª divisão (fica de fora); a fase final inteira
_POR["2005/06"].trechos = [("niger06", 50, 87)]
_POR["2005/06"].incompleta = "jogos incompletos (só a fase final)"
_POR["2005/06"].confere = {"Fase final"}
_POR["2005/06"].obs = ("a 1ª fase (dois grupos de sete) não tem jogos nem tabelas na página; ela diz que a JS Ténéré, que "
                       "ganhou em campo, perdeu fora de campo os jogos com AS Police, Espoir, Jangorzo e Zumunta e caiu "
                       "com o Alkali Nassara (os dois protestaram); a repescagem com a 2ª divisão (Entente x AS Madaoua, "
                       "06/09) fica de fora; a classificação é a da fase final (6 clubes)")
# 2006/07: liga de 16 em turno e returno com muitas rodadas sem informação ("no infos."); as tabelas da página são do meio
# da temporada (a da 28ª rodada só com parte dos clubes); "NB: Espoir FC (Zinder) finished second behind Sahel SC"
_POR["2006/07"].parcial = ("niger07", 181, 197)
_POR["2006/07"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2006/07"].obs = ("a página só traz parte das rodadas (2, 3, 4, 7, 8 e de 10 a 14 sem informação; de 16 a 30, um "
                       "ou dois jogos) e tabelas do meio da temporada; a classificação é a da tabela depois da 28ª rodada "
                       "(de 30; só 11 dos 16 clubes), com o Espoir em 2º pela nota da página (\"Espoir FC (Zinder) "
                       "finished second behind Sahel SC\"; ele não aparece no topo dessa tabela)")
_POR["2008"].obs = ("1ª fase em quatro grupos de cinco (os dois primeiros para a Super Ligue de oito; os quintos para "
                    "uma repescagem entre eles); as tabelas dos grupos não contam os gols de um ou outro jogo")
# 2009: a 1ª fase inteira; da Super Huit (turno e returno de oito) faltam as rodadas 8, 9, 11, 12 e 13 e a tabela final
# não tem os gols
_POR["2009"].incompleta = "jogos incompletos (faltam cinco rodadas da fase final)"
_POR["2009"].confere = {"", "Grupo do rebaixamento"}
_POR["2009"].parcial = [("niger09", 404, 412), ("niger09", 53, 60), ("niger09", 62, 70), ("niger09", 72, 79),
                        ("niger09", 82, 89)]
_POR["2009"].obs = ("1ª fase em quatro grupos de cinco (completa); da fase final (\"Super Huit\", turno e returno de "
                    "oito) a página não traz as rodadas 8, 9, 11, 12 e 13, e a tabela final vem sem os gols; os quintos "
                    "jogaram uma repescagem (Espoir e Kandadji caíram)")
# 2010: dois grupos de dez (só as rodadas 1, 2 e 15 e alguns adiados) e o Carré d'As (os dois primeiros de cada grupo)
_POR["2010"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2010"].confere = {"Fase final"}
_POR["2010"].parcial = [("niger2010", 179, 183), ("niger2010", 93, 97), ("niger2010", 168, 172),
                        ("niger2010", 78, 90), ("niger2010", 145, 157)]
_POR["2010"].obs = ("1ª fase em dois grupos de dez (Grupo A: Niamey-Agadez-Tahoua; Grupo B: Niamey-Diffa), com só as "
                    "rodadas 1, 2 e 15 e alguns jogos adiados na página; o topo das tabelas finais dos grupos (os três "
                    "primeiros) e o Carré d'As completo; a classificação dos outros clubes é a das tabelas depois da 15ª "
                    "rodada; o Askia foi excluído (\"apparently excluded\")")
# 2010/11: liga de 16 em turno e returno sem as rodadas 21 a 26; o Malbaza saiu depois de 14 jogos (W.O. no resto)
_POR["2010/11"].incompleta = "jogos incompletos (faltam as rodadas 21 a 26)"
_POR["2010/11"].obs = ("a página não traz as rodadas 21 a 26 (só a tabela depois da 20ª rodada, que fica de fora); o "
                       "Malbaza saiu depois de 14 jogos (\"all remaining matches awarded 0-3 losses\"); a tabela final "
                       "põe em dúvida os gols de cinco clubes (\"[35-22?]\")")
# 2011/12, 2012/13: rodadas sem resultado e tabelas do meio da temporada
_POR["2012/13"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2012/13"].parcial = [("niger2013", 270, 271), ("niger2013", 231, 247)]
_POR["2012/13"].obs = ("a página só traz parte das rodadas (muitas com \"-\" ou \"no infos.\") e a tabela final só com o "
                       "campeão (AS Douanes, 26 jogos, 54 pontos); a classificação dos outros clubes é a da \"Reported "
                       "Table\" depois da 24ª rodada (de 26)")
_POR["2019/20"].cancelada = ("temporada abandonada e anulada pela Covid-19 (parada em 17/03/2020; \"abandoned and "
                             "annulled on May 5; no champions declared, no promotion or relegation\")")

# pontos: 3-2-1 (vitória, empate, derrota) em 1991, 1992, 2001 e na 1ª fase de 2003 ("NB: 3-2-1 points system"); 2 por
# vitória até 1990 (as tabelas de 1988 e 1989 só fecham assim; antes, sem tabela) e no playoff de 1993 (confirmado na
# pesquisa de 25/12/2026: a tabela do playoff só fecha assim); 3-1-0 no resto
for _t in ("1991", "1992", "2001", "2003"):
    _POR[_t].sistema = (3, 2, 1)
for _x in EDICOES:
    if _x.ano_fim <= 1990 or _x.temporada == "1993":
        _x.sistema = (2, 1, 0)
_POR["2003"].sistema_fase = {"Fase final": (3, 1, 0)}   # "NB: 3-1-0 point system for final stage."


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula a temporada pelo ano do fim ("ligue-1-2017" é a 2016/17); só tem jogos de 2016/17 a 2022/23
_OGOL_ROTULO = {"2016/17": "2017", "2017/18": "2018", "2018/19": "2019", "2020/21": "2021", "2021/22": "2022",
                "2022/23": "2023"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, "-"))


_liga_ogol()
