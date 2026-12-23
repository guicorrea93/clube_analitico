"""Correções e explicações da coleta do campeonato nacional do Lesoto, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação e títulos da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados (os jogos ficam, sem valer): temporada -> (clube, motivo).
- DESCARTA_CLUBE: clube expulso cujos jogos saem do pacote (ficam só na observação da edição): temporada -> (clube,
  motivo).
- TABELAS_FORA: tabelas da página que não são a final da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1999: o "Championship Playoff" do top 4 vem com o título "Independence Cup [Oct 1999]" e, na linha de baixo,
    # "(Championship Playoff)": o título de copa encerrava o trecho e os jogos não viravam a fase final (decisão do
    # Guilherme: entra como fase final, que decide o título)
    # (as rodadas de abril e junho vêm com a data sem colchetes, "Round  Apr 17,18": o leitor não lia a data)
    ("leso99", 14): ("Round  Apr 17,18", "Round [Apr 17,18]", "a data da rodada sem colchetes não era lida"),
    ("leso99", 21): ("Round Jun 12,13", "Round [Jun 12,13]", "a data da rodada sem colchetes não era lida"),
    # (o "Championship Playoff" foi em outubro, sem o dia: "[Oct ?]", senão os jogos herdavam o 19/09 da rodada de cima)
    ("leso99", 149): ("Independence Cup [Oct 1999]", "Championship Playoff [Oct ?]",
                      "o título \"Independence Cup [Oct 1999]\" é o \"Championship Playoff\" (a linha de baixo), que "
                      "decide o título"),
    ("leso99", 150): ("(Championship Playoff)", "", "a linha repete o nome da fase (já no título de cima)"),
    ("leso99", 158): ("Majara Masupha-2", "Majara Masupha (2)", "os dois gols do Majara Masupha (\"-2\") no formato do leitor"),
    # 2008/09: "8.Joy (Leribe)  30  12  8  9  40-32  42  [-3]" soma 29 jogos; os jogos da página dão 12 vitórias, 9
    # empates e 9 derrotas, e os 42 pontos fecham assim (36 + 9 - 3); a linha não era lida e a tabela se partia em duas
    # notas na linha de baixo do jogo, que o leitor lia como autores dos gols: "[first loss for leaders LPS]" (2000/01) e
    # "[tba]" (2012/13, a data a anunciar)
    ("leso01", 37): ("[first loss for leaders LPS]", "", "nota (\"first loss for leaders LPS\") lida como autor do gol"),
    **{("leso2013", n): ("[tba]", "", "nota (\"tba\", a data a anunciar) lida como autor do gol") for n in (153, 189, 211)},
    # (a tabela se repete no fim da liga, linha 421, com o mesmo erro)
    **{("leso09", n): ("30  12  8  9  40-32", "30  12  9  9  40-32",
                       "a linha do Joy soma 29 jogos (12-8-9); os jogos da página e os pontos (42, com os 3 tirados) dão "
                       "12-9-9 (a Wikipédia fr copia o 12-8-9)") for n in (23, 421)},
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1999: a rodada de 9 e 10/08 repete cinco jogos da de 7 e 8/08 (os mesmos clubes e placares): saem os repetidos
    **{("1999", f"leso99:{n}"): {"descartar": True, "motivo": "a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 "
                                                             "(mesmos clubes e placar): fica um"}
       for n in (114, 115, 116, 117, 118)},
    # 2000/01: "Matlama abd Lerotholi Polytechnic [abd at 1-1 in 87']" e a decisão de 22/08: "Matlama FC forfeit three (3)
    # points and three goals to Lerotholi FC"
    ("2000/01", "leso01:50"): {"oficial": (0, 3), "motivo": "abandonado com 1-1 aos 87'; a liga deu os pontos e três "
                                                            "gols ao Lerotholi (\"Matlama FC forfeit three (3) points "
                                                            "and three goals to Lerotholi FC\")"},
}
CORRIGE.update({
    # 2025/26: "Lijabatho 6-1 Maroala [both clubs and the league reported the result as 6-1, but the league included it as
    # 5-1 in the standings]": o leitor comum lia o "included it as 5-1" como resultado dado; o jogo foi 6-1, e a tabela
    # da RSSSF conta o 6-1 (63-18 do Lijabatho)
    ("2025/26", "leso2026:205"): {"oficial": None, "motivo": "o jogo foi 6-1 (\"both clubs and the league reported the "
                                                             "result as 6-1\"); a liga pôs 5-1 na classificação dela, mas "
                                                             "a tabela da RSSSF conta o 6-1"},
})
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
DESCARTA_CLUBE: dict[str, tuple[str, str]] = {
    "2017/18": ("Sundawana", "expulso depois de 5 jogos por não comparecer a três jogos seguidos, com todos os "
                             "resultados anulados (\"Sundawana expelled; all results annulled\"); decisão do Guilherme: "
                             "os jogos dele (5 anulados e 8 não jogados) saem do pacote"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2005/06", "leso06:185"): "tabela de 28/11 (de 11 a 14 jogos de 30): não é a da página no fim (a de 02/05)",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_DATA = ("O ogol dá outra data em {n}{q}: casados pelo par de clubes e o placar (o único jogo do par com esse placar); "
         "fica a data da RSSSF.")
EXPLICACOES: dict[str, list[str]] = {
    "1999": ["Duas linhas da página ficam de fora: \"Leribe 1-1 Linare\" (7 e 8/08; Leribe é a cidade do Linare, o "
             "adversário não é conhecido) e os cinco jogos repetidos da rodada de 9 e 10/08 (ver CORRIGE)."],
    "2006/07": ["A linha \"Teyateyaneng 1-2 Lioli\" (10/03) fica de fora: Teyateyaneng é a cidade do Lioli, o adversário "
                "não é conhecido."],
    "2009/10": ["Roma Rovers: a tabela tem 24 gols pró e os jogos 27: \"Rovers had 3 points and 3 goals deducted due to "
                "crowd trouble in round 20\" (a Wikipédia fr também tem 24). Os jogos ficam com o placar de campo."],
    "2017/18": [_DATA.format(n="23 jogos", q=" (em 12 de janeiro e fevereiro, o ano de 2017 no lugar de 2018; nos outros, "
                                             "a data marcada antes do adiamento)")],
    "2018/19": [_DATA.format(n="14 jogos", q=" (a data marcada antes do adiamento)")],
    "2019/20": [_DATA.format(n="2 jogos", q=" (o ano de 2019 no lugar de 2020)")],
    "2021/22": [_INV.format(n="1 jogo", q=" (Bantu de Mafeteng x Lioli, 10/06/2021)")],
    "2022/23": [_DATA.format(n="4 jogos", q=" (o ano de 2022 no lugar de 2023, 11/01)")],
    "2023/24": ["O ogol chama o ACE Maseru de \"Arsenal Maseru\" e o Limkokwing University de \"Likila United\" (com os "
                "códigos desses clubes); os 240 jogos batem em data e placar (clubes_les.py).",
                "LCS x CCX (20/01/2024): 4-0 na RSSSF, 3-0 no ogol; a tabela da página fecha com o 4-0."],
    "2024/25": ["O ogol chama o ACE Maseru de \"Arsenal Maseru\" (com o código do Arsenal).",
                _INV.format(n="2 jogos", q=" (Bantu de Mafeteng x Liphakoe, nos dois turnos)"),
                "Mzamane x Lioli e Liphakoe x LDF (07/05/2025): 0-1 e 0-2 na RSSSF, 0-2 e 0-1 no ogol; a tabela da página "
                "fecha com os placares da RSSSF."],
    "2025/26": ["O ogol tem 0-0 em quatro jogos das rodadas 27 e 28 (Manonyane x Limkokwing, Members x Lifofane, "
                "Lijabatho x LCS e Majantja x Manonyane) em que a RSSSF dá outros placares, e a tabela da página fecha com "
                "os da RSSSF; não tem placar em quatro jogos de maio de 2026 e repete o Lioli 2-0 Lijabatho em 21/09/2025 "
                "(o jogo é de 22/10)."],
}
