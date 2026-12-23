"""Correções e explicações da coleta do campeonato nacional do Burundi, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2005: a página só traz a final da fase nacional, sem título de fase ("[Nov 13, Stade Prince Louis Rwagasore,
    # Bujumbura]  Inter Star 2-1 Muzinga  Champions: Inter Star")
    ("2005", "buru05:20"): {"fase": "Final", "motivo": "a final da fase nacional (o único jogo que a página traz; sem "
                                                       "título de fase)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_MANDO = ("A página traz o mesmo mandante nos dois turnos em {n}{q}; a tabela fecha com os jogos e não há 2ª fonte para "
          "dizer qual turno está com o mando trocado: fica a página.")
EXPLICACOES: dict[str, list[str]] = {
    "1999": ["Nos dois jogos em que a RSSSF só diz quem venceu (\"bt\"), o ogol dá o placar: Chanic 3-0 Maniema "
             "Fantastique (volta da semifinal, 7/11) e Vital'ô 1-0 Chanic (final, 21/11); fica a RSSSF, sem placar.",
             "A volta da semifinal Vital'ô 1-0 Inter Star (1-1 no total) foi decidida nos pênaltis (\"Vital'O won on "
             "penalties\"), sem o placar dos pênaltis na página."],
    "2008": [_MANDO.format(n="9 confrontos", q=" dos jogos que a página traz")],
    "2010": [_MANDO.format(n="22 confrontos", q=" (por exemplo, Athlético Olympique x Inter Star: 1-2 na 2ª rodada e 1-0 "
                                                "na 21ª)")],
    "2010/11": [_MANDO.format(n="6 confrontos", q="")],
    "2011/12": [_MANDO.format(n="1 confronto", q=" (Vital'ô x Flamengo de Ngagara)")],
    "2013/14": [_MANDO.format(n="6 confrontos", q="")],
    "2014/15": ["Divergências que ficam: Inter Star e Académie Tchité têm um gol contra a mais na tabela que nos jogos. "
                "É o jogo entre os dois de 17/5/2015, \"apparently awarded a 0-1 loss against both\": a tabela conta a "
                "derrota e um gol contra para cada um (\"overall goal difference -2 due to one match being awarded a 0-1 "
                "loss against both clubs\"); a soma conta a derrota sem gols.",
                _MANDO.format(n="1 confronto", q=" (Académie Tchité x Le Messager de Ngozi)")],
    "2015/16": [_MANDO.format(n="2 confrontos", q=" (Le Messager de Ngozi x Les Jeunes Athlétiques e Vital'ô x LLB S4A)")],
    "2018/19": ["O ogol dá outra data, de uma a três semanas antes da da RSSSF, em 30 jogos das primeiras rodadas e de "
                "novembro e dezembro (mesmo mando e mesmo placar): é a data marcada antes do adiamento; fica a da RSSSF.",
                "A página traz o mesmo mandante nos dois turnos em 3 confrontos (Les Lierres x LLB S4A, Flambeau de l'Est "
                "x Aigle Noir de Makamba e Athlético Olympique x Vital'ô), e o ogol também: fica a página."],
    "2019/20": ["O ogol dá outra data, de uma semana a três meses antes da da RSSSF, em 16 jogos (mesmo mando e mesmo "
                "placar): é a data marcada antes do adiamento; fica a da RSSSF."],
    "2020/21": [_INV.format(n="2 jogos", q=" (Vital'ô x Bujumbura City, nos dois turnos)"),
                "Athlético Olympique x Aigle Noir de Makamba (0-0, 6/12/2020): o ogol dá o Aigle Noir como mandante, e a "
                "página traz o Athlético como mandante nos dois turnos; o mando da página provavelmente está trocado "
                "neste jogo, mas fica a página (a tabela não muda)."],
    "2021/22": ["Les Crocos de Rumonge 1-2 Aigle Noir de Makamba (14/8/2021): o ogol dá Aigle Noir 3-2 Les Crocos (outro "
                "mando e outro placar, a mesma vitória do Aigle Noir); fica a RSSSF (a tabela fecha com os jogos)."],
    "2022/23": [_INV.format(n="4 jogos", q=" (Athlético Olympique x Bujumbura City e Musongati x BS Dynamik, nos dois "
                                           "turnos)")],
    "2023/24": [_INV.format(n="2 jogos", q=" (Musongati x BS Dynamik, 7/10/2023, e Kayanza United x Moso Sugar, "
                                           "13/4/2024)"),
                "Inter Star 0-0 Aigle Noir de Makamba (2/12/2023): o ogol só tem o jogo marcado para 30/9, adiado "
                "(\"ADI\"), sem placar."],
    "2024/25": ["O ogol dá 0-0 em 5 jogos de 18 a 26/1/2025 que a RSSSF dá com gols (o placar não preenchido no ogol, "
                "provavelmente) e outro placar em mais 4; fica a RSSSF (a tabela fecha com os jogos)."],
    "2025/26": ["O ogol traz Muzinga 2-2 Aigle Noir de Makamba (1/10/2025) duas vezes (jogos 11536870 e 12039467): são 241 "
                "jogos no ogol para 240 na RSSSF."],
}
