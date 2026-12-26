"""Edições do campeonato nacional do Quênia (ken-1): de 1961 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional (Kenyan National Football League, Super League, Premier League), como a lista da RSSSF
(tablesk/kenyachamp.html): 62 títulos, de 1963 a 2025/26. Decisões do Guilherme (16/12, opção A nas duas):
- 1961 e 1971 ("abandoned") e 2021/22 ("declared null and void" em 09/11/2023, com o Tusker FC em 1º; a Wikipédia dá o
  Tusker campeão) entram sem campeão, como no Senegal: 65 edições;
- 2003/04: entram a liga oficial (KFF/STC, "apparently won by Coast Stars", sem proclamação) e o torneio de 8 clubes que
  deu o título ao Ulinzi Stars (a RSSSF o conta); a liga rebelde (Kenya National Football League do ICCG/KPFG, ganha pelo
  Utalii) fica de fora.
1962 ("not held") não é edição. Pela RSSSF: 1969 Nakuru All Stars ("other sources: scrapped"; a Wikipédia: "not held");
2002/03 Ulinzi Stars (o título do Nzoia Sugar foi cassado e a final refeita). Ficam de fora a 2026/27 (em andamento), as
copas e as divisões de baixo.

Temporadas como as páginas da RSSSF (ano civil ou duas metades); a lista usa o ano do fim: o "1970" é a 1970/71, o
"2003" a 2002/03 ... o "2007" a 2006/07, o "2019" a 2018/19 ... o "2026" a 2025/26 (ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
  ("Premier League", "Kenya Premier League 2010", "Kenya National Soccer League 1963"); linha final None: a copa ou outra
  divisão (FIM_PADRAO).
- o ogol (Kenya Premier League) tem os jogos de 2009 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "ken-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra divisão (as notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Shield|Division One|Division Two|Division 1|Division 2|"
              r"Nationwide|National Super League|Regional|Provincial)\b|list of champions|"
              r"About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1963", "1970/71", "2002/03", "2018/19"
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


_LISTA = (["1961"] + [str(a) for a in range(1963, 1970)] + ["1970/71", "1971"] + [str(a) for a in range(1972, 2003)]
          + [_duas(a) for a in range(2002, 2007)] + [str(a) for a in range(2008, 2019)]
          + [_duas(a) for a in range(2018, 2026)])
_SEM_PAGINA = {"1966", "1969", "1972", "1988", "1989", "1990", "1991"}
_PAG = {t: f"kenya{int(t[:4]) % 100:02d}" for t in _LISTA if "/" not in t and int(t) < 2010 and t not in _SEM_PAGINA}
_PAG.update({"1970/71": "kenya70", "2002/03": "kenya03", "2003/04": "kenya04", "2004/05": "kenya05", "2005/06": "kenya06",
             "2006/07": "kenya07"})
_PAG.update({str(a): f"kenya{a}" for a in range(2010, 2019)})
_PAG.update({_duas(a - 1): f"kenya{a}" for a in range(2019, 2027)})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista usa o ano do fim; a página dá as duas metades)
ROTULO_LISTA = {"1970": "1970/71", **{str(a): _duas(a - 1) for a in range(2003, 2008)},
                **{str(a): _duas(a - 1) for a in range(2019, 2027)}}


def _nome(a: int) -> str:
    return ("Kenyan Super League" if a in (1973, 1997) else "Kenyan Premier League" if a >= 1998
            else "Kenyan National Football League")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
for _x in EDICOES:
    if not _x.trechos:
        _x.obs = "a RSSSF só traz o campeão"

# ------------------------------------------------------------------------------------------------ decisões e notas
_POR["1961"].cancelada = "campeonato abandonado (\"abandoned\"), sem campeão"
_POR["1971"].cancelada = "campeonato abandonado (\"abandoned\"), sem campeão"
_POR["2021/22"].cancelada = ("temporada anulada pela federação (\"declared null and void\" em 09/11/2023), sem campeão; o "
                             "Tusker FC terminou em 1º (a Wikipédia o dá como campeão; decisão do Guilherme, 16/12/2026: vale "
                             "a RSSSF)")
_POR["1969"].obs = ("a RSSSF só traz o campeão (Nakuru All Stars; \"other sources: scrapped\", a Wikipédia en: \"not "
                    "held\"): vale a RSSSF")
_POR["1970/71"].obs = "temporada de 1970, terminada em março de 1971"

# ------------------------------------------------------------------------------------------------ fonte de cada período
# 1961 e 1971 (abandonados): só uma tabela de junho de 1961 e a 1ª rodada de 1971, que não se jogou
for _t in ("1961", "1971"):
    _POR[_t].trechos = []
# só a tabela final (ou a "reportada")
for _t in ("1963", "1964", "1974", "1982", "1986", "1994", "1996"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
    _POR[_t].obs = "a RSSSF só traz a tabela final"
_POR["1964"].obs = "a RSSSF só traz uma tabela \"reportada\" (faltam quatro jogos, sem resultado)"
# só o topo da tabela, ou a tabela com linhas sem os números: classificação incompleta
_PARCIAL = {"1965": ("kenya65", 16, 28), "1970/71": ("kenya70", 18, 21), "1975": ("kenya75", 24, 38),
            "1976": ("kenya76", 14, 26), "1978": ("kenya78", 16, 19), "1979": ("kenya79", 18, 21),
            "1981": ("kenya81", 16, 34), "1987": ("kenya87", 38, 58),
            # 1999: a tabela final "reportada" (os 21 clubes, 40 jogos e os pontos), e não a do African Soccer do meio da
            # temporada (pesquisa de 25/12, D1)
            "1999": ("kenya99", 676, 699)}
for _t, _pc in _PARCIAL.items():
    _POR[_t].parcial = _pc
for _t in ("1965", "1976", "1981"):
    _POR[_t].trechos = []
_POR["1965"].obs = "a RSSSF só traz a tabela final \"reportada\", com os números completos só do campeão"
_POR["1976"].obs = "a RSSSF só traz a tabela final \"reportada\" (uma linha sem as vitórias, empates e derrotas)"
_POR["1981"].obs = ("a RSSSF só traz a tabela final (os gols do Kenya Textile Mills e do Re-Union estão errados na "
                    "fonte da página)")
# poucos jogos (os resultados conhecidos, os de um clube, rodadas soltas)
for _t in ("1967", "1968", "1970/71", "1975", "1977", "1978", "1979", "1984", "1985", "1987", "1992", "1993", "1995",
           "1997"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1968"].obs = "a RSSSF só traz os jogos do Gor Mahia (o mando não é certo) e os participantes"
_POR["1970/71"].obs = "temporada de 1970, terminada em março de 1971; a RSSSF só traz o topo da tabela e alguns jogos"
_POR["1985"].obs = "a classificação é a tabela de pouco antes do fim da temporada (falta a última rodada)"
# jogos que faltam na página (as tabelas contam mais jogos que os da página): a classificação é a tabela
for _t in ("1980", "1983", "1998", "1999", "2000", "2002", "2003/04", "2004/05", "2005/06"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1977"].obs = ("a classificação é a tabela final \"reportada\", que a própria RSSSF chama de \"patently absurd\"; os "
                    "jogos são só os resultados conhecidos")
# 2003/04 (decisão do Guilherme, 16/12/2026, opção A): a liga oficial (KFF/STC, até a linha 412) e o torneio de 8 clubes
# ("African Competitions Qualifying Playoff", 4 da liga oficial e 4 da rebelde) que deu o título ao Ulinzi Stars; a liga
# rebelde (Kenya National Football League do ICCG/KPFG, linhas 412 a 652) fica de fora
_POR["2003/04"].trechos = [("kenya04", 0, 412), ("kenya04", 653, 726)]
_POR["2003/04"].fases = [(r"^African Competitions Qualifying Playoff", "Fase final")]
_POR["2003/04"].obs = ("duas ligas: a oficial (KFF/STC; \"apparently won by Coast Stars\", sem proclamação) e a dos clubes "
                       "rebeldes (KNFL, ganha pelo Utalii, fora do pacote); o título foi para o Ulinzi Stars, vencedor do "
                       "torneio de 8 clubes (4 de cada liga; final Ulinzi 2-2 Tusker, 4-3 nos pênaltis), que a RSSSF conta "
                       "(decisão do Guilherme, 16/12/2026)")
_POR["1987"].obs = ("a classificação é a tabela final, só com os pontos; a página traz uma tabela de agosto e parte dos "
                    "jogos")
_POR["1999"].obs = "a classificação é a tabela final \"reportada\" (\"Reported Standings\"), só com os jogos e os pontos"


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula por duas metades a partir de 2018/19 e por ano civil antes ("2009" ... "2018")
def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_nome.get(e.temporada)


_liga_ogol()
