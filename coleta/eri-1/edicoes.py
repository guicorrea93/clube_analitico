"""Edições do campeonato nacional da Eritreia (eri-1): de 1994/95 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato desde a independência, como a lista da RSSSF (tablese/eritchamp.html,
"since independence"; "Number of Titles (25, since 1995; 2015-18 and 2020-22 not known)") e a Wikipédia en ("Eritrean
Premier League"): 25 edições, todas com campeão.
Decisões do Guilherme (24/12, opção A em todas):
- rótulos como o título da página da RSSSF de cada temporada (1995/96 a 2000/01, 2004/05, 2006, 2006/07, 2008, 2009,
  2011 a 2013, 2018/19, 2024, 2025 e 2025/26); nos anos sem página até 2004, as duas metades deduzidas do ano final da
  lista (1995 -> 1994/95, 2002 -> 2001/02, 2003 -> 2002/03, 2004 -> 2003/04); depois, o ano civil (2010, 2014, 2023);
- 2006: o campeão nacional (Al-Nasr, de Keren) e nenhum jogo; o Central Region Championship (Adulis 1º) fica de fora;
- 1994 ("First Division Champions in Agordat", campeão "not known") e 2020 (4 resultados, campeão "not known") ficam de
  fora, como 2015-16 ("not played"), 2017-18 e 2021-22 ("not known") e a 2026/27 (em andamento);
- 2024, 2025 e 2025/26: só o Eritrean Club Championship (a fase nacional); a Maekel League 2025/26 (a liga da Zona
  Central) e o play-off de qualificação de julho de 2026 ficam de fora;
- o Red Sea é o Key Baher do eth-1 (nome de exibição "Key Baher"; ver clubes_eri.py);
- a era colonial (1936 a 1950) e os títulos regionais do GS Asmara "as part of Ethiopia" (1962/63 a 1973/74) ficam de
  fora: os títulos nacionais dos clubes eritreus de 1948 a 1991 estão no eth-1.
Ficam de fora as copas (Eritrea Cup, Independence Cup, City Cup, Martyrs Cup), a 2ª divisão e os torneios regionais.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (erit96 ... erit09, erit2011 ... erit2026). trechos:
[(página, linha inicial, linha final)] (linhas do texto puro da página, rsssf_africa.texto); linha final None: a copa
ou outra competição (FIM_PADRAO). O ogol não tem a 1ª divisão da Eritreia (só a "Taça da Eritrea"; visto em
24/12/2026): a RSSSF é a fonte única dos jogos.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "eri-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Second Division|Division B|Maekel League)\b|"
              r"list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1994/95", "2006", "2025/26"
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
    ogol: int | None = None                                       # (o ogol não tem a liga)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # (o ogol não tem a liga)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)
    pagina: str = ""                                              # página da temporada na RSSSF (sem jogos: só a citação)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


# as 25 edições: rótulo -> página da RSSSF ("" = a lista não liga página)
_PAG = {"1994/95": "", "1995/96": "erit96", "1996/97": "erit97", "1997/98": "erit98", "1998/99": "erit99",
        "1999/00": "erit00", "2000/01": "erit01", "2001/02": "", "2002/03": "", "2003/04": "", "2004/05": "erit05",
        "2006": "erit06", "2006/07": "erit07", "2008": "erit08", "2009": "erit09", "2010": "", "2011": "erit2011",
        "2012": "erit2012", "2013": "erit2013", "2014": "", "2018/19": "erit2019", "2023": "", "2024": "erit2024",
        "2025": "erit2025", "2025/26": "erit2026"}
_LISTA = list(_PAG)
# rótulo da lista de campeões da RSSSF (o ano final; "2018/19" e "2025/26" já em duas metades) -> rótulo da edição
# (decisão 1 do Guilherme); vale também para a lista da Wikipédia ("2019" é a 2018/19)
ROTULO_LISTA: dict[str, str] = {"1995": "1994/95", "1996": "1995/96", "1997": "1996/97", "1998": "1997/98",
                                "1999": "1998/99", "2000": "1999/00", "2001": "2000/01", "2002": "2001/02",
                                "2003": "2002/03", "2004": "2003/04", "2005": "2004/05", "2007": "2006/07",
                                "2019": "2018/19"}

# nome que a página da RSSSF dá ao campeonato (sem página: o nome da competição)
_NOME = {"1995/96": "Zoba Maakel First Division", "1996/97": "Zoba Maakel First Division",
         "1997/98": "Championship", "1998/99": "Championship", "1999/00": "Championship",
         "2000/01": "Zoba Makeel Club Championship (First Division)",
         "2004/05": "National Championship (First Division)", "2006": "National Championship",
         "2006/07": "Central Region Championship - National Championship (First Division)",
         "2008": "Central Region Championship - National Championship (First Division)",
         "2009": "Division A", "2013": "Division A",
         "2018/19": "Division A (Eritrea Superdivision Zoba Meakel)",
         "2024": "Eritrean Club Championship", "2025": "Eritrean Club Championship",
         "2025/26": "Eritrean Club Championship"}
NOME_COMPETICAO = "Campeonato Eritreu"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    return Edicao(t, a0, a1, [], _NOME.get(t, NOME_COMPETICAO), pagina=_PAG[t])


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------------------------ trechos
# o campeonato de cada página, sem as copas, a 2ª divisão e os torneios regionais (linhas do texto puro da página)
_TRECHOS = {
    "1995/96": [("erit96", 14, 107)],    # "Zoba Maakel First Division" até "Champions: Adulis" (a copa vem depois)
    "1996/97": [("erit97", 14, 60)],     # até "Champions: Al-Tahrir"
    "2000/01": [("erit01", 14, 24)],     # os "Known results" (a "Top of table" e os participantes ficam no obs)
    "2004/05": [("erit05", 13, 290)],    # a tabela final (no topo e no fim) e as 26 rodadas; a Independence Cup depois
    "2006/07": [("erit07", 15, 145)],    # "National Championship (First Division)" até "Champions: Al-Tahrir"
    "2008": [("erit08", 15, 72)],        # a 1ª divisão (os jogos do Tesfa e a tabela final); a 2ª divisão depois
    "2009": [("erit09", 12, 40)],        # os 3 jogos do Tesfa; a tabela final (só o saldo) é a classificação incompleta
    "2012": [("erit2012", 14, 17)],      # "Known results": 1 jogo (o "Al-Tahrir 0-0 [?]" sem adversário fica de fora)
    "2018/19": [("erit2019", 12, 50)],   # as tabelas só com os pontos e os 6 jogos
    "2024": [("erit2024", 43, 56)],      # a 1ª rodada dos grupos, as semifinais e a final
    "2025": [("erit2025", 17, 85)],      # os jogos conhecidos, as semifinais, o 3º lugar e a final
    "2025/26": [("erit2026", 45, 146)],  # o "Final Tournament" (grupos, semifinais, 3º lugar e final); a Maekel League
                                         # e o play-off de qualificação ficam de fora
}
for _t, _tr in _TRECHOS.items():
    _POR[_t].trechos = _tr

# classificação incompleta da página (só a ordem, às vezes jogos e pontos, sem os gols)
_POR["2006/07"].parcial = ("erit07", 132, 142)    # "Table (Oct 11)": jogos e pontos (15 ou 16 jogos de 18)
_POR["2008"].parcial = ("erit08", 57, 70)        # "Final Table" (a linha do Al-Tahrir não soma: o leitor comum a
                                                  # recusa e a tabela se partia em duas)
_POR["2009"].parcial = ("erit09", 29, 40)         # "Final table": jogos, saldo e pontos
_POR["2018/19"].parcial = ("erit2019", 36, 46)    # "Table (Jun 6)": só os pontos
_POR["2025"].parcial = ("erit2025", 64, 73)       # "Final Ranking" da fase de liga: só a posição

# anos com só parte dos jogos (a página traz uns poucos resultados)
for _t in ("1995/96", "1996/97", "2000/01", "2006/07", "2008", "2009", "2012", "2018/19", "2024", "2025"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"

_POR["1994/95"].obs = ("a RSSSF não tem página da temporada: só o campeão da lista (\"1995 Red Sea FC\"); o rótulo de "
                       "duas metades é deduzido (a página de 1994 diz \"connection between seasons unclear\")")
_POR["1995/96"].obs = ("a Zoba Maakel First Division (a liga de Asmara): a página traz as rodadas 2 a 13 (a 11 só com um "
                       "jogo; a 1 e de 14 a 18 faltam) e a tabela desses jogos, com os rebaixados (Lalimba, Beilul e "
                       "Chemical) e o campeão (Adulis)")
_POR["1996/97"].obs = ("a página traz só as rodadas 1, 2, 4 e 6 e a tabela desses jogos; o campeão (Al-Tahrir) é o da "
                       "página e da lista")
_POR["1997/98"].obs = ("a página só traz os participantes (Red Sea, campeão, Al-Tahrir, Adulis, Asmara Brewery, Awet, "
                       "Food Factory, Berhan e Dahlak)")
_POR["1998/99"].obs = ("a página só traz os participantes (Red Sea, campeão, Food Factory, Adulis, Asmara Brewery, "
                       "Al-Tahrir e Tesfa) e os rebaixados (Berhan e Awet); subiram o Hintsa e o Airforce (Kinfi)")
_POR["1999/00"].obs = ("a página só traz os participantes (Red Sea, campeão, Adulis, Hintsa, Asmara Brewery, Tesfa e "
                       "Food Factory) e os dois últimos (Al-Tahrir e Airforce), que ficaram na 1ª divisão com a liga "
                       "ampliada para 10 clubes; subiram o Haben e o CH-Star")
_POR["2000/01"].obs = ("a página só traz 5 resultados, o topo da tabela depois de 4 rodadas (Adulis e Asmara Brewery com "
                       "10 pontos) e os outros participantes (Airforce, CH-Star, Haben, Hintsa, Red Sea, Al-Tahrir, Tesfa "
                       "e F.P., o Food Factory); \"Hintsa won championship\"")
for _t, _ano in (("2001/02", "2002"), ("2002/03", "2003"), ("2003/04", "2004"), ("2010", "2010"), ("2014", "2014"),
                 ("2023", "2023")):
    _POR[_t].obs = (f"a RSSSF não tem página da temporada: só o campeão da lista (\"{_ano}\")"
                    + (f"; o rótulo de duas metades é deduzido do ano final da lista" if "/" in _t else ""))
_POR["2004/05"].obs = "o National Championship (First Division) de 14 clubes, a maior liga da Eritreia"
_POR["2006"].obs = ("o National Championship só tem o vencedor (\"Winners: Alneser (Keren) [aka Al-Nasr] (Anseba "
                    "Region)\"); o Central Region Championship (8 clubes, Adulis campeão regional, \"the first 4 teams "
                    "will participate in the nationwide league\") fica de fora (decisão 2 do Guilherme)")
_POR["2006/07"].obs = ("o Central Region Championship, que a página chama de \"National Championship (First Division)\": "
                       "uns 25 resultados (quase só os do Tesfa) e as tabelas de 4 de junho, da 6ª, da 10ª e da 11ª "
                       "rodada; a classificação é a última tabela da página (11 de outubro, só jogos e pontos, 15 ou 16 "
                       "jogos de 18), com o campeão (Al-Tahrir, empatado em pontos com o Denden) em 1º")
_POR["2008"].obs = ("a página traz a tabela final de 12 clubes, com erros (\"NB: total goal difference -1\"; a linha do "
                    "Al-Tahrir tem 22 jogos e 9+4+8 = 21 resultados), e 9 jogos do Tesfa; a classificação é essa tabela, "
                    "como a página traz; o \"Ghedem\" e o \"Hintsa\", adversários do Tesfa, não estão nela (ficam com os "
                    "jogos, fora da classificação)")
_POR["2009"].obs = ("a classificação é a tabela final da página, só com os jogos, o saldo e os pontos; os jogos são 3 "
                    "do Tesfa")
_POR["2011"].obs = "a página só traz o campeão (\"Champions: Red Sea FC\")"
_POR["2012"].obs = ("a página só traz o campeão e um resultado (Red Sea 4-1 Geza Banda); o \"Al-Tahrir 0-0 [?]\", sem "
                    "o adversário, fica de fora")
_POR["2013"].obs = ("a página só traz os 11 participantes da Division A (Adulis, Akria, Al-Tahrir, Asmara Brewery, City "
                    "Center, Denden, Edaga Hamus, Geza Banda, Maitemenai, Red Sea e Tesfa) e o campeão")
_POR["2018/19"].obs = ("a Division A (\"Eritrea Superdivision Zoba Meakel\"): tabelas só com os pontos (30 de maio e 6 de "
                       "junho) e 6 resultados; a classificação é a tabela de 6 de junho (o jogo de 30 de junho vem depois "
                       "dela)")
_POR["2024"].obs = ("o Eritrean Club Championship (10 clubes de todas as regiões, de 10 a 24 de março, em Asmara e em "
                    "Keren): a página traz a 1ª rodada dos dois grupos, as semifinais e a final; o Nakfa e o Dankalia "
                    "folgaram na 1ª rodada (\"Nakfa bye Dankalia\") e ficam sem jogos")
_POR["2025"].obs = ("o Eritrean Club Championship (9 clubes, liga e depois semifinais): a página traz uns poucos jogos "
                    "da liga, a tabela depois da 5ª rodada (só o saldo), a ordem final da liga (\"Final Ranking\", só a "
                    "posição) e o mata-mata; a classificação é essa ordem, com o 3º e o 4º trocados pelo jogo do 3º "
                    "lugar (Al-Tahrir 2-1 Asmara Brewery)")
_POR["2025/26"].obs = ("o Eritrean Club Championship 2026 (12 clubes, em Keren): os 30 jogos dos dois grupos (2 sem "
                       "resultado na página: \"Dankalia unk LaSalle\" e \"Anseba unk Senafe [1-1 or 0-2?]\", fora do "
                       "pacote), as semifinais, o 3º lugar e a final (Al-Tahrir x Red Sea, empate e 4-3 nos pênaltis); "
                       "o play-off de qualificação de julho e a Maekel League 2025/26 (a liga da Zona Central, Red Sea "
                       "campeão) ficam de fora")

# temporadas de duas metades jogadas num ano só (o ano das datas da página): a 2006/07 de maio a outubro de 2007, a
# 2018/19 com os jogos de junho de 2019 e a 2025/26 com o torneio final de agosto e setembro de 2026
ANO_DAS_DATAS: dict[str, int] = {"2006/07": 2007, "2018/19": 2019, "2025/26": 2026}
