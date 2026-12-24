"""Edições do 2º nível de Vanuatu (van-2): a 1ª divisão da liga de Port Vila (PVFA Lik - Premia Divisen; Super League desde
2024/25), de 2009/10 a 2025/26, uma edição por título da lista de campeões da RSSSF (vanuatuchamp.html, "Port Vila
Football League"): 17 edições.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Vanuatu", opção A, com as recomendações das decisões menores):
- Vanuatu nunca teve 2ª divisão nacional: o campeonato nacional (van-1, desde 2010) é um torneio curto entre os classificados
  das ligas das associações; a liga de Port Vila, a única com fonte boa, é o 2º nível do país desde que existe o nacional
  (2009/10 deu os 5 clubes da NSL de 2010), como as ligas regionais da nzl-2;
- campeão pela lista da RSSSF (a temporada regular); o Top-4 de 2015/16 a 2019/20 (a vaga na Liga dos Campeões da OFC e,
  em 2018 e 2019, na final do título geral) entra como fase à parte ("Desempate da vaga (Top-4)"), fora da tabela, sem mudar
  o campeão; as repescagens com a 2ª divisão de Port Vila ficam de fora;
- a Super League (6 clubes, desde 2024/25) é a mesma competição da Premia Divisen;
- as edições de 1975 a 2009 (quando a liga de Port Vila era a 1ª divisão de fato) ficam para a fase 4, como torneio regional;
  a 2ª divisão de Port Vila (First Division, Premier League desde 2024/25) fica de fora;
- nomes das edições pelo título da página da RSSSF ("2009/10", "2016", "2017", "2017/18", "2024", "2024/25"); pontuação
  3-1-0 em todas.

A RSSSF nomeia a página pelo ano em que termina a temporada (vanuatu09 = 2009/10, vanuatu2011 = 2010/11 ... vanuatu2016 =
2016, vanuatu2017 = 2017, vanuatu2018 = 2017/18 ...). Cada trecho é (página, linha inicial, linha final, fase, grupo), em
linhas do texto puro (rsssf_oce.texto, a partir de 0).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "van-2"
PASTA_RSSSF = RAIZ / "data" / "coleta" / "van-1" / "rsssf"   # as páginas da van-1 (nada baixado de novo)
PACOTE = RAIZ / "data" / "coleta" / SLUG / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

UNICA = "Fase única"
TOP4 = "Desempate da vaga (Top-4)"


@dataclass
class Edicao:
    temporada: str
    ano_inicio: int
    ano_fim: int
    nome_oficial: str
    trechos: list[tuple[str, int, int, str, str]]
    turnos: str
    obs: str = ""
    incompleta: str = ""
    pontos: tuple[int, int, int] = (3, 1, 0)


# (temporada, ano inicial, ano final, nome na página, trechos, turnos, observação, incompleta)
_ED: list[tuple] = [
    ("2009/10", 2009, 2010, "Premia Divisen 2009/10", [("vanuatu09", 210, 318, UNICA, "")], "turno e returno",
     "os 5 primeiros foram ao campeonato nacional de 2010 (National Soccer League); Teouma Academy é a seleção de base do "
     "país (provavelmente sub-17), admitida na liga", "a RSSSF só tem parte dos jogos (a 1ª rodada e as rodadas 10 a 14)"),
    ("2010/11", 2010, 2011, "Premia Divisen 2010/11", [("vanuatu2011", 171, 344, UNICA, "")], "turno e returno",
     "os 5 primeiros foram ao campeonato nacional de 2011", ""),
    ("2011/12", 2011, 2012, "Premia Divisen 2011/12", [("vanuatu2012", 17, 36, UNICA, "")], "turno e returno",
     "os 5 primeiros foram ao campeonato nacional de 2012; os 56 jogos são do ogol (a RSSSF só tem a tabela final), "
     "conferidos com ela (VAN2-002)", ""),
    ("2012/13", 2012, 2013, "Premia Divisen 2012/13", [("vanuatu2013", 19, 162, UNICA, "")], "turno e returno",
     "os 3 primeiros foram ao campeonato nacional de 2013 (National Super League); a liga foi toda jogada de "
     "setembro a dezembro de 2012", ""),
    ("2013/14", 2013, 2014, "Premia Divisen 2013/14", [("vanuatu2014", 187, 331, UNICA, "")], "turno e returno",
     "os 4 primeiros foram ao campeonato nacional de 2014; a 1ª rodada foi jogada em dezembro, depois da 7ª", ""),
    ("2014/15", 2014, 2015, "Premia Divisen 2014/15", [("vanuatu2015", 175, 345, UNICA, "")], "turno e returno",
     "os 4 primeiros foram ao campeonato nacional de 2015; rodadas fora de ordem (ciclone Pam e a Liga dos Campeões da OFC)", ""),
    ("2016", 2016, 2016, "Premia Divisen 2016",
     [("vanuatu2016", 22, 249, UNICA, ""), ("vanuatu2016", 257, 287, TOP4, "")], "turno e returno",
     "não houve campeonato nacional em 2016 com os clubes de Port Vila; o Top-4 (dezembro, turno único) foi do Erakor Golden "
     "Star, que foi à Liga dos Campeões da OFC de 2017 e à decisão do título geral (VFF TVL Cup) com o campeão nacional", ""),
    ("2017", 2017, 2017, "Premia Divisen 2017",
     [("vanuatu2017", 189, 345, UNICA, ""), ("vanuatu2017", 346, 362, TOP4, "")], "turno e returno",
     "o Top-4 (\"AFIC Top 4 Competition\", junho e julho) foi do Erakor Golden Star (2-0 na final sobre o Ifira Black Bird), "
     "que foi à Liga dos Campeões da OFC de 2018", ""),
    ("2017/18", 2017, 2018, "Premia Divisen 2017/18",
     [("vanuatu2018", 80, 256, UNICA, ""), ("vanuatu2018", 270, 289, TOP4, "")], "turno e returno",
     "título no saldo de gols: o Erakor Golden Star se via campeão até 17/05, quando o W.O. da 6ª rodada contra o Shepherds "
     "United passou de 0-1 a 0-3; o Top-4 (\"Super League\", maio e junho) foi do Erakor Golden Star (2-0 na final sobre o "
     "Ifira Black Bird), que foi à Liga dos Campeões da OFC de 2019 e à final do título geral com o campeão nacional", ""),
    ("2018/19", 2018, 2019, "Premia Divisen 2018/19",
     [("vanuatu2019", 21, 199, UNICA, ""), ("vanuatu2019", 200, 215, TOP4, "")], "turno e returno",
     "o Ifira Black Bird perdeu 1 ponto (jogador irregular na 2ª rodada); com a desistência do Amicale, o Yatel escapou do "
     "rebaixamento; o Top-4 (\"Super League\", abril e maio) foi do Galaxy (2-1 na final sobre o Tafea), que foi à Liga dos "
     "Campeões da OFC de 2020 e à final do título geral com o campeão nacional", ""),
    ("2019/20", 2019, 2020, "Premia Divisen 2019/20",
     [("vanuatu2020", 113, 273, UNICA, ""), ("vanuatu2020", 283, 295, TOP4, "")], "turno e returno",
     "a liga parou de dezembro de 2019 a setembro de 2020 (ciclone Harold e covid-19); ninguém caiu (a liga passou a 10 "
     "clubes); o Top-4 (\"Super League\", outubro de 2020) foi do Galaxy (3-1 na final sobre o Ifira Black Bird), que foi ao "
     "campeonato nacional de 2020", ""),
    ("2020/21", 2020, 2021, "Premia Divisen 2020/21", [("vanuatu2021", 111, 321, UNICA, "")], "turno e returno",
     "o Galaxy ganhou os 18 jogos", ""),
    ("2021/22", 2021, 2022, "Premia Divisen 2021/22", [("vanuatu2022", 31, 250, UNICA, "")], "turno e returno",
     "a liga parou seis meses (de novembro de 2021 a maio de 2022) pela covid-19; ninguém caiu (a liga passou a 12 clubes)", ""),
    ("2022/23", 2022, 2023, "Premia Divisen 2022/23", [("vanuatu2023", 192, 485, UNICA, "")], "turno e returno",
     "de outubro de 2022 a outubro de 2023", ""),
    ("2024", 2024, 2024, "Premia Divisen 2024", [("vanuatu2024", 105, 267, UNICA, "")], "turno único",
     "de março a julho de 2024, em turno único; na reforma de 2024/25 os 6 primeiros formaram a Super League e os outros, "
     "menos o Penama (rebaixado), foram para a Premier League (o novo 2º nível de Port Vila)", ""),
    ("2024/25", 2024, 2025, "Super League 2024/25", [("vanuatu2025", 88, 188, UNICA, "")], "turno e returno",
     "a primeira Super League (6 clubes); Galaxy e Ifira Black Bird empataram em pontos: campeão o Galaxy pelo confronto direto", ""),
    ("2025/26", 2025, 2026, "Super League 2025/26", [("vanuatu2026", 100, 190, UNICA, "")], "turno e returno", "", ""),
]

EDICOES: list[Edicao] = [Edicao(t, a0, a1, n, tr, tu, obs=o, incompleta=inc) for t, a0, a1, n, tr, tu, o, inc in _ED]

# temporadas de mais de um ano civil: da linha (página, linha) em diante, todas as datas são do ano final (antes, julho a
# dezembro no ano inicial e janeiro a junho no final)
LINHA_ANO_FIM: dict[str, tuple[str, int]] = {
    "2019/20": ("vanuatu2020", 218),   # "NB: league interrupted due to cyclone Harold and Covid-19 pandemic" (volta em setembro de 2020)
    "2021/22": ("vanuatu2022", 146),   # "NB: competition suspended for six months" (volta em maio de 2022)
    "2022/23": ("vanuatu2023", 298),   # da 9ª rodada (fevereiro de 2023) ao fim (outubro de 2023)
}
