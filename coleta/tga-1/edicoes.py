"""Edições da 1ª divisão de Tonga (tga-1): o campeonato de clubes da federação (Lion Shield e A Grade nos anos 1970 e 1980;
Tongatapu Inter Club Championship de 1984 a 1991; Tonga Club Championship nos anos 1990; Major League desde 2002; TFA
Major League Premier Division desde 2010/11), uma edição por título, como na lista de campeões da RSSSF
(tongachamp.html). Escopo aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo:
- 1969/70 a 2025; fora os anos sem campeão conhecido (1972-73, 1976-77, 1979, 1992-93, 1995-97), os não disputados (2010;
  2020, com a Challenge Cup no lugar da liga; 2024) e 2026 (o Folaha foi campeão da "stage one" em 05/12; não está claro
  se há uma 2ª etapa, e a RSSSF ainda não tem 2026);
- 1971/72: título dividido entre Kolofo'ou, Veitongo e Ngele'ia: três campeões, sem vice (D-168, 23/12/2026, como a D-07;
  antes a edição ficava sem campeão, com a observação, como a
  D-31); 1991: a RSSSF não sabe o campeão, mas tem 11 jogos: edição sem campeão, como o 2000 da Samoa Americana;
- 1984 a 1991: o campeonato de clubes de Tongatapu, que a RSSSF e a Wikipédia contam como o título nacional;
- 1994: só o campeão (a RSSSF só tem a final da Coca-Cola Trophy, que é um torneio de copa);
- 2021: só a Premier League da 2ª etapa (a 1ª etapa juntou 24 clubes de todas as divisões para separar as divisões);
- 2022: a final ("Veitongo bt Navutoka" na RSSSF) com o 9-1 do Oceania Football Center (explicacoes.CORRIGE);
- 2025: só o campeão (Nukuhetulu), como na RSSSF e na Wikipédia (a federação fala em temporada "2024-25").
Ficam de fora as copas (Tonga Chronicle Cup, BP Cup, Challenge Cup, TFA Cup), a Divisão B (1970/71), as divisões de baixo,
as ligas de Vava'u e 'Eua e os torneios de pré-temporada.

O nome da página da RSSSF nem sempre é o ano da edição (ver baixar_rsssf.py). Pontuação: 2 por vitória nas tabelas dos
anos 1970 e 1980 (1970/71, 1984, 1985), 3 desde 2002.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto lido (ler.linhas).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "tga-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

UNICA = "Fase única"
LIGA = "Fase regular"
GRUPOS = "Fase de grupos"
TITULO = "Grupo do título"
BAIXO = "Grupo inferior"
PRELIM = "Fase preliminar"
QUARTAS = "Quartas de final"
SEMI = "Semifinal"
TERCEIRO = "Disputa do 3º lugar"
FINAL = "Final"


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
P2 = (2, 1, 0)
P3 = (3, 1, 0)
LION = "Lion Shield"
INTER = "Tongatapu Inter Club Championship"
CLUBCH = "Tonga Club Championship"
MAJOR = "Tonga Major League"
PREMIER = "TFA Major League Premier Division"
# (temporada, ano inicial, ano final, nome, trechos, pontos, observação, incompleta)
_ED: list[tuple] = [
    ("1969/70", 1969, 1970, f"{LION} 1969/70", [], None, "o 1º campeonato (1970)", ""),
    ("1970/71", 1970, 1971, f"{LION} 1970/71", [("tonga71", 17, 25, UNICA, ""), ("tonga71", 32, 40, UNICA, ""),
                                                 ("tonga71", 77, 82, UNICA, "")], P2,
     "Divisão A (Kalasi \"A\"), 12 clubes; jogos de 1 hora no Teufaiva Sportsground; a RSSSF dá as rodadas de 17 e "
     "24/11/1970 como sábados (no calendário, terças-feiras): fica a data da página", PARTE),
    ("1971/72", 1971, 1972, f"{LION} 1971/72", [], None,
     "título dividido entre Kolofo'ou, Veitongo e Ngele'ia (RSSSF e Wikipédia): três campeões, sem vice (D-168)",
     "sem os jogos (a RSSSF tem jogos da temporada, mas sem separar as divisões)"),
    ("1974", 1974, 1974, f"{LION} 1974", [], None, SO, ""),
    ("1975", 1975, 1975, "Class I 1975", [], None, "Class I (1ª divisão), 8 clubes", "só o campeão e o vice na RSSSF"),
    ("1977/78", 1977, 1978, "A Grade 1977/78", [], None,
     "começou em 17/12/1977, 7 clubes; a lista de campeões da RSSSF dá o título como de 1978", SO),
    ("1980/81", 1980, 1981, "Senior Division 1980/81", [], None,
     "a RSSSF não sabe a que temporada o título se refere exatamente (dado em fevereiro de 1982 como de 1980 e da \"última "
     "temporada\")", "só o campeão e o vice na RSSSF"),
    ("1982", 1982, 1982, "A Grade 1982", [], None, "13 clubes; jogos de 55 minutos aos sábados no Mala'e Pangai", SO),
    ("1983", 1983, 1983, "A Grade 1983", [], None, "13 clubes", SO),
    ("1984", 1984, 1984, f"{INTER} 1984", [("tonga84", 14, 31, UNICA, "")], P2,
     "1ª divisão (Class 1), 14 clubes, turno único; tabela publicada pelo Tonga Chronicle de 05/10/1984",
     "só a tabela final, sem os gols"),
    ("1985", 1985, 1985, f"{INTER} 1985", [("tonga85", 14, 32, UNICA, "")], P2, "14 clubes, turno único",
     "só a tabela final, sem os gols (com 2 derrotas a mais que vitórias)"),
    ("1986", 1986, 1986, f"{INTER} 1986", [], None, SO, ""),
    ("1987", 1987, 1987, f"{INTER} 1987", [], None, SO, ""),
    ("1988", 1988, 1988, f"{INTER} 1988", [], None, SO, ""),
    ("1989", 1989, 1989, f"{INTER} 1989", [], None, SO, ""),
    ("1990", 1990, 1990, f"{INTER} 1990", [("tonga90", 14, 33, UNICA, "")], None, "", PARTE),
    ("1991", 1991, 1991, f"{INTER} 1991 (Winfield Trophy)", [("tonga91", 14, 29, UNICA, "")], None,
     "a RSSSF não sabe o campeão: a edição fica sem campeão", PARTE),
    ("1994", 1994, 1994, f"{CLUBCH} 1994", [], None,
     "fica o campeão da lista da RSSSF e da Wikipédia; a página da RSSSF só tem a final da Coca-Cola Trophy (Navutoka 1-0 "
     "Ngele'ia), que é um torneio de copa", SO),
    ("1998", 1998, 1998, f"{CLUBCH} 1998", [], None, "1ª divisão", "só os 3 primeiros na RSSSF, sem os números"),
    ("1999", 1999, 1999, f"{CLUBCH} 1999", [("tonga99", 19, 23, FINAL, "")], None, "1ª divisão, decidida numa final",
     "só a final na RSSSF"),
    ("2000", 2000, 2000, f"{CLUBCH} 2000", [], None, SO, ""),
    ("2001", 2001, 2001, f"{CLUBCH} 2001", [], None, SO, ""),
    ("2002", 2002, 2002, f"{MAJOR} 2002", [("tonga02", 13, 21, UNICA, "")], P3,
     "turno único (o campeão jogou 9 vezes: 10 clubes); a última rodada em agosto",
     "só os 2 primeiros da tabela na RSSSF (o 2º sem os gols)"),
    ("2003", 2003, 2003, f"{MAJOR} 2003", [("tonga03", 13, 112, UNICA, "")], P3,
     "10 clubes, turno único; parada de 15/06 a 19/07 pelos Jogos do Pacífico Sul; nas rodadas de dois dias (3 e 4/05, "
     "14 e 15/06) fica o 1º dia; a tabela é a da RSSSF (entre colchetes, os gols que o site da OFC dava)",
     "a RSSSF só tem parte dos jogos (falta a 6ª rodada e um jogo da 5ª)"),
    ("2004", 2004, 2004, f"{MAJOR} 2004", [], None, SO, ""),
    ("2005", 2005, 2005, f"{MAJOR} 2005", [], None, SO, ""),
    ("2006", 2006, 2006, f"{MAJOR} 2006", [("tonga06", 12, 18, UNICA, "")], None, "Premiers Division",
     "a RSSSF só tem parte dos jogos (1, da última rodada)"),
    ("2007", 2007, 2007, f"{MAJOR} 2007", [], None, SO, ""),
    ("2008", 2008, 2008, f"{MAJOR} 2008", [], None, SO, ""),
    ("2009", 2009, 2009, f"{MAJOR} 2009", [("tonga09", 12, 28, UNICA, "")], None,
     "Premier Division, 5 clubes; começou em março; o título do Marist encerrou 11 anos seguidos do Lotoha'apai",
     "a RSSSF só tem parte dos jogos (2, da 9ª rodada) e a ordem final, sem os números"),
    ("2010/11", 2010, 2011, "Spare-Parts Zone Major League Premier Division 2010/11",
     [("tonga2011", 19, 71, LIGA, ""), ("tonga2011", 71, 79, SEMI, ""), ("tonga2011", 79, 82, TERCEIRO, ""),
      ("tonga2011", 82, 87, FINAL, "")], P3,
     "fase regular (7 clubes) e mata-mata dos 4 primeiros; a final em 09/04/2011 no Tonga's Home of Football, 'Atele",
     "a RSSSF só tem parte dos jogos (falta a 1ª rodada; a tabela é a dos jogos conhecidos)"),
    ("2011/12", 2011, 2012, f"{PREMIER} 2011/12", [], None, SO, ""),
    ("2013", 2013, 2013, f"{PREMIER} 2013", [("tonga2013", 15, 58, UNICA, "")], P3,
     "4 clubes, turno e returno; as 2 últimas rodadas foram canceladas", ""),
    ("2013/14", 2013, 2014, f"{PREMIER} 2013/14", [("tonga2014", 17, 41, UNICA, "")], P3, "7 clubes",
     "a RSSSF só tem parte dos jogos (2, da 5ª rodada)"),
    ("2015", 2015, 2015, f"{PREMIER} 2015", [("tonga2015", 17, 30, UNICA, "")], None,
     "6 clubes; o começo, marcado para 21/03, foi adiado pelo mau tempo", "a RSSSF só tem parte dos jogos (1)"),
    ("2016", 2016, 2016, f"{PREMIER} 2016", [("tonga2016", 17, 22, FINAL, "")], None, "decidida numa final", "só a final na RSSSF"),
    ("2017", 2017, 2017, f"{PREMIER} 2017", [("tonga2017", 17, 22, FINAL, "")], None, "decidida numa final", "só a final na RSSSF"),
    ("2018", 2018, 2018, f"{PREMIER} 2018", [("tonga2018", 17, 22, FINAL, "")], None, "decidida numa final", "só a final na RSSSF"),
    ("2019", 2019, 2019, "Tonga Premier League 2019", [("tonga2019", 17, 116, UNICA, "")], P3,
     "8 clubes, três turnos; o Veitongo ganhou os 21 jogos",
     "a RSSSF só tem parte dos jogos; a tabela final só com o saldo de gols"),
    ("2021", 2021, 2021, "TFA Major League 2021 (Premier League)", [("tonga2021", 152, 238, LIGA, ""),
                                                                    ("tonga2021", 239, 246, QUARTAS, "")], P3,
     "a Premier League da 2ª etapa: 8 clubes, turno único, e playoff de todos (o 1º direto às semifinais); o Fahefa "
     "desistiu depois do 1º jogo (o resto foi dado 0-3); fora a 1ª etapa (24 clubes de todas as divisões, que serviu para "
     "separar as divisões)",
     "o playoff só com o vencedor na RSSSF, salvo as quartas de final (sem placar nas semifinais, no 3º lugar e na final)"),
    ("2022", 2022, 2022, "TFA Major League 2022", [("tonga2022", 18, 106, LIGA, ""), ("tonga2022", 106, 116, QUARTAS, ""),
                                                  ("tonga2022", 116, 118, FINAL, "")], P3,
     "fase regular (8 clubes, turno único; o Popua foi excluído depois de 3 W.O.) e mata-mata (o 1º direto às semifinais)",
     "faltam as semifinais na RSSSF; a final só com o vencedor (o placar vem do Oceania Football Center)"),
    ("2023", 2023, 2023, "TFA Major League 2023", [("tonga2023", 31, 36, SEMI, ""), ("tonga2023", 36, 39, TERCEIRO, ""),
                                                  ("tonga2023", 39, 43, FINAL, "")], P3,
     "fase regular (7 clubes, turno e returno; o Fasi moe Afi desistiu antes de jogar) e mata-mata dos 4 primeiros",
     "a fase regular com 36 jogos da plataforma de resultados da federação (Comet), incompleta (o Navutoka tem 9 dos 14; a "
     "RSSSF só dá a ordem e os números do 1º, o Navutoka: 14 vitórias em 14 jogos); os W.O. (\"WBD\") contra o Fasi moe Afi, "
     "que desistiu antes de jogar, ficam fora, menos o 3-0 do Lotoha'apai United, provável placar dado (revisão de 24/12/2026, "
     "RC5-169)"),
    ("2025", 2025, 2025, "TFA Major League 2025", [], None,
     "fica o campeão da RSSSF e da Wikipédia; a federação fala em temporada \"2024-25\" e no título da \"Senior Men's "
     "Division\" da Major League", SO),
]

EDICOES: list[Edicao] = [Edicao(t, i, f, n, tr, pts, obs=o, incompleta=inc) for t, i, f, n, tr, pts, o, inc in _ED]
