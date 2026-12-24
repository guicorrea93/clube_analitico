"""Correções e explicações da coleta do campeonato da Somália, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2004/06: "[date? (2004)]" e "[dates? (2004)]": o ano entre parênteses virava a nota dos jogos de baixo ("(2004)");
    # sai (os jogos ficam sem data, e o ano já é o da temporada)
    **{("soma04", n): (f"[{d}? (2004)]", f"[{d}?]", "o \"(2004)\" do cabeçalho sem data virava nota dos jogos")
       for n, d in ((66, "date"), (73, "dates"), (81, "dates"))},
    # 2018: "[Mar 30}": a chave no lugar do colchete
    ("soma2018", 169): ("[Mar 30}", "[Mar 30]", "chave no lugar do colchete de fechamento"),
    # 2025/26, rodada 20: "[Feb 20]", "[Feb 21]", "[Feb 22]" entre a rodada 19 (16 a 18 de julho) e "[Aug 6]": é julho
    # (o ogol dá os mesmos jogos em 20, 21 e 22 de julho)
    **{("soma2026", n): (f"[Feb {d}]", f"[Jul {d}]", "a rodada 20 está entre 18/07 e 06/08 (\"Feb\" no lugar de "
                                                    "\"Jul\"); o ogol dá os mesmos jogos em julho")
       for n, d in ((313, 20), (316, 21), (319, 22))},
    # 2021, play-off do título: a nota do W.O. continua em duas linhas ("[MCC had two players suspended ... in an earlier
    # match and" / "were refused permission to field them; they then declined to play]"); a 2ª linha se perdia: as duas
    # viram uma
    ("soma2021", 282): ("earlier match and", "earlier match and were refused permission to field them; they then "
                                             "declined to play]", "a nota do W.O. continuava na linha de baixo"),
    ("soma2021", 283): ("were refused permission to field them; they then declined to play]", "",
                        "a nota do W.O. continuava na linha de baixo (juntada à de cima)"),
    # 2021: "   Mogadishu City Club  18 11 5 2 27-12 38  [C]  Championship Playoff": o empatado em 1º com o Horseed vem
    # sem o número da posição e a linha não era lida; o play-off deu o título ao Horseed: fica em 2º
    **{("soma2021", n): ("   Mogadishu City Club ", " 2.Mogadishu City Club ",
                         "a linha do empatado em 1º vinha sem o número da posição (o play-off deu o título ao Horseed)")
       for n in (23, 267)},
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2004/06: "[Nov 4?, 2006]" (Elman x Dekedaha, rodada 13): o "?" depois do dia impedia a leitura do ano e a data saía
    # em 2004
    ("2004/06", "soma04:181"): {"data": "2006-11-04", "motivo": "data \"[Nov 4?, 2006]\": o \"?\" impedia a leitura do "
                                                                "ano (saía 2004); o dia é incerto na página"},
    # 2022, rodada 1: "Jeenyo  n/p Raadsan  [Raadsan dns; awarded 3-0 but later annulled as Jeenyo withdrew as well]": o
    # 3-0 dado foi anulado; o jogo fica só como não jogado (os dois desistiram: ANULA_CLUBE)
    ("2022", "soma2022:47"): {"oficial": None, "motivo": "o 3-0 dado ao Jeenyo (o Raadsan não entrou em campo) foi anulado "
                                                         "(\"later annulled as Jeenyo withdrew as well\")"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2004/06": ("Gasko", "o GASCO desistiu antes do 1º jogo (\"GASCO withdrew\"; \"entered the second division 2005\")"),
    "2022": [("Midnimo", "o Midnimo desistiu depois de um jogo (\"withdrew after playing one match (annulled)\")"),
             ("Raadsan", "o Raadsan desistiu antes de jogar (\"withdrew before playing a match\")"),
             ("LLPP Jeenyo", "o Jeenyo desistiu antes de jogar (\"withdrew before playing a match\")")],
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2004/06", "soma04:88"): "tabela da interrupção (outubro de 2004, \"Table at abandonment\"): não é a final",
}
_DATAS = ("O ogol dá outra data em {n} jogos ({q}): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes "
          "da RSSSF, que dá um jogo por dia; fica a data da RSSSF.")
_INV = "O ogol troca o mandante e o visitante (mesma data e placar invertido) em 1 jogo ({q}); fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1975/76": ["O ogol rotula as edições antigas com um ano de deslocamento (o seu \"1974/75\", com o Mogadiscio "
                "Municipality campeão, é esta 1975/76; o \"1967/68\" é a 1968; o \"2010/11\" é a 2011): o ogol não tem "
                "jogos de nenhuma delas."],
    "2004/06": ["A RSSSF trata a 2004/06 como uma temporada só, terminada e com campeão (decisão 3 do escopo, opção A). O "
                "Elman, líder na interrupção de 2004, foi à CECAFA Club Cup 2006 (\"either based on their 2003 title or "
                "the fact that they topped the table when the 2004 league was suspended\")."],
    "2013/14": [_DATAS.format(n=20, q="de novembro de 2013 a abril de 2014"),
                "Placares diferentes no ogol em 3 jogos (Mogadishu City Club x Heegan, Dekedda x Savana e LLPP Jeenyo x "
                "Elman): a tabela final da RSSSF fecha com os placares da RSSSF; fica a RSSSF."],
    "2018": [_DATAS.format(n=22, q="de janeiro a maio; o ogol põe 5 jogos da 17ª rodada, de 26/04 a 06/05, em 20/05/2018")],
    "2019": [_DATAS.format(n=29, q="de fevereiro a junho")],
    "2023/24": ["Placares diferentes no ogol em 29 jogos do returno (de 31/05 a 07/08/2024), vários impossíveis (Elman "
                "11-0 Heegan, LLPP Jeenyo 0-11 Gaadiidka, Jazeera SC 6-5 Sahafi Hotel, Badbaado 4-7 Dekedda) e outros "
                "com 0-0 de jogo não preenchido: a tabela final da RSSSF fecha com os placares da RSSSF; fica a RSSSF.",
                _DATAS.format(n=3, q="em julho de 2024")],
    "2024/25": ["O ogol põe os jogos da 2024/25 um ano antes (de dezembro de 2023 a abril de 2024, com o mesmo dia e mês "
                "da RSSSF; só a última rodada em maio de 2025): o casamento soma um ano às datas do ogol "
                "(outras_fontes.OGOL_ANO_A_MAIS); fica a data da RSSSF.",
                _INV.format(q="Madbacadda 0-3 Heegan, em 04/02/2025; o ogol põe os dois jogos do par com o Heegan em casa"),
                "Placar diferente no ogol em 1 jogo (Madbacadda x Badbaado, 15/04/2025: RSSSF 0-3, ogol 2-5): a tabela "
                "final da RSSSF fecha com o 0-3; fica a RSSSF."],
    "2025/26": [_INV.format(q="Jubba FC 1-7 Heegan, em 16/06/2026"),
                "Placar invertido no ogol em 1 jogo (Gaadiidka x Mogadishu City Club, 09/08/2026: RSSSF 3-1, ogol 1-3): "
                "a tabela final da RSSSF fecha com o 3-1 (o Gaadiidka campeão por 1 ponto); fica a RSSSF.",
                "Datas da rodada 20 consertadas na página (\"Feb\" no lugar de \"Jul\": CONSERTA_TEXTO); com elas, o "
                "ogol casa os 6 jogos da rodada."],
}
