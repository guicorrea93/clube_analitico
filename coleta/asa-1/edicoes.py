"""Edições da 1ª divisão da Samoa Americana (asa-1): a liga da FFAS (ASFA Soccer League até 2007; FFAS Senior League
de 2008 a 2015, com a Divisão 1 de 2012 a 2015; FFAS National League desde 2016), uma edição por título, como na lista
de campeões da RSSSF (amsamoachamp.html). Escopo aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo:
- 1976 a 2025; fora os anos sem campeão conhecido (1977-80, 1984-91, 1993-96, 1998, 2004 e 2006), 2020 (não houve), 2026
  (sem resultado), a Divisão 2 (2012-2015), a President's Cup, o torneio de 7 contra 7 de 2006 (a Wikipédia dá o Tafuna
  Jets; a RSSSF não conta como título), a liga dissidente de 2002 e as ligas escolares e de base;
- 2000 (1999/2000): título dividido entre PanSa e Wild Wild West: dois campeões, sem vice (D-167, 23/12/2026, como a D-07;
  antes a edição ficava sem campeão);
- temporadas que cruzam o ano com a barra: "1996/97", "1999/2000" e "2004/05", as de 1997, 2000 e 2005 da lista de campeões
  (revisão de 23/12/2026, ASA1-001: antes "1997" com ano_inicio 1996, e o site mostrava "1996");
- 2025: os 110 jogos da plataforma de resultados da federação (Comet), conferidos com a tabela da RSSSF (ASA1-002);
- 1976 (Tafuna Jets: a RSSSF dá o clube como fundado em 1987) e 2003 (Manumea: "assumed" pela RSSSF) ficam, com a
  observação.

O nome da página da RSSSF nem sempre é o ano da edição: amsamoa97 = 1996/97 (a de 1997), amsamoa00 = 1999/2000 (a de
2000), amsamoa05 = 2004/05 (a de 2005), amsamoa07a = 2007 (amsamoa07 é o torneio de 7 contra 7 de 2006). Pontuação
3-1-0 em todas as edições com tabela.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto lido (ler.linhas).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "asa-1"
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
P3 = (3, 1, 0)
# (temporada, ano inicial, ano final, nome, trechos, pontos, observação, incompleta[, acumula])
_ED: list[tuple] = [
    ("1976", 1976, 1976, "ASFA Soccer League 1976", [], None,
     "a RSSSF dá o Tafuna Jets como fundado em 1987 (e, em 2006, fala no \"clube de vinte anos\"); fica o campeão da lista da "
     "RSSSF e da Wikipédia", ""),
    ("1981", 1981, 1981, "ASFA Soccer League 1981", [], None, SO, ""),
    ("1982", 1982, 1982, "ASFA Soccer League 1982", [], None, SO, ""),
    ("1983", 1983, 1983, "ASFA Soccer League 1983", [], None, SO, ""),
    ("1992", 1992, 1992, "ASFA Soccer League 1992", [], None, SO, ""),
    ("1996/97", 1996, 1997, "PYSO League 1996/97", [("amsamoa97", 12, 20, UNICA, "")], None,
     "a liga de 1996/97 (\"PYSO League\"), a 1997 da lista de campeões", "a RSSSF só tem 2 jogos (dezembro de 1996)"),
    ("1999", 1999, 1999, "ASFA Soccer League 1999", [], None, SO, ""),
    ("1999/2000", 1999, 2000, "ASFA Soccer League 1999/2000", [("amsamoa00", 23, 25, UNICA, "")], None,
     "título dividido entre PanSa e Wild Wild West (RSSSF e Wikipédia): dois campeões, sem vice (D-167); o Wild Wild West não "
     "está entre os 8 participantes que a RSSSF lista", "a RSSSF só tem um jogo (a última rodada)"),
    ("2001", 2001, 2001, "ASFA Soccer League 2001", [], None, SO, ""),
    ("2002", 2002, 2002, "ASFA Soccer League 2002", [], None,
     "a liga oficial (o PanSa perdeu um jogo só; o Utulei ficou 8 pontos atrás); fora a liga dissidente dos 14 clubes "
     "impedidos de jogar a oficial", "só o campeão e o vice na RSSSF"),
    ("2003", 2003, 2003, "ASFA Soccer League 2003", [], None,
     "campeão \"assumed\" pela RSSSF, a partir de um anúncio do primeiro-ministro de Samoa, Tuilaepa Sailele Malielegaoi "
     "(feriado se o Manumea ganhasse o título da Oceania); fica o campeão da lista da RSSSF e da Wikipédia", ""),
    ("2004/05", 2004, 2005, "ASFA Soccer League 2004/05", [("amsamoa05", 25, 28, SEMI, ""), ("amsamoa05", 28, 31, FINAL, "")],
     None, "17 clubes em três grupos; os 2 primeiros de cada num turno único; os 2 primeiros à final (RSSSF)",
     "a RSSSF só tem uma semifinal e a final"),
    ("2007", 2007, 2007, "ASFA Soccer League 2007", [("amsamoa07a", 13, 68, GRUPOS, "1"), ("amsamoa07a", 69, 126, GRUPOS, "2"),
                                                    ("amsamoa07a", 127, 131, SEMI, ""), ("amsamoa07a", 132, 135, FINAL, "")], P3,
     "dois grupos de 8 (turno único); os 2 primeiros de cada às semifinais", ""),
    ("2008", 2008, 2008, "FFAS Senior League 2008", [("amsamoa08", 12, 170, UNICA, "")], P3,
     "13 clubes, turno único; Utulei Youth excluído depois de 3 ausências (o resto foi dado 0-3)", PARTE),
    ("2009", 2009, 2009, "FFAS Senior League 2009", [("amsamoa09", 13, 134, UNICA, "")], P3,
     "interrompida depois da 7ª rodada (de 9) pelo tsunami de 29/09/2009, que estragou o único campo de Pago Pago; os "
     "playoffs dos 4 primeiros também foram cancelados e o líder foi declarado campeão", ""),
    ("2010", 2010, 2010, "FFAS Senior League 2010", [("amsamoa2010", 25, 169, GRUPOS, ""), ("amsamoa2010", 170, 182, PRELIM, ""),
                                                    ("amsamoa2010", 182, 190, QUARTAS, ""), ("amsamoa2010", 190, 194, SEMI, ""),
                                                    ("amsamoa2010", 194, 197, TERCEIRO, ""), ("amsamoa2010", 197, 200, FINAL, "")],
     P3, "dois grupos (turno único); os 6 primeiros de cada ao mata-mata (os 2 primeiros direto às quartas)", ""),
    ("2011", 2011, 2011, "FFAS Senior League 2011", [("amsamoa2011", 23, 54, GRUPOS, ""), ("amsamoa2011", 54, 60, SEMI, ""),
                                                    ("amsamoa2011", 60, 63, TERCEIRO, ""), ("amsamoa2011", 63, 66, FINAL, "")],
     P3, "dois grupos de 9 (turno único); os 2 primeiros de cada às semifinais",
     "a RSSSF só tem as tabelas dos grupos e o mata-mata"),
    ("2012", 2012, 2012, "FFAS Senior League 2012 Division 1", [("amsamoa2012", 19, 136, UNICA, "")], P3,
     "Divisão 1, 8 clubes, turno e returno; o 7º e o 8º ao playoff de rebaixamento (sem dados); o Vaitogi United (6º) e o "
     "Kiwi Soccers (8º) não estão na Divisão 1 de 2013, \"replaced\" pelo FC SKBC e pelo Taputimu Youth (OFC, 09/08/2013, "
     "sem a causa); o Kiwi não teve time masculino em 2013, o Vaitogi jogou a Divisão 2 e o Pago Youth B (7º) ficou", ""),
    ("2013", 2013, 2013, "FFAS Senior League 2013 Division 1", [("amsamoa2013", 19, 97, UNICA, "")], P3,
     "Divisão 1, 8 clubes, turno único; o Black Roses (7º) perdeu o playoff de rebaixamento para o Vaiala Tongan (3-1) e "
     "o Pago Youth B (8º) caiu direto", ""),
    ("2014", 2014, 2014, "FFAS Senior League 2014 Division 1", [("amsamoa2014", 17, 87, UNICA, "")], P3,
     "Divisão 1, 5 clubes, turno e returno (o Pago Youth estava suspenso, o Tafuna Jets desistiu e o Taputimu Youth saiu "
     "da federação)", ""),
    ("2015", 2015, 2015, "FFAS Senior League 2015 Division 1", [("amsamoa2015", 17, 92, UNICA, "")], P3,
     "Divisão 1, 6 clubes, turno e returno; o Vaiala Tongan foi excluído (os jogos dele no 2º turno foram anulados) e o "
     "PanSa, depois do 2º W.O.", "a RSSSF só tem parte dos jogos com placar (as rodadas 9 e 10 só com o resultado)"),
    ("2016", 2016, 2016, "FFAS National League 2016", [("amsamoa2016", 20, 120, LIGA, ""), ("amsamoa2016", 120, 167, TITULO, ""),
                                                      ("amsamoa2016", 167, 210, BAIXO, "")], P3,
     "fase regular (10 clubes, turno único), depois o grupo dos 5 primeiros (o título) e o dos 5 últimos",
     "o grupo inferior não terminou: 3 jogos sem placar na RSSSF e a classificação final sem os números"),
    ("2017", 2017, 2017, "FFAS National League 2017", [("amsamoa2017", 17, 115, UNICA, "")], P3,
     "12 clubes, turno único; Ilaoa & To'omata e Tafuna Jets excluídos depois de 2 W.O.",
     "a RSSSF só tem parte dos jogos (faltam as rodadas 4, 5, 7, 8 e 10 e quase toda a 6ª); a tabela final, sem os gols"),
    ("2018", 2018, 2018, "FFAS National League 2018", [("amsamoa2018", 20, 146, LIGA, ""), ("amsamoa2018", 146, 154, SEMI, ""),
                                                      ("amsamoa2018", 154, 157, TERCEIRO, ""), ("amsamoa2018", 157, 161, FINAL, "")],
     P3, "fase regular (12 clubes, turno único) e mata-mata dos 4 primeiros; Lion Heart e Tafuna Jets excluídos depois de "
     "2 W.O. (o resto foi dado 0-3)", ""),
    ("2019", 2019, 2019, "FFAS National League 2019", [("amsamoa2019", 20, 150, LIGA, ""), ("amsamoa2019", 150, 197, TITULO, ""),
                                                      ("amsamoa2019", 197, 225, BAIXO, "")], P3,
     "fase regular (11 clubes, turno único), depois os 5 primeiros (o título) e o 6º ao 9º, somando os pontos da fase "
     "regular; Green Bay e Tafuna Jets excluídos depois de 2 W.O. (o resto foi dado 0-3); as últimas rodadas foram "
     "canceladas (surto de sarampo e jogos sem importância)", "", True),
    ("2021", 2021, 2021, "FFAS National League 2021", [("amsamoa2021", 18, 187, UNICA, "")], P3, "10 clubes, turno e returno", ""),
    ("2022", 2022, 2022, "FFAS National League 2022", [("amsamoa2022", 18, 238, UNICA, "")], P3, "11 clubes, turno e returno", ""),
    ("2023", 2023, 2023, "FFAS National League 2023", [("amsamoa2023", 20, 140, LIGA, ""), ("amsamoa2023", 140, 187, TITULO, ""),
                                                      ("amsamoa2023", 187, 234, BAIXO, "")], P3,
     "fase regular (11 clubes, turno único), depois os 5 primeiros (o título) e os 5 seguintes, somando os pontos da fase "
     "regular (o Tafuna Jets não jogou a 2ª fase); a plataforma de resultados da federação mostra a 2ª metade como um returno "
     "de todos contra todos, com placares repetidos em datas diferentes e jogos até 09/12 (a liga acabou em 04/11): fica a RSSSF, "
     "cujos 55 jogos da fase regular batem com a plataforma (ASA1-004)", "", True),
    ("2024", 2024, 2024, "FFAS National League 2024", [("amsamoa2024", 18, 244, UNICA, "")], P3, "11 clubes, turno e returno", ""),
    ("2025", 2025, 2025, "FFAS National League 2025", [("amsamoa2025", 18, 31, UNICA, "")], P3,
     "11 clubes, turno e returno; os jogos da plataforma de resultados da federação (Comet), conferidos com a tabela da RSSSF", ""),
]

# temporada -> o ano da lista de campeões da RSSSF (amsamoachamp) e da Wikipédia
LISTA = {"1996/97": "1997", "1999/2000": "2000", "2004/05": "2005"}

EDICOES: list[Edicao] = [Edicao(t, i, f, n, tr, pts, obs=o, incompleta=inc, acumula=bool(x and x[0]))
                         for t, i, f, n, tr, pts, o, inc, *x in _ED]
