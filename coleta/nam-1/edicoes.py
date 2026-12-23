"""Edições do campeonato nacional da Namíbia (nam-1): de 1985 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a NNSL (Namibia National Soccer League, a 1ª liga nacional, de 1985 a 1990, ainda
no Sudoeste Africano) e a Premier League / Namibia Premiership desde a independência, como a contagem da lista da RSSSF
(tablesn/namichamp.html) "including NNSL (since 1985), 36": 36 edições, todas com campeão.
Decisões do Guilherme (23/12, opção A em todas):
- começa em 1985, com a NNSL (1985 a 1989) e a Premier League de 1990 na mesma liga (como a era da Rodésia no zim-1);
- as ligas regionais do Sudoeste Africano (Windhoek e Walvis Bay, 1961 a 1980) e o SWA Championship de 1977 ficam de
  fora, assim como a liga paralela de 1985 a 1989 (a Central Football League / ASA, dos clubes da SWAFA);
- a liga de transição de 2021 (a NPFL; a lista: "2020/21 not held [transitional league abandoned]") fica de fora;
- a temporada de jul/1997 a jul/1998 é a "1997/98" (o título da página nami98; a lista diz "1998");
- os anos com dados parciais entram com o campeão e o que houver: a tabela parcial (1985, 1987), só a ordem (1989), só
  o campeão (1990: as tabelas dos grupos de 11/jul e nenhum dado do playoff do título), o campeão e a lista dos
  participantes (1995, 1996);
- 2018/19: os jogos do Young African (expulso, resultados anulados) ficam de fora; vale a tabela oficial, com 15 clubes.
Ficam de fora também 1997, 2016/17, 2019/20 e 2021/22 (não disputados), a 2026/27 (em andamento), os play-offs de acesso
e rebaixamento (1990, 1991, 1992, 2013/14), as copas e a 2ª divisão.

Temporadas: ano civil de 1985 a 1996; 1997/98; 1999 e 2000 de ano civil; duas metades de 2001/02 em diante (não houve
2000/01).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (nami85 ... nami99, nami00 ... nami09, nami2010 ...
nami2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da liga ("NNSL Super
league", "Premier League", "\"Tafel Lager\" Premier League", "Namibia Premier League", "Namibia Premiership"); linha
final None: a copa ou outra competição (FIM_PADRAO / FIM_SEMPRE). O ogol ("Liga Namibiana") tem os jogos de 2012/13 a
2024/25 (sem 2016/17, 2023/24 e 2025/26): 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "nam-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da liga numa página de temporada: as copas ou outra competição (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Trophy|Second Level|Second level|First Division|"
              r"Second Division|Third Division|Tournament|League Cup)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1985", "1997/98", "2025/26"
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


def _duas(a: int) -> str:
    return f"{a}/{(a + 1) % 100:02d}"


_LISTA = ([str(a) for a in range(1985, 1997)] + ["1997/98", "1999", "2000"]
          + [_duas(a) for a in range(2001, 2016)] + ["2017/18", "2018/19"] + [_duas(a) for a in range(2022, 2026)])


def _pagina(t: str) -> str:
    a1 = int(t[:4]) + 1 if "/" in t else int(t)
    return f"nami{a1 % 100:02d}" if a1 < 2010 else f"nami{a1}"


# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista chama a 1997/98 de "1998")
ROTULO_LISTA: dict[str, str] = {"1998": "1997/98"}


def _nome(a: int) -> str:
    return "NNSL Super League" if a < 1990 else "Premier League" if a < 2022 else "Namibia Premiership"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    return Edicao(t, a0, a1, [(_pagina(t), 0, None)], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# --------------------------------------------------------------------------------------------- 1985 a 1996 (NNSL e PL)
# 1985: os 2 jogos da última rodada e a tabela final parcial (os pontos dos 4 primeiros, a ordem do 5º ao 8º)
_POR["1985"].trechos = [("nami85", 12, 29)]
_POR["1985"].parcial = ("nami85", 18, 28)
_POR["1985"].incompleta = "jogos incompletos (só os 2 jogos da última rodada)"
_POR["1985"].obs = ("a página só traz os 2 jogos da última rodada (20/out) e a tabela final parcial: os jogos e os pontos "
                    "dos 4 primeiros e só a ordem do 5º ao 8º (Black Africa, Orlando Pirates e Benfica empatados em 5º)")
# 1986, 1988, 1991, 1992 e 1993: só a tabela final ("Reported Final Table", "Final Table"; 1991 "Reported Table (Oct 3)",
# com o campeão)
for _t, _tr in {"1986": ("nami86", 12, 29), "1988": ("nami88", 12, 40), "1991": ("nami91", 12, 38),
                "1992": ("nami92", 12, 33), "1993": ("nami93", 12, 37)}.items():
    _POR[_t].tabelas, _POR[_t].trechos = [_tr], []
_POR["1986"].obs = "a página só traz a tabela final (\"Reported Final Table\"), sem os jogos"
_POR["1988"].obs = ("a página só traz a tabela final (\"Reported Final Table\"), sem os jogos; ela mesma avisa que a "
                    "tabela tem \"arithmetically absurd records for various clubs\" (3 vitórias a mais que derrotas, "
                    "saldo total +41)")
_POR["1991"].obs = ("a página só traz a tabela de 3/out (\"Reported Table (Oct 3)\", com o campeão), sem os jogos; o Nampol "
                    "caiu direto e o Sorento Bucs no play-off de rebaixamento (fora do pacote), em que o Civics ficou")
_POR["1992"].obs = ("a página só traz a tabela final, sem os jogos; o Black Africa e o Tigers ganharam o play-off de "
                    "rebaixamento (fora do pacote) e ficaram")
_POR["1993"].obs = ("a página só traz a tabela final (\"Reported Final Table\"), sem os jogos; ela mesma avisa que os pontos "
                    "do Young Ones e do Ramblers não fecham com as vitórias e os empates; o Eleven Arrows jogou como "
                    "\"Black Arrows\"; os dois últimos não caíram (a liga passou a 15 clubes)")
# 1987: a "Top Final Table" (1º a 5º, 13º e 14º; o 2º sem números, o 3º e o 4º só com os jogos e os gols)
_POR["1987"].trechos = []
_POR["1987"].parcial = ("nami87", 36, 47)
_POR["1987"].obs = ("a página só traz a tabela final parcial (\"Top Final Table\": do 1º ao 5º e os dois últimos) e uma "
                    "tabela de 20/nov (\"Reported Table (Nov 20)\", com 20 a 26 jogos por clube), sem os jogos; o "
                    "Sorrento Bucs e o Hungry Lions não caíram (a liga passou a 16 clubes em 1988)")
# 1989: só a ordem final dos 16
_POR["1989"].trechos = []
_POR["1989"].parcial = ("nami89", 13, 31)
_POR["1989"].obs = "a página só traz a ordem final dos 16 clubes, sem números"
# 1990: 3 grupos com as tabelas de 11/jul e o playoff do título sem dados: só o campeão
_POR["1990"].trechos = []
_POR["1990"].obs = ("a página só traz as tabelas dos três grupos em 11/jul (\"Reported Tables (Jul 11)\", antes do fim da "
                    "fase de grupos) e diz do playoff do título \"no data available\"; o campeão (Orlando Pirates) vem da "
                    "página e da lista; o play-off de rebaixamento do começo de 1991 fica de fora")
# 1994: as tabelas finais dos 3 grupos (sem os jogos) e os 4 jogos do playoff do título
_POR["1994"].tabelas = [("nami94", 12, 52)]
_POR["1994"].trechos = [("nami94", 52, 69)]
_POR["1994"].incompleta = "jogos incompletos (só os 4 jogos do playoff do título)"
_POR["1994"].obs = ("a página só traz as tabelas finais dos três grupos (sem os jogos) e os 4 jogos do playoff do título; "
                    "a final (0-0) foi dada ao African Stars porque o goleiro do Liverpool se recusou a continuar na "
                    "disputa de pênaltis, com 2-0 para o Stars; o Eleven Arrows jogou como \"Black Arrows\"")
# 1995 e 1996: o campeão e a lista dos participantes (sem números)
for _t, _p in {"1995": ("nami95", 13, 27), "1996": ("nami96", 13, 29)}.items():
    _POR[_t].trechos, _POR[_t].parcial = [], _p
_POR["1995"].obs = ("a página só traz o campeão (Black Africa), o 3º (Civics) e os outros participantes conhecidos, sem "
                    "posição (\"further participants not known\")")
_POR["1996"].obs = ("a página só traz o campeão (Blue Waters), o 4º (Civics), os rebaixados (Namib Woestyn e Benfica) e os "
                    "outros participantes, sem posição")

# ------------------------------------------------------------------------------------------- 1997/98 a 2004/05: parte
# (os números são os jogos com resultado no pacote; "sem placar": só o vencedor ou o empate, "bt", "lt", "drw")
for _t, _n in {"1997/98": "131 dos 132 jogos com resultado; 4 sem placar", "1999": "119 dos 132 jogos",
               "2000": "168 dos 182 jogos", "2002/03": "164 dos 240 jogos com resultado; 23 sem placar",
               "2003/04": "185 dos 240 jogos com resultado; 35 sem placar",
               "2004/05": "232 dos 240 jogos com resultado; 24 sem placar"}.items():
    _POR[_t].incompleta = f"jogos incompletos ({_n})"
_POR["1997/98"].obs = ("a tabela final é a \"oficial\", que a própria página diz estar errada (um gol pró a mais que "
                       "contra; o saldo do Blue Waters não fecha com nenhum arranjo dos jogos)")
_POR["1999"].obs = "a página avisa que a tabela final tem \"some obvious discrepancies with the given results\""
_POR["2000"].obs = "a página avisa que a tabela final \"does not fit reported results\""
# 2001/02: o "Final Ranking" (1º a 4º, o Black Africa e os 4 rebaixados) e a tabela sem as rodadas 12 a 15
_POR["2001/02"].parcial = ("nami02", 14, 27)
_POR["2001/02"].incompleta = "jogos incompletos (200 dos 240 jogos)"
_POR["2001/02"].obs = ("a classificação é o \"Final Ranking\" da página: os pontos do 1º ao 3º, o 4º (Ramblers) sem "
                       "números, a campanha do Black Africa (sem a posição; 38 pontos) e os 4 rebaixados (13º a 16º, sem a "
                       "ordem); a tabela da página não tem as rodadas 12 a 15")
# 2011/12: só a tabela final
_POR["2011/12"].tabelas, _POR["2011/12"].trechos = [("nami2012", 19, 40)], []
_POR["2011/12"].obs = "a página só traz a tabela final, sem os jogos"
# 2013/14: o play-off de acesso e rebaixamento do fim da liga fica de fora (a liga acaba na linha 333)
_POR["2013/14"].trechos = [("nami2014", 0, 333)]
_POR["2013/14"].obs = ("o play-off de acesso e rebaixamento (em Tsumeb) fica de fora; o African Stars foi expulso em 25/jul "
                       "e readmitido em 27/ago")
_POR["2018/19"].obs = ("o Young African foi expulso em 21/jan (escalou um jogador com documentos falsos na temporada "
                       "anterior) e teve todos os resultados anulados: os jogos dele ficam de fora e vale a tabela oficial, "
                       "com 15 clubes; ninguém caiu (não houve 2ª divisão e os 16 entraram na 2022/23)")

# 2 pontos por vitória até 1991 (as tabelas de 1985 a 1991 fecham com 2; as de 1992 em diante, com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1991:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula tudo em duas metades, como o pacote de 2001/02 em diante
_OGOL_ROTULO: dict[str, str] = {}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(_OGOL_ROTULO.get(e.temporada, e.temporada))


_liga_ogol()
