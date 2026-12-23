"""Correções e explicações da coleta do campeonato nacional de Cabo Verde, edição a edição (entram no relatório).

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
    # 2017, semifinal: "[tba]" (a data do jogo cancelado) era lido como autores dos gols do jogo de cima (o anulado)
    ("kaapv2017", 203): ("[tba]", "[date unknown]", "a data \"[tba]\" do jogo cancelado era lida como autores do jogo "
                                                    "de cima"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1976, 2ª mão da final: a página só diz que o Botafogo perdeu ("lt"); a lista de campeões da RSSSF ("0-0 3-0") e a
    # Wikipédia en ("0–0, 3–0") dão o 3-0 do CS Mindelense, fora de casa (o jogo foi na Cidade da Praia)
    ("1976", "kaapv76:37"): {"esp": "", "gm": 0, "gv": 3, "nota": "",
                             "motivo": "a página só diz que o Botafogo perdeu (\"lt\"); o placar (0-3) vem da lista de "
                                       "campeões da RSSSF (\"0-0 3-0\") e da Wikipédia en (\"0–0, 3–0\")"},
    # 2003, semifinal: "Cutelinho FC  awd FC Ultramarina  [abandoned at 0-2 in 90' due / to aggression towards referee;
    # awarded 0-3 and Cutelinho disqualified]": a 2ª linha da nota não era lida
    ("2003", "kaapv03:140"): {"oficial": (0, 3),
                              "nota": "abandoned at 0-2 in 90' due to aggression towards referee; awarded 0-3 and "
                                      "Cutelinho disqualified",
                              "motivo": "a nota continua na linha de baixo (\"awarded 0-3 and Cutelinho disqualified\"): "
                                        "0-3 dado ao Ultramarina, abandonado a 0-2 aos 90'"},
    # 2017, semifinal: "Ultramarina  n/p Mindelense  [Mindelense dns; Mindelense disqualified]" (13/8): o Mindelense não
    # apareceu e foi desclassificado; o ogol dá "WO" ao Ultramarina
    ("2017", "kaapv2017:196"): {"esp": "wo_m",
                                "motivo": "o Mindelense não apareceu (\"Mindelense dns; Mindelense disqualified\"): W.O. "
                                          "para o Ultramarina, como o ogol (\"WO\")"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1994", "kaapv94:50"): "tabela do grupo A depois da 2ª rodada (de 3): não é a final",
    ("1994", "kaapv94:55"): "tabela do grupo B depois da 2ª rodada (de 5): não é a final",
}
_OGOL = ("Placar diferente no ogol em {n} (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da "
         "página{t}.")
EXPLICACOES: dict[str, list[str]] = {
    "2025": ["Vice: Boavista da Praia (a lista da RSSSF e a final da página: Boavista 0-0 GD Palmeira, 3-4 nos pênaltis); "
             "a Wikipédia en dá o Sporting da Praia (\"3-4\"): fica a RSSSF."],
    "1983": ["Vice: FC Derby (a lista da RSSSF, a final da página, Académica Operária 2-0 Derby, e a federação); a "
             "Wikipédia en dá o CS Mindelense: fica a RSSSF.",
             "Quartas de final: o 1º jogo da Académica Operária com o SC Morabeza foi abandonado na prorrogação, a 0-0, "
             "por falta de luz (\"abd aet due poor light\"); o replay (0-0) foi decidido nos pênaltis."],
    "1995": ["A fase final foi um triangular (Boavista da Praia, Académica Operária e Académica do Mindelo) com só um "
             "resultado conhecido (Boavista 1-0 Académica Operária): a página só diz \"FC Boavista (Praia) won "
             "championship\". Sem vice (a lista de campeões da RSSSF não tem); a ordem dos dois outros é a calculada."],
    "2003": ["Divergência que fica (sem terceira fonte): Batuque FC 1-1 Cutelinho FC (18/5) na página, e as linhas da "
             "tabela dos dois fecham com 0-0 (7-3 e 7-4 de gols, um a menos para cada); a Wikipédia en tem o mesmo 1-1 e a "
             "mesma tabela. Fica o placar da página.",
             "Semifinal Cutelinho FC x FC Ultramarina: abandonada a 0-2 aos 90' por agressão ao árbitro, 0-3 dado ao "
             "Ultramarina e o Cutelinho desclassificado; a volta não foi jogada (\"n/p\")."],
    "2008": ["Duas notas de placar da própria RSSSF: Desportivo Ribeira Brava 1-0 CD Corôa \"also reported 2-0\" e "
             "Fiorentina 1-2 Solpontense \"also reported 1-4\"; ficam os placares da página, que fecham com a tabela."],
    "2009": ["Nota de placar da própria RSSSF: Académica Operária 0-1 Vulcânico do Fogo \"also reported 0-4\"; fica o "
             "placar da página, que fecha com a tabela."],
    "2010": ["Scorpion Vermelho 2-0 Barreirense: a página diz \"also reported 4-0\" e o ogol dá 4-0; fica o 2-0, que fecha "
             "com a tabela da RSSSF (7-8 de gols do Scorpion Vermelho) e com a da Wikipédia en.",
             "SC Morabeza x Boavista da Praia: RSSSF 0-0, ogol 1-1; fica o da RSSSF, que fecha com a tabela (a da Wikipédia "
             "en também).",
             "O ogol põe a Académica da Boa Vista (\"Académica Boa Vista\") nos 7 jogos do Académico do Aeroporto (o campeão "
             "do Sal; mesmas datas e mesmos placares, os 5 do grupo B e as duas semifinais com o Boavista): ficam sem par "
             "no ogol; fica a RSSSF, cujas tabelas e participantes dão o Académico do Aeroporto (\"Académico do Aeroporto "
             "(Espargos) (champions Sal)\")."],
    "2014": [_OGOL.format(n="2 jogos", t=" e com as da Wikipédia en")],
    "2015": ["O ogol dá Académico do Aeroporto 2-1 Sporting da Brava em 06/03 (dia e mês trocados); a RSSSF, 03/06: o jogo "
             "fica sem par no ogol."],
    "2016": [_OGOL.format(n="1 jogo", t=" e com as da Wikipédia en")],
    "2022": [_OGOL.format(n="1 jogo", t="")],
    "2024": [_OGOL.format(n="4 jogos", t="")],
    "2025": [_OGOL.format(n="1 jogo", t="")],
    "2017": ["Semifinal FC Ultramarina x CS Mindelense: a ida (27/6) não foi jogada (o estádio estava fechado; o 0-3 dado "
             "ao Mindelense foi revogado no recurso); a volta (2/7, 0-2) foi anulada; no novo jogo (13/8) o Mindelense não "
             "apareceu e foi desclassificado (W.O. para o Ultramarina); a última volta foi cancelada."],
}
