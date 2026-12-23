"""Edições do campeonato nacional da Etiópia (eth-1): de 1944 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o "National
Championship" de 1944 a 1997 (os playoffs entre os campeões regionais) e a National League / Premier League desde
1997/98, como a lista da RSSSF (tablese/ethichamp.html, "Number of Titles (79; national league titles (28; since
1998)...)") e as Wikipédias en, fr e pt: 80 edições, 79 com campeão e a 2019/20 sem campeão (anulada pela Covid-19, com a
tabela da interrupção). Decisões do Guilherme (23/12, opção A):
- começa em 1944 (a contagem de 79 títulos da RSSSF e das Wikipédias); 1945 a 1947 não houve competição;
- as ligas regionais da ocupação italiana (1938/39 e 1939/40) e o campeonato de Shoa (Addis Abeba) ficam de fora;
- os clubes de Asmara e da Eritreia (Key Baher, Hamassien/GS Asmara, Tele SC, Akale Guzay/Embassoyra) têm país Eritreia
  (ERI), como a yug-1 faz com os da Sérvia e da Croácia (clubes_eth.PAIS);
- 2019/20 entra sem campeão, com a tabela da interrupção e os 136 jogos;
- 1991, 1992 e 2006/07 (abandonadas, com o título dado pela federação ao líder) entram com o campeão; em 2006/07 também
  os jogos e a tabela da interrupção;
- 2007/08 (a cisão: a liga de 25 clubes depois da readmissão dos 11 que tinham saído) entra com o St. George campeão, a
  tabela final da RSSSF (só com o saldo) e os poucos jogos conhecidos, marcada como incompleta;
- 2005/06 entra com os jogos reportados e a "Top Final Table" (St. George 56, Coffee 52) como classificação parcial;
- rótulos como as páginas da RSSSF: ano civil de 1944 a 1997 (o 1948 como na lista, embora a página diga 1947/48) e duas
  metades de 1997/98 a 2025/26 (a lista usa o ano do fim: "1998" é a 1997/98); o 1997 (o playoff) e o 1997/98 (a 1ª
  National League) são edições diferentes;
- o play-off de acesso e rebaixamento de 2020/21 fica de fora; os 3 clubes de Tigré, sem jogos, também;
- o St. George e o "Brewery" (1985, 1986 e 1990) são o mesmo clube.
Ficam de fora as copas, a Supercopa, a Copa da Cidade de Addis, a 2ª divisão e as ligas regionais; a 2026/27 (em
andamento).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (ethi44, ethi48, ethi53, ethi64, ethi72, ethi84,
ethi85, ethi88, ethi89, ethi94, ethi96, ethi97, ethi98 ... ethi09, ethi2010 ... ethi2026); de 1949 a 1996 a maioria dos
anos não tem página (só o campeão da lista). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo
depois do título da liga ("National League", "Premier League", "Ethiopia Premier League"); linha final None: a copa ou
outra competição (FIM_SEMPRE do ler_rsssf). O ogol ("Campeonato da Etiópia") tem os jogos de 2015/16 a 2018/19 e de
2020/21 a 2025/26, e as finais de 1953 e de 1997: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "eth-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada, depois da primeira tabela ou jogo (as notas
# "NB: ..." não): a copa ou outra competição
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Trophy|Second Level|Higher League|Third Level|"
              r"Regional Leagues|Run-Away League)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1944", "1997", "1997/98", "2025/26"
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


_LISTA = (["1944"] + [str(a) for a in range(1948, 1998)]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(1997, 2026)])
# páginas de temporada (de 1944 a 1997 só algumas existem; as que só trazem o campeão não entram em trechos)
_PAG = {"1997/98": "ethi98", "1998/99": "ethi99"}
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"ethi{(a + 1) % 100:02d}" for a in range(1999, 2009)})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"ethi{a + 1}" for a in range(2009, 2026)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição: de 1998 em diante a lista usa o ano do fim da temporada
ROTULO_LISTA: dict[str, str] = {str(a + 1): f"{a}/{(a + 1) % 100:02d}" for a in range(1997, 2026)}


def _nome(t: str) -> str:
    return "National Championship" if "/" not in t else "National League" if t < "1999" else "Premier League"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------ 1944 a 1997
# os poucos jogos que as páginas antigas trazem (linhas da página): a final de 1944 ("bt", só o vencedor), a de 1953, a
# mini-liga de 1964 (os 4 campeões regionais), a final e o 3º lugar de 1996 e as semifinais e a final de 1997
_TRECHOS = {
    "1944": [("ethi44", 22, 24)],
    "1953": [("ethi53", 17, 21)],
    "1964": [("ethi64", 12, 29)],
    "1996": [("ethi96", 12, 21)],
    "1997": [("ethi97", 12, 20)],
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr
_POR["1944"].obs = ("o primeiro campeonato, em Addis Abeba, com 5 clubes das comunidades da capital (St. George, BMME, "
                    "Fortitudo, Ararat e Olympiakos); a página só traz a final, sem o placar (\"BMME bt Fortitudo\")")
_POR["1948"].obs = ("a página (\"Ethiopia 1947/48\") só traz os 3 participantes (St. George, Mechal e Key Baher) e o "
                    "campeão; o Key Baher era de Asmara (a NB da lista da RSSSF, por um artigo do Ethiopian Herald de "
                    "1965)")
_POR["1953"].obs = ("o primeiro campeonato entre as províncias, com os clubes de Hararghe e da Eritreia pela primeira vez; "
                    "a página só traz a final")
_POR["1964"].obs = ("mini-liga dos 4 campeões regionais; o jogo Tele x Gessete não tem resultado (\"result not found\"); o "
                    "Ethio-Cement campeão pelo saldo (\"won the championship on goal average\")")
# 1972: a tabela final só com o saldo (sem os gols pró e contra); 1994: só a ordem e alguns pontos
_POR["1972"].parcial = ("ethi72", 12, 20)
_POR["1972"].obs = "a página só traz a tabela final, com o saldo e sem os gols pró e contra"
_POR["1984"].tabelas = [("ethi84", 13, 27)]
_POR["1984"].obs = ("a página só traz a tabela (10 clubes com 17 jogos cada; \"total goal difference -5\"), sem os jogos; o "
                    "Ground Forces é o Mechal")
_POR["1994"].parcial = ("ethi94", 12, 21)
_POR["1994"].obs = ("a página só traz a ordem da \"National Super League\" e os pontos do 1º, do 2º, do 3º e do 7º (o 4º e o "
                    "5º sem posição)")
_POR["1996"].obs = ("a página só traz a final e o jogo do 3º lugar da \"Super League Championship Cup\"; a liga da Região "
                    "14 (Addis Abeba) é regional e fica de fora")
_POR["1997"].obs = "a página só traz as semifinais e a final do playoff"
for _t in ("1985", "1988", "1989"):
    _POR[_t].obs = "a página só traz o campeão (e ligas regionais, que ficam de fora)"
for _t in ("1991", "1992"):
    _POR[_t].obs = ("campeonato abandonado; o título foi dado ao líder, o St. George (a nota da lista da RSSSF); sem "
                    "página de temporada")
for _t in ("1944", "1953", "1964", "1996", "1997"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"

# ------------------------------------------------------------------------------------------------ 1997/98 em diante
# 1997/98: a tabela de confrontos (8 clubes, 56 jogos) e a tabela final
_POR["1997/98"].trechos = []
_POR["1997/98"].matriz = "ethi98"
_POR["1997/98"].tabelas = [("ethi98", 28, 38)]
_POR["1997/98"].obs = "a primeira National League (antes o título saía dos playoffs entre os campeões regionais)"
# temporadas com só parte dos jogos (a tabela final é a classificação, sem conferência com a soma)
_POR["2000/01"].incompleta = "jogos incompletos (a página traz 151 dos 182)"
# 2000/01: a classificação é a tabela final da página (ethi01, linha 16), lida como classificação da página: a linha do
# Wonji Sugar ("26  7  6 10  30-43 27") soma 23 jogos e não 26, e o leitor comum a recusava (a tabela se partia em duas)
_POR["2000/01"].parcial = ("ethi01", 14, 31)
_POR["2000/01"].obs = ("a tabela final da página tem erros (\"6 more wins than losses (!), 2 more goals conceded than "
                       "scored\"; a linha do Wonji Sugar, 7 vitórias, 6 empates e 10 derrotas, soma 23 jogos e não 26): é a "
                       "classificação, como a página a traz")
# (2004/05 está completa: os 182 jogos, e a soma fecha com a tabela final; a pesquisa a dava como incompleta)
_POR["2005/06"].incompleta = "jogos incompletos (só os resultados reportados)"
_POR["2005/06"].parcial = ("ethi06", 318, 322)
_POR["2005/06"].obs = ("a RSSSF só traz os resultados reportados, tabelas intermediárias (uma da federação, com erro) e o topo "
                       "da tabela final (St. George 56, Ethiopian Coffee 52); rebaixados o Wonji Sugar e o Air Force")
_POR["2006/07"].obs = ("campeonato abandonado em junho, depois do boicote da maioria dos clubes (todos os grandes de Addis "
                       "Abeba); a federação deu o título ao Awassa City; a classificação é a tabela da interrupção")
_POR["2007/08"].incompleta = "jogos incompletos (a página traz só uns poucos resultados)"
_POR["2007/08"].parcial = ("ethi08", 14, 42)
_POR["2007/08"].obs = ("cisão: 11 dos 16 clubes romperam com a federação; uma liga oficial de 14 clubes começou em dezembro "
                       "de 2007 e os 11 foram readmitidos em fevereiro de 2008, num total de 25; a tabela final traz os "
                       "25 com 24 jogos cada e só o saldo; os 14 primeiros ficaram na Premier League")
# 2010/11 e 2011/12: só a tabela final
for _t in ("2010/11", "2011/12"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
    _POR[_t].obs = "a página só traz a tabela final, sem os jogos"
_POR["2010/11"].obs += "; o Banks passou a se chamar CBE SA em dezembro de 2010"
_POR["2019/20"].cancelada = ("temporada anulada pela pandemia de Covid-19 (suspensa em março e anulada em 5/5/2020: "
                             "\"season declared void\"); a classificação é a tabela da interrupção, depois de 17 rodadas")
_POR["2020/21"].obs = ("os 3 clubes de Tigré (Mekelle 70 Enderta, Suhul Shire e Welwalo Adigrat University) não jogaram (\"no "
                       "matches fixtured\") e ficam fora da tabela; o play-off de acesso e rebaixamento (6 clubes, 15 "
                       "jogos, ninguém mudou de divisão) fica de fora")

# 2 pontos por vitória até 1993 (as tabelas de 1964, 1972 e 1984 fecham com 2; de 1985 a 1993 nenhuma tabela diz, fica o
# último conhecido); 3 de 1994 em diante (em 1994 o St. George tem 33 pontos numa liga de 7 clubes, mais que os 24 que
# daria com 2; a de 1997/98 fecha com 3)
for _x in EDICOES:
    if _x.ano_fim <= 1993:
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
