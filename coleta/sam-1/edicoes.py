"""Edições da 1ª divisão de Samoa (sam-1): a Samoa National League (a liga de Upolu, a ilha da capital; "Upolu Premier
League" desde 2014/15), uma edição por título, como na lista de campeões da RSSSF (samoachamp.html). Escopo aprovado pelo
Guilherme em 02/12/2026, depois de pesquisa a fundo:
- 1979 a 2026; 1986-1996 sem campeão conhecido (não entram); fora a liga de Savai'i, as copas (fase 2), a 2ª divisão, a
  liga feminina e os torneios entre ilhas;
- campeões pela lista da RSSSF (bate com a Wikipédia): 1997-1999 pelo playoff entre campeões ("Championship of
  Champions"); 2000 Titavi (combinado de elite); 2001 Sogi (líder da liga; o Lepea ganhou o playoff); 2003 Lepea (a ANZ
  Cup; a Premier League/GM Bakery foi do Sogi); 2006 e 2007 pela final do playoff; 2019 Lupe ole Soaga (temporada
  interrompida pelo sarampo); 2024 Vaipuna (tabela somada de todas as fases; o Lupe ganhou o mata-mata dos 8 primeiros);
- 1981: título dividido (Vaivase-tai e SCOPA).

O nome do arquivo da RSSSF nem sempre é o ano da temporada (samoa2010 = 2009/10, samoa2023 = 2022, samoa2025 = 2024,
samoa2025a = 2025). Pontuação 2-1-0 em 1984, 1985, 1999, 2000 e 2002; 3-1-0 nos demais.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto puro (rsssf_oce.texto).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "sam-1"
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
    oficial: bool = True


PARTE = "a RSSSF só tem parte dos jogos"
SO = "só o campeão na RSSSF"
# (temporada, ano inicial, ano final, trechos, pontos, observação, incompleta)
_ED: list[tuple] = [
    ("1979", 1979, 1979, [], None, SO, ""),
    ("1980", 1980, 1980, [], None, SO, ""),
    ("1981", 1981, 1981, [], None, "título dividido entre Vaivase-tai e SCOPA (Samoa College Old Pupils Association)", ""),
    ("1982", 1982, 1982, [], None, SO, ""),
    ("1983", 1983, 1983, [], None, SO, ""),
    ("1984", 1984, 1984, [("samoa84", 12, 29, UNICA, "")], (2, 1, 0), "12 clubes, turno único", "só a tabela final na RSSSF"),
    ("1985", 1985, 1985, [("samoa85", 12, 29, UNICA, "")], (2, 1, 0), "12 clubes, turno único",
     "só a tabela final na RSSSF, sem os gols"),
    ("1997", 1997, 1997, [], None, "campeão do playoff entre campeões (\"Champ of Champions\")", ""),
    ("1998", 1998, 1998, [], None, "campeão do playoff entre campeões (\"Championship of Champions\")", ""),
    ("1999", 1999, 1999, [("samoa99", 13, 81, TITULO, "")], (2, 1, 0),
     "grupos Norte e Sul (sem dados) e o torneio final dos 8 primeiros (\"Championship of Champions\")", PARTE),
    ("2000", 2000, 2000, [("samoa00", 12, 126, UNICA, "")], (2, 1, 0),
     "o Titavi era um combinado de elite quase igual à seleção, e jogou também a seleção sub-20; depois a liga, a \"Cup "
     "Championship\" (sem os dois) foi do Sogi", PARTE),
    ("2001", 2001, 2001, [("samoa01", 12, 50, UNICA, "")], (3, 1, 0),
     "campeão o líder da liga (Sogi); o Lepea ganhou o playoff entre campeões", PARTE),
    ("2002", 2002, 2002, [("samoa02", 64, 129, UNICA, "")], (2, 1, 0), "ANZ Premier League", PARTE),
    ("2003", 2003, 2003, [("samoa03", 112, 211, UNICA, "")], (3, 1, 0),
     "a ANZ Cup, que a RSSSF e a Wikipédia contam como o título; a Premier League (GM Bakery Trophy) foi do Sogi",
     "a RSSSF só tem parte dos jogos (faltam as rodadas 4 e 5)"),
    ("2004", 2004, 2004, [("samoa04", 134, 241, UNICA, "")], (3, 1, 0), "turno único (9 rodadas)", ""),
    ("2005", 2005, 2005, [("samoa05", 12, 100, UNICA, "")], (3, 1, 0),
     "campeão o Tuanaimoto Breeze, o Lepea com outro nome (Wikipédia e nota da RSSSF de 2004)", PARTE),
    ("2006", 2006, 2006, [("samoa06", 15, 18, FINAL, "")], None,
     "da liga só se conhece a final do playoff entre campeões, vencida pelo Vaivase-tai (sem placar)", ""),
    ("2007", 2007, 2007, [("samoa07", 12, 42, UNICA, ""), ("samoa07", 42, 47, FINAL, "")], (3, 1, 0),
     "campeão o vencedor da final do playoff entre campeões (\"Champ of Champs\")", PARTE),
    ("2008", 2008, 2008, [("samoa08", 13, 36, UNICA, "")], (3, 1, 0), "", PARTE),
    ("2009/10", 2009, 2010, [("samoa2010", 17, 214, UNICA, "")], (3, 1, 0),
     "Central United e USP excluídos na metade (os resultados continuaram valendo)", ""),
    ("2010/11", 2010, 2011, [("samoa2011", 19, 239, UNICA, "")], (3, 1, 0), "", ""),
    ("2011/12", 2011, 2012, [], None, SO, ""),
    ("2012/13", 2012, 2013, [("samoa2013", 19, 48, UNICA, "")], (3, 1, 0), "", "só a tabela final na RSSSF (falta um clube)"),
    ("2013/14", 2013, 2014, [], None, SO, ""),
    ("2014/15", 2014, 2015, [("samoa2015", 15, 163, UNICA, "")], (3, 1, 0),
     "o Leauvaa desistiu depois de 4 jogos (o resto foi dado 0-3)", "a RSSSF só tem parte dos jogos com placar (as rodadas 8 a 11 só com o resultado)"),
    ("2016", 2016, 2016, [("samoa2016", 19, 207, UNICA, "")], (3, 1, 0), "", "a RSSSF só tem parte dos jogos com placar (15 sem placar)"),
    ("2017", 2017, 2017, [("samoa2017", 17, 169, UNICA, "")], (3, 1, 0), "", "a RSSSF só tem parte dos jogos (faltam as rodadas 4 e 8)"),
    ("2018", 2018, 2018, [("samoa2018", 22, 310, UNICA, "")], (3, 1, 0),
     "Vaimoso excluído depois de 3 ausências (o resto foi dado 0-3); Kiwi campeão pelo saldo sobre o Lupe ole Soaga", ""),
    ("2019", 2019, 2019, [("samoa2019", 15, 201, UNICA, "")], (3, 1, 0),
     "interrompida depois de 16 rodadas pelo estado de emergência do sarampo; o líder foi declarado campeão", ""),
    ("2020", 2020, 2020, [("samoa2020", 15, 180, LIGA, ""), ("samoa2020", 180, 192, QUARTAS, ""),
                          ("samoa2020", 192, 196, SEMI, ""), ("samoa2020", 196, 199, TERCEIRO, ""),
                          ("samoa2020", 199, 205, FINAL, "")], (3, 1, 0),
     "turno único e mata-mata dos 8 primeiros; o Lupe ole Soaga ganhou as duas fases", ""),
    ("2021", 2021, 2021, [("samoa2021", 19, 339, UNICA, "")], (3, 1, 0),
     "Moata'a excluído depois da 19ª rodada (o resto foi dado 0-3)", ""),
    ("2022", 2022, 2022, [("samoa2023", 19, 188, UNICA, "")], (3, 1, 0), "", ""),
    ("2023", 2023, 2023, [("samoa2024", 17, 332, UNICA, "")], (3, 1, 0),
     "Togafuafua e Alamagoto saíram (o resto foi dado 0-3)", ""),
    ("2024", 2024, 2024, [("samoa2025", 20, 189, LIGA, ""), ("samoa2025", 189, 274, GRUPOS, ""),
                          ("samoa2025", 274, 280, SEMI, ""), ("samoa2025", 280, 289, FINAL, "")], (3, 1, 0),
     "fase regular, dois grupos dos 8 primeiros e mata-mata; o Vaipuna é o campeão pela tabela somada de todas as fases "
     "(RSSSF); o Lupe ole Soaga ganhou a final, nos pênaltis; Faleasi'u, Kiwi e Sogi excluídos por W.O.", ""),
    ("2025", 2025, 2025, [("samoa2025a", 22, 192, LIGA, ""), ("samoa2025a", 192, 277, TITULO, "")], (3, 1, 0),
     "fase regular e o turno único dos 8 primeiros; Moata'a excluído", ""),
    ("2026", 2026, 2026, [("samoa2026", 15, 258, UNICA, "")], (3, 1, 0), "10 clubes, turno e returno", ""),
]

EDICOES: list[Edicao] = [Edicao(t, i, f, f"Samoa National League {t}", tr, pts, obs=o, incompleta=inc)
                         for t, i, f, tr, pts, o, inc in _ED]
