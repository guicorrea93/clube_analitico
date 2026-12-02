"""Edições da 1ª divisão de Vanuatu (van-1): o campeonato nacional de clubes, National Soccer League (2010-2012), National
Super League (2013-2019) e VFF Champions League (2021 em diante), uma edição por título, como na lista de campeões da RSSSF
(vanuatuchamp.html, "National Soccer League/Champions League"). Escopo: recomendação mandada ao Guilherme em 26/11/2026,
depois de pesquisa a fundo; ele respondeu "continue" em 02/12/2026:
- é o título nacional que a federação reconhece e o que dá a vaga na Liga dos Campeões da OFC; a liga de Port Vila (desde
  1975; 1ª divisão de fato até 2009, classificatória desde 2010) fica para depois, como torneio regional (fase 4 do plano);
- fora: a Bred Cup e a VFF Cup (2004-2009, classificatórias para a OFC, que a RSSSF põe entre as copas; a Wikipédia conta
  Tafea 2005 e 2009 e Port Vila Sharks 2008 como títulos nacionais) e a VFF National League de 2020-2021 (seleções);
- 2017 e 2022 não houve; em 2023 houve duas edições (a da temporada 2022/23, em fevereiro, e a de 2023/24, em novembro);
- 2016, 2018 e 2019 (os clubes de Port Vila não jogaram): o campeão é o da lista da RSSSF e da Wikipédia (Nalkutan, Malampa
  Revivors, Malampa Revivors); a decisão do "título geral" com o vencedor de Port Vila (VFF TVL Cup 2017, "VFF NSL Grand
  Final" de 2018 e 2019) entra como fase "Desempate do título", fora da tabela, com o vencedor na observação.

A RSSSF nomeia a página pelo ano em que termina a temporada de Port Vila; o nacional do ano Y está na página vanuatuY
(o de 2010 na vanuatu09, o de 2016 na vanuatu2017). Pontuação 3-1-0.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto puro (rsssf_oce.texto).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "van-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

UNICA = "Fase única"
LIGA = "Fase regular"
REGIONAL = "Fase regional"
GRUPOS = "Fase de grupos"
TITULO = "Grupo do título"
REBAIX = "Grupo do rebaixamento"
PLAYOFF_CONF = "Playoff da conferência"
QUARTAS = "Quartas de final"
SEMI = "Semifinal"
TERCEIRO = "Disputa do 3º lugar"
FINAL = "Final"
DESEMPATE = "Desempate do título"


@dataclass
class Edicao:
    temporada: str
    ano_inicio: int
    ano_fim: int
    nome_oficial: str
    trechos: list[tuple[str, int, int, str, str]]
    pontos: tuple[int, int, int] | None
    obs: str = ""
    incompleta: str = ""
    acumula: bool = False


def _mm(pg: str, grupos: tuple[int, int], quartas: int | None, semi: int, ter: int | None, fin: int, fim: int) -> list:
    """Fase de grupos e o mata-mata: quartas (se houver), semifinais, 3º lugar (se houver) e final."""
    tr = [(pg, grupos[0], grupos[1], GRUPOS, "")]
    if quartas:
        tr.append((pg, quartas, semi, QUARTAS, ""))
    tr.append((pg, semi, ter or fin, SEMI, ""))
    if ter:
        tr.append((pg, ter, fin, TERCEIRO, ""))
    return tr + [(pg, fin, fim, FINAL, "")]


# (temporada, ano, nome, trechos, observação, edição incompleta)
_ED: list[tuple] = [
    ("2010", 2010, "National Soccer League", [("vanuatu09", 411, 490, UNICA, "")],
     "os 5 primeiros da liga de Port Vila, em turno e returno", ""),
    ("2011", 2011, "National Soccer League", [("vanuatu2011", 347, 360, UNICA, "")],
     "os 5 primeiros da liga de Port Vila, em turno e returno", "a RSSSF só tem a tabela final"),
    ("2012", 2012, "National Soccer League", [("vanuatu2012", 38, 52, UNICA, "")],
     "os 5 primeiros da liga de Port Vila, em turno e returno", "a RSSSF só tem a tabela final"),
    ("2013", 2013, "National Super League",
     [("vanuatu2013", 258, 301, GRUPOS, "Northern Group"), ("vanuatu2013", 301, 338, GRUPOS, "Southern Group")]
     + _mm("vanuatu2013", (338, 338), None, 338, None, 344, 352)[1:],
     "clubes de Port Vila e das províncias", ""),
    ("2014", 2014, "National Super League", _mm("vanuatu2014", (63, 165), 165, 175, None, 181, 187),
     "18 clubes em 4 grupos, cada um numa ilha",
     "a RSSSF não traz os resultados dos grupos A e B (só o calendário, sem placar) nem as tabelas deles"),
    ("2015", 2015, "National Super League", _mm("vanuatu2015", (53, 149), 149, 159, 165, 168, 175), "",
     "a RSSSF só tem parte dos resultados dos grupos A e B (\"known results\") e dá dois jogos das quartas só com o "
     "vencedor, sem placar"),
    ("2016", 2016, "National Super League",
     [("vanuatu2017", 48, 125, GRUPOS, ""), ("vanuatu2017", 125, 176, TITULO, ""), ("vanuatu2017", 178, 189, DESEMPATE, "")],
     "sem os clubes de Port Vila; a decisão do título geral (VFF TVL Cup, 17/02/2017, em Lenakel) foi do Erakor Golden Star, "
     "campeão de Port Vila, 1-0 sobre o Nalkutan", ""),
    ("2018", 2018, "National Super League",
     [("vanuatu2018", 19, 67, UNICA, ""), ("vanuatu2018", 296, 305, DESEMPATE, "")],
     "sem os clubes de Port Vila; a decisão do título geral (\"VFF NSL Grand Final\", 09/06) foi do Erakor Golden Star, "
     "vencedor do Top-4 de Port Vila, nos pênaltis sobre o Malampa Revivors", ""),
    ("2019", 2019, "7 Member Associations Championship",
     [("vanuatu2019", 219, 234, SEMI, ""), ("vanuatu2019", 234, 240, FINAL, ""), ("vanuatu2019", 242, 253, DESEMPATE, "")],
     "sem os clubes de Port Vila; o Malampa Revivors ganhou também a decisão do título geral (\"VFF NSL Grand Final\", 3-1 "
     "sobre o Galaxy, vencedor do Top-4 de Port Vila)", "a RSSSF só tem a fase final"),
    ("2020", 2020, "VFF National Super League", _mm("vanuatu2020", (48, 97), None, 97, 103, 106, 111), "", ""),
    ("2021", 2021, "VFF Champions League", _mm("vanuatu2021", (50, 96), None, 96, 102, 105, 110), "", ""),
    ("2022/23", 2023, "VFF Champions League", _mm("vanuatu2023", (38, 84), None, 84, 90, 93, 99),
     "a da temporada 2022/23, jogada em fevereiro de 2023 (a RSSSF a chama de 2023)", ""),
    ("2023/24", 2023, "VFF Champions League", _mm("vanuatu2023", (127, 173), None, 173, 181, 184, 191),
     "a da temporada 2023/24, jogada em novembro de 2023 (a RSSSF também a chama de 2023)", ""),
    ("2024", 2024, "VFF Champions League", _mm("vanuatu2024", (38, 90), None, 90, 96, 99, 104), "", ""),
    ("2025", 2025, "VFF Champions League", _mm("vanuatu2025", (37, 73), None, 73, 79, 82, 88), "", ""),
    ("2026", 2026, "VFF Champions League", _mm("vanuatu2026", (38, 84), None, 84, 92, 95, 99), "", ""),
]

EDICOES: list[Edicao] = [Edicao(t, a, a, f"{n} {t}", tr, (3, 1, 0), obs=o, incompleta=inc) for t, a, n, tr, o, inc in _ED]
